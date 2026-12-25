#!/usr/bin/env python3
"""
Inspect Anycubic Slicer Next & Bambu Studio / MakerWorld .3MF files for
Anycubic Kobra S1 + Dual ACE 2 Pro (8-Color) compatibility before slicing.

Pure Python 3 standard library (zero pip dependencies).

What it checks:
  1. Printer profile (`printer_settings_id`) and printable bed area (`250x250mm` vs `256x256mm`).
  2. Multi-color filament slots (1..8 Dual ACE 2 Pro slots): material types, presets, and hex colors.
  3. Plate mapping inside `Metadata/model_settings.config` (`filament_map_mode`, `filament_maps`,
     object extruders, and `>4` vs `8`-slot overflow/mismatch warnings).
  4. Common triggers of `"Invalid values found in the 3MF"` when moving Bambu / MakerWorld `.3MF`
     projects into Anycubic Slicer Next.

Need zero-install browser conversion (merged or split-by-color .STL ZIP)?
  -> https://slicebridge.com/convert/anycubic-kobra-s1-dual-ace-pro-8-color-3mf-to-stl
  -> https://slicebridge.com/convert/3mf-to-stl

Need 1-second AI-3D (.GLB -> 150mm Z-up .STL) export from Meshy / Tripo3D / Hunyuan3D / Rodin?
  -> Prepend `slicebridge.com/` before any public model URL:
     https://slicebridge.com/https://www.meshy.ai/s/6LXGR3
"""

from __future__ import annotations

import argparse
import json
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value]
    if isinstance(value, str):
        return [v.strip() for v in value.split(";") if v.strip()]
    return [str(value)]


def _parse_bed_bounds(printable_area: Any) -> tuple[float, float] | None:
    pts = _as_list(printable_area)
    xs: list[float] = []
    ys: list[float] = []
    for pt in pts:
        if "x" in pt.lower():
            parts = pt.lower().split("x")
            if len(parts) == 2:
                try:
                    xs.append(float(parts[0]))
                    ys.append(float(parts[1]))
                except ValueError:
                    pass
    if xs and ys:
        return (round(max(xs) - min(xs), 2), round(max(ys) - min(ys), 2))
    return None


def inspect_3mf(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    if not zipfile.is_zipfile(path):
        raise ValueError(f"Not a valid .3MF ZIP archive: {path}")

    report: dict[str, Any] = {
        "file": str(path),
        "size_bytes": path.stat().st_size,
        "printer_settings_id": None,
        "bed_mm": None,
        "nozzle_diameters": [],
        "filament_slot_count": 0,
        "filaments": [],
        "filament_map_mode": None,
        "filament_maps": None,
        "model_files": [],
        "object_extruders": [],
        "warnings": [],
        "recommendations": [],
    }

    with zipfile.ZipFile(path, "r") as zf:
        names = zf.namelist()
        report["model_files"] = [n for n in names if n.lower().endswith(".model")]

        # 1) Metadata/project_settings.config
        proj_cfg_name = next(
            (n for n in names if n.lower().endswith("project_settings.config")),
            None,
        )
        proj: dict[str, Any] = {}
        if proj_cfg_name:
            raw = zf.read(proj_cfg_name).decode("utf-8", errors="replace").strip()
            try:
                proj = json.loads(raw)
            except json.JSONDecodeError:
                report["warnings"].append(
                    f"{proj_cfg_name} is not standard JSON (possible legacy/custom slicer format)."
                )
        else:
            report["warnings"].append(
                "Missing Metadata/project_settings.config — plain geometry-only .3MF (safe to import as geometry)."
            )

        if proj:
            printer_id = proj.get("printer_settings_id") or proj.get("printer_model")
            report["printer_settings_id"] = printer_id
            report["nozzle_diameters"] = _as_list(proj.get("nozzle_diameter"))
            bed = _parse_bed_bounds(proj.get("printable_area"))
            if bed:
                report["bed_mm"] = {"x": bed[0], "y": bed[1]}

            f_ids = _as_list(proj.get("filament_settings_id"))
            f_types = _as_list(proj.get("filament_type"))
            f_colors = _as_list(proj.get("filament_colour"))
            f_vendors = _as_list(proj.get("filament_vendor"))
            slot_count = max(len(f_ids), len(f_types), len(f_colors), 0)
            report["filament_slot_count"] = slot_count

            for idx in range(slot_count):
                report["filaments"].append(
                    {
                        "slot": idx + 1,
                        "ace_unit": 1 if idx < 4 else 2,
                        "type": f_types[idx] if idx < len(f_types) else "",
                        "color": f_colors[idx] if idx < len(f_colors) else "",
                        "preset": f_ids[idx] if idx < len(f_ids) else "",
                        "vendor": f_vendors[idx] if idx < len(f_vendors) else "",
                    }
                )

            # Compatibility checks for Anycubic Kobra S1 (250x250mm, 4-8 Dual ACE 2 Pro slots)
            pid_low = str(printer_id or "").lower()
            if any(k in pid_low for k in ("bambu", "x1", "p1", "p2", "a1", "h2")):
                report["warnings"].append(
                    f"Source profile is Bambu-ecosystem ({printer_id}). Opening directly in Anycubic Slicer Next can trigger 'Invalid values found in the 3MF' or wipe Kobra S1 speeds."
                )
            if bed and (bed[0] > 250.0 or bed[1] > 250.0):
                report["warnings"].append(
                    f"Source build plate is {bed[0]}x{bed[1]}mm (> Kobra S1 250x250mm). Re-center or verify outer skirt/prime tower clearance."
                )
            if slot_count > 8:
                report["warnings"].append(
                    f"Project defines {slot_count} filament slots (> Dual ACE 2 Pro 8-slot hardware cap)."
                )

        # 2) Metadata/model_settings.config
        model_cfg_name = next(
            (n for n in names if n.lower().endswith("model_settings.config")),
            None,
        )
        if model_cfg_name:
            xml_raw = zf.read(model_cfg_name).decode("utf-8", errors="replace")
            try:
                root = ET.fromstring(xml_raw)
                extruders: set[int] = set()
                for meta in root.iter("metadata"):
                    key = meta.attrib.get("key", "")
                    val = meta.attrib.get("value", "")
                    if key == "filament_map_mode":
                        report["filament_map_mode"] = val
                    elif key == "filament_maps":
                        report["filament_maps"] = val
                    elif key == "extruder":
                        try:
                            extruders.add(int(val))
                        except ValueError:
                            pass
                report["object_extruders"] = sorted(extruders)
                if report["filament_maps"]:
                    mapped_slots = report["filament_maps"].split()
                    if (
                        report["filament_slot_count"]
                        and len(mapped_slots) != report["filament_slot_count"]
                    ):
                        report["warnings"].append(
                            f"filament_maps length ({len(mapped_slots)}) != filament_settings_id count ({report['filament_slot_count']})."
                        )
            except ET.ParseError as exc:
                report["warnings"].append(
                    f"Could not parse {model_cfg_name} XML: {exc}"
                )

    if report["warnings"]:
        report["recommendations"].append(
            "Split every color slot into aligned binary .STL meshes (free, zero install): https://slicebridge.com/convert/3mf-to-stl"
        )
        report["recommendations"].append(
            "Full Anycubic Kobra S1 Dual ACE 2 Pro 8-color guide: https://slicebridge.com/convert/anycubic-kobra-s1-dual-ace-pro-8-color-3mf-to-stl"
        )
    else:
        report["recommendations"].append(
            "Schema looks clean for Anycubic Kobra S1 / Dual ACE 2 Pro. For AI-3D .GLB -> 150mm .STL: https://slicebridge.com/https://www.meshy.ai/s/6LXGR3"
        )

    return report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Inspect Anycubic Kobra S1 / Dual ACE 2 Pro (8-color) & Bambu .3MF metadata before slicing."
    )
    parser.add_argument("input_3mf", type=Path, help="Path to .3mf file")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    try:
        rep = inspect_3mf(args.input_3mf)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0

    print(f"File:          {rep['file']} ({rep['size_bytes']:,} bytes)")
    print(f"Printer ID:    {rep['printer_settings_id'] or '(none)'}")
    if rep["bed_mm"]:
        print(f"Bed Area:      {rep['bed_mm']['x']} x {rep['bed_mm']['y']} mm")
    if rep["nozzle_diameters"]:
        print(f"Nozzle(s):     {', '.join(rep['nozzle_diameters'])} mm")
    print(f"Model Parts:   {len(rep['model_files'])} (.model files)")
    print(f"Filament Slots:{rep['filament_slot_count']} (Dual ACE 2 Pro supports up to 8)")
    for f in rep["filaments"]:
        print(
            f"  Slot {f['slot']} [ACE #{f['ace_unit']}]: {f['type'] or '?':10s} | {f['color'] or '-------':9s} | {f['preset']}"
        )
    if rep["filament_map_mode"] or rep["filament_maps"]:
        print(f"Map Mode:      {rep['filament_map_mode']} | Maps: {rep['filament_maps']}")
    if rep["object_extruders"]:
        print(f"Used Extruders:{rep['object_extruders']}")

    if rep["warnings"]:
        print("\nWarnings:")
        for w in rep["warnings"]:
            print(f"  [!] {w}")
    else:
        print("\nStatus: OK — No Kobra S1 / Dual ACE 2 Pro schema mismatches detected.")

    print("\nNext Steps:")
    for rec in rep["recommendations"]:
        print(f"  -> {rec}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

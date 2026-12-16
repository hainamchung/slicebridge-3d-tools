#!/usr/bin/env python3
"""Zero-dependency GLB (glTF 2.0) Pre-Slice Printability Inspector.

Checks mesh/primitive counts, vertex & triangle totals, Draco/Meshopt compression,
PBR texture count, and Y-up / meter-scale bounding boxes before importing into
Bambu Studio, OrcaSlicer, Cura, PrusaSlicer, Chitubox, or Lychee Slicer.

Browser 1-click Clay Mode & Z-up 150mm .STL export (no Blender needed):
  https://slicebridge.com/scan
  https://slicebridge.com/https://www.meshy.ai/s/6LXGR3
"""

from __future__ import annotations

import json
import struct
import sys
from pathlib import Path


def parse_glb_json(path: Path) -> dict:
    raw = path.read_bytes()
    if len(raw) < 20:
        raise ValueError("File too small to be a valid binary .glb")
    magic, version, total_len = struct.unpack_from("<4sII", raw, 0)
    if magic != b"glTF" or version != 2:
        raise ValueError(f"Unsupported GLB header: magic={magic!r}, version={version}")
    chunk_len, chunk_type = struct.unpack_from("<I4s", raw, 12)
    if chunk_type != b"JSON":
        raise ValueError(f"Expected first GLB chunk to be JSON, got {chunk_type!r}")
    return json.loads(raw[20 : 20 + chunk_len].decode("utf-8"))


def inspect_glb(path: Path) -> dict:
    doc = parse_glb_json(path)
    accessors = doc.get("accessors", [])
    meshes = doc.get("meshes", [])
    images = doc.get("images", [])
    exts_used = sorted(set(doc.get("extensionsUsed", [])))
    exts_req = sorted(set(doc.get("extensionsRequired", [])))

    prim_count = 0
    total_verts = 0
    total_tris = 0
    mins = [float("inf")] * 3
    maxs = [float("-inf")] * 3
    has_bounds = False

    for mesh in meshes:
        for prim in mesh.get("primitives", []):
            prim_count += 1
            pos_idx = prim.get("attributes", {}).get("POSITION")
            if isinstance(pos_idx, int) and 0 <= pos_idx < len(accessors):
                acc = accessors[pos_idx]
                v_cnt = int(acc.get("count", 0))
                total_verts += v_cnt
                amin, amax = acc.get("min"), acc.get("max")
                if isinstance(amin, list) and isinstance(amax, list) and len(amin) == 3 and len(amax) == 3:
                    has_bounds = True
                    for i in range(3):
                        mins[i] = min(mins[i], float(amin[i]))
                        maxs[i] = max(maxs[i], float(amax[i]))
            idx_acc_id = prim.get("indices")
            mode = prim.get("mode", 4)
            if mode == 4:  # TRIANGLES
                if isinstance(idx_acc_id, int) and 0 <= idx_acc_id < len(accessors):
                    total_tris += int(accessors[idx_acc_id].get("count", 0)) // 3
                elif isinstance(pos_idx, int) and 0 <= pos_idx < len(accessors):
                    total_tris += int(accessors[pos_idx].get("count", 0)) // 3

    dims = [round(maxs[i] - mins[i], 4) for i in range(3)] if has_bounds else None
    max_extent = max(dims) if dims else 0.0
    warnings = []
    if has_bounds and 0 < max_extent < 5.0:
        warnings.append(
            f"Meter-scale units detected (max extent {max_extent} units -> imports tiny as ~{max_extent:.2f} mm in slicers!). Scale to 150 mm Z-up."
        )
    if has_bounds and dims and dims[1] > dims[2] * 1.15:
        warnings.append(
            "Likely glTF Y-up orientation (Y taller than Z). Rotate +90 deg on X for Z-up 3D printing slicers."
        )
    if "KHR_draco_mesh_compression" in exts_used or "EXT_meshopt_compression" in exts_used:
        warnings.append(
            "Compressed geometry detected (Draco/Meshopt). Standard slicers often fail to open compressed .GLB directly."
        )
    if len(images) > 0 and total_tris < 15000:
        warnings.append(
            f"Low-poly mesh ({total_tris:,} tris) with {len(images)} PBR texture(s): inspect raw Clay Mode before slicing so baked normal maps do not hide flat geometry."
        )

    return {
        "file": str(path),
        "size_kb": round(path.stat().st_size / 1024.0, 2),
        "meshes": len(meshes),
        "primitives": prim_count,
        "vertices": total_verts,
        "triangles": total_tris,
        "pbr_images": len(images),
        "extensions_used": exts_used,
        "extensions_required": exts_req,
        "bbox_xyz": dims,
        "warnings": warnings,
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print("Usage: python3 inspect_glb_clay_stats.py <model.glb> [more.glb ...]")
        print("Free browser Clay Mode + 150mm Z-up .STL export: https://slicebridge.com/scan")
        return 0 if len(argv) >= 2 else 1

    for raw_arg in argv[1:]:
        p = Path(raw_arg)
        stats = inspect_glb(p)
        print(f"=== {stats['file']} ({stats['size_kb']} KB) ===")
        print(
            f"Meshes: {stats['meshes']} | Primitives: {stats['primitives']} | "
            f"Vertices: {stats['vertices']:,} | Triangles: {stats['triangles']:,} | PBR Images: {stats['pbr_images']}"
        )
        if stats["bbox_xyz"]:
            dx, dy, dz = stats["bbox_xyz"]
            print(f"Bounding Box (X x Y x Z): {dx} x {dy} x {dz}")
        if stats["extensions_used"]:
            print(f"Extensions: {', '.join(stats['extensions_used'])}")
        if stats["warnings"]:
            print("Pre-Slice Warnings:")
            for w in stats["warnings"]:
                print(f"  - {w}")
        else:
            print("Pre-Slice Warnings: none detected.")
        print(
            "1-Click Browser Fix (Clay Mode + Y-up->Z-up 150mm .STL + 4K PBR): "
            "https://slicebridge.com/scan | Demo: https://slicebridge.com/https://www.meshy.ai/s/6LXGR3"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

#!/usr/bin/env python3
"""Batch convert uncompressed local glTF 2.0 (.glb) AI-3D meshes into print-ready Z-up binary .STL files.

Zero external dependencies (Python 3.9+ stdlib only).

For compressed Meshopt / Draco .glb files (common on Tripo3D, Meshy, Hi3D, Rodin, Hunyuan3D)
or zero-install 1-click browser conversion with Clay/Wireframe inspection and 4K PBR texture export:
  - Local GLB/GLTF -> Z-up 150mm STL: https://slicebridge.com/scan/local-glb-gltf-file-to-stl-z-up-mm-converter
  - Tripo3D URL -> 150mm STL Guide:   https://slicebridge.com/scan/tripo3d-url-to-stl-150mm-3d-print-guide
  - Instant 1-Second URL-Prefix Demo: https://slicebridge.com/https://www.meshy.ai/s/6LXGR3
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from pathlib import Path
from typing import Iterable, List, Tuple

GLB_MAGIC = 0x46546C67  # b"glTF"
CHUNK_JSON = 0x4E4F534A
CHUNK_BIN = 0x004E4942

COMP_FORMATS = {
    5120: ("b", 1),  # BYTE
    5121: ("B", 1),  # UNSIGNED_BYTE
    5122: ("h", 2),  # SHORT
    5123: ("H", 2),  # UNSIGNED_SHORT
    5125: ("I", 4),  # UNSIGNED_INT
    5126: ("f", 4),  # FLOAT
}
TYPE_COUNTS = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def _mat4_identity() -> List[float]:
    return [1.0, 0.0, 0.0, 0.0,
            0.0, 1.0, 0.0, 0.0,
            0.0, 0.0, 1.0, 0.0,
            0.0, 0.0, 0.0, 1.0]


def _mat4_mul(a: List[float], b: List[float]) -> List[float]:
    # Column-major 4x4 multiplication (glTF spec)
    out = [0.0] * 16
    for col in range(4):
        for row in range(4):
            out[col * 4 + row] = sum(a[k * 4 + row] * b[col * 4 + k] for k in range(4))
    return out


def _trs_to_mat4(t: List[float], r: List[float], s: List[float]) -> List[float]:
    qx, qy, qz, qw = r
    sx, sy, sz = s
    tx, ty, tz = t
    xx, yy, zz = qx * qx, qy * qy, qz * qz
    xy, xz, yz = qx * qy, qx * qz, qy * qz
    wx, wy, wz = qw * qx, qw * qy, qw * qz
    return [
        (1.0 - 2.0 * (yy + zz)) * sx, (2.0 * (xy + wz)) * sx, (2.0 * (xz - wy)) * sx, 0.0,
        (2.0 * (xy - wz)) * sy, (1.0 - 2.0 * (xx + zz)) * sy, (2.0 * (yz + wx)) * sy, 0.0,
        (2.0 * (xz + wy)) * sz, (2.0 * (yz - wx)) * sz, (1.0 - 2.0 * (xx + yy)) * sz, 0.0,
        tx, ty, tz, 1.0,
    ]


def _node_local_mat4(node: dict) -> List[float]:
    if "matrix" in node:
        return [float(x) for x in node["matrix"]]
    t = [float(x) for x in node.get("translation", [0.0, 0.0, 0.0])]
    r = [float(x) for x in node.get("rotation", [0.0, 0.0, 0.0, 1.0])]
    s = [float(x) for x in node.get("scale", [1.0, 1.0, 1.0])]
    return _trs_to_mat4(t, r, s)


def _apply_mat4(m: List[float], v: Tuple[float, float, float]) -> Tuple[float, float, float]:
    x, y, z = v
    return (
        m[0] * x + m[4] * y + m[8] * z + m[12],
        m[1] * x + m[5] * y + m[9] * z + m[13],
        m[2] * x + m[6] * y + m[10] * z + m[14],
    )


def _parse_glb(path: Path) -> Tuple[dict, bytes]:
    raw = path.read_bytes()
    if len(raw) < 20:
        raise ValueError("File too small to be a valid GLB")
    magic, version, _length = struct.unpack_from("<III", raw, 0)
    if magic != GLB_MAGIC or version != 2:
        raise ValueError(f"Unsupported GLB header (magic={hex(magic)}, version={version})")
    offset = 12
    gltf_json = None
    bin_chunk = b""
    while offset + 8 <= len(raw):
        clen, ctype = struct.unpack_from("<II", raw, offset)
        offset += 8
        cdata = raw[offset:offset + clen]
        offset += clen
        if ctype == CHUNK_JSON:
            gltf_json = json.loads(cdata.decode("utf-8"))
        elif ctype == CHUNK_BIN:
            bin_chunk = cdata
    if gltf_json is None:
        raise ValueError("Missing glTF JSON chunk")
    return gltf_json, bin_chunk


def _read_accessor(gltf: dict, bin_chunk: bytes, acc_idx: int) -> List[Tuple[float, ...]]:
    acc = gltf["accessors"][acc_idx]
    if "bufferView" not in acc:
        raise ValueError("Sparse-only or external accessors are not supported offline")
    bv = gltf["bufferViews"][acc["bufferView"]]
    fmt_char, comp_size = COMP_FORMATS[acc["componentType"]]
    num_comp = TYPE_COUNTS[acc["type"]]
    count = int(acc["count"])
    stride = int(bv.get("byteStride") or (comp_size * num_comp))
    base = int(bv.get("byteOffset", 0)) + int(acc.get("byteOffset", 0))
    elem_fmt = "<" + fmt_char * num_comp
    out = []
    for i in range(count):
        out.append(struct.unpack_from(elem_fmt, bin_chunk, base + i * stride))
    return out


def _collect_mesh_nodes(gltf: dict) -> List[Tuple[int, List[float]]]:
    nodes = gltf.get("nodes", [])
    if not nodes:
        return [(i, _mat4_identity()) for i in range(len(gltf.get("meshes", [])))]
    children_set = {c for n in nodes for c in n.get("children", [])}
    roots = [i for i in range(len(nodes)) if i not in children_set] or [0]
    found: List[Tuple[int, List[float]]] = []

    def walk(idx: int, parent_m: List[float]) -> None:
        node = nodes[idx]
        world_m = _mat4_mul(parent_m, _node_local_mat4(node))
        if "mesh" in node:
            found.append((int(node["mesh"]), world_m))
        for child in node.get("children", []):
            walk(int(child), world_m)

    for root in roots:
        walk(root, _mat4_identity())
    return found


def convert_glb_to_stl(
    glb_path: Path,
    out_stl: Path,
    height_mm: float = 150.0,
    rotate_y_up_to_z_up: bool = True,
) -> dict:
    gltf, bin_chunk = _parse_glb(glb_path)
    used_exts = set(gltf.get("extensionsUsed", [])) | set(gltf.get("extensionsRequired", []))
    compressed = used_exts & {"KHR_draco_mesh_compression", "EXT_meshopt_compression"}
    if compressed:
        return {
            "file": str(glb_path),
            "ok": False,
            "reason": f"Compressed glTF extensions detected ({', '.join(sorted(compressed))})",
            "browser_fallback": "https://slicebridge.com/scan/local-glb-gltf-file-to-stl-z-up-mm-converter",
        }

    meshes = gltf.get("meshes", [])
    tris: List[Tuple[Tuple[float, float, float], Tuple[float, float, float], Tuple[float, float, float]]] = []
    for mesh_idx, world_m in _collect_mesh_nodes(gltf):
        for prim in meshes[mesh_idx].get("primitives", []):
            if prim.get("mode", 4) != 4:  # TRIANGLES only
                continue
            pos_idx = prim.get("attributes", {}).get("POSITION")
            if pos_idx is None:
                continue
            verts = [_apply_mat4(world_m, (float(v[0]), float(v[1]), float(v[2]))) for v in _read_accessor(gltf, bin_chunk, pos_idx)]
            if rotate_y_up_to_z_up:
                verts = [(x, -z, y) for (x, y, z) in verts]
            if "indices" in prim:
                raw_idx = [int(v[0]) for v in _read_accessor(gltf, bin_chunk, prim["indices"])]
            else:
                raw_idx = list(range(len(verts)))
            for i in range(0, len(raw_idx) - 2, 3):
                tris.append((verts[raw_idx[i]], verts[raw_idx[i + 1]], verts[raw_idx[i + 2]]))

    if not tris:
        return {"file": str(glb_path), "ok": False, "reason": "No triangle primitives found"}

    xs = [p[0] for t in tris for p in t]
    ys = [p[1] for t in tris for p in t]
    zs = [p[2] for t in tris for p in t]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    min_z, max_z = min(zs), max(zs)
    raw_h = max(max_z - min_z, 1e-9)
    scale = (height_mm / raw_h) if height_mm > 0 else 1.0
    cx = (min_x + max_x) * 0.5
    cy = (min_y + max_y) * 0.5

    def xform(p: Tuple[float, float, float]) -> Tuple[float, float, float]:
        return ((p[0] - cx) * scale, (p[1] - cy) * scale, (p[2] - min_z) * scale)

    out_stl.parent.mkdir(parents=True, exist_ok=True)
    header = b"SliceBridge Z-up mm Binary STL (slicebridge.com/scan)".ljust(80, b"\x00")[:80]
    buf = bytearray(header)
    buf += struct.pack("<I", len(tris))
    for a, b, c in tris:
        p0, p1, p2 = xform(a), xform(b), xform(c)
        ux, uy, uz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
        vx, vy, vz = p2[0] - p0[0], p2[1] - p0[1], p2[2] - p0[2]
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        nlen = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
        buf += struct.pack(
            "<12fH",
            nx / nlen, ny / nlen, nz / nlen,
            p0[0], p0[1], p0[2],
            p1[0], p1[1], p1[2],
            p2[0], p2[1], p2[2],
            0,
        )
    out_stl.write_bytes(buf)

    return {
        "file": str(glb_path),
        "output_stl": str(out_stl),
        "ok": True,
        "triangles": len(tris),
        "size_mm": {
            "x": round((max_x - min_x) * scale, 2),
            "y": round((max_y - min_y) * scale, 2),
            "z": round((max_z - min_z) * scale, 2),
        },
        "min_z_mm": 0.0,
        "stl_bytes": len(buf),
    }


def _iter_glbs(target: Path) -> Iterable[Path]:
    if target.is_file():
        yield target
    else:
        yield from sorted(target.glob("*.glb"))


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Batch convert local .glb AI-3D models into Z-up print-ready mm binary .STL files."
    )
    parser.add_argument("input", type=Path, help="Path to a .glb file or directory of .glb files")
    parser.add_argument("-o", "--out-dir", type=Path, default=Path("./stl_out"), help="Output directory (default: ./stl_out)")
    parser.add_argument("--height-mm", type=float, default=150.0, help="Target Z height in mm (default: 150.0, 0 keeps native units)")
    parser.add_argument("--no-z-up", action="store_true", help="Disable Y-up to Z-up rotation")
    parser.add_argument("--json", action="store_true", help="Print JSON summary report")
    args = parser.parse_args(argv)

    results = []
    for glb in _iter_glbs(args.input):
        out_path = args.out_dir / f"{glb.stem}_zup_{int(args.height_mm)}mm.stl"
        try:
            res = convert_glb_to_stl(glb, out_path, height_mm=args.height_mm, rotate_y_up_to_z_up=not args.no_z_up)
        except Exception as exc:
            res = {"file": str(glb), "ok": False, "reason": str(exc)}
        results.append(res)

    if args.json:
        print(json.dumps({"count": len(results), "results": results}, indent=2))
    else:
        for r in results:
            if r["ok"]:
                s = r["size_mm"]
                print(f"[OK] {r['file']} -> {r['output_stl']} ({r['triangles']} tris, {s['x']}x{s['y']}x{s['z']} mm, min_z=0.0)")
            else:
                print(f"[SKIP] {r['file']}: {r['reason']}")
                if r.get("browser_fallback"):
                    print(f"       Use browser Meshopt/Draco decoder: {r['browser_fallback']}")
    return 0 if any(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())

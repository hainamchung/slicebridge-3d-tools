#!/usr/bin/env python3
"""
extract_3mf_to_stl.py — Zero-dependency pure Python 3 CLI to extract clean
binary .STL files from Bambu Studio, MakerWorld, OrcaSlicer, PrusaSlicer, or
standard 3MF archives (including 3D/Objects/*.model sub-assemblies & transforms).

Browser version (no Python needed, plus visual multi-color split & Flashforge/Snapmaker .3MF):
  https://slicebridge.com/convert/3mf-to-stl
  https://slicebridge.com/convert/split-multicolor-3mf-to-stl
"""

import argparse
import math
import os
import posixpath
import struct
import sys
import xml.etree.ElementTree as ET
import zipfile

NS_CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
NS_PROD = "http://schemas.microsoft.com/3dmanufacturing/production/2015/06"


def identity_matrix():
    return (
        (1.0, 0.0, 0.0, 0.0),
        (0.0, 1.0, 0.0, 0.0),
        (0.0, 0.0, 1.0, 0.0),
        (0.0, 0.0, 0.0, 1.0),
    )


def parse_transform(attr):
    if not attr:
        return identity_matrix()
    vals = [float(x) for x in attr.strip().split()]
    if len(vals) != 12:
        return identity_matrix()
    # 3MF transform is 4x3 row-major: m00 m01 m02 m10 m11 m12 m20 m21 m22 m30 m31 m32
    # Applied to row vector [x y z 1] -> [x' y' z' 1]
    return (
        (vals[0], vals[3], vals[6], vals[9]),
        (vals[1], vals[4], vals[7], vals[10]),
        (vals[2], vals[5], vals[8], vals[11]),
        (0.0, 0.0, 0.0, 1.0),
    )


def mat_mul(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4))
        for i in range(4)
    )


def apply_mat(m, v):
    x, y, z = v
    return (
        m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3],
        m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3],
        m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3],
    )


def norm_path(p):
    p = p.lstrip("/")
    return posixpath.normpath(p)


def load_model_xml(zf, path, cache):
    np = norm_path(path)
    if np in cache:
        return cache[np]
    with zf.open(np) as f:
        root = ET.parse(f).getroot()
    objs = {}
    for res in root.findall(f"{{{NS_CORE}}}resources"):
        for obj in res.findall(f"{{{NS_CORE}}}object"):
            oid = obj.attrib.get("id")
            if oid is not None:
                objs[oid] = obj
    cache[np] = (root, objs)
    return cache[np]


def collect_object_tris(zf, model_path, obj_id, xform, cache, out_tris):
    _, objs = load_model_xml(zf, model_path, cache)
    obj = objs.get(str(obj_id))
    if obj is None:
        return

    mesh = obj.find(f"{{{NS_CORE}}}mesh")
    if mesh is not None:
        verts_el = mesh.find(f"{{{NS_CORE}}}vertices")
        tris_el = mesh.find(f"{{{NS_CORE}}}triangles")
        if verts_el is not None and tris_el is not None:
            verts = [
                apply_mat(
                    xform,
                    (
                        float(v.attrib["x"]),
                        float(v.attrib["y"]),
                        float(v.attrib["z"]),
                    ),
                )
                for v in verts_el.findall(f"{{{NS_CORE}}}vertex")
            ]
            for t in tris_el.findall(f"{{{NS_CORE}}}triangle"):
                v1 = verts[int(t.attrib["v1"])]
                v2 = verts[int(t.attrib["v2"])]
                v3 = verts[int(t.attrib["v3"])]
                out_tris.append((v1, v2, v3))

    comps = obj.find(f"{{{NS_CORE}}}components")
    if comps is not None:
        for comp in comps.findall(f"{{{NS_CORE}}}component"):
            cid = comp.attrib.get("objectid")
            cpath = comp.attrib.get(f"{{{NS_PROD}}}path") or model_path
            cxform = mat_mul(xform, parse_transform(comp.attrib.get("transform")))
            collect_object_tris(zf, cpath, cid, cxform, cache, out_tris)


def tri_normal(v1, v2, v3):
    ux, uy, uz = v2[0] - v1[0], v2[1] - v1[1], v2[2] - v1[2]
    vx, vy, vz = v3[0] - v1[0], v3[1] - v1[1], v3[2] - v1[2]
    nx = uy * vz - uz * vy
    ny = uz * vx - ux * vz
    nz = ux * vy - uy * vx
    length = math.sqrt(nx * nx + ny * ny + nz * nz)
    if length > 1e-12:
        return (nx / length, ny / length, nz / length)
    return (0.0, 0.0, 0.0)


def write_binary_stl(path, tris, label="SliceBridge.com 3MF->STL"):
    header = label.encode("ascii", errors="ignore")[:80].ljust(80, b"\x00")
    with open(path, "wb") as f:
        f.write(header)
        f.write(struct.pack("<I", len(tris)))
        for v1, v2, v3 in tris:
            n = tri_normal(v1, v2, v3)
            f.write(
                struct.pack(
                    "<12fH",
                    n[0], n[1], n[2],
                    v1[0], v1[1], v1[2],
                    v2[0], v2[1], v2[2],
                    v3[0], v3[1], v3[2],
                    0,
                )
            )


def seat_on_z0(tris):
    if not tris:
        return tris
    min_z = min(v[2] for tri in tris for v in tri)
    if abs(min_z) < 1e-6:
        return tris
    return [
        ((v1[0], v1[1], v1[2] - min_z), (v2[0], v2[1], v2[2] - min_z), (v3[0], v3[1], v3[2] - min_z))
        for v1, v2, v3 in tris
    ]


def main():
    ap = argparse.ArgumentParser(
        description="Extract binary .STL files from Bambu Studio / MakerWorld / standard .3MF archives (pure Python 3)."
    )
    ap.add_argument("input_3mf", help="Path to input .3mf file")
    ap.add_argument("-o", "--output", help="Output .stl path (merged mode) or output directory (--split)")
    ap.add_argument("--split", action="store_true", help="Export each build item as a separate .stl file")
    ap.add_argument("--seat-z0", action="store_true", help="Shift lowest vertex cleanly onto Z=0")
    args = ap.parse_args()

    if not os.path.isfile(args.input_3mf):
        print(f"Error: file not found: {args.input_3mf}", file=sys.stderr)
        sys.exit(1)

    with zipfile.ZipFile(args.input_3mf, "r") as zf:
        names = set(zf.namelist())
        root_model = "3D/3dmodel.model"
        if root_model not in names:
            candidates = [n for n in names if n.lower().endswith(".model")]
            if not candidates:
                print("Error: no .model XML found inside .3mf archive.", file=sys.stderr)
                sys.exit(1)
            root_model = candidates[0]

        cache = {}
        root, objs = load_model_xml(zf, root_model, cache)
        build = root.find(f"{{{NS_CORE}}}build")
        items = build.findall(f"{{{NS_CORE}}}item") if build is not None else []

        parts = []
        if items:
            for idx, item in enumerate(items, 1):
                oid = item.attrib.get("objectid")
                xform = parse_transform(item.attrib.get("transform"))
                tris = []
                collect_object_tris(zf, root_model, oid, xform, cache, tris)
                if tris:
                    obj_el = objs.get(str(oid))
                    raw_name = (obj_el.attrib.get("name") if obj_el is not None else "") or f"part_{idx}"
                    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in raw_name).strip("_") or f"part_{idx}"
                    parts.append((safe, tris))
        else:
            for oid, obj_el in objs.items():
                tris = []
                collect_object_tris(zf, root_model, oid, identity_matrix(), cache, tris)
                if tris:
                    parts.append((f"object_{oid}", tris))

    if not parts:
        print("Error: no triangle geometry found in .3mf archive.", file=sys.stderr)
        sys.exit(1)

    stem = os.path.splitext(os.path.basename(args.input_3mf))[0]
    if args.split:
        out_dir = args.output or f"{stem}_stl_parts"
        os.makedirs(out_dir, exist_ok=True)
        for idx, (name, tris) in enumerate(parts, 1):
            if args.seat_z0:
                tris = seat_on_z0(tris)
            out_path = os.path.join(out_dir, f"{idx:02d}_{name}.stl")
            write_binary_stl(out_path, tris)
            print(f"Wrote {out_path} ({len(tris):,} triangles)")
    else:
        merged = [t for _, tris in parts for t in tris]
        if args.seat_z0:
            merged = seat_on_z0(merged)
        out_path = args.output or f"{stem}.stl"
        write_binary_stl(out_path, merged)
        print(f"Wrote {out_path} ({len(merged):,} triangles from {len(parts)} build item(s))")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Standalone .GLB -> Z-Up Millimeter-Scaled Binary .STL Converter (Zero External Dependencies).

Converts uncompressed glTF 2.0 (.glb) meshes into build-plate-ready binary .STL files:
  - Rotates glTF Y-up coordinates into 3D-printer Z-up coordinates
  - Scales the model uniformly to a target print height in millimeters (default: 150 mm)
  - Centers X/Y at origin and seats the lowest vertex cleanly on Z = 0

Need Draco / Meshopt decompression, live WebGL PBR/clay/wireframe inspection, 4K PBR texture
extraction, or direct public URL support for Meshy, Tripo3D, Hunyuan3D, Hi3D & Rodin?
Use the free browser tool at https://slicebridge.com/scan (zero install, zero login).
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import struct
import sys

COMPONENT_FMT = {
    5120: ('b', 1),  # BYTE
    5121: ('B', 1),  # UNSIGNED_BYTE
    5122: ('h', 2),  # SHORT
    5123: ('H', 2),  # UNSIGNED_SHORT
    5125: ('I', 4),  # UNSIGNED_INT
    5126: ('f', 4),  # FLOAT
}
TYPE_COUNT = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}


def read_accessor(gltf: dict, bin_blob: bytes, accessor_idx: int) -> list[tuple]:
    acc = gltf['accessors'][accessor_idx]
    if 'bufferView' not in acc:
        raise ValueError(f'Accessor {accessor_idx} has no bufferView (sparse/empty).')
    bv = gltf['bufferViews'][acc['bufferView']]
    fmt_char, comp_size = COMPONENT_FMT[acc['componentType']]
    num_comps = TYPE_COUNT[acc['type']]
    count = int(acc['count'])
    base_offset = int(bv.get('byteOffset', 0)) + int(acc.get('byteOffset', 0))
    elem_size = comp_size * num_comps
    stride = int(bv.get('byteStride', elem_size))
    fmt = f'<{num_comps}{fmt_char}'
    out = []
    for i in range(count):
        off = base_offset + i * stride
        out.append(struct.unpack_from(fmt, bin_blob, off))
    return out


def parse_glb_triangles(glb_path: Path) -> list[tuple[tuple[float, float, float], ...]]:
    data = glb_path.read_bytes()
    if len(data) < 20 or data[:4] != b'glTF':
        raise ValueError('Not a valid binary glTF 2.0 (.glb) file.')
    pos = 12
    gltf = None
    bin_blob = b''
    while pos + 8 <= len(data):
        chunk_len, chunk_type = struct.unpack_from('<II', data, pos)
        pos += 8
        chunk = data[pos : pos + chunk_len]
        pos += chunk_len
        if chunk_type == 0x4E4F534A:  # JSON
            gltf = json.loads(chunk.decode('utf-8'))
        elif chunk_type == 0x004E4942:  # BIN
            bin_blob = chunk
    if not gltf:
        raise ValueError('Missing JSON chunk in GLB.')
    exts = set(gltf.get('extensionsRequired', []) + gltf.get('extensionsUsed', []))
    if 'KHR_draco_mesh_compression' in exts or 'EXT_meshopt_compression' in exts:
        raise ValueError(
            'This GLB uses Draco or Meshopt compression. Open it in https://slicebridge.com/scan '
            'for instant in-browser Draco/Meshopt decoding and 1-click 150mm .STL export.'
        )

    tris: list[tuple[tuple[float, float, float], ...]] = []
    for mesh in gltf.get('meshes', []):
        for prim in mesh.get('primitives', []):
            if prim.get('mode', 4) != 4:
                continue
            attrs = prim.get('attributes', {})
            if 'POSITION' not in attrs:
                continue
            verts_raw = read_accessor(gltf, bin_blob, attrs['POSITION'])
            # Rotate glTF Y-up -> 3D Printer Z-up: (x, y, z) -> (x, -z, y)
            verts = [(float(v[0]), -float(v[2]), float(v[1])) for v in verts_raw]
            if 'indices' in prim:
                idxs = [x[0] for x in read_accessor(gltf, bin_blob, prim['indices'])]
            else:
                idxs = list(range(len(verts)))
            for i in range(0, len(idxs) - 2, 3):
                tris.append((verts[idxs[i]], verts[idxs[i + 1]], verts[idxs[i + 2]]))
    if not tris:
        raise ValueError('No triangle meshes found in GLB.')
    return tris


def write_scaled_binary_stl(tris: list[tuple], out_path: Path, height_mm: float) -> int:
    xs = [v[0] for tri in tris for v in tri]
    ys = [v[1] for tri in tris for v in tri]
    zs = [v[2] for tri in tris for v in tri]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    min_z, max_z = min(zs), max(zs)
    span_z = max(max_z - min_z, 1e-6)
    scale = float(height_mm) / span_z
    cx = (min_x + max_x) * 0.5
    cy = (min_y + max_y) * 0.5

    header = f'SliceBridge SliceScan STL ({int(height_mm)}mm Z-up) https://slicebridge.com/scan'.encode('ascii')[:80].ljust(80, b' ')
    chunks = [header, struct.pack('<I', len(tris))]
    for a, b, c in tris:
        va = ((a[0] - cx) * scale, (a[1] - cy) * scale, (a[2] - min_z) * scale)
        vb = ((b[0] - cx) * scale, (b[1] - cy) * scale, (b[2] - min_z) * scale)
        vc = ((c[0] - cx) * scale, (c[1] - cy) * scale, (c[2] - min_z) * scale)
        ux, uy, uz = vb[0] - va[0], vb[1] - va[1], vb[2] - va[2]
        vx, vy, vz = vc[0] - va[0], vc[1] - va[1], vc[2] - va[2]
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        nlen = math.sqrt(nx * nx + ny * ny + nz * nz) or 1.0
        chunks.append(struct.pack('<12fH', nx / nlen, ny / nlen, nz / nlen, *va, *vb, *vc, 0))
    out_path.write_bytes(b''.join(chunks))
    return len(tris)


def main() -> int:
    ap = argparse.ArgumentParser(description='Convert uncompressed .GLB to Z-up mm-scaled binary .STL')
    ap.add_argument('input', type=Path, help='Input .glb file')
    ap.add_argument('-o', '--output', type=Path, default=None, help='Output .stl path')
    ap.add_argument('--height-mm', type=float, default=150.0, help='Target print height in mm (default: 150)')
    args = ap.parse_args()
    out = args.output or args.input.with_name(f'{args.input.stem}_{int(args.height_mm)}mm.stl')
    tris = parse_glb_triangles(args.input)
    count = write_scaled_binary_stl(tris, out, args.height_mm)
    print(f'Wrote {count} triangles ({args.height_mm:.0f}mm Z-up) -> {out}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

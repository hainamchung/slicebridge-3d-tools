#!/usr/bin/env python3
"""Extract embedded 4K/2K PBR texture maps from a binary glTF 2.0 (.glb) file.

Zero third-party dependencies (pure Python stdlib: struct, json, pathlib).
Useful for inspecting Tripo3D, Meshy, Hunyuan3D, Hi3D, and Rodin AI-3D models
before 3D printing, Blender shading, or Unreal/Unity import.

For web share links (Meshy / Tripo3D / Hunyuan3D / Hi3D / Rodin) or KTX2/BasisU/
Draco/Meshopt compressed .glb models, open them directly in the browser:
- Online 4K PBR Texture Extractor:
  https://slicebridge.com/scan/extract-4k-pbr-textures-from-glb-online-free
- 1-Second Browser URL-Prefix Trick (prepend slicebridge.com/ before any share URL):
  https://slicebridge.com/https://www.meshy.ai/s/6LXGR3
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
import tempfile
from pathlib import Path

GLB_MAGIC = b"glTF"
CHUNK_JSON = 0x4E4F534A
CHUNK_BIN = 0x004E4942

MIME_EXT = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/webp": ".webp",
    "image/ktx2": ".ktx2",
}


def parse_glb(data: bytes) -> tuple[dict, bytes]:
    if len(data) < 12 or data[:4] != GLB_MAGIC:
        raise ValueError("Not a valid binary glTF 2.0 (.glb) file")
    version, total_len = struct.unpack_from("<II", data, 4)
    if version != 2:
        raise ValueError(f"Unsupported glTF version: {version}")
    offset = 12
    gltf: dict = {}
    bin_chunk = b""
    while offset + 8 <= min(len(data), total_len):
        chunk_len, chunk_type = struct.unpack_from("<II", data, offset)
        offset += 8
        chunk_data = data[offset : offset + chunk_len]
        offset += chunk_len
        if chunk_type == CHUNK_JSON:
            gltf = json.loads(chunk_data.decode("utf-8"))
        elif chunk_type == CHUNK_BIN:
            bin_chunk = chunk_data
    return gltf, bin_chunk


def map_image_roles(gltf: dict) -> dict[int, list[str]]:
    tex_to_img: dict[int, int] = {}
    for idx, tex in enumerate(gltf.get("textures", [])):
        if "source" in tex:
            tex_to_img[idx] = int(tex["source"])
        elif "extensions" in tex and "KHR_texture_basisu" in tex["extensions"]:
            tex_to_img[idx] = int(tex["extensions"]["KHR_texture_basisu"]["source"])

    roles: dict[int, list[str]] = {}
    for m_idx, mat in enumerate(gltf.get("materials", [])):
        m_name = mat.get("name") or f"mat{m_idx}"
        pbr = mat.get("pbrMetallicRoughness", {})
        slots = [
            ("baseColor", pbr.get("baseColorTexture")),
            ("metallicRoughness", pbr.get("metallicRoughnessTexture")),
            ("normal", mat.get("normalTexture")),
            ("occlusion", mat.get("occlusionTexture")),
            ("emissive", mat.get("emissiveTexture")),
        ]
        for slot_name, ref in slots:
            if isinstance(ref, dict) and "index" in ref:
                img_idx = tex_to_img.get(int(ref["index"]))
                if img_idx is not None:
                    roles.setdefault(img_idx, []).append(f"{m_name}_{slot_name}")
    return roles


def extract_textures(glb_path: Path, out_dir: Path | None = None) -> list[dict]:
    gltf, bin_chunk = parse_glb(glb_path.read_bytes())
    images = gltf.get("images", [])
    views = gltf.get("bufferViews", [])
    roles = map_image_roles(gltf)
    results: list[dict] = []

    if out_dir is not None:
        out_dir.mkdir(parents=True, exist_ok=True)

    for idx, img in enumerate(images):
        mime = img.get("mimeType", "application/octet-stream")
        ext = MIME_EXT.get(mime, ".bin")
        role_tag = "_".join(roles.get(idx, [img.get("name") or f"texture_{idx}"]))
        safe_tag = "".join(c if c.isalnum() or c in "-_" else "_" for c in role_tag)[:64]
        filename = f"{idx:02d}_{safe_tag}{ext}"

        if "bufferView" not in img:
            results.append({"index": idx, "mime": mime, "bytes": 0, "file": None, "note": "external_uri"})
            continue

        bv = views[int(img["bufferView"])]
        byte_offset = int(bv.get("byteOffset", 0))
        byte_length = int(bv["byteLength"])
        raw = bin_chunk[byte_offset : byte_offset + byte_length]
        written: str | None = None
        if out_dir is not None:
            target = out_dir / filename
            target.write_bytes(raw)
            written = str(target)

        results.append({
            "index": idx,
            "roles": roles.get(idx, []),
            "mime": mime,
            "bytes": len(raw),
            "file": written,
        })
    return results


def _run_self_test() -> int:
    # Minimal valid 1x1 PNG bytes embedded inside a synthesized GLB 2.0
    png_1x1 = (
        b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
        b"\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\x0cIDATx\x9cc`\x00\x00"
        b"\x00\x02\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82"
    )
    bin_pad = png_1x1 + b"\x00" * ((4 - (len(png_1x1) % 4)) % 4)
    gltf = {
        "asset": {"version": "2.0"},
        "buffers": [{"byteLength": len(png_1x1)}],
        "bufferViews": [{"buffer": 0, "byteOffset": 0, "byteLength": len(png_1x1)}],
        "images": [{"bufferView": 0, "mimeType": "image/png", "name": "hero_albedo"}],
        "textures": [{"source": 0}],
        "materials": [{"name": "armor", "pbrMetallicRoughness": {"baseColorTexture": {"index": 0}}}],
    }
    json_bytes = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    json_pad = json_bytes + b" " * ((4 - (len(json_bytes) % 4)) % 4)
    total_len = 12 + 8 + len(json_pad) + 8 + len(bin_pad)
    glb = (
        GLB_MAGIC
        + struct.pack("<II", 2, total_len)
        + struct.pack("<II", len(json_pad), CHUNK_JSON)
        + json_pad
        + struct.pack("<II", len(bin_pad), CHUNK_BIN)
        + bin_pad
    )
    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "test.glb"
        out = Path(tmp) / "textures"
        p.write_bytes(glb)
        res = extract_textures(p, out)
        assert len(res) == 1, f"Expected 1 texture, got {len(res)}"
        assert res[0]["bytes"] == len(png_1x1), "Extracted byte length mismatch"
        assert res[0]["roles"] == ["armor_baseColor"], f"Unexpected roles: {res[0]['roles']}"
        assert Path(res[0]["file"]).read_bytes() == png_1x1, "Extracted PNG bytes corrupted"
    print("CLI_PBR_EXTRACT_SELF_TEST=PASS (1/1 embedded PNG texture extracted cleanly)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract embedded PBR textures from a .glb file (zero deps).")
    parser.add_argument("glb", nargs="?", help="Input .glb file path")
    parser.add_argument("-o", "--out", default="textures_out", help="Output directory (default: textures_out)")
    parser.add_argument("--list-only", action="store_true", help="Inspect embedded textures without writing files")
    parser.add_argument("--self-test", action="store_true", help="Run built-in binary GLB self-test")
    args = parser.parse_args()

    if args.self_test:
        return _run_self_test()
    if not args.glb:
        parser.print_help()
        return 1

    out_dir = None if args.list_only else Path(args.out)
    items = extract_textures(Path(args.glb), out_dir)
    print(json.dumps(items, indent=2))
    print(
        "\nTip: For KTX2/Draco/Meshopt web models or direct Tripo3D/Meshy/Rodin URLs, use:\n"
        "  https://slicebridge.com/scan/extract-4k-pbr-textures-from-glb-online-free\n"
        "  1-sec URL prefix demo: https://slicebridge.com/https://www.meshy.ai/s/6LXGR3"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

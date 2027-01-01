# SliceBridge 3D Tools — Free AI 3D `.GLB → .STL` & Multi-Color `.3MF` Utilities

Free browser utilities, 1-click Userscript, Browser Bookmarklet, and standalone Python CLI for 3D printing makers (available natively in **15 languages** at **[slicebridge.com](https://slicebridge.com)**).

- **SliceScan ([slicebridge.com/scan](https://slicebridge.com/scan)):** No Pro plan needed — inspect public 3D models from **Meshy, Tripo3D, Hunyuan3D, Hi3D/Hitem3D & Hyper3D Rodin** right in your browser (with Draco & Meshopt decoding), download raw `.GLB` free forever, extract embedded 4K PBR textures, and export **100/150/200 mm Z-up print-ready `.STL` / `.OBJ`** in 1 click without opening Blender.
- **⚡ 1-Second URL-Prefix Trick:** Prepend `slicebridge.com/` directly in front of any public Meshy or Tripo3D URL in your browser bar (e.g. `https://slicebridge.com/https://www.meshy.ai/s/6LXGR3`) to jump straight into live 3D inspection & `.STL` export!
- **SliceBridge AI Studio ([slicebridge.com/studio](https://slicebridge.com/studio)):** Free single-file multi-color `.3MF` converter for **Flashforge** (`Creator 5 Pro`, `Creator 5`, `AD5X`, `AD5M`) and **Snapmaker** (`U1`, `J1s`, `Artisan`, `A350`) — keeps **editable `.3MF` text truly editable** instead of baking text into static mesh, preserves native slicer settings (`Keep Your Settings`), and fixes `"Invalid values found in the 3MF"` errors.

---

## 1. 1-Click Browser Userscript (Tampermonkey / Violentmonkey)

Adds a lightweight floating **`⚡ Open in SliceScan (.GLB → .STL)`** button on public Meshy, Tripo3D, Hunyuan3D, Hi3D/Hitem3D, and Hyper3D Rodin showcase pages.

👉 **[Click here to install `slicescan-quick-open.user.js` (1-Click Raw Install)](https://raw.githubusercontent.com/hainamchung/slicebridge-3d-tools/main/userscripts/slicescan-quick-open.user.js)**

*(Requires [Tampermonkey](https://www.tampermonkey.net/) or [Violentmonkey](https://violentmonkey.github.io/). Zero tracking, MIT licensed, opens `https://slicebridge.com/scan?url=...` in a new tab.)*

---

## 2. Zero-Install Browser Bookmarklet

Create a new bookmark in Chrome, Firefox, Edge, Safari, or Brave and paste this as the URL — then click it on any public AI 3D model page:

```javascript
javascript:void(window.open('https://slicebridge.com/scan?src=bookmarklet&url='+encodeURIComponent(location.href),'_blank'))
```

---

## 3. Standalone Python CLI: `.GLB → 150mm Z-Up Binary .STL`

Pure Python 3 standard library (zero `pip` packages needed) for uncompressed `.glb` files:

```bash
python3 tools/glb_to_stl_mm.py my_model.glb --height-mm 150 -o my_model_150mm.stl
```

What it does automatically:
1. Rotates glTF **Y-up** coordinates to 3D-printer **Z-up** (no more sideways figurines in your slicer).
2. Uniformly scales to your target millimeter print height (`100mm`, `150mm`, `200mm`, etc.).
3. Centers X/Y at `0, 0` and seats the bottom cleanly on `Z = 0`.

> **Tip:** If your `.glb` uses **Draco** or **Meshopt** compression (common on Tripo3D, Rodin & Hunyuan3D), drop it directly into **[slicebridge.com/scan](https://slicebridge.com/scan)** for instant in-browser WebGL decoding, 4K PBR texture extraction, and 1-click `.STL` / `.OBJ` export.

### 3b. Standalone Python CLI: Bambu / MakerWorld `.3MF → Binary .STL` (Merged or `--split`)

Extract clean binary `.STL` geometry from Bambu Studio, MakerWorld, PrusaSlicer, or OrcaSlicer `.3MF` project files (including `3D/Objects/*.model` sub-assemblies and 4×3 affine transforms) using only Python 3 stdlib:

```bash
# Single merged .STL seated on Z=0 for Cura, Chitubox, Lychee, or PrusaSlicer
python3 tools/extract_3mf_to_stl.py makerworld_model.3mf --seat-z0 -o makerworld_model.stl

# Split every build-plate object into individual .STL files
python3 tools/extract_3mf_to_stl.py makerworld_model.3mf --split --seat-z0 -o ./stl_parts
```

*(Prefer zero-install browser conversion or color-based split `.STL`s? Use **[slicebridge.com/convert/3mf-to-stl](https://slicebridge.com/convert/3mf-to-stl)** — single files are 100% free forever.)*

### 3c. Standalone Python CLI: Anycubic Kobra S1 / Dual ACE 2 Pro (8-Color) `.3MF` Inspector

Verify 8-slot Dual ACE 2 Pro `filament_settings_id`, `filament_map_mode`, `filament_maps`, and `250×250mm` bed compatibility before opening Bambu / MakerWorld `.3MF` files in Anycubic Slicer Next:

```bash
python3 tools/inspect_anycubic_kobra_s1_3mf.py my_project.3mf
```

### 3d. Standalone Python CLI: Batch Local `.GLB → 150mm Z-Up Binary .STL` Converter

Batch-convert an entire directory of uncompressed local `.glb` files (Y-up → Z-up, centered X/Y, seated on `Z = 0`, scaled to 150mm) with `--json` output and automatic Draco/Meshopt fallback links:

```bash
python3 tools/batch_glb_to_stl_mm.py ./my_glb_models --height-mm 150 -o ./stl_ready --json
```

*(For Draco/Meshopt-compressed local `.glb` / `.gltf` files or zero-install browser conversion, use **[slicebridge.com/scan/local-glb-gltf-file-to-stl-z-up-mm-converter](https://slicebridge.com/scan/local-glb-gltf-file-to-stl-z-up-mm-converter)**.)*

---

## 4. Localized Web Tools & Guides (12 Markets)

| Language | SliceScan (AI 3D `.GLB → .STL`) | `.3MF` Converter Studio | Local Guide |
|---|---|---|---|
| 🇺🇸 English | [slicebridge.com/scan](https://slicebridge.com/scan) | [slicebridge.com/studio](https://slicebridge.com/studio) | [Cura / Chitubox / Lychee `.3MF → .STL`](guides/open-makerworld-3mf-in-cura-chitubox-lychee.md) |
| 🇧🇷 Português (BR) | [slicebridge.com/pt/scan](https://slicebridge.com/pt/scan) | [slicebridge.com/pt/studio](https://slicebridge.com/pt/studio) | [Guia PT-BR](guides/pt-br-baixar-meshy-tripo-stl-gratis.md) |
| 🇪🇸 Español | [slicebridge.com/es/scan](https://slicebridge.com/es/scan) | [slicebridge.com/es/studio](https://slicebridge.com/es/studio) | [Guía ES](guides/es-descargar-meshy-tripo-stl-gratis.md) |
| 🇩🇪 Deutsch | [slicebridge.com/de/scan](https://slicebridge.com/de/scan) | [slicebridge.com/de/studio](https://slicebridge.com/de/studio) | [Anleitung DE](guides/de-meshy-tripo-3d-modelle-stl-kostenlos.md) |
| 🇫🇷 Français | [slicebridge.com/fr/scan](https://slicebridge.com/fr/scan) | [slicebridge.com/fr/studio](https://slicebridge.com/fr/studio) | [Guide FR](guides/fr-telecharger-meshy-tripo-stl-gratuit.md) |
| 🇮🇹 Italiano | [slicebridge.com/it/scan](https://slicebridge.com/it/scan) | [slicebridge.com/it/studio](https://slicebridge.com/it/studio) | [Guida IT](guides/it-scaricare-meshy-tripo-stl-gratis.md) |
| 🇵🇱 Polski | [slicebridge.com/pl/scan](https://slicebridge.com/pl/scan) | [slicebridge.com/pl/studio](https://slicebridge.com/pl/studio) | [Poradnik PL](guides/pl-pobierz-meshy-tripo-stl-za-darmo.md) |
| 🇯🇵 日本語 | [slicebridge.com/ja/scan](https://slicebridge.com/ja/scan) | [slicebridge.com/ja/studio](https://slicebridge.com/ja/studio) | [日本語ガイド](guides/ja-meshy-tripo-glb-stl-free.md) |
| 🇰🇷 한국어 | [slicebridge.com/ko/scan](https://slicebridge.com/ko/scan) | [slicebridge.com/ko/studio](https://slicebridge.com/ko/studio) | [한국어 가이드](guides/ko-meshy-tripo-glb-stl-free.md) |
| 🇮🇩 Bahasa Indonesia | [slicebridge.com/id/scan](https://slicebridge.com/id/scan) | [slicebridge.com/id/studio](https://slicebridge.com/id/studio) | [Panduan ID](guides/id-unduh-model-3d-meshy-tripo-stl-gratis.md) |
| 🇳🇱 Nederlands | [slicebridge.com/nl/scan](https://slicebridge.com/nl/scan) | [slicebridge.com/nl/studio](https://slicebridge.com/nl/studio) | [Handleiding NL](guides/nl-meshy-tripo-3d-modellen-stl-gratis.md) |
| 🇹🇷 Türkçe | [slicebridge.com/tr/scan](https://slicebridge.com/tr/scan) | [slicebridge.com/tr/studio](https://slicebridge.com/tr/studio) | [Kılavuz TR](guides/tr-meshy-tripo-ucretsiz-stl-indirme.md) |

---

## 5. Free Maker Tools & Troubleshooting Guides on SliceBridge
- **🇪🇸 Guía ES — Extraer Modelos 3D de una Web (AIMIA, Tripo3D, Meshy, Hunyuan3D → `.STL 150 mm`) + `.3MF` Multicolor:** [guides/es-extraer-modelo-3d-web-aimia-tripo3d-a-stl-150mm.md](guides/es-extraer-modelo-3d-web-aimia-tripo3d-a-stl-150mm.md) | [SliceScan ES](https://slicebridge.com/es/scan) | [AIMIA → STL](https://slicebridge.com/scan/aimia-makerworld-ai-3d-scanner-glb-to-150mm-stl) | [Extraer 3D Web](https://slicebridge.com/scan/extract-3d-model-from-website-online-to-stl)
- **Anycubic Kobra S1 / Dual ACE 2 Pro (8-Color) `.3MF` CLI Inspector (Zero-Dependency Python):** [tools/inspect_anycubic_kobra_s1_3mf.py](tools/inspect_anycubic_kobra_s1_3mf.py) | [Kobra S1 8-Color Guide](https://slicebridge.com/convert/anycubic-kobra-s1-dual-ace-pro-8-color-3mf-to-stl) | [Snapmaker Orca v2 Guide](https://slicebridge.com/convert/snapmaker-orca-v2-full-spectrum-multicolor-3mf)
- **🇩🇪 Anleitung DE — Bambu / MakerWorld `.3MF` & KI-3D `.GLB → 150 mm Z-up .STL` (Clay-Mode Check + 1s-Trick):** [guides/de-bambu-3mf-und-ki-3d-glb-in-stl-umwandeln.md](guides/de-bambu-3mf-und-ki-3d-glb-in-stl-umwandeln.md) | [SliceScan DE](https://slicebridge.com/de/scan) | [Studio DE](https://slicebridge.com/de/studio)
- **Bambu Lab P3C/H2C & MakerWorld `.3MF` → Snapmaker U1 / Elegoo Centauri 2 `.STL` + Download `.GLB` from Link:** [guides/bambu-p3c-h2c-elegoo-centauri-2-3mf-to-stl-and-u1.md](guides/bambu-p3c-h2c-elegoo-centauri-2-3mf-to-stl-and-u1.md) | [P3C/H2C → U1](https://slicebridge.com/convert/bambu-lab-p3c-h2c-3mf-to-snapmaker-u1-flashforge) | [Elegoo Centauri 2](https://slicebridge.com/convert/elegoo-centauri-2-makerworld-3mf-to-stl) | [Download GLB from Link](https://slicebridge.com/scan/download-glb-file-from-link) | [Hunyuan3D/Hi3D Clay Check](https://slicebridge.com/scan/hunyuan3d-hi3d-clay-mode-check-glb-to-stl)
- **Pre-Slice `.GLB` Clay & Printability CLI Inspector (Zero-Dependency Python):** [tools/inspect_glb_clay_stats.py](tools/inspect_glb_clay_stats.py) — catches 1.8mm meter-scale specks, Y-up rotation, Draco/Meshopt compression & low-poly baked-texture traps before slicing
- **🇧🇷 Guia PT-BR — Figuras Anime & Miniaturas IA (Meshy / Tripo3D / Rodin → `.STL 150mm` Resina 8K):** [guides/pt-br-figuras-anime-resina-meshy-tripo3d-stl-150mm.md](guides/pt-br-figuras-anime-resina-meshy-tripo3d-stl-150mm.md) | [SliceScan PT-BR](https://slicebridge.com/pt/scan)
- **⚡ 1-Second URL-Prefix Trick:** Prepend `slicebridge.com/` before any public Meshy/Tripo/Hunyuan/Rodin link — e.g. `https://slicebridge.com/https://www.meshy.ai/s/6LXGR3`
- **Tripo3D / Meshy Dragon & Monster `.GLB → 32mm/150mm Tabletop .STL`:** [guides/tripo3d-dragon-monster-glb-to-tabletop-stl.md](guides/tripo3d-dragon-monster-glb-to-tabletop-stl.md) | [Web Guide](https://slicebridge.com/scan/tripo3d-monster-dragon-tabletop-miniature-stl)
- **Fix `"Isolated Objects Detected"` `.3MF`, Copy OrcaSlicer Filament Profiles to Flash Studio & AD5X vs Kobra X:** [guides/fix-isolated-objects-3mf-and-orcaslicer-to-flash-studio.md](guides/fix-isolated-objects-3mf-and-orcaslicer-to-flash-studio.md) | [Isolated 3MF Fix](https://slicebridge.com/convert/fix-bambu-studio-isolated-objects-detected-3mf) | [Orca -> Flash Studio](https://slicebridge.com/convert/copy-filament-profiles-orcaslicer-to-flash-studio) | [AD5X vs Kobra X](https://slicebridge.com/compare/flashforge-ad5x-vs-anycubic-kobra-x-multicolor)
- **Tripo3D vs Meshy vs Hunyuan3D Free `.GLB → 150mm .STL` Comparison:** [guides/tripo3d-vs-meshy-vs-hunyuan3d-free-stl-export.md](guides/tripo3d-vs-meshy-vs-hunyuan3d-free-stl-export.md) | [Full Web Benchmark](https://slicebridge.com/scan/tripo3d-vs-meshy-vs-hunyuan3d-3d-printing)
- **Convert Bambu / MakerWorld `.3MF` for Cura, Chitubox, Lychee & Elegoo:** [guides/bambu-3mf-to-cura-chitubox-lychee-workflow.md](guides/bambu-3mf-to-cura-chitubox-lychee-workflow.md) | [Web Extractor](https://slicebridge.com/convert/bambu-3mf-to-cura-chitubox-lychee-stl)
- **Free `.GLB → .STL` Converter Without Blender:** https://slicebridge.com/scan/free-glb-to-stl-converter-without-blender
- **Open MakerWorld / Bambu `.3MF` in Cura, Chitubox, Lychee & PrusaSlicer:** [guides/open-makerworld-3mf-in-cura-chitubox-lychee.md](guides/open-makerworld-3mf-in-cura-chitubox-lychee.md)
- **Fix Anycubic Kobra 3/S1 `"Invalid values found in the 3MF"` & Snapmaker U1 Guide:** [guides/anycubic-kobra-3-snapmaker-u1-invalid-3mf-fix.md](guides/anycubic-kobra-3-snapmaker-u1-invalid-3mf-fix.md)
- **Convert Rodin / Hunyuan3D / Tripo3D Chibi Anime Figures (`.GLB → 150mm .STL`):** [guides/rodin-hunyuan-chibi-anime-glb-to-resin-stl.md](guides/rodin-hunyuan-chibi-anime-glb-to-resin-stl.md)
- **3MF Multi-Color Converter (Flashforge / Snapmaker):** https://slicebridge.com/studio
- **Universal `.3MF → .STL` & Split-Color `.STL` Extractor:** https://slicebridge.com/convert/3mf-to-stl
- **SliceScan AI 3D Inspector & `.GLB → .STL`:** https://slicebridge.com/scan
- **Filament Dryers Compared (Polymaker PolyDryer vs Creality Space Pi vs SUNLU S4):** https://slicebridge.com/compare/polymaker-polydryer-vs-creality-space-pi-vs-sunlu-s4 (15% OFF Polymaker code `SLICEBRIDGE`: https://slicebridge.com/go/polymaker-store)
- **Creality Space Pi vs SUNLU S2 vs S4 Dryer Lab Comparison:** https://slicebridge.com/compare/creality-space-pi-vs-sunlu-s2-vs-s4
- **AMS vs 4-Head Purge Waste Calculator:** https://slicebridge.com/tools/purge-waste-calculator
- **3D Print & Etsy Profit Calculator:** https://slicebridge.com/tools/print-cost-calculator
- **3MF Error Fixer:** https://slicebridge.com/tools/3mf-error-fixer

## License
MIT — free to fork, star, and share. Always respect original model creator licenses when downloading public AI 3D assets.
- [Anycubic Kobra S1 / Kobra X (ACE Pro 4–8 Color) & Elegoo Centauri Carbon 1/2 Multicolor `.3MF` -> `.STL` Guide](guides/anycubic-kobra-s1-kobra-x-elegoo-centauri-carbon-2-multicolor-3mf-to-stl.md)
- [FR: Convertir un `.3MF` MakerWorld et un `.GLB` IA en `.STL` 150mm Gratuitement](guides/fr-convertir-3mf-makerworld-et-glb-ia-en-stl-150mm-gratuit.md)

## Latest Workflow Guide
- [Tripo3D URL, Local .GLB & Bambu Lab P2S .3MF to .STL Workflow](guides/tripo3d-bambu-p2s-glb-3mf-to-stl-workflow.md)
- [🇧🇷🇪🇸 PT-BR & Español: Tripo3D / GLB Local e Bambu Lab P2S `.3MF` para `.STL` 150mm Grátis](guides/pt-br-es-tripo3d-glb-bambu-p2s-3mf-para-stl.md)
- [Batch Local `.GLB → 150mm Z-Up Binary .STL` Python CLI (Zero Dependencies)](tools/batch_glb_to_stl_mm.py)

- [Extract Embedded 4K/2K PBR Textures (`BaseColor`, `Normal`, `Roughness`) from `.GLB` Python CLI (Zero Dependencies)](tools/extract_glb_pbr_textures.py)
- [🇩🇪🇮🇹 Deutsch & Italiano: Flashforge AD5X `.3MF` & Tripo3D 4K PBR `.GLB -> 150mm .STL` Guide](guides/de-it-flashforge-ad5x-tripo3d-4k-pbr-glb-zu-stl.md)

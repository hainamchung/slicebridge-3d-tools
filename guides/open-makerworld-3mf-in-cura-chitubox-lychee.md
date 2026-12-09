# How to Open MakerWorld / Bambu Studio `.3MF` Files in Cura, Chitubox, Lychee & PrusaSlicer (Free `.3MF → .STL`)

Many `.3MF` downloads from **MakerWorld** are Bambu Studio *Project Files* (not plain geometry `.3MF` files). They bundle Bambu-specific XML (`Metadata/model_settings.config`, `Metadata/project_settings.config`, nested `3D/Objects/*.model` sub-assemblies, and printer-specific filament paint attributes) that cause **UltiMaker Cura, Chitubox, Lychee Slicer, Elegoo Satellite, Creality Print, and PrusaSlicer** to show:

- *"Invalid file / failed to load .3MF"*
- *"Invalid values found in the 3MF"*
- Empty build plate or missing multi-part sub-meshes
- Printer profile overwritten by Bambu A1 / P1S / X1C settings

---

## Method 1: Instant Free Browser `.3MF → .STL` (No Install, Zero Sign-Up)

1. Open **[SliceBridge Universal `.3MF → .STL` Converter](https://slicebridge.com/convert/3mf-to-stl)** (single files are **100% free forever**).
2. Drop your MakerWorld or Bambu Studio `.3MF` file.
3. Choose:
   - **Merged `.STL`** — ready immediately for **Cura, PrusaSlicer, Chitubox, or Lychee Slicer**.
   - **Split Multi-Color `.STL` Parts** ([slicebridge.com/convert/split-multicolor-3mf-to-stl](https://slicebridge.com/convert/split-multicolor-3mf-to-stl)) — extracts separate color/extruder meshes so you can assign filaments manually or print individual parts in resin/FDM without an AMS!
   - **Flashforge / Snapmaker Multi-Color `.3MF`** ([slicebridge.com/studio](https://slicebridge.com/studio)) — keeps all 4-head / multi-color assignments and editable `.3MF` text intact for **Flashforge Creator 5 / AD5X** and **Snapmaker U1**.

---

## Method 2: Pure Python 3 CLI (Zero Dependencies)

Prefer running locally in your terminal or print-farm pipeline? Use [`tools/extract_3mf_to_stl.py`](../tools/extract_3mf_to_stl.py) included in this repository (Python 3 standard library only — zero `pip install` needed):

```bash
# Export merged binary .STL seated cleanly on Z=0 for Cura / Chitubox / Lychee
python3 tools/extract_3mf_to_stl.py makerworld_model.3mf --seat-z0 -o makerworld_model.stl

# Split every build-plate object into individual .STL files
python3 tools/extract_3mf_to_stl.py makerworld_model.3mf --split --seat-z0 -o ./stl_parts
```

It automatically resolves Bambu Studio's `3D/Objects/*.model` component references and 4×3 affine transform matrices so multi-part assemblies keep their exact alignment.

---

## Bonus: Printing AI-3D Models (Meshy, Tripo3D, Hunyuan3D, Rodin) in Chitubox / Lychee / Cura?

Use the **1-Second URL-Prefix Trick** — prepend `slicebridge.com/` directly in front of any public AI-3D share link in your browser bar:

```text
https://slicebridge.com/https://www.meshy.ai/s/6LXGR3
```

**[SliceScan](https://slicebridge.com/scan)** decodes Draco/Meshopt `.GLB` files in your browser, rotates glTF **Y-up → Z-up**, scales to **100 / 150 / 200 mm**, and exports a clean binary `.STL` free — ready to hollow and support in **Chitubox** or **Lychee Slicer**.

---

### Related Free Tools on SliceBridge
- **Universal `.3MF → .STL`:** https://slicebridge.com/convert/3mf-to-stl
- **Split Multi-Color `.3MF` to Separate `.STL`s:** https://slicebridge.com/convert/split-multicolor-3mf-to-stl
- **Open MakerWorld `.3MF` in Cura & PrusaSlicer Guide:** https://slicebridge.com/convert/open-makerworld-3mf-in-cura-prusaslicer
- **Multi-Color `.3MF` Converter (Flashforge / Snapmaker):** https://slicebridge.com/studio
- **SliceScan AI-3D `.GLB → .STL` Inspector:** https://slicebridge.com/scan

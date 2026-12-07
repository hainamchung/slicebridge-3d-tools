# Convert Hyper3D Rodin, Hunyuan3D 2.0, Tripo3D & Meshy Chibi Anime Figures (`.GLB`) to 150mm Resin & FDM `.STL`

AI 3D generators (**Hyper3D Rodin**, **Tencent Hunyuan3D 2.0**, **Tripo3D Studio**, **Meshy AI**, and **Hi3D/Hitem3D**) export Draco/Meshopt-compressed `.GLB` files oriented **Y-up** in **meter units** (~`1.5 mm` tall lying sideways in Chitubox, Lychee, OrcaSlicer, Bambu Studio, and Cura).

---

## ⚡ The 1-Second Browser URL-Prefix Trick (Zero Install, Zero Blender)

While viewing **any** public AI 3D share link (Meshy, Tripo3D, Hunyuan3D, Hi3D, or Rodin), simply type **`slicebridge.com/`** right before `https://` in your browser address bar:

```text
https://slicebridge.com/https://www.meshy.ai/s/6LXGR3
```

Or drop any local `.GLB` file directly into **[SliceScan (`slicebridge.com/scan`)](https://slicebridge.com/scan/rodin-hunyuan-chibi-anime-figure-glb-to-stl)**:
1. Decodes **Draco & Meshopt** `.GLB` geometry right inside WebGL (no Blender add-ons required).
2. Auto-rotates **Y-up → 3D-printer Z-up** and grounds the character's feet flat on **`Z = 0`**.
3. Scales cleanly to **`100 mm`**, **`150 mm`**, or **`200 mm`** binary `.STL` / `.OBJ` and unpacks embedded **4K PBR BaseColor/Normal/Metallic/Roughness** texture maps (great as color reference sheets when hand-painting resin garage kits!).

---

## Slicer Checklist: Chibi Anime Figures & Character Busts (8K SLA Resin vs FDM)

| Target Scale | Best Process | Recommended Settings | Key Survival Tip |
|---|---|---|---|
| **75–100 mm Chibi / Mini** | 8K / 12K MSLA Resin | `0.03–0.05 mm` layer | Tilt `30–35°` backward so support nibs hide behind hair & cape |
| **120–150 mm Anime Display** | SLA Resin or Fine FDM | `0.05 mm` SLA / `0.12 mm` FDM | Hollow SLA at `2.2 mm` wall + two `3 mm` drain holes under soles |
| **150–200 mm Portrait Bust** | FDM Matte PLA | `0.4 mm` nozzle, Arachne walls | Dried **Matte PLA** (`50 °C` / 4h) hides FDM layer lines dramatically better |
| **No Resin Printer at Home** | Print-on-Demand | Industrial 8K SLA / WJP | Export free 150mm `.STL` in SliceScan → upload for industrial resin shipping |

### Quick Base-Stability Trick for Top-Heavy Chibis
If a chibi character has an oversized head and thin ankles, right-click the build plate in **OrcaSlicer**, **Bambu Studio**, or **Chitubox**, choose **Add Primitive → Cylinder** (`4 mm` tall), overlap the shoes by `0.4 mm`, and merge before slicing.

---

## Related Free SliceBridge Workflows
- **[Chibi & Anime Figure .GLB → 150mm .STL Guide](https://slicebridge.com/scan/rodin-hunyuan-chibi-anime-figure-glb-to-stl)**
- **[Download Public Meshy Models as 150mm .STL Without Pro](https://slicebridge.com/scan/download-meshy-stl-without-pro)**
- **[CLI Python Converter (`tools/glb_to_stl_mm.py`)](../tools/glb_to_stl_mm.py)** (pure Python stdlib for uncompressed `.glb`)

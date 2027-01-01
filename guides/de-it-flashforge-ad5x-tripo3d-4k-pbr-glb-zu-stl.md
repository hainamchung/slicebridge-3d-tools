# Flashforge AD5X / Creator 5 (.3MF) & Tripo3D 4K PBR (.GLB -> 150mm .STL) — Deutsch & Italiano Workflow Guide

> **1-Sekunden URL-Trick / Trucco URL da 1 secondo:**  
> Setze einfach **`slicebridge.com/`** direkt vor jeden öffentlichen Meshy-, Tripo3D-, Hunyuan3D-, Hi3D- oder Rodin-Link — Live-Demo im Browser:  
> **https://slicebridge.com/https://www.meshy.ai/s/6LXGR3**

---

## 🇩🇪 Deutsch: Bambu Studio `.3MF` für Flashforge AD5X & Creator 5 + Tripo3D `.GLB` in 150mm `.STL` & 4K PBR

1. **Bambu Studio & MakerWorld `.3MF` auf Flashforge AD5X / Creator 5 (ohne `"Invalid values found in the 3MF"`):**
   - Lade deine MakerWorld-`.3MF` kostenlos in **[SliceBridge Studio (DE)](https://slicebridge.com/de/studio)** hoch oder nutze die spezialisierten Workflows:
     - [Bambu Studio mit Flashforge AD5X nutzen](https://slicebridge.com/convert/use-bambu-studio-with-flashforge-ad5x)
     - [Kostenloser Flashforge `.3MF`-Konverter Online](https://slicebridge.com/convert/flashforge-3mf-file-converter-free-online)
     - [MakerWorld `.3MF` in `.STL` (Merged oder Split-by-Color ZIP für Cura/PrusaSlicer/Chitubox)](https://slicebridge.com/convert/3mf-to-stl)
   - Vorteil: Editierbarer 3D-Text (`text_shape`) bleibt editierbar und deine eigenen Druckprofile (`Keep Your Settings`) werden nicht überschrieben.

2. **Tripo3D / Meshy / Rodin Figuren (`.GLB`) -> 150mm Z-Up Resin `.STL` & 4K PBR Texturen:**
   - **[SliceScan (Deutsch)](https://slicebridge.com/de/scan)** dreht Y-up `.GLB`-Dateien automatisch auf **Z-up (`Z = 0`)**, skaliert auf **150mm** und bietet **Clay- & Wireframe-Truth-Check** vor dem Resin-Druck.
   - **[Tripo3D Charakter-Büsten & Figuren zu 8K-Resin `.STL`](https://slicebridge.com/scan/tripo3d-character-bust-figurine-glb-to-resin-stl)**
   - **[4K PBR Texturen (`BaseColor`, `Normal`, `Roughness`) kostenlos aus `.GLB` extrahieren](https://slicebridge.com/scan/extract-4k-pbr-textures-from-glb-online-free)** — oder lokal per Zero-Dependency-Skript: `python3 tools/extract_glb_pbr_textures.py model.glb -o textures_out`

---

## 🇮🇹 Italiano: `.3MF` MakerWorld su Flashforge AD5X / Cura + Tripo3D `.GLB` in `.STL` 150mm e Texture PBR 4K

1. **Aprire file `.3MF` di Bambu Studio / MakerWorld su Flashforge AD5X, Creator 5, Cura e Chitubox:**
   - Usa gratis **[SliceBridge Studio (IT)](https://slicebridge.com/it/studio)** oppure:
     - [Usare Bambu Studio con Flashforge AD5X](https://slicebridge.com/convert/use-bambu-studio-with-flashforge-ad5x)
     - [Convertitore `.3MF` Flashforge Online Gratuito](https://slicebridge.com/convert/flashforge-3mf-file-converter-free-online)
     - [Estrarre `.STL` singolo o separato per colore (`.ZIP`) da `.3MF`](https://slicebridge.com/convert/3mf-to-stl)

2. **Modelli IA Tripo3D / Meshy / Rodin (`.GLB`) -> `.STL` 150mm Z-Up per Resina 8K + Mappe PBR 4K:**
   - Apri **[SliceScan (Italiano)](https://slicebridge.com/it/scan)** o scrivi `slicebridge.com/` davanti al link pubblico: **https://slicebridge.com/https://www.meshy.ai/s/6LXGR3**
   - Controlla sempre la geometria reale in **Modalità Argilla (Clay Mode)** prima di mandare in stampa su Chitubox o Lychee: [Guida Tripo3D Busti & Figurine -> `.STL` Resina](https://slicebridge.com/scan/tripo3d-character-bust-figurine-glb-to-resin-stl)
   - Scarica le mappe **BaseColor / Normal / Roughness 4K** senza Blender: [Estrattore Texture PBR 4K da `.GLB`](https://slicebridge.com/scan/extract-4k-pbr-textures-from-glb-online-free)

---

## Maker Resources & Partner Perks
- **15% OFF Polymaker Filament (Code `SLICEBRIDGE`):** https://slicebridge.com/go/polymaker-store
- **8K SLA Resin / Industrial Print-on-Demand (PCBWay `$10` Credit):** https://slicebridge.com/go/order-3d-print
- **Local Python CLIs in this Repo:** `tools/extract_glb_pbr_textures.py`, `tools/batch_glb_to_stl_mm.py`, `tools/extract_3mf_to_stl.py`, `tools/inspect_anycubic_kobra_s1_3mf.py`

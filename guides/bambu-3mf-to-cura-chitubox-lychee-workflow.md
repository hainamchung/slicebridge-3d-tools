# Convert Bambu Lab & MakerWorld `.3MF` Files for Cura, Chitubox, Lychee, Anycubic & Elegoo (`.STL` Merge or Multi-Color Split)

Downloaded a multi-color project from **MakerWorld** or exported a `.3MF` from **Bambu Studio** and hit one of these errors in **Cura, Chitubox, Lychee Slicer, Anycubic Slicer Next, or Elegoo Slicer**?

- *"File contains no models"* / empty build plate (Bambu packages geometry inside `3D/Objects/*.model` sub-assemblies via `<component>` references instead of a flat root mesh).
- *"Invalid values found in the 3MF"* or scale / bed-plate mismatch.
- Need separate per-color `.STL` files so you can paint, hollow, or slice parts individually in Chitubox / Lychee / Cura.

---

## Method 1 — Zero-Install Browser Converter & Color Splitter (Free Single-File)

1. Open **[slicebridge.com/convert/bambu-3mf-to-cura-chitubox-lychee-stl](https://slicebridge.com/convert/bambu-3mf-to-cura-chitubox-lychee-stl)** (or **[slicebridge.com/convert/3mf-to-stl](https://slicebridge.com/convert/3mf-to-stl)**).
2. Drop any Bambu Studio or MakerWorld `.3MF`.
3. Download either:
   - A clean **merged binary `.STL`** seated cleanly on `Z = 0` for Cura / PrusaSlicer / Chitubox / Lychee, OR
   - Clean **per-color / per-object split `.STL`s** ready for multi-plate resin/FDM slicing.

Need Flashforge (`Creator 5`, `Creator 5 Pro`, `AD5X`) or Snapmaker (`U1`, `J1s`, `Artisan`) multi-color `.3MF` output with **editable text & native printer configs preserved**? Use **[SliceBridge Studio](https://slicebridge.com/studio)**.

---

## Method 2 — Offline Python CLI (Zero Dependencies)

Our standalone stdlib Python tool parses Bambu `3D/Objects/*.model` assemblies and applies full `4×3` affine transforms automatically:

```bash
# Single binary .STL seated on Z=0 for Cura / Chitubox / Lychee
python3 ../tools/extract_3mf_to_stl.py makerworld_model.3mf --seat-z0 -o makerworld_model.stl

# Split every part onto separate .STL files
python3 ../tools/extract_3mf_to_stl.py makerworld_model.3mf --split --seat-z0 -o ./stl_parts
```

---

## Bonus: Dry Filament & Print-Bed Deals
- **Polymaker Filament & PolyDryer Lab Comparison:** https://slicebridge.com/compare/polymaker-polydryer-vs-creality-space-pi-vs-sunlu-s4
- **15% OFF First Polymaker Order (Code `SLICEBRIDGE`):** https://slicebridge.com/go/polymaker-store

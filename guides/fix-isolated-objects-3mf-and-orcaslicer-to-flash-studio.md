# Fix "Isolated Objects Detected" in `.3MF`, Copy OrcaSlicer Filament Profiles to Flash Studio & AD5X vs Kobra X

Cross-brand multi-color `.3MF` files from MakerWorld and Bambu Studio frequently trigger three headaches when opened in **OrcaSlicer**, **Flash Studio (Orca-Flashforge)**, **Snapmaker Orca**, or **Anycubic Slicer Next**:

1. **`"Isolated objects detected"` / floating parts dropping to `Z = 0`**
2. **Foreign Bambu `.3MF` files overwriting your calibrated Flash Studio filament & process presets**
3. **Choosing & converting MakerWorld multi-color plates cleanly for Flashforge AD5X vs Anycubic Kobra X**

## Full Web Workflows & Free Tools
- **Fix `"Isolated objects detected"` (.3MF Assembly Guide):** https://slicebridge.com/convert/fix-bambu-studio-isolated-objects-detected-3mf
- **Copy OrcaSlicer Filament Profiles to Flash Studio (`Keep Your Settings`):** https://slicebridge.com/convert/copy-filament-profiles-orcaslicer-to-flash-studio
- **Flashforge AD5X vs Anycubic Kobra X (2026 Lab Comparison):** https://slicebridge.com/compare/flashforge-ad5x-vs-anycubic-kobra-x-multicolor
- **Free Multi-Color `.3MF` Studio Converter (Flashforge / Snapmaker):** https://slicebridge.com/studio
- **Universal `.3MF -> .STL` & Split-by-Color `.STL` ZIP Extractor:** https://slicebridge.com/convert/3mf-to-stl

## Quick Technical Checklist
### 1. Fixing `"Isolated objects detected"`
- Never click **Split to Objects** on multi-color inlays or floating text—always use **Split to Parts** so vertical `Z` coordinates stay anchored to the parent assembly.
- When importing an aligned **Split-by-Color `.STL` ZIP** from SliceBridge (or CLI [`extract_3mf_to_stl.py`](../extract_3mf_to_stl.py)), select **all** `.stl` parts together, drag them onto the plate simultaneously, and click **Yes** when prompted *"Load these files as a single object with multiple parts?"*.

### 2. Copying OrcaSlicer Filament Profiles to Flash Studio
- If an exported OrcaSlicer filament JSON stays hidden in Flash Studio, check its `inherits` and `compatible_printers` fields—clone a native Flash Studio Generic PLA/PETG preset and transfer your 4 calibrated values (**Nozzle/Bed Temp, Flow Ratio, Max Volumetric Speed, Pressure Advance K**).
- Enable **Keep Your Settings** inside [SliceBridge Studio](https://slicebridge.com/studio) so incoming MakerWorld `.3MF` projects transfer only geometry, color mapping, and editable 3D text without overwriting your tuned presets.

### 3. Multi-Color Moisture & PETG Plate Release (AD5X / Kobra X)
- Multi-color prints run 3–5× longer than single-color jobs, exposing spools to room humidity. Feed from a 4-spool dryer or sealed boxes: **15% OFF Polymaker PolyDryer & Matte PLA (`SLICEBRIDGE`)** -> https://slicebridge.com/go/polymaker-store?src=gh_isolated_orcaprofile | **SUNLU S4 (`B9VH3MAZDQ`)** -> https://slicebridge.com/go/sunlu-store?src=gh_isolated_orcaprofile
- If PETG bonds aggressively to textured PEI, cool under `35 °C` before flexing—or upgrade to a cool-tack plate: https://slicebridge.com/go/biqu-cryogrip?src=gh_isolated_orcaprofile
- **Bonus 1-Second AI-3D Trick:** Prepend `slicebridge.com/` before any public Meshy/Tripo/Rodin link (`https://slicebridge.com/https://www.meshy.ai/s/6LXGR3`) to jump straight into a 150 mm Z-up `.STL` export.

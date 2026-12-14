# Turn Tripo3D, Meshy & Rodin Dragon / Monster `.GLB` Models into 32mm–150mm Tabletop `.STL` Free

Generating custom DnD boss monsters, dragons, demons, or tabletop miniatures with **Tripo3D**, **Meshy AI**, **Hunyuan3D 2.0**, or **Hyper3D Rodin** gives you a WebGL `.GLB` file—which imports sideways (`Y-up`), microscopic (`~1.5 mm` meter-scale), or fails on `EXT_meshopt_compression` / Draco buffers in Chitubox, Lychee Slicer, Cura, and OrcaSlicer.

## 1-Second Browser Trick (Zero Blender, Zero Login)
Prepend **`slicebridge.com/`** directly before any public AI-3D share link in your browser address bar:

- **Live 1-second example:** `https://slicebridge.com/https://www.meshy.ai/s/6LXGR3`
- **Full Web Guide & Tabletop Print Matrix:** https://slicebridge.com/scan/tripo3d-monster-dragon-tabletop-miniature-stl
- **Open SliceScan (URL or Local `.GLB`):** https://slicebridge.com/scan

## Recommended Tabletop Print Pipeline
1. **Paste your Tripo3D / Meshy / Rodin link** (or drag a local `.glb` file into **Local .GLB** mode on [SliceScan](https://slicebridge.com/scan)).
2. **Switch to Clay Mode first:** AI Normal & BaseColor maps often hide knife-edge wing membranes, thin claws, or shallow armor seams. Inspecting Clay strips all textures so you see the exact printable triangle depth.
3. **Export grounded Z-Up Binary `.STL`:** SliceScan automatically flattens nested SceneGraph matrices, rotates `Y-up -> Z-up`, grounds the lowest foot/claw at `Z = 0`, and normalizes height to **100 mm**, **150 mm**, or **200 mm** (or scale down to `32 mm` / `75 mm` in Chitubox/Lychee).
4. **CLI Offline Alternative:** Use [`glb_to_stl_mm.py`](../glb_to_stl_mm.py) in this repo to batch-convert local `.glb` folders from the command line.

## Print Quality Tips (SLA Resin vs Matte PLA)
| Tabletop Goal | Recommended Size | Best Process | Quick Pro Tip |
|---|---|---|---|
| DnD Medium Monster | `32 mm – 54 mm` | 8K / 12K SLA Resin | Tilt `35°` back, light-tip supports away from face & horns |
| Boss / Wyvern Mini | `75 mm – 100 mm` | 8K SLA or `0.2 mm` FDM | Add a `3 mm` circular tabletop base cylinder in your slicer |
| Display Dragon Statue | `150 mm – 200 mm` | Dried Matte PLA (`0.12 mm`) | Enable Arachne walls + Tree supports buildplate only |
| No Resin Printer? | Any scale | Industrial 8K SLA POD | Export `.STL` free -> order via [PCBWay `$10` Credit](https://slicebridge.com/go/order-3d-print?src=gh_tripo_monster) |

- **Matte PLA & Moisture Control:** Keep FDM detail sharp with **15% OFF Polymaker Panchroma / PolyTerra Matte PLA & PolyDryer** (code `SLICEBRIDGE`): https://slicebridge.com/go/polymaker-store?src=gh_tripo_monster

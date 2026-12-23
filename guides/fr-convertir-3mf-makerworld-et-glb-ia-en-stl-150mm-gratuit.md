# Convertir un `.3MF` MakerWorld / Bambu Studio et un `.GLB` IA (Meshy, Tripo3D, Hunyuan3D, Hi3D, Rodin) en `.STL` 150mm Gratuitement dans le Navigateur

Que vous imprimiez sur **Flashforge (Creator 5 Pro, AD5X)**, **Snapmaker U1**, **Anycubic Kobra S1 / Kobra 3**, **Elegoo Centauri Carbon**, **Cura**, **PrusaSlicer**, **OrcaSlicer**, **Chitubox** ou **Lychee Slicer**, deux problèmes reviennent sans cesse :

1. Les fichiers `.3MF` téléchargés sur **MakerWorld** écrasent vos profils machine ou affichent des erreurs de métadonnées dans les autres slicers.
2. Les modèles `.GLB` générés par IA (**Meshy, Tripo3D, Hunyuan3D, Hi3D, Rodin**) arrivent en axe **Y-up** (couchés), mal mis à l'échelle et avec des textures trompeuses qui masquent un maillage lisse.

## 1. Astuce 1 Seconde dans la Barre d'Adresse (`SliceScan`)

Pour vérifier le maillage brut en **mode Argile (Clay Mode)** et exporter un `.STL` propre orienté **Z-up à 150mm** sans ouvrir Blender ni payer d'abonnement Pro, ajoutez simplement **`slicebridge.com/`** devant n'importe quel lien public :

- **Démo live en 1 seconde :** https://slicebridge.com/https://www.meshy.ai/s/6LXGR3?utm_source=gh_fr_guide
- **Ouvrir SliceScan en français (sans inscription) :** https://slicebridge.com/fr/scan?utm_source=gh_fr_guide

### Ce que fait SliceScan automatiquement
- **Mode Argile (Clay Truth Check) + Wireframe :** révèle la vraie géométrie physique avant de gaspiller de la résine 8K ou du PLA.
- **Auto-rotation Y-up -> Z-up & mise à l'échelle 150mm** prêt pour Chitubox, Lychee, Cura et OrcaSlicer.
- **Export `.STL` / `.OBJ` & textures PBR 4K** directement depuis le navigateur.

## 2. Convertir un `.3MF` MakerWorld en `.STL` séparés par couleur (ou `.3MF` natif)

- **Extracteur `.3MF` -> `.STL` séparé par couleur (ZIP aligné sur l'origine pour Cura, PrusaSlicer, Anycubic, Elegoo) :** https://slicebridge.com/convert/3mf-to-stl?utm_source=gh_fr_guide
- **SliceBridge Studio FR (Flashforge Creator 5 / AD5X & Snapmaker U1 — préserve le texte 3D éditable et vos profils `Keep Your Settings`) :** https://slicebridge.com/fr/studio?utm_source=gh_fr_guide

## 3. Alternative CLI Open-Source (Python / MIT)

```bash
# Extraire des .STL propres depuis un .3MF MakerWorld
python3 extract_3mf_to_stl.py projet_makerworld.3mf --split-parts --out ./pieces_stl

# Convertir un .GLB IA en .STL Z-up 150mm
python3 glb_to_stl_mm.py figurine.glb figurine_150mm.stl --height 150
```

## Ressources Impression 3D

- **Impression Résine 8K à la demande (PCBWay) :** https://slicebridge.com/go/order-3d-print?src=gh_fr_guide
- **-15% sur les filaments Polymaker (code `SLICEBRIDGE`) :** https://slicebridge.com/go/polymaker-store?src=gh_fr_guide

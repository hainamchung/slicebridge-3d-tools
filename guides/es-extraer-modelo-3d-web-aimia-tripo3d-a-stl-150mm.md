# Extraer Modelos 3D de una Web (AIMIA, Tripo3D, Meshy, Hunyuan3D) a `.STL` 150 mm Gratis + `.3MF` Multicolor

Si generas miniaturas, figuras anime o piezas con **Bambu Lab AIMIA**, **Tripo3D**, **Meshy**, **Hunyuan3D**, **Hi3D/Hitem3D** o **Hyper3D Rodin**, normalmente te topas con tres problemas al bajar el `.GLB`:

1. El archivo llega en **metros** (`1.8 mm` diminuto en Cura / Chitubox / Lychee / Bambu Studio).
2. El modelo entra **acostado** porque glTF usa eje **Y-up** en vez de **Z-up**.
3. Muchos sitios cobran plan Pro mensual solo para exportar un `.STL` listo para laminar, o esconden mallas muy pobres debajo de mapas de normales 4K.

---

## Truco de 1 Segundo en la Barra de Direcciones (`slicebridge.com/`)

Escribe **`slicebridge.com/`** delante de cualquier enlace público de Meshy, Tripo3D, Hunyuan3D, Hi3D o Rodin para abrirlo al instante en WebGL y exportar `.STL` Z-up sin instalar Blender:

👉 **Demo en vivo (1 clic):** https://slicebridge.com/https://www.meshy.ai/s/6LXGR3

O abre directamente la versión en español de SliceScan:
- **SliceScan ES (`.GLB → .STL` 150 mm gratis):** https://slicebridge.com/es/scan
- **Guía completa — Extraer modelo 3D de una web a `.STL`:** https://slicebridge.com/scan/extract-3d-model-from-website-online-to-stl
- **Guía Bambu Lab AIMIA + AI-3D Scanner a `.STL` 150 mm:** https://slicebridge.com/scan/aimia-makerworld-ai-3d-scanner-glb-to-150mm-stl

---

## Flujo Recomendado Antes de Imprimir (FDM y Resina 8K)

1. **Pega el enlace o sube tu `.GLB` en [slicebridge.com/es/scan](https://slicebridge.com/es/scan):** decodifica Draco y Meshopt directamente en el navegador y descarga el `.GLB` original gratis para siempre.
2. **Activa Clay Mode (Modo Arcilla):** desactiva las texturas pintadas para ver la geometría real que va a salir de tu impresora — evita imprimir figuras planas que solo parecían detalladas por el *normal map*.
3. **Exporta en 1 clic a `100 mm`, `150 mm` o `200 mm` Z-up `.STL` / `.OBJ`:** centrado en `X=0, Y=0` y apoyado limpio sobre `Z=0`, listo para Chitubox, Lychee, Cura, OrcaSlicer, Bambu Studio o PrusaSlicer.
4. **¿No tienes impresora de resina 8K?** Puedes pedir la impresión en resina 8K directo desde la vista previa (desde 4 USD + 10 USD de crédito para nuevos usuarios): https://slicebridge.com/go/order-3d-print

---

## Proyectos `.3MF` Multicolor en Anycubic Kobra S1, Snapmaker U1 y Flashforge

¿Bajas proyectos `.3MF` multicolor de MakerWorld y tu laminador lanza `"Invalid values found in the 3MF"` o pierde los colores?

- **Extractor universal `.3MF → .STL` unido o separado por color (gratis):** https://slicebridge.com/convert/3mf-to-stl
- **Anycubic Kobra S1 + Dual ACE 2 Pro (8 colores `.3MF → .STL`):** https://slicebridge.com/convert/anycubic-kobra-s1-dual-ace-pro-8-color-3mf-to-stl *(también puedes inspeccionar tus `.3MF` localmente con `python3 tools/inspect_anycubic_kobra_s1_3mf.py archivo.3mf`)*
- **Snapmaker Orca v2 Full-Spectrum `.3MF` (`Keep Your Settings`):** https://slicebridge.com/convert/snapmaker-orca-v2-full-spectrum-multicolor-3mf
- **SliceBridge Studio ES (Flashforge Creator 5 / AD5X & Snapmaker U1):** https://slicebridge.com/es/studio

---

## Filamento y Secado para Multicolor (15% de Descuento)

En impresiones multicolor largas con ACE Pro, AMS o 4 cabezales, la humedad provoca *stringing* y atascos en el cambio de filamento. Si necesitas PLA Mate / Panchroma o el sistema PolyDryer, tienes **15% OFF con el código `SLICEBRIDGE`**:
- **Tienda oficial Polymaker (15% OFF código `SLICEBRIDGE`):** https://slicebridge.com/go/polymaker-store

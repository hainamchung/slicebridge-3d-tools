# Tripo3D / GLB Local e Bambu Lab P2S `.3MF` para `.STL` 150mm Grátis (PT-BR & Español)

> **Atalho de 1 segundo (Barra de endereço / Truco de 1 segundo en la barra URL):**  
> Cole `slicebridge.com/` diretamente antes de qualquer link público do Meshy, Tripo3D, Hunyuan3D, Hi3D ou Rodin para abrir direto em 3D e exportar `.STL` Z-up 150mm sem conta:  
> **Demo ao vivo / Demo en vivo:** [`https://slicebridge.com/https://www.meshy.ai/s/6LXGR3`](https://slicebridge.com/https://www.meshy.ai/s/6LXGR3)

---

## 🇧🇷 Português (Brasil) — Guia Rápido de Fluxo Completo

### 1. Por que modelos do Tripo3D ou `.GLB` locais dão erro no fatiador?
Quando você exporta uma malha gerada por IA (**Tripo3D**, **Meshy**, **Rodin**, **Hunyuan3D**, **Hi3D**) ou abre um arquivo `.GLB`/`.GLTF` local no **OrcaSlicer**, **Bambu Studio**, **Cura** ou **Chitubox**:
- O eixo vem em **Y-up** (o personagem deita na mesa em vez de ficar em pé em **Z-up**).
- A escala vem em **metros** (`0.15` -> aparece com `0.15 mm` minúsculo no fatiador).
- Malhas comprimidas com **Draco / Meshopt** travam importadores básicos ou exigem abrir o Blender só para reexportar.

**Solução gratuita no navegador (sem cadastro e sem Blender):**
1. **Link público do Tripo3D / Meshy / Rodin:** abra [`slicebridge.com/pt/scan`](https://slicebridge.com/pt/scan) (ou siga o guia técnico [`Tripo3D URL to 150mm STL Guide`](https://slicebridge.com/scan/tripo3d-url-to-stl-150mm-3d-print-guide)).
2. **Arquivo `.GLB` / `.GLTF` local no PC ou celular:** arraste direto em [`Local GLB/GLTF to Z-Up mm STL Converter`](https://slicebridge.com/scan/local-glb-gltf-file-to-stl-z-up-mm-converter) — decodifica Meshopt/Draco, gira de **Y-up -> Z-up**, apoia em `Z = 0` e exporta `.STL` binário em **150 mm** (ou 100 mm / 200 mm) em 1 clique.
3. **Inspeção Clay (Argila) e Wireframe antes de gastar resina:** alterne para o modo **Clay** no visualizador 3D para conferir se o detalhe é geometria real da malha ou apenas textura pintada!

### 2. Abrir `.3MF` do Bambu Lab P2S / MakerWorld na Flashforge AD5X, Snapmaker U1 ou Cura
- Arquivos `.3MF` do MakerWorld e **Bambu Lab P2S** trazem perfis de máquina e G-code proprietários que geram *"Invalid values found in the 3MF"* ou abrem a mesa vazia em outros fatiadores.
- **Migração multicolor mantendo texto editável (`Keep Your Settings`):** [`Bambu Lab P2S .3MF to Flashforge AD5X & Snapmaker U1`](https://slicebridge.com/convert/bambu-lab-p2s-3mf-to-flashforge-ad5x-snapmaker-u1-stl) ou [`SliceBridge Studio`](https://slicebridge.com/studio).
- **Extração universal `.3MF -> .STL` (único ou separado por cor para Cura / PrusaSlicer / Chitubox):** [`slicebridge.com/convert/3mf-to-stl`](https://slicebridge.com/convert/3mf-to-stl).

---

## 🇪🇸 Español (LATAM & España) — Flujo Completo Sin Blender

### 1. Convertir enlaces de Tripo3D o archivos `.GLB` locales a `.STL` Z-up 150mm
Si descargas modelos de **Tripo3D**, **Meshy**, **Rodin**, **Hunyuan3D** o tienes archivos `.GLB`/`.GLTF` locales con compresión **Draco / Meshopt**:
- Abre gratis [`slicebridge.com/es/scan`](https://slicebridge.com/es/scan) o escribe `slicebridge.com/` justo delante de la URL pública del modelo (ejemplo en vivo: [`https://slicebridge.com/https://www.meshy.ai/s/6LXGR3`](https://slicebridge.com/https://www.meshy.ai/s/6LXGR3)).
- Para archivos locales `.GLB` / `.GLTF`, usa [`Local GLB/GLTF to Z-Up mm STL`](https://slicebridge.com/scan/local-glb-gltf-file-to-stl-z-up-mm-converter) o el script CLI sin dependencias incluido en este repositorio:
  ```bash
  python3 tools/batch_glb_to_stl_mm.py ./mis_modelos_glb --height-mm 150 --out-dir ./stl_listos
  ```
- Revisa siempre la malla en **Modo Arcilla (Clay)** antes de laminar en **Chitubox** o **Lychee Slicer**.

### 2. Convertir proyectos `.3MF` de Bambu Lab P2S / MakerWorld a Flashforge AD5X, Snapmaker U1 o Cura
- Guía y conversor directo: [`Bambu Lab P2S .3MF -> Flashforge AD5X / Snapmaker U1 / STL`](https://slicebridge.com/convert/bambu-lab-p2s-3mf-to-flashforge-ad5x-snapmaker-u1-stl)
- Conversor universal `.3MF -> .STL` por colores: [`slicebridge.com/convert/3mf-to-stl`](https://slicebridge.com/convert/3mf-to-stl)

---

## 🧰 Filamento, Resina 8K e Comparativos Úteis / Recursos Recomendados
- **Comparativo de Filamentos Multicolor:** [`Polymaker Panchroma Matte PLA vs SUNLU High-Speed PLA`](https://slicebridge.com/compare/polymaker-panchroma-matte-pla-vs-sunlu-high-speed-pla-multicolor)
- **15% OFF / 15% DTO Filamento Polymaker (Código `SLICEBRIDGE`):** [`slicebridge.com/go/polymaker-store`](https://slicebridge.com/go/polymaker-store)
- **Impressão sob demanda em Resina 8K SLA a partir de $10 (PCBWay):** [`slicebridge.com/go/order-3d-print`](https://slicebridge.com/go/order-3d-print)

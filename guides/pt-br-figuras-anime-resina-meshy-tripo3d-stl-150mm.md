# Como Baixar Figuras de Anime e Miniaturas IA (Meshy, Tripo3D, Hunyuan3D, Rodin) em `.STL 150mm` para Resina 8K — Grátis e Sem Blender

> **Truque de 1 Segundo na Barra de Endereço:** Digite **`slicebridge.com/`** antes de qualquer link público do Meshy, Tripo3D, Hunyuan3D, Hi3D ou Rodin para abrir o modelo 3D direto no navegador e exportar `.STL` pronto para fatiar.
> **Demo ao vivo (1 clique):** https://slicebridge.com/https://www.meshy.ai/s/6LXGR3

## Por que arquivos `.GLB` de IA falham direto no Chitubox, Lychee ou OrcaSlicer?
1. **Escala em metros (minúscula):** Modelos gerados por IA vêm em `~1,8` unidades (metros), abrindo como um pontinho de `1,8 mm` no fatiador.
2. **Eixo Y-up deitado:** O formato `glTF/GLB` usa `Y` para cima, fazendo a figura de anime deitar de costas na mesa de impressão.
3. **Textura falsa escondendo malha lisa:** Mapas normais 4K dão ilusão de dobra de roupa e cabelo que **não existem na geometria real** quando você imprime em resina 8K/12K.

## Fluxo Grátis em 3 Passos (Sem Plano Pro e Sem Blender)
1. **Abra no SliceScan PT-BR:** Acesse [slicebridge.com/pt/scan](https://slicebridge.com/pt/scan) (ou cole `slicebridge.com/` na frente da URL pública).
2. **Ative o Modo Argila (Clay Mode):** Desligue a textura em 1 clique para conferir os vincos reais da malha antes de gastar resina e suportes.
3. **Exporte `.STL` Z-up em `150mm` (ou `.OBJ` + Texturas 4K PBR):** O SliceScan rotaciona `Y-up → Z-up`, assenta a base em `Z=0` e escala para `150mm` (ou `32mm`/`75mm` para RPG) pronto para **Chitubox, Lychee Slicer, Elegoo Mars/Saturn, Anycubic Photon, Bambu Studio, OrcaSlicer e Cura**.

## Bônus: Converter `.3MF` do MakerWorld para Cura, Chitubox, Lychee ou Kobra
- Precisa abrir um projeto `.3MF` do MakerWorld em outro fatiador sem erro de perfil? Use o extrator gratuito de `.3MF → .STL` (unificado ou separado por cor):
  - **Online grátis:** https://slicebridge.com/convert/3mf-to-stl
  - **CLI Python offline (neste repo):** [`tools/extract_3mf_to_stl.py`](../tools/extract_3mf_to_stl.py)
  - **Inspetor CLI de `.GLB` (neste repo):** [`tools/inspect_glb_clay_stats.py`](../tools/inspect_glb_clay_stats.py)

## Recursos Úteis para Makers no Brasil
- **Impressão em Resina 8K Sob Demanda (se não tiver impressora SLA):** https://slicebridge.com/go/order-3d-print
- **15% OFF em Filamentos Polymaker (Cupom `SLICEBRIDGE`):** https://slicebridge.com/go/polymaker-store
- **SliceBridge Studio (`.3MF` para Flashforge AD5X / Creator 5 / Snapmaker U1):** https://slicebridge.com/pt/studio

# Bambu / MakerWorld `.3MF` & KI-3D `.GLB` kostenlos im Browser in druckbare `.STL` umwandeln (2026)

Wer in Deutschland, Österreich oder der Schweiz einen **Snapmaker U1**, **Flashforge Creator 5 / AD5X**, **Elegoo Centauri 2**, **Anycubic Kobra**, **Prusa**, **Cura** oder einen **Resin-Drucker (Chitubox / Lychee)** nutzt, stößt ständig auf zwei Probleme:

1. **MakerWorld `.3MF`-Dateien überschreiben Slicer-Profile** oder werfen Fehler wie `"Invalid values found in the 3MF"` und backen editierbaren Text kaputt.
2. **KI-3D-Modelle (Meshy, Tripo3D, Hunyuan3D, Hi3D, Rodin)** kommen oft als `.GLB` mit Y-up-Achse, `1.8 mm` Meter-Skalierung oder falschen Normal-Map-Details — und ein monatliches Pro-Abo nur für einen schnellen `.STL`-Export lohnt sich selten.

---

## ⚡ 1-Sekunden-Trick für KI-3D-Links (`.GLB → 150 mm Z-up .STL`)

Setze einfach **`slicebridge.com/`** direkt vor jeden öffentlichen **Meshy**, **Tripo3D**, **Hunyuan3D**, **Hi3D/Hitem3D** oder **Rodin** Link in der Browser-Adresszeile:

👉 **Live 1-Sekunden-Demo öffnen:** https://slicebridge.com/https://www.meshy.ai/s/6LXGR3

Was sofort im Browser passiert (ohne Blender, ohne Login, komplett kostenlos für `.GLB` & tägliche `.STL`-Exporte):
- **Ton-Modus (Clay-Mode) Geometrie-Check:** Entlarvt flache Normal-Map-Texturen, bevor du Resin oder Filament verschwendest.
- **Automatische Y-up → Z-up Drehung:** Figuren und Miniaturen stehen direkt gerade auf der Druckplatte (`Z = 0`).
- **Druckfertige Skalierung:** 1-Klick-Export als `100 mm`, `150 mm` oder `200 mm` Binary `.STL` / `.OBJ` inkl. 4K PBR-Texturen.
- **Direkt auf Deutsch starten:** https://slicebridge.com/de/scan

---

## 🔧 MakerWorld / Bambu Studio `.3MF` in `.STL` (einzeln oder nach Farben getrennt)

- **Universeller `.3MF → .STL` Konverter (Cura, PrusaSlicer, OrcaSlicer, Chitubox, Lychee, Elegoo, Anycubic):**
  https://slicebridge.com/convert/3mf-to-stl
- **Bambu Lab P3C / H2C / MakerWorld `.3MF` → Snapmaker U1 & Flashforge Studio (Profile & editierbarer Text bleiben erhalten):**
  https://slicebridge.com/convert/bambu-lab-p3c-h2c-3mf-to-snapmaker-u1-flashforge
- **Elegoo Centauri 2 MakerWorld `.3MF → .STL` Workflow:**
  https://slicebridge.com/convert/elegoo-centauri-2-makerworld-3mf-to-stl
- **Direkt zu SliceBridge Studio (DE):** https://slicebridge.com/de/studio

---

## 💻 Lokale Python-CLIs (Zero-Dependency, Python 3 Stdlib)

Wenn du lokal im Terminal arbeiten möchtest:

```bash
# 1. KI-3D .GLB vor dem Slicen auf echte Geometrie, Maßstab & Y-up prüfen
python3 tools/inspect_glb_clay_stats.py mein_modell.glb

# 2. Unkomprimierte .GLB direkt in 150 mm Z-up Binary .STL konvertieren
python3 tools/glb_to_stl_mm.py mein_modell.glb --height-mm 150 -o mein_modell_150mm.stl

# 3. MakerWorld .3MF in saubere Einzel-STLs zerlegen (auf Z=0 ausgerichtet)
python3 tools/extract_3mf_to_stl.py makerworld_modell.3mf --split --seat-z0 -o ./stl_teile
```

*(Bei Draco- oder Meshopt-komprimierten `.GLB`-Dateien nutze einfach direkt **[slicebridge.com/de/scan](https://slicebridge.com/de/scan)** im Browser.)*

---

## 🎁 Praktische Maker-Ressourcen (DACH / EU)
- **Polymaker Filament & PolyDryer (15% Rabatt mit Code `SLICEBRIDGE`):** https://slicebridge.com/go/polymaker-store
- **8K Resin / SLA Auftragsdruck (falls du keinen eigenen Resin-Drucker hast):** https://slicebridge.com/go/order-3d-print
- **Filament-Trockner Vergleich (PolyDryer vs. Space Pi vs. SUNLU S4):** https://slicebridge.com/compare/polymaker-polydryer-vs-creality-space-pi-vs-sunlu-s4

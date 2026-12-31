---
title: Visualisierungen
weight: 80
description: Die kleine im Player und acht Effekte im Vollbild.
---
## Im Player {#small}

Ein Klick auf die Visualisierung wechselt vom Spektrumanalysator zum Oszilloskop, dann zu nichts. Ein Rechtsklick öffnet ihre Optionen:

![Das Menü der Visualisierung](visualizer-menu)

- **Balken** haben die Farben des Skins, die von Feuer oder eine einzige. Sie können schmal sein;
- **Spitzenwerte** bleiben einen Moment über den Balken stehen. Beide fallen so schnell, wie Sie wollen;
- das **Oszilloskop** besteht aus Punkten, Linien oder einer gefüllten Fläche;
- die Minimalansicht hat ihre eigene Auswahl, mit einem VU-Meter.

All das finden Sie auch auf der Seite **Visualisierung** der Einstellungen.

![Die Visualisierung in den Einstellungen](preferences-visualizer)

## Im Fenster oder im Vollbild {#window}

Dafür brauchen Sie das Plugin [Visualisierungen](/plugins). `Ctrl+Shift+K` oder **Visualisierung** im Menü öffnet dann ein Fenster mit acht Effekten. Sie folgen den Bässen, den Höhen und dem Takt und gehen ineinander über.

![Der Effekt Sterne](effect-stars)

{{< keys >}}
| In diesem Fenster | |
| --- | --- |
| `F`, `Alt+Enter`, Doppelklick | Vollbild |
| `Space`, `Backspace` | nächster Effekt, vorheriger |
| `Escape` | verlässt das Vollbild oder schließt das Fenster |
| Rechtsklick | wählt einen Effekt und ob sie von selbst wechseln |
{{< /keys >}}

Die übrigen Tasten sind die des Hauptfensters.

Die Effekte brauchen OpenGL 3.1 oder neuer. Es sind unsere eigenen: MilkDrop-Presets liest der Player nicht.

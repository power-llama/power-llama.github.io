---
title: Wiedergabe
weight: 30
description: Lückenlos, Überblendung, ReplayGain und Arten zu stoppen.
---
## Ohne Lücken {#gapless}

Die Dateien folgen ohne Stille aufeinander, auch wenn ihr Encoder welche eingefügt hat. Sie müssen nichts einstellen.

## Überblendung {#crossfade}

Auf der Seite **Wiedergabe** der Einstellungen (`Ctrl+P`) lassen Sie jede Datei in die nächste übergehen, bis zu 12 Sekunden lang.

![Die Überblendung in den Einstellungen](preferences-playback)

**Keine Überblendung innerhalb eines Albums** lässt die Titel eines Albums so, wie sie gemacht wurden.

## ReplayGain {#replay-gain}

Manche Dateien sind lauter als andere. Wenn ihre Tags ReplayGain-Werte enthalten, gleicht die Seite **ReplayGain** der Einstellungen das aus:

![ReplayGain in den Einstellungen](preferences-replay-gain)

- **Gleiche Lautstärke für alle Dateien** passt, wenn alles gemischt läuft;
- **Gleiche Lautstärke für alle Alben** erhält die Unterschiede zwischen den Titeln eines Albums.

**Vorverstärkung** macht alles lauter oder leiser, und **Übersteuern verhindern** vermeidet Verzerrungen. Der Player liest diese Werte, er berechnet sie nicht.

## Stoppen, aber anders {#stop}

| Taste | |
| --- | --- |
| `V` | stoppt |
| `Shift+V` | blendet aus und stoppt dann |
| `Ctrl+V` | stoppt am Ende des aktuellen Titels |

Das alles steht auch im Menü, unter **Wiedergabe**.

## Zu einem Zeitpunkt springen {#jump}

`Ctrl+J` fragt nach einem Zeitpunkt im Titel, etwa `1:30`, oder `90` für dasselbe in Sekunden.

## Tonausgabe {#output}

**Ausgabegerät**, im Menü und in den Einstellungen, bestimmt, wo der Ton herauskommt. Wenn Sie das Gerät abziehen, läuft die Musik auf der Ausgabe des Systems weiter und kehrt zurück, sobald Sie es wieder anschließen.

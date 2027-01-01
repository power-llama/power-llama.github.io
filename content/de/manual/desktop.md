---
title: Auf Ihrem Desktop
weight: 100
description: Fenster, Taskleiste, globale Tasten und Befehlszeile.
---
## Die Fenster {#windows}

Die drei Fenster rasten aneinander und an den Bildschirmrändern ein. Verschieben Sie das Hauptfenster, und die Fenster, die es berühren, folgen ihm. Verschieben Sie ein anderes, um es zu lösen.

**Fenster zusammenhalten**, im Menü, bewegt die drei Fenster gemeinsam: Keines löst sich aus Versehen. Die Seite **Anzeige** der Einstellungen bestimmt in der Liste neben diesem Kästchen, wie:

- **Gestapelt**: untereinander, in einem einzigen Fenster. Sie vergessen, wo sie waren.
- **Wie angeordnet**: Jedes bleibt, wo Sie es hingesetzt haben, zum Beispiel die Wiedergabeliste an der Seite. Verschieben Sie ein beliebiges, und die anderen folgen, auch wenn sie sich nicht berühren.

Für Ihre eigene Anordnung wählen Sie **Wie angeordnet**, platzieren die Fenster und aktivieren dann **Fenster zusammenhalten**. Deaktivieren Sie es, um sie wieder einzeln zu verschieben.

Unter Wayland können Programme ihre Fenster nicht platzieren: Dort sind sie von Anfang an zusammen, und nur gestapelt. Einzeln rasten sie dort weder ein, noch bewegen sie sich gemeinsam.

`Alt+W`, `Alt+G` und `Alt+E` zeigen das Hauptfenster, den Equalizer und die Wiedergabeliste oder blenden sie aus.

## Taskleiste und Infobereich {#taskbar}

Auf der Seite **Taskleiste** der Einstellungen legen Sie fest, ob der Player in der Taskleiste, im Infobereich oder in beiden erscheint.

![Die Taskleiste in den Einstellungen](preferences-taskbar)

Ein Klick auf das Symbol im Infobereich zeigt den Player oder blendet ihn aus. Die mittlere Maustaste hält die Wiedergabe an, das Mausrad ändert die Lautstärke (Linux), und die rechte Maustaste öffnet ein Menü.

GNOME braucht für diese Symbole eine Erweiterung. Unter Wayland kann der Player die Taskleiste nicht verlassen.

## Medientasten {#media-keys}

Die Medientasten Ihrer Tastatur steuern den Player, ebenso die Bedienelemente Ihres Desktops, die zeigen, was gerade läuft.

## Globale Tastenkürzel {#shortcuts}

Auch andere Tasten können den Player steuern, während Sie ein anderes Programm benutzen. Schalten Sie sie auf der Seite **Globale Tastenkürzel** der Einstellungen ein:

![Die globalen Tastenkürzel in den Einstellungen](preferences-shortcuts)

Klicken Sie auf ein Kürzel, und drücken Sie dann die neuen Tasten. `Delete` löscht sie, und **Belegt** bedeutet, dass ein anderes Programm sie schon verwendet.

Unter Wayland legt der Desktop die Tasten fest. KDE, GNOME 48 und Hyprland können das.

## Befehlszeile {#command-line}

```bash
power-llama [OPTION]... [FILE|ADDRESS]...
```

Es gibt nur einen Player: Ist er schon offen, erhält er die Dateien und die Optionen. Ohne Angaben kommt er in den Vordergrund.

{{< keys >}}
| Option | |
| --- | --- |
| `--add` | fügt die Dateien zur Wiedergabeliste hinzu, statt sie zu ersetzen |
| `--play`, `--pause`, `--play-pause`, `--stop` | tun, was sie sagen |
| `--next`, `--previous` | spielen eine andere Datei ab |
| `--help`, `--version` | zeigen die Hilfe oder die Version |
{{< /keys >}}

`--play` und `--play-pause` öffnen den Player, falls nötig.

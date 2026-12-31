---
title: Wenn etwas nicht klappt
weight: 130
description: Häufige Probleme, und wie Sie eines melden.
---
## Das Programm öffnet sich nicht {#start}

- **Linux**: Erlauben Sie der Datei, ausgeführt zu werden, mit `chmod +x power-llama-*.AppImage`.
- **Windows** und **macOS**: Beim ersten Mal müssen Sie das Programm zulassen. Die Schritte stehen auf der [Download-Seite](/download).
- **Windows**: Power Llama braucht einen Grafiktreiber mit OpenGL.

## Es ist nichts zu hören {#sound}

Prüfen Sie die Lautstärke, dann **Ausgabegerät** im Menü. Kommt der Ton an der falschen Stelle heraus, wählen Sie dort eine andere Ausgabe.

## Eine Datei läuft nicht {#file}

Der Titel sagt, warum. Wenn das Format ein Plugin braucht und Sie **Nicht jetzt** gewählt haben, installieren Sie es auf der Seite **Plugins** der Einstellungen.

Für MIDI lesen Sie den Abschnitt zur [Klangbank](/manual/plugins#midi).

## Ich finde ein Fenster nicht {#windows}

`Alt+W`, `Alt+G` und `Alt+E` holen das Hauptfenster, den Equalizer und die Wiedergabeliste zurück. Ein Fenster auf einem Bildschirm, den Sie abgezogen haben, kommt von selbst zurück, außer unter Wayland.

Ist der ganze Player ausgeblendet, klicken Sie auf sein Symbol im Infobereich, oder starten Sie Power Llama noch einmal: Der offene Player kommt in den Vordergrund.

## Ein Skin sieht falsch aus {#skin}

Sagen Sie uns, welcher: Wir wollen, dass alle stimmen.

## Etwas anderes {#report}

[Melden Sie es auf GitHub](https://github.com/power-llama/power-llama/issues), mit Ihrem System und der Version, die das Fenster „Über Power Llama“ zeigt:

![Über Power Llama](about)

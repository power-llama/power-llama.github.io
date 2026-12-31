---
title: Plugins
weight: 90
description: Formate, Radiosender, Effekte und Visualisierungen hinzufügen.
---
Was nur wenige brauchen, kommt bei Bedarf, als Plugin. [Unsere Seite](/plugins) führt alle auf.

## Eines installieren {#install}

- Klicken Sie auf [unserer Seite](/plugins) auf **Installieren**;
- oder nehmen Sie die Seite **Plugins** der Einstellungen (`Ctrl+P`);
- oder ziehen Sie eine `.llama`-Datei auf das Hauptfenster.

![Die Plugins in den Einstellungen](preferences-plugins)

Die Einstellungen zeigen, was jedes Plugin abspielt oder enthält und mit welchen Servern es sich verbindet, noch bevor Sie es installieren. Dort schalten Sie es auch aus oder entfernen es. All das wirkt sofort, ohne Neustart.

Mit der Tastatur führt `→` zur Liste und `←` zurück zu den Seiten. `Enter` installiert, `Space` schaltet aus oder ein, und `Delete` entfernt.

## Wenn eine Datei eines braucht {#formats}

Öffnen Sie ein Modul oder eine MIDI-Datei, und der Player bietet das Plugin an:

![Ein Fenster bietet das Plugin an, das eine Datei braucht](plugin-needed)

**Herunterladen und abspielen** macht beides. Nach **Nicht jetzt** fragt der Player bis zum nächsten Start nicht mehr.

Die Dateiinfo (`Alt+3`) eines Moduls enthält die Namen seiner Klänge, in denen viele Autoren Nachrichten hinterlassen haben.

![Dateiinfo eines Moduls](module-info)

## MIDI {#midi}

Eine MIDI-Datei enthält nur Noten. Die Instrumente kommen aus einer Klangbank, einer `.sf2`-Datei. Der Player nimmt die Ihres Systems oder eine andere, die Sie auf der Seite **MIDI-Klangbank** der Einstellungen auswählen:

![Die Klangbank in den Einstellungen](preferences-midi)

Unter Linux haben die Distributionen Pakete mit Klangbänken. Ist keine da, meldet der Player, dass MIDI eine braucht.

## Klangeffekte {#sound-effects}

Dieses Plugin enthält einen Hall für das Echo eines Raums und einen Kompressor, um Leises zu hören, ohne dass der Rest zu laut wird. Auf der Seite **Effekte** der Einstellungen wenden Sie sie an:

![Die Effekte in den Einstellungen](preferences-effects)

Der Ton durchläuft sie von oben nach unten in der Liste, dann den Equalizer. Änderungen hören Sie sofort. Ein Effekt, der versagt oder für Ihren Computer zu langsam ist, wird ausgeschaltet.

## Updates und Sicherheit {#updates}

Der Begrüßungsbildschirm aktualisiert Ihre Plugins. **Plugins automatisch aktualisieren**, unten auf der Seite, schaltet das aus.

Nach einem Update des Players kann es sein, dass ein Plugin nicht mehr dazu passt. Es bleibt dann ausgeschaltet, bis es auch dafür ein Update gibt, und der Player sagt es Ihnen.

Der Code eines Plugins kommt nur an die Datei oder den Ton heran, den er bekommt: weder an Ihre anderen Dateien noch ans Netz. Wenn ein Plugin etwas im Internet sucht, fragt der Player für es an, und zwar nur bei den Servern, die in den Einstellungen stehen.

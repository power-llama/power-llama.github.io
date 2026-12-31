---
title: Radiosender und Adressen
weight: 60
description: Internetradios finden oder eine Adresse abspielen.
---
## Einen Sender finden {#find}

Dafür brauchen Sie das Plugin [Radiosender](/plugins). Dann öffnet `Ctrl+R` oder **Radiosender...** im Menü dieses Fenster:

![Das Fenster der Radiosender](radios)

Geben Sie einen Namen ein, oder wählen Sie ein Genre oder ein Land. Ohne Angabe zeigt es die beliebtesten Sender. `Enter` spielt einen ab, `Ctrl+Enter` fügt ihn zur Wiedergabeliste hinzu.

Die Sender kommen von [Radio Browser](https://www.radio-browser.info/), einem freien Verzeichnis, das alle ergänzen können. Nicht alle haben ein Genre, und die, die Power Llama nicht abspielen kann, fehlen in der Liste.

Das Verzeichnis erhält, wonach Sie suchen und welchen Sender Sie aus diesem Fenster abspielen. Solange das Fenster geschlossen ist, erhält es nichts.

## Eine Adresse abspielen {#address}

Dafür brauchen Sie kein Plugin. `Ctrl+L` fragt nach der Adresse eines Senders, einer Datei oder einer Wiedergabeliste und spielt sie ab. Ist die Wiedergabeliste aktiv, wird die Adresse stattdessen hinzugefügt.

![Adresse abspielen](address)

Der Titel zeigt, was der Sender spielt, sofern er es mitteilt. Bricht die Verbindung ab, versucht der Player es erneut und spielt von selbst weiter.

`Alt+I` legt den Sender in Ihren [Lesezeichen](/manual/playlist#bookmarks) ab.

## Was nicht läuft {#limits}

- Sender in HLS (`.m3u8`) laufen nicht.
- Sender in HE-AAC, oft AAC+ genannt, laufen ohne die höchsten Töne.

---
title: Skins
weight: 70
description: Skins installieren, durchsehen und selbst machen.
---
Power Llama lädt klassische Winamp-Skins (`.wsz`). Moderne (`.wal`) werden nicht unterstützt.

## Einen installieren {#install}

- Klicken Sie auf [unserer Skin-Seite](/skins) auf **Installieren**;
- oder ziehen Sie eine `.wsz`-Datei auf das Hauptfenster;
- oder wählen Sie im Menü **Skins**, dann **Skin laden...**;
- oder öffnen Sie die Datei im Dateimanager mit Power Llama. Unter macOS geht das noch nicht.

Der Player kopiert den Skin in seinen Skin-Ordner und führt ihn im Menü auf. Im [Winamp Skin Museum](https://skins.webamp.org) gibt es Tausende.

## Einen auswählen {#browse}

`Alt+S` öffnet die Skin-Auswahl. Der Player trägt jeden Skin, während Sie durch die Liste gehen.

![Die Skin-Auswahl](skin-browser)

**Zufälliger Skin bei jeder Datei** ist für alle, die sich nicht entscheiden können.

## Zu klein? {#size}

Skins wurden für kleinere Bildschirme gezeichnet. `Ctrl+D` verdoppelt ihre Größe.

## Einen machen {#make}

Ein Skin ist eine Zip-Datei mit Bitmaps, deren Name auf `.wsz` endet. Um mit denen des Standard-Skins anzufangen, holen Sie sich den [Quellcode](https://github.com/power-llama/power-llama), dann:

```bash
cargo run --example export_skin -- my-skin
```

Was einem Skin fehlt, kommt aus dem Standard-Skin.

---
title: Ein eigenes Design machen
weight: 75
description: Ein Skin für die klassischen Fenster, ein Design aus einem Bild oder zwei Farben, oder eine .poncho-Datei, die alles ändert.
---
Power Llama hat zwei Ansichten, und jede hat ihre eigene Garderobe: Skins für die klassische, Designs für die moderne. Wählen Sie, was Sie einkleiden möchten, vom Schnellsten zum Umfassendsten:

| Sie möchten | Sie brauchen |
| --- | --- |
| [ein modernes Design aus einem Bild oder zwei Farben](#picture) | nur den Player |
| [ein modernes Design, in dem alles von Ihnen ist](#poncho) | einen Texteditor |
| [einen Skin für die klassischen Fenster](#classic) | einen Pixel-Editor |

Wie Sie das Ergebnis weitergeben, steht [am Ende der Seite](#share).

{{< needs-test >}}

## Modern: ein Bild und ein Akzent {#picture}

1. Wählen Sie **Moderne Ansicht** im Menü.
2. Ziehen Sie ein Bild (`.jpg` oder `.png`) auf das Fenster. Oder wählen Sie **Neues Design...** auf der Seite **Moderne Designs** der Einstellungen, wenn Sie nur Farben möchten.
3. Der Player trägt das Design sofort und nimmt die beiden Farben aus dem Bild. Ändern Sie sie, wenn Sie möchten: Klicken Sie auf eine Farbe, um sie auszuwählen, oder geben Sie sie ein, zum Beispiel `#4fd1c5`.
4. Geben Sie ihm einen Namen, und klicken Sie auf **Erstellen**.

![Das Fenster, das ein Design erstellt](new-theme)

**Hintergrund** ist die Farbe des Fensters, **Akzent** die von allem, was auffallen soll: Hauptschaltfläche, Regler, Spektrum. Alle anderen werden aus diesen beiden berechnet, damit Texte immer lesbar bleiben. Aus demselben Grund liegt ein Schleier über dem Bild: Je mehr Kontrast es hat, desto dichter ist er.

![Ein Design aus einem einzigen Bild](modern-picture)

Eilig? **Design laden...** nimmt auch ein Bild und fragt nichts.

### Weitergehen {#picture-file}

Das Design, das Sie gemacht haben, ist ein Ordner mit einer kurzen Datei, `theme.toml`. **Design-Ordner öffnen** zeigt ihn. Mehr steht nicht darin:

```toml
name = "Mountains"

[colors]
background = "#0e1c2a"
accent = "#f5d9c0"

[window]
background = { image = "picture.jpg", fit = "cover", shade = "#0e1c2acc" }

[playlist]
background = { color = "surface", opacity = 0.8 }

[controls]
background = { color = "raised", opacity = 0.8 }
```

`shade` ist der Schleier: Seine letzten zwei Ziffern sagen, wie dicht er ist, von `00` bis `ff`. Alles aus dem nächsten Abschnitt lässt sich in dieser Datei ergänzen.

## Modern: eine .poncho-Datei {#poncho}

Ein Design kann Farben, Hintergründe, Bilder, Schriften, Rahmen, Ecken und Größen der modernen Ansicht ändern. Es verschiebt nie etwas und enthält kein Skript.

### Anfangen {#start}

1. Wählen Sie auf der Seite **Moderne Designs** der Einstellungen das Design, das Ihrem Ziel am nächsten kommt, dann **Dieses Design kopieren**. Sein Ordner öffnet sich.
2. Öffnen Sie `theme.toml` in einem Texteditor. Jede Einstellung steht darin, mit einem Kommentar auf Englisch.
3. Ändern Sie etwas, und speichern Sie: Der Player zeigt es sofort.
4. Wenn etwas nicht stimmt, sagt dieselbe Seite der Einstellungen, was, mit der Nummer der Zeile. Der Rest des Designs wird trotzdem angezeigt.

![Die Seite der Designs in den Einstellungen](preferences-themes)

Was ein Design nicht festlegt, kommt aus **Dunkel**, dem Design des Programms. Sie können also auch mit einer leeren Datei anfangen und nur schreiben, was anders ist:

```toml
name = "My theme"

[colors]
background = "#2d1b3d"
accent = "#ff7ac6"
```

Die Datei ist in [TOML](https://toml.io) geschrieben: Ein Name in eckigen Klammern beginnt einen Abschnitt, danach ist jede Zeile eine Einstellung. Was außerhalb von Anführungszeichen auf ein `#` folgt, ist ein Kommentar.

### Ein ganzes Beispiel {#example}

![Das Design Ocean](modern-ocean)

Zwei Bilder gehören dazu, im selben Ordner: `waves.png`, 320 x 96 Pixel, dessen linker und rechter Rand aneinanderpassen, und `buoy.png`, 240 x 240 Pixel. Beide liegen [in den Quellen dieser Website](https://github.com/power-llama/power-llama.github.io/tree/main/shots/themes/ocean).

{{< theme ocean >}}

### Farben {#colors}

`[colors]` gibt Farben Namen, und der Rest der Datei verwendet diese Namen. Hier wird eine Farbe immer `#rrggbb` geschrieben, oder `#rrggbbaa`, um hindurchzusehen.

| Name | Verwendet für |
| --- | --- |
| `background` | das Fenster |
| `accent` | Hauptschaltfläche, Regler, Spektrum und alles, was eingeschaltet ist |
| `surface` | hinter der Wiedergabeliste |
| `raised` | hinter den Bedienelementen, und der kleine Player |
| `field` | die Suche und die Zeile unter der Maus |
| `line` | Rahmen |
| `rail` | der verbleibende Teil eines Reglers |
| `text` | Texte |
| `soft` | Nebentexte, zurückhaltende Schaltflächen |
| `chosen` | hinter der Zeile, die gerade spielt |
| `on_chosen` | der Text dieser Zeile |
| `on_accent` | das Zeichen der Hauptschaltfläche |
| `handle` | der Griff der Regler |

Sobald Sie `background` oder `accent` angeben, werden die fehlenden Farben daraus berechnet. Fügen Sie beliebige Namen hinzu, wie `coral` im Beispiel.

Überall sonst kann eine Farbe sein:

| Geschrieben | Bedeutet |
| --- | --- |
| `"accent"` | ein Name aus `[colors]` |
| `"#4fd1c5"` | eine Farbe |
| `"#4fd1c580"` | dieselbe, halb durchsichtig |
| `"none"` | nichts |

### Hintergründe {#backgrounds}

Wo eine Tabelle weiter unten *Hintergrund* sagt, passt eine Farbe oder eines davon:

| Geschrieben | Bedeutet |
| --- | --- |
| `{ color = "surface", opacity = 0.8 }` | eine durchsichtige Farbe, von 0 bis 1 |
| `{ from = "blue", to = "accent", angle = 90 }` | ein Verlauf. Der Winkel sagt, wohin er geht: 0 nach oben, 90 nach rechts, 180 nach unten, das ist der Standard |
| `{ image = "clasp.png" }` | ein Bild, auf seinen Platz gestreckt |
| `{ image = "mountains.jpg", fit = "cover" }` | ein Bild, das seinen Platz füllt und abgeschnitten wird, wo es zu groß ist |
| `{ image = "band.png", tile = true }` | ein Bild, das sich wiederholt, so hoch wie sein Platz |
| `{ image = "dots.png", tile = true, size = 32 }` | dasselbe, 32 Punkte hoch: von 4 bis 1000 |
| `{ image = "band.png", tile = true, shade = "#00000080" }` | ein beliebiges Bild unter einer Farbe |

### Rahmen, Ecken und Größen {#sizes}

Größen sind in Punkten: Einer ist ein Pixel, außer auf Bildschirmen, auf denen das System alles vergrößert.

- `border = { color = "line", width = 1 }`: Die Breite geht von 0, also keinem Rahmen, bis 20.
- `rounding = 12`: wie rund die Ecken sind, von 0 bis 100. Für einen Kreis geben Sie die halbe Größe an.

Jeder Wert lässt sich einzeln setzen: `border = { width = 2 }` behält die Farbe.

### Schriften {#fonts}

| `[fonts]` | |
| --- | --- |
| `text` | die Texte |
| `title` | die Titel. Wenn nur `text` angegeben ist, nehmen sie dieselbe |

Geben Sie `"default"` an, den Namen einer Schrift des Computers oder eine Datei des Designs, in `.ttf`, `.otf` oder `.ttc`:

```toml
[fonts]
text = "my-font.ttf"
title = "Georgia"
```

Eine Schrift Ihres Computers fehlt vielleicht auf dem von anderen: Legen Sie die Datei in das Design, wenn ihre Lizenz es erlaubt.

### Das Fenster {#window}

| Einstellung | Was sie ist |
| --- | --- |
| `[window]` | |
| `background`, `border`, `rounding` | das Fenster selbst |
| `[title_bar]` | |
| `background` | hinter der Titelleiste |
| `text`, `buttons` | Farben ihres Textes und ihrer Schaltflächen |
| `[cover]` | |
| `border`, `rounding` | um das Cover. Sein `rounding` geht bis 200 |
| `placeholder` | das Bild, wenn es kein Cover gibt: `"llamelody"` oder eine Datei des Designs |
| `[song]` | |
| `title`, `artist` | Farben der beiden Texte unter dem Cover |
| `[bottom]` | |
| `background`, `height` | ein Saum ganz unten, bis 14 Punkte hoch. Keiner, wenn `height` 0 ist |

### Die Wiedergabeliste {#playlist}

| Einstellung | Was sie ist |
| --- | --- |
| `[playlist]` | auch der Equalizer, der ihren Platz einnimmt |
| `background`, `border`, `rounding` | die Fläche |
| `title`, `text`, `details` | Farben ihres Titels, der Zeilen sowie der Nummern und Dauern |
| `odd` | Hintergrund jeder zweiten Zeile |
| `line_rounding` | Ecken der Zeilen |
| `hovered`, `selected`, `playing` | die Zeile unter der Maus, die ausgewählten und die, die gerade spielt: `{ background = "field", color = "text" }` |
| `[search]` | |
| `background`, `border`, `rounding`, `text` | das Suchfeld |
| `[scroll_bar]` | |
| `width` | bis 30 |
| `background`, `border`, `rounding` | die Leiste |
| `handle`, `hovered` | Hintergründe ihres Griffs, und desselben unter der Maus |

### Schaltflächen {#buttons}

| Einstellung | Was sie ist |
| --- | --- |
| `[controls]` | |
| `background`, `border` | hinter den Schaltflächen. Der Rahmen ist eine Linie darüber |
| `[button]` | alle Schaltflächen außer der wichtigsten |
| `background`, `border`, `rounding` | die Schaltfläche |
| `color` | ihr Zeichen |
| `quiet`, `on` | Farbe von Zufallswiedergabe und Wiederholung, aus und an |
| `hovered`, `pressed` | unter der Maus und gedrückt: `{ background = "field", color = "text" }` |
| `[main_button]` | Wiedergabe und Pause |
| `background`, `border`, `rounding`, `color` | wie oben |

`[icons]` ersetzt die Zeichen durch Bilder des Designs. Zeichnen Sie sie weiß auf durchsichtigem Hintergrund: Jedes nimmt die Farbe seiner Schaltfläche an.

```toml
[icons]
play = "my-play.png"
pause = "my-pause.png"
```

Ihre Namen: `play`, `pause`, `stop`, `previous`, `next`, `shuffle`, `repeat`, `volume`, `muted`, `equalizer`, `visuals`, `search`, `add`, `menu`, `small`, `large`, `minimize`, `maximize`, `close`, `list`.

### Regler {#slides}

`[position]`, `[volume]` und `[equalizer]` haben dieselben Einstellungen:

| Einstellung | Was sie ist |
| --- | --- |
| `size` | wie dick der Regler ist, bis 36 |
| `before`, `after` | Hintergründe des erledigten und des verbleibenden Teils |
| `border`, `rounding` | um den Regler |
| `handle` | `{ background = "handle", size = 16, rounding = 8 }`, dessen `size` bis 48 geht |
| `place` | nur für `[position]`: `"inside"` oder `"edge"`, von einem Rand des Fensters zum anderen |

Ein gewebtes Band über das ganze Fenster, wie das von Llamelody:

```toml
[position]
place = "edge"
size = 30
before = { image = "band.png", tile = true }
after = { image = "band.png", tile = true, shade = "#3d0311bd" }
rounding = 0
handle = { background = { image = "pompom.png" }, size = 32 }
```

### Spektrum {#spectrum}

| `[spectrum]` | |
| --- | --- |
| `style` | `"bars"` für Balken oder `"line"` für eine Linie |
| `count` | Zahl der Balken, von 2 bis 128 |
| `gap`, `rounding` | Abstand der Balken, bis 50, und ihre Ecken |
| `background` | hinter ihnen |
| `bars` | eine Liste von Hintergründen, von den tiefen zu den hohen Tönen. Ist sie kürzer als die Zahl der Balken, beginnt sie von vorn. Eine Linie nimmt die Farbe des ersten |
| `peaks` | Farbe der Marken, die langsam fallen |

Ein Regenbogen aus sechs Farben:

```toml
[spectrum]
count = 24
bars = ["#ff5f5f", "#ffa64d", "#ffe14d", "#5fd97a", "#4da6ff", "#b07aff"]
```

### Der kleine Player {#small}

Er sieht aus wie der große. Um etwas nur dort zu ändern, setzen Sie `small.` vor den Namen eines Abschnitts. Das geht mit allen außer `[colors]`, `[fonts]` und `[icons]`.

```toml
[small.window]
background = "accent"

[small.song]
title = "on_accent"
artist = "on_accent"
```

### Grenzen {#limits}

- `theme.toml` hat höchstens 256 KB, jede andere Datei 32 MB, und alle zusammen 64 MB.
- Ein Design hat höchstens 64 Bilder und Schriften, alle im selben Ordner.
- Bilder sind `.png`- oder `.jpg`-Dateien. Solche mit mehr als 2048 Pixeln werden verkleinert.

## Klassisch: ein Skin {#classic}

Ein klassischer Skin ist ein Satz Bitmaps. Der Player schneidet jede Schaltfläche, jede Ziffer und jeden Buchstaben daraus aus, immer an derselben Stelle: Sie malen darüber, und nichts verschiebt sich.

1. Laden Sie [`llamelody.wsz`](https://github.com/power-llama/skins/raw/refs/heads/main/llamelody/llamelody.wsz) herunter, einen Skin von uns, den Sie beliebig ändern dürfen. Es ist eine Zip-Datei: Benennen Sie sie in `llamelody.zip` um, und öffnen Sie sie.
2. Wählen Sie im Menü **Skins**, dann **Skin-Ordner öffnen**. Legen Sie dort einen Ordner mit dem Namen Ihres Skins an, und kopieren Sie die Dateien hinein.
3. Übermalen Sie die Bitmaps in einem Pixel-Editor, ohne ihre Größe zu ändern. Speichern Sie sie als BMP mit 24 Bit.
4. Wählen Sie Ihren Ordner im Menü **Skins**. Wählen Sie ihn nach jeder Änderung erneut.

Beginnen Sie mit `main.bmp`, `titlebar.bmp` und `cbuttons.bmp`: Schon sieht das Hauptfenster nach Ihnen aus. Was einem Skin fehlt, kommt aus dem Standard-Skin, nicht von Llamelody: Löschen Sie ihre Dateien, um ohne sie auszukommen.

### Bitmaps {#bitmaps}

| Datei | Pixel | Was darin ist |
| --- | --- | --- |
| `main.bmp` | 275 x 116 | der Hintergrund des Hauptfensters |
| `titlebar.bmp` | 344 x 87 | seine Titelleiste, aktiv und inaktiv, und in der Minimalansicht |
| `cbuttons.bmp` | 136 x 36 | zurück, Wiedergabe, Pause, Stopp, weiter und öffnen. Darunter dieselben gedrückt |
| `shufrep.bmp` | 92 x 85 | Zufallswiedergabe, Wiederholung und die Schaltflächen für Equalizer und Wiedergabeliste |
| `posbar.bmp` | 307 x 10 | der Regler der Position, dann sein Griff, losgelassen und gehalten |
| `volume.bmp` | 68 x 433 | die Lautstärke: 28 Bilder von stumm bis voll, untereinander, dann der Griff |
| `balance.bmp` | 68 x 433 | dasselbe für die Balance, von der Mitte zu einer Seite. Fehlt sie, wird `volume.bmp` verwendet |
| `monoster.bmp` | 56 x 24 | Stereo und Mono, leuchtend, dann aus |
| `playpaus.bmp` | 42 x 9 | die kleinen Zeichen für Wiedergabe, Pause und Stopp |
| `nums_ex.bmp` | 108 x 13 | die Ziffern der Zeit, 9 Pixel breit, und das Minuszeichen. Ältere Skins haben `numbers.bmp` |
| `text.bmp` | 155 x 18 | die Buchstaben des Titels, je 5 x 6 Pixel |
| `eqmain.bmp` | 275 x 315 | der Equalizer, seine Schaltflächen, seine Regler und die Farben seiner Kurve |
| `eq_ex.bmp` | 275 x 56 | der Equalizer in der Minimalansicht |
| `pledit.bmp` | 280 x 186 | Ränder und Schaltflächen der Wiedergabeliste. Manche Teile wiederholen sich, wenn sie wächst |
| `gen.bmp` | 194 x 109 | der Rahmen der anderen Fenster |
| `genex.bmp` | 112 x 59 | ihre Schaltflächen, und ihre Farben in der ersten Zeile |

Um zu sehen, wo jedes Element liegt, holen Sie sich die Bitmaps des Standard-Skins. Dafür brauchen Sie [Rust](https://www.rust-lang.org) und den [Quellcode](https://github.com/power-llama/power-llama):

```bash
cargo run --example export_skin -- my-skin
```

### Farben {#classic-colors}

`viscolor.txt` enthält die 24 Farben der Visualisierung, eine je Zeile: Rot, Grün und Blau, von 0 bis 255.

| Zeilen | Farbe |
| --- | --- |
| 1 | des Hintergrunds |
| 2 | seiner Punkte |
| 3 bis 18 | des Spektrums, von oben nach unten |
| 19 bis 23 | des Oszilloskops |
| 24 | der Spitzen |

`pledit.txt` enthält Farben und Schrift der Wiedergabeliste: eine Zeile, die, die gerade spielt, der Hintergrund und was ausgewählt ist.

```ini
[Text]
Normal=#E0A038
Current=#FFF6E2
NormalBG=#0E0C10
SelectedBG=#543E68
Font=Arial
```

### Ungewöhnliche Formen {#regions}

Mit `region.txt` ist ein Fenster kein Rechteck mehr: Man sieht nur, was in den Polygonen liegt. `NumPoints` sagt, wie viele Punkte jedes Polygon hat, und `PointList`, wo sie sind. Hier sind die Ecken des Hauptfensters abgeschnitten:

```ini
[Normal]
NumPoints=8
PointList=6,0, 269,0, 275,6, 275,110, 269,116, 6,116, 0,110, 0,6
```

`[Normal]` ist das Hauptfenster, `[WindowShade]` dasselbe in der Minimalansicht, `[Equalizer]` und `[EqualizerWS]` der Equalizer. Die Wiedergabeliste ist immer ein Rechteck.

### Mauszeiger {#cursors}

`.cur`-Dateien ändern den Mauszeiger, auch mit einer Animation. Ihre Namen sagen, wo sie gelten: `normal.cur` auf dem Hauptfenster, `titlebar.cur` auf seiner Titelleiste, `posbar.cur` auf der Position, `volbal.cur` auf der Lautstärke, `eqnormal.cur` auf dem Equalizer, `pnormal.cur` auf der Wiedergabeliste.

## Weitergeben {#share}

- **Ein modernes Design**: **Exportieren...** auf der Seite **Moderne Designs** der Einstellungen macht eine einzige `.poncho`-Datei daraus. Alle können sie mit Power Llama öffnen oder auf das Fenster ziehen.
- **Ein klassischer Skin**: Packen Sie seine Dateien in eine Zip-Datei, und ändern Sie das Ende ihres Namens von `.zip` in `.wsz`.

Von Ihrer eigenen Website aus kann ein Link es installieren. Der Player fragt, bevor er etwas herunterlädt:

```html
<a href="power-llama://install?url=https://example.com/ocean.poncho">Install</a>
```

Geben Sie nur weiter, was Sie weitergeben dürfen, vor allem bei Bildern und Schriften. Eine Datei namens `LICENSE` oder `README.md` neben `theme.toml` bleibt in der `.poncho`-Datei.

---
title: Make your own theme
weight: 75
description: A skin for the classic windows, a theme from a picture or two colors, or a .poncho file that changes everything.
---
Power Llama has two views, and each one has its own clothes. Choose the one that you want to dress, from the quickest to the most complete:

| You want | You need |
| --- | --- |
| [a modern theme from a picture or two colors](#picture) | only the player |
| [a modern theme where everything is yours](#poncho) | a text editor |
| [a skin for the classic windows](#classic) | a pixel editor |

To share the result, see [the end of the page](#share).

{{< needs-test >}}

## Modern: a picture and an accent {#picture}

1. Choose **Modern view** in the menu.
2. Drop a picture (`.jpg` or `.png`) on the window. Or choose **New theme...**, on the page **Modern themes** of the preferences, if you only want colors.
3. The player wears the theme at once, and takes the two colors from the picture. Change them if you like: click on a color to pick it, or type it, such as `#4fd1c5`.
4. Give it a name, and click **Create**.

![The window that makes a theme](new-theme)

**Background** is the color of the window, and **Accent** that of what must be seen: the main button, the slides, the spectrum. All the others are computed from these two, so that texts can always be read. For the same reason, a veil covers the picture: the more contrast it has, the thicker the veil.

![A theme made from a single picture](modern-picture)

In a hurry? **Load theme...** also takes a picture, and asks nothing.

### Go further {#picture-file}

The theme that you made is a folder with a short file, `theme.toml`. **Open the themes folder** shows it. This is all there is in it:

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

`shade` is the veil: its last two digits say how thick it is, from `00` to `ff`. Everything in the next section can be added to this file.

## Modern: a .poncho file {#poncho}

A theme can change the colors, backgrounds, pictures, fonts, borders, corners and sizes of the modern view. It never moves things, and has no script.

### Start {#start}

1. On the page **Modern themes** of the preferences, choose the theme that is the nearest to what you want, then **Copy this theme**. Its folder opens.
2. Open `theme.toml` in a text editor. Every setting is there, with a comment.
3. Change something, and save: the player shows it at once.
4. When something is wrong, the same page of the preferences says what, with the number of the line. The rest of the theme is still shown.

![The page of the themes in the preferences](preferences-themes)

What a theme does not say comes from **Dark**, the theme of the program. So you can also start from an empty file, and only write what differs:

```toml
name = "My theme"

[colors]
background = "#2d1b3d"
accent = "#ff7ac6"
```

The file is in [TOML](https://toml.io): a name between square brackets opens a section, then each line is a setting. What follows a `#` outside of quotes is a comment.

### A whole example {#example}

![The theme Ocean](modern-ocean)

Two pictures go with it, in the same folder: `waves.png`, 320 x 96 pixels, whose left and right sides join, and `buoy.png`, 240 x 240 pixels. Both are [in the sources of this site](https://github.com/power-llama/power-llama.github.io/tree/main/shots/themes/ocean).

{{< theme ocean >}}

### Colors {#colors}

`[colors]` gives names to colors, and the rest of the file uses these names. Here, a color is always written `#rrggbb`, or `#rrggbbaa` to see through it.

| Name | Used for |
| --- | --- |
| `background` | the window |
| `accent` | the main button, the slides, the spectrum, what is on |
| `surface` | behind the playlist |
| `raised` | behind the controls, and the small player |
| `field` | the search, and the line under the mouse |
| `line` | borders |
| `rail` | what is left of a slide |
| `text` | texts |
| `soft` | second texts, quiet buttons |
| `chosen` | behind the line that plays |
| `on_chosen` | the text of this line |
| `on_accent` | the sign of the main button |
| `handle` | the handle of the slides |

As soon as you give `background` or `accent`, those that you leave out are computed from them. Add any name that you need, such as `coral` in the example.

Everywhere else, a color can be:

| Written | Is |
| --- | --- |
| `"accent"` | a name of `[colors]` |
| `"#4fd1c5"` | a color |
| `"#4fd1c580"` | the same, half seen through |
| `"none"` | nothing |

### Backgrounds {#backgrounds}

Where a table below says *background*, a color goes, or any of these:

| Written | Is |
| --- | --- |
| `{ color = "surface", opacity = 0.8 }` | a color seen through, from 0 to 1 |
| `{ from = "blue", to = "accent", angle = 90 }` | a gradient. The angle is where it goes: 0 up, 90 to the right, 180 down, which is the default |
| `{ image = "clasp.png" }` | a picture, stretched to its place |
| `{ image = "mountains.jpg", fit = "cover" }` | a picture that fills its place, cut where it is too large |
| `{ image = "band.png", tile = true }` | a picture that is repeated, at the height of its place |
| `{ image = "dots.png", tile = true, size = 32 }` | the same, 32 points high: from 4 to 1000 |
| `{ image = "band.png", tile = true, shade = "#00000080" }` | any picture, under a color |

### Borders, corners and sizes {#sizes}

Sizes are in points: one is a pixel, except on the screens where the system enlarges everything.

- `border = { color = "line", width = 1 }`: the width goes from 0, which is none, to 20.
- `rounding = 12`: how round the corners are, from 0 to 100. For a circle, give half of the size.

Each of these can be set alone: `border = { width = 2 }` keeps the color.

### Fonts {#fonts}

| `[fonts]` | |
| --- | --- |
| `text` | the texts |
| `title` | the titles. When only `text` is given, they take it too |

Give `"default"`, the name of a font of the computer, or a file of the theme, in `.ttf`, `.otf` or `.ttc`:

```toml
[fonts]
text = "my-font.ttf"
title = "Georgia"
```

A font of the computer may not be on that of someone else: put the file in the theme if its license allows it.

### The window {#window}

| Setting | What it is |
| --- | --- |
| `[window]` | |
| `background`, `border`, `rounding` | the window itself |
| `[title_bar]` | |
| `background` | behind the title bar |
| `text`, `buttons` | colors of its text and of its buttons |
| `[cover]` | |
| `border`, `rounding` | around the cover. Its `rounding` goes up to 200 |
| `placeholder` | the picture when there is no cover: `"llamelody"`, or a file of the theme |
| `[song]` | |
| `title`, `artist` | colors of the two texts under the cover |
| `[bottom]` | |
| `background`, `height` | an edge below everything, up to 14 points high. None when `height` is 0 |

### The playlist {#playlist}

| Setting | What it is |
| --- | --- |
| `[playlist]` | also the equalizer, which takes its place |
| `background`, `border`, `rounding` | the panel |
| `title`, `text`, `details` | colors of its title, of the lines, and of the numbers and durations |
| `odd` | background of every other line |
| `line_rounding` | corners of the lines |
| `hovered`, `selected`, `playing` | the line under the mouse, those that are selected, and the one that plays: `{ background = "field", color = "text" }` |
| `[search]` | |
| `background`, `border`, `rounding`, `text` | the field of the search |
| `[scroll_bar]` | |
| `width` | up to 30 |
| `background`, `border`, `rounding` | the bar |
| `handle`, `hovered` | backgrounds of its handle, and of the same under the mouse |

### Buttons {#buttons}

| Setting | What it is |
| --- | --- |
| `[controls]` | |
| `background`, `border` | behind the buttons. The border is a line above them |
| `[button]` | all the buttons but the main one |
| `background`, `border`, `rounding` | the button |
| `color` | its sign |
| `quiet`, `on` | color of shuffle and repeat when they are off, then on |
| `hovered`, `pressed` | under the mouse, then held: `{ background = "field", color = "text" }` |
| `[main_button]` | play and pause |
| `background`, `border`, `rounding`, `color` | as above |

`[icons]` replaces the signs by pictures of the theme. Draw them in white on a transparent background: each one takes the color of its button.

```toml
[icons]
play = "my-play.png"
pause = "my-pause.png"
```

Their names: `play`, `pause`, `stop`, `previous`, `next`, `shuffle`, `repeat`, `volume`, `muted`, `equalizer`, `visuals`, `search`, `add`, `menu`, `small`, `large`, `minimize`, `maximize`, `close`, `list`.

### Slides {#slides}

`[position]`, `[volume]` and `[equalizer]` have the same settings:

| Setting | What it is |
| --- | --- |
| `size` | how thick the slide is, up to 36 |
| `before`, `after` | backgrounds of what is done, and of what is left |
| `border`, `rounding` | around the slide |
| `handle` | `{ background = "handle", size = 16, rounding = 8 }`, whose `size` goes up to 48 |
| `place` | only for `[position]`: `"inside"`, or `"edge"`, from one side of the window to the other |

A woven band that goes across the whole window, as that of Llamelody:

```toml
[position]
place = "edge"
size = 30
before = { image = "band.png", tile = true }
after = { image = "band.png", tile = true, shade = "#3d0311bd" }
rounding = 0
handle = { background = { image = "pompom.png" }, size = 32 }
```

### Spectrum {#spectrum}

| `[spectrum]` | |
| --- | --- |
| `style` | `"bars"` or `"line"` |
| `count` | how many bars, from 2 to 128 |
| `gap`, `rounding` | room between the bars, up to 50, and their corners |
| `background` | behind them |
| `bars` | a list of backgrounds, from the low sounds to the high ones. When it is shorter than the bars, it starts again. A line takes the color of the first one |
| `peaks` | color of the marks that fall slowly |

A rainbow, from six colors:

```toml
[spectrum]
count = 24
bars = ["#ff5f5f", "#ffa64d", "#ffe14d", "#5fd97a", "#4da6ff", "#b07aff"]
```

### The small player {#small}

It looks like the large one. To change something only there, put `small.` before the name of a section. All of them can be used but `[colors]`, `[fonts]` and `[icons]`.

```toml
[small.window]
background = "accent"

[small.song]
title = "on_accent"
artist = "on_accent"
```

### Limits {#limits}

- `theme.toml` has at most 256 KB, any other file 32 MB, and all of them 64 MB.
- A theme has at most 64 pictures and fonts, all in the same folder.
- Pictures are `.png` or `.jpg` files. Those of more than 2048 pixels are reduced.

## Classic: a skin {#classic}

A classic skin is a set of bitmaps. The player cuts each button, digit and letter out of them, always at the same place: you paint over, and nothing moves.

1. Download [`llamelody.wsz`](https://github.com/power-llama/skins/raw/refs/heads/main/llamelody/llamelody.wsz), our own skin, which you may change as you like. It is a zip file: rename it to `llamelody.zip`, and open it.
2. In the menu, choose **Skins**, then **Open the skins folder**. Make a folder there with the name of your skin, and copy the files in it.
3. Paint over the bitmaps in a pixel editor, without changing their size. Save them in BMP, 24 bits.
4. Choose your folder in the menu **Skins**. After each change, choose it again.

Start with `main.bmp`, `titlebar.bmp` and `cbuttons.bmp`: the main window already looks like yours. What a skin lacks comes from the default one, not from Llamelody: delete her files to do without them.

### Bitmaps {#bitmaps}

| File | Pixels | What is in it |
| --- | --- | --- |
| `main.bmp` | 275 x 116 | the background of the main window |
| `titlebar.bmp` | 344 x 87 | its title bar, with and without the focus, and in windowshade mode |
| `cbuttons.bmp` | 136 x 36 | previous, play, pause, stop, next and open. Below, the same when pressed |
| `shufrep.bmp` | 92 x 85 | shuffle, repeat, and the buttons of the equalizer and of the playlist |
| `posbar.bmp` | 307 x 10 | the slide of the position, then its handle, released and held |
| `volume.bmp` | 68 x 433 | the volume: 28 pictures from silent to full, one below the other, then the handle |
| `balance.bmp` | 68 x 433 | the same for the balance, from the center to one side. Without it, `volume.bmp` is used |
| `monoster.bmp` | 56 x 24 | stereo and mono, lit, then off |
| `playpaus.bmp` | 42 x 9 | the small signs of playing, paused and stopped |
| `nums_ex.bmp` | 108 x 13 | the digits of the time, 9 pixels wide, and the minus sign. Older skins have `numbers.bmp` |
| `text.bmp` | 155 x 18 | the letters of the title, 5 x 6 pixels each |
| `eqmain.bmp` | 275 x 315 | the equalizer, its buttons, its slides and the colors of its curve |
| `eq_ex.bmp` | 275 x 56 | the equalizer in windowshade mode |
| `pledit.bmp` | 280 x 186 | the edges and the buttons of the playlist. Some parts are repeated when it grows |
| `gen.bmp` | 194 x 109 | the frame of the other windows |
| `genex.bmp` | 112 x 59 | their buttons, and their colors on the first line |

To see where each element is, get the bitmaps of the default skin. This needs [Rust](https://www.rust-lang.org) and the [source code](https://github.com/power-llama/power-llama):

```bash
cargo run --example export_skin -- my-skin
```

### Colors {#classic-colors}

`viscolor.txt` has the 24 colors of the visualizer, one on each line: red, green and blue, from 0 to 255.

| Lines | Color of |
| --- | --- |
| 1 | the background |
| 2 | its dots |
| 3 to 18 | the spectrum, from top to bottom |
| 19 to 23 | the oscilloscope |
| 24 | the peaks |

`pledit.txt` has the colors and the font of the playlist: a line, the one that plays, the background, and what is selected.

```ini
[Text]
Normal=#E0A038
Current=#FFF6E2
NormalBG=#0E0C10
SelectedBG=#543E68
Font=Arial
```

### Odd shapes {#regions}

With `region.txt`, a window is no longer a rectangle: only what is inside the polygons is seen. `NumPoints` says how many points each polygon has, and `PointList` where they are. Here, the corners of the main window are cut:

```ini
[Normal]
NumPoints=8
PointList=6,0, 269,0, 275,6, 275,110, 269,116, 6,116, 0,110, 0,6
```

`[Normal]` is the main window, `[WindowShade]` the same in windowshade mode, `[Equalizer]` and `[EqualizerWS]` the equalizer. The playlist is always a rectangle.

### Cursors {#cursors}

`.cur` files change the cursor of the mouse, also with an animation. Their names say where they go: `normal.cur` on the main window, `titlebar.cur` on its title bar, `posbar.cur` on the position, `volbal.cur` on the volume, `eqnormal.cur` on the equalizer, `pnormal.cur` on the playlist.

## Share it {#share}

- **A modern theme**: **Export...**, on the page **Modern themes** of the preferences, makes a single `.poncho` file. Anyone can open it with Power Llama, or drop it on the window.
- **A classic skin**: make a zip of its files, and change the end of its name from `.zip` to `.wsz`.

From your own website, a link can install it. The player asks before it downloads anything:

```html
<a href="power-llama://install?url=https://example.com/ocean.poncho">Install</a>
```

Only share what you have the right to give, pictures and fonts above all. A file named `LICENSE` or `README.md` beside `theme.toml` stays in the `.poncho` file.

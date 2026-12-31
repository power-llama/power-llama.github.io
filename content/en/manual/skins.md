---
title: Skins
weight: 70
description: Install skins, browse them, and make one.
---
Power Llama loads classic Winamp skins (`.wsz`). Modern ones (`.wal`) are not supported.

## Install one {#install}

- Click **Install** on [our page of skins](/skins);
- or drop a `.wsz` file on the main window;
- or choose **Skins**, then **Load skin...** in the menu;
- or open the file with Power Llama, from your file manager. This does not work on macOS yet.

The player copies it in its folder of skins, and lists it in the menu. [The Winamp Skin Museum](https://skins.webamp.org) has thousands of them.

## Choose one {#browse}

`Alt+S` opens the skin browser. The player wears each skin as you go through the list.

![The skin browser](skin-browser)

**Random skin for each file played** is for those who cannot decide.

## Too small? {#size}

Skins were drawn for smaller screens. `Ctrl+D` doubles their size.

## Make one {#make}

A skin is a zip file with bitmaps, whose name ends with `.wsz`. To start from those of the default skin, get the [source code](https://github.com/power-llama/power-llama), then:

```bash
cargo run --example export_skin -- my-skin
```

What a skin lacks comes from the default one.

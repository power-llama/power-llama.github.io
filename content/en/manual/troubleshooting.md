---
title: When something goes wrong
weight: 130
description: Common problems, and how to report one.
---
## The program does not open {#start}

- **Linux**: allow the file to run, with `chmod +x power-llama-*.AppImage`.
- **Windows** and **macOS**: the first time, the system asks you to accept the program. [The download page](/download) has the steps.
- **Windows**: Power Llama needs a graphics driver with OpenGL.

## There is no sound {#sound}

Look at the volume, then at **Output device** in the menu. If the sound goes to the wrong place, choose another output there.

## A file does not play {#file}

The title says why. If the format needs a plugin, and you chose **Not now**, install it from the page **Plugins** of the preferences.

For MIDI, see the [sound bank](/manual/plugins#midi).

## I cannot find a window {#windows}

`Alt+W`, `Alt+G` and `Alt+E` bring back the main window, the equalizer and the playlist. A window that was on a screen that you unplugged comes back by itself, except on Wayland.

If the whole player is hidden, click its icon in the notification area, or start Power Llama again: the one that is open comes to the front.

## A skin looks wrong {#skin}

Tell us which one: we want them all to be right.

## Something else {#report}

[Report it on GitHub](https://github.com/power-llama/power-llama/issues), with your system, and the version that the window about Power Llama shows:

![About Power Llama](about)

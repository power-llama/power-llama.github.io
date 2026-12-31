---
title: Visualizations
weight: 80
description: The small one of the player, and eight effects in full screen.
---
## In the player {#small}

A click on the visualizer goes from the spectrum analyzer to the oscilloscope, then to nothing. A right click opens its options:

![The menu of the visualizer](visualizer-menu)

- **Bars** have the colors of the skin, those of fire, or a single one. They can be thin;
- **Peaks** stay above the bars for a moment. Both fall at the speed that you want;
- the **oscilloscope** is made of dots, lines, or a solid shape;
- the windowshade mode has its own choice, with a VU meter.

The page **Visualization** of the preferences has all of this too.

![The visualizer, in the preferences](preferences-visualizer)

## In a window, or in full screen {#window}

This needs the plugin [Visualizations](/plugins). `Ctrl+Shift+K`, or **Visualization** in the menu, then opens a window with eight effects. They follow the bass, the treble and the beats, and fade into one another.

![The effect Stars](effect-stars)

{{< keys >}}
| In this window | |
| --- | --- |
| `F`, `Alt+Enter`, double click | full screen |
| `Space`, `Backspace` | next effect, previous one |
| `Escape` | leaves full screen, or closes the window |
| right click | chooses an effect, and whether they change by themselves |
{{< /keys >}}

The other keys are those of the main window.

The effects need OpenGL 3.1 or later. They are our own: the player does not read MilkDrop presets.

---
title: On your desktop
weight: 100
description: Windows, taskbar, global keys, and command line.
---
## The windows {#windows}

The three windows snap to one another, and to the edges of the screen. Move the main one, and those that touch it follow. Move another one to detach it.

**Keep windows together**, in the menu, moves the three windows as one: none is taken away by mistake. The page **Display** of the preferences chooses how, in the list beside this box:

- **Stacked**: one under the other, in a single window. They forget where they were.
- **As they are**: each one stays where you put it, such as the playlist on the side. Drag any of them, and the others follow, even those that do not touch.

To have your own arrangement, choose **As they are**, place the windows, then check **Keep windows together**. Uncheck it to move them one by one again.

On Wayland, programs cannot place their windows: they are together from the start, and only stacked. On their own, they neither snap nor move together there.

`Alt+W`, `Alt+G` and `Alt+E` show or hide the main window, the equalizer and the playlist.

## Taskbar and notification area {#taskbar}

The page **Taskbar** of the preferences shows the player in the taskbar, in the notification area, or in both.

![The taskbar, in the preferences](preferences-taskbar)

A click on the icon of the notification area shows or hides the player. The middle button pauses, the wheel changes the volume (Linux), and the right button opens a menu.

GNOME needs an extension for these icons. On Wayland, the player cannot leave the taskbar.

## Media keys {#media-keys}

The media keys of your keyboard drive the player, and so do the controls of your desktop, which show what plays.

## Global shortcuts {#shortcuts}

Other keys can drive the player while you use another program. Turn them on, on the page **Global shortcuts** of the preferences:

![The global shortcuts, in the preferences](preferences-shortcuts)

Click a shortcut, then press the new keys. `Delete` removes them, and **Taken** says that another program has them.

On Wayland, the desktop chooses the keys. KDE, GNOME 48 and Hyprland can do it.

## Command line {#command-line}

```bash
power-llama [OPTION]... [FILE|ADDRESS]...
```

There is a single player: when it is already open, it receives the files and the options. Without any, it comes to the front.

{{< keys >}}
| Option | |
| --- | --- |
| `--add` | adds the files to the playlist, instead of replacing it |
| `--play`, `--pause`, `--play-pause`, `--stop` | what they say |
| `--next`, `--previous` | play another file |
| `--help`, `--version` | show the help, or the version |
{{< /keys >}}

`--play` and `--play-pause` open the player if needed.

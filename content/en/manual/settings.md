---
title: Languages, updates and files
weight: 110
description: The general preferences, and where things are kept.
---
`Ctrl+P` opens the preferences. On the left is a tree of pages, and the arrows go through them.

![The preferences](preferences)

## Languages {#languages}

Power Llama speaks English, French, German, Spanish, Japanese and simplified Chinese. It takes the language of your system. The program downloads it the first time, and when you choose another one. Later, it updates it at launch.

To translate it into yours, click **Add a language...**. This opens a folder with all the texts, in `en.ftl`. Copy this file as `it.ftl`, or the code of your language, translate it, and choose the language in the list. Texts that are missing stay in English.

Please share your work in [power-llama/i18n](https://github.com/power-llama/i18n), so that everyone gets it.

## Updates {#updates}

At launch, the splash screen looks for a new version, checks it, installs it, and starts it. **Update the program automatically** turns this off, and **Check for updates...** looks for one now.

With version 1.0.0-beta1 and later, **Also receive test versions (betas and release candidates)** installs the next version early, to try it. It is off by default. A player that is already a test version always gets the next ones, up to the final version. When there is one, it is on the [download page](/download).

On macOS, the player only updates itself once it is in the Applications folder. On Windows, it must be in a folder that you can write to.

## What it asks the Internet {#internet}

| What | From |
| --- | --- |
| Updates, languages and plugins | GitHub. The requests say nothing about you |
| Radios that you search | Radio Browser, only with the plugin, and while its window is open |
| Radios and files that you play | their own server |

There is no account, no advertising, and no statistics.

## Where your files are {#files}

| System | Folders |
| --- | --- |
| Linux | `~/.config/power-llama` for the settings, `~/.local/share/power-llama` for the rest |
| Windows | `%APPDATA%\power-llama` |
| macOS | `~/Library/Application Support/power-llama` |

They have the settings, the playlist, the bookmarks (`bookmarks.m3u8`, which other players can read), the skins, the plugins and the languages.

On Linux, the AppImage also writes three files in `~/.local/share`, to appear in the applications menu:

- `applications/power-llama.desktop`
- `icons/hicolor/scalable/apps/power-llama.svg`
- `mime/packages/power-llama.xml`

To uninstall Power Llama, delete the program, and these files and folders.

---
title: Plugins
weight: 90
description: Add formats, radios, effects and visualizations.
---
What few people need comes on demand, as plugins. [Our page](/plugins) lists them all.

## Install one {#install}

- Click **Install** on [our page](/plugins);
- or use the page **Plugins** of the preferences (`Ctrl+P`);
- or drop a `.llama` file on the main window.

![The plugins, in the preferences](preferences-plugins)

The preferences say what each plugin plays or has, and which servers it connects to, before you install it. They also turn it off, or remove it. All of this works at once, without a restart.

With the keyboard, `→` goes to the list and `←` back to the pages. `Enter` installs, `Space` turns off or on, and `Delete` removes.

## When a file needs one {#formats}

Open a module or a MIDI file, and the player offers the plugin:

![A window offers the plugin that a file needs](plugin-needed)

**Download and play** does both. After **Not now**, the player does not ask again until the next launch.

The file info (`Alt+3`) of a module has the names of its sounds, where many authors wrote messages.

![File info of a module](module-info)

## MIDI {#midi}

A MIDI file only has notes. The instruments come from a sound bank, a `.sf2` file. The player uses the one of your system, or another one that you choose on the page **MIDI sound bank** of the preferences:

![The sound bank, in the preferences](preferences-midi)

On Linux, distributions have packages of sound banks. Without any, the player says that MIDI needs one.

## Sound effects {#sound-effects}

This plugin has a reverb, for the echoes of a room, and a compressor, to hear what is quiet without being deafened by the rest. The page **Effects** of the preferences applies them:

![The effects, in the preferences](preferences-effects)

The sound goes through them from the top of the list to the bottom, then through the equalizer. You hear changes at once. An effect that fails, or that is too slow for your computer, is turned off.

## Updates and safety {#updates}

The splash screen updates your plugins. **Update the plugins automatically**, at the bottom of the page, turns this off.

After an update of the player, a plugin may no longer work with it. It is then turned off until it has an update too, and the player says so.

The code of a plugin only reaches the file or the sound that it is given: neither your other files, nor the network. When a plugin finds things on the Internet, the player asks for it, and only the servers shown in the preferences.

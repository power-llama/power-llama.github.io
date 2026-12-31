---
title: Playback
weight: 30
description: Gapless, crossfade, ReplayGain, and ways to stop.
---
## Without a gap {#gapless}

Files follow each other without a silence, even when their encoder added one. There is nothing to set.

## Crossfade {#crossfade}

The page **Playback** of the preferences (`Ctrl+P`) fades each file into the next one, for up to 12 seconds.

![The crossfade, in the preferences](preferences-playback)

**No crossfade within an album** keeps the tracks of an album as they were made.

## ReplayGain {#replay-gain}

Some files are louder than others. When their tags have ReplayGain values, the page **ReplayGain** of the preferences evens them out:

![ReplayGain, in the preferences](preferences-replay-gain)

- **Same level for all files** suits a mix of everything;
- **Same level for all albums** keeps the differences between the tracks of an album.

**Preamp** makes everything louder or quieter, and **Prevent clipping** avoids distortion. The player reads these values, and does not compute them.

## Stop, but not like that {#stop}

| Key | |
| --- | --- |
| `V` | stops |
| `Shift+V` | fades out, then stops |
| `Ctrl+V` | stops at the end of the current track |

They are also in the menu, under **Playback**.

## Go to a time {#jump}

`Ctrl+J` asks for a time in the track, like `1:30`, or `90` for the same thing in seconds.

## Sound output {#output}

**Output device**, in the menu and in the preferences, chooses where the sound goes. If you unplug it, the music goes on in the output of the system, and comes back when you plug it again.

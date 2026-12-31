---
title: Lecture
weight: 30
description: Lecture sans blanc, fondu enchaîné, ReplayGain, et façons d'arrêter.
---
## Sans blanc {#gapless}

Les fichiers se suivent sans silence, même quand leur encodeur en a ajouté un. Il n'y a rien à régler.

## Fondu enchaîné {#crossfade}

La page **Lecture** des préférences (`Ctrl+P`) fond chaque fichier dans le suivant, pendant 12 secondes au plus.

![Le fondu enchaîné, dans les préférences](preferences-playback)

**Pas de fondu au sein d'un album** garde les morceaux d'un album tels qu'ils ont été faits.

## ReplayGain {#replay-gain}

Certains fichiers sont plus forts que d'autres. Quand leurs tags ont des valeurs ReplayGain, la page **ReplayGain** des préférences les met au même niveau :

![ReplayGain, dans les préférences](preferences-replay-gain)

- **Même niveau pour tous les fichiers** convient à un mélange de tout ;
- **Même niveau pour tous les albums** garde les différences entre les morceaux d'un album.

**Préampli** rend tout plus fort ou moins fort, et **Empêcher la saturation** évite la distorsion. Le lecteur lit ces valeurs, mais ne les calcule pas.

## Arrêter, mais pas n'importe comment {#stop}

| Touche | |
| --- | --- |
| `V` | arrête |
| `Shift+V` | baisse le son peu à peu, puis arrête |
| `Ctrl+V` | arrête à la fin du morceau en cours |

Ces actions sont aussi dans le menu, sous **Lecture**.

## Aller à un temps {#jump}

`Ctrl+J` demande un temps dans le morceau, comme `1:30`, ou `90` pour dire la même chose en secondes.

## Sortie audio {#output}

**Sortie audio**, dans le menu et dans les préférences, choisit où va le son. Si vous débranchez cette sortie, la musique continue sur celle du système, et revient quand vous la rebranchez.

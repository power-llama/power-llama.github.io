---
title: Sur votre bureau
weight: 100
description: Fenêtres, barre des tâches, touches globales et ligne de commande.
---
## Les fenêtres {#windows}

Les trois fenêtres s'aimantent entre elles, et aux bords de l'écran. Déplacez la principale, et celles qui la touchent suivent. Déplacez-en une autre pour la détacher.

**Fenêtres solidaires**, dans le menu, déplace les trois fenêtres d'un bloc : aucune ne se détache par mégarde. La page **Affichage** des préférences choisit comment, dans la liste à côté de cette case :

- **Empilé** : l'une sous l'autre, dans une seule fenêtre. Elles oublient où elles étaient.
- **En l'état** : chacune reste où vous l'avez mise, par exemple la liste de lecture sur le côté. Déplacez n'importe laquelle, et les autres suivent, même celles qui ne se touchent pas.

Pour avoir votre propre disposition, choisissez **En l'état**, placez les fenêtres, puis cochez **Fenêtres solidaires**. Décochez cette case pour les déplacer de nouveau une par une.

Sous Wayland, les programmes ne peuvent pas placer leurs fenêtres : elles sont solidaires dès le départ, et seulement empilées. Séparées, elles ne s'y aimantent pas et ne se déplacent pas ensemble.

`Alt+W`, `Alt+G` et `Alt+E` affichent ou masquent la fenêtre principale, l'égaliseur et la liste de lecture.

## Barre des tâches et zone de notification {#taskbar}

La page **Barre des tâches** des préférences affiche le lecteur dans la barre des tâches, dans la zone de notification, ou dans les deux.

![La barre des tâches, dans les préférences](preferences-taskbar)

Un clic sur l'icône de la zone de notification affiche ou masque le lecteur. Le bouton du milieu met en pause, la molette change le volume (Linux), et le bouton droit ouvre un menu.

GNOME a besoin d'une extension pour ces icônes. Sous Wayland, le lecteur ne peut pas quitter la barre des tâches.

## Touches multimédias {#media-keys}

Les touches multimédias de votre clavier commandent le lecteur, tout comme les contrôles de votre bureau, qui affichent ce qui est lu.

## Raccourcis globaux {#shortcuts}

D'autres touches peuvent commander le lecteur pendant que vous utilisez un autre programme. Activez-les à la page **Raccourcis globaux** des préférences :

![Les raccourcis globaux, dans les préférences](preferences-shortcuts)

Cliquez sur un raccourci, puis pressez les nouvelles touches. `Delete` les retire, et **Déjà pris** signale qu'un autre programme les a.

Sous Wayland, c'est le bureau qui choisit les touches. KDE, GNOME 48 et Hyprland savent le faire.

## Ligne de commande {#command-line}

```bash
power-llama [OPTION]... [FILE|ADDRESS]...
```

Il n'y a qu'un seul lecteur : quand il est déjà ouvert, il reçoit les fichiers et les options. Sans rien de tout cela, il passe au premier plan.

{{< keys >}}
| Option | |
| --- | --- |
| `--add` | ajoute les fichiers à la liste de lecture, au lieu de la remplacer |
| `--play`, `--pause`, `--play-pause`, `--stop` | font ce que dit leur nom |
| `--next`, `--previous` | lisent un autre fichier |
| `--help`, `--version` | affichent l'aide, ou la version |
{{< /keys >}}

`--play` et `--play-pause` ouvrent le lecteur s'il le faut.

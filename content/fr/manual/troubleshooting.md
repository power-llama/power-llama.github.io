---
title: Quand quelque chose ne va pas
weight: 130
description: Les problèmes courants, et comment en signaler un.
---
## Le programme ne s'ouvre pas {#start}

- **Linux** : autorisez l'exécution du fichier, avec `chmod +x power-llama-*.AppImage`.
- **Windows** et **macOS** : la première fois, le système vous demande d'accepter le programme. [La page de téléchargement](/download) donne les étapes.
- **Windows** : Power Llama a besoin d'un pilote graphique avec OpenGL.

## Il n'y a pas de son {#sound}

Regardez le volume, puis **Sortie audio** dans le menu. Si le son va au mauvais endroit, choisissez-y une autre sortie.

## Un fichier n'est pas lu {#file}

Le titre dit pourquoi. Si le format a besoin d'un plugin, et que vous avez choisi **Pas maintenant**, installez-le depuis la page **Plugins** des préférences.

Pour le MIDI, voyez la [banque de sons](/manual/plugins#midi).

## Une fenêtre est introuvable {#windows}

`Alt+W`, `Alt+G` et `Alt+E` font revenir la fenêtre principale, l'égaliseur et la liste de lecture. Une fenêtre qui était sur un écran que vous avez débranché revient toute seule, sauf sous Wayland.

Si tout le lecteur est masqué, cliquez sur son icône dans la zone de notification, ou lancez Power Llama une nouvelle fois : celui qui est ouvert passe au premier plan.

## Un thème s'affiche mal {#skin}

Dites-nous lequel : nous voulons qu'ils soient tous justes.

## Autre chose {#report}

[Signalez-le sur GitHub](https://github.com/power-llama/power-llama/issues), avec votre système, et la version qu'affiche la fenêtre À propos de Power Llama :

![À propos de Power Llama](about)

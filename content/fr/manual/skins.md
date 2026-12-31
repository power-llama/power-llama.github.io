---
title: Thèmes
weight: 70
description: Installer des thèmes, les parcourir, et en créer un.
---
Power Llama charge les thèmes Winamp classiques (`.wsz`). Les modernes (`.wal`) ne sont pas pris en charge.

## En installer un {#install}

- Cliquez sur **Installer** sur [notre page des thèmes](/skins) ;
- ou déposez un fichier `.wsz` sur la fenêtre principale ;
- ou choisissez **Thèmes**, puis **Charger un thème...** dans le menu ;
- ou ouvrez le fichier avec Power Llama, depuis votre gestionnaire de fichiers. Cela ne marche pas encore sous macOS.

Le lecteur le copie dans son dossier des thèmes, et l'ajoute au menu. [The Winamp Skin Museum](https://skins.webamp.org) en a des milliers.

## En choisir un {#browse}

`Alt+S` ouvre le navigateur de thèmes. Le lecteur porte chaque thème à mesure que vous parcourez la liste.

![Le navigateur de thèmes](skin-browser)

**Un thème au hasard pour chaque fichier lu** est fait pour les indécis.

## Trop petit ? {#size}

Les thèmes ont été dessinés pour des écrans plus petits. `Ctrl+D` double leur taille.

## En créer un {#make}

Un thème est un fichier zip avec des images bitmap, dont le nom finit par `.wsz`. Pour partir de celles du thème par défaut, prenez le [code source](https://github.com/power-llama/power-llama), puis :

```bash
cargo run --example export_skin -- my-skin
```

Ce qui manque à un thème vient de celui par défaut.

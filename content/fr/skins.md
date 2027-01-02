---
title: Thèmes
layout: skins
menu_weight: 40
description: Les thèmes officiels de Power Llama, classiques et modernes, à installer en un clic.
skins:
  - id: default
    name: Power Llama
    shot: player
    text: Celui que vous voyez en premier. Du métal violet, un afficheur ambré, et un lama dans le coin. Il remplace aussi ce qui manque aux autres thèmes.
  - id: llamelody
    name: Llamelody
    shot: llamelody
    file: llamelody/llamelody.wsz
    text: Les fenêtres portent le poncho rouge de notre mascotte, et les curseurs ses pompons. Elle rit dans son coin, et nous n'avons jamais su de quoi.
  - id: llamelody-98
    name: Llamelody 98
    shot: llamelody-98
    file: llamelody-98/llamelody-98.wsz
    text: Le même lama, à la mode des thèmes des années 90. Son portrait derrière tout le reste, peu de couleurs, du chrome, et un afficheur vert vif.
after: |
  ## Tous les thèmes classiques

  Power Llama charge aussi les thèmes Winamp classiques (`.wsz`), qui se comptent par milliers. Déposez-en un sur la fenêtre, ou ouvrez-le depuis le menu : le [manuel](/manual/skins) explique comment. Les thèmes modernes (`.wal`) ne sont pas pris en charge.
modern: |
  Une seule fenêtre, que l'on peut redimensionner, avec les pochettes et ses propres thèmes, des fichiers `.poncho`. Les thèmes classiques n'habillent que la vue classique.
themes:
  - id: dark
    name: Sombre
    shot: modern
    text: Celui que vous voyez en premier. Les couleurs du thème classique par défaut, sans ses pixels.
  - id: light
    name: Clair
    shot: modern-light
    file: modern/light/light.poncho
    text: Pour ceux qui préfèrent des textes sombres sur un fond clair.
  - id: modern-llamelody
    name: Llamelody
    shot: modern-llamelody
    file: modern/llamelody/llamelody.poncho
    text: Encore son poncho. Sa bande est le curseur de la position, son fermoir le bouton principal, et ses franges le bord de la fenêtre.
make: |
  ## Créez le vôtre {#make}

  Une image suffit pour un thème moderne, et un fichier texte change tout le reste. Les thèmes classiques se dessinent pixel par pixel. Le manuel explique [les trois façons](/manual/themes), avec des exemples.
---
*Installer* ouvre Power Llama, qui met le thème aussitôt.

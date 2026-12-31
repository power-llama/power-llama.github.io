---
title: La liste de lecture
weight: 40
description: Ajouter, trier, trouver, mettre en attente et modifier des fichiers.
---
![La liste de lecture, avec deux fichiers en file d'attente](playlist)

Un double clic lit une ligne. Cliquez sur une ligne pour la sélectionner, avec `Ctrl` pour en prendre plusieurs, ou `Shift` pour toutes celles qui sont entre les deux. Tirez le coin en bas à droite pour changer la taille de la fenêtre.

Certaines touches ont un autre sens quand la liste de lecture est la fenêtre active : `Ctrl+A` sélectionne tout, par exemple. Cette page parle de celles-là.

## Les boutons {#buttons}

Chaque bouton du bas en ouvre d'autres, dans une petite colonne.

![Les boutons sous MISC](playlist-buttons)

| Bouton | |
| --- | --- |
| ADD | une adresse (**URL**), un dossier (**DIR**) ou des fichiers (**FILE**) |
| REM | retire la sélection (**SEL**), tout sauf la sélection (**CROP**), ou tout (**ALL**). **MISC** retire les doublons, et les fichiers qui n'existent plus |
| SEL | sélectionne tout (**ALL**), rien (**ZERO**), ou l'inverse (**INV**) |
| MISC | trie la liste (**SORT**), affiche les [informations sur le fichier](#file-info) (**INFO**), ou ouvre les options (**OPTS**) |
| LIST | commence une nouvelle liste (**NEW**), l'enregistre (**SAVE**), ou en charge une (**LOAD**) |

Les options, sous **MISC** puis **OPTS**, donnent la taille du texte, et enregistrent la liste en page web.

## La mettre en ordre {#order}

Faites glisser les lignes sélectionnées, ou déplacez-les avec `Alt+↑` et `Alt+↓`. **MISC**, puis **SORT**, trie par titre ou par chemin, inverse la liste, ou la mélange pour de bon.

`Ctrl+Z` annule les dernières modifications : des fichiers retirés, ajoutés ou triés, et même une liste entière qu'une autre a remplacée.

## Trouver un fichier {#find}

`J` ouvre une fenêtre qui cherche pendant que vous tapez. Quelques mots suffisent, dans n'importe quel ordre, sans accents.

![Aller à un fichier](jump-to-file)

`Enter` lit le fichier, et `Ctrl+Enter` le met en file d'attente.

## La file d'attente {#queue}

Ce qui est en file d'attente passe ensuite, avant le reste. `Q` y ajoute les lignes sélectionnées, ou les en retire. Le numéro après un titre est sa place.

## Informations et tags {#file-info}

`Alt+3` affiche ce que l'on sait d'un fichier : celui qui est sélectionné dans la liste de lecture, ou sinon celui qui est lu.

![Informations sur le fichier](file-info)

Changez l'artiste, le titre, l'album, la date, le genre, la piste ou le commentaire, puis cliquez sur **Enregistrer**. Cela écrit les tags dans le fichier. Ceux des modules et des fichiers MIDI ne peuvent pas être modifiés.

## Un fichier qui a bougé {#path}

`Ctrl+E` change le chemin d'une entrée, pour un fichier qui est maintenant ailleurs.

## Signets {#bookmarks}

Les signets gardent des fichiers et des radios à part de la liste. `Alt+I` ajoute ce qui est lu, ou les lignes sélectionnées. Ils sont dans le menu, sous **Signets**.

![Signets](bookmarks)

`Ctrl+Alt+I` ouvre cette fenêtre, pour les nommer, les retirer, ou les ranger avec `Alt+↑` et `Alt+↓`.

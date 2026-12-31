---
title: Langues, mises à jour et fichiers
weight: 110
description: Les préférences générales, et où les choses sont rangées.
---
`Ctrl+P` ouvre les préférences. À gauche se trouve un arbre de pages, que les flèches parcourent.

![Les préférences](preferences)

## Langues {#languages}

Power Llama parle anglais, français, allemand, espagnol, japonais et chinois simplifié. Il prend la langue de votre système. Le programme la télécharge la première fois, et quand vous en choisissez une autre. Ensuite, il la met à jour au lancement.

Pour le traduire dans la vôtre, cliquez sur **Ajouter une langue...**. Cela ouvre un dossier avec tous les textes, dans `en.ftl`. Copiez ce fichier sous le nom `it.ftl`, ou le code de votre langue, traduisez-le, et choisissez la langue dans la liste. Les textes qui manquent restent en anglais.

Partagez votre travail dans [power-llama/i18n](https://github.com/power-llama/i18n), s'il vous plaît, pour que tout le monde en profite.

## Mises à jour {#updates}

Au lancement, l'écran de démarrage cherche une nouvelle version, la vérifie, l'installe et la lance. **Mettre à jour le programme automatiquement** permet d'y renoncer, et **Rechercher des mises à jour...** en cherche une tout de suite.

À partir de la version 1.0.0-beta1, **Recevoir aussi les versions de test (bêtas et versions candidates)** installe la prochaine version en avance, pour l'essayer. C'est désactivé par défaut. Un lecteur qui est déjà une version de test reçoit toujours les suivantes, jusqu'à la version finale. Quand il y en a une, elle est sur la [page de téléchargement](/download).

Sous macOS, le lecteur ne se met à jour qu'une fois dans le dossier Applications. Sous Windows, il doit être dans un dossier où vous pouvez écrire.

## Ce qu'il demande à Internet {#internet}

| Quoi | À qui |
| --- | --- |
| Mises à jour, langues et plugins | GitHub. Les requêtes ne disent rien de vous |
| Radios que vous cherchez | Radio Browser, seulement avec le plugin, et tant que sa fenêtre est ouverte |
| Radios et fichiers que vous écoutez | leur propre serveur |

Il n'y a ni compte, ni publicité, ni statistiques.

## Où sont vos fichiers {#files}

| Système | Dossiers |
| --- | --- |
| Linux | `~/.config/power-llama` pour les réglages, `~/.local/share/power-llama` pour le reste |
| Windows | `%APPDATA%\power-llama` |
| macOS | `~/Library/Application Support/power-llama` |

Ils contiennent les réglages, la liste de lecture, les signets (`bookmarks.m3u8`, que d'autres lecteurs savent lire), les thèmes, les plugins et les langues.

Sous Linux, l'AppImage écrit aussi trois fichiers dans `~/.local/share`, pour apparaître dans le menu des applications :

- `applications/power-llama.desktop`
- `icons/hicolor/scalable/apps/power-llama.svg`
- `mime/packages/power-llama.xml`

Pour désinstaller Power Llama, supprimez le programme, ainsi que ces fichiers et ces dossiers.

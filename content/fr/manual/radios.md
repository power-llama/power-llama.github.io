---
title: Radios et adresses
weight: 60
description: Trouver des radios sur Internet, ou lire une adresse.
---
## Trouver une radio {#find}

Il faut pour cela le plugin [Radios](/plugins). Ensuite, `Ctrl+R`, ou **Radios...** dans le menu, ouvre cette fenêtre :

![La fenêtre des radios](radios)

Tapez un nom, ou choisissez un genre ou un pays. Sans rien, elle affiche les radios les plus écoutées. `Enter` en lit une, et `Ctrl+Enter` l'ajoute à la liste de lecture.

Les radios viennent de [Radio Browser](https://www.radio-browser.info/), un annuaire libre que chacun peut compléter. Toutes n'ont pas de genre, et celles que Power Llama ne sait pas lire sont laissées de côté.

L'annuaire reçoit ce que vous cherchez, et quelle radio vous lancez depuis cette fenêtre. Il ne reçoit rien tant que la fenêtre est fermée.

## Lire une adresse {#address}

Aucun plugin n'est nécessaire pour cela. `Ctrl+L` demande l'adresse d'une radio, d'un fichier ou d'une liste de lecture, et la lit. Quand la liste de lecture est active, l'adresse y est plutôt ajoutée.

![Lire une adresse](address)

Le titre affiche ce que passe la radio, si elle le dit. Quand la connexion se coupe, le lecteur réessaie, et reprend tout seul.

`Alt+I` garde la radio dans vos [signets](/manual/playlist#bookmarks).

## Ce qui ne marche pas {#limits}

- Les radios en HLS (`.m3u8`) ne sont pas lues.
- Celles en HE-AAC, souvent appelé AAC+, sont lues sans leurs sons les plus aigus.

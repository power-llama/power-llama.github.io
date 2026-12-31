---
title: Plugins
weight: 90
description: Ajouter des formats, des radios, des effets et des visualisations.
---
Ce qui ne sert qu'à peu de gens vient à la demande, sous forme de plugins. [Notre page](/plugins) les présente tous.

## En installer un {#install}

- Cliquez sur **Installer** sur [notre page](/plugins) ;
- ou passez par la page **Plugins** des préférences (`Ctrl+P`) ;
- ou déposez un fichier `.llama` sur la fenêtre principale.

![Les plugins, dans les préférences](preferences-plugins)

Les préférences disent ce que chaque plugin lit ou contient, et à quels serveurs il se connecte, avant que vous l'installiez. Elles permettent aussi de le désactiver, ou de le supprimer. Tout cela agit aussitôt, sans redémarrer.

Au clavier, `→` va à la liste et `←` revient aux pages. `Enter` installe, `Space` désactive ou active, et `Delete` supprime.

## Quand un fichier en a besoin {#formats}

Ouvrez un module ou un fichier MIDI, et le lecteur propose le plugin :

![Une fenêtre propose le plugin dont un fichier a besoin](plugin-needed)

**Télécharger et lire** fait les deux. Après **Pas maintenant**, le lecteur ne repose pas la question avant le prochain lancement.

Les informations sur le fichier (`Alt+3`) d'un module donnent les noms de ses sons, où beaucoup d'auteurs ont écrit des messages.

![Informations sur un module](module-info)

## MIDI {#midi}

Un fichier MIDI n'a que des notes. Les instruments viennent d'une banque de sons, un fichier `.sf2`. Le lecteur prend celle de votre système, ou une autre que vous choisissez à la page **Banque de sons MIDI** des préférences :

![La banque de sons, dans les préférences](preferences-midi)

Sous Linux, les distributions ont des paquets de banques de sons. Sans aucune, le lecteur dit que le MIDI en demande une.

## Effets sonores {#sound-effects}

Ce plugin a une réverbération, pour l'écho d'une salle, et un compresseur, pour entendre ce qui est faible sans être assourdi par le reste. La page **Effets** des préférences les applique :

![Les effets, dans les préférences](preferences-effects)

Le son les traverse du haut de la liste vers le bas, puis passe par l'égaliseur. Vous entendez les changements aussitôt. Un effet qui échoue, ou qui est trop lent pour votre ordinateur, est désactivé.

## Mises à jour et sécurité {#updates}

L'écran de démarrage met vos plugins à jour. **Mettre à jour les plugins automatiquement**, en bas de la page, permet d'y renoncer.

Après une mise à jour du lecteur, il arrive qu'un plugin ne marche plus avec lui. Il est alors désactivé jusqu'à sa propre mise à jour, et le lecteur le dit.

Le code d'un plugin n'accède qu'au fichier ou au son qu'on lui donne : ni à vos autres fichiers, ni au réseau. Quand un plugin trouve des choses sur Internet, c'est le lecteur qui les demande pour lui, et seulement aux serveurs affichés dans les préférences.

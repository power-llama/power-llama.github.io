---
title: Télécharger
layout: download
menu_weight: 50
description: Power Llama pour Linux, Windows et macOS.
systems:
  - id: linux
    name: Linux
    needs: La plupart des distributions. L'AppImage est le programme entier.
    files:
      - { file: linux-x86_64.AppImage, label: Télécharger pour Linux, kind: AppImage }
      - { file: linux-aarch64.AppImage, label: Pour les processeurs ARM (aarch64) }
  - id: windows
    name: Windows
    needs: 64 bits, avec un pilote graphique qui a OpenGL. Le fichier est le programme entier.
    files:
      - { file: windows-x86_64.exe, label: Télécharger pour Windows, kind: .exe }
  - id: macos
    name: macOS
    needs: Les Mac à processeur Apple (M1 et suivants), sauf si vous choisissez l'autre fichier.
    files:
      - { file: macos-aarch64.zip, label: Télécharger pour macOS, kind: .zip }
      - { file: macos-x86_64.zip, label: Pour les Mac à processeur Intel }
---
Les programmes ne sont pas signés : un certificat n'est pas gratuit, et Power Llama l'est. Votre système vous demandera peut-être si vous lui faites confiance. N'acceptez qu'un fichier qui vient d'ici, ou des [versions publiées sur GitHub](https://github.com/power-llama/power-llama/releases).

Ensuite, Power Llama se met à jour tout seul.

## Linux {#linux-first}

Autorisez l'exécution du fichier, puis ouvrez-le. Les gestionnaires de fichiers savent aussi le faire, dans les propriétés du fichier.

```bash
chmod +x power-llama-*.AppImage
```

Le lecteur s'ajoute lui-même au menu des applications.

## Windows {#windows-first}

Mettez le fichier dans un dossier à vous, où le lecteur pourra se mettre à jour. Puis :

1. Si le navigateur retient le téléchargement, choisissez de conserver le fichier.
2. Ouvrez-le. Windows affiche « Windows a protégé votre ordinateur ».
3. Cliquez sur **Informations complémentaires**, puis sur **Exécuter quand même**.

Quand le Contrôle intelligent des applications est activé, Windows 11 bloque les programmes non signés, et n'a pas de bouton pour en accepter un seul.

## macOS {#macos-first}

Ouvrez l'archive, et déplacez `Power Llama` dans le dossier Applications. Puis :

1. Ouvrez `Power Llama`. macOS refuse, car il ne connaît pas son développeur : fermez ce message, sans mettre l'application à la corbeille.
2. Ouvrez **Réglages Système**, puis **Confidentialité et sécurité**, et descendez jusqu'à **Sécurité**.
3. Cliquez sur **Ouvrir quand même**, à côté du nom de l'application. Ce bouton reste environ une heure après la première étape.
4. Confirmez, avec votre mot de passe si macOS le demande.

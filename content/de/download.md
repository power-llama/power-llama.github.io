---
title: Herunterladen
layout: download
menu_weight: 50
description: Power Llama für Linux, Windows und macOS.
systems:
  - id: linux
    name: Linux
    needs: Die meisten Distributionen. Das AppImage ist das ganze Programm.
    files:
      - { file: linux-x86_64.AppImage, label: Für Linux herunterladen, kind: AppImage }
      - { file: linux-aarch64.AppImage, label: Für ARM-Prozessoren (aarch64) }
  - id: windows
    name: Windows
    needs: 64 Bit, mit einem Grafiktreiber, der OpenGL beherrscht. Die Datei ist das ganze Programm.
    files:
      - { file: windows-x86_64.exe, label: Für Windows herunterladen, kind: .exe }
  - id: macos
    name: macOS
    needs: Macs mit Apple-Prozessor (M1 und neuer), sofern Sie nicht die andere Datei wählen.
    files:
      - { file: macos-aarch64.zip, label: Für macOS herunterladen, kind: .zip }
      - { file: macos-x86_64.zip, label: Für Macs mit Intel-Prozessor }
---
Die Programme sind nicht signiert: Ein Zertifikat kostet Geld, Power Llama nicht. Ihr System fragt Sie vielleicht, ob Sie dem Programm vertrauen. Akzeptieren Sie nur eine Datei, die von hier oder von den [Versionen auf GitHub](https://github.com/power-llama/power-llama/releases) stammt.

Danach aktualisiert sich Power Llama selbst.

## Linux {#linux-first}

Erlauben Sie der Datei, ausgeführt zu werden, und öffnen Sie sie. Das geht auch im Dateimanager, in den Eigenschaften der Datei.

```bash
chmod +x power-llama-*.AppImage
```

Der Player trägt sich selbst ins Anwendungsmenü ein.

## Windows {#windows-first}

Legen Sie die Datei in einen eigenen Ordner, in dem der Player sich aktualisieren kann. Dann:

1. Wenn der Browser den Download zurückhält, entscheiden Sie sich dafür, die Datei zu behalten.
2. Öffnen Sie sie. Windows zeigt „Der Computer wurde durch Windows geschützt“.
3. Klicken Sie auf **Weitere Informationen**, dann auf **Trotzdem ausführen**.

Wenn die intelligente App-Steuerung eingeschaltet ist, blockiert Windows 11 unsignierte Programme und bietet keine Schaltfläche, um ein einzelnes zuzulassen.

## macOS {#macos-first}

Öffnen Sie das Archiv, und bewegen Sie `Power Llama` in den Ordner „Programme“. Dann:

1. Öffnen Sie `Power Llama`. macOS weigert sich, weil es den Entwickler nicht kennt: Schließen Sie diese Meldung, ohne das Programm in den Papierkorb zu legen.
2. Öffnen Sie die **Systemeinstellungen**, dann **Datenschutz & Sicherheit**, und scrollen Sie nach unten zu **Sicherheit**.
3. Klicken Sie neben dem Namen des Programms auf **Dennoch öffnen**. Diese Taste bleibt nach dem ersten Schritt etwa eine Stunde lang sichtbar.
4. Bestätigen Sie, mit Ihrem Passwort, falls macOS danach fragt.

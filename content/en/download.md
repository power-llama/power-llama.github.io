---
title: Download
layout: download
menu_weight: 50
description: Power Llama for Linux, Windows and macOS.
systems:
  - id: linux
    name: Linux
    needs: Most distributions. The AppImage is the whole program.
    files:
      - { file: linux-x86_64.AppImage, label: Download for Linux, kind: AppImage }
      - { file: linux-aarch64.AppImage, label: For ARM processors (aarch64) }
  - id: windows
    name: Windows
    needs: 64-bit, with a graphics driver that has OpenGL. The file is the whole program.
    files:
      - { file: windows-x86_64.exe, label: Download for Windows, kind: .exe }
  - id: macos
    name: macOS
    needs: Macs with an Apple processor (M1 and later), unless you choose the other file.
    files:
      - { file: macos-aarch64.zip, label: Download for macOS, kind: .zip }
      - { file: macos-x86_64.zip, label: For Macs with an Intel processor }
---
The programs are not signed: a certificate is not free, and Power Llama is. Your system may ask whether you trust it. Only accept a file that comes from here, or from the [releases on GitHub](https://github.com/power-llama/power-llama/releases).

After that, Power Llama updates itself.

## Linux {#linux-first}

Allow the file to run, then open it. File managers can do it too, in the properties of the file.

```bash
chmod +x power-llama-*.AppImage
```

The player adds itself to the applications menu.

## Windows {#windows-first}

Put the file in a folder of yours, where the player can update itself. Then:

1. If the browser holds the download back, choose to keep the file.
2. Open it. Windows shows "Windows protected your PC".
3. Click **More info**, then **Run anyway**.

When Smart App Control is on, Windows 11 blocks unsigned programs, and has no button to accept a single one.

## macOS {#macos-first}

Open the archive, and move `Power Llama` to the Applications folder. Then:

1. Open `Power Llama`. macOS refuses, as it does not know its developer: close this message, without moving the application to the trash.
2. Open **System Settings**, then **Privacy & Security**, and scroll down to **Security**.
3. Click **Open Anyway**, next to the name of the application. This button stays for about an hour after the first step.
4. Confirm, with your password if macOS asks for it.

---
title: Descargar
layout: download
menu_weight: 50
description: Power Llama para Linux, Windows y macOS.
systems:
  - id: linux
    name: Linux
    needs: La mayoría de las distribuciones. La AppImage es el programa entero.
    files:
      - { file: linux-x86_64.AppImage, label: Descargar para Linux, kind: AppImage }
      - { file: linux-aarch64.AppImage, label: Para procesadores ARM (aarch64) }
  - id: windows
    name: Windows
    needs: De 64 bits, con un controlador gráfico que tenga OpenGL. El archivo es el programa entero.
    files:
      - { file: windows-x86_64.exe, label: Descargar para Windows, kind: .exe }
  - id: macos
    name: macOS
    needs: Mac con procesador de Apple (M1 y posteriores), salvo que elija el otro archivo.
    files:
      - { file: macos-aarch64.zip, label: Descargar para macOS, kind: .zip }
      - { file: macos-x86_64.zip, label: Para Mac con procesador Intel }
---
Los programas no están firmados: un certificado no es gratis, y Power Llama sí. Es posible que su sistema le pregunte si confía en él. Acepte solo un archivo que venga de aquí o de las [versiones publicadas en GitHub](https://github.com/power-llama/power-llama/releases).

Después, Power Llama se actualiza solo.

## Linux {#linux-first}

Permita que el archivo se ejecute y ábralo. Los gestores de archivos también pueden hacerlo, en las propiedades del archivo.

```bash
chmod +x power-llama-*.AppImage
```

El reproductor se añade él mismo al menú de aplicaciones.

## Windows {#windows-first}

Ponga el archivo en una carpeta suya, donde el reproductor pueda actualizarse. Después:

1. Si el navegador retiene la descarga, elija conservar el archivo.
2. Ábralo. Windows muestra «Windows protegió su PC».
3. Haga clic en **Más información** y luego en **Ejecutar de todas formas**.

Cuando el Control inteligente de aplicaciones está activado, Windows 11 bloquea los programas sin firmar y no tiene ningún botón para aceptar uno solo.

## macOS {#macos-first}

Abra el archivo comprimido y mueva `Power Llama` a la carpeta Aplicaciones. Después:

1. Abra `Power Llama`. macOS se niega, porque no conoce a su desarrollador: cierre el mensaje sin mover la aplicación a la papelera.
2. Abra **Ajustes del Sistema**, luego **Privacidad y seguridad**, y baje hasta **Seguridad**.
3. Haga clic en **Abrir igualmente**, junto al nombre de la aplicación. Este botón permanece alrededor de una hora después del primer paso.
4. Confirme, con su contraseña si macOS se la pide.

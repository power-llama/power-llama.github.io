---
title: Cuando algo va mal
weight: 130
description: Problemas frecuentes, y cómo informar de uno.
---
## El programa no se abre {#start}

- **Linux**: permita que el archivo se ejecute, con `chmod +x power-llama-*.AppImage`.
- **Windows** y **macOS**: la primera vez, el sistema le pide que acepte el programa. [La página de descarga](/download) tiene los pasos.
- **Windows**: Power Llama necesita un controlador gráfico con OpenGL.

## No hay sonido {#sound}

Mire el volumen, y luego **Dispositivo de salida** en el menú. Si el sonido va al lugar equivocado, elija allí otra salida.

## Un archivo no se reproduce {#file}

El título dice por qué. Si el formato necesita un plugin y usted eligió **Ahora no**, instálelo desde la página **Plugins** de las preferencias.

Para MIDI, vea el [banco de sonidos](/manual/plugins#midi).

## No encuentro una ventana {#windows}

`Alt+W`, `Alt+G` y `Alt+E` recuperan la ventana principal, el ecualizador y la lista de reproducción. Una ventana que estaba en una pantalla que usted desconectó vuelve sola, salvo en Wayland.

Si todo el reproductor está oculto, haga clic en su icono del área de notificación, o inicie Power Llama otra vez: el que está abierto pasa al primer plano.

## Un tema se ve mal {#skin}

Díganos cuál: queremos que todos se vean bien.

## Otra cosa {#report}

[Informe de ello en GitHub](https://github.com/power-llama/power-llama/issues), con su sistema y la versión que muestra la ventana Acerca de Power Llama:

![Acerca de Power Llama](about)

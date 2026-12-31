---
title: Reproducción
weight: 30
description: Sin pausas, fundido encadenado, ReplayGain y formas de detener la música.
---
## Sin pausas {#gapless}

Los archivos se suceden sin silencios, incluso cuando su codificador añadió uno. No hay nada que ajustar.

## Fundido encadenado {#crossfade}

La página **Reproducción** de las preferencias (`Ctrl+P`) funde cada archivo con el siguiente, durante un máximo de 12 segundos.

![El fundido encadenado, en las preferencias](preferences-playback)

**Sin fundido dentro de un álbum** deja las pistas de un álbum como se hicieron.

## ReplayGain {#replay-gain}

Algunos archivos suenan más fuerte que otros. Cuando sus etiquetas tienen valores de ReplayGain, la página **ReplayGain** de las preferencias los iguala:

![ReplayGain, en las preferencias](preferences-replay-gain)

- **Mismo nivel para todos los archivos** va bien para una mezcla de todo;
- **Mismo nivel para todos los álbumes** conserva las diferencias entre las pistas de un álbum.

**Preamplificador** sube o baja el volumen de todo, y **Evitar la saturación** impide la distorsión. El reproductor lee estos valores, no los calcula.

## Detener, pero no así {#stop}

| Tecla | |
| --- | --- |
| `V` | detiene |
| `Shift+V` | baja el volumen poco a poco y detiene |
| `Ctrl+V` | detiene al final de la pista actual |

También están en el menú, en **Reproducción**.

## Ir a un momento {#jump}

`Ctrl+J` pide un momento de la pista, como `1:30`, o `90` para lo mismo en segundos.

## Salida de sonido {#output}

**Dispositivo de salida**, en el menú y en las preferencias, elige adónde va el sonido. Si lo desconecta, la música sigue en la salida del sistema, y vuelve cuando lo conecta de nuevo.

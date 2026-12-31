---
title: Radios y direcciones
weight: 60
description: Encontrar radios de Internet o reproducir una dirección.
---
## Encontrar una radio {#find}

Para esto hace falta el plugin [Radios](/plugins). Después, `Ctrl+R`, o **Radios...** en el menú, abre esta ventana:

![La ventana de las radios](radios)

Escriba un nombre, o elija un género o un país. Si no indica nada, muestra las radios más populares. `Enter` reproduce una, y `Ctrl+Enter` la añade a la lista de reproducción.

Las radios vienen de [Radio Browser](https://www.radio-browser.info/), un directorio libre que cualquiera puede completar. No todas tienen un género, y las que Power Llama no puede reproducir no aparecen.

El directorio recibe lo que usted busca y qué radio reproduce desde esta ventana. No recibe nada mientras la ventana está cerrada.

## Reproducir una dirección {#address}

Para esto no hace falta ningún plugin. `Ctrl+L` pide la dirección de una radio, de un archivo o de una lista de reproducción, y la reproduce. Cuando la lista de reproducción está activa, la añade en lugar de reproducirla.

![Reproducir dirección](address)

El título muestra lo que emite la radio, si ella lo dice. Cuando se corta la conexión, el reproductor vuelve a intentarlo y continúa solo.

`Alt+I` guarda la radio en sus [marcadores](/manual/playlist#bookmarks).

## Lo que no se reproduce {#limits}

- Las radios en HLS (`.m3u8`) no se reproducen.
- Las que usan HE-AAC, a menudo llamado AAC+, suenan sin sus sonidos más agudos.

---
title: La lista de reproducción
weight: 40
description: Añadir, ordenar, encontrar, poner en cola y editar archivos.
---
![La lista de reproducción, con dos archivos en cola](playlist)

Un doble clic reproduce una línea. Haga clic en una para seleccionarla, con `Ctrl` para varias o con `Shift` para todas las que hay entre medias. Arrastre la esquina inferior derecha para cambiar el tamaño de la ventana.

Algunas teclas tienen otro significado cuando la lista de reproducción es la ventana activa: `Ctrl+A` selecciona todo, por ejemplo. Esta página habla de esas.

## Los botones {#buttons}

Cada botón de la parte inferior abre una pequeña columna con otros.

![Los botones de MISC](playlist-buttons)

| Botón | |
| --- | --- |
| ADD | una dirección (**URL**), una carpeta (**DIR**) o archivos (**FILE**) |
| REM | quita la selección (**SEL**), todo menos la selección (**CROP**) o todo (**ALL**). **MISC** quita los duplicados y los archivos que ya no existen |
| SEL | selecciona todo (**ALL**), nada (**ZERO**) o lo contrario (**INV**) |
| MISC | ordena la lista (**SORT**), muestra la [información del archivo](#file-info) (**INFO**) o abre las opciones (**OPTS**) |
| LIST | empieza una lista nueva (**NEW**), la guarda (**SAVE**) o carga una (**LOAD**) |

Las opciones, en **MISC** y luego **OPTS**, permiten cambiar el tamaño de letra y guardar la lista como página web.

## Ponerla en orden {#order}

Arrastre las líneas seleccionadas o muévalas con `Alt+↑` y `Alt+↓`. **MISC** y luego **SORT** ordena por título o por ruta, invierte la lista o la mezcla de forma definitiva.

`Ctrl+Z` deshace los últimos cambios: archivos quitados, añadidos u ordenados, e incluso una lista entera que otra reemplazó.

## Encontrar un archivo {#find}

`J` abre una ventana que busca mientras escribe. Bastan unas pocas palabras, en cualquier orden y sin acentos.

![Ir a un archivo](jump-to-file)

`Enter` reproduce el archivo, y `Ctrl+Enter` lo pone en cola.

## La cola {#queue}

Lo que está en cola se reproduce a continuación, antes que el resto. `Q` pone en cola las líneas seleccionadas, o las saca. El número que sigue a un título es su puesto.

## Información del archivo y etiquetas {#file-info}

`Alt+3` muestra lo que se sabe de un archivo: el seleccionado en la lista de reproducción o, si no, el que suena.

![Información del archivo](file-info)

Cambie el artista, el título, el álbum, la fecha, el género, la pista o el comentario, y haga clic en **Guardar**. Esto escribe las etiquetas en el archivo. Las de los módulos y los archivos MIDI no se pueden cambiar.

## Un archivo que ha cambiado de sitio {#path}

`Ctrl+E` cambia la ruta de una entrada, para un archivo que ahora está en otro lugar.

## Marcadores {#bookmarks}

Los marcadores guardan archivos y radios aparte de la lista. `Alt+I` añade lo que suena o las líneas seleccionadas. Están en el menú, en **Marcadores**.

![Marcadores](bookmarks)

`Ctrl+Alt+I` abre esta ventana, para darles nombre, eliminarlos u ordenarlos con `Alt+↑` y `Alt+↓`.

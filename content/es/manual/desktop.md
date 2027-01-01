---
title: En su escritorio
weight: 100
description: Ventanas, barra de tareas, teclas globales y línea de comandos.
---
## Las ventanas {#windows}

Las tres ventanas se pegan entre sí y a los bordes de la pantalla. Mueva la principal, y las que la tocan la siguen. Mueva otra para separarla.

**Mantener las ventanas juntas**, en el menú, mueve las tres ventanas a la vez: ninguna se separa por error. La página **Aspecto** de las preferencias elige cómo, en la lista junto a esta casilla:

- **Apiladas**: una debajo de otra, en una sola ventana. Olvidan dónde estaban.
- **Tal como están**: cada una se queda donde usted la puso, por ejemplo la lista de reproducción a un lado. Mueva cualquiera, y las demás la siguen, incluso las que no se tocan.

Para tener su propia disposición, elija **Tal como están**, coloque las ventanas y luego marque **Mantener las ventanas juntas**. Desmárquela para volver a moverlas una por una.

En Wayland, los programas no pueden colocar sus ventanas: están juntas desde el principio, y solo apiladas. Separadas, allí ni se pegan ni se mueven juntas.

`Alt+W`, `Alt+G` y `Alt+E` muestran u ocultan la ventana principal, el ecualizador y la lista de reproducción.

## Barra de tareas y área de notificación {#taskbar}

La página **Barra de tareas** de las preferencias muestra el reproductor en la barra de tareas, en el área de notificación o en ambas.

![La barra de tareas, en las preferencias](preferences-taskbar)

Un clic en el icono del área de notificación muestra u oculta el reproductor. El botón central pone en pausa, la rueda cambia el volumen (Linux) y el botón derecho abre un menú.

GNOME necesita una extensión para estos iconos. En Wayland, el reproductor no puede salir de la barra de tareas.

## Teclas multimedia {#media-keys}

Las teclas multimedia de su teclado controlan el reproductor, igual que los controles de su escritorio, que muestran lo que suena.

## Atajos globales {#shortcuts}

Otras teclas pueden controlar el reproductor mientras usa otro programa. Actívelas en la página **Atajos globales** de las preferencias:

![Los atajos globales, en las preferencias](preferences-shortcuts)

Haga clic en un atajo y pulse las teclas nuevas. `Delete` las borra, y **Ocupado** indica que otro programa las tiene.

En Wayland, el escritorio elige las teclas. KDE, GNOME 48 y Hyprland pueden hacerlo.

## Línea de comandos {#command-line}

```bash
power-llama [OPTION]... [FILE|ADDRESS]...
```

Solo hay un reproductor: cuando ya está abierto, recibe los archivos y las opciones. Si no recibe nada, pasa al primer plano.

{{< keys >}}
| Opción | |
| --- | --- |
| `--add` | añade los archivos a la lista de reproducción, en lugar de reemplazarla |
| `--play`, `--pause`, `--play-pause`, `--stop` | hacen lo que dicen |
| `--next`, `--previous` | reproducen otro archivo |
| `--help`, `--version` | muestran la ayuda o la versión |
{{< /keys >}}

`--play` y `--play-pause` abren el reproductor si hace falta.

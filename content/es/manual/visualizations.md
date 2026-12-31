---
title: Visualizaciones
weight: 80
description: La pequeña del reproductor y ocho efectos a pantalla completa.
---
## En el reproductor {#small}

Un clic en el visualizador pasa del analizador de espectro al osciloscopio, y luego a nada. El botón derecho abre sus opciones:

![El menú del visualizador](visualizer-menu)

- las **Barras** tienen los colores del tema, los del fuego o uno solo. Pueden ser finas;
- los **Picos** se quedan un momento por encima de las barras. Unas y otros caen a la velocidad que usted quiera;
- el **osciloscopio** se dibuja con puntos, con líneas o con una forma rellena;
- el modo reducido tiene su propia opción, con un vúmetro.

La página **Visualización** de las preferencias también tiene todo esto.

![El visualizador, en las preferencias](preferences-visualizer)

## En una ventana o a pantalla completa {#window}

Para esto hace falta el plugin [Visualizaciones](/plugins). Después, `Ctrl+Shift+K`, o **Visualización** en el menú, abre una ventana con ocho efectos. Siguen los graves, los agudos y el ritmo, y se funden unos con otros.

![El efecto Estrellas](effect-stars)

{{< keys >}}
| En esta ventana | |
| --- | --- |
| `F`, `Alt+Enter`, doble clic | pantalla completa |
| `Space`, `Backspace` | efecto siguiente, anterior |
| `Escape` | sale de la pantalla completa o cierra la ventana |
| botón derecho | elige un efecto, y si cambian solos |
{{< /keys >}}

Las demás teclas son las de la ventana principal.

Los efectos necesitan OpenGL 3.1 o posterior. Son nuestros: el reproductor no lee los preajustes de MilkDrop.

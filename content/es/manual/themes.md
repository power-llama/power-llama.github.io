---
title: Crear su propio tema
weight: 75
description: Un tema para las ventanas clásicas, un tema moderno a partir de una imagen o de dos colores, o un archivo .poncho que lo cambia todo.
---
Power Llama tiene dos vistas, y cada una tiene su propio vestuario. Elija la que quiere vestir, de lo más rápido a lo más completo:

| Usted quiere | Necesita |
| --- | --- |
| [un tema moderno a partir de una imagen o de dos colores](#picture) | solo el reproductor |
| [un tema moderno en el que todo sea suyo](#poncho) | un editor de texto |
| [un tema para las ventanas clásicas](#classic) | un editor de píxeles |

Para compartir el resultado, vea [el final de la página](#share).

{{< needs-test >}}

## Moderno: una imagen y un acento {#picture}

1. Elija **Vista moderna** en el menú.
2. Suelte una imagen (`.jpg` o `.png`) sobre la ventana. O elija **Nuevo tema...**, en la página **Temas modernos** de las preferencias, si solo quiere colores.
3. El reproductor se pone el tema al momento y toma los dos colores de la imagen. Cámbielos si quiere: haga clic en un color para elegirlo, o escríbalo, por ejemplo `#4fd1c5`.
4. Dele un nombre y haga clic en **Crear**.

![La ventana que crea un tema](new-theme)

**Fondo** es el color de la ventana, y **Acento**, el de lo que debe verse: el botón principal, los controles deslizantes, el espectro. Todos los demás se calculan a partir de estos dos, para que los textos siempre se puedan leer. Por la misma razón, un velo cubre la imagen: cuanto más contraste tiene, más espeso es.

![Un tema hecho con una sola imagen](modern-picture)

¿Tiene prisa? **Cargar tema...** también acepta una imagen, y no pregunta nada.

### Ir más lejos {#picture-file}

El tema que ha creado es una carpeta con un archivo corto, `theme.toml`. **Abrir la carpeta de temas** la muestra. Esto es todo lo que contiene:

```toml
name = "Mountains"

[colors]
background = "#0e1c2a"
accent = "#f5d9c0"

[window]
background = { image = "picture.jpg", fit = "cover", shade = "#0e1c2acc" }

[playlist]
background = { color = "surface", opacity = 0.8 }

[controls]
background = { color = "raised", opacity = 0.8 }
```

`shade` es el velo: sus dos últimas cifras dicen lo espeso que es, de `00` a `ff`. Todo lo que explica la parte siguiente se puede añadir a este archivo.

## Moderno: un archivo .poncho {#poncho}

Un tema puede cambiar los colores, los fondos, las imágenes, las fuentes, los bordes, las esquinas y los tamaños de la vista moderna. Nunca mueve nada, y no contiene ningún script.

### Empezar {#start}

1. En la página **Temas modernos** de las preferencias, elija el tema más parecido a lo que quiere y luego **Copiar este tema**. Se abre su carpeta.
2. Abra `theme.toml` en un editor de texto. Están todos los ajustes, con un comentario en inglés.
3. Cambie algo y guarde: el reproductor lo muestra al momento.
4. Cuando algo está mal, la misma página de las preferencias dice qué, con el número de la línea. El resto del tema se muestra igualmente.

![La página de los temas en las preferencias](preferences-themes)

Lo que un tema no dice viene de **Oscuro**, el tema del programa. Así que también puede partir de un archivo vacío y escribir solo lo que cambia:

```toml
name = "My theme"

[colors]
background = "#2d1b3d"
accent = "#ff7ac6"
```

El archivo está en [TOML](https://toml.io): un nombre entre corchetes abre una sección, y después cada línea es un ajuste. Lo que sigue a un `#` fuera de las comillas es un comentario.

### Un ejemplo completo {#example}

![El tema Ocean](modern-ocean)

Lo acompañan dos imágenes, en la misma carpeta: `waves.png`, de 320 x 96 píxeles, cuyos lados izquierdo y derecho encajan, y `buoy.png`, de 240 x 240 píxeles. Ambas están [en el código de este sitio](https://github.com/power-llama/power-llama.github.io/tree/main/shots/themes/ocean).

{{< theme ocean >}}

### Colores {#colors}

`[colors]` da nombres a los colores, y el resto del archivo usa esos nombres. Aquí, un color siempre se escribe `#rrggbb`, o `#rrggbbaa` para ver a través de él.

| Nombre | Se usa para |
| --- | --- |
| `background` | la ventana |
| `accent` | el botón principal, los controles deslizantes, el espectro, lo que está activado |
| `surface` | detrás de la lista de reproducción |
| `raised` | detrás de los controles, y el reproductor pequeño |
| `field` | la búsqueda, y la línea bajo el ratón |
| `line` | los bordes |
| `rail` | lo que queda de un control deslizante |
| `text` | los textos |
| `soft` | los textos secundarios, los botones discretos |
| `chosen` | detrás de la línea que suena |
| `on_chosen` | el texto de esa línea |
| `on_accent` | el signo del botón principal |
| `handle` | el tirador de los controles deslizantes |

En cuanto indica `background` o `accent`, los que omite se calculan a partir de ellos. Añada todos los nombres que necesite, como `coral` en el ejemplo.

En todos los demás sitios, un color puede ser:

| Escrito | Es |
| --- | --- |
| `"accent"` | un nombre de `[colors]` |
| `"#4fd1c5"` | un color |
| `"#4fd1c580"` | el mismo, medio transparente |
| `"none"` | nada |

### Fondos {#backgrounds}

Donde una tabla de más abajo dice *fondo*, vale un color, o cualquiera de estos:

| Escrito | Es |
| --- | --- |
| `{ color = "surface", opacity = 0.8 }` | un color transparente, de 0 a 1 |
| `{ from = "blue", to = "accent", angle = 90 }` | un degradado. El ángulo dice hacia dónde va: 0 hacia arriba, 90 a la derecha, 180 hacia abajo, que es lo predeterminado |
| `{ image = "clasp.png" }` | una imagen, estirada hasta ocupar su sitio |
| `{ image = "mountains.jpg", fit = "cover" }` | una imagen que llena su sitio, cortada donde es demasiado grande |
| `{ image = "band.png", tile = true }` | una imagen que se repite, a la altura de su sitio |
| `{ image = "dots.png", tile = true, size = 32 }` | la misma, de 32 puntos de alto: de 4 a 1000 |
| `{ image = "band.png", tile = true, shade = "#00000080" }` | cualquier imagen, bajo un color |

### Bordes, esquinas y tamaños {#sizes}

Los tamaños están en puntos: uno es un píxel, salvo en las pantallas donde el sistema lo agranda todo.

- `border = { color = "line", width = 1 }`: el ancho va de 0, que es ninguno, a 20.
- `rounding = 12`: lo redondas que son las esquinas, de 0 a 100. Para un círculo, indique la mitad del tamaño.

Cada uno se puede ajustar solo: `border = { width = 2 }` conserva el color.

### Fuentes {#fonts}

| `[fonts]` | |
| --- | --- |
| `text` | los textos |
| `title` | los títulos. Cuando solo se indica `text`, también la usan |

Indique `"default"`, el nombre de una fuente del ordenador, o un archivo del tema, en `.ttf`, `.otf` o `.ttc`:

```toml
[fonts]
text = "my-font.ttf"
title = "Georgia"
```

Una fuente de su ordenador puede no estar en el de otra persona: ponga el archivo en el tema si su licencia lo permite.

### La ventana {#window}

| Ajuste | Qué es |
| --- | --- |
| `[window]` | |
| `background`, `border`, `rounding` | la propia ventana |
| `[title_bar]` | |
| `background` | detrás de la barra de título |
| `text`, `buttons` | colores de su texto y de sus botones |
| `[cover]` | |
| `border`, `rounding` | alrededor de la carátula. Su `rounding` llega hasta 200 |
| `placeholder` | la imagen cuando no hay carátula: `"llamelody"`, o un archivo del tema |
| `[song]` | |
| `title`, `artist` | colores de los dos textos bajo la carátula |
| `[bottom]` | |
| `background`, `height` | un ribete debajo de todo, de hasta 14 puntos de alto. Ninguno cuando `height` es 0 |

### La lista de reproducción {#playlist}

| Ajuste | Qué es |
| --- | --- |
| `[playlist]` | también el ecualizador, que ocupa su lugar |
| `background`, `border`, `rounding` | el panel |
| `title`, `text`, `details` | colores de su título, de las líneas, y de los números y las duraciones |
| `odd` | fondo de una línea de cada dos |
| `line_rounding` | esquinas de las líneas |
| `hovered`, `selected`, `playing` | la línea bajo el ratón, las seleccionadas y la que suena: `{ background = "field", color = "text" }` |
| `[search]` | |
| `background`, `border`, `rounding`, `text` | el campo de búsqueda |
| `[scroll_bar]` | |
| `width` | hasta 30 |
| `background`, `border`, `rounding` | la barra |
| `handle`, `hovered` | fondos de su tirador, y del mismo bajo el ratón |

### Botones {#buttons}

| Ajuste | Qué es |
| --- | --- |
| `[controls]` | |
| `background`, `border` | detrás de los botones. El borde es una línea encima de ellos |
| `[button]` | todos los botones menos el principal |
| `background`, `border`, `rounding` | el botón |
| `color` | su signo |
| `quiet`, `on` | color de la reproducción aleatoria y de la repetición, desactivadas y activadas |
| `hovered`, `pressed` | bajo el ratón, y pulsado: `{ background = "field", color = "text" }` |
| `[main_button]` | reproducir y pausa |
| `background`, `border`, `rounding`, `color` | como arriba |

`[icons]` sustituye los signos por imágenes del tema. Dibújelas en blanco sobre un fondo transparente: cada una toma el color de su botón.

```toml
[icons]
play = "my-play.png"
pause = "my-pause.png"
```

Sus nombres: `play`, `pause`, `stop`, `previous`, `next`, `shuffle`, `repeat`, `volume`, `muted`, `equalizer`, `visuals`, `search`, `add`, `menu`, `small`, `large`, `minimize`, `maximize`, `close`, `list`.

### Controles deslizantes {#slides}

`[position]`, `[volume]` y `[equalizer]` tienen los mismos ajustes:

| Ajuste | Qué es |
| --- | --- |
| `size` | el grosor del control, hasta 36 |
| `before`, `after` | fondos de lo recorrido y de lo que queda |
| `border`, `rounding` | alrededor del control |
| `handle` | `{ background = "handle", size = 16, rounding = 8 }`, cuyo `size` llega hasta 48 |
| `place` | solo para `[position]`: `"inside"`, o `"edge"`, de un lado a otro de la ventana |

Una banda tejida que cruza toda la ventana, como la de Llamelody:

```toml
[position]
place = "edge"
size = 30
before = { image = "band.png", tile = true }
after = { image = "band.png", tile = true, shade = "#3d0311bd" }
rounding = 0
handle = { background = { image = "pompom.png" }, size = 32 }
```

### Espectro {#spectrum}

| `[spectrum]` | |
| --- | --- |
| `style` | `"bars"` para barras, o `"line"` para una línea |
| `count` | cuántas barras, de 2 a 128 |
| `gap`, `rounding` | espacio entre las barras, hasta 50, y sus esquinas |
| `background` | detrás de ellas |
| `bars` | una lista de fondos, de los sonidos graves a los agudos. Cuando es más corta que las barras, vuelve a empezar. Una línea toma el color del primero |
| `peaks` | color de las marcas que caen despacio |

Un arcoíris, con seis colores:

```toml
[spectrum]
count = 24
bars = ["#ff5f5f", "#ffa64d", "#ffe14d", "#5fd97a", "#4da6ff", "#b07aff"]
```

### El reproductor pequeño {#small}

Se parece al grande. Para cambiar algo solo en él, ponga `small.` delante del nombre de una sección. Valen todas menos `[colors]`, `[fonts]` e `[icons]`.

```toml
[small.window]
background = "accent"

[small.song]
title = "on_accent"
artist = "on_accent"
```

### Límites {#limits}

- `theme.toml` tiene como máximo 256 KB, cualquier otro archivo 32 MB, y todos juntos 64 MB.
- Un tema tiene como máximo 64 imágenes y fuentes, todas en la misma carpeta.
- Las imágenes son archivos `.png` o `.jpg`. Las de más de 2048 píxeles se reducen.

## Clásico: un tema de píxeles {#classic}

Un tema clásico es un conjunto de mapas de bits. El reproductor recorta de ellos cada botón, cifra y letra, siempre en el mismo sitio: usted pinta encima, y nada se mueve.

1. Descargue [`llamelody.wsz`](https://github.com/power-llama/skins/raw/refs/heads/main/llamelody/llamelody.wsz), un tema nuestro, que puede cambiar como quiera. Es un archivo zip: cámbiele el nombre a `llamelody.zip` y ábralo.
2. En el menú, elija **Temas** y luego **Abrir la carpeta de temas**. Cree allí una carpeta con el nombre de su tema y copie en ella los archivos.
3. Pinte sobre los mapas de bits en un editor de píxeles, sin cambiar su tamaño. Guárdelos en BMP, de 24 bits.
4. Elija su carpeta en el menú **Temas**. Después de cada cambio, vuelva a elegirla.

Empiece por `main.bmp`, `titlebar.bmp` y `cbuttons.bmp`: la ventana principal ya se parece a usted. Lo que le falta a un tema viene del predeterminado, no de Llamelody: borre los archivos de ella para prescindir de ellos.

### Mapas de bits {#bitmaps}

| Archivo | Píxeles | Qué contiene |
| --- | --- | --- |
| `main.bmp` | 275 x 116 | el fondo de la ventana principal |
| `titlebar.bmp` | 344 x 87 | su barra de título, activa o no, y en modo reducido |
| `cbuttons.bmp` | 136 x 36 | anterior, reproducir, pausa, detener, siguiente y abrir. Debajo, los mismos pulsados |
| `shufrep.bmp` | 92 x 85 | reproducción aleatoria, repetición, y los botones del ecualizador y de la lista de reproducción |
| `posbar.bmp` | 307 x 10 | el control de la posición, y luego su tirador, suelto y sujeto |
| `volume.bmp` | 68 x 433 | el volumen: 28 imágenes, del silencio al máximo, una debajo de otra, y luego el tirador |
| `balance.bmp` | 68 x 433 | lo mismo para el balance, del centro a un lado. Sin él, se usa `volume.bmp` |
| `monoster.bmp` | 56 x 24 | estéreo y mono, encendidos y luego apagados |
| `playpaus.bmp` | 42 x 9 | los pequeños signos de reproducción, pausa y detenido |
| `nums_ex.bmp` | 108 x 13 | las cifras del tiempo, de 9 píxeles de ancho, y el signo menos. Los temas más antiguos tienen `numbers.bmp` |
| `text.bmp` | 155 x 18 | las letras del título, de 5 x 6 píxeles cada una |
| `eqmain.bmp` | 275 x 315 | el ecualizador, sus botones, sus controles y los colores de su curva |
| `eq_ex.bmp` | 275 x 56 | el ecualizador en modo reducido |
| `pledit.bmp` | 280 x 186 | los bordes y los botones de la lista de reproducción. Algunas partes se repiten cuando crece |
| `gen.bmp` | 194 x 109 | el marco de las demás ventanas |
| `genex.bmp` | 112 x 59 | sus botones, y sus colores en la primera línea |

Para ver dónde está cada elemento, obtenga los mapas de bits del tema predeterminado. Para ello hacen falta [Rust](https://www.rust-lang.org) y el [código fuente](https://github.com/power-llama/power-llama):

```bash
cargo run --example export_skin -- my-skin
```

### Colores {#classic-colors}

`viscolor.txt` tiene los 24 colores del visualizador, uno en cada línea: rojo, verde y azul, de 0 a 255.

| Líneas | Color |
| --- | --- |
| 1 | del fondo |
| 2 | de sus puntos |
| 3 a 18 | del espectro, de arriba abajo |
| 19 a 23 | del osciloscopio |
| 24 | de los picos |

`pledit.txt` tiene los colores y la fuente de la lista de reproducción: una línea, la que suena, el fondo, y lo seleccionado.

```ini
[Text]
Normal=#E0A038
Current=#FFF6E2
NormalBG=#0E0C10
SelectedBG=#543E68
Font=Arial
```

### Formas irregulares {#regions}

Con `region.txt`, una ventana deja de ser un rectángulo: solo se ve lo que está dentro de los polígonos. `NumPoints` dice cuántos puntos tiene cada polígono, y `PointList`, dónde están. Aquí, las esquinas de la ventana principal están cortadas:

```ini
[Normal]
NumPoints=8
PointList=6,0, 269,0, 275,6, 275,110, 269,116, 6,116, 0,110, 0,6
```

`[Normal]` es la ventana principal, `[WindowShade]` la misma en modo reducido, `[Equalizer]` y `[EqualizerWS]` el ecualizador. La lista de reproducción es siempre un rectángulo.

### Punteros {#cursors}

Los archivos `.cur` cambian el puntero del ratón, también con una animación. Sus nombres dicen dónde se usan: `normal.cur` en la ventana principal, `titlebar.cur` en su barra de título, `posbar.cur` en la posición, `volbal.cur` en el volumen, `eqnormal.cur` en el ecualizador, `pnormal.cur` en la lista de reproducción.

## Compartirlo {#share}

- **Un tema moderno**: **Exportar...**, en la página **Temas modernos** de las preferencias, hace con él un solo archivo `.poncho`. Cualquiera puede abrirlo con Power Llama, o soltarlo sobre la ventana.
- **Un tema clásico**: haga un zip con sus archivos y cambie el final de su nombre de `.zip` a `.wsz`.

Desde su propio sitio web, un enlace puede instalarlo. El reproductor pregunta antes de descargar nada:

```html
<a href="power-llama://install?url=https://example.com/ocean.poncho">Install</a>
```

Comparta solo lo que tiene derecho a dar, sobre todo las imágenes y las fuentes. Un archivo llamado `LICENSE` o `README.md` junto a `theme.toml` se queda en el archivo `.poncho`.

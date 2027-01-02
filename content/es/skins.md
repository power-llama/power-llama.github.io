---
title: Temas
layout: skins
menu_weight: 40
description: Los temas oficiales de Power Llama, clásicos y modernos, que se instalan con un clic.
skins:
  - id: default
    name: Power Llama
    shot: player
    text: El primero que se ve. Metal morado, un visor ámbar y una llama en la esquina. También completa lo que les falta a otros temas.
  - id: llamelody
    name: Llamelody
    shot: llamelody
    file: llamelody/llamelody.wsz
    text: Las ventanas llevan el poncho rojo de nuestra mascota, y los controles deslizantes, sus pompones. Ella se ríe en la esquina, y nunca hemos sabido de qué.
  - id: llamelody-98
    name: Llamelody 98
    shot: llamelody-98
    file: llamelody-98/llamelody-98.wsz
    text: La misma llama, como eran los temas en los noventa. Su imagen detrás de todo, pocos colores, cromo y un visor verde chillón.
after: |
  ## Cualquier tema clásico

  Power Llama también carga los temas clásicos de Winamp (`.wsz`), de los que la gente hizo miles. Suelte uno sobre la ventana o ábralo desde el menú: el [manual](/manual/skins) explica cómo. Los temas modernos (`.wal`) no son compatibles.
modern: |
  Una sola ventana, cuyo tamaño se puede cambiar, con carátulas y sus propios temas, en archivos `.poncho`. Los temas clásicos solo visten la vista clásica.
themes:
  - id: dark
    name: Oscuro
    shot: modern
    text: El primero que se ve. Los colores del tema clásico predeterminado, sin sus píxeles.
  - id: light
    name: Claro
    shot: modern-light
    file: modern/light/light.poncho
    text: Para quienes prefieren textos oscuros sobre un fondo claro.
  - id: modern-llamelody
    name: Llamelody
    shot: modern-llamelody
    file: modern/llamelody/llamelody.poncho
    text: Otra vez su poncho. Su banda es el control de la posición, su broche el botón principal, y sus flecos el borde de la ventana.
make: |
  ## Cree el suyo {#make}

  Para un tema moderno basta una imagen, y un archivo de texto cambia todo lo demás. Los temas clásicos se dibujan píxel a píxel. El manual explica [las tres maneras](/manual/themes), con ejemplos.
---
*Instalar* abre Power Llama, que se pone el tema al momento.

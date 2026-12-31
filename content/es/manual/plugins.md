---
title: Plugins
weight: 90
description: Añadir formatos, radios, efectos y visualizaciones.
---
Lo que poca gente necesita llega cuando se pide, en forma de plugins. [Nuestra página](/plugins) los muestra todos.

## Instalar uno {#install}

- Haga clic en **Instalar** en [nuestra página](/plugins);
- o use la página **Plugins** de las preferencias (`Ctrl+P`);
- o suelte un archivo `.llama` sobre la ventana principal.

![Los plugins, en las preferencias](preferences-plugins)

Las preferencias dicen lo que reproduce o contiene cada plugin, y a qué servidores se conecta, antes de instalarlo. También permiten desactivarlo o quitarlo. Todo esto funciona al momento, sin reiniciar.

Con el teclado, `→` va a la lista y `←` vuelve a las páginas. `Enter` instala, `Space` desactiva o activa, y `Delete` quita.

## Cuando un archivo necesita uno {#formats}

Abra un módulo o un archivo MIDI, y el reproductor le ofrece el plugin:

![Una ventana ofrece el plugin que necesita un archivo](plugin-needed)

**Descargar y reproducir** hace ambas cosas. Después de **Ahora no**, el reproductor no vuelve a preguntar hasta el próximo inicio.

La información del archivo (`Alt+3`) de un módulo contiene los nombres de sus sonidos, donde muchos autores escribían mensajes.

![Información del archivo de un módulo](module-info)

## MIDI {#midi}

Un archivo MIDI solo tiene notas. Los instrumentos vienen de un banco de sonidos, un archivo `.sf2`. El reproductor usa el de su sistema, u otro que usted elija en la página **Banco de sonidos MIDI** de las preferencias:

![El banco de sonidos, en las preferencias](preferences-midi)

En Linux, las distribuciones tienen paquetes de bancos de sonidos. Si no hay ninguno, el reproductor dice que MIDI necesita uno.

## Efectos de sonido {#sound-effects}

Este plugin tiene una reverberación, para el eco de una sala, y un compresor, para oír lo que suena bajo sin que el resto ensordezca. La página **Efectos** de las preferencias los aplica:

![Los efectos, en las preferencias](preferences-effects)

El sonido los atraviesa desde el principio de la lista hasta el final, y después pasa por el ecualizador. Los cambios se oyen al momento. Un efecto que falla, o que es demasiado lento para su ordenador, se desactiva.

## Actualizaciones y seguridad {#updates}

La pantalla de inicio actualiza sus plugins. **Actualizar los plugins automáticamente**, en la parte inferior de la página, permite desactivarlo.

Después de una actualización del reproductor, puede que un plugin ya no funcione con él. Entonces queda desactivado hasta que también tenga una actualización, y el reproductor lo indica.

El código de un plugin solo accede al archivo o al sonido que se le da: ni a sus otros archivos ni a la red. Cuando un plugin busca cosas en Internet, es el reproductor quien las pide, y solo a los servidores que muestran las preferencias.

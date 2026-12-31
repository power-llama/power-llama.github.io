---
title: Idiomas, actualizaciones y archivos
weight: 110
description: Las preferencias generales, y dónde se guarda cada cosa.
---
`Ctrl+P` abre las preferencias. A la izquierda hay un árbol de páginas, que se recorre con las flechas.

![Las preferencias](preferences)

## Idiomas {#languages}

Power Llama habla inglés, francés, alemán, español, japonés y chino simplificado. Toma el idioma de su sistema. El programa lo descarga la primera vez, y cuando usted elige otro. Después, lo actualiza al iniciarse.

Para traducirlo al suyo, haga clic en **Añadir un idioma...**. Se abre una carpeta con todos los textos, en `en.ftl`. Copie este archivo como `it.ftl`, o con el código de su idioma, tradúzcalo y elija el idioma en la lista. Los textos que falten se quedan en inglés.

Comparta su trabajo en [power-llama/i18n](https://github.com/power-llama/i18n), por favor, para que llegue a todo el mundo.

## Actualizaciones {#updates}

Al iniciar, la pantalla de inicio busca una versión nueva, la comprueba, la instala y la abre. **Actualizar el programa automáticamente** permite desactivarlo, y **Buscar actualizaciones...** busca una ahora.

A partir de la versión 1.0.0-beta1, **Recibir también las versiones de prueba (betas y versiones candidatas)** instala la próxima versión antes, para probarla. Está desactivado de forma predeterminada. Un reproductor que ya es una versión de prueba siempre recibe las siguientes, hasta la versión final. Cuando hay una, está en la [página de descarga](/download).

En macOS, el reproductor solo se actualiza una vez que está en la carpeta Aplicaciones. En Windows, debe estar en una carpeta en la que usted pueda escribir.

## Lo que pide a Internet {#internet}

| Qué | A quién |
| --- | --- |
| Actualizaciones, idiomas y plugins | GitHub. Las peticiones no dicen nada sobre usted |
| Radios que busca | Radio Browser, solo con el plugin y mientras su ventana está abierta |
| Radios y archivos que reproduce | su propio servidor |

No hay cuenta, ni publicidad, ni estadísticas.

## Dónde están sus archivos {#files}

| Sistema | Carpetas |
| --- | --- |
| Linux | `~/.config/power-llama` para los ajustes, `~/.local/share/power-llama` para el resto |
| Windows | `%APPDATA%\power-llama` |
| macOS | `~/Library/Application Support/power-llama` |

Contienen los ajustes, la lista de reproducción, los marcadores (`bookmarks.m3u8`, que otros reproductores pueden leer), los temas, los plugins y los idiomas.

En Linux, la AppImage también escribe tres archivos en `~/.local/share`, para aparecer en el menú de aplicaciones:

- `applications/power-llama.desktop`
- `icons/hicolor/scalable/apps/power-llama.svg`
- `mime/packages/power-llama.xml`

Para desinstalar Power Llama, borre el programa y estos archivos y carpetas.

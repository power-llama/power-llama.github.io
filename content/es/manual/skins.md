---
title: Temas
weight: 70
description: Instalar temas, explorarlos y crear uno.
---
Power Llama carga los temas clásicos de Winamp (`.wsz`). Los modernos (`.wal`) no son compatibles.

## Instalar uno {#install}

- Haga clic en **Instalar** en [nuestra página de temas](/skins);
- o suelte un archivo `.wsz` sobre la ventana principal;
- o elija **Temas** y luego **Cargar tema...** en el menú;
- o abra el archivo con Power Llama desde su gestor de archivos. Esto aún no funciona en macOS.

El reproductor lo copia en su carpeta de temas y lo muestra en el menú. [The Winamp Skin Museum](https://skins.webamp.org) tiene miles.

## Elegir uno {#browse}

`Alt+S` abre el explorador de temas. El reproductor se pone cada tema a medida que recorre la lista.

![El explorador de temas](skin-browser)

**Un tema al azar con cada archivo** es para quienes no saben decidirse.

## ¿Demasiado pequeño? {#size}

Los temas se dibujaron para pantallas más pequeñas. `Ctrl+D` duplica su tamaño.

## Crear uno {#make}

Un tema es un archivo zip con mapas de bits, cuyo nombre termina en `.wsz`. Para partir de los del tema predeterminado, obtenga el [código fuente](https://github.com/power-llama/power-llama) y ejecute:

```bash
cargo run --example export_skin -- my-skin
```

Lo que le falta a un tema se toma del predeterminado.

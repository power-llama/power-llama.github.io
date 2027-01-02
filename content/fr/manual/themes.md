---
title: Créer son propre thème
weight: 75
description: Un thème pour les fenêtres classiques, un thème moderne à partir d'une image ou de deux couleurs, ou un fichier .poncho qui change tout.
---
Power Llama a deux vues, et chacune a sa propre garde-robe. Choisissez celle que vous voulez habiller, du plus rapide au plus complet :

| Vous voulez | Il vous faut |
| --- | --- |
| [un thème moderne à partir d'une image ou de deux couleurs](#picture) | seulement le lecteur |
| [un thème moderne où tout est à vous](#poncho) | un éditeur de texte |
| [un thème pour les fenêtres classiques](#classic) | un éditeur d'images au pixel |

Pour partager le résultat, voyez [la fin de la page](#share).

{{< needs-test >}}

## Moderne : une image et un accent {#picture}

1. Choisissez **Vue moderne** dans le menu.
2. Déposez une image (`.jpg` ou `.png`) sur la fenêtre. Ou choisissez **Nouveau thème...**, à la page **Thèmes modernes** des préférences, si vous ne voulez que des couleurs.
3. Le lecteur porte aussitôt le thème, et prend les deux couleurs dans l'image. Changez-les si vous voulez : cliquez sur une couleur pour la choisir, ou écrivez-la, par exemple `#4fd1c5`.
4. Donnez-lui un nom, et cliquez sur **Créer**.

![La fenêtre qui crée un thème](new-theme)

**Fond** est la couleur de la fenêtre, et **Accent** celle de ce qui doit se voir : le bouton principal, les curseurs, le spectre. Toutes les autres sont calculées à partir de ces deux-là, pour que les textes restent toujours lisibles. Pour la même raison, un voile couvre l'image : plus elle est contrastée, plus il est épais.

![Un thème fait d'une seule image](modern-picture)

Pressé ? **Charger un thème...** accepte aussi une image, et ne demande rien.

### Aller plus loin {#picture-file}

Le thème que vous avez créé est un dossier avec un petit fichier, `theme.toml`. **Ouvrir le dossier des thèmes** le montre. Voici tout ce qu'il contient :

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

`shade` est le voile : ses deux derniers chiffres disent son épaisseur, de `00` à `ff`. Tout ce que décrit la partie suivante peut s'ajouter à ce fichier.

## Moderne : un fichier .poncho {#poncho}

Un thème peut changer les couleurs, les fonds, les images, les polices, les bordures, les coins et les tailles de la vue moderne. Il ne déplace jamais rien, et ne contient aucun script.

### Commencer {#start}

1. À la page **Thèmes modernes** des préférences, choisissez le thème le plus proche de ce que vous voulez, puis **Copier ce thème**. Son dossier s'ouvre.
2. Ouvrez `theme.toml` dans un éditeur de texte. Tous les réglages y sont, avec un commentaire en anglais.
3. Changez quelque chose, et enregistrez : le lecteur le montre aussitôt.
4. Quand quelque chose ne va pas, la même page des préférences dit quoi, avec le numéro de la ligne. Le reste du thème est affiché quand même.

![La page des thèmes dans les préférences](preferences-themes)

Ce qu'un thème ne dit pas vient de **Sombre**, le thème du programme. Vous pouvez donc aussi partir d'un fichier vide, et n'écrire que ce qui change :

```toml
name = "My theme"

[colors]
background = "#2d1b3d"
accent = "#ff7ac6"
```

Le fichier est en [TOML](https://toml.io) : un nom entre crochets ouvre une section, puis chaque ligne est un réglage. Ce qui suit un `#` hors des guillemets est un commentaire.

### Un exemple complet {#example}

![Le thème Ocean](modern-ocean)

Deux images l'accompagnent, dans le même dossier : `waves.png`, de 320 x 96 pixels, dont les bords gauche et droit se rejoignent, et `buoy.png`, de 240 x 240 pixels. Elles sont [dans les sources de ce site](https://github.com/power-llama/power-llama.github.io/tree/main/shots/themes/ocean).

{{< theme ocean >}}

### Couleurs {#colors}

`[colors]` donne des noms aux couleurs, et le reste du fichier utilise ces noms. Ici, une couleur s'écrit toujours `#rrggbb`, ou `#rrggbbaa` pour voir au travers.

| Nom | Sert à |
| --- | --- |
| `background` | la fenêtre |
| `accent` | le bouton principal, les curseurs, le spectre, ce qui est activé |
| `surface` | derrière la liste de lecture |
| `raised` | derrière les commandes, et le petit lecteur |
| `field` | la recherche, et la ligne sous la souris |
| `line` | les bordures |
| `rail` | ce qui reste d'un curseur |
| `text` | les textes |
| `soft` | les textes secondaires, les boutons discrets |
| `chosen` | derrière la ligne en cours de lecture |
| `on_chosen` | le texte de cette ligne |
| `on_accent` | le signe du bouton principal |
| `handle` | la poignée des curseurs |

Dès que vous donnez `background` ou `accent`, celles que vous omettez en sont déduites. Ajoutez tous les noms qu'il vous faut, comme `coral` dans l'exemple.

Partout ailleurs, une couleur peut être :

| Écrit | C'est |
| --- | --- |
| `"accent"` | un nom de `[colors]` |
| `"#4fd1c5"` | une couleur |
| `"#4fd1c580"` | la même, à moitié transparente |
| `"none"` | rien |

### Fonds {#backgrounds}

Là où un tableau ci-dessous dit *fond*, une couleur convient, ou l'une de ces écritures :

| Écrit | C'est |
| --- | --- |
| `{ color = "surface", opacity = 0.8 }` | une couleur transparente, de 0 à 1 |
| `{ from = "blue", to = "accent", angle = 90 }` | un dégradé. L'angle dit où il va : 0 vers le haut, 90 vers la droite, 180 vers le bas, sa valeur par défaut |
| `{ image = "clasp.png" }` | une image, étirée à sa place |
| `{ image = "mountains.jpg", fit = "cover" }` | une image qui remplit sa place, coupée là où elle dépasse |
| `{ image = "band.png", tile = true }` | une image répétée, à la hauteur de sa place |
| `{ image = "dots.png", tile = true, size = 32 }` | la même, haute de 32 points : de 4 à 1000 |
| `{ image = "band.png", tile = true, shade = "#00000080" }` | n'importe quelle image, sous une couleur |

### Bordures, coins et tailles {#sizes}

Les tailles sont en points : un point est un pixel, sauf sur les écrans où le système agrandit tout.

- `border = { color = "line", width = 1 }` : la largeur va de 0, c'est-à-dire aucune bordure, à 20.
- `rounding = 12` : l'arrondi des coins, de 0 à 100. Pour un cercle, donnez la moitié de la taille.

Chacun peut se régler seul : `border = { width = 2 }` garde la couleur.

### Polices {#fonts}

| `[fonts]` | |
| --- | --- |
| `text` | les textes |
| `title` | les titres. Quand seul `text` est donné, ils le prennent aussi |

Donnez `"default"`, le nom d'une police de l'ordinateur, ou un fichier du thème, en `.ttf`, `.otf` ou `.ttc` :

```toml
[fonts]
text = "my-font.ttf"
title = "Georgia"
```

Une police de votre ordinateur n'est pas forcément sur celui des autres : mettez le fichier dans le thème si sa licence le permet.

### La fenêtre {#window}

| Réglage | Ce que c'est |
| --- | --- |
| `[window]` | |
| `background`, `border`, `rounding` | la fenêtre elle-même |
| `[title_bar]` | |
| `background` | derrière la barre de titre |
| `text`, `buttons` | couleurs de son texte et de ses boutons |
| `[cover]` | |
| `border`, `rounding` | autour de la pochette. Son `rounding` va jusqu'à 200 |
| `placeholder` | l'image quand il n'y a pas de pochette : `"llamelody"`, ou un fichier du thème |
| `[song]` | |
| `title`, `artist` | couleurs des deux textes sous la pochette |
| `[bottom]` | |
| `background`, `height` | un liseré tout en bas, haut de 14 points au plus. Aucun quand `height` vaut 0 |

### La liste de lecture {#playlist}

| Réglage | Ce que c'est |
| --- | --- |
| `[playlist]` | aussi l'égaliseur, qui prend sa place |
| `background`, `border`, `rounding` | le panneau |
| `title`, `text`, `details` | couleurs de son titre, des lignes, puis des numéros et des durées |
| `odd` | fond d'une ligne sur deux |
| `line_rounding` | coins des lignes |
| `hovered`, `selected`, `playing` | la ligne sous la souris, celles qui sont sélectionnées, et celle en cours de lecture : `{ background = "field", color = "text" }` |
| `[search]` | |
| `background`, `border`, `rounding`, `text` | le champ de recherche |
| `[scroll_bar]` | |
| `width` | 30 au plus |
| `background`, `border`, `rounding` | la barre |
| `handle`, `hovered` | fonds de sa poignée, et de la même sous la souris |

### Boutons {#buttons}

| Réglage | Ce que c'est |
| --- | --- |
| `[controls]` | |
| `background`, `border` | derrière les boutons. La bordure est une ligne au-dessus d'eux |
| `[button]` | tous les boutons sauf le principal |
| `background`, `border`, `rounding` | le bouton |
| `color` | son signe |
| `quiet`, `on` | couleur de la lecture aléatoire et de la répétition, désactivées puis activées |
| `hovered`, `pressed` | sous la souris, puis enfoncé : `{ background = "field", color = "text" }` |
| `[main_button]` | lecture et pause |
| `background`, `border`, `rounding`, `color` | comme ci-dessus |

`[icons]` remplace les signes par des images du thème. Dessinez-les en blanc sur un fond transparent : chacune prend la couleur de son bouton.

```toml
[icons]
play = "my-play.png"
pause = "my-pause.png"
```

Leurs noms : `play`, `pause`, `stop`, `previous`, `next`, `shuffle`, `repeat`, `volume`, `muted`, `equalizer`, `visuals`, `search`, `add`, `menu`, `small`, `large`, `minimize`, `maximize`, `close`, `list`.

### Curseurs {#slides}

`[position]`, `[volume]` et `[equalizer]` ont les mêmes réglages :

| Réglage | Ce que c'est |
| --- | --- |
| `size` | épaisseur du curseur, 36 au plus |
| `before`, `after` | fonds de ce qui est passé, et de ce qui reste |
| `border`, `rounding` | autour du curseur |
| `handle` | `{ background = "handle", size = 16, rounding = 8 }`, dont la `size` va jusqu'à 48 |
| `place` | seulement pour `[position]` : `"inside"`, ou `"edge"`, d'un bord à l'autre de la fenêtre |

Une bande tissée qui traverse toute la fenêtre, comme celle de Llamelody :

```toml
[position]
place = "edge"
size = 30
before = { image = "band.png", tile = true }
after = { image = "band.png", tile = true, shade = "#3d0311bd" }
rounding = 0
handle = { background = { image = "pompom.png" }, size = 32 }
```

### Spectre {#spectrum}

| `[spectrum]` | |
| --- | --- |
| `style` | `"bars"` pour des barres, ou `"line"` pour une ligne |
| `count` | le nombre de barres, de 2 à 128 |
| `gap`, `rounding` | l'espace entre les barres, 50 au plus, et leurs coins |
| `background` | derrière elles |
| `bars` | une liste de fonds, des sons graves aux aigus. Quand elle est plus courte que les barres, elle recommence. Une ligne prend la couleur du premier |
| `peaks` | couleur des marques qui retombent lentement |

Un arc-en-ciel, avec six couleurs :

```toml
[spectrum]
count = 24
bars = ["#ff5f5f", "#ffa64d", "#ffe14d", "#5fd97a", "#4da6ff", "#b07aff"]
```

### Le petit lecteur {#small}

Il ressemble au grand. Pour ne changer quelque chose que là, mettez `small.` devant le nom d'une section. Toutes conviennent sauf `[colors]`, `[fonts]` et `[icons]`.

```toml
[small.window]
background = "accent"

[small.song]
title = "on_accent"
artist = "on_accent"
```

### Limites {#limits}

- `theme.toml` fait au plus 256 Ko, tout autre fichier 32 Mo, et l'ensemble 64 Mo.
- Un thème a au plus 64 images et polices, toutes dans le même dossier.
- Les images sont des fichiers `.png` ou `.jpg`. Celles de plus de 2048 pixels sont réduites.

## Classique : un thème au pixel {#classic}

Un thème classique est un ensemble d'images bitmap. Le lecteur y découpe chaque bouton, chiffre et lettre, toujours au même endroit : vous peignez par-dessus, et rien ne bouge.

1. Téléchargez [`llamelody.wsz`](https://github.com/power-llama/skins/raw/refs/heads/main/llamelody/llamelody.wsz), un thème à nous, que vous pouvez modifier comme vous voulez. C'est un fichier zip : renommez-le en `llamelody.zip`, et ouvrez-le.
2. Dans le menu, choisissez **Thèmes**, puis **Ouvrir le dossier des thèmes**. Créez-y un dossier au nom de votre thème, et copiez-y les fichiers.
3. Peignez sur les images dans un éditeur au pixel, sans changer leur taille. Enregistrez-les en BMP, 24 bits.
4. Choisissez votre dossier dans le menu **Thèmes**. Après chaque changement, choisissez-le de nouveau.

Commencez par `main.bmp`, `titlebar.bmp` et `cbuttons.bmp` : la fenêtre principale est déjà à votre image. Ce qui manque à un thème vient de celui par défaut, et non de Llamelody : supprimez ses fichiers pour vous en passer.

### Images {#bitmaps}

| Fichier | Pixels | Ce qu'il contient |
| --- | --- | --- |
| `main.bmp` | 275 x 116 | le fond de la fenêtre principale |
| `titlebar.bmp` | 344 x 87 | sa barre de titre, active ou non, et en mode réduit |
| `cbuttons.bmp` | 136 x 36 | précédent, lecture, pause, arrêt, suivant et ouvrir. En dessous, les mêmes enfoncés |
| `shufrep.bmp` | 92 x 85 | lecture aléatoire, répétition, et les boutons de l'égaliseur et de la liste de lecture |
| `posbar.bmp` | 307 x 10 | le curseur de la position, puis sa poignée, relâchée et tenue |
| `volume.bmp` | 68 x 433 | le volume : 28 images, du silence au maximum, l'une sous l'autre, puis la poignée |
| `balance.bmp` | 68 x 433 | de même pour la balance, du centre vers un côté. Sans ce fichier, `volume.bmp` sert aussi ici |
| `monoster.bmp` | 56 x 24 | stéréo et mono, allumés, puis éteints |
| `playpaus.bmp` | 42 x 9 | les petits signes de la lecture, de la pause et de l'arrêt |
| `nums_ex.bmp` | 108 x 13 | les chiffres du temps, larges de 9 pixels, et le signe moins. Les thèmes plus anciens ont `numbers.bmp` |
| `text.bmp` | 155 x 18 | les lettres du titre, de 5 x 6 pixels chacune |
| `eqmain.bmp` | 275 x 315 | l'égaliseur, ses boutons, ses curseurs et les couleurs de sa courbe |
| `eq_ex.bmp` | 275 x 56 | l'égaliseur en mode réduit |
| `pledit.bmp` | 280 x 186 | les bords et les boutons de la liste de lecture. Certaines parties se répètent quand elle grandit |
| `gen.bmp` | 194 x 109 | le cadre des autres fenêtres |
| `genex.bmp` | 112 x 59 | leurs boutons, et leurs couleurs sur la première ligne |

Pour voir où est chaque élément, prenez les images du thème par défaut. Il faut pour cela [Rust](https://www.rust-lang.org) et le [code source](https://github.com/power-llama/power-llama) :

```bash
cargo run --example export_skin -- my-skin
```

### Couleurs {#classic-colors}

`viscolor.txt` a les 24 couleurs du visualiseur, une par ligne : rouge, vert et bleu, de 0 à 255.

| Lignes | Couleur |
| --- | --- |
| 1 | du fond |
| 2 | de ses points |
| 3 à 18 | du spectre, de haut en bas |
| 19 à 23 | de l'oscilloscope |
| 24 | des crêtes |

`pledit.txt` a les couleurs et la police de la liste de lecture : une ligne, celle en cours de lecture, le fond, et ce qui est sélectionné.

```ini
[Text]
Normal=#E0A038
Current=#FFF6E2
NormalBG=#0E0C10
SelectedBG=#543E68
Font=Arial
```

### Formes irrégulières {#regions}

Avec `region.txt`, une fenêtre n'est plus un rectangle : on ne voit que l'intérieur des polygones. `NumPoints` dit combien de points a chaque polygone, et `PointList` où ils sont. Ici, les coins de la fenêtre principale sont coupés :

```ini
[Normal]
NumPoints=8
PointList=6,0, 269,0, 275,6, 275,110, 269,116, 6,116, 0,110, 0,6
```

`[Normal]` est la fenêtre principale, `[WindowShade]` la même en mode réduit, `[Equalizer]` et `[EqualizerWS]` l'égaliseur. La liste de lecture est toujours un rectangle.

### Pointeurs {#cursors}

Des fichiers `.cur` changent le pointeur de la souris, même avec une animation. Leurs noms disent où ils servent : `normal.cur` sur la fenêtre principale, `titlebar.cur` sur sa barre de titre, `posbar.cur` sur la position, `volbal.cur` sur le volume, `eqnormal.cur` sur l'égaliseur, `pnormal.cur` sur la liste de lecture.

## Le partager {#share}

- **Un thème moderne** : **Exporter...**, à la page **Thèmes modernes** des préférences, en fait un seul fichier `.poncho`. Chacun peut l'ouvrir avec Power Llama, ou le déposer sur la fenêtre.
- **Un thème classique** : faites un zip de ses fichiers, et changez la fin de son nom de `.zip` en `.wsz`.

Depuis votre propre site, un lien peut l'installer. Le lecteur demande avant de télécharger quoi que ce soit :

```html
<a href="power-llama://install?url=https://example.com/ocean.poncho">Install</a>
```

Ne partagez que ce que vous avez le droit de donner, surtout les images et les polices. Un fichier nommé `LICENSE` ou `README.md` à côté de `theme.toml` reste dans le fichier `.poncho`.

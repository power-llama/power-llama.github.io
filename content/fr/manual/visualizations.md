---
title: Visualisations
weight: 80
description: La petite du lecteur, et huit effets en plein écran.
---
## Dans le lecteur {#small}

Un clic sur la visualisation passe de l'analyseur de spectre à l'oscilloscope, puis à rien. Un clic droit ouvre ses options :

![Le menu de la visualisation](visualizer-menu)

- **Barres** : elles ont les couleurs du thème, celles du feu, ou une seule. Elles peuvent être fines ;
- **Crêtes** : elles restent un instant au-dessus des barres. Les unes et les autres tombent à la vitesse que vous voulez ;
- l'**oscilloscope** est fait de points, de lignes, ou d'une forme pleine ;
- le mode réduit a son propre choix, avec un vumètre.

La page **Visualisation** des préférences a tout cela aussi.

![La visualisation, dans les préférences](preferences-visualizer)

## Dans une fenêtre, ou en plein écran {#window}

Il faut pour cela le plugin [Visualisations](/plugins). `Ctrl+Shift+K`, ou **Visualisation** dans le menu, ouvre alors une fenêtre avec huit effets. Ils suivent les basses, les aigus et le rythme, et se fondent l'un dans l'autre.

![L'effet Étoiles](effect-stars)

{{< keys >}}
| Dans cette fenêtre | |
| --- | --- |
| `F`, `Alt+Enter`, double clic | plein écran |
| `Space`, `Backspace` | effet suivant, précédent |
| `Escape` | quitte le plein écran, ou ferme la fenêtre |
| clic droit | choisit un effet, et s'ils changent tout seuls |
{{< /keys >}}

Les autres touches sont celles de la fenêtre principale.

Les effets ont besoin d'OpenGL 3.1 ou plus récent. Ce sont les nôtres : le lecteur ne lit pas les préréglages de MilkDrop.

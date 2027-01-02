---
title: 制作自己的主题
weight: 75
description: 经典窗口的皮肤、用一张图片或两种颜色制作的主题，或者可以改变一切的 .poncho 文件。
---
Power Llama 有两种视图，各有各的衣橱：经典视图用皮肤，现代视图用主题。请选择您想装扮的视图，以下从最快捷到最完整：

| 您想要 | 您需要 |
| --- | --- |
| [用一张图片或两种颜色制作现代主题](#picture) | 只需要播放器 |
| [一切由您决定的现代主题](#poncho) | 文本编辑器 |
| [经典窗口的皮肤](#classic) | 像素画编辑器 |

如何分享成果，请看[本页末尾](#share)。

{{< needs-test >}}

## 现代：一张图片和一种强调色 {#picture}

1. 在菜单中选择**现代视图**。
2. 把图片（`.jpg` 或 `.png`）拖到窗口上。如果只想选颜色，请在首选项的**现代主题**页面选择**新建主题...**。
3. 播放器会立即换上这个主题，并从图片中取出两种颜色。您可以更改它们：点击颜色来选取，或者直接输入，例如 `#4fd1c5`。
4. 取个名称，然后点击**创建**。

![制作主题的窗口](new-theme)

**背景**是窗口的颜色，**强调色**用于需要醒目的部分：主按钮、滑块、频谱。其他颜色都由这两种颜色计算得出，让文字始终清晰可读。出于同样的原因，图片上会蒙一层薄纱：图片对比度越高，薄纱越厚。

![用一张图片制作的主题](modern-picture)

赶时间？**加载主题...** 也可以选择图片，而且什么都不会问。

### 更进一步 {#picture-file}

您制作的主题是一个文件夹，里面有一个简短的文件 `theme.toml`。点击**打开主题文件夹**即可看到。全部内容如下：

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

`shade` 就是那层薄纱：最后两位表示厚度，从 `00` 到 `ff`。下一节的所有内容都可以添加到这个文件中。

## 现代：.poncho 文件 {#poncho}

主题可以改变现代视图的颜色、背景、图片、字体、边框、圆角和尺寸。它不会移动任何东西，也不包含脚本。

### 开始 {#start}

1. 在首选项的**现代主题**页面，选择与您的想法最接近的主题，然后点击**复制此主题**。它的文件夹会打开。
2. 用文本编辑器打开 `theme.toml`。所有设置都在里面，并附有英文注释。
3. 修改并保存：播放器会立即显示变化。
4. 如果有错误，首选项的同一页面会说明原因和行号。主题的其余部分仍会显示。

![首选项中的主题页面](preferences-themes)

主题中没有写的内容，都来自程序自带的主题**深色**。所以您也可以从空文件开始，只写不同的部分：

```toml
name = "My theme"

[colors]
background = "#2d1b3d"
accent = "#ff7ac6"
```

文件采用 [TOML](https://toml.io) 格式：方括号中的名称开始一个小节，之后每行是一项设置。引号之外 `#` 后面的内容是注释。

### 完整示例 {#example}

![主题 Ocean](modern-ocean)

同一个文件夹里还有两张图片：`waves.png`，320 x 96 像素，左右两边可以相接；`buoy.png`，240 x 240 像素。两张图片都在[本网站的源代码中](https://github.com/power-llama/power-llama.github.io/tree/main/shots/themes/ocean)。

{{< theme ocean >}}

### 颜色 {#colors}

`[colors]` 为颜色命名，文件的其余部分使用这些名称。在这里，颜色始终写作 `#rrggbb`，需要透明时写作 `#rrggbbaa`。

| 名称 | 用于 |
| --- | --- |
| `background` | 窗口 |
| `accent` | 主按钮、滑块、频谱，以及已开启的项目 |
| `surface` | 播放列表的背景 |
| `raised` | 控制按钮的背景，以及小播放器 |
| `field` | 搜索框，以及鼠标所在的行 |
| `line` | 边框 |
| `rail` | 滑块剩余的部分 |
| `text` | 文字 |
| `soft` | 次要文字、不显眼的按钮 |
| `chosen` | 正在播放的行的背景 |
| `on_chosen` | 这一行的文字 |
| `on_accent` | 主按钮的图标 |
| `handle` | 滑块的手柄 |

只要写了 `background` 或 `accent`，没有写的颜色就会由它们计算得出。您可以添加任何需要的名称，例如示例中的 `coral`。

在其他地方，颜色可以写成：

| 写法 | 含义 |
| --- | --- |
| `"accent"` | `[colors]` 中的名称 |
| `"#4fd1c5"` | 一种颜色 |
| `"#4fd1c580"` | 同一种颜色，半透明 |
| `"none"` | 无 |

### 背景 {#backgrounds}

下面的表格中写着“背景”的地方，可以使用颜色，也可以使用以下任意一种：

| 写法 | 含义 |
| --- | --- |
| `{ color = "surface", opacity = 0.8 }` | 透明的颜色，从 0 到 1 |
| `{ from = "blue", to = "accent", angle = 90 }` | 渐变。角度表示方向：0 向上，90 向右，180 向下，这也是默认值 |
| `{ image = "clasp.png" }` | 图片，拉伸到所在区域的大小 |
| `{ image = "mountains.jpg", fit = "cover" }` | 填满所在区域的图片，超出部分会被裁掉 |
| `{ image = "band.png", tile = true }` | 重复的图片，高度与所在区域相同 |
| `{ image = "dots.png", tile = true, size = 32 }` | 同上，高 32 点：从 4 到 1000 |
| `{ image = "band.png", tile = true, shade = "#00000080" }` | 任意图片，上面覆盖一种颜色 |

### 边框、圆角和尺寸 {#sizes}

尺寸以点为单位：一点就是一个像素，除非系统在该屏幕上放大了所有内容。

- `border = { color = "line", width = 1 }`：宽度从 0（无边框）到 20。
- `rounding = 12`：圆角的大小，从 0 到 100。要得到圆形，请填写尺寸的一半。

每一项都可以单独设置：`border = { width = 2 }` 会保留原来的颜色。

### 字体 {#fonts}

| `[fonts]` | |
| --- | --- |
| `text` | 正文 |
| `title` | 标题。只写 `text` 时，标题也使用它 |

可以填写 `"default"`、电脑上某个字体的名称，或者主题中的 `.ttf`、`.otf` 或 `.ttc` 文件：

```toml
[fonts]
text = "my-font.ttf"
title = "Georgia"
```

您电脑上的字体，别人的电脑上不一定有：如果许可证允许，请把字体文件放进主题。

### 窗口 {#window}

| 设置 | 说明 |
| --- | --- |
| `[window]` | |
| `background`, `border`, `rounding` | 窗口本身 |
| `[title_bar]` | |
| `background` | 标题栏的背景 |
| `text`, `buttons` | 标题栏文字和按钮的颜色 |
| `[cover]` | |
| `border`, `rounding` | 封面周围。这里的 `rounding` 最大为 200 |
| `placeholder` | 没有封面时的图片：`"llamelody"`，或主题中的文件 |
| `[song]` | |
| `title`, `artist` | 封面下方两行文字的颜色 |
| `[bottom]` | |
| `background`, `height` | 最底部的花边，最高 14 点。`height` 为 0 时没有 |

### 播放列表 {#playlist}

| 设置 | 说明 |
| --- | --- |
| `[playlist]` | 也用于出现在同一位置的均衡器 |
| `background`, `border`, `rounding` | 面板 |
| `title`, `text`, `details` | 标题、各行，以及编号和时长的颜色 |
| `odd` | 每隔一行的背景 |
| `line_rounding` | 各行的圆角 |
| `hovered`, `selected`, `playing` | 鼠标所在的行、选中的行和正在播放的行：`{ background = "field", color = "text" }` |
| `[search]` | |
| `background`, `border`, `rounding`, `text` | 搜索框 |
| `[scroll_bar]` | |
| `width` | 最大为 30 |
| `background`, `border`, `rounding` | 滚动条 |
| `handle`, `hovered` | 滚动条手柄的背景，以及鼠标悬停时的背景 |

### 按钮 {#buttons}

| 设置 | 说明 |
| --- | --- |
| `[controls]` | |
| `background`, `border` | 按钮后面的区域。边框是按钮上方的一条线 |
| `[button]` | 主按钮以外的所有按钮 |
| `background`, `border`, `rounding` | 按钮 |
| `color` | 按钮的图标 |
| `quiet`, `on` | 随机播放和循环播放关闭时、开启时的颜色 |
| `hovered`, `pressed` | 鼠标悬停时、按下时：`{ background = "field", color = "text" }` |
| `[main_button]` | 播放和暂停 |
| `background`, `border`, `rounding`, `color` | 同上 |

`[icons]` 可以把图标换成主题中的图片。请在透明背景上用白色绘制：每个图标都会变成所在按钮的颜色。

```toml
[icons]
play = "my-play.png"
pause = "my-pause.png"
```

图标的名称：`play`、`pause`、`stop`、`previous`、`next`、`shuffle`、`repeat`、`volume`、`muted`、`equalizer`、`visuals`、`search`、`add`、`menu`、`small`、`large`、`minimize`、`maximize`、`close`、`list`。

### 滑块 {#slides}

`[position]`、`[volume]` 和 `[equalizer]` 的设置相同：

| 设置 | 说明 |
| --- | --- |
| `size` | 滑块的粗细，最大为 36 |
| `before`, `after` | 已完成部分和剩余部分的背景 |
| `border`, `rounding` | 滑块周围 |
| `handle` | `{ background = "handle", size = 16, rounding = 8 }`，其中 `size` 最大为 48 |
| `place` | 仅用于 `[position]`：`"inside"`，或 `"edge"`，即从窗口的一边到另一边 |

像 Llamelody 那样，让一条编织带横贯整个窗口：

```toml
[position]
place = "edge"
size = 30
before = { image = "band.png", tile = true }
after = { image = "band.png", tile = true, shade = "#3d0311bd" }
rounding = 0
handle = { background = { image = "pompom.png" }, size = 32 }
```

### 频谱 {#spectrum}

| `[spectrum]` | |
| --- | --- |
| `style` | `"bars"` 为柱形，`"line"` 为线条 |
| `count` | 柱形的数量，从 2 到 128 |
| `gap`, `rounding` | 柱形之间的距离，最大为 50，以及柱形的圆角 |
| `background` | 柱形后面 |
| `bars` | 背景的列表，从低音到高音。数量少于柱形时，会从头重复。线条使用第一个颜色 |
| `peaks` | 缓慢下落的标记的颜色 |

用六种颜色做一道彩虹：

```toml
[spectrum]
count = 24
bars = ["#ff5f5f", "#ffa64d", "#ffe14d", "#5fd97a", "#4da6ff", "#b07aff"]
```

### 小播放器 {#small}

它的外观与大播放器相同。如果只想更改小播放器，请在小节名称前加上 `small.`。除了 `[colors]`、`[fonts]` 和 `[icons]`，所有小节都可以这样用。

```toml
[small.window]
background = "accent"

[small.song]
title = "on_accent"
artist = "on_accent"
```

### 限制 {#limits}

- `theme.toml` 最大 256 KB，其他每个文件最大 32 MB，总共最大 64 MB。
- 一个主题最多包含 64 个图片和字体文件，全部放在同一个文件夹中。
- 图片为 `.png` 或 `.jpg` 文件。超过 2048 像素的图片会被缩小。

## 经典：皮肤 {#classic}

经典皮肤是一组位图。播放器从中裁出每个按钮、数字和字母，位置始终不变：您只需在上面重新绘制，什么都不会移动。

1. 下载我们自己的皮肤 [`llamelody.wsz`](https://github.com/power-llama/skins/raw/refs/heads/main/llamelody/llamelody.wsz)，您可以随意修改。它其实是一个 zip 文件：把它重命名为 `llamelody.zip`，然后打开。
2. 在菜单中选择**皮肤**，再选择**打开皮肤文件夹**。在那里新建一个以您的皮肤命名的文件夹，把文件复制进去。
3. 用像素画编辑器在位图上重新绘制，不要改变尺寸。保存为 24 位 BMP。
4. 在**皮肤**菜单中选择您的文件夹。每次修改后，请重新选择一次。

先从 `main.bmp`、`titlebar.bmp` 和 `cbuttons.bmp` 开始：这样主窗口就已经有您的风格了。皮肤中缺少的部分来自默认皮肤，而不是 Llamelody：如果不想要她的图案，删除相应的文件即可。

### 位图 {#bitmaps}

| 文件 | 像素 | 内容 |
| --- | --- | --- |
| `main.bmp` | 275 x 116 | 主窗口的背景 |
| `titlebar.bmp` | 344 x 87 | 主窗口的标题栏：激活、未激活，以及收起模式 |
| `cbuttons.bmp` | 136 x 36 | 上一首、播放、暂停、停止、下一首和打开。下面一排是按下时的样子 |
| `shufrep.bmp` | 92 x 85 | 随机播放、循环播放，以及均衡器和播放列表的按钮 |
| `posbar.bmp` | 307 x 10 | 播放位置的滑块，然后是它的手柄：松开时和按住时 |
| `volume.bmp` | 68 x 433 | 音量：从静音到最大的 28 张图片，上下排列，然后是手柄 |
| `balance.bmp` | 68 x 433 | 声道平衡，同上，从中间到一侧。没有此文件时，使用 `volume.bmp` |
| `monoster.bmp` | 56 x 24 | 立体声和单声道：先是亮起，然后是熄灭 |
| `playpaus.bmp` | 42 x 9 | 播放、暂停和停止的小图标 |
| `nums_ex.bmp` | 108 x 13 | 时间的数字，宽 9 像素，以及减号。较早的皮肤使用 `numbers.bmp` |
| `text.bmp` | 155 x 18 | 标题的字母，每个 5 x 6 像素 |
| `eqmain.bmp` | 275 x 315 | 均衡器及其按钮、滑块和曲线的颜色 |
| `eq_ex.bmp` | 275 x 56 | 收起模式下的均衡器 |
| `pledit.bmp` | 280 x 186 | 播放列表的边缘和按钮。窗口变大时，某些部分会重复 |
| `gen.bmp` | 194 x 109 | 其他窗口的边框 |
| `genex.bmp` | 112 x 59 | 其他窗口的按钮，以及第一行中的颜色 |

想知道每个元素在哪里，可以导出默认皮肤的位图。这需要 [Rust](https://www.rust-lang.org) 和[源代码](https://github.com/power-llama/power-llama)：

```bash
cargo run --example export_skin -- my-skin
```

### 颜色 {#classic-colors}

`viscolor.txt` 包含可视化的 24 种颜色，每行一种：红、绿、蓝，从 0 到 255。

| 行 | 颜色 |
| --- | --- |
| 1 | 背景 |
| 2 | 背景上的点 |
| 3 至 18 | 频谱，从上到下 |
| 19 至 23 | 示波器 |
| 24 | 峰值 |

`pledit.txt` 包含播放列表的颜色和字体：依次为普通行、正在播放的行、背景和选中部分。

```ini
[Text]
Normal=#E0A038
Current=#FFF6E2
NormalBG=#0E0C10
SelectedBG=#543E68
Font=Arial
```

### 不规则的形状 {#regions}

有了 `region.txt`，窗口就不再是矩形：只有多边形内部可见。`NumPoints` 是每个多边形的点数，`PointList` 是这些点的位置。下面的例子切掉了主窗口的四个角：

```ini
[Normal]
NumPoints=8
PointList=6,0, 269,0, 275,6, 275,110, 269,116, 6,116, 0,110, 0,6
```

`[Normal]` 是主窗口，`[WindowShade]` 是收起模式下的主窗口，`[Equalizer]` 和 `[EqualizerWS]` 是均衡器。播放列表始终是矩形。

### 鼠标指针 {#cursors}

`.cur` 文件可以改变鼠标指针，也支持动画。文件名决定它用在哪里：`normal.cur` 用于主窗口，`titlebar.cur` 用于主窗口的标题栏，`posbar.cur` 用于播放位置，`volbal.cur` 用于音量，`eqnormal.cur` 用于均衡器，`pnormal.cur` 用于播放列表。

## 分享 {#share}

- **现代主题**：在首选项的**现代主题**页面点击**导出...**，即可生成一个 `.poncho` 文件。任何人都可以用 Power Llama 打开它，或者把它拖到窗口上。
- **经典皮肤**：把文件打包成 zip，然后把文件名末尾的 `.zip` 改为 `.wsz`。

您可以在自己的网站上放一个安装链接。播放器在下载任何内容之前都会先询问：

```html
<a href="power-llama://install?url=https://example.com/ocean.poncho">Install</a>
```

请只分享您有权分享的内容，尤其要注意图片和字体。放在 `theme.toml` 旁边的 `LICENSE` 或 `README.md` 文件会保留在 `.poncho` 文件中。

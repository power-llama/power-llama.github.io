---
title: テーマを自分で作る
weight: 75
description: クラシックウィンドウのスキン、画像や 2 つの色から作るテーマ、すべてを変えられる .poncho ファイル。
---
Power Llama には 2 つの表示があり、それぞれに専用の衣装があります。クラシック表示はスキン、モダン表示はテーマです。手軽なものから本格的なものへ順に並べました。

| 作りたいもの | 必要なもの |
| --- | --- |
| [画像や 2 つの色から作るモダン表示のテーマ](#picture) | プレーヤーだけ |
| [すべてを自分で決めるモダン表示のテーマ](#poncho) | テキストエディター |
| [クラシックウィンドウのスキン](#classic) | ドット絵エディター |

できたものを配る方法は、[ページの最後](#share)にあります。

{{< needs-test >}}

## モダン：画像とアクセント {#picture}

1. メニューで**モダン表示**を選びます。
2. 画像（`.jpg` か `.png`）をウィンドウにドロップします。色だけでよければ、設定の**モダン表示のテーマ**ページで**新しいテーマ...** を選びます。
3. プレーヤーはすぐにそのテーマに着替え、2 つの色を画像から選びます。変えたいときは、色をクリックして選ぶか、`#4fd1c5` のように入力します。
4. 名前を付けて、**作成**をクリックします。

![テーマを作るウィンドウ](new-theme)

**背景**はウィンドウの色、**アクセント**はメインボタン、スライダー、スペクトラムなど目立たせるものの色です。ほかの色はすべて、文字がいつも読めるように、この 2 色から計算されます。同じ理由で、画像にはベールがかかります。画像のコントラストが強いほど、ベールは濃くなります。

![1 枚の画像から作ったテーマ](modern-picture)

お急ぎなら、**テーマを読み込む...** でも画像を選べます。何も聞かれません。

### さらに手を加える {#picture-file}

作ったテーマは、短いファイル `theme.toml` の入ったフォルダーです。**テーマのフォルダーを開く**で見られます。中身はこれだけです。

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

`shade` がベールです。最後の 2 桁が濃さで、`00` から `ff` までです。次の節の内容は、すべてこのファイルに書き足せます。

## モダン：.poncho ファイル {#poncho}

テーマでは、モダン表示の色、背景、画像、フォント、枠線、角、大きさを変えられます。物の位置は変わらず、スクリプトも入りません。

### 始める {#start}

1. 設定の**モダン表示のテーマ**ページで、作りたいものにいちばん近いテーマを選び、**このテーマをコピー**をクリックします。テーマのフォルダーが開きます。
2. `theme.toml` をテキストエディターで開きます。すべての設定が、英語のコメント付きで並んでいます。
3. 何かを変えて保存すると、プレーヤーにすぐ反映されます。
4. 間違いがあると、設定の同じページに、行番号と一緒に表示されます。テーマの残りの部分はそのまま表示されます。

![設定にあるテーマのページ](preferences-themes)

テーマに書いていないことは、プログラムのテーマ**ダーク**から補われます。そのため、空のファイルから始めて、違うところだけを書くこともできます。

```toml
name = "My theme"

[colors]
background = "#2d1b3d"
accent = "#ff7ac6"
```

ファイルの形式は [TOML](https://toml.io) です。角かっこで囲んだ名前からセクションが始まり、その後は 1 行が 1 つの設定です。引用符の外にある `#` より後ろはコメントです。

### 完全な例 {#example}

![テーマ Ocean](modern-ocean)

同じフォルダーに、画像が 2 つあります。左右の端がつながる 320 x 96 ピクセルの `waves.png` と、240 x 240 ピクセルの `buoy.png` です。どちらも[このサイトのソース](https://github.com/power-llama/power-llama.github.io/tree/main/shots/themes/ocean)にあります。

{{< theme ocean >}}

### 色 {#colors}

`[colors]` で色に名前を付け、ファイルのほかの部分ではその名前を使います。ここでは、色は必ず `#rrggbb` と書きます。透かしたいときは `#rrggbbaa` です。

| 名前 | 使われる場所 |
| --- | --- |
| `background` | ウィンドウ |
| `accent` | メインボタン、スライダー、スペクトラム、オンになっているもの |
| `surface` | プレイリストの背景 |
| `raised` | 操作ボタンの背景と、小さいプレーヤー |
| `field` | 検索欄と、マウスが乗っている行 |
| `line` | 枠線 |
| `rail` | スライダーの残りの部分 |
| `text` | 文字 |
| `soft` | 補助的な文字、控えめなボタン |
| `chosen` | 再生中の行の背景 |
| `on_chosen` | その行の文字 |
| `on_accent` | メインボタンの記号 |
| `handle` | スライダーのつまみ |

`background` か `accent` を書くと、書いていない色はそこから計算されます。例の `coral` のように、必要な名前を好きなだけ足せます。

ほかの場所では、色を次のように書けます。

| 書き方 | 意味 |
| --- | --- |
| `"accent"` | `[colors]` の名前 |
| `"#4fd1c5"` | 色 |
| `"#4fd1c580"` | 同じ色の半透明 |
| `"none"` | なし |

### 背景 {#backgrounds}

下の表に「背景」とある場所には、色か、次のどれかを書けます。

| 書き方 | 意味 |
| --- | --- |
| `{ color = "surface", opacity = 0.8 }` | 透けた色。0 から 1 まで |
| `{ from = "blue", to = "accent", angle = 90 }` | グラデーション。角度は向きで、0 は上、90 は右、180 は下。省略すると 180 |
| `{ image = "clasp.png" }` | 場所に合わせて伸び縮みする画像 |
| `{ image = "mountains.jpg", fit = "cover" }` | 場所いっぱいに広がり、はみ出す部分が切れる画像 |
| `{ image = "band.png", tile = true }` | 場所の高さに合わせて繰り返す画像 |
| `{ image = "dots.png", tile = true, size = 32 }` | 同じく、高さ 32 ポイントで。4 から 1000 まで |
| `{ image = "band.png", tile = true, shade = "#00000080" }` | 上に色を重ねた画像。どの画像にも使える |

### 枠線、角、大きさ {#sizes}

大きさの単位はポイントです。システムが全体を拡大している画面を除けば、1 ポイントは 1 ピクセルです。

- `border = { color = "line", width = 1 }`：太さは 0（枠線なし）から 20 まで。
- `rounding = 12`：角の丸み。0 から 100 まで。円にするには、大きさの半分にします。

どれも片方だけ書けます。`border = { width = 2 }` なら、色はそのままです。

### フォント {#fonts}

| `[fonts]` | |
| --- | --- |
| `text` | 本文 |
| `title` | 見出し。`text` だけを書くと、見出しも同じになる |

`"default"`、パソコンにあるフォントの名前、またはテーマに入れた `.ttf`、`.otf`、`.ttc` のファイルを書きます。

```toml
[fonts]
text = "my-font.ttf"
title = "Georgia"
```

自分のパソコンにあるフォントが、ほかの人のところにもあるとは限りません。ライセンスが許すなら、ファイルをテーマに入れてください。

### ウィンドウ {#window}

| 設定 | 内容 |
| --- | --- |
| `[window]` | |
| `background`, `border`, `rounding` | ウィンドウそのもの |
| `[title_bar]` | |
| `background` | タイトルバーの背景 |
| `text`, `buttons` | その文字とボタンの色 |
| `[cover]` | |
| `border`, `rounding` | カバー画像の周り。ここの `rounding` は 200 まで |
| `placeholder` | カバー画像がないときの絵。`"llamelody"` か、テーマのファイル |
| `[song]` | |
| `title`, `artist` | カバー画像の下にある 2 つの文字の色 |
| `[bottom]` | |
| `background`, `height` | いちばん下の縁飾り。高さは 14 ポイントまで。`height` が 0 ならなし |

### プレイリスト {#playlist}

| 設定 | 内容 |
| --- | --- |
| `[playlist]` | 同じ場所に出るイコライザーにも使われる |
| `background`, `border`, `rounding` | パネル |
| `title`, `text`, `details` | 見出し、行、番号と長さの色 |
| `odd` | 1 行おきの背景 |
| `line_rounding` | 行の角 |
| `hovered`, `selected`, `playing` | マウスが乗っている行、選択した行、再生中の行：`{ background = "field", color = "text" }` |
| `[search]` | |
| `background`, `border`, `rounding`, `text` | 検索欄 |
| `[scroll_bar]` | |
| `width` | 30 まで |
| `background`, `border`, `rounding` | スクロールバー |
| `handle`, `hovered` | つまみの背景と、マウスが乗っているときの背景 |

### ボタン {#buttons}

| 設定 | 内容 |
| --- | --- |
| `[controls]` | |
| `background`, `border` | ボタンの後ろ。枠線はボタンの上に引かれる 1 本の線 |
| `[button]` | メインボタン以外のすべてのボタン |
| `background`, `border`, `rounding` | ボタン |
| `color` | ボタンの記号 |
| `quiet`, `on` | シャッフルとリピートがオフのときと、オンのときの色 |
| `hovered`, `pressed` | マウスが乗っているときと、押しているとき：`{ background = "field", color = "text" }` |
| `[main_button]` | 再生と一時停止 |
| `background`, `border`, `rounding`, `color` | 上と同じ |

`[icons]` で、記号をテーマの画像に置き換えます。透明な背景に白で描いてください。それぞれがボタンの色になります。

```toml
[icons]
play = "my-play.png"
pause = "my-pause.png"
```

名前は次のとおりです：`play`、`pause`、`stop`、`previous`、`next`、`shuffle`、`repeat`、`volume`、`muted`、`equalizer`、`visuals`、`search`、`add`、`menu`、`small`、`large`、`minimize`、`maximize`、`close`、`list`。

### スライダー {#slides}

`[position]`、`[volume]`、`[equalizer]` の設定は共通です。

| 設定 | 内容 |
| --- | --- |
| `size` | スライダーの太さ。36 まで |
| `before`, `after` | 進んだ部分と、残りの部分の背景 |
| `border`, `rounding` | スライダーの周り |
| `handle` | `{ background = "handle", size = 16, rounding = 8 }`。この `size` は 48 まで |
| `place` | `[position]` だけ。`"inside"`、またはウィンドウの端から端までの `"edge"` |

Llamelody のように、ウィンドウを横切る織り帯にするには：

```toml
[position]
place = "edge"
size = 30
before = { image = "band.png", tile = true }
after = { image = "band.png", tile = true, shade = "#3d0311bd" }
rounding = 0
handle = { background = { image = "pompom.png" }, size = 32 }
```

### スペクトラム {#spectrum}

| `[spectrum]` | |
| --- | --- |
| `style` | 棒は `"bars"`、線は `"line"` |
| `count` | 棒の数。2 から 128 まで |
| `gap`, `rounding` | 棒の間隔（50 まで）と、棒の角 |
| `background` | 棒の後ろ |
| `bars` | 低い音から高い音へ並べた背景のリスト。棒より少なければ、最初から繰り返す。線は最初の色になる |
| `peaks` | ゆっくり落ちる印の色 |

6 色の虹にするには：

```toml
[spectrum]
count = 24
bars = ["#ff5f5f", "#ffa64d", "#ffe14d", "#5fd97a", "#4da6ff", "#b07aff"]
```

### 小さいプレーヤー {#small}

見た目は大きいプレーヤーと同じです。小さいほうだけを変えるには、セクション名の前に `small.` を付けます。`[colors]`、`[fonts]`、`[icons]` 以外のすべてに使えます。

```toml
[small.window]
background = "accent"

[small.song]
title = "on_accent"
artist = "on_accent"
```

### 上限 {#limits}

- `theme.toml` は 256 KB まで、ほかのファイルはそれぞれ 32 MB まで、合計で 64 MB まで。
- 画像とフォントは合わせて 64 個まで。すべて同じフォルダーに置きます。
- 画像は `.png` か `.jpg`。2048 ピクセルを超えるものは縮小されます。

## クラシック：スキン {#classic}

クラシックスキンは、ビットマップ画像の集まりです。プレーヤーは、ボタン、数字、文字を、いつも同じ場所から切り出します。その上に描けば、位置は変わりません。

1. 公式スキンの [`llamelody.wsz`](https://github.com/power-llama/skins/raw/refs/heads/main/llamelody/llamelody.wsz) をダウンロードします。自由に変えてかまいません。中身は zip ファイルなので、名前を `llamelody.zip` に変えて開きます。
2. メニューの**スキン**から、**スキンのフォルダーを開く**を選びます。そこにスキンの名前でフォルダーを作り、ファイルをコピーします。
3. ドット絵エディターで、大きさを変えずにビットマップを描き替えます。24 ビットの BMP で保存します。
4. メニューの**スキン**で、作ったフォルダーを選びます。変更するたびに、もう一度選びます。

まずは `main.bmp`、`titlebar.bmp`、`cbuttons.bmp` から始めましょう。それだけでメインウィンドウが自分らしくなります。スキンに足りないものは、Llamelody ではなく標準のスキンから補われます。Llamelody の絵が要らなければ、そのファイルを削除してください。

### ビットマップ {#bitmaps}

| ファイル | ピクセル | 内容 |
| --- | --- | --- |
| `main.bmp` | 275 x 116 | メインウィンドウの背景 |
| `titlebar.bmp` | 344 x 87 | そのタイトルバー。アクティブなとき、そうでないとき、縮小表示のとき |
| `cbuttons.bmp` | 136 x 36 | 前へ、再生、一時停止、停止、次へ、開く。下の段は押したとき |
| `shufrep.bmp` | 92 x 85 | シャッフル、リピート、イコライザーとプレイリストのボタン |
| `posbar.bmp` | 307 x 10 | 再生位置のスライダーと、そのつまみ（通常、つかんだとき） |
| `volume.bmp` | 68 x 433 | 音量。無音から最大まで縦に並んだ 28 個の絵と、つまみ |
| `balance.bmp` | 68 x 433 | 同じくバランス。中央から片側まで。なければ `volume.bmp` を使う |
| `monoster.bmp` | 56 x 24 | ステレオとモノラル。点灯、消灯の順 |
| `playpaus.bmp` | 42 x 9 | 再生中、一時停止中、停止中の小さな記号 |
| `nums_ex.bmp` | 108 x 13 | 幅 9 ピクセルの時間の数字と、マイナス記号。古いスキンでは `numbers.bmp` |
| `text.bmp` | 155 x 18 | タイトルの文字。1 文字 5 x 6 ピクセル |
| `eqmain.bmp` | 275 x 315 | イコライザーと、そのボタン、スライダー、曲線の色 |
| `eq_ex.bmp` | 275 x 56 | 縮小表示のイコライザー |
| `pledit.bmp` | 280 x 186 | プレイリストの縁とボタン。大きくすると、一部は繰り返される |
| `gen.bmp` | 194 x 109 | ほかのウィンドウの枠 |
| `genex.bmp` | 112 x 59 | そのボタンと、1 行目にある色 |

それぞれの場所を確かめるには、標準のスキンのビットマップを書き出します。[Rust](https://www.rust-lang.org) と[ソースコード](https://github.com/power-llama/power-llama)が必要です。

```bash
cargo run --example export_skin -- my-skin
```

### 色 {#classic-colors}

`viscolor.txt` には、ビジュアライザーの 24 色が 1 行に 1 色ずつ入っています。赤、緑、青の順で、0 から 255 までです。

| 行 | 色 |
| --- | --- |
| 1 | 背景 |
| 2 | 背景の点 |
| 3 ～ 18 | スペクトラム。上から下へ |
| 19 ～ 23 | オシロスコープ |
| 24 | ピーク |

`pledit.txt` には、プレイリストの色とフォントが入っています。順に、行、再生中の行、背景、選択した部分です。

```ini
[Text]
Normal=#E0A038
Current=#FFF6E2
NormalBG=#0E0C10
SelectedBG=#543E68
Font=Arial
```

### 変わった形 {#regions}

`region.txt` があると、ウィンドウは長方形でなくなり、多角形の内側だけが見えます。`NumPoints` は各多角形の点の数、`PointList` はその位置です。次の例では、メインウィンドウの角を切り落としています。

```ini
[Normal]
NumPoints=8
PointList=6,0, 269,0, 275,6, 275,110, 269,116, 6,116, 0,110, 0,6
```

`[Normal]` はメインウィンドウ、`[WindowShade]` はその縮小表示、`[Equalizer]` と `[EqualizerWS]` はイコライザーです。プレイリストはいつも長方形です。

### マウスポインター {#cursors}

`.cur` ファイルで、マウスポインターを変えられます。アニメーションも使えます。使われる場所は名前で決まります。`normal.cur` はメインウィンドウ、`titlebar.cur` はそのタイトルバー、`posbar.cur` は再生位置、`volbal.cur` は音量、`eqnormal.cur` はイコライザー、`pnormal.cur` はプレイリストです。

## 配る {#share}

- **モダン表示のテーマ**：設定の**モダン表示のテーマ**ページにある**書き出す...** で、1 つの `.poncho` ファイルになります。誰でも Power Llama で開くか、ウィンドウにドロップして使えます。
- **クラシックスキン**：ファイルを zip にまとめ、名前の末尾を `.zip` から `.wsz` に変えます。

自分のウェブサイトに、インストール用のリンクを置けます。プレーヤーは、何かをダウンロードする前に必ず確認します。

```html
<a href="power-llama://install?url=https://example.com/ocean.poncho">Install</a>
```

配ってよいものだけを配ってください。画像とフォントには特に注意が必要です。`theme.toml` の隣にある `LICENSE` と `README.md` は、`.poncho` ファイルにも入ります。

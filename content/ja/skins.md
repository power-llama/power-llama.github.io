---
title: スキンとテーマ
linkTitle: スキン
layout: skins
menu_weight: 40
description: クリックするだけでインストールできる、Power Llama の公式スキンとテーマ。
skins:
  - id: default
    name: Power Llama
    shot: player
    text: 最初に表示されるスキンです。紫色の金属に琥珀色のディスプレイ、隅にはラマがいます。ほかのスキンに足りない部分も、このスキンが補います。
  - id: llamelody
    name: Llamelody
    shot: llamelody
    file: llamelody/llamelody.wsz
    text: ウィンドウはマスコットの赤いポンチョを着て、スライダーにはそのポンポンが付いています。隅で本人が笑っていますが、何がおかしいのかは今も謎です。
  - id: llamelody-98
    name: Llamelody 98
    shot: llamelody-98
    file: llamelody-98/llamelody-98.wsz
    text: 同じラマを、90 年代のスキン風に仕立てました。背景いっぱいの絵、少ない色数、クロームの質感、そして明るい緑のディスプレイです。
after: |
  ## クラシックスキンなら何でも

  Power Llama は、Winamp のクラシックスキン（`.wsz`）も読み込みます。これまでに何千ものスキンが作られてきました。ウィンドウにドロップするか、メニューから開いてください。詳しい方法は[マニュアル](/manual/skins)にあります。モダンスキン（`.wal`）には対応していません。
modern: |
  大きさを変えられる 1 つのウィンドウに、カバー画像と、専用のテーマ（`.poncho` ファイル）が付いています。スキンで変わるのはクラシック表示だけです。
themes:
  - id: dark
    name: ダーク
    shot: modern
    text: 最初に表示されるテーマです。標準のスキンの色を、ドット絵なしで。
  - id: light
    name: ライト
    shot: modern-light
    file: modern/light/light.poncho
    text: 明るい背景に暗い文字が好きな人に。
  - id: modern-llamelody
    name: Llamelody
    shot: modern-llamelody
    file: modern/llamelody/llamelody.poncho
    text: ここでもあのポンチョです。織り帯は再生位置のスライダー、留め具はメインボタン、フリンジはウィンドウの縁になりました。
make: |
  ## 自分で作る {#make}

  モダン表示のテーマなら、画像が 1 枚あれば作れます。テキストファイルを使えば、残りもすべて変えられます。クラシックスキンは、1 ピクセルずつ描きます。マニュアルで、[3 つの方法](/manual/themes)を例と一緒に説明しています。
---
「インストール」をクリックすると Power Llama が開き、すぐにそのスキンに着替えます。

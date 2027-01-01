---
title: プラグイン
layout: plugins
menu_weight: 30
description: クリックするだけでインストールできる、Power Llama の公式プラグイン。
more:
  # To remove once this version is out.
  llamas:
    text: "1.0.0-beta1 の次のバージョンの Power Llama が必要です。現在のバージョンにはインストールできません。"
  visualizations:
    manual: visualizations
    shots:
      - name: effect-tunnel
        caption: トンネル
      - name: effect-kaleidoscope
        caption: 万華鏡
      - name: effect-plasma
        caption: プラズマ
      - name: effect-spiral
        caption: らせん
      - name: effect-flames
        caption: 炎
      - name: effect-stars
        caption: 星
      - name: effect-ripples
        caption: 波紋
      - name: effect-sun
        caption: 太陽
  radios:
    manual: radios
    shots:
      - name: radios
        caption: 人気の高いラジオ
  sound-effects:
    manual: plugins#sound-effects
    shots:
      - name: preferences-effects
        caption: 設定のエフェクト
  midi:
    manual: plugins#midi
    description: 音源の楽器で音符を演奏します。システムの音源か、設定で選んだ .sf2 ファイルを使います。
  modules:
    manual: plugins#formats
    description: トラッカーの音楽を再生します。サンプル音と、それを鳴らす音符でできた音楽です。ファイル情報にはサンプル音の名前が表示されます。多くの作者が、そこにメッセージを書いていました。
    shots:
      - name: module-info
        caption: モジュールと、そのサンプル音の名前
  speex:
    manual: plugins#formats
    description: 音声用に作られ、のちに Opus に置き換えられた形式を再生します。古い録音やラジオに使われています。
---
使う人の少ない機能は、プレーヤーには入っていません。必要なときに、数百キロバイトで追加できます。「インストール」をクリックすると Power Llama が開き、プラグインをすぐに追加します。再起動は要りません。

プラグインは、プレーヤーの[設定](/manual/plugins)にもあります。更新もそこで行われます。

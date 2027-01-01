---
title: 插件
layout: plugins
menu_weight: 30
description: Power Llama 的官方插件，点击一下即可安装。
more:
  # To remove once this version is out.
  llamas:
    text: "需要 1.0.0-beta1 之后的 Power Llama 版本：当前版本无法安装。"
  visualizations:
    manual: visualizations
    shots:
      - name: effect-tunnel
        caption: 隧道
      - name: effect-kaleidoscope
        caption: 万花筒
      - name: effect-plasma
        caption: 等离子
      - name: effect-spiral
        caption: 螺旋
      - name: effect-flames
        caption: 火焰
      - name: effect-stars
        caption: 星星
      - name: effect-ripples
        caption: 涟漪
      - name: effect-sun
        caption: 太阳
  radios:
    manual: radios
    shots:
      - name: radios
        caption: 最受欢迎的电台
  sound-effects:
    manual: plugins#sound-effects
    shots:
      - name: preferences-effects
        caption: 首选项中的效果
  midi:
    description: 用音色库中的乐器演奏音符。音色库可以是系统自带的，也可以是在首选项中选择的 .sf2 文件。
    manual: plugins#midi
  modules:
    description: 播放 tracker 音乐：其中包含声音，以及演奏这些声音的音符。文件信息会显示各个声音的名称，许多作者在那里留了言。
    manual: plugins#formats
    shots:
      - name: module-info
        caption: 一个模块及其声音的名称
  speex:
    description: 播放一种专为语音设计、后来被 Opus 取代的格式，适用于旧录音和一些电台。
    manual: plugins#formats
---
只有少数人需要的功能不在播放器里，需要时再装，只有几百 KB。点击“安装”会打开 Power Llama，插件随即装好，无需重启。

您也可以在播放器的[首选项](/manual/plugins)中找到这些插件，播放器会负责更新它们。

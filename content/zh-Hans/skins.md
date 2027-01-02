---
title: 皮肤和主题
linkTitle: 皮肤
layout: skins
menu_weight: 40
description: Power Llama 的官方皮肤和主题，点击一下即可安装。
skins:
  - id: default
    name: Power Llama
    shot: player
    text: 您最先看到的就是它。紫色金属、琥珀色显示屏，角落里还有一只大羊驼。其他皮肤缺少的部分，也由它来补上。
  - id: llamelody
    name: Llamelody
    shot: llamelody
    file: llamelody/llamelody.wsz
    text: 窗口披上了吉祥物的红色斗篷，滑块则是斗篷上的绒球。她在角落里笑个不停，我们至今也不知道她在笑什么。
  - id: llamelody-98
    name: Llamelody 98
    shot: llamelody-98
    file: llamelody-98/llamelody-98.wsz
    text: 还是那只大羊驼，换成了九十年代的皮肤风格。她的照片铺满背景，颜色不多，配上镀铬质感和亮绿色的显示屏。
after: |
  ## 任何经典皮肤

  Power Llama 也能加载经典 Winamp 皮肤（`.wsz`），这样的皮肤有成千上万款，都是爱好者制作的。把皮肤拖到窗口上，或者从菜单中打开，具体方法见[手册](/manual/skins)。不支持现代皮肤（`.wal`）。
modern: |
  一个可以调整大小的窗口，带有封面和自己的主题（`.poncho` 文件）。皮肤只用于经典视图。
themes:
  - id: dark
    name: 深色
    shot: modern
    text: 您最先看到的就是它。默认皮肤的配色，但没有像素风格。
  - id: light
    name: 浅色
    shot: modern-light
    file: modern/light/light.poncho
    text: 适合喜欢浅色背景配深色文字的人。
  - id: modern-llamelody
    name: Llamelody
    shot: modern-llamelody
    file: modern/llamelody/llamelody.poncho
    text: 还是她的斗篷。编织带成了播放位置的滑块，搭扣成了主按钮，流苏成了窗口的边缘。
make: |
  ## 制作自己的主题 {#make}

  制作现代主题，一张图片就够了；用一个文本文件，还可以改变其余的一切。经典皮肤则要逐个像素地绘制。手册介绍了[这三种方法](/manual/themes)，并附有示例。
---
点击“安装”会打开 Power Llama，并立即换上皮肤。

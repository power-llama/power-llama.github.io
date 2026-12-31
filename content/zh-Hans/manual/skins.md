---
title: 皮肤
weight: 70
description: 安装、浏览和制作皮肤。
---
Power Llama 可加载经典 Winamp 皮肤（`.wsz`）。不支持现代皮肤（`.wal`）。

## 安装皮肤 {#install}

- 在[我们的皮肤页面](/skins)点击**安装**；
- 或者把 `.wsz` 文件拖到主窗口；
- 或者在菜单中选择**皮肤**，再选择**加载皮肤...**；
- 或者在文件管理器中用 Power Llama 打开文件。这种方法在 macOS 上暂时不可用。

播放器会把皮肤复制到自己的皮肤文件夹，并列在菜单中。[The Winamp Skin Museum](https://skins.webamp.org) 有成千上万款皮肤。

## 选择皮肤 {#browse}

按 `Alt+S` 可打开皮肤浏览器。在列表中移动时，播放器会随之换上每款皮肤。

![皮肤浏览器](skin-browser)

**每播放一个文件就随机更换皮肤**，适合拿不定主意的人。

## 太小了？ {#size}

这些皮肤是为当年较小的屏幕设计的。按 `Ctrl+D` 可放大到双倍大小。

## 制作皮肤 {#make}

皮肤是一个包含位图的 zip 文件，文件名以 `.wsz` 结尾。如果想从默认皮肤的位图开始，请先获取[源代码](https://github.com/power-llama/power-llama)，然后运行：

```bash
cargo run --example export_skin -- my-skin
```

皮肤中缺少的部分，会使用默认皮肤的。

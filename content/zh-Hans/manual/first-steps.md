---
title: 入门
weight: 10
description: 安装播放器，放点音乐。
---
## 安装 {#install}

[下载](/download)适合您系统的文件，然后打开。程序没有签名，所以 Windows 和 macOS 第一次会要求您确认，具体方法见同一页面。

启动时，一只大羊驼会唱上一小会儿。与此同时，播放器会检查更新。

## 播放音乐 {#play}

程序会打开三个窗口：主窗口、均衡器和播放列表。

![主窗口、均衡器和播放列表](player)

要播放音乐，用下面任意一种方法都可以：

- 把文件或文件夹拖到主窗口：它们会替换播放列表；
- 把它们拖到播放列表：它们会添加到您放下的位置（在 Wayland 上则添加到末尾）；
- 按 `L` 选择文件，按 `Shift+L` 选择文件夹，按 `Ctrl+L` 输入网址；
- 在文件管理器中用 Power Llama 打开音频文件。在 macOS 上，暂时还不能从访达打开文件：请拖放文件，或使用菜单。

下次启动时，播放列表还在。

## 菜单 {#menu}

几乎所有功能都在菜单里。点击主窗口左上角的按钮、点击右键，或按 `Alt+F`，都能打开菜单。

![菜单](menu)

安装插件后，菜单中会多出一些项目，例如[电台](/manual/radios)。

## 支持的格式 {#formats}

| | |
| --- | --- |
| 音频文件 | MP3、MP2、MP1、FLAC、AAC、ALAC、Vorbis、Opus、WAV 和 AIFF |
| 安装[插件](/manual/plugins)后 | tracker 模块（MOD、S3M、XM、IT）、MIDI 和 Speex |
| 播放列表 | M3U、M3U8 和 PLS |
| 来自互联网 | MP3、AAC、Vorbis 和 Opus，通过 `http` 或 `https` |

如果文件需要插件，播放器会提示您下载。

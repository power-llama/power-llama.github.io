---
title: 语言、更新和文件
weight: 110
description: 常规首选项，以及各种文件的保存位置。
---
按 `Ctrl+P` 可打开首选项。左侧是页面的树状列表，可以用方向键浏览。

![首选项](preferences)

## 语言 {#languages}

Power Llama 支持英语、法语、德语、西班牙语、日语和简体中文，并会使用您系统的语言。程序会在首次启动时，以及您选择其他语言时下载翻译。之后，它会在启动时更新翻译。

要把程序翻译成您的语言，请点击**添加语言...**。这会打开一个文件夹，所有文本都在 `en.ftl` 中。把这个文件复制为 `it.ftl`（换成您的语言代码），翻译后在列表中选择该语言。没有翻译的文本会显示为英语。

欢迎把您的翻译分享到 [power-llama/i18n](https://github.com/power-llama/i18n)，让大家都能用上。

## 更新 {#updates}

启动时，启动画面会查找新版本，检查、安装并启动它。您可以关闭**自动更新程序**；点击**检查更新...**，则会立即查找新版本。

从 1.0.0-beta1 版起，开启**同时接收测试版（Beta 版和候选版）**可以提前安装下一个版本来试用。默认关闭。已经是测试版的播放器会一直接收后续测试版，直到正式版。有测试版时，可在[下载页面](/download)上找到。

在 macOS 上，播放器只有放在“应用程序”文件夹中才能自动更新。在 Windows 上，它必须放在您有写入权限的文件夹中。

## 它会访问哪些网络内容 {#internet}

| 内容 | 来源 |
| --- | --- |
| 更新、语言和插件 | GitHub。请求中不包含任何关于您的信息 |
| 您搜索的电台 | Radio Browser，仅在安装了插件且其窗口打开时 |
| 您播放的电台和文件 | 它们各自的服务器 |

没有账号，没有广告，也没有统计。

## 文件的位置 {#files}

| 系统 | 文件夹 |
| --- | --- |
| Linux | 设置在 `~/.config/power-llama`，其余在 `~/.local/share/power-llama` |
| Windows | `%APPDATA%\power-llama` |
| macOS | `~/Library/Application Support/power-llama` |

其中有设置、播放列表、书签（`bookmarks.m3u8`，其他播放器也能读取）、皮肤、插件和语言。

在 Linux 上，AppImage 还会在 `~/.local/share` 中写入三个文件，以便显示在应用程序菜单中：

- `applications/power-llama.desktop`
- `icons/hicolor/scalable/apps/power-llama.svg`
- `mime/packages/power-llama.xml`

要卸载 Power Llama，请删除程序以及这些文件和文件夹。

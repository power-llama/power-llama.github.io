---
title: 遇到问题时
weight: 130
description: 常见问题，以及如何报告问题。
---
## 程序打不开 {#start}

- **Linux**：用 `chmod +x power-llama-*.AppImage` 允许文件运行。
- **Windows** 和 **macOS**：第一次打开时，系统会要求您确认。具体步骤见[下载页面](/download)。
- **Windows**：Power Llama 需要支持 OpenGL 的显卡驱动。

## 没有声音 {#sound}

先检查音量，再查看菜单中的**输出设备**。如果声音从错误的设备播放，请在那里选择另一个。

## 文件无法播放 {#file}

标题会说明原因。如果该格式需要插件，而您选择了**以后再说**，请在首选项的**插件**页面安装它。

关于 MIDI，请看[音色库](/manual/plugins#midi)。

## 找不到窗口 {#windows}

`Alt+W`、`Alt+G` 和 `Alt+E` 可分别重新显示主窗口、均衡器和播放列表。如果窗口所在的屏幕被拔掉，窗口会自动回来，但在 Wayland 上不会。

如果整个播放器都隐藏了，请点击它在通知区域的图标，或再次启动 Power Llama：已经打开的那个会显示到最前面。

## 皮肤显示不正常 {#skin}

请告诉我们是哪一款：我们希望每款皮肤都显示正确。

## 其他问题 {#report}

请[在 GitHub 上报告](https://github.com/power-llama/power-llama/issues)，并注明您的系统，以及“关于 Power Llama”窗口中显示的版本：

![关于 Power Llama](about)

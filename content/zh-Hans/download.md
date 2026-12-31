---
title: 下载
layout: download
menu_weight: 50
description: 适用于 Linux、Windows 和 macOS 的 Power Llama。
systems:
  - id: linux
    name: Linux
    needs: 适用于大多数发行版。整个程序就是这一个 AppImage 文件。
    files:
      - { file: linux-x86_64.AppImage, label: 下载 Linux 版, kind: AppImage }
      - { file: linux-aarch64.AppImage, label: 适用于 ARM 处理器（aarch64） }
  - id: windows
    name: Windows
    needs: 需要 64 位系统，以及支持 OpenGL 的显卡驱动。整个程序就是这一个文件。
    files:
      - { file: windows-x86_64.exe, label: 下载 Windows 版, kind: .exe }
  - id: macos
    name: macOS
    needs: 适用于搭载 Apple 处理器（M1 及更新型号）的 Mac；其他 Mac 请选择另一个文件。
    files:
      - { file: macos-aarch64.zip, label: 下载 macOS 版, kind: .zip }
      - { file: macos-x86_64.zip, label: 适用于搭载 Intel 处理器的 Mac }
---
这些程序没有签名：证书要花钱，而 Power Llama 是免费的。系统可能会问您是否信任它。请只接受从这里或 [GitHub 发布页面](https://github.com/power-llama/power-llama/releases)下载的文件。

之后，Power Llama 会自动更新。

## Linux {#linux-first}

先允许文件运行，再打开它。也可以在文件管理器的文件属性中设置。

```bash
chmod +x power-llama-*.AppImage
```

播放器会自动添加到应用程序菜单。

## Windows {#windows-first}

把文件放到您自己的文件夹中，这样播放器才能自动更新。然后：

1. 如果浏览器拦截了下载，请选择保留文件。
2. 打开文件。Windows 会显示“Windows 已保护你的电脑”。
3. 点击**更多信息**，再点击**仍要运行**。

如果开启了智能应用控制，Windows 11 会阻止未签名的程序，而且没有单独放行某个程序的按钮。

## macOS {#macos-first}

打开压缩包，把 `Power Llama` 移到“应用程序”文件夹。然后：

1. 打开 `Power Llama`。macOS 不认识它的开发者，因此会拒绝打开：请关闭这条提示，不要把应用程序移到废纸篓。
2. 打开**系统设置**，进入**隐私与安全性**，向下滚动到**安全性**。
3. 点击应用程序名称旁边的**仍要打开**。这个按钮在第 1 步之后大约保留一小时。
4. 确认打开。如果 macOS 要求输入密码，请输入。

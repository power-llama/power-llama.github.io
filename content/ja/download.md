---
title: ダウンロード
layout: download
menu_weight: 50
description: Linux、Windows、macOS 用の Power Llama。
systems:
  - id: linux
    name: Linux
    needs: ほとんどのディストリビューションで動きます。必要なものはすべて AppImage に入っています。
    files:
      - { file: linux-x86_64.AppImage, label: Linux 用をダウンロード, kind: AppImage }
      - { file: linux-aarch64.AppImage, label: ARM プロセッサ用（aarch64） }
  - id: windows
    name: Windows
    needs: 64 ビット版と、OpenGL に対応したグラフィックドライバーが必要です。必要なものはすべてこのファイルに入っています。
    files:
      - { file: windows-x86_64.exe, label: Windows 用をダウンロード, kind: .exe }
  - id: macos
    name: macOS
    needs: Apple 製プロセッサ（M1 以降）の Mac 用です。Intel の Mac には、もう一方のファイルを選んでください。
    files:
      - { file: macos-aarch64.zip, label: macOS 用をダウンロード, kind: .zip }
      - { file: macos-x86_64.zip, label: Intel プロセッサの Mac 用 }
---
プログラムには署名がありません。証明書は無料ではなく、Power Llama は無料だからです。そのため、信頼できるプログラムかどうかをシステムが確認することがあります。このページか [GitHub のリリース](https://github.com/power-llama/power-llama/releases)から入手したファイルだけを許可してください。

その後は、Power Llama が自分で更新します。

## Linux {#linux-first}

ファイルに実行を許可してから開きます。ファイルマネージャーでも、ファイルのプロパティから許可できます。

```bash
chmod +x power-llama-*.AppImage
```

プレーヤーは、自分でアプリケーションメニューに加わります。

## Windows {#windows-first}

自分のフォルダーにファイルを置きます。プレーヤーが自分を更新できる場所にするためです。次に、

1. ブラウザーがダウンロードを止めたら、ファイルの保存を選びます。
2. ファイルを開きます。「Windows によって PC が保護されました」と表示されます。
3. **詳細情報**をクリックし、**実行**をクリックします。

スマート アプリ コントロールがオンの場合、Windows 11 は署名のないプログラムをブロックします。1 つだけ許可するボタンはありません。

## macOS {#macos-first}

アーカイブを開き、`Power Llama` をアプリケーションフォルダに移動します。次に、

1. `Power Llama` を開きます。開発元を確認できないため、macOS は開くのを拒否します。アプリケーションをゴミ箱に入れずに、このメッセージを閉じてください。
2. **システム設定**を開き、**プライバシーとセキュリティ**を選んで、**セキュリティ**までスクロールします。
3. アプリケーション名の横にある**このまま開く**をクリックします。このボタンは、手順 1 のあと 1 時間ほど表示されます。
4. 確認します。macOS がパスワードを求めたら、入力してください。

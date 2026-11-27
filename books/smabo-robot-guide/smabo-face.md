---
title: "smaboの顔"
---

スマホ画面に表示される smabo の顔をカスタマイズし、表情の変更やコントローラーでの視線操作を行います。

※ この章は、[smabo のサイト](https://smabo-smartphone-robot.github.io/guides/smabo_face/)と同じ内容です。

## ロードマップ

本ページは、以下ロードマップ「smaboの顔」のガイドページです。

また、本ページは「smabo-app」のガイドを実施している前提で話を進めます。

![smabo 製作ガイドのロードマップ図（smaboの顔 をハイライト）](/images/smabo/smabo_face-rmap-0.png =400x)

## 概要

本ページでは「smaboの顔機能」について解説します。

具体的には、以下の内容を実施します。

- smabo-webから、smaboの表情を変更
![](/images/smabo/eye_change.gif)

- smabo-webから、smaboの目をコントロール
![](/images/smabo/eye_control_manual.gif)

![smabo システム構成図（smaboの顔 をハイライト）](/images/smabo/smabo_face-sys-1.png)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | smabo-appをインストールしたスマートフォン |

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## 動作手順

### 起動手順

「[こちらの起動手順](https://smabo-smartphone-robot.github.io/guides/startup/)」の内容を実行してください。

その後、smabo-webの「Face」タブを開いてください。

### smaboの顔のカスタマイズ

smaboの顔は、「Face Settings」から設定を変更できます。

![smabo-appの「Face Settings」ボタン](/images/smabo/app_face_settings_button.png)

設定では「目の大きさ」「目の種類」「背景色の変更」などができます。

![smabo-appの顔の設定画面（目の種類・背景色など）](/images/smabo/app_face_settings.png)

### smaboの表情の変更

smabo-webの「Face」タブの「Expression」で表情の名前（smabo-appのFace settingsで付けた名前）を入力して「Set」をクリックするか、表情名のボタンをクリックすると、smaboの目の種類が変化します。名前の大文字・小文字は区別しません。

![](/images/smabo/eye_change.gif)

### smaboの目をコントローラーで動かす

smaboの目はデフォルトでは、ランダムに動きますが、モードを「Follow」に変更すると、外部からの通信により自由に動かすことができます。

![smabo-appの顔のモードを「Follow」に設定](/images/smabo/app_eye_follow_mode.png)

例えば、smabo-webの「Face」タブの「Gaze control」でコントローラを操作すると、それに合わせて目が動くことが確認できます。

![](/images/smabo/eye_control_manual.gif)

## 次回

次回は、以下ロードマップの

- [ベースパーツの作成](https://smabo-smartphone-robot.github.io/guides/base/)

について解説します。

![smabo 製作ガイドのロードマップ図（次回：ベースパーツの作成 をハイライト）](/images/smabo/smabo_face-rmap-2.png =400x)

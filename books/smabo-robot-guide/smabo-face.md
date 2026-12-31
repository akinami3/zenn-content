---
title: "smaboの顔', smaboの顔"
---

## 概要

:::message
本ページは「[smabo-web](./smabo-web)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smaboの顔機能」について解説します。

具体的には、以下の内容を実施します。

- smabo-webから、smaboの表情を変更
![](/images/smabo/eye-change.gif)

- smabo-webから、smaboの目をコントロール
![](/images/smabo/eye-control-manual.gif)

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

:::message
**スマホ、PC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**
:::

#### smabo-appの起動

スマホでsmabo-appを起動します。

#### smabo-webを開く

PCなどのブラウザから、以下のアドレスにアクセスしてください。

```
http://smabo-app.local:9090/
```

### smabo-appから直接開く

smabo-webは、smabo-appの「smabo-webを開く」ボタンからも開くことが可能です。

![smabo-appの設定画面の「smabo-webを開く」ボタン](/images/smabo/app-open-web.png)

:::message
smabo-appは、バックグラウンド動作に対応していませんが、「smabo-webを開く」ボタン経由で開いた場合は、smabo-app上でsmabo-webを開くことになるため、通信状態は維持されます。
:::

#### smabo-app <-> smabo-webの接続確認

smabo-webアクセス時に、右下に「smabo-app に接続中」と表示されればOKです。

![smabo-web右下の接続表示](/images/smabo/web-app-connected.png)
<br>

その後、smabo-webの「顔」タブを開いてください。

### smaboの顔のカスタマイズ

smaboの顔は、「顔の設定」から設定を変更できます。

![smabo-appの「顔の設定」ボタン](/images/smabo/app-face-settings-button.png)
<br>

設定では「目の大きさ」「目の種類」「背景色の変更」などができます。

![smabo-appの顔の設定画面（目の種類・背景色など）](/images/smabo/app-face-settings.png)

### smaboの表情の変更

smabo-webの「顔」タブの「表情」で表情名を入力し「設定」をクリックすると、smaboの表情が変化します。

![](/images/smabo/eye-change.gif)

### smaboの目をコントローラーで動かす

smaboの目はデフォルトでは、ランダムに動きますが、モードを「追従」に変更すると、外部からの通信により自由に動かすことができます。

![smabo-appの顔のモードを「追従」に設定](/images/smabo/app-eye-follow-mode.png)
<br>

例えば、smabo-webの「顔」タブの「視線の操作」でコントローラを操作すると、それに合わせて目が動くことが確認できます。

![](/images/smabo/eye-control-manual.gif)

---
title: "📲 スマホのセンサー"
---

## 概要

:::message
本ページは「[smabo-web](./smabo-web)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smaboのセンサー」について解説します。

具体的には、以下の内容を実施します。
- スマホのセンサデータ（画像、IMU、GPS）をsmabo-webで可視化
![](/images/smabo/smabo-web-sensor.gif)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | smabo-appをインストール済みのスマホ |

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

最初に、スマホでsmabo-appを起動します。

smabo-appは、smaboの各コンポーネントがつなぐサーバーも兼ねています。smabo-appを起動すると、サーバーも一緒に起動します。

#### smabo-webを開く

smabo-webは、smabo-appが配っています。PCのブラウザから、以下のアドレスにアクセスしてください。

```
http://smabo-app.local:9090/
```

:::message
**開けなかった場合**

smabo-appの設定画面の「接続」に、smabo-webのアドレス（スマホのIPアドレスを使ったもの）が表示されます。`smabo-app.local`で開けない場合は、こちらのアドレスを使ってください。
:::

#### smabo-app <-> smabo-webの接続

smabo-webアクセス時に、右下に「smabo-app に接続中」と表示されればOKです。

![smabo-web右下の接続表示](/images/smabo/web_app_connected.png)
<br>

その後、smabo-webの「センサー（Sensors）」タブを開いてください。

### 各種センサーの状態を可視化

smaboの各種センサのON/OFFは左下のボタンで設定できます。

![smabo-app左下のセンサーON/OFFボタン](/images/smabo/app_sensor_toggle.png)
<br>

センサをONにした状態で、smabo-webの「センサー（Sensors）」タブを確認すると、各種センサの情報を可視化できます。

![smabo-webで可視化したスマホのセンサー情報](/images/smabo/app_sensor_web.png)

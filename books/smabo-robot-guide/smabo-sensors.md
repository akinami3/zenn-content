---
title: "📲 スマホのセンサー"
---

スマホのマイク・カメラ・IMU・GPS を smabo のセンサーとして smabo-web で可視化します。

## ロードマップ

本ページは、以下ロードマップ「スマホのセンサー」のガイドページです。

また、本ページは「smabo-app」のガイドを実施している前提で話を進めます。

![smabo 製作ガイドのロードマップ図（スマホのセンサー をハイライト）](/images/smabo/smabo_sensors-rmap-0.png =400x)

## 概要

本ページでは「smaboのセンサー」について解説します。

具体的には、以下の内容を実施します。
- スマホのセンサデータ（画像、IMU、GPS）をsmabo-webで可視化
![](/images/smabo/smabo-web-sensor.gif)

![smabo システム構成図（スマホのセンサー をハイライト）](/images/smabo/smabo_sensors-sys-1.png)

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

**スマホ、PC、SBC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。**

#### smabo-brainの起動

最初に、PC/SBCからsmabo-brainを起動します。

```bash
cd ~/smabo-brain
```

```bash
python3 -m brain
```

#### smabo-webの起動

次に、PCからsmabo-webを起動します。

```bash
cd ~/smabo-web
```
```bash
npm run dev
```

この状態で、ブラウザから`http://localhost:5173`にアクセスしてください。

#### smabo-brain <-> smabo-webの接続

smabo-webアクセス時に、右下に「Brain connected」と表示されればOKです。

![smabo-web右下の「Brain connected」表示](/images/smabo/web_brain_connected.png)

#### smabo-appの接続

smabo-appを起動し、しばらくして「Brain connected」と表示されればOKです。

![smabo-appの「Brain connected」表示](/images/smabo/app_brain_connected.png)

その後、smabo-webの「Sensors」タブを開いてください。

### 各種センサーの状態を可視化

smaboの各種センサのON/OFFは左下のボタンで設定できます。

![smabo-app左下のセンサーON/OFFボタン](/images/smabo/app_sensor_toggle.png)

センサをONにした状態で、smabo-webの「Sensors」タブを確認すると、各種センサの情報を可視化できます。

![smabo-webで可視化したスマホのセンサー情報](/images/smabo/app_sensor_web.png)

## 次回

次回は、以下ロードマップの

- [ベースパーツの作成](./base)

について解説します。

![smabo 製作ガイドのロードマップ図（次回：ベースパーツの作成 をハイライト）](/images/smabo/smabo_sensors-rmap-2.png =400x)

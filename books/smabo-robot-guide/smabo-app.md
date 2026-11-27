---
title: "📱 smabo-app"
---

smaboの「顔」とセンサを担う smabo-app をスマホにインストールし、接続・顔設定・センサ可視化・音声認識・発話・視線操作を確認します。

## ロードマップ

本ページは、以下ロードマップ「smabo-app」のガイドページです。

また、本ページは「[smabo-web](./smabo-web)」のガイドを実施している前提で話を進めます。

![smabo 製作ガイドのロードマップ図（smabo-app をハイライト）](/images/smabo/smabo-app-rmap-0.png =400x)

## 概要

本ページでは「smabo-app」のセットアップ手順について解説します。

smabo-appはsmaboの中で

- smaboの顔
- smaboのセンサー（スマホのセンサーを使用）

の役割を担います。

![smabo システム構成図（smabo-app をハイライト）](/images/smabo/smabo-app-sys-1.png)

## 必要パーツ

本機能の実装に必要なパーツを以下に記載します。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| スマートフォン | - | お手持ちのスマートフォン |

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## smabo-appのセットアップ

### smabo-appのインストール

スマホにsmabo-appをインストールします。

なお、ここではandroidの手順のみを記載します。

> iOSの場合、flutterのインストールなどが必要になり、少し手順が多くなるため、詳しくは[smabo-appのリポジトリ](https://github.com/smabo-smartphone-robot/smabo-app)のREADMEを確認してください。
>
> また、iOSの場合、アプリのインストールに、macOSのPCが必要です。

スマホから[smabo-appのReleaseページ](https://github.com/smabo-smartphone-robot/smabo-app/releases)にアクセスします。

いくつかあるバージョンの中で、一番最新バージョンのapkファイルをダウンロードしてください。

ダウンロードしたapkファイルを実行するとsmabo-appがインストールされます。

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

各種プログラムの起動、通信が確認できればOKです。

## 次回

次回は、以下ロードマップの

- [smaboの顔](./smabo-face)
- [スマホのセンサー](./smabo-sensors)
- [音声処理](./audioproc)
- [画像処理](./imgproc)
- [ベースパーツの作成](./base)

について解説します。

![smabo 製作ガイドのロードマップ図（次回：顔・スマホセンサ・音声処理・画像処理・ベースパーツの作成 を順番にハイライト）](/images/smabo/smabo-app-rmap-2.png =400x)

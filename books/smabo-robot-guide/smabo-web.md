---
title: "smabo-web"
---

設定変更・手動制御・センサ可視化を行うブラウザツール「smabo-web」をセットアップします。

※ この章は、[smabo のサイト](https://smabo-smartphone-robot.github.io/guides/smabo-web/)と同じ内容です。

## ロードマップ

本ページは、以下ロードマップ「smabo-web」のガイドページです。

また、本ページは「[smabo-brain](https://smabo-smartphone-robot.github.io/guides/smabo-brain/)」のガイドを実施している前提で話を進めます。

![smabo 製作ガイドのロードマップ図（smabo-web をハイライト）](/images/smabo/smabo-web-rmap-0.png =400x)

## 概要

本ページでは「smabo-web」のセットアップ手順について解説します。

smabo-webはsmaboの中で

- smaboの設定の変更、手動操作、センサの可視化などの補助的ツール

の役割を担います。

![smabo システム構成図（smabo-web をハイライト）](/images/smabo/smabo-web-sys-1.png)

## 必要パーツ

今回、必要なパーツはありません。

## パーツの印刷

今回、印刷するパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## smabo-webのセットアップ

### smabo-webのクローン

以下コマンドでsmabo-webリポジトリをクローンします。

```bash
# ホームディレクトリへ移動
cd ~ 
```

```bash
# smabo-webリポジトリのクローン
git clone https://github.com/smabo-smartphone-robot/smabo-web
```

### パッケージのインストール

各種プログラムの実行に必要なパッケージをインストールします。

```bash
cd ~/smabo-web
```

```bash
npm install
```

## 動作手順

### 起動手順

「[こちらの起動手順](https://smabo-smartphone-robot.github.io/guides/startup/)」の内容を実行してください。

各種プログラムの起動、通信が確認できればOKです。

## 次回

次回は、以下ロードマップの

- [smabo-app](https://smabo-smartphone-robot.github.io/guides/smabo-app/)

について解説します。

![smabo 製作ガイドのロードマップ図（次回：smabo-app をハイライト）](/images/smabo/smabo-web-rmap-2.png =400x)

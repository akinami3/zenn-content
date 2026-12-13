---
title: "🤖 smabo-ros（セットアップ・概要）"
---

## 概要

:::message
本ページは「[smabo-esp32](./smabo-esp32)」のガイドを実施している前提で話を進めます。
:::

本ページでは「smabo-ros」のセットアップ手順について解説します。

smabo-rosはsmaboの中で

- smaboのセンサ値や制御値をROS 2通信として扱う

役割を担います。

ROS 2通信を使うことで、以降のガイドで登場する「ナビゲーション」や「動作計画」で使用するライブラリ（Nav2やMoveIt2など）を利用することができます。

なお、smabo-rosはPCにてセットアップします。

smabo-rosの中は、下図のようになっています。

![smabo-ros の内部（smabo-app・smabo-esp32・smabo-web から来るデータを ROS 2 に変換し、ROS 2 ノードと Nav2・MoveIt2 などの ROS 2 のツールが ROS 2 で通信する）](/images/smabo/smabo-ros-sys-2_v4.png)

![smabo システム構成図（smabo-ros は smabo-app のサーバーにつなぎ、smabo-web の Navigation・Motion Plan タブとは直接やり取りする）](/images/smabo/smabo-ros-sys-1_v4.png)

## 必要パーツ

必要なパーツはありません。

## パーツの印刷

今回、新たに追加されるパーツはありません。

## 組み立て手順

今回、組み立てはありません。

## 配線

今回、配線はありません。

## 完成形

今回、完成形の変更はありません。

## 環境の構築

smabo-rosの環境構築手順を以下に示します。

### Dockerのインストール

smabo-rosはDockerで動かすため、PCにDockerをインストールしてください。

- Windows
  - WSLに[Docker Engine (ubuntu)](https://docs.docker.com/engine/install/ubuntu/) をインストールします。
  - インストールが完了したら、sudoなしでDockerを使えるようにします。
    - [参考：Dockerコマンドをsudoなしで実行する方法](https://qiita.com/DQNEO/items/da5df074c48b012152ee)
- Mac
  - [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/) をインストールします。
- Linux（Ubuntu など）
  - [Docker Engine](https://docs.docker.com/engine/install/)をインストールします。
    - 使用するLinuxディストリビューションに応じて、インストール手順が異なります。
  - インストールが完了したら、sudoなしでDockerを使えるようにします。
    - [参考：Dockerコマンドをsudoなしで実行する方法](https://qiita.com/DQNEO/items/da5df074c48b012152ee)

### smabo-rosのクローン

以下コマンドでsmabo-rosリポジトリをクローンします。

```bash
# ホームディレクトリへ移動
cd ~
```

```bash
# smabo-rosリポジトリのクローン
git clone https://github.com/smabo-smartphone-robot/smabo-ros
```

### Docker Imageのビルド

以下コマンドで、Docker Imageをビルドします。  
※ 初回はビルドに時間がかかります（数十分程度）。

```bash
cd ~/smabo-ros
```

```bash
docker compose build
```

エラーが出ずに完了すればOKです。

:::message
**プログラムを更新したとき**

smabo-rosを更新したときは、もう一度`docker compose build`を実行してください。
:::

## 動作手順

以下手順で、動作の確認を行います。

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

![smabo-appの設定画面の「smabo-webを開く」ボタン](/images/smabo/app_open_web.png)

:::message
smabo-appは、バックグラウンド動作に対応していませんが、「smabo-webを開く」ボタン経由で開いた場合は、smabo-app上でsmabo-webを開くことになるため、通信状態は維持されます。
:::

#### smabo-app <-> smabo-webの接続確認

smabo-webアクセス時に、右下に「smabo-app に接続中」と表示されればOKです。

![smabo-web右下の接続表示](/images/smabo/web_app_connected.png)

#### smabo-app <-> esp32の接続確認

smabo-appの画面上部に「ESP32 接続中」と表示されればOKです。

![smabo-appの画面上部の「ESP32 接続中」表示](/images/smabo/app_esp32_connected.png)

#### smabo-rosの起動

PCからsmabo-rosを起動します。

```bash
cd ~/smabo-ros
```

```bash
docker compose run --rm smabo-ros ros2 launch smabo_bringup bringup.launch.py hub_url:=ws://smabo-app.local:9090/
```

#### 外部端末（smabo-ros）<->smabo-webの接続確認

smabo-webの「接続の確認」を開き、「smabo-web ↔ 外部端末」の「接続」を押します。「外部端末に接続中」と表示されればOKです。

![smabo-webの「接続の確認」の「smabo-web ↔ 外部端末」で、外部端末に接続中と表示された状態](/images/smabo/web_ext_connected.png)
<br>

Mac（Docker Desktop）では、コンテナから`smabo-ros.local`を出せないため、PCで以下も実行しておきます。

```bash
~/smabo-ros/tools/announce_mdns.sh
```

各種プログラムの起動、通信が確認できればOKです。

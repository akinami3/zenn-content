---
title: "📐 動作計画"
---

## 概要

:::message
本ページは「[ロボットアーム](./arm)」「[smabo-ros](./smabo-ros)」のガイドを実施している前提で話を進めます。
:::

本ページでは「動作計画」機能の実装について解説します。

具体的には、以下の内容を実施します。

- 動作計画の実施
  ![](/images/smabo/plan_real.gif)

## 必要パーツ

新たに必要なパーツはありません。

## パーツの印刷

今回、新たに追加されるパーツはありません。

## 組み立て手順

今回、新たな組み立てはありません。  
「[ロボットアーム](./arm)」で組み立てたものをそのまま使います。

## 配線

今回、新たな配線はありません。  
「[ロボットアーム](./arm)」の配線のまま使います。

## 完成形

今回作成したロボットの完成形は下図のようになります。

※ 新たに配線はしていないため、「[ロボットアーム](./arm)」の時と同じになります。

![ロボットアームを取り付けたsmaboの完成形](/images/smabo/arm_complete.webp)

## 動作手順

以下手順で、動作の確認を行います。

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

#### smabo-app <-> esp32の接続

smabo-appの画面上部に「ESP32 接続中」と表示されればOKです。

smabo-webからも確認できます。smabo-webの「設定（Config）」タブにて、「WS (smabo-app↔ESP32)」の右側にある「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからESP32へのWebSocket疎通確認（OK表示）](/images/smabo/esp32_web_ws_ping_v2.png)

:::message
**接続できなかった場合**

上記手順で通信の疎通が失敗した場合は、`config.json`のWiFiの設定を確認してください。もし、間違っている箇所があった場合、修正した後esp32に再書き込みしてください。
:::

#### smabo-web <-> esp32の接続

「設定（Config）」タブの「REST (web↔ESP32)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからESP32へのREST疎通確認（OK表示）](/images/smabo/esp32_web_rest_ping_v2.png)

#### smabo-rosの起動

PCからsmabo-rosを起動します。`hub_url`には、smabo-appのサーバーのアドレスを指定します。

```bash
cd ~/smabo-ros
```

```bash
docker compose run --rm smabo-ros ros2 launch smabo_bringup bringup.launch.py hub_url:=ws://smabo-app.local:9090/
```

起動後、smabo-appの画面上部に「外部のプログラム接続中」と表示されればOKです。

#### smabo-ros <-> smabo-webの接続

smabo-webの「ナビゲーション（Navigation）」タブ・「動作計画（Motion Plan）」タブは、smabo-rosに直接つなぎます。

1. タブ内の「ROS のホスト」に、smabo-rosを動かしているPCのアドレス（例：`192.168.1.10:9090`）を入力します。
2. 「ナビゲーション（Navigation）」タブの「SLAM を開始（Start SLAM）」「ナビゲーションを開始（Start Navigation）」や、「動作計画（Motion Plan）」タブの「Motion Plan を開始（Start Motion Plan）」を押すと、smabo-rosへ自動で接続します。

接続後、インジケーターが緑色になればOKです。

![smabo-webのNavigationタブで、smabo-rosに接続した後の緑色のインジケーター](/images/smabo/web_ros_connected_v2.png)
<br>

次に、smabo-webの「動作計画（Motion Plan）」タブを開いてください。

### サーボ設定

smabo-webの「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、

- 「arm_joint_1」「arm_joint_2」「arm_joint_3」「arm_joint_4」を有効化
- 「mode」を「manual」

に設定してください。

![smabo-webのConfigタブ。「arm_joint_1」〜「arm_joint_4」の有効化と「mode」の「manual」を赤枠で囲んだ画面](/images/smabo/plan_servo_settings.png)

### 動作計画モードの起動

最初に「Motion Plan を開始（Start Motion Plan）」をクリックして、動作計画モードを開始します。

![smabo-webのMotion Planタブ。「Start Motion Plan」ボタンを赤枠で囲んだ画面](/images/smabo/plan_start.png)

### 目標姿勢の指定

ロボットアームを動かしたい姿勢に設定します。

最初に、「計画グループ（Planning group）」で動かすグループを選択します。

ここでは、「arm」を選択してください。

![smabo-webのMotion Planタブ。「Planning group」の「arm」を赤枠で囲んだ画面](/images/smabo/plan_group_arm.png)
<br>

次に、ロボットアームの姿勢を設定します。

arm_joint_1〜3を任意の角度に設定してください。

![smabo-webのMotion Planタブ。arm_joint_1〜3の目標角度のスライダーを赤枠で囲んだ画面](/images/smabo/plan_goal_joints.png)

### 計画と実行

動作計画のプランと実行を行います。

最初に、「計画（Plan）」をクリックすると、ロボットアームが現在姿勢から目標姿勢までに至る動作が計画されます。

![](/images/smabo/plan_web.gif)
<br>

そして、「実行（Execute）」をクリックすると、実際のsmaboのアームがPlanで計画した内容に従って、動作することを確認できます。

※ 下動画では、「計画して実行（Plan & Execute）」ボタンにより、計画と動作を同時に実施しています。

![](/images/smabo/plan_real.gif)

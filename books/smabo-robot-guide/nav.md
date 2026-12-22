---
title: "🗺️ ナビゲーション"
---

## 概要

:::message
本ページは「[エンコーダ付移動ロボット](./encmobile)」「[smabo-ros](./smabo-ros)」のガイドを実施している前提で話を進めます。
:::

本ページでは「ナビゲーション」機能の実装について解説します。

具体的には、以下の内容を実施します。

- SLAMの実施
    ![](/images/smabo/nav_slam_real.gif)
- ナビゲーションの実施
    ![](/images/smabo/nav_goal_real.gif)

## 必要パーツ

「[エンコーダ付移動ロボット](./encmobile)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| LiDAR（LDROBOT LD19） | - | - |
| ブレッドボード-JST-ZHRケーブル(4ピン×1.5mmピッチ シングルコネクタ) | [link](https://www.marutsu.co.jp/GoodsDetail.jsp?salesGoodsCode=2238003) | LD19をESP32に接続するために使用（LD19の付属品としてついてくる場合は不要） | 

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::message
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/lidar/ld19/ld19_base.stl
    ![3DプリントしたLD19の土台パーツld19_base](/images/smabo/nav_print_ld19_base.png)

- smabo-hardware/stl/lidar/ld19/ld19_stopper1.stl
    ![3DプリントしたLD19固定パーツld19_stopper1](/images/smabo/nav_print_ld19_stopper1.png)

- smabo-hardware/stl/lidar/ld19/ld19_stopper2.stl
    ![3DプリントしたLD19固定パーツld19_stopper2](/images/smabo/nav_print_ld19_stopper2.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![ナビゲーション 組み立て手順](/images/smabo/asm_smabo_DG01D-E_ld19.gif)

## 配線

:::message alert
**ブレッドボードの+極について**

SAD101購入時についていた、**+極のジャンプワイヤーは必ず外してください**。
ついたままだと、**ESP32, アクチュエータが破損する**可能性があります。
![ブレッドボード中央のジャンプワイヤーを外す](/images/smabo/mcu_breadboard_remove_jumper.png)
:::

下記表の内容に従って、配線します。

※ 下記表において、「接続先1」と「接続先2」は、両者が回路的に直接繋がっていることを指します。

### 乾電池

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| 乾電池バッテリーボックスの+極 | ブレッドボードの+極の**右側** | 以降、右側を6V電圧として扱うため注意 |
| 乾電池バッテリーボックスの-極 | ブレッドボードの-極 | - |

### ESP32

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| ESP32の3.3V | ブレッドボードの+極の**左側** | 以降、左側を3.3V電圧として扱うため注意 |
| ESP32のGND | ブレッドボードの-極 | - |

### TB6612FNG

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| TB6612FNGのPWMA | config.jsonの`dc/pins/pwma`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 32<br>- config.esp32s3-devkitc1.json：GPIO 4 |
| TB6612FNGのAIN2 | config.jsonの`dc/pins/ain2`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 33<br>- config.esp32s3-devkitc1.json：GPIO 5 |
| TB6612FNGのAIN1 | config.jsonの`dc/pins/ain1`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 25<br>- config.esp32s3-devkitc1.json：GPIO 6 |
| TB6612FNGのSTBY | config.jsonの`dc/pins/stby`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 26<br>- config.esp32s3-devkitc1.json：GPIO 7 |
| TB6612FNGのBIN1 | config.jsonの`dc/pins/bin1`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 27<br>- config.esp32s3-devkitc1.json：GPIO 15 |
| TB6612FNGのBIN2 | config.jsonの`dc/pins/bin2`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 14<br>- config.esp32s3-devkitc1.json：GPIO 16 |
| TB6612FNGのPWMB | config.jsonの`dc/pins/pwmb`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 12<br>- config.esp32s3-devkitc1.json：GPIO 17 |
| TB6612FNGのVM | ブレッドボードの+極の**右側** | モーターの電源（6V） |
| TB6612FNGのVCC | ブレッドボードの+極の**左側** | ロジックの電源（3.3V） |
| TB6612FNGのGND | ブレッドボードの-極 | TB6612FNGには3つGNDピンがありますが、全てブレッドボードの-極に挿してください |

### DG01D-E

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| DG01D-E（左車輪）のG | ブレッドボードの-極 | - |
| DG01D-E（左車輪）のH1 | config.jsonの`encoder/left/b`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 21<br>- config.esp32s3-devkitc1.json：GPIO 42 |
| DG01D-E（左車輪）のH2 | config.jsonの`encoder/left/a`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 19<br>- config.esp32s3-devkitc1.json：GPIO 41 |
| DG01D-E（左車輪）のV | ブレッドボードの+極の**左側** | エンコーダの電源（3.3V）。H1・H2の信号もこの電圧になる |
| DG01D-E（左車輪）のM+ | TB6612FNGのA02 | - |
| DG01D-E（左車輪）のM- | TB6612FNGのA01 | - |
| DG01D-E（右車輪）のG | ブレッドボードの-極 | - |
| DG01D-E（右車輪）のH1 | config.jsonの`encoder/right/a`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 22<br>- config.esp32s3-devkitc1.json：GPIO 2 |
| DG01D-E（右車輪）のH2 | config.jsonの`encoder/right/b`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 23<br>- config.esp32s3-devkitc1.json：GPIO 1 |
| DG01D-E（右車輪）のV | ブレッドボードの+極の**左側** | エンコーダの電源（3.3V）。H1・H2の信号もこの電圧になる |
| DG01D-E（右車輪）のM+ | TB6612FNGのB02 | - |
| DG01D-E（右車輪）のM- | TB6612FNGのB01 | - |

### LD19

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| LD19のTx | config.jsonの`lidar/rx`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 4<br>- config.esp32s3-devkitc1.json：GPIO 18 |
| LD19のPWM | ブレッドボードの-極 | 回転速度の制御入力。外部から速度制御しないため、GNDにつないで内蔵の速度制御（10Hz）で回す |
| LD19のP5V | ESP32の5V | LiDARの電源（5V）。**3.3Vでは動かないため、+極の左側ではなくESP32の5Vピンに直接つなぐ** |
| LD19のGND | ブレッドボードの-極 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

![LiDAR LD19・エンコーダ付きモーターDG01D-EとESP32の配線図](/images/smabo/fritzing_nav.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![LiDAR LD19を載せたナビゲーションロボットの完成形](/images/smabo/nav_complete.jpg)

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

#### smabo-app <-> smabo-mcuの接続確認

smabo-appの画面上部の「smabo-mcu」の枠で、「WebSocket」のランプが緑になればOKです。

![smabo-appの画面上部の「smabo-mcu」の枠で、WebSocketのランプが緑になった状態](/images/smabo/app_mcu_connected.png)

#### smabo-web <-> smabo-mcuの接続確認

「設定（Config）」タブの「マイコン (smabo-mcu)」→「マイコンの接続確認」で、「REST (web↔smabo-mcu)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからマイコンへのREST疎通確認（OK表示）](/images/smabo/mcu_web_rest_ping_v2.png)

#### smabo-rosの起動

PCからsmabo-rosを起動します。

```bash
cd ~/smabo-ros
```

```bash
SMABO_SERVER_URL=ws://smabo-app.local:9090 docker compose up
```

#### smabo-rosの操作画面を開く

smabo-rosを起動したPCのブラウザで、以下のURLにアクセスしてください。

```
http://localhost:9091/
```

※他の端末からは `http://<PCのアドレス>:9091/` にアクセスしてください

#### smabo-app <-> 外部端末（smabo-ros）の接続確認

smabo-webの「接続の確認」を開き、「つながっているもの」に`smabo-ros-bridge`が表示されればOKです。

![smabo-webの「接続の確認」の「つながっているもの」に、smabo-ros-bridgeが表示された状態](/images/smabo/web_ext_connected_v3.png)
<br>

次に、smabo-webの「設定（Config）」タブにて

- 「dc_drive」と、その中の「encoder」
- 「lidar」

を有効化します。

### 地図作成

SLAMの手順を説明します。

smabo-rosの操作画面の「ナビゲーション（Navigation）」タブで、「Nav2 を開始（Start Nav2）」をクリックし、「Nav2 実行中、地図なし（Nav2 running, no map）」と表示されるまで待ちます。

smabo-rosの操作画面の「ナビゲーション（Navigation）」タブの「SLAM」にて、「SLAM を開始（Start SLAM）」をクリックします。

![smabo-rosの操作画面のNavigation/SLAMタブ。「Start SLAM」ボタンを赤枠で囲んだ画面](/images/smabo/nav_slam_start_v4.png)
<br>

smabo-webの「走行（Drive）」タブにて、コントローラーでsmaboを操作して、地図を作成します。
  - smabo-web（「走行（Drive）」タブ）とsmabo-rosの操作画面（「ナビゲーション（Navigation）」タブ）をブラウザで左右に並べると、smaboを操作しながら、地図の作成状況を確認できます。

![左側にsmabo-webの「Drive」タブ、右側にsmabo-rosの操作画面の「Navigation」タブを並べ、Viewに作成途中の地図が表示されている画面](/images/smabo/nav_slam_drive_split_v4.png)
<br>

地図が完成したら、任意の地図名を入力して「保存（Save）」をクリックします。

![smabo-rosの操作画面のNavigation/SLAMタブ。地図名の入力欄と「Save」ボタンを赤枠で囲んだ画面](/images/smabo/nav_slam_save_v4.png)

![](/images/smabo/nav_slam_real.gif)

### ナビゲーション

smabo-rosの操作画面の「ナビゲーション（Navigation）」タブの「ナビゲーション（Navigation）」にて、先ほど作成したマップを選択し、「ナビゲーションを開始（Start Navigation）」をクリックします。

![smabo-rosの操作画面のNavigation/Navigationタブ。マップ名の選択欄と「Start Navigation」ボタンを赤枠で囲んだ画面](/images/smabo/nav_nav_start_v4.png)
<br>

「表示（View）」の「Nav2 のゴール（Nav2 Goal）」ボタンをクリックします。

![smabo-rosの操作画面のNavigationタブ。Viewの「Nav2 Goal」ボタンを赤枠で囲んだ画面](/images/smabo/nav_goal_button_v4.png)
<br>

地図上の任意の位置を指定すると、そこに向かってsmaboが走行を開始します。
  - 矢印の位置：ゴール位置
  - 矢印の向き：ゴールした後にsmaboのむく方向

![](/images/smabo/nav_goal_web.gif)

:::message
地図上のsmaboの自己位置がずれた場合は「位置の推定（Pose Estimate）」にて、自己位置を補正できます。

![](/images/smabo/nav_pose_estimate_web.gif)
:::

![](/images/smabo/nav_goal_real.gif)

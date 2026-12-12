---
title: "🔄 首振り"
---

## 概要

:::message
本ページは「[smabo-esp32](./smabo-esp32)」のガイドを実施している前提で話を進めます。
:::

本ページでは「首振り機能」について解説します。

具体的には、以下の内容を実施します。

- 首振りのコントローラー制御
![](/images/smabo/smabo_neck_manual.gif)

- 首振りのランダム制御
![](/images/smabo/smabo_neck_random.gif)

- 画像認識による首振り制御
![](/images/smabo/smabo_neck_img_proc.gif)

## 必要パーツ

「[smabo-esp32](./smabo-esp32)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| MG996R | [link](https://akizukidenshi.com/catalog/g/g112534/) | 互換品でも良いですが、ホーンのサイズが純正と異なる場合は、パーツにうまくはまりません。<br>そのため、ホーンを削るか、3Dモデルの修正が発生する可能性があります。 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::message
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/pan/mg996r/pan_adapter.stl
    ![3Dプリントした首振り用パーツpan_adapter](/images/smabo/neck_print_pan_adapter.png)

- smabo-hardware/stl/pan/mg996r/pan_plate_top.stl
    ![3Dプリントした首振り用パーツpan_plate_top](/images/smabo/neck_print_pan_plate_top.png)

- smabo-hardware/stl/pan/mg996r/pan_stand_left.stl
    ![3Dプリントした首振り用パーツpan_stand_left](/images/smabo/neck_print_pan_stand_left.png)

- smabo-hardware/stl/pan/mg996r/pan_stand_right.stl
    ![3Dプリントした首振り用パーツpan_stand_right](/images/smabo/neck_print_pan_stand_right.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![首振り 組み立て動画](/images/smabo/asm_neck_v2.gif)

:::message
**組み立ての際のポイント**

組み立て動画では、MG996Rの取り付け手順は分からないため、以下に記載します。

なお、首振りの可動範囲は下動画のようになるため、参考にしながら組み立ててください。
![首振り 可動範囲](/images/smabo/asm_neck_joint_range.gif)
<br>

最初に、下図のように「pan_stand_left」と「pan_stand_right」でMG996Rを固定します。
![pan_stand_leftとpan_stand_rightで首振り用サーボを固定](/images/smabo/neck_create_1.jpg)
<br>

そして、pan_plate_topを上から被せてホーンをはめ込みます（工具不要でも組み立て可能ですが、MG996Rに付属のネジでホーンとサーボを固定してもOKです）。
![pan_plate_topを上からスライドさせてサーボホーンにはめる](/images/smabo/neck_create_2.jpg)
:::

## 配線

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

### PCA9685

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| PCA9685のV+ | ブレッドボードの+極の**右側** | サーボの電源（6V） |
| PCA9685のVCC | ブレッドボードの+極の**左側** | ロジックの電源（3.3V）。SDA・SCLの信号もこの電圧になる |
| PCA9685のSDA | config.jsonの`i2c/sda`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 18<br>- config.esp32s3-devkitc1.json：GPIO 11 |
| PCA9685のSCL | config.jsonの`i2c/scl`に設定したESP32のピン | それぞれのデフォルトピンは以下<br>- config.esp32-classic.json：GPIO 5<br>- config.esp32s3-devkitc1.json：GPIO 10 |
| PCA9685のGND | ブレッドボードの-極 | - |

### MG996R

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| MG996R（首）のコネクタ | PCA9685のchannel 2 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

※ デフォルト設定の場合、首のサーボをchannel=2に接続してください。

![首振り用サーボとPCA9685・ESP32の配線図](/images/smabo/fritzing_neck_v2.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![首振り機構を取り付けたsmaboの完成形](/images/smabo/smabo_neck.jpg)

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
<br>

その後、smabo-webの「設定（Config）」タブを開いてください。

### サーボ設定

smabo-webの「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、各サーボの設定を変更可能です。

ここでは、
- 「head_pan」を有効化

します。

![smabo-webのConfigでhead_panを有効化](/images/smabo/neck_config_head_pan_enable.jpg)

### コントローラー制御

コントローラー制御の手順を説明します。

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、head_panの
- 「mode」を「manual」

に設定してください。

![head_panのmodeをmanualに設定](/images/smabo/neck_config_mode_manual.jpg)
<br>

「サーボ（Servo）」タブで各サーボの角度を変更すると、それに合わせてsmaboが左右に動作します。

![](/images/smabo/smabo_neck_manual.gif)

### ランダム制御

ランダム制御の手順を説明します。

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、head_panの
- 「mode」を「random」
- 「group」を「neck」

に設定してください。

![head_panのmodeをrandom、groupをneckに設定](/images/smabo/neck_config_mode_random.jpg)

:::message
**random_group**

同じrandom_groupに設定されたサーボモーターは、同じタイミングでランダムに動作します。

なお、新規のrandom_groupは「+ ランダムのグループを追加（+ Add Random group）」をクリックすると、追加できます。

![smabo-webの「Add Random group」でランダム動作グループを追加](/images/smabo/hand_add_random_group.png)
:::

しばらく待つと、ランダムなタイミングでsmaboが左右に動作することが確認できます。

![](/images/smabo/smabo_neck_random.gif)

### 画像処理による制御

画像処理による制御の手順を説明します。

#### smabo-appの設定

smabo-appの画面下にある「カメラ（Camera）」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](/images/smabo/app_camera_button.png)
<br>

今回はスマホの中で画像処理して、その結果を渡すので、smabo-appの「設定（Settings）」画面の「カメラ（Camera）」で
- 画像処理の結果 (/vision/\*)

をONにしてください。

![smabo-appの設定画面の「カメラ」→「外部に送信するデータ」](/images/smabo/app_settings_vision_results.png)

:::message
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

#### smabo-webの設定

「設定（Config）」タブの「モード（Modes）/サーボ（servos）」にて、head_panの
- 「mode」を「manual」

に設定してください。

![head_panのmodeをmanualに設定](/images/smabo/neck_config_mode_manual.jpg)
<br>

「画像処理（Vision）」タブの「検出（Detection）」にて、
- 「有効（Enabled）」を有効化し、
- 任意の認識モードを設定（ここでは、colorモードで青色の物体を認識するように設定しています）

します。

![smabo-webで指定した色の物体を認識する設定](/images/smabo/neck_vision_detection.jpg)
<br>

次に、「動作（Behaviors）」の
- 「Servo follow」を有効化し、
- 「パンの関節（Pan joint）」を「head_pan」
- 「パンの向き（Pan direction）」を「逆 (−1)（reversed (−1)）」

に設定します。

![BehaviorsでサーボをFollowさせPan Directionをreversedに設定](/images/smabo/neck_vision_servo_follow.jpg)
<br>

設定完了後、スマホカメラの前に認識対象の物体を近づけると、物体に追従するようにsmaboが首振りすることが確認できます。

![](/images/smabo/smabo_neck_img_proc.gif)

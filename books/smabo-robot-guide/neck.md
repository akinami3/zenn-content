---
title: "首振り"
---

## 概要

:::message
本ページは「[smabo-mcu](./smabo-mcu)」のガイドを実施している前提で話を進めます。
:::

本ページでは「首振り機能」について解説します。

具体的には、以下の内容を実施します。

- 首振りのコントローラー制御
![](/images/smabo/smabo-neck-manual.gif)

- 首振りのランダム制御
![](/images/smabo/smabo-neck-random.gif)

- 画像認識による首振り制御
![](/images/smabo/smabo-neck-img-proc.gif)

## 必要パーツ

「[smabo-mcu](./smabo-mcu)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| MG996R × 2 | [link](https://akizukidenshi.com/catalog/g/g112534/) | 互換品でも良いですが、ホーンのサイズが純正と異なる場合は、パーツにうまくはまりません。<br>そのため、ホーンを削るか、3Dモデルの修正が発生する可能性があります。 |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::message
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/neck/mg996r/pan_stand_left.stl
    ![3Dプリントした首振り用パーツpan_stand_left](/images/smabo/neck-print-pan-stand-left.png)

- smabo-hardware/stl/neck/mg996r/pan_stand_right.stl
    ![3Dプリントした首振り用パーツpan_stand_right](/images/smabo/neck-print-pan-stand-right.png)

- smabo-hardware/stl/neck/mg996r/pan_plate_top.stl
    ![3Dプリントした首振り用パーツpan_plate_top](/images/smabo/neck-print-pan-plate-top.png)

- smabo-hardware/stl/neck/mg996r/tilt_post.stl
    ![3Dプリントした首振り用パーツtilt_post](/images/smabo/neck-print-tilt-post.png)

- smabo-hardware/stl/neck/mg996r/tilt_holder_bottom.stl
    ![3Dプリントした首振り用パーツtilt_holder_bottom](/images/smabo/neck-print-tilt-holder-bottom.png)

- smabo-hardware/stl/neck/mg996r/tilt_holder_top.stl
    ![3Dプリントした首振り用パーツtilt_holder_top](/images/smabo/neck-print-tilt-holder-top.png)

- smabo-hardware/stl/neck/mg996r/tilt_horn_lid.stl
    ![3Dプリントした首振り用パーツtilt_horn_lid](/images/smabo/neck-print-tilt-horn-lid.png)

- smabo-hardware/stl/neck/mg996r/tilt_holder_side.stl
    ![3Dプリントした首振り用パーツtilt_holder_side](/images/smabo/neck-print-tilt-holder-side.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![首振り 組み立て動画](/images/smabo/asm_neck_v3.gif)

:::message
**組み立ての際のポイント**

組み立て動画では、MG996Rの取り付け手順は分からないため、以下に記載します。

なお、首振りの可動範囲は下動画のようになるため、参考にしながら組み立ててください。
左右（head_pan）は-90°から+90°まで、上下（head_tilt）は-10°から+10°まで動きます。
![首振り 可動範囲](/images/smabo/asm_neck_joint_range_v3.gif)
<br>

最初に、下図のように「pan_stand_left」と「pan_stand_right」でMG996Rを固定します。
![pan_stand_leftとpan_stand_rightでMG996Rを固定した状態](/images/smabo/neck-create-1.png)
<br>

そして、pan_plate_topを上から被せてホーンをはめ込みます（工具不要でも組み立て可能ですが、MG996Rに付属のネジでホーンとサーボを固定してもOKです）。

![pan_plate_topを被せてサーボホーンをはめた状態](/images/smabo/neck-create-2.png)
<br>

次に、tilt_postにサーボホーン、tilt_holder_bottomにサーボを取り付け、tilt_holder_top、tilt_horn_lidで固定します。

![tilt_post・tilt_holder_bottom・tilt_holder_top・tilt_horn_lidでチルト用のMG996Rを組み立てた状態](/images/smabo/neck-create-3.png)
<br>

組み上がった各パーツはそのままだとbaseに入らないため、一度baseの一部を外してから取り付けてください。

![baseの一部を外して首振りのパーツを取り付ける様子](/images/smabo/neck-create-4.png)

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
| MG996R（首のパン）のコネクタ | PCA9685のchannel 2 | - |
| MG996R（首のチルト）のコネクタ | PCA9685のchannel 3 | - |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります。

※ デフォルト設定の場合、首のパンのサーボをchannel=2、チルトのサーボをchannel=3に接続してください。

![首振り用サーボとPCA9685・ESP32の配線図](/images/smabo/fritzing_neck_v3.png)

## 完成形

今回作成したロボットの完成形は下図のようになります。

![首振り機構を取り付けたsmaboの完成形](/images/smabo/smabo-neck.png)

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

#### smabo-app <-> smabo-mcuの接続確認

smabo-appの画面上部の「smabo-mcu」の枠で、「WebSocket」のランプが緑になればOKです。

![smabo-appの画面上部の「smabo-mcu」の枠で、WebSocketのランプが緑になった状態](/images/smabo/app-mcu-connected.png)

#### smabo-web <-> smabo-mcuの接続確認

「設定」タブの「マイコン (smabo-mcu)」→「マイコンの接続確認」で、「REST (web↔smabo-mcu)」の右の「Ping」ボタンをクリックし、OKと表示されれば良いです。

![smabo-webからマイコンへのREST疎通確認（OK表示）](/images/smabo/mcu-web-rest-ping.png)
<br>

その後、smabo-webの「設定」タブを開いてください。

### サーボ設定

smabo-webの「設定」タブの「モード/サーボ」にて、各サーボの設定を変更可能です。

ここでは、
- 「head_pan」と「head_tilt」を有効化

します。

![smabo-webの設定でhead_panを有効化](/images/smabo/neck-config-head-pan-enable.jpg)

### コントローラー制御

コントローラー制御の手順を説明します。

「設定」タブの「モード/サーボ」にて、head_panとhead_tiltの
- 「モード」を「手動」

に設定し、「保存」をクリックしてください。

![head_panのモードを手動に設定](/images/smabo/neck-config-mode-manual.jpg)
<br>

「サーボ」タブで各サーボの角度を変更すると、それに合わせてsmaboが左右（head_pan）と上下（head_tilt）に動作します。

![](/images/smabo/smabo-neck-manual.gif)

### ランダム制御

ランダム制御の手順を説明します。

「設定」タブの「モード/サーボ」にて、head_panとhead_tiltの
- 「モード」を「ランダム」
- 「グループ」を「neck」

に設定し、「保存」をクリックしてください。

![head_panのモードをランダム、グループをneckに設定](/images/smabo/neck-config-mode-random.jpg)

:::message
**random_group**

同じrandom_groupに設定されたサーボモーターは、同じタイミングでランダムに動作します。

なお、新規のrandom_groupは「+ ランダムのグループを追加」をクリックすると、追加できます。

![smabo-webの「+ ランダムのグループを追加」でランダム動作グループを追加](/images/smabo/hand-add-random-group.png)
:::

しばらく待つと、ランダムなタイミングでsmaboが左右と上下に動作することが確認できます。

![](/images/smabo/smabo-neck-random.gif)

### 画像処理による制御

画像処理による制御の手順を説明します。

#### smabo-appの設定

smabo-appの画面下にある「カメラ」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](/images/smabo/app-camera-button.png)
<br>

今回はスマホの中で画像処理して、その結果を渡すので、smabo-webの「設定」タブの「スマホ (smabo-app)」→「カメラ」で
- 画像処理の結果 (/vision/\*)

をONにしてください（初期設定ではONになっています）。

![smabo-webの設定タブの「スマホ (smabo-app)」→「カメラ」→「送信するデータ」](/images/smabo/app-settings-vision-results.png)

:::message
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

#### smabo-webの設定

「設定」タブの「モード/サーボ」にて、head_panとhead_tiltの
- 「モード」を「手動」

に設定し、「保存」をクリックしてください。

![head_panのモードを手動に設定](/images/smabo/neck-config-mode-manual.jpg)
<br>

「画像処理」タブの「検出」にて、
- 「有効」を有効化し、
- 任意の認識モードを設定（ここでは、colorモードで青色の物体を認識するように設定しています）

します。

![smabo-webで指定した色の物体を認識する設定](/images/smabo/neck-vision-detection.jpg)
<br>

次に、「動作」の
- 「Servo follow」を有効化し、
- 「パンの関節（左右）」を「head_pan」
- 「パンの向き」を「逆にする」
- 「チルトの関節（上下）」を「head_tilt」（初期設定ではhead_tiltになっています）
- 「チルトの向き」を「逆にする」

に設定します。

![動作でServo followを有効にし、パンとチルトの向きを逆にする設定](/images/smabo/neck-vision-servo-follow.png)
<br>

設定完了後、スマホカメラの前に認識対象の物体を近づけると、物体に追従するようにsmaboが首振りすることが確認できます。

![](/images/smabo/smabo-neck-img-proc.gif)

---
title: "移動ロボット"
---

## 概要

:::message
本ページは「[smabo-mcu](./smabo-mcu)」のガイドを実施している前提で話を進めます。
:::

本ページでは「移動ロボット」機能の実装について解説します。

具体的には、以下の内容を実施します。

- 移動ロボットのコントローラー制御
![](/images/smabo/tt-motor-manual-control.gif)

- 移動ロボットの画像処理による制御
![](/images/smabo/tt-motor-img-proc.gif)

## 必要パーツ

「[smabo-mcu](./smabo-mcu)」のパーツに加えて、以下のパーツが必要です。

| 部品名 | 商品URL | 備考 |
| --- | --- | --- |
| トイDCモータ用タイヤ | [link](https://www.amazon.co.jp/dp/B0GGBJ28H4) | 互換品でも可。 |
| TTモータ | [link](https://www.amazon.co.jp/dp/B0F87YT715) | コネクタピン付きの方が、ブレッドボードに差しやすくて、抜けにくいのでお勧めです。<br><br> 互換品は多数ありますが、[一般的なTTモーターの寸法](https://docs.sunfounder.com/projects/3in1-kit/ja/latest/components/component_tt_motor.html)と大きく異なる場合は、上手く取り付けることができないので注意してください。 |
| どこでもキャスターS | [link](https://www.amazon.co.jp/dp/B0091GH8YU) | - |

## パーツの印刷

今回、新たに追加されるパーツを3Dプリンタで印刷します。

> 3Dプリンタは機種によって「印刷する際に使用するソフト」が異なるため、ここでは具体的な設定手順ではなく、ポイントのみを記載します。

以下のパーツを図の向きに設定して、印刷してください。

:::message
**印刷の際の注意点**

- パーツのつけ外しの際に、根本から折れにくくするため、凸部は横向きにして印刷
- サポート材は必ずONにした状態で印刷
:::

- smabo-hardware/stl/mobile_robot/dc_motor_caster.stl
    ![3Dプリントした移動ロボット用パーツdc_motor_caster](/images/smabo/mobile-print-dc-motor-caster.png)

- smabo-hardware/stl/mobile_robot/tt_motor/tt_motor_bottom.stl
    ![3Dプリントした移動ロボット用パーツtt_motor_bottom](/images/smabo/mobile-print-tt-motor-bottom.png)

- smabo-hardware/stl/mobile_robot/tt_motor/tt_motor_stopper1.stl × 2
  - 左右にモータをつけるので2つ印刷します。
    ![3Dプリントしたttモーター固定パーツtt_motor_stopper1](/images/smabo/mobile-print-tt-motor-stopper1.png)

- smabo-hardware/stl/mobile_robot/tt_motor/tt_motor_stopper2_LR.stl
  - 左右のモーター用のパーツがつながっているので、1つ印刷します。
    ![3Dプリントしたttモーター固定パーツtt_motor_stopper2_LR](/images/smabo/mobile-print-tt-motor-stopper2-LR.png)

## 組み立て手順

以下動画のように、必要パーツを組み立てます。

※ 動画には、前回までに印刷したパーツも含まれます

![移動ロボット 組み立て手順](/images/smabo/asm_smabo_tt_motor_v3.gif)

:::message
**組み立ての際のポイント**

組み立て動画では、ttモーター、及びどこでもキャスターSの取り付け手順は分からないため、以下に記載します。

最初に、下図のように「dc_motor_caster.stl」にどこでもキャスターSを貼り付けます。
![どこでもキャスターSを貼り付ける前のdc_motor_caster](/images/smabo/dc-motor-caster-before.jpg)
![どこでもキャスターSを貼り付けたdc_motor_caster](/images/smabo/dc-motor-caster-after.jpg)
<br>

次に、「tt_motor_bottom.stl」に対して「tt_motor_stopper1.stl」「tt_motor_stopper2_LR.stl」を使ってttモーターを固定します。
![tt_motor_stopperでttモーターを固定した状態](/images/smabo/tt-motor-assemble.jpg)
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

### TTモーター

| 接続先1 | 接続先2 | 補足 |
| --- | --- | --- |
| TTモーター（左車輪）の端子1 | TB6612FNGのA01 | - |
| TTモーター（左車輪）の端子2 | TB6612FNGのA02 | 前後が逆に回るときは、端子1と端子2を入れ替える |
| TTモーター（右車輪）の端子1 | TB6612FNGのB02 | - |
| TTモーター（右車輪）の端子2 | TB6612FNGのB01 | 前後が逆に回るときは、端子1と端子2を入れ替える |

ESP32-DevKitC（config.esp32-classic.jsonに記載のデフォルト設定の場合）の配線図は、以下になります（ブレッドボードだけだと穴が足りないため、TB6612FNGは、ミニブレッドボードにて配線しています）。

![ttモーターとモータードライバTB6612FNG・ESP32の配線図](/images/smabo/fritzing_tt-motor.png)

:::message
**TB6612FNG配線の際のポイント1**

TB6612FNGは、裏側に各ピンの役割が記載してあるため、配線前によく確認しておきましょう。

※ 当然ですが、ブレッドボードに挿すと裏面から見たピン位置と左右逆になるため注意しましょう。
![TB6612FNGモータードライバ裏面のピン配置](/images/smabo/mobile-tb6612fng-backside.png)
[参考画像：デュアル・モータードライバTB6612FNG(連続最大1.2A)（スイッチサイエンス）](https://www.switch-science.com/products/385)
:::

:::message
**TB6612FNG配線の際のポイント**

TB6612FNGのPWMA〜PWMBピンについてですが、「ESP32側で対応するピン位置を連続になるように設定」しておけば、下図のように
- ジャンプワイヤーを一本ずつ剥かず、7本分まとめて扱うことができる

ため配線がすっきりします。

![ミニブレッドボード上のTB6612FNGの配線](/images/smabo/TB6612FNG-wiring.jpg)
:::

## 完成形

今回作成したロボットの完成形は下図のようになります。

![ttモーターで走る移動ロボット版smaboの完成形](/images/smabo/smabo-tt-motor.jpg)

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

### dcモータの有効化

smabo-webの「設定」タブにて

- 「モード/dc_drive」を有効化

します。

![smabo-webの設定でモード/dc_driveを有効化](/images/smabo/mobile-config-dc-drive-enable.png)

### コントローラー制御

コントローラー制御の手順を説明します。

「走行」タブのコントローラで移動ロボットのsmaboを制御できます。

![smabo-webの走行タブのコントローラ](/images/smabo/mobile-web-drive-tab.png)

![](/images/smabo/tt-motor-manual-control.gif)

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

「画像処理」タブの「検出」にて、
- 「有効」を有効化し、
- 任意の認識モードを設定（ここでは、colorモードで青色の物体を認識するように設定しています）

します。

![smabo-webで指定した色の物体を認識する設定](/images/smabo/neck-vision-detection.jpg)
<br>

次に、「動作」の
- 「Drive follow」を有効化します。

![動作のDrive followを有効化](/images/smabo/mobile-vision-drive-follow-enable.png)
<br>

なお、Drive followモードでは、カメラから見た認識物体のサイズが「目標の大きさ」を維持するように、移動ロボットが前後方向に動きます（具体的なサイズは、preview画面の青枠にて確認可能）。

![previewの青枠で目標サイズを確認](/images/smabo/mobile-vision-target-size-preview.png)
<br>

設定完了後、スマホカメラの前に認識対象の物体を近づけると、物体に追従するように移動ロボットのsmaboが動作します。

![](/images/smabo/tt-motor-img-proc.gif)

---
title: "👁️ 画像処理"
---

## 概要

:::message
本ページは「[smabo-web](./smabo-web)」のガイドを実施している前提で話を進めます。
:::

本ページでは「画像処理機能」について解説します。

具体的には、以下の内容を実施します。
- カメラから取得した画像をもとに、対象物体を識別
  - 識別結果をsmabo-webで可視化
  - 識別結果をもとにsmaboの目を制御
![](/images/smabo/img_proc_smabo_web.gif)
![](/images/smabo/eye_control_img_proc.gif)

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

その後、smabo-webの「画像処理（Vision）」タブを開いてください。

### smabo-appの設定

smabo-appの画面下にある「カメラ（Camera）」ボタンをONにしてください。

![smabo-appの画面下の「カメラ」ボタン](/images/smabo/app_camera_button.png)
<br>

今回はスマホ内部で画像処理した結果を送信するため、smabo-appの「設定（Settings）」画面の「カメラ（Camera）」で
- 画像処理の結果 (/vision/\*)

をONにしてください。

![smabo-appの設定画面の「カメラ」→「外部に送信するデータ」](/images/smabo/app_settings_vision_results.png)

:::message
「映像 (WebRTC)」をONにすると、映像を外部（PCなど）に送信して、そちらで画像処理することもできます。
:::

### 画像認識

smabo-webの「画像処理（Vision）」タブにて画像認識に関する設定が可能で、「検出（Detection）」の「有効（Enabled）」を有効化することで、画像認識機能を有効化できます。

![smabo-webのVisionタブで画像認識を有効化](/images/smabo/web_vision_detection.png)
<br>

画像認識はいくつかの種類が用意してあり、「モード（Mode）」を変更することで、以下の物体を認識可能です。
- ARマーカー
- 指定した色の物体
- 顔認識
- QRコード

![画像認識モードの選択（ARマーカー・色・顔・QRコード）](/images/smabo/web_vision_mode.png)
<br>

なお、Min sizeを設定することで
- 画像内で認識対象とする物体の最小サイズ（このサイズ以上の物体は認識対象とする）

を設定可能です（プレビューを有効化すると、右下に最小サイズの枠が表示されます）。

![画像認識の最小サイズ設定とプレビューの枠](/images/smabo/web_vision_min_size.png)
 
### 物体認識をもとに制御

「動作（Behaviors）」にて、認識結果をもとにした制御も可能です。

具体的には、
- 認識した中で、「一番大きい物体」の座標や画像サイズをもとに制御

します。

![認識した物体の座標をもとに制御するBehaviors設定](/images/smabo/web_vision_behaviors.png)
<br>

制御の種類としては、以下になります。
- 目の制御
  - 認識した物体を追従するようにsmaboの目が動作
- サーボの制御
  - 認識した物体に追従するようにサーボが動作
  - 左右方向、上下方向それぞれにサーボを設定可能
  - 詳細は「[首振り](./neck)」にて解説
- 二輪駆動ロボットの制御
  - 認識した物体を追従するようにロボットを制御
  - 物体のサイズが、target sizeに設定されたサイズを維持するように、ロボットが前進、後退
  - 詳細は、「[移動ロボット](./mobile)」にて解説

例えば、「目の制御」の場合、
- smabo-appの顔のモードを「追従（Follow）」に

![smabo-appの顔のモードを「追従（Follow）」に設定](/images/smabo/app_eye_follow_mode.png)
<br>

設定します。

この状態で、認識対象の物体をカメラの前に持ってくると、smaboの目が追従することが確認できます。

![](/images/smabo/eye_control_img_proc.gif)

---
title: "🎤 音声処理"
---

## 概要

:::message
本ページは「[smabo-web](./smabo-web)」のガイドを実施している前提で話を進めます。
:::

本ページでは「音声処理機能」について解説します。

具体的には、以下の内容を実施します。
- スマホで取得した音声を、音声認識
  - 認識結果をsmabo-webに表示
![smabo-webに表示されたsmabo-appの音声認識結果](/images/smabo/app_recognized_speech.png)

- smabo-webで指定した文字列を発話
![smabo-webで指定した文字列をsmaboが発話する画面](/images/smabo/app_speech_say.jpg)

![smabo システム構成図（音声処理 をハイライト）](/images/smabo/audioproc-sys-1_v4.png)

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
<br>

その後、smabo-webの「顔（Face）」タブを開いてください。

### smabo-appの設定

smabo-appの画面下にある「音声（Voice）」ボタンをONにしてください。

![smabo-appの画面下の「音声」ボタン](/images/smabo/app_voice_button.png)
<br>

また、今回はスマホ内部で音声認識した結果を送信するため、smabo-webの「設定（Config）」タブの「スマホ (smabo-app)」→「音声」で
- smabo-appで認識した文字 (/speech/recognized)

をONにしてください（初期設定ではONになっています）。

![smabo-webの設定タブの「スマホ (smabo-app)」→「音声」→「送信するデータ」](/images/smabo/app_settings_speech_text_v2.png)

:::message
「音声データ (/speech/audio)」をONにすると、音声を外部（PCなど）に渡して、そちらで音声処理することもできます。
:::

### 音声認識

smaboに対して「smabo」と話しかけると、smaboの目が虹色に光ります（wake upワードはsmabo-webの「設定（Config）」タブの「スマホ (smabo-app)」から変更できます）。

目が虹色の状態で何か言葉を話すと、音声認識が開始されます（認識する言語は、smabo-webの「設定（Config）」タブの「スマホ (smabo-app)」から変更できます）。

![smabo-appが音声を聞き取っている画面](/images/smabo/app_voice_listening.png)
<br>

目の色が戻った後に、smabo-webの「顔（Face）」タブの「認識した音声（Recognized speech）」を確認すると、先ほど話した言葉が表示されます。

![smabo-webに表示されたsmabo-appの音声認識結果](/images/smabo/app_recognized_speech.png)

### 音声発話

smabo-webの「顔（Face）」タブの「発話 / Say」で、任意の文章を入力し、「話す（Say）」ボタンをクリックすると入力された音声がスマホから発話されます（発話する言語は、smabo-webの「設定（Config）」タブの「スマホ (smabo-app)」から変更できます）。

![smabo-webで指定した文字列をsmaboが発話する画面](/images/smabo/app_speech_say.jpg)
<br>

なお、smabo-appの顔の画面にある「読み上げ（Speak）」「吹き出し（Bubble）」ボタンにて、発話のON/OFF、吹き出しの有無を設定可能です。

![smabo-appの発話ON/OFFと吹き出し表示の設定](/images/smabo/app_speech_toggle.png)

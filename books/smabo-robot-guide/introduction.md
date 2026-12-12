---
title: "smabo とは"
---

smabo（スマボ）は、手のひらサイズのスマホロボット（スマートフォンロボット）です。手持ちのスマホが顔とセンサーになり、工具なしでブロックのように組み立てられます。3Dプリント・組み立て・配線・制御の製作ガイドを公開しています。

![手のひらサイズのスマホロボット smabo（スマボ）](/images/smabo/hero_jp.webp)

## 工具不要で組み立て

各パーツをブロックのように組み立て可能

![](/images/smabo/smabo_assemble.gif)

## スマホが顔、センサーに

あなたのスマホがsmaboに早変わり

![](/images/smabo/eye_control_img_proc.gif)

## 機能拡張

移動ロボットやロボットアーム、様々な機能を追加可能

![](/images/smabo/feature_extensions.gif)

## 高度な制御

ナビゲーションやモーションプランなどの高度な制御も（ROS対応）

![](/images/smabo/ros_nav_plan.gif)

## この本の進め方

この本は、以下のロードマップの順番に、smabo の作り方を解説します。
上から順に進めていき、下の段の機能は、つながっている上の段の章を終えてから進めてください。

![smabo 製作ガイドのロードマップ図](/images/smabo/roadmap-all_v2.png =400x)

## リポジトリ

smabo のソースコードと3Dモデルは、GitHub の [smabo-smartphone-robot](https://github.com/smabo-smartphone-robot) で公開しています。

| リポジトリ | 内容 |
|---|---|
| [smabo-app](https://github.com/smabo-smartphone-robot/smabo-app) | スマホアプリ（サーバー・顔・センサー・音声・画像処理） |
| [smabo-web](https://github.com/smabo-smartphone-robot/smabo-web) | 操作・可視化 web アプリ |
| [smabo-esp32](https://github.com/smabo-smartphone-robot/smabo-esp32) | ESP32 ファームウェア |
| [smabo-hardware](https://github.com/smabo-smartphone-robot/smabo-hardware) | 3Dモデルと組み立て手順 |
| [smabo-ros](https://github.com/smabo-smartphone-robot/smabo-ros) | ROS 2 版（ナビゲーション・動作計画） |
| [smabo-sim](https://github.com/smabo-smartphone-robot/smabo-sim) | シミュレータ |
| [smabo-protocol](https://github.com/smabo-smartphone-robot/smabo-protocol) | プロトコル定義（各リポジトリの写しを生成） |
| [smabo-smartphone-robot.github.io](https://github.com/smabo-smartphone-robot/smabo-smartphone-robot.github.io) | 公式サイト（製作ガイド・設計書） |

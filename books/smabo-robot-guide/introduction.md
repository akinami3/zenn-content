---
title: "smabo とは"
---

smabo（スマボ）は、手のひらサイズのスマホロボット（スマートフォンロボット）です。手持ちのスマホが顔とセンサーになり、工具なしでブロックのように組み立てられます。3Dプリント・組み立て・配線・制御の製作ガイドを公開しています。

![手のひらサイズのスマホロボット smabo（スマボ）の紹介動画](/images/smabo/01-phone.gif)

## あなたのスマホがロボットに

スマホをsmaboのパーツとして使用<br>（smaboの顔、スマホセンサの活用、画像処理・音声処理）

![](/images/smabo/eye-control-img-proc.gif)

## 工具不要で組み立て

各パーツをブロックのように組み立て可能<br>（センサやアクチュエータも工具無しで固定可能）

![](/images/smabo/smabo-assemble.gif)

## 変形

様々な形態に変形可能<br>（移動ロボット、ロボットアームなど）

![](/images/smabo/feature-extensions.gif)

## 機能拡張

外部PC/SBCと連携して、更なる機能の拡張も<br>（ROS連携、ナビゲーション、動作計画など）

![](/images/smabo/ros-nav-plan-16x9.gif)

## ロードマップ



## この本の進め方

この本は、以下のロードマップの順番に、smabo の作り方を解説します。
上から順に進めていき、下の段の機能は、つながっている上の段の章を終えてから進めてください。

![smabo 製作ガイドのロードマップ図](/images/smabo/roadmap-all_v6.png =400x)

## リポジトリ

smabo のソースコードと3Dモデルは、GitHub の [smabo-smartphone-robot](https://github.com/smabo-smartphone-robot) で公開しています。

| リポジトリ | 内容 |
|---|---|
| [smabo-app](https://github.com/smabo-smartphone-robot/smabo-app) | スマホアプリ（サーバー・顔・センサー・音声・画像処理） |
| [smabo-web](https://github.com/smabo-smartphone-robot/smabo-web) | 操作・可視化 web アプリ |
| [smabo-mcu](https://github.com/smabo-smartphone-robot/smabo-mcu) | マイコンのファームウェア（既定はESP32） |
| [smabo-hardware](https://github.com/smabo-smartphone-robot/smabo-hardware) | 3Dモデルと組み立て手順 |
| [smabo-ros](https://github.com/smabo-smartphone-robot/smabo-ros) | ROS 2 版（ナビゲーション・動作計画） |
| [smabo-sim](https://github.com/smabo-smartphone-robot/smabo-sim) | シミュレータ |
| [smabo-protocol](https://github.com/smabo-smartphone-robot/smabo-protocol) | プロトコル定義（各リポジトリの写しを生成） |
| [smabo-smartphone-robot.github.io](https://github.com/smabo-smartphone-robot/smabo-smartphone-robot.github.io) | 公式サイト（製作ガイド・設計書） |

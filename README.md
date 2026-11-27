# zenn-content

Zenn（https://zenn.dev）の記事と本の原稿です。GitHub 連携で Zenn に同期します。

- `articles/`：記事
- `books/`：本

## smabo 製作ガイド（books/smabo-robot-guide）

smabo の製作ガイド（[smabo のサイト](https://smabo-smartphone-robot.github.io) の日本語のガイド）を、Zenn の本にしたものです。

### 作り直し方

サイトのガイドを更新したら、以下で本を作り直します。
サイトと本の差分、変更の種類ごとにやること、別の PC での準備は [SMABO_SYNC.md](SMABO_SYNC.md) にまとめています。

1. サイト（`smabo-smartphone-robot.github.io/astro`）の開発サーバーを起動する（`npm run dev`、http://localhost:4321）
2. ロードマップ・構成図を画像にする（Playwright）

   ```bash
   python3 tools/render.py /path/to/shots
   ```

3. 3D の組み立て動画を録画し、GIF にして `images/smabo/asm_<名前>.gif` に置く（作り直した組み立て動画は `asm_<名前>_v2.gif`。Zenn は .md が変わったときにデプロイするので、名前を変えて章も変える）

   ```bash
   python3 tools/record_assembly.py /path/to/rec base smabo_raspi base_bread_board hand hand_joint_range neck neck_joint_range smabo_tt_motor smabo_arm arm_joint_range
   ```

4. 動画（`astro/public/video/*.mp4`）を GIF にして `images/smabo/` に置く（Zenn の上限 3MB 未満）

   ```bash
   python3 tools/to_gif.py /path/to/astro/public/video/<名前>.mp4 images/smabo/<名前>.gif
   ```

   録画した組み立て動画も、`--start` と `--end` を付けて `to_gif.py` で GIF にします。

5. ガイドを Zenn の形に変換する

   ```bash
   python3 tools/convert.py /path/to/smabo-smartphone-robot.github.io/astro /path/to/shots
   ```

6. `npx zenn preview` で確認する

### 変換の内容

- サイトの JavaScript で描く図（ロードマップ・構成図）は、サイトで描いた画像にする
- 3D の組み立て動画は、録画した GIF にする。部品ごとに、はめる面が見える向きへカメラを回し、完成したら全体を一周させる（3MB 未満に収まるよう、長いものは幅やフレーム数を下げる）
- mp4 の動画は GIF にする
- ガイドどうしのリンクは、本の章への相対リンクにする（本にない準備中のガイドは、サイトのページへのリンク）
- サイトでポップアップで出す起動手順は、各章の「起動手順」に書き出す

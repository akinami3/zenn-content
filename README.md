# zenn-content

Zenn（https://zenn.dev）の記事と本の原稿です。GitHub 連携で Zenn に同期します。

- `articles/`：記事
- `books/`：本

## smabo 製作ガイド（books/smabo-robot-guide）

smabo の製作ガイド（[smabo のサイト](https://smabo-smartphone-robot.github.io) の日本語のガイド）を、Zenn の本にしたものです。

### 作り直し方

サイトのガイドを更新したら、以下で本を作り直します。

1. サイト（`smabo-smartphone-robot.github.io/astro`）の開発サーバーを起動する（`npm run dev`、http://localhost:4321）
2. ロードマップ・構成図・3D の組み立て動画を画像にする（Playwright）

   ```bash
   python3 tools/render.py /path/to/shots
   ```

3. 動画（`astro/public/video/*.mp4`）を GIF にして `images/smabo/` に置く（Zenn の上限 3MB 未満）
4. ガイドを Zenn の形に変換する

   ```bash
   python3 tools/convert.py /path/to/smabo-smartphone-robot.github.io/astro /path/to/shots
   ```

5. `npx zenn preview` で確認する

### 変換の内容

- サイトの JavaScript で描く図（ロードマップ・構成図）は、サイトで描いた画像にする
- 3D の組み立て動画は、画像とサイトのページへのリンクにする
- mp4 の動画は GIF にする
- サイト内のリンクは、サイトのページへのリンクにする

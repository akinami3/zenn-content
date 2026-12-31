# smabo のサイトと Zenn の本の差分メモ

smabo のサイト（以下「サイト」）のガイドを変えたときに、Zenn の本（`books/smabo-robot-guide`）へ同じ変更を入れるためのメモです。
別の PC でも、このメモとこのリポジトリのツールだけで作り直せるように書いています。

## 1. 元と先

| | 場所 |
|---|---|
| 元（サイト） | GitHub `smabo-smartphone-robot/smabo-smartphone-robot.github.io` の `astro/`（Astro + Starlight） |
| 元の文章 | `astro/src/content/docs/ja/guides/*.md`（日本語のガイド）、`astro/src/content/docs/ja/index.md`（トップページ） |
| 元の画像・動画 | `astro/public/images/`、`astro/public/fritzing/png/`、`astro/public/video/*.mp4`、`astro/public/assembly_movie/*.html`（3D の組み立てビューア） |
| 先（本） | このリポジトリの `books/smabo-robot-guide/`（章の .md と `config.yaml`、`cover.png`） |
| 先の画像 | このリポジトリの `images/smabo/` |

- 英語のガイド（`astro/src/content/docs/guides/` など、`ja/` の外）は本に入れていません。サイトは 2026-12-31 から英語が既定（`/`）で、日本語は `/ja/` の下です。`convert.py` は日本語のページを読み、サイトへのリンクを `/ja/` のページにします。`render.py`・`render_roadmap.py` も `/ja/guides/` を撮ります。
- 今の本は、サイトのコミット `4580737`（ブランチ `feat/english-default`、2026-12-31）から作りました。英語を既定にし、日本語のガイドを `ja/` の下に移した版です。日本語のガイドの変化はリンク先に `/ja/` が付いたことだけなので、図は前の版のものを使い、本の中身は「smaboの顔」の章のタイトルの直しだけです。その前の版は、サイトのコミット `d23baaa`（main、PR #48 のマージ、2026-12-31）から作りました。首のチルト（上下）の部品・配線、ファイル名の区切りを `-` にした画像・動画（本の画像も新しい名前）、描き直したロードマップと構成図（図は `_v6`・`_v7`、smabo-ros の内部の図は `_v8`）、「パチッ」とはまる組み立ての録画（`asm_<名前>_v3.gif`）を入れた版です。サイドバーの絵文字がなくなったので、章のタイトルにも絵文字はありません。トップの最初の画像は動画のスライドになったので、最初の動画（`01-phone.gif`）を使います。その前の版は、サイトのコミット `64a681b`（ブランチ `docs/design-tweaks`、2026-12-23）から作りました。smabo-esp32 を smabo-mcu に名前を変え、構成図とロードマップを描き直した版（図は `_v6`・`_v5`）と、起動手順のマイコンの接続確認を今のアプリの表示に合わせた版です。図は Playwright の代わりに、Chrome の DevTools プロトコルで同じ大きさに撮りました。その前の版は、サイトのコミット `4fe56ae`（ブランチ `docs/model-choice-shots`、PR #23、2026-12-14）から作りました。smabo-ros の操作画面で、使うモデルの選択の横に「ロボットモデルの追加」が付いた形のスクリーンショット（本では `_v4`）を入れた版です。その前の版は、サイトのコミット `a490ddc`（ブランチ `chore/remove-leftovers`、PR #22、2026-12-14）から作りました。smabo-ros の内部の図で mode_manager を robot_manager にした版（図は `smabo-ros-sys-2_v7.png`）です。その前の版は、サイトのコミット `e578fb1`（ブランチ `feat/split-containers`、PR #21、2026-12-14）から作りました。smabo-ros を core・nav・plan のコンテナに分けた形（起動は `SMABO_HUB_URL=… docker compose up`、ナビゲーションは「Nav2 を開始」、動作計画は「MoveIt を開始」から始める）と、撮り直したスクリーンショット（本では `_v3`）を入れた版です。その前の版は、サイトのコミット `b6e987a`（ブランチ `feat/ext-ui`、PR #20、2026-12-14）から作りました。ナビゲーション・動作計画を smabo-ros の操作画面（`http://localhost:9091/`）で行う形、起動手順の「smabo-rosの操作画面を開く」と外部端末の接続確認、シミュレータで撮り直したスクリーンショット（本では `_v2`）、smabo-web ⇄ smabo-ros を消して smabo-ros を smabo本体の左下に移したシステム構成図（図は `_v5`）を入れた版です。その前の版は、サイトのコミット `2b9a1ad`（ブランチ `docs/roadmap-requirements`、2026-12-13）から作りました。main の `1fd8e03`（PR #15 のマージ）に、PR #16（設定を smabo-web の「スマホ (smabo-app)」で変える書き方、「smabo-appから直接開く」、ESP32 の接続確認の場所）と、ロードマップを「基礎」「変形」「機能拡張」の段に分けた変更（図は `_v4`）を足したものです。それより前の版は、システム構成図を描き直し（図は `_v3`）、起動手順に外部端末（smabo-ros）の接続確認を足した版に、smabo-ros の内部の図の `odom_node` のラベル変更（図は `smabo-ros-sys-2_v4.png`）と、各ページのシステム構成図で smabo-ros を smabo本体につながった「機能拡張」の枠に入れた変更（図は `<ページ>-sys-<番号>_v4.png`）を入れた版でした。
  サイトの変更を調べるときは、次のコマンドで、本を作ってから何が変わったかを見られます。

  ```bash
  git -C <サイトのリポジトリ> diff 4580737 origin/main -- astro/src/content/docs/ja/guides astro/src/content/docs/ja/index.md astro/public astro/astro.config.mjs
  ```

  本を作り直したら、この節のコミット番号を新しいものに書き換えてください。

## 2. 章の対応

章の順番は、サイトのサイドバー（`astro/astro.config.mjs`）の順番です。

| 本の章（`books/smabo-robot-guide/`） | サイトのページ | 違い |
|---|---|---|
| `introduction.md`（smabo とは） | `index.md`（トップページ） | 本だけの節を足している（4 章） |
| `smabo-app.md` | `guides/smabo-app.md` | |
| `smabo-web.md` | `guides/smabo-web.md` | |
| `smabo-face.md` | `guides/smabo_face.md` | ファイル名の `_` を `-` にする（`convert.py` の `slug()`） |
| `smabo-sensors.md` | `guides/smabo_sensors.md` | 同上 |
| `audioproc.md` | `guides/audioproc.md` | |
| `imgproc.md` | `guides/imgproc.md` | |
| `base.md` | `guides/base.md` | |
| `smabo-mcu.md` | `guides/smabo-mcu.md` | |
| `hand.md` | `guides/hand.md` | |
| `neck.md` | `guides/neck.md` | |
| `mobile.md` | `guides/mobile.md` | |
| `arm.md` | `guides/arm.md` | |
| `encmobile.md` | `guides/encmobile.md` | |
| `smabo-ros.md` | `guides/smabo-ros.md` | |
| `nav.md` | `guides/nav.md` | |
| `plan.md` | `guides/plan.md` | |

本に入れていないページ:

- `guides/startup.md`（起動手順）：サイトではポップアップで出すページです。本では章にせず、各章の中に書き出しています（3 章）。

## 3. 自動で変わる差分（`tools/convert.py`）

`convert.py` が、サイトの .md を次のように書き換えて、本の章を作ります。章の .md は手で直さず、`convert.py` を直して作り直してください。

| サイト | 本 | 理由 |
|---|---|---|
| frontmatter の `title` | 先頭に、サイドバーと同じ絵文字を付ける（`astro.config.mjs` の `label` から読む） | |
| frontmatter の `description` | 本には入れない | 章は「概要」から始めるため（下の「章の構成」） |
| `「<a href="/guides/startup/" data-steps="…">こちらの起動手順</a>」の内容を実行してください。` | `startup.md` の最初の文と、`data-steps` に並んだ節を `####` の見出しで書き出す | Zenn にポップアップがないため |
| ロードマップ（`<div class="rmap-wrap">`）、構成図（`<div class="sys-wrap">`） | サイトで描いた PNG（`<ページ>-rmap-<番号>_v3.png`、`<ページ>-sys-<番号>_v3.png`）。ロードマップは `=400x` で幅を絞る。`_v3` は `convert.py` の `DIAGRAM_REV`。そのあと描き直した図は、各ページのシステム構成図が `SYSMAP_REV`（今は `_v6`）、ロードマップ（`<ページ>-rmap-<番号>`、`roadmap-all`）が `RMAP_REV`（今は `_v5`）、それ以外は `DIAGRAM_REVISED` の名前（今は `smabo-ros-sys-2_v7.png`） | JavaScript で描く図は Zenn で動かないため |
| 3D の組み立てビューア（`<iframe … assembly_movie/<名前>.html>`） | 録画した GIF（`asm_<名前>_v2.gif`、なければ `asm_<名前>.gif`） | iframe が使えないため |
| `<video … /video/<名前>.mp4>` | `<名前>.gif` | 動画が埋め込めないため |
| `<img src="…" width="N">` | `![](/images/smabo/<ファイル名> =Nx)` | |
| `/images/…` の画像 | `images/smabo/` にコピー（ファイル名の空白は `_`、`%20` などは元に戻す） | Zenn の画像は `/images` の下に置くため |
| `/fritzing/png/…` の画像 | `images/smabo/fritzing_<ファイル名>` にコピー | |
| 本にあるガイドへのリンク（`/guides/<ページ>/`） | 章への相対リンク（`./<章>`） | Zenn のユーザー名がわからなくても使えるため |
| 本にないページへのリンク | サイトの URL（`https://smabo-smartphone-robot.github.io/…`） | |
| `:::note[題]` / `:::caution[題]` | `:::message` / `:::message alert` と、太字の題 | Zenn の書き方 |
| `<strong>` | `**…**` | |
| `<br>` | 表の中はそのまま、それ以外は改行 | |
| すぐ下に本文が続く画像 | 画像の次の行に `<br>` を足す（`restructure()` で消すシステム構成図からは外す） | 画像と本文の間が詰まって見えるため（Qiita の連載と同じ） |
| 文中の `ROS2` | `ROS 2`（コードブロックと URL・パスの中は変えない） | 公式の書き方と本のタイトルにそろえるため |

### 章の構成（Qiita の連載と同じ形）

`convert.py` は、全部の章を書いたあと `restructure()` で、各章を次の形に組み替えます。Qiita の連載（リポジトリ qiita-content）に合わせた形です。ただし、本なので、概要より上の内容（ロゴ・連載の案内）と目次は入れていません。

- 「必要な構成：…」の行と「ロードマップ」の節（ロードマップ図）を消す。
- 「概要」の節を章のいちばん上にする。「本ページは「…」のガイドを実施している前提で話を進めます。」は、`:::message` に入れて「概要」の見出しのすぐ下に置く。「」の中が章の名前でリンクがないときは、章へのリンクにする。
- 「概要」のシステム構成図は、「概要」に GIF があれば消し、なければ（smabo-app などコンポーネントそのものの章）「概要」のいちばん下に移す。
- 消した図の画像は `images/smabo/` からも消す。ただし各ページの先頭のロードマップ（`<ページ>-rmap-0_v6.png`）と、トップの写真（`hero_jp.webp`、Qiita の各記事の先頭のロゴ）は、Qiita の連載が使うので残す。
- 最後の「次回」の節（ロードマップ図）を消す。本では Zenn が章の下に次の章へのリンクを出すので、Qiita の連載にある「次回」の節は付けない。
- 「スマホ、PC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。」を `:::message` に入れる。

サイトの「ロードマップ」「概要」「次回」の書き方が変わると、`restructure()` は止まります（`roadmap section not found` など）。

- 変換のあとに HTML のタグが残っていると、`convert.py` は止まります（`HTML left`）。サイトに新しい書き方が増えたら、`convert.py` に変換を足してください。
- GIF や画像が見つからないときも止まります（`no GIF for …`、`no GIF asm_…`）。
- 3MB を超える画像をコピーしようとすると止まります（Zenn の上限）。

## 4. 本だけにあるもの（サイトにはない）

| もの | 場所 | 作り方 |
|---|---|---|
| 本のタイトル・概要・トピック・`published: true`・`price: 0` | `config.yaml` | `convert.py` の最後に直接書いている。変えるときは `convert.py` を直す |
| 表紙 | `books/smabo-robot-guide/cover.png` | ユーザーの画像を手で置いた。`convert.py` は触らない |
| 「smabo とは」の「この本の進め方」の節（ロードマップ全体の図 `roadmap-all.png` を含む） | `introduction.md` | `convert.py` の `introduction()` に文章を書いている。最初の章へは、Zenn が章の下に出す次の章へのリンクで進む |
| 「smabo とは」の「リポジトリ」の節 | `introduction.md` | 同上。説明は、GitHub の各リポジトリの説明（日本語の部分）から写した。リポジトリが増えたら `introduction()` の一覧に足す |

「smabo とは」の章のうち、トップページから取るのは、最初の文（`description`。本には設計書がないので「製作ガイドと設計書」を「製作ガイド」にする）、最初の画像、各 `<h2>` の節（動画は GIF、説明文）です。

## 5. 画像と GIF の作り方

| ファイル（`images/smabo/`） | 元 | 作り方 |
|---|---|---|
| `<ページ>-rmap-<番号>_v3.png`、`<ページ>-sys-<番号>_v3.png` | サイトの各ガイドの図 | `tools/render.py`（ライトテーマ、2 倍の解像度）。`convert.py` が `_v3` を付けてコピーする |
| `roadmap-all_v5.png` | ロードマップ全体（どの項目も強調しない） | `tools/render_roadmap.py`。`convert.py` が `_v5`（`RMAP_REV`）を付けてコピーする |
| `asm_<名前>_v2.gif`（base, base_bread_board, hand, neck, smabo_tt_motor, smabo_arm）、`asm_<名前>.gif`（smabo_DG01D-E, smabo_DG01D-E_ld19） | `assembly_movie/<名前>.html` | `tools/record_assembly.py` で録画し、`tools/to_gif.py` で GIF にする。部品ごとに、はめる面が見える向きへカメラを回し、完成したら一周する |
| `asm_<名前>_joint_range.gif`（hand, neck, arm） | `assembly_movie/<名前>_joint_range.html` | `tools/record_assembly.py`（スライダーを動かす）。今のファイルは 560px・10fps |
| `<名前>.gif`（動画） | `astro/public/video/<名前>.mp4` | `tools/to_gif.py`。`plan_web`・`nav_goal_web`・`nav_pose_estimate_web` は `--width 800`、`ros_nav_plan_16x9` は `--width 480`、`img_proc_smabo_web` と `smabo-web-sensor` は `--width 420` で作った |
| そのほかの画像 | `astro/public/images/`、`astro/public/fritzing/png/` | `convert.py` がコピーする |

- `render.py` は 3D ビューアも `<ページ>-asm-<番号>.png` として撮ります。`convert.py` は順番を数えるためだけに使い、本には GIF を入れます（PNG はコピーしません）。
- **同じ名前で画像を差し替えないでください。** Zenn は .md が変わったときにデプロイするので、画像だけを変えても反映されないおそれがあります。
  差し替えるときは名前を変えて（例: `_v2` → `_v3`）、`convert.py` がその名前を使うようにし、章の .md も変わるようにします。
- サイトが図を描き直したときは、`convert.py` の、その図の接尾辞を上げます（ロードマップは `RMAP_REV`、各ページのシステム構成図は `SYSMAP_REV`、それ以外は `DIAGRAM_REV`。例: `_v4` → `_v5`）。Qiita の `tools/from_zenn.py` の、ロードマップの画像を探す接尾辞も合わせます。
- サイトが同じ名前のまま画像（Fritzing の配線図など）を変えたときは、`convert.py` の `REVISED` に、サイトのパスと付ける接尾辞（`_v2` など）を足します。本では接尾辞の付いた名前でコピーされます。古い名前の画像は消してください。

## 6. サイトを変えたときにやること

| サイトの変更 | やること |
|---|---|
| ガイドの文章だけ | 7 章の 4〜7 |
| 起動手順（`startup.md`） | 同上（各章に書き出し直される） |
| ロードマップ・構成図 | 7 章の 2 から |
| 動画を足した・変えた | `tools/to_gif.py` で GIF を作る（変えたときは名前を変える）→ 7 章の 4 から |
| 3D の組み立てページを足した・変えた | 7 章の 3（変えたときは名前を変える）→ 7 章の 4 から |
| 新しいガイドを足した | `convert.py` と `render.py` の `PAGES` に、サイドバーと同じ順番で足す → 7 章の 2 から |
| トップページ（`index.md`） | 7 章の 4〜7（「smabo とは」が変わる） |
| サイドバーの絵文字・順番 | 7 章の 4〜7（順番が変わったら `PAGES` も直す） |

## 7. 作り直す手順

### 準備（別の PC で初めてやるとき）

- 両方のリポジトリを clone する。
- サイト: `astro/` で `npm install`。
- Python 3、Playwright（`pip install playwright`。ツールは `channel="chrome"` を使うので、Google Chrome が入っていること）、ffmpeg。
  `convert.py` は Python の標準ライブラリだけで動きます。
- このリポジトリで `npm install`（zenn-cli）。

### 手順

`<shots>` と `<rec>` は作業用のフォルダです（リポジトリには入れません）。

1. サイトの開発サーバーを起動する（`astro/` で `npm run dev`。http://localhost:4321 を使います。別のポートのときは、2 のコマンドの前に `SITE=http://localhost:<ポート>` を付けます）。
2. 図を画像にする。

   ```bash
   python3 tools/render.py <shots>
   python3 tools/render_roadmap.py <shots>/roadmap-all.png
   ```

   `<shots>/index.json`（ページごとの図の一覧）もできます。`convert.py` が使います。
3. 3D の組み立てページを録画して GIF にする（変えたページだけ）。

   ```bash
   python3 tools/record_assembly.py <rec> <名前> …
   python3 tools/to_gif.py <rec>/<名前>/<録画>.webm images/smabo/asm_<名前>_v2.gif --start <開始> --end <終了>
   ```

   `record_assembly.py` が、名前ごとに「開始秒・終了秒・録画ファイル」を出すので、それを `to_gif.py` に渡します。
4. 本を作る。

   ```bash
   python3 tools/convert.py <サイトのリポジトリ>/astro <shots>
   ```

5. `git diff` で、変わった章がサイトの変更と合っているか見る。
6. プレビューで確かめる。

   ```bash
   npx zenn preview --port 8124
   ```

   - 章の URL は `http://localhost:8124/books/smabo-robot-guide/<章>%252Emd` です（`.md` を 2 回エンコードした形）。
   - `http://localhost:8124/api/books/smabo-robot-guide/chapters/<章>.md` の `bodyHtml` で、画像のリンク切れやタグの残りを確かめられます。
7. コミットして main にプッシュする。Zenn と GitHub 連携しているので、プッシュで Zenn に反映されます。
   そのあと、1 章のコミット番号を書き換えます。

## 8. 気をつけること

- 本は `published: true`（公開）です。GitHub 連携では、プッシュのたびに `config.yaml` の値で公開・非公開が決まります。Zenn の画面で公開にしても、`false` のままプッシュすると非公開に戻るためです。非公開に戻すときは `convert.py` を `false` にして作り直します。
- Zenn のユーザー名はわかっていません（`zenn.dev/akinami3` は 404 でした）。そのため、章どうしのリンクは相対リンク（`./<章>`）にしています。zenn.dev の上で相対リンクが動くかは、まだ確かめていません。
- Zenn の画像は 1 つ 3MB までです。`to_gif.py` は 2.9MB 未満になるまで、幅・フレーム数・色数を下げます。
- 図を作り直すと、変えていない図も、点線のアニメーションの位置がずれてファイルの中身が少し変わります。図を1つだけ変えたときは、その図を `DIAGRAM_REVISED` で新しい名前にし、ほかの図は `git checkout` で元に戻してください（Zenn と Qiita で画像を出し直さずに済みます）。

# zenn-content

Zenn の記事と本の原稿です。main にプッシュすると、GitHub 連携で Zenn に反映されます。

## smabo の本（books/smabo-robot-guide）

- smabo のサイト（smabo-smartphone-robot.github.io）のガイドから、`tools/convert.py` で作っています。
- サイトの変更を本に入れるとき、本の作り方を変えるときは、先に [SMABO_SYNC.md](SMABO_SYNC.md) を読んでください。サイトと本の差分、作り直す手順、気をつけることを書いています。
- 章の .md は手で直さず、`tools/convert.py` を直して作り直します。
- 本を作り直したら、SMABO_SYNC.md の「元にしたサイトのコミット」を書き換えます。差分や手順が変わったときは SMABO_SYNC.md も直します。

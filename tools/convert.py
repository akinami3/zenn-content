"""Make the Zenn book from the smabo site's Japanese guides (docs/ja/).

    python3 tools/convert.py <site astro dir> <rendered diagrams dir>

The site draws its roadmap and system diagrams with JavaScript and shows 3D
assembly viewers in iframes, which Zenn cannot show. The diagrams are replaced by
PNGs rendered from the site (tools/render.py), the viewers by GIFs recorded from
them (tools/record_assembly.py, images/smabo/asm_<name>.gif).
Videos are replaced by GIFs (images/smabo/<name>.gif, made with ffmpeg).
"""
import json
import os
import re
import shutil
import sys
import urllib.parse

SITE = "https://smabo-smartphone-robot.github.io"
BOOK = "smabo-robot-guide"
# chapter order: the site's sidebar. The startup procedure, a popup on the site, is written out in each chapter.
PAGES = ["smabo-app", "smabo-web", "smabo_face", "smabo_sensors", "audioproc", "imgproc",
         "base", "smabo-mcu", "hand", "neck", "mobile", "arm", "encmobile", "smabo-ros", "nav", "plan"]

astro, shots = sys.argv[1], sys.argv[2]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
img_dir = os.path.join(root, "images", "smabo")
book_dir = os.path.join(root, "books", BOOK)
os.makedirs(img_dir, exist_ok=True)
os.makedirs(book_dir, exist_ok=True)
index = json.load(open(os.path.join(shots, "index.json")))
# the emoji of each guide in the site's sidebar (astro.config.mjs)
EMOJI = {m.group(2): m.group(1) for m in re.finditer(
    r"label: '(\S+)\s[^']*'.*?slug: 'guides/([\w-]+)'", open(os.path.join(astro, "astro.config.mjs")).read())}


def read_ja(rel):
    """a Japanese page of the site (under docs/ja/ since 2026-12-31, when English became the default),
    with its /ja/ links made plain site paths again (link() puts /ja back for links to the site)"""
    text = open(os.path.join(astro, "src/content/docs/ja", rel)).read()
    return re.sub(r'(["(])/ja/', r"\1/", text)


def slug(page):
    return page.replace("_", "-")


def link(path):
    """a site path -> the chapter of this book (relative, so it needs no Zenn user name), else the site page"""
    m = re.fullmatch(r"/guides/([\w-]+)/?(?:#.*)?", path)
    if m and m.group(1) in PAGES:
        return "./" + slug(m.group(1))
    # a page is under /ja/ on the site; a file (an image, a PDF, an STL...) is not
    if re.search(r"\.\w+(?:[?#].*)?$", path.split("/")[-1]):
        return SITE + path
    return SITE + "/ja" + path


def heading_id(text):
    """the h2 id Starlight gives a heading (github-slugger)"""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def startup_steps(ids):
    """the startup page's lead line and the sections listed in a data-steps attribute, one level down (####)"""
    text = read_ja("guides/startup.md")
    body = re.match(r"---\n.*?\n---\n(.*)", text, re.S).group(1)
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    lead, sections = parts[0].strip(), dict(zip(parts[1::2], parts[2::2]))
    by_id = {heading_id(h): (h, b) for h, b in sections.items()}
    out = [lead]
    for i in ids.split(","):
        if i not in by_id:
            raise SystemExit(f"startup: no section {i}")
        h, b = by_id[i]
        out.append(f"#### {h}\n\n{b.strip()}")
    return "\n\n".join(out)


# images the site changed under the same name: the book copy gets a new name, since Zenn may keep
# serving the old image (see SMABO_SYNC.md 5). Bump the suffix when the site changes one again.
REVISED = {"/fritzing/png/arm.png": "_v3", "/fritzing/png/hand.png": "_v3", "/fritzing/png/neck.png": "_v3",
           # 2026-12-31: the wiring redrawn (SCL / SDA turn in an L, 3.3V the short way)
           "/fritzing/png/encmobile.png": "_v2", "/fritzing/png/nav.png": "_v2"}
# (the site's other images were renamed with hyphens on 2026-12-31, so they come in under new names)


# the rendered diagrams (tools/render.py) get this suffix in the book: the site redrew them (protocol 2,
# the server in smabo-app), and Zenn may keep serving an image replaced under the same name. Bump it
# when the site's diagrams change again.
DIAGRAM_REV = "_v3"
# diagrams redrawn since, with their own suffix (the others are unchanged; re-rendering only moves the
# dashed lines' animation). smabo-ros-sys-2: odom_node's label (smabo-app computes the odometry), then robot_manager in place of mode_manager (_v6), then smabo-mcu in place of smabo-esp32 (_v7), then redrawn with icons (_v8).
DIAGRAM_REVISED = {"smabo-ros-sys-2.png": "_v8"}
# the system diagram on each page (<page>-sys-<n>, all but smabo-ros's inside view above): redrawn with
# smabo-ros as an extension joined to the smabo body frame; _v6: smabo-esp32 renamed smabo-mcu; _v7: icons
SYSMAP_REV = "_v7"
# the roadmaps (<page>-rmap-<n>, roadmap-all): split into 基礎 / 変形 / 機能拡張, smabo-ros moved down;
# _v5: smabo-esp32 renamed smabo-mcu (スマホ+マイコン); _v6: redrawn (2026-12-31)
RMAP_REV = "_v6"


def diagram(name):
    """a rendered diagram's name in the book: <page>-<kind>-<n>.png -> <page>-<kind>-<n>_v3.png"""
    stem, ext = os.path.splitext(name)
    if name in DIAGRAM_REVISED:
        return stem + DIAGRAM_REVISED[name] + ext
    if "-sys-" in name:
        return stem + SYSMAP_REV + ext
    if "-rmap-" in name or name == "roadmap-all.png":
        return stem + RMAP_REV + ext
    return stem + DIAGRAM_REV + ext


def copy_image(src_rel, name=None):
    """copy a file under astro/public into images/smabo and return its Zenn path"""
    src_rel = urllib.parse.unquote(src_rel)
    name = (name or os.path.basename(src_rel)).replace(" ", "_")
    if src_rel in REVISED:
        stem, ext = os.path.splitext(name)
        name = stem + REVISED[src_rel] + ext
    src = os.path.join(astro, "public", src_rel.lstrip("/"))
    if os.path.getsize(src) > 3_000_000:
        raise SystemExit(f"over Zenn's 3 MB limit: {src}")
    shutil.copyfile(src, os.path.join(img_dir, name))
    return f"/images/smabo/{name}"


def convert(page):
    text = read_ja(f"guides/{page}.md")
    fm, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
    title = re.search(r'^title:\s*"?(.*?)"?$', fm, re.M).group(1)
    site_url = f"{SITE}/ja/guides/{page}/"

    # the startup popup link -> the listed startup steps, written out under the chapter's 起動手順 heading
    body = re.sub(r'「<a href="/guides/startup/" data-steps="([^"]*)">[^<]*</a>」の内容を実行してください。',
                  lambda m: startup_steps(m.group(1)), body)

    # JS diagrams and 3D viewers, in page order, become the rendered PNGs
    shots_left = list(index[page])
    blocks = re.compile(r'<div class="(?:rmap|sys)-wrap".*?</div>|<p>\s*<iframe.*?</iframe>\s*</p>', re.S)

    def block(m):
        name = shots_left.pop(0)
        src = m.group(0)
        if "<iframe" in src:                    # the recorded GIF (tools/record_assembly.py)
            alt = re.search(r'title="([^"]*)"', src).group(1)
            name = re.search(r'/assembly_movie/([\w-]+)\.html', src).group(1)
            # _v2: re-recorded with the camera turning to each part; _v3: the parts snap into place (2026-12-31).
            # A new name, so Zenn deploys the new GIF.
            gif = next((g for g in (f"asm_{name}_v3.gif", f"asm_{name}_v2.gif", f"asm_{name}.gif")
                        if os.path.exists(os.path.join(img_dir, g))), f"asm_{name}.gif")
            if not os.path.exists(os.path.join(img_dir, gif)):
                raise SystemExit(f"{page}: no GIF {gif}")
            return f"![{alt}](/images/smabo/{gif})"
        shutil.copyfile(os.path.join(shots, name), os.path.join(img_dir, diagram(name)))
        name = diagram(name)
        alt = re.search(r'aria-label="([^"]*)"', src)
        size = " =400x" if "-rmap-" in name else ""          # the roadmap is tall: keep it narrow
        return f"![{alt.group(1) if alt else ''}](/images/smabo/{name}{size})"

    body = blocks.sub(block, body)
    if shots_left:
        raise SystemExit(f"{page}: rendered images left over {shots_left}")

    # videos -> GIFs
    def video(m):
        name = re.search(r'/video/([^"]+)\.mp4', m.group(0)).group(1)
        if not os.path.exists(os.path.join(img_dir, name + ".gif")):
            raise SystemExit(f"{page}: no GIF for {name}")
        return f"![](/images/smabo/{name}.gif)"
    body = re.sub(r"<video.*?</video>", video, body, flags=re.S)

    # <img src=... width=N>
    body = re.sub(r'<img src="(/images/[^"]+)"(?: width="(\d+)")?\s*/?>',
                  lambda m: f"![]({copy_image(m.group(1))}{' =' + m.group(2) + 'x' if m.group(2) else ''})", body)
    # startup popup links -> the startup chapter
    body = re.sub(r'<a href="/guides/startup/"[^>]*>(.*?)</a>', r"[\1](/guides/startup/)", body)
    body = re.sub(r'<strong[^>]*>(.*?)</strong>', r"**\1**", body)

    # markdown links and images
    body = re.sub(r"\]\((/images/(?!smabo/)[^)\s]+)\)", lambda m: f"]({copy_image(m.group(1))})", body)
    body = re.sub(r"\]\((/fritzing/png/[^)\s]+)\)",
                  lambda m: f"]({copy_image(m.group(1), 'fritzing_' + os.path.basename(m.group(1)))})", body)
    body = re.sub(r"\]\((/(?!images/smabo/)[^)\s]*)\)", lambda m: f"]({link(m.group(1))})", body)

    # Starlight asides -> Zenn messages
    body = re.sub(r"^:::note\[(.*?)\]\s*$", r":::message\n**\1**\n", body, flags=re.M)
    body = re.sub(r"^:::caution\[(.*?)\]\s*$", r":::message alert\n**\1**\n", body, flags=re.M)
    body = re.sub(r"^:::note\s*$", ":::message", body, flags=re.M)
    body = re.sub(r"^:::caution\s*$", ":::message alert", body, flags=re.M)

    # <br>: kept inside table rows, a line break elsewhere
    lines = []
    for line in body.split("\n"):
        if not line.lstrip().startswith("|"):
            if re.fullmatch(r"\s*<br\s*/?>\s*", line):
                line = ""
            else:
                line = re.sub(r"<br\s*/?>\s*$", "  ", line)
                line = re.sub(r"<br\s*/?>", "  \n", line)
        lines.append(line)
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() + "\n"

    # 「ROS2」-> 「ROS 2」(the official spelling), outside code blocks and URLs
    parts = re.split(r"(```.*?```)", body, flags=re.S)
    body = "".join(p if p.startswith("```") else re.sub(r"(?<![A-Za-z0-9_/.-])ROS2(?![A-Za-z0-9_/.-])", "ROS 2", p)
                   for p in parts)

    # a blank line under an image followed by text (as in the Qiita series), since Zenn leaves little space there
    body = re.sub(r"^(!\[[^\n]*\]\([^\n]*\))\n\n(?=[^\s#!<:|`-])", r"\1\n<br>\n\n", body, flags=re.M)

    left = [t for t in re.findall(r"<(?!br\b)[a-zA-Z][^>]*>", body)
            if not re.search(r"`[^`]*" + re.escape(t), body)]
    if left:
        raise SystemExit(f"{page}: HTML left {left[:5]}")

    emoji = EMOJI.get(page)
    head = f'---\ntitle: "{emoji + " " if emoji else ""}{title}"\n---\n\n'
    open(os.path.join(book_dir, slug(page) + ".md"), "w").write(head + body)


def hero_clip(slides):
    """the top page's first clip (hero-slides), as its GIF (tools/to_gif.py, images/smabo/<clip>.gif)"""
    if not slides:
        raise SystemExit("introduction: no hero image or clips")
    _, clip, alt = slides.groups()
    if not os.path.exists(os.path.join(img_dir, clip + ".gif")):
        raise SystemExit(f"introduction: no GIF for {clip}")
    return f"![{alt}](/images/smabo/{clip}.gif)\n"


def introduction():
    """the first chapter: the site's top page (hero image, features) and the whole roadmap"""
    text = read_ja("index.md")
    hero = re.search(r'src=\\"(/images/[^\\]+)\\" alt=\\"([^\\]+)\\"', text)
    # since 2026-12-31 the top shows clips (hero-slides): the book has the first one as a GIF
    slides = re.search(r'data-dir=\\"/video/([^\\]+)/\\" data-clips=\\"([^,\\]+).*?aria-label=\\"([^\\]+)\\"', text)
    out = ['---\ntitle: "smabo とは"\n---\n',
           # the book does not include the site's design documents, so they are left out of the first sentence
           re.search(r'^description:\s*"(.*)"$', text, re.M).group(1).replace("製作ガイドと設計書", "製作ガイド") + "\n",
           f"![{hero.group(2)}]({copy_image(hero.group(1))})\n" if hero else hero_clip(slides)]
    for sec in re.findall(r"<h2>(.*?)</h2>(.*?)</div>\s*</div>|<h2>(.*?)</h2>\s*(.*?)\s*</div>", text, re.S):
        h, body, h2, plain = sec
        out.append(f"## {h or h2}\n")
        if h:
            name = re.search(r"/video/([^\"]+)\.mp4", body).group(1)
            cap = re.sub(r"</?small>", "", re.search(r"<p>(.*?)</p>", body).group(1))
            if not os.path.exists(os.path.join(img_dir, name + ".gif")):
                raise SystemExit(f"introduction: no GIF for {name}")
            out.append(f"{cap}\n\n![](/images/smabo/{name}.gif)\n")
        else:
            out.append(plain.strip() + "\n")
    shutil.copyfile(os.path.join(shots, "roadmap-all.png"), os.path.join(img_dir, diagram("roadmap-all.png")))
    out.append("## この本の進め方\n")
    out.append("この本は、以下のロードマップの順番に、smabo の作り方を解説します。\n"
               "上から順に進めていき、下の段の機能は、つながっている上の段の章を終えてから進めてください。\n")
    out.append(f"![smabo 製作ガイドのロードマップ図](/images/smabo/{diagram('roadmap-all.png')} =400x)\n")
    # the descriptions are the Japanese half of each GitHub repository's description
    org = "https://github.com/smabo-smartphone-robot"
    repos = [("smabo-app", "スマホアプリ（サーバー・顔・センサー・音声・画像処理）"),
             ("smabo-web", "操作・可視化 web アプリ"),
             ("smabo-mcu", "マイコンのファームウェア（既定はESP32）"),
             ("smabo-hardware", "3Dモデルと組み立て手順"),
             ("smabo-ros", "ROS 2 版（ナビゲーション・動作計画）"),
             ("smabo-sim", "シミュレータ"),
             ("smabo-protocol", "プロトコル定義（各リポジトリの写しを生成）"),
             ("smabo-smartphone-robot.github.io", "公式サイト（製作ガイド・設計書）")]
    out.append("## リポジトリ\n")
    out.append(f"smabo のソースコードと3Dモデルは、GitHub の [smabo-smartphone-robot]({org}) で公開しています。\n")
    out.append("| リポジトリ | 内容 |\n|---|---|\n" +
               "\n".join(f"| [{n}]({org}/{n}) | {d} |" for n, d in repos) + "\n")
    open(os.path.join(book_dir, "introduction.md"), "w").write("\n".join(out))


def chapter(page):
    """a chapter's front matter title and body"""
    text = open(os.path.join(book_dir, slug(page) + ".md")).read()
    title, body = re.match(r'---\ntitle: "(.*)"\n---\n\n(.*)', text, re.S).groups()
    return title, body


def restructure(pages):
    """the chapters start with 概要, as in the Qiita series (no 次回 section: Zenn shows the next chapter itself):
    - 必要な構成 and the ロードマップ section go; the chapters to do first go in a message under 概要
    - the system diagram in 概要 goes where 概要 has a GIF, else it moves to the bottom of 概要
    - the 次回 section (with the roadmap) goes
    - the same-network instruction goes in a message"""
    names = {chapter(p)[0].split(" ", 1)[-1]: slug(p) for p in pages}
    for page in pages:
        title, body = chapter(page)
        if page != "introduction":
            body = re.sub(r"^必要な構成：.*\n+", "", body)
            m = re.search(r"^## ロードマップ\n\n本ページは、以下ロードマップ「[^」\n]*」のガイドページです。\n\n"
                          r"(?:また、(本ページは[^\n]*)\n\n)?!\[[^\n]*\]\(/images/smabo/[^\n]*-rmap-[^\n]*\)\n+",
                          body, re.M)
            if not m:
                raise SystemExit(f"{page}: roadmap section not found")
            rest = body[m.end():]
            o = re.search(r"^## 概要\n.*?(?=^## )", rest, re.M | re.S)
            if not o:
                raise SystemExit(f"{page}: 概要 section not found")
            top = o.group(0).strip()
            sysfig = re.search(r"\n*(!\[smabo システム構成図[^\]]*\]\([^)]*\))(?:\n<br>)?", top)
            if sysfig:
                top = top[:sysfig.start()] + top[sysfig.end():]
                if ".gif" not in top:
                    top = top.rstrip() + "\n\n" + sysfig.group(1)
            if m.group(1):
                note = re.sub(r"「([^」\[]+)」", lambda n: f"「[{n.group(1)}](./{names[n.group(1)]})」"
                              if n.group(1) in names else n.group(0), m.group(1))
                top = top.replace("## 概要\n\n", f"## 概要\n\n:::message\n{note}\n:::\n\n", 1)
            body = top + "\n\n" + (rest[:o.start()] + rest[o.end():]).strip()
            n = re.search(r"^## 次回\n", body, re.M)
            if not n or re.search(r"^## ", body[n.end():], re.M):
                raise SystemExit(f"{page}: 次回 is not the last section")
            body = body[:n.start()].strip()
        body = re.sub(r"^(\*\*スマホ、PC、ESP32は全て「同一ネットワーク」に接続した状態で、以下手順を実行してください。\*\*)$",
                      r":::message\n\1\n:::", body.strip(), flags=re.M)
        open(os.path.join(book_dir, slug(page) + ".md"), "w").write(f'---\ntitle: "{title}"\n---\n\n{body}\n')


for p in PAGES:
    convert(p)
introduction()
# the chapters are reworked once all are written (the 概要 message links to the other chapters)
restructure(["introduction"] + PAGES)
# restructure() drops most rendered diagrams (the roadmaps, the system diagrams under a GIF): remove their
# copies, keeping each page-top roadmap (<page>-rmap-0), which the Qiita series (qiita-content) uses
used = "".join(open(os.path.join(book_dir, slug(p) + ".md")).read() for p in ["introduction"] + PAGES)
for f in os.listdir(img_dir):
    if re.fullmatch(r"[\w-]+-(?:rmap|sys)-\d+_v\d+\.png", f) and f not in used and "-rmap-0" + RMAP_REV not in f:
        os.remove(os.path.join(img_dir, f))

chapters = "\n".join(f"  - {slug(p)}" for p in ["introduction"] + PAGES)
open(os.path.join(book_dir, "config.yaml"), "w").write(f"""title: "手のひらサイズのスマホロボット smabo ― 工具なし・3Dプリント・ESP32・ROS 2"
summary: |
  本bookは、手のひらサイズのスマホロボット「smabo」の作り方について解説しています。

  smaboには、以下のような特徴があります。
  - 🧩 各パーツをブロックのように、完全工具不要でつけ外し可能
  - 📱 お手持ちのスマホをロボットのセンサとして使用可能

  工具不要で組み立て可能なので、初学者の方にもピッタリなロボットです！✨
topics: ["robot", "ros2", "esp32", "python", "3dprinter"]
published: true
price: 0
chapters:
{chapters}
""")

print("chapters:", len(PAGES))

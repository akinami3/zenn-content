"""Record the site's 3D assembly viewers (assembly_movie/*.html) as webm clips.

    python3 tools/record_assembly.py <out dir> <name> [<name> ...]

Assembly pages: press Replay and record until it finishes.
*_joint_range pages: sweep each joint 0 -> max -> min -> 0 with its slider.
Prints "<name> <start s> <end s> <webm>" for cutting with ffmpeg.
"""
import os, sys, time
from playwright.sync_api import sync_playwright

out, names = sys.argv[1], sys.argv[2:]
W, H = 960, 600
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    for name in names:
        d = os.path.join(out, name)
        os.makedirs(d, exist_ok=True)
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
        ctx = b.new_context(viewport={"width": W, "height": H}, record_video_dir=d, record_video_size={"width": W, "height": H})
        t0 = time.time()
        pg = ctx.new_page()
        pg.goto(f"http://localhost:4321/assembly_movie/{name}.html")
        pg.wait_for_timeout(4000)                       # models load
        if name.endswith("_joint_range"):
            start = time.time() - t0
            n = pg.locator("input[type=range]").count()
            for i in range(n):
                lo, hi = pg.evaluate(f"() => {{ const e = document.querySelectorAll('input[type=range]')[{i}]; return [+e.min, +e.max]; }}")
                path = [0] + [hi * k / 20 for k in range(1, 21)] + [hi - (hi - lo) * k / 40 for k in range(1, 41)] + [lo - lo * k / 20 for k in range(1, 21)]
                for v in path:
                    pg.evaluate(f"""() => {{ const e = document.querySelectorAll('input[type=range]')[{i}];
                        Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(e, '{round(v)}');
                        e.dispatchEvent(new Event('input', {{bubbles: true}})); }}""")
                    pg.wait_for_timeout(40)
            pg.wait_for_timeout(300)
        else:
            pg.click("#playBtn")
            start = time.time() - t0
            pg.wait_for_timeout(1000)
            pg.wait_for_function("() => document.querySelector('#playBtn').textContent.includes('Replay')", timeout=180000)
            pg.wait_for_timeout(1200)                   # the last part settles
        end = time.time() - t0
        path = pg.video.path()
        ctx.close()
        print(name, f"{start:.2f}", f"{end:.2f}", path, flush=True)
    b.close()

"""Render the site's JS diagrams and the 3D assembly viewers of each guide as PNGs (light theme)."""
import sys, json
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]
PAGES = "smabo-brain smabo-web smabo-app smabo_face smabo_sensors audioproc imgproc base smabo-esp32 hand neck mobile arm encmobile brainros nav plan startup".split()
res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    ctx = b.new_context(viewport={"width": 1100, "height": 900}, color_scheme="light", device_scale_factor=2)
    pg = ctx.new_page()
    for f in PAGES:
        pg.goto(f"http://localhost:4321/guides/{f}/")
        pg.evaluate("() => { document.documentElement.dataset.theme = 'light'; const s = document.createElement('style'); s.textContent = 'astro-dev-toolbar{display:none!important}'; document.head.appendChild(s); }")
        pg.wait_for_timeout(2500)
        els = pg.locator("main .rmap-wrap, main .sys-wrap, main iframe")
        out = []
        for i in range(els.count()):
            e = els.nth(i)
            kind = e.evaluate("e => e.tagName === 'IFRAME' ? 'asm' : e.classList.contains('rmap-wrap') ? 'rmap' : 'sys'")
            e.scroll_into_view_if_needed()
            pg.wait_for_timeout(6000 if kind == "asm" else 600)
            name = f"{f}-{kind}-{i}.png"
            e.screenshot(path=f"{OUT}/{name}")
            out.append(name)
        res[f] = out
        print(f, out, flush=True)
    b.close()
json.dump(res, open(OUT + "/index.json", "w"), indent=1)

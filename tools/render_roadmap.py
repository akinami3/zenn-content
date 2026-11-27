"""Render the whole roadmap with no node highlighted (for the book's first chapter)."""
import sys
from playwright.sync_api import sync_playwright
out = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_context(viewport={"width": 1100, "height": 900}, color_scheme="light", device_scale_factor=2).new_page()
    def strip_active(route):
        r = route.fetch()
        route.fulfill(response=r, body=r.text().replace('data-active="brain"', 'data-active=""', 1))
    pg.route("**/guides/smabo-brain/", strip_active)
    pg.goto("http://localhost:4321/guides/smabo-brain/")
    pg.evaluate("() => { document.documentElement.dataset.theme = 'light'; const s = document.createElement('style'); s.textContent = 'astro-dev-toolbar{display:none!important}'; document.head.appendChild(s); }")
    pg.wait_for_timeout(2500)
    pg.locator("main .rmap-wrap").first.screenshot(path=out)
    b.close()

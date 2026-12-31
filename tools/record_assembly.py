"""Record the site's 3D assembly viewers (assembly_movie/*.html) as webm clips.

    python3 tools/record_assembly.py <out dir> <name> [<name> ...]

Assembly pages: place the parts one by one. Before each part the camera turns to look
at the face it goes into (from 40 degrees to the side, so the slide is seen), and when
the assembly is complete it circles the model once. The page is served with a small
hook (window.__asm) so the script can reach the viewer's camera and parts; the site's
files are not changed.
*_joint_range pages: sweep each joint 0 -> max -> min -> 0 with its slider.
Prints "<name> <start s> <end s> <webm>" for cutting with ffmpeg.
"""
import os, sys, time, urllib.request
from playwright.sync_api import sync_playwright

# the site's dev server (SITE=http://localhost:4322 to use another one), as in render.py
SITE = os.environ.get("SITE", "http://localhost:4321")

# the viewer's variables, as written in the template and in the bundled (minified) pages
HOOKS = [("\nanimate();\n",
          "\nwindow.__asm={controls,parts,root,jumpTo,N,get playhead(){return playhead}};\nanimate();\n"),
         ('Gh();addEventListener("resize"',
          'window.__asm={controls:Tn,parts:nc,root:tc,jumpTo:Ki,N:Mt,get playhead(){return rt}};'
          'Gh();addEventListener("resize"')]

# runs in the page: the camera moves and the steps, resolved when the orbit ends
SEQUENCE = """async () => {
  const A = window.__asm, cam = A.controls.object, D2R = Math.PI / 180;
  const R = cam.position.length(), ELEV = Math.asin(cam.position.y / R) / D2R;
  const frame = () => new Promise(r => requestAnimationFrame(r));
  const wait = ms => new Promise(r => setTimeout(r, ms));
  let az = Math.atan2(cam.position.x, cam.position.z) / D2R, el = ELEV;
  const put = () => {
    cam.position.set(R * Math.cos(el * D2R) * Math.sin(az * D2R), R * Math.sin(el * D2R),
                     R * Math.cos(el * D2R) * Math.cos(az * D2R));
    cam.lookAt(A.controls.target);
  };
  const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
  async function turn(toAz, toEl, secPer90) {
    const a0 = az, e0 = el, d = Math.max(Math.abs(toAz - a0), Math.abs(toEl - e0));
    if (d < 3) return;
    const ms = Math.max(350, d / 90 * secPer90 * 1000), t0 = performance.now();
    for (;;) {
      const t = Math.min((performance.now() - t0) / ms, 1);
      az = a0 + (toAz - a0) * ease(t); el = e0 + (toEl - e0) * ease(t); put();
      if (t >= 1) break;
      await frame();
    }
  }
  document.getElementById('playBtn').click(); A.jumpTo(0);   // empty, ready to place part 1
  put(); await wait(500);
  const q = A.root.quaternion;
  for (let i = 0; i < A.N; i++) {
    const d = A.parts[i].exploded.clone().applyQuaternion(q).normalize();   // where the part comes from
    let toAz = az, toEl = ELEV;
    if (i > 0 && Math.abs(d.y) > 0.7) {
      toEl = d.y > 0 ? 50 : -20;                       // from above / below
    } else if (i > 0) {
      const face = Math.atan2(d.x, d.z) / D2R;          // the face it goes into, 40 degrees to the side
      const cands = [face - 40, face + 40].map(c => c + 360 * Math.round((az - c) / 360));
      toAz = cands.reduce((b, c) => Math.abs(c - az) < Math.abs(b - az) ? c : b);
    }
    await turn(toAz, toEl, 0.9);
    A.jumpTo(i + 1);
    while (A.playhead < i + 1) await frame();
    await wait(250);
  }
  await wait(400);
  await turn(az, ELEV, 0.9);
  const a0 = az, t0 = performance.now(), ms = 6000;    // one full turn around the finished model
  for (;;) {
    const t = Math.min((performance.now() - t0) / ms, 1);
    az = a0 + 360 * ease(t); put();
    if (t >= 1) break;
    await frame();
  }
  await wait(500);
}"""


def hooked(route):
    html = urllib.request.urlopen(route.request.url).read().decode()
    for old, new in HOOKS:
        if html.count(old) == 1:
            route.fulfill(body=html.replace(old, new), content_type="text/html")
            return
    raise SystemExit(f"no hook point in {route.request.url}")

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
        if not name.endswith("_joint_range"):
            pg.route(f"**/assembly_movie/{name}.html", hooked)
        pg.goto(f"{SITE}/assembly_movie/{name}.html")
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
            pg.wait_for_function("() => window.__asm && window.__asm.parts.length", timeout=30000)
            start = time.time() - t0
            pg.evaluate(SEQUENCE)
        end = time.time() - t0
        path = pg.video.path()
        ctx.close()
        print(name, f"{start:.2f}", f"{end:.2f}", path, flush=True)
    b.close()

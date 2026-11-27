"""Make a GIF under Zenn's 3 MB limit from a video (the site's mp4, or a webm from record_assembly.py).

    python3 tools/to_gif.py <video> <out.gif> [--start S --end E] [--width W]

Tries smaller sizes, frame rates and palettes in turn until the GIF is under 2.9 MB.
--width is the widest to try (default 480; 800 for wide screen recordings such as plan_web).
"""
import argparse, os, subprocess

LIMIT = 2_900_000
# (width scale, fps, colours), best first; width scale multiplies --width
LADDER = [(1, 10, 256), (1, 10, 128), (1, 8, 256), (1, 8, 128),
          (.9, 8, 256), (.9, 8, 128), (.83, 8, 128), (.83, 6, 256),
          (.75, 8, 128), (.67, 8, 64), (.58, 6, 48)]

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("out")
ap.add_argument("--start", type=float); ap.add_argument("--end", type=float)
ap.add_argument("--width", type=int, default=480)
a = ap.parse_args()
cut = (["-ss", str(a.start)] if a.start is not None else []) + (["-to", str(a.end)] if a.end is not None else [])
for k, fps, colours in LADDER:
    w = int(a.width * k) // 2 * 2
    vf = (f"fps={fps},scale={w}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors={colours}:stats_mode=diff[p];"
          "[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", *cut, "-i", a.video, "-vf", vf, "-loop", "0", a.out], check=True)
    size = os.path.getsize(a.out)
    if size < LIMIT:
        print(f"{a.out}: {w}px {fps}fps {colours} colours, {size // 1024} KB")
        break
else:
    raise SystemExit(f"{a.out}: still {size // 1024} KB")

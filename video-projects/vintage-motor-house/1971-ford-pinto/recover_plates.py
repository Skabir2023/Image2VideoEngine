#!/usr/bin/env python3
"""One-off: recover the plates already generated in the live Meta AI chat.

Meta AI ships each generated picture as `<img loading="lazy">` with **no src** until the tile has
been scrolled into view, so `tools/shoot_plates.py` sees only the two or three most recent ones.
This walks every media tile, brings it into view, waits for the src to appear, reads the url and
its alt timestamp, then saves them in send order against the plate table.
"""
import importlib.util
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("sp", ROOT / "tools" / "shoot_plates.py")
sp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sp)

FILM = ROOT / "video-projects/vintage-motor-house/1971-ford-pinto"
STILLS = FILM / "stills"

TILES = ("() => Array.from(document.querySelectorAll('img[data-testid=ur-image-tile]'))"
         ".map((i,k) => k + '|' + (i.alt||'') + '|' + (i.src||''))")
INTO_VIEW = ("(k) => { const a = document.querySelectorAll('img[data-testid=ur-image-tile]');"
             " if (a[k]) a[k].scrollIntoView({block:'center'}); return a.length }")

b = sp.Bridge()
sp.pick_tab(b)
first = sp.js(b, TILES).count("|")
print(f"{first} media tile(s) in the chat", flush=True)

rows = []
for k in range(first):
    sp.js(b, f"() => {{ const a = document.querySelectorAll('img[data-testid=ur-image-tile]');"
             f" if (a[{k}]) a[{k}].scrollIntoView({{block:'center'}}); return 1 }}")
    src, alt = "", ""
    for _ in range(12):
        time.sleep(1.2)
        got = sp.js(b, f"() => {{ const i = document.querySelectorAll('img[data-testid=ur-image-tile]')[{k}];"
                       f" return i ? (i.alt||'') + '|' + (i.src||'') : '' }}")
        alt, _, src = got.partition("|")
        if src.startswith("http"):
            break
    rows.append((alt, src, k))
    print(f"  {k}: {alt} → {'yes' if src else 'NO SRC'}", flush=True)

have = [(a, s) for a, s, _ in rows if s.startswith("http")]
have.sort()  # alt carries gallery/image_YYYYMMDD_HHMMSS.webp, so this is send order
print(f"{len(have)} of {len(rows)} tile(s) yielded a url")

# prompt order in the chat: plate 1 twice (the killed run, then the restart), then 2, 3, 4, 5
order = ["01-rear-quarter.png", "01-rear-quarter.png", "02-rear-bumper.png",
         "03-front-quarter.png", "04-side-profile.png", "05-behind-axle.png"]
if len(have) == 5:
    order = order[1:]
if len(have) > len(order):
    sys.exit(f"{len(have)} images but only {len(order)} prompts — check the chat by hand")

for (alt, src), name in zip(have, order):
    out = STILLS / name
    if out.exists() and out.stat().st_size > 20000:
        print(f"  have {name}")
        continue
    raw = STILLS / (out.stem + ".src.webp")
    sp.fetch_image(b, src, raw)
    w, h = sp.to_still(raw, out)
    print(f"  saved {name} ← {alt} ({w}×{h} → 1080×1920, {out.stat().st_size // 1024} kB)")

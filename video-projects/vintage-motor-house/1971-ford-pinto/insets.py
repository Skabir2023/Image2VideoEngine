#!/usr/bin/env python3
"""Add the three motion graphics to the built compositions.

`tools/scene_builder.py` owns the scenes; this adds the places where a number has to move on
screen, because a photograph cannot say "one and a half million". Each is injected into the
already-built HTML as its own layer plus GSAP lines on the scene's existing timeline, so they are
seek-safe like everything else: no rAF, no timers, one paused master.

  s00  the thumbnail    the headline and the 1,500,000 tally, drawn at frame 0 and held — this is
                        the frame the page posts, so nothing in it may still be arriving
  s06  the recall       1,500,000 counts up over a 15-bar tally, 1 bar = 100,000 cars
  s08  the charge       the state's three counts wipe in, one by one

Run it after `tools/scene_builder.py`; it is idempotent (a scene that already carries an inset is
left alone) and it re-applies if you rebuild the scenes.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CSS = """
  #inset { position: absolute; inset: 0; z-index: 2; color: #F5EFE6; pointer-events: none; }
  #inset .panel { position: absolute; left: 0; right: 0; top: 1030px; bottom: 0;
    background: linear-gradient(180deg, rgba(5,5,6,0) 0%, rgba(5,5,6,0.86) 9%, rgba(5,5,6,0.94) 26%, rgba(5,5,6,0.94) 100%); }
  #inset .ik { position: absolute; left: 68px; font: 700 30px/1 'JetBrains Mono', monospace;
    letter-spacing: 0.28em; color: rgba(245,239,230,0.82); text-shadow: 0 2px 18px rgba(0,0,0,0.92); }
  #inset .num { position: absolute; left: 64px; font: 400 168px/1 'Anton', sans-serif;
    letter-spacing: -0.01em; font-variant-numeric: tabular-nums; text-shadow: 0 8px 44px rgba(0,0,0,0.9); }
  #inset .bars { position: absolute; left: 68px; height: 190px; }
  #inset .bar { position: absolute; bottom: 0; width: 26px; background: #E8412B;
    transform-origin: 50% 100%; will-change: transform; }
  #inset .barlab { position: absolute; left: 68px; font: 700 25px/1 'JetBrains Mono', monospace;
    letter-spacing: 0.24em; color: rgba(245,239,230,0.66); text-shadow: 0 2px 16px rgba(0,0,0,0.9); }
  #inset .row { position: absolute; left: 68px; width: 760px; height: 84px; }
  #inset .rn { position: absolute; left: 0; top: 0; font: 400 60px/1 'Anton', sans-serif; color: #E8412B; }
  #inset .rl { position: absolute; left: 116px; top: 16px; font: 700 30px/1 'JetBrains Mono', monospace;
    letter-spacing: 0.22em; text-shadow: 0 2px 18px rgba(0,0,0,0.92); }
  #inset .rr { position: absolute; left: 0; bottom: 0; width: 760px; height: 2px;
    background: rgba(245,239,230,0.34); transform-origin: 0 50%; }
"""

# The thumbnail's own layer. It sits above #fg so it can own the whole frame: a top scrim for the
# headline, a bottom scrim for the tally, and no entrance at all — every value is at its final
# position on frame 0, because frame 0 is the picture the page posts.
THUMB_CSS = """
  #thumb { position: absolute; inset: 0; z-index: 4; color: #F5EFE6; pointer-events: none; }
  #thumb .t-top { position: absolute; left: 0; right: 0; top: 0; height: 900px;
    background: linear-gradient(180deg, rgba(5,5,6,0.90) 0%, rgba(5,5,6,0.80) 34%,
      rgba(5,5,6,0.62) 58%, rgba(5,5,6,0.20) 78%, rgba(5,5,6,0) 100%); }
  #thumb .t-bot { position: absolute; left: 0; right: 0; bottom: 0; height: 540px;
    background: linear-gradient(0deg, rgba(5,5,6,0.97) 0%, rgba(5,5,6,0.90) 44%,
      rgba(5,5,6,0.30) 78%, rgba(5,5,6,0) 100%); }
  #thumb .t-kick { position: absolute; left: 68px; top: 138px; font: 700 32px/1 'JetBrains Mono', monospace;
    letter-spacing: 0.30em; color: rgba(245,239,230,0.90); text-shadow: 0 2px 20px rgba(0,0,0,0.95); }
  #thumb .t-b1 { position: absolute; left: 62px; top: 194px; font: 400 134px/0.92 'Anton', sans-serif;
    letter-spacing: -0.005em; text-shadow: 0 6px 40px rgba(0,0,0,0.92); }
  #thumb .t-b2 { position: absolute; left: 62px; top: 326px; font: 400 208px/0.90 'Anton', sans-serif;
    letter-spacing: -0.005em; color: #E8412B; text-shadow: 0 8px 44px rgba(0,0,0,0.90); }
  #thumb .t-rule { position: absolute; left: 68px; top: 548px; width: 190px; height: 4px; background: #E8412B; }
  #thumb .t-num { position: absolute; left: 64px; top: 1424px; font: 400 172px/1 'Anton', sans-serif;
    font-variant-numeric: tabular-nums; text-shadow: 0 8px 44px rgba(0,0,0,0.92); }
  #thumb .t-bars { position: absolute; left: 68px; top: 1648px; height: 150px; width: 950px; }
  #thumb .t-bar { position: absolute; bottom: 0; width: 34px; background: #E8412B; }
  #thumb .t-lab { position: absolute; left: 68px; top: 1830px; font: 700 26px/1 'JetBrains Mono', monospace;
    letter-spacing: 0.22em; color: rgba(245,239,230,0.78); text-shadow: 0 2px 16px rgba(0,0,0,0.9); }
"""


def build_thumb(dur: float) -> tuple[str, str]:
    """The thumbnail: the headline, the number and the tally, complete on frame 0.

    `dur` is one second — scene 0 — so the film opens on this exact frame. Nothing here is
    animated: the plate behind it pushes, and that is enough life for a card a viewer sees once,
    at 200 px wide, in a feed.
    """
    bars = "".join(
        f'<div class="t-bar" style="left:{i * 65}px;height:96px"></div>'
        for i in range(15))
    html = f"""
  <div id="thumb" class="clip" data-start="0" data-duration="{dur:.6f}" data-track-index="2">
    <div class="t-top"></div>
    <div class="t-bot"></div>
    <div class="t-kick">1971 &middot; FORD PINTO</div>
    <div class="t-b1">FORD CALLED IT</div>
    <div class="t-b2">VOLUNTARY</div>
    <div class="t-rule"></div>
    <div class="t-num">1,500,000</div>
    <div class="t-bars">{bars}</div>
    <div class="t-lab">PINTOS RECALLED &middot; 3 HOMICIDE COUNTS</div>
  </div>"""
    return html, ""


def build_s05(dur: float) -> tuple[str, str]:
    """The recall: 1,500,000 cars, counted, over fifteen bars of 100,000 each."""
    bars = "".join(
        f'<div class="bar" style="left:{i * 46}px;height:{96 + (i * 37) % 94}px"></div>'
        for i in range(15))
    html = f"""
  <div id="inset" class="clip" data-start="0" data-duration="{dur:.6f}" data-track-index="2">
    <div class="panel"></div>
    <div class="ik" id="i-kick" style="top:1096px">VEHICLES RECALLED</div>
    <div class="num" id="i-num" style="top:1150px">0</div>
    <div class="bars" id="i-bars" style="top:1400px">{bars}</div>
    <div class="barlab" id="i-lab" style="top:1626px">15 BARS &middot; 100,000 CARS EACH</div>
  </div>"""
    js = """
  // inset — the recall, counted. One paused timeline: no rAF, no timer.
  const NUM = { v: 0 };
  const fmt = (n) => String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g, ',');
  // scene-relative: the roll locks on "million" (14.281 - 12.417 = 1.864)
  TX.words(tl, $('i-kick'), 0.90, 0.05);
  tl.to(NUM, { v: 1500000, duration: 1.10, ease: 'power2.out',
               onUpdate: () => { $('i-num').textContent = fmt(Math.round(NUM.v / 1000) * 1000); } }, 0.78);
  tl.fromTo($('i-bars').children,
            { scaleY: 0 }, { scaleY: 1, duration: 0.42, ease: 'power3.out', stagger: 0.042 }, 0.84);
  TX.words(tl, $('i-lab'), 1.96, 0.05);
"""
    return html, js


def build_s07(dur: float) -> tuple[str, str]:
    """The charge: three counts of reckless homicide, wiped in one at a time."""
    rows = ""
    for i, top in enumerate((1266, 1386, 1506)):
        rows += (f'\n    <div class="row" id="i-row{i}" style="top:{top}px">'
                 f'<div class="rn">0{i + 1}</div>'
                 f'<div class="rl">RECKLESS HOMICIDE</div>'
                 f'<div class="rr"></div></div>')
    html = f"""
  <div id="inset" class="clip" data-start="0" data-duration="{dur:.6f}" data-track-index="2">
    <div class="panel"></div>{rows}
    <div class="ik" id="i-lab" style="top:1622px;color:rgba(245,239,230,0.66)">SEPTEMBER 1978 &middot; THE STATE'S THREE COUNTS</div>
  </div>"""
    js = """
  // scene-relative: "charged" is at 18.443 - 17.567 = 0.876, so the rows follow it
  TX.words(tl, $('i-lab'), 0.80, 0.04);
  for (let i = 0; i < 3; i++) {
    const row = $('i-row' + i), at = 0.90 + i * 0.10;
    tl.fromTo(row, { x: -46, autoAlpha: 0 }, { x: 0, autoAlpha: 1, duration: 0.26, ease: 'power3.out' }, at);
    tl.fromTo(row.querySelector('.rr'), { scaleX: 0 }, { scaleX: 1, duration: 0.30, ease: 'power3.out' }, at + 0.05);
  }
"""
    return html, js


INSETS = {
    "s00-thumb": (build_thumb, 0),
    "s06-recalled": (build_s05, 72),
    "s08-charged": (build_s07, 76),
}


def inject(path: Path, make, panel_at: int) -> bool:
    src = path.read_text(encoding="utf-8")
    if 'id="inset"' in src or 'id="thumb"' in src:
        return False
    m = re.search(r'data-duration="([\d.]+)"', src)
    dur = float(m.group(1))
    html, js = make(dur)
    src = src.replace("\n</style>",
                      (CSS + (THUMB_CSS if make is build_thumb else "")) + "\n</style>", 1)
    # its own clip layer, straight after #fg closes and before the leak
    src = src.replace('\n  <div id="leak"', html + '\n  <div id="leak"', 1)
    # ride the scene's timeline, before the seam so the seam owns the last frame
    src = src.replace("\n  SEAM.blur(", js + "\n  SEAM.blur(", 1)
    if ('id="inset"' not in src and 'id="thumb"' not in src) or 'SEAM.blur(' not in src:
        sys.exit(f"{path.name}: the build shape changed — inset anchors not found")
    path.write_text(src, encoding="utf-8")
    return True


def main() -> None:
    film = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
    added = 0
    for stem, (make, panel_at) in INSETS.items():
        p = film / "compositions" / f"{stem}.html"
        if not p.exists():
            sys.exit(f"no composition {p} — build the scenes first")
        if inject(p, make, panel_at):
            print(f"  inset  {p.name}")
            added += 1
        else:
            print(f"  have   {p.name}")
    print(f"{added} inset(s) added")


if __name__ == "__main__":
    main()

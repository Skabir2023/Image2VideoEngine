#!/usr/bin/env python3
"""1987 Cadillac Allanté — Flown In By Jet, Killed By Cadillac — the scored card as scene 0.

`tools/scene_builder.py` owns the scenes; this adds the one layer a photograph cannot carry: the
words of the thumbnail. They are **read from `qa/thumb.json`**, which `tools/thumbs.py` writes when
the card is designed and scored — so the film cannot draw a headline that was never measured, and
the card on screen is the card that passed the gate. Nothing here is written twice.

  s00  the card    headline, number and tally, drawn at frame 0 and held. This is the frame the
                   page posts, so nothing in it may still be arriving.

Run it after `tools/scene_builder.py`; it is idempotent (a scene that already carries the card is
left alone) and it re-applies if you rebuild the scenes. It refuses to build under the gate, which
is the point: a film is not built on a thumbnail nobody scored.
"""
from __future__ import annotations

import html as html_mod
import json
import re
import sys
from pathlib import Path

FILM = Path(__file__).resolve().parent        # this file lives in the film it draws

# The card's own layer. Above #fg so it owns the whole frame: a top scrim for the headline, a
# bottom scrim for the tally, and no entrance at all — every value is at its final position on
# frame 0, because frame 0 is the picture the page posts.
#
# The top scrim holds 0.62 alpha at the foot of the 208 px line. That number is not taste: with
# 0.14 there the words sat on bare sky and `tools/thumbs.py` failed the card at 64.9, correctly.
THUMB_CSS = """
  #thumb { position: absolute; inset: 0; z-index: 6; color: #F5EFE6; pointer-events: none; }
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


def card(film: Path) -> dict:
    """The scored card: its words and the score that let it through.

    One file, one owner. `tools/thumbs.py` writes `qa/thumb.json`; this reads it and refuses to
    build on anything under the gate, so there is no path from "unscored" to "rendered".
    """
    p = film / "qa" / "thumb.json"
    if not p.is_file():
        raise SystemExit(
            f"no scored card: {p} is missing.\n"
            f"  design it first: python3 tools/thumbs.py {film} --plate stills/<hero>.png "
            "--kicker … --line1 … --line2 …")
    data = json.loads(p.read_text(encoding="utf-8"))
    gate = float(data.get("gate", 90.0))
    chosen = data.get("chosen", "")
    score = next((c["score"] for c in data.get("candidates", [])
                  if c.get("plate") == chosen), None)
    if score is None:
        raise SystemExit(f"{p}: no score for the chosen plate {chosen!r}")
    if score < gate:
        raise SystemExit(
            f"the card scores {score} / 100, under the gate {gate:.0f}.\n"
            f"  see plan/THUMBNAIL.md for the three weakest metrics and what to change;\n"
            f"  change the design, re-score, then build.")
    words = data.get("words", {})
    if not (words.get("line1") or words.get("line2")):
        raise SystemExit(f"{p}: the card has no words")
    return {"score": score, "plate": chosen, "words": words}


def build_thumb(dur: float) -> tuple[str, str]:
    """The card, complete on frame 0, from the words that were scored."""
    w = card(FILM)
    words = w["words"]
    e = lambda k: html_mod.escape((words.get(k) or "").strip())

    kick = f'\n    <div class="t-kick">{e("kicker")}</div>' if e("kicker") else ""
    b1 = f'\n    <div class="t-b1">{e("line1")}</div>' if e("line1") else ""
    b2 = f'\n    <div class="t-b2">{e("line2")}</div>' if e("line2") else ""
    rule = '\n    <div class="t-rule"></div>' if (b1 or b2) else ""

    tally = ""
    if e("number"):
        bars = "".join(f'<div class="t-bar" style="left:{i * 65}px;height:96px"></div>'
                       for i in range(15))
        tally = (f'\n    <div class="t-bot"></div>'
                 f'\n    <div class="t-num">{e("number")}</div>'
                 f'\n    <div class="t-bars">{bars}</div>')
    lab = f'\n    <div class="t-lab">{e("label")}</div>' if e("label") else ""

    html = f"""
  <div id="thumb" class="clip" data-start="0" data-duration="{dur:.6f}" data-track-index="6">
    <div class="t-top"></div>{tally}{kick}{b1}{b2}{rule}{lab}
  </div>"""
    return html, ""


INSETS = {
    "s00-thumb": (build_thumb, 0),
}


def inject(path: Path, make, panel_at: int) -> bool:
    src = path.read_text(encoding="utf-8")
    if 'id="thumb"' in src:
        return False
    m = re.search(r'data-duration="([\d.]+)"', src)
    dur = float(m.group(1))
    html, js = make(dur)
    src = src.replace("\n</style>", THUMB_CSS + "\n</style>", 1)
    # its own clip layer, straight after #fg closes and before the leak
    src = src.replace('\n  <div id="leak"', html + '\n  <div id="leak"', 1)
    # ride the scene's timeline, before the seam so the seam owns the last frame
    src = src.replace("\n  SEAM.blur(", js + "\n  SEAM.blur(", 1)
    if 'id="thumb"' not in src or 'SEAM.blur(' not in src:
        sys.exit(f"{path.name}: the build shape changed — card anchors not found")
    path.write_text(src, encoding="utf-8")
    return True


def main() -> None:
    film = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else FILM
    if film != FILM:
        sys.exit(f"this insets.py belongs to {FILM.name}, not {film.name} — run the film's own copy")
    c = card(film)
    print(f"  card  {c['score']} / 100  {c['plate']}")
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

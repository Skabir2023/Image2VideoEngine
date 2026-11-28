#!/usr/bin/env python3
"""The card layer — scene 0 of every film, drawn by the engine, not by a template.

    python3 tools/thumbs.py <film> card          # the way a person runs this
    python3 tools/thumb_card.py <film>           # the same thing, directly

`tools/scene_builder.py` calls this at the end of every build, for every film, whatever template
it came from: a film opens on its own thumbnail by construction, and no film folder has to carry a
copy of this code. `tools/render-all.sh` then cuts frame 0 to `thumbnail/thumbnail.jpg`.

What it reads, and refuses:

  * `qa/thumb.json` — the plate, the words and the score written by `tools/thumbs.py` when the
    card was designed at plate time. **Missing: the build continues without a card and says so**
    (the films built before this existed have no file). **Under the gate: the build stops.** A film
    is not built on a thumbnail nobody scored, and this is where that is enforced.
  * `compositions/<scene 0>.html` — the scene the builder just wrote. Scene 0 must be the 60-frame
    card shot; a card drawn onto a longer scene is refused, because then the thumbnail frame is not
    the first second of the film.

The layer is inserted between `/* thumb-card:begin */` … `:end` markers, so re-applying it
replaces the old card instead of leaving two, and a scene that has no card yet gets one. Every
value on the card is at its final position on frame 0 — frame 0 is the picture the page posts, so
nothing may still be arriving there.
"""
from __future__ import annotations

import html as html_mod
import json
import re
import sys
from pathlib import Path

GATE = 90.0

BEGIN_CSS, END_CSS = "  /* thumb-card:begin */", "  /* thumb-card:end */"
BEGIN_HTML, END_HTML = '  <div id="thumb"', "  </div><!-- thumb-card:end -->"

# The card's own layer. z and track 9: above #lens (4) and #leak (5), so the scrims and the words
# own the whole frame and nothing from the plate layer can land on top of them.
#
# The top scrim holds 0.62 alpha at the foot of the 208 px line. That number is not taste: with
# 0.14 there the words sat on bare sky and `tools/thumbs.py` failed the card at 64.9, correctly.
# The scrims here are the ones `tools/thumbs.py` measures (its `SCRIMS`) — move one, move both.
THUMB_CSS = """
  #thumb { position: absolute; inset: 0; z-index: 9; color: #F5EFE6; pointer-events: none; }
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


def card(film: Path) -> dict | None:
    """The scored card, or None when this film has none yet.

    `qa/thumb.json` is written by `tools/thumbs.py`; this reads it and refuses to build on
    anything under the gate, so there is no path from "unscored" to "rendered".
    """
    p = film / "qa" / "thumb.json"
    if not p.is_file():
        return None
    data = json.loads(p.read_text(encoding="utf-8"))
    gate = float(data.get("gate", GATE))
    chosen = data.get("chosen", "")
    score = next((c["score"] for c in data.get("candidates", [])
                  if c.get("plate") == chosen), None)
    if score is None:
        raise SystemExit(f"{p}: no score for the chosen plate {chosen!r}")
    if score < gate:
        raise SystemExit(
            f"the card scores {score} / 100, under the gate {gate:.0f}.\n"
            f"  see {film / 'plan' / 'THUMBNAIL.md'} for the three weakest metrics and what to "
            "change;\n  change the design, re-score, then build.")
    words = data.get("words", {})
    if not (words.get("line1") or words.get("line2")):
        raise SystemExit(f"{p}: the card has no words")
    return {"score": score, "plate": chosen, "words": words}


def layer(dur: float, words: dict) -> str:
    """The card, complete on frame 0, from the words that were scored."""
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

    return (f'{BEGIN_HTML} class="clip" data-start="0" data-duration="{dur:.6f}" data-track-index="9">'
            f'\n    <div class="t-top"></div>{tally}{kick}{b1}{b2}{rule}{lab}'
            f'\n{END_HTML}')


def _strip(src: str) -> str:
    """Remove a card applied earlier, so re-applying replaces it instead of stacking one."""
    while BEGIN_CSS in src and END_CSS in src:
        a, b = src.index(BEGIN_CSS), src.index(END_CSS) + len(END_CSS)
        src = src[:a] + src[b:]
    while BEGIN_HTML in src and END_HTML in src:
        a = src.index(BEGIN_HTML)
        b = src.index(END_HTML, a) + len(END_HTML)
        src = src[:a].rstrip("\n ") + "\n" + src[b:].lstrip("\n")
    return src


CARD_FRAMES = 60          # scene 0 is 1.000 s at 60 fps — the frame the page posts


def apply(film: Path, stem: str | None = None, frames: int | None = None) -> str | None:
    """Draw the scored card into scene 0. Returns the status, or None when there is no card."""
    c = card(film)
    if c is None:
        return None
    if frames is not None and frames != CARD_FRAMES:
        raise SystemExit(
            f"the card belongs in scene 0, and scene 0 is {CARD_FRAMES} frames (1.000 s) —\n"
            f"  {stem or scene0(film)} is {frames} frames, so the card would sit on a shot that is\n"
            "  not the thumbnail. Make the first row in scenes.py the 1 s card shot (its own plate,\n"
            "  scrim=\"top\", blur_in=False), then build.")
    comp = film / "compositions" / f"{stem or scene0(film)}.html"
    if not comp.is_file():
        raise SystemExit(f"no composition {comp} — build the scenes first")
    src = _strip(comp.read_text(encoding="utf-8"))
    dur = float(re.search(r'data-duration="([\d.]+)"', src).group(1))
    html = layer(dur, c["words"])

    src = src.replace("\n</style>", f"\n{BEGIN_CSS}{THUMB_CSS}{END_CSS}\n</style>", 1)
    # its own clip layer, straight after #fg closes and before the leak
    anchor = '\n  <div id="leak"'
    if anchor not in src:
        anchor = "\n</div>\n<script>"
        if anchor not in src:
            raise SystemExit(f"{comp.name}: the build shape changed — no place to put the card")
        src = src.replace(anchor, html + anchor, 1)
    else:
        src = src.replace(anchor, "\n" + html + anchor, 1)
    if BEGIN_HTML not in src or BEGIN_CSS not in src:
        raise SystemExit(f"{comp.name}: the build shape changed — card anchors not found")
    comp.write_text(src, encoding="utf-8")
    return f"{comp.name} — card {c['score']} / 100, plate {c['plate']}"


def scene0(film: Path) -> str:
    """Scene 0's file stem: the first composition this film has, in build order."""
    comps = sorted(p.stem for p in (film / "compositions").glob("*.html")
                   if p.stem.startswith("s"))
    if not comps:
        raise SystemExit(f"no compositions in {film / 'compositions'} — build the scenes first")
    return comps[0]


def main(argv: list[str]) -> int:
    film = Path(argv[1]).resolve() if len(argv) > 1 else None
    if film is None or not (film / "compositions").is_dir():
        print(__doc__.strip())
        return 0
    status = apply(film)
    if status:
        print(f"  card  {status}")
    else:
        # Not an error: the films built before this layer existed have no card, and a render
        # must still be able to rebuild them. Under the gate is the error, and `apply` exits.
        print(f"  no qa/thumb.json in {film.name} — no card drawn; score it first:\n"
              f"    python3 tools/thumbs.py {film} --plate stills/<hero>.png --line1 … --line2 …")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

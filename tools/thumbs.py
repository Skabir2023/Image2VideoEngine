#!/usr/bin/env python3
"""Design the thumbnail before the film, and score it against one hard gate: 90+.

    python3 tools/thumbs.py <film> --plate stills/<hero>.png \
        --kicker "1971 · FORD PINTO" --line1 "FORD CALLED IT" --line2 "VOLUNTARY" \
        --number "1,500,000" --label "PINTOS RECALLED · 3 HOMICIDE COUNTS"

    python3 tools/thumbs.py <film> card              # draw it into scene 0, gate enforced
    python3 tools/thumbs.py <film> export            # frame 0 -> thumbnail/thumbnail.jpg

This tool reads **one plate** — the one shot for the card — never the stills folder. A film of
twenty minutes has two hundred plates and a film of twenty seconds has ten; both take the same
0.4 s here, because the thumbnail is decided when the plate is drawn, not by looking at everything
afterwards. There is no directory scan and no ranking to sit through.

Why one plate: at plate time the card is a design, and a design is checked, not discovered. The
plates are written from `plan/PROMPTS` with one of them shot for the card — low three-quarter,
lights on, the top third left clear. That plate is named here, given its words here, and either
clears 90 or does not; if it does not, the shot or the words change and it is scored again in the
same second. Ranking ten stills after the fact answered the same question later and only for
short films.

What is measured — the words as much as the picture, because a thumbnail is the two together:

  contrast  WCAG ratio of the type colour `#F5EFE6` against the worst of the band it sits on,
            measured *after* the card's own scrim. This is the legibility of the text/image pair,
            and nothing else on this list matters if it fails.
  room      how quiet that band is once the scrim is down — a headline on detail is two greys.
  number    a figure in the words: the strongest single reason a stranger stops on a car post.
  conflict  a turn in the words — CALLED IT, NOT, DENIED, REFUSED, CHARGED, FIRST, SECRET, WHY.
  punch     luma spread of the frame. A flat plate is grey at 200 px wide.
  sharp     Laplacian spread — a soft still is a soft thumbnail, and a soft thumbnail loses the
            feed at 200 px. A 1.5 px blur drops this by 10×, so it measures what it claims.
  colour    mean saturation. The page is a dark ground, one warm car and one red accent.
  bright    mean luma. A dark plate dies in a feed beside a white one.
  length    3–6 words on the card; longer is a caption, not a headline.
  fits      estimated Anton width of the 208 px line against the 1010 px the card gives it.

Every metric is on an absolute anchor, so a film whose plate is weak scores low instead of winning
its own little league. The four picture anchors are the 75th percentile of this page's own plates
(measured once, July 2026, over the eleven Pinto plates) — full marks for being in the better
quarter of the page's work, not for being the best of one film. Weights sum to 1.00 and the gate is
90; the report names the three weakest metrics and what to change, because the point of a gate is
to be passed before the render.

It writes `plan/THUMBNAIL.md` (the design, the ten numbers, the gate) and `qa/thumb.json`.
`export` cuts frame 0 of the delivered MP4 to `thumbnail/thumbnail.jpg` (1080×1920) and
`thumbnail/thumbnail-square.jpg` (1080×1080) — the same frame the film opens on, so the picture the
page posts is the picture the film starts with.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from numpy.lib.stride_tricks import sliding_window_view

ROOT = Path(__file__).resolve().parent.parent

GATE = 90.0

# Absolute anchors: a metric at its anchor earns full marks. These are the p75 of the page's own
# plates, so "full marks" means "in the better quarter of the work this page already ships".
ANCHOR = {
    "punch": 0.278,
    "sharp": 0.198,
    "bright": 0.480,
    "colour": 0.350,
}

WEIGHTS = {
    "contrast": 0.18,
    "room": 0.12,
    "number": 0.12,
    "conflict": 0.10,
    "punch": 0.10,
    "sharp": 0.10,
    "colour": 0.08,
    "bright": 0.07,
    "length": 0.07,
    "fits": 0.06,
}

GROUND = np.array([5.0, 5.0, 6.0], dtype=np.float32) / 255.0   # #050506
TYPE_HEX = "#F5EFE6"
ACCENT_HEX = "#E8412B"

# The card's own scrims, straight out of `tools/thumb_card.py` (the engine layer that draws it).
# Measured *with* them, because the scrim is part of the design: it is the device that buys the
# headline its room. Move one, move both.
SCRIMS = {
    #  name: (height px, [(stop fraction, alpha), …], type box (y0, y1, x0, x1), 0deg direction)
    # The top scrim holds 0.62 alpha at the foot of the 208 px line — the first version faded to
    # 0.14 there and the gate failed it at 64.9, correctly: the word was on bare sky.
    "top": (900, [(0.00, 0.90), (0.34, 0.80), (0.58, 0.62), (0.78, 0.20), (1.00, 0.00)],
            (130, 530, 62, 930), "down"),
    "bottom": (540, [(0.00, 0.97), (0.44, 0.90), (0.78, 0.30), (1.00, 0.00)],
               (1320, 1780, 62, 930), "up"),
}

# Card geometry, from `assets/text.js` / `tools/thumb_card.py`.
FRAME_W, FRAME_H = 1080, 1920
# Where the 1080 square starts: the kicker, both lines, the rule and the car below them.
SQUARE_Y = 120
CARD_W = 1010.0          # usable width for the 208 px line (1090 minus the 62 px left + margin)
ANTON_PER_CHAR = 0.46    # measured: FORD CALLED IT 1166 px / 13 chars / 208 px

# Words that carry a turn. A headline made only of nouns has nothing to resolve, so nothing to click.
CONFLICT = ("REFUSED", "DENIED", "DENY", "NOT", "NEVER", "CALLED IT", "BANNED", "CHARGED",
            "KILLED", "SECRET", "FIRST", "WHY", "ILLEGAL", "LIE", "LIED", "COVER-UP", "BLAMED",
            "FAKED", "HID", "HIDDEN", "CAUGHT", "PAID", "BOUGHT", "STOLE", "WRONG", "FAKE",
            "BANNED", "BROKE", "DOOMED", "FAILED")
SPELLED_NUMBER = re.compile(r"\b(million|billion|thousand|hundred)\b", re.I)

FIXES = {
    "contrast": "raise the top scrim (0.62 → 0.72 at 58%) or cut the type over a darker part of the plate",
    "room": "reshoot the plate with the top third clear, or push the scrim further down the frame",
    "number": "put the figure in the words — 1,500,000 reads at 200 px where a sentence does not",
    "conflict": "name the turn: what was CALLED, DENIED, REFUSED or CHARGED",
    "punch": "a flatter plate: shoot it against the dusk, not the studio wall",
    "sharp": "reshoot the plate — a soft still cannot be rescued by the card, and it loses the feed", 
    "colour": "warm the plate (dusk, sodium light) so one red accent has something to sit against",
    "bright": "lift the exposure: this plate will look black in a feed",
    "length": "cut the card to 3–6 words; the caption is where the sentence goes",
    "fits": "shorten the 208 px line — it overruns the 1010 px the card gives it",
}


# -- colour -------------------------------------------------------------------------------

def srgb_to_linear(c: np.ndarray) -> np.ndarray:
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def rel_luminance(rgb: np.ndarray) -> np.ndarray:
    lin = srgb_to_linear(rgb)
    return lin @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)


def hex_rgb(h: str) -> np.ndarray:
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32) / 255.0


def contrast_ratio(l1: float, l2: float) -> float:
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


# -- the plate ----------------------------------------------------------------------------

def load(path: Path, w: int = 270) -> np.ndarray:
    """One plate as float RGB, small enough to measure in a blink."""
    im = Image.open(path).convert("RGB")
    h = round(im.height * w / im.width)
    im = im.resize((w, h), Image.LANCZOS)
    return np.asarray(im, dtype=np.float32) / 255.0


def scrim_mask(shape: tuple[int, int], scrim: str) -> np.ndarray:
    """Alpha of the card's scrim, per row, as CSS draws it."""
    h = shape[0]
    height, stops, _box, direction = SCRIMS[scrim]
    px = np.arange(h, dtype=np.float32) * (FRAME_H / h)
    a = np.zeros(h, dtype=np.float32)
    for i in range(len(stops) - 1):
        s0, a0 = stops[i]
        s1, a1 = stops[i + 1]
        lo, hi = s0 * height, s1 * height
        sel = (px >= lo) & (px <= hi)
        if hi > lo:
            t = (px[sel] - lo) / (hi - lo)
        else:
            t = np.zeros(sel.sum(), dtype=np.float32)
        a[sel] = a0 + (a1 - a0) * t
    a[px >= height] = stops[-1][1] if direction == "down" else 0.0
    if direction == "up":
        # 0deg = bottom-up: the scrim's stop 0 sits at the bottom edge of the frame
        out = np.zeros(h, dtype=np.float32)
        depth = px - (FRAME_H - height)
        inside = (depth >= 0) & (depth <= height)
        frac = np.zeros(h, dtype=np.float32)
        frac[inside] = depth[inside] / height
        for i in range(len(stops) - 1):
            s0, a0 = stops[i]
            s1, a1 = stops[i + 1]
            sel = inside & (frac >= s0) & (frac <= s1)
            tt = (frac[sel] - s0) / max(s1 - s0, 1e-6)
            out[sel] = a0 + (a1 - a0) * tt
        a = out
    return a[:, None, None]


def type_band(a: np.ndarray, scrim: str) -> np.ndarray:
    """The scrimmed rectangle the words actually occupy.

    Both axes, because a headline is one column of type, not a full-width stripe: measuring the
    whole width counts bright sky to the right of the last letter and fails a card that reads.
    """
    h, w = a.shape[:2]
    y0, y1, x0, x1 = SCRIMS[scrim][2]
    return a[int(h * y0 / FRAME_H):int(h * y1 / FRAME_H),
             int(w * x0 / FRAME_W):int(w * x1 / FRAME_W)]


def measure(a: np.ndarray, scrim: str) -> dict:
    alpha = scrim_mask(a.shape[:2], scrim)
    over = a * (1.0 - alpha) + GROUND[None, None, :] * alpha      # plate + scrim
    band = type_band(over, scrim)

    band_lum = rel_luminance(band)
    worst = float(np.percentile(band_lum, 90))                    # the brightest 10% under the words
    type_lum = float(rel_luminance(hex_rgb(TYPE_HEX)[None, :])[0])
    ratio = contrast_ratio(type_lum, worst)

    y_band = band @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    gy, gx = np.gradient(y_band)
    edge = np.hypot(gx, gy)
    room = 1.0 - min(float(np.std(y_band) * 3.4 + edge.mean() * 26.0), 1.0)

    y = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    mx, mn = a.max(axis=2), a.min(axis=2)
    sat = np.where(mx > 1e-4, (mx - mn) / np.maximum(mx, 1e-4), 0.0)

    # Laplacian spread of the grey plate: sharpness, and the cheapest honest read on a soft still.
    grey = a @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
    win = sliding_window_view(grey, (3, 3))
    k = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], dtype=np.float32)
    sharp = float((win * k).sum(axis=(2, 3)).std())

    return {
        "ratio": round(ratio, 2),
        # 7:1 is the bar for type on an image; below 4.5:1 the words are a guess.
        "contrast": 0.0 if ratio < 3.0 else float(min(ratio / 7.0, 1.0)),
        "room": round(room, 3),
        "punch": float(np.std(y)),
        "sharp": sharp,
        "colour": float(sat.mean()),
        "bright": float(y.mean()),
    }


# -- the words ----------------------------------------------------------------------------

def word_metrics(line1: str, line2: str, number: str) -> dict:
    text = f"{line1} {line2}".strip().upper()
    words = [w for w in re.split(r"\s+", text) if w]
    tokens = len(words) + (1 if number.strip() else 0)

    if number.strip() and re.search(r"\d", number):
        num = 1.0
    elif SPELLED_NUMBER.search(f"{line1} {line2}"):
        num = 0.5
    elif re.search(r"\d", f"{line1} {line2}"):
        num = 0.8
    else:
        num = 0.0

    conflict = 1.0 if any(c in text for c in CONFLICT) else 0.0

    if 3 <= tokens <= 6:
        length = 1.0
    elif tokens in (2, 7, 8):
        length = 0.75
    elif tokens == 9:
        length = 0.45
    elif tokens <= 1:
        length = 0.2
    else:
        length = 0.25

    # The 208 px line (line2) is the one that can overrun; estimate its advance width.
    widest = max((line1, 208.0), (line2, 208.0), key=lambda p: len(p[0]))
    est = ANTON_PER_CHAR * len(line2.upper()) * 208.0
    fits = 1.0 if est <= CARD_W else float(max(0.0, 1.0 - (est - CARD_W) / (CARD_W * 0.35)))

    return {"number": num, "conflict": conflict, "length": length, "fits": fits,
            "tokens": tokens, "est_width": round(est), "widest_line": widest[0]}


# -- score --------------------------------------------------------------------------------

def score(plate: Path, scrim: str, line1: str, line2: str, number: str) -> dict:
    img = measure(load(plate), scrim)
    words = word_metrics(line1, line2, number)
    parts = {
        "contrast": img["contrast"],
        "room": img["room"],
        "punch": min(img["punch"] / ANCHOR["punch"], 1.0),
        "sharp": min(img["sharp"] / ANCHOR["sharp"], 1.0),
        "colour": min(img["colour"] / ANCHOR["colour"], 1.0),
        "bright": min(img["bright"] / ANCHOR["bright"], 1.0),
        "number": words["number"],
        "conflict": words["conflict"],
        "length": words["length"],
        "fits": words["fits"],
    }
    total = 100.0 * sum(parts[k] * WEIGHTS[k] for k in WEIGHTS)
    # the loss each metric costs the card, biggest first — not its weighted contribution, which
    # would always name the light metrics (a perfect 6% metric still outranks a weak 18% one).
    weakest = sorted(WEIGHTS, key=lambda k: (1.0 - parts[k]) * WEIGHTS[k], reverse=True)[:3]
    return {"plate": plate.name, "scrim": scrim, "parts": parts,
            "raw": {"ratio": img["ratio"], "punch": img["punch"], "sharp": img["sharp"],
                    "colour": img["colour"], "bright": img["bright"],
                    "tokens": words["tokens"], "est_width": words["est_width"]},
            "score": round(total, 1), "weakest": weakest}


def write_report(film: Path, best: dict, cands: list[dict], words: dict, why: str = "") -> None:
    parts, raw = best["parts"], best["raw"]
    rows = [
        ("contrast", f"{parts['contrast']:.2f}", f"{raw['ratio']:.1f}:1 on the scrimmed band"),
        ("room", f"{parts['room']:.2f}", "quiet under the words"),
        ("number", f"{parts['number']:.2f}", "a figure in the words" if parts["number"] else "no figure"),
        ("conflict", f"{parts['conflict']:.2f}", "a turn in the words" if parts["conflict"] else "no turn"),
        ("punch", f"{parts['punch']:.2f}", f"luma spread {raw['punch']:.2f}"),
        ("sharp", f"{parts['sharp']:.2f}", f"Laplacian {raw['sharp']:.3f}"),
        ("colour", f"{parts['colour']:.2f}", f"saturation {raw['colour']:.2f}"),
        ("bright", f"{parts['bright']:.2f}", f"mean luma {raw['bright']:.2f}"),
        ("length", f"{parts['length']:.2f}", f"{raw['tokens']} tokens on the card"),
        ("fits", f"{parts['fits']:.2f}", f"208 px line ≈ {raw['est_width']} px of {CARD_W:.0f}"),
    ]
    verdict = "PASS" if best["score"] >= GATE else "FAIL"
    lines = [
        "# THUMBNAIL — designed first, then scored",
        "",
        f"**{best['score']} / 100 — {verdict}** (gate {GATE:.0f}). Written by `tools/thumbs.py`.",
        "",
        "The thumbnail is not discovered after the film. It is the plate shot for the card, plus the",
        "words that go on it, decided before the film is built — and this is the number that says",
        "whether that design is strong enough to carry a stranger's click. One plate, 0.4 s, no scan",
        "of the stills folder: a twenty-minute film costs exactly what a twenty-second one does.",
        "",
        "| # | Metric | Score | What it sees |",
        "| --- | --- | --- | --- |",
    ]
    for i, (k, v, note) in enumerate(rows, 1):
        w = f"{WEIGHTS[k] * 100:.0f}%"
        lines.append(f"| {i} | {k} · {w} | **{v}** | {note} |")
    lines += [
        "",
        f"Score = Σ metric × weight, on absolute anchors. Gate **{GATE:.0f}**; the three things costing",
        f"the most here are {', '.join('**' + k + '**' for k in best['weakest'])}.",
        "",
        "## The design",
        "",
        f"- **Plate** — `stills/{best['plate']}`",
        f"- **Kicker** — `{words['kicker']}`",
        f"- **Line 1** — `{words['line1']}`",
        f"- **Line 2** — `{words['line2']}`",
        f"- **Number** — `{words['number'] or '—'}`",
        f"- **Label** — `{words['label'] or '—'}`",
        f"- **Scrim** — `{best['scrim']}` (the card's own, measured with the plate)",
        "",
    ]
    if len(cands) > 1:
        lines += [
            "## Candidates shot for the card",
            "",
            "| Plate | Score | Verdict |",
            "| --- | --- | --- |",
        ]
        for c in cands:
            lines.append(f"| `{c['plate']}` | {c['score']} | "
                         f"{'pass' if c['score'] >= GATE else 'under ' + str(int(GATE))} |")
        lines.append("")
    if best["score"] < GATE:
        lines += [
            "## What to change before the render",
            "",
            "This design is **under the gate**. The film is not built until it passes — these are the",
            "levers, cheapest first:",
            "",
        ]
        for k in best["weakest"]:
            lines.append(f"- **{k}** — {FIXES[k]}")
        lines.append("")
    if why:
        lines += [f"*{why}*", ""]
    lines += [
        "## What happens with it",
        "",
        "1. the plate and these exact words are written into `scenes.py` as scene 0, one second long,",
        "   so the film **opens on its own thumbnail**;",
        "2. `tools/thumbs.py <film> export` cuts frame 0 of the delivery to",
        "   `thumbnail/thumbnail.jpg` (1080×1920) and `thumbnail/thumbnail-square.jpg` (1080×1080);",
        "3. the caption's first line is the title, so it never repeats the card's wording.",
        "",
    ]
    (film / "plan" / "THUMBNAIL.md").write_text("\n".join(lines), encoding="utf-8")


# -- export -------------------------------------------------------------------------------

def export(film: Path, at: float = 0.0) -> list[Path]:
    """Frame `at` of the delivered MP4 -> thumbnail/thumbnail.jpg + the 1080 square."""
    meta = json.loads((film / "meta.json").read_text(encoding="utf-8"))
    src = film / "renders" / f"{meta['output']}.mp4"
    if not src.is_file():
        raise SystemExit(f"no delivered file yet: {src} — export runs after render-all.sh")
    out = film / "thumbnail"
    out.mkdir(exist_ok=True)
    tall = out / "thumbnail.jpg"
    square = out / "thumbnail-square.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at:.3f}", "-i", str(src),
                    "-frames:v", "1", "-q:v", "2", str(tall)], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tall), "-vf",
                    f"crop={FRAME_W}:{FRAME_W}:0:{SQUARE_Y},scale=1080:1080", "-q:v", "2", str(square)],
                   check=True)
    return [tall, square]


# -- cli ----------------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(
        description="score a film's thumbnail design, draw it into scene 0, or export it")
    ap.add_argument("film")
    ap.add_argument("verb", nargs="?", default="score", choices=["score", "card", "export"])
    ap.add_argument("--plate", action="append", default=[],
                    help="the plate shot for the card; repeat for up to 3 candidates")
    ap.add_argument("--scrim", default="top", choices=sorted(SCRIMS))
    ap.add_argument("--kicker", default="")
    ap.add_argument("--line1", required=False, default="")
    ap.add_argument("--line2", default="")
    ap.add_argument("--number", default="")
    ap.add_argument("--label", default="")
    ap.add_argument("--at", type=float, default=0.0, help="seconds into the delivery to cut")
    args = ap.parse_args()

    film = Path(args.film).resolve()

    if args.verb == "export":
        for p in export(film, args.at):
            print(f"  wrote {p.relative_to(film)}")
        return

    if args.verb == "card":
        import thumb_card
        status = thumb_card.apply(film)
        if not status:
            raise SystemExit(f"no scored card for {film.name}: {film / 'qa' / 'thumb.json'}\n"
                             "  design it first (the default verb), then draw it")
        print(f"  card  {status}")
        return

    if not args.plate:
        raise SystemExit(
            "name the plate shot for the card: --plate stills/<hero>.png\n"
            "  (this tool takes 1–3 plates, never the whole folder — the thumbnail is designed at\n"
            "   plate time, so a 20-minute film is not more expensive than a 20-second one)")
    if len(args.plate) > 3:
        raise SystemExit(f"{len(args.plate)} plates given — 1–3 candidates, not a scan")
    if not (args.line1 or args.line2):
        raise SystemExit("the card needs words: --line1 and --line2")

    cands = []
    for p in args.plate:
        path = Path(p) if Path(p).is_absolute() else film / p
        if not path.is_file():
            path = film / "stills" / Path(p).name
        if not path.is_file():
            raise SystemExit(f"no such plate: {p}")
        s = score(path, args.scrim, args.line1, args.line2, args.number)
        s["parts"] = {k: round(v, 3) for k, v in s["parts"].items()}
        cands.append(s)

    cands.sort(key=lambda c: -c["score"])
    best = cands[0]

    for c in cands:
        flag = "PASS" if c["score"] >= GATE else "FAIL"
        print(f"  {flag}  {c['score']:5.1f}  {c['plate']:<24} "
              f"contrast {c['parts']['contrast']:.2f}  room {c['parts']['room']:.2f}  "
              f"number {c['parts']['number']:.2f}  conflict {c['parts']['conflict']:.2f}")

    words = {"kicker": args.kicker, "line1": args.line1, "line2": args.line2,
             "number": args.number, "label": args.label}
    why = ""
    write_report(film, best, cands, words, why)
    (film / "qa").mkdir(exist_ok=True)
    (film / "qa" / "thumb.json").write_text(
        json.dumps({"gate": GATE, "chosen": best["plate"], "candidates": cands,
                    "words": words}, indent=1) + "\n", encoding="utf-8")

    print(f"\n  {best['score']} / 100  (gate {GATE:.0f})  -> plan/THUMBNAIL.md")
    if best["score"] < GATE:
        print("  weakest: " + ", ".join(f"{k} ({best['parts'][k]:.2f})" for k in best["weakest"]))
        for k in best["weakest"]:
            print(f"    {k}: {FIXES[k]}")
        sys.exit(1)
    print("  the design clears the gate — write it into scene 0 and build the film")


if __name__ == "__main__":
    main()

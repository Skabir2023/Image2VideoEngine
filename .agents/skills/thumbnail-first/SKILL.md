---
name: thumbnail-first
description: Design a reel's thumbnail before the film is built, score it to a hard 90 gate on text + image + colour, make it scene 0, and export it to thumbnail/thumbnail.jpg. Use when starting a film on this engine, when a thumbnail looks dull or unclickable, or when a film was built without a card and needs one — covers the one-plate rule, the no-scan rule, the ten metrics and their weights, the scrim, the scene-0 contract and the export.
---

# thumbnail-first — the picture that buys the click, decided first

The thumbnail is not found after the film. It is **designed at plate time**, **scored to 90+**,
**built as scene 0**, and **exported from frame 0**. Two commands, one plate, ~0.4 s of measuring —
whether the film is 20 seconds or 25 minutes.

## The two rules that stop this becoming a scan

1. **One plate, named on the command line** (`--plate`, at most three, ten is refused). Never the
   stills folder. Cost must not grow with the film's length.
2. **No ranking, no `--choose`, no `--why`.** One design, one number, pass or fail. Comparing
   candidates after the fact is how the old post-hoc scan came back.

If a card fails, you change **the design** — plate, words, scrim — and re-score in the same second.
That is cheaper than looking at forty stills and it is honest about what a thumbnail is: a decision.

## 1. Shoot the plate for the card

The card plate is requested in `plan/PROMPTS`, not picked afterwards: low three-quarter, headlamps
lit, the car filling the middle, **the top third clean** — sky, road, wall — because two lines of
Anton are about to sit there. Detail across the top third costs `contrast`, `room` and `sharp` at
once and no headline rescues it.

## 2. Write the words

| Slot | Job | Example |
| --- | --- | --- |
| kicker | identifies the car, small, mono | `1971 · FORD PINTO` |
| line 1 | the subject, one line at 134 px | `FORD CALLED IT` |
| line 2 | **the turn**, red, 208 px, the biggest thing in the frame | `VOLUNTARY` |
| number | the figure that makes it a fact, not an opinion | `1,500,000` |
| label | what the number counts | `PINTOS RECALLED · 3 HOMICIDE COUNTS` |

Five tokens is the most a glance holds. The turn is the whole card: `CALLED IT`, `NOT`, `DENIED`,
`CHARGED`, `FIRST`, `WHY`, `SECRET`. No turn and no number is a card that will not clear 70.

## 3. Score it — the gate is 90

```bash
python3 tools/thumbs.py video-projects/<page>/<film> \
  --plate stills/11-hero-dusk.png \
  --kicker "1971 · FORD PINTO" --line1 "FORD CALLED IT" --line2 "VOLUNTARY" \
  --number "1,500,000" --label "PINTOS RECALLED · 3 HOMICIDE COUNTS"
```

Writes `plan/THUMBNAIL.md` + `qa/thumb.json`, prints the ten metrics, **exits non-zero under 90**.

Ten metrics, weights summing to 1.00 — text and picture together, measured on the real pixels under
the card's own scrim:

`contrast` 18 · `room` 12 · `number` 12 · `conflict` 10 · `punch` 10 · `sharp` 10 · `colour` 8 ·
`bright` 7 · `length` 7 · `fits` 6

The picture anchors are the **p75 of the page's own plates**, so full marks means *better quarter of
what this page already ships*. Do not tune an anchor to rescue a card; that is weight gaming.

`contrast` and `room` are read over the type block **on both axes** — a headline is a column of
type, so the band must not include the bright sky beside the last letter.

## 4. Fix the biggest loss, not the lowest number

The report names the three metrics costing the most (weighted loss). Cheapest levers, in order:

- **contrast / room** → move the scrim: `THUMB_CSS` in `tools/thumb_card.py`, `.t-top` height
  900 px with stops `0.90 / 0.80@34% / 0.62@58% / 0.20@78% / 0`. 0.14 at 68% failed this card at
  64.9 because the words sat on bare sky. Move the matching `SCRIMS` stop in `tools/thumbs.py`
  with it, or the score stops describing the card.
- **number / conflict / length** → rewrite the words. This is free; do it before anything else.
- **sharp / colour / punch / bright** → a different plate. A hazy dusk plate is soft and muted and
  will never score 1.00 on those three; accept it only if the words carry the card.
- **fits** → the 208 px line must fit ~1010 px. Shorten the line; do not shrink the type.

## 5. Build the card as scene 0

The card layer is the engine's, not the template's: `tools/scene_builder.py` runs
`tools/thumb_card.py` at the end of **every** build, for every film.

```bash
python3 tools/scene_builder.py video-projects/<page>/<film>   # scenes + the card in scene 0
python3 tools/thumbs.py video-projects/<page>/<film> card      # only the card, no rebuild
```

It reads the words and the score **from `qa/thumb.json`** and refuses to draw under the gate, so
the film cannot show a headline that was never scored. Nothing about the card goes into the film
folder, and no template selects it — a film built from any template opens on its own thumbnail.

Scene 0 is **60 frames (1.000 s)**, `scrim="top"`, on the scored plate, and **nothing in it
animates**: every value is at its final position on frame 0, because frame 0 is the posted picture.
A film with no `qa/thumb.json` builds without a card and the builder says `card: none`.

## 6. Export it

```bash
python3 tools/thumbs.py video-projects/<page>/<film> export
```

Cuts frame **0** of `renders/<meta.output>.mp4` to `thumbnail/thumbnail.jpg` (1080×1920) and
`thumbnail/thumbnail-square.jpg` (1080×1080, crop from `SQUARE_Y = 120`). `tools/render-all.sh`
runs the export as its last step (7/7) and re-draws the card first (1/7), so a finished render
cannot exist without the thumbnail it was gated on.

## 7. Look at it

The scorer reads pixels and type widths; **it cannot see the picture**. Open the exported JPG, and
open it shrunk to ~200 px wide — if the number is not legible at 200 px, the number is decoration.
A card that passes 90 and looks wrong is a plate problem the score cannot name.

## Checklist

- [ ] the plate was shot for the card, top third clean
- [ ] one command, one plate, exit 0 at 90+
- [ ] `plan/THUMBNAIL.md` says PASS and names three honest weak metrics
- [ ] scene 0 is 60 frames, static, on the scored plate
- [ ] `thumbnail/thumbnail.jpg` + `-square.jpg` exist and were looked at at 200 px
- [ ] the caption's first line is the title, so it never repeats the card's wording

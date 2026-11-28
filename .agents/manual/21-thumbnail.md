← [AGENTS.md](../../AGENTS.md) · part of [the manual](.) — this file owns the thumbnail rule.

# The thumbnail — designed first, scored, then built into the film

The thumbnail is **designed at plate time and scored before the film is built**, and it is **scene 0
of the film**. Not found afterwards, not cropped from a later scene, not chosen by looking through
the stills. One command and one plate, about half a second — then the engine does the rest:

```bash
# design and score, before the voice, before the scenes
python3 tools/thumbs.py video-projects/<page>/<film> \
  --plate stills/11-hero-dusk.png \
  --kicker "1971 · FORD PINTO" --line1 "FORD CALLED IT" --line2 "VOLUNTARY" \
  --number "1,500,000" --label "PINTOS RECALLED · 3 HOMICIDE COUNTS"
```

It writes `plan/THUMBNAIL.md` and `qa/thumb.json` and **exits non-zero under the gate**. From there
the card is an engine step, not something a template or a film folder supplies:

- `tools/scene_builder.py` draws it into **scene 0 of every film** via `tools/thumb_card.py`, and
  stops the build if the card is under the gate;
- `tools/render-all.sh` draws it again as **step 1/7** (a last gate check before any pixels are
  rendered), and **step 7/7** cuts frame 0 of the delivery to `thumbnail/thumbnail.jpg`
  (1080×1920) and `thumbnail/thumbnail-square.jpg` (1080×1080).

So **every film opens on its own thumbnail**, whichever template laid it down. There is no
thumbnail template, and a film folder carries no copy of the card layer.

## Why there is no scan

An earlier version ranked every still in `stills/` after the film was made. That cost grows with the
film: ten plates on a 20 s reel, four hundred on a 25-minute one, and the wait lands at the end,
when the cheapest thing left to change is nothing. **The picture is decided when the plate is
drawn**, exactly like every other plate decision in the build, so the check belongs there:
one named plate, the words that go on it, one number back. A 30-minute film now costs the same
0.4 s a 20-second film does.

The one plate is named on the command line and there are at most **three** (`--plate` repeated).
Naming ten is refused — that is a scan with a different name, and a scan is how the old shape
came back.

## The picture is shot for the card

The plate at the top of the film is not a leftover: `plan/PROMPTS` asks for it as the card shot —
low three-quarter, headlamps lit, the car filling the middle, the top third clean (sky, road, wall)
because two lines of Anton are about to sit there. `11-hero-dusk.png` in the Pinto film is that
shot. A plate that is beautiful but has detail across the top third costs contrast, `room`, and
`sharp` at once, and it will not clear 90 however good the words are.

## What the score measures

Ten metrics, weighted to 1.00, read off **real pixels of that plate under the card's own scrim**
plus the type widths of the words. Text and image together, because that is what a stranger sees.

| Metric | Weight | What it measures |
| --- | --- | --- |
| contrast | 18% | WCAG ratio of `#F5EFE6` against the worst of the band it sits on, **after** the scrim |
| room | 12% | how quiet that band is once the scrim is down — a headline on detail is two greys |
| number | 12% | a figure in the words |
| conflict | 10% | a turn in the words — CALLED IT, NOT, DENIED, CHARGED, FIRST, WHY, SECRET |
| punch | 10% | luma spread of the frame; a flat plate is grey at 200 px |
| sharp | 10% | Laplacian spread; a soft still loses the feed at 200 px |
| colour | 8% | saturation of the plate |
| bright | 7% | mean luma — a dark plate dies in a bright feed |
| length | 7% | tokens on the card; five is the most a glance holds |
| fits | 6% | estimated Anton width of the 208 px line against the 1010 px the card gives it |

The four picture anchors are the **p75 of this page's own plates** (`ANCHOR` in `tools/thumbs.py`),
so "full marks" means *in the better quarter of the work this page already ships*, not *the best of
this one film*. That is why the Pinto card's own weak metrics are named honestly — `room` 0.69,
`sharp` 0.72, `colour` 0.70 on a hazy dusk plate — instead of being hidden by a generous anchor.

`contrast` and `room` are measured over the type block **on both axes** (the band x 62–930, y
130–530 for the top scrim), because a headline is one column of type. A full-width band counts the
bright sky to the right of the last letter and fails a card that reads perfectly well.

## The gate: 90

**90 / 100, and under it the film is not built.** The report names the three metrics costing the
most (weighted loss, not weighted contribution) and what to change for each. The cheapest levers,
in order: change the plate, cut a word, move the scrim, change the number.

A card that passes and a card that fails, on this page:

| Card | Score | Why |
| --- | --- | --- |
| hero plate + `FORD CALLED IT` / `VOLUNTARY` + `1,500,000` | **90.4 PASS** | a number, a turn, five tokens, a scrim that holds |
| `04-side-profile` + `FORD PINTO` / `A CAR` | **68.3 FAIL** | no number (0), no conflict (0), a soft plate |
| hero plate + `FORD PINTO` / `A 1971 CAR FROM FORD` | **70.2 FAIL** | no conflict (0), seven tokens, wider than 1010 px |

The gate is a floor, not a ranking. There is no `--choose` and no `--why`: nothing is being compared
against anything else, so there is nothing to override.

## The words live in one place

`qa/thumb.json` holds the plate, the words, `gate` and the score. **`tools/thumb_card.py` reads
them there** and **refuses to draw** if the score is under the gate. So the film cannot draw a
headline that was never scored, and the card on screen is the card that passed:

```
qa/thumb.json  ──►  tools/thumb_card.py  ──►  compositions/s00-thumb.html  ──►  frame 0 of the MP4
                        ▲                            └──►  thumbnail/thumbnail.jpg
                        └── tools/scene_builder.py runs it on every build
```

A film with no `qa/thumb.json` still builds — the builder says `card: none` and names the command
rather than failing, because the films built before this layer existed have no file. Everything
built from here on has one.

Change the words: re-score (the same command), then rebuild the scenes — `scene_builder.py`
re-draws the card as part of the build, replacing the old one (`16-changing-things.md`). To re-draw
without a rebuild: `python3 tools/thumbs.py <film> card`.

## Scene 0

- **60 frames, 1.000 s**, on the plate that was scored, `scrim="top"`, `blur_in=False`.
- **Nothing animates inside it.** Whatever is still arriving at frame 0 is missing from the posted
  picture, so every value on the card — kicker, both lines, rule, number, bars, label — is at its
  final position on frame 0 and held.
- The film then cuts out of the card into the first spoken beat, ~65 ms before its first word
  (`07-timing-law.md`).

## The exports

`export` reads the delivery named by `meta.json` (`renders/<output>.mp4`) and cuts frame **0**:

| File | Size | Use |
| --- | --- | --- |
| `thumbnail/thumbnail.jpg` | 1080×1920 | the feed, the page, the post |
| `thumbnail/thumbnail-square.jpg` | 1080×1080 (crop starts at `SQUARE_Y = 120`) | square placements |

The square is a crop of the same frame, so it holds the kicker, both lines and the car and drops the
tally. If a card does not survive that crop — words above 120 px or below 1200 px — the design is
too tall for a square and the square is the one that loses, not the tall one.

`render-all.sh` ends with this export, so **a finished render cannot exist without its thumbnail**.
The two files are delivered with the MP4 and are never regenerated separately by hand afterwards.

## What the scorer cannot see, so you must

- **It does not look at the picture.** It reads pixels and type widths; it cannot tell you the car
  is cropped, the lights are wrong, or that the frame is the wrong car. Look at the exported JPG
  before anything is shown.
- **Colour is not graded by the card.** `seams.js` sets an inline `filter: blur()` on the plate, so
  a CSS grade on `#plate` would be overwritten; no grade was added. A muted dusk plate stays muted
  and scores ~0.70 on `colour` — recorded as a real weakness, not papered over.
- **At 200 px the card is the two words and the number.** Read the export at thumbnail size, not at
  full size: if the number is not legible shrunk to 200 px wide, the number is decoration.

## Where this rule is enforced

| Place | What it does |
| --- | --- |
| `tools/thumbs.py` | scores one plate, gate 90, writes the report; `card` draws it; `export` cuts frame 0 |
| `tools/thumb_card.py` | the card layer, in the engine: reads `qa/thumb.json`, draws scene 0, refuses under the gate |
| `tools/scene_builder.py` | runs that layer at the end of **every** build, whatever template the film came from |
| `tools/render-all.sh` steps 1 and 7 | draws the card before rendering, exports frame 0 after |
| `13-verification-gates.md` | the export is one of the gates |

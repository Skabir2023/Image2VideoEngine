# THUMBNAIL — designed first, then scored

**91.1 / 100 — PASS** (gate 90). Written by `tools/thumbs.py`.

The thumbnail is not discovered after the film. It is the plate shot for the card, plus the
words that go on it, decided before the film is built — and this is the number that says
whether that design is strong enough to carry a stranger's click. One plate, 0.4 s, no scan
of the stills folder: a twenty-minute film costs exactly what a twenty-second one does.

| # | Metric | Score | What it sees |
| --- | --- | --- | --- |
| 1 | contrast · 18% | **1.00** | 8.5:1 on the scrimmed band |
| 2 | room · 12% | **0.62** | quiet under the words |
| 3 | number · 12% | **1.00** | a figure in the words |
| 4 | conflict · 10% | **1.00** | a turn in the words |
| 5 | punch · 10% | **1.00** | luma spread 0.28 |
| 6 | sharp · 10% | **0.81** | Laplacian 0.161 |
| 7 | colour · 8% | **0.74** | saturation 0.26 |
| 8 | bright · 7% | **0.94** | mean luma 0.45 |
| 9 | length · 7% | **1.00** | 5 tokens on the card |
| 10 | fits · 6% | **1.00** | 208 px line ≈ 957 px of 1010 |

Score = Σ metric × weight, on absolute anchors. Gate **90**; the three things costing
the most here are **room**, **colour**, **sharp**.

## The design

- **Plate** — `stills/01-hero.png`
- **Kicker** — `1987 · CADILLAC ALLANTÉ`
- **Line 1** — `FLOWN IN`
- **Line 2** — `AND KILLED`
- **Number** — `54,700`
- **Label** — `1987 BASE PRICE · AND IT LEAKED`
- **Scrim** — `top` (the card's own, measured with the plate)

## What happens with it

1. the plate and these exact words are written into `scenes.py` as scene 0, one second long,
   so the film **opens on its own thumbnail**;
2. `tools/thumbs.py <film> export` cuts frame 0 of the delivery to
   `thumbnail/thumbnail.jpg` (1080×1920) and `thumbnail/thumbnail-square.jpg` (1080×1080);
3. the caption's first line is the title, so it never repeats the card's wording.

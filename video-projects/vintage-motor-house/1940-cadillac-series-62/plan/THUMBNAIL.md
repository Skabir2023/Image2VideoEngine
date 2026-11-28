# THUMBNAIL — designed first, then scored

**90.3 / 100 — PASS** (gate 90). Written by `tools/thumbs.py`.

The thumbnail is not discovered after the film. It is the plate shot for the card, plus the
words that go on it, decided before the film is built — and this is the number that says
whether that design is strong enough to carry a stranger's click. One plate, 0.4 s, no scan
of the stills folder: a twenty-minute film costs exactly what a twenty-second one does.

| # | Metric | Score | What it sees |
| --- | --- | --- | --- |
| 1 | contrast · 18% | **0.90** | 6.3:1 on the scrimmed band |
| 2 | room · 12% | **0.66** | quiet under the words |
| 3 | number · 12% | **1.00** | a figure in the words |
| 4 | conflict · 10% | **1.00** | a turn in the words |
| 5 | punch · 10% | **1.00** | luma spread 0.30 |
| 6 | sharp · 10% | **0.84** | Laplacian 0.166 |
| 7 | colour · 8% | **0.78** | saturation 0.27 |
| 8 | bright · 7% | **0.95** | mean luma 0.45 |
| 9 | length · 7% | **1.00** | 4 tokens on the card |
| 10 | fits · 6% | **1.00** | 208 px line ≈ 765 px of 1010 |

Score = Σ metric × weight, on absolute anchors. Gate **90**; the three things costing
the most here are **room**, **contrast**, **colour**.

## The design

- **Plate** — `stills/11-hero.png`
- **Kicker** — `1940 · CADILLAC`
- **Line 1** — `THE FIRST`
- **Line 2** — `FASTBACK`
- **Number** — `346`
- **Label** — `SERIES 62 · 1940`
- **Scrim** — `top` (the card's own, measured with the plate)

## What happens with it

1. the plate and these exact words are written into `scenes.py` as scene 0, one second long,
   so the film **opens on its own thumbnail**;
2. `tools/thumbs.py <film> export` cuts frame 0 of the delivery to
   `thumbnail/thumbnail.jpg` (1080×1920) and `thumbnail/thumbnail-square.jpg` (1080×1080);
3. the caption's first line is the title, so it never repeats the card's wording.

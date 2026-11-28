# THUMBNAIL — designed first, then scored

**93.5 / 100 — PASS** (gate 90). Written by `tools/thumbs.py`.

The thumbnail is not discovered after the film. It is the plate shot for the card, plus the
words that go on it, decided before the film is built — and this is the number that says
whether that design is strong enough to carry a stranger's click. One plate, 0.4 s, no scan
of the stills folder: a twenty-minute film costs exactly what a twenty-second one does.

| # | Metric | Score | What it sees |
| --- | --- | --- | --- |
| 1 | contrast · 18% | **1.00** | 10.4:1 on the scrimmed band |
| 2 | room · 12% | **0.53** | quiet under the words |
| 3 | number · 12% | **1.00** | a figure in the words |
| 4 | conflict · 10% | **1.00** | a turn in the words |
| 5 | punch · 10% | **1.00** | luma spread 0.29 |
| 6 | sharp · 10% | **1.00** | Laplacian 0.239 |
| 7 | colour · 8% | **0.99** | saturation 0.34 |
| 8 | bright · 7% | **0.89** | mean luma 0.43 |
| 9 | length · 7% | **1.00** | 5 tokens on the card |
| 10 | fits · 6% | **1.00** | 208 px line ≈ 765 px of 1010 |

Score = Σ metric × weight, on absolute anchors. Gate **90**; the three things costing
the most here are **room**, **bright**, **colour**.

## The design

- **Plate** — `stills/00-hero.png`
- **Kicker** — `1971 PLYMOUTH HEMI 'CUDA`
- **Line 1** — `THEY KILLED`
- **Line 2** — `THE HEMI`
- **Number** — `$3,500,000`
- **Label** — `ONE OF THE ELEVEN SOLD FOR THIS`
- **Scrim** — `top` (the card's own, measured with the plate)

## What happens with it

1. the plate and these exact words are written into `scenes.py` as scene 0, one second long,
   so the film **opens on its own thumbnail**;
2. `tools/thumbs.py <film> export` cuts frame 0 of the delivery to
   `thumbnail/thumbnail.jpg` (1080×1920) and `thumbnail/thumbnail-square.jpg` (1080×1080);
3. the caption's first line is the title, so it never repeats the card's wording.

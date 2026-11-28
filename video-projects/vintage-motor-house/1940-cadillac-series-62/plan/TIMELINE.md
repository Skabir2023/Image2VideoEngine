# TIMELINE — 1940 Cadillac Series 62 · *The Car That Defined American Luxury*

History, not recipe. Measurements taken from the current rebuilt cut.

## The clock

- **FPS** — 60
- **Duration** — 23.000 s (1380 frames)
- **LEAD** — 1.000 s
- **Voice** — `audio/paragraph/line-01-v120.wav`, 20.357 s, 58 words
- **Transcript** — `audio/paragraph/transcript.json` (measured on trimmed WAV)
- **Total** — 23.030 s audio mix outlasts picture by 30 ms; `render-all.sh` muxes with `-shortest`

## The cuts

Cuts land in pauses, ~65 ms before the next word. No picture change lands on a spoken word.

| Scene | File | Frames | Seconds | Range | Still | Beat / note |
| --- | --- | ---: | ---: | --- | --- | --- |
| 00 | s00-thumb | 60 | 1.000 | 0.000–1.000 | 11-hero.png | scored thumbnail card |
| 01 | s01-hook | 87 | 1.450 | 1.000–2.450 | 01-front-quarter.png | HOOK: "defined American luxury" |
| 02 | s02-year | 142 | 2.367 | 2.450–4.810 | 02-side.png | 1940 / first fastback |
| 03 | s03-series | 85 | 1.417 | 4.810–6.224 | 03-engine-bay.png | SETUP: 346 V8 |
| 04 | s04-body | 149 | 2.483 | 6.224–8.700 | 04-interior.png | new fastback body |
| 05 | s05-bestseller | 187 | 3.117 | 8.700–11.820 | 05-hood.png | TURN: best seller first year |
| 06 | s06-shape | 194 | 3.233 | 11.820–15.050 | 02-side.png | REVELATION: stayed two decades |
| 07 | s07-measured | 194 | 3.233 | 15.050–18.290 | 06-wheel.png | standard / measured against it |
| 08 | s08-close | 162 | 2.700 | 18.290–20.988 | 07-rear.png | ENDING: measured against this one |
| 09 | s09-hero | 120 | 2.000 | 20.988–23.000 | 11-hero.png | closing hold / engine answer |

## Plates and cadence

8 distinct stills used for a 23.0 s film; required `ceil(23.0 / 3) = 8`. Longest still is 3.233 s (s06, s07), under 3.25 s. `11-hero.png` appears in s00 and s09 (thumbnail and closing card hold) — acceptable bookends; all 8 distinct plates appear.

## Card reveals

Card times are absolute film times, placed on word starts or in pauses:
- s01 kick 1.000 (Cadillac), b1 2.570 (defined), b2 2.941 (American)
- s02 b1 5.030 (The), b2 8.276 (fastback), foot 3.985 (1940.)
- s03 kick 7.812 (the), b1 9.751 (346), b2 10.628 (V8)
- s04 b1 8.098 (new), b2 8.276 (fastback), lab 8.920 (body)
- s05 kick 14.219 (that), b1 12.758 (became), b2 13.657 (bestseller)
- s06 b1 15.576 (shape), b2 16.440 (stayed), foot 18.037 (two)
- s07 kick 19.213 (Every), b1 19.213 (Every), b2 20.197 (measured)
- s08 b1 20.197 (measured), b2 20.566 (against), foot 20.891 (this)
- s09 foot 21.200 (hold, after last word 21.076)

## Sound

Four slots only (blur cuts silent):
- **start** — `engine-start-idle-rev_nhumphrey_pixabay-33510.mp3`, 0.10–1.70 slice, full at 1.00, cosine fade under first words.
- **bed** — `hot-rod-idle-573183.mp3`, 0.60–6.60 loop, 0.30 s crossfade, transcript-ducked.
- **roar** — `car-engine-roaring-376881.mp3`, at 20.36 after last word ends 20.357.
- **hit** — generated low thump at 21.00, -33 dBFS, under closing card.

## Verification

Run after render:
- `python3 tools/score.py video-projects/vintage-motor-house/1940-cadillac-series-62`
- `npm run lint -- video-projects/vintage-motor-house/1940-cadillac-series-62`
- `npm run check -- video-projects/vintage-motor-house/1940-cadillac-series-62/renders/The Car That Defined American Luxury.mp4`
- inspect `thumbnail/thumbnail.jpg` and `thumbnail/thumbnail-square.jpg`

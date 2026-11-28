# Timeline — 1967 Chevrolet Corvette 427

## Clock

- Picture: `60.000 s`, `1080x1920`, `60 fps`.
- Voice: Zonos3 Adam, `audio/paragraph/line-01-v120.wav`, `56.467 s`.
- Voice placement: `0.000 s` (no black lead, no music, no engine bed).
- Voice first word: `0.27 s`; last word ends `56.40 s`.
- Picture tail after voice file: `3.533 s`.
- Final audio file: `audio/final.wav`, length `60.030 s` (`TAIL = 0.030`), `-14.24 LUFS`, `-6.85 dBTP`, `48 kHz`, stereo.
- Cut law: cuts land `0.065 s` before the first word of the next thought.
- Transition: `0.250 s` crossfade into each new plate; no whooshes, flashes, titles, captions, or graphics.

## Shot boundaries

| # | Plate | Visual in | Visual out | Duration | Voice anchor at in |
|---:|---|---:|---:|---:|---|
| 01 | `shot-01.webp` | 0.000 | 1.615 | 1.615 | Look at this car. |
| 02 | `shot-02.webp` | 1.615 | 4.425 | 2.810 | In 1967 |
| 03 | `shot-03.webp` | 4.425 | 6.485 | 2.060 | last Sting Ray |
| 04 | `shot-04.webp` | 6.485 | 9.785 | 3.300 | Under the hood |
| 05 | `shot-05.webp` | 9.785 | 12.455 | 2.670 | a 427 |
| 06 | `shot-06.webp` | 12.455 | 15.065 | 2.610 | Not one carburetor |
| 07 | `shot-07.webp` | 15.065 | 17.545 | 2.480 | That was the L71 |
| 08 | `shot-08.webp` | 17.545 | 20.325 | 2.780 | 435 horsepower |
| 09 | `shot-09.webp` | 20.325 | 24.235 | 3.910 | Only 3,754 |
| 10 | `shot-10.webp` | 24.235 | 27.205 | 2.970 | Out of 22,940 |
| 11 | `shot-11.webp` | 27.205 | 29.275 | 2.070 | That rarity |
| 12 | `shot-12.webp` | 29.275 | 32.635 | 3.360 | The 427 was the peak |
| 13 | `shot-13.webp` | 32.635 | 34.165 | 1.530 | Big Block era |
| 14 | `shot-14.webp` | 34.165 | 37.485 | 3.320 | The Big Block had arrived |
| 15 | `shot-15.webp` | 37.485 | 40.205 | 2.720 | Two years later |
| 16 | `shot-16.webp` | 40.205 | 43.615 | 3.410 | Then the C2 ended |
| 17 | `shot-17.webp` | 43.615 | 45.915 | 2.300 | So this car became |
| 18 | `shot-18.webp` | 45.915 | 49.845 | 3.930 | The last of the old shape |
| 19 | `shot-19.webp` | 49.845 | 54.445 | 4.600 | That is why it stands apart |
| 20 | `shot-20.webp` | 54.445 | 60.000 | 5.555 | And final cars do not come back. |

## Composition clip windows

Each plate sits on its own `data-track-index` so the lint gate sees one timed element per track; `z-index` keeps the stacking order. Each incoming plate starts `0.250 s` before its visual cut and fades to full opacity at that cut.

| # | Track | `data-start` | `data-duration` | Fade-in |
|---:|---:|---:|---:|---:|
| 01 | 0 | 0.000 | 1.615 | none |
| 02 | 1 | 1.365 | 3.060 | 1.365 → 1.615 |
| 03 | 2 | 4.175 | 2.310 | 4.175 → 4.425 |
| 04 | 3 | 6.235 | 3.550 | 6.235 → 6.485 |
| 05 | 4 | 9.535 | 2.920 | 9.535 → 9.785 |
| 06 | 5 | 12.205 | 2.860 | 12.205 → 12.455 |
| 07 | 6 | 14.815 | 2.730 | 14.815 → 15.065 |
| 08 | 7 | 17.295 | 3.030 | 17.295 → 17.545 |
| 09 | 8 | 20.075 | 4.160 | 20.075 → 20.325 |
| 10 | 9 | 23.985 | 3.220 | 23.985 → 24.235 |
| 11 | 10 | 26.955 | 2.320 | 26.955 → 27.205 |
| 12 | 11 | 29.025 | 3.610 | 29.025 → 29.275 |
| 13 | 12 | 32.385 | 1.780 | 32.385 → 32.635 |
| 14 | 13 | 33.915 | 3.570 | 33.915 → 34.165 |
| 15 | 14 | 37.235 | 2.970 | 37.235 → 37.485 |
| 16 | 15 | 39.955 | 3.660 | 39.955 → 40.205 |
| 17 | 16 | 43.365 | 2.550 | 43.365 → 43.615 |
| 18 | 17 | 45.665 | 4.180 | 45.665 → 45.915 |
| 19 | 18 | 49.595 | 4.850 | 49.595 → 49.845 |
| 20 | 19 | 54.195 | 5.805 | 54.195 → 54.445 |

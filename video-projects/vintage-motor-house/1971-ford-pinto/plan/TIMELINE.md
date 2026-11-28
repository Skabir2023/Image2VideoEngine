# TIMELINE — 1971 Ford Pinto, "Ford Would Not Call the Pinto Defective"

Every number below is measured from the delivered file at
`renders/Ford Would Not Call the Pinto Defective.mp4`, not from the build.

## The film

| | |
| --- | --- |
| Duration | **27.900 s** (1674 frames) |
| Frame | 1080 × 1920, 60 fps, h.264 + aac 192k |
| Voice | `audio/paragraph/line-01-v120.wav` — Kokoro `am_adam`, 59 words, 24.173 s of file. `voice.json` records the take at **speed 0.80**: the paragraph was re-read slower and the file kept the name from the 1.2 pass |
| Speech span | first word 1.000 → last word 24.625 = **23.625 s**, **2.50 w/s** |
| Mix | `audio/final-audio.wav`, 27.930 s (`LEAD` 1.00 s, `TAIL` 0.030 s) |
| Loudness, delivered | **−14.4 LUFS**, true peak **−2.83 dBFS** |
| Title | Ford Would Not Call the Pinto Defective (7 words) |
| Thumbnail | `thumbnail/thumbnail.jpg` + `thumbnail-square.jpg`, cut from frame 0, scored **90.4 / 100** |

The film opens on its own thumbnail: scene 0 is the scored card, held for 60 frames. Frame 0 of the
delivery and the picture the page posts are the same picture by construction.

## Scenes and cuts

Cuts are 60–73 ms before the first word of the line they open. The cut frames are the ones
`tools/scan.py` reports as hard jumps in the finished file, so the build and the render agree.

| # | Scene | Starts | Ends | Frames | Cut frame | Still | Beat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | s00-thumb | 0.000 | 1.000 | 60 | — | 11-hero-dusk | the card: the words and the number |
| 1 | s01-behind | 1.000 | 2.950 | 117 | 60 | 01-rear-quarter | the gas tank sits behind the rear bumper |
| 2 | s02-bumper | 2.950 | 4.450 | 90 | 177 | 02-rear-bumper | rear-ended… |
| 3 | s03-split | 4.450 | 6.867 | 145 | 267 | 03-rear-close | the tank split open |
| 4 | s04-told | 6.867 | 9.800 | 176 | 412 | 04-side-profile | in May 1978 the government told Ford |
| 5 | s05-defective | 9.800 | 12.417 | 157 | 588 | 05-behind-axle | the fuel system was defective |
| 6 | s06-recalled | 12.417 | 15.317 | 174 | 745 | 06-wheel-macro | Ford recalled 1,500,000 cars |
| 7 | s07-denied | 15.317 | 17.567 | 135 | 919 | 10-front-quarter | and still denied it was a defect |
| 8 | s08-charged | 17.567 | 19.150 | 95 | 1054 | 08-rear-night | so Indiana charged Ford |
| 9 | s09-homicide | 19.150 | 21.200 | 123 | 1149 | 07-grille-macro | with three counts of reckless homicide |
| 10 | s10-first | 21.200 | 23.733 | 152 | 1272 | 09-front-static | a first for an American corporation |
| 11 | s11-cleared | 23.733 | 25.500 | 106 | 1424 | 01-rear-quarter | the jury cleared it |
| 12 | s12-verdict | 25.500 | 27.900 | 144 | 1530 | 11-hero-dusk | **VOLUNTARY** |

Frames sum to exactly **1674** = `round(27.900 × 60)` — no rounded `TOTAL`.

Eleven distinct plates for thirteen scenes; the longest a still stays on screen is **2.933 s**
(s04-told), under the 3.25 s ceiling. `01-rear-quarter` and `11-hero-dusk` each carry two scenes.

## Word times (absolute, +1.00 s LEAD)

59 words, in spoken order, copied from the `W` map in `scenes.py`:

| Word | At | Word | At | Word | At |
| --- | --- | --- | --- | --- | --- |
| the | 1.000 | pintos | 1.239 | gas | 1.911 |
| tank | 2.195 | sat | 2.594 | behind | 3.010 |
| the_2 | 3.390 | rear | 3.581 | bumper | 3.858 |
| rearended | 4.510 | the_3 | 5.500 | tank_2 | 5.732 |
| split | 6.015 | open | 6.385 | and | 6.940 |
| in | 7.126 | may | 7.331 | y1978 | 7.517 |
| the_4 | 8.780 | government | 8.967 | told | 9.367 |
| ford | 9.870 | the_5 | 10.239 | fuel | 10.440 |
| system | 10.832 | was | 11.433 | defective | 11.860 |
| ford_2 | 12.480 | recalled | 12.746 | one | 13.380 |
| and_2 | 13.619 | a | 13.895 | half | 13.932 |
| million | 14.281 | cars | 14.795 | and_3 | 15.200 |
| still | 15.365 | denied | 15.714 | it | 16.137 |
| was_2 | 16.265 | a_2 | 16.486 | defect | 16.550 |
| so | 17.630 | indiana | 17.828 | charged | 18.443 |
| ford_3 | 19.210 | with | 19.483 | reckless | 19.756 |
| homicide | 20.311 | a_3 | 21.270 | first | 21.470 |
| for | 21.793 | an | 21.984 | american | 22.124 |
| corporation | 22.638 | the_6 | 23.800 | jury | 23.950 |
| cleared | 24.192 | it_2 | 24.625 | | |

## Sound

Four slots, in the order `audio/build_final.py` lays them down (`TAIL = 0.030`):

| | What | Where |
| --- | --- | --- |
| recording | `engine-start-idle-rev_nhumphrey_pixabay-33510.mp3`, cranking and catching | 0.000 – 1.000, alone, under the card |
| slice | the same recording's idle, looped under the voice | 1.000 – 24.980, ducked 12 dB by the transcript |
| level | the voice, `am_adam` at 0.80, 23.625 s of speech from 1.000 | 1.000 – 24.950 |
| alternates | `car-engine-roaring-376881.mp3` roars once at **24.980**, the thump lands **25.500** on the closing card | 24.980 – 27.900 |

3 library recordings, 0 SFX one-shots this film. The duck is built from the transcript, not from a
gate: `DUCK_ATTACK = 0.020`, and the bed never rises into a word gap shorter than 120 ms.

## What the render and the scan said

`tools/render-all.sh` end to end, then `tools/scan.py`:

- **1674 frames**, `frame0_blank: false`, `frame0_std: 61.55` — the card is on frame 0, not a fade;
- **12 hard jumps**, exactly the twelve cut frames above and no others;
- **no black frames**, **no one-frame pops**;
- mux `-c:v copy`, so the picture in the delivery is the picture that was rendered;
- `thumbnail/thumbnail.jpg` 1080 × 1920 and `thumbnail/thumbnail-square.jpg` 1080 × 1080, cut from
  frame 0 at 0.000 s by `tools/thumbs.py export`.

## The thumbnail

Design first, then the film — `plan/THUMBNAIL.md` carries the ten metrics and the verdict.

| | |
| --- | --- |
| Plate | `stills/11-hero-dusk.png` (shot for the card: low three-quarter, top third clear) |
| Words | `FORD CALLED IT` / **`VOLUNTARY`** on the plate, `1,500,000` and the tally under it |
| Score | **90.4 / 100** — gate 90 — passed before the film was built |
| Weakest | `colour` 0.70 (a hazy dusk plate is muted), `sharp` 0.72, `room` 0.69 |

Nothing in the card is animated, and it is 1.000 s long, so frame 0 is already the finished design.

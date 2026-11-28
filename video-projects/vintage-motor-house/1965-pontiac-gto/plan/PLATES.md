# PLATES — 1965 Pontiac GTO · *The Car That Started the Muscle Car Era*

Seven photoreal photographs, one car, shot through Meta AI in a single chat. `tools/shoot_plates.py`
reads the identity block and the table below and writes the files into `stills/` at 1080×1920.

Each prompt = identity block + framing + a location chosen by `n` + the fixed tail (restored,
no people, no animals, no text). The car must read as one car across all plates, so the identity
block is repeated verbatim in every prompt by the tool.

## Car identity block

a 1965 Pontiac GTO two-door coupe in vintage bronze metallic paint, chrome side trim and grille
with the round GTO badge, round headlights with chrome bezels, whitewall tyres on steel wheels with
chrome hubcaps, the mid-size Tempest body shape with the big-block proportions underneath

## The plates

Seven plates for a ~21 s read at the page's 3 s plate cadence: `ceil(21 / 3) = 7`, and the hero is
the card, so it is not counted twice.

| # | File | Framing clause | Scenes |
|---|------|----------------|--------|
| 11 | `11-hero.png` | the thumbnail plate: dramatic three-quarter front view from low, the car large and close filling the middle of the frame, headlamps and parking lights lit, hard side light raking the flank and a hard shadow running toward the camera, clean sky and empty road across the top third for the headline | 0 (the card) and 12 (the close) |
| 1 | `01-front-quarter.png` | three-quarter front view at chest height, headlamps and chrome grille in the lower half, the whole car in frame with road under it | 1 (the bet: big block in a mid-size) |
| 2 | `02-side.png` | dead-side profile with both wheels square to the camera, low camera, the whole car in frame with air above and road below | 2 (the engine under the skin) |
| 3 | `03-engine-bay.png` | engine bay macro from inside the wheel arch, the 389 V8 block and chrome valve covers filling the frame, shallow depth of field | 3 (the number: 363 hp, 4.9 s) |
| 4 | `04-interior.png` | bench seat and three-spoke steering wheel, dash with the GTO round badge, the cabin holding the big engine it was built for | 4 (the cockpit of the bet) |
| 5 | `05-hood.png` | the hood and fender with the long hood and the big-engine proportions, the chrome grille behind | 5 (the era it started) |
| 6 | `06-wheel.png` | wheel and hubcap macro at ground level, tyre tread and chrome hubcap, the fender and arch behind | 6 (the number held over the machine) |

`03-front-quarter.images.json` is a rejected attempt in the same shape as the Pinto's: the
front three-quarter was shot for the hook and the engine bay for the number, and the hook's plate is
the whole-car front three-quarter, not a beauty shot. The `.images.json` files are the generator's
own records; only the `.png` beside a name above is a plate.

## What the card needed from its plate

`11-hero.png` was shot **for the thumbnail**, not chosen from the set afterwards: the car fills the
middle, the sky and road are empty across the top third, and the light is hard enough to keep the
flank separate from the road. `tools/thumbs.py` scored it 90.4 / 100 with the headline in place; the
weak metrics are `colour` 0.70 and `sharp` 0.72 — a bronze metallic plate is muted and soft — and
both were accepted because the words carry the card and the number sits on a scrim, not on sky.

## Next

`python3 tools/thumbs.py video-projects/vintage-motor-house/1965-pontiac-gto --plate stills/11-hero.png
--kicker "1965 · PONTIAC GTO" --line1 "THE FIRST" --line2 "MUSCLE CAR" --number "363"
--label "PONTIAC GTO · 389 V8"`

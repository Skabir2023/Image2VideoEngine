# PLATES — Ford Would Not Call the Pinto Defective

Eleven photoreal photographs, one car, shot through Meta AI in a single chat. `tools/shoot_plates.py`
reads the identity block and the table below and writes the files into `stills/` at 1080×1920.

Each prompt = identity block + framing + a location chosen by `n` + the fixed tail (restored,
no people, no animals, no text). The car must read as one car across all eleven, so the identity
block is repeated verbatim in every prompt by the tool.

The earlier build of this film used drawn "archive board" plates (documents, diagrams, stamps).
Those are preserved in `stills/_boards/` and are no longer used: the film is now photographs with
the facts carried by HyperFrames type and charts on top.

## Car identity block

a 1971 Ford Pinto two-door sedan in faded olive-green metallic paint, chrome front and rear
bumpers with black rubber guards, thin whitewall tyres on steel wheels with chrome hubcaps,
rectangular tail lights, small round side mirror, the period-correct body shape down to the
flat tail panel and the single exhaust tip

## The plates

Thirteen scenes on eleven plates: `01-rear-quarter` and `11-hero-dusk` are each used twice, once in
their own beat and once at the close. The plate at `#` 1 is the scene-0 card, so it carries the most
demanding composition — the top third has to be clean enough for two lines of Anton.

| # | File | Framing clause | Scenes |
|---|------|----------------|--------|
| 11 | `11-hero-dusk.png` | the thumbnail plate: dramatic three-quarter front view from almost on the tarmac, the car large and close filling the middle of the frame, headlamps and parking lights lit, hard side light raking the flank and a hard shadow running toward the camera, clean sky and empty road across the top third for the headline | 0 (the card) and 12 (the close) |
| 1 | `01-rear-quarter.png` | three-quarter rear view from low behind the car, tail panel and chrome rear bumper filling the lower third, the fuel filler cap behind the rear panel visible | 1 (the tank sits behind the bumper) and 11 (the jury cleared it) |
| 2 | `02-rear-bumper.png` | tight close-up of the rear bumper and tail panel from knee height, the chrome overhang and the seam between bumper and body, exhaust pipe below | 2 (rear-ended) |
| 3 | `03-rear-close.png` | tight rear-quarter close-up from the height of the tail light, the right rear lamp and the chrome bumper guard filling the frame, exhaust tip below, the car parked on grass with trees behind — the damage beat, so no wide context | 3 (it split open) |
| 4 | `04-side-profile.png` | dead-side profile with both wheels square to the camera, low camera, the whole car in frame with air above and road below | 4 (May 1978, the government's finding) |
| 5 | `05-behind-axle.png` | the rear axle and the flat fuel tank seen from ground level looking under the back of the car, leaf springs, exhaust run and the tank where it hangs behind the axle | 5 (the fuel system was defective) |
| 6 | `06-wheel-macro.png` | wheel and hubcap macro at ground level, tyre tread and chrome hubcap, the sill and rear arch behind | 6 (1,500,000 recalled) |
| 7 | `07-grille-macro.png` | grille and headlamp macro, chrome, glass and the panel gap, shallow depth of field | 9 (three counts of reckless homicide) |
| 8 | `08-rear-night.png` | three-quarter rear with the tail lights lit, chrome picking up the last of the light, the car parked and still | 8 (Indiana charged Ford) |
| 9 | `09-front-static.png` | straight-on front view, symmetrical, centred, the car standing still, filling the frame edge to edge | 10 (a first for an American corporation) |
| 10 | `10-front-quarter.png` | three-quarter front view at chest height, headlamps and chrome grille in the lower half, the whole car in frame with road under it | 7 (still denied it was a defect) |

`03-front-quarter.images.json` is a rejected attempt: the front three-quarter never came back and
the film's third beat is a damage beat, not a beauty shot, so the plate was re-shot as
`03-rear-close.png`. The `.images.json` files are the generator's own records; only the `.png`
beside a name above is a plate.

## What the card needed from its plate

`11-hero-dusk.png` was shot **for the thumbnail**, not chosen from the set afterwards
(`.agents/manual/21-thumbnail.md`): the car fills the middle, the sky and road are empty across the
top third, and the light is hard enough to keep the flank separate from the road. `tools/thumbs.py`
scored it 90.4 / 100 with the headline in place; its weak metrics are `colour` 0.70 and `sharp` 0.72
— a hazy dusk plate is muted and soft — and both were accepted because the words carry the card and
the number sits on a scrim, not on sky.

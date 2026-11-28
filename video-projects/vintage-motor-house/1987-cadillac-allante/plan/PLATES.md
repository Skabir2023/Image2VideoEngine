# PLATES — 1987 Cadillac Allanté

Fifteen photoreal photographs, one car, shot through Meta AI in a single chat. `tools/shoot_plates.py`
reads the identity block and the table below and writes the files into `stills/` at 1080×1920.

Each prompt = identity block + framing + a location chosen by `n` + the fixed tail (restored, no
people, no animals, no text). The identity block is repeated verbatim in every prompt by the tool,
so twelve pictures read as one car.

## Car identity block

a pearl-white 1987 Cadillac Allanté two-seat convertible roadster with the Pininfarina body, the
long low wedge nose with slim horizontal grille and flush rectangular headlamps, body-colour
bumpers, the smooth aluminium hardtop fitted, tan leather interior, silver multi-spoke alloy
wheels, and the small chrome "Allanté" script on the rear deck

## The plates

Fifteen plates for fifteen scenes, one file each, no file used twice. The six fixed angles come
first, in the page's order — front ¾ · side · rear · engine bay · interior · wheel — and the nine
after them are the plates this story needs and no other car could use. `01-hero` is the scene-0
card, so it carries the most demanding composition: the top third has to be clean enough for two
lines of Anton. `13-nose`, `14-lot` and `15-liftoff` were added after the first twelve came back:
the measured read put the price, the sales figure and the 747 on beats of their own, and the
fifty-six-a-time scene ran 3.32 s, past the 3.25 s still ceiling, until the jet lifting off split
it in two.

| # | File | Framing clause | Scene |
|---|------|----------------|-------|
| 1 | `01-hero.png` | the thumbnail plate: dramatic three-quarter front view from almost road level, the car large and close filling the middle of the frame, headlamps and parking lights lit, a hard side light raking the flank and a hard shadow running toward the camera, clean sky and empty road across the top third for the headline | 0 — the card, and only the card |
| 2 | `02-side.png` | dead-side profile with both wheels square to the camera, low camera, the whole car in frame with air above and road below, the long wedge and the short deck reading as one line | 1 — Cadillac priced the Allanté |
| 3 | `03-rear.png` | three-quarter rear view from low behind the car, the tall ribbed tail lamps and the chrome script on the deck filling the lower third, the wide tail panel square to the camera | 2 — at $54,700 |
| 4 | `04-engine.png` | the engine bay open, the wide aluminium V8 filling the frame between the strut towers, cast cam covers and a transverse front-drive transaxle below, shot straight down into the bay | 13 — the engine it deserved finally arrived |
| 5 | `05-interior.png` | the cockpit from the open driver's door at hip height, tan leather seats, the angled centre stack of electronic controls with no knobs, the squared instrument binnacle ahead of the wheel | 9 — lost to the Mercedes |
| 6 | `06-wheel.png` | wheel and alloy macro at ground level, the multi-spoke silver rim and the tyre tread filling the frame, the sill and wheel arch behind it | 10 — so in seven years it averaged |
| 7 | `07-cradle.png` | a bare painted Allanté body shell with no glass, no lights and no wheels, strapped into a ribbed aluminium air-cargo cradle on a loading floor, the aircraft hold's curved wall and cargo rails behind it, one body only | 4 — flew every body in from Pininfarina |
| 8 | `08-nose-door.png` | the Allanté body shell on a cargo loader at the open nose door of a white four-engine airliner, the door's curved frame around it, the aircraft filling the frame behind | 5 — fifty-six at a time, in a |
| 9 | `09-tarmac.png` | the finished car standing on an airport apron with a white four-engine airliner parked behind it, the aircraft's fuselage and wing crossing the frame behind the roofline, hard tarmac light | 7 — the longest assembly line in the world |
| 10 | `10-roof-rain.png` | tight three-quarter front close-up with rain on the car, beads of water standing on the soft top and running down the side glass, the hood wet and reflective, overcast blue-grey light | 8 — it landed with a leaking roof |
| 11 | `11-badge.png` | macro of the rear deck script and the Cadillac crest, chrome lettering sharp against the paint, shallow depth of field | 12 — Cadillac killed it |
| 12 | `12-close.png` | tight three-quarter rear at dusk, the tail lamps lit and the long rear deck running away from the camera, low warm light, the car alone on an empty road | 14 — the closing plate |
| 13 | `13-nose.png` | tight macro of the front of the car, the slim horizontal grille and one rectangular headlamp filling the frame, the full width of the nose edge to edge, shallow depth of field | 3 — more than twice the DeVille beside it |
| 14 | `14-lot.png` | the car parked alone in a vast empty concrete lot, white parking bay lines running away behind it, one car and nothing else in frame | 11 — just over three thousand cars a year |
| 15 | `15-liftoff.png` | a white four-engine airliner climbing steeply away just after take-off, gear still down, dusk sky and empty runway dropping away below, the aircraft large in the upper half of the frame | 6 — in a 747 |

## What the card needed from its plate

`01-hero.png` is shot **for the thumbnail**, not chosen from the set afterwards
(`.agents/manual/21-thumbnail.md`): the car fills the middle, the sky and road are empty across the
top third, and the light is hard enough to keep a white flank separate from the road. It is scored
with its words by `tools/thumbs.py` before anything is built, and the film opens on that frame.

## Note on the two aircraft plates

`07-cradle` and `08-nose-door` are the story's engine — the "Air Bridge" is why this car is
unforgettable — so they earn their place, and the car (its own body shell) is the subject in both.
If Meta AI returns a hold full of cars, or an aircraft that reads as a toy, the plate is re-shot
with one body only named again in the framing clause; the shoot is one chat, one prompt at a time.

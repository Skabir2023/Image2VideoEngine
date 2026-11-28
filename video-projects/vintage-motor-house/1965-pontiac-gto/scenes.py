#!/usr/bin/env python3
"""The Car That Started the Muscle Car Era — the Fusion Motion build. Data only: `tools/scene_builder.py` writes the compositions.

This is the shape of the 1971 Ford Pinto delivery, kept because it worked: a photograph carries
the story, a motion graphic says the one thing a photograph cannot, and the film opens on the
thumbnail the page posts. It carries **no numbers** — every number in a finished `scenes.py` is a
measurement of that film's own voice, and an estimate here would put every cut in the wrong place.

## The three layers, and nothing else

  plate   one AI still every 3 s, from the image-to-video route (Meta AI in the browser). The
          camera in the builder pushes, trucks and cranes it; the still never moves itself.
  graphic the engine's own kit — `assets/mg.js` for drawn graphics, `assets/vfx.js` for light.
          This is the half that makes a still feel filmed rather than held.
  card    scene 0. Scored to 90 at plate time into `qa/thumb.json`, drawn by the engine
          (`tools/thumb_card.py`) into the first second of the film, exported to
          `thumbnail/thumbnail.jpg`. Nothing about it is written in this file.

## Order — the card comes before anything is built

  1. car + facts, and the viral score, into `plan/`
  2. **card** — `python3 tools/thumbs.py <film> --plate stills/<hero>.png …`, exits non-zero
     under 90; change the design, re-score, only then go on
  3. voice — one Kokoro take at speed 1.2 → `audio/paragraph/line-01-v120.wav`, transcribed
  4. plates — one still per 3 s, the six fixed angles first, named `01-…` upward
  5. this table — `LEAD`, `W` and `SCENES` measured off that transcript
  6. `python3 tools/scene_builder.py <film>` — compositions, then the card into scene 0
  7. `audio/build_final.py` — the mix, then render, lint and the frame scan
  8. the caption, the score, the queue

## The scene dict

    dict(
        file="s06-count", n=6, frames=174,
        still="06-wheel-macro.png", seed=43, focus="56% 54%", zoom0=1.12,
        scrim="top",                                # "top" | "bottom" — keeps the card legible
        blur_in=True, blur_out=True,                # the seam at this scene's head and tail
        shots=[dict(t=0, dur="full", move="orbitR", by=26),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick="9 JUNE 1978", kick_at=W["ford_2"],
        big=[("FORD", ""), ("RECALLED", "red")], b1_at=W["recalled"], b2_at=W["one"],
        mg=[dict(kind="count", top=1080, at=W["million"], to=1500000, round=1000,
                 bars=15, kicker="VEHICLES RECALLED", note="15 BARS · 100,000 CARS EACH")],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),

Times are **absolute film time**; the builder shifts them to scene time and refuses one that
lands outside its own scene. `frames = round(seconds * 60)`, and the frames must sum to
`total * 60` exactly.

## The ladder — thirteen scenes, the Pinto's proportions

Two motion beats in thirteen is the discipline, not a shortage. A beat earns its graphic by being
the sentence with a number or a list in it.

    00  card        60 f   the scored plate, the headline, the tally — nothing arriving
    01  hook        the fact, in one low frame: what the film is about
    02  detail      a macro of the part that matters
    03  event       the moment it went wrong, one shake on the hit
    04  record      the document or the date, set as the kicker
    05  finding     the technical word, on a frame that shows the mechanism
    06  number      `count` — the size of it, rolled, with its tally behind
    07  denial      the pushback, on the badge or the grille
    08  list        `rows` — the charges, or the reasons, wiped in one at a time
    09  name        the sharpest word of all, printed over a macro
    10  first       why it matters: the precedent, the record
    11  outcome     where it ended, on the frame the film opened on
    12  closing     the card's own words again, held while the engine answers

Scene 0 is one dict like any other — 60 frames, `scrim="top"`, `blur_in=False`, on the plate that
was scored, with `kick`/`big` left `None` because the card draws its own words. Scene 12 repeats
the card's headline: the last frame and the thumbnail are the same claim, so the loop back to the
feed is seamless and the film never ends on something the card did not promise.

## The graphic kinds

`count` rolls a number (`to`, `from`, `round`, `bars`, `kicker`, `note`); `rows` wipes a list in
(`rows`, `stagger`, `note`); `route` draws a journey between two names; `bars` measures two values
against each other; `line` runs a span with a head that stays lit; `tally` is one mark per unit;
`grid` is a count you can see. Specs and their defaults are documented at the top of
`assets/mg.js`, and `fx=[…]` takes `sweep`, `rain`, `motes` from `assets/vfx.js`.

A graphic lands **on the word that needs it** (`at=W["million"]`), never on the cut, and one scene
carries one beat: two graphics on one photograph read as a dashboard.
"""
FILM = "The Car That Started the Muscle Car Era"
COMPOSITION_ID = "1965-pontiac-gto-reel"
FPS = 60
LEAD = 1.00
PAD = 0.00

W = {
    "pontiac": 1.000, "put": 1.483, "a": 1.730, "big": 1.805, "block": 2.095,
    "in": 2.460, "a_2": 2.621, "midsize": 2.696, "car": 3.560, "a_3": 4.057,
    "v8": 4.165, "of": 4.594, "hp363": 4.808, "horsepower": 5.794,
    "under": 6.457, "the": 6.652, "hood": 6.730, "of_2": 6.886, "a_4": 6.964,
    "body": 7.062, "that": 7.227, "was": 7.452, "never": 7.647, "meant": 7.900,
    "for": 8.183, "it": 8.530, "and": 8.724, "pontiac_2": 8.918, "called": 9.518,
    "the_2": 9.756, "result": 10.100, "the_3": 10.520, "gto": 10.950,
    "the_4": 11.427, "car_2": 11.513, "started": 11.658, "the_5": 12.007,
    "muscle": 12.152, "car_3": 12.450, "era": 12.730, "and_2": 12.939,
    "the_6": 13.065, "engine": 13.192, "that_2": 13.565, "started_2": 13.624,
    "it_2": 14.130, "is": 14.302, "still": 14.340, "the_7": 14.616, "one": 14.778,
    "every": 15.060, "fast": 15.470, "car_4": 15.613, "copies": 15.750,
}

SCENES = [
    dict(
        file="s00-thumb", n=0, frames=60,
        still="11-hero.png", seed=3, focus="50% 46%", zoom0=1.04,
        scrim="bottom", blur_in=False, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None,
    ),
    dict(
        file="s01-hook", n=1, frames=162,
        still="11-hero.png", seed=11, focus="50% 50%", zoom0=1.08,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0, dur="full", move="truckR", by=22)],
        kick="1965 · PONTIAC GTO", kick_at=W["pontiac"],
        big=[("PONTIAC", ""), ("PUT A BIG BLOCK", "red")], b1_at=W["pontiac"], b2_at=W["big"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None,
    ),
    dict(
        file="s02-engine", n=2, frames=300,
        still="03-engine-bay.png", seed=17, focus="50% 54%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.12),
               dict(t=0, dur="full", move="truckL", by=18)],
        kick=None, kick_at=None,
        big=[("389 V8", ""), ("363 HP", "red")], b1_at=W["v8"], b2_at=W["hp363"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=[dict(kind="count", top=1080, at=W["hp363"], to=363, round=1,
                 bars=6, kicker="HORSEPOWER", note="389 CUBIC INCHES")],
    ),
    dict(
        file="s03-gto", n=3, frames=150,
        still="01-front-quarter.png", seed=23, focus="50% 56%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.13),
               dict(t=0.25, dur="rest", move="craneUp", by=20)],
        kick="THE RESULT", kick_at=W["result"],
        big=[("PONTIAC CALLED", ""), ("IT GTO", "red")], b1_at=W["pontiac_2"], b2_at=W["gto"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None,
    ),
    dict(
        file="s04-era", n=4, frames=96,
        still="02-side.png", seed=31, focus="50% 52%", zoom0=1.06,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckR", by=40),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick="1965", kick_at=W["the_4"],
        big=[("STARTED THE", ""), ("MUSCLE CAR ERA", "red")], b1_at=W["started"], b2_at=W["muscle"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None,
    ),
    dict(
        file="s05-engine", n=5, frames=84,
        still="05-hood.png", seed=37, focus="50% 56%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.11),
               dict(t=0.20, dur="rest", move="craneDown", by=22)],
        kick=None, kick_at=None,
        big=[("THE ENGINE", ""), ("THAT STARTED IT", "red")], b1_at=W["engine"], b2_at=W["started_2"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None,
    ),
    dict(
        file="s06-copies", n=6, frames=108,
        still="04-interior.png", seed=43, focus="50% 54%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="orbitR", by=26),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick=None, kick_at=None,
        big=[("EVERY FAST CAR", ""), ("COPIES", "red")], b1_at=W["every"], b2_at=W["copies"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None,
    ),
    dict(
        file="s07-close", n=7, frames=90,
        still="11-hero.png", seed=53, focus="50% 50%", zoom0=1.04,
        scrim="bottom", blur_in=True, blur_out=False,
        shots=[dict(t=0, dur="full", move="pull", by=0.09)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None,
        foot="THE CAR THAT STARTED THE MUSCLE CAR ERA", foot_at=16.0,
        mg=None,
    ),
]

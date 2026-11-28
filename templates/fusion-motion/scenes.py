#!/usr/bin/env python3
"""{{FILM}} — the Fusion Motion build. Data only: `tools/scene_builder.py` writes the compositions.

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
FILM = "{{FILM}}"
COMPOSITION_ID = "{{ID}}"
FPS = 60
LEAD = 1.00      # 1.00 s of start alone; 2.00 for a film that opens on a two-second start
PAD = 0.00       # LEAD - 0.30 for the 30 s builds; 0.00 when the transcript is measured fresh

W = {
    # "million": 0.00,  ==  transcript time + LEAD
}

SCENES = [
    # one dict per shot, in the ladder and the shape documented above
]

if not SCENES or not W:
    raise SystemExit(
        f"{__file__} is a skeleton: it carries no measurements, so building it would put every\n"
        "cut and every card in the wrong place.\n"
        "  Fill LEAD, W and SCENES from this film's own transcript, then build again.\n"
        "  The shape of each scene dict is in the docstring at the top of this file."
    )

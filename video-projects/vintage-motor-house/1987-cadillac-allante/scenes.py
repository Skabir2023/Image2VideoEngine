#!/usr/bin/env python3
"""1987 Cadillac Allanté — Flown In By Jet, Killed By Cadillac — data only.

`tools/scene_builder.py` writes the compositions from this file; `insets.py` then adds the one
layer a photograph cannot say: the scored thumbnail card on scene 0.

Measured, not guessed. The take is `audio/paragraph/line-01-v120.wav` after `voice_trim.py` at
`am_michael 1.05`: 27.878 s, 77 words, last word ends 28.650 s of film when the voice is placed at
`LEAD`. `W` is that transcript shifted by `LEAD`, because the picture clock starts where the film
does. 77 words over 27.878 s is 2.76 words/s — inside the page's 2.0–3.0 band, and `tools/score.py`
refuses anything faster, which is what 1.20 speed produced (28.250 s at 2.97 w/s, and a read that
clipped its own consonants).

Fifteen scenes over 31.050 s = 1863 frames at 60 fps. Scene 0 is the thumbnail: one second of the
hero plate carrying the headline and the number, so the film opens on the frame a stranger sees in
the feed. The other fourteen average 2.15 s, and every cut lands in a measured pause 53–67 ms
before the word that starts its beat, never on a round number:

    scene  start   frames  film s   before the word     pause it lands in
    00     0.000     60    1.000    —                   the engine start, no voice
    01     1.000    121    3.017    "Alanté"     3.080  2.900–3.080 (63 ms early)
    02     3.017    148    5.483    "more"       5.540  5.310–5.540 (57 ms early)
    03     5.483    138    7.783    "and"        7.842  7.700–7.842 (59 ms early)
    04     7.783    153   10.333    "fifty-six"  10.400 10.290–10.400 (67 ms early)
    05    10.333    118   12.300    "in"         12.352 12.190–12.352 (52 ms early)
    06    12.300     81   13.650    "calling"    13.710 13.500–13.710 (60 ms early)
    07    13.650    185   16.733    "It"         16.787 16.570–16.787 (54 ms early)
    08    16.733     81   18.083    "and"        18.150 18.000–18.150 (67 ms early)
    09    18.083    162   20.783    "So"         20.840 20.600–20.840 (57 ms early)
    10    20.783    104   22.517    "just"       22.570 22.390–22.570 (53 ms early)
    11    22.517    124   24.583    "and"        24.650 24.450–24.650 (67 ms early)
    12    24.583    103   26.300    "the"        26.360 26.200–26.360 (60 ms early)
    13    26.300    137   28.583    — the engine arrives, then the last word ends 28.650
    14    28.583    148   31.050    — the closing card holds 2.47 s while the engine answers

60+121+148+138+153+118+81+185+81+162+104+124+103+137+148 = **1863** = 31.050 s × 60.

Fifteen plates carry the fifteen shots, no still used twice: `ceil(31.05 / 3) = 11` is the floor,
and the longest a still stays on screen is **3.083 s** (s07), inside the page's 3.25 s ceiling.
The short ones are short on purpose — `81` frames (1.35 s) on the jet lifting off is the beat the
film turns on, and a picture that brief reads as a cut, not as a slideshow.

Build with:  python3 tools/scene_builder.py video-projects/vintage-motor-house/1987-cadillac-allante
Then:        python3 video-projects/vintage-motor-house/1987-cadillac-allante/insets.py
"""
FILM = "1987 Cadillac Allanté — Flown In By Jet, Killed By Cadillac"
COMPOSITION_ID = "1987-cadillac-allante-reel"
FPS = 60
LEAD = 1.00
PAD = 0.00

# transcript time + LEAD; repeats carry their ordinal so a card can name one of them
W = {
    "cadillac": 1.000, "priced": 1.620, "the": 2.375, "alente": 3.080, "at": 3.627,
    "y54700": 4.080, "more": 5.540, "than": 5.766, "twice": 6.126, "the_2": 6.475,
    "deville": 6.650, "beside": 7.071, "it": 7.640, "and": 7.842, "flew": 7.976, "every": 8.230,
    "body": 8.522, "in": 8.865, "from": 8.955, "pininfarina": 9.246, "y56": 10.400, "at_2": 11.700,
    "a": 11.833, "time": 11.904, "in_2": 12.352, "a_2": 12.501, "y747": 12.674, "calling": 13.710,
    "it_2": 14.202, "the_3": 14.347, "longest": 14.549, "assembly": 15.141, "line": 15.734,
    "in_3": 15.902, "the_4": 16.036, "world": 16.390, "it_3": 16.787, "landed": 16.818,
    "with": 17.199, "a_3": 17.323, "leaking": 17.370, "roof": 17.728, "and_2": 18.150,
    "still": 18.311, "lost": 18.597, "to": 18.839, "the_5": 18.982, "mercedes": 19.125,
    "it_4": 19.591, "was": 19.707, "built": 19.877, "to_2": 20.164, "beat": 20.280, "so": 20.840,
    "in_4": 20.885, "seven": 21.032, "years": 21.439, "it_5": 21.801, "averaged": 21.948,
    "just": 22.570, "over": 22.875, "y3000": 23.360, "cars": 23.700, "a_4": 24.051, "year": 24.129,
    "and_3": 24.650, "cadillac_2": 25.130, "killed": 25.468, "it_6": 25.810, "the_6": 26.360,
    "year_2": 26.637, "the_7": 26.938, "engine": 27.006, "it_7": 27.265, "deserved": 27.383,
    "finally": 27.980, "arrived": 28.248,
}

SCENES = [
    # 00 — the thumbnail. The chosen plate, the headline and the number, all drawn on frame 0 by
    #      `insets.py`, so the first frame of the film is the picture the page posts.
    dict(
        file="s00-thumb", n=0, frames=60,
        still="01-hero.png", seed=3, focus="46% 50%", zoom0=1.04,
        scrim="top", blur_in=False, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 01 — Cadillac priced the Allanté. Dead-side, the long wedge reading as one line.
    dict(
        file="s01-priced", n=1, frames=121,
        still="02-side.png", seed=11, focus="50% 54%", zoom0=1.06,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.08),
               dict(t=0, dur="full", move="truckR", by=26)],
        kick="1987 · CADILLAC ALLANTÉ", kick_at=W["cadillac"],
        big=[("BUILT TO", ""), ("BEAT MERCEDES", "small")],
        b1_at=W["priced"], b2_at=W["the"], b2_size="small",
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # a light crossing the flank as the name lands: the one thing a still cannot do
        fx=[dict(kind="sweep", at=1.10, dur=1.15, gain=0.92, bandW=460)],
    ),
    # 02 — at $54,700. Behind the tail, trucking left off the deck.
    dict(
        file="s02-price", n=2, frames=148,
        still="03-rear.png", seed=17, focus="52% 58%", zoom0=1.08,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0, dur="full", move="truckL", by=20)],
        kick=None, kick_at=None,
        big=[("AT", ""), ("$54,700", "red")], b1_at=W["at"], b2_at=W["y54700"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # every number in this film counts up; the price rolls in on its own line
        roll=dict(dur=0.62, seed=202), roll_el="b2",
        fx=[dict(kind="sweep", at=4.02, dur=1.05, gain=1.00, bandW=500)],
    ),
    # 03 — more than twice the DeVille beside it. The nose macro, a slow pull off the grille.
    dict(
        file="s03-twice", n=3, frames=138,
        still="13-nose.png", seed=23, focus="52% 46%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True, scrim_gain=1.05,
        shots=[dict(t=0, dur="full", move="pull", by=0.07),
               dict(t=0, dur="full", move="truckR", by=14)],
        kick="1987 COUPE DE VILLE · $21,316", kick_at=W["than"],
        big=[("TWICE THE", ""), ("DEVILLE", "red")], b1_at=W["twice"], b2_at=W["deville"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # the claim, to scale: two bars, the DeVille beside the Allante, and the ratio at card
        # size. Drew as a picture rather than a sentence — the difference is 430 px of bar.
        mg=[dict(kind="bars", top=820, left=62, width=760, at=W["deville"], dur=0.55,
                 gapY=200, rowH=96,
                 rows=[dict(label="$54,700", v=54700, red=True),
                       dict(label="$21,316", v=21316)], note="2.57\u00d7")],
    ),
    # 04 — and flew every body in from Pininfarina. A bare shell in the hold, crane up.
    dict(
        file="s04-flown", n=4, frames=153,
        still="07-cradle.png", seed=29, focus="48% 44%", zoom0=1.06,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.09),
               dict(t=0.20, dur="rest", move="craneUp", by=18)],
        kick="BODIES FROM PININFARINA", kick_at=W["body"],
        big=[("FLOWN IN", ""), ("FROM TURIN", "red")], b1_at=W["flew"], b2_at=W["pininfarina"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # the air bridge itself, drawn across the hold: Turin to Detroit, the plane riding the
        # head of the line and arriving on the word it lands on in the copy. Full width, because
        # the names are set at card scale (Anton 104) on the kit's own pool — at 600 px they were
        # footnotes, and a footnote on a white roof is not a graphic.
        mg=[dict(kind="route", top=770, left=62, width=956, at=W["flew"], dur=1.30,
                 **{"from": "TURIN", "to": "DETROIT"})],
    ),
    # 05 — fifty-six at a time. The shell at the open nose door, the aircraft filling the frame.
    dict(
        file="s05-count", n=5, frames=118,
        still="08-nose-door.png", seed=31, focus="53% 58%", zoom0=1.08,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckL", by=30),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick=None, kick_at=None,
        big=[("56", ""), ("AT A TIME", "red")], b1_at=W["y56"], b2_at=W["time"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        roll=dict(dur=0.50, seed=205),
        # fifty-six bodies, one cell each, filling in on the number: the count as a shape
        mg=[dict(kind="grid", top=900, left=62, cols=8, rows=7, cell=46, gap=13,
                 step=0.016, at=W["y56"])],
    ),
    # 06 — in a 747. The beat the film turns on: 1.35 s of the aircraft leaving the ground.
    dict(
        file="s06-liftoff", n=6, frames=81,
        still="15-liftoff.png", seed=37, focus="50% 44%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="craneUp", by=26),
               dict(t=0, dur="full", move="push", by=0.05)],
        extra_shakes=[dict(at=0.37, power=0.30, decay=0.18)],
        kick="THE ALLANTÉ AIR BRIDGE", kick_at=W["in_2"],
        big=[("747", ""), ("", "")], b1_at=W["y747"], b2_at=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        roll=dict(dur=0.46, seed=206),
    ),
    # 07 — calling it the longest assembly line in the world. The car on the apron, pull back.
    dict(
        file="s07-longest", n=7, frames=185,
        still="09-tarmac.png", seed=41, focus="50% 52%", zoom0=1.06,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="pull", by=0.10),
               dict(t=0, dur="full", move="truckR", by=22)],        kick=None, kick_at=None,
        big=[("LONGEST", ""), ("ASSEMBLY LINE", "small")], b1_at=W["longest"], b2_at=W["assembly"],
        # the line itself, ticked and still running, red head on the word
        mg=[dict(kind="line", top=830, left=62, width=956, ticks=26, dur=1.15,
                 at=W["longest"])], b2_size="small",
        rule=W["in_3"], lab=None, lab_at=None,
        foot="IN THE WORLD", foot_at=W["world"],
    ),
    # 08 — it landed with a leaking roof. Rain on the car, pushing in on the wet top.
    dict(
        file="s08-leak", n=8, frames=81,
        still="10-roof-rain.png", seed=43, focus="52% 52%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.12)],
        kick=None, kick_at=None,
        big=[("IT LANDED", ""), ("LEAKING", "red")], b1_at=W["landed"], b2_at=W["leaking"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # rain between the lens and the frame, seeded so every frame renders on its own. This is
        # the only scene where the weather is the sentence, so it is the only one that gets it
        fx=[dict(kind="rain", n=150, speed=1150, tilt=0.12, seed=8, fadeIn=0.30, at=16.740)],
    ),
    # 09 — and still lost to the Mercedes it was built to beat. The cockpit, trucking right.
    dict(
        file="s09-mercedes", n=9, frames=162,
        still="05-interior.png", seed=47, focus="46% 56%", zoom0=1.08,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckR", by=34),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick="THE BENCHMARK: 560 SL", kick_at=W["and_2"],
        big=[("STILL LOST", ""), ("TO MERCEDES", "red")], b1_at=W["still"], b2_at=W["mercedes"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        fx=[dict(kind="sweep", at=W["lost"], dur=0.95, gain=0.90, bandW=480)],
    ),
    # 10 — so in seven years it averaged. Wheel macro, orbiting the rim.
    dict(
        file="s10-average", n=10, frames=104,
        still="06-wheel.png", seed=53, focus="55% 68%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True, scrim_gain=1.05,
        shots=[dict(t=0, dur="full", move="orbitL", by=22),
               dict(t=0, dur="full", move="push", by=0.07)],
        kick=None, kick_at=None,
        big=[("SEVEN YEARS", ""), ("AVERAGED", "red")], b1_at=W["seven"], b2_at=W["averaged"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # seven years, one solid mark each, the last in the accent
        mg=[dict(kind="tally", top=830, left=62, bars=7, barW=94, gap=30, height=380,
                 step=0.07, at=W["years"])],
    ),
    # 11 — just over three thousand cars a year. One car, a vast empty lot.
    dict(
        file="s11-lot", n=11, frames=124,
        still="14-lot.png", seed=59, focus="50% 58%", zoom0=1.05,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="pull", by=0.09),
               dict(t=0, dur="full", move="truckR", by=16)],
        kick=None, kick_at=None,
        big=[("3,000", ""), ("CARS A YEAR", "red")], b1_at=W["y3000"], b2_at=W["cars"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        roll=dict(dur=0.60, seed=211),
        # dust standing in the light over the empty lot: the only company the car has
        fx=[dict(kind="motes", n=90, drift=26, seed=11, at=22.520)],
    ),
    # 12 — and Cadillac killed it. The badge macro, a shake on the word.
    dict(
        file="s12-killed", n=12, frames=103,
        still="11-badge.png", seed=61, focus="50% 54%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True, scrim_gain=1.06,
        shots=[dict(t=0, dur="full", move="push", by=0.10)],
        extra_shakes=[dict(at=0.885, power=0.35, decay=0.20)],
        kick=None, kick_at=None,
        big=[("CADILLAC", ""), ("KILLED IT", "red")], b1_at=W["cadillac_2"], b2_at=W["killed"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        # the badge catches the light on the word, with the shake already under it
        fx=[dict(kind="sweep", at=W["killed"], dur=0.80, gain=0.90, bandW=440)],
    ),
    # 13 — the year the engine it deserved finally arrived. The bay, craning down into it.
    dict(
        file="s13-engine", n=13, frames=137,
        still="04-engine.png", seed=67, focus="50% 50%", zoom0=1.08,
        scrim="bottom", blur_in=True, blur_out=True, scrim_gain=1.06,
        shots=[dict(t=0, dur="full", move="craneDown", by=20),
               dict(t=0, dur="full", move="push", by=0.08)],
        kick="1993 · NORTHSTAR V8 · 295 HP", kick_at=W["the_6"],
        big=[("THE ENGINE", ""), ("IT DESERVED", "red")], b1_at=W["engine"], b2_at=W["deserved"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        fx=[dict(kind="sweep", at=W["engine"], dur=1.00, gain=0.95, bandW=480)],
    ),
    # 14 — the closing card: the whole run, in one number, over the car at dusk.
    dict(
        file="s14-close", n=14, frames=148,
        still="12-close.png", seed=71, focus="52% 56%", zoom0=1.06,
        scrim="bottom", blur_in=True, blur_out=False,
        shots=[dict(t=0, dur="full", move="pull", by=0.06),
               dict(t=0, dur="full", move="truckL", by=16)],
        extra_shakes=[dict(at=0.07, power=0.25, decay=0.22)],
        kick="1987–1993", kick_at=28.660,
        big=[("21,430", ""), ("IN SEVEN YEARS", "small")], b1_at=28.720, b2_at=29.050,
        b2_size="small",
        rule=28.720, lab=None, lab_at=None, foot=None, foot_at=None,
        # the last number counts up over the car at dusk while the engine answers underneath
        roll=dict(dur=0.62, seed=214),
        fx=[dict(kind="sweep", at=28.600, dur=1.60, gain=0.85, bandW=520)],
    ),
]

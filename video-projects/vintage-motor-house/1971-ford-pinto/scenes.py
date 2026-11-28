#!/usr/bin/env python3
"""Ford Would Not Call the Pinto Defective — data only.

`tools/scene_builder.py` writes the compositions from this file; `insets.py` then adds the three
motion graphics that a photograph cannot say: the thumbnail card on scene 0, the 1,500,000
counter on scene 6 and the three counts on scene 8.

Measured, not guessed. The take is `audio/paragraph/line-01-v120.wav` after `voice_trim.py`:
24.173 s, 59 words, last word ends 24.950 s of film when the voice is placed at `LEAD`. `W` is
that transcript shifted by `LEAD`, because the picture clock starts where the film does. At
0.80 speed the read is 2.46 words/s — inside the page's 2.0–3.0 band, and the rate the page's own
films sit at (2.44, 2.12); at 1.2 the same paragraph runs 3.48 and `tools/score.py` refuses it.

Thirteen scenes over 27.900 s = 1674 frames at 60 fps. Scene 0 is the thumbnail: one second of
the hero plate carrying the headline and the tally, so the film opens on the frame a stranger
sees in the feed. The other twelve average 2.24 s, and every cut lands in a measured pause
45–70 ms before the word that starts its beat, never on a round number:

    scene  start   frames  film s   before the word      pause it lands in
    00     0.000     60    1.000    —                    the engine start, no voice
    01     1.000    117    2.950    "behind"     3.010   2.890–3.010 (60 ms early)
    02     2.950     90    4.450    "Rear-ended," 4.510   4.290–4.510 (60 ms early)
    03     4.450    145    6.867    "and"        6.940   6.720–6.940 (73 ms early)
    04     6.867    176    9.800    "Ford"       9.870   9.740–9.870 (70 ms early)
    05     9.800    157   12.417    "Ford"      12.480   11.970–12.480 (63 ms early)
    06    12.417    174   15.317    "still"     15.365   15.282–15.365 (48 ms early)
    07    15.317    135   17.567    "So"        17.630   17.230–17.630 (63 ms early)
    08    17.567     95   19.150    "Ford"      19.210   19.080–19.210 (60 ms early)
    09    19.150    123   21.200    "a"         21.270   21.050–21.270 (70 ms early)
    10    21.200    152   23.733    "the"       23.800   23.580–23.800 (67 ms early)
    11    23.733    106   25.500    — the last word ("it.") ends 24.950, the verdict holds 1.55 s
    12    25.500    144   27.900    — the closing card holds 2.40 s while the engine answers

Eleven plates carry the twelve shots: the hero is the thumbnail and the closing card, and the
rear quarter that opens the story comes back for the verdict. Every still is on screen for
1.58–2.93 s, inside the page's 3.25 s ceiling.
"""
FILM = "Ford Would Not Call the Pinto Defective"
COMPOSITION_ID = "1971-ford-pinto-reel"
FPS = 60
LEAD = 1.00
PAD = 0.00

# transcript time + LEAD; repeats carry their ordinal so a card can name one of them
W = {
    "the": 1.000, "pintos": 1.239, "gas": 1.911, "tank": 2.195, "sat": 2.594, "behind": 3.010,
    "the_2": 3.390, "rear": 3.581, "bumper": 3.858, "rearended": 4.510, "the_3": 5.500,
    "tank_2": 5.732, "split": 6.015, "open": 6.385, "and": 6.940, "in": 7.126, "may": 7.331,
    "y1978": 7.517, "the_4": 8.780, "government": 8.967, "told": 9.367, "ford": 9.870,
    "the_5": 10.239, "fuel": 10.440, "system": 10.832, "was": 11.433, "defective": 11.860,
    "ford_2": 12.480, "recalled": 12.746, "one": 13.380, "and_2": 13.619, "a": 13.895,
    "half": 13.932, "million": 14.281, "cars": 14.795, "and_3": 15.200, "still": 15.365,
    "denied": 15.714, "it": 16.137, "was_2": 16.265, "a_2": 16.486, "defect": 16.550,
    "so": 17.630, "indiana": 17.828, "charged": 18.443, "ford_3": 19.210, "with": 19.483,
    "reckless": 19.756, "homicide": 20.311, "a_3": 21.270, "first": 21.470, "for": 21.793,
    "an": 21.984, "american": 22.124, "corporation": 22.638, "the_6": 23.800, "jury": 23.950,
    "cleared": 24.192, "it_2": 24.625,
}

SCENES = [
    # 00 — the thumbnail. The chosen plate, the headline and the tally, all drawn at frame 0 by
    #      `insets.py`, so the first frame of the film is the picture the page posts.
    dict(
        file="s00-thumb", n=0, frames=60,
        still="11-hero-dusk.png", seed=3, focus="50% 46%", zoom0=1.04,
        scrim="bottom", blur_in=False, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 01 — the tank sat behind the rear bumper. Low behind the car, the tail fills the frame.
    dict(
        file="s01-behind", n=1, frames=117,
        still="01-rear-quarter.png", seed=11, focus="52% 58%", zoom0=1.08,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0, dur="full", move="truckR", by=22)],
        kick="1971 · FORD PINTO", kick_at=W["the"],
        big=[("GAS TANK", ""), ("SAT HERE", "red")], b1_at=W["gas"], b2_at=W["sat"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 02 — behind the rear bumper. Bumper macro, a slow truck off the panel.
    dict(
        file="s02-bumper", n=2, frames=90,
        still="02-rear-bumper.png", seed=17, focus="50% 54%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.12),
               dict(t=0, dur="full", move="truckL", by=18)],
        kick=None, kick_at=None,
        big=[("BEHIND", ""), ("THE BUMPER", "red")], b1_at=W["behind"], b2_at=W["rear"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 03 — rear-ended, it split open. Hard crane up off the impact, one shake on the hit.
    dict(
        file="s03-split", n=3, frames=145,
        still="03-rear-close.png", seed=23, focus="50% 56%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.13),
               dict(t=0.25, dur="rest", move="craneUp", by=20)],
        extra_shakes=[dict(at=4.55, power=0.35, decay=0.20)],
        kick="REAR IMPACT", kick_at=W["rearended"],
        big=[("IT SPLIT", ""), ("OPEN", "red")], b1_at=W["split"], b2_at=W["open"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 04 — 8 May 1978: the federal finding. Side profile, long truck across the car.
    dict(
        file="s04-told", n=4, frames=176,
        still="04-side-profile.png", seed=31, focus="50% 52%", zoom0=1.06,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckR", by=40),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick="8 MAY 1978", kick_at=W["may"], kick_red=True,
        big=[("THE FEDS", ""), ("TOLD FORD", "red")], b1_at=W["government"], b2_at=W["told"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 05 — the fuel system was defective. Under the back of the car, crane down into it.
    dict(
        file="s05-defective", n=5, frames=157,
        still="05-behind-axle.png", seed=37, focus="50% 56%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.11),
               dict(t=0.20, dur="rest", move="craneDown", by=22)],
        kick=None, kick_at=None,
        big=[("SYSTEM", ""), ("DEFECTIVE", "red")], b1_at=W["fuel"], b2_at=W["defective"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 06 — Ford recalled one and a half million cars. The first chart: a counter over a tally.
    dict(
        file="s06-recalled", n=6, frames=174,
        still="06-wheel-macro.png", seed=43, focus="56% 54%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="orbitR", by=26),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick="9 JUNE 1978", kick_at=W["ford_2"],
        big=[("FORD", ""), ("RECALLED", "red")], b1_at=W["recalled"], b2_at=W["one"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 07 — and still denied it was a defect. Front quarter, truck off the badge.
    dict(
        file="s07-denied", n=7, frames=135,
        still="10-front-quarter.png", seed=53, focus="52% 54%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckL", by=30),
               dict(t=0, dur="full", move="push", by=0.08)],
        kick=None, kick_at=None,
        big=[("STILL", ""), ("DENIED", "red")], b1_at=W["still"], b2_at=W["denied"],
        rule=None, lab=None, lab_at=None,
        foot="FORD SAID NO DEFECT EXISTED", foot_at=17.25,
    ),
    # 08 — Indiana charged Ford. The second chart: the state's three counts, on the night.
    dict(
        file="s08-charged", n=8, frames=95,
        still="08-rear-night.png", seed=61, focus="50% 54%", zoom0=1.07,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.13),
               dict(t=0, dur="full", move="truckR", by=18)],
        kick=None, kick_at=None,
        big=[("THE STATE", ""), ("CHARGED", "red")], b1_at=W["indiana"], b2_at=W["charged"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 09 — with reckless homicide. Grille macro, the charge printed on the car.
    dict(
        file="s09-homicide", n=9, frames=123,
        still="07-grille-macro.png", seed=67, focus="50% 52%", zoom0=1.09,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.12),
               dict(t=0, dur="full", move="truckR", by=16)],
        kick=None, kick_at=None,
        big=[("RECKLESS", ""), ("HOMICIDE", "red")], b1_at=W["reckless"], b2_at=W["homicide"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 10 — a first for an American corporation. Straight on, crane up and hold.
    dict(
        file="s10-first", n=10, frames=152,
        still="09-front-static.png", seed=71, focus="50% 48%", zoom0=1.08,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0.20, dur="rest", move="craneUp", by=18)],
        kick=None, kick_at=None,
        big=[("A FIRST", ""), ("FOR A CORPORATION", "small")], b1_at=W["a_3"],
        b2_at=W["an"], b2_size="small",
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 11 — the jury cleared it. The tail again, where the story started, and the verdict on it.
    dict(
        file="s11-cleared", n=11, frames=106,
        still="01-rear-quarter.png", seed=79, focus="50% 56%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="pull", by=0.09),
               dict(t=0, dur="full", move="truckL", by=12)],
        kick="13 MARCH 1980", kick_at=W["the_6"],
        big=[("THE JURY", ""), ("CLEARED IT", "red")], b1_at=W["jury"], b2_at=W["cleared"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 12 — the closing card. The hero plate and the words the thumbnail carries, held while the
    #      engine answers: a recall Ford called voluntary, on a car it would not call defective.
    dict(
        file="s12-verdict", n=12, frames=144,
        still="11-hero-dusk.png", seed=83, focus="50% 46%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=False,
        shots=[dict(t=0, dur="full", move="pull", by=0.06)],
        extra_shakes=[dict(at=25.52, power=0.40, decay=0.22)],
        kick="FORD CALLED IT", kick_at=25.550,
        big=[("VOLUNTARY", ""), ("NOT DEFECTIVE", "mid")], b1_at=25.700, b2_at=25.980,
        b2_size="mid",
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
]

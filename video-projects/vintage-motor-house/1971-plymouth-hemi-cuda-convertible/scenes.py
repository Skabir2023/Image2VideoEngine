#!/usr/bin/env python3
"""The Most Expensive Plymouth Muscle Car Ever Built — data only.

`tools/scene_builder.py` writes the compositions from this file; the card on scene 0 is drawn by
`tools/thumb_card.py` from `qa/thumb.json`, and the two numbers that have to move are `count`
graphics from `assets/mg.js`, declared in the scene dicts below.

Measured, not guessed. The take is `audio/paragraph/line-01-v120.wav`: 29.402 s, 74 words, the last
word ("million.") ending at 28.890 s of film once the voice sits at `LEAD`. `W` is that transcript
shifted by `LEAD`, because the picture clock starts where the film does. At 1.05 speed the read is
2.52 words/s — inside the page's 2.0–3.0 band, and the rate the page's own films sit at.

Sixteen scenes over 32.200 s = 1932 frames at 60 fps — inside the 30–35 s the build was asked for.
Scene 0 is the thumbnail: one second of the hero plate carrying the headline, so the film opens on
the frame a stranger sees in the feed. The other fifteen average 2.08 s, and every cut lands in a
measured pause 60–70 ms before the word that starts its beat, never on a round number:

    scene  start   frames  film s   before the word        pause it lands in
    00     0.000     60    1.000    —                      the card, then the voice
    01     1.000    136    3.267    "In"        3.340      3.240–3.340 (73 ms early)
    02     3.267    180    3.000    —                      the drop-top card, run its length
    02b    6.267     69    1.150    —                      the same side, punched in, no type
    03     7.417    180    3.000    "426"       7.490      7.130–7.490 (73 ms early)
    04    10.417    172    2.867    —                      the sticker and the roll to 4,174
    04b   13.283     60    1.000    —                      the same cabin, punched in, no type
    05    14.283    163    2.717    "The"      14.350     13.280–14.350 (67 ms early)
    05b   17.000     45    0.750    —                      the same scoop, punched in, no type
    06    17.750    129    2.150    "Seven"    17.820     17.020–17.820 (70 ms early)
    07    19.900    131    2.183    "and"      19.970     19.280–19.970 (70 ms early)
    08    22.083    182    3.033    "Then"     22.150     21.400–22.150 (67 ms early)
    09    25.117    144    2.400    "In"       25.180     24.720–25.180 (63 ms early)
    10    27.517    125    2.083    "sold"     27.580     27.350–27.580 (63 ms early)
    11    29.600     60    1.000    —                      the tail panel, a beat of quiet
    12    30.600     96    1.600    —                      the closing card, the thumbnail's claim again

Twelve plates carry the sixteen shots. The hero is the card and the closing card; the three shots
marked "b" are the same still reframed — a hard punch-in with no type — because the three spoken
spans they sit inside run 3.5–4.2 s and no still may outlive 3.25 s. No plate is re-shot for them:
the picture already exists, the framing is what changes.
"""
FILM = "The Most Expensive Plymouth Muscle Car Ever Built"
COMPOSITION_ID = "1971-plymouth-hemi-cuda-convertible-reel"
FPS = 60
LEAD = 1.00
PAD = 0.00

# transcript time + LEAD; repeats carry their ordinal so a beat can name one of them
W = {
    "plymouth": 1.050, "built": 1.610, "eleven": 1.980, "these": 2.590,
    "in": 3.340, "y1971": 3.420, "you": 4.690, "could": 4.890, "order": 5.510, "a": 5.560,
    "cuda": 5.620, "convertible": 5.880, "with": 6.740, "the": 7.130, "h426": 7.490,
    "hemi": 8.910, "roof": 9.070, "down": 9.550,
    "the_2": 10.490, "sticker": 10.910, "was": 11.670, "price": 12.090,
    "the_3": 14.350, "hemi_2": 14.730, "alone": 15.110, "added": 15.690, "option": 16.570,
    "seven": 17.820, "were": 18.150, "sold": 18.500, "new": 18.850, "in_2": 19.110,
    "america": 19.280,
    "and": 19.970, "three": 20.170, "got": 20.650, "the_4": 20.830, "four": 21.080,
    "speed": 21.400,
    "then": 22.150, "plymouth_2": 22.330, "killed": 22.830, "the_5": 23.140, "hemi_3": 23.310,
    "instead": 23.550, "of": 24.030, "detuning": 24.370, "it": 24.720,
    "in_3": 25.180, "y2014": 25.260, "one": 26.560, "of_2": 26.780, "the_6": 26.850,
    "eleven_2": 27.350, "sold_2": 27.580, "for": 27.900, "m3_5": 28.130, "million": 28.890,
}

SCENES = [
    # 00 — the thumbnail. The scored plate, the headline and the tally, written at frame 0 by
    #      `tools/thumb_card.py`; nothing in this dict draws it.
    dict(
        file="s00-thumb", n=0, frames=60,
        still="00-hero.png", seed=3, focus="50% 46%", zoom0=1.04,
        scrim="bottom", blur_in=False, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 01 — eleven of them. Three-quarter rear, the stripe and the tail in the low light.
    dict(
        file="s01-eleven", n=1, frames=136,
        still="01-rear-quarter.png", seed=11, focus="52% 58%", zoom0=1.08,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0, dur="full", move="truckR", by=22)],
        kick="1971 &middot; PLYMOUTH 'CUDA", kick_at=W["plymouth"],
        big=[("PLYMOUTH", ""), ("ELEVEN", "red")], b1_at=W["plymouth"], b2_at=W["eleven"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 02 — what you could order. Dead-side profile, long truck across the body.
    dict(
        file="s02-order", n=2, frames=180,
        still="02-side.png", seed=17, focus="50% 52%", zoom0=1.06,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckR", by=40),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick="1971 MODEL YEAR", kick_at=W["y1971"],
        big=[("THE DROP-TOP", ""), ("'CUDA", "red")], b1_at=W["cuda"], b2_at=W["convertible"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 02b — the same side, punched in, no type: a breath of picture before the next card.
    dict(
        file="s02b-punch", n=3, frames=69,
        still="02-side.png", seed=18, focus="54% 44%", zoom0=1.32,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 03 — the engine. Down into the bay, the scoop and the twin carbs filling the frame.
    dict(
        file="s03-hemi", n=4, frames=180,
        still="03-engine.png", seed=23, focus="50% 54%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.12),
               dict(t=0.25, dur="rest", move="craneUp", by=18)],
        kick="426 HEMI", kick_at=W["h426"],
        big=[("ROOF", ""), ("DOWN", "red")], b1_at=W["roof"], b2_at=W["down"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 04 — the sticker. Inside the car, the count rolls to the 1971 price.
    dict(
        file="s04-sticker", n=5, frames=172,
        still="04-interior.png", seed=31, focus="52% 52%", zoom0=1.07,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckL", by=30),
               dict(t=0, dur="full", move="push", by=0.07)],
        kick="THE STICKER", kick_at=W["sticker"],
        big=None, b1_at=None, b2_at=None, b2_size=None,
        mg=[dict(kind="count", top=1080, left=64, at=W["price"], dur=1.10, to=4174,
                 round=1, kicker="PRICE AS DELIVERED, 1971", note="IN 1971 DOLLARS")],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 04b — the same cabin, punched in on the dash, no type: the roll has landed, the eye moves.
    dict(
        file="s04b-punch", n=6, frames=60,
        still="04-interior.png", seed=32, focus="54% 44%", zoom0=1.34,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 05 — the option. The Shaker scoop macro, the engine's own price on it.
    dict(
        file="s05-option", n=7, frames=163,
        still="05-shaker.png", seed=37, focus="50% 50%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0, dur="full", move="truckR", by=16)],
        kick=None, kick_at=None,
        big=[("THE HEMI ALONE", ""), ("ADDED $883", "red")],
        b1_at=W["hemi_2"], b2_at=W["option"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 05b — the scoop again, tighter, no type: $883 sits on the lip and the eye stays there.
    dict(
        file="s05b-punch", n=8, frames=45,
        still="05-shaker.png", seed=38, focus="52% 44%", zoom0=1.36,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.04)],
        kick=None, kick_at=None,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 06 — seven of them. The tail at dusk, the count printed over the lights.
    dict(
        file="s06-seven", n=9, frames=129,
        still="06-rear-night.png", seed=43, focus="50% 56%", zoom0=1.09,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.11),
               dict(t=0, dur="full", move="orbitR", by=18)],
        kick="SOLD NEW IN AMERICA", kick_at=W["seven"],
        big=[("SEVEN", ""), ("OF THE ELEVEN", "red")], b1_at=W["seven"], b2_at=W["america"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 07 — three four-speeds. Wheel macro, one crane down onto the trim ring.
    dict(
        file="s07-four", n=10, frames=131,
        still="07-wheel.png", seed=53, focus="56% 54%", zoom0=1.12,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.14),
               dict(t=0.20, dur="rest", move="craneDown", by=16)],
        kick=None, kick_at=None,
        big=[("THREE", ""), ("FOUR-SPEEDS", "red")], b1_at=W["three"], b2_at=W["four"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 08 — Plymouth killed it rather than slow it down. Grille macro, the claim on the face.
    dict(
        file="s08-killed", n=11, frames=182,
        still="08-grille.png", seed=61, focus="50% 52%", zoom0=1.09,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckR", by=26),
               dict(t=0, dur="full", move="push", by=0.08)],
        kick="LAST YEAR FOR THE HEMI", kick_at=W["killed"],
        big=[("KILLED", ""), ("NOT DETUNED", "red")], b1_at=W["killed"], b2_at=W["detuning"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 09 — 2014. Straight on and symmetrical, the year as the kicker.
    dict(
        file="s09-2014", n=12, frames=144,
        still="09-front.png", seed=67, focus="50% 48%", zoom0=1.08,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0.20, dur="rest", move="craneUp", by=18)],
        kick="2014", kick_at=W["y2014"],
        big=[("ONE OF", ""), ("THE ELEVEN", "red")], b1_at=W["one"], b2_at=W["eleven_2"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 10 — the money. The car on the road, the number rolling and landing on "million".
    dict(
        file="s10-money", n=13, frames=125,
        still="10-road.png", seed=71, focus="50% 52%", zoom0=1.06,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="pull", by=0.07),
               dict(t=0, dur="full", move="truckL", by=14)],
        kick="SOLD FOR", kick_at=W["sold_2"],
        big=None, b1_at=None, b2_at=None, b2_size=None,
        mg=[dict(kind="count", top=1040, left=64, at=W["m3_5"], dur=0.76, to=3500000,
                 round=1000, bars=7, kicker="MECUM &middot; SEATTLE &middot; 14 JUNE 2014",
                 note="NUMBERS-MATCHING FOUR-SPEED")],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 11 — the tail panel, alone with the claim for a second of quiet.
    dict(
        file="s11-claim", n=14, frames=60,
        still="11-badge.png", seed=79, focus="50% 54%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=False,
        shots=[dict(t=0, dur="full", move="push", by=0.09)],
        kick="THE MOST EXPENSIVE PLYMOUTH EVER SOLD", kick_at=29.700,
        big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
    ),
    # 12 — the closing card: the thumbnail's own claim, held while the engine answers, so the loop
    #      back to the feed lands on the same words the card promised.
    dict(
        file="s12-close", n=15, frames=96,
        still="00-hero.png", seed=83, focus="50% 46%", zoom0=1.10,
        scrim="bottom", blur_in=True, blur_out=False,
        shots=[dict(t=0, dur="full", move="pull", by=0.06)],
        kick="1971 PLYMOUTH HEMI 'CUDA", kick_at=30.750,
        big=[("THEY KILLED", ""), ("THE HEMI", "red")], b1_at=30.750, b2_at=31.050,
        rule=None, lab=None, lab_at=None,
        foot="ONE OF THE ELEVEN SOLD FOR $3,500,000", foot_at=31.250,
    ),
]

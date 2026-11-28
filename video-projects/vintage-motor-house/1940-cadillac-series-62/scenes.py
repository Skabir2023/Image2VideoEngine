#!/usr/bin/env python3
"""The Car That Defined American Luxury — 1940 Cadillac Series 62. Data only; scene_builder writes compositions."""
FILM = "The Car That Defined American Luxury"
COMPOSITION_ID = "1940-cadillac-series-62-reel"
FPS = 60
LEAD = 1.00
PAD = 0.00

# Absolute word starts = transcript start + LEAD. Measured from audio/paragraph/transcript.json.
W = {
    "cadillac": 1.000, "built": 1.599, "the": 1.851, "car": 2.067, "that": 2.282,
    "defined": 2.570, "american": 2.941, "luxury": 3.463, "in": 3.850, "1940": 3.985,
    "the_2": 5.030, "series": 5.178, "62": 5.632, "was": 6.086, "the_3": 6.322,
    "first": 6.539, "cadillac_2": 6.914, "with": 7.516, "the_4": 7.812, "new": 8.098,
    "fastback": 8.276, "body": 8.920, "and": 9.220, "a": 9.474, "346": 9.751,
    "v8": 10.628, "under": 10.939, "the_6": 11.516, "hood": 11.990,
    "it": 12.721, "became": 12.758, "cadillacs": 13.198, "bestseller": 13.657,
    "that_2": 14.219, "very": 14.444, "first_2": 14.706, "year": 15.170,
    "the_7": 15.504, "shape": 15.576, "it_2": 15.802, "introduced": 15.850,
    "stayed": 16.440, "in_2": 16.858, "the_8": 17.023, "lineup": 17.276,
    "for": 17.783, "two": 18.037, "decades": 18.510,
    "every": 19.213, "cadillac_3": 19.371, "after": 19.740, "it_3": 19.977,
    "was_2": 20.056, "measured": 20.197, "against": 20.566, "this": 20.891, "one": 21.076,
}

# 10 scenes = 1380 frames = 23.0s. Cuts land in pauses, ~65ms before next word.
# s00 0.000-1.000 60f | s01 1.000-2.450 87f | s02 2.450-4.817 142f | s03 4.817-6.217 84f
# s04 6.217-8.700 149f | s05 8.700-11.817 187f | s06 11.817-15.050 194f | s07 15.050-18.283 194f
# s08 18.283-20.983 162f | s09 20.983-23.000 121f
SCENES = [
    dict(
        file="s00-thumb", n=0, frames=60,
        still="11-hero.png", seed=3, focus="50% 46%", zoom0=1.04,
        scrim="bottom", blur_in=False, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None, big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None, fx=None,
    ),
    dict(
        file="s01-hook", n=1, frames=87,
        still="01-front-quarter.png", seed=11, focus="50% 48%", zoom0=1.10,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.09),
               dict(t=0, dur="full", move="craneUp", by=14)],
        kick="1940 · CADILLAC", kick_at=W["cadillac"],
        big=[("BUILT THE CAR", ""), ("THAT DEFINED", "red")], b1_at=W["built"], b2_at=W["car"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None, fx=[dict(kind="sweep", at=1.15, dur=0.9, y=0.58, h=0.18)],
    ),
    dict(
        file="s02-luxury", n=2, frames=142,
        still="02-side.png", seed=17, focus="50% 52%", zoom0=1.08,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckR", by=34),
               dict(t=0, dur="full", move="push", by=0.05)],
        kick=None, kick_at=None,
        big=[("AMERICAN", ""), ("LUXURY", "red")], b1_at=W["american"], b2_at=W["luxury"],
        rule=None, lab=None, lab_at=None, foot="IN 1940", foot_at=W["1940"],
        mg=None, fx=[dict(kind="motes", at=2.6, n=18)],
    ),
    dict(
        file="s03-series", n=3, frames=84,
        still="03-engine-bay.png", seed=23, focus="50% 54%", zoom0=1.12,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.11),
               dict(t=0, dur="full", move="orbitR", by=18)],
        kick="SERIES 62", kick_at=W["series"],
        big=[("THE FIRST", ""), ("CADILLAC", "red")], b1_at=W["the_2"], b2_at=W["series"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None, fx=[dict(kind="sweep", at=5.0, dur=0.8, y=0.62, h=0.16)],
    ),
    dict(
        file="s04-fastback", n=4, frames=149,
        still="04-interior.png", seed=29, focus="50% 50%", zoom0=1.09,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.08),
               dict(t=0, dur="full", move="craneDown", by=16)],
        kick="NEW FASTBACK BODY", kick_at=W["new"],
        big=[("FIRST", ""), ("FASTBACK", "red")], b1_at=W["first"], b2_at=W["fastback"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None, fx=[dict(kind="leak", at=6.5, dur=1.2, side="left")],
    ),
    dict(
        file="s05-v8", n=5, frames=187,
        still="05-hood.png", seed=37, focus="50% 46%", zoom0=1.07,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="push", by=0.10),
               dict(t=0.25, dur="rest", move="craneUp", by=20)],
        kick="UNDER THE HOOD", kick_at=W["under"],
        big=[("346", "red"), ("V8", "")], b1_at=W["346"], b2_at=W["v8"],
        rule=None, lab="L-HEAD POWER", lab_at=W["under"], foot=None, foot_at=None,
        mg=[dict(kind="count", top=1080, at=W["346"], to=346, from_=280, round=1,
                 bars=6, kicker="CUBIC INCHES", note="L-HEAD V8")],
        fx=[dict(kind="motes", at=9.0, n=14)],
    ),
    dict(
        file="s06-bestseller", n=6, frames=194,
        still="06-wheel.png", seed=43, focus="52% 58%", zoom0=1.13,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="orbitR", by=24),
               dict(t=0, dur="full", move="push", by=0.07)],
        kick="FIRST YEAR", kick_at=W["very"],
        big=[("BEST", ""), ("SELLER", "red")], b1_at=W["became"], b2_at=W["bestseller"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=[dict(kind="tally", top=1080, at=W["first_2"], bars=1, note="CADILLAC'S #1 THAT YEAR")],
        fx=[dict(kind="sweep", at=12.0, dur=1.0, y=0.64, h=0.14)],
    ),
    dict(
        file="s07-shape", n=7, frames=194,
        still="02-side.png", seed=53, focus="50% 52%", zoom0=1.06,
        scrim="top", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="truckL", by=38),
               dict(t=0, dur="full", move="push", by=0.06)],
        kick=None, kick_at=None,
        big=[("THE SHAPE", ""), ("STAYED", "red")], b1_at=W["shape"], b2_at=W["stayed"],
        rule=None, lab=None, lab_at=None, foot="TWO DECADES", foot_at=W["for"],
        mg=[{'kind': 'line', 'top': 900, 'at': W["stayed"], 'ticks': 20, 'from': '1940', 'to': '1960'}],
        fx=[dict(kind="motes", at=15.4, n=16)],
    ),
    dict(
        file="s08-measured", n=8, frames=162,
        still="07-rear.png", seed=59, focus="50% 50%", zoom0=1.05,
        scrim="bottom", blur_in=True, blur_out=True,
        shots=[dict(t=0, dur="full", move="pull", by=0.08),
               dict(t=0.2, dur="rest", move="craneUp", by=14)],
        kick="THE STANDARD", kick_at=W["every"],
        big=[("MEASURED", ""), ("AGAINST IT", "red")], b1_at=W["measured"], b2_at=W["against"],
        rule=None, lab=None, lab_at=None, foot=None, foot_at=None,
        mg=None, fx=[dict(kind="leak", at=18.6, dur=1.0, side="right")],
    ),
    dict(
        file="s09-hero", n=9, frames=121,
        still="11-hero.png", seed=67, focus="50% 48%", zoom0=1.06,
        scrim="bottom", blur_in=True, blur_out=False,
        shots=[dict(t=0, dur="full", move="push", by=0.07)],
        kick=None, kick_at=None, big=None, b1_at=None, b2_at=None, b2_size=None,
        rule=None, lab=None, lab_at=None,
        foot="THE CAR THAT DEFINED AMERICAN LUXURY", foot_at=21.20,
        mg=None, fx=[dict(kind="sweep", at=21.1, dur=1.2, y=0.55, h=0.20)],
    ),
]

# SCRIPT — 1971 Ford Pinto · *Ford Would Not Call the Pinto Defective*

## BRIEF

- **HEARD** — "an unavoidable ugly truth story about a car brand".
- **CAR** — 1971 Ford Pinto (1971–76 build, the years the recall covers).
- **ANGLE** — Why It Failed / Secret Story: not "the Pinto was a bad car" (contested) but what
  Ford and then a state actually did, which is on the record.
- **FACT** — NHTSA told Ford its fuel system was defective on 8 May 1978; Ford recalled 1.5
  million cars on 9 June 1978 while denying a defect; Indiana then charged Ford with reckless
  homicide and a jury acquitted in March 1980.
- **FEELING** — cold, procedural, the anger of a document rather than of a voice.

## The read

The Pinto's gas tank sat behind the rear bumper; rear-ended, the tank split open, and in May 1978 the government told Ford the fuel system was defective; Ford recalled one and a half million cars and still denied it was a defect. So Indiana charged Ford with reckless homicide, a first for an American corporation; the jury cleared it.

- **Words** — 59. At the page's 2.0–3.0 words/s band that is a 20–29 s read; the take measures
  24.173 s of speech, 2.46 words/s, and the film runs 27.900 s with the thumbnail second and the
  closing hold.
- **Voice** — `am_adam`, speed `0.80`. The page gives Adam the failure, secret and rule-breaker
  films; this is a court record, so it is read low and flat, not warm. Speed 1.20 put the same
  paragraph at 3.48 words/s, which `tools/score.py` refuses as rushed — the pace is a legal
  measure here, not a shout.
- **Punctuation** — two full stops. Everything else is a comma, semicolon or dash, because Kokoro's
  performance is punctuation alone; one paragraph, one thought.
- **Numbers spelled** — "May 1978", "one and a half million" are written as they are said.

## Why these facts and not the famous ones

The famous version — *Ford priced a burned body at $200,000 and refused an $11 fix* — does not
survive the check. The 1973 memo compared the cost of a proposed **rollover** standard, the
$200,000 was **NHTSA's** own valuation of a statistical life, and the memo was written three years
after the Pinto went on sale. It is a real document, repeated as something it is not (see
`FACTCHECK.md`). So the film tells the part that is not in dispute: the defect finding, the recall
Ford called voluntary, and the homicide trial.

## The five beats

| Beat | Line | Where |
| --- | --- | --- |
| HOOK | *The Pinto's gas tank sat behind the rear bumper* | 0.000–4.450 s (thumbnail + the rear, cut before "Rear-ended") |
| SETUP | *rear-ended, the tank split open, and in May 1978 the government told Ford the fuel system was defective* | 4.450–12.417 s (five plates, cut before "Ford recalled") |
| TURN | *Ford recalled one and a half million cars and still denied it was a defect* | 12.417–17.567 s (counter + the denial, cut before "So") |
| REVELATION | *So Indiana charged Ford with reckless homicide, a first for an American corporation* | 17.567–23.733 s (three counts, cut before "the jury") |
| ENDING | *the jury cleared it* | 23.733–27.900 s (the verdict, then the closing card on the hero plate) |

**Revelation test.** Delete the indictment and the film is a recall notice. The turn ("denied it
was a defect") is what makes the indictment the payoff: the state answered the denial. Kept.

## Caption (three parts, no labels)

**Title** — Ford Would Not Call the Pinto Defective

**Description** — Ford put the Pinto's fuel tank between the rear axle and the bumper, where a rear
impact could rupture it. After a federal investigation, Ford recalled 1.5 million of them in June
1978, and still refused to call it a defect. Indiana answered with three counts of reckless
homicide, a first for an American corporation. Ford was acquitted, and the civil case paid the
burned passenger less than the jury awarded. Would you have bought one?

- **Words** — 76, inside the 45–80 band. The first draft ran to 101 and `tools/caption.py check`
  refused it; this is the same argument with the second clause of each sentence cut.
- **Adds, does not repeat** — the film never says "voluntary", never mentions the civil award, and
  never names the June date. Those are the description's own work.
- **Score** — 81 (hook 22, relatability 20, curiosity 16, share 13, visual 10).

 #FordPinto #ClassicCars #Ford #Recalls

## Notes for the caption gate

`tools/caption.py` is the final judge and it has been run on the text above, not eyeballed:

```
ok    title        7 words
title tease shape: Pinto
ok    description  5 sentences
ok    description  76 words — inside 45–80
ok    description  speaks to "you"
ok    description  ends on a question
ok    hashtags     4 tags
ok    score        81/100 (gate 80)
```

## Caption score

81/100 — hook shock 22/25, relatability 20/20, curiosity gap 16/20, shareability 13/15, visual wow 10/20.
Adds Grimshaw v. Ford (FACTCHECK row 9), which the film never speaks.
`tools/caption.py check` passes on the text in this file: 7-word title, 5 sentences, 76 words, ends
on a question, 4 tags.

The hashtag line above starts in column 0 with a leading space so it reads as a tag line and not
as a document heading; `tools/score.py` reads it from the caption block.

VERDICT: FAIL
CONTENT-HASH: 0d0b2a423a66276c

## Blocking
- solutions.md:99 (fy1-5-L3-01, Vastaus) — A: the line reads "$7{,}9\,\text{a}$ … kolme merkitsevää numeroa", but 7,9 has two significant figures. The data (40,0 AU, 60,0 AU, 12,0 km/s) supports three. — Write $7{,}90\,\text{a}$ in Vastaus and Järkevyys and set `answer` 7.90, or justify two figures. (Same fix as fi and en.)
- exercises.json:282 and solutions.md:181 (fy1-5-L3-04) — A (definitions): the diff changed "keskinopeus" to "keskivauhti" in the question and Kysytty, but the sentence that defines the quantity still reads "Keskinopeus on paikan muutos jaettuna aikavälin pituudella". Periaate and Järkevyys also say keskinopeus. The task now asks for keskivauhti and defines keskinopeus as if they were one quantity; keskivauhti is path length over time. The values agree here only because the motion is in one direction. The Finnish set uses keskinopeus throughout. — Revert to "keskinopeus" in all three places, as in fi.

## Polish
- solutions.md (fy1-5-L3-01, Periaate) — "hidastaa sitä hieman": at 40–60 AU the slowdown is about 5 % over 7,9 a. This is fair because the task states the constant-speed assumption.

## Checked
- One script recomputed L3-01: 2,9920·10⁹ km ÷ 12,0 km/s = 2,4933·10⁸ s = 7,9008 a. answers.py gives 7.900784, the same. Unit "a" and tolerance 0.02 match fi.
- The Kaava step solves symbolically to t = (s − s0)/v first. The Järkevyys step (about 2,5 AU per year, so about 8 a) is a real check.
- L2-07: the added gloss "epävarmuuden osuus mitatusta ajasta" correctly defines suhteellinen epävarmuus. The answer and data are unchanged.
- L3-04: "videoanalyysi eli videokuvasta kuva kuvalta mittaamalla" is correct. The numbers are unchanged.
- L3-05: "kuvausväli eli kahden kuvan välinen aika" is correct and matches 0,010 s. The numbers are unchanged.
- The hash was the same at the start and at the end.

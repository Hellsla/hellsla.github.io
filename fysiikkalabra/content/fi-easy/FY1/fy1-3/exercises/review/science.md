VERDICT: FAIL
CONTENT-HASH: 5b7ee3b60cbafcf2

## Blocking
- exercises.json:313 and solutions.md:224 (fy1-3-L2-08) — A: "yli viisinkertainen" is wrong for the heavy ball. Its range is 14,5 − 14,2 = 0,3 s, and 0,3 s / 0,06 s = 5,0, which is exactly five, not more. The light ball gives 0,4/0,06 ≈ 6,7. — Write "vähintään viisinkertainen", or "noin 5–7-kertainen", in both places.
- solutions.md:105 and exercises.json:331 (fy1-3-L3-01) — A: the rounding is justified by the wrong datum. The error −0,06 s is a difference that is known to hundredths, so it has one significant figure, not two "kuten viiveissä". A student who rounds by that figure gets −2 %, which is 17 % from −1,714, so tolerance 0,03 rejects it. — Choose one fix. Either justify −1,7 % by treating the delays as exact ("viiveet ovat joka kerralla täsmälleen samat", so 3,44 s limits the answer) and say so in the task, or accept −2 % by widening the tolerance and changing the Vastaus line to match.

## Polish

## Checked
- One script recomputed the changed answers with my own formulas and compared them with answers.py and the json. They agree:
  - L3-01: reading = true − τ₁ + τ₂, so the error is −0,06 s, the true time is 3,50 s and the relative error is −1,714 %.
  - L3-03: 80,5 mm = 8,05 cm and 0,0809 m = 8,09 cm; the mean is 8,06 cm, the systematic error 0,06 cm, the half range 0,025 cm, and the ratio 2,4 ("noin kaksi kertaa").
  - L3-06: t = s/c = 2,435 ms; 60 ns / t = 0,00246 %; c·Δt ≈ 18 m.
- L3-01 sign and mechanism: starting late shortens the reading and stopping late lengthens it; the check 3,50 s → 3,44 s is right.
- L3-03 b): "systemaattinen virhe selvästi hajontaa suurempi" is right; the corrected readings 7,98–8,03 cm are right; the unit conversions match the lesson's "Yleinen virhekäsitys" (convert units before averaging).
- L2-08: the full ranges (0,4 s and 0,3 s) and the sums 71,5 s and 71,8 s match the data table. The conclusion "ei osoita, ei todista samuutta" follows the guardrails, and exactly one option is correct.
- OPERA task moved from L2-09 to L3-06: the text, the answer (0.002464 %) and the solution are unchanged. Level counts are 9/8/6 (23 in all), above the minimums.
- Hash 5b7ee3b60cbafcf2 was the same at the start and at the end.

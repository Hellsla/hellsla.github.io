VERDICT: PASS
CONTENT-HASH: 578c62819bbca104
SCOPE: delta added-exercise from c072a330d11f9aa6 base 16be6589b711

## Blocking

## Polish
- solutions.md fy2-5-L1-10 — no **Järkevyys** step. The extremes in Tarkempi lasku test robustness, not reasonableness. Add one line, e.g. 1,6 GJ agrees with the lesson's "bensiinitankki noin 1,6 GJ" (luku *Energian muuntuminen ja yksikkö joule*), or 1600 MJ ≈ 440 kWh.
- exercises.json fy2-5-L1-10 correct-option feedback — "megajoulejaa" is a typo (megajouleja); language only.
- The lesson's rounded table uses 43 MJ/kg for petrol, while this task uses MAFY's 43,4. This is a small difference (P9) and stays.

## Checked
- Hash 578c62819bbca104 at the start and at the end.
- Delta only: fy2-5-L1-10 added.
- The model is the lesson's E = Hm with m = ρV (FY1 prerequisite). The density 0,75 kg/l and the 50 l tank are realistic.
- One script: 0,75 · 50 = 37,5 kg; E = 1627,5 MJ → 10^3 MJ. The extremes 40 l/0,72 and 60 l/0,78 give 1250 and 2031 MJ, the same decade.
- Distractors: 5 l → 163 MJ → 10^2; 500 l → 1,6·10^4 → 10^4; mass in grams → 1,6·10^6 → 10^6. Exactly one option is correct, and each feedback is right.
- answers.py block matches (reference 1627,5 MJ, decade 3).

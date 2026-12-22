VERDICT: FAIL
CONTENT-HASH: 661caf39235e5885

## Blocking

1. **A. fi-easy defines uncertainty as error.** se-pros (both contexts) and the se-abs question gloss "absoluuttinen epävarmuus (virheen suuruus)". The solutions repeat it: "kuinka suuri virhe on verrattuna mitattuun pituuteen" (se-pros), "Virhe on pieni" (se-abs), "virheen osuus pituudesta" (se-x). The guardrails keep the terms apart: mittausvirhe is the unknown difference from the true value; mittausepävarmuus is an estimate of how large the error may be. Fix: e.g. "(arvio siitä, kuinka suuri virhe voi olla)", and "epävarmuus" instead of "virhe" in the solutions. fi and en are right.
2. **A. Impossible table tops in se-x** (plan part 9, science point 3). Context `poyta` gives lengths of 5.0–98 cm: 18 of 150 rows are under 20 cm, 70 under 40 cm (row 0020: 8.7 cm). Fix: add a lower limit to the answer or limit Δx and ε, or change the object.

## Polish

- se-abs `poyta` also starts at 20.0 cm (39 rows under 40 cm).
- se-abs-ei-prosentteja: the value ε·x lacks both the per cent and the cm → mm conversion. The feedback names only the per cent; following it gives the next error value (cm).
- se-x-ei-muunnosta: both conversions are missing, so "ja" / "and" fits better than "tai" / "or".
- se-x reasonableness: the back-calculation gives the stated ε only approximately, because x is rounded to two figures.

## Checked

- All 12 tests recomputed: all match. All 900 rows recomputed with Decimal, round-half-up: answers and error values match. The nearest error value is 22 % from its answer.
- Formulas, mm/cm conversions and two significant figures for ε are right.
- se-pros: ε is 0.056–2.9 %, so "a few per cent or less" holds in every row. se-abs: Δx is at most 2 % of x.
- Figure: x, the ruler and x ± Δx agree with the text and the alt text.

VERDICT: PASS
CONTENT-HASH: ba5d92194c8354ae

## Blocking

## Polish
- lessons/FY8/fy8-6/lesson-answers.py:79 — `exit-1` still computes 470 nm (2,64 V), but the exit ticket asks about 405 nm (3,06 V). This was in my previous report and is still open. — Compute $hc/(e \cdot 405\,\text{nm})$.
- inquiry.json (virhe, correct option feedback) — "kulmakerroin $\tfrac{h}{e}$ pysyy samana" was in my previous report and is not in this diff. — Write "ei juuri muutu".

## Checked
- This was a delta review of the exit ticket, the hero's aria-label and figures.json alt texts, the hook text and the koe-1/ennuste-1 `min`.
- Exit ticket: $hc/(e\lambda)$ at 405 nm = 3,062 V (I recomputed it). The chapter's violet LED data (lesson-answers.py LEDS, 2,95 V) is below this value, so the new wording "Tämän luvun aineistoissa mitattu kynnysjännite on hieman tätä pienempi" is right and is no longer stated as a general rule.
- Hook: "jännitelähteen jännite on kaikille sama (suojavastukset on jätetty pois kuvasta)" is now consistent with "Kynnysjännitteen määrittäminen". This closes my earlier polish item. With series resistors, the LED voltages are no longer claimed to be equal, which is correct.
- Hero aria-label and the figures.json alt texts: the same content split into shorter sentences. They make no physics change and match the approved figure.
- koe-1: `min` 3 → 5. The `values` list offers six LEDs, U is locked at 2,20 V and λ varies, so five records can be made. ennuste-1's `reveal.min` 5 matches the experiment.
- Content hash ba5d92194c8354ae was the same at the start and at the end (`--lang fi-easy`).

VERDICT: PASS
CONTENT-HASH: cc877d97eaeda3a6

## Blocking

## Polish
- lesson.md:121 — "Hajonta on sama asia kuin satunnaisvirheen suuruus" still runs together the spread and the error that causes it (C-level, carried from the previous report) — "Hajonta kertoo satunnaisvirheen suuruudesta".

## Checked
- inquiry.json systematic-error prediction (diff): the prompt now asks for the direction; exactly one option is correct ("Oikean ajan yläpuolelle, ja ero jää pysyvästi"). "Oikeaan aikaan", "Yhä kauemmas" and "Mihinkään, vaan vaihtelee yhtä paljon" are each really wrong, and each feedback says why.
- The correct feedback's numbers match the model: offset 0,30 s, mean at n = 40 is 2,6995 s ≈ 2,70 s against 2,40 s (recomputed in the previous round, sim unchanged).
- "kumoavat osin toisensa" (exp-1 feedback) agrees with lesson.md:20 and with the n = 40 residual of −0,0005 s, which is not zero.
- lesson.md diff: the new ### headings (Virhearvio, Pyöristys, Lukeman epävarmuus, Suhteellinen epävarmuus, Systemaattisen virheen korjaus) split the text without changing any formula, symbol or number.
- "Virhearvio on tässä arvio mittausepävarmuudesta" follows the guardrails better than the old "Virhearvio on mittausepävarmuus". Half the range is still described as a cautious estimate for the mean, not as the uncertainty of the mean.
- ε = Δx/x̄ · 100 %: the new lead sentence, "Mittausepävarmuuden arvion Δx suhdetta tulokseen", uses the same symbols as the formula.
- Hash cc877d97eaeda3a6 was the same at the start and at the end.

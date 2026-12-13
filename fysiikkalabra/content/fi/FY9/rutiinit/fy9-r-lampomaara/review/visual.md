VERDICT: FAIL
CONTENT-HASH: 0334d84a02375f5e

## Blocking
- [Major] fi/en/fi-easy lampomaara-vesi-g step 7 — "pienempi kuin $c\,\text{kJ}\cdot{{dT}}$": dT has no unit (number without unit in LaTeX; also c is per kg·K, so the product reads as kJ·K) — fix: "pienempi kuin $ {{c}}\,\dfrac{\text{kJ}}{\text{kg}\cdot\text{K}}\cdot1\,\text{kg}\cdot{{dT}}\,\text{K}$" (same in en, fi-easy).
- [Major] fi/en/fi-easy lampomaara-m step 7 — "alle kilogramma tai muutama kilogramma vettä" (en: "under a kilogram or a few kilograms"): self-contradictory, the answer is always < 1000 g by the constraint — fix: "$ {{a}}\,\text{g}$ on alle kilogramma vettä, mikä sopii kotitalouden astiaan" (en: "is under a kilogram of water, which fits a household container").
- [Major] en all four variants step 6 — "The given values has {{sn}} significant figures" — grammar — fix: "have".
- [Major] fi-easy lampomaara all four variants step 7 heading "**Onko järkevä?.**" — double punctuation (80 other fi-easy headings are "**Onko järkevä?**") — fix: remove the dot.

## Polish
- [Minor] fi lampomaara-vesi-g context "kylpy": 100–500 g of "lasten pesuvettä" is a tiny amount for a bath; id and text mismatch — say "pesuvesi" / a basin.
- [Minor] Steps 4/7 write `\text{J/(kg·K)}` with "·" inside \text while elsewhere `\cdot` is used; harmless, optionally `\text{J/(kg}\cdot\text{K)}`.
- [Minor] Periaate says "Kappaleeseen" also for water variants (vesi-g, m): "kappaleeseen tai aineeseen".
- [Minor] Leading space in `$ {{c}}` vs `${{m}}` is inconsistent; invisible in KaTeX.

## Checked
Numbers/ranges/tests (all 4 variants: kJ, kg/g, K; sn 3), error values vs feedback (7 errors, none gives the answer, ei-kilo/kerroin/käänteinen directions correct), seven steps in fi/en/fi-easy, situation-first/question-last, LaTeX units in situations and steps, decimal-comma hard-codes (fi `2{,}26`, en `2.26`), fi-easy cut like fi (only Periaate, Laskeminen label, sn gloss, short error text differ). Packet read by head/summary; no render.

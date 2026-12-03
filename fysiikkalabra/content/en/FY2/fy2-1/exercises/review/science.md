VERDICT: PASS
CONTENT-HASH: bb80515a60a9b5f8

## Blocking

## Polish
- content/en/FY2/fy2-1/exercises/solutions.md:222 (L3-01 Principle) — "The system is isolated" does not name the system. — Name it, e.g. "The sledge, the child, the hill and the air form an isolated system" (C, not wrong).
- solutions.md L3-01 Reasonableness: the fi clause "and the increase is smaller than the decrease in potential energy because of friction" is still missing. Add it for parity.

## Checked
- Hash bb80515a60a9b5f8 at the start and at the end.
- Round-1 Blocking fixed: the L3-04 Principle (solutions.md:277 ff.) now says "In part c the total consumption is assumed to stay the same. Energy is conserved, so the fossil energy that is replaced must come from some other source." This agrees with answer c) and with the fi text. The old "energy needed for the same use does not change" wording is gone.
- The L3-04 c) last paragraph: "over $70\,\text{PJ}$ … more than $190\,\text{PJ}$" is now consistent.
- The other diff lines add $E_\text{initial} = E_\text{final}$ (or $H = E/m$) as the starting equation in L1-01, L1-02, L1-03, L1-05, L2-01, L2-03, L2-04, L2-07, L2-08 and L3-05, and split paragraphs. The physics is correct and no number changed. L1-10 dry wood 16,2 MJ/kg and the hint naming the MAFY LHV table are plausible and give no answer.
- L3-01: $E_\text{k,B} = 900\,\text{J}$. L3-02: $n = 5$, $3{,}36\,\text{J}$, and the Principle "multiplied by $0.80$" is correct. L3-04: 39,2 %, 218 GJ, > 70 PJ. Each was recomputed with my own model and matches answers.py and json (tolerance 0,02).
- One script checked all 17 answers.py values against the en json: no mismatch.

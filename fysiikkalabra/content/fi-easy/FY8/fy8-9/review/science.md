VERDICT: PASS
CONTENT-HASH: 04e5bd062c86fa03

## Blocking

## Polish
- lesson.md, Aika hajoamislaista — "Suhteen $N_0/N$ on oltava suurempi kuin $1$": at $t = 0$ it is exactly 1 — "vähintään $1$".
- sim.js — koe-2 and koe-3 lock $t$, but *Käynnistä* still runs the clock — disable the button while `t` is locked.

## Checked
- The changes since the last PASS are right: sovitus now subtracts the background before halving (206 and 160 around 188 gives 67,8 s, text 68 s); "häviävän pieni" and "yli tuhat puoliintumisaikaa" replace the exact zero; the figure kuvaaja without the 3/4 mark is to scale.
- One script with my own formulas: worked example 97,65 MBq; λ(Tc-99m) 3,20·10^-5 1/s; Ba-137m 151,9 s; Pa-234m 68,4 s; Etsi virhe 6,24·10^10; ratio 43 900; 1459 half-lives in a year; Cs-137 97,7 %. All agree.
- Sim model values from the seeded generator (lesson-answers.py): 1600/792/399/208; N0 = 20: 7, 12, 13, 7, 10; N0 = 1600: 792, 800, 783, 815, 805. They equal the feedback and model answer.
- The fitting table equals the generated data; both data sets are labelled simulated.
- sim.js: τ = −(T½/ln 2) ln u gives an age-independent probability; the boxes state the limits.
- koe-1 to koe-3 isolate the varied parameter.
- Each choice item has exactly one correct option and correct feedback.
- $\ln$, λ and A = λN are defined correctly; units and conditions are stated.

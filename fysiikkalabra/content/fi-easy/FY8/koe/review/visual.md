VERDICT: PASS
CONTENT-HASH: 9b70382a34609de6

## Blocking

## Polish
- [Minor] Method limit: the screenshot tool captures Finnish only. The fi-easy exam was judged from the Finnish captures (same figures, same cut) and from tasks.json, solutions.md, figures.json and preview/fi-easy/FY8-koe.html, not from its own captures.
- [Minor] fy8 aria-labels of the graphs (U_s(f), U_k(f)) — "6,5, 7,5, 8,5 ja 9,5 kymmenen potenssiin 14 hertsiä" is hard to follow aloud — write "taajuuksilla 6,5; 7,5; 8,5 ja 9,5 kerrottuna luvulla $10^{14}$ Hz".
- [Minor] solutions.md c) Järkevyys of the half-life task — "88 on noin 1/9 alkuarvosta, mikä vastaa arvoa 2^-3 = 1/8" reads as if 1/9 equals 1/8; write "lähes 1/8 alkuarvosta (noin 1/9), mikä sopii kolmeen puoliintumisaikaan".

## Checked
- content/fi/FY8/koe/review/shots fig-1 to fig-4 at 390 px (U_s(f), U_k(f) with error bars and dashed extrapolation, N(t) with half-life read-off, ln R(d)): axes, units, ticks, read-off points legible; data points distinct from fitted lines; extrapolation dashed and labelled; the fi-easy figures.json uses the same LaTeX labels.
- contact-3 (Osa 3 tasks and solutions at 390 px) and stage-osa-2-390-12 (a worked solution with Annettu, Kysytty, Periaate, Kaava, Sijoitus, Vastaus, Järkevyys): formulas aligned, rows break at `=`, no clipping.
- preview/fi-easy/FY8-koe.html: 0 katex-error; figure aria-labels read.
- tasks.json and solutions.md (fi-easy), script scan: no plain number+unit outside maths, no `\times`, no "On tärkeää huomata"; only one structured solution line over 110 words; clear-Finnish register consistent.
- check_layout results were not repeated.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
- Delta (B 536) from 72d14eb6f650520b; earlier checks stand. Short inline text only: wording consistent with rubric and solutions, no layout effect.
- Delta (B 538) from 85a6877ac84f8ac0; earlier checks stand. Part d accepted-result line now ties 30-33 mm to the student's own mu: clear, fair, inline text, no layout effect.

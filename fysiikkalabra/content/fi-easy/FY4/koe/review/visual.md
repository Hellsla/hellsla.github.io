VERDICT: PASS
CONTENT-HASH: ea3a0d1b18152fb5

## Blocking
(none)

## Polish
- [Minor] tasks.json fy4-k1 a — "Pienikitkainen vaunu eli vaunu, jossa on hyvin vähän kitkaa" and similar "X eli Y" glosses are frequent; the intro and the first mention are enough, repeats (e.g. "merkityksetön eli niin pieni, ettei se vaikuta" in every task) could be shortened if the teacher wants a lighter text. Consistent, so not a defect.
- [Minor] figures.json — alt texts write numbers without units in LaTeX ("1500 newtoniin", "7,6 m/s") which is right for plain alt text; no change needed, only noted for consistency with the Finnish original.
- [Minor] solutions.md k7 b — "Siksi ... Keskiarvon on siksi oletettava" style: two consecutive "siksi" sentences ("Siksi kiihtyvyys on näinä hetkinä pieni. Keskiarvon on siksi oltava huippuarvoa pienempi."); vary the second ("Keskiarvo jää siis huippuarvoa pienemmäksi.").

## Checked
- Compared tasks.json (638 leaf fields) and solutions.md (493 lines) with the approved Finnish: identical structure, every `$...$` expression, every number, answer value, tolerance, points and figure reference are the same; no maths or physics changed.
- Three inline SVG figures (fy4-k2-graph, fy4-k3-fbd, fy4-k6-graph) are the same as the Finnish ones; figures.json alt texts (7 entries) read and match each figure; colours and conventions are unchanged.
- Read the fi-easy intro, all tasks' texts (k1–k7) and the k7 solutions and common errors. Language is plain, short sentences, difficult terms explained once, glossary terms kept.
- No screenshots of fi-easy exist (the tool captures Finnish only); judged from source and the Finnish page preview/FY4-koe.html, as instructed. Hash unchanged at the end.

- Round 2: re-read the three changes (k1 j "Impulssi on keskimääräisen voiman ja vaikutusajan tulo"; k1 f lepokitka definition "kun kappale ei liu'u pintaa pitkin"; solutions k1 f "täysin kehittynyt lepokitka eli lähtökitka" restored). All read naturally, match the glossary and the solution text; "lähtökitka" is explained where first used; no maths, figure or layout touched. practice.py check OK.
- Delta (task 88.4b): git diff shows only solutions.md k6 b "0,33 s" -> "0,34 s" (LaTeX and unit unchanged); no other mention of 0,33 s in tasks, rubric or figures contradicts it; practice.py check FY4/koe OK.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 5

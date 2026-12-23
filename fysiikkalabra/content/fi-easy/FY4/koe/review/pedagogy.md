VERDICT: PASS
CONTENT-HASH: ea3a0d1b18152fb5

## Blocking
None.

## Polish
- fy4-k1 e: the added sentence "Voimakuvio on kuva, jossa nuolet esittävät..." and in several tasks the glosses ("eli niin pieni, ettei se vaikuta") repeat in almost every task; acceptable for Selkeä suomi, but one gloss per term per exam would be lighter.
- fy4-k7 intro: sentence-by-sentence splitting makes the situation slightly choppy; reads fine, wording only.
- fy4-k2 d: "Selitä, miksi vaunua eteenpäin vievän voiman on oltava tätä suurempi" is fine; consider "suurempi kuin kokonaisvoima" for clarity.

## Round 2
- fy4-k1 j: "Impulssi on keskimääräisen voiman ja vaikutusajan tulo" is correct and consistent with option D. Polish only: "keskimääräisen" now sits next to the correct option and slightly cues it; the original's wording is neutral.
- fy4-k1 f: "Lepokitka on kitka, joka vaikuttaa, kun kappale ei liu'u pintaa pitkin" is correct, a gloss that gives no answer. Solution f restores "täysin kehittynyt lepokitka eli lähtökitka"; consistent with the Finnish original and the task.
- practice.py check OK for fi-easy; hash recomputed (packet showed the older hash).

## Checked
- Structure, ids, points, choose rules, "correct" indices, answer values, tolerances, rubric points and criteria keys are identical to the approved Finnish original (machine comparison of tasks.json: no key, length or number difference).
- Every number, symbol and unit in the question texts equals the original; solutions.md numbers and equations equal the original (one added word "törmäystä" in k1-i).
- No formula or method named in demanding parts; parts still require independent choice of model (k3 c, k4 d, k6, k7 d-e). Levels, workload (120 min) and variety are unchanged.
- Added glosses (kitka, valoportti, impulssi, ponnistus, sertifiointi, relative uncertainty) explain terms without giving answers or hints to the solution.
- Figure descriptions (figures.json) carry the same data as the originals without revealing answers; shortened sentences only.
- Common mistakes remain real and match the original; solutions keep Annettu-to-Järkevyys structure.
- practice.py check: OK.
- Delta (88.4b): fy4-k6 b model answer "0{,}33\,\text{s}" -> "0{,}34\,\text{s}" applied exactly (git diff: only that word in solutions.md; LaTeX, comma and unit intact). Matches the line 1100 N at 0.30 s to 600 N at 0.35 s crossing 687 N at 0.341 s. No other mention, answer, rubric or figure text contradicts it. practice.py check FY4/koe OK.

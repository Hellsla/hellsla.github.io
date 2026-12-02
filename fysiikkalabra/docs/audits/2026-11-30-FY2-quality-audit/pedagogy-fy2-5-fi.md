VERDICT: FAIL
CONTENT-HASH: ccbcb98865437f9c
MODE: audit (full), round 1. No Critical, 2 Major, 6 Minor (Major findings "normally block": FAIL on the answer-disclosure criterion).

## Blocking
- ennuste-2 cannot be refuted by the evidence and is disclosed in the next task (see first finding); hero cues the answer of ennuste-1 (second finding).

## Findings (Critical 0 · Major 2 · Minor 6)
- [Major] inquiry.json `ennuste-2` (+ `ruoka` text, `johtopaatos` criterion 4) — the prediction's second half ("kuvaavat eri asiaa") is a claim no evidence in Tutki can confirm or refute: the table and the 22 MJ/kg conversion only test "which number is larger", and the `ruoka` task text itself states "se kuvaa elimistön hyödynnettävissä olevaa energiaa" before the student acts; the prompt's second question ("Voiko lukuja verrata … samana fysikaalisena suureena?") also signals the trap — split it: the prediction asks only which number is larger (testable: 22 vs 15), and the food-vs-fuel distinction is met in the theory and the check `check-c3`.
- [Major] lesson.md hero `fy2-5-hero.webp` (aria-label "bensiinin liekki on selvästi suurempi kuin puun"; capture fig-1-390: big flame by the petrol can, small by the logs) — the opening picture shows the answer to `ennuste-1` before the student commits, and uses flame size as a cue for energy released, which is itself a misconception (a large flame is not a large energy) — draw equal flames (the scales show equal masses) and let the energy bars in the Ydinajatus figure carry the difference.
- [Minor] inquiry.json `prior` 2 and `tarkistus-2` hint 2 "$1\,\text{kWh} = 3{,}6\,\text{MJ}$ (luku *Energian muuntuminen ja yksikkö joule*)" — kWh is taught in the chapter *Teho* (fy2-3 lesson.md), not in the joule chapter; and the lesson also relies on *Hyötysuhde* and *Teho* while the slot lists only fy2-2 as prerequisite — cite *Teho* for kWh.
- [Minor] inquiry.json `ennuste-1` wrong options "Mittaukset kumoavat tämän" / "Mittausten mukaan" — the evidence is a statistics table (`source: statistics`), not measurements — "Taulukko kumoaa tämän".
- [Minor] inquiry.json Tutki — the required path has no action beyond reading a table and one unit conversion (`taulukko` choice, `ruoka`); the only step that builds $E = Hm$ from data (`rakenna`) is optional and its table is handed over exact (1,0 → 15; 2,0 → 30) — make `rakenna` core, or give the student two rows to predict.
- [Minor] lesson.md Ydinajatus first paragraph (~110 words: fuel definition, nuclear exception, chemical energy, food) and Järkevyys stage of the Esimerkki (three paragraphs: check, 1 kW heater comparison, forward note on hyötysuhde) — more than one idea per paragraph / stage — split Ydinajatus after the uranium sentence; move the hyötysuhde note out of Järkevyys.
- [Minor] exit-ticket.json — one question only, a plug-in $E = Hm$ with $5{,}0\,\text{kg}$; it does not test the lesson's second idea (heat of combustion is per kilogram, fuels differ, food label is another quantity) — add a second question: "Kumpi vapauttaa enemmän: $2\,\text{kg}$ puuta vai $1\,\text{kg}$ bensiiniä?".
- [Minor] lesson.md Kosteus vs `exercises` L2-05 table — lesson gives dry wood $16{,}2\,\text{MJ/kg}$ (MAFY) while the L2-05 example data give $19{,}0\,\text{MJ/kg}$ at $0\,\%$ moisture — name the source in the table caption or align.

## What works
Retrieval through the fireplace situation; ennuste-1 with a wrong-option set (sama massa, kesto, sata kertaa) whose feedback repairs the reasoning; two-sided check-massa (heat of combustion times mass) with a divide-instead-of-multiply distractor; Etsi virhe on grams vs kilograms with a sanity check by magnitude; transfer task (hyötysuhde, 3 hints, real mistake values 10,6 / 4,2 / 6350); the Esimerkki has seven single-step stages with sources and significant figures; sources named (Tilastokeskus, IPCC), the food label separated from the heating value with a physical reason; scope kept (no emissions, no chain of efficiencies).

## Checked
lesson.md, inquiry.json, exit ticket, exercises list; captures fig-1 and fig-2 at 390 px (the others and the 1280 px sheets were not opened: visual audit covers them).

## Scores
conceptual clarity 4 · pedagogical effectiveness 3 · exercise quality 4 · exam readiness 4 · experimental reasoning 3 · phone use of tasks 4

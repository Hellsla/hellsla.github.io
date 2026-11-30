VERDICT: PASS
CONTENT-HASH: 2f325f392884a173

Audit (full, round 1), pedagogy role. PASS means no Critical finding; Major items are should-fix. Judged from the packet and the 390 px captures of the figures, the simulation and the Ennusta stage; the 1280 px sheets were not opened.

## Critical
None.

## Major
1. **Prediction 2 cannot be argued about, and its table is not an experiment** — `inquiry.json` `ennuste-2`. Evidence: correct option "Suurimmat kivihiilellä ja pienimmät tuulivoimalla, koska tuulivoimalassa ei polteta polttoainetta"; the prediction has no `reveal`, so no experiment refutes it, and `aineisto` only asks a multiplication. Most students pick it on common knowledge. Fix: have the student predict a magnitude (how many times larger is coal than wind), reveal it after `aineisto` (`reveal.after: "aineisto"`) and let the table refute a "wind is zero" guess.
2. **Slot goal "maankäyttö" is only stated, never acted on** — `lesson.md` "Päästöt eivät ole ainoa peruste" (five bullets, no figure) and `inquiry.json` `kuljetus`. Land use and transport are qualitative bullets and one choice task; the order-of-magnitude comparison of land use (the course goal) first appears in exercise L3-02. Fix: add one data row or small table of land use per kWh (with a named source) in the lesson and tie `muut-perusteet` to it.
3. **Workload above one hour** — `inquiry.json` (core path: hook, 2 predictions, sim + experiment, 3 interprets, example, kuljetus, siirto, 5-part `perustele`, exercises, 3 checks, exit). `perustele` alone asks for claim, calculation, two criteria, rebuttal and limits. Fix: make `alkupera` and `siirto` optional or merge them with `aineisto`; shorten `perustele` to three parts.

## Minor
1. `inquiry.json` `simulaatio`/`koe-1`: the thermometer values are hard-coded source values, not computed; the model box says so, but the visible experiment table only shows the numbers the page printed, and the thermometer shows -18 °C as a surface temperature although the text calls it an effective radiation temperature. Fix: label the -18 °C level on the thermometer "säteilylämpötila".
2. `inquiry.json` `ennuste-2` feedback: the wrong option's reason (carbon per mass) is answered with a different claim (emissions per kWh); name the mismatch explicitly.
3. `inquiry.json` `kuljetus`: no figures for how large the transport share of biomass emissions is; the correct answer reads as proof that transport decides. Fix: add "kuljetuksen osuus on tyypillisesti pieni" or give a share.
4. `lesson.md` hero figure: grey smoky sky beside a bright sky for wind pictures coal as dirty and wind as clean, against the section's "ei päästötöntä" message. Fix: a neutral sky or a small "12 g/kWh" label beside the turbines.
5. Glossary term "hiilidioksidipäästö" is never bold or defined in the lesson text; only "päästö" and "päästökerroin" are.
6. `inquiry.json` `aineisto`: the numeric task is computed with hint 2 giving the formula before Teoria; it practises arithmetic, not inquiry.

## Checked
Opening question answered; prerequisites aligned; prediction 1 refutable by the sim (-18 / +14 / +15 °C visible); feedback repairs misconceptions; worked example has seven stages; figures legible at 390 px; exit ticket tests the core idea; Finnish correct in the passages read.

## Scores
- 2 Conceptual clarity: 4
- 3 Pedagogical effectiveness: 3
- 4 Exercise quality and variety: 4 (see exercise report)
- 5 YO readiness: 4
- 6 Experimental reasoning and data analysis: 3
- 10 Accessibility and phone usability: 4

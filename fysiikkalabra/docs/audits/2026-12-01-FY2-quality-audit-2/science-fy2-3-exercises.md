VERDICT: PASS
CONTENT-HASH: 9f921f95949e73e1

Audit (full) of the fy2-3 exercise set (exercises.json, solutions.md, answers.py; figure fy2-3/graph-ab). I worked out all 21 numeric answers again with my own formulas (/tmp/claude-0/audit/recalc.py). Every one falls inside its tolerance. L2-07 has its own least-squares fits: 1803 W through the origin and 1802 W unconstrained, with intercept 0,001 kWh, so 1800 W ±5 % holds. Other results: L3-04 2,8 GWh with a largest deficit of 800 MW at 09–10; L3-05 39,5 W, 346 kWh, 43,2 € and payback 13,9 a; L3-02 342 W; L3-03 102 km.

## Blocking
(none)

## Polish
- **Minor (A, magnitude), solutions.md:227.** "Vesivoimalan teho on satoja megawatteja". The largest Finnish hydro plants are under about 200 MW (Imatra), and most are tens of MW. Fix: "kymmenistä megawateista noin 200 megawattiin".
- **Minor (B, task vs. data), exercises.json:350 (L3-04).** The task says the deficit "katetaan sähkön tuonnilla ja säätövoimalla", then asks "kuinka suuri säätövoiman teho vähintään tarvitaan". That minimum is undetermined if imports cover part of the deficit. The solution (:222) answers "säätövoimaa ja tuontia … vähintään 800 MW". Fix: ask for "tuonnin ja säätövoiman yhteenlaskettu teho".
- **Minor (A, internal consistency), solutions.md:45 (L1-04).** It says a 500 W device is "esimerkiksi mikroaaltouuni", but L1-03 in the same set uses a 1200 W microwave. Fix: name another example (e.g. "pieni lämmitin") or drop the sentence.
- **Minor (data labelling), exercises.json:235 (L2-07) and :412 (L3-05).** "Kokeessa luettiin…" and "seurattiin mittaamalla" present invented readings as measurements, while L3-04 and fy2-4 say "esimerkkiaineisto/Esimerkkimittaus". Fix: add "Esimerkkimittauksessa".
- **Minor (scope), solutions.md:356 (L2-09 d).** "sisäenergiaksi, joka siirtyy lämpönä ympäristöön" brings in FY3's internal energy, which the FY2 scope notes exclude. Fix: "lämpöenergiaksi, joka siirtyy ympäristöön".

## Checked
- Each line of answers.py computes the physics stated in its task. The units and tolerances fit the significant figures; L1-09 accepts ±4 %, which covers both 735,5 W (MAFY, as in docs/mafy-arvot.tsv) and 745,7 W.
- graph-ab: A passes through (40 s; 60 kJ) and (80 s; 120 kJ), B through (80 s; 40 kJ). Both sit on grid points and the description matches. Ratio 3,0.
- L2-07 reads the slope from the fitted line, not from raw points, and gives a physical reason for the line through the origin (meter zeroed).
- In L1-06, L1-07 and L2-08 exactly one option is correct, and every distractor's feedback is right.
- L2-09: E = 8,0 kWh, −40 snt, 120 snt and a margin of 3,28 snt. The four hours are treated as exact, and the sign is interpreted.
- The solutions start from the symbolic form before substituting, convert units correctly and justify their rounding.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | All answers right; minor magnitude/consistency slips in reasonableness checks |
| 4 Exercise quality (physics) | 4 | Right models and data throughout; one task question inconsistent with its own setup (L3-04) |
| 6 Experimental reasoning (physics) | 4 | Fit and origin handled per guardrails; two invented measurement sets not labelled as examples |

Findings: Critical 0, Major 0, Minor 5.

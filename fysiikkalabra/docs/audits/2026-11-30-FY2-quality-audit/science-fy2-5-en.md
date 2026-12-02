VERDICT: PASS
CONTENT-HASH: b8dadbad19fb3594

Audit, science, fy2-5 *Fuels and heat of combustion E = Hm* (en), full review, round 1. Packet: `content/en/FY2/fy2-5/review/packet-science.md`. Report only; no content changed.

## Blocking
(none)

## Polish
- **Minor (terminology)**: The quantity H is called "heat of combustion" in the theory, summary, table and most tasks, but "heating value" in inquiry `ennuste-2` (prompt and feedback), in the *Moisture and fuel quality* paragraph ("heating value of dry wood"), in the Garzweiler caption ("low heating value") and in the `energia` aria-label. A reader may take these for two quantities. Fix: use one term throughout, as `glossary` gives it, e.g. "heat of combustion" (or "heating value" everywhere).
- **Minor (meaning)**: lesson.md, the second pysähdy under *Moisture and fuel quality*: "Two kilograms of firewood have the same mass, but one is dry and the other wet." The Finnish means two one-kilogram lots; the English sentence says one amount has the same mass as itself. Fix: "Two 1-kg loads of firewood have the same mass, but one is dry and the other wet."
- **Minor (inherited from fi)**: *Moisture and fuel quality* says "in the MAFY tables the heating value of dry wood is 16.2 MJ/kg" without the moisture content, while the exercise L2-05 table gives 19.0 MJ/kg at 0 %. Fix: as in the fi report.
- **Minor (inherited from fi)**: inquiry `ennuste-1`. "Measurements disprove this" and "According to measurements" refer to a table of statistical typical values. Fix: "The table values disprove this".
- **Minor (inherited from fi)**: the hero illustration and its description ("the petrol's flame is clearly larger") suggest that flame size shows energy. Fix: as in the fi report.

## Checked
- The translation keeps the physics. A script compared every number in lesson.md, inquiry.json, exit-ticket.json, exercises.json and solutions.md with the Finnish files, and every number agrees (the one extra "100" is "per 100 g", which is in the fi table as "sadassa grammassa").
- A second script compared the correct-option flags, numeric answers, tolerances and mistake values of inquiry.json and exercises.json; they are identical to fi.
- Physics wording is right: "net heats of combustion … heat released when water vapour in the flue gas condenses is not counted"; nuclear fuel "does not burn"; the guardrail's food/fuel sentence is translated exactly ("describes the energy the body can use … energy released in burning").
- The worked example (90 MJ = 25 kWh), the transfer task (6.3 MJ), checks 2 and 3 and the exit ticket recompute exactly as in fi. answers.py and lesson-answers.py are shared and language-neutral.
- Decimal points and units are right in the English text; formula name "heat released in combustion :: E = Hm".
- The fi findings that do not depend on wording (lesson-answers.py stale keys) apply here unchanged; they are not counted twice.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | A faithful translation with all numbers and options identical. Two English-only issues (a mixed term for H, one sentence whose meaning is broken) and the fi Minor items. |
| 6 Experimental reasoning (physics) | 4 | As in fi: sourced, rounded data; "measurements" used for statistical values. |

Critical 0 · Major 0 · Minor 5

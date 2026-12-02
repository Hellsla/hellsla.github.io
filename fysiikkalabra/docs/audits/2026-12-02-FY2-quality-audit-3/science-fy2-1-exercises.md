VERDICT: FAIL
CONTENT-HASH: 488edba2bc8932a7

Quality audit, fy2-1 exercise set (full). Hash identical at start and end.

## Blocking
- exercises.json `fy2-1-L3-04` c) "selitä energian säilymislain avulla, miksi kokonaiskulutus voi pysyä samana", and solutions.md L3-04 "Kokonaiskulutus voi pysyä samana, koska energiaa ei synny eikä katoa" — **Major, A (causality)**.
  - Energy conservation does not explain why a country's consumption stays the same. Consumption is set by demand and by how the statistics count primary energy.
  - Replacing condensing fossil power with wind or hydro in fact *lowers* total primary consumption, because the fuel plant's conversion losses are counted and the wind power's are not.
  - So the task teaches a wrong mechanism.
  - Fix: keep "Kokonaiskulutus pysyy samana" as a stated assumption. Either drop the conservation explanation, or ask what conservation does say: the replaced energy has to come from another source, because energy is not created.

## Polish
- solutions.md L1-07 "Oikea vastaus on ensimmäinen" — **Minor**. Options are shown shuffled (`inquiry.choice_order`). The current seed happens to put it first, but a re-seed by `check_choices.py` breaks this. Fix: name the option by its content.
- exercises.json L1-07, distractor 3 feedback "Ympäristö kuuluu systeemiin" — **Minor (B)**. The task text defines no system, and for the car alone the energy *does* fall. Fix: say in the task that the car, the road and the air are looked at together.
- exercises.json L3-02 — **Minor (B)**. The task does not state the system or that sound is neglected, yet the solution assumes "pallo, lattia ja ilma … eristetty". The solution also says "kuten taulukon energiat", but the task has no table. Fix: add one assumption sentence and correct the wording.
- exercises.json L3-05 — **Minor**. The data are not marked as example values. LED input of 0,56 MJ/day = 6,5 W around the clock is high for a desk lamp. Fix: label the values "esimerkkilukuja" and/or lower the lamp's energy.
- exercises.json L3-01 "energioita mitataan" — **Minor**. These are invented values presented as measured. Fix: "Skeittarin energiat ovat kolmessa kohdassa …".

## Checked
- Recomputed all 17 numeric answers in one script with my own formulas: 50, 239, 200, 510, 86,8 MJ, 850, 3,0 kJ, 360, 29 000 J, 60 %, 20 J, 43 kJ, 14,3 %, 130, 0,20, 39,2 %, 4,86 MJ. Every one equals answers.py. The extras also check out: 218 GJ per resident, > 70 PJ, 86 %, 2,8 %.
- `fy2-1/kitka-pylvaat`: the figures.py data are A 700/0, B 300/300, C 0/500. B is placed at u² = 300/700, consistent with $E_\text{p}$. The aria text carries all the values and does not give away the answer.
- L2-08: 14 % (rounded as the task asks) is inside the 3 % tolerance. L1-10 tolerance 4 % covers differences between tables.
- Every solution is symbolic first, the conversions are right, and the rounding reasons name the limiting datum (P7 trailing zeros respected).
- L2-06: the perpetual-motion logic is right (lifting needs ≥ 100 J, the pump gets 80 J).
- L3-03: one third electricity and the rest to the sea via the condenser is realistic, with no Carnot limit (scope kept).
- L1-06, L1-07 and L1-09: exactly one correct option or the right truth values, and the feedback is physically right.
- Scope: no W = Fs, Q = cmΔT or chain efficiency product (L3-05 sums losses).
- Magnitudes are realistic: leaf 2 %, kettle 92 %, bulbs 5/7/25 %, house 60 GJ/a.

## Scores
- Dim 1 (physics correctness): **3** — every number is right, but L3-04 c) gives conservation as the cause of a statistical/demand assumption, plus some missing conditions (L1-07, L3-02).
- Dim 6 (physics of data/experimental reasoning): **4** — the data tasks are interpreted and the invented data mostly labelled; L3-05 is unlabelled and L3-01 says "mitataan".

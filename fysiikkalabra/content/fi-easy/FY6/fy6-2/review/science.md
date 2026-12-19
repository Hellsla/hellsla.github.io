VERDICT: PASS
CONTENT-HASH: 86654cab0d0ebaf1

## Blocking

## Polish
- lesson.md "Jännitemittari kytketään rinnalle" — "napaan, joka on lähempänä pariston plusnapaa" is unclear in a loop, because both lamp terminals reach the plus terminal by some path — say "napaan, josta virta tulee lamppuun (plusnavan puoleinen napa piirissä)".
- inquiry.json koe-3 — the experiment varies `alue`, but its intro also moves the meter across the resistor while `kytkenta` stays unlocked, so the table's rows mix two connections. The experiment is optional — lock `kytkenta` and make the resistor/OL step a separate question, or ask the student to record the connection.
- inquiry.json koe-1 / lesson.md "Mittari vaikuttaa piiriin" — "sulake voi palaa" is correct. In the model, though, an ammeter across the lamp on 200 mA carries 136,4 mA (fuse intact, lamp dark at 1,24 mW). Only one across the resistor (272,7 mA) or the battery (4,5 A) blows the fuse — e.g. "esimerkiksi pariston rinnalla".
- sim.js simState.ImA — on the 10 A range a table cell would read "100" mA (0,10 A × 1000 with 0 decimals). That suggests three significant figures where the resolution is 10 mA. Unused now, because the guided experiments lock `mA200` — show it as "0,10 A" if that range is ever unlocked.
- lesson.md Esimerkki Tulos — 0,0095 V → 0,010 V is on the safe side under the stated rule, but it skips a step (0,01 V, written 0,010 V to match the reading's decimals) — add half a sentence.

## Checked
- I recomputed the sim in one script with my own formulas (3 cells): 200 mA range 97,83 → 97,8 mA; 10 A 0,09998 → 0,10 A; lamp 1,4999985 → 1,50 V; resistor 3,000 V → OL on 2 V; series voltmeter 4,49998 → 4,50 V. With one cell the lamp gives 16,7 mW (lit).
- sim.js solve() is correct for every position, including the fuse opening the circuit. The red lead is on the + side and the current arrows run from + to − (1280 px render). The model box states its limits (ideal cells, constant 15 Ω lamp, meter resistances, fuse at range maximum, model values).
- Worked example: 0,0275 → 0,03 V and 0,0095 → 0,010 V; 2 % and 0,67 %; about one third. Pysähdy 0,100 V: 0,0005 V < 0,002 V. The error-bands figure is truly to scale (6000 px/V; 1,47/1,53/1,49/1,51 V at x = 120/480/240/360).
- siirto: 152 %; mistakes 2 % and 17 %; the 18,6 mA comparison gives 0,386 mA ≈ 2 %. The answer "noin 150 %" with one significant figure is justified.
- tarkistus-2: 6,23 mV → 6 mV; mistakes 4,23 and 24,23 mV. Etsi virhe: 0,050 V, 0,8 %. Exit ticket: 0,035 → 0,04 V; OL above 1,999 V matches the sim.
- kertaus, ennuste-1/2, virhe and tarkistus-1 each have exactly one correct option, and every distractor's feedback repairs its misconception. The numbers in the ennuste feedback, johtopaatos and tarkistus-3 (about 2 %) match the model.
- koe-1 and koe-2 lock `alue` and `N` and vary only `kytkenta`; simState gives ImA/UV/lamppu at those values.
- The manufacturer's virheraja is defined with its conditions and kept apart from the total uncertainty (guardrails). Scope fits FY6.
- The wrong-connections figure: topology and current directions agree with the text.

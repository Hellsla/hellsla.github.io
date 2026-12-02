VERDICT: PASS
CONTENT-HASH: da86523c46c3ef3e

Audit, science, fy2-5 exercise set (fi), full review, round 1. Packet: `content/fi/FY2/fy2-5/exercises/review/packet-science.md`. Report only; no content changed.

## Blocking
(none)

## Polish
- **Minor**: fy2-5-L2-05 (solutions.md, Vastaus). The solution says "kaksi merkitsevää numeroa kuten tiedoissa `$200\,\text{MJ}$`", but by the house rule 200 MJ has three significant figures, and the table values 14,7 and 10,4 have three as well. The answer 5,6 kg is right (a difference of two masses known to 0,1 kg), but the stated reason is wrong. Fix: "erotus ilmoitetaan kymmenesosakilon tarkkuudella, kuten massat 19,2 kg ja 13,6 kg".
- **Minor**: fy2-5-L3-05 (solutions.md, b). The solution says "kaksi merkitsevää numeroa kuten tiedoissa `$36\,000\,\text{MJ}$`". The limiting data are actually H = 15 and 17 MJ/kg and η = 70 % (two figures each). Fix: name those instead.
- **Minor (consistency between lesson and exercise)**: fy2-5-L2-05 data. The table gives 0 % → 19,0 MJ/kg and 10 % → 16,9 MJ/kg, while the lesson cites MAFY's "kuivan puun 16,2 MJ/kg". A student will meet both numbers. Fix: in the lesson, or in this task's caption, say that MAFY's "kuiva" puu still contains moisture. The table itself is physically right: it fits H = 19,0(1 − w) − 2,44w within 0,03 MJ/kg.

## Checked
- I recomputed all 20 numeric answers in one script with my own formulas; all match `answers.py`. Examples: L1-03 312 000 → 310 000 MJ; L2-04 48/(0,25·43) = 4,47 kg (≈ 6 l/100 km, realistic); L3-01 8,0 − 2,96 = 5,04 kg; L3-03 0,35·10 MJ/kg·36 000 kg/3600 s = 35 MW; L3-04 13 300 kWh = 47 880 MJ, pellets 3313 kg, oil 1310 kg, η 0,70 gives +710 kg; L3-05 3429 − 2491 = 937 kg (oil 985 kg, η 0,75 gives +332 kg); L1-09 ethanol 26,7·0,50 = 13,35 MJ.
- L2-07: my least-squares fit gives −0,0650 kg/min with intercept 12,00 kg. The solution's two points lie on the fitted line, not on neighbouring raw points (guardrail met). P = 17 MJ/kg·0,065 kg/60 s = 18,4 kW, and the solution correctly calls it fuel power, not useful power. The data are labelled as an example measurement.
- L2-08: 64,5 / 75 / 104 / 120 MJ, so the order petrol, wood, coal, peat is right. The model answer correctly explains that wood and coal swap places compared with the mass order.
- L1-06 and L2-06: exactly one correct option each. The kWh distractor's value, 78 MJ = 21,7 kWh, is right.
- Efficiency tasks (L2-03, L2-04, L3-03 to L3-05) all start from η = E_hyöty/E_sisään and E = Hm, solved symbolically before substitution.
- Food tasks (L1-05, L2-01, L3-02) use e = E/m and say that it is not the heating value (guardrail).
- Scope: the earlier FY2 chapters' P = E/t and η; no chain efficiencies, no Q = cmΔT.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Every answer recomputes and every model condition is stated (complete combustion, constant η). Two significant-figure reasons name the wrong datum, and one value differs from the lesson's moisture value. |
| 4 Exercise quality (physics) | 5 | Realistic magnitudes (pellet boiler 18 kW, peat plant 35 MW, 6 l/100 km), complete solutions solved symbolically first, and the food/fuel distinction is kept. |
| 6 Experimental reasoning (physics) | 4 | The example measurement is read from the fitted line and the moisture table is physically consistent; the uncertainty of the slope is not discussed. |

Critical 0 · Major 0 · Minor 3

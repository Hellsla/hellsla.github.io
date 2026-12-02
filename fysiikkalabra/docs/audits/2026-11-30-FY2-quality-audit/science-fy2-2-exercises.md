VERDICT: PASS
CONTENT-HASH: 4e7c5cec5ef77cce

Audit, science, fy2-2 exercise set (fi), full review, round 1. Packet: `content/fi/FY2/fy2-2/exercises/review/packet-science.md`. Report only; no content changed.

## Blocking
(none)

## Polish
- **Minor**: fy2-2-L3-01 (solutions.md, Järkevyys). "Kuusi yksikköä" covers the *average daily energy* (790 TJ/d). It does not cover the demand at every moment: winter peaks are well above the mean, and units are sometimes offline. The task says "keskimäärin … vuorokaudessa", so the answer is right, but "realistinen osuus" with no qualifier may suggest that six units would run Finland. Fix: one clause, e.g. "keskimäärin; huippukulutuksen ja huoltoseisokkien takia todellisuudessa tarvittaisiin enemmän".
- **Minor**: fy2-2-L1-11 (solutions.md, Järkevyys). The check uses a kettle's power ("teho 2 kW, 2 kJ sekunnissa"), but power is taught only in the next chapter, *Teho*. Fix: compare instead with the heat a cup of water needs (≈ 0,25 kg, 85 K → ≈ 90 kJ, stated as a fact), or with the ladder's matchstick 1 kJ ×100.
- **Minor**: fy2-2-L3-05 (task text, "rasvakilossa … 37 MJ"). 37 MJ/kg is right for pure fat, but body fat tissue (about 85 % lipid) holds roughly 30–32 MJ/kg. This is a C simplification. Optionally say "puhtaassa rasvassa" so the model is explicit.

## Checked
- I recomputed all 20 numeric answers independently in one script; every one matches `answers.py`. Examples: L1-02 2,27; L2-04 954,5 → 950; L3-02 230 000/72 = 3194 → 3200; L3-03 1,16·10⁷ l; L3-04 3,2·10⁶/64,8 = 49 383 → 49 000; L3-05 30·1,10/37 = 0,892 kg; L1-10 180·4,1868 = 753,6 kJ.
- L2-07: my least-squares fit gives k = 250,5 kJ/km and b = 7,7 kJ, the same as the solution's line through (0; 8) and (5,0; 1260). With the intercept, s = 5,96 km, inside 5,8–6,2. The data are labelled "Esimerkkiaineisto".
- L3-02 and L3-03 are realistic: OL3 thermal 4,3 GW·24 h = 372 TJ; 370 TJ/(8,2·10¹³ J/kg) = 4,5 kg U-235; about 290 tanker trucks of petrol.
- L2-03: all 6,0 kJ ends as thermal energy only because the task states that the light is absorbed in the room. The condition is stated.
- L1-06 and L1-09: exactly one correct option each (2,9 / 3,1 / 3,0 / 3,3 MJ; 1000 kJ), and every distractor's feedback states its own value correctly.
- The figure `tikapuut-kohteet` places AA at 10⁴ J, tea at 10⁵ J and lightning at 10⁹ J on whole decades. The description gives the same positions. The tea value is realistic (cup ≈ 89 kJ).
- Significant figures are justified by the limiting datum (L1-04 subtraction to whole MJ, L3-01 integer rounded up, L2-01 tenths).
- Scope: only prefixes, conservation and comparisons, with no force, work or Q = cmΔT.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | Every answer recomputes and every model's condition is in the task; three small C-level remarks (an average versus the peak, a forward reference to power, pure fat versus body fat). |
| 4 Exercise quality (physics) | 5 | Sound physics in every task; realistic magnitudes; solutions complete and solved symbolically first. |
| 6 Experimental reasoning (physics) | 4 | The fit task is labelled as example data, the slope is read off the fitted line and the near-zero intercept is explained physically; fit uncertainty is only touched on ("5,8–6,2 km hyvä vastaus"). |

Critical 0 · Major 0 · Minor 3

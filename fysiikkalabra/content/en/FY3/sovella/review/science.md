VERDICT: PASS
CONTENT-HASH: 87c075867f6db72b

## Blocking

## Polish

## Checked
- One script recomputed every number: s1 237 W (0,85 K/min), η 0,594, late slope 0,425 K/min, loss 118,7 W, 5-min check 229 W, mean slope 0,58 K/min, levelling ≈81 °C; s2 181 kPa → 117,0 °C, 0,127 kg, 3,15 %, 43 g, 73 l steam; s3 248,15 kPa, 10,32 cm³, 14,7 l, 725 l, 36,3 min, 89 min at the surface, 37 °C/6 °C volume ratio 1,11.
- answers.py implements the same models; tasks.json keys agree; every part's points equal its criteria (15 + 15 + 15).
- s3 a tolerance 0,03 (relative): the key 10,3 accepts answers.py 10,32 and the solution's two-figure answer 10 cm³ (|10 − 10,3| = 0,30 ≤ 0,309); not a long-check unit, so no field depends on it.
- s3 d: the descent-time bullet now says the time at 15,0 m is shorter than calculated (air is used on the way down), with the whole dive possibly longer: correct direction. The temperature bullet (tank at water temperature, consumption at 37 °C → about 10 % longer) is consistent with c's stated assumption.
- Models and their conditions stated in the tasks: total pressure under the valve (air expelled), potatoes already at cooker temperature, bubble at water temperature, lung air at body temperature, same temperature in tank and lungs.
- Diving safety sentence in the guardrail wording; pressure cooker opened only after the pressure has dropped.
- Rounding reasons right (graph readings two figures, 6,0 l and 4,0 cm³ two figures, 20 l/min two figures; 3 % one figure with the stated bias).
- Hyväksytään myös: r at 117 °C, a-part read 116–118 °C carried into d; b's accepted range 220–250 W covers the 5–10 min secants (223–229 W).
- Scope: FY3 only (Q = cmΔT, Q = rm, η, pV = nRT, p = p0 + ρgh); no FY4 physics. Data source notes honest (s1 model-generated, s2 table values).
- Content hash at the start and at the end: 87c075867f6db72b.

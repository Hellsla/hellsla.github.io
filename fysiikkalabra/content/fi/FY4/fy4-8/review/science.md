VERDICT: PASS
CONTENT-HASH: ccf3e5b53278619f

## Blocking

## Polish
- inquiry.json:333 — "9,19 kJ, mikä on täsmälleen 200 N · 45,9 m": the rounded factors give 9,18 kJ (unrounded path 45,94 m) — drop "täsmälleen" or say "pyöristystarkkuuden rajoissa".

## Checked
- New fourth misconception is right: in the energy principle the work of the weight is already in ΔE_p, so W holds only the other forces. It agrees with the Kaava section, where the W of the work principle covers all forces, and with the summary.
- Work principle derivation (a·Δx = ½(v₂² − v₁²)), signs and the displacement/path distinction are right; cart 36 J, 6,0 m/s.
- Example recomputed: −645,44 J, 9,9 m/s without friction, 41 %, 27 N, weight 314 N.
- Simulation values recomputed from the energy balance, not its integrator: v = 14,0 m/s; 100 N gives −4,74 kJ; 200 N gives h₂ = 7,66 m, s = 45,9 m, −9,19 kJ.
- Transfer 4,852 m/s, check 14,69 m/s, box 4,2 m/s (wrong 6,4; frictionless 5,4), and the mistake values.
- Each choice has one correct option; the feedback is right, including the longer, gentler curved ramp (21,4 m against 14,1 m).
- Simulation code: a = −g·dy/du − F/m, W = −Fs computed separately from ΔE_mek; its assumptions are stated; each experiment locks everything except its varied parameter.
- Figures opened: valley (equal bar sums), work signs (F, F_μ and N directions), energy bars (loss = |W|), simulation at 1280 px.

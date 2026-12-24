VERDICT: PASS
CONTENT-HASH: 0db112225106a440

## Blocking

## Polish
- assets/sims/fy7/fy7-5/sim.js:37, 48 — in "liikuta itse" the frame in which the coil crosses a field edge takes e from the side it ends on, so that one point differs from the slope of Φ (drag test: e = 0 while Φ rose 1,97 → 2,00 mWb; −41,8 mV where the mean slope gives −30 mV). It lasts one frame and never shows a voltage at constant flux. — Record e = −N(Φ_new − Φ_old) : dt, or leave it.
- inquiry.json:104, `model` — "jännite lasketaan vauhdistasi": the coil follows the pointer with a short delay, and e comes from the coil's speed. — "jännite lasketaan käämin todellisesta vauhdista".
- inquiry.json:103, `howto` — in "liikuta itse" the slider "Käämin vauhti" sets only the arrow-key speed. — Say so.
- inquiry.json:94, ennuste-vauhti, third option — "jännite kasvaa arvosta −20,0 mV arvoon −40,0 mV": the signed value falls. — "jännitteen suuruus kasvaa".
- inquiry.json:197, johtopaatos, criterion 3 — at 0,15 m/s the recorded values give −30,0 · 0,67 = −20,1 mV·s. — "likimain sama".

## Checked
- Round 1 blocker resolved: mouse drag to x = 0,05 m, then held (B = 0,20 T, N = 10): Φ settles at 1,00 mWb and e falls to 0 together with it; no voltage over a flat Φ(t).
- Frame by frame in the browser (four drags: in, inside, out, back), e equals −NΔΦ/Δt within 0,1 mV except in the edge-crossing frames.
- ∫e dt against −NΔΦ in those drags: −10,4/−10,0; −9,7/−10,0; 19,3/20,0; −18,4/−20,0 mV·s; the rest is the edge frames.
- Signs right in both directions and at both edges; e = 0 after release and wholly inside; speed limit 0,5 m/s holds.
- Test expectation 40,0 mV is right: N B l v = 10 · 0,20 · 0,10 · 0,20 V; 38,6 mV was the old filter's lag. The tolerance (0,02) is unchanged, so the assertion is not loosened.
- Constant-speed run and its results do not use the changed code; koe-1 and koe-2 still isolate v and N, and a locked control forces that run.
- All lesson, inquiry and exit-ticket numbers recomputed with own formulas: they match.
- Lesson text, options, model answers and conditions of Φ = BA and e = vBl: no error found; scope within FY7.

VERDICT: PASS
CONTENT-HASH: 9421b218a33bc98c

## Blocking

## Polish
- assets/sims/fy2/fy2-2/sim.js:114 — the buttons use `Math.round(L) ± 1`, so the first press after choosing an object is not one power of ten. From litra bensiiniä (the start view) ▲ moves the centre 7,5 → 9 and ▼ 7,5 → 7; from puhelimen akku ▲ moves 4,7 → 6. inquiry.json:104 says "yksi painallus on yksi kymmenpotenssi" and the button says "10 kertaa enemmän". The rung labels and all recorded energies stay right — use `setL(L + 1)` and `setL(L - 1)`, and update the assertion that expects 9 (8,5).
- lesson.md:72 — "Kun kahden energian kertaluku on hyvin erilainen, vertailuun riittää yksi jakolasku" is followed by 32 MJ : 10 MJ ≈ 3, which are of nearly the same order, and division works for any pair — drop the condition: "Kahta energiaa verrataan jakolaskulla samassa yksikössä: …".
- inquiry.json:314 — the feedback ends "(lopulta kaikki lämpöenergiaa)", while the correct option says "lähes kokonaan" and the other feedbacks "lähes kaikki" — write "lopulta lähes kaikki".

## Checked
- All lesson and inquiry numbers recomputed with my own formulas: 340, 380, 160, 3,2, 66, 51, 7,3 and 100 agree, as do the listed wrong answers.
- Sunlight on the Earth: 1361 W/m² · πR² · 3600 s = 6,25 · 10²⁰ J against 620 EJ; a thousand years of use = 41 days of sunlight.
- Sim values recomputed for photon, bullet, AA cell, phone, LPG, tank, U-235, OL3, Finland's electricity, tanker and M 9: all agree with the shown rounding.
- Sim run in the browser: all 28 objects give the expected simState; koe-1 gives 10 and 32 MJ, koe-2 620 and 620 EJ.
- The click change: buttons work by click, Enter and Space; the assertion diff only swaps mousedown for click and adds one, so nothing is loosened.
- Figures: Sankey widths fit 200 : 600 : 800; the ladder's dots sit at the right logarithmic positions.
- Every choice item has exactly one correct option; wrong options are wrong and their feedback is right.
- Rounding reasons in the worked example and siirto name the limiting datum correctly.
- Scope: no E_k, E_p, W = Fs, power calculation or chain efficiency; "lämpöenergia" and "siirtyy lämpönä" follow the guardrails.
- Exit ticket and model answers agree with the theory.

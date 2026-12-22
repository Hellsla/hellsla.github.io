VERDICT: PASS
CONTENT-HASH: 8f55126b61de61e8

## Blocking

## Polish
- exit-ticket.json:3: "puoliintumispaksuus on gammasäteilylle 5,5 mm" holds only for Cs-137 at 662 keV. Fix: write "cesium-137:n gammasäteilylle".
- inquiry.json ennuste-1: the feedback calls 9 pulses (alpha, 5 mm Al) background-level against about 4, which is 2,5 σ. Fix (optional): mention random variation at small counts.
- inquiry.json siirto: the task gives 60 keV as the largest photon energy, but d½ = 0,12 mm is the value for 60 keV photons. Fix (optional): "oleta säteily yksienergiseksi".
- sim.js platePx: paper and lead stacks are not to scale against each other. Fix: say so in the model box.

## Checked
- Sim counts recomputed in Node with sim.js's own mulberry32 and seeds. Koe 1: 5/5/550/577. Koe 2: 3/9/4/535. Koe 3: 590/332/175/89/57. These match every quoted number and are plausible against my model means (573, 546, 604/324/174/95/52).
- Net ratios 0,56 and 0,29. d½ estimated from 0 and 10 mm = 5,6 mm, so "hieman yli 5 mm" holds. Each prediction has exactly one correct option, and every distractor's feedback is right.
- My XCOM half-value thicknesses: Pb 5,50, Fe 11,99, Al 34,4, concrete 39,1, water 80,9 mm. Concrete/Pb ≈ 7.
- Worked example: 23,77 → 24 mm, and the 6,25 %/3,1 % check is real. Siirto: 5,57 % → 5,6 %. Mistake values 84,7/94,4/12,0 recomputed.
- Energy figure (log axis) and attenuation figure (to scale): positions recomputed and correct. Tarkistus-2 graph: 400 at 12 mm and 200 at 24 mm.
- Ionisation numbers: 1,6·10⁵ and 1,2·10⁵ ion pairs, about 3,9·10³ per mm, visible light 1,72–3,26 eV, m_α/m_e = 7295.
- Sim model: beta range 1,1 g/cm² ≈ 4,1 mm Al. Its limits are stated. Experiments lock the right parameters, and simState gives `pulssit`. A parameter change resets k, so first counts repeat.
- Photon interactions table, GM mechanism, radon/alpha biology and the sterilisation misconception: all correct.

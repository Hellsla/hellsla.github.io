VERDICT: PASS
CONTENT-HASH: 29c2687434d447ca

## Blocking

## Polish
- lesson.md:63 and lesson.md:250: "absorboi ... vain, jos fotonin energia on täsmälleen jonkin tasoparin erotus" is true only as a necessary condition. A ground-state atom does not absorb 1,89 eV even though that is the gap between levels 3 and 2. The figure, the sim and ennuste-3 all use the atom's own level. Fix: "atomin nykyisen tason ja jonkin ylemmän tason erotus" (same wording in the summary).
- lesson.md:63: "Muun energian fotoni menee atomin ohi": "läpi" would match the figure and the sim.

## Checked
- Recomputed every number in one script with my own model ($E_n=-13{,}6/n^2$, h, c, e as given). Agreement with lesson-answers.py: worked example 1,8889 eV / 3,0260e-19 J / 656,47 nm; Balmer 486,3, 434,2, 410,3, 397,1, 389,0 nm; the gaps 170, 52, 24 nm; series table 91,2–122, 365–656, 821–1876 nm; misconception 1459 nm; pysähdy 5→3 0,967 eV, 1282 nm; 15,0 eV gives 1,4 eV.
- inquiry: kertaus 1,89 and 3,02 eV; koe-2 values 121,6–93,8 nm; 4→1 97 nm; siirto 1,0402 eV, with its mistakes 1,89 and 2,74; tarkistus-2 1282 nm (mistakes 2279 and 821); exit ticket 12,09 eV. Every one is right.
- Exactly one option is correct in kertaus, ennuste-1/2/3, virhe and tarkistus-1. Every distractor's feedback gives the correct reason.
- ennuste-3: 11,0 eV is within 0,03 eV of no level gap ($m\le30$). The 12,10 eV slider value hits 12,089 eV within TOL. 10,20 and 12,10 lie on the slider grid (0,05 eV step). 14,00 eV ionises with $E_\text{k}=0{,}40$ eV.
- Model-box claim: every slider value from 13,20 to 13,55 eV is absorbed from n = 1. Confirmed; 13,00, 13,10 and 13,15 are not absorbed.
- koe-1/2/3: locked mode and na isolate ny or Ef. simState gives dE, lambda, nEnd and Ek at those values; 6→3 gives 1094 nm and 4→3 gives 1876 nm, both inside the IR zone (1000–1900).
- sim.js implements the lesson's model: emission $hf=E_\text{y}-E_\text{a}$; absorption by level match within TOL, otherwise ionisation if $hf\ge -E_\text{a}$ with $E_\text{k}=hf+E_\text{a}$. Its limits are stated in the model box and the note: schematic radii, a shortened 1–2 gap, a tolerance of 0,03 eV, levels up to n = 30.
- Figures:
  - The level diagram is to scale above n = 2 (67,9 px/eV; n = 3…6 within 0,5 px), with the break marked.
  - The spectrum figure's lines sit at 410, 434, 486, 656 nm and the limit at 365 nm on a 1,23 px/nm axis.
  - The Bohr radii read about 1 : 4 : 9 in the capture.
  - The absorption figure's levels are to scale.
- Bohr section: $r_1\approx0{,}053$ nm, radius $\propto n^2$. Limits stated (one-electron systems only, line intensities, no real orbit); the wave-mechanical model keeps the levels. All within the FY8 scope (levels given as data, no Schrödinger equation).
- Model answers in johtopäätös and tarkistus-3 and the exit ticket agree with the theory and the summary.

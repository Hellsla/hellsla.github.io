VERDICT: PASS
CONTENT-HASH: 654af870bbc83a6b

# fy8-16 Maailmankaikkeuden kehitys: science quality audit (fi, round 1, full)

Hashes at start and end: lesson `654af870bbc83a6b` / `654af870bbc83a6b`; exercises `e67d3a96cd21c869` / `e67d3a96cd21c869` (no edits during the audit).

The verdict is a quality-audit judgement. It is not a gate review and the gate reports in `review/` are unchanged.

## Blocking
None.

## Findings

**Major 1 (consistency, B): two different "typical" CMB photons.** `lesson.md`, Kosminen taustasäteily: the text says "tyypillinen aallonpituus on noin $1{,}06\,\text{mm}$". The pysähdy that follows says "$3000\,\text{K}$:n säteilyn tyypillinen fotoni, jonka energia oli noin $0{,}7\,\text{eV}$ … $E \approx 6\cdot10^{-4}\,\text{eV}$". Exercises L1-05 and L2-03 use "tyypillinen" for the photon at 1,06 mm, which gives $1{,}17\cdot10^{-3}\,\text{eV}$ now and $1{,}29\,\text{eV}$ at release.
- Recomputation: $2{,}70\,kT$ at 3000 K = 0,698 eV, which is the *mean* photon energy. The Wien peak wavelength is 966 nm at release and 1,063 mm now, which gives $hc/\lambda$ = 1,28 eV and 1,17·10⁻³ eV.
- The two "typical" values differ by a factor of 1,84. A student who checks the lesson's 6·10⁻⁴ eV against $hc/1{,}06\,\text{mm}$ finds a contradiction.
- Fix: in the pysähdy use the photon at the peak wavelength, "aallonpituus noin $970\,\text{nm}$, energia noin $1{,}3\,\text{eV}$", so it becomes $1{,}2\cdot10^{-3}\,\text{eV}$ now. That matches L1-05, L2-03 and tarkistus-1 ("lähi-infrapunana"). The other option is to say "keskimääräinen energia" in the pysähdy and add a sentence on the difference.

**Minor 2 (consistency).** In `lesson.md`, figure `alkuaineet`, the aria-label says "Huippu on rauta-56:n kohdalla" and the label ${}^{56}\text{Fe}$ marks the peak. The text says "Yksittäisistä nuklideista suurin arvo on nikkeli-62:lla". The plotted values are Fe-56 8,790 MeV and Ni-62 8,795 MeV, both drawn at y = 92,5.
- Fix: aria-label "Huippu on raudan ja nikkelin alueella, noin 8,8 MeV; rauta-56 on merkitty".

**Minor 3 (fact).** In `inquiry.json` siirto, the Järkevyys says "samaa suuruusluokkaa kuin lähimpien suurten galaksijoukkojen, noin $100\,\text{Mpc}$". The nearest large cluster is Virgo at about 17 Mpc. Coma is at about 100 Mpc.
- Fix: "esimerkiksi Coma-galaksijoukko on noin $100\,\text{Mpc}$:n päässä".

**Minor 4 (assessment and data).** In L2-05 the solution says "Silmällä sovitettu suora antaa noin $65$–$72$", but the tolerance is 5 % around 68,45, which accepts 65,0–71,9. A student who reads 72 is marked wrong. The task text also says "Tähtitieteilijä on mitannut", while the solution calls the data "esimerkkiaineisto". L3-04 says "on mitattu" for invented data in the same way.
- Fix: widen the tolerance to 0,06, or quote "noin 65–71" in the solution. Write "Esimerkkiaineisto:" in both task texts.

## Checked
- **Answers.** I recomputed all 19 numeric answers in `answers.py` and `exercises.json` with my own formulas, and all agree. These are L1-01…L1-05 and L1-07, L2-01…L2-06 and L2-09, and L3-01…L3-06.
  - L2-05 least squares: Σdv = 11 439 330 and Σd² = 167 127, which gives 68,45. The largest deviation is 18 % at 28 Mpc and every other point is at most 2,9 %.
  - L3-03: z = 0,03041, 0,03045 and 0,03032, so the line pairing holds.
  - The rounded answers stay inside their tolerances.
- **Figure hubble-t.** Least squares through the origin gives 72,4, and the grid point (250, 18 000) gives 72, which is consistent. Residuals are ±260–560 km/s.
- **Lesson numbers.**
  - Worked example: z = 0,035045, v = 10 506 km/s, H₀ = 70,04.
  - Hubble time: 4,41·10¹⁷ s = 1,40·10¹⁰ a. Etsi virhe: 1,4·10¹³ a, a factor of 1000 as stated. Siirto: 86,0 Mpc, with mistakes at 84,3 and 86 006.
  - Hook: 2,0 % for both lines. CMB: 1100 stretch, Wien peak 1,06 mm. BBN: 25 %. Planck fractions: 4,9 / 26,2 / 68,9 %.
- **Figures.** The `spektri` lines sit at ×1,05 and to scale. In `laajeneminen` the spacings 80 → 120 are 1,5× and the v, 2v, 3v labels are right. The `hubble` points match the simulation's galaxies to within 0,2 px. In `alkuaineet` He-4, Fe-56 and Ni-62 are placed correctly. The `koostumus` bar widths are to scale.
- **Simulation.** It implements v = 70·d + v_pec, z = v/c and λ = λ₀(1+z), and its limits are stated in the model box: invented galaxies, the stretch exaggerated 8×, small z.
  - `simState` gives d, dlam, z and v for koe-1, and leaving H₀ unlocked is correct because the student fits it.
  - The fit is 69,8. The predictions' numbers and the above/below pattern in the solutions are right.
- **Assessment items.** Every multiple-choice item has exactly one correct option, and the distractor feedback is right.
- **Text physics.** Scope (MAOL täsmennys), the v = cz condition, no centre of expansion, recombination, the neutron-capture causality and dark matter/energy as open questions are all correct.

## Scores
- Dimension 1 (physics and mathematical correctness): **4/5**. The answers, figures and model are correct, but the CMB "typical photon" is not consistent.
- Dimension 6, physics of models and uncertainty: **4/5**. The simulation model, the role of peculiar velocities and the fits are sound. The L2-05 tolerance and the invented "measured" data are the weak points.

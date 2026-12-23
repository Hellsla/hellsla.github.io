VERDICT: PASS
CONTENT-HASH: e09d13778089672d

## Blocking
None.

## Polish
- fy1-k1 g (task text, fi-easy only): "Epävarmuusväli on väli, jolle tulos todennäköisesti osuu" is loose. The interval is the result itself, and what it most likely contains is the quantity's true value. This is type B at most. No option or answer changes.
- fy1-k1 b: every option now has a gloss. "sähkövarausten välinen voima" makes the correct option a little easier to spot than in the Finnish exam. Exactly one option is still correct and every distractor is still wrong.
- fy1-k3 c (rubric) and the k3 c solution: "summautuvat eli laskevat yhteen" is a wording slip ("lasketaan yhteen").

## Checked
- I compared the structure with the approved Finnish exam (content/fi/FY1/koe/tasks.json) field by field. Sections, choose rules, max_points 70, every part's points, kind, answers, tolerances, `correct` indices, criteria keys, points and tags are all identical.
- Every LaTeX span (numbers, units, formulas) is identical in each text field of tasks.json and in each of the 48 sections of solutions.md.
- Every added explanation (suuruusluokka, perussuure, ekstrapolointi, karkea virhe, reaktioaika, heilahdus, vakiotermi …) is correct at FY1 level (C). The added sentence in k4 c ("suhteellinen epävarmuus pienenee kymmenesosaan") is right, because T itself is unchanged.
- I recomputed every number with my own formulas and compared it with answers.py. k1 f 16,8 → 17 km/h. k1 j: 0,80; 2,7; 2,0; 7,9 g/cm³ gives A, C, B, D. k1 g: the intervals 1,39–1,45 s and 1,43–1,51 s overlap. k1 h: 1,5 m/s, rest, 2,0 m/s, ends at 2 m. k1 i 4,9 m/s. k2: −0,118 cm/min (least squares −0,117) and 110 min. k3: 643 s and 2057 m; with ±0,2 m/s, 1800 m and 2354 m (Aaro's time 300 s and 392 s). k4: 14,22 s, T = 1,422 s, ΔT = 0,03 s, 11,8 swings. k5: 7,68, 7,11 and 8,35 g/cm³. k6: 9,675 m/s² (1,4 %), 11,6 m/s and 42 km/h (9,81 m/s² also gives 42). k7: 102 ± 2 µm and 784 kg/m³. All agree, and the rounding reasons are unchanged.
- The rubric sums and the alternative methods (Hyväksytään myös) are as in the Finnish exam. The scope stays within FY1 (s = vt, v = gt, ρ = m/V, uncertainty), and no measured data is invented (source notes kept).
- practice.py check: OK. The hash was e09d13778089672d at the start and at the end.

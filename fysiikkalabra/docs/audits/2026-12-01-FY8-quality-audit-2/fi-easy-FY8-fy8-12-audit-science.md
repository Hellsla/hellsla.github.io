VERDICT: PASS
CONTENT-HASH: cf7b1ed5b2d296a8

Quality audit (full, round 1), fi-easy, lesson and exercise set. Hashes at start and end: lesson `cf7b1ed5b2d296a8`, exercises `6559f6723de456c3` (unchanged).

## Blocking

## Polish
- lesson.md:368 — Minor, B: "Siksi todellinen suoja päästää läpi hieman enemmän kuin yhtälö antaa." After several half-value layers of water or concrete, broad-beam build-up for 662 keV is several-fold, not "hieman". Fix: "…enemmän kuin yhtälö antaa, paksuissa vesi- ja betonisuojissa moninkertaisesti."
- lesson.md:163 — Minor, B: "Osa kuluu myös irronneiden elektronien liike-energiaksi." W already includes the ionisations that the secondary electrons cause. Fix: "…niin hitaiden elektronien liike-energiaksi, etteivät ne enää ionisoi."
- lesson.md:381 — Minor, 3 (causality): "Suuremmilla energioilla yleisin on parinmuodostus. Siksi lyijy vaimentaa röntgensäteilyä erityisen hyvin." Here "Siksi" follows the pair-production sentence, but the reason is that photoabsorption dominates in lead up to 0,5 MeV. The split into short sentences makes this worse than the fi source. Fix: move the sentence after "Lyijyssä se on yleisin noin 0,5 MeV:iin asti" and write "Koska lyijyssä valosähköinen absorptio on yleisin röntgenenergioilla, lyijy vaimentaa…".
- inquiry.json:509 (ennuste-1, correct option) — Minor: "alfalähteestä … $9$ … satunnaisvaihtelun rajoissa taustasäteilyn tasoa". This is background with mean 4, and P(N ≥ 9) = 2,1 %, so it is more than twice what the prompt calls background. Fix: "alfalähteen $9$ pulssia on pelkkää taustaa, joka vaihtelee satunnaisesti (keskiarvo $4$)".
- solutions.md:1746 (L1-07) — Minor: "kolme merkitsevää numeroa kuten … taustassa $90$". 90 has two significant figures. Three figures are only defensible because subtraction keeps the absolute precision. Fix: give that reason.
- exercises.json L2-03 / L2-09 / L3-06: the stored values 5.34, 141.4 and 3.978 do not match the rounded answers in the solutions (5,3 mm, 140, 4,0 MeV). The tolerance accepts both. Fix (optional): store the rounded values.

## Checked
- One script (answers.py in my own formulas, plus a hand recomputation) reproduces all 21 numeric answers. L1-09 orders as A 17,7 %, B 11,9 %, E 8,7 %, C 6,25 %, D 3,3 %. L2-06 gives 5,499 mm and L3-04 gives 11,99 mm (c: 79,6 mm). L3-05: R = 16,4 s⁻¹, T = 0,3649, A = 3,0 kBq. L3-07: 67,7 mm rounded up to 68 mm. L3-06's table agrees with XCOM fractions within a few points.
- Lesson: 4762 rounded down to 4,7·10³; 1,6·10⁵ and 1,2·10⁵ ion pairs; the example's 23,77 → 24 mm; siirto 5,568 % (mistakes 84,7 / 94,4 / 12,0); lead at 60 keV gives d½ 0,122 mm. The half-value table from XCOM gives 5,50 / 11,99 / 34,4 / 39,1 / 80,9 mm. Figures `energia`, `vaimeneminen` and `tuntematon` are to scale (pixel check: Al at 25 mm 0,60; Pb points at 5,5 / 11 / 16,5 mm).
- Simulation: lesson-answers.py reproduces 5/550/577, 4/9/535 and 590/332/175/89/57 (nets 586/328/171, ratio 0,29). The beta model, 6,6 cm²/g and 1,1 g/cm² ≈ 4 mm Al, is right for E_max 2,28 MeV. Experiments lock the right keys, and simState gives `pulssit`. The model box states the limits.
- fi-easy against fi: identical number sets in all five text files. Every answer, unit, tolerance, correct flag, initial, locked and vary in inquiry and exercises is the same. The physics is the same, except the photo caption, which in this version drops the dose-rate conversion (this is fine).

## Scores
- Dimension 1 (physics correctness): 5.
- Dimension 6, physics of models and uncertainty: 5.
- Severities: no Critical or Major. Six Minor.

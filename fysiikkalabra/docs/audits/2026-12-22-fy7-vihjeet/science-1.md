VERDICT: PASS

Scope: the added `mistakes` hints of the numeric exercises fy7-1 … fy7-8 (92 tasks, 122 wrong values, each in fi, en and fi-easy). Tasks and solutions were not reviewed.

## Blocking / Major
None.

## Polish
1. **fy7-7-L2-03, value 6.366 (fi, en, fi-easy).** The hint gives the formula as `NBAω`, but ω is not used in the FY7 chapters: the chapter and the solution write `NBA · 2πf`. The physics is right, the symbol is unknown to the student. Proposed:
   - fi: Käytit tehollisarvoa huippuarvona. Kaava NBA · 2πf antaa huippuarvon.
   - en: You used the rms value as the peak value. The formula NBA · 2πf gives the peak value.
   - fi-easy: Käytit tehollisarvoa huippuarvona. Kaava NBA · 2πf antaa huippuarvon.
2. **fy7-6-L2-02, value 0.001 (fi, en, fi-easy).** 0.001 is a current (0.015 V : 15 Ω = 0.001 A), but the hint says "you found the voltage of one turn only". The mistake is identified correctly, the quantity is named wrongly. Proposed:
   - fi: Laskit virran vain yhden kierroksen jännitteestä. Käämissä kierrokset ovat sarjassa.
   - en: You found the current from the voltage of one turn only. The turns of a coil are connected in series.
   - fi-easy: Laskit virran yhden kierroksen jännitteestä. Käämissä kierrokset ovat sarjassa.
3. **fy7-7-L1-01 (1.35), fy7-7-L2-01 (3.6), fy7-7-L2-02 (0.8), fy7-7-L2-03 (56.57) (fi, fi-easy; en for the second term).** The hint says "kierrostaajuus", the chapter "pyörimistaajuus"; "kulmataajuus" / "angular frequency" is not taught in the FY7 lessons. fy7-2-L3-02 (143.6) has the same wording where the task says "kiertotaajuus" / "frequency of revolution". Proposed for the four fy7-7 values:
   - fi: Tarkista tekijä 2π. Pyörimistaajuus f ei yksin riitä: katso huippuarvon kaava.
   - en: Check the factor 2π. The rotation frequency f alone is not enough: look at the formula for the peak value.
   - fi-easy: Tarkista 2π. Pyörimistaajuus f ei yksin riitä. Katso huippuarvon kaava.

   For fy7-2-L3-02:
   - fi: Tarkista tekijä 2π. Kuinka pitkä matka on yksi kierros?
   - en: Check the factor 2π. How long is the path of one revolution?
   - fi-easy: Tarkista 2π. Kuinka pitkä matka on yksi kierros?

## Checked
- One script recomputed all 122 wrong values from the mistake the hint names. 120 agree within 0.1 %. The other two were made from the rounded answer: fy7-4-L2-02 (0.007543, exact 0.0075) and fy7-4-L2-05 (0.008665, exact 0.008678). Both lie well inside the matching tolerance (3 %, `templates/inquiry.js`), so the hint is shown.
- Values with two plausible origins: fy7-3-L2-04 (40) and fy7-7-L2-08 (0.5) have hints that cover both.
- No hint states the correct answer. Apart from the points above, en and fi-easy mean the same as fi.

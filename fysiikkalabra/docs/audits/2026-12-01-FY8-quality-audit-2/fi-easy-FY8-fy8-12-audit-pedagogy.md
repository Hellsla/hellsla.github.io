# Pedagogy audit: fi-easy FY8 fy8-12 "Ionisoiva säteily ja elimistö" (round 1, full)

CONTENT-HASH (start): cf7b1ed5b2d296a8
CONTENT-HASH (end): cf7b1ed5b2d296a8 (`reviews.py hash fy8-12 --lang fi-easy`, unchanged)
Basis: packet-pedagogy.md, captures contact-2 and fig-3-390 (figures legible; other captures not opened), NOTES.md §12. No Critical findings; physics numbers recomputed (below).

## Recomputed, found correct
Example 23,77 mm; siirto 5,57 %, its three mistake values 84,7 / 94,4 / 12,0; L1-01, -03, -04, -05, -07, -09 order; L2-01..06; L3-01, -02, -04 (mean 11,99 mm), -05 (3,0 kBq), -06 (3,978 MeV); L2-09 141,4 and L3-07 67,7 mm from d½ = 12 mm; NIST d½ table (Pb, Fe, Al, concrete, water at 662 keV). Hint, feedback and conclusion numbers (586/328/171) agree with each other and with sim-spec.

## Critical
None.

## Major
1. **Too much and a broken causal link: "Fotonin kolme vuorovaikutusta aineessa"** (lesson.md, last section of Ydinajatus; L3-06). The slot's täsmennys asks for penetration and detection. A table plus energy ranges ("alle noin 0,03 MeV", "0,5–5 MeV", "0,03–25 MeV") is beyond it for a one-hour S2 lesson. The text also says: "Suuremmilla energioilla yleisin on parinmuodostus. Siksi lyijy vaimentaa röntgensäteilyä erityisen hyvin." The reason is the photoelectric effect at low energies, not pair production. Fix: cut the ranges to one sentence per interaction, move the lead-and-X-ray sentence directly after the photoelectric row, or move the section to an optional box.
2. **Selkeä suomi §3: difficult words not explained at first use.** "vaimentaa/vaimeneminen" (first in "mikä vaimentaa gamma- ja neutronisäteilyä tehokkaasti", never glossed), "kantama" (used in the table, defined two paragraphs later), "pienempienergisenä", "ohutikkunaista mittaria", "tuikeilmaisimet", "annosmittarit", "radionuklidin", "aktiivisuudesta" (Säteily elimistössä); in the sim's closed boxes "jarrutussäteilyä", "kuollutta aikaa". Fix, for example: "vaimentaa eli heikentää", "Kantama eli matka, jonka hiukkanen kulkee ennen pysähtymistä", "Sen energia on pienempi" instead of "pienempienergisenä"; drop or gloss the rest.
3. **Exercise levels (exercises.json).** L3-03 is one formula (E = hf) and one division, which is level 1–2, and it repeats L2-08 b). L1-05 needs an eV→J conversion and a rearrangement (level 2). L1-09 needs five fractional-power calculations and a ranking (level 2). L3-07 is the graph reading of L2-09 with a different ratio. Fix: relabel, or make L3-03 reason (for example, how many photons would have to combine, and why that cannot happen) and make L3-07 choose a material from the table of d½ values.

## Minor
4. lesson.md pysahdy 1: "n = 6,0·10⁴ / 12,6 = 4762, ja enintään-arvo pyöristetään alas". 60000/12,6 = 4761,9; rounding down gives 4761, not 4762. Fix: "4761,9, joten alaspäin pyöristettynä 4761, eli noin 4,8·10³" (4,7 was a truncation).
5. inquiry.json: the opening question (why is alpha harmful inside the body) has no activity where the student acts on ionisation density. The sim shows penetration only, and the conclusion's model answer states "ionisoivat koko matkansa" without evidence. Only text and tarkistus-1 follow. Fix: a short optional task using n_i = E/W over the range (alpha 4 cm and beta 3,6 m, as in L3-01).
6. exit-ticket.json: Q2 repeats the "Yleinen virhekäsitys" box, and no question tests attenuation (the lesson's quantitative core). The sentence "Gammasäteily voi silti olla vaarallista, vaikka radioaktiivista ainetta ei joutuisi iholle" has a wrong "vaikka". Fix: swap Q2 for "kaksi 5,5 mm:n lyijylevyä: kuinka suuri osa läpäisee?", and write "…ilman että ainetta joutuu iholle tai elimistöön".
7. lesson.md: the μ and e^(−μd) paragraph (ln derivation) is never practised in any task or check; for S2 it adds load. Fix: closed box or removal.
8. lesson.md, GM paragraph "Säteilylajia voi arvioida esteiden avulla…" (79 words) holds six ideas (inference, limits, gamma efficiency, scintillators, dosimeters, school safety). Split it into three paragraphs with a short heading each.
9. inquiry.json ennuste-1 feedback: alpha behind aluminium is 9 pulses against background 4, called "satunnaisvaihtelun rajoissa" (about 2,5 σ). Reword to "vain vähän taustaa enemmän".
10. exercises.json L2-08: four parts (a–d) and a 5G/ionisation comparison in one level-2 task; the b) sentence "Ensimmäinen on… Toinen on…" is clumsy for S2. Fix: split, or move to level 3.
11. solutions.md: L1-05 Sijoitus has blank lines inside `$$…$$` (render not checked), and L1-09's **Periaate/Mallivastaus** lack blank lines between blocks; check the render.
12. lesson.md photo caption (hfir): the Cherenkov explanation is off-topic and jargon-heavy for S2; keep "Paksu vesi vaimentaa säteilyä." only. "Geigerin ja Müllerin putki" in alt/hook vs glossary "Geiger–Müller-putki": unify.

## Scores (1–5)
- Dim 2, learning path and activities: 4. Two refutable predictions, three experiments that fit, feedback that repairs; ionisation density never investigated (4–6).
- Dim 3, lesson form and figures: 4. Figures legible with data-bearing alt text; staged example is complete (7 stages); one section overloaded (1).
- Dim 4, exercises, solutions, exit ticket: 3. Numbers correct and solutions complete; level inflation (3), exit ticket misses attenuation (6), L2-08 heavy.
- Dim 5, Finnish / Selkeä suomi: 3. Many explanations ("eli …") are good, but undefined words and compounds remain (2); the key_concepts are fine.
- Dim 6, phone and layout: 4. Captures seen show no clipping; only contact-2 and fig-3 opened, not all widths.

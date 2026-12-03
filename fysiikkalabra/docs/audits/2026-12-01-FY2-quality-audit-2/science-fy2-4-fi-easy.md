VERDICT: PASS
CONTENT-HASH: ac2fc92bc145fc67
EXERCISES-HASH: 1cbb64c4124fa188

Audit (full), science reviewer, fy2-4 *Hyötysuhde* (Selkeä suomi): the lesson, inquiry, simulation and exercise set. Every number was recomputed by my own script (/tmp/claude-0/audit/fy24.py fi-easy). All 23 exercise answers, units and tolerances agree with answers.py, and the lesson and inquiry numbers agree with lesson-answers.py. The physics is the same as in the Finnish and English versions: the clearer language changes no claim, condition or number. The packet says check_lesson.py had not been run for this language.

## Blocking
(none: no Critical or Major finding)

## Polish
- [Minor] lesson.md:165: "Hehkulampusta lähtevä energia on yhteensä yhtä suuri kuin siihen tuleva energia: $3\,\text{W}$ valoa ja $57\,\text{W}$ lämpöä on yhteensä $60\,\text{W}$". The same appears in inquiry.json:442 ("Energiaa ei katoa: 3 W + 57 W = 60 W"). Both call a sum of powers "energia". Suggested fix: "Lampusta lähtevä teho on yhtä suuri kuin siihen tuleva teho", or "joka sekunti 3 J valoa ja 57 J lämpöä".
- [Minor] exercises/solutions.md:219 (L3-04): "Samankokoisten autojen hyötyenergiat ovat lähes yhtä suuret … koska molempien on ajettava sama matka". The task never says the cars are of the same size. Add it to the task, or justify the claim another way.
- [Minor] exercises/solutions.md:113 (L3-02): "$2083\,\text{s}$ eli noin $2{,}1 \cdot 10^{3}\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa". The answer is given first with four figures. Lead with 2,1 · 10³ s.
- [Minor] exercises/solutions.md:49 (L1-05): "Suurin osa paneelin energiasta muuttuu lämmöksi". The simulation model box says part of the light is reflected. Suggested fix: "muuttuu lämmöksi tai heijastuu pois".

## Checked
- Lesson: the Sankey figures (100 → 5 + 95 J; 60 W / 10 W for 3 W) are on the scale their descriptions claim. The kettle example gives 36 kJ with the right sig-fig reasoning. The efficiency bound, the heater at almost 100 %, the purpose-dependent definition of useful, and the constant-power condition on η = P_a/P_o all agree with the glossary and the guardrails (FY2 may use "lämmöksi").
- Inquiry: retrieval 1800 J; koe-1 75 % (mistakes 25 and 0,75); koe-2 5 % at 10 s and 20 s; johtopäätös 400/20 and 800/40 J; transfer 250 W (1250 and 15 000 W); check 80 % (20 and 125 %); Etsi virhe 30 % and (2,4 + 5,6)/8,0 = 100 %. Each choice item has exactly one correct option, and the feedback is physically right.
- Simulation (shared with fi and en): the model, the simState keys Eo, Ea and Eh, and the locked device and P_o all fit both experiments. The model box says the values are model values and the efficiency is an input.
- Exercises: L1-09 uses H = 40,6 MJ/kg (MAFY, verified in docs/mafy-arvot.tsv), giving 78,8 %. The grid figure (8 squares, 2 + 6) gives 25 % and 180 J. L2-05 gives 4,3; L2-06 79 % (the row mean 79,4 % is within tolerance). L3-04 gives 3,14 and 15,3 / 13,3 / 40 kWh. L3-05 gives 30 %, 6,89 kWh and 1,38 €.
- Each task states the conditions its model needs ("käy tasaisesti", "tasaisella teholla", "vain autojen oma energiankäyttö").
- The hash was the same at the start and the end.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 4 | All numbers right, conditions stated; energy/power wording slips |
| 4 Exercise quality (physics) | 4 | Correct and complete; one unstated premise in a model answer |
| 6 Experimental reasoning (physics) | 4 | Model values and example data labelled; the limits of the sim are stated |

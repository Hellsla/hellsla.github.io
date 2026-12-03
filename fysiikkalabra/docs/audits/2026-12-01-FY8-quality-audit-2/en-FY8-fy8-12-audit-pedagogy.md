VERDICT: PASS
CONTENT-HASH: 09416bd473bec29b (start) / 09416bd473bec29b (end, unchanged)

Quality audit, pedagogy role, fy8-12 (en), full: lesson and exercise set. Not a gate review. I judged from the packet alone. It carried no figure captures, so figure legibility is not judged. I recomputed the numbers I cite.

## Blocking
None.

## Findings

### Major
1. `exercises/solutions.md`, fy8-12-L2-09 and fy8-12-L3-07: decimal commas in the English text. Quoted: "$\left(\tfrac{1}{2}\right)^{2{,}5}$", "$0{,}17678$", "$141{,}42\,\text{pulses/min}$", "$3{,}9120$", "$67{,}73$". Every other English solution uses a decimal point (CLAUDE.md). The answer line also says "$140\,\text{pulses/min}$ ($141{,}4$ is accepted too)", while `exercises.json` has answer 141.4. Fix: use points throughout, and state 141 or 140 with one stated precision.
2. `exercises.json` fy8-12-L3-03 (level 3): "How many times greater is the ionisation energy than the energy of one photon of this radiation?" is one hf calculation plus a ratio. That is level 1 by the rubric. It repeats L1-05 and L2-08 part b (E = hf). Fix: demote it to level 2, or turn it into reasoning, for example "why does a 100 W microwave still not ionise, and what does it do instead?".
3. `exercises.json` fy8-12-L2-08: a four-part task (name the claim, compute, describe a measurement, classify the claim) sits at level 2, but only part b is checked by the box (14 µeV). Parts a, c and d are open-ended with long model answers. Fix: make it a level 3 aineistotehtävä, or add a rubric or self-check for a, c and d. The text also mixes "ionizing/ionize" (US) with "ionising" elsewhere.

### Minor
4. Narrow variety. "d½ from net counts" is repeated in L2-03, L2-06, L3-02 and L3-04. The same figure `fy8-12/tuntematon` serves L2-09, L3-07 and check 2, and it is a half-value-thickness reading each time. No exercise tests the GM avalanche, background statistics beyond L2-05, or the neutron barrier. Fix: replace L2-03 or L3-04's repeat with a new context; add a short GM or detection concept item.
5. `inquiry.json` ennuste-2 versus koe-3. The prompt says "a layer whose thickness is the half-value thickness", but the sim only offers 1 mm plates, so students measure 5 and 10 mm. They see 0.29, not 0.25 (recomputed: (1/2)^(10/5.5) = 0.283). The correct-option feedback explains this, but the experiment cannot confirm "a quarter" cleanly. Fix: word the prediction as "two layers each letting through about half" or add a 5.5 mm step.
6. Scope. The attenuation coefficient μ and `e^{-μd}` appear in the theory and summary but are used by no task. The pair production and Compton table is used only in L3-06. Beyond the slot's goals ("no more"), this adds load to an hour's lesson (6 key-idea subsections, 3 formula subsections, 2 predictions, 3 experiments). Fix: move μ to a closed box or drop it; keep the interactions table to one sentence per row.
7. Colon as the division sign in English text: "$5.49 \cdot 10^{6}\,\text{eV} : 34\,\text{eV}$", "${I : I_0} = 5.0\,\% = 0.050$", "$\ln (I_0 : I)$". Readers of English read a colon as a ratio, not a quotient. Fix: use a fraction or "÷".
8. Exit ticket tests ionisation energy (hf) and the sterilisation misconception, but not the opening question (why alpha is dangerous inside the body) or attenuation. Check 1 covers the alpha question, so the gap is small. Question 2's model answer is about 100 words. Fix: shorten the answer, or replace Q1 with the alpha-inside item.
9. Prediction 1: the "None, because metal stops all radiation" distractor is weak. The tested misconception ("metal stops everything") is real, but the stem already shows gamma passing in a lead-apron context. Fix: use the more plausible "Gamma is stopped most because it is the most energetic".
10. L1-02 repeats the lesson's own paragraph example (Am-241 alpha, 5.49 MeV, W = 34 eV, 1.6·10⁵ ion pairs). Fix: change the energy or the particle.
11. Lesson text: lead's Compton range "about 0.5–5 MeV", while the L3-06 table has Compton and pair production tied at 47 % each at 5 MeV. Fix: say "up to about 5 MeV".

## Checked
- Recomputed: L1-01 18.9 %, L1-04 7.7 %, L1-05 98.4 nm, L2-02 0.81 %, L2-03 5.34 mm, L3-01 482, L3-02 35 mm, L3-03 1.24·10⁶, L3-04 12.0 mm (79.6 mm for 1 %), L3-05 3.0 kBq, L3-07 67.7 → 68 mm, L2-05 4.5 %, L2-08 14.5 µeV, L1-09 order A, B, E, C, D, worked example 23.8 mm, siirto 5.6 %. All match the stated answers.
- The worked example has 7 stages, one step each, with a reasonableness check. The solution to the 4 half-value-thickness question is followed step by step.
- The hook question is answered in the lesson (alpha dense ionisation, then internal exposure), and it was not given away before the student commits.
- Predictions can be refuted by the sim (4, 9, 535 pulses; 586, 328, 171 net). Wrong-option feedback names the misconception. Controls are locked, and the varied parameter has min 3.
- The conclusion criteria are observable. Check 3 is optional with a model answer. Check 1's distractors are misconception-based.
- Sim text sits in howto, model and calc, with model values stated as such.

## Scores
- 2 Conceptual clarity: 4. Causal chain (charge/mass, dense ionisation, range, internal danger) is clear, and the nuance that risk is not ranked by type alone is included. Costs: μ and interactions overload; colon notation.
- 3 Pedagogical effectiveness: 4. Inquiry fits the topic, with a noisy count the student can act on. The ennuste-2 versus 5 mm mismatch and the weak distractor are minor.
- 4 Exercise quality and variety: 3. 25 exercises, good feedback and solutions, but a level mismatch (L3-03), repetition of d½ from counts, and the L2-08 structure.
- 5 YO readiness: 4. Includes data analysis, half-value-thickness estimation, uncertainty, and a source-based task. The exit ticket does not test the opening question.
- 6 Experimental reasoning and data analysis: 5. Background subtraction, √N, net counts, and noisy-sim reasoning appear in the experiments and L2-05, L2-06 and L3-04.

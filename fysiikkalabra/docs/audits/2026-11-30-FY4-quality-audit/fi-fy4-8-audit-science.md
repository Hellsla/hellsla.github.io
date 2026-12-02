VERDICT: PASS
CONTENT-HASH: e7f000af1ffe1be5

## Blocking

## Polish
- inquiry.json:122: pred-3's distractor feedback says "Pidempi rinne on myös loivempi, joten kiihtyvyys on pienempi". In the sim, the 21 m arc released from 10 m starts at 58°, so it is steeper than the 45° ramp at first and gentler only on average and lower down. The feedback can be checked against the picture and found wrong. (Minor, C bordering on B.) Fix: "Pidempi rinne on keskimäärin loivempi …", or drop the clause and keep the work argument.
- lesson.md:130: "Jos seuraava mäki olisi yhtä korkea kuin ensimmäinen, juna ei pääsisi sen huipulle" leaves out the speed the train has when the lift releases it at the crest. The claim holds because the resistive work over the track is larger than that kinetic energy, and the text does not say so. (Minor.) Fix: add "koska vastusvoimien työ on suurempi kuin junan liike-energia huipulla", or write "ei yleensä pääsisi".

## Checked
- I recomputed every number in one script with my own formulas, not with lesson-answers.py's integrator: worked example (924,16 J; 1569,6 J; −645 J ≈ −6,5·10² J; 9,90 m/s; 41 %; 26,9 N against 314 N); cart (36 J, 6,0 m/s); Etsi virhe (73,6 J, 4,17, 6,44 and 5,42 m/s); siirto (4,852 m/s and its three mistake values); check-2 (14,69 m/s and its mistake values, 53 km/h); hook (101 km/h). All match.
- Sim: I solved the energy balance m·g·h1 − F·s = m·g·h2 with the arc lengths. This gives h2 = 7,66 m, s = 45,9 m and ΔE = −9,19 kJ at 200 N, and −4,74 kJ at 100 N. It also gives v_pohja = 14,0 m/s for every mass and for both tracks, and 39,2 → 30,1 kJ. The RK4 integration in sim.js agrees to about 1e-5.
- sim.js models the lesson's own case: a = −g·dy/du − F/m, the normal force does no work, and ΔE_mek = W is an output, not an input. The model box states its limits (point mass, the rounded joint, F constant and always against the motion).
- Each experiment's initial values and locked parameters isolate the parameter it varies (m, F, rata). simState gives vpohja, h2, s and dEm at those settings.
- Each choice item has exactly one correct option, and every distractor's feedback gives the right reason.
- Theory: the derivation of work and kinetic energy has its conditions stated (constant net force, signed velocities, displacement versus path). W_G = −ΔE_p leads to the energy principle with W_muut. Conservative and non-conservative forces are told apart correctly. The text says "sisäenergiaksi" (never "lämmöksi"), and total energy is conserved.
- The "palkit" figure is drawn to scale (160 − 64 = 96 px), and the |W| bracket matches. The "laakso" bars match the caption (labelled not to scale). The "tyo" signs are right.
- The model answers of johtopaatos and check-3 and the exit ticket agree with the theory.
- Scope: within FY4's content on conserving mechanical energy and the energy principle.

## Scores
- 1 Physics and mathematical correctness: **4**. Every number is reproduced and every model's conditions are stated. Two minor imprecisions remain, neither leaving a wrong picture.
- 6 Experimental reasoning (physics of models): **5**. The values are called model values and the sim's assumptions are stated. Each experiment isolates its variable, and the energy principle comes out of the simulation as a result rather than being built in.
- Findings: both Polish items are Minor. There is no A or B finding.

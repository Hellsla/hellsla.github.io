VERDICT: FAIL
CONTENT-HASH: 69dcf0d24c1119a8

## Blocking
- lesson.md:100 (He–Ne photo caption) — A, wrong cause: "Putken päissä on peilit, jotka vahvistavat valoa." Mirrors do not amplify light; the excited gas does, by stimulated emission, and the mirrors send the light through it again and again (so the chapter's own section "Peilit tekevät valosta säteen") — "Putken päissä on peilit. Ne heijastavat valoa edestakaisin kaasun läpi, ja valo vahvistuu kaasussa." The Finnish and English captions say the same.

## Polish
- lesson.md, Populaatioinversio — "Lämpimässäkin aineessa alemmalla tasolla on aina enemmän atomeja" holds in thermal equilibrium — add "lämpötasapainossa".
- lesson.md, Kvanttirakenteiden sovelluksia — "kaivon paksuus valitsee aallonpituuden": the material matters too — "säätää aallonpituutta".
- The prediction figures label the beam's power $P_\text{L}$, the simulation $P_\text{ulos}$ — use one symbol.

## Checked
- Hash the same at start and end; all numbers recomputed with own formulas.
- Photon energies and rates: 405, 532, 650 nm, worked example 3,18·10¹⁵ 1/s, quantum dots 2,58–2,00 eV, bulk CdSe 713 nm.
- Simulation model in sim.js: rate equations integrated separately below threshold (33,3 and 50,0 %), two levels 33,3, 40,0 and 45,5 %; above threshold 12,5, 35, 80, 125 and 170 mW, threshold 1,22 W. It agrees with lesson, feedback and conclusion. The code was read, not run; captures viewed.
- The curve is drawn only as far as the student has pumped, so it does not give prediction 1 away.
- Experiments 1–3 lock medium and mirrors and vary only the pump power; the measured keys are in simState.
- Transfer 96,3 W, rounded up to 97 W as a least value; both mistake values right.
- Check 2: 532,19 nm, mistakes 397 and 228 nm.
- One correct option in every choice task; distractors and feedback right.
- Figures viewed: three processes, inversion, cavity, dots, rate graph.

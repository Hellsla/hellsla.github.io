VERDICT: PASS
CONTENT-HASH: a762564c544f5387

## Blocking
(none)

## Polish
1. inquiry.json, epavarmuus, option "Noin 2 s eli satakertainen" — feedback says "Epävarmuus ei kasva, kun mitataan vähemmän jaksoja", but the correct option says one-period uncertainty is ten times larger; the two contradict each other. Fix: "Ajanoton epävarmuus on noin 0,2 s, ei 2 s. Se ei kasva sataakertaiseksi, vaan on kymmenkertainen kymmenen jakson mittaukseen verrattuna." (Major)
2. inquiry.json, epavarmuus, option "Sama 0,02 s" — the prompt never gives 0,02 s as the ten-period result, so the option is not interpretable before the student has done the task in "mittaus"; state "kymmenen jakson mittauksen epävarmuus oli 0,02 s" in the prompt. (Minor)
3. inquiry.json, workload — four required experiments (each min 2 runs), two predictions, a conclusion, an example, measurement, uncertainty, transfer, exercises, three checks and an exit ticket, covering springs, pendulum, energy and uncertainty, is more than one hour for an S2 student. The core path could drop koe-2/koe-4 to one shared table or move the uncertainty items to optional. (Major)
4. inquiry.json, energy — E = ½kA² is a slot goal, but the only check on it (tarkistus-3) is optional and k is never varied in any experiment; the "jäykempi jousi" claim is checked only in the exit ticket. Make tarkistus-3 core or add a k run to koe-2. (Minor)
5. lesson.md:134 and 157 — the Foucault photo sits after the spring x(t) graph, before the pendulum is introduced; the circle-shadow derivation ("Varjon kiihtyvyys on ... komponentti", "Merkitään kertoimet yhtä suuriksi") skips why the two expressions describe the same motion. Move the photo to the pendulum section; add one sentence of reason. (Minor)
S2 language (Minor): "verrannollinen" (l.109), "kumoaa/kumoavat" (l.160, prediction feedback), "supistuu pois", "likimain" and "jakautuu" are used without the first-time explanation that NOTES.md §12.3 asks for; add "eli ..." inside the sentence.

## Checked
- Path from fy5-8 to the slot's goals is followable; opening question is answered only in optional "pohdi" (acceptable).
- Predictions 1 and 2 are refutable by koe-1 and koe-3; locked and varied parameters are right; option feedback repairs the misconception; model values (0,993 s, 2,010 s, T:T0 table) are consistent.
- Worked example has seven stages, one step each, the check is sound.
- Numeric tasks: mistake values match real errors (mittaus, siirto, tarkistus-2); hints are progressive.
- Figures and captures were not available to this packet ("none yet"); figure legibility and phone layout not judged.
- Exit ticket tests the two core ideas (k dependence, extremes).

## Scores
- 2 Learning design: 4. Good predict-test-explain cycle; workload and thin energy coverage hold it back.
- 3 Lesson form: 4. Staged example, little text per paragraph; the photo is misplaced.
- 4 Tasks and feedback: 4. Strong repairing feedback; one contradictory feedback item.
- 5 Finnish: 3. Natural, but several unexplained S2 words.
- 6 Phone usability: not evaluated (no captures); no evidence of defects.

VERDICT: PASS
CONTENT-HASH: 90489ec2f89b07cc

## Blocking
(none)

## Polish
- inquiry.json tarkistus-2 — the Laskutehtävä asks the transition 5 -> 3 with answer 1280 nm, identical to the Pysähdy in the Kaava section (answer shown in the theory just before), so the check tests recall, not the method — change the check to another transition, e.g. 6 -> 3 (about 1094 nm), and update answer, hints, mistakes, solution.
- inquiry.json johtopaatos — the model answer uses data of the optional koe-2 (ultraviolet, below 122 nm) though the explain waits only for koe-1 and koe-3; a student who skipped koe-2 cannot meet criterion 1 from own data — either add koe-2 to `after` or phrase that sentence as "if you ran koe-2".
- ennuste-3 prompt — it states 10,2 eV and 12,1 eV before the student predicts, so 11,0 eV between them nearly gives the answer away; consider giving only the ionisation energy and leaving the student to compute the first levels.

## Checked
- Path: prerequisites (hf = hc/lambda, line spectrum) -> levels -> transition photon -> series/absorption -> Bohr as a historical step; the opening question (four lines, can they be computed) is answered by the formula and the Balmer series; matches the slot's goals only.
- Predictions (1 core, ennuste-3 core) each have an experiment that can refute them (koe-1 values 656/486/434/410 nm; koe-3 energies 10,20/11,00/12,10/14,00 eV); each wrong option's feedback repairs its misconception.
- Sim at 390 and 1280 px: Bohr picture, level diagram and spectrum strip with readout; controls understandable; text sits behind Käyttöohje, Mallin oletukset, Laskennan selitys; levels 1-2 gap marked as shortened.
- Hc = 1240 eV nm: derived in the Kaava section before its first use (Pysähdy), by substitution with the stated 1 eV; the staged example still goes through joules, consistent.
- Worked example: seven stages, one step each; solutions follow the 7-step form; transfer task (ionisation from n = 4) has three hints and two real mistake values.
- Exit ticket tests the core idea (differences of levels, series regions); explain criteria are observable and match the questions.
- Workload: 2 core predictions/experiments, the rest optional; one lesson.
- Language:  terms from glossary, case after number+unit fine.

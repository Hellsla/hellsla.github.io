# Science audit: fi FY8 fy8-2 (lesson and exercises), hash 581116e16614012c, round 1

The content hash was 581116e16614012c at the start and at the end. Nothing is Critical or Major. Every number checks out. I recomputed them with CODATA constants in one script, separately from the lesson's own constants.

## Critical
(none)

## Major
(none)

## Minor
- **[Minor, B, fix C] lesson.md:14 "Kun jatkuvan spektrin valo kulkee kaasun läpi, spektriin jää tummia viivoja."** The theory never states that the gas must be cooler than the source. Several places depend on that condition:
  - the `spectra` figure labels its absorption row "(kuuma kaasu)";
  - the sim's absorption mode with $n_\text{a}>1$ says "kuuma kaasu";
  - L1-06's correct option and L2-06's solution say "viileämmän kaasun".

  A student can conclude that any hot gas in front of a lamp gives dark lines. The visual audit asked whether a four-line absorption spectrum is right for cold hydrogen. The physics is right: the figure shows hot gas, and cold hydrogen absorbs only UV (ennuste-2). What is missing is the condition.
  Fix: in the theory sentence, write "…kulkee lähdettä viileämmän kaasun läpi…". In the figure label, write "(kuuma kaasu, lähdettä viileämpi)" or "(Auringon kaasukehä)".
- **[Minor, A, fix C] lesson.md:106 "luovuttaa osan energiasta pienin askelin lämpönä molekyylin värähtelyihin".** Energy that goes into the molecule's own vibrations is internal energy, not heat. It becomes heat only when it passes to the surroundings (P1, guardrail "heat is energy in transfer"). The summary (l. 250) and the exit ticket say this correctly.
  Fix: "…luovuttaa osan energiasta molekyylin värähtelyjen energiaksi eli sisäenergiaksi, joka siirtyy lämpönä ympäristöön…".
- **[Minor, A, fix C] inquiry.json:342 `siirto` solution, Periaate: "…lähetetyn fotonin energian ja lämmön summa".** The task asks for $E_\text{sis}$ (sisäenergia), and the Kaava step uses $E_\text{sis}$. The Periaate step calls the same quantity "lämpö", so the solution contradicts its own task.
  Fix: "…lähetetyn fotonin energian ja sisäenergiaksi muuttuvan energian summa".
- **[Minor, B, fix C] inquiry.json `ennuste-2`/`koe-2` and the sim's absorption mode.** These show a lamp's white light losing 94–122 nm through hydrogen. Air and glass absorb UV below about 200 nm, so this is not a bench experiment. The wording "valkoista valoa, jossa on myös ultraviolettia" leaves that picture.
  Fix: add one clause to the `model` box: "näin lyhytaaltoinen UV etenee vain tyhjiössä; ilma ja lasi absorboivat sen".
- **[Minor, A, fix T] glossary.json `fluoresenssi`: "Osa absorboidun fotonin energiasta muuttuu lämmöksi".** This breaks P1 (FY3–FY9). The lesson's own summary already says "sisäenergiaksi". The file is shared.
  Fix: "…muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön…".

## Checked (all correct)
- **All 20 exercise answers.** I recomputed them independently. The largest deviation is 0.37 % (L2-03), well inside every tolerance. L2-07: the least-squares line is $k=12{,}01\,\text{nm/mm}$, $b=299{,}65\,\text{nm}$, largest residual 0.76 nm, as the solution states. L3-04: the levels are 1.10/2.40/3.90 eV, and only the stated condition rules out the mirror system. L3-06: 0.791 eV. The real Hg lines 404.66 nm and 546.07 nm from 7³S₁ give 0.793 eV, which agrees.
- **L2-08.** The lines are at 496, 413 and 282 nm; the 4→2 line is at 653 nm. The figures `pick-*` and `lamp-spectrum` place their lines correctly on the 380–720 axis.
- **inquiry.json.** Checked:
  - the Balmer lines 656.4/486.2/434.1/410.2 nm with gaps of 170/52/24 nm;
  - the Lyman lines 121.6–93.8 nm;
  - the retrieval item (kertaus): 1.91 and 3.02 eV;
  - siirto: 0.722 eV, with the mistake values 9.92, 3.06, 2.34 and −0.722 eV;
  - tarkistus-2: 2.27 eV, with the mistake values 3.64 and 0.44;
  - Etsi virhe: 1.05·10⁻²⁵ m, against the correct 656 nm.

  Each item has exactly one correct option, and every distractor's feedback is correct.
- **Worked example.** 1.9375 eV, rounded to 1.94 eV; the symbolic form comes before the numbers. The reasonableness check (Hα 1.89 eV) holds.
- **The three Pysähdy questions** are correct: 1.90/2.48/3.40 eV, the ionisation check, and the factor of 2.
- **Fluorescence figure** (3.40 and 2.38 eV) and **levels figure** (the labels are on a 22 px/eV scale, and the 7→2 line is at 397 nm) are correct.
- **Greenhouse box.** CO₂ at 15 µm gives 0.083 eV, and the stated 0.08–0.5 eV range holds.
- **Simulation.** It uses $E_n=-13{,}6/n^2$, the same constants as the lesson, and the 750 nm boundary. `simState` gives `dE` and `lam` at the locked settings of koe-1 and koe-2, and `syncNy` stops an invalid transition from being set. The `model` box states its limits (brightness not modelled, one atom at a time).
- **Scope.** Everything stays within FY8 (energy quantisation, the experimental contents of measuring a spectrum and fluorescence). No Bohr derivation is used.

## Scores
- 1 Physics correctness: **5**. Every number, model and option holds. The findings are missing conditions and heat/internal-energy wording only.
- 6 Internal consistency (physics): **4**. The heat/internal-energy wording varies between the theory, the transfer solution and the glossary, and the absorption condition is stated in the exercises but not in the theory.

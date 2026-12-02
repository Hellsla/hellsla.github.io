VERDICT: PASS
CONTENT-HASH: 7d94b4b747f96adf

## Blocking

## Polish
- lesson.md:210 — "Se luovuttaa osan energiasta lämpönä pienin askelin molekyylin värähtelyihin" treats the energy that goes into the molecule's own vibrations as heat. Heat is a transfer between systems. — "Osa energiasta muuttuu pienin askelin molekyylin värähtelyjen energiaksi eli sisäenergiaksi, joka siirtyy lämpönä ympäristöön."
- inquiry.json siirto solution, Periaate — "lähetetyn fotonin energian ja lämmön summa", but the task and the Kaava step use $E_\text{sis}$ (sisäenergia). — Say "sisäenergian" here too, so the solution matches the question and the Tiivistelmä.
- inquiry.json ennuste-1, last distractor's feedback — "Lähtötaso vaikuttaa siihen yhtä paljon kuin loppumistaso" is vague and, read literally, not true: a level's effect on ΔE depends on its spacing. — "Sekä lähtötaso että loppumistaso vaikuttavat siihen."
- inquiry.json ennuste-2, distractor "Ei missään…" feedback — "Muut aallonpituudet kulkevat kaasun läpi heikkenemättä" ignores the continuous ionisation absorption below $91\,\text{nm}$, and the prompt's light includes UV. — Optionally add "(paitsi hyvin lyhytaaltoinen UV, joka ionisoi atomin)". Level C; not required.

## Checked
- One script (scratchpad recompute.py) recomputed every number in the lesson and the inquiry with my own formulas, side by side with lesson-answers.py. Everything agrees: pysähdy 1 (1,90 / 2,48 / 3,40 eV → 653 nm and 365 nm absorbed); worked example 1,9375 eV → 1,94 eV; Balmer lines 656/486/434/410 nm with gaps 170/52/24 nm; Lyman lines 122–94 nm and the 10,2 eV gap; 7→2 at 397 nm; CO₂ at 15 µm is 0,083 eV; vibration gaps 0,08–0,46 eV; siirto 0,722 eV with its mistakes 9,92, 3,06, 2,34 and −0,722; check 2 is 2,27 eV with mistakes 3,64 and 0,44; Etsi virhe gives 1,05·10⁻²⁵ "m" for the error and 656 nm when done right; retrieval 1,91 / 3,02 eV.
- The emission and absorption figure is to scale (1 px/nm, 380–720 nm), and every line sits at its stated wavelength. The level diagram's axis is 22 px/eV and its labels are consistent. In the fluorescence capture, 3,40 eV and 2,38 eV are drawn with the same scale.
- Lamp-spectrum capture: the lines at 405, 436, 546 and about 578 nm are mercury's. The NIST element table is right. Exactly one option is correct, and the distractors' feedback is right.
- sim.js implements $E_n = -13{,}6\,\text{eV}/n^2$ and $\lambda = hc/\Delta E$ with the lesson's constants. Levels with $n_\text{y} \le n_\text{a}$ are disabled. simState gives `dE` and `lam`. Every IR line (1094–4052 nm) lies beyond 900 nm, as the calc box says. The model box states the limits: one transition at a time, no brightness, and $n_\text{a} > 1$ means a hot gas.
- Koe 1 (emission, $n_\text{a} = 2$ locked) and koe 2 (absorption, $n_\text{a} = 1$ locked) each isolate $n_\text{y}$. The koe-2 capture shows the set state: 10,20 eV and 122 nm (UV).
- Each prediction has exactly one correct option. The cold-gas reasoning is right: the Sun's 656 nm line needs atoms in $n = 2$.
- The virhekäsitys states the exact-match condition and its ionisation exception. The line-width and transition-probability caveats are present.
- Exit ticket: three lines (1,0 / 2,0 / 3,0 eV), and anti-Stokes fluorescence is correctly excluded with its condition.
- The helium explain task and its model answer are historically and physically sound.
- Scope: within FY8. Hydrogen levels are given as data, and the greenhouse box is optional.

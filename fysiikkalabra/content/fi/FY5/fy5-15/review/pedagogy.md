VERDICT: PASS
CONTENT-HASH: 0169b674ffdd295f

## Blocking

## Polish
- inquiry.json:166 — Koe 2 (the only experiment that reveals Ennuste 2) and Johtopäätös sit in the closed box "Lisää tutkittavaa", so a student can easily skip both. Add `"core": true` to `koe-2` (and, if a third visible task is allowed, to `johtopaatos`).
- inquiry.json:97 — in both predictions the right option reads "... vain muutama(na/lla) desibeli(nä/llä)", a cue that needs no physics. Suggest "Noin $93\,\text{dB}$, koska intensiteetti kaksinkertaistuu."
- inquiry.json:381 — the end of the model answer is hard to follow. Replace from "Huomaa, että" to "ei puolta." with "Myöskään koettu voimakkuus ei puolitu: siihen tarvittaisiin noin $10\,\text{dB}$:n pudotus, ja tässä pudotus on noin $6\,\text{dB}$."
- itsearvio/fi.json:65 — "Osaan laskea, miksi ... ei kaksinkertaista desibelejä" is not correct Finnish. Suggest "Osaan selittää, miksi kaksi yhtä voimakasta äänilähdettä ei kaksinkertaista desibelilukemaa."
- lesson.md:29 — the photo caption discusses pressure level and A-weighting before the text explains them. Suggest "Melunäyttö Chengdun kansanpuistossa Kiinassa. $62\,\text{dB}$ on noin tavallisen keskustelun taso."

## Checked
- The opening question is answered; intensity, level, hearing threshold and the logarithm equation match the slot, with no prerequisite jump.
- Both predictions can be refuted by the model: each experiment varies one quantity and locks the others. Wrong-option feedback names the misconception.
- The simulation (captures at 390 and 1280 px, `sim.js`) lets the student act on distance and number of sources; readout and graph are legible, controls unclipped.
- Theory figures sit by their paragraphs and are legible; the logarithm inversion is shown step by step.
- The worked example is staged in seven steps.
- Etsi virhe, siirto, the checks and the exit ticket test the core ideas with realistic mistakes and followable solutions.
- Workload fits one lesson.

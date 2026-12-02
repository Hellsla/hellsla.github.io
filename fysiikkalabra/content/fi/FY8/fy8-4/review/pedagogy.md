VERDICT: PASS
CONTENT-HASH: 93843ccef9323d8d

## Blocking
(none)

## Polish
- inquiry.json ennuste-1 prompt — "matkaero on tässä kohdassa puolikas aallonpituus" tells the student the point is a dark fringe, so the aaltomalli option is nearly given. Fix: state only the geometry (matkaero ja aallonpituus) and let the student decide what a half wavelength means, or move the hint to a closed hint.
- lesson.md "Fotonin neljä mallia" — four models are only a list, with no task where the student assigns a phenomenon to a model (the slot's täsmennys is central). Fix: add an optional matching or choice item in Teoria or Tarkista (e.g. "Mikä malli selittää Comptonin ilmiön?").
- lesson.md "Yleinen virhekäsitys", first paragraph — the n : N argument with its parenthetical is dense for a 17-year-old. Fix: split it into two short sentences; say "yhden raon osuus 4,3 %, kahden raon 0,3 %".
- inquiry.json johtopäätös — the prompt holds three questions, and the model answer is long. Fix: keep the criteria as they are, but shorten the model answer by one sentence.
- Compton has no prediction before its data (compton-data is interpret only). Acceptable for a one-hour lesson; if the lesson gets crowded, keep this item and leave tarkistus-3 optional as it is.

## Checked
- Learning path: prerequisites (interference, photon energy, levels) are retrieved in kertaus and the Miksi question is answered only after the experiments (Tutki, Teoria).
- Slot goals met: the four photon models, Compton, the double slit with photons and electrons; de Broglie is absent.
- Two predictions (ennuste-1, ennuste-2) are refutable: the experiments give 4,3 % vs 0,3 % and 4,3 % vs 0,3 %; each wrong option's feedback repairs the misconception, and the ball model is shown not to predict a rise.
- Variable control: koe-1 varies the slits and locks the particles, the path measurement and x0; koe-2 varies the path measurement. The simulation emerges from sampling, not from a formula readout.
- Figures at 390 px (buildup, patterns, compton) are legible; colour is paired with labels; patterns uses the same x0 marker in every panel.
- Simulation at 390 and 1280 px: controls and readout are clear, little text is visible, and usage and assumptions sit behind boxes; the simulation sits beside the experiments at 1280 px.
- The worked example has seven stages, one step each, and it ties the photon number to the weak-light premise of the hook; the siirto task (solar sail) goes beyond the example and has three hints and real mistake values.
- Compton table is consistent with the model, and each model option's feedback names why it fails (the aalto model gives 0,0711 nm in all directions).
- Finnish and units: no errors found in the checked text; glossary terms are consistent.
- Workload: core path plus optional items fits one lesson; the exit ticket tests the core idea (wave vs particle and p = h/λ).

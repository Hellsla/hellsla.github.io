VERDICT: PASS
CONTENT-HASH: 273c946a8d34f652

## Blocking

## Polish
- inquiry.json:294 (`avoin-1`): $I$ is the current here, while the theory uses $I = P/A$ for intensity; name it once in the prompt: "virta $I$".
- lesson.md:312: "saman värisen valon", elsewhere "samanvärinen"; write "samanvärisen".

## Checked
- Delta, round 1: the diff only renumbers two experiment titles and splits `avoin-1` into parts a–d; every number, sign and unit is unchanged.
- Experiment numbers against a freshly built preview page: 1 violet, 2 wavelength, 3 red (under the optional extras). The titles match the page order; no other text refers to an experiment by number.
- "Test prediction 1" stands in experiment 1 and "Test prediction 2" in experiment 3; each prediction's `after` points to the right experiment (koe-2, koe-1).
- Each of the three experiments locks everything except its varied parameter (intensity, wavelength, intensity).
- `avoin-1` recomputed with the formula in sim.js: 10,0 / 7,1 / 4,3 / 1,4 nA at 50 % and 20,0 / 14,3 / 8,6 / 2,9 nA at 100 %; slopes −14,3 and −28,5 nA/V; zero at 0,70 V.
- hf at 405 nm = 3,06 eV, hf − W = 0,70 eV; at 650 nm 1,91 eV < W, so nothing is released; threshold wavelength 525 nm.
- The straight (U, I) line follows from evenly spread kinetic energies and is still called the model's assumption, not a result.
- The prompt's breaks and the model answer's four paragraphs render as separate parts on the page.

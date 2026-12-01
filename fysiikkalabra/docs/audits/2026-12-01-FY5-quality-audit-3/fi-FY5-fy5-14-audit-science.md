VERDICT: FAIL
CONTENT-HASH: c897343f417a1ed3

## Blocking
- inquiry.json:258 and :261 (`fft`) — **A, assessment; Major.** The prompt says "Kirjaa kummastakin perustaajuus ja kolmen seuraavan piikin taajuudet", and criterion 1 asks for "ainakin kolmen muun piikin taajuudet" from *both* sounds. One of the two suggested sounds is a tuning fork. The model answer on the same item, and the lesson ("Äänirauta tuottaa lähes puhtaan siniaallon, jossa on vain perustaajuus"), say it has a single peak. The example data offered as a fallback also gives the fork one peak, 440 Hz. So the criterion asks for something the task cannot give (guardrails: "A criterion asks only for what the task gives"). Fix: in the prompt, "Kirjaa kummastakin perustaajuus ja muiden näkyvien piikkien taajuudet (enintään kolme)"; in criterion 1, "…perustaajuuden ja muiden näkyvien piikkien taajuudet".

## Polish
- inquiry.json:231 (`spektri`) — **Minor.** The prompt asks for "soitetun sävelen" perustaajuus, but the text says the student *sang* a vowel. Fix: "lauletun äänen".
- lesson.md:627 (Esimerkki, Sijoitus) — **Minor.** $\Delta f = 55{,}32\,\text{Hz}$ is computed from rounded intermediate values; the exact value is 55,31 Hz. The answer "noin 55 Hz" is unaffected.

## Checked
- I recomputed every number in one script with my own formulas: kertaus 0,486 m / 2,06 / 238 000; koe 1 and 2 (444,4; 363,6; 0,765 m; 571,4; 0,595 m; 440; 520; 280 Hz); esimerkki 341,1 / 285,8 / 55,3 Hz, nousu 30 / lasku 25 Hz, 8,8 %; virhe 586 / 659 Hz; siirto 2076,8 Hz, mistakes 1929 and 2012; tarkistus-2 342,9 m/s, mistakes 0,343 and 686, ±0,05 ms → about 5 m/s; λ 17 m to 1,7 cm; exit ticket 3 Hz and 438,5 Hz. lesson-answers.py agrees with all of them.
- sim.js: the arrival-time geometry for A and B, the glow inversion and the wavelength spacing are correct. The heard frequency comes from counting wavefronts, not from a formula, and is constant at constant speed (444,4 / 440 Hz). The speed range 0–150 m/s stays below v. The model box states still air, motion on one line and that the values are model values.
- Experiments: tila and f0 are locked and only u varies. simState gives fA, fB and lamA for both cases.
- Predictions: exactly one correct option each. The distractors are wrong and their feedback is right. The off-line listener's gliding frequency is stated correctly.
- Doppler derivation, choice of sign, conditions (still air, collinear, only one moving, below v) and the small-speed limit are correct.
- Speed of sound: the √(K/ρ) wording, the 0,6 m/s per °C slope, the table, the 0,02 Pa speech amplitude, the 20 Hz–20 kHz range and the ultrasound and infrasound examples are correct.
- Figures: the compressions sit at the pressure maxima; the log-scale positions are right (norsu about 15 Hz, lepakko 50 kHz, kuvaus 3 MHz); the harmonics in the timbre figure are at n·220 Hz with the same T for both sounds; the beat figure has 2 extra cycles over one T_H; the Doppler figure has v_L = 0,4v and λ_A = (v − v_L)T₀. The task figures' envelope is |cos 4πt| and their peaks are at 200…1000 Hz.
- Beats (f_H = |f₁ − f₂|, heard pitch at the mean), FFT resolution 1/0,1 s and the Nyquist step are correct.
- Scope: within the FY5 central contents and täsmennys. The Doppler formulas are marked as Lisätiedoksi.

## Scores
- 1 Physics and mathematical correctness: **3**. Every claim, number, figure and the sim are correct; one assessment inconsistency (fft criterion against its own model answer).
- 6 Experimental reasoning (physics): **4**. The sim's model limits are stated, example data are labelled as invented, and the FFT resolution and timing sensitivity are discussed. The uncertainty is only touched in the numeric tasks.

VERDICT: FAIL
CONTENT-HASH: e7bc91f0ac40b6d2

## Blocking
- lesson.md:107 and inquiry.json:601 (tarkistus-3 `model`). Class A, internal consistency. Both say a LED connected straight to a 4,5 V battery would have "lähes koko 4,5 V" across it. The model answer then computes (4,5 V − 2,0 V) : 1 Ω ≈ 2,5 A, which puts 2,0 V across the LED. The lesson's exponential diode model agrees with the calculation, not the sentence, and the sentence teaches that the LED "takes the whole voltage". Fix: say that without a resistor nothing takes the extra voltage. The LED's voltage stays a little above its threshold, the rest is across the small internal resistance and the wires, so the current is huge.

## Polish
- lesson.md:17 and lesson.md:107. "Resistanssi kasvaa … Siksi lamppu rajoittaa itse virtaansa" gives the warming as the main cause. The filament limits the current because it has a resistance at all; the warming adds to it. Fix: use the tarkistus-3 wording.
- inquiry.json:121 (koe-1). Ennuste-1's feedback quotes the 6,0 V value (12,4 mA), but the suggested voltages leave out 6,0 V. Fix: add it.
- inquiry.json:187 (koe-2). A 5,0 V reverse bias is right at the "noin 5 V" limit that the sim's model box gives for a real LED. Fix: say so, or use 4,0 V.

## Checked
- sim.js HEAD~1..HEAD: only drawing changed. The model functions, `state()`, the simState keys, the sliders, the adapter and `reset`, and all texts are unchanged.
- Recomputed with my own solver: koe-1 currents 0,70–21,4 mA (U_R ×3,55), koe-4 0,710/1,897/2,874 V, koe-3 table, MPP 27 Ω, 4,98 V, 184 mA, 0,918 W, η 15 %, U_t(500) 5,72 V. All match lesson-answers.py and the text.
- The scaled figures (ominaiskäyrä, kenno, teho, etuvastus bar) match the model.
- The worked example, pysähdy, siirto and its mistakes, virhe, kertaus and the exit ticket are all correct.
- Each prediction has exactly one correct option, and the distractor feedback is correct.
- In every experiment the varied parameter is isolated, and the measured keys exist in simState.
- Model limits and conditions are stated, and scope fits FY6.
- Hash at start and end: e7bc91f0ac40b6d2.

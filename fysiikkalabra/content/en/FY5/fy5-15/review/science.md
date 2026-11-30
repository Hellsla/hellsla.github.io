VERDICT: PASS
CONTENT-HASH: 61e04155b82f7b73

## Blocking

## Polish
- lesson.md "Intensity: power per unit area" and inquiry.json `kertaus` correct-option feedback: "the loudness of a sound is described by the intensity" / "loudness is measured by the power the wave carries per unit area". This uses "loudness" for intensity, while the decibel section and `tarkistus-3` keep perceived loudness separate. Suggested fix: "the strength of a sound is described by the intensity" (C-level wording, not an error).
- inquiry.json `tarkistus-1` correct option: "only just audible" holds only near 1000 Hz, and only if the reading is an unweighted intensity level. Optional fix: add "(at about 1000 Hz)" to match the feedback.

## Checked
- One script recomputed these: koe-1 (96.0, 90.0, 84.0, 77.9 dB; 0.995 to 0.249 mW/m²); koe-2 (90.0, 93.0, 96.0, 100.0 dB); every prediction's feedback numbers (22 dB, 1e9 ratio for 180 dB). Each matches the text and lesson-answers.py.
- Worked example: I = 3.98e-3 W/m², P = 5.00 W, about 26 % per dB. It is solved symbolically first, the 2 s.f. reason is right and the reasonableness bounds (90 to 100 dB) are real.
- Theory numbers: 60 dB gives 1.0e-6 W/m²; 80 + 80 dB gives 83 dB; 70 + 60 dB gives 1.1e-5 W/m² and 70.4 dB; lg 3 = 0.477; 120 dB at 1 W/m². The 10/3/6 dB rules are all correct.
- Figures: the "to scale" graph has P = 12.6 mW, and its points (90.0, 84.0, 78.0, 71.9 dB) and pixel heights match. The bar chart is to scale (160 and 166 px). The scale-bar values are right. The cone figure is labelled not to scale.
- Inquiry tasks: siirto 0.969 dB, with its mistake values 3.01 and 1.76; virhe 3.16e-6 W/m² (6.5e-12 W/m² would be about 8 dB); tarkistus-2 gives 100 and "about four times as loud"; the 6 dB drop in tarkistus-3 is about 0.66 of the perceived loudness; exit ticket 1.0e-4 W/m² and 84.8 dB.
- Exactly one option is correct in each choice item, and every distractor's feedback names the real error.
- Each experiment locks the other two parameters (P, N or P, r) and varies only r or N. The slider and select reach every requested value. simState gives ImW and L.
- sim.js implements I = NP/(4πr²) with P in mW/1000 and L = 10 lg(I/I0). Over the sim's whole parameter range the level stays between 53 and 109 dB, inside the graph's 40–124 dB clamp. The model box states its limits: no reflection or absorption, sources at one point and independent, interference excluded, arc speed not the speed of sound.
- Model conditions are stated where they are used: point source without reflections, free field for meter ≈ intensity level, independent sources versus in-phase pure tones, A-weighting and sound pressure level distinguished.
- Scope fits the FY5 content "äänen intensiteettitaso". No later-course physics.

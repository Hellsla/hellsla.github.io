VERDICT: PASS
CONTENT-HASH: 4974e8cf99de0204

## Blocking

## Polish
- inquiry.json siirto — a "banquet hall" with no reflections; the assumption is stated, but the lesson itself says the inverse-square law fails indoors. — Fix: set the scene outdoors.
- lesson.md Worked example — a tower on the ground radiates into a half-space; the full sphere is stated (C). — Fix (optional): add one clause about the half-space.
- inquiry.json ennuste-2, first distractor's feedback — 180 dB against a jet at about 140 dB is about 10⁴ times, not "thousands". — Fix: "about ten thousand times".

## Checked
- Recomputed every number in one script and compared it with lesson-answers.py: all agree. Experiments 96.0/90.0/84.0/77.9 dB and 3.98/0.995/0.249/0.062 mW/m²; N loudspeakers 90.0/93.0/96.0/100.0 dB; combined levels 83.0 and 70.4 dB; worked example 3.98·10⁻³ W/m² and 5.00 W; siirto 0.969 dB (mistakes 3.0 and 1.76); virhe 3.16·10⁻⁶ W/m² (the wrong value is 8.1 dB); tarkistus-2 100; exit 1.0·10⁻⁴ W/m² and 84.8 dB.
- Definitions: I = P/A over a perpendicular area; I₀ is an agreed reference near the threshold of hearing; 0 dB is not silence. These agree with the glossary.
- Conditions: the inverse-square law requires no reflections or absorption; intensities add only for independent sources, and the in-phase interference exception is stated.
- Meter section: sound pressure level, the 20 µPa reference and dB(A) are kept apart correctly; Lp ≈ LI in a free field only.
- Figures: the graph's pixel positions match L(r) (71.94 dB → y 155.9); the summa bars are to scale; the asteikko steps are right; the kartio figure is marked not to scale.
- Worked example: solved symbolically first; two significant figures justified by whole-dB data; the reasonableness check is a real check.
- sim.js implements I = NP/(4πr²) and L = 10 lg(I/I₀). Its range of 53–109 dB stays inside the graph's clamp. Speed changes only the arcs. simState gives ImW and L. Each experiment varies only r or only N, with the rest locked.
- Each prediction has exactly one correct option, and every distractor's feedback is right. The tarkistus-3 model answer is correct (−6 dB ≈ 0.66× as loud).
- Scope: FY5 "äänen intensiteettitaso".

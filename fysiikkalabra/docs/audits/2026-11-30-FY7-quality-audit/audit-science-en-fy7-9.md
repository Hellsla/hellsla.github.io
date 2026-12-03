VERDICT: PASS
CONTENT-HASH: 4767acb6926783d8

## Blocking

## Polish
- lesson.md:170 (lava caption) — Minor, B/causality: "looks grey because it radiates almost only infrared". The infrared explains only why the crust does not glow; it looks grey because of the daylight it reflects. Inherited from fi lesson.md:168. — Fix (fi first): "no longer glows: it radiates almost only infrared".
- lesson.md:365 — Minor, B: "(more precisely 502 nm)" gives a 5772 K black body's peak (b/5772 K) as the Sun's exact value. Same in fi. — Fix: "(for a 5772 K black body, 502 nm)".
- inquiry.json:90 (ennuste-huone, wrong option 1 feedback) — Minor: "the stone just radiates infrared" is not quite the correct option's "mainly"; the model's visible share is about 7·10⁻²² %. Faithful to fi. — Fix: "almost only infrared".

## Checked
- Fidelity to content/fi/FY7/fy7-9: every number in lesson.md, inquiry.json and exit-ticket.json matches (scripted comparison). The figures' geometry is identical; only the labels are translated. Formulas, units and constants are the same; no physics changed.
- Recomputed independently: 3.0 m and 12.2 cm; 4.3·10¹⁴ Hz and 7.5·10¹⁴ Hz; 9.66, 9.44 and 3.62 µm; 5773 K → 5.77·10³ K; 3.22 vs 2.47 µm; 1072 nm (mistakes 1193 nm and 1.07); 1380 K → 1107 °C (mistake 1653 °C). All match inquiry.json and lesson-answers.py.
- My own Planck search gives peaks of 966, 644, 483 and 9659 nm and a visible share of 43.9 % at 5800 K (under 0.01 % at 300 K). Figure 5 is to scale: 483, 580 and 724 nm; 100, 40.2 and 13.2 MW/(m²·µm).
- sim.js uses Planck's law with SI constants and finds the peak from the curve. simState.lmax is there, and koe-1 and koe-2 lock the range and vary T. The model box states its assumptions and that the values are model values.
- Each prediction and check-1 has exactly one correct option, and the feedback is right. The exit ticket is right. Wien's law is stated for a black body and in absolute temperature. Figures 2 and 3: E and B in phase and perpendicular, λ marked correctly.

## Scores
- Dimension 1: 4. Correct throughout; three Minor imprecisions, all inherited from fi.
- Dimension 6, physics: 5. The peak emerges from the model, model values are labelled and the experiments isolate T.
- Findings: Critical 0, Major 0, Minor 3.

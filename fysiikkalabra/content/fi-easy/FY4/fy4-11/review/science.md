VERDICT: PASS
CONTENT-HASH: faeb80e37ec644d2

## Blocking

## Polish
- lesson-answers.py:99,110 — the comments say "70,7 m" (sp-100) and "41,8" (imp25-60), but the code gives 70,64 m and 40,7 km/h. The lesson's 70,6 m and "noin 41 km/h" are right — correct the comments.

## Checked
- Recomputed everything in one script with my own formulas. Stopping: 50/100 km/h 24,6/70,6 m (×2,87). 25 m obstacle: 40,7 km/h at 60 km/h. Road conditions at 80 km/h: 27,4–164,6 m. Example 71,9 m. Transfer 53,46 km/h. Error spot 138,9/10,7. Check 2 62,96 m. Check 1 1,96. μ 0,92. Impulse 1042 kg·m/s, 10,4/104 kN. Statistics 42 %. Exit 40 m. All agree with the lesson.
- Figures: pysahtyminen is to scale (6,5 px/m). tormays and tF coordinates match their values, and the tF areas are equal. The jarrutus diagram shows G, N and backward friction only.
- Conditions stated where the formulas are used: level road, constant deceleration, no air resistance, a = μg with N = mg. The text says the peak force is above the mean.
- Causality: the belt works through a longer stopping time with the same Δp. The first law explains the unbelted occupant, with no fictitious forward force. The airbag works with the belt.
- Inquiry: exactly one right option per item, and the feedback is right. The experiments lock the right parameters, and the measured simState keys exist at those settings. The siirto mistakes are real errors.
- Statistics item: properly hedged (different years, confounding).
- sim.js diff: drawing and the decimal sign on the reaction-time labels only. The model, motion, advance, thit, simState and positions are unchanged. The v and a arrows are not forces. The stopped car's rear stays at d. Screenshots sim-1280 and exp-2-390 show nothing misleading.
- Scope: within FY4 (accelerated motion, friction, impulse).
- Read: the whole packet, the sim.js diff and two screenshots. The hash was the same at the start and the end.

VERDICT: PASS
CONTENT-HASH: 253ef073495985be

## Blocking
None.

## Polish
- inquiry.json:184 — "Sama teho tuottaa lisää energiaa koko ajan" sounds as if power made energy, though the lesson says energy is only transformed — "Samalla teholla muuntuneen energian määrä kasvaa koko ajan."
- inquiry.json:473 — the criterion wants standby or a small long-running device, which the prompt does not ask for (optional self-assessment) — "Selitän esimerkillä, miksi sekä teho että käyttöaika vaikuttavat."
- inquiry.json:457 — 1200 : 90 = 13.33, not 13.2; the 2 % tolerance still catches 13.3 — `13.3`.

## Checked
- Read in full in easy Finnish: lesson.md, inquiry.json, exit-ticket.json, meta.json, figures.json, and the simulation's texts in lang/fi-easy.json. The SVG text labels were read; the bare line, path, polyline and circle tags were not, but a script found them identical to the Finnish ones, which I read.
- Read once for all languages: sim.js, sim-spec.md, lesson-answers.py, tests/sims/fy2-3.json. The packet (delta, empty diff) was read whole; it quotes the previous report, which I therefore saw but did not rely on.
- Numbers of the text, worked example, options, solutions and exit ticket recomputed with my own formulas in one script: they agree, apart from 13.2 above.
- Each choice item has one correct option; the distractors are wrong and their feedback is right.
- Experiments: only the usage time varies; my run in the built page gave E_A = E_B = 540 kJ at 900 min. 1 kWh at 30 min was calculated and is a sim test, not set by hand.
- Simulation: E = Pt, slope = power, disc rate proportional to power; the steady-power limit is stated.
- Figures seen in the built page at 1000 px: bars, slopes and areas to scale (also from coordinates). Hero and photo seen as image files.
- Average power and steady running are stated where the formula is used; no work, force or efficiency.
- Rerun now: test_sims.py passes (page of this language included; its value assertions run on the Finnish page); test_inquiry.py 114 passed, run without a language choice.
- Not checked: the sources for 18 snt/kWh (stat.fi not reachable) and 1600 MW, phone widths by eye, dragging by hand, exercises.

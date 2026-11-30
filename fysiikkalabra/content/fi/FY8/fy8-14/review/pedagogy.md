VERDICT: PASS
CONTENT-HASH: 1fdca8606a23b1d8

## Blocking

(none)

## Polish

- inquiry.json (simulaatio, koe-1) — the simulation has two controls no experiment uses (`Potilas`: two tumours or none; `Ilmaisu`: single photons). The single-photon mode is the only thing that shows why coincidence is needed, but nothing asks the student to open it. Fix: add one optional experiment in "Lisää tutkittavaa", or ask the student to try it in koe-1's intro.
- inquiry.json (ennuste-1) — koe-1 varies only N, so the first prediction (what one coincidence tells) is checked by looking at the drawn lines, not by a recorded value; the table cannot refute it. Fix: in koe-1's intro, ask the student to run N = 1 and describe the line before they raise N.
- lesson.md — the lesson holds X-ray, CT, SPECT, PET, radiotherapy, industry and safety, more than one hour of reading together with the sim and 20 exercises. Fix: keep the core path (PET, X-ray contrast) and shorten the industry paragraph, or mark the `pysahdy` tasks on SPECT and industry as optional.
- inquiry.json (tarkistus-3) — the explain prompt has four parts (why the nurse keeps away, two other measures, why the shield is thicker); its criteria are observable but a 17-year-old will skip the last part. Fix: split it into two prompts, or drop the "two other measures" part, which the Teoria section already lists.
- fy8-14-sim-390.png — at 390 px the canvas is small and the axis label "−15" touches the detector ring; the image is legible but the tumour and the lines are tiny. Fix: give the image more width on a phone, or enlarge the ring's inner gap.

## Checked

- Opening question (how does a device outside the body locate the source; how does radiotherapy spare healthy tissue) is answered: PET in Teoria and in the sim, radiotherapy in the sädehoito section and its figure. Slot goals covered, nothing beyond FY8 scope.
- Ennuste 2 can be refuted: koe-1 asks for N = 10, 20, 50, 200 and the values (18 / 4,0 / 1,4 / 0 cm) contradict the wrong options. Ennuste 3 has no experiment but is revealed only after the reading.
- Feedback of the wrong options names the misconception and the evidence, and none discloses the answer before commitment. The options contain no letters or places.
- Simulation values are called model values, assumptions are behind the named boxes, and the lead text is short. The 1280 px lab layout (sim beside the experiment) is clear.
- Worked example: seven stages, one step each. The numbers check (n_B = 4,198; ratio 3,59) and the reasonableness check is independent.
- The interpret task (30/60/100 keV table) has a real conflict between contrast and penetration. The table values agree with 2^(-20/d).
- The sädehoito figure is legible at 390 px and its aria text matches it. The figure sits in Teoria and so cannot give the answer to ennuste 3 before the commitment.
- Exit ticket tests the core ideas (coincidence is not enough; justification vs optimisation); the transfer task (siirto) has hints in a sensible order and mistakes that are real (inverted, one half-life, minutes vs hours).
- Finnish reads well; case endings after number+unit are right. Glossary terms (röntgensäteily, merkkiaine, sädehoito) are used consistently.
- The exercise set was not judged here.

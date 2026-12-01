VERDICT: PASS
CONTENT-HASH: 820f5de69c61d207

## Blocking
(none)

## Polish
1. inquiry.json `koe-1`, `koe-2` — the sim only computes lambda = hc/dE from given levels, so the experiments confirm arithmetic. The conclusion's model answer says so honestly, and the crowding of lines and the UV range of ground-state absorption do emerge. Fix: add a line to `intro` of koe-1 asking for the predicted gap sizes before recording.
2. lesson.md, first pysahdy item (after the "Energy states explain the lines" section) — the solution uses `hc ≈ 1240 eV nm` without saying where it comes from, and hc in eV nm is not built anywhere earlier. Fix: add "(hc = 1.9865·10^-25 J m ÷ 1.602·10^-19 J/eV, about 1240 eV nm)".
3. Slot goal "Experimentally: measuring a spectrum; fluorescence" — only one paragraph on the spectroscope, and no activity with a real spectrum or UV lamp. The hydrogen sim and the fluorescence numeric task cover the modelling. Fix: an optional "More to investigate" task (phone grating, or a highlighter under a UV lamp) with an observable result to record.
4. inquiry.json `ennuste-2` — option 2 (same places as the visible lines) is a good misconception. But koe-2 locks n_l = 1, so the student never sees that absorption from n_l = 2 gives the visible lines. Fix: a one-line optional extra (n_l = 2, absorption) in More to investigate. Today only the reflect item and the theory text cover it.
5. lesson.md, paragraph "The energy difference ... is a necessary condition ..." — it adds line strengths and widths beyond the slot, between two worked mini-examples. Fix: shorten to one sentence, or move it behind the closed Common misconception box.

## Checked
- Learning path: retrieval (photon energy), then two predictions, sim, conclusion, interpret, theory, example and checks. The Pohdinta question is answered in the theory (same state difference in emission and absorption) and in the reflect item.
- Predictions: 4 options each, with misconception-based distractors. The wrong options' feedback repairs the idea using model values and does not restate the answer. The experiments can refute both predictions (koe-1 min 3, koe-2 min 2).
- Variable control: mode and n_l locked, n_u varied. The 390 px and 1280 px captures show the sim, readout and table in one column, with controls usable.
- Tunnista: the figure is needed (the lines must be read), the table is sourced, and the distractors are near-miss reasoning (hydrogen by the violet and blue lines, sodium by the yellow line). The 390 px capture is legible; the 577 and 579 nm doublet shows as one line, and the feedback names both.
- Worked example: seven staged steps, symbolic before numeric, and a reasonableness check.
- Find-the-mistake and transfer: three hints, four common-mistake values (9.92 eV is traced to subtracting wavelengths), and a complete solution.
- Explain criteria are observable and match the prompts. Checks 1–2 test the concept and the calculation. The exit ticket tests the three-level count and the energy argument for fluorescence.
- Workload: about an hour. The optional items are retrieval, reflect, greenhouse and check 3.
- The goals stay within the slot. The greenhouse part is an optional box.
- Finnish was not judged (English packet).

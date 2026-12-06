VERDICT: PASS
CONTENT-HASH: bcb24263354b3e3b

## Blocking
(none)

## Polish
- lesson.md "Work and kinetic energy" / "The work–energy principle" — W means the total work in `E_k0 + W = E_k` and only the work of forces other than the weight in the next formula, with no symbol change. A student can miss the shift. Fix: write W_kok (or W_total) in the first and keep W for the second.
- inquiry.json `simulaatio` text — says "On the left a snapshot, on the right the energies", but at 390 px the bars sit under the snapshot. Also the sim shows both a box "Assumptions of the model and explanation" and the three boxes How to use / Assumptions / How the calculation works, which repeats content. Fix: say "above/below" or drop the position, and remove the duplicate box.
- lesson.md "Key idea" figure `laakso` — the velocity arrow at point 2 overlaps the car and its label in the 390 px capture; move the arrow so the car reads cleanly.
- lesson.md work–energy principle — the zero level is "chosen freely", but the chain-lift "positive work" case (W>0) has no figure or task. Optional: one line on the energy bars for W>0.
- inquiry.json `reflect` and `virhe` are optional. Fine for the core path; keep `pred-3` and `exp-3` optional so the lesson stays within an hour.

## Checked
- Path: prior kinetic and potential energy retrieved (`kertaus`), the opening question answered only after the student commits, then in "Answer to the opening question" and `check-3`. Slot goals met, including the net-force work and conservative vs non-conservative forces.
- Predictions 1 and 2 are arguable before the evidence (`justify`, revealed after at least 2 runs). Option feedback repairs each misconception and gives numbers only as model values.
- Experiments can refute their predictions: motion is integrated from Newton's second law, so the equal speeds, the unchanged height and ΔE = −F·s come out of the run. exp-2 also has a numeric estimate (h2 at 200 N). Variable control is clean: one varied parameter, the others locked.
- Workload is about one lesson: two core predictions and two experiments, with the third pair and the review items optional.
- The worked example has seven stages and one step each. It does not repeat the transfer task or the exercises. Its reasonableness step compares with the frictionless 9.9 m/s.
- Transfer (swing) has three progressive hints and mistakes whose values match real slips. check-1 uses misconception distractors (direction of throw). check-3 has observable criteria that match the model answer.
- Exit ticket tests normal force and weight doing no work, and where the energy goes.
- Figures `laakso`, `tyo` and `palkit` sit beside the paragraphs they explain, are legible at 390 px, and colour is backed by labels. The simulation's text sits behind the named boxes. The 390 px sim layout works.
- English reads well, units are in LaTeX, and no ids are shown to the student. The exercises and the Finnish version were not judged here.

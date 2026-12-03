VERDICT: PASS
CONTENT-HASH: b48295537ade458b
## Blocking
(none)

## Polish
1. koe-4 has no prediction of its own (the intro asks "Miten komponentit eroavat toisistaan?"). A one-line "which LED needs the higher voltage?" before the runs would let the student argue first. Optional.
2. koe-4 now precedes the conclusion as a core step, so the four core experiments are about 12 runs in total (min 3 each). That is still one lesson's work; koe-5 stays optional, which keeps the load down.

## Checked
- The diff only removes `"optional": true` from koe-4 (the picture and lesson.md lines are approval notes only).
- koe-4 serves the slot goal: the threshold voltage of a diode, a red LED and a blue LED (the glossary says about 0,6–0,7 V and 1,8–3,3 V). Making it core is justified.
- Variable control is sound: piiri, U, R and suunta are locked, and only komponentti varies. `min: 3` gives one run per component.
- The measured quantities (U_D, I) let the student see the different thresholds. The result comes from the model, not from a formula the student is asked to predict.
- The experiment can show a difference (the blue LED has a higher U_D and a lower current), so it does not confirm a trivial prediction.
- The wording is easy Finnish: short sentences, no new terms.
- The 390 px capture of koe-4 was not changed by the diff.
- The hash was b48295537ade458b at the start and at the end.

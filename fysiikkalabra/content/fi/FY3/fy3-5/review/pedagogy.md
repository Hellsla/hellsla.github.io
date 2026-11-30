VERDICT: PASS
CONTENT-HASH: a8031a30849ae43f

## Blocking
(none)

## Polish
- inquiry.json:122 (koe-1 intro) — the sentence now says "*Nopeus: nopea*", which matches the animation control's label ("Nopeus", option "nopea (3×)"). The push control is "Männän nopeus" with an option also called "nopea", so the two are still easy to confuse on a phone. Fix: label the animation control "Animaation nopeus" in lang/fi.json (sims.fy3-5.animaatio) and write "*Animaation nopeus: nopea (3×)*" in the intro. This is the earlier Polish item, still open.
- The earlier Polish items on check-3 wording, the pred-2 correct option, the Ydinajatus paragraph and the `model` box are not part of this diff, so I did not re-judge them.

## Checked
- The diff is one control name in koe-1's intro. It changes no number, symbol, locked parameter or prediction, and it refers to the real control label (lang/fi.json).
- The sentence still says that the animation speed changes the viewing only and leaves the readings unchanged, so it does not disclose the answer to pred-2.
- Hash re-run at the end: a8031a30849ae43f, the same as at the start.

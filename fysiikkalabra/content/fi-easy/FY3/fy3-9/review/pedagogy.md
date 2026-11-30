VERDICT: PASS
CONTENT-HASH: a9b2752b24995173

## Blocking
(none)

## Polish
- lesson.md (Teoria, kappale "Boylen lain voi todentaa kokeella") and inquiry.json `johtopaatos` model — "mittausepävarmuus", "hyperbeli" and "ideaalikaasu" (sim `text`) are not explained, which fi-easy requires on first use — add a short gloss, e.g. "mittausepävarmuus (mittauksen pieni epätarkkuus)", "hyperbelin (kaaren)", "ideaalikaasu (yksinkertaistettu kaasumalli)".
- lesson.md "Ydinajatus" (pussi "kireä, paine yhä hieman suurempi") vs "Esimerkki" ("pussi laajenee vapaasti, sisällä sama paine") — the two disagree slightly; the student may wonder which holds — add to the example's principle step: "Kireää pussia ei vielä lasketa. Tässä oletetaan vapaa laajeneminen."
- inquiry.json `ruisku` — the student is asked to compute a column but never sees the (1/V, p) graph of the noisy data, so the skill "1/V-sarake kuvaajaa varten" ends at the pV comparison — add "Valitse simulaatiossa 'Piirrä p 1/V:n funktiona' ja vertaa suoraa tähän aineistoon" or leave as is.
- inquiry.json `exp-2` question — the correct option is the longest and spells out the reasoning, so it can be picked by form — shorten it to the claim and put the reasoning in the feedback. The γ link is a deepening beyond the slot's goals but is optional in effect; keep it short.
- inquiry.json `exp-1` — the sim computes p from pV/T, so the result does not emerge from counted hits (guideline prefers this). It is honestly labelled ("mallin arvot", pred-3 feedback, `calc`) and the ruisku item gives real-like data, so this is acceptable.

## Checked
- Hash a9b2752b24995173 at start and end (--lang fi-easy), same as packet.
- Learning path: Pohdinta question (what changes in flight; can the volume be computed) is answered only after the investigation; goals (state changes, Boyle by 1/V line) met, nothing beyond the slot.
- Predictions: three, each with misconception-based wrong options whose feedback repairs the error (celsius ratio, "no change", linear drop, doubled-and-faster); speakers not biased (Bea right once of three).
- Experiments can refute predictions: exp-1 locks mode and θ and varies V (min 3); exp-2 locks mode and varies θ with −50 and 150 °C included; pV and V/T columns show the invariant.
- Ruisku item: pV values 5040/5050/5040/5430/5040 match the text; one outlier with a physical cause (fast compression); each distractor feedback names its error. Labelled simulated.
- Worked example: seven stages, one step each, symbolic before numeric, reasonableness check, no repeat in exercises or transfer task (bottle, hints in three steps, real mistake values).
- Figures (fig-4 capture): the V,p curve and the 1/V,p line from the same points are legible at 390 px, and the aria-label gives the data without the answer.
- Simulation at 390 px: picture, controls and readout fit, explanations in closed boxes (Käyttöohje, Mallin oletukset, Laskennan selitys).
- Checks: concept, calculation and explain check; criteria are observable and match the three-part question; exit ticket tests Boyle's law on one calculation.
- Workload: heavy but the core path (2 predictions, 2 experiments, example, checks) fits one hour; pred-3, retrieval, virhe and siirto are optional.

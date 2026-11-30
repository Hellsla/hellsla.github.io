VERDICT: PASS
CONTENT-HASH: 78b6340b20ed733a

## Blocking
(none)

## Polish
- lesson.md (photo toaster-glowing, before "### Paahdin ja sen johto") — the photo sits at the end of the series/parallel section, a section away from the paragraph it illustrates — move it after the "Paahdin ja sen johto" paragraph.
- inquiry.json tarkistus-3, criterion 4 — the prompt asks why the wires glow and the cord does not, but the fourth criterion assesses temperature levelling off, which the question does not ask and the model answer only tacks on — drop it, or add "ja miksi hehku ei jatka kasvamistaan" to the prompt.
- inquiry.json simulaatio/model — learning goal 3 (why the temperature levels off) is only in theory text and a schematic figure; the sim deliberately has no heat loss, so the student never acts on it. Acceptable for this slot (the model states the simplification); consider a one-line pointer in Lisää tutkittavaa or the reflect prompt.
- lesson.md Esimerkki, stage "Sijoitus" — E = 14,4 W · 300 s appears without the sum P1 + P2 = 9,6 W + 4,8 W shown; add the sum as its own row so a weaker student can follow.
- inquiry.json ennuste-1/2 — one wrong option names the correct-looking "sama virta" or "sama jännite" reasoning; this is a good misconception distractor, but the correct option's text already contains the full rule ("suurempi resistanssi saa suuremman tehon"); fine, but keep the justification prompt from stating it.

## Checked
- Path: Ohm (prior) -> P = UI -> Joule -> series/parallel split; slot goals covered, nothing extra; hook question answered after the experiments (reflect, tarkistus-3).
- Both predictions are refutable by koe-1 and koe-2 (series 4,0/8,0 W, parallel 36/18 W); each wrong option's feedback repairs its misconception; U, R1 and connection locked, only R2 varied.
- Sim at 390 and 1280 px: readable, controls reachable, model assumptions behind a closed box, values are called model values.
- Worked example staged, one step per stage, units and sanity check via source power; siirto task (37 min) has three hints and real slip feedback.
- Etsi virhe and tarkistus-1 test the real misconception (U of the source in series; larger R means larger P) with feedback naming it.
- Exit ticket tests P = UI and the square law; short.
- Finnish: terms match the glossary, cases after units correct; no energy "lämmöksi" slips.
- Workload: about one lesson (2 predictions, 2 experiments, 3 tasks, 3 checks).

VERDICT: PASS
CONTENT-HASH: 8dbc2bc73505112c

## Blocking

## Polish
- lesson.md "Teho säilyy, virta muuttuu" — "se vaihtaa suuren virran suureksi jännitteeksi tai päinvastoin" is ambiguous (reads as large current becoming large voltage) — "se vaihtaa suuren virran pieneen virtaan ja pienen jännitteen suureen, tai päinvastoin" or "kun jännite kasvaa, virta pienenee samassa suhteessa".
- inquiry.json `ennuste-dc` — the prediction is revealed only by theory (`after: teoria-osa`); the sim has no DC case, so nothing the student manipulates tests it. The pysähdy in Ydinajatus asks the same question right after, which makes the prediction feel repeated. Fine for the core path; optionally add a DC/AC switch to the sim, or turn the pysähdy into a different question (e.g. what happens at the moment of switching on).
- inquiry.json `kertaus-induktio` — the retrieval item tests only rms value, while the lesson rests on induction (the other `prior` item); a one-line retrieval of "what makes a coil produce voltage" would fit the transformer better. Optional item, so only taste.
- lesson.md "Yleinen virhekäsitys" — "Siirtojännite on johtimien ja maan tai johtimien keskinäinen jännite" is hard for a first-time reader; shorten to "Siirtojännite on johtimien välinen jännite, ei johdon pituuden yli oleva jännitehäviö".
- Hook wording "Se vaatii kalliita muuntajia ja korkeita pylväitä" half-hints at the cost explanation; harmless but the question stays open, so only taste.

## Checked
- Path: prerequisite fy7-7 (rms, AC) and induction are used; Miksi question (400 kV vs 230 V) is answered by koe-1, the theory and the loss graph; goals of the slot covered, nothing beyond (three-phase kept as a short note).
- Prediction 2 can be refuted: koe-1 varies only U with P and l locked, min 3 rows; each wrong option names its misconception (halving, U²/R, unchanged) and is repaired with model values.
- The simulation (capture 1280) is readable: picture, bars with P_perille and P_h in one scale, three controls, text behind Käyttöohje / Mallin oletukset / Laskennan selitys; model values called model values.
- Figures sit beside the paragraph they explain; loss-graph legible at 390 px (labelled points, units in LaTeX); theory graph comes after the experiment, so it does not disclose the answer.
- Worked example is staged in seven steps, one idea per step, symbols before numbers, with unit and reasonableness checks; it differs from the siirto task (wind farm) and the Etsi virhe item.
- Feedback in Etsi virhe, siirto and check items repairs the error (U²/R, RI, unit slip, inverted ratio) rather than restating the answer; solutions complete.
- Exit ticket tests the two core ideas (turns ratio; I² dependence); checks: concept, calculation, explanation with observable criteria that match the question.
- Workload fits one hour (one sim, one experiment, optional items marked optional).
- Finnish and glossary terms (muuntaja, muuntosuhde, suurjännite, siirtohäviö) correct; energy into internal energy wording follows P1.
- Content hash unchanged at the end.

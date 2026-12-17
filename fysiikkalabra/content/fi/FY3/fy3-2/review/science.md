VERDICT: PASS
CONTENT-HASH: 89ccb788eb9de7bf

## Blocking

## Polish
- lesson.md:157 — the crane caption names "potentiaalienergia", which the FY3 scope note leaves to FY4 (E_p); the text at line 218 already says "Nostetun kappaleen energia kasvaa" — use the same words in the caption ("kuorman energia kasvaa").
- inquiry.json pred-1, third option feedback — "Nelinkertainen työ vaatisi, että sekä voima että matka kaksinkertaistuvat" is too narrow (a fourfold distance alone would also do it) — "esimerkiksi, että sekä voima että matka kaksinkertaistuvat".
- inquiry.json johtopaatos model — "Kokeellinen perustelu tulee oikeista mittauksista, kuten Joulen kokeesta alla" points at a table whose values are invented (source simulated, source_note) — "kuten Joulen kokeesta (alla Joulen kokeen tapaiset arvot)" or point to the theory text.
- sim.js:861 — P is printed with one decimal (120,0 W) while W has none; harmless, but the experiment tables then carry false precision; tx(P, 0) when P is an integer, as tj does.

## Checked
- Every number recomputed in one script: G = 98 N, 600/1200 J, 120/30 W, 2,0 kJ, 4,0 J (8,0 J for the error), 3× ratio of the triangle areas, 98/590/490 J, 180 J (mistakes 240, 120), 240 W (mistakes 9,6, 0,24), exit ticket 20 J, pysähdy 30 W, Joule's 1850 value 4,16 J/cal (772,692 ft·lbf/BTU), Joule table ratio ≈ 0,99 (1 %).
- Worked example: seven stages, symbolic ½F_max·s before substitution, cm→m, 2 s.f. justified, average-force check is a real check.
- Spring figure "mittakaavassa" is to scale (ticks 75,6 px per 0,05 m, 42,8 px per 10 N, apex at (0,20 m; 40 N)).
- W = Fs stated with its conditions (constant force along the motion), area rule for varying force, P = Fv only for uniform motion with the force along it; glossary agrees.
- Causality: Joule's work raises the water's internal energy (not "heat stored"); kiuas sentence follows the guardrail wording; no "lämmöksi" in student text.
- Perpendicular carrying force does no work: theory, summary, pred-3, check-c2 and figure agree; exactly one correct option in each choice, every distractor's feedback correct.
- Sim: W = Fs, P = W/t, box covers s in simulated time t (speed control pace only), area fills linearly; friction = pull stated in the model box; simState has W and P.
- exp-1 locks F, t and varies s; exp-2 locks F, s and varies t; both isolate the varied parameter, and the predictions' model values match the sim at those settings.
- Scope inside FY3 (W = Fs, graphical integration, Joule's experiment, G = mg); no work-energy theorem, cos α or E_k.

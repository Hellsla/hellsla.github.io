VERDICT: PASS
CONTENT-HASH: c1813096f85915f1

## Blocking

## Polish
- lesson.md "Lämpövoimakone toistaa liikettään", 3rd paragraph — "Verrataan kuuman lähteen ja kylmän ympäristön lämpötilaeroa kuuman lähteen lämpötilaan" is vague and unexplained for a Selkeä suomi reader — either drop it or write: "Mitä suurempi on lämpötilaero verrattuna kuuman lähteen lämpötilaan (kelvineinä), sitä suurempi osa lämmöstä voi muuttua työksi."
- Same paragraph says "Kiertoprosesseja ei tällä kurssilla lasketa", yet Koe 2 and the pV figure compute a cycle's net work (scope addition of 2026-12-08 covers it) — write "Kiertoprosessia ei lasketa tarkasti; simulaatio näyttää vain, miksi $Q_2$ ei voi olla nolla."
- inquiry.json `suunnittele` (not optional) — three options and a pair of simultaneous equations with hints is the heaviest task of the core path, next to two experiments, 20+ exercises and three checks — mark it optional or state at the start that option 3 is the challenge, so the hour stays an hour.
- inquiry.json `exp-1` — the sim computes ΔV = 2Q/(5p), so the experiment mostly confirms W = pΔV from the program's own arithmetic. It can refute the wrong options (pressure alone, final volume), which is enough, but the conclusion could say once that ΔV is a model value (it does, in the model answer); fine to keep, but add to the Mallin oletukset that ΔV follows from the gas model.
- Exp-1 "Alkutila" lists "männän paluu" and "paine p₂", which play no part in the experiment; the student may wonder whether they matter — hide them for exp-1 or add "ei vaikuta kokeeseen".

## Checked
- Path: Pohdinta (400 MW of 1000 MW, no answer given) → retrieval (optional, ΔU = Q + W sign) → two predictions with justification → two experiments → theory → staged example → tasks → checks → exit ticket. The opening question is answered in "Hyötysuhde" and the model answer.
- Both predictions can be refuted by the experiment (rows Q = 750 J, ways A/B); each wrong option's feedback names its own error (pressure alone, final volume, litres, kitka, "energia kuluu loppuun").
- Variables: exp-1 locks the return way and varies Q; exp-2 locks Q and p₂ and varies only the return way, min 2 rows. Controls are fine.
- Sim at 390 and 1280 px: picture, graph, energy bars and controls legible; text sits behind Käyttöohje, Mallin oletukset and Laskennan selitys; the lead is under 30 words.
- Figures (hero, piston, heat engine, heat pump, pV) are right after their paragraphs, uncluttered, widths to scale, and the alt texts give the numbers without hiding the point.
- Worked example has seven stages, one step each; the final stage checks the energy balance.
- Explain criteria (johtopäätös, check-3) are observable and fit the prompts; the Tarkista multiple-choice items have misconception distractors (pressure = work, heat pump as efficiency, creating energy).
- Exit ticket tests W = pΔV and η with the heat flow. Exercises are not judged here.
- Finnish and units in LaTeX are fine; the glossary terms (lämpökerroin, hukkalämpö, yhteistuotanto) are used correctly.
- The hash was identical at the start and the end.

VERDICT: FAIL
CONTENT-HASH: 25852bdd5f41d0a4

## Blocking
- [Major] fi/en/fi-easy `ratkaisu` Sijoitus/Laskeminen, both variants, 360 px — the chain is 236 px wider than its box: only "|W| = (38,4 kg · 9,81 m/s² · 3,39 m" shows; the whole subtracted kinetic-energy term is off screen with no visible scroll cue — the key step looks like mgh alone — `\left( … \right)` stops the line breaking: remove the outer parentheses in `havio-j`; in `havio-kj` also drop the trailing `\cdot 1 kJ/1000 J` factor (Muunnokset already states the conversion) or otherwise let the terms break; re-measure at 360 px.

## Polish
- [Minor] English page shows the Finnish-labelled picture until shared PR #1706 (picks .en.webp) merges; known, not a fail.
- [Minor] open solution — a long inline expression is set as its own box, so the following punctuation starts a line ("."); shared renderer behaviour (scripts/rutiini_sivu.py), for a later shared fix.
- [Minor] fi-easy `Vastaus` — "merkitsevää numeroa (tarkkuutta kertovia numeroita)"; write "(tarkkuutta kertovaa numeroa)", as kiihtyva-matka and kohtaaminen already do.
- [Minor] picture — subscripts E_k0, E_p0 are very small at 360 px; enlarge the labels if the picture is redrawn.

## Checked
- Hash run at start and end; matches. Closed cards at 360 px in fi, en, fi-easy (all capture tiles). Solutions: 25 loads per language with ?ratkaisut=1, horizontal overflow measured; open-solution sheets viewed. Feedback texts read in source only, not triggered.
- Picture: rutiini-energiahavio(.en).webp.

## Scores
illustrations 4 · typography 2 · Finnish 4 · accessibility 3

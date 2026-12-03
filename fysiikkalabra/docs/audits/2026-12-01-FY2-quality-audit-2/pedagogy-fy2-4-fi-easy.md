VERDICT: FAIL
CONTENT-HASH: ac2fc92bc145fc67
EXERCISES-HASH: 1cbb64c4124fa188
MODE: audit (full), item fy2-4 (fi-easy), lesson and exercise set; also against the Selkeä suomi rules (CLAUDE.md "Audience and language", `check_i18n` rule set; NOTES.md §12 itself not in the packet and not read). FAIL because of Major 1 (the inquiry is shared with the other languages).

## Critical
(none)

## Major
1. [Major] Inquiry koe-1 and koe-2 cannot refute ennuste-1 and ennuste-2 (same sim and logic as the Finnish and English versions). The simulation takes a constant efficiency as input ("Kullakin laitteella on mallissa vakio hyötysuhde") and shows it before any measurement; the koe-2 capture of the English twin prints "η = 5 %" in the diagram and readout. Own wording confirms it: ennuste-2 feedback "Peruste on tämä lasku, ei simulaatio. Simulaation malli olettaa hyötysuhteen vakioksi, joten se vain toistaa oletuksen." and the answer to "Hyötysuhde pienenee, koska lamppu kuumenee pidempään" is "Simulaation malli olettaa hyötysuhteen vakioksi" (the sim cannot test it). koe-1 "Simulaatio ... laskee energiat tyypillisellä hyötysuhteella, jonka se saa lähtötietona" and then asks for E_h : E_o. A prediction that the evidence cannot contradict is the gate's Blocking case. Fix as in the English report: data with a real transient, or efficiency hidden until computed.

## Minor
1. [Minor] Selkeä suomi, words not explained at first use: "verrannollinen" ("nuolen paksuus on verrannollinen energiaan"), "supistuu" ("aika supistuu"), "suhdeluku", "kuormalla" and "kuormituksesta" ("pienellä kuormalla hyötysuhde on selvästi pienempi"), "polttomoottori", "valovirta" and "aallonpituudet", "kitkassa". Only three terms are in key_concepts (hyötysuhde, hyötyenergia, häviöt). Give a short explanation at the first use ("verrannollinen eli kaksi kertaa suurempi energia, kaksi kertaa paksumpi nuoli"; "supistuu eli lyhenee pois").
2. [Minor] Selkeä suomi, long paragraph: "Hyötysuhde kertoo hyödyn osuuden" is a paragraph of about 160 words with four ideas, and holds the abstract sentence "Hyötysuhteen arvoon vaikuttaa, mikä määritellään hyödyksi ja mitkä osat lasketaan kuuluviksi laitteeseen" (in the previous section). For S2 readers split at "Sähkölämmittimessä hyöty on itse lämpö" and replace the abstract sentence by the kettle versus lamp example.
3. [Minor] Same unclear line as in the English version: "Kertominen ei muuta lukua, koska 1 % = 0,01 ja siis 100 % = 100 · 0,01 = 1" next to "0,30 · 100 % = 30 %" looks self-contradictory; say "arvo ei muutu, vain kirjoitustapa".
4. [Minor] "Sähkömoottori pääsee noin 90 %:iin, mutta lamppu ja polttomoottori jäävät selvästi alle 100 %:n" — 90 % is also below 100 %; contrast with 5 % and 25 %. Also feedback openers "Ei osu." and "Osuu." are idiomatic; "Ei pidä paikkaansa" or "Väärin." / "Oikein." are clearer for S2.
5. [Minor] Exercises as in the other languages: L3-01, L3-02 and L3-03 are plug-in two-step tasks (L3-03 repeats the figure reading of L2-09); L3-04 and L3-05 are the real level-3 reasoning. Glossary terms "hyötysuhde, hyötyenergia, häviöt" are in meta.json; confirm they are in the shared glossary (the packet for the Finnish pass listed none).

## Checked
- Same physics and stages as the Finnish lesson: opening question answered, purpose-dependent loss (lämmitin versus lamppu) met in text and Tarkista, misconceptions (energia katoaa; suuri teho = hyvä hyötysuhde) in text, in exit ticket question 3 and in tarkistus-1.
- Worked example: seven stages, one step each, symbols before numbers, units, significant figures, 10 % check.
- Sentences are mostly short, one idea each; formulas and units in LaTeX; "eeta" named at the first use of η; Sankey named "energiavirtakuvio eli Sankey-kuvio".
- Exit ticket three questions test the core idea (efficiency from energies and from powers, the "high power = efficient" misconception).
- Exercises 9/9/5, solutions complete and staged; sums rechecked in the Finnish-language twin (L3-04 3,1 times; L3-05 6,9 kWh).
- Opened: nothing new in this item; judgements on the sim rest on the sim-spec, the inquiry text and the English capture (same simulation code).

## Scores
2 Conceptual clarity 4 · 3 Pedagogical effectiveness 3 · 4 Exercise quality and variety 4 · 5 YO readiness 4 · 6 Experimental reasoning 3 · Selkeä suomi (language accessibility) 3 (terms and long paragraph above)

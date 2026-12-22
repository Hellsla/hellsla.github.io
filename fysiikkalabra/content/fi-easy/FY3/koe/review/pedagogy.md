VERDICT: PASS
CONTENT-HASH: 197cb827194b98f6

## Blocking
None.

## Polish
- k7-e task text: "Kun kivihiiltä palaa ... Kevyttä polttoöljyä palaessa vapautuu" is slightly clumsy; "kun kevyttä polttoöljyä poltetaan" reads more naturally.
- k2-b: the added gloss "Absoluuttinen nollapiste on alin mahdollinen lämpötila" is good. "Ilmapatsas" and "öljytulppa" are left unexplained, as in the Finnish original. Consider a short gloss at first use ("ilmapatsas eli putken ilmakerros").
- k1-d: the gloss "(nesteen painon aiheuttama paine)" is helpful. A few criteria sentences still use long "ja ... ja" chains (k2 d criterion 3). This is optional.

## Checked
- Structure against the approved Finnish exam: tasks.json has an identical key set. Section titles, choose rules, points, correct option indexes, answers, units, tolerances, criteria keys and points, tags, skills, links and figure ids are unchanged. Only the text, detail, intro and source_note strings differ.
- Every changed string is a rewording: shorter sentences, a few glosses (kitka "niin pieni, ettei se vaikuta", "nesteytyy eli muuttuu nesteeksi", "sovita eli piirrä suora", the U-value gloss, the lämpötasapaino and "absorboi eli ottaa vastaan" glosses). No physics or demand changed. The distractors keep their misconception ("kylmä siirtyy", "reikä pienenee", "paine kaksinkertaistuu"). The hints added to k2-b and k7-a do not name the method.
- The exam stays at the Osa 1, 2, 3 level of the Finnish version. Selkeä suomi did not simplify any demand and did not give away any answer.
- solutions.md: the line count is equal (508), the headings and step labels are identical, and every number, formula and symbol token matches the original line by line. Only sentences are split or glossed. The common-mistakes lists keep their real errors.
- figures.json: only the figure descriptions are reworded. The data in them (40 N to 3,0 m, 0/100 °C plateaus, the −273 °C intercept, the read points) matches the original, and they give the data without the answer.
- Finnish: decimal comma, LaTeX units, consistent terms (ominaislämpökapasiteetti, ominaissulamislämpö, sisäenergia). The wording is natural. practice.py check is OK and the hash is unchanged at the end.
- Delta 88.4b (fy3-k5 d): diff against the Finnish-parity branch shows only 3 lines changed (Sijoitus ≈ 51,8 m; Vastaus enintään noin 51 m; units_precision detail), with decimal comma and LaTeX units. No other mention of 52 m remains. Järkevyys (35 m + noin 17 m, 156 kPa/(947·9,81) = 16,8 m) stays compatible with 51,8 m. practice.py check FY3/koe is OK in all languages.

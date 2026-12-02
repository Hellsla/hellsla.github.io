VERDICT: PASS
CONTENT-HASH: a661cc1d34f1b0b1

Audit (fi-easy, against NOTES.md §12). Physics, numbers and 19 activities equal fi (§12.1 met). Key concepts exist in meta.json (energiantuotanto, uusiutuva energia, ...), within 3-5.

## Findings
**Major**
- Same as fi #1 (environment goal has no activity).

**Minor**
1. §12.3 not met for "suuruusluokka". `lesson.md` "Suuruusluokat": "Yhden voimalan teho voi olla tuhat kertaa suurempi kuin toisen. Siksi suuruusluokkia vertaillaan kymmenen potensseilla." The NOTES example word is never explained; "logaritminen" appears only in the aria-label. Add: "Suuruusluokka kertoo luvun koon suunnilleen: se on lähin kymmenen potenssi."
2. Same as fi #2, and worse: "Pisteiden välimatka kertoo siis, montako kertaa teho kasvaa kymmenkertaiseksi." is circular for an S2 reader.
3. Check titles in `inquiry.json` run "1. Käsite", "2. Nimellisteho ja tuotanto", "3. Ominaisuudet eivät sulje toisiaan pois", "2. Laskutehtävä", "3. Selitä ja vertaile": numbers repeat (fi has 4 and 5). Renumber 4 and 5.
4. Words unexplained at first use: "säilyy" (Ydinajatus), "hukkalämpö" (Tiivistelmä), "perusvoima" (table; only fi-style gloss "yleensä tasaisesti ajettava"), "merkitsevää numeroa" (example Tulos). Add short "eli" glosses (§12.3).
5. Positive: "Karkausvuodessa eli vuodessa, jossa on 366 vuorokautta", "rinnastetaan eli käsitellään samalla tavalla kuin" and split short sentences work well; instructions in Tutki and feedback are one action per sentence.
6. Same as fi #3 and #5.

## Checked
fi-easy lesson.md in full, inquiry.json diff against fi (feedback and prompts reworded into shorter sentences; same numbers), key_concepts in meta.json, check titles. Captures not opened.

## Scores
- 2: 4. Short sentences and glosses aid clarity; suuruusluokka and a few words unexplained.
- 3: 4. Same path as fi; activities unchanged.
- 4: 4. Same tasks; renumbering slip.
- 5: 4. Same as fi.
- 6: 4. Same as fi.

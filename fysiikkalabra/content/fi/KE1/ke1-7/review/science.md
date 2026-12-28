VERDICT: FAIL
CONTENT-HASH: 34bf5220bc4c47cd

## Blocking
- lesson.md:409 — **B** — "Alkuaineen moolimassa on lukuarvoltaan käytännössä sama kuin jaksollisen järjestelmän atomimassa" pätee vain, kun lasketaan atomeja. Alkuaineilla O₂, N₂, H₂ ja Cl₂ hiukkanen on molekyyli: M(O₂) = 32,00 g/mol. Teoria ei sano tätä missään, vaikka check-1 ja L1-02 kysyvät sitä (guardrails §3: sano, tarkoitetaanko atomeja vai molekyylejä) — korjaus: "Alkuaineen atomien moolimassa on …" ja lisäys "Happikaasun hiukkanen on O₂-molekyyli, joten M(O₂) = 2 · 16,00 g/mol = 32,00 g/mol."
- inquiry.json:13 — **B** — "Ioni on atomi, jolla on sähkövaraus" pätee vain yksiatomisiin ioneihin. Luvun omissa aineissa on moniatomisia ioneja (OH⁻ aineessa Ca(OH)₂, SO₄²⁻ aineessa CuSO₄ · 5 H₂O) — korjaus: "Ioni on atomi tai atomiryhmä, jolla on sähkövaraus (yläkoulu)".

## Polish
- inquiry.json:230 — mallivastaus sanoo "atomien lukumäärä", mutta kokeessa 1 on aina mukana vesi (molekyylejä) ja valittavissa ruokasuola (kaavayksiköitä) — "hiukkasten lukumäärä".
- lesson.md:67 — "Lukua sanotaan Avogadron vakioksi", mutta vakiolla on yksikkö 1/mol — esimerkiksi "Hiukkasten lukumäärä moolia kohti on Avogadron vakio"; sama sanaston kohdassa *mooli*.
- lessons/KE1/ke1-7/answers.py:2 ja lesson-answers.py:1 — "as in the YTL/MAOL tables" on varmistamatta: MAOL-taulukko ei ole repossa, ja guardrails §4 vahvistaa YTL:n tekstistä vain H, C, N ja O — kirjoita "IUPAC; MAOL-vertailu avoinna".

## Checked
- Laskin itse omilla kaavoilla: esimerkki 13,877 mol ja 8,357 · 10²⁴; M(sakkaroosi) 342,30; M(Ca(OH)₂) 74,10; siirto 8,766 g; NH₃ 3,61 · 10²³; koti 5,55 mol, 0,248 mol, suhteet 1,18 ja 22,4. Kaikki täsmäävät.
- Virheiden arvot 0,00257; 3,45; 1,2 · 10²³; 0,6 vastaavat palautteitaan.
- Simulaation koodi: n = m/M, N = nN_A, piste 10²² molemmissa; 10 g: Al 22 ja Fe 11 pistettä; 0,50 mol: 30 pistettä kaikilla.
- Kokeet 1 ja 2 muuttavat vain vasemman aineen; ennusteen oikea vaihtoehto seuraa kokeesta.
- Monivalinnoissa on täsmälleen yksi oikea; muut ovat vääriä ja palautteet oikein.
- Kuvat: 18,02; 12,01; 58,44; 342,3 g; muuntokaavion suunnat; NaCl-hila ja kaavayksikkö oikein.
- Kaavat, ionien varaukset ja kidevesi oikein; reaktioyhtälöitä ei ole.
- Laajuus: LOPS "ainemäärä ja konsentraatio"; konsentraatio luvussa ke1-8, ei stoikiometriaa.
- Kotitutkimus noudattaa rajausta B 1139 (vesi, sokeri, talousvaaka). **Opettaja hyväksyy valmiin ohjeen ennen julkaisua; en hyväksy sitä.**
- Avoinna opettajalle (B 1139): atomimassojen vertailu MAOLin taulukkoon (Na, Al, S, Cl, Ca, Fe, Cu).

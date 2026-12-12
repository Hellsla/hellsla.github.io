VERDICT: PASS
CONTENT-HASH: 2e1d7425ec994762

## Blocking
None.

## Polish
- Keitin 800–899 W on tavalliseen vedenkeittimeen (noin 2 kW) nähden pieni, mutta matkakeittimelle mahdollinen. (Ennallaan.)

## Checked
- Kierros 2 (delta). `rutiini-hash` alussa ja lopussa sama: 2e1d7425ec994762.
- Kierroksen 1 Polish korjattu: Pt-J/moottori on nyt "Sen sähköteho on" (fi, fi-easy, en). Pt-min-ei-kumpaakaan on nyt "eikä tulosta ole muunnettu kilojouleiksi", eikä enää väitetä W·min-tuloa jouleiksi. "Kysytty yksikkö on kilojoule" on täsmällisempi kuin ennen.
- Kontekstin ulkopuolinen UIt-testi on vaihdettu: 7,5 V · 1,4 A · 160 s = 1680 J → 1,7 kJ. Laskin itse; t = 160 s on vastuksen arvoalueella.
- Tuore paketti: laskin kaikki 1200 riviä ja jokaisen virhearvon omilla kaavoillani (Pt, Pt/1000, 60Pt/1000, UIt/1000; virheet P, P + t, Pt, P/t, 60Pt, Pt/1000, UI, Ut/1000). Poikkeamia 0. Kaikki 36 testiä täsmäävät.
- Vaihteluvälit: Pt-J 120–539 J; Pt-kJ ja Pt-min 3,60–107 kJ; UIt 0,50–3,6 kJ. Ei järjettömiä arvoja.
- `physics_phrases.py`: 0 osumaa kolmella kielellä.

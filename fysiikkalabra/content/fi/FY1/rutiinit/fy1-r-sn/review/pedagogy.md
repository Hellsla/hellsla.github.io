VERDICT: PASS
CONTENT-HASH: 730ce4b24a881528

## Blocking
None.

## Polish
- `pyorista-3`, konteksti `rata`: alue ulottuu arvoon 99.999, jolloin kolmen merkitsevän vastaus on `100` (rivi #0299). Ratkaisu sanoo "vastauksessa on 3 merkitsevää numeroa", vaikka `100` on merkitsevien numeroiden osalta monitulkintainen, ja juuri tästä generaattori pudottaa ≥ 1000 -arvot. Yläraja esim. 99.949 poistaisi tapauksen (pyorista-2:ssa raja 94.99 on jo näin tehty).
- `rata`: "mitattu pituus" viidellä merkitsevällä (47.846 m) on epäuskottavan tarkka juoksuradalle. Konteksti palvelee kuitenkin pyöristystä, joten pelkkä viimeistelyasia (esim. kolme tai neljä merkitsevää).
- `tulo`: Järkevyys-vaihe kehottaa arvioimaan päässä, mutta ei näytä arviota luvuin; opettaisi taitoa paremmin, jos arvio ($\approx 3\cdot 2$) olisi näkyvissä.
- Laskuri "Heti oikein: 0/4" on neutraali, mutta ensimmäisellä virheellä se näyttää 0/4; ei ongelma, ei painetta.

## Checked
- Taito: yksi taito (merkitsevät numerot), neljä varianttia (pyöristys 3 ja 2, tulo, osamäärä) palvelevat fy1-2/fy1-3:n tavoitetta; ei kuormitusta. Neljäs osa (montako merkitsevää) jätetty pois ja kirjattu.
- Vaihtelu: arvoalueet pitävät rakenteen samana (3 sn × 2 sn, vastaus < 1000, nopeus 1,0–12 m/s); vain luvut ja konteksti vaihtelevat. Rivitiedoston alku, ääriarvot ja pistokokeet luettu; ei vahingossa vaikeita arvoja paitsi yllä oleva rivi.
- Lukukokemus: tilanne ensin, kysymys omana lauseenaan fi, fi-easy ja en (luettu fi ja fi-easy kokonaan; kaappaus fi-easy 360 px: ei leikkautumista). fi-easy lyhyet lauseet.
- Palaute: virheillä (osamaara-kerrottu, -kaanteinen) nimetty tapahtunut lipsahdus ja sääntö, ei vastausta eikä syyttävää sävyä; "Yritä uudelleen" säilyy; `sn_huomautus` T7.
- Ratkaisu: sääntö 7:n seitsemän vaihetta, sääntö/periaate opettaa taidon ("loppunolla kuuluu vastaukseen" hyvä).
- Ei ajastinta, pistettä tai vertailua. Toisto: 300 riviä / 4 varianttia, ei lähellä toisiaan.
- Hash alussa ja lopussa 730ce4b24a881528.

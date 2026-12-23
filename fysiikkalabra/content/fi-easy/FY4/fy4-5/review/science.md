VERDICT: FAIL
CONTENT-HASH: 2789fa00b18b1e46

## Blocking
- lesson.md:39 — **B** (ehto puuttuu): "Jokainen pinta, jota kappale koskettaa, aiheuttaa tukivoiman ja kitkan." Väite on yleinen, mutta kitka syntyy vain, kun kappale liukuu tai pyrkii liukumaan pinnan suhteen. Lause on ristiriidassa luvun oman kuvan "suunnat" (lattialla lepäävä laatikko ja kattoa vasten painuva pallo: ei kitkaa), check-1:n kirjan ja simulaation kitkattoman jään kanssa. Ohjetta seuraava opiskelija piirtää lepäävään kirjaan keksityn voiman. Suomenkielisessä luvussa kohta on luettelo etsittävistä voimista, ei väite. — Korjaus: "Jokainen pinta, jota kappale koskettaa, voi aiheuttaa tukivoiman ja kitkan. Kitka syntyy vain, kun kappale liukuu tai yrittää liukua pinnan suhteen."

## Polish
- lesson.md:39 — "Ilma tai vesi aiheuttaa vastuksen ja nosteen": samassa korjauksessa "voi aiheuttaa", koska paikallaan olevaan kappaleeseen ei vaikuta vastusta ja vaihe 3 rajaa ilmanvastuksen piirtämistä.
- inquiry.json:123 — "vetämällä sen kärkeä": työnnössä tartuntakohta on nuolen alkupäässä, koska nuoli päättyy kahvan kulmaan; "nuolen vapaata päätä" sopii molempiin.

## Checked
- Omilla kaavoilla laskettu esimerkki: 2,961 m/s², 71,83 N, T_y 45,9 N, ilman kitkaa 5,46 m/s².
- Laskettu koe 1 (F_y 50 N, N 146,2 N), ennusteiden palautteet, jousivaaka 4,886 N, kala 22,62 N, kyltti 51,22 N, check-3 52,0 N ja 147,7 N sekä virhearvot. Kaikki täsmäävät.
- Simulaatio ajettu fi-easy-esikatselussa kulmilla 0°, 30° ja 60°: vedossa N = 196,2, 146,2 ja 109,6 N, työnnössä 196,2, 246,2 ja 282,8 N; a = 5,0, 4,33 ja 2,5 m/s².
- Pulkka ei nouse jäästä: N on vähintään 48 N.
- Rakenna itse -tila vertaa voimia, suuntia ja pituusjärjestystä malliin oikein; kitka ja "liikevoima" hylätään.
- Uudet testit eivät löysennä fysiikan tarkistuksia; |F_y|:n piilotus ei muuta `simState`-arvoja.
- Kokeissa muuttuu vain kulma.
- Jokaisessa valinnassa on yksi oikea vaihtoehto, ja palautteet ovat oikein.
- Voimakuviot katsottu: suunnat, pituussuhteet ja vaikutuskohdat ovat oikein.
- Hero-kuva vastaa uutta kuvausta.

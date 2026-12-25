VERDICT: PASS
CONTENT-HASH: 98b00389d5f34997

## Blocking
(none)

## Polish
- rutiinit/FY1/fy1-r-sn.json, `osamaara` — sama tulkintakysymys jää matkaan: kahdeksalla rivillä (#0100, #0101, #0152, #0200, #0201, #0259, #0298, #0299) s on 200, 300, 500 tai 600 m, ja testissä s = 600. Säännön mukaan (B 1027) kokonaisluvun loppunollat eivät yleensä ole merkitseviä, mutta ratkaisu sanoo epätarkimmassa luvussa olevan kaksi. Asiayhteys voi tehdä nollista merkitseviä, joten ei estä. Korjaus: rajoitteet s != 200, 300, 400, 500 ja 600.
- `tulo`, Järkevyys (aiemmalta kierrokselta, ennallaan): neljällä rivillä vastaus on sama kuin raja; "tai yhtä suuri kuin toinen niistä" poistaisi epäselvyyden.

## Checked
- Delta: `osamaara`-variantin rajoitteet t != 50, 60, 70, 80 ja 90 sekä kolme käsin laskettua testiä. Tekstit eivät muuttuneet.
- Testit omalla laskulla: 99,9 : 51 = 1,959 → 2,0; 399 : 51 = 7,824 → 7,8; 600 : 51 = 11,76 → 12. Kaikki täsmäävät. Myös 87,5 : 61 → 1,4 ja 345 : 73 → 4,7.
- Paketin kaikki 1200 riviä laskettu omalla skriptillä (Decimal, puolikas ylöspäin): vastauksissa 0 poikkeamaa. `osamaara`-rivien virhearvot (tulo ja käänteisluku) täsmäävät.
- Yhdelläkään rivillä t ei ole 50, 60, 70, 80 tai 90; t on 51–99 s. Aiemman raportin huomio ajasta 50 s on korjattu.
- Nopeudet 1,1–12 m/s sopivat kävelijälle, juoksijalle ja pyöräilijälle; rajat 1,0 ja 12 pitävät.
- Hash sama alussa ja lopussa.

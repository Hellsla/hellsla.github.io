# Rutiiniharjoitukset-laatan kuvake (työjono 46.9, opettaja 2026-12-13)

Laatta rakennetaan `scripts/build.py` `end_tiles()`issä (`rutiini_built`-kursseille) ja sai nyt oman kuvan
`assets/shared/module-end/rutiini.svg`: sama 1200×600-pohja (seinä + pöytä), sama viivapaksuus (`#1f2933`, 3 px) ja samat värit
kuin `deck`, `exam`, `challenge`, `goals` ja `coach`; ei tekstiä; `aria-hidden` lisätään `end_img()`issä kuten muillakin
(laatan nimi on linkin teksti). Yksi jaettu tiedosto, ei kurssikohtaisia kopioita.

Kuvat: `*-ennen.png` (laatta ilman kuvaa) ja `*-jalkeen.png`, 1280 px ja 360 px. FY1 on oikea sivu. FY3:n kuvissa laatta on lisätty
sivun HTML:ään käsin (vain FY1:llä on vielä PASS-pohjia, ja FY9 on paikallinen kurssi, jonka sivu ei käytä `end_tiles()`iä), ja se on
ruudukon alussa, kun oikea paikka on Haastetehtävien jälkeen.

FY9 (46.9, osa 2): FY9 on paikallinen kurssi, jolla ei ole `end_tiles()`-ruudukkoa. Sen rutiinisivu `FY9-rutiinit.html` rakennetaan nyt samasta
`rutiini_sivu`-koodista (13 PASS-pohjaa, 69.6a), ja kurssisivun aloituslohkon hiljaiseen linkkirivin (`valmentaja.row_html`) tulee linkki
"Rutiiniharjoitukset" pienellä viivakuvakkeella (ei laattaa, ei uutta kuvatiedostoa). Kuvat: `FY9-linkki-1280.png`, `FY9-linkki-360.png`.

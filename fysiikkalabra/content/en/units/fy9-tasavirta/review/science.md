VERDICT: PASS
CONTENT-HASH: 5a9fadec88faa789

Delta-katselmointi 2026-12-23 (muutokset 0bdb018c → yhdistetty versio); muuta sisältöä ei arvioitu uudelleen.

## Blocking
- Ei estäviä.

## Polish
- Ei huomautettavaa.

## Checked
- s2 b: 10,4 Ah / 7,5 A = 1,387 h ja 20 km/h · 1,387 h = 27,7 km; pisteytys ja ratkaisu käyttävät samaa lukua (1,39 h antaisi 27,8 km). Vanhaa arvoa 1,39 h ei ole jäljellä.
- Kuva piiri, uusi pohja ja koodi katsottu: lähde E ja R_s ovat katkeamattomasti sarjassa, pitkä levy (+) on ylhäällä ja virta kulkee plusnavasta R:n kautta miinusnapaan.
- Kielet: muuttuneissa tehtävissä kaikki luvut (ratkaisut ja tasks.json) vertailtu koneellisesti suomeen, ei eroja; muuttuneet väitteet ja kuvien vaihtotekstit vastaavat lähdettä.
- Aiemmin tarkistettu: Energia on nyt W ja lähdejännite E kaikissa muuttuneissa kohdissa (keitin, varaajan häviöt, suihku) vihjeissä, ratkaisuissa ja pisteytyksessä, kuten teoria sanoo.
- Aiemmin tarkistettu: Keitin: 2,2 kW · 6,0 h = 13,2 kWh ja aW = 2,09 €. Varaaja: 1600 Wh / 24 h = 66,7 W ja 0,14 €/kWh · 584 kWh = 81,8 €. Suihku: 4190 · 80 · 25 J = 8,38 MJ = 2,33 kWh. Oikein.
- Aiemmin tarkistettu: Tunnistuskaavion vaihtoteksti sanoo nyt ”emf E” kaikissa kolmessa asettelussa, kuten teoria.
- Aiemmin tarkistettu: Lisäkorjaus bd04c4f4 → 2d2e4b29: lopputarkistuksen vastaus (W = Pt = 1,5 kW · 4,0 h = 6,0 kWh) ja s6 d:n pisteytys (W = 8,38 MJ = 2,33 kWh) käyttävät nyt W:tä; ensimmäinen tarkistus ei löytänyt näitä kahta E:tä. Kaikki E:t on nyt haettu puretusta JSON-tekstistä ja md-tiedostoista: jokainen on lähdejännite.

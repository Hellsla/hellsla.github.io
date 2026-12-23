VERDICT: PASS
CONTENT-HASH: 72a4334770064faa

Delta-katselmointi 2026-12-23 (muutokset 6415fca8 → bd04c4f4); muuta sisältöä ei arvioitu uudelleen.

## Blocking
- Ei estäviä.

## Polish
- Ei huomautettavaa.

## Checked
- Energia on nyt W ja lähdejännite E kaikissa muuttuneissa kohdissa (keitin, varaajan häviöt, suihku) vihjeissä, ratkaisuissa ja pisteytyksessä, kuten teoria sanoo.
- Keitin: 2,2 kW · 6,0 h = 13,2 kWh ja aW = 2,09 €. Varaaja: 1600 Wh / 24 h = 66,7 W ja 0,14 €/kWh · 584 kWh = 81,8 €. Suihku: 4190 · 80 · 25 J = 8,38 MJ = 2,33 kWh. Oikein.
- Muuttuneet kohdat vastaavat suomenkielistä lähdettä: samat luvut, tunnukset ja väitteet.
- Tunnistuskaavion vaihtoteksti sanoo nyt ”emf E” kaikissa kolmessa asettelussa, kuten teoria.
- Lisäkorjaus bd04c4f4 → 2d2e4b29: lopputarkistuksen vastaus (W = Pt = 1,5 kW · 4,0 h = 6,0 kWh) ja s6 d:n pisteytys (W = 8,38 MJ = 2,33 kWh) käyttävät nyt W:tä; ensimmäinen tarkistus ei löytänyt näitä kahta E:tä. Kaikki E:t on nyt haettu puretusta JSON-tekstistä ja md-tiedostoista: jokainen on lähdejännite.

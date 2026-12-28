# FY1: kaksikielinen sanastopalkki (työjono 122)

Lisätty `content/en/FY1/<luku>/kalvot_sanasto.json` luvuille fy1-1, fy1-2 ja fy1-4…fy1-8 (fy1-3 oli valmis).
Palkki näkyy vain EN+FI-versiossa. FI- ja EN-kalvoja, kuvia, skriptejä ja tyylejä ei muutettu.
`sanasto.json`: 112 uutta termiä yhtenä lohkona tiedoston lopussa; vanhojen sisältöä ei muutettu.

## Kuvat
- `fy1-<n>-kaikki.jpg`: kaikki EN+FI-kalvot, 1920 × 1080, kaikki vaiheet näkyvissä.
- `suomennos-T-fy1-1-kalvo3.png`: suomennos näppäimellä T.
- `termit.md`: kalvo, askel, englanti, suomi ja tiedosto.

## Luvut

| esitys | kalvoja | termirivejä | pareja / kalvo (keskiarvo · enintään · kalvoja ilman) |
|---|---|---|---|
| fy1-1 | 16 | 47 | 2,9 · 4 · 0 |
| fy1-2 | 16 | 41 | 2,6 · 4 · 0 |
| fy1-4 | 16 | 38 | 2,4 · 4 · 2 |
| fy1-5 | 16 | 37 | 2,3 · 4 · 1 |
| fy1-6 | 15 | 33 | 2,2 · 4 · 1 |
| fy1-7 | 15 | 43 | 2,9 · 4 · 2 |
| fy1-8 | 16 | 45 | 2,8 · 4 · 1 |

## Tarkistukset
- `test_oppituntikalvot.py --deck fy1-<n>`: kaikki seitsemän läpi, 0 virhettä.
- Varoitukset "noin puolet kalvosta tyhjää": fy1-2 kalvo 7, fy1-6 kalvo 13, fy1-7 kalvo 14.
- Kaikki kalvot katsottu koontikuvista: ei päällekkäisyyksiä eikä leikkautunutta tekstiä.

## Huomiot
- Symboliluettelon teksti on pientä jo englanninkielisessä esityksessä. Siinä korostettu termi (33,8 px) ei
  läpäise 36 px:n rajaa, joten sellaiset parit on jätetty pois tai siirretty myöhempään tekstiin
  (fy1-1 kymmenpotenssi, fy1-2 valo, fy1-4 yhtalo, fy1-5 kaava, fy1-6 kaava, fy1-7 kaava). Korjaus vaatisi CSS-muutoksen.
- Sivustolla sana on vain taivutettuna tai yhdysmuodossa: "yhteensopiviin yksiköihin", "vakioitavat muuttujat",
  "gravitational-wave detector".

## Epävarmat
- **source criticism – lähdekritiikki**: sivustolla vain "lähdekriittisesti"; jätetty pois palkista.
- **speed**: fy1-5:n englanninkielinen teksti käyttää sanaa sekä nopeudesta että vauhdista, ja fy1-4:ssä
  "speed" on suomeksi "nopeus". Palkissa on vain "speed – vauhti" kohdissa, joissa suomi sanoo vauhti; muualla
  sanaa ei ole palkissa.
- **gravity**: fy1-1:n vuorovaikutuksissa "gravity – gravitaatio" (uusi id `gravitation`); vanha
  `gravity-force` on "painovoima". Kootessa kannattaa tarkistaa, että molemmat halutaan.

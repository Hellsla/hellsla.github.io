# FY6: sanastopalkki EN+FI-kalvoille (työjono 122)

Jokaisella 16 luvulla on nyt `content/en/FY6/<luku>/kalvot_sanasto.json`. Palkki näkyy vain EN+FI-versiossa.
Suomen- ja englanninkielisiin esityksiin, `kalvot.json`-tiedostoihin, kuviin, skripteihin ja tyyleihin ei koskettu.
Termivalinnat ja ulkoasu odottavat hyväksyntää.

## Kuvat
- `fy6-N-kaikki.jpg`: esityksen kaikki EN+FI-kalvot, kaikki vaiheet näkyvissä.
- `suomennos-T-fy6-10.png`: kalvo suomennettuna (T-näppäin).
- `termit.md`: kaikki termirivit (kalvo, askel, englanti, suomi, lähde).

## Luvut
| | |
|---|---|
| kalvoja | 251 |
| kalvoja, joilla on palkki | 244 |
| termirivejä | 557 |
| eri termejä | 154 |
| uusia termejä `sanasto.json`-tiedoston lopussa (yhtenä lohkona) | 143 |
| termejä kalvolla enintään | 4 |

## Tarkistukset
- `test_oppituntikalvot.py --deck` jokaiselle 16 esitykselle: 0 virhettä viimeisellä ajolla.
  Jäljellä olevat WARN-rivit (puoliksi tyhjä kalvo) tulevat myös FI- ja EN-esityksistä.
- Silmämääräinen: kaikki koontikuvat käyty läpi; päällekkäisyyksiä tai leikattua tekstiä ei näkynyt.
- Koko sivustoa ei rakennettu, eikä selaimen kokoruututilaa testattu.

## Ilman palkkia (7 kalvoa)
| kalvo | syy |
|---|---|
| fy6-1, 5 (merkit) | pelkkä piirrosmerkkikuva |
| fy6-13, 2 (herata) | ei opiskelijalle uusia termejä |
| fy6-13, 4 (kapasitanssi) ja 6 (levy) | palkki kutisti symboliluettelon alle 36 px:n |
| fy6-14, 2 (miksi) | ainoa ehdokas olisi ollut LED – LED |
| fy6-14, 8 (etuvastus) | sama 36 px:n raja |
| fy6-15, 12 (keho) | sama 36 px:n raja |

Samasta syystä kalvoilla fy6-2, 12 (virheraja) ja fy6-15, 4 (kaava) on vain yksi termi.

## Ajatusviiva yksin rivin lopussa
Neljällä neljän termin kalvolla viiva jää englanninkielisen sanan perään ja suomi siirtyy seuraavalle riville
(1920 × 1080). Korjaus vaatisi tyylimuutoksen tai yhden termin poiston, joten niitä ei korjattu.
- fy6-3, kalvo 4
- fy6-6, kalvo 1
- fy6-10, kalvo 7
- fy6-14, kalvo 4

## Epävarmat (tarkista)
Koneellinen haku löysi jokaisen suomenkielisen sanan vartalon sivuston teksteistä. Nämä ovat silti tulkintoja:
- `polarised – polarisoitunut`: sivusto käyttää verbiä ("molekyylit polarisoituvat").
- `in parallel – rinnan`: luvun 6.2 kytkentäohjeissa sivusto käyttää myös muotoa "rinnalle".
- `in series – sarjaan`: joissakin lauseissa sivustolla on "sarjassa".
- `conductor – johde` on uusi tunnus (`conductor-material`); vanha `conductor – johdin` tarkoittaa johdinta.
- `battery cell` on luvussa 6.1 `paristokenno` ja luvussa 6.9 `akkukenno`, kuten suomenkielisillä kalvoilla.

## Muuta
- LED jätettiin palkista pois, koska sana on sama molemmilla kielillä.
- Luvulla 6.9 (kalvo 2) `charger – laturi` on toinen termi myös siksi, että testin oma istutetun virheen
  tarkistus ("too wide") kaatuu, jos esityksen ensimmäisellä askeleellisella kalvolla on vain yksi termi.
  Tämä on testin rajoitus (`scripts/test_oppituntikalvot.py`, `bar_faults`).

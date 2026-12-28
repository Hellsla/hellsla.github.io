# Sanastopalkki FY2:n EN+FI-kalvoille (työjono 122)

Uutta: `content/en/FY2/<luku>/kalvot_sanasto.json` (8 esitystä) ja 56 termiä `assets/shared/oppituntikalvot/sanasto.json`-tiedoston lopussa.
Suomen- ja englanninkielisiin esityksiin, kuviin ja muuhun sisältöön ei ole koskettu.

## Kuvat
- `fy2-N-kaikki.jpg`: esityksen kaikki EN+FI-kalvot, kaikki vaiheet näkyvissä.
- `suomennos-T-fy2-7-havio.png`: suomennosnäkymä (T).
- `termit.md`: kalvo, askel, englanti, suomi ja lähde.

## Luvut
| esitys | kalvoja | termirivejä | kalvoja ilman palkkia | enintään kalvolla |
|---|---|---|---|---|
| fy2-1 | 15 | 38 | 1 | 4 |
| fy2-2 | 14 | 17 | 3 | 3 |
| fy2-3 | 14 | 21 | 0 | 3 |
| fy2-4 | 15 | 25 | 3 | 4 |
| fy2-5 | 13 | 18 | 2 | 3 |
| fy2-6 | 16 | 26 | 1 | 3 |
| fy2-7 | 15 | 25 | 3 | 4 |
| fy2-8 | 16 | 24 | 2 | 3 |

## Tarkistukset
`test_oppituntikalvot.py --deck fy2-1 … fy2-8`: kaikki läpi (0 virhettä). Jokainen kalvo katsottu koontikuvista:
päällekkäisyyksiä tai leikkautumia ei näkynyt.

## Huomiot
- Kolmella symboliluettelokalvolla (fy2-4 `kaava`, fy2-5 `lampoarvo`, fy2-8 `kaava`) ei ole palkkia: palkin kanssa
  luettelon teksti jäi alle 36 px:n rajan (33,8 px). Näiden kalvojen termit näkyvät esityksen muilla kalvoilla.
- Pitkät termit menevät kahdelle riville; fy2-8 `kasvihuone` -kalvolla viiva jää englanninkielisen sanan rivin loppuun
  (yhteisen CSS:n käytös, ei muutettu).
- Ennustekalvoilla, joiden sana paljastaisi vastauksen tai ei ole tarpeen, palkki on tyhjä.

## Epävarmat (opettajan katsottavaksi)
Kaikki suomenkieliset sanat löytyivät koneellisella haulla sivuston FY2-teksteistä tai sanastosta. Haku ei todista,
että sivusto esittää ne käännösparina.
- current – sähkövirta: FY2:n kalvoteksti sanoo pelkän "virta".
- pumped-storage station – pumppuvoimala
- base load – perusvoima
- weather-dependent – säästä riippuva

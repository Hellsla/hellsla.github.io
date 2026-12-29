# FY4: sanastopalkki EN+FI-kalvoille (työjono 122)

Opettaja 2026-12-28: "haluan sanastopalkin vain noihin en+fi kursseihin", "Kaikkiin lukuihin" (B 1125).
Palkki lisättiin FY4:n 16 lukuun (fy4-1–3 ja 5–17; fy4-4:ssä se oli jo). Suomen- ja englanninkieliset esitykset,
kuvat, koodi ja tyylit ovat ennallaan.

## Tiedostot
- `<esitys>-kaikki.jpg`: esityksen kaikki EN+FI-kalvot, kaikki vaiheet näkyvissä (1920 × 1080).
- `fy4-5-T-nakyma.png`: kalvo suomennettuna näppäimellä T.
- `termit.md`: kalvo, askel, englanti, suomi ja lähdetiedosto.

## Luvut
Ensimmäinen erä (15 lukua, ilman fy4-3:a):
- 226 kalvoa, palkki 225:llä; 644 termiriviä, 107 eri termiä.
- `sanasto.json`: 93 uutta termiä tiedoston lopussa yhtenä lohkona; vanhoja ei muutettu.
- Termejä kalvoa kohti keskimäärin 2,6–3,1, enintään 4.

## Tarkistukset
- `test_oppituntikalvot.py --deck` kaikille 15 esitykselle: 0 virhettä; `--shard common`: 949 läpi, 0 virhettä.
- Kaikki kalvot katsottu koontikuvista: päällekkäisyyksiä tai leikattua tekstiä ei näkynyt.
- Sanahaku: kumpikin sana löytyy sivuston teksteistä. Se ei todista, että sanat on siellä esitetty parina.

## Pois jätetyt (tyyliä ei muutettu)
Palkin kanssa symboliluettelo pienenee (`.sym` 0,86 em), ja korostettu termi jäi siinä alle 36 px. Siksi
luettelossa esiintyvät termit jätettiin palkista:

| kalvo | pois jätetty |
|---|---|
| fy4-1 nopeus | average velocity |
| fy4-2 yhtalot | initial velocity, acceleration |
| fy4-7 kaavat | zero level, speed |
| fy4-15 vesiteho | flow rate, head, efficiency |
| fy4-15 tuuliteho | efficiency, swept area |

- fy4-13 **veto** (kalvo 14): ei palkkia, koska palkin kanssa sisältö leikkautui.
- fy4-1 otsikko: "(t, x) graph" pois, koska suomen sana katkesi kesken. fy4-15 esim1: "density" pois samasta syystä.

## Ajatusviiva yksin rivin lopussa (1920 × 1080, mitattu selaimessa)
| esitys | kalvot (järjestysnumero) |
|---|---|
| fy4-5 | 5, 12 |
| fy4-6 | 8, 11, 12 |
| fy4-8 | 1 |
| fy4-9 | 1 |
| fy4-10 | 1 |
| fy4-13 | 1, 4 |
| fy4-15 | 1, 15 |

Sanaparit ovat luettavia. Korjaus vaatisi tyylimuutoksen.

## Epävarmat (opettajan katsottavaksi)
| pari | miksi |
|---|---|
| speed – vauhti | osa suomenkielisistä kalvoista voi sanoa samassa kohdassa "nopeus" |
| slope – kalteva taso (fy4-6) | otsikossa "inclined plane"; muualla "slope – kulmakerroin" on eri termi |
| floating – kelluminen, sinking – uppoaminen | teksti käyttää enimmäkseen verbejä float ja sink |
| meet – kohdata | verbi, ei suure |
| maximum static friction – lähtökitka | sivusto käyttää myös muotoa "täysin kehittynyt lepokitka" |

## fy4-3 lisätty jälkikäteen
Luku jäi ensimmäisestä erästä pois, koska luvut poimittiin `kalvot_enfi.json`-tiedoston perusteella, eikä fy4-3:lla
sellaista ole. Sillä on silti EN+FI-esitys (`BILINGUAL` tiedostossa `oppituntikalvot.py`).
- 16 kalvoa, palkki jokaisella. Uudet termit: rolling resistance – vierimisvastus, contact force – kosketusvoima,
  magnitude – suuruus. Ajatusviivaa ei jäänyt yksin rivin lopussa.
- `test_oppituntikalvot.py --deck fy4-3`: 796 läpi, 0 virhettä; `check_i18n.py --lesson fy4-3`: 0 virhettä.

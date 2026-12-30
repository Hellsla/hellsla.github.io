# FY9:n tunnistuskaaviot tiiviiksi (työjono 67.2 ja 67.3): ehdotus opettajalle (2026-12-22)

Vain ehdotus: yksikään sivu ei muutu tässä PR:ssä. Malli on 67.1 (#1155; `docs/audits/2026-12-06-fy9-kaavio-67-1/`).

## Lähtötilanne

- **67.2 on jo piirretty ja hyväksytty** (B 377, 2026-12-12: "tunnistuskaavio on hyvä"; B 435 kohta 2: "→ lähtökitka"
  ja 18 kuvaa). Työ on PR:ssä #1333, jota ei ole yhdistetty. Sitä ei ole piirretty uudelleen; alla olevissa kuvissa
  "Uusi" on #1333:n hyväksytty kuva.
- **67.3 on uutta**: fy9-lampo, -aallot, -sahkokentta, -tasavirta, -magnetismi-valo ja -moderni, 51 riviä kuvakkeineen.

## Kuvat (vasemmalla nykyinen, oikealla uusi; fi)

| Jakso | Erä | 390 px | 1280 px |
|---|---|---|---|
| fy9-mittaaminen | 67.2 (hyväksytty, #1333) | [390](mittaaminen-390.png) | [1280](mittaaminen-1280.png) |
| fy9-kokeellisuus | 67.2 (hyväksytty, #1333) | [390](kokeellisuus-390.png) | [1280](kokeellisuus-1280.png) |
| fy9-voimat | 67.2 (hyväksytty, #1333) | [390](voimat-390.png) | [1280](voimat-1280.png) |
| fy9-energia | 67.2 (hyväksytty, #1333) | [390](energia-390.png) | [1280](energia-1280.png) |
| fy9-sailymislait | 67.2 (hyväksytty, #1333) | [390](sailymislait-390.png) | [1280](sailymislait-1280.png) |
| fy9-ympyraliike | 67.2 (hyväksytty, #1333) | [390](ympyraliike-390.png) | [1280](ympyraliike-1280.png) |
| fy9-lampo | **67.3 (uusi ehdotus)** | [390](lampo-390.png) | [1280](lampo-1280.png) |
| fy9-aallot | **67.3 (uusi ehdotus)** | [390](aallot-390.png) | [1280](aallot-1280.png) |
| fy9-sahkokentta | **67.3 (uusi ehdotus)** | [390](sahkokentta-390.png) | [1280](sahkokentta-1280.png) |
| fy9-tasavirta | **67.3 (uusi ehdotus)** | [390](tasavirta-390.png) | [1280](tasavirta-1280.png) |
| fy9-magnetismi-valo | **67.3 (uusi ehdotus)** | [390](magnetismi-valo-390.png) | [1280](magnetismi-valo-1280.png) |
| fy9-moderni | **67.3 (uusi ehdotus)** | [390](moderni-390.png) | [1280](moderni-1280.png) |

## Päätettävät

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Hyväksytäänkö 67.3:n kuuden jakson uudet kaaviot (asettelu kuten 67.1, rivien tekstit ja kaavat sanasta sanaan)? | Kyllä |
| 2 | Viedäänkö hyväksytty 67.2 (#1333) mainiin sellaisenaan? | Kyllä |
| 3 | 67.2:n kuvakkeiden pienimmät tunnukset ovat puhelimessa 9,5–10,5 px (390 px) ja 9,1–10,5 px (360 px), alle 11 px. Sama koskee julkaistua 67.1:tä (kuvakkeissa koko 10,5). Korjataanko? | Kyllä, erillisenä pienenä työnä #1333:n jälkeen (koko vähintään 12, uusi kuvahyväksyntä); #1333 ei odota sitä |
| 4 | Kuvalause (`aria-label`) sanoo kuvan olevan tunnusmerkin **alla**, vaikka riviasettelussa se on vieressä (näin jo 67.1:ssä ja 67.2:ssa). Muutetaanko? | Kyllä: 67.3:n kuusi jaksoa toteutuksen yhteydessä, muut kahdeksan kohdan 3 työssä |

## Tekstimuutokset sanatarkasti

**67.3: rivien tekstit, valinnat, kaavat, otsikot ja kysymysrivit eivät muutu** (fi, en, fi-easy).

**67.2** (jo hyväksytty, B 435), fy9-voimat, rivi "alkaa juuri liukua":

| Kieli | Nyt | Uusi |
|---|---|---|
| fi | → täysin kehittynyt / lepokitka / eli lähtökitka | → lähtökitka |
| en | → fully developed / static friction / or limiting friction | → limiting friction |
| fi-easy | → täysin kehittynyt / lepokitka / eli lähtökitka | → lähtökitka |

**Kohta 4, jos hyväksytään** (yksi lause kussakin kuvalauseessa):

| Jakso | Nyt | Ehdotus |
|---|---|---|
| lampo, aallot, sahkokentta (fi, fi-easy) | Jokaisen tunnusmerkin alla on tilannekuva. | Jokaisen tunnusmerkin vieressä on tilannekuva. |
| lampo, aallot, sahkokentta (en) | Under each sign is a situation picture. | Beside each sign is a situation picture. |
| tasavirta (fi, fi-easy) | Jokaisen tunnusmerkin alla on piirikuva. | Jokaisen tunnusmerkin vieressä on piirikuva. |
| tasavirta (en) | Under each sign is a circuit picture. | Beside each sign is a circuit picture. |
| moderni (fi, fi-easy) | Jokaisen tunnusmerkin alla on kuva. | Jokaisen tunnusmerkin vieressä on kuva. |
| moderni (en) | Under each sign is a picture. | Beside each sign is a picture. |
| magnetismi-valo (fi, fi-easy) | Jokaisen tunnusmerkin alla on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. | Jokaisen tunnusmerkin vieressä on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. |
| magnetismi-valo (en) | Under each sign is a picture; a magnetic field into the page is drawn as crosses. | Beside each sign is a picture; a magnetic field into the page is drawn as crosses. |

## Koko (px, leveys × korkeus, fi) ja pienin teksti (kaikki kolme kieltä)

"Pienin teksti" on uuden kaavion pienin tunnuksen kirjasinkoko ruudulla (alaindeksit ovat siitä pienempiä).

| Jakso | Nyt 390 | Uusi 390 | Nyt 1280 | Uusi 1280 | Pienin 390 | Pienin 360 |
|---|---|---|---|---|---|---|
| fy9-mittaaminen | 358 × 1702 | 344 × 641 | 380 × 1810 | 1060 × 283 | 11 | 10,5 |
| fy9-kokeellisuus | 358 × 1556 | 344 × 618 | 380 × 1654 | 1060 × 295 | 11 | 10,5 |
| fy9-voimat | 358 × 1942 | 344 × 736 | 380 × 2066 | 1060 × 305 | 10,5 | 10,0 |
| fy9-energia | 358 × 1756 | 344 × 652 | 380 × 1868 | 1060 × 283 | 9,5 | 9,1 |
| fy9-sailymislait | 358 × 1783 | 344 × 687 | 380 × 1897 | 1060 × 283 | 10,5 | 10,0 |
| fy9-ympyraliike | 358 × 1783 | 344 × 687 | 380 × 1897 | 1060 × 295 | 10,5 | 10,0 |
| fy9-lampo | 358 × 1622 | 344 × 606 | 716 × 998 | 1060 × 283 | 12 | 11,4 |
| fy9-aallot | 358 × 1957 | 344 × 778 | 380 × 2081 | 1060 × 295 | 12 | 11,4 |
| fy9-sahkokentta | 358 × 1729 | 344 × 675 | 380 × 1839 | 1060 × 295 | 12 | 11,4 |
| fy9-tasavirta | 358 × 1902 | 344 × 733 | 380 × 2023 | 1060 × 283 | 12 | 11,4 |
| fy9-magnetismi-valo | 358 × 2011 | 344 × 767 | 380 × 2139 | 1060 × 295 | 12 | 11,4 |
| fy9-moderni | 358 × 1984 | 344 × 800 | 380 × 2110 | 1060 × 317 | 12 | 11,4 |

## Tarkistukset

- Katsottu itse: kaikki 12 uutta kaaviota 390 px:llä (fi), 67.3:n kuusi myös en ja fi-easy, sekä rinnakkaiskuvat.
- Koneellisesti 390, 1280 ja 360 px:llä kolmella kielellä: tekstilaatikot eivät mene päällekkäin eivätkä kuvan yli, sivu
  ei vieri sivusuunnassa. Tarkistus vertaa vain tekstejä toisiinsa, ei tekstiä viivaan.
- Silmämääräisesti 67.2:n hyväksytyissä kuvakkeissa kaksi ahdasta kohtaa: fy9-sailymislait, rivi "kitka tai moottori
  tekee työtä" (kitkavoiman tunnus koskettaa matkan s mittaviivaa), ja fy9-voimat, köysirivi (T₁, T₂ nuolten päällä).
  Ne voi korjata kohdan 3 työssä.
- Fysiikka: kaavat ja valinnat samat; 67.3:n kuvakkeissa suunnat tarkistettu (F = Qv × B, virran suunta, taittuminen).
  Kuvalauseissa mainitut suureet ovat kuvakkeissa. fy9-lampo "kappaleen pituus" -kuvakkeesta jäi lämpömittari pois
  (kuvalause ei mainitse sitä).
- `test_tunnistuskaavio.py` (osat ilman selainta) ja `test_notation.py` läpi työkopiossa. Selainosaa, `check_layout.py`:tä
  eikä tulostetta ole ajettu; ne kuuluvat toteutukseen.

## Toteutukseen (vasta koordinaattorin ilmoituksesta)

**67.2 (#1333):** main pitää yhdistää haaraan. Ristiriita on vain `tyojono.md`:ssä. Mainissa jaksojen *Sovella*-tehtävät
ovat muuttuneet, joten yhdistämisen jälkeen aja `python scripts/reviews.py carry-item unit fy9-<jakso> --lang <fi|en|fi-easy>`
(18 ajoa). Kokeiltu kertakäyttöisessä työkopiossa: kaikki 18 palautuivat tilaan `reviewed` ilman uusia katselmointeja.

**67.3:**
1. `git apply fysiikkalabra/docs/audits/2026-12-22-fy9-tunnistuskaaviot/koodi/67-3-figures.patch` (tehty mainin
   commitista 3af5b7bc).
2. Lisää jokaisen jakson `unit.md`:hen (fi, en, fi-easy) tyhjät `<svg data-fig="kartta-2"></svg>` ja
   `<svg data-fig="kartta-3"></svg>` `kartta`-kuvan jälkeen samaan kappaleeseen (fy9-lampolla `kartta-2` on jo).
3. `python scripts/units.py figures fy9-<jakso> --lang <kieli>`, sitten kuvahyväksynnän kirjaus ja carry.

## Avoimet FY9-PR:t

#1706, #1419, #1705, #1724, #1730 ja #1747 **eivät muuta** yhtään jaksojen `figures.py`- tai `unit.md`-tiedostoa,
`tunnistuskaavio.py`:tä, `site.css`:ää eivätkä `teacher-figures.tsv`:tä. Ainoa yhteinen tiedosto: #1419 ja #1333
muuttavat kumpikin `docs/tyojono.md`:tä.

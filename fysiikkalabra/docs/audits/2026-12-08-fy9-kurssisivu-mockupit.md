# FY9:n kurssisivu: kolme uutta mockupia C, D ja E (2026-12-08)

Koordinaattorin pyyntö (opettaja haluaa nähdä eri mockupit; A ja B eivät riittäneet). Jatkoa selvitykselle
`2026-12-07-fy9-kurssisivu-selvitys.md` (nykytila: sivu 3 765 px / 5 131 px, luvut alkavat y = 1 044 / 1 416).
**Vain docs, ei muutoksia sivuun, templateihin tai site-tiedostoihin.** Mockupit on tehty järjestämällä nykyisen
`FY9.html`:n lohkot uudelleen selaimessa (kuvat kansiossa `2026-12-08-fy9-kurssisivu-mockupit/`). Kaikissa on:
Käsitetakomo-linkki (B 321), Valmentaja, *Oma lukusuunnitelma*, *Oma eteneminen / Oma itsearvio*, pikavalinnat,
pienet kuvat (C ja E: ei, D: laatoissa), 360 ja 1280 px. Tekstit ovat nykyisiä; ainoa uusi teksti on E:n
hakukentän "Hae lukua tai aihetta" (merkitty kuvassa, vaatii opettajan luvan).

Sivun korkeus: nyt 3 765 / 5 131 px; A 3 640 / 5 013; B 3 294 / 5 578.

## C: yksi "Jatka" -hero, luvut kokoontaitettuina moduuleittain
Pääpainike, pikavalinnat, Valmentaja, suunnitelma ja Käsitetakomo yhdessä korostetussa laatikossa; seitsemän aihetta
kokoontaitettuina (ensimmäinen auki), Oma eteneminen ja loput lukujen alla. **1280: 2 587 px · 360: 3 509 px.**
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-c-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-c-360.png) ·
ensimmäiset ruudut: `mockup-c-1280-ensimmainen-ruutu.png`, `mockup-c-360-ensimmainen-ruutu.png`.
- + Lyhin sivu (−31 % / −32 %); kaikki aiheet yhdellä silmäyksellä; selkeä "tästä alkaa" -paikka.
- − Luvut piilossa napautuksen takana (lukuja ei näe ennen avaamista); kuvat pois, joten luvun tunnistaminen kuvasta häviää.
- − Hero on yksi suuri laatikko samoja painikkeita: toimii vain jos Valmentajan "Jatka"-rivi (jo olemassa) näytetään siinä.

## D: suuret kuvalaatat, pikavalinnat sivupalkissa (leveällä)
1024 px:stä ylöspäin vasen sivupalkki (pääpainike, pikavalinnat, Valmentaja, suunnitelma, Käsitetakomo, sticky), oikealla
luvut kuvallisina laattoina aiheittain (66.2:n laattatyyli); kapeassa näytössä sivupalkki ensin, laatat kahdessa
sarakkeessa. **1280: 3 406 px · 360: 5 386 px.**
[1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-d-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-d-360.png) ·
`mockup-d-1280-ensimmainen-ruutu.png`, `mockup-d-360-ensimmainen-ruutu.png`.
- + Luvut ja kuvat näkyvät heti ensimmäisellä ruudulla (1280: kolme ensimmäistä laattaa), toiminnot aina käden ulottuvilla.
- − Puhelimella ei hyötyä sivupalkista: sivu on lähes yhtä pitkä kuin nyt (5 386 vs. 5 131 px).
- − Sivupalkki on uusi asettelu (jaettu CSS) ja sidottu 66.2:n laattatyyliin; leveällä sivu pitenee nykyisestä (3 406 vs. 3 765: lyhyempi, mutta B:tä pidempi).

## E: minimalistinen: haku + Valmentaja + luettelo
Hakukenttä, Valmentaja-rivi pääpainikkeella, yksi rivi linkkejä (suunnitelma, Käsitetakomo, pikavalinnat), luvut
tekstiluettelona ilman kuvia (kaksi saraketta leveällä), Oma eteneminen ja itsearvio suljettuna. **1280: 3 216 px ·
360: 3 828 px.** [1280](2026-12-08-fy9-kurssisivu-mockupit/mockup-e-1280.png) · [360](2026-12-08-fy9-kurssisivu-mockupit/mockup-e-360.png) ·
`mockup-e-1280-ensimmainen-ruutu.png`, `mockup-e-360-ensimmainen-ruutu.png`.
- + Hyvin selkeä ja nopea; kaikki 16 lukua listana ilman kovinkaan paljon vieritystä (−25 % puhelimella).
- − Hakukenttä on uusi toiminto ja uusi teksti (ja haun koodi), ja 16 luvun luettelossa haku on tarpeeton.
- − Luvut ilman kuvia: sivu on vähemmän "Bento" kuin etusivu (66), kuvat ovat jo osa kurssin ilmettä.

## Vertailu ja suositus
| | Luvut alkavat 1280 / 360 | Sivu 1280 / 360 | Kuvat | Uutta |
|---|---|---|---|---|
| Nyt | 1 044 / 1 416 | 3 765 / 5 131 | kyllä | – |
| A | 575 / 740 | 3 640 / 5 013 | kyllä | – |
| B | 575 / 740 | 3 294 / 5 578 | pieniä | – |
| C | ~570 / ~470 (kokoontaitettu) | 2 587 / 3 509 | ei | hero (olemassa olevilla teksteillä) |
| D | 280 / ~700 | 3 406 / 5 386 | suuria | sivupalkki |
| E | ~480 / ~700 | 3 216 / 3 828 | ei | haku (uusi teksti) |

Suositus: **C leveällä ja puhelimella** on lyhin ja ainoa, joka parantaa puhelinta selvästi; kuvat voi säilyttää
pieninä kuvakkeina aiheen otsikon vieressä (toteutuksessa). D, jos opettaja arvostaa kuvia ennen kaikkea ja haluaa
66.2:n laattatyylin; E vain jos haku halutaan muutenkin. Luvut mitattu y-koordinaatteina kuvista; C:n ja D:n 360 px
-arvot ovat likimääräisiä. Mockupit eivät ole toteutus: pikavalintojen toiminta, tallennettu tila ("Jatka kertausta")
ja kapeat asettelut tehdään jaetussa PR:ssä 66.2:n kanssa (K6 A).

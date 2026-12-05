# Esitietokartta PR 2: Pohjatiedot-rivi, ennen ja jälkeen (2026-12-05)

Työjono 48, PR 2. Kuvat: `<luku>-<leveys>-ennen.png` (`main`, b5df75b7) ja `-jalkeen.png` (tämä haara). Luvut: fy1-6, fy4-5, fy6-3.
Yksikään luku ei vielä käytä `prior`-kenttää (PR 3), joten molemmissa on nykyiset vapaatekstirivit; muuttuu vain esitystapa.

| Luku | 360 px ennen | 360 px jälkeen | 1280 px ennen | 1280 px jälkeen |
|---|---|---|---|---|
| fy1-6 | 190 px | 58 px | 116 px | 145 px |
| fy4-5 | 111 px (y 999–1110) | 58 px (y 999–1057) | 91 px | 120 px |
| fy6-3 | 242 px | 58 px | 142 px | 172 px |

Puhelimella suljettu lohko vie 58 px (tavoite noin 56), yhteenvetorivi 56 px. Leveällä ikkunalla lohko avataan skriptillä ja kasvaa noin 29 px
(yhteenvetorivi 44 px + reunat); tämä on hinta yhdenmukaisesta rakenteesta, ja se on opettajan arvioitavana kuvista.

Teksti: otsikko *Pohjatiedot* ennallaan, lukumäärä pelkkä numero (T6). Ainoa uusi lang-avain on `inquiry.prior_math` (T2, opettajan hyväksymä
teksti *Matematiikka* / *Maths* / *Matematiikka*), joka näkyy vasta, kun ensimmäinen matematiikkarivi tulee (PR 3).

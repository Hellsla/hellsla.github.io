# Korjaus 3: zoomin välähdys pois, koko näytön tila (2026-12-02)

Opettajan palaute 2.12.: "tuo zoom out / in tuossa esityksessä jotenkin bugittaa, se välähtää".
Pyyntö 2.12.: esityksen voisi avata koko näytölle (nuolinäppäimillä eteenpäin).

Muutokset (vain `assets/shared/esitykset/kehitystyon-organisointi.html`, ei tekstimuutoksia, ei jaettuja tiedostoja):
- Syvä viewBox-zoom (jopa 5×) laatikkoon ja siitä ulos korvattiin lyhyellä zoomilla (1,45×; kokokuvakohtaus 1,12×) ja ristihäivytyksellä. Vain `transform` ja `opacity` animoidaan (Web Animations), ei suodatinta, ei `display`-vaihtoa kesken siirtymän. Kohdekohtaus on näkyvissä alusta asti; väliaskeleet (usean tason hyppy) häivytetään valmiiseen tilaan, joten mikään ruutu ei ole tyhjä.
- Löydetyt välähdyksen syyt: (1) syvä zoom päättyi tyhjään kermaan; (2) varjosuodatin (`drop-shadow`) piirtyi uudelleen jokaisessa kuvassa ja palasi päälle zoomin lopussa (korvattu kahdella siirretyllä varjosuorakulmiolla, ei suodatinta); (3) kohtauksen DOM-siirto (`appendChild`) aiheutti yhden tyhjän ruudun kahden siirtymäaskeleen välissä; (4) `settle()` laittoi `.instant`-luokan koko SVG:lle, jolloin näkyvän kohtauksen kesken oleva CSS-siirtymä hyppäsi loppuun siirtymän alussa (nyt vain kohdekohtaukselle).
- Koko näytön tila: kuvakepainike (ei näkyvää tekstiä, `aria-label`) ja F-näppäin; Esc poistuu. Oikea nuoli/välilyönti eteenpäin, vasen taakse (olivat jo). Koko näytöllä vain kuva, otsikko, selitys ja ohjausrivi. Painike piiloutuu, jos selain ei tue koko näyttöä (iPhone Safari). `prefers-reduced-motion`: ei animaatiota, kohtaus vaihtuu heti.

## Mittari (kuvasarjat 60 fps:n screencastilla, Playwright/Chromium)
Siirtymät 1→2, 2→3, 3→4, 4→5, 5→6, 6→7, 7→8, 8→9, 9→10, 10→1, 6→3 (kohtausten pisteet), 1280 ja 390 px, vaalea ja tumma = 44 siirtymää ennen ja jälkeen.
Joka kuvasta lasketaan kuva-alueen keskimääräinen kirkkaus L (0–255). Ensimmäisen 1500 ms:n aikana:
- suurin kirkkauden muutos 16 ms:ssa (ruutujen väli normalisoitu 16,7 ms:iin, koska kuvaus pudottaa ruutuja kuormassa);
- yksittäinen ruutu, joka poikkeaa molemmista naapureistaan samaan suuntaan yli 3 tasoa (tyhjä tai välähtävä ruutu).

| | ennen (main, #1010) | jälkeen |
|---|---|---|
| suurin muutos / 16 ms | 6,64 | 2,92 |
| siirtymiä joissa muutos > 3 / 16 ms | 11 / 44 | 0 / 44 |
| yksittäisiä välähdysruutuja (ensimmäinen mittaus) | 4 | 0 (1 → 0 DOM-siirron poiston jälkeen) |

Kuvaus ajettiin kahdeksalla selaimella yhtä aikaa, joten ruutuja on 12–88 siirtymää kohti (mediaani 27–29); luvut ovat raja-arvoja eivät tarkkoja. Raakaluvut: `mittari.json`.
Mittari ei todista, että silmä ei näe välkettä, mutta se löysi neljä todellista vikaa (ks. yllä).

## Kuvat
- `ruudukko-<leveys>-<vaalea|tumma>-<a>to<b>.png`: siirtymät 1→2, 2→3 (0to1 = 1→2), 9→10 (8to9) ja 6→7 (5to6); ylä kaksi riviä = ennen, ala kaksi riviä = jälkeen, ruutu 110 ms välein.
- `video-<leveys>-<vaalea|tumma>-1to2.gif` ja `-8to9.gif`: vasen = ennen, oikea = jälkeen.
Numerointi: `a`/`b` ovat pisteiden indeksejä (alkaen 0); esityksen kohtaukset 1…10 ovat indeksit 0…9.
Opettajan hyväksyntä kuville ja muutoksille: kyllä (opettaja, tässä sessiossa, 2026-12-02: "hyväksyn").

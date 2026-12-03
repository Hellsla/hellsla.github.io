# Korjaus 4: koko näytön tilassa kuva ei liiku nuolinäppäimillä (2026-12-02)

Opettajan palaute 2.12.: "koko näytön tilassa näkymä 'liikkuu' kun painelee nuolinappeja eteenpäin".

## Syy
Koko näytön tilassa kuva (`.stage`) täytti sen tilan, joka jäi kuvan alla olevan tekstin (otsikko + selitys) ja ohjausrivin jälkeen. Teksti on eri dioissa eri mittainen (selitys 1 tai 2 riviä), joten tekstin korkeus vaihteli ja kuva kutistui tai kasvoi, ja koko kuva (laatikot, nuolet) siirtyi ja skaalautui jokaisella painalluksella. Sivun vieritys ei ollut syy (scrollY oli koko ajan 0).

## Korjaus (vain `assets/shared/esitykset/kehitystyon-organisointi.html`, ei tekstimuutoksia)
- Koko näytön tilassa asettelu on ruudukko, jossa tekstialueella on kiinteä korkeus (otsikon 1,25 rivin ja selityksen 3,1 rivin korkeus kirjasinkoon mukaan); kuvalle jää loppu. Tekstin pituus ei enää muuta mitään. Tekstialue ei leikkaa tekstiä (tarkistettu: `scrollHeight` ≤ `clientHeight` jokaisella painalluksella, fi 1280×800, en 1280×800, fi 1920×1080).
- Vasen nuoli kutsuu nyt `preventDefault()` kuten oikea nuoli ja välilyönti.
- Tavallinen (ei koko näytön) näkymä on ennallaan.

## Mittaus (Playwright, Chromium, koko näyttö oikeasti `requestFullscreen`)
Koko näyttö avataan, sitten →-näppäintä painetaan 60 kertaa (kaikki dioja ja välivaiheet läpi) ja ←-näppäintä 60 kertaa viimeisestä diasta taaksepäin. Jokaisen painalluksen jälkeen mitataan kuvan, SVG:n, otsikon, selityksen, ohjausrivin ja koko alueen `getBoundingClientRect` sekä `window.scrollY`. Taulukossa suurin muutos (px) kahden peräkkäisen painalluksen välillä.

| laatikko | ennen 1920×1080 | jälkeen 1920×1080 | ennen 1280×800 | jälkeen 1280×800 |
|---|---|---|---|---|
| kuva (stage) | 42 | 0 | 84 | 0 |
| SVG | 42 | 0 | 84 | 0 |
| otsikko | 42 | 0 | 84 | 0 |
| ohjausrivi | 0 | 0 | 0 | 0 |
| koko alue | 0 | 0 | 0 | 0 |
| window.scrollY | 0 | 0 | 0 | 0 |

Sama tulos suomeksi (fi), englanniksi (en), eteenpäin ja taaksepäin (←). Kuvan korkeus ennen: 552–636 px (1280×800) ja 832–916 px (1920×1080); jälkeen vakio 533,7 px ja 813,7 px. Selityksen laatikon korkeus (`p`) vaihtelee yhä 42 / 84 px, koska se on tekstin oma korkeus (yksi tai kaksi riviä); sen yläreuna ei liiku. Kuva pieneni ruudulla 3–4 % tekstialueen varauksen takia.
Raakaluvut: `mittaus/*.json` (jokaisen painalluksen laatikot).

## Kuvat
- `vertailu-1280.png`: ylhäällä ennen (kuvan alareuna vaihtelee diasta toiseen), alhaalla jälkeen (sama joka dialla).
- `ennen/` ja `jalkeen/`: koko näytön kuvakaappaukset painalluksilta 2, 5, 9, 14, 22, 30 (1280×800 ja 1920×1080).
`prefers-reduced-motion` ei vaikuta tähän asetteluun.
Opettajan hyväksyntä kuville: odottaa.

# Simulaatiot puhelimella: nykytila ja jako (työjonon 53.2)

2026-12-22. Mitattu `scripts/sim_mobile.py`:llä koko esikatselusta (`build.py --all`): 101 sivua, joissa on simulaatio,
kolmella kielellä, 360 × 740 ja 390 × 844 (598 mittausta). Sivukohtainen luettelo: `koonti.md`; luvut: `mittaus.tsv`.
Yhtään simulaatiota ei ole muutettu. Opiskelijoilla ei ole testattu mitään.

Ajo: `python scripts/sim_mobile.py --langs fi,en,fi-easy --jobs 8 --out <kansio>` (4 ydintä: noin 4 min;
pelkkä fi noin puolitoista minuuttia).

## Mitä löytyi

- **M1 (kuva yli 45 % ikkunasta, ei tartu):** 50 sivua. Suunnitelman 11 sivua (5.12.) mitataan edelleen samoina
  (fy4-13 724 px, fy6-14 594 px, fy6-9 583 px, fy8-3 570 px 390 px:llä), mutta korkeita kuvia on nyt paljon enemmän.
  Todennäköinen syy on rivin 91 grafiikkamuutos; sivukohtaista vertailua ennen ja jälkeen sitä ei ole tehty.
- **M2 (kuva, säädin ja lukema eivät näy yhtä aikaa):** lähes kaikki samoja sivuja kuin M1. Ilman M1:tä vain
  fy3-10, fy5-1 (odottaa opiskelijatestiä) ja fy14-magnetic-confinement.
- **M3:** kuvan teksti 10,0–10,8 px (suunnitelman raja 11 px) FY1–FY3:ssa ja fy4-1:ssä. `test_sim_text.py` käyttää
  10 px:n rajaa, joten näitä ei ole aiemmin raportoitu. Vaakavieritystä tai alle 40 px:n kosketuskohteita ei löytynyt.

## Jako 53.3–53.7 (M1-sivut)

| kohta | sivut |
|---|---|
| 53.3 FY6 | fy6-2, 3, 5, 6, 8, 9, 10, 12, 13, 14 |
| 53.4 FY5 | fy5-3\*, 4, 5, 6, 7, 9, 10, 12, 13, 15 |
| 53.5 FY7 | fy7-3, 4, 5, 6, 7, 9, 14 |
| 53.6 FY8 | fy8-1, 2, 3, 5, 6, 7\*, 8, 9, 10, 11, 16 |
| **ei suunnitelmassa: FY4** | fy4-2, 3, 4, 6, 8, 9, 10\*, 11, 13, 14, 17 |
| ei suunnitelmassa: TSC | transatlantic-lesson-2 (kuva ei ole `.sim-stick`-kortissa) |
| 53.7 FY2, FY1, FY3 | ei M1-sivuja; vain M3-teksti (alla) |

\* Odottaa opiskelijatestiä (rivi 53): ei työtä.

M3-teksti: fy1-2…6, fy2-1, fy3-1…11 ja 14, fy4-1. Koska sama 10,8 px toistuu monessa simulaatiossa, kannattaa ensin
selvittää, voiko sen korjata jaetusti `templates/sim-embed.js`:ssä ennen kurssikohtaisia PR:iä.

## Vaihtopainike (`sim-embed.js` `flSimPanels`)

Yksikään simulaatio ei vielä käytä sitä, joten yksikään sivu ei muutu tästä PR:stä. Kurssi-PR kutsuu sitä
`setup`issa ja piirtää kapealla näytöllä vain toisen paneelin:

```js
const panels = window.flSimPanels && window.flSimPanels({ onChange: () => { /* p.resizeCanvas(600, h) */ } });
// draw(): panels.view() on 'both' (leveä), 'picture' tai 'graph'
```

Tekstit ovat B 278:n taulukosta C sellaisinaan. Suunnitelman pilotit (fy6-6:n tiivistys, fy4-13:n vaihto) jäivät
pois, koska tässä tehtävässä yksittäisiä simulaatioita ei muuteta; ne kuuluvat kurssi-PR:iin.

## Kuvat

`kuvat/fy4-13-{390,1280}-{ennen,jalkeen}.png`. **Jälkeen-kuvat ovat mallikuva:** painike on lisätty fy4-13:n sivulle
vain kuvaa varten, eikä kuva paneeleineen vaihdu. 1280 px:llä painike ei näy.

M4 (työpöydän kuva ennallaan): kaikkien 99 suomenkielisen simulaation kuvat 1280 × 800:ssa verrattiin vanhoilla ja
uusilla `sim-embed.js`- ja `site.css`-tiedostoilla; jokainen eroava sivu eroaa myös kahden samanlaisen ajon välillä
(liikkuva kuva).

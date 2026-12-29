# FY1–FY2:n loput kuvakorjaukset (työjonon rivit 117.12 ja 117.9, 2026-12-29)

Kuvat ovat NYT (`origin/main`) / UUSI (tämä haara); tehty `arkit.py`:llä. Katselmoinnit ovat tekemättä.

## 117.12, simulaatiot

| Kuva | Muutos | Hyväksyntä |
| --- | --- | --- |
| `sim-lmc.png` | fy1-1: Suuri Magellanin pilvi on epäsäännöllinen galaksi, ei spiraali | B 1115 |
| `sim-asteikko.png` | fy1-3: pitkät asteikon viivat luvuttujen arvojen kohdalle | ei kirjattua |
| `sim-nolla.png` | fy1-3: näytettävä nolla ilman etumerkkiä (0,000 s, ei −0,000 s) | ei kirjattua |
| `sim-tauko.png` | fy1-6: Tauko pysäyttää näytetylle kymmenesosalle, jolloin v = gt pätee luvuista | ei kirjattua |
| `sim-dna.png`, `sim-valas.png`, `sim-lyijy.png` | fy1-1: DNA:n kierre, valaan uintisyvyys ja lyijy-ytimen protonit sekaisin, 82 protonia ja 126 neutronia (haarassa jo ennestään, 117.7:stä; rivi 117.12 ei mainitse) | ei kirjattua |

Testit: `python scripts/test_sims.py` läpäisty fy1-1, fy1-3 ja fy1-6 (fi, en, fi-easy); uudet väittämät `tests/sims/fy1-3.json` ja `fy1-6.json`.

## 117.9, tekstit ja kaava (fi, en, fi-easy)

| Paikka | NYT (fi) | UUSI (fi) |
| --- | --- | --- |
| FY1-koe 2, `koe-fy1-2.png` | Ne ovat suoran pisteitä, eivät mittauspisteitä. | Molemmat ovat suoran pisteitä. Suora kulkee ensimmäisen mittauspisteen kautta, mutta jälkimmäinen piste ei ole mittauspiste. |
| FY1-sovella 1, `sovella-fy1-1.png` | Ne ovat suoran pisteitä, eivät mittauspisteitä. | Arvot otetaan suoralta eikä mittaustaulukosta, vaikka mittauspisteet osuvat tässä lähes samoihin kohtiin. (katselmoinnin korjaus; kuvaa ei muutettu) |
| FY1-sovella 1, yleiset virheet | 0,7993 m/s | 0,7998 m/s (0,799 → 0,800 oli jo mainissa) |
| FY2-koe 2 b, `koe-fy2-2b.png` | P = E/t ⇒ t = E/P yhdellä rivillä | kaksi riviä |
| FY2-rutiinit, Siirtohäviö | (selite puuttui) | Lisätty: Kuvassa vihreä nuoli on perille tuleva energia ja oranssi nuoli siirtohäviö. |
| FY2-rutiinit, Energiavirtakuva | Kuva näyttää moottorin energiavirrat: | Kuva näyttää moottorin ottaman energian E_o, hyötyenergian E_a ja häviöt E_h: |

## Ei tehty (vaatii uuden kuvan, piirroksen, tekstin tai luvan)

- FY2-rutiinit 3: `rutiini-co2.png` ja `rutiini-lampoarvo.png`, vaaka-akselin suure pystyviivan päässä. Korjaus on kuvien uudelleenteko (`docs/audits/2026-12-22-rutiinit-fy2/kuvat.py`).
- FY1-sovella 1: lukupisteiden siirto kuvassa kohtiin (0,5 s; 0,24 m) ja (2,1 s; 1,52 m).
- fy1-5 simulaation auton paikka (lisäisi selittävää tekstiä).
- fy2-2 `hero` -vaihtoteksti ja fy2-4 sähkömoottorin 25 % (raportissa "epävarma").

Uudet piirrokset (avauskuvat, `two-friends`, rinne, `opt-nuclear`) ovat jo mainissa (B 1115, #2167). Uutta turvallisuusohjetta mikään kohta ei vaadi.

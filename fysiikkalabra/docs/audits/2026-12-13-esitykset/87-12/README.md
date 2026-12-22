# 87.12 Kehitystyön organisointi (kehitystyon-organisointi.html)

Opettajan "13 vaihetta" ei ollut valmiina missään; vaiheet on määritelty ja todennettu tämän repositorion ohjeista.
Jokainen vaihe on sitä, miten projekti toimii nykyään (toteutettu). Havainnollista on vain luvun nimi fy4-N. Tulevaisuutta ei ole.

| # | Vaihe | Lähde |
|---|---|---|
| 1 | Paikka kurssisuunnitelmassa, opettajan päätös vie työjonoon | CLAUDE.md "Lessons per course", sääntö 2 (työjono on ainoa lista) |
| 2 | Koordinaattori käynnistää yhden työistunnon | /CLAUDE.md "Roles" (Worker, Coordinator) |
| 3 | Varaus + draft-PR, `/lesson fy4-N`, `init-lesson` tekee meta.json:n | /CLAUDE.md sääntö 2; `.claude/commands/lesson.md` kohta 0 |
| 4 | Kehittäjäagentti luonnostelee paketista | lesson.md kohta 1 ("never open a packet or a lesson file yourself") |
| 5 | `round.py`: yksi automaattikierros (lint, ratkaisut, LaTeX, käännökset, koonti, simit, asettelu 360–1280 px) | lesson.md kohta 2 |
| 6 | Epäonnistuessa korjaus, enintään kahdesti | lesson.md kohta 2 |
| 7 | Kolme katselmoijaa rinnakkain omista paketeistaan | lesson.md kohta 3 |
| 8 | Hylkäys: todellinen tapaus fy1-2 | commit 8f3217c4 (2026-12-16), `content/en/FY1/fy1-2/review/science.md` siinä commitissa: VERDICT FAIL, englanninkielinen sim näytti "15,341 km/s" |
| 9 | Havainnot A/B/C, A ja B korjataan, vain muuttuneen alueen katselmoijat lukevat, enintään 3 kierrosta | lesson.md kohta 4 |
| 10 | usage.py collect, `round.py --finish`, push, PR:n päivitys | lesson.md kohta 6 |
| 11 | CI testaa vain muuttuneet sivut, `site-preview` | /CLAUDE.md säännöt 4 ja 6 |
| 12 | Opettaja hyväksyy; kirjaus hyvaksynnat.md:hen mainiin | /CLAUDE.md sääntö 5 |
| 13 | Koordinaattori yhdistää luvalla, tarkistaa ajon mainissa, rivi pois jonosta, sivusto ruukkilab.fi | /CLAUDE.md Roles, säännöt 2, 6; ruukkilabra-deploy.yml |

## Muut muutokset samassa tiedostossa
- **Todennetut luvut** (laskettu repositoriosta 2026-12-20): 114 lukua (FY1–FY8; `content/fi/FY*/fy*/lesson.md`), 16 FY9-yksikköä, 27 FY10-tutkimusta; kirjanpidossa (`review/usage.tsv`) 114 lukua, mediaani 2 kierrosta, 96 tarvitsi useamman kuin yhden. Aiemmin 113 / 97 / 77.
- **Poistettu todentamaton väite**: "luvussa Teho tarkistus löysi 13 kaavaa" (ei löytynyt historiasta). Tilalla yleinen "kaava leikkautuu 360 px:llä" (todellinen löydöstyyppi, queue 69.5).
- **Vanhentuneet tiedot korjattu**: enintään viisi työagenttia → kymmenen (B 341); viikkoajo → yöajo (sääntö 6, 01:30 UTC). #528/#534 (13.11.) tarkistettu GitHubista.
- Skene 6 "Yksi työ": hylkääjä on nyt tiedekatselmoija ja tapaus fy1-2 (ei yleinen pedagogiahylkäys).
- Mobiili (≤ 760 px): SVG:tä ei näytetä; tilalla kohtauksen tekstiloki (kuvatekstit ja paljastuvat tekstit askel kerrallaan), staattinen pystykaavio (`#arch`, auki oletuksena) ja kohtauslista. `min-width: 680 px` pois.
- Osoitteet `#skene-N` (myös `#N`), kieli `?lang=` päivittyy osoitteeseen, kohtauslista (ilmaisee sijainnin, myös "n / 11" murupolussa), sanasto, vaihelaatikot linkittävät kohtauksiin.

## Tarkistus
`python scripts/test_esitykset.py --only kehitystyon-organisointi`: 17 passed, 1 known (deeplink; testi on kovakoodattu epäonnistumaan, ks. PR). Käsin Playwrightilla: kaikki kohtaukset fi/en, #skene-N, kielenvaihto, 390 px.
Kuvat tässä kansiossa (opettajalle).

# Ehdotus A: TSC 98.12–98.18 (PR-jako ja järjestys)

Pohja: brief `docs/briefs/tsc-pedagoginen-kehitys-2026-12-16.md`, audit `docs/audits/2026-12-16-tsc-pedagoginen/README.md` (§2–§4), B 478. Kaikki työ `jaksot/transatlantic/`, englanniksi.

## Rajaus
- **98.18** on viimeinen. B 478: osion 20 turvallisuustarkistus ("ettei tavallisissa luokkahuoneolosuhteissa tehtävää koetta…") on **poistettu**; jäljelle jää fysiikan, matematiikan ja avaruusteknologian oikeellisuus. Mitään turvallisuustarkistusta ei tehdä eikä raportoida.
- Rajat joka PR:ssä: ei lupauksia rahoituksesta, matkoista tai opintopisteistä; ei nimiä eikä logoja (paitsi 75.I); ei oppilastietojen keruuta; arviointi vain työversiona (B 364); kumppanilauseet "planned / to be confirmed"; esimerkkiaineisto "made up".
- Yhtään jaettua tiedostoa ei tarvita, paitsi mahdollinen Mission Log -tulostuksen `site.css`-korjaus (J3, vain jos 98.15:n tarkistus löytää vian; silloin oma PR yksin ja ensin).

## Ehdotettu järjestys

| # | rivi | sisältö | koko | tiedostot | päätös ennen aloitusta |
|---|---|---|---|---|---|
| 1 | 98.13 | Transatlantic Voices: osastot, roolit, tarkistuslista | S–M, 1 PR | L13, L15, J | osastolista (5–6 vai 10) |
| 2 | 98.14 | Science Fiction 2040: kuusi kysymystä, "Science behind the story" | S, 1 PR | L14 | ei |
| 3 | 98.16 | Summit: kahdeksanosainen pitch, aikataulu, näyttelykävely, vertaispalaute | M, 1–2 PR | L16, kuva `l16-pitch-plan.svg` | pitch-osat, tunnustukset kyllä/ei, uusi kuva |
| 4 | 98.15 | Mission Log: kysymykset, päällekkäisyydet, 3–5 min, A4 / mustavalko / kaksipuolinen | M, 1 PR (+J3) | J (`log`, `about`), L1–L16 `wrapup` | yhdeksän virstanpylvästä: lessonjaot vai merkintätyypit; kavennetaanko |
| 5 | 98.12 | Englanti ja CLIL: kielitavoite per lesson, lausepankit, CER | L, 2 PR (L1–L8, L9–L16) | L1–L16, J | brittiläinen vai amerikkalainen; kielitavoite omalle riville |
| 6 | 98.17 | Arvioinnin työversio (docs, `ARVIOINTI-tyoversio.md`) | S, 1 PR | vain docs | 7 vai 8 ulottuvuutta |
| 7 | 98.18 | Oikeellisuustarkistus (science-reviewer) | L–XL, 4 raportti-PR:ää + korjaukset | docs + L1–L16, J, projektisivut, `cases` | ei (B 478 poisti rajauksen) |

**Perustelut.**
- 98.13, 98.14, 98.16 ovat pieniä ja koskevat eri lessoneita; ne tehdään ensin, koska 98.12 vaatii niiden lopullisen tekstin (lausepankit, pitch-lauseet, lehden osastot).
- 98.15 koskee kaikkien lessonien `wrapup`-lohkoa, joten se tehdään 98.16:n jälkeen (L16:n wrapup lukitaan ensin) ja ennen 98.12:ta.
- **98.12 viimeiseksi sisältörivien joukossa**: se koskee kaikkia 16 lessonia ja, jos kirjoitusasu vaihtuu amerikkalaiseksi, kaikkia tiedostoja. Yksi läpikäynti lopuksi välttää saman lessonin uudelleenkatselmoinnin.
- 98.17 voi mennä docs-PR:nä rinnalle milloin tahansa (sääntö 4), mutta sen sisältö riippuu pitch-osista (98.16) ja päätöksestä 7 vai 8 ulottuvuutta; suositus: heti 98.16:n jälkeen.
- 98.18 vasta kun kaikki uusi teksti on mainissa. Lessonit 1–3 ja yrittäjyys-`cases` voi tarkistaa jo aiemmin docs-raporttina.

## 98.18 tarkemmin (viimeinen, ilman turvallisuustarkistusta)
1. Neljä docs-raporttia, voivat kulkea rinnakkain (eivät muuta sivua): lessonit 1–5, 6–10, 11–16, ja projektisivut A–D + `jakso.json` + `cases`. Aiheet briefin osion 20 luettelosta (painovoima, kiertoradat, ilmakehä, lämpö, aurinkopaneelit, anturit, epävarmuudet, lukuarvot ja yksiköt).
2. Löydöksistä korjaus-PR:t peräkkäin (yksi tekijä), jokaisessa vain virheet ja lähde; ei uutta sisältöä.
3. Yrittäjyyscasien nykytila tarkistetaan verkosta (jäi 98.9:ltä 98.18:lle). Tarvitsee sallitut osoitteet (koordinaattori varmistaa ympäristöstä); ilman lähdettä väite merkitään epävarmaksi, ei tarkistetuksi.

## Koko yhteensä
Noin **12–19 tekijäsessiota** (98.12: 3–4; 98.13: 1–2; 98.14: 1; 98.15: 1–2; 98.16: 1–2; 98.17: 1; 98.18: 4–7). Yksi tekijä kerrallaan tarkoittaa karkeasti kahta–kolmea viikkoa, jos ei rinnakkaisia docs-PR:ejä.

## Päätökset opettajalta (audit §4:n numeroin)
- **10** englannin kirjoitusasu ja kielitavoite omalle riville (98.12).
- **11** lehden osastot ja roolit nimeltä (98.13): suositus 5–6 osastoa.
- **12** Mission Login virstanpylväät ja 3–5 min (98.15).
- **13** pitch ja tunnustukset, uusi pitch-kuva (98.16): kuva ennen yhdistämistä opettajalle.
- **14** arvioinnin ulottuvuudet 7 vai 8, ja työversion merkintä (98.17).
- **16** TSC:n `Course facts` mainitsee kirjoittajat nimeltä: pysyvätkö (ei muuteta ilman sanaa).
- Avoinna 98.11:n kysymykset (Q1 kirjojen sivumäärät, Q2 sekaryhmät) kuuluvat sille PR:lle (#1679), ei tälle ehdotukselle.

## Mitä ei ehdoteta
Ei uusia pakollisia projekteja, ei opintopistelupauksia, ei arviointiasteikkoa tai painokertoimia, ei turvallisuustarkistusta (B 478), ei jaettua koodimuutosta ilman erillistä päätöstä.

# Yöyhteenveto 10.–11.12.2026 (B 366)

Opettaja 2026-12-10: "continue working and aprove automatically, I trust you during the night" (B 366, `docs/hyvaksynnat.md`). Tämä on luettelo siitä, mitä koordinaattori yhdisti ja hyväksyi sen nojalla. Jokaisen voi perua.

## Yhdistetty (kellonajat UTC; Suomen aika +2 h)
| Aika | PR | Sisältö | Peruste |
|---|---|---|---|
| 21:01 | #1269 | TSC:n 25 piirretyn kuvan kermanvärinen tausta pois | opettajan huomautus; sisältö |
| 21:36 | #1265 | B 362 (FY6:n yhdeksän korjattua kuvaa) + jonorivit | md, B 330 |
| 22:09 | #1236 | 61.3 FY5 kuvavaihtoehdot | kuvat B 360 |
| 22:30 | #1267 | 74.1 esitys "Funktio + LLM + Agentit + Harness" | kolme katselmointia |
| 22:38 | #1261 | TSC lesson 13 | B 194, B 366 |
| 23:04 | #1263 | 46.1 rutiinigeneraattori (jaettu) | B 358: ei jaettuja tiedostoja `mainissa` |
| 23:34 | #1271 | B 364–367 (TSC-ohjelma, FY9-rajaus) + jono 75, 76 | md |
| 00:02 | #1270 | TSC-kehityslogi | md |
| 00:57 | #1244 | 61.6 FY2 kuvavaihtoehdot | kuvat B 360 |
| 01:14 | #1273 | 75.C4 TSC pedagoginen katselmointi | B 194 |
| 01:15 | #1274 | TSC lesson 16 | B 194, B 366 |
| 01:27 | #1276 | `test_sim_text.py`: nimetty DOM-only-poikkeus lesson 1:lle | jaettu, B 358, B 361 |
| 01:29 | #1266 | B 361 + B 363 + rivi 71.11 | md |
| 01:35 | #1268 | TSC lesson 14 | B 194 |
| 02:45 | #1272 | TSC lesson 15 | B 194 |
| 02:50 | #1260 | TSC lesson 10 | B 194 |
| 02:53 | #1264 | 71.11 TSC lesson 1 interaktiivinen aikajana | B 361, B 358 |
| 03:06 | #1237 | 61.4 FY6 kuvavaihtoehdot | kuvat B 360, B 362 |
| 03:34 | #1275 | CI: vertailupohja on PR:n oma merge-pohja (jaettu) | B 358 |
| 04:2x | #1277 | 75.C2 TSC: 12 projektikuvitusta (SVG, läpinäkyvä tausta), kategoriaesittelyt | B 194, B 366 (kuvat auto-hyväksytty, lista README:ssä) |
| 04:3x | #1278 | 46.2 rutiiniharjoitusten selain ja sivu (jaettu; julkaistu sivusto ei muutu) | B 358 |
| 04:5x | #1242 | 61.5 FY3 kuvavaihtoehdot (kuvat B 360 ja B 363) | kolme katselmointia PASS |
| 04:5x | #1279 | tämä yhteenveto | md |

Kaikissa yhdistämisissä CI oli vihreä ja kolme katselmointia (tiede, pedagogiikka, visuaalinen) läpäisty, kun PR muutti sisältöä. Jaettujen muutosten (#1263, #1276, #1275) B 358 -tarkistus: `git diff --name-only <merge-base>..origin/main` ei sisältänyt jaettuja tiedostoja ja `main` ei ollut punainen; #1275:n haaraan yhdistettiin `main` kerran uudelleen, koska #1276 oli lisännyt jaetun tiedoston.

## Auki aamulla
- #1280 (46.3 rutiinisarjan katselmointiportti, jaettu): luonnos, CI kesken.
- #1223 (72.1, opettajan oma).

## Opettajalle (kysymykset ja huomiot)
1. Kotilukemisen kuorma verrattuna blueprintin 4 tuntiin (Q1), sekakirjaryhmä välietappeihin III ja IV vs. lesson 13:n 5 min (Q2), lesson 4:n kirjakerhon lyhennys 10 minuuttiin (Q3): `docs/audits/2026-12-10-tsc-pedagogiikka/README.md` kohta 4.
2. Lessonien 10, 14, 15, 16 avoimet vähäiset huomiot: kunkin `docs/audits/2026-12-10-tsc-lessonit/lesson-NN/README.md`.
3. Vahvistamatta: Perseverance-kuvateksti "61 pictures" ja alt "sun low"; Lesson 2 "A1, Habitat Insulation"; B3-kuormitustapaus; Chang'e-4-säteily "indicative only"; esityksen ja esitys-README:n kirjallisuusviitteet.
4. Jaetut komponentit: mission-pictograms.svg:n tekstit noin 11 px puhelimella; eras-painikkeilla ei painettu-tilaa; koodilistaukset keskitettyinä 1280 px:llä; taulukkojen otsikot (caption) eivät renderöidy; LaTeX taulukon otsikoissa; rivinvaihto "(":n jälkeen toimintakorteissa.
5. fy6-4 L1-06 (rivi 61.4a) ja fy3-7 L3-05:n kaava (6 px yli 360 px:llä, ennallaan `maiiniin` verrattuna).
6. FY6:n YO-eroavuudet (3 perusluvussa, 14 toissijaisissa) odottavat opettajaa. FY6:n YO-rivit eivät siirry tilaan `hyväksytty`.
7. Seuraavaksi (jaettu jono yksi kerrallaan): 46.2 → 46.3 → TSC S1–S4; sen jälkeen C1, C3, C5 ja riippumaton loppuarviointi F. FY9 valmistuu B 367:n kahdeksan kriteerin mukaan; ilmoitus opettajalle kun täyttyvät.

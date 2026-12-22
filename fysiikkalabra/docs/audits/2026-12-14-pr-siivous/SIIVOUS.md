# PR-siivous 2026-12-14 (vain analyysi)

Tavoite (opettaja): avoimia PR:iä alle 15. Lähtötilanne: **55 avointa**. Tässä luokiteltu 40; ohitettu pyydetyt 15
(#1431 #1405 #1433 #1434 #1440 #1442 sekä #1442:n koonti #1374 #1378 #1379 #1381 #1382 #1383 #1384 #1386 #1391).
Ei suljettu, yhdistetty eikä pushattu mihinkään muuhun haaraan; tyojono.md koskematta.

## Luokat
A yhdistettävissä pian (ei konfliktia, vain kurssin omat tiedostot) · B tarvitsee main-yhdistyksen/konfliktin ratkaisun tai CI-korjauksen ·
C odottaa opettajan hyväksyntää · D odottaa edeltäjää · E vanhentunut/korvattu (suljettava) · F koontiPR-ehdokas (ryhmä K1…K9) ·
G opettajan oma · K kesken (tekijä ei ole valmis; lisäluokka). Jakauma: A 2, B 11, C 1, D 2, E 3, F 19, G 1, K 1.

## Tärkeät havainnot
- **Yhtäkään ei voi yhdistää sellaisenaan.** Kaikki 40 muuttavat `docs/tyojono.md`:tä; 26 on `dirty` (konflikti), 14 `blocked`
  (ei konfliktia, mutta pakollinen CI puuttuu: luonnoksilla CI ohitetaan, `qa`-portti jää punaiseksi/ohitetuksi).
  Konfliktitiedosto on lähes aina `tyojono.md` (päättelyyn perustuva: kaikki PR:t koskevat sitä ja main on 4–282 commitia edellä;
  paikallista git-yhdistystä ei ajettu, koska haarojen haku matalaan kloonaan oli liian hidas). Lisäkonfliktit todennäköisiä:
  `lang/*.json` (8 PR:ää), `templates/site.css` (7), `scripts/build.py` (7), `.github/workflows/fysiikkalabra-ci.yml` (10),
  `templates/valmentaja.js` (3).
- Oikeita CI-punaisia: #1339 (layout all widths), #1353 (checks-5), #1370 (plan, checks-5), #1375 (checks-1,2,3,5). #1362 CI peruttu;
  #1392 #1413 #1414 ei CI-ajoa. Main on vihreä (viimeinen `fysiikkalabra-ci` main:ssa success).
- Sisältö jo mainissa: ei yhtään koko PR:ää (E-luokan sisältö on toisessa avoimessa PR:ssä, ei mainissa).
  Tarkistettu API:n compare/contents-kutsuilla (git cherry ei ajettu, ks. yllä): mainissa ei ole `tyokalut/luokka/{onnenpyora,ryhmajako,joukkueet}*`
  eikä 75.G EHDOTUS.md:tä.
- Komentoketjut: #1430 ⊃ #1345; #1406 ⊃ #1404; #1441 jatkaa #1439:ää.

## Taulukko
| PR | Otsikko | Luokka | Perustelu | Tila | Ehdotettu toimenpide | Omistaja (haara; sessio tuntematon) |
|---|---|---|---|---|---|---|
| #1223 | 72.1 Virtapiirilabra: vapaa tasavirtapiirien rakentelusimula | G | Opettajan oma, rauhoitettu (72.1 Virtapiirilabra, 1171 jäljessä). | luonnos, dirty, jäljessä 1171, CI ohitettu (luonnos) | Älä koske. | `opettaja` |
| #1333 | [odottaa hyväksyntää] 67.2: FY9:n tunnistuskaaviot riviasett | C | Otsikko "odottaa hyväksyntää" (67.2 FY9-tunnistuskaaviot); PR-teksti kieltää yhdistämisen ennen hyväksyntää (sivut putoaisivat). 141 jäljessä, CI ei ajettu. | luonnos, blocked, jäljessä 141, CI ohitettu (luonnos) | Odota opettajan hyväksyntä (B-kirjaus), sitten main-yhdistys + CI. | `claude/67-2-fy9-tunnistus-rivi` |
| #1339 | 61.7: FY7 kuvavaihtoehdot monivalintoihin (luonnos) | B | 61.7 FY7 kuvavaihtoehdot, 241 tiedostoa, vain kurssin omat. Ei konfliktia, mutta CI punainen: "layout all widths" (48 uutta kuvaa). | valmis, blocked, jäljessä 141, CI punainen (layout all widths) | Korjaa layout-virhe, aja CI, sitten yhdistettävissä. | `claude/61-7-kuvavaihtoehdot-fy7` |
| #1345 | 79.3: Luokkahuonetyökalut PR 3 – onnenpyörä, ryhmäjako (pöyt | E | 79.3 Ahjo PR 3. #1430 (79.4) on yhdistänyt sen haaran (commit "Merge 79.3 (#1345) into 79.4") ja muuttaa samat 20+ tiedostoa (tyokalut/luokka/*, test_luokka_ryhmat.py, PR3.md ja kuvat). Sisältö #1430:ssa, ei mainissa. | luonnos, dirty, jäljessä 76, CI ohitettu (luonnos) | Sulje kun #1430 yhdistetty (tai heti: #1430 kattaa). | `claude/79-3-ahjo-onnenpyora-ryhmajako-pisteet` |
| #1353 | 75.G: TSC:n avaruustyyliset simulaatiot ja laajennettu aikaj | E | 75.G vaihe 1: vain EHDOTUS+mockupit, odotti hyväksyntää. #1358 (75.G PR A, B 383) toteuttaa hyväksytyn aikajanan; EHDOTUS.md ei ole mainissa (404), mutta 282 jäljessä ja CI punainen. | luonnos, dirty, jäljessä 282, CI punainen (checks-5) | Sulje, jos opettaja ei halua ehdotusdokumenttia arkistoon (kysy kerran); muuten rebase docs-only. | `claude/75-g-tsc-avaruussimulaatiot` |
| #1358 | 75.G PR A: TSC lessonin 1 laajennettu animoitu aikajana (luo | F/K4 | 75.G PR A TSC-aikajana. Sama kurssi (jaksot/transatlantic) kuin #1362; koskee scripts/test_tsc_timeline.py (jaettu scripts/). | luonnos, dirty, jäljessä 252, CI ohitettu (luonnos) | Koonti K4 (TSC 75.G+75.H). | `claude/75-g-a-aikajana` |
| #1362 | 75.H: TSC:n yritysesimerkkien kuvitus, vaihe 1 (8 kaaviota,  | F/K4 | 75.H TSC-yrityskuvitus (8 kaaviota), jaksot/transatlantic; CI peruttu. | valmis, dirty, jäljessä 166, CI peruttu | Koonti K4. | `claude/75-h-yritysesimerkkien-kuvitus` |
| #1364 | 76.5-A: lukusuunnitelma käyttää tänään tehtyä ja arkipäiviä  | F/K1 | 76.5-A, jaettu: templates/valmentaja.js, CLAUDE.md, scripts. Sama tiedosto kuin #1367, #1372. | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K1 (valmentaja, yksin, ensin). | `claude/76-5-a-polku` |
| #1366 | 76.5-F: rengaskaavion huomautus FY9-kurssisivulle (luonnos) | F/K1 | 76.5-F: lang/*.json, local_courses.py, test_home.py (jaettu). test_home.py myös #1394. | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K1 (tai heti sen jälkeen). | `claude/76-5-f-piirakka-huomautus` |
| #1367 | 76.5-B: testin tulos näkyy kartassa ja laskurissa (luonnos) | F/K1 | 76.5-B: valmentaja.js, lahtotaso.py, testit (jaettu). | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K1. | `claude/76-5-b-tulos` |
| #1368 | 66.3a: oppituntisivun numerot ja ruoste (luonnos) | B | 66.3a oppituntisivun numerot: templates/lesson.js + site.css (jaettu, yksin). Ei konfliktia, mutta lesson.js myös #1413, site.css useassa; luonnos, CI ei ajettu. | luonnos, blocked, jäljessä 185, CI ohitettu (luonnos) | Aja CI; yhdistä yksin jaettujen jonossa. | `claude/66-3a-oppituntisivun-numerot` |
| #1370 | 76.5-C: minikokeet eivät kierrätä lähtötasotestin kohtia (lu | F/K2 | 76.5-C: vain kertaus/FY9.json. CI punainen (plan, checks-5) – korjattava. | valmis, blocked, jäljessä 185, CI punainen (plan, checks-5) | Koonti K2 (76.5-C+E), korjaa CI ensin. | `claude/76-5-c-minikokeet` |
| #1372 | 76.5-G: saavutettavuus (th-nimet, otsikkotasot, axe-tarkistu | F/K1 | 76.5-G: valmentaja.js, site.css, build.py, test_axe, CI-workflow, requirements (jaettu). | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K1 (viimeisenä, koskee workflowta). | `claude/76-5-g-saavutettavuus` |
| #1373 | 76.5-E: harjoituskoe ja vastaustekniikka yhteneviksi [odotta | F/K2 | 76.5-E: aikasuunnitelma fy9-koe fi/en/fi-easy, vain kurssin sisältö (ei jaettua). | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K2. | `claude/76-5-e-aikasuunnitelma` |
| #1375 | 47.4 YO-hakemisto: luvun lopun lohko | F/K6 | 47.4 YO-luvun lopun lohko: lang, ci_scope.py, inquiry.py, site.css (jaettu); test_yo_index.py myös #1400. CI punainen. | valmis, dirty, jäljessä 185, CI punainen (checks-1,2,3,5) | Koonti K6 (47.4 lohko+data), korjaa CI. | `claude/47-4-yo-lohko` |
| #1376 | 0g: komentojen coverage-ohjeet nykytilaan | B | 0g: .claude/commands coverage-ohjeet (jaettu .claude/). Konflikti: tyojono.md. Pieni. | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Ratkaise tyojono.md, yhdistä ensimmäisenä jaettuna. | `claude/0g-komentojen-coverage-ohje` |
| #1377 | 73.2: aineiston tyyppi -merkintä (sivutiedosto + check) | F/K9 | 73.2 aineisto.py + kertaus/aineisto.json, pankki.py (scripts/). Samaa 73-sarjaa kuin #1387. | luonnos, blocked, jäljessä 185, CI ohitettu (luonnos) | Koonti K9 (73.2+73.3). | `claude/73-2-aineiston-tyyppi` |
| #1385 | 70.1: tiekartta.py check ja testit (jaettu) | F/K7 | 70.1 tiekartta.py check + CI-workflow (jaettu). Sama workflow-tiedosto kuin #1414, #1423, #1392. | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K7 (CI-tarkistukset), yksin, ensin. | `claude/70-1-tiekartta-check` |
| #1387 | 73.3: /luvut: simulaatioiden lukumäärä | F/K9 | 73.3 /luvut: luvut.py, lang (jaettu). Ei konfliktia, ei draft, CI ei ajettu. | valmis, blocked, jäljessä 166, CI ei vihreä/ei ajettu | Koonti K9. | `claude/73-3-luvut-simulaatiot` |
| #1389 | 80.2 QR-siirto: edistyminen laitteelta toiselle QR-koodeilla | B | 80.2 QR-siirto: lang, templates, build.py (jaettu, laaja). Konflikti: tyojono.md + todennäköisesti lang/build.py (3 PR:ää muuttaa samoja lang-tiedostoja). | luonnos, dirty, jäljessä 178, CI ohitettu (luonnos) | Main-yhdistys, yksin jaettujen jonossa. | `claude/80-2-qr-siirto` |
| #1390 | 81.2 B1: Kiviruukki CSI – teema, kurssikuvake ja julkaisu pi | F/K3 | 81.2 CSI B1: teema, kurssikuvake, local-courses.json, lang, build.py, templates (jaettu). | luonnos, dirty, jäljessä 141, CI ohitettu (luonnos) | Koonti K3 (CSI), B1 ensin. | `claude/81-2-b1-csi-teema` |
| #1392 | 81.1 B3: CSI Tutkintakansio (tyokalut/csi) | F/K3 | 81.1 B3 CSI Tutkintakansio: tyokalut/csi, ci_scope.py, CI-workflow. | luonnos, dirty, jäljessä 185, ei ajoa | Koonti K3. | `claude/81-3-b3-csi-tutkintakansio` |
| #1393 | 8l-b: fy6-11 solutions.md Annettu-rivin alkukirjain (luonnos | A | 8l-b: fy6-11 solutions.md alkukirjain; vain content/fi,en,fi-easy, ei jaettua. Ei konfliktia; luonnos, CI ei ajettu. | luonnos, blocked, jäljessä 185, CI ohitettu (luonnos) | Merkitse valmiiksi, aja CI, yhdistä (kurssikohtainen poikkeus). | `claude/8l-b-fy6-11-alkukirjain` |
| #1394 | 85.1 Etusivun kompaktointi (luonnos) | B | 85.1 etusivun kompaktointi: site.css, test_home.py (jaettu). Konflikti: tyojono.md; test_home.py myös #1366. | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Main-yhdistys #1366/K1:n jälkeen. | `claude/85-1-etusivun-kompaktointi` |
| #1395 | 81.1 B5a: Kuvamittari (CSI) | F/K3 | 81.1 B5a Kuvamittari (CSI): lang, sims, tests/models. | luonnos, dirty, jäljessä 185, CI ohitettu (luonnos) | Koonti K3. | `claude/81-5a-csi-kuvamittari` |
| #1397 | 52.1: mittausdatan vienti (jaettu, luonnos) | B | 52.1 mittausdatan vienti: workflow, lang, scripts, templates (jaettu). Konflikti tyojono.md; lang ja inquiry.py päällekkäin muiden kanssa. | luonnos, dirty, jäljessä 178, CI ohitettu (luonnos) | Main-yhdistys, yksin. | `claude/52-1-mittausdatan-vienti` |
| #1400 | 47.4 data: FY6:n YO-rivit tarkistettu (B 394) | F/K6 | 47.4 data: yo/tehtavat.json + test_yo_index.py (jaettu scripts/ vain testi). Ei konfliktia (mutta test_yo_index.py myös #1375). | luonnos, blocked, jäljessä 143, CI ohitettu (luonnos) | Koonti K6. | `claude/47-4-yo-fy6-tarkistetut` |
| #1402 | 46.9: Rutiiniharjoitukset-laatan kuvake (jaettu, luonnos) | B | 46.9 Rutiiniharjoitukset-kuvake: build.py (jaettu). Konflikti: tyojono.md. | luonnos, dirty, jäljessä 128, CI ohitettu (luonnos) | Main-yhdistys, yksin. | `claude/46-9-rutiini-kuvake` |
| #1404 | 76.8: Onnenpyörän kysymyslista: Peruuta ja kaavatuki (luonno | E | 76.8 Onnenpyörä Peruuta+kaavat. #1406 (76.10) sisältää sen ("Merge 76.8 (#1404) into 76.10") ja muuttaa samat tiedostot (luokkanaytto.html, test_onnenpyora.py, kuvat). Ei mainissa. | luonnos, dirty, jäljessä 128, CI ohitettu (luonnos) | Sulje, kun #1406 yhdistetty (sisältö siellä). | `claude/76-8-onnenpyora-peruuta-kaavat` |
| #1406 | 76.10: Onnenpyörä: tila Tiimit + kysymys, kierrokset ja tiim | D | 76.10 Tiimit+kierrokset+pisteet; pohjana #1404; sama luokkanaytto.html kuin #1405 (76.9, ei luokiteltu tässä). Konflikti tyojono.md + luokkanaytto.html. | luonnos, dirty, jäljessä 125, CI ohitettu (luonnos) | Odottaa #1405:n; sen jälkeen main-yhdistys, yhdistä (76.8+76.10 Ruukkitaulu). | `claude/76-10-tiimit-kierrokset-pisteet` |
| #1413 | 86.8 Virhekäsitysmoottorin ydin + FY3-paineen pilotti (luonn | B | 86.8 virhemoottori: workflow, lang, scripts, lesson.js, build.py (jaettu, laaja). Konflikti tyojono.md; ei CI-ajoa. | luonnos, dirty, jäljessä 102, ei ajoa | Main-yhdistys K7:n jälkeen. | `claude/86-8-virhemoottori` |
| #1414 | 86.1 Hakuindeksin generaattori (jaettu, luonnos) | F/K7 | 86.1 hakuindeksi: workflow, ci_scope.py, build.py (jaettu). Ei CI-ajoa. | luonnos, blocked, jäljessä 63, ei ajoa | Koonti K7. | `claude/86-1-hakuindeksi` |
| #1416 | 86.6: Simulaatioiden esikatselukuvat (luonnos) | B | 86.6 simulaatioiden esikatselukuvat: 104 tiedostoa (assets/shared), workflow. Ei konfliktia; luonnos, CI ei ajettu. | luonnos, blocked, jäljessä 63, CI ohitettu (luonnos) | Aja CI; yhdistä K7:n jälkeen (workflow). | `claude/86-6-sim-esikatselu` |
| #1419 | 69.6b: FY9:n rutiinipohjat, toinen erä (lampo, kaasut, voima | A | 69.6b FY9-rutiinit (71 tiedostoa), vain kurssin omat; ei konfliktia, luonnos, CI ei ajettu. | luonnos, blocked, jäljessä 95, CI ohitettu (luonnos) | Aja CI, yhdistä (kurssikohtainen poikkeus). | `claude/69-6b-fy9-rutiinit-2` |
| #1423 | 88.1a: regressiotestit vastauksen tarkistuksesta (draft) | F/K7 | 88.1a vastaustesti: workflow, ci_scope.py, scripts (jaettu). | luonnos, dirty, jäljessä 63, CI ohitettu (luonnos) | Koonti K7. | `claude/88-1a-vastaustesti` |
| #1430 | 79.4: Luokkahuonetyökalut: yhteenveto, yhdistetty ajastin, O | B | 79.4 Luokkahuonetyökalut; sisältää #1345:n. Workflow, build.py, hyvaksynnat.md. Konflikti tyojono.md (+hyvaksynnat.md mahdollinen); 20 jäljessä. | luonnos, dirty, jäljessä 20, CI ohitettu (luonnos) | Main-yhdistys; yhdistä, sulje #1345. | `claude/79-4-luokkatyokalut-yhteenveto` |
| #1432 | 88.4a: fy4-17 Noste englanniksi ja selkosuomeksi (luonnos, k | K | 88.4a fy4-17 en+fi-easy: otsikossa "kesken". Ei konfliktia, vain kurssin omat. | luonnos, blocked, jäljessä 10, CI ohitettu (luonnos) | Odota tekijää (valmis → A). | `claude/88-4a-fy4-17-en-fi-easy` |
| #1436 | docs: 83.6 tehty (mittaus, jonosta pois) | B | 83.6 tehty -kirjaus: vain docs/decisions + tyojono.md. Konflikti: tyojono.md. Rivi 83.6 on yhä mainin jonossa. | luonnos, dirty, jäljessä 12, CI ohitettu (luonnos) | Ratkaise tyojono.md; docs-poikkeus (B 330) sallii yhdistyksen main-jäljessä. | `claude/83-6-tehty` |
| #1439 | 91: Simulaatioiden grafiikka, FY1-pilotti (luonnos) | F/K8 | 91 sim-grafiikka FY1-pilotti (inventaario + fy1-5); ei konfliktia, 4 jäljessä; luonnos. | luonnos, blocked, jäljessä 4, CI ohitettu (luonnos) | Koonti K8 (91 FY1). | `claude/91-sim-grafiikka-fy1` |
| #1441 | 91: Simulaation grafiikka, fy1-6 Putoamiskiihtyvyys (luonnos | D/K8 | 91 fy1-6; "jatkoa #1439:lle", kesken. | luonnos, blocked, jäljessä 0, CI ohitettu (luonnos) | Odottaa #1439; koonti K8. | `claude/91-sim-grafiikka-fy1-6` |

## Koontiehdotukset (F)
| Ryhmä | PR:t | Jaettuja tiedostoja? | Huomio |
|---|---|---|---|
| K1 valmentaja 76.5-A/B/F/G | #1364 #1367 #1366 #1372 | Kyllä: templates/valmentaja.js, site.css, CLAUDE.md, build.py, lang, scripts, workflow | Yksi PR yksin; järjestys A→B→G→F; #1372 viimeisenä (workflow) |
| K2 valmentaja 76.5-C+E | #1370 #1373 | Ei (kertaus/FY9.json + fy9-koe) | Korjaa #1370:n CI ensin; voi mennä ennen K1:tä |
| K3 CSI B1+B3+B5a | #1390 #1392 #1395 | Kyllä: local-courses.json, lang, templates, build.py, ci_scope.py, workflow | Yksin; B1 ensin |
| K4 TSC 75.G+75.H | #1358 #1362 | Vain scripts/test_tsc_timeline.py | Muuten jaksot/transatlantic |
| K5 Ruukkitaulu 76.8+76.10 | #1406 (sisältää #1404) + #1405 | luokkanaytto.html + scripts/test_onnenpyora.py | #1405 ensin, sitten #1406 |
| K6 47.4 YO | #1375 #1400 | Kyllä: lang, ci_scope.py, inquiry.py, site.css | test_yo_index.py päällekkäin |
| K7 CI-tarkistukset | #1385 #1423 #1414 | Kyllä: workflow, ci_scope.py, build.py | Yksin, ensin kaikista |
| K8 91 sim-grafiikka FY1 | #1439 #1441 | Ei | Vain assets/sims + docs |
| K9 73-sarja | #1377 #1387 | Kyllä: scripts/, lang | |

## Ehdotus
**Suljettavat (E):** #1345 (kun #1430 yhdistetty tai heti), #1404 (kun #1406 yhdistetty), #1353 (korvattu #1358:lla; kysy opettajalta arkistoidaanko EHDOTUS.md).
**Koostettavat:** K1–K4, K6–K9 yllä; K5 vain järjestys.
**Yksin jaettujen jonossa (ei koonteja):** #1376, #1368, #1389, #1394, #1397, #1402, #1413, #1416, #1430.
**Odottavat:** #1333 (hyväksyntä), #1432 (kesken), #1339 (CI-korjaus), #1223 (opettaja, ei kosketa).

**Yhdistämisjärjestys** (sääntö 3–4: jaettu yksin ja ensin, sitten sisältö; main punainen pysäyttää kaiken):
1. K7 (CI-työkalut) → #1376 → K1 → K3 → K6 → K9 → #1368 → #1416 → #1413 → #1389 → #1397 → #1402 → #1394 → #1430 (+sulje #1345) → K5.
2. Kurssisisältö samaan aikaan, ei jaettua: #1436 (docs), #1393, #1419, K2, K4, K8, #1339 (korjattuna), #1333 (hyväksynnän jälkeen), #1432 (valmistuttua).
Jokaisen jaetun jälkeen katso main-ajo (sääntö 6).

**Avointen PR:ien arvio** (lähtö 55; vaihe 0 olettaa, että pyydetyt 15 ohitettua poistuvat: #1442 yhdistyy ja sulkee 9 koontia, lisäksi #1431 #1405 #1433 #1434 #1440 yhdistyvät; ilman sitä kaikki luvut +15):
| Vaihe | Avoimia |
|---|---|
| Nyt | 55 |
| 0. Ohitetut 15 pois (oletus) | 40 |
| 1. Suljetaan E: #1345 #1404 #1353 | 37 |
| 2. Yhdistetään pienet: #1436 #1376 #1393 | 34 |
| 3. Koonti-PR:t avataan K1–K4, K6–K9 (20 vanhaa suljetaan, 8 uutta avataan) | 22 |
| 4. Koonnit yhdistetään (-8) ja #1406 (K5, -1) | 13 (**<15**) |
| 5. Sisältö: #1419 #1339 #1416 #1368 | 9 |
Jäljelle jäävät: #1333 (hyväksyntä), #1432 (kesken), #1223 (opettaja), #1389 #1397 #1402 #1394 #1413 #1430 (jaetut, yksin).
Tavoite <15 saavutetaan vaiheessa 4. Kovin pullonkaula on jaettujen tiedostojen yksin-jono ja konfliktien ratkaisu `tyojono.md`:ssä.

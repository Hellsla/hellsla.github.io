# Päiväyhteenveto 11.12.2026 (B 366 ja opettajan suorat pyynnöt)

Jatkoa tiedostolle `2026-12-11-yoyhteenveto.md`. Kellonajat UTC (Suomen aika +2 h). Kaikissa sisältöä muuttavissa PR:issä CI oli vihreä ja kolme katselmointia (tiede, pedagoginen, visuaalinen) läpäisty sisällön mukaan.

## Yhdistetty 05:55–23:31
| Aika | PR | Sisältö |
|---|---|---|
| 07:08 | #1282 | 75.S1 TSC: kurssikohtainen OG-metadata ja jakokuva (raketti piirrettiin uusiksi) |
| 08:19 | #1283 | Luokkanäytön onnenpyörä (opettajan pyyntö) |
| 09:19, 10:00 | #1286, #1288 | Juurikopio `kiviruukki-classroom-screen.html` samaksi kuin luokkanäyttö |
| 09:56 | #1284 | 75.S2 TSC: Flight Plan -rata, kortit, navigaatio, 16 lessonia linkitettynä |
| 10:00 | #1287 | Onnenpyörä: luokkalistan liittäminen (Etunimi S) |
| 10:43 | #1285 | Rutiiniselaintestin vakautus (epävakaa arvonta) |
| 12:01 | #1289 | 75.S3 TSC: projektivertailu ja suodatus ilman JS:ää |
| 12:49 | #1290 | 75.S4 TSC: Mission Log -tuki ja tulostettava pohja |
| 13:41 | #1292 | 75.C1 TSC: Mission Control -etusivu |
| 14:23 | #1291 | Onnenpyörä: Näytä isona, Kysymykset-tila, ääni |
| 14:32 | #1293 | 69.1 FY9: tietomalli (tier, src, kuvamittari) |
| 15:41 | #1294 | 69.2 FY9: lämpökartta 16 × 6 |
| 16:25, 17:25, 18:18, 20:23, 21:23 | #1295, #1298, #1300, #1302, #1305 | 69.5a–e: FY9 käsin tehdyt tehtävät, 10 yksikköä, 280 tehtävää (tasot 1–2, kuvallisia 30–53 % erittäin) |
| 16:43 | #1296 | Onnenpyörä: Nimi + kysymys |
| 17:55 | #1297 | 69.4 FY9: haettava kirjasto |
| 17:59 | #1299 | Pages-paketti alle 1 Gt: auditointien PNG-kuvakaappaukset 256 värin paletiksi (−286 Mt) |
| 18:50 | #1301 | 69.3 FY9: vaikeusportaat ja "Seuraava tehtävä" |
| 19:52 | #1304 | 69.3b: pankkitehtävät pois valmentajan indeksistä (korjasi punaisen mainin) |
| 20:41 | #1303 | 76.2 onnenpyörän testi CI:hin (vakaa satunnaistesti) |
| 22:15 | #1307 | 69.7 FY9: pankkisivut `<yksikkö>-pankki.html` (280 tehtävää), `pankki.PAGES = True` |
| 22:54 | #1309 | 75.C5a TSC: linkkien kohdekoko 24 px (rajattu `.kr-en`) |
| 23:31 | #1306 | 75.C5 TSC tekninen auditointi ja regressiotestit |

## Poikkeamat ja tapahtumat
- **Pages-julkaisu jumissa (n. 14:40–18:00 FI):** artefakti oli 1,11 Gt (raja 1 Gt); `fysiikkalabra/docs` (660 Mt) julkaistaan juuren mukana. #1299 pienensi auditointikuvat; julkaisu onnistuu. **Pysyvä ratkaisu odottaa opettajan päätöstä:** `docs/audits` pois julkaisusta (Pages-asetus tai julkaisutyönkulku).
- **Punainen main (19:07–20:41):** 69.3 toi pankkitehtävät suosituksiin ennen kuin pankkisivut oli rakennettu (kuollut linkki). Korjaus #1304 (PAGES=False), pysyvä ratkaisu #1307 (sivut rakennettu). Muita yhdistämisiä ei tehty ennen korjausta, paitsi #1302 (sisälsi korjauksen; CI vihreä).
- **B 358 -poikkeukset (yhdistetty `mainin` edelle, vaikka `mainiin` oli tullut jaettu tiedosto):** #1287 (opettajan suora "yhdistä kun pystyt"; erillinen testitiedosto), #1293 (mainissa vain `test_onnenpyora.py`, erillinen), #1297 (sama). Jokaisessa `main`in CI pysyi vihreänä.
- **Valmentajan korjausten kuvat:** 69.2:n "!"-merkki vaihdettiin nuoleksi ja keltainen vaaleammaksi pedagogisen katselmoinnin jälkeen; valinta README:ssä (`docs/audits/2026-12-11-fy9-lampokartta/`).

## Opettajalle (lisäys aiempaan listaan)
1. Pages-julkaisu: pysyvä ratkaisu (`docs/audits` pois julkaisusta) tarvitsee päätöksen.
2. 69.4:n ja 69.2:n uudet tekstit (README:t: `docs/audits/2026-12-11-fy9-69-4-…`, `…-lampokartta/`).
3. 26 tunnettua leikkautuvaa kaavaa FY9:n pankkiratkaisuissa: `docs/clipped-formulas/FY9.tsv` (reflow-jatko).
4. TSC:n avoimet P3: en/ ja fi-easy/ -sivujen jakokuva on yleinen; kolmen sivun `og:description` yli 200 merkkiä.
5. Onnenpyörän pienet jäännökset: huomautus kun kysymykset loppuvat, sama kysymys voi tulla peräkkäin, ruudunlukija lukee nimen ja kysymyksen yhteen (vaativat UI-tekstiä).

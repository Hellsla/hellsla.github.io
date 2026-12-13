# Työjonon tilannekuva 2026-12-13

Tekijä: työntekijä (koordinaattorin toimeksianto, rivi 84.1). Vain docs; ei sisältömuutoksia. Lähteet: `docs/tyojono.md`
(`main` 23148677), yhdistetyt ja avoimet pull requestit (`gh api repos/Hellsla/hellsla.github.io/pulls`), 145 yhdistystä.

## 1. Mitä `tyojono.md`:ssä muutettiin

- **TEHTY-merkinnät** (PR yhdistetty, rivi oli jäänyt `Varattu`- tai "odottaa yhdistämistä" -tilaan): 61.3–61.6; 71.1 (PR 2.5, 2.5c), 71.8b,
  71.10i, j, m, n, o, p, 71.11; 75.S4, C1, C4, F, F2–F8 (F3, F8 A–C lisätty riviksi); 76.2, 76.4, 76.5 (kirjaus); 78.1, 78.2; 79.1, 80.1 (PR A),
  81.0a–d, 81.1 (B0), 82.0, 83.1; 69.1–69.5g, 69.7, 69.8; 46.4, 46.5, 46.6; 57.7a; 44.2, 44.7; 40.4, 40.5; 36 (muut kurssit #1016);
  17e PR 2 (#886), 32 (#901), 10 FY6 (#936), 26a PR 1–2 (#942, #945); 8j fy1-1, fy1-8, fy2-1 (#935, #937).
- **Varattu-rivit avoimille PR:ille**, joista rivi puuttui: 46.8 (#1331), 76.5-A (#1364), 76.5-B (#1367), 76.5-F (#1366), 79.1b, 79.2, 79.3
  (#1354, #1343, #1345), 82.1 (#1360). Uusi rivi 84.1 (tämä siivous).
- **Kaksoisrivit**: 75.F7:n "Jäljellä, jaettu" -lause oli sama työ kuin F7 (#1326) → jäljelle jäi vain kurssin omat arvot; 80.1:n ja 81.1:n
  `Varattu` poistettu, kun PR yhdistettiin. Numero 76.2 on jonossa kahdesti (kokonaisarviointi ja `test_onnenpyora` CI:hin #1303): jätetty,
  koska molemmat ovat opettajan tai koordinaattorin kirjaamia; uusi numerointi on koordinaattorin päätös.
- **Ei poistettu**: mikään opettajan sanaa, B-riviä tai hyväksyntää sisältävä teksti. Merkinnät vain lisättiin; vanha teksti jäi.
- Ei muutettu, mutta koordinaattorin tarkistettava: 29.2–29.8 ja 29.10 (muutoslista `docs/audits/2026-11-27-muutoslista.md`; jonossa vain 29.1 ja 29.9
  merkitty tehdyiksi), 71.6 (raketti-SVG; mahdollisesti korvattu 75.C1:llä), 64.1 ("FY5-pilotti": PR #1140 otsikoitu 64.1, mutta FY5-kuvien tilasta ei ole
  omaa merkintää), 63.4–63.5 (puuttuvat jonosta; PR:t #1215, #1216, #1243 ovat 63.6–63.8).

## 2. Avoimet PR:t, jotka varaavat kohdan (ei taulukossa 3)

| PR | Kohta | Tyyppi |
|---|---|---|
| #1368 | 66.3a oppituntisivun numerot ja ruoste | jaettu |
| #1364, #1367, #1366 | 76.5-A, B, F | jaettu (`valmentaja.js`, `lang/`) |
| #1365 | 76.6 test_onnenpyora-vakaus (ei jonorivi) | jaettu (testi) |
| #1363 | B 388 CSI julkaisulupa | docs |
| #1362 | 75.H TSC yritysesimerkkien kuvitus | TSC |
| #1358, #1353 | 75.G TSC aikajana ja simulaatiot | TSC |
| #1360 | 82.1 Jatka-ankkuri | jaettu (`jatka.js`) |
| #1354, #1343, #1345 | 79.1b, 79.2, 79.3 Ahjo | Ahjo / jaettu |
| #1339 | 61.7 FY7 kuvavaihtoehdot | FY7 |
| #1334 | 77.0 Valmentajan UX-analyysi (odottaa opettajaa) | docs |
| #1333 | 67.2 FY9:n tunnistuskaaviot riviasetteluun (odottaa opettajan kuvahyväksyntää) | FY9 |
| #1331 | 46.8 `valinta`-tyyppi rutiineihin | jaettu |
| #1329 | 69.6a FY9:n rutiinipohjat, erä 1 | FY9 |
| #1223 | 72.1 Virtapiirilabra (ei jonorivi) | uusi kurssi |

## 3. Avoimet, ei-varatut kohdat

Koko: S ≈ alle 150 k tokenia, M ≈ 150–400 k, L ≈ yli 400 k (arvio rivin sanoista ja vastaavista tehdyistä PR:istä). "Yksin" = jaettu tiedosto
(sääntö 3), muuten kurssin omat tiedostot. **Odottaa opettajaa** = sarake "Opettaja" ≠ "–".

### 3.1 Simulaatiot FY1–FY8 (kohdat 53, 58, 10)

| Kohta | Puuttuvat edellytykset | Jaettu? | Koko | Opettaja |
|---|---|---|---|---|
| 53.2 `sim_mobile.py`, vaihtopainike (`sim-embed.js`), pilotit fy6-6, fy4-13 | ei (53.1 ✓) | yksin | M | kuvat 360/390 px |
| 53.3 FY6: fy6-4 koe, fy6-5/9/12/13/14 mobiili, seliterivit | 53.2 | oma + `lang/sims.*` | L | tekstit (B 278 ✓), kuvat |
| 53.4 FY5: fy5-12 koe, fy5-7, fy5-9 mobiili | 53.2 | oma + `lang/` | M | kuvat |
| 53.5 FY7: fy7-4 mobiili; fy7-14, fy7-16 seliterivi | 53.2 | oma + `lang/` | M | kuvat |
| 53.6 FY8: fy8-3 mobiili; fy8-12, fy8-16 seliterivi | 53.2 | oma + `lang/` | M | kuvat |
| 53.7 kolme pientä: FY2 fy2-8; FY1 fy1-2 (360 px); FY3 fy3-8 Tauko/Jatka | 53.2 | oma | S × 3 | kuvat; fy3-8 "Jatka" päätetty B 250 (13) |
| 53.8 `sim_mobile.py` pakottavaksi CI:ssä | 53.3–53.7 | yksin | S | – |
| 58.1 `flSimDrag` (raahausapu), pilotti fy7-1 | 53.2, 53.5 | yksin | L | kuva |
| 58.2–58.10 kurssikohtaiset kehitykset (FY5 fy5-12, FY6 fy6-2, FY4 fy4-5, FY8 fy8-1, FY3 fy3-3 ja fy3-8, FY7 fy7-13, fy7-8, fy7-5) | 58.1, vastaava 53.x; lisäksi P1:n opiskelijakokeilu (P2/P3 sen jälkeen) | oma | L × 9 | tekstit T10–T19 EIVÄT hyväksyttyjä; kuvat |
| 58.11 `export` kokeisiin (fy8-1, fy5-8, fy6-3, fy7-10, fy8-6) | 52.1 + pilotti fy3-4 hyväksytty, 58.5 | oma | M | pilotin hyväksyntä |
| 10 jäännökset (fy7-8, fy7-1, fy6-12, fy6-14 seliterivit; fy6-14 sim.js; fy5 harvennus tehty) | 53.3, 53.5 kattavat suurimman osan | oma | S | uusi teksti/piirros = opettaja |

### 3.2 Aineisto, tehtävät ja itsearviointi

| Kohta | Puuttuvat edellytykset | Jaettu? | Koko | Opettaja |
|---|---|---|---|---|
| 50.2 17 (+1) jaettua avainta, `practice.py check` | 50.1 ✓ | yksin | M | tekstit B-hyväksyntään (suunnitelman kohdat 3, 5, 10) |
| 50.3 FY1 pilotti (Sovella 3 + koe 7, 119 kohtaa) | 50.2 | oma | L | Sovella/koe-katselmoinnit vanhenevat (hyväksytty) |
| 50.4–50.10 FY2…FY8 | 50.3 | oma, kurssit rinnakkain | M–L × 7 | – |
| 50.11 siivous (`rasti`-lippu, `rubric_partial`) | 50.10 | yksin | S | – |
| 50.12 FY9-yksiköt | – | oma | L | vain opettajan erillinen sana |
| 51 sticky-palkki | **tehty (#1115)** | | | |
| 52.1 mittausdatan vienti (`inquiry.js` osa 3c, `export`-avain) | 52.0 ✓ **ja opettajan GA Pro -kokeilun tulos (ei kirjattu)** | yksin | M | odottaa kokeilutulosta |
| 52.2 FY3 fy3-4 `exp-3` | 52.1 | oma | M | – |
| 52.3 pilotin arviointi | 52.2 | docs | S | arvio |
| 73.2 `material`-metatiedosto + `check` | – (vaatimus uusille 69.5–69.6) | yksin (`scripts/`) | S | – |
| 73.3 simulaatioiden lkm `/luvut`-sivulle | – | yksin (`luvut.py`, `lang/`) | S | – |
| 46.7 opettajan kokeilu, loki, siirto FY2:een | 46.4–46.6 ✓ (B 371) | docs + päätös | S | opettajan kokeilu |
| 48 PR 3 esitietokartta, pilotti FY4 (`propose`, `migrate`, täyttö) | PR 1, 2, 2b ✓ | oma + `needs.py` | L | kuvat |
| 48 PR 4–10 muut kurssit | PR 3 | oma, rinnakkain | M × 7 | – |
| 47.3 FY6:n toinen lukija (#1220 yhdistetty) | opettajan päätös | docs | S | **odottaa** |
| 47.4–47.7 YO-hakemisto, FY6 (suunnitelman kohta 13) | 47.3 | `yo/` + `scripts/yo_index.py` | M × 4 | – (ei YTL:n kopiointia) |
| 36 itsearvion väittämät: maininta Opettajalle-sivulla | opettajan sanatarkka lause | yksin (`lang/`) | S | **odottaa** |
| 25 yksilöllinen oppimispolku, FY1 | 48 PR 3, 50.2; suunnitelma | yksin + oma | L | tekstit ja suunnitelma |
| 8l-b jäljellä: fy14-fotoni en "Example data", fy6-11 solutions.md alkukirjain | – | oma | S | – |
| 5d jäännösrivit (`docs/clipped-formulas/`) | kurssin seuraava muutos | oma | – | – (ei erillistä PR:ää) |
| 19 Tukesin kaksi linkkiä (FY6 A3, A4) | opettajan tarkistus selaimessa | – | S | **odottaa** |
| 61.4a FY6 fy6-4 L1-06 kuvavaihtoehdot | jaettu komponentti- tai ratkaisutekstimuutos | yksin → oma | M | kuvat |
| 45c ennen jäädytystä: kohtien 15 ja 29 jäännökset, fy6-15 luokat | 29.2–29.8 tarkistus | oma | M | fy6-15: piirros → opettaja |

### 3.3 FY9 (kehitystauko B 367: vain korjaukset ja hyväksytyt kohteet)

| Kohta | Puuttuvat edellytykset | Jaettu? | Koko | Opettaja |
|---|---|---|---|---|
| 76.5-C minikokeet eivät kierrätä testin kohtia (`kertaus/FY9.json`) | – (päätetty B 375) | FY9 oma | S | – |
| 76.5-D pisteet 15/20 (13 yksikköä, fi/en/fi-easy) | – (päätetty B 375) | FY9 oma | M × 13 (S–M kukin) | – |
| 76.5-E harjoituskoe ja vastaustekniikka yhteneviksi | – | FY9 oma | M | uusi lause ja `plan`-kuva: **odottaa** |
| 76.5-G saavutettavuus (`valmentaja.js`, `site.css`, `build.py`) | **76.5-A ja B yhdistetty** (sama tiedosto) | yksin | M | – |
| 69.6b–e FY9:n rutiinipohjat (≈ 60 pohjaa) | 69.6a (#1329), 46.4–46.7 mittaus ✓ (B 371) | FY9 oma | M × 4 | uudet kuvat opettajalle erittäin |
| 67.3 kuusi jaksoa tiiviiseen riviasetteluun | 67.2 (#1333) hyväksytty | FY9 oma | L | kuvahyväksyntä |
| 68 / 82.2 FY9-kurssisivun jäännökset (oletus 4 pv/vk · 20 min, linkkirivi) | #1336 ✓; 76.5-A päällekkäisyys | yksin | M | päätetty B 380 |
| 44.5– P1–P2 (FY9-kehitys) | kehitystauko: vain opettajan sanalla | – | – | **odottaa** |
| 76.1, 76.2 valmistumiskriteerit ja kokonaisarviointi | kaikki yllä; 76.1 ennen 76.2 | docs | M | opettajan arvio |
| 76.3 FY9 Next Generation | 76.2 + opettaja | – | – | **ODOTTAA** (ei suunnitella) |
| 11c "avoin päätös" laskukohtien tarkistuksesta | käytännössä korvautui kohdalla 26a (#942, #945) | – | – | merkittävä suljetuksi (koordinaattori) |

### 3.4 Rakenne, työkalut ja jakso- ja kurssiohjelmat

| Kohta | Puuttuvat edellytykset | Jaettu? | Koko | Opettaja |
|---|---|---|---|---|
| 70.1–70.3 `tiekartta.py` (check; write+html; tunnisteet) | 66.2 ✓, 68.1 ✓ | yksin, peräkkäin | M × 3 | – |
| 70.4 changelog-sivu | siirretty myöhemmäksi | yksin | M | **odottaa** (isäntäpäätös) |
| 65.5 vihkon asettelu (`print_book.py`, print-CSS) | 68.1 ✓ | yksin | M | "B ei kiireellinen" |
| 66.3b vaihepalkin ilme; 66.4d laskuesimerkin vaiheiden nimet | 66.3a (#1368) | yksin | M × 2 | kuvat |
| 82.3 oppituntinavigoinnin auditointi (md) | 66.3a, 66.3b | docs | M | päätös ennen toteutusta |
| 82.4 itsearviointi → harjoittelu, pilotti FY1 | 50.2; suunnitelma | yksin | L | B-hyväksyntä |
| 82.6 testien laajennus | kulkee 82.1–82.5:n mukana | yksin | S | – |
| 80.2 QR-siirto (PR B) | 80.1 ✓ | yksin (`siirto.js`) | M | tekstit (B 374 kohta 3) |
| 17a PR 3, 17b PR 2, 17f PR 3 | – (järjestys kohdassa 17) | yksin | M × 3 | tekstit PR:ssä |
| 14 Ahjo ja LUMA-tutor yhteiseen jaksopohjaan | vihkot ✓; 71.8b ✓ (tarkista päällekkäisyys 79.x kanssa) | yksin | L | – |
| 0g PR 4 (ohjeiden viimeistely, mitattu säästö); 0h PR 3 (mittaus) | PR 2 ✓ | docs | S × 2 | – |
| 40.x loput | – | – | – | – (40.1–40.5 kaikki ✓) |
| 11 U-kohdat, 8e | **tehty** | | | |

### 3.5 TSC, CSI, Ahjo ja muut paikalliset kurssit

| Kohta | Puuttuvat edellytykset | Jaettu? | Koko | Opettaja |
|---|---|---|---|---|
| 75.C3 Mission Log -sivu (9 osiota) ja "Add this to your Mission Log" -rivit | S4 ✓ | TSC oma | M | – |
| 75.F7:n kurssin omat arvot (12 projektia, "proposed") | #1326 ✓ | TSC oma | S | – |
| 75 jäljellä P3: en/fi-easy-TSC-sivujen jakokuva (`build.py`, `test_share.py`), og:description | – | yksin | S | – |
| 71.10r Stage 4 laadunvarmistus (TSC) | kaikki oppitunnit ✓ | TSC oma | M | – |
| 71.7b kuvia lisää (piirretty ja NASA/ESA) | 71.7a ✓ | TSC oma | M | kuvat |
| 71.1: Kuun säteilyarvon tarkistus alkuperäisestä artikkelista | – | TSC oma | S | – |
| 81.2–81.4 CSI (arviointi, täysi kurssi, julkaisu) ja Vaihe B | opettajan hyväksyntä (`D5`); B 388 (#1363) | CSI oma | L | **odottaa** |
| 79.4–79.10 Ahjo | `SUUNNITELMA.md`, B-rivi; 79.1b–79.3 (avoimet) | Ahjo / jaettu | L | B-rivi |
| 49 tekoälytutori | koulun linjaukset | – | – | **MUISTISSA** |

### 3.6 Odottaa opettajan päätöstä (ei tehtävissä ilman sanaa)

4 (FY10 alle 11 px nimiöt, uusi piirros), 5b-päätöksen jatko, 5c FY2-ääni (opettaja: ei nyt), 24 (fy6-15/luokat III, fy4-4, FY9 `nimeton-N`,
FY14 en-sivut), 27/29 piirrokset, 36, 44.5–P1–P2, 47.3, 49, 50.12, 52.1 (kokeilutulos), 58.x tekstit T10–T19, 70.4, 76.1–76.3, 76.5-E,
81.2–81.4. Kuvat tai uudet tekstit vaativat opettajan hyväksynnän myös kohdissa 53.x, 66.3b, 66.4d, 67.3, 48 PR 3, 80.2.

## 4. Suositeltu aloitusjärjestys 12 rinnakkaiselle työntekijälle

Oletus (sääntö 3): jaettu muutos ajetaan yksin ja yhdistetään ensin; saman kurssin työ on peräkkäistä; kurssin omat PR:t eri kursseilla
ovat tiedostoiltaan erillisiä. Siksi 12 paikkaa jaetaan **yhteen jaettuun kaistaan** ja **11 kurssi- tai aluekohtaiseen kaistaan**. Käynnissä
olevat avoimet PR:t (taulukko 2) on yhdistettävä tai ne ovat jo omissa kaistoissaan; alla vain uudet aloitukset.

**Aalto 1 (heti, ei puuttuvia edellytyksiä)** — koordinaattori valitsee vapaana olevat kaistat:

| # | Kaista | Kohta | Tiedostot | Huomio |
|---|---|---|---|---|
| 1 | jaettu (yksin) | **53.2** `sim_mobile.py` | `scripts/`, `sim-embed.js` | avaa 53.3–53.8 ja 58 |
| 2 | FY9 | 76.5-C, sitten 76.5-D (13 PR:ää peräkkäin) | `kertaus/FY9.json`, `content/*/units/fy9-*/sovella` | ei 69.6 ennen kuin #1329 on yhdistetty |
| 3 | FY4 | **48 PR 3** esitietokartta, pilotti | `content/*/FY4/`, `needs.json` | kuvat opettajalle |
| 4 | YO-hakemisto | **47.4** (FY6:n YO-rivit) | `yo/`, `scripts/yo_index.py` | ei FY6:n lukutiedostoja, joten 53.3 voi kulkea rinnalla |
| 5 | TSC | **75.C3** Mission Log, sitten 75.F7:n arvot | `jaksot/transatlantic/` | #1358/#1353/#1362 ovat saman kurssin: yhdistettävä ensin |
| 6 | CSI | (ei aloituksia: 81.2+ odottaa opettajaa) | – | paikka vapaa muulle |
| 7 | docs | 0g PR 4 + 0h PR 3 mittaus; 45c tarkistus; 73.2 laatu | `docs/` | docs-PR voi yhdistyä main-jäljessä (B 330) |
| 8 | TSC-/FY-aineisto | 71.10r Stage 4 TSC (jos kaista 5 on varattu, vasta sen jälkeen) | `jaksot/transatlantic/` | – |
| 9 | FY6 | 61.4a (jos jaettu korjaus ensin; muuten odottaa) | – | **estetty** jaettuun muutokseen |
| 10 | FY1–FY8 yleiset | 8l-b-jäännökset (fy14-fotoni en, fy6-11) | oma | S |
| 11 | Ahjo | 79.2–79.3 yhdistettävä ensin; vasta sitten uudet | – | #1343/#1345 |
| 12 | koordinaattorin valinta | 70.1 `tiekartta.py check` (jaettu: aloita vasta, kun #1 on yhdistetty) | `scripts/` | jaettu → ei samaan aikaan kuin 1 |

Kaistat 6, 9 ja 12 ovat tyhjiä tai riippuvaisia, koska aitoja ei-päällekkäisiä aloituksia on ensimmäisessä aallossa vain noin yhdeksän.
Rinnakkaisuus kasvaa vasta, kun 53.2 on yhdistetty.

**Aalto 2 (53.2 yhdistetty)**: 53.3 FY6, 53.4 FY5, 53.5 FY7, 53.6 FY8, 53.7 (kolme S-PR:ää FY1, FY2, FY3) — kahdeksan kurssikohtaista työtä
rinnakkain (yhdistetään yksi kerrallaan `lang/`-avainten takia); jaettu kaista: 73.2 tai 80.2.

**Aalto 3**: 53.8, 58.1, 50.2 (tekstit B:hen), 76.5-G (A ja B yhdistettyinä), 70.2–70.3; sitten 50.3 FY1, 48 PR 4–10, 58.2–58.10, 69.6b–e.

**Riskit, jotka koordinaattorin pitää päättää**
1. Sääntö 3: "saman kurssin työ peräkkäin" vs. 76.5-D:n 13 yksikköä (eri tiedostot, sama kurssi) — suositus: peräkkäin, ellei opettaja sano kiireelliseksi.
2. Avoimia jaettuja PR:ää on kymmenen (#1364, #1366, #1367, #1360, #1368, #1331, #1343, #1345, #1354, #1365); ne kilpailevat samoista `lang/`- ja
   `valmentaja.js`-tiedostoista, joten niiden yhdistämisjärjestys ratkaisee, milloin 76.5-G, 82.2 ja 53.2 voivat alkaa.
3. 76.2 on kahdesti jonossa (ks. kohta 1).

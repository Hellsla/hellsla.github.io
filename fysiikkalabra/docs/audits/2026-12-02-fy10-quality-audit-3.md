# FY10 quality audit, kolmas otos (vain raportti) — 2026-12-02

`/quality-audit` ilman `--fix`-valitsinta. Tähän PR:ään tulee vain tämä raportti ja katselmoijien raakaraportit (`2026-12-02-fy10-quality-audit-3/`); sisältöä, `lang/`-tiedostoja, skriptejä tai pohjia ei muuteta. Tehtävä: opettaja "Audit + fix all courses" (2026-11-30) ja 2026-12-02. Edelliset otokset: `2026-11-30-fy10-quality-audit.md` (heiluri, induktio, tvt-kuvaaja) ja `2026-12-01-fy10-quality-audit-2.md` (jousivakio, kaasu, hiuksen-paksuus).

**Opettajan rajaus FY10:lle (kuten edellisissä):** kuviin ei ehdoteta uudelleenpiirtoa; nimiöt ≥ 11 px riittävät. Kuvista raportoidaan vain merkitys ja sivu.

## Rajaus (otos)
FY10 on 27 tutkimusta (`local-courses.json` `pathway`-järjestys) ja 10 TVT-ohjetta. Kolmannekset ovat polun yhdeksän ensimmäistä, yhdeksän keskimmäistä ja yhdeksän viimeistä. Valittiin yksi jokaisesta, joka ei ollut aiemmissa otoksissa:

| kolmannes | kohde (polun kohta) | aihe | hash |
|---|---|---|---|
| 1. | `fy10-leikkiauto` (3) | leikkiauton nopeus radan lopussa, energiaperiaate | `97d5f2025a30c24d` |
| 2. | `fy10-hissi` (14) | hissin matka kiihtyvyysanturilla | `61fb826064c6ce4b` |
| 3. | `fy10-muuntaja` (22) | muuntajan jännitesuhde ja hyötysuhde | `b2a47a0e93d5bdb5` |

Kaikki kolme katselmoijaa ajettiin kullekin täytenä auditointina (visual & editorial ensin, sitten pedagogia ja tiede rinnakkain); nykyisiin PASS-raportteihin ei nojattu. Hashit olivat samat työn alussa ja lopussa. Kieli: suomi.

**Kieliversiot.** Tehtävänannon "yksi myös en- ja fi-easy-versiona" ei voi toteutua: FY10:llä on vain suomenkielinen versio (`content/en/` ja `content/fi-easy/` eivät sisällä `tutkimukset/`-kansiota). Käännöksiä ei keksitty eikä auditoitu.

Rajoitteet:
- Tutkimuksille ei ole pedagogia- eikä tiedepaketteja (`review_packet.py` tekee vain visuaalisen paketin; sen tilan pakotin ei-PASSiksi scratch-skriptillä, jota ei lisätty). Pedagogia- ja tiedekatselmoijat lukivat kohteiden tiedostot (`investigation.json`, `.md`, `teacher.md`) ja vain osan kaappauksista. Agenttitiedosto `.claude/agents/pedagogy-reviewer.md` ja `science-reviewer.md` eivät olleet `fysiikkalabra/`-hakemistossa (ne ovat repon juuressa), joten kolme katselmoijaa työskenteli tehtävänannon ja standardin pohjalta.
- Avatut kaappaukset (visual): leikkiauto kuvat, top-390/1280, contact 1–2, page-390-9/11, page-1280-5; hissi neljä kuvaa, top-390, contact-1, page-390-6/7, page-1280-5; muuntaja contact 1–2, top-390, kuvat 1–3, page-390-8/10, page-1280-5. Muut osat arvioitiin kontaktilehdistä ja lähdetekstistä. Pedagogia avasi vain osan kaappauksista; 1280 px:n asettelua arvioitiin vähän.
- Kaappaukset tehtiin `screenshot.py --if-stale` (`PW_CHROMIUM` esiasennettuun selaimeen).

## Edellytykset
- **Avoimet PR:t** (2026-12-02, haettu `search/issues`): yhdenkään PR:n tiedostot eivät koske `fysiikkalabra/content/fi/tutkimukset/`-sisältöä, `tvt/`- tai FY10-tiedostoja (tarkistettu jokaisen avoimen PR:n tiedostolistasta).
- **`main`-CI**: viimeisin valmistunut `fysiikkalabra-ci`-ajo `mainissa` onnistui (a72a4fce); uusimmat (407e4cc1, 276850cd) olivat työn alussa kesken. Ei punainen `main`.
- **Deterministiset tarkistukset**: `investigations.py check`: 27 tutkimusta ok. Kaikki kolme kohdetta olivat PASS nykyisille hasheille kaikilta katselmoijilta.

## Tulos

| kohde | visual & editorial | pedagogia | tiede |
|---|---|---|---|
| fy10-leikkiauto | PASS | PASS, 1 Major | PASS |
| fy10-hissi | PASS | PASS, 1 Major (+1 alennettu Minoriksi) | PASS |
| fy10-muuntaja | PASS | PASS | PASS |

Löydökset: **Critical 0 · Major 2** (M1 pedagogia + tiede, M2 pedagogia; hissin toinen pedagogian Major on luokiteltu uudelleen Minoriksi, perustelu alla) ja Minor-löydökset lueteltuina kohteittain alla (sama löydös useammalta katselmoijalta on koottu yhteen). Audit-PASS ei korvaa portin raporttia.

### Pisteet (1–5, vain annetut; tyhjä = ei pisteytetty)
| kohde | katselmoija | pisteet |
|---|---|---|
| fy10-leikkiauto | visual | kuvat 4, typografia 5, suomi 4, saavutettavuus 4 |
| fy10-leikkiauto | pedagogia | dim 2 = 4, dim 3 = 4, dim 5 = 4, dim 6 = 4, dim 10 = 4 |
| fy10-leikkiauto | tiede | dim 1 = 4,5, dim 6 = 4 |
| fy10-hissi | visual | kuvat 4, typografia 4, suomi 4, saavutettavuus 4 |
| fy10-hissi | pedagogia | dim 2 = 4, dim 3 = 4, dim 5 = 3, dim 6 = 4, dim 10 = 4 |
| fy10-hissi | tiede | dim 1 = 4,5 (9/10), dim 6 = 4,5 (9/10) |
| fy10-muuntaja | visual | kuvat 4, typografia 5, suomi 4, saavutettavuus 4 |
| fy10-muuntaja | pedagogia | dim 2 = 4, dim 3 = 4, dim 5 = 4, dim 6 = 5, dim 10 = 4 |
| fy10-muuntaja | tiede | dim 1 = 4, dim 6 = 4 |

(Tiedekatselmoija hissille antoi asteikon 10; muunnos viiteen on tässä jaettu kahdella.)

## Critical
Ei löytynyt.

## Major
Raakaraportit: `2026-12-02-fy10-quality-audit-3/audit-<rooli>-<id>.md`. Kohde on `content/fi/tutkimukset/<id>/investigation.md`.

### M1. fy10-leikkiauto — yhteinen teksti paljastaa linearisoinnin itsenäisen moodin opiskelijalle
- **Kohde:** `investigation.md` rivit 37 ("Millaisen kuvaajan pitäisi mallisi mukaan olla origon kautta kulkeva suora? Mitä sen kulmakertoimen pitäisi olla?", Ennusta), 158 ("piirrä mittaustuloksista kuvaaja, jonka pitäisi mallisi mukaan olla origon kautta kulkeva suora", Käsittele tulokset) sekä rivit 200 ja 208 (Johtopäätökset: "nopeuden neliö on suoraan verrannollinen lähtökorkeuteen", "miten linearisointi testaa mallia"; Raportoi: "miksi valitsit juuri nämä akselit").
- **Todiste:** pedagogia-katselmoija (Major) ja tiedekatselmoija (Minor 3) löysivät saman. Rivit ovat `tuki`-lohkojen ulkopuolella, joten ne näkyvät kaikissa moodeissa. Rivi 15–18, `teacher.md` rivi 14 ja `learn`-tavoite sanovat, että itsenäinen moodi (I) johtaa mallin ja keksii linearisoinnin ja akselit itse. Koska v = √(2gh) ei ole suora, rivit 37 ja 158 kertovat muunnoksen ennen kuin opiskelija on päätellyt sen.
- **Ehdotettu korjaus:** neutraali sanamuoto yhteiseen tekstiin (rivi 37: "Miltä kuvaajan pitäisi mallisi mukaan näyttää, kun piirrät sen tavalla, joka tekee mallin testaamisesta helpon? Mitä sen tunnusluvun pitäisi olla?" tai vastaava; rivi 158: "piirrä mittaustuloksista kuvaaja, josta voit testata mallia"; rivit 200 ja 208: "mallia, jonka johdit", "valitsemasi akselit"). Suoran-origon-kautta -sanamuoto säilyy `tuki O OO` -lohkoissa. Tämä on tekstimuutos, ei uusi käyttöliittymäteksti.

### M2. fy10-hissi — matka luetaan väärästä hetkestä, kun mittaukseen on neuvottu jättää lepojakso loppuun
- **Kohde:** `investigation.md` rivit 48 ("lopettaa vasta, kun hissi on taas pysähtynyt kokonaan. Silloin datassa on lepojaksot sekä alussa että lopussa"), 98 ("Matkasarakkeen viimeinen arvo on hissin kulkema matka") ja 191 (`t_loppu` määrittelemättä, mitä päätepistettä tarkoitetaan). Kaikki ovat `tuki OO` -lohkossa.
- **Todiste:** pedagogia-katselmoija. Kun kiihtyvyyden nollakohdan virhe jää, nopeussarakkeen loppuarvo ei ole nolla, ja matkasarake kasvaa koko loppulepojakson ajan. Esimerkiksi loppunopeus 0,044 m/s (tiedekatselmoijan simulaatiossa virhe 0,002 m/s²) ja 5 s lepojakso lisäävät matkaan 0,22 m, noin 2 % 10,5 m:n matkasta, eli saman suuruusluokan kuin sivun oma epävarmuusarvio. Rivi 98 neuvoo lukemaan arvon sarakkeen lopusta, rivi 48 lisää loppuun lepojakson. Tiedekatselmoija ei nostanut tätä esiin (hän vahvisti rivin 191 kaavan ja laski sen oikeaksi); tämä on pedagogian ja ohjeen sisäisen johdonmukaisuuden löydös, ei kaavan virhe. Korjaus on pieni, joten luokka on Major vain koska tulos vääristyy ohjeita noudattamalla.
- **Ehdotettu korjaus:** rivi 98: "Lue matkasarakkeen arvo hetkellä, jolloin hissi pysähtyy (nopeuden kuvaaja palaa nollaan tai tasoittuu); se on hissin kulkema matka. Alaspäin kulkiessa arvo on negatiivinen, ja matka on sen itseisarvo." Rivi 191: määrittele `t_loppu` samaksi pysähtymishetkeksi ja kirjoita $\tfrac12 |v_\text{loppu}|\, t_\text{loppu}$ (yhdistää tiedekatselmoijan Minor 1:n).

## Minor
Ehdotukset ovat katselmoijien; mikään ei estä julkaisua. Rivinumerot ovat `investigation.md`:n, ellei toisin mainita.

### fy10-leikkiauto
- Tiede: $E_k/E_p = k/2g$ pätee vain, kun suora kulkee origon kautta (rivit 89–93, 169); Q3 odottaa vakiotermiä. Lisää ehto: "kun suora kulkee origon kautta; jos sillä on vakiotermi, $k/2g$ kertoo kaltevalla osalla näkyvän osuuden".
- Tiede: `teacher.md` rivi 9 sanoo lisäkuorman erojen johtuvan "häviöistä", vaikka rivi 10 ja `investigation.md` rivi 214 sanovat oikein, ettei pyörimisenergia ole häviö; rivi 89 "häviävä osuus". Korjaus: "häviöistä ja pyörien pyörimisen energiasta, joiden osuus voi riippua autosta"; rivi 89 "nopeudessa näkymätön osuus".
- Pedagogia: "Tarkista kirjauksesi tästä" -laatikko (rivit 44–110) ei ole portitettu; rivi 42 melkein sanoo $mgh = \tfrac12 mv^2$ itsenäiselle moodille.
- Pedagogia: sivu on noin 15 ruutua 390 px:ssä; `teacher.md` ei kerro tavoiteaikaa.
- Pedagogia: rivi 193 summaa sovituksen epävarmuuden ja leveystermin lineaarisesti ilman huomautusta valinnasta (hyväksyttävä yksinkertaistus).
- Pedagogia: ei näytteistöä ryhmälle, jonka mittaus epäonnistuu.
- Visual: `model-v`: nimiö $v=\sqrt{2gh}$ koskettaa käyrää 1280 px:ssä (page-1280-5); `model-v` ja `model-v2` akseleilla ei yksikköä eikä aria-label kerro "kaavio, ei mittakaavassa" (opettaja 2026-11-23: mallikuvaajan akselille ei vaadita yksikköä); `model-v2`:n katkoviivanimiö on vaalea 390 px:ssä.
- Visual: kappale ennen $E_k/E_p$-kaavaa on noin 140 sanaa (yli 120); jaa kahtia.

### fy10-hissi
- Pedagogia (alennettu Major → Minor): ei pientä esimerkkiaineistoa taulukkolaskennan tarkistamiseen eikä varasuunnitelmaa, jos hissilupaa ei ole (rivit 74–98, `teacher.md`). Luokitus: uuden aineiston lisääminen on uutta sisältöä eikä virheen korjaus (`/quality-audit --fix`: ei lisätehtäviä määrän vuoksi); jätetään opettajan päätettäväksi.
- Tiede: alaspäin kulkevan matkan etumerkki (rivi 98, 191; katso M2:n korjaus).
- Tiede: rivi 59 suuntatesti epäselvä: "katso, kasvaako vai pieneneekö lukema **ensin**, kun puhelin lähtee liikkeelle".
- Pedagogia: rivi 38 epätarkka siitä, mitä lukema seuraa; Ennusta 2:een vastataan Teoriassa noin kymmenen riviä myöhemmin; rivin 59 vihjekappale noin 130 sanaa; itsenäisen moodin opiskelijoille ei muistutusta `teacher.md`:n mainitsemista sudenkuopista.
- Visual: `investigation.md` rivien 74–98 tyhjä työtaulukko muuttuu 390 px:ssä kahdeksi pinotuksi luetteloksi (page-390-7), jossa vain "0" ja "0"; lukee toistuvina otsikkoluetteloina. Valinnainen: yksi vihjelause, että rivit täytetään ohjelmassa (jaettu komponentti, ei tehdä per sivu).

### fy10-muuntaja
- Tiede: väite hyötysuhteen yliarvioinnin mahdottomuudesta ilman ehtoa (rivit 58, 257): lisää "tämän systemaattisen virheen vuoksi (mittausepävarmuuden rajoissa)".
- Tiede: rivi 50 "Vaihtosuureiden mittari näyttää tehollisen arvon" pätee vain true-RMS-mittarille tai siniaallolle (`teacher.md` rivi 140 sanoo magnetointivirran olevan epäsini).
- Tiede: rivi 58 "ei aivan sama" aliarvioi eron pienellä kuormalla (mallissa $U_2I_2/(U_1I_1)$ 0,17 vs. todellinen $\eta$ 0,43 vastuksella 200 Ω); kirjoita "ero voi olla suuri, kun kuormitus on pieni" (sopii riviin 270 ja `teacher.md` riviin 149).
- Tiede: rivi 270 kutsuu "rautasydämen magnetointia" häviöksi, vaikka rivi 58 sanoo magnetointienergian palaavan lähteeseen ja rivi 246 nimeää todelliset häviöt: korjaus "(rautasydämen häviöt: pyörrevirrat ja magnetoinnin suunnan kääntäminen)".
- Tiede: rivi 58 "Kuormitusvastukselle teho on $P_2 = U_2I_2$" → "Toisiopuolelta saatava teho on $P_2 = U_2I_2$".
- Pedagogia: työmäärää ei kerrota (kaksi mittausosaa, sovitus, kaksi epävarmuusmenetelmää, raportti); osan A taulukossa kolme riviä vs. teksti "vähintään viisi" välityssuhdetta; osan A taulukko on 390 px:ssä hyvin pieni (osa B muuttuu jo luetteloksi; jaettu komponentti); malli-kaavion "kulmakerroin 1" -nimiö on saman sivun kysymyksen 2 vastaus (ei paljasteta ennen toimintaa, mutta tarkistuksen voisi sanoa: kirjoita ensin itse); Ennusta 3 ja 4 ilman ankkuria arvaukselle (pyydä prosenttia ja yhtä nimettyä virhelähdettä); "Toistoja ei tarvita" voi tulla luetuksi "ei koskaan toistoja" (yksi lause poikkeavan arvon tarkistuksesta).
- Visual: osan A taulukossa kuusi kapeaa saraketta 390 px:ssä (tiukka mutta luettava; ei muutosta); osa B "Mittaa": "taulukon yläpuolelle" epäselvä, vaihtoehto "taulukon ylle".

## Mikä piti
- **Leikkiauto:** malli $v^2 = 2gh$, kulmakerroin $2g$, ehdot (lähtö levosta, nollataso portilla); kitka vakiolla kaltevuudella pitää $k$:n vakiona; vakiohäviö vaakaosalla antaa vakiotermin $c<0$ ja leikkauksen $h$-akselin oikealla puolella; ilmanvastus taivuttaa pisteet suoran alle suurilla $h$:n arvoilla; $k \propto L^2$ eli suhteellinen virhe $2\Delta L/L$; "muuttuu sisäenergiaksi" (ei "lämmöksi"); suuruusluokat 1,4–3,1 m/s ja 3–7 ms; kuvat (`model-v` käyrä seuraa $\sqrt h$:ta 0,4 px:n tarkkuudella, `model-v2`:n suoran kulmakerroin pienempi kuin katkoviivan).
- **Hissi:** pinta-alat ($\Delta v$ ja siirtymä), puolisuunnikassumma, ajautumismalli (virhe $\tfrac12 v_\text{loppu} t_\text{loppu}$ vahvistettu simulaatiossa: 0,484 m vs. 0,484 m; korjaus palauttaa matkan tarkasti 10,500 m:iin; $g$ mukana noin 2,4 km); kuvien nuolien suunnat ja mittasuhteet; terminologia ja suojauskohdat.
- **Muuntaja:** idealisoidun muuntajan kolme ehtoa ja $U_2/U_1 = N_2/N_1$:n johto, mallikuvaajan mittakaava (92 px/yksikkö, kulmakerroin 1), $U_1I_1 \ge P_1$ ja sen suunta (suurin pienellä kuormalla), epävarmuuden eteneminen, mittarien kytkentä ja turvaohjeet.
- **Visual (kaikki kolme):** kuvien merkitys sopii tekstiin, ei ylivuotoa, leikkautumista eikä näkyvää KaTeX-lähdekoodia; yksiköt ovat LaTeX-muodossa; **desimaalipiste-tarkistus:** kaikkien kolmen työtaulukot ovat tyhjiä pohjia (arvoina vain "0"), joten desimaalimerkkiä ei ollut tarkistettavaa (ei väärää positiivista kirjattu).

## Kolme arvokkainta korjausta
1. Leikkiauto: neutraali sanamuoto linearisoinnille yhteisessä tekstissä (M1).
2. Hissi: matka luetaan pysähtymishetkestä ja `t_loppu` määritellään (M2).
3. Muuntaja: tiedekatselmoijan viisi ehtoa/sanamuotoa (true-RMS, yliarvion ehto, "ei aivan sama", magnetointi, $P_2$) yhdellä pienellä tekstikorjauksella.

## Oppiminen (ei toteutettu)
Toistuva löydös on, että yhteinen (kaikissa moodeissa näkyvä) teksti paljastaa itsenäisen moodin ratkaisun (leikkiauto M1; aiemmin jousivakio "Miksi juuri nämä akselit?"). Ehdotus opettajalle: `investigations.py check` voisi varoittaa, jos `tuki`-lohkojen ulkopuolinen teksti sisältää sanat "linearisoi" tai "origon kautta kulkeva suora"; jaettu muutos, ei tehty. Samoin toistuva "taulukko pienellä näytöllä pinoutuu luetteloksi" (hissi, muuntaja) on jaettu komponenttikysymys.

## Menetelmä (koordinaattorille)
Visual-paketit tehtiin `review_packet.item_packet`:lla, tila pakotettu ei-PASSiksi scratch-skriptillä (ei lisätty). Raportit kirjoitettiin `docs/audits/2026-12-02-fy10-quality-audit-3/`-kansioon, ei `review/`-kansioihin; yhtäkään `review/`-tiedostoa ei muutettu. Mallit: visual ja pedagogia Sonnet (medium), tiede Opus (medium). Kulutus (subagenttien lopulliset kontekstit): visual 66 k + 60 k + 50 k, pedagogia 58 k + 60 k + 60 k, tiede 71 k + 72 k + 67 k eli yhteensä noin 565 k yhdeksältä katselmoinnilta, noin 190 k kohdetta kohti.

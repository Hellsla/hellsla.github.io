# FY10 quality audit (vain raportti) — 2026-11-30

`/quality-audit` ilman `--fix`-valitsinta. Vain tämä raportti ja katselmoijien raakaraportit (`2026-11-30-fy10-quality-audit/`) lisätään; sisältöä, `lang/`-tiedostoja, skriptejä tai pohjia ei muuteta. Opettaja valitsi auditoinnin koordinaattorin chatissa 2026-11-30 ("Quality audits FY10, FY14"). Korjaukset vasta opettajan luettua raportin. Malli: `2026-11-30-fy9-quality-audit.md` (PR #944).

**Opettajan rajaus FY10:lle:** kuviin ei ehdoteta uudelleenpiirtoa (opettaja piirtää ne itse); nimiöt ≥ 11 px riittävät. Raportissa on vain kuvien merkitykseen (väärä nimiö, ristiriita tekstin kanssa, puuttuva yksikkö kuvatekstissä) tai sivuun (sijoittelu, ylivuoto) liittyviä huomioita.

## Rajaus (otos)
FY10 ei ole yksi `/quality-audit`-kohde: kurssi koostuu 27 tutkimuksesta (`content/fi/tutkimukset/`) ja TVT-ohjeista (`content/fi/tvt/`, 10 kpl). Komento tukee yksittäistä tutkimusta ja TVT-ohjetta, mutta ei kokonaista kurssia, joten tehtiin otos: kaksi tutkimusta ja yksi TVT-ohje, kaikki kolme katselmoijaa (visual & editorial ensin, sitten pedagogia ja tiede rinnakkain), kukin täytenä auditointina (nykyisiin PASS-raportteihin ei nojattu). Kieli: suomi.

| kohde | tyyppi | hash |
|---|---|---|
| `fy10-heiluri` | tutkimus (heilurin jaksonaika, g) | `2b5163f052f69f7c` |
| `fy10-induktio` | tutkimus (sähkömagneettinen induktio, pulssit) | `3dc160f22d876a08` |
| `tvt-kuvaaja` | TVT-ohje (kuvaaja Graphical Analysis -ohjelmalla) | `999e1646e6ee0566` |

Ei otoksessa: muut 25 tutkimusta, muut 9 TVT-ohjetta, englanninkieliset ja selkokieliset versiot. Rajoitteet:
- Tutkimuksille ja TVT-ohjeille ei ole pedagogia- ja tiedepaketteja (`review_packet.py` tekee niille vain visuaalisen paketin); pedagogia- ja tiedekatselmoijat lukivat kohteiden tiedostot (`investigation.json`, `.md`, `teacher.md`; `guide.json`, `.md`) ja tarvittaessa kaappauksia suoraan. Pedagogiakatselmoija katsoi vain heilurin yhteenvetokuvan 390 px:ssä ja TVT-oppaan kuvaajan; Graphical Analysis -ohjelman valikkopolkuja ei voitu tarkistaa.
- Visuaalinen katselmoija avasi täysikokoisina: heiluri 11 kaappausta, induktio 7, tvt-kuvaaja 6 (lisäksi contact-1 jokaisesta). Avaamatta jäi mm. heilurin ja induktion contact-2/3, induktion `top-*` ja `open-ennusta-1280`, tvt-kuvaajan `page-390-1/4/5` ja `page-1280-3/4`; niiden sisältö arvioitiin lähdetekstistä.
- Tutkimusten hash on `investigations.py hash`, oppaan `guides.py hash`; ne olivat samat työn alussa ja lopussa.

## Edellytykset
- **Avoimet PR:t** (2026-11-30): #947, #941, #940, #938, #937, #936, #935, #933. Yksikään ei koske `fy10-heiluri`-, `fy10-induktio`- tai `tvt-kuvaaja`-sisältöä. Audit arvioi `mainin` nykytilan (`dd0ef725`).
- **`main`-CI**: viimeisin `fysiikkalabra-ci`-ajo `mainissa` oli tarkistettaessa kesken (edellinen onnistui). Ei punainen `main`.
- **Deterministiset tarkistukset**: `investigations.py check`: 27 tutkimusta ok; `guides.py check`: 10 ohjetta ok. Kaikki kolme katselmointia olivat jo PASS nykyisille hasheille; audit ajoi ne uudelleen kokonaan.

## Tulos

| kohde | visual & editorial | pedagogia | tiede |
|---|---|---|---|
| fy10-heiluri | PASS | **FAIL** (2 Major) | PASS |
| fy10-induktio | PASS | **FAIL** (3 Major) | PASS |
| tvt-kuvaaja | **FAIL** (1 Major) | **FAIL** (2 Major) | PASS |

Audit-FAIL ei poista sisältöä julkaisusta eikä ole portin raportti (se ei koskaan korvaa julkaisevaa PASSia).

Löydökset: **Critical 0 · Major 8 · Minor 34** (kahden katselmoijan samat löydökset lasketaan kummankin kohdalla). Visual: Major 1, Minor 13; pedagogia: Major 7, Minor 12; tiede: Major 0, Minor 9.

### Pisteet (1–5, vain annetut; tyhjä = ei pisteytetty)
| kohde | katselmoija | pisteet |
|---|---|---|
| fy10-heiluri | visual | kuvat 4, typografia 4, suomi 4, saavutettavuus 4 |
| fy10-heiluri | pedagogia | dim 2 = 4, dim 3 = 2, dim 5 = 4, dim 6 = 4 |
| fy10-heiluri | tiede | dim 1 = 5, dim 6 = 4 |
| fy10-induktio | visual | kuvat 4, typografia 4, suomi 4, saavutettavuus 4 |
| fy10-induktio | pedagogia | dim 2 = 3, dim 3 = 2, dim 5 = 4, dim 6 = 4 |
| fy10-induktio | tiede | dim 1 = 4, dim 6 = 4 |
| tvt-kuvaaja | visual | kuvat 3, typografia 4, suomi 4, saavutettavuus 3 |
| tvt-kuvaaja | pedagogia | dim 2 = 4, dim 3 = 3, dim 6 = 3 |
| tvt-kuvaaja | tiede | dim 1 = 5, dim 6 = 5 |

(Dimensio 4 ei koske tutkimuksia eikä ohjetta; dimensiota 5 ei pisteytetty ohjeelle; dimensioita 7–10 ei pisteytetty muilta kuin visuaaliselta.)

## Critical
Ei löytynyt.

## Major

### tvt-kuvaaja
1. **Visual: työvaiheen 1 Graphical Analysis -kuvakaappaus liian pieni** (kaappaukset `fig-1-390`, `page-390-2`, `page-1280-1`). Kappale osoittaa kuvan akselipainikkeita $V\ (\text{cm}^3)$ ja $m\ (\text{g})$, mutta niiden teksti ja taulukon arvot ovat lukukelvottomia, 390 px:ssä vielä enemmän kuin 1280 px:ssä (pikselikoot arvioitu kuvista, ei mitattu). Korjaus: tarkennusrajaus tai suurempi fontti kaappauksessa (kaappaus on koulun oma ohjelmakuva, ei piirros).
2. **Pedagogia: ohje ei kerro, mistä virhepalkin suuruus tulee eikä miten se annetaan ohjelmassa.** Epävarmuus esitetään, ei opeteta määrittämään. Menetelmä on tarkistamatta ohjelmasta. Korjaus: lyhyt ohje virhepalkin arvon lähteestä (esim. toistomittausten vaihteluväli) ja sen syöttämisestä.
3. **Pedagogia: tavoite "asteikot perustellusti" jää ilman perusteluja.** Ohje kertoo vain, mitä asetuksia ohjelmassa on; käsin piirtämisestä (jota koe vaatii) ei ole ohjetta. Korjaus: yksi perusteluesimerkki asteikon valinnasta.

### fy10-heiluri
4. **Pedagogia: tarkistusmittaus ei voi kumota ennustetta kulmasta.** Kulmakorjaus on noin 0,2 % kulmalla 10°, ja käsin otetun ajan hajonta on noin 1 %. Opiskelija voi päätellä väärin, ettei kulmalla ole vaikutusta. Korjaus: suurempi kulma vertailuun (esim. 40–45°, jossa $1+\theta^2/16$ antaa jo selvän eron) tai teksti, joka kertoo menetelmän erottelukyvyn.
5. **Pedagogia: "Käsittele tulokset" antaa johdon $T^2 = \tfrac{4\pi^2}{g}\,l$ heti kysymysten 1–2 alla** ilman, että opiskelija on yrittänyt (ks. `CLAUDE.md`: vastausta ei paljasteta ennen toimintaa). Korjaus: avaa johto laatikon taakse vastauksen jälkeen.

### fy10-induktio
6. **Pedagogia: "Tarkista vastauksesi tästä" -laatikko** (mallikuvaaja, erimerkkiset pulssit, $S = N\Delta\Phi$) vastaa käsittelykysymyksiin 1 ja 3 ennen kuin opiskelija vastaa.
7. **Pedagogia: pinta-alan ennustetta ei voi perustella annetulla tuella.** Induktiolaki on vain differenssimuodossa, eikä "pinta-ala = vuon muutos" ole sivulla ennen vastauslaatikkoa.
8. **Pedagogia: työmäärä ylittää tunnin** (kaksi suuretta, integrointi, anturi, laajennus), eikä integroinnille ole TVT-ohjetta. Korjaus: rajaa ydin ja siirrä laajennus valinnaiseksi tai lisää integrointiohje.

## Minor

### fy10-heiluri
- Visual: inline-`\dfrac` ($\Delta T = \Delta t/N$) venyttää riviväliä.
- Visual: merkintä $g = (g \pm \Delta g)$ käyttää samaa symbolia molemmilla puolilla (sama tiedekatselmoijalta).
- Visual: mallikuvaajan akseleilta puuttuvat yksiköt (opettaja päätti 2026-11-23, ettei yksikköä vaadita mallikuvaajan akselille; tiedoksi).
- Visual / pedagogia: "Päätät itse" -kappale noin 150 sanaa (yli 120); jaa luetteloksi.
- Pedagogia: *Teoriaa lyhyesti* antaa kaavan $T = 2\pi\sqrt{l/g}$ ennen *Suunnittele*-osaa, joten ennusteet 2–3 ovat luettavissa kaavasta (ennuste on kuitenkin ennen teoriaa).
- Pedagogia: sivu on pitkä (noin 14 puhelinruutua kaikki laatikot auki); työmäärä tunnille suuri.
- Tiede: `teacher.md` ei anna odotettuja tuloksia (esim. $g \approx 9{,}82\ \text{m/s}^2$, $T \approx 0{,9}$–$2{,0}\ \text{s}$); aikaepävarmuuden arvio vain kolmesta toistosta voi jäädä liian pieneksi.

### fy10-induktio
- Visual: opiskelijalle näkyvä "FY7:n sivut eivät ole vielä valmiina" vanhenee (sama pedagogialta: paljastaa sivuston tilan).
- Visual: jännite on induktiolaissa $e$, kuvissa ja tehtävissä $U$; teksti ei sano niiden olevan sama suure.
- Visual: inline-`\dfrac` kasvattaa rivin korkeutta.
- Visual: pulssikuvaajan akseleilta puuttuvat yksiköt eikä kuva itse sano olevansa mallikuvaaja (kuvateksti riittää merkinnäksi, opettaja 2026-11-23; tarkista).
- Visual / pedagogia: Mittaa-osion viimeinen kappale noin 130 sanaa, yksi hyvin pitkä virke (O-laatikon "Jos käämi on kytketty toisin päin…" jaettava kahtia).
- Pedagogia: "Tarkista kirjauksesi tästä" -laatikko yli 250 sanaa; jaa väliotsikoin. Laajennuksen lopun kysymykset (resistanssi, kierroslukujen suhde) ovat ilman tukea laajoja.
- Tiede: `teacher.md` ei kerro odotettuja tuloksia (huippujännite ≈ verrannollinen $v$:hen ja $N$:ään; pulssin ala ei riipu $v$:stä mutta kasvaa $N$:n mukana).
- Tiede: malli $U_\text{max} = c\,v$ edellyttää, että pudotuskorkeus on paljon suurempi kuin magneetin ja käämin pituus; sivu esittää tämän vain pohdittavana.
- Tiede: toistojen vaihteluvälin puolikas liitetään keskiarvon epävarmuudeksi; ohjeet (`physics-guardrails`) pitävät sitä vain hajonnan arviona.

### tvt-kuvaaja
- Visual / pedagogia: esimerkki vaihtuu kesken kappaleen ($T^2$ ja $l$ tekstissä, $V$ ja $m$ kuvakaappauksessa); sano, että kaappaus on eri aineistosta.
- Visual / pedagogia: työvaihe 3 on noin 170 sanan kappale; vaiheet 1 ja 3 tiheitä, asetukset luetteloksi.
- Visual: lämpötilaväli "$60\,{}^\circ\text{C}$:n ja $80\,{}^\circ\text{C}$:n" ahtaan näköinen.
- Visual: hyvän kuvaajan epävarmuusjanat vain pystysuorat, vaikka teksti mainitsee myös $\Delta x$.
- Pedagogia: ei harjoitusta; pieni taulukko ($l$, $T^2$, $\Delta T^2$), jonka kuvaajaa opiskelija vertaa hyvään, antaisi tarkistuksen; lisää "Tarkista ennen kuin jatkat" -listaan "akselit mallin mukaan".
- Tiede: "riippuvuus on tasainen" voi tulla luetuksi "suure on vakio"; "yhtä pitkä väli … aina" pätee vain lineaariselle asteikolle (hyväksyttävä yksinkertaistus).

## Mikä piti
Tiede laski uudelleen omilla skripteillä: heilurissa kulmat (l/10 → 5,7°, l/6 → 9,6°), suuren kulman kaava $T_0(1+\theta^2/16)$ vs. tarkka (1,0386 vs. 1,0400 45°:ssa), epävarmuuskaavat ja virhetapaukset (`teacher.md` oikein); induktiossa lain, Lenzin lain ja $S = N\Delta\Phi$ oikeellisuus, mallikuvaajan kahden pulssin pinta-alat (4094 ja 4101 px²) ja $v = \sqrt{2gh}$ pudotuskorkeuksilla 0,10–0,80 m ($1{,}40$–$3{,}96\ \text{m/s}$); ohjeessa huono ja hyvä kuvaaja samoilla keksityillä, merkityillä esimerkkiarvoilla ja sovite $g \approx 9{,}9\ \text{m/s}^2$ virherajoissa. Kuvissa ei ollut visuaalisen katselmoijan mukaan kelpoisuusvikoja; 11 px:n kuvatekstit hyväksyttiin säännön mukaisesti.

## Kolme arvokkainta korjausta
1. Paljasta vastaukset vasta toiminnan jälkeen: `fy10-heiluri`n johto ja `fy10-induktio`n "Tarkista vastauksesi tästä" -laatikko (Major 5 ja 6, myös 7).
2. `fy10-heiluri`n kulmakoe: suurempi kulma tai teksti menetelmän erottelukyvystä, jotta tarkistusmittaus voi kumota ennusteen (Major 4).
3. `tvt-kuvaaja`: tarkennettu kuvakaappaus (Major 1) sekä ohje virhepalkin lähteestä ja asteikon perustelusta (Major 2 ja 3).

## Menetelmä (koordinaattorille)
Visuaaliset paketit tehtiin `review_packet.item_packet`-funktiolla pakottamalla visuaalinen tila ei-PASSiksi (scratch-skripti, ei lisätty), koska tila "none" palauttaa tyhjän paketin voimassa olevalle PASSille; kaappaukset `screenshot.py <id> --if-stale` (`PW_CHROMIUM` asetettu esiasennettuun selaimeen, `requirements-ci.txt` asennettu). Pedagogia- ja tiedekatselmoijat saivat kohteiden tiedostopolut ilman pakettia (ei pakettireittiä tutkimuksille ja oppaille). Reitti kaikille kolmelle roolille `/quality-audit`issa tekisi tutkimus- ja ohjeauditoinneista tasaisempia (jaettu muutos, ei tehty). Kulutus (subagentit): visual 125 k, pedagogia 76 k, tiede 120 k, yhteensä noin 320 k (ei jaettu kohteittain).

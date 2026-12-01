# FY10 quality audit, toinen otos (vain raportti) — 2026-12-01

`/quality-audit` ilman `--fix`-valitsinta. Vain tämä raportti ja katselmoijien raakaraportit (`2026-12-01-fy10-quality-audit-2/`) lisätään; sisältöä, `lang/`-tiedostoja, skriptejä tai pohjia ei muuteta. Tehtävä: opettaja "Audit + fix all courses" (2026-11-30), "lisää työntekijöitä" ja "start new workers" (2026-12-01). Edellinen otos: `2026-11-30-fy10-quality-audit.md` (heiluri, induktio, tvt-kuvaaja).

**Opettajan rajaus FY10:lle (kuten edellisessä):** kuviin ei ehdoteta uudelleenpiirtoa; nimiöt ≥ 11 px riittävät. Kuvista raportoidaan vain merkitys (väärä nimiö, ristiriita tekstin kanssa, puuttuva yksikkö kuvatekstissä) ja sivu (sijoittelu, ylivuoto).

## Rajaus (otos)
FY10 on 27 tutkimusta (`content/fi/tutkimukset/`, kurssin `pathway`-järjestys) ja 10 TVT-ohjetta. Kurssin yksiköt ovat tutkimukset, joten kolmannekset ovat polun yhdeksän ensimmäistä, yhdeksän keskimmäistä ja yhdeksän viimeistä. Valittiin yksi jokaisesta, ja jokainen on eri kuin ensimmäisessä otoksessa:

| kolmannes | kohde | aihe | hash |
|---|---|---|---|
| 1. (polun kohta 7) | `fy10-jousivakio` | jousivakion määrittäminen (Hooke, värähtelylaajennus) | `5b106266d8d24ded` |
| 2. (kohta 12) | `fy10-kaasu` | kaasun tilanyhtälö (Boyle, isokoorinen muutos) | `c59cf6896e93b44b` |
| 3. (kohta 25) | `fy10-hiuksen-paksuus` | hiuksen paksuus laserin diffraktiolla | `e98134b4daccc02f` |

Kaikki kolme katselmoijaa ajettiin kullekin täytenä auditointina (visual & editorial ensin, sitten pedagogia ja tiede rinnakkain); nykyisiin PASS-raportteihin ei nojattu. Kieli: suomi. Hashit olivat samat työn alussa ja lopussa (katselmoijat tarkistivat).

**Kieliversiot.** Tehtävänannon "yksi myös en- ja fi-easy-versiona" ei voinut toteutua: FY10:n tutkimuksista ei ole englanninkielistä eikä selkokielistä versiota (`content/en/` ja `content/fi-easy/` eivät sisällä `tutkimukset/`-kansiota; `investigations.ids(lang)` palauttaa vain suomen). Käännöksiä ei keksitty eikä auditoitu. Jos opettaja haluaa FY10:n käännökset, ne ovat oma työnsä.

Rajoitteet (kuten edellisessä otoksessa):
- Tutkimuksille ei ole pedagogia- eikä tiedepaketteja (`review_packet.py` tekee niille vain visuaalisen paketin, jonka tilan pakotin ei-PASSiksi scratch-skriptillä, jota ei lisätty). Pedagogia- ja tiedekatselmoijat lukivat kohteiden tiedostot (`investigation.json`, `.md`, `teacher.md`) ja vain osan kaappauksista.
- Avatut kaappaukset: visual jousivakio contact-1/2 ja neljä kuvakaappausta; kaasu fig-1…4, top-1280, contact-1, page-1280-4/6, page-390-10; hiuksen paksuus fig-1…4, contact-1/3, page-1280-3. Pedagogia avasi vain yhden kaappauksen kustakin (jousivakio page-390-5, hiuksen paksuus contact-1, kaasu contact-2 ja kuvat), joten laajan näytön asettelua ei arvioitu pedagogian puolelta. Muut kaappaukset arvioitiin lähdetekstistä ja yhteenvetokuvista.

## Edellytykset
- **Avoimet PR:t** (2026-12-01): #993, #992, #991, #990, #989, #988, #987, #986, #985, #983, #979, #978, #977, #971, #970, #969, #968, #964, #963, #960, #951. Yksikään ei koske `fy10-jousivakio`-, `fy10-kaasu`- tai `fy10-hiuksen-paksuus`-sisältöä. #964 (FY10 Major-korjaukset) koskee vain heiluria, induktiota ja `tvt-kuvaajaa`.
- **`main`-CI**: työn alussa `fysiikkalabra-ci`-ajo `mainissa` (f43c6b17) oli kesken; edellinen (492f29ef) onnistui. Ei punainen `main`.
- **Deterministiset tarkistukset**: `investigations.py check`: 27 tutkimusta ok. Kaikki kolme kohdetta olivat jo PASS nykyisille hasheille kaikilta katselmoijilta.

## Tulos

| kohde | visual & editorial | pedagogia | tiede |
|---|---|---|---|
| fy10-jousivakio | PASS | PASS | PASS |
| fy10-kaasu | PASS | PASS | PASS |
| fy10-hiuksen-paksuus | PASS | PASS | PASS |

Löydökset: **Critical 0 · Major 0 · Minor 25** (visual 7, pedagogia 12, tiede 6). Yksikään katselmoija ei löytänyt estävää vikaa; tiedekatselmoijat laskivat luvut ja virhesuunnat uudelleen omilla skripteillä ja ne pitivät (ks. "Mikä piti"). Audit-PASS ei korvaa portin raporttia.

### Pisteet (1–5, vain annetut; tyhjä = ei pisteytetty)
| kohde | katselmoija | pisteet |
|---|---|---|
| fy10-jousivakio | visual | kuvat 4, typografia 4, suomi 4, saavutettavuus 4 |
| fy10-jousivakio | pedagogia | dim 2 = 4, dim 3 = 4, dim 6 = 5, dim 10 = 4 |
| fy10-jousivakio | tiede | dim 1 = 4, dim 6 = 5 |
| fy10-kaasu | visual | kuvat 4, typografia 5, suomi 4, saavutettavuus 4 |
| fy10-kaasu | pedagogia | dim 2 = 4, dim 3 = 4, dim 6 = 5, dim 10 = 4 |
| fy10-kaasu | tiede | dim 1 = 5, dim 6 = 5 |
| fy10-hiuksen-paksuus | visual | kuvat 4, typografia 5, suomi 4, saavutettavuus 4 |
| fy10-hiuksen-paksuus | pedagogia | dim 2 = 5, dim 3 = 4, dim 5 = 4, dim 6 = 5, dim 10 = 4 |
| fy10-hiuksen-paksuus | tiede | dim 1 = 5, dim 6 = 4 |

(Dimensio 4 ei koske tutkimuksia; dimensiota 5 ei pisteytetty jousivakiolle eikä kaasulle; visuaalinen katselmoija antaa kuvat, typografian, suomen ja saavutettavuuden.)

## Critical
Ei löytynyt.

## Major
Ei löytynyt. Vaihe 2 (sisältökorjaus, PR 2) ei siis ole tarpeen: Critical- ja Major-korjattavaa ei ole.

## Minor
Kohde ja todiste: katselmoijan raakaraportti `2026-12-01-fy10-quality-audit-2/audit-<rooli>-<id>.md`. Ehdotus on katselmoijan; mikään ei estä julkaisua.

### fy10-jousivakio
- Tiede: jousen oman massan vaikutus (`T = 2π√(m/k)` pätee vain jousen massan ollessa pieni) selitetään vain `tuki O OO` -laatikossa, joka on piilossa moodissa I, jossa laajennus on pakollinen; värähtelykuvan vakiotermille ei ole perustetta. Ehdotus: siirrä jousen massaa koskeva lause laatikon ulkopuolelle. "Pienillä värähtelyillä" on käytännöllinen ehto; olennaista on, että jousi pysyy kireänä lineaarisella alueella.
- Tiede / visual: merkintä `k = (k ± Δk) N/m` käyttää samaa symbolia suureena ja arvona (rivit 141, 165). Sama huomio edellisessä otoksessa (heiluri), joten kyse on toistuvasta tyylistä (ks. "Oppiminen").
- Pedagogia: "Miksi juuri nämä akselit?" -laatikko näkyy moodille OO, vaikka akselivalinta on OO:n oma perusteltava päätös.
- Pedagogia: Ennusta-kysymysten vastaukset (F = kx, origon kautta kulkeva suora) ovat Teoriassa seuraavassa osassa; hyväksyttävä vahvistavassa työssä.
- Pedagogia: sivu pitkä (noin 11 ruutua 390 px:ssä); loppuun jäävä YO-tyylinen Sovella-tehtävä nojaa ulkoiseen Yle-sivuun eikä ole merkitty valinnaiseksi.
- Pedagogia: punnusteline-vihje on yksi tiivis lohko; jaettavissa luetteloksi.
- Visual: mallikuvaajat ja värähtelykuvaaja ilman akseliyksiköitä (mallikuvaajan akselille ei vaadita yksikköä, opettaja 2026-11-23; ehdotus "kaavio, ei mittakaavassa" aria-labeliin).

### fy10-kaasu
- Visual: `investigation.md` rivi 172 päättyy "…luvussa [[apua:fy3-13|…]]." ja apulinkki piirtyy omaksi lohkokseen, joten rivi näyttää yksinäisen pisteen (kaappaus `page-390-10`). Korjaus: siirrä piste pois tai tee linkistä oma lause.
- Visual: asetelmakuva (`setup`) on vain "Osittain ohjattu" -laatikossa, joten itsenäisen moodin opiskelija ei näe sitä (sijoittelu, ei merkitys). Nimiö "vesihaude" on osin pullon peitossa (luettavissa; ei piirtoehdotusta).
- Pedagogia: Ennusta 1:n nopea puristus ja 4:n poikkeaman suunta eivät sisällä mittausvaihetta, joten opiskelijan oma data ei voi kumota niitä.
- Pedagogia: OO-laatikon ("Jos ruiskusarjan suora ei kulje origon kautta") toisen luettelokohdan selitys on luettelon ulkopuolinen kappale; tiivis puhelimella.
- Pedagogia: Laajennuksessa "Laske pV/T kummankin sarjan mittauksille" on epäselvä, koska pulloasetelman sarjalla ei ole mitattua V:tä.
- Pedagogia: Laajennus ei ole merkitty valinnaiseksi OO-moodissa.
- Pedagogia: Boylen mallikuvassa ei ole asteikkoarvoja (hyväksyttävä mallikuvana).
- Tiede: Kelvin-muunnos `T = θ + 273,15 K`, "θ on celsiuslämpötilan lukuarvo"; täsmällisempi `T = (θ + 273,15) K`.

### fy10-hiuksen-paksuus
- Visual: kuvan 4 (mallikuvaaja) akseleilla `x_m` ja `m` ei yksikköä eikä teksti sano kuvaa kaaviokuvaksi (kuvassa 2 sanoo). Kuva 3 (geometria) tulee lauseen "Kuvasta nähdään…" jälkeen; "alla olevasta kuvasta" lukisi paremmin.
- Pedagogia: "Mieti ainakin näitä" -kysymyksiin vastataan heti niiden jälkeen ilman portitusta.
- Pedagogia: sivu pitkä puhelimella (osiot lyhyitä, moodilaatikot piilottavat muiden moodien tekstin).
- Pedagogia: Ennusta 3 ja 4 (suuruusluokka, suurin epävarmuuslähde) vaikeita ensikertalaiselle; palataan Johtopäätöksissä.
- Tiede: `d = (d ± Δd) µm` käyttää d:tä suureena ja arvona (rivit 197, 226).
- Tiede: kulmakertoimen epävarmuus (`Δa`) voi tulla ohjelman keskivirheestä tai jyrkimmän ja loivimman suoran erotuksesta, ja summataan muihin suhteellisiin epävarmuuksiin; menetelmien erilaisuus voisi mainita yhdellä lausekkeella (hyväksyttävä yksinkertaistus).
- Tiede: `teacher.md` rivi 7 ("Etäisyys L mitataan laserista eikä hiuksesta varjostimeen") on yleisten virheiden luettelossa oikein, mutta yksinään luettuna kuulostaa ohjeelta; virhe on vain 1–2 %.

## Mikä piti
- **Jousivakio:** kulmakerroin ja vakiotermi eri akselivalinnoilla (F–x, F–l, akselit vaihdettu: kulmakerroin 1/k), esikiristetyn jousen vakiotermi, punnustelineen käsittelytavat (ja negatiivinen vakiotermi, kun ne sekoitetaan), värähtelysuora (kulmakerroin 4π²/k, positiivinen vakiotermi jousen massasta), Δk/k = Δa/a, ääriviivamenetelmän puolikas vaihteluväli ja mallikuvan geometria.
- **Kaasu:** lämpötilasuhde 313,15/293,15 = 1,068, joten paine ei kaksinkertaistu; 1 kPa·ml = 1 mJ; ylipaineesta saatu vakiotermi −101,3 kPa; letkun tilavuuden (1–2 ml) vaikutus (1/V, p) -suoran vakiotermiin ja kaarevuuden suunta; kuolleen tilavuuden vaikutus isokoorisen suoran kulmakertoimeen (0,346 → 0,336 tai 0,316 kPa/K, nollapaine alle 0 K); epävarmuuden eteneminen (alle 0,1 % poikkeama ensimmäisen kertaluvun kaavoista); adiabaattinen kerroin 2^1,4 ≈ 2,64; isokoorikuvan mittakaava (0,9505 ja 0,9504 px/K, korkeussuhde 1,366 vastaa 373/273).
- **Hiuksen paksuus:** minimiehto, Babinetin periaate ja mallin neljä ehtoa; kaukokentän raja d²/λ (4–15 mm hiukselle, 0,14 m 0,3 mm langalle, alle 2–4 m); pienen kulman arvio (alle 1 % alle 0,1 rad, todellinen ero 0,50 %); ensimmäisen minimin paikka 13–52 mm ja sivumaksimit 4,7 % ja 1,7 % keskimaksimista; päästä päähän -testi synteettisillä minimipaikoilla (tarkka kaava, suoran sovitus origon kautta): paksuus palautui 0,07 %:n tarkkuudella; kolmen kuvan pikselipaikat vastasivat tekstiä.
- Visual: kuvien merkitys ja teksti sopivat yhteen kaikissa kolmessa; ei ylivuotoa, leikkautumista eikä näkyvää KaTeX-lähdekoodia; yksiköt ovat LaTeX-muodossa proosassa (skriptitarkistus kaasulle).

## Kolme arvokkainta korjausta (valinnaisia; mikään ei estä)
1. Jousivakio: siirrä jousen massaa koskeva lause `tuki`-laatikon ulkopuolelle, jotta moodin I opiskelija ymmärtää värähtelykuvan vakiotermin.
2. Kaasu: korjaa rivin 172 yksinäinen piste (apulinkin jälkeen) ja tarkenna "kummankin sarjan" Laajennuksessa.
3. Yhteinen merkintätyyli: `X = (X ± ΔX) yksikkö` (jousivakio, hiuksen paksuus, aiemmin heiluri) ja Kelvin-muunnos `T = (θ + 273,15) K`.

## Oppiminen (ei toteutettu)
Sama merkintä `X = (X ± ΔX) yksikkö` on nyt löydetty kolmesta FY10-tutkimuksesta (heiluri, jousivakio, hiuksen paksuus). Ehdotus opettajalle: päätös yhteisestä merkinnästä (esim. `X = (…± …) yksikkö`), jonka jälkeen `investigations.py check` voisi varoittaa mallista; jaettu muutos, ei tehty. Samoin toistuva "Laajennus ei ole merkitty valinnaiseksi" (jousivakio, kaasu) on rakenteellinen kysymys, jonka päättää opettaja.

## Menetelmä (koordinaattorille)
Visuaaliset paketit tehtiin kuten ensimmäisessä otoksessa (`review_packet.item_packet`, visuaalinen tila pakotettu ei-PASSiksi scratch-skriptillä, ei lisätty); kaappaukset `screenshot.py <id> --if-stale` (`PW_CHROMIUM` esiasennettuun selaimeen). Pedagogia- ja tiedekatselmoijat saivat tiedostopolut ilman pakettia. Mallit: visual ja pedagogia Sonnet (medium), tiede Opus (medium). Kulutus (subagentit, katselmoijien viimeiset kontekstit): visual 56 k + 57 k + 63 k, pedagogia 48 k + 58 k + 49 k, tiede 62 k + 83 k + 64 k eli yhteensä noin 540 k yhdeksältä katselmoinnilta, noin 180 k kohdetta kohti.

# FY7 quality audit, kolmas otos (vain raportti) — 2026-12-02

`/quality-audit FY7` ilman `--fix`-valintaa, KOLMAS OTOS. Opettaja: "Audit + fix all courses" (2026-11-30) ja 2.12. "82 % used … How to use all of it?". Aiemmat otokset: `2026-11-30-FY7-quality-audit.md` (fy7-2, fy7-9, fy7-14, Sovella, koe) ja `2026-12-01-FY7-quality-audit-2.md` (fy7-5, fy7-8, fy7-13). Tähän PR:ään tulevat vain tämä raportti ja katselmoijien raakaraportit (`2026-12-02-FY7-quality-audit-3/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Major-korjaukset ovat PR 2:ssa.

## Otos
Kolme lukua, joita kumpikaan aiempi otos ei kattanut, yksi kurssin kustakin kolmanneksesta (luvut 1–5, 6–10, 11–16). Kaikki kolme katselmoijaa (visual & editorial, pedagogy, science) ajettiin täytenä auditointina; nykyisiin PASS-raportteihin ei nojattu.

| kohde | sisältö (hash) | kielet ja osat |
|---|---|---|
| fy7-3 Virtajohtimen ja käämin magneettikenttä | fi `097b6275db3d0571` (tehtäväsarja `61af862a9c150717`) | fi: luku ja tehtävät (tehtävien visual) |
| fy7-7 Generaattori ja vaihtovirta | fi `ca309097b118a6c4` (tehtäväsarja `782a75dc3a8da30e`) | fi: luku ja tehtävät (tehtävien visual) |
| fy7-12 Kokonaisheijastuminen ja valokuitu | fi `6483ff14ff3d98cf` (tehtäväsarja `8f2ecbbabde652e0`) · en `dd987eeea719edd7` (`ae54749381545bc8`) · fi-easy `507263f8ccb03335` (`6334facfe3bfb2b6`) | fi, en ja fi-easy; tehtävien visual kaikilla kolmella kielellä |

Rajaukset (katselmoijien omat): visual-katselmoijat avasivat kaappauksista valikoiman (kuvat 390 px:llä, simulaatio, esimerkki, osa tehtävistä) ja arvioivat muut yhteenvetoarkeista ja asettelutarkistuksista; science ja pedagogy arvioivat luvun (tehtäväsarjat vain visual); pedagogy avasi korkeintaan kaksi kolme kaappausta; en- ja fi-easy-versioiden science ja pedagogy arvioivat käännöstä paketin tekstiin, eivät suomenkieliseen lähteeseen. Tehtävien kaappaukset ovat luvun `review/shots/`-kansiossa, ei `exercises/review/shots/`-kansiossa (paketin teksti on tässä virheellinen). Ei otosta: luvut fy7-1, 4, 6, 10, 11, 15, 16, Sovella ja koe en/fi-easy-kielillä, sekä fy7-3 ja fy7-7 en/fi-easy-kielillä.

## Esitarkistukset
- Avoimet PR:t (2026-12-02): FY7:n sisältö-PR #992 koskee lukuja fy7-8 ja fy7-13, ei tämän otoksen lukuja. #1016 (itsearvion väittämät, FY7 muiden kurssien joukossa) ei muuta tämän otoksen tiedostoja (tarkistettava PR 2:n alussa uudelleen).
- Deterministiset tarkistukset: `round.py fy7-3`, `fy7-7`, `fy7-12` kaikilla kielillä: checks ok, ei katselmoitavaa (kaikki nykyiset PASSit voimassa).
- Desimaalipiste taulukoissa: vain aiemmista otoksista tiedettiin väärä positiivinen (build näyttää pilkun); mitään desimaalipisteeseen perustuvaa löydöstä ei kirjattu tähän raporttiin.

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy7-3 (fi) | PASS · tehtävät PASS | PASS (1 borderline Major) | **FAIL** (1 Major) |
| fy7-7 (fi) | PASS · tehtävät PASS | PASS | PASS |
| fy7-12 (fi) | PASS · tehtävät PASS | PASS | PASS |
| fy7-12 (en) | PASS · tehtävät PASS | PASS | PASS |
| fy7-12 (fi-easy) | PASS · tehtävät PASS | **PASS, 1 Major** | PASS |

Auditointi-FAIL ei poista sisältöä sivustolta eikä ole portin raportti.

**Löydökset: Critical 0 · Major 2 (+1 raja-Major) · Minor useita kymmeniä** (Minorit tiivistettynä alla, tarkasti raakaraporteissa).

## Critical
Ei yhtään.

## Major
1. **fy7-3 (fi), siirtotehtävän lähtökohta on fysiikaltaan väärä** (science, FAIL; luokka A). Kohde: `inquiry.json` rivi 359 (`siirto`, prompt); katselmoijan rivinumero 681 tarkoittaa tiedoston muotoilematonta lukua. Todiste: "Laboratoriossa halutaan tutkia elektronisuihkua ilman Maan magneettikentän vaikutusta. Suihku kulkee pitkän käämin akselilla, ja käämi on suunnattu niin, että sen akseli on Maan magneettikentän suuntainen." Magneettikentän suuntaisesti liikkuva hiukkanen ei koe magneettivoimaa ($F = qvB\sin\alpha$, $\alpha = 0$; luku *Varatun hiukkasen liike sähkö- ja magneettikentässä*), joten kumottava kenttä ei vaikuta tähän suihkuun lainkaan. Luvut (0,27 A) ovat oikein. Korjausehdotus: säilytä luvut ja muuta vain tarkoitus, esim. "halutaan käämin sisälle lähes magneettikentätön tila herkän magneettikenttäanturin nollaamista varten"; vihjeet, virheet ja ratkaisu pysyvät. Tarkistettava en- ja fi-easy-versiot (fy7-3:n käännökset eivät kuuluneet otokseen mutta sisältävät saman tehtävän).
2. **fy7-12 (fi-easy), Koe 1:n johdanto antaa kynnysarvon valmiiksi** (pedagogy, Major, A). Kohde: `content/fi-easy/FY7/fy7-12/inquiry.json`, `koe-1`, `intro` (rivi 116). Todiste: "Kirjaa ainakin kulmat 0°, 10°, 14° ja 15°. Vertaa joka rivillä tulokulmaa α rajakulmaan" ja numeerinen kysymys pyytää suurinta kokonaista astetta; opiskelija ei etsi kynnystä vaan lukee sen kahdelta pyydetyltä riviltä. Sama teksti on suomen- ja englanninkielisessä versiossa (rivi 116 ja vastaava); niiden katselmoijat eivät kirjanneet sitä Majoriksi, mutta kohta on sama, joten korjataan kaikilla kolmella kielellä. Korjausehdotus: pyydä ensin kulmat 0°, 10°, 20°, 30° ja anna kysymyksen vaatia välin kaventamista (esim. "kirjaa ainakin neljä kulmaa 0° ja 30° väliltä ja etsi sen jälkeen suurin kulma, jolla valo vielä pysyy ytimessä"). Tarkista `ennuste-kulma`:n oikean vaihtoehdon palaute (ks. Minor) ja `lesson-answers.py`:n koe-1-vastaus.
3. **fy7-3 (fi), Tutki-vaiheen tehtävät `mittaus` ja `epavarmuus` vaativat tiedon ennen Teoriaa** (pedagogy, raja-Major, katselmoijan oma luokitus Minor "borderline Major"). Kohde: `inquiry.json`, `mittaus` ja `epavarmuus`. Todiste: opiskelijan pitää tunnistaa kulmakerroin $A = \mu_0 N / l$ ja epävarmuuksien summasääntö ennen Teoria-vaihetta, jossa ne esitellään; vain vihjeet antavat ne, eikä Pohjatiedoissa ole kumpaakaan. Lisäksi molemmat ovat ydintehtäviä kahden kokeen jälkeen (noin 70–80 min). Korjausehdotus: `mittaus`-vihje 1 sanoo suoraan $B = \mu_0 (N/l) I$; `epavarmuus` pidetään vihjeineen; vaihtoehtoisesti `epavarmuus` valinnaiseksi. Luetaan Majoriksi vain, jos PR 2 mahtuu pieneen muutokseen (vihje); muuten Minor.

## Minor (tiivistettynä, tarkka teksti raakaraporteissa)
### fy7-3
- Science: `ennuste-1`-palaute "tuottavat lähinnä lähimmät kierrokset" voi tulkita "vain lähimmät kierrokset"; alkuilmiön "lähes poikittain" 3 A:lla vaatii langan olevan noin 1 cm:n päässä (voi mainita).
- Pedagogy: langan ympyräkenttä, oikean käden sääntö ja 1/r-laki eivät tutkittavina (vain Pysähdy ja tarkistus); `pohdi` kysyy kolmea keinoa (virta, kierrostiheys, rautasydän), mutta rautasydäntä ei tutkita; `virhe`-tehtävän neljäs vaihtoehto heikko; työmäärä yläraja.
- Visual: langan kenttäkuvassa $B$-tunniste kelluu irti nuolesta; kelan mittakuva ahdas 390 px:llä; sähkömagneettikuvan kytkimen rako ja romu pieniä; esimerkin vaiheen 4 yksikköketju päättyy "= T" ilman Vs/m²; simulaation kangas 1280 px:llä tyhjä kaista lukeman yllä.
- Tehtävät (visual): datataulukoiden kuvatekstit 3–4 riville kapeassa taulukossa (3-14, 3-22, 3-9; jaettu komponentti); kuvaajat 3-17 ja 3-18 poikkeavat toisistaan (apuviivat, viivan pituus); 3-17:n vastauschip $5{,}0 \cdot 10^2$ vs. ratkaisun 497 (johdonmukainen, perusteltu); 3-16:n mallivastauksessa pinotut murtoluvut ja =-merkit eivät kohdistu.
### fy7-7
- Science: `lesson.md` 132 "paljon magneettinapoja" ilman perustetta (puolen lauseen selitys: useampi napapari → useampi jakso kierrosta kohti) ja kohta 141 "taajuus = pyörimistaajuus" ilman ehtoa; "ilman liukurenkaita ja harjoja" pätee vain suurelle kuormavirralle, magnetointi tarvitsee oman ratkaisunsa (`exit-ticket.json` 8, `lesson.md` 132).
- Pedagogy: askel "keskimääräinen teho on puolet huipusta → $U = U_0 : \sqrt{2}$" vain vihjattu ($P = U^2 : R$ yhdellä lauseella); johdanto nimeää mekanismin ("jotakin pyörii magneettikentässä"); Ydinajatuksen "vuo vaihtelee tasaisesti" voi lukea vakiomuutosnopeutena; luenta näyttää aina $e_0$ ja $U$, mutta koe pyytää vain yhden pysäytyksen (huipulla; toinen nollakohdassa testaisi ennusteen toista puolta); tuulivoimakappale noin 130 sanaa ja päättyy tilastolohkoon.
- Visual: Kaava-osion symbolilistan yksiköt tavallisena tekstinä (Wb), (V), (T), (m²), (Hz) (LaTeX-sääntö, objektiivinen); phi-e-kuvassa "e"-akselin otsikko tiukasti ylemmän kuvaajan lukujen alla 390 px:llä; derive-kuvan $I$ ja $b$ koskettavat kenttäviivoja; esimerkin vaiheen 7 yksikköketju epätasainen.
- Tehtävät (visual): datataulukot (L2-05, L2-06, L3-04) kapeassa laatikossa; L2-01-ratkaisun Järkevyys-kohdassa "pyörimisnopeutta 1200" ilman yksikköä; tasojen otsikot kahdelle riville 390 px:llä.
### fy7-12 (fi)
- Science: `lesson.md` 65 "hieman enemmän" aliarvioi viiveen (n ≈ 1,47: noin 47 % pidempi kuin tyhjiössä); `lesson.md` 73 timanttikuvassa valon pitäisi poistua suoraan ylös toisen heijastuksen jälkeen, kuva näyttää ylös oikealle (kuva merkitty "ei mittakaavassa", opettajan hyväksymä); `inquiry.json` 108 säteen kuva sopii monimuotokuituun, pitkät yhteydet ovat yksimuotokuitua (C).
- Pedagogy: `tarkistus-3` kriteeri 4 ("Mittaan tulokulmat rajapinnan normaalista") ei kysytä eikä mallivastauksessa; työmäärä (viinilasi, timantti, endoskooppi, kulkuaika) ylittää slotin tavoitteen; asetelmakuva Tiivistelmän jälkeen ja kuvan lamppu nimetään vain tiivistelmässä; `check-1`:n oikea vaihtoehto pisin ja tarkin; timanttikuvan aria-label sanoo valon heijastuvan kahdesti, 390 px:n kaappaus näyttää yhden.
- Visual: simulaation kuitu juoksee kankaan oikean reunan yli 390 px:llä (malliruudun "ei mittakaavassa" ei riitä, lyhyt vihje); Kaava-osion ja esimerkin johtoketju sama.
- Tehtävät (visual): taulukoiden 12-14, 12-15, 12-23 kuvatekstit kolmelle riville; 12-9:n kuvaajan y-akselilla ei 15°-merkkiä; sisäkkäiset murtoluvut 12-13:n ja 12-20:n Kaava-riveillä pieniä; 12-17:n Mallivastaus yksi pitkä kappale.
### fy7-12 (en)
- Science: `check-1`:n oikean vaihtoehdon palaute "angle of refraction would exceed 90°" (tarkoittaa: sini yli 1, kuten `lesson.md` sanoo); 15 km:n ja 50–100 km:n luvuilla ei lähdettä (C-Lion1:llä on); kuidun lasille n ≈ 1,47, esimerkissä ja simulaatiossa ytimelle 1,48 (yksi lause).
- Pedagogy: yhteys laserin kulman päätypinnalla ja tulokulman seinällä välillä ($\alpha = 90^\circ - \theta_1$) vain simulaation suljetussa laatikossa ja mallivastauksissa, vaikka ennuste 1, koe 1 ja check 3 nojaavat siihen (yksi lause Optical fibre -osioon; sama kohta fi- ja fi-easy-versioissa tarkistettava); `koe-2`:lla ei omaa kysymystä; timantti ylittää slotin tavoitteet (lähtölipun toinen kysymys voisi koskea kuitua); `ennuste-kuori`:n palaute voi lukea kuoren olevan ilmaa huonompi.
- Visual: veden kuvan osittaisheijastuksen kehykset heikot 390 px:llä; kuidun kuvassa pinnoitteen osoitin ylittää kuoren raidan, päätykuvan ympyrällä ei kuvatekstiä; "Kept constant:" -tunniste murtuu kapeassa sarakkeessa; viinilasin kuva irti kappaleestaan 1280 px:llä, kuvateksti leikkautuu kaappauksessa; aligned-rivit keskitetty, ei =-merkkien mukaan 390 px:llä (jaettu).
- Tehtävät (visual): 12-4:n muunnosrivi "1 m/s = 1/1000 km/s" pieninä pinottuina yksiköinä (kirjoita $10^{-3}$ km/s); aligned-lohkot porrastuneet 12-7:ssä ja 12-20:ssa; kuvaajan yksikkö "(°)" yksin akselin yllä; "Give the answer in X" -rivin paikka vaihtelee.
### fy7-12 (fi-easy)
- Science: check-1-palaute "yli 90°" (kuten en); tiivistelmän (`lesson.md` 249) "valaisimissa" ei esiinny tekstissä, vain lopetuskuvassa; check-1:n oikeasta vaihtoehdosta puuttuu "…aineeseen, jonka taitekerroin on pienempi".
- Pedagogy: `ennuste-kulma`:n oikean vaihtoehdon palaute kertoo 14°/15°-arvot ja "valoa vuotaa" ennen kuin opiskelija on ajanut Kokeen 1 (pidä numerot vasta paljastuksessa); `tarkistus-3` kriteeri 4 kuten fi; työmäärä kuten fi; sekakäyttö "kokonaisheijastus" / sanasto "kokonaisheijastuminen"; lause "Rajapinnan lähelle syntyy hyvin nopeasti vaimeneva sähkömagneettinen kenttä" liian vaikea fi-easy-tasolle (selitä tai poista).
- Visual: kuidun kuvan "ydin n1" -osoitin päättyy kuoren reunaan, ei ytimeen; veden kuvan heijastuneet säteet vaaleita 390 px:llä; lausepari "Siksi sukeltaja näkee vedenpinnan peilinä… Peilistä näkyy pohja." voi yhdistää; simulaation lukema tiheä.
- Tehtävät (visual): L2-08:n lause "Jos kulmaa 40,0° pitää tulokulmana, on mitannut…" kömpelö, ehdotettu korjaus raportissa; L3-05:n vastauslaatikon "16 mm" jälkeen irrallinen rivi "(16,1 mm)"; L3-04:n "viiveluku" ilman selitystä ensimmäisessä käytössä; 12-9:n ja 12-18:n kuvaajissa y-akselin 0:n alla rako ja käyrä päättyy noin 22°:een.

### Toistuvaa kaikkialla (jaetut komponentit, ei per luku)
- Datataulukoiden kuvatekstit murtuvat kapeassa taulukossa (fy7-3, fy7-12): jaettu `site.css`/taulukkokomponentti; opettajalle.
- Aligned-rivit keskitettyinä eivätkä =-merkkien mukaan 390 px:llä (en); jaettu.
- Näitä ei korjata PR 2:ssa (jaetut tiedostot).

## Pisteet (1–5, vain missä katselmoija antoi)
| kohde | pedagogy (dimensiot) | science 1 · 6 | visual: kuvat · typografia · suomi · saavutettavuus |
|---|---|---|---|
| fy7-3 fi | 4 · 4 · 4 · 4 · 4 | 4 · 5 | luku 4·5·4·4; tehtävät 5·5·5·4 |
| fy7-7 fi | 5 · 4 · 5 · 4 · 5 | 5 · 4 | luku 4·4·4·5; tehtävät 4·4·4·4 |
| fy7-12 fi | 4 · 4 · 4 · 5 · 4 | 5 · 5 | luku 5·4·4·4; tehtävät 4·4·4·4 |
| fy7-12 en | 4 · 4 · 5 · 4 · 5 | 5 · 5 | luku 4·4·4·4; tehtävät 4·4·4·4 |
| fy7-12 fi-easy | 4 · 4 · 4 · 4 · 5 | 5 · 5 | luku 4·4·4·4; tehtävät 4·5·4·4 |

(Pedagogyn dimensioiden nimet vaihtelivat paketin mukaan, ks. raakaraportit; fy7-3:n viisi pistettä ovat sen raportin omat. Dimensioita 7–10 pisteytti vain visual-katselmoija.)

## Mikä piti
Kaikki luvut laskettiin katselmoijien omilla skripteillä uudelleen kaikissa viidessä paketissa (fy7-3: langan kuvaaja, Pysähdy, esimerkki, kokeet, sovitus ja $\mu_0$, siirto, tarkistus; fy7-7: esimerkki, siirtotehtävä virhearvoineen, vedenkeitin, kokeet, verkon arvot; fy7-12: kriittiset kulmat, simulaation $\alpha$ ja $\alpha_\text{r}$, Kokeen 1 raja 14,03°, kulkuaika 5,743 ms virhearvoineen, virhe 40,6°, kertaus 19,7°): ei yhtään väärää lukua. Piirrokset (langan kuvaaja, kriittisen kulman kuvaaja) ovat mittakaavassa; simulaatiot toteuttavat luvun mallin ja `simState` antaa mitatut arvot; jokaisessa ennustuksessa ja tarkistuksessa on yksi oikea vaihtoehto ja jokaisen väärän vaihtoehdon palaute on oikein.

## Kolme arvokkainta korjausta
1. fy7-3: siirtotehtävän tarkoitus (kumottava Maan kenttä ei vaikuta akselin suuntaiseen suihkuun) — science-FAIL (Major 1); ja mittaus-vihje, joka antaa kulmakertoimen ennen Teoriaa (Major 3).
2. fy7-12: Kokeen 1 johdanto ei saa antaa kynnysarvoa valmiiksi, kaikilla kolmella kielellä (Major 2); samalla `ennuste-kulma`-palaute ja `tarkistus-3`:n kriteeri 4.
3. fy7-7 ja fy7-12: objektiiviset pienet korjaukset (Kaava-symbolilistan yksiköt LaTeXiksi, "ilman liukurenkaita" -ehto, $\alpha = 90^\circ - \theta_1$ -lause, "hieman enemmän" -sanamuoto).

## Menetelmänote
`review_packet.py` palauttaa mode none ajantasaisille raporteille, joten visual-paketit tehtiin pakottamalla scope täyteen kertakäyttöskriptillä (ei commitoitu, scratchpadissa) ja ohjaamalla raportit `audit-<rooli>.md`-tiedostoihin; science ja pedagogy `review_packet.py --audit`. Raakaraportit ovat kansiossa `2026-12-02-FY7-quality-audit-3/` nimillä `audit-<rooli>-<kieli>-<luku>[-exercises].md`; työkopiot `content/**/review/audit-*.md` poistettiin tästä PR:stä, koska PR 1 on vain docs. Kulutus: 20 katselmoija-ajoa (science 5 Opus; pedagogy 5 ja visual 10 Sonnet, tehtäväsarjojen ajot mukaan lukien); katselmoijien omien kontekstien summa noin 1,4 M (science noin 450 k, pedagogy noin 330 k, visual noin 600 k), ei jaettu kohteittain; round.py, kaappaukset ja paketit eivät kuluta mallia. Pedagogy-ajot avasivat kaksi–kolme kaappausta, joten kuvien ja puhelinkäytön arvio nojaa visual-ajoihin.

## Tilanne ja seuraava vaihe
Vaihe 2 (PR 2) korjaa Major 1–2 (ja Major 3, jos pieni) sekä objektiiviset Minorit (LaTeX-yksiköt fy7-7:n symbolilistassa, "ilman liukurenkaita" -ehto, kuvatekstit ja aria-label, sanamuodot), kun sisältö-PR-tarkistus on tehty. Jaetut asiat (taulukon kuvatekstit, aligned-rivien kohdistus) ja uudet tai muutetut piirrokset (fy7-12:n timanttikuvan reitti, fy7-3:n langan $B$-tunniste, kuitukuvan osoitin, simulaation kuitu kankaan reunan yli) jäävät "Opettajalle palattuaan" -listaan.

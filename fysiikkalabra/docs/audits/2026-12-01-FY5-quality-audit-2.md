# FY5 quality audit, toinen otos (vain raportti) — 2026-12-01

`/quality-audit` ilman `--fix`-valintaa (opettaja 2026-11-30 "Audit + fix all courses", 2026-12-01 "lisää työntekijöitä"). Ensimmäinen otos: `2026-11-30-FY5-quality-audit.md` (fy5-4, fy5-9, fy5-15, Sovella, koe). Tähän PR:ään tulevat vain tämä raportti ja raakaraportit (`2026-12-01-FY5-quality-audit-2/`) sekä round.py:n kirjoittamat `review/checks.txt`- ja `audit-*.md`-raportit; sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. `docs/tyojono.md`:ää ei muuteta.

## Otos
Kolme lukua, joita ensimmäinen otos ei kattanut (mekaniikka, gravitaatio, aallot), suomeksi kokonaan (luku + tehtäväsarja), `fy5-12` lisäksi en ja fi-easy. Kaikki kolme katselmoijaa, visual & editorial ensin; jokainen täytenä auditointina (voimassa olevia PASS-raportteja ei käytetty; visual-paketit pakotettu `full`-tilaan ohjelmallisesti, ei skriptimuutosta, kuten ensimmäisessä otoksessa).

| kohde | mitä | hash |
|---|---|---|
| `fy5-2` fi, Kappaleen tasapaino | luku (visual, pedagogy, science), tehtävät (visual) | `23d1296357805336`, tehtävät `cad095f844334ca5` |
| `fy5-6` fi, Satelliitit ja planeetat | luku (kaikki kolme), tehtävät (visual) | `615a5908ca925bb6`, `6686402cbc67b037` |
| `fy5-12` fi, Superpositio ja interferenssi | luku (kaikki kolme), tehtävät (visual) | `46abba073849234b`, `d46ab117a3ae9b49` |
| `fy5-12` en | luku (kaikki kolme), tehtävät (visual) | `35ff25f1d4829870`, `fc0cbaa8df160143` |
| `fy5-12` fi-easy | luku (kaikki kolme), tehtävät (visual) | `35eba6679b24fc5b`, `b636c5fd2987e576` |

Rajaukset: tehtäväsarjoille tehtiin vain visual-auditointi (kuten ensimmäisessä otoksessa; science/pedagogy-paketti ei pyydä niitä). Katselmoijat avasivat kaappauksista osan; täsmälliset "Checked"-listat ovat raakaraporteissa. Poikkeamat: fy5-12 fi:n visual-katselmoija luki paketin `inquiry.json`-osasta vain alun (rivit 1–436/1591) eli sen tehtävät jäivät visual-puolelta lukematta; en-pedagogy ei ajanut hashia uudelleen lopussa (alun hash `35ff25f1d4829870`); fy5-12 fi-easy:n kaappauksissa ei ollut 390 px:n tehtäväkuvia (asettelu perustuu `check_layout.py`:hyn). Muut 14 lukua ja Sovella/koe jäivät otoksen ulkopuolelle.

## Esiehdot
- Avoimet PR:t 2026-12-01: ei FY5-sisältö-PR:ää (haku `is:pr is:open FY5` tyhjä; FY5:n aiemmat PR:t #940 ja #965 on yhdistetty). Audit arvioi `main`in tilaa (`5b00a218`).
- Deterministiset tarkistukset: `round.py fy5-2,fy5-6,fy5-12 --lang fi,en,fi-easy` kaikki `ok`; kaikki kolme katselmointia olivat jo PASS nykyisille hasheille ("no review needed").

## Tulos

| kohde | visual & editorial | tehtävät (visual) | pedagogy | science |
|---|---|---|---|---|
| fy5-2 fi | PASS | PASS | PASS | PASS |
| fy5-6 fi | PASS | PASS | PASS | PASS |
| fy5-12 fi | PASS | PASS | PASS | PASS |
| fy5-12 en | PASS | PASS | PASS | PASS |
| fy5-12 fi-easy | PASS | PASS | PASS | PASS |

Löydökset: **Critical 0 · Major 0 · Minor** ks. alla. Yksikään katselmoija ei kirjannut Blocking-löydöstä; ei oletettuja virheitä: jokainen alla oleva kohta on katselmoijan raportissa, ja science-katselmoijat laskivat jokaisen luvun, kokeen ja tehtävän luvut itse uudelleen (kaikki täsmäsivät `lesson-answers.py`:hin ja teksteihin).

### Pisteet (1–5)
| kohde | visual (kuvitus · typografia · suomi · saavutettavuus) | pedagogy (dim 2·3·4·5·6) | science (fysiikka · johdonmukaisuus) |
|---|---|---|---|
| fy5-2 | 4·5·4·4 (tehtävät 4·4·4·4) | 5·4·4·5·4 | 5 · 5 |
| fy5-6 | 5·4·4·4 (tehtävät 4·5·4·4) | 5·4·4·4·4 | 5 · 5 |
| fy5-12 fi | 4·5·5·4 (tehtävät 4·4·5·4) | 4·4·4·4·5 | 5 · 4 |
| fy5-12 en | 4·4·4·4 (tehtävät 4·4·4·4) | 4·4·5·4·4 | 5 · 5 |
| fy5-12 fi-easy | 4·5·4·4 (tehtävät 5·4·4·4) | 4·4·4·4·5 | ei numeroina (PASS) |

## Critical
Ei yhtään.

## Major
Ei yhtään. PR 2 (Critical/Major-korjaukset) ei siksi tule: ei korjattavaa.

## Minor (katselmoijakohtaisesti; täydet lainaukset raakaraporteissa)

### fy5-2
- visual: fig-11 `d/2`- ja `h/2`-nimiöt hyvin pieniä 390 px:llä; fig-8 "tuki" lähellä mitoitusviivaa; sim 390 px:llä "Alusta" ja "Tuki 1" -nimiö tiukasti vierekkäin; fig-4 "sarana" koskee sauvan päätä. Tehtävät: Kaava-rivien tasaus L3-ratkaisuissa 2-17, 2-19, 2-21; 2-16:n mallivastaus yksi pitkä kappale.
- pedagogy: Ydinajatus tiheä ja kaltevan tason kaatuminen ylittää hieman slotin; molempien ennusteiden oikean vaihtoehdon palaute toistaa vastauksen; koe-2:n johdanto lähes antaa vastauksen (3,5 m näytteenä ja kysymys missä N₁ = 0).
- science: ennuste-2 (`inquiry.json:382`) ei anna laudan pituutta 4,0 m, vaikka väärän vaihtoehdon palaute perustelee sillä; "Yhteinen painopiste" (`lesson.md:211`) käyttää MAFY-nimeä *massakeskipiste*, teksti *painopiste*; Siirto-tehtävän järkevyystarkistus selittää pulttivoiman (≈ 1,83 × paino) vain vipusuhteella 1,67 (laudan paino puuttuu).

### fy5-6
- visual: ensimmäinen Ydinajatus-kappale noin 140 sanaa; sim 390 px:llä "Lähtökorkeus"-valinta leikkautuu ("400 km (kuten IS"); fig-5 N-nimiö koskee nuolenkärkeä; fig-6 "komeetta"-nimiö kaukana kometasta; "6371 km" ilman tuhaterotinta. Tehtävät: L2-09 Annettu-rivin "Kohta a), esimerkki, aineisto luettu 15. marraskuuta 2026." kömpelö; kohdat a), b), c) tavallisina kappaleina (L2-07, L3-04/05); `radat`-kuvan yhtenäinen ja katkoviivainen ympyrä erottuvat huonosti 390 px:llä; L2-09:n englanninkieliset taulukkorivit ilman suomennosta.
- pedagogy: koe-1:n johdanto antaa nopeudet 7,00–8,00 km/s, joten vastaus 7,67 on rajattu; painottomuudelle ei ole koetta; Pohdintatehtävä ei testaa ydinsuhdetta $v=\sqrt{\gamma M/r}$; ISS:n säde 6790 km taulukossa ja kuvassa mutta 6791 km esimerkissä, ja 3 %:n ja 11 %:n etäisyysvaihtelu vertaa koko vaihteluväliä keskiarvoon sanomatta sitä.
- science: `lesson.md:35` "nopeampi satelliitti nousee korkeammalle ja palaa takaisin" pätee vain alle noin √2-kertaisella ympyräratanopeudella (→ "hieman suurempi"); `lesson.md:302` Kuun nopeuden 0,5 %:n ero johtuu "yksin" yhteisen massakeskipisteen ympäri kiertämisestä, vaikka radan eksentrisyys ja Auringon veto vaikuttavat (→ "pääosin").

### fy5-12 fi
- visual: sim 390 px:llä kuvateksti "poikkeama pisteessä P" tiukasti kankaan alla; `kuvio`: vain yhtenäinen viiva nimetty "solmuviiva", katkoviivat selittämättä (aria-label tai kuvateksti); hero-kuvassa gradientit ja valokuvamainen viimeistely tyylin ulkopuolella; `pulssit`-nuolten siniset ja violetit värit ovat FY4:ssä nopeus ja liikemäärä, tässä vain suunta (huomautus, ei vika). Tehtävät: `ruudukko-tehtava`-kuvan S1-nimiö koskee viivaa P:hen (L2-09, L3-06); L3-05:n ratkaisussa "< d" jää omalle riville; L2-10:n lopussa "Vastaa laatikkoon kohdan c) …"; L2-05 ja L2-07 taulukoissa desimaalipiste ("0.38"), kun teksti käyttää pilkkua (esimerkkidata).
- pedagogy: ennuste-1:n odotusteksti sanoo yhä "Teoriatiivistelmästä", vaikka vaihe on Teoria (`inquiry.json`); ennuste-1:tä ei voi tutkia simulaatiolla (vain kuva ja teksti); "Kuvion viivat" -kappale neljä ajatusta ~120 sanassa; Johtopäätös-selitystehtävän kriteeri 2 sotkuinen ("kokonainen aallonpituus lisää tuo harjan…"), kriteeri 4 tarkistaa vain sen, että luvut nimetään simulaatioarvoiksi; `matkaero`-kuvan kuvaus $\Delta s=s_1-s_2$ vs. kaavan $|s_1-s_2|$.
- science: `lesson.md:153` "Vesi on levossa" → "lähes levossa" (kuten sanasto, Pysähdy ja mieti ja Tiivistelmä); `lesson.md:244, 271` Fourier-sanamuodot ("jokainen jaksollinen signaali", "lähes kanttiaalto" kolmella termillä) väljiä; `lesson.md:233` "Jokaista lukua n vastaa yksi viiva" pätee vain kun matkaero < lähteiden väli $d$.

### fy5-12 en
- visual: `kuvio`: "nodal line" -nimiö katkoviivojen päällä, lähin tumma yhtenäinen viiva on vahvistava; "The lines of the pattern" ~150 sanaa ja käyttää n = 0 ennen kuin keskinormaali on määritelty; `matkaero` s₁/s₂-nimiöt ja simulaation nimiöt pieniä 390 px:llä; Fourier-kuvassa "signal" lähellä summakäyrän huippua. Tehtävät: tarkista 12-17-ruudukkokuva 390 px:llä; 12-18 ja 12-19 tilanne ja kysymys erikseen.
- pedagogy: sama kappale ~150 sanaa; ennuste-1:n oikea vaihtoehto pisin ja ennuste vahvistuu vain teorialla; avauskysymys "hiljaiset paikat" vastataan suoraan vain valinnaisissa kohdissa (`pohdi`, `tarkistus-3`; ehdotus: yksi lause ydinpolulle); koe-1:n johdanto antaa viisi x-arvoa; n = 0 -lause tuhoavassa tapauksessa vaikea, `kuvio` ei nimeä n:ää.
- science: johtopäätöksen mallivastaus sanoo maksimien olevan matkaeroilla 0, 2,0 ja 4,0 cm, mutta kohdassa x = 7,4 cm lukema on 3,99 cm (→ "noin 4,0 cm"); `lesson.md:113` superpositioperiaate ilman lineaarisen väliaineen ehtoa (katselmoija: sopiva yksinkertaistus).

### fy5-12 fi-easy
- visual: `kuvio`: vain yksi viiva nimetty, katkoviivat ei; `pulssit`-rivinimiöt pieniä ja vaaleita 390 px:llä; simulaation kankaan nimiöt ja kuvaajien otsikot pieniä; "Kuvion viivat" -kuvan kuvateksti pitkä pikkukuvalle. Tehtävät: pitkät tehtävätekstit (12-16, 12-15) leikkautuvat laajennuskuvakkeen alle (jaettu komponentti); ratkaisuissa L1-03, L3-01, L2-05, L3-04, L3-05 kappaleenvaihto selityksen keskellä ja seuraava kappale alkaa pronominilla ("Se saapuu…"); L2-05 "(luku Seisova aalto)" tavallisena tekstinä, muut viittaukset kursiivilla; taulukoiden 12-13 ja 12-15 kapea ensimmäinen sarake ja kolmirivinen kuvateksti; L2-10 pitkä tehtävä neljällä osalla; `ruudukko-tehtava` S2 hieman viivan vieressä.
- pedagogy: "Kuvion viivat" tiheä S2:lle; ennuste-1:llä ei koetta ("teoria ja kuva", ei "evidenssi"); energian Pysähdy-kysymyksen vastaus on juuri edellisessä lauseessa; "Kaksi aaltoa voi kulkea" → "voivat"; "kun pulssit ovat kohdanneet" epäselvä (aikana vai jälkeen).
- science: `inquiry.json:53` odotusteksti "Teoriatiivistelmä" → "Teoria"; `lesson.md:158` "lähes kanttiaalto" kolmella sinillä liioittelee (kuvan oma teksti "jo lähes kanttiaallon muotoinen" parempi).

## Havaintoja menetelmästä
- Kolme toistuvaa, objektiivisesti tarkistettavaa asiaa: (a) vanha vaiheen nimi "Teoriatiivistelmä" ennuste-1:n odotustekstissä fy5-12:ssa (fi ja fi-easy, `inquiry.json`; en lukee oikein, ei todettu muista luvuista); (b) ennuste, jota simulaatio ei voi kumota (fy5-6 painottomuus, fy5-12 pulssit) toistuu; (c) pieniä nimiöitä 390 px:llä ja nimiöiden koskettamista nuolenkärkiin useissa piirroksissa. Näistä ei ehdoteta uutta tarkistusta tässä (toistoa vain kolmessa luvussa).
- `review_packet.py … --role visual` antaa tilan `none`, kun PASS on voimassa; ensimmäisen otoksen tapaan paketit pakotettiin `full`-tilaan ohjelmallisesti ja raporttipolku vaihdettiin `audit-visual.md`:ksi. `--audit`-lippu visualille on edelleen ehdotus koordinaattorille (jaettu, ei tehty).
- Visual-katselmoijien raportit tehtäväsarjoille kirjoitettiin `exercises/review/audit-visual.md`:iin, kaappaukset ovat luvun omassa `review/shots/`-kansiossa.

## Kolme arvokkainta korjausta (kaikki Minor)
1. fy5-12 `inquiry.json`: "Teoriatiivistelmästä" → "Teoriasta" ennuste-1:n odotustekstissä (fi, fi-easy; yksi sana, objektiivinen).
2. fy5-6 `lesson.md:35`: "nopeampi satelliitti nousee korkeammalle ja palaa" → "hieman suurempi nopeus" (fysiikan tarkkuus); samalla ISS:n säde 6790/6791 km yhdenmukaiseksi.
3. fy5-12 en: johtopäätöksen mallivastaus "4,0 cm" → "noin 4,0 cm" ja `kuvio`-kuvan katkoviivojen selitys (kaikille kielille).

## Avoimet kohdat opettajalle
- Kaikki Minor-löydökset. Critical/Major-löydöksiä ei ole, joten PR 2:ta ei tehdä.
- Mahdolliset piirrokset (nimiöiden paikat: fy5-2 fig-11/fig-8/fig-4, fy5-6 fig-5/fig-6/`radat`, fy5-12 `kuvio` ja `matkaero`) odottavat opettajan hyväksyntää; ei tehty.
- Jaettu (ei tehdä tässä): pitkän tehtävätekstin leikkautuminen laajennuskuvakkeen alle (fy5-12 fi-easy), kaappauksista puuttuvat 390 px:n tehtäväkuvat.

# FY14 quality audit, toinen otos (vaihe 1, vain raportti) — 2026-12-01

`/quality-audit` ilman `--fix`-valitsinta. Vain tämä raportti ja katselmoijien raakaraportit (`2026-12-01-fy14-quality-audit-2/`) lisätään; sisältöä, `lang/`-tiedostoja, skriptejä tai pohjia ei muuteta. Opettaja: "Audit + fix all courses" (2026-11-30), "lisää työntekijöitä" ja "start new workers" (2026-12-01). Ensimmäinen otos: `2026-11-30-fy14-quality-audit.md` (fy14-fotoni, fy14-atom-models). Korjaukset ovat vaiheessa 2 (oma PR).

## Rajaus (otos)
**Kieli.** Tehtävänannossa pyydettiin suomenkielisiä yksiköitä ja yhtä myös en- ja fi-easy-versiona. FY14:llä on vain englanninkieliset yksiköt (`content/en/units/`; `content/fi` ja `content/fi-easy` sisältävät vain FY9-yksiköt), joten auditoitiin englanninkieliset yksiköt; raportit ovat suomeksi, lainaukset englanniksi. Kieliversioiden vertailua ei ollut.

Kolme yksikköä, yksi kurssin jokaisesta kolmanneksesta (luvut 1–3, 4–6, 7–10 kurssirakenteessa), ei kumpikaan aiemmista otoksista:

| kohde | kurssin osa | sisältö | hash (`units.py hash --lang en`) |
|---|---|---|---|
| `fy14-nucleus` | 1: Inside the Atom | isotoopit, ydinmerkintä, Isotope Builder | `476b716cdaff8142` |
| `fy14-iron-curtain` | 2: Cold War and the race for fusion | T-3 / Artsimovich, Thomson-sironta, lähdekritiikki | `b94f961ff347095e` |
| `fy14-inside-iter` | 3: ITER | tokamak, Q-arvo, tritium, selitin | `b9cbdd3f17e14056` |

Kaikki kolme katselmoijaa kullekin: visual & editorial ensin, sitten pedagogia ja tiede rinnakkain; kukin täytenä auditointina (nykyisiin PASS-raportteihin ei nojattu). Muutokset eivät koskeneet hasheja (kukin raportti vahvisti saman hashin alussa ja lopussa, ellei toisin mainittu).

Rajoitteet:
- Yhdelläkään kolmesta yksiköstä ei ole `sovella/tasks.json`-tiedostoa; itsenäistä moduulin lopun tehtäväsarjaa ei ollut arvioitavana. "Sovella" tarkoittaa yksikön Esimerkit-vaihetta.
- Visuaaliset katselmoijat avasivat kaikki viisi contact-arkkia ja 7–11 täysikokoista kaappausta yksikköä kohti (luettelot raakaraporteissa); loput nähtiin vain contact-arkeilla. Pedagogia ja tiede arvioivat pelkän paketin eivätkä avanneet kaappauksia.
- Tiede ei voinut varmistaa verkosta historiallisia lukuja (10 ms, "ten times better", 88 laukausta) iron-curtainissa: välityspalvelin esti Wikipedian.
- Avoimet sisältö-PR:t #963 (fotoni) ja #969 (atom-models) eivät koske näitä kolmea yksikköä.
- Raportin `reviews.py hash` ei tunne yksiköitä; hash on `units.py hash`.

## Edellytykset
- **Avoimet PR:t** (2026-12-01): ei avointa PR:ää, joka koskisi `fy14-nucleus`-, `fy14-iron-curtain`- tai `fy14-inside-iter`-tiedostoja (avoimet FY14-PR:t #963 ja #969 koskevat fotonia ja atom-modelsia).
- **`main`-CI**: kaksi viimeisintä valmista `fysiikkalabra-ci`-ajoa `mainissa` onnistui; uusin oli tarkistettaessa kesken. Ei punainen `main`.
- **Deterministiset tarkistukset**: `units.py check` ok (77 yksikköä); kaappaukset otettu (57/58/56 kuvaa).

## Tulos

| kohde | visual & editorial | pedagogia | tiede |
|---|---|---|---|
| fy14-nucleus | PASS (0 Major) | 1 Major | PASS (0 Major) |
| fy14-iron-curtain | **FAIL** (1 Major) | 2 Major | PASS (0 Major) |
| fy14-inside-iter | **FAIL** (1 Major) | 4 Major | PASS (0 Major) |

Löydökset: **Critical 0 · Major 9 · Minor noin 48** (reviewerien omat laskut; Minor-määrä on likimääräinen, koska osa löydöksistä on koottu yhteen). Audit-FAIL ei poista sisältöä julkaisusta eikä ole portin raportti.

### Pisteet (1–5, vain annetut)
| kohde | katselmoija | pisteet |
|---|---|---|
| nucleus | visual | kuvat 4, typografia 4, saavutettavuus 4 (suomen pistettä ei anneta, yksikkö on englanninkielinen) |
| nucleus | pedagogia | dim 2 = 4, dim 3 = 3, dim 4 = 3, dim 5 = 3, dim 6 = 3 |
| nucleus | tiede | dim 1 = 4, dim 6 = 5 |
| iron-curtain | visual | kuvat 4, typografia 3, englanti 4, saavutettavuus 4 |
| iron-curtain | pedagogia | dim 2 = 4, dim 3 = 4, dim 4 = 3, dim 5 = 3, dim 6 = 3 |
| iron-curtain | tiede | dim 1 = 4, dim 4 = 4, dim 6 = 4 |
| inside-iter | visual | kuvat 4, typografia 3, englanti 5, saavutettavuus 4 |
| inside-iter | pedagogia | dim 2 = 4, dim 3 = 3, dim 4 = 3, dim 5 = 3, dim 6 = 3 |
| inside-iter | tiede | dim 1 = 4, dim 6 = 4 |

## Critical
Ei löytynyt.

## Major

Jokaisella: kohde · todiste · ehdotettu korjaus. Ei oletettuja virheitä; todisteet ovat raakaraporteissa.

### fy14-nucleus
1. **Pedagogia: teoria paljastaa `coulomb`-tehtävän vastauksen** (`unit.md`, "The force that holds the nucleus"; `inquiry.json` `coulomb`). Teoria sanoo "about 58 N at 2 fm"; tehtävän vastaus on 57,7 N (tiede laski saman). Korjaus: poista tarkka arvo teoriasta tai vaihda tehtävän etäisyys.

### fy14-iron-curtain
2. **Visual: yksiköt tavallisena tekstinä LaTeXin sijaan** (`inquiry.json`: "1 keV" riveillä 189, 223, 309, 312, 415; "10 milliseconds" rivillä 189; "694 nm" `source_note`-kentässä, rivi 216; kaappaukset näyttävät ne sans-kirjasimella KaTeX-arvojen vieressä). Talon sääntö (2026-11-01): Major uudessa tekstissä. Korjaus: `$1\,\text{keV}$`, `$10\,\text{ms}$`, `$694\,\text{nm}$`.
3. **Pedagogia: `why-invite` ei ole ratkaistavissa lähteistä** (`inquiry.json`). Tehtävä käskee käyttämään lähteitä C ja D, mutta Artsimovichin motiivi on Source B:ssä; Source C ei kerro sitä, Source D ei kummankaan osapuolen motiivia; malli sanoo "little to lose", joka ei ole missään lähteessä. Korjaus: vaihda lähteiksi B ja C tai lisää motiivi Source C:hen.
4. **Pedagogia: päättövaiheen työmäärä** (`teacher.md` 65–75 min: kolme valintatehtävää, kirjoitustehtävä, tiivistelmä, French corner; yhteensä kuusi kirjoitettua vastausta). "Independent verification matters" toistuu report-, find-error-, check-1-, check-write- ja reflect-tehtävissä. Korjaus: yhdistä report ja check-write, merkitse French corner valinnaiseksi, korvaa find-error.

### fy14-inside-iter
5. **Visual: reaktioyhtälö leikkautuu 390 px:llä** (Think about it -vaiheen tarkistus "Review: the D–T neutron"). Yhtälö on yhtenä rivinä ja katkeaa kortin reunaan kohdassa "+ n (14.1", joten neutronin energia ja yksikkö eivät näy. Korjaus: jaa yhtälö kahdelle riville tai kirjoita energiat proosaan; tarkista myös 360 px.
6. **Pedagogia: lopun työmäärä** (`teacher.md`: viimeiset 10 min, kolme tarkistusta, 4–5 lauseen selitys, tiivistelmä, French corner). Korjaus: poista tai lyhennä yksi kirjoitettu tehtävä, French corner valinnaiseksi.
7. **Pedagogia: tavoite "calculate Q and the helium power" ei harjoitu.** Esimerkin Q-lasku toistaa Key idean luvut; yksikään tehtävä ei harjoita heliumin tehoa; ainoa laskutehtävä (`tritium`) on oletuksena kotitehtävä ja laskee tritiumia. Korjaus: lyhyt laskutehtävä uusilla luvuilla tai jätä esimerkin Q-vaihe oppilaalle.
8. **Pedagogia: toisteisuus.** "Q ei ole sähköä" toistuu kuudessa kohdassa; `pair-gain`- ja `check-explain`-mallivastaukset ovat lähes samat. Korjaus: tee `check-explain` uusi siirtotehtävä tai jätä `pair-gain` suulliseksi.
9. **Pedagogia: avauskysymykseen ei vastata mekanismilla.** "Why is it so hard to get more energy out" saa yhden virkkeen (plasma menettää energiaa); mekanismia ei tutkita. Korjaus: kappale ja kuva häviöistä ja alfa-lämmityksestä Key ideaan tai kysymyksen uudelleenmuotoilu.

## Minor (tiivistettynä; täydet luettelot raakaraporteissa)

**fy14-nucleus** — Visual: `ranges`-kuvan "repels"-nimike irti viivoitetusta osasta ja sähkövoiman nuoli haalistuu (tiede: ei virhe, mutta voi näyttää voiman heikkenemisenä); `hydrogen`- ja `notation`-kuvien teksti 10–11 px 390 px:llä; "Example 1" ilman nimeä; suorat lainausmerkit; "Mass (u)" -otsikon yksikkö tekstinä. Pedagogia: `pred-glue` ilman evidenssiä Tutki-vaiheessa; builder-tehtävä 1 nimeää deuteriumin (`pred-neutron` ei testaa); Z, N ja "isotope" ennusteissa ennen teoriaa; $R = r_0 A^{1/3}$ perustelematta; Sovella-vaiheessa ei itsenäistä siirtoa; "heaviest stable nucleus"/"above lead" vs. seitsemän ytimen taulukko; kielikriteeri fysiikkakriteerien listassa. Tiede: "Neutrons add attraction … N ≈ Z" ei selitä kevyiden ytimien N ≈ Z -suhdetta; Isotope Builderin data (`assets/units/fy14/data/nuclides.json`) ei sisällä avainta `2-0` (kahden protonin ydin), joten builder sanoo "nobody has made it yet", vaikka tehtävän palaute oikein sanoo, ettei se ole sidottu (jaettu tiedosto; ks. Opettajalle).

**fy14-iron-curtain** — Visual: yksiköt `\ `-välillä eikä `\,`; Thomson-kuva 600×720 (ohje 300–380), ei merkintää, että spektrit ovat kaavamaisia, "plasma"-nimike ellipsin reunassa, oranssin "hotter"-nimiön kontrasti noin 3,6:1; `kev-kelvin`-ratkaisun "T-/3's", "273-/degree" katkeavat; "…" yksin rivillä. Pedagogia: `thomson-data` esittää mallista lasketun "100 nm in 1969" historiallisena tosiasiana (`source_note`: arvo valittu täsmäämään raportoituun lämpötilaan), johtopäätös "about 1 keV" kehäpäätelmä; `kev-kelvin` suora sijoitus ja `find-error` toistaa virhekäsitysosion; `sort`-tehtävän avainsanat; lähdekritiikki vain maininta; roolipelillä ei kriteerejä; ennuste 1 arvattavissa. Tiede: sama `thomson-data`-lause; "the magnetic method measures the *total* energy of the electrons" epätarkka (plasman hiukkasten); `kev-kelvin`-ratkaisun "or about 12 million" hylättäisiin, jos toleranssi on 0,02 suhteellinen.

**fy14-inside-iter** — Visual: `\ `-välit; `power`-kaaviosta puuttuu akselinuoli ja väriseloste, punainen/sininen ovat FY4:n voima/nopeus-värit, vaihteluvälipylväs ei sano olevansa vaihteluväli; `°C` yksin rivillä ("150 million °C"); tritiumratkaisun "Unit conversions" -lohko kapeampi; estetyn "Show the model answer and assessment" -napin matala kontrasti (jaettu komponentti); `teacher.md`:ssä tavallisia lukuja yksiköineen ja tekninen polku. Pedagogia: ennusteiden termit tuntemattomia (`pred-gain` riippuu annetusta 110–620 MW:sta, jota ei ole annettu ennen sitoutumista); kaksi `pysahdy`-laatikkoa kysyy sitä, mikä on samassa kappaleessa; heikot distraktorit; `explorer`- ja `pair-gain`-kriteerit 3–4; `prior` ei mainitse induktiota; "Gain is not electricity" noin 125 sanaa. Tiede: "(up to 11.8 T)" on kelan huippukenttä, plasmassa noin 5,3 T → "at the coils"; `tritium`-ratkaisun Given 5.00·10⁸ W vs. perustelu kahdesta merkitsevästä numerosta; worked examplen "Reasonableness" -lause "ITER is so much larger" ilman mekanismia; `pred-gain`-palaute: "averaged over a day" vain väärän vaihtoehdon palautteessa; `figures.py`-docstring "more than 300 MW" vs. 110/620 MW (ei opiskelijalle näkyvä).

## Mikä piti
Tiede laski kaikki luvut uudelleen omilla skripteillään: nucleus (massasuhteet 1836 ja 7300, Coulombin voima 57,7 N, F_C/F_G ≈ 10³⁶, ⁵⁶Fe: R = 4,59 fm, ρ = 2,29·10¹⁷ kg/m³, N/Z-taulukko, `ranges`-kuvan mittakaava), iron-curtain (Thomson-leveydet 32,3/64,7/129,4 nm, 11,6 milj. K, nopeus 1,88·10⁷ m/s) ja inside-iter (D–T 17,59 MeV, 3,54/14,05 MeV, ⁶Li+n 4,78 MeV, Q = 10, P_α = 99,4 MW, JET 0,667, tritium N = 7,093·10²² ja m = 0,355 g, tehopylväskuva mittakaavassa). Kaikki valintatehtävät: täsmälleen yksi oikea vaihtoehto. Skriptit eivät ole mukana repossa. Visuaalisesti kuvat, hero ja ratkaisujen asettelu eivät leikkautuneet (poikkeus: Major 5).

## Kolme arvokkainta korjausta
1. `fy14-inside-iter`: leikkautuva D–T-yhtälö (Major 5) sekä laskutehtävä ja päättövaiheen kevennys (Major 6–7).
2. `fy14-iron-curtain`: `why-invite`-tehtävän lähteet (Major 3) ja yksiköt LaTeXiksi (Major 2).
3. `fy14-nucleus`: `coulomb`-vastauksen paljastus teoriassa (Major 1).

## Menetelmä (koordinaattorille)
Visuaaliset paketit: `review_packet.item_packet(units/<id>-sovella, "en")` pakottaen visuaalinen tila ei-PASSiksi (scratch-skripti, ei lisätty); tiede ja pedagogia: `practice.py packet units/<id> --role <r> --lang en`. Paketit ja kaappaukset ovat git-ignoroituja. Kaappaukset: `screenshot.py <id> --if-stale` (`PW_CHROMIUM` esiasennettu Chromium; `pip install -r requirements-ci.txt` tarvittiin, koska `playwright`-moduuli puuttui). Katselmoijat kirjoittivat raakaraportit suoraan kansioon `2026-12-01-fy14-quality-audit-2/`, eivät portin `review/*.md`-tiedostoihin. Kulutus (subagentit, yksikköä kohti: visual / pedagogia / tiede): nucleus 71 k / 66 k / ei kirjattu; iron-curtain 98 k / 66 k / 77 k; inside-iter 94 k / 66 k / 81 k.

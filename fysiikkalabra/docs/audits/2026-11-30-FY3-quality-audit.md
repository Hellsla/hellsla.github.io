# FY3 quality audit (vaihe 1, vain raportti) — 2026-11-30

`/quality-audit FY3` ilman `--fix`-valintaa. Työjono 43, opettajan valinta 2026-11-30 koordinaattorin chatissa ("Audit + fix all courses"). Tähän PR:ään tulevat vain tämä raportti, katselmoijien raakaraportit (`2026-11-30-FY3-quality-audit/`) ja `round.py`:n kirjoittamat `review/checks.txt`-tiedostot; sisältö-, `lang/`-, skripti- tai mallipohjatiedostoja ei muuteta. Korjaukset (Critical ja Major) tehdään vaiheessa 2 omassa PR:ssään; Minor-löydökset ja uudet tai muutetut piirrokset odottavat opettajaa (2.12.).

## Otos
`/quality-audit` ei tunne reittiä koko kurssille eikä Esimerkkikokeelle, joten otos on kolme lukua (yksi kurssin kolmanneksesta), yksi luku vielä kahdella kielellä, Sovella itsenäisesti ja Esimerkkikoe. Kaikki kolme katselmoijaa ajettiin täytenä auditina (visual & editorial, pedagogy, science); voimassa olevia PASS-raportteja ei käytetty.

| kohde | mitä | hash |
|---|---|---|
| `fy3-4` | Paine ja hydrostaattinen paine (kolmannes 1) | `4957ba77ce7242ed` |
| `fy3-9` | Kaasujen tilanmuutokset ja Boylen laki (kolmannes 2) | `b30d96418838c078` |
| `fy3-14` | Lämpötasapaino olomuodon muuttuessa (kolmannes 3) | `1c5432d0afe46711` |
| `fy3-9` en | sama luku englanniksi | `fa6b1da7736915ff` |
| `fy3-9` fi-easy | sama luku selkosuomeksi (myös NOTES.md §12) | `a9b2752b24995173` |
| `FY3-sovella` | Sovella itsenäisesti, 3 tehtävää | `2bcc336fe1b09523` |
| `FY3/koe` | Esimerkkikoe | `09aa7395019efc50` |

Ei otoksessa: muut 13 lukua, fy3-4:n ja fy3-14:n en- ja fi-easy-versiot, tehtäväsarjat (`exercises/`) lukuun ottamatta niitä, jotka kuuluvat lukupaketteihin.
Rajaukset (katselmoijien ilmoittamat): visual-katselmoijat avasivat vain osan kaappauksista (esimerkki-, tarkista- ja avatut tehtävä-kaappaukset osin vain kontaktiarkeista ja deterministisistä asettelutarkistuksista); koen 61 sivunosaa arvioitiin pääosin kontaktiarkeista; fi-easy-pedagogy ei avannut kaappauksia; kuvia ei arvioitu science- ja pedagogy-paketeissa, vain visual-katselmoija näki ne.

## Edellytykset
- **Avoimet PR:t** (2026-11-30): #951, #950 (FY9), #949, #948, #947, #941, #940 (FY5), #938 (FY8), #937, #936 (FY6), #935, #933. Yksikään ei ole FY3:n sisältö-PR; #933 (tähderivit FY2–FY7) koskee FY3:a vain, jos se on jo `main`issa — se tarkistetaan vaiheen 2 alussa.
- **`main` CI**: viimeisin `fysiikkalabra-ci`-ajo `main`illa (12.58 UTC) ei ollut vielä päättynyt tarkistushetkellä; ei punainen `main`.
- **Deterministiset tarkistukset** (`round.py fy3-4|fy3-9|fy3-14`): lint, kaavat, kuvaluettelo ja generoidut tiedostot ok; `check_layout.py` ok 360, 390, 768 ja 1280 px. Ainoa FAIL on `answer positions` (`check_choices.py`), ja se on mittaustekninen artefakti, ei sisältölöydös: tarkistus lukee vain `preview/`-sivut, joihin oli rakennettu vain kolme FY3-lukua (22–31 valintatehtävää, "3 lesson(s)"), ja 10/22 = 45,5 % ylittää 45 %:n rajan kapeasti. Koko kurssin esikatselulla (`build.py --all`) tai `--site`-tilassa luvut ovat toiset. Vaiheessa 2 `round.py` ajetaan koko kurssin esikatselulla, jotta tarkistus ei estä pakettien tekoa. Koska `round.py` pysähtyi tähän, paketit tehtiin `review_packet.py`:llä erikseen (kuvaus alla).

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy3-4 | PASS | PASS | PASS |
| fy3-9 | PASS | PASS | PASS |
| fy3-14 | PASS | PASS | **FAIL** (1 Major) |
| fy3-9 en | PASS | PASS (1 Major) | PASS |
| fy3-9 fi-easy | PASS | PASS (1 Major) | PASS |
| FY3-sovella | PASS | PASS (3 Major) | **FAIL** (1 Major) |
| FY3/koe | PASS | PASS | PASS |

Auditin FAIL ei poista sisältöä sivustolta eikä ole portin raportti. Katselmoijien omat PASS-merkinnät sisältävät joitain Major-löydöksiä (pedagogy): vakavuusluokitus ei ole kaikilta osin sama katselmoijien välillä (fy3-9:n sama koe-1-löydös on suomenkielisessä versiossa Minor, en- ja fi-easy-versioissa Major).

**Löydökset: Critical 0 · Major 7 (kuusi eri löydöstä; yksi esiintyy kahdessa kielessä) · Minor 95** (osa Minor-löydöksistä on kahden katselmoijan tai kahden kielen yhteisiä; laskettu per raportti, ei yhdistetty).

### Pisteet (1–5, vain missä katselmoija antoi; tyhjä = ei pisteytetty)
| kohde | katselmoija | pisteet |
|---|---|---|
| fy3-4, fy3-9, fy3-14, koe | pedagogy | dim 2–6: ks. raakaraportit (`audit-pedagogy-*.md`, "## Scores") |
| fy3-9 en | pedagogy | dim 2 = 5, 3 = 4, 4 = 4, 5 = 4, 6 = 4 |
| fy3-9 fi-easy | pedagogy | dim 2 = 4, 3 = 4, 4 = 4, 5 = 4, 6 = 4 |
| FY3-sovella | pedagogy | dim 2 = 5, 3 = 4, 4 = 4, 5 = 4, 6 = 3 |
| fy3-14 | science | dim 1 = 3, dim 6 = 4 |
| FY3-sovella | science | dim 1 = 3, dim 6 = 4 |
| muut | science, visual | ks. raakaraportit |

(Dimensioita 7–10 ei pisteyttänyt kukaan.)

## Critical
Ei löydöksiä.

## Major
Jokaisella: kohde, todiste, ehdotettu korjaus, katselmoija. "Vaihe 2" = korjataan seuraavassa PR:ssä; "Opettajalle" = ei korjata ilman opettajan päätöstä.

1. **fy3-14, esimerkin Järkevyys-tarkistus ristiriidassa itsensä kanssa** (science, kaikki kielet). `lesson.md` rivi 211: "sulaminen vie kaksi kolmasosaa veden luovuttamasta lämmöstä ($16{,}7\,\text{kJ}$ lämmöstä $25{,}1\,\text{kJ}$)". 25,1 kJ on $Q_\text{v}$, lämpö, jonka vesi luovuttaisi jäähtyessään 0 °C:seen; esimerkissä vesi pysähtyy 6,05 °C:seen ja luovuttaa yhteensä ≈ 18,8 kJ, samassa kappaleessa. Sulaminen vie 16,7/18,8 ≈ 89 % todella luovutetusta lämmöstä, ei kahta kolmasosaa. Korjaus: "sulaminen vie kaksi kolmasosaa lämmöstä $Q_\text{v}$, jonka vesi luovuttaisi jäähtyessään $0\,{}^\circ\text{C}$:seen" tai "16,7 kJ 18,8 kJ:stä (noin 90 %)". **Vaihe 2** (fi, en, fi-easy).
2. **FY3-sovella, fy3-s3 d, mallivastauksen suunta väärä** (science). `solutions.md` rivi 209: "Koko aika vietetään 15,0 m:n syvyydessä. Laskeutumisen ja nousun aikana … ilmaa kuluu vähemmän, joten tältä osin aika on pidempi". Osa c kysyy aikaa 15,0 m:n syvyydessä; nousu alkaa 50 barista (varaus), joten laskeutumisen aikana kulutettu ilma tulee 200→50 bar -varastosta ja syvyydessä vietetty aika on *lyhyempi* kuin 36 min; vain koko sukelluksen kesto on pidempi. Mallivastaus ja sen mukaan pisteytetty rubriikki antavat väärän suunnan. Korjaus: "Laskeutumisen aikana kuluu jo osa ilmasta, joten 15 m:n syvyydessä vietettävä aika on hieman laskettua lyhyempi (koko sukelluksen kesto voi olla pidempi)." **Vaihe 2** (fi, en, fi-easy).
3. **FY3-sovella, fy3-s3 a, vastaustoleranssi liian väljä** (pedagogy). `tasks.json` fy3-s3 a: `answer` 10,3, toleranssi 0,06. Opiskelija, joka jättää lämpötilakorjauksen pois (mallivastauksen oma luettelema virhe), saa $4{,}0 \cdot 248/101 = 9{,}8\,\text{cm}^3$ eli 4,7 % alle ja hyväksytään; kriteeri "kumpaakaan ei voi jättää pois" ei ole testattavissa. Korjaus: toleranssi 0,03 (pitää 10,0 ja 10,6, hylkää 9,8). Tekninen, ei muuta tekstiä. **Vaihe 2** (kaikki kielet).
4. **FY3-sovella, kokeellinen päättely ohut** (pedagogy). `docs/coverage/FY3.md` "Aukot": kokeellinen päättely 2 p ja kuvaajan laatiminen 2 p; kokeellinen päättely on vain fy3-s1 e) (2 p), yhteiset kriteerit `uncertainty` ja `error_sources` jäävät käyttämättä. Korjaus: fy3-s1 e):lle 3–4 p ja tangentin kulmakertoimen epävarmuus (lukema 0,8–0,9 K/min antaa noin ±5 % tehossa), tai datan laatua koskeva osa fy3-s2:een. Muuttaa pisteitä ja tehtäväosia. **Opettajalle palattuaan** (sisällön ja pisteytyksen muutos; ei tehdä ilman opettajaa).
5. **FY3-sovella, LOPS-tavoitteet 3 ja 4 saavat vähän vaativuutta** (pedagogy). fy3-s1 koskettaa aurinkoenergiaa vain kalorimetrian kautta. Korjaus: fy3-s1 d) tai e) kysyy johtopäätöstä keräimen suunnittelusta (eristys, selektiivinen pinta) tai 2 p:n hyötysuhdeosa c) korvataan päätöksellä. Sama päätös kuin kohdassa 4. **Opettajalle palattuaan.**
6. **fy3-9, "koe" 1 (isoterminen koe) on kehäpäätelmä** (pedagogy, en ja fi-easy Major; fi Minor, sama sisältö). `inquiry.json` exp-1 / `sim-spec.md`: simulaatio laskee paineen kaavasta $pV/T$ = vakio, joten tulos ei voi kumota ennustetta 1 tai 3; teksti kertoo tämän avoimesti (`calc`, pred-3-palaute), ja ruiskudata (`ruisku`) kantaa todellisen mittauksen päättelyn. Korjaus: osumalaskuri simulaation lukemaan (sim.js-muutos, kuva ja uusi teksti) tai ennustetun ja havaitun $pV$:n vertailu ruiskutaulukossa ennen exp-1:tä (uusi tehtävä). Molemmat vaativat joko simulaatiomuutoksen tai uuden käyttöliittymä- tai tehtäväkohdan. **Opettajalle palattuaan** (ei tehdä ilman opettajan sanaa; vaihtoehtona opettaja voi hyväksyä nykyisen, tekstissä avoimesti sanotun ratkaisun).

(Kohdat 2 ja 3 koskevat vain Sovellaa; kohta 1 vain fy3-14:ää; löydöstä 6 ei korjata vaiheessa 2.)

## Minor
Täydet lainaukset ja kaappausviitteet ovat raakaraporteissa (`2026-11-30-FY3-quality-audit/audit-<rooli>-<kohde>.md`). Yhteenveto kohteittain:

### fy3-4
- Visual: lukumäärät ja yksiköt tekstinä (30 metrin syvyydessä, "(Pa)", "(m²)", "(kg/m³)", "$g$ = $9{,}81…$" yhtäsuuruus kaavan ulkopuolella); loppupiste yksin rivillä kaavan jälkeen (`pr-paino`, `virhe`); exp-2:n tiheydet ilman yksikköä; "Teoriatiivistelmä" vaikka vaihe on Teoria; avatun palautteen jättämä tyhjä solu (jaettu komponentti); tehtävän 5-19 yhtäsuuruusmerkit eivät kohdistu ja sijoituksessa ylimääräisiä numeroita.
- Pedagogy: pred-3:n astian muoto -väärinkäsitystä ei testata havainnolla (sim ei sisällä astian muotoa); check-c2 toistaa pred-3:n; hook paljastaa mekanismin ennen sitoutumista; sim-johdon rivi paljastaa kulmakertoimen; kaksi yli 120 sanan kappaletta; "Teoriatiivistelmä".
- Science: pred-1:n palaute sanoo "Mittauksesi" mallin arvoista; exp-1:n Vastaus-rivin merkitsevien numeroiden perustelu; "Nesteen paine syntyy nesteen omasta painosta" jättää $p_0$:n pois (täsmennetään kahta kappaletta myöhemmin); `lesson-answers.py` ei laske kaikkia lukuja.

### fy3-9
- Visual: fig-2:n "osuma"-sana ei osoita mihinkään; fig-4:n paneelien väli ja käyrä piirretty mittausalueen ulkopuolelle; yksiköt tekstinä; ~150 sanan kappale; sim-painikkeet kiinni kankaassa ja suorat lainausmerkit; fig-3:n $Q$ koskettaa seinää.
- Pedagogy: sim piirtää teoriakäyrän valmiiksi (vahvistaa ohjelmaa); 1/V-sarake jää tuottamatta; exp-2:n kysymys niputtaa kaksi laskua; poistumislippu vain yksi lasku; työmäärä yli tunnin; absoluuttisen nollapisteen kuvan V litroina vs. 50 ml.
- Science: "osuvat seinämiin kaksi kertaa niin usein" (vain pinta-alaa kohti; `lesson.md` 12, `inquiry.json` 59, 72); `lesson-answers.py` kattaa vain osan; siirto-ratkaisussa 1,4 pyöristettynä.

### fy3-14
- Visual: esimerkin vaiheet 4 ja 6 hajoavat lausefragmenteiksi puhelimella; virhekäsitysten kappale ~190 sanaa; "luovuttama lämpömäärä" -muoto kieliopillisesti vajaa ja yksiköt tekstinä; fig-3:n aria-label desimaalipisteillä ja −10 °C ≠ muut kuvat; sim: Sekoita-painikkeen rivi ja "26,6 °C" kosketus (jaettu).
- Pedagogy: sim näyttää lopputilan ennen Sekoita-painallusta; tapaus 3 (osa vedestä jäätyy) opetetaan yhdellä lauseella ilman aktiviteettia; esimerkin vaihe 3 ei johda tasapainoyhtälöä symbolisesti; poistumislipun kysymys 1 on kertausta; kaksi yli 120 sanan kappaletta; tarkistus-2:n ja siirron ratkaisun epäselvä sanamuoto.
- Science: Miksi-kysymyksen "jää on vain nollan asteen lämpöistä" (jää on usein −18 °C); tapaus 3 "voi jäätyä" → "jäätyy"; koe-1/koe-2:n vastauskenttien ja ratkaisujen tarkkuus eri (26,6 vs 27 °C, 12,6 vs 13 g); `lesson-answers.py` puuttuu.

### fy3-9 en
- Visual: kuvan "hit"-sana; boyle-graphs-paneelien väli; yksiköt tekstinä; jakomerkki `/` ketjuissa; pienet yksikkömurtoluvut ratkaisuissa. Pedagogy: ~170 sanan kappale (rivi 123); $pV$ kolmessa yksikössä (J, kPa·ml, kPa·l); check-2:n kuvaaja vain sanoin; "FY1" kurssikoodina tekstissä; työmäärä. Science: sama "kaksi kertaa niin usein" kuin fi; kuvateksti "Helium fills only the top of the balloon…" väärinluettavissa; ruiskutaulukon `source: "simulated"` keksitylle datalle; sim-lukema desimaalipilkulla englanniksi (jaettu `tx()`).

### fy3-9 fi-easy
- Visual: selittämättömät sanat (mikromalli, todentaa, mittausepävarmuuden rajoissa, absoluuttinen nollapiste, kelvinlämpötila); "koska"-yhteys puuttuu pysähdy-kohdista; sim-valintaruudun teksti; yksiköt tekstinä; rivinvaihto "(V, p)" ja "-koordinaatistoon". Pedagogy: mittausepävarmuus/epätarkkuus kahtena termeinä; "hyperbeli" selittämättä; `prior` 3 lauseenpätkä; 170 sanan kappale; isoterminen/isobaarinen/isokoorinen ilman etuliiteselitystä. Science: "kaksi kertaa niin usein" (pinta-ala); ruiskutaulukon `source`.

### FY3-sovella
- Visual: fy3-s1:n kuvan toisen viivan nimiön väri ≠ viivan väri ja y-akselin katko; fy3-s2 c "20 minuutissa" ilman yksikköä LaTeXissa ja `l/min` luettavuus; kriteerin $c m \Delta T$ välistys; fy3-s3 c:n Lisähuomio yhtenä lohkona; 13 rivin taulukko kapea.
- Pedagogy: fy3-s1 b:n tangentin piste (10 min; 28,5 °C) vs. taulukon 28,0; fy3-s1 e ja fy3-s3 d molemmat "nimeä kaksi oletusta"; fy3-s2:n `source_note` "taulukkokirjoista"; fy3-s3 c antaa oletuksen valmiina.
- Science: fy3-s3 a ei kerro kuplan alkulämpötilaa (rubriikki olettaa veden lämpöiseksi; 37 °C antaisi 9,3 cm³); fy3-s2 c:n merkitsevien numeroiden perustelu ("ajassa 20 min" on tehtävän asettama, tarkka).

### FY3/koe
- Visual: kaikki datalinjat oransseja (voimagraafi, lämpötilat; jaettu kuva-apuri); "$115$-asteista vettä", "$9000$ euroa" (luku mat. ja yksikkö sanana); johdannon 60 sanan lause suurella tekstillä; `\tfrac`-yksiköt pieniä puhelimella; "Mallivastaus"-otsikko kahdesti (jaettu).
- Pedagogy: isoterminen muutos / Boylen laki puuttuu kokeesta kokonaan; Osa 2:n valinnalla (k3+k5) ei kuvaajaa eikä epävarmuutta; k2:n epävarmuutta ei käytetä; k4 d:n pisteytys; k5 d:n paine virtauksessa epäselvä; k7 e:n väite sähköntuotannosta ilman lähdettä.
- Science: k5 c:n merkitsevien numeroiden perustelu; k6 e:n ehdotus pätee vain lämpenemisvaiheeseen; k7 a "lähes yhtä paljon" (40 vs 56 W/K).

## Mikä piti (ei löydöstä)
Science-katselmoijat laskivat kaikki numerot, vastaukset, virheiden arvot ja rubriikkisummat riippumattomilla skripteillä (eivät sitoutettu): fy3-4, fy3-9, fy3-14 (kaikki luvut ja neljän tapauksen ratkaisija vastaavat), Sovellan 3×15 p ja arvot (237 W, 0,59, 118 W; 117 °C, 0,127 kg; 248 kPa, 10,3 cm³, 14,7 l, 725 l, 36 min) sekä kokeen 20 + 60 + 40 p ja kaikki vastaukset täsmäävät. Kaikissa valintatehtävissä on täsmälleen yksi oikea vaihtoehto. Turvallisuusmuotoilut (sukellus, painekattila) vastaavat ohjeita. Kaikki kolme visual-katselmoijaa antoi PASS-merkinnän kaikille kohteille.

## Kolme arvokkainta korjausta
1. fy3-14:n Järkevyys-tarkistus (Major 1): väite "kaksi kolmasosaa" on luvulla "25,1 kJ" väärin, ja virhe on kaikissa kielissä.
2. Sovellan fy3-s3 d:n mallivastauksen suunta (Major 2) ja a-osan toleranssi (Major 3).
3. Opettajalle: Sovellan kokeellisen päättelyn ja LOPS 3–4 -tavoitteiden ohuus (Major 4–5) sekä fy3-9:n exp-1:n kehäpäätelmä (Major 6).

## Menetelmäsanat koordinaattorille
- `round.py` pysähtyi `answer positions` -FAILiin (ks. yllä), joten paketit tehtiin käsin: science ja pedagogy `review_packet.py <id> --role <r> --audit [--lang]`, visual `visual_packet`/`item_packet` täydeksi pakotettuina (scratch-skripti, ei sitoutettu; sama menetelmä kuin FY9-auditissa), Sovella ja koe `practice.py packet FY3[/koe] --role science|pedagogy` ja `review_packet.py FY3-sovella|FY3-koe --role visual`. Koe ei ole `/quality-audit`-reitissä; se auditoitiin Sovellan tavoin.
- Katselmoijille annettiin ohjeeksi kirjoittaa raportit `docs/audits/2026-11-30-FY3-quality-audit/`-kansioon, ei `review/<rooli>.md`:hen (portin raportit eivät muutu).
- `review_packet.py`:n visual-reitille ei ole `--audit`-lippua: täysi visual-paketti vaatii nyt tilan pakottamisen. Ehdotus (jaettu tiedosto, ei tehty): lisää `--audit` myös visual-reitille.
- Kulutus: kuusi katselmoija-ajoa, aliagenttien tokenit visual 115 k + 144 k, pedagogy 160 k + 181 k, science 190 k + 240 k, yhteensä noin 1,03 M (ei jaettu kohteittain).

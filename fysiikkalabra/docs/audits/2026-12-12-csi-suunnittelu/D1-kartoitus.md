# D1: Ruukkilabran nykytila CSI-opintojakson suunnittelua varten (kartoitus)

2026-12-12. Vain luku -kartoitus; mitään repon tiedostoa ei muutettu. Lähde: `main` 157cd367 (`/home/user/hellsla.github.io`),
avoimet PR:t `gh api` 2026-12-12 (#1338–#1345 ym.). Luetut dokumentit: `CLAUDE.md` (juuri ja `fysiikkalabra/`), `docs/ROADMAP.md`,
`docs/QUALITY.md`, `docs/PORTAL_ARCHITECTURE.md`, `jaksot/README.md`, `local-courses.json`, `docs/decisions/oppituntisivun-osat.md`,
TSC-kehityslogi, `docs/FY10_PLAN.md`, `docs/tyojono.md`, suunnitelmat 52 / 58 sekä PR:ien #1338 (Ahjo 79) ja #1341 (vienti 80)
ANALYYSI/SUUNNITELMA-tiedostot. Selaimessa ei ajettu mitään; kaikki on lähdekoodista ja dokumenteista.
Hyödynnettävyys: **valmis** (käy sellaisenaan) · **mukautettava** (pohja on, tarvitsee muutoksen) · **puuttuu**.
Repossa ei esiinny "CSI", "forensic" tai "rikostekn" missään; CSI on siis täysin uusi aihe, jolle ei ole pohjatyötä.
Polut ovat suhteessa `fysiikkalabra/`-kansioon, ellei toisin mainita.

## 1. Kurssit ja rakenne

### 1.1 Kansalliset moduulit (`curriculum.json`, `scripts/courses.py`)
Lähde kaikelle on `curriculum.json` (FY1–FY8; ei FY9/FY10). FY1 ja FY2: 8 lukua, FY3–FY8: 16 (`planned_lessons`). Luku =
`content/<kieli>/<kurssi>/<id>/` (`meta.json`, `lesson.md`, `inquiry.json`, `exit-ticket.json`, `exercises/`, `review/`),
kielineutraali koodi `lessons/<kurssi>/<id>/`. Kaikilla luvuilla kolmen katselmoinnin portti (`scripts/reviews.py`).

| Kurssi | Luvut, joihin CSI voisi kytkeytyä (otsikot `meta.json`:sta) | Arvio |
|---|---|---|
| FY1 | fy1-3 Mittaaminen ja mittauksen luotettavuus; fy1-4 Graafinen esitys ja suoran sovittaminen; fy1-5 Tasainen liike; fy1-6 Putoamiskiihtyvyys; fy1-7 Tiheys (ei simulaatiota); fy1-8 Oma kokeellinen tutkimus | valmis (pohjatiedot, `prepare`) |
| FY3 | fy3-5 Sisäenergia ja lämpömäärä; fy3-6 Aineen lämpeneminen ja jäähtyminen; fy3-7 Olomuodon muutokset; fy3-12 Lämmön siirtyminen (ei simulaatiota); fy3-13 absoluuttisen nollapisteen määritys (sovitus, ei sim) | valmis (jäähtyminen) |
| FY4 | fy4-1/2 liike; fy4-6 kitka ja kalteva taso; fy4-9 liikemäärä ja impulssi; fy4-10 törmäykset; fy4-11 Liikenneturvallisuus: jarrutus; fy4-12 kahden kappaleen liike; fy4-14 ilmanvastus | valmis (törmäys, jarrutus) |
| FY5 | fy5-10…12 aallot; fy5-13 seisova aalto; fy5-14 Ääni aaltona (Doppler); fy5-15 intensiteetti ja desibeli | mukautettava (ääni) |
| FY6 | fy6-3 Ohmin laki; fy6-10…13 sähkökenttä ja varaus; fy6-14 puolijohteet, LED | mukautettava (sähköfoorin analogia ei vahvistettu) |
| FY7 | fy7-9 sähkömagneettinen säteily ja mustan kappaleen spektri; fy7-10…15 optiikka (taittuminen, dispersio, kokonaisheijastus, diffraktio, ohut kalvo, polarisaatio) | valmis (optiikka) |
| FY8 | fy8-1 valosähköinen ilmiö; fy8-2 Spektrit paljastavat energiatasot; fy8-6 LED ja Planckin vakio; fy8-8/9 hajoaminen; fy8-12/13 säteily ja annos | mukautettava (spektri, absorptio) |
| FY2 | fy2-3 teho, fy2-4 hyötysuhde | vain taustaksi |

Kurssimuoto on ylhäältä alas säädelty: `/new-course` valmistelee vain FY3–FY8; "puuttuvat paikat tulevat opettajalta, ei agentilta"
(`CLAUDE.md`). CSI ei voi olla kansallinen moduuli eikä saa lainata kansallisia tavoitteita (`PORTAL_ARCHITECTURE.md`).

### 1.2 Paikalliset kurssit (`local-courses.json`, `scripts/local_courses.py`)
Rekisteri (avaimet): `FY9` (Fysiikan ylioppilaskertaus, `building`, 16 oppituntia, fi + en/fi-easy-käännökset, `mixer`, `coach`),
`FY10` (Kokeellinen fysiikka, `planning`, 27 tutkimusta + TVT-ohjeet), `FY14` (Road to Fusion, `ready`, englanti, 16 kertaa, 10 lukua),
`KILPAROBO` (`building`), `LUMATUTOR` (`ready`), `TSC` (Transatlantic Space Camp, `planning`, en), `AHJO1`, `AHJO2`, `DRONELABRA` (`planning`);
`_planned` sisältää Ahjo-kortit. Kentät: `title, subtitle, school, status, description, goals, themes, modes, report, prepare, authors,
language, translations, chapters, sessions, overview, theme, front_title, front_line, share`. `build.py` piirtää `<KOODI>.html`:n ja etusivun
laatan; koodi ei saa törmätä kansallisiin; `status: planning` = ei opintopisteitä eikä virallisia tavoitteita; `prepare` linkittää julkaistuihin
lukuihin vain, jos ne on julkaistu kyseisellä kielellä.

**Kaksi tapaa tehdä oppitunnit paikalliselle kurssille (tärkein rakennevalinta CSI:lle):**

| | A. `jaksot/<id>/` (lohkopohja) | B. kurssiyksiköt `content/<kieli>/units/<id>/` (`scripts/units.py`) |
|---|---|---|
| Käyttäjät | Kilparobo, LUMA-tutor, Ahjo, TSC, Dronelabra | FY14 (en), FY9 (fi + en + fi-easy) |
| Sivu | `jakso.json` `pages[]` ja `stages[]` (2–7 vaihetta, vaihepalkki; 71.8b) | oppituntipohja `templates/lesson.html`: inquiry-vaiheet, Teoria, Esimerkit, Tehtävät, Testaa ja arvioi |
| Oma koodi | ei (lohkokirjasto `scripts/jaksot.py`); `simulaatio`-lohko tuo `assets/sims/<id>/<nimi>/` | oma komponenttikansio `assets/units/<kurssi>/` (`fx`-komponentit: yhdistely, järjestely…) |
| Edistyminen, Ääneenluku, itsearvio, Jatka | **ei** (B 355: pohjaa ei sidota FY:n tallennettuun etenemiseen) | **kyllä** (sama pohja kuin FY1–FY8) |
| Katselmointiportti | ei (`QUALITY.md` aukko 5; opettajan lukeminen) | kyllä, 2–4 katselmoijaa (`units.py hash/status`) |
| Käännökset | `en/`, `fi-easy/` samoilla nimillä, puuttuva näytetään suomeksi | `translations: [..]` ja `content/<kieli>/units/` |
| Hyödynnettävyys | mukautettava (TSC-malli: `jaksot/transatlantic/`, `lessons/lesson-NN.json`, `docs/audits/2026-12-10-tsc-lessonit/LESSON_TEMPLATE.md`) | mukautettava (FY14/FY9) |

Ahjo ja LUMA-tutor ovat vielä sivukoodillisia (`scripts/ahjo.py`, `scripts/lumatutor.py`); työjono 14 siirtää ne jaksopohjaan, odottaa vihkojen jälkeen.
Kurssi- ja oppituntisivun pohjat: `templates/page.html`, `templates/lesson.html` + `lesson.js`, kurssisivun osat `build.py`/`scripts/cardgrid.py`
(luku- ja yksikkökortit), jaksojen lohkot `scripts/jaksot.py`. Uusi kurssi = uusi rivi `local-courses.json`:iin ("koodia ei tarvita",
`PORTAL_ARCHITECTURE.md`) ja kansio `jaksot/<id>/` tai `content/*/units/`; uusi **teema** (`THEMES = ahjo|kiviruukki|ruukkilabra`,
`scripts/jaksot.py` r. 55) tai uusi lohkotyyppi olisi jaettu muutos.

### 1.3 FY10 ja investigaatiot (CSI:n lähin tutkimuksellinen rakenne)
- 27 tutkimusta `content/fi/tutkimukset/fy10-*` ja 10 TVT-ohjetta `content/fi/tvt/` (taulukkolaskenta, kuvaaja, suoran sovitus, kulmakerroin, epävarmuus,
  mittausohjelma, nopeus-datasta, videoanalyysi, työselostus, abitti2). Yksi kanoninen sivu per tutkimus; `courses`-kenttä viittaa, ei kopioi
  (`investigations.py`, `guides.py`, F1–F3 / E1–E3, tukitilat Ohjattu · Osittain ohjattu · Itsenäinen).
- CSI-aiheisia suoraan: `fy10-jaahtyminen` (kuuman veden jäähtyminen, lämpötila-anturi), `fy10-liikemaara`, `fy10-liukukitka`, `fy10-pomppukorkeus`,
  `fy10-leikkiauto`, `fy10-aanennopeus`, `fy10-resonanssi`, `fy10-taitekerroin`, `fy10-hiuksen-paksuus` (laser, diffraktio: kuitu/hius!),
  `fy10-planck` (LED), `fy10-lammonjohtuminen` (lämpökamera), `fy10-valaistus`. TVT: `tvt-videoanalyysi`, `tvt-nopeus-datasta`, `tvt-epavarmuus`,
  `tvt-tyoselostus` (raportti = rikospaikkaraportin pohja). Arvio: **valmis** viitattavaksi (`courses`-kenttä, `[[apua:<id>|label]]`), ei kopioitavaksi.
- FY10:n raportointikehys (9 osiota, `local-courses.json` `report`) on suoraan mukautettavissa CSI-tutkintaraportiksi (**mukautettava**).
- FY10:n suunnitelman avoimet kohdat (`FY10_PLAN.md`): virallinen laajuus/arviointi päättämättä; FY10:n erityisvälineitä (lämpökamera, optiset
  liikeanturit, voimalevy, 0,1 g:n vaaka) ei ole vahvistettu koululle (`docs/fy10/toteutettavuus.md` r. 64: "joita kaikilla kouluilla ei ole").

### 1.4 TSC (kurssi, jonka rakenne on lähimpänä tuoretta uutta kurssia)
`jaksot/transatlantic/jakso.json` (5 sivua: Mission Control `TSC.html`, Flight Plan, Mission Projects, Book Club, Mission Log) + `lessons/lesson-01…16.json`
(yksi tiedosto per oppitunti, ei jaettuja tiedostoja). Kurssin oma sivupolku: viestien ja rakenteen tarkistukset `test_tsc_*.py`, `check_tsc_links.py`,
`check_tsc_audit.py`, `check_tsc_projects.py`; hero, vaiheet, projektitaulukko ja Mission Log -tuki tehtiin **jaettuina** PR:inä (S1–S4) ja
kurssin omat sisällöt rinnalla (C1–C5). Kehityslogi: `docs/audits/2026-12-10-tsc-kehityslogi/README.md`. Tämä on paras malli CSI:n PR-jaolle.

## 2. Simulaatiot ja yhteiset komponentit

### 2.1 Määrät ja rakenne
Noin 101 `sim.js`: `assets/sims/fy1…fy8` 85 kpl (fy1 6, fy2 5, fy4 15, fy5 15, fy6 13, fy7 16, fy8 15), FY3:n 12 kpl `lessons/FY3/<id>/sim.js`,
`assets/sims/fy14/{magnetic,photoelectric}`, `assets/sims/transatlantic/{space-timeline,thermal-insulation}`. (Inventaario 2026-12-05 sanoo 86;
luku ei ole ajan tasalla tai laskee eri tavalla; tarkistettu tiedostolaskulla.) p5.js-pohjaisia, 600×400-koordinaatit, skaalaus `templates/sim-embed.js`:ssä.
Fysiikka erillisessä `model.js`:ssä vain neljässä (fy4-9, fy4-10, fy14/magnetic, thermal-insulation; testit `tests/models/*.test.js`, Node).

Yhteiset osat (kaikki valmiita, **jaettuja tiedostoja**):
- **`window.simState`** (lukemat) ja **`defineSimAdapter({params, reset, pause, resume, get, hide, step})`** (`sim-embed.js` r. 438–471): 100 sim.js:ää kutsuu sitä;
  kokeet (`inquiry.json` `experiment`: `initial`, `locked`, `vary`, `measure`, `predict`, `units`, `names`) lukevat ja asettavat sovittimen kautta. `hide` (53.1, tehty #1132)
  piilottaa lukeman, kunnes ennuste on lukittu ("Laske ensin"). **valmis**
- **`STATIC`-lista** (`sim-embed.js` r. 92–95): 25 nimeä (fy1/fy1-4, fy2/fy2-2, fy5-2/5/8, fy6-2/5/9/10/11/13/14, fy7-4/8…16, fy8-5/6/10), jotka piirretään vain tapahtumasta;
  uusi staattinen sim lisätään listaan (`test_sims.py` tarkistaa, ei lippua `sim.js`:ssä) → **jaettu muutos**, vaikka sim olisi kurssin oma.
- **Tekstit**: kaikki sim-teksti `lang/fi.json` `sims.<nimi>` (98 avainta, myös en, fi-easy); `__('avain')`, `__v(arvo)`; ei kovakoodattua tekstiä. Uusi sim = `lang/`-muutos (**jaettu**).
  Poikkeus: FY14/TSC käyttää `strings.json`-tiedostoa simin kansiossa (`fy14/*/strings.json`; thermal-insulation käyttää silti `lang/fi.json`:n `sims.thermal-insulation`).
- Yhteinen käyttöliittymä: Suurenna (koko näyttö), nopeus hidas·normaali·nopea, käyttöohje/mallin oletukset/laskennan selitys suljetuissa laatikoissa, KaTeX-merkinnät canvasilla,
  taulukko "Simulaation lukemat", TSV-kopio (**Kopioi taulukko**), `fl:<sivu>:<id>`-tila.
- Testit: `scripts/test_sims.py` (lataus, `tests/sims/<id>.json`-väitteet, liukujen min/mid/max-pyyhkäisy 360/390/1280 px, etiketit canvasin sisällä), `test_sim_text.py`, `test_models.py`,
  `test_thermal_insulation.py`; kaikki sim.js-muutokset kuuluvat kurssin luvun hashiin (katselmointi vanhenee).
- **Mittausdatan CSV-vienti (52.1): ei vielä toteutettu mainissa.** `templates/inquiry.js` sisältää vain TSV-kopion (`.exp-copy`, `.exp-export-text`); `grep .csv`/`Blob` ei osu. 52.0 (muotokoe)
  tehty #1118: GA Pro avaa otsikon `<muuttuja> (<yksikkö>)` ilman `Data Set 1:`-etuliitettä ja metariviä; muita muotoja ei vahvistettu. Hajonta sisäänrakennettu, tiedostonimessä "simuloitu".
  Opettajan päätös B 249 (12)/B 280: selaimeen **ei analyysityökalua** (ei sovitusta, ei kuvaajaa omasta datasta); analyysi GA Prossa viedystä CSV:stä. **→ CSI:n datatehtävät
  tarvitsevat joko 52.1:n tai CSI-oman CSV-latauksen (jaettu `inquiry.js`, jos käyttää kokeita).**

### 2.2 Tuki CSI-aiheille (tiedostot ja arvio)

| CSI-aihe | Lähin nykyinen sim / aineisto | Arvio ja huomiot |
|---|---|---|
| **Jäähtymiskäyrä** (kuolinaika) | `assets/sims/transatlantic/thermal-insulation/{model.js,sim.js}`: Newtonin jäähtyminen `T(t)=T_out+(T0−T_out)e^{−t/τ}`, `τ=Cd/(kA)`, testit `tests/models/thermal-insulation.test.js`, `test_thermal_insulation.py`. FY3: `lessons/FY3/fy3-6/sim.js` (kalorimetri, tasapaino, ei aikaa), `fy3-7`, `fy3-14`. FY1: `assets/sims/fy1/fy1-4` aineisto "kahvin jäähtyminen" (kiinteä, 3 aineistoa). FY10: `content/fi/tutkimukset/fy10-jaahtyminen` (oikea mittaus) | **mukautettava**: yksi aikavakio ja vakioympäristö; ruumiin kaksivaiheinen jäähtyminen (esim. tasanne + eksponentiaali), massa/vaatetus/ympäristökorjaus **puuttuu** (uusi malli, `model.js`-kaava: fysiikka erillään piirrosta + Node-testi) |
| **Törmäys- ja liikeanalyysi** (onnettomuus, jarrutusjäljet) | `fy4-10` (1D-törmäys, `model.js`+testi, energiankirjanpito E_k/E_p/E_sis), `fy4-9` (impulssi), `fy4-11` (reaktio+jarrutus, keli kuiva/märkä/lumi/jää, seisova auto edessä, törmäysnopeus kirjataan), `fy4-12` (kaksi kappaletta, (t,x)-kuvaajat), `fy4-6` (kitka, kalteva taso, `mu0`, `mu` simStatessa), `fy4-14` (ilmanvastus), `fy4-1/2`; `fy10-liikemaara`, `fy10-liukukitka`, `tvt-videoanalyysi`, `tvt-nopeus-datasta` | **valmis/mukautettava**: paras tuki; jarrutusjäljestä nopeus ($v=\sqrt{2\mu g s}$) ja törmäyksen palautus eivät ole omina simulaatioinaan; fy4-11 laajennettavissa (jaettu `lang/`+sim.js; luvun hash vanhenee, joten parempi kopio CSI:n omaan `assets/sims/csi/`-kansioon) |
| **Ääni ja spektri** | `fy5-13` (seisovat aallot, suljettu/avoin putki), `fy5-14` (Doppler, aaltorintamat), `fy5-15` (intensiteetti, dB), `fy5-10…12`; `fy10-aanennopeus`, `fy10-resonanssi` (mikrofoni + mittausohjelma) | **mukautettava**: taajuusspektriä (FFT, spektrogrammi, äänenkorkeus/sointiväri äänitteestä) ei ole; mikrofoni selaimessa ei ole repossa vielä (suunniteltu Ahjo 79 PR 8 `getUserMedia`, ei tallennusta) |
| **Valon spektri** | `fy8-2` (vedyn emissio/absorptio, spektroskooppi, data $E_n=-13{,}6\,\text{eV}/n^2$), `fy8-3`, `fy7-9` (Planck, $\lambda_{max}$), `fy8-6` (LED) | **mukautettava**: vain vety ja musta kappale; aineen (esim. lasin, musteen) spektrit **puuttuvat** |
| **Optiikka** (lasinsirut, taitekerroin, kuidut) | `fy7-10` taittuminen, `fy7-11` dispersio (Cauchy-sovitus, N-BK7-lasi ja vesi), `fy7-12` kokonaisheijastus, `fy7-13` hila/rako (STATIC), `fy7-14` ohut kalvo, `fy7-15` polarisaatio; `fy10-taitekerroin`, `fy10-hiuksen-paksuus` | **valmis**; linssit/mikroskoopin kuvanmuodostus: ei vahvistettu repossa |
| **Kromatografia** | ei simulaatiota; ei hakuosumaa (`grep kromatograf` tyhjä) | **puuttuu** (kaksi tapaa: kuvallinen/animaatio-malli omana simulaationa tai oikea paperikoe + valokuva + taulukko) |
| **Spektrofotometri / Beer–Lambert** | ei simulaatiota; lähimmät: `fy8-12`/`fy8-13` (läpäisy $T=(1/2)^{x/d_{1/2}}$, eksponentiaalinen vaimeneminen, Geiger), `fy8-2` absorptio | **puuttuu** (absorbanssi $A=-\lg T$, väkevyyssuoran sovitus; suoran sovitus fy1-4 + GA-vienti) |
| **Mikroskooppi** | ei simulaatiota; LUMA-tutorilla työpajakortti `jaksot/lumatutor/kohteet/mikroskooppi.json` (`status: idea`, suola/sokeri/kangas/lehti; ei välineistövahvistusta) | **puuttuu** |
| **Geelielektroforeesi** | ei; lähimmät: `fy7-2` (varattu hiukkanen sähkö- ja magneettikentässä, Boris-integrointi), `fy6-11` (homogeeninen kenttä) | **puuttuu** (geelin hidastava väliaine, fragmenttien liikkuvuus ei ole mallinnettu) |
| **Tilasto** (todennäköisyys, DNA-osuman uskottavuus, mittausvirhe) | `fy1-3` (kiinteä 40:n satunnaisarvon sarja, ei aitoa satunnaisuutta, keskiarvo ja vaihteluväli), `fy8-9` (siemennetty `mulberry32`, 20–1600 ydintä), `scripts/test_onnenpyora.py` (χ²), FY1 `tvt-epavarmuus`, Ahjo 79 PR 3 (onnenpyörä, ryhmäjako); FY9-rutiinigeneraattori `scripts/rutiini.py` | **mukautettava/puuttuu**: histogrammi/jakaumasimulaatio puuttuu (fy3-3 histogrammi on vain suunniteltu, 58.6); ehdollinen todennäköisyys, Bayes ei ole missään |

CSI-simulaatioiden kansio: `assets/sims/<jakson id>/<nimi>/` (README `jaksot/README.md`: `simulaatio`-lohko tuo sen jaksoon; puuttuva kansio on rakennusvirhe) tai `assets/sims/csi/…` units-mallissa
(`unit.json` `sim: "<kurssi>/<nimi>"`).

### 2.3 Muut jaetut resurssit
`assets/shared/ahjo/*.svg` (Ahjo-, dronelabra- ja kurssikuvakkeet, 16 + 16 oppituntikuvaa), `assets/shared/brand/` (logot), `assets/shared/module-icons/` (uusi ikoni = SVG
tänne + `scripts/module_icons.py`), `assets/shared/pics/`, `assets/shared/laskuri/index.html`, `assets/shared/esitykset/` (kalvot), `tyokalut/`
(`luokkanaytto.html`, `ahjo-kehaajastin.html`, lisäksi PR:ssä #1338+ `tyokalut/ahjo/`). Kuvat: SVG-figuuripaletti `site.css` `--fig-*`, `scripts/figcat.py find` (katalogi
`docs/figures/catalog.json`), uudet kuvat vaativat opettajan hyväksynnän (`fy*-quality`, `figure-fixes`).

## 3. Data, tallennus, itsearviointi ja oppimisrakenne

### 3.1 Selaimeen tallentuva tila (kaikki paikallista; ei kirjautumista, "Never"-lista)
Avaimet (`templates/*.js`; täysi taulukko #1341:n ANALYYSI §2):
`ruukkilabra:<kieli>/<luku>` (vaiheet), `ruukkilabra:tarkistettu`, `ruukkilabra:ratkaistu`, `ruukkilabra:tehty` (FY3), `ruukkilabra:itsearvio:<luku>`,
`ruukkilabra:kortit`(+`-suunta`), `ruukkilabra:<kurssi>-rutiinit`, `ruukkilabra:fy9-valmentaja|-tavoite|-polku|-koetila`, `ruukkilabra:viimeisin`,
`ruukkilabra:vastaukset:<sivu>`, `fl:<sivu>:<id>` ja `ruukkilabra:<sivu>:koe<n>` (kokeiden syötteet), `ruukkilabra:palautus:<luku>`, IndexedDB `ruukkilabra-ratkaisut`
(ratkaisut, kuvat; `templates/padstore.js`), asetukset `fl-ra-*`. FY14: `fx:<sivu>:<id>`. **Ahjo/TSC/LUMA/Dronelabra/Kilparobo eivät tallenna mitään** (`ahjo.js`,
`projektit.js`, `jakso-vaiheet.js`: ei `localStorage`-kutsuja).
- **Koko työ yhdessä tiedostossa** (17b): `templates/kaikki.js`, formaatti `ruukkilabra-kaikki` v1 (moduulit, `progress` = `tehty`, `site`-avaimet, SHA-256); tuo vain moduuliavaimet
  `fyN-…` (`MODULE_ID` `/fy\d+-…/`). **CSI:n omat tunnisteet (`csi-…`) eivät mahdu tähän ilman jaettua muutosta** (`kaikki.js`, `padstore.js`). **mukautettava**
- **Opiskelijan työtiedosto** `ruukkilabra-tyo` v1 (`palautus.js`, `palautus_tasks.py`, Apps Script -arviointi): FY1–FY9, ei paikallisille kursseille; **puuttuu** CSI:lle.
- **Edistymisen vienti/tuonti (työjono 80, PR #1341, luonnos):** uusi formaatti `ruukkilabra-edistyminen` v1 (rekisteri, jossa jokainen tietoryhmä on oma kuvaaja; esikatselu,
  oletuksena yhdistäminen, palautuspiste; QR-siirto 80.2 myöhemmin); uusi avain `ruukkilabra:tuotu`; "Ahjo käyttää samoja osia" (validointi/tiedostokäsittely uudelleenkäytettävinä).
  CSI voi liittyä siihen **omana tietoryhmänään** rekisteriin (jos se tallentaa edistymistä) → riippuvuus 80.1:stä; **ei vielä mainissa**.
- Piirtokenttä "Digabi"-editori ja `Tallenna ratkaisut` ovat FY-moduulien tehtäväkohtaisia; ei CSI:lle.

### 3.2 Itsearviointi, kortit, Yritä ensin, Ääneenluku
- **Itsearvio** (`templates/selfassess.js`, `omaarvio.js`; `inquiry.js` osa 8): luvun tavoitteet `itsearvio/fi.json|en.json` (lukukohtaiset väittämät, "Osaan/Pystyn …", teoiksi 36);
  tasot a–d + `x`; tallentuu `ruukkilabra:itsearvio:<luku>`. Rastit (queue 50): pisteytysohjeen kohdat valintaruutuina `"rasti": true`, `selfassess.js`; 50.1 tehty, 50.3+ kurssi kerrallaan
  (FY1 pilotti). Avain on luku-id; `itsearvio/*.json` on FY1–FY8 -avaimin → **mukautettava** (uusi avain = uusi tiedosto/rivi, ei jaettua koodia jos `csi-N` kelpaa; tarkistettava
  `inquiry.py` `sa_goals_html`). Kurssiyksiköillä (B) käyttö on normaalia.
- **Käsitekortit** (`kortit/fyN.json`, `scripts/concept_cards.py`, `templates/kortit.js`): vain FY1–FY8 (moduulitunnus `fyN`); kortin `id` pysyvä; 5/10/20 päivän kertaus. CSI-korttisarja
  vaatisi `kortit/csi.json` + `concept_cards.py`/`kasitteet.html?moduuli=` -hyväksynnän (**ei vahvistettu**, voi olla jaettu muutos). **mukautettava**
- **Yritä ensin** (`lesson.js` osat 1, 8; `inquiry.js`): numeerinen tehtävä lukitsee mallivastauksen, kunnes yksi Tarkista on tehty (±2 %); ei tallennusta; **valmis** units-mallissa, ei jaksot-mallissa (jaksojen tehtävissä `avattava` mallivastaus).
- **Ääneenluku** (`readaloud.js`, Supertonic 3 / ElevenLabs "Oskari" tallenteet repossa `Hellsla/ruukkilabra-audio`; vain `templates/lesson.html`-sivuilla; oppituntiosa lukee Pohdinnan ja Teoriatiivistelmän,
  ei tehtäviä tai ratkaisuja; muut sivut näkyvän tekstin). Jaksot-mallissa **ei** (B 355). Kaavat puheeksi `lang` `speech` -säännöillä; CSI-erikoistermit (esim. "vakuumisäilytys",
  suhdeluvut) lisättävä `lang/…speech`-kohtaan (**jaettu**).
- **Inquiry-rakenne** (`docs/inquiry.md`, `docs/inquiry-spec.md`, `scripts/inquiry.py`, `inquiry.js`): vaiheet `herata` Pohdinta → `ennusta` → `tutki` → `selita` Teoria → `sovella` Esimerkit →
  Tehtävät → `tarkista` Testaa ja arvioi; aktiviteetit `choice`, `experiment` (sim + `predict`/`hide`), `reflect`, `sort`/muut (tarkistettava `inquiry.md`); sama rakenne kurssiyksiköissä (B).
  Pedagoginen viitekehys: "ohjattu tutkiva oppiminen, ei ohjaamatonta löytämistä; tekoäly tukee ajattelua, ei korvaa; ei pakollista tekoälyominaisuutta" (`CLAUDE.md` kohta 8,
  `docs/pedagogiikka.md` §13–20). **CSI:n "tutkinta" (todisteet → päätelmä) sopii luontevasti `ennusta`→`tutki`→`selita`-polkuun**; "pitäisikö epäillä X:ää?" on `choice` + `reveal`.
- Poikkeuksia, jotka CSI:n tulee tuntea: ei tilejä, ei tietojen keräystä, ei oppilastietoja (Never). Opettajan (`BRIEF` 79) mikrofoni/kamera vain paikallisesti, erillinen B 373.

## 4. Designjärjestelmä ja laatuportit

### 4.1 Periaatteet (`templates/site.css` otsikko, `CLAUDE.md` Lesson page / Readability)
- Tunnelma: kerma `--bg #f7f3ec`, vihreä aksentti `--accent #1a4d2e`; Fraunces (otsikot) + Plus Jakarta Sans (teksti), JetBrains Mono (ei proosaan); itsehostatut fontit `templates/vendor/fonts` (ei kolmannen
  osapuolen pyyntöjä; `ahjo-kehaajastin.html`:n Google Fonts -pyyntö korjataan 79.1b:ssä).
- Kolme tasoa: vaihe (24 px otsikko) → tehtäväkortti → sisäpaneelit. Tekstikoot `--fs-*`: runko 17 px/1,6, UI 15, meta 14; **ei alle 17 px lukutekstiä, ohjaimet ≥ 40 px, ei vaakavierrystä**; yksi lukusarake 38 rem
  (max 44), tehtävät eivät vierekkäin; kuva heti sen kappaleen jälkeen jota selittää; yksi ajatus kappaleessa (~120 sanaa); selkokielinen UI: "ei uutta käyttöliittymätekstiä ilman opettajan lupaa".
- Vektorit `\overline`, luvut yksiköineen LaTeXina (`$9{,}81\,\text{m/s}^2$`), desimaalipilkku suomessa; MAFY-arvot; liike-energia "sisäenergia→lämpönä" -sanamuoto (`physics_phrases.py`).
- **Bento 3** (opettaja 2026-12-06, B 287; `docs/audits/2026-12-06-restyle-vaihe0.md`): etusivu on laattaruudukko, jossa jokainen kurssi näkyy laattana ja lukijan oma edistyminen (`build.py home_tile`,
  `start_tile`, `jatka.js`, `test_home.py`, `test_jatka.py`); pienet matalariskiset PR:t; "ennen laajaa visuaalista muutosta arvioidaan vaiheen käyttöliittymä tarkoitukseen" (`docs/audits/`).
- Animaatio vain, kun se näyttää jotain, mitä still ei; `prefers-reduced-motion` ja tulostus tuettu; saavutettavuus `scripts/check_a11y.py` (kenttänimet, aria-viittaukset, uniikit id:t,
  kuvien tekstivastineet, painikkeiden nimet) CI:ssä; WCAG 2.2 tavoitetaso (24 px kohteet: `site.css` r. 1960; TSC-audit `check_tsc_audit.py`: kontrasti, fokus, LCP/CLS).
- Teemat: etusivulla/kurssilla kaksi omaa ilmettä vakiona: **Kiviruukki** (navy `#012169`, pinkki `#fca5c7`, `--kr-navy`, `--kr-pink`; `site.css` r. 1590, 1711) ja **Ahjo** (Lato + Work Sans, itsehostettu).

### 4.2 Kurssin oma ilme ilman rinnakkais-UI:ta (TSC malli)
Ei omaa HTML/CSS-kokonaisuutta: TSC käyttää samaa `page.html`:ää ja `site.css`:ää; kurssin ilme tulee (1) `jakso.json`:n `"theme": "kiviruukki"` -otsakkeesta (kolmesta sallitusta teemasta),
(2) neljästä CSS-muuttujasta `--jk-main, --jk-accent, --jk-soft, --jk-tint` (`site.css` r. 2923: `main:has(.jk-stagebar){--jk-main:var(--kr-navy…)}`), (3) lohkoista (`hero`-lohko,
`scripts/jaksot.py` `_hero`, 75.C1: navy, kolme lukua, valokuva ladataan heti; `projektit` ja Mission Log -sivu), (4) kurssikohtaisesta jakokuvasta (`local-courses.json` `share`,
`scripts/jakokuva_tsc.py`, `test_share.py`; per-kurssi OG vaati jaetun `build.py`-muutoksen S1), (5) kurssin omista kuvituksista (`jaksot/transatlantic/kuvat/`, SVG figuuripaletissa).
Kommentti `site.css` r. 2977: "TSC colours only: navy, pink". **Uusi CSI-väriteema = uusi arvo `THEMES`-tuplessa ja `site.css`-lisäys (jaettu, yksin).** Vaihtoehto: käytä `ruukkilabra`-teemaa
(vihreä) ja kurssin omaa kuvitusta ja hero-kuvaa; silloin jaettua muutosta ei tarvita. **valmis/mukautettava**

### 4.3 CI-tarkistukset, jotka uusi kurssi joutuu läpäisemään (`.github/workflows/fysiikkalabra-ci.yml`)
| Portti | Koskee CSI:tä, jos … |
|---|---|
| `scripts/jaksot.py` + `test_jaksot.py` | jakso on `jaksot/<id>/`: otsikko, lohkot, ids tasan yhdessä vaiheessa, käännökset, `simulaatio`-kansio olemassa |
| `local_courses.py`/`test_home.py` | rekisteririvi: koodi uniikki, pakolliset tekstit, `prepare`-id:t julkaistuja |
| `units.py check`, `reviews.py verify`, `check_lesson.py` | kurssiyksiköt (B): kenttien tarkistus, kolme katselmointia (tiede, pedagogiikka, visuaalinen/editoriaalinen) per sisältöhash |
| `check_layout.py` | kaikilla sivuilla kahdeksassa leveydessä (360, 390, 640, 768, 1024, 1280, 1440, 1920): ei ylivuotoa, ei päällekkäisyyksiä, teksti ≥17 px, ohjaimet ≥40 px, ei tyhjää saraketta avatun kortin vieressä, otsikko ei jää sticky-palkin alle |
| `test_sims.py`, `test_sim_text.py`, `test_models.py`, `tests/sims/<id>.json` | jokainen uusi sim: väitteet, pyyhkäisy, etiketit, STATIC-lista, tekstit `lang/`-tiedostossa |
| `test_inquiry.py`, `lint_lesson.py`, `test_notation.py`, `check_latex.py`, `check_i18n.py` | inquiry-rakenne, LaTeX, vektorit, käännösten pariteetti (en, fi-easy), "Tällä tunnilla opit" -tavoitteet (`objectives.py`) |
| `check_a11y.py` | rakennettujen sivujen staattinen saavutettavuus |
| `test_share.py` | og:image, size, twitter:card **jokaiselle sivulle** (uusi kurssi tarvitsee jakokuvan tai käyttää yleistä) |
| `ci_scope.py` (`origin/main`-vertailu) | PR testaa vain muuttuneet sivut; jaettu muutos testaa kaiken; `main` testaa SMOKE-12 + nimetyt; viikko-ajo koko sivuston. **`ci_scope.py` itse on jaettu**: uusi polku (esim. `tyokalut/…`, `jaksot/csi/**`) tarvitsee rivin, ellei sivurakenne kata sitä |
| `no tracked site/`, determinismi (kaksi renderiä sama), `site-removals.tsv` | ei `site/`-tiedostoja PR:ssä; sivua ei poisteta ilman riviä |
| Offline/SW (`test_offline.py`) | uudet sivut välimuistiin automaattisesti; uusi iso media (video, äänitiedosto) ei saa rikkoa offline-testiä; mp3/ääni **ei saa olla repossa** (vain `ruukkilabra-audio`) |
Käytännössä: `python scripts/check_lesson.py <id>` ennen katselmointeja; `scripts/ci_env.py run …` CI:n kuvassa (fontit eroavat).
Katselmointiportin ulkopuolella (`QUALITY.md` aukko 5): `jaksot/`-yksiköt; kurssiyksiköt (B) saavat portin.

## 5. Ahjo Makerspace: mitä repo kertoo välineistöstä
Lähde: `jaksot/ahjo/jakso.json` (`equipment_status: "tuleva"`; `_note`: "what is coming, not confirmed models"), `docs/PORTAL_ARCHITECTURE.md`, TSC-blueprint (`docs/audits/transatlantic-space-camp/COURSE_BLUEPRINT.md` §9).
**Ahjon julkaistu laitelista on "tuleva", mikään ei ole vahvistettu käytössä oleviksi, eikä malleja tai määriä ole** (validaattori `scripts/ahjo.py` hylkää määrät ja laserleikkurin/CNC:n).
`equipment`-ryhmät:
| Ryhmä | Rivit repossa | Vahvistus |
|---|---|---|
| 3D | 3D-tulostimet, 3D-skanneri, 3D-mallinnuskoneet, ohjelmistot | tuleva; malleja ei |
| Elektroniikka | Arduino-sarjat, Raspberry Pi -pienoistietokoneet, BBC micro:bit, komponenttisarjat, juotosasemat, säädettävät virtalähteet, **oskilloskoopit**, **funktiogeneraattorit**, yleismittarit | tuleva |
| Robotiikka | LEGO ja/tai VEX, Arduino/RPi-robotit, **2 kpl C0-luokan kameradroonia FPV-laseineen ja liikeohjaimineen** | tuleva (drone-rivi tarkin, silti "tuleva") |
| VR | VR-lasit | tuleva |
| Tekstiilit | vinyylileikkuri, lämpöprässi, tekstiilipainatus, ompelukoneet, brodeerauskone, suurkuvatulostin | tuleva |
| Mekaaninen | akkuporakone, Dremel, kuumaliimapistoolit, leikkuualustat, työkalut, työpenkit | tuleva |
| Tila | säilytys, kierrätys, ensiapu, suojavälineet, ilmanvaihto/kohdepoisto, esitystekniikka | tuleva |
Ahjo-oppitunnit: AHJO1 (16 oppituntia: 3D-mallinnus/-tulostus, Arduino, robotiikka, oma projekti), AHJO2, DRONELABRA (Air:bit 2 -drooni, `ahjo-airbit-*`, micro:bit mainittu kokoamisohjeessa; MakeCode,
Python-lentodataan, `ahjo-drone-*`) ja `starters` (14 aloitustiedostoa: STL, Arduino-sarjaplotteri, CSV-pohjat, `lentoanalyysi` Python). Ahjo-oppaat `jaksot/ahjo/kohteet/*.md` (Arduino, LED, servo, sarjaplotteri
valoanturille, harjarobotti, summeri, 3D-mallinnus/-tulostus; tila `draft`), `ahjo-juottaminen`, `ahjo-robotiikkasarja`, `ahjo-vr`, `ahjo-vinyylileikkuri` ovat `planned`.
- **Ei vahvistettu repossa** (älä oleta): **Vernier-anturit tai -laitteet** (repossa vain ohjelmisto Graphical Analysis/Pro mittausohjelmana: `content/fi/tvt/tvt-mittausohjelma` mainitsee Go Direct; Ahjo ei listaa Verneriä);
  **mikroskoopit** (vain LUMA-tutorin työpajaidea, Ahjon listassa ei); **lämpökamerat** (FY10-tutkimus `fy10-lammonjohtuminen` vaatii, "kameran erottelukyky tarkistettava"; ei Ahjon listassa); **spektrometrit/spektroskoopit**
  (vain luku-/tehtäväteksteissä, ei laitelistassa); **lämpötila-anturit/loggerit** (blueprint: "Which of these will exist in Ahjo by August 2027: temperature sensors or loggers, Arduino/micro:bit/Raspberry Pi, 3D printers, robot kits?" = avoin kysymys);
  **kamerat/valokuvausvälineet** (vain drooni-kamerat ja Ahjo 79 PR 10 selaimen kamera, pilotti); **spektrofotometri, kromatografia-, geelielektroforeesilaitteet, UV-valo, näytteenotto- ja DNA-välineistö**: ei mainintoja.
- Turvallisuus: 20 aihetta (`safety`), jokainen "valmisteilla" kunnes koulun vastuuhenkilöstö hyväksyy; ei sähköistä perehdytystä. CSI (kemikaalit, biologiset näytteet, tulenkäsittely) vaatisi omia turva-aiheita; **ei vahvistettu**,
  että Ahjossa voi käsitellä kemikaaleja tai biologista materiaalia (laitelistassa ei kemian/biologian tilaa).
- Laitelista on yksi lähde (`ahjo.json`/`jakso.json`); CSI:n välinevaatimukset kannattaa kirjata kurssin omaan `equipment`-riviin ja merkitä "ei vahvistettu" samoin kuin TSC-blueprint (§9, "assumed").

## 6. Käynnissä olevat työt, joita CSI ei saa häiritä

### 6.1 Työjonon ja avointen PR:ien tila (2026-12-12; `docs/tyojono.md` mainissa päättyy kohtaan 76)
| Työ | Tila | Tiedostot / jaettu? |
|---|---|---|
| **75 TSC** | J0 lessonit (osa mainissa: 11/16 + muut PR:t), S1–S4 jaetut (S3 projektisarakkeet #1326: `scripts/jaksot.py`, `test_tsc_projects.py`), C1–C5, F-arviointi (`docs/audits/2026-12-12-tsc-f-*`); avoin #1330 (cases) | `jaksot/transatlantic/**`, jaetut: `scripts/jaksot.py`, `build.py` (OG), `site.css` |
| **76 FY9** kehitystauko + väliarvio | feature freeze; #1344 (docs) odottaa; 76.2 test_onnenpyora CI (#1303) | jaetut A, B, F, G alkavat, kun #1336 ja #1332 mainissa; FY9 sisältötyö yksikkö kerrallaan |
| **77/78 FY9 Valmentaja UX** | #1334, #1335 (analyysi), #1336 (toteutus; `valmentaja.js`, jaettu), #1337 (FY5/FY8 teemarivit, `curriculum.json`) | jaettu: `templates/valmentaja.js`, `curriculum.json` |
| **79 Ahjo – opettajan työkalut** (B 373) | PR 1 #1338 (rakenne, etusivu `tyokalut/ahjo/`), PR 2 #1343 (ajastin, sekuntikello, rytmitys), PR 3 #1345 (onnenpyörä, ryhmäjako, joukkueet); PR 4–10 jonoon vasta hyväksynnän jälkeen; 79.1b (jaettu: `build.py` linkki, `lang/` 3 avainta, `ci_scope.py`, workflow-rivi `test_ahjo_tyokalut.py`, fonttikorjaus) | `tyokalut/ahjo/**` (itsenäinen, ei jaettua muuta kuin 79.1b); PR 8 mikrofoni, PR 10 kamera: opettajan nimenomainen lupa |
| **80 Edistymisen vienti/tuonti** (B 374) | 80.1 #1341: kartoitus + PR A (jaettu, yksin: `templates/`, `lang/`, `build.py`, `site.css`, `content/*/tietosuoja.md`); 80.2 QR-siirto PR A:n jälkeen | uusi `ruukkilabra-edistyminen`, `ruukkilabra:tuotu`, `tehty.js` ja `lesson.js` muutos |
| 52 mittausdatan vienti | 52.0 tehty; 52.1 (jaettu, yksin) ja 52.2 (fy3-4 `exp-3`) odottavat | `templates/inquiry.js`, `scripts/inquiry.py`, `lang/` |
| 58 sim-kehityskierros | 58.1 raahausapu `flSimDrag` (`sim-embed.js`, jaettu, Fable), sitten kurssi-PR:t FY1–FY8; **kaikki sim.js-muutokset vanhentavat luvun katselmoinnit** | `sim-embed.js`, `assets/sims/*` |
| 53 sim-auditointi | 53.1 tehty (#1132), 53.2–53.8 (mobiili, `sim_mobile.py`) | `sim-embed.js`, `lang/`, kurssien sim.js |
| 46/61/69 jne. | rutiinit (#1325, #1329, #1331), kuvavaihtoehdot (#1339, #1340), FY9-pankki | `content/*`, `rutiinit/`, `templates/rutiini.js` |
| 65/66 vihkot, Bento 3 | vihkojen kansikuvitus; restyle 1a/1b tehty | `site.css`, `build.py home_tile`, jaettu |
| 81 (CSI?) | mainissa ei jonoriviä; paikalliset haarat `claude/81-0a…0d-csi-*` osoittavat mainin kärkeen (tyhjiä) | – |

Avoimet PR:t (`gh api …/pulls?state=open`, 20 kpl): #1345, #1344, #1343, #1342 (ei-luonnos, B 373–375 `docs/hyvaksynnat.md`), #1341, #1340, #1339, #1338, #1337, #1336, #1335, #1334, #1333, #1331, #1330, #1329, #1326, #1325, #1223.
`docs/hyvaksynnat.md` kohdat B 366 (yölupa: koordinaattori yhdistää, kun CI vihreä + 3 katselmointia), B 357–358, B 372–375 määräävät käytännöt.

### 6.2 Jaettu vs. kurssin oma (CLAUDE.md sääntö 3: jaettu muutos ajetaan yksin ja yhdistetään ensin)
Jaettu lista: `scripts/`, `templates/`, `site/site.css`, `curriculum.json`, `local-courses.json`, `lang/`, `.github/workflows/`, `.claude/`. Lisäksi tuotetut tiedostot, joita muut kurssit käyttävät
(`palautus/`, `docs/figures/catalog.json`).

| CSI-työ | Jaettu? | Perustelu |
|---|---|---|
| Rekisteririvi `local-courses.json` `CSI` | **jaettu** (yksin; pieni) | tiedosto on listassa; säännön 4 poikkeukset eivät kata sitä |
| `jaksot/csi/jakso.json` + `kohteet/` + `kuvat/` + `en/` | kurssin oma | rinnakkain muiden kurssien kanssa (≤ 10 työntekijää, B 341), vain jos rekisteririvi on jo mainissa |
| `content/<kieli>/units/csi-*` + `lessons/units/…` (B-malli) | kurssin oma | vain jos `units.py` hyväksyy uuden kurssikoodin ilman koodimuutosta (FY9 on esimerkki: `translations`); tarkistettava |
| `assets/sims/csi/<nimi>/` (uusi sim) | oma kansio, **mutta** `lang/{fi,en,fi-easy}.json` `sims.*`, `tests/sims/<id>.json` ja mahdollinen `STATIC`-rivi ovat **jaettuja** → yksi pieni "CSI-simulaatiot"-jaettu PR tai `strings.json`-malli (FY14) |
| Uusi lohkotyyppi (esim. `todistelista`, `aikajana`), uusi teema, uusi ikoni | **jaettu**, yksin | `scripts/jaksot.py`, `site.css`, `module_icons.py` |
| CSV-vienti / mittausdatan tuonti kokeisiin | **jaettu** | `inquiry.js`/`inquiry.py` (52.1; 52.1:n jälkeen CSI saa käyttää sitä sellaisenaan) |
| Edistymisen vienti CSI:lle | **jaettu**, riippuu 80.1:stä | `kaikki.js`, `padstore.js`, `tehty.js`, `lang/` |
| Concept cards CSI:lle | **jaettu** todennäköisesti | `kortit/…`, `concept_cards.py` |
| Jakokuva (OG) | **jaettu** jos oma, muuten yleinen | `jakokuva_tsc.py`, `build.py`, `test_share.py` |
| `ci_scope.py`-rivi, uusi CI-testi (`test_csi_*.py`) | **jaettu** | `scripts/ci_scope.py`, `.github/workflows/`; esimerkki 79.1b |
| Tietosuojasivu (mikrofoni, kamera, CSV) | **jaettu** | `content/*/tietosuoja.md` + `build.py` |
| CSI-kuvitukset, kuvat, hero | oma, mutta opettajan hyväksyntä (uusi kuva) | `jaksot/csi/kuvat/` |
Yhteentörmäykset: CSI:n jaetut PR:t eivät saa olla auki samaan aikaan 80.1:n (`templates/`, `lang/`, `build.py`), 52.1:n (`inquiry.js`), 79.1b:n, S3:n (#1326, `jaksot.py`) ja 58.1:n kanssa; jonoon yksi kerrallaan.
Ahjo-työkalut (79) ovat `tyokalut/ahjo/`-kansiossa, joten CSI voi käyttää niiden ajastimia ja ryhmäjakoa linkkeinä, mutta ei koskea niiden tiedostoihin.

## 7. Avoimet kysymykset ja riskit

**Opettajalle / koordinaattorille (päätökset ennen toteutusta):**
1. Malli A (`jaksot/csi/`, ei katselmointeja, ei edistymistä) vai B (kurssiyksiköt: inquiry, tallennus, Ääneenluku, kolme katselmointia)? Vaikuttaa kaikkeen alla. TSC-malli on A; FY9/FY14 B.
2. Kielet: suomi, en, fi-easy? (FY9: kaikki kolme; TSC/FY14: en; `PORTAL_ARCHITECTURE.md`: "new content Finnish first, no new translations until asked".)
3. Koodi ja nimi (`CSI` on rekisterikoodi, ei törmää; "CSI" on tavaramerkkiin viittaava nimi; repo ei sano mitään), opintopisteet ja arviointi: `status: planning` (ei opintopisteitä, `local-courses.json`).
4. Mitkä välineet CSI saa olettaa? Laitelista on "tuleva" (§5); tarvitaan vahvistus: lämpötila-anturit/loggerit, mikroskoopit, spektrometri, kemikaalit/biologinen materiaali, UV, valokuvaus.
5. Tallennetaanko edistymistä (todistelista, tutkintapäiväkirja)? B 355 (TSC): ei tallennusta jaksot-mallissa; B-mallissa tallennus on mukana. Tarvittaessa liittyminen 80.1:n rekisteriin.
6. Onko CSI-tapausten sisältö (rikostapaukset, uhrit, väkivalta) ikärajoiteltu/sopiva 16–19-vuotiaille; "ei tunnistettavia henkilöitä, ei oikeita rikoksia" (B 366 rajaus: ei henkilöitä, ei nimiä); kuvat piirrettyinä (SVG) tai lähteistetyt; ei oikeita DNA-/sormenjälkitietoja.
7. Vaaditaanko biologian ja kemian aineopettajien tiedekatselmointi (tiedetarkastaja on fysiikkaan viritetty: `science-reviewer`, `physics-guardrails.md`)? Kromatografia, DNA ja Beer–Lambert ovat kemia/biologia: repossa ei ole kemian tai biologian tiedeoppaita (**puuttuu**).
8. Aikataulu: kenttä "työjono 81" on varattu CSI:lle? (paikalliset `claude/81-0*`-haarat); rivi on lisättävä jonoon `Varattu:`-merkinnällä ennen aloitusta (sääntö 2).

**Riskit:**
- **Katselmointivelka**: B-malli tuo 3 katselmointia per yksikkö; A-mallissa ei portteja → laatu opettajan lukemisen varassa (`QUALITY.md` aukko 5). 51 sarjan katselmointivelka oli 11/13 ongelmana (kirjoitetaan uutta nopeammin kuin katselmoidaan).
- **Jaetut tiedostot ruuhkautuvat**: 80.1, 52.1, 58.1, 79.1b, S3 ja FY9-jaetut jonossa; CSI:n jaetut muutokset (teema, lohko, `lang/`, `ci_scope.py`) ehtivät vasta niiden jälkeen; B 358 sallii jaetun yhdistämisen mainin jälkeen vain tarkistuksin.
- **Simulaatioiden hash**: jos CSI muuttaa FY1–FY8:n sim.js-tiedostoa (esim. fy4-11), luvun katselmoinnit vanhenevat ja luku poistuu sivustolta varoituksella; kopioi sim omaan kansioon sen sijaan.
- **Kelpoisuus**: kuolinajan ja jarrutusjälkien kaltaiset "tarkat" mallit ovat yksinkertaistuksia (yksi aikavakio, vakioympäristö); "Mallin oletukset" -laatikko vaaditaan; mallin tarkkuus mainittava (`CLAUDE.md` kohta 3, B-sim-auditointi).
- **Autenttisuus**: "ei keksittyä dataa havaintona" (FY10-periaate) vs. simuloitu CSI-aineisto: tiedoston/tilan merkintä "simuloitu" (52-pilotin käytäntö).
- **GA Pro**: CSV-polku on vahvistettu vain yhdellä otsikkomuodolla ja työpöydällä; puhelinreitti epävarma (52 §3 kohta 4).
- **Opettajan hyväksynnät**: uudet kuvat, uusi UI-teksti, uusi sivusto-osa, arviointikehys; "ei lupauksia opintopisteistä tai rahoituksesta" (B 366).
- **Tietoturva/yksityisyys**: mikrofoni/kamera (79) vain paikallisesti; "ei oppilastietojen keräystä, seurantaa, kirjautumista tai lomakkeita" ei kumoudu; kasvojentunnistus ja henkilöyhteys kielletty (79 PR 10).
- **Äänitallenteet/mp3 eivät repossa**: ElevenLabs-tallenteet vain `ruukkilabra-audio`-repossa avainta ei repossa; CSI-tekstien ääni = selaimen/Supertonicin ääni.
- Ei vahvistettu: tarkka `units.py` `KINDS`-lista ja se, hyväksyykö `units.py`/`concept_cards.py` uuden kurssikoodin ilman koodimuutosta (kumpaakaan ei testattu).

## 8. Kymmenen tärkeintä uudelleenkäyttökohdetta

| # | Kohde | Polku | Miksi / arvio |
|---|---|---|---|
| 1 | Jaksopohja ja lohkokirjasto (+ `stages`, `hero`, `taulukko`, `vertailu`, `avattava`, `simulaatio`, `kuva`) | `jaksot/README.md`, `scripts/jaksot.py`, `jaksot/transatlantic/` | kurssi ilman omaa koodia; TSC:n `lessons/lesson-NN.json` ja LESSON_TEMPLATE.md: yhdeksän osiota, ei jaettuja tiedostoja. **mukautettava (valmis jos A)** |
| 2 | Inquiry-rakenne ja kokeet (`predict`, `hide`, `locked`, `vary`, `measure`) | `scripts/inquiry.py`, `templates/inquiry.js`, `docs/inquiry.md` | "ennusta ennen todistetta" = CSI:n todistelogiikka; kurssiyksiköt (B). **valmis** |
| 3 | `defineSimAdapter` + `simState` + `sims.*` -tekstit + `STATIC` + `test_sims.py` | `templates/sim-embed.js`, `lang/fi.json`, `scripts/test_sims.py` | kaikki CSI-simit samaan muottiin; model.js + Node-testi (thermal-insulation, fy4-10). **valmis** |
| 4 | Newtonin jäähtymismalli | `assets/sims/transatlantic/thermal-insulation/model.js`, `tests/models/thermal-insulation.test.js` | kuolinaikamallin pohja. **mukautettava** |
| 5 | Törmäys/jarrutus-simit | `assets/sims/fy4/fy4-10/{model.js,sim.js}`, `fy4-11`, `fy4-12`, `fy4-6` | onnettomuusanalyysi. **valmis/mukautettava** |
| 6 | Optiikka-simit | `assets/sims/fy7/fy7-10…15` (dispersio fy7-11: Cauchy, lasi) | lasinsirut, taitekerroin. **valmis** |
| 7 | Mittausdata ja analyysi: FY10-tutkimukset, TVT-ohjeet, 52-pilotin CSV-muoto, tutkimusraportin 9 osiota | `content/fi/tutkimukset/`, `content/fi/tvt/`, `local-courses.json` `FY10.report`, `docs/audits/2026-12-05-mittausdata-muotokoe/` | tutkintaraportin runko ja datakäytäntö (GA Pro, simuloitu-merkintä). **valmis/mukautettava** |
| 8 | Edistymisen vienti/tuonti (80.1) ja `kaikki.js` | `templates/kaikki.js`, `padstore.js`, #1341 ANALYYSI | jos CSI tallentaa; rekisterimalli, uusi tietoryhmä. **mukautettava (odottaa 80.1:tä)** |
| 9 | Itsearvio rastein, käsitekortit, Yritä ensin | `templates/selfassess.js`, `kortit.js`, `itsearvio/*.json`, `lesson.js` | tuo `csi-`-id:t; **mukautettava** (kortit FY1–FY8-kohtaiset) |
| 10 | Teema ja identiteetti: `kiviruukki`-teema, `--jk-*`, `hero`, jakokuva, `module_icons.py`, Bento 3 -laatta | `templates/site.css` r. 2923, `scripts/jaksot.py`, `scripts/jakokuva_tsc.py`, `assets/shared/module-icons/` | oma ilme ilman rinnakkais-UI:ta. **valmis** (uusi teema = jaettu) |
| (11) | Ahjo-työkalut ja -oppaat: ajastin, sekuntikello, ryhmäjako, onnenpyörä, QR (PR 6), mikrofonimittari (PR 8), Arduino-/CSV-/Python-aloitustiedostot | `tyokalut/ahjo/**` (avoimet PR:t), `jaksot/ahjo/jakso.json` `starters` | tuntisuunnittelu ja datankeruu; linkitä, älä kopioi (`PORTAL_ARCHITECTURE.md`: yksi kanoninen resurssi). **mukautettava (osa vielä PR-vaiheessa)** |

## 9. Lähdeluettelo tärkeimmistä tiedostoista
`CLAUDE.md`, `fysiikkalabra/CLAUDE.md`, `docs/ROADMAP.md`, `docs/QUALITY.md`, `docs/PORTAL_ARCHITECTURE.md`, `jaksot/README.md`, `local-courses.json`, `docs/decisions/oppituntisivun-osat.md`,
`docs/audits/2026-12-10-tsc-kehityslogi/README.md`, `docs/audits/2026-12-10-tsc-lessonit/LESSON_TEMPLATE.md`, `docs/audits/2026-12-10-tsc-oppituntipohja/README.md`, `docs/FY10_PLAN.md`,
`docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md`, `docs/audits/2026-12-05-sim-kehityskierros-{inventaario,suunnitelma}.md`, `docs/tyojono.md`, `docs/hyvaksynnat.md`;
PR #1338 (`…/2026-12-12-ahjo-opettajan-tyokalut/SUUNNITELMA.md`), #1341 (`…/2026-12-12-edistyminen-vienti-tuonti/ANALYYSI.md`), #1342 (B 373–375);
koodi: `templates/sim-embed.js`, `kaikki.js`, `padstore.js`, `selfassess.js`, `inquiry.js`, `site.css`, `scripts/jaksot.py`, `units.py`, `local_courses.py`, `ci_scope.py`, `test_sims.py`.

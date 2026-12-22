# CI:n nopeutus (työjono 83): mittaus ja suunnitelma

Päiväys 2026-12-14. Vain analyysi ja suunnitelma; tämä PR ei muuta koodia, workflow'ta eikä `tyojono.md`:tä. Opettajan tavoite: tavallinen täysi PR-ajo 20–25 min (nyt 44 min; 60–107 min kuormassa/mainissa), pisin job ≤ 15 min, testikattavuus ja katselmoinnit eivät heikkene.

**Mittausaineisto** (`gh api repos/Hellsla/hellsla.github.io/actions/runs/<id>/jobs`, kestot `started_at`→`completed_at`, jonotus `created_at`→`started_at`; arvioidut luvut on merkitty "arvio"):

| ajo-id | mikä | jobeja | seinäaika | runner-min |
|---|---|---|---|---|
| **49283139561** | PR #1427 (`claude/83-6-inquiry-jako`), 2026-12-14 12:11, vanha 4/8-jako, jaettu muutos → selaintarkistukset SMOKE-otoksella | 29 (1 ohitettu) | 44,2 (jobit 42,6) | 532,8 |
| **49324822026** | push `main`, 2026-12-14 15:40, **täysi sivusto** (8 inquiry-osaa, 16 layout-jobia), 40 jobin raja täynnä | 57 | 106,7 | 1594,9 |

`main` on tämän raportin teon aikana 1a52134f; `test_oikotiet` on siinä yhä `checks-10`:ssä (workflow rivi 561), joten 83.7:n vaikutus ei ole mukana luvuissa.

---

## 1. Täyden ajon kriittinen polku (PR-ajo 49283139561)

Jonotus oli PR-ajossa 0–2 s joka jobilla (ei vaikutusta). Pituuden määrää ketju **mode → plan → layout → qa = 2,6 + 10,9 + 26,9 + 2,0 = 42,6 min** (+1,6 min ajon aloitus ja päättyminen = 44). Toiseksi pisin haara: `checks-10` 37,1 min alkaen t=2,6 → päättyy 39,8.

| jobi | alkaa t+ | kesto min | checkout | oma rakennus | testit* | päättyy t+ | huomio |
|---|---|---|---|---|---|---|---|
| mode | 0 | 2,5 | 2,5 | – | 0,1 | 2,6 | koko aika on `fetch-depth: 0` |
| plan | 2,6 | 10,9 | 1,9 | 8,8 (head+base rinnakkain) | 0,1 | 13,6 | **kriittinen**: kaikki selainjobit odottavat sen tulosteita |
| site | 2,6 | 11,7 | 3,2 | 8,1 | 0,2 | 14,3 | rakentaa + arviointisivu + artefakti `site-preview` (282 MB) |
| checks-10 | 2,6 | **37,1** | 3,1 | 21,8 | 11,8 | 39,8 | pisin job; `test_oikotiet` 5,2 min |
| checks-6 | 2,6 | **31,6** | 3,7 | 22,6 | 4,8 | 34,2 | rakennus kestää 22,6 (muilla 13–15): hidas runner/kuorma |
| figure units 0/2 | 2,6 | 28,6 | 2,8 | 11,2 | 14,1 | 31,2 | |
| checks-8 | 2,6 | 27,6 | 2,8 | – | 24,4 | 30,3 | yksi askel (rutiinigeneraattori) |
| checks-11 | 2,6 | 26,5 | 2,8 | – | 23,2 | 29,1 | yksi komento `test_inquiry.py` |
| checks-2 | 2,6 | 26,3 | 2,0 | 14,7 | 8,9 | 28,9 | |
| checks-3 | 2,6 | 26,1 | 2,9 | 13,9 | 8,6 | 28,8 | |
| checks-14 | 2,6 | 25,5 | 2,4 | 14,9 | 5,4 | 28,2 | |
| checks-16 | 2,6 | 25,3 | 2,5 | 13,9 | 8,2 | 27,9 | |
| checks-5 | 2,6 | 21,2 | 3,0 | 14,8 | 2,9 | 23,8 | |
| checks-7 | 2,6 | 20,2 | 2,1 | 13,3 | 4,2 | 22,8 | |
| checks-12 | 2,6 | 19,7 | 2,8 | – | 16,5 | 22,4 | yksi komento `test_tarkka.py` |
| figure units 1/2 | 2,6 | 19,2 | 1,8 | 6,8 | 10,1 | 21,9 | |
| checks-15 | 2,6 | 18,3 | 2,2 | (15,5: kaksi rakennusta) | – | 21,0 | determinismi: kaksi renderöintiä peräkkäin |
| checks-9 | 2,6 | 17,0 | 1,9 | – | 14,5 | 19,6 | |
| checks-4 | 2,6 | 13,4 | 3,0 | – | 9,7 | 16,0 | |
| checks-13 | 2,6 | 13,2 | 2,6 | – | 9,9 | 15,8 | `reviews.py verify` |
| checks-1 | 2,6 | 9,1 | 2,4 | – | 6,0 | 11,7 | |
| layout (kaikki leveydet) | **13,6** | **26,9** | 3,0 | 11,2 | 12,2 | 40,5 | **kriittinen**; odottaa planin |
| sims 0/1 | 13,6 | 16,7 | 2,6 | 7,3 | 6,1 | 30,3 | |
| inquiry 0/3, 1/3, 2/3 | 13,6 | 12,5 / 14,4 / 18,1 | 2,1–2,9 | – | 9,8 / 11,5 / 14,6 | 26,1 / 28,0 / 31,7 | ei omaa rakennusta |
| simtext 0/1 | 13,6 | 11,1 | 2,5 | 7,3 | 0,7 | 24,7 | |
| qa | 40,5 | 2,0 | 1,8 | – | 0,2 | 42,6 | |
| light | – | ohitettu | | | | | |

\*testit = kesto − checkout − rakennus − asennus (setup/pip/post ≈ 0,5 min jobia kohti, yhteensä 16,6 min).

**Runner-minuutit 532,8 min jakautuvat:** checkout **71,4** (13 %; 28 jobia × 2,6 min, koska jokainen ottaa `fetch-depth: 0`: repon pakkaus 1,15 GiB, ja `git`-historiaa tarvitsevat vain osa jobeista), **rakennukset 190,7** (36 %), asennukset 16,6, testit 254,1 (48 %).

**Kuka määrää pituuden:**
1. **plan (10,9 min)** on kriittisellä polulla, koska sharding-ulostulot (`sims`, `layout`, `inquiry`) syntyvät vasta sen lopussa. Sen sisältö on 8,8 min rakennusta (head ja base rinnakkain).
2. **Selainjobien oma rakennus ja checkout:** layoutin 26,9 min on 3,0 checkout + 11,2 rakennus + 12,2 testejä. Rakennus ja checkout ovat 53 % jobista.
3. **Yksittäiset pitkät komennot**, joita ei voi jakaa jobien kesken ilman skriptimuutosta: `test_inquiry.py` 23,2 min (checks-11), rutiinigeneraattorin askel 24,4 (checks-8), `test_tarkka.py` 16,5 (checks-12), `test_rutiini.py` 14,5 (checks-9), `lint_lesson.py --all` 9,7 (checks-4), `reviews.py verify` 9,9 (checks-13). Vain checks-8:n askel koostuu mahdollisesti useasta `&&`-komennosta; sen jako on tarkistettava `test_ci_jobs.py --list`:llä.
4. **Rakennus per job kahdesti** (`--all` + site): 8 checks-jobia 13,3–22,6 min.

### Täyden sivuston ajo (main 49324822026)
57 jobia > 40 yhtäaikaista → **jonotus 125–713 s** kymmenellä jobilla (inquiry 0/8: 539 s, layout 1920 px 1/2: 709 s, inquiry 5/8: 713 s). Pituuden määrää epätasainen jako, ei työn kokonaismäärä:

| ryhmä | jobeja | kestot min | huomio |
|---|---|---|---|
| inquiry | 8 | 82,3 / 82,3 / 56,5 / 48,6 / 45,1 / 43,8 / 43,0 / 38,7 | jako yksiköiden määrän mukaan: 2,1-kertainen hajonta; pisin 82 + 9 min jonoa → qa alkoi vasta t=104,5 |
| layout | 16 (8 leveyttä × 2) | 20,5…74,6; 1440 px 0/2 = 74,6 ja 768 px 1/2 = 66,3, muut 20–33 | sivut jaettu lukumäärällä, ei mitatulla ajalla |
| sims | 8 | 16,1–22,8 | tasainen |
| simtext | 2 | 17,2 / 11,8 | |
| checks + figure | 18 | 8,8–59,3 (checks-2: 59,3!) | kuormassa samat jobit kestivät jopa 2,3× PR-ajon ajan |

Rakennukset 407 min, checkout 145 min 1595 runner-min:stä. Selaintestien oma työ (inquiry ≈ 410 + layout ≈ 350 + sims ≈ 74 + simtext ≈ 9) ≈ **840 runner-min**.

---

## 2. 83.4b: rakenna `site/` ja `preview/` kerran ja jaa

### Nykytila: jobit joilla on oma `build.py`

| jobi | komento | rakennuksen kesto min (PR-ajo) | tarvitsee |
|---|---|---|---|
| checks-2, -3, -5, -6, -7, -10, -14, -16 | `build.py --all && build.py` | 14,7 / 13,9 / 14,8 / 22,6 / 13,3 / 21,8 / 14,9 / 13,9 = **129,9** | preview + site |
| checks-15 | `build.py` ×2 + `diff -rq` | 15,5 | kaksi renderöintiä |
| figure units 0/2, 1/2 | `build.py` | 11,2 + 6,8 = 18,0 | site |
| layout | `build.py` | 11,2 | site |
| sims, simtext | `build.py --all` | 7,3 + 7,3 = 14,6 | preview |
| site | `build.py` (+ arviointisivu + artefakti) | 8,1 | site |
| plan | head + base `build.py` rinnakkain | 8,8 | molemmat renderöinnit (ci_scope vertaa) |
| **yhteensä** | | **≈ 190,7 runner-min** | |
| ei rakenna: checks-1, -4, -8, -9, -11, -12, -13, inquiry (omat work treet) | | | |

### Ehdotettu rakenne
- Kolme rakennusjobia rinnakkain heti `mode`:n jälkeen: **build-site** (HEAD, nykyisen `site`-jobin rakennus + artefakti), **build-preview** (`--all`), **build-base** (base-commit, nykyisen planin taustarakennus). Kukin lataa tuloksen artefaktiksi (retention 1 vrk) ja `sha256sum`-**manifestin** (tiedostolista + tiivisteet) ennen arviointisivun lisäystä.
- **plan** ei rakenna: lataa build-site + build-base, ajaa `ci_scope.py`:n (planin oma askel kesti mitatusti 0,1 min) → plan ≈ 1,2 min (nyt 10,9).
- Kaikki rakennetta tarvitsevat työt (`needs: [build-…]`) lataavat artefaktin ja tarkistavat manifestin (`sha256sum -c`, ≈ 3 s) ennen testejä. Niiden checkoutissa ei tarvita historiaa (ks. §2 riskit) → `fetch-depth: 1`/harva checkout.
- **checks-15 (determinismi) pois työnä, tarkistus säilyy:** plan/`build-site` ottavat saman commitin kaksi renderöintiä eri koneilla (build-site ja ennen: planin head-rakennus, jota ei enää ole). Korvaaja: build-site ja build-preview-jobien yhteiset sivut vertaillaan manifesteista, tai erillinen kevyt "toinen renderöinti" (build-site-b, sama komento, vain manifesti) ja `qa` vertaa manifestit. Näin tarkistus "kaksi renderöintiä samasta commitista ovat samat" ajetaan yhä joka täydellä ajolla, ilman 15,5 min:n työtä ketjussa. Toinen renderöinti on rinnakkainen, ei kriittisellä polulla.

### Säästö (arvio, rakennusaika mitattu; artefaktin siirto mitattu: `site`-artefaktin lataus 11 s)

| mittari | nyt | jälkeen | muutos |
|---|---|---|---|
| rakennusten runner-min | 190,7 | ≈ 3–4 rakennusta ≈ 26–33 | **−160 … −165** |
| artefaktien siirto | – | ≈ 24 latausta × 0,3–0,5 min ≈ +10 | |
| netto runner-min | | | **≈ −150 (−28 %)** |
| kriittinen polku (normaali PR) | mode 2,6 → plan 13,6 | mode 1 → build 9 → plan ≈ 10,7 | **−3 min** |
| jonotus kuormassa | | ≈ −150 runner-min vähemmän kilpailua 40 paikasta | vähentää main-ajojen jonoa |

Pelkkä jaettu rakennus ei lyhennä kriittistä polkua paljon (yksi rakennus ≈ 8–9 min, kuten jokaisen jobin oma ≈ 14 → 8,5 + lataus); se **vapauttaa runner-minuutit ja jonon sekä mahdollistaa jaon ≤ 12 min jobeihin ilman että jokaisella uudella jobilla on 8–14 min rakennus (§4)**. Ilman 83.4b:tä jaon hinta olisi: jokainen lisäjobi +14 min rakennusta.

### Riskit ja suojaus
| riski | suojaus |
|---|---|
| Artefaktin koko: `site` 282 MB (mitattu, `site-preview`/`site`); `preview/`:n koko mittaamaton | PR 1:n ensimmäinen askel mittaa preview-artefaktin; pakkaus; yksi lataus per job ≈ 11–20 s (arvio, `site`-lataus 11 s); main-ajossa ≈ 40 latausta × 0,3 min |
| Determinismi: tuloksen jakaminen oletetaan samaksi kuin oma rakennus | manifesti + `sha256sum -c` jokaisessa kuluttajassa; "kaksi renderöintiä" -vertailu `qa`:ssa (korvaa checks-15:n); jos build ei ole deterministinen, `qa` epäonnistuu kuten nyt |
| Taaksepäin yhteensopivuus: skriptit valitsevat `site` tai `preview` itse (`test_oikotiet.py`: `site/fy9-liike.html` puuttuu → `preview`) | artefaktit puretaan täsmälleen polkuihin `fysiikkalabra/site` ja `fysiikkalabra/preview`; kuluttaja-job epäonnistuu jos manifestin tiedosto puuttuu; `test_oikotiet`-vartija (§3) |
| Tarvitsevatko kuluttajat historiaa? Rakennus lukee "tarkistetun version" historiasta; `reviews.py verify` (checks-13) johtaa katselmoinnit historiasta; `qa` laskee modin diffistä | historia vain: mode, build-*, plan, qa, light, checks-13 (+ `test_ci_*`-jobit); muille `fetch-depth: 1` (mitataan: kaksi jobia ensin) |
| Jobit jotka muokkaavat `site/`:a (`palautus_tasks.py` kirjoittaa `site/tyokalut/arviointi-*.html`) | jokaisella jobilla oma kopio puretusta artefaktista; kirjoitus ei vaikuta muihin |
| Rakennusjobin epäonnistuminen pysäyttää kaiken | nyt sama (plan/site); `qa` vaatii kaikki |

**Testit jotka vartioivat:** `test_ci_jobs.py` laajennetaan: (a) vain build-jobit kutsuvat `build.py`:tä (`ON_PURPOSE` supistuu kolmeen komentoon), (b) jokainen job joka avaa `site/`/`preview/` `needs`-listaa vastaavan build-jobin ja sisältää lataus- ja manifestiaskeleen, (c) jokainen komento ajetaan täsmälleen kerran (nykyinen sääntö), (d) `qa needs` kattaa uudet jobit. `test_ci_parallel.py` ja `ci_parallel.py gate` (jokainen sivu täsmälleen kerran) pysyvät.

### Lisälöytö: checkout (ei opettajan listalla, ei 83.4b:ssä)
Checkout vie **71 runner-min (PR-ajo) ja 145 (main)**: 2–3 min per job. Syy on `fetch-depth: 0` 28 jobilla (pakkaus 1,15 GiB; commit+tree-oliot vain ≈ 1 MB, loppu on blobeja). Ehdotus: (1) kuluttajat `fetch-depth: 1` + harva checkout (scripts/, tarvittavat sisällöt); (2) historiaa tarvitsevat `filter: blob:none`. Säästö arvio 60–120 s per job, **≈ 30–50 runner-min ja −1,5 min jokaisesta ketjusta**; arvio, koska hakujen nopeutta ei ole mitattu: PR A mittaa kolme variantia ennen käyttöönottoa. Ehdotan tälle uutta riviä 83.9 (koordinaattori päättää).

---

## 3. `test_oikotiet.py` voi mennä läpi suorittamatta yhtään testiä

**Kyllä, voi.** `scripts/test_oikotiet.py` (70 riviä):
1. `SITE` = annettu hakemisto, jos se on olemassa, muuten `site` jos `site/fy9-liike.html` on, **muuten `preview`**; mitään ei tarkisteta että hakemisto on olemassa.
2. Silmukka: `for lang in (fi, en, fi-easy): f = SITE/pre/"valmentaja"/"fy9.json"; if not f.is_file(): continue`: puuttuva sivu **ohitetaan hiljaa**.
3. Lopussa `print("all ok" if not fails else ...)`; `sys.exit(1 if fails else 0)`: nolla `expect`-kutsua = `fails == 0` = **"all ok", exit 0**.

Siis jos jaettu artefakti puuttuu tai on vajaa (esim. `preview/` ei ladattu, `valmentaja/fy9.json` ei mukana), testi on vihreä ilman yhtäkään tarkistusta. Sama kuvio toistuu todennäköisesti muissa `ok/FAIL`-tulostavissa skripteissä.

**Ehdotettu vartija (kaksi tasoa):**
- *Skriptin oma:* pakollinen `fy9.json` jokaiselle kolmelle kielelle (puuttuva = `FAIL`, ei `continue`); odotettu yksikkömäärä luetaan toisesta lähteestä kuin testattavasta sivustosta (`curriculum.json`:n FY9-yksiköt + harjoituskoe); lopuksi `expect("every unit tested", tested == expected)` ja `expect("at least N checks ran", ran >= N)` missä `N` = yksiköt × 2 leveyttä × 3 kieltä × 2 (nimet + asettelu); `exit 1` jos `SITE`-hakemisto puuttuu. Tämä on pieni muutos yhteen skriptiin.
- *Yleinen:* `scripts/ci_ran.py MIN -- <komento>` (uusi, ≈ 20 riviä): ajaa komennon, laskee `ok `-alkuiset rivit ja epäonnistuu jos exit ≠ 0 tai `ok`-rivejä < MIN; vähimmäismäärät yhteen tiedostoon (`docs/ci-min-tests.tsv`). `test_ci_jobs.py` varmistaa, että jokainen taulukossa mainittu komento kulkee wrapperin kautta. Otetaan käyttöön ensin selainskripteille (`test_oikotiet`, `test_inquiry`, `test_tarkka`, `test_stagebar`, …), jotka ovat 83.4b:n kuluttajia.
- *Artefaktitaso (83.4b):* manifesti-tarkistus (§2) epäonnistuu ennen testejä, jos sivuja puuttuu.

---

## 4. Shardien tasapainotus

Rajoitteet: ≤ 15 min per job (≈ 2,5 min yleiskulua: checkout, asennus, lataus → testejä ≤ 11–12 min), 40 yhtäaikaista jobia, jokainen komento täsmälleen kerran (`test_ci_jobs.py`). Testien kokonaistyö (ilman checkout/rakennus) **normaalissa PR-ajossa ≈ 238 runner-min**: checks 159 (checks-15 pois) + figure 24 + layout 12 + sims 6 + inquiry 36.

### Normaali PR-ajo (käytännön tavoite 20–25 min)
| nykyinen jobi | testejä min | uusi jako | kesto-arvio (sis. ≈2,5 yleiskulu) | perustelu |
|---|---|---|---|---|
| checks-8 (rutiinigeneraattori, 1 askel 24,4) | 24,4 | 2–3 jobia, jos askel on `&&`-ketju; muuten `--shard i/n` skripteihin | ≈ 13–15 | pisin yksittäinen; **skriptimuutos jos ei jaettavissa** |
| checks-11 (`test_inquiry.py` 23,2) | 23,2 | 2 jobia: `test_inquiry.py --shard i/2` | ≈ 14 | uusi `--shard`-lippu (ci_parallel:n `inquiry` jakaa jo yksiköittäin) |
| checks-12 (`test_tarkka.py` 16,5) | 16,5 | 2 jobia, `--shard` | ≈ 11 | |
| checks-9 (`test_rutiini.py` 14,5) | 14,5 | 2 jobia tai pidetään (16,5 min) | ≈ 10–17 | rajatapaus |
| checks-13 (`reviews.py verify` 9,9) + checks-1 (6,0) | 15,9 | yhdistä yhteen (historiaa tarvitsevat) | ≈ 18 → tai 2 erillistä | yhdistäminen säästää ≈ 2 min yleiskulua, mutta ylittää 15; jätä erilleen |
| checks-4 (lint 9,9) | 9,7 | ennallaan | ≈ 12 | |
| checks-2 + checks-3 (build-kuluttajat) | 8,9 + 8,6 | ennallaan (rakennus poistuu) | ≈ 11 + 11 | rakennus −14 min |
| checks-5, -6, -7 (trial 1–3 / 3) | 2,9 + 4,8 + 4,2 | **yhdistä yhteen** (palautus_tasks joka komennossa) | ≈ 13 | −3 jobia, −5 runner-min yleiskulua |
| checks-10 (oikotiet 5,2 mukana) | 11,8 | ennallaan, `test_oikotiet` vartijan kera | ≈ 14 | rakennus −22 min |
| checks-14 + checks-16 | 5,4 + 8,2 | ennallaan tai yhdistä (13,6) | ≈ 8 + 11 | |
| checks-15 | 15,5 | **poistuu** (manifestivertailu §2); vertailu `qa`:ssa | – | −18 runner-min, ei kriittisellä polulla |
| figure units 0/2 + 1/2 | 14,1 + 10,1 = 24,2 | `--shard i/2` → `i/3` (jo tuettu) | ≈ 10,5 × 3 | rakennus pois (−18) |
| layout (scoped) | 12,2 | planner jakaa leveyksien (8) mukaan 2 jobiin | ≈ 8,5 × 2 | kriittisellä polulla; **tärkein** |
| sims, simtext, inquiry 3 osaa | 6,1 / 0,7 / 36 | inquiry: 3 osaa pidetään (14,6 pisin → 4 osaa) | ≈ 9 / 4 / 4 × 11 | |

**Uusi normaali-ajo: ≈ 30–32 jobia** (nyt 29), pisin job ≈ 14–15 min.

**Arvio uudesta kriittisestä polusta:** mode 1,0 + build 9,0 (rinnakkain 3 jobia) + plan 1,2 + selainjobi (lataus 0,5 + yleiskulu 1,5 + layout/sims/inquiry ≈ 8–11) + qa 1,5 ≈ **22–24 min**; jobit joilla ei ole rakennusta (checks-1, -4, -8, -9, -11, -12, -13 jaettuna) alkavat t=1 ja päättyvät ≈ t=15. Runner-min ≈ **330–385** (nyt 533, −28…−38 %, lisäjobien yleiskulu mukana).

### Täyden sivuston ajo (main/yö/jaettu muutos)
Selaintestien työ ≈ 840 runner-min (§1). 40 yhtäaikaista × 12 min = 480 runner-min per "kierros" → täysi ajo ei mahdu 20–25 min **ilman lisää rinnakkaisuutta**; realistinen arvio paremmilla jaoilla: rakennus 10 + 840/≈30 vapaata paikkaa ≈ 28 + checks ≈ 38–45 min (nyt 62–107). Painotettu jako: `ci_parallel.py` jakaa sivut **mitatun keston** mukaan (aikataulukko `docs/ci-timings.json`, päivitetään yöajon raportista; ensimmäinen versio tästä raportista: inquiry 8 osaa 39–82 min, layout 1440 px osat 74,6 / 32,9 → LPT-jako tasaa ne ≈ 40–45 min:n työtä per jobi; `gate` (jokainen sivu täsmälleen kerran) pysyy ennallaan, koska jako ei muuta testattavaa joukkoa). Jos pisin job halutaan ≤ 15 min kaikissa ajoissa, täyden ajon jobeja tarvitaan ≈ 70–85 (> 40 paikkaa): se vaatii runnerien lisäyksen (§7).

**Kattavuus:** jokainen komento ja jokainen sivu ajetaan täsmälleen kerran (`test_ci_jobs.py`, `ci_parallel.py gate`); jaossa ei poisteta tarkistuksia; checks-15:n tarkistus säilyy manifestivertailuna.

---

## 5. Mainin täyden ajon ohitus (83.8, B 431) ja yöajo

**Havainto, joka vaatii opettajan tarkennuksen.** B 431:n perustelu ("mainin täysi ajo toistaisi saman testin") pätee vain jos PR:n ajo testasi **koko sivuston**. Nykyisin jaetun muutoksen **PR-ajo testaa vain SMOKE-otoksen** (12 sivua; `ci_scope.py` rivi 80: "shared: SMOKE on a pull request, full on main"), ja juuri siksi main ajaa koko sivuston (B 415). PR-ajon "täysi" tarkoittaa jobijoukkoa (`mode=full`), ei sivujoukkoa. Jos main-ajo ohitetaan PR:n SMOKE-ajon perusteella, testikattavuus **pienenee** vastoin tavoitetta. Vaihtoehdot:
- **X (suositus):** jaetun muutoksen PR:n täysi ajo testaa kokonaan sivuston, kun PR merkitään valmiiksi (`pages=full`, kuten main nyt). Kustannus siirtyy PR:ään (koko ajo 40–50 min), mutta main-ajo (1 595 runner-min) ohitetaan: **nettotyö sama tai pienempi, `main` ei punaisena yhdistämisen jälkeen**.
- **Y:** ohitus vain, kun PR:lle on ajettu manuaalinen täysi ajo (`workflow_dispatch`) samalle puulle. Käsityötä.
- **Z:** ei ohitusta (B 415 pysyy). Säästö 0.

### Ehdotettu toteutus (X)
1. **PR-ajon tallenne.** `qa`-job (vain jos kaikki muut onnistuivat ja `pages=full`) lataa artefaktin `tested` (retention 14 vrk): `{ "tree": "<HEAD^{tree}>", "pages": "full", "mode": "full", "run_id": … }`, missä `HEAD` on se merge-commit jonka ajo testasi.
2. **Main-ajon `mode`-job** laskee `reuse`: löytää `gh api repos/{repo}/commits/{sha}/pulls`:lla PR:n, hakee sen viimeisimmän **onnistuneen** täyden `fysiikkalabra-ci`-ajon, lataa `tested`-artefaktin (`download-artifact` `run-id`, kuten deploy tekee) ja vertaa: `tested.tree == git rev-parse HEAD^{tree}` (**puun** yhtäsuuruus: toimii squash/merge/rebase-yhdistämiselle ja kattaa ehdon "main ei ole edennyt sen jälkeen"; yhtäsuuri puu = täsmälleen testattu sisältö) ja `pages == full`.
3. **Ohitus:** jos `reuse`, main-ajo ajaa vain `mode`, **build-site** (artefakti `site`, jonka deploy lataa), arviointisivu, `qa`. Selain- ja checks-jobit saavat `if: needs.mode.outputs.reuse != 'true'`. `qa` hyväksyy "skipped" **vain** kun `reuse=true` ja se on laskettu uudelleen `qa`:ssa itsessään (kuten `mode` nyt). Yöajo (`schedule`) ja `workflow_dispatch` eivät koskaan aseta `reuse`:a.
4. **Vartijatesti:** `test_ci_scope.py`/`test_ci_jobs.py`: (a) `reuse` vaatii tree-yhtäsuuruuden ja `pages=full`, (b) `schedule`/`workflow_dispatch` → `reuse=false`, (c) `qa` ei hyväksy skipped-jobeja ilman `reuse`:a, (d) `site`-artefaktin lataus säilyy ohitusajossa.

### Deploy-ketjun riskit (`ruukkilabra-deploy.yml`: `workflow_run` + conclusion success + artefakti `site`)
| riski | ratkaisu |
|---|---|
| deploy tarvitsee main-ajon `site`-artefaktin, ohitusajo ei saa jättää sitä tekemättä | ohitusajo ajaa build-siten ja lataa `site`:n; deployn `fresh`-tarkistus ja `conclusion==success` ennallaan |
| PR:n `tested`-artefakti vanhentunut (14 vrk) tai hakua ei löydy | `reuse=false` → täysi ajo kuten nyt (turvallinen oletus) |
| API-virhe/`pulls` palauttaa useita PR:iä | `reuse=false` |
| PR:n täysi ajo punaisesta uudelleenajosta vihreäksi (`rerun`) | tallenne luodaan vain onnistuneen ajon `qa`:ssa; viimeisin yritys ratkaisee |
| rakennus ei ole bitti-identtinen (kellonaika yms.) | tree-vertailu koskee lähdepuuta, ei rakennetta; julkaistava sivusto rakennetaan joka tapauksessa uudelleen mainissa |
| virheellinen ohitus tuottaa punaisen `main`:n huomaamatta | yöajo 01:30 UTC ajaa kaiken; säännön 6 päivitys (`/CLAUDE.md`, `docs/QUALITY.md`) |

**Säästö:** täysi main-ajo 62–107 min / 1 595 runner-min → ≈ 12 min / ≈ 40 runner-min per jaettu muutos (**≈ −50…−95 min**, ≈ −1 550 runner-min), ja 40 paikan jonotus helpottuu muille.

---

## 6. Toteutusjärjestys (jaetut PR:t yksi kerrallaan; kaikki koskevat `.github/workflows/fysiikkalabra-ci.yml`:ää, ellei toisin sanota)

| # | PR | koskee | arvioitu säästö | huomio |
|---|---|---|---|---|
| 0 | 87.1 (#1431) ja 83.7 (B 426, `test_oikotiet` pois `checks-10`:stä; sisällytä §3:n skriptivartija) | workflow, `scripts/test_ci_jobs.py`, `scripts/test_oikotiet.py` | kriittinen haara −5…−6 min (checks-10 37 → ≈ 31) | jo hyväksytty; vartija kuuluu tähän |
| 1 | **A: checkout-mittaus** (kolme varianttia kahdella jobilla) ja `fetch-depth: 1` kuluttajille | workflow | 30–50 runner-min, −1,5 min/jobi (arvio) | mittaus ensin; ei kattavuusmuutosta; uusi rivi 83.9 |
| 2 | **B: 83.4b jaettu rakennus** + manifestit + checks-15 → manifestivertailu | workflow, `test_ci_jobs.py` | −150 runner-min, plan 10,9 → ≈ 1,2 (kriittinen −3 min) | **tarvitsee opettajan luvan** |
| 3 | **C: `--shard`-liput** `test_inquiry.py`, `test_tarkka.py`, `test_rutiini.py`, (rutiini*.py) | vain `scripts/` + testit | mahdollistaa jaon | jaettu (scripts/), yksin; ei workflow'ta |
| 4 | **D: jako + aikataulukko**: checks-jobien uusi jako, layout 2 shardia, `ci_parallel.py` mitattu-kesto-LPT | workflow, `scripts/ci_parallel.py`, `test_ci_jobs.py`, `test_ci_parallel.py` | normaali ajo 44 → ≈ 22–24 min; täysi ajo 106 → ≈ 40–45 | **tarvitsee opettajan luvan** |
| 5 | **E: 83.8 ohitus** (X) | workflow, `scripts/ci_scope.py`, `/CLAUDE.md` s. 6, `docs/QUALITY.md`, testit | ≈ −50…−95 min / jaettu muutos | **vaatii päätöksen X/Y/Z** (§5) |
| 6 | (valinnainen) 83.5 rakennuksen välimuisti | `scripts/build.py`, workflow | 8,5 → ≈ 3–4 min rakennusta kun muutos pieni (arvio) | ei suositella ennen B:n mittausta (ks. §7) |

Perustelu järjestykselle: A ja B ensin, koska jokainen jako (D) lisää jobeja ja ilman jaettua rakennusta jokainen lisäjobi maksaisi 8–14 min rakennusta; C ennen D:tä, koska D tarvitsee `--shard`-liput; E vasta kun B/D on vakaa, koska se kuluttaa samaa workflow-tiedostoa ja luottaa uuteen `qa`:han.

---

## 7. Päätökset joita tarvitaan opettajalta

1. **83.4b (jaettu rakennus)**: hyväksytäänkö? B 417 jätti sen erikseen; ehdotus §2 (säästö ≈ −150 runner-min, plan 10,9 → 1,2 min). Riskit: artefaktin koko 282 MB × ≈ 24 latausta; determinismivertailu siirtyy `qa`:han.
2. **Shardien tasapainotus ja `--shard`-liput (PR C + D)**: hyväksytäänkö skriptimuutokset (`test_inquiry.py`, `test_tarkka.py`, `test_rutiini.py`) ja mitattu-kesto-jako? Kattavuus: ei muutu (jokainen komento/sivu täsmälleen kerran).
3. **83.5 (rakennuksen välimuisti)**: ehdotus **ei vielä**: 83.4b jättää 3 rakennusta ajoa kohti; välimuisti säästäisi ≈ 3–5 min kriittisestä polusta (arvio) mutta lisää determinismiriskin (kylmä = lämmin -testi tarvitaan). Päätetään 83.4b:n mittauksen jälkeen.
4. **83.8 (B 431) tarkennus**: ohitus vain jos PR-ajo testasi koko sivuston (vaihtoehto X) vai ei lainkaan (Z)? Nykyinen PR-ajo testaa SMOKE-otoksen (§5).
5. **Checkoutin keventäminen** (uusi rivi 83.9): lupa mitata ja ottaa `fetch-depth: 1`/harva checkout kuluttajille.
6. **Runnerit GitHub-tasolla:** repo on **julkinen** ja käyttäjätunnuksen (Hellsla, tyyppi User) omistama, joten GitHub-hosted-runnerien minuutit eivät maksa; rajana on **yhtäaikaisten jobien määrä tilin tason mukaan**. Havaittu raja 40 vastaa GitHubin dokumentoimaa Pro-tasoa (Free 20, Pro 40, Team 60, Enterprise 500; luvut muistista, tarkista Settings → Billing and plans). Tilin tasoa, runner-ryhmiä tai isompien (4-core) runnerien käyttöä **en pystynyt lukemaan** (Actions-runnerit/käyttäjärajapinta estetty tästä ympäristöstä). Isommat runnerit ovat maksullisia ja vaativat Team/Enterprise Cloud -tilin: 4 ytimen runner voisi lähes puolittaa selaintestit, jotka nyt ajavat kaksi sivua rinnakkain kahdella ytimellä. Päätös: onko lisämaksu hyväksyttävä vai riittääkö ohjelmallinen jako (tämä suunnitelma)?

**Jos vain §2, §4 ja §5 tehdään:** normaali PR-ajo ≈ 22–24 min (tavoite 20–25 ✓), pisin job ≈ 14–15 min (✓ normaalissa ajossa), täysi sivusto 40–45 min (tavoite vaatii isommat runnerit tai lisää paikkoja), jaetun muutoksen main-ajo ≈ 12 min.

## Liite: mittausmenetelmä ja puutteet
- Kestot: `jobs[].steps[]` `started_at`/`completed_at`; "testit" = job − checkout − rakennus − asennus/post; jonotus = `started_at − created_at`.
- PR-ajo 49283139561 oli jaetun muutoksen SMOKE-ajo (1 shard/ryhmä); sen layout/sims/inquiry-ajat edustavat normaalia PR-ajoa, eivät täyttä sivustoa. Main-ajo 49324822026 edustaa täyttä sivustoa 40 paikan rajassa.
- Ei mitattu: preview-artefaktin koko, shallow/blobless-checkoutin nopeus, `checks-8`:n askelrakenne `&&`-komentoina; `ci_scope.py`:n SMOKE-riviluku on luettu lähdekoodista (rivi 80, 103).
- Ei muutettu mitään muuta kuin tämä tiedosto; `tyojono.md`:ssä ei Varattu-riviä. B 432 ja B 434 eivät ole `hyvaksynnat.md`:ssä (rivejä 426 ja 431 on); B 415, 417, 421, 426, 431 luettu.

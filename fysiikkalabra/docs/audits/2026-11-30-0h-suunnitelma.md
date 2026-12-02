# Työjono 0h: generoidut tiedostot CI:lle — suunnitelma

Tila: **odottaa opettajan päätöksiä (osa 8).** Tämä PR on vain suunnitelma, ei koodia, skriptejä eikä sääntötiedostoja; toteutus omina PR:inään vasta hyväksynnän jälkeen (osa 7).
Laatija: worker-istunto, 2026-11-30. Malli: `2026-11-17-0g-site-suunnitelma.md` (osa 9). Mittaukset ovat `origin/main`ista dd0ef725 ja GitHubin REST-rajapinnasta.

## 0. Nykytila

Kolme committoitua generoitua tiedostoryhmää:

| Tiedosto | Koko | Generoi | Syöte |
|---|---|---|---|
| `docs/figures/catalog.json` | 889 kt, 1 292 riviä (yksi kuva per rivi, 1 141 kuvaa, 144 lukua) | `figcat.py build` | jokaisen kurssin `figures.py`, `meta.json`, tekstit ja tehtävät (`used_in`, `slice`-tiiviste, `languages`) |
| `docs/assessment/FY1…FY8.md` | 8 kpl | `assessment.py <KURSSI>` | kurssin lukujen `inquiry.json`, tehtävät, `exit-ticket.json` |
| `docs/coverage/FY1…FY8.md` | 8 kpl, yht. 45 kt (molemmat ryhmät) | `coverage.py <KURSSI>` | kurssin aktiviteetit, Sovella-tehtävät, `competencies.json`, voimakuvio-suunnitelma |

Kaikki ovat deterministisiä (ei aikaa, ei gitiä; `test_figcat.py` tarkistaa kahden rakennuksen samat tavut). Rakennusaika mitattuna: katalogi ~20 s (pääosa kuluu `_lang_status`- ja `owner`-kutsuihin), assessment ja coverage kumpikin alle 1 s kaikille kursseille.

Miksi ne ovat ristiriitalähde: jokainen kuvaa, lukua tai tehtävää muuttava PR muuttaa niitä; kun toinen PR on yhdistetty, haaran kopio on vanha. Katalogissa muutos on yksi rivi (+1/−1 mitatuissa PR:issä), joten git-konflikti syntyy vain, jos kaksi PR:ää koskee samaa tai viereistä kuvariviä.

## 1. Mitkä skriptit ja testit lukevat tai kirjoittavat tiedostoja ja milloin (grep)

**`docs/figures/catalog.json`**

| Kohde | Lukee/kirjoittaa | Milloin |
|---|---|---|
| `figcat.py build` | kirjoittaa (`CATALOG.write_text`) | käsin; `round.py` vaihe 1 (`generate`, rivi 104) jokaisessa kierroksessa |
| `figcat.py build --check` | lukee, vertaa | CI checks-1, vaihe "the figure catalog is current…" (`fysiikkalabra-ci.yml` r. 139–140) |
| `figcat.load()` | lukee; **jos tiedostoa ei ole, rakentaa muistiin** (r. 378–379), ei kirjoita | `figcat.py find` / `show` / `list` (tekijän haku), `review_packet.py` r. 242 (kuvat, joita tehtävät näyttävät; `figures_for_writers` r. 256–265) |
| `test_figcat.py` | kopioi `docs/` väliaikaiseen puuhun, ajaa `build --check`, `build` kahdesti, lukee (r. 31–33, 78) | CI checks-1, sama vaihe |
| `docs/illustration-audit/build.py` r. 19 | **lukee tiedoston suoraan** (`json.loads(... catalog.json)`) | käsin (kuva-audit); ainoa suora lukija `figcat`in ulkopuolella |
| `reviews.py`, `ci_scope.py`, `ci_parallel.py`, `check_lesson.py`, `build.py`, `lint_lesson.py`, `inquiry.py`, `practice.py`, `figures.py` | **eivät lue katalogia**; käyttävät `figcat`in funktioita (`refs_in`, `code_rel`, `slice_of`, `render`, `module`, `owner`, `check_refs`, `figure_html`), jotka lukevat `figures.py`-lähteitä | — |

**`docs/assessment/<KURSSI>.md`**

| Kohde | Lukee/kirjoittaa | Milloin |
|---|---|---|
| `assessment.py <K>` | kirjoittaa | käsin; `round.py` vaihe 1 kurssia kohti |
| `assessment.py --all --check` | lukee, vertaa | CI checks-1 (r. 141–142) |
| `review_packet.py` r. 425–426 | **ei lue tiedostoa**; kutsuu `assessment.chapter(folder)` ja upottaa tuloksen pakettiin | paketin rakennus |

**`docs/coverage/<KURSSI>.md`**

| Kohde | Lukee/kirjoittaa | Milloin |
|---|---|---|
| `coverage.py <K>` | kirjoittaa | käsin; `round.py` vaihe 1 |
| `coverage.py --all --check` | lukee, vertaa; **lisäksi `fbd_missing`**: epäonnistuu, jos suunniteltu voimakuvio-taito puuttuu tehtävistä | CI checks-1 (r. 143–144) |
| `/practice`, `/exam`, katselmoijien muistiinpanot | luovat viittauksia (`pedagogy.md`: "docs/coverage/FY5.md is not in the packet") | tiedostoa ei ole paketissa; kukaan skripti ei lue sitä |

Muut mainitsijat ovat dokumentteja: `CLAUDE.md` r. 88, 91, 93; `README.md` r. 308–313; `NOTES.md` r. 420, 465; `docs/QUALITY.md` r. 10; `docs/hyvaksynnat.md` A3 ("regenerated files (`figures/catalog.json`, `palautus_tasks`)"); `round.py`:n docstring ja `GENERATED`-lista (r. 8–9, 30, 50, 97–109); `test_round.py` ei mainitse tiedostoja (tarkistettu grepillä, mutta ajettava PR:ssä). Kaksi muuta seurattua generoitua aluetta, **`palautus/`** ja `docs/clipped-formulas/`, eivät kuulu tähän (ks. kysymys 4).

## 2. Generoiko CI ne, ja miten vastaavuus tarkistetaan

Nyt CI generoi ne jo (`--check` rakentaa tekstin ja vertaa committoituun) — se on täsmälleen "tuore rakennus = committoitu" -tarkistus, kuten `site/` ennen 0g:tä. Tavoite: tarkistus poistuu, koska committoitua kopiota ei ole; CI rakentaa tiedostot joka ajossa ja varmistaa, että rakennus onnistuu ja on deterministinen.

Korvaavat tarkistukset (checks-1, samassa kohdassa kuin nykyiset vaiheet):

1. **Ei seurattuja generoituja tiedostoja:** `git ls-files fysiikkalabra/docs/figures/catalog.json fysiikkalabra/docs/assessment fysiikkalabra/docs/coverage` on tyhjä (kuten 0g:n "No tracked site/"; virheilmoitus nimeää migraatioskriptin).
2. **Katalogi rakentuu ja on deterministinen:** `figcat.py build` kahdesti, tavut samat (nyt vain `test_figcat.py` testaa tämän; sen "the committed catalog is a fresh build" -testi muuttuu muotoon "build onnistuu").
3. **`assessment.py --all` ja `coverage.py --all` onnistuvat ja `coverage.py`:n `fbd`-portti pysyy:** `--check` korvataan tilalla `--gate` (generoi muistiin, ei vertaa tiedostoon, epäonnistuu virheestä tai `MISSING`-rivistä). **Tämä on ainoa tarkistus, jolla on muuta sisältöä kuin ajantasaisuus; sitä ei saa pudottaa.**
4. **Tehtävien kuviviitteet** (`"figure": "<id>"`) tarkistaa jo `lint_lesson.py`/`inquiry.py`/`practice.py` lähteistä (`figcat.check_refs`), eivät katalogista; ei muutosta.
5. **Luettavuus:** artefakti `generated-docs` (`catalog.json`, `assessment/`, `coverage/`; 14 pv, kuten `site-preview`), jotta opettaja ja katselmoijat näkevät raportit ilman paikallista ajoa. Koko mitataan PR 1:ssä (odotus < 1 Mt).

## 3. Mitä tekijät ja katselmoijat tarvitsevat paikallisesti

- **Tekijän haku:** `python scripts/figcat.py find <sanat>` ja `show <id>`. `load()` rakentaa nyt muistiin, jos tiedostoa ei ole, mutta ei tallenna: jokainen `find` maksaisi ~20 s. Suunnitelma: `load()` kirjoittaa rakennuksen git-ignoroituun `docs/figures/catalog.json`-polkuun (sama polku, jotta dokumentit ja skriptit eivät muutu; kirjoitus tmp + rename) ja rakentaa uudelleen, kun yksikään syöte (`lessons/**/figures.py`, `content/**/meta.json`, tehtävä- ja tekstitiedostot) on välimuistia uudempi (`os.stat`, alle sekunti). Tuore checkout rakentaa kerran (~20 s). Virheellinen vanha välimuisti on `find`-haulle suurin riski (osa 8, riskit), siksi mtime-tarkistus eikä "vain jos puuttuu".
- **Katselmoijat:** eivät lue tiedostoja itse; `review_packet.py` upottaa kuvaukset (`figcat.load()`) ja assessment-tulokset (`assessment.chapter()`) pakettiin. Ensimmäinen paketti tuoreessa checkoutissa maksaa ~20 s kerran. Ei muutosta paketin sisältöön, jos rakennus on sama (testataan: paketti ennen/jälkeen sama).
- **`round.py`:** vaihe 1 ("generated files CI compares… commit them") muuttuu: `figcat.py build` kuuluu vaiheeseen vain välimuistin tuoreuttamiseksi; `assessment.py`/`coverage.py` ajetaan `--gate`-tilassa (virheen ja `MISSING`-rivin ilmoitus), ei kirjoiteta seurattuun polkuun. `changed_generated`-"commit them"-rivi poistuu (`round.py` r. 97–109, `GENERATED` r. 50). Tekijä ei enää committoi näitä; PR:n diff pienenee.
- **`docs/illustration-audit/build.py`:** vaihdetaan `figcat.load()`-kutsuun (yksi rivi).
- **Opettajan ja katselmoijien luku GitHubissa:** `docs/coverage/` ja `docs/assessment/` eivät enää näy repossa; korvaa `generated-docs`-artefakti (kysymys 2).

## 4. Vaikutus `ci_scope.py`:hin ja `reviews`-tiivisteeseen

- **`ci_scope.py`:** sääntö `docs/(?!visual-baseline\.tsv$).+` kuuluu `NOTHING`-luokkaan (r. 73), eli nämä tiedostot eivät jo nyt nimeä yhtään sivua; niiden poistuminen ei muuta skooppia. Skooppiin vaikuttaa vain toteutus-PR itse (se koskee `scripts/`-, `.github/workflows/`-tiedostoja: jaettu muutos, täysi ajo, yksin ja ensin, kuten 0g). Uutta `ci_scope.py`-riviä ei tarvita; `docs/figures/catalog.json` jää `NOTHING`in alle, vaikka se olisi välimuistina.
- **`reviews.py`-tiiviste:** sisältötiiviste kattaa luvun tiedostot, simulaatiokansion, kuvat ja simulaatiotestit; `docs/` ei kuulu siihen, eikä `reviews.py` lue katalogia (grep: `catalog` esiintyy vain kommenteissa r. 1264, 1283, 1319). `slice`-tiivisteet katalogissa ovat katalogin omia eivätkä syötteitä katselmoinneille (`reviews.py` laskee oman koodinsa `figcat.slice_of`illa lähteestä). `reviews.py impact` listaa `docs/`-muutokset tiedostoryhmään "tooling, templates, config or docs: no review" (r. 2324). Siis **tiedostojen poisto ei vanhenna yhtään katselmointia**, eikä `verify` muutu. Todennetaan toteutus-PR:ssä: `reviews.py verify` ennen ja jälkeen sama tulos, ja `reviews.py impact origin/main` listaa vain tooling.
- **Ei muutosta:** `ci_scope.py`:n SMOKE, `test_ci_parallel.py`, `ci_parallel.py` plan.

## 5. Siirtymä avoimille haaroille

Samalla mallilla kuin 0g PR 3 (`scripts/site_migrate.sh`): kun PR 2 on mainissa, haara, joka muutti jotain kolmesta tiedostosta (nyt avoimista PR:istä **#937: `docs/coverage/FY2.md`**; muut seitsemän avointa PR:ää eivät koske niihin), kohtaa modify/delete-konfliktin. Haara, joka ei koskenut niihin, yhdistää mainin ilman konfliktia (poisto tulee sellaisenaan).

Yksi komento (uusi `scripts/generated_migrate.sh`, PR 2:ssa): `git fetch -q origin main; git merge origin/main || true; git rm -rq --cached --ignore-unmatch fysiikkalabra/docs/figures/catalog.json fysiikkalabra/docs/assessment fysiikkalabra/docs/coverage; git commit` — hyväksytään poisto, haaran omat muutokset näihin heitetään pois (ne generoidaan uudelleen; ne eivät kuulu sisältötiivisteeseen, joten ei uutta katselmointia). Skripti tarkistaa, ettei muita konflikteja jää. Työkansioon jäävät tiedostot ovat nyt git-ignoroituja välimuistia; `figcat.py build` tai `find` päivittää ne.
Ikkuna: koordinaattori ilmoittaa, kuten 0g PR 3:ssa; ennen sitä yhdistetään mahdollisimman monta avointa PR:ää. Koska nyt vain yksi avoin PR on mukana, ikkuna on pieni.

## 6. Mittaus: viimeiset 50 yhdistettyä PR:ää (`gh api`, `git diff-tree --cc`)

Aineisto: 50 viimeksi yhdistettyä PR:ää, #888…#946 (yhdistetty 2026-11-27…11-30); vertailuksi edelliset 50, #786…#841 (11-22…11-24). Muuttuneet tiedostot: `pulls/{n}/files`. Konfliktit: PR:ien 94 haarassa olevaa mainin yhdistyskommittia (37 PR:ssä 50:stä; keskimäärin 1,9 / PR), joista `git diff-tree --cc` näyttää tiedostot, joissa yhdistyksen tulos poikkeaa kaikista vanhemmista, eli käsin ratkaistut konfliktit.

| Mittari | catalog.json | assessment | coverage |
|---|---|---|---|
| PR:ää, jotka muuttivat tiedostoa, viimeiset 50 (#888–#946) | **4** (#893, #899, #900, #904; 8 %) | 0 | 0 |
| sama, edelliset 50 (#786–#841) | 1 (#816) | 0 | 0 |
| mainin yhdistyskommitteja haaroissa, jotka toivat mainista muutoksen tiedostoon (94:stä) | **7** (6 PR:ssä: #890, #895, #896, #898, #899, #903) | 0 | 0 |
| **käsin ratkaistu konflikti** (`--cc`) | **1** (#899, 7acb71f8) | 0 | 0 |
| mainin first-parent-yhdistyksiä, jotka koskivat tiedostoa, 10.11. alkaen (yhteensä 448) | 56 | 23 | 29 |
| sama 24.11. alkaen (yhteensä 90) | 4 | — (viimeksi 19.11.) | — (viimeksi 19.11.) |
| avoimia PR:ää nyt, jotka muuttavat tiedostoa | 0 | 0 | 1 (#937) |

Tulkinta, rehellisesti: **ongelma on pienentynyt 0g:n jälkeen.** Viimeisten 50 PR:n aikana yksi kolmesta tiedostosta (katalogi) on aiheuttanut yhden käsin ratkaistun konfliktin ja seitsemän "main toi muutoksen" -tilannetta; assessment ja coverage eivät yhtään. Syy: viime viikkojen työ on ollut työkalu-, korjaus- ja käyttöliittymätyötä, ei uusia lukuja; 10.–19.11. (lukujen ja tehtäväpankin vaihe) tiedostot muuttuivat lähes joka päivä (assessment+coverage 28 kommittia 15.–19.11., katalogi 56 yhdistyksessä). Kun sisältötyö (FY9, tehtävät, uudet luvut) jatkuu, paine palaa. Lisäksi katalogi on 889 kt:n tiedosto, jonka rivit ovat 1–2 kt:n mittaisia: jokainen konflikti on silmin lukukelvoton, ja sen korjaus (`figcat.py build`) vie ~20 s sekä uuden CI-ajon.
Rajoitus: `--cc` näkee vain konfliktit, jotka on ratkaistu yhdistyskommitissa; jos tekijä rebasoi tai ratkaisi ristiriidan muuten, se ei näy. Luvut ovat siis alarajoja.

## 7. PR-jako ja riskit

Kaikki jaettuja tiedostoja (`scripts/`, `.github/workflows/`, `.claude/`, ohjeet) → yksi kerrallaan, yksin, yhdistetään ennen sisältö-PR:iä (juuren `CLAUDE.md` sääntö 3; täysi `ci_scope`-ajo).

- **PR 1 (varjo, ei käytösmuutosta):** `figcat.load()` kirjoittaa välimuistiin ja uudistuu mtimen mukaan; `--gate`-tila `assessment.py`:lle ja `coverage.py`:lle (`--check` pysyy); `illustration-audit/build.py` → `figcat.load()`; `test_figcat.py` testaa lisäksi välimuistin (puuttuu → rakentuu; vanhentuu → uudistuu; kaksi rinnakkaista kirjoitusta); CI lisää determinismi- ja `--gate`-vaiheet **nykyisten `--check`-vaiheiden rinnalle** sekä `generated-docs`-artefaktin; mitataan artefaktin koko ja rakennusaika CI:ssä. Ei vaikuta mihinkään; ero vanhaan nolla.
- **PR 2 (kytkentä + poisto):** `git rm --cached` kolmelle ryhmälle ja `.gitignore` (vain `docs/figures/catalog.json`, `docs/assessment/`, `docs/coverage/`; **`docs/figures/fy9-tunnistus/` pysyy seurattuna**, 86 tiedostoa); CI: `--check`-vaiheet pois, "ei seurattuja"-vaihe sisään; `round.py` vaihe 1 ja `test_round.py`; `scripts/generated_migrate.sh`; ohjeet (`fysiikkalabra/CLAUDE.md` r. 88, 91, 93; README, NOTES, `QUALITY.md`, `hyvaksynnat.md` A3). Tämä on se hetki, jolloin avoimet PR:t kohtaavat modify/delete-konfliktin (osa 5). Opettaja ei ole paikalla 2.12. asti → PR 2 aikaisintaan sen jälkeen, ja koordinaattori ilmoittaa ikkunan.
- **PR 3 (mittaus, voi yhdistää PR 2:een):** sama mittaus 50 PR:stä kuin osa 6 sekä rakennus- ja CI-aika; raportti `tyojono-loki.md`:hen; jonosta pois.

| Riski | Torjunta |
|---|---|
| Vanha välimuisti harhauttaa `find`-hakua | mtime-tarkistus kaikille syötteille; `find --refresh`; testi |
| Rinnakkaiset prosessit kirjoittavat välimuistia | kirjoitus tmp + `os.replace`; sama sisältö, joten viimeinen voittaa |
| `fbd`-portti katoaa `--check`in mukana | `--gate` säilyttää `fbd_missing`; testi, että puuttuva taito epäonnistuu |
| `test_figcat.py` kopioi vanhan välimuistin väliaikaiseen puuhun ja ohittaa rakennuksen | testi poistaa kopion `catalog.json`in ennen rakennusta |
| Katselmoijien/opettajan luku GitHubissa katoaa | `generated-docs`-artefakti; vaihtoehto kysymyksessä 2 |
| Joku skripti lukee tiedoston suoraan | grep: vain `illustration-audit/build.py`; CI:n tarkistusvaihe: ei `catalog.json`-luvuntaa `figcat`in ulkopuolella (grep-testi PR 1:ssä) |
| Koordinaattorin ja työntekijöiden vanhat ohjeet ("commit them") | ohjepäivitys PR 2:ssa; `round.py` ei enää sano niin |
| Hyöty on mitattuna pieni nyt | PR 1 on riskitön ja palautuva; PR 2 tehdään vasta, kun opettaja on päättänyt (kysymys 1) |

## 8. Avoimet kysymykset opettajalle (suositus ensin)

1. **Laajuus.**
   - **A (suositus):** kaikki kolme ryhmää pois repo­sta ja CI generoi ne. Katalogi on mitattu ristiriitalähde ja suurin diff-melu (889 kt); assessment/coverage eivät ole viime aikoina konfliktoineet, mutta tekevät niin, kun lukutyö palaa (28 kommittia viidessä päivässä 15.–19.11.), ja työ on sama kuin yhdelle.
   - B: vain katalogi pois; assessment ja coverage jäävät seuratuiksi ja `round.py` päivittää ne.
   - C: ei tehdä mitään; yhdistyksen konflikti ratkaistaan komennolla `figcat.py build` (dokumentoidaan ohjeeseen) ja 0h poistetaan jonosta. Halvin; mitattu luku (1 konflikti / 50 PR:ää) tukee tätä, mutta 889 kt:n diffit jäävät.
2. **Raporttien luettavuus, jos A.**
   - **A1 (suositus):** `generated-docs`-artefakti CI:stä (14 pv), kuten `site-preview`.
   - A2: assessment ja coverage jäävät seuratuiksi (= vaihtoehto B), jos luet niitä GitHubissa.
3. **Ajoitus.**
   - **A (suositus):** PR 1 heti (riskitön, ei käytösmuutosta), PR 2 koordinaattorin ilmoittamassa ikkunassa 2.12. jälkeen, kun avoimia PR:iä on vähän.
   - B: PR 1 ja PR 2 yhtä aikaa 2.12. jälkeen.
4. **Muut seuratut generoidut tiedostot** (`palautus/` `palautus_tasks.py`:llä, `docs/clipped-formulas/`, `docs/physics-phrases-known/`).
   - **A (suositus):** ei mukaan; ne eivät ole mitattuja konfliktilähteitä tässä aineistossa (ei tutkittu tämän suunnitelman puitteissa), ja ne voi ottaa omaksi kohdakseen, jos konflikteja ilmenee.
   - B: tutkitaan ja otetaan samaan 0h-jonoon.

Päätökset kirjataan tähän (osa 9), kun opettaja on vastannut.

## 9. Opettajan päätökset

Ei vielä. (Opettaja on poissa 2.12. asti; koordinaattori välittää päätökset.)

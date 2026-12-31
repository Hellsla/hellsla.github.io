# Työjono 124: CI:n `plan`-työn nopeutus (2026-12-30)

## Mittaus

`plan` rakentaa pään ja vertailukohdan sivuston rinnakkain samalla koneella. Muut vaiheet vievät yhteensä 2–3 minuuttia.

| Mitä | Aika CI:ssä |
|---|---|
| yksi `build.py` yksinään (yöajo, `build-site-b`, `build-preview`) | 18–34 min |
| kaksi rinnakkain (`plan`, 17 viimeisintä vertailuajoa) | 28–56 min |

Myös vain `docs/`-tiedostoja muuttava pull request rakentaa molemmat (ajo 52794511456: head 2852 s, base 2841 s).

Profiili (py-spy, yksi rakennus istunnossa, 2237 s):

| Osuus | Kohta |
|---|---|
| 54 % | opettajan oppituntikalvot (`oppituntikalvot.write`), josta **43,6 % `kalvot_parit.terms()`** |
| 41 % | sivut (`build_language`, neljä kieltä) |
| 5 % | muu |

## Juurisyy ja korjaukset

1. `terms()` luki avainsanatiedoston ja käänsi sen 655 termin säännölliset lausekkeet jokaisen **lihavoidun** sanan kohdalla. Pythonin `re`-välimuistiin mahtuu 512 lauseketta, joten ne käännettiin joka kerta uudelleen. Koottu taulukko pidetään nyt muistissa, avaimena tiedoston sisältö.
2. `figcat.owner()` listasi kaikki oppituntikansiot joka kutsulla (noin 11 % jäljelle jääneestä ajasta). `reviews.py verify` käytti jo välimuistia `OWNER_CACHE`; rakennus käyttää nyt samaa. Puu ei muutu rakennuksen aikana.

Yhtään testiä tai tarkistusta ei poistettu eikä muutettu. Työnkulku on ennallaan.

## Todistus, että tulos on sama

Sama commit ja sama `SOURCE_DATE_EPOCH=1798700000`, `diff -rq` koko sivustolle (3352 tiedostoa):

| Rakennus istunnossa | Aika | Ero alkuperäiseen |
|---|---|---|
| ennen (py-spyn kanssa) | 2237 s | – |
| korjaus 1 (py-spyn kanssa) | 776 s | ei yhtään tiedostoa, sama loki |
| korjaukset 1 ja 2 | 706 s | ei yhtään tiedostoa, samat lokirivit |

CI:n ajat mitataan tämän pull requestin täydestä ajosta. Vertailukohta rakennetaan `main`in koodilla, joten tämän PR:n `plan` hidastuu vielä; nopeutus näkyy kokonaan vasta yhdistämisen jälkeen.

## Mitä ei tehty ja miksi

- **Pää ja vertailukohta eri koneille:** säästäisi rinnakkaisajon hidastuksen, mutta lisää toisen koneen haun, asennuksen, latauksen ja siirron. Päätetään CI:n uusien aikojen perusteella.
- **Vertailukohdan valmis rakennus uudelleen käytettynä:** `main`-ajon artefakti säilyy yhden päivän, ja ajo on usein vielä jonossa, kun pull request tarvitsee vertailukohdan. Rakennus riippuu myös commit-historiasta, joten avaimen olisi oltava commit eikä puu.
- **`build.py`:n rinnakkaistus (kielet tai kalvot omiin prosesseihin):** kielten rakennus kerää tuloksia yhteisiin listoihin, joten muutos olisi iso, ja `plan` ajaa jo kaksi prosessia neljällä ytimellä.

## EHDOTUS (ei toteutettu): vain dokumentteja muuttava pull request ei rakenna sivustoa

Koordinaattori kysyy tästä opettajalta.

**Nyt:** tilassa `docs` ajetaan `mode`, `light`, `plan` ja `site`. `plan` rakentaa sivuston kahdesti, vaikka yksikään sivu ei voi muuttua.

**Ehdotus:** tilassa `docs` `plan` ei rakenna (selaintesteille tyhjä sivulista, kuten nytkin) ja `site` ohitetaan. `qa` (`ci_reuse.py verdict`) vaatii silloin `mode`- ja `light`-työt. Tilan määritelmä (`DOCS_ONLY`, `scripts/ci_scope.py`) ei muutu.

**Mitä jäisi pois:** `check_drafted.py`, `check_site_removals.py` ja kahden rakennuksen vertailu. Kaikki vertaavat kahta rakennusta, joiden lähteet ovat tällöin samat. "No tracked site/" ja "no tracked generated files" ajetaan jo `light`-työssä. Lisäksi jäisi pois `site-preview`-artefakti, joka olisi sama kuin `main`in sivusto.

**Mikä `docs/`-tiedosto vaikuttaa mihin** (`build.py`:n tuomat moduulit ja CI:n skriptit, haku koodista):

Sivuihin (näitä muuttava pull request ei ole tilassa `docs`, koska pääte ei ole Markdown, kuva tai HTML):

- `docs/painos/2027/korjaukset.tsv` (korjaussivu)
- `docs/*/kaavanimet.tsv`, `docs/fy9/mafy-tunnukset.tsv` (kaavojen nimet ja merkinnät)
- `docs/visual-baseline.tsv`, `presentation-only.tsv`, `teacher-text.tsv`, `teacher-figures.tsv` (mitkä luvut julkaistaan)
- `docs/figures/catalog.json` (generoitu, ei seurannassa)

Tarkistuksiin, ei sivuihin, muut kuin Markdown (eivät ole tilassa `docs`):

- `answers-shown-known.tsv`, `split-equations-known.tsv`, `physics-phrases-known/*.tsv`, `internal-marks-known/`, `site-removals.tsv`, `ci-min-tests.tsv`
- kansiot `clipped-formulas/`, `painos/`, `lops2019/`, `figures/`, `assessment/`, `coverage/` (rajattu `DOCS_ONLY`n ulkopuolelle)

Markdown, jota tarkistukset tai paketit lukevat (tilassa `docs`; jo nyt niitä lukevat raskaat testit ohitetaan):

- `physics-guardrails.md`, `chemistry-guardrails.md`, `force-diagrams.md`, `exercise-bank/*.md`, `EDITORIAL_QUALITY_STANDARD.md` (`review_packet.py`, `concepts.py`)
- `exam-guidelines.md` (`practice.py`n koepaketti)
- `docs/*.md` (`ci_env.py check`, Playwright-versio; ajetaan `light`-työssä)

Muut `docs/`-Markdownit, kuvat ja HTML-tiedostot eivät vaikuta sivuihin eivätkä tarkistuksiin.

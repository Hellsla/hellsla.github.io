# KE1: Sovella itsenäisesti ja Esimerkkikoe (ehdotus, työjono 125.4 ja 125.5)

Tämä kansio on ehdotus. Se ei muuta sisältöä, skriptejä, pohjia, käännöksiä eikä työjonoa. Opettaja hyväksyy tekstit ennen kuin mitään julkaistaan.

| Tiedosto | Sisältö |
|---|---|
| `sovella.md` | 8 soveltavaa tehtävää, yksi kutakin lukua kohti: tehtävät, ratkaisut, rastit, turvallisuusvirkkeet |
| `koe.md` | Esimerkkikoe (toisessa commitissa) |
| `laskut.py` | Laskee luonnosten luvut |
| `tarkista.py` | Tarkistaa rastien muodon ja pistesummat |

## Miten FY1 ja FY4 tekevät nämä

**Tiedostot.** `content/fi/<KURSSI>/sovella/` ja `…/koe/` (`tasks.json`, `solutions.md`, `review/` kolmella raportilla) sekä `lessons/<KURSSI>/sovella/` ja `…/koe/` (`answers.py` laskee jokaisen vastauksen, `figures.py` piirtää ratkaisujen kuvaajat). Rakenne: README, `scripts/practice.py`, `/practice`, `/exam`, `docs/exam-guidelines.md`.

**Tehtävät.** Jokaisessa tehtävässä on tilanne, aineisto (teksti, taulukko, kuva; `source` = `example`, jos keksitty) ja kohdat (`calc`, `word`, `graph`, `choice`, `own`) pisteineen. FY1:n Sovella-sivulla on kolme tehtävää (kaksi soveltavaa ja oman tutkimusraportin arviointi), FY4:llä kolme soveltavaa.

**Koe.** Osa 1: 10 monivalintaa (20 p, FY4:ssä sama rakenne kurssin ohjeen mukaan), Osa 2: neljä 15 p tehtävää, joista valitaan kaksi, Osa 3: kaksi 20 p tehtävää, joista valitaan yksi. Enintään 70 p, 120 min (`sections`, `max_points`, `minutes`).

**Arviointi (rubriikit).** Jokainen rasti on yksi näkyvä teko (”Laskin …”), 1 piste (`rasti: true`). Yhteisiä kriteerejä voi viitata avaimella (`competencies.json`). Monivalinnan sivu pisteyttää itse, ja jokaisessa kohdassa on yksi `Perustelu`.

**Kertauslinkit.** Tehtävän `links` yhdistää taidon lukuun: jos taito saa enintään puolet pisteistä, sivu näyttää linkin. Kokeen monivalinnassa väärän vastauksen jälkeen näkyy kertausluku (`scripts/koe_kertaus.json`).

**Sivu.** `build.py` tekee sivut `<KURSSI>-sovella.html` ja `<KURSSI>-koe.html`, kun kolme katselmointia on PASS. Kurssisivu, lukunavigointi (viimeinen luku → koe → Haastetehtävät) ja etusivun luvut päivittyvät itsestään.

**Testit.** `practice.py check` (CI), `test_practice.py`, `test_rasti.py`, `test_koe_kertaus.py`, `check_layout.py` ja `check_solutions.py`.

## Mitä kemian sivut tarvitsevat

Luettu koodista, ei kokeiltu:

1. `practice.py` käy läpi vain fysiikan kurssit (`courses.codes()`): `courses_with()` ja `exams()` eivät löydä KE-kansioita, ja `check()` hylkää `links`- ja `skills`-viittaukset `ke1-*`-lukuihin.
2. `build.py` kirjoittaa nämä sivut juureen. Kemian sivut kuuluvat kansioon `site/ke/` (kuten luvut, `kemia.write_lesson`). Moduulisivun (`kemia.py`) linkit, lukunavigointi ja ”tulossa”-huomautukset tarvitsevat saman.
3. Sivun pohja tarvitsee mhchemin, ja KaTeX-tarkistuksen pitää kattaa `content/*/KE1/sovella` ja `koe`.
4. `ci_scope.py`: uudet polut ja sivutunnukset.
5. `scripts/koe_kertaus.json`: rivit `ke1-k1`.
6. Katselmoinnit: fysiikan `science-reviewer`in tilalle `chemistry-reviewer` (`practice.py packet`, `reviews.py`), ja paketissa `docs/chemistry-guardrails.md`.
7. `docs/exam-guidelines.md` on kirjoitettu fysiikalle. Kemia tarvitsee oman kappaleen tai yleisen version.
8. Käännökset (`en`, `fi-easy`) kuten fysiikassa.

Nämä ovat jaettuja tiedostoja (sääntö 3): ne tehdään omassa PR:ssään yksinään ennen sisältöä.

## Mikä riippuu palautus- eli arviointiaineistosta

- **Ei riipu:** sivut, ratkaisut, rastit ja opiskelijan itsearvio. FY:n Sovella- ja koesivuilla ei ole palautuspainiketta, eikä opettajan arviointisivulla (`palautus_tasks.py`) ole niiden tehtäviä. Siellä ovat lukujen tehtävät ja tavoitteet.
- **Riippuu:** jos opettaja haluaa kemian arviointiaineiston. KE-luvuissa on jo palautuspainike (121.10), mutta `palautus_tasks.py` lukee vain `fy*`-sivut ja `palautukset.json`:ssa on vain fysiikan ryhmät. Saako kemia arviointiaineiston, on opettajan avoin päätös. Tämä ehdotus ei oleta sitä.

## Poikkeamat ja avoimet kysymykset

1. **Laajuus.** `/practice` sanoo, että tehtäviä on niin paljon kuin moduuli tarvitsee, 12–20 p, ei oletusarvoisesti useaa. Toimeksiannon mukaan luonnoksessa on 8 tehtävää (12–13 p, yhteensä noin 98 p). Haluatko kaikki kahdeksan vai karsitun joukon?
2. **Oman tutkimuksen arviointi** (FY1:n kolmas tehtävä) ei ole KE1:ssä mukana. Lisätäänkö?
3. **Moolimassojen taulukkoarvot.** MAOL:n kemian taulukko ei ole repossa. Käytössä ovat lukujen arvot sekä $M(\ce{Li}) = 6{,}94\,\text{g/mol}$, joka on vahvistettava taulukosta.
4. **CLP-sanamuodot** tehtävässä 1 ovat Työterveyslaitoksen sivulta [CLP-merkinnät](https://ova.ttl.fi/varoitusmerkit-clp) (H314 ja P280 ovat samat kuin luvun 1 etiketissä). Sivu luettiin hakutyökalulla, joten kirjoitusasu kannattaa verrata sivuun. EUR-Lexin asetustekstiä ei saatu auki. Etiketti on keksitty.
5. **Turvallisuusvirkkeet** T1–T10 (`sovella.md`) ja kokeen K-virkkeet (`koe.md`) hyväksytään yksitellen.

**Monivalintojen palaute (koe.md):** tehtävänanto pyytää palautteen jokaiselle vaihtoehdolle. FY-kokeissa monivalinnalla on vain yksi *Perustelu*, ja `scripts/practice.py` tuntee vaihtoehdoista vain tekstin ja oikean numeron. Vaihtoehtokohtainen palaute vaatii siis uuden kentän ja sen näyttämisen jaettuihin skripteihin (sama PR kuin muut ke-sivujen muutokset). Opettaja voi myös päättää, että pelkkä *Perustelu* riittää, kuten fysiikassa.

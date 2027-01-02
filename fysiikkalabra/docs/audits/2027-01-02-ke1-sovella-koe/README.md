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

**Monivalintojen palaute (koe.md):** kuten FY-kokeissa, jokaisella monivalinnalla on yksi *Perustelu*. Vaihtoehtokohtaista palautetta ei ole eikä uutta kenttää tarvita.

**Kuvaluonnokset (`kuvat/`):** Sovellan tehtävien 1, 6 ja 7 kuvat SVG:nä ja PNG-esikatseluina; `kuvat/figures.py` piirtää ne `scripts/figlib.py`:llä. Opettaja ei ole hyväksynyt niitä.

## Opettajalle näytettävät muutokset (hyväksytyn 9230ee901:n jälkeen)

1. **Uusi teksti:** kokeen monivalintatehtävään (ke1-k1) lisätty ”Yleisiä virheitä”, koska `practice.py check` vaatii sen: ”Eri koe-eläinlajien tai antotapojen $\text{LD50}$-arvoja verrataan keskenään. Alkuaine päätellään elektronien lukumäärästä. Laimentamatonta ja laimennettua liuosta pidetään yhtä väkevinä, kun tilavuus on sama.”
2. **Muutettu hyväksynnän jälkeen:** kokeen tehtävän 2 yleinen virhe ”Tilavuutta ei muunneta litraa vastaavaksi.” on nyt ”Suolan massaa ei lasketa litraa kohti.”
3. **Turvallisuusvirke, englanti (T10 = K3):** ”At school the evaporation is done …” on nyt ”The evaporation is done at school according to the teacher's instructions, and safety goggles are worn throughout the work.”
4. **Turvalauseke P310, englanti:** ”Immediately call a POISON CENTER/doctor.” Sanamuotoa ei ole tarkistettu CLP-asetuksesta: legislation.gov.uk vastasi virheellä 503.
5. **Pois jätetty:** monivalintojen ”(luku N)” -merkinnät; kertausluku tulee `koe_kertaus.json`:sta.
6. **Kuva:** tehtävän 5 kuvaajan aika-akseli on arvon −1 kohdalla, jotta vaakasuora käyrä ei peity akselin alle.

## Sivujen kuvat ja rivitys 360 px:llä (2027-01-02)

Sivujen kuvat toimitettiin opettajalle commitissa e950f70be; ne poistettiin haarasta, jotta ne eivät jää mainin historiaan (yhdistäminen squashina).

Hyväksytyn tekstin jälkeiset muutokset, joilla sivut mahtuvat 360 px:n näytölle (`check_layout.py` läpäisee 360 ja 390 px):
- Laskurivit on katkaistu useammalle riville; merkit, luvut ja yksiköt ovat samat.
- Koe 3 a, vastaus: "$M(\ce{NaHCO3}) = …$" → "Ruokasoodan moolimassa on …" (en "The molar mass of baking soda is …").
- Koe 5, en: "(in the concentrate)" → "(concentrate)".
- Sovella 1, etiketin lainaus: kappalejako ja rivinvaihtokohdat; sanamuoto ennallaan.
- Sovella 6, kuva: neljän kappaleen paikkaa siirretty.

Huomio: vastauslaatikko kehystää vain virkkeen ensimmäisen kaavan (esim. koe 7 a, "NaCl" erillään); tämä on yhteisen sivupohjan käytös, jota tässä PR:ssä ei muutettu.

P310: en.wikipedia.org/wiki/GHS_precautionary_statements (oldid 1341404479, YK:n GHS) antaa muodon "Immediately call a POISON CENTER or doctor/physician." ja merkitsee lauseen vanhentuneeksi; CLP-asetuksen liitettä IV (legislation.gov.uk) ei saatu auki (HTTP 503), joten sivun muoto "POISON CENTER/doctor" on siitä yhä tarkistamatta.

## Visuaalisen tarkastuksen korjaukset (hyväksytyn tekstin jälkeen)
- Sovella 8 a ja d, en: vastaus alkaa sanoilla ("You need …", "Add …"), koska kaavalla alkava virke hajosi sivulla kahtia.
- Koe 7 a: vastaus "NaCl:ssa on … CaCl₂:ssa …" → "Natriumkloridissa on … kalsiumkloridissa …" (fi-easy samoin, en "in sodium chloride … in calcium chloride"), ja koe 5 b: vastaus alkaa "Konsentraatio on …" (en "The concentration is …"); sama syy.
- Sovella 3, fi-easy: "on saanut lisää protonin" → "on saanut yhden protonin lisää".
- Koe 7 d, arviointikohdat: "Kirjoitin etiketin / käyttöturvallisuustiedotteen" → "Mainitsin …" (en "I wrote" → "I named").
- Sovella 8 d: tarkistuksen jako "7,16 : 39,8" on murtolausekkeena, ja x:n kaava on omalla rivillään.

Yhteisen sivupohjan huomio (ei muutettu tässä PR:ssä): järkevyysaskeleen laatikko puuttuu englanninkielisiltä sivuilta, koska `templates/site.css` valitsee vain `data-step=järkevyys`, kun englannin avain on `reasonableness` (`scripts/mathlayout.py` `steps_html`).
- Koe 7 d, kysymys: "…tarkistaa aineen vaarat ja suojautumisen?" → "…vaarat ja tarvittavat suojaimet?" (B 1192; fi-easy samoin, en "…the protective equipment needed?").
- Sovella 8 d, tarkistus: "ja niiden suhde 7,16/39,8 on noin 0,180" (murtolauseke pysyy virkkeessä).


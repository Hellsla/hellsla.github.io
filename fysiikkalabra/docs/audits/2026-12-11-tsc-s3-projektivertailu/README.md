# 75.S3 TSC-3: Mission Projects, vertailu ja suodatus ilman JS:ää (2026-12-11)

Jaettu muutos (`scripts/jaksot.py`, `templates/site.css`, `templates/projektit.js`, `scripts/build.py`, `.github/workflows/`), ajetaan yksin. PR #1289.

## Mitä muuttui
1. **Kortin valinnainen kuva** (jaettu `kortit`-komponentti): kortilla voi olla `"image": {"file", "alt"}` (SVG tai rasteri kuten `kuva`-lohkossa). Kuva on kortin yläosassa; validointi tarkistaa tiedoston ja tekstivaihtoehdon. Kaikilla 12 projektikortilla on nyt oma kuvansa; erilliset `kuva`-lohkot korttien alla poistuivat (alt-tekstit siirtyivät kortteihin).
2. **Suodatin ilman JS:ää**: uusi lohko `projektit`. Radiopainikkeet (Kaikki + A–D) ja CSS `:has()` piilottavat muut kategoriat; oletus "kaikki". Linkki projektiin tai kategoriaan (pikavalikko, taulukko) näyttää kohteen aina (`:target`). Selain ilman `:has()`-tukea näyttää kaiken eikä suodatinta. Näppäimistö: nuolinäppäimet radioryhmässä, näkyvä kohdistus, painikkeet ≥ 44 px.
3. **JS-parannus** (`projektit.js`): kertoo "Showing n of 12 projects" (`role="status"`) ja asettaa suodattimen takaisin "kaikki"-tilaan, kun linkki avaa piilotetun kategorian kortin. Ei tallennusta, ei seurantaa.
4. **Vertailutaulukko** (suljettu `details`): rivi per kortti, sarakkeet projekti · kategoria · tutkimuskysymys. Rivit johdetaan korttien omasta datasta (otsikko, kategoria, tekstin ensimmäinen virke), joten mitään ei kirjoiteta kahdesti. Suodatin piilottaa myös rivit. Puhelimella rivi on lohko (ei sivuttaisvieritystä).
5. **Ei keksittyjä tietoja**: jakson datassa ei ole projektikohtaista kestoa, vaikeutta/panosta eikä tulosta, joten niitä ei ole taulukossa. Jos opettaja haluaa nämä sarakkeet, tiedot tulevat ensin korttien dataan opettajalta (koordinaattorille).
6. **Testit**: `scripts/test_tsc_projects.py` (checks-1; 12 korttia/4 kategoriaa, kuvat, taulukko = kortit, radiot, ei tallennusta, ei keksittyjä sarakkeita) ja `scripts/check_tsc_projects.py` (checks-2; selain, 360/390/768/1280/1440 px, JS päällä ja ilman: ei sivuttaisvieritystä, chipit ≥ 40 px, kukin kategoria näyttää 3 korttia ja 3 riviä, kuvat korttien sisällä, linkki piilotettuun projektiin näyttää sen).

## Kuvat
`filter-all-390.png`, `filter-all-1280.png`, `filter-b-390.png` (B valittu, taulukko auki), `filter-b-1280.png`.

## Huomiot
- Kuvien sisältö ja korttitekstit ovat 75.C2:n (#1277) hyväksymiä; uutta tekstiä on vain suodattimen nimikkeet (Show projects of, All twelve, A · Moon and Mars …, The twelve projects in one table, Showing n of 12 projects): uusi käyttöliittymäteksti, opettajan hyväksyttäväksi (yleislinja 2026-11-14).
- Habitaattikuva (A1:n taustakuva) kuuluu kategoriaan A ja piiloutuu sen mukana.

## Katselmoinnit (2026-12-11)
Visuaalinen: PASS (ei esteitä; `review-visual.md`). Pedagoginen: PASS (ei esteitä; `review-pedagogy.md`). Tiedekatselmointia ei ajettu uudelleen: korttien tekstit ja kuvat ovat 75.C2:n (#1277) tiedetarkistamat; uutta on vain suodattimen otsikkoteksti.
Korjattu: tyhjä tilarivi piiloon ilman JS:ää (`:empty`). Ei tehty (opettajan päätettäväksi): "Show projects of" → "Show projects from" (käyttöliittymäteksti); kesto/vaikeus-sarake (ei dataa); B2:n ensimmäinen virke on kehotus, ei kysymys (tekstin muutos kuuluu sisältö-PR:ään); neljä navigointiapua korttien yläpuolella (pikavalikon A–D ja chipit osin päällekkäin).

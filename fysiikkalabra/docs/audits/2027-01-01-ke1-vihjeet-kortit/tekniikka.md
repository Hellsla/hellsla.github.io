# KE1: virhevihjeet ja käsitekortit, tekniset muutokset (2027-01-01)

Tässä vaiheessa jaettuja tiedostoja ei ole muutettu.

## Virhevihjeet

| Työ | Tiedostot | Jaettu? | Koko |
|---|---|---|---|
| Vihjeet tehtävien `mistakes`-kenttään | `content/{fi,en,fi-easy}/KE1/ke1-7` ja `ke1-8`, `exercises/exercises.json` | ei | Pieni: 117 kohtaa kieltä kohti |
| Tehtäväsarjojen uudet katselmoinnit | `exercises/review/` (ke1-7, ke1-8). `mistakes` on `reviews.py`:n luokka `experiment`: tiede ja pedagogiikka täysinä, visuaalinen muutosten osalta | ei | Keskikokoinen |
| Vain jos vihje halutaan vasta toisella yrityksellä | `templates/inquiry.js` ja testi | kyllä | Pieni |

Nykyinen moottori (`virhe_saannot.py`) jätetään ennalleen: se ei osaa moolimassan, prosentin eikä yksikön virheitä, ja se hyväksyy vain `fy`-tunnukset.

## Käsitekortit

| Työ | Tiedostot | Jaettu? | Koko |
|---|---|---|---|
| Kortit | `kortit/ke1.json`, `kortit/en/ke1.json` | ei | 58 korttia kieltä kohti |
| Tarkistus hyväksyy kemian moduulin: nyt `concept_cards.errors()` hylkää `KE1`:n, ja build pysähtyy | `scripts/concept_cards.py` (`modules`, `errors`, `stats`: `courses.entry` ja kemian luvut) | kyllä | Pieni |
| Lukusivut `ke/`-kansiossa: korttien sovelluslinkki osoittaisi osoitteeseen `ke/kasitteet.html`, jota ei ole | `scripts/concept_cards.py` tai `scripts/kemia.py` | kyllä | Pieni |
| Kertauspakka-ruutu KE1-moduulisivulle (`kemia.py` kirjoittaa sivun itse) | `scripts/kemia.py` | kyllä | Pieni |
| Käsitetakomo: kemian moduuli valikossa tai oma `ke/kasitteet.html` (opettajan päätös; ks. suunnitelma alla); nimet haetaan nyt vain fysiikan `curriculum`-tiedosta; KaTeXiin mhchem, jos korteissa käytetään `\ce`-merkintää | `scripts/build.py`, `templates/kortit.js` | kyllä | Pieni (rinnalle) tai keskikokoinen (oma sivu) |
| Testit | `scripts/test_kemia.py`, korttien testit | kyllä | Pieni |

Järjestys: ensin yksi yksin ajettava PR jaettuihin tiedostoihin, sitten kortit (suomi, sitten englanti). Nykyisissä korttiehdotuksissa ei ole `\ce`-merkintää.

Tarkistamatta: korttien alleviivaus luvun tekstissä (`mark_first`) kemian sanoilla; tämä nähdään vasta esikatselussa.

## Suunnitelma: jaettu PR korteille (vain paperilla, ei toteutettu)

Lähtöoletus (koordinaattorin suositus opettajalle, ei vielä hyväksytty): kemialle oma sivu `ke/kasitteet.html`. Fysiikan `kasitteet.html` pysyy ennallaan.

1. `scripts/concept_cards.py`
   - `modules()` palauttaa edelleen vain fysiikan moduulit; uusi `chemistry_modules()` palauttaa kemian moduulit, joilla on korttitiedosto.
   - `errors()` ja `stats()` hyväksyvät kemian moduulin: `courses.entry(code)` ja sen luvut `courses.codes()`- ja `curriculum()`-haun sijaan.
   - Lukusivun ja moduulisivun korttidataan kemian sovellussivun osoite niin, että linkki toimii `ke/`-kansiossa (`kasitteet.html` samassa kansiossa).
   - `app_page_body()` saa moduuliluettelon parametrina; kemian sivulla korttitiedostojen polut ovat `../kortit/…`.
2. `scripts/kemia.py`
   - Kirjoittaa `ke/kasitteet.html`-sivun (mhchem mukana kuten muilla kemian sivuilla), kun korttitiedosto on olemassa, ja lisää sen `_own()`-joukkoon ja palautettaviin tiedostoihin.
   - KE-moduulisivulle Kertauspakka-ruutu (`concept_cards.module_section`).
3. `scripts/build.py`: tarkistetaan, että lukusivujen käsiteosio toimii `ke/`-kansiossa ja että fysiikan sovellussivu ei saa kemian moduuleja; muutoksia vain tarpeen mukaan.
4. `templates/kortit.js`: tarkistetaan suhteelliset polut `ke/`-sivulla (korttien kuvat, Takaisin-linkit); muutoksia vain tarpeen mukaan.
5. `scripts/ci_scope.py`: rivi sivulle `site/(<kieli>/)ke/kasitteet.html`, jos nykyinen sääntö ei kata sitä.
6. Testit: `scripts/test_kemia.py` (sivu syntyy, linkit toimivat, fysiikan sivu ei muutu) ja `concept_cards.py check` kemian korteille. Pienellä kokeilutiedostolla testataan ennen varsinaisia kortteja.

Koko: pieni tai keskikokoinen, yksi PR, ajetaan yksin ja yhdistetään ennen kortteja.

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
| Kortit | `kortit/ke1.json`, `kortit/en/ke1.json` | ei | 60 korttia kieltä kohti |
| Tarkistus hyväksyy kemian moduulin: nyt `concept_cards.errors()` hylkää `KE1`:n, ja build pysähtyy | `scripts/concept_cards.py` (`modules`, `errors`, `stats`: `courses.entry` ja kemian luvut) | kyllä | Pieni |
| Lukusivut `ke/`-kansiossa: korttien sovelluslinkki osoittaisi osoitteeseen `ke/kasitteet.html`, jota ei ole | `scripts/concept_cards.py` tai `scripts/kemia.py` | kyllä | Pieni |
| Kertauspakka-ruutu KE1-moduulisivulle (`kemia.py` kirjoittaa sivun itse) | `scripts/kemia.py` | kyllä | Pieni |
| Käsitetakomo: kemian moduuli valikossa tai oma `ke/kasitteet.html` (opettajan päätös); nimet haetaan nyt vain fysiikan `curriculum`-tiedosta; KaTeXiin mhchem, jos korteissa käytetään `\ce`-merkintää | `scripts/build.py`, `templates/kortit.js` | kyllä | Pieni (rinnalle) tai keskikokoinen (oma sivu) |
| Testit | `scripts/test_kemia.py`, korttien testit | kyllä | Pieni |

Järjestys: ensin yksi yksin ajettava PR jaettuihin tiedostoihin, sitten kortit (suomi, sitten englanti). Nykyisissä korttiehdotuksissa ei ole `\ce`-merkintää.

Tarkistamatta: korttien alleviivaus luvun tekstissä (`mark_first`) kemian sanoilla; tämä nähdään vasta esikatselussa.

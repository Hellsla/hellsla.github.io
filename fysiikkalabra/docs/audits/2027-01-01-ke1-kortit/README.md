# KE1: käsitekortit ja kemian Käsitetakomo (työjono 125.2)

Suomenkieliset 58 korttia ovat sanatarkasti opettajan 2027-01-01 hyväksymät (`docs/hyvaksynnat.md` B 1257, samoin sivu `ke/kasitteet.html`; `kortit/ke1.json`). Selkosuomen sivut käyttävät samoja kortteja, kuten fysiikassa.

## Katsottavaksi
- Englanninkieliset kortit: `kaannokset.md`; kemian tarkistus: `chemistry-review.md` (PASS, ehdotetut sanamuotokorjaukset tehty; aiheiden nimet ovat `content/en/courses.json`:n luvun nimet).
- Kuvat 390 ja 1280 px: `kasitteet-moduulit-*`, `kasitteet-aiheet-*`, `kasitteet-kortti-*` (sivu `ke/kasitteet.html`), `ke1-7-kortti-*` (kortti auki luvussa), `KE1-kertauspakka-*` (moduulisivu).

## Uusi näkyvä teksti, jota ei ole hyväksytyssä tiedostossa
Fysiikan sivun tekstit, joissa "fysiikan" on vaihdettu "kemian"-sanaksi (`lang/*.json`, `cards.app_lead_ke` ja `cards.app_description_ke`):
- fi ja selkosuomi: "Kertaa kemian käsitteitä kortein. Valitse moduuli ja aihe, yhdistä aiheita tai kertaa oma kertauspakkasi."
- fi ja selkosuomi (hakukoneen kuvaus): "Käsitetakomo: kertaa lukion kemian käsitteet ja määritelmät kääntyvillä korteilla."
- en: "Review chemistry concepts with flashcards. Choose a module and a topic, combine topics or go through your own review deck."
- en (description): "Käsitetakomo: review upper secondary chemistry concepts and definitions with flip cards."

Muut otsikot ja painikkeet ovat fysiikan sivun omat. Aiheiden nimet ovat KE1:n lukujen nimet. Sanastoon (`glossary.json`) lisättiin kahdeksan puuttunutta käsitettä kortin määritelmällä.

## Käsitteiden alleviivaus kahdeksassa luvussa (fi, en, fi-easy)
Kaikki merkityt kohdat käytiin läpi tekstiyhteydessään: yksikään ei ole väärässä merkityksessä ("ryhmä", "jakso", "seos", "ioni" mukaan lukien), joten mitään ei estetty. Merkitsemättä jää Teoria-vaiheessa, koska käsite ei esiinny siinä kortin nimen muodossa: LD50-arvo, lähteen arviointi, elektronikuori, heterogeeninen seos (fi, fi-easy), $R_\mathrm{f}$-arvo; englanniksi LD50 value, life cycle of a product, evaluating a source, electron shell, $R_\mathrm{f}$ value.

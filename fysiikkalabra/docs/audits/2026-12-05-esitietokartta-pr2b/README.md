# Esitietokartta PR 2b: Pohjatiedot kiinni, hero-ruudukon leveys (2026-12-05)

Opettajan sanat (koordinaattorin chat 2026-12-05): Pohjatiedot oletuksena kiinni, ja valikko päättyy "Tällä tunnilla opit" -kortin linjaan.
Kuvat: `<luku>-<leveys>-ennen.png` (`main`) ja `-jalkeen.png`; luvut fy4-5 ja fy5-6 (satelliittisivu), leveydet 1280, 768, 360 px.

| Luku | Leveys | Oikea reuna ennen (lohko / kortti) | Oikea reuna jälkeen (lohko / kortti) | Korkeus ennen → jälkeen | Auki ladattaessa ennen → jälkeen |
|---|---|---|---|---|---|
| fy4-5 | 1280 | 1216 / 1064 | 1064 / 1064 | 120 → 46 px | kyllä → ei |
| fy4-5 | 768 | 688 / 688 | 688 / 688 | 132 → 46 px | kyllä → ei |
| fy4-5 | 360 | 344 / 344 | 344 / 344 | 58 → 58 px | ei → ei |
| fy5-6 | 1280 | 1216 / 1064 | 1064 / 1064 | 176 → 46 px | kyllä → ei |
| fy5-6 | 768 | 688 / 688 | 688 / 688 | 190 → 46 px | kyllä → ei |
| fy5-6 | 360 | 344 / 344 | 344 / 344 | 58 → 58 px | ei → ei |

- Lohko on suljettu oletuksena kaikilla leveyksillä (skripti, joka avasi sen leveällä ikkunalla, on poistettu). Avattuna lohko pysyy samassa leveydessä (1064 px, ei vaakavieritystä 1280 px:llä).
- Leveys: `.intro-more` on 1280 px:stä (säiliö ≥ 60 rem) ruudukon leveys `36rem + --gap + 24rem`, kuvattomalla sivulla `--measure`; kapeammilla leveyksillä ennallaan.
- `check_layout.py`: `prior`-tarkistus vaatii nyt suljetun lohkon kaikilla leveyksillä ja saman oikean reunan kuin kortilla, kun kuva ja kortti ovat vierekkäin. Ajettu leveyksillä 360, 768, 1280, 1440, 1920 sivuilla fy4-5 ja fy5-6: ei `prior`-löydöksiä.
- Ei uutta käyttöliittymätekstiä.

## Laajennus A: suljetut piilotuslaatikot, yksi ilme (opettaja 2026-12-05, koordinaattorin chat)

Kuvat kansiossa `laatikot/` (sivu fy5-6, `<laatikko>-<leveys>-ennen|jalkeen-kiinni|auki.png`, leveydet 1280, 768, 360).
- Laatikot: Pohjatiedot (`details.prior`), Yleinen virhekäsitys ja Tiivistelmä (`details.theory-box`), Valinnainen / Palaa ennusteisiisi / Kertaa luvun käsitteet (`details.opt`), tehtävien tasot Taso 1–3 (`details.level`). Mallina Lisää ennusteita (`details.fold`, ennallaan).
- Suljettuna: sama vaaleanvihreä täyte (`color-mix(accent-soft 55%, bg)`, sama lauseke kuin mallilla, joten teemakurssit saavat oman sävynsä) ja ohut yhtenäinen reunaviiva `--line`; katkoviiva pois. Auki: valkoinen pohja (`--surface`). *Valinnainen*-kapseli säilyy.
- Muut `<details>`: Käyttöohje/Mallin oletukset/Laskennan selitys (`sim-box`), Vihje, Ratkaisu, Vastaus, `stop-think-a` ovat tehtävän tai simulaation sisällä olevia tekstivaihtimia ilman omaa laatikkoa, eikä niitä ole muutettu. Valikot (`nav-menu`, `lang-menu`, `ch-menu`) ovat otsikkopalkin osia. **Päätettävää opettajalle:** Taso 1–3 -laatikot on otettu mukaan, koska ne ovat suljettuja laatikoita (otsikko, laskuri ja nuoli); jos ne halutaan valkoisiksi kuten ennen, rivi `details.level` poistetaan listasta.
- Kontrasti (WCAG AA, 4,5:1; sivustolla ei ole tummaa teemaa): otsikko `--ink-2` täytteellä 7,7:1; `--accent-deep` täytteellä 8,2:1; Valinnainen-kapseli 8,2:1; lukumäärä Pohjatiedoissa 14,9:1. Reunaviiva `--line` on sama koristeviiva kuin mallilla Lisää ennusteita; laatikon tunnistaa täytteestä ja otsikosta.
- Ajettu: `check_layout.py` leveyksillä 360, 768, 1280 sivuilla fy4-5, fy5-6, fy6-4: ei löydöksiä muista kuin paikallisen esikatselun puuttuvista kuvatiedostoista (`svg-image`, myös `main`illa); `test_inquiry.py fy6-4`: 116 läpi, 0 hylätty.

## PR 2c: Tutki-osion koekortti (opettaja 2026-12-05 "tee nämä"; sivu fy6-4, Koe 1: sarjaankytkentä)

Kuvat kansiossa `koe/` (`koe1-<leveys>-ennen|jalkeen-<tila>.png`; tilat: ennen vastausta; vastauksen jälkeen, Kirjaa käytössä; kirjattu) sekä ilmoituksen vaihtoehdot `ilmoitus-360-*.png`.
1. Parametrilaatikko ja taulukon otsikkorivi ovat samaa beigeä (`--bg`), tummempi beige (`--bg-tint`) pois. Tyhjä taulukko: ei täytettä, vaaleampi reunaviiva (`:has(tbody:empty)`).
2. Ilmoituslaatikko (`.exp-pred`): ei täytettä, 2 px vihreä viiva vasemmalla, 15 px teksti, pienemmät marginaalit. Valittu vaihtoehto B (viiva), koska se erottaa ilmoituksen ohjetekstistä ilman täytettä ja kantaa tilan (vastattu / ei vielä) myös silloin, kun teksti on pitkä; vaihtoehto A (pelkkä teksti) sulautuu alla olevaan ohjeeseen (vertailu: `ilmoitus-360-vaihtoehto-A-pelkka-teksti.png` ja `…-B-ohut-viiva-valittu.png`).
3. Painikkeet: yksi täytetty vihreä ensisijainen (Alkutila), muut (Kirjaa, nollaus, kopiointi) samaa ääriviivatyyliä; pois käytöstä oleva: ääriviiva `--line`, harmaa teksti `#767676` (4,5:1 valkoisella), ei himmeää vihreää täytettä. Koko ennallaan (40 px korkea).
4. Ei uusia värejä eikä uutta tekstiä.

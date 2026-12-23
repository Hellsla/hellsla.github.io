# Oppituntinavigoinnin auditointi (jonorivi 82.3)

Vain dokumentti: sivuihin, koodiin ja sisältöön ei ole koskettu. Brief: `../2026-12-12-kayttavyyskierros/BRIEF.md`, edellinen kierros: `AUDITOINTI.md`.

## Mitä ajettiin

- `main` 514e8bfc, paikallinen `python scripts/build.py`, Playwright-Chromium (headless), leveydet **360, 768 ja 1280 px**, suomenkielinen sivusto.
- Luvut: fy1-3, fy2-4, fy3-7, fy4-5, fy5-1, fy6-2, fy7-5, fy8-1 ja FY9:n `fy9-voimat`.
- Polku: etusivu → kurssisivu → luku; vaihepalkin jokainen vaihe; Takaisin; Jatka etusivulta ja kurssisivulta; ankkurilinkki; Seuraava luku; tehtävä (väärä ja oikea vastaus, uudelleenlataus); itsearviointi ja sen säilyminen; haku.
- Lisäksi kohdennetut tarkistukset: kaikkien FY1–FY8-lukujen Pohjatiedot, jokaisen FY1–FY8-kurssin viimeinen luku, lukuvalikko, vaihepalkki leveyksillä 700–1100 px.
- **Ei ajettu:** 390 px, englanti ja selkosuomi, oikeat kosketuslaitteet, ääneenluku. Jatka kokeiltiin vaiheesta 4 (Teoria). Itsearvioinnista valittiin yksi väite lukua kohti. FY9:n numerotehtävää ei kokeiltu (skripti ei löytänyt sitä `fy9-voimat`-sivulta).
- Työjonon rivi ajoittaa tämän kohtien 66.3a ja 66.3b jälkeen. Niitä ei ole yhdistetty (66.3a on luonnos-PR #1368, 66.3b aloittamatta), joten auditointi koskee nykyistä ulkoasua. Kohta 2 kannattaa tarkistaa uudelleen 66.3b:n yhteydessä.

## Mikä toimi

Ajetuilla luvuilla ei ollut konsolivirheitä, puuttuvia tiedostoja (4xx) eikä sivun vaakavieritystä. Jatka vei etusivulta ja FY1–FY8:n kurssisivuilta oikean vaiheen alkuun palkin alle. Ankkurilinkki ja hakutulos osuivat kohdalleen. Seuraava luku avautui ylhäältä, ja kurssin viimeiseltä luvulta pääsee esimerkkikokeeseen. Itsearvio ja tehtävän vastaus säilyivät uudelleenlatauksessa.

## Löydökset

| # | Vakavuus | Löydös | Missä korjataan | Koko |
|---|---|---|---|---|
| 1 | Korkea | Sivupaneelin avaaminen hävittää lukukohdan | **jaettu** `templates/lesson.js` | pieni |
| 2 | Keskitaso | 700–1023 px: vaihepalkin viimeiset vaiheet piilossa | **jaettu** `templates/site.css`, `lesson.js` | pieni |
| 3 | Keskitaso | Uudelleenlatauksen jälkeen Vastaus ja Ratkaisu lukittuvat | **jaettu** `templates/lesson.js` | pieni–keskikokoinen |
| 4 | Matala | Pohjatiedot-rivi ilman linkkiä, kun luvun nimessä on kaava | **jaettu** `scripts/inquiry.py` | pieni |
| 5 | Matala | Pohjatiedot-viittaus väärässä muodossa, ei linkkiä | **kurssikohtainen** (FY4, FY7) | pieni |
| 6 | Matala | Tekijän muistiinpano näkyy opiskelijalle | **kurssikohtainen** (FY3) | pieni |
| 7 | Matala | FY9: ei lukuvalikkoa, ylälaidan Edellinen/Seuraava eikä Jatkaa kurssisivulla | **FY9** (`scripts/`, jaettu) | keskikokoinen |

### 1. Sivupaneelin avaaminen hävittää lukukohdan (Korkea)

![Ennen ja jälkeen](kuvat/1-paneeli-ennen-jalkeen-1280.webp)

**Toisto** (1280 px; fy5-1, fy1-3, fy7-5): avaa luku → paina vaihepalkista *Esimerkit* → paina *Tehtävät*.
**Tulos:** tehtäväpaneeli aukeaa, ja vasen puoli siirtyy noin 2 000 px taaksepäin Teoriaan (Esimerkit-vaiheen yläreuna 72 px → 2 089–2 280 px). Palkissa lukee Teoria tai Tehtävät. *Sulje sivunäkymä* ei palauta kohtaa (1 816–2 147 px).
**Syy:** `lesson.js`:n `anchor()` poimii elementin heti palkin alta. Vaiheen alussa siellä on tyhjää, joten ankkuriksi tulee koko artikkeli (13 141 px korkea), ja uudelleenrivitys siirtää lukukohtaa. Kun kohdalla on tavallinen lohko (100 px alempana), kohta säilyy.
**Suositus:** ohita `anchor()`-silmukassa osumat, jotka ovat ikkunaa korkeampia, ja jatka seuraavaan pisteeseen. Testiin yksi tapaus: paneelin avaaminen vaiheen alusta ei siirrä vaihetta. Opettajan 2026-11-05 linja ("vasemmanpuoleinen näkymä ei liiku") on jo tavoite, joten uutta päätöstä ei tarvita.

### 2. 700–1023 px: vaihepalkin viimeiset vaiheet piilossa (Keskitaso)

![Vaihepalkki 768 px](kuvat/2-vaihepalkki-768.webp)

**Toisto:** avaa `fy5-1.html` leveydellä 768 px (tabletti pystyssä).
**Tulos:** *Tehtävät* ja *Testaa ja arvioi* jäävät Kuuntele-painikkeen alle. Leveydellä 700 px piilossa on kolme vaihetta, 900 px:llä yksi ja 1024 px:llä ei yhtään. Palkkia voi vierittää sivusuunnassa, mutta siitä kertoo vain kapea ympyrän reuna.
**Suositus:** käytä puhelimen yhden painikkeen palkkia ("3/7 Tutki") myös 1023 px:iin asti. CLAUDE.md:n raja on nyt 700 px, joten muutos on **opettajan päätös**. Sopii 66.3b:n yhteyteen.

### 3. Uudelleenlatauksen jälkeen Vastaus ja Ratkaisu lukittuvat (Keskitaso)

![Ennen ja jälkeen latauksen](kuvat/3-lukitus-uudelleenlatauksen-jalkeen-360.webp)

**Toisto** (360 ja 1280 px): `fy5-1.html`, tehtävä 1-1: vastaa 37,5 → *Tarkista* → lataa sivu uudelleen (tai palaa myöhemmin).
**Tulos:** vastaus on kentässä, mutta palautetta ei ole, ja *Vastaus* sekä *Ratkaisu* ovat taas lukossa, vaikka tehtävä on tallennettu tehdyksi (`ruukkilabra:tarkistettu`). Kertaaja joutuu painamaan *Tarkista* uudelleen jokaisessa tehtävässä.
**Suositus:** avaa lukko, kun tehtävä on jo merkitty tehdyksi. Uutta tallennusta ei tarvita. "Yritä ensin" -säännön tulkinta (koskeeko lukko vain ensimmäistä yritystä) on **opettajan päätös**.

### 4. Pohjatiedot-rivi ilman linkkiä, kun luvun nimessä on kaava (Matala)

![Rivi ilman linkkiä](kuvat/4-pohjatiedot-ilman-linkkia-360.webp)

**Toisto:** `fy3-4.html` → avaa *Pohjatiedot*. Sama `fy3-2`, `fy2-6` ja `fy2-8`.
**Tulos:** viitattu luku näkyy kursiivilla eikä ole linkki, vaikka muut rivit ovat linkkejä.
**Syy:** `inquiry.chapter_href` vertaa nimeä `curriculum.json`in nimeen, jossa on kaava (`… paino $G = mg$`, `… lämpöarvo $E = Hm$`) ilman kaksoispistettä.
**Suositus:** poista `$…$`-osa vertailusta. Sisältö ei muutu.

### 5. Pohjatiedot-viittaus väärässä muodossa (Matala, FY4 ja FY7)

**Toisto:** `fy4-5.html` ja `fy7-2.html` → *Pohjatiedot*.
**Tulos:** fy4-5: "… luvusta *Newtonin toinen laki*" ilman linkkiä. fy7-2: ensimmäisessä rivissä on kaksi viittausta, joista keskellä riviä oleva ei linkity.
**Suositus:** kirjoita rivit muotoon "… (luku *X*)", yksi viittaus riviä kohti (`inquiry.json`). Tekstimuutos, joten opettajan hyväksyntä.

### 6. Tekijän muistiinpano näkyy opiskelijalle (Matala, FY3)

![fy3-1 Pohjatiedot](kuvat/5-fy3-1-pohjatiedot-360.webp)

**Toisto:** `fy3-1.html` → *Pohjatiedot*.
**Tulos:** "Arkikokemus: … (arkitieto, ei edeltävää oppituntia)".
**Suositus:** poista sulkeet. Tekstimuutos, joten opettajan hyväksyntä.

### 7. FY9:n oppituntisivulta ja kurssisivulta puuttuu FY1–FY8:n navigointi (Matala)

![Vasemmalla FY9, oikealla FY5](kuvat/6-fy9-ylapalkki.webp)

**Toisto:** avaa `fy9-voimat.html` (360 tai 1280 px), käy Teoriassa ja mene sivulle `FY9.html`.
**Tulos:** oppituntisivun ylälaidassa ei ole lukuvalikkoa eikä Edellinen/Seuraava-painikkeita (luvun lopussa ne ovat). Kurssisivulla ei ole Jatka-riviä eikä lukujen edistymistä; Jatka löytyy vain etusivulta.
**Suositus:** tuo murupolkuun sama lukuvalikko kuin FY1–FY8:ssa. Jatka-rivi kurssisivulle koskee 78.2:ssa sovittua aloituslohkoa, jossa on yksi pääpainike, joten se on **opettajan päätös**.

## Havaintoja, joihin ei ehdoteta muutosta

- Jatka vie vaiheen alkuun, ei rivilleen. Tämä on 82.1:n määrittely. Puhelimella Teoria voi silti olla pitkä (fy5-1: 4 818 px).
- Vaiheesta toiseen hyppääminen lisää selaimen historiaan merkinnän: kolmen hypyn jälkeen kurssisivulle palaa neljällä Takaisin-painalluksella. Tämä on tavallista ankkurilinkeille.
- Leveydellä 1100 px ja sitä leveämmällä vaihepalkin *Tehtävät* avaa sivupaneelin eikä muuta osoitetta. Tämä on tarkoituksellista; vain kohta 1 on vika.

## Ehdotettu järjestys

1. Kohta 1 (yksin, jaettu; ei uusia tekstejä).
2. Kohdat 4 ja 3 (jaettuja; kohta 3 vasta päätöksen jälkeen).
3. Kohta 2 66.3b:n kanssa.
4. Kohdat 5–6 kurssien seuraavissa sisältö-PR:issä; kohta 7 FY9:n omana rivinä.

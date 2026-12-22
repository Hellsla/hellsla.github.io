# FY9:n saavutettavuus ja asettelu: auditointi (työjonon kohta 76.5-G)

Päivä 2026-12-22, `main` 7e5d5c68. Vain auditointi: mitään sivua, skriptiä tai sisältöä ei ole muutettu.

## Ajot
- Sivusto rakennettiin (`python scripts/build.py`). FY9-sivuja on 45 kieltä kohden (fi, en, fi-easy) ja lisäksi YO-sekoitin: yhteensä 138 sivua.
- **axe-core 4.10.3** (wcag2a/aa, wcag21a/aa, wcag22aa, best-practice): 138 sivua × 360, 390 ja 1280 px. Tilat: sivu sellaisenaan ja kaikki `details` avattuina; valmentaja lisäksi keksityllä harjoituslokilla (neljä välilehteä ja luotu lukusuunnitelma); minikokeet ja harjoituskoe käynnissä ja päättyneenä.
- **`check_layout.py`**: 360, 390 ja 1280 px, 135 ajoa (45 sivunimeä × 3 leveyttä, kaikki kielet). **Ei yhtään virhettä.** Se ohittaa ennestään tunnetut leikkautuvat kaavat (kohta 6) eikä aja sivua `FY9.html`, jonka vaakaylivuoto mitattiin erikseen (0 px).
- Vain vaalea teema: sivustolla ei ole tummaa teemaa.
- Selain oli session Chromium, ei CI:n kuva, joten muutaman pikselin erot fonteissa ovat mahdollisia.

Sivumäärät ovat rakennettuja sivuja (kieliversiot erikseen). Axen oma luokitus ei ole tässä vakavuus: jokainen ryhmä tarkistettiin sivulta.

## Yhteenveto
| Vakavuus | Määrä | Kohdat |
|---|---|---|
| Vakava | 2 | 1, 2 |
| Keskitaso | 5 | 3–7 |
| Vähäinen | 7 | 8–14 |
| Väärä hälytys tai todentamatta | 5 | ks. lopussa |

”Jaettu” tarkoittaa `templates/`- tai `scripts/`-tiedostoa (CLAUDE.md sääntö 3: yksin ja ensin). ”FY9:n oma” tarkoittaa FY9:n sisältöä tai kuvaa. Jaetuista korjauksista useimmat koskevat käytännössä vain FY9:ää; poikkeukset on merkitty.

## Löydökset

### Vakavat
**1. ”Mikä vaihe oli vaikein?” näkyy myös teorian kaavajohdoissa.**
- Sivut: energia, kaasut, liike, magnetismi-valo, moderni, sähkökenttä, säilymislait, tasavirta, ympyräliike (× 3 kieltä); 19 johtolaatikkoa kieltä kohden.
- Vaikutus: teorian johdon avaaminen näyttää tehtävän palautenapit. Kaikki yhden sivun johdot tallentavat samalle avaimelle (`…#teoriatiivistelma`), joten valinta voi päätyä valmentajan *Vaikeat vaiheet* -listaan teoriaosan nimellä (päätelty koodista, listaa ei katsottu). Viidellä sivulla syntyy lisäksi sama `id` monta kertaa (`hs-teoriatiivistelma`, 15 sivua).
- Syy: `templates/valmentaja.js:112–115` hyväksyy minkä tahansa `details.solution`-laatikon, myös `.johda-sol`-johdon.
- Korjaus: ohitetaan `.johda-sol`; testi `test_valmentaja_steps.py`:hyn.
- Jaettu. **Näkyvä muutos: kyllä** (napit poistuvat teoriasta).

**2. Osaamiskartan sarake- ja riviotsikoilla ei ole nimeä kapealla näytöllä.**
- Sivut: `FY9-valmentaja` (3), alle 40 rem (360 ja 390 px).
- Vaikutus: ruudunlukija lukee ruudut ilman lukua ja osaamisaluetta. Chromiumin saavutettavuuspuussa `columnheader` ja `rowheader` ovat tyhjiä 360 px:ssä, 1280 px:ssä nimet ovat oikein.
- Syy: `templates/site.css` piilottaa `.hm-full`-tekstin kokonaan, ja näkyvä `.hm-short` on `aria-hidden` (`templates/valmentaja.js:656–664`).
- Korjaus: `.hm-full` piilotetaan vain silmiltä.
- Jaettu. Näkyvä muutos: ei.

### Keskitaso
**3. Lukusuunnitelma-välilehden `aria-controls` osoittaa olemattomaan kohteeseen.**
- Sivut: `FY9-valmentaja` (3).
- Syy: `scripts/valmentaja.py:267` kirjoittaa `coach-p-plan`, paneelin id on `coach-path` (`:287`).
- Korjaus: viittaus `coach-path`. Jaettu. Näkyvä muutos: ei.

**4. Päättyneessä kokeessa valitsematta jääneet tehtävät ovat liian haaleita.**
- Sivut: harjoituskoe ja 6 minikoetta (21 sivua). Mitatut: ratkaisun vaiheotsikko 3,91:1, nappi 4,19:1, taulukon yksikkö 3,45:1, oranssi kuvateksti 2,32:1 (vaatimus 4,5:1, isolla tekstillä 3:1).
- Syy: `templates/site.css:2806` `.kt-off{opacity:.7}`. Ratkaisuja luetaan näistä kokeen jälkeen.
- Korjaus: läpinäkyvyyden tilalle erottuva tausta tai reunus, tai läpinäkyvyys pois päättyneestä tilasta.
- Jaettu. **Näkyvä muutos: kyllä.**

**5. Kuvien värillisten merkintöjen kontrasti on liian heikko.**
- Sivut: `fy9-lampo` (`#e8590c`, 3,23:1), `fy9-moderni` (`#2b8a3e`, 3,94:1), `fy9-koe` ja `fy9-harjoituskoe` (`#6b7480`, 4,28:1), kolme kieltä.
- Syy: värit ovat yhteisestä paletista (`scripts/figlib.py:28` MUTED, `:31` HEAT, `:33` GOOD), käytössä yksiköiden `lessons/units/fy9-*/figures.py`-kuvissa.
- Korjaus: tummempi väri vain näiden FY9-kuvien teksteihin (viivat ennallaan). Yhteistä palettia ei kannata muuttaa: se koskisi kaikkien kurssien kuvia.
- FY9:n oma. **Näkyvä muutos: kyllä** (`teacher-figure`-hyväksyntä).

**6. Osa pitkistä laskuriveistä vierittyy sivuttain puhelimella.**
- Sivut: `docs/clipped-formulas/FY9.tsv`, 135 riviä, 24 sivunimeä (fi, en, fi-easy). `check_layout.py` hyväksyy ne tunnettuina.
- Korjaus: ketjun uudelleenrivitys sisällössä (`reflow`: samat luvut ja yksiköt), yksikkö kerrallaan, rivi poistetaan TSV:stä korjauksen mukana.
- FY9:n oma. **Näkyvä muutos: kyllä** (vain rivitys).

**7. Vierittyvään kaavaan ei pääse näppäimistöllä kaikissa selaimissa.**
- Sivut: kohdan 6 laatikot (`.eq-chain`, `.kx-wide`). Chromium tekee vierityslaatikosta itse kohdistettavan, Safari ei.
- Syy: `templates/lesson.js` (`flFitMath`) ja `scripts/mathlayout.py` eivät lisää `tabindex`-määrettä.
- Korjaus: ylivuotavalle laatikolle `tabindex="0"`. Jaettu, **koskee kaikkia kursseja**. Näkyvä muutos: vain kohdistuskehys näppäimistökäytössä.

### Vähäiset
| # | Löydös | Sivut | Syy | Korjaus | Jaettu/FY9 | Näkyvä muutos |
|---|---|---|---|---|---|---|
| 8 | Rutiiniharjoitussivulta puuttuu h1; sivulla ei ole näkyvää otsikkoa | `FY9-rutiinit` (3) | `scripts/rutiini_sivu.py:265` (`page_body`) | vain ruudunlukijalle näkyvä h1 olemassa olevalla tekstillä `rutiini.title` | Jaettu | ei (näkyvä otsikko vaatisi hyväksynnän) |
| 9 | Pankkisivuilla h1 → h3 | 14 pankkia (42) | `scripts/build.py:1330` | kortin otsikko h2, tyyli ennallaan; `valmentaja.py`:n otsikon luku tarkistettava | Jaettu | ei |
| 10 | Minikokeissa h1 → h3 | 12 minikoetta (36) | `scripts/koetila.py:131` | sama kuin 9 | Jaettu | ei |
| 11 | Valmentajan portaissa ja paketissa h4 ilman h3:a | `FY9-valmentaja` (3) | `templates/valmentaja.js:625`, `:725` | h3, tyyli ennallaan | Jaettu | ei |
| 12 | Pankkisivun paluulinkki on 22 px korkea (WCAG 2.2: 24 px; sivuston oma raja ohjaimille 40 px) | 9 pankkia (20 sivua) | `scripts/build.py:1350` (`.kt-abitti a`) + `site.css` | linkille korkeutta | Jaettu | **kyllä** (väli kasvaa vähän) |
| 13 | Koetulosten taulukon kulmasolu on tyhjä `th` | harjoituskoe ja minikokeet (39) | `templates/koetila.js:277` | `td` | Jaettu | ei |
| 14 | Maamerkit: `aside.intro-aside` artikkelin sisällä (48 sivua) ja koekellon palkki maamerkkien ulkopuolella (39 sivua) | yksikkösivut, koesivut | `scripts/inquiry.py:669`; `templates/koetila.js:139–150` | `div`; palkille `role="region"` nykyisellä nimellä | Jaettu; `inquiry.py` **koskee kaikkia kursseja** | ei |

## Väärät hälytykset ja todentamatta jääneet
- **`label` (27 sivua, ”critical”)**: KaTeX-vaihtoehdoilla on Chromiumin puussa nimi (”220 Hz”); axe ei lue MathML:ää. Ei korjata. **Avoin:** eksponentti litistyy nimessä (10³ s luetaan ”1 0 3 s”, esim. `fy9-mittaaminen-pankki` p-8). Vaatii ruudunlukijakokeen (väliarvion kohta G5).
- **`empty-table-header` KaTeX-otsikoissa (54 sivua)**: sama syy.
- **`scrollable-region-focusable` kohteessa `.katex-display`**: ylivuoto häviää, kun sivun oma `flFitMath` on ajettu. Todelliset tapaukset ovat kohdissa 6–7.
- **`target-size`, `fi-easy/fy9-harjoituskoe` 360 px**: vaiherivin linkki on osittain piilossa, koska rivi vierittyy sivuttain.
- **Ei tarkistettu:** ruudunlukija, koko sivujen läpikäynti näppäimistöllä, oikeat laitteet, muut leveydet, lähtötasotestin vastaustilat, kokeen tauko.

## Väliarvion kohdan G havainnot
| Havainto | Tulos |
|---|---|
| Valmentajan taulukon tyhjät th-solut | toistui kapealla näytöllä (kohta 2) |
| Otsikkotaso `.cur > h4` | toistui (11) |
| Pankkisivut h1 → h3 | toistui (9) |
| Pankkisivuilla kaksi header-aluetta | ei toistunut: toinen on `article`-elementin sisällä, axe ei huomauta |
| Kaava-vain-vaihtoehto ilman nimeä | väärä hälytys nimen osalta; eksponentti avoin |
| Kartan rivinimi katkeaa 1280 px:ssä | korjattu: nimet rivittyvät sanaväleistä (kaappauksella tarkistettu) |

## Avoimet FY9-PR:t
#1706, #1419, #1705, #1724, #1730 ja #1747 **eivät korjaa yhtäkään löydöstä**: ne lisäävät rutiinipohjia, kuvia ja generaattorin muutoksia, eivätkä niiden tiedostolistat ja skriptimuutosten haku osu yllä mainittuihin kohtiin. Niiden haaroja ei rakennettu eikä ajettu, joten niiden uudet pohjat ovat tarkistamatta; kohta 8 kannattaa tehdä niiden jälkeen (sama `rutiini_sivu.py`).

## Ehdotettu PR-jako
Jaetut yksi kerrallaan, tässä järjestyksessä.

| PR | Sisältö | Laji | Opettajan hyväksyntä |
|---|---|---|---|
| G1 | 2, 3, 9, 10, 11, 13, 14 (vain `koetila.js`) | jaettu, ei näkyvää muutosta | ei |
| G2 | 1, 4, 12 | jaettu, näkyvä | **kyllä** |
| G3 | 7, 14 (`inquiry.py`) | jaettu, kaikki kurssit | ei |
| G4 | 8 (rutiini-PR:ien jälkeen) | jaettu | ei, jos otsikko on vain ruudunlukijalle |
| G5 | 5 | FY9:n oma | **kyllä** (kuvat) |
| G6 | 6, yksikkö kerrallaan tai erissä | FY9:n oma | **kyllä** (rivitys) |

Testit korjausten mukana: `test_valmentaja_steps.py` (1), `test_valmentaja_coach.py` (2, 3, 11), `test_koetila.py` (4, 10, 13), `test_pankki.py` (9), `check_layout.py` (12).

## Opettajan päätökset ja suositukset
1. **Vaihenapit pois teorian johdoista (1)?** Suositus: kyllä.
2. **Päättyneen kokeen valitsemattomat tehtävät (4):** haalistuksen tilalle harmaa tausta tai katkoviivareunus, ei uutta tekstiä. Suositus: kyllä.
3. **Pankin paluulinkki korkeammaksi (12)?** Suositus: kyllä.
4. **Tummemmat tekstivärit FY9-kuviin (5)?** Suositus: kyllä, kuvat ennen ja jälkeen nähtäväksi.
5. **Pitkien laskurivien uudelleenrivitys (6)?** Suositus: kyllä, erikseen ja vähitellen; muut PR:t eivät odota sitä.

## Ennen–jälkeen (G2 ja G5, tehty vain paikallisesti)

G2:lle ja G5:lle ei ole haaraa eikä PR:ää GitHubissa. Muutokset ovat talteen patch-tiedostoina:
`patchit/G2.patch` (pohja `main` 6313c169) ja `patchit/G5.patch` (sama pohja). G1 on PR #1850.

| Opettajan päätös | Kuvat (ennen vasemmalla) |
|---|---|
| Ei vaihenappeja teorian johdoissa | `kuvat/1-vaihenapit-390.png`, `-1280.png` (fy9-sahkokentta) |
| Päättyneen kokeen valitsematon tehtävä: katkoreuna, ei haalistusta | `kuvat/2-paattynyt-koe-390.png`, `-1280.png` (fy9-harjoituskoe) |
| Pankin paluulinkki 40 px | `kuvat/3-paluulinkki-390.png`, `-1280.png` (fy9-mittaaminen-pankki) |
| Kuvien pienet tekstit tummemmiksi (G5) | `kuvat/5-kuvavarit-390.png`, `-1280.png` (kaikki sivulla näkyvät muuttuneet kuvat yksiköistä koe, harjoituskoe, lampo, moderni; suomi) |

G2: `test_valmentaja_steps`, `test_koetila`, `test_valmentaja_coach` ja `test_pankki` läpäisivät.
G5: neljän yksikön esikatselu rakentui; testejä ja asettelutarkistusta ei ole ajettu. G5 muuttaa
`unit.md`- ja `solutions.md`-tiedostoja, joten se vanhentaa katselmoinnit ja vaatii opettajan
kuvahyväksynnän (`teacher-figure`) ennen julkaisua.

## Havainto: `test_koetila`n taukotestit rinnakkaisajossa

G1:n paikallisissa ajoissa kaksi testiä ("Tauko stops the clock" ja "a pause survives a reload")
kaatui, kun testejä ajettiin rinnakkain. Yksin ajettuna `test_koetila` läpäisi 103/103. Testiä ei
ole muutettu.

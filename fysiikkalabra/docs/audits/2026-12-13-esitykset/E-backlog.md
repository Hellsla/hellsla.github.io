# E. Priorisoitu backlog (ehdotetut työjonorivit 87.1…)

**Tila: valmis (luonnos työjonoon; siirretään `tyojono.md`:ään vasta koordinaattorin ja opettajan päätöksen jälkeen).**

Merkinnät. *Pri*: 1 korjaa ensin · 2 selvä hyöty · 3 myöhemmin. *Kompl.*: S / M / L (S ≈ yksi lyhyt työntekijäistunto, M ≈ yksi tavallinen, L ≈ pitkä tai kaksi). **Työmääräarvio on karkea ja perustuu vain tämän auditoinnin lukemiin tiedostoihin; sitä ei ole mitattu.** *Rinnakkain*: voidaan tehdä samaan aikaan eri työntekijöillä, koska tiedostot eivät mene päällekkäin. *Jaettu*: koskee `assets/shared/esitykset/kalvot.js`, `kalvot.css`, `scripts/`, `.github/`, `ci_scope.py` tms. → **yksin, peräkkäin ja ensin** (juuren `CLAUDE.md` sääntö 3). Jokainen PR avataan luonnoksena heti ja ajaa CI:n; sisältömuutokset menevät katselmointiin kunkin rivin kohdan "Katselmoinnit" mukaan. Mitään ei yhdistetä eikä julkaista ilman opettajan hyväksyntää (`docs/hyvaksynnat.md`).

## E.0 Järjestys yhdellä silmäyksellä

```
VAIHE 0  päätökset opettajalle (README)                       [ei koodia]
VAIHE 1  JAETTU, peräkkäin:  87.1 testit → 87.2 korjaukset → 87.3 metatieto/katalogi
VAIHE 2  JAETTU, peräkkäin:  87.4 lukutila+näppäimet+osoitteet → 87.5 muistiinpanot N → (87.6 esittäjäikkuna, myöhemmin)
VAIHE 3  RINNAKKAIN (eri esitystiedostot): 87.7 … 87.14 sisältö (kukin oma tiedostonsa)
VAIHE 4  87.15 portfolio-lopetus + 87.16 lippulaiva (riippuvat vaiheista 1–3)
```

## E.1 Jaettu infra (peräkkäin, yksin)

### 87.1 Esitysten testit ja CI-kattavuus (E-testaus-1) — *Pri 1 · M · jaettu, ensin*
- **Kuvaus:** `scripts/test_esitykset.py` (D.9) + `ci_scope.py`-rivi `assets/shared/esitykset/**` → vain tämä testi (ei oppituntien smoke-testiä), oma jobi.
- **Hyöty:** jokainen seuraava muutos on turvattu; ylivuoto, rikkinäinen kuva, puuttuva käännös ja pyyhkäisykonflikti tarttuvat CI:hin.
- **Tiedostot:** `scripts/test_esitykset.py` (uusi), `scripts/ci_scope.py`, `scripts/test_ci_scope.py`, `.github/workflows/fysiikkalabra-ci.yml`, `docs/QUALITY.md`.
- **Riippuvuudet:** ei. **Katselmoinnit:** ei sisältöä; rakenteellinen tarkistus.
- **Testit:** testin oma testi (tarkoituksella rikottu esitys epäonnistuu); `test_ci_scope.py`.
- **Hyväksymiskriteerit:** (1) kaikki seitsemän esitystä fi+en ajetaan 1280×720, 1920×1080, 390×844; (2) tunnetut viat (dia 7 pyyhkäisy, kehitystyön 680 px, dia 5 vastauksen paljastuminen) ovat **odotettuja punaisia** merkittynä `xfail`-listaan, joka kutistuu korjausten myötä; (3) esityskorjaus ei käynnistä oppituntien smoke-testejä; (4) ajoaika kirjataan.
- **Työ:** M.

### 87.2 Moottorin pienet korjaukset (E-moottori-1, -2, -5) — *Pri 1 · M · jaettu, 87.1:n jälkeen*
- **Kuvaus:** `kalvot.js`/`kalvot.css`: (a) pyyhkäysten vierityskonteksti ja `touch-action` (D.6); (b) näppäinvieritys kortissa alle 760 px (Space, PageDown, ↑/↓ vierittävät ensin); (c) modifier- ja Shift-säännöt (Shift+Space taaksepäin); (d) iframe `pointer-events` ja ladataan vain kerran; (e) kontrastitokeni `--hot-text`, `.lb`; (f) vieritettävä alue fokusoitavaksi ja nimetyksi; (g) `visibility`/`inert` piilotetuille `.f`-askelille; (h) tulostukseen `print-color-adjust` ja vaaleat tokenit; (i) pienen tekstin alaraja mobiilissa.
- **Hyöty:** korjaa kolme korkean vakavuuden saavutettavuusvikaa kaikissa viidessä kalvot-esityksessä.
- **Tiedostot:** `assets/shared/esitykset/kalvot.js`, `kalvot.css`, `kiviruukin-lukion-painotus.html` (iframe-luokka).
- **Katselmoinnit:** visual-editorial-reviewer (ulkoasu 390/1280/1920 ennen–jälkeen, kontrastit); ei science/pedagogy.
- **Testit:** 87.1:n xfail-rivit muuttuvat vihreiksi (pyyhkäisy 5 diaa, näppäinvieritys, kontrasti).
- **Hyväksymiskriteerit:** pyyhkäisy vierityksen päällä ei vaihda diaa (mitattu `swipe.js`-tyylillä kaikilla viidellä dialla); Space vierittää 390 px:n korttia; tekstikontrasti ≥ 4,5:1; yksikään esitys ei muuta sisältöään.
- **Työ:** M.

### 87.3 Metatieto ja katalogi (E-katalogi-1) — *Pri 2 · M · jaettu, 87.2:n jälkeen*
- **Kuvaus:** `scripts/esitykset.py` ja `esitykset_esikatselut.py` (D.2); `index.html`:n kortit generoidaan; uudet kentät kortilla (C.1); `data-kysymys`, `data-yleisö`, `data-kesto`, `data-ryhma` lisätään esityksiin (sisältö: opettajan hyväksymä).
- **Hyöty:** diamäärä, kielet, esikatselu ja päivitysaika eivät vanhene; uusi esitys ei vaadi katalogin käsin muokkausta.
- **Tiedostot:** `scripts/esitykset.py`, `scripts/build.py` (kutsu), `assets/shared/esitykset/index.html`, jokaisen esityksen `<html>`-attribuutit.
- **Riippuvuudet:** 87.1; päätös katalogivaihtoehdosta (C.1) ja ryhmittelystä. **Katselmoinnit:** visual; opettaja hyväksyy ryhmät ja korttitekstit.
- **Testit:** `test_esitykset.py`: katalogi kattaa kaikki esitykset, metakentät täydet.
- **Hyväksymiskriteerit:** `index.html` ei sisällä käsin kirjoitettuja diamääriä; katalogi säilyttää nykyiset URL:t ja `?lang`; korttien napit Esitä ja Lue toimivat (Lue kytkeytyy vasta 87.4:ssä; siihen asti piilossa).
- **Työ:** M.

### 87.4 Lukutila, näppäimet, osoitteet, yleiskatsaus (E-moottori-3, -4) — *Pri 2 · L · jaettu, 87.3:n jälkeen*
- **Kuvaus:** moduulit `read`, `keys`, `overview` (D.3–D.5, D.7); dian id `#agentti` ja askel `#agentti/3`; vanhat `#n` säilyvät; yhtenäinen kielisääntö (ei `localStorage`); kehitystyö ja pedagogiikka saavat `esitys-yhteinen`-ytimen (näppäinsuodatus, kieli, tokenit).
- **Hyöty:** lukutila kaikille esityksille automaattisesti; jaettavat linkit tiettyyn diaan.
- **Tiedostot:** `kalvot.js`, `kalvot.css`, `esitys-yhteinen.js` (uusi), jokaisen esityksen `section.slide`-id:t (attribuuttilisäys, ei sisältömuutosta).
- **Katselmoinnit:** visual; pedagogy vain jos reveal-säännöt muuttuvat. **Testit:** `?lang=en#5`; `#id` ja `#n` rinnakkain; lukutila: kaikki askeleet näkyvissä, sisällysluettelo, tulostussivut; tilanvaihto säilyttää aseman.
- **Hyväksymiskriteerit:** jokainen vanha `…html#n` ja `…html?lang=en#n` toimii; lukutilassa ei ylivuotoa 390/1280/1920 px; näppäintaulukko D.5 toteutettu ja testattu.
- **Työ:** L (jaettavissa kahteen PR:ään: moottori / yhteinen ydin + migraatiot).

### 87.5 Muistiinpanot samassa ikkunassa (E-moottori-6, vaihe 1) — *Pri 2 · S · jaettu, 87.4:n jälkeen*
- **Kuvaus:** `notes`-moduuli: `N`, lukutilassa selitystekstinä; `aside.notes`-malli vakiintuu.
- **Testit:** jokaisella diaalla muistiinpano, jos esitys ilmoittaa `data-kalvot="notes"`. **Työ:** S.

### 87.6 Esittäjäikkuna ja ajastin (E-moottori-6, vaihe 2) — *Pri 3 · L · jaettu, myöhemmin*
- BroadcastChannel (D.8). Tehdään vasta kun vähintään kolmessa esityksessä on muistiinpanot. Riski: popup-esto, toinen näyttö. **Katselmoinnit:** visual, saavutettavuus (fokus, ajastin ilman live-aluetta paitsi 10/5/1 min).

### 87.6b Pedagogiikka-esityksen siirto `kalvot.js`:n päälle ja kehitystyön mobiili (E-moottori-7) — *Pri 2 · M + M · jaettu/esityskohtainen*
- Pedagogiikka: Askel-sarjat `.f`-askeliksi; mobiilirajat yhtenäisiksi (760 px). Kehitystyö: SVG ilman `min-width: 680 px`, skene kerrallaan, vierityksen/näppäinten korjaus, neutraali tumma teema, `aria-label` kielen mukaan. **Katselmoinnit:** visual; science ei.

## E.2 Esityskohtainen sisältö (rinnakkain, kun 87.2 on yhdistetty; 87.3/87.4 vain jos käyttää uusia ominaisuuksia)

Jokainen rivi koskee **yhtä esitystiedostoa** (+ kuvat omassa alihakemistossaan), joten rivit voivat edetä rinnakkain. Jokaisessa: katselmoinnit nimetty; tiedekatselmointi vain jos fysiikka tai luvut muuttuvat; `test_esitykset.py` ajetaan.

| ID | Kuvaus | Hyöty | Pri | Kompl. | Tiedostot | Riippuvuus | Katselmoinnit | Hyväksymiskriteerit |
|---|---|---|---|---|---|---|---|---|
| **87.7** (8.1) | **Pedagoginen idea lippulaivaksi: yhden oppilaan polku** (Jupiter, FY3 luku 1): ennuste ennen mittausta, 10 kg → 248 N, jatkokysymys 5 kg, paluu alkuperäiseen väärinkäsitykseen; dia 4+5 yhdistetään; vastaus ei näy ennen ennustetta; "itsearviointi ei ole todiste", "ei arvioitu empiirisesti", "ei tekoälyä oppilaalle" | korjaa vahvistetun virheen; esityksestä esimerkkiesitys | 1 | M | `ruukkilabran-pedagogiikka.html`, `pedagogiikka/` (uusi 5 kg -kuva) | 87.2 | science (5 kg ≈ 124 N), pedagogy, visual | askeleessa 1 ei ole 248 N näkyvissä; kuvan alt ja kuvateksti vastaavat; fi+en |
| **87.8** (8.2) | **Kielitietoinen:** dia 7 yksi suurennettu rivi kerrallaan (koko taulukko lukutilaan); dia 12 heiluri (päätös: oppilastyö vs. virhe) + korjattu rivi + keskustelukysymys; en: brittikirjoitus, `Plain Finnish`, "The same physics in three language versions", desimaalimuoto; dia 13 aikaluvut; lähteet | korjaa Major-virheet ja swipe-ongelman sisällöstä | 1 | M | `kielitietoinen-fysiikan-opetus.html`, kuvat | 87.2; **päätös 1** | science (dia 12), pedagogy, visual | dia 12 laskenta tarkistettu; ei vaakavieritystä dialla 7; fi/en rinnakkaiset |
| **87.9** (8.3) | **FLARE:** vedenkeitinpolku dialle 8 (6 askelta); itsearviointi ≠ todiste; toteutettu/kokeiltu/idea-merkinnät; ylisanat pois; luvut lähteineen; rajaus (ei tekoälyä oppilaalle, ei keskitettyä tallennusta, ei empiirisesti arvioitu) | rehellisyys ja esimerkin jatkuvuus | 1 | M | `flare.html` | 87.2; opettajan lähdetiedot lukuihin | science (fysiikka), pedagogy, visual | dia 4:n esimerkki palaa dialla 8; "lämmöksi" ei esiinny |
| **87.10** (8.4) | **Reflective:** dia 2 tietosuoja-erottelu; dia 13 SDT (Pink pois tai eroteltuna); dia 18 malli/sovellus/agentti; dia 9, 11, 12, 14 lähteet ja rajaukset; dia 22 linkki; dia 23 ja 25 **yksi esimerkki kerrallaan** (tavoite → luonnos → arviointi → parannettu lause → näyttö ymmärryksestä → seuraava aktiviteetti); **reitit 15/30/60–90 min** (`data-route`); konkreettinen ongelma alkuun; teoriat kytketty käytäntöön; brittikirjoitus | suurin yksittäinen sisältöparannus | 1 | L (jaettava 2 PR:ään: A teksti ja virheet; B reitit ja uudet esimerkit) | `reflective-education-in-the-ai-era.html` | 87.2; reitit tarvitsevat 87.4:n (esikatselu muuten tilapäinen) | pedagogy, science (Nobel, work function), visual; **tietosuojatekstin oikeellisuus tarkistettava tarjoajien viralliselta sivulta (ei voitu tässä)** | dia 2 ei väitä, että kaikki päätyy koulutukseen; päiväys näkyvissä; dia 23 ja 25 eivät sisällä yli 50 sanaa |
| **87.11** (8.5) | **Funktio–LLM–agentit–harness:** säilytä taksimittari ja kuitti; reveal-askeleet 78 → 39–55; näkyvä reveal-ilmaisin (87.4:n jälkeen); dia 12: Ruukkilabran oma agenttiesimerkki "kilogrammat/metrit" vaiheet 1–8 (**havainnollinen vs. dokumentoitu merkitty; ennen julkaisua tarkistetaan PR-historiasta**); dia 13 METR päivitys ja rajaukset; dia 14/17 yksi määritelmä; muistiinpanot lukutilaan | esitys on uusi (auditointi 2026-12-10); tiivistyy ennen laajaa käyttöä | 2 | M | `tekoalyagentit.html` | 87.2; METR-luvut tarkistettava | science vain jos luvut; pedagogy; visual | `.f`-ryhmiä 39–55; dian 12 painalluksia ≤ 5; METR-väite sisältää rajaukset ja päiväyksen |
| **87.12** (8.6) | **Kehitystyön organisointi:** yksi konkreettinen tehtävä läpi järjestelmän ("FY4-oppitunnin luominen", 13 vaihetta; **huom.** `.claude/commands/lesson.md` kuvaa vaiheet 0–6 alavaiheineen, joten opettajan 13 vaihetta on määriteltävä ja todennettava siitä ennen kuin ne kirjoitetaan diaan), hylkäysesimerkki, skenenavigaattori, staattinen koko arkkitehtuurikaavio, linkit skeneihin, yksinkertaistettu yleisnäkymä, mobiiliasettelu, sijaintiilmaisin, sanasto, uusinta, kielen säilyminen; erotellaan *toteutettu / havainnollinen / tulevaisuus* | yleisö ymmärtää järjestelmän yhden tehtävän kautta | 2 | L | `kehitystyon-organisointi.html` | 87.6b (mobiilipohja) | visual, pedagogy; ei science | 390 px: ei 52 % -rajausta; `#skene-n` toimii; kielenvaihto säilyttää skenen |
| **87.13** (8.7) | **Kiviruukin lukion painotus:** sisäilma-esimerkki läpi esityksen 10 vaiheessa (vain hyväksytyt aidot kuvat; ei keksittyjä projekteja eikä kumppanuuksia); dia 9 ekosysteemikaavio laajennettavaksi liitteeksi ja 2–3 organisaatiota esiin; dia 10 "kumppanit" → todennetut tai "alueen toimijat"; iframe-esilataus; EN | selkeämpi, rehellinen | 2 | M | `kiviruukin-lukion-painotus.html`, `kiviruukki/` | 87.2; **opettajan lista hyväksytyistä kuvista ja todennetuista kumppaneista** | visual, pedagogy | dia 9 ei vaakavieritystä, pienin teksti ≥ 14 px mobiilissa |
| **87.14** | **Englannin oikoluku kaikkiin esityksiin** (kieli.md luku 11 ja rivikorjaukset): brittikirjoitus, terminologia, Major-virheet | konferenssiyleisö | 2 | M | kaikki *.html (vain en-tekstit) | tehdään esityskohtaisten PR:ien yhteydessä; **ei omana rinnakkaisena PR:nä samaa tiedostoa vastaan** | visual (rivinvaihdot); englannin editorin tarkistus | `One learning material, three language forms` poistunut; yksi oikeinkirjoitus |

## E.3 Portfolio ja lippulaiva (vaihe 4)

### 87.15 Portfolio-lopetus kaikkiin esityksiin — *Pri 2 · M · riippuu 87.3:sta*
- Viimeinen dia: **keskeinen viesti · esimerkki · 1–2 liittyvää esitystä · demo-linkki · lisälukemista · jaettava URL tai QR** (QR generoidaan buildissa SVG:ksi ilman ulkoista palvelua). Tehdään esityskohtaisten PR:ien (87.7–87.13) yhteydessä tai niiden jälkeen; kolme portfolio-kysymystä näkyvät katalogin ryhmittelynä (C.1). **Katselmoinnit:** pedagogy (viesti), visual.

### 87.16 Lippulaivaesitys (15 / 30 min) — *Pri 2 · L · vaiheiden 1–3 jälkeen*
- `building-a-complete-physics-learning-environment.html` (+ fi), storyboard F. Vain todennetut projektitilastot (generoidaan `scripts/esitys_luvut.py`:llä esityspäivänä). Kuvat itse generoituja (ei oikeita ihmisiä). **Katselmoinnit:** science (fysiikkaesimerkki), pedagogy, visual, englannin editori; **tarkista dian 10 virheen status (dokumentoitu vai havainnollinen)**. Reitit 15/30 `data-route`. Sijainti: vasta kun 87.7 (yhden oppilaan polku) ja 87.12 (kehitysprosessi) ovat valmiit, jotta kuvat ja diat voidaan käyttää uudelleen.

## E.4 Testi- ja laatuvaatimukset kaikille PR:ille
- Luonnos-PR heti; `test_esitykset.py` vihreä; ei uusia xfail-rivejä ilman perustetta; ennen–jälkeen-kuvakaappaukset 1280/1920/390 px sekä fi että en (kontaktilehti artefaktina, ei commitoida isoja kuvasarjoja).
- Mitään muuta kuin kyseisen rivin tiedostoja ei muuteta; sisällön muutos tarkoittaa fi+en samassa PR:ssä.
- Opettajan hyväksyntä: figuurit ja sisältö normaalisti `docs/hyvaksynnat.md`:n kautta (A/B).

## E.5 Mitä ei ehdoteta
Kirjautumiset, tilit, henkilötiedot, analytiikka, taustapalvelut, kaupalliset riippuvuudet, JS-frameworkit, kaukosäädin palvelimen kautta, live-tekoälytutor, oppilastietojen keskitetty tallennus, mikään tilasto joka ei ole tiedostosta todennettavissa.

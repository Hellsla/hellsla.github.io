# 75.S2 TSC-2: Flight Plan -rata, lessonkortit, edellinen/seuraava (2026-12-11)

Jaettu muutos (`scripts/jaksot.py`, `templates/site.css`, `.github/workflows/`), ajetaan yksin. PR #1284.

## Mitä muuttui

1. **Yksi lähde saatavuudelle: `jaksot/transatlantic/lessons/`.** `jaksot.lessons(d)` johtaa lessonien luettelon sivutiedostoista:
   numero (tiedoston nimestä), otsikko ja kysymys (`question`-lohko), tila (`"status": "planned"` tiedostossa, muuten avoin) ja vaihe
   (Flight Plan -lohkon `phases[].lessons` [ensimmäinen, viimeinen]). Flight Plan -kortit, TSC.html:n lessonkortit (`"lesson": N`),
   valikko, lessonsivun vaihe- ja numerorivi sekä edellinen/seuraava lukevat vain tätä. Käsin kirjoitettuja lessonlinkkejä kortteihin
   ei enää ole (testi estää; validointi kieltää `href`in `lesson`-kortilla). Lessonin avaaminen tai sulkeminen on yksi sana sen omassa
   tiedostossa.
2. **Flight Plan -rata** (uusi lohkotyyppi `rata`): neljä pysäkkiä (I–IV) vaakana ≥ 720 px, pystynä puhelimella; pysäkit linkittävät
   vaiheiden osioihin (`#phase-1` …, ankkurit ennallaan). Alla vaiheittain lessonkortit: vaihe ja lessonnumero, tila (Open / Planned),
   otsikko, kysymys, linkki. Vanha käsin ylläpidetty `kuva`-lohko ja neljä `kortit`-lohkoa poistuivat Flight Plan -sivulta.
3. **Edellinen/seuraava** lessonsivun alla (+ linkki Flight Planiin); ohittaa suunnitellut lessonit. Rivi "Phase II · Design · Lesson 6 of 16"
   valikon alla.
4. **Valikko**: Mission Control / Flight Plan / Mission Projects / Book Club (vain olemassa olevat sivut; Mission Log lisätään kun sen
   sivu on). 16 lessonia ei ole enää valikossa; lessonsivulla Flight Plan on merkitty (`aria-current="true"`).
5. **Testit**: `scripts/test_tsc_flightplan.py` (yksi lähde, johtaminen: tilan kääntö kopiossa muuttaa vain kortin ja viereiset,
   ei kuolleita linkkejä/ankkureita, jokainen avoin lesson linkitetty kerran, valikko, ei skriptiä/lomaketta/tallennusta) CI:n
   `checks-1`-työssä; `scripts/check_tsc_links.py` (selain, 360/390/768/1280/1440 px: ei sivuttaisvieritystä, linkit näkyvissä,
   ruudun sisällä, ≥ 40 px, osoittavat rakennettuun sivuun ja ankkuriin, suunniteltua lessonia ei linkitetä) `checks-2`-työssä.
   Paikallisesti: 20 sivua × 5 leveyttä, ei löydöksiä.

## Lesson 2 (koordinaattorin vahvistus)

Lesson 2 on julkaistu ja kuuluu jaksoon: kaikki 16 lessonia ovat avoimia, Flight Plan -kortit, rata ja edellinen/seuraava linkittävät ne
kaikki. (Toimeksiannon "1 ja 3–16" koski vain Stage 3 -uusintatyötä.) Tila `"status": "planned"` jää mekanismiksi tulevalle lessonille.
Alla oleva alkuperäinen huomio on historiaa.

## Alkuperäinen huomio (vanhentunut)

- **Lesson 2 on merkitty suunnitelluksi toimeksiannon mukaan** (`lessons/lesson-02.json` `"status": "planned"`): ei korttilinkkiä
  (Flight Plan, Mission Control), ei valikossa, edellinen/seuraava ohittaa sen. Sivu `transatlantic-lesson-2.html` rakennetaan silti
  (sisältöä ei poistettu; poisto vaatisi rivin `docs/site-removals.tsv`) ja `lesson-09.json` linkittää siihen vielä
  ("Lesson 2 · … the cup test"). Jos lesson 2 on tarkoitus julkaista, poista rivi `"status": "planned"` — yksi sana, ei muuta muutosta.
  Jonon rivi 71.10 sanoo "Lesson 2 ei lyhene" (ei kuulu 71.10:n lyhennettäviin), joten tämä on syytä vahvistaa.
- Lessonien 8–16 hrefit (link-PR 2) syntyvät nyt johtamalla; erillistä link-PR:ää ei tarvita.

## Kuvat

| | |
|---|---|
| Flight Plan 1440 px | `flight-plan-1440.png` |
| Flight Plan 768 px | `flight-plan-768.png` |
| Flight Plan 390 px (pysty rata) | `flight-plan-390.png` |
| Lesson 6 alku 390 / 1280 px | `lesson-6-top-390.png`, `lesson-6-top-1280.png` |
| Edellinen/seuraava 390 / 1280 px | `pager-390.png`, `pager-1280.png` |

## Katselmoinnit (2026-12-11)

Visuaalinen: PASS (ei kriittisiä). Pedagoginen: PASS (ei esteitä). Tehdyt korjaukset: tilalaatta vain suunnitellulla lessonilla (avoin kortti
on linkki), suunniteltu kortti neutraali katkoviivakehys (ei vaaleanpunaista täyttöä), kortin tunniste vain "Lesson N", kaikki neljä
pysäkkiä samanvärisiä (ei "olet tässä" -vaikutelmaa), tavutus pois korteista, otsikon alleviivaus ja näkyvä kohdistus kortilla ja pysäkillä,
Flight Plan -painike näkyvästi valittu myös lessonsivulla, lessonien vaihemäärä piilossa puhelimella (rata kertoo sen).
Ei tehty: "Opens later" -rivi suunnitellulle kortille (uusi käyttöliittymäteksti, vaatii opettajan luvan); lesson 9:n maininta lesson 2:sta
(toisen PR:n sisältöä); johdantolauseen sanamuoto; korttiruudukon sarakemäärä.

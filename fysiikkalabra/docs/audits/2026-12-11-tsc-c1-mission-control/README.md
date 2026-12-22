# 75.C1 TSC-1: Mission Control -etusivu (2026-12-11)

PR #1292. Kurssin omat tiedostot (`jaksot/transatlantic/jakso.json`) sekä **pieni jaettu lisäys** (ilmoitettu koordinaattorille): uusi lohkotyyppi `hero`
(`scripts/jaksot.py`, `templates/site.css`) ja CI-askel (`.github/workflows/fysiikkalabra-ci.yml`). Nykyisen sivun rakennetta ei muutettu muilla jaksoilla.

## Sisältöjärjestys (TSC.html)

1. **Hero** (navy #012169, pinkki #FCA5C7): kurssin lause, ISS-valokuva (NASA, `kuvat/iss-sts134-wide.webp`, lähderivi + avattava lähde), kolme lukua.
   Valokuva ladataan heti (`fetchpriority="high"`, ei `loading="lazy"`, leveys ja korkeus annettu); sivun muut kuvat ovat lazy.
2. **Luvut 16 lessonia / 12 projektia / 2 työpajaa**: lasketaan lähteestä (`lessons/`, projektikortit, työpajakortit), ei kirjoiteta käsin.
3. **Nelikortti** Explore the course: Flight Plan, Mission Projects, Book Club, Mission Log (linkit sivuihin, ei käsin kirjoitettuja lessonlinkkejä).
4. **Kaksi työpajaa**: Ahjo (Suomi) ja The Garage (Orlando).
5. What you do · What you will make (neljä korttia) · Perseverance-kuva.
6. Neljä vaihetta (linkit Flight Planin vaiheisiin) · reittikuva.
7. Orlandon kumppanit · suunniteltu matka (planned) · kuu-kuva.
8. Where this can lead (ei lupauksia, "to be confirmed") · Where to start (lesson 1 ja 2, linkit `lessons/`-lähteestä).

Poistettu: "Where do I find?" -pikavalikko (korvaa nelikortti; ei uutta käyttöliittymätekstiä lisätty hero-lauseen ja korttien omia tekstejä lukuun ottamatta),
kaksi kopiota Flight Plan- ja Mission Projects -korteista "Where to start" -lohkosta. Nav: Mission Control / Flight Plan / Mission Projects / Book Club / Mission Log (S2/S4).

## Rajaukset

Ei nimiä, logoja, rahaa eikä yhteystietoja; ei lupauksia (suunniteltu, vahvistetaan); ei tallennusta, seurantaa tai skriptiä. Kuva on olemassa oleva NASA-kuva
lähdemerkinnällä. "Suunnitteilla"-huomautus tulee heron alle (ei ensimmäisen näkymän päälle).

## Testit

- `scripts/test_tsc_missioncontrol.py` (uusi, CI): hero ensin, kuva eager ja muut lazy, luvut lasketaan (kolmas työpajakortti → 3), nelikortin järjestys,
  linkit sivuihin, ei lomaketta/skriptiä/tallennusta/rahaa.
- `test_jaksot.py`, `test_tsc_flightplan.py`, `test_tsc_projects.py`, `test_tsc_missionlog.py`: läpi. `check_tsc_links.py` 21 sivua × 5 leveyttä (360/390/768/1280/1440): ei sivuttaisvieritystä, linkit ≥ 40 px.
- Esikatselu: scrollWidth = ikkunan leveys kaikilla viidellä leveydellä.

## Kuvat

`mission-control-{360,390,768,1280,1440}-top.png`, `mission-control-{390,1280}-full.png`.

## Katselmoinnit (2026-12-11)

Visuaalinen: PASS (ei kriittisiä/major; `review-visual.md`). Pedagoginen: PASS (ei esteitä, 3 major; `review-pedagogy.md`).
Tehty: tavutus pois hero-lauseesta, lähderivin sisennys, väli heron ja huomautuksen välillä, "Begin with lesson 1." (kuvat päivitetty).
Koordinaattorin päätökset katselmoinnin huomioihin:
- Heron lause pehmennettiin: "in a planned collaboration with students in Orlando, Florida (to be confirmed)" (ei lupauksia yhteistyöstä, matkoista tai rahoituksesta).
- `about` ja `create` yhdistettiin yhdeksi lohkoksi "What you do and what you will make" (toisto väheni; ankkuri `#about` poistui, ei viittauksia).
- Työpajalohko pysyy paikallaan (briefin sisältöä). **Pedagoginen katselmoija ehdotti sen siirtoa myöhemmäksi (after "what you will make")**; koordinaattori päättää opettajan kanssa.
- Ei tehty: "Facts"-rivi (tietoja ei ole lähteessä).

## Avoin kysymys opettajalle

Etusivulla ei ole alkamisaikaa, opintopisteitä, arviointia, englannin tasoa eikä ilmoittautumistietoa. Mitä niistä saa kertoa ja miten (ei lupauksia ennen vahvistusta)?
Muut ei-tehdyt ehdotukset: heron painike, "12 projects" -luvun sanamuoto (opiskelija tekee yhden projektin).

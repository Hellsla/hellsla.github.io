# 75.S4 TSC-4: Mission Log -sivun tuki ja tulostettava pohja (2026-12-11)

Jaettu muutos (`scripts/jaksot.py`, `templates/site.css`, `.github/workflows/`), ajetaan yksin. PR #1290.
Rajaus (B 355, B 364): Mission Log on tulostettava lista. Ei tallennusta, ei selaimen storagea, ei palvelinta, ei lomaketta, ei seurantaa;
ei nimiä, logoja, rahaa eikä lupauksia; arviointikehys ei kuulu tähän.

## Mitä muuttui

1. **Lohko `logi`** (Mission Log -lista). Yksi merkintä jokaista avointa lessonia kohden, johdettuna `lessons/`-kansiosta (S2:n yksi lähde),
   tai lohkon `milestones`-lista ({id, title, lessons: [ensimmäinen, viimeinen]}), kun virstanpylväät on päätetty (75.C3). Merkinnässä:
   otsikko, lessonlinkit, lessonin oman wrap-up-lohkon (`id: wrapup`) kysymykset (ei kirjoiteta kahdesti) ja neljä tyhjää ruutua
   (Date, What I did, What I learned, Evidence or link). Ruudut ovat tyhjiä `aria-hidden`-laatikoita: ei `input`-, `form`- eikä skriptiä.
2. **Lohko `lokirivi`** ("Add this to your Mission Log" -rivi lessonsivulle): teksti, mitä kirjoitetaan, ja linkki merkintään, joka sisältää
   tämän lessonin (ankkuri johdetaan; ei käsin kirjoitettua linkkiä). Validointi: vain lessonsivulla, vain jos jaksolla on Mission Log,
   ja lessonin on kuuluttava johonkin merkintään.
3. **Sivu `transatlantic-mission-log.html`** jakso.jsoniin, valikkoon "Mission Log" (S2:n valikko). UI-tekstit `log_add`, `log_open`.
4. **Tulostus**: `@page mission-log` (A4, 14 mm), jokainen merkintä pysyy yhdellä sivulla (`break-inside: avoid`), ruudut kirjoitettavan
   kokoisia, nuoli takaisin ja ohjerivi eivät tulostu. Tarkistettu PDF:nä: 17 sivua (johdanto + 16 merkintää), A4.
5. **Testit**: `scripts/test_tsc_missionlog.py` (CI `checks-1`): merkinnät johdetaan, kysymykset lessoneista, ruudut tyhjiä, ei lomaketta/skriptiä/storagea,
   print-säännöt, rivi ja sen validointi, nimetyt virstanpylväät, suunniteltu lesson ei saa merkintää. `test_tsc_flightplan.py` odottaa nyt
   valikossa Mission Login. `check_tsc_links.py` (selain, 360/390/768/1280/1440 px) tarkistaa myös Mission Login lessonlinkit (≥ 40 px).
   Paikallisesti: 21 sivua × 5 leveyttä, ei löydöksiä; Mission Log ei vieritä sivusuunnassa millään leveydellä.

## Avoimet sisältökysymykset (75.C3, opettaja)

- **Yhdeksän virstanpylvästä.** Niitä ei voi johtaa lessonien datasta, joten sivu on nyt lesson kerrallaan (16 merkintää), ei keksittyjä virstanpylväitä.
  Lähin lähde on toimeksiannon kohta 13 (yhdeksän dokumentoitavaa asiaa: tutkimuskysymykset, suunnitteluideat, valokuvat ja piirrokset, mittaukset ja
  kuvaajat, kohdatut ongelmat, tehdyt muutokset, kansainvälinen yhteistyö, mitä opin, seuraavat askeleet), mutta ne eivät ole lessonin vaiheita
  eikä sitä, mikä lesson kuuluu mihinkin, ole päätetty. Päätettävä: ovatko yhdeksän osiota virstanpylväitä (lessonjakoja) vai
  merkintätyyppejä, ja mitkä lessonit kuuluvat kullekin. Valmis lohko ottaa ne `milestones`-listana ilman koodimuutosta.
- Sivun johdantoteksti ("How to use it") on lyhyt luonnos; sanamuoto tarkistetaan 75.C3:ssa.
- "Add this to your Mission Log" -rivit 16 lessoniin ovat 75.C3:n työtä (lessonin sisältö); komponentti on valmis ja testattu kopiolla.
- Lessonien wrap-up-kysymykset ovat nyt sivulla sellaisinaan; lessonissa 1 ne ovat esittelyn eivätkä virstanpylvään kysymyksiä.

## Kuvat

`mission-log-390.png`, `mission-log-1280.png`, tulostus `mission-log-print-a4.pdf`.

## Katselmoinnit

Alla.

Pedagoginen: PASS (ei P0; `pedagogy.md`). Visuaalinen: PASS (ei kriittisiä; `visual.md`).
Tehdyt korjaukset: sivun teksti sanoo, että ruudut ovat paperia (tulosta tai kopioi vihkoon) ja että vastaukset kirjoitetaan kerran tähän;
ohje tulostaa vain tehdyt lessonit; kirjoitusruudut 30 mm ja 18 mm, tulosteen teksti 11 pt; yhden lessonin merkinnässä otsikko on lessonlinkki
(ei "Lessons: Lesson N" -riviä).
Ei tehty: wrap-up-kysymysten irrottaminen asiayhteydestä (lessonin 10 "Figure 1", lessonin 1 "the work part"; lessonien sisältöä, 75.C3), kysymysten
kohdistus neljään ruutuun (ruutujen nimet ovat opettajan määrittämät), koko sivun kuvakaappaukset 360/390 px (ruudut tarkistettu selaimella: ei sivuttaisvieritystä).

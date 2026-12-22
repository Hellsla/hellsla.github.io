# Esitietokartta: pilotti FY4 (työjono 48, PR 3b)

Suunnitelma: `../2026-12-04-esitietokartta-suunnitelma.md`. Hyväksyntätaulukko (vanhat ja uudet rivit sanatarkasti,
fi, en, fi-easy): [`rivit.md`](rivit.md). Uudet rivit eivät ole hyväksyttyjä ennen B-riviä mainissa.

## Mitä muuttui

- `curriculum.json`: FY4:n 17 luvulla kenttä `prior`, 64 riviä (1–5 lukua kohti). Kohteita: 52 korttia, 0 kokonaista
  lukua, 12 matematiikan rekisterin aihetta.
- `content/en|fi-easy/FY4/*/meta.json`: saman rivin käännös (`prior`).
- `inquiry.json`:n vanhat `prior`-rivit **jätetty paikalleen**. Sivu käyttää `curriculum.json`:n kenttää aina, kun se on,
  joten vanhoja rivejä ei näytetä. Poisto kuuluu PR 11:een (ks. alla).
- Arki- ja yläkoulurivit (fy4-1:n kaksi) eivät ole esitietoja (P4 A); tilalle FY1:n kortit.

## Näkyvät tekstit

64 riviä × 3 kieltä = 192 uutta riviä. Rivin nimi (kortin käsite) tulee kortista, joten se ei ole uutta tekstiä.
Otsikko *Pohjatiedot* ja merkki "Matematiikka" ovat jo hyväksyttyjä (B 235). Pisin suomenkielinen rivi on alle
90 merkkiä (tarkistus `needs.py check`).

## Avoimet päätökset (koordinaattorille)

1. **fy4-16:n esitiedot.** Luku tarvitsee fy4-5:n (voimakuvio), fy4-6:n (kalteva taso ja kitka) ja fy4-14:n
   (rajanopeus), mutta ne eivät ole fy4-16:n `prerequisites`-sulkeumassa (fy4-4, fy4-8), joten tarkistus 8 estää
   rivit. Nyt rivit ovat: Newtonin toinen laki, energiaperiaate, trigonometria. Jos `prerequisites` laajennetaan
   (`fy4-6`, `fy4-14`), voi lisätä kortit `fy4-kitka` ja `fy4-rajanopeus`. Vanha `inquiry.json`-rivi viittasi fy4-6:een.
2. **Vanhojen rivien poisto.** `scripts/test_needs.py` vaatii, että `--from-prior` lukee noin 245 riviä kaikista
   114 luvusta. Yhdenkin kurssin vanhojen rivien poisto rikkoo testin, ja korjaus on jaettu muutos. PR 4–10 voivat
   seurata samaa tapaa (vanhat rivit paikalleen), tai testi korjataan ensin omassa jaetussa PR:ssä.
3. **Käännösten katselmointi.** `reviews.py` luokittelee `meta.json`:n `prior`-lisäyksen rakennemuutokseksi
   (`structure`/`objectives`), jolloin en ja fi-easy vaatisivat täyden pedagogiakatselmoinnin jokaisessa luvussa.
   Edullisin tie on opettajan B-hyväksyntä suomen riveille ja sitten `reviews.py approve-text <id> --lang en|fi-easy`
   (A1). Muuten luokittelu kannattaa korjata jaetussa PR:ssä ennen PR 4–10:tä.

## Pilotti opetti (PR 4–10)

- **Vanhat rivit eivät siirry sanasta sanaan.** Ne ovat yli 90 merkkiä ja päättyvät "(luku *Otsikko*)", jonka
  rivin nimi jo näyttää. Käytännössä jokainen rivi on uusi teksti (P10 A:n "vanhat sanasta sanaan" ei toteudu).
  Siksi `needs.py migrate --write` ei sovi sellaisenaan: rivit kirjoitetaan käsin.
- **`needs.py propose` on karkea.** Korttiehdokkaat lasketaan sanojen esiintymisistä: myöhempien lukujen kortit
  (FY6 jännite, FY5 pulssi) ja luvun omat käsitteet nousevat kärkeen. Lukujen lukeminen tarvittiin: se löysi
  puuttuvat tarpeet (fy4-10 Newtonin kolmas laki, fy4-14 ensimmäinen laki, fy4-13 kiihtyvä liike).
- **Kortin kohde on lukukohtainen.** `fy4-noste` kuuluu korttidatassa lukuun fy4-6, vaikka Noste on fy4-17; kortti
  `fy4-paino` on fy4-6:ssa, joten aiemmat luvut käyttävät `fy3-paino`:a. Tarkista `kortit/*.json`:n `luku`.
- **Sulkeumasääntö (tarkistus 8) rajoittaa.** Saman moduulin esitieto on sallittu vain `prerequisites`-ketjusta.
  Käy jokaisen kurssin ketju läpi ennen rivien kirjoittamista.
- **`needs.closure(lid)` ilman `slots`-parametria kaatuu** (`slots.get` kutsutaan ennen oletuksen asetusta). Kutsu
  `needs.closure(lid, needs.lesson_slots())`; korjaus jaettuun `needs.py`:hyn myöhemmin.
- **Deterministinen kierros on hidas.** `round.py` koko kurssille ylittää kaksi tuntia (noin 20 min luvulta).
  Rivimuutos ei vaadi sim- eikä inquiry-testejä: `lint_lesson.py`, `needs.py check`, `check_i18n.py`,
  `check_layout.py` ja `round.py --skip-checks` riittävät paikallisesti, ja CI ajaa loput.

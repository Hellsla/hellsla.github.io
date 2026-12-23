# Etusivu puhelimessa: uudet lisäykset vievät tilaa (ehdotus, 2026-12-23)

Opettajan pyyntö: etusivun uudet lisäykset (haku, pikalinkit, Jatka-laatta) eivät saa viedä liikaa tilaa puhelimessa;
myös valikko tarkistetaan. **Tämä on vain ehdotus.** Mitään sivun tiedostoa ei ole muutettu, eikä yhtään sivutekstiä
muuteta missään vaihtoehdossa. Vaihtoehdot on piirretty rakennetun sivun päälle tyylipäällyksinä
(`vaihtoehto-*.css`, C:ssä lisäksi mallikoodi `vaihtoehto-C-malli.js`); kuvat teki `kuvat.js` (Playwright, Chromium,
360 × 740 ja 1280 × 800, `main` 4749b0ad).

Lähteet: `scripts/build.py` (`search_box`, `shortcuts`, `start_tile`, `home_tile`, etusivun kokoaminen),
`templates/jatka.js`, `templates/page.html` (ylätunniste ja valikko), `templates/site.css` rivit 86–155 ja 234–284.

## 1. Mikä vie tilaa (360 px, lukija on aloittanut luvun)

| Osa | Korkeus | Miksi |
|---|---|---|
| Ylätunniste | 55 px | logo, valikkopainike, kielivalitsin; kunnossa |
| Otsikko ja ingressi | 117 px | h1 32 px ja kaksi riviä ingressiä |
| Hakukenttä | 48 px (+ 9 px väli) | yksi rivi; kunnossa |
| Pikalinkit (Simulaatiot, Kaavat, Käsitetakomo, YO-kertaus) | **94 px** | `.shortcuts{flex-wrap:wrap}`: neljä 44 px:n painiketta ei mahdu 328 px:iin, joten ne menevät kahdelle riville |
| Jatka-laatta | **193 px** | `min-height:8.75rem`, sisäreunat 1,1 rem, ja neljä kerrosta päällekkäin: "Olet tässä", otsikko kahdella rivillä, vaihepalkki, painikerivi (Jatka ja Tyhjennä) |
| FY1-laatta | 181 px | alkaa vasta kohdasta **571 px**; 740 px:n ruudulla siitä näkyy noin kaksi kolmasosaa eikä FY2 näy lainkaan |

Lisäksi FY1 näkyy kahdesti peräkkäin: Jatka-laatassa ("FY1 · Luku 2", vaihe 4/7) ja heti sen alla FY1-laatassa
("1/8 lukua"). Uudella kävijällä (Aloita) luvut ovat lähes samat: Aloita-laatta 189 px, FY1-laatta alkaa 567 px:stä.

Leveällä näytöllä (1280 px) ongelmaa ei ole: haku ja pikalinkit ovat yhdellä rivillä ja Jatka-laatta on 128 px.
Yksikään vaihtoehto ei muuta 600 px:ää leveämpiä näkymiä (`ennen-1280-jatka.png` ja `B-1280-jatka.png` ovat kuvapisteelleen samat).

## 2. Vaihtoehdot

Kuvassa vasemmalta: nyt, A, B, C.

![Vertailu 360 px, lukija aloittanut](vertailu-360-jatka.png)

Uusi kävijä (nyt, A, B; C on tässä tilassa sama kuin B):

![Vertailu 360 px, uusi kävijä](vertailu-360-uusi.png)

| | Mitä muuttuu | FY1-laatta alkaa | FY2-laatta alkaa | Työ |
|---|---|---|---|---|
| Nyt | | 571 px | 764 px | |
| **A** | Pikalinkit yhdelle vierivälle riville (neljäs näkyy puolikkaana, mikä kertoo että rivi jatkuu); Jatka-laatan vähimmäiskorkeus pois ja sisäreunat pienemmiksi | 508 px (−63) | 701 px | vain CSS, noin 6 riviä |
| **B** | A + Jatka-laatta kahteen sarakkeeseen: teksti ja vaihepalkki vasemmalla, Jatka ja Tyhjennä päällekkäin oikealla; otsikon ja ingressin välit hieman pienemmiksi | 452 px (−119) | 645 px | vain CSS, noin 15 riviä |
| **C** | B + aloittaneella lukijalla erillistä Jatka-laattaa ei ole puhelimessa: kurssin oma laatta korostuu ja saa Jatka-rivin (luku ja vaihe) | 302 px (−269) | 571 px | CSS + `jatka.js` + `test_jatka.py`, `test_home.py` |

Arvio:

- **A** on pienin ja riskittömin. Vierivä rivi on tuttu malli, kosketuskohteet pysyvät 44 px:ssä, mitään ei piiloteta.
  Säästö on kuitenkin vain 63 px.
- **B** on suositus. Jatka-painike pysyy laatan näkyvimpänä asiana, kaikki nykyiset osat ja tekstit säilyvät, ja FY1-laatta
  mahtuu ensimmäiselle ruudulle lähes kokonaan (452 + 181 = 633 px). Pitkä luvun nimi rivittyy kapeammassa
  sarakkeessa kolmelle riville (Aloita-tilan kuva), mutta laatta on silti 133 px (nyt 189 px).
- **C** säästää eniten ja poistaa FY1:n kaksinkertaisen näkymisen, mutta on isompi muutos: laatan sisään ei voi panna
  toista linkkiä (koko laatta on jo linkki), joten Jatka-rivi tarvitsee oman rakenteensa laatan alle; Tyhjennä-painikkeelle
  pitää päättää uusi paikka (mallissa sitä ei ole); ja restyle-päätös B 287 (iso laatta "Olet tässä") muuttuisi puhelimessa.
  Kannattaa tehdä vasta, jos B ei riitä.

Kaikissa: ei vaakavieritystä sivulle, ei alle 40 px:n painikkeita (mitattu `kuvat.js`:llä), ei uusia tekstejä.

## 3. Valikko

![Valikko 360 px](ennen-360-valikko.png) ![Kielivalitsin 360 px](ennen-360-kieli.png)

Valikko ja kielivalitsin toimivat 360 px:ssä: kahdeksan 44 px:n riviä, ei leikkautumista, ei vaakavieritystä.
Kolme huomiota:

1. **Haku on etusivulla kahdesti.** Alle 420 px:n suurennuslasi piilotetaan ylätunnisteesta ja Haku on valikon
   ensimmäinen rivi, vaikka hakukenttä on etusivulla heti otsikon alla. Ehdotus: etusivun valikosta Haku-rivi pois.
2. **Moduulit-rivi vie etusivulla samalle sivulle.** `front_chrome` poistaa Moduulit-linkin etusivun ylätunnisteesta,
   mutta ei valikon listasta. Ehdotus: sama poisto valikon riviin. Kohdat 1 ja 2 yhdessä: etusivun valikko 8 → 6 riviä.
3. **Pikalinkkien neljä sivua eivät ole valikossa.** Muilta sivuilta niihin pääsee puhelimella vain etusivun kautta.
   Jos ne lisätään valikkoon (nykyisillä nimillään), etusivun pikalinkkirivin voisi puhelimessa jättää kokonaan pois
   (48 px lisää). Tämä muuttaa valikon sisältöä, joten se on opettajan päätös; en suosittele sitä ensimmäiseksi,
   koska pikalinkit ovat juuri se uusi asia, jonka halutaan näkyvän.

## Opettajalta tarvitaan

- Valinta A, B tai C (suositus B).
- Valikon kohdat 1 ja 2: kyllä vai ei. Kohta 3: kyllä vai ei.

Toteutus on jaetun tiedoston muutos (`templates/site.css`, kohdissa 1–2 `scripts/build.py`), joten se kulkee omana
pull requestinaan yksin (CLAUDE.md, sääntö 3) testeineen (`test_home.py`, `test_jatka.py`, `check_layout.py`).

## Kuvat

`ennen-360-jatka.png`, `ennen-360-uusi.png`, `ennen-1280-jatka.png`, `ennen-1280-uusi.png`, `A-360-*.png`,
`B-360-*.png`, `C-360-jatka.png`, `B-1280-jatka.png` (sama kuin ennen), `ennen-360-valikko.png`, `ennen-360-kieli.png`.

## Lisäys 2026-12-23: tarvitaanko B:tä vielä, kun pikalinkkejä on kaksi?

Valikon muutos (#1968) siirtää Kaavat ja Käsitetakomon valikon Materiaalit-kohtaan, joten etusivulle jäävät pikalinkit
Simulaatiot ja YO-kertaus. Ne mahtuvat 360 px:ssä yhdelle riville ilman vieritystä. Kuvassa vasemmalta: nyt (`main`),
valikon muutoksen jälkeen, ja sen päälle vaihtoehto B.

![Nyt, valikon muutoksen jälkeen, ja B sen päälle](pikalinkit-ja-B-360-jatka.png)

Uusi kävijä:

![Sama, uusi kävijä](pikalinkit-ja-B-360-uusi.png)

| | Pikalinkit | Jatka-laatta | FY1-laatta alkaa |
|---|---|---|---|
| Nyt (`main`) | 94 px, kaksi riviä | 193 px | 571 px |
| Valikon muutoksen jälkeen | 44 px, yksi rivi | 193 px | 520 px (−51) |
| + vaihtoehto B | 44 px | 138 px | 452 px (−119) |

B:stä jää jäljelle Jatka-laatan kaksi saraketta ja otsikon pienemmät välit (68 px lisää). Vierivää pikalinkkiriviä ei
enää tarvita. Jo ilman B:tä koko FY1-laatta mahtuu 740 px:n ruudulle (se päättyy kohtaan 701 px); B:n kanssa näkyy
lisäksi FY2-laatan alku (FY1 päättyy kohtaan 633 px).

# Kuvakorjaukset 117.8, 117.10, 117.11 ja 117.13 (luonnos, odottaa opettajan hyväksyntää)

Katselmointeja ei ole ajettu eikä hyväksyntöjä kirjattu. Muuttuneet luvut putoavat sivustolta, jos tämä yhdistetään ennen hyväksyntää ja kirjausta.

NYT/UUSI-parit ovat tässä kansiossa (`*.jpg`, leveydet 1280 ja 390 px).

## 117.10

| Kohta | Tila |
|---|---|
| `fy9-energia-pankki` `tikapuut-kohteet` (kuva `fy2-2/tikapuut-kohteet`) | **Oli jo kunnossa.** Nykyisessä kuvassa mikään viiva ei kulje tekstin läpi (katsottu 390 ja 1280 px); FY1–FY2:n kuvakierros siirsi tunnuksen. |

## 117.11

| Kohta | Tila |
|---|---|
| fy6-4 `series`, `mixed`, `task-parallel`, `task-mixed`, `siirto-mixed` | **Korjattu:** johdin ulottuu pariston levyihin (`mixed`-kuvan molemmat piirit). Vain rasterikuva muuttui. |
| fy6-13 `source()` | **Korjattu:** turha valkoinen suorakulmio poistettu. Sivun kuva on rasterikuva, joten sivulla mikään ei muutu (ei kuvaparia); muutos näkyy vain kalvoissa, jotka piirtävät `structure()`-kuvan. |
| fy6-1 valkoiset täytöt | **Korjattu** piirretyissä kuvissa `virhe-kaavio` ja `task-switch`: johdin katkaistaan merkin kohdalla. `hero`n läpikuultavat heijastukset jätetty. |
| fy4-5 `hissi-c` | **Korjattu:** nopeusnuoli ja tunnus sinisiksi, tekstivastine fi, en, fi-easy. Huom: kuva on väärä vaihtoehto ("nopeus voimana"), ja sininen väri voi paljastaa sen hieman helpommin. |
| `rutiini-energiahavio` (fi, en) | **Korjattu:** E_k oranssi (#e8590c, teksti #b84700), W violetti (#7048e8), kuten fy4-8:n energiapylväissä. |
| `fy9-rutiini-noste` (fi, en) | **Korjattu:** nostevoiman nuoli tulee alta ja kärki koskettaa kappaletta. |

## 117.8

| Kohta | NYT | UUSI | Tila |
|---|---|---|---|
| fy7-4, kaksi tehtäväratkaisua (fi, en, fi-easy) | $F_\text{B}$ | $F_\text{m}$ (kuten fy7-2 ja fy7-5) | **Korjattu** (tekstimuutos, vaatii hyväksynnän) |
| FY5-koe, sukeltaja (en: `solutions.md`, `tasks.json`) | $F_\text{d}$, $r_\text{d}$ | $F_\text{diver}$, $r_\text{diver}$ | **Korjattu** (tekstimuutos, vaatii hyväksynnän) |
| fy5-2 (en), laatikko ja sukeltaja | $F_\text{b}$, $F_\text{d}$ | $F_\text{box}$, $F_\text{diver}$ | **Ei tehty.** Laatikon tunnus on myös simulaation teksteissä (`lang/en.json`, yhteinen tiedosto). Valmis muutos: `fy5-2-en-tunnukset.patch` (`git apply` juuresta); yhdistettävä katselmointien kanssa. |
| FY6 fy6-10 ja koe, $F_\text{B}$ | | | **Oli jo kunnossa:** palloon B kohdistuva voima ($F_\text{A}$:n pari). |
| FY14 magneettisimulaatio, $F_B$ (`assets/sims/fy14/magnetic/sim.js`) | $F_B$ | $F_\text{m}$ | **Ei tehty:** simulaation muutos vaatii täydet katselmoinnit. |
| fy5-8, jousen voima $F_\text{v}$ (en), `sim.js:188` | $F_\text{v}$ | | **Ei tehty**, vain raportti: simulaation muutos vaatii täydet katselmoinnit. |

## 117.13: kuvat ilman kirjattua hyväksyntää

Arkit: `arkki-117-13-1.jpg` (FY8) ja `arkki-117-13-2.jpg` (FY7, FY9), yhteensä 16 kuvaa. Kuvia ei muutettu. Luettelossa ovat myös `fy9-harjoituskoe/hero` ja `plan`, joilta hyväksyntä puuttuu samoin. Harjoituskokeen ratkaisukuvaajat on jo hyväksytty.

Fysiikan virheitä en havainnut. Pieniä huomioita:

- `fy8-8/chart`: "liian vähän: β⁺" jättää sanan "neutroneja" sanomatta.
- `fy8-8/spectrum`: Comptonin reunoja on kaavakuvassa yksi; Co-60:n mitatussa spektrissä niitä on kaksi.
- `fy7-k7-graph`: kulmakerroin antaa 2,75 mm·K (kirjallisuudessa 2,898); ratkaisu käsittelee eron.
- `fy9-koe/pie`: osuuksien summa on 102 %; sivun teksti sanoo tämän.

## Muuta huomattua (ei muutettu)

- `fy9-rutiini-noste`: painon nuoli jatkuu altaan pohjan läpi (näin jo ennen).
- Kalvot (toisen istunnon alue) voivat näyttää fy4-5:n `hissi-c`-kuvan erikseen; niitä ei tarkistettu.

## Tarkistukset

- `check_lesson.py` fy6-4, fy6-1, fy7-4: kaikki läpi. fy6-13 ja fy4-5 samoin; hitaimmat leveydet ajettiin erikseen `check_layout.py`:llä aikarajan takia. Selain oli istunnon oma, ei CI:n kuva.
- `fbdspec.py check`, `practice.py check`, `rutiini.py check`, `figcat.py build`, `test_figimage.py`, `test_notation.py`: läpi.
- `figimage.py check` (11 ilmoitusta) ja `test_figcat.py` (puuttuva `preview/fy1-4.html`) epäonnistuvat samoin `main`-haarassa.
- Jokainen kuvapari on katsottu 390 ja 1280 px:llä.

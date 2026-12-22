# Virhevihjeiden tekstiehdotus (86.8, odottaa opettajan hyväksyntää)

**Vanhentunut (86.9):** tekstit on sittemmin hyväksytty muutettuina (B 411, B 412, B 418) ja ne ovat `lang/`-tiedostoissa; voimassa olevat sanamuodot ovat siellä.

Nämä tekstit **eivät ole sivustolla**. Moottori (`scripts/virhe_saannot.py`, `templates/virhe.js` `flDiagnose`, `templates/lesson.js`) hakee tekstit
avaimilla `virhe_<perhe>_<porras>` kielitiedoston `js`-lohkosta; kun avainta ei ole, näkyy nykyinen yleinen viesti ("Ei aivan. Yritä uudelleen.").
Hyväksytyt tekstit lisätään `lang/`-tiedostoihin 86.9:ssä. Ennen sitä jokainen teksti kulkee `pedagogy-reviewer`in ja `science-reviewer`in kautta (B 409).

Säännöt: porras 1 on kysymys eikä paljasta menetelmää; porras 2 on täsmällisempi ja viittaa ratkaisuun (korvaa nykyisen `check_give_up`-lauseen sillä
kertaa); porras 3 näkyy **vasta kun oppilas avaa Vastauksen tai ratkaisun** (B 409). Mikään teksti ei sisällä lukuarvoa, oikeaa vastausta eikä
tehtävän lauseketta. Tekstit ovat perhekohtaisia, eivät tehtäväkohtaisia, joten ne toimivat jokaiselle tehtävälle ja satunnaistetulle arvolle.

## Perhe `kerto-jako` (kerto- ja jakolasku vaihtuneet)
Näkyy, kun oppilaan luku on sama kuin jos tehtävän yksi kerto- tai jakolasku olisi tehty toisin päin.

| Porras | fi | en | fi-easy |
|---|---|---|---|
| 1 | Mieti, miten haettu suure riippuu annetuista suureista: kasvaako se vai pienenee, kun jokin annettu suure kasvaa? | Think about how the quantity you are looking for depends on the given quantities: does it grow or shrink when one of them grows? | Mieti, mitä haettavalle suureelle tapahtuu, kun jokin annettu luku kasvaa. Kasvaako se vai pienenee? |
| 2 | Kirjoita ensin kaava symboleilla ja katso, mitkä suureet ovat osoittajassa ja mitkä nimittäjässä. Sijoita luvut vasta sen jälkeen. Vastaus ja ratkaisu löytyvät alta. | Write the formula with symbols first and see which quantities are in the numerator and which in the denominator. Put in the numbers only after that. The answer and the solution are below. | Kirjoita ensin kaava kirjaimilla. Katso, mikä luku jaetaan ja millä. Laske luvuilla vasta sitten. Vastaus ja ratkaisu ovat alla. |
| 3 | Katso luvun Selitä-osasta, miten haettu suure määritellään, ja vertaa omaa laskuasi Sovella-osan mallitehtävään. | Look in the chapter's Explain section at how the quantity is defined, and compare your calculation with the worked example in the Apply section. | Katso luvun Selitä-osasta, miten haettu suure lasketaan. Vertaa omaa laskuasi Sovella-osan esimerkkiin. |

## Perhe `kaanteinen` (osamäärä väärin päin)
| Porras | fi | en | fi-easy |
|---|---|---|---|
| 1 | Mieti, kumman suureen pitäisi olla toisen "osa" eli kumpi jaetaan kummalla. Mitä yksikköä haettu suure käyttää? | Think about which quantity is divided by which. What unit does the quantity you are looking for have? | Mieti, kumpi luku jaetaan kummalla. Mikä on haettavan suureen yksikkö? |
| 2 | Tarkista yksiköistä, onko tuloksesi yksikkö se, jota haetaan. Yksiköt kertovat, kumpi suure kuuluu osoittajaan. Vastaus ja ratkaisu löytyvät alta. | Check from the units whether your result has the unit you are looking for. The units tell which quantity belongs in the numerator. The answer and the solution are below. | Katso yksiköistä, onko tuloksella oikea yksikkö. Yksiköistä näkee, kumpi luku jaetaan. Vastaus ja ratkaisu ovat alla. |
| 3 | Katso luvun Selitä-osasta haetun suureen määritelmä ja yksikkö ja vertaa Sovella-osan mallitehtävään. | Look in the Explain section at the definition and unit of the quantity and compare with the worked example in the Apply section. | Katso Selitä-osasta, miten haettu suure ja sen yksikkö määritellään. Vertaa Sovella-osan esimerkkiin. |

## Perhe `potenssi` (potenssi tai neliöjuuri unohtui; vaatii saman virheen kahdesti)
| Porras | fi | en | fi-easy |
|---|---|---|---|
| 1 | Onko jokin suure kaavassa toisessa potenssissa tai neliöjuuren sisällä? Mitä tapahtuu tulokselle, kun tuo suure kaksinkertaistuu? | Is any quantity in the formula squared or under a square root? What happens to the result when that quantity doubles? | Onko jokin luku kaavassa toisessa potenssissa tai neliöjuuren alla? Mitä tulokselle tapahtuu, kun se luku kaksinkertaistuu? |
| 2 | Kirjoita kaava ja merkitse potenssit tai juuret näkyviin ennen sijoitusta. Tarkista, että olet laskenut ne mukaan. Vastaus ja ratkaisu löytyvät alta. | Write down the formula and mark the powers or roots before putting in numbers. Check that you have included them. The answer and the solution are below. | Kirjoita kaava ja merkitse potenssit tai juuret. Tarkista, että laskit ne mukaan. Vastaus ja ratkaisu ovat alla. |
| 3 | Katso luvun Selitä-osasta, miksi suure esiintyy kaavassa potenssina, ja vertaa Sovella-osan mallitehtävään. | Look in the Explain section at why the quantity appears as a power in the formula and compare with the worked example in the Apply section. | Katso Selitä-osasta, miksi luku on kaavassa potenssina. Vertaa Sovella-osan esimerkkiin. |

## Huomioita katselmoinnille
- Porras 3 mainitsee Selitä- ja Sovella-osat tekstinä; **linkit** (olemassa olevat ankkurit `#selita`, `#sovella`) ovat mahdollisia vasta, kun viesti saa sisältää HTML:ää. Ensimmäinen versio on pelkkää tekstiä.
- Toimeksiannon FY3-esimerkki ("Mieti, mitä paineelle tapahtuu, kun sama voima jakautuu suuremmalle pinta-alalle…") on tehtäväkohtainen; se vaatisi tehtäväkohtaisen tekstikentän, jota B 409 ei sallinut. Perheteksti 1 on sen yleistetty muoto. Jos opettaja haluaa tehtäväkohtaisen version pilottitehtävälle, se on oma päätös (`kertaus/virhevihjeet.json`, suunnitelma 3, 86.9).
- Perheen virheelle ei ole omaa kirjoitusvirhe- eikä etumerkkiviestiä: etumerkki, 10^k, aika/nopeus ja kelvin hoitaa nykyinen `flMistake`.

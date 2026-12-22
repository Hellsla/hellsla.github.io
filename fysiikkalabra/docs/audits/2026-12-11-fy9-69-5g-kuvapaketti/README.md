# 69.5g: kuvapaketti opettajalle (FY9:n käsin tehdyt tason 1–2 tehtävät: fy9-magnetismi-valo ja fy9-moderni)

Tämä erä käyttää **vain olemassa olevia, jo hyväksyttyjä kuvia** (`figcat`-katalogin FY7- ja FY8-kuvat, vain "safe"-kuvat, jotka eivät paljasta vastausta): uusia kuvia ei piirretty, joten opettajan kuvahyväksyntää ei tarvita (B 366). Tehtävä viittaa kuvaan tunnisteella (`figure`). Uusia kuvatiedostoja ei lisätty `docs/audits/`-kansioon, joten pienennystä ei tarvittu.

Kuvalliset tehtävät: **37 / 56 (66 %)** (raja 25 %); tason 1: 36 ja tason 2: 20 tehtävää, fi, fi-easy, en. Mittari `python scripts/valmentaja.py report`.

Katselmoinnit (`python scripts/reviews.py pankki-status`): kolme PASS kummallekin yksikölle ensimmäisellä kierroksella, raportit `content/fi/FY9/pankki/<yksikkö>/review/`. JSON-escape, `\text`-käyttö ja `$`-parit tarkistettiin skriptillä ennen katselmointia (ei ohjausmerkkejä, ei `·`/`×` merkkiä `\text`in sisällä). Avoimet Polish-kohdat on kirjattu raportteihin. Tämä on viimeinen erä: kaikki 14 aiheyksikköä on tehty.


## fy9-magnetismi-valo: 19 / 28 kuvallista

| tehtävä | nimi | kuva |
|---|---|---|
| p-2 | Hiukkasen varauksen merkki | fy7-2/track-sign |
| p-3 | Kaksi magneettia päät vastakkain | fy7-1/two-magnets |
| p-5 | Vakio vuo ei indusoi jännitettä | fy7-5/flux-task |
| p-6 | Hilaspektrin värit | fy7-13/spectrum-q |
| p-9 | Polarisaattorin läpi pääsevä osuus | fy7-15/graph-task |
| p-12 | Johtimen virta kuvaajasta | fy7-3/wire-graph-task |
| p-13 | Induktiojännite vuokuvaajasta | fy7-5/flux-task |
| p-15 | Generaattorin taajuus kuvaajasta | fy7-7/trace |
| p-16 | Lasin taitekerroin astelevystä | fy7-10/protractor |
| p-18 | Kappaleen lämpötila spektristä | fy7-9/spectrum-task |
| p-19 | Hiukkasen massa radan säteestä | fy7-2/r-points |
| p-20 | Käämin kierrosluku pituutta kohti | fy7-3/coil-fit |
| p-21 | Magneettivuon tiheys virtavaa'alla | fy7-4/balance-points |
| p-22 | Magneettivuon tiheys kulmakuvaajasta | fy7-4/force-angle |
| p-23 | Vuon muutos kuvaajasta | fy7-5/flux-task-2 |
| p-25 | Valon aallonpituus hilakokeesta | fy7-13/setup-q |
| p-26 | Malusin lain mittaus | fy7-15/fit |
| p-27 | Pyörrevirtajarru ja pääteliike | fy7-6/brake-task |
| p-28 | Rajakulma kuvaajasta | fy7-12/graph-curve |

## fy9-moderni: 18 / 28 kuvallista

| tehtävä | nimi | kuva |
|---|---|---|
| p-2 | Kumman metallin irrotustyö on suurempi? | fy8-1/kuvaaja-ab |
| p-3 | Mitä spektriviivat kertovat? | fy8-2/lamp-spectrum |
| p-4 | Suurin fotonin energia | fy8-3/levels-task |
| p-6 | Missä sidosenergia on suurin? | fy8-11/sidosenergia-luku |
| p-11 | Metallin A irrotustyö | fy8-1/kuvaaja-ab |
| p-12 | Siirtymän aallonpituus | fy8-3/levels-task |
| p-13 | Vetyatomin fotonin energia | fy8-5/levels-n4 |
| p-14 | Hajoamisvakio kuvaajasta | fy8-9/aktiivisuus |
| p-16 | Annosnopeus betoniseinän takana | fy8-13/vaimennus |
| p-18 | Suojalevyn paksuus | fy8-12/tuntematon |
| p-19 | Irtoavien elektronien liike-energia | fy8-1/kuvaaja-ab |
| p-20 | Planckin vakio LEDeistä | fy8-6/ryhma |
| p-21 | Laserin teho fotonien määrästä | fy8-7/rate-task2 |
| p-22 | Gammafotonin aallonpituus | fy8-8/spectrum |
| p-23 | FDG-ruiskun aktiivisuus | fy8-14/fdg |
| p-24 | Luu ja pehmytkudos röntgenkuvassa | fy8-14/kontrasti-points |
| p-26 | Fissiossa vapautuva energia | fy8-10/kayra-points |
| p-27 | Atomin ja ytimen kokoero | fy8-15/skaalat |

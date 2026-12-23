## Luvun paikka pilotissa

Luku on pilotin tunnit 2 ja 3 (2 × 75 min). Tunnilla 2 ryhmä oppii menetelmän omalla mittauksella. Tunnilla 3 se käyttää menetelmää todisteeseen EV-03, jonka jaat itse. Sivulla on vain ohjeet: tapauksen mittausaineistoa, odotettuja tuloksia tai tulkintoja ei ole sivulla eikä tässä tiedostossa.

Odotetut tulokset, tunnilla annettava lisätieto ja vihjeportaat ovat vain omassa avaintiedostossasi.

## Tunti 2: Jäähtymiskoe (75 min)

- **0–10 min, Pohdinta ja Ennusta.** Avauskysymys parin kanssa, kertaustehtävä yksin. Kumpikin ennuste lukitaan ennen kuin vettä kaadetaan. Älä kerro oikeaa vastausta: palaute tulee omasta mittauksesta.
- **10–35 min, Tutki (koe).** Kaksi astiaa, lukema minuutin välein $20\,\text{min}$. Mittauksen aikana kirjaaja laskee taulukkoon sarakkeet $T - T_\text{ymp}$ ja $\ln\,(T - T_\text{ymp})$ ja tarkistaja piirtää pisteitä sitä mukaa. Näin odotusaika ei ole tyhjää.
- **35–55 min, analyysi.** Suoran sovitus, aikavakio kummallekin astialle, epävarmuus ympäristön lämpötilan ääriarvoilla. Käy taululla yhdessä vain Esimerkin 1 vaiheet Periaate ja Kaava; loput ryhmät lukevat itse.
- **55–65 min, simulaatio ja tulkinta.** Ryhmä asettaa omat arvonsa malliin ja tekee kokeen *Kuinka leveä aikaväli on?* Kysy: missä oma mittaus poikkeaa mallista ja miksi?
- **65–75 min, päiväkirja.** Aikavakiot, epävarmuudet ja mallin rajat Tutkintakansioon. Ennusteiden palaute avataan.

**Vähimmäistulos kaikille:** yhden astian $\tau \pm \Delta\tau$ ja yksi virke mallin rajoista.

**Jos koe ei ehdi tai epäonnistuu:** tiedostossa `vara-aineisto-tunti2.csv` on kahden astian mittaussarja minuutin välein (huoneen lämpötila $21{,}5 \pm 1{,}0\,{}^\circ\text{C}$). Se on mallista laskettu esimerkkiaineisto, ei mittaus: sano se ryhmälle. Sovitus antaa aikavakioiksi noin $17 \pm 1\,\text{min}$ ja $26 \pm 1\,\text{min}$ (`tarkista.py`).

## Tunti 3: Lämpöhistoria (75 min)

- **0–5 min, aloitus.** Kerrataan edellisen tunnin tulos: mitä $\tau$ tarkoittaa ja miksi tulos on väli.
- **5–25 min, aineisto auki ja havainnot.** Tiedosto taulukkolaskentaan, jokainen kanava kuvaajaksi, havainnot kellonaikoineen ilman tulkintaa. Ennuste aikavälistä kirjataan ennen sovitusta.
- **25–50 min, sovitus.** Mallin testaus valittuun osaan, aikavakio, alkuhetki ääriarvoilla.
- **50–65 min, tulkinta.** Mitä tulos tukee, mitä vastaan se puhuu, mitä siitä ei voi päätellä. Lausuntojen väitteet, joita aineisto voi testata.
- **65–75 min, tutkintataulu.** Yksi rivi taululle.

Tämä on pilotin tiukimpia tunteja. Tiedoston avaaminen (puolipiste-erotin, desimaalipilkku) vie helposti kymmenen minuuttia. Kokeile se etukäteen koulun ohjelmalla ja harkitse, jaatko tiedoston valmiiksi taulukkona.

**Vähimmäistulos kaikille:** kuvaaja, havainnot kellonaikoineen ja karkea aikaväli ilman sovitusta. Sovitettu haarukka on laajennus.

**Jos sovitus ei ehdi:** ryhmä kirjaa karkean välin ja tekee sovituksen seuraavan tunnin alussa tai kotona. Mittaus ei siirry kotiin, analyysi saa siirtyä.

## Valmistelu

- Lämmin vesi: enintään $60\,{}^\circ\text{C}$ (suunnitelman päätös 6). Turvaohjeet annat suullisesti.
- Astiat: kaksi samanlaista ryhmää kohti, jotta vain veden määrä muuttuu. Kansi tai sen puute muuttaa aikavakiota paljon: päätä, kumpaa käytetään, ja pidä se samana.
- Lämpömittarit tai anturit: tarkista, että ne näyttävät samassa vedessä samaa. Ero kirjataan ja otetaan huomioon vertailussa.
- Simulaatio: `assets/sims/csi/jaahtyminen` (hyväksytyt tekstit erikseen). Kokeile, että kokeen alkuarvot ($60\,{}^\circ\text{C}$, $21\,{}^\circ\text{C}$, $20\,\text{min}$, $\pm 1\,{}^\circ\text{C}$) ovat liukujen alueella.
- Tunti 3: todiste EV-03 ja tunnilla annettava lisätieto avaintiedostosi mukaan. Jaa vain aineistotiedostot.

**OPETTAJA PÄÄTTÄÄ**

1. Lisätäänkö sivulle muuta turvatekstiä kuin virke ”Veden lämpötila on enintään $60\,{}^\circ\text{C}$. Opettaja kertoo turvaohjeet ennen työn alkua.” Luonnoksessa ei ole muuta. Ehdotus, jos haluat tekstin sivulle: ”Kaada vesi astiaan pöydällä, älä kädessä. Pidä astia kaukana pöydän reunasta ja laitteista. Pyyhi roiskeet heti.”
2. Kuka kaataa lämpimän veden: opettaja vai ryhmän jäsen.
3. Käytetäänkö kantta. Ilman kantta haihtuminen nopeuttaa jäähtymistä alussa ja mittaus poikkeaa mallista enemmän. Simulaation oletus on kansi.
4. Elohopeattomat lasilämpömittarit vai anturit: kumpi on käytössä, ja saako niillä sekoittaa.

## Yleiset virhekäsitykset

- **”Jäähtyminen on tasaista.”** Pyydä vertaamaan ensimmäisen ja viimeisen viiden minuutin lämpötilan laskua omasta taulukosta.
- **”Aikavakio on aika, jossa vesi on jäähtynyt.”** Ajassa $\tau$ ero pienenee $37\,\%$:iin. Näytä simulaatiosta, että käyrä jatkuu.
- **”Logaritmi otetaan lämpötilasta.”** Yleisin laskuvirhe. Jos ryhmän kuvaaja kaartuu, kysy ensin, mitä pystyakselilla on.
- **”Väärä $T_\text{ymp}$ ei haittaa.”** Se kaartaa logaritmikuvaajan loppupäätä ja muuttaa aikavakiota. Tästä saadaan epävarmuusarvio.
- **”Suurempi vesimäärä jäähtyy yhtä nopeasti, koska vesi on samaa.”** Aikavakio ei ole aineen ominaisuus vaan kappaleen ja ympäristön.
- **”Laitteen kello on oikea aika.”** Tunnilla 3 jokainen kellonaika kirjataan sanoilla ”laitteen kellolla”. Kelloa ei pilotissa tarkisteta.
- **”Data todistaa, mitä tapahtui.”** Aineisto tukee väitettä tai on sen kanssa ristiriidassa. Pyydä ryhmää keksimään jokaiselle havainnolle kaksi selitystä.
- **”Tarkempi luku on parempi vastaus.”** Sekunnin tarkkuudella annettu alkuhetki ilman väliä on huonompi vastaus kuin perusteltu väli.

## Eriyttäminen

- **Nopeat:** aikavakion epävarmuus myös jyrkimmän ja loivimman suoran avulla; vertailu siihen, mitä $\tau = \tfrac{C}{G}$ ennustaa, kun vesimäärä kaksinkertaistuu; tehtävä *Kolme väitettä lämpötilakäyrästä*.
- **Tukea tarvitsevat:** tunnilla 2 aikavakio kahdesta pisteestä (tehtävä *Teemukin aikavakio*) ennen suoran sovitusta; tunnilla 3 vähimmäistulos ja yksi lause siitä, mitä ei voi päätellä.

## Havainnointi

Formatiiviset huomiot, ei pisteitä: onko ennuste kirjattu ennen mittausta, onko aikavakiolla epävarmuus, onko tunnin 3 tulos väli ja mainitaanko kello, onko havainto kirjattu erillään tulkinnasta. Ryhmän vastausta ei arvioida sen mukaan, osuuko se avaimeen, vaan sen mukaan, onko se perusteltu.

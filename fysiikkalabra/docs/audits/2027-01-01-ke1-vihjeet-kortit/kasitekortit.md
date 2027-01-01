# KE1: käsitekortit (ehdotus 125.2, 2027-01-01)

Mitään ei ole vielä lisätty sivuille. Opettaja hyväksyy tekstit ensin. Yhteensä 60 korttia.

Määritelmät on otettu julkaistuista luvuista, ja sanaston määritelmien kanssa niiden pitää olla samaa mieltä. Tunnus (`id`) on pysyvä, kun kortit on julkaistu, koska opiskelijan oma kertauspakka tallentuu sen alle. Englanninkieliset kortit (`kortit/en/ke1.json`) tehdään suomenkielisten hyväksynnän jälkeen.

## ke1-1 · Kemikaalit ja turvallisuus (7 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Kemikaali | Mikä tahansa aine tai seos. Sana ei tarkoita, että aine olisi myrkyllinen. |  |  | `ke1-kemikaali` |
| Varoitusmerkki | Kärjellään seisova punareunainen neliö, jonka musta kuva kertoo vaaran laadun (CLP-asetus). |  |  | `ke1-varoitusmerkki` |
| Huomiosana | Pakkauksen sana Vaara tai Varoitus. Vaara kertoo vakavammasta vaarasta. |  |  | `ke1-huomiosana` |
| Vaaralauseke | Lause, joka kertoo, millaista haittaa tuote voi aiheuttaa. |  |  | `ke1-vaaralauseke` |
| Turvalauseke | Lause, joka kertoo, miten vaara vältetään tai miten toimitaan vahingossa. |  |  | `ke1-turvalauseke` |
| LD50-arvo | Annos kehon massakiloa kohti, johon puolet koe-eläimistä kuolee. Mitä pienempi arvo, sitä akuutisti myrkyllisempi aine, kun eläinlaji ja antotapa ovat samat. |  |  | `ke1-ld50-arvo` |
| ADI-arvo | Hyväksyttävä päivittäinen saanti: määrä kehon massakiloa kohti, jonka ihminen voi arvion mukaan saada joka päivä koko elämänsä ajan ilman merkittävää terveyshaittaa. | $m(\text{aine}) = \text{ADI} \cdot m(\text{ihminen})$ | aineen massa on A D I kertaa ihmisen massa | `ke1-adi-arvo` |

## ke1-2 · Kemia työssä ja opinnoissa (5 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Tuotteen elinkaari | Vaiheet raaka-aineista materiaaleiksi ja tuotteeksi, käyttöön ja lopuksi kierrätykseen tai jätteeksi. |  |  | `ke1-tuotteen-elinkaari` |
| Kiertotalous | Tuotteet ja materiaalit pidetään käytössä mahdollisimman pitkään: niitä korjataan, käytetään uudelleen ja lopuksi kierrätetään. |  |  | `ke1-kiertotalous` |
| Laborantti | Ottaa näytteitä, valmistaa liuoksia ja analysoi niitä esimerkiksi teollisuuden laadunvalvonnassa tai tutkimuksessa. |  |  | `ke1-laborantti` |
| Prosessinhoitaja | Huolehtii siitä, että tehtaan valmistus sujuu oikein ja turvallisesti. |  |  | `ke1-prosessinhoitaja` |
| Lähteen arviointi | Kysytään, kuka julkaisee, miksi, milloin se on päivitetty ja löytyykö sama tieto muualta. |  |  | `ke1-lahteen-arviointi` |

## ke1-3 · Atomin rakenne (8 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Protoni | Ytimen hiukkanen, jolla on positiivinen varaus. |  |  | `ke1-protoni` |
| Neutroni | Ytimen hiukkanen, jolla ei ole varausta. |  |  | `ke1-neutroni` |
| Elektroni | Ytimen ympärillä oleva hiukkanen, jolla on negatiivinen varaus ja hyvin pieni massa. |  |  | `ke1-elektroni` |
| Järjestysluku | Ytimen protonien lukumäärä $Z$. Se määrää, mitä alkuainetta atomi on. |  |  | `ke1-jarjestysluku` |
| Massaluku | Ytimen protonien ja neutronien yhteismäärä $A$ ($N$ on neutronien lukumäärä). | $A = Z + N$ | massaluku on protonien ja neutronien lukumäärien summa | `ke1-massaluku` |
| Isotooppi | Saman alkuaineen atomi, jonka ytimessä on eri määrä neutroneja. |  |  | `ke1-isotooppi` |
| Elektronikuori | Energiataso, jolle elektroni sijoittuu; kuorelle $n$ mahtuu enintään $2n^2$ elektronia. | $N_\text{max} = 2n^2$ | kuorelle mahtuu enintään kaksi n toiseen elektronia | `ke1-elektronikuori` |
| Ioni | Varauksellinen atomi tai atomiryhmä. Ioni syntyy, kun atomi luovuttaa tai vastaanottaa elektroneja. |  |  | `ke1-ioni` |

## ke1-4 · Jaksollinen järjestelmä (8 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Jakso | Jaksollisen järjestelmän vaakarivi. Jakson numero kertoo, kuinka monella kuorella atomilla on elektroneja. |  |  | `ke1-jakso` |
| Ryhmä | Jaksollisen järjestelmän pystysarake. Saman ryhmän alkuaineilla on samanlaisia ominaisuuksia. |  |  | `ke1-ryhma` |
| Ulkoelektroni | Uloimman kuoren elektroni. Ulkoelektronit ratkaisevat suurimman osan atomin reaktioista. |  |  | `ke1-ulkoelektroni` |
| Alkalimetalli | Ryhmän 1 alkuaine vetyä lukuun ottamatta; luovuttaa tyypillisesti yhden elektronin. |  |  | `ke1-alkalimetalli` |
| Maa-alkalimetalli | Ryhmän 2 alkuaine; luovuttaa tyypillisesti kaksi elektronia. |  |  | `ke1-maa-alkalimetalli` |
| Halogeeni | Ryhmän 17 alkuaine; vastaanottaa tyypillisesti yhden elektronin. |  |  | `ke1-halogeeni` |
| Jalokaasu | Ryhmän 18 alkuaine, jonka elektronirakenne on pysyvä. |  |  | `ke1-jalokaasu` |
| Puolimetalli | Alkuaine metallien ja epämetallien rajalla, esimerkiksi boori tai pii. |  |  | `ke1-puolimetalli` |

## ke1-5 · Aineiden luokittelu (9 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Puhdas aine | Näyte, jossa on vain yhtä ainetta: alkuainetta tai yhdistettä. |  |  | `ke1-puhdas-aine` |
| Alkuaine | Aine, jossa on vain yhden alkuaineen atomeja. |  |  | `ke1-alkuaine` |
| Yhdiste | Aine, jossa eri alkuaineiden atomit ovat liittyneet toisiinsa kemiallisin sidoksin aina samassa suhteessa. |  |  | `ke1-yhdiste` |
| Seos | Vähintään kaksi ainetta, jotka ovat sekoittuneet keskenään mutta eivät ole reagoineet. |  |  | `ke1-seos` |
| Homogeeninen seos | Seos, jonka koostumus on sama joka kohdassa. |  |  | `ke1-homogeeninen-seos` |
| Heterogeeninen seos | Seos, jonka eri osat voi erottaa silmällä tai mikroskoopilla. |  |  | `ke1-heterogeeninen-seos` |
| Liuos | Homogeeninen seos, jossa on liuotin ja liuennut aine. |  |  | `ke1-liuos` |
| Suspensio | Heterogeeninen seos, jossa nesteessä on kiinteitä rakeita. |  |  | `ke1-suspensio` |
| Emulsio | Heterogeeninen seos, jossa nesteessä on toisen nesteen pieniä pisaroita. |  |  | `ke1-emulsio` |

## ke1-6 · Erotusmenetelmät (9 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Suodatus | Liukenematon kiinteä aine erotetaan nesteestä suodatinpaperin avulla. |  |  | `ke1-suodatus` |
| Sakka | Liukenematon kiinteä aine, joka jää suodattimelle tai laskeutuu astian pohjalle. |  |  | `ke1-sakka` |
| Suodos | Suodattimen läpi valunut neste. |  |  | `ke1-suodos` |
| Dekantointi | Kirkas neste kaadetaan varovasti pois pohjalle laskeutuneen aineen päältä. |  |  | `ke1-dekantointi` |
| Sentrifugointi | Näyteputkia pyöritetään nopeasti, jolloin kiinteä aine painuu putken pohjalle. |  |  | `ke1-sentrifugointi` |
| Uutto | Liuotin ottaa seoksesta mukaansa siihen liukenevia aineita. |  |  | `ke1-uutto` |
| Haihdutus | Liuotin höyrystetään ja liuennut kiinteä aine jää jäljelle. |  |  | `ke1-haihdutus` |
| Tislaus | Seoksen aineet erotetaan höyrystymislämpötilojen eron avulla, ja höyry tiivistetään takaisin nesteeksi. |  |  | `ke1-tislaus` |
| $R_\mathrm{f}$-arvo | Kromatografiassa aineen kulkema matka jaettuna liuottimen kulkemalla matkalla. | $R_\mathrm{f} = \frac{s_\text{aine}}{s_\text{liuotin}}$ | R f on aineen kulkema matka jaettuna liuottimen kulkemalla matkalla | `ke1-rf-arvo` |

## ke1-7 · Ainemäärä (7 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Mooli | Ainemäärän yksikkö. Yhdessä moolissa on $6{,}022 \cdot 10^{23}$ hiukkasta. |  |  | `ke1-mooli` |
| Ainemäärä | Suure $n$, joka kertoo, kuinka monta moolia hiukkasia näytteessä on. | $n = \frac{N}{N_\mathrm{A}}$ | ainemäärä on hiukkasten lukumäärä jaettuna Avogadron vakiolla | `ke1-ainemaara` |
| Avogadron vakio | Hiukkasten lukumäärä moolia kohti, $N_\mathrm{A}$. | $N_\mathrm{A} = 6{,}022 \cdot 10^{23}\,\text{1/mol}$ | Avogadron vakio on kuusi pilkku nolla kaksikymmentäkaksi kertaa kymmenen potenssiin kaksikymmentäkolme per mooli | `ke1-avogadron-vakio` |
| Moolimassa | Yhden moolin massa $M$, yksikkönä g/mol. | $n = \frac{m}{M}$ | ainemäärä on massa jaettuna moolimassalla | `ke1-moolimassa` |
| Yhdisteen moolimassa | Kaavan atomien moolimassojen summa; alaindeksit ja sulut huomioidaan. |  |  | `ke1-yhdisteen-moolimassa` |
| Kaavayksikkö | Ioniyhdisteen kaavan mukainen ionien ryhmä, esimerkiksi NaCl:ssa yksi natriumioni ja yksi kloridi-ioni. |  |  | `ke1-kaavayksikko` |
| Kidevesi | Yhdisteen rakenteeseen sitoutuneet vesimolekyylit, jotka lasketaan mukaan moolimassaan. |  |  | `ke1-kidevesi` |

## ke1-8 · Pitoisuus (7 korttia)

| Käsite | Määritelmä | Kaava | Kaava luettuna | Tunnus |
|---|---|---|---|---|
| Liuotin | Liuoksen aine, johon muut aineet liukenevat. |  |  | `ke1-liuotin` |
| Liuennut aine | Liuoksen aine, joka on liuennut liuottimeen, esimerkiksi sokeri sokerivedessä. |  |  | `ke1-liuennut-aine` |
| Pitoisuus | Liuenneen aineen määrä suhteessa liuoksen määrään. Se ei riipu näytteen koosta. |  |  | `ke1-pitoisuus` |
| Massaprosentti | Liuenneen aineen massan osuus koko liuoksen massasta. | $\text{massaprosentti}(\text{aine}) = \frac{m(\text{aine})}{m(\text{liuos})} \cdot 100\,\%$ | aineen massaprosentti on aineen massa jaettuna liuoksen massalla kertaa sata prosenttia | `ke1-massaprosentti` |
| Konsentraatio | Liuenneen aineen ainemäärä liuoksen tilavuutta kohti. | $c = \frac{n}{V}$ | konsentraatio on ainemäärä jaettuna liuoksen tilavuudella | `ke1-konsentraatio` |
| Tilavuusprosentti | Kertoo, kuinka monta prosenttia liuoksen tilavuudesta on liuennutta ainetta. |  |  | `ke1-tilavuusprosentti` |
| ppm | Miljoonasosa: massoista laskettuna 1 mg ainetta yhdessä kilogrammassa seosta. |  |  | `ke1-ppm` |

## Sanasto

Sanastosta (`glossary.json`) ei löytynyt näiden korttien käsitteitä: kemikaali, laborantti, prosessinhoitaja, lähteen arviointi, sentrifugointi, $R_\mathrm{f}$-arvo, yhdisteen moolimassa, kidevesi, tilavuusprosentti ja ppm. Ne lisätään sanastoon korttien kanssa samassa erässä.

## Opettajalle päätettävää

1. Hyväksytäänkö kortit ja määritelmät?
2. Onko määrä sopiva, vai karsitaanko esimerkiksi lukujen ke1-1 ja ke1-2 kortteja?
3. Näkyvätkö KE1-kortit Käsitetakomossa (`kasitteet.html`) fysiikan moduulien rinnalla, vai tehdäänkö kemialle oma sivu (`ke/kasitteet.html`)?

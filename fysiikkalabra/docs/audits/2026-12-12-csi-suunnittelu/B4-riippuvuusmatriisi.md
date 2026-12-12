# B4. Todistusaineisto- ja hypoteesiriippuvuusmatriisi (CASE 001)

Tämä matriisi ei kerro suuntaa: se ei sano, mikä hypoteesi on tosi eikä mitä tulokset ovat. Se kertoo vain, **mikä tutkimus voi erottaa hypoteeseja toisistaan**, mitä tiedettä
se vaatii ja mitkä todisteet eivät ole toisistaan riippumattomia. Opiskelijoille julkaistavissa oleva osa on vain luvuissa 1, 5 ja 6. **Luvut 2–4 ovat opettajan suunnittelutietoa, eikä niitä julkaista opiskelijoille eikä sivustolle** (pääsuunnittelijan huomio: E/–-kuvio ja tieteiden vähimmäismäärät voivat vihjata, mitkä todisteet liittyvät mihinkin hypoteesiin). Tila: ehdotus.

## 1. Merkinnät

- **E** = todisteen tulos voi, tuloksesta riippuen, erottaa kyseisen hypoteesin ainakin yhdestä toisesta hypoteesista (todiste on hypoteesin kannalta *diagnostinen*).
- **–** = todisteen tulos ei erottele kyseistä hypoteesia muista; todiste voi silti kuulua kokonaiskuvaan.
- E ei kerro, tukeeko vai kumoaako tulos hypoteesin; se kertoo vain, että tulos on hypoteesin kannalta merkityksellinen.
- Tieteet: **FY**, **KE**, **BI**. "Tarvittavat tieteet" tarkoittaa tieteitä, joiden tulokset tarvitaan, jotta todisteen tulkinta on perusteltu.

## 2. Todistusaineisto × hypoteesi

Hypoteesit (B2 luku 5): H1 tahallinen varkaus; H2 sabotaasi; H3 onnettomuus ja myöhempi siirtäminen; H4 tekninen vika ja väärinkäsitys; H5 usean tapahtuman yhdistelmä.

| EV | Aihe | Tarvittavat tieteet | H1 | H2 | H3 | H4 | H5 | Mitä tulos voi erottaa (neutraalisti) |
|---|---|---|---|---|---|---|---|---|
| EV-01 | Lattiajäljet ja lattia | FY | – | E | E | E | E | tarvitaanko ihmistä liikuttamaan vaunua; onko liike satunnaista vai tarkoituksellista näköistä |
| EV-02 | Vertailuvaunu | FY | – | – | – | – | – | vertailu: tarkentaa EV-01:n tulkintaa, ei erottele yksin |
| EV-03 | Telemetria | FY | E | E | E | E | E | lämpötilahistoria, akun kesto, laitteen toiminta-aika |
| EV-04 | Ääniloki | FY | E | – | E | E | E | tapahtumien ajoitus; laitteen kellon luotettavuus |
| EV-05 | Kylmälaukku ja jäähdytyselementit | FY | – | E | E | E | E | miten lämpö kulkeutui; ajoituksen malli |
| EV-06 | Infrapunakuva | FY | E | – | E | – | – | tuoreet lämpöjäljet |
| EV-07 | Valokuvat ja kolhu | FY | – | – | E | E | – | mittaustarkkuus; kuva-analyysin virhelähteet |
| EV-08 | Valkoiset jauheet | KE | – | E | – | – | E | vieraat tai tuodut aineet |
| EV-09 | Kirkas neste | KE (+FY) | – | E | – | – | E | vieraat tai tuodut aineet |
| EV-10 | Kalibrointiliuos ja tahra | KE | – | E | – | E | E | onko liuos alkuperäinen; mistä aineet ovat peräisin |
| EV-11 | Vesinäyte ja johtavuus | KE | – | E | – | E | E | datan poikkeaman syy: mittarit vs. käsittely |
| EV-12 | Lokikirja ja kynät | KE | E | E | – | E | E | asiakirjojen muutokset ja niiden ajoitus |
| EV-13 | Hiivapullot | BI (+KE, FY) | E | E | E | E | E | riippumaton lämpöhistoria; vaurion syy |
| EV-14 | Tuntematon biologinen näyte | BI | – | E | – | – | – | tuotu vai oma aine |
| EV-15 | Kuidut | BI | E | – | E | – | E | kosketus; tuntemattomat henkilöt |
| EV-16 | Siitepöly ja kasvinosat | BI | E | – | E | – | E | kulkureitit; kontaminaatio |
| EV-17 | DNA | BI | E | E | E | – | E | kosketus; seokset; väärä positiivinen |

Sarakesummat (E): H1 8; H2 11; H3 10; H4 9; H5 13. Yksikään sarake ei ole kokonaan E eikä kokonaan –: mikään hypoteesi ei ole "muiden mittareiden ulkopuolella".

## 3. Kuinka monen tieteen tulokset tarvitaan hypoteesiparin erotteluun

Vähimmäismäärä tieteitä (FY/KE/BI), joiden tulokset tarvitaan, jotta kahden hypoteesin erottelu on perusteltu eikä vain epäilty:

| Pari | Tieteitä | Tarvittavat (esimerkki) |
|---|---|---|
| H1–H2 | 2 | KE + BI |
| H1–H3 | 2 | FY + BI |
| H1–H4 | 1 | FY |
| H1–H5 | 3 | FY + KE + BI |
| H2–H3 | 2 | KE + FY |
| H2–H4 | 2 | KE + FY |
| H2–H5 | 3 | FY + KE + BI |
| H3–H4 | 1 | FY |
| H3–H5 | 3 | FY + KE + BI |
| H4–H5 | 3 | FY + KE + BI |

H5 on yhdistelmä, joka voi sisältää muiden hypoteesien osia; sen erottaminen yksittäisestä hypoteesista vaatii yleensä kaikkien kolmen tieteen aineistoa. **Mikään yksittäinen tiede ei erottele kaikkia hypoteeseja.**

## 4. Todisteiden keskinäiset riippuvuudet

Kaksi todistetta ovat **riippumattomia**, jos ne eivät jaa lähdettä, laitetta, tapahtumaa tai kerääjää. Riippuvuus ei tee todisteesta arvotonta, mutta riippuvia todisteita ei lasketa kahdeksi eri todisteeksi.

| Riippuvuus | Todisteet | Miksi riippuvia |
|---|---|---|
| Sama laite ja sama kello | EV-03, EV-04 | samat sensorit, sama akku, sama aika-akseli; yhteinen kellovirhe vaikuttaa molempiin |
| Sama tapahtuma | EV-01, EV-04, EV-07 | kaikki liittyvät vaunun liikkeeseen (jäljet, ääni, kuvat) |
| Sama kylmälaukku | EV-03 (laukun lämpötila), EV-05, EV-06, EV-13 | sama laukku ja sen sisältö; mutta mittaustapa riippumaton (sähköinen anturi vs. hiivan kasvu) |
| Sama kalibrointiliuos | EV-10, EV-11 | sama liuos vaikuttaa sekä värin että johtavuuden mittaukseen |
| Samat pinnat | EV-15, EV-16, EV-17 | teippi ja pyyhkäisy samoista pinnoista: kosketustapahtumat ovat samat |
| Sama asiakirja | EV-12 | kaikki rivit samalta sivulta |
| Sama kerääjä ja pakkaus | kaikki EV | ketjun yhteinen heikkous: keräämistä edeltävää aikaa ei voida todistaa |
| Lausunnot | H-kohtaiset | henkilöt ovat voineet kuulla toistensa kertomukset; lausunnot eivät ole riippumattomia |

### Missä kohdin kaksi tiedettä vahvistaa toisiaan (rakenne)

Vahvistus on aito vain, jos mittaustavat ovat fysikaalisesti tai biologisesti riippumattomia.

| Pari | Rakenne | Ehto |
|---|---|---|
| FY ↔ BI | **kaksi riippumatonta mittaria samalle suureelle** (lämpötilahistoria): sähköinen anturi/malli ja biologinen indikaattori | molempien kalibrointi on tehty erikseen |
| FY ↔ FY | kaksi ajoitusmenetelmää (esim. ääni ja lämpö) | laitteen kellon virhe on korjattu; muuten riippuvia |
| FY ↔ KE | mittaussuure ja sen kalibrointi: kemia kertoo, onko mittalaite oikein kalibroitu, fysiikka tulkitsee mitatun | kalibrointi tunnetaan |
| KE ↔ BI | aineen kemiallinen tunnistus kertoo, onko biologisen näytteen muutos kemiallisen vai biologisen alkuperän | pH, johtavuus ja pitoisuus mitattu |
| KE ↔ BI (dokumentit/kehot) | asiakirjojen musteet ja kehojäljet (kuidut, DNA) ovat riippumattomia lähteitä samasta henkilöstä | eri mekanismit |
| BI ↔ FY | kuidut ja DNA kertovat kenen jälki on pinnalla, fysiikka milloin ja miten esine liikkui | jälkien ajoitus on erillinen kysymys |

## 5. Tutkintataulun ja päiväkirjan rakenne (uudelleenkäytettävä)

Sama rakenne toimii **tutkimuspäiväkirjassa** (yksi rivi per havainto) ja **tutkintataulussa** (yksi rivi per tulos). Ei automaattista syyllisyyspisteytystä: sarake "Luotettavuus" on asteikko ja perustelu, ei todennäköisyys.

| Kenttä | Sisältö |
|---|---|
| Tunnus | EV-numero tai oma tunnus (esim. "FY-3 mittaus 2") |
| Mitä havaittiin | havainto ja mitattu arvo yksikköineen ja epävarmuuksineen; ei tulkintaa |
| Mitä tukee | mitkä hypoteesit (H1–H5) tämä tulos tekee uskottavammiksi, ja miksi |
| Mitä vastaan | mitkä hypoteesit tämä tulos tekee epäuskottavammiksi, ja miksi |
| Riippuvuus | riippuvuus muista todisteista (jaettu lähde, sama tapahtuma, riippumaton) |
| Luotettavuus | asteikko 1–5 ja perustelu (mittausvirhe, näytteen ketju, kontaminaatio, edustavuus) |
| Mitä ei voi päätellä | rajaus: tulokset eivät kerro ... |
| Jatkotutkimus | mitä lisämittausta tarvitaan; mitä tiedettä |

Esimerkki rivistä (ei tämän tapauksen tulos; keksitty havainnollistus): *Havaittiin: pöydällä kahvitahra, halkaisija (4,0 ± 0,3) cm. Tukee: "kuppi kaatui" (ei kontrollia). Vastaan: ei mitään. Riippuvuus: riippumaton. Luotettavuus: 2 (yksi mittari). Ei voi päätellä: kuka kaatoi ja milloin. Jatkotutkimus: tahran kuivumisaika.*

## 6. Mitä kukin tiede yksin voi ja ei voi päätellä (opiskelijoille)

| Tiede | Voi päätellä | Ei voi päätellä |
|---|---|---|
| **Fysiikka** | liikkeen nopeuden ja keston, mahdolliset ja mahdottomat tapahtumasarjat (energia, kitka, liikemäärä), ajoitukset mittarien avulla, lämpöhistorian ja sen mallin, äänen lähteen tyypin | kuka teki jotain; miksi; onko laite ehjä; onko jokin tahallista; tarkkoja aikoja, jos kello ei ole tarkistettu |
| **Kemia** | aineen tunnistuksen ja pitoisuuden, liuoksen laimenemisen tai sekoittumisen, mustetyypit ja niiden eroavuudet, mittalaitteen kalibroinnin pätevyyden | aineen alkuperää yksin; tapahtuma-aikaa; tahallisuutta; mikä kirjoittaja tai henkilö käytti kynää, jos kynä on yhteinen |
| **Biologia** | biologisen näytteen aktiivisuuden ja sen lämpötilariippuvuuden, kuitujen ja siitepölyn lajit ja määrät, DNA-profiilin sopivuuden tai poissulkemisen | kosketuksen ajankohtaa; kosketuksen tarkoitusta; sitä, että profiili "todistaa" osallisuuden, jos seos on epätäydellinen; pitkäaikaisen hiukkasen kulkeutumisen yksittäistä syytä |
| **Yhdessä** | ristiinvahvistuksen ja ristiriidan havaitsemisen eri mittausmekanismien välillä | silti ei tahallisuutta tai syyllisyyttä; ne ovat tutkimuskysymyksiä, joihin tarvitaan muuta kuin luonnontieteellistä mittausta |

Yleiset tulkinnan varoitukset kaikille tieteille:
- Jäljen **löytyminen** ei kerro **milloin** tai **miksi** se sinne tuli.
- Korkea herkkyys ei tarkoita positiivisen tuloksen korkeaa luotettavuutta; tarkista virheellisten positiivisten osuus ja perusjakauma.
- Kaksi samalla tavalla syntynyttä todistetta ei ole kaksi todistetta.
- "Ei löydy" ei ole sama kuin "ei ole".
- Kun hypoteesi selittää kaiken, kysy mitä sen pitäisi vielä ennustaa, ja mittaa se.

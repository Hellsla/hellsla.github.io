# B3. Opettajan käsikirjoituksen rakenne (ilman sisältöä)

Tämä tiedosto kuvaa, mistä osista CASE 001:n **opettajan käsikirjoitus** koostuu ja mitä kunkin osan tulee sisältää. Se ei sisällä käsikirjoituksen sisältöä eikä
ratkaisua. Itse käsikirjoitus (ratkaisuavain, todellinen tapahtumakulku, mittausarvot, esimerkkidata ja generoiva skripti) on **erillinen tiedosto, joka ei kuulu repoon**
(toimeksianto kohta 17; BRIEF, koordinaattorin rajaus 1). Tila: ehdotus.

## 1. Käsikirjoituksen sisällysluettelo ja osien tarkoitus

| # | Osa | Sisältö ja tarkoitus |
|---|---|---|
| 1 | Käyttöohje ja varoitus | Käsikirjoitus ei ole opiskelijoille eikä selaimeen ladattavaa; kuka saa lukea; version ja päiväyksen kirjaus; tiedoston koko ja tallennuspaikka (ei repo) |
| 2 | Tarinan ydin kolmessa kerroksessa | Tapahtumien **fysikaalinen kulku**, **henkilöiden toiminta** ja **mahdollinen tahallisuus** erillisinä, jotta kerrosten ero säilyy; mikä kerros on ratkaistavissa mittauksin ja mikä ei |
| 3 | Tarkka aikajana | Sekunti- ja minuuttitarkka tapahtumaluettelo kahdella aika-akselilla (todellinen aika ja kunkin laitteen oma kello), jokaisen tapahtuman havaitsemistapa ja lähde |
| 4 | Henkilöiden todelliset toimet ja motiivit | Mitä kukin henkilö todellisuudessa teki, miksi, ja missä kohdin hänen lausuntonsa poikkeaa totuudesta (rehellinen virhe, muistiaukko, valhe) |
| 5 | Lausuntojen totuusarvo kohta kohdalta | Taulukko: lausunnon kohta, totuusarvo (tosi / epätosi / virhe / ei tarkistettavissa), perustelu ja todiste, joka sen paljastaa |
| 6 | Todistusaineistot todellisine arvoineen | EV-kohtaisesti: todelliset mittausarvot, odotetut tulokset ja epävarmuudet, menetelmän perusteet, ratkaisevuusluokka, mitä ei voi päätellä |
| 7 | Ristiriidat ja niiden ratkaisu | Mitä ristiriitoja aineistossa on (mittaus, data, asiakirjat, lausunnot) ja mitkä tieteet kunkin ratkaisuun tarvitaan; vähintään yksi kolmen tieteen yhteinen ristiriita |
| 8 | Hypoteesien arviointi ja tieteiden välttämättömyys | Hypoteesikohtainen tulos ja taulukko, josta näkyy mikä hypoteesi putoaa pois minkäkin tieteen tuloksella ja mikä jää auki |
| 9 | Ratkaisevuus ja epävarmuus | Mitkä todisteet ovat ratkaisevia, keskitasoa tai ei-ratkaisevia; aidosti epävarmaksi jäävät kohdat ja miksi |
| 10 | Hyväksyttävät vaihtoehtoiset päätelmät | Päätelmät, jotka arvioidaan hyväksyttäviksi (perusteluineen), ja ne jotka eivät ole (esim. johtopäätös ilman tilastollista tai fysikaalista perustetta) |
| 11 | Vinkkiportaat | Kolmiportainen vihjejärjestelmä (suunta, menetelmä, laskuvihje) per tutkimuskysymys, ja milloin opettaja antaa sen |
| 12 | Väärien johtolankojen tarkoitus | Jokaisen harhaanjohtavan johtolangan tarkoitus (mitä tutkimustaitoa se harjoittaa) ja miten se purkautuu |
| 13 | Opetuksellinen "mitä ei voi päätellä" -lista | Luettelo johtopäätöksistä, joita aineisto ei salli, perusteluineen (esim. tahallisuus, ajoitus tietyistä jäljistä, syyllisyysprosentit) |
| 14 | Lavastusohjeet | Miten tila ja tarvikkeet järjestetään oppituntia varten (tilavaihtoehdot, ajoitus, esine- ja vaunupaikat, turvallisuus) |
| 15 | Näytteiden valmistus | Kauppatavarasta tehtävät tutkimus- ja vertailunäytteet: aineet, määrät, merkintä, säilytys, kestävyys, hävittäminen |
| 16 | Datan generointi | Kuinka esimerkkimittausdata tuotetaan (parametrit, skripti), miten se sovitetaan koulun omiin mittauksiin ja miten generoitu data tarkistetaan |
| 17 | Odotetut tulokset | Hyväksytyt tulosvälit (ja virhelähteet) jokaiselle mittaukselle, jotta opettaja voi arvioida oppilaiden mittaukset |
| 18 | Pilotoinnissa säädettävät parametrit | Taulukko parametreista, jotka mitataan oikealla välineistöllä (kitka, kynät, kuidut, hiiva ym.) ja miten niiden muutos vaikuttaa tarinaan |
| 19 | Arvioinnin tuki | Ei syyllisyyspisteitä: lausunnon arvioinnin kriteerit (kerrosten erottelu, epävarmuuden käsittely, todisteiden riippumattomuus) |
| 20 | Turvallisuus | Aine- ja menetelmäkohtainen turvallisuusarvio; vaatimus: ei vaarallisia aineita, ei opiskelijoiden DNA:ta tai geneettisiä tietoja |
| 21 | Epilogi ja jälkipuinti | Mahdollinen paljastus kurssin lopussa ja sen käyttö (opettajan päätös) |
| 22 | Johdonmukaisuuden tarkistuslista | Ks. luku 2 |

## 2. Tarkastuslista johdonmukaisuudelle

Jokainen kohta tarkastetaan (ja skripti toistaa ne, missä mahdollista) ennen kuin aineisto jaetaan:

1. Jokaisella aikaleimalla on oma aika-akseli (todellinen aika tai laitteen kello) merkittynä; muunnoskaava on dokumentoitu ja sen tulos tarkastettu vähintään kahdella riippumattomalla tavalla.
2. Aikajana ei ole ristiriidassa tiedettyjen reunaehtojen (lukitus, hälytys, ilmanvaihto, tulostimen loki, viestit) kanssa.
3. Jokaisella henkilöllä on sama tapahtumakulku sekä aikajanassa että lausunnoissa; jokaisen lausunnon kohdalla totuusarvo on määritetty.
4. Kaikki todistusaineistot ovat yhteensopivia todellisen tapahtumakulun kanssa; yksikään arvo ei vaadi muuta kulkua.
5. Fysikaaliset arvot ovat oikeaa suuruusluokkaa (mitat metreinä, ajat sekunteina, lämpötilat °C, massat grammoina tai kilogrammoina, pitoisuudet mol/L tai mg/L, pituudet µm:nä, taajuudet Hz:nä, absorbanssi 0–1) ja laskettu eikä arvattu.
6. Mittausepävarmuudet ovat realistisia; oppilaan mittaus samalla välineellä osuu hyväksyttyyn väliin.
7. Jokaisen tieteen (FY, KE, BI) tulokset on osoitettu välttämättömiksi taulukossa: mikä hypoteesi putoaa pois milläkin tieteellä ja mikä jää auki.
8. Yksikään tiede ei yksin ratkaise kaikkia hypoteeseja.
9. Vähintään yksi ristiriita vaatii kaikkien kolmen tieteen tuloksia.
10. Osa tuloksista jää aidosti epävarmaksi ja tämä on dokumentoitu.
11. Biologian tehtävissä on mitattavia suureita ja määrällistä päättelyä (ei vain silmämääräistä vertailua tai pelkkää DNA:ta).
12. DNA-profiilit ovat keinotekoisia ja henkilöt kuvitteellisia; ei oikeita ihmisiä, yrityksiä tai laitoksia.
13. Mikään koe ei vaadi vaarallisia aineita, opiskelijan DNA:ta tai geneettistä tietoa.
14. Opiskelijalle tarkoitetuista tiedostoista (B2, B4:n opiskelijan osa) ei voi päätellä, mikä hypoteesi on tosi, kuka on syyllinen tai mitkä tulokset ovat ratkaisevia ("vihollisen silmin" -luku).
15. Mikään tulos ei ole julkisessa repossa, avoimessa opiskelijamateriaalissa tai selaimeen ladattavassa JavaScriptissä.
16. Kaikki opiskelijoille annettava data syntyy samasta lähteestä (sama skripti, sama parametrisarja), jotta eri tiedostot eivät ole keskenään ristiriidassa.
17. Pilotin jälkeen parametrit on päivitetty ja tarkastus ajettu uudelleen.

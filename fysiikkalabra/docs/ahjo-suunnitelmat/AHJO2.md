# Ahjo 2 – Suunnittele ja toteuta: suunnitelma

Laadittu 22.12.2026 lähdepuusta (`jaksot/ahjo/jakso.json`, `jaksot/ahjo/kohteet/`, `scripts/ahjo.py`). Ehdotus opettajalle; mitään ei ole muutettu.

## 1. Nykytila

Kurssi on kirjoitettu luonnoksena: 16 tuntia seitsemässä vaiheessa (Keksi, Kokeile, Suunnittele, Rakenna, Testaa, Paranna, Esittele), viisi välipalautusta, aloitushaaste "Hitain pallorata" (35 min) ja vapaaehtoiset Maker-välipalat. Sivut `ahjo-2.html` ja `ahjo-2-tunti-N.html`, käännökset `en/` ja `fi-easy/`. Tila `plan_status: draft`, rekisterissä `planning`.

Ahjo 2:n tunneilla on vähemmän rakennetta kuin Ahjo 1:ssä ja Dronelabrassa: tunnilla on tavoite, kuvaus, esimerkki, tuotos, tarvikkeet ja turvallisuusaiheet, mutta **ei** Aloita heti -tehtävää, tasoja, opettajan ajankäyttöä eikä päiväkirjakirjauksia.

Merkinnät kuten Ahjo 1:n suunnitelmassa.

| Tunti | Aihe (vaihe) | Tila | Huomio |
|---|---|---|---|
| 1 | Aloitushaaste ja projektin aloitus (Keksi) | valmis | pallorata minuuttiaikatauluineen; `ahjo-projektipaivakirja.md` |
| 2 | Ongelman määrittely · Palautus 1 | valmis | käyttäjän haastattelu: kuka käyttäjä saa olla, ei ole sovittu |
| 3 | Ideointi ja valinta | puutteellinen | päätösmatriisi mainitaan, pohjaa ei ole aloitusaineistoissa |
| 4 | Karkea prototyyppi (Kokeile) | valmis | |
| 5 | Käyttäjätesti 1 · Palautus 2 | puutteellinen | havainnointilomaketta ei ole |
| 6 | Projektisuunnitelma (Suunnittele) | puutteellinen | budjetti: rahan lähde ja raja eivät ole tiedossa |
| 7 | Suunnittelu, materiaalit ja menetelmät · Palautus 3 | valmis | `ahjo-3d-mallinnus.md` |
| 8 | Toimiva prototyyppi (Rakenna) | puutteellinen | koko rakentaminen yhdellä 75 minuutin tunnilla; `ahjo-arduino.md`, `ahjo-3d-tulostus.md` |
| 9 | Testisuunnitelma ja mittaukset (Testaa) | valmis | `testisuunnitelma.csv`, tvt-mittausohjelma |
| 10 | Käyttäjätesti 2 | valmis | |
| 11 | Parantaminen 1 (Paranna) | valmis | |
| 12 | Parantaminen 2 | valmis | |
| 13 | Lopullinen testaus · Palautus 4 | valmis | tvt-tyoselostus |
| 14 | Viimeistely ja käyttöohje (Esittele) | valmis | |
| 15 | Dokumentointi | valmis | |
| 16 | Esittely ja arviointi · Palautus 5 | puutteellinen | "video": kuvaamisen säännöt auki; itse- ja vertaisarviointipohjaa ei ole |

**Toimii:** käyttäjälähtöinen prosessi, jossa testi tehdään kahdesti; viisi samaa palautusta kaikille projektista riippumatta; projektipäiväkirjan seitsemän kriteeriä neljällä tasolla (`ahjo-projektipaivakirja.md`, "Näin päiväkirjaa arvioidaan"); jokaisen oma osuus palautuksessa; periaate "tunti on ohjaava malli".

**Puuttuu koko kurssista:** eriyttäminen ja odotusajan tehtävät (kenttä `wait` vain tunneilla 8 ja 14); opettajan ajankäyttö ja valmistelut; projektipankin 13 Ahjo 2 -aihetta ovat kaikki "ehdotus", yhtään ei ole hyväksytty; ohjeet `ahjo-juottaminen` ja `ahjo-vinyylileikkuri` ovat "planned"; selkosuomen ohjeet.

## 2. Osaamistavoitteet ja eteneminen

Ahjo 2:ssa ei ole valmista ohjetta, jota seurata. Riski on toinen: ryhmä rakentaa ensimmäisen ideansa eikä perustele mitään. Siksi jokaisessa vaiheessa on **päätösportti**: yksi kirjattu päätös perusteluineen, jonka opettaja kuittaa ennen seuraavaa vaihetta.

- **Tunnin 1 jälkeen:** rakentaa, testaa ja muuttaa ratkaisua yhden tunnin aikana; nimeää yhden asian, joka ei toiminut, ja mitä siitä seurasi; kirjaa viisi oikeaa ongelmaa ympäristöstään.
- **Puolivälissä (tunnin 8 jälkeen):** rajaa ongelman käyttäjän havainnon perusteella ja asettaa onnistumisen mittarin; vertaa vähintään kolmea ideaa sovituilla perusteilla; tekee karkean mallin ja testaa sillä yhden oletuksen; tekee suunnitelman, jolla toinen voisi valmistaa osan; valmistaa toimivan prototyypin.
- **Lopussa:** suunnittelee testin ja mittaa samalla tavalla ennen ja jälkeen; muuttaa ratkaisua testin perusteella ja näyttää, paransiko muutos; kirjoittaa käyttöohjeen, jolla käyttäjä pärjää yksin; kertoo rehellisesti, mikä ei onnistunut; arvioi omaa ja ryhmän työtä opettajan kriteereillä.

| Vaihe | Päätösportti: ryhmän oma suunnittelupäätös |
|---|---|
| Keksi (1–3) | kenen ongelma valitaan ja mikä mittari kertoo onnistumisesta; mikä idea valitaan ja mitkä hylätään |
| Kokeile (4–5) | mikä oletus testataan ensin; jatketaanko, muutetaanko vai vaihdetaanko ideaa |
| Suunnittele (6–7) | materiaali ja valmistusmenetelmä; mitä jätetään pois, jotta ehditään |
| Rakenna (8) | missä järjestyksessä osat tehdään ja mikä testataan heti |
| Testaa (9–10) | mitä mitataan, montako toistoa, mikä tulos riittää |
| Paranna (11–13) | mitkä kaksi muutosta tehdään ja mihin havaintoon ne perustuvat |
| Esittele (14–16) | mitä käyttäjän pitää tietää; mitä seuraava versio muuttaisi |

## 3. Tuntirunko (16 × 75 min)

**Ehdotettu muutos runkoon.** Rakentamiselle on nyt yksi tunti. Ehdotus: yhdistetään tunnit 14 (Viimeistely ja käyttöohje) ja 15 (Dokumentointi) yhdeksi, koska dokumentointi tehdään päiväkirjaan koko ajan, ja annetaan vapautuva tunti rakentamiselle. Palautuksia on edelleen viisi.

| Vaihe | Nyt | Ehdotus | Tuotos |
|---|---|---|---|
| Keksi | 1–3 | 1–3 | pallorata; Palautus 1: ongelma, käyttäjä, mittari; päätösmatriisi |
| Kokeile | 4–5 | 4–5 | karkea prototyyppi; Palautus 2: käyttäjätestin havainnot |
| Suunnittele | 6–7 | 6–7 | projektisuunnitelma; Palautus 3: suunnitelma ja materiaalit |
| Rakenna | 8 | **8–9** | toimiva prototyyppi |
| Testaa | 9–10 | 10–11 | testisuunnitelma ja mittaukset; käyttäjätesti 2 |
| Paranna | 11–13 | 12–14 | kaksi perusteltua muutosta; Palautus 4: testiraportti |
| Esittele | 14–16 | 15–16 | käyttöohje ja kooste; Palautus 5: esittely ja itsearviointi |

Tunnin ajankäyttö projektitunneilla (kirjataan kenttään `teacher`):

| Vaihe | min | Sisältö |
|---|---|---|
| Tilannekatsaus | 5 | ryhmä lukee edellisen merkinnän "seuraava askel" ja jakaa työt |
| Tunnin tehtävä | 15 | vaiheen oma työ (haastattelu, matriisi, testisuunnitelma) |
| Projektityö | 40 | rakentaminen, testaus; opettaja kiertää päätösportit |
| Päiväkirja ja siivous | 15 | päätös ja perustelu, mittaukset, seuraava askel; työn säilytys |

**Eriyttäminen.** Ahjo 1:n kolme tasoa eivät sovi projektityöhön sellaisinaan. Ehdotus: jokaiselle tunnille kaksi lyhyttä riviä.

- *Jos olet jumissa (aloittelija):* valmis pohja (päätösmatriisi, havainnointilomake, testisuunnitelma), projektipankin kortti lähtökohtana (tasot 1–3 on jo merkitty), tekniikka rajataan Ahjo 1:ssä harjoiteltuun, mittarina saa olla laadullinen havainto.
- *Jos olet edellä (kokenut):* mittarin pitää olla luku ja testi toistetaan; yksi uusi valmistusmenetelmä tai anturi, jota ei käsitelty Ahjo 1:ssä; toinen kehityskierros; Maker-välipala uudesta materiaalista; kustannus- tai kestävyysvertailu päätösmatriisiin.

Ryhmät muodostetaan ongelman, ei taitotason mukaan. Jokaisella on oma kirjattu vastuualue.

## 4. Arviointi

Pohjana ovat projektipäiväkirjan seitsemän kriteeriä, jotka ovat jo havaittavia ja nelitasoisia. Ne ovat ohjeen sisällä; ehdotus on nostaa ne kurssisivun arviointiosioon ja sitoa jokainen kriteeri palautukseen.

| Kriteeri | Näyttö |
|---|---|
| Ongelman määrittely | Palautus 1 (käyttäjän havainto, mittari) |
| Suunnitteluratkaisujen perustelut | päätösmatriisi, Palautus 3 |
| Tekninen toteutus | prototyyppi, suunnitelma, jolla toinen voisi valmistaa osan |
| Testaus ja kehittäminen | Palautukset 2 ja 4 (sama mittaus ennen ja jälkeen) |
| Dokumentointi | päiväkirjan päivätyt merkinnät, kooste |
| Yhteistyö ja henkilökohtainen vastuu | oma osuus jokaisessa palautuksessa |
| Oma oppiminen | Palautus 5, itsearviointi |

- **Itsearviointi:** sama seitsemän kriteerin taulukko kahdesti, tunnilla 8 (puoliväli) ja 16. Opiskelija merkitsee tason ja viittaa päiväkirjan kohtaan, joka sen osoittaa.
- **Vertaisarviointi:** (a) ryhmän sisällä tunnilla 8 ja 16: mitä kukin teki, yksi asia, jossa toinen auttoi; (b) ryhmien välillä tunnilla 5 ja 10: toinen ryhmä toimii testikäyttäjänä ja kirjaa kaksi havaintoa ja yhden kysymyksen. Vertaispalaute on aineistoa päätöksiin, ei arvosanan osa.
- Linjaus säilyy: valmiin tuotteen onnistuminen ei yksin ratkaise arviota.

## 5. Fysiikan yhteydet

Yhteydet riippuvat projektista. Kaikille yhteiset: fy1-3 (mittauksen luotettavuus), fy1-4 (kuvaaja) ja fy1-8 (oma kokeellinen tutkimus) tunneilla 9–13. Sivulla on nyt TVT-ohjeet mittausohjelma, videoanalyysi ja työselostus sekä luvut fy6-1, fy6-2, fy6-3 ja fy6-15.

| Projektikortti | Luvut |
|---|---|
| Kevein kantava silta | fy5-1 Momentti, fy5-2 Kappaleen tasapaino |
| Törmäystestiauto | fy4-9 Liikemäärä ja impulssi, fy4-11 Liikenneturvallisuus |
| Tuuliturbiinin siivet | fy4-15 Vesi- ja tuulivoima, fy2-3 Teho, fy2-4 Hyötysuhde |
| Sähköauton pienoismalli | fy6-16 Sähköauto, fy2-4 Hyötysuhde, fy7-4 Sähkömoottori |
| Koulun energiankulutuksen seuranta | fy2-3 Teho, fy6-7 Sähköenergia kotona |
| Valolla soitettava syntetisaattori | fy5-7 Värähtelyn suureet, fy5-14 Ääni aaltona |
| Etäisyysvaroitin | fy5-17 Ultraäänikuvaus |
| Kasvien kastelu, CO₂-mittari | fy6-4 Sarja- ja rinnankytkennät, fy1-4 |
| Viivanseurantarobotti säädöllä | fy1-5 Tasainen liike, fy4-6 Kitka |

FY3:een (lämpö) ja FY8:aan ei ole nykyisissä korteissa yhteyttä; niitä ei kannata keksiä väkisin.

## 6. Turvallisuus

**Sivulla on:** tuntien turvallisuusaiheet (useimmiten tyokalut, valvonta, 3d-tulostus, elektroniikka, sailytys) ja lyhyet huomautukset (tunnit 1, 5, 9, 10, 13, 16); aiheessa valvonta lukee, että itsenäisiin projekteihin tarvitaan Makerspace-ajokortti (Ahjo 1). Kaikki aiheet ovat "valmisteilla".

**Puuttuu:** projektikohtainen riskinarvio ennen rakentamista; rajat sille, mitä projektissa saa käyttää; käyttäjätestin ja kuvaamisen säännöt.

- **OPETTAJA PÄÄTTÄÄ:** vaaditaanko Ahjo 1 (ajokortti) ennen Ahjo 2:ta, vai riittääkö tilan perehdytys ja laitekohtainen lupa.
- **OPETTAJA PÄÄTTÄÄ:** jännite- ja energiarajat itse rakennetuissa laitteissa (aihe elektroniikka mainitsee ne, arvoja ei ole); verkkovirta ja litiumakut projekteissa.
- **OPETTAJA PÄÄTTÄÄ:** projektisuunnitelmaan (tunti 6) lyhyt riskinarvio, jonka opettaja kuittaa ennen tuntia 8: vaara, seuraus, suojautuminen.
- **OPETTAJA PÄÄTTÄÄ:** kuka saa olla testikäyttäjä (oma ryhmä, toinen ryhmä, koulun ulkopuolinen) ja saako käyttäjätestiä tai esittelyä kuvata; Palautus 5:n video vain laitteesta vai myös ihmisistä.
- **OPETTAJA PÄÄTTÄÄ:** kotona tai tuntien ulkopuolella tehtävä rakentaminen ja keskeneräisten töiden säilytys.

## 7. Tarvikkeet (yleisellä tasolla)

Ahjo 1:n välineet (3D-tulostus, Arduino- ja elektroniikkasarjat, mittarit, käsityökalut) sekä projektin mukaan tekstiili- ja muotoiluvälineet ja mekaanisen työskentelyn välineet, jotka on lueteltu Ahjon laitteistosivulla. Prototyyppimateriaalit (pahvi, teippi, lanka, kierrätysmateriaali). Projektien kulutustarvikkeiden rahoitus on opettajan päätös (tunti 6: budjetti). Määrät, mallit ja hankinnat eivät kuulu tähän suunnitelmaan.

## 8. Toteutus työjonon riveinä

Yhteiset rivit S1–S3 ovat Ahjo 1:n suunnitelmassa. Ahjo 2 ajetaan Ahjo 1:n jälkeen (sama `jakso.json`).

| Rivi | Sisältö | Laji | Riippuu |
|---|---|---|---|
| A2.0 | `ahjo.py`: oppitunnille kentät "Jos olet jumissa" ja "Jos olet edellä"; päätösportti; testit. Nykyinen tarkistus vaatii, että jos yhdellä tunnilla on tasot, kaikilla 16:lla on Aloita heti ja kolme tasoa, joten kevyempi eriyttäminen tarvitsee oman kentän | jaettu, yksin | S2, opettajan päätös eriyttämisen muodosta |
| A2.1 | Rungon muutos: rakentaminen tunneille 8–9, tunnit 14–15 yhdeksi; vaiheet, välipalautusten paikat, kolme kieltä | sisältö | opettajan päätös rungosta |
| A2.2 | Keksi ja Kokeile (tunnit 1–5): päätösportit, eriyttäminen, `teacher`; pohjat päätösmatriisi ja havainnointilomake | sisältö | A2.0, A2.1 |
| A2.3 | Suunnittele ja Rakenna (tunnit 6–9): sama; riskinarvion pohja | sisältö | A2.2 |
| A2.4 | Testaa ja Paranna (tunnit 10–14): sama; FY-linkit fy1-3, fy1-4, fy1-8 | sisältö | A2.3 |
| A2.5 | Esittele (tunnit 15–16): arvioinnin kriteerit kurssisivulle, itse- ja vertaisarviointi | sisältö | A2.4, S3 |
| A2.6 | Projektipankki: opettajan hyväksymät aiheet tilaan "hyväksytty" (hyväksyjä ja päivämäärä vaaditaan), FY-linkit kortteihin | sisältö | opettajan valinnat |
| A2.7 | Ohjeet `ahjo-juottaminen` ja `ahjo-vinyylileikkuri`, jos laitteet ovat käytössä | sisältö | laitekohtainen perehdytys hyväksytty |
| A2.8 | Selkosuomen ohjeet, jos niitä ei tehty jo Ahjo 1:n rivillä A1.7 | sisältö | A2.5 |
| A2.9 | `plan_status: approved` | sisältö | opettajan hyväksyntä |

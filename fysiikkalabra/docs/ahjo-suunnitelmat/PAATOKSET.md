# Ahjo 1, Ahjo 2 ja Dronelabra: opettajan päätökset

Laadittu 22.12.2026. Perustelut ovat kurssien suunnitelmissa (`AHJO1.md`, `AHJO2.md`, `DRONELABRA.md`). Vastaukseksi riittää numero ja "suosituksen mukaan" tai oma linjaus. Päätökset 1–4 tarvitaan ennen kuin mitään rakennetaan; muut voi tehdä sitä mukaa kuin kurssi tulee vuoroon.

## Kaikki kolme kurssia

**1. Hyväksytäänkö suunnitelmat rakentamisen pohjaksi?** Tiekartan alue D odottaa tätä päätöstä.
Suositus: kyllä. Ahjo 1 ja Dronelabra nykyisellä 16 tunnin rungolla, Ahjo 2 päätöksen 8 muutoksella.

**2. Järjestys.** Työjärjestys 22.12. sanoo: CSI:n pilotin jälkeen Ahjo 1, Ahjo 2, Dronelabra. Kurssit ovat samassa tiedostossa, joten niitä ei voi tehdä rinnakkain.
Suositus: pidetään järjestys. Dronelabran sääntöjen uusi tarkistus (rivi D1) ja opettajan laitekokeilut voivat alkaa heti, koska ne eivät riipu muista.

**3. Laajuus.** Dronelabran sivulla lukee "2 op, alustava"; Ahjo 1:lle ja Ahjo 2:lle laajuutta ei ole kirjattu. Kaikissa on 16 × 75 min. CSI:n suunnitelmassa 2 op on 23 × 75 min (työjono 81).
Suositus: opettaja vahvistaa opintopisteet ja tuntimäärän. Jos 2 op on 23 tuntia, lisätunnit annetaan projektityölle (Ahjo 1: miniprojekti, Ahjo 2: rakentaminen ja parantaminen, Dronelabra: oma projekti) eikä uusille aiheille.

**4. Arviointi: arvosana vai suoritusmerkintä, ja kriteerit.** Sivuilla arviointi on otsikkolista ja teksti "painotuksista päättää opettaja".
Suositus: suoritusmerkintä, ja palaute annetaan suunnitelmien kriteeritaulukoilla neljällä tasolla (alkava, kehittyvä, hyvä, erinomainen). Itsearviointi kahdesti (tunnit 8 ja 16), vertaispalaute ei vaikuta arvioon.

**5. Koulun turvallisuushyväksyntä.** Kaikki 20 turvallisuusaihetta ovat "valmisteilla" ja vain otsikkotasolla. Kuka hyväksyy (rehtori, työsuojelu, kiinteistö) ja mihin mennessä?
Suositus: ensin Ahjo 1:n kahdeksan aihetta (säännöt, perehdytys, valvonta, työkalut, elektroniikka, 3D-tulostus, säilytys, onnettomuus), drone-aiheet ennen Dronelabran ensimmäistä lentotuntia. Sivulle kirjataan hyväksyjä ja päivämäärä; tekstit kirjoittaa koulu, ei työntekijäsessio.

**6. Laitekokeilut.** Aloitusaineistot on merkitty testaamattomiksi (STL-mallit, `sarjaplotteri.ino`, `robotti-testi.ino`, `airbit-ohjain.ts`, `lentoanalyysi.py`), ja ohjeissa lukee "ei kokeiltu Ahjon laitteilla".
Suositus: opettaja kokeilee aineistot kurssijärjestyksessä ja ilmoittaa tiedostoittain "toimii" tai "korjattava"; merkintä poistetaan vasta sen jälkeen. Tunneille 12–13 tarvitaan lisäksi tieto robottialustan tyypistä (B 467: alusta on), jotta ohje ja pinnit voidaan kirjoittaa.

**7. Kuvaaminen ja videot.** Ahjo 2:n Palautus 5 on video, Dronelabrassa kuvataan lentoa ja FPV-lasit voivat tallentaa.
Suositus: kuvataan vain laitetta ja lentoa, ei tunnistettavia ihmisiä; tallenteet koulun palvelussa ja poistetaan kurssin jälkeen. Tarkista, että tämä sopii koulun kuvaamisohjeeseen.

## Ahjo 1 ja Ahjo 2

**8. Ahjo 2:n runko: rakentamiselle toinen tunti.** Nyt koko prototyyppi rakennetaan yhdellä tunnilla (tunti 8).
Suositus: yhdistetään tunnit 14 (viimeistely ja käyttöohje) ja 15 (dokumentointi), ja rakentaminen saa tunnit 8–9. Viisi palautusta säilyy.

**9. Vaaditaanko Ahjo 1 ennen Ahjo 2:ta?** Turvallisuusaihe "valvonta" sanoo, että itsenäisiin projekteihin tarvitaan Makerspace-ajokortti (Ahjo 1).
Suositus: kyllä, tai vastaava näyttö: ajokortin yhdeksän kohdan osaamislista opettajan kuittaamana. Dronelabra ei edellytä kumpaakaan (nykyinen linjaus).

**10. Ajokortti.** Mihin se oikeuttaa ja miten se myönnetään? Osaamislista on luonnos.
Suositus: ajokortti = Ahjo 1 suoritettu ja jokaisesta yhdeksästä kohdasta näyttö päiväkirjassa. Se ei korvaa laitekohtaista perehdytystä eikä käyttölupaa (lukee jo sivulla).

**11. "Ennusta" ja "Päätä ja perustele" jokaiselle tunnille.** Tavoite on, ettei tunti jää ohjeen seuraamiseksi: jokaisella tunnilla ja projektilla on yksi opiskelijan oma, kirjattu suunnittelupäätös. Ahjo 2:ssa sama päätösporttina vaiheiden välissä, ja eriyttäminen kahtena rivinä ("Jos olet jumissa", "Jos olet edellä") kolmen tason sijaan.
Suositus: kyllä. Vaatii yhden jaetun muutoksen (`scripts/ahjo.py`), joka ajetaan yksin ennen sisältötyötä.

## Dronelabra

**12. Lennetäänkö vain sisällä?** Ulkolento kameradronella edellyttää Traficomin mukaan koulun rekisteröitymistä operaattoriksi, tunnusta droneen ja rajoitusten tarkistusta ennen lentoa ([Rekisteröityminen ja teoriakoe](https://www.traficom.fi/fi/miehittamaton-ilmailu/rekisteroityminen-ja-teoriakoe), [Missä ei saa lennättää](https://www.traficom.fi/fi/miehittamaton-ilmailu/missa-ei-saa-lennattaa); avattu 22.12.2026).
Suositus: ensimmäinen toteutus vain sisällä, nimetyssä tilassa, jonka käytöstä on sovittu rehtorin ja kiinteistön kanssa. Ulkolento on erillinen myöhempi päätös. Väite "sisälento ei kuulu droneasetuksen piiriin" tarkistetaan alkuperäislähteestä ennen kuin se jää sivulle: en löytänyt sitä tänään avaamiltani sivuilta.

**13. FPV-lasit sisällä.** Suunnitelmatiedoston mukaan valmistaja kehottaa erityiseen varovaisuuteen sisätiloissa. EASAn mukaan laseilla lennettäessä vieressä on oltava tähystäjä, jolla on suora näköyhteys ([EASA, FPV](https://www.easa.europa.eu/en/the-agency/faqs/i-am-drone-racing-andor-flying-drones-goggles-fpv-open-category); avattu 22.12.2026).
Suositus: lasit vain opettajan hyväksymässä tilassa, yksi drone kerrallaan, tähystäjä vieressä, vain perustila; jokainen tehtävä on tehtävissä myös ilman laseja (lukee jo ohjeessa). Jos tila ei sovi, tunti 9 pidetään ilman laseja.

**14. Tunnin 8 säätökoe.** Opiskelija muuttaisi dronen ohjelman säätöarvoa. Valmistajan ohje ei sisällä tehtävää, eikä sallittuja arvoja ole päätetty.
Suositus: opettaja kokeilee ensin itse. Jos turvallista rajaa ei löydy, tunnit 8 ja 12 tehdään vertailukokeena ilman ohjelmamuutosta (esimerkiksi lentäjän tai mittaustavan vertailu), ja säätö käsitellään lukemalla ohjelmaa ja lohkokaaviolla.

**15. Akut ja vakuutus.** Latauspaikka, valvonta ja säilytys sekä se, kattaako koulun vastuuvakuutus lennättämisen, ovat suunnitelmatiedostossa "koulun tarkistettava itse".
Suositus: sovitaan paloturvallisuudesta vastaavan ja rehtorin kanssa ennen tuntia 3 (akut tulevat käyttöön) ja kirjataan aiheeseen "Dronet: akkujen lataus ja säilytys" hyväksyjän nimellä.

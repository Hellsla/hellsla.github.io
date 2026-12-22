VERDICT: PASS
CONTENT-HASH: 9077b8a3fdc44e8a

## Blocking

## Polish
- lesson.md "Tulos" (esimerkki) — suhteelliset virherajat "2 %" ja "0,67 %" on laskettu pyöristetyistä arvoista 0,03 V ja 0,010 V; tarkat arvot ovat 1,8 % ja 0,63 % (0,0275 : 1,50 ja 0,0095 : 1,500). Fix: laske suhteellinen virheraja pyöristämättömistä arvoista tai sano "noin 2 %" ja "noin 0,7 %".
- lesson.md "Kaava: Yleismittarin virheraja" — virherajan laskeminen menee hieman LOPS-täsmennyksen (kytkentä, yleismittari, alue, mittarin vaikutus) yli. Se perustelee pienimmän sopivan alueen ja tukee kokeellisuutta, joten se saa jäädä, mutta pidä siitä jäävä työmäärä kohtuullisena: Etsi virhe ja siirto ovat jo valinnaisia.
- inquiry.json ennuste-2 prompt: "Paristojen jännite on 4,5 V" → "Kolmen pariston yhteisjännite on 4,5 V" (selkeämpi, vastaa kokeen asetusta).
- inquiry.json tarkistus-1: oikea vastaus on valinnoista pisin ja yksityiskohtaisin; lyhennä tai pidennä muita, ettei pituus vihjaa.
- lesson.md "Mittausalueen valinta" ja yleismittari: tuo kuvan COM- ja V mA -liittimien selitys lähemmäs simulaatiota (sim näyttää liittimet, mutta teksti viittaa "kuvan esimerkkimittariin" ilman kuvan numeroa).

## Checked
- Polku: hook, ennusteet, simulaatio ja kokeet, teoria, esimerkki ja tehtävät etenevät ilman hyppyä. Avauskysymys vastataan johtopäätöksessä, eikä vastausta paljasteta ennen sitoutumista.
- Ennusteet voi kumota: ennuste 1 (sarja1/sarja2) ja ennuste 2 (rinnalla/sarjassa/pariston rinnalla) saavat mallin lukemat kokeessa. Jokaisella vaihtoehdolla on harhakäsitystä korjaava palaute.
- Muuttujien hallinta: koe 1 ja 2 lukitsevat alueen ja paristot ja muuttavat vain kytkentää. Koe 3 lukitsee paristot ja muuttaa vain aluetta.
- Simulaatio (390 ja 1280 px) on selkeä: liittimet, johdot, lukema ja lamppu näkyvät, ja oikosulun sekä sulakkeen seuraus ovat havaittavissa.
- Esimerkki on vaiheistettu yksi askel per vaihe, ja kuvat ovat tekstin vieressä. Teksti ei ole seinä, ja pysähdy-kysymykset rytmittävät sitä.
- Harhakäsitys "suurin alue aina paras" on sekä tekstissä että Etsi virhe- ja siirto-tehtävissä. Virheet ja vihjeet ovat aitoja.
- Poistumislippu testaa ydinideaa (OL, virheraja), ja ratkaisut ovat seurattavissa askel askeleelta.
- Suomi: termit vastaavat sanastoa (virtamittari, jännitemittari, mittausalue, oikosulku), eikä virheitä löytynyt lukuun ottamatta edellä mainittuja.
- Mittarin vaikutus piiriin kuuluu tavoitteisiin ja on sekä tekstissä että selitystehtävässä.
- Työmäärä on yksi oppitunti: kaksi pakollista koetta ja yksi valinnainen.

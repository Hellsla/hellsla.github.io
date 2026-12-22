VERDICT: PASS
CONTENT-HASH: 824db2506382584f

## Blocking
- none

## Polish
- Simulaatio 390 px:n kuvassa tekstit "vastaanotinkäämi" ja "puhelin" ovat kenttäviivojen päällä, ja kun z = 3 mm, vastaanottimen kuparipisteet osuvat lähettimen johdinmerkkien päälle. Geometria on entinen, uusi piirtotapa ei pahenna asiaa.
- Kuvaajan käyrä alkaa kohdasta z = 3 mm, mutta akselin merkinnät ovat 0, 10, 20 ...; merkintä kohtaan 3 mm auttaisi.

## Checked
- Luin koko paketin suomeksi, myös jokaisen inquiry.jsonin otsikon, vaihtoehdon, palautteen, vihjeen ja virhearvon, lähtölipun ja simulaation tekstit. Ei käännösvirheitä, eikä mikään teksti paljasta vastausta ennen sitoutumista.
- Polku vastaa paikkaa: induktio, pyörrevirrat ja kokonaisheijastuminen yhdistetään kolmessa laitteessa. Neljä ennustetta: 1 ja 2 kumoutuvat mallin arvoilla, 3 ja 4 odottavat teoriaa. Väärien vaihtoehtojen palaute korjaa virhekäsityksen.
- Kokeissa vain yksi suure vaihtuu ja toinen on lukittu. Koe 1 kumoaa vaihtoehdot "lähes kaikki", "puolet" ja "ei mitään", koe 2 kumoaa vaihtoehdon "samankokoinen on paras" etäisyydellä 20 mm. Johtopäätöksen kriteerit ovat havaittavia ja vastaavat mallivastausta. Mittausaineistolla (Ravenscraft) on lähde ja varaus.
- Esimerkki on porrastettu seitsemään vaiheeseen. Siirtotehtävässä on kolme vihjettä ja todellisia virhearvoja. Tarkistuskysymykset testaavat käsitteitä.
- Simulaation muutos (vain piirtokoodi, git diffin mukaan): avasin kaikki jälkeen-kuvat (alku z3, z8/R10, z15/R20, z40/R40, koko sim 1280 px). Vastaanottimen läpi kulkevien viivojen hehku säilyttää värin ja viivan paksuuden, joten väri ei ole ainoa tieto. Kuvaajan piste ja käyrä erottuvat paremmin. Tekstit ja paikat ovat ennallaan ja luettavissa, ja 1280 px:n asettelu (sim kokeiden vieressä) toimii.
- Tiiviste sama alussa ja lopussa.

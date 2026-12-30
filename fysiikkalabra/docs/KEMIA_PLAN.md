# Kemia Ruukkilabraan: suunnitelma (työjono 121)

Toimeksianto: `docs/briefs/kemia-2026-12-28.md`. Tavoite: ruukkilab.fi/ke näyttää ja toimii kuten ruukkilab.fi, moduulit KE1–KE6 ja kertausjakso KE7.

## Lähteet

| Mitä | Missä |
|---|---|
| LOPS 2019, kemian moduulit sanatarkasti (ePerusteet, peruste 6828810) | `docs/lops2019/kemia/eperusteet-kemia-lops2019.json` |
| OPH:n ja MAOL:n kemian tukimateriaali (sisältöjen täsmennykset, taidot moduuleittain) | `docs/lops2019/kemia/oph-kemian-tukimateriaali-lops2019.pdf` ja `.txt` |
| Ylioppilaskokeiden 2022–2026 rakenne ja tehtäväotsikot | `docs/kemia/yo-kokeet.md` |
| Moduulit, tavoitteet, sisällöt, teemat ja lukujako | `kemia/curriculum.json` |

## Rakenne

- Kemia on sama sivusto ja sama rakennus: `scripts/build.py` kutsuu `scripts/kemia.py`:tä, joka kirjoittaa kansion `site/ke/`. Sivut käyttävät samaa sivupohjaa, tyylitiedostoa, laattoja ja lukukortteja kuin fysiikka. Kansio jakaa juuren tiedostot kuten kielikansio (`../site.css`).
- `kemia/curriculum.json` on kemian ainoa rekisteri, muodoltaan sama kuin `curriculum.json`. Fysiikan `curriculum.json` pysyy vain fysiikan rekisterinä, joten fysiikan tarkistukset eivät muutu.
- Kielet kuten fysiikassa: suomi, englanti ja selkosuomi (opettaja 2026-12-28 "Do the translatkons also", työjono 121.6). Osoitteet `site/en/ke/…` ja `site/fi-easy/ke/…`; käännökset `content/<kieli>/courses.json` (README "Chemistry chapters").
- Kemian sivujen murupolku on Ruukkilabra › Kemia › KE1. Fysiikan etusivulle ei lisätä linkkiä kemiaan ilman opettajan lupaa (uusi käyttöliittymäteksti).

## Lukujako (ehdotus)

KE1 ja KE2: 8 lukua (1 op). KE3–KE6: 16 lukua (2 op). Sama mitoitus kuin fysiikassa. Jokaiselle LOPSin keskeiselle sisällölle on luku. Kemian asiantuntijan arvio ja lukujen sisältöön kirjattavat asiat (S6): `docs/kemia/asiantuntija-2026-12-28.md`. Tukimateriaalin rajaukset on otettu huomioon:

- KE1: ainemäärä ja konsentraatio vain peruslaskuina, pitoisuus myös massaprosentteina; kvanttimekaaninen atomimalli vasta KE3:ssa.
- KE2: vahvat ja heikot sidokset, poolisuus ja ominaisuuksien selittäminen; ei piirto-ohjelmia.
- KE3: liuoksen valmistus, laimentaminen ja standardisuora ensin; hapettuminen vain alkoholien hapettumissarjassa (primaarinen alkoholi → aldehydi → karboksyylihappo; sekundaarinen alkoholi → ketoni; tertiaarinen ei hapetu tässä sarjassa); suhdekaavan määrittämistä palamistuotteista ei edellytetä KE3:ssa, mutta sitä harjoitellaan KE7:ssä (syksy 2024, tehtävä 11: empiirinen kaava).
- KE4: eetterien, esterien ja amidien reaktiot, biomolekyylit ja polymeerit; ei reaktiomekanismeja; aktivoitumisenergia ja energianmuutokset vasta KE5:ssä ja KE6:ssa.
- KE5: entalpia, Hessin laki, sähkökemia (myös It = nzF), reaktiosarja- ja seoslaskut, metallit ja kiertotalous; ei Gibbsin energiaa eikä siirtymämetallikomplekseja; energiantuotannon muodot kuuluvat fysiikkaan.
- KE6: vain homogeeninen tasapaino konsentraatioilla (ei osapaineita: tukimateriaali; ei liukoisuustuloa: LOPSin sisältö on homogeeninen tasapaino); puskurit kvalitatiivisesti.
- KE7: luvut 2–8 kertaavat KE1–KE6:n aiheittain; luvut 1, 9 ja 10 harjoittelevat kokeen rakennetta (osa 1: 20 p. monivalinta, osa 2: tehtävät 2–8, 15 p., osa 3: tehtävät 9–11, 20 p.).

## Kemian asiantuntija (opettaja 2026-12-28, B 1127)

Kemian suunnitelmissa ja materiaaleissa on mukana kemian asiantuntija, samoin kuin fysiikassa on fysiikan asiantuntija (`.claude/agents/science-reviewer.md`).

- **Kuka**: oma agentti `chemistry-reviewer` (Opus), kemian ainoa sisällön oikeellisuuden arvioija. Se on eri kuin tekijä eikä muuta tarkistettavaa tekstiä. Agentin tiedosto ja kemian ohjeet (`docs/chemistry-guardrails.md`) tehdään vaiheessa 2, ennen malliluvun kirjoittamista.
- **Suunnitelmat**: asiantuntija tarkistaa lukujaon, lukujen järjestyksen, laajuuden (LOPS ja tukimateriaali), merkintäsäännöt ja jokaisen luvun suunnitelman ennen kirjoittamista ja ennen kuin ne näytetään opettajalle.
- **Materiaalit**: jokainen luku, tehtäväsarja, koe, kuva, simulaatio, kokeellinen työ ja kalvosarja saa asiantuntijan hyväksyvän raportin ennen julkaisua: käsitteet ja mallien ehdot, reaktioyhtälöt, nimet ja rakennekaavat, olomuodot, luvut ja yksiköt (laskee itse uudelleen), merkitsevät numerot, taulukkoarvot, turvallisuus ja jätteet. Turvallisuusohjeet hyväksyy lisäksi opettaja.
- Pedagogiikan ja ulkoasun katselmoinnit tehdään erikseen kuten fysiikassa.

## Kuvat ja tehtävät jokaisessa kemian luvussa (opettaja 2026-12-28, B 1143)

Opettajan sanat: "Remember same quality with che istry, actual photos and lots of drawi gs, same rewuireme ts for the exercices". Koskee kaikkia kemian lukuja, ke1-7 mukaan lukien:
- **Valokuvia vähintään 3.** Vapaa lisenssi (CC0, public domain, CC BY, CC BY-SA, Pexels), lisenssi ja tekijä tarkistettu alkuperäiseltä sivulta, krediitti `photos.json`:ssa ja alt-teksti kuten fysiikassa. Kuva näyttää juuri sen aineen, jonka teksti nimeää. Ei tekoälykuvia eikä tunnistettavia ihmisiä.
- **Piirroksia runsaasti**, fysiikan tarkassa piirrostyylissä, tausta sivun beige, ei valkoisia kortteja eikä päällekkäisiä hiukkasia.
- **Kuvatehtäviä vähintään 25 %** tehtävistä, ja kuvaa tarvitaan oikeasti vastaamiseen.
- **Tehtävien vaatimukset kuten fysiikassa**: 8 + 7 + 5, vihjeet, täydet ratkaisut, virhekohtainen palaute, monivalintojen vastauspaikat, yksiköt, lint.
- Uudet valokuvat ja piirrokset näytetään opettajalle ennen julkaisua.

## Vaiheet

| Vaihe | Sisältö | Tila |
|---|---|---|
| 1 | Etusivu `/ke`, kurssisivut KE1–KE7, ikonit, rekisteri, lähteet, tarkistus ja testi | hyväksytty 2026-12-28 (B 1126), PR #2186 |
| 2 | Kemian merkintäsäännöt ja arvot: reaktioyhtälöiden ja kaavojen ladonta (KaTeX mhchem), MAOL-taulukoiden arvot, olomuotomerkinnät, kemian `physics-guardrails`-vastine `docs/chemistry-guardrails.md`, agentti `chemistry-reviewer` | luonnos: ohje, agentti ja ke1-7:n suunnitelma (`docs/kemia/ke1-7-suunnitelma.md`); MAOL-arvot avoinna (mhchem lisätty vaiheessa 3) |
| 3 | Oppituntien tuotantolinja kemialle: `courses.py`, `build.py` ja tarkistukset lukemaan myös `kemia/curriculum.json`; sisältö `content/fi/KE1/…`, sivut `site/ke/ke1-1.html`. Noin sata skriptiä olettaa FY-koodin, joten muutos tehdään pieninä jaettuina PR:inä | luonnos: se, minkä läpi ke1-7 kulkee (README "Chemistry chapters"), ja mhchem; muut FY-koodin olettavat osat on lueteltu samassa kohdassa |
| 4 | Pilottiluku ke1-7 Ainemäärä ja moolimassa koko putken läpi (teksti, tutkimus, tehtävät, katselmoinnit: kemian asiantuntija, pedagogiikka, ulkoasu) | verkossa (#2202, #2206, korjaukset #2215) |
| 5 | Kemian YO-hakemisto: kokeiden tehtävät moduuleihin ja lukuihin kahdella lukijalla | ei aloitettu |
| 6 | KE1 ja KE2 kokonaan, sitten KE3–KE6 opettajan järjestyksessä; KE7:n valmentaja FY9:n mallilla | KE1:n suunnitelmat hyväksytty (B 1168), luvut järjestyksessä 3, 4, 5, 6, 8, 1, 2 |

## Opettajan päätökset (2026-12-28, B 1126)

- Hyväksytty: ikonit KE1–KE7, johdantokysymykset, lukujako ja teemat (90 lukua, kemian asiantuntijan seitsemän muutosta mukana, B 1128; arvion S6-taulukon ja kappaleiden numerot ovat vanhan jaon mukaisia), KE7:n nimi "Kemian ylioppilaskertaus" ja etusivun teksti "Lukion kemian moduulit KE1–KE7. Oppitunnit ovat tulossa."
- Linkki fysiikan etusivulta kemiaan lisätään vasta, kun ensimmäiset oppitunnit ovat valmiit; paikka ja teksti näytetään opettajalle.

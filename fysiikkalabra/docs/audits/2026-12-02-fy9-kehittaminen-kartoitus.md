# FY09:n kehittäminen: nykytilan kartoitus ja toteutussuunnitelma (työjono 44.0, 2026-12-02)

**Opettaja hyväksyi suunnitelman 2026-12-02 työistunnossa sanoin "hyväksyn suunnitelmat".** Tämä hyväksyy P0→P2-jaon; kohdan 7 kysymysten suositukset ovat voimassa, ellei opettaja muuta niitä. Se ei hyväksy uusia käyttöliittymätekstejä, kuvia eikä §5:n diagrammia: ne hyväksytään PR kerrallaan (kohta 5).

Opettajan vastaukset kysymyksiin 1–11: docs/tyojono.md kohta 44 ja docs/hyvaksynnat.md B 184 (P0-1 pois: vastaustekniikka fy9-koe:en).

Vain docs, yksi PR. Ei muuta sivuston sisältöä, `tyojono.md`:tä eikä käyttöliittymätekstejä. Toimeksianto sanatarkasti:
`docs/fy9/kehittaminen-toimeksianto-2026-12-02.md` (koordinaattorin PR #1048). Toteutus alkaa vasta, kun opettaja on hyväksynyt tämän
suunnitelman (kysymykset kohdassa 7).

**Tiivistelmä.** FY9:ssä on jo suurin osa toimeksiannon *rakenteesta*: lähtötasotesti, valmentaja, minikokeet, koetila, kertauspolku,
vihjeet, itsearvio, 45 aineistotehtävää FY1–FY9, YO-sekoitin ja Abitti 2 -ohje. Puuttuvat ennen kaikkea *sisällöt ja metatiedot*, jotka
toimeksianto nimeää uusiksi: oma vastaustekniikan kokonaisuus (käskyverbeistä puuttuvat osoita, vertaile ja pohdi; aineisto- ja
kokeellisen tehtävän vastaustekniikka), opiskelija sensorina (ei yhtään tehtävää paitsi yksi esimerkki), taitotunnisteet ja suodatus
(YO-sekoitin suodattaa vain moduulin, osaamisen ja kolmen tehtävätyypin mukaan), linkit julkisiin YO-kokeisiin (ei yhtään), osaamisen
laadun seuranta taidoittain ja YO-tehtävän tilat, tulostettava kalenteri sekä §5:n piirakkadiagrammi. Kaikki nämä voidaan rakentaa
olemassa olevien rakenteiden päälle; uutta järjestelmää ei tarvita. Yksi uusi yksikkö (Vastaustekniikka) on suositus, ei pakko (kysymys 1).

## 1. Mitä FY09 sisältää nyt

Lähteet: lähdetiedostot, `preview/` (`build.py --all`, tämän PR:n haara = `main` 89542ee0) ja sen sivut 390 px:n näkymässä
(Chromium), tehtäväindeksit ja `docs/FY9_ADAPTIVE_PLAN.md`. Kaikki alla on luettu rakennetusta sivusta tai sen datasta, ei muistinvaraisesti.

| Osa | Nyt | Missä |
|---|---|---|
| Yksiköt | 16 oppituntia, 7 lukua (Koe ja kokeellisuus 3 · Energia ja lämpö 3 · Liike ja vuorovaikutus 4 · Värähtely ja aallot 1 · Sähkö ja magnetismi 3 · Moderni fysiikka 1 · Harjoituskoe 1), fi, fi-easy, en | `content/<kieli>/units/fy9-*`, `local-courses.json` `FY9` |
| Pitkät YO-tyyliset tehtävät | 131 tehtävää, 501 kohtaa: 305 laskentaa, 167 sanallista, 29 kuvaajakohtaa. Jokaisella `skills` (luvut), `links`, kohtakohtainen pisteytys, mallivastaus, 454/501 kohdalla 1–3 vihjettä (11c). Lähdetieto: 122 keksittyä esimerkkiä, 5 tilastoa, 2 simuloitua. Pisteet 11–20, 80 tehtävää 15 p | `sovella/tasks.json`, `solutions.md` |
| Lyhyet tehtävät | 6 Lähtötaso-ennustetta per yksikkö, Esimerkit- ja Testaa ja arvioi -tehtävät, vihjeet ja yleisen virheen palaute | `inquiry.json` |
| Navigaatio, kurssisivu | `FY9.html`: pääpainike (Tee lähtötasotesti / Jatka kertausta), kolme reittiä (Kertaa aihetta, Valitse yo-tyylinen tehtävä, Tee minikoe), Valmentaja-laatta, Tietoa opintojaksosta, Oma eteneminen (0/131), Oma itsearvio (0/45), luvut ja oppitunnit, YO-sekoitin. Sivun korkeus 390 px:llä 5 000 px. 40.3 (#948) tiivistää sen vielä | `scripts/local_courses.py`, `templates/` |
| Valmentaja | `FY9-valmentaja.html`: Seuraavaksi (suositus, enintään 3 tehtävää, syy näkyvissä), osaamisalueiden tilat (Ei vielä näyttöä … Vahva, kertaa pian), tavoite L–E / M–C / B–A ja käydyt kurssit, vaikean vaiheen ilmoitus (7 vaihetta), toistuvat virheet, kertauspolku, minikokeet. Kaikki laitteella (`ruukkilabra:fy9-valmentaja`), ei seurantaa | `scripts/valmentaja.py`, `templates/valmentaja.js`, `kertaus/FY9.json` |
| Lähtötasotesti | 24 tehtävää (FY1–FY8, 3 kustakin; 12 monivalintaa + 12 numeerista), moduulin valinta, "Kertaa tämä asia", "Seuraava tehtävä", moduulin loppuyhteenveto "Kertaa nämä", jatkuu päivityksen jälkeen (33.2) | `fy9-koe` `testi-1…24`, `scripts/lahtotaso.py` |
| Minikokeet | 12 kiinteää koostetta: 6 aihetta 30 min · 2 Osa I 30 min · 2 Osa II 60 min · 2 aineisto 60 min; 10–21 p; sivut `fy9-minikoe-*.html` leikataan yksiköiden korteista (ei kopioita) | `kertaus/FY9.json` `minikokeet`, `scripts/koetila.py` |
| Harjoituskoe | `fy9-harjoituskoe`: 6 h, 120 p, 11 tehtävää / vastataan 7:ään (Osa I 20 p, Osa II 4/7 · 15 p, Osa III 2/3 · 20 p), ohjeet ja aikasuunnitelma, ei vihjeitä | `content/fi/units/fy9-harjoituskoe` |
| Koetila | ajastin, vihjeet, "Lähellä"-palaute, mallivastaukset, ratkaisut ja taitolinkit ("Taidot luvuista") poistetaan sivulta kokeen ajaksi; tehtävien valinta (Osa II 4, III 2); kirjaus. 40.5 odottaa | `templates/koetila.js`, `scripts/koetila.py` |
| Kertauspolku | 14 tai 28 vrk, koepäivä (syötetään), harjoituspäiviä viikossa, minuutteja päivässä, tavoite; vain tämän päivän kortti auki; tehty-merkintä lokista; ei ilmoituksia | `templates/valmentaja.js` |
| Vihjeet | 11c: vihjeportaat pitkiin tehtäviin kaikissa 15 yksikössä, ei harjoituskokeessa | `scripts/practice.py` |
| Itsearvio | pisteytys kriteeri kerrallaan, "Pisteytä oma vastauksesi · enintään N p", arvioimaton ≠ 0 p (33.4); tavoitteiden itsearvio a–d (`omaarvio.js`); 36: väittämät teoiksi (luonnos #943) | `templates/selfassess.js`, `omaarvio.js` |
| Aineistotehtävät | 45 soveltavaa aineistotehtävää FY1–FY9 (A1–A5, kohta 19), FY9:ssä 28 kuvaajakohtaa ja 9 aineistotehtävää (minikokeet m60-aineisto) | moduulien Sovella itsenäisesti, `tasks.json` |
| Simulaatiot, tutkimukset | FY10-tutkimukset (27) ja FY1–FY8:n simulaatiot; FY9 linkittää luvun tasolla (`skills`), ei omia simulaatioita | `content/fi/tutkimukset`, moduulit |
| Linkit FY1–FY8:aan | `skills` (luku-id) ja `links` (osaaminen → luku); sivu näyttää luvun nimen, ei id:tä | `tasks.json`, `inquiry.json` |
| TVT-ohjeet | 9: kuvaaja, sovitus, kulmakerroin, epävarmuus, taulukkolaskenta, mittausohjelma, videoanalyysi, nopeus datasta, työselostus; lisäksi Abitti 2 -ohje (28.11.2026) | `content/<kieli>/tvt/` |
| YO-sekoitin | 159 tehtävää (131 FY9 + 28 moduulien); haku; suodatus: moduuli, osaaminen (6), tehtävätyyppi (3: laskutehtävä, kuvaaja ja aineisto, selitys tai suunnitelma); "Arvo kolme tehtävää". Sivu 34 800 px | `scripts/mixer.py` |
| Tekninen toteutus | staattinen sivusto, ei palvelinta; kaikki tila selaimessa (avaimet `ruukkilabra:*`, `fl:*`, IndexedDB); varmuuskopio "Tallenna työ tiedostoon"; sidetiedosto `kertaus/FY9.json` ei vanhenna katselmointeja; tehtävä-id:t samat kolmessa kielessä | `scripts/`, `templates/` |

**Mitä sivu ei sisällä.** Yhtään linkkiä julkisiin YO-kokeisiin tai niiden hyvän vastauksen piirteisiin tehtävätasolla (sisältö linkittää vain
YTL:n määräys- ja ohjesivuihin sekä kolmeen pisteytysohjesivuun `fy9-koe`:ssa ja minikokeiden ohjeessa); tehtävissä ei ole tutkintokertaa,
tehtävänumeroa, vaikeustasoa eikä taitotunnistetta; tulostettavaa kalenteria ei ole (`templates/valmentaja.js` ei sisällä tulostustyylejä).

## 2. Toimeksiannon §3–§15: on / osittain / puuttuu

| § | Vaatimus | Tila | Missä / mikä puuttuu |
|---|---|---|---|
| 3 | Rakenne, etusivun kuusi pääkokonaisuutta, kompakti | **osittain** | Kuudesta: lähtötaso (pääpainike), kertaus (luvut), YO-tehtävät ja harjoituskokeet (sekoitin, minikoe) **on**. **Lukusuunnitelma** on vain Valmentaja-sivulla (ei etusivun reitti), **taidot** ja **vastaustekniikka** ovat vain luvun 1 oppitunteina (`fy9-mittaaminen`, `fy9-kokeellisuus`, `fy9-koe`) eivätkä nouse esiin. Etusivu on pitkä (5 000 px); 40.3 (#948) tiivistää. Ei uusia kortteja: nimetyt oikotiet |
| 4 | YO-kokeen rakenne ja tehtävätyypit | **osittain** | `fy9-koe/unit.md` "Koe ja ajankäyttö": rakenne, pisteytys, Osa I–III, ajankäyttö (360 min, 3 min/p), valintastrategia ("selaa kaikki tehtävät"), sähköinen koe; `tvt-abitti2`: Abitti 2 -ohjelmat. **Puuttuu:** seitsemän tehtävätyypin esittely (monivalinta, laskenta, sanallinen, graafinen, aineisto, kokeellinen, yhdistävä) omina vastausohjeinaan; "vaativankin tehtävän alakohdat voivat olla saavutettavissa" (ei yhtään osumaa); tehtävän pisteet 30 p (YTL: 15, 20 tai 30 p; sivu sanoo 15 ja 20); merkkimäärärajoitetut tehtävät (YTL määräys 2.4); hyvän vastauksen piirteet tehtävätasolla |
| 5 | Piirakkadiagrammi 160 tehtävästä | **puuttuu** | Ei diagrammia eikä aineistoa. Luokittelu tarkistamatta (kohta 6): ei julkaista ennen tarkistusta |
| 6 | Graafiset, digitaaliset ja tutkimukselliset taidot | **osittain** | `fy9-mittaaminen` (FY1:n mittaus, epävarmuus, kuvaajat), `fy9-kokeellisuus` (oma tutkimus, työselostus), 9 TVT-ohjetta (kuvaaja, sovitus, kulmakerroin, epävarmuus, taulukkolaskenta, nopeus datasta: laskettu sarake), FY10-tutkimukset; 29 kuvaajakohtaa. Olemassa: aineiston tuonti ja laskettu sarake (`tvt-taulukkolaskenta`, `tvt-nopeus-datasta`), sovite, kulmakerroin, linearisointi (aallot, kokeellisuus), tangentti (liike), epävarmuus, työselostus. **Puuttuu:** graafinen derivointi ja integrointi (ei osumia), mallin pätevyysalue, tangentti ja pinta-ala tulkintana koevastauksessa, fysikaalisten piirrosten oma taitopolku (voimakuviot, kytkentäkaaviot, sädekuviot, energiatasokaaviot: vain yksittäisinä tehtävinä), suurten aineistojen käsittely, **ei yhtä taitokokonaisuutta moduulirajat ylittäen** |
| 7 | Asteittain vähenevä tuki, kuusi vaihetta | **osittain** | Yksikön rakenne (Ennusta · Teoria · Esimerkit · Tehtävät) ja vihjeportaat (11c) toteuttavat osan: malliesimerkki, tuettu, itsenäinen, itsearvio. **Puuttuu:** *taitokohtainen* eteneminen (laskettu sarake: näytetään → ohjattu → tunnista itse muunnos → soveltava eri moduulista); samaa taitoa harjoittavat tehtävät eri moduuleista voi löytää vain käsin (ei suodatusta) |
| 8 | Vastaustekniikka omana kokonaisuutena | **osittain** | `fy9-koe`: täydellinen ratkaisu seitsemässä vaiheessa, ratkaise ensin symboleilla, tarkkuus, kuvaajat ja kaavat koneella (kuvaajan tulos, sovite, kulmakerroin; "pelkkä ohjelman tulostama luku ei ole perusteltu vastaus"), Yleisiä virheitä, 3 testaa ja arvioi -tehtävää. Hook: kaksi vastausta samaan tehtävään. **Puuttuu:** käskyverbeistä taulukossa 6 sanaa (laske/määritä, selitä, perustele, määritä graafisesti, arvioi, suunnittele): **osoita, vertaile ja pohdi puuttuvat**, eikä lyhyitä esimerkkejä siitä, miten verbi muuttaa vastausta; sanallisen vastauksen taidot (makro–mikro, rajaukset); aineistotehtävän vastaustekniikka (aineistoon viittaaminen, väitteiden arviointi); kokeellisen tehtävän vastaustekniikka (suunnittelu, mittausmenetelmän perustelu) vain `fy9-kokeellisuus`:ssa; "älä tee mekaanista kaavaa" -varaus puuttuu. `fy9-koe` on jo 35 kB ja 75 min |
| 9 | Opiskelija sensorina | **osittain (lähes puuttuu)** | Yksi esimerkki: `fy9-koe` hook ("Aino ja Eetu") ja Tutki-tehtävä `vastaukset` (Vastaus A ja B, pisteytysohje). Mikään muu yksikkö ei sisällä vastauksen arviointia (`Vastaus A` vain `fy9-koe`:ssa). Itsearviointi omaa vastausta vasten (`selfassess.js`) on olemassa. **Puuttuu:** 8 tyyppiä (hyvä, oikea mutta perustelematon, virheellinen malli, lasku- ja yksikkövirhe, virheellinen voimakuvio, puutteellinen kuvaaja, heikko tutkimussuunnitelma, epätäsmällinen selitys), "valitse parempi", "pisteytä annetulla ohjeella", "korjaa vastaus". Toimeksiannon 5,0 m:n pudotusesimerkki puuttuu |
| 10 | Diagnostiset testit | **on (pieniä aukkoja)** | 24 tehtävää FY1–FY8 (kolme/moduuli) vastaa toimeksiannon kahdeksaa aihetta lähes yksi yhteen (FY1 perustiedot ja graafiset taidot · FY2 energia ja ympäristö · FY3 lämpöoppi · FY4 mekaniikka · FY5 aaltoliike · FY6 sähköoppi · FY7 sähkömagnetismi ja optiikka · FY8 moderni), lisäksi 90 monivalintaa (Lähtötaso, 6/yksikkö), jokaisella vaihtoehdolla virhekäsityspalaute ja kertauslinkki, moduulin yhteenveto "Kertaa nämä". **Aukot:** kuvaajan tulkintaa ja mallin tunnistamista ei ole merkitty omina kohtinaan; testin teksti ei erikseen varoita liian vahvoista päätelmistä (tarkistettava `testi-ohje`: "Merkitse muistiin luvut …" ei lupaa arvosanaa, mikä on hyvä) |
| 11 | Metatiedot ja taitosuodatus | **osittain** | Olemassa: moduuli (`skills`-luvuista), osaaminen (6, kriteerin `tag`), pisteet, tehtävätyyppi (3), lähde (`source`, `source_note`), tehtävä-id. **Puuttuu:** pääaihe ja osa-aihe (kuuden luvun/16 yksikön lisäksi), **tutkintokerta, tehtävänumero, vaikeustaso, 14 taitotunnistetta, hyvän vastauksen piirteet, linkit alkuperäisiin YO-kokeisiin** (ei yhtään), taitosuodatin, tunnisteiden piilotus koetilassa (koetila poistaa jo `task-skills`-rivin; uusi tunniste pitää lisätä samaan joukkoon). FY9:n pitkät tehtävät ovat omia, joten tutkintokerta koskee vain uutta YO-linkkilistaa, ei niitä |
| 12 | Pedagoginen monipuolisuus | **osittain** | Laskentaa runsaasti (305 kohtaa), sanallista 167, kuvaajaa 29; aineistotehtäviä 9 minikokeessa + 45 moduuleissa; osassa tehtävistä virheellisiä väitteitä (`aallot`, `energia`, `kaasut`, `koe`). **Puuttuu:** tehtävät, joissa opiskelija tunnistaa itse sovellettavan lain; systemaattinen virheellisten/harhaanjohtavien väitteiden arviointi; vain 2 simuloitua ja 5 tilastoaineistoa; ei videoita eikä laitteiden käyttöohjeita aineistona; useita moduuleja yhdistävät: osa on, määrää ei mitattu. Vaikeustasoluokittelu säilyy (FY9:n pitkillä ei omaa tasoa, ydintehtävä = ensimmäinen) |
| 13 | Osaamisen laadun seuranta | **osittain** | Valmentaja: tila per osaamisalue ja luku (näyttö, ei määrä), tavoite, toistuvat virheet, vaikea vaihe; Tehty-rastit; tavoitteiden itsearvio a–d. **Puuttuu:** neljän tason oma arvio *taidoittain* ("En ole vielä harjoitellut … Osaan itsenäisesti"); YO-tehtävän tilat (ratkaistu itsenäisesti / tarkistettu ja pisteytetty / ratkaistu uudelleen): `selfassess.js` tallentaa pisteet ilman aikaleimaa eikä uudelleenratkaisua tunneta; opiskelusyklin kuusi vaihetta (yhtään osumaa tekstissä, "palauta mieleen" vain yhdessä teacher.md:ssä); "ei arvosanaennustetta" on voimassa (valmentajan päätös P13) |
| 14 | Lukusuunnitelma, tulostettava kalenteri | **osittain** | Kertauspolku (14/28 vrk, koepäivä, päivät/viikko, min/päivä, tavoite, tehtäväluvut) on koulusta riippumaton. **Puuttuu:** muut kirjoitettavat aineet, lepopäivät, virheiden korjausaika, harjoituskokeiden sijoitus polkuun; **tulostettava kuukausikalenteri puuttuu kokonaan** (ei tulostustyylejä valmentajassa; `@media print` vain yleinen) |
| 15 | Harjoituskokeet | **osittain** | Yksi 6 h:n koe, 12 minikoetta, koetila (kello, lukitukset, valinta), itsepisteytys, ei vihjeitä, taitolinkit pois. **Puuttuu:** toinen täysi koe; kokeen jälkeinen virheanalyysi (valmentajan "Toistuvat virheet" lähin, ei koe-kohtaista); työvälineiden harjoittelu koetilassa (Abitti 2 -ohje vain tekstinä); useita moduuleja yhdistävät tehtävät minikokeissa (osittain). 40.5 muuttaa koetilaa (murupolku, Kuuntele-palkki, numerot alapalkkiin) |

## 3. Havaitut pedagogiset puutteet

1. **Vastaustekniikka on yhden yksikön (75 min) sisällä**, eikä siinä ole kolmea käskyverbiä (osoita, vertaile, pohdi) eikä aineisto- ja kokeellisen tehtävän vastausmallia. Pisteiden menetys tulee usein juuri tulkinnasta, ei fysiikasta.
2. **Opiskelija ei koskaan arvioi toisen vastausta.** Yksi esimerkki ja yksi hook; sensorin ajattelu (vertailu, pisteytys, korjaus) puuttuu muista yksiköistä.
3. **Taitoja ei voi harjoitella taitona.** Sama taito (esim. laskettu sarake, linearisointi, kulmakertoimen tulkinta) on kymmenessä tehtävässä eri yksiköissä, mutta suodatin tuntee vain moduulin, osaamisen ja kolme tyyppiä. Toimeksiannon 14 tunnistetta ei ole missään.
4. **YO-tehtävät ovat vain omia; yhtään linkkiä alkuperäisiin kokeisiin ei ole.** Opiskelija ei näe, miltä oikea tehtävä, pisteytys ja hyvän vastauksen piirteet näyttävät (§11, §15).
5. **Seuranta mittaa kokeilua, ei laatua taidoittain.** Tila on osaamisalueittain ja luvuittain (näyttö); taidon tai YO-tehtävän uudelleenratkaisu ei näy. Opiskelusykli (palauta · ratkaise · tarkista · pisteytä · korjaa · ratkaise uudelleen) ei ole opiskelijalle kirjoitettu missään.
6. **Tulostettava kalenteri ja lukusuunnitelman realismi puuttuvat** (muut aineet, lepo). Kertauspolku täyttää polun automaattisesti, mutta opiskelija ei näe sitä paperilla.
7. **Kuvaajan analyysin yläpäätä ei harjoitella:** graafinen derivointi ja integrointi, mallin pätevyysalue, "mitä pinta-ala tarkoittaa" koevastauksessa.
8. **Koeharjoittelun ainoa täysi koe on yksi.** Toinen yritys (uusi tilanne, sama rakenne) vaatisi toisen kokeen; nyt minikokeet täyttävät osan tarpeesta.
9. **Aineistojen laatu:** 122/131 tehtävää on keksittyjä esimerkkejä; tilastoaineisto 5 ja simulaatio 2. Aineistotehtävissä "lähteen luotettavuuden arviointi" harjoittuu vähän (kolmannen auditoinnin havainto: aineisto riippuu ulkoisesta artikkelista, linkkimätä).
10. **Auditoinnin avoimet korjaukset** (kolmas otos, #1045, vaihe 1): fy9-lampo s5 b (fysikaalisesti väärä perustelu), s8 toistaa Tutki-tehtävän; fy9-sailymislait s7 c (pisteytys vaatii sitä, mitä tehtävä ei kysy), s7–s8 liian ohjattuja; fy9-moderni pisteytyksen pyöristys vs. mallivastaus, s8–s9 nimeävät mallin. Nämä korjataan omassa PR 2:ssaan ja **ennen** uutta sisältöä samoihin tiedostoihin (kohta 4.5).

## 4. Toteutussuunnitelma P0 → P1 → P2

Periaatteet: täydennetään olemassa olevaa; ei palvelinta, kirjautumista eikä seurantaa; tallennus vain valmentajan avaimiin; jokainen uusi
käyttöliittymäteksti ja kuva hyväksytään PR kerrallaan (kohta 5); FY9:n sisältö-PR:t peräkkäin, jaetut yksin ja ensin (CLAUDE.md sääntö 3, 4).
"Jaettu" = `scripts/`, `templates/`, `site.css`, `lang/`, `local-courses.json`, `curriculum.json`. Sidetiedosto `kertaus/FY9.json` ja sen
uudet tiedostot **eivät** vanhenna katselmointeja; `inquiry.json`, `unit.md`, `sovella/` vanhentavat (delta tai täysi katselmointi, `reviews.py scope`).
Token-arviot ovat karkeita, edellisten FY9-PR:ien (11b 2,5–3,5 M yhteensä, 11c-yksiköt noin 0,4–0,6 M/yksikkö kolmella kielellä) pohjalta;
ne ovat hakuja, eivät mitattuja.

### 4.0 Ehdoton ensin
- **Auditoinnin korjaus-PR (fy9-lampo, sailymislait, moderni)**, jo käynnissä; tämä suunnitelma ei muuta samoja tiedostoja ennen sen yhdistämistä.
- **40.5 koetila** (jaettu, `templates/koetila.js`, `lang/`): yhdistetään ensin; P1-1 ja P2-3 rakentuvat siihen.

### P0 (viisi PR:ää, kaikki peräkkäin)

| PR | Sisältö | Tiedostot | Laji | Riippuu | Katselmointi | Token-arvio |
|---|---|---|---|---|---|---|
| **P0-1** Yksikön rekisteröinti | Uusi yksikkö `fy9-vastaustekniikka` luvun 1 oppitunniksi 1.2 (Koe ja kokeellisuus → 4 oppituntia): vain rekisteröinti ja tyhjä runko luonnostilassa; opiskelijan sivulla ei vielä näy (katselmoimaton yksikkö ei julkaistu). Pitää tarkistaa, että luonnosyksikkö ei riko lukumääriä (`FY9.html` "16 oppituntia", `kertaus/FY9.json`, `units.py check`) | `local-courses.json`, `scripts/units.py` testit tarvittaessa, `content/fi/units/fy9-vastaustekniikka/unit.json` | **jaettu, yksin** | 40.5, kysymys 1 | CI (`test_unit_i18n`, `check_layout`) | 0,1–0,2 M |
| **P0-2** Koe ja tehtävätyypit (§4) | `fy9-koe`: seitsemän tehtävätyyppiä lyhyesti (mitä kysytään, miten vastataan, linkki oikeaan vastaustekniikkaan), "alakohtia voi saada vaikean tehtävänkin sisällä", tehtävien selaus ennen valintaa, merkkimäärärajat, 30 p -tehtävä, YTL-lähteet ja lukupäivä, linkit **hyvän vastauksen piirteisiin** (vain tarkistetut). Ei kopioi tehtäviä | `unit.md`, `inquiry.json` (fi, fi-easy, en) | FY9 | P0-1:n jälkeen; YTL-tarkistus (kohta 6) | delta, 3 roolia × 3 kieltä | 0,5–0,7 M |
| **P0-3** Vastaustekniikka (§8) | `fy9-vastaustekniikka` täyteen: laskennallinen (olemassa oleva 7 vaihetta siirretään linkiksi `fy9-koe`:sta, ei kopioida), sanallinen, **kahdeksan käskyverbiä lyhyin esimerkein**, graafinen (tulos, sovite, tulkinta, tarkkuus), aineisto, kokeellinen; "ei mekaaninen kaava" -kehys; 6 tehtävää (yksi per tyyppi) Sovella-muodossa. Esimerkki: 5,0 m:n pudotus kahtena vastauksena | `content/{fi,fi-easy,en}/units/fy9-vastaustekniikka/*`, kuvat, `inquiry.json`, `sovella/` | FY9 | P0-1, P0-2 | **täysi** (uusi yksikkö): science (Opus), pedagogy, visual × 3 kieltä | 1,5–2,2 M |
| **P0-4** Taidot (§6, §7) | Taitokokonaisuus olemassa olevien yksiköiden päälle: `fy9-mittaaminen` saa aineiston käsittelyn → kuvaajan → analyysin ketjun (laskettu sarake, linearisointi, tangentti/pinta-ala graafisena derivointina ja integrointina, mallin pätevyysalue) kuudella vaiheella (teoria · malli · ohjattu · itsenäinen · soveltava · itsearvio); `fy9-kokeellisuus` saa tutkimuksen suunnittelu–luotettavuus -ketjun; fysikaaliset piirrokset: tehtäväsarja (voimakuvio, kytkentäkaavio, sädekuvio, energiatasokaavio) linkkeinä FY1–FY8:n omiin tehtäviin. TVT-ohjeet linkitetään, ei kopioida. Soveltavat tehtävät eri moduuleista | `fy9-mittaaminen`, `fy9-kokeellisuus` (`unit.md`, `inquiry.json`, `sovella/`), kuvat | FY9, kaksi PR:ää (a mittaaminen, b kokeellisuus + piirrokset) | P0-3 (tehtävätyypit), 4.0 | delta + uusien tehtävien täysi | a 0,8–1,1 M, b 0,8–1,1 M |
| **P0-5** Etusivu (§3) | Ei uusia kortteja tai painikkeita. Etusivulla luvun 1 oppitunnit nimetään niin, että *taidot* ja *vastaustekniikka* löytyvät; "Oma lukusuunnitelma" nostetaan Valmentaja-laatan alle yhdeksi riviksi (jos opettaja haluaa); sivun korkeus mitataan ennen/jälkeen. Toteutetaan **vasta kun 40.3 (#948) on yhdistetty**, jotta sama sivu ei muutu kahdesti | `scripts/local_courses.py`, `templates/`, `lang/fi.json` (+en, fi-easy) | **jaettu, yksin** | 40.3, P0-3 | `test_home`, `check_layout`, kuvat ennen/jälkeen | 0,3–0,5 M |

### P1

| PR | Sisältö | Tiedostot | Laji | Riippuu | Token |
|---|---|---|---|---|---|
| **P1-1** Taitotunnisteet ja suodatin (§11) | `skilltags` (14 tunnistetta, sama tehtävä voi saada useita) **sidetiedostoon** `kertaus/FY9-taidot.json` (avain `<yksikkö>-s<n>` tai `…#<id>`; ei vanhenna katselmointeja); `mixer.py`: suodatin "Taito" (oletuksena auki mutta ratkaisumenetelmää paljastava tunniste voidaan piilottaa: "Piilota taidot" ja koetilassa aina pois, lisätään `koetila.js` DROP-joukkoon); tehtävätyyppien laajennus 3 → 7 tarvittaessa | `kertaus/FY9-taidot.json`, `scripts/mixer.py`, `templates/koetila.js`, `scripts/test_*`, `lang/` | **jaettu, yksin** | 40.5, P0-4 | 0,6–0,9 M |
| **P1-2** Tunnisteiden sisältö (§11) | Agentti merkitsee 131 pitkää tehtävää + 28 moduulitehtävää; opettaja katsoo otoksen; ei keksittyjä metatietoja: tunniste vain, jos tehtävän omassa pisteytyksessä on vastaava kriteeri | `kertaus/FY9-taidot.json` | FY9 (sivutiedosto) | P1-1 | 0,6–0,9 M |
| **P1-3** YO-linkit (§5, §11, §15) | `kertaus/yo-linkit.json`: tutkintokerta, tehtävänumero, enimmäispisteet, moduuli(t), taitotunnisteet, linkki kokeeseen ja hyvän vastauksen piirteisiin, **vain tarkistetut**; näkyy YO-sekoittimessa omana ryhmänä ("Aiemmat yo-kokeet") ja kertauspolussa. Ei kopioida tehtäviä. §5:n piirakka mukaan vasta, kun luokittelu on tarkistettu | uusi sidetiedosto, `scripts/mixer.py`, `scripts/` (yksi uusi `check_yo_links.py`), kuva (piirakka) | **jaettu, yksin** + sisältö | P1-1, kohta 6, kysymys 3 | 0,6–1,0 M koodi + 0,8–1,2 M tarkistus |
| **P1-4** Opiskelija sensorina (§9, §12) | Aluksi **vain olemassa olevilla tyypeillä**: `choice` ("kumpi vastaus on parempi", perustelu palautteessa) ja `interpret` + rubriikki (`selfassess.js`: pisteytä annetulla ohjeella); korjaus vastauksen kirjoittamalla (`word`-kohta). 16 tehtävää: kahdeksan tyyppiä × 2, FY9-yksiköihin (kokeellisuus, mittaaminen, voimat, tasavirta…), loput `fy9-vastaustekniikka`:an. Jos tämä ei riitä, yksi pieni jaettu komponentti (`templates/inquiry.js`), omana PR:nään ensin | `fy9-vastaustekniikka` + 4–6 yksikköä (`inquiry.json`, `sovella/`), kuvat (virheellinen voimakuvio, puutteellinen kuvaaja) | FY9, 2–3 PR:ää; mahd. jaettu | P0-3 | 1,2–1,8 M (3 kieltä, katselmoinnit) |
| **P1-5** Tehtävien täydennys (§12) | Tunnista soveltuva laki -tehtävät, virheellisten/harhaanjohtavien väitteiden arviointi (4–6 tehtävää), 3–5 uutta aineistoa (laitteen käyttöohje, mittausaineisto, uutinen, video-/simulaatiolinkki). Ydintehtävä- ja tasomerkintä säilyy | yksiköiden `sovella/` | FY9, 2 PR:ää | P1-4 | 1,0–1,4 M |
| **P1-6** Diagnoosin aukkojen paikkaus (§10) | Kaksi uutta ryhmää tehtäväyhteydessä: kuvaajan tulkinta ja mallin tunnistaminen kahdeksassa aiheessa (+8 tehtävää) tai vain tunniste `testi-*`-tehtäviin P1-1:n kautta (suositus: tunniste, ei uusia tehtäviä) | `kertaus/FY9-taidot.json`; vaihtoehto `fy9-koe/inquiry.json` | FY9 | P1-2 | 0,1 M / 0,6 M |
| **P1-7** Täsmälliset linkit (§P1) | Luvun tason `skills`-linkit tarkennetaan oppituntiosioon (`#teoria`, `#esimerkit`), kun tehtävän taito on yksittäinen; tarkistetaan linkit | `tasks.json` (`links`) tai sidetiedosto | FY9 | P1-2 | 0,3–0,5 M |

### P2

| PR | Sisältö | Tiedostot | Laji | Riippuu | Token |
|---|---|---|---|---|---|
| **P2-1** Osaamisen laatu (§13) | Neljä tasoa taidolle (teksti: opettajan antama) ja kolme tilaa YO-tehtävälle (ratkaistu itsenäisesti / tarkistettu ja pisteytetty / ratkaistu uudelleen); sama avain `ruukkilabra:fy9-valmentaja` (versio + 1, vanhat tallenteet säilyvät); valmentajan suositus käyttää uutta tietoa, ei arvosanaennustetta. Opiskelusyklin kuusi vaihetta yhdelle suljetulle riville valmentajassa tai `fy9-vastaustekniikka`ssa | `templates/valmentaja.js`, `scripts/valmentaja.py`, `lang/`, `site.css`, testit | **jaettu, yksin** | P1-1, **kohta 25** (ks. 4.2) | 1,0–1,4 M |
| **P2-2** Lukusuunnitelma ja kalenteri (§14) | Kertauspolkuun kentät: muut kirjoitettavat aineet (kyllä/ei, viikoittainen aika), lepopäivä, virheiden korjausaika, harjoituskokeen sijoitus; **tulostettava kuukausikalenteri** (A4, harmaasävy, koepäivä näkyvissä, ei valmiiksi täytettyjä päiviä, iso kirjoitustila): `@media print`-näkymä samasta datasta, ei erillistä sivua | `templates/valmentaja.js`, `site.css`, `lang/` | **jaettu, yksin** | P2-1 (sama tiedosto) | 0,8–1,1 M |
| **P2-3** Harjoituskokeet (§15) | Kokeen jälkeen virheanalyysi (kysymykset: missä kohdassa, miksi, korjaus, uusi yritys) olemassa olevan koetilan lopussa; toinen 6 h:n koe (`fy9-harjoituskoe-2`, oma yksikkö, Osa I–III) vain jos opettaja haluaa | `templates/koetila.js`, `lang/`; uusi yksikkö | jaettu + FY9 | 40.5, P1-3 | 0,5 M + 2,0–2,8 M (koe) |
| **P2-4** Loppu: laadunvarmistus (§18) | Koko FY9:n regressioajo, mobiili/tulostus/kaavarenderöinti, raportti | `docs/audits/` | docs | kaikki | 0,3 M |

**Yhteensä:** P0 noin 3,2–4,5 M, P1 noin 4,7–7,5 M (sis. tarkistus 0,8–1,2 M), P2 noin 2,6–4,3 M (toinen koe 2,0–2,8 M valinnainen). Karkea alue **10–16 M**; jos
toinen koe jätetään pois, 8–13 M. Vertailu: koko 11b-sarja 2,5–3,5 M. Ehdotus: päätetään P0 ensin, P1–P2 uudelleen P0:n lopussa.

### 4.1 Katselmoinnit
- Uusi yksikkö (`fy9-vastaustekniikka`, `fy9-harjoituskoe-2`): täysi: science (Opus), pedagogy (Sonnet), visual (Sonnet) × fi, fi-easy, en; sama prosessi kuin `/lesson` ja 11c (`docs/fy9/vihjeet-review-brief.md` malliksi).
- Muuttuva yksikkö: delta (`reviews.py scope`), kolme roolia × kolme kieltä, kuten 11c.
- Jaettu muutos: koko selaintestisarja (`check_layout` 8 leveyttä, `check_a11y`, `test_home`, `test_progress`, `test_valmentaja_*`, `test_koetila`), kuvat ennen/jälkeen PR:ään, pysähdys opettajan hyväksyntään.
- Sivutiedostot (`kertaus/*.json`): `koetila.py check`, `valmentaja.py`-testit; fysiikan oikeellisuus tarkistetaan vain, jos tunniste on perustelu.

### 4.2 Yhteensovitus kohtien 40.5 ja 25 kanssa
- **40.5 (koetila)** muuttaa `templates/koetila.js`:ää, `lang/`:ia ja murupolkua. Järjestys: 40.5 → P1-1 (lisää DROP-joukkoon taitotunniste, ei muuta rakennetta) → P2-3 (virheanalyysi koetilan lopussa). Kukaan ei muuta `koetila.js`:ää samaan aikaan.
- **25 (yksilöllinen oppimispolku, pilotti FY1)**: oma luonnos (`docs/audits/2026-11-28-kohta25-luonnos.html`) sanoo, että osaamiskartan tila tulee *vain luvun lopun tarkistuksista FY9-valmentajan tilasanoin ja säännöin*, lähtötesti ei koskaan merkitse lukua heikoksi. Siksi: (a) P2-1 ei luo toista osaamiskarttaa; taidon taso on **oma, erillinen kenttä** valmentajan lokissa, joka ei muuta kartan tilasääntöjä; (b) tilasanat (`state_*`) pysyvät; (c) avain `ruukkilabra:fy9-valmentaja` on yhteinen: P2-1 ja 25:n PR 1 sopivat versionumeron ja kentät yhteen docs-muistiinpanoon ennen kuin kumpikaan koodataan; (d) 25 on jonon viimeinen, joten P2-1 menee ensin ja kirjaa kentät, joita 25 saa lukea.
- **36** (itsearvion väittämät teoiksi) ja **40.3** (kurssisivu) koskevat FY9:ää: P0-5 odottaa 40.3:a; P2-1 lukee `omaarvio.js`:n avainta muuttamatta sitä.

### 4.3 Riskit
- Uuden yksikön lisääminen muuttaa FY9:n "16 oppituntia" -lukumääriä (sivuilla, `kertaus/FY9.json`, ehkä testeissä): P0-1:ssä tarkistetaan ja päivitetään yhdellä kertaa.
- `fy9-koe` kasvaa; siksi vastaustekniikan siirto uuteen yksikköön (suositus). Vaihtoehto: kaikki `fy9-koe`:hon (halvempi, 75 min → yli 100 min).
- Tunnisteiden näkyvyys: ei saa paljastaa soveltavan tehtävän menetelmää; oletus piilossa YO-sekoittimessa, kunnes opiskelija avaa ne; aina pois koetilassa ja minikokeissa.
- Metatietojen keksiminen kielletty (§11): jokainen kenttä lähteellä tai tyhjä.

## 5. Uudet opiskelijalle näkyvät käyttöliittymätekstit ja kuvat (opettaja hyväksyy erikseen)

Kaikki alla ovat **ehdotuksia**; toimeksiannon omat sanat (taidot, tilat) on merkitty. Teksteille tarvitaan fi, fi-easy ja en (A1 kattaa käännökset
hyväksytyistä suomenkielisistä).

**Tekstit**
1. Yksikön nimi "Vastaustekniikka" ja kuvaus (P0-1, P0-3).
2. Oppiosioiden otsikot uudessa yksikössä: Laskennallinen tehtävä · Sanallinen tehtävä · Tehtäväsanat · Graafinen tehtävä · Aineistotehtävä · Kokeellinen tehtävä (§8-otsikoista); **käskyverbien rivit** osoita, vertaile, pohdi (P0-3).
3. Etusivu: mahdollinen rivi "Oma lukusuunnitelma" (P0-5); taidot ja vastaustekniikka näkyvät yksikköjen nimistä, ei omia painikkeita.
4. Taitotunnisteiden nimet (14, toimeksiannosta: Kuvaajan piirtäminen · Laskettu sarake · Linearisointi · Sovite · Kulmakerroin · Derivointi · Integrointi · Voimakuvio · Kytkentäkaavio · Tutkimuksen suunnittelu · Luotettavuuden arviointi · Fysikaalinen perusteleminen · Suureyhtälön johtaminen · Aineiston tulkinta), suodattimen otsikko "Taito", painike "Piilota taidot" / "Näytä taidot" (P1-1).
5. YO-linkkiryhmän otsikko "Aiemmat yo-kokeet", rivin muoto "kevät 2025 · tehtävä 7 · 15 p", linkkitekstit "Koe" ja "Hyvän vastauksen piirteet" (P1-3).
6. Sensoritehtävien ohjeet: "Kumpi vastaus on parempi?", "Pisteytä vastaus annetulla ohjeella", "Korjaa vastaus", "Perustele arviosi"; palautteen otsikot (P1-4).
7. Osaamistasot (toimeksiannosta): "En ole vielä harjoitellut", "Tarvitsen harjoitusta", "Osaan tuettuna", "Osaan itsenäisesti"; YO-tehtävän tilat: "Ratkaistu itsenäisesti", "Tarkistettu ja pisteytetty", "Ratkaistu uudelleen" (P2-1).
8. Opiskelusykli, kuusi riviä (toimeksiannosta): Palauta keskeiset asiat mieleen ilman materiaalia · Ratkaise tehtävä itsenäisesti · Tarkista vastaus · Arvioi vastaus pisteytysohjeen avulla · Tunnista ja korjaa virheet · Ratkaise tehtävä myöhemmin uudelleen (P2-1).
9. Lukusuunnitelman uudet kentät: "Muut kirjoitettavat aineet", "Lepopäivä", "Virheiden korjaus", "Tulosta kalenteri"; kalenterin otsikot (kuukausi, viikonpäivät, "Koepäivä") (P2-2).
10. Virheanalyysi kokeen jälkeen: kysymykset ja painike (P2-3).
11. Piirakkadiagrammin otsikko ja huomautus: "Alustava pedagoginen luokittelu, ei YTL:n virallinen tilasto" tai vastaava; moduulitunnukset ja prosentit diagrammiin (P1-3, vain tarkistuksen jälkeen).

**Kuvat**
1. Uuden yksikön kuvitus (hero) ja luku- sekä taitokuvat (`fy9-vastaustekniikka`; mahdollisesti 6 luvun kuvaa).
2. Sensoritehtävien kuvat: virheellinen voimakuvio, puutteellinen kuvaaja (akselit ilman yksikköä, pisteet yhdistetty murtoviivalla), heikko tutkimussuunnitelma (kuvio), väärä kytkentä; 6–8 kuvaa (P1-4).
3. Taitopolun kuvat: laskettu sarake (taulukko → kuvaaja), linearisointi, tangentti ja pinta-ala (P0-4).
4. Piirakkadiagrammi §5 (läpinäkyvä tausta, Ruukkilabran värit, tunnukset ja prosentit suoraan kuvassa; P1-3, ehdollinen).
5. Tulostettavan kalenterin esikatselukuva (P2-2).

## 6. Tarkistettavat tiedot (verkkotarkistus tässä istunnossa 2026-12-02)

| Asia | Tulos | Lähde / syy |
|---|---|---|
| Fysiikan kokeen tehtävien määrä ja vastausten enimmäismäärä | **Varmistettu:** 11 tehtävää, enintään 7 vastausta; vastausmäärä määritellään myös kokeen osittain | `www.ylioppilastutkinto.fi/fi/tutkinnon-toimeenpano/maaraykset-ja-ohjeet/koekohtaiset-maaraykset-ja-ohjeet/reaaliaineiden`, luettu 2026-12-02 |
| Tehtävän enimmäispisteet, kokeen enimmäispisteet | **Varmistettu:** tehtävä 15, 20 tai **30** p; koe 120 p. (FY9:n sivu mainitsee 15 ja 20: 30 p lisättävä P0-2:ssa, kun on tarkistettu, onko fysiikassa 30 p -tehtäviä) | sama sivu, kohta 2.3 |
| Merkkimäärärajoitetut tehtävät | **Varmistettu:** mahdollisia; ylityksestä pistevähennys (kohta 2.4); sensorikokous voi poiketa. Ei FY9:ssä | sama sivu, kohta 2.4 |
| Oppiainerajat ylittävät tehtävät, aineistot erillisinä tiedostoina | **Varmistettu** | sama sivu, kohta 2.1 |
| Kokeen kesto 6 h; Osa I (1 tehtävä, 20 p), Osa II (4/7, 15 p), Osa III (2/3, 20 p) | **Tarkistamatta tässä istunnossa** (määräyssivu ei kerro kestoa eikä osajakoa; `FY9_ADAPTIVE_PLAN.md` kohta 10 tarkisti ne 14.11. hyvän vastauksen piirteistä) | Hyvän vastauksen piirteiden sivut: ei saatavilla (alla) |
| Abitti 2:n ohjelmat | **Varmistettu, vastaa `tvt-abitti2`:ta:** Abicode, Abicus, Collabora Writer/Calc/Draw/Impress, Draw.io, GeoGebra Math Apps Bundle, Ketcher, Klecks, MAFY-taulukot, MAOL digitaulukot, PDF.js, TI ExamCalc; sivu päivitetty YTL:ssä 27.11.2026 | `www.ylioppilastutkinto.fi/fi/tutkinnon-toimeenpano/kokeen-tekniset-jarjestelyt/koejarjestelman-oheisohjelmat`; versionumerot muuttuvat, sivu viittaa sivuun |
| Kevään 2027 fysiikan koepäivä | **Tarkistamatta** (koepäiväsivu ei antanut fysiikan päivää luettavassa muodossa). Kalenterin koepäivä pysyy opiskelijan syöttämänä, mikä on toimeksiannon mukaista (ei koulukohtaista) | `www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/koepaivat` |
| Julkiset YO-kokeet ja hyvän vastauksen piirteet 2019–2026 | **Tarkistamatta, ei luettavissa tästä ympäristöstä.** `ylioppilastutkinto.fi/kokeet/…` (kokeen katseluversio, `grading-instructions.html`) ei yhdisty (verkkoympäristön välityspalvelin hylkää pyynnön); `www`-osoite palauttaa 404; `abitti.fi` palauttaa 403 | kokeiltu 2026-12-02 |
| Yle Abitreenit | **Osittain:** `yle.fi/abitreenit/fysiikka` aukeaa ja listaa kokeet "2026 syksy, 2026 kevät, 2025 syksy, 2025 kevät …" katseluversioineen ja hyvän vastauksen piirteineen (sivulla "Yo-koekone"); yksittäisten kokeiden tehtävälistat latautuvat selaimessa eikä niitä saatu luettua | `yle.fi/abitreenit/fysiikka` |
| §5: 160 tehtävää, 16 tutkintokertaa (2019 kevät … 2026 syksy), tehtävät 2–11, moduulijakauma FY1 4 · FY2 9 · FY3 24 · FY4 25 · FY5 27 · FY6 22 · FY7 24 · FY8 25 | **Tarkistamatta: ei julkaista.** Lukumäärä 16 × 10 = 160 on sisäisesti johdonmukainen ja tutkintokertoja on 2019 kevät–2026 syksy tasan 16, mutta jakaumaa ei voi vahvistaa ilman kokeita. YTL ryhmittelee hyvän vastauksen piirteet jaksoon "Syksy 2019 – kevät 2021" erikseen myöhemmistä, joten kokeen rakenne on ehkä vaihdellut vuosien yli: *tehtävät 2–11 kaikissa* on tarkistettava | `www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/kokeiden-arvostelu` (luettelo) |

**Voiko §5:n luokittelun tarkistaa julkisista kokeista, ja millä työmäärällä?** Kyllä, periaatteessa: jokainen koe (16 kpl) on julkinen katseluversiona ja
PDF:nä, ja hyvän vastauksen piirteet ovat jokaiselle. Luokittelu on kuitenkin *harkintaa* (monta tehtävää yhdistää moduuleja; yksi tehtävä saa yhden
moduulin), joten "tarkistus" tarkoittaa kahta eri asiaa: (a) mekaaninen: tehtävien lukumäärä ja numerot (160 = 16 × 10) ja pisteet; (b) sisällöllinen:
jokaisen tehtävän moduuli. Arvio: (a) noin 0,2–0,3 M tokenia tai tunti opettajalta; (b) 160 tehtävän luokittelu uudelleen riippumattomasti ja vertailu
opettajan alkuperäiseen: noin 0,8–1,2 M tokenia agentilla (jos kokeet saadaan luettua) **tai** 5–8 tuntia opettajalta; erimielisyyksien ratkaisu
opettajalla. Edellytys: istunnolle sallitaan YTL:n kokeiden isännät (`ylioppilastutkinto.fi`, `tiedostot.ylioppilastutkinto.fi`) ympäristön verkkoasetuksissa
(opettajan päätös). Suositus: tee (a) aina, (b) vain 40 tehtävän otoksena; jos otoksessa on yli 10 % erimielisyyksiä, tee kaikki. Kunnes tämä on tehty, **piirakkaa ei julkaista**, ja sivulle
ei kirjoiteta lukuja. YO-tehtäviä ei kopioida: linkit ja omat yhden lauseen tiivistykset.

## 7. Kysymykset opettajalle

Kullekin suositus; vastaa numerolla ("1 kyllä, 2 ei …").

1. **Oma yksikkö vai täydennys?** Vastaustekniikka omaksi oppitunniksi `fy9-vastaustekniikka` (17. oppitunti, luku 1.2), vai kaikki `fy9-koe`:hon? *Suositus: oma yksikkö; `fy9-koe` on jo 35 kB.*
2. **Etusivu:** ei uusia kortteja; taidot ja vastaustekniikka näkyvät luvun 1 oppituntien nimissä, ja "Oma lukusuunnitelma" yhtenä rivinä Valmentajan alla. Toteutus vasta 40.3:n (#948) jälkeen. *Suositus: kyllä.*
3. **§5 ja YO-linkit:** sallitaanko tarkistussession verkko `ylioppilastutkinto.fi`- ja `tiedostot.ylioppilastutkinto.fi`-isännille, ja hyväksytäänkö (a) mekaaninen tarkistus kaikille ja (b) 40 tehtävän otos? *Suositus: kyllä; piirakka julkaistaan vasta sen jälkeen, "alustava"-huomautuksella.*
4. **Taitotunnisteet sivutiedostoon** (`kertaus/FY9-taidot.json`), jolloin yksiköiden katselmoinnit eivät vanhene; oletuksena piilossa YO-sekoittimessa, aina pois koetilassa. *Suositus: kyllä.*
5. **Sensoritehtävät** ensin olemassa olevilla tehtävätyypeillä (monivalinta, tulkinta + rubriikki); uusi komponentti vain, jos ei riitä. 16 tehtävää (8 tyyppiä × 2). *Suositus: kyllä; 16 riittää ensimmäiseen kierrokseen.*
6. **Tekstit:** hyväksytäänkö osaamistasojen (4), YO-tilojen (3), opiskelusyklin (6) ja 14 taitotunnisteen nimet sellaisinaan toimeksiannosta? *Suositus: kyllä; muut kohdan 5 tekstit PR kerrallaan.*
7. **Tulostettava kalenteri:** A4, kuukausi, mustavalkoinen, isot kirjoitusruudut, koepäivä opiskelijan syöttämä; ei omaa sivua vaan tulostusnäkymä valmentajasta. *Suositus: kyllä.*
8. **Toinen 6 h:n harjoituskoe** (2,0–2,8 M) vai vain virheanalyysi nykyiseen? *Suositus: ensin virheanalyysi (P2-3); toinen koe vasta P0–P1:n jälkeen.*
9. **Kielet:** uudet yksiköt ja muutokset samassa PR:ssä fi + fi-easy + en (kuten 11c). *Suositus: kyllä, ilman erillisiä käännös-PR:iä.*
10. **Järjestys ja laajuus:** päätetäänkö vain P0 nyt (noin 3–4,5 M) ja P1–P2 sen jälkeen? *Suositus: kyllä.*
11. **Auditoinnin korjaukset** (kohta 3.10, 12 löydöstä) tehdään ennen uusia muutoksia samoihin tiedostoihin. *Suositus: kyllä; ne ovat jo koordinaattorin jonossa.*

## 8. Tämän työn rajaukset
- Ei muuta sisältöä, `lang/`-tiedostoja, skriptejä, malleja eikä `tyojono.md`:tä.
- Rakennettu sivu tarkistettiin `build.py --all`-esikatselusta (haara = `main` 89542ee0) Chromiumilla 390 px; `FY9.html` 5 022 px, `fy9-liike.html` 19 623 px, `yo-sekoitin.html` 34 846 px. Ei tarkistettu selaimessa: tulostettavuus (ei ole), kaikki en/fi-easy-sivut.
- Kaikki luvut "kohta 1" ovat `tasks.json`-tiedostoista lasketut (`scripts`-kyselyllä); `FY9_ADAPTIVE_PLAN.md`:n 14.11.:n luvut (98 tehtävää) ovat vanhentuneet (nyt 131).

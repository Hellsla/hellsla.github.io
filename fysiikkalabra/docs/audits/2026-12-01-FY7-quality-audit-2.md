# FY7 quality audit, toinen otos (vain raportti) — 2026-12-01

`/quality-audit FY7` ilman `--fix`-valintaa, TOINEN OTOS. Opettaja: "Audit + fix all courses" (2026-11-30) ja "lisää työntekijöitä" (2026-12-01). Ensimmäinen otos (PR #957, `2026-11-30-FY7-quality-audit.md`) kattoi luvut fy7-2, fy7-9 ja fy7-14 sekä Sovellan ja kokeen. Tähän PR:ään tulevat vain tämä raportti ja katselmoijien raakaraportit (`2026-12-01-FY7-quality-audit-2/`); sisältö-, `lang/`-, skripti- ja pohjatiedostoja ei muuteta. Major-korjaukset ovat PR 2:ssa.

## Otos
Kolme lukua, joita ensimmäinen otos ei kattanut: yksi kurssin kustakin kolmanneksesta (luvut 1–5, 6–10, 11–16; fy7-2 oli jo luvuissa 1–5 mutta fy7-5 on toinen luku samalta jaksolta). Kaikki kolme katselmoijaa (visual & editorial, pedagogy, science) ajettiin täytenä auditointina; nykyisiin PASS-raportteihin ei nojattu.

| kohde | sisältö (hash) | kielet ja osat |
|---|---|---|
| fy7-5 Sähkömagneettinen induktio | `04216fa6485c32d0` (tehtäväsarja `9d27715c7f4ae222`) | fi: luku ja tehtävät (tehtävien visual; science ja pedagogy lukuun) |
| fy7-8 Muuntaja ja sähköenergian siirto | `3534ea7a7a6528b4` (tehtäväsarja `9d097573ebce40fc`) | fi: luku ja tehtävät (tehtävien visual) |
| fy7-13 Valon interferenssi ja diffraktio | fi `880eb21def25b46b` · en `6d253dcac3d8c893` · fi-easy `6f578396d4a7153d` (tehtäväsarjat fi `bc53e2d35d35e80e`, en `fbca9cb4cd8dd561`, fi-easy `a952234140fa9baa`) | fi, en ja fi-easy; tehtävien visual kaikilla kolmella kielellä |

Rajaukset (katselmoijien omat): science ja pedagogy arvioivat luvun (tehtäväsarjat vain visual-katselmoija); pedagogy-paketeissa ei ollut kuvakaappauksia ("Screenshots: none yet"), joten pedagogy ei arvioinut kuvien luettavuutta eikä puhelinkäyttöä; visual-katselmoijat avasivat kaappauksista valikoiman (kuvat 390 px:llä, simulaatio 390 ja 1280 px, esimerkki, osa tehtävistä), eivät kaikkia tiloja; en- ja fi-easy-versioiden science ja pedagogy arvioivat käännöstä paketin tekstiin, eivät suomenkielisen lähteeseen. Ei otosta: luvut fy7-1, 3, 4, 6, 7, 10–12, 15, 16 sekä Sovella ja koe (ensimmäisessä otoksessa) en/fi-easy-kielillä.

## Esitarkistukset
- Avoimet PR:t (2026-12-01): FY7:llä on avoin sisältö-PR #960 (Major-korjaukset, fy7-9); se ei koske tämän otoksen lukuja, mutta PR 2 odottaa sen yhdistymistä (koordinaattorin ohje).
- Deterministiset tarkistukset: `round.py fy7-5`, `fy7-8`, `fy7-13` kaikilla kielillä: checks ok, "no review needed" (kaikki nykyiset PASSit voimassa).

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy7-5 (fi) | PASS · tehtävät PASS | PASS | PASS |
| fy7-8 (fi) | PASS · tehtävät PASS | PASS, 1 Major | PASS |
| fy7-13 (fi) | PASS · tehtävät PASS | PASS | **FAIL** (1 puuttuva ehto) |
| fy7-13 (en) | PASS · tehtävät PASS | PASS | PASS |
| fy7-13 (fi-easy) | PASS · tehtävät PASS | **PASS, 2 Major** | PASS |

Auditointi-FAIL ei poista sisältöä sivustolta eikä ole portin raportti.

**Löydökset: Critical 0 · Major 5 · Minor useita kymmeniä (ei yhdistetty katselmoijittain)** (alla Majorit täsmällisesti, Minorit tiivistettynä; kaikki tarkalleen raakaraporteissa).

## Critical
Ei yhtään.

## Major
1. **fy7-13, esimerkkitehtävä ei sano varjostimen olevan kohtisuorassa** (science fi, FAIL; luokka B, "unstated condition"). Kohde: `lesson.md` rivi 177 (Esimerkki); en ja fi-easy vastaavasti (nämä katselmoijat eivät maininneet; tarkistettava). Todiste: tehtävä ei kerro, että varjostin on kohtisuorassa säteeseen nähden, mutta vaihe 2 (rivi 187) käyttää sitä annettuna ja rakentaa tan θ = x : L sille; Mittaus ja tehtävät ilmoittavat ehdon. Korjausehdotus: "Hilasta $2{,}00\,\text{m}$:n päässä on säteeseen nähden kohtisuora varjostin, …". Katselmoija luokitteli Minor-vakavuudeksi, mutta antoi verdiktin FAIL; luetaan Majoriksi (portin FAIL).
2. **fy7-13, johdannon "ohut läpinäkyvä kalvo" on hila, mutta tekstissä sitä ei sanota** (pedagogy: fi-easy Major; fi ja en Minor). Kohde: `lesson.md` avaus/sankarikuva ja Hila-osa, `inquiry.json` herata/pohdi, kaikki kolme kieltä. Todiste: johdannon kalvo voi lukea ohueksi kalvoksi (interferenssi ohuissa kalvoissa, vrt. fy7-14); koskaan ei sanota, että kalvo on tiheä viivakuvio eli hila; "Pohdi" käskee palata siihen, mutta teoria ja mallivastaus eivät yhdistä. Korjausehdotus: yksi lause Hila-osaan ("Kalvossa on tiheä viivakuvio, joten se toimii hilana") ja tarkistus mallivastauksessa.
3. **fy7-13 fi-easy, "Valo aaltona" -kappale noin 150 sanaa ja kolme ajatusta** (pedagogy, Major readability). Kohde: `content/fi-easy/FY7/fy7-13/lesson.md` rivi 112. Korjausehdotus: jaa lauseen "Siksi myös valon pitäisi interferoida." jälkeen. (Suomi- ja en-versioiden vastaavat kappaleet tarkistettava; en/fi eivät raportoineet.)
4. **fy7-13 fi-easy, vaikeat sanat ilman selitystä ensimmäisessä käytössä** (pedagogy, Major, NOTES.md §12.3). Todiste: "suuruusluokka" (raon leveys on aallonpituuden suuruusluokkaa), "vaihe-ero", "aaltorintama", "kumoavat toisensa" (`lesson.md` rivit 120, 166–171). Korjausehdotus: "eli suunnilleen yhtä suuri kuin aallonpituus", "vaihe-ero eli ero siinä, missä kohdassa värähtelyä aallot ovat"; tarkistettava `key_concepts`.
5. **fy7-8, kolmivaihejärjestelmäkappale ylittää luvun tavoitteet** (pedagogy, Major, ei estävä). Kohde: `lesson.md` "Todellinen kantaverkko on kolmivaiheinen". Todiste: tuo pääjännitteen, tehokertoimen ja $P = \sqrt{3}UI\cos\varphi$ ilman johtoa tai edeltävää lukua; seuraava lause sanoo, että luvun laskut käyttävät $P = UI$. Korjausehdotus: lyhennä pääjännitettä koskevaksi huomautukseksi tai merkitse laajennukseksi.

### Ei löydös (selvitetty)
- fy7-13: pedagogy fi ja fi-easy huomauttivat, että slotin Täsmennys mainitsee "interferenssi ohuissa kalvoissa", eikä luvussa ole ohutkalvo-osaa. `curriculum.json`-slotit ja scope_notes: ohut kalvo on oma lukunsa (fy7-14 "Ohuen kalvon interferenssi", ensimmäisen otoksen kohde), ja science-katselmoija toteaa saman ("thin films are a separate chapter per the scope notes"). Ei korjata tässä luvussa; kohta 2 tekee kuitenkin hilasta ja kalvosta erottuvat.

## Minor (tiivistettynä)
### fy7-5
- Pedagogy: kaksi kappaletta yli 120 sanaa (`lesson.md` rivit 133 ja 157); ennen ensimmäistä Pysähdy-kohtaa teksti vihjaa vastauksen (käämin kääntäminen); Ennuste 2:n oikea vaihtoehto on pisin ja sisältää vihjeen; B:tä ei vaihdeta tutkimuksessa; Selitä-kriteeri 4 ylittää kysymyksen; lähtölipun 2. kysymys kömpelö suomea ("kääntyy tasaisesti kaartuen huippuunsa").
- Science: symboli $e$ alkeisvarauksena ($F=evB$, $eE=evB$) ja sitten indusoituneena jännitteenä ($e = vBl$) — käytä $\lvert q\rvert$ (`lesson.md` 160, `inquiry.json` 343); tiivistelmässä $e = vBl$ ei sano, että sauvan pitää olla kohtisuorassa $\overline{v}$:hen ja $\overline{B}$:hen (rivi 240); check-1 "Käämi liikkuu tasaisesti" kattaa myös pyörivän käämin (`inquiry.json` 301); `inquiry.json` 61: "magneettikenttä ei muutu" → "magneettivuo".
- Visual: yksiköt (T) ja (m²) tavallisena tekstinä magneettivuokaavan vieressä (LaTeX-sääntö; objektiivinen); "e (mV)" -tunniste tiukasti nollan alla fig-4:ssä 390 px:llä; fig-5 $F_s$ ja $F_m$ samalla punaisella; fig-2:n mittari ja nuolet pieniä 390 px:llä.
- Tehtävät (visual): L3-04:n ensimmäinen rivi laajennusikonin alla 1280 px:llä (jaettu komponentti); L3-04/05:n taulukko kapeampi kuin kortti; flux-task-kuvien akselinumerot noin 11 px 390 px:llä; L1-09:n ratkaisussa D ja E eivät toista kaavaa kuten A ja B.
### fy7-8
- Pedagogy: Ennuste 1 (muuntaja tasajännitteellä) jää ilman kokeilua; kertaus kysyy 325 V:n tehollisen arvon eikä induktion ideaa; Pysähdy toistaa Ennuste 1:n heti vastauksen jälkeen; "Jännite lasketaan vaiheittain" noin 130 sanaa ja neljä asiaa.
- Science: valokuvan kuvateksti "$P = RI^2$" — P on muualla siirretty teho, pitäisi olla $P_\text{h}$ (`lesson.md` 170); `ennuste-dc`:ssä "Teoriatiivistelmän" (vaihe on nimeltään Teoria); Kaava-osassa $U_1I_1 = U_2I_2$ -ehto (resistiivinen kuorma) toistettavissa; `siirto`-virhe 2.4:n palaute vaikeaselkoinen; **`glossary.json` `siirtohäviö` ja `häviö` sanovat "lämmöksi"** (rikkoo P1:n; jaettu tiedosto, ei kuulu tähän PR:ään — kirjataan koordinaattorille).
- Visual: muuntajakuvan virrat liikemäärän violetilla (projektissa varattu liikemäärälle), nuolenpäät pieniä 390 px:llä; simulaation johdanto suljettujen laatikoiden jälkeen (jaettu komponentti); häviökuvaajan $0{,}75\,\%$-tunniste lähellä akselinuolta; sankarikuvan johdot epäsiistit; $20\,\text{kV}$ kahdessa roolissa verkkokuvassa; tehtävien ratkaisuissa 2300 ja 20 000 ryhmitelty eri tavoin; 8-22:n Sijoitus c) -ketju alkaa paljaalla "=":lla (ensimmäinen rivi ei nimeä suuretta); 8-13:ssa "V/kierros" välillä pinottu murtoluku, välillä yhdellä rivillä; taso 3 -ratkaisun Kaava-lohko pitkä keskitetty pino.
### fy7-13 (fi, en, fi-easy)
- Science fi: valkoisen valon kuvassa (`lesson.md` 94) toisen kertaluvun oranssi–punainen pää puuttuu limittymäalueelta; intensiteettikuva (50) molemmat käyrät normeerattu 1:een, 8 raon huiput näyttävät yhtä kirkkailta kuin kahden raon (lisää "kumpikin käyrä suhteessa omaan suurimpaan arvoonsa"); rivi 17 "kahdella raolla" vaatii saman aaltorintaman; `setup`-kuvassa 532 nm:n vihreä laser piirretty vaaleanpunaisena; simulaation lukema "$2\lambda > d$" myös kun $2\lambda = d$ (pitäisi $\ge$).
- Science en: `geometry`-kuvan alt-teksti nimeää alemman säteen, mutta $\Delta s$ on merkitty ylemmälle; rengaskuvan kuvateksti epämääräinen ("laser light is coherent"); rako-ehdosta puuttuu "tai pienempi" (rivi 122).
- Science fi-easy: lähtölipun 250 viivaa/mm antaa 4,0 µm (kaksi numeroa) kun luku käsittelee 300 viivaa/mm kolmella numerolla — pitäisi 4,00 µm; rivi 120 "kapeampi rako → leveämpi keskialue" ilman omaa ehtoa.
- Pedagogy: rengaskuva (`laser-interference.webp`) kahden raon tekstin alla ja kuvateksti ei sano, mikä sen tuottaa; kokeet 1–2 lähinnä vahvistavat kaavan (kumottavat ennusteet kuitenkin kumoutuvat); `mittaus` ei ole valinnainen, työmäärä ylärajalla; Koe 1 tarkistaa vain simulaation oman aritmetiikan; lähtölipun Q1 pelkkää laskua (fi-easy); `pysahdy`-tarkistukset heti vastauksen jälkeen (en); mittauksen epävarmuusarvio ei saa palautetta (en); rakoleveyden väite jää tutkimatta (en).
- Visual: valkoisen valon kuvassa "k = 2"/"k = 3" lähes koskettavat (fi, en) ja päällekkäiset spektrit selittämättä (fi-easy); kuva 6:n $d$-tunnisteen valkoinen tausta leikkaa nuolen (fi, en), "kohti varjostinta" -tunniste irrallaan ja liian suuri (fi, fi-easy); simulaation kolme liukusäätimen otsikkoa eri korkeudella 1280 px:llä (fi, en); esimerkin vaiheiden 5 $\theta$-rivi ja $\lambda$-ketju ilman väliä; intensiteettikuva leikkautuu oikeasta reunasta (fi-easy); 30°:n asteikkomerkit puuttuvat 390 px:llä (fi-easy); Youngin kuvan kaavateksti kaukana pisteestä P (fi-easy); terminologia "grating spacing" vs. "grating constant" tehtävien ratkaisuissa (en); tehtävän 13-14 taulukko 390 px:llä ~110 px leveä, otsikko 5 riviä (en); 13-19:n kuvakortissa tyhjä kaista viivaimen alla (fi); tehtävien datataulukoissa desimaalipiste (6.3, 0.65) pilkun sijaan — tarkistettava taulukkorenderöijä (fi; shared); 13-16:ssa ei asetelmakuvaa, 13-9:n vihje toistaa "taulukko" (fi-easy); kysymys L3-01 on päättelyä, mutta vain luku tarkistetaan (fi).
### Toistuvaa kaikkialla (jaetut komponentit, ei per luku)
- Laajennusikoni peittää tehtäväkortin ensimmäisen rivin (L3-04 1280 px, 8-12, 8-17, 13-xx 390 px): jaettu `site.css`/komponentti; opettajalle.
- Simulaation johdanto suljettujen laatikoiden jälkeen (fy7-8): jaettu komponentti.

## Pisteet (1–5, vain missä katselmoija antoi)
| kohde | pedagogy 2·3·4·5·6 | science 1 · 6 | visual: kuvat · typografia · suomi · saavutettavuus |
|---|---|---|---|
| fy7-5 fi | 4·4·4·4·4 | 5 · 5 | luku 4·4·4·4; tehtävät 4·5·4·4 |
| fy7-8 fi | 4·4·4·5·4 | 5 · 5 | luku 4·5·4·4; tehtävät 4·4·4·4 |
| fy7-13 fi | dim 2: 4, 3: 4, 4: 4, 5: 4, 6: 4 | 4 · 5 | luku 4·4·4·4; tehtävät 4·5·5·4 |
| fy7-13 en | 4·4·4·4·3 (perusteet raportissa) | 5 · 5 | luku ja tehtävät 4·4·4·4 |
| fy7-13 fi-easy | 4·4·5·3·3 | 5 · 5 | luku ja tehtävät 4·5·4·4 |

(Pedagogyn dimensioiden nimet vaihtelivat paketin mukaan; täsmälliset perustelut ovat raakaraporteissa. Dimensioita 7–10 pisteytti vain visual-katselmoija edellä.)

## Mikä piti
Kaikki luvut laskettiin katselmoijien omilla skripteillä uudelleen: fy7-5 (kaikki luvut), fy7-8 (37 lukua), fy7-13 (45 lukua jokaisella kielellä): ei yhtään väärää lukua. Piirrokset (graafit, `pattern`, `setup`, `white`) ovat mittakaavassa; simulaatiot toteuttavat luvun mallin ja `simState` antaa mitatut arvot kokeiden asetuksilla; jokaisessa ennustuksessa ja tarkistuksessa on yksi oikea vaihtoehto ja jokaisen väärän vaihtoehdon palaute on oikein. Muuntajan, induktion ja interferenssin fysiikka on kurssin rajauksen sisällä.

## Kolme arvokkainta korjausta
1. fy7-13: lisää varjostimen kohtisuoruus esimerkkitehtävään (science-FAIL) ja yksi lause "kalvo on hila" Hila-osaan, kaikilla kielillä (Major 1 ja 2).
2. fy7-13 fi-easy: jaa "Valo aaltona" -kappale ja selitä vaikeat sanat ensimmäisessä käytössä (Major 3 ja 4).
3. fy7-8: lyhennä kolmivaiheosio tai merkitse laajennukseksi (Major 5) — ja kirjaa koordinaattorille `glossary.json`:n "lämmöksi" (jaettu, ei tässä).

## Menetelmänote
`review_packet.py` palauttaa mode none ajantasaisille raporteille, joten täydet paketit tehtiin ensimmäisen otoksen tavoin pakottamalla scope täyteen kertakäyttöskriptillä (ei commitoitu) ja ohjaamalla raportit `audit-<rooli>.md`-tiedostoihin (science ja pedagogy: `review_packet.py --audit`-logiikka; visual: lesson ja tehtäväsarja erikseen). Raakaraportit ovat kansiossa `2026-12-01-FY7-quality-audit-2/` nimillä `audit-<rooli>-<kieli>-<luku>[-exercises].md`. Kulutus: 18 katselmoija-ajoa, katselmoijien omien kontekstien summa noin 1,65 M (visual 7 ajoa + 3 kielen tehtäväsarjaa sisältyen, pedagogy 5 ja science 5; ei jaettu kohteittain). Pedagogy-ajoille ei ollut kaappauksia paketissa, joten ne eivät arvioineet kuvia tai puhelinkäyttöä; visual-ajot kattavat ne.

## Tilanne ja seuraava vaihe
Vaihe 2 (PR 2) korjaa Major 1–5 sekä objektiiviset Minorit (LaTeX-yksiköt fy7-5:ssä, $e$/$\lvert q\rvert$, P_h-kuvateksti, 4,00 µm, kuvatekstit), kun #960 on yhdistetty. Jaetut asiat (`glossary.json`, laajennusikoni, taulukon desimaalipiste, simulaation johdanto) ja uudet tai muutetut piirrokset (valkoisen valon kuvan oranssi–punainen, vihreä laser, normalisointi, muuntajakuvan väri) jäävät "Opettajalle palattuaan" -listaan.

VERDICT: PASS

Toinen kierros, kohteena korjattu `ehdotukset.md` (12 pohjaa). PASS koskee ehdotusta, ei julkaistavia tekstejä: valmiit pohjat katselmoidaan erikseen.

## Pakko korjata

Ei mitään.

Ensimmäisen kierroksen yhdeksän pakollista on korjattu:

1. Kidevesipalaute: "yhtä moolia kohti".
2. Kideveden kerroin on $x$.
3. Pohja 11: järkevyys verrataan arvoon $cM$.
4. Pohja 1: A 4–146, B 7–238.
5. Pohja 7: alueen alaraja on $1{,}00\cdot10^{23}$, ja esimerkit ovat alueella.
6. KNO$_3$: enintään 1,905 mol/l.
7. Pohjat 8 ja 9: massat kolmella numerolla, joten tehtäviä syntyy.
8. Massaprosentti sanoin.
9. Suureyhtälöt ja yksiköt ovat näkyvissä.

## Suositus

- **Pohja 8, esimerkki 2:** ainemäärärivi päättyy ilman tulosta, ja $0{,}07506\,\text{mol}$ ilmestyy vasta seuraavalle riville. Lisää rivin loppuun $\approx 0{,}07506\,\text{mol}$.
- **Pohja 4, Periaate:** "Pääryhmän atomi luovuttaa tai vastaanottaa" → "luovuttaa tai vastaanottaa usein", kuten luvussa ke1-4. Jalokaasut ja esimerkiksi hiili eivät tyypillisesti tee niin. Pohjan omille alkuaineille lause pitää paikkansa.
- **Pohja 7, Järkevyys:** "alle $6\cdot10^{23}$" → "alle $6{,}022\cdot10^{23}$". Nykyinen raja ei päde, kun $n$ on noin 0,997–1 mol (arvot on rajattu pois).
- **Pohja 12:** luku ke1-6 sanoo "enintään $1$", pohjan järkevyys ja palaute "alle 1". Käytä luvun muotoa.
- **Pohja 10A:** "enintään 1,9 mol/l" → "enintään noin 1,9 mol/l" (tarkasti 1,905).
- **Tarkistustaulukko:** "Kaikki arvoyhdistelmät" ja "karkea hila" ovat ristiriidassa. Tiheällä hilalla ääriarvot ovat hieman laajemmat: 6A 5,495; 6B 450,4; 7B 9,963; 8A 1,398; 8B 25,18; 9A 5,66–20; 9B 176; 10A 1,905; 10B 4,50. Kerro, että taulukon luvut ovat karkean hilan arvoja, tai päivitä ne.
- **Pohja 9B:** yli 100 g:n vastaus kahdella numerolla on monitulkintainen, ja generaattori pudottaa osan riveistä (noin 3 %). Ei vaadi muutosta.
- **Turvallisuus:** NaOH on syövyttävää, ja pohja 11 ("Liuosta valmistetaan") kuulostaa yhä työohjeelta. Kirjoita se selvästi laskuna tai vaihda aine. Jos tekstiin lisätään turvallisuusohje, se vaatii opettajan luvan.

## Tarkistettu

- Oma skripti omilla kaavoilla: pohjien 5–12 esimerkkien vastaukset ja moolimassat täsmäävät.
- Pohjien 6–12 arvoalueet tiheämmällä hilalla kuin `laske.py`:ssä, myös pyöristetyillä vastauksilla: mikään taulukoitu virhearvo ei ole 5 %:n sisällä vastauksesta. Pohjat 1–3 ja 5 käsin ja `laske.py`:n taulukosta.
- `laske.py` tuottaa täsmälleen nykyisen `ehdotukset.md`:n.
- Isotoopit, kuorijaot $Z$ = 3–20, ionien varaukset ja elektronimäärät, yhdisteiden ja hydraattien kaavat ja nimet, monivalinnan yksikäsitteisyys.
- Palautteet vastaavat virhearvojaan.
- Merkitsevät numerot, yksiköt, pieni l, moolimassat pyöristämättä ja kertoimet näkyvissä.
- Laajuus: kaikki 12 taitoa opetetaan nimetyissä luvuissa. LOPS: "jaksollinen järjestelmä ja atomin rakenne elektronikuorimallin avulla", "puhtaat aineet, seokset ja erotusmenetelmät", "ainemäärä ja konsentraatio". Laimennuksen siirto ideoihin on oikein: ke1-8:n `meta.json` sijoittaa laimennuslaskut KE3:een.

## Ei tarkistettu

- Taulukkokirjan (MAOL) arvot N, Mg, K ja Ba: opettaja vertaa (README, kohta 5).
- Kaliumnitraatin liukoisuus taulukosta. Muistitieto on noin 2,7 mol/l (20 °C), joten marginaali on selvä.
- `ideat.md` (ehdotuksen ulkopuolella), lopulliset ratkaisutekstit, käännökset ja ulkoasu.

---

# Muutosten tarkistus (nykyinen versio)

VERDICT: FAIL (yksi rajattu korjaus pohjaan 7; muut muutokset ovat oikein). Tämä korvaa yllä olevan PASSin, joka koski edellistä versiota.

## Pakko korjata

1. **Pohja 7 A, syöttöohje (A, arviointi).** Teksti nyt: "Kirjoita vastaus muodossa 2,71e23, missä e23 tarkoittaa $\cdot 10^{23}$."
   - Esimerkin 1 oikea vastaus on juuri $2{,}71\cdot10^{23}$, joten tehtävä paljastaa vastauksensa. Ohje tulee jokaiseen A-tehtävään, ja ±2 %:n rajalla 2,71e23 kelpaa oikeaksi aina, kun $n$ on noin 0,442–0,459 mol.
   - Korjaus: esimerkkiluku vastausalueen ($6{,}02\cdot10^{22}$–$5{,}72\cdot10^{24}$) ulkopuolelta, esimerkiksi: "Kirjoita kymmenpotenssi e-kirjaimella: esimerkiksi $4{,}50\cdot10^{20}$ kirjoitetaan 4,50e20." Sama muutos Vastaus-kohtaan, esimerkkeihin 1 ja 2 ja `laske.py`:hyn. Uusi muoto ei myöskään vihjaa, että eksponentti olisi aina 23.

## Suositus

- **Pohja 3:** $\ce{Ca^2+}$:n elektronien määrä (18) on laskettu luvun ke1-3 esimerkissä. Sen voi jättää pois tai pitää kertauksena.

## Tarkistettu

- **Pohja 3:** kaikki 14 ionia ja niiden elektronimäärät (2–28) ovat oikein. Virhearvot poikkeavat vastauksesta vähintään 5,6 %. $\ce{Br-}$ (2,8 %) ja $\ce{Ba^2+}$ (3,7 %) on perusteltu oikein pois. Siirtymämetallien ioni annetaan tehtävässä, joten opiskelija tarvitsee vain luvun ke1-3 kaavan $q = Z - N_\mathrm{e}$.
- **Pohja 8:** $18{,}5/246{,}482 \approx 0{,}07506$ mol ja vastaus 9,47 g ovat oikein. "Kidevettä sisältävä" on luvun ke1-7 ilmaus.
- **Pohjat 4, 6, 10, 11 ja 12:** sanamuutokset ovat oikein, myös pohjan 6 B:n uusi järkevyyslause. Pohjan 7 järkevyysraja on korjattu.
- Tarkistustaulukon selitys on korjattu, ja `laske.py` tuottaa täsmälleen nykyisen `ehdotukset.md`:n.
- README: näppäimistömuutos on kirjattu, eikä kemian väitteissä ole virheitä.

---

# Toinen muutosten tarkistus (nykyinen versio)

VERDICT: PASS. Tämä korvaa yllä olevan FAILin. PASS koskee ehdotusta, ei julkaistavia tekstejä.

## Pakko korjata

Ei mitään. Pohjan 7 A syöttöohje on korjattu: $4{,}50\cdot10^{20}$ = 4,50e20 on oikein ja vastausalueen ($6{,}02\cdot10^{22}$–$5{,}72\cdot10^{24}$) ulkopuolella, joten ohje ei paljasta vastausta. Sama muoto on Vastaus-kohdassa, esimerkeissä 1 ja 2, README:ssä ja `laske.py`:ssä.

## Tarkistettu

- Pohja 3: $\ce{Ca^2+}$ on poistettu luettelosta ja laskennasta. Jäljellä on 13 ionia, ja vastausalue 2–28 pätee yhä.
- Muita muutoksia `ehdotukset.md`:ssä ei ole edelliseen tarkistukseen verrattuna, ja `laske.py` tuottaa sen täsmälleen.
- "Ei tarkistettu" -kohdat ovat ennallaan (MAOL-arvot, kaliumnitraatin liukoisuus taulukosta, lopulliset tekstit).

# FY1 ja FY2: englannin ja selkosuomen asiavirheet suomeen verrattuna (2026-12-23)

Verrattiin FY1:n ja FY2:n lukujen, tehtävien, ratkaisujen, tutkimusten, Sovella-tehtävien ja esimerkkikokeen `en`- ja `fi-easy`-tekstejä hyväksyttyyn suomeen. Kirjattiin vain kohdat, joissa käännös sanoo eri asian (luku, yksikkö, symboli, suunta, ehto, puuttuva tai ylimääräinen virke) tai joissa on selvä kielivirhe. Tyylimuutoksia ei kirjattu. **Sisältöä ei muutettu**: korjaukset viedään vasta koordinaattorin vuorolla, koska kurssien PR:t ovat kesken.

## Pohja

| Kurssi | Haara | Commit |
|---|---|---|
| FY1 | `claude/kurssijuna-1` | `5a977927` |
| FY2 | `claude/5d-clipped-fy2` | `88b5a701` |

Rivinumerot viittaavat näihin committeihin. Polut ovat muotoa `fysiikkalabra/content/<kieli>/<kurssi>/<sivu>`. Jos haara on muuttunut, etsi kohta NYT-tekstillä.

Ei kuulunut vertailuun: simulaatioiden käyttöliittymätekstit (`lang/`), rutiiniharjoitukset ja korttipakat. Sivuja ei renderöity.

## Löydösten määrä

| Kurssi | en | fi-easy | yhteensä |
|---|---|---|---|
| FY1 | 23 | 20 | 43 |
| FY2 | 30 | 26 | 56 |
| yhteensä | 53 | 46 | 99 |

Yksi kohta on yksi löydös; jotkin kattavat saman virheen usealla rivillä.

## Tärkeimmät

1. FY2 fy2-7 `en` `exercises.json`:409: 1 kWh sanotaan **tehoksi** ("is the power 1 kW for one hour").
2. FY2 fy2-8 `fi-easy` `exercises.json`:281 ja :351: lisätty selitys rajaa **elinkaaripäästöstä** pois rakentamisen ja/tai purkamisen.
3. FY2 fy2-5 `fi-easy` `exercises.json`:180: lisätty **väärä määritelmä** teholliselle lämpöarvolle (lämmitykseen saatu energia).
4. FY1 fy1-5 `en` (ja `fi-easy` :55): (t, s)-suoran kulmakerroin on "speed", vaikka se on etumerkillinen **velocity**.
5. FY1 fy1-1 `fi-easy` `lesson.md`:19: **Planckin pituudesta** väitetään muuta kuin suomessa.

## FY1 fy1-1

### `fy1-1/exercises/exercises.json`:133 [fi-easy]

- SUOMI (rivi 133): `Kuinka moninkertainen on Auringon halkaisija Maan halkaisijaan verrattuna?` (fi rivi 133)
- NYT: `Montako kertaa Auringon halkaisija on Maan halkaisija?`
- UUSI: `Montako kertaa Auringon halkaisija on suurempi kuin Maan halkaisija?`
- SYY: rikkinäinen lause.

### `fy1-1/exercises/exercises.json`:392 [fi-easy]

- SUOMI (rivi 392): `luotaimen etäisyys Maasta poikkeaa sen etäisyydestä Auringosta enintään noin $1\,\text{AU}$.` (fi rivi 392)
- NYT: `Siksi luotaimen etäisyys Maasta voi poiketa sen etäisyydestä Auringosta noin $1\,\text{AU}$.`
- UUSI: `Siksi luotaimen etäisyys Maasta voi poiketa sen etäisyydestä Auringosta enintään noin $1\,\text{AU}$.`
- SYY: puuttuva rajaus "enintään".

### `fy1-1/exercises/solutions.md`:228 [en]

- SUOMI (rivi 214): `**Kysytty:** Maan etäisyys Auringosta $d_\text{A}$` (fi rivi 214; A = Aurinko)
- NYT: `**Find:** the distance of the Earth from the Sun $d_\text{A}$`
- UUSI: `**Find:** the distance of the Earth from the Sun $d_\text{S}$` (sama myös rivin 230 kaavassa: d_\text{S})
- SYY: suomenkielinen alaindeksi A jäänyt; muualla en-tekstissä Aurinko = S.

### `fy1-1/exercises/solutions.md`:236 [en]

- SUOMI (rivi 220): `Auringon keskimääräinen säde $r_\text{A} = 695\,700\,\text{km}$ ja Maan säde päiväntasaajalla $r_\text{M} = 6\,378\,\text{km}$` (fi rivi 220)
- NYT: `the Sun's mean radius $r_\text{A} = 695\,700\,\text{km}$ and the Earth's radius at the equator $r_\text{M} = 6\,378\,\text{km}$`
- UUSI: `the Sun's mean radius $r_\text{S} = 695\,700\,\text{km}$ and the Earth's radius at the equator $r_\text{E} = 6\,378\,\text{km}$` (samoin rivit 239 ja 241: d_S, d_E, r_S, r_E)
- SYY: kääntämättömät alaindeksit; en-tekstissä M voi tarkoittaa Kuuta (Moon), vaikka tässä se on Maa.

### `fy1-1/exercises/solutions.md`:254 [en]

- SUOMI (rivi 238): `Tulos sopii siihen, että hius on lähes silmin nähtävän ohut ja atomi on noin $7\cdot10^{5}$ kertaa pienempi kuin hius` (fi rivi 238)
- NYT: `The result fits: a hair is barely thin enough to see and an atom is about $7\cdot10^{5}$ times smaller than a hair`
- UUSI: `The result fits: a hair is barely thick enough to see and an atom is about $7\cdot10^{5}$ times smaller than a hair`
- SYY: väärä suunta: "barely thin enough to see" väittää, että hius näkyy juuri ja juuri ohuutensa ansiosta.

### `fy1-1/exercises/solutions.md`:207 [fi-easy]

- SUOMI (rivi 207): `Ero, noin $0{,}6\,\text{AU}$, jää alle noin $1\,\text{AU}$:n` (fi rivi 207)
- NYT: `Se on alle noin $1\,\text{AU}$, jonka verran nämä etäisyydet voivat erota`
- UUSI: `Se on alle noin $1\,\text{AU}$:n, jonka verran nämä etäisyydet voivat erota`
- SYY: taivutusvirhe (alle + genetiivi).

### `fy1-1/exercises/solutions.md`:226 [fi-easy]

- SUOMI (rivi 226): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.` (fi rivi 226)
- NYT: `Vastaus hyväksytään, kun se on enintään noin $\pm 4\,\%$ oikeasta arvosta.`
- UUSI: `Vastaus hyväksytään, kun se poikkeaa oikeasta arvosta enintään noin $4\,\%$.`
- SYY: väärä ehto: nyt sanotaan, että vastaus saa olla enintään 4 % oikeasta arvosta.

### `fy1-1/inquiry.json`:97 [en]

- SUOMI (rivi 97): `Neljä suuruusluokkaa on vasta Neptunuksen radan ja lähimmän tähden etäisyyden luokkaa` (fi rivi 97; tarkoittaa näiden kahden koon eroa)
- NYT: `Four orders of magnitude is only the order of the distance between the orbit of Neptune and the nearest star`
- UUSI: `Four orders of magnitude is only about the difference between the size of Neptune's orbit and the distance to the nearest star`
- SYY: väärä suure: lause tarkoittaa nyt Neptunuksen radan ja tähden välimatkaa, ei suuruusluokkien eroa.

### `fy1-1/inquiry.json`:541 [en]

- SUOMI (rivi 541): `Jos Linnunrata täyttää kuvan, atomin koko olisi murto-osa pikselistä, ja päinvastoin.` (fi rivi 541)
- NYT: `If the Milky Way fills the picture, the size of the atom would be a fraction of a pixel, and the other way round.`
- UUSI: `If the Milky Way filled the picture, the atom would be a fraction of a pixel in size, and the other way round.`
- SYY: kielioppivirhe (aikamuodot ehtolauseessa).

### `fy1-1/lesson.md`:19 [fi-easy]

- SUOMI (rivi 19): `**Planckin pituus**, noin $1{,}6\cdot10^{-35}\,\text{m}$, on mittakaava, jolla kvanttigravitaation vaikutusten odotetaan tulevan merkittäviksi.` (fi rivi 19)
- NYT: `Tätä pienempää kokoa ei voi tutkia nykyisillä malleilla ja mittauksilla.`
- UUSI: `Näin pienessä koossa kvanttigravitaation vaikutusten odotetaan tulevan merkittäviksi. Kvanttigravitaatio tarkoittaa painovoiman kvanttiteoriaa, jota ei vielä ole valmiina.`
- SYY: väite on eri kuin suomessa; lisäksi antaa ymmärtää, että kaikkia Planckin pituutta suurempia kokoja voi jo mitata.

### `fy1-1/lesson.md`:201 [fi-easy]

- SUOMI (rivi 201): `Sen raja, heliopaussi, on noin $120\,\text{AU}$:n päässä Auringosta` (fi rivi 201)
- NYT: `Etäisyys ilmoitetaan astronomisena yksikkönä (AU).`
- UUSI: `Etäisyys ilmoitetaan astronomisina yksikköinä (AU).`
- SYY: kielivirhe; nykyinen muoto sanoo, että etäisyys on yksikkö.

### `fy1-1/lesson.md`:268 [fi-easy]

- SUOMI (rivi 268): `galakseja, joista osa on venyneitä kaaria. Muutamassa kirkkaassa tähdessä on terävät säteet.` (fi rivi 268, kuvan alt-teksti)
- NYT: `Ne ovat punaisia ja valkoisia galakseja.`
- UUSI: `Monet niistä ovat punertavia ja valkoisia galakseja. Muutama kirkas piste on tähti.`
- SYY: puuttuva sisältö; nyt kaikkien pisteiden sanotaan olevan galakseja, vaikka kuvassa on myös tähtiä.

## FY1 fy1-2

### `fy1-2/exercises/solutions.md`:170 [en]

- SUOMI (rivi 162): `**Itsearviointi b):** Vastauksessani` (fi rivi 162)
- NYT: `**Self-assessment:** In my answer I`
- UUSI: `**Self-assessment b):** In my answer I`
- SYY: osamerkintä b) puuttuu; itsearviointi koskee vain kohtaa b) (vähäinen).

### `fy1-2/exercises/solutions.md`:189 [en]

- SUOMI (rivi 181): `**Itsearviointi b):** Vastauksessani` (fi rivi 181)
- NYT: `**Self-assessment:** In my answer I`
- UUSI: `**Self-assessment b):** In my answer I`
- SYY: osamerkintä b) puuttuu; itsearviointi koskee vain kohtaa b) (vähäinen).

## FY1 fy1-3

### `fy1-3/exercises/solutions.md`:218 [fi-easy]

- SUOMI (rivi 217): `välit osuisivat päällekkäin, vaikka tulokset eroaisivat vielä $0{,}08\,\text{g/cm}^3$.` (fi rivi 217)
- NYT: `välit osuisivat päällekkäin, vaikka tulokset eroavat vielä $0{,}08\,\text{g/cm}^3$.`
- UUSI: `välit osuisivat päällekkäin, vaikka tulokset eroaisivat vielä $0{,}08\,\text{g/cm}^3$.`
- SYY: tapaus on kuviteltu (B = 2,66); indikatiivi väittää eron todelliseksi (oikea ero on 0,14) ja on moodivirhe.

## FY1 fy1-4

### `fy1-4/exercises/exercises.json`:301 [en]

- SUOMI (rivi 301): `Kahdesta tasalaatuisesta metallista, A:sta ja B:stä, valmistettiin kummastakin useita eritilavuuksisia kappaleita, ja jokaisen kappaleen massa punnittiin.` (fi rivi 301)
- NYT: `From each of two uniform metals, A and B, objects of different volumes made of the same material were produced, and the mass of each was weighed.`
- UUSI: `Several objects of different volumes were made from each of two uniform metals, A and B, and each object was weighed.`
- SYY: "made of the same material" on ylimääräinen ja ristiriidassa kahden eri metallin kanssa (voi lukea, että A- ja B-kappaleet ovat samaa ainetta); "useita" puuttuu; "the mass ... was weighed" on kielivirhe.

### `fy1-4/lesson.md`:236 [fi-easy]

- SUOMI (rivi 236): `Mittaukset tukevat mallia vain mitatulla alueella, joten arvon arvioiminen mitattujen pisteiden väliltä (interpolointi) on perusteltua.` (fi rivi 236)
- NYT: `Mittaukset tukevat mallia vain mitatulla alueella. Sen ulkopuolelta mittaukset eivät kerro mitään. Mitattujen pisteiden väliltä voi arvioida arvoja mallin avulla.`
- UUSI: `Mittaukset tukevat mallia vain mitatulla alueella. Mitattujen pisteiden väliltä voi arvioida arvoja mallin avulla.`
- SYY: ylimääräinen virke, jota suomessa ei ole; "eivät kerro mitään" on jyrkempi väite ja ristiriidassa seuraavan kappaleen kanssa (ekstrapolointi antaa arvion). EPÄVARMA.

## FY1 fy1-5

### `fy1-5/exercises/solutions.md`:30 [en]

- SUOMI (rivi 30): `Kuvaajassa $10\,\text{s}$ vie $25\,\text{m}$` (fi, ratkaisu fy1-5-L1-03)
- NYT: `In the graph $10\,\text{s}$ takes $25\,\text{m}$`
- UUSI: `In the graph, $10\,\text{s}$ corresponds to $25\,\text{m}$`
- SYY: virheellinen englanti (aika ei "takes" matkaa).

### `fy1-5/exercises/solutions.md`:213 [en]

- SUOMI (rivi 207): `$(t, s)$-kuvaajan korkeus on paikka ja kulmakerroin $\Delta s : \Delta t$ on nopeus.` (fi, ratkaisu fy1-5-L2-08)
- NYT: `The height of a $(t, s)$ graph is the position, and the slope $\Delta s : \Delta t$ is the speed.`
- UUSI: `The height of a $(t, s)$ graph is the position, and the slope $\Delta s : \Delta t$ is the velocity.`
- SYY: samassa kohdassa sanotaan "the speed, the magnitude of the velocity" ja "the slope, that is the velocity, is negative".

### `fy1-5/exercises/solutions.md`:227 [fi-easy]

- SUOMI (rivi 227): `Suuruusluokan arvioimiseen riittää oikea kymmenpotenssi.` (fi, ratkaisu fy1-5-L2-09)
- NYT: `Suuruusluokan arvioon riittää oikea kymmenen potenssi.`
- UUSI: `Suuruusluokan arvioon riittää oikea kymmenpotenssi.`
- SYY: kirjoitusvirhe (yhdyssana).

### `fy1-5/inquiry.json`:250 [en]

- SUOMI (rivi 250): `Piirrä pisteet $(t, s)$-koordinaatistoon` (fi rivi 250)
- NYT: `Plot the points in an $(t, s)$ coordinate system`
- UUSI: `Plot the points in a $(t, s)$ coordinate system`
- SYY: artikkelivirhe.

### `fy1-5/lesson.md`:52 [en]

- SUOMI (rivi 52): `$v$ nopeus ($\text{m/s}$)` (fi rivi 52)
- NYT: `$v$ the speed ($\text{m/s}$)`
- UUSI: `$v$ the velocity ($\text{m/s}$)`
- SYY: kaavan $v$ voi olla negatiivinen ("When $v > 0$ ...", ja samassa kappaleessa "the velocity is positive").

### `fy1-5/lesson.md`:55 [en]

- SUOMI (rivi 55): `$(t, s)$-kuvaaja on suora, ja suoran kulmakerroin on nopeus:` (fi rivi 55)
- NYT: `The $(t, s)$ graph is a straight line, and the slope of the line is the speed:`
- UUSI: `The $(t, s)$ graph is a straight line, and the slope of the line is the velocity:`
- SYY: kulmakerroin voi olla negatiivinen (nopeus, velocity); speed on itseisarvo. Ristiriita rivien 39 ja 59 kanssa ("velocity with its sign. The speed is its absolute value").

### `fy1-5/lesson.md`:184 [en]

- SUOMI (rivi 184): `Sen kulmakerroin $\Delta s : \Delta t$ on nopeus` (fi rivi 184)
- NYT: `Its slope $\Delta s : \Delta t$ is the speed`
- UUSI: `Its slope $\Delta s : \Delta t$ is the velocity`
- SYY: sama virhe tiivistelmässä; etumerkillinen suure ei ole speed.

### `fy1-5/lesson.md`:55 [fi-easy]

- SUOMI (rivi 55): `$(t, s)$-kuvaaja on suora, ja suoran kulmakerroin on nopeus:` (fi rivi 55)
- NYT: `$(t, s)$-kuvaaja on suora. Suoran kulmakerroin on nopeus. Tasaisessa liikkeessä keskivauhti on nopeuden suuruus:`
- UUSI: `$(t, s)$-kuvaaja on suora. Tasaisessa liikkeessä keskivauhti on nopeuden suuruus. Suoran kulmakerroin on nopeus:`
- SYY: lisätty virke päättyy kaksoispisteeseen ja johtaa kaavaan $v = \Delta s / \Delta t$, joten kaava näyttäisi antavan nopeuden suuruuden, vaikka se antaa etumerkillisen nopeuden.

## FY1 fy1-6

### `fy1-6/inquiry.json`:117 [fi-easy]

- SUOMI (rivi 117): `Ilmassa nopeuden kasvu hidastuu nopeuden kasvaessa, ja nopeus lähestyy rajanopeutta.` (fi, activities[4].calc)
- NYT: `Nopeus lähestyy rajanopeutta eli suurinta nopeutta, jota ilmanvastus ei enää salli kasvaa.`
- UUSI: `Nopeus lähestyy rajanopeutta. Ilmanvastuksen takia nopeus ei voi kasvaa sitä suuremmaksi.`
- SYY: Virheellinen rakenne, joka sanoo että ilmanvastus ei salli (raja)nopeuden kasvaa; merkitys jää epäselväksi.

### `fy1-6/lesson.md`:134 [fi-easy]

- SUOMI (rivi 134): `Mustalla taustalla pomppivan keltaisen pallon kuvat kahtena kaarena. Kaarien alaosissa pallon kuvat ovat kauempana toisistaan kuin huipulla.` (fi rivi 134, alt-teksti)
- NYT: `Keltaisen pallon kuvia kahtena kaarena mustalla taustalla.`
- UUSI: `Keltaisen pallon kuvia kahtena kaarena mustalla taustalla. Kaarien alaosissa kuvat ovat kauempana toisistaan kuin huipulla.`
- SYY: Alt-tekstistä puuttuu virke, joka kertoo kuvan fysiikan (nopeus on suurin alhaalla).

### `fy1-6/lesson.md`:194 [fi-easy]

- SUOMI (rivi 194): `joten kaava $v = g\,t$ pätee vain, kun ilmanvastus voidaan jättää huomiotta.` (fi rivi 194)
- NYT: `Siksi kaava $v = g\,t$ pätee vain, kun ilmanvastus jätetään huomiotta.`
- UUSI: `Siksi kaava $v = g\,t$ pätee vain, kun ilmanvastus voidaan jättää huomiotta.`
- SYY: Ehto muuttuu: kaavan pätevyys riippuu siitä, onko ilmanvastus merkityksetön, ei siitä, päätetäänkö se jättää huomiotta.

## FY1 fy1-7

### `fy1-7/exercises/solutions.md`:79 [en]

- SUOMI (rivi 75): `Vastaukseksi hyväksytään arvo, joka poikkeaa oikeasta enintään $3\,\%$.` (fi rivi 75)
- NYT: `An answer is accepted if it deviates by at most $3\,\%$.`
- UUSI: `An answer is accepted if it deviates from the correct value by at most $3\,\%$.`
- SYY: vertailukohta ("oikeasta") puuttuu.

### `fy1-7/exercises/solutions.md`:75 [fi-easy]

- SUOMI (rivi 75): `Vastaukseksi hyväksytään arvo, joka poikkeaa oikeasta enintään $3\,\%$.` (fi rivi 75)
- NYT: `Vastaus hyväksytään, jos se poikkeaa korkeintaan $3\,\%$.`
- UUSI: `Vastaus hyväksytään, jos se poikkeaa oikeasta arvosta korkeintaan $3\,\%$.`
- SYY: vertailukohta ("oikeasta") puuttuu.

### `fy1-7/inquiry.json`:385 [fi-easy]

- SUOMI (rivi 385): `Mainitsen, että eri aineilla voi olla lähes sama tiheys tai että pala voi olla seos.` (fi rivi 385)
- NYT: `Mainitsen, että eri aineilla voi olla lähes sama tiheys, tai että pala voi olla seos.`
- UUSI: `Mainitsen, että eri aineilla voi olla lähes sama tiheys tai että pala voi olla seos.`
- SYY: ylimääräinen pilkku rinnasteisten sivulauseiden välissä (välimerkkivirhe).

## FY1 fy1-8

### `fy1-8/exercises/exercises.json`:178 [en]

- SUOMI (rivi 178): `Mikä on lyhin matka, jonka äänen on kuljettava mittauksessa?` (fi rivi 178)
- NYT: `What is the shortest distance over which the sound must be measured to travel?`
- UUSI: `What is the shortest distance the sound must travel in the measurement?`
- SYY: rikkinäinen lauserakenne.

### `fy1-8/exercises/exercises.json`:406 [en]

- SUOMI (rivi 406): `laskun suhteellisen epävarmuuden halutaan olevan enintään $5{,}0\,\%$` (fi rivi 406)
- NYT: `and the relative uncertainty of the fall is wanted to be at most $5.0\,\%$.`
- UUSI: `and the relative uncertainty of the fall should be at most $5.0\,\%$.`
- SYY: kielioppivirhe.

### `fy1-8/exercises/exercises.json`:178 [fi-easy]

- SUOMI (rivi 178): `Mikä on lyhin matka, jonka äänen on kuljettava mittauksessa?` (fi rivi 178)
- NYT: `Kuinka pitkä on lyhin matka, jonka yli ääni pitää mitata?`
- UUSI: `Kuinka pitkä on lyhin matka, jonka äänen pitää kulkea mittauksessa?`
- SYY: virheellinen ilmaus ("ääni pitää mitata" matkan yli); mitataan äänen nopeutta, ja äänen pitää kulkea matka.

### `fy1-8/exercises/solutions.md`:29 [en]

- SUOMI (rivi 29): `Tulos on tavallisen leluauton luokkaa, alle kolmasosa kävelyvauhdista` (fi rivi 29)
- NYT: `The result is of the order of an ordinary toy car, less than a third of walking pace`
- UUSI: `The result is of the order of the speed of an ordinary toy car, less than a third of walking pace`
- SYY: puuttuva "the speed of"; nopeutta verrataan autoon.

### `fy1-8/exercises/solutions.md`:109 [fi-easy]

- SUOMI (rivi 109): `eikä tämä ero voi johtua pelkästä lukeman epävarmuudesta, joka on lukemien tarkkuuden perusteella noin $0{,}1\,\text{K}$.` (fi rivi 109)
- NYT: `Tämä ero ei voi johtua pelkästä lukeman epävarmuudesta. Lukemien tarkkuuden perusteella se on noin $0{,}1\,\text{K}$.`
- UUSI: `Tämä ero ei voi johtua pelkästä lukeman epävarmuudesta. Lukemien tarkkuuden perusteella lukeman epävarmuus on noin $0{,}1\,\text{K}$.`
- SYY: "se" voi viitata eroon, jolloin lukija ymmärtää, että ero on 0,1 K (se on 1,4 K/min).

### `fy1-8/exit-ticket.json`:3 [en]

- SUOMI (rivi 3): `Kuinka pitkä aika pitää vähintään mitata, jotta suhteellinen epävarmuus on enintään $2{,}0\,\%$?` (fi rivi 3)
- NYT: `How long a time must be measured at least for the relative uncertainty to be at most $2.0\,\%$?`
- UUSI: `What is the shortest time that must be measured for the relative uncertainty to be at most $2.0\,\%$?`
- SYY: kielioppivirhe.

### `fy1-8/inquiry.json`:354 [fi-easy]

- SUOMI (rivi 354): `ja se pitää vertailla ennusteeseen` (fi rivi 354)
- NYT: `Tulos pitää myös vertailla ennusteeseen`
- UUSI: `Tulosta pitää myös verrata ennusteeseen`
- SYY: kielioppivirhe (sama suomen alkutekstissä, ks. alla).

### `fy1-8/lesson.md`:142 [en]

- SUOMI (rivi 142): `Kuinka pitkä aika vähintään pitää mitata?` (fi rivi 142)
- NYT: `How long a time must be measured at least?`
- UUSI: `What is the shortest time that must be measured?`
- SYY: kielioppivirhe (suomen sanajärjestys).

### `fy1-8/lesson.md`:195 [en]

- SUOMI (rivi 195): `ja siksi lyhyt matka olisi huono valinta.` (fi rivi 195)
- NYT: `which is why the short distance was a poor choice.`
- UUSI: `which is why the short distance would be a poor choice.`
- SYY: konditionaali muuttunut menneeksi ajaksi, kuin lyhyt matka olisi valittu.

### `fy1-8/lesson.md`:159 [fi-easy]

- SUOMI (rivi 144): `Ajan pitää olla vähintään $t = \Delta t/\varepsilon_\text{max}$` (fi rivi 144)
- NYT: `Aika pitää olla vähintään $t = \Delta t/\varepsilon_\text{max}$`
- UUSI: `Ajan pitää olla vähintään $t = \Delta t/\varepsilon_\text{max}$`
- SYY: taivutusvirhe.

## FY1 koe

### `koe/solutions.md`:227 [en]

- SUOMI (rivi 227): `Tulos tarkistetaan mittaajalta; kun syy varmistuu, tulos jätetään pois keskiarvosta` (fi rivi 227)
- NYT: `The result is checked with the timer; when the cause is confirmed, the result is left out of the mean`
- UUSI: `The result is checked with the person who did the timing; when the cause is confirmed, the result is left out of the mean` (samassa virkkeessä ennen tätä myös "the timer has probably counted" -> "the person timing has probably counted")
- SYY: "mittaaja" on henkilö; "checked with the timer" luetaan "tarkistetaan ajastimella", jolloin ohje muuttuu.

### `koe/solutions.md`:399 [en]

- SUOMI (rivi 399): `mitataan monen samanlaisen kappaleen yhteinen suure ja jaetaan kappaleiden määrällä` (fi rivi 399)
- NYT: `a common quantity of many identical objects is measured and divided by the number of objects`
- UUSI: `the combined quantity of many identical objects (for example their total thickness) is measured and divided by the number of objects`
- SYY: "common quantity" tarkoittaa yhteistä/tavallista suuretta, ei kappaleiden summaa (kokonaissuuretta).

## FY2 fy2-1

### `fy2-1/exercises/exercises.json`:351 [fi-easy]

- SUOMI (rivi 351): `b) noin kaksi kolmannesta päätyy lämpöenergiaksi mereen ja ympäristöön, ja kokonaisenergia säilyy` (fi rivi 351)
- NYT: `b) noin kaksi kolmasosaa muuttuu lämpöenergiaksi mereen ja ympäristöön, ja kokonaisenergia säilyy`
- UUSI: `b) noin kaksi kolmasosaa päätyy lämpöenergiaksi mereen ja ympäristöön, ja kokonaisenergia säilyy`
- SYY: kielioppivirhe (rektio): "muuttuu ... mereen" ei ole mahdollinen; suomen verbi on "päätyy".

## FY2 fy2-2

### `fy2-2/exercises/solutions.md`:289 [en]

- SUOMI (rivi 283): `luvun *Energian muuntuminen ja yksikkö joule* mukaan päivän ruoka on noin $10\,\text{MJ}$` (fi rivi 283)
- NYT: `according to the chapter *Energy transformations and the unit joule*`
- UUSI: `according to the chapter *Energy transformations and the joule*`
- SYY: luvun englanninkielinen otsikko on "Energy transformations and the joule" (lesson.md, meta.json); viittaus ei vastaa sitä.

### `fy2-2/exercises/solutions.md`:254 [fi-easy]

- SUOMI (rivi 254): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella` (fi rivi 254)
- NYT: `Vastaus hyväksytään, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: kielioppivirhe ("sisällä" vaatisi genetiivin, ja ilmaus on virheellinen).

### `fy2-2/exercises/solutions.md`:266 [fi-easy]

- SUOMI (rivi 266): `Sen lämmittäminen huoneenlämmöstä kiehumispisteeseen vaatii noin $90\,\text{kJ}$` (fi rivi 266)
- NYT: `Sen lämmittäminen kiehumispisteeseen vaatii noin $90\,\text{kJ}$.`
- UUSI: `Sen lämmittäminen huoneenlämmöstä kiehumispisteeseen vaatii noin $90\,\text{kJ}$.`
- SYY: ehto (alkulämpötila) puuttuu; ilman sitä 90 kJ ei ole määritelty.

## FY2 fy2-3

### `fy2-3/exercises/exercises.json`:494 [en]

- SUOMI (rivi 494): `Laske kulutettu sähköenergia ja sen kustannus markkinahinnalla $-5{,}0\,\text{snt/kWh}$ ... Anna kustannus sentteinä.` (fi rivi 494)
- NYT: `"$0.41\,\text{snt/kWh}$ (cents per kilowatt-hour) ... at the market price $-5.0\,\text{snt/kWh}$ ... $+15\,\text{snt/kWh}$" ja rivi 500: "\"unit\": \"snt\""`
- UUSI: `tekstissä "c/kWh" kaikissa kohdissa; rivi 500 "\"unit\": \"c\"" (jos tarkistin sallii fi:stä poikkeavan yksikön)`
- SYY: kääntämätön yksikkö; saman tason muissa tehtävissä "c/kWh". Yksikkökenttä `unit` (rivi 500, myös fi-easy) on tarkistettava: muuta vain, jos tarkistin ja palautus hyväksyvät suomesta poikkeavan yksikön.

### `fy2-3/exercises/exercises.json`:494 [en]

- SUOMI (rivi 494): `(julkaistu 16. elokuuta 2023, luettu 16. marraskuuta 2026)` (fi rivi 494)
- NYT: `(published 16.8.2023, accessed 16 November 2026)`
- UUSI: `(published 16 August 2023, accessed 16 November 2026)`
- SYY: suomalainen päivämäärämuoto en-tekstissä.

### `fy2-3/exercises/solutions.md`:314 [en]

- SUOMI (rivi 314): `markkinahinta $h = -5{,}0\,\text{snt/kWh}$ ja vertailuhinta $+15\,\text{snt/kWh}$` (fi rivi 314)
- NYT: `market price $h = -5.0\,\text{snt/kWh}$ and comparison price $+15\,\text{snt/kWh}$` (sama rivillä 316, 317, 320, 325, 327, 329, 333, 334, 338, 340, 342, 357)
- UUSI: `market price $h = -5.0\,\text{c/kWh}$ and comparison price $+15\,\text{c/kWh}$` (kaikki "snt" -> "c" luetelluilla riveillä)
- SYY: kääntämätön suomalainen yksikkölyhenne; muu en-teksti (myös oppitunti) käyttää "c".

### `fy2-3/exercises/solutions.md`:316 [en]

- SUOMI (rivi 316): `Artikkelista (Yle, 16. elokuuta 2023, luettu 16. marraskuuta 2026)` (fi rivi 316)
- NYT: `From the article (Yle, 16.8.2023, accessed 16.11.2026)`
- UUSI: `From the article (Yle, 16 August 2023, accessed 16 November 2026)`
- SYY: suomalainen päivämäärämuoto en-tekstissä.

### `fy2-3/exercises/solutions.md`:333 [en]

- SUOMI (rivi 333): `$$\begin{aligned} C_\text{väl} &= 0{,}41\,\text{snt/kWh} \cdot 8{,}0\,\text{kWh} \\ &= 3{,}28\,\text{snt} \end{aligned}$$` (fi rivi 333)
- NYT: `C_\text{väl} &= 0.41\,\text{snt/kWh} \cdot 8.0\,\text{kWh}`
- UUSI: `C_\text{margin} &= 0.41\,\text{c/kWh} \cdot 8.0\,\text{kWh} \\ &= 3.28\,\text{c}`
- SYY: kääntämätön suomenkielinen alaindeksi "väl" (välityspalkkio) en-tekstissä; muut alaindeksit on käännetty.

### `fy2-3/exercises/solutions.md`:300 [fi-easy]

- SUOMI (rivi 300): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.` (fi rivi 300)
- NYT: `Vastaus hyväksytään, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: kielioppivirhe ("sisällä" vaatii genetiivin).

## FY2 fy2-4

### `fy2-4/exercises/exercises.json`:268 [en]

- SUOMI (rivi 268): `Sähkömoottori ottaa sähköverkosta tasaisesti tehon $2{,}5\,\text{kW}$ ja käy $4{,}0\,\text{min}$. Sinä aikana se antaa liike-energiaa $360\,\text{kJ}$.` (fi rivi 268)
- NYT: `An electric motor takes power $2.5\,\text{kW}$ steadily from the mains and runs for $4.0\,\text{min}$. During that time it gives kinetic energy $360\,\text{kJ}$.`
- UUSI: `An electric motor steadily takes a power of $2.5\,\text{kW}$ from the mains and runs for $4.0\,\text{min}$. During that time it gives $360\,\text{kJ}$ of kinetic energy.`
- SYY: kielivirhe (puuttuva artikkeli ja "of"); vähäinen.

### `fy2-4/exercises/solutions.md`:100 [fi-easy]

- SUOMI (rivi 100): `kannattavin on se häviö, jonka energia on suurin (ei se, jonka pumpun hyötysuhde on huonompi).` (fi rivi 100)
- NYT: `Kannattavin on se häviö, jonka energia on suurin. Se ei ole sama asia kuin pumppu, jonka hyötysuhde on huonompi.`
- UUSI: `Kannattavin on se häviö, jonka energia on suurin. Se ei välttämättä ole siinä pumpussa, jonka hyötysuhde on huonompi.`
- SYY: selkokielinen virke vertaa häviötä pumppuun ja on sisällöltään sekava; suomen ajatus (häviötä ei valita huonomman pumpun perusteella) katoaa.

### `fy2-4/exercises/solutions.md`:283 [fi-easy]

- SUOMI: `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella`
- NYT: `Vastaus hyväksytään, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus hyväksytään noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: kielioppivirhe (sama kuin muissa FY2:n luvuissa).

### `fy2-4/lesson.md`:48 [en]

- SUOMI (rivi 48): `Miksi väite ei voi pitää paikkaansa?` (fi rivi 48)
- NYT: `Why cannot the claim be true?`
- UUSI: `Why can the claim not be true?`
- SYY: kielioppivirhe (sanajärjestys); vähäinen.

### `fy2-4/lesson.md`:78 [en]

- SUOMI (rivi 78): `Laite ottaa energiaa $50\,\text{J}$ ja antaa hyötyenergiaa $20\,\text{J}$.` (fi rivi 78)
- NYT: `A device takes in energy $50\,\text{J}$ and gives useful energy $20\,\text{J}$.`
- UUSI: `A device takes in $50\,\text{J}$ of energy and gives $20\,\text{J}$ of useful energy.`
- SYY: kielivirhe (rakenne "energy 50 J"); vähäinen.

## FY2 fy2-5

### `fy2-5/exercises/exercises.json`:63 [en]

- SUOMI (rivi 63): `yhdestä kilogrammasta vapautuu $43\\,\\text{MJ}$, ei $43\\,\\text{kg}$:sta yksi megajoule.` (fi rivi 63)
- NYT: `one kilogram releases $43\\,\\text{MJ}$, not $43\\,\\text{kg}$ one megajoule.`
- UUSI: `one kilogram releases $43\\,\\text{MJ}$; it is not the case that $43\\,\\text{kg}$ releases one megajoule.`
- SYY: Kielioppivirhe (virke ei jäsenny).

### `fy2-5/exercises/exercises.json`:180 [en]

- SUOMI (rivi 180): `polttopuun tehollisesta lämpöarvosta` (fi rivi 180)
- NYT: `example data on the effective heat of combustion of firewood`
- UUSI: `example data on the net heat of combustion of firewood`
- SYY: Väärä termi; oppitunti käyttää "net heat of combustion" (tehollinen lämpöarvo).

### `fy2-5/exercises/exercises.json`:189 [en]

- SUOMI (rivi 189): `Polttopuun tehollinen lämpöarvo kosteuden mukaan` (fi rivi 189)
- NYT: `Effective heat of combustion of firewood by moisture content`
- UUSI: `Net heat of combustion of firewood by moisture content`
- SYY: Sama termivirhe.

### `fy2-5/exercises/exercises.json`:171 [fi-easy]

- SUOMI (rivi 171): `tarvitsee $100\\,\\text{km}$:n ajamiseen liikkumiseen hyötyenergiaa` (fi rivi 171; sama virhe)
- NYT: `Henkilöauto tarvitsee $100\\,\\text{km}$:n ajamiseen liikkumiseen hyötyenergiaa $48\\,\\text{MJ}$.`
- UUSI: `Henkilöauto tarvitsee $100\\,\\text{km}$:n ajamiseen hyötyenergiaa $48\\,\\text{MJ}$.`
- SYY: Kaksinkertainen ilmaus (kielivirhe). Sama kahdennus on suomessa (ks. SUOMI-epäilyt).

### `fy2-5/exercises/exercises.json`:180 [fi-easy]

- SUOMI (rivi 180): `Taulukossa on esimerkkiaineisto polttopuun tehollisesta lämpöarvosta eri kosteuksilla. Saunan lämmitykseen` (fi rivi 180; lisävirkettä ei ole)
- NYT: `Tehollinen lämpöarvo on se energia, joka puusta oikeasti saadaan lämmitykseen.`
- UUSI: `Tehollisessa lämpöarvossa ei lasketa mukaan lämpöä, joka vapautuisi, jos savukaasun vesihöyry tiivistyisi vedeksi.`
- SYY: Väärä määritelmä: lämpöarvo kertoo palaessa vapautuvan energian kilogrammaa kohti, ei lämmitykseen saatua hyötyenergiaa (ristiriita oppitunnin kanssa).

### `fy2-5/exercises/solutions.md`:275 [fi-easy]

- SUOMI (rivi 271): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.` (fi rivi 271)
- NYT: `Vastaus kelpaa, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus kelpaa noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: Kielioppivirhe.

### `fy2-5/figures.json`:21 [fi-easy]

- SUOMI: `kilogramma ilmakuivaa polttopuuta ja kilogramma bensiiniä` (fi: lesson.md rivi 12)
- NYT: `Kuvassa on kilogramma polttopuuta ja kilogramma bensiiniä.`
- UUSI: `Kuvassa on kilogramma ilmakuivaa polttopuuta ja kilogramma bensiiniä.`
- SYY: Sama puuttuva ehto kuin lesson.md:ssä.

### `fy2-5/inquiry.json`:355 [en]

- SUOMI (rivi 355): `Suklaan energiasisällöksi saadaan ravintoarvomerkinnästä $22\\,\\text{MJ/kg}$` (fi rivi 355)
- NYT: `The nutrition label of a chocolate bar gives its energy content as $22\\,\\text{MJ/kg}$`
- UUSI: `From the nutrition label of a chocolate bar, its energy content works out to $22\\,\\text{MJ/kg}$`
- SYY: Merkinnässä ei lue MJ/kg vaan kJ / 100 g; arvo saadaan muuntamalla.

### `fy2-5/inquiry.json`:405 [en]

- SUOMI (rivi 405): `osa lämmöstä menee kattilassa tai moottorissa savukaasujen ja ympäristön mukana` (fi rivi 405)
- NYT: `because part of the heat leaves with the flue gases and the surroundings in the boiler or the engine.`
- UUSI: `because in a boiler or an engine part of the heat is lost with the flue gases and to the surroundings.`
- SYY: Rikkinäinen ilmaus: lämpö ei poistu "ympäristön mukana".

### `fy2-5/lesson.md`:12 [fi-easy]

- SUOMI (rivi 12): `kilogramma ilmakuivaa polttopuuta ja kilogramma bensiiniä` (fi rivi 12, kuvan aria-label)
- NYT: `Kuvassa on kilogramma polttopuuta ja kilogramma bensiiniä.`
- UUSI: `Kuvassa on kilogramma ilmakuivaa polttopuuta ja kilogramma bensiiniä.`
- SYY: Puuttuva ehto; 15 MJ koskee ilmakuivaa puuta.

### `fy2-5/meta.json`:14 [en]

- SUOMI (rivi 14): `polttoaine` (fi rivi 14, glossary)
- NYT: `polttoaine`
- UUSI: `fuel`
- SYY: Kääntämätön suomi en-tiedostossa (muut sanastotermit on käännetty).

## FY2 fy2-6

### `fy2-6/exercises/exercises.json`:158 [en]

- SUOMI (rivi 158): `Minkä tuotantotavan energia väheni eniten` (fi rivi 158)
- NYT: `Whose energy decreased the most, and what does this tell about the change in the production structure?`
- UUSI: `For which production method did the energy decrease the most, and what does this tell about the change in the production structure?`
- SYY: Kielivirhe: "Whose" viittaa henkilöön, tässä kysytään tuotantotapaa.

### `fy2-6/exercises/solutions.md`:213 [en]

- SUOMI (rivi 213): `keskitehon osuus nimellistehosta jokaiselle puistolle` (fi rivi 213)
- NYT: `**Find:** the share of the average power of the rated power for each farm`
- UUSI: `**Find:** the average power as a share of the rated power for each farm`
- SYY: Rikkinäinen rakenne ("share of the average power of the rated power") on harhaanjohtava.

### `fy2-6/exercises/solutions.md`:429 [fi-easy]

- SUOMI (rivi 429): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.` (fi rivi 429)
- NYT: `Vastaus kelpaa, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus kelpaa noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: Kielioppivirhe ("$\pm 4\,\%$ sisällä" vaatii genetiivin).

### `fy2-6/inquiry.json`:170 [en]

- SUOMI (rivi 170): `**Kysytty:** muiden tuotantotapojen teho $P_\text{m}$` (fi rivi 170; sama alaindeksi vihjeessä)
- NYT: `**Find:** the power $P_\text{m}$ of the other ways of producing electricity` (myös rivin 154 vihje; tuulivoiman teho $P_\text{t}$)
- UUSI: `$P_\text{m}$ -> $P_\text{other}$ ja $P_\text{t}$ -> $P_\text{wind}$ (rivit 154 ja 170; vain tämän tuulitehtävän kohdat)`
- SYY: Suomenkieliset alaindeksit (m = muut, t = tuuli) jäivät kääntämättä; samassa ratkaisussa on jo P_cons ja P_n, ja harjoituksissa P_other ja P_wind.

### `fy2-6/lesson.md`:287 [fi-easy]

- SUOMI (rivi 285): `Tuulivoimala, jonka nimellisteho on $5\,\text{MW}$, tuottaa vuodessa vain noin kolmanneksen siitä, mitä tuottaisi, jos tuuli puhaltaisi aina oikealla nopeudella.` (fi rivi 285)
- NYT: `Oletetaan, että tuuli puhaltaisi aina oikealla nopeudella. Todellisuudessa voimala tuottaa vuodessa vain noin kolmanneksen siitä energiasta.`
- UUSI: `Jos tuuli puhaltaisi aina oikealla nopeudella, voimala tuottaisi vuodessa tietyn määrän energiaa. Todellisuudessa se tuottaa vain noin kolmanneksen siitä energiasta.`
- SYY: Vertailukohta puuttuu: "siitä energiasta" ei viittaa mihinkään, koska energiaa ei mainita aiemmin.

## FY2 fy2-7

### `fy2-7/exercises/exercises.json`:95 [en]

- SUOMI (rivi 95): `Sähköverkkoon lähtee vuorokaudessa $500\,\text{kWh}$ sähköenergiaa` (fi rivi 95)
- NYT: `A day, $500\,\text{kWh}$ of electrical energy is fed into the grid`
- UUSI: `In a day, $500\,\text{kWh}$ of electrical energy is fed into the grid`
- SYY: kielioppivirhe.

### `fy2-7/exercises/exercises.json`:300 [en]

- SUOMI (rivi 300): `Sekä sähköverkkoon että kaukolämpöverkkoon lähtee viikossa $250\,\text{MWh}$ energiaa.` (fi rivi 300)
- NYT: `A week, $250\,\text{MWh}$ of energy is fed into each of the two.`
- UUSI: `In a week, $250\,\text{MWh}$ of energy is fed into each of the two.`
- SYY: kielioppivirhe.

### `fy2-7/exercises/exercises.json`:409 [en]

- SUOMI (rivi 409): `$1\,\text{kWh}$ on energia, jonka teho $1\,\text{kW}$ kuluttaa tunnissa, eli $3{,}6\cdot10^{6}\,\text{J}$.` (fi rivi 409)
- NYT: `$1\,\text{kWh}$ is the power $1\,\text{kW}$ for one hour, $3.6\cdot10^{6}\,\text{J}$.`
- UUSI: `$1\,\text{kWh}$ is the energy used at a power of $1\,\text{kW}$ in one hour, that is, $3.6\cdot10^{6}\,\text{J}$.`
- SYY: väärä suure: kWh on energiaa, ei tehoa.

### `fy2-7/exercises/exercises.json`:451 [en]

- SUOMI (rivi 451): `C) yläpohjan lisäeristys pienentää yläpohjan häviötehoa $60\,\%$` (fi rivi 451)
- NYT: `C) extra insulation of the upper floor reduces the loss power of the upper floor by $60\,\%$`
- UUSI: `C) extra insulation of the roof (top-floor ceiling) reduces the loss power of the roof by $60\,\%$`
- SYY: väärä termi: yläpohja ei ole yläkerta.

### `fy2-7/exercises/exercises.json`:471 [en]

- SUOMI (rivi 471): `yläpohja` (fi rivi 471)
- NYT: `upper floor`
- UUSI: `roof (top-floor ceiling)`
- SYY: sama väärä termi taulukossa.

### `fy2-7/exercises/exercises.json`:409 [fi-easy]

- SUOMI (rivi 409): `$1\,\text{kWh}$ on energia, jonka teho $1\,\text{kW}$ kuluttaa tunnissa` (fi rivi 409)
- NYT: `Yksi $1\,\text{kWh}$ on energia: sen verran energiaa kuluu, ...`
- UUSI: `$1\,\text{kWh}$ on energia: sen verran energiaa kuluu, ...`
- SYY: "Yksi 1 kWh" on kahdennus.

### `fy2-7/exercises/solutions.md`:289 [en]

- SUOMI (rivi 272): `yläpohja $1{,}5\,\text{kW}$` (fi rivi 272)
- NYT: `upper floor $1.5\,\text{kW}$`
- UUSI: `roof (top-floor ceiling) $1.5\,\text{kW}$`
- SYY: sama väärä termi.

### `fy2-7/exercises/solutions.md`:360 [en]

- SUOMI (rivi 331): `verkkoon lähtevä energia $E_\text{lähtö} = 500\,\text{kWh}$` (fi rivi 331)
- NYT: `$E_\text{in} = 500\,\text{kWh}$` (myös rivi 360: "$p = \dfrac{E_\text{loss}}{E_\text{in}}$, so $E_\text{loss} = p\, E_\text{in}$")
- UUSI: `"$E_\text{sent}$" riveillä 357 ja 360`
- SYY: väärä symboli; muualla en-tekstissä $E_\text{lähtö}$ = $E_\text{sent}$.

### `fy2-7/exercises/solutions.md`:371 [en]

- SUOMI (rivi 341): `kumpaankin verkkoon lähtevä energia $E_\text{lähtö} = 250\,\text{MWh}$` (fi rivi 341)
- NYT: `$E_\text{in} = 250\,\text{MWh}$` (myös rivi 371: "$E_\text{loss} = p\, E_\text{in}$ ... $(p_\text{dh} - p_\text{el})\, E_\text{in}$")
- UUSI: `"$E_\text{sent}$" riveillä 367 ja 371`
- SYY: sama symbolivirhe.

### `fy2-7/exercises/solutions.md`:336 [fi-easy]

- SUOMI (rivi 337): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.` (fi rivi 337)
- NYT: `Vastaus kelpaa, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus kelpaa noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: taivutus/rakennevirhe ("% sisällä").

### `fy2-7/inquiry.json`:286 [fi-easy]

- SUOMI (rivi 286): `$1{,}8\,\text{kWh} : 12{,}0\,\text{kWh}$, ja tulos kerrotaan sadalla prosentin saamiseksi.` (fi rivi 286)
- NYT: `$1{,}8\,\text{kWh} : 12{,}0\,\text{kWh}$, Kerro lopuksi tulos sadalla, niin saat prosentin.`
- UUSI: `$1{,}8\,\text{kWh} : 12{,}0\,\text{kWh}$. Kerro lopuksi tulos sadalla, niin saat prosentin.`
- SYY: välimerkkivirhe (pilkku ja iso alkukirjain).

### `fy2-7/lesson.md`:193 [en]

- SUOMI (rivi 193): `Kolmas virhe on ajatella, että häviö vähennetään yksikkönä prosentista` (fi rivi 193)
- NYT: `A third mistake is to think that the loss is subtracted from the percentage as a unit`
- UUSI: `A third mistake is to subtract the loss percentage as if it were an amount of energy`
- SYY: englanninkielinen virke ei tarkoita mitään järkevää (ks. myös SUOMI-epäilyt). Suomen virke on itsekin sekava (ks. SUOMI-epäilyt).

## FY2 fy2-8

### `fy2-8/exercises/exercises.json`:281 [fi-easy]

- SUOMI (rivi 281): `Taulukossa on esimerkkivoimalan vuosittainen sähköntuotanto $E$ ja sen vuosittainen elinkaaripäästö hiilidioksidiekvivalentteina $m$ (esimerkkiaineisto, ei tilasto).` (fi rivi 281; selitystä ei ole; oppitunti: elinkaaren päästöihin kuuluvat kaikki vaiheet rakentamisesta purkamiseen)
- NYT: `Elinkaaripäästö sisältää kaikki päästöt polttoaineen hankinnasta sähköntuotantoon asti.`
- UUSI: `Elinkaaripäästö sisältää kaikkien vaiheiden päästöt voimalan rakentamisesta ja polttoaineen hankinnasta voimalan purkamiseen.`
- SYY: väärä lisäselitys, joka rajaa voimalan rakentamisen ja purkamisen pois.

### `fy2-8/exercises/exercises.json`:351 [fi-easy]

- SUOMI (rivi 351): `Lue kuvan pylväskaaviosta kivihiilen ja maakaasun elinkaaren päästökertoimet.` (fi rivi 351; selitystä ei ole)
- NYT: `Elinkaaren päästö tarkoittaa kaikkia päästöjä rakentamisesta polttoon asti.`
- UUSI: `Elinkaaren päästö tarkoittaa kaikkia päästöjä voimalan rakentamisesta sen purkamiseen asti.`
- SYY: väärä lisäselitys, josta purkaminen puuttuu.

### `fy2-8/exercises/exercises.json`:631 [fi-easy]

- SUOMI (rivi 631): `Missä maassa muutos oli absoluuttisesti suurin?` (fi rivi 631)
- NYT: `Missä maassa muutos oli suurin?`
- UUSI: `Missä maassa muutos yksikössä $\\text{g/kWh}$ oli suurin?`
- SYY: rajaus puuttuu; kohta b) kysyy suhteellista muutosta, joten a) jää moniselitteiseksi.

### `fy2-8/exercises/solutions.md`:270 [fi-easy]

- SUOMI (rivi 270): `vastaus hyväksytään noin $\pm 4\,\%$ tarkkuudella.` (fi rivi 270)
- NYT: `Vastaus kelpaa, kun se on noin $\pm 4\,\%$ sisällä.`
- UUSI: `Vastaus kelpaa noin $\pm 4\,\%$:n tarkkuudella.`
- SYY: kielioppivirhe (genetiivin pääte puuttuu).

### `fy2-8/lesson.md`:33 [fi-easy]

- SUOMI (rivi 33): `Ilmasto on sään pitkän ajan keskiarvo ja vaihtelu tietyllä alueella` (fi rivi 33)
- NYT: `Ilmasto on sään pitkän ajan keskiarvo tietyllä alueella.`
- UUSI: `Ilmasto on sään pitkän ajan keskiarvo ja vaihtelu tietyllä alueella.`
- SYY: määritelmästä puuttuu "vaihtelu"; saman yksikön fi-easy-tehtävät (L1-07) sisältävät sen.

## FY2 sovella

### `sovella/solutions.md`:66 [en]

- SUOMI (rivi 66): `Talvella siitä tulee taulukon mukaan vain $4\,\%$ eli noin $15\,\text{GWh}$` (fi rivi 66)
- NYT: `In winter, according to the table, only $4\,\%$ of that comes, about $15\,\text{GWh}$`
- UUSI: `According to the table, only $4\,\%$ of that, about $15\,\text{GWh}$, is produced in winter`
- SYY: "only 4 % of that comes" on kielivirhe (suora käännös).

### `sovella/solutions.md`:213 [fi-easy]

- SUOMI (rivi 213): `tuulivoimalla päästö on moninkertaisesti pienempi kuin kivihiilellä` (fi rivi 213)
- NYT: `Moninkertaisesti tarkoittaa tässä monta kertaa pienempi.`
- UUSI: `Moninkertaisesti pienempi tarkoittaa tässä, että päästö on vain pieni osa kivihiilen päästöstä.`
- SYY: kielioppivirhe selityslauseessa.

### `sovella/tasks.json`:15 [fi-easy]

- SUOMI (rivi 15): `Laske sitten kaupungin sähköntuotannon vuotuinen päästö, jos koko vuosikulutus tuotetaan kivihiilellä, maakaasulla tai tuulivoimalla.` (fi rivi 15)
- NYT: `Laske sitten kaupungin sähköntuotannon vuotuinen päästö. Koko vuosikulutus tuotetaan kivihiilellä, maakaasulla tai tuulivoimalla.`
- UUSI: `Laske sitten kaupungin sähköntuotannon vuotuinen päästö kolmessa eri tapauksessa: koko vuosikulutus tuotetaan joko kivihiilellä, maakaasulla tai tuulivoimalla.`
- SYY: ehto "jos" puuttuu; virke väittää tosiasiana tuotantotavan, eikä käy selväksi, että kyse on kolmesta erillisestä vaihtoehdosta.

### `sovella/tasks.json`:225 [fi-easy]

- SUOMI (rivi 225): `Koskevatko päästöt vain käytön aikaa vai koko elinkaarta?` (fi rivi 225)
- NYT: `Vai koskevatko ne koko elinkaarta, eli voimalan rakentamisesta sen purkamiseen?`
- UUSI: `Vai koskevatko ne koko elinkaarta, eli koko aikaa voimalan rakentamisesta sen purkamiseen?`
- SYY: sijamuotovirhe ("eli"-lisäykseltä puuttuu pääsana).

## FY2 koe

### `koe/solutions.md`:378 [en]

- SUOMI (rivi 378): `Ravinnon kemiallinen energia muuttuu lihaksissa polkimia pyörittäväksi liike-energiaksi` (fi rivi 378)
- NYT: `The chemical energy of food becomes kinetic energy that turns the pedals in the muscles`
- UUSI: `In the muscles, the chemical energy of food becomes kinetic energy that turns the pedals`
- SYY: sanajärjestys sanoo, että polkimet ovat lihaksissa.

### `koe/solutions.md`:257 [fi-easy]

- SUOMI (rivi 253): `&= 20\,\text{kWh}, … kun erotuksen epävarmuus on enintään`
- NYT: `"&= 20\,\text{kWh}," ja sen jälkeen uusi virke "Erotuksen epävarmuus on enintään ..."`
- UUSI: `&= 20\,\text{kWh}.`
- SYY: virke päättyy pilkkuun ja seuraava alkaa isolla kirjaimella.

### `koe/solutions.md`:266 [fi-easy]

- SUOMI (rivi 262): `&= 440\,\text{kWh}, … mikä on yli $10$ kertaa epävarmuus`
- NYT: `"&= 440\,\text{kWh}," ja sen jälkeen uusi virke "Se on yli $10$ kertaa ..."`
- UUSI: `&= 440\,\text{kWh}.`
- SYY: sama välimerkkivirhe.

### `koe/tasks.json`:445 [en]

- SUOMI (rivi 445): `pellettien hiili on peräisin ilmakehästä lähivuosikymmeninä kasvaneesta puusta` (fi rivi 445)
- NYT: `the carbon of pellets comes from wood that has grown from the atmosphere over recent decades`
- UUSI: `the carbon of pellets comes from wood that has grown over recent decades and taken its carbon from the atmosphere`
- SYY: "wood that has grown from the atmosphere" on virheellistä englantia.

## SUOMI-epäilyt

Suomeen ei koskettu. Nämä ovat opettajan tai koordinaattorin päätettäviä. Polut ovat `fysiikkalabra/content/fi/` -hakemistosta, ellei toisin sanota.

| Sivu:rivi | Kohta | Huomio |
|---|---|---|
| `FY1/fy1-5/exercises/solutions.md`:235 | "36 h on runsaat puolitoista vuorokautta" | 36 h on tasan 1,5 vrk. Vähäinen. |
| `FY1/fy1-7/exercises/solutions.md`:196 | (9,42 − 11,3)/11,3 = −16,7 % | Näkyvillä luvuilla −16,6 %; −16,7 % tulee pyöristämättömästä arvosta. Johtopäätös "noin 17 %" on oikein. EPÄVARMA. |
| `FY1/fy1-8/inquiry.json`:354 | "se pitää vertailla ennusteeseen" | Kielioppivirhe: "sitä pitää verrata". |
| `FY2/fy2-1/exercises/exercises.json`:189 | 6·10⁷ J "noin sata miljoonaa joulea" | 60 miljoonaa; "sata miljoonaa" on vain suuruusluokka. EPÄVARMA. |
| `FY2/fy2-2/exercises/solutions.md`:190 | "0,85 MJ ja 1200 kJ eivät ole samaa kokoluokkaa" | 850 kJ on samaa kokoluokkaa; tarkoitus lienee "samassa yksikössä". |
| `FY2/fy2-3/exercises/exercises.json`:119 | 5,0 hp = metrinen hevosvoima, 735,5 W | hp on yleensä brittiläinen (noin 746 W), metrinen on hv. Tarkista MAFY-taulukosta. EPÄVARMA. |
| `FY2/fy2-5/exercises/exercises.json`:171 | "100 km:n ajamiseen liikkumiseen" | Kahdennus. |
| `FY2/fy2-5/inquiry.json`:405 | lämpöä menee "savukaasujen ja ympäristön mukana" | Lämpö siirtyy ympäristöön, ei sen mukana. |
| `FY2/fy2-6/lesson.md`:172 | "tuhatta kertaa suurempi" | "tuhat kertaa". |
| `FY2/fy2-7/lesson.md`:193 | "häviö vähennetään yksikkönä prosentista" | Sekava virke; sama rakenne fi-easy-tekstissä. |
| `fysiikkalabra/lessons/FY2/fy2-7/figures.py`:266 | "kaksikymmenttäviidesosa" | "kaksikymmentäviidesosa". Sama merkkijono on en- ja fi-easy-`figures.json`-tiedostojen avain, joten ne päivitetään samalla. |
| `FY2/fy2-8/exercises/solutions.md`:313 | "sama energia 10 kWh on aina sama" | Rikkinäinen virke. |
| `FY2/fy2-8/exercises/solutions.md`:386 | "jokainen vuosi, jotka sivu näyttää" | "kaikki vuodet, jotka". |
| `FY2/sovella/solutions.md`:4 | "vuosikulutus E = 380 GWh" kahteen kertaan | Toistuu myös käännöksissä. |
| `FY2/sovella/solutions.md`:108 | tuulivoima "alle 4,5 MW", summassa täytenä | Varman tehon (60 MW) mukaan verkosta tarvitaan jopa 20 MW. EPÄVARMA. |

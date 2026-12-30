## Pikastartti

1. Käännä mittari tasajännitteen mittausalueelle (V ja suora viiva). Musta johto on COM-liittimessä ja punainen V-liittimessä.
2. Kosketa punaisella mittapäällä AA-pariston plusnapaa ja mustalla miinusnapaa.
3. Lue jännite ja kirjaa se yksikköineen.

### Kokeile

Kytke punainen LED ja $330\,\Omega$:n vastus paristokoteloon. Mittaa jännite rinnan ja virta sarjassa (siirrä ensin punainen johto mA-liittimeen, jos se on erillinen (ei 10 A:n liittimeen), ja käännä valitsin mA-alueelle, Työvaiheet 3–6). Arvioi pariston kesto.

### Muokkaa

Ota paristo pois ennen vaihtoa. Vaihda LEDin ja vastuksen tilalle summeri. Kytke summerin plusjalka mittarin kautta paristokotelon plusnapaan. Mittaa summerin virta toistamalla työvaiheet 3–6.

### Haasta itsesi

Vertaa LEDin ja summerin kestoarvioita. Pohdi, miksi todellinen kesto voi poiketa arviosta.

## Haaste

Selvität mittaamalla, kuinka monta tuntia paristo jaksaisi pitää LEDin päällä.

## Oppimistavoitteet

Työn jälkeen osaat

- mitata jännitteen kytkemällä mittarin rinnan
- mitata virran kytkemällä mittarin sarjaan
- arvioida pariston kestoa kapasiteetista ja virrasta.

## Lähtötaso ja ennakkotaidot

Olet rakentanut tunnin 7 LED-piirin. Mittaustavasta kerrotaan luvussa [Mittaukset virtapiirissä](fy6-2.html).

## Laitteet ja materiaalit

Ahjon laitteisto on vasta hankinnassa, joten tarvikkeiden mallit tarkentuvat myöhemmin. Tarvitset yleismittarin, uuden ja käytetyn AA-pariston, kaksi hyväkuntoista AA-paristoa ja niiden paristokotelon, punaisen LEDin, $330\,\Omega$:n vastuksen, 3 V:n aktiivisen summerin ja johtimia.

## Turvallisuus ja perehdytys

Ahjon turvallisuusohjeet ovat vielä valmisteilla. Katso aihe [Juottaminen ja elektroniikkatyöskentely](ahjo-turvallisuus.html#elektroniikka), ja noudata opettajan perehdytystä.

Mittaa jännite kytkemällä mittari rinnan mitattavan osan kanssa. Mittaa virta vain kytkemällä mittari sarjaan piiriin. Älä kytke virran mittausalueella olevaa mittaria suoraan pariston napoihin: se on oikosulku ja voi polttaa mittarin sulakkeen.

## Työvaiheet

1. Mittaa pariston jännite pikastartin mukaan.
2. Rakenna piiri: paristokotelo, vastus ja LED sarjaan. Varmista, että LED palaa.
3. Irrota paristo. Siirrä punainen johto mittarin mA-liittimeen ja valitse tasavirran suurin mA-alue.
4. Avaa piiri yhdestä kohdasta ja liitä mittari katkaisukohtaan niin, että virta kulkee sen läpi.
5. Kytke paristo, lue virta ja irrota paristo.
6. Siirrä punainen johto takaisin V-liittimeen.

## Kuvat ja esimerkkikoodi

Vasemmalla mittari mittaa paristokotelon jännitettä rinnalta, oikealla piirin virtaa sarjassa. Koodia ei tarvita.

<svg data-fig="kytkenta"></svg>

## Testaa ja mittaa

Arvio: kesto tunteina on kapasiteetti (mAh) jaettuna virralla (mA). Jos kapasiteetti on esimerkiksi $2000\,\text{mAh}$ ja virta $4\,\text{mA}$, arvio on noin $500\,\text{h}$. Tulos on karkea, sillä pariston todellinen kapasiteetti riippuu virrasta ja lämpötilasta, ja jännite laskee pariston tyhjentyessä.

## Jos jokin ei toimi

| Oire | Todennäköinen syy | Korjaus |
|---|---|---|
| Lukema on negatiivinen | Mittapäät ovat väärin päin | Vaihda mittapäät keskenään. |
| Virta on nolla | Piiri on poikki tai LED väärin päin | Tarkista kytkennät ja LEDin suunta. |
| Virta on nolla, vaikka LED oli kunnossa | Mittarin sulake on palanut tai punainen johto on väärässä liittimessä | Kerro opettajalle. |

## Jatkotehtävä

Vaihda vastus suurempaan, mittaa virta uudelleen ja laske uusi kestoarvio.

## Dokumentoi

Kirjaa jännitteet ja virta yksikköineen, kestoarvio ja yksi syy, miksi todellinen kesto voi poiketa siitä.

## Opettajalle: valmistelu

Tämä on luonnos: ohjetta ei ole vielä kokeiltu Ahjon omilla laitteilla. Liittimien nimet vaihtelevat mittarin mukaan, joten tarkista ne omista mittareista. Tarkista virta-alueen sulakkeet ennen tuntia.

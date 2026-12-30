# FY8: korjauslistan ja ulkoisen arvion käsittely (työjono 110.8)

Haara `claude/korjauslista-fy8`, PR #2120 (luonnos). Osat: A = fy8-1…4, B = fy8-5…8, C = fy8-9…12, D = fy8-13…16, E = esimerkkikoe, Sovella itsenäisesti, rutiinit ja kortit.

"Luettu" tarkoittaa, ettei kohtaa ole laskettu erikseen uudelleen. Katselmointien tila: ks. PR.

Koonnin jälkeen: B:n ja C:n ehdottamia jaettujen tiedostojen muutoksia ei ole (kortit/fy8.json on kurssin oma tiedosto, E muokkasi sitä).

## Muutokset

### Koonnin jälkeen

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| arvion kohta 28 (fy8-8, koordinaattori) | ”kolme merkitsevää numeroa, koska se on lopputuloksen oletustarkkuus.” | fi: ”kolme merkitsevää numeroa. Energiatasot on annettu vähintään neljällä numerolla, joten kolme numeroa on luotettava.” (en ja selkosuomi vastaavasti) | luettu |

### STYLE-FY5-8.md (haara claude/korjauslista-style-fy5-8)

Koordinaattorin pyynnöstä viety haaraan; yhtään tekstikorjausta ei hylätty.

| Kohde | Muutos | Kielet |
| --- | --- | --- |
| fy8-1 inquiry.json | Ei muutosta: kokeiden numerot pidetään kuten B 635:ssä (ydinkoe on Koe 2, valinnainen punaisen valon koe Koe 3, koska se näkyy sivulla viimeisenä). Aiempi vaihto peruttiin ulkoasukatselmoinnin jälkeen. | fi, fi-easy, en |
| fy8-8 solutions.md (rivi 111) | ”Se on vähän pienempi” → ”Fotonin energia on vähän pienempi”. Selkokielessä ja englanniksi subjekti oli jo näkyvissä. | fi |
| fy8-8 solutions.md (L2-09) | Vastaus $2158{,}6\,\text{keV}$ (sama kuin tehtävän vastausavain), perusteluna yhteenlaskun desimaalitarkkuus. | fi, fi-easy, en |
| fy8-10 lesson.md (kolme kohtaa) | ”protonit ja neutronit eivät muutu toisikseen (esimerkiksi …)”: Auringon fuusiossa protoneja muuttuu neutroneiksi. | fi, fi-easy, en |
| Kortit: kosminen inflaatio | Merkitty hypoteesiksi, jota ei ole suoraan havaittu. | fi, en |
| Kortit: fluoresenssi | Lause, jossa aine on tekijänä. | fi, en |
| Kortit: ”Fosforenssi” → ”Fosforesenssi” | Kirjoitusvirhe; tunnus ennallaan. | fi (en oli oikein) |
| Kortit: radioaktiivisuus | Gammahajoaminen ei muuta ydinlajia. | fi, en |

Korteista ei ole selkokielistä tiedostoa.

#### PED-08: valmiit kysymysehdotukset (opettaja päättää; mitään ei lisätty)

Paikka jokaisessa: luvun `exit-ticket.json`, kolmas kysymys (Testaa ja arvioi), kolmeen kieleen. Lähtölipussa ei ole vaihtoehtoja, joten ”palaute” on mallivastaus ja tyypillisen virheen korjaus.

1. **fy8-1** (tavoite: suurin liike-energia ja raja-aallonpituus)
   - Kysymys: ”Natriumlevyn irrotustyö on $2{,}36\,\text{eV}$. Levyä valaistaan valolla, jonka aallonpituus on $400\,\text{nm}$. Laske irtoavien elektronien suurin liike-energia ja levyn raja-aallonpituus.”
   - Vastaus: $E_\text{k,max} = \tfrac{hc}{\lambda} - W = 3{,}10\,\text{eV} - 2{,}36\,\text{eV} = 0{,}74\,\text{eV}$ ja $\lambda_0 = \tfrac{hc}{W} = 525\,\text{nm}$.
   - Palaute: jos raja-aallonpituuteen on käytetty fotonin energiaa $3{,}10\,\text{eV}$, muista, että rajalla fotonin energia on juuri irrotustyö ja liike-energia nolla.
2. **fy8-2** (tavoite: emissio- ja absorptioviivat samalla aallonpituudella)
   - Kysymys: ”Kuuma natriumhöyry lähettää keltaista viivaa $589\,\text{nm}$. Kun hehkulampun valo kulkee viileän natriumhöyryn läpi, spektriin jää tumma viiva samaan kohtaan. Miksi?”
   - Vastaus: Molemmissa on kyse samasta kahden energiatilan erotuksesta, $\tfrac{hc}{\lambda} = 2{,}10\,\text{eV}$. Emissiossa atomi siirtyy ylemmästä tilasta alempaan, absorptiossa alemmasta ylempään.
   - Palaute: viileä höyry ei ”poista väriä”, vaan sen atomit absorboivat fotonit, joiden energia on täsmälleen tilojen erotus, ja lähettävät ne uudelleen satunnaisiin suuntiin.
3. **fy8-6** (tavoite: kynnysjännite virta–jännite-kuvaajasta)
   - Kysymys: ”Punaisen LEDin virta–jännite-kuvaajan suora osa kulkee pisteiden $(2{,}00\,\text{V};\ 6{,}0\,\text{mA})$ ja $(2{,}20\,\text{V};\ 16{,}0\,\text{mA})$ kautta. Määritä kynnysjännite.”
   - Vastaus: Kulmakerroin $50\,\text{mA/V}$. Suora leikkaa jänniteakselin kohdassa $2{,}00\,\text{V} - \tfrac{6{,}0\,\text{mA}}{50\,\text{mA/V}} = 1{,}88\,\text{V}$.
   - Palaute: kynnysjännite ei ole se jännite, jolla virta ensimmäisen kerran poikkeaa nollasta, vaan suoran osan jatkeen ja jänniteakselin leikkauskohta.
4. **fy8-8** (tavoite: energiatasot gammaspektristä)
   - Kysymys: ”Ytimen gammaspektrissä on viivat $200$, $500$ ja $700\,\text{keV}$. Ylimmältä tasolta lähtee ensin $500\,\text{keV}$:n fotoni ja välitasolta sitten $200\,\text{keV}$:n fotoni perustilaan. Kuinka korkealla perustilan yläpuolella tasot ovat, ja mistä $700\,\text{keV}$:n viiva syntyy?”
   - Vastaus: Välitaso $200\,\text{keV}$ ja ylin taso $500\,\text{keV} + 200\,\text{keV} = 700\,\text{keV}$. $700\,\text{keV}$:n fotoni syntyy suorasta siirtymästä ylimmältä tasolta perustilaan.
   - Palaute: viivan energia on kahden tason erotus, ei välttämättä tason energia.

### Kuvien tekstien tummennus (B 1032) ja fy8-9:n hajoamiskäyrä

| Kohde | Muutos | Kielet |
| --- | --- | --- |
| fy8-9 (ydinruudukot, hajoamiskäyrä), fy8-13 (etäisyys, suojaus) | Oranssit tekstit `#e8590c` → `#b84700`; käyrät, pisteet ja viivat ennallaan (opettaja: ”Kyllä, tummenna kaikki”). | fi, fi-easy, en |
| FY8:n koe | ”ekstrapolointi” `#6b7480` → `#5f6874`. | fi, fi-easy, en |
| fy8-9 hajoamiskäyrä | $\tfrac{1}{8}N_0$ oli lähes $\tfrac{1}{4}N_0$:n korkeudella; nyt pystyakselin vieressä omalla katkoviivallaan. Kuvaa korotettu 20 yksikköä, jotta merkinnät mahtuvat erilleen. Opettajalle näytettävä kuvapari: `FY8-kuvat/fy8-9-hajoamiskayra.png`. | fi, fi-easy, en |

### Osa A

Taulukon JSON-rivit näyttävät tiedoston raakatekstin (kenoviivat tuplana).

| kohta | kieli | NYT | UUSI | laskettu/luettu |
|---|---|---|---|---|
| fy8-1 lesson.md | fi | Yksikkö elektronivoltti esitellään tämän luvun lopussa. | Elektronivoltti on energian yksikkö: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$ (yksikköön palataan tämän luvun lopussa). | luettu |
| fy8-1 lesson.md | fi | Jos $hf < W$, elektroni ei irtoa, vaikka fotoneja tulisi kuinka paljon tahansa. | Jos $hf < W$, tavallisella valolla elektroni ei irtoa, vaikka fotoneja tulisi kuinka paljon tahansa. Vain hyvin voimakkaissa laserpulsseissa elektroni voi saada energiaa usealta fotonilta yhtä aikaa. | luettu |
| fy8-1 lesson.md | fi | Kokeissa kirkkaampi valo irrottaa enemmän elektroneja | Kokeissa kirkkaampi samanvärinen valo irrottaa sekunnissa enemmän elektroneja | luettu |
| fy8-1 lesson.md | fi | joten kirkkaampi valo kasvattaa irtoavien elektronien määrää mutta | joten samanvärisen valon kirkastaminen kasvattaa sekunnissa irtoavien elektronien määrää mutta | luettu |
| fy8-1 lesson.md | fi | - Valon intensiteetti määrää irtoavien elektronien määrän, taajuus niiden suurimman liike-energian. | - Samanvärisellä valolla intensiteetti määrää sekunnissa irtoavien elektronien määrän. Taajuus määrää niiden suurimman liike-energian. | luettu |
| fy8-1 exercises/exercises.json | fi | Elektroneja irtoaa enemmän | Elektroneja irtoaa sekunnissa enemmän | luettu |
| fy8-1 kalvot.json | fi | Elektroneja irtoaa enemmän. | Elektroneja irtoaa sekunnissa enemmän. | luettu |
| fy8-1 lesson.md | fi | kirkkaampi valo irrottaa siksi enemmän elektroneja, mutta | kirkkaampi valo irrottaa siksi sekunnissa enemmän elektroneja, mutta | luettu |
| fy8-1 exit-ticket.json | fi | saman värin kirkastaminen lisää vain niiden määrää, | saman värin kirkastaminen lisää vain sekunnissa irtoavien elektronien määrää, | luettu |
| fy8-1 inquiry.json tarkistus-3, kriteeri 4 | fi | Kerron, että nopeampia elektroneja saadaan lyhyemmällä aallonpituudella eli suuremmalla taajuudella. | (poistettu) | luettu |
| fy8-1 lesson.md | en | The unit electronvolt is introduced at the end of this chapter. | The electronvolt is a unit of energy: $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$ (the unit is explained further at the end of this chapter). | luettu |
| fy8-1 lesson.md | en | If $hf < W$, the electron is not released, however many photons arrive. | If $hf < W$, ordinary light does not release the electron, however many photons arrive. Only in very intense laser pulses can an electron get energy from several photons at once. | luettu |
| fy8-1 lesson.md | en | In experiments brighter light releases more electrons, | In experiments brighter light of the same colour releases more electrons per second, | luettu |
| fy8-1 lesson.md | en | brighter light therefore releases more electrons, | brighter light therefore releases more electrons per second, | luettu |
| fy8-1 lesson.md | en | so brighter light increases the number of released electrons but | so making light of one colour brighter increases the number of electrons released per second but | luettu |
| fy8-1 lesson.md | en | - The intensity of the light determines the number of released electrons, and the frequency determines their maximum kinetic energy. | - For light of one colour, the intensity determines the number of electrons released per second. The frequency determines their maximum kinetic energy. | luettu |
| fy8-1 exit-ticket.json | en | making light of the same colour brighter only increases their number once they are released. | making light of the same colour brighter only increases the number released per second, once they are released. | luettu |
| fy8-1 exercises/exercises.json | en | More electrons are released, but | More electrons are released per second, but | luettu |
| fy8-1 exercises/exercises.json | en | More electrons are released and | More electrons are released per second and | luettu |
| fy8-1 kalvot.json | en | More electrons are released. | More electrons are released per second. | luettu |
| fy8-1 inquiry.json tarkistus-3, kriteeri 4 | en | I say that faster electrons are obtained with a shorter wavelength, that is a higher frequency. | (poistettu) | luettu |
| fy8-1 lesson.md | fi-easy | Yksikkö elektronivoltti selitetään tämän luvun lopussa. | Elektronivoltti on energian yksikkö: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$. Yksikkö selitetään tarkemmin tämän luvun lopussa. | luettu |
| fy8-1 lesson.md | fi-easy | Jos $hf < W$, elektroni ei irtoa, vaikka fotoneja tulisi kuinka paljon tahansa. | Jos $hf < W$, tavallisella valolla elektroni ei irtoa, vaikka fotoneja tulisi kuinka paljon tahansa. Vain hyvin voimakkaissa laserpulsseissa elektroni voi saada energiaa usealta fotonilta yhtä aikaa. | luettu |
| fy8-1 lesson.md | fi-easy | Kokeissa kirkkaampi valo irrottaa enemmän elektroneja | Kokeissa kirkkaampi samanvärinen valo irrottaa sekunnissa enemmän elektroneja | luettu |
| fy8-1 lesson.md | fi-easy | Kirkkaampi valo irrottaa siksi enemmän elektroneja | Kirkkaampi valo irrottaa siksi sekunnissa enemmän elektroneja | luettu |
| fy8-1 lesson.md | fi-easy | Siksi kirkkaampi valo kasvattaa irtoavien elektronien määrää, | Siksi saman värisen valon kirkastaminen kasvattaa sekunnissa irtoavien elektronien määrää, | luettu |
| fy8-1 lesson.md | fi-easy | - Valon intensiteetti määrää irtoavien elektronien määrän. Taajuus määrää niiden suurimman liike-energian. | - Samanvärisellä valolla intensiteetti määrää sekunnissa irtoavien elektronien määrän. Taajuus määrää niiden suurimman liike-energian. | luettu |
| fy8-1 exit-ticket.json | fi-easy | Saman värin kirkastaminen lisää vain irtoavien elektronien määrää, | Saman värin kirkastaminen lisää vain sekunnissa irtoavien elektronien määrää, | luettu |
| fy8-1 exercises/exercises.json | fi-easy | Elektroneja irtoaa enemmän | Elektroneja irtoaa sekunnissa enemmän | luettu |
| fy8-1 inquiry.json tarkistus-3, kriteeri 4 | fi-easy | Kerron, että nopeampia elektroneja saadaan lyhyemmällä aallonpituudella eli suuremmalla taajuudella. | (poistettu) | luettu |
| fy8-2 exercises/solutions.md | fi | $173\,\text{nm}$:n mittausalueeseen | $172\,\text{nm}$:n mittausalueeseen | laskettu |
| fy8-2 lesson.md | fi | sinivihreä ja violetti."> | sinivihreä, violetti ja vaalea violetti."> | luettu |
| fy8-2 lesson.md | fi | Kuuman ohuen kaasun valossa on vain muutama kirkas väri. | Kuuman ohuen atomikaasun valossa on vain muutama kirkas väri (molekyylikaasun spektrissä voi olla myös leveämpiä kaistoja). | luettu |
| fy8-2 lesson.md | fi | Kuuma ohut kaasu antaa emissiospektrin | Kuuma ohut atomikaasu antaa emissiospektrin | luettu |
| fy8-2 kalvot.json | fi | **Emissiospektri:** kuuma ohut kaasu. | **Emissiospektri:** kuuma ohut atomikaasu. | luettu |
| fy8-2 lesson.md | fi | ja lähettää heti pidempiaaltoista näkyvää valoa. Korostus | ja lähettää yleensä heti pidempiaaltoista näkyvää valoa. Korostus | luettu |
| fy8-2 lesson.md | fi | Lähetetyn fotonin energia on pienempi kuin | Lähetetyn fotonin energia on yleensä pienempi kuin | luettu |
| fy8-2 lesson.md | fi | lyhytaaltoista valoa ja lähettää pidempiaaltoista, koska | lyhytaaltoista valoa ja lähettää yleensä pidempiaaltoista, koska | luettu |
| fy8-2 kalvot.json | fi | ja lähettää heti pidempiaaltoista näkyvää valoa. | ja lähettää yleensä heti pidempiaaltoista näkyvää valoa. | luettu |
| fy8-2 kalvot.json | fi | Lähetetyn fotonin energia on pienempi | Lähetetyn fotonin energia on yleensä pienempi | luettu |
| fy8-2 exercises/solutions.md | en | measuring range of $173\,\text{nm}$ | measuring range of $172\,\text{nm}$ | laskettu |
| fy8-2 lesson.md | en | blue-green and violet."> | blue-green, violet and pale violet."> | luettu |
| fy8-2 lesson.md | en | The light of a hot, thin gas has only a few bright colours. | The light of a hot, thin gas of single atoms has only a few bright colours (the spectrum of a gas of molecules can also have broader bands). | luettu |
| fy8-2 lesson.md | en | A hot, thin gas gives an emission spectrum | A hot, thin gas of atoms gives an emission spectrum | luettu |
| fy8-2 kalvot.json | en | **Emission spectrum:** a hot, thin gas. | **Emission spectrum:** a hot, thin gas of atoms. | luettu |
| fy8-2 lesson.md | en | and at once emits longer-wavelength visible light. The ink | and usually at once emits longer-wavelength visible light. The ink | luettu |
| fy8-2 lesson.md | en | The energy of the emitted photon is smaller than | The energy of the emitted photon is usually smaller than | luettu |
| fy8-2 lesson.md | en | short-wavelength light and emits longer-wavelength light, because | short-wavelength light and usually emits longer-wavelength light, because | luettu |
| fy8-2 kalvot.json | en | and at once emits longer-wavelength visible light. | and usually at once emits longer-wavelength visible light. | luettu |
| fy8-2 kalvot.json | en | The energy of the emitted photon is smaller, | The energy of the emitted photon is usually smaller, | luettu |
| fy8-2 exercises/solutions.md | fi-easy | $173\,\text{nm}$:n mittausalueeseen | $172\,\text{nm}$:n mittausalueeseen | laskettu |
| fy8-2 lesson.md | fi-easy | Kuuma ohut kaasu antaa toisenlaisen spektrin. Sen valossa | Kuuma ohut atomikaasu antaa toisenlaisen spektrin. Atomikaasussa on erillisiä atomeja. Molekyylikaasun spektrissä voi olla myös leveämpiä kaistoja. Atomikaasun valossa | luettu |
| fy8-2 lesson.md | fi-easy | Kuuma ohut kaasu antaa emissiospektrin | Kuuma ohut atomikaasu antaa emissiospektrin | luettu |
| fy8-2 lesson.md | fi-easy | Aine lähettää heti pidempiaaltoista näkyvää valoa. | Aine lähettää yleensä heti pidempiaaltoista näkyvää valoa. | luettu |
| fy8-2 lesson.md | fi-easy | Lähetetyn fotonin energia on pienempi kuin absorboidun. | Lähetetyn fotonin energia on yleensä pienempi kuin absorboidun. | luettu |
| fy8-2 lesson.md | fi-easy | lyhytaaltoista valoa ja lähettää pidempiaaltoista valoa, koska | lyhytaaltoista valoa ja lähettää yleensä pidempiaaltoista valoa, koska | luettu |
| fy8-2 meta.json | fi-easy | ja lähettää heti pidempiaaltoista näkyvää valoa | ja lähettää yleensä heti pidempiaaltoista näkyvää valoa | luettu |
| fy8-3 inquiry.json | fi | orkealla viritystilassa | orkeassa viritystilassa | luettu |
| fy8-3 lesson.md | fi | mikä on merkitty katkoviivalla. | mikä on merkitty energia-akselin katkomerkillä. | luettu |
| fy8-3 lesson.md | fi | Atomi absorboi fotonin vain, jos fotonin energia on täsmälleen jonkin tasoparin erotus: elektroni siirtyy silloin ylemmälle tasolle. | Sidottu atomi absorboi fotonin vain, jos fotonin energia vastaa mahdollisen siirtymän energiaeroa eli kahden tason erotusta: elektroni voi silloin siirtyä ylemmälle tasolle. | luettu |
| fy8-3 exercises/solutions.md | fi | joten $365{,}3\,\text{THz}$ pyöristetään ylöspäin. | joten $365{,}3\,\text{THz}$ pyöristetään ylöspäin: $365\,\text{THz}$ ei vielä riittäisi. | laskettu |
| fy8-3 lesson.md | en | has been shortened, marked with a dashed line. | has been shortened, marked with a break mark on the energy axis. | luettu |
| fy8-3 lesson.md | en | An atom absorbs a photon only if the energy of the photon is exactly the difference between some pair of levels: the electron then moves to the higher level. | A bound atom absorbs a photon only if the energy of the photon matches the energy difference of a possible transition, that is the difference between two levels: the electron can then move to the higher level. | luettu |
| fy8-3 exercises/solutions.md | en | so $365.3\,\text{THz}$ is rounded up. | so $365.3\,\text{THz}$ is rounded up: $365\,\text{THz}$ would not yet be enough. | laskettu |
| fy8-3 figures.json (alt-tekstin avain ja käännös) | en | marked with a dashed line. | marked with a break mark on the energy axis. | luettu |
| fy8-3 inquiry.json | fi-easy | orkealla viritystilassa | orkeassa viritystilassa | luettu |
| fy8-3 lesson.md | fi-easy | ja se on merkitty katkoviivalla. | ja se on merkitty energia-akselin katkomerkillä. | luettu |
| fy8-3 lesson.md | fi-easy | Atomi absorboi fotonin vain, jos fotonin energia on täsmälleen jonkin tasoparin erotus. Silloin elektroni siirtyy ylemmälle tasolle. | Sidottu atomi absorboi fotonin vain, jos fotonin energia vastaa mahdollisen siirtymän energiaeroa. Se tarkoittaa kahden tason erotusta. Silloin elektroni voi siirtyä ylemmälle tasolle. | luettu |
| fy8-3 exercises/solutions.md | fi-easy | Siksi $365{,}3\,\text{THz}$ pyöristetään ylöspäin. | Siksi $365{,}3\,\text{THz}$ pyöristetään ylöspäin. Taajuus $365\,\text{THz}$ ei vielä riittäisi. | laskettu |
| fy8-3 figures.json (alt-tekstin avain ja käännös) | fi-easy | ja se on merkitty katkoviivalla. | ja se on merkitty energia-akselin katkomerkillä. | luettu |
| lessons/FY8/fy8-3/figures.py | (koodi) | mikä on merkitty katkoviivalla.  | mikä on merkitty energia-akselin katkomerkillä.  | luettu |
| fy8-4 lesson.md | fi | $\sqrt{2000} \approx 44$ | $\sqrt{2000} \approx 45$ | laskettu |
| fy8-4 exercises/exercises.json | fi | että jokainen fotoni kulkee tunnetusti vain toisen raon kautta. | että jokainen fotoni kulkisi vain toisen, tunnistettavissa olevan raon kautta. | luettu |
| fy8-4 exercises/solutions.md | fi | eikä se voi syntyä siitä, että fotoni kulkee tunnetusti vain toisen raon kautta. | eikä se voi syntyä, jos jokaisen fotonin tiedetään kulkevan vain toisen raon kautta. | luettu |
| fy8-4 exercises/exercises.json | fi | fotoni sironnee suoraan takaisin | fotoni siroaa suoraan takaisin | luettu |
| fy8-4 exercises/exercises.json | fi | \\overline{p}_e | \\overline{p}_\\text{e} | luettu |
| fy8-4 exercises/solutions.md | fi | \overline{p}_e | \overline{p}_\text{e} | luettu |
| fy8-4 lesson.md | fi | osumia tulee paljon, ja tummissa raidoissa niitä ei juuri tule. | osumia tulee paljon, ja tummissa raidoissa niitä ei juuri tule. Valolla kyse on sähkömagneettisen aallon intensiteetistä. Elektronilla todennäköisyyden antaa aaltofunktion $\psi$ itseisarvon neliö $\|\psi\|^2$, ei aaltofunktio itse. | luettu |
| fy8-4 lesson.md | fi | lähes vapaalle elektronille, joka lähtee liikkeelle. | lähes vapaalle elektronille. Mallissa elektroni on aluksi levossa, ja törmäyksessä se lähtee liikkeelle. | luettu |
| fy8-4 lesson.md | fi | Koska jokainen fotoni tuo energian $hf$, sekunnissa kulkevien fotonien lukumäärä on | Kun kaikilla fotoneilla on sama taajuus, kuten laserin valossa likimain, jokainen fotoni tuo energian $hf$. Silloin sekunnissa kulkevien fotonien lukumäärä keskimääräisellä teholla $P$ on | luettu |
| fy8-4 lesson.md | en | $\sqrt{2000} \approx 44$ | $\sqrt{2000} \approx 45$ | laskettu |
| fy8-4 exercises/exercises.json | en | \\overline{p}_e | \\overline{p}_\\text{e} | luettu |
| fy8-4 exercises/solutions.md | en | \overline{p}_e | \overline{p}_\text{e} | luettu |
| fy8-4 lesson.md | en | many hits arrive, and in the dark fringes hardly any. | many hits arrive, and in the dark fringes hardly any. For light this is the intensity of the electromagnetic wave. For an electron the probability is given by the square of the magnitude $\|\psi\|^2$ of its wave function $\psi$, not by the wave function itself. | luettu |
| fy8-4 lesson.md | en | to an almost free electron, which starts to move. | to an almost free electron. In the model the electron is initially at rest, and the collision sets it moving. | luettu |
| fy8-4 lesson.md | en | Because each photon brings the energy $hf$, the number of photons passing per second is | When all the photons have the same frequency, as is approximately true for laser light, each photon brings the energy $hf$. The number of photons passing per second at an average power $P$ is then | luettu |
| fy8-4 lesson.md | fi-easy | $\sqrt{2000} \approx 44$ | $\sqrt{2000} \approx 45$ | laskettu |
| fy8-4 exercises/exercises.json | fi-easy | fotoni sironnee suoraan takaisin | fotoni siroaa suoraan takaisin | luettu |
| fy8-4 exercises/exercises.json | fi-easy | \\overline{p}_e | \\overline{p}_\\text{e} | luettu |
| fy8-4 exercises/solutions.md | fi-easy | \overline{p}_e | \overline{p}_\text{e} | luettu |
| fy8-4 lesson.md | fi-easy | Tummissa raidoissa osumia ei juuri tule. | Tummissa raidoissa osumia ei juuri tule. Valolla kyse on sähkömagneettisen aallon intensiteetistä. Elektronia kuvaa aaltofunktio $\psi$. Todennäköisyyden antaa sen itseisarvon neliö $\|\psi\|^2$, ei aaltofunktio itse. | luettu |
| fy8-4 lesson.md | fi-easy | lähes vapaalle elektronille, ja elektroni lähtee liikkeelle. | lähes vapaalle elektronille. Mallissa elektroni on aluksi levossa. Törmäyksessä se lähtee liikkeelle. | luettu |
| fy8-4 lesson.md | fi-easy | Jokainen fotoni tuo energian $hf$. Siksi sekunnissa kulkevien fotonien lukumäärä on | Oletetaan, että kaikilla fotoneilla on sama taajuus. Laserin valossa näin on likimain. Silloin jokainen fotoni tuo energian $hf$. Sekunnissa kulkevien fotonien lukumäärä keskimääräisellä teholla $P$ on | luettu |

### Osa B

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| 5-13 fi | (ei perustelua esimerkillä) | joten $364{,}70\,\text{nm}$ pyöristetään alaspäin: esimerkiksi $365\,\text{nm}$:n fotonin energia ei enää riittäisi. | laskettu: 365 nm = 3,3973 eV < 3,40 eV |
| 5-13 selko | | Siksi ... pyöristetään alaspäin. Esimerkiksi $365\,\text{nm}$:n fotonin energia ei enää riittäisi. | |
| 5-13 en | | a photon of $365\,\text{nm}$, for example, would no longer have enough energy. | |
| 5-22 fi | $\lambda = 365\,\text{nm}$ | ja $\lambda = 364\,\text{nm}$. Raja $364{,}70\,\text{nm}$ on pyöristetty alaspäin, kuten kuorelta $n = 2$ irrottavan fotonin suurin aallonpituus. | laskettu |
| 5-22 selko | 365 | Raja $364{,}70\,\text{nm}$ on pyöristetty alaspäin. Sama luku on kuorelta $n = 2$ irrottavan fotonin suurin aallonpituus. | |
| 5-22 en | 365 | The limit $364.70\,\text{nm}$ is rounded down, like the greatest wavelength of a photon that removes an electron from the shell $n = 2$. | |
| 5-15 (fi, en, selko) | 1,60 m ja 0,533 m | 1,6 m; 0,80 m; 0,53 m (välitulos 0,5333 säilyy) | laskettu |
| 5-6 fi | Bohrin malliin radan verrattuna | Bohrin mallin rataan verrattuna | luettu |
| 5-21 fi | ulkoosan | ulko-osan | luettu |
| 6-16 (fi, en, selko) | $(6{,}4 \pm 0{,}3)$ | $(6{,}38 \pm 0{,}34)$ (en desimaalipiste) | laskettu: 6,376 ± 0,336, väli 6,04–6,71 |
| 6 teoria, tehtävät, tutkimus (fi, selko) | eri värisen; eri väristä; virta-jännitekuvaajasta | erivärisen; eriväristä; virta–jännite-kuvaajasta | luettu |
| 6 teoria fi | (puuttui) | Kynnys ei ole tarkka raja: hieman sen alapuolellakin kulkee pieni virta, ja LED voi hehkua heikosti. | |
| 6 teoria selko | | Kynnys ei ole tarkka raja. Jo hieman sen alapuolella kulkee pieni virta, ja LED voi hehkua heikosti. | |
| 6 teoria en | | The threshold is not a sharp limit: a small current flows already a little below it, and the LED may glow faintly. | |
| 6 tiivistelmä fi (en, selko vastaavasti) | LED alkaa johtaa ja säteillä, kun jännite saavuttaa kynnysjännitteen: | LEDin virta ja valo kasvavat jyrkästi, kun jännite saavuttaa kynnysjännitteen (raja ei ole tarkka): | en: The current and light of an LED grow steeply when the voltage reaches the threshold voltage (the limit is not sharp): |
| 6 tutkimus fi | virtaa vasta; ennen kuin LED voi säteillä; fotoneja voi syntyä vasta | selvää virtaa vasta; ennen kuin LED säteilee selvästi; fotoneja syntyy runsaasti vasta | en: a clear current flows; emits light clearly; in large numbers only when. selko: Fotoneja syntyy siis runsaasti vasta |
| 6-6 (L1-06) vaihtoehto, vastaus, palaute, mallivastaus fi | Fotoni voi syntyä vasta, kun...; pienemmällä jännitteellä fotonia ei synny | Fotoneja syntyy runsaasti vasta, kun elektronin saama energia $eU$ on likimain fotonin energian $hf$ suuruinen. Selvästi pienemmällä jännitteellä fotoneja syntyy hyvin vähän. | en: Photons are produced in large numbers only when...; very few photons. selko vastaavasti (paljon) |
| 6-9 tehtävä fi | Arvioi, kuinka suuri jännite LEDiin on vähintään kytkettävä, jotta se alkaa säteillä. | Arvioi LEDin kynnysjännite mallilla $eU_\text{k} = \tfrac{hc}{\lambda}$. | en: Estimate the threshold voltage of the LED with the model ... (ratkaisun Kysytty ja Periaate samoin); vastaus 2,64 V ennallaan |
| 7-2 fi | kolme merkitsevää numeroa kuten vakioissa; ... | kolme merkitsevää numeroa: aallonpituus $1550\,\text{nm}$ on annettu vähintään kolmella. | en ja selko samoin |
| 7-22c (kaikki) | 2,0354 ja 1,8566 (·10^-19 J) | 2,0353 ja 1,8565 | laskettu; erotus ja 1,44 W ennallaan |
| 7 Esimerkki 2 fi | fotonivirta; Helium-neonlaserin neon-atomi | fotonien määrä sekunnissa; Helium–neonlaserin neonatomi (myös kuvateksti) | en: number of photons per second |
| 7-16 fi (tehtävä, ratkaisu) | fotonivuo | sekunnissa lähtevien fotonien määrä (b, c ja ratkaisu kirjoitettu sen mukaan) | en: number of photons per second; selko samoin (fotonivuon määritelmävirke poistui) |
| 7-23 fi | sovituksen hajonta (toleranssi 6 %) ei tue useampaa; eivät ole vastauslaatikkoon | koska pisteiden hajonnan vuoksi sovitetun suoran kulmakerroin tunnetaan vain noin kahden numeron tarkkuudella; eivät kuulu vastauslaatikkoon | en: because the scatter of the points means that the slope of the fitted line is known only to about two figures. selko: koska mittauspisteet hajoavat. Siksi suoran kulmakerroin tunnetaan vain noin kahden numeron tarkkuudella. |
| 7-19 fi | ...pienempi energia ei riitä inversioon. | ...pienempi energia, esimerkiksi $1{,}8\,\text{J}$, ei riitä inversioon. | en: for example $1.8\,\text{J}$; laskettu 1,8 < 1,806 |
| 7 Esimerkki 3 (siirtotehtävä) fi | (96,3 W → 97 W) | (...): $96\,\text{W}$:n jäähdytys ei riittäisi. | en: cooling of $96\,\text{W}$ would not be enough. selko samoin |
| 7 teoria fi | sama kulkusuunta ja sama vaihe | sama kulkusuunta, sama polarisaatio ja sama vaihe (teoria, tiivistelmä, kalvo) | en: same polarisation; selko samoin |
| 7 teoria fi | koska fotonit syntyvät samassa siirtymässä | koska fotonit syntyvät samassa siirtymässä ja stimuloitu emissio vahvistaa peilien välissä samaa valoaaltoa (myös kalvo) | en/selko vastaavasti |
| 7 teoria ja 7-9 väite fi | koska jokainen stimuloitu fotoni kopioi ... vaiheen | koska stimuloitu emissio vahvistaa valoa samassa vaiheessa | en: because stimulated emission amplifies light in the same phase. selko samoin |
| 7 teoria fi | Valo vahvistuu vain, jos... N2 > N1 | Tämän luvun mallissa valo vahvistuu vain, jos ... | en: In the model of this chapter, ... selko: Tässä luvussa käytetään yksinkertaista mallia. Siinä ... |
| 8 teoria fi | Tyttärytimen | Tytärytimen (myös selko: "Tytärytimen alkuaineen näet ...") | en kunnossa |
| 8 Esimerkki 3 (siirtotehtävä) fi | jotka kumpikin kasvattavat sitä yhdellä | joista kukin kasvattaa sitä yhdellä | selko: ja jokainen niistä kasvattaa järjestyslukua yhdellä; en "each" kunnossa |

### Osa C

(Kieli: fi ellei mainittu; en ja selko omilla riveillään. LaTeX kuten lähteessä.)

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| 9 lesson, puoliintumisaika (fi) | aika, jonka kuluessa puolet näytteen hajoamattomista ytimistä hajoaa. | aika, jonka kuluessa näytteen hajoamattomista ytimistä hajoaa keskimäärin puolet: yksittäinen ydin hajoaa sen aikana todennäköisyydellä $\tfrac{1}{2}$. | luettu |
| en | the time in which half of the undecayed nuclei of a sample decay. | the time in which on average half of the undecayed nuclei of a sample decay: a single nucleus decays during it with the probability $\tfrac{1}{2}$. | luettu |
| selko | puolet näytteen hajoamattomista ytimistä hajoaa. | näytteen hajoamattomista ytimistä hajoaa keskimäärin puolet. Yksittäinen ydin hajoaa sen aikana todennäköisyydellä $\tfrac{1}{2}$. | luettu |
| 9 tiivistelmä (3 kieltä) ja kalvo "Puoliintumisaika" (fi, en) | puolet ... hajoaa / half ... decay | (keskimäärin puolet) / on average half | luettu |
| 9 lesson, λ (fi) | Kun ytimiä on $N$, sekunnissa hajoaa keskimäärin $\lambda N$ ydintä, joten aktiivisuus on | Kun $\lambda \Delta t$ on paljon pienempi kuin $1$, yksittäinen ydin hajoaa lyhyessä ajassa $\Delta t$ todennäköisyydellä, joka on likimain $\lambda \Delta t$. Kun ytimiä on $N$, hajoamisia tapahtuu aikayksikössä keskimäärin $\lambda N$, joten aktiivisuus on | luettu |
| en | When there are $N$ nuclei, on average $\lambda N$ nuclei decay per second, so ... | When $\lambda \Delta t$ is much smaller than $1$, a single nucleus decays in a short time $\Delta t$ with a probability that is approximately $\lambda \Delta t$. When there are $N$ nuclei, on average $\lambda N$ decays happen per unit of time, so ... | luettu |
| selko | ... sekunnissa hajoaa keskimäärin $\lambda N$ ydintä. Siksi ... | (kuten fi, "suunnilleen", "Siksi aktiivisuus on") | luettu |
| 9-04 ratkaisu, periaate (fi) | Jokainen ydin hajoaa sekunnissa todennäköisyydellä $\lambda$, joten $N$ ytimestä hajoaa sekunnissa keskimäärin $\lambda N$. | Hajoamisvakio $\lambda$ on ytimen hajoamistodennäköisyys aikayksikköä kohti, joten $N$ ytimen joukossa tapahtuu keskimäärin $\lambda N$ hajoamista sekunnissa, kun $\lambda$ on yksikössä $\tfrac{1}{\text{s}}$. | luettu |
| en / selko | Every nucleus decays in a second with probability λ | The decay constant $\lambda$ is the probability per unit of time ... / (selko kuten fi) | luettu |
| 9-10 ratkaisu, järkevyys (fi) | ... $\approx 0{,}09$ eli $9\,\%$ jäljellä olevista. Koska $0{,}91^{8} \approx 0{,}47$ | ... noin $8\,\%$ jäljellä olevista, koska $1 - e^{-86\,400 \cdot 10^{-6}} \approx 0{,}083$. Koska $0{,}917^{8} \approx 0{,}50$ (en ja selko samoin) | laskettu (0,0828; 0,917^8 = 0,50). Vanha luku oli väärä |
| 9-16 tehtävä c (fi) | Pulssimäärän satunnaishajonta on suuruudeltaan $\pm\sqrt{N}$. | Pulssimäärän keskihajonta on noin $\sqrt{N}$, joten tulos ilmoitetaan muodossa $N \pm \sqrt{N}$. | luettu |
| en | The random scatter of a pulse count has the size $\pm\sqrt{N}$. | The standard deviation of a pulse count is about $\sqrt{N}$, so the result is given as $N \pm \sqrt{N}$. | |
| selko | Vaihtelun suuruus on $\pm\sqrt{N}$. | Vaihtelua kuvaava keskihajonta on noin $\sqrt{N}$. Siksi tulos ilmoitetaan muodossa $N \pm \sqrt{N}$. | |
| 9-16 ratkaisu, lisäys (3 kieltä) | (puuttui) | Pulssitaajuudessa sama hajonta on $18{,}4 : 10\,\text{s} \approx 1{,}8\,\tfrac{1}{\text{s}}$. | laskettu |
| 9-20 ratkaisu (fi) | Kerroin 4,4 on yli $3$, joten suuruusluokka on $10^{4}\,\text{Bq}$. | Suuruusluokan raja on noin $3$ ($\sqrt{10} \approx 3{,}2$; luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). Kerroin 4,4 on sitä suurempi, joten suuruusluokka on $10^{4}\,\text{Bq}$. (en: chapter *Physics as a science and the scales of the universe*; selko samoin) | laskettu A = 4,43 kBq |
| 10-05 lähtöarvo, ennakkotesti "Deuteriumytimen sidosenergia" (inquiry, 3 kieltä) | $E_\text{B} = 2{,}224\,\text{MeV}$ | $2{,}225\,\text{MeV}$ | laskettu 2,22457 MeV |
| 10-05 vastaus + ratkaisu + answers.py | 2,388; Δm = 0,0023876 u | **2,389**; 0,0023886 u (toleranssi 2 % ennallaan, vanha 2,388 hyväksytään yhä) | laskettu |
| 10-09 ratkaisu | $0{,}002388182\,\text{u}$ | $0{,}002388183\,\text{u}$ (energia 2,2246 ennallaan) | laskettu |
| 10-18 ratkaisu | $= 1809\,\text{MeV}$ | $\approx 1{,}8 \cdot 10^{3}\,\text{MeV}$ | laskettu 1808,8 |
| 10 lesson beetakaavat (3 kieltä) | $M(\text{X})$, $M(\text{Y})$, $m_e$ | $m(\text{X})$, $m(\text{Y})$, $m_\text{e}$ | luettu |
| 10-23 b ratkaisu | a ja b $173{,}28$; b-rivit 1173,97; 783,20; 1783,89 | a $173{,}279$, b $173{,}277$; rivit 1173,966; 783,196; 1783,885; vastaukseen lisätty: "kolmannessa desimaalissa tulokset eroavat: a) $173{,}279\,\text{MeV}$ ja b) $173{,}277\,\text{MeV}$." (3 kieltä) | laskettu |
| 10-25 b toleranssi (exercises.json, 3 kieltä) | 0.15 | **0.25** | laskettu: lukemat ±0,1 antavat 164,5…258,5 (±22 %) |
| 10-25 ratkaisu (fi) | Vastaus hyväksytään noin $\pm 15\,\%$ tarkkuudella, koska erotukseen vaikuttaa kummankin lukeman $\pm 0{,}1\,\text{MeV}$ virhe. | Vastaus hyväksytään noin $\pm 25\,\%$ tarkkuudella, koska kummankin lukeman $\pm 0{,}1\,\text{MeV}$ virhe voi muuttaa erotuksen välille $0{,}7$–$1{,}1\,\text{MeV}$ eli $Q$:n välille $160$–$260\,\text{MeV}$. (en ja selko vastaavasti) | laskettu |
| 10 lesson, huippu (fi) | Arvo on suurin, noin $8{,}8\,\text{MeV}$, rauta-56:n ja nikkeli-62:n kohdalla. | Arvo on suurin nikkeli-62:lla, noin $8{,}8\,\text{MeV}$, ja rauta-56 on aivan huipun lähellä. (en, selko vastaavasti) | luettu (8,795 vs 8,790) |
| 10 sidosenergiakuvaajan alt (figures.py, lesson, en/selko figures.json) | suurin noin 8,8 MeV rauta-56:n ja nikkeli-62:n kohdalla | suurin, noin 8,8 MeV, nikkeli-62:lla (rauta-56 on aivan lähellä) | vain alt-teksti, piirros ei muutu |
| 10 kalvo (fi, en) | Suurin ... on **rauta-56:lla ja nikkeli-62:lla**. | Suurin ... on **nikkeli-62:lla**; **rauta-56** on aivan lähellä. | luettu |
| 10-08 tehtävänanto | on suurin rauta-56:n ja nikkeli-62:n ytimillä. | on suurin nikkeli-62:n ytimillä, ja rauta-56:lla se on lähes yhtä suuri. (en, selko vastaavasti; ratkaisun Kysytty ja Mallivastaus samoin) | luettu |
| 10-16 tehtävä + ratkaisu | Rauta-56 on sidosenergiakäyrän huipulla nikkeli-62:n kanssa; "... kuin huipun tiiviimmin sidotuilla ytimillä"; "rautaytimiä yhdistettäisiin" | Rauta-56 on aivan sidosenergiakäyrän huipun lähellä (suurin arvo on nikkeli-62:lla); "... kuin nikkeli-62:ssa"; "rautaydin yhdistettäisiin" (3 kieltä) | luettu |
| 10-10 (rauta-56) ratkaisun järkevyys | Rauta-56 on sidosenergian kuvaajan huipulla | aivan ... huipun lähellä (3 kieltä) | luettu |
| 11-06 ratkaisu (fi) | Hidastin ei poista neutroneja eikä siirrä lämpöä: ensin mainittu on säätösauvojen ja jälkimmäinen jäähdytteen tehtävä. | Hidastimen tehtävä on hidastaa neutroneja. Neutronien poistaminen on säätösauvojen tehtävä. Kevytvesireaktorissa sama vesi toimii myös jäähdytteenä, mutta lämmön siirto ei ole syy siihen, että neutroneja hidastetaan. (en, selko vastaavasti) | luettu |
| 11 lesson, inquiry, lähtölippu (fi, selko) | vetyytimiin / vetyytimet | vety-ytimiin / vety-ytimet | luettu |
| 11 lesson + kalvo (fi, en; selko lesson) | Rauta-56 on kuvaajan huipulla | Rauta-56 on aivan kuvaajan huipun lähellä | luettu |
| 11 kuvaajan alt (figures.py, lesson, figures.json) | korkeimmillaan raudan kohdalla / highest at iron | korkeimmillaan raudan ja nikkelin kohdalla / highest around iron and nickel | alt-teksti |
| 12 Ydinajatus (fi, selko) | joten kirkaskaan valo ei ionisoi vettä. | joten yksittäinen näkyvän valon fotoni ei pysty ionisoimaan vesimolekyyliä, vaikka valo olisi kirkasta. | luettu |
| en | so even bright light does not ionise water. | so a single visible-light photon cannot ionise a water molecule, even if the light is bright. | |
| 12 tiivistelmä (fi) | näkyvä valo ei ionisoi, röntgen- ja gammasäteily ionisoivat. | näkyvän valon fotoni ei ionisoi, röntgen- ja gammafotonit ionisoivat. (en, selko) | luettu |
| 12-mikroaaltotehtävä, periaate | Fotonien määrä eli säteilyn teho ei auta, | Tässä mallissa fotonien määrä eli säteilyn teho ei auta, (3 kieltä) | luettu |
| sama, vastaus (fi) | joten tehokaskaan mikroaaltosäteily ei ionisoi: se vain lämmittää ainetta | joten mikroaaltofotoni ei ionisoi sitä, vaikka säteily olisi tehokasta: säteily lämmittää ainetta (en, selko) | luettu |
| 12 Kaava, μ (fi), lisäys | (puuttui) | Yhtälö kuvaa kapeaa säteilykeilaa, jossa sironneita fotoneita ei juuri osu mittariin, ja $\mu$ on vakio tietylle aineelle ja fotonien energialle. | luettu |
| en | | The equation describes a narrow beam, where hardly any scattered photons reach the meter, and $\mu$ is constant for a given material and photon energy. | |
| selko | | Yhtälö kuvaa kapeaa säteilykeilaa, jossa sironneita fotoneita ei juuri osu mittariin. Kerroin $\mu$ on vakio tietylle aineelle ja fotonien energialle. | |
| 12 tiivistelmä | gammasäteily vaimenee ... | kapea gammasäde vaimenee ... / a narrow gamma beam ... | luettu |
| 12-14 ratkaisu | $14{,}4\,\% : 3{,}16 = 4{,}5\,\%$ | $14{,}37\,\% : 3{,}162 = 4{,}5\,\%$ (3 kieltä) | laskettu |
| 12-17 ratkaisu (fi) | ei lähelläkään tätä. | ei ole lähelläkään tätä. | luettu |

### Osa D

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| fy8-13 siirto (numeric) | työ kestää 15 min; 0,25 h | fi ja selko: 15,0 min; 0,250 h (vastaus 12,5 µSv ennallaan); en: 15.0 min; 0.250 h | laskettu |
| fy8-13 sievert-kirjoitusasu (inquiry, kalvot, exit-ticket, selko meta) | sievertteinä; mikrosieverttiä | sieverteinä; exit-ticket "… efektiivisellä annoksella sievertinä?"; mikrosievertiä (vain fi/selko) | luettu |
| fy8-13 etäisyyskuvan alt (lesson.md, figures.py, figures.json) | neljä säderajaa | fi: kaksi säderajaa; en: two boundary rays; selko: "Siitä leviää oikealle kaksi katkoviivaa, säteiden reunat." | katsottu webp |
| fy8-13 testin kohta 2, lukutarkkuus | noin 0,2 cm | noin 0,5 cm (sama kuin tehtävässä L2-10), kaikki kielet | luettu |
| fy8-13 L1-09 (suuruusluokka) | Kerroin 4,2 on yli 3 … / Siis noin 10³ J | fi: Kerroin 4,2 on yli noin 3, … Raja on √10 ≈ 3,2 (luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*). ja "Kerroin 4 on yli rajan √10 ≈ 3,2, joten suuruusluokka on noin 10³ J." Palautteessa "yli noin 3 (√10 ≈ 3,2)". Vastaava en ja selko. Avain ennallaan. | laskettu |
| fy8-14 tutkimustaulukko | 60 keV: 1,6 %; 100 keV: 3,3 % | 1,7 %; 3,4 % (kaikki kielet; lesson-answers.py laskee nyt näytetyistä d½-arvoista) | laskettu 0,5^(20/3,4) = 1,70 %, 0,5^(20/4,1) = 3,40 % |
| fy8-14 L1-02 tarkkuusperustelu | kaksi numeroa, koska 600 MBq on annettu kahden tai kolmen numeron tarkkuudella | fi/selko: "kaksi merkitsevää numeroa. Aktiivisuuden 600 MBq loppunollat voivat olla merkitseviä tai eivät, joten tulosta ei ilmoiteta tätä tarkemmin." en: "two significant figures. The final zeros of 600 MBq may or may not be significant, so the result is not stated more precisely than this." Vastaus ennallaan | luettu |
| fy8-14 siirto, perustelu | koska 300 MBq ja 110 min on kolme merkitsevää numeroa | "kun arvojen 300 MBq ja 110 min loppunollat tulkitaan tässä merkitseviksi"; en: "when the final zeros … are here taken as significant". 772 MBq ennallaan | luettu |
| fy8-14 L3-04 ja inquiry | millisievertteinä; sievertteinä | millisieverteinä; sieverteinä | luettu |
| fy8-14 PET-teoria | kaksi vastakkaista ilmaisinta … janalla; "… janoja kertyy miljoonia, ne leikkaavat tiheimmin … ja tietokone laskee niistä kuvan" | fi: "Kun renkaan eri puolilla olevat kaksi ilmaisinta havaitsevat …" + "…janalla, niin sanotulla havaintolinjalla." + "Varsinainen kuva syntyy vasta, kun tietokone rekonstruoi sen laskennallisesti miljoonista havaintolinjoista. Yksinkertaistetusti: linjoja kulkee tiheimmin siellä, missä merkkiainetta on eniten, mutta yksittäiset linjat eivät yleensä leikkaa toisiaan tarkasti yhdessä pisteessä." | luettu |
| | | en: "…two detectors on different sides of the ring…", "…the so-called line of response.", "The actual image is formed only when a computer reconstructs it from millions of lines of response. In simplified terms, the lines run most densely where there is the most tracer, but individual lines generally do not cross exactly at one point." | |
| | | selko: "Tätä janaa sanotaan havaintolinjaksi." + "Varsinainen kuva syntyy vasta, kun tietokone laskee sen miljoonista havaintolinjoista. Yksinkertaisesti sanottuna linjoja kulkee eniten siellä, missä merkkiainetta on eniten. Yksittäiset linjat eivät yleensä kuitenkaan leikkaa tarkasti yhdessä pisteessä." | |
| fy8-14 PET-tiivistelmä | koinsidenssi antaa janan, ja monien janojen leikkauskohdat paljastavat merkkiaineen paikan | fi: "koinsidenssi antaa havaintolinjan, ja tietokone rekonstruoi monista linjoista kuvan merkkiaineen jakautumisesta." en: "a coincidence gives a line of response, and a computer reconstructs the image of the tracer distribution from many such lines." selko: "Koinsidenssi antaa havaintolinjan. Tietokone laskee monista linjoista kuvan siitä, missä merkkiainetta on." | luettu |
| fy8-14 ennuste 1, pysähdy, kalvot, L1-06 (tehtävä+ratkaisu), exit-ticket | "vastakkaista ilmaisinta"; "monen janan leikkauskohta paljastaa / kertymä erottuu, kun janat leikkaavat" | "renkaan eri puolilla olevat kaksi ilmaisinta"; "monista janoista laskettu kuva paljastaa" / "kun kuva lasketaan monista janoista"; en ja selko vastaavasti | luettu |
| fy8-14 simulaation model-teksti | – | lisätty: "Todellinen laite rekonstruoi kuvan tarkemmalla laskennalla kuin malli, joka vain laskee, kuinka monta janaa kulkee kuvapisteen kautta." (en: "A real scanner reconstructs the image with a more refined calculation than the model, which only counts how many segments pass through each image point.") | luettu |
| fy8-15 L2-02 vastaus | 37,84 MeV; myös 37,841 MeV kelpaa | 37,841 MeV, tuhannesosan tarkkuudella kuten annetut massat (3 kieltä; vastauskenttä 37,84 ja toleranssi ennallaan) | laskettu |
| fy8-15 kaavakortin nimi | ydinreaktiossa vapautuva energia | hajoamisessa vapautuva energia / energy released in a decay | luettu |
| fy8-15 kieli | antilepton eli; vetyytimeen; Omega-baryoni, omega-baryoni | antileptoni eli; vety-ytimeen; Omegabaryoni, omegabaryoni (fi, selko) | luettu |
| fy8-15 kvarkit (FY8-29) | protoni on uud ja neutroni udd. | fi lisäys: "Nämä ovat niiden niin sanotut valenssikvarkit; sisällä on lisäksi gluoneja ja lyhytikäisiä kvarkki–antikvarkki-pareja (merikvarkkeja)." en: "These are their so-called valence quarks; inside there are also gluons and short-lived quark–antiquark pairs (sea quarks)." selko: "Näitä kvarkkeja sanotaan niiden valenssikvarkeiksi. Lisäksi protonin ja neutronin sisällä on gluoneja ja lyhytikäisiä kvarkki–antikvarkki-pareja." | luettu |
| fy8-15 vuorovaikutukset (FY8-30) | Standardimallin mukaan vuorovaikutus välittyy …; gravitaatio: välittäjä gravitoni (hypoteettinen), vaikuttaa kaikkeen; … ja gravitaatio (hypoteettinen gravitoni) | fi: "Standardimalli kuvaa niistä kolme: vahvan, sähkömagneettisen ja heikon. Sen mukaan vuorovaikutus välittyy …"; "gravitaatio: vaikuttaa kaikkeen; ei kuulu standardimalliin, ja ehdotettua välittäjää gravitonia ei ole havaittu (hypoteettinen)"; "… ja gravitaatio, joka ei kuulu standardimalliin (gravitoni on hypoteettinen)." en ja selko vastaavasti | luettu |
| fy8-15 mittakaavakuvan alt | … Kvarkit ja elektronit ovat pienempiä kuin noin 10^-18 m. | lause poistettu (alt, figures.py, figures.json); piirros ennallaan | luettu (svg-merkinnät) |
| fy8-16 tutkimuksen mallivastaus | Suhteellisuus tarkoittaa, että … | fi ja selko: "Suora verrannollisuus tarkoittaa, että …" (selkossa oli "Suoraan verrannollisuus"); en: "Direct proportionality means that …" | luettu |
| fy8-16 L2-09 | 0,03525; kaksi a)-riviä | 0,035253 molemmilla riveillä, toinen "a)" poistettu (v = 10 569 km/s ennallaan) | laskettu 15,3/434,0 = 0,0352535; 2,998e5·0,035253 = 10 568,8 |
| fy8-16 L3-06 | kaksi b)-riviä | toinen "b)" poistettu | luettu |
| fy8-16 testin kohta 2/3 (Hubblen vakio kuvasta) | 72, kaksi numeroa jotka kuvaajasta voi lukea | "72,0 … kolme merkitsevää numeroa, koska suora kulkee ruudukon pisteen (250 Mpc; 18 000 km/s) kautta." (en/selko vastaavasti; vastauskenttä 72 ennallaan) | laskettu |
| fy8-16 helium (FY8-31) | noin 25 % massasta | teoria: "noin 25 % tavallisen (baryonisen) aineen massasta"; tiivistelmä: "tavallisen aineen massasta" (3 kieltä; kalvoissa oli jo) | luettu |

### Osa E

| kohta | NYT | UUSI (fi sanasta sanaan; en ja selkosuomi omilla riveillään) | laskettu/luettu |
|---|---|---|---|
| koe, intro (KOE-01) | Koe kattaa koko moduulin: | Koe käsittelee moduulin keskeisiä aiheita: | luettu |
| en | The exam covers the whole module: | The exam covers central topics of the module: | |
| selko | Koe kattaa koko moduulin. | Koe käsittelee moduulin tärkeitä aiheita. | |
| koe k6, tehtävänanto (KOE-06, FY8-26) | (oletus puuttui) | Lähde on pieni (pistemäinen), eikä ilma juuri vaimenna säteilyä. | laskettu (d = 31,4 mm ennallaan) |
| en | | The source is small (point-like), and air hardly attenuates the radiation. | |
| selko | | Lähde on pieni (pistemäinen), eikä ilma juuri vaimenna säteilyä. | |
| koe k6 d, ratkaisu | Ilman suojaa annosnopeus pienenee etäisyyden neliön käänteisluvun mukaan | Ilman suojaa pienen lähteen annosnopeus pienenee etäisyyden neliön käänteisluvun mukaan (en ja selko vastaavasti) | luettu |
| koe k1 a, ratkaisu (FY8-03) | joten myös irtoavia elektroneja on kaksi kertaa niin paljon. | joten myös irtoavia elektroneja on sekunnissa kaksi kertaa niin paljon. | luettu |
| en | twice as many emitted electrons. | twice as many emitted electrons per second. | |
| selko | Siksi myös irtoavia elektroneja on kaksi kertaa niin paljon. | Siksi myös irtoavia elektroneja on sekunnissa kaksi kertaa niin paljon. | |
| koe k1 f, ratkaisu (FY8-14) | joka on samassa vaiheessa, samalla taajuudella ja samaan suuntaan. | joka on samassa vaiheessa, samalla taajuudella, samaan suuntaan ja samalla tavalla polarisoitunut. | luettu |
| en | ...and in the same direction. | ...in the same direction and with the same polarisation. | |
| selko | | lisätty: Myös sen polarisaatio eli sähkökentän värähtelysuunta on sama. | |
| koe k1 f, selko | Koherentti tarkoittaa, että aallot ovat samassa vaiheessa. | Koherentti tarkoittaa, että aaltojen vaihe-ero pysyy samana. | luettu |
| koe k2 d, ratkaisu (FY8-12) | LED alkaa tuottaa valoa energia-aukkoa vastaavalla energialla | LED alkaa tuottaa valoa likimain energia-aukkoa vastaavalla energialla | luettu |
| en / selko | at the energy corresponding / sama kuin fi | at roughly the energy corresponding / likimain | |
| koe k3 b, ratkaisu (FY8-17) | Puoliintumisaika on aika, jonka kuluessa hajoamisten määrä (ja aktiivisuus) puolittuu. | Puoliintumisaika on aika, jonka kuluessa ytimistä hajoaa keskimäärin puolet, jolloin myös aktiivisuus puolittuu. | luettu |
| en | ...in which the number of decays (and the activity) halves. | The half-life is the time in which, on average, half of the nuclei decay, so the activity halves too. | |
| selko | ...aika, jossa hajoamisten määrä (ja aktiivisuus) puolittuu. | Puoliintumisaika on aika, jossa ytimistä hajoaa keskimäärin puolet. Silloin myös aktiivisuus puolittuu. | |
| koe k5 d, ratkaisu (FY8-08) | elektronia kuvataan aaltomaisella tilalla, jonka neliö kertoo löytymistodennäköisyyden. | elektronia kuvataan aaltofunktiolla, jonka itseisarvon neliö kertoo löytymisen todennäköisyystiheyden. | luettu |
| en | ...wavelike state whose square tells the probability of finding it. | ...described by a wave function, and the square of its absolute value gives the probability density of finding it. | |
| selko | Tilan neliö kertoo löytymistodennäköisyyden. | elektronia kuvataan aaltofunktiolla. Aaltofunktion itseisarvon neliö kertoo todennäköisyystiheyden, eli sen, mistä kohdista elektroni löytyy todennäköisimmin. | |
| sovella s1 d, ratkaisu (FY8-02) | (rajaus puuttui) | Näin on tavallisilla säteilyn voimakkuuksilla, joilla elektroni saa energiaa yhdeltä fotonilta kerrallaan. | luettu |
| en | | This holds at ordinary intensities, where an electron receives energy from one photon at a time. | |
| selko | | Näin on tavallisilla säteilyn voimakkuuksilla. Silloin elektroni saa energiaa vain yhdeltä fotonilta kerrallaan. | |
| sovella s2 b, ratkaisu (B 1027: perustelu nojasi lukuun 2000 W) | kuten polttoaineen massassa ja tehossa. | kuten polttoaineen massassa. (en ja selko vastaavasti) | luettu; vastaus 3,5 kg ennallaan |
| sovella s3 d, ratkaisu (FY8-26) | Annosnopeus pienenee pistemäisestä lähteestä samalla tavalla etäisyyden neliön mukaan, | Pistemäisen lähteen annosnopeus pienenee samalla tavalla etäisyyden neliön mukaan, kun ilma ei juuri vaimenna säteilyä, | luettu |
| en | The dose rate of a point source decreases in the same way with the square of the distance, so it can be estimated | ...with the square of the distance when air hardly attenuates the radiation, so it can be estimated | |
| selko | Pistemäisen lähteen annosnopeus pienenee samalla tavalla etäisyyden neliön mukaan. | ...mukaan, kun ilma ei juuri vaimenna säteilyä. | |
| rutiini hajoamislaki (FY8-18) | sama hajoamistodennäköisyys aikayksikössä. | sama hajoamistodennäköisyys aikayksikköä kohti. (en oli jo "per unit of time") | luettu |
| kortti hajoamisvakio (FY8-18) | Kuvaa yksittäisen radioaktiivisen ytimen hajoamisen todennäköisyyttä aikayksikössä. | Kuvaa yksittäisen radioaktiivisen ytimen hajoamistodennäköisyyttä aikayksikköä kohti. (en oli jo "per unit time") | luettu |
| kortti puoliintumisaika (FY8-17) | ...pienenevät puoleen. | ...pienenevät keskimäärin puoleen. / en: ...fall, on average, to half. | luettu |
| kortti stimuloitu emissio (FY8-14) | Fotoni saa virittyneen atomin emittoimaan toisen samanenergisen fotonin. | Fotoni saa virittyneen atomin emittoimaan toisen fotonin, jolla on sama energia, suunta, vaihe ja polarisaatio. / en: ...a second photon with the same energy, direction, phase and polarisation. | luettu |
| kortti säteilyn vaimeneminen (FY8-24) | Gammasäteilyn intensiteetti pienenee aineessa eksponentiaalisesti esteen paksuuden $d$ kasvaessa. | Kapean gammasäteilykeilan intensiteetti pienenee aineessa eksponentiaalisesti esteen paksuuden $d$ kasvaessa, kun sironnut säteily ei juuri pääse ilmaisimeen. / en: The intensity of a narrow beam of gamma radiation decreases exponentially as the thickness $d$ of the barrier grows, when little scattered radiation reaches the detector. | luettu |
| kortti puoliintumispaksuus (FY8-24) | ...intensiteetin puoleen. | lisätty: Se riippuu aineesta ja fotonien energiasta. / en: It depends on the material and on the photon energy. | luettu |
| kortti etäisyyden neliön laki (FY8-26) | ...kääntäen verrannollinen etäisyyden neliöön. | ...etäisyyden neliöön, kun väliaine ei juuri vaimenna eikä sirota säteilyä. / en: ..., when the medium hardly absorbs or scatters it. | luettu |

## FY8-kohdat

### Osa A

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY8-01 | jo kunnossa | fy8-1 lesson.md:28 (I = P/A). Luvuissa 2-4 en löytänyt samaa virhettä (fy8-4 käyttää sanaa vain aallon intensiteetistä ja antaa arvon 1361 W/m^2 tehona pinta-alaa kohti). | luettu |
| FY8-02 | korjattu | fy8-1 teoria: rajaus tavalliseen valoon ja maininta laserpulsseista. Muut "millään intensiteetillä" -kohdat koskevat simulaation mallia tai historiallisia kokeita. | lint, i18n |
| FY8-03 | korjattu | fy8-1: teoria, virhekäsitys, tiivistelmä, exit ticket, L1-06, pohdintakriteeri, kalvot: "sekunnissa" ja "samanvärinen". L1-09 ja L2-11 olivat jo kunnossa. | lint, i18n |
| FY8-04 | korjattu | fy8-1: elektronivoltin määritelmä ensimmäisellä käytöllä. | lint, i18n, check_latex |
| FY8-05 | korjattu | fy8-2 teoria, tiivistelmä, kalvo: atomikaasu; molekyylikaasulla voi olla kaistoja. Tehtävien "ohut kaasu" -kohdat jätin (pääsääntö). | lint, i18n |
| FY8-06 | korjattu | fy8-2 teoria, tiivistelmä, kalvo, fi-easy meta: "yleensä". Exit ticket rajasi jo tavalliseen fluoresenssiin. | lint, i18n |
| FY8-07 | korjattu | fy8-3 teoria: energiaehto on välttämätön, siirtymä "voi" tapahtua. fy8-2 oli jo kunnossa. Kalvon "vain, jos" on pelkkä välttämätön ehto. | lint, i18n |
| FY8-08 | korjattu | fy8-4 teoria: valon intensiteetti erotettu elektronin \|psi\|^2:sta. Tiivistelmä ja kalvo koskevat yleisesti "aaltoa", ei muutettu. | lint, i18n, check_latex |
| FY8-09 | korjattu | fy8-4 teoria: elektroni mallissa aluksi levossa. Liikemäärän säilyminen p = p' + p_e on tämän kanssa oikein. | lint, i18n |
| FY8-10 | korjattu | fy8-4 teoria: sama taajuus ja keskimääräinen teho. fy8-1 L2-02 ja L2-11 olettavat jo yhden aallonpituuden. | lint, i18n |

Ajetut testit: lint_lesson (0 virhettä, vain varoituksia), answers.py fy8-1..4, check_i18n --lesson (0 virhettä), check_solutions (0 puuttuvaa), check_latex (ok), needs.py check (0 virhettä, 99 varoitusta, joista FY8-riveillä näkemäni koskevat jo olemassa olevia linkkejä), figures.py fy8-3. Selaintestejä, layout-tarkistusta, kuvakaappauksia ja katselmoijia EI ajettu. Muutokset vanhentavat lukujen katselmoinnit.

### Osa B

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY8-11 | jo kunnossa | fy8-5: teoria sanoo solmuja yhteensä n−1 (pallot ja tasot); tarkistuskysymys ja kalvot samoin | luettu |
| FY8-12 | korjattu | fy8-6 teoria, tiivistelmä, tutkimus, 6-6, 6-9 (kolme kieltä) | lint, i18n, latex; FY6-14:ää vain luettu (ks. alla) |
| FY8-13 | jo kunnossa | fy8-6 teorian kaksi kappaletta: likimääräisyys, systemaattiset poikkeamat, origoa ei pakoteta | luettu |
| FY8-14 | korjattu | fy8-7 teoria, tiivistelmä, kalvot, 7-9 (polarisaatio, sama valoaalto, fotonin vaiheen kopiointi pois) | lint, i18n, latex |
| FY8-15 | korjattu | fy8-7 teoria: malli rajattu "tämän luvun mallissa"; degeneraatiota ei lisätty | lint, i18n |
| FY8-16 | jo kunnossa | fy8-8 teoria: beetaspektri jatkuva energian jaon vuoksi, gammaspektri viivaspektri kvantittuneiden tasojen vuoksi | luettu |

### Osa C

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY8-17 | korjattu | fy8-9 lesson (määritelmä, tiivistelmä), kalvot fi/en | lint, check_i18n |
| FY8-18 | korjattu | fy8-9 lesson, 9-04 ja 9-10 ratkaisut; nimitys "hajoamisvakio" säilytetty selityksineen; tarkka 1−e^(−λΔt) vain 9-10:n järkevyydessä (e esitellään vasta myöhemmin teoriassa) | lint |
| FY8-19 | jo kunnossa | 9-25 oikein; luin fy8-9 tekstit ja hain: muualla ei lasketa todennäköisyyksiä yhteen | laskettu 9-25 = 4,96 d |
| FY8-20 | korjattu | 9-16 tehtävä ja ratkaisu | check_solutions |
| FY8-21 | jo kunnossa | fy8-10 lesson: atomimassat/ydinmassat erotettu, elektronien sidosenergian likiarvo mainittu (Massavaje- ja beetakohdat); 10-09 käyttää ydinmassoja ja sanoo sen. Kaikkien 25 tehtävän massalajia en tarkistanut rivi riviltä | luettu |
| FY8-22 | korjattu | fy8-10 ja fy8-11 tekstit, kalvot, alt; yleiset "raudan ja nikkelin kohdalla" -alueilmaisut (tiivistelmä, johtopäätöksen kriteeri) jätetty | luettu |
| FY8-23 | korjattu | fy8-12 lesson, tiivistelmä, mikroaaltoratkaisu; en lisännyt valon turvallisuutta koskevaa väitettä (nykyteksti ei väitä valoa vaarattomaksi) | luettu |
| FY8-24 | korjattu | fy8-12 Kaava-kohta ja tiivistelmä; energia/aine-riippuvuus oli jo tekstissä | luettu |
| liite-a 9-20 | korjattu | ratkaisu; tehtävänantoon ei vihjettä, avain ennallaan | laskettu |
| QA-regressio 9-22 | kunnossa | 5,05 min | laskettu itsenäisesti 5,0458 |
| QA-regressio 9-25 | kunnossa | 4,96 d | laskettu 4,9599 |

### Osa D

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY8-25 | vaatii päätöksen | fy8-13/lesson.md (3 kieltä), ks. Kysymykset. Ei muutettu | – |
| FY8-26 | jo kunnossa | fy8-13 teoria rajaa lain: lähde pieni etäisyyteen verrattuna ja ilman vaimennus vähäinen; sironta mainitaan suojan kohdalla. Tiivistelmään ei lisätty toistoa | luettu |
| FY8-27 | korjattu | fy8-14 (yllä) | lint, i18n, latex |
| FY8-28 | vaatii päätöksen | teoria erottelee jo oikein, tiivistelmä ei. Ei muutettu | – |
| FY8-29 | korjattu | fy8-15/lesson.md | lint, i18n |
| FY8-30 | korjattu | fy8-15/lesson.md; kalvot ja L1-06 sanoivat asian jo. Taulukkokuvaa ja kuvitusta en katsonut silmällä; lesson.md:n tekstihaussa gravitonia ei ollut kuvan merkinnöissä | lint, i18n |
| FY8-31 | korjattu | fy8-16/lesson.md | lint, i18n |
| FY8-32 | ei aihetta muutokseen | 1,06 mm = b/2,725 K (laskettu 1,063 mm) ja teksti puhuu tyypillisestä aallonpituudesta; ei ristiriitaa | laskettu |
| Yhteenveto 16 | korjattu | fy8-16/inquiry.json | lint, i18n |

### Osa E

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY8-01 | jo kunnossa | kortit: intensiteetti on määritelty pinta-alaa kohti | luettu |
| FY8-02 | korjattu | sovella s1 d; koe k1 a ja rutiinit rajautuvat yksifotonimalliin | luettu |
| FY8-03 | korjattu | koe k1 a ("sekunnissa") | luettu |
| FY8-04 | jo kunnossa | kortti elektronivoltti | luettu |
| FY8-05..07 | jo kunnossa / ei aihetta | koe k1 c, k5 b, kortit: ei yliyleistystä | luettu |
| FY8-08 | korjattu | koe k5 d | luettu |
| FY8-09, 10, 11 | ei aihetta | fotonivirrat ovat yksiväriselle säteilylle | luettu |
| FY8-12, 13 | korjattu / jo kunnossa | koe k2 d; LED-rutiinit sanovat "likimain"; sovitusta ei pakoteta origoon | laskettu + luettu |
| FY8-14 | korjattu | koe k1 f, kortti | luettu |
| FY8-15, 16 | ei aihetta | ei populaatioinversiota omissa tiedostoissa | luettu |
| FY8-17 | korjattu | koe k3 b, kortti; koe k3 d oli jo oikein | luettu |
| FY8-18 | korjattu | kortti, rutiini | luettu |
| FY8-19 | ei aihetta | ei omissa tiedostoissa | |
| FY8-20 | jo kunnossa | koe k3 d, sovella s3 | laskettu |
| FY8-21 | jo kunnossa | koe k4, sovella s2 a käyttävät atomimassoja oikein | laskettu |
| FY8-22, 23, 25, 27, 32 | ei aihetta | ei vastaavia väitteitä omissa tiedostoissa | haku + luettu |
| FY8-24 | korjattu | kortit; koe k6 e sanoo jo kapean keilan | luettu |
| FY8-26 | korjattu | koe k6, sovella s3 d, kortti | luettu |
| FY8-28 | jo kunnossa | koe k7 d: oikeutus, ei potilaan annosrajaa | luettu |
| FY8-29, 30 | jo kunnossa | koe k1 j, sovella s4 a (valenssikvarkit, yksi täsmennys kuuluu lukuun), kortti standardimalli | luettu |
| FY8-31 | jo kunnossa | sovella s4: "tavallisen aineen massasta" | laskettu |

## Arvion havainnot

### Osa A

| luku | tehtävä/kohta | tila | perustelu | laskettu/luettu |
|---|---|---|---|---|
| fy8-1 | liite-a 42: itsearvion kriteeri 4 | korjattu | Tehtävänanto ei kysy sitä; kriteeri poistettu, mallivastaus ennallaan. | luettu |
| fy8-1 | QA-arvot: L1-04 (4,88 eV), L3-01 (6,45e5 m/s) | jo kunnossa | answers.py: 4,8819 eV ja 645 023 m/s. | laskettu (skripti) |
| fy8-2 | 2-15: mittausalue 173 nm | korjattu | 577,0 - 404,7 = 172,3 nm. | laskettu |
| fy8-2 | liekkikuvan alt: 8 väriä, 9 liekkiä | korjattu | Katsoin kuvan: kaksi violettia oikeassa reunassa. fi-easy oli yleinen. | katsottu |
| fy8-3 | "korkealla viritystilassa" | korjattu | Kieli. | luettu |
| fy8-3 | tasokaavion alt "katkoviivalla" | korjattu | figures.py piirtää akselin katkomerkin; vain alt-teksti muuttui, piirros ei. | luettu (koodi) |
| fy8-3 | 3-22 / yhteenveto 10: 366 THz | ei aihetta muutokseen (B 1028) | "Vähintään"-arvo pyöristetään ylöspäin; raja 365,3 THz = 821 nm sama kaikkialla. Lisätty vain, että 365 THz ei riitä. Avain ja toleranssi ennallaan. | laskettu |
| fy8-4 | sqrt(2000) ≈ 44 | korjattu | 44,72, siis 45; 2 % pätee. | laskettu |
| fy8-4 | 4-24 e / yhteenveto 20: "tunnetusti" | korjattu (fi) | en ja fi-easy ilmaisivat jo, että reitti voitaisiin tietää. | luettu |
| fy8-4 | 4-17 c "sironnee" | korjattu | fi, fi-easy. | luettu |
| fy8-4 | p_e kursiivi/pysty (4-25) | korjattu tehtävässä; teoria odottaa opettajaa | Tehtävä ja ratkaisu nyt p_e pystyllä alaindeksillä kuten tehtävän kuvassa. Teorian teksti, Compton-kuva ja kalvo käyttävät kursiivia; kuvan muutos vaatii päätöksen. | luettu |

### Osa B

| luku | tehtävä/kohta | tila | perustelu | laskettu/luettu |
|---|---|---|---|---|
| fy8-5 | 5-13 / 5-22 sama raja | korjattu | 364 nm molemmissa (turvallinen puoli) | laskettu |
| fy8-5 | 5-15, 5-6, 5-21 | korjattu | | laskettu/luettu |
| fy8-6 | 6-16, erivärinen, virta–jännite | korjattu | | laskettu/luettu |
| fy8-6 | Diodi-käsitekortin tavutusvihjeet ("pääasiassa") | ei korjattu | kortit/fy8.json on jaettu tiedosto | rivi 467 luettu |
| fy8-7 | 7-2, 7-22c, N/t:n nimi, helium–neon, 7-23 | korjattu | | laskettu/luettu |
| fy8-8 | Tytärytimen, "kumpikin" | korjattu | | luettu |

Yhteenveto 10 (B 1028): 5-13 ja 5-22 näyttävät nyt 364 nm. Agentti A:n fy8-2 tehtävän 2-18 on näytettävä samasta rajasta sama luku, jos se käyttää sitä. Esimerkki 3 ja 7-19: turvallisen puolen pyöristys säilyy, ratkaisu sanoo miksi.

### Osa C

| luku | kohta | tila | perustelu | laskettu/luettu |
|---|---|---|---|---|
| 10 | 10-25 b raja | korjattu (yhteenveto 9) | toleranssi 0,25 | laskettu |
| 10 | 10-23 b ei eroa | korjattu (yhteenveto 9) | kolme desimaalia | laskettu |
| 10 | 2,224/2,225 | korjattu | 2,225 kaikkialla fy8-10:ssä, 10-05 vastaus 2,389 | laskettu |
| 10 | 10-09 ...182 | korjattu | | laskettu |
| 10 | 10-18 1809 | korjattu | | laskettu |
| 10 | m_e-merkintä, M/m | korjattu | | luettu |
| 11 | 11-06 (yhteenveto 4) | korjattu | | luettu |
| 11 | vety-ytimiin | korjattu | | luettu |
| 12 | 12-14 3,16 | korjattu | | laskettu |
| 12 | 12-17 verbi | korjattu | | luettu |
| 9 | liite-a 9-20 | korjattu | ks. yllä | laskettu |

### Osa D

| luku | tehtävä/kohta | tila | perustelu | laskettu/luettu |
|---|---|---|---|---|
| 13 | siirto (arvion "Esimerkki 3"), 15 min | korjattu | 15,0 min | laskettu |
| 13 | 85 % | odottaa opettajaa | 5,1/5,9 = 86 %; annosväite (B 1029), palautettu | laskettu |
| 13 | 0,5 cm vs 0,2 cm | korjattu | yksi arvo 0,5 cm | luettu |
| 13 | sievertteinä | korjattu | | luettu |
| 13 | etäisyyskuvan alt | korjattu | kuvassa kaksi katkoviivaa | katsottu |
| 14 | taulukon 1,6/3,3 % | korjattu | | laskettu |
| 14 | loppunollien kaksi sääntöä | korjattu | vain perustelut (B 1027); vastauksia ei muutettu | luettu |
| 14 | 14-22 millisievertteinä | korjattu | | luettu |
| 15 | 15-12 37,84 | korjattu | perustelu ja näytetty tulos 37,841 | laskettu |
| 15 | kortin nimi ydinreaktio | korjattu | fy8-15:ssä; sama nimi fy8-10:ssä oikeassa yhteydessä | luettu |
| 15 | antilepton, vetyytimeen, yhdyssanat | korjattu | | luettu |
| 15 | mittakaavakuvan alt | korjattu | teksti lyhennetty, piirrosta ei muutettu | luettu |
| 16 | 16-17 (repo L2-09) 0,03525 | korjattu | | laskettu |
| 16 | lukutarkkuus 72 / 72,0 | korjattu | testikohta yhtenäistetty tehtäviin; tehtävänantoihin ei vihjettä | laskettu |
| 16 | Suhteellisuus | korjattu | | luettu |
| 16 | toistuvat kohtamerkinnät | korjattu | | luettu |

## Todennäköiset, jotka muuttaisivat vastausta tai sisältöä (ei korjattu)

### Osa A

- fy8-2 2-15: suoran sovitus koneella antaa 496-497, käsin luettu voi erota; avain 497 (2 %) hyväksyy 496. Ratkaisussa ei ole kuvaajaa.
- fy8-2 taulukko: n = 6, -0,38 eV antaa 411 nm, teksti 410 nm.
- fy8-2 2-19: CO2-päättely (0,083 eV välillä, joten voi absorboida) on loogisesti puutteellinen.
- fy8-2: näkyvän valon raja vaihtelee (720/730/750/780 nm); merkitsevien numeroiden perustelut vaihtelevat (esimerkki, 2-21, 2-23); ionisaatiosta ei tehtävää.
- fy8-3 3-14: "täsmälleen" vs. toleranssi 0,05 eV (5,99/6,0); koe 3: 12,10 vs. 12,09.
- fy8-3 3-13: väite, ettei 0,5 nm:n epävarmuus rajoita kolmatta numeroa, lienee väärä (kulmakerroin 0,3-0,45 %).
- fy8-3: exit ticketin "neljän pienimmän fotonit näkyvää" vs. 3,12 ja 3,19 eV (397 ja 389 nm, näkyviä rajalla 380 nm); testi 2 toistaa teorian pysähdyksen; 6,8 vs. 6,80.
- fy8-4 4-25: taulukon 0,07476 nm pitäisi ilmeisesti olla 0,07474 nm (selittäisi eron 850/854 eV); muuttaisi annettua dataa, avain 1,57 ei muutu.
- fy8-4: Comptonin kaavaa ei esitetä; 4-14:n 1550 nm on tyhjiöaallonpituus; säteilyvoimaa opetetaan ilman tehtävää; 4-9:n lukutarkkuus.

### Osa B

- 5-23 b: "yhä useampi täysi kuori" ei päde kaliumiin (n = 3: 8/18). Ehdotus: "täysiä sisempiä alikuoria" ja virke, että 4s täyttyy ennen 3d:tä.
- 5-19: "täsmälleen" (12,744 vs 12,75 eV, ionisaatio sivuutettu). Orbitaalilla kolme erilaista muotoilua (teoria, 5-6, 5-17).
- 5-2 ja 5-14: prosenttien näennäistarkkuus (5,26 %, 72,3 %). Kielikuvan "0 solmua" on kuvan muutos.
- 6: testin 1 laserdiodiin sovelletaan LED-mallia (ehdotus "violetin LEDin"); "mitattu kynnys yleensä hieman pienempi" yleistetty (InGaN usein yli hc/(eλ)); 6-16 keltainen piste 0,052 V suoralta; 6-18:n tarkkuusperustelu; 6-22:n leikkauskohdan tulkinta; 6-23 "suora"; avausteksti kolme LEDiä, kuvassa neljä.
- 7: kuvateksti "peilit vahvistavat valon"; ylätason elinaika 1,0 ms vs teorian "muutama millisekunti"; tutkimuksen johtopäätös (1,0 W vs kynnys 1,22 W); 7-16 diodin A teho "10" vs "6,0"; 7-23 d nojaa nelitasolaseriin, jota ei selitetä.
- 8: 8-22 viiva 820,5 vs summa 820,1 keV, ±0,5 keV vain ratkaisussa; 8-17 2159 vs 2158,6 keV; 8-8 "gammafotonin", vaikka Ni-60 lähettää kaksi; 2505,8 vs 2505,7 keV; 8-23 perustelu "lopputuloksen oletustarkkuus" (B 1027:n piiriin kuuluva epäfysikaalinen perustelu, ei arvion Varma); Co-60-kuvan porras 1050 keV:ssa (kuvan muutos).

### Osa C

- 11 testin kohta 3: mallilukema (8,5) voi olla kuvan lukutarkkuuden ulkopuolella (arvio: 224–236 MeV vs 212); hyväksymisraja kannattaa tarkistaa. En tarkistanut.
- 10-09: deuteronin massa "2,013 553 2001" poikkeaa arvion mukaan CODATA 2018 -arvosta 2,013 553 212745 u ja ryhmittely on rikki; vastaus ei muutu. Lähdettä en tarkistanut.
- 10-22: tähden massa ja teho fysikaalisesti ristiriidassa (lähtöarvo, ei vastausta).
- 10-21: D+D → He-4 ilman γ-fotonia (sisältö, ei vastaus).
- 12-22: puoliintumispaksuuden merkitsevät numerot (12,0 vs 12 mm), vastaus näyttäisi muuttuvan muodoltaan.
- 12-teoria: "betonia noin seitsemän kertaa paksumpi" pätee vain 662 keV:llä (sisältö).
- 11 D–T-fuusion kuva: nuolet rikkovat liikemäärän säilymistä (kuvamuutos vaatii päätöksen).

### Osa D

- fy8-16 L-tehtävä "16-6" (Doppler-vaihtoehto): kaksi puolustettavaa vaihtoehtoa, koskee avainta. Tärkein näistä. (Arvion perusteella; en avannut tehtävää.)
- fy8-13 painotuskuva: sama 1 mGy, mutta alfalla 13 ja gammalla 3 ionisaatiopistettä (katsottu). Vihjaa alfan luovuttavan enemmän energiaa. Kuvamuutos, vaatii päätöksen.
- fy8-13 L3-06 c: 25 cm luetaan kuvaajan reunasta; lukutarkkuus riittää huonosti (vastauskenttä on b-kohta).
- fy8-14 Esimerkki 1: 3,0 cm luuta kyynärvarressa ei ole realistinen. Tehtävä 14-20: perustelematon 30 keV ja väite pienistä kalkkeumista 1 cm:n esimerkistä. Käsitekortti "lyhyin aallonpituus" ei kuulu opetettuun.
- fy8-15 15-23: "pionin liike-energia maksaa" antaa kuvan, että 535 MeV riittää (tarvitaan noin 768 MeV); outouden säilyminen/heikko hajoaminen selittämättä; vapaan protonin beeta+ (Q < 0) puuttuu leipätekstistä (on kalvojen muistiinpanoissa).
- fy8-16 simulaatio: Δλ = 3,9 nm ja z = 0,0060 eivät täsmää näytetyillä numeroilla.

### Osa E

Ei löytynyt.

## Kysymykset opettajalle

1. **FY8-25** (annosväite, ei muutettu). `fy8-13/lesson.md` NYT: "Annos 1 Gy lämmittäisi vettä vain noin 0,0002 K, mutta saman annoksen saaminen kerralla koko keholle aiheuttaa jo säteilysairauden." UUSI: "… mutta noin 1 Gy:n annos kerralla koko keholle voi jo aiheuttaa säteilysairauden oireita." STUK-lähdettä **ei tarkistettu** (stuk.fi vastasi 403, 25.12.2026).
2. **FY8-28** (annosväite, ei muutettu). `fy8-14` tiivistelmä NYT: "Säteilyn käytön periaatteet ovat oikeutus, optimointi ja annosrajat; henkilökunta suojautuu ajalla, etäisyydellä ja suojalla." UUSI: "Säteilyn käytön periaatteet ovat oikeutus, optimointi ja annosrajat. Potilaan annokseen annosrajoja ei sovelleta, vaan häntä suojaavat oikeutus ja optimointi (vertailutasot apuna). Henkilökunta suojautuu ajalla, etäisyydellä ja suojalla." Lähde (säteilylaki 859/2018, STUK) **ei tarkistettu**: Finlexin sivu palautti vain navigaation, STUK 403 (25.12.2026).
3. **fy8-13, luonnon osuus annoksesta:** NYT "noin 85 %", UUSI "noin 86 %" (5,1/5,9 = 86,4 %). STUK-lähdettä ei tarkistettu.
4. **fy8-7:n 5 mW:n laserosoittimet** (turvallisuus, ei muutettu): ehdotus lisätä, ettei luokkaa 2 vahvempia osoittimia käytetä. Lähdettä ei tarkistettu.
5. **Sama raja, kaksi lukua:** Balmerin sarjan raja on 364,70 nm. Tehtävät 5-13 ja 5-22 näyttävät 364 nm (suurin aallonpituus, alaspäin). Tehtävän 2-18 vastaus on 365 nm ("lyhin aallonpituus"), samoin luvun fy8-3 spektrikuva ja taulukko. Ehdotus: vastaukset ennallaan; muualla merkitään 364,7 nm.
6. **10-05:** lähtöarvo 2,224 → 2,225 MeV (2,22457 pyöristyy 2,225:een) ja vastaus 2,388 → 2,389. Toleranssi 2 % hyväksyy molemmat. Hyväksytkö?
7. **10-25 b:** toleranssi ±15 % → ±25 %. Hyväksytkö?
8. **Kuvamuutokset (ei tehty):** fy8-11 D–T-fuusion nuolet (liikemäärä); fy8-13 painotuskuvan ionisaatiopisteet; fy8-4 Compton-kuvan kursiivi p_e.
9. **Sisältö (ei tehty):** fy8-16 tehtävä 16-6:ssa kaksi puolustettavaa vaihtoehtoa; fy8-5 5-23 b (kalium); fy8-8 8-22:n viiva 820,5/820,1 keV (suositus: ±0,5 keV tehtävänantoon); fy8-6 testin laserdiodi; fy8-4 4-25:n 0,07476 → 0,07474 nm.
10. **Uudet tehtävät (ehdotus):** dualismi ja kosmologia esimerkkikokeeseen; koe k6 d:n pisteytys hyväksyy 31 mm, vaikka raja on 31,4 mm.

## Jaettuihin tiedostoihin

Ei mitään.

## Sama virhe muualla

### Osa A

- Jaettuihin tiedostoihin ei muutoksia eikä tarpeita. Sironnee- ja atomikaasu-tyyppisiä kohtia en etsinyt muista kuin omista luvuistani.
- answers.py fy8-1 L1-10: kommentti sanoo 387,6 -> 388, laskettu arvo on 387,5 (avain 387 on kunnossa); ei muutettu.
- Säteilyturvallisuuteen tai annosväitteisiin liittyviä muutoksia ei ollut (STUK-tarkistusta ei tarvittu).

### Osa B

- kortit/fy8.json, Diodi (rivi 467): "pääasiassa" tavutusvihjeet väärin arvion mukaan (näkymättömät merkit, en vahvistanut).
- FY8:n käsitekorteista puuttuu luvun 6 ja 7 termejä; fy8-5:n "seisova aalto" -kortin määritelmä heikko (arvio).
- FY6-14: tiivistelmä "Virta alkaa kulkea, kun diodin jännite saavuttaa kynnysjännitteen" (FY8-12:n yhtenäistys; teksti sanoo jo "lähes nolla").
- fy8-2 tehtävä 2-18 (agentti A): 364 nm.

### Osa C

- Jaettuihin tiedostoihin: ei mitään.
- fy8-12 käyttää kursiivista $m_ec^2$ (lesson, 12-ratkaisut, 3 kieltä), kun fy8-10 käyttää nyt $m_\text{e}$; en muuttanut.
- Muiden lukujen mahdollisia "rauta on huipulla" -kohtia ja 2,224 MeV -arvoja en hakenut (ei omia tiedostojani); tarkista fy8-13…16.
- Komennon aikana tuli kerran proxy-ilmoitus estetystä yhteydestä opendata.finlex.fi:hin; oma komentoni ei tehnyt verkkohakua (todennäköisesti toinen agentti samassa ympäristössä).

### Osa D

- Kaavakortti "ydinreaktiossa vapautuva energia" on myös fy8-10:ssä (siellä oikein); hakemistoon tulee nyt kaksi nimeä samalle kaavalle.
- "sievertteinä" / "sieverttiä" kannattaa hakea muista luvuista ja lang-tiedostoista (en tarkistanut niitä).
- Annosluvuista (esim. kaukolento 3 µSv/h, fy8-14:n tutkimusannokset) mitään ei muutettu eikä tarkistettu lähteistä.

### Osa E

- Ei muutostarpeita jaettuihin tiedostoihin.
- Rutiineissa ja Sovellassa "nettopulssitaajuus", kokeessa "nettopulssinopeus" (sama suure). Yhtenäistys kannattaa sopia fy8-12:n tekijän sanavalinnan mukaan.
- STYLE-08..13: työlistassa on vain STYLE-08 ja STYLE-09 FY8:lle; omissa tiedostoissa tunnukset (I, P, E, λ, f, c) ovat johdonmukaisia. Vaimenemisrutiinissa I tarkoittaa nettopulssitaajuutta, ja yhteys intensiteettiin sanotaan.

### Korttitekstit, jotka toistavat lukujen 1–16 tekijöiden mahdollisesti muuttamia väitteitä (tarkista yhtenäisyys)
- hajoamisvakio, puoliintumisaika, hajoamislaki, aktiivisuuden pieneneminen (fy8-9)
- stimuloitu emissio, laser, koherentti valo (fy8-7)
- säteilyn intensiteetti, valosähköilmiö (fy8-1)
- intensiteetti, säteilyn vaimeneminen, vaimennuskerroin, puoliintumispaksuus, etäisyyden neliön laki, ionisoiva säteily (fy8-12)
- fluoresenssi, viivaspektri, emissio, absorptio (fy8-2)
- aaltofunktio, orbitaali, todennäköisyysjakauma (fy8-5)
- massavaje, sidosenergia, sidososuus (fy8-10)
- standardimalli, gluoni, välittäjähiukkanen (fy8-15)
- nukleosynteesi, kosminen taustasäteily (fy8-16)

Turvallisuusohjeita tai annosväitteitä (B 1029) ei muutettu eikä niille ole muutosehdotuksia; STUK-lähteitä (mm. 5,9 mSv) ei tarkistettu tässä ajossa.

## YO, KOE, LOPS, QA

### Osa A

- Itse lasketut: vain muutoksiin liittyvät (172 nm, sqrt(2000), 365,3 THz / 821 nm, ionisaatiorajan pyöristys). answers.py ajettiin neljälle luvulle; tulosten silmämääräinen vertailu avaimiin, ei riippumatonta uudelleenlaskentaa. Muut tehtävät ja ratkaisut on vain luettu, fy8-1:n ja fy8-4:n solutions.md vain osin; en- ja fi-easy-tekstit vain muutoskohdista.
- Kuvat: katsoin vain flame-colours.webp:n; muita kuvia ja sivuja en katsonut.
- Vastauskentät ja toleranssit: ei muutettu; kentän toimintaa selaimessa ei testattu. L1-06:n answer-teksti muuttui samalla kun oikean vaihtoehdon teksti.
- LOPS (meta.json): fy8-1 kvantittuminen ja fotoni; fy8-2 spektrit, spektrin mittaaminen ja fluoresenssi; fy8-3 kvanttitilat, vetyatomi; fy8-4 fotoni, Compton, kaksoisrako.
- YO-taidot tehtävämerkintöjen mukaan (26/23/23/25 tehtävää): data ja päättely kaikissa; kuvaajia luvuissa 1-4 (3-luvussa 2); kokeellinen suunnittelu vain 1 tehtävä luvuissa 1, 2 ja 4, luvussa 3 ei yhtään; virheanalyysia 1-2 per luku. Pitkiä aineistopohjaisia YO-tyylisiä kokonaisuuksia en arvioinut.

### Osa B

- Laskettu itse: vain yllä "laskettu" merkityt luvut (365 nm:n energia, 6-16:n väli, hc/976 ja hc/1070, 1,806 J, 96,3 W). answers.py ajettu kaikille neljälle ja check_solutions OK, mutta en ratkaissut lukujen 93 tehtävää itsenäisesti uudelleen; muiden ratkaisuja on vain osin luettu.
- Kuvia (SVG, valokuvat) ei katsottu renderöitynä; niihin liittyvät arvion havainnot ovat arvion varassa. Simulaatioita ei ajettu.
- Vastauskentät ja toleranssit: ei muutettu eikä järjestelmällisesti tarkistettu (5-13: 2 % toleranssi hyväksyy 364,7 mutta ei 365 nm, avain 357,8).
- LOPS-tavoitteet (lukujen learn-kohdat): 5 seisovat aallot, orbitaali, kuoret ja fotonin energia; 6 kynnysjännite, U–I-kuvaaja, Planckin vakio; 7 stimuloitu emissio, aallonpituus ja fotonimäärä, kvanttipisteet; 8 hajoamisyhtälöt, Z ja A, gammaspektri. YO-taidoista harjoitellaan laskua, kuvaajan lukua ja sovitusta ja perustelua; arvion mukaan laaja selittävä vastaus on ohut (fy8-5 ja fy8-8 taso 3). Ei lisätty tehtäviä (vaatisi päätöksen).

### Osa C

- Itse laskin: 9-04 (vain periaate luettu), 9-10, 9-16 (hajonta), 9-20, 9-22, 9-25, 10-05, 10-09, 10-18, 10-23, 10-25, 12-14. answers.py:t ajettu (fy8-9…12).
- Vain luin: muut muutetut kohdat. Muita tehtäviä en laskenut uudelleen; fy8-11:n lukuarvotehtäviä en laskenut lainkaan.
- Kuvia en katsonut (ei kuvakaappauksia); muutin vain alt-tekstejä, piirretty SVG ennallaan.
- Vastauskentät/toleranssit tarkistin vain 10-05 ja 10-25; simulaatioita ja tests/sims-testejä en ajanut.
- Ajetut: lint_lesson (0 virhettä; varoitukset ratkaisujen pituudesta), check_i18n --lesson (0), check_solutions (ok), check_latex 4 luvun kaikki kielet (ok), needs.py check (0 errors, 99 warnings). check_lesson.py:tä, figcat buildia ja katselmointeja en ajanut.
- YO-taidot/LOPS-08: en tehnyt kattavuusarviota. Havainto arviosta: luvuista puuttuu mm. liikemäärän säilyminen energianjaossa (10/11), μ:n harjoittelu (12) ja linearisointi (12); ne vaatisivat uusia tehtäviä (päätös).

### Osa D

- Ajettu: lint (0 virhettä kaikissa neljässä, varoituksia jäi; en verrannut varoituksia lähtötilaan), answers.py (13–16), check_i18n (0 virhettä), check_latex (sisältökansiot, ok), needs.py check (0 virhettä, 99 varoitusta). Ei ajettu: check_lesson.py, selain, kuvakaappaukset, simulaatiotestit, katselmoijat.
- Laskettu itse: yllä "laskettu"-merkityt kohdat. Muiden tehtävien lukuarvot vain answers.py:n tulosteena, en laskenut riippumattomasti. Tehtäväpankkia en lukenut kokonaan; fy8-14 ja fy8-16 osin, fy8-15 lähinnä osumakohdat.
- Kuvat katsottu: vain fy8-13:n etaisyys- ja painotus-webp. Muita en katsonut; alt-tekstin muutoksia ei nähty sivulla.
- Vastauskentät ja toleranssit: ei muutettu; ei tarkastettu systemaattisesti.
- LOPS-08 (curriculum.json:n tavoitteiden perusteella): 13 annossuureet ja säteilyturvallisuus, 14 lääketieteen ja teknologian sovellukset, 15 standardimalli, 16 maailmankaikkeuden kehitys. Tehtäväkohtaista matriisia en tehnyt.
- YO-taidot: harjoittelua on aineiston ja kuvaajan luvussa sekä virheen etsinnässä. Arvion mukaan linearisoitu sovitus puuttuu (13, 14), laaja selitystehtävä on niukka (13, 14, 16) ja 16:sta puuttuu käänteinen punasiirtymätehtävä; en arvioinut näitä itse.

### Osa E

**Laskettu itse (oma erillinen skripti):** kokeen kaikki laskukohdat ja monivalintojen avaimet (k1 a–j, k2 a–c, k3 a–d, k4 a–c, k5 a–c, k6 a–e, k7 a–e) sekä Sovellan kaikki laskukohdat (s1 a, b, d; s2 a, b, d, e; s3 a, b, d; s4 b–d; s5 a, c). Kaikki täsmäävät. Sanalliset kohdat on luettu ja päätelty.
**Pisteet (KOE-03):** koe 20 + 2×15 + 1×20 = 70 p = `max_points`; kaikkien tehtävien summa 120; Sovella 84 p. `practice.py check` OK.
**KOE-04, 09, 10:** vaihtoehtoiset ratkaisut, jatkovirhesääntö ja Yleisiä virheitä ovat jo mukana. **KOE-07:** 120 min ja 70 p, ei väitettä YTL-vastaavuudesta; työmäärää ei mitattu. **KOE-08:** laadullisia, kokeellisia ja aineistotehtäviä on.
**QA-05:** kokeen ja Sovellan vastauskenttien arvot ja toleranssit luettu ja verrattu; kenttiä ei testattu selaimessa. Koe k6 d:n ±6 % hyväksyisi 29,5 mm, mutta kokeessa ei ole automaattista kenttää.
**Rutiinit:** tekstit (fi) luettu; numeerinen oikeellisuus vain `rutiini.py check` -työkalulla (kaksinkertainen laskenta ja testit), ei omaa erillistä laskentaa. en ja selko: rutiineja ei luettu erikseen.
**en/selko koe ja sovella:** luettu vain muutetut kohdat, lisäksi `practice.py check` ja `check_i18n.py`.
**Kortit:** fi kaikki 147 luettu; en vain muutetut.
**QA-04:** katsottu kuvat k1-stop, k2-graph, k2-lines, k3-graph, k6-graph, s1-levels, s3-gm, s3-inv, s3-lin omalla cairosvg-renderöinnillä (nimiöt yksinkertaistettuina, ei selaimessa). Ei virheitä.

**LOPS-08 (tehtävät näissä osissa):**
| sisältö | tehtävät |
|---|---|
| kvantittuminen, fotoni | koe k1 a–c, k2, k5 a–c; sovella s1; rutiinit valosähköinen, fotonivirta, LED, siirtymä |
| aaltomekaaninen atomimalli | koe k5 d (vain laadullinen) |
| laser, kvanttirakenteet | koe k1 f; kvanttirakenteita ei ole |
| ydin, hajoaminen, hajoamislaki | koe k3, k7; sovella s2 d, s4 c, s5 a; rutiinit hajoamisyhtälöt, hajoamislaki, aktiivisuus |
| E = mc², sidosenergia, fissio, fuusio, ydinvoima | koe k4; sovella s2 a, s5; rutiini massa-energia |
| säteilyn vaikutukset, turvallisuus, sovellukset | koe k1 i, k6, k7; sovella s2 c ja e, s3; rutiinit annos, vaimeneminen |
| standardimalli | koe k1 j; sovella s4 a |
| maailmankaikkeuden kehitys | sovella s4; rutiini punasiirtymä; ei kokeessa |
| aalto-hiukkasdualismi | vain rutiini de Broglie |

Puuttuu näistä osista (vain ehdotuksina): kosmologia ja dualismi kokeesta, spektrin mittaaminen ja fluoresenssi kokeellisena tehtävänä, ilmastonmuutos ja kasvihuoneilmiö -yhteys. Lukujen omia tehtäviä en käynyt läpi.


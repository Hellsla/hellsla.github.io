# Lämpöjäljet ja lämpötilahistoria

> **Miksi** jäähtymiskäyrästä voi laskea, milloin jäähtyminen alkoi, mutta vain haarukkana eikä minuutin tarkkuudella?

[KUVA: csi03-hero]

## Ydinajatus

Lämmin kappale jäähtyy viileässä ympäristössä, koska energiaa siirtyy siitä lämpönä ympäristöön. Mitä suurempi kappaleen ja ympäristön lämpötilaero on, sitä suurempi on lämpövirta. Siksi jäähtyminen on nopeinta alussa ja hidastuu koko ajan: lämpötila lähestyy ympäristön lämpötilaa mutta ei alita sitä.

[KUVA: csi03-kayra]

Kun lämpövirta on suoraan verrannollinen lämpötilaeroon, lämpötilaero pienenee aina samassa ajassa samaan osaan. Tätä aikaa kuvaa **aikavakio** $\tau$: ajassa $\tau$ lämpötilaero pienenee noin $37\,\%$:iin alkuperäisestä, koska $e^{-1} \approx 0{,}37$. Aikavakio on kappaleen ja sen ympäristön yhteinen ominaisuus. Suuri vesimäärä eristetyssä astiassa jäähtyy hitaasti (suuri $\tau$), pieni kappale tuulessa nopeasti (pieni $\tau$).

```pysahdy
Kuppi teetä on jäähtynyt huoneessa puoli tuntia. Jäähtyykö se seuraavan puolen tunnin aikana yhtä monta astetta?
---
Ei. Lämpötilaero huoneeseen on nyt pienempi, joten lämpövirta on pienempi ja lämpötila laskee vähemmän.
```

Rikosteknisessä tutkimuksessa samaa mallia käytetään toiseen suuntaan. Kun tiedetään, mistä lämpötilasta jäähtyminen alkoi, mitä kohti se menee ja mikä aikavakio on, mitatusta lämpötilasta voi laskea, **kuinka kauan jäähtyminen on kestänyt**. Jokainen näistä kolmesta tiedetään vain tietyllä tarkkuudella, joten vastaus on aina aikaväli eli haarukka.

Tämä luku on kaksi oppituntia. Ensimmäisellä mittaat itse veden jäähtymistä ja opit määrittämään aikavakion. Toisella käytät samaa menetelmää Havainto-1-laitteen lämpötila-aineistoon (todiste EV-03).

## Kaava: Jäähtymismalli

### Lämpötila ajan funktiona

Newtonin jäähtymislain mukaan lämpötilan muutosnopeus on verrannollinen kappaleen ja ympäristön lämpötilaeroon. Siitä seuraa, että lämpötilaero pienenee eksponentiaalisesti:

```latex
T(t) = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}
```

missä $T$ on kappaleen lämpötila hetkellä $t$, $T_0$ lämpötila hetkellä $t = 0$, $T_\text{ymp}$ ympäristön lämpötila (${}^\circ\text{C}$) ja $\tau$ aikavakio (samassa yksikössä kuin $t$, tässä luvussa $\text{min}$). Sama yhtälö kuvaa myös kylmän kappaleen lämpenemistä: silloin $T_0 < T_\text{ymp}$.

Aikavakio riippuu siitä, kuinka paljon energiaa kappale varastoi ja kuinka helposti lämpö siirtyy:

```latex
\tau = \frac{C}{G}
```

missä $C$ on kappaleen lämpökapasiteetti ($\text{J/K}$; vedelle $C = cm$) ja $G$ kertoo, kuinka suuri lämpövirta siirtyy yhden kelvinin lämpötilaeroa kohti ($\text{W/K}$). Kansi, eriste ja pieni pinta-ala pienentävät $G$:tä ja kasvattavat aikavakiota.

### Suora kuvaaja

Eksponenttikäyrästä on vaikea nähdä, sopiiko malli mittauksiin. Siksi yhtälöstä otetaan luonnollinen logaritmi:

```latex
\ln\,(T - T_\text{ymp}) = \ln\,(T_0 - T_\text{ymp}) - \frac{t}{\tau}
```

Kun pystyakselille piirretään $\ln\,(T - T_\text{ymp})$ ja vaaka-akselille aika, mallin mukaiset pisteet asettuvat suoralle. Suoran kulmakerroin on $k = -\tfrac{1}{\tau}$, joten

```latex
\tau = -\frac{1}{k}
```

Logaritmi otetaan lämpötilaeron lukuarvosta kelvineinä. Jos pisteet eivät asetu suoralle, malli ei kuvaa tilannetta tai $T_\text{ymp}$ on valittu väärin.

[KUVA: csi03-ln]

### Ajan laskeminen taaksepäin

Kun mallista ratkaistaan aika, saadaan

```latex
t = \tau\,\ln\frac{T_0 - T_\text{ymp}}{T - T_\text{ymp}}
```

missä $t$ on aika, joka on kulunut jäähtymisen alusta siihen hetkeen, jolloin lämpötila on $T$. Tulos riippuu kolmesta suureesta, joista jokaisessa on epävarmuutta. Laske aika siksi myös suureiden ääriarvoilla ja ilmoita vastaus välinä.

```pysahdy
Mitattu lämpötila on jo melkein sama kuin ympäristön lämpötila. Miksi jäähtymisen kestoa ei silloin voi enää arvioida?
---
Nimittäjä $T - T_\text{ymp}$ on lähellä nollaa, joten pienikin virhe ympäristön lämpötilassa muuttaa tulosta paljon. Kun lukema on epävarmuuden sisällä sama kuin ympäristön lämpötila, ajalle ei saada ylärajaa.
```

### Mallin oletukset

Malli olettaa, että kappaleella on joka hetki yksi lämpötila, että ympäristön lämpötila pysyy vakiona ja että aikavakio ei muutu. Kuumalla vedellä oletukset pätevät vain osittain: astia lämpenee alussa, vettä haihtuu ja lämpöä siirtyy myös säteilemällä. Siksi mittauspisteet poikkeavat mallista eniten alussa.

## Tutkimus 1: Veden jäähtyminen {Tutkimus1}

**Tutkimuskysymys:** Noudattaako veden jäähtyminen jäähtymismallia, ja miten veden määrä vaikuttaa aikavakioon?

**Välineet:** lämpömittari tai lämpötila-anturi, kello, kaksi samanlaista astiaa, lämmintä vettä, vaaka tai mittalasi, taulukkolaskentaohjelma tai millimetripaperi.

Veden lämpötila on enintään $60\,{}^\circ\text{C}$. Opettaja kertoo turvaohjeet ennen työn alkua.

[KUVA: csi03-koe]

1. Sopikaa roolit: mittaaja, ajanottaja, kirjaaja ja tarkistaja. Vaihtakaa rooleja kokeiden välillä.
2. Mitatkaa huoneen lämpötila astioiden vierestä ennen koetta ja sen jälkeen. Näiden keskiarvo on $T_\text{ymp}$ ja niiden ero kertoo sen epävarmuudesta.
3. Kaatakaa toiseen astiaan vähän ja toiseen noin kaksi kertaa enemmän lämmintä vettä. Kirjatkaa veden massa tai tilavuus.
4. Pitäkää lämpömittarin pää keskellä vettä, ei pohjassa eikä seinässä. Sekoittakaa vettä kevyesti ennen jokaista lukemaa.
5. Lukekaa kummankin astian lämpötila minuutin välein $20\,\text{min}$ ajan. Kirjatkaa aika ja lämpötila taulukkoon heti.
6. Laskekaa taulukkoon sarakkeet $T - T_\text{ymp}$ ja $\ln\,(T - T_\text{ymp})$. Aloittakaa laskeminen jo mittauksen aikana.
7. Piirtäkää kaksi kuvaajaa: lämpötila ajan funktiona ja $\ln\,(T - T_\text{ymp})$ ajan funktiona.
8. Sovittakaa logaritmikuvaajan pisteisiin suora ja laskekaa aikavakio kulmakertoimesta kummallekin astialle.
9. Arvioikaa aikavakion epävarmuus: toistakaa sovitus, kun $T_\text{ymp}$ on epävarmuutensa verran suurempi ja pienempi. Ilmoittakaa tulos muodossa $\tau \pm \Delta\tau$.
10. Asettakaa simulaatioon oma alkulämpötilanne, ympäristön lämpötilanne ja aikavakionne. Verratkaa mallin käyrää omiin pisteisiinne: missä kohdassa ne eroavat eniten?

| $t$ ($\text{min}$) | $T$ (${}^\circ\text{C}$) | $T - T_\text{ymp}$ ($\text{K}$) | $\ln\,(T - T_\text{ymp})$ |
|---|---|---|---|
| $0$ | | | |
| $1$ | | | |
| … | | | |

**Vähimmäistulos:** yhden astian aikavakio epävarmuuksineen ja yksi virke siitä, missä malli ei sovi mittauksiin. Jos mittaus ei ehdi valmiiksi, opettaja antaa valmiin mittaussarjan analysoitavaksi.

**Tutkintakansioon:** kirjatkaa päiväkirjaan aikavakiot, niiden epävarmuudet ja mallin rajat. Tämä tulos on menetelmän testi, ei vielä todiste tapauksesta.

## Tutkimus 2: Laitteen lämpöhistoria {Tutkimus2}

**Tutkimuskysymys:** Mitä Havainto-1:n lämpötila-aineisto kertoo laitteen lämpöhistoriasta, ja mille aikavälille laitteen kellolla mahdolliset muutokset sijoittuvat?

**Aineisto:** todiste EV-03, jonka opettaja jakaa tunnilla. Siinä on laitteen telemetriatiedosto ja tapahtumaloki. Telemetriassa ovat laitteen ilma-anturin lämpötila, kylmälaukun lämpötila, kosteus, hiilidioksidipitoisuus, akun jännite, ulkoisen virran tila ja kuorma. Tiedosto on tekstitiedosto, jossa sarakkeet on erotettu puolipisteellä ja desimaalierotin on pilkku. Kaikki ajat ovat **laitteen omaa kelloa**, jonka virhettä ei ole tarkistettu.

1. Avatkaa tiedosto taulukkolaskentaan ja tarkistakaa, että luvut tulivat luvuiksi eivätkä tekstiksi.
2. Piirtäkää jokainen kanava ajan funktiona. Älkää vielä tulkitko mitään.
3. Merkitkää kuvaajiin ja tapahtumalokiin kohdat, joissa jokin kanava muuttuu tai aineistoa puuttuu. Kirjatkaa jokaisesta kohdasta **havainto**: mikä kanava, mikä kellonaika, mitä näkyy.
4. Kirjatkaa ennuste: jos jokin lämpötila alkaa muuttua, mille aikavälille arvioitte muutoksen alun silmämääräisesti?
5. Jos jokin lämpötilan osa näyttää lähestyvän vakioarvoa, testatkaa jäähtymismallia siihen. Päättäkää ensin, mikä $T_\text{ymp}$ on ja kuinka epävarma se on. Tarvittavan lisätiedon ympäristöstä saatte opettajalta.
6. Piirtäkää tälle osalle $\ln\,(T - T_\text{ymp})$ ajan funktiona. Jos pisteet ovat suoralla, laskekaa aikavakio.
7. Jos muutoksen alku ei näy aineistossa, laskekaa se mallista: valitkaa $T_0$ aineistosta ennen muutosta ja laskekaa, kuinka kauan ennen ensimmäistä mittauspistettä muutos alkoi.
8. Toistakaa lasku suureiden ääriarvoilla ($T_\text{ymp}$, $T_0$, $\tau$). Ilmoittakaa tulos aikavälinä laitteen kellolla.
9. Lukekaa henkilöiden lausunnot uudelleen. Onko niissä väitteitä, joita tämä aineisto voi tukea tai olla tukematta? Kirjatkaa väite, mitä sen pitäisi näkyä aineistossa ja mitä aineistossa näkyy.

**Vähimmäistulos:** kuvaaja lämpötilasta ajan funktiona, havainnot kellonaikoineen ja karkea aikaväli ilman sovitusta. Sovitettu aikahaarukka on laajennus.

**Tutkintakansioon:** yksi rivi tutkintataululle. Kirjatkaa havainto, aikahaarukka laitteen kellolla, mitä tulos tukee ja mitä vastaan se puhuu, luotettavuus ja se, mitä tuloksesta ei voi päätellä.

## Esimerkki 1: Aikavakio kuvaajasta

Vesilasi jäähtyy huoneessa, jonka lämpötila on $22{,}0 \pm 1{,}0\,{}^\circ\text{C}$. Veden lämpötila mitataan neljän minuutin välein.

| $t$ ($\text{min}$) | $0$ | $4$ | $8$ | $12$ | $16$ | $20$ |
|---|---|---|---|---|---|---|
| $T$ (${}^\circ\text{C}$) | $58{,}0$ | $52{,}9$ | $48{,}3$ | $44{,}9$ | $41{,}6$ | $38{,}8$ |

Mikä on veden jäähtymisen aikavakio epävarmuuksineen?

<!-- vaihe -->

**Annettu ja kysytty.** Tiedetään kuusi mittauspistettä ja $T_\text{ymp} = 22{,}0 \pm 1{,}0\,{}^\circ\text{C}$. Kysytään aikavakiota $\tau$ ja sen epävarmuutta.

<!-- vaihe -->

**Periaate.** Jos jäähtyminen noudattaa jäähtymismallia, pisteet $(t,\ \ln\,(T - T_\text{ymp}))$ ovat suoralla. Aikavakio saadaan suoran kulmakertoimesta. Suora käyttää kaikkia pisteitä, joten yksittäinen lukuvirhe vaikuttaa vähemmän kuin kahden pisteen laskussa.

<!-- vaihe -->

**Kaava.** Mallista $T = T_\text{ymp} + (T_0 - T_\text{ymp})\,e^{-t/\tau}$ saadaan $\ln\,(T - T_\text{ymp}) = \ln\,(T_0 - T_\text{ymp}) - \tfrac{t}{\tau}$. Suoran kulmakerroin on $k = -\tfrac{1}{\tau}$, joten $\tau = -\tfrac{1}{k}$.

<!-- vaihe -->

**Muunnokset.** Yksikkömuunnoksia ei tarvita: aika pidetään minuutteina, ja lämpötilaero on sama kelvineinä ja celsiusasteina. Lasketaan taulukkoon logaritmit, kun $T_\text{ymp} = 22{,}0\,{}^\circ\text{C}$.

| $t$ ($\text{min}$) | $0$ | $4$ | $8$ | $12$ | $16$ | $20$ |
|---|---|---|---|---|---|---|
| $T - T_\text{ymp}$ ($\text{K}$) | $36{,}0$ | $30{,}9$ | $26{,}3$ | $22{,}9$ | $19{,}6$ | $16{,}8$ |
| $\ln\,(T - T_\text{ymp})$ | $3{,}584$ | $3{,}431$ | $3{,}270$ | $3{,}131$ | $2{,}976$ | $2{,}821$ |

[KUVA: csi03-esim1]

<!-- vaihe -->

**Sijoitus.** Pisteisiin sovitettu suora kulkee pisteiden $(0\,\text{min};\ 3{,}58)$ ja $(20\,\text{min};\ 2{,}82)$ kautta. Kulmakerroin on $k = \dfrac{2{,}82 - 3{,}58}{20\,\text{min} - 0\,\text{min}} = -0{,}0380\,\tfrac{1}{\text{min}}$, joten $\tau = -\dfrac{1}{k} = \dfrac{1}{0{,}0380\,\tfrac{1}{\text{min}}} = 26{,}3\,\text{min}$.

Sama sovitus toistetaan ympäristön lämpötilan ääriarvoilla. Kun $T_\text{ymp} = 21{,}0\,{}^\circ\text{C}$, saadaan $\tau = 27{,}4\,\text{min}$. Kun $T_\text{ymp} = 23{,}0\,{}^\circ\text{C}$, saadaan $\tau = 25{,}3\,\text{min}$.

<!-- vaihe -->

**Vastaus.** Aikavakio on $\tau = 26 \pm 1\,\text{min}$. Epävarmuus on yhden minuutin luokkaa, joten tulos ilmoitetaan minuutin tarkkuudella.

<!-- vaihe -->

**Järkevyys.** Ajassa $26\,\text{min}$ lämpötilaeron pitäisi pienentyä $37\,\%$:iin eli arvoon $0{,}37 \cdot 36{,}0\,\text{K} \approx 13\,\text{K}$. Mittauksessa ero on $20\,\text{min}$ kohdalla $16{,}8\,\text{K}$ ja pienenee yhä, joten tulos on uskottava. Pisteet ovat lähellä suoraa, joten malli sopii tähän mittaukseen.

## Esimerkki 2: Milloin lämpeneminen alkoi

Maitotölkki otetaan jääkaapista, jonka lämpötila on $6{,}0\,{}^\circ\text{C}$, ja jätetään keittiön pöydälle. Keittiön lämpötila on $22{,}0 \pm 1{,}0\,{}^\circ\text{C}$. Tölkin kylkeen teipattu lämpötilamittari käynnistetään vasta myöhemmin: sen kellon mukaan lämpötila on kello 10:30 $12{,}0\,{}^\circ\text{C}$ ja kello 10:40 $15{,}6\,{}^\circ\text{C}$. Lukematarkkuus on $0{,}1\,{}^\circ\text{C}$.

Milloin tölkki otettiin jääkaapista?

<!-- vaihe -->

**Annettu ja kysytty.** Alkulämpötila $T_0 = 6{,}0\,{}^\circ\text{C}$, ympäristö $T_\text{ymp} = 22{,}0 \pm 1{,}0\,{}^\circ\text{C}$, lukemat $T_1 = 12{,}0\,{}^\circ\text{C}$ (10:30) ja $T_2 = 15{,}6\,{}^\circ\text{C}$ (10:40), niiden väli $\Delta t = 10\,\text{min}$. Kysytään lämpenemisen alkuhetkeä.

<!-- vaihe -->

**Periaate.** Tölkki lämpenee kohti huoneen lämpötilaa, ja lämpötilaero pienenee eksponentiaalisesti kuten jäähtymisessä. Kahdesta lukemasta saadaan aikavakio. Sen jälkeen lasketaan taaksepäin, kuinka kauan ennen ensimmäistä lukemaa lämpötila oli $T_0$.

<!-- vaihe -->

**Kaava.** Lämpötilaero kirjoitetaan positiivisena muodossa $T_\text{ymp} - T$. Kahden lukeman välillä $\dfrac{T_\text{ymp} - T_2}{T_\text{ymp} - T_1} = e^{-\Delta t/\tau}$, joten $\tau = \dfrac{\Delta t}{\ln\dfrac{T_\text{ymp} - T_1}{T_\text{ymp} - T_2}}$. Alusta ensimmäiseen lukemaan kulunut aika on $t_1 = \tau\,\ln\dfrac{T_\text{ymp} - T_0}{T_\text{ymp} - T_1}$.

<!-- vaihe -->

**Muunnokset.** Yksikkömuunnoksia ei tarvita. Lämpötilaerot ovat $T_\text{ymp} - T_0 = 16{,}0\,\text{K}$, $T_\text{ymp} - T_1 = 10{,}0\,\text{K}$ ja $T_\text{ymp} - T_2 = 6{,}4\,\text{K}$.

<!-- vaihe -->

**Sijoitus.** $\tau = \dfrac{10\,\text{min}}{\ln\dfrac{10{,}0\,\text{K}}{6{,}4\,\text{K}}} = \dfrac{10\,\text{min}}{0{,}446} = 22{,}4\,\text{min}$ ja $t_1 = 22{,}4\,\text{min} \cdot \ln\dfrac{16{,}0\,\text{K}}{10{,}0\,\text{K}} = 22{,}4\,\text{min} \cdot 0{,}470 = 10{,}5\,\text{min}$.

Sama lasku ääriarvoilla: kun $T_\text{ymp} = 21{,}0\,{}^\circ\text{C}$, saadaan $t_1 = 10{,}0\,\text{min}$, ja kun $T_\text{ymp} = 23{,}0\,{}^\circ\text{C}$, saadaan $t_1 = 11{,}0\,\text{min}$. Kun myös lukemat saavat poiketa $0{,}1\,{}^\circ\text{C}$, väli on $9{,}3$–$11{,}9\,\text{min}$.

<!-- vaihe -->

**Vastaus.** Tölkki otettiin jääkaapista mittarin kellon mukaan noin kello 10:18–10:21. Yhtä kellonaikaa ei voi antaa, koska huoneen lämpötila ja lukemat tunnetaan vain tietyllä tarkkuudella.

<!-- vaihe -->

**Järkevyys.** Kymmenessä minuutissa ennen kello 10:30 lämpötila nousi $6{,}0\,\text{K}$ ja seuraavassa kymmenessä minuutissa $3{,}6\,\text{K}$. Lämpeneminen hidastuu, kuten mallin mukaan pitääkin. Tulos ei kerro, kuka tölkin otti, eikä sitä, onko mittarin kello oikeassa. Lisäksi mittari mittaa tölkin pintaa, ei maidon keskiosaa, joten yhden lämpötilan oletus pätee vain likimain.

## Mitä todiste kertoo ja mitä se ei kerro {Todiste}

Lämpötila-aineisto on mittaustulos, ei kertomus. Se voi tukea väitettä tai olla tukematta sitä, mutta se ei yksin osoita, mitä tapahtui tai kuka teki mitään.

| Aineistosta voi päätellä | Aineistosta ei voi päätellä |
|---|---|
| mitä anturi mittasi milläkin laitteen kellon hetkellä | mikä todellinen kellonaika oli, ennen kuin laitteen kello on tarkistettu |
| sopiiko jäähtymismalli johonkin aineiston osaan | missä laite oli: käyrä kertoo ympäristön lämpötilasta, ei paikasta |
| aikavakion ja muutoksen alun aikavälinä, jos malli sopii | kuka laitetta käsitteli tai miksi |
| mitkä kanavat muuttuivat samaan aikaan ja mitkä eri aikaan | mitä tapahtui silloin, kun aineistoa ei ole |

Kirjoita tulos aina niin, että lukija näkee epävarmuuden: ”muutos alkoi laitteen kellolla välillä …”, ei ”muutos alkoi kello …”. Sano myös, mihin oletuksiin väli perustuu. Jos toinen ryhmä saa eri välin, vertaa oletuksia, älä lopputuloksia.

## Yleisiä virheitä {Virheet}

- **Logaritmi väärästä suureesta.** Suora saadaan lämpötilaerosta $T - T_\text{ymp}$, ei lämpötilasta $T$.
- **Tasainen jäähtyminen.** Lämpötila ei laske yhtä monta astetta minuutissa: jäähtyminen hidastuu, kun ero ympäristöön pienenee.
- **Aikavakio on jäähtymisaika.** Ajassa $\tau$ ero pienenee $37\,\%$:iin, ei nollaan. Kappale ei mallin mukaan koskaan saavuta tarkasti ympäristön lämpötilaa.
- **Yksi kellonaika vastauksena.** Tulos ilman aikaväliä näyttää tarkemmalta kuin se on.
- **Laitteen kello on oikea aika.** Laitteen kello voi olla edellä tai jäljessä. Kello tarkistetaan vasta myöhemmin riippumattomalla aineistolla.
- **Kaksi samaan aikaan tapahtunutta muutosta on sama tapahtuma.** Samanaikaisuus ei kerro syytä.

## Kertaa tarvittaessa {Kertaa}

- Lämpö, sisäenergia ja energian säilyminen: [*Sisäenergia, lämpömäärä ja energian säilyminen*](fy3-5.html).
- Lämpökapasiteetti ja lämpömäärä: [*Aineen lämpeneminen ja jäähtyminen*](fy3-6.html).
- Lämmön siirtyminen: [*Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos*](fy3-12.html).
- Mittauksen epävarmuus: [*Mittaaminen ja mittauksen luotettavuus*](fy1-3.html). Suoran sovitus: [*Graafinen esitys ja suoran sovittaminen*](fy1-4.html).
- Ohjeet taulukkolaskentaan: [*Suoran sovittaminen mittauspisteisiin*](tvt-suoran-sovitus.html) ja [*Kulmakertoimen epävarmuus*](tvt-epavarmuus.html).
- Sama koe laajempana tutkimuksena: [*Kuuman veden jäähtyminen*](fy10-jaahtyminen.html).

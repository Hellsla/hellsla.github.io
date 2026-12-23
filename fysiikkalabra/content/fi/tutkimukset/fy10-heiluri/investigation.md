# Putoamiskiihtyvyyden määrittäminen heilurin avulla

> **Tutkimuskysymys:** Mistä heilurin jaksonaika riippuu, ja kuinka suuri on putoamiskiihtyvyys mittauspaikallasi?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: laboratorion työpöydällä on statiivi, jonka varresta riippuu langan varassa metallikuula. Kuula on piirretty useaan kohtaan pienen heilahduksen aikana. Pöydällä ovat rullamitta, sekuntikello, lankarulla ja sakset." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy10/fy10-heiluri-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

Vapaasti putoava kappale on ohi hetkessä, joten sen kiihtyvyyttä on vaikea mitata tarkasti tavallisilla välineillä. Heiluri toistaa samaa liikettä yhä uudelleen, ja sen tahti riippuu putoamiskiihtyvyydestä. Tässä tutkimuksessa selvität mittaamalla, mistä heilurin jaksonaika riippuu, ja määrität putoamiskiihtyvyyden pelkän langan, kuulan, mittanauhan ja kellon avulla. Mittaa, piirrä ja päättele itse: tämä sivu kertoo, mitä tutkitaan, ja tukee sinua niin paljon kuin valitsemasi työtapa lupaa.

## Tutkimustehtävä

**Selvitettävä:** mistä heilurin jaksonaika riippuu, ja kuinka suuri putoamiskiihtyvyys $g$ on mittauspaikallasi epävarmuuksineen.

**Päätät itse** työtavan mukaan:

- **Itsenäinen työtapa:** päätät kaiken: mitä heilurin ominaisuutta muutat ja mitkä pidät vakioina, arvot ja mittauspisteiden määrän, toistojen määrän, tavan mitata jaksonaika ja pituus, miten testaat muiden ominaisuuksien vaikutuksen, kuvaajan akselit perusteluineen ja tavan arvioida epävarmuus.
- **Osittain ohjattu työtapa:** sivu antaa muuttujan, kuvaajan akselit ja kaksi tapaa arvioida epävarmuus, joista valitset toisen. Pituudet, heilahdusten ja toistojen määrän, mittaustavat ja tarkistusmittauksen järjestelyn päätät itse.
- **Ohjattu työtapa:** sivu kiinnittää nämä valinnat, ja sinä perustelet ne raportissa.

::: tuki I
**Itsenäinen työtapa.** Laajennus, heilahduskulman vaikutuksen tutkiminen, kuuluu työhösi: arvioi sen avulla, oliko päämittauksesi heilahduskulma riittävän pieni.
:::

## Ennusta

Kirjoita ennusteesi vihkoon tai työselostuksen hypoteesiksi ennen kuin luet eteenpäin ja ennen kuin mittaat:

1. Vaikuttaako jaksonaikaan langan pituus, kuulan massa tai se, kuinka kauas sivulle kuula vedetään? Arvioi kunkin kohdalla, kasvaako jaksonaika, pieneneekö se vai pysyykö se samana.
2. Jos langan pituus nelinkertaistuu, mitä arvelet tapahtuvan jaksonajalle?
3. Millainen on kuvaaja, jossa pystyakselilla on jaksonaika ja vaaka-akselilla langan pituus: suora vai käyrä?
4. Kumpi on mittauksessa todennäköisesti suurempi epävarmuuden lähde, pituuden vai ajan mittaaminen? Miksi?

Perustele ennusteesi fysiikan avulla. Palaat siihen johtopäätöksissä.

## Tutkimuskysymyksestä mitattaviksi suureiksi

Putoamiskiihtyvyyttä ei voi lukea suoraan mistään mittarista. Ennen kuin luet eteenpäin, kirjaa:

1. Mitä heilurin ominaisuutta muuttamalla voisit saada putoamiskiihtyvyyden selville, ja mitkä ominaisuudet pidät silloin vakioina?
2. Yksi heilahdus edestakaisin kestää vain sekunnin tai pari. Miten saat jaksonajan mitattua mahdollisimman tarkasti käsin otetulla ajalla?
3. Mistä kohdasta mihin kohtaan heilurin pituus mitataan?

## Teoriaa lyhyesti

Heiluri on **jaksollisessa liikkeessä**: se toistaa samaa liikettä. **Jaksonaika** $T$ on aika, jossa heiluri tekee yhden kokonaisen heilahduksen edestakaisin eli palaa samaan kohtaan liikkuen samaan suuntaan. Jaksonajan yksikkö on sekunti.

Kun kuula vedetään sivuun ja päästetään irti, sen paino vetää sitä kohti radan alinta kohtaa. Kuula ohittaa alimman kohdan suurimmalla nopeudellaan, nousee toiselle puolelle, pysähtyy hetkeksi kääntökohdassa ja palaa takaisin. Mitä suurempi putoamiskiihtyvyys on, sitä voimakkaammin paino palauttaa kuulaa kohti alinta kohtaa ja sitä lyhyempi jaksonaika on. [[apua:fy1-6|Putoamiskiihtyvyys]]

<svg data-fig="setup" viewBox="0 0 600 400" role="img" aria-label="Kaaviokuva. Kuula riippuu langan varassa ripustuskohdasta. Heilurin pituus l mitataan ripustuskohdasta kuulan keskipisteeseen. Kuula on vedetty sivuun niin, että lanka on kulmassa theta pystysuoraan nähden. Katkoviiva näyttää kuulan radan ja pystysuoran, ja haaleampi kuula on radan alimmassa kohdassa. Kulma on piirretty selvyyden vuoksi suuremmaksi kuin mittauksissa." style="max-width:100%;font-size:24px">
  <image href="pics/fy10/fy10-heiluri-setup.webp" x="0" y="0" width="600" height="406.2" preserveAspectRatio="none"/>
  <foreignObject x="312" y="127.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\theta$</div></foreignObject>
  <foreignObject x="198" y="170.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$l$</div></foreignObject>
  <foreignObject x="358" y="75.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{ripustuskohta}$</div></foreignObject>
  <foreignObject x="196" y="349.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{kuulan keskipiste}$</div></foreignObject>
</svg>

**Heilurin pituus** $l$ on etäisyys ripustuskohdasta kuulan keskipisteeseen, ja **heilahduskulma** $\theta$ on langan suurin kulma pystysuoraan nähden. Värähtelyliikettä käsitellään tarkemmin moduulissa FY5. Siellä osoitetaan, että heilurin jaksonaika on

```latex
T = 2\pi\sqrt{\frac{l}{g}}
```

missä $T$ on jaksonaika, $l$ heilurin pituus ja $g$ putoamiskiihtyvyys. Malli pätee, kun

- heilahduskulma on pieni, korkeintaan noin kymmenen astetta,
- kuula on pieni verrattuna langan pituuteen, joten sen voi ajatella pisteeksi langan päässä,
- langan massa on pieni verrattuna kuulan massaan eikä lanka veny,
- ilmanvastus on pieni ja kuula heilahtaa yhdessä tasossa eikä kiertele soikealla radalla.

Malli kertoo myös, mistä jaksonaika sen mukaan ei riipu. Älä luota siihen pelkän kaavan perusteella, vaan testaa se: tarkistusmittaus kuuluu tähän työhön kaikissa työtavoissa.

Kun malli tunnetaan, putoamiskiihtyvyys voidaan päätellä mittaamalla jaksonaika ja pituus. Yksittäisestä mittauksesta saatu arvo ei kuitenkaan kerro, päteekö malli. Siksi $g$ kannattaa määrittää kuvaajasta, jossa on mittauksia usealla pituudella.

## Suunnittele

Ennen mittaamista päätä ja kirjaa ylös, mitä muutat, mitä mittaat ja mitä pidät vakiona. Suunnittele myös tarkistusmittaus, jolla testaat ennusteesi 1: vaikuttavatko kuulan massa ja heilahduskulma jaksonaikaan?

::: tuki O
**Ohjattu.** Muutat heilurin pituutta $l$ ja mittaat jokaisella pituudella jaksonajan $T$. Vakiona pidät kuulan, langan ja pienen heilahduskulman: vedä kuula sivuun enintään noin kymmenesosa heilurin pituudesta. Käytä ainakin kuutta pituutta mahdollisimman tasaisin välein, lyhimmästä noin $0{,}20\,\text{m}$:stä niin pitkään kuin statiivi sallii. Mittaa jokaisella pituudella kymmenen kokonaisen heilahduksen aika kolme kertaa.
:::

::: tuki OO
**Osittain ohjattu.** Muuttuja on heilurin pituus. Päätä itse, mitä pituuksia käytät, kuinka monen heilahduksen ajan mittaat kerralla, montako toistoa teet ja miten pidät heilahduskulman pienenä. Suunnittele lisäksi tarkistusmittaus: millä pituudella, millä toisella kuulalla ja millä suuremmalla heilahduskulmalla (esimerkiksi noin $40^\circ$) testaat massan ja kulman vaikutuksen. Massan testaat pienellä kulmalla. Kirjaa päätöksesi perusteluineen.
:::

::: tuki O OO
Mieti ainakin näitä:

- Miten kiinnität langan niin, että ripustuskohta pysyy paikallaan eikä lanka liu'u koukussa heilahdusten aikana?
- Mistä kohdasta kuulaa mittaat pituuden, ja miten mittaat sen samalla tavalla jokaisella pituudella?
- Miksi pituudet kannattaa valita mahdollisimman laajalta väliltä?
- Missä radan kohdassa kuula on helpointa havaita tarkasti, kun käynnistät ja pysäytät kellon?
:::

::: tuki O
**Vihje ajanottoon.** Käynnistä kello, kun kuula ohittaa radan alimman kohdan, ja laske "nolla". Laske jokainen kerta, kun kuula ohittaa saman kohdan samaan suuntaan, ja pysäytä kello lukuun "kymmenen". Alimmassa kohdassa kuula liikkuu nopeimmin, joten ohitushetki näkyy terävämmin kuin kääntökohdassa, jossa kuula on hetken lähes paikallaan. Päästä kuula irti ilman vauhtia ja odota pari heilahdusta ennen kuin aloitat ajanoton.
:::

## Mittaa

Kirjaa alkuperäiset mittaustulokset taulukkoon heti mittauksen aikana: jokainen toisto omaan sarakkeeseensa ja niistä lasketut suureet mitattujen oikealle puolelle.

::: tuki O
Voit käyttää esimerkiksi tällaista taulukkoa. Siinä $t_{10}$ on kymmenen heilahduksen aika.

| $l\,(\text{m})$ | $t_{10}\,(\text{s})$, mittaus 1 | $t_{10}\,(\text{s})$, mittaus 2 | $t_{10}\,(\text{s})$, mittaus 3 | $\bar{t}_{10}\,(\text{s})$ | $T = \dfrac{\bar{t}_{10}}{10}\,(\text{s})$ | $T^2\,(\text{s}^2)$ |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |

Mittaa pituus ripustuskohdasta kuulan keskipisteeseen. Keskipistettä on vaikea osua mittanauhalla, joten voit mitata langan pituuden ripustuskohdasta kuulan yläpintaan ja lisätä siihen kuulan säteen. Tee kaikki pituudet samalla tavalla.
:::

**Tarkistusmittaus.** Mittaa yhdellä pituudella jaksonaika myös kuulalla, jonka massa on selvästi erilainen, ja selvästi suuremmalla heilahduskulmalla, esimerkiksi noin $40^\circ$. Pieni kulma ei riitä kulman vaikutuksen näkemiseen, koska käsin otetun ajan epävarmuus voi peittää pienen eron. Kirjaa nämäkin tulokset toistoineen.

::: tuki O
Tee tarkistusmittaus päämittauksesi pisimmällä pituudella, jolta sinulla on jo tulos tavallisella kuulalla ja pienellä kulmalla. Mittaa samalla pituudella kymmenen heilahduksen aika kolme kertaa:

- toisella kuulalla, jonka massa on selvästi erilainen, kun vedät sen sivuun enintään noin kymmenesosan heilurin pituudesta
- tavallisella kuulalla, kun vedät sen sivuun noin kuusikymmentä prosenttia heilurin pituudesta, jolloin kulma on noin $40^\circ$ ($\sin 40^\circ \approx 0{,}64$). Suurella kulmalla heilahdus vaimenee nopeammin, joten aloita ajanotto heti ensimmäisestä alimman kohdan ohituksesta. Mittaa silti kymmenen heilahduksen aika, jotta pieni ero jaksonajoissa erottuu ajanoton epävarmuudesta.

Punnitse molemmat kuulat. Jos toinen kuula on eri kokoinen, säädä langan pituutta niin, että pituus kuulan keskipisteeseen pysyy samana. Kirjaa tulokset samanlaiseen taulukkoon, jossa ensimmäisessä sarakkeessa on pituuden sijasta kuula ja kulma.
:::

Muista mittausepävarmuus: arvioi, kuinka tarkasti mittaat pituuden ja ajan, ja kirjaa arviot ylös. Toistomittausten hajonta kertoo, kuinka paljon ajanotto vaihtelee. [[apua:fy1-3|Toistomittausten keskiarvo ja epävarmuus]]

## Käsittele tulokset

Piirrä mittaustuloksista kuvaaja, jonka kulmakertoimesta saat putoamiskiihtyvyyden. Mieti ensin, mitkä suureet akseleille on valittava, jotta mallin mukainen kuvaaja on suora. Merkitse akseleille suureet ja yksiköt. Piirrä mittauspisteet, älä yhdistä niitä murtoviivalla, ja sovita pisteisiin suora. [[apua:fy1-4|Suoran sovittaminen ja kulmakertoimen tulkinta]]

::: tuki O
Valitse pystyakselille jaksonajan neliö $T^2$ ja vaaka-akselille heilurin pituus $l$.
:::

Kirjoita sovitetun suoran yhtälö ja vastaa:

1. Perustele, miksi valitsemillasi akseleilla mallin mukainen kuvaaja on suora. Mikä suure kulmakerroin on, ja mikä on sen yksikkö?
2. Miten putoamiskiihtyvyys saadaan kulmakertoimesta? Laske $g$.
3. Ovatko pisteet suoralla? Kulkeeko suora origon kautta? Jos ei, mistä vakiotermi voi johtua?

::: tuki O OO
**Vihje akseleihin.** Korota mallin $T = 2\pi\sqrt{l/g}$ molemmat puolet toiseen potenssiin ja katso, miten $T^2$ riippuu pituudesta $l$. Mitä kulmakerroin silloin on?
:::

Kuvaajan sovitukseen ja jaksonajan neliön laskemiseen käytä Graphical Analysis Pro -ohjelmaa. Ruukkilabran ohjeet: [[ohje:tvt-suoran-sovitus|Suoran sovittaminen]], [[ohje:tvt-kulmakerroin|Kulmakertoimen tulkinta]] ja [[ohje:tvt-taulukkolaskenta|Taulukko ja lasketut sarakkeet]].

## Epävarmuus ja luotettavuus

::: tuki O OO
**Tarkista perustelusi akseleista tästä.** Kuvaaja jaksonajasta $T$ pituuden $l$ funktiona on käyrä, koska $T$ riippuu pituuden neliöjuuresta. Kun mallin molemmat puolet korotetaan toiseen, saadaan

```latex
T^2 = \frac{4\pi^2}{g}\cdot l
```

joten jaksonajan neliö pituuden funktiona on origon kautta kulkeva suora, jonka kulmakerroin on $a = \dfrac{4\pi^2}{g}$. Kulmakertoimen yksikkö on $\text{s}^2/\text{m}$, ja putoamiskiihtyvyys on $g = \dfrac{4\pi^2}{a}$.

<svg data-fig="model" viewBox="0 0 600 330" role="img" aria-label="Kuvaaja: jaksonajan neliö T toiseen heilurin pituuden l funktiona mallin mukaan. Kuvaaja on origon kautta kulkeva suora. Suoralle on merkitty kaksi pistettä ja niiden välinen muutos: vaakasuunnassa delta l ja pystysuunnassa delta T toiseen. Kulmakerroin on delta T toiseen jaettuna delta l:llä, ja se on neljä pii toiseen jaettuna g:llä. Kuvaajassa ei ole mittauspisteitä." style="max-width:100%;font-size:24px">
  <line x1="89" y1="280" x2="484" y2="280" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,280 L483,286 L483,274 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="90" y1="281" x2="90" y2="36" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M90,24 L96,37 L84,37 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="60" y="285.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="265.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$l$</div></foreignObject>
  <foreignObject x="104" y="15.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$T^2$</span></div></foreignObject>
  <polyline points="90,280 451,83.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="204" y1="218" x2="394" y2="218" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="394" y1="218" x2="394" y2="114.5" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="282.5" y="223.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\Delta l$</div></foreignObject>
  <foreignObject x="404" y="151.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\Delta (T^2)$</div></foreignObject>
  <foreignObject x="105" y="53" width="120" height="58" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\dfrac{\Delta (T^2)}{\Delta l} = \dfrac{4\pi^2}{g}$</div></foreignObject>
</svg>

Jos pituus on mitattu joka kerta samasta väärästä kohdasta, esimerkiksi kuulan yläpintaan keskipisteen sijasta, jokaisesta pituudesta puuttuu sama matka. Silloin suora siirtyy, ja kuvaajaan tulee vakiotermi, mutta kulmakerroin ja siitä laskettu $g$ eivät muutu. Tämä on kuvaajasta määrittämisen etu verrattuna yksittäiseen laskuun $g = \dfrac{4\pi^2 l}{T^2}$.
:::

Ilmoita putoamiskiihtyvyys muodossa $g = (g \pm \Delta g)\,\text{m/s}^2$ ja perustele, miten arvioit epävarmuuden $\Delta g$. Kerro myös, kuinka suuri ajanoton epävarmuus oli ja miten se vaikutti jaksonajan epävarmuuteen.

::: tuki O OO
**Jaksonajan epävarmuus.** Jos mittaat $N$ heilahduksen ajan ja ajanoton epävarmuus on $\Delta t$, jaksonajan epävarmuus on $\Delta T = \dfrac{\Delta t}{N}$: lähtö- ja pysäytyshetken epävarmuus jakautuu kaikille heilahduksille. Ajanoton epävarmuuden voit arvioida toistojen hajonnasta, esimerkiksi suurimpana poikkeamana keskiarvosta. Kun jaksonaika korotetaan toiseen, suhteellinen epävarmuus kaksinkertaistuu: $\dfrac{\Delta (T^2)}{T^2} = 2\cdot\dfrac{\Delta T}{T}$.

**Kulmakertoimen epävarmuus.** Ohjatussa työtavassa käytä jyrkimmän ja loivimman suoran menetelmää. Osittain ohjatussa työtavassa valitse jompikumpi tapa:

- **Sovitusohjelman keskivirhe.** Monet ohjelmat ilmoittavat kulmakertoimen keskivirheen. Käytä sitä epävarmuutena $\Delta a$.
- **Jyrkin ja loivin suora.** Piirrä jyrkin ja loivin suora, jotka vielä sopivat pisteisiin niiden epävarmuuksien rajoissa. Määritä niiden kulmakertoimet $a_\text{max}$ ja $a_\text{min}$ ja arvioi epävarmuus vaihteluvälin puolikkaana: $\Delta a = \dfrac{a_\text{max} - a_\text{min}}{2}$.

Koska $g = \dfrac{4\pi^2}{a}$, putoamiskiihtyvyyden suhteellinen epävarmuus on sama kuin kulmakertoimen: $\dfrac{\Delta g}{g} = \dfrac{\Delta a}{a}$. Pyöristä $\Delta g$ yhteen merkitsevään numeroon ja $g$ samaan desimaaliin.
:::

Vertaa tulostasi taulukkokirjan arvoon, joka on annettu paikkakunnallesi tai lähimmälle paikkakunnalle: mahtuuko taulukkoarvo epävarmuusvälisi sisään? Jos mahtuu, tulos on sopusoinnussa taulukkoarvon kanssa. Jos ei mahdu, etsi syy mittauksistasi.

Pohdi sitten luotettavuutta konkreettisesti: mitkä olivat suurimmat epävarmuuden lähteet, olivatko ne satunnaisia vai systemaattisia, ja mihin suuntaan ne olisivat muuttaneet tulosta? Toteutuivatko mallin ehdot mittauksessasi? Miten parantaisit mittausta?

## Johtopäätökset

Vastaa tutkimuskysymykseen mittaustesi perusteella. Miten jaksonaika riippuu heilurin pituudesta, ja kuinka suuri putoamiskiihtyvyys on epävarmuuksineen? Viittaa kuvaajaan, esimerkiksi "kuvaajasta 1 nähdään, että …". Vaikuttivatko kuulan massa ja heilahduskulma jaksonaikaan tarkistusmittauksesi perusteella, eli erosivatko jaksonajat toisistaan enemmän kuin niiden epävarmuus? Arvioi myös, kuinka pienen eron mittauksesi olisi pystynyt paljastamaan: jos ero jää epävarmuuden sisään, vaikutus voi silti olla olemassa mutta liian pieni mittauksesi erottamaan. Vertaa tätä ennusteeseesi 1. Perustele tarkistusmittauksen tuloksen avulla, miksi muutit juuri sitä suuretta, jota muutit, ja miksi pidit muut vakioina. Vertaa tulosta muihin ennusteisiisi: mikä osui oikeaan ja mikä ei?

## Raportoi

Kirjoita työstä työselostus FY10:n työselostuspohjalla ja käy läpi sen kaikki osat. Kuvaajien ja tulosten esittämisessä auttaa ohje [[ohje:tvt-tyoselostus|Kuvaajat ja tulokset työselostukseen]]. Tässä tutkimuksessa erityisen tärkeitä ovat nämä:

- **Tausta ja teoria:** heilurin jaksonajan malli ehtoineen ja miksi valitsemillasi akseleilla kuvaaja on suora.
- **Koejärjestely ja menetelmä:** mitä muutit, mitä mittasit ja mitä pidit vakiona, miten mittasit pituuden ja miten jaksonajan sekä miten testasit massan ja heilahduskulman vaikutuksen.
- **Mittaustulokset:** jokainen toisto omassa sarakkeessaan ja lasketut suureet niiden oikealla puolella.
- **Tulos:** $g = (g \pm \Delta g)\,\text{m/s}^2$ oikein pyöristettynä ja vertailu taulukkoarvoon.
- **Luotettavuus:** konkreettiset epävarmuuden lähteet, niiden vaikutuksen suunta ja mallin ehtojen toteutuminen.

## Laajennus: suuret heilahduskulmat

Pienten kulmien malli on likimääräinen: todellisuudessa jaksonaika kasvaa hieman, kun heilahduskulma kasvaa. Tutki, kuinka suuri heilahduskulma voi olla ennen kuin ero näkyy mittauksissasi, ja arvioi, oliko päämittauksesi heilahduskulma riittävän pieni.

Pidä heilurin pituus vakiona ja mittaa jaksonaika usealla heilahduskulmalla, pienestä kulmasta noin $45^\circ$:een. Kohtalaisilla kulmilla jaksonaikaa kuvaa hyvin malli

```latex
T = T_0\left(1 + \frac{\theta^2}{16}\right)
```

missä $T_0 = 2\pi\sqrt{\dfrac{l}{g}}$ on pienten kulmien mallin jaksonaika ja heilahduskulma $\theta$ on radiaaneina. Piirrä kuvaaja, joka on mallin mukaan suora, ja tarkista, noudattavatko mittauksesi mallia. Millä heilahduskulmalla jaksonajan kasvu ylittää jaksonajan epävarmuuden?

::: tuki O OO
**Vihjeitä.** Valitse pystyakselille jaksonaika $T$ ja vaaka-akselille heilahduskulman neliö $\theta^2$. Mallin mukaan kuvaaja on suora, jonka vakiotermi on $T_0$ ja kulmakerroin $\dfrac{T_0}{16}$. Muunna asteet radiaaneiksi: $\theta\ (\text{rad}) = \dfrac{\pi}{180^\circ}\cdot\theta\ (^\circ)$. Kulman voit mitata kulmamittarilla ripustuskohdasta tai laskea kuulan vaakasuorasta siirtymästä $x$: $\sin\theta = \dfrac{x}{l}$. Suurilla kulmilla heilahdus pienenee ilmanvastuksen takia nopeammin, joten aloita ajanotto heti ensimmäisestä alimman kohdan ohituksesta. Mittaa silti kymmenen heilahduksen aika ja kirjaa, kuinka paljon kulma pieneni mittauksen aikana.
:::

## Arvioi omaa työtäsi

Arvioi työtäsi työselostuspohjan muistilistalla ja vastaa lisäksi:

- Pystyisikö toinen ryhmä toistamaan mittauksesi kuvauksesi perusteella?
- Perustuuko johtopäätöksesi kuvaajaan ja mittaustuloksiin vai siihen, mitä odotit?
- Mitä tekisit toisin, jos aloittaisit alusta?

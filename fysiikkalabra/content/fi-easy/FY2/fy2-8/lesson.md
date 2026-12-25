# Energiantuotanto, ympäristö ja ilmastonmuutos

> **Miksi** sähkön tuotantotavan valinta ratkaisee, kuinka paljon hiilidioksidia ilmakehään päätyy, vaikka kodin pistorasiasta tulee aina samanlaista sähköä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: keskellä on talo. Sähkö tulee taloon voimalinjaa pitkin. Vasemmalla on hiilivoimala. Sen savupiipusta nousee tummaa savua harmaalle taivaalle. Oikealla on tuulivoimaloita kirkkaan taivaan alla. Talon seinässä on pistorasia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy2/fy2-8-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus
Aurinko lämmittää maanpintaa. Se lähettää maanpinnalle energiaa säteilynä: näkyvänä valona ja lähi-infrapunasäteilynä. Ilmakehä päästää suurimman osan tästä säteilystä läpi. Lämmin maanpinta lähettää energiaa takaisin avaruuteen lämpösäteilynä. Ilmakehän **kasvihuonekaasut** imevät tämän lämpösäteilyn. Tärkeimmät kasvihuonekaasut ovat vesihöyry, hiilidioksidi $\text{CO}_2$ ja metaani $\text{CH}_4$. Ne säteilevät energian uudelleen joka suuntaan. Siksi osa energiasta palaa takaisin maanpinnalle.

Kasvihuonekaasut päästävät siis auringon säteilyn läpi, mutta hidastavat lämpösäteilyn pääsyä pois. Maanpinta pysyy lämpimämpänä kuin ilman niitä. Lasketaan lämpötila, jossa Maa säteilisi avaruuteen yhtä paljon energiaa kuin se saa Auringosta. Lisäksi oletetaan, ettei ilmakehä pidätä lämpösäteilyä. Silloin saadaan noin $-18\,{}^\circ\text{C}$. Tätä laskua kutsutaan säteilytasapainomalliksi. Sen antamaa lämpötilaa kutsutaan efektiiviseksi säteilylämpötilaksi. Maanpinnan keskilämpötila on noin $+15\,{}^\circ\text{C}$. Ero näyttää, kuinka tärkeä **kasvihuoneilmiö** on. Luku $-18\,{}^\circ\text{C}$ ei ole tarkka ennuste pinnan lämpötilasta ilman kasvihuonekaasuja. Silloin muuttuisivat myös esimerkiksi pilvet ja jää. Luonnollinen kasvihuoneilmiö pitää maapallon asuttavana. Ilman sitä merien vesi olisi jäässä.

```pysahdy
Mikä kasvihuonekaasuissa saa maanpinnan pysymään lämpimänä, vaikka ne päästävät auringon säteilyn läpi?
---
Ne hidastavat lämpösäteilyn pääsyä pois avaruuteen. Lisäksi ne säteilevät osan energiasta takaisin maanpinnalle.
```

<svg data-fig="greenhouse" viewBox="0 0 600 440" role="img" aria-label="Periaatekuva, ei mittakaavassa: kasvihuoneilmiö. Auringon säteily (oranssi nuoli) on näkyvää valoa ja lähi-infrapunaa. Se kulkee suurelta osin ilmakehän läpi ja lämmittää maanpinnan. Lämmin maanpinta lähettää lämpösäteilyä ylöspäin (punaiset nuolet). Ilmakehän kasvihuonekaasut imevät sen. Kaasut säteilevät energian uudelleen. Osa energiasta palaa takaisin alas maanpinnalle ja osa karkaa avaruuteen. Nuolten paksuus näyttää suunnan, ei tarkkoja energioita." style="max-width:100%;font-size:24px">
  <image href="pics/fy2/fy2-8-greenhouse.webp" x="-1.3" y="-1.3" width="603" height="449.7" preserveAspectRatio="none"/>
  <foreignObject x="173" y="175.5" width="290" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{ilmakehä (kasvihuonekaasut)}$</div></foreignObject>
  <foreignObject x="230" y="389.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{maanpinta}$</div></foreignObject>
  <foreignObject x="12" y="277.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{auringon}$</div></foreignObject>
  <foreignObject x="12" y="307.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{säteily}$</div></foreignObject>
  <foreignObject x="312" y="285.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{lämpö-}$</div></foreignObject>
  <foreignObject x="312" y="315.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{säteily}$</div></foreignObject>
  <foreignObject x="488" y="275.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{takaisin}$</div></foreignObject>
  <foreignObject x="488" y="305.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{alas}$</div></foreignObject>
  <foreignObject x="288" y="97.5" width="150" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{avaruuteen}$</div></foreignObject>
</svg>

Ongelma on se, että ilmiö voimistuu. Ihminen lisää ilmakehään hiilidioksidia ja metaania. Silloin lämpösäteily pääsee pois entistä hitaammin ja maapallon keskilämpötila nousee. Tätä pitkäaikaista muutosta sanotaan **ilmastonmuutokseksi**. Sää on ilmakehän tila tietyllä hetkellä ja paikassa. Ilmasto on sään pitkän ajan keskiarvo ja vaihtelu tietyllä alueella. Aikaa on yleensä vähintään kolmekymmentä vuotta. Hiilidioksidin pitoisuus ilmakehässä on kasvanut noin $280\,\text{ppm}$:stä (ennen teollistumista) noin $424\,\text{ppm}$:ään (maailmanlaajuinen keskiarvo vuonna 2024, WMO:n kasvihuonekaasutiedote 2025). Hiilidioksidia on silti alle puoli promillea ilmasta. Pieni osuus riittää, koska ilman pääkaasut typpi ja happi eivät juuri ime lämpösäteilyä. Siksi juuri harvat kasvihuonekaasumolekyylit ratkaisevat, kuinka helposti lämpösäteily pääsee pois.

Kuvaaja näyttää Mauna Loan mittausaseman vuosikeskiarvot viiden vuoden välein (NOAA). Katkoviiva on esiteollinen taso.

<svg data-fig="co2" viewBox="0 0 600 440" role="img" aria-label="Kuvaaja: ilmakehän hiilidioksidipitoisuus Mauna Loan mittausasemalla vuosina 1960–2020 viiden vuoden välein. Pitoisuus kasvaa 317 ppm:stä 414 ppm:ään. Katkoviiva näyttää esiteollisen tason 280 ppm. Pystyakseli alkaa arvosta 260 ppm. Se ei ala nollasta." style="max-width:100%;font-size:24px">
  <line x1="125" y1="340" x2="125" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="240.5" y1="340" x2="240.5" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="355.5" y1="340" x2="355.5" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="471" y1="340" x2="471" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="308" x2="500" y2="308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="243.5" x2="500" y2="243.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="179" x2="500" y2="179" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="114.5" x2="500" y2="114.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="50" x2="500" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="340" x2="514" y2="340" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M526,340 L513,346 L513,334 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="341" x2="96" y2="36" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,24 L102,37 L90,37 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="125" y1="340" x2="125" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="96" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1960$</div></foreignObject>
  <line x1="240.5" y1="340" x2="240.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="211.5" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1980$</div></foreignObject>
  <line x1="355.5" y1="340" x2="355.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="326.5" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2000$</div></foreignObject>
  <line x1="471" y1="340" x2="471" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="442" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2020$</div></foreignObject>
  <line x1="89" y1="308" x2="96" y2="308" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="293.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$280$</div></foreignObject>
  <line x1="89" y1="243.5" x2="96" y2="243.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="229" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$320$</div></foreignObject>
  <line x1="89" y1="179" x2="96" y2="179" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="164.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$360$</div></foreignObject>
  <line x1="89" y1="114.5" x2="96" y2="114.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="100" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$400$</div></foreignObject>
  <line x1="89" y1="50" x2="96" y2="50" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="35.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$440$</div></foreignObject>
  <foreignObject x="110" y="15.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$c\ (\text{ppm})$</span></div></foreignObject>
  <line x1="96" y1="308" x2="500" y2="308" stroke="#c92a2a" stroke-width="3" stroke-linecap="butt" stroke-dasharray="10 7"/>
  <foreignObject x="193.5" y="273.5" width="295" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$\text{esiteollinen taso } 280\,\text{ppm}$</div></foreignObject>
  <polyline points="125,248 153.5,243.5 182.5,233.5 211.5,225.5 240.5,212.5 269,201.5 298,188.5 327,177.5 355.5,163 384.5,146.5 413.5,130.5 442.5,113 471,92" fill="none" stroke="#1f2933" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="125" cy="248" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="153.5" cy="243.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="182.5" cy="233.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="211.5" cy="225.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="240.5" cy="212.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="269" cy="201.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="298" cy="188.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="327" cy="177.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="355.5" cy="163" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="384.5" cy="146.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="413.5" cy="130.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="442.5" cy="113" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="471" cy="92" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="102.5" y="209.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$317$</div></foreignObject>
  <foreignObject x="412" y="61.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$414$</div></foreignObject>
  <foreignObject x="265" y="381.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{vuosi}$</div></foreignObject>
</svg>

Lähde: NOAA Global Monitoring Laboratory ja Scripps Institution of Oceanography, Mauna Loan mittausaseman vuosikeskiarvot (gml.noaa.gov/ccgg/trends)

FY3-kurssilla kasvihuoneilmiötä käsitellään myös laskuilla. Se tehdään luvussa *Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos*. Tässä luvussa riittää ymmärtää kaksi asiaa: mitä kaasut tekevät säteilylle ja mistä lisäkaasut tulevat.

<figure class="unit-photo wide"><img src="pics/fy2/gistemp-2025-anomaly-map.webp" alt="Maailmankartta, jossa on paljon punaista. Tummin punainen on pohjoisessa. Kartan alla on väriasteikko."><figcaption>Vuoden 2025 keskilämpötilaa verrataan vuosien 1951–1980 keskiarvoon. Punainen tarkoittaa lämpimämpää ja sininen kylmempää. Harmaa väri tarkoittaa, että alueelta ei ole mittauksia. Kartta on tehty NASAn mittausaineistosta. Se ei ole valokuva.</figcaption></figure>

### Polttoaineet yhdistävät energian ja ilmaston
Fossiilinen polttoaine on esimerkiksi kivihiili, öljy tai maakaasu. Se on muinaisten eliöiden kemiallista energiaa. Kivihiili on syntynyt enimmäkseen kasveista. Öljy ja maakaasu ovat syntyneet meren planktonista. Kun tällainen hiiltä sisältävä polttoaine palaa täydellisesti, sen hiili yhtyy hapen kanssa: $\text{C} + \text{O}_2 \rightarrow \text{CO}_2$. Kemiallinen energia vapautuu lämpönä (luku *Polttoaineet ja lämpöarvo $E = Hm$*). Hiilidioksidi poistuu savukaasujen mukana ilmakehään. Mitä enemmän energiaa otetaan polttamalla hiilipitoisia polttoaineita, sitä enemmän hiilidioksidia vapautuu. Kaikissa polttoaineissa ei ole hiiltä. Esimerkiksi vedyn palaessa hapessa syntyy vain vettä. Kun vetyä poltetaan ilmassa, kuumuudessa voi syntyä myös typen oksideja.

```pysahdy
Miksi vedyn polttaminen ei lisää ilmakehän hiilidioksidia?
---
Vety ei sisällä hiiltä, joten palaessa ei synny $\text{CO}_2$:ta. Kun vety yhtyy happeen, syntyy vettä.
```

Fossiilisen polttoaineen hiili on ollut maan alla miljoonia vuosia. Siksi sen polttaminen lisää ilmakehän hiilidioksidia. Biomassan, esimerkiksi puun, hiili on sitoutunut eli varastoitunut kasveihin vasta vuosikymmenten aikana. Biomassan poltto ei silti ole päästötöntä. Polton hiilidioksidi on ilmakehässä, kunnes uusi kasvu sitoo sen takaisin. Siihen menee vuosikymmeniä, ja kasvien täytyy todella kasvaa uudelleen. Lisäksi viljely, korjuu ja kuljetus aiheuttavat omia päästöjä.

<figure class="unit-photo"><img src="pics/fy2/europe-at-night.webp" alt="Eurooppa yöllä ylhäältä katsottuna. Tummalla maalla on paljon oransseja valoja."><figcaption>Luoteis-Eurooppa yöllä avaruusasemalta kuvattuna vuonna 2011. Kaupunkien valot näkyvät avaruuteen asti.</figcaption></figure>

### Tuotantotapoja verrataan elinkaaren päästöillä
Päästöjä syntyy muustakin kuin polttamisesta. Voimala on rakennettava teräksestä, betonista ja kuparista. Polttoaine on kaivettava tai kerättävä ja kuljetettava. Lopuksi voimala puretaan. Siksi tuotantotapoja verrataan **elinkaaren päästöillä**. Elinkaari on voimalan koko ikä rakentamisesta purkamiseen. Silloin kaikkien vaiheiden päästöt lasketaan yhteen. Summa jaetaan energialla, jonka voimala tuottaa koko elinkaarensa aikana.

```pysahdy
Tuulivoimala ei polta mitään. Miksi sen elinkaaren päästöt eivät silti ole nolla?
---
Päästöjä syntyy voimalan rakentamisessa, kuljetuksessa ja purkamisessa. Elinkaari tarkoittaa koko voimalan ikää, ja siihen kuuluvat nämä vaiheet.
```

Vertailua varten metaani ja muut kasvihuonekaasut muutetaan hiilidioksidiekvivalenteiksi ($\text{CO}_2$-ekv.). Se tarkoittaa sellaista hiilidioksidin määrää, jolla on sama lämmittävä vaikutus.

### Päästöt eivät ole ainoa peruste
Ilmastovaikutuksen lisäksi tuotantotapoja punnitaan eli verrataan toisiinsa maankäytön, kuljetusten, jätteen ja turvallisuuden kannalta:

- **Kivihiili ja maakaasu:** suurimmat päästöt. Kivihiili louhitaan. Maakaasu otetaan maasta poraamalla. Polttoaineet kuljetetaan laivoilla, junilla tai putkissa. Savukaasuissa on myös muita epäpuhtauksia.
- **Biomassa:** vie metsä- ja peltoalaa. Biomassa vie paljon tilaa, ja sen energiasisältö massaa kohti on pieni. Siksi sitä ei kannata kuljettaa kauas.
- **Aurinko- ja tuulivoima:** tarvitsevat paljon pinta-alaa tuotettua energiaa kohti. Tuulivoima vaikuttaa maisemaan ja linnustoon. Tuotanto riippuu säästä, joten tarvitaan säätövoimaa tai varastointia.
- **Vesivoima:** padot ja altaat muuttavat jokiympäristöä ja estävät kalojen kulun. Tuotantoa voi kuitenkin säätää.
- **Ydinvoima:** pinta-alaa kuluu vähän. Polttoainetta tarvitaan massana vähän, joten kuljetuksia on vähän. Käytetty polttoaine on radioaktiivista jätettä. Se on eristettävä pitkäksi aikaa. Onnettomuuden seuraukset voisivat olla vakavia, vaikka riski on pieni.

**Kestävä energiatalous** tarkoittaa, että energiaa tuotetaan ja käytetään järkevästi. Nykyiset tarpeet tyydytetään, mutta tulevilta sukupolvilta ei viedä mahdollisuuksia. Parasta voimalaa ei ole. Valinnassa punnitaan ilmastovaikutusta, maankäyttöä, jätettä, turvallisuutta ja hintaa. Punnitaan myös sitä, että sähköä on aina saatavilla (luku *Energiantuotantotavat ja niiden vertailu*).

## Kaava: Hiilidioksidipäästö
Päästö saadaan, kun käytetty tai tuotettu energia kerrotaan päästökertoimella:

```latex
m = e \cdot E
```
missä $m$ on päästö ($\text{g}$ tai $\text{kg}$ hiilidioksidiekvivalenttia), $e$ **päästökerroin** ($\text{g/kWh}$) ja $E$ energia ($\text{kWh}$).

Päästökerroin kertoo, montako grammaa hiilidioksidiekvivalenttia syntyy yhtä kilowattituntia kohti. Yksikkö kulkee mukana: kun $\text{g/kWh}$ kerrotaan kilowattitunneilla, jäljelle jäävät grammat. Kilowattitunti on energian yksikkö, $1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3{,}6\,\text{MJ}$. Polttoaineen päästö lasketaan samalla tavalla. Silloin kerroin on esimerkiksi $\text{g/MJ}$ ja energia on megajouleina.

| Tuotantotapa | $e\ (\text{g/kWh})$ |
|---|---|
| Kivihiili | 820 |
| Maakaasu | 490 |
| Biomassa | 230 |
| Aurinkosähkö | 41–48 |
| Vesivoima | 24 |
| Ydinvoima | 12 |
| Tuulivoima | 11–12 |

Taulukon lähde on IPCC:n viides arviointiraportti (AR5, 2014), työryhmä III, liite III. Luvut ovat elinkaaren päästöjen mediaaneja pyöristettyinä. Yksikkö on gramma hiilidioksidiekvivalenttia kilowattituntia kohti. Aurinkosähkön alaraja on kattopaneeleille ja yläraja voimalaitoskokoluokalle. Tuulivoiman alaraja on maalla ja yläraja merellä. Biomassan luku koskee energiaa varten kasvatettua biomassaa. Siinä ovat viljelyn, korjuun, kuljetusten ja voimalan päästöt. Polton hiilidioksidi on laskettu nollaksi, koska uusi kasvu sitoo hiiltä takaisin. Tämä on päästövertailun laskentaoletus. Se ei tarkoita, että biomassan poltossa ei vapautuisi hiilidioksidia. Todellinen ilmastovaikutus riippuu myös siitä, mistä biomassa tulee, miten hiilivarastot eli metsään ja maaperään sitoutunut hiili muuttuvat ja kuinka nopeasti hiili sitoutuu takaisin kasveihin. Luku ei siis näytä sitä, että sitoutuminen kestää vuosikymmeniä.

<svg data-fig="emissions" viewBox="0 0 600 450" role="img" aria-label="Vaakapylväskaavio sähköntuotannon elinkaaren päästökertoimista. Yksikkö on gramma hiilidioksidiekvivalenttia kilowattituntia kohti (IPCC AR5, työryhmä III, liite III, pyöristetyt mediaanit). Arvot ovat: kivihiili 820, maakaasu 490, biomassa 230, aurinkosähkö 41–48, vesivoima 24, ydinvoima 12 ja tuulivoima 11–12. Pylväiden pituudet ovat mittakaavassa. Kivihiilen pylväs on noin 70 kertaa ydinvoiman pylvään pituinen. Fossiilisten polttoaineiden pylväät ovat tummanharmaita ja muiden tuotantotapojen pylväät vaaleanharmaita. Selite on kuvan alla." style="max-width:100%;font-size:24px">
  <foreignObject x="150" y="9.5" width="360" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$e\ \left(\text{g}\ \text{CO}_2\text{-ekv.}/\text{kWh}\right)$</div></foreignObject>
  <line x1="238" y1="52" x2="238" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="326" y1="52" x2="326" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="414" y1="52" x2="414" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="502" y1="52" x2="502" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="150" y="56" width="361" height="28" rx="2" fill="#6c757d"/>
  <foreignObject x="15" y="55.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{kivihiili}$</div></foreignObject>
  <foreignObject x="519" y="55.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$820$</div></foreignObject>
  <rect x="150" y="98" width="215.5" height="28" rx="2" fill="#6c757d"/>
  <foreignObject x="15" y="97.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{maakaasu}$</div></foreignObject>
  <foreignObject x="373.5" y="97.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$490$</div></foreignObject>
  <rect x="150" y="140" width="101" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="139.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{biomassa}$</div></foreignObject>
  <foreignObject x="259" y="139.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$230$</div></foreignObject>
  <rect x="150" y="182" width="20" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="181.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{aurinko}$</div></foreignObject>
  <foreignObject x="178" y="181.5" width="80" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$41\text{–}48$</div></foreignObject>
  <rect x="150" y="224" width="10.5" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="223.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{vesivoima}$</div></foreignObject>
  <foreignObject x="168.5" y="223.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$24$</div></foreignObject>
  <rect x="150" y="266" width="5.5" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="265.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{ydinvoima}$</div></foreignObject>
  <foreignObject x="163.5" y="265.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$12$</div></foreignObject>
  <rect x="150" y="308" width="5.5" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="307.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{tuuli}$</div></foreignObject>
  <foreignObject x="163.5" y="307.5" width="80" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$11\text{–}12$</div></foreignObject>
  <line x1="150" y1="352" x2="530" y2="352" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M542,352 L529,358 L529,346 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="150" y1="50" x2="150" y2="354" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="120" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$0$</div></foreignObject>
  <line x1="238" y1="352" x2="238" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="208" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$200$</div></foreignObject>
  <line x1="326" y1="352" x2="326" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="296" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$400$</div></foreignObject>
  <line x1="414" y1="352" x2="414" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="384" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$600$</div></foreignObject>
  <line x1="502" y1="352" x2="502" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="472" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$800$</div></foreignObject>
  <rect x="150" y="413" width="28" height="22" rx="2" fill="#6c757d"/>
  <foreignObject x="186" y="409.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{fossiilinen}$</div></foreignObject>
  <rect x="350" y="413" width="28" height="22" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="386" y="409.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{muu}$</div></foreignObject>
</svg>

Kuvassa kaikki pylväät on piirretty samaan mittakaavaan. Tummat pylväät ovat fossiilisia polttoaineita. Vaaleat pylväät ovat muita tuotantotapoja. Kivihiilen päästökerroin on noin $70$-kertainen ydin- ja tuulivoimaan verrattuna ($820 : 12 \approx 68$). Ydin- ja tuulivoiman pylväät ovat kapeita, mutta ne eivät ole nollia. Niidenkin elinkaareen kuuluu rakentamista ja kuljetuksia.

## Esimerkki
Esimerkkiperhe käyttää sähköä $4800\,\text{kWh}$ vuodessa. Sähkö tuotetaan maakaasulla. Maakaasun elinkaaren päästökerroin on $490\,\text{g/kWh}$. Kuinka monta tonnia hiilidioksidiekvivalenttia perheen sähkönkäytöstä syntyy vuodessa? (Perhe on keksitty esimerkki, ei tilasto.)

<!-- vaihe -->

**Tunnetut ja kysytty.**

- $E = 4800\,\text{kWh}$ ja
- $e = 490\,\text{g/kWh}$.

Kysytään päästöä $m$ tonneina.

<!-- vaihe -->

**Periaate.** Päästö on suoraan verrannollinen tuotettuun energiaan. Päästökerroin kertoo päästön yhtä kilowattituntia kohti. Koko elinkaaren päästö saadaan siis kertomalla energia päästökertoimella.

<!-- vaihe -->

**Kaava ratkaistuna.**
```latex
m = e \cdot E
```

<!-- vaihe -->

**Yksikkömuunnokset.** Kilowattitunnit supistuvat, joten tulos tulee grammoina. Grammat muutetaan tonneiksi: $1\,\text{g} = 0{,}001\,\text{kg}$ ja $1\,\text{kg} = 0{,}001\,\text{t}$.

<!-- vaihe -->

**Sijoitus.**
```latex
\begin{aligned}
m &= e \cdot E \\
&= 490\,\text{g/kWh} \cdot 4800\,\text{kWh} \\
&= 2\,352\,000\,\text{g} \\
&= 2\,352\,000 \cdot 0{,}001\,\text{kg} \\
&= 2352\,\text{kg} \\
&= 2352 \cdot 0{,}001\,\text{t} \\
&= 2{,}352\,\text{t}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Päästö on $m \approx 2{,}4\,\text{t}$ hiilidioksidiekvivalenttia vuodessa. Tulos on annettu kahden merkitsevän numeron tarkkuudella, kuten päästökerroin $490\,\text{g/kWh}$.

<!-- vaihe -->

**Järkevyys.** Pyöristetyillä luvuilla $500\,\text{g/kWh} \cdot 5000\,\text{kWh} = 2\,500\,000\,\text{g} = 2\,500\,000 \cdot 10^{-6}\,\text{t} = 2{,}5\,\text{t}$. Tämä on lähellä tulosta. Jos sama sähkö tuotettaisiin tuulivoimalla, päästö olisi $12\,\text{g/kWh} \cdot 4800\,\text{kWh} = 57\,600\,\text{g} = 57\,600 \cdot 0{,}001\,\text{kg} \approx 58\,\text{kg}$. Se on noin $41$ kertaa pienempi ($490 : 12 \approx 41$).

## Yleinen virhekäsitys
**"Tuuli-, aurinko- ja ydinvoima ovat päästöttömiä."** Ne ovat pienipäästöisiä, mutta eivät päästöttömiä. Voimaloiden rakentaminen, polttoaineen valmistus ja kuljetukset aiheuttavat päästöjä. Tuulivoimalla ja ydinvoimalla päästökerroin on noin $12\,\text{g/kWh}$. Kivihiilellä luku on noin $820\,\text{g/kWh}$.

**"Kasvihuoneilmiö on haitallinen ilmiö."** Luonnollinen kasvihuoneilmiö on välttämätön. Ilman sitä maanpinta olisi paljon nykyistä kylmempi. Yksinkertainen säteilytasapainomalli antaa Maalle vain noin $-18\,{}^\circ\text{C}$:n efektiivisen säteilylämpötilan. Ongelma on ilmiön voimistuminen, kun ilmakehään lisätään hiilidioksidia ja metaania.

## Tiivistelmä
- Kasvihuonekaasut päästävät auringon säteilyn suurelta osin läpi, mutta hidastavat maanpinnan lämpösäteilyn pääsyä pois. Yksinkertaisen säteilytasapainomallin antama efektiivinen säteilylämpötila on noin $-18\,{}^\circ\text{C}$, mutta maanpinnan keskilämpötila on noin $+15\,{}^\circ\text{C}$. Ero näyttää luonnollisen kasvihuoneilmiön merkityksen.
- Fossiilisten polttoaineiden polttaminen lisää ilmakehän hiilidioksidia. Se voimistaa kasvihuoneilmiötä ja johtaa ilmastonmuutokseen.
- Päästö on päästökerroin kertaa energia: $m = e \cdot E$. Tuotantotapoja verrataan elinkaaren päästökertoimilla. Ne vaihtelevat noin $12\,\text{g/kWh}$:sta (ydin- ja tuulivoima) noin $820\,\text{g/kWh}$:iin (kivihiili).
- Biomassan päästökertoimessa polton hiilidioksidi on laskentaoletuksena nolla. Todellinen ilmastovaikutus riippuu siitä, mistä biomassa tulee, miten hiilivarastot muuttuvat ja kuinka nopeasti hiili sitoutuu takaisin.
- Päästökerroin ei kerro kaikkea. Maankäyttö, kuljetukset, jäte, turvallisuus ja sähkön saatavuus punnitaan erikseen, kun etsitään kestävää energiataloutta.

# Jousivoima ja jousen energia

> **Miksi** flipperin laukaisin ampuu kuulan sitä kovempaa, mitä pidemmälle sen jousta puristetaan?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: flipperipelin oikea alakulma läheltä ylhäältä nähtynä. Laukaisukourussa teräskuula lepää männän kärjen päällä. Männän varren ympärillä oleva kierrejousi on puristunut kärjen ja etuseinän välissä, koska käsi pitää männän nupista alta kiinni ja vetää sitä ulos koneesta. Vasemmalla näkyvät pelikentän oikea lyöntimaila ja kumireunainen kolmio, oikealla koneen puinen sivuseinä ja lattia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-8-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

### Jousi palauttaa kohti tasapainoasemaa
Luvussa *Värähtelyn suureet: jaksonaika, taajuus ja amplitudi* kappale liikkui edestakaisin tasapainoaseman molemmin puolin. Nyt selvitetään, millainen voima vetää kappaletta aina takaisin kohti tasapainoasemaa. Tarkastellaan kärryä, joka on kiinni vaakasuorassa jousessa. Kun jousi on lepopituudessaan, se ei vaikuta kärryyn voimalla, ja kärry voi olla levossa. Tämä kohta on kärryn **tasapainoasema**. Valitaan $x$-akseli jousen suuntaiseksi ja origo tasapainoasemaan. Kärryn paikka $x$ on silloin sen **poikkeama** eli siirtymä tasapainoasemasta: tasapainoaseman oikealla puolella $x > 0$ ja vasemmalla $x < 0$.

Kun kärry vedetään oikealle, jousi venyy ja vetää kärryä vasemmalle. Kun kärry työnnetään vasemmalle, jousi puristuu ja työntää kärryä oikealle. Kummassakin tapauksessa jousen voima osoittaa kohti tasapainoasemaa eli poikkeamaa vastakkaiseen suuntaan. Siksi jousen voimaa kutsutaan myös palauttavaksi voimaksi.

<svg data-fig="suunta" viewBox="0 0 600 390" role="img" aria-label="Kaavakuva, ei mittakaavassa: kolme tilannetta allekkain. Kärry on kiinni vaakasuorassa jousessa, jonka toinen pää on seinässä vasemmalla. Pystysuora katkoviiva on tasapainoasema x = 0. Ylhäällä kärry on siirretty oikealle, jousi on venynyt, ja jousen voima F osoittaa vasemmalle kohti tasapainoasemaa. Keskellä kärry on tasapainoasemassa, jousi on lepopituudessaan eikä voimaa ole. Alhaalla kärry on siirretty vasemmalle, jousi on puristunut, ja jousen voima osoittaa oikealle kohti tasapainoasemaa. Kärryn paikkaa x kuvaa ohut musta mittanuoli, voimaa punainen nuoli." style="max-width:100%;font-size:24px">
  <foreignObject x="190" y="3.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{tasapainoasema } x = 0$</div></foreignObject>
  <line x1="300" y1="34" x2="300" y2="372" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <rect x="28" y="58" width="16" height="78" fill="#e3dccb"/>
  <line x1="44" y1="58" x2="44" y2="136" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="43" y1="64" x2="31" y2="74" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="76" x2="31" y2="86" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="88" x2="31" y2="98" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="100" x2="31" y2="110" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="112" x2="31" y2="122" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="124" x2="31" y2="134" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="44" y1="136" x2="470" y2="136" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M44,105 L54,105 L61,97 L76,113 L90,97 L105,113 L119,97 L134,113 L148,97 L163,113 L177,97 L192,113 L206,97 L221,113 L235,97 L250,113 L264,97 L279,113 L293,97 L308,113 L315,105 L325,105" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="325" y="78" width="90" height="44" rx="6" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="345" cy="129" r="7" fill="#1f2933"/>
  <circle cx="345" cy="129" r="2.5" fill="#ffffff"/>
  <circle cx="395" cy="129" r="7" fill="#1f2933"/>
  <circle cx="395" cy="129" r="2.5" fill="#ffffff"/>
  <foreignObject x="465" y="73.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{venytetty}$</div></foreignObject>
  <foreignObject x="540" y="105.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$x > 0$</div></foreignObject>
  <line x1="300" y1="47" x2="300" y2="61" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="300" y1="54" x2="360" y2="54" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M370,54 L359,59 L359,49 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="380" y="39.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$x$</div></foreignObject>
  <line x1="325" y1="88" x2="272" y2="88" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M255,88 L273,80 L273,96 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="204" y="53.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <rect x="28" y="178" width="16" height="78" fill="#e3dccb"/>
  <line x1="44" y1="178" x2="44" y2="256" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="43" y1="184" x2="31" y2="194" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="196" x2="31" y2="206" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="208" x2="31" y2="218" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="220" x2="31" y2="230" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="232" x2="31" y2="242" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="244" x2="31" y2="254" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="44" y1="256" x2="470" y2="256" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M44,225 L54,225 L59.5,217 L70,233 L80.5,217 L91,233 L102,217 L112.5,233 L123,217 L133.5,233 L144,217 L155,233 L165.5,217 L176,233 L186.5,217 L197,233 L208,217 L218.5,233 L229,217 L239.5,233 L245,225 L255,225" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="255" y="198" width="90" height="44" rx="6" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="275" cy="249" r="7" fill="#1f2933"/>
  <circle cx="275" cy="249" r="2.5" fill="#ffffff"/>
  <circle cx="325" cy="249" r="7" fill="#1f2933"/>
  <circle cx="325" cy="249" r="2.5" fill="#ffffff"/>
  <foreignObject x="452" y="193.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{lepopituus}$</div></foreignObject>
  <foreignObject x="540" y="225.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$x = 0$</div></foreignObject>
  <foreignObject x="195" y="171.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$F = 0$</div></foreignObject>
  <rect x="28" y="298" width="16" height="78" fill="#e3dccb"/>
  <line x1="44" y1="298" x2="44" y2="376" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="43" y1="304" x2="31" y2="314" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="316" x2="31" y2="326" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="328" x2="31" y2="338" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="340" x2="31" y2="350" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="352" x2="31" y2="362" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="43" y1="364" x2="31" y2="374" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="44" y1="376" x2="470" y2="376" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M44,345 L54,345 L57.5,337 L64,353 L71,337 L77.5,353 L84,337 L91,353 L97.5,337 L104.5,353 L111,337 L118,353 L124.5,337 L131.5,353 L138,337 L145,353 L151.5,337 L158,353 L165,337 L171.5,353 L175,345 L185,345" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="185" y="318" width="90" height="44" rx="6" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="205" cy="369" r="7" fill="#1f2933"/>
  <circle cx="205" cy="369" r="2.5" fill="#ffffff"/>
  <circle cx="255" cy="369" r="7" fill="#1f2933"/>
  <circle cx="255" cy="369" r="2.5" fill="#ffffff"/>
  <foreignObject x="452" y="313.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{puristettu}$</div></foreignObject>
  <foreignObject x="540" y="345.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$x < 0$</div></foreignObject>
  <line x1="300" y1="287" x2="300" y2="301" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="300" y1="294" x2="240" y2="294" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M230,294 L241,289 L241,299 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="200" y="279.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$x$</div></foreignObject>
  <line x1="115" y1="328" x2="168" y2="328" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M185,328 L167,336 L167,320 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="72" y="293.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
</svg>

<figure class="unit-photo"><img src="pics/fy5/spring-rider-suomenlinna.webp" alt="Pieni lapsi istuu keltaisella leijonan muotoisella keinulla, joka on kiinni maassa paksun kierrejousen varassa."><figcaption>Jousikeinu Suomenlinnassa Helsingissä. Kun keinu taipuu sivulle, jousi vetää sitä takaisin kohti tasapainoasemaa, ja keinu heilahtaa edestakaisin.</figcaption></figure>

```pysahdy
Miksi jousen voimaa kutsutaan palauttavaksi voimaksi?
---
Koska jousen voima osoittaa aina kohti tasapainoasemaa. Kun kappale on siirtynyt pois tasapainoasemasta, jousi vetää tai työntää sitä takaisin.
```

### Harmoninen voima
Kun jousta ei venytetä eikä puristeta liikaa, jousen voiman suuruus on suoraan verrannollinen poikkeamaan: kaksinkertainen poikkeama antaa kaksinkertaisen voiman. Voimaa, jonka suuruus on suoraan verrannollinen kappaleen poikkeamaan tasapainoasemasta ja joka osoittaa aina kohti tasapainoasemaa, kutsutaan **harmoniseksi voimaksi**. Jousen voima on sen tavallisin esimerkki. Riippuvassa jousessa tasapainoasema ei ole lepopituuden kohta, joten silloin palauttava voima on jousen voiman ja painon summa, ei pelkkä jousen voima. Myös heilurin palauttava voima on pienillä heilahduksilla likimain harmoninen. Luvussa *Jousivärähtelijä ja heiluri* nähdään, millaista liikettä harmoninen voima saa aikaan.

### Jousen voima ja jousta venyttävä voima
Kun käsi venyttää jousta, kaksi kappaletta vaikuttaa toisiinsa: käsi vetää jousta, ja jousi vetää kättä. Newtonin kolmannen lain mukaan nämä voimat ovat yhtä suuret ja vastakkaissuuntaiset, mutta ne vaikuttavat eri kappaleisiin. Jousta venyttävä voima $\overline{F}_\text{v}$ vaikuttaa jouseen. Jousen voima $\overline{F}$ vaikuttaa käteen tai jousen päässä olevaan kappaleeseen. Siksi kappaleen voimakuvioon piirretään vain jousen voima.

<svg data-fig="pari" viewBox="0 0 600 330" role="img" aria-label="Kaksi kuvaa allekkain. Ylhäällä käsi venyttää seinään kiinnitettyä jousta oikealle. Alhaalla jousi ja käsi on piirretty erilleen: jousen oikeaan päähän vaikuttaa käden voima F v oikealle, ja käteen vaikuttaa jousen voima F vasemmalle. Nuolet ovat yhtä pitkät: voimat ovat yhtä suuret ja vastakkaissuuntaiset, ja ne vaikuttavat eri kappaleisiin." style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-8-pari.webp" x="0" y="0" width="600" height="340" preserveAspectRatio="none"/>
  <foreignObject x="490" y="71.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{tilanne}$</div></foreignObject>
  <foreignObject x="284.5" y="191.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{v}$</div></foreignObject>
  <foreignObject x="62.5" y="275.5" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{käsi vetää jousta}$</div></foreignObject>
  <foreignObject x="400.5" y="191.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="372.5" y="275.5" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{jousi vetää kättä}$</div></foreignObject>
</svg>

Kun kärryä pidetään paikallaan kohdassa $x$, käsi vetää tai työntää kärryä, ja kärry vetää tai työntää jousta yhtä suurella voimalla. Kärryyn vaikuttavat käden voima ja jousen voima kumoavat toisensa. Voimamittari, jolla jousta venytetään, näyttää venyttävän voiman suuruuden, ja se on yhtä suuri kuin jousen voiman suuruus.

## Kaava: Harmoninen voima
Kun $x$-akselin origo on kohdassa, jossa jousi on lepopituudessaan, ja $x$ on jousen venymä tai puristuma lepopituudesta, jousen kappaleeseen kohdistaman voiman $x$-komponentti on
```kaavat
harmoninen voima :: F = -kx
```
missä $F$ on jousen voima kappaleeseen ($\text{N}$), $x$ jousen venymä tai puristuma lepopituudesta ($\text{m}$) ja $k$ jousen **jousivakio** ($\text{N/m}$). Miinusmerkki kertoo suunnan: voima on aina poikkeamaa vastakkaissuuntainen. Kun $x > 0$, $F < 0$, ja kun $x < 0$, $F > 0$. Voiman suuruus on $k|x|$. Jousivakio kertoo jousen jäykkyyden eli sen, kuinka monta newtonia voimaa tarvitaan venymän metriä kohti. Auton jousituksen jousella jousivakio voi olla kymmeniä kilonewtoneita metriä kohti, lelun jousella vain muutamia newtoneita metriä kohti. Vaakasuorassa jousessa lepopituuden kohta on myös kappaleen tasapainoasema, joten poikkeama tasapainoasemasta on silloin $x$. Laki pätee vain, kun jousta ei venytetä liikaa eikä puristeta liikaa.

```pysahdy
Jousen voiman $x$-komponentti on positiivinen. Onko jousi silloin venynyt vai puristunut?
---
Puristunut. Kaavan $F = -kx$ mukaan $F > 0$ vain, kun $x < 0$, ja silloin jousi on lyhyempi kuin lepopituudessaan.
```

### Jousivakio mittauksesta
Jousivakio määritetään mittaamalla. Jouseen ripustetaan punnuksia, ja kunkin punnuksen kohdalla mitataan jousen venymä $x$. Levossa riippuva punnus vetää jousta voimalla, joka on yhtä suuri kuin punnuksen paino $mg$. Tämä on jousta venyttävä voima, jonka suuruus on
```latex
F_\text{v} = kx
```
missä $F_\text{v}$ on venyttävä voima ($\text{N}$) ja $x$ venymä ($\text{m}$). Mittauspisteet piirretään $(x, F_\text{v})$-koordinaatistoon ja niihin sovitetaan suora. Todellisissa mittaussarjoissa mittauspisteet eivät yleensä sijaitse täsmälleen samalla suoralla mittausepävarmuuden vuoksi. Suora kulkee origon kautta, koska ilman venyttävää voimaa jousi on lepopituudessaan. Suoran kulmakerroin on jousivakio $k$.

<svg data-fig="kulmakerroin" viewBox="0 0 600 360" role="img" aria-label="Kuvaaja mittakaavassa, keksityt esimerkkiarvot: vaaka-akselilla venymä x metreinä nollasta 0,125:een, pystyakselilla jousta venyttävä voima F v newtoneina nollasta viiteen. Viisi mittauspistettä on lähellä origon kautta kulkevaa suoraa. Suoralta on valittu kaksi pistettä, x 0,025 metriä ja voima 1,0 newtonia sekä x 0,100 metriä ja voima 4,0 newtonia, ja niiden väliin on piirretty kulmakerroinkolmio, jonka sivut ovat Δx ja Δ F v. Suoran kulmakerroin on jousivakio k." style="max-width:100%;font-size:24px">
  <line x1="169.5" y1="300" x2="169.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="247" y1="300" x2="247" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="325" y1="300" x2="325" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="402.5" y1="300" x2="402.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="92" y1="253" x2="480" y2="253" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="92" y1="205.5" x2="480" y2="205.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="92" y1="158.5" x2="480" y2="158.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="92" y1="111" x2="480" y2="111" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="92" y1="64" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="91" y1="300" x2="494" y2="300" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,300 L493,306 L493,294 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="92" y1="301" x2="92" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M92,38 L98,51 L86,51 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="169.5" y1="300" x2="169.5" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="134.5" y="309.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}025$</div></foreignObject>
  <line x1="247" y1="300" x2="247" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="212" y="309.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}050$</div></foreignObject>
  <line x1="325" y1="300" x2="325" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="290" y="309.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}075$</div></foreignObject>
  <line x1="402.5" y1="300" x2="402.5" y2="307" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="367.5" y="309.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0{,}100$</div></foreignObject>
  <line x1="85" y1="253" x2="92" y2="253" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="60" y="238.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="85" y1="205.5" x2="92" y2="205.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="60" y="191" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="85" y1="158.5" x2="92" y2="158.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="60" y="144" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="85" y1="111" x2="92" y2="111" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="60" y="96.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="85" y1="64" x2="92" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="60" y="49.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$5$</div></foreignObject>
  <foreignObject x="62" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="512" y="285.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$x\ (\text{m})$</div></foreignObject>
  <foreignObject x="82" y="7.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$F_\text{v}\ (\text{N})$</div></foreignObject>
  <polyline points="92,300 449,83" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="169.5" y1="253" x2="402.5" y2="253" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="402.5" y1="253" x2="402.5" y2="111" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="269.5" y="258.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\Delta x$</div></foreignObject>
  <foreignObject x="414.5" y="167.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\Delta F_\text{v}$</div></foreignObject>
  <circle cx="154" cy="260" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="216" cy="227" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="278" cy="184.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="340.5" cy="151.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="433.5" cy="90" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="169.5" cy="253" r="8" fill="none" stroke="#c92a2a" stroke-width="2.5"/>
  <circle cx="402.5" cy="111" r="8" fill="none" stroke="#c92a2a" stroke-width="2.5"/>
  <foreignObject x="101.5" y="68" width="70" height="58" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$k = \dfrac{\Delta F_\text{v}}{\Delta x}$</div></foreignObject>
</svg>

Kulmakerroin luetaan kahdesta sovitetun suoran pisteestä, ei kahdesta mittauspisteestä. Kuvaajan esimerkkiaineistossa suora kulkee pisteiden $(0{,}025\,\text{m};\ 1{,}0\,\text{N})$ ja $(0{,}100\,\text{m};\ 4{,}0\,\text{N})$ kautta, joten $k = \tfrac{3{,}0\,\text{N}}{0{,}075\,\text{m}} = 40\,\text{N/m}$. Pisteet valitaan kaukaa toisistaan, jolloin lukemisen epätarkkuus vaikuttaa tulokseen vähän. Saman mittauksen voi tehdä itse laboratoriossa tutkimuksessa [Jousivakion määrittäminen](fy10-jousivakio.html).

### Jousen potentiaalienergia
Luvussa *Liike-energia, potentiaalienergia ja mekaaninen energia* todettiin, että jännitetyllä jousella on jousen potentiaalienergiaa. Nyt sen suuruus voidaan laskea. Kun jousta venytetään hitaasti lepopituudesta venymään $x$, venyttävä voima tekee työtä, ja työ varastoituu jouseen potentiaalienergiaksi. Vakiovoiman työ $W = Fs$ on $(s, F)$-kuvaajassa suorakulmion pinta-ala (luku *Mekaanisen energian säilyminen ja energiaperiaate*). Venyttävä voima ei kuitenkaan ole vakio, vaan se kasvaa tasaisesti nollasta arvoon $kx$. Siksi työ on $(x, F_\text{v})$-kuvaajan ja $x$-akselin väliin jäävän kolmion pinta-ala. Kolmion kanta on $x$ ja korkeus $kx$. Jousen potentiaalienergia on
```kaavat
harmonisen värähtelijän potentiaalienergia :: E_\text{p} = \frac{1}{2}kx^2
```
missä $E_\text{p}$ on jousen potentiaalienergia ($\text{J}$), $k$ jousivakio ($\text{N/m}$) ja $x$ venymä tai puristuma ($\text{m}$). Lepopituudessa jousen potentiaalienergia on nolla.

<svg data-fig="pinta-ala" viewBox="0 0 600 360" role="img" aria-label="Kaavakuva ilman lukuarvoja: suora F v = kx origosta ylös. Vaaka-akselilla venymät x ja 2x, pystyakselilla voimat kx ja 2kx. Venymää x vastaava kolmio suoran alla on väritetty vihreäksi ja merkitty E p:llä: sen kanta on x ja korkeus kx. Venymää 2x vastaava suurempi kolmio on jaettu katkoviivoilla neljään samanlaiseen kolmioon, joista yksi on väritetty, joten sen pinta-ala on 4 E p." style="max-width:100%;font-size:24px">
  <line x1="99" y1="306" x2="454" y2="306" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M466,306 L453,312 L453,300 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="307" x2="100" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,38 L106,51 L94,51 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="248" y1="306" x2="248" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="238" y="315.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$x$</div></foreignObject>
  <line x1="395.5" y1="306" x2="395.5" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="379" y="315.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2x$</div></foreignObject>
  <line x1="93" y1="201" x2="100" y2="201" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="55" y="186.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$kx$</div></foreignObject>
  <line x1="93" y1="95.5" x2="100" y2="95.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="81" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2kx$</div></foreignObject>
  <foreignObject x="70" y="311.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="472" y="291.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$x$</div></foreignObject>
  <foreignObject x="90" y="7.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$F_\text{v}$</div></foreignObject>
  <polygon points="248,306 395.5,306 395.5,95.5 248,201" fill="#b2f2bb" fill-opacity="0.35"/>
  <polygon points="100,306 248,306 248,201" fill="#b2f2bb" fill-opacity="0.95"/>
  <line x1="248" y1="306" x2="248" y2="201" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="248" y1="201" x2="395.5" y2="201" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="248" y1="306" x2="395.5" y2="201" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="395.5" y1="306" x2="395.5" y2="95.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <polyline points="100,306 425,74.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <foreignObject x="184" y="260" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$E_\text{p}$</div></foreignObject>
  <path d="M100,306 L395.5,306 V95.5 Z" fill="none" stroke="#2b8a3e" stroke-width="3" stroke-linejoin="round"/>
  <line x1="407.5" y1="248" x2="297" y2="236" stroke="#2b8a3e" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="297" cy="236" r="4" fill="#2b8a3e"/>
  <foreignObject x="411.5" y="233.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#2b8a3e">$4E_\text{p}$</div></foreignObject>
  <foreignObject x="200" y="65.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$F_\text{v} = kx$</div></foreignObject>
</svg>

Kaksinkertaista venymää vastaava kolmio on kaksi kertaa niin leveä ja kaksi kertaa niin korkea, joten siihen mahtuu neljä alkuperäisen kokoista kolmiota. Siksi potentiaalienergia kasvaa venymän neliön mukana, vaikka voima kasvaa vain suoraan verrannollisesti. Koska $x$ on toisessa potenssissa, energia on sama, kun jousta venytetään tai puristetaan yhtä paljon. Yksiköt täsmäävät: $\tfrac{\text{N}}{\text{m}}\cdot\text{m}^2 = \text{N}\cdot\text{m} = \text{J}$.

```pysahdy
Jousta venytetään $2{,}0\,\text{cm}$, ja siihen varastoituu $0{,}10\,\text{J}$ energiaa. Paljonko energiaa on, kun samaa jousta venytetään $6{,}0\,\text{cm}$?
---
Venymä on kolminkertainen, joten energia on $3^2 = 9$-kertainen. Energia on $9 \cdot 0{,}10\,\text{J} = 0{,}90\,\text{J}$.
```

## Esimerkki
Kalastaja punnitsee kalan jousivaa'alla. Kun $1{,}20\,\text{kg}$:n kala riippuu levossa vaa'an koukussa, vaa'an jousi on venynyt $3{,}0\,\text{cm}$. Kuinka suuri on jousen jousivakio, ja kuinka paljon jousen potentiaalienergiaa jouseen on varastoitunut? Jousen ja koukun massa jätetään huomiotta.

<!-- vaihe -->

**Tunnetut ja kysytty.** Kalan massa $m = 1{,}20\,\text{kg}$, jousen venymä $x = 3{,}0\,\text{cm}$ ja $g = 9{,}81\,\text{m/s}^2$.

Kysytään jousivakiota $k$ ja jousen potentiaalienergiaa $E_\text{p}$.

<!-- vaihe -->

**Periaate.** Valitaan kappaleeksi kala. Siihen vaikuttavat Maa (paino $\overline{G}$) ja jousi (jousen voima $\overline{F}$). Kala on levossa, joten voimat kumoavat toisensa, ja jousen voiman suuruus on $mg$. Newtonin kolmannen lain mukaan kala vetää jousta yhtä suurella voimalla, joten jousta venyttävä voima on $F_\text{v} = mg$. Siitä ja venymästä saadaan jousivakio. Voimakuviossa $y$-akseli osoittaa ylös.

<svg data-fig="esimerkki" viewBox="0 0 600 340" role="img" aria-label="Kaksi kuvaa vierekkäin. Vasemmalla tilannekuva: jousivaaka riippuu koukusta, ja sen alapään koukussa riippuu kala levossa. Oikealla kalan voimakuvio, kala suorakulmiona: paino G keskipisteestä alas ja jousen voima F yläpinnan keskeltä ylös, yhtä pitkänä. Nurkassa akseli y ylös." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy58-fish" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient></defs>
  <line x1="60" y1="22" x2="200" y2="22" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <path d="M130,22 v14 q0,10 -8,10" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="112" y="48" width="36" height="120" rx="6" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M130,52 L121,58 L139,65 L121,72 L139,79 L121,86 L139,93 L121,100 L139,107 L121,114 L139,121 L121,128 L139,135 L121,142 L139,149 L130,160" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <line x1="148" y1="70" x2="154" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="148" y1="86" x2="154" y2="86" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="148" y1="102" x2="154" y2="102" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="148" y1="118" x2="154" y2="118" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="148" y1="134" x2="154" y2="134" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="148" y1="150" x2="154" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="130" y1="160" x2="130" y2="186" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M130,186 q8,0 8,8 q0,8 -8,8" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M72,250 Q130,196 190,250 Q130,300 72,250 Z" fill="url(#fy58-fish)" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M190,250 L224,226 L220,274 Z" fill="#2f74b5" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <circle cx="92" cy="244" r="4" fill="#1f2933"/>
  <path d="M130,202 L130,224" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <line x1="270" y1="30" x2="270" y2="320" stroke="#c9c2b2" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <rect x="370" y="150" width="120" height="60" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="430" y1="180" x2="430" y2="263" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M430,280 L422,262 L438,262 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="439.5" y="261.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="430" y1="150" x2="430" y2="67" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M430,50 L438,68 L422,68 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="439.5" y="43.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="312" y1="300" x2="312" y2="265" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <path d="M312,256 L316.5,266 L307.5,266 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="302" y="227.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$y$</div></foreignObject>
</svg>

<!-- vaihe -->

**Kaava ratkaistuna.** Voimakuviosta saadaan liikeyhtälö $F - mg = 0$, joten jousta venyttävä voima on $F_\text{v} = kx = mg$. Siitä ratkaistaan jousivakio, ja energia saadaan venymästä:
```latex
\begin{aligned}
&k = \frac{mg}{x} \\
&E_\text{p} = \frac{1}{2}kx^2
\end{aligned}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Venymä muutetaan metreiksi: $x = 3{,}0\,\text{cm} = 3{,}0 \cdot 0{,}01\,\text{m} = 0{,}030\,\text{m}$.

<!-- vaihe -->

**Sijoitus.** Sijoitetaan lukuarvot yksiköineen:
```latex
\begin{aligned}
&k = \frac{mg}{x} \\
&\phantom{k} = \frac{1{,}20\,\text{kg}\cdot 9{,}81\,\text{m/s}^2}{0{,}030\,\text{m}} \\
&\phantom{k} = 392{,}4\,\text{N/m} \\[4pt]
&E_\text{p} = \tfrac{1}{2}kx^2 \\
&\phantom{E_\text{p}} = \tfrac{1}{2}\cdot 392{,}4\,\tfrac{\text{N}}{\text{m}} \\
&\phantom{E_\text{p} =}\cdot (0{,}030\,\text{m})^2 \\
&\phantom{E_\text{p}} = 0{,}1766\,\text{J}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Jousivakio on $k \approx 3{,}9 \cdot 10^{2}\,\text{N/m}$ ja jousen potentiaalienergia $E_\text{p} \approx 0{,}18\,\text{J}$, kahden merkitsevän numeron tarkkuudella kuten venymä $3{,}0\,\text{cm}$.

<!-- vaihe -->

**Järkevyys.** Energian voi laskea myös $(x, F_\text{v})$-kuvaajan kolmiosta: $\tfrac{1}{2}F_\text{v}x = \tfrac{1}{2}\cdot 11{,}77\,\text{N}\cdot 0{,}030\,\text{m} \approx 0{,}18\,\text{J}$, sama tulos. Noin $400\,\text{N/m}$:n jousi venyy senttimetrin noin $4\,\text{N}$:n voimalla, mikä sopii vaa'alle, jolla punnitaan muutaman kilogramman kaloja. Energia on pieni, koska venymä on pieni.

## Yleinen virhekäsitys
Moni pitää jousen voimaa ja jousta venyttävää voimaa samana voimana. Ne ovat Newtonin kolmannen lain voimapari: venyttävä voima vaikuttaa jouseen ja jousen voima kappaleeseen, joten kappaleen voimakuvioon piirretään vain jousen voima. Toinen virhe on tulkita lausekkeen $F = -kx$ miinusmerkki niin, että voima olisi aina negatiivinen tai pieni. Miinusmerkki kertoo vain suunnan: voima osoittaa poikkeamaa vastaan, kohti tasapainoasemaa, ja on positiivinen, kun $x < 0$. Kolmas virhe on olettaa, että kaksinkertainen venymä kaksinkertaistaa jousen potentiaalienergian. Voima kaksinkertaistuu, mutta energia nelinkertaistuu, koska se riippuu venymän neliöstä.

## Tiivistelmä
- Harmoninen voima on suoraan verrannollinen kappaleen poikkeamaan tasapainoasemasta ja osoittaa aina kohti tasapainoasemaa: $F = -kx$.
- Miinusmerkki kertoo suunnan: voima on poikkeamaa vastakkaissuuntainen.
- Jousivakio $k$ kertoo jousen jäykkyyden. Se on $(x, F_\text{v})$-kuvaajan kulmakerroin, joka luetaan kahdesta sovitetun suoran pisteestä.
- Jousta venyttävä voima vaikuttaa jouseen ja jousen voima kappaleeseen: ne ovat Newtonin kolmannen lain voimapari.
- Jousen potentiaalienergia on $(x, F_\text{v})$-kuvaajan alle jäävän kolmion pinta-ala, $E_\text{p} = \tfrac{1}{2}kx^2$. Kaksinkertainen venymä antaa nelinkertaisen energian.

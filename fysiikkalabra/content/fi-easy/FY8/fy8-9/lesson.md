# Hajoamislaki ja puoliintumisaika

> **Miksi** sairaalan teknetiumvalmisteen aktiivisuus pienenee niin säännöllisesti, vaikka kukaan ei voi ennustaa, milloin yksittäinen ydin hajoaa?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: sairaalan isotooppilaboratorio. Puupöydällä on paksuseinäinen lyijysuoja. Sen sisällä on pieni lasipullo, jossa on radioaktiivista lääkettä. Pullon yllä leijuu suurennettuna joukko ytimiä. Osa ytimistä on oransseja ja hajoamattomia. Osa on harmaita renkaita eli jo hajonneita. Kahdesta ytimestä lähtee juuri säde. Vieressä on säteilymittari. Sen anturi osoittaa pulloa, ja sen viisari värähtelee. Seinällä on kello." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-9-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

<figure class="unit-photo"><img src="pics/fy8/cloud-chamber-radon.webp" alt="Mustalla pohjalla on paljon lyhyitä, paksuja valkoisia viivoja eri kohdissa."><figcaption>Radonin hajoamisia sumukammiossa. Jokainen paksu viiva on yhden ytimen lähettämä alfahiukkanen. Sitä ei voi ennustaa, mikä ydin hajoaa seuraavaksi. Suuressa joukossa hajoamisia tapahtuu kuitenkin tasaisesti.</figcaption></figure>

### Yksittäisen ytimen hajoaminen on satunnaista
Radioaktiivinen ydin hajoaa (luku *Atomiydin ja radioaktiivinen hajoaminen*). Alfa- ja beetahajoamisessa ydin muuttuu toiseksi nuklidiksi. Gammahajoamisessa ytimen energiatila muuttuu. Hajoamishetkeä ei voi ennustaa. Kaksi samanlaista ydintä voi hajota eri aikaan: toinen heti ja toinen vasta vuosien päästä. Ennustaa voi vain sen, kuinka todennäköisesti ydin hajoaa tietyn ajan kuluessa. Todennäköisyys on sama kaikille saman isotoopin ytimille. Isotooppi tarkoittaa saman alkuaineen ydintä, jossa on tietty määrä neutroneja. Todennäköisyys ei käytännössä riipu lämpötilasta, paineesta eikä kemiallisista sidoksista. Se ei riipu myöskään ytimen iästä: ydin ei vanhene. Ydin, joka on säilynyt pitkään, hajoaa seuraavan sekunnin aikana yhtä todennäköisesti kuin juuri syntynyt ydin.

```pysahdy
Näytteessä on aluksi $8000$ ydintä. Puoliintumisaika on $T_{1/2}$. Yksittäinen ydin on säilynyt hajoamatta kaksi puoliintumisaikaa. Millä todennäköisyydellä se hajoaa seuraavan puoliintumisajan aikana? Päättele näytteen ytimien määristä.
---
Kahden puoliintumisajan jälkeen näytteessä on $8000 \cdot \left(\tfrac{1}{2}\right)^2 = 2000$ ydintä. Kolmannen puoliintumisajan aikana niistä hajoaa puolet eli $1000$. Todennäköisyys on $\tfrac{1000}{2000} = 0{,}50$. Se on sama kuin juuri syntyneellä ytimellä.
```

### Suuri joukko ytimiä käyttäytyy säännöllisesti
Jokaisella ytimellä on sama hajoamistodennäköisyys. Siksi tietyssä ajassa hajoaa aina suunnilleen sama *osuus* jäljellä olevista ytimistä. Kuvassa on sata samanlaista ydintä. Yhden puoliintumisajan jälkeen niistä on jäljellä noin puolet ja kahden jälkeen noin neljäsosa. Hajonneet ytimet ovat kuitenkin sattumanvaraisissa kohdissa. Pienessä joukossa sattuma näkyy: osuus voi poiketa puolesta selvästi. Tavallisessa näytteessä on kuitenkin esimerkiksi $10^{15}$ ydintä. Silloin poikkeamat ovat suhteessa niin pieniä, ettei niitä huomaa.

<svg data-fig="ydin" viewBox="0 0 600 330" role="img" aria-label="Kolme ruudukkoa vierekkäin: samat 100 radioaktiivista ydintä kolmella eri hetkellä. Hajoamaton ydin on oranssi täysi ympyrä. Hajonnut ydin on harmaa rengas. Hetkellä t = 0 kaikki 100 ydintä ovat hajoamattomia. Yhden puoliintumisajan kuluttua hajoamattomia on 52. Kahden puoliintumisajan kuluttua hajoamattomia on 28. Hajonneet ytimet ovat sattumanvaraisissa kohdissa ruudukkoa. Ytimen paikka tai ikä ei kerro, hajoaako se." style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-9-ydin.webp" x="10.7" y="2.4" width="568.7" height="322.3" preserveAspectRatio="none"/>
  <foreignObject x="82.5" y="15.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = 0$</div></foreignObject>
  <foreignObject x="70" y="237.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#b84700">$N = 100$</div></foreignObject>
  <foreignObject x="253.5" y="15.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = T_{1/2}$</div></foreignObject>
  <foreignObject x="266" y="237.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#b84700">$N = 52$</div></foreignObject>
  <foreignObject x="437.5" y="15.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = 2T_{1/2}$</div></foreignObject>
  <foreignObject x="456" y="237.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#b84700">$N = 28$</div></foreignObject>
  <foreignObject x="63" y="285.5" width="474" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{oranssi: ei ole hajonnut,\ harmaa: hajonnut}$</div></foreignObject>
</svg>

### Puoliintumisaika
**Puoliintumisaika** $T_{1/2}$ on aika, jonka kuluessa näytteen hajoamattomista ytimistä hajoaa keskimäärin puolet. Yksittäinen ydin hajoaa sen aikana todennäköisyydellä $\tfrac{1}{2}$. Seuraavan puoliintumisajan aikana hajoaa puolet *jäljellä olevista* ytimistä. Siksi kahden puoliintumisajan kuluttua jäljellä on neljäsosa eikä nolla. Puoliintumisaika on isotoopin ominaisuus. Se ei riipu näytteen koosta eikä siitä, milloin ajanotto alkaa. Taulukossa on puoliintumisaikoja. Yksikkö $\text{d}$ on vuorokausi ja $\text{a}$ on vuosi.

```pysahdy
Näytteessä on aluksi $8000$ hajoamatonta ydintä. Näytteen puoliintumisaika on $2\,\text{h}$. Kuinka monta hajoamatonta ydintä on suunnilleen jäljellä $6\,\text{h}$:n kuluttua?
---
$6\,\text{h}$ on kolme puoliintumisaikaa. Määrä puolittuu siis kolme kertaa: $8000 \cdot \left(\tfrac{1}{2}\right)^3 = 1000$.
```

| Isotooppi | $T_{1/2}$ | Missä |
| --- | --- | --- |
| barium-$137\text{m}$ | $2{,}55\,\text{min}$ | koulun hajoamiskoe |
| fluori-18 | $110\,\text{min}$ | PET-kuvaus |
| teknetium-$99\text{m}$ | $6{,}01\,\text{h}$ | isotooppikuvaus |
| radon-222 | $3{,}82\,\text{d}$ | sisäilman radon |
| jodi-131 | $8{,}02\,\text{d}$ | kilpirauhashoito |
| cesium-137 | $30{,}1\,\text{a}$ | Tšernobylin laskeuma |
| hiili-14 | $5700\,\text{a}$ | radiohiiliajoitus |
| uraani-238 | $4{,}47 \cdot 10^{9}\,\text{a}$ | kallioperä |

Lähde: kirjallisuusarvot NNDC NuDat 3 -tietokannasta (Brookhaven National Laboratory), pyöristetty kolmeen merkitsevään numeroon. Jodi-131:lle käytetään vakiintunutta arvoa $8{,}02\,\text{d}$. Eri arvioinneissa sen puoliintumisaika on noin $8{,}021$–$8{,}025\,\text{d}$. Siksi pyöristys voi antaa myös $8{,}03\,\text{d}$. Tämän luvun laskuissa käytetään arvoa $8{,}02\,\text{d}$. Tarkempi arvo muuttaisi tuloksia vain vähän, kolmannessa merkitsevässä numerossa.

<figure class="unit-photo"><img src="pics/fy8/geiger-counter.webp" alt="Vanha säteilymittari pöydällä. Siinä on viisarinäyttö ja johdolla kiinni oleva pyöreä anturi."><figcaption>Geiger-mittari laskee hiukkasia, jotka osuvat anturiin. Kun mittari on aina samassa paikassa, pulssien määrä sekunnissa on taustasäteilyn vähentämisen jälkeen verrannollinen lähteen aktiivisuuteen.</figcaption></figure>

### Aktiivisuus
Näytteen **aktiivisuus** $A$ kertoo, kuinka monta hajoamista näytteessä tapahtuu aikayksikössä. Sen yksikkö on becquerel: $1\,\text{Bq}$ on yksi hajoaminen sekunnissa eli $1\,\tfrac{1}{\text{s}}$. Jokainen ydin hajoaa yhtä todennäköisesti. Siksi aktiivisuus on suoraan verrannollinen hajoamattomien ytimien määrään. Kun ytimiä on jäljellä puolet, myös aktiivisuus on puolet. Säteilymittari ei mittaa aktiivisuutta suoraan. Se laskee pulsseja niistä ionisoivista hiukkasista ja fotoneista, jotka osuvat sen anturiin. Pulssimäärä on verrannollinen aktiivisuuteen. Pulssimäärään tulee aina mukaan myös ympäristön **taustasäteily**, jota on kaikkialla.

## Kaava: Hajoamislaki

Kolme tunnusta tarkoittaa tässä luvussa muuta kuin luvussa *Atomiydin ja radioaktiivinen hajoaminen*. Siellä $A$ oli massaluku, $N$ neutroniluku ja $\lambda$ aallonpituus. Hajoamislaissa $A$ on aktiivisuus, $N$ hajoamattomien ytimien määrä ja $\lambda$ hajoamisvakio. Yksikkö kertoo, kummasta on kyse. Aktiivisuus on becquereleinä ja hajoamisvakio yksikössä $\tfrac{1}{\text{s}}$. Aallonpituus on metreinä.

### Puoliintumisaika lain muodossa
Näytteessä on alussa $N_0$ hajoamatonta ydintä. Jokainen puoliintumisaika kertoo määrän luvulla $\tfrac{1}{2}$. Ajan $t$ kuluttua hajoamattomia ytimiä on
```latex
N = N_0 \left(\frac{1}{2}\right)^{t/T_{1/2}}
```
missä $N$ on hajoamattomien ytimien määrä hetkellä $t$, $N_0$ niiden määrä hetkellä $t = 0$ ja $T_{1/2}$ puoliintumisaika. Eksponentti $\tfrac{t}{T_{1/2}}$ kertoo, kuinka monta puoliintumisaikaa on kulunut. Sen ei tarvitse olla kokonaisluku. Ajalla $t$ ja puoliintumisajalla on oltava sama yksikkö. Laki kuvaa suuren ydinjoukon käyttäytymistä. Pienessä joukossa todellinen $N$ poikkeaa laista satunnaisesti.

<svg data-fig="kuvaaja" viewBox="0 0 600 400" role="img" aria-label="Kuvaaja mittakaavassa: hajoamattomien ytimien määrä N ajan funktiona. Vaaka-akselilla on aika puoliintumisaikoina nollasta viiteen. Pystyakselilla on N. Siihen on merkitty neljäsosa, puolet ja alkumäärä N nolla. Käyrä alkaa arvosta N nolla ja laskee yhä loivemmin. Katkoviivat näyttävät, että yhden puoliintumisajan kohdalla jäljellä on puolet alkumäärästä. Kahden kohdalla jäljellä on neljäsosa ja kolmen kohdalla kahdeksasosa. Käyrä ei koskaan saavuta nollaa." style="max-width:100%;font-size:24px">
  <line x1="178" y1="332" x2="178" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="256.5" y1="332" x2="256.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="334.5" y1="332" x2="334.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="412.5" y1="332" x2="412.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="491" y1="332" x2="491" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="300.5" x2="530" y2="300.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="268.5" x2="530" y2="268.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="205" x2="530" y2="205" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="78.5" x2="530" y2="78.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="332" x2="544" y2="332" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M556,332 L543,338 L543,326 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="333" x2="100" y2="44" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,32 L106,45 L94,45 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="178" y1="332" x2="178" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="149" y="341.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$T_{1/2}$</div></foreignObject>
  <line x1="256.5" y1="332" x2="256.5" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="221.5" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2T_{1/2}$</div></foreignObject>
  <line x1="334.5" y1="332" x2="334.5" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="299.5" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3T_{1/2}$</div></foreignObject>
  <line x1="412.5" y1="332" x2="412.5" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="377.5" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4T_{1/2}$</div></foreignObject>
  <line x1="491" y1="332" x2="491" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="456" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$5T_{1/2}$</div></foreignObject>
  <line x1="93" y1="300.5" x2="100" y2="300.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="286" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\tfrac{1}{8}N_0$</div></foreignObject>
  <line x1="93" y1="268.5" x2="100" y2="268.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="254" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\tfrac{1}{4}N_0$</div></foreignObject>
  <line x1="93" y1="205" x2="100" y2="205" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="190.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\tfrac{1}{2}N_0$</div></foreignObject>
  <line x1="93" y1="78.5" x2="100" y2="78.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="55" y="64" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$N_0$</div></foreignObject>
  <foreignObject x="70" y="337.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="562" y="317.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t$</div></foreignObject>
  <foreignObject x="90" y="1.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$N$</div></foreignObject>
  <polyline points="100,78.5 103.5,86 107,94 111,101.5 114.5,108.5 118,115.5 121.5,122.5 125,129 128.5,135 132,141.5 136,147.5 139.5,153 143,158.5 146.5,164 150,169.5 154,174.5 157.5,179.5 161,184 164.5,189 168,193.5 171.5,197.5 175,202 179,206 182.5,210 186,213.5 189.5,217.5 193,221 197,224.5 200.5,228 204,231 207.5,234 211,237 214.5,240 218,243 222,246 225.5,248.5 229,251 232.5,253.5 236,256 240,258.5 243.5,261 247,263 250.5,265 254,267.5 257.5,269.5 261,271.5 265,273 268.5,275 272,277 275.5,278.5 279,280 283,282 286.5,283.5 290,285 293.5,286.5 297,288 300.5,289 304,290.5 308,292 311.5,293 315,294.5 318.5,295.5 322,296.5 326,297.5 329.5,299 333,300 336.5,301 340,302 343.5,303 347,303.5 351,304.5 354.5,305.5 358,306 361.5,307 365,308 369,308.5 372.5,309.5 376,310 379.5,310.5 383,311.5 386.5,312 390,312.5 394,313.5 397.5,314 401,314.5 404.5,315 408,315.5 412,316 415.5,316.5 419,317 422.5,317.5 426,318 429.5,318.5 433,319 437,319 440.5,319.5 444,320 447.5,320.5 451,320.5 455,321 458.5,321.5 462,321.5 465.5,322 469,322.5 472.5,322.5 476,323 480,323.5 483.5,323.5 487,324 490.5,324 494,324.5 498,324.5 501.5,325 505,325 508.5,325 512,325.5 515.5,325.5 519,326 523,326 526.5,326 530,326.5" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="178" y1="205" x2="178" y2="332" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="205" x2="178" y2="205" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="178" cy="205" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="256.5" y1="268.5" x2="256.5" y2="332" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="268.5" x2="256.5" y2="268.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="256.5" cy="268.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="334.5" y1="300.5" x2="334.5" y2="332" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="300.5" x2="334.5" y2="300.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="334.5" cy="300.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="100" cy="78.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="213.5" y="89" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#b84700"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$</span></div></foreignObject>
</svg>

### Hajoamisvakio ja aktiivisuus
**Hajoamisvakio** $\lambda$ kertoo, kuinka todennäköisesti ydin hajoaa aikayksikössä. Sen yksikkö on $\tfrac{1}{\text{s}}$. Kun $\lambda \Delta t$ on paljon pienempi kuin $1$, yksittäinen ydin hajoaa lyhyessä ajassa $\Delta t$ todennäköisyydellä, joka on suunnilleen $\lambda \Delta t$. Kun ytimiä on $N$, hajoamisia tapahtuu aikayksikössä keskimäärin $\lambda N$. Siksi aktiivisuus on
```kaavat
aktiivisuus :: A = \lambda N
```
missä $A$ on aktiivisuus ($\text{Bq}$), $\lambda$ hajoamisvakio ($\tfrac{1}{\text{s}}$) ja $N$ hajoamattomien ytimien määrä. Hajoamislain voi kirjoittaa myös luonnollisen eksponenttifunktion avulla:
```kaavat
hajoamislaki :: N = N_0 e^{-\lambda t}
```
Luku $e \approx 2{,}718$ on luonnollisen logaritmin kantaluku. Sen nimi on Neperin luku. Laskimessa se on $e^x$. Tässä se ei ole alkeisvaraus. Kumpikin muoto on sama laki. Koska $\tfrac{1}{2} = e^{-\ln 2}$, on $\left(\tfrac{1}{2}\right)^{t/T_{1/2}} = e^{-\ln 2 \cdot t/T_{1/2}}$. Tämä on $e^{-\lambda t}$, kun $\lambda = \tfrac{\ln 2}{T_{1/2}}$.

Puoliintumisajan kohdalla $N = \tfrac{1}{2}N_0$. Silloin $e^{-\lambda T_{1/2}} = \tfrac{1}{2}$ eli $\lambda T_{1/2} = \ln 2$. Merkintä $\ln$ tarkoittaa luonnollista logaritmia. Laskimessa on sille painike $\ln$. Luonnollinen logaritmi kertoo, mihin potenssiin luku $e$ pitää korottaa, jotta saadaan annettu luku. Hajoamisvakio ja puoliintumisaika liittyvät siis toisiinsa yhtälöllä
```kaavat
hajoamisvakio :: \lambda = \frac{\ln 2}{T_{1/2}}
```
missä $\ln 2 \approx 0{,}693$. Esimerkiksi teknetium-$99\text{m}$:lle $\lambda = \tfrac{0{,}693}{6{,}01 \cdot 3600\,\text{s}} \approx 3{,}20 \cdot 10^{-5}\,\tfrac{1}{\text{s}}$. Miljoonasta ytimestä hajoaa siis sekunnissa keskimäärin noin $32$. Aktiivisuus $A = \lambda N$ ja $\lambda$ on vakio. Siksi aktiivisuus pienenee samaa lakia kuin ytimien määrä:
```latex
A = A_0 \left(\frac{1}{2}\right)^{t/T_{1/2}}
```
missä $A_0$ on aktiivisuus hetkellä $t = 0$. Samoin pienenee hajoamattoman aineen massa, koska se on verrannollinen ytimien määrään.

Joskus näytteestä tunnetaan massa mutta ei ytimien määrää. Silloin $N$ lasketaan ainemäärän kautta: $N = \tfrac{m}{M} N_\text{A}$. Kaavassa $m$ on isotoopin massa, $M$ sen moolimassa ja $N_\text{A} = 6{,}022 \cdot 10^{23}\,\tfrac{1}{\text{mol}}$ Avogadron vakio. Esimerkiksi $1{,}0\,\text{g}$:ssa koboltti-60:tä on $\tfrac{1{,}0\,\text{g}}{60\,\text{g/mol}} \cdot 6{,}022 \cdot 10^{23}\,\tfrac{1}{\text{mol}} \approx 1{,}0 \cdot 10^{22}$ ydintä.

### Aika hajoamislaista
Joskus tiedetään, kuinka suuri osa ytimistä on jäljellä, ja halutaan tietää kulunut aika. Silloin eksponentti $t/T_{1/2}$ pitää saada pois potenssista. Se onnistuu ottamalla yhtälön molemmilta puolilta luonnollinen logaritmi $\ln$, koska $\ln(a^b) = b\ln a$. Lähtökohtana on $N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$. Se jaetaan ensin luvulla $N_0$:
```latex
\begin{aligned}
\frac{N}{N_0} &= \left(\frac{1}{2}\right)^{t/T_{1/2}} \\
\ln\frac{N}{N_0} &= \frac{t}{T_{1/2}}\ln\frac{1}{2} = -\frac{t}{T_{1/2}}\ln 2 \\
t &= T_{1/2}\,\frac{\ln(N_0/N)}{\ln 2}
\end{aligned}
```
Sama kaava toimii aktiivisuudelle, kun $N_0/N$ korvataan suhteella $A_0/A$, ja massalle suhteella $m_0/m$. Kun aika ratkaistaan, $T_{1/2}$ ja $t$ ovat samassa yksikössä. Suhteen $N_0/N$ on oltava suurempi kuin $1$.

```pysahdy
Aineen B puoliintumisaika on kaksi kertaa niin pitkä kuin aineen A. Kummalla aineella hajoamisvakio on suurempi? Kuinka monta kertaa suurempi?
---
Aineella A hajoamisvakio on kaksi kertaa niin suuri. Kaava on $\lambda = \tfrac{\ln 2}{T_{1/2}}$, joten kun puoliintumisaika kasvaa, hajoamisvakio pienenee samassa suhteessa.
```

```pysahdy
Jodi-131-kapselin aktiivisuus on alussa $550\,\text{MBq}$. Puoliintumisaika on $8{,}02\,\text{d}$. Kuinka pian aktiivisuus on $100\,\text{MBq}$?
---
$t = T_{1/2}\,\tfrac{\ln(A_0/A)}{\ln 2} = 8{,}02\,\text{d} \cdot \tfrac{\ln 5{,}50}{\ln 2} \approx 8{,}02\,\text{d} \cdot 2{,}46 \approx 19{,}7\,\text{d}$. Aikaa kuluu noin kaksi ja puoli puoliintumisaikaa. Se sopii siihen, että jäljellä on vajaa viidesosa.
```

### Eksponenttifunktion sovitus mittausaineistoon
Puoliintumisaika määritetään mittaamalla näytteen pulssimäärää tasaisin väliajoin. Todellisessa mittauksessa pisteet eivät ole täsmälleen mallin käyrällä. Syynä ovat hajoamisen satunnaisuus ja mittausepävarmuus. Siksi pisteisiin sovitetaan malli
```latex
y = A\,e^{-Ct} + B
```
missä $y$ on pulssimäärä mittausjaksossa, $C$ hajoamisvakio $\lambda$ ja $B$ taustasäteilyn pulssimäärä samassa jaksossa. Sovitus tarkoittaa sitä, että ohjelma etsii käyrän, joka sopii pisteisiin mahdollisimman hyvin. Ohjelman kerroin $A$ on pulssimäärä hetkellä $t = 0$ ilman taustaa. Se ei ole aktiivisuus. Puoliintumisaika saadaan sovituksen kertoimesta: $T_{1/2} = \tfrac{\ln 2}{C}$.

Graphical Analysis Pro -ohjelmassa sovitus tehdään näin:

1. Valitse aloitusikkunasta **Manuaalinen syöttö** ja kirjoita taulukkoon aika (s) ja pulssimäärä.
2. Avaa kuvaajatyökalujen valikko kuvaajan vasemman alakulman kuvakkeesta ja valitse **Käyrän sovitus**.
3. Valitse pudotusvalikosta eksponenttisovitus, jonka yhtälö on muotoa $A \cdot \exp(-C \cdot x) + B$ (englanninkielisessä versiossa *Natural Exponent*). Hyväksy valinta painikkeella **Ota käyttöön**.
4. Lue tulosruudusta kertoimet $A$, $B$ ja $C$. Ohjelma kirjoittaa ne desimaalipisteellä. Kirjoita raporttiin desimaalipilkku.

Kuvan aineisto on simuloitu barium-$137\text{m}$:n hajoamiskokeesta. Sovitus antaa $C = 0{,}004564\,\tfrac{1}{\text{s}}$. Siitä saadaan $T_{1/2} = 0{,}6931 : 0{,}004564\,\tfrac{1}{\text{s}} \approx 152\,\text{s}$. Kirjallisuusarvo on $2{,}552\,\text{min} = 153\,\text{s}$, joten ero on alle prosentin. Sovituksen kerroin $B \approx 4{,}8$ pulssia $10\,\text{s}$:n jaksossa on taustasäteilyn taso. Pisteet lähestyvät sitä.

<svg data-fig="sovitus" viewBox="0 0 600 380" role="img" aria-label="Kuvaaja mittakaavassa, simuloitu esimerkkiaineisto: barium-137m-näytteen pulssimäärä 10 sekunnin jaksoissa ajan funktiona. Aika on nollasta 900 sekuntiin, ja mittauspisteitä on 16, 60 sekunnin välein. Ensimmäisessä jaksossa on 249 pulssia. Määrä pienenee eksponentiaalisesti kohti taustasäteilyn tasoa, joka on noin 5 pulssia 10 sekunnissa. Pisteiden läpi on piirretty sovitettu käyrä A kertaa e potenssiin miinus C t plus B. Taustasäteilyn taso B on vaakasuora katkoviiva. Pisteet ovat käyrän molemmin puolin." style="max-width:100%;font-size:24px">
  <line x1="162.5" y1="312" x2="162.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="225.5" y1="312" x2="225.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="288" y1="312" x2="288" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="350.5" y1="312" x2="350.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="413.5" y1="312" x2="413.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="476" y1="312" x2="476" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="263" x2="476" y2="263" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="214.5" x2="476" y2="214.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="165.5" x2="476" y2="165.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="116.5" x2="476" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="68" x2="476" y2="68" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="312" x2="490" y2="312" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M502,312 L489,318 L489,306 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="313" x2="100" y2="44" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,32 L106,45 L94,45 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="162.5" y1="312" x2="162.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="140" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="225.5" y1="312" x2="225.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="203" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$300$</div></foreignObject>
  <line x1="288" y1="312" x2="288" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="265.5" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$450$</div></foreignObject>
  <line x1="350.5" y1="312" x2="350.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="328" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$600$</div></foreignObject>
  <line x1="413.5" y1="312" x2="413.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="391" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$750$</div></foreignObject>
  <line x1="476" y1="312" x2="476" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="453.5" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$900$</div></foreignObject>
  <line x1="93" y1="263" x2="100" y2="263" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="55" y="248.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="93" y1="214.5" x2="100" y2="214.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="200" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="93" y1="165.5" x2="100" y2="165.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="151" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="93" y1="116.5" x2="100" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="102" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="93" y1="68" x2="100" y2="68" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="53.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$250$</div></foreignObject>
  <foreignObject x="70" y="317.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="508" y="297.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="90" y="1.5" width="165" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{pulssia}\ /\ 10\,\text{s}$</div></foreignObject>
  <polyline points="100,307.5 476,307.5" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <foreignObject x="106.5" y="275" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$B$</div></foreignObject>
  <polyline points="100,63.5 103,71.5 106.5,79.5 109.5,87 112.5,94.5 115.5,101.5 119,108.5 122,115.5 125,122 128,128 131.5,134 134.5,140 137.5,145.5 140.5,151 144,156 147,161.5 150,166 153.5,171 156.5,175.5 159.5,180 162.5,184.5 166,188.5 169,192.5 172,196.5 175,200 178.5,203.5 181.5,207 184.5,210.5 187.5,214 191,217 194,220 197,223 200.5,225.5 203.5,228.5 206.5,231 209.5,233.5 213,236 216,238.5 219,241 222,243 225.5,245.5 228.5,247.5 231.5,249.5 234.5,251.5 238,253 241,255 244,257 247.5,258.5 250.5,260 253.5,261.5 256.5,263.5 260,265 263,266 266,267.5 269,269 272.5,270 275.5,271.5 278.5,272.5 281.5,274 285,275 288,276 291,277 294.5,278 297.5,279 300.5,280 303.5,281 307,282 310,282.5 313,283.5 316,284.5 319.5,285 322.5,286 325.5,286.5 328.5,287.5 332,288 335,288.5 338,289 341.5,290 344.5,290.5 347.5,291 350.5,291.5 354,292 357,292.5 360,293 363,293.5 366.5,294 369.5,294.5 372.5,295 375.5,295.5 379,295.5 382,296 385,296.5 388.5,297 391.5,297 394.5,297.5 397.5,298 401,298 404,298.5 407,299 410,299 413.5,299.5 416.5,299.5 419.5,300 422.5,300 426,300.5 429,300.5 432,301 435.5,301 438.5,301.5 441.5,301.5 444.5,301.5 448,302 451,302 454,302 457,302.5 460.5,302.5 463.5,302.5 466.5,303 469.5,303 473,303 476,303.5" fill="none" stroke="#1971c2" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="100" cy="68.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="125" cy="111" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="150" cy="171.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="175" cy="195" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="200.5" cy="233" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="225.5" cy="242.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="250.5" cy="263" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="275.5" cy="274" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="300.5" cy="276" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="325.5" cy="291.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="350.5" cy="291.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="375.5" cy="289.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="401" cy="298.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="426" cy="301.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="451" cy="303" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="476" cy="302" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="217" y="97" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$y = A\,e^{-Ct} + B$</span></div></foreignObject>
</svg>

## Esimerkki
Kilpirauhassyövän hoitoon valmistetun jodi-131-kapselin aktiivisuus on valmistushetkellä $550\,\text{MBq}$. Jodi-131:n puoliintumisaika on $8{,}02\,\text{d}$. Kuinka suuri kapselin aktiivisuus on $20{,}0\,\text{d}$ myöhemmin?

<!-- vaihe -->

**Tunnetut ja kysytty.** Alkuaktiivisuus on $A_0 = 550\,\text{MBq}$, puoliintumisaika on $T_{1/2} = 8{,}02\,\text{d}$ ja aika on $t = 20{,}0\,\text{d}$.

Kysytään aktiivisuutta $A$ hetkellä $t$.

<!-- vaihe -->

**Periaate.** Aktiivisuus on verrannollinen hajoamattomien ytimien määrään, $A = \lambda N$. Siksi se noudattaa samaa hajoamislakia: jokainen puoliintumisaika puolittaa sen. Kapselissa on valtavasti ytimiä, joten satunnaiset poikkeamat laista ovat merkityksettömiä.

<!-- vaihe -->

**Kaava ratkaistuna.** Kysytty aktiivisuus saadaan suoraan hajoamislaista:
```latex
A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Niitä ei tarvita. Aika ja puoliintumisaika ovat molemmat vuorokausina, joten niiden suhde on pelkkä luku. Aktiivisuus saadaan samassa yksikössä kuin $A_0$ eli megabecquereleinä.

<!-- vaihe -->

**Sijoitus.**
```latex
\begin{aligned}
&A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\
&= 550\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{20{,}0\,\text{d} / 8{,}02\,\text{d}} \\
&= 550\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{2{,}4938} \\
&= 550\,\text{MBq} \cdot 0{,}17754 \\
&\approx 97{,}6\,\text{MBq}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Kapselin aktiivisuus on $20{,}0\,\text{d}$:n kuluttua noin $97{,}6\,\text{MBq}$. Vastauksessa on kolme merkitsevää numeroa, koska puoliintumisajassa $8{,}02\,\text{d}$ ja ajassa $20{,}0\,\text{d}$ on kolme.

<!-- vaihe -->

**Järkevyys.** Aikaa kului vajaat kaksi ja puoli puoliintumisaikaa. Kahden puoliintumisajan jälkeen aktiivisuus olisi $550\,\text{MBq} : 4 \approx 138\,\text{MBq}$ ja kolmen jälkeen $550\,\text{MBq} : 8 \approx 69\,\text{MBq}$. Tulos $97{,}6\,\text{MBq}$ on näiden välissä, kuten pitää.

## Yleinen virhekäsitys
Moni ajattelee näin: jos puolet ytimistä hajoaa yhdessä puoliintumisajassa, loput hajoavat seuraavassa. Silloin näyte olisi tyhjä kahden puoliintumisajan jälkeen. Hajoaminen ei kuitenkaan etene tasaisella nopeudella. Jokaisessa puoliintumisajassa hajoaa puolet *jäljellä olevista* ytimistä. Siksi jäljellä on ensin neljäsosa, sitten kahdeksasosa ja niin edelleen. Aktiivisuus pienenee samaa tahtia, koska hajoamisia on sitä vähemmän, mitä vähemmän ytimiä on jäljellä.

Toinen virhe on ajatella, että pitkään säilynyt ydin on "vuorossa" ja hajoaa siksi todennäköisemmin. Ytimellä ei ole muistia. Sen hajoamistodennäköisyys seuraavan sekunnin aikana on aina sama. Siksi jäljellä olevista ytimistä hajoaa jokaisessa puoliintumisajassa sama osuus.

## Tiivistelmä
- Yksittäisen ytimen hajoamishetkeä ei voi ennustaa. Jokaisella saman isotoopin ytimellä on sama hajoamistodennäköisyys aikayksikössä. Se ei riipu ytimen iästä.
- Puoliintumisaika $T_{1/2}$ on aika, jonka kuluessa hajoamattomista ytimistä hajoaa keskimäärin puolet: $N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} = N_0 e^{-\lambda t}$.
- Hajoamisvakio on $\lambda = \tfrac{\ln 2}{T_{1/2}}$, ja aktiivisuus on $A = \lambda N$. Yksikkö on $1\,\text{Bq} = 1\,\tfrac{1}{\text{s}}$. Aktiivisuus pienenee samaa hajoamislakia kuin ytimien määrä.
- Puoliintumisaika määritetään sovittamalla mittauspisteisiin funktio $y = A\,e^{-Ct} + B$. Kerroin $C$ on hajoamisvakio ja $B$ on taustasäteily. Puoliintumisaika on $T_{1/2} = \tfrac{\ln 2}{C}$.

# Mittaaminen ja mittauksen luotettavuus

> **Miksi** kymmenen opiskelijaa saa samasta kuulan vierimisajasta kymmenen eri tulosta, vaikka kaikilla on samanlainen kello?

<svg data-fig="hero" data-style="house" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: luokan pöydällä on kalteva alumiinikouru. Teräskuula on juuri vierinyt kourun alapäähän. Etualalla kymmenen kättä pitää sekuntikelloja. Kellojen viisarit ovat vähän eri kohdissa. Kaikki kellot mittasivat silti samaa vierimistä." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy1/fy1-3-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus
**Mittaus** tarkoittaa suureen arvon määrittämistä. Arvoa verrataan yksikköön. Mittaustulos on lukuarvo ja yksikkö, esimerkiksi $2{,}43\,\text{s}$. Tulos poikkeaa yleensä vähän suureen oikeasta arvosta. Mittarin lukeminen, mittaustapa ja olosuhteet tuovat tulokseen poikkeaman. Tuloksen ja oikean arvon erotus $x - x_\text{oikea}$ on **mittausvirhe**. Jokaiseen mittaustulokseen liittyy epävarmuutta, myös taitavan mittaajan tulokseen. Oikeaa arvoa ei yleensä tunneta. Siksi ei tunneta myöskään mittausvirhettä tai sen suuruutta. Siksi tuloksen mukana ilmoitetaan **mittausepävarmuus**. Se on arvio siitä, kuinka suuri mittausvirhe voi olla. Se ei yleensä tarkoita suurinta mahdollista eroa oikeaan arvoon.

Virheet jaetaan kolmeen lajiin: karkeaan virheeseen, satunnaisvirheeseen ja systemaattiseen virheeseen. Lajit eroavat toisistaan siinä, miten ne käyttäytyvät, kun mittaus toistetaan.

<figure class="unit-photo"><img src="pics/fy1/caliper-measurement.webp" alt="Kädet pitelevät metallista työntömittaa. Mittarin leukojen välissä on pieni kappale."><figcaption>Työntömitalla pituuden voi lukea millimetrin osien tarkkuudella. Mittarin tarkkuus vaikuttaa siihen, kuinka epävarma mittaustulos on.</figcaption></figure>

### Karkea virhe
**Karkea virhe** on yksittäinen selvä erehdys. Mittari luetaan väärin. Luku kirjataan väärin, esimerkiksi $3{,}52\,\text{s}$ eikä $3{,}25\,\text{s}$. Kerran kello käynnistetään vahingossa vasta, kun kuula on jo liikkeellä. Tulos voidaan myös kirjata väärässä yksikössä. Karkea virhe näkyy yleensä tuloksena, joka poikkeaa selvästi muista. Sitä ei arvioida eikä siitä lasketa keskiarvoa. Sen sijaan se etsitään. Poikkeava tulos tarkistetaan, ja mittaus voidaan tarvittaessa toistaa. Tulosta ei poisteta pelkästään siksi, että se poikkeaa muista. Tulos jätetään pois laskuista vain, jos virheen syy löytyy. Poisjättö perustellaan ja kirjataan muistiin.

### Satunnaisvirhe
**Satunnaisvirhe** vaihtelee mittauksesta toiseen sattumanvaraisesti. Se voi olla kumpaan suuntaan tahansa. Kun kuulan vierimisaikaa mitataan käsikellolla, satunnaisvirhe syntyy reaktioajasta. Välillä kello käynnistyy hieman liian aikaisin ja välillä liian myöhään. Myös asteikon lukeminen kahden viivan väliltä tuo satunnaisvirhettä. Satunnaisvirhe näkyy hajontana: samasta suureesta saadaan joka kerta vähän eri luku. Kun mittaus toistetaan, hajonta tulee näkyviin. Keskiarvossa satunnaisvirheen vaikutus pienenee, koska liian suuret ja liian pienet tulokset kumoavat osin toisensa eli tasoittavat toisiaan. Yksittäisten tulosten hajonta ei kuitenkaan pienene.

### Systemaattinen virhe
**Systemaattinen virhe** vääristää jokaista mittausta samaan suuntaan. Usein se on kaikilla lukemilla yhtä suuri, mutta ei aina. Venynyt mittanauha näyttää jokaisen pituuden samassa suhteessa liian lyhyeksi, joten virhe kasvaa pituuden mukana. Systemaattinen virhe syntyy esimerkiksi väärästä nollakohdasta (vaaka näyttää tyhjänä $1{,}2\,\text{g}$). Se voi syntyä myös huonosti säädetystä mittarista tai mittaustavasta, kuten asteikon katsomisesta vinosti. Kaikki tulokset siirtyvät samaan suuntaan. Siksi ne voivat olla tiiviisti ryhmässä mutta väärässä paikassa. Toistaminen ja keskiarvo eivät poista systemaattista virhettä. Se huomataan vertaamalla tulosta tunnettuun vertailuarvoon tai toiseen mittaustapaan. Sen jälkeen se korjataan.

<svg data-fig="error-types" data-style="house" viewBox="0 0 600 400" role="img" aria-label="Kaavakuva samasta mittauksesta kahdella tavalla, aika-akseli mittakaavassa. Ylhäällä on satunnaisvirhe. Kymmenen tulosta on hajallaan oikean arvon 2,40 s molemmin puolin. Keskiarvo 2,41 s on lähellä oikeaa arvoa. Alhaalla on systemaattinen virhe. Kymmenen tulosta on tiiviissä ryhmässä. Ryhmä on kuitenkin kokonaan oikean arvon oikealla puolella. Keskiarvo 2,59 s on noin 0,19 s liian suuri." style="max-width:100%;font-size:24px">
  <foreignObject x="14" y="11.5" width="432" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Satunnaisvirhe: tulokset hajaantuvat}$</div></foreignObject>
  <line x1="203.5" y1="158" x2="203.5" y2="72" stroke="#2b8a3e" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="7 6"/>
  <line x1="208.5" y1="158" x2="208.5" y2="72" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <circle cx="131.5" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="160.5" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="174.5" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="189" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="203.5" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="203.5" cy="130" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="232" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="232" cy="130" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="260.5" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="289.5" cy="146" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="48" y1="158" x2="506" y2="158" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <path d="M514,158 L502.5,163 L506,158 L502.5,153 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="60" y1="158" x2="60" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="37.5" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}2$</div></foreignObject>
  <line x1="131.5" y1="158" x2="131.5" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="109" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}3$</div></foreignObject>
  <line x1="203.5" y1="158" x2="203.5" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="181" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}4$</div></foreignObject>
  <line x1="275" y1="158" x2="275" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="252.5" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}5$</div></foreignObject>
  <line x1="346.5" y1="158" x2="346.5" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="324" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}6$</div></foreignObject>
  <line x1="418.5" y1="158" x2="418.5" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="396" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}7$</div></foreignObject>
  <line x1="490" y1="158" x2="490" y2="165" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="467.5" y="169.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}8$</div></foreignObject>
  <foreignObject x="520" y="143.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="74.5" y="43.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\text{oikea arvo}$</div></foreignObject>
  <foreignObject x="217.5" y="43.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{keskiarvo}$</div></foreignObject>
  <foreignObject x="14" y="207.5" width="470" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Systemaattinen virhe: tulokset siirtyvät}$</div></foreignObject>
  <line x1="203.5" y1="354" x2="203.5" y2="268" stroke="#2b8a3e" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="7 6"/>
  <line x1="342.5" y1="354" x2="342.5" y2="268" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <circle cx="303.5" cy="342" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="318" cy="342" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="332.5" cy="342" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="332.5" cy="326" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="346.5" cy="342" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="346.5" cy="326" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="346.5" cy="310" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="346.5" cy="294" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="361" cy="342" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="375.5" cy="342" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="48" y1="354" x2="506" y2="354" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <path d="M514,354 L502.5,359 L506,354 L502.5,349 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="60" y1="354" x2="60" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="37.5" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}2$</div></foreignObject>
  <line x1="131.5" y1="354" x2="131.5" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="109" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}3$</div></foreignObject>
  <line x1="203.5" y1="354" x2="203.5" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="181" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}4$</div></foreignObject>
  <line x1="275" y1="354" x2="275" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="252.5" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}5$</div></foreignObject>
  <line x1="346.5" y1="354" x2="346.5" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="324" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}6$</div></foreignObject>
  <line x1="418.5" y1="354" x2="418.5" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="396" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}7$</div></foreignObject>
  <line x1="490" y1="354" x2="490" y2="361" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="467.5" y="365.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2{,}8$</div></foreignObject>
  <foreignObject x="520" y="339.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="74.5" y="239.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\text{oikea arvo}$</div></foreignObject>
  <foreignObject x="351.5" y="239.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{keskiarvo}$</div></foreignObject>
  <line x1="205.5" y1="288" x2="328.5" y2="288" stroke="#1f2933" stroke-width="3.25" stroke-linecap="butt"/>
  <path d="M340.5,288 L323.5,295.5 L328.5,288 L323.5,280.5 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="238" y="255.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\Delta t_\text{sys}$</div></foreignObject>
  <line x1="24" y1="206" x2="576" y2="206" stroke="#6b7480" stroke-width="1.25" stroke-linecap="butt" stroke-dasharray="5 4"/>
</svg>

```pysahdy
Mittaat saman pituuden 20 kertaa ja lasket keskiarvon. Mittarin nollakohta on väärässä. Poistaako keskiarvo virheen?
---
Ei poista. Systemaattinen virhe siirtää jokaista tulosta samaan suuntaan. Siksi myös keskiarvo on väärässä. Virheen huomaa, kun vertaa tulosta tunnettuun arvoon.
```

### Toistettavuus ja oikeellisuus
Mittauksen luotettavuutta kuvataan kahdella asialla. **Toistettavuus** kertoo, kuinka lähelle toisiaan toistetut mittaukset osuvat. Satunnaisvirhe heikentää toistettavuutta. **Oikeellisuus** kertoo, kuinka lähellä keskiarvo on oikeaa arvoa. Systemaattinen virhe heikentää oikeellisuutta. Mittauksen toistettavuus voi olla hyvä, vaikka oikeellisuus on huono, kuten kuvan alempi sarja. Luotettavassa mittauksessa on molemmat.

```pysahdy
Mittaussarjan tulokset ovat lähellä toisiaan, mutta niiden keskiarvo on kaukana oikeasta arvosta. Onko mittauksen toistettavuus hyvä? Entä oikeellisuus?
---
Toistettavuus on hyvä, koska tulokset ovat lähellä toisiaan. Oikeellisuus on huono, koska keskiarvo on kaukana oikeasta arvosta. Syynä on systemaattinen virhe.
```

<figure class="unit-photo"><img src="pics/fy1/ligo-hanford.webp" alt="Aavikko, jossa pitkä betoniputki johtaa isolle rakennukselle."><figcaption>LIGO-tutkimuslaitos Hanfordissa Yhdysvalloissa. Sen kilometrien pituiset varret huomaavat pituuden muutoksia, jotka ovat paljon atomiydintä pienempiä.</figcaption></figure>

## Kaava: Keskiarvo ja virhearvio
Toistetun mittauksen paras arvio on tulosten keskiarvo:
```kaavat
keskiarvo :: \bar{x} = \frac{x_1 + x_2 + \dots + x_n}{n}
```
missä $\bar{x}$ on keskiarvo, $x_1, x_2, \dots, x_n$ ovat yksittäiset mittaustulokset ja $n$ on mittausten lukumäärä. Keskiarvo saadaan, kun tulosten summa jaetaan mittausten lukumäärällä. Siksi yhden tuloksen poikkeama vaikuttaa keskiarvoon sitä vähemmän, mitä enemmän mittauksia on.

### Virhearvio
Tällä kurssilla toistettujen tulosten hajontaa arvioidaan yksinkertaisella likimääräisellä menetelmällä. Hajonta on sama asia kuin satunnaisvirheen suuruus. Arvio on vaihteluvälin puolikas:
```latex
\Delta x = \frac{x_\text{max} - x_\text{min}}{2}
```
missä $\Delta x$ on virhearvio, $x_\text{max}$ suurin ja $x_\text{min}$ pienin tulos. Virhearvio on tässä arvio **mittausepävarmuudesta**. Se ei ole itse mittausvirhe, koska mittausvirhettä ei tunneta. Se on arvio siitä, kuinka suuri mittausvirhe voi olla. Se on aina positiivinen. Tulos ilmoitetaan muodossa $\bar{x} \pm \Delta x$.

Virhearvio on karkea arvio, ei ehdoton raja. Yksittäinen tulos jää usein juuri sen ulkopuolelle. Vaihteluvälin puolikas kuvaa yksittäisten tulosten hajontaa. Keskiarvon epävarmuus on yleensä tätä hajontaa pienempi. Se pienenee, kun mittauksia on enemmän. Siksi $\Delta x$ on keskiarvolle varovainen arvio. Menetelmä sopii tämän kurssin mittauksiin, joissa toistoja on muutama. Tarkemmat menetelmät perustuvat tilastolliseen hajontaan.

<svg data-fig="range-half" data-style="house" viewBox="0 0 600 330" role="img" aria-label="Kaavakuva, ei lukuarvoja: kuusi mittaustulosta aika-akselilla. Suurin tulos t_max ja pienin tulos t_min ovat vaihteluvälin päät. Vaihteluvälin pituus on t_max − t_min. Keskiarvo on merkitty pystyviivalla. Vaihteluvälin puolikas Δt on arvio satunnaisvirheestä. Tulos ilmoitetaan muodossa keskiarvo plus miinus Δt." style="max-width:100%;font-size:24px">
  <circle cx="143.5" cy="158" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="196" cy="158" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="227.5" cy="158" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="269.5" cy="158" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="332.5" cy="158" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="395.5" cy="158" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="143.5" y1="144" x2="143.5" y2="104" stroke="#6b7480" stroke-width="1.25" stroke-linecap="butt" stroke-dasharray="5 4"/>
  <line x1="395.5" y1="144" x2="395.5" y2="104" stroke="#6b7480" stroke-width="1.25" stroke-linecap="butt" stroke-dasharray="5 4"/>
  <line x1="151.5" y1="114" x2="377.5" y2="114" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M387.5,114 L373.5,120 L377.5,114 L373.5,108 Z" fill="#6b7480" stroke-linejoin="round"/>
  <line x1="387.5" y1="114" x2="161.5" y2="114" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M151.5,114 L165.5,108 L161.5,114 L165.5,120 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="209.5" y="67.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{max} - t_\text{min}$</div></foreignObject>
  <line x1="58" y1="170" x2="506" y2="170" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <path d="M514,170 L502.5,175 L506,170 L502.5,165 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="520" y="155.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t$</div></foreignObject>
  <foreignObject x="114.5" y="181.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{min}$</div></foreignObject>
  <foreignObject x="366.5" y="181.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{max}$</div></foreignObject>
  <path d="M260.75,177 L252.75,192 L268.75,192 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="244" y="199.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\bar{t}$</div></foreignObject>
  <rect x="134.5" y="236" width="252" height="16" fill="#b2f2bb" stroke="#2b8a3e" stroke-width="2.5"/>
  <line x1="261" y1="230" x2="261" y2="258" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="54.5" y="229.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\bar{t} - \Delta t$</div></foreignObject>
  <foreignObject x="397" y="229.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\bar{t} + \Delta t$</div></foreignObject>
  <foreignObject x="221" y="263" width="158" height="58" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\Delta t = \dfrac{t_\text{max} - t_\text{min}}{2}$</div></foreignObject>
</svg>

```pysahdy
Ajanotossa saadaan tulokset $4{,}2\,\text{s}$, $4{,}6\,\text{s}$ ja $4{,}4\,\text{s}$. Mikä on virhearvio $\Delta t$? Miten tulos kirjoitetaan?
---
Virhearvio on vaihteluvälin puolikas: $\Delta t = \frac{4{,}6\,\text{s} - 4{,}2\,\text{s}}{2} = 0{,}2\,\text{s}$. Keskiarvo on $4{,}4\,\text{s}$. Tulos on $4{,}4\,\text{s} \pm 0{,}2\,\text{s}$.
```

Vaihteluvälin puolikas on yksinkertainen arvio tulosten hajonnasta. Se ei ole yleinen tapa määrittää mittausepävarmuutta. Se ei paljasta systemaattista virhettä. Systemaattinen virhe siirtää kaikkia tuloksia samaan suuntaan. Jos kaikki tulokset ovat samat, hajontaa ei näy. Epävarmuus ei silti ole nolla. Silloin arvioidaan lukeman epävarmuus, kuten alla.

### Kahden tuloksen vertaaminen
Kahta mittaustulosta verrataan niiden epävarmuusväleillä. Välit ovat $x_1 \pm \Delta x_1$ ja $x_2 \pm \Delta x_2$. Jos välit menevät päällekkäin, mittaukset eivät osoita eroa. Silloin tulokset sopivat yhteen. Jos välit eivät mene päällekkäin, ero näyttää suuremmalta kuin epävarmuusarviot selittävät. Tämä on yksinkertainen tarkistus eikä tilastollinen testi. Se antaa vihjeen erosta mutta ei todista sitä. Esimerkiksi $3{,}18\,\text{s} \pm 0{,}12\,\text{s}$ ja $3{,}35\,\text{s} \pm 0{,}10\,\text{s}$ sopivat yhteen. Välit $3{,}06$–$3{,}30\,\text{s}$ ja $3{,}25$–$3{,}45\,\text{s}$ menevät nimittäin osittain päällekkäin.

<svg data-fig="compare-intervals" data-style="house" viewBox="0 0 600 370" role="img" aria-label="Kaavakuva on mittakaavassa. Samalla aika-akselilla 3,0 sekunnista 3,5 sekuntiin on kaksi paria vaakasuoria epävarmuusjanoja. Ylemmät janat ovat 3,18 s ± 0,12 s ja 3,35 s ± 0,10 s. Ne menevät osittain päällekkäin, joten tulokset sopivat yhteen. Alempien janojen välissä on rako. Siksi ero on suurempi kuin epävarmuusarviot selittävät." style="max-width:100%;font-size:24px">
  <foreignObject x="14" y="7.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{sopivat yhteen}$</div></foreignObject>
  <rect x="280" y="62" width="48" height="82" fill="#b2f2bb"/>
  <foreignObject x="128" y="37.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$3{,}18\,\text{s} \pm 0{,}12\,\text{s}$</div></foreignObject>
  <line x1="97.5" y1="80" x2="328" y2="80" stroke="#1971c2" stroke-width="4" stroke-linecap="butt"/>
  <line x1="97.5" y1="70" x2="97.5" y2="90" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <line x1="328" y1="70" x2="328" y2="90" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="213" cy="80" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="280" y1="126" x2="472" y2="126" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="280" y1="116" x2="280" y2="136" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="472" y1="116" x2="472" y2="136" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="376" cy="126" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="291" y="141.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}35\,\text{s} \pm 0{,}10\,\text{s}$</div></foreignObject>
  <line x1="24" y1="180" x2="576" y2="180" stroke="#6b7480" stroke-width="1.25" stroke-linecap="butt" stroke-dasharray="5 4"/>
  <foreignObject x="14" y="189.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{ero on suurempi kuin}$</div></foreignObject>
  <foreignObject x="14" y="217.5" width="332" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{epävarmuusarviot selittävät}$</div></foreignObject>
  <line x1="78.5" y1="262" x2="193.5" y2="262" stroke="#1971c2" stroke-width="4" stroke-linecap="butt"/>
  <line x1="78.5" y1="252" x2="78.5" y2="272" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <line x1="193.5" y1="252" x2="193.5" y2="272" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="136" cy="262" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="318.5" y1="292" x2="453" y2="292" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="318.5" y1="282" x2="318.5" y2="302" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="453" y1="282" x2="453" y2="302" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="385.5" cy="292" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <line x1="28" y1="322" x2="532" y2="322" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <path d="M540,322 L528.5,327 L532,322 L528.5,317 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="40" y1="322" x2="40" y2="329" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="17.5" y="333.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}0$</div></foreignObject>
  <line x1="136" y1="322" x2="136" y2="329" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="113.5" y="333.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}1$</div></foreignObject>
  <line x1="232" y1="322" x2="232" y2="329" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="209.5" y="333.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}2$</div></foreignObject>
  <line x1="328" y1="322" x2="328" y2="329" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="305.5" y="333.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}3$</div></foreignObject>
  <line x1="424" y1="322" x2="424" y2="329" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="401.5" y="333.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}4$</div></foreignObject>
  <line x1="520" y1="322" x2="520" y2="329" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="497.5" y="333.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}5$</div></foreignObject>
  <foreignObject x="546" y="307.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
</svg>

### Pyöristys
Virhearvio pyöristetään yhteen merkitsevään numeroon. Jos sen ensimmäinen numero on 1, virhearvio pyöristetään kahteen merkitsevään numeroon. Tulos pyöristetään samaan desimaaliin: $3{,}18\,\text{s} \pm 0{,}12\,\text{s}$ eikä $3{,}1817\,\text{s} \pm 0{,}12\,\text{s}$. Näin tuloksessa ei ole numeroita, joihin ei voi luottaa epävarmuuden takia. Jos virhearviota ei lasketa, keskiarvo ilmoitetaan yhtä tarkasti kuin mittaustulokset.

### Lukeman epävarmuus
Joskus mittaus tehdään vain kerran, ja arvo luetaan asteikolta. Yksinkertaisessa tilanteessa lukeman epävarmuudeksi voi arvioida esimerkiksi puolet pienimmästä asteikkovälistä $d$:
```latex
\Delta x = \frac{d}{2}
```
Viivaimella, jonka pienin asteikkoväli on $1{,}0\,\text{mm}$, lukeman epävarmuudeksi voi näin arvioida $0{,}5\,\text{mm}$. Mittauksen kokonaisepävarmuuteen voivat kuitenkin vaikuttaa myös mittausmenetelmä, mittalaite ja muut virhelähteet. Pienin asteikkoväli tai näytön viimeisen numeron askel on mittalaitteen **resoluutio**. Resoluutio ei yksin kerro epävarmuutta. Käsikello näyttää sadasosasekunnit. Käsin otetun ajan epävarmuus on kuitenkin reaktioajan vuoksi sekunnin kymmenesosien luokkaa.

### Suhteellinen epävarmuus
Mittausepävarmuuden arvion $\Delta x$ suhdetta tulokseen kutsutaan suhteelliseksi epävarmuudeksi:
```latex
\varepsilon = \frac{\Delta x}{\bar{x}} \cdot 100\,\%
```
missä $\varepsilon$ on suhteellinen epävarmuus prosentteina. Se kertoo, onko epävarmuus tuloksen kokoon nähden pieni vai suuri. Epävarmuus $0{,}5\,\text{mm}$ on pieni metrin mittaukselle mutta suuri millimetrin paksuiselle langalle.

### Systemaattisen virheen korjaus
Systemaattinen virhe arvioidaan näin. Mitataan suure, jonka oikea arvo tunnetaan. Sitten mittaustulosten keskiarvoa verrataan oikeaan arvoon. Vertailukohde voi olla esimerkiksi tyhjä vaaka, jäävesi, jonka lämpötila on $0\,{}^\circ\text{C}$, tai tarkasti tunnetun pituinen sauva:
```latex
\Delta x_\text{sys} = \bar{x}_\text{vertailu} - x_\text{oikea}
```
missä $\bar{x}_\text{vertailu}$ on vertailumittausten keskiarvo ja $x_\text{oikea}$ vertailusuureen oikea arvo. Joskus virhe on kaikilla lukemilla sama, esimerkiksi väärän nollakohdan takia. Silloin korjattu tulos saadaan vähentämällä virhe lukemasta:
```latex
x = x_\text{lukema} - \Delta x_\text{sys}
```

<svg data-fig="zero-scale" data-style="house" viewBox="0 0 600 392" role="img" aria-label="Kaavakuva, ei mittakaavassa: keittiövaaka kahdesti. Vasemmalla pannu on tyhjä, mutta vaaka näyttää 1,2 g. Nollakohta on siis väärin. Oikealla pannulla on rautakappale, ja vaaka näyttää 48,7 g. Kappaleen massa saadaan, kun nollalukema vähennetään lukemasta: 48,7 g miinus 1,2 g on 47,5 g." style="max-width:100%;font-size:24px">
  <image href="pics/fy1/fy1-3-zero-scale.webp" x="1.2" y="2.5" width="597" height="395.5" preserveAspectRatio="none"/>
  <foreignObject x="115" y="245.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1{,}2\,\text{g}$</div></foreignObject>
  <foreignObject x="408.5" y="245.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$48{,}7\,\text{g}$</div></foreignObject>
  <foreignObject x="96" y="321.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{tyhjä: } m_0$</div></foreignObject>
  <foreignObject x="365" y="321.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{lukema } m_\text{lukema}$</div></foreignObject>
  <foreignObject x="109" y="13.5" width="382" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{systemaattinen virhe: nollakohta}$</div></foreignObject>
  <foreignObject x="221" y="357.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$m = m_\text{lukema} - m_0$</div></foreignObject>
</svg>

## Esimerkki
Opiskelija mittaa kuulan vierimisajan rampilla käsikellolla kuusi kertaa. Hän saa tulokset $3{,}12\,\text{s}$, $3{,}25\,\text{s}$, $3{,}07\,\text{s}$, $3{,}31\,\text{s}$, $3{,}19\,\text{s}$ ja $3{,}15\,\text{s}$. Mikä on mittaustulos virhearvion kanssa? Kuinka suuri on suhteellinen epävarmuus?

<!-- vaihe -->

**Tunnetut ja kysytty.** Mittauksia on $n = 6$. Pienin tulos on $t_\text{min} = 3{,}07\,\text{s}$ ja suurin $t_\text{max} = 3{,}31\,\text{s}$.

Kysytään keskiarvoa $\bar{t}$, virhearviota $\Delta t$ ja suhteellista epävarmuutta $\varepsilon$.

<!-- vaihe -->

**Periaate.** Käsin tehdyssä ajanotossa on satunnaisvirhe, koska reaktioaika vaihtelee. Siksi tulokseksi otetaan keskiarvo ja virhearvioksi vaihteluvälin puolikas. Suhteellinen epävarmuus vertaa virhearviota tulokseen.

<!-- vaihe -->

**Kaava ratkaistuna.**
```latex
\begin{aligned}
\bar{t} &= \frac{t_1 + t_2 + \dots + t_n}{n} \\
\Delta t &= \frac{t_\text{max} - t_\text{min}}{2} \\
\varepsilon &= \frac{\Delta t}{\bar{t}} \cdot 100\,\%
\end{aligned}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Niitä ei tarvita. Kaikki ajat ovat sekunteina. Suhteellinen epävarmuus on yksikötön luku. Se kerrotaan sadalla, jolloin saadaan prosentteja.

<!-- vaihe -->

**Sijoitus.** Tulosten summa on $$\begin{aligned} &3{,}12\,\text{s} + 3{,}25\,\text{s} + 3{,}07\,\text{s} + 3{,}31\,\text{s} + 3{,}19\,\text{s} \\ &+ 3{,}15\,\text{s} \\ &= 19{,}09\,\text{s} \end{aligned}$$. Sijoitetaan summa ja muut lukuarvot yksikköineen:
```latex
\begin{aligned}
\bar{t} &= \frac{t_1 + t_2 + \dots + t_n}{n} \\
&= \frac{19{,}09\,\text{s}}{6} \\
&= 3{,}1817\,\text{s}
\\[4pt]
\Delta t &= \frac{t_\text{max} - t_\text{min}}{2} \\
&= \frac{3{,}31\,\text{s} - 3{,}07\,\text{s}}{2} \\
&= 0{,}12\,\text{s}
\\[4pt]
\varepsilon &= \frac{\Delta t}{\bar{t}} \cdot 100\,\% \\
&= \frac{0{,}12\,\text{s}}{3{,}1817\,\text{s}} \cdot 100\,\% \\
&= 3{,}8\,\%
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Virhearvio $0{,}12\,\text{s}$ on kahden numeron luku, koska sen ensimmäinen numero on 1. Keskiarvo pyöristetään samaan desimaaliin. Mittaustulos on siis $t = 3{,}18\,\text{s} \pm 0{,}12\,\text{s}$. Suhteellinen epävarmuus on $3{,}8\,\%$. Siinä on kaksi merkitsevää numeroa, kuten virhearviossa.

<!-- vaihe -->

**Järkevyys.** Väli $3{,}18\,\text{s} \pm 0{,}12\,\text{s}$ eli $3{,}06\,\text{s}$–$3{,}30\,\text{s}$ kattaa viisi kuudesta tuloksesta. Tulos $3{,}31\,\text{s}$ jää juuri sen ulkopuolelle. Se sopii siihen, että virhearvio on karkea. Suhteellinen epävarmuus on muutaman prosentin. Se on tavallista käsin otetulle ajalle. Toistot kertovat kuitenkin vain satunnaisvirheestä. Systemaattisen virheen paljastaisi vasta vertailu toiseen mittaustapaan.

<svg data-fig="example-plot" data-style="house" viewBox="0 0 600 330" role="img" aria-label="Mittaustulokset (t, aika) mittakaavassa: kuusi tulosta väliltä 3,07 s – 3,31 s. Keskiarvo on 3,18 s. Tulos 3,18 s ± 0,12 s on merkitty vihreällä palkilla." style="max-width:100%;font-size:24px">
  <line x1="261" y1="150" x2="261" y2="62" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <circle cx="196" cy="138" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="332.5" cy="138" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="143.5" cy="138" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="395.5" cy="138" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="269.5" cy="138" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="227.5" cy="138" r="7" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="58" y1="150" x2="506" y2="150" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <path d="M514,150 L502.5,155 L506,150 L502.5,145 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="70" y1="150" x2="70" y2="157" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="60" y="161.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="175" y1="150" x2="175" y2="157" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="152.5" y="161.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}1$</div></foreignObject>
  <line x1="280" y1="150" x2="280" y2="157" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="257.5" y="161.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}2$</div></foreignObject>
  <line x1="385" y1="150" x2="385" y2="157" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="362.5" y="161.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}3$</div></foreignObject>
  <line x1="490" y1="150" x2="490" y2="157" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="467.5" y="161.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3{,}4$</div></foreignObject>
  <foreignObject x="520" y="135.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="131" y="35.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\bar{t} = 3{,}18\,\text{s}$</div></foreignObject>
  <rect x="134.5" y="236" width="252" height="16" fill="#b2f2bb" stroke="#2b8a3e" stroke-width="2.5"/>
  <line x1="261" y1="230" x2="261" y2="258" stroke="#1f2933" stroke-width="1.75" stroke-linecap="butt"/>
  <foreignObject x="202.5" y="277.5" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = 3{,}18\,\text{s} \pm 0{,}12\,\text{s}$</div></foreignObject>
</svg>

## Yleinen virhekäsitys
Moni ajattelee, että tarkka laite tai paljon toistoja takaavat oikean tuloksen. Tarkkakin laite voi olla väärin säädetty. Silloin sen lukemat ovat tiiviisti ryhmässä mutta väärässä paikassa. Toistot pienentävät satunnaisvirhettä mutta eivät systemaattista virhettä. Hyvä toistettavuus ei kerro oikeellisuudesta. Toinen virhekäsitys on pitää kaikkea virhettä huolimattomuutena. Huolimattomuudesta syntyy karkea virhe. Se etsitään, ja se jätetään pois vain perustellusta ja kirjatusta syystä. Satunnaisvirhe ja systemaattinen virhe kuuluvat kuitenkin myös taitavan mittaajan tulokseen. Siksi ne arvioidaan ja ilmoitetaan. Kolmas virhekäsitys on laskea keskiarvo luvuista, jotka ovat eri yksiköissä. Tulokset pitää muuntaa ensin samaan yksikköön.

## Tiivistelmä
- Mittausvirhe on tuloksen ja oikean arvon erotus $x - x_\text{oikea}$. Jokaiseen mittaustulokseen liittyy epävarmuutta. Virhettä ei yleensä tunneta. Sen mahdollinen suuruus arvioidaan mittausepävarmuutena, ja se ilmoitetaan tuloksen mukana.
- Karkea virhe on yksittäinen erehdys, kuten väärin luettu tai kirjattu lukema. Se näkyy usein tuloksena, joka poikkeaa selvästi muista. Tulos tarkistetaan. Se jätetään pois vain, jos virheen syy löytyy, ja syy kirjataan.
- Satunnaisvirhe vaihtelee mittauksesta toiseen ja näkyy hajontana. Keskiarvossa $\bar{x}$ satunnaisvirheen vaikutus vaimenee. Yksittäisten tulosten hajonta ei kuitenkaan pienene. Tällä kurssilla hajontaa arvioidaan likimäärin vaihteluvälin puolikkaalla $\Delta x$. Se on keskiarvolle varovainen epävarmuusarvio.
- Systemaattinen virhe siirtää kaikkia tuloksia samaan suuntaan. Toistaminen ei poista sitä. Se huomataan vertailuarvolla ja korjataan. Jos virhe on kaikilla lukemilla sama, $x = x_\text{lukema} - \Delta x_\text{sys}$.
- Toistettavuus kertoo satunnaisvirheestä ja oikeellisuus systemaattisesta virheestä. Luotettavassa mittauksessa sekä toistettavuus että oikeellisuus on hyvä.
- Tulos ilmoitetaan muodossa $\bar{x} \pm \Delta x$ yksikköineen. Virhearvio pyöristetään yhteen merkitsevään numeroon (kahteen, jos ensimmäinen numero on 1). Tulos pyöristetään samaan desimaaliin.
- Kahta mittaustulosta verrataan niiden epävarmuusvälien avulla. Jos välit menevät päällekkäin, mittaukset eivät osoita eroa. Tarkistus on karkea, ei tilastollinen testi.

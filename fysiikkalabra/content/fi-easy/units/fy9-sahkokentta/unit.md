# Sähkökenttä ja kondensaattori

> **Miksi** ovenkahvasta pakkaspäivänä lyövä kipinä ei vahingoita, vaikka sen jännite on tuhansia voltteja?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: talvi-ilta eteisessä. Keskellä on puinen ulko-ovi. Ovessa on messinkinen kahva pitkässä metallilevyssä. Oikealta käsi kurottaa kohti kahvaa. Kädessä on punainen neulehiha. Sormenpään ja metallilevyn välissä välähtää pieni kirkas kipinä. Lattialla on raidallinen villamatto. Vasemmalla on ikkuna. Ikkunasta näkyy luminen yö, kuu ja kuusia. Ikkunan alla on patteri. Seinän naulakossa roikkuu villapipo." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Kaikki tunnin tehtävät alkavat samasta ajatuksesta: **varaus synnyttää ympärilleen sähkökentän, ja kenttä kohdistaa toiseen varaukseen voiman** $\overline{F} = q\overline{E}$. Kohdistaa tarkoittaa, että voima vaikuttaa varaukseen. Positiiviseen varaukseen voima osoittaa kentän suuntaan. Negatiiviseen varaukseen voima osoittaa kenttää vastaan. Kun kenttä siirtää varausta, kenttä tekee työtä. Silloin varauksen energia muuttuu. Se muuttuu samalla tavalla kuin pallon korkeusenergia painovoimakentässä. Tätä energiaa sanotaan potentiaalienergiaksi. Kondensaattori on komponentti, joka varastoi sähköenergiaa kahden metallilevyn väliseen kenttään. Levyjen välissä on eriste. Eriste on aine, joka ei johda sähköä. Samat suureet ovat tärkeitä myös puolijohdekomponenteissa ja sähköturvallisuudessa. Puolijohdekomponentti on esimerkiksi LED. Suureet ovat jännite, virta ja kenttä, jonka eriste kestää.

```pysahdy
Mihin suuntaan sähkökentän voima osoittaa elektroniin, kun kenttä osoittaa oikealle?
---
Elektronin varaus on negatiivinen. Siksi voima osoittaa kenttää vastaan, eli vasemmalle.
```

<svg data-fig="kartta" viewBox="0 0 380 1898" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä tilanne ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Kaksi varattua kappaletta: Coulombin voima on Coulombin vakio kertaa varausten tulo jaettuna etäisyyden neliöllä. Kuvassa kaksi samanmerkkistä varausta Q yksi ja Q kaksi on etäisyydellä r toisistaan ja Coulombin voimat työntävät ne erilleen. Varaus sähkökentässä: kentän voimakkuus on voima jaettuna varauksella. Kuvassa positiivinen varaus Q on sähkökentässä E ja kentän voima F osoittaa kentän suuntaan. Levyjen välillä tasainen kenttä: jännite on kentän voimakkuus kertaa etäisyys. Kuvassa on kaksi levyä, ylempi positiivinen, tasainen kenttä E osoittaa alas ja levyjen väli on d. Varaus kiihtyy jännitteessä: kentän työ varauksen ja jännitteen tulo on yhtä suuri kuin liike-energia. Kuvassa positiivinen varaus lähtee positiivisen levyn luota kohti negatiivista levyä nopeudella v, levyjen välillä on jännite U. Kondensaattorin varaus: varaus on kapasitanssi kertaa jännite. Kuvassa on kondensaattori, jonka levyillä on varaukset plus Q ja miinus Q ja jonka jännite on U. Levykondensaattorin mitat: kapasitanssi on tyhjiön permittiivisyys kertaa suhteellinen permittiivisyys kertaa pinta-ala jaettuna levyjen välimatkalla. Kuvassa on levykondensaattori, jonka levyjen pinta-ala on A, väli d ja välissä aine, jonka suhteellinen permittiivisyys on epsilon r. Kondensaattorin energia: puolet kapasitanssin ja jännitteen neliön tulosta. Kuvassa kondensaattorista, kapasitanssi C ja jännite U, vapautuu energiaa E. LED tarvitsee etuvastuksen: silmukkaan sovelletaan Kirchhoffin 2. lakia, jännitteiden summa on nolla. Kuvassa on paristo, etuvastus R ja LED sarjassa, virta I, ja LEDistä lähtee valoa." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1786" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{piirrä ensin tilanne, katso sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kaksi varattua kappaletta}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="212" y="142" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="145" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_E = kQ_1Q_2/r^2$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <circle cx="34" cy="37" r="10" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="30" y1="37" x2="38" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="34" y1="33" x2="34" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="110" cy="37" r="10" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="106" y1="37" x2="114" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="110" y1="33" x2="110" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="34" y1="37" x2="19" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M12,37 L20,33.5 L20,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="11" y="15.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_E$</div></foreignObject>
  <line x1="110" y1="37" x2="125" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M132,37 L124,40.5 L124,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="111" y="15.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="24.5" y="49.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_1$</div></foreignObject>
  <foreignObject x="100.5" y="49.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_2$</div></foreignObject>
  <line x1="44" y1="37" x2="100" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <foreignObject x="65" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{varaus sähkökentässä}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kentän voimakkuus}$</div></foreignObject>
  <rect x="252" y="364" width="110" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="256" y="367" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = F_E/Q$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="8" y1="16" x2="75" y2="16" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="16" x2="68" y2="20.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="16" x2="68" y2="11.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="8" y1="37" x2="75" y2="37" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="37" x2="68" y2="41.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="37" x2="68" y2="32.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="8" y1="58" x2="75" y2="58" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="58" x2="68" y2="62.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="58" x2="68" y2="53.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="33" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{E}$</div></foreignObject>
  <circle cx="96" cy="37" r="9" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="92" y1="37" x2="100" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="33" x2="96" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="105" y1="37" x2="127" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M134,37 L126,40.5 L126,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="111" y="17.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="89" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{levyjen välillä sama kenttä}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännite ja matka}$</div></foreignObject>
  <rect x="262" y="586" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="589" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = Ed$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <line x1="24" y1="14" x2="120" y2="14" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="24" y1="58" x2="120" y2="58" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <foreignObject x="28" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="28" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="46" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="46" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="64" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="64" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="82" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="82" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="100" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="100" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <line x1="46" y1="20" x2="46" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="46" y1="52" x2="41.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="46" y1="52" x2="50.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="20" x2="72" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="52" x2="67.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="52" x2="76.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="20" x2="98" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="52" x2="93.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="52" x2="102.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="108" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\overline{E}$</div></foreignObject>
  <line x1="14" y1="14" x2="14" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="10" y1="14" x2="18" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="10" y1="58" x2="18" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="-2" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$d$</div></foreignObject>
  </g>
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{varaus kiihtyy jännitteessä}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ ja energia}$</div></foreignObject>
  <rect x="212" y="808" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="811" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$QU = \tfrac12 mv^2$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <line x1="30" y1="8" x2="30" y2="66" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="114" y1="8" x2="114" y2="66" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <foreignObject x="18" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="118" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="18" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="118" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="18" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="118" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <circle cx="46" cy="37" r="8" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="42" y1="37" x2="50" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="46" y1="33" x2="46" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="56" y1="37" x2="87" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="88" y1="37" x2="80" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="88" y1="37" x2="80" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="92" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="65" y="53.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kondensaattorin varaus}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="262" y="1030" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1033" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = CU$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <line x1="46" y1="26" x2="98" y2="26" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="46" y1="46" x2="98" y2="46" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="72" y1="8" x2="72" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="46" x2="72" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="112" y="19.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$+Q$</div></foreignObject>
  <foreignObject x="112" y="39.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$-Q$</div></foreignObject>
  <line x1="28" y1="26" x2="28" y2="46" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="24" y1="26" x2="32" y2="26" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="24" y1="46" x2="32" y2="46" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="12" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$U$</div></foreignObject>
  </g>
  <line x1="14" y1="1327" x2="30" y2="1327" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{levykondensaattorin mitat}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="44" y="1280" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1283" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$C = \varepsilon_0\varepsilon_\text{r}A/d$</div></foreignObject>
  <rect x="40" y="1312" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1316) scale(1.6)">
  <rect x="26" y="14" width="92" height="6" rx="1" fill="#9aa5b1" stroke="#1f2933" stroke-width="1.5"/>
  <rect x="26" y="52" width="92" height="6" rx="1" fill="#9aa5b1" stroke="#1f2933" stroke-width="1.5"/>
  <rect x="26" y="20" width="92" height="32" fill="#e7f0f9"/>
  <foreignObject x="59" y="29.5" width="26" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\varepsilon_\text{r}$</div></foreignObject>
  <line x1="130" y1="20" x2="130" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="126" y1="20" x2="134" y2="20" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="126" y1="52" x2="134" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="134" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$d$</div></foreignObject>
  <foreignObject x="65" y="-1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  </g>
  <line x1="14" y1="1564" x2="30" y2="1564" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1460" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1470.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kondensaattorin energia}$</div></foreignObject>
  <line x1="40" y1="1500" x2="362" y2="1500" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1506" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{varastoitu energia}$</div></foreignObject>
  <rect x="242" y="1504" width="120" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="246" y="1507" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \tfrac12 CU^2$</div></foreignObject>
  <rect x="40" y="1534" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1538) scale(1.6)">
  <line x1="30" y1="26" x2="72" y2="26" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="30" y1="46" x2="72" y2="46" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="51" y1="8" x2="51" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="51" y1="46" x2="51" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="10" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$C$</div></foreignObject>
  <foreignObject x="80" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$U$</div></foreignObject>
  <path d="M100,43 L124,43 L124,48 L138,36 L124,24 L124,29 L100,29 Z" fill="#ffc078" stroke-linejoin="round"/>
  <foreignObject x="111" y="13.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E$</div></foreignObject>
  </g>
  <line x1="14" y1="1786" x2="30" y2="1786" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1682" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1692.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{LED tarvitsee etuvastuksen}$</div></foreignObject>
  <line x1="40" y1="1722" x2="362" y2="1722" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1728" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{silmukka}$</div></foreignObject>
  <rect x="232" y="1726" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1729" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <rect x="40" y="1756" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1760) scale(1.6)">
  <line x1="20" y1="14" x2="35" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="57" y1="14" x2="84" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="110" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="35" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="40" y="-4.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R$</div></foreignObject>
  <path d="M84,6 L84,22 L100,14 Z" fill="#ffffff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <line x1="100" y1="6" x2="100" y2="22" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="100" y1="14" x2="110" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="102" y1="26" x2="113" y2="35.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="114" y1="36" x2="105" y2="34.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="114" y1="36" x2="110.5" y2="27.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="94" y1="28" x2="105" y2="37.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="38" x2="97" y2="36.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="38" x2="102.5" y2="29.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
</svg>

Alun kipinä selittyy näillä laeilla. Kun kävelet villamatolla, kehoosi kertyy varausta. Influenssin vuoksi kahvan metallilevyn lähimpään pintaan siirtyy varaus, jonka merkki on vastakkainen. Influenssi tarkoittaa, että varattu kappale siirtää johteen varauksia, vaikka kappaleet eivät kosketa. Kipinä hyppää, kun ilmavälin kenttä on suurempi kuin ilman läpilyöntilujuus. Läpilyöntilujuus on suurin kenttä, jonka eriste, tässä ilma, kestää. Ilmalle se on noin $3\,\text{MV/m}$. Noin $3\,\text{mm}$:n kipinä kertoo siis, että jännite on noin $9\,\text{kV}$.

```pysahdy
Kuinka suuri jännite on noin $2\,\text{mm}$:n kipinän yli, kun ilman läpilyöntilujuus on $3\,\text{MV/m}$?
---
Jännite on $U = Ed \approx 3\,\text{MV/m} \cdot 2\,\text{mm} = 6\,\text{kV}$.
```

Jännite on suuri. Keho on kuitenkin pieni kondensaattori, jonka kapasitanssi on noin $100\,\text{pF}$. Kapasitanssi kertoo, kuinka suuri varaus siirtyy kondensaattorille yhtä volttia kohti. Siksi varausta on vain noin $0{,}9\,\mu\text{C}$ ja energiaa noin $4\,\text{mJ}$. Purkaus kestää noin mikrosekunnin. Vaarallinen virta on noin $50\,\text{mA}$ sekunnin ajan. Se kuljettaisi kehon läpi $0{,}05\,\text{C}$. Se on yli $50\,000$ kertaa enemmän varausta.

<svg data-fig="kipina" viewBox="0 0 600 540" role="img" aria-label="Kaavakuva, ei mittakaavassa. Vasemmalla on sormenpää. Sen pinnalla on negatiivisia varauksia. Oikealla on oven kahvan metallilevy. Influenssin vuoksi levyn siihen pintaan, joka on sormen puolella, on siirtynyt positiivisia varauksia. Sormen ja levyn välissä on noin 3 millimetrin ilmaväli. Sen poikki kulkee vihreitä kenttäviivoja levystä sormeen ja kirkas sinivalkoinen kipinä. Kenttä on noin 3 MV/m. Se on ilman läpilyöntilujuus. Alla on laskelma: jännite U = E kertaa d on noin 9 kV. Keho on kondensaattori, jonka kapasitanssi on noin 100 pF. Siksi varaus Q = C U on noin 0,9 mikrocoulombia ja energia W = puoli C U toiseen noin 4 millijoulea." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-kipina.webp" x="0" y="0" width="600" height="541.2" preserveAspectRatio="none"/>
  <foreignObject x="322" y="29" width="40" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#2b8a3e">$\overline{E}$</div></foreignObject>
  <foreignObject x="261" y="261" width="160" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$d \approx 3\,\text{mm}$</div></foreignObject>
  <foreignObject x="69.5" y="223" width="81" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{sormi}$</div></foreignObject>
  <foreignObject x="464.5" y="253" width="81" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{kahva}$</div></foreignObject>
  <foreignObject x="14" y="319.5" width="379" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:34px">$U = Ed \approx 3\,\text{MV/m} \cdot 3\,\text{mm} \approx 9\,\text{kV}$</div></foreignObject>
  <foreignObject x="14" y="381.5" width="397" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:34px">$Q = CU \approx 100\,\text{pF} \cdot 9\,\text{kV} \approx 0{,}9\,\mu\text{C}$</div></foreignObject>
  <foreignObject x="14" y="443" width="238" height="82" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:34px">$W = \dfrac12 CU^2 \approx 4\,\text{mJ}$</div></foreignObject>
</svg>

## Kaava: Sähkökenttä ja kondensaattori

### Varaus, voima ja kenttä

```kaavat
Q = ne
Coulombin voiman suuruus :: F_E = k\,\frac{Q_1 Q_2}{r^2}
sähkökentän voimakkuus :: E = \frac{F_E}{Q}
jännite homogeenisessa sähkökentässä :: U = Ed
```

Kaavoissa on nämä symbolit:

- $n$ on alkeisvarausten lukumäärä ja $e = 1{,}602 \cdot 10^{-19}\,\text{C}$ on alkeisvaraus.
- $F_E$ on sähköisen voiman suuruus ($\text{N}$).
- $Q_1$ ja $Q_2$ ovat varausten suuruudet ($\text{C}$) ja $r$ on niiden etäisyys ($\text{m}$).
- $k = 8{,}988 \cdot 10^{9}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{C}^2}$.
- $E$ on sähkökentän voimakkuus ($\text{N/C} = \text{V/m}$) varauksen $Q$ kohdalla.
- $U$ on levyjen välinen jännite ($\text{V}$) ja $d$ on levyjen etäisyys ($\text{m}$).

Muista: positiiviseen varaukseen kohdistuva voima on kentän suuntainen. Negatiiviseen varaukseen kohdistuva voima on vastakkaissuuntainen. Vektoreina $\overline{F}_E = Q\overline{E}$.

Muista: varaus säilyy eli sen kokonaismäärä ei muutu.

Muista: Coulombin laki pätee pistevarauksille ja palloille, joissa varaus on jakautunut tasaisesti.

Muista: kun varauksia on monta, niiden voimat lasketaan yhteen vektoreina.

Muista: yhteys $U = Ed$ pätee vain laajojen yhdensuuntaisten levyjen välissä. Siellä kenttä on homogeeninen eli samanlainen joka kohdassa.

<svg data-fig="levyt" viewBox="0 0 600 440" role="img" aria-label="Kaavakuva: kaksi vaakasuoraa levyä. Ylempi levy on positiivinen, ja sen potentiaali on 200 V. Alempi levy on negatiivinen, ja se on nollakohta 0 V. Levyjen välissä on viisi vihreää pystysuoraa kenttäviivaa. Ne osoittavat alas. Kenttä on homogeeninen. Harmaat katkoviivat ovat tasapotentiaalipintoja 150 V, 100 V ja 50 V. Vasemmalla on protoni. Sen punainen voimanuoli osoittaa alas kentän suuntaan. Oikealla on elektroni. Sen punainen voimanuoli osoittaa ylös kenttää vastaan, kohti suurempaa potentiaalia." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-levyt.webp" x="0" y="0" width="600" height="447.5" preserveAspectRatio="none"/>
  <foreignObject x="34" y="124.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px;color:#6b7480">$150\,\text{V}$</div></foreignObject>
  <foreignObject x="34" y="194.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px;color:#6b7480">$100\,\text{V}$</div></foreignObject>
  <foreignObject x="48" y="264.5" width="62" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px;color:#6b7480">$50\,\text{V}$</div></foreignObject>
  <foreignObject x="34" y="45.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$200\,\text{V}$</div></foreignObject>
  <foreignObject x="61" y="343.5" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$0\,\text{V}$</div></foreignObject>
  <foreignObject x="524" y="285.5" width="40" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#2b8a3e">$\overline{E}$</div></foreignObject>
  <foreignObject x="230" y="245.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{F} = e\overline{E}$</span></div></foreignObject>
  <foreignObject x="486" y="157.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{F} = -e\overline{E}$</span></div></foreignObject>
  <foreignObject x="164.5" y="391.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{protoni}$</div></foreignObject>
  <foreignObject x="408" y="391.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{elektroni}$</div></foreignObject>
</svg>

### Potentiaali ja energia

```kaavat
sähkökentän potentiaali :: V = \frac{E_\text{p}}{Q}
sähkökentän tekemä työ :: W = QU
```

missä $V$ on kohdan potentiaali ($\text{V}$) valittuun nollakohtaan nähden ja $E_\text{p}$ varauksen $Q$ sähköinen potentiaalienergia ($\text{J}$). $W$ on kentän tekemä työ ($\text{J}$), kun varaus $Q$ siirtyy pisteestä A pisteeseen B, ja $U = U_{AB} = V_A - V_B$ on pisteiden välinen jännite. Työ ei riipu reitistä. Kenttä osoittaa suuremmasta potentiaalista pienempään. Levosta lähtevä varaus liikkuu siihen suuntaan, jossa sen potentiaalienergia pienenee. Energian yksikkö on myös $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.

Hiukkasen massa on $m$ ($\text{kg}$) ja varaus $Q$. Hiukkanen lähtee levosta ja kiihtyy sähkökentässä jännitteen $U$ läpi. Silloin kentän tekemä työ muuttuu hiukkasen liike-energiaksi. Hiukkasen vauhti lopussa on $v$ ($\text{m/s}$).

```johda
Hiukkanen lähtee levosta ja kiihtyy sähkökentässä kahden pisteen välillä. Pisteiden välinen jännite on $U$. Hiukkasen massa on $m$ ja varaus $Q$, ja vain sähköinen voima tekee työtä. Johda yhtälö hiukkasen loppuvauhdille $v$.
---
Käytetään mekaniikan energiaperiaatetta. Sen mukaan hiukkaseen tehty työ muuttaa hiukkasen liike-energiaa. Vain sähköinen voima tekee työtä. Hiukkanen lähtee levosta, joten sen liike-energia on alussa nolla:

$$W = E_\text{k} - 0 = \tfrac12 mv^2$$

Sähkökentän tekemä työ on $W = QU$. Levosta lähtevä varaus liikkuu aina siihen suuntaan, jossa kenttä tekee positiivista työtä. Siksi työn suuruus on $\lvert Q \rvert U$, kun $U$ on jännitteen suuruus:

$$\tfrac12 mv^2 = \lvert Q \rvert U$$

Ratkaistaan vauhti:

$$v = \sqrt{\frac{2\lvert Q \rvert U}{m}}$$

Esimerkiksi alkeisvaraus saa jännitteen $1\,\text{V}$ läpi liike-energian $1\,\text{eV}$.
```

### Kondensaattori

```kaavat
kondensaattorilaki :: Q = CU
levykondensaattorin kapasitanssi :: C = \varepsilon_0\varepsilon_\text{r}\,\frac{A}{d}
kondensaattorin energia :: W = \tfrac12 CU^2
```

missä $C$ on kapasitanssi ($\text{F}$), $A$ levyn pinta-ala ($\text{m}^2$), $\varepsilon_0 = 8{,}854 \cdot 10^{-12}\,\text{F/m}$, $\varepsilon_\text{r}$ eristeen suhteellinen permittiivisyys (luku, joka kertoo, kuinka paljon eriste kasvattaa kapasitanssia tyhjiöön verrattuna), $W$ kondensaattoriin varastoitunut energia ($\text{J}$), myös $W = \tfrac12 QU$. Levykondensaattorin kaava pätee, kun $d$ on pieni levyjen kokoon verrattuna ja eriste täyttää koko välin. Kun kondensaattori on kytketty lähteeseen, sen jännite pysyy samana. Kun kondensaattori on irrotettu lähteestä, sen varaus pysyy samana.

```pysahdy
Mitä tapahtuu levykondensaattorin kapasitanssille, kun levyjen väli kaksinkertaistetaan ja muu pysyy samana?
---
Kaavassa $C = \varepsilon_0\varepsilon_\text{r}A/d$ etäisyys $d$ on jakajana. Kun $d$ kaksinkertaistuu, kapasitanssi puolittuu.
```

Eristeen läpilyöntilujuus $E_\text{max}$ ($\text{V/m}$) on suurin sähkökentän voimakkuus, jonka eriste kestää. Jos kenttä on suurempi, eriste alkaa johtaa. Silloin levyjen välillä tapahtuu läpilyönti. Siksi kondensaattorin jännitteellä on suurin arvo $U_\text{max}$ ($\text{V}$).

```johda
Levykondensaattorin levyjen etäisyys on $d$. Levyjen välissä on eriste, jonka läpilyöntilujuus on $E_\text{max}$. Johda suurin jännite $U_\text{max}$, jonka kondensaattori kestää.
---
Levyjen välissä kenttä on homogeeninen. Siksi jännite homogeenisessa sähkökentässä on

$$U = Ed$$

Kun jännite kasvaa, kenttä kasvaa samassa suhteessa. Läpilyönti tapahtuu, kun kenttä on yhtä suuri kuin läpilyöntilujuus eli $E = E_\text{max}$:

$$U_\text{max} = E_\text{max}d$$

Samalla tavalla saadaan alun kipinän jännite. Ilmavälin $d$ yli voi olla enintään jännite, jolla kenttä on yhtä suuri kuin ilman läpilyöntilujuus.
```

### Komponentit ja turvallisuus

```kaavat
+ \eta = \frac{P}{GA}
jännitehäviö johtimessa :: U = RI
```

missä $\eta$ on aurinkokennon hyötysuhde ja $P$ on kennon sähköteho maksimitehopisteessä ($\text{W}$), eli kohdassa, jossa kenno antaa suurimman tehon. $G$ on kennoon tulevan valon voimakkuus ($\text{W/m}^2$) eli valon teho pinta-alaa kohti. $A$ on kennon pinta-ala ($\text{m}^2$). Hyötysuhteen yhtälö pätee, kun valo tulee kohtisuoraan kennoon. Hyötysuhde kertoo, kuinka suuri osa valon tehosta muuttuu sähköksi. Yhtälö on lisätietoa. Sitä ei ole MAFY-taulukoissa. Kokeessa yhtälö annetaan tehtävässä, jos sitä tarvitaan.

Jännitehäviön yhtälössä $U$ on jännite ($\text{V}$), $R$ resistanssi ($\Omega$) ja $I$ virta ($\text{A}$). Yhtälöstä saadaan kehon läpi kulkeva virta $I = \tfrac{U}{R}$. Siinä $U$ on kosketusjännite eli jännite, joka joutuu kehon yli, ja $R$ koko virtatien resistanssi. Diodi johtaa vain päästösuuntaan, kun sen jännite on suurempi kuin kynnysjännite eli pienin jännite, jolla diodi alkaa johtaa. Sulake suojaa johtoa, ja vikavirtasuoja suojaa ihmistä.

LED kytketään jännitelähteeseen $U$ ($\text{V}$) sarjaan etuvastuksen $R$ ($\Omega$) kanssa. Etuvastus rajoittaa virran $I$ ($\text{A}$) sopivaksi. Kun LED johtaa, sen jännite $U_\text{D}$ ($\text{V}$) pysyy lähes samana. Jännite ei juuri riipu virrasta.

<svg data-fig="etuvastus" viewBox="0 0 600 300" role="img" aria-label="Kytkentäkaavio, ei lukuarvoja. Vasemmalla on jännitelähde. Sen jännite on U, ja sen plusnapa on ylhäällä. Ylempään johtimeen on kytketty etuvastus R. Oikealla on LED päästösuuntaan. Sen kolmio osoittaa alaspäin, plusnavan puolelta miinusnavan puolelle. LEDistä lähtee kaksi pientä valon nuolta. LEDin jännite on U D. Violetti virta I kulkee plusnavasta vastuksen ja LEDin kautta takaisin miinusnapaan." style="max-width:100%;font-size:24px">
  <polyline points="140,152 140,70 250,70" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="330,70 440,70 440,142" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="440,176 440,250 140,250 140,168" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="114" y1="152" x2="166" y2="152" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="127" y1="168" x2="153" y2="168" stroke="#1f2933" stroke-width="7" stroke-linecap="butt"/>
  <foreignObject x="174" y="123" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$+$</div></foreignObject>
  <foreignObject x="86" y="145.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$U$</div></foreignObject>
  <rect x="250" y="58" width="80" height="24" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="280" y="19.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R$</div></foreignObject>
  <path d="M422,142 L458,142 L440,174 Z" fill="#ffffff" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <line x1="420" y1="176" x2="460" y2="176" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="464" y1="156" x2="483.5" y2="136.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M490,130 L486,140.5 L479.5,134 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="468" y1="170" x2="487.5" y2="150.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M494,144 L490,154.5 L483.5,148 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="502" y="170" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{LED}$</div></foreignObject>
  <line x1="400" y1="186" x2="400" y2="143" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M400,132 L405.5,144 L394.5,144 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="355" y="145.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$U_\text{D}$</div></foreignObject>
  <path d="M225,70 L205,62 L205,78 Z" fill="#7048e8" stroke-linejoin="round"/>
  <path d="M280,250 L300,242 L300,258 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="205" y="29.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
</svg>

```johda
LED ja etuvastus on kytketty sarjaan jännitelähteeseen, jonka jännite on $U$. LEDin jännite on $U_\text{D}$. Piirissä halutaan kulkevan virta $I$. Johda etuvastuksen resistanssi $R$.
---
Kierretään piiri kerran virran suuntaan. Käytetään Kirchhoffin 2. lakia. Lähteessä potentiaali nousee jännitteen $U$ verran. Vastuksessa potentiaali laskee jännitehäviön $RI$ verran (jännitehäviö johtimessa). LEDissä potentiaali laskee jännitteen $U_\text{D}$ verran:

$$U - RI - U_\text{D} = 0$$

Ratkaistaan resistanssi:

$$R = \frac{U - U_\text{D}}{I}$$

Vastuksen yli on siis vain se osa lähteen jännitteestä, joka ei jää LEDin yli. Tässä oletetaan, että lähteen sisäinen resistanssi on pieni.
```

## Yleisiä virheitä {Virheet}

Nämä virheet tulevat vastaan usein. Jokaisen perässä on oikea tapa.

- **Virhe: kenttä ja voima ovat aina samaan suuntaan.** Oikein on, että negatiiviseen varaukseen, esimerkiksi elektroniin, voima osoittaa kenttää vastaan.
- **Virhe: etäisyys laskettiin ilman neliötä.** Oikein on, että kun etäisyys on kaksinkertainen, Coulombin laki antaa neljäsosan voimasta.
- **Virhe: kenttä kasvaa, kun levyä lähestytään.** Oikein on, että levyjen välissä kenttä on homogeeninen. Siksi voima on sama kaikkialla.
- **Virhe: kondensaattorin energia on $QU$.** Oikein on, että kondensaattoriin varastoituu $\tfrac12 QU$. Toinen puoli muuttuu latauksessa johtimien sisäenergiaksi.
- **Virhe: kun irrotettuun kondensaattoriin työnnetään eriste, jännite ja energia kasvavat.** Oikein on, että varaus pysyy samana. Siksi jännite ja energia pienenevät, eivät kasva.
- **Virhe: etuvastuksen yli on koko lähteen jännite.** Oikein on, että vastuksen yli on vain $U - U_\text{D}$.
- **Virhe: suuri jännite on aina vaarallinen.** Oikein on, että vaara syntyy virrasta, joka kulkee kehon kautta. Virran ajaa eli aiheuttaa kahden kohdan välinen jännite.

## Kertaa tarvittaessa {Kertaa}

- Varaus ja Coulombin laki: [*Sähkövaraus ja Coulombin laki*](fy6-10.html). Kenttä ja levyt: [*Homogeeninen sähkökenttä*](fy6-11.html).
- Potentiaali, työ ja elektronivoltti: [*Potentiaalienergia ja potentiaali sähkökentässä*](fy6-12.html). Kapasitanssi ja energia: [*Kondensaattori ja sen energia*](fy6-13.html).
- Diodi, LED ja aurinkokenno: [*Puolijohteet, diodi, LED ja aurinkokenno*](fy6-14.html).
- Sulake, maadoitus ja vikavirtasuoja: [*Sähköturvallisuus kotona ja työssä*](fy6-15.html). Lataus ja kolmivaihesähkö: [*Soveltava luku: sähköauto ja kodin sähköjärjestelmä*](fy6-16.html).

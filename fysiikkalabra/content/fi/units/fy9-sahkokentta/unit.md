# Sähkökenttä ja kondensaattori

> **Miksi** ovenkahvasta pakkaspäivänä lyövä kipinä ei vahingoita, vaikka sen jännite on tuhansia voltteja?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: talvi-ilta eteisessä. Keskellä on puinen ulko-ovi, jossa on messinkinen kahva pitkässä metallilevyssä. Oikealta kurottaa käsi punaisessa neulehihassa kohti kahvaa, ja sormenpään ja metallilevyn välissä välähtää pieni kirkas kipinä. Lattialla on raidallinen villamatto. Vasemmalla on ikkuna, josta näkyy luminen yö, kuu ja kuusia, ja ikkunan alla patteri. Seinän naulakossa roikkuu villapipo." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Tunnin tehtävät alkavat samasta ajatuksesta: **varaus synnyttää ympärilleen sähkökentän, ja kenttä kohdistaa toiseen varaukseen voiman** $\overline{F} = q\overline{E}$. Positiiviseen varaukseen kohdistuva voima osoittaa kentän suuntaan ja negatiiviseen kohdistuva kenttää vastaan. Kun kenttä siirtää varausta, se tekee työtä, ja varauksen potentiaalienergia muuttuu kuten pallon korkeusenergia painovoimakentässä. Kondensaattori varastoi energiaa levyjensä väliseen kenttään. Puolijohdekomponentit ja sähköturvallisuus palaavat samoihin suureisiin: jännite, virta ja eristeen kestämä kenttä.

```pysahdy
Mihin suuntaan elektroniin kohdistuva sähköinen voima osoittaa, kun kenttä osoittaa oikealle?
---
Elektronin varaus on negatiivinen, joten voima osoittaa kenttää vastaan eli vasemmalle.
```

<svg data-fig="kartta" viewBox="0 0 344 698" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä tilanne ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on tilannekuva. Kaksi varattua kappaletta: Coulombin voima on Coulombin vakio kertaa varausten tulo jaettuna etäisyyden neliöllä. Kuvassa kaksi samanmerkkistä varausta Q yksi ja Q kaksi on etäisyydellä r toisistaan ja Coulombin voimat työntävät ne erilleen. Varaus sähkökentässä: kentän voimakkuus on voima jaettuna varauksella. Kuvassa positiivinen varaus Q on sähkökentässä E ja kentän voima F osoittaa kentän suuntaan. Levyjen välillä tasainen kenttä: jännite on kentän voimakkuus kertaa etäisyys. Kuvassa on kaksi levyä, ylempi positiivinen, tasainen kenttä E osoittaa alas ja levyjen väli on d. Varaus kiihtyy jännitteessä: kentän työ varauksen ja jännitteen tulo on yhtä suuri kuin liike-energia. Kuvassa positiivinen varaus lähtee positiivisen levyn luota kohti negatiivista levyä nopeudella v, levyjen välillä on jännite U. Kondensaattorin varaus: varaus on kapasitanssi kertaa jännite. Kuvassa on kondensaattori, jonka levyillä on varaukset plus Q ja miinus Q ja jonka jännite on U. Levykondensaattorin mitat: kapasitanssi on tyhjiön permittiivisyys kertaa suhteellinen permittiivisyys kertaa pinta-ala jaettuna levyjen välimatkalla. Kuvassa on levykondensaattori, jonka levyjen pinta-ala on A, väli d ja välissä aine, jonka suhteellinen permittiivisyys on epsilon r. Kondensaattorin energia: puolet kapasitanssin ja jännitteen neliön tulosta. Kuvassa kondensaattorista, kapasitanssi C ja jännite U, vapautuu energiaa W. LED tarvitsee etuvastuksen: silmukkaan sovelletaan Kirchhoffin 2. lakia, jännitteiden summa on nolla. Kuvassa on paristo, etuvastus R ja LED sarjassa, virta I, ja LEDistä lähtee valoa." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27.5" width="336" height="19" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:16px;color:#6b7480">$\text{piirrä tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <circle cx="19" cy="30" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15.5,30 h7 M19,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="45" cy="30" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M41.5,30 h7 M45,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27,30 H37" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="28" y="13" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <path d="M11,30 L1,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.8,32.6 L1,30 L5.8,27.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,30 L63,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,27.4 L63,30 L58.2,32.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="6" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="46" y="6" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="10" y="41" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <foreignObject x="36" y="41" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi varattua kappaletta}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="87" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="88.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_E = kQ_1Q_2/r^2$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,134)">
  <path d="M1,22 L63,22" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,19.8 L63,22 L59.1,24.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,42 L63,42" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,39.8 L63,42 L59.1,44.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,60 L63,60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,57.8 L63,60 L59.1,62.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{E}$</div></foreignObject>
  <rect x="12" y="33" width="18" height="18" rx="9" fill="#ffffff"/>
  <circle cx="21" cy="42" r="7.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M17.5,42 h7 M21,38.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M29,42 L49,42" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M44.2,39.4 L49,42 L44.2,44.6" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="24" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="16" y="20" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="128" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varaus sähkökentässä}$</div></foreignObject>
  <foreignObject x="78" y="153" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kentän voimakkuus}$</div></foreignObject>
  <rect x="78" y="178" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="179.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = F_E/Q$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,218)">
  <path d="M4,14 H42 M4,50 H42" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,6 h6 M10,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,6 h6 M23,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33,6 h6 M36,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,19 L10,45" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M12.6,40.2 L10,45 L7.4,40.2" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,19 L20,45" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M22.6,40.2 L20,45 L17.4,40.2" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{E}$</div></foreignObject>
  <path d="M49,14 V50 M46,14 h6 M46,50 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="54.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="212" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{levyjen välillä tasainen kenttä}$</div></foreignObject>
  <foreignObject x="78" y="237" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännite ja matka}$</div></foreignObject>
  <rect x="78" y="262" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="263.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = Ed$</div></foreignObject>
  <path d="M4,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,304)">
  <path d="M13,6 V46 M51,6 V46" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,12 h6 M5,9 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,26 h6 M5,23 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,40 h6 M5,37 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,12 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,26 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,40 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="30" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18.5,30 h7 M22,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,30 L46,30" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,27.4 L46,30 L41.2,32.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="9" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M13,49 V56 H25 M39,56 H51 V49" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="49" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  </g>
  <foreignObject x="78" y="296" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varaus kiihtyy jännitteessä}$</div></foreignObject>
  <foreignObject x="78" y="321" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ ja energia}$</div></foreignObject>
  <rect x="78" y="346" width="150" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="349" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$QU = \tfrac12 mv^2$</div></foreignObject>
  <path d="M4,379.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,384)">
  <path d="M20,24 H44 M20,40 H44" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,8 V24 M32,40 V56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$+Q$</div></foreignObject>
  <foreignObject x="45" y="38" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$-Q$</div></foreignObject>
  <path d="M13,24 V40 M10,24 h6 M10,40 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  </g>
  <foreignObject x="78" y="392" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kondensaattorin varaus}$</div></foreignObject>
  <foreignObject x="78" y="417" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="229" y="415" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="416.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = CU$</div></foreignObject>
  <path d="M4,451.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,462)">
  <rect x="6" y="23" width="38" height="22" fill="#dfe6d5"/>
  <rect x="6" y="17" width="38" height="6" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="45" width="38" height="6" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="27" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon_\text{r}$</div></foreignObject>
  <foreignObject x="20" y="1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M50,23 V45 M47,23 h6 M47,45 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="53.5" y="27" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="456" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{levykondensaattorin mitat}$</div></foreignObject>
  <foreignObject x="78" y="481" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="78" y="506" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="507.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$C = \varepsilon_0\varepsilon_\text{r}A/d$</div></foreignObject>
  <path d="M4,535.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,548)">
  <path d="M10,24 H34 M10,40 H34" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,8 V24 M22,40 V56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$C$</div></foreignObject>
  <foreignObject x="35" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M49,32 L63,32" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M56.9,28.6 L63,32 L56.9,35.4" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="12" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="78" y="540" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kondensaattorin energia}$</div></foreignObject>
  <foreignObject x="78" y="565" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{varastoitu energia}$</div></foreignObject>
  <rect x="78" y="590" width="120" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="593" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = \tfrac12 CU^2$</div></foreignObject>
  <path d="M4,623.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,628)">
  <path d="M8,24 V16 H14 M30,16 H38 M50,16 H56 V54 H8 V32" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,24 H14" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4.5,32 H11.5" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="-2" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M38,9 V23 L49,16 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M50,9 V23" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M40,27 L34,37" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M37.9,34.7 L34,37 L34.2,32.5" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M49,28 L43,38" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M46.9,35.7 L43,38 L43.2,33.5" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,27 L56,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,41.2 L56,46 L53.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="30" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="636" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{LED tarvitsee etuvastuksen}$</div></foreignObject>
  <foreignObject x="78" y="661" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{silmukka}$</div></foreignObject>
  <rect x="191" y="659" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="660.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,695.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 376" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä tilanne ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on tilannekuva. Kaksi varattua kappaletta: Coulombin voima on Coulombin vakio kertaa varausten tulo jaettuna etäisyyden neliöllä. Kuvassa kaksi samanmerkkistä varausta Q yksi ja Q kaksi on etäisyydellä r toisistaan ja Coulombin voimat työntävät ne erilleen. Varaus sähkökentässä: kentän voimakkuus on voima jaettuna varauksella. Kuvassa positiivinen varaus Q on sähkökentässä E ja kentän voima F osoittaa kentän suuntaan. Levyjen välillä tasainen kenttä: jännite on kentän voimakkuus kertaa etäisyys. Kuvassa on kaksi levyä, ylempi positiivinen, tasainen kenttä E osoittaa alas ja levyjen väli on d. Varaus kiihtyy jännitteessä: kentän työ varauksen ja jännitteen tulo on yhtä suuri kuin liike-energia. Kuvassa positiivinen varaus lähtee positiivisen levyn luota kohti negatiivista levyä nopeudella v, levyjen välillä on jännite U. Kondensaattorin varaus: varaus on kapasitanssi kertaa jännite. Kuvassa on kondensaattori, jonka levyillä on varaukset plus Q ja miinus Q ja jonka jännite on U. Levykondensaattorin mitat: kapasitanssi on tyhjiön permittiivisyys kertaa suhteellinen permittiivisyys kertaa pinta-ala jaettuna levyjen välimatkalla. Kuvassa on levykondensaattori, jonka levyjen pinta-ala on A, väli d ja välissä aine, jonka suhteellinen permittiivisyys on epsilon r. Kondensaattorin energia: puolet kapasitanssin ja jännitteen neliön tulosta. Kuvassa kondensaattorista, kapasitanssi C ja jännite U, vapautuu energiaa W. LED tarvitsee etuvastuksen: silmukkaan sovelletaan Kirchhoffin 2. lakia, jännitteiden summa on nolla. Kuvassa on paristo, etuvastus R ja LED sarjassa, virta I, ja LEDistä lähtee valoa." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4.5" width="465" height="19" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:16px;color:#6b7480">$\text{piirrä tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <circle cx="19" cy="30" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15.5,30 h7 M19,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="45" cy="30" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M41.5,30 h7 M45,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27,30 H37" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="28" y="13" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <path d="M11,30 L1,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.8,32.6 L1,30 L5.8,27.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,30 L63,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,27.4 L63,30 L58.2,32.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="6" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="46" y="6" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="10" y="41" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <foreignObject x="36" y="41" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi varattua kappaletta}$</div></foreignObject>
  <foreignObject x="78" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="71" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="72.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_E = kQ_1Q_2/r^2$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M1,22 L63,22" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,19.8 L63,22 L59.1,24.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,42 L63,42" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,39.8 L63,42 L59.1,44.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,60 L63,60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,57.8 L63,60 L59.1,62.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{E}$</div></foreignObject>
  <rect x="12" y="33" width="18" height="18" rx="9" fill="#ffffff"/>
  <circle cx="21" cy="42" r="7.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M17.5,42 h7 M21,38.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M29,42 L49,42" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M44.2,39.4 L49,42 L44.2,44.6" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="24" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="16" y="20" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varaus sähkökentässä}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kentän voimakkuus}$</div></foreignObject>
  <rect x="436" y="84" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = F_E/Q$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,126)">
  <path d="M4,14 H42 M4,50 H42" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,6 h6 M10,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,6 h6 M23,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33,6 h6 M36,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,19 L10,45" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M12.6,40.2 L10,45 L7.4,40.2" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,19 L20,45" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M22.6,40.2 L20,45 L17.4,40.2" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{E}$</div></foreignObject>
  <path d="M49,14 V50 M46,14 h6 M46,50 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="54.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{levyjen välillä tasainen kenttä}$</div></foreignObject>
  <foreignObject x="78" y="145" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännite ja matka}$</div></foreignObject>
  <rect x="78" y="170" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = Ed$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,126)">
  <path d="M13,6 V46 M51,6 V46" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,12 h6 M5,9 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,26 h6 M5,23 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,40 h6 M5,37 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,12 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,26 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,40 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="30" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18.5,30 h7 M22,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,30 L46,30" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,27.4 L46,30 L41.2,32.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="9" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M13,49 V56 H25 M39,56 H51 V49" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="49" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varaus kiihtyy jännitteessä}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ ja energia}$</div></foreignObject>
  <rect x="436" y="168" width="150" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$QU = \tfrac12 mv^2$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M20,24 H44 M20,40 H44" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,8 V24 M32,40 V56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$+Q$</div></foreignObject>
  <foreignObject x="45" y="38" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$-Q$</div></foreignObject>
  <path d="M13,24 V40 M10,24 h6 M10,40 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  </g>
  <foreignObject x="78" y="220" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kondensaattorin varaus}$</div></foreignObject>
  <foreignObject x="78" y="245" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="229" y="243" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="244.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = CU$</div></foreignObject>
  <path d="M4,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,212)">
  <rect x="6" y="23" width="38" height="22" fill="#dfe6d5"/>
  <rect x="6" y="17" width="38" height="6" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="45" width="38" height="6" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="27" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon_\text{r}$</div></foreignObject>
  <foreignObject x="20" y="1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M50,23 V45 M47,23 h6 M47,45 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="53.5" y="27" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="436" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{levykondensaattorin mitat}$</div></foreignObject>
  <foreignObject x="436" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="436" y="256" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="257.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$C = \varepsilon_0\varepsilon_\text{r}A/d$</div></foreignObject>
  <path d="M362,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,298)">
  <path d="M10,24 H34 M10,40 H34" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,8 V24 M22,40 V56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$C$</div></foreignObject>
  <foreignObject x="35" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M49,32 L63,32" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M56.9,28.6 L63,32 L56.9,35.4" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="12" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="78" y="290" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kondensaattorin energia}$</div></foreignObject>
  <foreignObject x="78" y="315" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{varastoitu energia}$</div></foreignObject>
  <rect x="78" y="340" width="120" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="343" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = \tfrac12 CU^2$</div></foreignObject>
  <path d="M4,373.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,298)">
  <path d="M8,24 V16 H14 M30,16 H38 M50,16 H56 V54 H8 V32" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,24 H14" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4.5,32 H11.5" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="-2" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M38,9 V23 L49,16 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M50,9 V23" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M40,27 L34,37" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M37.9,34.7 L34,37 L34.2,32.5" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M49,28 L43,38" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M46.9,35.7 L43,38 L43.2,33.5" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,27 L56,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,41.2 L56,46 L53.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="30" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="306" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{LED tarvitsee etuvastuksen}$</div></foreignObject>
  <foreignObject x="436" y="331" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{silmukka}$</div></foreignObject>
  <rect x="549" y="329" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="553" y="330.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M362,373.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 292" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä tilanne ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on tilannekuva. Kaksi varattua kappaletta: Coulombin voima on Coulombin vakio kertaa varausten tulo jaettuna etäisyyden neliöllä. Kuvassa kaksi samanmerkkistä varausta Q yksi ja Q kaksi on etäisyydellä r toisistaan ja Coulombin voimat työntävät ne erilleen. Varaus sähkökentässä: kentän voimakkuus on voima jaettuna varauksella. Kuvassa positiivinen varaus Q on sähkökentässä E ja kentän voima F osoittaa kentän suuntaan. Levyjen välillä tasainen kenttä: jännite on kentän voimakkuus kertaa etäisyys. Kuvassa on kaksi levyä, ylempi positiivinen, tasainen kenttä E osoittaa alas ja levyjen väli on d. Varaus kiihtyy jännitteessä: kentän työ varauksen ja jännitteen tulo on yhtä suuri kuin liike-energia. Kuvassa positiivinen varaus lähtee positiivisen levyn luota kohti negatiivista levyä nopeudella v, levyjen välillä on jännite U. Kondensaattorin varaus: varaus on kapasitanssi kertaa jännite. Kuvassa on kondensaattori, jonka levyillä on varaukset plus Q ja miinus Q ja jonka jännite on U. Levykondensaattorin mitat: kapasitanssi on tyhjiön permittiivisyys kertaa suhteellinen permittiivisyys kertaa pinta-ala jaettuna levyjen välimatkalla. Kuvassa on levykondensaattori, jonka levyjen pinta-ala on A, väli d ja välissä aine, jonka suhteellinen permittiivisyys on epsilon r. Kondensaattorin energia: puolet kapasitanssin ja jännitteen neliön tulosta. Kuvassa kondensaattorista, kapasitanssi C ja jännite U, vapautuu energiaa W. LED tarvitsee etuvastuksen: silmukkaan sovelletaan Kirchhoffin 2. lakia, jännitteiden summa on nolla. Kuvassa on paristo, etuvastus R ja LED sarjassa, virta I, ja LEDistä lähtee valoa." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4.5" width="823" height="19" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:16px;color:#6b7480">$\text{piirrä tilanne ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <circle cx="19" cy="30" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15.5,30 h7 M19,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="45" cy="30" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M41.5,30 h7 M45,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27,30 H37" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="28" y="13" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <path d="M11,30 L1,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.8,32.6 L1,30 L5.8,27.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,30 L63,30" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,27.4 L63,30 L58.2,32.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="6" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="46" y="6" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="10" y="41" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <foreignObject x="36" y="41" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kaksi varattua kappaletta}$</div></foreignObject>
  <foreignObject x="78" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="162" y="71" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="72.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_E = kQ_1Q_2/r^2$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M1,22 L63,22" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,19.8 L63,22 L59.1,24.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,42 L63,42" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,39.8 L63,42 L59.1,44.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,60 L63,60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M59.1,57.8 L63,60 L59.1,62.2" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{E}$</div></foreignObject>
  <rect x="12" y="33" width="18" height="18" rx="9" fill="#ffffff"/>
  <circle cx="21" cy="42" r="7.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M17.5,42 h7 M21,38.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M29,42 L49,42" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M44.2,39.4 L49,42 L44.2,44.6" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="24" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="16" y="20" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varaus sähkökentässä}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kentän voimakkuus}$</div></foreignObject>
  <rect x="436" y="84" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = F_E/Q$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M4,14 H42 M4,50 H42" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,6 h6 M10,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,6 h6 M23,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33,6 h6 M36,3 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,19 L10,45" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M12.6,40.2 L10,45 L7.4,40.2" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M20,19 L20,45" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M22.6,40.2 L20,45 L17.4,40.2" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{E}$</div></foreignObject>
  <path d="M49,14 V50 M46,14 h6 M46,50 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="54.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{levyjen välillä tasainen kenttä}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännite ja matka}$</div></foreignObject>
  <rect x="794" y="84" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="85.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = Ed$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,126)">
  <path d="M13,6 V46 M51,6 V46" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,12 h6 M5,9 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,26 h6 M5,23 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,40 h6 M5,37 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,12 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,26 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,40 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="30" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18.5,30 h7 M22,26.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,30 L46,30" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,27.4 L46,30 L41.2,32.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="9" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M13,49 V56 H25 M39,56 H51 V49" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="26" y="49" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varaus kiihtyy jännitteessä}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ ja energia}$</div></foreignObject>
  <rect x="78" y="168" width="150" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$QU = \tfrac12 mv^2$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,126)">
  <path d="M20,24 H44 M20,40 H44" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,8 V24 M32,40 V56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$+Q$</div></foreignObject>
  <foreignObject x="45" y="38" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$-Q$</div></foreignObject>
  <path d="M13,24 V40 M10,24 h6 M10,40 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  </g>
  <foreignObject x="436" y="134" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kondensaattorin varaus}$</div></foreignObject>
  <foreignObject x="436" y="159" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="587" y="157" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="158.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = CU$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,126)">
  <rect x="6" y="23" width="38" height="22" fill="#dfe6d5"/>
  <rect x="6" y="17" width="38" height="6" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="45" width="38" height="6" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="27" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon_\text{r}$</div></foreignObject>
  <foreignObject x="20" y="1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M50,23 V45 M47,23 h6 M47,45 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="53.5" y="27" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="794" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{levykondensaattorin mitat}$</div></foreignObject>
  <foreignObject x="794" y="145" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kapasitanssi}$</div></foreignObject>
  <rect x="794" y="170" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="171.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$C = \varepsilon_0\varepsilon_\text{r}A/d$</div></foreignObject>
  <path d="M720,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,214)">
  <path d="M10,24 H34 M10,40 H34" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,8 V24 M22,40 V56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$C$</div></foreignObject>
  <foreignObject x="35" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M49,32 L63,32" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M56.9,28.6 L63,32 L56.9,35.4" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="12" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="78" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kondensaattorin energia}$</div></foreignObject>
  <foreignObject x="78" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{varastoitu energia}$</div></foreignObject>
  <rect x="78" y="256" width="120" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="259" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = \tfrac12 CU^2$</div></foreignObject>
  <path d="M4,289.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,214)">
  <path d="M8,24 V16 H14 M30,16 H38 M50,16 H56 V54 H8 V32" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,24 H14" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4.5,32 H11.5" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="-2" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M38,9 V23 L49,16 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M50,9 V23" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M40,27 L34,37" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M37.9,34.7 L34,37 L34.2,32.5" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M49,28 L43,38" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M46.9,35.7 L43,38 L43.2,33.5" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,27 L56,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,41.2 L56,46 L53.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="30" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="222" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{LED tarvitsee etuvastuksen}$</div></foreignObject>
  <foreignObject x="436" y="247" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{silmukka}$</div></foreignObject>
  <rect x="549" y="245" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="553" y="246.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M362,289.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Alun kipinä ratkeaa näillä laeilla. Kun kävelet villamatolla, kehoosi kertyy varausta, ja kahvan metallilevyn lähipinnalle siirtyy influenssin vuoksi vastakkaismerkkinen varaus. Kipinä hyppää, kun ilmavälin kenttä ylittää ilman läpilyöntilujuuden noin $3\,\text{MV/m}$. Noin $3\,\text{mm}$:n kipinä kertoo siis noin $9\,\text{kV}$:n jännitteestä.

```pysahdy
Kuinka suuri jännite on noin $2\,\text{mm}$:n kipinän yli, kun ilman läpilyöntilujuus on $3\,\text{MV/m}$?
---
Jännite on $U = Ed \approx 3\,\text{MV/m} \cdot 2\,\text{mm} = 6\,\text{kV}$.
```

Jännite on suuri, mutta keho on pieni kondensaattori, jonka kapasitanssi on noin $100\,\text{pF}$, joten varausta on vain noin $0{,}9\,\mu\text{C}$ ja energiaa noin $4\,\text{mJ}$. Purkaus kestää noin mikrosekunnin. Vaarallinen virta, noin $50\,\text{mA}$ sekunnin ajan, kuljettaisi kehon läpi $0{,}05\,\text{C}$, yli $50\,000$-kertaisen varauksen kipinään verrattuna.

<svg data-fig="kipina" viewBox="0 0 600 540" role="img" aria-label="Kaavakuva, ei mittakaavassa. Vasemmalla sormenpää, jonka pinnalla on negatiivisia varauksia. Oikealla oven kahvan metallilevy, jonka sormen puoleiselle pinnalle on influenssin vuoksi siirtynyt positiivisia varauksia. Niiden välissä on noin 3 millimetrin ilmaväli, jonka poikki kulkee vihreitä kenttäviivoja levystä sormeen ja kirkas sinivalkoinen kipinä; kenttä on noin 3 MV/m, ilman läpilyöntilujuus. Alla laskelma: jännite U = E kertaa d on noin 9 kV, keho on kondensaattori, jonka kapasitanssi on noin 100 pF, joten varaus Q = C U on noin 0,9 mikrocoulombia ja energia W = puoli C U toiseen noin 4 millijoulea." style="max-width:100%;font-size:24px">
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

missä $n$ on alkeisvarausten lukumäärä, $e = 1{,}602 \cdot 10^{-19}\,\text{C}$ alkeisvaraus, $F_E$ sähköisen voiman suuruus ($\text{N}$), $Q_1$ ja $Q_2$ varausten suuruudet ($\text{C}$), $r$ niiden etäisyys ($\text{m}$), $k = 8{,}988 \cdot 10^{9}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{C}^2}$, $E$ sähkökentän voimakkuus ($\text{N/C} = \text{V/m}$) varauksen $Q$ kohdalla, $U$ levyjen välinen jännite ($\text{V}$) ja $d$ levyjen etäisyys ($\text{m}$). Positiiviseen varaukseen kohdistuva voima on kentän suuntainen, negatiiviseen vastakkainen, eli vektoreina $\overline{F}_E = Q\overline{E}$. Varaus säilyy. Coulombin laki pätee pistevarauksille ja tasaisesti varatuille palloille, ja usean varauksen voimat lasketaan yhteen vektoreina. Yhteys $U = Ed$ pätee vain laajojen yhdensuuntaisten levyjen välissä, jossa kenttä on homogeeninen.

<svg data-fig="levyt" viewBox="0 0 600 440" role="img" aria-label="Kaavakuva: kaksi vaakasuoraa levyä. Ylempi levy on positiivinen ja sen potentiaali on 200 V, alempi negatiivinen levy on nollakohta 0 V. Levyjen välissä on viisi vihreää pystysuoraa kenttäviivaa, jotka osoittavat alas: kenttä on homogeeninen. Harmaat katkoviivat ovat tasapotentiaalipintoja 150 V, 100 V ja 50 V. Vasemmalla protoni, jonka punainen voimanuoli osoittaa alas kentän suuntaan. Oikealla elektroni, jonka punainen voimanuoli osoittaa ylös kenttää vastaan, kohti suurempaa potentiaalia." style="max-width:100%;font-size:24px">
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

missä $V$ on kohdan potentiaali ($\text{V}$) valittuun nollakohtaan nähden, $E_\text{p}$ varauksen $Q$ sähköinen potentiaalienergia ($\text{J}$), $W$ kentän tekemä työ ($\text{J}$), kun varaus $Q$ siirtyy pisteestä A pisteeseen B, ja $U = U_{AB} = V_A - V_B$ pisteiden välinen jännite. Työ ei riipu reitistä. Kenttä osoittaa suuremmasta potentiaalista pienempään, ja levosta lähtevä varaus liikkuu suuntaan, jossa sen potentiaalienergia pienenee. Energian yksikkö $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.

Kun hiukkanen, jonka massa on $m$ ($\text{kg}$) ja varaus $Q$, lähtee levosta ja kiihtyy sähkökentässä jännitteen $U$ läpi, kentän tekemä työ muuttuu hiukkasen liike-energiaksi. Hiukkasen vauhti lopussa on $v$ ($\text{m/s}$).

```johda
Hiukkanen (massa $m$, varaus $Q$) lähtee levosta ja kiihtyy sähkökentässä kahden pisteen välillä, joiden välinen jännite on $U$. Vain sähköinen voima tekee työtä. Johda yhtälö hiukkasen loppuvauhdille $v$.
---
Mekaniikan energiaperiaatteen mukaan hiukkaseen tehty työ muuttaa sen liike-energiaa. Vain sähköinen voima tekee työtä, ja hiukkanen lähtee levosta, joten liike-energia alussa on nolla:

$$W = E_\text{k} - 0 = \tfrac12 mv^2$$

Sähkökentän tekemä työ on $W = QU$. Levosta lähtevä varaus liikkuu aina suuntaan, jossa kenttä tekee positiivista työtä, joten työn suuruus on $\lvert Q \rvert U$, kun $U$ on jännitteen suuruus:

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

missä $C$ on kapasitanssi ($\text{F}$), $A$ levyn pinta-ala ($\text{m}^2$), $\varepsilon_0 = 8{,}854 \cdot 10^{-12}\,\text{F/m}$, $\varepsilon_\text{r}$ eristeen suhteellinen permittiivisyys, $W$ kondensaattoriin varastoitunut energia ($\text{J}$), myös $W = \tfrac12 QU$. Levykondensaattorin kaava pätee, kun $d$ on pieni levyjen kokoon verrattuna ja eriste täyttää välin. Lähteeseen kytketyn kondensaattorin jännite pysyy samana, irrotetun varaus.

```pysahdy
Mitä tapahtuu levykondensaattorin kapasitanssille, kun levyjen väli kaksinkertaistetaan ja muu pysyy samana?
---
Kaavan $C = \varepsilon_0\varepsilon_\text{r}A/d$ mukaan kapasitanssi on kääntäen verrannollinen etäisyyteen $d$, joten se puolittuu.
```

Eristeen läpilyöntilujuus $E_\text{max}$ ($\text{V/m}$) on suurin sähkökentän voimakkuus, jonka eriste kestää. Jos kenttä kasvaa suuremmaksi, eriste alkaa johtaa ja levyjen välillä tapahtuu läpilyönti, joten kondensaattorin jännitteellä on suurin arvo $U_\text{max}$ ($\text{V}$).

```johda
Levykondensaattorin levyjen etäisyys on $d$, ja levyjen välin täyttävän eristeen läpilyöntilujuus on $E_\text{max}$. Johda suurin jännite $U_\text{max}$, jonka kondensaattori kestää.
---
Levyjen välissä kenttä on homogeeninen, joten jännite homogeenisessa sähkökentässä on

$$U = Ed$$

Kun jännite kasvaa, kenttä kasvaa samassa suhteessa. Läpilyönti tapahtuu, kun kenttä saavuttaa läpilyöntilujuuden, eli $E = E_\text{max}$:

$$U_\text{max} = E_\text{max}d$$

Sama päättely antaa alun kipinän jännitteen: ilmavälin $d$ yli voi olla enintään jännite, jolla kenttä on ilman läpilyöntilujuus.
```

### Komponentit ja turvallisuus

```kaavat
+ \eta = \frac{P}{GA}
jännitehäviö johtimessa :: U = RI
```

missä $\eta$ on aurinkokennon hyötysuhde, $P$ kennon sähköteho maksimitehopisteessä ($\text{W}$), $G$ kennoon tulevan valon voimakkuus eli teho pinta-alaa kohti ($\text{W/m}^2$) ja $A$ kennon pinta-ala ($\text{m}^2$). Hyötysuhteen yhtälö pätee, kun valo tulee kohtisuoraan kennoon. Yhtälö on lisätietoa: sitä ei ole MAFY-taulukoissa, ja kokeessa se annetaan tehtävässä, jos sitä tarvitaan.

Jännitehäviön yhtälössä $U$ on jännite ($\text{V}$), $R$ resistanssi ($\Omega$) ja $I$ virta ($\text{A}$). Yhtälöstä saadaan kehon läpi kulkeva virta $I = \tfrac{U}{R}$, kun $U$ on kosketusjännite ja $R$ koko virtatien resistanssi. Diodi johtaa vain päästösuuntaan, kun sen jännite ylittää kynnysjännitteen. Sulake suojaa johtoa, vikavirtasuoja ihmistä.

LED kytketään jännitelähteeseen $U$ ($\text{V}$) sarjaan etuvastuksen $R$ ($\Omega$) kanssa, joka rajoittaa virran $I$ ($\text{A}$) sopivaksi. Johtavan LEDin jännite $U_\text{D}$ ($\text{V}$) pysyy lähes samana virrasta riippumatta.

<svg data-fig="etuvastus" viewBox="0 0 600 300" role="img" aria-label="Kytkentäkaavio, ei lukuarvoja. Vasemmalla jännitelähde, jonka jännite on U ja plusnapa ylhäällä. Ylempään johtimeen on kytketty etuvastus R. Oikealla on LED päästösuuntaan: sen kolmio osoittaa alaspäin, plusnavan puolelta miinusnavan puolelle, ja siitä lähtee kaksi pientä valon nuolta. LEDin jännite on U D. Violetti virta I kulkee plusnavasta vastuksen ja LEDin kautta takaisin miinusnapaan." style="max-width:100%;font-size:24px">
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
LED ja etuvastus on kytketty sarjaan jännitelähteeseen, jonka jännite on $U$. LEDin jännite on $U_\text{D}$, ja piirissä halutaan kulkevan virta $I$. Johda etuvastuksen resistanssi $R$.
---
Kierretään piiri kerran virran suuntaan Kirchhoffin 2. lailla. Potentiaali nousee lähteessä jännitteen $U$ verran. Se laskee vastuksessa jännitehäviön $RI$ verran (jännitehäviö johtimessa) ja LEDissä jännitteen $U_\text{D}$ verran:

$$U - RI - U_\text{D} = 0$$

Ratkaistaan resistanssi:

$$R = \frac{U - U_\text{D}}{I}$$

Vastuksen yli on siis vain se osa lähteen jännitteestä, joka ei jää LEDin yli. Lähteen sisäinen resistanssi on oletettu pieneksi.
```

## Yleisiä virheitä {Virheet}

- **Kenttä ja voima samaan suuntaan aina.** Negatiiviseen varaukseen, kuten elektroniin, kohdistuva voima osoittaa kenttää vastaan.
- **Etäisyys ilman neliötä.** Kaksinkertainen etäisyys antaa Coulombin laissa neljäsosan voimasta.
- **Kenttä kasvaa levyä lähestyttäessä.** Levyjen välissä kenttä on homogeeninen: voima on sama kaikkialla.
- **Energia $QU$.** Kondensaattoriin varastoituu $\tfrac12 QU$; toinen puoli muuttuu latauksessa johtimien sisäenergiaksi.
- **Eriste irrotetussa kondensaattorissa.** Varaus pysyy, joten jännite ja energia pienenevät, eivät kasva.
- **Etuvastus ilman LEDin jännitettä.** Vastuksen yli on vain $U - U_\text{D}$.
- **Suuri jännite on aina vaarallinen.** Vaara syntyy kehon kautta kulkevasta virrasta, jonka kehon kahden kohdan välinen jännite aiheuttaa.

## Kertaa tarvittaessa {Kertaa}

- Varaus ja Coulombin laki: [*Sähkövaraus ja Coulombin laki*](fy6-10.html). Kenttä ja levyt: [*Homogeeninen sähkökenttä*](fy6-11.html).
- Potentiaali, työ ja elektronivoltti: [*Potentiaalienergia ja potentiaali sähkökentässä*](fy6-12.html). Kapasitanssi ja energia: [*Kondensaattori ja sen energia*](fy6-13.html).
- Diodi, LED ja aurinkokenno: [*Puolijohteet, diodi, LED ja aurinkokenno*](fy6-14.html).
- Sulake, maadoitus ja vikavirtasuoja: [*Sähköturvallisuus kotona ja työssä*](fy6-15.html). Lataus ja kolmivaihesähkö: [*Soveltava luku: sähköauto ja kodin sähköjärjestelmä*](fy6-16.html).

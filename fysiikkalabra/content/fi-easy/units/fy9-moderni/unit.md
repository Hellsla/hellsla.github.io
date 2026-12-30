# Kvantti-ilmiöt, ydin ja säteily

> **Miksi** kasvihuoneen kirkkaat punaiset kasvivalot eivät vaurioita kasvien eivätkä puutarhurin DNA:ta, vaikka niiden teho on kilowatteja? Miksi heikkokin röntgensäteily voi vaurioittaa DNA:ta?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: lasinen kasvihuone lumisena talviyönä. Tummalla taivaalla on tähtiä, ja taustalla on kuusimetsää. Kasvihuoneen katon alla on rivissä punaisia ja sinisiä LED-valaisimia. Niiden valo täyttää kasvihuoneen vaaleanpunaisella hehkulla. Sisällä kasvaa riveissä tomaatintaimia, joissa on punaisia tomaatteja. Valo heijastuu lumelle kasvihuoneen edessä." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-moderni-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Moduulin ilmiöitä yhdistää **kvantittunut energia**. Se tarkoittaa, että energia vaihtuu vain tietyn suuruisina paloina. Valo vaihtaa energiaa aineen kanssa fotoneina. Fotonin energia on $E = hf$, ja yksi fotoni antaa energiansa yhdelle elektronille. Atomin elektronit ja ytimen nukleonit voivat olla vain tietyissä energiatiloissa. Siksi siirtymässä tilasta toiseen syntyy tai katoaa fotoni, jolla on tietty energia. Elektronien tasojen erot ovat elektronivoltteja. Ytimen tasojen ja ydinreaktioiden energiat ovat miljoonia elektronivoltteja. Ytimessä massa ja energia liittyvät toisiinsa: $E = mc^2$.

```pysahdy
Kuinka monelle elektronille yksi fotoni antaa energiansa?
---
Yksi fotoni antaa energiansa yhdelle elektronille.
```

<svg data-fig="kartta" viewBox="0 0 344 820" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin, mikä suure tehtävässä annetaan, ja sitten, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva. Fotonin taajuus tai aallonpituus: fotonin energia on Planckin vakio kertaa taajuus. Kuvassa on valoaalto, jonka aallonpituus lambda on merkitty ja jonka fotonin energia on h f. Valo irrottaa elektroneja: valosähköisessä ilmiössä fotonin energia on irrotustyö plus elektronin suurin liike-energia. Kuvassa valo osuu metallilevyyn ja levystä irtoaa elektroni, jolla on liike-energia E k. Atomi lähettää tai absorboi: kvanttihyppy, fotonin energia on ylemmän ja alemman energiatason erotus. Kuvassa on kaksi energiatasoa, E y ja E a, ja tasojen välillä lähtee fotoni, jonka energia on h f. Ydin hajoaa ajan kuluessa: hajoamislaki, jäljellä oleva määrä on alkumäärä kertaa e potenssiin miinus hajoamisvakio kertaa aika. Kuvassa on laskeva eksponenttikäyrä, joka alkaa arvosta N nolla. Montako hajoamista sekunnissa: aktiivisuus on hajoamisvakio kertaa ytimien määrä. Kuvassa on joukko ytimiä, N kappaletta, ja niistä lähtee säteilyä, aktiivisuus A. Ydinreaktion massaero: vapautuva energia on massaero kertaa valonnopeuden neliö. Kuvassa massa m yksi muuttuu kahdeksi kevyemmäksi hiukkaseksi, massaero on delta m, ja energiaa E vapautuu. Säteilyn laji otetaan huomioon: ekvivalenttiannos on säteilyn painokerroin kertaa absorboitunut annos. Kuvassa on kolme erilaista säteilyä, alfa, beeta ja gamma. Etäisyys lähteestä muuttuu: pistemäisen lähteen annosnopeus on kääntäen verrannollinen etäisyyden neliöön. Kuvassa pistemäinen lähde lähettää säteilyä kaikkiin suuntiin ja etäisyydet r ja kaksi r on merkitty. Säteily läpäisee aineen: heikennyslaki, intensiteetti on alkuintensiteetti kertaa e potenssiin miinus vaimennuskerroin kertaa paksuus. Kuvassa leveä säteilykeila I nolla heikkenee ainekerroksen, paksuus d, läpi kapeammaksi keilaksi I." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{mikä suure annetaan? sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,73)">
  <path d="M3.0,26.0 L3.6,24.3 L4.2,22.6 L4.8,21.0 L5.4,19.5 L6.0,18.2 L6.6,17.1 L7.2,16.2 L7.8,15.5 L8.4,15.1 L9.0,15.0 L9.6,15.1 L10.2,15.5 L10.8,16.2 L11.4,17.1 L12.0,18.2 L12.6,19.5 L13.2,21.0 L13.8,22.6 L14.4,24.3 L15.0,26.0 L15.6,27.7 L16.2,29.4 L16.8,31.0 L17.4,32.5 L18.0,33.8 L18.6,34.9 L19.2,35.8 L19.8,36.5 L20.4,36.9 L21.0,37.0 L21.6,36.9 L22.2,36.5 L22.8,35.8 L23.4,34.9 L24.0,33.8 L24.6,32.5 L25.2,31.0 L25.8,29.4 L26.4,27.7 L27.0,26.0 L27.6,24.3 L28.2,22.6 L28.8,21.0 L29.4,19.5 L30.0,18.2 L30.6,17.1 L31.2,16.2 L31.8,15.5 L32.4,15.1 L33.0,15.0 L33.6,15.1 L34.2,15.5 L34.8,16.2 L35.4,17.1 L36.0,18.2 L36.6,19.5 L37.2,21.0 L37.8,22.6 L38.4,24.3 L39.0,26.0 L39.6,27.7 L40.2,29.4 L40.8,31.0 L41.4,32.5 L42.0,33.8 L42.6,34.9 L43.2,35.8 L43.8,36.5 L44.4,36.9 L45.0,37.0 L45.6,36.9 L46.2,36.5 L46.8,35.8 L47.4,34.9 L48.0,33.8 L48.6,32.5 L49.2,31.0 L49.8,29.4 L50.4,27.7 L51.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60,26 l-7,-4.5 v9 Z" fill="#d76a10" stroke="#d76a10" stroke-width="1" stroke-linejoin="round"/>
  <path d="M9,30 V52 M33,30 V52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,47 H33 M9,43 v8 M33,43 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="16" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <foreignObject x="40" y="1" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{fotonin taajuus}$</div></foreignObject>
  <foreignObject x="78" y="78" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tai aallonpituus}$</div></foreignObject>
  <foreignObject x="78" y="103" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{fotonin energia}$</div></foreignObject>
  <rect x="78" y="128" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="129.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <path d="M4,157.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,168)">
  <rect x="2" y="46" width="60" height="11" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3.0,26.0 L3.3,25.4 L3.5,24.8 L3.8,24.2 L4.0,23.6 L4.3,23.2 L4.6,22.8 L4.8,22.4 L5.1,22.2 L5.4,22.0 L5.6,22.0 L5.9,22.0 L6.2,22.2 L6.4,22.4 L6.7,22.8 L6.9,23.2 L7.2,23.6 L7.5,24.2 L7.7,24.8 L8.0,25.4 L8.2,26.0 L8.5,26.6 L8.8,27.2 L9.0,27.8 L9.3,28.4 L9.6,28.8 L9.8,29.2 L10.1,29.6 L10.3,29.8 L10.6,30.0 L10.9,30.0 L11.1,30.0 L11.4,29.8 L11.7,29.6 L11.9,29.2 L12.2,28.8 L12.4,28.4 L12.7,27.8 L13.0,27.2 L13.2,26.6 L13.5,26.0 L13.8,25.4 L14.0,24.8 L14.3,24.2 L14.6,23.6 L14.8,23.2 L15.1,22.8 L15.3,22.4 L15.6,22.2 L15.9,22.0 L16.1,22.0 L16.4,22.0 L16.6,22.2 L16.9,22.4 L17.2,22.8 L17.4,23.2 L17.7,23.6 L18.0,24.2 L18.2,24.8 L18.5,25.4 L18.8,26.0 L19.0,26.6 L19.3,27.2 L19.5,27.8 L19.8,28.4 L20.1,28.8 L20.3,29.2 L20.6,29.6 L20.9,29.8 L21.1,30.0 L21.4,30.0 L21.6,30.0 L21.9,29.8 L22.2,29.6 L22.4,29.2 L22.7,28.8 L22.9,28.4 L23.2,27.8 L23.5,27.2 L23.7,26.6 L24.0,26.0" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,26 L32,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,36.5 L32,42 L27.5,38.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  <circle cx="39" cy="34" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,34 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39,27 L39,6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M36.4,10.8 L39,6 L41.6,10.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{k}$</div></foreignObject>
  <foreignObject x="50" y="30" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="78" y="162" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo irrottaa elektroneja}$</div></foreignObject>
  <foreignObject x="78" y="187" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{valosähköinen ilmiö}$</div></foreignObject>
  <rect x="78" y="212" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="213.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <path d="M4,241.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,252)">
  <path d="M18,12 H50 M18,52 H50" fill="none" stroke="#1a4b2e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{y}$</div></foreignObject>
  <foreignObject x="0" y="45" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{a}$</div></foreignObject>
  <path d="M26,15 L26,49" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.6,44.2 L26,49 L23.4,44.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,32 q4,-8 8,0 t8,0 t8,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,32 L63,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,29.4 L63,32 L58.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="36" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="246" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{atomi lähettää tai absorboi}$</div></foreignObject>
  <foreignObject x="78" y="271" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kvanttihyppy}$</div></foreignObject>
  <rect x="78" y="296" width="160" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="297.5" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{y} - E_\text{a}$</div></foreignObject>
  <path d="M4,325.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,336)">
  <path d="M13,52 L62,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,49.8 L62,52 L58.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,52 L13,4" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M10.8,7.9 L13,4 L15.2,7.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="18.5" y="-1" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="-3.5" y="8" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_0$</div></foreignObject>
  <path d="M13.0,14.0 L14.1,16.7 L15.2,19.3 L16.3,21.7 L17.4,23.8 L18.5,25.9 L19.6,27.8 L20.7,29.5 L21.8,31.1 L22.9,32.7 L24.0,34.1 L25.1,35.3 L26.2,36.6 L27.3,37.7 L28.4,38.7 L29.5,39.7 L30.6,40.6 L31.7,41.4 L32.8,42.1 L33.9,42.9 L35.0,43.5 L36.1,44.1 L37.2,44.7 L38.3,45.2 L39.4,45.7 L40.5,46.2 L41.6,46.6 L42.7,47.0 L43.8,47.3 L44.9,47.7 L46.0,48.0 L47.1,48.3 L48.2,48.6 L49.3,48.8 L50.4,49.0 L51.5,49.2 L52.6,49.4 L53.7,49.6 L54.8,49.8 L55.9,50.0 L57.0,50.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="330" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ydin hajoaa ajan kuluessa}$</div></foreignObject>
  <foreignObject x="78" y="355" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hajoamislaki}$</div></foreignObject>
  <rect x="78" y="380" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="381.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <path d="M4,409.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,414)">
  <circle cx="11" cy="28" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="21" cy="24" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="16" cy="37" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="27" cy="33" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="6" cy="38" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="24" cy="44" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="13" cy="47" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <path d="M34,27 L55,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,11.0 L55,10 L52.9,15.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,34 L60,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,31.4 L60,34 L55.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,40.5 L55,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.7,51.0 L55,56 L49.5,55.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="3" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="38" y="49" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="422" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{montako hajoamista sekunnissa}$</div></foreignObject>
  <foreignObject x="78" y="447" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{aktiivisuus}$</div></foreignObject>
  <rect x="220" y="445" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="446.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <path d="M4,481.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,492)">
  <circle cx="13" cy="27" r="12" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="20" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m_1$</div></foreignObject>
  <path d="M28,27 L37,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="47" cy="15" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="47" cy="39" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M44,55 q2.5,-6 5,0 t5,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,55 L63,55" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,52.4 L63,55 L58.2,57.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  <foreignObject x="3" y="45" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta m$</div></foreignObject>
  </g>
  <foreignObject x="78" y="486" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ydinreaktion massaero}$</div></foreignObject>
  <foreignObject x="78" y="511" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{vapautuva energia}$</div></foreignObject>
  <rect x="78" y="536" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="537.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <path d="M4,565.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,576)">
  <path d="M4,12 L28,12" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round"/>
  <path d="M21.0,8.2 L28,12 L21.0,15.8" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="4" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M4,32 L46,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,29.4 L46,32 L41.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="24" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\beta$</div></foreignObject>
  <path d="M4.0,52.0 L4.4,50.8 L4.8,49.7 L5.3,48.7 L5.7,47.9 L6.1,47.3 L6.5,47.0 L7.0,47.0 L7.4,47.3 L7.8,47.9 L8.2,48.7 L8.7,49.7 L9.1,50.9 L9.5,52.1 L9.9,53.3 L10.4,54.4 L10.8,55.4 L11.2,56.2 L11.7,56.7 L12.1,57.0 L12.5,56.9 L12.9,56.6 L13.3,56.0 L13.8,55.2 L14.2,54.2 L14.6,53.1 L15.1,51.9 L15.5,50.7 L15.9,49.5 L16.3,48.6 L16.8,47.8 L17.2,47.3 L17.6,47.0 L18.0,47.1 L18.4,47.4 L18.9,48.0 L19.3,48.8 L19.7,49.9 L20.1,51.0 L20.6,52.2 L21.0,53.4 L21.4,54.5 L21.9,55.5 L22.3,56.2 L22.7,56.8 L23.1,57.0 L23.6,56.9 L24.0,56.6 L24.4,56.0 L24.8,55.1 L25.2,54.1 L25.7,52.9 L26.1,51.7 L26.5,50.5 L26.9,49.4 L27.4,48.5 L27.8,47.7 L28.2,47.2 L28.6,47.0 L29.1,47.1 L29.5,47.5 L29.9,48.1 L30.4,48.9 L30.8,50.0 L31.2,51.1 L31.6,52.4 L32.0,53.5 L32.5,54.6 L32.9,55.6 L33.3,56.3 L33.8,56.8 L34.2,57.0 L34.6,56.9 L35.0,56.5 L35.5,55.9 L35.9,55.0 L36.3,53.9 L36.7,52.8 L37.1,51.6 L37.6,50.4 L38.0,49.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,52 L46,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,49.4 L46,52 L41.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="44" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\gamma$</div></foreignObject>
  </g>
  <foreignObject x="78" y="570" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{säteilyn laji otetaan huomioon}$</div></foreignObject>
  <foreignObject x="78" y="595" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ekvivalenttiannos}$</div></foreignObject>
  <rect x="78" y="620" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="621.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <path d="M4,649.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,660)">
  <circle cx="6" cy="26" r="4.5" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M13.1,22.2 L55.4,-0.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.0,26.0 L62.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13.1,29.8 L55.4,52.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27.2,14.7 A24,24 0 0 1 27.2,37.3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M48.4,3.5 A48,48 0 0 1 48.4,48.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,31 V60" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 2"/>
  <path d="M6,53 H30 M30,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="54" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="43" y="49" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$2r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="654" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{etäisyys lähteestä muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="679" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pistemäinen lähde}$</div></foreignObject>
  <rect x="78" y="704" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="705.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <path d="M4,733.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,744)">
  <rect x="22" y="6" width="20" height="40" rx="2" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M1,26 L20,26" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round"/>
  <path d="M12.1,21.7 L20,26 L12.1,30.3" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44,26 L62,26" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,23.4 L62,26 L57.2,28.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="2" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_0$</div></foreignObject>
  <foreignObject x="50" y="5" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M22,53 H42 M22,49 v8 M42,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="47" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="738" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{säteily läpäisee aineen}$</div></foreignObject>
  <foreignObject x="78" y="763" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heikeneminen}$</div></foreignObject>
  <rect x="78" y="788" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="789.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu d}$</div></foreignObject>
  <path d="M4,817.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 474" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin, mikä suure tehtävässä annetaan, ja sitten, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva. Fotonin taajuus tai aallonpituus: fotonin energia on Planckin vakio kertaa taajuus. Kuvassa on valoaalto, jonka aallonpituus lambda on merkitty ja jonka fotonin energia on h f. Valo irrottaa elektroneja: valosähköisessä ilmiössä fotonin energia on irrotustyö plus elektronin suurin liike-energia. Kuvassa valo osuu metallilevyyn ja levystä irtoaa elektroni, jolla on liike-energia E k. Atomi lähettää tai absorboi: kvanttihyppy, fotonin energia on ylemmän ja alemman energiatason erotus. Kuvassa on kaksi energiatasoa, E y ja E a, ja tasojen välillä lähtee fotoni, jonka energia on h f. Ydin hajoaa ajan kuluessa: hajoamislaki, jäljellä oleva määrä on alkumäärä kertaa e potenssiin miinus hajoamisvakio kertaa aika. Kuvassa on laskeva eksponenttikäyrä, joka alkaa arvosta N nolla. Montako hajoamista sekunnissa: aktiivisuus on hajoamisvakio kertaa ytimien määrä. Kuvassa on joukko ytimiä, N kappaletta, ja niistä lähtee säteilyä, aktiivisuus A. Ydinreaktion massaero: vapautuva energia on massaero kertaa valonnopeuden neliö. Kuvassa massa m yksi muuttuu kahdeksi kevyemmäksi hiukkaseksi, massaero on delta m, ja energiaa E vapautuu. Säteilyn laji otetaan huomioon: ekvivalenttiannos on säteilyn painokerroin kertaa absorboitunut annos. Kuvassa on kolme erilaista säteilyä, alfa, beeta ja gamma. Etäisyys lähteestä muuttuu: pistemäisen lähteen annosnopeus on kääntäen verrannollinen etäisyyden neliöön. Kuvassa pistemäinen lähde lähettää säteilyä kaikkiin suuntiin ja etäisyydet r ja kaksi r on merkitty. Säteily läpäisee aineen: heikennyslaki, intensiteetti on alkuintensiteetti kertaa e potenssiin miinus vaimennuskerroin kertaa paksuus. Kuvassa leveä säteilykeila I nolla heikkenee ainekerroksen, paksuus d, läpi kapeammaksi keilaksi I." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{mikä suure annetaan? sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,51)">
  <path d="M3.0,26.0 L3.6,24.3 L4.2,22.6 L4.8,21.0 L5.4,19.5 L6.0,18.2 L6.6,17.1 L7.2,16.2 L7.8,15.5 L8.4,15.1 L9.0,15.0 L9.6,15.1 L10.2,15.5 L10.8,16.2 L11.4,17.1 L12.0,18.2 L12.6,19.5 L13.2,21.0 L13.8,22.6 L14.4,24.3 L15.0,26.0 L15.6,27.7 L16.2,29.4 L16.8,31.0 L17.4,32.5 L18.0,33.8 L18.6,34.9 L19.2,35.8 L19.8,36.5 L20.4,36.9 L21.0,37.0 L21.6,36.9 L22.2,36.5 L22.8,35.8 L23.4,34.9 L24.0,33.8 L24.6,32.5 L25.2,31.0 L25.8,29.4 L26.4,27.7 L27.0,26.0 L27.6,24.3 L28.2,22.6 L28.8,21.0 L29.4,19.5 L30.0,18.2 L30.6,17.1 L31.2,16.2 L31.8,15.5 L32.4,15.1 L33.0,15.0 L33.6,15.1 L34.2,15.5 L34.8,16.2 L35.4,17.1 L36.0,18.2 L36.6,19.5 L37.2,21.0 L37.8,22.6 L38.4,24.3 L39.0,26.0 L39.6,27.7 L40.2,29.4 L40.8,31.0 L41.4,32.5 L42.0,33.8 L42.6,34.9 L43.2,35.8 L43.8,36.5 L44.4,36.9 L45.0,37.0 L45.6,36.9 L46.2,36.5 L46.8,35.8 L47.4,34.9 L48.0,33.8 L48.6,32.5 L49.2,31.0 L49.8,29.4 L50.4,27.7 L51.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60,26 l-7,-4.5 v9 Z" fill="#d76a10" stroke="#d76a10" stroke-width="1" stroke-linejoin="round"/>
  <path d="M9,30 V52 M33,30 V52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,47 H33 M9,43 v8 M33,43 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="16" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <foreignObject x="40" y="1" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{fotonin taajuus}$</div></foreignObject>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tai aallonpituus}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{fotonin energia}$</div></foreignObject>
  <rect x="78" y="106" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,51)">
  <rect x="2" y="46" width="60" height="11" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3.0,26.0 L3.3,25.4 L3.5,24.8 L3.8,24.2 L4.0,23.6 L4.3,23.2 L4.6,22.8 L4.8,22.4 L5.1,22.2 L5.4,22.0 L5.6,22.0 L5.9,22.0 L6.2,22.2 L6.4,22.4 L6.7,22.8 L6.9,23.2 L7.2,23.6 L7.5,24.2 L7.7,24.8 L8.0,25.4 L8.2,26.0 L8.5,26.6 L8.8,27.2 L9.0,27.8 L9.3,28.4 L9.6,28.8 L9.8,29.2 L10.1,29.6 L10.3,29.8 L10.6,30.0 L10.9,30.0 L11.1,30.0 L11.4,29.8 L11.7,29.6 L11.9,29.2 L12.2,28.8 L12.4,28.4 L12.7,27.8 L13.0,27.2 L13.2,26.6 L13.5,26.0 L13.8,25.4 L14.0,24.8 L14.3,24.2 L14.6,23.6 L14.8,23.2 L15.1,22.8 L15.3,22.4 L15.6,22.2 L15.9,22.0 L16.1,22.0 L16.4,22.0 L16.6,22.2 L16.9,22.4 L17.2,22.8 L17.4,23.2 L17.7,23.6 L18.0,24.2 L18.2,24.8 L18.5,25.4 L18.8,26.0 L19.0,26.6 L19.3,27.2 L19.5,27.8 L19.8,28.4 L20.1,28.8 L20.3,29.2 L20.6,29.6 L20.9,29.8 L21.1,30.0 L21.4,30.0 L21.6,30.0 L21.9,29.8 L22.2,29.6 L22.4,29.2 L22.7,28.8 L22.9,28.4 L23.2,27.8 L23.5,27.2 L23.7,26.6 L24.0,26.0" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,26 L32,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,36.5 L32,42 L27.5,38.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  <circle cx="39" cy="34" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,34 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39,27 L39,6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M36.4,10.8 L39,6 L41.6,10.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{k}$</div></foreignObject>
  <foreignObject x="50" y="30" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="436" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo irrottaa elektroneja}$</div></foreignObject>
  <foreignObject x="436" y="70" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{valosähköinen ilmiö}$</div></foreignObject>
  <rect x="436" y="95" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="96.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <path d="M362,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,146)">
  <path d="M18,12 H50 M18,52 H50" fill="none" stroke="#1a4b2e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{y}$</div></foreignObject>
  <foreignObject x="0" y="45" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{a}$</div></foreignObject>
  <path d="M26,15 L26,49" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.6,44.2 L26,49 L23.4,44.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,32 q4,-8 8,0 t8,0 t8,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,32 L63,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,29.4 L63,32 L58.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="36" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{atomi lähettää tai absorboi}$</div></foreignObject>
  <foreignObject x="78" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kvanttihyppy}$</div></foreignObject>
  <rect x="78" y="190" width="160" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="191.5" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{y} - E_\text{a}$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,146)">
  <path d="M13,52 L62,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,49.8 L62,52 L58.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,52 L13,4" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M10.8,7.9 L13,4 L15.2,7.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="18.5" y="-1" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="-3.5" y="8" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_0$</div></foreignObject>
  <path d="M13.0,14.0 L14.1,16.7 L15.2,19.3 L16.3,21.7 L17.4,23.8 L18.5,25.9 L19.6,27.8 L20.7,29.5 L21.8,31.1 L22.9,32.7 L24.0,34.1 L25.1,35.3 L26.2,36.6 L27.3,37.7 L28.4,38.7 L29.5,39.7 L30.6,40.6 L31.7,41.4 L32.8,42.1 L33.9,42.9 L35.0,43.5 L36.1,44.1 L37.2,44.7 L38.3,45.2 L39.4,45.7 L40.5,46.2 L41.6,46.6 L42.7,47.0 L43.8,47.3 L44.9,47.7 L46.0,48.0 L47.1,48.3 L48.2,48.6 L49.3,48.8 L50.4,49.0 L51.5,49.2 L52.6,49.4 L53.7,49.6 L54.8,49.8 L55.9,50.0 L57.0,50.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ydin hajoaa ajan kuluessa}$</div></foreignObject>
  <foreignObject x="436" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hajoamislaki}$</div></foreignObject>
  <rect x="436" y="190" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="191.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <path d="M362,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,230)">
  <circle cx="11" cy="28" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="21" cy="24" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="16" cy="37" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="27" cy="33" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="6" cy="38" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="24" cy="44" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="13" cy="47" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <path d="M34,27 L55,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,11.0 L55,10 L52.9,15.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,34 L60,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,31.4 L60,34 L55.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,40.5 L55,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.7,51.0 L55,56 L49.5,55.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="3" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="38" y="49" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="238" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{montako hajoamista sekunnissa}$</div></foreignObject>
  <foreignObject x="78" y="263" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{aktiivisuus}$</div></foreignObject>
  <rect x="220" y="261" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="262.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <path d="M4,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,230)">
  <circle cx="13" cy="27" r="12" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="20" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m_1$</div></foreignObject>
  <path d="M28,27 L37,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="47" cy="15" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="47" cy="39" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M44,55 q2.5,-6 5,0 t5,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,55 L63,55" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,52.4 L63,55 L58.2,57.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  <foreignObject x="3" y="45" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta m$</div></foreignObject>
  </g>
  <foreignObject x="436" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ydinreaktion massaero}$</div></foreignObject>
  <foreignObject x="436" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{vapautuva energia}$</div></foreignObject>
  <rect x="436" y="274" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="275.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <path d="M362,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,314)">
  <path d="M4,12 L28,12" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round"/>
  <path d="M21.0,8.2 L28,12 L21.0,15.8" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="4" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M4,32 L46,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,29.4 L46,32 L41.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="24" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\beta$</div></foreignObject>
  <path d="M4.0,52.0 L4.4,50.8 L4.8,49.7 L5.3,48.7 L5.7,47.9 L6.1,47.3 L6.5,47.0 L7.0,47.0 L7.4,47.3 L7.8,47.9 L8.2,48.7 L8.7,49.7 L9.1,50.9 L9.5,52.1 L9.9,53.3 L10.4,54.4 L10.8,55.4 L11.2,56.2 L11.7,56.7 L12.1,57.0 L12.5,56.9 L12.9,56.6 L13.3,56.0 L13.8,55.2 L14.2,54.2 L14.6,53.1 L15.1,51.9 L15.5,50.7 L15.9,49.5 L16.3,48.6 L16.8,47.8 L17.2,47.3 L17.6,47.0 L18.0,47.1 L18.4,47.4 L18.9,48.0 L19.3,48.8 L19.7,49.9 L20.1,51.0 L20.6,52.2 L21.0,53.4 L21.4,54.5 L21.9,55.5 L22.3,56.2 L22.7,56.8 L23.1,57.0 L23.6,56.9 L24.0,56.6 L24.4,56.0 L24.8,55.1 L25.2,54.1 L25.7,52.9 L26.1,51.7 L26.5,50.5 L26.9,49.4 L27.4,48.5 L27.8,47.7 L28.2,47.2 L28.6,47.0 L29.1,47.1 L29.5,47.5 L29.9,48.1 L30.4,48.9 L30.8,50.0 L31.2,51.1 L31.6,52.4 L32.0,53.5 L32.5,54.6 L32.9,55.6 L33.3,56.3 L33.8,56.8 L34.2,57.0 L34.6,56.9 L35.0,56.5 L35.5,55.9 L35.9,55.0 L36.3,53.9 L36.7,52.8 L37.1,51.6 L37.6,50.4 L38.0,49.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,52 L46,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,49.4 L46,52 L41.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="44" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\gamma$</div></foreignObject>
  </g>
  <foreignObject x="78" y="308" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{säteilyn laji otetaan huomioon}$</div></foreignObject>
  <foreignObject x="78" y="333" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ekvivalenttiannos}$</div></foreignObject>
  <rect x="78" y="358" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="359.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <path d="M4,387.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,314)">
  <circle cx="6" cy="26" r="4.5" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M13.1,22.2 L55.4,-0.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.0,26.0 L62.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13.1,29.8 L55.4,52.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27.2,14.7 A24,24 0 0 1 27.2,37.3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M48.4,3.5 A48,48 0 0 1 48.4,48.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,31 V60" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 2"/>
  <path d="M6,53 H30 M30,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="54" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="43" y="49" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$2r$</div></foreignObject>
  </g>
  <foreignObject x="436" y="308" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{etäisyys lähteestä muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="333" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pistemäinen lähde}$</div></foreignObject>
  <rect x="436" y="358" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="359.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <path d="M362,387.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,398)">
  <rect x="22" y="6" width="20" height="40" rx="2" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M1,26 L20,26" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round"/>
  <path d="M12.1,21.7 L20,26 L12.1,30.3" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44,26 L62,26" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,23.4 L62,26 L57.2,28.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="2" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_0$</div></foreignObject>
  <foreignObject x="50" y="5" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M22,53 H42 M22,49 v8 M42,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="47" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="392" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{säteily läpäisee aineen}$</div></foreignObject>
  <foreignObject x="78" y="417" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heikeneminen}$</div></foreignObject>
  <rect x="78" y="442" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="443.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu d}$</div></foreignObject>
  <path d="M4,471.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 306" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin, mikä suure tehtävässä annetaan, ja sitten, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on kuva. Fotonin taajuus tai aallonpituus: fotonin energia on Planckin vakio kertaa taajuus. Kuvassa on valoaalto, jonka aallonpituus lambda on merkitty ja jonka fotonin energia on h f. Valo irrottaa elektroneja: valosähköisessä ilmiössä fotonin energia on irrotustyö plus elektronin suurin liike-energia. Kuvassa valo osuu metallilevyyn ja levystä irtoaa elektroni, jolla on liike-energia E k. Atomi lähettää tai absorboi: kvanttihyppy, fotonin energia on ylemmän ja alemman energiatason erotus. Kuvassa on kaksi energiatasoa, E y ja E a, ja tasojen välillä lähtee fotoni, jonka energia on h f. Ydin hajoaa ajan kuluessa: hajoamislaki, jäljellä oleva määrä on alkumäärä kertaa e potenssiin miinus hajoamisvakio kertaa aika. Kuvassa on laskeva eksponenttikäyrä, joka alkaa arvosta N nolla. Montako hajoamista sekunnissa: aktiivisuus on hajoamisvakio kertaa ytimien määrä. Kuvassa on joukko ytimiä, N kappaletta, ja niistä lähtee säteilyä, aktiivisuus A. Ydinreaktion massaero: vapautuva energia on massaero kertaa valonnopeuden neliö. Kuvassa massa m yksi muuttuu kahdeksi kevyemmäksi hiukkaseksi, massaero on delta m, ja energiaa E vapautuu. Säteilyn laji otetaan huomioon: ekvivalenttiannos on säteilyn painokerroin kertaa absorboitunut annos. Kuvassa on kolme erilaista säteilyä, alfa, beeta ja gamma. Etäisyys lähteestä muuttuu: pistemäisen lähteen annosnopeus on kääntäen verrannollinen etäisyyden neliöön. Kuvassa pistemäinen lähde lähettää säteilyä kaikkiin suuntiin ja etäisyydet r ja kaksi r on merkitty. Säteily läpäisee aineen: heikennyslaki, intensiteetti on alkuintensiteetti kertaa e potenssiin miinus vaimennuskerroin kertaa paksuus. Kuvassa leveä säteilykeila I nolla heikkenee ainekerroksen, paksuus d, läpi kapeammaksi keilaksi I." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{mikä suure annetaan? sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,51)">
  <path d="M3.0,26.0 L3.6,24.3 L4.2,22.6 L4.8,21.0 L5.4,19.5 L6.0,18.2 L6.6,17.1 L7.2,16.2 L7.8,15.5 L8.4,15.1 L9.0,15.0 L9.6,15.1 L10.2,15.5 L10.8,16.2 L11.4,17.1 L12.0,18.2 L12.6,19.5 L13.2,21.0 L13.8,22.6 L14.4,24.3 L15.0,26.0 L15.6,27.7 L16.2,29.4 L16.8,31.0 L17.4,32.5 L18.0,33.8 L18.6,34.9 L19.2,35.8 L19.8,36.5 L20.4,36.9 L21.0,37.0 L21.6,36.9 L22.2,36.5 L22.8,35.8 L23.4,34.9 L24.0,33.8 L24.6,32.5 L25.2,31.0 L25.8,29.4 L26.4,27.7 L27.0,26.0 L27.6,24.3 L28.2,22.6 L28.8,21.0 L29.4,19.5 L30.0,18.2 L30.6,17.1 L31.2,16.2 L31.8,15.5 L32.4,15.1 L33.0,15.0 L33.6,15.1 L34.2,15.5 L34.8,16.2 L35.4,17.1 L36.0,18.2 L36.6,19.5 L37.2,21.0 L37.8,22.6 L38.4,24.3 L39.0,26.0 L39.6,27.7 L40.2,29.4 L40.8,31.0 L41.4,32.5 L42.0,33.8 L42.6,34.9 L43.2,35.8 L43.8,36.5 L44.4,36.9 L45.0,37.0 L45.6,36.9 L46.2,36.5 L46.8,35.8 L47.4,34.9 L48.0,33.8 L48.6,32.5 L49.2,31.0 L49.8,29.4 L50.4,27.7 L51.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60,26 l-7,-4.5 v9 Z" fill="#d76a10" stroke="#d76a10" stroke-width="1" stroke-linejoin="round"/>
  <path d="M9,30 V52 M33,30 V52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,47 H33 M9,43 v8 M33,43 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="16" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <foreignObject x="40" y="1" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{fotonin taajuus}$</div></foreignObject>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tai aallonpituus}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{fotonin energia}$</div></foreignObject>
  <rect x="78" y="106" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,51)">
  <rect x="2" y="46" width="60" height="11" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3.0,26.0 L3.3,25.4 L3.5,24.8 L3.8,24.2 L4.0,23.6 L4.3,23.2 L4.6,22.8 L4.8,22.4 L5.1,22.2 L5.4,22.0 L5.6,22.0 L5.9,22.0 L6.2,22.2 L6.4,22.4 L6.7,22.8 L6.9,23.2 L7.2,23.6 L7.5,24.2 L7.7,24.8 L8.0,25.4 L8.2,26.0 L8.5,26.6 L8.8,27.2 L9.0,27.8 L9.3,28.4 L9.6,28.8 L9.8,29.2 L10.1,29.6 L10.3,29.8 L10.6,30.0 L10.9,30.0 L11.1,30.0 L11.4,29.8 L11.7,29.6 L11.9,29.2 L12.2,28.8 L12.4,28.4 L12.7,27.8 L13.0,27.2 L13.2,26.6 L13.5,26.0 L13.8,25.4 L14.0,24.8 L14.3,24.2 L14.6,23.6 L14.8,23.2 L15.1,22.8 L15.3,22.4 L15.6,22.2 L15.9,22.0 L16.1,22.0 L16.4,22.0 L16.6,22.2 L16.9,22.4 L17.2,22.8 L17.4,23.2 L17.7,23.6 L18.0,24.2 L18.2,24.8 L18.5,25.4 L18.8,26.0 L19.0,26.6 L19.3,27.2 L19.5,27.8 L19.8,28.4 L20.1,28.8 L20.3,29.2 L20.6,29.6 L20.9,29.8 L21.1,30.0 L21.4,30.0 L21.6,30.0 L21.9,29.8 L22.2,29.6 L22.4,29.2 L22.7,28.8 L22.9,28.4 L23.2,27.8 L23.5,27.2 L23.7,26.6 L24.0,26.0" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,26 L32,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,36.5 L32,42 L27.5,38.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  <circle cx="39" cy="34" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,34 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39,27 L39,6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M36.4,10.8 L39,6 L41.6,10.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{k}$</div></foreignObject>
  <foreignObject x="50" y="30" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="436" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{valo irrottaa elektroneja}$</div></foreignObject>
  <foreignObject x="436" y="70" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{valosähköinen ilmiö}$</div></foreignObject>
  <rect x="436" y="95" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="96.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <path d="M362,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,51)">
  <path d="M18,12 H50 M18,52 H50" fill="none" stroke="#1a4b2e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{y}$</div></foreignObject>
  <foreignObject x="0" y="45" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{a}$</div></foreignObject>
  <path d="M26,15 L26,49" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.6,44.2 L26,49 L23.4,44.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,32 q4,-8 8,0 t8,0 t8,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,32 L63,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,29.4 L63,32 L58.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="36" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="794" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{atomi lähettää tai absorboi}$</div></foreignObject>
  <foreignObject x="794" y="70" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kvanttihyppy}$</div></foreignObject>
  <rect x="794" y="95" width="160" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="96.5" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{y} - E_\text{a}$</div></foreignObject>
  <path d="M720,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,146)">
  <path d="M13,52 L62,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,49.8 L62,52 L58.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,52 L13,4" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M10.8,7.9 L13,4 L15.2,7.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="18.5" y="-1" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="-3.5" y="8" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_0$</div></foreignObject>
  <path d="M13.0,14.0 L14.1,16.7 L15.2,19.3 L16.3,21.7 L17.4,23.8 L18.5,25.9 L19.6,27.8 L20.7,29.5 L21.8,31.1 L22.9,32.7 L24.0,34.1 L25.1,35.3 L26.2,36.6 L27.3,37.7 L28.4,38.7 L29.5,39.7 L30.6,40.6 L31.7,41.4 L32.8,42.1 L33.9,42.9 L35.0,43.5 L36.1,44.1 L37.2,44.7 L38.3,45.2 L39.4,45.7 L40.5,46.2 L41.6,46.6 L42.7,47.0 L43.8,47.3 L44.9,47.7 L46.0,48.0 L47.1,48.3 L48.2,48.6 L49.3,48.8 L50.4,49.0 L51.5,49.2 L52.6,49.4 L53.7,49.6 L54.8,49.8 L55.9,50.0 L57.0,50.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ydin hajoaa ajan kuluessa}$</div></foreignObject>
  <foreignObject x="78" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hajoamislaki}$</div></foreignObject>
  <rect x="78" y="190" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="191.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,146)">
  <circle cx="11" cy="28" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="21" cy="24" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="16" cy="37" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="27" cy="33" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="6" cy="38" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="24" cy="44" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="13" cy="47" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <path d="M34,27 L55,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,11.0 L55,10 L52.9,15.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,34 L60,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,31.4 L60,34 L55.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,40.5 L55,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.7,51.0 L55,56 L49.5,55.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="3" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="38" y="49" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="436" y="154" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{montako hajoamista sekunnissa}$</div></foreignObject>
  <foreignObject x="436" y="179" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{aktiivisuus}$</div></foreignObject>
  <rect x="578" y="177" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="582" y="178.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <path d="M362,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,146)">
  <circle cx="13" cy="27" r="12" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="20" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m_1$</div></foreignObject>
  <path d="M28,27 L37,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="47" cy="15" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="47" cy="39" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M44,55 q2.5,-6 5,0 t5,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,55 L63,55" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,52.4 L63,55 L58.2,57.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  <foreignObject x="3" y="45" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta m$</div></foreignObject>
  </g>
  <foreignObject x="794" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ydinreaktion massaero}$</div></foreignObject>
  <foreignObject x="794" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{vapautuva energia}$</div></foreignObject>
  <rect x="794" y="190" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="191.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <path d="M720,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,230)">
  <path d="M4,12 L28,12" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round"/>
  <path d="M21.0,8.2 L28,12 L21.0,15.8" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="4" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M4,32 L46,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,29.4 L46,32 L41.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="24" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\beta$</div></foreignObject>
  <path d="M4.0,52.0 L4.4,50.8 L4.8,49.7 L5.3,48.7 L5.7,47.9 L6.1,47.3 L6.5,47.0 L7.0,47.0 L7.4,47.3 L7.8,47.9 L8.2,48.7 L8.7,49.7 L9.1,50.9 L9.5,52.1 L9.9,53.3 L10.4,54.4 L10.8,55.4 L11.2,56.2 L11.7,56.7 L12.1,57.0 L12.5,56.9 L12.9,56.6 L13.3,56.0 L13.8,55.2 L14.2,54.2 L14.6,53.1 L15.1,51.9 L15.5,50.7 L15.9,49.5 L16.3,48.6 L16.8,47.8 L17.2,47.3 L17.6,47.0 L18.0,47.1 L18.4,47.4 L18.9,48.0 L19.3,48.8 L19.7,49.9 L20.1,51.0 L20.6,52.2 L21.0,53.4 L21.4,54.5 L21.9,55.5 L22.3,56.2 L22.7,56.8 L23.1,57.0 L23.6,56.9 L24.0,56.6 L24.4,56.0 L24.8,55.1 L25.2,54.1 L25.7,52.9 L26.1,51.7 L26.5,50.5 L26.9,49.4 L27.4,48.5 L27.8,47.7 L28.2,47.2 L28.6,47.0 L29.1,47.1 L29.5,47.5 L29.9,48.1 L30.4,48.9 L30.8,50.0 L31.2,51.1 L31.6,52.4 L32.0,53.5 L32.5,54.6 L32.9,55.6 L33.3,56.3 L33.8,56.8 L34.2,57.0 L34.6,56.9 L35.0,56.5 L35.5,55.9 L35.9,55.0 L36.3,53.9 L36.7,52.8 L37.1,51.6 L37.6,50.4 L38.0,49.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,52 L46,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,49.4 L46,52 L41.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="44" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\gamma$</div></foreignObject>
  </g>
  <foreignObject x="78" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{säteilyn laji otetaan huomioon}$</div></foreignObject>
  <foreignObject x="78" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ekvivalenttiannos}$</div></foreignObject>
  <rect x="78" y="274" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="275.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <path d="M4,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,230)">
  <circle cx="6" cy="26" r="4.5" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M13.1,22.2 L55.4,-0.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.0,26.0 L62.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13.1,29.8 L55.4,52.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27.2,14.7 A24,24 0 0 1 27.2,37.3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M48.4,3.5 A48,48 0 0 1 48.4,48.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,31 V60" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 2"/>
  <path d="M6,53 H30 M30,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="54" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="43" y="49" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$2r$</div></foreignObject>
  </g>
  <foreignObject x="436" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{etäisyys lähteestä muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pistemäinen lähde}$</div></foreignObject>
  <rect x="436" y="274" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="275.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <path d="M362,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,230)">
  <rect x="22" y="6" width="20" height="40" rx="2" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M1,26 L20,26" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round"/>
  <path d="M12.1,21.7 L20,26 L12.1,30.3" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44,26 L62,26" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,23.4 L62,26 L57.2,28.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="2" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_0$</div></foreignObject>
  <foreignObject x="50" y="5" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M22,53 H42 M22,49 v8 M42,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="47" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="794" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{säteily läpäisee aineen}$</div></foreignObject>
  <foreignObject x="794" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heikeneminen}$</div></foreignObject>
  <rect x="794" y="274" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="275.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu d}$</div></foreignObject>
  <path d="M720,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Kokeen moderni fysiikka -tehtävässä kannattaa ensin kysyä, mitä yksi hiukkanen tekee. Mikä on yhden fotonin energia? Mikä siirtymä tai hajoaminen tapahtuu? Mitkä luvut säilyvät eli pysyvät samoina? Vasta sitten lasketaan, kuinka monta fotonia tai ydintä on. Näin saadaan teho, aktiivisuus tai annos.

Nyt voimme vastata alun kysymykseen. Kasvivalon punaisen fotonin ($660\,\text{nm}$) energia on $E = \tfrac{hc}{\lambda} \approx 1{,}9\,\text{eV}$. Se on paljon vähemmän kuin vesimolekyylin ionisaatioenergia $12{,}6\,\text{eV}$. Ionisaatioenergia on energia, joka tarvitaan elektronin irrottamiseen. Suurempi teho tuo vain enemmän samanlaisia fotoneja, eikä yksikään niistä irrota elektronia. Hammasröntgenin fotonin energia on noin $60\,\text{keV}$. Se on yli $30\,000$-kertainen. Siksi jo yksi fotoni voi ionisoida ja vaurioittaa DNA:ta.

<svg data-fig="fotonit" viewBox="0 0 600 392" role="img" aria-label="Kaavakuva: energia-akseli logaritmisessa mittakaavassa. Akselilla on fotonin energia elektronivoltteina kymmenesosasta kymmeneen miljoonaan. Jokainen jakoväli on kymmenkertainen edelliseen verrattuna. Näkyvä valo on kapea värikaista 1,7–3,3 elektronivolttia. Punaisen LED-valon fotoni on 1,9 elektronivolttia. Katkoviiva kohdassa 12,6 elektronivolttia on vesimolekyylin ionisaatioenergia. Viivan vasemmalla puolella fotoni ei ionisoi vettä, oikealla puolella se ionisoi. Hammasröntgenin fotoni, noin 60 kiloelektronivolttia, ja cesium-137:n gammafotoni, 662 kiloelektronivolttia, ovat kaukana oikealla. Akselin alla on hakasulkeet. Atomin elektronien energiatasojen erot ovat elektronivolttien luokkaa. Ytimen tasojen erot ovat kilo- ja megaelektronivolttien luokkaa." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy9mo-vis" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c92a2a"/><stop offset="0.35" stop-color="#e8590c"/><stop offset="0.6" stop-color="#2b8a3e"/><stop offset="1" stop-color="#1971c2"/></linearGradient></defs>
  <rect x="184" y="92" width="374" height="104" fill="#f2a69c" fill-opacity="0.28"/>
  <rect x="130.5" y="182" width="18" height="28" fill="url(#fy9mo-vis)" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="40" y1="196" x2="576" y2="196" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M588,196 L575,202 L575,190 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="54" y1="196" x2="54" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="116" y1="196" x2="116" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="106" y="211.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="178" y1="196" x2="178" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="240" y1="196" x2="240" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="217.5" y="211.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10^{2}$</div></foreignObject>
  <line x1="302" y1="196" x2="302" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="364" y1="196" x2="364" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="341.5" y="211.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10^{4}$</div></foreignObject>
  <line x1="426" y1="196" x2="426" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="488" y1="196" x2="488" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="465.5" y="211.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10^{6}$</div></foreignObject>
  <line x1="550" y1="196" x2="550" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="514" y="161.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$E\ (\text{eV})$</div></foreignObject>
  <line x1="184" y1="48" x2="184" y2="212" stroke="#1f2933" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 6"/>
  <foreignObject x="192" y="13.5" width="370" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{veden ionisaatioenergia } 12{,}6\,\text{eV}$</div></foreignObject>
  <foreignObject x="50" y="55.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\text{ei ionisoi}$</div></foreignObject>
  <foreignObject x="198" y="55.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\text{ionisoi}$</div></foreignObject>
  <line x1="133" y1="182" x2="133" y2="160" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="133" cy="182" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="12" y="97.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{punainen LED}$</div></foreignObject>
  <foreignObject x="12" y="127.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$1{,}9\,\text{eV}$</div></foreignObject>
  <line x1="412" y1="196" x2="412" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="412" cy="196" r="7.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="350.5" y="89.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{röntgen}$</div></foreignObject>
  <foreignObject x="356.5" y="119.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$60\,\text{keV}$</div></foreignObject>
  <line x1="477" y1="196" x2="477" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="477" cy="196" r="7.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="464" y="89.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{gamma}$</div></foreignObject>
  <foreignObject x="451.5" y="119.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$662\,\text{keV}$</div></foreignObject>
  <path d="M116,254 V262 H240 V254" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="74" y="271.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{elektronien tasot}$</div></foreignObject>
  <path d="M364,254 V262 H550 V254" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="384.5" y="271.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{ytimen tasot}$</div></foreignObject>
  <foreignObject x="124.5" y="311.5" width="258" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{näkyvä valo } 1{,}7\text{–}3{,}3\,\text{eV}$</div></foreignObject>
  <foreignObject x="330" y="347.5" width="258" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{logaritminen asteikko}$</div></foreignObject>
</svg>

## Kaava: Fotonit, ydin ja säteily

### Fotoni ja atomi

```kaavat
fotonin energia :: E = hf = \frac{hc}{\lambda}
hf = W + E_\text{k,max}
hf = E_\text{y} - E_\text{a}
fotonin liikemäärä :: p = \frac{E}{c} = \frac{h}{\lambda}
```

Kaavoissa $h = 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$ on Planckin vakio, $f$ taajuus ja $\lambda$ aallonpituus. $W$ on metallin irrotustyö eli energia, joka tarvitaan elektronin irrottamiseen metallista. $E_\text{k,max}$ on irtoavan elektronin suurin liike-energia. $E_\text{y}$ on ylemmän ja $E_\text{a}$ alemman energiatilan energia, ja $p$ on fotonin liikemäärä. Elektroneja irtoaa vain, kun $hf \geq W$. Atomi absorboi eli ottaa vastaan vain fotonin, jonka energia on täsmälleen tasojen erotus. Poikkeus on fotoni, joka ionisoi atomin. Vedyllä $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$. LEDin kynnysjännitteellä $eU_\text{k} \approx hf$. Muunnokset: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$ ja $hc \approx 1240\,\text{eV}\,\text{nm}$.

```pysahdy
Irtoaako metallista elektroneja, jos fotonin energia $hf$ on pienempi kuin irrotustyö $W$?
---
Ei irtoa. Elektroneja irtoaa vain, kun $hf \geq W$.
```

### Ydin ja hajoaminen

```kaavat
hajoamislaki :: N = N_0 e^{-\lambda t}
aktiivisuus :: A = \lambda N
hajoamisvakio :: \lambda = \frac{\ln 2}{T_{1/2}}
ydinreaktion massaero :: \Delta m = m_\text{lähtöaineet} - m_\text{tuotteet}
ydinreaktiossa vapautuva energia :: E = \Delta m c^2
```

Kaavoissa $N$ on niiden ytimien määrä, jotka eivät ole vielä hajonneet hetkellä $t$. $N_0$ on ytimien määrä alussa. $T_{1/2}$ on puoliintumisaika, $A$ aktiivisuus ($\text{Bq}$) ja $\lambda$ hajoamisvakio. $\Delta m$ on massaero eli se massa, joka häviää reaktiossa, ja $E$ on reaktiossa vapautuva energia. Koska $e^{-\lambda T_{1/2}} = \tfrac12$, hajoamislain voi kirjoittaa myös muodossa $N = N_0 \left(\tfrac12\right)^{t/T_{1/2}}$. Sama laki pätee aktiivisuudelle: $A = A_0 e^{-\lambda t}$. Hajoamisyhtälössä massaluku ja varausluku säilyvät. Alfahajoamisessa $Z$ pienenee kahdella ja $A$ neljällä. Beeta miinus -hajoamisessa $Z$ kasvaa yhdellä. Hajoamislaki kuvaa suurta ydinjoukkoa. Sidosenergia on $E_\text{B} = \Delta m\,c^2$, ja $1\,\text{u} = 931{,}5\,\tfrac{\text{MeV}}{c^2}$. Fissio ja fuusio vapauttavat energiaa, koska tuotteiden sidosenergia nukleonia kohti on suurempi.

```pysahdy
Kuinka suuri osa ytimistä ei ole vielä hajonnut ajan $2T_{1/2}$ kuluttua?
---
Hajoamislaki on $N = N_0 \left(\tfrac12\right)^{t/T_{1/2}}$. Siitä saadaan $N = N_0 \left(\tfrac12\right)^{2} = \tfrac14 N_0$. Jäljellä on neljäsosa.
```

<svg data-fig="puolitus" viewBox="0 0 600 380" role="img" aria-label="Kuvaaja mittakaavassa: jäljellä oleva osuus puoliintumisaikojen tai puoliintumispaksuuksien lukumäärän n funktiona, kun n on nollasta viiteen. Käyrä alkaa arvosta 1 ja laskee koko ajan loivemmin. Katkoviivat näyttävät, että n = 1 antaa puolet, n = 2 neljäsosan ja n = 3 kahdeksasosan. Käyrä lähestyy nollaa, mutta se ei saavuta nollaa. Hajoamisella ja gammasäteilyn vaimenemisella ei siis ole loppupistettä." style="max-width:100%;font-size:26px">
  <line x1="174" y1="312" x2="174" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="312" x2="248" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="322" y1="312" x2="322" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="396" y1="312" x2="396" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="470" y1="312" x2="470" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="281" x2="470" y2="281" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="249.5" x2="470" y2="249.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="218" x2="470" y2="218" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="187" x2="470" y2="187" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="156" x2="470" y2="156" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="124.5" x2="470" y2="124.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="93" x2="470" y2="93" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="62" x2="470" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="312" x2="484" y2="312" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,312 L483,318 L483,306 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="313" x2="100" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,36 L106,49 L94,49 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="174" y1="312" x2="174" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="163" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$1$</div></foreignObject>
  <line x1="248" y1="312" x2="248" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="237" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$2$</div></foreignObject>
  <line x1="322" y1="312" x2="322" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="311" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$3$</div></foreignObject>
  <line x1="396" y1="312" x2="396" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="385" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$4$</div></foreignObject>
  <line x1="470" y1="312" x2="470" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="459" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$5$</div></foreignObject>
  <line x1="93" y1="281" x2="100" y2="281" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="249.5" x2="100" y2="249.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="234" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$\tfrac14$</div></foreignObject>
  <line x1="93" y1="218" x2="100" y2="218" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="187" x2="100" y2="187" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="171.5" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$\tfrac12$</div></foreignObject>
  <line x1="93" y1="156" x2="100" y2="156" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="124.5" x2="100" y2="124.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="93" x2="100" y2="93" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="62" x2="100" y2="62" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="66" y="46.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$1$</div></foreignObject>
  <foreignObject x="68" y="316.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$0$</div></foreignObject>
  <foreignObject x="502" y="296.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$n$</div></foreignObject>
  <foreignObject x="90" y="4.5" width="134" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$N/N_0,\ I/I_0$</div></foreignObject>
  <polyline points="100,62 103,69 106,76 109,82.5 112.5,89.5 115.5,95.5 118.5,102 121.5,108 124.5,113.5 128,119 131,124.5 134,130 137,135 140,140.5 143,145 146,150 149.5,154.5 152.5,159 155.5,163.5 158.5,167.5 161.5,171.5 165,175.5 168,179.5 171,183.5 174,187 177,190.5 180,194 183,197.5 186.5,200.5 189.5,204 192.5,207 195.5,210 198.5,213 202,215.5 205,218.5 208,221 211,223.5 214,226 217,228.5 220,231 223.5,233.5 226.5,235.5 229.5,237.5 232.5,240 235.5,242 239,244 242,246 245,247.5 248,249.5 251,251.5 254,253 257,254.5 260.5,256.5 263.5,258 266.5,259.5 269.5,261 272.5,262.5 276,264 279,265 282,266.5 285,268 288,269 291,270.5 294,271.5 297.5,272.5 300.5,273.5 303.5,275 306.5,276 309.5,277 313,278 316,279 319,280 322,281 325,281.5 328,282.5 331,283.5 334.5,284 337.5,285 340.5,285.5 343.5,286.5 346.5,287 350,288 353,288.5 356,289.5 359,290 362,290.5 365,291 368,291.5 371.5,292.5 374.5,293 377.5,293.5 380.5,294 383.5,294.5 387,295 390,295.5 393,296 396,296.5 399,297 402,297.5 405,297.5 408.5,298 411.5,298.5 414.5,299 417.5,299 420.5,299.5 424,300 427,300.5 430,300.5 433,301 436,301.5 439,301.5 442,302 445.5,302 448.5,302.5 451.5,302.5 454.5,303 457.5,303 461,303.5 464,303.5 467,304 470,304" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="174" y1="187" x2="174" y2="312" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="187" x2="174" y2="187" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="174" cy="187" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="248" y1="249.5" x2="248" y2="312" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="249.5" x2="248" y2="249.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="248" cy="249.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="322" y1="281" x2="322" y2="312" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="281" x2="322" y2="281" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="322" cy="281" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="100" cy="62" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="336" y="252" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\tfrac18$</div></foreignObject>
  <foreignObject x="277.5" y="79" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$n = t/T_{1/2}$</span></div></foreignObject>
  <foreignObject x="277.5" y="110" width="149" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\text{tai}\ n = d/d_{1/2}$</span></div></foreignObject>
</svg>

### Säteily ja annos

```kaavat
D = \frac{E}{m}
ekvivalenttiannos :: H = w_\text{R} D
+ H = \dot{H} t
heikennyslaki :: I = I_0 e^{-\mu d}
```

Kaavoissa $D$ on absorboitunut annos ($\text{Gy}$), $E$ absorboitunut energia ja $m$ kudoksen massa. $H$ on ekvivalenttiannos ($\text{Sv}$). $w_\text{R}$ on säteilyn painotuskerroin: alfa $20$, beeta ja gamma $1$. Heikennyslaissa $I_0$ on säteilyn intensiteetti, kun säteily tulee väliaineen pintaan, ja $I$ on intensiteetti, kun säteily on mennyt väliaineen läpi. $\mu$ on vaimennuskerroin (heikennyskerroin, $1/\text{m}$) ja $d$ väliaineen paksuus. Puoliintumispaksuus on $d_{1/2} = \tfrac{\ln 2}{\mu}$. Puoliintumispaksuus koskee fotonisäteilyä, koska alfa- ja beetasäteilyllä on kantama eli matka, jonka jälkeen ne pysähtyvät. Galaksien etääntymisnopeus on $v = H_0 d$, missä $d$ on galaksin etäisyys. Pienellä punasiirtymällä $v = cz$.

**Annosnopeus** $\dot{H}$ ($\text{Sv/h}$) on ekvivalenttiannos aikayksikköä kohti. $t$ on aika, jonka kuluessa annos kertyy. Kaavassa $H = \dot{H} t$ annosnopeus pysyy koko ajan samana. Annosnopeus pienenee suojan takana näin: $\dot{H} = \dot{H}_0 \left(\tfrac12\right)^{d/d_{1/2}}$. Kaava $H = \dot{H} t$ on lisätietoa. Sitä ei ole MAFY-taulukoissa. Kokeessa kaava annetaan tehtävässä, jos sitä tarvitaan.

Pistemäinen lähde säteilee tasaisesti joka suuntaan. Ilma ei vaimenna eli heikennä säteilyä. Etäisyydellä $r_1$ ($\text{m}$) lähteestä annosnopeus on $\dot{H}_1$. Etäisyydellä $r_2$ annosnopeus on $\dot{H}_2$.

<svg data-fig="pallo" viewBox="0 0 530 372" role="img" aria-label="Kaavakuva, ei lukuarvoja. Vasemmalla on pistelähde. Säteily lähtee siitä tasaisesti joka suuntaan. Lähteen ympärillä on kaksi pallon pintaa. Lähempi pinta on etäisyydellä r 1 ja kauempi pinta etäisyydellä r 2. Lähteestä lähtevä säteilykeila osuu molempiin pintoihin. Kauempana sama säteily jakautuu suuremmalle alalle. Lähemmän pinnan kohdalla annosnopeus on H piste 1. Kauemman pinnan kohdalla annosnopeus on H piste 2." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-moderni-pallo.webp" x="-1.1" y="0" width="532.7" height="379.5" preserveAspectRatio="none"/>
  <foreignObject x="125" y="120" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r_1$</div></foreignObject>
  <foreignObject x="149.5" y="233" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r_2$</div></foreignObject>
  <foreignObject x="3.5" y="210.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{pistelähde}$</div></foreignObject>
  <foreignObject x="254" y="170.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\dot{H}_1$</div></foreignObject>
  <foreignObject x="424" y="170.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\dot{H}_2$</div></foreignObject>
  <foreignObject x="205.5" y="8.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{pallon pinta}$</div></foreignObject>
</svg>

```johda
Pistemäinen lähde säteilee tasaisesti joka suuntaan. Annosnopeus on $\dot{H}_1$ etäisyydellä $r_1$. Johda annosnopeus $\dot{H}_2$ etäisyydellä $r_2$.
---
Lähde säteilee tehon $P$ tasaisesti joka suuntaan. Etäisyydellä $r$ säteily on jakautunut pallon pinnalle. Pallon pinnan ala on $A = 4\pi r^2$. Intensiteetti on teho pinta-alaa kohti:

$$I = \frac{P}{A} = \frac{P}{4\pi r^2}$$

Annosnopeus on verrannollinen intensiteettiin. Kun intensiteetti on suurempi, kudokseen tulee aikayksikössä enemmän säteilyenergiaa. Muodostetaan annosnopeuksien suhde. Silloin $P$ ja $4\pi$ supistuvat:

$$\frac{\dot{H}_2}{\dot{H}_1} = \frac{I_2}{I_1} = \frac{P/(4\pi r_2^2)}{P/(4\pi r_1^2)} = \frac{r_1^2}{r_2^2}$$

Ratkaistaan $\dot{H}_2$:

$$\dot{H}_2 = \dot{H}_1 \left(\frac{r_1}{r_2}\right)^2$$

Kun etäisyys kaksinkertaistuu, annosnopeus pienenee neljäsosaan.
```

## Yleisiä virheitä {Virheet}

- **Kirkkaampi valo, energisemmät fotonit.** Intensiteetti kertoo, kuinka monta fotonia on. Yhden fotonin energia riippuu taajuudesta.
- **Fotoni kantaa tason energian.** Fotonin energia on tasojen erotus $E_\text{y} - E_\text{a}$, ei $|E_n|$.
- **Elektronivoltit kaavaan, jossa $h$ on yksikössä $\text{J}\,\text{s}$.** Muunna ensin: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.
- **Kaksi puoliintumisaikaa hajottaa kaiken.** Kahden puoliintumisajan jälkeen jäljellä on neljäsosa. Jokainen puoliintumisaika puolittaa sen, mitä on jäljellä.
- **Massaluku ja massa sekaisin.** Massaluku säilyy, mutta massa pienenee, kun energiaa vapautuu.
- **Taustaa ei vähennetä.** Taustasäteily vähennetään pulssimäärästä ennen kuin lasketaan suhteita.
- **Etäisyyden kaksinkertaistus puolittaa.** Pistemäisen lähteen annosnopeus pienenee neljäsosaan.

## Kertaa tarvittaessa {Kertaa}

- Fotoni ja atomi: [*Valosähköinen ilmiö ja fotoni*](fy8-1.html), [*Spektrit paljastavat atomin energiatasot*](fy8-2.html), [*Vetyatomin energiatasot ja Bohrin malli*](fy8-3.html), [*Valo ja elektroni aaltoina ja hiukkasina*](fy8-4.html) ja [*Aaltomekaaninen atomimalli ja orbitaalit*](fy8-5.html).
- Sovellukset: [*LEDin valo ja Planckin vakion mittaaminen*](fy8-6.html) ja [*Laser ja kvanttirakenteet*](fy8-7.html).
- Ydin: [*Atomiydin ja radioaktiivinen hajoaminen*](fy8-8.html), [*Hajoamislaki ja puoliintumisaika*](fy8-9.html), [*Massavaje ja ytimen sidosenergia*](fy8-10.html) ja [*Fissio, fuusio ja ydinvoima*](fy8-11.html).
- Säteily: [*Ionisoiva säteily ja elimistö*](fy8-12.html), [*Säteilyannos ja säteilyturvallisuus Suomessa*](fy8-13.html) ja [*Säteily lääketieteessä ja teknologiassa*](fy8-14.html).
- Hiukkaset ja maailmankaikkeus: [*Standardimalli: perushiukkaset ja vuorovaikutukset*](fy8-15.html) ja [*Maailmankaikkeuden kehitys*](fy8-16.html).

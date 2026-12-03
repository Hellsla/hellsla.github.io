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

<svg data-fig="kartta" viewBox="0 0 380 2180" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Katso ensin, mikä suure tehtävässä annetaan, ja sitten, mikä tunnusmerkki sopii. Jokaisen tunnusmerkin alla on kuva. Fotonin taajuus tai aallonpituus: fotonin energia on Planckin vakio kertaa taajuus. Kuvassa on valoaalto, jonka aallonpituus lambda on merkitty ja jonka fotonin energia on h f. Valo irrottaa elektroneja: valosähköisessä ilmiössä fotonin energia on irrotustyö plus elektronin suurin liike-energia. Kuvassa valo osuu metallilevyyn ja levystä irtoaa elektroni, jolla on liike-energia E k. Atomi lähettää tai absorboi: kvanttihyppy, fotonin energia on ylemmän ja alemman energiatason erotus. Kuvassa on kaksi energiatasoa, E y ja E a, ja tasojen välillä lähtee fotoni, jonka energia on h f. Ydin hajoaa ajan kuluessa: hajoamislaki, jäljellä oleva määrä on alkumäärä kertaa e potenssiin miinus hajoamisvakio kertaa aika. Kuvassa on laskeva eksponenttikäyrä, joka alkaa arvosta N nolla. Montako hajoamista sekunnissa: aktiivisuus on hajoamisvakio kertaa ytimien määrä. Kuvassa on joukko ytimiä, N kappaletta, ja niistä lähtee säteilyä, aktiivisuus A. Ydinreaktion massaero: vapautuva energia on massaero kertaa valonnopeuden neliö. Kuvassa massa m yksi muuttuu kahdeksi kevyemmäksi hiukkaseksi, massaero on delta m, ja energiaa E vapautuu. Säteilyn laji otetaan huomioon: ekvivalenttiannos on säteilyn painokerroin kertaa absorboitunut annos. Kuvassa on kolme erilaista säteilyä, alfa, beeta ja gamma. Etäisyys lähteestä muuttuu: pistemäisen lähteen annosnopeus on kääntäen verrannollinen etäisyyden neliöön. Kuvassa pistemäinen lähde lähettää säteilyä kaikkiin suuntiin ja etäisyydet r ja kaksi r on merkitty. Säteily läpäisee aineen: heikennyslaki, intensiteetti on alkuintensiteetti kertaa e potenssiin miinus heikennyskerroin kertaa paksuus. Kuvassa leveä säteilykeila I nolla heikkenee ainekerroksen, paksuus x, läpi kapeammaksi keilaksi I." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2068" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{mikä suure annetaan? sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{fotonin taajuus tai aallonpituus}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{fotonin energia}$</div></foreignObject>
  <rect x="262" y="142" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="145" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <path d="M10,37 L11,35 L12,32.5 L12.5,30.5 L13.5,29 L14.5,27.5 L15.5,26 L16.5,25.5 L17,25 L18,25 L19,25.5 L20,26.5 L21,28 L21.5,29.5 L22.5,31 L23.5,33.5 L24.5,35.5 L25.5,38 L26,40 L27,42 L28,44 L29,45.5 L30,47 L30.5,48 L31.5,49 L32.5,49 L33.5,49 L34.5,48 L35,47 L36,45.5 L37,44 L38,42 L39,40 L39.5,38 L40.5,35.5 L41.5,33.5 L42.5,31 L43.5,29.5 L44,28 L45,26.5 L46,25.5 L47,25 L48,25 L48.5,25.5 L49.5,26 L50.5,27.5 L51.5,29 L52.5,30.5 L53,32.5 L54,35 L55,37 L56,39 L57,41.5 L57.5,43.5 L58.5,45 L59.5,46.5 L60.5,48 L61.5,48.5 L62,49 L63,49 L64,48.5 L65,47.5 L66,46 L66.5,44.5 L67.5,43 L68.5,40.5 L69.5,38.5 L70.5,36 L71,34 L72,32 L73,30 L74,28.5 L75,27 L75.5,26 L76.5,25 L77.5,25 L78.5,25 L79.5,26 L80,27 L81,28.5 L82,30 L83,32 L84,34 L84.5,36 L85.5,38.5 L86.5,40.5 L87.5,43 L88.5,44.5 L89,46 L90,47.5 L91,48.5 L92,49 L93,49 L93.5,48.5 L94.5,48 L95.5,46.5 L96.5,45 L97.5,43.5 L98,41.5 L99,39 L100,37" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M112,37 l-10,-6 l0,12 z" fill="#1971c2" stroke-linejoin="round"/>
  <line x1="10" y1="62" x2="40" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="10" y1="58" x2="10" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="40" y1="58" x2="40" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="18" y="55.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\lambda$</div></foreignObject>
  <foreignObject x="114" y="13.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$hf$</div></foreignObject>
  </g>
  <line x1="14" y1="439" x2="30" y2="439" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{valo irrottaa elektroneja}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{valosähköinen ilmiö}$</div></foreignObject>
  <rect x="44" y="392" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="395" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <rect x="40" y="424" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,428) scale(1.6)">
  <rect x="6" y="52" width="132" height="12" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="14" y1="64" x2="9" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="28" y1="64" x2="23" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="42" y1="64" x2="37" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="56" y1="64" x2="51" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="70" y1="64" x2="65" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="64" x2="79" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="98" y1="64" x2="93" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="112" y1="64" x2="107" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="126" y1="64" x2="121" y2="70" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M14,20 L14.5,19 L15,18.5 L15.5,18 L16,17 L16,16.5 L16.5,16 L17,15.5 L17.5,15.5 L18,15 L18.5,15 L19,15 L19.5,15 L19.5,15.5 L20,16 L20.5,16.5 L21,17 L21.5,17.5 L22,18 L22.5,19 L23,19.5 L23,20.5 L23.5,21 L24,22 L24.5,22.5 L25,23 L25.5,24 L26,24 L26.5,24.5 L27,25 L27,25 L27.5,25 L28,25 L28.5,24.5 L29,24.5 L29.5,24 L30,23.5 L30.5,23 L30.5,22 L31,21.5 L31.5,20.5 L32,20 L32.5,19 L33,18.5 L33.5,17.5 L34,17 L34,16.5 L34.5,16 L35,15.5 L35.5,15.5 L36,15 L36.5,15 L37,15 L37.5,15 L38,15.5 L38,16 L38.5,16.5 L39,17 L39.5,17.5 L40,18 L40.5,19 L41,19.5 L41.5,20.5 L41.5,21 L42,22 L42.5,22.5 L43,23.5 L43.5,24 L44,24.5 L44.5,24.5 L45,25 L45,25 L45.5,25 L46,25 L46.5,24.5 L47,24.5 L47.5,24 L48,23.5 L48.5,23 L49,22 L49,21.5 L49.5,20.5 L50,20 L50.5,19 L51,18.5 L51.5,17.5 L52,17 L52.5,16.5 L52.5,16 L53,15.5 L53.5,15 L54,15 L54.5,15 L55,15 L55.5,15 L56,15.5 L56,16 L56.5,16.5 L57,17 L57.5,17.5 L58,18.5" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round"/>
  <path d="M58,20 l-7,-4 l0,8 z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="22" y="-0.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$hf$</div></foreignObject>
  <circle cx="96" cy="40" r="6" fill="#d0e6fb" stroke="#1971c2" stroke-width="2"/>
  <line x1="93" y1="40" x2="99" y2="40" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="33" x2="96" y2="9" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="8" x2="100.5" y2="16" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="96" y1="8" x2="91.5" y2="16" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="104" y="3.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$E_\text{k}$</div></foreignObject>
  <foreignObject x="118" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$W$</div></foreignObject>
  </g>
  <line x1="14" y1="691" x2="30" y2="691" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="572" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="582.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{atomi lähettää tai absorboi}$</div></foreignObject>
  <line x1="40" y1="612" x2="362" y2="612" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="618" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kvanttihyppy}$</div></foreignObject>
  <rect x="44" y="644" width="160" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="647" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{y} - E_\text{a}$</div></foreignObject>
  <rect x="40" y="676" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,680) scale(1.6)">
  <line x1="30" y1="14" x2="100" y2="14" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <foreignObject x="2" y="7.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$E_\text{y}$</div></foreignObject>
  <line x1="30" y1="54" x2="100" y2="54" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <foreignObject x="2" y="47.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$E_\text{a}$</div></foreignObject>
  <line x1="54" y1="16" x2="54" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="54" y1="52" x2="49.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="54" y1="52" x2="58.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <path d="M76,16 Q84,24 76,34 Q68,44 76,52" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M76,52 l-4,-8 l8,0 z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="90" y="27.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$hf$</div></foreignObject>
  </g>
  <line x1="14" y1="928" x2="30" y2="928" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="824" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="834.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ydin hajoaa ajan kuluessa}$</div></foreignObject>
  <line x1="40" y1="864" x2="362" y2="864" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="870" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hajoamislaki}$</div></foreignObject>
  <rect x="222" y="868" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="226" y="871" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <rect x="40" y="898" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,902) scale(1.6)">
  <line x1="20" y1="62" x2="133" y2="62" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="134" y1="62" x2="126" y2="66.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="134" y1="62" x2="126" y2="57.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="62" x2="20" y2="7" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="20" y1="6" x2="24.5" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="6" x2="15.5" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="119" y="64.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$t$</div></foreignObject>
  <foreignObject x="25" y="-2.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$N$</div></foreignObject>
  <path d="M20,12 L22,14.5 L23.5,17 L25.5,19.5 L27,21.5 L29,23.5 L31,25.5 L32.5,27.5 L34.5,29.5 L36,31 L38,32.5 L40,34 L41.5,35.5 L43.5,37 L45,38.5 L47,39.5 L49,40.5 L50.5,42 L52.5,43 L54,44 L56,45 L58,45.5 L59.5,46.5 L61.5,47.5 L63,48 L65,49 L67,49.5 L68.5,50 L70.5,51 L72,51.5 L74,52 L76,52.5 L77.5,53 L79.5,53.5 L81,54 L83,54.5 L85,54.5 L86.5,55 L88.5,55.5 L90,56 L92,56 L94,56.5 L95.5,56.5 L97.5,57 L99,57 L101,57.5 L103,57.5 L104.5,58 L106.5,58 L108,58.5 L110,58.5 L112,58.5 L113.5,59 L115.5,59 L117,59 L119,59.5 L121,59.5 L122.5,59.5 L124.5,59.5 L126,60 L128,60" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="-4" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$N_0$</div></foreignObject>
  </g>
  <line x1="14" y1="1150" x2="30" y2="1150" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1046" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1056.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{montako hajoamista sekunnissa}$</div></foreignObject>
  <line x1="40" y1="1086" x2="362" y2="1086" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1092" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{aktiivisuus}$</div></foreignObject>
  <rect x="252" y="1090" width="110" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="256" y="1093" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <circle cx="46" cy="30" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="56" cy="36" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="50" cy="44" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="62" cy="28" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="62" cy="46" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="70" cy="38" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="40" cy="40" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="58" cy="52" r="3.4" fill="#d0e6fb" stroke="#1971c2" stroke-width="1.5"/>
  <line x1="82" y1="29" x2="119" y2="14.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="120" y1="14" x2="114" y2="21" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="120" y1="14" x2="111" y2="12.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="37" x2="125" y2="37" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="126" y1="37" x2="118" y2="41.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="126" y1="37" x2="118" y2="32.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="45" x2="119" y2="59.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="120" y1="60" x2="111" y2="61.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="120" y1="60" x2="114" y2="53" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="12" y="55.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$N$</div></foreignObject>
  <foreignObject x="130" y="45.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$A$</div></foreignObject>
  </g>
  <line x1="14" y1="1372" x2="30" y2="1372" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ydinreaktion massaero}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{vapautuva energia}$</div></foreignObject>
  <rect x="242" y="1312" width="120" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="246" y="1315" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <rect x="40" y="1342" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1346) scale(1.6)">
  <circle cx="32" cy="37" r="15" fill="#d0e6fb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="21" y="30.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_1$</div></foreignObject>
  <line x1="56" y1="37" x2="75" y2="37" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="37" x2="68" y2="41.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="37" x2="68" y2="32.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <circle cx="94" cy="28" r="8" fill="#d0e6fb" stroke="#1f2933" stroke-width="2"/>
  <circle cx="94" cy="48" r="8" fill="#d0e6fb" stroke="#1f2933" stroke-width="2"/>
  <path d="M108,30 Q114,24 120,30 T132,30" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="118" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$E$</div></foreignObject>
  <foreignObject x="83" y="59.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta m$</div></foreignObject>
  </g>
  <line x1="14" y1="1609" x2="30" y2="1609" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1490" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1500.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{säteilyn laji otetaan huomioon}$</div></foreignObject>
  <line x1="40" y1="1530" x2="362" y2="1530" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1536" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{ekvivalenttiannos}$</div></foreignObject>
  <rect x="44" y="1562" width="110" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1565" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <line x1="10" y1="18" x2="33" y2="18" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M40,18 L32,21.5 L32,14.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="10" y1="37" x2="73" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="74" y1="37" x2="66" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="74" y1="37" x2="66" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <path d="M10,56 L11,53.5 L11.5,51.5 L12.5,50.5 L13,50 L14,51 L15,52.5 L15.5,55 L16.5,57 L17,59.5 L18,61 L19,62 L19.5,61.5 L20.5,60.5 L21,58.5 L22,56 L23,53.5 L23.5,51.5 L24.5,50.5 L25,50 L26,51 L27,52.5 L27.5,55 L28.5,57 L29,59.5 L30,61 L31,62 L31.5,61.5 L32.5,60.5 L33,58.5 L34,56 L35,53.5 L35.5,51.5 L36.5,50.5 L37,50 L38,51 L39,52.5 L39.5,55 L40.5,57 L41,59.5 L42,61 L43,62 L43.5,61.5 L44.5,60.5 L45,58.5 L46,56 L47,53.5 L47.5,51.5 L48.5,50.5 L49,50 L50,51 L51,52.5 L51.5,55 L52.5,57 L53,59.5 L54,61 L55,62 L55.5,61.5 L56.5,60.5 L57,58.5 L58,56 L59,53.5 L59.5,51.5 L60.5,50.5 L61,50 L62,51 L63,52.5 L63.5,55 L64.5,57 L65,59.5 L66,61 L67,62 L67.5,61.5 L68.5,60.5 L69,58.5 L70,56 L71,53.5 L71.5,51.5 L72.5,50.5 L73,50 L74,51 L75,52.5 L75.5,55 L76.5,57 L77,59.5 L78,61 L79,62 L79.5,61.5 L80.5,60.5 L81,58.5 L82,56 L83,53.5 L83.5,51.5 L84.5,50.5 L85,50 L86,51 L87,52.5 L87.5,55 L88.5,57 L89,59.5 L90,61" fill="none" stroke="#2f9e44" stroke-width="2" stroke-linejoin="round"/>
  <path d="M90,56 l-7,-4 l0,8 z" fill="#2f9e44" stroke-linejoin="round"/>
  <foreignObject x="104" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\alpha$</div></foreignObject>
  <foreignObject x="104" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\beta$</div></foreignObject>
  <foreignObject x="104" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#2f9e44">$\gamma$</div></foreignObject>
  </g>
  <line x1="14" y1="1846" x2="30" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{etäisyys lähteestä muuttuu}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pistemäinen lähde}$</div></foreignObject>
  <rect x="242" y="1786" width="120" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="246" y="1789" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <circle cx="18" cy="37" r="5" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="25.5" y1="33.5" x2="96" y2="0.5" stroke="#c9c2b2" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="35.5" x2="102" y2="19" stroke="#c9c2b2" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="37" x2="104" y2="37" stroke="#c9c2b2" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="26" y1="38.5" x2="102" y2="55" stroke="#c9c2b2" stroke-width="1.2" stroke-linecap="butt"/>
  <line x1="25.5" y1="40.5" x2="96" y2="73.5" stroke="#c9c2b2" stroke-width="1.2" stroke-linecap="butt"/>
  <path d="M54.5,20 A40,40 0 0 1 54.5,54" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M90.5,3 A80,80 0 0 1 90.5,71" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <line x1="18" y1="62" x2="58" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="18" y1="58" x2="18" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="58" y1="58" x2="58" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="31" y="55.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  <foreignObject x="107" y="55.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$2r$</div></foreignObject>
  </g>
  <line x1="14" y1="2068" x2="30" y2="2068" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1964" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1974.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{säteily läpäisee aineen}$</div></foreignObject>
  <line x1="40" y1="2004" x2="362" y2="2004" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="2010" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heikeneminen}$</div></foreignObject>
  <rect x="222" y="2008" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="226" y="2011" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu x}$</div></foreignObject>
  <rect x="40" y="2038" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,2042) scale(1.6)">
  <rect x="52" y="14" width="38" height="46" rx="2" fill="#dee2e6" stroke="#1f2933" stroke-width="2"/>
  <path d="M4,43 L36,43 L36,47 L50,37 L36,27 L36,31 L4,31 Z" fill="#1971c2" stroke-linejoin="round"/>
  <line x1="90" y1="37" x2="127" y2="37" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M134,37 L126,40.5 L126,33.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="14.5" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_0$</div></foreignObject>
  <foreignObject x="111" y="13.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I$</div></foreignObject>
  <line x1="52" y1="66" x2="90" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="52" y1="62" x2="52" y2="70" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="62" x2="90" y2="70" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="64" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$x$</div></foreignObject>
  </g>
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
heikennyslaki :: I = I_0 e^{-\mu x}
```

Kaavoissa $D$ on absorboitunut annos ($\text{Gy}$), $E$ absorboitunut energia ja $m$ kudoksen massa. $H$ on ekvivalenttiannos ($\text{Sv}$). $w_\text{R}$ on säteilyn painotuskerroin: alfa $20$, beeta ja gamma $1$. Heikennyslaissa $I_0$ on säteilyn intensiteetti, kun säteily tulee väliaineen pintaan, ja $I$ on intensiteetti, kun säteily on mennyt väliaineen läpi. $\mu$ on heikennyskerroin ($1/\text{m}$) ja $x$ väliaineen paksuus. Puoliintumispaksuus on $d_{1/2} = \tfrac{\ln 2}{\mu}$. Puoliintumispaksuus koskee fotonisäteilyä, koska alfa- ja beetasäteilyllä on kantama eli matka, jonka jälkeen ne pysähtyvät. Galaksien etääntymisnopeus on $v = H_0 d$, ja pienellä punasiirtymällä $v = cz$.

**Annosnopeus** $\dot{H}$ ($\text{Sv/h}$) on ekvivalenttiannos aikayksikköä kohti. $t$ on aika, jonka kuluessa annos kertyy. Kaavassa $H = \dot{H} t$ annosnopeus pysyy koko ajan samana. Annosnopeus pienenee suojan takana näin: $\dot{H} = \dot{H}_0 \left(\tfrac12\right)^{x/d_{1/2}}$. Kaava $H = \dot{H} t$ on lisätietoa. Sitä ei ole MAFY-taulukoissa. Kokeessa kaava annetaan tehtävässä, jos sitä tarvitaan.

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
- **Elektronivoltit kaavaan, jossa $h$ on jouleina.** Muunna ensin: $1\,\text{eV} = 1{,}602 \cdot 10^{-19}\,\text{J}$.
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

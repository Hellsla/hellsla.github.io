# Lämpö ja olomuodon muutokset

> **Miksi** lumen sulattaminen juomavedeksi nuotiolla kestää niin kauan, vaikka lumi on vain vähän pakkasen puolella? Kumpi vie enemmän energiaa: lumen sulattaminen vai sulamisveden kuumentaminen kiehuvaksi?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: aurinkoinen talvipäivä Lapissa. Vasemmalla on hirsinen laavu. Laavun katolla on lunta. Laavun edessä palaa nuotio kivien keskellä. Nuotion päällä riippuu kolmijalasta musta nokipannu. Pannu on täynnä lunta, ja siitä nousee höyryä. Nuotion vieressä on sanko, jossa on lunta. Taustalla on lumisia tuntureita ja kuusia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-lampo-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Lämpöopissa on kolme käsitettä, jotka täytyy erottaa toisistaan. **Lämpötila** kertoo, kuinka voimakkaasti aineen hiukkaset liikkuvat. Tätä liikettä sanotaan lämpöliikkeeksi. **Sisäenergia** on hiukkasten liike-energian ja niiden välisten vuorovaikutusten energian summa. Siksi sisäenergia riippuu myös siitä, kuinka paljon ainetta on ja mikä sen olomuoto on. **Lämpö** on energiaa, joka siirtyy lämpötilaeron vuoksi. Kappaleella on lämpötila ja sisäenergia, mutta kappaleessa ei ole lämpöä.

```pysahdy
Kuumalla kahvikupilla on lämpötila ja sisäenergia. Onko sillä myös lämpöä?
---
Ei ole. Lämpö on energian siirtymistä lämpötilaeron takia. Lämpöä on siis vain siirtymisen aikana.
```

Kaikki tunnin tehtävät perustuvat energian säilymiseen. Kun aineeseen siirtyy lämpöä, aineen lämpötila nousee tai sen olomuoto muuttuu. Kun lämpötila nousee, aine myös laajenee eli kasvaa. Eristetyssä systeemissä energia ei pääse ulos. Siellä kuuma osa luovuttaa eli antaa yhtä paljon lämpöä kuin kylmä osa vastaanottaa. Talon lämpötila pysyy samana, kun taloon tulee yhtä suuri teho kuin siitä lähtee.

<svg data-fig="kartta" viewBox="0 0 358 1676" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Kysy, mitä aineelle tapahtuu, ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Lämpötila muuttuu, olomuoto ei: lämpeneminen, lämpömäärä on ominaislämpökapasiteetti kertaa massa kertaa lämpötilan muutos. Kuvassa kappaleeseen, massa m, tuodaan lämpöä Q ja lämpömittarin lämpötila nousee määrän delta T. Jää sulaa tai vesi jäätyy: sulamislämpö, lämpömäärä on ominaissulamislämpö kertaa massa. Kuvassa massan m jääpala sulaa vedeksi, kun siihen tuodaan lämpöä Q. Vesi kiehuu tai höyry tiivistyy: höyrystymislämpö, lämpömäärä on ominaishöyrystymislämpö kertaa massa. Kuvassa kattilassa oleva vesi kiehuu, kuplia nousee ja höyryä muodostuu, kun siihen tuodaan lämpöä Q. Eristetty astia, sekoitus: lämpötasapaino, luovutettu lämpömäärä on yhtä suuri kuin vastaanotettu. Kuvassa eristetyssä astiassa kuuma kappale luovuttaa lämpöä Q l kylmälle kappaleelle, joka vastaanottaa lämpöä Q v. Kappaleen pituus muuttuu: lämpölaajeneminen, pituus on alkuperäinen pituus kertaa yksi plus pituuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa tanko on aluksi pituudeltaan l nolla ja lämmetessään pidempi, pituudeltaan l, pituuden muutos on delta l. Nesteen tilavuus muuttuu: lämpölaajeneminen, tilavuus on alkuperäinen tilavuus kertaa yksi plus tilavuuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa nesteen pinta nousee tilavuudesta V nolla tilavuuteen V, kun lämpötila muuttuu määrän delta T. Lämpö johtuu seinän läpi: U-arvo, teho on U-arvo kertaa pinta-ala kertaa lämpötilaero. Kuvassa lämpöä virtaa teholla P seinän läpi, seinän pinta-ala on A ja seinän puolten lämpötilat ovat T yksi ja T kaksi." class="fig-cols1" style="max-width:100%;font-size:21px">
  <rect x="8" y="8" width="342" height="72" rx="12" fill="#f1f4ed" stroke="#e3dccb" stroke-width="1" style="fill:color-mix(in srgb,var(--accent-soft,#ecf5ee) 55%,var(--bg,#f7f3ec));stroke:var(--line,#e3dccb)"/>
  <foreignObject x="14" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="9" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{mitä aineelle tapahtuu?}$</div></foreignObject>
  <rect x="8" y="94" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="106.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lämpötila muuttuu, olomuoto ei}$</div></foreignObject>
  <foreignObject x="22" y="140" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpeneminen}$</div></foreignObject>
  <rect x="210" y="138" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="214" y="141" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <g transform="translate(64,168) scale(1.6)">
  <rect x="44" y="26" width="40" height="28" rx="3" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="60" y="33.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="6" y1="40" x2="33" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M40,40 L32,43.5 L32,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="18" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="108" y="10" width="8" height="42" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="112" cy="56" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="110" y="27" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="126" y="25.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="8" y="308" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="320.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{jää sulaa tai vesi jäätyy}$</div></foreignObject>
  <foreignObject x="22" y="354" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sulamislämpö}$</div></foreignObject>
  <rect x="240" y="352" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="244" y="355" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <g transform="translate(64,382) scale(1.6)">
  <line x1="4" y1="40" x2="25" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M32,40 L24,43.5 L24,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="12" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="32" y="25" width="30" height="30" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="38" y1="33" x2="46" y2="29" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="40" x2="79" y2="40" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="80" y1="40" x2="72" y2="44.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="80" y1="40" x2="72" y2="35.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <path d="M84,54 Q100,40 122,48 Q136,52 128,56 L88,58 Z" fill="#a5d8ff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="43" y="56.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  </g>
  <rect x="8" y="522" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="534.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{vesi kiehuu tai höyry tiivistyy}$</div></foreignObject>
  <foreignObject x="22" y="568" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{höyrystymislämpö}$</div></foreignObject>
  <rect x="240" y="566" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="244" y="569" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <g transform="translate(64,596) scale(1.6)">
  <path d="M30,26 L30,58 L96,58 L96,26" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="36" width="64" height="21" fill="#cfe5f5"/>
  <line x1="30" y1="36" x2="96" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="48" cy="48" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="62" cy="50" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="78" cy="46" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <path d="M46,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M64,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M82,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <line x1="112" y1="64" x2="112" y2="45" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M112,38 L115.5,46 L108.5,46 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="124" y="45.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  </g>
  <rect x="8" y="736" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="748.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{eristetty astia, sekoitus}$</div></foreignObject>
  <foreignObject x="22" y="782" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpötasapaino}$</div></foreignObject>
  <rect x="22" y="808" width="250" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="811" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{luovutettu} = Q_\text{vastaanotettu}$</div></foreignObject>
  <g transform="translate(64,840) scale(1.6)">
  <rect x="26" y="4" width="92" height="50" rx="4" fill="none" stroke="#1f2933" stroke-width="3"/>
  <rect x="32" y="10" width="80" height="38" rx="3" fill="none" stroke="#6b7480" stroke-width="1.5"/>
  <rect x="40" y="18" width="24" height="24" rx="3" fill="#ffc9c9" stroke="#1f2933" stroke-width="2"/>
  <rect x="80" y="18" width="24" height="24" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="66" y1="30" x2="71" y2="30" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M78,30 L70,33.5 L70,26.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="45" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="85" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{v}$</div></foreignObject>
  </g>
  <rect x="8" y="980" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="992.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kappaleen pituus muuttuu}$</div></foreignObject>
  <foreignObject x="22" y="1026" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="22" y="1052" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="1055" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <g transform="translate(64,1084) scale(1.6)">
  <rect x="14" y="18" width="70" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="39.5" y="1.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l_0$</div></foreignObject>
  <rect x="14" y="42" width="78" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="84" y1="20" x2="84" y2="50" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="84" y1="58" x2="92" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="81" y="61.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta l$</div></foreignObject>
  <foreignObject x="46" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l$</div></foreignObject>
  <rect x="120" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="124" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="122" y="21" width="4" height="25" fill="#c92a2a"/>
  </g>
  <rect x="8" y="1224" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="1236.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{nesteen tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="22" y="1270" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="22" y="1296" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="1299" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <g transform="translate(64,1328) scale(1.6)">
  <circle cx="48" cy="50" r="14" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="42" y="10" width="12" height="38" rx="2" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="44" y="28" width="8" height="22" fill="#1971c2"/>
  <line x1="56" y1="30" x2="70" y2="30" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="56" y1="14" x2="70" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="78" y="27.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V_0$</div></foreignObject>
  <foreignObject x="78" y="7.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V$</div></foreignObject>
  <rect x="114" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="118" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="116" y="21" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="130" y="29.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="8" y="1468" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="1480.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lämpö johtuu seinän läpi}$</div></foreignObject>
  <foreignObject x="22" y="1514" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-arvo}$</div></foreignObject>
  <rect x="200" y="1512" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="204" y="1515" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <g transform="translate(64,1542) scale(1.6)">
  <rect x="52" y="6" width="36" height="62" rx="1" fill="#dee2e6" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="66" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  <line x1="8" y1="37" x2="43" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,37 L42,40.5 L42,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="20" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$P$</div></foreignObject>
  <line x1="90" y1="37" x2="125" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M132,37 L124,40.5 L124,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="9" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_1$</div></foreignObject>
  <foreignObject x="117" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_2$</div></foreignObject>
  </g>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 716 1004" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Kysy, mitä aineelle tapahtuu, ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Lämpötila muuttuu, olomuoto ei: lämpeneminen, lämpömäärä on ominaislämpökapasiteetti kertaa massa kertaa lämpötilan muutos. Kuvassa kappaleeseen, massa m, tuodaan lämpöä Q ja lämpömittarin lämpötila nousee määrän delta T. Jää sulaa tai vesi jäätyy: sulamislämpö, lämpömäärä on ominaissulamislämpö kertaa massa. Kuvassa massan m jääpala sulaa vedeksi, kun siihen tuodaan lämpöä Q. Vesi kiehuu tai höyry tiivistyy: höyrystymislämpö, lämpömäärä on ominaishöyrystymislämpö kertaa massa. Kuvassa kattilassa oleva vesi kiehuu, kuplia nousee ja höyryä muodostuu, kun siihen tuodaan lämpöä Q. Eristetty astia, sekoitus: lämpötasapaino, luovutettu lämpömäärä on yhtä suuri kuin vastaanotettu. Kuvassa eristetyssä astiassa kuuma kappale luovuttaa lämpöä Q l kylmälle kappaleelle, joka vastaanottaa lämpöä Q v. Kappaleen pituus muuttuu: lämpölaajeneminen, pituus on alkuperäinen pituus kertaa yksi plus pituuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa tanko on aluksi pituudeltaan l nolla ja lämmetessään pidempi, pituudeltaan l, pituuden muutos on delta l. Nesteen tilavuus muuttuu: lämpölaajeneminen, tilavuus on alkuperäinen tilavuus kertaa yksi plus tilavuuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa nesteen pinta nousee tilavuudesta V nolla tilavuuteen V, kun lämpötila muuttuu määrän delta T. Lämpö johtuu seinän läpi: U-arvo, teho on U-arvo kertaa pinta-ala kertaa lämpötilaero. Kuvassa lämpöä virtaa teholla P seinän läpi, seinän pinta-ala on A ja seinän puolten lämpötilat ovat T yksi ja T kaksi." class="fig-cols2" style="max-width:100%;font-size:21px">
  <rect x="8" y="8" width="700" height="72" rx="12" fill="#f1f4ed" stroke="#e3dccb" stroke-width="1" style="fill:color-mix(in srgb,var(--accent-soft,#ecf5ee) 55%,var(--bg,#f7f3ec));stroke:var(--line,#e3dccb)"/>
  <foreignObject x="193" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="188" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{mitä aineelle tapahtuu?}$</div></foreignObject>
  <rect x="8" y="94" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="106.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lämpötila muuttuu, olomuoto ei}$</div></foreignObject>
  <foreignObject x="22" y="140" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpeneminen}$</div></foreignObject>
  <rect x="210" y="138" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="214" y="141" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <g transform="translate(64,168) scale(1.6)">
  <rect x="44" y="26" width="40" height="28" rx="3" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="60" y="33.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="6" y1="40" x2="33" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M40,40 L32,43.5 L32,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="18" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="108" y="10" width="8" height="42" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="112" cy="56" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="110" y="27" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="126" y="25.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="366" y="94" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="380" y="106.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{jää sulaa tai vesi jäätyy}$</div></foreignObject>
  <foreignObject x="380" y="140" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sulamislämpö}$</div></foreignObject>
  <rect x="598" y="138" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="602" y="141" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <g transform="translate(422,168) scale(1.6)">
  <line x1="4" y1="40" x2="25" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M32,40 L24,43.5 L24,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="12" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="32" y="25" width="30" height="30" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="38" y1="33" x2="46" y2="29" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="40" x2="79" y2="40" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="80" y1="40" x2="72" y2="44.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="80" y1="40" x2="72" y2="35.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <path d="M84,54 Q100,40 122,48 Q136,52 128,56 L88,58 Z" fill="#a5d8ff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="43" y="56.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  </g>
  <rect x="8" y="308" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="320.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{vesi kiehuu tai höyry tiivistyy}$</div></foreignObject>
  <foreignObject x="22" y="354" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{höyrystymislämpö}$</div></foreignObject>
  <rect x="240" y="352" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="244" y="355" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <g transform="translate(64,412) scale(1.6)">
  <path d="M30,26 L30,58 L96,58 L96,26" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="36" width="64" height="21" fill="#cfe5f5"/>
  <line x1="30" y1="36" x2="96" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="48" cy="48" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="62" cy="50" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="78" cy="46" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <path d="M46,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M64,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M82,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <line x1="112" y1="64" x2="112" y2="45" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M112,38 L115.5,46 L108.5,46 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="124" y="45.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  </g>
  <rect x="366" y="308" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="380" y="320.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{eristetty astia, sekoitus}$</div></foreignObject>
  <foreignObject x="380" y="354" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpötasapaino}$</div></foreignObject>
  <rect x="380" y="380" width="250" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="384" y="383" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{luovutettu} = Q_\text{vastaanotettu}$</div></foreignObject>
  <g transform="translate(422,412) scale(1.6)">
  <rect x="26" y="4" width="92" height="50" rx="4" fill="none" stroke="#1f2933" stroke-width="3"/>
  <rect x="32" y="10" width="80" height="38" rx="3" fill="none" stroke="#6b7480" stroke-width="1.5"/>
  <rect x="40" y="18" width="24" height="24" rx="3" fill="#ffc9c9" stroke="#1f2933" stroke-width="2"/>
  <rect x="80" y="18" width="24" height="24" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="66" y1="30" x2="71" y2="30" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M78,30 L70,33.5 L70,26.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="45" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="85" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{v}$</div></foreignObject>
  </g>
  <rect x="8" y="552" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="564.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kappaleen pituus muuttuu}$</div></foreignObject>
  <foreignObject x="22" y="598" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="22" y="624" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="627" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <g transform="translate(64,656) scale(1.6)">
  <rect x="14" y="18" width="70" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="39.5" y="1.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l_0$</div></foreignObject>
  <rect x="14" y="42" width="78" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="84" y1="20" x2="84" y2="50" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="84" y1="58" x2="92" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="81" y="61.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta l$</div></foreignObject>
  <foreignObject x="46" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l$</div></foreignObject>
  <rect x="120" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="124" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="122" y="21" width="4" height="25" fill="#c92a2a"/>
  </g>
  <rect x="366" y="552" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="380" y="564.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{nesteen tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="380" y="598" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="380" y="624" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="384" y="627" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <g transform="translate(422,656) scale(1.6)">
  <circle cx="48" cy="50" r="14" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="42" y="10" width="12" height="38" rx="2" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="44" y="28" width="8" height="22" fill="#1971c2"/>
  <line x1="56" y1="30" x2="70" y2="30" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="56" y1="14" x2="70" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="78" y="27.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V_0$</div></foreignObject>
  <foreignObject x="78" y="7.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V$</div></foreignObject>
  <rect x="114" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="118" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="116" y="21" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="130" y="29.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="8" y="796" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="808.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{lämpö johtuu seinän läpi}$</div></foreignObject>
  <foreignObject x="22" y="842" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-arvo}$</div></foreignObject>
  <rect x="200" y="840" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="204" y="843" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <g transform="translate(64,870) scale(1.6)">
  <rect x="52" y="6" width="36" height="62" rx="1" fill="#dee2e6" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="66" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  <line x1="8" y1="37" x2="43" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,37 L42,40.5 L42,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="20" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$P$</div></foreignObject>
  <line x1="90" y1="37" x2="125" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M132,37 L124,40.5 L124,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="9" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_1$</div></foreignObject>
  <foreignObject x="117" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_2$</div></foreignObject>
  </g>
</svg>

Seuraa kokeessa ensin energiaa. Mistä energia lähtee? Mihin se menee? Muuttuuko olomuoto matkalla? Valitse kaava vasta sen jälkeen.

## Kaava: Lämpömäärä ja energiatase

### Lämpötila ja sisäenergia

```latex
T = \theta + 273{,}15
```

Tässä $T$ on lämpötila kelvineinä ($\text{K}$) ja $\theta$ lämpötila celsiusasteina (${}^\circ\text{C}$). Lämpötilaero on sama kelvineinä ja celsiusasteina. Lämpötilojen suhteet lasketaan kuitenkin kelvineinä. Lämpö ja työ muuttavat sisäenergiaa:

```kaavat
lämpöopin 1. pääsääntö :: \Delta U = Q + W
```

Tässä $\Delta U$ on sisäenergian muutos, $Q$ systeemiin siirtynyt lämpömäärä ja $W$ systeemiin tehty työ. Kaikki ovat jouleina. Systeemiin tuleva energia on positiivista. Yhtälö pätee, kun systeemin liike-energia ja potentiaalienergia eivät muutu.

### Lämpeneminen ja olomuodon muutos

```kaavat
siirtynyt lämpömäärä :: Q = cm\Delta T
```

Tässä $c$ on ominaislämpökapasiteetti ($\text{J/(kg}\cdot\text{K)}$), $m$ massa ($\text{kg}$) ja $\Delta T$ lämpötilan muutos ($\text{K}$). Kaava pätee vain silloin, kun olomuoto ei muutu. Sulamisessa ja höyrystymisessä käytetään näitä kaavoja:

```kaavat
sulamislämpö :: Q = sm
höyrystymislämpö :: Q = rm
```

Tässä $s$ on ominaissulamislämpö ja $r$ ominaishöyrystymislämpö ($\text{J/kg}$). Kun paine pysyy samana, puhtaan aineen lämpötila ei muutu olomuodon muutoksen aikana. Energia ei nosta lämpötilaa, vaan se kasvattaa hiukkasten vuorovaikutusenergiaa. Kun aine jähmettyy eli muuttuu kiinteäksi tai tiivistyy eli muuttuu kaasusta nesteeksi, sama energia vapautuu. Vedelle $c = 4190\,\text{J/(kg}\cdot\text{K)}$, jäälle $c = 2100\,\text{J/(kg}\cdot\text{K)}$, $s = 334\,\text{kJ/kg}$ ja $r = 2260\,\text{kJ/kg}$.

```pysahdy
Jään sulaessa siihen siirtyy energiaa, mutta sen lämpötila pysyy samana. Mihin energia menee?
---
Energia kasvattaa hiukkasten vuorovaikutusenergiaa. Se ei kasvata hiukkasten liike-energiaa. Siksi lämpötila ei nouse.
```

Nyt voimme vastata alun kysymykseen. Kilogramman lumen lämmittäminen $-10\,{}^\circ\text{C}$:sta $0\,{}^\circ\text{C}$:seen vie vain $21\,\text{kJ}$. Lumen sulattaminen vie $334\,\text{kJ}$. Se on melkein yhtä paljon kuin sulamisveden kuumentaminen kiehuvaksi, $419\,\text{kJ}$.

<svg data-fig="kayra" viewBox="0 0 600 380" role="img" aria-label="Kuvaaja mittakaavassa. Kuvaaja näyttää kilogramman lunta lämpötilan T celsiusasteina. Vaaka-akselilla on siirretty energia Q kilojouleina. Lumi lämpenee −10 asteesta 0 asteeseen, kun energiaa on siirtynyt 21 kJ. Sitten lämpötila pysyy 0 asteessa, kunnes energiaa on siirtynyt 355 kJ. Sulamiseen kuluu siis Q = s m = 334 kJ. Sulamisvesi lämpenee 100 asteeseen, kun energiaa on siirtynyt 774 kJ. Tähän kuluu Q = c m ΔT = 419 kJ. Sen jälkeen vesi kiehuu 100 asteessa. Kuvaaja jatkuu vaakasuorana nuolena, koska höyrystyminen Q = r m vaatisi vielä 2260 kJ." style="max-width:100%;font-size:24px">
  <line x1="138.5" y1="318" x2="138.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="181.5" y1="318" x2="181.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="224" y1="318" x2="224" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="266.5" y1="318" x2="266.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="309.5" y1="318" x2="309.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="352" y1="318" x2="352" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="394.5" y1="318" x2="394.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="437.5" y1="318" x2="437.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="480" y1="318" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="301" x2="480" y2="301" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="267" x2="480" y2="267" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="233.5" x2="480" y2="233.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="199.5" x2="480" y2="199.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="165.5" x2="480" y2="165.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="131.5" x2="480" y2="131.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="98" x2="480" y2="98" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="64" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="318" x2="494" y2="318" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,318 L493,324 L493,312 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="319" x2="96" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,38 L102,51 L90,51 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="138.5" y1="318" x2="138.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="181.5" y1="318" x2="181.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="159" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="224" y1="318" x2="224" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="266.5" y1="318" x2="266.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="244" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$400$</div></foreignObject>
  <line x1="309.5" y1="318" x2="309.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="352" y1="318" x2="352" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="329.5" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$600$</div></foreignObject>
  <line x1="394.5" y1="318" x2="394.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="437.5" y1="318" x2="437.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="415" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$800$</div></foreignObject>
  <line x1="480" y1="318" x2="480" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="301" x2="96" y2="301" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="286.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$-20$</div></foreignObject>
  <line x1="89" y1="267" x2="96" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="252.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <line x1="89" y1="233.5" x2="96" y2="233.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="219" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="89" y1="199.5" x2="96" y2="199.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="185" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="89" y1="165.5" x2="96" y2="165.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="151" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$60$</div></foreignObject>
  <line x1="89" y1="131.5" x2="96" y2="131.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="117" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="89" y1="98" x2="96" y2="98" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="83.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="89" y1="64" x2="96" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="49.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$120$</div></foreignObject>
  <foreignObject x="512" y="303.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$Q\ (\text{kJ})$</div></foreignObject>
  <foreignObject x="86" y="7.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T\ ({}^\circ\text{C})$</div></foreignObject>
  <foreignObject x="86" y="327.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0$</div></foreignObject>
  <polyline points="96,284 105,267 247.5,267 426,98 466.5,98" fill="none" stroke="#c92a2a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="466.5" y1="98" x2="472" y2="98" stroke="#c92a2a" stroke-width="3" stroke-linecap="butt"/>
  <path d="M484,98 L471,103.5 L471,92 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <circle cx="96" cy="284" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <circle cx="105" cy="267" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <circle cx="247.5" cy="267" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <circle cx="426" cy="98" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <path d="M105,254 V247 H247.5 V254" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="147" y="178" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$Q = sm$</div></foreignObject>
  <foreignObject x="128.5" y="210.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$= 334\,\text{kJ}$</div></foreignObject>
  <path d="M247.5,273.5 V280.5 H426 V273.5" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="272" y="285" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$Q = cm\Delta T = 419\,\text{kJ}$</div></foreignObject>
  <foreignObject x="422" y="59.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$Q = rm$</div></foreignObject>
</svg>

### Lämpötasapaino

Eristetyssä astiassa energia säilyy:

```latex
Q_\text{luovutettu} = Q_\text{vastaanotettu}
```

Kun jäätä ja vettä sekoitetaan, tee ensin vertailu. Vesi luovuttaa lämpöä, kun se jäähtyy $0\,{}^\circ\text{C}$:seen. Riittääkö tämä lämpö lämmittämään jään $0\,{}^\circ\text{C}$:seen ja sulattamaan sen? Jos riittää, kaikki jää sulaa, ja lopun lämpötila on vähintään $0\,{}^\circ\text{C}$. Jos ei riitä, osa jäästä jää jäljelle, ja lämpötila on tasan $0\,{}^\circ\text{C}$. Hyvin kylmä jää voi myös jäädyttää osan vedestä tai kaiken veden.

```pysahdy
Vettä ja jäätä sekoitetaan. Veden luovuttama lämpö ei riitä sulattamaan kaikkea jäätä. Mikä on lopputilan lämpötila?
---
Kun astiassa on sekä jäätä että vettä, lämpötila on tasan $0\,{}^\circ\text{C}$.
```

### Laajeneminen ja lämmön siirtyminen

```kaavat
pituuden lämpölaajeneminen :: l = l_0(1 + \alpha\Delta T)
tilavuuden lämpölaajeneminen :: V = V_0(1 + \gamma\Delta T)
```

Tässä $\alpha$ on pituuden lämpötilakerroin ja $\gamma$ tilavuuden lämpötilakerroin ($1/\text{K}$). $l_0$ on alkuperäinen pituus ja $V_0$ alkuperäinen tilavuus. $l$ ja $V$ ovat pituus ja tilavuus, kun lämpötila on muuttunut $\Delta T$. Pituus muuttuu siis $\Delta l = \alpha l_0 \Delta T$ ja tilavuus $\Delta V = \gamma V_0 \Delta T$. Kiinteille aineille kaavat pätevät, kun lämpötila muuttuu enintään noin $100\,\text{K}$. Nesteen $\gamma$ on käyttökelpoinen vain lähellä sitä lämpötilaa, joka on taulukossa. Vesi on poikkeus: sen tiheys on suurin noin $4\,{}^\circ\text{C}$:ssa.

Lämpö siirtyy kolmella tavalla: johtumalla, konvektiona ja säteilynä. Konvektiossa lämmin neste tai kaasu virtaa ja kuljettaa energiaa. Lämpö siirtyy nettomääräisesti eli kaiken kaikkiaan lämpimämmästä kappaleesta kylmempään. Rakennusosan, esimerkiksi seinän, läpi johtuva teho on

```latex
P = UA\Delta T
```

Tässä $U$ on U-arvo ($\text{W/(m}^2\cdot\text{K)}$), $A$ pinta-ala ($\text{m}^2$) ja $\Delta T$ sisälämpötilan ja ulkolämpötilan ero ($\text{K}$). Kaava pätee, kun lämpötilat pysyvät samoina.

## Yleisiä virheitä {Virheet}

- **Lämpö ja lämpötila menevät sekaisin.** Arkikielessä sanotaan: ”Kahvissa on paljon lämpöä.” Fysiikassa tämä tarkoittaa sisäenergiaa. Lämpö on energiaa, joka siirtyy.
- **$Q = cm\Delta T$ olomuodon muutoksessa.** Sulamisen aikana lämpötila ei muutu, mutta energiaa kuluu $sm$.
- **Lopun lämpötila lasketaan keskiarvona.** Alkulämpötilat painottuvat lämpökapasiteeteilla $cm$. Se tarkoittaa, että aine, jonka $cm$ on suurempi, vaikuttaa enemmän. Jää tarvitsee lisäksi sulamislämmön.
- **Kelvinit väärässä paikassa.** Lämpötilaeroon ei lisätä lukua $273$. Lämpötilojen suhteisiin tarvitaan kuitenkin kelvinit.
- **Reikä pienenee lämmetessä.** Kappale laajenee kuin suurennettu valokuva. Siksi myös reikä suurenee.
- **Kylmä ”virtaa” sisään.** Energia siirtyy lämpimästä kylmään. Kylmyys ei ole aine eikä energia.
- **Häviöt unohtuvat.** Mittauksessa osa energiasta siirtyy ympäristöön. Mieti aina, muuttaako häviö tulosta suuremmaksi vai pienemmäksi.

## Kertaa tarvittaessa {Kertaa}

- Lämpötila ja kelvinasteikko: [*Termodynaaminen systeemi, tilanmuuttujat ja lämpötila*](fy3-3.html). Sisäenergia ja lämpö: [*Sisäenergia, lämpömäärä ja energian säilyminen*](fy3-5.html).
- Lämpömäärä ja lämpötasapaino: [*Aineen lämpeneminen ja jäähtyminen*](fy3-6.html). Sulaminen ja höyrystyminen: [*Olomuodon muutokset*](fy3-7.html).
- Jää ja vesi samassa astiassa: [*Lämpötasapaino olomuodon muuttuessa*](fy3-14.html). Pituuden ja tilavuuden muutos: [*Lämpölaajeneminen*](fy3-8.html).
- Johtuminen, konvektio, säteily ja U-arvo: [*Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos*](fy3-12.html).

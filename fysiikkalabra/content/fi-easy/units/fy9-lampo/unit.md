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

<svg data-fig="kartta" viewBox="0 0 344 618" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Kysy, mitä aineelle tapahtuu, ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on tilannekuva. Lämpötila muuttuu, olomuoto ei: lämpeneminen, lämpömäärä on ominaislämpökapasiteetti kertaa massa kertaa lämpötilan muutos. Kuvassa kappaleeseen, massa m, tuodaan lämpöä Q ja lämpömittarin lämpötila nousee määrän delta T. Jää sulaa tai vesi jäätyy: sulamislämpö, lämpömäärä on ominaissulamislämpö kertaa massa. Kuvassa massan m jääpala sulaa vedeksi, kun siihen tuodaan lämpöä Q. Vesi kiehuu tai höyry tiivistyy: höyrystymislämpö, lämpömäärä on ominaishöyrystymislämpö kertaa massa. Kuvassa kattilassa oleva vesi kiehuu, kuplia nousee ja höyryä muodostuu, kun siihen tuodaan lämpöä Q. Eristetty astia, sekoitus: lämpötasapaino, luovutettu lämpömäärä on yhtä suuri kuin vastaanotettu. Kuvassa eristetyssä astiassa kuuma kappale luovuttaa lämpöä Q l kylmälle kappaleelle, joka vastaanottaa lämpöä Q v. Kappaleen pituus muuttuu: lämpölaajeneminen, pituus on alkuperäinen pituus kertaa yksi plus pituuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa tanko on aluksi pituudeltaan l nolla ja lämmetessään pidempi, pituudeltaan l, pituuden muutos on delta l. Nesteen tilavuus muuttuu: lämpölaajeneminen, tilavuus on alkuperäinen tilavuus kertaa yksi plus tilavuuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa nesteen pinta nousee tilavuudesta V nolla tilavuuteen V, kun lämpötila muuttuu määrän delta T. Lämpö johtuu seinän läpi: U-arvo, teho on U-arvo kertaa pinta-ala kertaa lämpötilaero. Kuvassa lämpöä virtaa teholla P seinän läpi, seinän pinta-ala on A ja seinän puolten lämpötilat ovat T yksi ja T kaksi." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{mitä aineelle tapahtuu?}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,62)">
  <rect x="18" y="24" width="24" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="23.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,35 L16,35" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,32.4 L16,35 L11.2,37.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="17" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M48.5,18 a3.5,3.5 0 0 1 7,0 V46 a6,6 0 1 1 -7,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M52,27 V50" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="52" cy="51" r="3" fill="#d76a10"/>
  <foreignObject x="41" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpötila muuttuu, olomuoto ei}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpeneminen}$</div></foreignObject>
  <rect x="78" y="106" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,140)">
  <rect x="17" y="20" width="22" height="22" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,28 L28,24" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21.5" y="26" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,31 L15,31" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M10.2,28.4 L15,31 L10.2,33.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="13" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M24,54 Q34,44 46,50 Q62,52 60,57 L28,58 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M43,34 L51,45" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.3,39.5 L51,45 L46.0,42.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="148" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{jää sulaa tai vesi jäätyy}$</div></foreignObject>
  <foreignObject x="78" y="173" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sulamislämpö}$</div></foreignObject>
  <rect x="229" y="171" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="172.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,218)">
  <rect x="13" y="27" width="36" height="17" fill="#dfe6d5"/>
  <path d="M13,27 H49" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,20 V45 H50 V20" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="38" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="33" cy="34" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="42" cy="39" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M21,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,63 L31,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.4,51.8 L31,47 L33.6,51.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="48" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="212" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vesi kiehuu tai höyry tiivistyy}$</div></foreignObject>
  <foreignObject x="78" y="237" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{höyrystymislämpö}$</div></foreignObject>
  <rect x="78" y="262" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="263.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <path d="M4,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,302)">
  <rect x="2" y="8" width="60" height="38" rx="5" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="12" width="52" height="30" rx="3" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="9" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#d76a10" stroke-width="2"/>
  <rect x="39" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,27 L37,27" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="38" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="296" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{eristetty astia, sekoitus}$</div></foreignObject>
  <foreignObject x="78" y="321" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpötasapaino}$</div></foreignObject>
  <rect x="78" y="346" width="250" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="347.5" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{luovutettu} = Q_\text{vastaanotettu}$</div></foreignObject>
  <path d="M4,375.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,386)">
  <rect x="4" y="17" width="42" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="1" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l_0$</div></foreignObject>
  <rect x="4" y="33" width="54" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="21" y="43" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  <path d="M46,19 V55" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M46,52 H58 M46,48.5 v7 M58,48.5 v7" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="53" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta l$</div></foreignObject>
  </g>
  <foreignObject x="78" y="380" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kappaleen pituus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="405" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="78" y="430" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="431.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <path d="M4,459.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,470)">
  <path d="M16,8 H28 V34 a13,13 0 1 1 -12,0 Z" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M17.5,23 H26.5 V35.5 a11.5,11.5 0 1 1 -9,0 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M17.5,23 H38" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17.5,34 H38" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="39" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="37" y="29" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V_0$</div></foreignObject>
  <foreignObject x="40" y="48" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="464" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nesteen tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="489" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="78" y="514" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="515.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <path d="M4,543.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,548)">
  <rect x="23" y="4" width="18" height="56" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="7" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M2,32 L21,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,29.4 L21,32 L16.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M43,32 L62,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,29.4 L62,32 L57.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="13" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <foreignObject x="2" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_1$</div></foreignObject>
  <foreignObject x="46" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="556" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpö johtuu seinän läpi}$</div></foreignObject>
  <foreignObject x="78" y="581" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-arvo}$</div></foreignObject>
  <rect x="172" y="579" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="580.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <path d="M4,615.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 356" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Kysy, mitä aineelle tapahtuu, ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on tilannekuva. Lämpötila muuttuu, olomuoto ei: lämpeneminen, lämpömäärä on ominaislämpökapasiteetti kertaa massa kertaa lämpötilan muutos. Kuvassa kappaleeseen, massa m, tuodaan lämpöä Q ja lämpömittarin lämpötila nousee määrän delta T. Jää sulaa tai vesi jäätyy: sulamislämpö, lämpömäärä on ominaissulamislämpö kertaa massa. Kuvassa massan m jääpala sulaa vedeksi, kun siihen tuodaan lämpöä Q. Vesi kiehuu tai höyry tiivistyy: höyrystymislämpö, lämpömäärä on ominaishöyrystymislämpö kertaa massa. Kuvassa kattilassa oleva vesi kiehuu, kuplia nousee ja höyryä muodostuu, kun siihen tuodaan lämpöä Q. Eristetty astia, sekoitus: lämpötasapaino, luovutettu lämpömäärä on yhtä suuri kuin vastaanotettu. Kuvassa eristetyssä astiassa kuuma kappale luovuttaa lämpöä Q l kylmälle kappaleelle, joka vastaanottaa lämpöä Q v. Kappaleen pituus muuttuu: lämpölaajeneminen, pituus on alkuperäinen pituus kertaa yksi plus pituuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa tanko on aluksi pituudeltaan l nolla ja lämmetessään pidempi, pituudeltaan l, pituuden muutos on delta l. Nesteen tilavuus muuttuu: lämpölaajeneminen, tilavuus on alkuperäinen tilavuus kertaa yksi plus tilavuuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa nesteen pinta nousee tilavuudesta V nolla tilavuuteen V, kun lämpötila muuttuu määrän delta T. Lämpö johtuu seinän läpi: U-arvo, teho on U-arvo kertaa pinta-ala kertaa lämpötilaero. Kuvassa lämpöä virtaa teholla P seinän läpi, seinän pinta-ala on A ja seinän puolten lämpötilat ovat T yksi ja T kaksi." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{mitä aineelle tapahtuu?}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <rect x="18" y="24" width="24" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="23.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,35 L16,35" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,32.4 L16,35 L11.2,37.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="17" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M48.5,18 a3.5,3.5 0 0 1 7,0 V46 a6,6 0 1 1 -7,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M52,27 V50" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="52" cy="51" r="3" fill="#d76a10"/>
  <foreignObject x="41" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpötila muuttuu, olomuoto ei}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpeneminen}$</div></foreignObject>
  <rect x="78" y="84" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="17" y="20" width="22" height="22" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,28 L28,24" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21.5" y="26" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,31 L15,31" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M10.2,28.4 L15,31 L10.2,33.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="13" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M24,54 Q34,44 46,50 Q62,52 60,57 L28,58 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M43,34 L51,45" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.3,39.5 L51,45 L46.0,42.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{jää sulaa tai vesi jäätyy}$</div></foreignObject>
  <foreignObject x="436" y="73" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sulamislämpö}$</div></foreignObject>
  <rect x="587" y="71" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="72.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="13" y="27" width="36" height="17" fill="#dfe6d5"/>
  <path d="M13,27 H49" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,20 V45 H50 V20" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="38" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="33" cy="34" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="42" cy="39" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M21,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,63 L31,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.4,51.8 L31,47 L33.6,51.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="48" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vesi kiehuu tai höyry tiivistyy}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{höyrystymislämpö}$</div></foreignObject>
  <rect x="78" y="168" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="2" y="8" width="60" height="38" rx="5" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="12" width="52" height="30" rx="3" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="9" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#d76a10" stroke-width="2"/>
  <rect x="39" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,27 L37,27" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="38" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{eristetty astia, sekoitus}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpötasapaino}$</div></foreignObject>
  <rect x="436" y="168" width="250" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{luovutettu} = Q_\text{vastaanotettu}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="4" y="17" width="42" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="1" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l_0$</div></foreignObject>
  <rect x="4" y="33" width="54" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="21" y="43" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  <path d="M46,19 V55" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M46,52 H58 M46,48.5 v7 M58,48.5 v7" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="53" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta l$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kappaleen pituus muuttuu}$</div></foreignObject>
  <foreignObject x="78" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="78" y="252" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="253.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <path d="M16,8 H28 V34 a13,13 0 1 1 -12,0 Z" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M17.5,23 H26.5 V35.5 a11.5,11.5 0 1 1 -9,0 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M17.5,23 H38" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17.5,34 H38" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="39" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="37" y="29" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V_0$</div></foreignObject>
  <foreignObject x="40" y="48" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nesteen tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="436" y="252" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="253.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,286)">
  <rect x="23" y="4" width="18" height="56" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="7" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M2,32 L21,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,29.4 L21,32 L16.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M43,32 L62,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,29.4 L62,32 L57.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="13" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <foreignObject x="2" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_1$</div></foreignObject>
  <foreignObject x="46" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="294" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpö johtuu seinän läpi}$</div></foreignObject>
  <foreignObject x="78" y="319" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-arvo}$</div></foreignObject>
  <rect x="172" y="317" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="318.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <path d="M4,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 272" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Kysy, mitä aineelle tapahtuu, ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on tilannekuva. Lämpötila muuttuu, olomuoto ei: lämpeneminen, lämpömäärä on ominaislämpökapasiteetti kertaa massa kertaa lämpötilan muutos. Kuvassa kappaleeseen, massa m, tuodaan lämpöä Q ja lämpömittarin lämpötila nousee määrän delta T. Jää sulaa tai vesi jäätyy: sulamislämpö, lämpömäärä on ominaissulamislämpö kertaa massa. Kuvassa massan m jääpala sulaa vedeksi, kun siihen tuodaan lämpöä Q. Vesi kiehuu tai höyry tiivistyy: höyrystymislämpö, lämpömäärä on ominaishöyrystymislämpö kertaa massa. Kuvassa kattilassa oleva vesi kiehuu, kuplia nousee ja höyryä muodostuu, kun siihen tuodaan lämpöä Q. Eristetty astia, sekoitus: lämpötasapaino, luovutettu lämpömäärä on yhtä suuri kuin vastaanotettu. Kuvassa eristetyssä astiassa kuuma kappale luovuttaa lämpöä Q l kylmälle kappaleelle, joka vastaanottaa lämpöä Q v. Kappaleen pituus muuttuu: lämpölaajeneminen, pituus on alkuperäinen pituus kertaa yksi plus pituuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa tanko on aluksi pituudeltaan l nolla ja lämmetessään pidempi, pituudeltaan l, pituuden muutos on delta l. Nesteen tilavuus muuttuu: lämpölaajeneminen, tilavuus on alkuperäinen tilavuus kertaa yksi plus tilavuuden lämpötilakerroin kertaa lämpötilan muutos. Kuvassa nesteen pinta nousee tilavuudesta V nolla tilavuuteen V, kun lämpötila muuttuu määrän delta T. Lämpö johtuu seinän läpi: U-arvo, teho on U-arvo kertaa pinta-ala kertaa lämpötilaero. Kuvassa lämpöä virtaa teholla P seinän läpi, seinän pinta-ala on A ja seinän puolten lämpötilat ovat T yksi ja T kaksi." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{mitä aineelle tapahtuu?}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <rect x="18" y="24" width="24" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="23.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,35 L16,35" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,32.4 L16,35 L11.2,37.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="17" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M48.5,18 a3.5,3.5 0 0 1 7,0 V46 a6,6 0 1 1 -7,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M52,27 V50" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="52" cy="51" r="3" fill="#d76a10"/>
  <foreignObject x="41" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpötila muuttuu, olomuoto ei}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpeneminen}$</div></foreignObject>
  <rect x="78" y="84" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="17" y="20" width="22" height="22" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,28 L28,24" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21.5" y="26" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,31 L15,31" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M10.2,28.4 L15,31 L10.2,33.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="13" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M24,54 Q34,44 46,50 Q62,52 60,57 L28,58 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M43,34 L51,45" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.3,39.5 L51,45 L46.0,42.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{jää sulaa tai vesi jäätyy}$</div></foreignObject>
  <foreignObject x="436" y="73" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sulamislämpö}$</div></foreignObject>
  <rect x="587" y="71" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="72.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <rect x="13" y="27" width="36" height="17" fill="#dfe6d5"/>
  <path d="M13,27 H49" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,20 V45 H50 V20" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="38" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="33" cy="34" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="42" cy="39" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M21,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,63 L31,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.4,51.8 L31,47 L33.6,51.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="48" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{vesi kiehuu tai höyry tiivistyy}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{höyrystymislämpö}$</div></foreignObject>
  <rect x="794" y="84" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="85.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="2" y="8" width="60" height="38" rx="5" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="12" width="52" height="30" rx="3" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="9" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#d76a10" stroke-width="2"/>
  <rect x="39" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,27 L37,27" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="38" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{eristetty astia, sekoitus}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpötasapaino}$</div></foreignObject>
  <rect x="78" y="168" width="250" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{luovutettu} = Q_\text{vastaanotettu}$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="4" y="17" width="42" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="1" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l_0$</div></foreignObject>
  <rect x="4" y="33" width="54" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="21" y="43" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  <path d="M46,19 V55" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M46,52 H58 M46,48.5 v7 M58,48.5 v7" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="53" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta l$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kappaleen pituus muuttuu}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="436" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <path d="M16,8 H28 V34 a13,13 0 1 1 -12,0 Z" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M17.5,23 H26.5 V35.5 a11.5,11.5 0 1 1 -9,0 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M17.5,23 H38" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17.5,34 H38" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="39" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="37" y="29" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V_0$</div></foreignObject>
  <foreignObject x="40" y="48" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{nesteen tilavuus muuttuu}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{lämpölaajeneminen}$</div></foreignObject>
  <rect x="794" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,202)">
  <rect x="23" y="4" width="18" height="56" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="7" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M2,32 L21,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,29.4 L21,32 L16.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M43,32 L62,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,29.4 L62,32 L57.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="13" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <foreignObject x="2" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_1$</div></foreignObject>
  <foreignObject x="46" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="210" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{lämpö johtuu seinän läpi}$</div></foreignObject>
  <foreignObject x="78" y="235" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-arvo}$</div></foreignObject>
  <rect x="172" y="233" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="234.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Seuraa kokeessa ensin energiaa. Mistä energia lähtee? Mihin se menee? Muuttuuko olomuoto matkalla? Valitse kaava vasta sen jälkeen.

## Kaava: Lämpömäärä ja energiatase

### Lämpötila ja sisäenergia

```latex
T = \theta + 273{,}15\,\text{K}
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

# Jaksollinen järjestelmä kemiallisen päättelyn apuna

> Jaksollisessa järjestelmässä on $118$ alkuainetta.
> **Miten** yhden alkuaineen paikasta voi päätellä, millainen aine se on?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: alkuaineiden jaksollisen järjestelmän ruudukko, josta yksi ruutu on suurennettu. Suurennuksessa on atomin kuorimalli, jossa elektronit ovat kolmella kuorella. Suurennos ei ole mittakaavassa." class="fig-hero" style="max-width:100%;font-size:24px">
  <line x1="90" y1="310" x2="910" y2="90" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="8 8"/>
  <line x1="90" y1="400" x2="910" y2="510" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="8 8"/>
  <rect x="64" y="134" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="95" cy="175" r="10" fill="#1f2933"/>
  <rect x="554" y="134" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="585" cy="175" r="10" fill="#1f2933"/>
  <rect x="64" y="224" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="95" cy="265" r="10" fill="#1f2933"/>
  <rect x="134" y="224" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="165" cy="265" r="10" fill="#1f2933"/>
  <rect x="204" y="224" width="62" height="82" rx="10" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="235" cy="265" r="10" fill="#1f2933"/>
  <rect x="274" y="224" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="305" cy="265" r="10" fill="#1f2933"/>
  <rect x="344" y="224" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="375" cy="265" r="10" fill="#1f2933"/>
  <rect x="414" y="224" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="445" cy="265" r="10" fill="#1f2933"/>
  <rect x="484" y="224" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="515" cy="265" r="10" fill="#1f2933"/>
  <rect x="554" y="224" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="585" cy="265" r="10" fill="#1f2933"/>
  <rect x="64" y="314" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="95" cy="355" r="10" fill="#1f2933"/>
  <rect x="134" y="314" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="165" cy="355" r="10" fill="#1f2933"/>
  <rect x="204" y="314" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="235" cy="355" r="10" fill="#1f2933"/>
  <rect x="274" y="314" width="62" height="82" rx="10" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="305" cy="355" r="10" fill="#1f2933"/>
  <rect x="344" y="314" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="375" cy="355" r="10" fill="#1f2933"/>
  <rect x="414" y="314" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="445" cy="355" r="10" fill="#1f2933"/>
  <rect x="484" y="314" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="515" cy="355" r="10" fill="#1f2933"/>
  <rect x="554" y="314" width="62" height="82" rx="10" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="585" cy="355" r="10" fill="#1f2933"/>
  <rect x="64" y="404" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="95" cy="445" r="10" fill="#1f2933"/>
  <rect x="134" y="404" width="62" height="82" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="165" cy="445" r="10" fill="#1f2933"/>
  <rect x="58" y="308" width="74" height="94" rx="12" fill="none" stroke="#c92a2a" stroke-width="7"/>
  <circle cx="910" cy="300" r="215" fill="#ffffff" stroke="#c92a2a" stroke-width="6"/>
  <circle cx="910" cy="300" r="80" fill="none" stroke="#6b7480" stroke-width="3" stroke-dasharray="8 7"/>
  <circle cx="910" cy="220" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="910" cy="380" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="910" cy="300" r="128" fill="none" stroke="#6b7480" stroke-width="3" stroke-dasharray="8 7"/>
  <circle cx="960" cy="182" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="1028.5" cy="252" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="1028" cy="350" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="958" cy="418.5" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="860" cy="418" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="791.5" cy="348" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="792" cy="250" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="862" cy="181.5" r="15" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <circle cx="910" cy="300" r="178" fill="none" stroke="#6b7480" stroke-width="3" stroke-dasharray="8 7"/>
  <circle cx="910" cy="122" r="15" fill="#e8590c" stroke="#1f2933" stroke-width="2"/>
  <circle cx="910" cy="300" r="40" fill="#d9b26a" stroke="#1f2933" stroke-width="3"/>
</svg>

## Ydinajatus

### Alkuaineet ovat järjestysluvun mukaisessa järjestyksessä

Jaksollinen järjestelmä on taulukko, jossa ovat kaikki alkuaineet. Alkuaineet on järjestetty **järjestysluvun** $Z$ mukaan. Järjestysluku kertoo, kuinka monta protonia atomin ytimessä (keskiosassa) on. Jokaisella alkuaineella on oma ruutunsa. Ruudusta luet järjestysluvun, merkin, nimen ja atomimassan.

<svg data-fig="ruutu" viewBox="0 0 600 264" role="img" aria-label="Natriumin ruutu jaksollisesta järjestelmästä: ylhäällä järjestysluku 11, keskellä merkki Na, sen alla nimi natrium ja alimpana atomimassa 22,99. Jokaisen kohdan vieressä on sen nimi." style="max-width:100%;font-size:24px">
  <rect x="40" y="12" width="220" height="240" rx="14" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="100" y="23.5" width="100" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$11$</div></foreignObject>
  <foreignObject x="60" y="69.5" width="180" height="77" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:64px">$\mathrm{Na}$</div></foreignObject>
  <foreignObject x="55" y="158" width="190" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$\text{natrium}$</div></foreignObject>
  <foreignObject x="75" y="202" width="150" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$22{,}99$</div></foreignObject>
  <line x1="235" y1="44" x2="320" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="235" cy="44" r="4" fill="#1f2933"/>
  <foreignObject x="332" y="29.5" width="260" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{järjestysluku } Z$</div></foreignObject>
  <line x1="235" y1="108" x2="320" y2="108" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="235" cy="108" r="4" fill="#1f2933"/>
  <foreignObject x="332" y="93.5" width="260" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{merkki}$</div></foreignObject>
  <line x1="235" y1="176" x2="320" y2="176" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="235" cy="176" r="4" fill="#1f2933"/>
  <foreignObject x="332" y="161.5" width="260" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{nimi}$</div></foreignObject>
  <line x1="235" y1="220" x2="320" y2="220" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="235" cy="220" r="4" fill="#1f2933"/>
  <foreignObject x="332" y="205.5" width="260" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{atomimassa}$</div></foreignObject>
</svg>

Neutraalilla atomilla ei ole sähkövarausta. Siinä on yhtä monta elektronia kuin protonia. Siksi järjestysluku kertoo myös elektronien lukumäärän.

### Jaksot ja ryhmät

Taulukon vaakarivit ovat **jaksoja** ja pystysarakkeet **ryhmiä**. Ryhmät on numeroitu $1$–$18$. Tässä luvussa tutkit **pääryhmiä** eli ryhmiä $1$, $2$ ja $13$–$18$. Ryhmien $3$–$12$ alkuaineet ovat siirtymämetalleja. Niitä ei käsitellä tässä tarkemmin.

<svg data-fig="jaksot" viewBox="0 0 600 374" role="img" aria-label="Jaksollisen järjestelmän pääryhmät, alkuaineet 1–20. Vaakarivit ovat jaksoja 1–4 ja pystysarakkeet ryhmiä 1, 2 ja 13–18. Ryhmän 1 sarake on kehystetty paksulla yhtenäisellä viivalla ja jakson 3 rivi katkoviivalla." style="max-width:100%;font-size:24px">
  <foreignObject x="70" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$1$</div></foreignObject>
  <foreignObject x="132" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$2$</div></foreignObject>
  <foreignObject x="194" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$13$</div></foreignObject>
  <foreignObject x="256" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$14$</div></foreignObject>
  <foreignObject x="318" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$15$</div></foreignObject>
  <foreignObject x="380" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$16$</div></foreignObject>
  <foreignObject x="442" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$17$</div></foreignObject>
  <foreignObject x="504" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$18$</div></foreignObject>
  <foreignObject x="30" y="79.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$1$</div></foreignObject>
  <foreignObject x="30" y="135.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$2$</div></foreignObject>
  <foreignObject x="30" y="191.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$3$</div></foreignObject>
  <foreignObject x="30" y="247.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$4$</div></foreignObject>
  <rect x="72" y="68" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="79.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{H}$</div></foreignObject>
  <rect x="506" y="68" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="506" y="79.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{He}$</div></foreignObject>
  <rect x="72" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Li}$</div></foreignObject>
  <rect x="134" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="134" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Be}$</div></foreignObject>
  <rect x="196" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="196" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{B}$</div></foreignObject>
  <rect x="258" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="258" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{C}$</div></foreignObject>
  <rect x="320" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="320" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{N}$</div></foreignObject>
  <rect x="382" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="382" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{O}$</div></foreignObject>
  <rect x="444" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="444" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{F}$</div></foreignObject>
  <rect x="506" y="124" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="506" y="135.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ne}$</div></foreignObject>
  <rect x="72" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Na}$</div></foreignObject>
  <rect x="134" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="134" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Mg}$</div></foreignObject>
  <rect x="196" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="196" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Al}$</div></foreignObject>
  <rect x="258" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="258" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Si}$</div></foreignObject>
  <rect x="320" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="320" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{P}$</div></foreignObject>
  <rect x="382" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="382" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{S}$</div></foreignObject>
  <rect x="444" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="444" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Cl}$</div></foreignObject>
  <rect x="506" y="180" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="506" y="191.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ar}$</div></foreignObject>
  <rect x="72" y="236" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="247.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{K}$</div></foreignObject>
  <rect x="134" y="236" width="58" height="52" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="134" y="247.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ca}$</div></foreignObject>
  <rect x="70" y="66" width="62" height="224" rx="8" fill="none" stroke="#c92a2a" stroke-width="6"/>
  <rect x="68" y="178" width="500" height="56" fill="none" stroke="#1971c2" stroke-width="6" stroke-dasharray="14 8"/>
  <foreignObject x="70" y="303.5" width="420" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\text{ryhmä 1: yhtenäinen kehys}$</div></foreignObject>
  <foreignObject x="70" y="339.5" width="420" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\text{jakso 3: katkoviiva}$</div></foreignObject>
</svg>

Jakson numero kertoo, kuinka monella elektronikuorella atomilla on elektroneja. Esimerkiksi jakson $3$ alkuaineilla on elektroneja kolmella kuorella. Saman ryhmän alkuaineilla on samanlaisia ominaisuuksia.

### Ryhmillä on omat nimensä

- Ryhmä $1$ vetyä lukuun ottamatta: **alkalimetallit**.
- Ryhmä $2$: **maa-alkalimetallit**.
- Ryhmä $17$: **halogeenit**.
- Ryhmä $18$: **jalokaasut**.

Vety on ryhmässä $1$, koska sillä on yksi ulkoelektroni eli elektroni uloimmalla kuorella. Se on kuitenkin kaasu ja epämetalli eikä alkalimetalli.

<svg data-fig="ryhma1" viewBox="0 0 600 300" role="img" aria-label="Ryhmän 1 alkuaineiden litiumin, natriumin ja kaliumin kuorimallit, ei mittakaavassa. Kuorilla on 2 ja 1, 2, 8 ja 1 sekä 2, 8, 8 ja 1 elektronia. Uloimmalla kuorella on jokaisessa yksi oranssi elektroni." style="max-width:100%;font-size:24px">
  <circle cx="100" cy="130" r="36" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="100" cy="94" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="100" cy="166" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="100" cy="130" r="62" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="124" cy="73" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="100" cy="130" r="20" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="65" y="115.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Li}$</div></foreignObject>
  <circle cx="290" cy="130" r="34" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="290" cy="96" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="290" cy="164" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="290" cy="130" r="58" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="312.5" cy="76.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="343.5" cy="108" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="343.5" cy="152.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="312" cy="183.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="267.5" cy="183.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="236.5" cy="152" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="236.5" cy="107.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="268" cy="76.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="290" cy="130" r="82" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="290" cy="48" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="290" cy="130" r="20" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="255" y="115.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Na}$</div></foreignObject>
  <circle cx="490" cy="130" r="30" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="490" cy="100" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="490" cy="160" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="490" cy="130" r="52" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="510" cy="82" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="538" cy="110.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="538" cy="150" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="509.5" cy="178" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="470" cy="178" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="442" cy="149.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="442" cy="110" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="470.5" cy="82" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="490" cy="130" r="74" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="490" cy="56" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="542.5" cy="77.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="564" cy="130" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="542.5" cy="182.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="490" cy="204" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="437.5" cy="182.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="416" cy="130" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="437.5" cy="77.5" r="8" fill="#1971c2" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="490" cy="130" r="96" fill="none" stroke="#6b7480" stroke-width="2" stroke-dasharray="6 5"/>
  <circle cx="527.5" cy="41.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="490" cy="130" r="20" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="455" y="115.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{K}$</div></foreignObject>
  <foreignObject x="15" y="250.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2,\ 1$</div></foreignObject>
  <foreignObject x="205" y="250.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2,\ 8,\ 1$</div></foreignObject>
  <foreignObject x="405" y="250.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2,\ 8,\ 8,\ 1$</div></foreignObject>
</svg>

Alkalimetallien atomeilla on kaikilla yksi ulkoelektroni. Siksi ne käyttäytyvät kemiallisesti samankaltaisesti.

<figure class="unit-photo"><img src="pics/ke1/ke1-4-natrium-oljyssa.webp" alt="Harmaita, särmikkäitä natriumkappaleita öljyssä lasipurkissa, jossa on musta kansi."><figcaption>Natriumia öljyssä. Öljy pitää ilman ja kosteuden poissa natriumin pinnalta.</figcaption></figure>

### Metallit, epämetallit ja puolimetallit

Suurin osa alkuaineista on **metalleja**. Ne ovat yleensä kiiltäviä. Ne johtavat hyvin sähköä.

<figure class="unit-photo"><img src="pics/ke1/ke1-4-kupari.webp" alt="Punertavanruskea, nystyräinen kappale luonnonkuparia."><figcaption>Kupari on metalli, joka johtaa hyvin sähköä.</figcaption></figure>

Metallit ovat järjestelmän vasemmalla puolella ja keskellä. **Epämetallit** ovat oikealla ylhäällä.

<figure class="unit-photo"><img src="pics/ke1/ke1-4-rikki.webp" alt="Keltaisia rikkikiteitä kivialustalla."><figcaption>Rikki on keltainen epämetalli.</figcaption></figure>

Metallien ja epämetallien rajalla on **puolimetalleja**, kuten boori ja pii. Niiden ominaisuudet ovat metallien ja epämetallien välissä.

<figure class="unit-photo"><img src="pics/ke1/ke1-4-pii.webp" alt="Tumma, metallin tavoin kiiltävä ja särmikäs piikappale vaalealla pohjalla."><figcaption>Pii kiiltää kuin metalli, mutta se on puolimetalli.</figcaption></figure>

Metallien ja epämetallien raja piirretään usein **porrasviivana**. Alla olevassa kaaviossa viiva kulkee boorin ja piin vasemmalta puolelta ja alta. Metallit ovat viivan vasemmalla puolella. Vety on poikkeus. Heti viivan oikealla puolella ovat puolimetallit boori ja pii.

<svg data-fig="luokat" viewBox="0 0 600 452" role="img" aria-label="Alkuaineet 1–20 luokiteltuina. Kunkin ruudun alarivillä m tarkoittaa metallia, e epämetallia ja p puolimetallia: metalleja ovat Li, Be, Na, Mg, Al, K ja Ca, puolimetalleja B ja Si ja epämetalleja muut. Paksu porrasviiva kulkee boorin vasemmalta puolelta ja alta sekä piin vasemmalta puolelta ja alta." style="max-width:100%;font-size:24px">
  <foreignObject x="70" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$1$</div></foreignObject>
  <foreignObject x="132" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$2$</div></foreignObject>
  <foreignObject x="194" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$13$</div></foreignObject>
  <foreignObject x="256" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$14$</div></foreignObject>
  <foreignObject x="318" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$15$</div></foreignObject>
  <foreignObject x="380" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$16$</div></foreignObject>
  <foreignObject x="442" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$17$</div></foreignObject>
  <foreignObject x="504" y="33.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$18$</div></foreignObject>
  <foreignObject x="30" y="86.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$1$</div></foreignObject>
  <foreignObject x="30" y="156.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$2$</div></foreignObject>
  <foreignObject x="30" y="226.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$3$</div></foreignObject>
  <foreignObject x="30" y="296.5" width="26" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$4$</div></foreignObject>
  <rect x="72" y="68" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="73.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{H}$</div></foreignObject>
  <foreignObject x="72" y="102.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="506" y="68" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="506" y="73.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{He}$</div></foreignObject>
  <foreignObject x="506" y="102.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="72" y="138" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Li}$</div></foreignObject>
  <foreignObject x="72" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <rect x="134" y="138" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="134" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Be}$</div></foreignObject>
  <foreignObject x="134" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <rect x="196" y="138" width="58" height="66" rx="6" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="196" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{B}$</div></foreignObject>
  <foreignObject x="196" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{p}$</div></foreignObject>
  <rect x="258" y="138" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="258" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{C}$</div></foreignObject>
  <foreignObject x="258" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="320" y="138" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="320" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{N}$</div></foreignObject>
  <foreignObject x="320" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="382" y="138" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="382" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{O}$</div></foreignObject>
  <foreignObject x="382" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="444" y="138" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="444" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{F}$</div></foreignObject>
  <foreignObject x="444" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="506" y="138" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="506" y="143.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ne}$</div></foreignObject>
  <foreignObject x="506" y="172.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="72" y="208" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Na}$</div></foreignObject>
  <foreignObject x="72" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <rect x="134" y="208" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="134" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Mg}$</div></foreignObject>
  <foreignObject x="134" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <rect x="196" y="208" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="196" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Al}$</div></foreignObject>
  <foreignObject x="196" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <rect x="258" y="208" width="58" height="66" rx="6" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="258" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Si}$</div></foreignObject>
  <foreignObject x="258" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{p}$</div></foreignObject>
  <rect x="320" y="208" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="320" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{P}$</div></foreignObject>
  <foreignObject x="320" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="382" y="208" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="382" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{S}$</div></foreignObject>
  <foreignObject x="382" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="444" y="208" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="444" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Cl}$</div></foreignObject>
  <foreignObject x="444" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="506" y="208" width="58" height="66" rx="6" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="506" y="213.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ar}$</div></foreignObject>
  <foreignObject x="506" y="242.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{e}$</div></foreignObject>
  <rect x="72" y="278" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="72" y="283.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{K}$</div></foreignObject>
  <foreignObject x="72" y="312.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <rect x="134" y="278" width="58" height="66" rx="6" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="134" y="283.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ca}$</div></foreignObject>
  <foreignObject x="134" y="312.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{m}$</div></foreignObject>
  <path d="M194,136 V206 H256 V276 H318" fill="none" stroke="#1971c2" stroke-width="7" stroke-linejoin="round"/>
  <rect x="70" y="366" width="28" height="28" rx="4" fill="#c4ccd4" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="106" y="365.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{m = metalli}$</div></foreignObject>
  <rect x="330" y="366" width="28" height="28" rx="4" fill="#b2f2bb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="366" y="365.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{e = epämetalli}$</div></foreignObject>
  <rect x="70" y="410" width="28" height="28" rx="4" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="106" y="409.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{p = puolimetalli}$</div></foreignObject>
  <line x1="330" y1="424" x2="368" y2="424" stroke="#1971c2" stroke-width="7" stroke-linecap="butt"/>
  <foreignObject x="376" y="409.5" width="200" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{porrasviiva}$</div></foreignObject>
</svg>

Sähkönjohtavuutta voi testata virtapiirillä. Näytekohtaan asetetaan tutkittava kappale. Jos virtaa kulkee riittävästi, LED palaa.

<svg data-fig="kytkenta" viewBox="0 0 600 360" role="img" aria-label="Johtavuuskokeen kytkentä: paristo, vastus, LED ja näytekohta sarjassa. Näytekohdassa kaksi johdinta koskettaa tutkittavaa kappaletta. LED on kytketty oikein päin." style="max-width:100%;font-size:24px">
  <path d="M100,90 H250 M350,90 H470 V150 M470,194 V270 H360 M240,270 H100 V220 M100,150 V90" fill="none" stroke="#1f2933" stroke-width="4" stroke-linejoin="round"/>
  <rect x="70" y="150" width="60" height="70" rx="6" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="84" y1="164" x2="116" y2="164" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="92" y1="204" x2="108" y2="204" stroke="#1f2933" stroke-width="7" stroke-linecap="butt"/>
  <foreignObject x="30" y="105.5" width="30" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <rect x="250" y="70" width="100" height="40" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="230" y="25.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{vastus}$</div></foreignObject>
  <path d="M448,150 H492 L470,190 Z" fill="#b2f2bb" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="448" y1="194" x2="492" y2="194" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="495" y1="160" x2="516" y2="146" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <path d="M525,140 L518,151 L512,142 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="495" y1="185" x2="516" y2="171" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <path d="M525,165 L518,176 L512,167 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="480" y="200.5" width="80" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{LED}$</div></foreignObject>
  <rect x="244" y="242" width="112" height="56" rx="10" fill="#6c757d" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="240" cy="270" r="8" fill="#1f2933"/>
  <circle cx="360" cy="270" r="8" fill="#1f2933"/>
  <foreignObject x="160" y="313.5" width="280" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{tutkittava näyte}$</div></foreignObject>
  <foreignObject x="144" y="171.5" width="110" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{paristo}$</div></foreignObject>
</svg>

| Näyte | Luokka | Johtaako? |
|---|---|---|
| alumiini, kupari, rauta, sinkki | metalli | kyllä |
| rikki | epämetalli | ei |
| grafiitti (hiiltä) | epämetalli | kyllä |
| pii | puolimetalli | heikosti |

Grafiitti on epämetalli, vaikka se johtaa sähköä. Pii on **puolijohde** eli se johtaa sähköä vain jonkin verran. Siksi LED saattaa palaa vain heikosti. Yksi ominaisuus ei siis riitä luokitteluun.

Myös hapettunut pinta tai huono kosketus voi saada johtavan aineen näyttämään eristeeltä. Eriste on aine, joka ei johda sähköä.

## Kaava: Ulkoelektronien lukumäärä

### Ryhmän numero kertoo ulkoelektronit

Uloimman kuoren elektronit ovat **ulkoelektroneja**. Ne vaikuttavat eniten siihen, miten atomi reagoi. Pääryhmissä niiden lukumäärä $N_\mathrm{u}$ saadaan ryhmän numerosta $G$. Ryhmissä $1$ ja $2$

$$N_\mathrm{u} = G$$

ja ryhmissä $13$–$18$

$$N_\mathrm{u} = G - 10$$

Tässä $N_\mathrm{u}$ on ulkoelektronien lukumäärä ja $G$ ryhmän numero. Poikkeus on helium: se on ryhmässä $18$, mutta sillä on vain kaksi elektronia.

<svg data-fig="ulkoelektronit" viewBox="0 0 600 380" role="img" aria-label="Jakson 3 alkuaineet ryhmittäin, ja jokaisen ympärillä sen ulkoelektronit pisteinä: Na 1, Mg 2, Al 3, Si 4, P 5, S 6, Cl 7 ja Ar 8. Ryhmän numero on kunkin ruudun yläpuolella." style="max-width:100%;font-size:24px">
  <foreignObject x="10" y="11.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }1$</div></foreignObject>
  <circle cx="80" cy="100" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="45" y="85.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Na}$</div></foreignObject>
  <circle cx="80" cy="54" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="55" y="157.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1$</div></foreignObject>
  <foreignObject x="158" y="11.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }2$</div></foreignObject>
  <circle cx="228" cy="100" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="193" y="85.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Mg}$</div></foreignObject>
  <circle cx="228" cy="54" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="228" cy="146" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="203" y="157.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <foreignObject x="306" y="11.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }13$</div></foreignObject>
  <circle cx="376" cy="100" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="341" y="85.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Al}$</div></foreignObject>
  <circle cx="376" cy="54" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="416" cy="123" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="336" cy="123" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="351" y="157.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3$</div></foreignObject>
  <foreignObject x="454" y="11.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }14$</div></foreignObject>
  <circle cx="524" cy="100" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="489" y="85.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Si}$</div></foreignObject>
  <circle cx="524" cy="54" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="570" cy="100" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="524" cy="146" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="478" cy="100" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="499" y="157.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4$</div></foreignObject>
  <foreignObject x="10" y="201.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }15$</div></foreignObject>
  <circle cx="80" cy="290" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="45" y="275.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{P}$</div></foreignObject>
  <circle cx="80" cy="244" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="123.5" cy="276" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="107" cy="327" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="53" cy="327" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="36.5" cy="276" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="55" y="347.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$5$</div></foreignObject>
  <foreignObject x="158" y="201.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }16$</div></foreignObject>
  <circle cx="228" cy="290" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="193" y="275.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{S}$</div></foreignObject>
  <circle cx="228" cy="244" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="268" cy="267" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="268" cy="313" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="228" cy="336" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="188" cy="313" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="188" cy="267" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="203" y="347.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$6$</div></foreignObject>
  <foreignObject x="306" y="201.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }17$</div></foreignObject>
  <circle cx="376" cy="290" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="341" y="275.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Cl}$</div></foreignObject>
  <circle cx="376" cy="244" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="412" cy="261.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="421" cy="300" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="396" cy="331.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="356" cy="331.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="331" cy="300" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="340" cy="261.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="351" y="347.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$7$</div></foreignObject>
  <foreignObject x="454" y="201.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä }18$</div></foreignObject>
  <circle cx="524" cy="290" r="30" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="489" y="275.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\mathrm{Ar}$</div></foreignObject>
  <circle cx="524" cy="244" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="556.5" cy="257.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="570" cy="290" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="556.5" cy="322.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="524" cy="336" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="491.5" cy="322.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="478" cy="290" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="491.5" cy="257.5" r="8" fill="#e8590c" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="499" y="347.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$8$</div></foreignObject>
  <line x1="20" y1="190" x2="580" y2="190" stroke="#c9c2b2" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 6"/>
</svg>

### Jalokaasut ja ionit

Jalokaasun elektronirakenne on pysyvä eli se ei muutu helposti. Heliumilla on uloimmalla kuorella kaksi ja muilla jalokaasuilla kahdeksan elektronia. Siksi jalokaasut eivät yleensä reagoi.

<figure class="unit-photo"><img src="pics/ke1/ke1-4-jalokaasuputket.webp" alt="Viisi hehkuvaa purkausputkea, jotka on taivutettu merkeiksi He, Ne, Ar, Kr ja Xe mustalla taustalla."><figcaption>Sähkövirralla hehkuvia jalokaasuputkia: helium, neon, argon, krypton ja ksenon. Värit ovat valokuvan värejä, eivät spektrimittauksia.</figcaption></figure>

Muut atomit saavat usein samanlaisen elektronirakenteen, kun ne luovuttavat (antavat pois) tai vastaanottavat (ottavat) elektroneja. Silloin syntyy **ioni**.

<svg data-fig="ionit" viewBox="0 0 600 356" role="img" aria-label="Ryhmän tyypillinen ionin varaus: ryhmässä 1 plus 1, ryhmässä 2 plus 2, ryhmässä 13 alumiinilla plus 3, ryhmässä 16 miinus 2 ja ryhmässä 17 miinus 1. Ryhmän 18 jalokaasut eivät tavallisesti muodosta ioneja." style="max-width:100%;font-size:24px">
  <foreignObject x="15" y="25.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä}$</div></foreignObject>
  <foreignObject x="30" y="54" width="60" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$1$</div></foreignObject>
  <rect x="20" y="100" width="80" height="100" rx="8" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="22" y="129.5" width="76" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$1+$</div></foreignObject>
  <foreignObject x="15" y="215" width="90" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Na^+}$</div></foreignObject>
  <foreignObject x="111" y="25.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä}$</div></foreignObject>
  <foreignObject x="126" y="54" width="60" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$2$</div></foreignObject>
  <rect x="116" y="100" width="80" height="100" rx="8" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="118" y="129.5" width="76" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$2+$</div></foreignObject>
  <foreignObject x="111" y="215" width="90" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Mg^{2+}}$</div></foreignObject>
  <foreignObject x="207" y="25.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä}$</div></foreignObject>
  <foreignObject x="222" y="54" width="60" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$13$</div></foreignObject>
  <rect x="212" y="100" width="80" height="100" rx="8" fill="#f1dfb5" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="214" y="129.5" width="76" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$3+$</div></foreignObject>
  <foreignObject x="207" y="215" width="90" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Al^{3+}}$</div></foreignObject>
  <foreignObject x="303" y="25.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä}$</div></foreignObject>
  <foreignObject x="318" y="54" width="60" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$16$</div></foreignObject>
  <rect x="308" y="100" width="80" height="100" rx="8" fill="#d0e6fb" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="310" y="129.5" width="76" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$2-$</div></foreignObject>
  <foreignObject x="303" y="215" width="90" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{O^{2-}}$</div></foreignObject>
  <foreignObject x="399" y="25.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä}$</div></foreignObject>
  <foreignObject x="414" y="54" width="60" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$17$</div></foreignObject>
  <rect x="404" y="100" width="80" height="100" rx="8" fill="#d0e6fb" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="406" y="129.5" width="76" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$1-$</div></foreignObject>
  <foreignObject x="399" y="215" width="90" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Cl^-}$</div></foreignObject>
  <foreignObject x="495" y="25.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmä}$</div></foreignObject>
  <foreignObject x="510" y="54" width="60" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$18$</div></foreignObject>
  <rect x="500" y="100" width="80" height="100" rx="8" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="502" y="129.5" width="76" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:34px">$0$</div></foreignObject>
  <foreignObject x="495" y="215" width="90" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Ne}$</div></foreignObject>
  <foreignObject x="10" y="275.5" width="580" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{luovuttaa elektroneja: +, vastaanottaa: −}$</div></foreignObject>
  <foreignObject x="10" y="315.5" width="580" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{ryhmän 13 varaus koskee alumiinia, ei booria}$</div></foreignObject>
</svg>

Ryhmän $1$ atomi luovuttaa tyypillisesti yhden elektronin ($\ce{Na+}$) ja ryhmän $2$ atomi kaksi ($\ce{Mg^2+}$). Ryhmän $17$ atomi vastaanottaa yhden ($\ce{Cl-}$) ja ryhmän $16$ atomi kaksi ($\ce{O^2-}$). Alumiini muodostaa ionin $\ce{Al^3+}$. Ionien muodostamista sidoksista opit lisää myöhemmin.

### Reaktiivisuus muuttuu ryhmässä

**Alkalimetallit** reagoivat veden kanssa. Silloin syntyy vetykaasua ja emäksinen liuos. Emäksisen liuoksen pH on yli 7. Kun litium pannaan veteen, se kuplii rauhallisesti. Natrium sulaa palloksi ja liikkuu vilkkaasti veden pinnalla. Myös natriumin reaktiossa vety voi syttyä. Kalium reagoi niin rajusti, että vety syttyy ja liekki on violetti. Reaktiivisuus tarkoittaa, kuinka herkästi aine reagoi. Alkalimetalleilla reaktiivisuus kasvaa ryhmässä alaspäin.

Alkalimetallien ja veden reaktiota ei saa kokeilla itse. Kokeen 4 taulukossa on havaintoja reaktioista.

<svg data-fig="reaktiivisuus" viewBox="0 0 600 440" role="img" aria-label="Reaktiivisuus ryhmässä. Alkalimetalleilla (Li, Na, K, Rb, Cs) reaktiivisuus kasvaa alaspäin, halogeeneilla (F, Cl, Br, I) se pienenee alaspäin. Nuoli osoittaa kasvavan reaktiivisuuden suunnan." style="max-width:100%;font-size:24px">
  <foreignObject x="20" y="11.5" width="240" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{alkalimetallit}$</div></foreignObject>
  <rect x="104" y="60" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="107" y="71" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Li}$</div></foreignObject>
  <rect x="104" y="130" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="107" y="141" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Na}$</div></foreignObject>
  <rect x="104" y="200" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="107" y="211" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{K}$</div></foreignObject>
  <rect x="104" y="270" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="107" y="281" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Rb}$</div></foreignObject>
  <rect x="104" y="340" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="107" y="351" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Cs}$</div></foreignObject>
  <foreignObject x="320" y="11.5" width="240" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{halogeenit}$</div></foreignObject>
  <rect x="404" y="60" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="407" y="71" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{F}$</div></foreignObject>
  <rect x="404" y="130" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="407" y="141" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Cl}$</div></foreignObject>
  <rect x="404" y="200" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="407" y="211" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{Br}$</div></foreignObject>
  <rect x="404" y="270" width="72" height="56" rx="8" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="407" y="281" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\mathrm{I}$</div></foreignObject>
  <path d="M229,70 L229,340 L216,340 L240,380 L264,340 L251,340 L251,70 Z" fill="#e8590c" stroke-linejoin="round"/>
  <path d="M551,320 L551,110 L564,110 L540,70 L516,110 L529,110 L529,320 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="10" y="405.5" width="260" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{kasvaa alaspäin}$</div></foreignObject>
  <foreignObject x="320" y="351.5" width="240" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{kasvaa ylöspäin}$</div></foreignObject>
</svg>

Halogeeneilla suunta on päinvastainen. Fluori on reaktiivisin, ja reaktiivisuus pienenee alaspäin. Kun ryhmässä siirrytään alaspäin, atomilla on enemmän kuoria. Siksi ulkoelektronit ovat kauempana ytimestä. Silloin alkalimetalli luovuttaa elektroninsa helpommin. Halogeeni taas vetää uutta elektronia puoleensa heikommin.

<figure class="unit-photo"><img src="pics/ke1/ke1-4-bromi-ampulli.webp" alt="Suljettu lasiampulli akryylikuutiossa: pohjalla tummaa nestettä ja sen yläpuolella oranssinruskeaa höyryä."><figcaption>Bromia suljetussa lasiampullissa. Bromi on ryhmän $17$ alkuaine eli halogeeni.</figcaption></figure>

### Atomimassa ja paikan rajat

Ruudussa näkyy atomimassa. Se on alkuaineen luonnossa esiintyvien isotooppien massojen painotettu keskiarvo. Isotoopit ovat saman alkuaineen atomeja, joilla on eri määrä neutroneja. Painotetussa keskiarvossa yleisempi isotooppi vaikuttaa enemmän. Atomimassan yksikkö on atomimassayksikkö u; ruudussa on vain lukuarvo.

Esimerkiksi kloorin atomimassa $35{,}45\,\text{u}$ ei ole kokonaisluku, koska luonnon kloorissa on noin kolme neljäsosaa isotooppia $\ce{^{35}Cl}$ ja noin neljäsosa isotooppia $\ce{^{37}Cl}$.

Järjestys ei perustu atomimassaan. Argon ($Z = 18$, atomimassa $39{,}95\,\text{u}$) on ennen kaliumia ($Z = 19$, atomimassa $39{,}10\,\text{u}$), koska järjestysluku ratkaisee.

Dmitri Mendelejev järjesti vuonna 1869 alkuaineet lähinnä atomimassan mukaan. Hän jätti tyhjiä paikkoja alkuaineille, joita ei vielä tunnettu. Hän ennusti niiden ominaisuuksia paikan perusteella.

Paikka antaa suuntaviivat eli yleiskuvan, mutta se ei kerro kaikkea. Hiili esiintyy esimerkiksi grafiittina, joka johtaa sähköä, ja timanttina, joka ei johda.

## Esimerkki

a) Kalsiumin ruudussa lukee $20$, $\ce{Ca}$, kalsium ja $40{,}08$. Mitä muita tietoja kalsiumista voit päätellä?

b) Tuntematon alkuaine on huoneenlämmössä kaasu. Se ei juuri reagoi. Sen atomilla on elektroneja kolmella kuorella. Mikä alkuaine se on?

<!-- vaihe -->

**Tunnetut ja kysytty.**

- kalsium: järjestysluku $Z = 20$, ryhmä $2$, jakso $4$
- tuntematon: kaasu, ei juuri reagoi, kolme elektronikuorta

Kysytään kalsiumin protonit, elektronit, ulkoelektronit, luokka ja tyypillinen ioni sekä tuntemattoman alkuaineen nimi.

<!-- vaihe -->

**Periaate.** Järjestysluku on protonien ja neutraalin atomin elektronien lukumäärä. Jakson numero on kuorten lukumäärä, ja ryhmän numerosta saadaan ulkoelektronit. Jalokaasut eivät juuri reagoi.

<!-- vaihe -->

**Kaava ratkaistuna.**

$$\begin{aligned} N_\mathrm{e} &= Z \\ N_\mathrm{u} &= G \end{aligned}$$

Tässä $N_\mathrm{e}$ on neutraalin atomin elektronien lukumäärä. Toinen yhtälö pätee ryhmissä $1$ ja $2$.

<!-- vaihe -->

**Yksikkömuunnokset.** Ei tarvita: lasketaan hiukkasten lukumääriä.

<!-- vaihe -->

**Sijoitus.**

$$\begin{aligned} N_\mathrm{e} &= Z = 20 \\ N_\mathrm{u} &= G = 2 \end{aligned}$$

Kalsium on ryhmän $2$ metalli eli maa-alkalimetalli. Se muodostaa tyypillisesti ionin $\ce{Ca^2+}$.

Kohdassa b alkuaine on jalokaasu, koska se on kaasu, joka ei juuri reagoi. Kolme kuorta kertoo, että se on jaksossa $3$.

<!-- vaihe -->

**Tulos.** a) Kalsiumatomissa on $20$ protonia ja $20$ elektronia, joista $2$ on ulkoelektroneja. Se on maa-alkalimetalli ja muodostaa ionin $\ce{Ca^2+}$.

b) Alkuaine on jakson $3$ jalokaasu eli argon.

<!-- vaihe -->

**Järkevyys.** Kalsiumin kuorimalli on $2$, $8$, $8$, $2$, joten uloimmalla eli neljännellä kuorella on kaksi elektronia. Argonin kuorimalli on $2$, $8$, $8$: uloimmalla kuorella on kahdeksan elektronia, kuten jalokaasulla pitää.

## Yleinen virhekäsitys

Jakso ja ryhmä ovat eri asia. Jakso on vaakarivi ja ryhmä pystysarake.

Ryhmän numero $17$ ei tarkoita $17$ ulkoelektronia. Halogeenilla on $17 - 10 = 7$ ulkoelektronia.

Kaikki sähköä johtavat aineet eivät ole metalleja. Esimerkiksi grafiitti johtaa, vaikka hiili on epämetalli.

Järjestyksen määrää järjestysluku, ei atomimassa. Heliumilla on vain kaksi ulkoelektronia eikä kahdeksan.

## Tiivistelmä

- Alkuaineet ovat järjestysluvun $Z$ mukaisessa järjestyksessä.
- Jakson numero kertoo kuorten lukumäärän.
- Ryhmissä $1$ ja $2$ ulkoelektroneja on ryhmän numeron verran, ryhmissä $13$–$18$ ryhmän numero miinus kymmenen. Heliumilla niitä on kaksi.
- Saman ryhmän alkuaineet käyttäytyvät samankaltaisesti.
- Metallit ovat vasemmalla, epämetallit oikealla ylhäällä ja puolimetallit niiden rajalla.
- Alkalimetallien reaktiivisuus kasvaa alaspäin, halogeenien pienenee.
- Atomimassa on isotooppien massojen painotettu keskiarvo.

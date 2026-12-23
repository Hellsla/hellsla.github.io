# Energia, teho ja hyötysuhde

> **Miksi** sähköauton lataaminen kodin pistorasiasta kestää koko yön, vaikka akkuun mahtuu vähemmän energiaa kuin kymmeneen litraan bensiiniä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: talvi-ilta. Edessä on punainen omakotitalo. Sen ikkunoista loistaa valoa. Talon seinällä on latauslaite, ja siihen on kytketty sähköauto. Talolta lähtee sähköjohto. Johto kulkee pylväiden kautta kauas järven yli. Järven toisella rannalla on voimalaitos. Sen piipusta ja jäähdytyksestä nousee höyryä. Voimalaitoksen vieressä on kolme tuulivoimalaa." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-energia-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Kaikki tämän tunnin tehtävät perustuvat samaan periaatteeseen: **energia säilyy**. Energia muuttuu muodosta toiseen, ja se siirtyy paikasta toiseen. Energiaa ei kuitenkaan synny tyhjästä, eikä se katoa. Kun sanomme, että laite ”kuluttaa” energiaa, laite oikeastaan muuttaa energiaa. Suurin osa energiasta päätyy lopulta lämpönä ympäristöön.

Säilymislaista lähtee kolme kysymystä. Kokeen energiatehtävät perustuvat niihin. **Kuinka nopeasti** energiaa muuttuu? Sen kertoo teho. **Kuinka suuri osa** energiasta tulee hyödyksi? Sen kertoo hyötysuhde. **Mistä** energia tulee? Se voi tulla polttoaineesta, voiman tekemästä työstä tai virtaavasta vedestä, tuulesta ja auringosta. Polttoaineen energian kertoo sen lämpöarvo.

```pysahdy
Tehtävässä kysytään, kuinka nopeasti energiaa muuttuu. Siinä kysytään myös, kuinka suuri osa energiasta tulee hyödyksi. Mitkä suureet kertovat nämä?
---
Teho kertoo, kuinka nopeasti energiaa muuttuu. Hyötysuhde kertoo, kuinka suuri osa energiasta tulee hyödyksi.
```

<svg data-fig="kartta" viewBox="0 0 380 1928" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita luettelemalla energialajit ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Eristetty systeemi: energia säilyy, joten energia alussa on yhtä suuri kuin energia lopussa. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Energia ajan kuluessa: teho on energian muutos jaettuna ajalla. Kuvassa lamppuun siirtyy energiaa, delta E, ja viereisessä sekuntikellossa on aika delta t. Tasainen teho, kesto tiedossa: energia on teho kertaa aika. Kuvassa on tehon kuvaaja ajan funktiona; vaakasuoran viivan alle jäävä suorakulmio on energia E. Kilowattitunteja: muunna jouleiksi, yksi kilowattitunti on 3,6 megajoulea. Kuvassa on sähkömittari, jossa lukee kilowattitunti. Hyötyenergia ja otettu energia: hyötysuhde on annettu energia jaettuna otetulla energialla. Kuvassa leveä nuoli, otettu energia W o, jakautuu kapeaksi hyötyenergian nuoleksi W a ja harmaaksi lämmön Q nuoleksi. Monta laitetta peräkkäin: kerro vaiheiden hyötysuhteet keskenään. Kuvassa energia kulkee kolmen laitteen, eta yksi, eta kaksi ja eta kolme, läpi peräkkäin. Polttoaine, lämpöarvo: palamislämpö on lämpöarvo kertaa massa. Kuvassa palaa puupölkky, jonka massa on m, ja siitä vapautuu lämpöä Q. Voima siirtää matkan: työ on voima kertaa matka. Kuvassa laatikkoa vedetään oikealle voimalla F ja se siirtyy matkan s." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1816" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{energialajit ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="217" x2="30" y2="217" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{eristetty systeemi}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia säilyy}$</div></foreignObject>
  <rect x="44" y="170" width="220" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="173" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{alussa} = E_\text{lopussa}$</div></foreignObject>
  <rect x="40" y="202" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,206) scale(1.6)">
  <path d="M10,14 C26,50 44,58 70,58 L134,58" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="10" y1="12" x2="118" y2="12" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <circle cx="12" cy="10" r="5" fill="#d9b26a" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="60" cy="52" r="5" fill="#d9b26a" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="70" y1="46" x2="95" y2="46" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="46" x2="88" y2="50.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="96" y1="46" x2="88" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="100" y="39.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="122" y1="14" x2="122" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="14" x2="126" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="58" x2="126" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="29.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  </g>
  <line x1="14" y1="454" x2="30" y2="454" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="350" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="360.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{energia ajan kuluessa}$</div></foreignObject>
  <line x1="40" y1="390" x2="362" y2="390" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="396" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="232" y="394" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="397" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <rect x="40" y="424" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,428) scale(1.6)">
  <circle cx="84" cy="28" r="13" fill="#fff3bf" stroke="#1f2933" stroke-width="2"/>
  <rect x="78" y="41" width="12" height="7" rx="1" fill="#6c757d" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="69.5" y1="19.5" x2="66" y2="17.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="78" y1="12" x2="77" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="90" y1="12" x2="91" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="98.5" y1="19.5" x2="102" y2="17.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <path d="M78,32 L81,24 L84,32 L87,24 L90,32" fill="none" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M4,36 L44,36 L44,41 L58,30 L44,19 L44,24 L4,24 Z" fill="#ffc078" stroke-linejoin="round"/>
  <foreignObject x="20.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta E$</div></foreignObject>
  <circle cx="122" cy="42" r="11" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="119" y="27" width="6" height="4" fill="#1f2933"/>
  <line x1="122" y1="42" x2="122" y2="35" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="122" y1="42" x2="127" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112.5" y="55.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta t$</div></foreignObject>
  </g>
  <line x1="14" y1="676" x2="30" y2="676" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="572" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="582.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{tasainen teho, kesto tiedossa}$</div></foreignObject>
  <line x1="40" y1="612" x2="362" y2="612" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="618" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia}$</div></foreignObject>
  <rect x="238" y="616" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="619" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <rect x="40" y="646" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,650) scale(1.6)">
  <line x1="20" y1="60" x2="133" y2="60" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="134" y1="60" x2="126" y2="64.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="134" y1="60" x2="126" y2="55.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="60" x2="20" y2="7" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="20" y1="6" x2="24.5" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="6" x2="15.5" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="119" y="62.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$t$</div></foreignObject>
  <foreignObject x="25" y="-2.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$P$</div></foreignObject>
  <rect x="20" y="24" width="84" height="36" fill="#ffc078" fill-opacity="0.6"/>
  <line x1="20" y1="24" x2="104" y2="24" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="104" y1="24" x2="104" y2="60" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <foreignObject x="55" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E$</div></foreignObject>
  </g>
  <line x1="14" y1="913" x2="30" y2="913" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="794" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="804.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kilowattitunteja}$</div></foreignObject>
  <line x1="40" y1="834" x2="362" y2="834" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="840" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna jouleiksi}$</div></foreignObject>
  <rect x="44" y="866" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="869" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3{,}6\,\text{MJ}$</div></foreignObject>
  <rect x="40" y="898" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,902) scale(1.6)">
  <rect x="44" y="6" width="56" height="62" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="52" y="12" width="40" height="14" rx="2" fill="#eef5f9" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="54" y="12.5" width="36" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\text{kWh}$</div></foreignObject>
  <circle cx="72" cy="46" r="12" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="72" y1="46" x2="79" y2="41" stroke="#e8590c" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="72" cy="46" r="2" fill="#1f2933"/>
  </g>
  <line x1="14" y1="1150" x2="30" y2="1150" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1046" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1056.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{hyötyenergia ja otettu energia}$</div></foreignObject>
  <line x1="40" y1="1086" x2="362" y2="1086" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1092" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="232" y="1090" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1093" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <path d="M4,45 L48,45 L48,45 L48,34 L48,23 L48,23 L4,23 Z" fill="#ffc078" stroke-linejoin="round"/>
  <path d="M48,33 L98,33 L98,38 L112,26 L98,14 L98,19 L48,19 Z" fill="#e8590c" stroke-linejoin="round"/>
  <path d="M46.5,45.5 L89,62 L88,66 L100,62 L93.5,51 L92,54.5 L49.5,38.5 Z" fill="#d0d5da" stroke-linejoin="round"/>
  <foreignObject x="14.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$W_\text{o}$</div></foreignObject>
  <foreignObject x="114" y="19.5" width="28" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$W_\text{a}$</div></foreignObject>
  <foreignObject x="111" y="55.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="1372" x2="30" y2="1372" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{monta laitetta peräkkäin}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kerro hyötysuhteet}$</div></foreignObject>
  <rect x="222" y="1312" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="226" y="1315" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <rect x="40" y="1342" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1346) scale(1.6)">
  <rect x="23" y="24" width="26" height="26" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="26.5" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\eta_1$</div></foreignObject>
  <rect x="59" y="24" width="26" height="26" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="62.5" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\eta_2$</div></foreignObject>
  <rect x="95" y="24" width="26" height="26" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="98.5" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\eta_3$</div></foreignObject>
  <line x1="4" y1="37" x2="14" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M21,37 L13,40.5 L13,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="49" y1="37" x2="52" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M59,37 L51,40.5 L51,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="85" y1="37" x2="88" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M95,37 L87,40.5 L87,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="121" y1="37" x2="133" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M140,37 L132,40.5 L132,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="2.5" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E_1$</div></foreignObject>
  <foreignObject x="122.5" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E_4$</div></foreignObject>
  </g>
  <line x1="14" y1="1594" x2="30" y2="1594" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1490" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1500.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{polttoaine, lämpöarvo}$</div></foreignObject>
  <line x1="40" y1="1530" x2="362" y2="1530" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1536" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{palamislämpö}$</div></foreignObject>
  <rect x="262" y="1534" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1537" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <rect x="40" y="1564" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1568) scale(1.6)">
  <rect x="38" y="46" width="64" height="14" rx="6" fill="#b98750" stroke="#7a5524" stroke-width="2"/>
  <circle cx="40" cy="53" r="6" fill="#d9b26a" stroke="#7a5524" stroke-width="2"/>
  <path d="M70,46 C58,36 66,28 70,14 C74,26 86,30 80,46 Z" fill="#e8590c" stroke="#c2410c" stroke-width="2" stroke-linejoin="round"/>
  <path d="M70,46 C65,40 68,36 70,30 C74,36 78,40 74,46 Z" fill="#ffd43b" stroke-linejoin="round"/>
  <foreignObject x="63" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="92" y1="30" x2="116" y2="17.5" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M122,14 L116.5,21 L113,14.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="128" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="1816" x2="30" y2="1816" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1712" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1722.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{voima siirtää matkan}$</div></foreignObject>
  <line x1="40" y1="1752" x2="362" y2="1752" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1758" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ}$</div></foreignObject>
  <rect x="238" y="1756" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1759" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <rect x="40" y="1786" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1790) scale(1.6)">
  <line x1="8" y1="52" x2="136" y2="52" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="26" y="34" width="28" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <rect x="94" y="34" width="28" height="18" rx="2" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-dasharray="3 3"/>
  <line x1="54" y1="43" x2="77" y2="43" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M84,43 L76,46.5 L76,39.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="58.5" y="25.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="40" y1="58" x2="108" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="40" y1="54" x2="40" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="108" y1="54" x2="108" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="67" y="60.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$s$</div></foreignObject>
  </g>
</svg>

Kun ratkaiset koetehtävää, aloita näin. Tunnista ensin, minkä tunnusmerkin tehtävä antaa. Kirjoita sitten sen laki ennen kuin sijoitat luvut. Muista, että energia ja teho ovat eri suureita. Kilowatti (kW) kertoo, kuinka nopeasti energiaa muuttuu. Kilowattitunti (kWh) kertoo energian määrän.

Nyt voimme vastata alun kysymykseen. Kymmenessä litrassa bensiiniä on energiaa noin $7{,}5\,\text{kg} \cdot 43\,\text{MJ/kg} \approx 320\,\text{MJ} \approx 90\,\text{kWh}$. Se on enemmän kuin $40\,\text{kWh}$:n akussa. Lataus kestää silti kauan, koska pistorasian teho on pieni: $40\,\text{kWh} : 2{,}3\,\text{kW} \approx 17\,\text{h}$.

## Kaava: Energia, teho ja hyötysuhde

### Säilyminen ja teho

Eristetty systeemi on systeemi, johon energiaa ei tule ja josta energiaa ei lähde. Eristetyssä systeemissä kokonaisenergia pysyy samana:

```latex
E_\text{alussa} = E_\text{lopussa}
```

Yhtälön kummallakin puolella on kaikkien energialajien summa. Myös sisäenergia on mukana. Sisäenergia on aineen hiukkasten liike-energian ja niiden välisten vuorovaikutusten energian summa. Teho kertoo, kuinka paljon energiaa muuttuu tai siirtyy aikayksikössä:

```kaavat
teho :: P = \frac{\Delta E}{\Delta t}
```

Kaavassa $P$ on teho (W), $\Delta E$ energia (J) ja $\Delta t$ aika (s). Jos teho vaihtelee, kaava antaa keskitehon. Jos teho pysyy samana, $E = P\,t$. Kilowattitunti on energian yksikkö. Se muunnetaan jouleiksi sijoittamalla:

```latex
1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3{,}6\,\text{MJ}
```

```pysahdy
Onko kilowattitunti tehon vai energian yksikkö? Kuinka monta joulea se on?
---
Kilowattitunti on energian yksikkö. Se on $1\,\text{kWh} = 3{,}6\,\text{MJ}$. Kilowatti on tehon yksikkö.
```

### Hyötysuhde ja energiaketju

```kaavat
hyötysuhde :: \eta = \frac{W_\text{a}}{W_\text{o}} = \frac{P_\text{a}}{P_\text{o}}
```

Kaavassa $\eta$ on hyötysuhde. $W_\text{a}$ on annettu hyötyenergia ja $P_\text{a}$ annettu hyötyteho. $W_\text{o}$ on otettu energia ja $P_\text{o}$ otettu teho. Tehojen suhdetta voi käyttää, kun laite toimii tasaisesti. Energia säilyy, joten $W_\text{o} = W_\text{a} + W_\text{h}$. Tässä $W_\text{h}$ on häviöt eli energia, joka ei tule hyödyksi. Hyötysuhde on enintään $100\,\%$. Hyötysuhde riippuu siitä, mitä pidetään hyötynä.

Energiaketjussa on monta vaihetta peräkkäin. Jokaisen vaiheen antama hyötyteho on seuraavan vaiheen ottama teho. Kuvan esimerkkilaitoksessa on kolme vaihetta. Niiden hyötysuhteet ovat $\eta_1$, $\eta_2$ ja $\eta_3$. Polttoainetehosta $500\,\text{MW}$ tulee sähköksi $198\,\text{MW}$. Siksi koko laitoksen hyötysuhde on $\eta = \tfrac{198\,\text{MW}}{500\,\text{MW}} \approx 0{,}40$. Kuvan kaistojen leveydet ovat mittakaavassa. Lähtevät kaistat ovat yhteensä yhtä leveät kuin tuleva kaista.

<svg data-fig="ketju" viewBox="0 0 420 476" role="img" aria-label="Energiavirtakuvio lauhdevoimalaitoksesta. Kuva on mittakaavassa. Vasemmalta tulee polttoaineteho 500 MW leveänä harmaana kaistana. Ensimmäinen vaihe on kattila. Sen hyötysuhde on 0,90. Kaistasta kääntyy alas oranssi häviökaista 50 MW, ja jäljelle jää 450 MW. Toinen vaihe on höyrykierto. Sen hyötysuhde on 0,45. Alas kääntyy leveä häviökaista 247,5 MW, ja jäljelle jää 202,5 MW. Kolmas vaihe on generaattori ja muuntaja. Sen hyötysuhde on 0,98, ja häviö on vain 4,0 MW. Oikealle lähtee vihreä sähkön kaista, 198,5 MW. Se on noin 40 prosenttia polttoainetehosta. Häviöt siirtyvät hukkalämpönä ympäristöön." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-energia-ketju.webp" x="0" y="0" width="420" height="475.1" preserveAspectRatio="none"/>
  <foreignObject x="57.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\eta_1 = 0{,}90$</div></foreignObject>
  <foreignObject x="157.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\eta_2 = 0{,}45$</div></foreignObject>
  <foreignObject x="257.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\eta_3 = 0{,}98$</div></foreignObject>
  <foreignObject x="23" y="144" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$500\,\text{MW}$</div></foreignObject>
  <foreignObject x="113" y="144" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$450\,\text{MW}$</div></foreignObject>
  <foreignObject x="202.5" y="80" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$202{,}5\,\text{MW}$</div></foreignObject>
  <foreignObject x="323" y="148.5" width="83" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:18px;color:#2b8a3e">$198{,}5\,\text{MW}$</div></foreignObject>
  <foreignObject x="351" y="176.5" width="55" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:18px;color:#2b8a3e">$\text{sähkö}$</div></foreignObject>
  <foreignObject x="90" y="324" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$50\,\text{MW}$</div></foreignObject>
  <foreignObject x="202.5" y="324" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$247{,}5\,\text{MW}$</div></foreignObject>
  <foreignObject x="332" y="292" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$4{,}0\,\text{MW}$</div></foreignObject>
  <foreignObject x="8" y="324" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{häviöt:}$</div></foreignObject>
  <foreignObject x="8" y="376" width="105" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\eta_1\ \text{kattila}$</div></foreignObject>
  <foreignObject x="8" y="404" width="146" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\eta_2\ \text{höyrykierto}$</div></foreignObject>
  <foreignObject x="8" y="432" width="261" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\eta_3\ \text{generaattori ja muuntaja}$</div></foreignObject>
</svg>

```johda
Energiaketjussa on kolme vaihetta peräkkäin. Vaiheiden hyötysuhteet ovat $\eta_1$, $\eta_2$ ja $\eta_3$. Johda koko ketjun hyötysuhde $\eta$ vaiheiden hyötysuhteiden avulla.
---
Käytetään hyötysuhteen määritelmää. Koko ketjun hyötysuhde on $\eta = \tfrac{P_\text{a}}{P_\text{o}}$. Tässä $P_\text{o}$ on teho, jonka ensimmäinen vaihe ottaa. $P_\text{a}$ on hyötyteho, jonka viimeinen vaihe antaa. Merkitään vaiheiden antamia tehoja $P_1$, $P_2$ ja $P_3 = P_\text{a}$.

Hyötysuhteesta saadaan teho, jonka vaihe antaa. Se on vaiheen hyötysuhde kertaa teho, jonka vaihe ottaa. Vaihe ottaa sen tehon, jonka edellinen vaihe antaa:

$$\begin{aligned} P_1 &= \eta_1 P_\text{o} \\ P_2 &= \eta_2 P_1 \\ P_3 &= \eta_3 P_2 \end{aligned}$$

Sijoitetaan tehot peräkkäin:

$$P_\text{a} = P_3 = \eta_3\,\eta_2\,\eta_1\,P_\text{o}$$

Jaetaan otetulla teholla:

$$\eta = \frac{P_\text{a}}{P_\text{o}} = \eta_1\,\eta_2\,\eta_3$$

Hyötysuhteet siis kerrotaan. Jokainen hyötysuhde on alle $1$. Siksi koko ketjun hyötysuhde on pienempi kuin minkään yksittäisen vaiheen hyötysuhde.
```

```pysahdy
Ketjun vaiheiden hyötysuhteet ovat $0{,}90$, $0{,}45$ ja $0{,}98$. Miksi koko ketjun hyötysuhde on pienempi kuin $0{,}45$?
---
Hyötysuhteet kerrotaan keskenään. Jokainen niistä on alle $1$. Jokainen vaihe pienentää hyötytehoa. Siksi tulo on pienempi kuin pienin luku.
```

### Energian lähteet

Polttoaineesta vapautuva energia ja voiman tekemä työ ovat

```kaavat
palamisessa vapautuva lämpö :: Q = Hm
voiman tekemä työ :: W = Fs
```

Ensimmäisessä kaavassa $Q$ on vapautuva lämpö (J), $H$ on lämpöarvo ($\text{MJ/kg}$) ja $m$ palanut massa (kg). Kaava $Q = Hm$ pätee, kun polttoaine palaa kokonaan. Lisäksi lämpöarvon $H$ täytyy vastata polttoaineen todellista kosteutta. Toisessa kaavassa $F$ on vakiovoima (N), joka on liikkeen suuntainen, ja $s$ on matka (m). Kun kappale nostetaan tasaisella nopeudella, työ on $W = mgh$. Siinä $g = 9{,}81\,\text{m/s}^2$ ja $h$ on nostokorkeus.

## Yleisiä virheitä {Virheet}

- **Teho ja energia menevät sekaisin.** Lause ”Paneelin teho on $1{,}2\,\text{kWh}$” on väärin. Teho ilmoitetaan kilowatteina ja energia kilowattitunteina. Laitteella voi olla suuri teho, mutta se ei kuluta paljon energiaa, jos se on päällä vain hetken.
- **Hyötysuhteet lasketaan yhteen tai vähennetään.** Ketjussa hyötysuhteet kerrotaan. Siksi koko ketjun hyötysuhde on pienempi kuin heikoimman vaiheen hyötysuhde.
- **Nimittäjä on väärä.** Häviöprosentti ja hyötysuhde lasketaan aina otetusta energiasta. Niitä ei lasketa annetusta energiasta.
- **Minuutit ovat tunteina.** $30\,\text{min} = 30 \cdot \tfrac{1}{60}\,\text{h} = 0{,}50\,\text{h}$. Tehon ja ajan tulo on kilowattitunteja vain silloin, kun aika on tunteina.
- **Häviöt ”katoavat”.** Häviöt eivät katoa. Ne ovat energiaa, joka on muuttunut muotoon, josta ei ole hyötyä. Yleensä häviöt muuttuvat sisäenergiaksi, joka siirtyy lämpönä ympäristöön.
- **Yhteistuotannon kokonaishyötysuhdetta verrataan sähköhyötysuhteeseen.** Yhteistuotannossa voimala tuottaa sekä sähköä että kaukolämpöä. Sähkö ja kaukolämpö eivät ole yhtä arvokkaita. Siksi luvut kertovat eri asioista.

## Kertaa tarvittaessa {Kertaa}

- Energialajit ja säilymislaki: [*Energialajit ja energian säilyminen*](fy2-1.html), ketjut ja etuliitteet: [*Energian muuntuminen ja yksikkö joule*](fy2-2.html).
- Teho ja kilowattitunti: [*Teho*](fy2-3.html). Hyötysuhde ja energiavirtakuvio: [*Hyötysuhde*](fy2-4.html).
- Lämpöarvo: [*Polttoaineet ja lämpöarvo*](fy2-5.html). Tuotantotapojen vertailu: [*Energiantuotantotavat ja niiden vertailu*](fy2-6.html).
- Siirtohäviöt ja varastointi: [*Energian siirtäminen: sähkö ja lämpö*](fy2-7.html). Päästöt: [*Energiantuotanto, ympäristö ja ilmastonmuutos*](fy2-8.html).
- Työ ja nostotyö: [*Työ ja energia*](fy3-2.html). Voimalaitoksen ketju ja yhteistuotanto: [*Energiantuotanto ja voimalaitosten hyötysuhde*](fy3-15.html).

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

<svg data-fig="kartta" viewBox="0 0 344 666" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita luettelemalla energialajit ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Eristetty systeemi: energia säilyy, joten energia alussa on yhtä suuri kuin energia lopussa. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Energia ajan kuluessa: teho on energian muutos jaettuna ajalla. Kuvassa lamppuun siirtyy energiaa, delta E, ja viereisessä sekuntikellossa on aika delta t. Tasainen teho, kesto tiedossa: energia on teho kertaa aika. Kuvassa on tehon kuvaaja ajan funktiona; vaakasuoran viivan alle jäävä suorakulmio on energia E. Kilowattitunteja: muunna jouleiksi, yksi kilowattitunti on 3,6 megajoulea. Kuvassa on sähkömittari, jossa lukee kilowattitunti. Hyötyenergia ja otettu energia: hyötysuhde on annettu energia jaettuna otetulla energialla. Kuvassa leveä nuoli, otettu energia W o, jakautuu kapeaksi hyötyenergian nuoleksi W a ja harmaaksi lämmön Q nuoleksi. Monta laitetta peräkkäin: kerro vaiheiden hyötysuhteet keskenään. Kuvassa energia kulkee kolmen laitteen, eta yksi, eta kaksi ja eta kolme, läpi peräkkäin. Polttoaine, lämpöarvo: palamislämpö on lämpöarvo kertaa massa. Kuvassa palaa puupölkky, jonka massa on m, ja siitä vapautuu lämpöä Q. Voima siirtää matkan: työ on voima kertaa matka. Kuvassa laatikkoa vedetään oikealle voimalla F ja se siirtyy matkan s." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{energialajit ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,62)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{eristetty systeemi}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia säilyy}$</div></foreignObject>
  <rect x="78" y="106" width="220" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{alussa} = E_\text{lopussa}$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,140)">
  <circle cx="44" cy="20" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="30" width="8" height="5" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M44,17 l-2,-5 M44,17 l2,-5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,14 l-3,-3 M58,14 l3,-3 M44,4 v-3" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3,24 L28,24" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M22.7,21.1 L28,24 L22.7,26.9" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta E$</div></foreignObject>
  <circle cx="34" cy="50" r="9" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M34,50 V44 M34,50 l4,3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="32" y="38" width="4" height="3" fill="#1a4b2e"/>
  <foreignObject x="44" y="43.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  </g>
  <foreignObject x="78" y="148" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{energia ajan kuluessa}$</div></foreignObject>
  <foreignObject x="78" y="173" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="153" y="171" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="157" y="172.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <rect x="9" y="24" width="37" height="28" fill="#dfe6d5"/>
  <path d="M9,24 H46" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,24 V52" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="22" y="33" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  </g>
  <foreignObject x="78" y="220" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tasainen teho, kesto tiedossa}$</div></foreignObject>
  <foreignObject x="78" y="245" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia}$</div></foreignObject>
  <rect x="182" y="243" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="244.5" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <path d="M4,279.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <rect x="12" y="5" width="40" height="54" rx="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="17" y="10" width="30" height="14" rx="2" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <foreignObject x="18" y="11.5" width="28" height="12" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10px;color:#1a4b2e">$\text{kWh}$</div></foreignObject>
  <circle cx="32" cy="42" r="11" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,42 L39,35" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="42" r="2" fill="#1a4b2e"/>
  </g>
  <foreignObject x="78" y="284" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kilowattitunteja}$</div></foreignObject>
  <foreignObject x="78" y="309" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna jouleiksi}$</div></foreignObject>
  <rect x="78" y="334" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="335.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3{,}6\,\text{MJ}$</div></foreignObject>
  <path d="M4,363.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,368)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$W_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="31" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$W_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="39.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="376" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hyötyenergia ja otettu energia}$</div></foreignObject>
  <foreignObject x="78" y="401" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="210" y="399" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="400.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <path d="M4,435.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,446)">
  <rect x="10" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="9.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_1$</div></foreignObject>
  <rect x="27" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="26.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_2$</div></foreignObject>
  <rect x="44" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="43.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_3$</div></foreignObject>
  <path d="M1,33 L9,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.9,31.3 L9,33 L5.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,33 L26,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.9,31.3 L26,33 L22.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38.5,33 L43,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,31.3 L43,33 L39.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55.5,33 L63,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M59.9,31.3 L63,33 L59.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_1$</div></foreignObject>
  <foreignObject x="53" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_4$</div></foreignObject>
  </g>
  <foreignObject x="78" y="440" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{monta laitetta peräkkäin}$</div></foreignObject>
  <foreignObject x="78" y="465" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kerro hyötysuhteet}$</div></foreignObject>
  <rect x="78" y="490" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="491.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <path d="M4,519.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,524)">
  <rect x="6" y="44" width="36" height="12" rx="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="50" r="4.5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M24,44 C15,36 21,29 24,14 C28,27 36,32 32,44 Z" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2" stroke-linejoin="round"/>
  <foreignObject x="47" y="45.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M38,28 L54,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.6,15.2 L54,14 L52.1,19.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="52" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="532" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{polttoaine, lämpöarvo}$</div></foreignObject>
  <foreignObject x="78" y="557" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{palamislämpö}$</div></foreignObject>
  <rect x="229" y="555" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="556.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <path d="M4,591.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,596)">
  <path d="M3,46 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="4" y="30" width="18" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M40,30 H58 V46 H40 Z" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M22,38 L38,38" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,35.4 L38,38 L33.2,40.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="21.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M13,56 H49 M13,52 v8 M49,52 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="43.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="78" y="604" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima siirtää matkan}$</div></foreignObject>
  <foreignObject x="78" y="629" width="57" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ}$</div></foreignObject>
  <rect x="143" y="627" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="147" y="628.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <path d="M4,663.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 356" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita luettelemalla energialajit ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Eristetty systeemi: energia säilyy, joten energia alussa on yhtä suuri kuin energia lopussa. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Energia ajan kuluessa: teho on energian muutos jaettuna ajalla. Kuvassa lamppuun siirtyy energiaa, delta E, ja viereisessä sekuntikellossa on aika delta t. Tasainen teho, kesto tiedossa: energia on teho kertaa aika. Kuvassa on tehon kuvaaja ajan funktiona; vaakasuoran viivan alle jäävä suorakulmio on energia E. Kilowattitunteja: muunna jouleiksi, yksi kilowattitunti on 3,6 megajoulea. Kuvassa on sähkömittari, jossa lukee kilowattitunti. Hyötyenergia ja otettu energia: hyötysuhde on annettu energia jaettuna otetulla energialla. Kuvassa leveä nuoli, otettu energia W o, jakautuu kapeaksi hyötyenergian nuoleksi W a ja harmaaksi lämmön Q nuoleksi. Monta laitetta peräkkäin: kerro vaiheiden hyötysuhteet keskenään. Kuvassa energia kulkee kolmen laitteen, eta yksi, eta kaksi ja eta kolme, läpi peräkkäin. Polttoaine, lämpöarvo: palamislämpö on lämpöarvo kertaa massa. Kuvassa palaa puupölkky, jonka massa on m, ja siitä vapautuu lämpöä Q. Voima siirtää matkan: työ on voima kertaa matka. Kuvassa laatikkoa vedetään oikealle voimalla F ja se siirtyy matkan s." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{energialajit ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{eristetty systeemi}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia säilyy}$</div></foreignObject>
  <rect x="78" y="84" width="220" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{alussa} = E_\text{lopussa}$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <circle cx="44" cy="20" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="30" width="8" height="5" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M44,17 l-2,-5 M44,17 l2,-5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,14 l-3,-3 M58,14 l3,-3 M44,4 v-3" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3,24 L28,24" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M22.7,21.1 L28,24 L22.7,26.9" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta E$</div></foreignObject>
  <circle cx="34" cy="50" r="9" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M34,50 V44 M34,50 l4,3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="32" y="38" width="4" height="3" fill="#1a4b2e"/>
  <foreignObject x="44" y="43.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{energia ajan kuluessa}$</div></foreignObject>
  <foreignObject x="436" y="73" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="511" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="515" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <rect x="9" y="24" width="37" height="28" fill="#dfe6d5"/>
  <path d="M9,24 H46" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,24 V52" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="22" y="33" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  </g>
  <foreignObject x="78" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tasainen teho, kesto tiedossa}$</div></foreignObject>
  <foreignObject x="78" y="157" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia}$</div></foreignObject>
  <rect x="182" y="155" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="156.5" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="12" y="5" width="40" height="54" rx="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="17" y="10" width="30" height="14" rx="2" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <foreignObject x="18" y="11.5" width="28" height="12" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10px;color:#1a4b2e">$\text{kWh}$</div></foreignObject>
  <circle cx="32" cy="42" r="11" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,42 L39,35" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="42" r="2" fill="#1a4b2e"/>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kilowattitunteja}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna jouleiksi}$</div></foreignObject>
  <rect x="436" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3{,}6\,\text{MJ}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$W_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="31" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$W_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="39.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="216" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hyötyenergia ja otettu energia}$</div></foreignObject>
  <foreignObject x="78" y="241" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="210" y="239" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="240.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <rect x="10" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="9.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_1$</div></foreignObject>
  <rect x="27" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="26.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_2$</div></foreignObject>
  <rect x="44" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="43.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_3$</div></foreignObject>
  <path d="M1,33 L9,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.9,31.3 L9,33 L5.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,33 L26,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.9,31.3 L26,33 L22.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38.5,33 L43,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,31.3 L43,33 L39.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55.5,33 L63,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M59.9,31.3 L63,33 L59.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_1$</div></foreignObject>
  <foreignObject x="53" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_4$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{monta laitetta peräkkäin}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kerro hyötysuhteet}$</div></foreignObject>
  <rect x="436" y="252" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="253.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,286)">
  <rect x="6" y="44" width="36" height="12" rx="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="50" r="4.5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M24,44 C15,36 21,29 24,14 C28,27 36,32 32,44 Z" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2" stroke-linejoin="round"/>
  <foreignObject x="47" y="45.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M38,28 L54,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.6,15.2 L54,14 L52.1,19.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="52" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="294" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{polttoaine, lämpöarvo}$</div></foreignObject>
  <foreignObject x="78" y="319" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{palamislämpö}$</div></foreignObject>
  <rect x="229" y="317" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="318.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <path d="M4,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,286)">
  <path d="M3,46 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="4" y="30" width="18" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M40,30 H58 V46 H40 Z" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M22,38 L38,38" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,35.4 L38,38 L33.2,40.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="21.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M13,56 H49 M13,52 v8 M49,52 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="43.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="294" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima siirtää matkan}$</div></foreignObject>
  <foreignObject x="436" y="319" width="57" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ}$</div></foreignObject>
  <rect x="501" y="317" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="505" y="318.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <path d="M362,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 272" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Aloita luettelemalla energialajit ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on tilannekuva. Eristetty systeemi: energia säilyy, joten energia alussa on yhtä suuri kuin energia lopussa. Kuvassa pallo on radan korkeimmassa kohdassa korkeudella h ja radan alapäässä, jossa sen nopeus on suuri. Energia ajan kuluessa: teho on energian muutos jaettuna ajalla. Kuvassa lamppuun siirtyy energiaa, delta E, ja viereisessä sekuntikellossa on aika delta t. Tasainen teho, kesto tiedossa: energia on teho kertaa aika. Kuvassa on tehon kuvaaja ajan funktiona; vaakasuoran viivan alle jäävä suorakulmio on energia E. Kilowattitunteja: muunna jouleiksi, yksi kilowattitunti on 3,6 megajoulea. Kuvassa on sähkömittari, jossa lukee kilowattitunti. Hyötyenergia ja otettu energia: hyötysuhde on annettu energia jaettuna otetulla energialla. Kuvassa leveä nuoli, otettu energia W o, jakautuu kapeaksi hyötyenergian nuoleksi W a ja harmaaksi lämmön Q nuoleksi. Monta laitetta peräkkäin: kerro vaiheiden hyötysuhteet keskenään. Kuvassa energia kulkee kolmen laitteen, eta yksi, eta kaksi ja eta kolme, läpi peräkkäin. Polttoaine, lämpöarvo: palamislämpö on lämpöarvo kertaa massa. Kuvassa palaa puupölkky, jonka massa on m, ja siitä vapautuu lämpöä Q. Voima siirtää matkan: työ on voima kertaa matka. Kuvassa laatikkoa vedetään oikealle voimalla F ja se siirtyy matkan s." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{energialajit ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{eristetty systeemi}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia säilyy}$</div></foreignObject>
  <rect x="78" y="84" width="220" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{alussa} = E_\text{lopussa}$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <circle cx="44" cy="20" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="30" width="8" height="5" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M44,17 l-2,-5 M44,17 l2,-5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,14 l-3,-3 M58,14 l3,-3 M44,4 v-3" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3,24 L28,24" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M22.7,21.1 L28,24 L22.7,26.9" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta E$</div></foreignObject>
  <circle cx="34" cy="50" r="9" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M34,50 V44 M34,50 l4,3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="32" y="38" width="4" height="3" fill="#1a4b2e"/>
  <foreignObject x="44" y="43.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{energia ajan kuluessa}$</div></foreignObject>
  <foreignObject x="436" y="73" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="511" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="515" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <rect x="9" y="24" width="37" height="28" fill="#dfe6d5"/>
  <path d="M9,24 H46" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,24 V52" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="22" y="33" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  </g>
  <foreignObject x="794" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{tasainen teho, kesto tiedossa}$</div></foreignObject>
  <foreignObject x="794" y="73" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energia}$</div></foreignObject>
  <rect x="898" y="71" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="902" y="72.5" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="12" y="5" width="40" height="54" rx="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="17" y="10" width="30" height="14" rx="2" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <foreignObject x="18" y="11.5" width="28" height="12" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10px;color:#1a4b2e">$\text{kWh}$</div></foreignObject>
  <circle cx="32" cy="42" r="11" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,42 L39,35" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="42" r="2" fill="#1a4b2e"/>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kilowattitunteja}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{muunna jouleiksi}$</div></foreignObject>
  <rect x="78" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3{,}6\,\text{MJ}$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$W_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="31" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$W_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="39.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{hyötyenergia ja otettu energia}$</div></foreignObject>
  <foreignObject x="436" y="157" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{hyötysuhde}$</div></foreignObject>
  <rect x="568" y="155" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="156.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <rect x="10" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="9.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_1$</div></foreignObject>
  <rect x="27" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="26.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_2$</div></foreignObject>
  <rect x="44" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="43.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_3$</div></foreignObject>
  <path d="M1,33 L9,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.9,31.3 L9,33 L5.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,33 L26,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.9,31.3 L26,33 L22.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38.5,33 L43,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,31.3 L43,33 L39.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55.5,33 L63,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M59.9,31.3 L63,33 L59.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_1$</div></foreignObject>
  <foreignObject x="53" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_4$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{monta laitetta peräkkäin}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kerro hyötysuhteet}$</div></foreignObject>
  <rect x="794" y="168" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="169.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,202)">
  <rect x="6" y="44" width="36" height="12" rx="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="50" r="4.5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M24,44 C15,36 21,29 24,14 C28,27 36,32 32,44 Z" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2" stroke-linejoin="round"/>
  <foreignObject x="47" y="45.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M38,28 L54,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.6,15.2 L54,14 L52.1,19.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="52" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="210" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{polttoaine, lämpöarvo}$</div></foreignObject>
  <foreignObject x="78" y="235" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{palamislämpö}$</div></foreignObject>
  <rect x="229" y="233" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="234.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,202)">
  <path d="M3,46 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="4" y="30" width="18" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M40,30 H58 V46 H40 Z" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M22,38 L38,38" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,35.4 L38,38 L33.2,40.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="21.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M13,56 H49 M13,52 v8 M49,52 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="43.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="210" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voima siirtää matkan}$</div></foreignObject>
  <foreignObject x="436" y="235" width="57" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{työ}$</div></foreignObject>
  <rect x="501" y="233" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="505" y="234.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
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

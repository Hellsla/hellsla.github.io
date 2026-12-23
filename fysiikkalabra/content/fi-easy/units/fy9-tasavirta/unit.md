# Tasavirtapiirit ja sähköenergia

> **Miksi** mökin akku riittää pelkille LED-valoille yli viikon, mutta kylmälaukun kanssa vain vuorokauden?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: punainen kesämökki järven rannalla iltahämärässä. Taivas on ylhäällä tummansininen ja taivaanrannassa lämpimän oranssi. Taivaalla on kuunsirppi ja muutama tähti. Mökin ikkunoista loistaa lämmin keltainen valo. Pihalla on aurinkopaneeli telineen päällä. Sen johto kulkee harmaaseen akkulaatikkoon, joka on mökin seinällä. Kuistin portailla on sininen kylmälaukku. Rannassa on laituri ja soutuvene. Taustalla näkyy vastarannan kuusimetsä, ja mökin vieressä kasvaa koivu ja kuusia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Tasavirtapiirissä lähde pitää yllä **jännitettä**. Jännite ajaa piirin läpi **virran**. Virran suuruuden määrää koko piirin resistanssi. Siksi sama paristo antaa eri laitteille eri virrat. Virta ei kulu komponentissa eli piirin osassa. Komponentti muuttaa sähköenergiaa, jota varaukset kuljettavat, valoksi, liikkeeksi tai sisäenergiaksi. **Teho** kertoo, kuinka nopeasti energia muuttuu.

<svg data-fig="kartta" viewBox="0 0 344 750" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä kytkentäkaavio ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on piirikuva. Varausta kulkee ajassa: virta on varaus jaettuna ajalla. Kuvassa johtimen poikkileikkauksen läpi kulkee positiivisia varauksia, varaus delta Q, ja virta I osoittaa oikealle. Jännite ja virta tunnetaan: resistanssi saadaan Ohmin laista, jännite on resistanssi kertaa virta. Kuvassa on paristo ja vastus R, jonka yli on jännite U ja jonka läpi kulkee virta I. Johtimen mitat ja aine: resistanssi on resistiivisyys kertaa pituus jaettuna poikkipinta-alalla. Kuvassa on johdin, jonka pituus on ell, poikkipinta-ala A ja aineen resistiivisyys rho. Sarjaan kytketyt: virta on sama ja kokonaisresistanssi on resistanssien summa. Kuvassa paristo ja kaksi vastusta R yksi ja R kaksi ovat peräkkäin samassa virtapiirissä, virta I. Rinnan kytketyt: jännite on sama ja kokonaisresistanssin käänteisluku on käänteislukujen summa. Kuvassa kaksi vastusta R yksi ja R kaksi on kytketty rinnan pariston yli. Virta haarautuu: haarapisteeseen tulevien virtojen summa on yhtä suuri kuin lähtevien. Kuvassa virta I yksi tulee haarapisteeseen ja jakautuu virroiksi I kaksi ja I kolme. Suljettu silmukka: jännitteiden summa on nolla. Kuvassa silmukassa ovat lähdejännite epsilon ja vastusten jännitteet delta V yksi ja delta V kaksi, ja nuoli kiertää silmukan. Laitteen teho tai energia: teho on jännite kertaa virta. Kuvassa lamppu on pariston yli, lampun jännite on U ja virta I. Paristolla on sisäinen vastus: napajännite johdetaan kiertämällä piiri, jännitteiden summa on nolla. Kuvassa pariston sisään on merkitty lähdejännite epsilon ja sisäinen vastus r katkoviivalla, ja ulkoinen vastus R on piirissä." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{piirrä kytkentä ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <rect x="1" y="18" width="62" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,14 V44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="11" cy="24" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M8.5,24 h5 M11,21.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M19.5,33 h5 M22,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="43" cy="26" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M40.5,26 h5 M43,23.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M51.5,33 h5 M54,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta Q$</div></foreignObject>
  <path d="M20,52 L44,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.2,49.4 L44,52 L39.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="45" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varausta kulkee ajassa}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{virta}$</div></foreignObject>
  <rect x="162" y="87" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="88.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M8,29 V16 H22 M38,16 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="22" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="25" y="-1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M22,28 H38 M22,24.5 v7 M38,24.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="32" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{jännite ja virta tunnetaan}$</div></foreignObject>
  <foreignObject x="78" y="161" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="220" y="159" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="160.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,200)">
  <rect x="3" y="20" width="42" height="20" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="18" y="23" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  <path d="M3,49 H45 M3,45 v8 M45,45 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19.5" y="52" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\ell$</div></foreignObject>
  <foreignObject x="53" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M57,20 L49,27" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M52.9,26.1 L49,27 L50.4,23.2" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="208" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{johtimen mitat ja aine}$</div></foreignObject>
  <foreignObject x="78" y="233" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="220" y="231" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="232.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <path d="M4,267.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,278)">
  <path d="M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="35" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="12" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="34" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="272" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{sarjaan kytketyt}$</div></foreignObject>
  <foreignObject x="78" y="297" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama virta}$</div></foreignObject>
  <rect x="78" y="322" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="323.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{kok} = \Sigma R$</div></foreignObject>
  <path d="M4,351.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,362)">
  <path d="M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="19" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="19" cy="54" r="2.2" fill="#1a4b2e"/>
  <rect x="38" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="42" cy="54" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="48" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="356" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{rinnan kytketyt}$</div></foreignObject>
  <foreignObject x="78" y="381" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama jännite}$</div></foreignObject>
  <rect x="78" y="406" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="407.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{kok} = \Sigma 1/R$</div></foreignObject>
  <path d="M4,435.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,446)">
  <path d="M2,32 H28 L58,10 M28,32 L58,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M4,24 L21,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,21.4 L21,24 L16.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="5" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_1$</div></foreignObject>
  <path d="M30,21 L44,11" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.5,11.7 L44,11 L41.6,16.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_2$</div></foreignObject>
  <path d="M30,43 L44,53" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.6,48.0 L44,53 L38.5,52.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="34" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_3$</div></foreignObject>
  </g>
  <foreignObject x="78" y="440" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{virta haarautuu}$</div></foreignObject>
  <foreignObject x="78" y="465" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{haarapiste}$</div></foreignObject>
  <rect x="78" y="490" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="491.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{t} = \Sigma I_\text{l}$</div></foreignObject>
  <path d="M4,519.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,524)">
  <path d="M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="37" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="6" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_1$</div></foreignObject>
  <foreignObject x="35" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_2$</div></foreignObject>
  <path d="M37,30 a10,10 0 1 1 -10,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M23,43.5 L27,39.5 L31,43.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15.5" y="24" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  </g>
  <foreignObject x="78" y="532" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{suljettu silmukka}$</div></foreignObject>
  <foreignObject x="78" y="557" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännitteet}$</div></foreignObject>
  <rect x="210" y="555" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="556.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,591.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,596)">
  <path d="M8,29 V20 H22 M38,20 H56 V56 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="20" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,8 V2 M20,11 L16,6 M40,11 L44,6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,36 H38 M22,32.5 v7 M38,32.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="39" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,28 L56,48" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,43.2 L56,48 L53.4,43.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="31" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="604" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{laitteen teho tai energia}$</div></foreignObject>
  <foreignObject x="78" y="629" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="153" y="627" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="157" y="628.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <path d="M4,663.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,674)">
  <rect x="2" y="5" width="27" height="55" rx="4" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <path d="M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="6" y="16" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M4,40 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,46 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="17.5" y="37" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  <rect x="35" y="7" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="668" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{paristolla on sisäinen vastus}$</div></foreignObject>
  <foreignObject x="78" y="693" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{johda silmukalla}$</div></foreignObject>
  <rect x="78" y="718" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="719.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,747.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 428" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä kytkentäkaavio ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on piirikuva. Varausta kulkee ajassa: virta on varaus jaettuna ajalla. Kuvassa johtimen poikkileikkauksen läpi kulkee positiivisia varauksia, varaus delta Q, ja virta I osoittaa oikealle. Jännite ja virta tunnetaan: resistanssi saadaan Ohmin laista, jännite on resistanssi kertaa virta. Kuvassa on paristo ja vastus R, jonka yli on jännite U ja jonka läpi kulkee virta I. Johtimen mitat ja aine: resistanssi on resistiivisyys kertaa pituus jaettuna poikkipinta-alalla. Kuvassa on johdin, jonka pituus on ell, poikkipinta-ala A ja aineen resistiivisyys rho. Sarjaan kytketyt: virta on sama ja kokonaisresistanssi on resistanssien summa. Kuvassa paristo ja kaksi vastusta R yksi ja R kaksi ovat peräkkäin samassa virtapiirissä, virta I. Rinnan kytketyt: jännite on sama ja kokonaisresistanssin käänteisluku on käänteislukujen summa. Kuvassa kaksi vastusta R yksi ja R kaksi on kytketty rinnan pariston yli. Virta haarautuu: haarapisteeseen tulevien virtojen summa on yhtä suuri kuin lähtevien. Kuvassa virta I yksi tulee haarapisteeseen ja jakautuu virroiksi I kaksi ja I kolme. Suljettu silmukka: jännitteiden summa on nolla. Kuvassa silmukassa ovat lähdejännite epsilon ja vastusten jännitteet delta V yksi ja delta V kaksi, ja nuoli kiertää silmukan. Laitteen teho tai energia: teho on jännite kertaa virta. Kuvassa lamppu on pariston yli, lampun jännite on U ja virta I. Paristolla on sisäinen vastus: napajännite johdetaan kiertämällä piiri, jännitteiden summa on nolla. Kuvassa pariston sisään on merkitty lähdejännite epsilon ja sisäinen vastus r katkoviivalla, ja ulkoinen vastus R on piirissä." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="465" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{piirrä kytkentä ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <rect x="1" y="18" width="62" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,14 V44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="11" cy="24" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M8.5,24 h5 M11,21.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M19.5,33 h5 M22,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="43" cy="26" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M40.5,26 h5 M43,23.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M51.5,33 h5 M54,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta Q$</div></foreignObject>
  <path d="M20,52 L44,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.2,49.4 L44,52 L39.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="45" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varausta kulkee ajassa}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{virta}$</div></foreignObject>
  <rect x="162" y="65" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="66.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M8,29 V16 H22 M38,16 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="22" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="25" y="-1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M22,28 H38 M22,24.5 v7 M38,24.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="32" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{jännite ja virta tunnetaan}$</div></foreignObject>
  <foreignObject x="436" y="67" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="578" y="65" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="582" y="66.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <rect x="3" y="20" width="42" height="20" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="18" y="23" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  <path d="M3,49 H45 M3,45 v8 M45,45 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19.5" y="52" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\ell$</div></foreignObject>
  <foreignObject x="53" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M57,20 L49,27" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M52.9,26.1 L49,27 L50.4,23.2" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{johtimen mitat ja aine}$</div></foreignObject>
  <foreignObject x="78" y="145" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="220" y="143" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="144.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <path d="M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="35" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="12" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="34" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{sarjaan kytketyt}$</div></foreignObject>
  <foreignObject x="436" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama virta}$</div></foreignObject>
  <rect x="436" y="156" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="157.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{kok} = \Sigma R$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <path d="M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="19" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="19" cy="54" r="2.2" fill="#1a4b2e"/>
  <rect x="38" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="42" cy="54" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="48" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{rinnan kytketyt}$</div></foreignObject>
  <foreignObject x="78" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama jännite}$</div></foreignObject>
  <rect x="78" y="240" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="241.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{kok} = \Sigma 1/R$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M2,32 H28 L58,10 M28,32 L58,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M4,24 L21,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,21.4 L21,24 L16.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="5" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_1$</div></foreignObject>
  <path d="M30,21 L44,11" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.5,11.7 L44,11 L41.6,16.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_2$</div></foreignObject>
  <path d="M30,43 L44,53" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.6,48.0 L44,53 L38.5,52.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="34" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_3$</div></foreignObject>
  </g>
  <foreignObject x="436" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{virta haarautuu}$</div></foreignObject>
  <foreignObject x="436" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{haarapiste}$</div></foreignObject>
  <rect x="436" y="240" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="241.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{t} = \Sigma I_\text{l}$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,274)">
  <path d="M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="37" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="6" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_1$</div></foreignObject>
  <foreignObject x="35" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_2$</div></foreignObject>
  <path d="M37,30 a10,10 0 1 1 -10,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M23,43.5 L27,39.5 L31,43.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15.5" y="24" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  </g>
  <foreignObject x="78" y="282" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{suljettu silmukka}$</div></foreignObject>
  <foreignObject x="78" y="307" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännitteet}$</div></foreignObject>
  <rect x="210" y="305" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="306.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,341.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,274)">
  <path d="M8,29 V20 H22 M38,20 H56 V56 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="20" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,8 V2 M20,11 L16,6 M40,11 L44,6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,36 H38 M22,32.5 v7 M38,32.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="39" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,28 L56,48" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,43.2 L56,48 L53.4,43.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="31" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="282" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{laitteen teho tai energia}$</div></foreignObject>
  <foreignObject x="436" y="307" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="511" y="305" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="515" y="306.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <path d="M362,341.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,352)">
  <rect x="2" y="5" width="27" height="55" rx="4" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <path d="M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="6" y="16" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M4,40 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,46 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="17.5" y="37" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  <rect x="35" y="7" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="346" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{paristolla on sisäinen vastus}$</div></foreignObject>
  <foreignObject x="78" y="371" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{johda silmukalla}$</div></foreignObject>
  <rect x="78" y="396" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="397.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,425.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 272" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä kytkentäkaavio ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin vieressä on piirikuva. Varausta kulkee ajassa: virta on varaus jaettuna ajalla. Kuvassa johtimen poikkileikkauksen läpi kulkee positiivisia varauksia, varaus delta Q, ja virta I osoittaa oikealle. Jännite ja virta tunnetaan: resistanssi saadaan Ohmin laista, jännite on resistanssi kertaa virta. Kuvassa on paristo ja vastus R, jonka yli on jännite U ja jonka läpi kulkee virta I. Johtimen mitat ja aine: resistanssi on resistiivisyys kertaa pituus jaettuna poikkipinta-alalla. Kuvassa on johdin, jonka pituus on ell, poikkipinta-ala A ja aineen resistiivisyys rho. Sarjaan kytketyt: virta on sama ja kokonaisresistanssi on resistanssien summa. Kuvassa paristo ja kaksi vastusta R yksi ja R kaksi ovat peräkkäin samassa virtapiirissä, virta I. Rinnan kytketyt: jännite on sama ja kokonaisresistanssin käänteisluku on käänteislukujen summa. Kuvassa kaksi vastusta R yksi ja R kaksi on kytketty rinnan pariston yli. Virta haarautuu: haarapisteeseen tulevien virtojen summa on yhtä suuri kuin lähtevien. Kuvassa virta I yksi tulee haarapisteeseen ja jakautuu virroiksi I kaksi ja I kolme. Suljettu silmukka: jännitteiden summa on nolla. Kuvassa silmukassa ovat lähdejännite epsilon ja vastusten jännitteet delta V yksi ja delta V kaksi, ja nuoli kiertää silmukan. Laitteen teho tai energia: teho on jännite kertaa virta. Kuvassa lamppu on pariston yli, lampun jännite on U ja virta I. Paristolla on sisäinen vastus: napajännite johdetaan kiertämällä piiri, jännitteiden summa on nolla. Kuvassa pariston sisään on merkitty lähdejännite epsilon ja sisäinen vastus r katkoviivalla, ja ulkoinen vastus R on piirissä." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="223" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="233" y="4" width="823" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{piirrä kytkentä ensin, sitten tunnusmerkki}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <rect x="1" y="18" width="62" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,14 V44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="11" cy="24" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M8.5,24 h5 M11,21.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M19.5,33 h5 M22,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="43" cy="26" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M40.5,26 h5 M43,23.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M51.5,33 h5 M54,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta Q$</div></foreignObject>
  <path d="M20,52 L44,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.2,49.4 L44,52 L39.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="45" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{varausta kulkee ajassa}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{virta}$</div></foreignObject>
  <rect x="162" y="65" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="66.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M8,29 V16 H22 M38,16 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="22" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="25" y="-1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M22,28 H38 M22,24.5 v7 M38,24.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="32" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{jännite ja virta tunnetaan}$</div></foreignObject>
  <foreignObject x="436" y="67" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="578" y="65" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="582" y="66.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,34)">
  <rect x="3" y="20" width="42" height="20" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="18" y="23" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  <path d="M3,49 H45 M3,45 v8 M45,45 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19.5" y="52" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\ell$</div></foreignObject>
  <foreignObject x="53" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M57,20 L49,27" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M52.9,26.1 L49,27 L50.4,23.2" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="794" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{johtimen mitat ja aine}$</div></foreignObject>
  <foreignObject x="794" y="67" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="936" y="65" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="940" y="66.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <path d="M720,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <path d="M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="35" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="12" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="34" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{sarjaan kytketyt}$</div></foreignObject>
  <foreignObject x="78" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama virta}$</div></foreignObject>
  <rect x="78" y="156" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="157.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{kok} = \Sigma R$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <path d="M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="19" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="19" cy="54" r="2.2" fill="#1a4b2e"/>
  <rect x="38" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="42" cy="54" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="48" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{rinnan kytketyt}$</div></foreignObject>
  <foreignObject x="436" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama jännite}$</div></foreignObject>
  <rect x="436" y="156" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="157.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{kok} = \Sigma 1/R$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,112)">
  <path d="M2,32 H28 L58,10 M28,32 L58,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M4,24 L21,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,21.4 L21,24 L16.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="5" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_1$</div></foreignObject>
  <path d="M30,21 L44,11" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.5,11.7 L44,11 L41.6,16.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_2$</div></foreignObject>
  <path d="M30,43 L44,53" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.6,48.0 L44,53 L38.5,52.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="34" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_3$</div></foreignObject>
  </g>
  <foreignObject x="794" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{virta haarautuu}$</div></foreignObject>
  <foreignObject x="794" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{haarapiste}$</div></foreignObject>
  <rect x="794" y="156" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="157.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{t} = \Sigma I_\text{l}$</div></foreignObject>
  <path d="M720,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <path d="M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="37" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="6" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_1$</div></foreignObject>
  <foreignObject x="35" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_2$</div></foreignObject>
  <path d="M37,30 a10,10 0 1 1 -10,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M23,43.5 L27,39.5 L31,43.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15.5" y="24" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  </g>
  <foreignObject x="78" y="204" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{suljettu silmukka}$</div></foreignObject>
  <foreignObject x="78" y="229" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännitteet}$</div></foreignObject>
  <rect x="210" y="227" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="228.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M8,29 V20 H22 M38,20 H56 V56 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="20" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,8 V2 M20,11 L16,6 M40,11 L44,6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,36 H38 M22,32.5 v7 M38,32.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="39" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,28 L56,48" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,43.2 L56,48 L53.4,43.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="31" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="204" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{laitteen teho tai energia}$</div></foreignObject>
  <foreignObject x="436" y="229" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="511" y="227" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="515" y="228.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,196)">
  <rect x="2" y="5" width="27" height="55" rx="4" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <path d="M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="6" y="16" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M4,40 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,46 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="17.5" y="37" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  <rect x="35" y="7" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="794" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{paristolla on sisäinen vastus}$</div></foreignObject>
  <foreignObject x="794" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{johda silmukalla}$</div></foreignObject>
  <rect x="794" y="240" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="241.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M720,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

Kun kokeessa on piiritehtävä, selvitä ensin kytkentä. Jos komponentit on kytketty sarjaan, niiden läpi kulkee sama virta. Jos komponentit on kytketty rinnan, niiden yli on sama jännite. Sen jälkeen Kirchhoffin lait ja Ohmin laki antavat virrat ja jännitteet. Teho ja energia lasketaan niiden avulla.

Nyt voimme vastata alun kysymykseen. Mökin laitteet on kytketty akkuun rinnan, joten kummankin laitteen yli on $12\,\text{V}$. LED-valot ottavat virran $\tfrac{6{,}0\,\text{W}}{12\,\text{V}} = 0{,}50\,\text{A}$ ja kylmälaukku $\tfrac{48\,\text{W}}{12\,\text{V}} = 4{,}0\,\text{A}$. Akusta lähtee näiden summa $4{,}5\,\text{A}$. Akun kapasiteetti on $100\,\text{Ah}$. Se riittää pelkille valoille $200\,\text{h}$ eli yli kahdeksan vuorokautta, mutta molemmille laitteille vain noin $22\,\text{h}$.

<svg data-fig="mokki" viewBox="0 0 600 356" role="img" aria-label="Kytkentäkaavio, ei mittakaavassa. Vasemmalla on 12 voltin akku. Akun plusnapa on ylhäällä. Akkuun on kytketty rinnan kaksi haaraa: LED-valot, joiden teho on 6,0 wattia, ja kylmälaukku, jonka teho on 48 wattia. Violetit nuolet näyttävät virran. Akun plusnavasta lähtee 4,5 ampeerin virta. Haarautumispisteessä se jakautuu kahteen osaan: 0,50 ampeeria menee LED-valoihin ja 4,0 ampeeria kylmälaukkuun. Haarojen virrat yhtyvät alajohtimessa ja palaavat akun miinusnapaan." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-mokki.webp" x="1.2" y="1.2" width="597" height="360.7" preserveAspectRatio="none"/>
  <foreignObject x="94" y="158.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="96" y="198.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$12\,\text{V}$</div></foreignObject>
  <foreignObject x="282" y="164.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{LED}$</div></foreignObject>
  <foreignObject x="282" y="198.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$6{,}0\,\text{W}$</div></foreignObject>
  <foreignObject x="436" y="164.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{kylmälaukku}$</div></foreignObject>
  <foreignObject x="436" y="198.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$48\,\text{W}$</div></foreignObject>
  <foreignObject x="120" y="25.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$4{,}5\,\text{A}$</div></foreignObject>
  <foreignObject x="153" y="252.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$0{,}50\,\text{A}$</div></foreignObject>
  <foreignObject x="326" y="252.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$4{,}0\,\text{A}$</div></foreignObject>
  <foreignObject x="120" y="329.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$4{,}5\,\text{A}$</div></foreignObject>
</svg>

```pysahdy
Miksi LED-valojen ja kylmälaukun yli on kummankin $12\,\text{V}$?
---
Laitteet on kytketty akkuun rinnan. Rinnan kytkettyjen komponenttien yli on sama jännite kuin lähteellä.
```

## Kaava: Tasavirtapiirit ja sähköenergia

### Virta, jännite ja resistanssi

```kaavat
sähkövirta :: I = \frac{\Delta Q}{\Delta t}
jännitehäviö johtimessa :: U = RI
johtimen resistanssi :: R = \rho\,\frac{\ell}{A}
```

missä $I$ on virta ($\text{A}$), $\Delta Q$ varaus, joka on kulkenut poikkileikkauksen läpi ($\text{C}$), $\Delta t$ aika ($\text{s}$), $U$ komponentin jännite ($\text{V}$), $R$ resistanssi ($\Omega$), $\rho$ resistiivisyys ($\Omega\cdot\text{m}$), $\ell$ johtimen pituus ($\text{m}$) ja $A$ poikkipinta-ala ($\text{m}^2$). Ohmin lain mukaan metallijohtimen resistanssi on vakio eli se ei muutu, kun lämpötila pysyy samana. Hehkulampun resistanssi kasvaa, kun lanka kuumenee. Virtamittari kytketään sarjaan ja jännitemittari rinnan.

### Kytkennät ja Kirchhoffin lait

```kaavat
sarjaan kytkettyjen vastusten kokonaisresistanssi :: R_\text{kok} = \Sigma R
rinnan kytkettyjen vastusten kokonaisresistanssi :: \frac{1}{R_\text{kok}} = \Sigma\frac{1}{R}
Kirchhoffin 1. laki :: \Sigma I_\text{t} = \Sigma I_\text{l}
Kirchhoffin 2. laki :: \Sigma \Delta V = 0
```

Ensimmäinen kaava antaa sarjaan kytkettyjen vastusten kokonaisresistanssin $R_\text{kok}$. Toinen kaava antaa rinnan kytkettyjen vastusten kokonaisresistanssin. Merkki $\Sigma$ tarkoittaa summaa. Virtalaissa $I_\text{t}$ ovat haarautumispisteeseen tulevat virrat ja $I_\text{l}$ siitä lähtevät virrat. Virtalaki pätee haarautumispisteessä eli kohdassa, jossa johto jakautuu. Se pätee, koska varaus säilyy. Jännitelaki pätee, kun silmukka eli suljettu reitti kierretään kerran. Potentiaali $V$ nousee lähteessä miinusnavalta plusnavalle. Vastuksessa potentiaali laskee virran suuntaan $RI$:n verran. Siksi rinnakkaisten haarojen yli on sama jännite.

### Teho ja energia

```kaavat
tehonkulutus johtimessa :: P = UI
teho :: P = \frac{W}{\Delta t}
```

missä $P$ on teho ($\text{W}$) ja $W$ sähköenergia, joka on muuttunut ajassa $\Delta t$ ($\text{J}$ tai $\text{kWh}$). Kaava $P = UI$ pätee kaikille komponenteille. Vastuksen tehon voi laskea myös pelkästä virrasta tai pelkästä jännitteestä. Silloin tehon kaavaan sijoitetaan Ohmin laki (Johda itse alla). Sarjaankytkennässä suurempi resistanssi saa suuremman tehon. Rinnankytkennässä pienempi resistanssi saa suuremman tehon. Energian yksiköt muunnetaan sijoittamalla: $1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3{,}6\,\text{MJ}$. Energialle käytetään kirjainta $W$, koska $E$ tarkoittaa lähdejännitettä.

```pysahdy
Kaksi vastusta on kytketty sarjaan. Kumpi saa suuremman tehon?
---
Se, jonka resistanssi on suurempi. Sarjassa virta $I$ on sama. Siksi teho $P = RI^2$ kasvaa resistanssin mukana.
```

```johda
Johda vastuksen teho $P$ kahdella tavalla: virran $I$ avulla ja jännitteen $U$ avulla.
---
Teho on $P = UI$. Ohmin lain mukaan vastuksen jännite on $U = RI$. Sijoitetaan jännite tehon kaavaan:

$$P = UI = RI \cdot I = RI^2$$

Ohmin laista saadaan myös virta $I = \tfrac{U}{R}$. Sijoitetaan virta tehon kaavaan:

$$P = UI = U \cdot \frac{U}{R} = \frac{U^2}{R}$$

Nämä muodot pätevät vain vastukselle, koska niissä käytetään Ohmin lakia.
```

### Paristo ja akku

Paristoa kuvataan mallilla. Mallissa lähdejännite $E$ ($\text{V}$) ja sisäinen resistanssi $R_\text{s}$ ($\Omega$) ovat sarjassa. Napajännite $U$ ($\text{V}$) on pariston napojen välinen jännite. Kun paristosta kulkee virta $I$, osa lähdejännitteestä kuluu pariston sisällä. Siksi napajännite on pienempi kuin lähdejännite. Ulkoisen piirin resistanssi on $R$ ($\Omega$).

<svg data-fig="piiri" viewBox="0 0 600 330" role="img" aria-label="Kytkentäkaavio ilman lukuarvoja. Vasemmalla on katkoviivalaatikko. Se on paristo. Laatikon sisällä on sarjassa lähdejännite E ja sisäinen resistanssi R s. Lähdejännite on piirretty jännitelähteen merkillä ja sisäinen resistanssi vastuksena. Laatikon oikeassa reunassa ovat pariston navat. Plusnapa on ylhäällä ja miinusnapa alhaalla. Napojen välissä on napajännite U. Napoihin on kytketty ulkoinen vastus R. Violetti virta I kulkee plusnavasta vastuksen R kautta takaisin miinusnapaan." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-piiri.webp" x="9.7" y="1.2" width="582.5" height="327.7" preserveAspectRatio="none"/>
  <foreignObject x="64" y="251" width="74" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px;color:#6b7480">$\text{paristo}$</div></foreignObject>
  <foreignObject x="184" y="121" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$+$</div></foreignObject>
  <foreignObject x="96" y="135.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$E$</div></foreignObject>
  <foreignObject x="91" y="190.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$R_\text{s}$</div></foreignObject>
  <foreignObject x="324" y="71" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$+$</div></foreignObject>
  <foreignObject x="324" y="223" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$-$</div></foreignObject>
  <foreignObject x="248" y="145.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$U$</div></foreignObject>
  <foreignObject x="494" y="165.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$R$</div></foreignObject>
  <foreignObject x="380" y="19.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
</svg>

```pysahdy
Miksi pariston napajännite on pienempi kuin lähdejännite, kun piirissä kulkee virta?
---
Osa lähdejännitteestä kuluu pariston sisäisessä resistanssissa. Napajännite on $U = E - R_\text{s}I$.
```

```johda
Pariston napoihin kytketään vastus $R$. Johda piirissä kulkeva virta $I$ ja pariston napajännite $U$.
---
Kierretään piiri kerran virran suuntaan. Käytetään Kirchhoffin 2. lakia. Lähteessä potentiaali nousee lähdejännitteen $E$ verran. Sisäisessä resistanssissa potentiaali laskee $R_\text{s}I$ ja ulkoisessa vastuksessa $RI$:

$$E - R_\text{s}I - RI = 0$$

Ratkaistaan virta:

$$I = \frac{E}{R + R_\text{s}}$$

Napajännite on ulkoisen vastuksen jännite. Se on lähdejännite, josta on vähennetty sisäisen resistanssin jännitehäviö:

$$U = RI = E - R_\text{s}I$$
```

```kaavat
sähkövirta :: I = \frac{\Delta Q}{\Delta t}
```

missä $Q$ on akun kapasiteetti ($\text{Ah}$ tai $\text{C}$) eli varaus $\Delta Q$, jonka akku antaa ajassa $\Delta t$. Malli olettaa, että $E$ ja $R_\text{s}$ pysyvät vakioina. Akun energia on $W = UQ$, missä $U$ on nimellisjännite eli akkuun merkitty jännite. Latauksen aikana virta kulkee akun läpi toiseen suuntaan. Silloin napajännite on suurempi kuin lähdejännite.

Pariston $(I, U)$-kuvaaja on laskeva suora. Suora leikkaa pystyakselin kohdassa, jossa jännite on lähdejännite $E$. Vaaka-akselin se leikkaa oikosulkuvirran $I_\text{k} = \tfrac{E}{R_\text{s}}$ kohdalla. Suoran kulmakerroin on $-R_\text{s}$.

<svg data-fig="napa" viewBox="0 0 600 380" role="img" aria-label="Kaavakuva ilman lukuarvoja: pariston napajännite U virran I funktiona. Laskeva suora alkaa pystyakselilta lähdejännitteen E kohdalta. Se leikkaa vaaka-akselin oikosulkuvirran I k kohdalla. Suoralle on piirretty kulmakertoimen kolmio. Kolmion vaakasivu on delta I ja pystysivu delta U. Kulmakerroin on miinus R s. Suoran yläpäässä virrat ovat pieniä, ja napajännite on melkein E." style="max-width:100%;font-size:24px">
  <line x1="79" y1="320" x2="484" y2="320" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,320 L483,326 L483,314 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="321" x2="80" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,34 L86,47 L74,47 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="50" y="325.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$I$</div></foreignObject>
  <foreignObject x="70" y="3.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <polyline points="80,103.5 431,320" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="80" cy="103.5" r="6" fill="#1971c2"/>
  <foreignObject x="48" y="89" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$E$</div></foreignObject>
  <circle cx="431" cy="320" r="6" fill="#c92a2a"/>
  <foreignObject x="414.5" y="331.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$I_\text{k}$</div></foreignObject>
  <line x1="177.5" y1="163.5" x2="314" y2="163.5" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="314" y1="163.5" x2="314" y2="248" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="229" y="129" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\Delta I$</div></foreignObject>
  <foreignObject x="326" y="191" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\Delta U$</div></foreignObject>
  <foreignObject x="298.5" y="106" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{kulmakerroin } {-R_\text{s}}$</div></foreignObject>
</svg>

## Yleisiä virheitä {Virheet}

- **Virta kuluu.** Komponenttiin tulee sama virta kuin siitä lähtee. Komponentissa muuttuu energia, ei virta.
- **Lähteen jännite sarjavastukselle.** Sarjaan kytketyn vastuksen yli on vain osa lähteen jännitteestä. Laske ensin virta ja sitten $U_1 = R_1 I$.
- **Käänteisluku unohtuu.** Kun lasket rinnankytkennän, saat ensin $\tfrac{1}{R}$. Se pitää lopuksi kääntää. Kokonaisresistanssi on pienempi kuin pienin haaran resistanssi.
- **Hehkulamppu Ohmin lain mukaan.** Kuuman langan resistanssi on suurempi. Siksi lampun resistanssi lasketaan suhteena $U : I$ jokaisessa kohdassa erikseen.
- **Napajännite on aina merkitty jännite.** Kun paristosta otetaan virtaa, napajännite on $R_\text{s} I$:n verran pienempi kuin lähdejännite.
- **Kilowattitunti tehona.** $\text{kWh}$ on energian yksikkö. Kilowatit kerrotaan tunneilla, ja minuutit muutetaan ensin tunneiksi.
- **Milliampeeritunnit energiana.** $\text{mAh}$ on varauksen yksikkö. Siksi akkuja verrataan energian $W = UQ$ avulla.

## Kertaa tarvittaessa {Kertaa}

- Piirin suureet: [*Virtapiiri, sähkövirta ja jännite*](fy6-1.html), [*Mittaukset virtapiirissä*](fy6-2.html) ja [*Resistanssi ja Ohmin laki*](fy6-3.html).
- Kytkennät: [*Vastusten sarja- ja rinnankytkennät*](fy6-4.html) ja [*Kirchhoffin lait ja potentiaali virtapiirissä*](fy6-5.html).
- Teho ja energia: [*Sähköteho ja vastuksen lämpeneminen*](fy6-6.html) ja [*Sähköenergia kotona*](fy6-7.html).
- Lähteet: [*Lähdejännite ja sisäinen resistanssi*](fy6-8.html) ja [*Akut ja latauspiiri*](fy6-9.html).

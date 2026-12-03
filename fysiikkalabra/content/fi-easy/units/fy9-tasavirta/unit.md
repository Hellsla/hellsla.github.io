# Tasavirtapiirit ja sähköenergia

> **Miksi** mökin akku riittää pelkille LED-valoille yli viikon, mutta kylmälaukun kanssa vain vuorokauden?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: punainen kesämökki järven rannalla iltahämärässä. Taivas on ylhäällä tummansininen ja taivaanrannassa lämpimän oranssi. Taivaalla on kuunsirppi ja muutama tähti. Mökin ikkunoista loistaa lämmin keltainen valo. Pihalla on aurinkopaneeli telineen päällä. Sen johto kulkee harmaaseen akkulaatikkoon, joka on mökin seinällä. Kuistin portailla on sininen kylmälaukku. Rannassa on laituri ja soutuvene. Taustalla näkyy vastarannan kuusimetsä, ja mökin vieressä kasvaa koivu ja kuusia." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Tasavirtapiirissä lähde pitää yllä **jännitettä**. Jännite ajaa piirin läpi **virran**. Virran suuruuden määrää koko piirin resistanssi. Siksi sama paristo antaa eri laitteille eri virrat. Virta ei kulu komponentissa eli piirin osassa. Komponentti muuttaa sähköenergiaa, jota varaukset kuljettavat, valoksi, liikkeeksi tai sisäenergiaksi. **Teho** kertoo, kuinka nopeasti energia muuttuu.

<svg data-fig="kartta" viewBox="0 0 380 2090" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Piirrä kytkentäkaavio ensin ja katso, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on piirikuva. Varausta kulkee ajassa: virta on varaus jaettuna ajalla. Kuvassa johtimen poikkileikkauksen läpi kulkee positiivisia varauksia, varaus delta Q, ja virta I osoittaa oikealle. Jännite ja virta tunnetaan: resistanssi saadaan Ohmin laista, jännite on resistanssi kertaa virta. Kuvassa on paristo ja vastus R, jonka yli on jännite U ja jonka läpi kulkee virta I. Johtimen mitat ja aine: resistanssi on resistiivisyys kertaa pituus jaettuna poikkipinta-alalla. Kuvassa on johdin, jonka pituus on ell, poikkipinta-ala A ja aineen resistiivisyys rho. Sarjaan kytketyt: virta on sama ja kokonaisresistanssi on resistanssien summa. Kuvassa paristo ja kaksi vastusta R yksi ja R kaksi ovat peräkkäin samassa virtapiirissä, virta I. Rinnan kytketyt: jännite on sama ja kokonaisresistanssin käänteisluku on käänteislukujen summa. Kuvassa kaksi vastusta R yksi ja R kaksi on kytketty rinnan pariston yli. Virta haarautuu: haarapisteeseen tulevien virtojen summa on yhtä suuri kuin lähtevien. Kuvassa virta I yksi tulee haarapisteeseen ja jakautuu virroiksi I kaksi ja I kolme. Suljettu silmukka: jännitteiden summa on nolla. Kuvassa silmukassa ovat lähdejännite epsilon ja vastusten jännitteet delta V yksi ja delta V kaksi, ja nuoli kiertää silmukan. Laitteen teho tai energia: teho on jännite kertaa virta. Kuvassa lamppu on pariston yli, lampun jännite on U ja virta I. Paristolla on sisäinen vastus: napajännite johdetaan kiertämällä piiri, jännitteiden summa on nolla. Kuvassa pariston sisään on merkitty lähdejännite epsilon ja sisäinen vastus r katkoviivalla, ja ulkoinen vastus R on piirissä." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1978" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{piirrä kytkentä ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{varausta kulkee ajassa}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{virta}$</div></foreignObject>
  <rect x="232" y="142" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="145" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <rect x="8" y="18" width="128" height="32" rx="2" fill="#e9ecef" stroke="#8a96a3" stroke-width="2"/>
  <line x1="72" y1="12" x2="72" y2="56" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <circle cx="24" cy="30" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="19" y="23.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="44" cy="40" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="39" y="33.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="58" cy="28" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="53" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="88" cy="36" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="83" y="29.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="108" cy="28" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="103" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="122" cy="42" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="117" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <line x1="84" y1="61" x2="117" y2="61" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="118" y1="61" x2="110" y2="65.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="118" y1="61" x2="110" y2="56.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="124" y="54.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  <foreignObject x="57" y="1.5" width="30" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta Q$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{jännite ja virta tunnetaan}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="262" y="364" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="367" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="20" y1="14" x2="61" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="83" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="61" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="66" y="-4.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R$</div></foreignObject>
  <line x1="61" y1="28" x2="83" y2="28" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="61" y1="24" x2="61" y2="32" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="83" y1="24" x2="83" y2="32" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="65" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{johtimen mitat ja aine}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistanssi}$</div></foreignObject>
  <rect x="242" y="586" width="120" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="246" y="589" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <rect x="14" y="24" width="96" height="26" rx="2" fill="#e9ecef" stroke="#8a96a3" stroke-width="2"/>
  <path d="M110,24 A7,13 0 0 1 110,50 A7,13 0 0 1 110,24 Z" fill="#cfd4da" stroke="#8a96a3" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="55" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\rho$</div></foreignObject>
  <line x1="14" y1="60" x2="110" y2="60" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="14" y1="56" x2="14" y2="64" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="56" x2="110" y2="64" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="55" y="53.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\ell$</div></foreignObject>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$A$</div></foreignObject>
  <line x1="128" y1="29" x2="117" y2="33.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="116" y1="34" x2="121.5" y2="27" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="116" y1="34" x2="125" y2="35" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  </g>
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{sarjaan kytketyt}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama virta}$</div></foreignObject>
  <rect x="222" y="808" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="226" y="811" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{kok} = \Sigma R$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <line x1="20" y1="14" x2="41" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="63" y1="14" x2="81" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="103" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="41" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="81" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="43" y="-4.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R_1$</div></foreignObject>
  <foreignObject x="83" y="-4.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R_2$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{rinnan kytketyt}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sama jännite}$</div></foreignObject>
  <rect x="212" y="1030" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="1033" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{kok} = \Sigma 1/R$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <line x1="20" y1="14" x2="110" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="110" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="14" x2="20" y2="32" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="42" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="70" y1="14" x2="70" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="48" x2="70" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <rect x="65.5" y="26" width="9" height="22" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="70" cy="14" r="2.6" fill="#1f2933"/>
  <circle cx="70" cy="58" r="2.6" fill="#1f2933"/>
  <line x1="110" y1="14" x2="110" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="110" y1="48" x2="110" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <rect x="105.5" y="26" width="9" height="22" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="110" cy="14" r="2.6" fill="#1f2933"/>
  <circle cx="110" cy="58" r="2.6" fill="#1f2933"/>
  <foreignObject x="78" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$R_1$</div></foreignObject>
  <foreignObject x="118" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$R_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1312" x2="30" y2="1312" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{virta haarautuu}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{haarapiste}$</div></foreignObject>
  <rect x="212" y="1252" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="1255" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{t} = \Sigma I_\text{l}$</div></foreignObject>
  <rect x="40" y="1282" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1286) scale(1.6)">
  <line x1="8" y1="37" x2="60" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="60" y1="37" x2="104" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="60" y1="37" x2="104" y2="60" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <circle cx="60" cy="37" r="2.6" fill="#1f2933"/>
  <line x1="14" y1="26" x2="41" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="42" y1="26" x2="34" y2="30.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="42" y1="26" x2="34" y2="21.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="18.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_1$</div></foreignObject>
  <line x1="78" y1="20" x2="97" y2="10.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="10" x2="93" y2="17.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="10" x2="89" y2="9.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="104.5" y="5.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_2$</div></foreignObject>
  <line x1="78" y1="54" x2="97" y2="63.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="64" x2="89" y2="64.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="64" x2="93" y2="56.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="104.5" y="55.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_3$</div></foreignObject>
  </g>
  <line x1="14" y1="1534" x2="30" y2="1534" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1430" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1440.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{suljettu silmukka}$</div></foreignObject>
  <line x1="40" y1="1470" x2="362" y2="1470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1476" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{jännitteet}$</div></foreignObject>
  <rect x="232" y="1474" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1477" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <rect x="40" y="1504" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1508) scale(1.6)">
  <line x1="20" y1="14" x2="41" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="63" y1="14" x2="81" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="103" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="41" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="81" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <path d="M72,24 A14,14 0 1 1 58,38" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M58,32 L54,40 L62,40 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="4" y="30.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\varepsilon$</div></foreignObject>
  <foreignObject x="39" y="-4.5" width="26" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta V_1$</div></foreignObject>
  <foreignObject x="79" y="-4.5" width="26" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta V_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1756" x2="30" y2="1756" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1652" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1662.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{laitteen teho tai energia}$</div></foreignObject>
  <line x1="40" y1="1692" x2="362" y2="1692" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1698" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{teho}$</div></foreignObject>
  <rect x="262" y="1696" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1699" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <rect x="40" y="1726" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1730) scale(1.6)">
  <line x1="20" y1="14" x2="62" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="72" cy="14" r="9" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="65.5" y1="7.5" x2="78.5" y2="20.5" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="65.5" y1="20.5" x2="78.5" y2="7.5" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="5.5" x2="58" y2="2.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="1" x2="72" y2="-4" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="5.5" x2="86" y2="2.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="58" y1="30" x2="86" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="58" y1="26" x2="58" y2="34" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="86" y1="26" x2="86" y2="34" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="65" y="32.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
  <line x1="14" y1="1978" x2="30" y2="1978" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1874" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1884.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{paristolla on sisäinen vastus}$</div></foreignObject>
  <line x1="40" y1="1914" x2="362" y2="1914" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1920" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{johda silmukalla}$</div></foreignObject>
  <rect x="232" y="1918" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1921" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <rect x="40" y="1948" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1952) scale(1.6)">
  <rect x="10" y="6" width="46" height="62" rx="6" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="30" y1="14" x2="61" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="83" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="30" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="58" x2="30" y2="54" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="14" x2="30" y2="16" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="37" x2="30" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <rect x="25.5" y="15" width="9" height="22" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="21" y1="45" x2="39" y2="45" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="25" y1="51" x2="35" y2="51" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="61" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="66" y="-4.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R$</div></foreignObject>
  <foreignObject x="42" y="41.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\varepsilon$</div></foreignObject>
  <foreignObject x="38" y="19.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$r$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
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

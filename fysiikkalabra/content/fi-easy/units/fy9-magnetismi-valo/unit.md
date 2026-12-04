# Magnetismi, induktio ja valo

> **Miksi** saaren mökeille tuleva sähkö kulkee merikaapelissa $20\,\text{kV}$:n jännitteellä, vaikka mökeissä käytetään $230\,\text{V}$:n jännitettä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: saaristomaisema poikkileikkauksena iltahämärässä. Vasemmalla on mantereen ranta. Siellä on voimajohdon pylväs ja harmaa muuntamo. Muuntamosta lähtee tumma merikaapeli. Kaapeli laskeutuu kalliorantaa pitkin meren pohjaan, kulkee veden alla hiekkapohjaa pitkin ja nousee oikealla saareen. Saaressa on toinen pieni muuntamo ja punainen mökki. Mökin ikkunasta loistaa valo. Mökin takana on koivu ja kuusi. Taivaanrannassa näkyy kaukaisia saaria." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus

Moduulin ilmiöt liittyvät kahteen kenttään. **Magneettikenttä** $\overline{B}$ ei vaikuta levossa olevaan varaukseen. Liikkuvaan varaukseen ja virtajohtimeen se kohdistaa voiman, kun liike tai virta ei ole kentän suuntainen. Kohdistaa tarkoittaa, että voima vaikuttaa niihin. Voima on kohtisuorassa sekä liikettä että kenttää vastaan. **Muuttuva magneettivuo** synnyttää jännitteen. Magneettivuo kertoo, kuinka paljon magneettikenttää kulkee pinnan läpi. Generaattori, muuntaja, induktioliesi ja pyörrevirtajarru toimivat tämän ilmiön avulla. Sähkökenttä ja magneettikenttä voivat muuttua ja synnyttää toisensa. Silloin syntyy **sähkömagneettinen aalto**. Sen näkyvä osa on valo.

```pysahdy
Mitä käämin magneettivuolle täytyy tapahtua, jotta käämiin indusoituu jännite?
---
Magneettivuon täytyy muuttua. Jos vuo pysyy samana, jännitettä ei synny.
```

<svg data-fig="kartta" viewBox="0 0 380 2210" role="img" aria-label="Tunnistuskaavio: mistä tunnistan, mitä lakia käytän? Tee ensin kuva ja merkitse suunnat, ja katso sitten, mikä tehtävän tunnusmerkki sopii. Jokaisen tunnusmerkin alla on kuva; paperin sisään suuntautuva magneettikenttä on piirretty rasteina. Hiukkanen liikkuu kentässä: magneettinen voima on varaus kertaa nopeus kertaa kohtisuora magneettivuon tiheys. Kuvassa positiivinen hiukkanen liikkuu nopeudella v kentässä B ja voima F M on kohtisuorassa nopeutta vastaan. Virtajohdin kentässä: voima on virta kertaa johtimen pituus kertaa kohtisuora magneettivuon tiheys. Kuvassa johtimessa kulkee virta I kentässä B ja voima F M on kohtisuorassa johdinta vastaan. Hiukkanen kiertää ympyrää: magneettinen voima on keskeisvoima, ja säde on massa kertaa nopeus jaettuna varauksen ja magneettivuon tiheyden tulolla. Kuvassa hiukkanen kiertää kentässä ympyrärataa, nopeus v on tangentin suuntainen ja voima F M osoittaa keskipisteeseen. Magneettivuo muuttuu: käämiin indusoituva jännite on miinus kierrosluku kertaa vuon muutos jaettuna ajalla. Kuvassa magneetti liikkuu nopeudella v kohti käämiä ja käämin läpi menevä vuo Φ muuttuu, jolloin indusoituu jännite e. Muuntaja: kierroslukujen suhde on jännitteiden suhde. Kuvassa on rautasydän ja sen ympärillä kaksi käämiä, kierrosluvut N yksi ja N kaksi ja jännitteet U yksi ja U kaksi. Generaattori pyörii: indusoituvan jännitteen huippuarvo on kierrosluku kertaa pinta-ala kertaa magneettivuon tiheys kertaa kaksi pii kertaa taajuus. Kuvassa suorakulmainen kela, pinta-ala A, pyörii kulmanopeudella omega magneettikentässä B. Valo kulkee aineesta toiseen: taittumisessa käytetään Snellin lakia. Kuvassa valo tulee aineesta n yksi aineeseen n kaksi tulokulmalla alfa ja taittuu kulmaan beeta pinnan normaaliin nähden. Valo ei pääse ulos aineesta: kokonaisheijastuksen rajakulman sini on taitekertoimien suhde. Kuvassa valo osuu aineesta n yksi rajapintaan rajakulmalla alfa r ja heijastuu takaisin. Valo osuu hilaan: hilayhtälö on rakovälin ja kulman sinin tulo yhtä suuri kuin kertaluku kertaa aallonpituus. Kuvassa valo osuu hilaan, jonka rakoväli on d, ja taipuu suuntaan, jonka kulma on alfa." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2098" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{mistä tunnistan lain?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{kuva ja suunnat ensin, sitten tunnusmerkki}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{hiukkanen liikkuu kentässä}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="232" y="142" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="145" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <circle cx="50" cy="48" r="6" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="47" y1="48" x2="53" y2="48" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="50" y1="45" x2="50" y2="51" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="58" y1="48" x2="99" y2="48" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="100" y1="48" x2="92" y2="52.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="100" y1="48" x2="92" y2="43.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="106" y="41.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="50" y1="42" x2="50" y2="23" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,16 L53.5,24 L46.5,24 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="56" y="17.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="109" y="16.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{B}$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{virtajohdin kentässä}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voima}$</div></foreignObject>
  <rect x="232" y="364" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="367" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="26" y="40" width="92" height="8" rx="2" fill="#e9ecef" stroke="#8a96a3" stroke-width="2"/>
  <line x1="44" y1="44" x2="91" y2="44" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="92" y1="44" x2="84" y2="48.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="92" y1="44" x2="84" y2="39.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="98" y="37.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  <line x1="72" y1="40" x2="72" y2="21" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,14 L75.5,22 L68.5,22 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="80" y="17.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="109" y="16.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{B}$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{hiukkanen kiertää ympyrää}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{keskeisvoima}$</div></foreignObject>
  <rect x="232" y="586" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="589" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <circle cx="62" cy="37" r="24" fill="none" stroke="#1971c2" stroke-width="2"/>
  <circle cx="62" cy="61" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="67" y1="61" x2="91" y2="61" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="92" y1="61" x2="84" y2="65.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="92" y1="61" x2="84" y2="56.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="98" y="52.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="62" y1="56" x2="62" y2="48" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,41 L65.5,49 L58.5,49 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="30" y="40.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <line x1="62" y1="37" x2="79" y2="20" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <foreignObject x="80" y="20.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="883" x2="30" y2="883" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{magneettivuo muuttuu}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induktio}$</div></foreignObject>
  <rect x="44" y="836" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="839" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <rect x="40" y="868" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,872) scale(1.6)">
  <path d="M92,18 Q100,37 92,56" fill="none" stroke="#1f2933" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M102,18 Q110,37 102,56" fill="none" stroke="#1f2933" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M112,18 Q120,37 112,56" fill="none" stroke="#1f2933" stroke-width="2.2" stroke-linejoin="round"/>
  <rect x="14" y="28" width="22" height="18" rx="2" fill="#ffd8d8" stroke="#1f2933" stroke-width="2"/>
  <rect x="36" y="28" width="22" height="18" rx="2" fill="#d8e6ff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="21" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$N$</div></foreignObject>
  <foreignObject x="43" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$S$</div></foreignObject>
  <line x1="60" y1="37" x2="83" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="84" y1="37" x2="76" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="84" y1="37" x2="76" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="62.5" y="17.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="122" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$e$</div></foreignObject>
  <foreignObject x="98" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Phi$</div></foreignObject>
  </g>
  <line x1="14" y1="1135" x2="30" y2="1135" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1016" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1026.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{muuntaja}$</div></foreignObject>
  <line x1="40" y1="1056" x2="362" y2="1056" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1062" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kierrokset ja jännite}$</div></foreignObject>
  <rect x="44" y="1088" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1091" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <rect x="48" y="12" width="48" height="50" rx="2" fill="none" stroke="#868e96" stroke-width="8"/>
  <path d="M44,20 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,28 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,36 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,44 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,52 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,20 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,28 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,36 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,44 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,52 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="13" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$N_1$</div></foreignObject>
  <foreignObject x="15" y="55.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U_1$</div></foreignObject>
  <foreignObject x="113" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$N_2$</div></foreignObject>
  <foreignObject x="113" y="55.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1372" x2="30" y2="1372" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{generaattori pyörii}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{huippujännite}$</div></foreignObject>
  <rect x="212" y="1312" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="1315" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <rect x="40" y="1342" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1346) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="42" y="20" width="60" height="34" rx="2" fill="none" stroke="#1f2933" stroke-width="3"/>
  <path d="M118,30 A14,14 0 1 1 118,44" fill="none" stroke="#e8590c" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M118,44 l-5,-8 l10,0 z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="108" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\omega$</div></foreignObject>
  <foreignObject x="68" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  <foreignObject x="21" y="16.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{B}$</div></foreignObject>
  </g>
  <line x1="14" y1="1609" x2="30" y2="1609" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1490" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1500.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{valo kulkee aineesta toiseen}$</div></foreignObject>
  <line x1="40" y1="1530" x2="362" y2="1530" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1536" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{taittuminen}$</div></foreignObject>
  <rect x="44" y="1562" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1565" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snellin laki}$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <rect x="6" y="4" width="132" height="33" fill="#fbfaf6"/>
  <rect x="6" y="37" width="132" height="33" fill="#cfe5f5"/>
  <line x1="6" y1="37" x2="138" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="8" x2="72" y2="66" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <line x1="46.5" y1="6.5" x2="71.5" y2="36" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="37" x2="63.5" y2="34" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="70.5" y2="28" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="88.5" y2="72.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="73.5" x2="81.5" y2="68" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="89" y1="73.5" x2="89.5" y2="64" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="62" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$\alpha$</div></foreignObject>
  <foreignObject x="78" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\beta$</div></foreignObject>
  <foreignObject x="118" y="5.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_1$</div></foreignObject>
  <foreignObject x="118" y="53.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1861" x2="30" y2="1861" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{valo ei pääse ulos aineesta}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kokonaisheijastus}$</div></foreignObject>
  <rect x="44" y="1814" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1817" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <rect x="40" y="1846" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1850) scale(1.6)">
  <rect x="6" y="4" width="132" height="33" fill="#fbfaf6"/>
  <rect x="6" y="37" width="132" height="33" fill="#cfe5f5"/>
  <line x1="6" y1="37" x2="138" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="8" x2="72" y2="66" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <line x1="45" y1="66.5" x2="71.5" y2="37.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="37" x2="70" y2="46" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="63.5" y2="40" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="98" y2="66" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="99" y1="66.5" x2="90" y2="64" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="99" y1="66.5" x2="97" y2="58" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="52" y="45.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="118" y="5.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_2$</div></foreignObject>
  <foreignObject x="118" y="53.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_1$</div></foreignObject>
  </g>
  <line x1="14" y1="2098" x2="30" y2="2098" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1994" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="2004.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{valo osuu hilaan}$</div></foreignObject>
  <line x1="40" y1="2034" x2="362" y2="2034" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="2040" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interferenssi}$</div></foreignObject>
  <rect x="212" y="2038" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="2041" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <rect x="40" y="2068" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,2072) scale(1.6)">
  <line x1="40" y1="4" x2="40" y2="70" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="40" y1="15" x2="40" y2="21" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="40" y1="27" x2="40" y2="33" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="40" y1="39" x2="40" y2="45" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="40" y1="51" x2="40" y2="57" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="6" y1="37" x2="35" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="36" y1="37" x2="28" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="36" y1="37" x2="28" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="44" y1="37" x2="110.5" y2="18" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="111.5" y1="17.5" x2="105" y2="24" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="111.5" y1="17.5" x2="102.5" y2="15.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="44" y1="37" x2="123" y2="37" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="37" x2="116" y2="41.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="37" x2="116" y2="32.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <path d="M70,37 A26,26 0 0 0 66.5,30.5" fill="none" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="78" y="23.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\alpha$</div></foreignObject>
  <line x1="32" y1="18" x2="32" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="29" y1="18" x2="35" y2="18" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="29" y1="30" x2="35" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="18" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$d$</div></foreignObject>
  </g>
</svg>

Kokeen tehtävissä kannattaa ensin kysyä: mikä muuttuu? Jos vuo ei muutu, jännitettä ei synny. Kun valo siirtyy aineesta toiseen, taajuus säilyy eli pysyy samana. Nopeus ja aallonpituus kuitenkin muuttuvat. Valon värit sekä kirkkaat ja tummat kohdat selittyvät joko taittumisella tai interferenssillä. Interferenssi tarkoittaa, että aallot yhdistyvät ja vahvistavat tai heikentävät toisiaan. Tehtävässä on tunnistettava, kummasta ilmiöstä on kyse.

Nyt voimme vastata alun kysymykseen. Kaapelia pitkin siirretään mantereelta $40\,\text{kW}$:n teho. Kaapelin resistanssi on $0{,}50\,\Omega$. Jos jännite olisi $230\,\text{V}$, kaapelissa kulkisi virta $I = \tfrac{P}{U} \approx 174\,\text{A}$. Silloin kaapelin resistanssissa sisäenergiaksi muuttuisi noin $15\,\text{kW}$ eli $38\,\%$ tehosta. Häviöteho johdetaan kohdassa *Induktio ja vaihtovirta*. Jännitteellä $20\,\text{kV}$ virta on vain $2{,}0\,\text{A}$, ja häviö on $2{,}0\,\text{W}$. Häviö tarkoittaa tehoa, joka muuttuu kaapelin sisäenergiaksi eikä tule perille. Muuntajat nostavat jännitteen mantereella ja laskevat sen saaressa.

<svg data-fig="siirto" viewBox="0 0 600 360" role="img" aria-label="Kaavakuva mittakaavassa: sama 40 kilowatin teho siirretään kaapelilla. Kaapelin resistanssi on 0,50 ohmia. Ylempi palkki: jännitteellä 230 volttia virta on 174 ampeeria. Palkin ruskeanpunainen osa on teho, joka muuttuu kaapelin sisäenergiaksi. Se on 15 kilowattia eli 38 prosenttia koko palkista. Alempi palkki: jännitteellä 20 kilovolttia virta on 2,0 ampeeria. Sisäenergiaksi muuttuu vain 2,0 wattia eli 0,005 prosenttia. Palkissa tämä osa on ohuempi kuin viiva." style="max-width:100%;font-size:24px">
  <foreignObject x="194.5" y="7.5" width="211" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$P = 40\,\text{kW},\ R = 0{,}50\,\Omega$</div></foreignObject>
  <foreignObject x="24" y="59.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U = 230\,\text{V}$</div></foreignObject>
  <foreignObject x="481" y="59.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I \approx 174\,\text{A}$</div></foreignObject>
  <rect x="24" y="100" width="552" height="46" rx="4" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="367.5" y="100" width="208.5" height="46" fill="#8f3b1b"/>
  <rect x="24" y="100" width="552" height="46" rx="4" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="36" y="108.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{perille } 25\,\text{kW}$</div></foreignObject>
  <foreignObject x="494" y="108.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$15\,\text{kW}$</div></foreignObject>
  <foreignObject x="456" y="155.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#8f3b1b">$\text{häviö } 38\,\%$</div></foreignObject>
  <foreignObject x="24" y="199.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U = 20\,\text{kV}$</div></foreignObject>
  <foreignObject x="481" y="199.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I = 2{,}0\,\text{A}$</div></foreignObject>
  <rect x="24" y="240" width="552" height="46" rx="4" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="574" y="240" width="2" height="46" fill="#8f3b1b"/>
  <rect x="24" y="240" width="552" height="46" rx="4" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="36" y="248.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{perille lähes } 40\,\text{kW}$</div></foreignObject>
  <foreignObject x="343" y="295.5" width="233" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#8f3b1b">$\text{häviö } 2{,}0\,\text{W} = 0{,}005\,\%$</div></foreignObject>
</svg>

## Kaava: Magnetismi, induktio ja valo

### Magneettikenttä ja voimat

```kaavat
varattuun hiukkaseen kohdistuva magneettinen voima :: F_\text{M} = QvB_\perp
suoraan johtimeen kohdistuva magneettinen voima :: F_\text{M} = I\ell B_\perp
suoran virtajohtimen magneettivuon tiheys :: B = \frac{\mu_0}{2\pi r}\,I
pitkän käämin magneettivuon tiheys :: B = N\,\frac{\mu_0}{\ell}\,I
```

missä $F_\text{M}$ on magneettinen voima ($\text{N}$), $Q$ varaus ($\text{C}$), $v$ vauhti ($\text{m/s}$), $B$ magneettivuon tiheys ($\text{T}$), $\alpha$ nopeuden tai johtimen ja kentän välinen kulma, $B_\perp = B\sin\alpha$ se osa kentästä, joka on kohtisuorassa nopeutta tai johdinta vastaan, $r$ etäisyys johtimesta ($\text{m}$), $I$ virta ($\text{A}$), $\ell$ johtimen tai käämin pituus ($\text{m}$), $N$ kierrosten lukumäärä ja $\mu_0 = 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. Magneettinen voima ei muuta vauhtia. Johtimen kaava pätee pitkälle suoralle johtimelle. Käämin kaava pätee pitkän käämin keskellä.

Varattu hiukkanen liikkuu homogeenisessa magneettikentässä. Homogeeninen kenttä on joka kohdassa samanlainen. Hiukkasen massa on $m$ ($\text{kg}$), varaus $Q$ ja vauhti $v$. Nopeus on kohtisuorassa kenttää vastaan. Silloin magneettinen voima on koko ajan kohtisuorassa nopeutta vastaan, ja hiukkanen kulkee ympyrärataa. Radan säde on $r$ ($\text{m}$).

```pysahdy
Miksi magneettinen voima ei muuta varatun hiukkasen vauhtia?
---
Voima on koko ajan kohtisuorassa nopeutta vastaan. Siksi se muuttaa vain liikkeen suuntaa.
```

<svg data-fig="ympyra" viewBox="0 0 600 420" role="img" aria-label="Kaavakuva: positiivinen hiukkanen homogeenisessa magneettikentässä. Kenttä osoittaa paperiin sisään (vihreät ristit). Hiukkasen rata on ympyrä, joka on piirretty katkoviivalla. Hiukkanen kiertää ympyrää vastapäivään. Radalla on neljä kohtaa. Niissä sininen nopeusnuoli on radan suuntainen. Punainen nuoli on magneettinen voima. Se osoittaa ympyrän keskipisteeseen, kohtisuoraan nopeutta vastaan. Säde r on merkitty keskipisteestä rataan." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-ympyra.webp" x="0" y="0" width="600" height="425" preserveAspectRatio="none"/>
  <foreignObject x="302" y="169.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r$</div></foreignObject>
  <foreignObject x="241" y="342" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="381" y="202" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="241" y="62" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="101" y="202" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="334" y="343.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="264" y="299.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="453" y="387.5" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}\ \text{paperiin}$</div></foreignObject>
</svg>

```johda
Varattu hiukkanen liikkuu vauhdilla $v$ kohtisuoraan homogeenista magneettikenttää $B$ vastaan. Hiukkasen massa on $m$ ja varaus $Q$. Johda hiukkasen ympyräradan säde $r$.
---
Magneettinen voima on kohtisuorassa nopeutta vastaan. Siksi voima ei muuta vauhtia. Se muuttaa vain liikkeen suuntaa. Hiukkanen on siis tasaisessa ympyräliikkeessä. Magneettinen voima on ainoa voima, joka vaikuttaa hiukkaseen. Newtonin 2. lain mukaan voima antaa hiukkaselle normaalikiihtyvyyden $a_\text{n} = \tfrac{v^2}{r}$:

$$F_\text{M} = ma_\text{n} = m\frac{v^2}{r}$$

Nopeus on kohtisuorassa kenttää vastaan. Siksi $B_\perp = B$. Varattuun hiukkaseen kohdistuva magneettinen voima on silloin $F_\text{M} = QvB$. Sijoitetaan voima yhtälöön:

$$QvB = m\frac{v^2}{r}$$

Jaetaan yhtälön molemmat puolet $v$:llä. Sitten ratkaistaan säde:

$$r = \frac{mv}{QB}$$

Tässä $Q$ on varauksen itseisarvo. Tulos pätee, kun vauhti on pieni verrattuna valon nopeuteen. Lisäksi painovoiman pitää olla hyvin pieni verrattuna magneettiseen voimaan.
```

### Induktio ja vaihtovirta

```kaavat
käämiin indusoituva jännite :: e = -N\frac{\Delta\Phi}{\Delta t}
generaattorissa käämiin indusoituvan sinimuotoisen vaihtojännitteen huippuarvo :: u_0 = NAB\cdot 2\pi f
sinimuotoisen vaihtojännitteen tehollinen arvo :: U_\text{eff} = \frac{u_0}{\sqrt{2}}
muuntaja :: \frac{N_1}{N_2} = \frac{U_1}{U_2} \approx \frac{I_2}{I_1}
```

missä $e$ on induktiojännite ($\text{V}$), $\Phi = BA$ magneettivuo ($\text{Wb}$), kun kenttä on kohtisuorassa pintaa $A$ vastaan, $u_0$ generaattorin jännitteen huippuarvo, $f$ pyörimistaajuus ($\text{Hz}$), $U_\text{eff}$ ja $u_0$ tehollinen arvo ja huippuarvo, indeksit $1$ ja $2$ muuntajan ensiö- ja toisiopuoli. Miinusmerkki on Lenzin laki: induktiovirta vastustaa vuon muutosta. Kun tanko liikkuu kentässä, sen jännite on $e = vB\ell$. Tämä pätee, kun nopeus $\overline{v}$, kenttä $\overline{B}$ ja tanko ovat kaikki kohtisuorassa toisiaan vastaan. Muuntajan yhtälö koskee vaihtojännitettä. Virtojen suhde on tasan yhtä suuri vain ideaalisessa muuntajassa. Ideaalisessa muuntajassa ei ole häviöitä.

Siirtojohtoa pitkin siirretään teho $P$ ($\text{W}$). Siirtojännite on $U$ ($\text{V}$), ja johdon resistanssi on $R$ ($\Omega$). Osa tehosta muuttuu johdon sisäenergiaksi. Sisäenergia siirtyy lämpönä ympäristöön. Tätä tehoa kutsutaan häviötehoksi $P_\text{h}$ ($\text{W}$). Häviöteho riippuu virrasta, joka kulkee johdossa.

```johda
Siirtojohtoa pitkin siirretään teho $P$ jännitteellä $U$. Johdon resistanssi on $R$. Johda johdon häviöteho $P_\text{h}$ ensin virran $I$ avulla ja sitten tehon $P$ ja jännitteen $U$ avulla.
---
Johdossa kulkeva virta saadaan siirrettävästä tehosta. Tehonkulutus johtimessa on $P = UI$. Siksi

$$I = \frac{P}{U}$$

Siirtojännite $U$ ei ole johdon yli. Johdon päiden välinen jännite on jännitehäviö johtimessa eli $RI$. Johdossa sisäenergiaksi muuttuva teho on tämän jännitteen ja virran tulo:

$$P_\text{h} = RI \cdot I = RI^2$$

Sijoitetaan virta tähän yhtälöön:

$$P_\text{h} = R\left(\frac{P}{U}\right)^2 = \frac{RP^2}{U^2}$$

Häviö on kääntäen verrannollinen siirtojännitteen neliöön. Oletetaan, että muuntaja nostaa siirtojännitteen $10$-kertaiseksi. Silloin virta pienenee kymmenesosaan, ja häviö pienenee sadasosaan.
```

### Valo

```kaavat
aaltoliikkeen perusyhtälö :: c = f\lambda
Wienin siirtymälaki :: \lambda_\text{max} = \frac{b}{T}
taittumislaki (Snellin laki) :: \frac{\sin\alpha_1}{\sin\alpha_2} = \frac{v_1}{v_2} = \frac{n_2}{n_1}
hilayhtälö :: d\sin\alpha = n\lambda
I = I_0\cos^2\theta
```

missä $c = 3{,}00 \cdot 10^8\,\text{m/s}$, $f$ taajuus, $\lambda$ aallonpituus, $T$ absoluuttinen lämpötila ($\text{K}$), $b = 2{,}898 \cdot 10^{-3}\,\text{m} \cdot \text{K}$, $n = \tfrac{c}{v}$ taitekerroin ja $v$ valon nopeus aineessa, $\alpha_1$ tulokulma ja $\alpha_2$ taitekulma normaalista, $d$ hilavakio, hilayhtälössä $\alpha$ maksimin suunta ja $n = 0, 1, 2, \ldots$ kertaluku (tässä $n$ ei ole taitekerroin; tehtävissä ja YO-vastauksissa kertaluku $k$) ja $I_0$ polarisoituneen valon intensiteetti ennen analysaattoria. Normaali on suora, joka on kohtisuorassa rajapintaa vastaan. Malusin laissa $\theta$ on kahden suunnan välinen kulma: polarisaation suunnan ja analysaattorin läpäisysuunnan. Ohuessa kalvossa matkaero on $2nd$, kun valo tulee lähes kohtisuoraan. Jos vain toinen heijastus kääntää aallon, $2nd = \left(k + \tfrac12\right)\lambda$ antaa vahvistavan interferenssin. Jos molemmat heijastukset kääntävät aallon, ehto on $2nd = k\lambda$.

Valo voi tulla aineesta, jossa taitekerroin on suurempi, aineeseen, jossa taitekerroin on pienempi ($n_1 > n_2$). Silloin taitekulma on suurempi kuin tulokulma. Rajakulma $\alpha_\text{r}$ on se tulokulma, jolla taitekulma on $90^\circ$. Kun tulokulma on suurempi kuin rajakulma, valo kokonaisheijastuu eli heijastuu kokonaan takaisin.

```pysahdy
Taittuuko valo kohti pinnan normaalia vai siitä poispäin, kun se tulee aineesta, jonka taitekerroin on suurempi, aineeseen, jonka taitekerroin on pienempi?
---
Silloin taitekulma on suurempi kuin tulokulma. Siksi säde taittuu pois normaalista.
```

<svg data-fig="rajakulma" viewBox="0 0 600 330" role="img" aria-label="Kaavakuva, ei lukuarvoja. Alhaalla on aine, jonka taitekerroin n 1 on suurempi. Ylhäällä on aine, jonka taitekerroin n 2 on pienempi. Pohjalla on lamppu. Se lähettää kaksi valonsädettä rajapintaan. Kohtiin, joissa säteet osuvat pintaan, on piirretty pinnan normaali katkoviivana. Vasemman säteen tulokulma on rajakulma alfa r. Sen taittunut säde kulkee pitkin rajapintaa. Taitekulma alfa 2 on siis 90 astetta. Heikko osa valosta heijastuu takaisin. Oikean säteen tulokulma on suurempi kuin rajakulma. Valo ei taitu ylempään aineeseen. Koko säde heijastuu takaisin. Tätä kutsutaan kokonaisheijastumiseksi." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-rajakulma.webp" x="1.2" y="1.2" width="597" height="335.8" preserveAspectRatio="none"/>
  <foreignObject x="226" y="195.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="309.5" y="81.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\alpha_2 = 90^\circ$</div></foreignObject>
  <foreignObject x="389.5" y="19.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_1 > \alpha_\text{r}$</div></foreignObject>
  <foreignObject x="24" y="85.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$n_2$</div></foreignObject>
  <foreignObject x="24" y="171.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$n_1$</div></foreignObject>
  <foreignObject x="300" y="275.5" width="270" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$\text{kokonaisheijastuminen}$</div></foreignObject>
</svg>

```johda
Valo tulee aineesta, jonka taitekerroin on $n_1$. Se osuu rajapintaan, jonka toisella puolella on aine, jonka taitekerroin on $n_2 < n_1$. Johda kokonaisheijastumisen rajakulma $\alpha_\text{r}$.
---
Taittumislaki (Snellin laki) kertoo, miten tulokulma $\alpha_1$ ja taitekulma $\alpha_2$ liittyvät toisiinsa:

$$\frac{\sin\alpha_1}{\sin\alpha_2} = \frac{n_2}{n_1}$$

Rajakulmalla taittunut säde kulkee pitkin rajapintaa. Silloin $\alpha_1 = \alpha_\text{r}$ ja $\alpha_2 = 90^\circ$. Tiedetään, että $\sin 90^\circ = 1$. Siksi saadaan

$$\sin\alpha_\text{r} = \frac{n_2}{n_1}$$

Jos tulokulma on suurempi, taittumislaista tulisi $\sin\alpha_2 > 1$. Se on mahdotonta. Silloin valo ei taitu toiseen aineeseen. Se heijastuu kokonaan takaisin.
```

## Yleisiä virheitä {Virheet}

- **Voima kentän suuntaan.** Magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan. Negatiiviseen varaukseen voima osoittaa vastakkaiseen suuntaan.
- **Suuri kenttä, suuri jännite.** Induktiojännite riippuu siitä, kuinka nopeasti vuo muuttuu. Se ei riipu vuon suuruudesta.
- **Lenz vastustaa kenttää.** Induktiovirta vastustaa vuon muutosta. Esimerkiksi rengas vetää magneettia, joka loittonee eli menee kauemmas.
- **Häviö kaavasta $\tfrac{U^2}{R}$.** Siirtojännite ei ole johdon yli. Laske ensin virta $I = \tfrac{P}{U}$. Laske sitten häviöteho johdon resistanssista ja virrasta.
- **Huippuarvo ja tehollinen arvo sekaisin.** Pistorasian $230\,\text{V}$ on tehollinen arvo.
- **Kulma pinnasta.** Tulokulma ja taitekulma mitataan normaalista.
- **Pieni kulma hilassa.** Laske kulma ensin tangentista $\tan\theta = \tfrac{x}{L}$. Laske sini vasta sitten.
- **Wien celsiusasteina.** Lämpötila on kelvineinä.

## Kertaa tarvittaessa {Kertaa}

- Kenttä ja voimat: [*Magneetit, magneettinen dipoli ja magneettikenttä*](fy7-1.html), [*Varatun hiukkasen liike sähkö- ja magneettikentässä*](fy7-2.html), [*Virtajohtimen ja käämin magneettikenttä*](fy7-3.html) ja [*Voima virtajohtimeen: sähkömoottori ja kaiutin*](fy7-4.html).
- Induktio: [*Sähkömagneettinen induktio*](fy7-5.html), [*Lenzin laki ja pyörrevirrat*](fy7-6.html), [*Generaattori ja vaihtovirta*](fy7-7.html) ja [*Muuntaja ja sähköenergian siirto*](fy7-8.html).
- Säteily ja valon kulku: [*Sähkömagneettinen säteily ja mustan kappaleen spektri*](fy7-9.html), [*Valon heijastuminen ja taittuminen*](fy7-10.html), [*Dispersio: prisma ja sateenkaari*](fy7-11.html) ja [*Kokonaisheijastuminen ja valokuitu*](fy7-12.html).
- Valo aaltona: [*Valon interferenssi ja diffraktio*](fy7-13.html), [*Ohuen kalvon interferenssi*](fy7-14.html) ja [*Valon polarisaatio*](fy7-15.html).
- Sovellukset: [*Soveltava luku: langaton lataus, induktioliesi ja kuituyhteys*](fy7-16.html).

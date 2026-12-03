# Ylioppilaskoe ja vastaustekniikka

> **Miksi** kaksi vastausta voi saada aivan eri pisteet, vaikka niissä on sama lopputulos?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: koepöytä vinosti ylhäältä. Pöydällä on kannettava tietokone. Sen näytöllä on kuvaaja: mittauspisteet ja niihin sovitettu nouseva suora. Tietokoneen vieressä ovat ruutuvihko, lyijykynä ja vesipullo. Vihkoon on piirretty lyijykynällä kappale ja nuolia. Seinällä on kello. Kuvassa ei ole tekstiä." class="fig-hero" style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy9koe-h-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef5f9"/><stop offset="1" stop-color="#e3dccb"/></linearGradient><linearGradient id="fy9koe-h-desk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b26a"/><stop offset="1" stop-color="#c79a52"/></linearGradient><linearGradient id="fy9koe-h-bottle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient></defs>
  <rect x="0" y="0" width="1200" height="600" fill="#f6f1e6"/>
  <rect x="0" y="0" width="1200" height="330" fill="url(#fy9koe-h-wall)"/>
  <rect x="0" y="330" width="1200" height="270" fill="url(#fy9koe-h-desk)"/>
  <line x1="0" y1="330" x2="1200" y2="330" stroke="#a97a35" stroke-width="4" stroke-linecap="butt"/>
  <circle cx="1040" cy="120" r="62" fill="#c4ccd4" stroke="#1f2933" stroke-width="3"/>
  <circle cx="1040" cy="120" r="52" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="1040" y1="78" x2="1040" y2="72" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1061" y1="83.5" x2="1064" y2="78.5" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1076.5" y1="99" x2="1081.5" y2="96" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1082" y1="120" x2="1088" y2="120" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1076.5" y1="141" x2="1081.5" y2="144" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1061" y1="156.5" x2="1064" y2="161.5" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1040" y1="162" x2="1040" y2="168" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1019" y1="156.5" x2="1016" y2="161.5" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1003.5" y1="141" x2="998.5" y2="144" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="998" y1="120" x2="992" y2="120" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1003.5" y1="99" x2="998.5" y2="96" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1019" y1="83.5" x2="1016" y2="78.5" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="1040" y1="120" x2="1017.5" y2="107" stroke="#1f2933" stroke-width="5" stroke-linecap="round"/>
  <line x1="1040" y1="120" x2="1074.5" y2="100" stroke="#1f2933" stroke-width="3" stroke-linecap="round"/>
  <circle cx="1040" cy="120" r="5" fill="#c92a2a"/>
  <path d="M380,92 L820,92 Q832,92 832,104 L832,372 L368,372 L368,104 Q368,92 380,92 Z" fill="#6c757d" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <rect x="388" y="112" width="424" height="244" rx="4" fill="#ffffff"/>
  <line x1="488.5" y1="330" x2="488.5" y2="140" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="546.5" y1="330" x2="546.5" y2="140" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="605" y1="330" x2="605" y2="140" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="663.5" y1="330" x2="663.5" y2="140" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="721.5" y1="330" x2="721.5" y2="140" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="292" x2="780" y2="292" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="254" x2="780" y2="254" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="216" x2="780" y2="216" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="178" x2="780" y2="178" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="429" y1="330" x2="786" y2="330" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M796,330 L785,335 L785,325 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="430" y1="331" x2="430" y2="134" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M430,124 L435,135 L425,135 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="430" y1="313.5" x2="774.5" y2="149.5" stroke="#1971c2" stroke-width="3.5" stroke-linecap="round"/>
  <circle cx="430" cy="312.5" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="484" cy="289.5" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="537.5" cy="260.5" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="591.5" cy="237" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="645.5" cy="211" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="699" cy="186.5" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="753" cy="159" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <path d="M330,372 L870,372 L920,420 L280,420 Z" fill="#c4ccd4" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <line x1="330" y1="381" x2="870" y2="381" stroke="#8a96a3" stroke-width="3" stroke-linecap="butt" stroke-dasharray="18 6"/>
  <line x1="342" y1="393" x2="858" y2="393" stroke="#8a96a3" stroke-width="3" stroke-linecap="butt" stroke-dasharray="18 6"/>
  <line x1="354" y1="405" x2="846" y2="405" stroke="#8a96a3" stroke-width="3" stroke-linecap="butt" stroke-dasharray="18 6"/>
  <rect x="560" y="404" width="80" height="10" rx="3" fill="#8a96a3"/>
  <path d="M70,430 L300,402 L330,560 L96,590 Z" fill="#ffffff" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="73" y1="448" x2="303.5" y2="419.5" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="76" y1="465.5" x2="306.5" y2="437" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="78.5" y1="483.5" x2="310" y2="454.5" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="81.5" y1="501" x2="313.5" y2="472" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84.5" y1="519" x2="316.5" y2="490" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="87.5" y1="536.5" x2="320" y2="507.5" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="90" y1="554.5" x2="323.5" y2="525" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="93" y1="572" x2="326.5" y2="542.5" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="426.5" x2="125" y2="586" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="127.5" y1="423" x2="154.5" y2="582.5" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="156" y1="419.5" x2="184" y2="579" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="185" y1="416" x2="213" y2="575" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="214" y1="412.5" x2="242" y2="571" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="242.5" y1="409" x2="271.5" y2="567.5" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="271" y1="405.5" x2="301" y2="564" stroke="#d0e6fb" stroke-width="1.5" stroke-linecap="butt"/>
  <path d="M165,478 L225,470 L232,512 L172,520 Z" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="199" y1="495" x2="203.5" y2="536" stroke="#c92a2a" stroke-width="3.5" stroke-linecap="butt"/>
  <path d="M205,548 L197.5,535.5 L209.5,534.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="199" y1="495" x2="193.5" y2="458" stroke="#c92a2a" stroke-width="3.5" stroke-linecap="butt"/>
  <path d="M192,446 L199.5,458 L188,459.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="199" y1="495" x2="256" y2="487.5" stroke="#c92a2a" stroke-width="3.5" stroke-linecap="butt"/>
  <path d="M268,486 L256,493.5 L254.5,482 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <path d="M318,452 L352,410 L362,418 L328,460 Z" fill="#ffc078" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M318,452 L328,460 L312,470 Z" fill="#f1dfb5" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M352,410 L362,418 L368,410 L358,402 Z" fill="#c92a2a" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <rect x="1118" y="330" width="46" height="200" rx="12" fill="url(#fy9koe-h-bottle)" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="1126" y="300" width="30" height="32" rx="5" fill="#1971c2" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="1126" y1="380" x2="1156" y2="380" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>
</svg>

## Koe ja ajankäyttö {Koe}

### Kokeen rakenne ja pisteytys
Fysiikan koe tehdään tietokoneella. Kirjoitat vastauksen tekstinä. Kaavat kirjoitat kaavaeditorilla. Kuvaajan tai piirroksen voit liittää vastaukseen kuvakaappauksena. Koe kestää kuusi tuntia. Kokeessa on 11 tehtävää. Vastaat enintään seitsemään. Yksi tehtävä on 15, 20 tai 30 pisteen arvoinen. Koko kokeesta saa yhteensä enintään 120 pistettä.

Koe on jaettu osiin. Jokaiselle osalle on oma enimmäismäärä vastauksia. Viime kokeissa osat ovat olleet nämä:

- **Osa I** on pakollinen. Siinä on yksi tehtävä, 20 pistettä. Tehtävässä voi olla monivalintoja, väittämiä ja lyhyitä avoimia kysymyksiä fysiikan eri aiheista.
- **Osa II**: valitse 4 tehtävää seitsemästä. Jokainen tehtävä on 15 pistettä. Tehtävissä vertaat, arvioit ja käytät fysiikan tietoja.
- **Osa III**: valitse 2 tehtävää kolmesta. Jokainen tehtävä on 20 pistettä. Tehtävissä on aineisto. Luet dataa, käsittelet ja muutat sitä ja teet siitä päätelmiä. Aineisto on myös useimmissa Osan II tehtävissä: viime kokeissa neljässä tai viidessä seitsemästä.

Tämä on viime kokeiden rakenne. Osien jako, tehtävien kysymystavat ja pistemäärät voivat muuttua. Tarkista voimassa oleva rakenne kokeen ohjeista.

### Säännöt, jotka kannattaa tietää
- **Älä jätä ylimääräisiä vastauksia.** Jos jätät arvosteltavaksi enemmän vastauksia kuin saa, pisteisiin lasketaan sallittu määrä vastauksia. Ne ovat ne vastaukset, joiden pistesumma on pienin. Ylimääräinen vastaus ei siis lisää pisteitä.
- **Merkkimäärän raja on mahdollinen.** Tehtävässä voi olla raja sille, kuinka monta merkkiä vastauksessa saa olla. Jos raja ylittyy, pisteitä vähennetään. Raja ja sen käyttö kerrotaan tehtävässä ja kokeen hyvän vastauksen piirteissä.
- **Tehtävä voi ylittää oppiaineen rajan.** Tehtävä voi nojata esimerkiksi laaja-alaiseen osaamiseen tai toisen aineen tuttuun asiaan. Toisen aineen yksityiskohtaisia tietoja ei kuitenkaan vaadita.

Lähde: Ylioppilastutkintolautakunta, [Reaaliaineiden kokeiden määräykset ja ohjeet](https://www.ylioppilastutkinto.fi/fi/tutkinnon-toimeenpano/maaraykset-ja-ohjeet/koekohtaiset-maaraykset-ja-ohjeet/reaaliaineiden), kohdat 2.1–2.5, luettu 2.12.2026.

### Tehtävien valinta
Katso kaikki tehtävät, ennen kuin valitset yhtään. Merkitse jokaisen tehtävän viereen, tunnetko ilmiön ja mitkä kohdat osaat. Valitse sitten tehtävät, joista saat todennäköisimmin pisteitä. Älä valitse tehtävää vain siksi, että aihe kuulostaa tutulta.

Vaikeassakin tehtävässä voi olla kohtia, jotka osaat. Pisteet kertyvät yleensä kohta kohdalta. Alun kohdat ovat usein helpompia kuin loppu. Lue siis kaikki kohdat, ennen kuin hylkäät tehtävän. Tarkista myös, ettei mikään kohta vaadi sellaista, mitä et osaa.

### Mihin moduuleihin tehtävät kuuluvat
Kuvassa näkyy, mihin moduuleihin valinnaiset tehtävät (tehtävät 2–11) kuuluvat. Katsottiin 52 tehtävää, jotka on valittu kaikista 16 kokeesta (kevät 2019 – syksy 2026). Jokainen tehtävä on laitettu yhteen pääosaan. Moni tehtävä kuitenkin käyttää useaa moduulia.

<svg data-fig="pie" viewBox="0 0 600 330" role="img" aria-label="Piirakkakuvio: fysiikan ylioppilaskokeen valinnaiset tehtävät (tehtävät 2–11) jaettuna moduuleihin. Katsottiin 52 tehtävää, ja luvut on pyöristetty. FY1 2 prosenttia, FY2 4, FY3 17, FY4 17, FY5 19, FY6 15, FY7 6 ja FY8 19 prosenttia. Alustava jako, ei virallinen tilasto." style="max-width:100%;font-size:24px">
  <path d="M300,165 L364.5,88.5 A100,100 0 0 1 373,96.5 Z" fill="#f1dfb5" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L373,96.5 A100,100 0 0 1 387.5,116 Z" fill="#ffc078" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L387.5,116 A100,100 0 0 1 384,219.5 Z" fill="#d0e6fb" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L384,219.5 A100,100 0 0 1 290.5,264.5 Z" fill="#b2f2bb" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L290.5,264.5 A100,100 0 0 1 203.5,191.5 Z" fill="#a5d8ff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L203.5,191.5 A100,100 0 0 1 223.5,100.5 Z" fill="#f2a69c" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L223.5,100.5 A100,100 0 0 1 251,77.5 Z" fill="#a9d1f0" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M300,165 L251,77.5 A100,100 0 0 1 364.5,88.5 Z" fill="#c4ccd4" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <line x1="310" y1="61.5" x2="434" y2="31.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="440" y="18.5" width="92" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$\text{FY8}\ 19\,\%$</div></foreignObject>
  <line x1="371.5" y1="89.5" x2="434" y2="67.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="440" y="54.5" width="80" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$\text{FY1}\ 2\,\%$</div></foreignObject>
  <line x1="384" y1="103.5" x2="434" y2="99.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="440" y="86.5" width="80" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$\text{FY2}\ 4\,\%$</div></foreignObject>
  <line x1="404" y1="168.5" x2="434" y2="169.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="440" y="156.5" width="92" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$\text{FY3}\ 17\,\%$</div></foreignObject>
  <line x1="345" y1="258.5" x2="434" y2="285.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="440" y="272.5" width="92" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$\text{FY4}\ 17\,\%$</div></foreignObject>
  <line x1="233.5" y1="85" x2="166" y2="62" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="80" y="49" width="80" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:22px">$\text{FY7}\ 6\,\%$</div></foreignObject>
  <line x1="198.5" y1="143" x2="166" y2="136.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="68" y="123.5" width="92" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:22px">$\text{FY6}\ 15\,\%$</div></foreignObject>
  <line x1="233" y1="244.5" x2="166" y2="267.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="68" y="254.5" width="92" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:22px">$\text{FY5}\ 19\,\%$</div></foreignObject>
</svg>

**Tämä on alustava jako, ei YTL:n virallinen tilasto.** Tehtäviä katsottiin vähän, ja luvut on pyöristetty kokonaisiksi prosenteiksi. Luvut näyttävät vain suunnan. Noin neljäsosa tehtävistä oli sellaisia, että jaon voisi tehdä toisinkin. Noin puolessa tehtävistä on kahden tai useamman moduulin asioita. FY1:n pieni osuus ei tarkoita, että mittaaminen ja mallintaminen eivät ole tärkeitä. Niitä tarvitaan myös muiden moduulien tehtävissä, esimerkiksi kuvaajissa ja kokeen suunnittelussa. Älä yritä arvata tulevan kokeen sisältöä tämän jaon avulla.

### Ajankäyttö
Lue ensin kokeen ohjeet. Niissä kerrotaan, mihin tehtäviin vastaat ja kuinka moneen. Jaa aika suunnilleen pisteiden mukaan. Kuusi tuntia on $360\,\text{min}$. Varaa lukemiseen, valintaan ja tarkistukseen yhteensä noin $50\,\text{min}$. Silloin Osalle I jää noin $60\,\text{min}$, jokaiselle Osan II tehtävälle noin $35\,\text{min}$ ja jokaiselle Osan III tehtävälle noin $55\,\text{min}$. Jos et pääse eteenpäin, kirjoita se, minkä osaat. Palaa tehtävään myöhemmin.

### Hyvän vastauksen piirteet
Ylioppilastutkintolautakunta julkaisee jokaiselle kokeelle hyvän vastauksen piirteet. Ne kertovat tehtävä kerrallaan, mitä vastauksessa pitää olla ja mistä pisteitä saa. Käytä niitä harjoitellessasi. Ratkaise vanha tehtävä ensin itse. Avaa piirteet vasta sen jälkeen ja pisteytä oma vastauksesi. Merkitse, mitkä kohdat puuttuivat. Pisteytys on aina tehtäväkohtaista. Yhden tehtävän piirteet eivät kerro toisen tehtävän pisteytystä. Piirteet löytyvät [lautakunnan sivulta](https://www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/hyvan-vastauksen-piirteet).

### Digitaaliset työvälineet ja Abitti 2
Koe tehdään Abitti 2 -koejärjestelmässä. Siinä on tekstin-, taulukko- ja piirto-ohjelmia sekä laskin- ja kuvaajatyökaluja. Ohjelmat ja niiden versiot muuttuvat. Harjoittele niillä ohjelmilla, jotka [Abitti 2 -ohje](tvt-abitti2.html) ja lautakunnan sivut nimeävät.

Valitse työkalu tehtävän mukaan. Kaavat kirjoitat kaavaeditorilla. Aineiston käsittelet taulukko-ohjelmassa. Kuvaajan liität kuvakaappauksena. Työkalu tekee työn, mutta vastaukseen kirjoitetaan silti, mitä teit ja miksi. Ohjelman antama luku ei ole vastaus (katso luku *Täydellinen ratkaisu*).

## Seitsemän tehtävätyyppiä {Tyypit}

Kokeen tehtävät ovat erilaisia. Tunnista ensin tehtävän tyyppi. Tyyppi kertoo, mitä vastauksessa pitää olla. Yksi tehtävä voi olla useaa tyyppiä. Aineistotehtävässä voi olla esimerkiksi lasku ja selitys.

| Tyyppi | Mitä kysytään | Miten vastaat |
|---|---|---|
| Monivalinta | oikea vaihtoehto tai väittämien arviointi | poista väärät vaihtoehdot fysiikan lailla, älä arvaa; kirjoita perustelu, jos sitä pyydetään |
| Laskennallinen | suureen arvo | täydellinen ratkaisu: malli, yhtälö, ratkaisu symboleilla, tulos yksiköineen |
| Sanallinen selitys | miksi jokin tapahtuu | käsite, laki, syy ja seuraus sekä suureyhtälö perusteluna |
| Graafinen | kuvaaja tai tulos kuvaajasta | akselit, pisteet, sovite, sen tulkinta ja tarkkuus |
| Aineisto | väite tai päätelmä aineistosta | viittaa aineistoon, yhdistä se fysiikkaan ja arvioi kriittisesti |
| Kokeellinen | tutkimuksen suunnittelu tai arviointi | menetelmä, välineet, muuttujat, suureen määritys ja luotettavuus |
| Aihealueita yhdistävä | tilanne, jossa tarvitaan monen luvun asioita | tunnista tilanteen osat ja valitse kuhunkin sopiva malli |

Seuraavat luvut näyttävät, miten kukin tyyppi vastataan.

## Täydellinen ratkaisu {Ydinajatus}

**Hyvästä vastauksesta lukija näkee, miten tulokseen päädyttiin. Pelkkä lopputulos ei riitä.** Siksi laskuun kirjoitetaan seitsemän vaihetta. Tämän kirjan esimerkit ja mallivastaukset käyttävät niitä. Perustelu kertoo, miksi juuri tämä laki pätee tässä tilanteessa. Esimerkiksi: kitkaa ei ole, olomuoto ei muutu tai tilavuus pysyy samana.

<svg data-fig="steps" viewBox="0 0 600 452" role="img" aria-label="Kaavio: täydellisen ratkaisun seitsemän vaihetta. Vaiheet ovat numeroituja kortteja allekkain. 1 Annettu ja kysytty: suureet yksiköineen. 2 Periaate: laki ja miksi se pätee. 3 Kaava ratkaistuna: kysytty symboleilla. 4 Muunnokset: perusyksiköihin. 5 Sijoitus: luvut yksiköineen. 6 Vastaus: yksikkö ja tarkkuus. 7 Järkevyys: arvio tai vertailu. Korttien välissä on nuolet ylhäältä alas." style="max-width:100%;font-size:24px">
  <rect x="16" y="14" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="39" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="26" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$1$</div></foreignObject>
  <foreignObject x="76" y="24.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Annettu ja kysytty}$</div></foreignObject>
  <foreignObject x="367" y="26.5" width="205" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{suureet yksiköineen}$</div></foreignObject>
  <line x1="46" y1="64" x2="46" y2="76" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <rect x="16" y="76" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="101" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="88" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$2$</div></foreignObject>
  <foreignObject x="76" y="86.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Periaate}$</div></foreignObject>
  <foreignObject x="367" y="88.5" width="205" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{laki ja miksi se pätee}$</div></foreignObject>
  <line x1="46" y1="126" x2="46" y2="138" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <rect x="16" y="138" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="163" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="150" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$3$</div></foreignObject>
  <foreignObject x="76" y="148.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Kaava ratkaistuna}$</div></foreignObject>
  <foreignObject x="367" y="150.5" width="205" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{kysytty symboleilla}$</div></foreignObject>
  <line x1="46" y1="188" x2="46" y2="200" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <rect x="16" y="200" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="225" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="212" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$4$</div></foreignObject>
  <foreignObject x="76" y="210.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Muunnokset}$</div></foreignObject>
  <foreignObject x="400" y="212.5" width="172" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{perusyksiköihin}$</div></foreignObject>
  <line x1="46" y1="250" x2="46" y2="262" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <rect x="16" y="262" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="287" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="274" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$5$</div></foreignObject>
  <foreignObject x="76" y="272.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Sijoitus}$</div></foreignObject>
  <foreignObject x="389" y="274.5" width="183" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{luvut yksiköineen}$</div></foreignObject>
  <line x1="46" y1="312" x2="46" y2="324" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <rect x="16" y="324" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="349" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="336" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$6$</div></foreignObject>
  <foreignObject x="76" y="334.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Vastaus}$</div></foreignObject>
  <foreignObject x="378" y="336.5" width="194" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{yksikkö ja tarkkuus}$</div></foreignObject>
  <line x1="46" y1="374" x2="46" y2="386" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <rect x="16" y="386" width="568" height="50" rx="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="46" cy="411" r="17" fill="#1f2933"/>
  <foreignObject x="36.5" y="398" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:22px;color:#ffffff">$7$</div></foreignObject>
  <foreignObject x="76" y="396.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Järkevyys}$</div></foreignObject>
  <foreignObject x="389" y="398.5" width="183" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:21px;color:#6b7480">$\text{arvio tai vertailu}$</div></foreignObject>
</svg>

Tämän kirjan mallivastauksissa vaiheilla on lyhyet otsikot. **Annettu** ja **Kysytty** ovat vaihe 1. **Periaate** on vaihe 2, **Kaava** vaihe 3, **Muunnokset** vaihe 4, **Sijoitus** vaihe 5, **Vastaus** vaihe 6 ja **Järkevyys** vaihe 7. Kun näet nämä otsikot ratkaisussa, tunnet samat seitsemän vaihetta.

### Ilmiöstä tulokseen
Seitsemän vaihetta kuljettaa ajatuksen ilmiöstä tulokseen. Taulukko näyttää, mihin vaiheeseen mikin osa kuuluu.

| Mitä vastauksessa osoitat | Vaihe |
|---|---|
| tunnistat ilmiön ja nimeät suureet | 1 Annettu ja kysytty |
| valitset mallin tai lain, perustelet sen ja kerrot oletukset | 2 Periaate |
| kirjoitat lähtöyhtälön ja ratkaiset kysytyn suureen | 3 Kaava ratkaistuna |
| näytät olennaiset vaiheet | 4 Muunnokset ja 5 Sijoitus |
| ilmoitat tuloksen yksikön kanssa ja sopivalla tarkkuudella | 6 Vastaus |
| arvioit, onko tulos mielekäs | 7 Järkevyys |

### Vaiheet eivät ole lomake
Seitsemän vaihetta on muistilista ajattelulle. Se ei ole kaava, joka pitää toistaa joka tehtävässä samanlaisena. Lyhyessä tehtävässä periaate ja järkevyys mahtuvat yhteen virkkeeseen. Jos muunnoksia ei tarvita, vaihe 4 jää pois. Pitkässä tehtävässä malli voi vaihtua kesken ratkaisun, ja jokainen vaihe tarvitsee tilaa. Kirjoita niin paljon, että lukija pysyy mukana ilman arvailua.

### Miksi pelkkä luku ei riitä
Tehtävä: *Kappale putoaa levosta $5{,}0\,\text{m}$:n korkeudelta. Määritä kappaleen nopeus juuri ennen maahan osumista. Ilmanvastus jätetään huomiotta.*

**Vastaus A.**

$$
v = \sqrt{2 \cdot 9{,}81 \cdot 5{,}0} = 9{,}9\,\text{m/s}
$$

**Vastaus B.**

- Ilmanvastus jätetään huomiotta, joten kappaleeseen vaikuttaa vain painovoima. Silloin mekaaninen energia säilyy. Valitaan nollataso maahan.
- Alussa kappale on levossa korkeudella $h$. Juuri ennen osumista sillä on nopeus $v$ ja korkeus on nolla: $mgh = \tfrac{1}{2}mv^2$.
- Massa supistuu, joten $v = \sqrt{2gh}$ ja $v = \sqrt{2 \cdot 9{,}81\,\tfrac{\text{m}}{\text{s}^2} \cdot 5{,}0\,\text{m}} \approx 9{,}9\,\tfrac{\text{m}}{\text{s}}$.
- Tuloksessa on kaksi merkitsevää numeroa, kuten korkeudessa. Nopeus on noin $36\,\text{km/h}$. Se sopii viiden metrin pudotukseen.

Molemmissa vastauksissa on sama luku. A ei kuitenkaan kerro, miksi lasku saa tehdä näin. Lukija ei tiedä, ymmärsikö vastaaja energian säilymisen vai muistiko hän vain kaavan. Oletus ilmanvastuksesta ja mallin perustelu puuttuvat. B näyttää, että vastaaja ymmärtää ilmiön.

Pisteytys on aina tehtäväkohtaista. Jos tämä olisi 6 pisteen tehtävä, ohje voisi antaa pisteen näistä: mallin valinta, mallin perustelu ja oletus, lähtöyhtälö, ratkaisu symboleilla, tulos yksiköineen ja järkevyys. Silloin A saisi vain tuloksen pisteen tai pari. B saisi kaikki. Toisessa tehtävässä pisteet jakautuisivat toisin.

Sama pätee ohjelmiin. Laskin tai symbolinen ohjelma antaa luvun tai lausekkeen. Se ei kerro, miksi malli pätee, eikä se huomaa väärin valittua oletusta. Ohjelman tulos auttaa vastauksessa, mutta se ei ole vastauksen perustelu.

### Ratkaise ensin symboleilla
Ratkaise kaavasta ensin kysytty suure. Sijoita luvut vasta sen jälkeen. Silloin lukija näkee, mistä tulos riippuu. Voit myös tarkistaa yksiköt. Esimerkki: kappale lähtee levosta ja kiihtyy tasaisesti. Sen kiihtyvyys ratkaistaan näin:

$$
s = \frac{1}{2}at^2 \quad\Rightarrow\quad a = \frac{2s}{t^2}
$$

Tässä $s$ on kuljettu matka, $t$ on aika ja $a$ on kiihtyvyys. Kaava pätee vain silloin, kun kiihtyvyys on vakio ja alkunopeus on nolla.

### Vastauksen tarkkuus
Älä pyöristä välituloksia. Pyöristä vain lopputulos. Lopputuloksessa on yhtä monta merkitsevää numeroa kuin epätarkimmassa mitatussa lähtöarvossa. Tarkat määrät eivät rajoita tarkkuutta. Tarkkoja ovat esimerkiksi kaavan kokonaislukukertoimet, kuten $2$ kaavassa $a = \tfrac{2s}{t^2}$, lasketut lukumäärät ja muunnoskertoimet, kuten $1\,\text{h} = 3600\,\text{s}$. Lopputulos tarvitsee yksikön. Ilman yksikköä luku ei kerro suuretta, eikä se ole vastaus.

## Selitys ja perustelu {Sanallinen}

Sanallisessa tehtävässä pisteet tulevat kahdesta asiasta: käytät fysiikan käsitteitä täsmällisesti, ja päättelysi etenee selvästi. Vastaus alkaa ilmiöstä. Sitten tulee laki tai malli. Lopuksi tulee päätelmä, joka vastaa kysymykseen.

### Täsmälliset käsitteet ja syy ja seuraus
Käytä käsitteitä niiden fysiikan merkityksessä. Voima, energia ja lämpötila eivät ole sama asia. Kirjoita syy ja seuraus kokonaan: mikä muuttuu, miksi se muuttuu ja mitä siitä seuraa. Vertaa kahta vastausta kysymykseen *Miksi putoavan kappaleen nopeus kasvaa?*

- Heikko: *Painovoima vetää kappaletta alaspäin, joten se kiihtyy.* Väite on totta, mutta se ei kerro, mistä nopeus riippuu.
- Parempi: *Painovoima tekee kappaleeseen työtä. Siksi liike-energia kasvaa yhtä paljon kuin potentiaalienergia pienenee: $\tfrac{1}{2}mv^2 = mgh$. Kun ilmanvastus jätetään huomiotta ja kappale putoaa levosta, massa supistuu. Silloin nopeus riippuu vain pudotuskorkeudesta.*

Liitä suureyhtälö perusteluun silloin, kun se näyttää, mistä riippuvuus tulee.

### Makro- ja mikrotaso
Ilmiön voi selittää kahdella tasolla. Makrotaso tarkoittaa asioita, jotka näet tai mittaat, kuten paine ja lämpötila. Mikrotaso tarkoittaa hiukkasia. Hyvä vastaus yhdistää ne. Esimerkki: kaasun paine kasvaa, kun lämpötila nousee ja tilavuus pysyy samana. Hiukkasten liike-energia kasvaa. Hiukkaset törmäävät seinään useammin ja voimakkaammin. Seinään kohdistuva voima pinta-alaa kohti kasvaa.

### Tehtävänannon rajaukset
Lue, millä perusteella selitys pyydetään. *Selitä energiaperiaatteella* ei tarkoita Newtonin lakeja. *Ilman laskemista* tarkoittaa, ettei lukuarvoja tarvita. Vastaa siihen, mitä kysytään. Älä kirjoita kaikkea, minkä tiedät aiheesta.

## Tehtäväsanat {Tehtavasanat}

Tehtävän sana kertoo, millainen vastaus kelpaa. Taulukon esimerkit ovat saman tilanteen, kappaleen $5{,}0\,\text{m}$:n pudotuksen, eri kysymyksiä.

| Sana | Esimerkki | Mitä vastauksessa pitää olla |
|---|---|---|
| laske | Laske nopeus juuri ennen maahan osumista. | täydellinen ratkaisu: malli ja sen perustelu, yhtälö, tulos yksiköineen |
| määritä | Määritä nopeus. | tulos valitulla tavalla: laskemalla, kuvaajasta tai aineistosta; tapa näkyviin |
| selitä | Selitä, miksi nopeus kasvaa. | syy ja seuraus fysiikan käsitteillä: ilmiö, laki, päätelmä |
| perustele | Perustele, että ilmanvastuksen voi jättää huomiotta. | väite ja sen tukena laki, lasku tai havainto |
| osoita | Osoita, että nopeus on $\sqrt{2gh}$. | päättely tai johto lähtötiedoista annettuun tulokseen, ei vain tulosta |
| vertaile | Vertaile putoamista Maassa ja Kuussa. | samat asiat molemmista ja niiden yhtäläisyydet ja erot |
| arvioi | Arvioi, kuinka paljon ilmanvastus muuttaa tulosta. | perustellut oletukset, karkea lasku ja sopiva tarkkuus |
| pohdi | Pohdi, miten tulos muuttuisi höyhenellä. | monta näkökulmaa ja niistä perusteltu kanta rajauksineen |

Kaksi muuta sanaa tulee usein. *Määritä graafisesti* tarkoittaa kuvaajaa aineistosta, sovitetta ja sovitteesta luettua arvoa. *Suunnittele* tarkoittaa muuttujia, vakiona pidettäviä suureita, mittauksia ja virhelähteitä.

## Kuvaajat ja kaavat koneella {Kuvaajat}

Kuvaajan akseleilla on suureet ja yksiköt. Kuvaajassa ovat kaikki mittauspisteet ja niihin sovitettu suora tai käyrä. Sovite kulkee pisteiden välistä. Pisteitä ei yhdistetä murtoviivaksi. Kulmakerroin luetaan sovitteelta. Valitse sovitteelta kaksi pistettä, jotka ovat kaukana toisistaan:

$$
k = \frac{\Delta x}{\Delta t}
$$

Tässä $\Delta x$ on suoran kahden pisteen pystykoordinaattien erotus ja $\Delta t$ vaakakoordinaattien erotus, koska $(t, x)$-kuvaajan pystyakselilla on $x$ ja vaaka-akselilla $t$. Yleensä kulmakerroin on pystysuora muutos jaettuna vaakasuoralla muutoksella. Kulmakertoimen yksikkö on pystyakselin yksikkö jaettuna vaaka-akselin yksiköllä.

<svg data-fig="graph" viewBox="0 0 600 400" role="img" aria-label="Kuvaaja mittakaavassa: kärryn paikka x metreinä ajan t funktiona sekunteina. Arvot ovat keksittyjä esimerkkejä. Seitsemän mittauspistettä ajanhetkillä 0–6 s nousee melkein suoraan. Pisteisiin on sovitettu suora, joka kulkee pisteiden välistä. Kulmakerroin luetaan suoralta kahdesta kaukana toisistaan olevasta pisteestä, (1,0 s; 1,02 m) ja (5,0 s; 3,50 m). Katkoviivakolmio näyttää: Δt = 4,0 s ja Δx = 2,48 m. Kulmakerroin on siis noin 0,62 m/s." style="max-width:100%;font-size:24px">
  <line x1="135.5" y1="350" x2="135.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="191.5" y1="350" x2="191.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="247" y1="350" x2="247" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="303" y1="350" x2="303" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="358.5" y1="350" x2="358.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="414.5" y1="350" x2="414.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="470" y1="350" x2="470" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="292" x2="470" y2="292" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="234" x2="470" y2="234" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="176" x2="470" y2="176" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="118" x2="470" y2="118" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="60" x2="470" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="79" y1="350" x2="484" y2="350" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,350 L483,356 L483,344 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="351" x2="80" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,34 L86,47 L74,47 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="135.5" y1="350" x2="135.5" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="125.5" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="191.5" y1="350" x2="191.5" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="181.5" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="247" y1="350" x2="247" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="237" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="303" y1="350" x2="303" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="293" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="358.5" y1="350" x2="358.5" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="348.5" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$5$</div></foreignObject>
  <line x1="414.5" y1="350" x2="414.5" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="404.5" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="470" y1="350" x2="470" y2="357" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="460" y="359.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$7$</div></foreignObject>
  <line x1="73" y1="292" x2="80" y2="292" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="277.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="73" y1="234" x2="80" y2="234" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="219.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="73" y1="176" x2="80" y2="176" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="161.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="73" y1="118" x2="80" y2="118" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="103.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="73" y1="60" x2="80" y2="60" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="45.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$5$</div></foreignObject>
  <foreignObject x="50" y="355.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="335.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="70" y="3.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$x\ (\text{m})$</div></foreignObject>
  <polyline points="80,326.5 447.5,89.5" fill="none" stroke="#1971c2" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="135.5" y1="291" x2="358.5" y2="291" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 5"/>
  <line x1="358.5" y1="291" x2="358.5" y2="147" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 5"/>
  <circle cx="80" cy="325.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="135.5" cy="293" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="191.5" cy="252.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="247" cy="219.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="303" cy="183" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="358.5" cy="148.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="414.5" cy="110" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="135.5" cy="291" r="10" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="358.5" cy="147" r="10" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="193" y="298.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\Delta t = 4{,}0\,\text{s}$</span></div></foreignObject>
  <foreignObject x="370.5" y="226.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\Delta x = 2{,}48\,\text{m}$</span></div></foreignObject>
  <foreignObject x="147" y="74.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$k = \tfrac{\Delta x}{\Delta t} \approx 0{,}62\,\tfrac{\text{m}}{\text{s}}$</span></div></foreignObject>
</svg>

Voit tehdä kuvaajan kuvaajaohjelmalla, esimerkiksi Graphical Analysisilla. Liitä silloin vastaukseen kuvakaappaus. Kuvassa pitää näkyä akselit, pisteet ja sovitteen yhtälö. Kirjoita myös tekstiin, mikä sovitteen kerroin vastaa mitäkin suuretta ja mitä siitä seuraa. Pelkkä ohjelman antama luku ei ole perusteltu vastaus.

### Mitä graafisessa vastauksessa osoitetaan
Kuvaajan tekeminen ei yksin riitä. Kirjoita vastaukseen myös nämä:

- **Miten tulos on määritetty.** Kulmakerroin luettiin sovitteelta kahdesta kaukana toisistaan olevasta pisteestä. Tai pinta-ala laskettiin kuvaajan ja akselin väliltä.
- **Miksi sovite on perusteltu.** Suora sopii, kun pisteet ovat suoran lähellä ja fysiikan malli ennustaa suoran. Jos malli ennustaa jotain muuta, linearisoi ensin.
- **Mitä kulmakerroin tai pinta-ala tarkoittaa.** Esimerkiksi jousen $(x, F)$-kuvaajassa kulmakerroin on jousivakio $k$ yksikössä $\text{N/m}$. Kuvaajan alle jäävä pinta-ala on jouseen tehty työ. Nopeuskuvaajassa pinta-ala on siirtymä.
- **Millä tarkkuudella tulos voidaan ilmoittaa.** Pisteiden hajonta kertoo tarkkuuden. Ilmoita tulos niin monella merkitsevällä numerolla kuin aineisto sallii. Älä ilmoita kaikkia numeroita, jotka ohjelma tulostaa.

## Aineisto- ja kokeelliset tehtävät {Aineisto}

Aineistotehtävässä ja kokeellisessa tehtävässä vastaus nojaa aineistoon tai suunnitelmaan. Pisteitä ei tule siitä, että kirjoitat kaiken, minkä aiheesta tiedät. Pisteitä tulee siitä, että käytät fysiikkaa juuri tämän aineiston tai tilanteen kanssa.

### Aineistotehtävä
- **Tunnista olennainen.** Aineistossa voi olla paljon asioita, jotka eivät liity kysymykseen. Merkitse se tieto, jota tarvitset.
- **Viittaa aineistoon.** Kirjoita, mistä luku tai havainto on: *taulukon toisen rivin mukaan*, *kuvaajan pisteestä*. Silloin lukija näkee, mihin päätelmä nojaa.
- **Käytä aineistoa aktiivisesti.** Laske, vertaa tai piirrä aineiston arvoista. Aineiston toistaminen omin sanoin ei ole vastaus.
- **Yhdistä omaan osaamiseesi.** Kerro, mikä fysiikan laki tai malli selittää aineiston.
- **Arvioi väitteitä kriittisesti.** Kysy, mistä väite on peräisin. Kysy myös, onko mittakaava tai yksikkö harhaanjohtava ja onko vertailukohta. Väite voi olla vain osittain oikea.

### Kokeellinen tehtävä
Kokeellisessa tehtävässä pitää tehdä suunnitelma, jonka toinen voi toistaa. Vastauksessa:

- kuvaat koejärjestelyn ja mittausvälineet,
- perustelet menetelmän fysiikalla: miksi juuri tämä mittaus kertoo kysytystä suureesta,
- selität, miten kysytty suure lasketaan mittauksista,
- nimeät muutettavan suureen, mitattavan suureen ja vakiona pidettävät suureet,
- arvioit luotettavuutta: mitä virhelähteitä on ja miten tulos paranee, kun mittaukset toistetaan tai menetelmää parannetaan,
- teet johtopäätökset vain aineiston perusteella.

Esimerkki: putoamiskiihtyvyyden mittaus. Mittaat pudotusajan $t$ eri korkeuksilta $h$. Päästät kappaleen putoamaan levosta. Malli $h = \tfrac{1}{2}gt^2$ antaa suoran, kun piirrät $h$ ajan neliön $t^2$ funktiona. Suoran kulmakerroin on $\tfrac{1}{2}g$. Toistat jokaisen mittauksen ja lasket keskiarvon. Suurin virhelähde on usein ajan mittaus käsin. Parempi tapa on valokenno tai videon katsominen kuva kerrallaan.

## Yleisiä virheitä {Virheet}

- Lopputuloksesta puuttuu yksikkö, tai siinä on liian monta merkitsevää numeroa.
- Välitulokset pyöristetään. Silloin lopputulokseen tulee suurempi virhe.
- Kaava kirjoitetaan, mutta ei perustella, miksi se pätee tilanteessa.
- Yksikköä ei muuteta: esimerkiksi $\text{km/h}$ jää muuttamatta yksikköön $\text{m/s}$ tai celsiusaste kelviniksi.
- Kulmakerroin lasketaan kahdesta vierekkäisestä mittauspisteestä eikä sovitteesta.
- Selitykseksi kirjoitetaan vain kaava. Syy ja seuraus puuttuvat.
- Tulosta ei verrata kokemukseen. Silloin selvä laskuvirhe jää huomaamatta.
- Vastaukseksi jää vain luku tai ohjelman antama tulos. Siitä ei näy, mikä malli pätee ja miksi.
- Tehtävän sana jää huomaamatta: *selitä* vastataan laskemalla tai *osoita* antamalla vain tulos.
- Vastaukseksi jätetään enemmän tehtäviä kuin sallittu. Silloin pienin pistesumma jää laskuun.

## Kertaa tarvittaessa {Kertaa}

- Merkitsevät numerot ja virhelähteet: luku [*Mittaaminen ja mittauksen luotettavuus*](fy1-3.html).
- Kuvaajan piirtäminen, sovite ja kulmakerroin: luku [*Graafinen esitys ja suoran sovittaminen*](fy1-4.html).
- Kokeen suunnittelu ja raportti: luku [*Oma kokeellinen tutkimus: suunnittelu, toteutus ja raportointi*](fy1-8.html).
- Täydellinen ratkaisu esimerkin avulla: luku [*Aineen lämpeneminen ja jäähtyminen*](fy3-6.html).
- Energiaperiaate ja mallin perustelu pudotuksessa: luku [*Mekaanisen energian säilyminen ja energiaperiaate*](fy4-8.html).

## Esimerkki

Kylpyammeeseen lasketaan $145\,\text{kg}$ vettä. Vesi lämpenee lämminvesivaraajassa. Sen lämpötila nousee $10{,}0\,{}^\circ\text{C}$:sta $38{,}0\,{}^\circ\text{C}$:een. Kuinka paljon energiaa veden lämmittäminen vaatii? Anna vastaus kilowattitunteina. Varaajan ja putkien lämpöhäviöitä ei oteta huomioon.

Esimerkin vaiheet ovat samat kuin mallivastausten otsikot. *Tunnetut ja kysytty* on Annettu ja Kysytty. *Kaava ratkaistuna* on Kaava. *Yksikkömuunnokset* on Muunnokset. *Tulos* on Vastaus.

<!-- vaihe -->

**Tunnetut ja kysytty.** Veden massa on $m = 145\,\text{kg}$. Alkulämpötila on $T_1 = 10{,}0\,{}^\circ\text{C}$ ja loppulämpötila $T_2 = 38{,}0\,{}^\circ\text{C}$. Taulukosta saadaan veden ominaislämpökapasiteetti $c = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$.

Kysytään lämpömäärää $Q$ kilowattitunteina.

<!-- vaihe -->

**Periaate.** Vesi lämpenee, mutta sen olomuoto ei muutu. Siksi veteen siirtyvä lämpömäärä on $Q = cm\Delta T$. Häviöitä ei oteta huomioon. Siksi varaaja antaa saman verran energiaa kuin vesi saa lämpöä.

<!-- vaihe -->

**Kaava ratkaistuna.** Kysytty suure on jo yksin vasemmalla puolella:
```kaavat
siirtynyt lämpömäärä :: Q = cm\Delta T
```

<!-- vaihe -->

**Yksikkömuunnokset.** Lämpötilaero on sama kelvineinä ja celsiusasteina: $\Delta T = T_2 - T_1 = 28{,}0\,\text{K}$. Lopuksi joulet muutetaan kilowattitunneiksi: $1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3{,}6 \cdot 10^{6}\,\text{J}$.

<!-- vaihe -->

**Sijoitus.** Sijoitetaan arvot ja yksiköt. Sitten muutetaan tulos kilowattitunneiksi:
```latex
\begin{aligned}
&Q = 4190\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}} \cdot 145\,\text{kg} \cdot 28{,}0\,\text{K} \\
&= 17\,011\,400\,\text{J} \\
&= \frac{17\,011\,400\,\text{J}}{3{,}6 \cdot 10^{6}\,\text{J/kWh}} \\
&= 4{,}7254\,\text{kWh}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Lämmittäminen vaatii noin $4{,}73\,\text{kWh}$ energiaa. Tuloksessa on kolme merkitsevää numeroa. Niin monta numeroa on myös massassa $145\,\text{kg}$ ja lämpötilaerossa $28{,}0\,\text{K}$.

<!-- vaihe -->

**Järkevyys.** Karkea arvio: $4000 \cdot 150 \cdot 30\,\text{J} \approx 18\,\text{MJ} = 5\,\text{kWh}$. Arvio on lähellä tulosta. Yksi täysi kylpy vaatii siis suunnilleen saman energian kuin $2\,\text{kW}$:n sähkölämmitin yli kahdessa tunnissa.

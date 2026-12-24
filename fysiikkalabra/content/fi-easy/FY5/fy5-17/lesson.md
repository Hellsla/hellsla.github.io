# Soveltava luku: ultraäänikuvaus ja maanjäristysaallot

> **Miksi** ultraäänilaite pystyy piirtämään kuvan kehon sisältä pelkkien kaikujen avulla? Miksi anturin alle levitetään ensin geeliä?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Kuvitus: ultraäänitutkimus raskauden aikana hämärässä huoneessa. Odottava äiti makaa tutkimuspöydällä. Hänen päänsä on kiilatyynyllä, ja hän katsoo näyttöä. Hoitaja istuu jakkaralla pöydän pääpuolella laitteen vieressä. Hän kurottaa äidin pään ohi ja painaa ultraäänianturia äidin vatsalle. Anturin alla iholla on läpikuultavaa geeliä. Toisella kädellä hoitaja säätää laitetta. Anturista lähtee kaaria vatsan sisään. Laitteen näytöllä on viuhkan muotoinen harmaasävykuva, ja siinä näkyy vauva." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-17-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Ydinajatus
### Kaiku kertoo syvyyden
Ultraääni on ääntä, jonka taajuus on yli $20\,\text{kHz}$. Ihminen ei kuule sitä, koska taajuus on liian suuri. Lääketieteellisessä kuvauksessa käytetään taajuuksia noin $2\text{–}15\,\text{MHz}$. Anturi lähettää kehoon lyhyen ultraäänipulssin ja kuuntelee sitten kaikuja. Pulssi osuu kahden kudoksen rajapintaan. Silloin osa pulssista heijastuu takaisin ja loppu jatkaa syvemmälle (luku *Aalto kohtaa esteen tai raon*). Jokainen rajapinta antaa siis oman kaikunsa. Laite mittaa, kuinka pitkän ajan kuluttua kukin kaiku palaa. Pulssi kulkee rajapintaan ja takaisin. Kaiun kulkuaikana se kulkee siis kaksi kertaa rajapinnan syvyyden. Laite olettaa, että ääni etenee pehmytkudoksessa keskimäärin nopeudella $1540\,\text{m/s}$. Sen avulla laite laskee jokaisen kaiun syvyyden.

<svg data-fig="kaiku" viewBox="0 0 600 380" role="img" aria-label="Kaavakuva, ei mittakaavassa. Ultraäänianturi on ihon päällä, ja anturin ja ihon välissä on ohut geelikerros. Ihon alla ovat allekkain rasvakerros, lihas ja luu. Sininen nuoli kuvaa anturista alaspäin etenevää pulssia ja sen nopeutta. Rasvan ja lihaksen rajapinnalta sekä lihaksen ja luun rajapinnalta palaa ylöspäin kaiku, jota kuvaavat ohuemmat siniset nuolet. Vasemmalla mittajana näyttää syvyyden d ihon pinnasta lihaksen ja luun rajapintaan." style="max-width:100%;font-size:24px">
  <image href="pics/fy5/fy5-17-kaiku.webp" x="0" y="1.2" width="597" height="386.8" preserveAspectRatio="none"/>
  <foreignObject x="236" y="191.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="312" y="207.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\text{kaiut}$</div></foreignObject>
  <foreignObject x="129" y="106.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$\text{pulssi}$</div></foreignObject>
  <foreignObject x="32" y="176.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$d$</div></foreignObject>
  <foreignObject x="436" y="69.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{geeli}$</div></foreignObject>
  <foreignObject x="436" y="106.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{rasva}$</div></foreignObject>
  <foreignObject x="436" y="205.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{lihas}$</div></foreignObject>
  <foreignObject x="436" y="307.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{luu}$</div></foreignObject>
</svg>

Anturia voi kallistaa, tai siinä voi olla rivi pieniä lähettimiä. Silloin pulsseja lähetetään moneen suuntaan. Kaikujen syvyyksistä ja voimakkuuksista syntyy kaksiulotteinen harmaasävykuva, B-kuva. Yksinkertaisin esitys on A-kuvaus eli kaikukäyrä. Sen vaaka-akselilla on aika pulssin lähettämisestä ja pystyakselilla kaiun voimakkuus. Kaikukäyrän piikki tarkoittaa rajapintaa. Piikin paikka kertoo, kuinka syvällä rajapinta on.

```pysahdy
Kaikukäyrän piikki on kohdassa $26\,\mu\text{s}$. Kuinka syvällä rajapinta on, kun $v = 1540\,\text{m/s}$?
---
Pulssi kulkee rajapintaan ja takaisin. Koko matka on $1540\,\text{m/s} \cdot 26\,\mu\text{s} \approx 4{,}0\,\text{cm}$. Rajapinta on puolet tästä eli noin $2{,}0\,\text{cm}$:n syvyydellä.
```

### Miksi geeliä tarvitaan
Heijastuvan osan suuruus riippuu siitä, kuinka erilaisia rajapinnan aineet ovat äänen kannalta. Pehmytkudokset muistuttavat toisiaan. Niiden rajapinnoilta heijastuu vain noin prosentti. Siksi suurin osa pulssista jatkaa syvemmälle ja tuottaa kaikuja myös syvemmistä rajapinnoista. Luun ja pehmytkudoksen rajapinnalta heijastuu noin $40\,\%$. Luu myös vaimentaa ääntä voimakkaasti. Siksi luun taakse jää varjo, josta ei palaa kaikuja. Ilman ja ihon rajapinnalta heijastuu noin $99{,}9\,\%$. Anturin ja ihon väliin voi jäädä ohutkin ilmakerros. Silloin melkein koko pulssi heijastuu takaisin jo iholta. Geeli työntää ilman pois. Geelin ja ihon rajapinnalta heijastuu vain noin $0{,}2\,\%$. Nämä prosentit ovat tyypillisiä mallin arvoja, kun aalto tulee kohtisuoraan. Todellinen osuus riippuu kudoksista ja siitä, missä kulmassa aalto osuu rajapintaan.

### Taajuus: tarkka kuva vai syvälle ulottuva kuva
Aallonpituus saadaan yhtälöstä $v = f\lambda$ (luku *Aaltojen synty ja eteneminen*). Taajuudella $5\,\text{MHz}$ ultraäänen aallonpituus pehmytkudoksessa on noin $0{,}3\,\text{mm}$. Pienimmät yksityiskohdat, jotka kuvassa erottuvat, ovat suunnilleen muutaman aallonpituuden kokoisia. Suuri taajuus ja lyhyt aallonpituus antavat siis tarkemman kuvan. Kudos kuitenkin muuttaa osan ääniaallon energiasta sisäenergiaksi. Tätä sanotaan vaimenemiseksi. Vaimeneminen kasvaa likimain suoraan verrannollisesti taajuuteen. Suurtaajuinen pulssi heikkenee siksi nopeasti, eikä sen kaiku palaa syvältä riittävän voimakkaana. Syvällä olevat elimet, kuten sydän ja maksa, kuvataan pienellä taajuudella. Pinnan lähellä olevat rakenteet, kuten jänteet ja kilpirauhanen, kuvataan suurella taajuudella.

<svg data-fig="taajuus" viewBox="0 0 600 404" role="img" aria-label="Kaavakuva: kaksi ultraäänianturia vierekkäin lähettää pulssin samaan kudokseen. Vasemmalla taajuus on 3 MHz ja aallonpituus noin 0,5 mm, oikealla taajuus 12 MHz ja aallonpituus noin 0,13 mm. Aaltorintamien välit on suurennettu noin 30-kertaisiksi, mutta niiden suhde neljä yhteen on oikea. Vasemman aallon rintamat haalistuvat hitaasti ja ulottuvat noin 17 cm:n syvyyteen, oikean aallon rintamat haalistuvat jo noin 4 cm:n syvyydellä. Syvyysasteikko vasemmalla on senttimetreinä." style="max-width:100%;font-size:24px">
  <rect x="96" y="76" width="470" height="288" fill="#f2a69c" fill-opacity="0.45"/>
  <line x1="96" y1="76" x2="566" y2="76" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="80" y1="76" x2="80" y2="348" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="74" y1="76" x2="80" y2="76" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="61.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$0$</div></foreignObject>
  <line x1="74" y1="156" x2="80" y2="156" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="141.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$5$</div></foreignObject>
  <line x1="74" y1="236" x2="80" y2="236" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="35" y="221.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$10$</div></foreignObject>
  <line x1="74" y1="316" x2="80" y2="316" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="35" y="301.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$15$</div></foreignObject>
  <foreignObject x="18" y="25.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{cm}$</div></foreignObject>
  <path d="M224,20 C224,-2 270,-10 300,-20" fill="none" stroke="#6c757d" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
  <rect x="182" y="20" width="96" height="46" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="186" y="54" width="88" height="10" fill="#8a96a3"/>
  <foreignObject x="72" y="25.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3\,\text{MHz}$</div></foreignObject>
  <path d="M186,82 Q230,92 274,82" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.98"/>
  <path d="M174,106 Q230,116 286,106" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.89"/>
  <path d="M163.5,130 Q230,140 296.5,130" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.80"/>
  <path d="M153.5,154 Q230,164 306.5,154" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.71"/>
  <path d="M144,178 Q230,188 316,178" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.62"/>
  <path d="M135,202 Q230,212 325,202" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.53"/>
  <path d="M126.5,226 Q230,236 333.5,226" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.44"/>
  <path d="M118,250 Q230,260 342,250" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.35"/>
  <path d="M109.5,274 Q230,284 350.5,274" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.26"/>
  <path d="M101,298 Q230,308 359,298" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.17"/>
  <path d="M93,322 Q230,332 367,322" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.08"/>
  <line x1="134" y1="342.5" x2="326" y2="342.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <path d="M444,20 C444,-2 490,-10 520,-20" fill="none" stroke="#6c757d" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
  <rect x="402" y="20" width="96" height="46" rx="10" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="406" y="54" width="88" height="10" fill="#8a96a3"/>
  <foreignObject x="292" y="25.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$12\,\text{MHz}$</div></foreignObject>
  <path d="M406,82 Q450,92 494,82" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.91"/>
  <path d="M402.5,88 Q450,98 497.5,88" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.82"/>
  <path d="M399.5,94 Q450,104 500.5,94" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.73"/>
  <path d="M396.5,100 Q450,110 503.5,100" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.64"/>
  <path d="M394,106 Q450,116 506,106" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.55"/>
  <path d="M391,112 Q450,122 509,112" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.46"/>
  <path d="M388.5,118 Q450,128 511.5,118" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.37"/>
  <path d="M386,124 Q450,134 514,124" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.28"/>
  <path d="M383.5,130 Q450,140 516.5,130" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.19"/>
  <path d="M381,136 Q450,146 519,136" fill="none" stroke="#1971c2" stroke-width="2" stroke-linejoin="round" stroke-opacity="0.10"/>
  <line x1="354" y1="142.5" x2="546" y2="142.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="145" y="341.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda \approx 0{,}5\,\text{mm}$</div></foreignObject>
  <foreignObject x="360" y="341.5" width="180" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda \approx 0{,}13\,\text{mm}$</div></foreignObject>
  <foreignObject x="35" y="373.5" width="530" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{aaltorintamien välit suurennettu noin 30-kertaisiksi}$</div></foreignObject>
</svg>

| $f$ | $\lambda$ | Syvyys | Kohde |
| --- | --- | --- | --- |
| $2{,}5\,\text{MHz}$ | $0{,}62\,\text{mm}$ | $20\,\text{cm}$ | sydän, vatsa |
| $5\,\text{MHz}$ | $0{,}31\,\text{mm}$ | $10\,\text{cm}$ | raskaus |
| $10\,\text{MHz}$ | $0{,}15\,\text{mm}$ | $5\,\text{cm}$ | kilpirauhanen |
| $15\,\text{MHz}$ | $0{,}10\,\text{mm}$ | $3\,\text{cm}$ | jänteet, iho |

Taulukossa $f$ on taajuus ja $\lambda$ on aallonpituus kudoksessa. Syvyys on tyypillinen kuvaussyvyys. Kuvaussyvyydet ovat suuntaa antavia, koska ne riippuvat laitteesta ja kudoksesta. Ultraäänellä voi mitata myös veren virtausnopeutta. Liikkuvista verisoluista heijastuneen kaiun taajuus on vähän eri kuin lähetetyn pulssin taajuus. Laite laskee nopeuden taajuuden muutoksesta. Tämä on Doppler-ilmiö (luku *Ääni aaltona: korkeus, sointiväri ja Dopplerin ilmiö*).

```pysahdy
Taajuus kaksinkertaistetaan. Mitä aallonpituudelle tapahtuu pehmytkudoksessa? Miksi?
---
Aallonpituus puolittuu. Äänen nopeus kudoksessa pysyy samana. Yhtälön $v = f\lambda$ mukaan suurempi taajuus tarkoittaa siis lyhyempää aallonpituutta.
```

### Kaikuluotaus luonnossa ja tekniikassa (lisätieto)
Lepakot ja delfiinit löytävät saaliinsa samalla periaatteella. Lepakko päästää lyhyitä ultraääniäännähdyksiä. Niiden taajuus on lajista riippuen noin $20$–$100\,\text{kHz}$. Lepakko päättelee etäisyyden kaikujen viiveestä. Taajuudella $50\,\text{kHz}$ aallonpituus ilmassa on noin $7\,\text{mm}$. Kappaleesta, joka on paljon aallonpituutta pienempi, palaa vain hyvin heikko kaiku, koska aalto taipuu sen ympäri (luku *Aalto kohtaa esteen tai raon*). Siksi hyönteisiä saalistavat lepakot käyttävät suuria taajuuksia. Laivojen kaikuluotain mittaa veden syvyyden samalla tavalla ja löytää kalaparvia. Ääni etenee vedessä noin $1400\text{–}1500\,\text{m/s}$ lämpötilasta riippuen.

### Maanjäristysaallot
Maanjäristyksessä kallioperä murtuu. Murtumakohdasta lähtee maanjäristysaaltoja. Maan sisällä kulkee kahdenlaisia aaltoja. P-aalto on pitkittäinen aalto. Siinä kallio tiivistyy ja harvenee aallon etenemissuunnassa. P-aalto on nopein, ja se saapuu asemalle ensimmäisenä. S-aalto on poikittainen aalto. Siinä kallio liikkuu sivusuunnassa. S-aalto on hitaampi kuin P-aalto. Maankuoren yläosassa P-aallon nopeus on tyypillisesti noin $6\,\text{km/s}$ ja S-aallon noin $3{,}5\,\text{km/s}$. Pintaa pitkin kulkevat pinta-aallot ovat vielä hitaampia. Niiden amplitudi on kuitenkin suurin, ja ne aiheuttavat suurimman osan tuhoista.

Poikittainen aalto tarvitsee väliaineen, joka vastustaa muodon muuttumista. Kun kallion kerros siirtyy sivulle, viereiset kerrokset vetävät sitä takaisin. Neste ei vastusta muodon muuttumista samalla tavalla. Siksi S-aalto ei etene nesteessä. P-aalto etenee myös nesteessä, kuten ääni vedessä. Järistyksiä havaittiin eri puolilla maapalloa. Silloin huomattiin, että S-aaltoja ei havaita järistystä vastapäätä olevalla puoliskolla. Näin on, kun kulmaetäisyys on yli noin $103^\circ$. Kulmaetäisyys on järistyksen ja aseman välinen kulma Maan keskipisteestä katsottuna. S-aalloille jää varjoalue, koska Maan ulkoydin on nestettä.

<svg data-fig="maapallo" viewBox="0 0 600 384" role="img" aria-label="Kaavakuva Maan poikkileikkauksesta, kerrosten säteet mittakaavassa, säteiden kaarevuus suuntaa antava: uloimpana vaippa, sen sisällä nestemäinen ulkoydin ja keskellä kiinteä sisäydin. Maanjäristys on ylhäällä Maan pinnalla. Oikealle lähtee kolme P-aallon sädettä yhtenäisinä viivoina, ja yksi P-aalto kulkee ytimen läpi Maan vastakkaiselle puolelle. Vasemmalle lähtee kolme S-aallon sädettä katkoviivoina; S-aalto, joka osuu ulkoytimeen, pysähtyy sen pintaan. Maan pinnalla järistystä vastapäätä on S-aaltojen varjoalue, joka alkaa noin 103 asteen kulmaetäisyydeltä järistyksestä." style="max-width:100%;font-size:24px">
  <defs><radialGradient id="fy517-mantle" cx="0.5" cy="0.5" r="0.5"><stop offset="0.55" stop-color="#d9b26a"/><stop offset="1" stop-color="#f1dfb5"/></radialGradient></defs>
  <circle cx="214" cy="196" r="166" fill="url(#fy517-mantle)" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="214" cy="196" r="90.6734" fill="#ffc078" stroke="#1f2933" stroke-width="2"/>
  <circle cx="214" cy="196" r="31.7878" fill="#e8590c" stroke="#1f2933" stroke-width="2"/>
  <path d="M214,30 Q264,58 320.5,69" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M214,30 Q284,100 372,144.5" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M214,30 Q280,140.5 377.5,225" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="214" y1="30" x2="214" y2="362" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M214,30 Q164,58 107.5,69" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="9 6"/>
  <path d="M214,30 Q144,100 56,144.5" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="9 6"/>
  <path d="M214,30 Q148,140.5 50.5,225" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="9 6"/>
  <line x1="214" y1="30" x2="177" y2="113" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="9 6"/>
  <line x1="169" y1="105" x2="185" y2="121" stroke="#e8590c" stroke-width="3" stroke-linecap="butt"/>
  <line x1="169" y1="121" x2="185" y2="105" stroke="#e8590c" stroke-width="3" stroke-linecap="butt"/>
  <polyline points="383.5,235 380.5,246.5 377,257.5 372.5,268.5 367,279 361,289 354.5,298.5 347.5,307.5 339.5,316.5 331,324.5 322.5,332 313,339 303,345.5 293,351 282.5,356 271.5,360.5 260,364 249,366.5 237.5,368.5 225.5,369.5 214,370 202.5,369.5 190.5,368.5 179,366.5 168,364 156.5,360.5 145.5,356 135,351 125,345.5 115,339 105.5,332 97,324.5 88.5,316.5 80.5,307.5 73.5,298.5 67,289 61,279 55.5,268.5 51,257.5 47.5,246.5 44.5,235" fill="none" stroke="#6b7480" stroke-width="5" stroke-linecap="round"/>
  <path d="M214,18 L217,26 L225.5,26.5 L219,31.5 L221,39.5 L214,35 L207,39.5 L209,31.5 L202.5,26.5 L211,26 Z" fill="#e8590c" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="396" y="25.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{järistys}$</div></foreignObject>
  <line x1="390" y1="40" x2="230" y2="30" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="396" y="97.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{vaippa}$</div></foreignObject>
  <line x1="390" y1="112" x2="338" y2="118.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="396" y="163.5" width="180" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{ulkoydin (neste)}$</div></foreignObject>
  <line x1="390" y1="178" x2="288" y2="183" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="396" y="207.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{sisäydin}$</div></foreignObject>
  <line x1="390" y1="222" x2="242" y2="202" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="396" y1="276" x2="440" y2="276" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="450" y="261.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{P-aalto}$</div></foreignObject>
  <line x1="396" y1="312" x2="440" y2="312" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="9 6"/>
  <foreignObject x="450" y="297.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{S-aalto}$</div></foreignObject>
  <line x1="396" y1="350" x2="440" y2="350" stroke="#6b7480" stroke-width="5" stroke-linecap="round"/>
  <foreignObject x="450" y="335.5" width="150" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{S-varjoalue}$</div></foreignObject>
</svg>

```pysahdy
Pinta-aallot aiheuttavat suurimman osan maanjäristyksen tuhoista. Tulevatko ne asemalle ensimmäisinä?
---
Eivät. Ne ovat hitaampia kuin P-aalto ja S-aalto, joten ne tulevat viimeisinä. Niiden amplitudi on silti suurin.
```

### Tsunami (lisätieto)
Merenpohjan järistys voi nostaa tai laskea yhtäkkiä suuren vesimassan. Siitä lähtee tsunami. Tsunamin aallonpituus on kymmeniä tai satoja kilometrejä, paljon suurempi kuin valtameren syvyys. Silloin vesi liikkuu pohjasta pintaan asti. Aallon nopeus riippuu vain veden syvyydestä. Syvällä valtamerellä tsunami etenee lentokoneen nopeudella. Aalto tulee matalaan rantaveteen. Silloin se hidastuu, sen aallonpituus lyhenee ja sen energia kasautuu pienempään vesimäärään. Siksi aallon korkeus kasvaa rannikon lähellä moninkertaiseksi.

## Kaava: Etäisyys aallon kulkuajasta
Pulssi kulkee rajapintaan ja takaisin samaa reittiä tasaisella nopeudella. Silloin rajapinnan etäisyys on
```latex
d = \frac{v t}{2}
```
missä $d$ on rajapinnan etäisyys (m), $v$ on äänen nopeus väliaineessa (m/s) ja $t$ on kaiun kulkuaika (s). Kulkuaika on aika pulssin lähettämisestä kaiun paluuseen. Ultraäänilaitteessa $v = 1540\,\text{m/s}$. Kaava pätee myös lepakon ja kaikuluotaimen kaikuihin. Nopeus on silloin äänen nopeus ilmassa tai vedessä. A-kuvausta luetaan näin: jokaisen piikin hetki luetaan aika-akselilta ja muutetaan syvyydeksi tällä kaavalla. Kahden rajapinnan välisen kerroksen paksuus saadaan kaikujen aikaerosta samalla kaavalla.

Maanjäristysasema ei tiedä, milloin järistys tapahtui. Se mittaa kuitenkin P-aallon ja S-aallon saapumisaikojen eron $\Delta t$. Aallot kulkevat saman matkan $d$ tasaisilla nopeuksilla. Silloin S-aalto jää P-aallosta sitä enemmän jälkeen, mitä pidempi matka on:
```latex
\begin{aligned}
&\Delta t = \frac{d}{v_\text{S}} - \frac{d}{v_\text{P}} \\[6pt]
&d = \frac{v_\text{P} v_\text{S}}{v_\text{P} - v_\text{S}}\,\Delta t
\end{aligned}
```
missä $d$ on aseman etäisyys järistyksen alkukohdasta (km), $v_\text{P}$ ja $v_\text{S}$ ovat P-aallon ja S-aallon nopeudet (km/s) ja $\Delta t$ on S-aallon ja P-aallon saapumisaikojen erotus (s). Oletetaan, että $v_\text{P} = 6{,}0\,\text{km/s}$ ja $v_\text{S} = 3{,}5\,\text{km/s}$. Silloin jokainen sekunti aikaeroa vastaa $8{,}4\,\text{km}$:n etäisyyttä. Kolme asemaa antaa kolme etäisyyttä. Järistyksen paikka on silloin asemien ympärille piirrettyjen ympyröiden leikkauspisteessä.

<svg data-fig="kulkuaika" viewBox="0 0 600 360" role="img" aria-label="Kuvaaja mittakaavassa. P- ja S-aallon kulkuaika t sekunteina etäisyyden d funktiona kilometreinä nollasta 300 kilometriin, kun P-aallon nopeus on 6,0 km/s ja S-aallon 3,5 km/s. Kumpikin on origosta nouseva suora; S-aallon suora on jyrkempi. Etäisyydellä 105 km P-aallon kulkuaika on 17,5 s ja S-aallon 30 s, ja niiden ero, 12,5 s, on merkitty pystysuoralla janalla." style="max-width:100%;font-size:24px">
  <line x1="160" y1="306" x2="160" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="224" y1="306" x2="224" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="288" y1="306" x2="288" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="352" y1="306" x2="352" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="416" y1="306" x2="416" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="480" y1="306" x2="480" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="280" x2="480" y2="280" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="254" x2="480" y2="254" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="228" x2="480" y2="228" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="202" x2="480" y2="202" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="176" x2="480" y2="176" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="150" x2="480" y2="150" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="124" x2="480" y2="124" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="98" x2="480" y2="98" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="72" x2="480" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="306" x2="494" y2="306" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,306 L493,312 L493,300 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="307" x2="96" y2="58" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,46 L102,59 L90,59 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="160" y1="306" x2="160" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="143.5" y="315.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="224" y1="306" x2="224" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="201.5" y="315.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="288" y1="306" x2="288" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="265.5" y="315.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="352" y1="306" x2="352" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="329.5" y="315.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="416" y1="306" x2="416" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="393.5" y="315.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$250$</div></foreignObject>
  <line x1="480" y1="306" x2="480" y2="313" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="457.5" y="315.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$300$</div></foreignObject>
  <line x1="89" y1="280" x2="96" y2="280" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="254" x2="96" y2="254" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="239.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="89" y1="228" x2="96" y2="228" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="202" x2="96" y2="202" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="187.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="89" y1="176" x2="96" y2="176" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="150" x2="96" y2="150" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="135.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$60$</div></foreignObject>
  <line x1="89" y1="124" x2="96" y2="124" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="98" x2="96" y2="98" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="83.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="89" y1="72" x2="96" y2="72" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="66" y="311.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="512" y="291.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$d\ (\text{km})$</div></foreignObject>
  <foreignObject x="86" y="15.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <polyline points="96,306 480,176" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="96,306 480,83" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="11 7"/>
  <line x1="230.5" y1="228" x2="230.5" y2="306" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="228" x2="230.5" y2="228" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="260.5" x2="230.5" y2="260.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="230.5" cy="260.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="230.5" cy="228" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <path d="M242.5,228 H250.5 V260.5 H242.5" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="256.5" y="218.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\Delta t$</div></foreignObject>
  <foreignObject x="488" y="161.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{P}$</div></foreignObject>
  <foreignObject x="430" y="64.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#e8590c">$\text{S}$</div></foreignObject>
</svg>

Aallonpituus voi olla paljon suurempi kuin veden syvyys. Silloin matalan veden aallon, kuten tsunamin, nopeus on
```latex
v = \sqrt{g h}
```
missä $v$ on aallon nopeus (m/s), $g = 9{,}81\,\text{m/s}^2$ on putoamiskiihtyvyys ja $h$ on veden syvyys (m). Yhtälö annetaan tässä ilman johtamista. Neljän kilometrin syvyydessä nopeus on noin $198\,\text{m/s}$ eli noin $710\,\text{km/h}$. Rantavedessä, jonka syvyys on $10\,\text{m}$, nopeus on enää noin $9{,}9\,\text{m/s}$.

<svg data-fig="tsunami" viewBox="0 0 600 340" role="img" aria-label="Kuvaaja mittakaavassa. Matalan veden aallon nopeus v metreinä sekunnissa veden syvyyden h funktiona metreinä nollasta 5000 metriin, kun v on neliöjuuri g kertaa h. Käyrä nousee jyrkästi matalassa vedessä ja loivenee syvemmällä. Syvyydellä 4000 m nopeus on noin 198 m/s ja syvyydellä 1000 m noin 99 m/s; molemmat pisteet on merkitty." style="max-width:100%;font-size:24px">
  <line x1="173" y1="290" x2="173" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="249.5" y1="290" x2="249.5" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="326.5" y1="290" x2="326.5" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="403" y1="290" x2="403" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="480" y1="290" x2="480" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="246.5" x2="480" y2="246.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="203" x2="480" y2="203" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="159" x2="480" y2="159" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="115.5" x2="480" y2="115.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="72" x2="480" y2="72" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="290" x2="494" y2="290" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,290 L493,296 L493,284 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="291" x2="96" y2="58" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,46 L102,59 L90,59 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="173" y1="290" x2="173" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="144" y="299.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1000$</div></foreignObject>
  <line x1="249.5" y1="290" x2="249.5" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="220.5" y="299.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2000$</div></foreignObject>
  <line x1="326.5" y1="290" x2="326.5" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="297.5" y="299.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3000$</div></foreignObject>
  <line x1="403" y1="290" x2="403" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="374" y="299.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4000$</div></foreignObject>
  <line x1="480" y1="290" x2="480" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="451" y="299.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$5000$</div></foreignObject>
  <line x1="89" y1="246.5" x2="96" y2="246.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="232" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="89" y1="203" x2="96" y2="203" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="188.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="89" y1="159" x2="96" y2="159" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="144.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="89" y1="115.5" x2="96" y2="115.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="101" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="89" y1="72" x2="96" y2="72" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="57.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$250$</div></foreignObject>
  <foreignObject x="66" y="295.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="512" y="275.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$h\ (\text{m})$</div></foreignObject>
  <foreignObject x="86" y="15.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$v\ (\text{m/s})$</div></foreignObject>
  <polyline points="96,290 98,276.5 100,270.5 102,266.5 103.5,262.5 105.5,259.5 107.5,256.5 109.5,254 111.5,251.5 113.5,249 115,247 117,244.5 119,242.5 121,241 123,239 125,237 126.5,235.5 128.5,233.5 130.5,232 132.5,230.5 134.5,229 136.5,227.5 138,226 140,224.5 142,223 144,221.5 146,220.5 148,219 150,217.5 151.5,216.5 153.5,215 155.5,214 157.5,213 159.5,211.5 161.5,210.5 163,209 165,208 167,207 169,206 171,204.5 173,203.5 174.5,202.5 176.5,201.5 178.5,200.5 180.5,199.5 182.5,198.5 184.5,197.5 186,196.5 188,195.5 190,194.5 192,193.5 194,192.5 196,191.5 198,190.5 199.5,189.5 201.5,188.5 203.5,188 205.5,187 207.5,186 209.5,185 211,184 213,183.5 215,182.5 217,181.5 219,181 221,180 222.5,179 224.5,178 226.5,177.5 228.5,176.5 230.5,175.5 232.5,175 234,174 236,173.5 238,172.5 240,171.5 242,171 244,170 246,169.5 247.5,168.5 249.5,168 251.5,167 253.5,166.5 255.5,165.5 257.5,165 259,164 261,163.5 263,162.5 265,162 267,161 269,160.5 270.5,159.5 272.5,159 274.5,158.5 276.5,157.5 278.5,157 280.5,156 282,155.5 284,155 286,154 288,153.5 290,153 292,152 294,151.5 295.5,150.5 297.5,150 299.5,149.5 301.5,148.5 303.5,148 305.5,147.5 307,147 309,146 311,145.5 313,145 315,144 317,143.5 318.5,143 320.5,142.5 322.5,141.5 324.5,141 326.5,140.5 328.5,140 330,139 332,138.5 334,138 336,137.5 338,136.5 340,136 342,135.5 343.5,135 345.5,134.5 347.5,133.5 349.5,133 351.5,132.5 353.5,132 355,131.5 357,130.5 359,130 361,129.5 363,129 365,128.5 366.5,128 368.5,127.5 370.5,126.5 372.5,126 374.5,125.5 376.5,125 378,124.5 380,124 382,123.5 384,122.5 386,122 388,121.5 390,121 391.5,120.5 393.5,120 395.5,119.5 397.5,119 399.5,118.5 401.5,118 403,117.5 405,116.5 407,116 409,115.5 411,115 413,114.5 414.5,114 416.5,113.5 418.5,113 420.5,112.5 422.5,112 424.5,111.5 426,111 428,110.5 430,110 432,109.5 434,109 436,108.5 438,108 439.5,107.5 441.5,107 443.5,106.5 445.5,106 447.5,105.5 449.5,105 451,104.5 453,104 455,103.5 457,103 459,102.5 461,102 462.5,101.5 464.5,101 466.5,100.5 468.5,100 470.5,99.5 472.5,99 474,98.5 476,98 478,97.5 480,97" fill="none" stroke="#1971c2" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="173" y1="203.5" x2="173" y2="290" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="203.5" x2="173" y2="203.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="173" cy="203.5" r="6.5" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="403" y1="117.5" x2="403" y2="290" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="117.5" x2="403" y2="117.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="403" cy="117.5" r="6.5" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="269" y="77" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$198\,\text{m/s}$</span></div></foreignObject>
  <foreignObject x="189" y="215" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$99\,\text{m/s}$</span></div></foreignObject>
</svg>

Kun tsunami tulee matalaan veteen, sen jaksonaika pysyy samana. Koska $\lambda = vT$, aallonpituus lyhenee samassa suhteessa kuin nopeus pienenee.

<svg data-fig="tsunami-ranta" viewBox="0 0 600 420" role="img" aria-label="Poikkileikkauksessa tsunami tulee syvältä mereltä rantaan. Merenpohja nousee portaittain. Syvyys on ensin 4000 m, sitten 1000 m ja lopuksi 40 m. Jokaisella osuudella on piirretty yksi aallonpituus samassa vaakamittakaavassa: 200 km, 100 km ja 20 km. Aalto etenee kohti rantaa. Sen nopeus pienenee 198 metristä sekunnissa 99 metriin sekunnissa ja sitten 20 metriin sekunnissa. Aallonpituus lyhenee samassa suhteessa, ja aalto kasvaa korkeammaksi. Jaksonaika on kaikilla osuuksilla sama, noin 17 minuuttia. Syvyydet ja aallonkorkeudet eivät ole mittakaavassa." style="max-width:100%;font-size:24px">
  <path d="M30,150 L34.5,149 L39,148 L44,147 L48.5,146 L53,145 L57.5,144 L62,143.5 L66.5,142.5 L71,142 L76,141.5 L80.5,141 L85,140.5 L89.5,140 L94,140 L99,140 L103.5,140 L108,140 L112.5,140.5 L117,141 L121.5,141.5 L126,142 L131,142.5 L135.5,143.5 L140,144 L144.5,145 L149,146 L154,147 L158.5,148 L163,149 L167.5,150 L172,151 L176.5,152 L181,153 L186,154 L190.5,155 L195,156 L199.5,156.5 L204,157.5 L209,158 L213.5,158.5 L218,159 L222.5,159.5 L227,160 L231.5,160 L236,160 L241,160 L245.5,160 L250,159.5 L254.5,159.5 L259,159 L264,159 L268.5,158.5 L273,158 L277.5,157 L282,156 L286.5,155 L291,154 L296,153 L300.5,151.5 L305,150 L305,150 L307.5,148.5 L309.5,147 L312,145.5 L314,144.5 L316.5,143 L319,142 L321,140.5 L323.5,139.5 L325.5,138.5 L328,138 L330,137 L332.5,136.5 L335,136.5 L337,136 L339.5,136 L341.5,136 L344,136.5 L346,136.5 L348.5,137 L351,138 L353,138.5 L355.5,139.5 L357.5,140.5 L360,142 L362.5,143 L364.5,144.5 L367,145.5 L369,147 L371.5,148.5 L374,150 L376,151.5 L378.5,153 L380.5,154.5 L383,155.5 L385,157 L387.5,158 L390,159.5 L392,160.5 L394.5,161.5 L396.5,162 L399,163 L401,163.5 L403.5,163.5 L406,164 L408,164 L410.5,164 L412.5,163.5 L415,163.5 L417.5,164 L419.5,164.5 L422,164.5 L424,164.5 L426.5,164 L429,163 L431,161.5 L433.5,160 L435.5,158 L438,155.5 L440,153 L442.5,150 L442.5,150 L443,147 L443.5,144 L444,140.5 L444.5,138 L445,135 L445,132.5 L445.5,130 L446,127.5 L446.5,125.5 L447,124 L447.5,122.5 L448,121.5 L448.5,120.5 L449,120 L449.5,120 L450,120 L450.5,120.5 L451,121.5 L451,122.5 L451.5,124 L452,125.5 L452.5,127.5 L453,130 L453.5,132.5 L454,135 L454.5,138 L455,140.5 L455.5,144 L456,147 L456,150 L456.5,153 L457,156 L457.5,159.5 L458,162 L458.5,165 L459,167.5 L459.5,170 L460,172.5 L460.5,174.5 L461,176 L461.5,177.5 L462,178.5 L462,179.5 L462.5,180 L463,180 L463.5,180 L464,179.5 L464.5,178.5 L465,177.5 L465.5,176 L466,174.5 L466.5,172.5 L467,170 L467,167.5 L467.5,165 L468,162 L468.5,159.5 L469,156 L469.5,153 L470,150 L590,150 L590,184 L470,184 L456.5,184 L428.5,245 L319,245 L291,340 L30,340 L30,340 Z" fill="#a9d1f0" stroke-linejoin="round"/>
  <path d="M30,340 L30,340 L291,340 L319,245 L428.5,245 L456.5,184 L470,184 L590,184 L590,370 L30,370 Z" fill="#d9b26a" stroke="#a97a35" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M30,150 L34.5,149 L39,148 L44,147 L48.5,146 L53,145 L57.5,144 L62,143.5 L66.5,142.5 L71,142 L76,141.5 L80.5,141 L85,140.5 L89.5,140 L94,140 L99,140 L103.5,140 L108,140 L112.5,140.5 L117,141 L121.5,141.5 L126,142 L131,142.5 L135.5,143.5 L140,144 L144.5,145 L149,146 L154,147 L158.5,148 L163,149 L167.5,150 L172,151 L176.5,152 L181,153 L186,154 L190.5,155 L195,156 L199.5,156.5 L204,157.5 L209,158 L213.5,158.5 L218,159 L222.5,159.5 L227,160 L231.5,160 L236,160 L241,160 L245.5,160 L250,159.5 L254.5,159.5 L259,159 L264,159 L268.5,158.5 L273,158 L277.5,157 L282,156 L286.5,155 L291,154 L296,153 L300.5,151.5 L305,150 L305,150 L307.5,148.5 L309.5,147 L312,145.5 L314,144.5 L316.5,143 L319,142 L321,140.5 L323.5,139.5 L325.5,138.5 L328,138 L330,137 L332.5,136.5 L335,136.5 L337,136 L339.5,136 L341.5,136 L344,136.5 L346,136.5 L348.5,137 L351,138 L353,138.5 L355.5,139.5 L357.5,140.5 L360,142 L362.5,143 L364.5,144.5 L367,145.5 L369,147 L371.5,148.5 L374,150 L376,151.5 L378.5,153 L380.5,154.5 L383,155.5 L385,157 L387.5,158 L390,159.5 L392,160.5 L394.5,161.5 L396.5,162 L399,163 L401,163.5 L403.5,163.5 L406,164 L408,164 L410.5,164 L412.5,163.5 L415,163.5 L417.5,164 L419.5,164.5 L422,164.5 L424,164.5 L426.5,164 L429,163 L431,161.5 L433.5,160 L435.5,158 L438,155.5 L440,153 L442.5,150 L442.5,150 L443,147 L443.5,144 L444,140.5 L444.5,138 L445,135 L445,132.5 L445.5,130 L446,127.5 L446.5,125.5 L447,124 L447.5,122.5 L448,121.5 L448.5,120.5 L449,120 L449.5,120 L450,120 L450.5,120.5 L451,121.5 L451,122.5 L451.5,124 L452,125.5 L452.5,127.5 L453,130 L453.5,132.5 L454,135 L454.5,138 L455,140.5 L455.5,144 L456,147 L456,150 L456.5,153 L457,156 L457.5,159.5 L458,162 L458.5,165 L459,167.5 L459.5,170 L460,172.5 L460.5,174.5 L461,176 L461.5,177.5 L462,178.5 L462,179.5 L462.5,180 L463,180 L463.5,180 L464,179.5 L464.5,178.5 L465,177.5 L465.5,176 L466,174.5 L466.5,172.5 L467,170 L467,167.5 L467.5,165 L468,162 L468.5,159.5 L469,156 L469.5,153 L470,150 L590,150" fill="none" stroke="#2f74b5" stroke-width="3.5" stroke-linejoin="round"/>
  <line x1="30" y1="150" x2="590" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="30" y1="62" x2="30" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 5"/>
  <line x1="305" y1="62" x2="305" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 5"/>
  <line x1="30" y1="84" x2="305" y2="84" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="30" y1="76" x2="30" y2="92" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="305" y1="76" x2="305" y2="92" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="113.5" y="47.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda = 200\,\text{km}$</div></foreignObject>
  <line x1="305" y1="62" x2="305" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 5"/>
  <line x1="442.5" y1="62" x2="442.5" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 5"/>
  <line x1="305" y1="84" x2="442.5" y2="84" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="305" y1="76" x2="305" y2="92" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="442.5" y1="76" x2="442.5" y2="92" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="320" y="47.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda = 100\,\text{km}$</div></foreignObject>
  <line x1="442.5" y1="84" x2="470" y2="84" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="442.5" y1="76" x2="442.5" y2="92" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="470" y1="76" x2="470" y2="92" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="470" y1="92" x2="470" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 5"/>
  <foreignObject x="495" y="25.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\lambda = 20\,\text{km}$</div></foreignObject>
  <line x1="530" y1="56" x2="456" y2="80" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="30" y="5.5" width="299" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{jaksonaika sama:}\ T \approx 17\,\text{min}$</div></foreignObject>
  <line x1="56" y1="245" x2="56" y2="159" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M56,150 L60.5,160 L51.5,160 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="56" y1="245" x2="56" y2="331" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M56,340 L51.5,330 L60.5,330 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="309" y1="197.5" x2="309" y2="159" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M309,150 L313.5,160 L304.5,160 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="309" y1="197.5" x2="309" y2="236" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M309,245 L304.5,235 L313.5,235 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="500" y1="167" x2="500" y2="159" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M500,150 L504.5,160 L495.5,160 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="500" y1="167" x2="500" y2="175" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M500,184 L495.5,174 L504.5,174 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="66" y="285.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$h = 4000\,\text{m}$</div></foreignObject>
  <foreignObject x="313" y="213.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$h = 1000\,\text{m}$</div></foreignObject>
  <foreignObject x="493.5" y="199.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$h = 40\,\text{m}$</div></foreignObject>
  <foreignObject x="127.5" y="209.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$v = 198\,\text{m/s}$</div></foreignObject>
  <foreignObject x="313" y="183.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$v = 99\,\text{m/s}$</div></foreignObject>
  <foreignObject x="478" y="107.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$v = 20\,\text{m/s}$</div></foreignObject>
  <foreignObject x="63" y="103.5" width="174" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$\text{aallon nopeus}\ v$</div></foreignObject>
  <line x1="250" y1="118" x2="308" y2="118" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M320,118 L307,124 L307,112 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="71.5" y="385.5" width="457" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{syvyys ja korkeus eivät ole mittakaavassa}$</div></foreignObject>
</svg>

### Lukuarvojen lähteet
Äänen nopeus $1540\,\text{m/s}$ on ultraäänilaitteiden vakio-oletus pehmytkudokselle (esimerkiksi Hoskins, Martin ja Thrush: *Diagnostic Ultrasound*, 3. painos, 2019). Maankuoren aaltojen nopeudet ovat likiarvoja maapallon nopeusmallista IASP91 (Kennett ja Engdahl 1991). Mallissa ylimmän kuoren arvot ovat $5{,}8\,\text{km/s}$ ja $3{,}36\,\text{km/s}$. Heijastuvien osuuksien prosentit on laskettu kudosten tyypillisistä akustisista ominaisuuksista, ja ne ovat likiarvoja.

## Esimerkki
Seismografiasema rekisteröi maanjäristyksen. Aseman kello näytti P-aallon saapuessa $12\,\text{h}\ 04\,\text{min}\ 18\,\text{s}$ ja S-aallon saapuessa $12\,\text{h}\ 04\,\text{min}\ 43\,\text{s}$. P-aallon nopeus maankuoressa on $6{,}0\,\text{km/s}$ ja S-aallon $3{,}5\,\text{km/s}$. Kuinka kaukana asemasta järistys tapahtui? Oletetaan, että aallot kulkevat samaa suoraa reittiä tasaisilla nopeuksilla.

<!-- vaihe -->

**Tunnetut ja kysytty.** $v_\text{P} = 6{,}0\,\text{km/s}$, $v_\text{S} = 3{,}5\,\text{km/s}$, saapumisajat $12\,\text{h}\ 04\,\text{min}\ 18\,\text{s}$ ja $12\,\text{h}\ 04\,\text{min}\ 43\,\text{s}$.

Kysytään etäisyyttä $d$ järistyksen alkukohtaan.

<!-- vaihe -->

**Periaate.** Kumpikin aalto kulkee saman matkan $d$ tasaisella nopeudella. Kulkuaika on siis matka jaettuna nopeudella. Järistyksen hetkeä ei tunneta. Saapumisaikojen ero $\Delta t$ on kuitenkin S-aallon ja P-aallon kulkuaikojen erotus.

<!-- vaihe -->

**Kaava ratkaistuna.** Otetaan $d$ yhteiseksi tekijäksi ja ratkaistaan:
```latex
\begin{aligned}
&\Delta t = d\left(\frac{1}{v_\text{S}} - \frac{1}{v_\text{P}}\right) \\[6pt]
&d = \frac{v_\text{P} v_\text{S}}{v_\text{P} - v_\text{S}}\,\Delta t
\end{aligned}
```

<!-- vaihe -->

**Yksikkömuunnokset.** Tunnit ja minuutit ovat samat, joten saapumisaikojen ero on $43\,\text{s} - 18\,\text{s} = 25\,\text{s}$. Nopeudet ovat yksikössä km/s ja aika sekunteina. Etäisyys tulee siis suoraan kilometreinä.

<!-- vaihe -->

**Sijoitus.**
```latex
\begin{aligned}
&d = \frac{v_\text{P} v_\text{S}}{v_\text{P} - v_\text{S}}\,\Delta t \\
&= \frac{6{,}0\,\tfrac{\text{km}}{\text{s}} \cdot 3{,}5\,\tfrac{\text{km}}{\text{s}}}{6{,}0\,\tfrac{\text{km}}{\text{s}} - 3{,}5\,\tfrac{\text{km}}{\text{s}}} \cdot 25\,\text{s} \\
&= 8{,}4\,\tfrac{\text{km}}{\text{s}} \cdot 25\,\text{s} \\
&= 210\,\text{km}
\end{aligned}
```

<!-- vaihe -->

**Tulos.** Järistys tapahtui noin $210\,\text{km}$:n päässä asemasta. Tulos annetaan kahdella merkitsevällä numerolla, koska nopeudet $6{,}0\,\text{km/s}$ ja $3{,}5\,\text{km/s}$ tunnetaan kahden numeron tarkkuudella.

<!-- vaihe -->

**Järkevyys.** Tarkistetaan kulkuajat. P-aalto kulkee $210\,\text{km} : 6{,}0\,\text{km/s} = 35\,\text{s}$ ja S-aalto $210\,\text{km} : 3{,}5\,\text{km/s} = 60\,\text{s}$. Niiden ero on $25\,\text{s}$, kuten mitattiin. Järistys tapahtui siis $35\,\text{s}$ ennen P-aallon saapumista. Järistyksen hetkellä aseman kello näytti $12\,\text{h}\ 03\,\text{min}\ 43\,\text{s}$.

## Yleinen virhekäsitys
Yleisin laskuvirhe on unohtaa, että kaiku kulkee edestakaisin. Oletetaan, että ultraäänen kaiku palaa $65\,\mu\text{s}$:n kuluttua. Tulo $v t$ on silloin $10\,\text{cm}$, mutta rajapinta on vain $5{,}0\,\text{cm}$:n syvyydellä. Toinen virhe on ajatella, että suurin taajuus on aina paras, koska se antaa tarkimman kuvan. Suurtaajuinen ultraääni vaimenee nopeasti. Siksi syvälle kuvataan pienemmällä taajuudella, ja tarkkuudesta joudutaan tinkimään. Kolmas virhe on pitää ultraääntä säteilynä kuten röntgensäteilyä. Ultraääni on mekaanista aaltoliikettä, joka tarvitsee väliaineen. Se ei ionisoi kudosta. Se, että ultraääni ei ionisoi kudosta, ei kuitenkaan yksin tee siitä vaaratonta. Voimakas ultraääni lämmittää kudosta ja voi synnyttää kaasukuplia. Siksi laitteiden tehoa ja tutkimuksen kestoa rajoitetaan. Tutkimus tehdään vain silloin, kun sitä tarvitaan.

## Tiivistelmä
- Ultraääni on ääntä, jonka taajuus on yli $20\,\text{kHz}$. Lääketieteellinen kuvaus käyttää taajuuksia noin $2\text{–}15\,\text{MHz}$.
- Osa pulssista heijastuu jokaiselta rajapinnalta. Rajapinnan syvyys saadaan kaiun kulkuajasta, $d = \tfrac{vt}{2}$, kun $v = 1540\,\text{m/s}$.
- Geeli työntää ilman pois anturin ja ihon välistä. Ilman ja ihon rajapinnalta heijastuisi melkein koko pulssi.
- Suuri taajuus antaa lyhyen aallonpituuden ja tarkan kuvan, mutta pulssi vaimenee nopeasti. Syvälle kuvataan pienellä taajuudella.
- P-aalto on pitkittäinen ja nopein. S-aalto on poikittainen ja hitaampi. S-aalto ei etene nesteessä, mikä osoittaa ulkoytimen olevan nestettä.
- Järistyksen etäisyys saadaan S-aallon ja P-aallon saapumisaikojen erosta: $d = \tfrac{v_\text{P} v_\text{S}}{v_\text{P} - v_\text{S}}\Delta t$.
- Tsunamin nopeus riippuu veden syvyydestä, $v = \sqrt{gh}$. Rannikolla aalto hidastuu ja kasvaa korkeaksi.

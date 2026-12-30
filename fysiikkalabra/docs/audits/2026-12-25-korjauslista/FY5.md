# FY5: korjauslista ja ulkoinen arvio (työjono 110.5)

Osat: A luvut fy5-1…4, B fy5-5…9, C fy5-10…13, D fy5-14…17, E esimerkkikoe, Sovella, kortit ja LOPS.

## Korjauslista

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY5-01 | korjattu (pieni) | fy5-1 `lesson.md` (3 kieltä): teoria sanoi jo "Tässä kirjassa vastapäivään ... positiivinen", tiivistelmä esitti sen tosiasiana. Lisätty "Sopimuksen mukaan". | lint, i18n |
| FY5-02 | korjattu | fy5-2 `lesson.md` (teoria ja tiivistelmä, 3 kieltä), `kalvot.json` muistiinpano (fi, en), kortti `fy5-tukipinta` (fi, en). Teoriassa rajausta ei ollut. Teoriakappale jaettu kahtia. | lint, i18n, latex |
| FY5-03 | korjattu | fy5-2 `lesson.md`, kaavaosan ehtojen jälkeen (3 kieltä). Kortti "Pyörimisen tasapainoehto" oli jo oikein ("pyörimisliike ei muutu"). | lint, i18n |
| FY5-04 | jo kunnossa | fy5-3: `lesson.md` (kaksi sädettä, sama kierrosaika), tehtävät L1-09 (säde ja taajuus muuttuvat), L1-10 ja L2-08 (pisteet A ja B samalla karusellilla), L2-04. Ei uutta tehtävää. | luettu |
| FY5-05 | korjattu | fy5-4 `lesson.md` tiivistelmä: "Tasaisessa ympyräliikkeessä" (3 kieltä); teoriassa rajaus oli jo. L3-04:n ratkaisussa pystysilmukkaa sanottiin tasaiseksi ympyräliikkeeksi: korjattu. | i18n |
| FY5-06 | korjattu | fy5-4 `lesson.md`, Nyppylä ja notko (3 kieltä): N = 0 oli jo, puuttui, ettei N voi olla negatiivinen. | lint, i18n, latex |
| FY5-07 | jo kunnossa | `fy5-5/lesson.md` (Kaava): laki pätee pistemäisille sekä tasa-aineisille ja muille pallosymmetrisille kappaleille, $r$ keskipisteiden välillä. | luettu (fi) |
| FY5-08 | jo kunnossa | `fy5-6/lesson.md` "Milloin ympyrämalli pätee" (kolme oletusta) ja Tiivistelmä. | luettu (fi) |
| FY5-09 | ei aihetta muutokseen | `fy5-7`: koko luku käsittelee sinimuotoista värähtelyä tasapainoaseman ympärillä, amplitudi on "suurin poikkeama"; $2A$ pätee mallissa. | luettu |
| FY5-10 | vaatii päätöksen | Kosinimalli tai alkuvaihe on vain valinnaisessa kohdassa (vaihe $\pi/2$ sovituksessa, `inquiry.json`); uusi tehtävä vaatii päätöksen. | luettu |
| FY5-11 | korjattu | `fy5-8/lesson.md` (Harmoninen voima), fi, en, fi-easy: yksi virke riippuvasta jousesta. `fy5-9/lesson.md` käsittelee asian jo. | lint, check_i18n |
| FY5-12 | jo kunnossa | `fy5-9/lesson.md`: riippumattomuus on sanottu harmonisesta värähtelijästä, heilurin pienikulmaisuus säilyy (teoria, taulukko, Tiivistelmä). | luettu (fi) |
| FY5-13 | korjattu | fy5-10 lesson.md (3 kieltä), kortit fy5 (fi, en): "etenemissuunnassa". Muu määritelmä oli jo kunnossa. | lint, check_i18n |
| FY5-14 | korjattu | fy5-10 lesson.md (3 kieltä): nopeus voi riippua myös taajuudesta. | lint, check_i18n |
| FY5-15 | ei aihetta muutokseen | fy5-11: lukion tehtävissä väliaine on aina sellainen, jossa säde on kohtisuorassa rintamaa vastaan. Rajaus olisi lisäteoriaa. | luettu |
| FY5-16 | ei aihetta muutokseen | fy5-12: yhdessäkään tehtävässä ei sovelleta superpositiota epälineaariseen tilanteeseen. | luettu |
| FY5-17 | jo kunnossa | fy5-12: täydellisen kumoutumisen ehto (vastakkainen vaihe, yhtä suuret amplitudit) ja samassa vaiheessa olevat lähteet ovat teoriassa ja tiivistelmässä. | luettu |
| FY5-18 | korjattu (teksti ja kuva; kuvan merkintä "ilman siirtymä" hyväksytty, B 1047 ja B 1067) | fy5-13 lesson.md (3 kieltä): yksi lisäys paineesta ja siitä, että kuvat näyttävät siirtymän. Kortit: "siirtymän" solmu ja kupu. | lint, check_i18n |
| FY5-19 | jo kunnossa, termi korjattu | Päätykorjaus mainittiin jo, mutta nimellä "pääkorjaus". Korjattu muotoon "päätykorjaus" kaikissa fy5-13:n fi- ja selkoteksteissä. | grep, lint |
| FY5-25 | jo kunnossa tässä osassa | Kaavaa v = √(gh) ei ole fy5-10…13:ssa. fy5-10:n tsunamivirke pitää paikkansa. Kaava on fy5-17:ssä, joka kuuluu toiselle osalle. | grep |
| FY5-20 | korjattu | fy5-14 lesson.md (yksi lause kiinteistä aineista, tiivistelmä), kalvot.json (otsikko), ääniaalto-kortti; fi, en, fi-easy | lint, i18n |
| FY5-21 | korjattu | fy5-14 lesson.md (teoria, FFT-kohta, tiivistelmä), solutions.md (kahden ratkaisun periaate) | lint, i18n |
| FY5-22 | jo kunnossa | fy5-15: teoria rajaa (tasaisesti joka suuntaan, ei heijastuksia eikä vaimenemista), tiivistelmässä "Pistemäiselle lähteelle ilman heijastuksia" | luettu |
| FY5-23 | jo kunnossa | fy5-16: teoria rajaa korvakäytävään, "suurelta osin", matalaan huminaan ja ajoitukseen | luettu |
| FY5-24 | jo kunnossa | fy5-17: kaavan yhteydessä sama matka ja tasaiset nopeudet, esimerkissä "samaa suoraa reittiä" | luettu |
| FY5-25 | jo kunnossa | fy5-17: ehto "aallonpituus paljon suurempi kuin veden syvyys" on kaavan yhteydessä, ja teoria sanoo sen täyttyvän valtamerellä | luettu |
| FY5 (luku 5, omat tiedostot) | ei omia FY5-xx-kohtia | `content/{fi,en,fi-easy}/FY5/{koe,sovella}` ja `lessons/FY5/{koe,sovella}`: ei selviä virheitä, ei muutoksia | `practice.py check FY5/koe`, `practice.py check FY5`, `answers.py` (molemmat), `check_latex.py` (kuusi kansiota) |

## Muutokset

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| fy5-1 tiivistelmä | Vastapäivään kiertävä momentti on positiivinen ja myötäpäivään kiertävä negatiivinen. | Sopimuksen mukaan vastapäivään kiertävä momentti on positiivinen ja myötäpäivään kiertävä negatiivinen. | luettu |
| – en | A moment that rotates anticlockwise is positive ... | By convention, a moment that rotates anticlockwise is positive ... | |
| – selko | sama kuin suomi | sama kuin suomi | |
| fy5-2 teoria, kaatuminen | (puuttui) | Tarkastelu olettaa, ettei kappaletta kaada mikään muu voima, kuten työntö tai tuuli. | luettu |
| – en | | This assumes that no other force, such as a push or the wind, is toppling the body. | |
| – selko | | Tässä oletetaan, ettei mikään muu voima, kuten työntö tai tuuli, kaada kappaletta. | |
| fy5-2 tiivistelmä | Tuettu kappale pysyy pystyssä, kun ... | Tuettu kappale, jota mikään muu voima ei kaada, pysyy pystyssä, kun painopisteen kautta kulkeva pystysuora osuu tukipinnan kohdalle; muuten se kaatuu. | |
| – en / selko | | A supported body that no other force is toppling stays upright ... / sama lisäys kuin suomessa | |
| fy5-2 kalvot, kaatuminen (notes) | ... tai kaatua. | ... tai kaatua. Oletus: mikään muu voima, kuten työntö tai tuuli, ei kaada kappaletta. (en vastaavasti) | |
| kortti fy5-tukipinta | ... jotta kappale ei kaadu. | ... jotta kappale ei kaadu, kun muita kaatavia voimia ei ole. | |
| – en | the centre of gravity must be above it for the object not to topple. | when no other force is toppling the object, the centre of gravity must be above it for it not to topple. | |
| fy5-2 kaavaosa | (puuttui) | Ehdot eivät yksin tarkoita lepoa, sillä myös tasaisesti liikkuva tai pyörivä kappale voi täyttää ne; tässä luvussa kappaleet ovat levossa. | luettu |
| – en | | The conditions alone do not mean rest, because a body that moves or rotates uniformly can also satisfy them; in this chapter the bodies are at rest. | |
| – selko | | Ehdot eivät yksin tarkoita lepoa. Myös tasaisesti liikkuva tai pyörivä kappale voi täyttää ne. Tässä luvussa kappaleet ovat levossa. | |
| fy5-4 tiivistelmä | Kappaleeseen vaikuttavien voimien summa eli keskeisvoima ... | Tasaisessa ympyräliikkeessä kappaleeseen vaikuttavien voimien summa eli keskeisvoima ... (en: In uniform circular motion ...; selko sama kuin suomi) | luettu |
| fy5-4 Nyppylä ja notko | ... auto irtoaa hetkeksi tiestä. | + Tie voi vain työntää autoa, ei vetää, joten tukivoima ei voi olla negatiivinen: jos lasku antaa $N < 0$, auto ei enää kosketa tietä. | luettu |
| – en | | The road can only push the car, not pull it, so the support force cannot be negative: if the calculation gives $N < 0$, the car no longer touches the road. | |
| – selko | | Tie voi vain työntää autoa, ei vetää. Siksi tukivoima ei voi olla negatiivinen. Jos lasku antaa $N < 0$, auto ei enää kosketa tietä. | |
| fy5-4 L3-04 periaate | Silmukassa matkustaja on hetkittäin tasaisessa ympyräliikkeessä, ja kokonaisvoima ... | Silmukan alimmassa ja ylimmässä kohdassa matkustajan kiihtyvyys osoittaa keskipisteeseen (vauhti ei juuri sillä hetkellä muutu), joten kokonaisvoima ... | luettu |
| – en | In the loop the passenger is for a moment in uniform circular motion, ... | At the lowest and highest points of the loop the speed is momentarily not changing, so the acceleration of the passenger points towards the centre ... | |
| – selko | | Silmukan alimmassa ja ylimmässä kohdassa vauhti ei juuri sillä hetkellä muutu. Siellä matkustajan kiihtyvyys osoittaa keskipisteeseen. | |
| kortit fy5-voiman-vaikutussuora, fy5-momenttivarsi | vaikutuspisteen; Momenttivarsi | vaikutuskohdan; Voiman varsi (momenttivarsi) (en ennallaan: lever arm) | luettu |
| fy5-2 esimerkki, järkevyys | $196 + 392 = 588$ N; $196 \cdot 2{,}00 = 392 \cdot 1{,}00$ | $196{,}2 + 392{,}4 = 588{,}6$ N; $196{,}2 \cdot 2{,}00 = 392{,}4 \cdot 1{,}00$ (3 kieltä) | laskettu |
| fy5-2 L1-01 | kaksitoistaosa | kahdestoistaosa (fi, selko) | luettu |
| fy5-2 L1-07 periaate | kun sen painon momenttien summa | kun siihen vaikuttavien voimien momenttien summa (fi; en ja selko sanoivat jo "painojen") | luettu |
| fy5-2 L2-05 järkevyys | = 656,6 N | ≈ 656,3 N (3 kieltä) | laskettu |
| fy5-2 L2-06 järkevyys | 633,8 N; 1267,6 ja 1267,4 Nm | 843,66 − 209,93 = 633,73 N; 1267,5 Nm kummassakin (3 kieltä) | laskettu |
| fy5-3 teoria | **kierrosaika** $T$ ... **pyörimistaajuus** $f$ | **kierrosaika** eli jaksonaika $T$ ... **pyörimistaajuus** eli kierrostaajuus $f$ (fi, selko; en käyttää jo "period") | luettu |
| fy5-3 L2-06 vastaus | kuten taulukon arvoissa | kuten taulukon epätarkimmissa arvoissa (matala rata) (3 kieltä) | laskettu |
| fy5-3 L3-04 vastaus | kaksi merkitsevää numeroa, koska leveysaste $5{,}2^\circ$ ... | pyöristettynä $1\,\text{m/s}$:n tarkkuuteen kuten vähennettävät nopeudet $463$ ja $213\,\text{m/s}$ (3 kieltä); vastaus 250 m/s ennallaan | laskettu |
| fy5-3 L1-12 (ratkaisu ja kaksi valintapalautetta) | Kerroin $4{,}6$ (tai 4,4) on yli $3$ | Kerroin ... on suurempi kuin suuruusluokan raja $\sqrt{10} \approx 3{,}2$; ratkaisussa viittaus lukuun *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet* (3 kieltä) | laskettu |
| fy5-4 L3-04 järkevyys | $4\,g\,r = 545{,}6$ | $545{,}4$ (näytetyllä säteellä 13,90 m; 3 kieltä) | laskettu |
| fy5-4 L1-08 järkevyys | ... hyvin hyvän pidon, mutta on mahdollinen kuivalla asfaltilla. | joten lepokitkakertoimen on oltava vähintään $0{,}92$. Se on enemmän kuin tavallisella kuivalla asfaltilla (noin $0{,}8$), joten se onnistuu vain erittäin hyvällä pidolla. (en ja selko vastaavasti) | laskettu |
| 5-8 teoria | (ei virkettä) | Riippuvassa jousessa tasapainoasema ei ole lepopituuden kohta, joten siellä palauttava voima on jousen voiman ja painon summa, ei pelkkä jousen voima. | luettu |
| en | | In a hanging spring the equilibrium position is not at the natural length, so there the restoring force is the sum of the spring force and the weight, not the spring force alone. | |
| selko | | Riippuvassa jousessa tasapainoasema ei ole lepopituuden kohdassa. Siellä palauttava voima on jousen voiman ja painon summa, ei pelkkä jousen voima. | |
| 5-19 arvio päässä | $\approx 1{,}6$ | $\approx 1{,}7$ (tarkemman laskun 1,62 säilyy) | laskettu |
| 5-19 ja fy5-6 L1-12, suuruusluokan raja | Kerroin 1,6 / 1,98 on alle 3 | on alle noin $3$ (raja $\sqrt{10} \approx 3{,}2$; luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*) | luettu |
| en | below $3$ | below about $3$ ($\sqrt{10} \approx 3.2$; chapter *Physics as a science and the scales of the universe*) | |
| selko | sama kuin fi | sama UUSI kuin fi | |
| 5-6 mallivastaus (fi, selko; en ennallaan) | (Maan massa on $81$ Kuun massaa) | (Maan massa on noin $81$-kertainen Kuun massaan verrattuna) | luettu |
| 5-1 järkevyys (fi, selko; en:ssä ei virkettä) | kuin luvun esimerkissä | kuin teorian alussa | luettu |
| 5-5 aloituskuvan alt | kesäillan hämärässä | syyskuun illan hämärässä (selko sama) | luettu |
| en | on a summer evening at dusk | on a September evening at dusk | |
| 5-14, 5-16 ratkaisun otsikko (fi, selko) | Kuvaajan lukeminen (taulukko) | Taulukon lukeminen | check_solutions |
| en | Reading the graph | Reading the table | |
| 5-6 vaihtoehtokuvan kuvaus (`figures.py`, figures.json) | kohti Maan keskipistä. | kohti Maan keskipistettä. | figures --check |
| 6-13, 6-16, 6-18, 6-19 ja kaukoputkitehtävä (kaikki kielet) | $\gamma M = 3{,}984 \cdot 10^{14}$ | $3{,}98438 \cdot 10^{14}$ (näytetyt tulokset seuraavat nyt; 6-18 C: 3955,1 m/s = 3,96 km/s) | laskettu |
| 7-20 (kaikki kielet) | $p = (2{,}166 - 1{,}210)/1{,}210 \cdot 100\,\% = 79{,}06\,\%$ | $p = \left(\tfrac{4{,}96\,\text{s}}{2{,}77\,\text{s}} - 1\right) \cdot 100\,\% = 79{,}06\,\%$ | laskettu |
| 7-16 tehtävä | "… $0{,}37\,\text{s}$ päässä …" (suorat lainausmerkit) | ”… $0{,}37\,\text{s}$:n päässä …” (selko: vain :n; en ennallaan) | luettu |
| 7-8 väärän vaihtoehdon palaute | Jaksonaika on yhden värähdyksen kesto, ja se muuttuu, kun taajuus muuttuu. Se ei ole vakio, vaan $T = \tfrac{1}{f}$. | Jos taajuus muuttuu, jaksonaika muuttuu aina sen mukana, koska $T = \tfrac{1}{f}$: ne eivät voi muuttua toisistaan riippumatta. | luettu |
| selko | | Jos taajuus muuttuu, jaksonaika muuttuu aina sen mukana, koska $T = \tfrac{1}{f}$. Ne eivät voi muuttua toisistaan riippumatta. | |
| 7-8 mallivastaus | Jaksonaikaa ei voi pitää kiinteänä ominaisuutena, koska se muuttuu taajuuden mukana. | Jos taajuus muuttuu, jaksonaika muuttuu aina sen mukana, koska ne ovat toistensa käänteislukuja: ne eivät voi muuttua toisistaan riippumatta. | luettu |
| selko | Jaksonaika ei ole kiinteä ominaisuus, … | Jos taajuus muuttuu, jaksonaika muuttuu aina sen mukana. Ne ovat toistensa käänteislukuja, joten ne eivät voi muuttua toisistaan riippumatta. | |
| en | The period cannot be considered a fixed property, … | If the frequency changes, the period always changes with it, because they are reciprocals of each other: neither can change without the other. | |
| 8 testi 3 järkevyys (kaikki kielet) | $\approx 1{,}7$ … $1{,}7 \cdot 6{,}0\,\text{N} = 10\,\text{N}$ | $= \tfrac{5}{3}$ … $\tfrac{5}{3} \cdot 6{,}0\,\text{N} = 10\,\text{N}$ | laskettu |
| 8-20 järkevyys | noin puolet loppuvoimasta, kuten alan pitääkin olla | eli lähellä puolta loppuvoimasta $4{,}0\,\text{N}$. Työ $0{,}255\,\text{J}$ on hieman suurempi kuin kolmion $\tfrac{1}{2}\cdot 4{,}0\,\text{N}\cdot 0{,}12\,\text{m} = 0{,}24\,\text{J}$ ja selvästi pienempi kuin suorakulmion $4{,}0\,\text{N}\cdot 0{,}12\,\text{m} = 0{,}48\,\text{J}$, kuten pitääkin, kun kuvaaja kulkee pääosin näiden välissä. (selko sama) | laskettu |
| en | about half of the final force, as the area … should be | that is, close to half of the final force $4.0\,\text{N}$. The work $0.255\,\text{J}$ is slightly greater than the triangle … $0.24\,\text{J}$ and clearly smaller than the rectangle … $0.48\,\text{J}$, as it should be when the graph runs mostly between these. | |
| 8-20 tehtävä (fi, selko) | eri painoisia | eripainoisia | luettu |
| 8-21 ratkaisu | kahdesta pisteestä: origo ja $(0{,}50\,\text{m};\ 151\,\text{N})$ (mittauspiste) | Kulmakerroin luetaan kahdesta sovitetun suoran pisteestä, origosta ja kohdasta $(0{,}25\,\text{m};\ 75{,}5\,\text{N})$, joka ei ole mittauspiste. $k = 75{,}5/0{,}25 = 302\,\text{N/m}$ | laskettu |
| selko | | Kulmakerroin luetaan kahdesta sovitetun suoran pisteestä: origosta ja kohdasta $(0{,}25\,\text{m};\ 75{,}5\,\text{N})$. Jälkimmäinen ei ole mittauspiste. | |
| en | | The slope is read from two points of the fitted line: the origin and $(0.25\,\text{m};\ 75.5\,\text{N})$, which is not a measured point. | |
| 9-15 ratkaisu | suora $(1{,}00;\ 4{,}04)$ kautta | Sovitettu suora kulkee origon kautta ja esimerkiksi kohdan $(0{,}75\,\text{m};\ 3{,}03\,\text{s}^2)$ kautta, joka ei ole mittauspiste. … kolme merkitsevää numeroa kuten suoralta luetussa kohdassa; mittauspisteiden hajonta suoran ympärillä on pientä. ($a = 4{,}04$, $g = 9{,}77$ ennallaan) | laskettu |
| en | | … and, for example, through $(0.75\,\text{m};\ 3.03\,\text{s}^2)$, which is not a measured point. … three significant figures as in the point read from the line; the measured points scatter only slightly around the line. (selko: sama kuin fi) | |
| 9-16 ratkaisu | suora $(0{,}500\,\text{kg};\ 0{,}98\,\text{s}^2)$ kautta | Pisteiden läpi sovitettu suora kulkee origon ja esimerkiksi kohdan $(0{,}250\,\text{kg};\ 0{,}49\,\text{s}^2)$ kautta, joka ei ole mittauspiste. ($a = 1{,}96$, $k$ ennallaan) | laskettu |
| en | | … through $(0.250\,\text{kg};\ 0.49\,\text{s}^2)$, which is not a measured point. (selko: sama kuin fi) | |
| 9-24 a vastaus | a) $0{,}549\,\text{s}$. | a) $0{,}549\,\text{s}$ pienten kulmien kaavalla; tarkka arvo on $0{,}550\,\text{s}$, koska kulmalla $10{,}0^\circ$ jaksonaika on noin $1{,}002$-kertainen. | laskettu (AGM: 0,5504 s) |
| selko | | a) $0{,}549\,\text{s}$ pienten kulmien kaavalla. Tarkka arvo on $0{,}550\,\text{s}$, koska … | |
| en | | a) $0.549\,\text{s}$ with the small-angle formula; the exact value is $0.550\,\text{s}$, because at the angle $10.0^\circ$ the period is about $1.002$ times as long. | |
| 9 Esimerkki 4 annettu | $T = (2{,}004 \pm 0{,}02)\,\text{s}$ | $T = 2{,}004\,\text{s}$ (epävarmuus $0{,}02\,\text{s}$) (selko sama) | luettu |
| en | $T = (2.004 \pm 0.02)\,\text{s}$ | $T = 2.004\,\text{s}$ (uncertainty $0.02\,\text{s}$) | |
| fy5-10 Kaava, aallonpituus | "lyhin etäisyys kahden sellaisen kohdan välillä … Kun lähde tekee yhden täyden värähdyksen eli yhden jaksonajan T aikana, aalto etenee" | "Se on lyhin etäisyys etenemissuunnassa kahden sellaisen kohdan välillä, jotka liikkuvat täsmälleen samalla tavalla. Yhden jaksonajan $T$ aikana, eli kun lähde tekee yhden täyden värähdyksen, aalto etenee tasan yhden aallonpituuden." | luettu |
| sama, en | | "the shortest distance, measured in the direction of travel … During one period $T$, that is, while the source makes one full vibration, the wave travels exactly one wavelength." | |
| sama, selko | | "Se on lyhin etäisyys etenemissuunnassa … Yhden jaksonajan $T$ aikana lähde tekee yhden täyden värähdyksen. Samassa ajassa aalto etenee tasan yhden aallonpituuden." | |
| fy5-10 dispersio | "voi riippua aallonpituudesta" | "voi riippua aallonpituudesta ja siten myös taajuudesta" (en "and therefore also on the frequency"; selko sama kuin fi) | luettu |
| fy5-10 L2-02 | 1,5 Hz | 1,50 Hz (3 kieltä) | laskettu 18/12,0 |
| fy5-10 L2-05 | "suoralle, jonka molemmille puolille jää pisteitä" | "nousevalle suoralle." (3 kieltä) | laskettu: poikkeamat 0; 0; −0,01; 0; −0,01; 0 |
| fy5-10 L2-06 | lainaus päättyy merkkiin " | päättyy merkkiin ” (fi; en ja selko olivat jo kunnossa) | luettu |
| fy5-10 L2-07 | sarake Δt, pisteet (d; Δt) | sarake $t$; "… suoran kulmakerroin $(t, d)$-koordinaatistossa."; pisteet (t; d); rivien osamäärä d/t (3 kieltä). Vastaus sama. | luettu |
| fy5-11 Diffraktio | "Kun rako on selvästi aallonpituutta kapeampi, eli b < λ … Jo silloin … aalto leviää paljon." | "Kun rako on alle noin puolet aallonpituudesta, se toimii kuin yksi pistemäinen alkeisaallon lähde, ja aalto leviää puoliympyränä koko alueelle raon taakse. Jo silloin, kun rako on suunnilleen aallonpituuden levyinen, $b \approx \lambda$, aalto leviää laajalle, mutta heikkenee sivuille päin." | laskettu: puoliamplitudin kulma 37° (b = λ), ei rajaa kun b ≤ λ/2 |
| sama, en | | "When the slit is less than about half the wavelength wide, it acts like a single point source of wavelets … the wave spreads widely, but it weakens towards the sides." | |
| sama, selko | | "Kun rako on alle noin puolet aallonpituudesta, se toimii kuin yksi alkeisaallon lähde. … Jo aallonpituuden levyisestä raosta, $b \approx \lambda$, aalto leviää laajalle, mutta se heikkenee sivuille päin." | |
| fy5-11 mallikuvan teksti | "raon takana aalto leviää puoliympyröinä koko alueelle" | "raon takana aalto leviää laajalle, mutta heikkenee sivuille päin ja häviää lähes kokonaan esteen suunnassa." Alt: "renkaita, jotka heikkenevät sivuille päin." (3 kieltä) | kuva katsottu |
| fy5-11 inquiry (ennuste 3, johtopäätös, etsi virhe, tarkistus 1 ja 3) | "selvästi aallonpituutta kapeampi (b < λ)" | "alle noin puolet aallonpituudesta"; etsi virhe: "eli rako on vain puolet aallonpituudesta" (en "less than about half the wavelength wide") | laskettu |
| fy5-11 kalvot | "b < λ: puoliympyrä koko alueelle." / "Koska b < λ, …" | "$b$ alle noin $\lambda/2$: puoliympyrä koko alueelle." / "Koska $b$ on alle puolet aallonpituudesta, aallot leviävät koko altaaseen." (en vastaavasti) | laskettu 15/50 = 0,3 |
| fy5-11 L1-07 | "mitä lyhyempi rako" | "mitä kapeampi rako" (fi; en ja selko kunnossa) | luettu |
| fy5-11 L2-06 taulukko, rivi 1,8 cm | "joka suuntaan" | "leviää laajalle, heikkenee sivuille" (en "spreads widely, weakens to the sides"); ratkaisun järkevyys ja c-kohta: "joka suuntaan, kun b/λ = 0,5, leviää laajalle mutta heikkenee sivuille, kun b/λ = 1,0". Vastaus 8,0 sama. | laskettu |
| fy5-11 L2-06 perustelu | "kuten taajuudessa ja nopeudessa" | "kuten taajuudessa $12\,\text{Hz}$" (3 kieltä) | luettu |
| fy5-12 L2-05 periaate | "vierekkäisten kohtien matkaerot eroavat yhdellä aallonpituudella" | "etumerkillinen matkaero $d - 2x$ muuttuu vierekkäisten kohtien välillä yhden aallonpituuden" (3 kieltä) | laskettu |
| fy5-12 L2-05 vastaus | "kuten paikoissa ja äänen nopeudessa" | "koska erotus $1{,}25\,\text{m}$ ja äänen nopeus on annettu kolmen numeron tarkkuudella" (3 kieltä) | luettu |
| fy5-12 L3-02 | "voimakkaasti, kuten tehtävä sanoo" | "joten piste värähtelee voimakkaasti eikä ole levossa, kuten sana *seuraavan* edellyttää: välissä ei ole toista lepotaajuutta." (en "as the word *next* requires"; selko vastaavasti) | luettu |
| fy5-12 L3-05 | 4,212; 4,013; 5,322; 4,722 m | 4,2122; 4,0128; 5,3217; 4,7223 m (3 kieltä) | laskettu uudelleen |
| fy5-12 inquiry, etsi virhe | lainausmerkeissä näkyvä kenoviiva | ”…” (en “…”) (3 kieltä) | luettu JSON |
| fy5-13 Ilmapatsas | | lisäys: "Luvun kuvissa näkyy ilman siirtymä; paine vaihtelee päinvastoin, eniten siirtymän solmussa ja vähiten kuvussa." | luettu |
| sama, en | | "The figures of this chapter show the displacement of the air; the pressure varies the opposite way, most at a displacement node and least at an antinode." | |
| sama, selko | | "Luvun kuvat näyttävät ilman siirtymän. Paine vaihtelee päinvastoin: eniten siirtymän solmussa ja vähiten kuvussa." | |
| fy5-13 fi ja selko | "pääkorjaus" | "päätykorjaus" | grep |
| kortit fi ja en | "solmu / kupu" (avoin ja puoliavoin putki) | "siirtymän solmu / siirtymän kupu" | luettu |
| 14 teoria | (puuttui) | Kiinteässä aineessa voi edetä myös poikittaisia aaltoja. | luettu |
| 14 teoria, en | | In a solid, transverse waves can travel as well. | |
| 14 teoria, selkosuomi | | Kiinteässä aineessa voi edetä myös poikittaisia aaltoja. | |
| 14 kalvo | Ääni on pitkittäinen paineaalto | Ääni ilmassa on pitkittäinen paineaalto (en: Sound in air is a longitudinal pressure wave) | luettu |
| 14 tiivistelmä | Ääni on pitkittäinen paineaalto | Ääni on ilmassa ja nesteissä pitkittäinen paineaalto (selkosuomi sama; en: Sound in air and in liquids …) | luettu |
| 16-luvun kortti Ääniaalto | Väliaineessa etenevä … | Ilmassa tai nesteessä etenevä … (en: … through air or a liquid) | luettu |
| 14 harmoninen sarja | harmonisiksi | ääneksiksi tai harmonisiksi (selkosuomi sama) | luettu |
| 14 teoria | (puuttui) | Kaikkien soittimien, kuten lyömäsoittimien, yläsävelet eivät ole harmonisia. | luettu |
| 14 teoria, en | | Not all instruments have harmonic overtones: percussion instruments, for example, do not. | |
| 14 teoria, selkosuomi | | Kaikkien soittimien yläsävelet eivät ole harmonisia. Näin on esimerkiksi lyömäsoittimissa. | |
| 14 FFT | Soittimen spektrissä piikit ovat harmonisen sarjan taajuuksilla. | Kielisoittimen ja puhaltimen spektrissä piikit ovat likimain harmonisen sarjan taajuuksilla. (selkosuomi sama; en vastaava) | luettu |
| 14 tiivistelmä | Soittimen osasävelet muodostavat harmonisen sarjan | Kieli- ja puhallinsoittimien osasävelet muodostavat likimain harmonisen sarjan (selkosuomi sama; en vastaava) | luettu |
| 14 kortti | Äänenväri | Sointiväri (äänenväri) | luettu |
| 14-11 | Pilli soi äänen, | Pillistä lähtee ääni, | luettu |
| 14-11 ja 15-19 ratkaisu | alle $3$ / yli $3$ | alle/yli noin $3$ (raja on $\sqrt{10} \approx 3{,}2$, luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*); en ja selkosuomi vastaavat | luettu (fy1-1: "noin 3") |
| 14-12 | $259\,\text{Hz}$; erotus | $259\,\text{Hz}$. Erotus (en samoin) | luettu |
| 14-17 | kolme merkitsevää numeroa kuten taulukossa | kokonaisina hertseinä kuten taulukon taajuudet (en: in whole hertz like the table frequencies) | luettu |
| 14 ratkaisut | Soittimen … (periaate) | Kuvan spektrin piikit ovat tasavälein …; Huilun ja viulun osasävelet … | luettu |
| 14-22 tehtävä | Kun hän kiristää kieltä hieman, huojuntataajuus kasvaa arvoon $6\,\text{Hz}$. | Kun hän kiristää kieltä hieman, huojunta ei ensin hidastu vaan nopeutuu heti, ja huojuntataajuus kasvaa arvoon $6\,\text{Hz}$. | päätelty |
| 14-22 selkosuomi | | … huojunta ei ensin hidastu. Se nopeutuu heti, ja huojuntataajuus kasvaa arvoon $6\,\text{Hz}$. | |
| 14-22 en | | … the beats do not slow down first but speed up at once, and the beat frequency grows to $6\,\text{Hz}$. | |
| 14-22 ratkaisu | Koska huojunta nopeutui eli erotus kasvoi …; olisi hidastunut | Koska huojunta nopeutui heti eikä ensin hidastunut, erotus kasvoi koko ajan …; olisi ensin hidastunut (kaikki kielet) | päätelty |
| 15 teoria | Myös korva aistii voimakkuuden suunnilleen logaritmisesti: noin $10\,\text{dB}$ … | Korva ei kuitenkaan aisti voimakkuutta suorassa suhteessa intensiteettiin: noin $10\,\text{dB}$ … | luettu |
| 15 teoria, en | | The ear does not, however, sense loudness in direct proportion to the intensity: … | |
| 15 teoria, selkosuomi | | Korva ei kuitenkaan aisti voimakkuutta samassa suhteessa kuin intensiteetti kasvaa. … | |
| 15 testitehtävä 3 | ei kuulosta sata kertaa voimakkaalta, vaan noin nelinkertaiselta, koska korva aistii … logaritmisesti | ei kuulosta sata kertaa voimakkaammalta vaan noin neljä kertaa niin voimakkaalta, koska noin $10\,\text{dB}$:n lisäys kuulostaa suunnilleen kaksinkertaiselta ja ero on $20\,\text{dB}$. (en ja selkosuomi vastaavat) | laskettu (2 · 2) |
| 15-22 itsearviointi | tuulettimen kuulee vain herkimmillä kuulijoilla ja taajuuksilla | tuulettimen voivat kuulla vain herkimmät kuulijat herkimmillä taajuuksilla (en ja selkosuomi jo kunnossa) | luettu |
| 15 aloituskuvan teksti (figures.py, figures.json) | Kaiuttimista leviää …; istuu kaksi kuulijaa | Oikeasta kaiutintornista leviää …; seisoo kaksi kuulijaa (en, selkosuomi vastaavat) | kuva katsottu |
| 15 kuvaajien aria-label | nollasta kymmeneen metriin | yhdestä kymmeneen metriin (en, selkosuomi vastaavat) | luettu figures.py |
| 15 ratkaisut (15-5, 15-13, 15-19, testitehtävä 3) | puolipisteellä alkava lisäys | oma virke (fi ja en; selkosuomi oli jo) | luettu |
| 16 teoria | saavutetaan tai ylittyy, kuulonsuojaimia on käytettävä, ja työnantajan on vähennettävä melua … | saavutetaan tai ylittyy, kuulonsuojaimia on käytettävä. Jos arvo ylittyy, työnantajan on lisäksi vähennettävä melua suunnitelmallisesti meluntorjuntaohjelman avulla. (en ja selkosuomi vastaavat) | Finlex 85/2006 |
| 16 kalvo | $85$: suojaimia on käytettävä, ja melua vähennetään suunnitelmallisesti. | $85\,\text{dB(A)}$: suojaimia **on käytettävä**; jos arvo ylittyy, tarvitaan meluntorjuntaohjelma. (en samoin) | Finlex |
| 16-24 järkevyys | $1{,}59 : 0{,}25 = 6{,}3 \approx 2^{8/3} = 6{,}35$ | $1{,}587\,\text{h} : 0{,}25\,\text{h} \approx 6{,}35 \approx 2^{8/3}$ (kaikki kielet) | laskettu |
| 16 Testaa ja arvioi | korvia huumaavaa; $2{,}0\,\text{h}$; tasot | korviahuumaavaa; $2{,}0\,\text{h}$. Tasot (en: ". The levels") | luettu |
| 17 tutki, oikea vaihtoehto | joten kaiku on voimakas ja luun taakse pääsee vain vähän ääntä. | joten kaiku on voimakas. Luu lisäksi vaimentaa läpi päässeen äänen nopeasti. | luettu (taulukko 40 %) |
| 17 sama, selkosuomi | | Kaiku on siis voimakas. Lisäksi luu vaimentaa läpi päässeen äänen nopeasti. | |
| 17 sama, en | | so the echo is strong. Bone also quickly attenuates the sound that gets through. | |
| 17-15 ratkaisu | 1481; 1474; 1481; 1477; summa 5914 | 1481,5; 1474,2; 1481,5; 1477,1; summa 5914,3; keskiarvo 1478,6 (kaikki kielet) | laskettu |
| 17-24 | pienemmän | pienimmän | luettu |
| 17-6 | Maapallon / Maapalloa | maapallon / maapalloa (selkosuomi samoin) | luettu |
| 17-9 | $20\,\text{ms}$ kuluttua | $20\,\text{ms}$:n kuluttua (selkosuomi samoin) | luettu |
| (ei muutoksia) | | | |

**Osa B, huomiot**

`lessons/FY5/fy5-9/answers.py`: vain kommenttien pisteet (0,75; 3,03) ja (0,250; 0,49). Yhtään vastausta, toleranssia tai tunnusta ei muutettu.

## Arvion havainnot

| luku | tehtävä tai kohta | tulos | perustelu | laskettu/luettu |
|---|---|---|---|---|
| fy5-1 | käsitekortit: momenttivarsi, vaikutuspiste | korjattu | luvun termit ovat voiman varsi ja vaikutuskohta | luettu |
| fy5-2 | 2-7 (L1-07) painon momentit | korjattu | lauta on painoton | luettu |
| fy5-2 | 2-13 (L2-05) 656,6 N | korjattu | näytetyistä luvuista 656,3 N | laskettu |
| fy5-2 | 2-14 (L2-06) momentit eivät mene tasan | korjattu | tarkemmilla välituloksilla 1267,5 Nm | laskettu |
| fy5-2 | esimerkki 1, 588 N | korjattu | paino 588,6 N | laskettu |
| fy5-2 | 2-1 (L1-01) kaksitoistaosa | korjattu | kirjoitusvirhe | luettu |
| fy5-3 | 3-18 (L2-06) merkitsevät numerot | korjattu (perustelu) | vastaus 3,07 km/s pätee | laskettu |
| fy5-3 | 3-24 (L3-04) perustelu | korjattu | erotuksen tarkkuus määräytyy desimaaleista | laskettu |
| fy5-3 | kaavalaatikko "Kierrostaajuus" | korjattu tekstissä | otsikko on MAFY-nimi (`docs/fy5/kaavanimet.tsv`), ei muuteta; teksti rinnastaa termit | luettu |
| fy5-3 | otsikon "jaksonaika" ei esiinny | korjattu | termi lisätty tekstiin | luettu |
| fy5-3 | 3-12 (L1-12) suuruusluokan raja (vakavin 7) | korjattu | päätetty sääntö √10; vaihtoehdot ja avain ennallaan, tehtävänantoon ei lisätty mitään | laskettu |
| fy5-4 | 4-21 (L3-04) 545,6 | korjattu | 545,6 tuli pyöristämättömästä säteestä | laskettu |
| fy5-4 | 4-8 (L1-08) kuiva asfaltti | korjattu | 9,0/9,81 = 0,92 > 0,8 | laskettu |
| fy5-4 | 4-21 ja 4-22 kuvien alt-tekstit | ei korjattu, jaettu koodi | teksti syntyy `scripts/fbd.py`:ssä `voimakuvio`-lohkosta; lukukohtaista korjausta ei ole | luettu |
| fy5-4 | 210 m ja 27 km/h pyöristys (liite 54) | ei pidä paikkaansa | L3-01 ja L3-03 sanovat jo, miksi raja pyöristetään | luettu |
| fy5-5 | 5-19 arvio 1,6 | korjattu | 5/3 = 1,7 | laskettu |
| fy5-5 | 5-6 "81 Kuun massaa" | korjattu | kieli | luettu |
| fy5-5 | 5-1 "luvun esimerkissä" | korjattu | arvo 0,28 µN on teorian alussa | luettu |
| fy5-5 | aloituskuva kesä/syyskuu | korjattu | alt-teksti; kuva ennallaan | luettu |
| fy5-5 | 5-14–5-16 otsikko | korjattu 5-14 ja 5-16; 5-15 ennallaan | 5-15:n tehtävänannossa on "kuvaaja"-sana, jolloin `check_solutions.py` vaatii otsikon "Kuvaajan lukeminen" | ajettu |
| fy5-6 | 6-18 rivi C (yhteenveto 11) | korjattu | näytetty $\gamma M$ kuudella numerolla; taulukko ja vastaus ennallaan | laskettu: 3955,1 m/s |
| fy5-6 | välivaiheet 6-13, E3, 6-16, 6-19 | korjattu | sama | laskettu |
| fy5-6 | "keskipistä" | korjattu | `figures.py` | luettu |
| fy5-7 | 7-20 79,06 % | korjattu | lasketaan ajoista | laskettu: 79,06 |
| fy5-7 | 7-16 "0,37 s päässä" | korjattu | | luettu |
| fy5-7 | Koe 3 Muutetaan | odottaa opettajaa | `inquiry.py` näyttää vain yhden `vary`-parametrin; johdanto sanoo jo "hienosäädä kumpaakin". Vaatii jaetun koodin muutoksen. | luettu |
| fy5-7 | 7-8 perustelu (vakavin 5) | korjattu | virhekäsitystä tukeva perustelu poistettu | luettu |
| fy5-8 | 8-20 järkevyys | korjattu | pinta-alaa verrataan pinta-aloihin | laskettu |
| fy5-8 | testi 3 "1,7 · 6,0 = 10" | korjattu | 5/3 | laskettu |
| fy5-8 | "eri painoisia" | korjattu | | luettu |
| fy5-8, fy5-9 | sovitustehtävät 8-21, 9-15, 9-16 (vakavin 10) | korjattu | suoralta luetaan piste, joka ei ole mittauspiste; tulokset ennallaan | laskettu |
| fy5-9 | 9-24 a 0,549 s (vakavin 2) | korjattu | likiarvo ja tarkka arvo sanottu | laskettu |
| fy5-9 | Esimerkki 4 tarkkuus | korjattu | epävarmuus erikseen | luettu |
| fy5-10 | 10-12 (L2-02) 1,5 Hz | korjattu | 1,50 Hz | laskettu |
| fy5-10 | 10-17 (L2-07) Δt ja (d; Δt) | korjattu | ks. Muutokset | luettu |
| fy5-10 | 10-15 (L2-05) pisteitä molemmin puolin | korjattu | yksikään piste ei ole suoran yläpuolella | laskettu |
| fy5-10 | Kaava, sulautunut virke | korjattu | | luettu |
| fy5-10 | 10-16 (L2-06) lainausmerkit | korjattu | vain fi | luettu |
| fy5-11 | diffraktion mallikuvan teksti | korjattu | kuvassa renkaat haalistuvat sivuille | kuva katsottu |
| fy5-11 | 11-14 b (L2-06) perustelu | korjattu | vain taajuus on kaksinumeroinen | luettu |
| fy5-11 | 11-7 (L1-07) "lyhyempi rako" | korjattu | | luettu |
| fy5-11 | Valokuvat: englanninkielinen nimi ja sijoitus | odottaa (jaettu tiedosto) | otsikko tulee photos.jsonista ja build.py näyttää yhden otsikon kaikille kielille | luettu |
| fy5-11 | b ≈ λ kolmella tavalla (vakavin 4) | korjattu; SVG:n merkintä odottaa opettajaa | yksi raja: puoliympyrä, kun rako on alle noin puolet aallonpituudesta | laskettu |
| fy5-12 | 12-23 (L3-05) nelinumeroiset matkat | korjattu | viisi numeroa | laskettu |
| fy5-12 | 12-13 (L2-05) periaate | korjattu | etumerkillinen matkaero | laskettu |
| fy5-12 | 12-13 (L2-05) numeroiden perustelu | korjattu | | luettu |
| fy5-12 | 12-20 (L3-02) "kuten tehtävä sanoo" | korjattu | | luettu |
| fy5-12 | Esimerkki 2 / etsi virhe, kenoviiva | korjattu | | luettu |
| fy5-12 | kuvan englanninkielinen tekijätieto | odottaa (jaettu tiedosto) | sama kuin fy5-11 | luettu |
| fy5-13 | liite A ja yhteenveto | ei varmoja virheitä | liite A:n kohdat ovat todennäköisiä ongelmia | luettu |
| fy5-14 | 14-17 | korjattu | taulukossa nelinumeroisia arvoja | luettu |
| fy5-14 | 14-11 "Pilli soi äänen" | korjattu | soida ei saa objektia | luettu |
| fy5-14 | käsitekortit Äänenväri, Äänes | korjattu | kortti nimettiin, ja teoria käyttää sanaa äänes; kortti-id säilyi | luettu |
| fy5-14 | 14-12 puolipiste | korjattu | oma virke | luettu |
| fy5-15 | Testaa 3 vertailumuoto | korjattu | | luettu |
| fy5-15 | 15-22 sijamuoto | korjattu | | luettu |
| fy5-15 | aloituskuvan teksti | korjattu (teksti) | kuvassa seisotaan ja kaaret lähtevät oikealta; kuva itse odottaa opettajaa | kuva katsottu |
| fy5-15 | "nollasta kymmeneen" | korjattu | käyrät piirretään välillä 1–10 m | luettu |
| fy5-16 | 16-24 järkevyys | korjattu | 8 h / 2^(7/3) = 1,5874 h | laskettu |
| fy5-16 | meluntorjuntaohjelman raja (vakavin 3) | korjattu | asetus: suojaimet, kun altistus "vastaa … tai ylittää"; ohjelma, kun se "ylittää". Tehtävä 16-19 c oli oikein | Finlex |
| fy5-16 | korviahuumaavaa | korjattu | yhdyssanana varmasti oikein | luettu |
| fy5-16 | Testaa 3 katkelma | korjattu | oma virke | luettu |
| fy5-17 | 17-15 summa | korjattu | | laskettu |
| fy5-17 | 17-24 pienimmän | korjattu | en ja selkosuomi olivat oikein | luettu |
| fy5-17 | 17-6 maapallo | korjattu | | luettu |
| fy5-17 | 17-9 genetiivi | korjattu | | luettu |
| fy5-15 | vakavin 6 (logaritmisuus) | korjattu | ristiriita potenssilain kanssa, pieni sanamuoto | päätelty |
| fy5-17 | vakavin 8 (heijastus) | korjattu | 40 % heijastuu, 60 % läpäisee | luettu |
| fy5-14 | vakavin 9 (14-22) | korjattu | 436 → 446 Hz antaisi myös 4 → 6 Hz | laskettu |
| fy5-14, fy5-15 | vakavin 7 (suuruusluokan raja) | korjattu | päätetty sääntö: raja ratkaisuun, vaihtoehdot ennallaan | luettu |
| koe, Sovella | (ei yhtään) | | FY5.md:ssä ja yhteenvedossa ei ole FY5:n koe- tai Sovella-havaintoja, ja liitteen koehavainto koskee FY6:ta | haettu |

## YO, KOE, LOPS, QA


**Osa E**

| tunnus | tila | mitä tarkistettiin ja mitä ei |
|---|---|---|
| YO-01 | jo kunnossa | Koe ja Sovella: ratkaisuissa suure ratkaistaan symboleina ennen sijoitusta, ja kriteerit vaativat sitä. Lukujen harjoitustehtäviä ei tässä osassa luettu. |
| YO-02 | jo kunnossa | Sijoitukset, muunnokset, yksiköt ja pyöristykset luettu (koe, Sovella). |
| YO-03 | jo kunnossa | Oma kuvaaja: k4, k6, s2, s3. |
| YO-04 | jo kunnossa | k4 (leikkauskohta), k6 (suora origon kautta), s2, s3: malli perustellaan fysikaalisesti ja kertoimet tulkitaan. |
| YO-05 | jo kunnossa | Itse tuotettu voimakuvio: k2, k3, s1. |
| YO-06 | jo kunnossa | Johtopäätöskriteerit nojaavat lakiin tai aineistoon (k3, k6, k7, s1–s4). |
| YO-07 | jo kunnossa | Epävarmuus: k4a, k6d, s3c. |
| YO-08 | jo kunnossa | Monivaiheiset ilman annettua kaavaa: k7, s1, s2c, s4d. |
| YO-09 | jo kunnossa, suppeasti | Moduulin sisäistä yhdistämistä (k2 momentti ja värähtely). Muiden moduulien sisältöjä yhdistävää kertaustehtävää ei ole. |
| YO-10 | jo kunnossa | Mallin, oletusten ja väitteiden arviointi: k6e, k7e, s1c–d, s2d, s3c, s4e. |
| KOE-01 | jo kunnossa | Kaikki yhdeksän keskeistä sisältöä ovat kokeessa (matriisi alla). |
| KOE-02 | jo kunnossa | Kaikki kokeen laskukohdat ja monivalinnat ratkaistu uudelleen (myös suorasovitukset); tulokset vastaavat tasks.jsonia ja ratkaisuja. Sanalliset kohdat luettu. |
| KOE-03 | jo kunnossa | Kriteerien pisteet = kohdan pisteet joka kohdassa. Osa 1 20 p, k2–k5 15 p (valitaan 2), k6–k7 20 p (valitaan 1): enintään 70 p = `max_points`. Kaikki tehtävät yhteensä 120 p. Sovella: s1 18, s2 15, s3 14, s4 17 = 64 p. |
| KOE-04 | jo kunnossa | ”Hyväksytään myös” -osiot; niiden rajat sopivat toleransseihin. |
| KOE-05 | jo kunnossa, KaTeX-renderöinti ei testattu | Kaikki koe- ja Sovella-kuvat piirretty selaimella ilman KaTeXia ja katsottu (suomi): arvot, suunnat ja nuolten suhteet oikein. Nimiöiden asettelua ja en-/selkokuvia ei tarkistettu silmin. |
| KOE-06 | jo kunnossa | Lähtötiedot ja oletukset on annettu. s3d edellyttää c-kohdan lisämassaa, mikä sanotaan tehtävässä. |
| KOE-07 | jo kunnossa (arvio) | 120 min, 70 p; oma arvio noin 105 min. Ei testattu opiskelijoilla. Sivu ei väitä YTL-vastaavuutta. |
| KOE-08 | jo kunnossa | Laadullista päättelyä, kokeellisuutta (k4, k6) ja aineistoa (k4, k6, k7). |
| KOE-09 | jo kunnossa | Johdannossa: sama virhe vähentää pisteitä vain kerran. |
| KOE-10 | jo kunnossa | `skills` ja `links` ohjaavat lukuihin. Sivulla ei testattu. |
| LOPS-05 | jo kunnossa | Matriisi alla. Resonanssi ei ole curriculum.jsonin FY5:n keskeisissä sisällöissä; sitä käsitellään luvussa fy5-13 (ks. kysymys 1). |
| QA-03 | vaatii testausta (vain tämän osan kattavuus) | Laskettu: kaikki kokeen ja Sovellan numeeriset kohdat. Luettu: sanalliset kohdat ja ratkaisut. Lukujen harjoitustehtäviä ei ratkaistu tässä osassa. en ja selkosuomi: lukuarvot verrattu koneellisesti suomeen (identtiset), tekstiä ei luettu. |
| QA-04 | jo kunnossa osin | Kuvat verrattu tehtävänantoon ja ratkaisuun (ks. KOE-05). s2:n NASA JPL -arvot vastaavat tunnettuja arvoja, mutta lähdettä ei avattu verkossa eikä rasterikuvien käyttöoikeuksia tarkistettu. |
| QA-05 | vaatii testausta | Kokeessa ja Sovellassa ei ole vastauskenttiä (itsearviointi); tasks.jsonin toleranssit hyväksyvät tekstissä mainitut pyöristykset. Lukujen 377 numeerista vastausta (harjoitukset ja inquiry) käyty skriptillä, löydökset alla. Selaimessa ei testattu. |

### LOPS-05-matriisi
Luvun harjoitustehtävät ovat `fy5-N-L1-*`, `-L2-*`, `-L3-*`.

| tavoite tai sisältö | luvut | koe ja Sovella |
|---|---|---|
| T1 planetaarinen liike ympyräliikkeenä | fy5-5, fy5-6 | k3, s2 |
| T2 värähtely ja aallot, mekaaninen värähtely ja ääni tutkien | fy5-7 – fy5-14 | k4, k6, s3, s4 |
| T3 jaksollisen liikkeen käsitteet | fy5-3, fy5-7 | k1e, k4, s4a |
| T4 värähtely ja ääni jaksollisena liikkeenä | fy5-7, fy5-9, fy5-14 | k1f, k5, s3, s4 |
| momentti ja kiertyminen | fy5-1 | k1a, k2, s1 |
| tasapaino kiertymisen suhteen | fy5-2 | k1b, k2a–c, s1a–c |
| ympyräliike ja normaalikiihtyvyys | fy5-3, fy5-4 | k1c, k3, s1d–e |
| gravitaatiolaki ja planetaarinen liike | fy5-5, fy5-6 | k1d, k3, s2 |
| jaksonaika, taajuus, amplitudi | fy5-7 | k1e–f, k4, s4a |
| harmoninen voima, värähtely, potentiaalienergia | fy5-8, fy5-9 | k1f, k2d, s3 |
| aaltojen synty, eteneminen, heijastuminen | fy5-10, fy5-11, fy5-17 | k1g, k5, k6 |
| diffraktio, interferenssi, seisovat aallot | fy5-11 – fy5-13 | k1h, k5a, k6e, s4b |
| ääni, intensiteettitaso, ominaisuudet | fy5-14 – fy5-16 | k1i–j, k5d, k7, s4 |
| kokeellisuus: heilurin heilahdusaika | fy5-9 (`koe-1`…`koe-5`) | k4 |
| kokeellisuus: äänen nopeus | fy5-13 (L2-02, L2-06), fy5-14 | k6 |
| kokeellisuus: taajuusanalyysi (FFT) | fy5-14 (`spektri`, `fft`), fy5-12 (`fourier`) | s4a (vain signaalin luku, ei spektriä) |
| sinifunktion sovittaminen | fy5-7 | ei kokeessa |
| resonanssi | fy5-13 (L2-02, L2-05, L2-06, L3-03, L3-05) | ei nimeltä |

### QA-05: vastauskentät, ilmoitetaan lukujen tekijöille (ei muutettu)
| tehtävä | havainto | ehdotus |
|---|---|---|
| fy5-16-L3-01 | Vastaus 125 %, toleranssi 2 %. Ratkaisu sanoo itse, että ajat on annettu kahdella numerolla ja tulos on noin 1,3-kertainen. 130 % ja 120 % (4 %) saavat vain ”Lähellä”. | toleranssi 0,05 |
| fy5-4 inquiry, 15,6 m/s | Lähtöarvot kahdella numerolla (0,50; 50 m). 16 m/s (2,6 %) saa vain ”Lähellä”. | toleranssi 0,03 |
| fy5-1 inquiry `siirto`, 135,3 Nm | 140 Nm (3,5 %) saa vain ”Lähellä”; kulma 40° on kahden numeron arvo, muut kolmen. | pieni asia, lukijan harkintaan |

Muissa skriptin osumissa (kahden numeron pyöristys hylkäytyy) lähtöarvot ja ratkaisu ovat kolmen numeron tarkkuisia, joten ei muutettavaa.

### Muistikorttien läpikäynti (`kortit/fy5.json`, ei muutettu)
Selvää fysiikkavirhettä kaavoissa ei löytynyt. Tila luettu työpuusta, kun muut tekijät vielä muokkasivat kortteja.

| kortti | luku | havainto |
|---|---|---|
| `fy5-pyorahdys` | fy5-6 | ”Yksi kokonainen kierros ympyräradalla.” Arvion mukaan sivu käyttää pyörähdystä vain akselin ympäri pyörimisestä. |
| `fy5-geostationaarinen-rata` | fy5-6 | Ei sano, että satelliitti kiertää samaan suuntaan kuin Maa pyörii. |
| `fy5-jousivoima` | fy5-8 | Kortin `luku` on fy5-9; käsite opetetaan luvussa fy5-8. |
| `fy5-aaniaalto` | fy5-14 | Kortin `luku` on fy5-16. |
| `fy5-melu` | fy5-16 | Arvion havainto: määritelmä poikkeaa teorian määritelmästä. |


## Korttikorjaukset kokoamisen jälkeen

Korttien `fy5-jousivoima` (luku fy5-9 → fy5-8) ja `fy5-aaniaalto` (fy5-16 → fy5-14) `luku`-kenttä korjattu (fi, en).

## STYLE-FY5-8 (koordinaattorin lisäys)

Lähde: haaran `claude/korjauslista-style-fy5-8` raportti. FY5:n yhdeksästä rivistä neljä on tekstikorjauksia ja viisi PED-08-rivejä; hylättyjä tekstikorjauksia ei ole.

| kohta | tulos | huomio |
|---|---|---|
| fy5-3-L1-06 palaute, "keskipistä" | korjattu (fi) | en ja selkosuomi olivat jo oikein |
| fy5-15 solutions, "ilman ääntä vaimentavan vaikutuksen" | korjattu (fi) | en ja selkosuomen lauseet ("ilman aiheuttama vaimennus") olivat jo selviä |
| kortti gravitaatiolaki | korjattu (fi, en) | "suoraan verrannollinen" ja r:n merkitys |
| kortti momentti | korjattu (fi, en) | r:n merkitys (voiman varsi, en lever arm) |

### PED-08: valmiit ehdotukset opettajan päätettäväksi (ei toteutettu)

Kukin olisi uusi lopun kysymys; suositus: lähtölippuun (`exit-ticket.json`), ei nykyisen tilalle. Lasketut arvot on laskettu tässä, ei `answers.py`:ssä.

| luku | kysymys | vastaus | palaute |
|---|---|---|---|
| fy5-5 (tavoite 1: voimat ja kiihtyvyydet) | Omena, jonka massa on $0{,}20\,\text{kg}$, putoaa. Vertaa Maan omenaan ja omenan Maahan kohdistamia voimia ja näiden kappaleiden kiihtyvyyksiä. Maan massa on $5{,}97 \cdot 10^{24}\,\text{kg}$. | Voimat ovat yhtä suuret ja vastakkaissuuntaiset, $F = mg \approx 2{,}0\,\text{N}$. Omenan kiihtyvyys on $9{,}81\,\text{m/s}^2$ ja Maan $a = F/M \approx 3{,}3 \cdot 10^{-25}\,\text{m/s}^2$. | Voima ja vastavoima ovat aina yhtä suuret; kiihtyvyys riippuu massasta ($a = F/m$). |
| fy5-7 (tavoite 2: poikkeama sinimallilla) | Punnuksen poikkeama on $x = 4{,}0\,\text{cm} \cdot \sin\left(\tfrac{2\pi t}{0{,}80\,\text{s}}\right)$. Kuinka suuri poikkeama on hetkellä $t = 0{,}10\,\text{s}$? | $x = 4{,}0\,\text{cm} \cdot \sin\left(\tfrac{\pi}{4}\right) \approx 2{,}8\,\text{cm}$ | Kulma on radiaaneina: aseta laskin radiaanitilaan. |
| fy5-9 (tavoite 3: heilurin jaksonaika epävarmuuksineen) | Heilurin kymmenen jakson ajaksi mitattiin $20{,}1\,\text{s}$, $20{,}3\,\text{s}$ ja $19{,}9\,\text{s}$. Määritä jaksonaika epävarmuuksineen. | Keskiarvo $20{,}1\,\text{s}$, virhearvio $(20{,}3 - 19{,}9)/2 = 0{,}2\,\text{s}$, joten $T = (2{,}01 \pm 0{,}02)\,\text{s}$ | Kymmenen jakson mittaus pienentää yhden jakson epävarmuuden kymmenesosaan. |
| fy5-15 (tavoite 1: intensiteetti) | Kaiuttimen ääniteho on $0{,}10\,\text{W}$. Mikä on intensiteetti $5{,}0\,\text{m}$:n päässä, kun ääni leviää tasaisesti joka suuntaan eikä heijastu? | $I = \tfrac{P}{4\pi r^2} \approx 3{,}2 \cdot 10^{-4}\,\text{W/m}^2$ | Jaa koko pallon pinta-alalla $4\pi r^2$, älä pelkällä $r^2$:lla. |
| fy5-17 (tavoite 3: järistyksen etäisyys) | S-aalto saapuu $15\,\text{s}$ P-aallon jälkeen, $v_\text{P} = 6{,}0\,\text{km/s}$ ja $v_\text{S} = 3{,}5\,\text{km/s}$. Kuinka kaukana järistys tapahtui? | $d = \dfrac{\Delta t}{1/v_\text{S} - 1/v_\text{P}} \approx 1{,}3 \cdot 10^{2}\,\text{km}$ | Aikaero on kahden kulkuajan erotus, $d/v_\text{S} - d/v_\text{P}$; nopeuksia ei vähennetä toisistaan. |

## Arvion kohta 28 (koordinaattorin lisäys): fy5-12 Esimerkki "Etsi virhe"

Lähteessä ja rakennetussa sivussa ei ole kenoviivaa. Toinen oire toistui: kysymyksen erottelija (viimeinen virke) otti mukaansa lainauksen lopun. Korjattu lisäämällä lainauksen jälkeen virke ("Päättelyssä on virhe. Missä se on?"), fy5-10, fy5-11 ja fy5-12, fi, en ja selkosuomi.

## Simulaatio fy5-12: lukema Δs = |s₁ − s₂| (koordinaattorin lisäys)

Tarkistettu `assets/sims/fy5/fy5-12/sim.js`: kun lähteiden vaihe-ero k ei ole 0 eikä ½ jaksoa, ehto riippuu etumerkillisestä erotuksesta s₂ − s₁ (kumoutuminen, kun (s₂ − s₁)/λ + k = n + ½), joten kohdissa x = +3 ja −3 Δs on sama mutta amplitudi eri. Kokeissa k on lukittu nollaan. Korjattu yhdellä virkkeellä *Laskennan selitys* -laatikkoon (fi, en, selkosuomi; `inquiry.json`, aktiviteetti 4 `calc`). Lukeman nimeä tai arvoa ei muutettu (teksti on jaetussa `lang/fi.json`:ssa). Laskettu (kaavasta), ei ajettu selaimessa.

## Kysymykset opettajalle


**Osa A**


Todennäköisiä ongelmia, jotka koskevat vastausta, avainta tai opetettavaa (ei korjattu):

1. **fy5-1 L2-04 (1-14): tarkistin hylkää tarkan arvon 231 N** ("Lähellä"): vastaus 235,9 ±2 % = 231,2–240,6. Ehdotus: `tolerance` 0.025 kaikissa kielissä (230,0–241,8). Laskettu.
2. fy5-1 teoria: "Vääntövaikutuksen ratkaisee voiman vaikutussuora". Ehdotus: "Voiman varren ratkaisee voiman vaikutussuora".
3. fy5-1 L3-01 (1-18): perustelu nojaa vain etäisyyteen 0,175 m, vaikka 500 N on mukana. Ehdotus: mainita, että 500 N luetaan kolmella numerolla.
4. fy5-1 Testaa 2: saranoiden viereinen voima on puolustettava vaihtoehto. Ehdotus: anna etäisyys 5 cm.
5. fy5-2: kirjain r on sekä voiman varsi että etäisyys (M = F r sin α). Ehdotus: etäisyydelle d.
6. fy5-2 L1-01: käden momentti lasketaan positiiviseksi, vaikka se kiertää myötäpäivään. Ehdotus: kerro valittu suunta ratkaisussa.
7. fy5-2 (yhteenveto 23): mikään tehtävä ei kysy saranan voimaa. Ehdotus: lisäkohta tehtävään L3-02 (uusi sisältö).
8. fy5-3 L2-08 (3-20): "Kuinka paljon suurempi" voi tarkoittaa suhdetta. Ehdotus: "Kuinka monta metriä sekunnissa suurempi".
9. fy5-4: teoria käsittelee vain tasaista ympyräliikettä, mutta L2-08 ja L3-04 ovat pystysilmukoita ja L3-05 kallistettu kaarre. Ehdotus: lyhyt kappale.
10. fy5-4 L2-08 voimakuvio D: nopeusnuoli näyttää samalta kuin sivun mallikuvien nopeus, joten D voi olla puolustettava. Kuvan muutos: päätätkö?

Arvion lisäkuvat (fy5-2 L2-03 hauis, kottikärryt, tuoli; fy5-3 aloituskuvan lapset) ja uudet tehtävät (komponenttitapa, kuvaajatehtävä fy5-3:een) vaativat päätöksen; en ehdota niitä tähän kierrokseen. fy5-4:n kaksi liukusäädintä ilman nimiötä leveällä näytöllä (axe): vaatii testausta selaimessa.


**Osa B**


Arvion todennäköiset ongelmat, jotka muuttaisivat vastausta, avainta tai opetettavaa sisältöä (ei korjattu; ehdotus suluissa):

1. 5-24: 9,81 kentän voimakkuutena ja pyörimisen vähennys uudelleen, tulos 606 N (käytä 9,80 tai sano, että 9,81 on kentän likiarvo).
2. 5-19: "Kuu on massaltaan sadasosa Maasta" (noin kahdeksaskymmenesosa; ehdotan korjaamista).
3. 5-20: hylättyä toista juurta ei mainita (yksi virke: luotain on välissä).
4. fy5-5: $g = \gamma M/r^2$ merkitty syventäväksi, vaikka itsearviointi vaatii sen (tee ydinsisällöksi).
5. 6-21 c: "noin 0,2 % … Jupiteriin" (Merkuriuksesta Marsiin 0,2 %, Jupiter mukana alle 0,4 %).
6. fy5-6 kortti "Pyörähdys" = kierros radalla (vaihda: kierros oman akselin ympäri).
7. fy5-7 jaksonajan määritelmästä puuttuu "lyhin aika".
8. 8-13: vastaus 24,4 N/m, venymät kahdella numerolla (24 N/m).
9. 8-21 periaate "Energian säilyessä …" (ehdotan: "Jos kaikki varastoitunut energia muuttuisi nuolen liike-energiaksi").
10. 9-17 a: 7,2 % ohittaa ajanoton epävarmuuden (noin 7 %).
11. FY5-10: lisätäänkö yksi ääriasemasta alkava tehtävä (kosinimalli)? Ehdotan yhtä tason 3 tehtävää fy5-7:ään.


**Osa C**


Kuvat ja tehtävät (ei tehty):
1. fy5-11:n diffraktiokuvan oikea puoli on piirretty raolla 0,7λ ja merkitty "b < λ" (figures.py, myös aria-label ja kalvo). Ehdotus: piirretään raolla noin 0,4λ ja merkitään "b < λ/2".
2. fy5-13:n putkikuvissa siirtymä mainitaan vain aria-labelissa ja nyt tekstissä. Ehdotus: näkyvä merkintä "siirtymä" kuvaan.
3. fy5-10:n Testaa 3 käyttää samaa kuvaajaa kuin tehtävä 10-18. Ehdotus: eri kuvaaja.

Todennäköiset ongelmat, jotka muuttaisivat vastausta, avainta tai opetettavaa (ei korjattu):
- fy5-10 L2-07: prosenttiperustelu (0,1 ms : 4,4 ms) ei puolla kulmakerrointa. Ehdotus: poistetaan se ja pidetään viiveperustelu.
- fy5-10 10-19: "bassoa ei saa pienestä kaiuttimesta, koska aalto on pitkä" ja oven läpäisyn sekoittaminen taipumiseen. Ehdotus: poistetaan virkkeet.
- fy5-11 L2-03: summasäännöllä vastaus olisi 189 m, nyt 190 m. Ehdotus: perustellaan valinta.
- fy5-11 L3 11-22 a: syvyydet kolmella numerolla, vaikka viiveissä on kaksi.
- fy5-11 L1-06: "Köyden vapaasta päästä lähetetään" sekoittuu termiin vapaa pää. Ehdotus: "Köyden toisesta päästä".
- fy5-11 L2-05: nopeus kahdesta mittauksesta eikä sovituksesta.
- fy5-12 L3-02: erotus 4 Hz on yksinumeroinen, vastaus 6,0 cm. Ehdotus: taajuudet 10,0 ja 14,0 Hz.
- fy5-12 L3-05: "matkaero kasvaa tasaisesti" pitäisi olla "kasvaa koko ajan".
- fy5-12 Esimerkki 1: "vahvistavan matkaerot ovat 1,00 m ja 1,50 m" pitäisi olla "lähimmät".
- fy5-12: vastakkaisvaiheisista lähteistä ei ole tehtävää.
- fy5-13 L2-06 b: e = 0,45 cm, vaikka lukematarkkuus on 0,1 cm. Ehdotus: 0,5 cm.
- fy5-13: "vain parittomat ominaistaajuudet" pitäisi olla "perustaajuuden parittomat monikerrat"; "silmukka" on määrittelemättä.


**Osa D**

1. fy5-14: tutkimustehtävän FFT-kuva toistuu tehtävässä 14-10 ja huojuntakuvaaja tehtävässä 14-19, joten vastaus on jo
   nähty. Ehdotus: uusi aineisto (piikit 150 Hz:n välein; 5 huojahdusta sekunnissa). Vaatii uudet kuvat.
2. fy5-15: aloituskuvassa kaaret leviävät vain oikeasta tornista ja yleisö seisoo selin lavaan. Korjataanko kuva?
3. Todennäköiset ongelmat, jotka koskisivat opetettavaa sisältöä tai avainta (ei korjattu):
   - fy5-17 Testaa 2: "yli noin 145°", teoriassa 103°. Väite on tosi, mutta P-aaltojen varjoaluetta ei opeteta.
     Ehdotus: tehtävään "103°".
   - fy5-16: nyrkkisääntö ja tarkka muoto 10^(ΔL/10) antavat eri tuloksen muilla kuin 3 dB:n monikerroilla (28 s ja 29 s);
     Testaa 1 sanoo niiden antavan saman (47,6 ja 48,0 min). Ehdotus: "lähes saman".
   - fy5-16: 16-14:n perustelu "kolme merkitsevää numeroa", vaikka ajat ovat kaksinumeroisia (aika supistuu suhteesta).
     Ehdotus: perustellaan tasoilla ja sanotaan, että aika supistuu.
   - fy5-16: asetuksen mukaan tietoa ja koulutusta annetaan jo, kun alempi toiminta-arvo saavutetaan ("vastaavalle tai
     sen ylittävälle"); teorian virke sanoo "ylittyy". Ehdotus: lisätään "saavutetaan tai" tiedon ja koulutuksen kohtaan.
4. Muutettu suomenkielinen teksti ja kuvien aria-labelit (fy5-15 hero, kuvaaja, kuvaaja-tehtava; figures.py) tarvitsevat
   tavallisen hyväksynnän; jos kuvilla on teacher-figure-hyväksyntä, se on uusittava.


**Osa E**

1. Resonanssi ilmiönä (pakkovärähtely, amplitudin kasvu) määritellään luvussa fy5-13, mutta harjoitukset käyttävät sitä vain resonanssiputkessa ja kielessä, eikä koe kysy sitä nimeltä. Ehdotus: ei lisäystä, koska se ei ole FY5:n keskeisissä sisällöissä.


## Jaettuihin tiedostoihin

- `scripts/round.py` `IMPORT_NAMES`: paketin `zxing-cpp` moduuli on `zxingcpp`; kierros pysähtyy virheellisesti "missing package" (kierretty istunnossa apumoduulilla).


**Osa A**


- `scripts/fbd.py` (tekstivastineet): "kappale on 180 asteen kaltevalla pinnalla" (ylösalainen matkustaja) ja kulmat kuten "188 asteen" ovat ruudunlukijalle kelvottomia; pinta 180 tarvitsee oman ilmauksen ("yläpuolella oleva pinta").


**Osa B**


- `scripts/inquiry.py`: koe, jossa muutetaan kahta suuretta (fy5-7 Koe 3), näyttää "Muutetaan"-kohdassa vain toisen.
- `docs/figures/catalog.json`: fy5-5:n aloituskuvan kuvauksessa on vielä "kesäillan" (`python3 scripts/figcat.py build`, ajaa koordinaattori).
- `docs/AUDIT_PROGRESS.md`: rivit FY5-07 … FY5-12 yllä olevan taulukon mukaan (en muokannut).


**Osa C**


- `assets/pics/fy5/photos.json` ja `scripts/build.py`: laskettujen kuvien nimi ("Computed model picture: …", kaksi kuvaa) tarvitsee kielikohtaisen otsikon.


**Osa D**

Ei tarpeita. (Kortit `kortit/fy5.json` ja `kortit/en/fy5.json`: vain lukujen 14–16 kortit Äänenväri ja Ääniaalto.)


**Osa E**

Ei tarpeita.


## Sama virhe muualla


**Osa A**


- Suuruusluokan raja "noin 3" ilman √10:tä (luettu grep-osumista, ei muutettu): fy5-15 ratkaisu "yli 3", fy5-10 ratkaisu "alle 3" sekä arvion mainitsemat muut kurssit (yhteenveto 22). fi-easy fy5-3 L1-12 tehtävänannossa on jo valmiiksi "yli 3" -ohje (suomessa ja englannissa ei); jätin sen.

**Osa B**


- "kahden pisteen" tai viimeisen mittauspisteen käyttö sovituksena: arvion mukaan myös 10-17 ja 11-13 (toisen tekijän luvut).
- Suuruusluokan raja "alle 3" ilman viittausta: arvion yhteenveto 22 listaa muita lukuja.


**Osa C**


- Näkyvä kenoviiva (`\\\"` JSON-tekstissä): haettiin vain fy5-10…13:sta. Kannattaa hakea koko sisällöstä.
- "pääkorjaus": haettiin fy5-13, fy5-14…17:n lesson.md ja glossary.json; fy5-13:n ulkopuolelta ei löytynyt.


**Osa D**

Puolipisteellä alkavia vastauksen lisäyksiä on englanninkielisissä ratkaisuissa myös muualla näissä luvuissa (fy5-14
L3-05, fy5-17); ne ovat oikeaa englantia eikä niitä muutettu. Muita FY5:n lukuja en käynyt läpi.

**Osa E**

Virheitä ei löytynyt, joten ei siirrettävää.

## Kattavuus


**Osa B**


Laskettu itse: $\gamma M$ -ketjut (6-13, 6-16, 6-18, 6-19, kaukoputki), 7-20, heilurin tarkka neljännesjakso, sovituspisteet, 8-20:n vertailualat. Muu on luettu lähteestä. `lint_lesson.py` (0 virhettä, vanhoja varoituksia), `answers.py`, `lesson-answers.py`, `check_latex.py`, `check_i18n.py`, `check_solutions.py` ja `figures.py --check` (fy5-5, fy5-6) menivät läpi. Selain-, asettelu- ja katselmointiajoja ei tehty (**vaatii testausta**: pidentyneet ratkaisurivit 360 px:ssä). Muutettujen lukujen katselmoinnit ovat vanhentuneet.

**Osa C**


Laskettu: L3-05:n etäisyydet, L2-05:n (fy5-10) poikkeamat, raon puoliamplitudikulmat. Luettu: muut kohdat.
Ajettu: lint_lesson, answers.py ja check_i18n (fy5-10…13), check_latex (12 kansiota), check_solutions; 0 virhettä
(lintin varoitukset ovat ratkaisujen pituusvaroituksia). Vastauksia tai toleransseja ei muutettu.

## Valtuutuksella B 910 tehdyt korjaukset (koordinaattorin pyyntö 2026-12-25)

Korjattu kolmella kielellä, luvut laskettu uudelleen: osa A 1–6, 8, 10; osa B 1–10; osa C kuvat 1–2 ja todennäköisten
ongelmien luettelo (fy5-10…13). Kuvaparit: `fy5/`. Ei tehty (opettajalle): A 7, A 9, B 11, C 3, vastakkaisvaiheisten
lähteiden tehtävä, PED-08. Huomioita:

- B 1 (5-24): 9,81 pidettiin ja sanotaan likiarvoksi, joten luvut eivät muutu.
- B 8 (8-13): vastaus 24 N/m; B 10 (9-17 a): noin 7 %. Toleranssit ennallaan.
- C: fy5-13:n putkikuvan uusi nimiö on "ilman siirtymä" (ehdotus oli "siirtymä").
- fy5-11/diffraktio- ja fy5-13/putket-kuvien teacher-figure-hyväksynnät (`docs/teacher-figures.tsv`) on uusittava.
- `glossary.json`: jaksonajan määritelmästä puuttuu yhä "lyhin" (jaettu tiedosto, ei muutettu).

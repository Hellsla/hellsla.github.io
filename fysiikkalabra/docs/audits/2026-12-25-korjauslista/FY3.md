# FY3: korjauslista ja ulkoinen arvio (työjono 110.3)

PR #2119, haara `claude/korjauslista-fy3`. **Luonnos; mitään ei julkaista ennen opettajan lupaa.** Korjauslistan numero FY3-NN ei ole luvun numero (FY3-11 on lämpölaajeneminen, luku fy3-8).

## Tarkistukset ja mitä ei ole tehty

- Täydet `check_lesson.py`-ajot (lint, ratkaisut, LaTeX, käännökset, rakennus, simulaatiot, inquiry, taitto 360–1280 px): kaikki 16 lukua läpi.
- Riippumaton tiedetarkistus suomenkielisestä muutoserosta (yksi ajo, ei virallinen katselmointi): 3 merkittävää ja 2 pientä havaintoa. Korjattu: fy3-5 mallin männän nopeus, fy3-13 väli −294…−258, koe k3-d Annettu, fy3-11 W_k:n rajaus. Ennallaan: "raja √10 ≈ 3,2" kolmessa ratkaisussa ja "3" muualla (sama raja, vastaukset eivät muutu).
- Viralliset katselmoinnit (science, pedagogy, visual; fi, en, selkosuomi), luvut fy3-6, 9, 12, 13, 15 ja 16 tehtäväsarjoineen: kaikki PASS, `round.py --finish` läpi. Selkosuomen fy3-16:ssa science hylkäsi ensin tiivistelmän virkkeen (ehto ja seuraus vaihtuneet); korjattu ja hyväksytty toisella kierroksella.
- **Katselmoinnit tekemättä** luvuille fy3-1…5, 7, 8, 10, 11 ja 14: ne muuttuvat vielä simulaatiotyössä (jono 111.6, B 1037–1040), ja katselmointi ajetaan sen jälkeen kerran. Myös esimerkkikokeen (draft) ja korttien mahdollinen katselmointi tekemättä.
- Katselmoijien viimeistelyhuomiot (ei estä julkaisua, ei korjattu): fy3-9 `meta.json`-kortissa vanha muoto T = θ + 273,15 K; fy3-12 `inquiry.json` kasvihuoneilmiö ilman rajausta "yksinkertaisen mallin mukaan"; fy3-13 ja fy3-9 taulukkotehtävien otsikko "Kuvaajan lukeminen" → "Taulukon lukeminen", L3-05 c "vain asteen osia" → "enintään noin asteen"; fy3-16 Annettu-riveillä "taulukosta", vaikka arvo on tehtävässä; "faasit" selittämättä tiivistelmässä. Loput raporteissa (`content/<kieli>/FY3/<luku>/…/review/`).

## Koordinoinnissa tehdyt muutokset

| kohta | NYT | UUSI (suomi) |
|---|---|---|
| FY3-11 (P0) ja FY3-12, luku fy3-8 | Kappale laajenee kaikkiin suuntiin samassa suhteessa … | Tasaisesti lämpenevä ja vapaasti laajeneva kappale, jonka aine on samanlaista joka suuntaan, laajenee kaikkiin suuntiin samassa suhteessa …; kiinteällä aineella, joka on samanlaista joka suuntaan, γ ≈ 3α (en ja selkosuomi vastaavasti) |
| kortit (fi, en) | ΔL = α L₀ ΔT | Δl = α l₀ ΔT |
| kortit (fi) | Isokoorinen / Isobaarinen / Isoterminen muutos; Kuumalähde; Kylmälähde | … tilanmuutos; Kuuma lähde; Kylmä lähde |
| kortit (fi, en) | Lämmönjohde luvussa fy3-8 | luvussa fy3-12 |
| kortti Lämpövoimakone (fi) | osan kuumasta systeemistä saadusta energiasta | osan kuumasta lähteestä saadusta energiasta |
| kuva fy3-7 `melting-curve`, alt-teksti (näkyy myös 16-19) | jääpalan lämmityksessä jään lämpötila | jään lämmityksessä lämpötila |
| fy3-14 tehtävä (fi, selko) | Oppilas mittaa | Opiskelija mittaa |

Alla ryhmien raportit. Niiden merkinnät "ei commitia" ja "selaintarkistukset tekemättä" kuvaavat tilannetta ennen koontia; korttitoiveista yllä olevat on tehty.

## Muutokset

### Luvut fy3-1…fy3-4

| kohta | NYT | UUSI (fi sanasta sanaan; en, fi-easy omilla riveillä) | laskettu/luettu |
|---|---|---|---|
| 3-1 tehtävä 1-18, Periaate | "sillä voi laskea myös massan 12 kg, joka on kuvaajan ulkopuolella" | Kun $g$ määritetään kuvaajasta, sillä voi laskea myös $12\,\text{kg}$:n kappaleen painon, vaikka massa on kuvaajan alueen ulkopuolella.<br>en: ...it can also be used to find the weight of the $12\,\text{kg}$ object, although its mass is outside the range of the graph.<br>fi-easy: Kun $g$ on määritetty kuvaajasta, sillä voi laskea myös $12\,\text{kg}$:n kappaleen painon. Tämä massa on kuvaajan alueen ulkopuolella. | luettu |
| 3-2 Kaava (FY3-02) | ei merkkiä | Liikettä vastustavan voiman, kuten kitkan, työ on negatiivinen: $W = -F s$.<br>en: The work of a force that opposes the motion, such as friction, is negative: $W = -F s$.<br>fi-easy: sama kuin fi | luettu |
| 3-2 tehtävä 2-22 c | (25,5 cm ennen pyöristystä) | ($25{,}48\,\text{cm}$ ennen pyöristystä) (en, fi-easy samoin) | laskettu |
| 3-2 tehtävä 2-23 d sijoitus | = 3598 W, = 28 780 J, = 28 690 J | ≈ kaikissa kolmessa (kaikki kielet) | laskettu (28 784 J, 28 694 J) |
| 3-2 Palaa ennusteisiisi | mittauksiisi | Vertaa ennusteitasi simulaation lukemiin ja malliin $W = Fs$. (fi-easy samoin)<br>en: ...with the simulation readings and with the model | luettu |
| 3-2 ennuste (reppu), vain fi | painoista reppua | $98\,\text{N}$ painavaa reppua | luettu |
| 3-3 teorian Pysähdy | −23,15 °C | $\theta = 250 - 273{,}15 = -23{,}15 \approx -23$, eli noin $-23\,{}^\circ\text{C}$. (fi-easy samoin)<br>en: ... $\approx -23$, that is about $-23\,{}^\circ\text{C}$. | laskettu |
| 3-3 tehtävä 3-5, Vastaus (avain 2,0 ennallaan) | 2,0, "kaksi ... kuten lämpötilassa 27 °C" | $2{,}00$. ... Vastauksessa on kolme merkitsevää numeroa, koska kelvinlämpötilat $300\,\text{K}$ ja $600\,\text{K}$ tunnetaan kelvinin tarkkuudella.<br>en: by a factor of $2.00$, three significant figures because the kelvin temperatures ... nearest kelvin.<br>fi-easy: kuten fi | laskettu (1,9995) |
| 3-3 tehtävä 3-10 tarkistus | 77,15 K − 273,15 K = −196 °C | $77{,}15 - 273{,}15 = -196$, eli lämpötila on $-196\,{}^\circ\text{C}$.<br>en: ..., that is, the temperature is $-196\,{}^\circ\text{C}$.<br>fi-easy: kuten fi | laskettu |
| 3-3 päätteet (fi, fi-easy; theory, inquiry, tehtävät) | °C:een, K:sta, K:ssa | °C:seen, K:stä, K:ssä; myös kuvan extrapolation-points kuvausteksti (figures.py + en/fi-easy figures.json -avain): "−150 °C:seen" | luettu |
| 3-4 Kaava p=F/A (FY3-05) | ei rajausta | Jos voima jakautuu pinnalle epätasaisesti, kaava antaa keskimääräisen paineen. (fi-easy sama)<br>en: If the force is unevenly distributed over the surface, the formula gives the average pressure. | luettu |
| 3-4 Kaava ρgh (FY3-06) | ei rajausta | Kaava olettaa, että nesteen tiheys ja $g$ ovat vakiot. (fi-easy sama)<br>en: The formula assumes that the density of the liquid and $g$ are constant. | luettu |
| 3-4 Ydinajatus ja Tiivistelmä (FY3-06) | vain syvyydestä ja tiheydestä | ...vaan ainoastaan syvyydestä, nesteen tiheydestä ja putoamiskiihtyvyydestä $g$. / ...se riippuu syvyydestä, tiheydestä ja putoamiskiihtyvyydestä, ei astian muodosta.<br>en ja fi-easy vastaavasti | luettu |
| 3-4 tehtävät 5-1, 5-4 | paikan pitäjiä | paikanpitäjiä (fi, fi-easy) | luettu |
| 3-4 tehtävä 5-19 | 1,01·10⁵ Pa · 0,010 m² = 1013 N | $F = 101\,325\,\text{Pa}\cdot0{,}010\,\text{m}^2$, eli $F = 1013\,\text{N}$ (kaikki kielet) | laskettu |
| 3-4 tehtävä 5-23 | kokonaispaineen muutos | hydrostaattisen paineen muutos (en: hydrostatic pressure) | laskettu (118/196 200 = 0,060 %) |
| 3-4 tehtävä 5-24 (avain 858 ennallaan) | osan korkeus 5,0 m, A 5,0 m², "syvyydet 15,0 ja 20,0 m" | neljä yhtä korkeaa osaa, $H/4 = 5{,}00\,\text{m}$, $A = 5{,}00\,\text{m}^2$; "koska muurin syvyys $20{,}0\,\text{m}$ on annettu kolmella numerolla ja jako neljään osaan sekä kaistan metrin leveys ovat tarkkoja." (kaikki kielet) | laskettu (858,375 kN) |

### Luvut fy3-5…fy3-8

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| fy3-5 Testaa 5 (inquiry check-3) | Kummallakin kerralla teet ilmaan suunnilleen saman työn. | virke poistettu<br>en: "Both times you do roughly the same amount of work on the air." poistettu<br>fi-easy: virke poistettu | luettu (mallivastaus ja kriteerit eivät nojaa oletukseen) |
| fy3-5 Koe 2, intro (näkyvä) | (ei varausta) | Oikeassa pumpussa mäntä on paljon hitaampi kuin molekyylit, joten siellä nopean ja hitaan työnnön ero syntyy lähinnä siitä, ehtiikö lämpö siirtyä pois.<br>en: In a real pump the piston is much slower than the molecules, so there the difference between a fast and a slow push comes mainly from whether heat has time to leave.<br>fi-easy: Oikeassa pumpussa mäntä on paljon hitaampi kuin molekyylit. Siellä nopean ja hitaan työnnön ero syntyy lähinnä siitä, ehtiikö lämpö siirtyä pois. | luettu |
| fy3-5 johtopäätöksen mallivastaus | ... Koko työ jäi kaasuun, ΔU = W. | lisäksi: Näin suuri työero johtuu siitä, että mallin mäntä liikkuu lähes hiukkasten nopeuksilla; oikeassa pumpussa mäntä on paljon hitaampi.<br>en: The difference in work is this large because the piston of the model moves at nearly the speed of the particles; in a real pump the piston is much slower.<br>fi-easy: Näin suuri työero johtuu siitä, että mallin mäntä liikkuu lähes hiukkasten nopeuksilla. Oikeassa pumpussa mäntä on paljon hitaampi. | luettu |
| fy3-5 teoria, kuvan alt, figures.py, figures.json-avaimet | kappaletta koskettavat | koskettavat toisiaan (vain fi; en ja fi-easy olivat kunnossa) | luettu |
| fy3-5 Kaava (FY3-07) | Sisäenergian muutos on ... summa | Kun systeemin liike- ja potentiaalienergia eivät muutu, sisäenergian muutos on ...<br>en: When the kinetic and potential energy of the system do not change, the change in internal energy is ...<br>fi-easy: Kun systeemin liike- ja potentiaalienergia eivät muutu, sisäenergian muutos on kahden asian summa: ... | luettu |
| fy3-5 6-17 | koska osa lämmenneestä palikasta ja pöydästä siirtää lämpöä ilmaan | koska lämmennyt palikka ja pöytä luovuttavat osan energiasta lämpönä ilmaan (en, fi-easy kunnossa) | luettu |
| fy3-5 6-19 Kysytty | ja miksi ΔU ei muutu | ja miksi sisäenergia ei muutu (ΔU = 0)<br>en: and why the internal energy does not change (ΔU = 0)<br>fi-easy: sama kuin fi | luettu |
| fy3-5 6-20 | köysi; ja laskeutuessaan korkeuden h köysi ... | naru; ja punnuksen laskeutuessa korkeuden h naru ...<br>en: string<br>fi-easy: naru | luettu |
| fy3-5 6-22, 6-23 | Kuvaajan lukeminen (taulukko) | Taulukon lukeminen<br>en: Reading the table<br>fi-easy: Taulukon lukeminen | luettu |
| fy3-5 6-22 tehtävä (fi, fi-easy; tarkistin vaatii muuten Kuvaajan lukeminen) | työ on voiman ja matkan kuvaajan alle jäävä pinta-ala | työ on pinta-ala, joka jää voiman ja matkan koordinaatistossa pisteet yhdistävän murtoviivan alle (en ennallaan) | luettu |
| fy3-6 teoria | Tärkeä syy on, että ... | Rannan hiekka kuumenee vettä nopeammin. Tärkeä syy on, että ...<br>en: Beach sand heats up faster than water. An important reason is ...<br>fi-easy: Rannan hiekka kuumenee nopeammin kuin vesi. Tärkeä syy on tämä: ... | luettu |
| fy3-6 7-15 | 0,0483 K/s | 0,04833 K/s (en 0.04833) | laskettu: 100/(0,50·0,04833) = 4138 |
| fy3-6 7-16, 7-24 | Kuvaajan lukeminen | Taulukon lukeminen (en: Reading the table) | luettu |
| fy3-6 7-24 b (tehtävässä ei ole kuvaajaa) | miksi kuvaaja kaartuu ... sovittaa kuvaajan alkuosaan | Selitä, miksi lämpötilan nousu hidastuu, vaikka teho on vakio, ja perustele, miksi ominaislämpökapasiteetti kannattaa määrittää mittauksen alkuosasta. Samat sanat ratkaisussa (Kysytty, b, Järkevyys: "loppua kohti hidastuva lämpeneminen").<br>en: Explain why the temperature rise slows down ... determined from the beginning of the measurement.<br>fi-easy: sama kuin fi | luettu |
| fy3-6 7-19 | vaakapylväs (virkkeen alussa) | Vaakapylväs (fi) | luettu |
| fy3-6 7-21 (fi, fi-easy) | 300 °C:een | 300 °C:seen | luettu |
| fy3-7 Ydinajatus | ... kuten pakkasella kuivuvassa pyykissä. | ...; päinvastainen muutos, höyrystä suoraan kiinteäksi, on härmistyminen.<br>en: ...; the reverse change, straight from vapour to solid, is deposition.<br>fi-easy: Päinvastainen muutos, höyrystä suoraan kiinteäksi, on härmistyminen. | luettu |
| fy3-7 Tiivistelmä (FY3-09) | Suljetussa astiassa neste ja sen höyry ovat dynaamisessa tasapainossa: | Suljetussa astiassa, johon jää nestettä, neste ja sen höyry päätyvät dynaamiseen tasapainoon:<br>en: In a closed vessel where some liquid remains, the liquid and its vapour reach a dynamic equilibrium:<br>fi-easy: sama kuin fi | luettu |
| fy3-7 Tiivistelmä (FY3-10) | r = Pt/Δm, missä Δm on vaa'an lukeman muutos. | r ≈ Pt/Δm, missä Δm on höyrystynyt massa (vaa'an lukeman pieneneminen); lämpöhäviöt suurentavat tulosta.<br>en: r ≈ Pt/Δm, where Δm is the mass vaporised (the decrease in the balance reading); heat losses make the result too large.<br>fi-easy: r ≈ Pt/Δm. Tässä Δm on höyrystynyt massa eli vaa'an lukeman pieneneminen. Lämpöhäviöt suurentavat tulosta. | luettu |
| fy3-7 inquiry, vihje | 0,30 kg:n vettä höyrystämiseen | 0,30 kg:n vesimäärän höyrystämiseen (fi, fi-easy) | luettu |
| fy3-7 8-10 ratkaisu | s = 333 kJ/kg (MAFY ...) | lisäksi: luvun muissa laskuissa käytetään pyöristettyä taulukkoarvoa 334 kJ/kg, eikä ero vaikuta arvioon (en, fi-easy vastaavasti) | luettu; 333 nojaa answers.py:n MAFY-merkintään |
| suuruusluokka: 7-L1-10 (fy3-6), 8-10 (fy3-7), fy3-8 L2-11 (ratkaisut) | Kerroin X on alle/yli 3 | Kerroin X on alle/yli rajan √10 ≈ 3,2 (luku *Fysiikka tieteenä ja maailmankaikkeuden mittasuhteet*) (en: *Physics as a science and the scales of the universe*) | laskettu 1,8 / 6,7 / 4,8 |
| fy3-8 10-15 | α ≈ 22,9, kolme numeroa; avain 22.9 | α ≈ 23·10⁻⁶ 1/K (laskettu 22,9), kaksi numeroa, koska 60 K on kokonaisasteiden erotus; avain 23 (toleranssi 3 % hyväksyy myös 22,9). fi, en, fi-easy | laskettu 22,92 |
| fy3-8 10-25, answers.py-kommentti | 0,283 mm² | 0,2827 mm² | laskettu 75,91; 77,82; 12,95 |

### Luvut fy3-9…fy3-12

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| 11-16 (fy3-9-L2-07) | suora kulkee alle 0,04 kPa:n päässä | fi/selko: kulkee noin $0{,}04\,\text{kPa}$:n päässä; en: passes about $0.04\,\text{kPa}$ from | laskettu (PNS: 0,3625θ+100,14; jäännökset päissä −0,04) |
| 11-7 (L1-07) | $0{,}6312\,\textsf{l}$ (2 kohtaa) | $0{,}6313$; answers.py:n kommentti | laskettu 0,63125 |
| 11-18 (L2-09) | $T_2 = 100 + 273{,}15\,\text{K}$ | $T_2 = (100 + 273{,}15)\,\text{K}$ (kaikki 3) | luettu |
| 11-24 (L3-05) Kysytty | c) paineen kasvu pintaan verrattuna | c) paineiden suhde, tilavuuksien suhde ja niiden vertailu; en: c) the ratio of the pressures and the ratio of the volumes, and how they compare | luettu |
| 11-20 (L3-01) | Joka kymmenes vesimetri lisää noin ilmanpaineen verran | Jokainen kymmenen metrin vesikerros lisää painetta noin ilmanpaineen verran (fi, selko; en oli jo oikein) | luettu |
| 12-23 (fy3-10-L3-04) | 12,29 − 5,318 = 6,968 | $12{,}2868 - 5{,}3183 = 6{,}9685\,\text{mol}$ (a, b, c samat luvut) | laskettu, massa 27,87 g |
| 12-9 (L1-09) | 12,52 mol → 3,047·10⁶ | 12,516 mol → 3,047·10⁶ | laskettu |
| 12-24 (L3-05) | n = 105,4 mol | 105,45 mol | laskettu (7,379 ja 15,69 m³) |
| fy3-10 kuumailmapallon mallivastaus (inquiry) | kuin syrjäyttämä ulkoilma | kuin sen syrjäyttämä ulkoilma (fi, selko) | luettu |
| fy3-10 tiivistelmä (FY3-14) | Samassa paineessa, lämpötilassa ja tilavuudessa on aina yhtä monta moolia... | Ideaalikaasumallissa samassa paineessa, lämpötilassa ja tilavuudessa on yhtä monta moolia kaasua, kaasun laadusta riippumatta; en: In the ideal gas model, at the same...; selko vastaava | luettu |
| fy3-11 1. pääsäännön selitys (FY3-15, yv. 18) | ...kun kaasu laajenee ja tekee työn pΔV, siihen tehty työ on W = −pΔV... | Pääsäännössä $W$ on siis kaasuun tehty työ. Kaasun tekemälle työlle käytetään merkintää $W_\text{k} = p\,\Delta V$: kun kaasu laajenee, siihen tehty työ on $W = -W_\text{k}$, joten $\Delta U = Q - W_\text{k} = Q - p\,\Delta V$. en: $W_\text{g}$; selko: sama lyhyin virkkein | luettu |
| fy3-11 tiivistelmä | tekee työn $W = p\Delta V$ ... | tekee työn $W_\text{k}$ ... laajenevalle kaasulle $W = -W_\text{k}$ ja $\Delta U = Q - p\,\Delta V$ (en $W_\text{g}$) | luettu |
| 13-12 (L2-03) ratkaisu | tekee työn pΔV, W = −pΔV | tekee työn $W_\text{k}=p\,\Delta V$, $W = -W_\text{k} = -p\,\Delta V$ | laskettu 500 J |
| 13-24 (L3-05) tehtävä + ratkaisu | ilman työ $W$; ΔU = Q − W; Kuvaajan lukeminen | $W_\text{k}$; $\Delta U = Q + W = Q - W_\text{k}$; **Taulukon lukeminen** (en Reading the table); c) "siinä $W$ on koko kierroksen nettotyö, $W = Q_1 - Q_2$" | laskettu 1040 J, 300 J, 740 J, 29 % |
| 13-14 (L2-05) | Kuormilla $60{,}0\,\text{kW}$ | Kuormalla $60{,}0\,\text{kW}$ (vain fi; muut olivat oikein) | luettu |
| fy3-11 inquiry, kaupunkivertailu | kuten Esimerkissä. | kuten Esimerkissä 1. / as in Worked example 1. | luettu |
| fy3-11 lämpöpumpun selitys | ε lämpökerroin | ε lämpökerroin eli suorituskyky (fi, selko; en käyttää jo yhtä nimeä) | luettu |
| 15-19 (fy3-12-L3-01) | taulukosta c = 4190 | c = 4190 | luettu |
| 15-22 (L3-04) | koska albedo $a$ heijastuu | koska osuus $a$ heijastuu; en: because the share $a$ is reflected | luettu |
| fy3-12 teoria (FY3-16) | Ilman kasvihuoneilmiötä tasapaino asettuisi noin −18 °C:n keskilämpötilaan. | Ilman kasvihuoneilmiötä yksinkertainen säteilytasapainomalli antaa Maan efektiiviseksi säteilylämpötilaksi noin $-18\,{}^\circ\text{C}$; maanpinnan mitattu keskilämpötila on noin $+15\,{}^\circ\text{C}$. (en, selko vastaavat) | luettu, sama termi kuin FY2-8 |
| fy3-12 tiivistelmä | nostaa maanpinnan tasapainolämpötilan −18 → +15 °C | ...joten maanpinnan keskilämpötila on noin $+15\,{}^\circ\text{C}$ eikä yksinkertaisen mallin efektiivinen säteilylämpötila, noin $-18\,{}^\circ\text{C}$. | luettu |
| fy3-12 Ennusta-kysymys | Ilman kasvihuoneilmiötä maanpinnan keskilämpötila olisi noin −18 °C | Yksinkertaisen mallin mukaan maanpinnan keskilämpötila olisi ilman kasvihuoneilmiötä noin $-18\,{}^\circ\text{C}$... | luettu |

### Luvut fy3-13…fy3-16

| kohta | NYT | UUSI (suomi; en; fi-easy) | laskettu/luettu |
|---|---|---|---|
| 13 ratk. L3-04 (4-23) Vastaus | "10,7 °C; kolme merkitsevää numeroa …", θA = −272 ± 30 | "Sarjan B epävarmuus on $11\,°C$ (tarkemmin $10{,}73$), sillä epävarmuus ilmoitetaan kahdella merkitsevällä numerolla. Sarjan A epävarmuus on noin $30\,°C$. Tulokset ovat θA = −270 ± 30 °C ja θB = −269 ± 11 °C."<br>en: "The uncertainty of series B is 11 °C (more precisely 10.73 °C), since an uncertainty is given with two significant figures. … −270 ± 30 °C, −269 ± 11 °C."<br>selko: "Sarjan B epävarmuus on 11 °C (tarkemmin 10,73 °C). Epävarmuus ilmoitetaan kahdella merkitsevällä numerolla. …" | laskettu |
| 13 L3-04 ennen vastausta (uusi kappale) | puuttui | "Tulokseksi ilmoitetaan parhaan suoran antama arvo. Kahden pisteen paras suora kulkee mitattujen paineiden kautta: sarjassa A θ0 = 25 °C − 108,0 kPa/(22,0 kPa/60 °C) = −269,5 °C ja sarjassa B … 73,5 kPa/200 °C = −268,9 °C."<br>en: "The reported value is the one given by the best-fit line. …"<br>selko: sama sisältö lyhyinä virkkeinä | laskettu (answers.py: assert) |
| 13 L3-04 Järkevyys | "Sarjojen välien keskikohdat −272 ja −269 …" | "Parhaiden suorien arvot $-269{,}5$ ja $-268{,}9\,°C$ ovat lähellä toisiaan ja lähellä arvoa $-273{,}15\,°C$."<br>en: "The values of the best-fit lines … are close to each other and close to the value −273.15 °C."<br>selko: "… Ne ovat lähellä myös arvoa −273,15 °C." | laskettu |
| 13 inquiry, monivalinta (vaiheet 1 ja 3) | −294 … −258; joko −294 tai −258 | −295 °C … −259 °C; joko −295 tai −259 (kaikki 3 kieltä) | laskettu (−294,81; −258,66) |
| 13 sama, väärän vaihtoehdon palaute | "Paras arvio on sen keskellä, …" | "Paras arvio on parhaan suoran antama arvo, ja kaikki välin arvot sopivat mittauksiin."<br>en: "The best estimate is the value given by the best-fit line, …"<br>selko: "Paras arvio on parhaan suoran antama arvo. …" | luettu |
| 13 ratk. L1-07 (4-7) | "T = θ + 273,15"; "77,4 K − 273,15 K = −195,75 °C" | "T/K = θ/°C + 273,15"; "77,4 − 273,15 = −195,75, eli θ = −195,75 °C ≈ −195,8 °C" (3 kieltä) | laskettu |
| 13 ratk. L2-10 (4-19) | θ = T − 273,15 K | θ/°C = T/K − 273,15 (3 kieltä) | laskettu |
| 13 teoria, Kaava (FY3-17) | – | "Tämä sopii, kun parhaan suoran arvo on lähellä välin keskikohtaa; muuten käytä epävarmuutena suurempaa poikkeamaa siitä."<br>en: "This fits when the value of the best-fit line is close to the middle of the interval; otherwise use the larger deviation from it as the uncertainty."<br>selko: "Tämä sopii, kun … keskikohtaa. Muuten käytä epävarmuutena suurempaa poikkeamaa siitä." | luettu |
| 14 ratk. L2-01 (9-10) Järkevyys | "sulaminen vie lähes puolet veden luovuttamasta lämmöstä" | "sulaminen vie noin $85\,\%$ veden luovuttamasta lämmöstä."<br>en: "melting takes about 85 % of the heat given out by the water."<br>selko: "Sulaminen vie siis noin 85 % …" | laskettu (20,04/23,55) |
| 15 ratk. L1-05 (14-5) | "kaikki tehot on annettu megawatin tarkkuudella" | "koska sähköteho on annettu 0,1 MW:n ja muut tehot megawatin tarkkuudella …"<br>en: "because the electric power is given to 0.1 MW and the others to the nearest megawatt, …"<br>selko: "Sähköteho on annettu 0,1 MW:n ja muut tehot megawatin tarkkuudella." | luettu |
| 15 ratk. L3-05 (14-24) | "Kuvaajan lukeminen:" | "Taulukon lukeminen:"; en "Reading the table:"; selko sama kuin fi | luettu |
| 15 ratk. L2-07 (14-16) | "polttoaineteholle" | "polttoainetehosta" (vain fi; muut kunnossa) | luettu |
| 15 ratk. L2-04 (14-13) | "Lauhdevoimalaitos tarvitsee … ne rakennetaan" | "Lauhdevoimalaitokset tarvitsevat suuren määrän jäähdytysvettä, ja siksi ne rakennetaan merenrannalle tai joen varteen."<br>en: "Condensing power plants need a large amount of cooling water, and that is why they are built …"<br>selko: "Lauhdevoimalaitokset tarvitsevat …" | luettu |
| 15 tiivistelmä (FY3-19) | "se on pienempi kuin heikoimman vaiheen" | "joten se on enintään heikoimman vaiheen hyötysuhde (todellisessa laitoksessa sitä pienempi)."<br>en: "so it is at most that of the weakest step (in a real plant, smaller)."<br>selko: "Se on enintään heikoimman vaiheen hyötysuhde. Todellisessa laitoksessa se on sitä pienempi." | luettu |
| 16 exit-ticket (Testaa 1) | "Q = rm, joka on noin 2260 kJ/kg" | "Q = rm, missä r ≈ 2260 kJ/kg"; en "where r ≈ …"; selko sama kuin fi | luettu |
| 16 ratk. L2-07 (16-16) | "Virheellisen ja oikean tuloksen suhde"; "Oppilas" | "Oikean ja virheellisen tuloksen suhde"; "Opiskelija" (tehtävä ja ratkaisu, fi ja selko; en kunnossa) | laskettu (11,5) |
| 16 ratk. L3-01 (16-20) | "Kivien lasku on pieni verrattuna niiden 300 °C:n lämpötilaan, koska …" | "Lasku on pieni, koska kiviä on paljon."<br>en: "The drop is small because there are a lot of stones."<br>selko: sama kuin fi | luettu |
| 16 ratk. L3-04 (16-23) | "puun energiasisältö 1866 · 15 · 0,70" | "puusta hyödyksi saatu energia"; en "useful energy obtained from the wood" | laskettu (19,6 GJ) |
| 16 Esimerkki 1 | "≈ 6285" | "= 6285" (3 kieltä) | laskettu |
| 16 pohjatieto | "Lämpömäärä lämmittäessä on" | "Lämmittämiseen tarvittava lämpömäärä on" (fi, selko; en kunnossa) | luettu |
| 16 tiivistelmä (FY3-20) | "Olomuodon muutoksen aikana lämpötila pysyy vakiona." | "Puhtaalla aineella lämpötila pysyy olomuodon muutoksen aikana vakiona, kun paine on vakio ja faasit ovat tasapainossa."<br>en: "During a change of state of a pure substance the temperature stays constant, when the pressure is constant and the phases are in equilibrium."<br>selko: "Puhtaan aineen lämpötila pysyy olomuodon muutoksen aikana vakiona. Silloin paine on vakio ja olomuodot ovat tasapainossa." | luettu |
| 16 kalvot (fi, en) | "Olomuodon muutoksen aikana lämpötila ei muutu." | "Puhtaan aineen olomuodon muutoksen aikana lämpötila ei muutu (vakiopaine)."; en vastaavasti | luettu |

### Esimerkkikoe ja Sovella

Vain `content/{fi,en,fi-easy}/FY3/koe/` (solutions.md ja tasks.json). Sovella, answers.py, figures.py ja yksikään vastaus tai toleranssi eivät muuttuneet.

| kohta | NYT | UUSI | laskettu/luettu |
|---|---|---|---|
| k1-h ratkaisu (FY3-11) | Lämmetessä levyn kaikki mitat kasvavat samassa suhteessa, … | fi: Tasaisesti lämpenevän ja vapaasti laajenevan, joka suuntaan samanlaisesta aineesta tehdyn levyn kaikki mitat kasvavat samassa suhteessa, …<br>en: When a plate that heats evenly, is free to expand and is made of a material that is the same in every direction warms, all its dimensions grow in the same proportion, …<br>selko: Levy lämpenee tasaisesti, se saa laajeta vapaasti, ja sen aine on samanlaista joka suuntaan. Silloin kaikki levyn mitat kasvavat samassa suhteessa. | luettu, sama rajaus kuin fy3-8 |
| k3-d rastin tarkennus (FY3-15) | $\Delta U = Q - W$, kun $W$ on ilman tekemä työ. | fi: $\Delta U = Q + W$, missä $W$ on ilmaan tehty työ. Ilma tekee työn, joten $W = -p\,\Delta V$.<br>en: $\Delta U = Q + W$, where $W$ is the work done on the air. The air does work, so $W = -p\,\Delta V$.<br>selko: $\Delta U = Q + W$. Tässä $W$ on ilmaan tehty työ. Ilma tekee työtä, joten $W = -p\,\Delta V$. | laskettu |
| k3-d ratkaisu, Kaava ja Sijoitus | $\Delta U = Q - W$ …; $93\,\text{J} - 26{,}7\,\text{J}$ | fi: $\Delta U = Q + W$, missä $W$ on ilmaan tehty työ. Ilma tekee c-kohdan työn, joten ilmaan tehty työ on $W = -26{,}7\,\text{J}$. / $\Delta U = 93\,\text{J} + (-26{,}7\,\text{J}) \approx 66\,\text{J}$<br>en: … where $W$ is the work done on the air. The air does the work of part c, so the work done on the air is $W = -26.7\,\text{J}$.<br>selko: $\Delta U = Q + W$. Tässä $W$ on ilmaan tehty työ. Ilma tekee c-kohdan työn, joten ilmaan tehty työ on $W = -26{,}7\,\text{J}$. | laskettu (66,3 J) |
| k3 Yleisiä virheitä | Kohdassa d työ lisätään lämpöön, vaikka ilma tekee työn ympäristöön. | fi ja selko: Kohdassa d ilman tekemä työ lisätään lämpöön, vaikka ilmaan tehty työ on negatiivinen.<br>en: In part d the work done by the air is added to the heat, although the work done on the air is negative. | luettu |
| k6-a Periaate (FY3-20) | Olomuodon muutoksen aikana aineen saama energia … | fi ja selko: Kun puhtaan aineen olomuoto muuttuu vakiopaineessa, aineen saama energia muuttaa olomuotoa eikä nosta lämpötilaa.<br>en: When a pure substance changes state at constant pressure, the energy it receives changes the state and does not raise the temperature. | luettu |
| k6-a mallivastaus (FY3-04) | Lämpötila, joka kuvaa hiukkasten keskimääräistä liike-energiaa, ei muutu. | fi ja selko: Hiukkasten keskimääräinen liike-energia ja siksi lämpötila eivät muutu.<br>en: The mean kinetic energy of the particles, and therefore the temperature, does not change. | luettu, sama kuin rasti |
| k4-d sijoitukset (YO-02) | $2{,}09 \cdot 0{,}50 \cdot 8{,}0\,\text{kJ}$ jne. ilman yksiköitä | kaikissa kolmessa kielessä $Q_1$, $Q_2$ ja $Q_3$ yksiköineen; tulokset 8, 167 ja 78 kJ ennallaan | laskettu |
| k7-a sijoitus (YO-02) | $0{,}40 \cdot 140\,\tfrac{\text{W}}{\text{K}}$ | $0{,}40\,\tfrac{\text{W}}{\text{m}^2 \cdot \text{K}} \cdot 140\,\text{m}^2 = 56\,\tfrac{\text{W}}{\text{K}}$ (samoin yläpohja ja ikkunat; fi, en, selko) | laskettu |

## Arvion havainnot

### Luvut fy3-1…fy3-4

| luku | kohta | tulos | perustelu | |
|---|---|---|---|---|
| 3-1 | 1-18 Periaate | korjattu | massa on annettu, lasketaan paino | luettu |
| 3-2 | 2-22 c | korjattu | 25,48 cm | laskettu |
| 3-2 | 2-23 d | korjattu | ≈ | laskettu |
| 3-2 | "mittauksiisi" | korjattu | vain simulaation lukemia | luettu |
| 3-2 | "painoista" | korjattu | kielivirhe; vain yksi esiintymä lähteessä (ennuste), ei Palaa-kohdassa | luettu |
| 3-3 | 3-10 K − K | korjattu | lukuarvoilla | laskettu |
| 3-3 | 250 K | korjattu | sivun oma sääntö | laskettu |
| 3-3 | 3-5 / 3-14 | korjattu | 3-5 kelvinarvojen mukaan | laskettu |
| 3-3 | K:sta | korjattu | myös K:ssa | luettu |
| 3-3 | °C:een | korjattu | | luettu |
| 3-4 | kaavalaatikon otsikko | ei pidä paikkaansa (ei muutosta) | "hydrostaattinen paine" on MAFYn nimi (kaavanimet.tsv, opettajan sääntö) ja ero kirjan käyttöön selitetään heti perässä | luettu |
| 3-4 | 5-19 | korjattu | | laskettu |
| 3-4 | Koe 1 vs 5-24 | korjattu | 5-24:n korkeus on 20,0 m / 4 (ei vähennyslasku); Koe 1 ennallaan | laskettu |
| 3-4 | 5-23 | korjattu | | laskettu |
| 3-4 | paikan pitäjiä | korjattu | | luettu |

### Luvut fy3-5…fy3-8

| luku | tehtävä tai kohta | tulos | perustelu | laskettu/luettu |
|---|---|---|---|---|
| fy3-5 | Koe 2 / 6-22 / Testaa 5 (yhteenveto 7) | korjattu | saman työn oletus pois, pumpun varaus näkyviin; 6-22 (sama loppuasento, adiabaattinen > isoterminen) on fysikaalisesti oikein | luettu |
| fy3-5 | "koskettavat" | korjattu | | luettu |
| fy3-5 | 6-19 Kysytty | korjattu | | luettu |
| fy3-5 | 6-17 virke | korjattu | | luettu |
| fy3-5 | 6-20 naru/köysi | korjattu | | luettu |
| fy3-5 | 6-22, 6-23 otsikko | korjattu | | luettu |
| fy3-6 | 7-15 sijoitus (kurssin havainto 7) | korjattu | 4141 -> 4138 | laskettu |
| fy3-6 | 7-19 iso alkukirjain | korjattu | | luettu |
| fy3-6 | 7-21 :een | korjattu | | luettu |
| fy3-6 | "Tärkeä syy" | korjattu | | luettu |
| fy3-6 | 7-15, 7-16, 7-24 otsikko | korjattu 7-16 ja 7-24; 7-15 ei muutosta | 7-15: opiskelija piirtää suoran, ja vaihe lukee sen | luettu |
| fy3-6 | käsiteluettelo (Sekoituskoe, Lämmitysteho) | odottaa opettajaa | korttimuutos (kortit/), ks. Kortit | luettu |
| fy3-7 | 334 vs 333 (8-5, 8-10) | korjattu | 8-10 pyytää MAFY-haun, joten ero selitetään eikä lukua vaihdeta | luettu |
| fy3-7 | käsiteluettelo (liite A 17) | osin korjattu, loput odottavat | härmistyminen lisätty teoriaan; kriittinen piste ja haihtuminen/kiehuminen olisivat uutta sisältöä | luettu |
| fy3-7 | "0,30 kg:n vettä" (liite A 21) | korjattu | | luettu |
| fy3-8 | 10-25 | korjattu | | laskettu |
| fy3-8 | 10-15 (kurssin havainto 6) | korjattu | | laskettu |
| fy3-8 | käsitekortin iso L | ei aihetta muutokseen (jo kunnossa) | kortit/fy3.json: \Delta l (commit 6999e0ca3) | luettu |
| fy3-8 | Lämmönjohde käsitteissä | ei aihetta muutokseen (jo kunnossa) | kortti on nyt fy3-12:ssa | luettu |

### Luvut fy3-9…fy3-12

| luku | kohta | tulos | perustelu | laskettu/luettu |
|---|---|---|---|---|
| fy3-9 | 11-16 | korjattu | päätepisteet tasan 0,04 kPa | laskettu |
| fy3-9 | 11-7 | korjattu | 0,63125 → 0,6313 | laskettu |
| fy3-9 | 11-18 sulkeet | korjattu | | luettu |
| fy3-9 | 11-24 Kysytty | korjattu | | luettu |
| fy3-9 | 11-20 vesimetri | korjattu | | luettu |
| fy3-9 | käsiteluettelo (Isoterminen ×2) | odottaa koordinaattoria | tulee korteista (kortit/fy3.json) | luettu |
| fy3-10 | 12-23 | korjattu | | laskettu |
| fy3-10 | 12-9 | korjattu | 12,52 mol antaisi 3,048 | laskettu |
| fy3-10 | 12-24 | korjattu | | laskettu |
| fy3-10 | "kuin syrjäyttämä" | korjattu | on inquiry.jsonin mallivastauksessa | luettu |
| fy3-11 | Lämpöpumpun suorituskyky | korjattu osin (odottaa opettajaa) | laatikon nimi on MAFY:n (talon sääntö), säilytetty; nimet yhdistetty tekstissä | luettu |
| fy3-11 | Kuumalähde/Kylmälähde | odottaa koordinaattoria | vain korteissa | luettu |
| fy3-11 | Kuormilla | korjattu | | luettu |
| fy3-11 | Esimerkin numero | korjattu | | luettu |
| fy3-11 | 13-24 otsikko (ja yv. 18: ΔU = Q − W) | korjattu | | laskettu |
| fy3-12 | 15-22 | korjattu | | luettu |
| fy3-12 | 15-19 | korjattu | | luettu |

### Luvut fy3-13…fy3-16

| luku | tehtävä tai kohta | tulos | perustelu | laskettu/luettu |
|---|---|---|---|---|
| 13 | 4-23 keskikohta vs. paras suora | korjattu | paras suora A −269,5, ei −272 | laskettu |
| 13 | 4-23/4-20 pyöristys ristiriidassa | korjattu (4-23 → 11; vastausavain 10,7 ennallaan, 11 hyväksytään) | toleranssi 3 % ja näytetyn arvon puoliyksikkö | laskettu |
| 13 | Esimerkki 1 / Testaa 2 väli | korjattu monivalinnassa; teorian Järkevyys ja kalvon "−294…−258" ennallaan | ne tarkoittavat tulosta ± epävarmuus ja ovat oikein | laskettu |
| 13 | 4-7, 4-19 yksiköt | korjattu | | luettu |
| 14 | 9-22 näytetty 331 | odottaa jaettua korjausta | data, avain 335 ja ratkaisu oikein; vastauslaatikko poimii a-kohdan luvun | laskettu (331,0; 372,9; 335,1) |
| 14 | 9-10 "lähes puolet" | korjattu | 85 % | laskettu |
| 15 | 14-5, 14-24, 14-16, 14-13 | korjattu | taulukko yllä | luettu |
| 16 | Testaa 1, 16-16 suhde, 16-20, 16-23, Esim. 1, pohjatieto, "Oppilas" | korjattu | taulukko yllä | laskettu/luettu |
| 16 | 16-19 kuvan alt "jääpalan lämmityksessä" | odottaa: kuva kuuluu lukuun fy3-7 | fy3-16-L2-10 käyttää kuvaa fy3-7/melting-curve | luettu |

### Esimerkkikoe ja Sovella

FY3.md:n "Koe 1/Koe 2" -kohdat ovat lukujen kokeita, eivät esimerkkikoetta. Esimerkkikokeelle ja Sovellalle ei löytynyt varmoja virheitä (haettu tekstihaulla).

## Korjauslistan rivit; YO, KOE, LOPS, QA

### Luvut fy3-1…fy3-4

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY3-01 | jo kunnossa | fy3-1 lesson.md: "kun jousta ei venytetä liikaa" (myös kalvot) | luettu |
| FY3-02 | korjattu | fy3-2 lesson.md ×3; pinta-ala vain liikkeen suuntaiselle voimalle, merkki lisätty | lint, i18n, latex |
| FY3-03 | jo kunnossa | P=Fv:n ehto (liikkeen suuntainen voima, tasainen liike) on teoriassa | luettu |
| FY3-04 | jo kunnossa | fy3-3 "Mallin rajat" rajaa harvan kaasun etenemisliikkeen energiaan | luettu |
| FY3-05 | korjattu | fy3-4 lesson.md ×3 | lint, i18n, latex |
| FY3-06 | korjattu | fy3-4 lesson.md ×3 | lint, i18n, latex |

### Luvut fy3-5…fy3-8

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY3-07 | korjattu | fy3-5/lesson.md (3 kieltä); kalvoilla rajaus oli jo | lint, i18n |
| FY3-08 | jo kunnossa | fy3-6: "olomuoto ei muutu" on Ydinajatuksessa, Kaavassa, Tiivistelmässä ja kalvoissa; yksikään tehtävä ei vaadi muuttuvaa c:tä | luettu |
| FY3-09 | korjattu | fy3-7/lesson.md tiivistelmä; teoriassa "nestettä ja höyryä on edelleen" oli jo | lint, i18n |
| FY3-10 | korjattu | fy3-7/lesson.md tiivistelmä; esimerkki ja Järkevyys käsittelivät häviöt jo | lint, i18n |
| FY3-11, -12 | jo tehty | commit 628dc2786 | - |

### Luvut fy3-9…fy3-12

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY3-13 | jo kunnossa | fy3-9/lesson.md: teoria sanoo vakiomäärän, vakiolämpötilan ja "tavallisissa paineissa ja lämpötiloissa" | luettu |
| FY3-14 | korjattu | fy3-10/lesson.md tiivistelmä (3 kieltä); teoriassa rajaus oli jo | lint, i18n |
| FY3-15 | korjattu | fy3-11 lesson.md, exercises.json, solutions.md; ΔU = Q + W säilyy | lint, check_solutions, i18n |
| FY3-16 | korjattu | fy3-12 lesson.md, inquiry.json; FY2-8:aa ei muutettu | lint, i18n |

### Luvut fy3-13…fy3-16

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| FY3-17 | korjattu | fy3-13 lesson.md (3 kieltä), yksi virke | lint, check_latex, check_i18n |
| FY3-18 | jo kunnossa | fy3-14 teoria: neljä tapausta rajoineen, kaavio "states"; tiivistelmässä normaalipaine ja rajatapaus | luettu, ei muutosta |
| FY3-19 | korjattu | fy3-15 tiivistelmä; muut kohdat jo rajattu ("kun jokainen < 1") | samat |
| FY3-20 | korjattu | fy3-16 tiivistelmä ja kalvo | samat |

### Esimerkkikoe ja Sovella

| tunnus | tila | tiedostot ja perustelu | testi |
|---|---|---|---|
| KOE-01 | jo kunnossa (huomio alla) | Kaikki curriculumin keskeiset sisällöt ja teemat näkyvät: voima k1a; työ k1b, k3c; systeemi ja sisäenergia k1e, k3d; paine ja hydrostaattinen k1d, k5cd; lämpeneminen ja olomuodot k1f, k1g, k4, k6; laajeneminen k1h, k5ab; kaasut k1i, k2, k3; lämmön siirtyminen ja ilmasto k1c, k1j, k7; energiantuotanto k7. Kylläinen höyry, kosteus, kastepiste ja kiertoprosessi (B 321) eivät ole kokeessa. | luettu |
| KOE-02 | jo kunnossa | Kaikki kokeen ja Sovellan laskut ratkaistu omalla koodilla; tulokset vastaavat tasks.jsonia ja ratkaisuja | practice.py check |
| KOE-03 | jo kunnossa | Tehtävät yhteensä 120 p: k1 20, k2–k5 15, k6–k7 20. Valinta 1 + 2/4 + 1/2 = 70 p = max_points. Sovella 3 × 15 = 45 p. Rastien summat tarkistaa practice.py. | practice.py check, test_practice.py |
| KOE-04 | jo kunnossa | "Hyväksytään myös" -kohdat ja interpolointi- ja kuvaajarajat ovat olemassa | luettu |
| KOE-05 | jo kunnossa | Viisi kuvaa renderöity (Chrome + KaTeX) ja verrattu tehtävään ja ratkaisuun; yksiköt oikein | katsottu |
| KOE-06 | jo kunnossa | Lähtötiedot annettu. k1-g:n vakiomassa ja häviöttömyys ovat "noin"-tason oletuksia. | luettu |
| KOE-07 | jo kunnossa | 70 p / 120 min, ei väitettä YTL:n pisteytyksestä. Työmäärää ei testattu opiskelijoilla. | luettu |
| KOE-08 | jo kunnossa | Selitykset (k2c, k5b, k6a/e, k7c), mittausaineistot (k2, k6), epävarmuus (k4c) | luettu |
| KOE-09 | jo kunnossa | intro: sama virhe vähentää pisteitä vain kerran | luettu |
| KOE-10 | jo kunnossa | Jokaisella tehtävällä on links-kentät lukuihin | luettu |
| YO-01 | jo kunnossa | Ratkaisut johtavat symbolisen muodon ennen sijoitusta (k3c laskee F:n välivaiheena) | luettu |
| YO-02 | korjattu | k4-d ja k7-a, ks. yllä | check_latex, taitto 360 px |
| YO-03 | jo kunnossa | Opiskelija piirtää itse: k2a, k6b, s1a | luettu |
| YO-04 | jo kunnossa | k2b/c, k6c, s1b/d: malli perustellaan ja kulmakerroin tulkitaan | luettu |
| YO-05 | ei aihetta muutokseen | FY3:n rajaus: voima vain vuorovaikutuksen mittana, ei voimakuvioita | curriculum scope_notes |
| YO-06 | jo kunnossa | Johtopäätökset perustellaan laeilla ja aineistolla (k5d, k7d/e, s3d) | luettu |
| YO-07 | jo kunnossa | k2d, k4c, k6e, s1e | luettu |
| YO-08 | jo kunnossa | s2d, s3c, k7e | luettu |
| YO-09 | jo kunnossa | k3 (mekaniikka + kaasu), k5 (hydrostatiikka + laajeneminen), k7 | luettu |
| YO-10 | jo kunnossa | k6e, k7c/e, s1e, s3d | luettu |
| LOPS-03 | vaatii päätöksen | Taulukko alla. Mallit ja aineistot on katettu; omakätistä mittausta ei vaadi mikään tarkastettu tehtävä. | haku ja luku |
| QA-03 | jo kunnossa (koe, Sovella) | Kattavuus kohdassa 5 | omat laskut |
| QA-04 | jo kunnossa | Kokeessa ja Sovellassa vain omia SVG-kuvia. Päästökertoimien lähde (IPCC 2006) on mainittu; muita lähteitä tai käyttöoikeuksia ei tarkistettu verkosta. | katsottu |
| QA-05 | jo kunnossa (koe, Sovella) | Kokeessa ja FY3:n Sovellassa ei ole numeerisia vastauskenttiä (long_check vain FY9-yksiköissä). Toleranssit hyväksyvät pyöristetyn vastauksen; k1-kohdat ovat monivalintoja. Rutiinien kenttien rajoja en testannut tehtäväkohtaisesti. | laskettu; test_rutiini.py läpäisi |
| FY3-01…20 | koe/Sovella: korjattu 04, 11, 15, 20; muut jo kunnossa tai ei esiinny | 16 (−18/+15), 10, 18, 19 ja 01 eivät esiinny näillä sivuilla | luettu |

### LOPS-03: FY3:n tavoite, luku ja tehtävä
(L2-07 = luvun harjoitustaso 2, tehtävä 7.)

| tavoite / koe | missä harjoitellaan |
|---|---|
| Termodynaamisen tilan ja olomuodon muutosten tutkiminen | *Termodynaaminen systeemi…* (fy3-3) L2-03, L2-07, L3-04; *Olomuodon muutokset* (fy3-7) L2-05, L3-03; *Lämpötasapaino olomuodon muuttuessa* (fy3-14) L2-07, L3-04; koe k6 |
| Absoluuttisen nollapisteen määrittäminen | *Absoluuttisen nollapisteen määrittäminen* (fy3-13) L2-05…L2-10, L3-04, L3-05; fy3-9 L2-07; koe k2 |
| Veden ominaishöyrystymislämmön määrittäminen | fy3-7 L3-03 (annettu aineisto) |
| Boylen lain todentaminen | *Kaasujen tilanmuutokset ja Boylen laki* (fy3-9) L1-08, L2-03 |
| Muut kokeelliset | fy3-6 L3-04 ja L2-10 (kokeen suunnittelu); fy3-8 L2-06, L2-07 (suunnittelu), L2-09; fy3-12 L2-07; Sovella s1 |
| Mallit: 1. pääsääntö, $Q=cm\Delta T$, olomuodot, laajeneminen, ideaalikaasu, lämpövoimakone | luvut fy3-5…fy3-11 ja fy3-14; koe k3, k4, k5, k6; Sovella s2, s3 |
| Energiantuotanto ja kestävä tulevaisuus | fy3-11, fy3-15, fy3-16; koe k7 |
| Energiatasapaino ja ilmastonmuutos | *Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos* (fy3-12); koe k1j |

## Kysymykset, jaetut tiedostot, muualla, todennäköiset ongelmat

### Luvut fy3-1…fy3-4

- Kurssihavainto 10: lisätäänkö fy3-2/3/4:ään tehtävä, jossa raakapisteet sovitetaan itse (uusi tehtävä)? Ehdotus: kyllä, erillisenä /exercises-työnä.

**Jaettuihin tiedostoihin:** ei mitään. **Sama virhe muualla:** K:sta/°C:een-päätteet kannattaa hakea muiltakin kursseilta. **Kortit:** ei muutoksia.

**Todennäköiset ongelmat, jotka muuttaisivat vastausta, avainta tai sisältöä (ei korjattu):**
- 3-1: 1-12 (lukumäärä 6,1 munaa); 1-22 a (menetelmä ja hyväksytty väli); 1-9 (voimakuviota ei opeteta); ISS:n painottomuus; 1-10 (Mars 3,72/3,71).
- 3-2: 2-6 (ehto "liikkeen suuntainen" liian vahva); 2-14 (55 / 55,3 J); 2-21 (45 / 46 min; 46 on B 1028:n mukainen); 2-18 (sama kuvaaja kuin 2-4); Joulen "esimerkkiaineisto" vs. mallivastaus.
- 3-3: 3-22 b (etumerkki, mittari − viite = −0,6 K); 3-13/3-18 (lukutarkkuus 2–3 kPa); avoin ja eristetty systeemi sekä lämpötasapaino puuttuvat teoriasta.
- 3-4: "hydrostaattinen paine eli ylipaine" synonyyminä (5-14, 5-17).

### Luvut fy3-5…fy3-8

**Kysymykset opettajalle**
1. fy3-7: lisätäänkö yksi virke kriittisestä pisteestä ja haihtumisen ja kiehumisen erosta, vai poistetaanko kortit luvun listasta? Ehdotus: yksi virke haihtumisesta; kriittinen piste pois luvun listasta (luku: null).
2. fy3-6: Ehdotus: lisää kortit Lämpötasapaino ja Kalorimetri; Sekoituskoe pidetään (fy3-14:n pohjatieto) ja teoriaan "eli sekoituskoe"; Lämmitysteho pidetään (fy3-7:n pohjatieto).

**Jaettuihin tiedostoihin:** ei mitään pakollista.

**Kortit (halutut muutokset):** kohdat 1 ja 2 yllä (kortit/fy3.json ja kortit/en/fy3.json).

**Sama virhe muualla:** ei haettu muista luvuista. "Kerroin ... yli 3" jää myös valintojen palautteisiin ja L2-11:n tehtävänantoon (ei muutettu).

**Todennäköiset ongelmat, jotka muuttaisivat vastausta, avainta tai sisältöä (ei korjattu)**
- fy3-5: Ennuste 2:n "Pelkkä työntömatka" on oikealle pumpulle lähes oikein; 6-12:n ja 6-23:n häviöluvut; 6-11 = 6-18; kipinä "tuhansia asteita" (on noin 1000–1500 °C); Pysähdy ja mieti -vastaus on kehäpäätelmä.
- fy3-6: 7-15:n aineisto ristiriidassa c-kohdan kanssa (c < veden c); Testaa 3 toistaa teorian luvut; 7-9 ja 7-10 käyttävät eri c-arvoja kuin muut.
- fy3-7: kylläistä höyryä, kosteutta ja kastepistettä ei harjoitella tehtävissä.
- fy3-8: kaasun laajeneminen selitetty heikoilla sidoksilla (10-7, Testaa); mikromallin symmetrinen värähtely vs. Ennuste 3; 10-18 kaksi pistettä ja toleranssi; 10-4 veden γ (7 %); 10-14 c "Talvella" pitäisi olla syksyllä; 10-20:n vaihtoehto 10⁻² (pitäisi olla 10⁻³).

### Luvut fy3-9…fy3-12

- fy3-11: MAFY-nimi "lämpöpumpun suorituskyky" vs. luvun "lämpökerroin". Ehdotus: nimi pysyy (MAFY), lisätty "eli suorituskyky".
- fy3-11: kaavalaatikko ja Ydinajatus pitävät MAFY-muodon W = pΔV (kaasun työ); W_k otetaan käyttöön heti pääsäännön yhteydessä. Ehdotus: riittää. Jos halutaan W_k kaikkialle, se koskee myös kaavat-laatikkoa, kuvia, simulaatiota ja docs/fy3/kaavanimet.tsv:tä.

**Jaettuihin tiedostoihin:** ei mitään.

**Sama virhe muualla (ei muutettu):** "θ = T − 273,15 K" (fy3-9, fy3-10: celsiusmuunnoksen yksiköt) on arvion todennäköinen ongelma ja toistunee koko kurssissa.

**Kortit (kortit/fy3.json, toiveet):**
- fy3-isoterminen-prosessi: poista pakasta (päällekkäinen kortin "Isoterminen tilanmuutos" kanssa).
- fy3-kuumalahde / fy3-kylmalahde: poista tai nimeä luvun sanoin; "Lämpövoimakone"-kortin "kuumasta systeemistä" → "kuumasta lähteestä".
- fy3-ilmastonmuutos: määritelmä kääntää syysuhteen → "Energiatasapainon muutoksesta johtuva pitkäaikainen lämpeneminen, joka muuttaa jäätiköitä, meriä ja muita ilmastojärjestelmän osia."

**Todennäköiset ongelmat, jotka muuttaisivat vastausta, avainta tai sisältöä (ei korjattu):**
- fy3-9: 11-24 b (tulojen keskiarvo 30 m, pinnan tulo 31 m); 11-19 vastauskentän c-tulos ei vaadi mittausta; 11-14 päättely "V/T vakio → p vakio" vaatii yleisen kaasulain.
- fy3-10: 12-19 (L2-10) huoneen koko voi vaihtaa suuruusluokan 10⁴ → 10³ (avain); Testaa 2 oikea vaihtoehto "seinästä seinään lyhyempi matka" on vain osin oikein; 12-12 celsiusmuunnoksen yksiköt; 12-23 25 g pätee vain 294 K:ssa; ideaalikaasun malli kuvataan kolmella tavalla.
- fy3-11: 13-15:n "toistuu vain jos jäähdytetään" on mallikierron ominaisuus, esitetty yleisenä.
- fy3-12: pilvisen yön kysymykseen ei vastata teoriassa; 15-9 U = λ/d ilman pintavastuksia (U noin 11 % liian suuri).

### Luvut fy3-13…fy3-16

**Kysymykset opettajalle:** ei uusia.

**Jaettuihin tiedostoihin:** `scripts/answers_shown.py` `shown()` ottaa ratkaisun Vastaus-kohdan ensimmäisen luvun, joka mahtuu toleranssiin. fy3-14-L3-04: a-kohdan 331 on 2 %:n sisällä avaimesta 335, joten sivu näyttää 331 (fi ja en tarkistettu). Ehdotus: valitse avainta lähin luku. answers_shown.py:n tarkistus menee läpi eikä huomaa tätä.

**Sama virhe muualla:** `lessons/FY3/fy3-7/figures.py` ja fy3-7 `figures.json` (en, fi-easy): "jääpalan lämmityksessä" → "jään" (näkyy myös fy3-16-L2-10:ssä). fy3-14-L2-07:ssä on myös "Oppilas" (arvio ei maininnut, ei muutettu).

**Kortit:** ei muutostoiveita.

**Todennäköiset ongelmat, jotka muuttaisivat vastausta, avainta tai sisältöä (ei korjattu):**
- 13: 4-18 (L2-09): lukema 101 tai 104 kPa antaa vastauksen toleranssin ulkopuolelle (101 → −288,5 °C); 4-15:n tarkkuusväite; "ääriviivat sopivat yhtä hyvin kuin paras suora".
- 14: 9-13/9-22/9-23 merkitsevät numerot; s = 334 vs. MAFY 333 (9-19, 9-20 kolmas numero); tapaukselle 3 ei ole yhtälöä.
- 15: vesivoima kuvataan liike-energiana (potentiaalienergia puuttuu); tuulella ja auringolla "ei pakollista häviötä"; tyypillinen hyötysuhde 38–42 % vs. 30–40 %.
- 16: Testaa 4:stä puuttuu s; 900 J/(kg·K) "metallille tyypillinen"; Tutki-kuvaajasta juomat puuttuvat.

### Esimerkkikoe ja Sovella

**Kysymykset opettajalle**
1. LOPS-03: mikään koe-, Sovella- tai harjoitustehtävien haussa löytynyt kohta ei pyydä opiskelijaa tekemään oikeaa mittausta itse; aineisto annetaan. Riittääkö tämä (tutkimus tehdään oppitunnilla opettajan johdolla)? Ehdotus: riittää nyt; mahdollinen oma mittaustehtävä päätetään erikseen SIM-07:n yhteydessä.
2. KOE-01: lisätäänkö kokeeseen kosteus/kastepiste tai kiertoprosessi (B 321)? Ehdotus: ei tässä erässä.

**Jaettuihin tiedostoihin:** ei mitään.

**Sama virhe muualla:** en haeskellut lukuja. fy3-11:ssä $W$ tarkoittaa sekä kaasun tekemää että kaasuun tehtyä työtä (teksti kertoo eron); FY3-15:n tekijän arvioitava, tarvitaanko alaindeksit. Rutiini fy3-r-paasaanto käyttää merkkisääntöä oikein.

**Kortit:** ei muutoksia. **Todennäköiset ongelmat:** ei koskevia.

## Kattavuus

### Luvut fy3-1…fy3-4

- Laskin itse: 2-22 c, 2-23 d, 3-5, 3-10, 5-19, 5-23, 5-24. Muut kohdat vain luin; muita tehtäviä en laskenut uudelleen.
- lint_lesson 3-1…3-4: 0 virhettä (vain pituusvaroituksia ratkaisuissa). check_i18n --lesson: en ja fi-easy 0. check_latex (12 kansiota): ok. check_solutions 3-1…3-4: ok. needs.py check: 0 virhettä, 99 varoitusta. test_notation: ok. physics_phrases: 0. answers.py / lesson-answers.py ajettu ilman virheitä. figures.py fy3-3: ajan tasalla.
- **Selaintarkistukset tekemättä.** check_lesson: build, sims ja inquiry FAIL, koska ympäristöstä puuttuvat moduulit markdown ja playwright. 3-1:n layout-rivit näyttivät ok, mutta build epäonnistui, joten niihin ei pidä luottaa. 3-2:ssa build.py jumittui yli 18 min; lopetin omat prosessini. 3-3:n ja 3-4:n check_lessonia ei siis ajettu.
- check_lesson kirjoitti review/checks.txt-tiedostoihin keskeneräisen tuloksen; palautin ne HEAD-versioon.
- Katselmoinnit ovat vanhentuneet (odotettua). Fy3-1:n teoriaan ei koskettu; sen tehtäväsarja on vanhentunut ratkaisumuutoksen takia.

### Luvut fy3-5…fy3-8

- Itse laskettu: 7-15, 10-15, 10-25, suuruusluokkakertoimet. Muut muutetut kohdat vain luettu; muita tehtäviä en laskenut (answers.py:t ajettu ilman virheitä).
- Kaikki neljä: lint ei virheitä (vanhat sanamäärävaroitukset), check_solutions ok, answers.py ja lesson-answers.py ok, check_i18n --lesson 0 virhettä, check_latex ok, needs.py check 0 virhettä.
- check_lesson: lint, latex, i18n, answer positions ja layout ok; **build, sims ja inquiry FAIL**, koska ympäristöstä puuttuvat python-moduulit `markdown` ja `playwright` (ei sisällöstä). Sivun rakennusta, simulaatioita ja tutkimuspolkua ei siis ole testattu. Katselmoinnit ovat stale (odotettua).
- **check_lesson kirjoitti content/fi/FY3/fy3-{5..8}/review/checks.txt:n uudelleen** näillä ympäristö-FAILeilla; älä commitoi niitä (en palauttanut, koska git-palautus oli kielletty).
- sim.js ja kortit ennallaan; mitään ei commitoitu.

### Luvut fy3-9…fy3-12

- Itse laskettu: fy3-9 L1-07, L2-07; fy3-10 L1-09, L3-04, L3-05; fy3-11 L2-03, L3-05. Muut muutetut kohdat luettu; muita tehtäviä ei laskettu uudelleen.
- OK (kaikki 4): lint_lesson (vain sanamäärävaroituksia), answers.py, lesson-answers.py, check_solutions, check_i18n (0 virhettä), check_latex (12 kansiota, 13259 fragmenttia), needs.py check (0 virhettä), kaavat.py write --check (ei omia lukuja).
- check_lesson: FAIL build/sims/inquiry kaikilla neljällä, syy ympäristö (markdown ja playwright puuttuvat). build.py:tä yritettiin erikseen (markdown scratchpadissa), mutta se ei valmistunut kohtuuajassa rinnakkaisen kuorman takia ja keskeytettiin. Layoutia, simulaatioita ja inquiry-testejä EI ole testattu selaimessa.
- Katselmoinnit vanhentuneet (odotettu): fy3-10, -11, -12 luku ja tehtävät; fy3-9 vain tehtävät (luvun PASS pitää).
- kalvot.json, sim.js, kuvat: ei muutettu.

### Luvut fy3-13…fy3-16

- Itse laskettu: 13: L3-04 (molemmat sarjat), L1-07, L2-10, ääriviivojen nollakohdat; 14: L2-01, L3-04; 15: L1-05 (luvut); 16: L2-07 suhde, L3-04 energia, Esim. 1. Muut kohdat vain luettu; muita tehtäviä en laskenut uudelleen itse (answers.py-ajot menivät läpi).
- Ok: lint_lesson (vain vanhan tyyppisiä pituusvaroituksia), answers.py, lesson-answers.py (13, 16), check_i18n --lesson, check_solutions, check_latex (12 kansiota), needs.py check (0 virhettä), answers_shown (6792 ok).
- check_lesson: FAIL vain ympäristösyistä (moduulit `markdown` ja `playwright` puuttuvat: build, inquiry, sims), joten sivua, simulaatiota ja asettelua ei testattu. Katselmoinnit ovat vanhentuneet (odotettu).
- check_lesson päivitti automaattisesti `review/checks.txt` -tiedostot luvuissa 13–16; en palauttanut niitä. Päävastuullinen päättää, commitoidaanko ne.
- Ei commitia eikä pushia.

### Esimerkkikoe ja Sovella

- Laskettu itse: koe k1 (a, d, i ja monivalinnan lukuarvot), k2b/d, k3a–d, k4a–d, k5a/c/d, k6c/d (sovitus), k7a/b/d/e; Sovella s1b–d, s2a/c/d, s3a–c.
- Vain luettu: sanalliset kohdat ja rastit; en- ja selkotekstit vain muutetuista kohdista.
- Ajettu: practice.py check FY3/koe ja FY3 (Sovella) OK kolmella kielellä; test_practice.py läpäisi; test_rutiini.py "all tests passed"; check_latex OK; needs.py check 0 virhettä (99 varoitusta); koe/answers.py ajoi; check_layout FY3-koe 360 px OK fi, en ja selko (scratchpadin venv, muita leveyksiä ei ajettu).
- Varoitus, joka ei johdu muutoksista: fy3-k3-d rasti 3 "three ja".
- **Huom.:** muuttuneen FY3/koe-sivun science-, pedagogy- ja visual-katselmukset ovat nyt stale ja tila on `draft` kaikissa kolmessa kielessä. Sivu tarvitsee katselmukset ennen julkaisua.

## STYLE-raportin korjaukset (110.11), tilavuustyön merkintä, kuva- ja PED-08-ehdotukset

### A. STYLE.md:n FY3-rivit (fi, en, fi-easy; kortit fy3.json ja en/fy3.json)

| kohta | NYT | UUSI (fi sanatarkasti; en; fi-easy) | laskettu/luettu |
|---|---|---|---|
| fy3-11 teoria ja kaavalaatikko | W = p ΔV, "missä W on kaasun tekemä työ" | "W_k = p ΔV", "missä $W_\text{k}$ on kaasun tekemä työ (J)", "sama tulo antaa ympäristön kaasuun tekemän puristustyön suuruuden". Pääsäännön jälkeen: "Kaasun tekemä työ on $W_\text{k}$: kun kaasu laajenee, …". en: W_g, "the same product gives…", "The work done by the gas is $W_\text{g}$: when…". fi-easy kuten fi. MAFY-kaavan nimi ennallaan; docs/fy3/kaavanimet.tsv:n rivi päivitetty | luettu |
| kortti Tilavuustyö | kaava W = pΔV, selityksessä W kaasuun tehty | "Vakiopaineessa kaasun tekemän työn $W_\text{k}$ suuruus riippuu … työ $W$ on kaasuun tehty työ, $W = -W_\text{k}$, joten …", kaava W_k = pΔV, puhe "W k on p kertaa delta V". en: W_g, "W g equals p times delta V" | luettu |
| kortti Lämpömäärä | "Lämpötilan muutoksessa siirtyvä energia voidaan laskea…" | "Lämpönä siirtyvän energian määrä. Kun olomuoto ei muutu, $Q = cm\Delta T$." en: "The amount of energy transferred as heat. When the state does not change, …" | luettu |
| kortti Hyötysuhde | "…hyödylliseksi työksi" | "Kertoo, kuinka suuri osa koneeseen tai laitteeseen tuodusta energiasta saadaan hyödyksi." en: "…put into a machine or device that is obtained as useful energy." | luettu |
| kortti Boylen laki | "…paine kasvaa tilavuuden pienentyessä" | "Kun suljetun, harvan kaasumäärän lämpötila pysyy vakiona, paine ja tilavuus ovat kääntäen verrannolliset." en vastaavasti | luettu |
| kortit iso-koorinen/-baarinen/-terminen | "Tilavuus/Paine/Lämpötila pysyy vakiona, …" | "Suljetun, harvan kaasumäärän tilavuus/paine/lämpötila pysyy vakiona, joten …". en: "… of a closed amount of a dilute gas stays constant, …" | luettu |
| kortti Kiehumispiste | "Lämpötila riippuu ympäristön paineesta…" | "Lämpötila, jossa neste kiehuu. Se riippuu nesteen pinnalla vaikuttavasta paineesta ja nousee paineen kasvaessa." en vastaavasti | luettu |
| fy3-9 lesson, T-kaava | T = θ + 273,15 K, "θ lukuarvona" | $\frac{T}{\text{K}} = \frac{\theta}{{}^\circ\text{C}} + 273{,}15$; "missä $T$ on kelvinlämpötila ja $\theta$ celsiuslämpötila; laskuissa riittää luku $273$." en, fi-easy vastaavasti; kaavanimet.tsv päivitetty | luettu |
| fy3-12 L3-04 ratkaisu | "säteilyteho 90 W/m²" | "säteilyn intensiteetti (teho pinta-alaa kohti) $I = 90$…", jatkossa "intensiteetti". en "radiation intensity (power per unit area)", "intensity" | luettu |
| fy3-15 L1-03 ratkaisu (sama virhe) | "säteilyteho 1,00 kW/m²" | "intensiteetti $1{,}00$…" (en "the intensity") | luettu |
| sovella tehtävä (tasks.json) | "auringonsäteilyn teho on 800 W/m² eli 800 W…" | "auringonsäteilyn intensiteetti eli teho pinta-alaa kohti on $800\,\text{W/m}^2$: $800\,\text{W}$ jokaista…". en "the intensity of the solar radiation, that is, the power per unit area, is …". fi-easy "…intensiteetti eli teho pinta-alaa kohti on … Se tarkoittaa…" | luettu |
| fy3-2 Joulen koe (tehtävä, ratkaisu, teoria, inquiry, kalvot) | "2,0 kg:n paino", "putoava paino" | "punnus"; "Punnuksen paino teki työn", "punnuksen painon tekemä työ". fi-easy samoin. en: ei muutettu (ks. alla) | luettu |
| fy3-2 tiivistelmä | P = W/t = F v | "Teho on työ aikayksikössä: $P = W/t$. Tasaisessa liikkeessä, kun voima on liikkeen suuntainen, $P = Fv$." en "In uniform motion, when the force is in the direction of motion, $P = Fv$." | luettu |
| fy3-16 tiivistelmä | "jään kestoaika on t = sm/(UAΔT)" | "kun jää on $0\,{}^\circ\text{C}$:ssa ja sitä sulattaa vain seinän läpi tuleva lämpö, jään kestoaika on …" (en, fi-easy vastaavasti) | luettu |

**Hylätty:** vain fy3-2:n englanti. "A 2.0 kg weight" ja "falling weight" ovat englannissa vakiintunut nimi esineelle (punnukselle), joten paino ja punnus eivät siellä sekoitu samalla tavalla.

### B. Tilavuustyö: W_k (en W_g)

Muutettu (fi, en, fi-easy):
- fy3-11: lesson.md, inquiry.json (contribution, työkysymys ja sen palautteet, taulukkotehtävä ja ratkaisu, calc, malli, vertailu, Testaa-tehtävät), exercises.json (yksi palaute), solutions.md (L1-01, 02, 04, 06), exit-ticket.json, kalvot.json (W_k,A ja W_k,B; fi-easy:llä ei kalvoja).
- koe: tasks.json (air cylinder c ja d), solutions.md c ja d (W = −W_k = −26,7 J).
- rutiini paasaanto: "W_k = pΔV", "W = −W_k".
- kortti Tilavuustyö.

Yhtään tulosta, vastausta eikä toleranssia ei muutettu (diffissä ei answer/tolerance/value-rivejä).

Jätetty ennalleen:
- Kierroksen nettotyö (W = Q1 − Q2, (p1 − p2)ΔV), sähkö- ja pumpputyö, mekaaninen työ W = Fs (myös rutiini tyo-kuvaajasta): ei tilavuustyötä.
- W = −pΔV ja fy3-5:n W: kaasuun tehty työ, oikein.
- fy3-11 inquiryn "Missä on virhe?" -tehtävän opiskelijan lasku "W = pΔV … ΔU = Q + W": tahallinen virhe.
- Sovella ja esimerkkikokeen muut kohdat: W on siellä wattiyksikkö tai muu työ.

### Kuvaehdotukset (figures.py, kalvot_figures.py ja niistä syntyvät SVG:t; en muuttanut)

| tiedosto | NYT | UUSI |
|---|---|---|
| lessons/FY3/fy3-11/figures.py:59 (pv-work, aria) | "kaasun tekemä työ W = p ΔV" | "… W_k = p ΔV" (en W_g; myös figures.json) |
| figures.py:69 (pv-work, teksti) | W = p ΔV | W_k = p ΔV |
| figures.py:80 (piston-work, aria) | "Työ on W = FΔs = pAΔs = pΔV" | "Työ on W_k = …" |
| figures.py:103 (piston-work, teksti) | W = FΔs = pAΔs = pΔV | W_k = … |
| figures.py:183 (REUSE-kuvaus) | "derivation W = pΔV" | W_k |
| kalvot_figures.py:46, 50 | samat merkinnät kalvoversioissa | W_k (en W_g) |
| kalvot_figures.py:54, 63 (title) | "kaasu tekee työn W", teksti W | W_k |
| lessons/FY3/fy3-2/figures.py (joule, aria) | "Putoava paino vetää narua … Painon voima tekee työn" | "Putoava punnus vetää narua … Punnuksen paino tekee työn" |

sim.js ja lang/: ei ehdotuksia. Simulaatio ei näytä kaasun työlle W-tunnusta (vain pΔV ja nettotyön W).

### C. PED-08 (fy3-9): ehdotus, ei toteutettu

Paikka: inquiry.json, vaihe tarkista, check-c2:n jälkeen (choice, esim. id check-c3). Jos kysymysmäärä halutaan pitää samana, sillä voi korvata check-1:n, koska Boylen lakia testataan jo check-2:ssa ja check-3:ssa.

**Kysymys:** "Sylinterissä olevan ilman sulkee kevyt, vapaasti liikkuva mäntä. Lämpötilassa $7\,{}^\circ\text{C}$ ilman tilavuus on $2{,}00\,\textsf{l}$. Ilma lämmitetään lämpötilaan $35\,{}^\circ\text{C}$. Mikä on ilman tilavuus lopuksi?"

| vaihtoehto | palaute |
|---|---|
| $2{,}20\,\textsf{l}$ (oikea) | "Oikein. Paine pysyy vakiona, joten $V_1/T_1 = V_2/T_2$ kelvinlämpötiloilla: $V_2 = 2{,}00\,\textsf{l} \cdot 308{,}15\,\text{K} / 280{,}15\,\text{K} \approx 2{,}20\,\textsf{l}$." |
| $10{,}0\,\textsf{l}$ | "Tässä on käytetty celsiuslämpötiloja. Tilavuus on verrannollinen kelvinlämpötilaan, joka kasvaa vain $280\,\text{K}$:stä $308\,\text{K}$:iin eli $10\,\%$, ei viisinkertaiseksi." |
| $1{,}82\,\textsf{l}$ | "Lämpötilojen suhde on väärin päin. Vakiopaineessa lämmitetty kaasu laajenee, joten tilavuuden täytyy kasvaa." |
| $2{,}00\,\textsf{l}$ | "Tilavuus pysyisi samana, jos mäntä olisi lukittu; silloin paine kasvaisi. Vapaasti liikkuva mäntä pitää paineen vakiona, ja kaasu laajenee." |

Laskettu: 2,1999; 1,818; 10,0.

## Jaettuihin tiedostoihin (koottu)

- `scripts/answers_shown.py`: vastausruutu näyttää tehtävässä fy3-14 9-22 a-kohdan luvun 331, vaikka avain 335 on oikein.
- `scripts/mathlayout.py` (`DISPLAY_STEPS`): ratkaisun vaihe "Taulukon lukeminen" ei saa samaa ladontaa kuin "Kuvaajan lukeminen". fy3-6-L2-06:n pitkä lasku jaettiin siksi tekstissä kahdeksi kaavaksi ("… eli 18,1 K").

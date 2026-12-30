# FY9-käsitekartat: pienkuvien muutokset kuva kuvalta

Tunnus on opettajan korjauslistan tunnus: kartan numero ja kuvan järjestysnumero alkuperäisellä kuva-arkilla.
Numeroita ei ole piirretty kuviin. Sarake **Tila** kertoo, mitä kuvalle tehtiin: *korjattu* (opettajan ”Korjaa ensin”),
*viimeistelty* (”Viimeistele”), *säilytetty* (”Säilytä”: sisältö ennallaan, mahdollinen pieni siistiminen mainittu),
*jaettu* tai *korvattu*. Riippumaton tarkastaja kävi jokaisen rivin läpi valmiista kuvasta, ei tekijän raportista;
tarkastajien löydökset on sen jälkeen korjattu ja rivit päivitetty.

Tunnuksia on 137: korjattu 24, jaettu 1 ja korvattu 1 (opettajan 26 ”Korjaa ensin”), viimeistelty 75, säilytetty 35;
lisäksi 13.14 (oli ”Viimeistele”) on korvattu opettajan 2026-12-15 huomautuksen jälkeen.
Jokaisen kartan viimeinen rivi luettelee kuvat, joita alkuperäisellä arkilla ei ollut.

Yhteiset säännöt kaikissa kuvissa: voimat punaisia, nopeudet sinisiä, kiihtyvyydet vihreitä; mittaviivat tummia ja
päätemerkillisiä, apuviivat ohuita katkoviivoja, energian siirto leveä ääriviivallinen nuoli; vektoreilla yläviiva;
käyrät, tangentit, projektiot ja mitat lasketaan samasta geometriasta; rajoitukset ovat kuvatekstissä, eivät kuvassa.

Kaksitoista olennaisinta korjausta rinnakkain, alkuperäinen vasemmalla ja uusi oikealla:
[kuvat/ennen-jalkeen-1.png](kuvat/ennen-jalkeen-1.png) (01.08, 01.11, 05.08, 07.08, 08.08, 09.03) ja
[kuvat/ennen-jalkeen-2.png](kuvat/ennen-jalkeen-2.png) (10.06, 10.13, 12.05, 13.07, 13.11, 14.06).

![Ennen ja jälkeen: 01.08, 01.11, 05.08, 07.08, 08.08, 09.03](kuvat/ennen-jalkeen-1.png)

## Toinen tarkistus 2026-12-15: piirrosten muutokset

Opettajan toinen tarkistus muutti näitä kuvia; muut kuvat ovat ennallaan, ja alla olevat karttakohtaiset taulukot
kuvaavat edellistä kierrosta. Sanamuotojen muutokset ovat README:n osiossa ”Toinen tarkistus”.

| Kuva | Muutos |
|---|---|
| 02 mitattava suure | Kaksi kaarinuolta (meno ja paluu): jaksonaika on yhden edestakaisen heilahduksen kesto. |
| 02 suhteellinen epävarmuus | Pylväät samalla asteikolla; rivit $1{,}0$ s (20 %) ja $10{,}0$ s (2 %). |
| 07 painon komponentit | Akseliristi lisätty ($x$ rinnettä alas, $y$ pinnasta ulospäin); molemmat komponentit ohuita katkoviivanuolia. |
| 07 liukuva kappale kaltevalla tasolla | Voimat samoista arvoista (30°, $\mu = 0{,}4$): $N$ yhtä pitkä kuin $G_y$ ja lähtee laatikon keskeltä; $F_\mu$ pinnalla. |
| 07 lähtökitka | Nimiö $\overline{F}_{\mu_0}$ samassa muodossa kuin kaavassa. |
| 10 heikkeneminen | Samat amplitudit; summa on suora viiva. |
| 12 jännite homogeenisessa sähkökentässä | $d$ levyjen välissä kentän suuntaisena kaksipäisenä mittana. |
| 12 levykondensaattorin kapasitanssi | $A$:n osoitin levyllä. |
| 13 Lenzin laki | Silmukan etupuoli paksu, takapuoli ohut katkoviiva; virta vastapäivään magneetista katsottuna. |
| 14 pistemäinen lähde | $r_2 = 2r_1$ ja $\dot{H}_2 = \dot{H}_1/4$ merkitty kuvaan. |

Ennen ja jälkeen, sama pääkäsite vanhoista ja uusista lähteistä:
[07 rinne](kuvat/ennen-jalkeen-07-rinne.png) · [12 sähkökenttä](kuvat/ennen-jalkeen-12-sahkokentta.png) ·
[13 valo](kuvat/ennen-jalkeen-13-valo.png) · [14 emissio ja absorptio](kuvat/ennen-jalkeen-14-emissio-absorptio.png)

## Yhteiset piirrokset

Sama asia piirretään yhdellä funktiolla, joten virhe korjataan yhdessä paikassa.

| Piirros | Käyttö | Tiedosto |
|---|---|---|
| Kuuden pisteen aineisto ja sen pienimmän neliösumman suora | 01.06, 01.07, 02.05, 02.06, 02.07 | `yhteiset_mittaus.py` |
| Käyrä ja sen laskettu tangentti | 01.11, 06.07 | `yhteiset_mittaus.py` |
| Käyrä ja kahden pisteen kautta kulkeva suora | keskinopeus (kartta 1) | `yhteiset_mittaus.py` |
| $(t, v)$-kuvaajan ja aika-akselin välinen ala | 01.12, 06.09 | `yhteiset_mittaus.py` |
| Kalteva taso: rinne, laatikko, kulma, projektiot | 07.08, liukuva kappale kaltevalla tasolla, 08.04, mäki ja törmäys peräkkäin | `yhteiset_mekaniikka.py` |
| Kitka vaakasuoralla pinnalla | lepokitka, 07.07, 07.06, sisäenergia (kartta 3) | `yhteiset_mekaniikka.py` |
| Haalea alku- tai loppuasema; apuviiva; suora kulma ja keskipiste | kartat 7 ja 8; kartat 3, 7, 8 ja 9; kartta 9 | `yhteiset_mekaniikka.py` |
| Vaunusarja: samat vaunut ja sama nopeuden mittakaava | 08.01, 08.08, 08.09, 08.10, mäki ja törmäys peräkkäin | `fy9-sailymislait.py` |
| Heilurisarja: sama heiluri | kartan 2 suunnittelukuvat ja 02.08 | `fy9-kokeellisuus.py` |
| Lämpöopin 1. pääsääntö: mäntä, lämpö ja työ | 04.01, 05.07 | `yhteiset_lampo.py` |
| Lämpömittari ja kaksi asteikkoa | 04.02, 05.05 | `yhteiset_lampo.py` |
| Lämpenevä vastus | 11.10, 13.10 | `yhteiset_sahko.py` |
| $(Q, U)$-kuvaajan ala: suorakulmio ja kolmio | 11.11, 12.07 | `yhteiset_sahko.py` |
| Virtapiirin osat: johdin, paristo, vastus, haarautumispiste | kartat 11 ja 12 | `yhteiset_sahko.py` |
| Seisova aalto; äänilähde ja kaksi matkaa; Dopplerin rintamat | 10.07, 10.08; 10.05, 10.06; 10.10, 10.11, havaitsija liikkuu | `fy9-aallot.py` |
| Massapylväät samasta nollatasosta | ytimen massavaje, 14.05 | `fy9-moderni.py` |

## 01 Mittaaminen, epävarmuus ja kuvaajat

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 01.01 | keskiarvo | viimeistelty | Katkoviiva on mittausten lasketussa keskiarvossa; kaksi lähekkäistä pistettä erottuvat. |
| 01.02 | vaihteluvälin puolikas | viimeistelty | Yksi mittaviiva koko vaihteluvälille, oikea puolikas korostettu ja nimetty $\Delta x$; nimi vaihdettu. |
| 01.03 | suhteellinen epävarmuus | viimeistelty | Palkit samasta nollasta samassa mittakaavassa: neljäsosa, ”25 %”. |
| 01.04 | satunnaisvirhe | säilytetty | Viisi osumaa samalla taululla kuin 01.05. |
| 01.05 | systemaattinen virhe | säilytetty | Tiivis ryhmä sivussa, osumat erillään toisistaan. |
| 01.06 | kulmakerroin | viimeistelty | Avoimet lukupisteet ja kolmion kärjet ovat sovitetulla suoralla; $\Delta x$:n alla ilmaa. Sama aineisto kuin 01.07 ja 02.05–02.07. |
| 01.07 | vakiotermi | säilytetty | Avoin leikkauspiste, $b$ nollasta siihen. |
| 01.08 | kulmakertoimen epävarmuus | korjattu | Neljä pistettä virhejanoineen; jyrkin ja loivin suora laskettu niin, että ne kulkevat jokaisen janan kautta. |
| 01.09 | alkuperäinen mittaus | viimeistelty | Hetket $t = 1 \ldots 4$ käyrällä; nimi vaihdettu. |
| 01.10 | $(t^2, x)$-kuvaaja | viimeistelty | Samat korkeudet kuin 01.09, vaaka-akselilla ajan neliö, pisteet origon kautta kulkevalla suoralla; paikan tunnus $x$ molemmissa. |
| 01.11 | hetkellinen nopeus | korjattu | Tangentti laskettu käyrän derivaatasta ja jatkettu molempiin suuntiin; käyrä pysyy sen samalla puolella. Jaettu kuvan 06.07 kanssa. |
| 01.12 | pinta-ala | viimeistelty | Ala nimetty $\Delta x$, loppuhetki merkitty, akseli täytön päällä. Jaettu kuvan 06.09 kanssa. |
| uusi | keskinopeus | lisätty | Sama käyrä ja sen kahden pisteen kautta kulkeva suora; $t_1$, $t_2$, $x_1$ ja $x_2$ akseleilla. Hetkellinen nopeus ja keskinopeus erottuvat. |

## 02 Kokeellinen työ ja sen arviointi

Kartta on rakennettu uudelleen yhden kokeen, heilurikokeen, ympärille.

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 02.01 | keskiarvo | viimeistelty | Kolme ajanottoa samalla $T$-akselilla, viiva lasketussa keskiarvossa. |
| 02.02 | mittausmenetelmän parantaminen | viimeistelty | Sama ajanoton epävarmuus yhden ja kymmenen jakson rinnalla samassa mittakaavassa; nimi vaihdettu. |
| 02.03 | mittaustulos | säilytetty | $\overline{T}$, kaksipuolinen jana, $\Delta T$ sen toisella puolikkaalla. |
| 02.04 | suhteellinen epävarmuus | viimeistelty | Palkit 20 % ja 2 % samasta nollasta, kuvan 02.02 ajoista. |
| 02.05 | kulmakerroin | viimeistelty | Akselit $l$ ja $T^2$, avoimet lukupisteet suoralla, $\Delta(T^2)$ irti reunasta. Sama piirros kuin 01.06. |
| 02.06 | vakiotermi | säilytetty | Avoin leikkauspiste ja $b$; yhtälö $T^2 = kl + b$. Kuvasta ei tehdä päätelmää mittausvirheestä. |
| 02.07 | satunnaisvirhe | viimeistelty | Sama suora ja samat pisteet, kolme kummallakin puolella. |
| 02.08 | systemaattinen virhe | viimeistelty | Opettajan vaihtoehto: kaksi rinnakkaista mittaa, $l$ punnuksen keskelle ja $l - r$ sen pintaan. |
| uudet | matemaattisen heilurin jaksonaika, muutettava, mitattava ja vakioitavat suureet, fysikaalinen tulkinta | lisätty | Heilurisarja, jota opettaja ehdotti: sama heiluri jokaisessa kuvassa (heilahduskulma 12°). |

## 03 Energia, teho ja hyötysuhde

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 03.01 | energian säilyminen | korjattu | Pieni kappale, apuviivat molempien asemien keskipisteistä, $\overline{v}$ vaakasuoran radan suuntaan. |
| 03.02 | voiman tekemä työ | viimeistelty | Kädet koskettavat laatikkoa, haalea loppuasema, $s$ samojen pintojen välissä, $\overline{F}$ siirtymän suuntaan. |
| 03.03 | palamisessa vapautuva lämpö | viimeistelty | $m$ polttoaineen vieressä, $Q$ lämpönuolena liekistä. |
| 03.04 | energia | säilytetty | $(t, P)$-kuvaajan ala: vakioteho, suorakulmio hetkien $t_1$ ja $t_2$ välissä, $E$ sen sisällä. |
| 03.05 | energia kilowattitunteina | viimeistelty | 1 kW · 1 h = 1 kWh, luettavissa puhelimella. |
| 03.06 | häviöt | viimeistelty | Tulo-, hyöty- ja häviönuoli erillään, jokaisen vieressä oma tunnus; nuolten leveydet täsmäävät: otettu = hyöty + häviö. |
| 03.07 | tehojen suhde | säilytetty | Kaksi palkkia samalta nollaviivalta; nimi täsmennetty. |
| 03.08 | koko ketjun hyötysuhde | viimeistelty | Turbiini, ei säteitä; jokainen $\eta$ oman vaiheensa alla. |
| uudet | sisäenergia, keskiteho, hetkellinen teho | lisätty | Kokonaisenergia säilyy, vaikka mekaaninen pienenee (sama kitkapiirros kuin 07.06). Keskiteho $P_\text{ka}$ yhtä suuren alan suorakulmiona, hetkellinen teho käyrän pisteenä. |

## 04 Lämpö ja olomuodon muutokset

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 04.01 | lämpöopin 1. pääsääntö | viimeistelty | Männän alkuasema ohuena katkoviivana, $Q$ kulkee seinän läpi, $W$ harmaa siirtonuoli. Jaettu kuvan 05.07 kanssa. |
| 04.02 | lämpötila | viimeistelty | Yksi nestepatsas, samalla viivalla 0 °C ja 273,15 K. Jaettu kuvan 05.05 kanssa. |
| 04.03 | siirtynyt lämpömäärä | viimeistelty | Vanha taso katkoviivalla, $\Delta T$ tasojen välissä, $m$ vedessä, säiliö irti pohjasta. |
| 04.04 | sulamislämpö | viimeistelty | Jää lähes kokonaan pinnan alla, $Q$ sisään, 0 °C. |
| 04.05 | höyrystymislämpö | viimeistelty | Lyhyet höyryviivat kehyksen sisällä, kuplat, lämpönuoli. |
| 04.06 | kohti lämpötasapainoa | korjattu | Nimi vaihdettu, eristys katkoviivalla; kuuma kappale ja vesi nimetty $T_1$ ja $T_2$. |
| 04.07 | pituuden lämpölaajeneminen | säilytetty | Mittaviiva irti sauvasta. |
| 04.08 | tilavuuden lämpölaajeneminen | viimeistelty | Pyöreä pullo ja kapea kaula; $V_0$ ja $V$ suoralla kaulalla. |
| uusi | lämmityskäyrä | lisätty | Lämpeneminen, sulaminen ja höyrystyminen yhdellä $(Q, T)$-käyrällä; $sm$, $cm\Delta T$ ja $rm$ sen alla. Osuuksien pituudet on laskettu samasta listasta; höyrystymistasanne on pisin ja katkaistu. |

## 05 Paine, kaasut ja lämpövoimakone

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 05.01 | hydrostaattinen paine | säilytetty | $h$ vapaasta pinnasta pisteen keskelle, $\rho$ nesteessä. |
| 05.02 | kokonaispaine | viimeistelty | Sama säiliö, $p_0$ pinnan yläpuolella, ei nuolia; kuvateksti: kokonaispaine = absoluuttinen paine. |
| 05.03 | ideaalikaasun tilanyhtälö | viimeistelty | $n$ hiukkasten joukossa, $T$ lämpömittarilla, $V$ astian sisällä. |
| 05.04 | tilanyhtälö vakioainemäärälle | viimeistelty | Sama hiukkasmäärä kummassakin, männät eri korkeudella, tilat nimetty $p_1, V_1, T_1$ ja $p_2, V_2, T_2$. |
| 05.05 | kelvinlämpötila | viimeistelty | Sama piirros kuin 04.02, kelvinpuoli korostettu. |
| 05.06 | kaasun tekemä laajenemistyö | viimeistelty | $V_1$ ja $V_2$ akselilla, nuoli prosessin suuntaan, täyttö vain niiden välissä. |
| 05.07 | lämpöopin 1. pääsääntö | säilytetty | Yhteinen kuva; $W$ on kaasuun tehty työ. |
| 05.08 | lämpövoimakoneen hyötysuhde | korjattu | $Q_1$ kuumasta koneeseen, $W_\text{k}$ ulos, $Q_2$ kylmään; säiliöt nimetty sanoin (kuuma, kylmä); nuolten leveyksille $Q_1 = W_\text{k} + Q_2$. |
| 05.09 | koneen tekemä työ | säilytetty | Pinottu palkki, $W_\text{k}$ ja $Q_2$ osiensa keskellä. |

## 06 Liike kuvaajina

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 06.01 | keskinopeus | viimeistelty | Sama auto hetkillä $t_1$ ja $t_2$, $\Delta x$ saman pisteen kahden paikan välissä. |
| 06.02 | tasainen liike | säilytetty | Tumma suora, $x_0$. |
| 06.03 | keskikiihtyvyys | viimeistelty | Kiihtyvyys vihreä, molemmat nopeudet samassa mittakaavassa, aikaväli $t_1 \ldots t_2$ autojen yllä. |
| 06.04 | nopeus vakiokiihtyvyydellä | säilytetty | Nimi täsmennetty; sama kulmakerroin kuin 06.08. |
| 06.05 | paikka vakiokiihtyvyydellä | viimeistelty | Saman liikkeen paraabeli, alussa selvästi nouseva. |
| 06.06 | kohtaaminen | viimeistelty | Katkoviivat leikkauspisteestä molemmille akseleille. |
| 06.07 | hetkellinen nopeus | viimeistelty | Laskettu sininen tangentti. Sama piirros kuin 01.11. |
| 06.08 | kiihtyvyys | viimeistelty | Kolmion kärjet suoralla, $\Delta v$ ja $\Delta t$; sama liike kuin 06.04. |
| 06.09 | siirtymä | säilytetty | Puolisuunnikas nopeussuoran alla. Sama piirros kuin 01.12. |
| 06.10 | toisen asteen sovite | säilytetty | Paraabeli on sovitettu juuri piirrettyihin pisteisiin. |
| uudet | siirtymä ja matka, nopeuden muutos | lisätty | Nopeus vaihtaa merkkiä: $A_1$ ja $A_2$; $(t, a)$-kuvaajan ala. |

## 07 Newtonin lait ja voimakuvio

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 07.01 | Newtonin 1. laki | viimeistelty | Nopeus sininen, yhtä pitkät aikavälit. |
| 07.02 | Newtonin 2. laki (dynamiikan peruslaki) | viimeistelty | Kiihtyvyys vihreä, $\Sigma\overline{F}$ vaunusta. |
| 07.03 | Newtonin 3. laki | säilytetty | Kaksi kappaletta, kummassakin yksi nuoli. |
| 07.04 | painovoima | viimeistelty | $\overline{G}$ pallon keskeltä, $m$ ja $\overline{G}$ vaikutussuoran eri puolilla, maaviiva irti alareunasta. |
| 07.05 | tukivoima | säilytetty | Pöydän jalat lyhennetty; kuvateksti ”pöydän tukivoima kirjaan”. |
| 07.06 | liukukitka | viimeistelty | Nuoli kosketuspinnalla pinnan suuntaan, lattiaviiva katkaistu sen kohdalta. |
| 07.07 | lähtökitka, eli täysin kehittynyt lepokitka | viimeistelty | $\overline{F}_{\mu 0}$, ”juuri ennen liukumista”, ei nopeutta. |
| 07.08 | painon komponentit | korjattu | Opettajan ohjeen mukaan: $\overline{G}$ yhtenäinen, rinteen suuntainen komponentti ohuempi nuoli, kohtisuora komponentti katkoviivana, projektion apuviivat; kaikki samasta kulmasta laskettuna, kulman kaari, laatikko rinteellä. |
| 07.09 | ilmanvastus | viimeistelty | Rajanopeudella nuolet yhtä pitkät, nopeus erikseen; yhtälön edessä ehto ”rajanopeudella”. |
| uudet | liukuva kappale kaltevalla tasolla, lepokitka | lisätty | Koko voimakuvio rinteellä akseleineen, komponentit samalla tyylillä kuin 07.08; lepo-, lähtö- ja liukukitka samalla piirroksella ja mittakaavalla. |

## 08 Mekaaninen energia ja liikemäärä

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 08.01 | liike-energia | säilytetty | Pyörät koskettavat rataa; sama vaunu on törmäyssarjan pohjana. |
| 08.02 | potentiaalienergia | viimeistelty | Haalea alkuasema, $h$ keskipisteiden välissä, nollataso merkitty ($E_\text{p} = 0$). |
| 08.03 | työ | viimeistelty | Haalea loppuasema, $s$ samojen pintojen välissä, vino voima ja sen komponentti, kulma $\alpha$. |
| 08.04 | mekaniikan energiaperiaate | viimeistelty | Kitka pinnalla rinnettä ylös, $\overline{v}$ rinnettä alas; kuvateksti nimeää kitkan negatiivisen työn. |
| 08.05 | mekaanisen energian säilymislaki | viimeistelty | Haalea loppuasema vastakkaisella puolella täsmälleen lähtökorkeudella, vaakasuora apuviiva keskipisteiden kautta. |
| 08.06 | voiman impulssi | säilytetty | Lisätty yhtä suuren alan keskivoiman suorakulmio $F_\text{ka}$. |
| 08.07 | impulssi-liikemääräperiaate | viimeistelty | Sama pallo ennen (katkoviiva) ja jälkeen, sanat ”ennen” ja ”jälkeen”, $\Delta\overline{p}$ omana nuolenaan. |
| 08.08 | liikemäärän säilymislaki | korjattu | Opettajan vaunuesimerkki: yhtä suuret massat, nopeudet $3u$ ja $-u$, positiivinen suunta oikealle, sana ”ennen”. |
| 08.09 | kimmoisa törmäys | korjattu | Samat vaunut ja luvut kuin 08.08; nopeudet samassa mittakaavassa. |
| 08.10 | täysin kimmoton törmäys | korjattu | Vaunut kytkettyinä, yhteinen nopeus samassa mittakaavassa. |
| uusi | mäki ja törmäys peräkkäin | lisätty | Mäessä energia, törmäyksessä liikemäärä. |

## 09 Tasapaino, ympyräliike ja gravitaatio

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 09.01 | voiman momentti | viimeistelty | Varsi kohtisuoraan voiman vaikutussuoraa vastaan. |
| 09.02 | tasapainoehto voimille | korjattu | Vaikutussuorat näkyvät, nuolet yhtä pitkät. |
| 09.03 | tasapainoehto momenteille | korjattu | $22 \cdot r = 11 \cdot 2r$ myös piirrettynä. |
| 09.04 | ratanopeus | säilytetty | Keskipiste merkitty, säde $r$ piirretty. |
| 09.05 | normaalikiihtyvyys | viimeistelty | Keskipiste merkitty, säde piirretty. |
| 09.06 | Newtonin 2. laki säteen suunnassa | viimeistelty | Yksi kokonaisvoima kohti keskipistettä; säde $r$ keskipisteestä tiehen. |
| 09.07 | Newtonin gravitaatiolaki | säilytetty | Voimat keskipisteistä. |
| 09.08 | gravitaatiokentän voimakkuus | viimeistelty | Pallon tilalla tarkastelupiste, vihreä $\overline{g}$ siitä kohti $M$:n keskipistettä, $r$ keskipisteestä pisteeseen. |
| 09.09 | satelliitin ratanopeus | viimeistelty | Kaksi rataa: säteellä $2r$ nopeus on $v/\sqrt{2}$; satelliitit kiertävät samaan suuntaan. |
| uusi | satelliitin liikeyhtälö | lisätty | Gravitaatio normaalikiihtyvyyden aiheuttajana. |

## 10 Värähtely, aallot ja ääni

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 10.01 | harmoninen voima | korjattu | Tasapainoasema ja nykyinen asema katkoviivoina, $\overline{x}$ niiden välissä, $\overline{F}$ kappaleesta kohti tasapainoa. |
| 10.02 | harmonisen värähtelijän jaksonaika | säilytetty | $T$ huipusta huippuun. |
| 10.03 | matemaattisen heilurin jaksonaika | viimeistelty | Kulma 8°, $l$ ripustuspisteestä punnuksen keskelle omalla mittaviivallaan. |
| 10.04 | aaltoliikkeen perusyhtälö | säilytetty | $\lambda$ peräkkäisten huippujen välissä. |
| 10.05 | vahvistuminen | viimeistelty | $s_1 = s_2 = 2\lambda$, aallonpituuden merkit matkoilla; summasignaali omalla pienellä akselillaan. |
| 10.06 | heikkeneminen | korjattu | Samat lähteet, piste siirretty niin, että $s_2 - s_1 = \lambda/2$ (laskettu). |
| 10.07 | molemmista päistä kiinnitetty kieli; molemmista päistä avoin putki | jaettu | Kaksi kuvaa: kielessä solmut päissä, putkessa kuvut päissä. Kuvateksti kertoo, mikä $v$ on ja mitä käyrä esittää. Kartta, arkki ja asettelu päivitetty. |
| 10.08 | toisesta päästä suljettu putki | viimeistelty | Kupu avoimessa päässä, solmu suljetussa: neljäsosa-aalto. |
| 10.09 | huojunta | viimeistelty | Käyrä ja verhokäyrä samoista kahdesta taajuudesta; $1/f_\text{H}$ maksimien välissä. |
| 10.10 | lähde lähestyy | viimeistelty | Nopeus oikealle, tiivistyneet rintamat, kaaret irti tiestä. |
| 10.11 | lähde loittonee | säilytetty | Rintamien välit laskettu samasta nopeussuhteesta kuin 10.10. |
| 10.12 | intensiteetti | viimeistelty | $A$ on taso kohtisuoraan etenemissuuntaa vastaan. |
| 10.13 | äänen intensiteettitaso | korjattu | Käyrä vain arvoilla $I > 0$, leikkaa nollan kohdassa $I_0$, piste $(10 I_0, 10\,\text{dB})$. |
| uusi | havaitsija liikkuu | lisätty | Dopplerin kolmas tapaus: rintamat tasavälein, havaitsijan nopeus $v_\text{H}$. |

## 11 Tasavirtapiirit ja sähköenergia

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 11.01 | sähkövirta | viimeistelty | Punaiset positiiviset varaukset irti johtimen reunoista, poikkileikkaus katkoviivalla, $\Delta Q$ aaltosulkeella. |
| 11.02 | johtimen resistanssi | säilytetty | $A$ osoittaa päätypintaan ohuella viivalla. |
| 11.03 | jännite vastuksen yli | viimeistelty | Nimi vaihdettu; plus ja miinus vastuksen päissä, $U$ mittaviivana, $I$ sivujohtimessa. |
| 11.04 | napajännite | säilytetty | Lisätty kulmakerroinkolmio ($-R_\text{s}$), koska ensimmäinen lista pyysi sen. |
| 11.05 | sarjaan kytketyt vastukset | säilytetty | $R_1$, $R_2$ irti vastuksista. |
| 11.06 | rinnan kytketyt vastukset | viimeistelty | Yhtenäiset kiskot, pisteet vain kahdessa haarautumispisteessä. |
| 11.07 | Kirchhoffin 1. laki | säilytetty | Nuolet irti johtimista, tunnukset haarojen päissä; yhtälö $I_1 = I_2 + I_3$ vastaa kuvaa. |
| 11.08 | Kirchhoffin 2. laki | viimeistelty | $E$, $U_1$, $U_2$, plusnapa, virran suunta ja kiertosuunta; yhtälö $E - U_1 - U_2 = 0$. |
| 11.09 | lampun sähköteho | korjattu | Johtimet ulottuvat lamppuun molemmin puolin; nimi vaihdettu. |
| 11.10 | vastuksen teho | viimeistelty | Aaltoviivat lämmölle, $I$ nuolena johdinta pitkin. Jaettu kuvan 13.10 kanssa. |
| 11.11 | sähköenergia | korvattu | Paristo pois: vakiojännitteen $(Q, U)$-suorakulmio, samat akselit kuin 12.07. |

## 12 Sähkökenttä ja kondensaattori

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 12.01 | varaus | korjattu | $Q = -4e$ pallon alla, $-e$ elektronin alla. |
| 12.02 | Coulombin voiman suuruus | viimeistelty | $r$ omana mittaviivanaan keskipisteiden välissä; voimat $-\overline{F}_E$ ja $\overline{F}_E$ yhtä pitkät. |
| 12.03 | jännite homogeenisessa sähkökentässä | viimeistelty | Levyt palkkeina, $d$ sisäpintojen välissä, kolme yhtä pitkää kenttänuolta plussasta miinukseen. |
| 12.04 | sähkökentän potentiaali | viimeistelty | Katkoviivat $V$-akselille, $V_A$, $V_B$ ja niiden erotus $U_{AB}$. |
| 12.05 | sähkökentän tekemä työ | korjattu | $U_{AB}$ mittaviivana levyistä erillään, haalea loppuasema, $\overline{F}_E$ oikealle. |
| 12.06 | levykondensaattorin kapasitanssi | säilytetty | $A$ osoittaa levyn sisäpintaan. |
| 12.07 | kondensaattorin energia | säilytetty | Samat akselit kuin 11.11. |
| 12.08 | läpilyöntijännite | viimeistelty | Nimi vaihdettu; $d$ sivumittana, $U_\text{max}$ navoissa, $E_\text{max}$ kipinän vieressä. |
| uusi | sähkökentän voimakkuus | lisätty | Voiman suunta positiiviseen ja negatiiviseen varaukseen. |

## 13 Magnetismi, induktio ja valo

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 13.01 | suoran virtajohtimen magneettivuon tiheys | säilytetty | Lisätty $r$ ja kentän tangentti. |
| 13.02 | pitkän käämin magneettivuon tiheys | viimeistelty | Laskettu kierukka (viisi kierrosta): etupuoli paksu, takapuoli ohut, virran suunta nuolilla; $\ell$ ja $N$. |
| 13.03 | hiukkaseen kohdistuva magneettinen voima | säilytetty | Ristit tasaisessa ruudukossa. |
| 13.04 | johtimeen kohdistuva magneettinen voima | säilytetty | Sama ruudukko kuin 13.03. |
| 13.05 | ympyräradan säde | viimeistelty | Plusmerkki hiukkasessa, $\overline{F}_\text{M}$ kohti keskipistettä, $r$ keskipisteestä kehälle, $\overline{B}$ radan ulkopuolella. |
| 13.06 | jännite vuon muutosnopeudesta | viimeistelty | Nimi vaihdettu; kolmion kärjet $\Phi(t)$-suoralla. |
| 13.07 | vaihtojännitteen huippuarvo | korjattu | Sivukuva: kenttä vaakasuoraan, käämin normaali ja kulma $\theta$ kentän ja normaalin välissä. |
| 13.08 | vaihtojännitteen tehollisarvo | viimeistelty | Nimi vaihdettu; $U_\text{eff}$ korkeudella $u_0/\sqrt{2}$. |
| 13.09 | muuntaja | korjattu | Ikkunallinen sydän, 3 ja 6 kierrosta, neljä vapaata päätä, vuo katkoviivana, $U_1$ ja $U_2$ napojensa välissä. |
| 13.10 | siirtojohdon häviöteho | säilytetty | Sama kuva kuin 11.10. |
| 13.11 | taittumislaki | korjattu | Ilma–vesi: 60° → 40,6° laskettuna; kulmat normaalista. |
| 13.12 | rajakulma | korjattu | Tiheämpi aine alla, rajakulma 48,8°, taittunut säde rajapintaa pitkin sen yläpuolella. |
| 13.13 | hilayhtälö | viimeistelty | $d$ vierekkäisten rakojen keskeltä keskelle, kulma keskisuunnasta. |
| 13.14 | valon polarisaatio | korvattu | Opettaja 2026-12-15: Malusin laki ei kuulu LOPS 2019:n sisältöön (FY7: ”valon polarisaatio kvalitatiivisesti”). $\cos^2$-käyrän tilalla ristikkäiset polarisaattorit: polarisoimaton valo, yksi värähtelysuunta ensimmäisen jälkeen, ei valoa toisen jälkeen. Laatikossa ei ole kaavaa. |
| uudet | Lenzin laki, aaltoliikkeen perusyhtälö | lisätty | Induktiovirran suunta; valon nopeus ja aallonpituus tyhjiössä ja aineessa. |

## 14 Kvantti-ilmiöt, ydin ja säteily

| Tunnus | Kuva nyt | Tila | Mitä tehtiin |
|---|---|---|---|
| 14.01 | valosähköinen ilmiö | korjattu | Fotoni päättyy metallin pintaan, elektronin rata alkaa samasta kohdasta. |
| 14.02 | emissio | viimeistelty | Suora siirtymä alas, fotoni aaltonuolena sivulle; nimi vaihdettu. |
| 14.03 | aktiivisuus | viimeistelty | Näyte, jossa ajassa $\Delta t$ hajonneet ytimet on rengastettu satunnaisista paikoista; renkaan selite $A\,\Delta t$, koko näyte $N$. |
| 14.04 | puoliintumisaika ja hajoamisvakio | viimeistelty | $N_0$ ja $N_0/2$ merkitty, leikkauskohta laskettu samasta eksponenttikäyrästä. |
| 14.05 | ydinreaktion massaero | korjattu | Kaksi pylvästä samasta nollatasosta, $\Delta m$ niiden välissä; pylväät katkaistu, koska ero on oikeasti alle prosentin. |
| 14.06 | ekvivalenttiannos | korjattu | Sama $D$ kahdelle säteilylajille, painotuskertoimet 20 ja 1, $H$ ruutuina. |
| 14.07 | heikennyslaki | säilytetty | Leveä nuoli sisään, kapea ulos. |
| 14.08 | pistemäinen lähde | viimeistelty | $r_1$ ja $r_2 = 2r_1$ lähteen keskeltä samaa sädettä pitkin; $\dot{H}$ nimetty annosnopeudeksi. |
| uudet | fotonin energia, absorptio, hajoamislaki, ytimen massavaje, absorboitunut annos | lisätty | Emissio ja absorptio erikseen; massavaje (ydin on osiaan kevyempi) ja reaktion massaero eri haaroissa; Bq, Gy ja Sv omissa laatikoissaan. |

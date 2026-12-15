# FY9-käsitekartat ja MAFY-taulukot: vertailu 2026-12-15

Opettajan pyyntö: tarkista, että kaavat ovat siinä muodossa kuin MAFY-taulukoissa, ja lisää, jos jotain oleellista
puuttuu (esimerkiksi tieto, että ominaislämpökapasiteetit löytyvät taulukosta).

Lähde: [mafytaulukot.fi](https://mafytaulukot.fi/), haettu 2026-12-15 (aineiston versio 1788220205). Verratut sivut:
Mekaniikan kaavoja, Termodynamiikan kaavoja, Aaltoliikkeen kaavoja, Sähköstatiikan kaavoja, Sähkömagnetismin kaavoja,
Virtapiirien kaavoja sekä Atomi-, säteily- ja ydinfysiikan kaavoja. Jokainen karttojen kaava on verrattu näiden sivujen
kaavaan käsin; vertailua ei ole tehty koneellisesti.

## 1. Korjattu MAFY-muotoon tällä kierroksella

| Kartta | Oli | Nyt | MAFY |
|---|---|---|---|
| 13 pääkäsite MAGNEETTIVUO | $\Phi = BA\cos\theta$ | $\Phi = AB_\perp = BA\cos\theta$ | magneettivuo $\Phi = AB_\perp$ ($B_\perp$ = pintaan nähden kohtisuora magneettivuon tiheys) |
| 14 ytimen massavaje | $E_\text{B} = \Delta m\,c^2$ | $E_\text{b} = \Delta m\,c^2$ | ytimen sidosenergia $E_b = \Delta m c^2$ |
| 11 sähköenergia | $W = UQ$ | $W = QU$ | sähkökentän tekemä työ $W = QU$ |
| 09 Newtonin gravitaatiolaki, kuvateksti | keskipisteiden välinen etäisyys | massakeskipisteiden välinen etäisyys | $r$ = kappaleiden massakeskipisteiden välinen etäisyys |

## 2. Kartassa eri muoto kuin MAFY:ssa, jätetty ennalleen

Nämä ovat opettajan aiemmin pyytämiä muotoja tai jakson tekstin muotoja. Päätös kuuluu opettajalle.

| Kartta | Kartassa | MAFY | Miksi kartassa näin |
|---|---|---|---|
| 03 voiman tekemä työ | $W = Fs\cos\alpha$ | $W = Fs$, $F$ = siirtymän suuntainen voima | opettaja 2026-12-15 (korjauskierros): ”Täsmennä työn yhtälö $W = Fs\cos\alpha$”; kuvateksti sanoo, että kuvassa $W = Fs$ |
| 08 työ | $W = F_\parallel s$ | $W = Fs$ | sama asia; $F_\parallel$ näyttää, mikä voima MAFY:n $F$ on |
| 03 keskiteho | $P_\text{ka} = \frac{\Delta E}{\Delta t}$ | teho $P = \frac{W}{\Delta t} = \frac{\Delta E}{\Delta t}$ | opettaja: keskiteho ja hetkellinen teho erikseen, keskiarvoindeksi |
| 05 kaasun tekemä laajenemistyö, hyötysuhde | $W_\text{k} = p\Delta V$, $\eta = \frac{W_\text{k}}{Q_1}$ | $W = p\Delta V$, $\eta = \frac{W}{Q_1} = \frac{Q_1 - Q_2}{Q_1}$ | opettaja: kaasun tekemän ja kaasuun tehdyn työn merkinnät erilleen; kuvateksti kertoo MAFY:n tunnuksen |
| 12 Coulombin voiman suuruus | $F_E = k\frac{\lvert Q_1 Q_2\rvert}{r^2}$ | $F_E = k\frac{Q_1 Q_2}{r^2}$ | opettaja: varausten tulon itseisarvo |
| 12 sähkökentän voimakkuus | $E = \frac{F_E}{\lvert Q\rvert}$ | $E = \frac{F_E}{Q}$ | opettaja (toinen tarkistus) |
| 13 hiukkaseen kohdistuva magneettinen voima | $F_\text{M} = \lvert Q\rvert vB_\perp$ | $F_M = QvB_\perp$ | opettaja: varauksen itseisarvo |
| 12 kondensaattorin energia | $W = \frac{1}{2}CU^2$ | $E = \frac{1}{2}CU^2$ | jakson teksti käyttää tunnusta $W$; kartassa $E$ on sähkökentän voimakkuus, ja $W = QU$ (kartta 11) ja $W = \frac{1}{2}QU$ ovat rinnakkain |
| 01 keskinopeus | $v_\text{k} = \frac{x_2 - x_1}{t_2 - t_1}$ | $\bar v_k = \frac{\Delta \bar x}{\Delta t}$ | opettaja: keskinopeus kahden pisteen kautta, erilleen hetkellisestä; MAFY-muoto on kartassa 06 |
| 09 normaalikiihtyvyys | nimi normaalikiihtyvyys | nimi keskeiskiihtyvyys | opettaja 2026-11-12: aina normaalikiihtyvyys |
| 04 lämpötila | $T = (\theta + 273{,}15)\ \text{K}$ | ei kaavaa (yksikkömuunnos) | opettaja (toinen tarkistus) |

Lyhennetyt muodot, joissa kartan kaava on osa MAFY:n kaavaa: 04 $Q = cm\Delta T$ (MAFY: $Q = C\Delta T = cm\Delta T$),
13 taittumislaki ilman jäsentä $= n_{12}$, 03 hyötysuhde kahdessa
laatikossa ($\frac{W_\text{a}}{W_\text{o}}$ ja $\frac{P_\text{a}}{P_\text{o}}$).

Ladonta: kartoissa sanalliset alaindeksit ovat pystykirjaimia ($E_\text{k}$, $v_\text{L}$), MAFY:ssa kursiivia ($E_k$, $v_L$).
Tunnukset ovat samat. Heilurin pituus on MAFY:ssa $\ell$ (Mekaniikan kaavoja) ja $l$ (Aaltoliikkeen kaavoja); kartoissa $l$.

## 3. Laatikon nimi eri kuin MAFY:n kaavan nimi

| Kartta | Kartassa | MAFY | Syy |
|---|---|---|---|
| 06 | nopeus vakiokiihtyvyydellä, paikka vakiokiihtyvyydellä | nopeus / paikka tasaisesti kiihtyvässä suoraviivaisessa liikkeessä | opettajan kuvalista 06.04 ja 06.05 |
| 11 | jännite vastuksen yli | jännitehäviö johtimessa | opettajan kuvalista 11.03 |
| 11 | lampun sähköteho | tehonkulutus johtimessa | opettajan kuvalista 11.09 |
| 13 | jännite vuon muutosnopeudesta | käämiin indusoituva jännite (ilman $N$:ää: induktiolaki) | opettajan kuvalista 13.06 |
| 13 | vaihtojännitteen huippuarvo, vaihtojännitteen tehollisarvo | generaattorissa käämiin indusoituvan sinimuotoisen vaihtojännitteen huippuarvo; sinimuotoisen vaihtojännitteen tehollinen arvo | opettaja: ”tehollisarvo”; pitkä nimi lyhennetty |
| 07, 08 | painovoima, potentiaalienergia | kappaleeseen vaikuttava painovoima Maan pinnalla; painovoimaan liittyvä potentiaalienergia maanpinnalla | lyhennetty |
| 11 | sarjaan / rinnan kytketyt vastukset | sarjaan / rinnan kytkettyjen vastusten kokonaisresistanssi | lyhennetty |
| 13 | johtimeen / hiukkaseen kohdistuva magneettinen voima, taittumislaki | suoraan johtimeen / varattuun hiukkaseen kohdistuva magneettinen voima, taittumislaki (Snellin laki) | lyhennetty |
| 10 | lähde lähestyy, lähde loittonee, havaitsija lähestyy | Dopplerin ilmiö, äänilähde liikkuu kohti havaitsijaa (ja kolme muuta) | lyhennetty; haaran lause sanoo ”Dopplerin ilmiössä” |
| 14 | puoliintumisaika ja hajoamisvakio | hajoamisvakio | opettaja: puoliintumisaika samaan kokonaisuuteen |

Termi: sanastossa ja jakson tekstissä on *läpilyöntilujuus*, MAFY:n taulukon nimi on *Eristeiden läpilyöntikestävyyksiä*.
Kartan 12 kuvateksti kertoo nyt molemmat sanat. Sanastoa ja jakson tekstiä ei ole muutettu.

## 4. Lisätyt taulukkovihjeet

Kuvateksti kertoo nyt, mistä MAFY-taulukosta arvo haetaan. Jokainen taulukko on avattu ja tarkistettu, että arvo on siinä
(esimerkiksi Kitkakertoimia: lepokitkakerroin $\mu_0$ ja liukukitkakerroin $\mu$; Aineiden olomuodon muutokset:
ominaissulamislämpö ja ominaishöyrystymislämpö):

| Kartta ja laatikko | Vihje |
|---|---|
| 03 palamisessa vapautuva lämpö | $H$: taulukko Polttoaineiden lämpöarvoja |
| 04 siirtynyt lämpömäärä | $c$: taulukko Ominaislämpökapasiteetteja |
| 04 höyrystymislämpö | $s$ ja $r$: taulukko Aineiden olomuodon muutokset |
| 07 liukukitka | $\mu$ ja $\mu_0$: taulukko Kitkakertoimia |
| 09 Newtonin gravitaatiolaki | $\gamma$: taulukko Luonnonvakiot |
| 11 johtimen resistanssi | $\rho$: taulukko Resistiivisyyksiä |
| 12 läpilyöntijännite | taulukossa nimellä läpilyöntikestävyys |
| 14 valosähköinen ilmiö | $W$ = irrotustyö: taulukko Irrotustöitä |
| 14 ekvivalenttiannos | $w_\text{R}$ = painotuskerroin taulukosta |

Vihjettä ei lisätty, koska kuvateksti on täynnä opettajan pyytämää sisältöä tai rivi ei mahdu 8 pt:n tulosteeseen:
tiheys (05, taulukko Tiheyksiä), lämpölaajenemiskertoimet (04; kuvateksti mainitsee taulukon lämpötilan),
taitekertoimet (13), suhteellinen permittiivisyys (12), äänen nopeus (10), isotooppien massat ja puoliintumisajat (14).

Kartan 03 kuvatekstistä jäi pois ”lämpöarvo (MJ/kg)” ja kartan 14 kuvatekstistä ”metallin ominaisuus”, jotta vihje mahtui.

## 5. MAFY:n kaavat, joita kartoissa ei ole

Kortteja ei ole lisätty (toisen tarkistuksen ohje).

**Lisätty olemassa oleviin laatikoihin (opettaja 2026-12-15: ”ju”):**

| Kartta ja laatikko | Lisätty kaava | Muu muutos laatikossa |
|---|---|---|
| 03 hetkellinen teho | $P = Fv$ | kuvateksti: ”$F$ = nopeuden suuntainen voima; kuvaajasta: lue $P_1 = P(t_1)$ käyrältä”. Pois jäi rivi ”$P(t_1) \approx \Delta E/\Delta t$, kun $\Delta t$ on hyvin lyhyt” (toinen tarkistus: ”Hetkellisen tehon kuvaan riittää Lue $P(t_1)$ käyrältä”). |
| 14 aktiivisuus | $A = A_0 e^{-\lambda t}$ | toinen kaavarivi; kuvateksti ennallaan, $A_0$ (alkuaktiivisuus) ei mahdu siihen |
| 14 fotonin energia | $p = \frac{E}{c} = \frac{h}{\lambda}$ | toinen kaavarivi; laatikon nimi on nyt ”fotonin energia ja liikemäärä” |

Loput ovat yhä opettajan päätettävissä.

**Jakson tekstissä on, kartassa ei:**

- Wienin siirtymälaki $\lambda_\text{max} = \frac{b}{T}$ (jakso `fy9-magnetismi-valo`); kartassa 13 on jo 16 laatikkoa.

**MAFY:ssa on, FY9-jaksojen kaavalistassa (`docs/fy9/kaavanimet.tsv`) ja kartoissa ei:**

- Mekaniikka: työperiaate $E_{k0} + W = E_k$; harmonisen värähtelijän potentiaalienergia
  $E_p = \frac{1}{2}kx^2$; Newtonin gravitaatiolain mukainen potentiaalienergia $E_p = -\gamma\frac{m_1 m_2}{r}$;
  keskivauhti; kulmanopeus, kierrosaika ja kierrostaajuus; massakeskipiste; tiheys ja noste;
  harmonisen värähtelijän paikka $x(t) = A\sin(2\pi f t + \varphi)$.
- Lämpöoppi: lämpökapasiteetti $C = cm$; Carnot’n hyötysuhde; jäähdytyskone ja lämpöpumppu; pinta-alan lämpölaajeneminen;
  yksiatomisen ideaalikaasun sisäenergia.
- Sähkö ja magnetismi: pistevarauksen sähkökentän voimakkuus ja potentiaali; kondensaattorit sarjaan ja rinnan;
  suoraan johtimeen indusoituva jännite $e = \ell vB\sin\alpha$; induktanssi, itseinduktio ja käämin energia;
  yhdensuuntaisten johdinten välinen voima; vaihtovirran tehollinen arvo.
- Aallot ja moderni fysiikka: Brewsterin ja Braggin lait; ytimen sidososuus $b = \frac{E_b}{A}$; hajoamisyhtälöt; Stefanin–Boltzmannin laki; de Broglien aallonpituus;
  vetyatomin energiatasot.

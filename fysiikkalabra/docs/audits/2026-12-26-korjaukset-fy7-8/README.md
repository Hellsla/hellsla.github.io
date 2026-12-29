# FY7 ja FY8: tarkistuksen 117.1 korjaukset (työjono 117.3)

Lähde: `docs/audits/2026-12-26-tarkistus/FY7-8.md` (#2156). Alla jokainen muutettu teksti kolmella kielellä. Kuvaparit (NYT | UUSI, 1280 ja 390 px) ovat tässä kansiossa.

## Opettajalle näytettävät

### P1-2 fy8-10-L3-05 d (vakiotehon oletus)

| Kohta | Kieli | Tiedosto (content/<kieli>/) | NYT (ennen) | UUSI |
|---|---|---|---|---|
| P1-2 | fi | `FY8/fy8-10/exercises/solutions.md`:766 | Vetyä kuluu miljardissa vuodessa vain $3{,}5\,\%$ varastosta, joten teho ei muutu vedyn vähenemisen vuoksi paljon ja vakiotehon oletus on tällä aikavälillä kohtuullinen. | Vetyä kuluu miljardissa vuodessa vain $3{,}5\,\%$ koko varastosta. Jos kaikki vety olisi käytettävissä, vakiotehon oletus olisi kohtuullinen. Jos fuusioon osallistuu vain ydin, esimerkiksi kymmenesosa tähden massasta, ytimen vedystä kuluu samassa ajassa noin $35\,\%$. Silloin teho ei todennäköisesti pysy samana, joten oletus on vain karkea arvio. |
| P1-2 | fi-easy | `FY8/fy8-10/exercises/solutions.md`:766 | Teho ei siis muutu paljon vedyn vähenemisen vuoksi, ja vakiotehon oletus on tällä aikavälillä kohtuullinen. | Jos kaikki vety olisi käytettävissä, vakiotehon oletus olisi kohtuullinen. Oletetaan, että vain ydin fuusioituu ja että ytimessä on kymmenesosa tähden massasta. Silloin ytimen vedystä kuluu noin $35\,\%$. Teho ei silloin todennäköisesti pysy samana. Oletus on siis vain karkea arvio. |
| P1-2 | en | `FY8/fy8-10/exercises/solutions.md`:796 | In a billion years only $3.5\,\%$ of the supply is used up, so the power does not change much because of the decrease in hydrogen, and the assumption of constant power is reasonable over this time span. | In a billion years only $3.5\,\%$ of the whole supply is used up. If all the hydrogen were available, the assumption of constant power would be reasonable. If only the core fuses, for example a tenth of the mass of the star, about $35\,\%$ of the hydrogen of the core is used up in the same time. The power then probably does not stay the same, so the assumption is only a rough estimate. |

### F1: fy7-10:n avauskuva (pilli)

Vedenalainen osa on piirretty samassa kulmassa kuin yläosa (noin 27° pystysuorasta, ennen noin 15°), sivuun siirrettynä pinnalla. Osa on hieman lyhyempi, ettei se osu lasin seinään. Muu kuva ja vaihtoehtoinen teksti ovat ennallaan. Kuvaparit: `F1-fy7-10-pilli-1280.png`, `-390.png`.

Sama kuvatiedosto `pics/fy7/fy7-10-hero.webp` on käytössä myös: fy7-10:n luvussa (fi, en, fi-easy) ja oppituntikalvoissa (`content/fi/FY7/fy7-10/kalvot.json`, `content/en/FY7/fy7-10/kalvot.json`).

## Raportin ulkopuolinen korjaus: fy8-12-L3-06, taulukon 5,0 MeV:n rivi

Tiedekatselmointi huomasi tämän samasta taulukosta kuin P2-20. Tarkistettu NIST XCOM -tietokannasta (ilman koherenttia sirontaa): vesi 0 / 91,6 / 8,4 %, lyijy 3,0 / 46,4 / 50,6 %. Kolme kieltä, `content/<kieli>/FY8/fy8-12/exercises/exercises.json`. Vastaukset eivät muutu.

| Sarake | NYT | UUSI |
|---|---|---|
| Vesi: valosähköinen / Compton / pari | 0 / 91 / 9 | 0 / 92 / 8 |
| Lyijy: valosähköinen / Compton / pari | 6 / 47 / 47 | 3 / 46 / 51 |

## Koordinaattorin lisäys: fy8-12-L2-09, vastausrivin yksikkö

Kentän yksikkö on min⁻¹, eikä kenttä tunnistanut painettua muotoa "pulssia/min". Koordinaattori pyysi korjauksen (ilmoitti: B 910, rivi B 1103).

| Kieli | NYT | UUSI |
|---|---|---|
| fi, fi-easy | $140\,\text{pulssia/min}$ | $140\,\text{min}^{-1}$ eli pulsseja minuutissa |
| en | $140\,\text{pulses/min}$ | $140\,\text{min}^{-1}$, that is, pulses per minute |

## Koordinaattorin lisäys: fy8-10-L3-05 d, viimeinen virke

| Kieli | NYT | UUSI |
|---|---|---|
| fi, fi-easy | …$3{,}5 \cdot 10^{18}\,\text{kg}$, on vain… | …$3{,}5 \cdot 10^{18}\,\text{kg}$ vuodessa, on vain… |
| en | …$3.5 \cdot 10^{18}\,\text{kg}$, is only… | …$3.5 \cdot 10^{18}\,\text{kg}$ in a year, is only… |

## Kaikki muut tekstimuutokset

| Kohta | Kieli | Tiedosto (content/<kieli>/) | NYT (ennen) | UUSI |
|---|---|---|---|---|
| P1-1 | fi-easy | `FY8/fy8-3/exercises/solutions.md`:247 | Lisäksi tason energia ei kasva luvun $n^2$ mukaan vaan pienenee: $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$ lähestyy nollaa, kun $n$ kasvaa. | Lisäksi tason energian itseisarvo ei kasva luvun $n^2$ mukaan vaan pienenee. Energia $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$ on negatiivinen, ja se nousee kohti nollaa, kun $n$ kasvaa. |
| P1-1 | fi | `FY8/fy8-3/exercises/solutions.md`:249 | Lisäksi tason energia ei kasva luvun $n^2$ mukaan vaan pienenee: $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$ lähestyy nollaa, kun $n$ kasvaa. | Lisäksi tason energian itseisarvo ei kasva luvun $n^2$ mukaan vaan pienenee: $E_n = -\tfrac{13{,}6\,\text{eV}}{n^2}$ on negatiivinen ja nousee kohti nollaa, kun $n$ kasvaa. |
| P1-1 | en | `FY8/fy8-3/exercises/solutions.md`:263 | In addition, the energy of a level does not grow as $n^2$ but decreases: $E_n = -\tfrac{13.6\,\text{eV}}{n^2}$ approaches zero as $n$ grows. | In addition, the absolute value of the energy of a level does not grow as $n^2$ but decreases: $E_n = -\tfrac{13.6\,\text{eV}}{n^2}$ is negative and rises towards zero as $n$ grows. |
| P2-1 | fi | `FY8/fy8-3/exercises/solutions.md`:148 | vain energiat ovat suurempia. | mutta energioiden itseisarvot ovat nelinkertaiset. |
| P2-1 | fi-easy | `FY8/fy8-3/exercises/solutions.md`:148 | Energiat ovat vain suurempia. | Energioiden itseisarvot ovat kuitenkin nelinkertaiset. |
| P2-1 | en | `FY8/fy8-3/exercises/solutions.md`:150 | only the energies are greater. | but the absolute values of the energies are four times as large. |
| P2-2 | fi-easy | `FY8/fy8-2/exercises/solutions.md`:401 | mutta kahden lähes yhtä suuren energian erotuksessa johtavat numerot kumoutuvat, joten erotus on varma vain kahden merkitsevän numeron tarkkuudella. | mikä muuttaa fotonin energiaa noin $0{,}02\,\text{eV}$, joten erotus on varma vain kahden merkitsevän numeron tarkkuudella. |
| P2-2 | fi | `FY8/fy8-2/exercises/solutions.md`:403 | mutta kahden lähes yhtä suuren energian erotuksessa johtavat numerot kumoutuvat, joten erotus on varma vain kahden merkitsevän numeron tarkkuudella. | mikä muuttaa fotonin energiaa noin $0{,}02\,\text{eV}$, joten erotus on varma vain kahden merkitsevän numeron tarkkuudella. |
| P2-2 | en | `FY8/fy8-2/exercises/solutions.md`:423 | but subtracting two nearly equal energies loses leading digits, so the difference is secure to two significant figures only. | which changes the energy of a photon by about $0.02\,\text{eV}$, so the difference is secure to two significant figures only. |
| P2-2 | fi-easy | `FY8/fy8-2/exercises/solutions.md`:427 | koska lähes yhtä suurten energioiden erotuksessa johtavat numerot kumoutuvat ja lukuvirhe näkyy jo kolmannessa numerossa | koska muutaman nanometrin lukuvirhe muuttaa erotusta noin $0{,}02\,\text{eV}$, joten jo toinen desimaali on epävarma |
| P2-2 | fi | `FY8/fy8-2/exercises/solutions.md`:429 | koska lähes yhtä suurten energioiden erotuksessa johtavat numerot kumoutuvat ja lukuvirhe näkyy jo kolmannessa numerossa | koska muutaman nanometrin lukuvirhe muuttaa erotusta noin $0{,}02\,\text{eV}$, joten jo toinen desimaali on epävarma |
| P2-2 | en | `FY8/fy8-2/exercises/solutions.md`:449 | because subtracting two nearly equal energies loses leading digits and a reading error of a few nanometres already affects the third figure | because a reading error of a few nanometres changes the difference by about $0.02\,\text{eV}$, so the second decimal is already uncertain |
| P2-3 | fi | `FY8/fy8-4/exercises/solutions.md`:246 | Aallonpituuden muutokset tunnetaan noin $0{,}01\,\text{pm}$:n tarkkuudella, joten kolme merkitsevää numeroa on perusteltu. | Pisteet poikkeavat suorasta enintään noin $0{,}04\,\text{pm}$. Viiden pisteen sovituksesta tuloksen epävarmuus on noin $0{,}02\,\text{pm}$, joten kolme merkitsevää numeroa on perusteltu. |
| P2-3 | fi-easy | `FY8/fy8-4/exercises/solutions.md`:246 | Aallonpituuden muutokset tunnetaan noin $0{,}01\,\text{pm}$:n tarkkuudella, joten kolme merkitsevää numeroa on perusteltu. | Pisteet poikkeavat suorasta enintään noin $0{,}04\,\text{pm}$. Viiden pisteen sovituksesta tuloksen epävarmuus on noin $0{,}02\,\text{pm}$, joten kolme merkitsevää numeroa on perusteltu. |
| P2-3 | en | `FY8/fy8-4/exercises/solutions.md`:260 | The changes in wavelength are known to about $0.01\,\text{pm}$, so three significant figures are justified. | The points lie at most about $0.04\,\text{pm}$ from the line. With a fit to five points the uncertainty of the result is about $0.02\,\text{pm}$, so three significant figures are justified. |
| P2-4 | fi | `FY8/fy8-6/exercises/solutions.md`:481 | $\Delta U = 0{,}095\,\text{V}$, kaksi merkitsevää numeroa, koska erotus on pieni ero kahden kolmenumeroisen jännitteen välillä. | $\Delta U \approx 0{,}10\,\text{V}$. Suoralta luettu jännite $2{,}80\,\text{V}$ tunnetaan sadasosien tarkkuudella, joten myös erotus ilmoitetaan sadasosien tarkkuudella (laskimen tulos $0{,}095\,\text{V}$). |
| P2-4 | fi-easy | `FY8/fy8-6/exercises/solutions.md`:484 | $\Delta U = 0{,}095\,\text{V}$, kaksi merkitsevää numeroa, koska erotus on pieni ero kahden kolmenumeroisen jännitteen välillä. | $\Delta U \approx 0{,}10\,\text{V}$. Jännite $2{,}80\,\text{V}$ luetaan suoralta sadasosien tarkkuudella. Siksi myös erotus ilmoitetaan sadasosien tarkkuudella (laskimen tulos $0{,}095\,\text{V}$). |
| P2-4 | en | `FY8/fy8-6/exercises/solutions.md`:545 | $\Delta U = 0.095\,\text{V}$, two significant figures because it is a small difference between two three-figure voltages. | $\Delta U \approx 0.10\,\text{V}$. The voltage read from the line, $2.80\,\text{V}$, is known to hundredths of a volt, so the difference is also given to hundredths (calculator result $0.095\,\text{V}$). |
| P2-5 | fi | `FY8/fy8-7/exercises/exercises.json`:100 | saapuva fotoni osuu useammin viritettyyn kuin perustilassa olevaan atomiin | saapuva fotoni osuu useammin ylemmällä kuin alemmalla lasertasolla olevaan atomiin |
| P2-5 | en | `FY8/fy8-7/exercises/exercises.json`:100 | an incoming photon hits an excited atom more often than an atom in the ground state | an incoming photon hits an atom on the upper laser level more often than an atom on the lower one |
| P2-5 | fi-easy | `FY8/fy8-7/exercises/exercises.json`:100 | saapuva fotoni osuu useammin viritettyyn atomiin kuin perustilassa olevaan | saapuva fotoni osuu useammin ylemmällä lasertasolla olevaan atomiin kuin alemmalla lasertasolla olevaan |
| P2-6 | fi | `FY8/fy8-9/exercises/solutions.md`:440 | $70{,}9\,\text{s}$, kolme merkitsevää numeroa, koska pulssimäärät ovat annettuja arvoja ja tulosta käytetään vain noin $2\,\%$:n tarkkuudella. | noin $71\,\text{s}$, kaksi merkitsevää numeroa kuten pulssimäärässä $58$ ($70{,}9$ käy myös). Pulssimäärän $58$ satunnaisvaihtelu on noin $\sqrt{58} \approx 8$ pulssia, joten puoliintumisajan epävarmuus on noin $\pm 5\,\text{s}$. |
| P2-6 | fi-easy | `FY8/fy8-9/exercises/solutions.md`:442 | $70{,}9\,\text{s}$, kolme merkitsevää numeroa, koska pulssimäärät ovat annettuja arvoja ja tulosta käytetään vain noin $2\,\%$:n tarkkuudella. | noin $71\,\text{s}$. Vastauksessa on kaksi merkitsevää numeroa kuten pulssimäärässä $58$. Myös $70{,}9$ käy. Pulssimäärä $58$ vaihtelee satunnaisesti noin $\sqrt{58} \approx 8$ pulssia. Siksi puoliintumisajan epävarmuus on noin $\pm 5\,\text{s}$. |
| P2-6 | en | `FY8/fy8-9/exercises/solutions.md`:452 | $70.9\,\text{s}$, three significant figures, since the counts are given values and the result is only used to within about $2\,\%$. | about $71\,\text{s}$, two significant figures like the count $58$ ($70.9$ is also accepted). The random variation of the count $58$ is about $\sqrt{58} \approx 8$ counts, so the uncertainty of the half-life is about $\pm 5\,\text{s}$. |
| P2-7 | fi | `FY8/fy8-10/exercises/solutions.md`:170 | Elektronin massa on tuhannesosia atomimassayksiköstä | Elektronin massa on noin puoli tuhannesosaa atomimassayksiköstä |
| P2-7 | fi-easy | `FY8/fy8-10/exercises/solutions.md`:170 | Elektronin massa on tuhannesosia atomimassayksiköstä | Elektronin massa on noin puoli tuhannesosaa atomimassayksiköstä |
| P2-7 | en | `FY8/fy8-10/exercises/solutions.md`:172 | The mass of the electron is thousandths of an atomic mass unit | The mass of the electron is about half a thousandth of an atomic mass unit |
| P2-8 | fi | `FY8/fy8-10/exercises/solutions.md`:448 | , vertailuarvo $\tfrac{E_\text{B}}{A} = 7{,}07\,\text{MeV}$ | (poistettu) |
| P2-8 | fi-easy | `FY8/fy8-10/exercises/solutions.md`:448 | , vertailuarvo $\tfrac{E_\text{B}}{A} = 7{,}07\,\text{MeV}$ | (poistettu) |
| P2-8 | en | `FY8/fy8-10/exercises/solutions.md`:466 | , reference value $\tfrac{E_\text{B}}{A} = 7.07\,\text{MeV}$ | (poistettu) |
| P2-9 | fi | `FY8/fy8-10/exercises/solutions.md`:538 | Siksi massan ja energian ekvivalenssi näkyy käytännössä vain ydinreaktioissa, joissa massavaje on lähes prosentti. | Siksi massan muutos havaitaan käytännössä vasta ydinreaktioissa: uraanin fissiossa massa pienenee noin $0{,}1\,\%$ ja vedyn fuusiossa heliumiksi noin $0{,}7\,\%$. |
| P2-9 | fi-easy | `FY8/fy8-10/exercises/solutions.md`:538 | Siksi massan ja energian ekvivalenssi näkyy käytännössä vain ydinreaktioissa, joissa massavaje on lähes prosentti. | Siksi massan muutos havaitaan käytännössä vasta ydinreaktioissa: uraanin fissiossa massa pienenee noin $0{,}1\,\%$ ja vedyn fuusiossa heliumiksi noin $0{,}7\,\%$. |
| P2-9 | en | `FY8/fy8-10/exercises/solutions.md`:560 | This is why the equivalence of mass and energy shows in practice only in nuclear reactions, where the mass defect is almost one per cent. | This is why the change of mass is noticed in practice only in nuclear reactions: in the fission of uranium the mass decreases by about $0.1\,\%$ and in the fusion of hydrogen into helium by about $0.7\,\%$. |
| P2-10 | fi | `FY8/fy8-11/exercises/solutions.md`:601 | kuten ydinreaktioissa | kuten raskaiden ytimien fissiossa |
| P2-10 | fi-easy | `FY8/fy8-11/exercises/solutions.md`:605 | kuten ydinreaktioissa | kuten raskaiden ytimien fissiossa |
| P2-10 | en | `FY8/fy8-11/exercises/solutions.md`:627 | as in nuclear reactions | as in the fission of heavy nuclei |
| P2-11 | fi-easy | `FY8/fy8-12/exercises/solutions.md`:432 | Ionisaatioon tarvitaan $10\,\text{eV}$ tai enemmän | Ionisaatioon tarvitaan suuruusluokkaa $10\,\text{eV}$ |
| P2-11 | fi | `FY8/fy8-12/exercises/solutions.md`:434 | yksikään ionisaatioon tarvittava energia ($10\,\text{eV}$ tai enemmän) ei ole lähelläkään tätä | ionisaatioon tarvittava energia (suuruusluokkaa $10\,\text{eV}$) on satojatuhansia kertoja suurempi |
| P2-11 | en | `FY8/fy8-12/exercises/solutions.md`:448 | nowhere near the $10\,\text{eV}$ or more that ionization needs | nowhere near the energy that ionization needs, which is of the order of $10\,\text{eV}$ |
| P2-12 | fi | `FY8/fy8-13/exercises/exercises.json`:66 | ja gray ja sievert kertovat, kuinka paljon energiaa kudokseen absorboituu massaa kohti. | kun taas gray kertoo, kuinka paljon energiaa kudokseen absorboituu massaa kohti, ja sievert painottaa sitä säteilylajin ja kudoksen mukaan. |
| P2-12 | en | `FY8/fy8-13/exercises/exercises.json`:66 | and gray and sievert tell how much energy is absorbed in tissue per unit mass. | whereas gray tells how much energy is absorbed in tissue per unit mass, and sievert weights it by the type of radiation and the tissue. |
| P2-12 | fi-easy | `FY8/fy8-13/exercises/exercises.json`:66 | Gray ja sievert kertovat, kuinka paljon energiaa kudokseen absorboituu massaa kohti. | Gray kertoo, kuinka paljon energiaa kudokseen absorboituu massaa kohti. Sievert ottaa huomioon myös säteilylajin ja kudoksen. |
| P2-13 | fi | `FY8/fy8-14/exercises/solutions.md`:487 | $t = 330\,\text{min}$ eli $5{,}5\,\text{h}$, kolme merkitsevää numeroa kuten luetussa puoliintumisajassa. | $t \approx 330\,\text{min}$ eli noin $5{,}5\,\text{h}$, kaksi merkitsevää numeroa, koska puoliintumisajan lukutarkkuus on noin $5\,\text{min}$. |
| P2-13 | fi-easy | `FY8/fy8-14/exercises/solutions.md`:487 | $t = 330\,\text{min}$ eli $5{,}5\,\text{h}$, kolme merkitsevää numeroa kuten luetussa puoliintumisajassa. | $t \approx 330\,\text{min}$ eli noin $5{,}5\,\text{h}$, kaksi merkitsevää numeroa, koska puoliintumisajan lukutarkkuus on noin $5\,\text{min}$. |
| P2-13 | en | `FY8/fy8-14/exercises/solutions.md`:504 | $t = 330\,\text{min}$, that is $5.5\,\text{h}$, three significant figures like the half-life read from the graph. | $t \approx 330\,\text{min}$, that is about $5.5\,\text{h}$, two significant figures, because the half-life is read to about $5\,\text{min}$. |
| P2-14 | fi | `FY8/fy8-14/exercises/solutions.md`:416 | {1{,}5157} | {1{,}5156} |
| P2-14 | fi | `FY8/fy8-14/exercises/solutions.md`:416 | {0{,}9174} | {0{,}9173} |
| P2-14 | fi | `FY8/fy8-14/exercises/solutions.md`:416 | 1{,}3236 = 12{,}11\,\text{mm} | 1{,}3234 = 12{,}11\,\text{mm} |
| P2-14 | fi-easy | `FY8/fy8-14/exercises/solutions.md`:416 | {1{,}5157} | {1{,}5156} |
| P2-14 | fi-easy | `FY8/fy8-14/exercises/solutions.md`:416 | {0{,}9174} | {0{,}9173} |
| P2-14 | fi-easy | `FY8/fy8-14/exercises/solutions.md`:416 | 1{,}3236 = 12{,}11\,\text{mm} | 1{,}3234 = 12{,}11\,\text{mm} |
| P2-14 | en | `FY8/fy8-14/exercises/solutions.md`:424 | {1.5157} | {1.5156} |
| P2-14 | en | `FY8/fy8-14/exercises/solutions.md`:424 | {0.9174} | {0.9173} |
| P2-14 | en | `FY8/fy8-14/exercises/solutions.md`:424 | 1.3236 = 12.11\,\text{mm} | 1.3234 = 12.11\,\text{mm} |
| P2-15 | fi | `FY8/fy8-16/exercises/solutions.md`:485 | kuten aallonpituuksissa $434{,}0\,\text{nm}$ ja $449{,}3\,\text{nm}$ | kuten aallonpituuksien erotuksessa $15{,}3\,\text{nm}$ |
| P2-15 | fi-easy | `FY8/fy8-16/exercises/solutions.md`:489 | kuten aallonpituuksissa $434{,}0\,\text{nm}$ ja $449{,}3\,\text{nm}$ | kuten aallonpituuksien erotuksessa $15{,}3\,\text{nm}$ |
| P2-15 | en | `FY8/fy8-16/exercises/solutions.md`:507 | as in the wavelengths $434.0\,\text{nm}$ and $449.3\,\text{nm}$ | as in the difference of the wavelengths, $15.3\,\text{nm}$ |
| P2-16 | fi | `FY8/fy8-1/exercises/solutions.md`:468 | &= 3{,}875 \cdot 10^{-7}\,\text{m} \\ | &= 3{,}87499 \cdot 10^{-7}\,\text{m} \\ |
| P2-16 | fi-easy | `FY8/fy8-1/exercises/solutions.md`:468 | &= 3{,}875 \cdot 10^{-7}\,\text{m} \\ | &= 3{,}87499 \cdot 10^{-7}\,\text{m} \\ |
| P2-16 | fi | `FY8/fy8-1/exercises/solutions.md`:469 | &= 387{,}5\,\text{nm} | &= 387{,}499\,\text{nm} |
| P2-16 | fi-easy | `FY8/fy8-1/exercises/solutions.md`:469 | &= 387{,}5\,\text{nm} | &= 387{,}499\,\text{nm} |
| P2-16 | en | `FY8/fy8-1/exercises/solutions.md`:490 | &= 3.875 \cdot 10^{-7}\,\text{m} \\ | &= 3.87499 \cdot 10^{-7}\,\text{m} \\ |
| P2-16 | en | `FY8/fy8-1/exercises/solutions.md`:491 | &= 387.5\,\text{nm} | &= 387.499\,\text{nm} |
| P2-17 | fi | `FY8/fy8-4/exercises/solutions.md`:348 | joten $p_\text{e} = 1{,}575 \cdot 10^{-23} | joten $p_\text{e} = 1{,}5748 \cdot 10^{-23} |
| P2-17 | fi-easy | `FY8/fy8-4/exercises/solutions.md`:348 | joten $p_\text{e} = 1{,}575 \cdot 10^{-23} | joten $p_\text{e} = 1{,}5748 \cdot 10^{-23} |
| P2-17 | en | `FY8/fy8-4/exercises/solutions.md`:376 | $p_\text{e} = 1.575 \cdot 10^{-23} | $p_\text{e} = 1.5748 \cdot 10^{-23} |
| P2-18 | fi-easy | `FY8/sovella/solutions.md`:96 | 0{,}8953 = 98{,}5\,\text{W} | 0{,}8953 = 98{,}48\,\text{W} |
| P2-18 | fi | `FY8/sovella/solutions.md`:100 | 0{,}8953 = 98{,}5\,\text{W} | 0{,}8953 = 98{,}48\,\text{W} |
| P2-18 | en | `FY8/sovella/solutions.md`:118 | 0.8953 = 98.5\,\text{W} | 0.8953 = 98.48\,\text{W} |
| P2-19 | fi-easy | `FY8/sovella/solutions.md`:76 | Vastauksessa on kaksi merkitsevää numeroa, koska polttoaineen massassa on kaksi. | Vastauksessa on kaksi merkitsevää numeroa, koska lämpöteho on likiarvo. |
| P2-19 | fi | `FY8/sovella/solutions.md`:80 | kaksi merkitsevää numeroa kuten polttoaineen massassa. | kaksi merkitsevää numeroa, koska lämpöteho on ilmoitettu likiarvona. |
| P2-19 | en | `FY8/sovella/solutions.md`:92 | two significant figures like the mass of the fuel. | two significant figures, because the thermal power is given as an approximate value. |
| P2-20 | fi | `FY8/fy8-12/exercises/exercises.json` | 16 / 84 | 13 / 87 |
| P2-20 | en | `FY8/fy8-12/exercises/exercises.json` | 16 / 84 | 13 / 87 |
| P2-20 | fi-easy | `FY8/fy8-12/exercises/exercises.json` | 16 / 84 | 13 / 87 |
| P2-20 | fi-easy | `FY8/fy8-12/exercises/solutions.md`:503 | Compton $84\,\%$ | Compton $87\,\%$ |
| P2-20 | fi | `FY8/fy8-12/exercises/solutions.md`:505 | Compton $84\,\%$ | Compton $87\,\%$ |
| P2-20 | en | `FY8/fy8-12/exercises/solutions.md`:527 | Compton $84\,\%$ | Compton $87\,\%$ |
| Toleranssi | fi | `FY8/fy8-13/exercises/exercises.json (fy8-13-L2-10 tolerance)` | 0.04 | 0.07 |
| Toleranssi | en | `FY8/fy8-13/exercises/exercises.json (fy8-13-L2-10 tolerance)` | 0.04 | 0.07 |
| Toleranssi | fi-easy | `FY8/fy8-13/exercises/exercises.json (fy8-13-L2-10 tolerance)` | 0.04 | 0.07 |
| Toleranssi | fi | `FY8/fy8-14/exercises/exercises.json (fy8-14-L2-08 tolerance)` | 0.06 | 0.11 |
| Toleranssi | en | `FY8/fy8-14/exercises/exercises.json (fy8-14-L2-08 tolerance)` | 0.06 | 0.11 |
| Toleranssi | fi-easy | `FY8/fy8-14/exercises/exercises.json (fy8-14-L2-08 tolerance)` | 0.06 | 0.11 |
| Toleranssi | fi | `FY8/fy8-14/exercises/exercises.json (fy8-14-L2-09 tolerance)` | 0.04 | 0.05 |
| Toleranssi | en | `FY8/fy8-14/exercises/exercises.json (fy8-14-L2-09 tolerance)` | 0.04 | 0.05 |
| Toleranssi | fi-easy | `FY8/fy8-14/exercises/exercises.json (fy8-14-L2-09 tolerance)` | 0.04 | 0.05 |

## Kuvat

| Kohta | Kuva | Muutos | Näkyy myös |
|---|---|---|---|
| F2 | fy8-5 `levels-n4` | 3p-merkintä omien laatikoidensa alle, irti siirtymänuolesta (puhelimella oikea puoli törmäsi 3d-merkintään) | fy8-5:n tehtävät |
| F3 | fy7-13 `geometry` | d-merkintä kahden tulevan säteen väliin, ilman taustalaatikkoa | fy7-13:n luku |
| F4 | fy7-14 heijastusvaihtoehdot (8 kuvaa) | kerrosten nimet 6 yksikköä kehyksen sisäpuolelle | fy7-14:n tehtävät |
| F5 | fy8-12 `vaimeneminen` | «alumiini» käyrän yläpuolelle | fy8-12:n luku |
| F6 | fy8-8 `shifts` | γ silmukkanuolen ulkopuolelle | fy8-8:n luku |
| F7 | fy8-11 `sidosenergia` | ¹²C käyrän alapuolelle | fy8-11:n luku, tehtävät ja tutkimus; `units/fy9-moderni`, `FY9/pankki/fy9-moderni` |
| F8 | fy7-2 `spectrometer`, FY7 Sovella `s1-implanter` | magneettivuon tiheyden merkintä 6 yksikköä sisemmäs | fy7-2:n luku ja kalvot; FY7 Sovella s1 |
| F9 | FY8-kokeen `k2-lines` | «+0,11 V» ylemmäs irti katkoviivoista. «−0,32 V» ei peittänyt katkoviivaa, joten sitä ei siirretty | FY8-koe |

## Poikkeamat raportin ehdotuksista

- P2-14: raportin viimeinen luku `12{,}10` jätettiin ennalleen `12{,}11`, koska sivulla näkyvä tulo $9{,}147 \cdot 1{,}3234 = 12{,}105$ pyöristyy opiskelijan laskimessa 12,11:een. Muut kolme numeroa korjattiin.
- P2-20: tarkistettu NIST XCOM -tietokannasta (vesi, 0,05 MeV): valosähköinen 0,02725 cm²/g, Compton 0,1803 cm²/g, koherentti 0,01936 cm²/g. Ilman koherenttia sirontaa 13,1 % ja 86,9 %, joten 13 ja 87 vahvistuivat.
- fy8-12-L3-07: toleranssia ei muutettu (`templates/virhe.js` hyväksyy aina 2 %).
- F9: vain «+0,11 V» siirretty (ks. yllä).

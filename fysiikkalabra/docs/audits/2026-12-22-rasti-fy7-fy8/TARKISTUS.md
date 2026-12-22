# FY7–FY8: rastitekstien erillinen tarkistus (2026-12-22)

Tarkistajan raportti työntekijälle. Opettaja ei ole hyväksynyt näitä tekstejä.

**Checked:** all 367 ticks (FY7 183, FY8 184) against task statements and model solutions. 153 are own or split texts; the other 214 are unchanged shared keys, checked for fit. I changed no files in the source tree.

**Sums:** computed by script, every part and task total is unchanged. FY7 has 168 to 183 ticks and FY8 172 to 184 (15 + 12 splits). The quoted "current" texts (fi, en, fi-easy) and the "ennallaan" details match the source exactly.

## Real problems

### A. Requirement lost, weakened or wrong

| task / part | lang | problem | exact replacement |
|---|---|---|---|
| fy7-k4 d, d2 tick 1 | all | "neliön mukaan" dropped | fi: Kirjoitin, että samalla teholla suurempi jännite pienentää virtaa ja että johdon häviöteho $RI^2$ pienenee virran neliön mukaan. / en: I wrote that at the same power a higher voltage means a smaller current and that the line loss $RI^2$ falls with the square of the current. / fi-easy: Kirjoitin, että suurempi jännite pienentää virtaa. Häviöteho $RI^2$ pienenee virran neliön mukaan. |
| fy8-s4 a1 | all | "Neutron decay releases energy" is lost, and it is the task's main question | fi: Laskin, että neutronin massa on $0{,}782\,\tfrac{\text{MeV}}{c^2}$ suurempi kuin protonin ja elektronin yhteensä, ja kirjoitin, että neutronin hajoaminen vapauttaa energiaa mutta protonin muuttuminen neutroniksi vaatisi sitä. / en: I calculated that the neutron mass exceeds proton plus electron by $0.782\,\tfrac{\text{MeV}}{c^2}$ and wrote that neutron decay releases energy, while turning a proton into a neutron would need energy. / fi-easy: Laskin, että neutroni on $0{,}782\,\tfrac{\text{MeV}}{c^2}$ raskaampi kuin protoni ja elektroni yhteensä. Kirjoitin, että neutronin hajoaminen vapauttaa energiaa. Protonin muuttuminen neutroniksi vaatisi energiaa. |
| fy8-s1 c3 | all | Asks for a comparison with the time between collisions, which neither the task nor the model gives. "moni atomi" and "tiheämmässä ilmassa" are lost | fi: Kirjoitin, että ylemmän tason elinaika $0{,}7\,\text{s}$ on niin lyhyt, että moni atomi ehtii lähettää vihreän fotonin ennen törmäystä myös tiheämmässä ilmassa. / en: I wrote that the upper level's lifetime, $0.7\,\text{s}$, is so short that many atoms emit a green photon before a collision even in denser air. / fi-easy: Kirjoitin, että elinaika $0{,}7\,\text{s}$ on lyhyt. Moni atomi ehtii lähettää vihreän fotonin ennen törmäystä, vaikka ilma on tiheämpää. |
| fy8-s1 d3 | all | Stricter than now: "laskee tai perustelee" became calculation only | fi: Näytin laskulla tai rajan $1110\,\text{nm}$ avulla, että $1500\,\text{nm}$:n fotonin energia on pienempi kuin $1{,}12\,\text{eV}$. / en: I showed, by calculation or with the $1110\,\text{nm}$ limit, that a $1500\,\text{nm}$ photon has less than $1.12\,\text{eV}$. / fi-easy: Näytin laskulla tai rajan $1110\,\text{nm}$ avulla, että $1500\,\text{nm}$:n fotonin energia on alle $1{,}12\,\text{eV}$. |
| fy8-k2 d, both ticks | all | The required justification of the effect on the slope (and h) is only in detail, and the two ticks overlap. A wrong direction still earns at most 1 p with this split | Tick 1. fi: Nimesin virhelähteen, joka siirtää pisteitä mallin $\tfrac{hf}{e}$ alapuolelle. / en: I named a source of error that moves the points below the model $\tfrac{hf}{e}$. / fi-easy: Nimesin virhelähteen, joka siirtää pisteitä mallin $\tfrac{hf}{e}$ alapuolelle. Tick 2. fi: Kirjoitin, miten virhe vaikuttaa suoran kulmakertoimeen ja siten $h$:n arvoon. / en: I wrote how the error affects the slope of the line and so the value of $h$. / fi-easy: Kirjoitin, miten virhe vaikuttaa kulmakertoimeen ja $h$:n arvoon. |
| fy8-k6 e, e1 tick 1 | all | Requires the background term, but the model gives full points for $\sqrt N$ alone | fi: Laskin nettopulssien hajonnan pulssimäärien neliöjuuren avulla. / en: I calculated the scatter of the net count using the square root of the counts. / fi-easy: Laskin nettopulssien hajonnan neliöjuuren avulla. Detail: $\sqrt{870 + 80} \approx 31$; myös $\sqrt{870} \approx 29{,}5$ hyväksytään. |
| fy8-s2 b4 (shared `reasonableness`) | all | The key asks only for a comparison with a familiar value. The task's second question, the Pu-238 share, drops out (a missing 12th exception) | fi: Laskin, kuinka suuri osa generaattorin plutoniumista on plutonium-238:aa (noin $83\,\%$), ja tarkistin, että osuus on alle $100\,\%$. / en: I calculated what fraction of the generator's plutonium is plutonium-238 (about $83\,\%$) and checked that it is below $100\,\%$. / fi-easy: Laskin, kuinka suuri osa plutoniumista on plutonium-238:aa (noin $83\,\%$). Tarkistin, että osuus on alle $100\,\%$. |
| fy8-k3 d, d2 (shared `uncertainty`) | all | With "suuruus ja mistä se tulee", the same 3.5 % answer ticks both d1 and d2. The scatter about the curve is not asked | fi: Vertasin pisteiden poikkeamia käyrästä hajontaan $\sqrt{N}$ (noin $10$–$30$ pulssia). / en: I compared the deviations of the points from the curve with the scatter $\sqrt{N}$ (about $10$–$30$ pulses). / fi-easy: sama kuin fi. ($\sqrt{88} \approx 9$, $\sqrt{803} \approx 28$. The current detail says $10$–$20$.) |
| fy8-s3 c2 | all | The "far point" option repeats c1 (statistics), so the second source can be skipped | fi: Nimesin satunnaisvaihtelun lisäksi toisen epävarmuuden syyn, esimerkiksi etäisyyden lukemisen lähellä lähdettä, ja kirjoitin, miten se vaikuttaa pulssitaajuuteen. / en: Besides random variation I named another cause of uncertainty, for example reading the distance near the source, and wrote how it affects the count rate. / fi-easy: Nimesin satunnaisuuden lisäksi toisen syyn, esimerkiksi etäisyyden lukemisen. Kirjoitin, miten se vaikuttaa pulssitaajuuteen. |
| fy7-k6 d, d2 tick 2 | all | "Another factor" repeats the assumptions ticks in d1 (for example a price change) | fi: Vertasin laitteiden käyttöikää takaisinmaksuaikaan tai otin huomioon jännitehäviön tai eristyksen ja turvallisuuden kustannukset. / en: I compared the service life of the equipment with the payback time, or took into account the voltage drop or the costs of insulation and safety. / fi-easy: Vertasin laitteiden käyttöikää takaisinmaksuaikaan. Tai otin huomioon jännitehäviön tai eristyksen ja turvallisuuden hinnan. |
| fy7-s5 d, d3 | all | The reason for choosing second order (the angle difference grows) is lost | fi: Ehdotin toista kertalukua, koska siinä kulmaero kasvaa noin $0{,}14^\circ$:een, ja kirjoitin, että lisäksi tarvitaan tarkempi goniometri tai tiheämpi hila. / en: I suggested the second order, where the angle difference grows to about $0.14^\circ$, and wrote that a better goniometer or a finer grating is also needed. / fi-easy: Ehdotin toista kertalukua, koska kulmaero kasvaa noin $0{,}14^\circ$:een. Lisäksi tarvitaan tarkempi goniometri tai tiheämpi hila. |
| fy7-s5 e, e2 | all | "larger for violet" lacks "than for red" | fi and fi-easy: ...taitekerroin on violetille suurempi kuin punaiselle, joten violetti taittuu eniten. / en: ...a larger refractive index for violet than for red, so violet is refracted most. |
| fy8-k5 d, d2 | all | Physics: the electron is not the standing wave, its wave function is | fi: Kirjoitin, että ytimen ympärille rajoitetun elektronin aaltofunktio on seisova aalto, jolle sopivat vain tietyt tilat. / en: I wrote that the wave function of an electron confined around the nucleus is a standing wave that only certain states fit. / fi-easy: Kirjoitin, että elektronin aaltofunktio on seisova aalto. Vain tietyt tilat sopivat. |

### B. "Näkyvästi" lost in the `graph_read` own texts

| task | exact replacement |
|---|---|
| fy7-k2 b2, fy7-k7 b2 | fi: Määritin kulmakertoimen kahdesta kaukana toisistaan olevasta suoran pisteestä, jotka kirjoitin tai merkitsin näkyviin, tai laskentaohjelman sovituksella, jonka tuloksen kirjoitin. / en: I determined the slope from two points on the line far apart, which I wrote down or marked, or with a software fit whose result I wrote down. / fi-easy: Määritin kulmakertoimen kahdesta kaukana olevasta suoran pisteestä ja kirjoitin pisteet näkyviin. Tai käytin tietokoneen sovitusta ja kirjoitin tuloksen. |
| fy8-k6 c1 | fi: Määritin kulmakertoimen kahdesta kaukana toisistaan olevasta suoran pisteestä, jotka kirjoitin näkyviin, tai luin vaimennuskertoimen sovitteen eksponentista ja kirjoitin sovitteen näkyviin. / en: I determined the slope from two far-apart points on the line, which I wrote down, or read the attenuation coefficient from the exponent of a fit that I wrote down. / fi-easy: Määritin kulmakertoimen kahdesta kaukana olevasta pisteestä ja kirjoitin ne. Tai luin kertoimen sovitteesta ja kirjoitin sovitteen. |
| fy8-s3 b4 | fi: Määritin suoran ja $r$-akselin leikkauskohdan jatkamalla suoran akselille tai laskemalla kahdesta kaukana toisistaan olevasta suoran pisteestä ja jätin suoran jatkeen tai pisteet näkyviin. / en: I found where the line crosses the $r$ axis by extending it or by calculating from two far-apart points on it, and left the extension or the points visible. / fi-easy: Määritin, missä suora leikkaa $r$-akselin. Jatkoin suoraa tai laskin kahdesta kaukana olevasta pisteestä. Jätin tämän näkyviin. |
| fy8-k3 b, b1 tick 1 | fi: Määritin kuvaajalta ajan, jossa lukumäärä puolittuu (esimerkiksi $800 \to 400$), ja merkitsin lukukohdat näkyviin. / en: I read from the graph the time in which the number halves (for example $800 \to 400$) and marked the reading points. / fi-easy: Luin kuvaajasta puoliintumisajan, esimerkiksi $800 \to 400$. Merkitsin kohdat näkyviin. |

### C. Requirement moved from the tick into *(detail)*, so it can be ticked without doing it
Delete the moved sentence from detail when adopting these.

| task | exact replacement |
|---|---|
| fy7-s1 a2 | fi/fi-easy: Kirjoitin, että magneettinen voima on kohtisuorassa nopeutta ja kenttää vastaan ja osoittaa ylöspäin, sähköinen voima alaspäin. Voimat ovat yhtä suuret, koska ioni kulkee suoraan tasaisella nopeudella. / en: I wrote that the magnetic force is perpendicular to velocity and field and points up, the electric force points down, and they are equal because the ion travels straight at constant velocity. |
| fy7-s2 d3 | fi/fi-easy: Kirjoitin, että toinen osa ei pidä tarkasti: kun valo on pois, käämissä ei kulje virtaa, mutta pyörrevirrat metalliosissa jarruttavat vähän. / en: I wrote that the second part is not exactly true: with the light off no current flows in the coil, but eddy currents in the metal parts still brake a little. |
| fy7-s3 d3 | fi/fi-easy: Kirjoitin, että virta pienenee samassa suhteessa kuin jännite kasvaa ja häviö riippuu virran neliöstä. Paksumpi johdin pienentää häviötä vain pinta-alan suhteessa. / en: I wrote that the current falls as the voltage rises and the loss depends on current squared, while a thicker conductor reduces the loss only in proportion to its area. |
| fy7-s4 b3 | Add to the tick. fi/fi-easy: Kirjoitin myös, että huoneenlämpöinen kappale ei hehku, koska sen spektrissä ei käytännössä ole näkyvää valoa. / en: I also wrote that an object at room temperature does not glow because its spectrum has practically no visible light. |
| fy7-s4 c1 | fi/fi-easy: Kirjoitin, että valo taittuu päätypinnalla kulmaan $\beta$ ja sivupinnan tulokulma on $90^\circ - \beta$, koska pinnat ovat kohtisuorassa. / en: I wrote that the light refracts to $\beta$ at the end face and meets the side at $90^\circ - \beta$, because the surfaces are perpendicular. |
| fy7-s4 e3 | fi/fi-easy: Kirjoitin, että $2nd = 1000\,\text{nm} = 2 \cdot 500\,\text{nm}$, joten vihreä vahvistuu. Kalvo ei ole väärä, vaan suunniteltu infrapunalle. / en: I wrote that $2nd = 1000\,\text{nm} = 2 \cdot 500\,\text{nm}$, so green is reinforced; the film is not wrong but designed for the infrared. |
| fy7-k3 d, d2 | fi/fi-easy: Kirjoitin, että liikettä vastustava magneettinen voima tekee negatiivista työtä ja vetävän voiman työ muuttuu sähköenergiaksi. / en: I wrote that the opposing magnetic force does negative work and the work of the pulling force becomes electrical energy. |
| fy8-s2 c3 (also "ja" became "tai") | fi/fi-easy: Hylkäsin koboltti-60:n, koska sen gammasäteily vaatisi raskaan suojan ja vaurioittaisi elektroniikkaa, kun taas alfahiukkaset pysähtyvät polttoaineeseen. / en: I rejected cobalt-60 because its gamma radiation would need heavy shielding and damage the electronics, whereas alpha particles stop in the fuel. |
| fy8-s2 c4 | fi/fi-easy: Kirjoitin, että alfasäteily ei läpäise kuorta mutta plutonium on elimistössä vaarallista. Siksi polttoaineen pitää pysyä kapseleissa myös onnettomuudessa. / en: I wrote that alpha radiation does not get through the shell but plutonium is dangerous inside the body, so the fuel must stay in its capsules even in an accident. |
| fy8-s5 b1 | fi/fi-easy: Kirjoitin, että uraani-235:tä on vähän, koska se fissioituu helposti hitaalla neutronilla ja juuri sitä kului. / en: I wrote that there is little uranium-235 because slow neutrons fission it easily, so it is what was used up. |
| fy8-s2 e1, fy8-s3 c3 (smaller) | Append the reason to the tick. e1: ", koska aktiivisuus pysyy vuoden likimain vakiona" / "because the activity stays about constant over the year". c3: "Kirjoitin, että pidempi aika pienentää suhteellista vaihtelua." / "I wrote that a longer time reduces the relative variation." |

### D. Language and translation mismatches

| task | lang | problem and replacement |
|---|---|---|
| fy7-s2 c1 | en | ...the faster the magnets pass the coil and **the faster** the flux changes. |
| fy7-k5 d, d2 tick 1 | fi-easy | Loses adjacent slits and the maximum: Kirjoitin, että ensimmäisen kertaluvun maksimissa vierekkäisistä raoista tulevien aaltojen matkaero on yksi aallonpituus. |
| fy7-k6 a6 detail | fi-easy | "neliöllisesti" dropped: Häviö on virran neliön mukaan $30$ kertaa pienempi. |
| fy8-k5 b, b1 tick 1 | fi-easy | "täsmälleen" dropped: ...jonka energia on täsmälleen kahden tason erotus. |
| fy8-k4 d, d2 tick 2 | fi-easy | Strong interaction dropped: Kirjoitin, että ytimien pitää päästä vahvan vuorovaikutuksen kantaman päähän. Siihen tarvitaan korkea lämpötila. |
| fy8-k7 c, c1 tick 2 | fi-easy | "vähintään" and equal momentum dropped: Kirjoitin, että siksi fotoneja syntyy vähintään kaksi. Ne lähtevät vastakkaisiin suuntiin yhtä suurella liikemäärällä. |
| fy8-k4 d, d1 tick 1 | all | Number list is unreadable. fi: Vertasin sidosenergioita nukleonia kohti (helium $7{,}07\,\text{MeV}$, deuterium $1{,}11\,\text{MeV}$, tritium $2{,}83\,\text{MeV}$) ja kirjoitin, että helium on tiukemmin sidottu. en and fi-easy the same way. |
| fy7-k2 a4 and fy8-k2 a4, tick 2 | fi-easy | Not first person past: Piirsin suoran kaikkien virhepalkkien läheltä. |
| fy7-s2 d2, fy7-k3 b2, fy8-s1 c1, fy8-s1 d4, fy8-s5 d4, fy8-k2 c1 | en | Literal `\'` in the text; replace with `'`. |

## Splits at the top of the file
- **Accept:** fy8-k3 b (second halving), fy8-k4 b, fy8-k7 e, fy7-k6 d (two assumptions; fix d2 as above).
- **fy7-k5 b:** accept, but tick 1 prescribes one method. Better: "Arvioin kullekin kertaluvulle nanometreinä, paljonko $\pm 2\,\text{mm}$ muuttaa hilaväliä." / "For each order I estimated in nanometres how much $\pm 2\,\text{mm}$ changes the grating spacing."
- **fy8-k3 a:** weak split. Tick 2 (800) follows automatically from tick 1, and "sileä, alaspäin kupera" is lost. Better tick 2: "Piirsin sileän, alaspäin kuperan käyrän, joka alkaa noin arvosta $800$ (tai $\ln N$ -kuvaajaan suoran)." / "I drew a smooth, downward-convex curve starting at about $800$ (or a line on a $\ln N$ graph)."
- **fy8-k6 e, fy8-k2 d:** change as in table A.
- **fy7-k3 c1 and fy7-k6 a2:** these drop "symbolein ennen sijoittamista". Acceptable, since the equations need no rearranging.

## The 11 exceptions against the new shared wordings
| exception | own text still needed? |
|---|---|
| graph_read: fy7-s2 a1, fy7-s4 a1, fy7-k4 a1 | Yes. There is no line, only a period or peak. |
| graph_read: fy7-s5 b1 | **No.** The origin is a point on the line, so the shared text fits. The own text drops "näkyvästi" and excludes two other far-apart points, which the model accepts. |
| graph_read: fy8-s3 b4 | Yes. The intercept can be read directly (use table B). |
| graph_read: fy7-k2 b2, fy7-k7 b2, fy8-k6 c1 | Yes, because a software fit is accepted (use table B). |
| error_sources: fy7-s4 d2, fy7-k7 c3, fy8-s3 c2 | Yes. The shared text still demands several sources, each with a direction. Use table A for s3 c2. |

## Unsure
- The shared `units_precision` text asks for a unit on unitless answers (fy8-s4 b3, fy8-k7 a3, and percentages). This belongs to 50.2.
- fy7-k6 c: no tick explicitly asks for the payback time; it appears only in c3's detail, as now.
- fy8-k4 b: a student using the binding-energy route, which the model accepts, cannot tick either b2 split.
- fy8-s3 c: "which point is more uncertain" is not clearly credited by any tick, as now.
- fy8-k7 e tick 2: the remaining fraction of C-11 at 4.5 h would also be a valid calculation, but the tick requires the TBq amount.
- I did not check the "Avoimet" branches beyond the source tree you gave me.

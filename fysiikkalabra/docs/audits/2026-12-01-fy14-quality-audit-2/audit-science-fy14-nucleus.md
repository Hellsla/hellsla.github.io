VERDICT: PASS
CONTENT-HASH: 476b716cdaff8142

Auditointi (täysi), kierros 1, fy14-nucleus (en). Hash `units.py hash` alussa ja lopussa sama. `practice.py hash` antaa tyhjän sisällön hashin `e3b0c44298fc1c14`: Sovella-tehtäväsarjaa (`sovella/tasks.json`) ei ole, joten arvioin jakson tekstit (unit.md, inquiry.json, teacher.md, unit.json) ja Isotope Builderin datan ja koodin.

## Blocking
Ei yhtään.

## Polish
1. **Minor (B), syy-seuraussuhde.** Kohde: unit.md, "The force that holds the nucleus", viimeinen kappale. Näyttö: "Neutrons add attraction without adding repulsion. This is why light stable nuclei have $N \approx Z$ …". Coulomb-perustelu selittää sen, miksi raskaat ytimet tarvitsevat ylimääräisiä neutroneja, mutta ei sitä, miksi kevyillä on $N \approx Z$ eikä enemmän neutroneja. Korjaus: esimerkiksi "In light nuclei the repulsion is small, so $N \approx Z$ is enough; too many neutrons make a nucleus unstable too ($\beta^-$ decay)."
2. **Minor (B), simulaation teksti.** Kohde: builderin tehtävä "2 protons, no neutrons" vs. `assets/units/fy14/fx/isotopes.js` ja `nuclides.json`. Näyttö: datassa ei ole avainta `2-0`, joten builder näyttää "Not in our table … or nobody has made it yet" ja lisäksi "… usually turn a proton into a neutron ($\beta^+$ decay) or lose a proton", kun tehtävän done-teksti sanoo oikein, ettei ydin ole sidottu. Diprotoni ei hajoa $\beta^+$-hajoamisella. Korjaus: lisää karttaan `"2-0": "unbound: falls apart at once"` (sama muoto kuin `3-0`). Samantapainen huomio: H-4…H-7 näkyvät merkinnällä "Radioactive" ja $\beta^-$-vihjeellä, vaikka ne hajoavat neutronia emittoimalla ("usually" lieventää; C/B).
3. **Minor, prosessi.** Paketin deterministinen tarkistus epäonnistuu, koska `tasks.json` puuttuu. Jakson Sovella-portti ei siis ole arvioitavissa; tämä ei ole fysiikkavirhe.

## Checked
Laskin kaikki luvut uudelleen omalla skriptilläni (`scratchpad/fy14nu.py`): $m_p/m_e = 1836$ ($m_n/m_e = 1839$, "about" ok), alfahiukkasen ja elektronin massasuhde $7294 \approx 7300$, Coulombin voima $57.68\ \text{N}$ (vastaus $57.7$, toleranssi kattaa pyöristyksen $58$), mistake-arvot $1.15 \cdot 10^{-13}$ ($/r$) ja $5.77 \cdot 10^{-29}$ (fm muuntamatta), $F_C/F_G = 1.24 \cdot 10^{36}$, $a \approx 3.5 \cdot 10^{28}\ \text{m/s}^2$. Esimerkki: $56^{1/3} = 3.826$, $R = 4.59\ \text{fm}$, $\rho = 2.29 \cdot 10^{17}\ \text{kg/m}^3$ (sekä atomin että ytimen massa pyöristyvät arvoon $9.29 \cdot 10^{-26}\ \text{kg}$), $\rho/\rho_\text{Fe} = 2.9 \cdot 10^{13}$, teelusikallinen $1.1 \cdot 10^{12}\ \text{kg}$. $N/Z$-taulukko (1.15, 1.40, 1.49, 1.54) ja lyijyn mistakes (2.54, 0.65), $N - Z = 44$, U-235 $N = 143$, O-17 $N = 9$. Ranges-kuvan asteikko on mittakaavassa ($46\ \text{px/fm}$: $0.7$, $2.5$ ja $9.2\ \text{fm}$ oikeissa kohdissa). Stadion-vertaus ("few mm") ja ytimen koko $10^{-15}\text{–}10^{-14}\ \text{m}$ ovat oikein. Jokaisessa monivalinnassa on täsmälleen yksi oikea vaihtoehto ja oikea palaute. Mallivastaukset, historialliset tiedot (Rutherford 1911/1917–20, Chadwick 1932, Todd/Soddy 1913), puoliintumisajat ($12.3\ \text{a}$, $5700\ \text{a}$) ja datan stabiilisuusmerkinnät (Pb-208, Bi-209 radioaktiivinen) ovat linjassa keskenään.

## Scores
- 1 Fysiikan ja matematiikan oikeellisuus: **4** (kaikki luvut toistuvat; kaksi pientä B-huomiota, ei väärää kuvaa)
- 6 Kokeellinen päättely, fysiikan osuus: **5** (taulukon data on NUBASE2020:n mittausdataa ja merkitty niin; malli ja päätelmä tukevat dataa)

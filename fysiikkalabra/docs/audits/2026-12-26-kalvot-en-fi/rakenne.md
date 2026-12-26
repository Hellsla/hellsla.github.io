# FI ja EN: kalvorakenteiden vertailu

Tuotettu komennolla `python scripts/kalvot_parit.py --report <tiedosto>`; ei muokata käsin. Parit tehdään dian
tunnisteella, lohkot paikan ja allekirjoituksen (laji, paljastusvaihe, kuva, pituus) mukaan ja tekstit tarkistetaan
kaavojen samuudella.

- Lukuja, joilla on suomi: **128**, englanti: **128**, molemmat: **128**.
- Vain toinen kieli: ei yhtään.
- Dioja (molemmilla kielillä): **1967**; dian tunniste ja järjestys samat kaikissa: **kyllä**.
- Lukuja, joiden EN+FI-esitys syntyy sellaisenaan: **115** / 128.
- Lukuja, joissa on kohta, joka pitää ensin ratkaista (`stops`): **13**.

## Kohdat, jotka estävät parituksen

18 kohtaa, 13 luvussa.

- `FY2/fy2-3` `esim1`: left 1: other formulas: 'A television has a power of $80\\,\\text{W}$, and it is on for $4.0\\,\\text{h}$ a day for $30$ days.' / 'Television teho on $80\\,\\text{W}$, ja se on päällä $4{,}0\\,\\text{h}$ vuorokaudessa $30\\,\\text{vrk}$ ajan.'
- `FY2/fy2-3` `esim2`: left 1: other formulas: 'A coffee maker has a power of $900\\,\\text{W}$, and it is used for $8.0\\,\\text{min}$ a day for $30$ days. Electricity costs $20\\,\\text{c/kWh}$.' / 'Kahvinkeittimen teho on $900\\,\\text{W}$, ja sitä käytetään $8{,}0\\,\\text{min}$ vuorokaudessa $30\\,\\text{vrk}$ ajan. Sähkön hinta on $20\\,\\text{snt/kWh}$.'
- `FY4/fy4-11` `kaava`: right 1: block ('fig', False, 'kalvo/tv', 0) in English, ('fig', False, 'fy4-11/tv', 0) in Finnish
- `FY4/fy4-15` `hyotysuhde`: left 1: other formulas: '**Efficiency** is the ratio of the output power to the input power ($P_\\text{a}$: output power, $P_\\text{o}$: input power; $W$ likewise for work):' / '**Hyötysuhde** on antotehon ja ottotehon suhde:'
- `FY5/fy5-5` `miksi`: left 2: other formulas: 'The same force, about ${n:omena-F:2}\\,\\text{N}$, acts on the $0.20\\,\\text{kg}$ apple and on the Earth.' / 'Sama voima, noin ${n:omena-F:3}\\,\\text{N}$, vaikuttaa $0{,}20\\,\\text{kg}$:n omenaan ja Maahan.'
- `FY5/fy5-11` `diffraktio`: left 3: other formulas: '$b \\gg \\lambda$: almost straight, bends only at the edges.' / '$b$ monta $\\lambda$:aa: lähes suora, kaartuu vain reunoilta.'
- `FY5/fy5-11` `diffraktio`: left 5: other formulas: 'An obstacle narrower than $\\lambda$ leaves hardly any shadow, a much wider one a sheltered region.' / 'Aallonpituutta kapeampi este ei juuri jätä varjoa. Paljon leveämmän taakse jää suojaisa alue.'
- `FY5/fy5-15` `loppu`: left 3: other formulas: 'A logarithmic scale compresses the range to readings of about $0\\text{–}120\\,\\text{dB}$.' / 'Logaritminen asteikko tiivistää välin noin lukemiin $0$–$120\\,\\text{dB}$.'
- `FY7/fy7-1` `esim1`: left 1: other formulas: "The horizontal component of the Earth's field is $14\\,\\mu\\text{T}$. A magnet is brought east of the compass, south pole $\\text{S}$ towards the compass. The needle turns $30^\\circ$ towards the east. In the figure $\\text{P}$ is north." / 'Maan kentän vaakakomponentti on $14\\,\\mu\\text{T}$. Kompassin itäpuolelle tuodaan magneetti, etelänapa $\\text{S}$ kompassia kohti. Neula kääntyy $30^\\circ$ itään.'
- `FY7/fy7-2` `ratk2`: left 7: other formulas: '$v = {n:c_v5:3} \\cdot 10^{5}\\,\\text{m/s}$ and $m \\approx {n:c_u:3}\\,\\text{u}$ $(\\text{C-12})$' / '$v = {n:c_v5:3} \\cdot 10^{5}\\,\\text{m/s}$ ja $m \\approx {n:c_u:3}\\,\\text{u}$ (C-12)'
- `FY7/fy7-7` `huippu`: left 7: other formulas: '$N$ turns, $B$ flux density, $A$ area, $f$ rotation frequency. One pole pair: voltage frequency $f$, $T = \\tfrac{1}{f}$.' / '$N$ kierrokset, $B$ vuontiheys, $A$ pinta-ala, $f$ pyörimistaajuus. Yksi napapari: $T = \\tfrac{1}{f}$.'
- `FY8/fy8-6` `led`: right 1: block ('fig', False, 'kalvo/bands', 0) in English, ('fig', False, 'fy8-6/vyot', 0) in Finnish
- `FY8/fy8-6` `spektrit`: right 1: block ('fig', False, 'kalvo/spectra', 0) in English, ('fig', False, 'fy8-6/spektrit', 0) in Finnish
- `units/fy9-aallot` `aani`: left 4: other formulas: 'When the distance changes, $f \\neq f_0$.' / 'Liikkuva lähde tai kuulija: kuultu taajuus poikkeaa lähteen taajuudesta, kun etäisyys muuttuu.'
- `units/fy9-liike` `virhe-radasta`: left 2: block ('p', True, None, 0) in English, ('p', 'v', None, 0) in Finnish
- `units/fy9-liike` `virhe-etumerkki`: left 2: block ('p', True, None, 0) in English, ('p', 'v', None, 0) in Finnish
- `units/fy9-liike` `virhe-laki`: left 2: block ('p', True, None, 0) in English, ('p', 'v', None, 0) in Finnish
- `units/fy9-voimat` `rajanopeus`: left: 3 blocks in English, 4 in Finnish

## Erot, jotka generaattori hoitaa

195 kohtaa, 29 luvussa.

- `box`: 177
- `cols`: 10
- `words inside a formula`: 8

Muut kuin laatikon nimi (`box`, asetettu vain toisessa kielessä):

- `FY1/fy1-8` `raportti`: cols: 'c55' in English, 'c46' in Finnish
- `FY2/fy2-1` `lajit`: cols: None in English, 'c46' in Finnish
- `FY2/fy2-3` `ratk1`: words inside a formula: []
- `FY3/fy3-5` `esim1`: cols: 'c64' in English, 'c46' in Finnish
- `FY3/fy3-5` `kooste`: cols: 'c64' in English, 'c46' in Finnish
- `FY3/fy3-6` `tasapaino`: words inside a formula: []
- `FY3/fy3-6` `ratk`: words inside a formula: []
- `FY3/fy3-13` `esim`: cols: 'c64' in English, '' in Finnish
- `FY4/fy4-4` `jarrutus`: words inside a formula: ['kN taaksepäin']
- `FY4/fy4-4` `kuorma`: words inside a formula: [' on pienempi']
- `FY5/fy5-8` `ratk1`: words inside a formula: ['(Newtonin III laki)']
- `FY6/fy6-15` `esim`: cols: 'c55' in English, 'c46' in Finnish
- `FY6/fy6-15` `vvs`: cols: 'c46' in English, 'c64' in Finnish
- `FY6/fy6-16` `kolmivaihe`: words inside a formula: ['(yksi vaihe)']
- `FY6/fy6-16` `kolmivaihe`: words inside a formula: ['(kolme vaihetta)']
- `FY6/fy6-16` `ryhma`: cols: 'c55' in English, 'c46' in Finnish
- `FY7/fy7-9` `wien`: cols: '' in English, 'c46' in Finnish
- `FY7/fy7-14` `ehdot`: cols: '' in English, 'c46' in Finnish

## Avainsanat eri tavalla lihavoitu (tarkistetaan käsin laajennuksessa)

27 kohtaa, 21 luvussa.

- `FY1/fy1-4` `lineaarinen`: ['directly-proportional'] / []: 'If the constant term is zero, the quantities are **directly proportional**: doubling $x$ doubles $y$.'
- `FY1/fy1-4` `pysahdy-k`: ['speed'] / ['velocity']: 'In a distance–time graph the slope is the **speed**.'
- `FY1/fy1-4` `merkki`: ['speed'] / ['velocity']: 'Distance–time graph: the slope is the **speed**.'
- `FY1/fy1-5` `tasainen`: ['speed'] / ['velocity']: '**Speed** tells you how far the object travels in one second.'
- `FY3/fy3-3` `lopuksi`: ['speed'] / ['velocity']: 'Use the words **temperature**, **speed** and **collisions**.'
- `FY3/fy3-4` `saanto`: ['perpendicular'] / []: 'The force caused by pressure is **perpendicular** to the surface.'
- `FY3/fy3-5` `merkit`: ['positive'] / []: 'Energy transferred **into the system** is **positive**:'
- `FY3/fy3-5` `merkit`: ['negative'] / []: 'Energy transferred **out** is **negative**:'
- `FY3/fy3-5` `eristetty`: ['work'] / []: 'A closed system into which, or out of which, no energy is transferred as **heat** or as **work**.'
- `FY3/fy3-5` `eristetty`: [] / ['remains-constant']: 'Its total energy **stays constant**.'
- `FY3/fy3-15` `kooste`: [] / ['conserved']: 'Energy is **conserved**: waste heat does not disappear.'
- `FY4/fy4-7` `nelio`: ['mass'] / []: '$E_\\text{k}$ is proportional to the **mass** and to the **square of the speed**.'
- `FY4/fy4-8` `merkit`: [] / ['conserved']: 'When $W = 0$, the mechanical energy is **conserved**.'
- `FY5/fy5-7` `varahtely`: ['displacement'] / []: 'The **displacement** $x$ is the distance from the equilibrium position, with a sign.'
- `FY5/fy5-8` `pari`: ['spring'] / []: 'The stretching force $\\overline{F}_\\text{v}$ acts on the **spring**.'
- `FY5/fy5-10` `saanto`: ['speed'] / ['velocity']: 'The **speed** $v$ of a wave is determined by the **medium**. In a taut rope it is greater than in a slack one.'
- `FY5/fy5-11` `rintama`: ['perpendicular'] / []: 'A **ray** shows the direction of travel. It is **perpendicular** to the wavefront.'
- `FY6/fy6-10` `hankaus`: ['negative', 'positive'] / []: 'The balloon gets a **negative** charge and the wool an equal **positive** charge.'
- `FY6/fy6-13` `energia`: ['electric-field'] / []: '$W$ is the energy ($\\text{J}$). It is in the **electric field** between the plates.'
- `FY7/fy7-4` `voima`: ['perpendicular'] / []: 'The force $\\qf{\\overline{F}}$ is **perpendicular** to both the current and the magnetic field $\\overline{B}$.'
- `FY7/fy7-5` `vuo`: ['perpendicular'] / []: 'When the field is **perpendicular** to the plane of the loop:'
- `FY7/fy7-5` `tanko`: ['perpendicular'] / []: 'Uniform field; velocity, rod and field mutually **perpendicular**.'
- `FY8/fy8-1` `ennuste`: ['negative'] / []: 'The zinc plate is charged **negative**, so the leaves of the electroscope are apart.'
- `units/fy9-kaasut` `paine`: ['perpendicular'] / []: 'The force caused by pressure is **perpendicular** to the surface.'
- `units/fy9-liike` `kaksi-toimintoa`: ['negative'] / []: 'Area below the time axis is **negative** displacement.'
- `units/fy9-magnetismi-valo` `kentta`: ['perpendicular'] / []: 'The force is **perpendicular** to the velocity (or current) and to the field.'
- `units/fy9-sahkokentta` `kentta`: ['negative', 'positive'] / []: 'On a **positive** charge the force points along the field, on a **negative** charge against it.'

# Energy production, the environment and climate change

> **Why** does the way we produce electricity decide how much carbon dioxide ends up in the atmosphere, even though the electricity from a socket at home is always the same?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: in the middle a house that gets its electricity along a power line. On the left a coal power plant whose chimney sends dark smoke into a grey sky; on the right wind turbines under a clear sky. There is a socket in the wall of the house." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy2/fy2-8-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea
The Sun warms the ground by radiating energy to it, as visible light and near-infrared radiation. The atmosphere lets most of this radiation through. The warm ground sends energy back into space as thermal radiation, and the **greenhouse gases** in the atmosphere absorb it. The most important ones are water vapour, carbon dioxide $\text{CO}_2$ and methane $\text{CH}_4$. They radiate the energy out again in all directions, so part of it returns to the ground.

So greenhouse gases let sunlight through but slow down the escape of thermal radiation. The ground stays warmer than it would be without them. If we calculate the temperature at which the Earth would radiate into space as much energy as it receives from the Sun, with no thermal radiation held back by the atmosphere, we get about $-18\,{}^\circ\text{C}$. This calculation is called a simple radiative balance model, and the temperature it gives is the effective radiating temperature. The mean temperature of the ground is about $+15\,{}^\circ\text{C}$. The difference shows how much the **greenhouse effect** matters. The value $-18\,{}^\circ\text{C}$ should not, however, be read as an exact prediction of the surface temperature if the greenhouse gases were removed, because clouds and ice cover, for example, would change too. The natural greenhouse effect keeps the Earth habitable, because without it the water in the oceans would be frozen.

```pysahdy
What lets greenhouse gases keep the ground warm even though they let sunlight pass through?
---
They slow down the escape of the thermal radiation the ground emits, and they radiate part of the energy back down to the ground.
```

<svg data-fig="greenhouse" viewBox="0 0 600 440" role="img" aria-label="Schematic diagram, not to scale: the greenhouse effect. The Sun&#x27;s radiation (orange arrow), visible light and near-infrared, passes mostly through the atmosphere and warms the ground. The warm ground sends thermal radiation upwards (red arrows), and the greenhouse gases of the atmosphere absorb it. The gases radiate the energy out again: part returns down to the ground and part escapes into space. The thickness of the arrows illustrates direction, not exact energies." style="max-width:100%;font-size:24px">
  <image href="pics/fy2/fy2-8-greenhouse.webp" x="-1.3" y="-1.3" width="603" height="449.7" preserveAspectRatio="none"/>
  <foreignObject x="173" y="175.5" width="290" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{atmosphere (greenhouse gases)}$</div></foreignObject>
  <foreignObject x="230" y="389.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{ground}$</div></foreignObject>
  <foreignObject x="12" y="277.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{solar}$</div></foreignObject>
  <foreignObject x="12" y="307.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{radiation}$</div></foreignObject>
  <foreignObject x="312" y="285.5" width="90" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{thermal}$</div></foreignObject>
  <foreignObject x="312" y="315.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{radiation}$</div></foreignObject>
  <foreignObject x="488" y="275.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{back}$</div></foreignObject>
  <foreignObject x="488" y="305.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{down}$</div></foreignObject>
  <foreignObject x="288" y="97.5" width="150" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{into space}$</div></foreignObject>
</svg>

The problem is that the effect is getting stronger. When people add carbon dioxide and methane to the atmosphere, thermal radiation escapes more slowly and the mean temperature of the Earth rises. This long-term change is called **climate change**. Weather is the state of the atmosphere at a given moment and place; climate is the long-term average and variation of weather in an area, usually over at least thirty years. The concentration of carbon dioxide in the atmosphere has grown from about $280\,\text{ppm}$ (before industrialisation) to about $424\,\text{ppm}$ (global mean in 2024, WMO Greenhouse Gas Bulletin 2025). Even so, carbon dioxide is less than half a part per thousand of the air. A small share is enough, because nitrogen and oxygen, the main gases of the air, hardly absorb thermal radiation: it is the few greenhouse gas molecules that decide how easily thermal radiation escapes.

The graph shows annual means from the Mauna Loa measuring station at five-year intervals (NOAA); the dashed line is the pre-industrial level.

<svg data-fig="co2" viewBox="0 0 600 440" role="img" aria-label="Graph: the carbon dioxide concentration of the atmosphere at the Mauna Loa measuring station from 1960 to 2020 at five-year intervals. The concentration rises from 317 ppm to 414 ppm. A dashed line shows the pre-industrial level of 280 ppm. The vertical axis starts at 260 ppm, not at zero." style="max-width:100%;font-size:24px">
  <line x1="125" y1="340" x2="125" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="240.5" y1="340" x2="240.5" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="355.5" y1="340" x2="355.5" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="471" y1="340" x2="471" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="308" x2="500" y2="308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="243.5" x2="500" y2="243.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="179" x2="500" y2="179" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="114.5" x2="500" y2="114.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="50" x2="500" y2="50" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="340" x2="514" y2="340" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M526,340 L513,346 L513,334 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="341" x2="96" y2="36" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,24 L102,37 L90,37 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="125" y1="340" x2="125" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="96" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1960$</div></foreignObject>
  <line x1="240.5" y1="340" x2="240.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="211.5" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1980$</div></foreignObject>
  <line x1="355.5" y1="340" x2="355.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="326.5" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2000$</div></foreignObject>
  <line x1="471" y1="340" x2="471" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="442" y="349.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2020$</div></foreignObject>
  <line x1="89" y1="308" x2="96" y2="308" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="293.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$280$</div></foreignObject>
  <line x1="89" y1="243.5" x2="96" y2="243.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="229" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$320$</div></foreignObject>
  <line x1="89" y1="179" x2="96" y2="179" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="164.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$360$</div></foreignObject>
  <line x1="89" y1="114.5" x2="96" y2="114.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="100" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$400$</div></foreignObject>
  <line x1="89" y1="50" x2="96" y2="50" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="35.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$440$</div></foreignObject>
  <foreignObject x="110" y="15.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$c\ (\text{ppm})$</span></div></foreignObject>
  <line x1="96" y1="308" x2="500" y2="308" stroke="#c92a2a" stroke-width="3" stroke-linecap="butt" stroke-dasharray="10 7"/>
  <foreignObject x="156.5" y="273.5" width="332" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$\text{pre-industrial level } 280\,\text{ppm}$</div></foreignObject>
  <polyline points="125,248 153.5,243.5 182.5,233.5 211.5,225.5 240.5,212.5 269,201.5 298,188.5 327,177.5 355.5,163 384.5,146.5 413.5,130.5 442.5,113 471,92" fill="none" stroke="#1f2933" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="125" cy="248" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="153.5" cy="243.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="182.5" cy="233.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="211.5" cy="225.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="240.5" cy="212.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="269" cy="201.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="298" cy="188.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="327" cy="177.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="355.5" cy="163" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="384.5" cy="146.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="413.5" cy="130.5" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="442.5" cy="113" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="471" cy="92" r="5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="102.5" y="209.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$317$</div></foreignObject>
  <foreignObject x="412" y="61.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$414$</div></foreignObject>
  <foreignObject x="271" y="381.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{year}$</div></foreignObject>
</svg>

Source: NOAA Global Monitoring Laboratory and Scripps Institution of Oceanography, annual means from the Mauna Loa measuring station (gml.noaa.gov/ccgg/trends)

The greenhouse effect is treated with calculations on the FY3 course in the chapter *Heat transfer, energy balance and climate change*. Here it is enough to understand what the gases do to radiation and where the extra gases come from.

<figure class="unit-photo wide"><img src="pics/fy2/gistemp-2025-anomaly-map.webp" alt="A world map with colours from pale to dark red. The darkest red is in the northern regions. Below the map there is a colour scale from blue to red."><figcaption>The mean temperature of 2025 compared with the 1951–1980 average, according to NASA's GISTEMP data. Red means warmer than the reference period and blue colder. Grey (“no data” in the key) marks places with no measurements. The map is a visualisation of measured data, not a photograph.</figcaption></figure>

### Fuels link energy and climate
A fossil fuel, such as coal, oil or natural gas, is chemical energy from ancient living things: coal formed mostly from plants, oil and natural gas from marine plankton. When such a carbon-containing fuel burns completely, its carbon combines with oxygen: $\text{C} + \text{O}_2 \rightarrow \text{CO}_2$. The chemical energy is released as heat (chapter *Fuels and heat of combustion $E = Hm$*), and the carbon dioxide leaves with the flue gases into the atmosphere. The more energy we get by burning carbon-containing fuels, the more carbon dioxide is released. Not every fuel contains carbon: when hydrogen burns in oxygen, only water is formed. When hydrogen is burned in air, nitrogen oxides can also form at high temperature.

```pysahdy
Why does burning hydrogen not add carbon dioxide to the atmosphere?
---
Hydrogen contains no carbon, so burning it produces no $\text{CO}_2$. Hydrogen and oxygen react to form water.
```

The carbon of a fossil fuel has been underground for millions of years, so burning it adds carbon dioxide to the atmosphere. The carbon of biomass, for example wood, was bound into plants only during the last few decades. Even so, burning biomass is not emission-free: the carbon dioxide from burning stays in the atmosphere until new growth binds it back, which takes decades and requires that the plants really grow back. In addition, growing, harvesting and transport cause their own emissions.

<figure class="unit-photo"><img src="pics/fy2/europe-at-night.webp" alt="Europe at night from above: dense orange points of light on dark land and bright patches of large cities."><figcaption>North-western Europe at night, photographed from the International Space Station in 2011. The lights of the cities can be seen from space.</figcaption></figure>

### Ways of producing energy are compared by life-cycle emissions
Emissions come from more than just burning. A power plant must be built from steel, concrete and copper, the fuel must be mined or collected and transported, and in the end the plant is dismantled. That is why ways of producing energy are compared by **life-cycle emissions**: the emissions of all stages are added together and divided by the energy produced over the whole life cycle.

```pysahdy
A wind turbine burns nothing. Why are its life-cycle emissions still not zero?
---
Emissions arise when the turbine is built, transported and dismantled, even though no flue gases form while it produces energy.
```

For comparison, methane and other greenhouse gases are converted into carbon dioxide equivalents ($\text{CO}_2$-eq.), that is, the amount of carbon dioxide that has the same warming effect.

### Emissions are not the only criterion
Besides the effect on the climate, ways of producing energy are weighed by land use, transport, waste and safety:

- **Coal and natural gas:** the largest emissions. Coal is mined and natural gas is extracted by drilling. The fuels are transported by ship, train or pipeline, and the flue gases also contain other pollutants.
- **Biomass:** takes up forest and field area. Biomass is bulky and its energy content per unit mass is small, so it is not worth transporting far.
- **Solar and wind power:** need a lot of area per unit of energy produced, and wind power affects the landscape and birds. Production depends on the weather, so regulating power or storage is needed.
- **Hydropower:** dams and reservoirs change the river environment and block the passage of fish, but production can be regulated.
- **Nuclear power:** needs little area, and only a small mass of fuel, so there is little transport. Spent fuel is radioactive waste that must be isolated for a long time, and the consequences of an accident could be serious, although the risk is small.

A **sustainable energy economy** produces and uses energy so that meeting today's needs does not take away the possibilities of future generations. There is no best power plant: the choice weighs the climate effect, land use, waste, safety, price and whether electricity is always available (chapter *Ways of producing energy and how they compare*).

## Formula: Carbon dioxide emission
The emission is obtained by multiplying the energy used or produced by the emission factor:

```latex
m = e \cdot E
```
where $m$ is the emission ($\text{g}$ or $\text{kg}$ of carbon dioxide equivalent), $e$ is the **emission factor** ($\text{g/kWh}$) and $E$ is the energy ($\text{kWh}$).

The emission factor tells how many grams of carbon dioxide equivalent are produced per kilowatt-hour. The units carry through the calculation: when $\text{g/kWh}$ is multiplied by kilowatt-hours, grams are left. The kilowatt-hour is a unit of energy, $1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3.6\,\text{MJ}$. The emission of a fuel is calculated in the same way when the factor is, for example, $\text{g/MJ}$ and the energy is in megajoules.

| Way of producing energy | $e\ (\text{g/kWh})$ |
|---|---|
| Coal | 820 |
| Natural gas | 490 |
| Biomass | 230 |
| Solar power | 41–48 |
| Hydropower | 24 |
| Nuclear power | 12 |
| Wind power | 11–12 |

The source of the table is the IPCC Fifth Assessment Report (AR5, 2014), Working Group III, Annex III: medians of life-cycle emissions, rounded, in the unit grams of carbon dioxide equivalent per kilowatt-hour. The lower limit for solar power is for rooftop panels and the upper limit for utility-scale plants; the lower limit for wind power is onshore and the upper limit offshore. The figure for biomass applies to biomass grown for energy. It includes the emissions of growing, harvesting, transport and the power plant, but the carbon dioxide from burning is counted as zero, because new growth binds carbon back.

This is an accounting assumption used in the emission comparison, not a claim that burning biomass releases no carbon dioxide. The real climate impact also depends on where the biomass comes from, on changes in carbon stocks and on how quickly the carbon is bound back into vegetation. So the figure does not show that the binding takes decades.

<svg data-fig="emissions" viewBox="0 0 600 450" role="img" aria-label="Horizontal bar chart of the life-cycle emission factors of electricity production in the unit g of carbon dioxide equivalent per kilowatt-hour (IPCC AR5, Working Group III, Annex III, rounded medians): coal 820, natural gas 490, biomass 230, solar power 41–48, hydropower 24, nuclear power 12 and wind power 11–12. The lengths of the bars are to scale: the bar for coal is about 70 times as long as the bar for nuclear power. The bars of fossil fuels are dark grey and those of the other ways of producing energy light grey; the legend is below the figure." style="max-width:100%;font-size:24px">
  <foreignObject x="150" y="9.5" width="360" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$e\ \left(\text{g}\ \text{CO}_2\text{-eq.}/\text{kWh}\right)$</div></foreignObject>
  <line x1="238" y1="52" x2="238" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="326" y1="52" x2="326" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="414" y1="52" x2="414" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="502" y1="52" x2="502" y2="352" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="150" y="56" width="361" height="28" rx="2" fill="#6c757d"/>
  <foreignObject x="15" y="55.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{coal}$</div></foreignObject>
  <foreignObject x="519" y="55.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$820$</div></foreignObject>
  <rect x="150" y="98" width="215.5" height="28" rx="2" fill="#6c757d"/>
  <foreignObject x="15" y="97.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{natural gas}$</div></foreignObject>
  <foreignObject x="373.5" y="97.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$490$</div></foreignObject>
  <rect x="150" y="140" width="101" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="139.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{biomass}$</div></foreignObject>
  <foreignObject x="259" y="139.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$230$</div></foreignObject>
  <rect x="150" y="182" width="20" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="181.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{solar}$</div></foreignObject>
  <foreignObject x="178" y="181.5" width="80" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$41\text{–}48$</div></foreignObject>
  <rect x="150" y="224" width="10.5" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="223.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{hydro}$</div></foreignObject>
  <foreignObject x="168.5" y="223.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$24$</div></foreignObject>
  <rect x="150" y="266" width="5.5" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="265.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{nuclear}$</div></foreignObject>
  <foreignObject x="163.5" y="265.5" width="50" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$12$</div></foreignObject>
  <rect x="150" y="308" width="5.5" height="28" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="15" y="307.5" width="125" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{wind}$</div></foreignObject>
  <foreignObject x="163.5" y="307.5" width="80" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$11\text{–}12$</div></foreignObject>
  <line x1="150" y1="352" x2="530" y2="352" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M542,352 L529,358 L529,346 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="150" y1="50" x2="150" y2="354" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="120" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$0$</div></foreignObject>
  <line x1="238" y1="352" x2="238" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="208" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$200$</div></foreignObject>
  <line x1="326" y1="352" x2="326" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="296" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$400$</div></foreignObject>
  <line x1="414" y1="352" x2="414" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="384" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$600$</div></foreignObject>
  <line x1="502" y1="352" x2="502" y2="359" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="472" y="365.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$800$</div></foreignObject>
  <rect x="150" y="413" width="28" height="22" rx="2" fill="#6c757d"/>
  <foreignObject x="186" y="409.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{fossil}$</div></foreignObject>
  <rect x="350" y="413" width="28" height="22" rx="2" fill="#c4ccd4" stroke="#8a96a3" stroke-width="1.5"/>
  <foreignObject x="386" y="409.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{other}$</div></foreignObject>
</svg>

In the figure all the bars are drawn to the same scale. The dark bars are fossil fuels and the light bars are other ways of producing energy. The emission factor of coal is about $70$ times that of nuclear and wind power ($820 : 12 \approx 68$). The bars of nuclear and wind power are narrow but not zero: their life cycles also include building and transport.

## Worked example
An example family uses $4800\,\text{kWh}$ of electricity a year. The electricity is produced with natural gas, whose life-cycle emission factor is $490\,\text{g/kWh}$. How many tonnes of carbon dioxide equivalent are produced per year by the family's electricity use? (The family is an invented example, not statistics.)

<!-- vaihe -->

**Given and find.**

- $E = 4800\,\text{kWh}$ and
- $e = 490\,\text{g/kWh}$.

We want the emission $m$ in tonnes.

<!-- vaihe -->

**Principle.** The emission is directly proportional to the energy produced, and the emission factor gives the emission per kilowatt-hour. So the life-cycle emission is obtained by multiplying the energy by the emission factor.

<!-- vaihe -->

**Rearranged formula.**
```latex
m = e \cdot E
```

<!-- vaihe -->

**Unit conversions.** The kilowatt-hours cancel, so the result comes out in grams. Grams are converted into tonnes: $1\,\text{g} = 0.001\,\text{kg}$ and $1\,\text{kg} = 0.001\,\text{t}$.

<!-- vaihe -->

**Substitution.**
```latex
\begin{aligned}
m &= e \cdot E \\
&= 490\,\text{g/kWh} \cdot 4800\,\text{kWh} \\
&= 2\,352\,000\,\text{g} \\
&= 2\,352\,000 \cdot 0.001\,\text{kg} \\
&= 2352\,\text{kg} \\
&= 2352 \cdot 0.001\,\text{t} \\
&= 2.352\,\text{t}
\end{aligned}
```

<!-- vaihe -->

**Result.** The emission is $m \approx 2.4\,\text{t}$ of carbon dioxide equivalent per year, to two significant figures like the emission factor $490\,\text{g/kWh}$.

<!-- vaihe -->

**Reasonableness.** With rounded numbers $500\,\text{g/kWh} \cdot 5000\,\text{kWh} = 2\,500\,000\,\text{g} = 2\,500\,000 \cdot 10^{-6}\,\text{t} = 2.5\,\text{t}$, which is close to the result. If the same electricity were produced with wind power, the emission would be $12\,\text{g/kWh} \cdot 4800\,\text{kWh} = 57\,600\,\text{g} = 57\,600 \cdot 0.001\,\text{kg} \approx 58\,\text{kg}$, about $41$ times smaller ($490 : 12 \approx 41$).

## Common misconception
**"Wind, solar and nuclear power are emission-free."** They are low-emission, not emission-free: building the plants, making the fuel and transport cause emissions, about $12\,\text{g/kWh}$ for wind and nuclear power. For coal the figure is about $820\,\text{g/kWh}$.

**"The greenhouse effect is a harmful phenomenon."** The natural greenhouse effect is necessary, because without it the ground would be much colder than now: a simple radiative balance model gives the Earth an effective radiating temperature of only about $-18\,{}^\circ\text{C}$. The problem is the strengthening of the effect when carbon dioxide and methane are added to the atmosphere.

## Summary
- Greenhouse gases let most of the Sun's radiation through but slow down the escape of thermal radiation from the ground. A simple radiative balance model gives the Earth an effective radiating temperature of about $-18\,{}^\circ\text{C}$, but the mean surface temperature is about $+15\,{}^\circ\text{C}$. The difference shows the importance of the natural greenhouse effect.
- Burning fossil fuels adds carbon dioxide to the atmosphere, strengthens the greenhouse effect and leads to climate change.
- The emission is the emission factor times the energy: $m = e \cdot E$. Ways of producing energy are compared by life-cycle emission factors, which range from about $12\,\text{g/kWh}$ (nuclear and wind power) to about $820\,\text{g/kWh}$ (coal).
- In the emission factor of biomass, the carbon dioxide from burning is zero as an accounting assumption; the real climate impact depends on where the biomass comes from, on changes in carbon stocks and on how quickly the carbon is bound back.
- The emission factor does not tell everything: land use, transport, waste, safety and the availability of electricity are weighed separately when looking for a sustainable energy economy.

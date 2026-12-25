# Changes of state

> **Why** does the temperature of water boiling at normal atmospheric pressure stay at about $100\,{}^\circ\text{C}$, even though energy keeps flowing into the pan?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a pan on a kitchen hob with water boiling vigorously. The hotplate glows red and energy keeps flowing from it into the pan. There are bubbles in the water and steam rises from it. The column of a thermometer dipped in the water stays at the same height." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy3/fy3-7-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea
Matter exists in three states: solid, liquid and gas. In the micro model, the particles of a solid vibrate in place, held together by each other. In a liquid, they move past each other but stay together. In a gas, they move freely and are mostly far apart. In a change of state, the interactions between the particles change: in melting, the regular order of the solid breaks down, and in vaporisation, the particles move far apart from each other. The particles themselves do not change: when ice melts or water boils, the chemical bonds inside the water molecules do not break. The opposite changes are freezing and condensation. Ice can also sublimate straight into vapour, as in laundry drying in freezing weather; the reverse change, straight from vapour to solid, is deposition.

<svg data-fig="micro-model" viewBox="0 0 600 306" role="img" aria-label="Micro model, schematic diagram: in a solid the particles are bound to each other in a regular arrangement, in a liquid they are disordered but still in contact, and in a gas they are far apart and move freely. Arrows: the solid melts into a liquid, the liquid vaporises into a gas." style="max-width:100%;font-size:24px">
  <image href="pics/fy3/fy3-7-micro-model.webp" x="1.2" y="0" width="597" height="317.2" preserveAspectRatio="none"/>
  <foreignObject x="163" y="47.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{melts}$</div></foreignObject>
  <foreignObject x="343" y="47.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{vaporises}$</div></foreignObject>
  <foreignObject x="60" y="259.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{solid}$</div></foreignObject>
  <foreignObject x="258.5" y="259.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{liquid}$</div></foreignObject>
  <foreignObject x="482.5" y="259.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{gas}$</div></foreignObject>
</svg>

<figure class="unit-photo"><img src="pics/fy3/la-palma-eruption.webp" alt="A volcanic eruption at night: a glowing fountain of lava and lava flows running down the slope under red smoke. Village lights show below."><figcaption>The eruption on La Palma in 2021. Lava that flowed onto the surface cools and solidifies.</figcaption></figure>

### Where does the energy go?
Melting and vaporisation need energy but do not raise the temperature. When ice is heated, its temperature rises up to $0\,{}^\circ\text{C}$. Then the temperature stays constant until all the ice has melted, even though energy keeps being transferred. During melting and vaporisation, the energy transferred to the substance changes the interactions between the particles and increases the interaction energy between them. When a pure substance changes state at constant pressure, its temperature stays constant, so the average kinetic energy of the particles does not increase.

<figure class="unit-photo"><img src="pics/fy3/melting-ice.webp" alt="Translucent, partly melted pieces of ice photographed close up."><figcaption>Melting ice photographed close up. Melting ice takes energy.</figcaption></figure>

For the same reason, boiling water stays at $100\,{}^\circ\text{C}$ even when the hob is on full: the energy transferred vaporises water and does not raise its temperature. Steam takes up about 1700 times as much space as water, so as it expands it pushes the surrounding air. A small part of the energy needed for vaporisation is used for this work, and most of it increases the interaction energy between the molecules. The greater the power, the faster the water boils away, but it does not get any hotter. The energy that was taken up when the water vaporised is released again when the vapour condenses, and that is why 100-degree steam burns worse than 100-degree water.

```pysahdy
Water is boiling in a pot. The hob is turned to a higher power. What happens to the temperature of the water?
---
The temperature does not change but stays at about $100\,{}^\circ\text{C}$. A higher power vaporises the water faster.
```

The quantity of heat needed for melting and vaporisation is directly proportional to the mass. The coefficients are properties of the substance: the specific latent heat of fusion $s$ tells you how much energy it takes to melt one kilogram, and the specific latent heat of vaporisation $r$ how much it takes to vaporise one kilogram. For water, $s = 334\,\text{kJ/kg}$ and $r = 2260\,\text{kJ/kg}$. So vaporising takes almost seven times as much energy as melting, and more than five times as much as heating water from $0\,{}^\circ\text{C}$ to $100\,{}^\circ\text{C}$.

```pysahdy
The specific latent heat of fusion of water is $s = 334\,\text{kJ/kg}$. How much energy is needed to melt $0.50\,\text{kg}$ of ice?
---
The energy is directly proportional to the mass, so $0.50\,\text{kg} \cdot 334\,\text{kJ/kg} = 167\,\text{kJ}$ is needed.
```

The boiling point depends on pressure. A phase diagram shows the state of a substance at each temperature and pressure: its curves join the melting, boiling and sublimation points at different pressures. On a mountain, where the atmospheric pressure is lower, water boils below $100\,{}^\circ\text{C}$, and in a pressure cooker the pressure raises the boiling point above $100\,{}^\circ\text{C}$, so food cooks faster. The curves meet at the triple point. At that temperature and pressure, solid, liquid and gas can be in equilibrium at the same time; for water it is $0.01\,{}^\circ\text{C}$ and about $0.61\,\text{kPa}$. At a lower pressure than that, ice does not melt but sublimates directly into vapour.

<svg data-fig="phase-diagram" viewBox="0 0 600 350" role="img" aria-label="Phase diagram, schematic diagram: pressure p as a function of temperature T. The curves separate the solid, liquid and gas regions and meet at the triple point. At atmospheric pressure, water boils at 100 degrees; on a mountain the pressure is lower and the boiling point is lower." style="max-width:100%;font-size:24px">
  <line x1="95" y1="296" x2="490" y2="296" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M502,296 L489,302 L489,290 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="297" x2="96" y2="42" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,30 L102,43 L90,43 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="508" y="281.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T$</div></foreignObject>
  <foreignObject x="86" y="-0.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$p$</div></foreignObject>
  <polygon points="96,296 100,296 103.5,296 107.5,296 111,295.5 115,295.5 119,295 122.5,295 126.5,294.5 130,294 134,293.5 138,293 141.5,292 145.5,291.5 149,290.5 153,289.5 157,289 160.5,287.5 164.5,286.5 168,285.5 172,284 176,283 179.5,281.5 183.5,280 187,278.5 191,276.5 195,275 198.5,273 202.5,271.5 206,269.5 210,267 198.5,56 96,56" fill="#d0e6fb" fill-opacity="0.7"/>
  <polygon points="210,267 215.5,267 221,266 226.5,265 232,263.5 237.5,262 243,260.5 248.5,258.5 254,256.5 259.5,254.5 265,252 270.5,249.5 276,247 281.5,244 287,241 292.5,238 298,235 303.5,232 309,228.5 314.5,225 320,221.5 325.5,217.5 331,213.5 336.5,210 342,205.5 348,201.5 353.5,197.5 359,193 364.5,188.5 370,184 375.5,179.5 381,174.5 386.5,170 392,165 397.5,160 403,155 408.5,149.5 414,144.5 419.5,139 425,133.5 430.5,128 476,128 476,56 198.5,56 210,267" fill="#a9d1f0" fill-opacity="0.55"/>
  <polygon points="96,296 100,296 103.5,296 107.5,296 111,295.5 115,295.5 119,295 122.5,295 126.5,294.5 130,294 134,293.5 138,293 141.5,292 145.5,291.5 149,290.5 153,289.5 157,289 160.5,287.5 164.5,286.5 168,285.5 172,284 176,283 179.5,281.5 183.5,280 187,278.5 191,276.5 195,275 198.5,273 202.5,271.5 206,269.5 210,267 215.5,267 221,266 226.5,265 232,263.5 237.5,262 243,260.5 248.5,258.5 254,256.5 259.5,254.5 265,252 270.5,249.5 276,247 281.5,244 287,241 292.5,238 298,235 303.5,232 309,228.5 314.5,225 320,221.5 325.5,217.5 331,213.5 336.5,210 342,205.5 348,201.5 353.5,197.5 359,193 364.5,188.5 370,184 375.5,179.5 381,174.5 386.5,170 392,165 397.5,160 403,155 408.5,149.5 414,144.5 419.5,139 425,133.5 430.5,128 476,128 476,296 96,296" fill="#ffc078" fill-opacity="0.5"/>
  <polyline points="96,296 100,296 103.5,296 107.5,296 111,295.5 115,295.5 119,295 122.5,295 126.5,294.5 130,294 134,293.5 138,293 141.5,292 145.5,291.5 149,290.5 153,289.5 157,289 160.5,287.5 164.5,286.5 168,285.5 172,284 176,283 179.5,281.5 183.5,280 187,278.5 191,276.5 195,275 198.5,273 202.5,271.5 206,269.5 210,267" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="210,267 215.5,267 221,266 226.5,265 232,263.5 237.5,262 243,260.5 248.5,258.5 254,256.5 259.5,254.5 265,252 270.5,249.5 276,247 281.5,244 287,241 292.5,238 298,235 303.5,232 309,228.5 314.5,225 320,221.5 325.5,217.5 331,213.5 336.5,210 342,205.5 348,201.5 353.5,197.5 359,193 364.5,188.5 370,184 375.5,179.5 381,174.5 386.5,170 392,165 397.5,160 403,155 408.5,149.5 414,144.5 419.5,139 425,133.5 430.5,128" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="210,267 198.5,56" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="368" y1="185.5" x2="368" y2="296" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="185.5" x2="368" y2="185.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="368" cy="185.5" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="382" y="179" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{air pressure}$</div></foreignObject>
  <line x1="308.5" y1="229" x2="308.5" y2="296" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="229" x2="308.5" y2="229" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="308.5" cy="229" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="322.5" y="222.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{mountain}$</div></foreignObject>
  <foreignObject x="318" y="305.5" width="100" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$100\,{}^\circ\text{C}$</div></foreignObject>
  <circle cx="210" cy="267" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <line x1="210" y1="267" x2="210" y2="296" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="140" y="305.5" width="140" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{triple point}$</div></foreignObject>
  <foreignObject x="110.5" y="123" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{solid}$</div></foreignObject>
  <foreignObject x="275" y="70.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{liquid}$</div></foreignObject>
  <foreignObject x="392.5" y="260" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{gas}$</div></foreignObject>
</svg>

```pysahdy
Why does food cook faster in a pressure cooker than in an open pot?
---
The pressure raises the boiling point above $100\,{}^\circ\text{C}$, so the water is hotter.
```

### Saturated vapour
In a closed vessel, particles leave the surface of the liquid into the vapour, and particles from the vapour return to the liquid. At first vaporisation is faster, but as the vapour holds more particles, condensation speeds up. In the end, as many particles vaporise as condense in the same time. This is a dynamic equilibrium: there is still liquid and vapour and their amounts do not change, although the particles keep moving and swapping places. The vapour is then saturated, and its pressure is the saturated vapour pressure.

The saturated vapour pressure depends on temperature. More particles escape from a warmer liquid, so the vapour pressure rises quickly as the temperature rises. The table gives the saturated vapour pressure of water at four temperatures; a graph of the pressure against temperature is the vapour pressure curve.

| Temperature | Saturated vapour pressure of water |
|---|---|
| $10\,{}^\circ\text{C}$ | $1.227\,\text{kPa}$ |
| $20\,{}^\circ\text{C}$ | $2.339\,\text{kPa}$ |
| $30\,{}^\circ\text{C}$ | $4.246\,\text{kPa}$ |
| $100\,{}^\circ\text{C}$ | $101.325\,\text{kPa}$ |

Source: MAFY tables, saturated water vapour pressure.

The upper curve in the figure is the vapour pressure curve. In the enlargement below, air at $30\,{}^\circ\text{C}$ cools to its dew point.

<svg data-fig="saturation" viewBox="0 0 600 820" role="img" aria-label="Two graphs to scale: the saturation vapour pressure of water as a function of temperature. Upper: the curve rises steeply and reaches normal air pressure 101.3 kPa (dashed line) at 100 °C, the boiling point. Lower, an enlargement of 0–40 °C: air at a temperature of 30 °C with a water vapour partial pressure of 2.34 kPa is below the curve (relative humidity 55 %). As the air cools and the partial pressure stays the same, the point moves left to the curve at 20 °C, which is the dew point." style="max-width:100%;font-size:24px">
  <line x1="166" y1="320" x2="166" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="235.5" y1="320" x2="235.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="305.5" y1="320" x2="305.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="375.5" y1="320" x2="375.5" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="445" y1="320" x2="445" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="245.5" x2="480" y2="245.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="171.5" x2="480" y2="171.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="97" x2="480" y2="97" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="320" x2="494" y2="320" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,320 L493,326 L493,314 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="321" x2="96" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,34 L102,47 L90,47 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="166" y1="320" x2="166" y2="327" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="149.5" y="329.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="235.5" y1="320" x2="235.5" y2="327" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="219" y="329.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="305.5" y1="320" x2="305.5" y2="327" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="289" y="329.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$60$</div></foreignObject>
  <line x1="375.5" y1="320" x2="375.5" y2="327" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="359" y="329.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="445" y1="320" x2="445" y2="327" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="422.5" y="329.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="89" y1="245.5" x2="96" y2="245.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="231" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="89" y1="171.5" x2="96" y2="171.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="157" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="89" y1="97" x2="96" y2="97" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="82.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$120$</div></foreignObject>
  <foreignObject x="66" y="325.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="512" y="305.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T\ ({}^\circ\text{C})$</div></foreignObject>
  <foreignObject x="86" y="3.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$p\ (\text{kPa})$</div></foreignObject>
  <polyline points="96,319 99,319 102.5,318.5 105.5,318.5 108.5,318.5 111.5,318.5 115,318.5 118,318 121,318 124.5,318 127.5,318 130.5,317.5 133.5,317.5 137,317.5 140,317.5 143,317 146.5,317 149.5,317 152.5,316.5 155.5,316.5 159,316 162,316 165,315.5 168.5,315.5 171.5,315 174.5,315 177.5,314.5 181,314.5 184,314 187,313.5 190.5,313.5 193.5,313 196.5,312.5 199.5,312.5 203,312 206,311.5 209,311 212,310.5 215.5,310 218.5,309.5 221.5,309 225,308.5 228,308 231,307 234,306.5 237.5,306 240.5,305 243.5,304.5 247,304 250,303 253,302 256,301.5 259.5,300.5 262.5,299.5 265.5,298.5 269,297.5 272,296.5 275,295.5 278,294.5 281.5,293.5 284.5,292 287.5,291 291,289.5 294,288.5 297,287 300,285.5 303.5,284 306.5,282.5 309.5,281 313,279 316,277.5 319,275.5 322,274 325.5,272 328.5,270 331.5,268 335,266 338,264 341,261.5 344,259 347.5,257 350.5,254.5 353.5,252 357,249 360,246.5 363,243.5 366,241 369.5,238 372.5,235 375.5,231.5 379,228.5 382,225 385,221.5 388,218 391.5,214 394.5,210.5 397.5,206.5 401,202.5 404,198.5 407,194 410,189.5 413.5,185 416.5,180.5 419.5,176 422.5,171 426,166 429,160.5 432,155.5 435.5,150 438.5,144 441.5,138.5 444.5,132.5 448,126.5 451,120 454,114 457.5,107 460.5,100.5 463.5,93.5 466.5,86.5 470,79 473,71.5" fill="none" stroke="#1971c2" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="96" y1="132" x2="480" y2="132" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt" stroke-dasharray="10 7"/>
  <foreignObject x="108" y="97.5" width="258" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\text{air pressure } 101.3\,\text{kPa}$</div></foreignObject>
  <circle cx="445" cy="132" r="8" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <line x1="406.5" y1="156.5" x2="440" y2="136" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="245" y="142" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{boiling point}$</div></foreignObject>
  <foreignObject x="236" y="222" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{liquid}$</div></foreignObject>
  <foreignObject x="387.5" y="272" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{gas}$</div></foreignObject>
  <foreignObject x="190" y="387.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{enlargement } 0\text{–}40\,{}^\circ\text{C}$</div></foreignObject>
  <line x1="192" y1="720" x2="192" y2="470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="288" y1="720" x2="288" y2="470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="384" y1="720" x2="384" y2="470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="480" y1="720" x2="480" y2="470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="657.5" x2="480" y2="657.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="595" x2="480" y2="595" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="532.5" x2="480" y2="532.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="470" x2="480" y2="470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="720" x2="494" y2="720" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,720 L493,726 L493,714 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="721" x2="96" y2="456" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,444 L102,457 L90,457 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="192" y1="720" x2="192" y2="727" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="175.5" y="729.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10$</div></foreignObject>
  <line x1="288" y1="720" x2="288" y2="727" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="271.5" y="729.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="384" y1="720" x2="384" y2="727" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="367.5" y="729.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$30$</div></foreignObject>
  <line x1="480" y1="720" x2="480" y2="727" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="463.5" y="729.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="89" y1="657.5" x2="96" y2="657.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="643" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="89" y1="595" x2="96" y2="595" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="580.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="89" y1="532.5" x2="96" y2="532.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="518" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="89" y1="470" x2="96" y2="470" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="455.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$8$</div></foreignObject>
  <foreignObject x="66" y="725.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="512" y="705.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T\ ({}^\circ\text{C})$</div></foreignObject>
  <foreignObject x="86" y="413.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$p\ (\text{kPa})$</div></foreignObject>
  <polyline points="96,701 99,700.5 102,700 105.5,699.5 108.5,699 111.5,698.5 114.5,698 118,697.5 121,697 124,696.5 127,696 130.5,695.5 133.5,695 136.5,694 139.5,693.5 143,693 146,692.5 149,691.5 152,691 155.5,690.5 158.5,689.5 161.5,689 164.5,688.5 168,687.5 171,687 174,686 177,685.5 180,684.5 183.5,684 186.5,683 189.5,682.5 192.5,681.5 196,680.5 199,679.5 202,679 205,678 208.5,677 211.5,676 214.5,675 217.5,674 221,673 224,672 227,671 230,670 233.5,669 236.5,668 239.5,667 242.5,666 246,664.5 249,663.5 252,662.5 255,661 258,660 261.5,658.5 264.5,657.5 267.5,656 270.5,654.5 274,653.5 277,652 280,650.5 283,649 286.5,647.5 289.5,646 292.5,644.5 295.5,643 299,641.5 302,640 305,638.5 308,637 311.5,635 314.5,633.5 317.5,632 320.5,630 324,628.5 327,626.5 330,624.5 333,622.5 336,621 339.5,619 342.5,617 345.5,615 348.5,613 352,611 355,608.5 358,606.5 361,604.5 364.5,602 367.5,600 370.5,597.5 373.5,595.5 377,593 380,590.5 383,588 386,585.5 389.5,583 392.5,580.5 395.5,578 398.5,575.5 402,572.5 405,570 408,567 411,564 414,561.5 417.5,558.5 420.5,555.5 423.5,552.5 426.5,549.5 430,546.5 433,543 436,540 439,536.5 442.5,533.5 445.5,530 448.5,526.5 451.5,523 455,519.5 458,516 461,512.5 464,509 467.5,505 470.5,501.5" fill="none" stroke="#1971c2" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="192" cy="681.5" r="6" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="288" cy="647" r="6" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <circle cx="384" cy="587.5" r="6" fill="#1971c2" stroke="#ffffff" stroke-width="2"/>
  <line x1="384" y1="647" x2="384" y2="720" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="288" y1="647" x2="288" y2="720" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="376" y1="647" x2="312" y2="647" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <path d="M298,647 L313,640 L313,653.5 Z" fill="#1f2933" stroke-linejoin="round"/>
  <circle cx="384" cy="647" r="8" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="393.5" y="657" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{vapour in air}$</div></foreignObject>
  <foreignObject x="301" y="657" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{cools}$</div></foreignObject>
  <line x1="288" y1="639" x2="240" y2="579.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="161" y="549" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{dew point } 20\,{}^\circ\text{C}$</div></foreignObject>
  <foreignObject x="160" y="505.5" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$\text{saturated vapour}$</div></foreignObject>
  <foreignObject x="52.5" y="781.5" width="495" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{relative humidity of the air: } 2.34 : 4.25 \approx 55\,\%$</div></foreignObject>
</svg>

The vapour pressure curve is the same curve as the boundary between liquid and gas in the phase diagram. A liquid boils when its saturated vapour pressure equals the external pressure on the liquid: then vapour bubbles can form inside the liquid without being crushed. Water boils at $100\,{}^\circ\text{C}$ because there the saturated vapour pressure, $101.325\,\text{kPa}$, equals normal atmospheric pressure. On a mountain the external pressure is lower, so the same vapour pressure is reached at a lower temperature.

Air contains water vapour whose partial pressure is at most the saturated vapour pressure at the air's temperature. Relative humidity tells how large the partial pressure of the water vapour is compared with the saturated vapour pressure, usually as a percentage. When the amount of water vapour in the air stays the same, heating lowers the relative humidity, because the saturated vapour pressure rises. Cooling raises it until the water vapour becomes saturated: that temperature is the dew point. Below the dew point water vapour condenses into droplets, for example on a cold glass or as morning dew on grass.

```pysahdy
Why does the outside of a cold drinking glass mist up in a warm room?
---
Next to the glass the air cools below its dew point, so the water vapour in it is saturated and some of it condenses into droplets on the glass.
```

## Formula: Latent heat of fusion and vaporisation
The quantity of heat needed to melt or vaporise a mass $m$ is
```kaavat
heat of fusion :: Q = s m
heat of vaporisation :: Q = r m
```
where $Q$ is the quantity of heat (J), $s$ is the specific latent heat of fusion of the substance (J/kg), $r$ is the specific latent heat of vaporisation (J/kg) and $m$ is the mass of the substance that melts or vaporises (kg). The same quantity of heat is released when the substance freezes or condenses. At constant pressure the temperature of a pure substance does not change during a change of state, so the formula has no temperature change $\Delta T$.

| Water | Value |
|---|---|
| $s$ | $334\,\text{kJ/kg}$ |
| $r$ | $2260\,\text{kJ/kg}$ |
| $c$ (ice) | $2100\,\text{J/(kg}\cdot\text{K)}$ |
| $c$ (water) | $4190\,\text{J/(kg}\cdot\text{K)}$ |
| $c$ (steam) | $2000\,\text{J/(kg}\cdot\text{K)}$ |

In the table, $c$ is the specific heat capacity, which was introduced in chapter *Heating and cooling of matter: $Q = cm\Delta T$*.

A heating curve shows the temperature as a function of the energy transferred. On the rising parts the substance warms up and $Q = cm\Delta T$ applies. On the horizontal parts the substance changes state and $Q = sm$ or $Q = rm$ applies. The smaller the specific heat capacity, the steeper the temperature rises, so the parts for ice and steam are about twice as steep as the part for water:

<svg data-fig="heating-curve" viewBox="0 0 600 350" role="img" aria-label="Heating curve of water, schematic diagram: temperature as a function of the energy transferred Q. Ice warms up steeply, melts on a horizontal part at 0 degrees (Q = sm), water warms up more gently from 0 to 100 degrees, boils on a long horizontal part at 100 degrees (Q = rm) and steam warms up steeply. The parts for ice and steam are about twice as steep as the part for water. The lengths of the horizontal parts are to scale: boiling needs about 6.8 times as much energy as melting." style="max-width:100%;font-size:24px">
  <line x1="96" y1="237" x2="476" y2="237" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="119" x2="476" y2="119" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="301" x2="490" y2="301" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M502,301 L489,307 L489,295 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="302" x2="96" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,34 L102,47 L90,47 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="89" y1="237" x2="96" y2="237" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="222.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <line x1="89" y1="119" x2="96" y2="119" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="104.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <foreignObject x="508" y="286.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$Q$</div></foreignObject>
  <foreignObject x="86" y="3.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T\ (^\circ\text{C})$</div></foreignObject>
  <polyline points="96,272.5 103.5,237 144.5,237 195.5,119 471,119 476,95.5" fill="none" stroke="#c92a2a" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <foreignObject x="484" y="79" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\text{steam}$</div></foreignObject>
  <foreignObject x="105" y="236.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{ice}$</div></foreignObject>
  <foreignObject x="118" y="267.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{melts}\quad Q = sm$</div></foreignObject>
  <foreignObject x="182" y="173" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{water}$</div></foreignObject>
  <foreignObject x="267.5" y="81" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{boils}\quad Q = rm$</div></foreignObject>
</svg>

## Worked example
The specific latent heat of vaporisation of water is determined experimentally. An open calorimeter containing boiling water stands on a balance, and the water contains a $1000\,\text{W}$ immersion heater. During five minutes ($300\,\text{s}$), the balance reading falls by $128\,\text{g}$ (an invented figure, not the result of a real measurement). What is the specific latent heat of vaporisation of water according to this reading?

<!-- vaihe -->

**Given and find.** Power $P = 1000\,\text{W}$, time $t = 300\,\text{s}$ and the mass vaporised, that is, the change in the balance reading, $\Delta m = 128\,\text{g}$.

The water is boiling, so it is at $100\,{}^\circ\text{C}$.

We want the specific latent heat of vaporisation $r$.

Assume that all the energy from the heater goes into the water.

<!-- vaihe -->

**Principle.** The water boils all the time, so its temperature does not rise and all the energy $Q = Pt$ from the heater is used to vaporise water. The quantity of heat needed for vaporisation is proportional to the mass vaporised, $Q = r\,\Delta m$. Energy is conserved, so these two are equal.

<!-- vaihe -->

**Rearranged formula.** The heat $Q_\text{h}$ given out by the heater equals the heat $Q_\text{v}$ needed for vaporisation. Write it out and solve for $r$:
```latex
\begin{aligned}
&Q_\text{h} = Q_\text{v} \\[6pt]
&Pt = r\,\Delta m \\
&r = \frac{Pt}{\Delta m}
\end{aligned}
```

<!-- vaihe -->

**Unit conversions.** Convert the change in the balance reading to kilograms: $128\,\text{g} = 0.128\,\text{kg}$. Power and time are already in base units, and $1\,\text{W} \cdot 1\,\text{s} = 1\,\text{J}$. Finally the result is converted to megajoules: $1\,\text{MJ} = 10^6\,\text{J}$.

<!-- vaihe -->

**Substitution.** Substitute the values with their units:
```latex
\begin{aligned}
&r = \frac{Pt}{\Delta m} \\
&= \frac{1000\,\text{W} \cdot 300\,\text{s}}{0.128\,\text{kg}} \\
&= \frac{300\,000\,\text{J}}{0.128\,\text{kg}} \\
&= 2\,343\,750\,\tfrac{\text{J}}{\text{kg}}
\end{aligned}
```

<!-- vaihe -->

**Result.** The specific latent heat of vaporisation is $2.34\,\tfrac{\text{MJ}}{\text{kg}}$. The result is given to three significant figures, because the mass reading $128\,\text{g}$ is given to three figures and it limits the precision most.

<!-- vaihe -->

**Reasonableness.** The result $2.34\,\tfrac{\text{MJ}}{\text{kg}}$ is slightly greater than the table value $2.26\,\tfrac{\text{MJ}}{\text{kg}}$, by about $3.7\,\%$. This is the expected direction: some of the heater's energy passes through the vessel into the surrounding air and does not vaporise water, so the assumption "all the energy goes into the water" gives too large an $r$. With the table value, $\Delta m = \dfrac{Q}{r} = \dfrac{Pt}{r} = \dfrac{300\,\text{kJ}}{2260\,\tfrac{\text{kJ}}{\text{kg}}} = 0.133\,\text{kg}$, or $133\,\text{g}$, would vaporise, only $5\,\text{g}$ more than was measured, so the result is correct to within a few per cent.

## Common misconception
Many people think that adding heat always raises the temperature. When a pure substance changes state at constant pressure, the temperature stays constant even though a lot of energy is transferred: melting ice takes as much energy as heating the same water from $0\,{}^\circ\text{C}$ to $80\,{}^\circ\text{C}$. Another mistake is to treat ice at zero degrees and water at zero degrees as equally good coolants. Ice cools a drink much more effectively, because as it melts it takes in a lot of energy before it starts to warm up. A third mistake is to think that water always boils at $100\,{}^\circ\text{C}$: the boiling point depends on pressure.

## Summary
- The states of matter are solid, liquid and gas. In the micro model, a change of state changes the interactions between the particles: in melting and vaporisation the interaction energy between the particles increases, but the chemical bonds inside the molecules do not break.
- At constant pressure, the temperature of a pure substance stays constant during a change of state. Melting needs $Q = sm$ and vaporising needs $Q = rm$; for water, $s = 334\,\text{kJ/kg}$ and $r = 2260\,\text{kJ/kg}$.
- In a heating curve, the rising parts are warming ($Q = cm\Delta T$) and the horizontal parts are changes of state.
- The boiling point depends on pressure; a phase diagram tells you the state of a substance from its temperature and pressure.
- In a closed vessel where some liquid remains, the liquid and its vapour reach a dynamic equilibrium: as many particles vaporise as condense, and the vapour is saturated. The saturated vapour pressure rises quickly with temperature; a liquid boils when its saturated vapour pressure equals the external pressure. Relative humidity is the partial pressure of the vapour compared with the saturated vapour pressure, and the dew point is the temperature at which the water vapour in the air becomes saturated.
- The specific latent heat of vaporisation can be measured by boiling water with an immersion heater on a balance: $r \approx Pt/\Delta m$, where $\Delta m$ is the mass vaporised (the decrease in the balance reading); heat losses make the result too large.

<svg data-fig="scene" viewBox="0 0 600 360" role="img" aria-label="Illustration: a lake freezing in early winter. Near the shore there is already a thin cover of ice, farther out the water is still liquid, and there is the first snow on the shore." style="max-width:100%;font-size:24px">
  <image href="pics/fy3/fy3-7-scene.webp" x="0" y="0" width="600" height="360" preserveAspectRatio="none"/>
</svg>

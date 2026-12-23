# Energy, power and efficiency

> **Why** does charging an electric car from a household socket take all night, even though the battery holds less energy than ten litres of petrol?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a winter evening. In the foreground is a red detached house with light shining from its windows, and an electric car connected to the charger on its wall. A power line runs from the house along poles far across a lake. On the other shore of the lake is a power plant with steam rising from its chimney and its cooling tower, and next to it three wind turbines." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-energia-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

All the problems of this lesson start from the same principle: **energy is conserved**. It is transformed from one form to another and transferred from one place to another, but it is neither created nor destroyed. When a device “consumes” energy, it transforms it, and most of it finally ends up as heat in the surroundings.

Three questions branch off from the conservation law, and the energy problems of the exam come back to them. **How fast** is energy transformed? Power tells that. **How large a share** is useful? Efficiency tells that. **Where** does the energy come from? From the heat of combustion of a fuel, from the work done by a force, or from flowing water, the wind and the sun.

```pysahdy
The problem asks how fast energy is transformed and how large a share of it becomes useful. Which quantities tell these?
---
How fast energy is transformed is told by power. How large a share becomes useful is told by efficiency.
```

<svg data-fig="kartta" viewBox="0 0 344 678" role="img" aria-label="Recognition chart: how do I know which law to use? Start by listing the forms of energy and see which sign of the task fits. Under each sign is a situation picture. Isolated system: energy is conserved, so the energy at the start equals the energy at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Energy over time: power is the change in energy divided by the time. The picture shows energy delta E going to a lamp and, beside it, a stopwatch showing the time delta t. Steady power, duration known: energy is power times time. The picture is a graph of power against time; the rectangle under the horizontal line is the energy E. Kilowatt-hours: convert to joules, one kilowatt-hour is 3.6 megajoules. The picture shows an electricity meter marked kilowatt-hour. Useful energy and energy taken in: efficiency is the useful energy divided by the energy taken in. The picture shows a wide arrow, the energy taken in W o, splitting into a narrower arrow of useful energy W a and a grey arrow of heat Q. Several devices in a row: multiply the efficiencies of the stages. The picture shows energy passing through three devices, eta one, eta two and eta three, one after another. Fuel, heat of combustion: the heat released is the heat of combustion times the mass. The picture shows a burning log of mass m giving off heat Q. A force moves a body a distance: work is force times distance. The picture shows a box pulled to the right by a force F and moved a distance s." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{forms of energy first, then the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,62)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{isolated system}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy is conserved}$</div></foreignObject>
  <rect x="78" y="106" width="220" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{initial} = E_\text{final}$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,140)">
  <circle cx="44" cy="20" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="30" width="8" height="5" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M44,17 l-2,-5 M44,17 l2,-5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,14 l-3,-3 M58,14 l3,-3 M44,4 v-3" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3,24 L28,24" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M22.7,21.1 L28,24 L22.7,26.9" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta E$</div></foreignObject>
  <circle cx="34" cy="50" r="9" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M34,50 V44 M34,50 l4,3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="32" y="38" width="4" height="3" fill="#1a4b2e"/>
  <foreignObject x="44" y="43.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  </g>
  <foreignObject x="78" y="148" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{energy over time}$</div></foreignObject>
  <foreignObject x="78" y="173" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="162" y="171" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="172.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <rect x="9" y="24" width="37" height="28" fill="#dfe6d5"/>
  <path d="M9,24 H46" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,24 V52" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="22" y="33" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  </g>
  <foreignObject x="78" y="220" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{steady power, duration known}$</div></foreignObject>
  <foreignObject x="78" y="245" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy}$</div></foreignObject>
  <rect x="172" y="243" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="244.5" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <path d="M4,279.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <rect x="12" y="5" width="40" height="54" rx="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="17" y="10" width="30" height="14" rx="2" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <foreignObject x="18" y="11.5" width="28" height="12" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10px;color:#1a4b2e">$\text{kWh}$</div></foreignObject>
  <circle cx="32" cy="42" r="11" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,42 L39,35" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="42" r="2" fill="#1a4b2e"/>
  </g>
  <foreignObject x="78" y="284" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kilowatt-hours}$</div></foreignObject>
  <foreignObject x="78" y="309" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to joules}$</div></foreignObject>
  <rect x="78" y="334" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="335.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3.6\,\text{MJ}$</div></foreignObject>
  <path d="M4,363.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,368)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$W_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="31" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$W_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="39.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="376" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{useful and input energy}$</div></foreignObject>
  <foreignObject x="78" y="401" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="210" y="399" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="400.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <path d="M4,435.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,446)">
  <rect x="10" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="9.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_1$</div></foreignObject>
  <rect x="27" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="26.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_2$</div></foreignObject>
  <rect x="44" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="43.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_3$</div></foreignObject>
  <path d="M1,33 L9,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.9,31.3 L9,33 L5.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,33 L26,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.9,31.3 L26,33 L22.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38.5,33 L43,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,31.3 L43,33 L39.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55.5,33 L63,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M59.9,31.3 L63,33 L59.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_1$</div></foreignObject>
  <foreignObject x="53" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_4$</div></foreignObject>
  </g>
  <foreignObject x="78" y="440" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{several devices in a row}$</div></foreignObject>
  <foreignObject x="78" y="465" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{multiply efficiencies}$</div></foreignObject>
  <rect x="78" y="490" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="491.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <path d="M4,519.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,530)">
  <rect x="6" y="44" width="36" height="12" rx="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="50" r="4.5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M24,44 C15,36 21,29 24,14 C28,27 36,32 32,44 Z" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2" stroke-linejoin="round"/>
  <foreignObject x="47" y="45.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M38,28 L54,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.6,15.2 L54,14 L52.1,19.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="52" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="524" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{fuel, heating value}$</div></foreignObject>
  <foreignObject x="78" y="549" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of combustion}$</div></foreignObject>
  <rect x="78" y="574" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="575.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <path d="M4,603.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,608)">
  <path d="M3,46 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="4" y="30" width="18" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M40,30 H58 V46 H40 Z" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M22,38 L38,38" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,35.4 L38,38 L33.2,40.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="21.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M13,56 H49 M13,52 v8 M49,52 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="43.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="78" y="616" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a force moves a distance}$</div></foreignObject>
  <foreignObject x="78" y="641" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work}$</div></foreignObject>
  <rect x="153" y="639" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="157" y="640.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <path d="M4,675.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 368" role="img" aria-label="Recognition chart: how do I know which law to use? Start by listing the forms of energy and see which sign of the task fits. Under each sign is a situation picture. Isolated system: energy is conserved, so the energy at the start equals the energy at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Energy over time: power is the change in energy divided by the time. The picture shows energy delta E going to a lamp and, beside it, a stopwatch showing the time delta t. Steady power, duration known: energy is power times time. The picture is a graph of power against time; the rectangle under the horizontal line is the energy E. Kilowatt-hours: convert to joules, one kilowatt-hour is 3.6 megajoules. The picture shows an electricity meter marked kilowatt-hour. Useful energy and energy taken in: efficiency is the useful energy divided by the energy taken in. The picture shows a wide arrow, the energy taken in W o, splitting into a narrower arrow of useful energy W a and a grey arrow of heat Q. Several devices in a row: multiply the efficiencies of the stages. The picture shows energy passing through three devices, eta one, eta two and eta three, one after another. Fuel, heat of combustion: the heat released is the heat of combustion times the mass. The picture shows a burning log of mass m giving off heat Q. A force moves a body a distance: work is force times distance. The picture shows a box pulled to the right by a force F and moved a distance s." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{forms of energy first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{isolated system}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy is conserved}$</div></foreignObject>
  <rect x="78" y="84" width="220" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{initial} = E_\text{final}$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <circle cx="44" cy="20" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="30" width="8" height="5" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M44,17 l-2,-5 M44,17 l2,-5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,14 l-3,-3 M58,14 l3,-3 M44,4 v-3" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3,24 L28,24" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M22.7,21.1 L28,24 L22.7,26.9" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta E$</div></foreignObject>
  <circle cx="34" cy="50" r="9" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M34,50 V44 M34,50 l4,3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="32" y="38" width="4" height="3" fill="#1a4b2e"/>
  <foreignObject x="44" y="43.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{energy over time}$</div></foreignObject>
  <foreignObject x="436" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="520" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <rect x="9" y="24" width="37" height="28" fill="#dfe6d5"/>
  <path d="M9,24 H46" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,24 V52" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="22" y="33" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  </g>
  <foreignObject x="78" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{steady power, duration known}$</div></foreignObject>
  <foreignObject x="78" y="157" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy}$</div></foreignObject>
  <rect x="172" y="155" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="156.5" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="12" y="5" width="40" height="54" rx="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="17" y="10" width="30" height="14" rx="2" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <foreignObject x="18" y="11.5" width="28" height="12" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10px;color:#1a4b2e">$\text{kWh}$</div></foreignObject>
  <circle cx="32" cy="42" r="11" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,42 L39,35" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="42" r="2" fill="#1a4b2e"/>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kilowatt-hours}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to joules}$</div></foreignObject>
  <rect x="436" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3.6\,\text{MJ}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$W_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="31" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$W_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="39.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="216" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{useful and input energy}$</div></foreignObject>
  <foreignObject x="78" y="241" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="210" y="239" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="240.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <rect x="10" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="9.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_1$</div></foreignObject>
  <rect x="27" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="26.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_2$</div></foreignObject>
  <rect x="44" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="43.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_3$</div></foreignObject>
  <path d="M1,33 L9,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.9,31.3 L9,33 L5.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,33 L26,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.9,31.3 L26,33 L22.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38.5,33 L43,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,31.3 L43,33 L39.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55.5,33 L63,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M59.9,31.3 L63,33 L59.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_1$</div></foreignObject>
  <foreignObject x="53" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_4$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{several devices in a row}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{multiply efficiencies}$</div></foreignObject>
  <rect x="436" y="252" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="253.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,292)">
  <rect x="6" y="44" width="36" height="12" rx="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="50" r="4.5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M24,44 C15,36 21,29 24,14 C28,27 36,32 32,44 Z" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2" stroke-linejoin="round"/>
  <foreignObject x="47" y="45.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M38,28 L54,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.6,15.2 L54,14 L52.1,19.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="52" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="286" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{fuel, heating value}$</div></foreignObject>
  <foreignObject x="78" y="311" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of combustion}$</div></foreignObject>
  <rect x="78" y="336" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="337.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <path d="M4,365.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,292)">
  <path d="M3,46 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="4" y="30" width="18" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M40,30 H58 V46 H40 Z" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M22,38 L38,38" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,35.4 L38,38 L33.2,40.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="21.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M13,56 H49 M13,52 v8 M49,52 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="43.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="300" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a force moves a distance}$</div></foreignObject>
  <foreignObject x="436" y="325" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work}$</div></foreignObject>
  <rect x="511" y="323" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="515" y="324.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <path d="M362,365.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 284" role="img" aria-label="Recognition chart: how do I know which law to use? Start by listing the forms of energy and see which sign of the task fits. Under each sign is a situation picture. Isolated system: energy is conserved, so the energy at the start equals the energy at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Energy over time: power is the change in energy divided by the time. The picture shows energy delta E going to a lamp and, beside it, a stopwatch showing the time delta t. Steady power, duration known: energy is power times time. The picture is a graph of power against time; the rectangle under the horizontal line is the energy E. Kilowatt-hours: convert to joules, one kilowatt-hour is 3.6 megajoules. The picture shows an electricity meter marked kilowatt-hour. Useful energy and energy taken in: efficiency is the useful energy divided by the energy taken in. The picture shows a wide arrow, the energy taken in W o, splitting into a narrower arrow of useful energy W a and a grey arrow of heat Q. Several devices in a row: multiply the efficiencies of the stages. The picture shows energy passing through three devices, eta one, eta two and eta three, one after another. Fuel, heat of combustion: the heat released is the heat of combustion times the mass. The picture shows a burning log of mass m giving off heat Q. A force moves a body a distance: work is force times distance. The picture shows a box pulled to the right by a force F and moved a distance s." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{forms of energy first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{isolated system}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy is conserved}$</div></foreignObject>
  <rect x="78" y="84" width="220" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{initial} = E_\text{final}$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <circle cx="44" cy="20" r="10" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="30" width="8" height="5" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M44,17 l-2,-5 M44,17 l2,-5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,14 l-3,-3 M58,14 l3,-3 M44,4 v-3" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3,24 L28,24" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <path d="M22.7,21.1 L28,24 L22.7,26.9" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta E$</div></foreignObject>
  <circle cx="34" cy="50" r="9" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M34,50 V44 M34,50 l4,3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="32" y="38" width="4" height="3" fill="#1a4b2e"/>
  <foreignObject x="44" y="43.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta t$</div></foreignObject>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{energy over time}$</div></foreignObject>
  <foreignObject x="436" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="520" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M9,52 L61,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M57.1,49.8 L61,52 L57.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M9,52 L9,5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M6.8,8.9 L9,5 L11.2,8.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="10.5" y="0" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <rect x="9" y="24" width="37" height="28" fill="#dfe6d5"/>
  <path d="M9,24 H46" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,24 V52" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="22" y="33" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  </g>
  <foreignObject x="794" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{steady power, duration known}$</div></foreignObject>
  <foreignObject x="794" y="73" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy}$</div></foreignObject>
  <rect x="888" y="71" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="892" y="72.5" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="12" y="5" width="40" height="54" rx="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="17" y="10" width="30" height="14" rx="2" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <foreignObject x="18" y="11.5" width="28" height="12" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10px;color:#1a4b2e">$\text{kWh}$</div></foreignObject>
  <circle cx="32" cy="42" r="11" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,42 L39,35" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="32" cy="42" r="2" fill="#1a4b2e"/>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{kilowatt-hours}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to joules}$</div></foreignObject>
  <rect x="78" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3.6\,\text{MJ}$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$W_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="31" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$W_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="39.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{useful and input energy}$</div></foreignObject>
  <foreignObject x="436" y="157" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="568" y="155" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="156.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <rect x="10" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="9.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_1$</div></foreignObject>
  <rect x="27" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="26.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_2$</div></foreignObject>
  <rect x="44" y="24" width="11" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="43.5" y="27.5" width="12" height="11" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:9.5px;color:#1a4b2e">$\eta_3$</div></foreignObject>
  <path d="M1,33 L9,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M5.9,31.3 L9,33 L5.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,33 L26,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.9,31.3 L26,33 L22.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38.5,33 L43,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.9,31.3 L43,33 L39.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M55.5,33 L63,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M59.9,31.3 L63,33 L59.9,34.7" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_1$</div></foreignObject>
  <foreignObject x="53" y="7.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$E_4$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{several devices in a row}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{multiply efficiencies}$</div></foreignObject>
  <rect x="794" y="168" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="169.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="6" y="44" width="36" height="12" rx="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="50" r="4.5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M24,44 C15,36 21,29 24,14 C28,27 36,32 32,44 Z" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2" stroke-linejoin="round"/>
  <foreignObject x="47" y="45.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M38,28 L54,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.6,15.2 L54,14 L52.1,19.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="52" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{fuel, heating value}$</div></foreignObject>
  <foreignObject x="78" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of combustion}$</div></foreignObject>
  <rect x="78" y="252" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="253.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <path d="M3,46 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="4" y="30" width="18" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M40,30 H58 V46 H40 Z" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M22,38 L38,38" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M33.2,35.4 L38,38 L33.2,40.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="24" y="21.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M13,56 H49 M13,52 v8 M49,52 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="43.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="216" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a force moves a distance}$</div></foreignObject>
  <foreignObject x="436" y="241" width="67" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work}$</div></foreignObject>
  <rect x="511" y="239" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="515" y="240.5" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

In the exam a solution starts with recognising which sign the problem gives and writing its law before the numbers. Energy and power are different quantities: the kilowatt tells the rate, the kilowatt-hour the amount.

This also answers the opening question. Ten litres of petrol contain about $7.5\,\text{kg} \cdot 43\,\text{MJ/kg} \approx 320\,\text{MJ} \approx 90\,\text{kWh}$ of energy, more than a $40\,\text{kWh}$ battery. Charging still takes a long time, because the power of the socket is small: $40\,\text{kWh} : 2.3\,\text{kW} \approx 17\,\text{h}$.

## Formula: Energy, power and efficiency

### Conservation and power

In an isolated system, which no energy enters or leaves, the total energy stays the same:

```latex
E_\text{initial} = E_\text{final}
```

where each side is the sum of all forms of energy, internal energy included. Power is the energy transformed or transferred per unit time:

```kaavat
power :: P = \frac{\Delta E}{\Delta t}
```

where $P$ is the power (W), $\Delta E$ the energy (J) and $\Delta t$ the time (s). For uneven use the formula gives the average power; at constant power $E = P\,t$. The kilowatt-hour is a unit of energy, and it is converted by substitution:

```latex
1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3.6\,\text{MJ}
```

```pysahdy
Is the kilowatt-hour a unit of power or of energy, and how many joules is it?
---
The kilowatt-hour is a unit of energy, and $1\,\text{kWh} = 3.6\,\text{MJ}$. The kilowatt, in turn, is a unit of power.
```

### Efficiency and the energy chain

```kaavat
efficiency :: \eta = \frac{W_\text{a}}{W_\text{o}} = \frac{P_\text{a}}{P_\text{o}}
```

where $\eta$ is the efficiency, $W_\text{a}$ and $P_\text{a}$ the useful energy and power given, and $W_\text{o}$ and $P_\text{o}$ the energy and power taken in. The ratio of the powers can be used when the device runs steadily. Energy is conserved, so $W_\text{o} = W_\text{a} + W_\text{h}$, where $W_\text{h}$ is the losses. The efficiency is at most $100\,\%$; it depends on what is defined as useful.

An energy chain has successive stages, and the useful power given by each stage is the power taken in by the next. The example plant in the figure has three stages with the efficiencies $\eta_1$, $\eta_2$ and $\eta_3$. Of the fuel power of $500\,\text{MW}$, $198\,\text{MW}$ becomes electricity, so the efficiency of the whole plant is $\eta = \tfrac{198\,\text{MW}}{500\,\text{MW}} \approx 0.40$. The widths of the bands are to scale, and the outgoing bands are together as wide as the incoming one.

<svg data-fig="ketju" viewBox="0 0 420 476" role="img" aria-label="A to-scale energy flow diagram of a condensing power plant. From the left comes the fuel power of 500 MW as a wide grey band. In the first stage, the boiler, the efficiency is 0.90: an orange loss band of 50 MW turns down from the band, and 450 MW remains. In the second stage, the steam cycle, the efficiency is 0.45: a wide loss band of 247.5 MW turns down, and 202.5 MW remains. In the third stage, the generator and the transformer, the efficiency is 0.98 and the loss only 4.0 MW. A green band of electricity leaves to the right, 198.5 MW, that is, about 40 per cent of the fuel power. The losses are transferred to the surroundings as waste heat." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-energia-ketju.webp" x="0" y="0" width="420" height="475.1" preserveAspectRatio="none"/>
  <foreignObject x="57.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\eta_1 = 0.90$</div></foreignObject>
  <foreignObject x="157.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\eta_2 = 0.45$</div></foreignObject>
  <foreignObject x="257.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\eta_3 = 0.98$</div></foreignObject>
  <foreignObject x="23" y="144" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$500\,\text{MW}$</div></foreignObject>
  <foreignObject x="113" y="144" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$450\,\text{MW}$</div></foreignObject>
  <foreignObject x="202.5" y="80" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$202.5\,\text{MW}$</div></foreignObject>
  <foreignObject x="323" y="148.5" width="83" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:18px;color:#2b8a3e">$198.5\,\text{MW}$</div></foreignObject>
  <foreignObject x="295" y="176.5" width="111" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:18px;color:#2b8a3e">$\text{electricity}$</div></foreignObject>
  <foreignObject x="90" y="324" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$50\,\text{MW}$</div></foreignObject>
  <foreignObject x="202.5" y="324" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$247.5\,\text{MW}$</div></foreignObject>
  <foreignObject x="332" y="292" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$4.0\,\text{MW}$</div></foreignObject>
  <foreignObject x="8" y="324" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{losses:}$</div></foreignObject>
  <foreignObject x="8" y="376" width="94" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\eta_1\ \text{boiler}$</div></foreignObject>
  <foreignObject x="8" y="404" width="136" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\eta_2\ \text{steam cycle}$</div></foreignObject>
  <foreignObject x="8" y="432" width="271" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\eta_3\ \text{generator and transformer}$</div></foreignObject>
</svg>

```johda
An energy chain has three successive stages with the efficiencies $\eta_1$, $\eta_2$ and $\eta_3$. Derive the efficiency $\eta$ of the whole chain in terms of the efficiencies of the stages.
---
By the definition of efficiency the efficiency of the whole chain is $\eta = \tfrac{P_\text{a}}{P_\text{o}}$, where $P_\text{o}$ is the power taken in by the first stage and $P_\text{a}$ the useful power given by the last stage. Denote the powers given by the stages $P_1$, $P_2$ and $P_3 = P_\text{a}$. The efficiency gives the power given by each stage from the power it takes in, and the power a stage takes in is the power given by the stage before it:

$$\begin{aligned} P_1 &= \eta_1 P_\text{o} \\ P_2 &= \eta_2 P_1 \\ P_3 &= \eta_3 P_2 \end{aligned}$$

Substitute the powers one after another:

$$P_\text{a} = P_3 = \eta_3\,\eta_2\,\eta_1\,P_\text{o}$$

Divide by the power taken in:

$$\eta = \frac{P_\text{a}}{P_\text{o}} = \eta_1\,\eta_2\,\eta_3$$

The efficiencies are multiplied. Each of them is less than $1$, so the efficiency of the whole chain is smaller than that of any single stage.
```

```pysahdy
The efficiencies of the stages of the chain are $0.90$, $0.45$ and $0.98$. Why is the efficiency of the whole chain smaller than $0.45$?
---
The efficiencies are multiplied together, and each is below $1$. Every stage reduces the useful power, so the product is smaller than the smallest factor.
```

### Sources of energy

The energy released from a fuel and the work done by a force are

```kaavat
heat released in combustion :: Q = Hm
work done by a force :: W = Fs
```

where $Q$ is the heat released (J), $H$ the heat of combustion ($\text{MJ/kg}$) and $m$ the mass burnt (kg); $Q = Hm$ holds when the fuel burns completely and $H$ is the heat of combustion for its actual moisture content. In the work, $F$ is a constant force in the direction of motion (N) and $s$ the distance (m). In steady lifting $W = mgh$, where $g = 9.81\,\text{m/s}^2$ and $h$ is the lifting height.

## Common mistakes {Virheet}

- **Power and energy mixed up.** “The power of the panel is $1.2\,\text{kWh}$” is a mistake: power is in kilowatts, energy in kilowatt-hours. A high-power device does not use much energy if it is on only for a moment.
- **Efficiencies added or subtracted.** In a chain they are multiplied, so the efficiency of the whole chain is smaller than that of the weakest stage.
- **The wrong denominator.** The loss percentage and the efficiency are always calculated from the energy taken in, not from the energy given.
- **Minutes as hours.** $30\,\text{min} = 30 \cdot \tfrac{1}{60}\,\text{h} = 0.50\,\text{h}$; the product of power and time is in kilowatt-hours only when the time is in hours.
- **Losses “disappear”.** Losses are energy that has been transformed into a useless form, usually internal energy, which is transferred to the surroundings as heat.
- **The overall efficiency of combined heat and power compared with an electrical efficiency.** Electricity and district heat are not equally valuable, so the numbers tell different things.

## Review if needed {Kertaa}

- Forms of energy and the conservation law: [*Forms of energy and conservation of energy*](fy2-1.html), chains and prefixes: [*Energy transformations and the joule*](fy2-2.html).
- Power and the kilowatt-hour: [*Power*](fy2-3.html). Efficiency and the energy flow diagram: [*Efficiency*](fy2-4.html).
- Heat of combustion: [*Fuels and heat of combustion*](fy2-5.html). Comparing production methods: [*Ways of producing energy and how they compare*](fy2-6.html).
- Transmission losses and storage: [*Transferring energy: electricity and heat*](fy2-7.html). Emissions: [*Energy production, the environment and climate change*](fy2-8.html).
- Work and the work of lifting: [*Work and energy*](fy3-2.html). The chain of a power plant and combined heat and power: [*Energy production and the efficiency of power plants*](fy3-15.html).

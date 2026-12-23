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

<svg data-fig="kartta" viewBox="0 0 380 1928" role="img" aria-label="Recognition chart: how do I know which law to use? Start by listing the forms of energy and see which sign of the task fits. Under each sign is a situation picture. Isolated system: energy is conserved, so the energy at the start equals the energy at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Energy over time: power is the change in energy divided by the time. The picture shows energy delta E going to a lamp and, beside it, a stopwatch showing the time delta t. Steady power, duration known: energy is power times time. The picture is a graph of power against time; the rectangle under the horizontal line is the energy E. Kilowatt-hours: convert to joules, one kilowatt-hour is 3.6 megajoules. The picture shows an electricity meter marked kilowatt-hour. Useful energy and energy taken in: efficiency is the useful energy divided by the energy taken in. The picture shows a wide arrow, the energy taken in W o, splitting into a narrower arrow of useful energy W a and a grey arrow of heat Q. Several devices in a row: multiply the efficiencies of the stages. The picture shows energy passing through three devices, eta one, eta two and eta three, one after another. Fuel, heat of combustion: the heat released is the heat of combustion times the mass. The picture shows a burning log of mass m giving off heat Q. A force moves a body a distance: work is force times distance. The picture shows a box pulled to the right by a force F and moved a distance s." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1816" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{forms of energy first, then the sign}$</div></foreignObject>
  <line x1="14" y1="217" x2="30" y2="217" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{isolated system}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy is conserved}$</div></foreignObject>
  <rect x="44" y="170" width="220" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="173" width="212" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{initial} = E_\text{final}$</div></foreignObject>
  <rect x="40" y="202" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,206) scale(1.6)">
  <path d="M10,14 C26,50 44,58 70,58 L134,58" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="10" y1="12" x2="118" y2="12" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <circle cx="12" cy="10" r="5" fill="#d9b26a" stroke="#1f2933" stroke-width="1.5"/>
  <circle cx="60" cy="52" r="5" fill="#d9b26a" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="70" y1="46" x2="95" y2="46" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="46" x2="88" y2="50.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="96" y1="46" x2="88" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="100" y="39.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="122" y1="14" x2="122" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="14" x2="126" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="58" x2="126" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="29.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  </g>
  <line x1="14" y1="454" x2="30" y2="454" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="350" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="360.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{energy over time}$</div></foreignObject>
  <line x1="40" y1="390" x2="362" y2="390" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="396" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="232" y="394" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="397" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = \Delta E/\Delta t$</div></foreignObject>
  <rect x="40" y="424" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,428) scale(1.6)">
  <circle cx="84" cy="28" r="13" fill="#fff3bf" stroke="#1f2933" stroke-width="2"/>
  <rect x="78" y="41" width="12" height="7" rx="1" fill="#6c757d" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="69.5" y1="19.5" x2="66" y2="17.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="78" y1="12" x2="77" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="90" y1="12" x2="91" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="98.5" y1="19.5" x2="102" y2="17.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <path d="M78,32 L81,24 L84,32 L87,24 L90,32" fill="none" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M4,36 L44,36 L44,41 L58,30 L44,19 L44,24 L4,24 Z" fill="#ffc078" stroke-linejoin="round"/>
  <foreignObject x="20.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta E$</div></foreignObject>
  <circle cx="122" cy="42" r="11" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="119" y="27" width="6" height="4" fill="#1f2933"/>
  <line x1="122" y1="42" x2="122" y2="35" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="122" y1="42" x2="127" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112.5" y="55.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta t$</div></foreignObject>
  </g>
  <line x1="14" y1="676" x2="30" y2="676" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="572" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="582.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{steady power, duration known}$</div></foreignObject>
  <line x1="40" y1="612" x2="362" y2="612" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="618" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{energy}$</div></foreignObject>
  <rect x="238" y="616" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="619" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = Pt$</div></foreignObject>
  <rect x="40" y="646" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,650) scale(1.6)">
  <line x1="20" y1="60" x2="133" y2="60" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="134" y1="60" x2="126" y2="64.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="134" y1="60" x2="126" y2="55.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="60" x2="20" y2="7" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="20" y1="6" x2="24.5" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="6" x2="15.5" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="119" y="62.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$t$</div></foreignObject>
  <foreignObject x="25" y="-2.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$P$</div></foreignObject>
  <rect x="20" y="24" width="84" height="36" fill="#ffc078" fill-opacity="0.6"/>
  <line x1="20" y1="24" x2="104" y2="24" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="104" y1="24" x2="104" y2="60" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <foreignObject x="55" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E$</div></foreignObject>
  </g>
  <line x1="14" y1="913" x2="30" y2="913" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="794" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="804.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{kilowatt-hours}$</div></foreignObject>
  <line x1="40" y1="834" x2="362" y2="834" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="840" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to joules}$</div></foreignObject>
  <rect x="44" y="866" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="869" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1\,\text{kWh} = 3.6\,\text{MJ}$</div></foreignObject>
  <rect x="40" y="898" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,902) scale(1.6)">
  <rect x="44" y="6" width="56" height="62" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="52" y="12" width="40" height="14" rx="2" fill="#eef5f9" stroke="#1f2933" stroke-width="1.5"/>
  <foreignObject x="54" y="12.5" width="36" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\text{kWh}$</div></foreignObject>
  <circle cx="72" cy="46" r="12" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="72" y1="46" x2="79" y2="41" stroke="#e8590c" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="72" cy="46" r="2" fill="#1f2933"/>
  </g>
  <line x1="14" y1="1150" x2="30" y2="1150" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1046" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1056.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{useful and input energy}$</div></foreignObject>
  <line x1="40" y1="1086" x2="362" y2="1086" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1092" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="232" y="1090" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1093" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W_\text{a}/W_\text{o}$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <path d="M4,45 L48,45 L48,45 L48,34 L48,23 L48,23 L4,23 Z" fill="#ffc078" stroke-linejoin="round"/>
  <path d="M48,33 L98,33 L98,38 L112,26 L98,14 L98,19 L48,19 Z" fill="#e8590c" stroke-linejoin="round"/>
  <path d="M46.5,45.5 L89,62 L88,66 L100,62 L93.5,51 L92,54.5 L49.5,38.5 Z" fill="#d0d5da" stroke-linejoin="round"/>
  <foreignObject x="14.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$W_\text{o}$</div></foreignObject>
  <foreignObject x="114" y="19.5" width="28" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$W_\text{a}$</div></foreignObject>
  <foreignObject x="111" y="55.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="1372" x2="30" y2="1372" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{several devices in a row}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{multiply efficiencies}$</div></foreignObject>
  <rect x="222" y="1312" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="226" y="1315" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = \eta_1\eta_2\eta_3$</div></foreignObject>
  <rect x="40" y="1342" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1346) scale(1.6)">
  <rect x="23" y="24" width="26" height="26" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="26.5" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\eta_1$</div></foreignObject>
  <rect x="59" y="24" width="26" height="26" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="62.5" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\eta_2$</div></foreignObject>
  <rect x="95" y="24" width="26" height="26" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="98.5" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\eta_3$</div></foreignObject>
  <line x1="4" y1="37" x2="14" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M21,37 L13,40.5 L13,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="49" y1="37" x2="52" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M59,37 L51,40.5 L51,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="85" y1="37" x2="88" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M95,37 L87,40.5 L87,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <line x1="121" y1="37" x2="133" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M140,37 L132,40.5 L132,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="2.5" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E_1$</div></foreignObject>
  <foreignObject x="122.5" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E_4$</div></foreignObject>
  </g>
  <line x1="14" y1="1594" x2="30" y2="1594" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1490" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1500.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{fuel, heating value}$</div></foreignObject>
  <line x1="40" y1="1530" x2="362" y2="1530" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1536" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of combustion}$</div></foreignObject>
  <rect x="262" y="1534" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1537" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = Hm$</div></foreignObject>
  <rect x="40" y="1564" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1568) scale(1.6)">
  <rect x="38" y="46" width="64" height="14" rx="6" fill="#b98750" stroke="#7a5524" stroke-width="2"/>
  <circle cx="40" cy="53" r="6" fill="#d9b26a" stroke="#7a5524" stroke-width="2"/>
  <path d="M70,46 C58,36 66,28 70,14 C74,26 86,30 80,46 Z" fill="#e8590c" stroke="#c2410c" stroke-width="2" stroke-linejoin="round"/>
  <path d="M70,46 C65,40 68,36 70,30 C74,36 78,40 74,46 Z" fill="#ffd43b" stroke-linejoin="round"/>
  <foreignObject x="63" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="92" y1="30" x2="116" y2="17.5" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M122,14 L116.5,21 L113,14.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="128" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="1816" x2="30" y2="1816" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1712" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1722.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a force moves a distance}$</div></foreignObject>
  <line x1="40" y1="1752" x2="362" y2="1752" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1758" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work}$</div></foreignObject>
  <rect x="238" y="1756" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1759" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = Fs$</div></foreignObject>
  <rect x="40" y="1786" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1790) scale(1.6)">
  <line x1="8" y1="52" x2="136" y2="52" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="26" y="34" width="28" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <rect x="94" y="34" width="28" height="18" rx="2" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-dasharray="3 3"/>
  <line x1="54" y1="43" x2="77" y2="43" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M84,43 L76,46.5 L76,39.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="58.5" y="25.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="40" y1="58" x2="108" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="40" y1="54" x2="40" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="108" y1="54" x2="108" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="67" y="60.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$s$</div></foreignObject>
  </g>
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

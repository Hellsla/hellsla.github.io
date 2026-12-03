# Pressure, gases and the heat engine

> **Why** must the pressure of a car's tyres be checked when a hard frost sets in, even though no air has leaked from the tyres?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a frosty morning in a yard. On the left a garage whose door is open and in which a warm light is on; a compressed-air hose hangs on the wall. In the yard stands a car that has been outside all night: there is frost on its roof and windows. The red column of the thermometer on the outer wall of the garage is low. In the background snowy spruces and a pale morning sky." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-kaasut-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

The problems of this lesson revolve around one quantity: **pressure is the force perpendicular to a surface divided by the area**. In a liquid, pressure comes from the weight of the liquid above, so it increases with depth. In a gas, it comes from the collisions of the particles with the walls of the container, so it depends on the amount, the volume and the temperature of the gas. When the pressure of a gas pushes a piston, the gas does work, and in this way a heat engine turns part of the heat into work.

The gas problems of the exam need two checks before the numbers. **The temperature in kelvins**, because the gas laws are proportionalities that start from absolute zero. **The total pressure**, because a pressure gauge usually shows only the gauge pressure, and the particles of the gas produce the whole pressure.

<svg data-fig="kartta" viewBox="0 0 380 2180" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the situation and see which sign of the task fits. Under each sign is a situation picture. A force spread over an area: pressure is force divided by area. The picture shows a plate of area A pressed down by a force F. Depth in a liquid: the pressure of the liquid is density times the acceleration of free fall times depth. The picture shows a tank of liquid of density rho and a depth h from the surface. Depth and air pressure: the total pressure is the pressure at the surface, usually air pressure, plus the pressure of the liquid. The picture shows air pressure p zero pressing the surface of the liquid and the depth h. The amount of substance is known: use the equation of state, pressure times volume is the amount times the gas constant times temperature. The picture shows a vessel of gas and its quantities p, V, T and n. The state changes, the amount does not: write two states, the product of pressure and volume divided by temperature is the same at the start and at the end. The picture shows a gas going from state one to state two, each with p, V and T. Temperature in degrees Celsius: convert to kelvins by adding 273.15. The picture shows a thermometer whose reading theta is in degrees Celsius and from which the temperature T in kelvins follows. Constant pressure, volume changes: the magnitude of the work is the pressure times the change in volume. The picture shows the piston of a gas moving and the volume changing by delta V at constant pressure p. Internal energy changes: the first law of thermodynamics, the change in internal energy is heat plus work. The picture shows heat Q added to a gas and a piston doing work W on it. A machine takes in heat and does work: the efficiency of a heat engine is the work divided by the heat taken in. The picture shows a machine taking in heat Q one, doing work W and giving out heat Q two." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2068" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{situation first, then the sign}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{force spread over an area}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pressure}$</div></foreignObject>
  <rect x="238" y="142" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="145" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <rect x="46" y="40" width="52" height="14" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="72" y1="8" x2="72" y2="31" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,38 L68.5,30 L75.5,30 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="82" y="11.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="65" y="56.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{depth in a liquid}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liquid pressure}$</div></foreignObject>
  <rect x="238" y="364" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="367" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <path d="M30,14 L30,60 L114,60 L114,14" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="26" width="82" height="33" fill="#cfe5f5"/>
  <line x1="30" y1="26" x2="114" y2="26" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="122" y1="26" x2="122" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="26" x2="126" y2="26" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="52" x2="126" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="32.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  <circle cx="72" cy="52" r="3" fill="#1f2933"/>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\rho$</div></foreignObject>
  </g>
  <line x1="14" y1="661" x2="30" y2="661" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{depth and air pressure}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total pressure}$</div></foreignObject>
  <rect x="44" y="614" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="617" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <rect x="40" y="646" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,650) scale(1.6)">
  <path d="M30,14 L30,60 L114,60 L114,14" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="26" width="82" height="33" fill="#cfe5f5"/>
  <line x1="30" y1="26" x2="114" y2="26" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="122" y1="26" x2="122" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="26" x2="126" y2="26" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="52" x2="126" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="32.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  <circle cx="72" cy="52" r="3" fill="#1f2933"/>
  <foreignObject x="47" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\rho$</div></foreignObject>
  <line x1="46" y1="2" x2="46" y2="21" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="46" y1="22" x2="41.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="46" y1="22" x2="50.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="2" x2="72" y2="21" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="22" x2="67.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="22" x2="76.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="2" x2="98" y2="21" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="22" x2="93.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="22" x2="102.5" y2="14" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="7" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$p_0$</div></foreignObject>
  </g>
  <line x1="14" y1="898" x2="30" y2="898" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="794" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="804.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{amount (mol) known}$</div></foreignObject>
  <line x1="40" y1="834" x2="362" y2="834" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="840" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equation of state}$</div></foreignObject>
  <rect x="238" y="838" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="841" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <rect x="40" y="868" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,872) scale(1.6)">
  <rect x="22" y="12" width="66" height="50" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="63" cy="41" r="2.8" fill="#1971c2"/>
  <circle cx="50" cy="30" r="2.8" fill="#1971c2"/>
  <circle cx="37" cy="53" r="2.8" fill="#1971c2"/>
  <circle cx="74" cy="42" r="2.8" fill="#1971c2"/>
  <circle cx="61" cy="31" r="2.8" fill="#1971c2"/>
  <circle cx="48" cy="20" r="2.8" fill="#1971c2"/>
  <circle cx="35" cy="43" r="2.8" fill="#1971c2"/>
  <circle cx="72" cy="32" r="2.8" fill="#1971c2"/>
  <circle cx="59" cy="21" r="2.8" fill="#1971c2"/>
  <foreignObject x="112" y="9.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$p$</div></foreignObject>
  <foreignObject x="112" y="23.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V$</div></foreignObject>
  <foreignObject x="112" y="37.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$T$</div></foreignObject>
  <foreignObject x="112" y="51.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n$</div></foreignObject>
  </g>
  <line x1="14" y1="1135" x2="30" y2="1135" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1016" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1026.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{state changes, amount does not}$</div></foreignObject>
  <line x1="40" y1="1056" x2="362" y2="1056" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1062" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{two states}$</div></foreignObject>
  <rect x="44" y="1088" width="180" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1091" width="172" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <rect x="8" y="22" width="44" height="38" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="21" cy="51" r="2.8" fill="#1971c2"/>
  <circle cx="30" cy="30" r="2.8" fill="#1971c2"/>
  <circle cx="39" cy="31" r="2.8" fill="#1971c2"/>
  <circle cx="20" cy="32" r="2.8" fill="#1971c2"/>
  <circle cx="29" cy="33" r="2.8" fill="#1971c2"/>
  <foreignObject x="10" y="3.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$p_1V_1T_1$</div></foreignObject>
  <line x1="58" y1="41" x2="81" y2="41" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="82" y1="41" x2="74" y2="45.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="41" x2="74" y2="36.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <rect x="92" y="28" width="44" height="32" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="127" cy="39" r="2.8" fill="#1971c2"/>
  <circle cx="108" cy="46" r="2.8" fill="#1971c2"/>
  <circle cx="117" cy="37" r="2.8" fill="#1971c2"/>
  <circle cx="126" cy="44" r="2.8" fill="#1971c2"/>
  <circle cx="107" cy="51" r="2.8" fill="#1971c2"/>
  <foreignObject x="94" y="9.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$p_2V_2T_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1387" x2="30" y2="1387" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{temperature in degrees Celsius}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to kelvins}$</div></foreignObject>
  <rect x="44" y="1340" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1343" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273.15\,\text{K}$</div></foreignObject>
  <rect x="40" y="1372" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1376) scale(1.6)">
  <rect x="52" y="8" width="12" height="46" rx="6" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="58" cy="58" r="8" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="55" y="26" width="6" height="30" fill="#c92a2a"/>
  <line x1="66" y1="14" x2="74" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="66" y1="24" x2="74" y2="24" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="66" y1="34" x2="74" y2="34" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="66" y1="44" x2="74" y2="44" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="36" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$\theta$</div></foreignObject>
  <foreignObject x="80" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$T$</div></foreignObject>
  <line x1="96" y1="37" x2="119" y2="37" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="120" y1="37" x2="112" y2="41.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="120" y1="37" x2="112" y2="32.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  </g>
  <line x1="14" y1="1624" x2="30" y2="1624" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1520" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1530.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{constant pressure, volume changes}$</div></foreignObject>
  <line x1="40" y1="1560" x2="362" y2="1560" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1566" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work done}$</div></foreignObject>
  <rect x="232" y="1564" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1567" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <path d="M18,14 L18,60 L100,60 L100,14" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="18" y="22" width="82" height="5" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <rect x="19" y="27" width="80" height="32" fill="#e7f0f9"/>
  <rect x="70" y="22" width="30" height="5" rx="1" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-dasharray="3 2"/>
  <line x1="58" y1="4" x2="58" y2="19" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="58" y1="20" x2="53.5" y2="12" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="58" y1="20" x2="62.5" y2="12" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="66" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$p$</div></foreignObject>
  <line x1="108" y1="22" x2="108" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="116" y="19.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta V$</div></foreignObject>
  </g>
  <line x1="14" y1="1846" x2="30" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{internal energy changes}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1st law}$</div></foreignObject>
  <rect x="232" y="1786" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1789" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <rect x="24" y="24" width="66" height="36" rx="2" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="65" cy="33" r="2.8" fill="#1971c2"/>
  <circle cx="52" cy="36" r="2.8" fill="#1971c2"/>
  <circle cx="39" cy="39" r="2.8" fill="#1971c2"/>
  <circle cx="76" cy="42" r="2.8" fill="#1971c2"/>
  <circle cx="63" cy="45" r="2.8" fill="#1971c2"/>
  <circle cx="50" cy="48" r="2.8" fill="#1971c2"/>
  <circle cx="37" cy="51" r="2.8" fill="#1971c2"/>
  <circle cx="74" cy="34" r="2.8" fill="#1971c2"/>
  <circle cx="61" cy="37" r="2.8" fill="#1971c2"/>
  <rect x="24" y="18" width="66" height="6" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="56" y1="2" x2="56" y2="9" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M56,16 L52.5,8 L59.5,8 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="66" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$W$</div></foreignObject>
  <line x1="128" y1="48" x2="101" y2="48" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M94,48 L102,44.5 L102,51.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="114" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="2068" x2="30" y2="2068" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1964" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1974.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{machine takes heat, does work}$</div></foreignObject>
  <line x1="40" y1="2004" x2="362" y2="2004" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="2010" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="238" y="2008" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="2011" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <rect x="40" y="2038" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,2042) scale(1.6)">
  <rect x="46" y="24" width="44" height="28" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M62,4 L62,12 L59,12 L68,22 L77,12 L74,12 L74,4 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="94" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$Q_1$</div></foreignObject>
  <path d="M90,44 L118,44 L118,47 L128,38 L118,29 L118,32 L90,32 Z" fill="#2f9e44" stroke-linejoin="round"/>
  <foreignObject x="114" y="19.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$W$</div></foreignObject>
  <path d="M63,54 L63,64 L61,64 L68,72 L75,64 L73,64 L73,54 Z" fill="#d0d5da" stroke-linejoin="round"/>
  <foreignObject x="94" y="57.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$Q_2$</div></foreignObject>
  </g>
</svg>

The opening question is answered with these two checks. In the warm garage ($+20\,{}^\circ\text{C}$) the gauge showed a gauge pressure of $230\,\text{kPa}$, so the total pressure was $101\,\text{kPa} + 230\,\text{kPa} = 331\,\text{kPa}$. When the volume of the tyre stays almost the same, the total pressure is proportional to the kelvin temperature: after a night of frost ($-20\,{}^\circ\text{C}$) it is $$
\begin{aligned}
&331\,\text{kPa} \cdot 253\,\text{K} : 293\,\text{K} \\
&\approx 286\,\text{kPa}
\end{aligned}
$$. The gauge now shows only about $185\,\text{kPa}$, even though no air has leaked.

<svg data-fig="rengas" viewBox="0 0 480 330" role="img" aria-label="Bar chart to scale: the total pressure of the air in a tyre at two temperatures. Each horizontal bar is divided into two parts: the air pressure 101 kPa and the gauge pressure shown by the gauge. In the warm garage, +20 °C, the gauge pressure is 230 kPa and the total pressure 331 kPa. After a night of frost, −20 °C, the total pressure is 286 kPa and the gauge pressure 185 kPa. The total pressure has decreased in the ratio of the kelvin temperatures, but the gauge reading has decreased by 45 kPa, that is, by about a fifth." style="max-width:100%;font-size:20px">
  <line x1="140" y1="40" x2="140" y2="268" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="240" y1="40" x2="240" y2="268" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="340" y1="40" x2="340" y2="268" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="50" y="26" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#c92a2a">$+20\,{}^\circ\text{C}$</div></foreignObject>
  <rect x="40" y="60" width="101" height="46" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <rect x="141" y="60" width="230" height="46" fill="#f2a69c" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="76" y="71" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$p_0$</div></foreignObject>
  <foreignObject x="221" y="71" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\Delta p = 230$</div></foreignObject>
  <foreignObject x="379" y="71" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$331\,\text{kPa}$</div></foreignObject>
  <foreignObject x="50" y="138" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#1971c2">$-20\,{}^\circ\text{C}$</div></foreignObject>
  <rect x="40" y="172" width="101" height="46" fill="#f1dfb5" stroke="#1f2933" stroke-width="2"/>
  <rect x="141" y="172" width="185" height="46" fill="#d0e6fb" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="76" y="183" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$p_0$</div></foreignObject>
  <foreignObject x="198.5" y="183" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\Delta p = 185$</div></foreignObject>
  <foreignObject x="334" y="183" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$286\,\text{kPa}$</div></foreignObject>
  <line x1="39" y1="268" x2="392" y2="268" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M404,268 L391,274 L391,262 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="40" y1="269" x2="40" y2="40" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="140" y1="268" x2="140" y2="275" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="120.5" y="280" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$100$</div></foreignObject>
  <line x1="240" y1="268" x2="240" y2="275" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="220.5" y="280" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$200$</div></foreignObject>
  <line x1="340" y1="268" x2="340" y2="275" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="320.5" y="280" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$300$</div></foreignObject>
  <foreignObject x="16" y="280" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:20px;color:#6b7480">$0$</div></foreignObject>
  <foreignObject x="410" y="256" width="74" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$p\ (\text{kPa})$</div></foreignObject>
</svg>

```pysahdy
Why is the gauge reading $230\,\text{kPa}$ not used directly when calculating the gas pressure?
---
The gauge shows only the gauge pressure, but the gas particles produce the whole pressure. So atmospheric pressure is added: $101\,\text{kPa} + 230\,\text{kPa} = 331\,\text{kPa}$.
```

## Formula: Pressure, gases and the heat engine

### Pressure and pressure in a liquid

```kaavat
pressure caused by a force :: p = \frac{F}{A}
```

where $p$ is the pressure ($\text{Pa}$), $F$ the force perpendicular to the surface ($\text{N}$) and $A$ the area ($\text{m}^2$). In a liquid at rest, at the depth $h$

```kaavat
hydrostatic pressure :: p = \rho g h
```

where $\rho$ is the density of the liquid ($\text{kg/m}^3$) and $g = 9.81\,\text{m/s}^2$. The hydrostatic pressure is the gauge pressure, and it depends only on the depth and the density, not on the shape of the container. The total pressure at the depth $h$ is $p_0 + \rho g h$, where $p_0$ is the pressure at the surface, usually the air pressure of about $101\,\text{kPa}$. The force caused by pressure is always perpendicular to the surface.

### The state of a gas

```kaavat
ideal gas law :: pV = nRT
```

where $V$ is the volume ($\text{m}^3$), $n$ the amount of substance ($\text{mol}$), $R = 8.31\,\tfrac{\text{J}}{\text{mol}\cdot\text{K}}$ and $T$ the temperature in kelvins. The amount of substance is obtained from the mass, $n = m/M$, where $M$ is the molar mass. The equation holds for a dilute gas, when the pressure is not very high and the temperature not very low. When the amount of gas stays the same,

```kaavat
combined gas law (constant amount of gas) :: \frac{pV}{T} = \text{constant}
```

that is, for two states $\tfrac{p_1 V_1}{T_1} = \tfrac{p_2 V_2}{T_2}$. From it follow the special cases: at constant temperature Boyle's law $p_1V_1 = p_2V_2$, at constant pressure $V \propto T$ and at constant volume $p \propto T$. The kelvin temperature is

```latex
T = \theta + 273.15\,\text{K}
```

where $\theta$ is the numerical value of the Celsius temperature. In an experiment, absolute zero is obtained by extending the $(\theta, p)$ or $(\theta, V)$ line to zero. It is a prediction of the model: a real gas condenses into a liquid before that.

```pysahdy
Why is extending the line to zero pressure only a prediction of the gas model?
---
A real gas condenses into a liquid before the temperature gets there, so extending the line to zero is a prediction of the gas model.
```

### Work done by a gas and the heat engine

A gas expanding at constant pressure does work, and work is done on a compressed gas:

```kaavat
work done by an expanding gas / on a compressed gas :: W = p\Delta V
```

where $\Delta V$ is the magnitude of the change in volume ($\text{m}^3$); the work is the area under the ($V$, $p$) graph. The work done by the gas is written $W_\text{k}$ ($\text{J}$): at constant pressure an expanding gas does the work $W_\text{k} = p\Delta V$. In the formula of the MAFY table this work is written $W$. By the first law of thermodynamics the internal energy of the gas changes by

```kaavat
first law of thermodynamics :: \Delta U = Q + W
```

where $Q$ is the heat transferred to the gas ($\text{J}$) and $W$ the work done on the gas ($\text{J}$); it is the opposite of the work done by the gas, $W = -W_\text{k}$. In the tasks the first law is therefore written $\Delta U = Q - W_\text{k}$: an expanding gas itself does the work $W_\text{k} = p\Delta V$, and the internal energy decreases by this amount. In a compression the work done on the gas is $W = p\Delta V$ and the work done by the gas is negative.

In one cycle a heat engine takes the heat $Q_1$ ($\text{J}$) from a hot source, does the work $W_\text{k}$ ($\text{J}$) and gives the heat $Q_2$ ($\text{J}$) to a colder environment. At the end of the cycle the gas of the engine is in the same state as at the start. The efficiency of the engine is the share of the heat taken in that becomes work. In the formula MAFY writes the work done by the engine as $W$; it is the work $W_\text{k}$ done by the gas of the engine in one cycle.

```kaavat
efficiency of a heat engine :: \eta = \frac{W}{Q_1}
```

```pysahdy
Why is the efficiency of a heat engine always below $100\,\%$?
---
Part of the heat $Q_1$ taken in must be released as heat $Q_2$ to the colder surroundings, so the work $W_\text{k}$ is smaller than $Q_1$.
```

Part of the heat must always be given to a colder place, so the efficiency of a heat engine stays well below $100\,\%$. The smaller the temperature difference $T_1 - T_2$ is compared with the temperature $T_1$ of the hot source, the smaller the share of the heat the engine can turn into work. In a power plant the same is calculated from powers: the electrical power divided by the fuel power.

<svg data-fig="kone" viewBox="0 0 420 470" role="img" aria-label="Energy flows of a heat engine during one cycle, arrow widths to scale. At the top the hot source, whose temperature is T1. From it a wide heat arrow Q1 = 1000 J comes down into the engine. From the engine a narrow green arrow, the work W_k = 350 J, goes to the right, and a heat arrow Q2 = 650 J goes down to the colder environment, whose temperature is T2. The outgoing arrows together are as wide as the incoming arrow." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-kaasut-kone.webp" x="0" y="0" width="420" height="469" preserveAspectRatio="none"/>
  <foreignObject x="149" y="31" width="122" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{hot source } T_1$</div></foreignObject>
  <foreignObject x="222" y="120" width="102" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#e8590c">$Q_1 = 1000\,\text{J}$</div></foreignObject>
  <foreignObject x="115" y="226" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{engine}$</div></foreignObject>
  <foreignObject x="187" y="328" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#e8590c">$Q_2 = 650\,\text{J}$</div></foreignObject>
  <foreignObject x="230" y="188" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#2b8a3e">$W_\text{k} = 350\,\text{J}$</div></foreignObject>
  <foreignObject x="107" y="413" width="206" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$\text{colder environment } T_2$</div></foreignObject>
</svg>

```johda
In one cycle a heat engine takes the heat $Q_1$ from a hot source and gives the heat $Q_2$ to a colder environment. Derive the work $W_\text{k}$ done by the engine in one cycle in terms of the heats $Q_1$ and $Q_2$.
---
Apply the first law of thermodynamics in the form $\Delta U = Q - W_\text{k}$ to the gas of the engine over one cycle. At the end of the cycle the gas is in the same state as at the start, so its internal energy does not change: $\Delta U = 0$.

In one cycle the heat $Q_1$ comes into the gas and the heat $Q_2$ leaves it. The heat transferred to the gas is therefore

$$Q = Q_1 - Q_2$$

The engine itself does the work $W_\text{k}$ on its surroundings, so the work done on the gas is $-W_\text{k}$, just as in an expansion. Substitute into the first law:

$$0 = (Q_1 - Q_2) - W_\text{k}$$

Solve for the work of the engine:

$$W_\text{k} = Q_1 - Q_2$$

The result is the conservation of energy: in the figure the incoming heat $Q_1$ divides into the work $W_\text{k}$ and the heat given out $Q_2$.
```

## Common mistakes {Virheet}

- **Degrees Celsius in a ratio.** The pressure of a gas heated from $20\,{}^\circ\text{C}$ to $40\,{}^\circ\text{C}$ increases by only about $7\,\%$, it does not double: $313\,\text{K} : 293\,\text{K} \approx 1.07$.
- **Gauge pressure in a gas law.** The gauge reading is not the pressure of the gas. Add the air pressure before calculating and subtract it only at the end, if the gauge reading is asked for.
- **Units mixed up.** In the ideal gas law the pressure is in pascals and the volume in cubic metres. Kilopascals and litres work together, because $1\,\text{kPa} \cdot 1\,\textsf{l} = 1\,\text{J}$, but kilopascals and cubic metres give an error of a factor of a thousand.
- **Pressure and force mixed up.** The same force on a small area gives a large pressure. Force is obtained from pressure only by multiplying by the area.
- **Suction pulls.** A suction cup or a straw does not pull anything: the pressure of the outside air pushes when the pressure inside is lower.
- **A heat engine could turn all the heat into work.** Removing friction does not help: the heat $Q_2$ cannot be avoided.

## Review if needed {Kertaa}

- Pressure, gauge pressure and pressure at depth: [*Pressure and hydrostatic pressure*](fy3-4.html).
- Boyle's law and the changes of state of gases: [*Changes of state of a gas and Boyle's law*](fy3-9.html). Amount of substance and the ideal gas law: [*Ideal gas law*](fy3-10.html).
- Extending a line to zero and its uncertainty: [*Determining absolute zero*](fy3-13.html).
- Work done by a gas, the heat engine and the heat pump: [*Work done by a gas and the heat engine*](fy3-11.html). The efficiency of a power plant: [*Energy production and the efficiency of power plants*](fy3-15.html).

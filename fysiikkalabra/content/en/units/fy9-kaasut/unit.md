# Pressure, gases and the heat engine

> **Why** must the pressure of a car's tyres be checked when a hard frost sets in, even though no air has leaked from the tyres?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a frosty morning in a yard. On the left a garage whose door is open and in which a warm light is on; a compressed-air hose hangs on the wall. In the yard stands a car that has been outside all night: there is frost on its roof and windows. The red column of the thermometer on the outer wall of the garage is low. In the background snowy spruces and a pale morning sky." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-kaasut-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

The problems of this lesson revolve around one quantity: **pressure is the force perpendicular to a surface divided by the area**. In a liquid, pressure comes from the weight of the liquid above, so it increases with depth. In a gas, it comes from the collisions of the particles with the walls of the container, so it depends on the amount, the volume and the temperature of the gas. When the pressure of a gas pushes a piston, the gas does work, and in this way a heat engine turns part of the heat into work.

The gas problems of the exam need two checks before the numbers. **The temperature in kelvins**, because the gas laws are proportionalities that start from absolute zero. **The total pressure**, because a pressure gauge usually shows only the gauge pressure, and the particles of the gas produce the whole pressure.

<svg data-fig="kartta" viewBox="0 0 344 768" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the situation and see which sign of the task fits. Under each sign is a situation picture. A force spread over an area: pressure is force divided by area. The picture shows a plate of area A pressed down by a force F. Depth in a liquid: the pressure of the liquid is density times the acceleration of free fall times depth. The picture shows a tank of liquid of density rho and a depth h from the surface. Depth and air pressure: the total pressure is the pressure at the surface, usually air pressure, plus the pressure of the liquid. The picture shows air pressure p zero pressing the surface of the liquid and the depth h. The amount of substance is known: use the equation of state, pressure times volume is the amount times the gas constant times temperature. The picture shows a vessel of gas and its quantities p, V, T and n. The state changes, the amount does not: write two states, the product of pressure and volume divided by temperature is the same at the start and at the end. The picture shows a gas going from state one to state two, each with p, V and T. Temperature in degrees Celsius: convert to kelvins by adding 273.15. The picture shows a thermometer whose reading theta is in degrees Celsius and from which the temperature T in kelvins follows. Constant pressure, volume changes: the magnitude of the work is the pressure times the change in volume. The picture shows the piston of a gas moving and the volume changing by delta V at constant pressure p. Internal energy changes: the first law of thermodynamics, the change in internal energy is heat plus work. The picture shows heat Q added to a gas and a piston doing work W on it. A machine takes in heat and does work: the efficiency of a heat engine is the work divided by the heat taken in. The picture shows a machine taking in heat Q one, doing work W and giving out heat Q two." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{situation first, then the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M8,52 H56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="18" y="40" width="28" height="12" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,8 L32,37" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,32.2 L32,37 L29.4,32.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="12" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <foreignObject x="46.5" y="38" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{force spread over an area}$</div></foreignObject>
  <foreignObject x="78" y="89" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pressure}$</div></foreignObject>
  <rect x="191" y="87" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="90" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,134)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <foreignObject x="37.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  </g>
  <foreignObject x="78" y="128" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{depth in a liquid}$</div></foreignObject>
  <foreignObject x="78" y="153" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liquid pressure}$</div></foreignObject>
  <rect x="78" y="178" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="181" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,218)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <path d="M38,5 L38,25" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M40.6,20.2 L38,25 L35.4,20.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="5" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p_0$</div></foreignObject>
  </g>
  <foreignObject x="78" y="212" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{depth and air pressure}$</div></foreignObject>
  <foreignObject x="78" y="237" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total pressure}$</div></foreignObject>
  <rect x="78" y="262" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="265" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <path d="M4,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,302)">
  <rect x="12" y="14" width="40" height="38" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="20" cy="24" r="1.8" fill="#7d9a86"/>
  <circle cx="30" cy="20" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="26" r="1.8" fill="#7d9a86"/>
  <circle cx="24" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="37" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="43" r="1.8" fill="#7d9a86"/>
  <circle cx="20" cy="46" r="1.8" fill="#7d9a86"/>
  <circle cx="32" cy="46" r="1.8" fill="#7d9a86"/>
  <foreignObject x="23.5" y="23" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n$</div></foreignObject>
  <foreignObject x="-0.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <foreignObject x="51.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="51.5" y="50" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="296" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{amount (mol) known}$</div></foreignObject>
  <foreignObject x="78" y="321" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equation of state}$</div></foreignObject>
  <rect x="78" y="346" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="349" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <path d="M4,375.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,386)">
  <rect x="4" y="22" width="18" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="16" width="20" height="30" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="16" cy="33" r="1.8" fill="#7d9a86"/>
  <circle cx="10" cy="39" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="22" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="40" r="1.8" fill="#7d9a86"/>
  <path d="M26,33 L36,33" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M31.2,30.4 L36,33 L31.2,35.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="2.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:10.5px;color:#1a4b2e">$p_1V_1T_1$</div></foreignObject>
  <foreignObject x="23" y="49.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:10.5px;color:#1a4b2e">$p_2V_2T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="380" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{state changes, amount does not}$</div></foreignObject>
  <foreignObject x="78" y="405" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{two states}$</div></foreignObject>
  <rect x="78" y="430" width="176" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="433" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <path d="M4,459.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,470)">
  <path d="M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M24,24 V46" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <circle cx="24" cy="47" r="5" fill="#d76a10"/>
  <path d="M30,16 h4 M30,24 h4 M30,32 h4" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="16" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <path d="M38,42 L50,42" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,39.4 L50,42 L45.2,44.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="35" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="464" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{temperature in degrees Celsius}$</div></foreignObject>
  <foreignObject x="78" y="489" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to kelvins}$</div></foreignObject>
  <rect x="78" y="514" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="517" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273.15\,\text{K}$</div></foreignObject>
  <path d="M4,543.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,551)">
  <rect x="16" y="30" width="32" height="26" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="25" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,18 H48" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="22" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="44" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="48" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,2 L32,22" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,17.2 L32,22 L29.4,17.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="1" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <path d="M53,18 V25 M50,18 h6 M50,25 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="29.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta V$</div></foreignObject>
  </g>
  <foreignObject x="78" y="548" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{constant pressure,}$</div></foreignObject>
  <foreignObject x="78" y="570" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{volume changes}$</div></foreignObject>
  <foreignObject x="78" y="595" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work done}$</div></foreignObject>
  <rect x="191" y="593" width="108" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="596" width="100" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <path d="M4,621.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,626)">
  <rect x="16" y="28" width="32" height="28" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="23" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="22" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="42" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="47" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,3 L32,20" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,15.2 L32,20 L29.4,15.2" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M63,44 L51,44" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.8,46.6 L51,44 L55.8,41.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="634" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{internal energy changes}$</div></foreignObject>
  <foreignObject x="78" y="659" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1st law}$</div></foreignObject>
  <rect x="172" y="657" width="128" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="660" width="120" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <path d="M4,693.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,698)">
  <rect x="18" y="22" width="24" height="20" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,3 L30,19" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,14.2 L30,19 L27.4,14.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <path d="M44,32 L60,32" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,29.4 L60,32 L55.2,34.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="15" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M30,45 L30,60" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,55.2 L30,60 L27.4,55.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="48" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="706" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{machine takes heat, does work}$</div></foreignObject>
  <foreignObject x="78" y="731" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="210" y="729" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="732" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <path d="M4,765.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 434" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the situation and see which sign of the task fits. Under each sign is a situation picture. A force spread over an area: pressure is force divided by area. The picture shows a plate of area A pressed down by a force F. Depth in a liquid: the pressure of the liquid is density times the acceleration of free fall times depth. The picture shows a tank of liquid of density rho and a depth h from the surface. Depth and air pressure: the total pressure is the pressure at the surface, usually air pressure, plus the pressure of the liquid. The picture shows air pressure p zero pressing the surface of the liquid and the depth h. The amount of substance is known: use the equation of state, pressure times volume is the amount times the gas constant times temperature. The picture shows a vessel of gas and its quantities p, V, T and n. The state changes, the amount does not: write two states, the product of pressure and volume divided by temperature is the same at the start and at the end. The picture shows a gas going from state one to state two, each with p, V and T. Temperature in degrees Celsius: convert to kelvins by adding 273.15. The picture shows a thermometer whose reading theta is in degrees Celsius and from which the temperature T in kelvins follows. Constant pressure, volume changes: the magnitude of the work is the pressure times the change in volume. The picture shows the piston of a gas moving and the volume changing by delta V at constant pressure p. Internal energy changes: the first law of thermodynamics, the change in internal energy is heat plus work. The picture shows heat Q added to a gas and a piston doing work W on it. A machine takes in heat and does work: the efficiency of a heat engine is the work divided by the heat taken in. The picture shows a machine taking in heat Q one, doing work W and giving out heat Q two." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{situation first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M8,52 H56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="18" y="40" width="28" height="12" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,8 L32,37" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,32.2 L32,37 L29.4,32.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="12" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <foreignObject x="46.5" y="38" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{force spread over an area}$</div></foreignObject>
  <foreignObject x="78" y="73" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pressure}$</div></foreignObject>
  <rect x="191" y="71" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="74" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <foreignObject x="37.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{depth in a liquid}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liquid pressure}$</div></foreignObject>
  <rect x="436" y="84" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <path d="M38,5 L38,25" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M40.6,20.2 L38,25 L35.4,20.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="5" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p_0$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{depth and air pressure}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total pressure}$</div></foreignObject>
  <rect x="78" y="168" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="12" y="14" width="40" height="38" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="20" cy="24" r="1.8" fill="#7d9a86"/>
  <circle cx="30" cy="20" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="26" r="1.8" fill="#7d9a86"/>
  <circle cx="24" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="37" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="43" r="1.8" fill="#7d9a86"/>
  <circle cx="20" cy="46" r="1.8" fill="#7d9a86"/>
  <circle cx="32" cy="46" r="1.8" fill="#7d9a86"/>
  <foreignObject x="23.5" y="23" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n$</div></foreignObject>
  <foreignObject x="-0.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <foreignObject x="51.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="51.5" y="50" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{amount (mol) known}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equation of state}$</div></foreignObject>
  <rect x="436" y="168" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,208)">
  <rect x="4" y="22" width="18" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="16" width="20" height="30" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="16" cy="33" r="1.8" fill="#7d9a86"/>
  <circle cx="10" cy="39" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="22" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="40" r="1.8" fill="#7d9a86"/>
  <path d="M26,33 L36,33" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M31.2,30.4 L36,33 L31.2,35.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="2.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:10.5px;color:#1a4b2e">$p_1V_1T_1$</div></foreignObject>
  <foreignObject x="23" y="49.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:10.5px;color:#1a4b2e">$p_2V_2T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{state changes, amount does not}$</div></foreignObject>
  <foreignObject x="78" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{two states}$</div></foreignObject>
  <rect x="78" y="252" width="176" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="255" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <path d="M4,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,208)">
  <path d="M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M24,24 V46" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <circle cx="24" cy="47" r="5" fill="#d76a10"/>
  <path d="M30,16 h4 M30,24 h4 M30,32 h4" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="16" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <path d="M38,42 L50,42" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,39.4 L50,42 L45.2,44.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="35" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{temperature in degrees Celsius}$</div></foreignObject>
  <foreignObject x="436" y="227" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to kelvins}$</div></foreignObject>
  <rect x="436" y="252" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="255" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273.15\,\text{K}$</div></foreignObject>
  <path d="M362,281.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,289)">
  <rect x="16" y="30" width="32" height="26" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="25" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,18 H48" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="22" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="44" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="48" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,2 L32,22" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,17.2 L32,22 L29.4,17.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="1" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <path d="M53,18 V25 M50,18 h6 M50,25 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="29.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta V$</div></foreignObject>
  </g>
  <foreignObject x="78" y="286" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{constant pressure,}$</div></foreignObject>
  <foreignObject x="78" y="308" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{volume changes}$</div></foreignObject>
  <foreignObject x="78" y="333" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work done}$</div></foreignObject>
  <rect x="191" y="331" width="108" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="334" width="100" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <path d="M4,359.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,289)">
  <rect x="16" y="28" width="32" height="28" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="23" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="22" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="42" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="47" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,3 L32,20" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,15.2 L32,20 L29.4,15.2" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M63,44 L51,44" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.8,46.6 L51,44 L55.8,41.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="297" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{internal energy changes}$</div></foreignObject>
  <foreignObject x="436" y="322" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1st law}$</div></foreignObject>
  <rect x="530" y="320" width="128" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="534" y="323" width="120" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <path d="M362,359.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,364)">
  <rect x="18" y="22" width="24" height="20" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,3 L30,19" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,14.2 L30,19 L27.4,14.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <path d="M44,32 L60,32" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,29.4 L60,32 L55.2,34.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="15" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M30,45 L30,60" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,55.2 L30,60 L27.4,55.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="48" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="372" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{machine takes heat, does work}$</div></foreignObject>
  <foreignObject x="78" y="397" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="210" y="395" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="398" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <path d="M4,431.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 278" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the situation and see which sign of the task fits. Under each sign is a situation picture. A force spread over an area: pressure is force divided by area. The picture shows a plate of area A pressed down by a force F. Depth in a liquid: the pressure of the liquid is density times the acceleration of free fall times depth. The picture shows a tank of liquid of density rho and a depth h from the surface. Depth and air pressure: the total pressure is the pressure at the surface, usually air pressure, plus the pressure of the liquid. The picture shows air pressure p zero pressing the surface of the liquid and the depth h. The amount of substance is known: use the equation of state, pressure times volume is the amount times the gas constant times temperature. The picture shows a vessel of gas and its quantities p, V, T and n. The state changes, the amount does not: write two states, the product of pressure and volume divided by temperature is the same at the start and at the end. The picture shows a gas going from state one to state two, each with p, V and T. Temperature in degrees Celsius: convert to kelvins by adding 273.15. The picture shows a thermometer whose reading theta is in degrees Celsius and from which the temperature T in kelvins follows. Constant pressure, volume changes: the magnitude of the work is the pressure times the change in volume. The picture shows the piston of a gas moving and the volume changing by delta V at constant pressure p. Internal energy changes: the first law of thermodynamics, the change in internal energy is heat plus work. The picture shows heat Q added to a gas and a piston doing work W on it. A machine takes in heat and does work: the efficiency of a heat engine is the work divided by the heat taken in. The picture shows a machine taking in heat Q one, doing work W and giving out heat Q two." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{situation first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M8,52 H56" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="18" y="40" width="28" height="12" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,8 L32,37" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,32.2 L32,37 L29.4,32.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="12" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <foreignObject x="46.5" y="38" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{force spread over an area}$</div></foreignObject>
  <foreignObject x="78" y="73" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{pressure}$</div></foreignObject>
  <rect x="191" y="71" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="74" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = F/A$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <foreignObject x="37.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{depth in a liquid}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{liquid pressure}$</div></foreignObject>
  <rect x="436" y="84" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = \rho g h$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <rect x="13" y="28" width="38.5" height="25" fill="#dfe6d5"/>
  <path d="M13,28 H51" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,22 V54 H52 V22" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,28 V46 M21,28 h6 M21,46 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="36" cy="46" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24.5" y="30" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$h$</div></foreignObject>
  <path d="M38,5 L38,25" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M40.6,20.2 L38,25 L35.4,20.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="37" y="5" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p_0$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{depth and air pressure}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total pressure}$</div></foreignObject>
  <rect x="794" y="84" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="87" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p = p_0 + \rho g h$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="12" y="14" width="40" height="38" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="20" cy="24" r="1.8" fill="#7d9a86"/>
  <circle cx="30" cy="20" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="26" r="1.8" fill="#7d9a86"/>
  <circle cx="24" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="37" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="43" r="1.8" fill="#7d9a86"/>
  <circle cx="20" cy="46" r="1.8" fill="#7d9a86"/>
  <circle cx="32" cy="46" r="1.8" fill="#7d9a86"/>
  <foreignObject x="23.5" y="23" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n$</div></foreignObject>
  <foreignObject x="-0.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <foreignObject x="51.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="51.5" y="50" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{amount (mol) known}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equation of state}$</div></foreignObject>
  <rect x="78" y="168" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$pV = nRT$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="4" y="22" width="18" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="40" y="16" width="20" height="30" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="9" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="16" cy="33" r="1.8" fill="#7d9a86"/>
  <circle cx="10" cy="39" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="22" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="28" r="1.8" fill="#7d9a86"/>
  <circle cx="46" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="54" cy="40" r="1.8" fill="#7d9a86"/>
  <path d="M26,33 L36,33" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M31.2,30.4 L36,33 L31.2,35.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="2.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:10.5px;color:#1a4b2e">$p_1V_1T_1$</div></foreignObject>
  <foreignObject x="23" y="49.5" width="40" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:10.5px;color:#1a4b2e">$p_2V_2T_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{state changes, amount does not}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{two states}$</div></foreignObject>
  <rect x="436" y="168" width="176" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$p_1V_1/T_1 = p_2V_2/T_2$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <path d="M20,10 a4,4 0 0 1 8,0 V40 a8,8 0 1 1 -8,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M24,24 V46" fill="none" stroke="#d76a10" stroke-width="3" stroke-linecap="round"/>
  <circle cx="24" cy="47" r="5" fill="#d76a10"/>
  <path d="M30,16 h4 M30,24 h4 M30,32 h4" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="16" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <path d="M38,42 L50,42" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.2,39.4 L50,42 L45.2,44.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="35" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{temperature in degrees Celsius}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{convert to kelvins}$</div></foreignObject>
  <rect x="794" y="168" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="171" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = \theta + 273.15\,\text{K}$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,205)">
  <rect x="16" y="30" width="32" height="26" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="25" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,18 H48" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="22" cy="38" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="44" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="48" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,2 L32,22" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,17.2 L32,22 L29.4,17.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="1" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$p$</div></foreignObject>
  <path d="M53,18 V25 M50,18 h6 M50,25 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="29.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\Delta V$</div></foreignObject>
  </g>
  <foreignObject x="78" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{constant pressure,}$</div></foreignObject>
  <foreignObject x="78" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{volume changes}$</div></foreignObject>
  <foreignObject x="78" y="249" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work done}$</div></foreignObject>
  <rect x="191" y="247" width="108" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="250" width="100" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$W = p\Delta V$</div></foreignObject>
  <path d="M4,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,205)">
  <rect x="16" y="28" width="32" height="28" fill="#dfe6d5"/>
  <path d="M16,10 V56 H48 V10" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="16" y="23" width="32" height="5" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="22" cy="36" r="1.8" fill="#7d9a86"/>
  <circle cx="34" cy="34" r="1.8" fill="#7d9a86"/>
  <circle cx="42" cy="42" r="1.8" fill="#7d9a86"/>
  <circle cx="26" cy="47" r="1.8" fill="#7d9a86"/>
  <circle cx="38" cy="50" r="1.8" fill="#7d9a86"/>
  <path d="M32,3 L32,20" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M34.6,15.2 L32,20 L29.4,15.2" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="2" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M63,44 L51,44" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.8,46.6 L51,44 L55.8,41.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="436" y="213" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{internal energy changes}$</div></foreignObject>
  <foreignObject x="436" y="238" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{1st law}$</div></foreignObject>
  <rect x="530" y="236" width="128" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="534" y="239" width="120" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta U = Q + W$</div></foreignObject>
  <path d="M362,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,205)">
  <rect x="18" y="22" width="24" height="20" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,3 L30,19" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,14.2 L30,19 L27.4,14.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="2" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_1$</div></foreignObject>
  <path d="M44,32 L60,32" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,29.4 L60,32 L55.2,34.6" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46.5" y="15" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  <path d="M30,45 L30,60" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.6,55.2 L30,60 L27.4,55.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="30" y="48" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_2$</div></foreignObject>
  </g>
  <foreignObject x="794" y="213" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{machine takes heat, does work}$</div></foreignObject>
  <foreignObject x="794" y="238" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="926" y="236" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="930" y="239" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = W/Q_1$</div></foreignObject>
  <path d="M720,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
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

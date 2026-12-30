# Heat and changes of state

> **Why** does it take so long to melt snow into drinking water over a campfire, although the snow is only a little below freezing? Which takes more energy: melting it or heating the meltwater to boiling?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a sunny winter day in Lapland. On the left is a log lean-to shelter with snow on its roof. In front of the shelter a campfire burns in a ring of stones, and above it a black, sooty pot full of snow hangs from a tripod. Steam rises from the pot. Beside the campfire is a bucket of snow. In the background are snowy fells and spruces." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-lampo-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

In thermal physics three concepts must be kept apart. **Temperature** describes how vigorous the thermal motion of the particles is. **Internal energy** is the sum of the kinetic energy of the particles and the energy of their interactions, so it also depends on the amount of substance and on its state. **Heat** is the transfer of energy because of a temperature difference: a body has a temperature and internal energy, but it has no heat.

```pysahdy
A hot cup of coffee has a temperature and internal energy. Does it also have heat?
---
No. Heat is the transfer of energy because of a temperature difference, so it exists only during the transfer.
```

Every problem of the lesson comes back to conservation of energy. Heat transferred to a substance either raises its temperature or changes its state, and as the temperature rises the substance also expands. In an isolated system the heat released by the hot part equals the heat received by the cold part. The temperature of a house stays constant when the power coming in equals the power going out.

<svg data-fig="kartta" viewBox="0 0 344 612" role="img" aria-label="Recognition chart: how do I know which law to use? Ask what happens to the substance and see which sign of the task fits. Beside each sign is a situation picture. Temperature changes, state does not: heating, the amount of heat is specific heat capacity times mass times the change in temperature. The picture shows heat Q supplied to a body of mass m and a thermometer rising by delta T. Ice melts or water freezes: heat of fusion, the amount of heat is specific heat of fusion times mass. The picture shows a piece of ice of mass m melting into water when heat Q is supplied. Water boils or steam condenses: heat of vaporisation, the amount of heat is specific heat of vaporisation times mass. The picture shows water boiling in a pot, with bubbles rising and steam forming when heat Q is supplied. Insulated vessel, mixing: thermal equilibrium, the heat given off equals the heat received. The picture shows, in an insulated vessel, a hot body giving off heat Q l to a cold body, which receives heat Q v. The length of a body changes: thermal expansion, the length is the original length times one plus the temperature coefficient of length times the change in temperature. The picture shows a rod of length l zero that is longer, length l, when warmed, with the change in length delta l. The volume of a liquid changes: thermal expansion, the volume is the original volume times one plus the temperature coefficient of volume times the change in temperature. The picture shows the surface of a liquid rising from volume V zero to volume V as the temperature changes by delta T. Heat conducts through a wall: the U-value, the power is the U-value times the area times the temperature difference. The picture shows heat flowing at power P through a wall of area A, with temperatures T one and T two on its sides." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{what happens to the substance?}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,59)">
  <rect x="18" y="24" width="24" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="23.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,35 L16,35" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,32.4 L16,35 L11.2,37.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="17" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M48.5,18 a3.5,3.5 0 0 1 7,0 V46 a6,6 0 1 1 -7,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M52,27 V50" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="52" cy="51" r="3" fill="#d76a10"/>
  <foreignObject x="41" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{temperature changes,}$</div></foreignObject>
  <foreignObject x="78" y="78" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{state does not}$</div></foreignObject>
  <foreignObject x="78" y="103" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heating}$</div></foreignObject>
  <rect x="182" y="101" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="102.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <path d="M4,129.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,134)">
  <rect x="17" y="20" width="22" height="22" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,28 L28,24" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21.5" y="26" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,31 L15,31" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M10.2,28.4 L15,31 L10.2,33.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="13" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M24,54 Q34,44 46,50 Q62,52 60,57 L28,58 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M43,34 L51,45" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.3,39.5 L51,45 L46.0,42.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="142" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ice melts or water freezes}$</div></foreignObject>
  <foreignObject x="78" y="167" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of fusion}$</div></foreignObject>
  <rect x="229" y="165" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="166.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <rect x="13" y="27" width="36" height="17" fill="#dfe6d5"/>
  <path d="M13,27 H49" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,20 V45 H50 V20" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="38" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="33" cy="34" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="42" cy="39" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M21,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,63 L31,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.4,51.8 L31,47 L33.6,51.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="48" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{water boils or steam condenses}$</div></foreignObject>
  <foreignObject x="78" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of vaporisation}$</div></foreignObject>
  <rect x="78" y="256" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="257.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <path d="M4,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,296)">
  <rect x="2" y="8" width="60" height="38" rx="5" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="12" width="52" height="30" rx="3" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="9" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#d76a10" stroke-width="2"/>
  <rect x="39" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,27 L37,27" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="38" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="290" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{insulated vessel, mixing}$</div></foreignObject>
  <foreignObject x="78" y="315" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal equilibrium}$</div></foreignObject>
  <rect x="78" y="340" width="250" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="341.5" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{released} = Q_\text{absorbed}$</div></foreignObject>
  <path d="M4,369.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,380)">
  <rect x="4" y="17" width="42" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="1" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l_0$</div></foreignObject>
  <rect x="4" y="33" width="54" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="21" y="43" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  <path d="M46,19 V55" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M46,52 H58 M46,48.5 v7 M58,48.5 v7" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="53" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta l$</div></foreignObject>
  </g>
  <foreignObject x="78" y="374" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{length of an object changes}$</div></foreignObject>
  <foreignObject x="78" y="399" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="78" y="424" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="425.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <path d="M4,453.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,464)">
  <path d="M16,8 H28 V34 a13,13 0 1 1 -12,0 Z" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M17.5,23 H26.5 V35.5 a11.5,11.5 0 1 1 -9,0 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M17.5,23 H38" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17.5,34 H38" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="39" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="37" y="29" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V_0$</div></foreignObject>
  <foreignObject x="40" y="48" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="458" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{volume of a liquid changes}$</div></foreignObject>
  <foreignObject x="78" y="483" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="78" y="508" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="509.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <path d="M4,537.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,542)">
  <rect x="23" y="4" width="18" height="56" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="7" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M2,32 L21,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,29.4 L21,32 L16.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M43,32 L62,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,29.4 L62,32 L57.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="13" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <foreignObject x="2" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_1$</div></foreignObject>
  <foreignObject x="46" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="550" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{heat conducts through a wall}$</div></foreignObject>
  <foreignObject x="78" y="575" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-value}$</div></foreignObject>
  <rect x="182" y="573" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="574.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <path d="M4,609.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 350" role="img" aria-label="Recognition chart: how do I know which law to use? Ask what happens to the substance and see which sign of the task fits. Beside each sign is a situation picture. Temperature changes, state does not: heating, the amount of heat is specific heat capacity times mass times the change in temperature. The picture shows heat Q supplied to a body of mass m and a thermometer rising by delta T. Ice melts or water freezes: heat of fusion, the amount of heat is specific heat of fusion times mass. The picture shows a piece of ice of mass m melting into water when heat Q is supplied. Water boils or steam condenses: heat of vaporisation, the amount of heat is specific heat of vaporisation times mass. The picture shows water boiling in a pot, with bubbles rising and steam forming when heat Q is supplied. Insulated vessel, mixing: thermal equilibrium, the heat given off equals the heat received. The picture shows, in an insulated vessel, a hot body giving off heat Q l to a cold body, which receives heat Q v. The length of a body changes: thermal expansion, the length is the original length times one plus the temperature coefficient of length times the change in temperature. The picture shows a rod of length l zero that is longer, length l, when warmed, with the change in length delta l. The volume of a liquid changes: thermal expansion, the volume is the original volume times one plus the temperature coefficient of volume times the change in temperature. The picture shows the surface of a liquid rising from volume V zero to volume V as the temperature changes by delta T. Heat conducts through a wall: the U-value, the power is the U-value times the area times the temperature difference. The picture shows heat flowing at power P through a wall of area A, with temperatures T one and T two on its sides." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{what happens to the substance?}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,37)">
  <rect x="18" y="24" width="24" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="23.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,35 L16,35" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,32.4 L16,35 L11.2,37.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="17" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M48.5,18 a3.5,3.5 0 0 1 7,0 V46 a6,6 0 1 1 -7,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M52,27 V50" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="52" cy="51" r="3" fill="#d76a10"/>
  <foreignObject x="41" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{temperature changes,}$</div></foreignObject>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{state does not}$</div></foreignObject>
  <foreignObject x="78" y="81" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heating}$</div></foreignObject>
  <rect x="182" y="79" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="80.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <path d="M4,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,37)">
  <rect x="17" y="20" width="22" height="22" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,28 L28,24" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21.5" y="26" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,31 L15,31" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M10.2,28.4 L15,31 L10.2,33.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="13" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M24,54 Q34,44 46,50 Q62,52 60,57 L28,58 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M43,34 L51,45" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.3,39.5 L51,45 L46.0,42.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ice melts or water freezes}$</div></foreignObject>
  <foreignObject x="436" y="70" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of fusion}$</div></foreignObject>
  <rect x="587" y="68" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="69.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <path d="M362,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,118)">
  <rect x="13" y="27" width="36" height="17" fill="#dfe6d5"/>
  <path d="M13,27 H49" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,20 V45 H50 V20" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="38" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="33" cy="34" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="42" cy="39" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M21,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,63 L31,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.4,51.8 L31,47 L33.6,51.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="48" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="78" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{water boils or steam condenses}$</div></foreignObject>
  <foreignObject x="78" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of vaporisation}$</div></foreignObject>
  <rect x="78" y="162" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="163.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <path d="M4,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,118)">
  <rect x="2" y="8" width="60" height="38" rx="5" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="12" width="52" height="30" rx="3" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="9" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#d76a10" stroke-width="2"/>
  <rect x="39" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,27 L37,27" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="38" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{insulated vessel, mixing}$</div></foreignObject>
  <foreignObject x="436" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal equilibrium}$</div></foreignObject>
  <rect x="436" y="162" width="250" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="163.5" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{released} = Q_\text{absorbed}$</div></foreignObject>
  <path d="M362,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,202)">
  <rect x="4" y="17" width="42" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="1" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l_0$</div></foreignObject>
  <rect x="4" y="33" width="54" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="21" y="43" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  <path d="M46,19 V55" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M46,52 H58 M46,48.5 v7 M58,48.5 v7" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="53" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta l$</div></foreignObject>
  </g>
  <foreignObject x="78" y="196" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{length of an object changes}$</div></foreignObject>
  <foreignObject x="78" y="221" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="78" y="246" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="247.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <path d="M4,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,202)">
  <path d="M16,8 H28 V34 a13,13 0 1 1 -12,0 Z" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M17.5,23 H26.5 V35.5 a11.5,11.5 0 1 1 -9,0 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M17.5,23 H38" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17.5,34 H38" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="39" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="37" y="29" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V_0$</div></foreignObject>
  <foreignObject x="40" y="48" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="436" y="196" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{volume of a liquid changes}$</div></foreignObject>
  <foreignObject x="436" y="221" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="436" y="246" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="247.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <path d="M362,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,280)">
  <rect x="23" y="4" width="18" height="56" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="7" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M2,32 L21,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,29.4 L21,32 L16.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M43,32 L62,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,29.4 L62,32 L57.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="13" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <foreignObject x="2" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_1$</div></foreignObject>
  <foreignObject x="46" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="288" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{heat conducts through a wall}$</div></foreignObject>
  <foreignObject x="78" y="313" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-value}$</div></foreignObject>
  <rect x="182" y="311" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="312.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <path d="M4,347.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 272" role="img" aria-label="Recognition chart: how do I know which law to use? Ask what happens to the substance and see which sign of the task fits. Beside each sign is a situation picture. Temperature changes, state does not: heating, the amount of heat is specific heat capacity times mass times the change in temperature. The picture shows heat Q supplied to a body of mass m and a thermometer rising by delta T. Ice melts or water freezes: heat of fusion, the amount of heat is specific heat of fusion times mass. The picture shows a piece of ice of mass m melting into water when heat Q is supplied. Water boils or steam condenses: heat of vaporisation, the amount of heat is specific heat of vaporisation times mass. The picture shows water boiling in a pot, with bubbles rising and steam forming when heat Q is supplied. Insulated vessel, mixing: thermal equilibrium, the heat given off equals the heat received. The picture shows, in an insulated vessel, a hot body giving off heat Q l to a cold body, which receives heat Q v. The length of a body changes: thermal expansion, the length is the original length times one plus the temperature coefficient of length times the change in temperature. The picture shows a rod of length l zero that is longer, length l, when warmed, with the change in length delta l. The volume of a liquid changes: thermal expansion, the volume is the original volume times one plus the temperature coefficient of volume times the change in temperature. The picture shows the surface of a liquid rising from volume V zero to volume V as the temperature changes by delta T. Heat conducts through a wall: the U-value, the power is the U-value times the area times the temperature difference. The picture shows heat flowing at power P through a wall of area A, with temperatures T one and T two on its sides." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{what happens to the substance?}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <rect x="18" y="24" width="24" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="23.5" y="28" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,35 L16,35" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.2,32.4 L16,35 L11.2,37.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="17" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M48.5,18 a3.5,3.5 0 0 1 7,0 V46 a6,6 0 1 1 -7,0 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M52,27 V50" fill="none" stroke="#d76a10" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="52" cy="51" r="3" fill="#d76a10"/>
  <foreignObject x="41" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="78" y="37" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{temperature changes,}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{state does not}$</div></foreignObject>
  <foreignObject x="78" y="84" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heating}$</div></foreignObject>
  <rect x="182" y="82" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="83.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="17" y="20" width="22" height="22" rx="3" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,28 L28,24" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21.5" y="26" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M1,31 L15,31" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M10.2,28.4 L15,31 L10.2,33.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1.5" y="13" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  <path d="M24,54 Q34,44 46,50 Q62,52 60,57 L28,58 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M43,34 L51,45" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M50.3,39.5 L51,45 L46.0,42.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{ice melts or water freezes}$</div></foreignObject>
  <foreignObject x="436" y="73" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of fusion}$</div></foreignObject>
  <rect x="587" y="71" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="591" y="72.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <rect x="13" y="27" width="36" height="17" fill="#dfe6d5"/>
  <path d="M13,27 H49" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,20 V45 H50 V20" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="38" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="33" cy="34" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="42" cy="39" r="2.4" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M21,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,18 q-4,-4 0,-8 q4,-4 0,-8" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M31,63 L31,47" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.4,51.8 L31,47 L33.6,51.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="35.5" y="48" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{water boils or steam condenses}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of vaporisation}$</div></foreignObject>
  <rect x="794" y="84" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="85.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="2" y="8" width="60" height="38" rx="5" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="6" y="12" width="52" height="30" rx="3" fill="none" stroke="#7d9a86" stroke-width="1.2"/>
  <rect x="9" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#d76a10" stroke-width="2"/>
  <rect x="39" y="19" width="16" height="16" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,27 L37,27" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="38" y="49" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$Q_\text{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{insulated vessel, mixing}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal equilibrium}$</div></foreignObject>
  <rect x="78" y="168" width="250" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{released} = Q_\text{absorbed}$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <rect x="4" y="17" width="42" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="1" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l_0$</div></foreignObject>
  <rect x="4" y="33" width="54" height="8" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="21" y="43" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  <path d="M46,19 V55" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M46,52 H58 M46,48.5 v7 M58,48.5 v7" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="53" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta l$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{length of an object changes}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="436" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <path d="M16,8 H28 V34 a13,13 0 1 1 -12,0 Z" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M17.5,23 H26.5 V35.5 a11.5,11.5 0 1 1 -9,0 Z" fill="#dfe6d5" stroke-linejoin="round"/>
  <path d="M17.5,23 H38" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17.5,34 H38" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="39" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V$</div></foreignObject>
  <foreignObject x="37" y="29" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$V_0$</div></foreignObject>
  <foreignObject x="40" y="48" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta T$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{volume of a liquid changes}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="794" y="168" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="169.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,202)">
  <rect x="23" y="4" width="18" height="56" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="27" y="7" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M2,32 L21,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,29.4 L21,32 L16.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M43,32 L62,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,29.4 L62,32 L57.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="13" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$P$</div></foreignObject>
  <foreignObject x="2" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_1$</div></foreignObject>
  <foreignObject x="46" y="43" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$T_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="210" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{heat conducts through a wall}$</div></foreignObject>
  <foreignObject x="78" y="235" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-value}$</div></foreignObject>
  <rect x="182" y="233" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="234.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

In the exam, follow the energy first: where it comes from, where it goes and whether the state changes on the way. Only then choose the formula.

## Formula: Quantity of heat and energy balance

### Temperature and internal energy

```latex
T = \theta + 273.15\,\text{K}
```

where $T$ is the temperature in kelvins ($\text{K}$) and $\theta$ in degrees Celsius (${}^\circ\text{C}$). A temperature difference is the same in kelvins and in degrees Celsius, but ratios of temperatures are calculated in kelvins. Internal energy is changed by heat and work:

```kaavat
first law of thermodynamics :: \Delta U = Q + W
```

where $\Delta U$ is the change in internal energy, $Q$ the quantity of heat transferred to the system and $W$ the work done on the system, all in joules. Energy coming into the system is positive. The equation holds when the kinetic and potential energy of the system do not change.

### Heating and change of state

```kaavat
heat transferred :: Q = cm\Delta T
```

where $c$ is the specific heat capacity ($\text{J/(kg}\cdot\text{K)}$), $m$ the mass ($\text{kg}$) and $\Delta T$ the change in temperature ($\text{K}$). The formula holds only when the state does not change. In melting and vaporisation

```kaavat
heat of fusion :: Q = sm
heat of vaporisation :: Q = rm
```

where $s$ is the specific latent heat of fusion and $r$ the specific latent heat of vaporisation ($\text{J/kg}$). At constant pressure the temperature of a pure substance stays constant during the change, because the energy increases the interaction energy of the particles. The same energy is released in solidification and condensation. For water $c = 4190\,\text{J/(kg}\cdot\text{K)}$, for ice $c = 2100\,\text{J/(kg}\cdot\text{K)}$, $s = 334\,\text{kJ/kg}$ and $r = 2260\,\text{kJ/kg}$.

```pysahdy
When ice melts, energy is transferred to it, but its temperature stays constant. Where does the energy go?
---
The energy increases the interaction energy of the particles and not their kinetic energy, so the temperature does not rise.
```

This gives the answer to the opening question. Warming a kilogram of snow from $-10\,{}^\circ\text{C}$ to $0\,{}^\circ\text{C}$ takes only $21\,\text{kJ}$, but melting it takes $334\,\text{kJ}$, almost as much as heating the meltwater to boiling, $419\,\text{kJ}$.

<svg data-fig="kayra" viewBox="0 0 600 380" role="img" aria-label="Graph to scale: the temperature T of a kilogram of snow in degrees Celsius as a function of the energy transferred Q in kilojoules. The snow warms from −10 degrees to 0 degrees when 21 kJ of energy has been transferred. Then the temperature stays at 0 degrees until 355 kJ of energy has been transferred: melting takes Q = s m = 334 kJ. The meltwater warms to 100 degrees when 774 kJ of energy has been transferred: this takes Q = c m ΔT = 419 kJ. After that the water boils at 100 degrees, and the graph continues as a horizontal arrow, because vaporisation Q = r m would still need 2260 kJ." style="max-width:100%;font-size:24px">
  <line x1="138.5" y1="318" x2="138.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="181.5" y1="318" x2="181.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="224" y1="318" x2="224" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="266.5" y1="318" x2="266.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="309.5" y1="318" x2="309.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="352" y1="318" x2="352" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="394.5" y1="318" x2="394.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="437.5" y1="318" x2="437.5" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="480" y1="318" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="301" x2="480" y2="301" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="267" x2="480" y2="267" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="233.5" x2="480" y2="233.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="199.5" x2="480" y2="199.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="165.5" x2="480" y2="165.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="131.5" x2="480" y2="131.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="98" x2="480" y2="98" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="64" x2="480" y2="64" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="318" x2="494" y2="318" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M506,318 L493,324 L493,312 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="319" x2="96" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,38 L102,51 L90,51 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="138.5" y1="318" x2="138.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="181.5" y1="318" x2="181.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="159" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="224" y1="318" x2="224" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="266.5" y1="318" x2="266.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="244" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$400$</div></foreignObject>
  <line x1="309.5" y1="318" x2="309.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="352" y1="318" x2="352" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="329.5" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$600$</div></foreignObject>
  <line x1="394.5" y1="318" x2="394.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="437.5" y1="318" x2="437.5" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="415" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$800$</div></foreignObject>
  <line x1="480" y1="318" x2="480" y2="325" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="301" x2="96" y2="301" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="286.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$-20$</div></foreignObject>
  <line x1="89" y1="267" x2="96" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="252.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <line x1="89" y1="233.5" x2="96" y2="233.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="219" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="89" y1="199.5" x2="96" y2="199.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="185" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="89" y1="165.5" x2="96" y2="165.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="151" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$60$</div></foreignObject>
  <line x1="89" y1="131.5" x2="96" y2="131.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="51" y="117" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="89" y1="98" x2="96" y2="98" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="83.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="89" y1="64" x2="96" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="49.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$120$</div></foreignObject>
  <foreignObject x="512" y="303.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$Q\ (\text{kJ})$</div></foreignObject>
  <foreignObject x="86" y="7.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$T\ ({}^\circ\text{C})$</div></foreignObject>
  <foreignObject x="86" y="327.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0$</div></foreignObject>
  <polyline points="96,284 105,267 247.5,267 426,98 466.5,98" fill="none" stroke="#c92a2a" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="466.5" y1="98" x2="472" y2="98" stroke="#c92a2a" stroke-width="3" stroke-linecap="butt"/>
  <path d="M484,98 L471,103.5 L471,92 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <circle cx="96" cy="284" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <circle cx="105" cy="267" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <circle cx="247.5" cy="267" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <circle cx="426" cy="98" r="6.5" fill="#c92a2a" stroke="#ffffff" stroke-width="2"/>
  <path d="M105,254 V247 H247.5 V254" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="147" y="178" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$Q = sm$</div></foreignObject>
  <foreignObject x="128.5" y="210.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$= 334\,\text{kJ}$</div></foreignObject>
  <path d="M247.5,273.5 V280.5 H426 V273.5" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="272" y="285" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$Q = cm\Delta T = 419\,\text{kJ}$</div></foreignObject>
  <foreignObject x="422" y="59.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$Q = rm$</div></foreignObject>
</svg>

### Thermal balance

In an insulated container energy is conserved:

```latex
Q_\text{released} = Q_\text{received}
```

When ice and water are mixed, first compare whether the heat the water releases as it cools to $0\,{}^\circ\text{C}$ is enough to warm the ice to $0\,{}^\circ\text{C}$ and melt it. If it is, all the ice melts and the final temperature is at least $0\,{}^\circ\text{C}$. If it is not, some ice is left and the temperature is exactly $0\,{}^\circ\text{C}$. Very cold ice can also freeze some or all of the water.

```pysahdy
Water and ice are mixed, and the heat given out by the water is not enough to melt all the ice. What is the final temperature?
---
When the container holds both ice and water, the temperature is exactly $0\,{}^\circ\text{C}$.
```

### Expansion and heat transfer

```kaavat
linear thermal expansion :: l = l_0(1 + \alpha\Delta T)
volume thermal expansion :: V = V_0(1 + \gamma\Delta T)
```

where $\alpha$ and $\gamma$ are the coefficients of linear and volume expansion ($1/\text{K}$), $l_0$ and $V_0$ the original length and volume and $l$ and $V$ the length and volume after the change in temperature $\Delta T$. The changes are $\Delta l = \alpha l_0 \Delta T$ and $\Delta V = \gamma V_0 \Delta T$. For solids the formulas hold up to a change in temperature of about $100\,\text{K}$, and the $\gamma$ of a liquid is usable only near the temperature given in the table. Water is an exception: its density is greatest at about $4\,{}^\circ\text{C}$.

Heat is transferred by conduction, convection and radiation, with a net flow from the warmer body to the colder one. The power conducted through a building element is

```latex
P = UA\Delta T
```

where $U$ is the U-value ($\text{W/(m}^2\cdot\text{K)}$), $A$ the area ($\text{m}^2$) and $\Delta T$ the difference between the indoor and outdoor temperatures ($\text{K}$). The formula holds when the temperatures stay constant.

## Common mistakes {Virheet}

- **Heat and temperature mixed up.** "The coffee contains a lot of heat" means internal energy in physics. Heat is energy that is transferred.
- **$Q = cm\Delta T$ in a change of state.** During melting the temperature does not change, but the energy $sm$ is used.
- **The final temperature as an average.** The initial temperatures are weighted by the heat capacities $cm$, and ice also needs the latent heat of fusion.
- **Kelvins in the wrong place.** The number $273$ is not added to a temperature difference, but ratios of temperatures need kelvins.
- **A hole shrinks when heated.** A body expands like an enlarged photograph, so a hole gets bigger too.
- **Cold "flows" in.** Energy flows from warm to cold. Cold is neither a substance nor energy.
- **Losses are forgotten.** In a measurement some of the energy is transferred to the surroundings. Always think about which way a loss changes the result.

## Review if needed {Kertaa}

- Temperature and the kelvin scale: [*Thermodynamic system, state variables and temperature*](fy3-3.html). Internal energy and heat: [*Internal energy, heat and conservation of energy*](fy3-5.html).
- Quantity of heat and thermal balance: [*Heating and cooling of matter*](fy3-6.html). Melting and vaporisation: [*Changes of state*](fy3-7.html).
- Ice and water in the same container: [*Thermal balance during a change of state*](fy3-14.html). Change in length and volume: [*Thermal expansion*](fy3-8.html).
- Conduction, convection, radiation and the U-value: [*Heat transfer, energy balance and climate change*](fy3-12.html).

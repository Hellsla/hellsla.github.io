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

<svg data-fig="kartta" viewBox="0 0 358 1676" role="img" aria-label="Recognition chart: how do I know which law to use? Ask what happens to the substance and see which sign of the task fits. Under each sign is a situation picture. Temperature changes, state does not: heating, the amount of heat is specific heat capacity times mass times the change in temperature. The picture shows heat Q supplied to a body of mass m and a thermometer rising by delta T. Ice melts or water freezes: heat of fusion, the amount of heat is specific heat of fusion times mass. The picture shows a piece of ice of mass m melting into water when heat Q is supplied. Water boils or steam condenses: heat of vaporisation, the amount of heat is specific heat of vaporisation times mass. The picture shows water boiling in a pot, with bubbles rising and steam forming when heat Q is supplied. Insulated vessel, mixing: thermal equilibrium, the heat given off equals the heat received. The picture shows, in an insulated vessel, a hot body giving off heat Q l to a cold body, which receives heat Q v. The length of a body changes: thermal expansion, the length is the original length times one plus the temperature coefficient of length times the change in temperature. The picture shows a rod of length l zero that is longer, length l, when warmed, with the change in length delta l. The volume of a liquid changes: thermal expansion, the volume is the original volume times one plus the temperature coefficient of volume times the change in temperature. The picture shows the surface of a liquid rising from volume V zero to volume V as the temperature changes by delta T. Heat conducts through a wall: the U-value, the power is the U-value times the area times the temperature difference. The picture shows heat flowing at power P through a wall of area A, with temperatures T one and T two on its sides." class="fig-cols1" style="max-width:100%;font-size:21px">
  <rect x="8" y="8" width="342" height="72" rx="12" fill="#f1f4ed" stroke="#e3dccb" stroke-width="1" style="fill:color-mix(in srgb,var(--accent-soft,#ecf5ee) 55%,var(--bg,#f7f3ec));stroke:var(--line,#e3dccb)"/>
  <foreignObject x="14" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="9" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{what happens to the substance?}$</div></foreignObject>
  <rect x="8" y="94" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="106.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{temperature changes, state does not}$</div></foreignObject>
  <foreignObject x="22" y="140" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heating}$</div></foreignObject>
  <rect x="210" y="138" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="214" y="141" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <g transform="translate(64,168) scale(1.6)">
  <rect x="44" y="26" width="40" height="28" rx="3" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="60" y="33.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="6" y1="40" x2="33" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M40,40 L32,43.5 L32,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="18" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="108" y="10" width="8" height="42" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="112" cy="56" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="110" y="27" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="126" y="25.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="8" y="308" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="320.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ice melts or water freezes}$</div></foreignObject>
  <foreignObject x="22" y="354" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of fusion}$</div></foreignObject>
  <rect x="240" y="352" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="244" y="355" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <g transform="translate(64,382) scale(1.6)">
  <line x1="4" y1="40" x2="25" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M32,40 L24,43.5 L24,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="12" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="32" y="25" width="30" height="30" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="38" y1="33" x2="46" y2="29" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="40" x2="79" y2="40" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="80" y1="40" x2="72" y2="44.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="80" y1="40" x2="72" y2="35.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <path d="M84,54 Q100,40 122,48 Q136,52 128,56 L88,58 Z" fill="#a5d8ff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="43" y="56.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  </g>
  <rect x="8" y="522" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="534.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{water boils or steam condenses}$</div></foreignObject>
  <foreignObject x="22" y="568" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of vaporisation}$</div></foreignObject>
  <rect x="240" y="566" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="244" y="569" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <g transform="translate(64,596) scale(1.6)">
  <path d="M30,26 L30,58 L96,58 L96,26" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="36" width="64" height="21" fill="#cfe5f5"/>
  <line x1="30" y1="36" x2="96" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="48" cy="48" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="62" cy="50" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="78" cy="46" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <path d="M46,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M64,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M82,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <line x1="112" y1="64" x2="112" y2="45" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M112,38 L115.5,46 L108.5,46 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="124" y="45.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  </g>
  <rect x="8" y="736" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="748.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{insulated vessel, mixing}$</div></foreignObject>
  <foreignObject x="22" y="782" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal equilibrium}$</div></foreignObject>
  <rect x="22" y="808" width="250" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="811" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{released} = Q_\text{absorbed}$</div></foreignObject>
  <g transform="translate(64,840) scale(1.6)">
  <rect x="26" y="4" width="92" height="50" rx="4" fill="none" stroke="#1f2933" stroke-width="3"/>
  <rect x="32" y="10" width="80" height="38" rx="3" fill="none" stroke="#6b7480" stroke-width="1.5"/>
  <rect x="40" y="18" width="24" height="24" rx="3" fill="#ffc9c9" stroke="#1f2933" stroke-width="2"/>
  <rect x="80" y="18" width="24" height="24" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="66" y1="30" x2="71" y2="30" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M78,30 L70,33.5 L70,26.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="45" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="85" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{v}$</div></foreignObject>
  </g>
  <rect x="8" y="980" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="992.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{length of an object changes}$</div></foreignObject>
  <foreignObject x="22" y="1026" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="22" y="1052" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="1055" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <g transform="translate(64,1084) scale(1.6)">
  <rect x="14" y="18" width="70" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="39.5" y="1.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l_0$</div></foreignObject>
  <rect x="14" y="42" width="78" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="84" y1="20" x2="84" y2="50" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="84" y1="58" x2="92" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="81" y="61.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta l$</div></foreignObject>
  <foreignObject x="46" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l$</div></foreignObject>
  <rect x="120" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="124" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="122" y="21" width="4" height="25" fill="#c92a2a"/>
  </g>
  <rect x="8" y="1224" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="1236.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{volume of a liquid changes}$</div></foreignObject>
  <foreignObject x="22" y="1270" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="22" y="1296" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="1299" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <g transform="translate(64,1328) scale(1.6)">
  <circle cx="48" cy="50" r="14" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="42" y="10" width="12" height="38" rx="2" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="44" y="28" width="8" height="22" fill="#1971c2"/>
  <line x1="56" y1="30" x2="70" y2="30" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="56" y1="14" x2="70" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="78" y="27.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V_0$</div></foreignObject>
  <foreignObject x="78" y="7.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V$</div></foreignObject>
  <rect x="114" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="118" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="116" y="21" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="130" y="29.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="8" y="1468" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="1480.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{heat conducts through a wall}$</div></foreignObject>
  <foreignObject x="22" y="1514" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-value}$</div></foreignObject>
  <rect x="200" y="1512" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="204" y="1515" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <g transform="translate(64,1542) scale(1.6)">
  <rect x="52" y="6" width="36" height="62" rx="1" fill="#dee2e6" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="66" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  <line x1="8" y1="37" x2="43" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,37 L42,40.5 L42,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="20" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$P$</div></foreignObject>
  <line x1="90" y1="37" x2="125" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M132,37 L124,40.5 L124,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="9" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_1$</div></foreignObject>
  <foreignObject x="117" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_2$</div></foreignObject>
  </g>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 716 1004" role="img" aria-label="Recognition chart: how do I know which law to use? Ask what happens to the substance and see which sign of the task fits. Under each sign is a situation picture. Temperature changes, state does not: heating, the amount of heat is specific heat capacity times mass times the change in temperature. The picture shows heat Q supplied to a body of mass m and a thermometer rising by delta T. Ice melts or water freezes: heat of fusion, the amount of heat is specific heat of fusion times mass. The picture shows a piece of ice of mass m melting into water when heat Q is supplied. Water boils or steam condenses: heat of vaporisation, the amount of heat is specific heat of vaporisation times mass. The picture shows water boiling in a pot, with bubbles rising and steam forming when heat Q is supplied. Insulated vessel, mixing: thermal equilibrium, the heat given off equals the heat received. The picture shows, in an insulated vessel, a hot body giving off heat Q l to a cold body, which receives heat Q v. The length of a body changes: thermal expansion, the length is the original length times one plus the temperature coefficient of length times the change in temperature. The picture shows a rod of length l zero that is longer, length l, when warmed, with the change in length delta l. The volume of a liquid changes: thermal expansion, the volume is the original volume times one plus the temperature coefficient of volume times the change in temperature. The picture shows the surface of a liquid rising from volume V zero to volume V as the temperature changes by delta T. Heat conducts through a wall: the U-value, the power is the U-value times the area times the temperature difference. The picture shows heat flowing at power P through a wall of area A, with temperatures T one and T two on its sides." class="fig-cols2" style="max-width:100%;font-size:21px">
  <rect x="8" y="8" width="700" height="72" rx="12" fill="#f1f4ed" stroke="#e3dccb" stroke-width="1" style="fill:color-mix(in srgb,var(--accent-soft,#ecf5ee) 55%,var(--bg,#f7f3ec));stroke:var(--line,#e3dccb)"/>
  <foreignObject x="193" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="188" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{what happens to the substance?}$</div></foreignObject>
  <rect x="8" y="94" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="106.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{temperature changes, state does not}$</div></foreignObject>
  <foreignObject x="22" y="140" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heating}$</div></foreignObject>
  <rect x="210" y="138" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="214" y="141" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = cm\Delta T$</div></foreignObject>
  <g transform="translate(64,168) scale(1.6)">
  <rect x="44" y="26" width="40" height="28" rx="3" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="60" y="33.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="6" y1="40" x2="33" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M40,40 L32,43.5 L32,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="18" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="108" y="10" width="8" height="42" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="112" cy="56" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="110" y="27" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="126" y="25.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="366" y="94" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="380" y="106.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{ice melts or water freezes}$</div></foreignObject>
  <foreignObject x="380" y="140" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of fusion}$</div></foreignObject>
  <rect x="598" y="138" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="602" y="141" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = sm$</div></foreignObject>
  <g transform="translate(422,168) scale(1.6)">
  <line x1="4" y1="40" x2="25" y2="40" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M32,40 L24,43.5 L24,36.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="12" y="21.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  <rect x="32" y="25" width="30" height="30" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="38" y1="33" x2="46" y2="29" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="40" x2="79" y2="40" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="80" y1="40" x2="72" y2="44.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="80" y1="40" x2="72" y2="35.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <path d="M84,54 Q100,40 122,48 Q136,52 128,56 L88,58 Z" fill="#a5d8ff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="43" y="56.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  </g>
  <rect x="8" y="308" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="320.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{water boils or steam condenses}$</div></foreignObject>
  <foreignObject x="22" y="354" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{heat of vaporisation}$</div></foreignObject>
  <rect x="240" y="352" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="244" y="355" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = rm$</div></foreignObject>
  <g transform="translate(64,412) scale(1.6)">
  <path d="M30,26 L30,58 L96,58 L96,26" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="31" y="36" width="64" height="21" fill="#cfe5f5"/>
  <line x1="30" y1="36" x2="96" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="48" cy="48" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="62" cy="50" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <circle cx="78" cy="46" r="2.5" fill="#ffffff" stroke="#1971c2" stroke-width="1.5"/>
  <path d="M46,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M64,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M82,22 q-4,-5 0,-10 q4,-5 0,-10" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <line x1="112" y1="64" x2="112" y2="45" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M112,38 L115.5,46 L108.5,46 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="124" y="45.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$Q$</div></foreignObject>
  </g>
  <rect x="366" y="308" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="380" y="320.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{insulated vessel, mixing}$</div></foreignObject>
  <foreignObject x="380" y="354" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal equilibrium}$</div></foreignObject>
  <rect x="380" y="380" width="250" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="384" y="383" width="242" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q_\text{released} = Q_\text{absorbed}$</div></foreignObject>
  <g transform="translate(422,412) scale(1.6)">
  <rect x="26" y="4" width="92" height="50" rx="4" fill="none" stroke="#1f2933" stroke-width="3"/>
  <rect x="32" y="10" width="80" height="38" rx="3" fill="none" stroke="#6b7480" stroke-width="1.5"/>
  <rect x="40" y="18" width="24" height="24" rx="3" fill="#ffc9c9" stroke="#1f2933" stroke-width="2"/>
  <rect x="80" y="18" width="24" height="24" rx="3" fill="#d0ebff" stroke="#1f2933" stroke-width="2"/>
  <line x1="66" y1="30" x2="71" y2="30" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M78,30 L70,33.5 L70,26.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="45" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{l}$</div></foreignObject>
  <foreignObject x="85" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_\text{v}$</div></foreignObject>
  </g>
  <rect x="8" y="552" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="564.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{length of an object changes}$</div></foreignObject>
  <foreignObject x="22" y="598" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="22" y="624" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="26" y="627" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$l = l_0(1 + \alpha\Delta T)$</div></foreignObject>
  <g transform="translate(64,656) scale(1.6)">
  <rect x="14" y="18" width="70" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="39.5" y="1.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l_0$</div></foreignObject>
  <rect x="14" y="42" width="78" height="10" rx="2" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="84" y1="20" x2="84" y2="50" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="84" y1="58" x2="92" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="81" y="61.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta l$</div></foreignObject>
  <foreignObject x="46" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$l$</div></foreignObject>
  <rect x="120" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="124" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="122" y="21" width="4" height="25" fill="#c92a2a"/>
  </g>
  <rect x="366" y="552" width="342" height="230" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="380" y="564.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{volume of a liquid changes}$</div></foreignObject>
  <foreignObject x="380" y="598" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{thermal expansion}$</div></foreignObject>
  <rect x="380" y="624" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="384" y="627" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$V = V_0(1 + \gamma\Delta T)$</div></foreignObject>
  <g transform="translate(422,656) scale(1.6)">
  <circle cx="48" cy="50" r="14" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="42" y="10" width="12" height="38" rx="2" fill="#cfe5f5" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="44" y="28" width="8" height="22" fill="#1971c2"/>
  <line x1="56" y1="30" x2="70" y2="30" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <line x1="56" y1="14" x2="70" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="78" y="27.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V_0$</div></foreignObject>
  <foreignObject x="78" y="7.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$V$</div></foreignObject>
  <rect x="114" y="10" width="8" height="36" rx="4" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="118" cy="50" r="7" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="116" y="21" width="4" height="25" fill="#c92a2a"/>
  <foreignObject x="130" y="29.5" width="20" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\Delta T$</div></foreignObject>
  </g>
  <rect x="8" y="796" width="342" height="200" rx="10" fill="#ffffff" stroke="#e3dccb" stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"/>
  <foreignObject x="22" y="808.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{heat conducts through a wall}$</div></foreignObject>
  <foreignObject x="22" y="842" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{U-value}$</div></foreignObject>
  <rect x="200" y="840" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="204" y="843" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UA\Delta T$</div></foreignObject>
  <g transform="translate(64,870) scale(1.6)">
  <rect x="52" y="6" width="36" height="62" rx="1" fill="#dee2e6" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="66" y="35.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  <line x1="8" y1="37" x2="43" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,37 L42,40.5 L42,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="20" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#e8590c">$P$</div></foreignObject>
  <line x1="90" y1="37" x2="125" y2="37" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M132,37 L124,40.5 L124,33.5 Z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="9" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_1$</div></foreignObject>
  <foreignObject x="117" y="51.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$T_2$</div></foreignObject>
  </g>
</svg>

In the exam, follow the energy first: where it comes from, where it goes and whether the state changes on the way. Only then choose the formula.

## Formula: Quantity of heat and energy balance

### Temperature and internal energy

```latex
T = \theta + 273.15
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

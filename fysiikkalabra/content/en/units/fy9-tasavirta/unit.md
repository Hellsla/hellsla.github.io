# Direct-current circuits and electrical energy

> **Why** does the cottage battery last more than a week for the LED lights alone, but only a day together with the cool box?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a red summer cottage on a lakeshore at dusk. The sky is dark blue above and warm orange at the horizon, with a crescent moon and a few stars. Warm yellow light shines from the windows of the cottage. In the yard there is a solar panel on a stand, and its cable runs to a grey battery box on the wall of the cottage. On the porch steps there is a blue cool box. On the shore there is a jetty and a rowing boat, in the background the spruce forest of the opposite shore, and a birch and spruces grow beside the cottage." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

In a direct-current circuit the source maintains a **voltage**, and the voltage drives a **current** through the circuit. The size of the current is set by the resistance of the whole circuit, so the same battery gives different currents to different loads. Current is not used up in a component: the component transforms the electrical energy carried by the charges into light, motion or internal energy. **Power** tells how fast energy is transformed.

<svg data-fig="kartta" viewBox="0 0 344 778" role="img" aria-label="Recognition chart: how do I know which law to use? Draw the circuit diagram first and see which sign of the task fits. Beside each sign is a circuit picture. Charge passes in a time: current is charge divided by time. The picture shows positive charges passing through the cross-section of a wire, the charge delta Q, with the current I pointing right. Voltage and current are known: resistance follows from Ohm&#x27;s law, voltage is resistance times current. The picture shows a cell and a resistor R with a voltage U across it and a current I through it. Dimensions and material of a wire: resistance is resistivity times length divided by cross-sectional area. The picture shows a wire of length l, cross-sectional area A and resistivity rho. In series: the current is the same and the total resistance is the sum of the resistances. The picture shows a cell and two resistors R one and R two one after another in the same circuit, current I. In parallel: the voltage is the same and the reciprocal of the total resistance is the sum of the reciprocals. The picture shows two resistors R one and R two connected in parallel across a cell. The current branches: the currents into a junction add up to the currents out. The picture shows a current I one entering a junction and splitting into currents I two and I three. Closed loop: the voltages add up to zero. The picture shows a loop with the source voltage epsilon and the resistor voltages delta V one and delta V two, and an arrow going round the loop. Power or energy of a device: power is voltage times current. The picture shows a lamp across a cell, with the lamp voltage U and the current I. A cell has an internal resistance: find the terminal voltage by going round the loop, the voltages add up to zero. The picture shows the source voltage epsilon and the internal resistance r inside the cell, marked with a dashed line, and an external resistor R in the circuit." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{draw the circuit first, then the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <rect x="1" y="18" width="62" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,14 V44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="11" cy="24" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M8.5,24 h5 M11,21.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M19.5,33 h5 M22,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="43" cy="26" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M40.5,26 h5 M43,23.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M51.5,33 h5 M54,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta Q$</div></foreignObject>
  <path d="M20,52 L44,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.2,49.4 L44,52 L39.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="45" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{charge flows in a time}$</div></foreignObject>
  <foreignObject x="78" y="89" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{current}$</div></foreignObject>
  <rect x="182" y="87" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="88.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M8,29 V16 H22 M38,16 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="22" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="25" y="-1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M22,28 H38 M22,24.5 v7 M38,24.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="32" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voltage and current are known}$</div></foreignObject>
  <foreignObject x="78" y="161" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="210" y="159" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="160.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,203)">
  <rect x="3" y="20" width="42" height="20" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="18" y="23" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  <path d="M3,49 H45 M3,45 v8 M45,45 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19.5" y="52" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\ell$</div></foreignObject>
  <foreignObject x="53" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M57,20 L49,27" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M52.9,26.1 L49,27 L50.4,23.2" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="200" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{dimensions and}$</div></foreignObject>
  <foreignObject x="78" y="222" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{material of a wire}$</div></foreignObject>
  <foreignObject x="78" y="247" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="210" y="245" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="246.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <path d="M4,273.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,284)">
  <path d="M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="35" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="12" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="34" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="278" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{connected in series}$</div></foreignObject>
  <foreignObject x="78" y="303" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same current}$</div></foreignObject>
  <rect x="78" y="328" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="329.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{tot} = \Sigma R$</div></foreignObject>
  <path d="M4,357.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,368)">
  <path d="M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="19" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="19" cy="54" r="2.2" fill="#1a4b2e"/>
  <rect x="38" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="42" cy="54" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="48" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="362" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{connected in parallel}$</div></foreignObject>
  <foreignObject x="78" y="387" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same voltage}$</div></foreignObject>
  <rect x="78" y="412" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="413.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{tot} = \Sigma 1/R$</div></foreignObject>
  <path d="M4,441.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,452)">
  <path d="M2,32 H28 L58,10 M28,32 L58,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M4,24 L21,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,21.4 L21,24 L16.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="5" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_1$</div></foreignObject>
  <path d="M30,21 L44,11" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.5,11.7 L44,11 L41.6,16.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_2$</div></foreignObject>
  <path d="M30,43 L44,53" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.6,48.0 L44,53 L38.5,52.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="34" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_3$</div></foreignObject>
  </g>
  <foreignObject x="78" y="446" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{current branches}$</div></foreignObject>
  <foreignObject x="78" y="471" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{junction}$</div></foreignObject>
  <rect x="78" y="496" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="497.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{in} = \Sigma I_\text{out}$</div></foreignObject>
  <path d="M4,525.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,530)">
  <path d="M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="37" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="6" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_1$</div></foreignObject>
  <foreignObject x="35" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_2$</div></foreignObject>
  <path d="M37,30 a10,10 0 1 1 -10,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M23,43.5 L27,39.5 L31,43.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15.5" y="24" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  </g>
  <foreignObject x="78" y="538" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{closed loop}$</div></foreignObject>
  <foreignObject x="78" y="563" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voltages}$</div></foreignObject>
  <rect x="191" y="561" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="562.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,597.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,602)">
  <path d="M8,29 V20 H22 M38,20 H56 V56 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="20" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,8 V2 M20,11 L16,6 M40,11 L44,6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,36 H38 M22,32.5 v7 M38,32.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="39" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,28 L56,48" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,43.2 L56,48 L53.4,43.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="31" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="610" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{power or energy of a device}$</div></foreignObject>
  <foreignObject x="78" y="635" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="162" y="633" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="634.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <path d="M4,669.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,691)">
  <rect x="2" y="5" width="27" height="55" rx="4" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <path d="M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="6" y="16" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M4,40 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,46 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="17.5" y="37" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  <rect x="35" y="7" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="674" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a battery has}$</div></foreignObject>
  <foreignObject x="78" y="696" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{internal resistance}$</div></foreignObject>
  <foreignObject x="78" y="721" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{derive by a loop}$</div></foreignObject>
  <rect x="78" y="746" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="747.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,775.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 450" role="img" aria-label="Recognition chart: how do I know which law to use? Draw the circuit diagram first and see which sign of the task fits. Beside each sign is a circuit picture. Charge passes in a time: current is charge divided by time. The picture shows positive charges passing through the cross-section of a wire, the charge delta Q, with the current I pointing right. Voltage and current are known: resistance follows from Ohm&#x27;s law, voltage is resistance times current. The picture shows a cell and a resistor R with a voltage U across it and a current I through it. Dimensions and material of a wire: resistance is resistivity times length divided by cross-sectional area. The picture shows a wire of length l, cross-sectional area A and resistivity rho. In series: the current is the same and the total resistance is the sum of the resistances. The picture shows a cell and two resistors R one and R two one after another in the same circuit, current I. In parallel: the voltage is the same and the reciprocal of the total resistance is the sum of the reciprocals. The picture shows two resistors R one and R two connected in parallel across a cell. The current branches: the currents into a junction add up to the currents out. The picture shows a current I one entering a junction and splitting into currents I two and I three. Closed loop: the voltages add up to zero. The picture shows a loop with the source voltage epsilon and the resistor voltages delta V one and delta V two, and an arrow going round the loop. Power or energy of a device: power is voltage times current. The picture shows a lamp across a cell, with the lamp voltage U and the current I. A cell has an internal resistance: find the terminal voltage by going round the loop, the voltages add up to zero. The picture shows the source voltage epsilon and the internal resistance r inside the cell, marked with a dashed line, and an external resistor R in the circuit." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{draw the circuit first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <rect x="1" y="18" width="62" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,14 V44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="11" cy="24" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M8.5,24 h5 M11,21.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M19.5,33 h5 M22,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="43" cy="26" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M40.5,26 h5 M43,23.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M51.5,33 h5 M54,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta Q$</div></foreignObject>
  <path d="M20,52 L44,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.2,49.4 L44,52 L39.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="45" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{charge flows in a time}$</div></foreignObject>
  <foreignObject x="78" y="67" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{current}$</div></foreignObject>
  <rect x="182" y="65" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="66.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M8,29 V16 H22 M38,16 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="22" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="25" y="-1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M22,28 H38 M22,24.5 v7 M38,24.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="32" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voltage and current are known}$</div></foreignObject>
  <foreignObject x="436" y="67" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="568" y="65" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="66.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <rect x="3" y="20" width="42" height="20" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="18" y="23" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  <path d="M3,49 H45 M3,45 v8 M45,45 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19.5" y="52" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\ell$</div></foreignObject>
  <foreignObject x="53" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M57,20 L49,27" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M52.9,26.1 L49,27 L50.4,23.2" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="109" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{dimensions and}$</div></foreignObject>
  <foreignObject x="78" y="131" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{material of a wire}$</div></foreignObject>
  <foreignObject x="78" y="156" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="210" y="154" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="155.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <path d="M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="35" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="12" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="34" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{connected in series}$</div></foreignObject>
  <foreignObject x="436" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same current}$</div></foreignObject>
  <rect x="436" y="156" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="157.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{tot} = \Sigma R$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <path d="M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="19" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="19" cy="54" r="2.2" fill="#1a4b2e"/>
  <rect x="38" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="42" cy="54" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="48" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{connected in parallel}$</div></foreignObject>
  <foreignObject x="78" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same voltage}$</div></foreignObject>
  <rect x="78" y="240" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="241.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{tot} = \Sigma 1/R$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M2,32 H28 L58,10 M28,32 L58,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M4,24 L21,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,21.4 L21,24 L16.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="5" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_1$</div></foreignObject>
  <path d="M30,21 L44,11" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.5,11.7 L44,11 L41.6,16.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_2$</div></foreignObject>
  <path d="M30,43 L44,53" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.6,48.0 L44,53 L38.5,52.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="34" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_3$</div></foreignObject>
  </g>
  <foreignObject x="436" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{current branches}$</div></foreignObject>
  <foreignObject x="436" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{junction}$</div></foreignObject>
  <rect x="436" y="240" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="241.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{in} = \Sigma I_\text{out}$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,274)">
  <path d="M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="37" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="6" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_1$</div></foreignObject>
  <foreignObject x="35" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_2$</div></foreignObject>
  <path d="M37,30 a10,10 0 1 1 -10,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M23,43.5 L27,39.5 L31,43.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15.5" y="24" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  </g>
  <foreignObject x="78" y="282" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{closed loop}$</div></foreignObject>
  <foreignObject x="78" y="307" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voltages}$</div></foreignObject>
  <rect x="191" y="305" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="306.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,341.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,274)">
  <path d="M8,29 V20 H22 M38,20 H56 V56 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="20" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,8 V2 M20,11 L16,6 M40,11 L44,6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,36 H38 M22,32.5 v7 M38,32.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="39" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,28 L56,48" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,43.2 L56,48 L53.4,43.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="31" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="282" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{power or energy of a device}$</div></foreignObject>
  <foreignObject x="436" y="307" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="520" y="305" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="306.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <path d="M362,341.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,363)">
  <rect x="2" y="5" width="27" height="55" rx="4" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <path d="M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="6" y="16" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M4,40 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,46 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="17.5" y="37" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  <rect x="35" y="7" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="346" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a battery has}$</div></foreignObject>
  <foreignObject x="78" y="368" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{internal resistance}$</div></foreignObject>
  <foreignObject x="78" y="393" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{derive by a loop}$</div></foreignObject>
  <rect x="78" y="418" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="419.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,447.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 300" role="img" aria-label="Recognition chart: how do I know which law to use? Draw the circuit diagram first and see which sign of the task fits. Beside each sign is a circuit picture. Charge passes in a time: current is charge divided by time. The picture shows positive charges passing through the cross-section of a wire, the charge delta Q, with the current I pointing right. Voltage and current are known: resistance follows from Ohm&#x27;s law, voltage is resistance times current. The picture shows a cell and a resistor R with a voltage U across it and a current I through it. Dimensions and material of a wire: resistance is resistivity times length divided by cross-sectional area. The picture shows a wire of length l, cross-sectional area A and resistivity rho. In series: the current is the same and the total resistance is the sum of the resistances. The picture shows a cell and two resistors R one and R two one after another in the same circuit, current I. In parallel: the voltage is the same and the reciprocal of the total resistance is the sum of the reciprocals. The picture shows two resistors R one and R two connected in parallel across a cell. The current branches: the currents into a junction add up to the currents out. The picture shows a current I one entering a junction and splitting into currents I two and I three. Closed loop: the voltages add up to zero. The picture shows a loop with the source voltage epsilon and the resistor voltages delta V one and delta V two, and an arrow going round the loop. Power or energy of a device: power is voltage times current. The picture shows a lamp across a cell, with the lamp voltage U and the current I. A cell has an internal resistance: find the terminal voltage by going round the loop, the voltages add up to zero. The picture shows the source voltage epsilon and the internal resistance r inside the cell, marked with a dashed line, and an external resistor R in the circuit." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{draw the circuit first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,37)">
  <rect x="1" y="18" width="62" height="22" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,14 V44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="11" cy="24" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M8.5,24 h5 M11,21.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="22" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M19.5,33 h5 M22,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="43" cy="26" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M40.5,26 h5 M43,23.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="33" r="4.5" fill="#ffffff" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M51.5,33 h5 M54,30.5 v5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta Q$</div></foreignObject>
  <path d="M20,52 L44,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M39.2,49.4 L44,52 L39.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="45" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{charge flows in a time}$</div></foreignObject>
  <foreignObject x="78" y="70" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{current}$</div></foreignObject>
  <rect x="182" y="68" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="69.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <path d="M4,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,37)">
  <path d="M8,29 V16 H22 M38,16 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="22" y="12" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="25" y="-1" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M22,28 H38 M22,24.5 v7 M38,24.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="32" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{voltage and current are known}$</div></foreignObject>
  <foreignObject x="436" y="70" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="568" y="68" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="69.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <path d="M362,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,37)">
  <rect x="3" y="20" width="42" height="20" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,20 a6,10 0 0 1 0,20 a6,10 0 0 1 0,-20 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="18" y="23" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\rho$</div></foreignObject>
  <path d="M3,49 H45 M3,45 v8 M45,45 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19.5" y="52" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\ell$</div></foreignObject>
  <foreignObject x="53" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M57,20 L49,27" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round"/>
  <path d="M52.9,26.1 L49,27 L50.4,23.2" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{dimensions and}$</div></foreignObject>
  <foreignObject x="794" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{material of a wire}$</div></foreignObject>
  <foreignObject x="794" y="81" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="926" y="79" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="930" y="80.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <path d="M720,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,118)">
  <path d="M8,29 V18 H13 M29,18 H35 M51,18 H56 V54 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="35" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="12" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="34" y="0" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{connected in series}$</div></foreignObject>
  <foreignObject x="78" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same current}$</div></foreignObject>
  <rect x="78" y="162" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="163.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{tot} = \Sigma R$</div></foreignObject>
  <path d="M4,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,118)">
  <path d="M7,29 V10 H42 M7,35 V54 H42 M19,10 V24 M19,40 V54 M42,10 V24 M42,40 V54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="19" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="19" cy="54" r="2.2" fill="#1a4b2e"/>
  <rect x="38" y="24" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="10" r="2.2" fill="#1a4b2e"/>
  <circle cx="42" cy="54" r="2.2" fill="#1a4b2e"/>
  <foreignObject x="24" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_1$</div></foreignObject>
  <foreignObject x="48" y="25" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{connected in parallel}$</div></foreignObject>
  <foreignObject x="436" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same voltage}$</div></foreignObject>
  <rect x="436" y="162" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="163.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{tot} = \Sigma 1/R$</div></foreignObject>
  <path d="M362,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,118)">
  <path d="M2,32 H28 L58,10 M28,32 L58,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="28" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M4,24 L21,24" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M16.2,21.4 L21,24 L16.2,26.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="5" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_1$</div></foreignObject>
  <path d="M30,21 L44,11" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.5,11.7 L44,11 L41.6,16.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_2$</div></foreignObject>
  <path d="M30,43 L44,53" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.6,48.0 L44,53 L38.5,52.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="34" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_3$</div></foreignObject>
  </g>
  <foreignObject x="794" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{current branches}$</div></foreignObject>
  <foreignObject x="794" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{junction}$</div></foreignObject>
  <rect x="794" y="162" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="163.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{in} = \Sigma I_\text{out}$</div></foreignObject>
  <path d="M720,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,213)">
  <path d="M10,29 V18 H16 M30,18 H38 M52,18 H60 V58 H10 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="15" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="37" y="14" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="6" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_1$</div></foreignObject>
  <foreignObject x="35" y="-1" width="26" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta V_2$</div></foreignObject>
  <path d="M37,30 a10,10 0 1 1 -10,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M23,43.5 L27,39.5 L31,43.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15.5" y="24" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  </g>
  <foreignObject x="78" y="221" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{closed loop}$</div></foreignObject>
  <foreignObject x="78" y="246" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voltages}$</div></foreignObject>
  <rect x="191" y="244" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="245.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M4,297.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,213)">
  <path d="M8,29 V20 H22 M38,20 H56 V56 H8 V35" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,29 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,35 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="20" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M24.5,14.5 L35.5,25.5 M35.5,14.5 L24.5,25.5" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30,8 V2 M20,11 L16,6 M40,11 L44,6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M22,36 H38 M22,32.5 v7 M38,32.5 v7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="25" y="39" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U$</div></foreignObject>
  <path d="M56,28 L56,48" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,43.2 L56,48 L53.4,43.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="31" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="436" y="221" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{power or energy of a device}$</div></foreignObject>
  <foreignObject x="436" y="246" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="520" y="244" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="245.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <path d="M362,297.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,213)">
  <rect x="2" y="5" width="27" height="55" rx="4" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-dasharray="3 2.5"/>
  <path d="M10,16 V11 H35 M51,11 H56 V54 H10 V46 M10,32 V40" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="6" y="16" width="8" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M4,40 h12" fill="none" stroke="#1a4b2e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M7,46 h6" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="17.5" y="37" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\varepsilon$</div></foreignObject>
  <rect x="35" y="7" width="16" height="8" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="38" y="15" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$R$</div></foreignObject>
  <path d="M56,25 L56,45" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.6,40.2 L56,45 L53.4,40.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="58" y="28" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="794" y="196" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a battery has}$</div></foreignObject>
  <foreignObject x="794" y="218" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{internal resistance}$</div></foreignObject>
  <foreignObject x="794" y="243" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{derive by a loop}$</div></foreignObject>
  <rect x="794" y="268" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="269.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <path d="M720,297.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

In a circuit problem in the exam it pays to work out the connection first. The same current passes through components connected in series, and the voltage across components connected in parallel is the same. After that Kirchhoff's laws and Ohm's law give the currents and voltages, and the power and energy follow from them.

This answers the opening question. The devices of the cottage are connected to the battery in parallel, so the voltage across each is $12\,\text{V}$. The LED lights take a current of $\tfrac{6.0\,\text{W}}{12\,\text{V}} = 0.50\,\text{A}$ and the cool box $\tfrac{48\,\text{W}}{12\,\text{V}} = 4.0\,\text{A}$, and the battery supplies their sum $4.5\,\text{A}$. The battery capacity of $100\,\text{Ah}$ lasts $200\,\text{h}$, that is, more than eight days, for the lights alone, but only about $22\,\text{h}$ for both.

<svg data-fig="mokki" viewBox="0 0 600 356" role="img" aria-label="Circuit diagram, not to scale. On the left a 12-volt battery, positive terminal at the top. Two branches are connected in parallel to the battery: LED lights with a power of 6.0 watts and a cool box with a power of 48 watts. Violet current arrows: a current of 4.5 amperes leaves the positive terminal of the battery and divides at the junction into a current of 0.50 amperes to the LED lights and a current of 4.0 amperes to the cool box. The currents of the branches join in the lower wire and return to the negative terminal of the battery." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-mokki.webp" x="1.2" y="1.2" width="597" height="360.7" preserveAspectRatio="none"/>
  <foreignObject x="94" y="158.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="96" y="198.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$12\,\text{V}$</div></foreignObject>
  <foreignObject x="282" y="164.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{LED}$</div></foreignObject>
  <foreignObject x="282" y="198.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$6.0\,\text{W}$</div></foreignObject>
  <foreignObject x="436" y="164.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{cool box}$</div></foreignObject>
  <foreignObject x="436" y="198.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$48\,\text{W}$</div></foreignObject>
  <foreignObject x="120" y="25.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$4.5\,\text{A}$</div></foreignObject>
  <foreignObject x="153" y="252.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$0.50\,\text{A}$</div></foreignObject>
  <foreignObject x="326" y="252.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$4.0\,\text{A}$</div></foreignObject>
  <foreignObject x="120" y="329.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$4.5\,\text{A}$</div></foreignObject>
</svg>

```pysahdy
Why is the voltage across both the LED lights and the cooler $12\,\text{V}$?
---
The devices are connected to the battery in parallel, and components connected in parallel have the same voltage across them as the source.
```

## Formula: Direct-current circuits and electrical energy

### Current, voltage and resistance

```kaavat
electric current :: I = \frac{\Delta Q}{\Delta t}
voltage drop across a conductor :: U = RI
resistance of a conductor :: R = \rho\,\frac{\ell}{A}
```

where $I$ is the current ($\text{A}$), $\Delta Q$ the charge that has passed through a cross-section ($\text{C}$), $\Delta t$ the time ($\text{s}$), $U$ the voltage across the component ($\text{V}$), $R$ the resistance ($\Omega$), $\rho$ the resistivity ($\Omega\cdot\text{m}$), $\ell$ the length of the wire ($\text{m}$) and $A$ the cross-sectional area ($\text{m}^2$). By Ohm's law the resistance of a metal conductor is constant when the temperature stays the same. The resistance of a filament lamp increases as the filament heats up. An ammeter is connected in series and a voltmeter in parallel.

### Connections and Kirchhoff's laws

```kaavat
total resistance of resistors in series :: R_\text{tot} = \Sigma R
total resistance of resistors in parallel :: \frac{1}{R_\text{tot}} = \Sigma\frac{1}{R}
Kirchhoff's first law :: \Sigma I_\text{in} = \Sigma I_\text{out}
Kirchhoff's second law :: \Sigma \Delta V = 0
```

The first is the total resistance $R_\text{tot}$ of resistors connected in series and the second of resistors connected in parallel; $\Sigma$ means a sum, and in the current law $I_\text{in}$ are the currents into a junction and $I_\text{out}$ those out of it. The current law holds at a junction, because charge is conserved. The voltage law holds when a loop is gone round once: the potential $V$ rises in the source from the negative terminal to the positive terminal and falls by $RI$ across a resistor in the direction of the current. That is why the voltage across parallel branches is the same.

### Power and energy

```kaavat
power consumed in a conductor :: P = UI
power :: P = \frac{W}{\Delta t}
```

where $P$ is the power ($\text{W}$) and $W$ the electrical energy transformed in the time $\Delta t$ ($\text{J}$ or $\text{kWh}$). The form $P = UI$ holds for every component. The power of a resistor can also be found from the current alone or from the voltage alone by substituting Ohm's law (Derive it yourself below). In series the larger resistance gets the larger power, in parallel the smaller. Units of energy are converted by substitution: $1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s} = 3.6\,\text{MJ}$. The letter $W$ is used for energy, because $E$ is the emf.

```pysahdy
Two resistors are connected in series. Which one gets the greater power?
---
The one with the greater resistance. In series the current $I$ is the same, so the power $P = RI^2$ grows with the resistance.
```

```johda
Derive the power $P$ of a resistor in terms of the current $I$ and in terms of the voltage $U$.
---
The power is $P = UI$, and by Ohm's law the voltage across the resistor is $U = RI$. Substitute the voltage into the power:

$$P = UI = RI \cdot I = RI^2$$

By Ohm's law the current is $I = \tfrac{U}{R}$. Substitute the current into the power:

$$P = UI = U \cdot \frac{U}{R} = \frac{U^2}{R}$$

These forms hold only for a resistor that obeys Ohm's law.
```

### Battery and accumulator

A battery is described by a model in which the emf $E$ ($\text{V}$) and the internal resistance $R_\text{s}$ ($\Omega$) are in series. When a current $I$ flows from the battery, part of the emf is used inside the battery, so the terminal voltage $U$ ($\text{V}$), the voltage between the terminals, is smaller than the emf. The resistance of the external circuit is $R$ ($\Omega$).

<svg data-fig="piiri" viewBox="0 0 600 330" role="img" aria-label="Circuit diagram, no numerical values. On the left a dashed box, the battery. Inside it the emf E, drawn with the symbol of a voltage source, and the internal resistance R s, drawn as a resistor, are in series. The terminals of the battery are on the right edge of the box, the positive terminal at the top and the negative terminal at the bottom, and between them the terminal voltage U. An external resistor R is connected to the terminals. A violet current I flows from the positive terminal through the resistor R back to the negative terminal." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-piiri.webp" x="9.7" y="1.2" width="582.5" height="327.7" preserveAspectRatio="none"/>
  <foreignObject x="64" y="251" width="74" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px;color:#6b7480">$\text{battery}$</div></foreignObject>
  <foreignObject x="184" y="121" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$+$</div></foreignObject>
  <foreignObject x="96" y="135.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$E$</div></foreignObject>
  <foreignObject x="91" y="190.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$R_\text{s}$</div></foreignObject>
  <foreignObject x="324" y="71" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$+$</div></foreignObject>
  <foreignObject x="324" y="223" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$-$</div></foreignObject>
  <foreignObject x="248" y="145.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$U$</div></foreignObject>
  <foreignObject x="494" y="165.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$R$</div></foreignObject>
  <foreignObject x="380" y="19.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
</svg>

```pysahdy
Why is the terminal voltage of a battery smaller than its emf when a current flows in the circuit?
---
Part of the emf is used up in the internal resistance of the battery. The terminal voltage is $U = E - R_\text{s}I$.
```

```johda
A resistor $R$ is connected to the terminals of a battery. Derive the current $I$ in the circuit and the terminal voltage $U$ of the battery.
---
Go once round the circuit in the direction of the current using Kirchhoff's second law. The potential rises by the emf $E$ in the source and falls by $R_\text{s}I$ in the internal resistance and by $RI$ in the external resistor:

$$E - R_\text{s}I - RI = 0$$

Solve for the current:

$$I = \frac{E}{R + R_\text{s}}$$

The terminal voltage is the voltage across the external resistor, the emf minus the voltage drop across the internal resistance:

$$U = RI = E - R_\text{s}I$$
```

```kaavat
electric current :: I = \frac{\Delta Q}{\Delta t}
```

where $Q$ is the capacity of the battery ($\text{Ah}$ or $\text{C}$), the charge $\Delta Q$ it gives in the time $\Delta t$. The model assumes that $E$ and $R_\text{s}$ stay constant. The energy of a battery is $W = UQ$, where $U$ is the rated voltage. During charging the current flows through the battery the other way, so the terminal voltage is larger than the emf.

The $(I, U)$ graph of a battery is a falling straight line. It crosses the vertical axis at the emf $E$ and the horizontal axis at the short-circuit current $I_\text{k} = \tfrac{E}{R_\text{s}}$, and its slope is $-R_\text{s}$.

<svg data-fig="napa" viewBox="0 0 600 380" role="img" aria-label="Schematic, no numerical values: the terminal voltage U of a battery as a function of the current I. A falling straight line starts on the vertical axis at the emf E and crosses the horizontal axis at the short-circuit current I k. A slope triangle is drawn on the line, with horizontal side delta I and vertical side delta U; the slope is minus R s. At the upper end of the line, at small currents, the terminal voltage is almost E." style="max-width:100%;font-size:24px">
  <line x1="79" y1="320" x2="484" y2="320" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,320 L483,326 L483,314 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="321" x2="80" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,34 L86,47 L74,47 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="50" y="325.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$I$</div></foreignObject>
  <foreignObject x="70" y="3.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <polyline points="80,103.5 431,320" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="80" cy="103.5" r="6" fill="#1971c2"/>
  <foreignObject x="48" y="89" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$E$</div></foreignObject>
  <circle cx="431" cy="320" r="6" fill="#c92a2a"/>
  <foreignObject x="414.5" y="331.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$I_\text{k}$</div></foreignObject>
  <line x1="177.5" y1="163.5" x2="314" y2="163.5" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="314" y1="163.5" x2="314" y2="248" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="229" y="129" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\Delta I$</div></foreignObject>
  <foreignObject x="326" y="191" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\Delta U$</div></foreignObject>
  <foreignObject x="298.5" y="106" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{slope } {-R_\text{s}}$</div></foreignObject>
</svg>

## Common mistakes {Virheet}

- **Current is used up.** The same current enters a component and leaves it; what changes in the component is energy, not current.
- **The source voltage for a series resistor.** Only part of the source voltage is across a resistor connected in series. First calculate the current, then $U_1 = R_1 I$.
- **The reciprocal is forgotten.** A calculation for a parallel connection first gives $\tfrac{1}{R}$, which is inverted at the end. The total resistance is smaller than the smallest resistance of a branch.
- **A filament lamp treated by Ohm's law.** The resistance of a hot filament is larger, so the resistance of the lamp is calculated as the ratio $U : I$ separately at each point.
- **The terminal voltage is always the rated voltage.** When current is drawn from a battery, the terminal voltage is smaller than the emf by $R_\text{s} I$.
- **The kilowatt-hour as power.** $\text{kWh}$ is a unit of energy: kilowatts are multiplied by hours, and minutes are first converted into hours.
- **Milliampere-hours as energy.** $\text{mAh}$ is a unit of charge, so batteries are compared by their energy $W = UQ$.

## Review if needed {Kertaa}

- The quantities of a circuit: [*Electric circuit, current and voltage*](fy6-1.html), [*Measurements in an electric circuit*](fy6-2.html) and [*Resistance and Ohm's law*](fy6-3.html).
- Connections: [*Resistors in series and in parallel*](fy6-4.html) and [*Kirchhoff's laws and potential in a circuit*](fy6-5.html).
- Power and energy: [*Electric power and the heating of a resistor*](fy6-6.html) and [*Electrical energy at home*](fy6-7.html).
- Sources: [*Electromotive force and internal resistance*](fy6-8.html) and [*Batteries and the charging circuit*](fy6-9.html).

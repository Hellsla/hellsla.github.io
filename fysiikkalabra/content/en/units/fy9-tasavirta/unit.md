# Direct-current circuits and electrical energy

> **Why** does the cottage battery last more than a week for the LED lights alone, but only a day together with the cool box?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a red summer cottage on a lakeshore at dusk. The sky is dark blue above and warm orange at the horizon, with a crescent moon and a few stars. Warm yellow light shines from the windows of the cottage. In the yard there is a solar panel on a stand, and its cable runs to a grey battery box on the wall of the cottage. On the porch steps there is a blue cool box. On the shore there is a jetty and a rowing boat, in the background the spruce forest of the opposite shore, and a birch and spruces grow beside the cottage." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-tasavirta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

In a direct-current circuit the source maintains a **voltage**, and the voltage drives a **current** through the circuit. The size of the current is set by the resistance of the whole circuit, so the same battery gives different currents to different loads. Current is not used up in a component: the component transforms the electrical energy carried by the charges into light, motion or internal energy. **Power** tells how fast energy is transformed.

<svg data-fig="kartta" viewBox="0 0 380 2090" role="img" aria-label="Recognition chart: how do I know which law to use? Draw the circuit diagram first and see which sign of the task fits. Under each sign is a circuit picture. Charge passes in a time: current is charge divided by time. The picture shows positive charges passing through the cross-section of a wire, the charge delta Q, with the current I pointing right. Voltage and current are known: resistance follows from Ohm&#x27;s law, voltage is resistance times current. The picture shows a cell and a resistor R with a voltage U across it and a current I through it. Dimensions and material of a wire: resistance is resistivity times length divided by cross-sectional area. The picture shows a wire of length l, cross-sectional area A and resistivity rho. In series: the current is the same and the total resistance is the sum of the resistances. The picture shows a cell and two resistors R one and R two one after another in the same circuit, current I. In parallel: the voltage is the same and the reciprocal of the total resistance is the sum of the reciprocals. The picture shows two resistors R one and R two connected in parallel across a cell. The current branches: the currents into a junction add up to the currents out. The picture shows a current I one entering a junction and splitting into currents I two and I three. Closed loop: the voltages add up to zero. The picture shows a loop with the source voltage epsilon and the resistor voltages delta V one and delta V two, and an arrow going round the loop. Power or energy of a device: power is voltage times current. The picture shows a lamp across a cell, with the lamp voltage U and the current I. A cell has an internal resistance: find the terminal voltage by going round the loop, the voltages add up to zero. The picture shows the source voltage epsilon and the internal resistance r inside the cell, marked with a dashed line, and an external resistor R in the circuit." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1978" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{draw the circuit first, then the sign}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{charge flows in a time}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{current}$</div></foreignObject>
  <rect x="232" y="142" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="145" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = \Delta Q/\Delta t$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <rect x="8" y="18" width="128" height="32" rx="2" fill="#e9ecef" stroke="#8a96a3" stroke-width="2"/>
  <line x1="72" y1="12" x2="72" y2="56" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <circle cx="24" cy="30" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="19" y="23.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="44" cy="40" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="39" y="33.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="58" cy="28" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="53" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="88" cy="36" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="83" y="29.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="108" cy="28" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="103" y="21.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <circle cx="122" cy="42" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="1.5"/>
  <foreignObject x="117" y="35.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <line x1="84" y1="61" x2="117" y2="61" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="118" y1="61" x2="110" y2="65.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="118" y1="61" x2="110" y2="56.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="124" y="54.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  <foreignObject x="57" y="1.5" width="30" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta Q$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{voltage and current are known}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="262" y="364" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="367" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = RI$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="20" y1="14" x2="61" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="83" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="61" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="66" y="-4.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R$</div></foreignObject>
  <line x1="61" y1="28" x2="83" y2="28" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="61" y1="24" x2="61" y2="32" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="83" y1="24" x2="83" y2="32" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="65" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{dimensions and material of a wire}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{resistance}$</div></foreignObject>
  <rect x="242" y="586" width="120" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="246" y="589" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R = \rho\ell/A$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <rect x="14" y="24" width="96" height="26" rx="2" fill="#e9ecef" stroke="#8a96a3" stroke-width="2"/>
  <path d="M110,24 A7,13 0 0 1 110,50 A7,13 0 0 1 110,24 Z" fill="#cfd4da" stroke="#8a96a3" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="55" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\rho$</div></foreignObject>
  <line x1="14" y1="60" x2="110" y2="60" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="14" y1="56" x2="14" y2="64" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="56" x2="110" y2="64" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="55" y="53.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\ell$</div></foreignObject>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$A$</div></foreignObject>
  <line x1="128" y1="29" x2="117" y2="33.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="116" y1="34" x2="121.5" y2="27" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="116" y1="34" x2="125" y2="35" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  </g>
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{connected in series}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same current}$</div></foreignObject>
  <rect x="222" y="808" width="140" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="226" y="811" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$R_\text{tot} = \Sigma R$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <line x1="20" y1="14" x2="41" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="63" y1="14" x2="81" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="103" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="41" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="81" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="43" y="-4.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R_1$</div></foreignObject>
  <foreignObject x="83" y="-4.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R_2$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{connected in parallel}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{same voltage}$</div></foreignObject>
  <rect x="212" y="1030" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="1033" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$1/R_\text{tot} = \Sigma 1/R$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <line x1="20" y1="14" x2="110" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="110" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="14" x2="20" y2="32" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="42" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="70" y1="14" x2="70" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="48" x2="70" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <rect x="65.5" y="26" width="9" height="22" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="70" cy="14" r="2.6" fill="#1f2933"/>
  <circle cx="70" cy="58" r="2.6" fill="#1f2933"/>
  <line x1="110" y1="14" x2="110" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="110" y1="48" x2="110" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <rect x="105.5" y="26" width="9" height="22" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <circle cx="110" cy="14" r="2.6" fill="#1f2933"/>
  <circle cx="110" cy="58" r="2.6" fill="#1f2933"/>
  <foreignObject x="78" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$R_1$</div></foreignObject>
  <foreignObject x="118" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$R_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1312" x2="30" y2="1312" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{current branches}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{junction}$</div></foreignObject>
  <rect x="212" y="1252" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="1255" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma I_\text{in} = \Sigma I_\text{out}$</div></foreignObject>
  <rect x="40" y="1282" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1286) scale(1.6)">
  <line x1="8" y1="37" x2="60" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="60" y1="37" x2="104" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="60" y1="37" x2="104" y2="60" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <circle cx="60" cy="37" r="2.6" fill="#1f2933"/>
  <line x1="14" y1="26" x2="41" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="42" y1="26" x2="34" y2="30.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="42" y1="26" x2="34" y2="21.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="18.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_1$</div></foreignObject>
  <line x1="78" y1="20" x2="97" y2="10.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="10" x2="93" y2="17.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="10" x2="89" y2="9.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="104.5" y="5.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_2$</div></foreignObject>
  <line x1="78" y1="54" x2="97" y2="63.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="64" x2="89" y2="64.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="64" x2="93" y2="56.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="104.5" y="55.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$I_3$</div></foreignObject>
  </g>
  <line x1="14" y1="1534" x2="30" y2="1534" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1430" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1440.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{closed loop}$</div></foreignObject>
  <line x1="40" y1="1470" x2="362" y2="1470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1476" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voltages}$</div></foreignObject>
  <rect x="232" y="1474" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1477" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <rect x="40" y="1504" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1508) scale(1.6)">
  <line x1="20" y1="14" x2="41" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="63" y1="14" x2="81" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="103" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="41" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <rect x="81" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <path d="M72,24 A14,14 0 1 1 58,38" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round"/>
  <path d="M58,32 L54,40 L62,40 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="4" y="30.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\varepsilon$</div></foreignObject>
  <foreignObject x="39" y="-4.5" width="26" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta V_1$</div></foreignObject>
  <foreignObject x="79" y="-4.5" width="26" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Delta V_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1756" x2="30" y2="1756" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1652" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1662.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{power or energy of a device}$</div></foreignObject>
  <line x1="40" y1="1692" x2="362" y2="1692" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1698" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{power}$</div></foreignObject>
  <rect x="262" y="1696" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1699" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$P = UI$</div></foreignObject>
  <rect x="40" y="1726" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1730) scale(1.6)">
  <line x1="20" y1="14" x2="62" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="72" cy="14" r="9" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="65.5" y1="7.5" x2="78.5" y2="20.5" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="65.5" y1="20.5" x2="78.5" y2="7.5" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="5.5" x2="58" y2="2.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="1" x2="72" y2="-4" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="82" y1="5.5" x2="86" y2="2.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="58" y1="30" x2="86" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="58" y1="26" x2="58" y2="34" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="86" y1="26" x2="86" y2="34" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="65" y="32.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
  <line x1="14" y1="1978" x2="30" y2="1978" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1874" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1884.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a battery has internal resistance}$</div></foreignObject>
  <line x1="40" y1="1914" x2="362" y2="1914" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1920" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{derive by a loop}$</div></foreignObject>
  <rect x="232" y="1918" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1921" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <rect x="40" y="1948" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1952) scale(1.6)">
  <rect x="10" y="6" width="46" height="62" rx="6" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="30" y1="14" x2="61" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="83" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="30" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="58" x2="30" y2="54" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="14" x2="30" y2="16" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="37" x2="30" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <rect x="25.5" y="15" width="9" height="22" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <line x1="21" y1="45" x2="39" y2="45" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="25" y1="51" x2="35" y2="51" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="61" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="66" y="-4.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R$</div></foreignObject>
  <foreignObject x="42" y="41.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\varepsilon$</div></foreignObject>
  <foreignObject x="38" y="19.5" width="10" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$r$</div></foreignObject>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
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

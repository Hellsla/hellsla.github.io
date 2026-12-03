# Electric field and the capacitor

> **Why** does the spark that jumps from a door handle on a frosty day do no harm, although its voltage is thousands of volts?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a winter evening in a hallway. In the middle there is a wooden front door with a brass handle on a long metal plate. From the right a hand in a red knitted sleeve reaches towards the handle, and a small bright spark flashes between the fingertip and the metal plate. On the floor there is a striped woollen rug. On the left there is a window showing a snowy night, the moon and spruces, and a radiator under the window. A woolly hat hangs on the coat rack on the wall." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

The tasks of the lesson start from the same idea: **a charge creates an electric field around itself, and the field exerts a force on another charge**, $\overline{F} = q\overline{E}$. On a positive charge the force points in the direction of the field and on a negative charge against the field. When the field moves a charge, it does work, and the potential energy of the charge changes like the gravitational potential energy of a ball in the gravitational field. A capacitor stores energy in the field between its plates. Semiconductor components and electrical safety return to the same quantities: voltage, current and the field a dielectric can withstand.

```pysahdy
In which direction does the electric force act on an electron when the field points to the right?
---
The electron's charge is negative, so the force points against the field, that is, to the left.
```

<svg data-fig="kartta" viewBox="0 0 380 1898" role="img" aria-label="Recognition chart: how do I know which law to use? Draw the situation first and see which sign of the task fits. Under each sign is a situation picture. Two charged bodies: the Coulomb force is the Coulomb constant times the product of the charges divided by the square of the distance. The picture shows two charges of the same sign, Q one and Q two, at a distance r, with the Coulomb forces pushing them apart. A charge in an electric field: field strength is force divided by charge. The picture shows a positive charge Q in an electric field E, with the force F pointing in the direction of the field. A uniform field between plates: voltage is field strength times distance. The picture shows two plates, the upper one positive, a uniform field E pointing down and the gap d between the plates. A charge accelerates through a voltage: the work of the field, the product of charge and voltage, equals the kinetic energy. The picture shows a positive charge leaving the positive plate towards the negative one at velocity v, with a voltage U between the plates. Charge of a capacitor: charge is capacitance times voltage. The picture shows a capacitor with the charges plus Q and minus Q on its plates and the voltage U across it. Dimensions of a plate capacitor: capacitance is the permittivity of vacuum times the relative permittivity times the area divided by the distance between the plates. The picture shows a plate capacitor with plate area A, gap d and a material of relative permittivity epsilon r between the plates. Energy of a capacitor: half of the product of capacitance and the square of voltage. The picture shows energy E released from a capacitor of capacitance C and voltage U. An LED needs a series resistor: Kirchhoff&#x27;s second law applies to the loop, the voltages add up to zero. The picture shows a cell, a series resistor R and an LED in series, current I, with light coming from the LED." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1786" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{draw the situation first, then the sign}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{two charged bodies}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="212" y="142" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="145" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_E = kQ_1Q_2/r^2$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <circle cx="34" cy="37" r="10" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="30" y1="37" x2="38" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="34" y1="33" x2="34" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <circle cx="110" cy="37" r="10" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="106" y1="37" x2="114" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="110" y1="33" x2="110" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="34" y1="37" x2="19" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M12,37 L20,33.5 L20,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="11" y="15.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_E$</div></foreignObject>
  <line x1="110" y1="37" x2="125" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M132,37 L124,40.5 L124,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="111" y="15.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="24.5" y="49.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_1$</div></foreignObject>
  <foreignObject x="100.5" y="49.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q_2$</div></foreignObject>
  <line x1="44" y1="37" x2="100" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <foreignObject x="65" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a charge in an electric field}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{field strength}$</div></foreignObject>
  <rect x="252" y="364" width="110" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="256" y="367" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = F_E/Q$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="8" y1="16" x2="75" y2="16" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="16" x2="68" y2="20.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="16" x2="68" y2="11.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="8" y1="37" x2="75" y2="37" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="37" x2="68" y2="41.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="37" x2="68" y2="32.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="8" y1="58" x2="75" y2="58" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="76" y1="58" x2="68" y2="62.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="76" y1="58" x2="68" y2="53.5" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="33" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{E}$</div></foreignObject>
  <circle cx="96" cy="37" r="9" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="92" y1="37" x2="100" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="33" x2="96" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="105" y1="37" x2="127" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M134,37 L126,40.5 L126,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="111" y="17.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_E$</div></foreignObject>
  <foreignObject x="89" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$Q$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{uniform field between plates}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{voltage and distance}$</div></foreignObject>
  <rect x="262" y="586" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="589" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$U = Ed$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <line x1="24" y1="14" x2="120" y2="14" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="24" y1="58" x2="120" y2="58" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <foreignObject x="28" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="28" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="46" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="46" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="64" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="64" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="82" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="82" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="100" y="0.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="100" y="59.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <line x1="46" y1="20" x2="46" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="46" y1="52" x2="41.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="46" y1="52" x2="50.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="20" x2="72" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="52" x2="67.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="52" x2="76.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="20" x2="98" y2="51" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <line x1="98" y1="52" x2="93.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <line x1="98" y1="52" x2="102.5" y2="44" stroke="#6b7480" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="108" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\overline{E}$</div></foreignObject>
  <line x1="14" y1="14" x2="14" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="10" y1="14" x2="18" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="10" y1="58" x2="18" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="-2" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$d$</div></foreignObject>
  </g>
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a charge accelerated by a voltage}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work and energy}$</div></foreignObject>
  <rect x="212" y="808" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="811" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$QU = \tfrac12 mv^2$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <line x1="30" y1="8" x2="30" y2="66" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="114" y1="8" x2="114" y2="66" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <foreignObject x="18" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="118" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="18" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="118" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <foreignObject x="18" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$+$</div></foreignObject>
  <foreignObject x="118" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$-$</div></foreignObject>
  <circle cx="46" cy="37" r="8" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="42" y1="37" x2="50" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="46" y1="33" x2="46" y2="41" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="56" y1="37" x2="87" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="88" y1="37" x2="80" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="88" y1="37" x2="80" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="92" y="30.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="65" y="53.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{charge of a capacitor}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{capacitance}$</div></foreignObject>
  <rect x="262" y="1030" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1033" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$Q = CU$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <line x1="46" y1="26" x2="98" y2="26" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="46" y1="46" x2="98" y2="46" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="72" y1="8" x2="72" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="46" x2="72" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="112" y="19.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$+Q$</div></foreignObject>
  <foreignObject x="112" y="39.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$-Q$</div></foreignObject>
  <line x1="28" y1="26" x2="28" y2="46" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="24" y1="26" x2="32" y2="26" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="24" y1="46" x2="32" y2="46" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="12" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$U$</div></foreignObject>
  </g>
  <line x1="14" y1="1327" x2="30" y2="1327" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{dimensions of a plate capacitor}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{capacitance}$</div></foreignObject>
  <rect x="44" y="1280" width="190" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1283" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$C = \varepsilon_0\varepsilon_\text{r}A/d$</div></foreignObject>
  <rect x="40" y="1312" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1316) scale(1.6)">
  <rect x="26" y="14" width="92" height="6" rx="1" fill="#9aa5b1" stroke="#1f2933" stroke-width="1.5"/>
  <rect x="26" y="52" width="92" height="6" rx="1" fill="#9aa5b1" stroke="#1f2933" stroke-width="1.5"/>
  <rect x="26" y="20" width="92" height="32" fill="#e7f0f9"/>
  <foreignObject x="59" y="29.5" width="26" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\varepsilon_\text{r}$</div></foreignObject>
  <line x1="130" y1="20" x2="130" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="126" y1="20" x2="134" y2="20" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="126" y1="52" x2="134" y2="52" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="134" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$d$</div></foreignObject>
  <foreignObject x="65" y="-1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  </g>
  <line x1="14" y1="1564" x2="30" y2="1564" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1460" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1470.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{energy of a capacitor}$</div></foreignObject>
  <line x1="40" y1="1500" x2="362" y2="1500" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1506" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{stored energy}$</div></foreignObject>
  <rect x="242" y="1504" width="120" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="246" y="1507" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \tfrac12 CU^2$</div></foreignObject>
  <rect x="40" y="1534" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1538) scale(1.6)">
  <line x1="30" y1="26" x2="72" y2="26" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="30" y1="46" x2="72" y2="46" stroke="#1f2933" stroke-width="4" stroke-linecap="round"/>
  <line x1="51" y1="8" x2="51" y2="26" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="51" y1="46" x2="51" y2="64" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="10" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$C$</div></foreignObject>
  <foreignObject x="80" y="29.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$U$</div></foreignObject>
  <path d="M100,43 L124,43 L124,48 L138,36 L124,24 L124,29 L100,29 Z" fill="#ffc078" stroke-linejoin="round"/>
  <foreignObject x="111" y="13.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$E$</div></foreignObject>
  </g>
  <line x1="14" y1="1786" x2="30" y2="1786" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1682" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1692.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{an LED needs a series resistor}$</div></foreignObject>
  <line x1="40" y1="1722" x2="362" y2="1722" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1728" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{loop}$</div></foreignObject>
  <rect x="232" y="1726" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="1729" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\Delta V = 0$</div></foreignObject>
  <rect x="40" y="1756" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1760) scale(1.6)">
  <line x1="20" y1="14" x2="35" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="57" y1="14" x2="84" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="110" y1="14" x2="124" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="14" x2="124" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="58" x2="20" y2="58" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="58" x2="20" y2="42" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="20" y1="32" x2="20" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="11" y1="34" x2="29" y2="34" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="15" y1="40" x2="25" y2="40" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <rect x="35" y="9.5" width="22" height="9" rx="1" fill="#ffffff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="40" y="-4.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$R$</div></foreignObject>
  <path d="M84,6 L84,22 L100,14 Z" fill="#ffffff" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <line x1="100" y1="6" x2="100" y2="22" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="100" y1="14" x2="110" y2="14" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="102" y1="26" x2="113" y2="35.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="114" y1="36" x2="105" y2="34.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="114" y1="36" x2="110.5" y2="27.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="94" y1="28" x2="105" y2="37.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="38" x2="97" y2="36.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="38" x2="102.5" y2="29.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="28" x2="124" y2="45" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="46" x2="119.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="46" x2="128.5" y2="38" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="130" y="30.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  </g>
</svg>

The spark of the opening is solved with these laws. When you walk on a woollen rug, charge builds up on your body, and because of induction a charge of opposite sign moves to the nearby surface of the metal plate of the handle. The spark jumps when the field in the air gap exceeds the dielectric strength of air, about $3\,\text{MV/m}$. A spark of about $3\,\text{mm}$ therefore tells of a voltage of about $9\,\text{kV}$.

```pysahdy
What voltage is across a spark of about $2\,\text{mm}$, when the dielectric strength of air is $3\,\text{MV/m}$?
---
The voltage is $U = Ed \approx 3\,\text{MV/m} \cdot 2\,\text{mm} = 6\,\text{kV}$.
```

The voltage is large, but the body is a small capacitor with a capacitance of about $100\,\text{pF}$, so the charge is only about $0.9\,\mu\text{C}$ and the energy about $4\,\text{mJ}$. The discharge lasts about a microsecond. A dangerous current, about $50\,\text{mA}$ for one second, would carry $0.05\,\text{C}$ through the body, over $50\,000$ times more charge.

<svg data-fig="kipina" viewBox="0 0 600 540" role="img" aria-label="Schematic, not to scale. On the left a fingertip with negative charges on its surface. On the right the metal plate of the door handle, where positive charges have moved to the surface facing the finger because of induction. Between them there is an air gap of about 3 millimetres, crossed by green field lines from the plate to the finger and a bright bluish-white spark; the field is about 3 MV/m, the dielectric strength of air. Below, the calculation: the voltage U = E times d is about 9 kV, the body is a capacitor with a capacitance of about 100 pF, so the charge Q = C U is about 0.9 microcoulombs and the energy W = one half C U squared about 4 millijoules." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-kipina.webp" x="0" y="0" width="600" height="541.2" preserveAspectRatio="none"/>
  <foreignObject x="322" y="29" width="40" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#2b8a3e">$\overline{E}$</div></foreignObject>
  <foreignObject x="261" y="261" width="160" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$d \approx 3\,\text{mm}$</div></foreignObject>
  <foreignObject x="62.5" y="223" width="95" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{finger}$</div></foreignObject>
  <foreignObject x="457.5" y="253" width="95" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{handle}$</div></foreignObject>
  <foreignObject x="14" y="319.5" width="379" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:34px">$U = Ed \approx 3\,\text{MV/m} \cdot 3\,\text{mm} \approx 9\,\text{kV}$</div></foreignObject>
  <foreignObject x="14" y="381.5" width="397" height="41" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:34px">$Q = CU \approx 100\,\text{pF} \cdot 9\,\text{kV} \approx 0.9\,\mu\text{C}$</div></foreignObject>
  <foreignObject x="14" y="443" width="238" height="82" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:34px">$W = \dfrac12 CU^2 \approx 4\,\text{mJ}$</div></foreignObject>
</svg>

## Formula: Electric field and the capacitor

### Charge, force and field

```kaavat
Q = ne
magnitude of the Coulomb force :: F_E = k\,\frac{Q_1 Q_2}{r^2}
electric field strength :: E = \frac{F_E}{Q}
voltage in a uniform electric field :: U = Ed
```

where $n$ is the number of elementary charges, $e = 1.602 \cdot 10^{-19}\,\text{C}$ the elementary charge, $F_E$ the magnitude of the electric force ($\text{N}$), $Q_1$ and $Q_2$ the magnitudes of the charges ($\text{C}$), $r$ their distance ($\text{m}$), $k = 8.988 \cdot 10^{9}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{C}^2}$, $E$ the electric field strength ($\text{N/C} = \text{V/m}$) at the charge $Q$, $U$ the voltage between the plates ($\text{V}$) and $d$ the distance between the plates ($\text{m}$). The force on a positive charge is along the field, on a negative one opposite to it; as vectors $\overline{F}_E = Q\overline{E}$. Charge is conserved. Coulomb's law holds for point charges and uniformly charged spheres, and the forces of several charges are added as vectors. The relation $U = Ed$ holds only between large parallel plates, where the field is uniform.

<svg data-fig="levyt" viewBox="0 0 600 440" role="img" aria-label="Schematic: two horizontal plates. The upper plate is positive and its potential is 200 V; the lower, negative plate is the zero, 0 V. Between the plates there are five green vertical field lines pointing down: the field is uniform. Grey dashed lines are the equipotential surfaces 150 V, 100 V and 50 V. On the left a proton, whose red force arrow points down in the direction of the field. On the right an electron, whose red force arrow points up against the field, towards the higher potential." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sahkokentta-levyt.webp" x="0" y="0" width="600" height="447.5" preserveAspectRatio="none"/>
  <foreignObject x="34" y="124.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px;color:#6b7480">$150\,\text{V}$</div></foreignObject>
  <foreignObject x="34" y="194.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px;color:#6b7480">$100\,\text{V}$</div></foreignObject>
  <foreignObject x="48" y="264.5" width="62" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px;color:#6b7480">$50\,\text{V}$</div></foreignObject>
  <foreignObject x="34" y="45.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$200\,\text{V}$</div></foreignObject>
  <foreignObject x="61" y="343.5" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$0\,\text{V}$</div></foreignObject>
  <foreignObject x="524" y="285.5" width="40" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#2b8a3e">$\overline{E}$</div></foreignObject>
  <foreignObject x="230" y="245.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{F} = e\overline{E}$</span></div></foreignObject>
  <foreignObject x="486" y="157.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{F} = -e\overline{E}$</span></div></foreignObject>
  <foreignObject x="170.5" y="391.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{proton}$</div></foreignObject>
  <foreignObject x="414" y="391.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{electron}$</div></foreignObject>
</svg>

### Potential and energy

```kaavat
electric potential :: V = \frac{E_\text{p}}{Q}
work done by an electric field :: W = QU
```

where $V$ is the potential at a point ($\text{V}$) relative to a chosen zero, $E_\text{p}$ the electric potential energy of the charge $Q$ ($\text{J}$), $W$ the work done by the field ($\text{J}$) when the charge $Q$ moves from the point A to the point B, and $U = U_{AB} = V_A - V_B$ the voltage between the points. The work does not depend on the path. The field points from higher potential to lower, and a charge starting from rest moves in the direction in which its potential energy decreases. The energy unit $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$.

When a particle of mass $m$ ($\text{kg}$) and charge $Q$ starts from rest and is accelerated in an electric field through the voltage $U$, the work done by the field turns into the kinetic energy of the particle. Its final speed is $v$ ($\text{m/s}$).

```johda
A particle (mass $m$, charge $Q$) starts from rest and is accelerated in an electric field between two points with the voltage $U$ between them. Only the electric force does work. Derive an equation for the final speed $v$ of the particle.
---
By the work-energy principle of mechanics, the work done on the particle changes its kinetic energy. Only the electric force does work, and the particle starts from rest, so its initial kinetic energy is zero:

$$W = E_\text{k} - 0 = \tfrac12 mv^2$$

The work done by an electric field is $W = QU$. A charge starting from rest always moves in the direction in which the field does positive work, so the magnitude of the work is $\lvert Q \rvert U$, where $U$ is the magnitude of the voltage:

$$\tfrac12 mv^2 = \lvert Q \rvert U$$

Solve for the speed:

$$v = \sqrt{\frac{2\lvert Q \rvert U}{m}}$$

For example, an elementary charge accelerated through $1\,\text{V}$ gains the kinetic energy $1\,\text{eV}$.
```

### The capacitor

```kaavat
capacitor law :: Q = CU
capacitance of a parallel-plate capacitor :: C = \varepsilon_0\varepsilon_\text{r}\,\frac{A}{d}
energy of a capacitor :: W = \tfrac12 CU^2
```

where $C$ is the capacitance ($\text{F}$), $A$ the area of a plate ($\text{m}^2$), $\varepsilon_0 = 8.854 \cdot 10^{-12}\,\text{F/m}$, $\varepsilon_\text{r}$ the relative permittivity of the dielectric, $W$ the energy stored in the capacitor ($\text{J}$), also $W = \tfrac12 QU$. The formula of the parallel-plate capacitor holds when $d$ is small compared with the size of the plates and the dielectric fills the gap. For a capacitor connected to a source the voltage stays the same; for a disconnected one, the charge.

```pysahdy
What happens to the capacitance of a parallel-plate capacitor when the distance between the plates is doubled and everything else stays the same?
---
By $C = \varepsilon_0\varepsilon_\text{r}A/d$ the capacitance is inversely proportional to the distance $d$, so it halves.
```

The dielectric strength $E_\text{max}$ ($\text{V/m}$) of a dielectric is the largest electric field strength it can withstand. If the field grows larger, the dielectric starts to conduct and breakdown occurs between the plates, so the voltage of the capacitor has a largest value $U_\text{max}$ ($\text{V}$).

```johda
The plates of a parallel-plate capacitor are a distance $d$ apart, and the dielectric filling the gap has the dielectric strength $E_\text{max}$. Derive the largest voltage $U_\text{max}$ the capacitor can withstand.
---
Between the plates the field is uniform, so the voltage in a uniform electric field is

$$U = Ed$$

When the voltage grows, the field grows in the same proportion. Breakdown occurs when the field reaches the dielectric strength, $E = E_\text{max}$:

$$U_\text{max} = E_\text{max}d$$

The same reasoning gives the voltage of the spark at the start: across an air gap $d$ the voltage can be at most the one at which the field equals the dielectric strength of air.
```

### Components and safety

```kaavat
+ \eta = \frac{P}{GA}
voltage drop across a conductor :: U = RI
```

where $\eta$ is the efficiency of the solar cell, $P$ the electric power of the cell at the maximum power point ($\text{W}$), $G$ the intensity of the light falling on the cell, that is the power per unit area ($\text{W/m}^2$), and $A$ the area of the cell ($\text{m}^2$). The equation for the efficiency holds when the light falls perpendicular to the cell. The equation is extra information: it is not in the MAFY tables, and an exam gives it in the task when it is needed.

In the equation for the voltage drop $U$ is the voltage ($\text{V}$), $R$ the resistance ($\Omega$) and $I$ the current ($\text{A}$). The equation gives the current through the body, $I = \tfrac{U}{R}$, when $U$ is the touch voltage and $R$ the resistance of the whole current path. A diode conducts only in the forward direction, when its voltage exceeds the threshold voltage. A fuse protects the cable, a residual current device the person.

An LED is connected to a voltage source $U$ ($\text{V}$) in series with a series resistor $R$ ($\Omega$), which limits the current $I$ ($\text{A}$) to a suitable value. The voltage $U_\text{D}$ ($\text{V}$) of a conducting LED stays almost the same whatever the current.

<svg data-fig="etuvastus" viewBox="0 0 600 300" role="img" aria-label="Circuit diagram, no numbers. On the left a voltage source with the voltage U, its positive terminal at the top. A series resistor R is connected in the upper wire. On the right an LED in the forward direction: its triangle points down, from the positive side towards the negative side, and two small arrows of light leave it. The voltage of the LED is U D. A violet current I flows from the positive terminal through the resistor and the LED back to the negative terminal." style="max-width:100%;font-size:24px">
  <polyline points="140,152 140,70 250,70" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="330,70 440,70 440,142" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="440,176 440,250 140,250 140,168" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="114" y1="152" x2="166" y2="152" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="127" y1="168" x2="153" y2="168" stroke="#1f2933" stroke-width="7" stroke-linecap="butt"/>
  <foreignObject x="174" y="123" width="19" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:22px">$+$</div></foreignObject>
  <foreignObject x="86" y="145.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$U$</div></foreignObject>
  <rect x="250" y="58" width="80" height="24" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="280" y="19.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R$</div></foreignObject>
  <path d="M422,142 L458,142 L440,174 Z" fill="#ffffff" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <line x1="420" y1="176" x2="460" y2="176" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="464" y1="156" x2="483.5" y2="136.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M490,130 L486,140.5 L479.5,134 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="468" y1="170" x2="487.5" y2="150.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <path d="M494,144 L490,154.5 L483.5,148 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="502" y="170" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{LED}$</div></foreignObject>
  <line x1="400" y1="186" x2="400" y2="143" stroke="#6b7480" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M400,132 L405.5,144 L394.5,144 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="355" y="145.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$U_\text{D}$</div></foreignObject>
  <path d="M225,70 L205,62 L205,78 Z" fill="#7048e8" stroke-linejoin="round"/>
  <path d="M280,250 L300,242 L300,258 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="205" y="29.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
</svg>

```johda
An LED and a series resistor are connected in series to a voltage source $U$. The voltage of the LED is $U_\text{D}$, and the current in the circuit is to be $I$. Derive the resistance $R$ of the series resistor.
---
Go once round the circuit in the direction of the current using Kirchhoff's second law. The potential rises by $U$ in the source. It falls by the voltage drop $RI$ in the resistor (voltage drop across a conductor) and by $U_\text{D}$ in the LED:

$$U - RI - U_\text{D} = 0$$

Solve for the resistance:

$$R = \frac{U - U_\text{D}}{I}$$

Across the resistor there is therefore only the part of the source voltage that is not across the LED. The internal resistance of the source is assumed to be small.
```

## Common mistakes {Virheet}

- **The field and the force always in the same direction.** On a negative charge, such as an electron, the force points against the field.
- **Distance without the square.** In Coulomb's law twice the distance gives a quarter of the force.
- **The field increases when approaching a plate.** Between the plates the field is uniform: the force is the same everywhere.
- **Energy $QU$.** The capacitor stores $\tfrac12 QU$; the other half turns into internal energy of the conductors during charging.
- **A dielectric in a disconnected capacitor.** The charge stays the same, so the voltage and the energy decrease, not increase.
- **The series resistor without the voltage of the LED.** Across the resistor there is only $U - U_\text{D}$.
- **A high voltage is always dangerous.** The danger comes from a current through the body, driven by the voltage between two points.

## Review if needed {Kertaa}

- Charge and Coulomb's law: [*Electric charge and Coulomb's law*](fy6-10.html). The field and plates: [*Uniform electric field*](fy6-11.html).
- Potential, work and the electronvolt: [*Potential energy and potential in an electric field*](fy6-12.html). Capacitance and energy: [*The capacitor and its energy*](fy6-13.html).
- The diode, the LED and the solar cell: [*Semiconductors, the diode, the LED and the solar cell*](fy6-14.html).
- The fuse, earthing and the residual current device: [*Electrical safety at home and at work*](fy6-15.html). Charging and three-phase electricity: [*Applied chapter: the electric car and the home electrical system*](fy6-16.html).

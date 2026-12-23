# Equilibrium, circular motion and gravitation

> **Why** can a satellite dish be aimed once and left in place, although the television satellite orbits the Earth at a speed of about $3\,\text{km/s}$?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a winter dusk in the countryside. In the middle is a red wooden house with snow on its roof and light in its windows. On the gable wall of the house is a satellite dish aimed low into the sky on the left. A faint dashed line runs from the dish to a television satellite with two solar panels in the sky. The satellite is on a dashed arc that crosses the sky. There are stars in the sky, the edge of a forest in the background and snowbanks and spruces in front." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-ympyraliike-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

The problems of this lesson start in the same way as mechanics problems usually do: **choose the body, draw the free-body diagram and write Newton's second law**. The situation tells what the acceleration is. In equilibrium the body at rest neither starts to move nor starts to turn, so both the sum of the forces and the sum of the moments are zero. In uniform circular motion the acceleration points to the centre of the path, so the sum of the forces points there too. Only gravitation acts on a satellite, so the gravitational force is itself the net force.

```pysahdy
In which direction does the sum of the forces point in uniform circular motion, and why?
---
Towards the centre of the path, because the acceleration points there and the net force has the same direction as the acceleration.
```

<svg data-fig="kartta" viewBox="0 0 380 1958" role="img" aria-label="Recognition chart: how do I know which law to use? Draw the force diagram first and see which sign of the task fits. Under each sign is a situation picture. A rod or lever stays in place: the sum of the moments is zero too. The picture shows a plank resting on a support point, the weights G one and G two acting on the bodies and the distances from the support r one and r two marked. Circular path: normal acceleration is v squared divided by r. The picture shows a body going round a circular path, the velocity v tangent to the path and the normal acceleration a n pointing to the centre. Angular velocity given: the speed along the path is omega times r. The picture shows a body going round at angular velocity omega at distance r from the centre, with the velocity v tangent to the path. Which force bends the path: the sum of the forces is mass times normal acceleration. The picture shows a body going round on a string, with the tension T bending the path towards the centre. A curve on a level road: static friction does the bending, and the friction force is m v squared per r. The picture shows a car in a curve seen from above, with the friction force F pointing towards the centre of the curve. Two bodies attract each other: the law of gravitation, F g is gamma M m per r squared. The picture shows two bodies, masses M and m, at a distance r from each other, pulling each other. Acceleration of free fall asked: weight is gravitation, m g is gamma M m per r squared. The picture shows a body on the surface of a planet with the weight G pointing to the centre of the planet. A satellite orbits: gravitation bends the path, gamma M m per r squared equals m v squared per r. The picture shows a satellite orbiting a planet M on a circular path, the velocity v tangent to the path and gravitation pointing to the planet." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1831" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{free-body diagram first, then the sign}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a rod stays in place}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{moments too}$</div></foreignObject>
  <rect x="262" y="142" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="145" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <rect x="10" y="30" width="124" height="6" rx="1" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <path d="M62,36 L50,54 L74,54 Z" fill="#a97a35" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <circle cx="62" cy="33" r="3.5" fill="#1f2933"/>
  <rect x="27" y="18" width="22" height="12" rx="2" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <rect x="103" y="18" width="14" height="12" rx="2" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <line x1="38" y1="24" x2="38" y2="43" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M38,50 L34.5,42 L41.5,42 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="8" y="39.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#c92a2a">$\overline{G}_1$</div></foreignObject>
  <line x1="110" y1="24" x2="110" y2="30" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M110,37 L106.5,29 L113.5,29 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="107.5" y="38.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{G}_2$</div></foreignObject>
  <line x1="38" y1="57" x2="62" y2="57" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="38" y1="53" x2="38" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="53" x2="62" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="40.5" y="59.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#6b7480">$r_1$</div></foreignObject>
  <line x1="62" y1="57" x2="110" y2="57" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="53" x2="62" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="53" x2="110" y2="61" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="76.5" y="59.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#6b7480">$r_2$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{circular path}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{normal acceleration}$</div></foreignObject>
  <rect x="246" y="364" width="116" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="250" y="367" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$a_\text{n} = v^2/r$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <circle cx="58" cy="37" r="26" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <circle cx="58" cy="37" r="2" fill="#6b7480"/>
  <circle cx="78" cy="20.5" r="6" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="78" y1="20.5" x2="96.5" y2="42.5" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="97" y1="43.5" x2="88.5" y2="40" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="97" y1="43.5" x2="95.5" y2="34" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="105" y="37.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="78" y1="20.5" x2="63.5" y2="32.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="62.5" y1="33" x2="66" y2="24.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="62.5" y1="33" x2="71.5" y2="31.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="30" y="29" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#e8590c">$\overline{a}_\text{n}$</div></foreignObject>
  <line x1="58" y1="37" x2="78" y2="20.5" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <foreignObject x="45" y="44.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{angular velocity given}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{orbital speed}$</div></foreignObject>
  <rect x="262" y="586" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="589" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = \omega r$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <circle cx="54" cy="37" r="26" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <line x1="54" y1="37" x2="76.5" y2="24" stroke="#1f2933" stroke-width="1.8" stroke-linecap="butt"/>
  <circle cx="76.5" cy="24" r="5" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <circle cx="54" cy="37" r="2" fill="#1f2933"/>
  <path d="M66,37 A12,12 0 0 0 64.5,31" fill="none" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="76" y="32.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\omega$</div></foreignObject>
  <foreignObject x="55" y="8.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  <line x1="76.5" y1="24" x2="90" y2="47.5" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="90.5" y1="48" x2="82.5" y2="43.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="90.5" y1="48" x2="90.5" y2="39" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="94.5" y="46.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{which force bends the path?}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sum of forces}$</div></foreignObject>
  <rect x="238" y="808" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="811" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F = ma_\text{n}$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <circle cx="58" cy="37" r="26" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <line x1="58" y1="37" x2="32" y2="37" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <circle cx="58" cy="37" r="2" fill="#6b7480"/>
  <line x1="32" y1="37" x2="58" y2="37" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt"/>
  <circle cx="32" cy="37" r="6" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="38" y1="37" x2="47" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M54,37 L46,40.5 L46,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="38.5" y="42.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{T}$</div></foreignObject>
  <line x1="32" y1="31" x2="32" y2="14" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="32" y1="13" x2="36.5" y2="21" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="32" y1="13" x2="27.5" y2="21" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="40" y="8.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="103" y="30.5" width="30" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\Sigma\overline{F}$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a bend on a level road}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{static friction}$</div></foreignObject>
  <rect x="238" y="1030" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1033" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F = mv^2/r$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <path d="M46.00000000000001,-1.0333209967908061 A52,52 0 0 1 71.21000315663483,34.97029476131962" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <path d="M39.0,11.091034656191333 A38,38 0 0 1 57.42269461446391,37.40136924865665" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <rect x="48" y="12" width="18" height="12" rx="3" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="57" y1="18" x2="39" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M33,30 L38.5,23.5 L41.5,30 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="15" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="63" y1="12" x2="86" y2="20" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="87" y1="20" x2="78" y2="22" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="87" y1="20" x2="80.5" y2="13.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="93" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1327" x2="30" y2="1327" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{two bodies attract each other}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{law of gravitation}$</div></foreignObject>
  <rect x="44" y="1280" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1283" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{g} = \gamma Mm/r^2$</div></foreignObject>
  <rect x="40" y="1312" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1316) scale(1.6)">
  <circle cx="30" cy="37" r="16" fill="#cfe5f5" stroke="#1f2933" stroke-width="2"/>
  <circle cx="110" cy="37" r="8" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="26" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$M$</div></foreignObject>
  <foreignObject x="103" y="47.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="46" y1="37" x2="55" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,37 L54,40.5 L54,33.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="102" y1="37" x2="93" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M86,37 L94,33.5 L94,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="43" y="17.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{g}$</div></foreignObject>
  <line x1="30" y1="66" x2="110" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="30" y1="62" x2="30" y2="70" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="110" y1="62" x2="110" y2="70" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="63" y="59.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="1579" x2="30" y2="1579" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1460" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1470.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{free-fall acceleration asked}$</div></foreignObject>
  <line x1="40" y1="1500" x2="362" y2="1500" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1506" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{weight is gravitation}$</div></foreignObject>
  <rect x="44" y="1532" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1535" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$mg = \gamma Mm/r^2$</div></foreignObject>
  <rect x="40" y="1564" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1568) scale(1.6)">
  <circle cx="72" cy="52" r="20" fill="#cfe5f5" stroke="#1f2933" stroke-width="2"/>
  <rect x="63" y="20" width="18" height="12" rx="2" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="72" y1="26" x2="72" y2="39" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,46 L68.5,38 L75.5,38 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="80" y="33.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="68" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="72" y1="52" x2="92" y2="52" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <foreignObject x="80" y="54.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$r$</div></foreignObject>
  <foreignObject x="52" y="55.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$M$</div></foreignObject>
  </g>
  <line x1="14" y1="1831" x2="30" y2="1831" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1712" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1722.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a satellite orbits}$</div></foreignObject>
  <line x1="40" y1="1752" x2="362" y2="1752" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1758" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{gravity bends the path}$</div></foreignObject>
  <rect x="44" y="1784" width="200" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1787" width="192" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\gamma Mm/r^2 = mv^2/r$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <circle cx="72" cy="37" r="11" fill="#cfe5f5" stroke="#1f2933" stroke-width="2"/>
  <circle cx="72" cy="37" r="28" fill="none" stroke="#c9c2b2" stroke-width="1.8"/>
  <rect x="96" y="32" width="10" height="10" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <line x1="96" y1="37" x2="91" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M84,37 L92,33.5 L92,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="79" y="43.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{g}$</div></foreignObject>
  <line x1="101" y1="31" x2="101" y2="13" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="101" y1="12" x2="105.5" y2="20" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="101" y1="12" x2="96.5" y2="20" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="108" y="9.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="68" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$M$</div></foreignObject>
  </g>
</svg>

The opening question is solved in the same way. Only the gravitational force of the Earth acts on the satellite, and it gives the satellite its centripetal acceleration. The further away the satellite orbits, the longer its period. The geostationary orbit lies above the equator at exactly the distance at which the period is the same as the Earth's rotation period, $23\,\text{h}\;56\,\text{min}$. From the period the radius of the orbit comes out as $r \approx 42\,200\,\text{km}$, about $35\,800\,\text{km}$ above the Earth's surface, and the orbital speed as $v = \tfrac{2\pi r}{T} \approx 3.07\,\text{km/s}$. The satellite and the dish go round the Earth's axis in the same time and in the same direction, so as seen from the dish the satellite stays still.

<svg data-fig="geo" viewBox="0 0 600 600" role="img" aria-label="Diagram seen from the direction of the North Pole, radii to scale. In the middle is the Earth, round which the geostationary orbit runs as a dashed line. The radius r of the orbit is about 42 200 km, about 6.6 Earth radii. The Earth rotates and the satellite orbits in the same direction, anticlockwise, and each makes one revolution in the time T = 23 h 56 min. The blue velocity arrow of the satellite is along the tangent of the orbit, and the red arrow of the gravitational force points to the centre of the Earth. On the Earth&#x27;s surface, between the equator and the pole, is the position of the dish, from which a dashed line runs to the satellite. Six hours later the dish and the satellite have each turned a quarter of a revolution: the new line of sight, drawn faintly, is the same line turned." style="max-width:100%;font-size:26px">
  <image href="pics/fy9/fy9-ympyraliike-geo.webp" x="0" y="0" width="600" height="600" preserveAspectRatio="none"/>
  <foreignObject x="166.5" y="57.5" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="297.5" y="155" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="362" y="248.5" width="62" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{dish}$</div></foreignObject>
  <foreignObject x="78" y="262.5" width="103" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px;color:#6b7480">$\text{6 h later}$</div></foreignObject>
  <foreignObject x="416" y="414.5" width="103" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$r \approx 6.6\,R$</span></div></foreignObject>
  <foreignObject x="208" y="10.5" width="184" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$T = 23\,\text{h}\;56\,\text{min}$</div></foreignObject>
  <foreignObject x="147.5" y="564.5" width="305" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#6b7480">$\text{orbit radius } r \approx 42\,200\,\text{km}$</div></foreignObject>
  <foreignObject x="192" y="484" width="216" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$\text{seen from the North Pole}$</div></foreignObject>
</svg>

## Formula: Equilibrium, circular motion and gravitation

### Moment and equilibrium

```kaavat
moment of a force :: M = Fr
\Sigma\overline{F} = \overline{0}
\Sigma M = 0
```

where $M$ is the moment of the force ($\text{Nm}$), $F$ the size of the force ($\text{N}$) and $r$ the lever arm of the force ($\text{m}$), that is, the perpendicular distance of the axis of rotation from the line of action of the force. If the force makes the angle $\alpha$ with the line from the axis to the point of application and the point of application is at the distance $d$, the lever arm is $r = d\sin\alpha$. An anticlockwise moment is positive. For a body at rest the moment condition holds about any point, so it pays to choose the point of application of an unknown force as the pivot point. The weight acts at the centre of gravity.

<svg data-fig="tilanteet" viewBox="0 0 380 690" role="img" aria-label="Three free-body diagrams one below the other. At the top a uniform plank at rest on two supports, drawn as a rectangle: the weight G starts from the centre and points down, and the normal forces N 1 and N 2 point up from the lower surface. Support 2 is closer to the centre, and its normal force is twice as long as N 1; together they are as long as the weight. Conditions: the sum of the forces and the sum of the moments are zero. In the middle a car at the top of a hump, drawn as a rectangle: the weight G down and the normal force N up, shorter than the weight. Beside the car a blue velocity arrow forwards and an orange acceleration arrow down towards the centre of the curve. Condition: G minus N is m v squared divided by r. At the bottom a satellite drawn as a rectangle: the only force is the gravitational force F of the Earth, down towards the centre of the Earth. Beside it a velocity arrow forwards and an acceleration arrow down. Condition: the gravitational force is m v squared divided by r." style="max-width:100%;font-size:20px">
  <image href="pics/fy9/fy9-ympyraliike-tilanteet.webp" x="0" y="0" width="380" height="679.2" preserveAspectRatio="none"/>
  <foreignObject x="12" y="8" width="250" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{plank at rest: } \Sigma\overline{F} = \overline{0},\ \Sigma M = 0$</div></foreignObject>
  <foreignObject x="157.5" y="194" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="90.5" y="65" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}_{1}$</div></foreignObject>
  <foreignObject x="234.5" y="45" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}_{2}$</div></foreignObject>
  <foreignObject x="12" y="232" width="195" height="48" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{top of a hump: } G - N = m\dfrac{v^2}{r}$</div></foreignObject>
  <foreignObject x="291.5" y="330" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="269.5" y="398" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="115.5" y="430" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="161.5" y="304" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="12" y="466" width="174" height="48" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{satellite: } \gamma\dfrac{Mm}{r^2} = m\dfrac{v^2}{r}$</div></foreignObject>
  <foreignObject x="265.5" y="550" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="243.5" y="612" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="115.5" y="620" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="298" y="634" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$\text{Earth}$</div></foreignObject>
</svg>

### Uniform circular motion

```kaavat
orbital speed :: v = \omega r
centripetal acceleration :: a_\text{n} = \frac{v^2}{r} = \omega^2 r
```

where $v$ is the orbital speed ($\text{m/s}$), $r$ the radius of the path ($\text{m}$), $\omega = \tfrac{2\pi}{T} = 2\pi f$ the angular velocity ($\text{rad/s}$), $T$ the period ($\text{s}$) and $f = \tfrac{1}{T}$ the rotation frequency ($\tfrac{1}{\text{s}}$), so $v = \tfrac{2\pi r}{T} = 2\pi r f$, and $a_\text{n}$ the centripetal acceleration ($\text{m/s}^2$). In uniform circular motion the speed is constant. The velocity is along the tangent of the path, and the centripetal acceleration points to the centre of the path.

```pysahdy
In which direction does the velocity point in uniform circular motion, and in which direction does the normal acceleration point?
---
The velocity is along the tangent of the path and the normal acceleration points towards the centre of the path.
```

By Newton's second law the net force $\Sigma F$ ($\text{N}$) on the body gives it the centripetal acceleration, so the net force points to the centre. The centripetal acceleration $a_\text{n} = \tfrac{v^2}{r}$ holds at every instant, also when the speed changes, for example in a vertical circle without friction or drive. At the highest and the lowest point of the path there is no force along the tangent, so there the net force points entirely to the centre. In the equation of motion the forces pointing to the centre are positive, and perpendicular to the plane of the path the sum of the forces is zero.

```johda
A body of mass $m$ is in uniform circular motion at the speed $v$ on a path of radius $r$. Derive the net force $\Sigma F$ on the body from Newton's second law and the centripetal acceleration.
---
Newton's second law $\Sigma\overline{F} = m\overline{a}$ also holds in circular motion. In uniform circular motion the acceleration is the centripetal acceleration $a_\text{n} = \tfrac{v^2}{r}$, which points to the centre of the path. So the net force points to the centre, and its magnitude is

$$\Sigma F = ma_\text{n} = m\frac{v^2}{r}$$
```

<svg data-fig="kaarre" viewBox="0 0 380 280" role="img" aria-label="Free-body diagram, no numerical values: a car in a curve of a horizontal road seen from behind, as a rectangle. The centre of the curve is to the left. The weight G starts from the centre point and points down, and the normal force N, equally long, starts from the road surface and points up. The road surface is a dashed line. The friction force F mu starts from the lower left corner of the car and points to the left along the road, towards the centre of the curve. Beside the car an orange acceleration arrow points to the left towards the centre. The velocity points away from the viewer, drawn as a circle with a cross inside." style="max-width:100%;font-size:20px">
  <line x1="16" y1="206" x2="364" y2="206" stroke="#6b7480" stroke-width="2" stroke-linecap="butt" stroke-dasharray="8 6"/>
  <foreignObject x="12" y="23" width="167" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px;color:#6b7480">$\leftarrow \text{centre of the curve}$</div></foreignObject>
  <line x1="119" y1="142" x2="51" y2="142" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,135.5 L49,142 L62,148.5" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="32.5" y="108" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <rect x="135" y="130" width="130" height="76" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="200" y1="168" x2="200" y2="231" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M200,248 L192,230 L208,230 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="165.5" y="240" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="232" y1="206" x2="232" y2="143" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M232,126 L240,144 L224,144 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="237.5" y="100" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="135" y1="206" x2="94" y2="206" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M77,206 L95,198 L95,214 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="55.5" y="218" width="39" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <circle cx="305" cy="148" r="13" fill="#ffffff" stroke="#1971c2" stroke-width="2.5"/>
  <line x1="296" y1="139" x2="314" y2="157" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <line x1="296" y1="157" x2="314" y2="139" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="327" y="136" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#1971c2">$\overline{v}$</div></foreignObject>
</svg>

```johda
A car of mass $m$ drives at the speed $v$ in a curve of a horizontal road with radius $r$. The friction of the road gives the car its centripetal force. Derive how large a friction force is needed and the greatest speed at which the car still stays on the road when the coefficient of static friction is $\mu_0$.
---
In the curve the forces on the car are the weight $G = mg$, the normal force $N$ of the road and the friction force $F_\mu$ of the road (figure). There is no vertical acceleration, so $N = mg$. The only horizontal force is friction, so it is the net force. In uniform circular motion the net force is $\Sigma F = m\tfrac{v^2}{r}$, so

$$F_\mu = m\frac{v^2}{r}$$

The tyres do not slide sideways, so the friction is static friction. It is at most $\mu_0 N = \mu_0 mg$. The car stays on the road when

$$m\frac{v^2}{r} \le \mu_0 mg \quad\Rightarrow\quad v \le \sqrt{\mu_0 g r}$$

The mass cancels, so the greatest speed does not depend on the mass of the car.
```

### Gravitation and satellites

```kaavat
Newton's law of gravitation :: F_\text{g} = \gamma\frac{m_1 m_2}{r^2}
```

where $$
\gamma = 6.674 \cdot 10^{-11}\,\tfrac{\text{N}\cdot\text{m}^2}{\text{kg}^2}
$$ is the gravitational constant, $F_\text{g}$ the magnitude of the gravitational force ($\text{N}$), $m_1$ and $m_2$ the masses of the bodies ($\text{kg}$) and $r$ the distance between the centres ($\text{m}$). The law holds for point-like and spherically symmetric bodies. The gravitational field strength $g$ ($\text{m/s}^2$) of a central body of mass $M$ ($\text{kg}$) is the gravitational force per unit mass of a body; at the Earth's surface it is the acceleration due to gravity.

```pysahdy
How does the magnitude of the gravitational force change when the distance $r$ between the centres of the bodies doubles?
---
It becomes one quarter, because $F_\text{g}$ is proportional to $\tfrac{1}{r^2}$.
```

```johda
A body of mass $m$ is at the distance $r$ from the centre of a central body of mass $M$. Derive the gravitational field strength $g$, that is the acceleration due to gravity, at this distance.
---
By Newton's law of gravitation the gravitational force on the body is

$$F_\text{g} = \gamma\frac{Mm}{r^2}$$

This force is the weight $G = mg$ of the body when the rotation of the central body is ignored. Set the forces equal:

$$mg = \gamma\frac{Mm}{r^2}$$

The mass $m$ of the body cancels:

$$g = \gamma\frac{M}{r^2}$$

The field strength does not depend on the mass of the body, so all bodies fall with the same acceleration. Air resistance is neglected. At the Earth's surface $r = R$, and further away $g$ decreases with the square of the distance.
```

A satellite orbits a central body on a circular orbit of radius $r$ at the orbital speed $v$ ($\text{m/s}$). The only force on it is the gravitational force, which gives it the centripetal acceleration. For an Earth satellite $r = R + h$, where $R = 6371\,\text{km}$ and $h$ is the height above the surface, and the period is $T = \tfrac{2\pi r}{v}$.

```johda
A satellite of mass $m$ orbits a central body of mass $M$ on a circular orbit of radius $r$. Derive the orbital speed $v$ of the satellite.
---
The only force on the satellite is the gravitational force, so it is the net force and points to the centre of the orbit. By Newton's second law it gives the satellite the centripetal acceleration $a_\text{n} = \tfrac{v^2}{r}$. Writing the gravitational force by Newton's law of gravitation gives

$$\gamma\frac{Mm}{r^2} = m\frac{v^2}{r}$$

The mass $m$ of the satellite cancels. Multiply the equation by the radius $r$:

$$v^2 = \frac{\gamma M}{r}$$

The orbital speed is positive, so

$$v = \sqrt{\frac{\gamma M}{r}}$$

The orbital speed does not depend on the mass of the satellite, and the further out the orbit, the smaller it is. The result holds when the central body is much more massive than the satellite, so that the central body stays in place.
```

## Common mistakes {Virheet}

- **The distance in place of the lever arm.** The moment of a slanting force is $Fd\sin\alpha$, not $Fd$.
- **The support further away carries more.** It is the other way round: the support closer to the centre of gravity carries more.
- **A centrifugal force in the free-body diagram.** There is no outward force. The centripetal force is the sum of the real forces, and it is not drawn as an arrow of its own.
- **Diameter and revolutions per minute.** The radius is substituted into the formula, and $\tfrac{1}{\text{min}}$ is converted: $1\,\text{min} = 60\,\text{s}$.
- **The height in place of the radius.** The radius of the orbit is measured from the centre of the Earth: $r = R + h$.
- **Weightlessness is the absence of gravity.** On a space station gravitation acts, but the station and the astronaut fall freely together, so the normal force is zero.

## Review if needed {Kertaa}

- The lever arm and the direction of turning: [*Moment: the turning effect of a force*](fy5-1.html). The equilibrium conditions and the centre of gravity: [*Equilibrium of a body: forces and moments*](fy5-2.html).
- The period and the orbital speed: [*Moving in a circle: period and speed*](fy5-3.html). Centripetal acceleration and the equation of motion: [*Centripetal acceleration and the equation of motion in a circle*](fy5-4.html).
- The law of gravitation and the field strength: [*The gravitational force between bodies*](fy5-5.html). Orbital speed, period and weightlessness: [*Satellites and planets in circular orbits*](fy5-6.html).

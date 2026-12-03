# Newton's laws and the free-body diagram

> **Why** can a car set a trailer moving, even though the trailer pulls the car backwards with a force as large as the force with which the car pulls the trailer forwards?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: an autumn afternoon by a lake. On the road in the foreground a red car pulls a small trailer loaded with firewood. The car and the trailer are joined by a drawbar. Behind the road there is a lake with forest on the far shore, and birches and spruces grow along the road." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-voimat-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

Every task in this lesson is solved in the same way: **first the free-body diagram, then the equation of motion**. Choose the object, list its interactions and draw one force for each. In the free-body diagram the object is a rectangle, and each force starts from its point of application. Then choose the axes and write Newton's second law along each axis. In the exam, points for the free-body diagram are lost for a missing force, an extra force or a force drawn in the wrong direction.

<svg data-fig="kartta" viewBox="0 0 380 2134" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the force diagram and see which sign of the task fits. Beside each sign is a small situation picture. Constant velocity or at rest: the acceleration is zero, so the sum of the forces is zero. The picture shows a box moving to the right at a steady velocity; its weight and the normal force are equally long. Starts from rest or speeds up: the sum of the forces is mass times acceleration. The picture shows a box pulled to the right by a force greater than the friction, with the acceleration pointing right. A rod or lever stays in place: the sum of the moments is zero too. The picture shows a plank resting on a triangular support point; a heavy body is on the left close to the support and a light body on the right far from it, the weights G one and G two drawn as arrows and the distances from the support r one and r two marked. Two bodies on a rope: a separate equation of motion for each body. The picture shows the masses m one and m two joined by a rope, the rope forces T one and T two along the rope, the right-hand body pulled with a force F and the acceleration pointing right. Frictionless surface: no friction force. The picture shows a box sliding to the right on ice, with only the weight and the normal force acting. Slides on a rough surface: sliding friction is the coefficient of friction times the normal force. The picture shows a box sliding to the right on a rough surface, with the sliding friction pointing left. Stays in place although pulled: static friction, at most the size of the maximum static friction. The picture shows a box pulled to the right by a force F with an equally large static friction to the left. Is just about to slide: the fully developed static friction, the maximum static friction, is the coefficient of static friction times the normal force. The picture shows the pulling force and the maximum static friction at their greatest and equal in size. Falls, air resistance, velocity levels off: the forces are in balance and the air resistance equals the weight. The picture shows a falling body with the weight down and an equally large air resistance up, the velocity pointing down." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2022" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{free-body diagram first, then the sign}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{constant velocity or at rest}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0$</div></foreignObject>
  <rect x="238" y="142" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="145" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="34" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="48" y1="36" x2="48" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M48,62 L44.5,54 L51.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="54" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="58" y1="46" x2="58" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,20 L61.5,28 L54.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="64" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="70" y1="36" x2="105" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="36" x2="98" y2="40.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="36" x2="98" y2="31.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{starts from rest or speeds up}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0$</div></foreignObject>
  <rect x="238" y="364" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="367" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="48" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="62" y1="36" x2="62" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,62 L58.5,54 L65.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="68" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="72" y1="46" x2="72" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,20 L75.5,28 L68.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="78" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="77" y1="36" x2="112" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M119,36 L111,39.5 L111,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="124" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="47" y1="46" x2="32" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M25,46 L33,42.5 L33,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="23.5" y="51.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="8" y1="8" x2="39" y2="8" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="40" y1="8" x2="32" y2="12.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="40" y1="8" x2="32" y2="3.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="46" y="1.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\overline{a}$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a rod or lever stays at rest}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{moments too}$</div></foreignObject>
  <rect x="238" y="586" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="589" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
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
  <line x1="14" y1="868" x2="30" y2="868" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{two bodies on a rope}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{an equation each}$</div></foreignObject>
  <rect x="238" y="808" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="811" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <rect x="40" y="838" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,842) scale(1.6)">
  <line x1="8" y1="48" x2="136" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="14" y="30" width="24" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <rect x="80" y="26" width="32" height="22" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="15" y="32.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_1$</div></foreignObject>
  <foreignObject x="85" y="30.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_2$</div></foreignObject>
  <line x1="38" y1="38" x2="80" y2="38" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="38" y1="38" x2="51" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,38 L50,41.5 L50,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="80" y1="38" x2="67" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M60,38 L68,34.5 L68,41.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="33.5" y="12.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="59.5" y="12.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{T}_2$</div></foreignObject>
  <line x1="112" y1="38" x2="129" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M136,38 L128,41.5 L128,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="114.5" y="17.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="30" y1="4" x2="65" y2="4" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="66" y1="4" x2="58" y2="8.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="66" y1="4" x2="58" y2="-0.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="72" y="-2.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\overline{a}$</div></foreignObject>
  </g>
  <line x1="14" y1="1090" x2="30" y2="1090" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="986" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="996.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{frictionless surface}$</div></foreignObject>
  <line x1="40" y1="1026" x2="362" y2="1026" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1032" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{no friction force}$</div></foreignObject>
  <rect x="238" y="1030" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1033" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <rect x="40" y="1060" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1064) scale(1.6)">
  <rect x="8" y="46" width="128" height="8" rx="3" fill="#dbeaf5"/>
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="30" y1="50" x2="42" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="50" x2="82" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <line x1="108" y1="50" x2="120" y2="50" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>
  <rect x="34" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="48" y1="36" x2="48" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M48,62 L44.5,54 L51.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="54" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="58" y1="46" x2="58" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M58,20 L61.5,28 L54.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="64" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="70" y1="36" x2="105" y2="36" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="106" y1="36" x2="98" y2="40.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="106" y1="36" x2="98" y2="31.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="112" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1312" x2="30" y2="1312" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1208" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1218.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{slides on a rough surface}$</div></foreignObject>
  <line x1="40" y1="1248" x2="362" y2="1248" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1254" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sliding friction}$</div></foreignObject>
  <rect x="238" y="1252" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1255" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <rect x="40" y="1282" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1286) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="47" x2="7" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="47" x2="16" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="47" x2="25" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="47" x2="34" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="47" x2="43" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="47" x2="52" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="47" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="47" x2="70" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="47" x2="79" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="47" x2="88" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="47" x2="97" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="47" x2="106" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="47" x2="115" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="47" x2="124" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="64" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="78" y1="36" x2="78" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M78,62 L74.5,54 L81.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="84" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="88" y1="46" x2="88" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M88,20 L91.5,28 L84.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="94" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="63" y1="46" x2="43" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M36,46 L44,42.5 L44,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="27.5" y="26.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="14" y1="10" x2="47" y2="10" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="48" y1="10" x2="40" y2="14.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="48" y1="10" x2="40" y2="5.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="54" y="3.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="1534" x2="30" y2="1534" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1430" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1440.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{stays put although pulled}$</div></foreignObject>
  <line x1="40" y1="1470" x2="362" y2="1470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1476" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{static friction}$</div></foreignObject>
  <rect x="238" y="1474" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1477" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <rect x="40" y="1504" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1508) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="47" x2="7" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="47" x2="16" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="47" x2="25" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="47" x2="34" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="47" x2="43" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="47" x2="52" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="47" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="47" x2="70" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="47" x2="79" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="47" x2="88" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="47" x2="97" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="47" x2="106" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="47" x2="115" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="47" x2="124" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="56" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="70" y1="36" x2="70" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M70,62 L66.5,54 L73.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="76" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="46" x2="80" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,20 L83.5,28 L76.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="85" y1="36" x2="108" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M115,36 L107,39.5 L107,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="121" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="55" y1="46" x2="32" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M25,46 L33,42.5 L33,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="25.5" y="26.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <line x1="14" y1="1778" x2="30" y2="1778" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1652" width="342" height="252" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1662.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{is just about to slide}$</div></foreignObject>
  <line x1="40" y1="1692" x2="362" y2="1692" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1698" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{fully developed}$</div></foreignObject>
  <foreignObject x="44" y="1720" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{static friction}$</div></foreignObject>
  <foreignObject x="44" y="1742" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{or limiting friction}$</div></foreignObject>
  <rect x="238" y="1696" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1699" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <rect x="40" y="1770" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1774) scale(1.6)">
  <line x1="8" y1="46" x2="136" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="47" x2="7" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="47" x2="16" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="47" x2="25" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="47" x2="34" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="47" x2="43" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="47" x2="52" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="47" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="47" x2="70" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="47" x2="79" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="47" x2="88" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="47" x2="97" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="47" x2="106" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="47" x2="115" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="47" x2="124" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="56" y="26" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="70" y1="36" x2="70" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M70,62 L66.5,54 L73.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="76" y="54.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="46" x2="80" y2="27" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,20 L83.5,28 L76.5,28 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <line x1="85" y1="36" x2="116" y2="36" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M123,36 L115,39.5 L115,32.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="129" y="29.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="55" y1="46" x2="24" y2="46" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M17,46 L25,42.5 L25,49.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="18.5" y="26.5" width="31" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <line x1="14" y1="2022" x2="30" y2="2022" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1918" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1928.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{falling, air resistance, speed levels off}$</div></foreignObject>
  <line x1="40" y1="1958" x2="362" y2="1958" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1964" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{forces balance}$</div></foreignObject>
  <rect x="238" y="1962" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1965" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <rect x="40" y="1992" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1996) scale(1.6)">
  <rect x="59" y="26" width="26" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="72" y1="36" x2="72" y2="55" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,62 L68.5,54 L75.5,54 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="78" y="55.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="80" y1="26" x2="80" y2="9" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,2 L83.5,10 L76.5,10 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="86" y="1.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\text{v}}$</div></foreignObject>
  <line x1="112" y1="14" x2="112" y2="49" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="112" y1="50" x2="107.5" y2="42" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="112" y1="50" x2="116.5" y2="42" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="118" y="43.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
</svg>

The opening question is settled by the choice of object. The car and the trailer act on each other with equal forces, but the forces act on **different objects**, so they do not cancel each other. The motion of the trailer is decided only by the forces acting on the trailer: while accelerating, the drawbar pulls it forwards more than the rolling resistance holds it back.

```pysahdy
The car pulls the trailer forward and the trailer pulls the car backward with equal forces. Why do these forces not cancel each other?
---
They act on different objects. Only the forces acting on the trailer decide the motion of the trailer.
```

## Formula: Newton's laws and forces

### Newton's laws

```kaavat
\Sigma\overline{F} = \overline{0} \ \Leftrightarrow\ \overline{v} = \text{constant}
Newton's second law (fundamental law of dynamics) :: \Sigma\overline{F} = m\overline{a}
\overline{F}_{AB} = -\overline{F}_{BA}
```

where $\Sigma\overline{F}$ is the sum of the forces acting on the object ($\text{N}$), $m$ the mass ($\text{kg}$), $\overline{a}$ the acceleration ($\text{m/s}^2$) and $\overline{F}_{AB}$ the force with which A acts on B. In a calculation the second law is written in components, $\Sigma F_x = ma_x$ and $\Sigma F_y = ma_y$, and the components of an oblique force are $F\cos\alpha$ and $F\sin\alpha$. The net force points in the direction of the acceleration, not always in the direction of the velocity.

```pysahdy
An object brakes on a straight road. In which direction does the sum of the forces acting on it point?
---
In the direction of the acceleration, which here is against the motion. The net force does not always point in the direction of the velocity.
```

### Weight, friction and the slope

```kaavat
weight of a body at the Earth's surface :: \overline{G} = m\overline{g}
sliding friction :: F_\mu = \mu N
limiting static friction :: F_{\mu_0} = \mu_0 N
```

where $\overline{g}$ is the acceleration due to gravity, $g = 9.81\,\text{m/s}^2$, so the magnitude of the weight is $G = mg$, $N$ is the normal force ($\text{N}$), $\mu$ the coefficient of sliding friction and $\mu_0$ the coefficient of static friction. Static friction is only as large as the situation requires, at most the limiting friction $F_{\mu_0}$, and it opposes the sliding of the surfaces relative to each other, not always the motion. The formulas are experimental models for dry surfaces. In free-body diagrams $\overline{F}_\mu$ stands for either kind of friction, static or sliding.

On a slope with the angle of inclination $\alpha$, the components of the weight are $G_x = mg\sin\alpha$ down the slope and $G_y = mg\cos\alpha$ towards the slope. When only the weight and the normal force act perpendicular to the surface, $N = mg\cos\alpha$. The components are not new forces: they are drawn with dashed lines and replace the weight in the calculation.

<svg data-fig="kalteva" viewBox="0 0 600 380" role="img" aria-label="Two pictures. On the left the situation: a plastic sledge slides down a snowy slope to the left. The slope rises to the right at the angle alpha to the horizontal. Above the sledge a blue velocity arrow and an orange acceleration arrow point down the slope. On the right the free-body diagram of the sledge, the sledge as a rectangle tilted parallel to the slope: the weight G straight down from the centre, the normal force N from the bottom surface perpendicular to the slope and outwards, and sliding friction F mu from the upper corner of the bottom surface up the slope. The components of the weight are drawn with dashed lines from the centre: G x down the slope and G y perpendicular to the slope, towards it. The component G y is as long as the normal force, and G x is clearly longer than the friction, so the sum of the forces points down the slope. The lengths of the arrows are to scale." style="max-width:100%;font-size:28px">
  <image href="pics/fy9/fy9-voimat-kalteva.webp" x="0" y="0" width="600" height="387.5" preserveAspectRatio="none"/>
  <foreignObject x="38.5" y="5" width="183" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{the situation}$</div></foreignObject>
  <foreignObject x="153.5" y="174.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="135" y="134.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="92.5" y="285" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\alpha$</div></foreignObject>
  <foreignObject x="329.5" y="5" width="241" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#6b7480">$\text{free-body diagram}$</div></foreignObject>
  <foreignObject x="409.5" y="326" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="388.5" y="45.5" width="37" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{N}$</div></foreignObject>
  <foreignObject x="509.5" y="142" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <foreignObject x="338.5" y="189" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{G}_{x}$</div></foreignObject>
  <foreignObject x="501.5" y="284" width="52" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#c92a2a">$\overline{G}_{y}$</div></foreignObject>
  <foreignObject x="450.5" y="223" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\alpha$</div></foreignObject>
</svg>

```pysahdy
An object slides on a slope with the angle of inclination $\alpha$, and only the weight and the normal force act perpendicular to the surface. What is the magnitude of the normal force?
---
$N = mg\cos\alpha$, because the normal force cancels the component $G_y$ of the weight perpendicular to the surface. It is smaller than $mg$.
```

### Connected bodies and air resistance

For connected bodies, each body gets its own free-body diagram and its own equation of motion. A light, inextensible string and a light, frictionless pulley give the bodies accelerations of the same magnitude and tension forces of the same magnitude. Air resistance $\overline{F}_\text{v}$ points against the velocity and grows as the speed grows. At terminal velocity the acceleration is zero, so $F_\text{v} = G$.

## Common mistakes {Virheet}

- **A force in the direction of motion.** Nothing pushes a sliding object forwards. Every force has a cause, another object.
- **Force and counterforce in the same diagram.** They act on different objects and do not cancel each other.
- **$N = mg$ always.** On a slope, with an oblique pull and in an accelerating lift, the normal force is different from the weight.
- **$F_\mu = \mu_0 N$ at rest.** At rest friction is only as large as the situation requires; $\mu_0 N$ is its upper limit.
- **Connected bodies: $T = m_2 g$.** When the hanging body accelerates downwards, the tension in the string is smaller than its weight.
- **Components in addition to the forces.** If both the weight and its components are in the calculation, the weight is counted twice.

## Review if needed {Kertaa}

- The first and third laws: [*Interaction and force: Newton's first and third laws*](fy4-3.html). The second law: [*Newton's second law*](fy4-4.html).
- The eight steps of a free-body diagram and components: [*Free-body diagrams and the combined effect of forces*](fy4-5.html).
- Weight, static and sliding friction and the slope: [*Weight, friction and the inclined plane*](fy4-6.html).
- String and pulley: [*Equation of motion for connected bodies*](fy4-13.html). Terminal velocity: [*Air resistance and falling through air*](fy4-14.html).

# Newton's laws and the free-body diagram

> **Why** can a car set a trailer moving, even though the trailer pulls the car backwards with a force as large as the force with which the car pulls the trailer forwards?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: an autumn afternoon by a lake. On the road in the foreground a red car pulls a small trailer loaded with firewood. The car and the trailer are joined by a drawbar. Behind the road there is a lake with forest on the far shore, and birches and spruces grow along the road." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-voimat-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

Every task in this lesson is solved in the same way: **first the free-body diagram, then the equation of motion**. Choose the object, list its interactions and draw one force for each. In the free-body diagram the object is a rectangle, and each force starts from its point of application. Then choose the axes and write Newton's second law along each axis. In the exam, points for the free-body diagram are lost for a missing force, an extra force or a force drawn in the wrong direction.

<svg data-fig="kartta" viewBox="0 0 344 756" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the force diagram and see which sign of the task fits. Beside each sign is a small situation picture. Constant velocity or at rest: the acceleration is zero, so the sum of the forces is zero. The picture shows a box moving to the right at a steady velocity; its weight and the normal force are equally long. Starts from rest or speeds up: the sum of the forces is mass times acceleration. The picture shows a box pulled to the right by a force greater than the friction, with the acceleration pointing right. A rod or lever stays in place: the sum of the moments is zero too. The picture shows a plank resting on a triangular support point; a heavy body is on the left close to the support and a light body on the right far from it, the weights G one and G two drawn as arrows and the distances from the support r one and r two marked. Two bodies on a rope: a separate equation of motion for each body. The picture shows the masses m one and m two joined by a rope, the rope forces T one and T two along the rope, the right-hand body pulled with a force F and the acceleration pointing right. Frictionless surface: no friction force. The picture shows a box sliding to the right on ice, with only the weight and the normal force acting. Slides on a rough surface: sliding friction is the coefficient of friction times the normal force. The picture shows a box sliding to the right on a rough surface, with the sliding friction pointing left. Stays in place although pulled: static friction, at most the size of the maximum static friction. The picture shows a box pulled to the right by a force F with an equally large static friction to the left. Is just about to slide: the fully developed static friction, the maximum static friction, is the coefficient of static friction times the normal force. The picture shows the pulling force and the maximum static friction at their greatest and equal in size. Falls, air resistance, velocity levels off: the forces are in balance and the air resistance equals the weight. The picture shows a falling body with the weight down and an equally large air resistance up, the velocity pointing down." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{free-body diagram first, then the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="12" y="5.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{constant velocity or at rest}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0\;\;$</div></foreignObject>
  <rect x="162" y="87" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="90" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="23" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,36 L62,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,33.4 L62,36 L57.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M23,40 L9,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M13.8,42.6 L9,40 L13.8,37.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3" y="49.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M10,12 L34,12" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.2,9.4 L34,12 L29.2,14.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{starts from rest or speeds up}$</div></foreignObject>
  <foreignObject x="78" y="161" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0\;\;$</div></foreignObject>
  <rect x="162" y="159" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="162" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,200)">
  <rect x="4" y="32" width="56" height="5" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,37 L24,48 L40,48 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="8" y="23" width="16" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="48" y="26" width="8" height="6" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,27 L16,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M18.6,41.2 L16,46 L13.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="7" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_1$</div></foreignObject>
  <path d="M52,29 L52,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.6,35.2 L52,40 L49.4,35.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="10.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_2$</div></foreignObject>
  <path d="M16,32 V58 M13,32 h6 M13,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,52 V58 M29,52 h6 M29,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="18" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_1$</div></foreignObject>
  <foreignObject x="36" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="208" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a rod or lever stays at rest}$</div></foreignObject>
  <foreignObject x="78" y="233" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{moments too}$</div></foreignObject>
  <rect x="210" y="231" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="234" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,267.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,278)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="34" width="14" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="36" y="30" width="16" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="3" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="37" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M17,43 H36" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17,43 L27,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,40.4 L27,43 L22.2,45.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,43 L26,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.8,45.6 L26,43 L30.8,40.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="24.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="26" y="12.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_2$</div></foreignObject>
  <path d="M52,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M16,8 L40,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,5.4 L40,8 L35.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="272" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two bodies on a rope}$</div></foreignObject>
  <foreignObject x="78" y="297" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{an equation each}$</div></foreignObject>
  <rect x="78" y="322" width="112" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="325" width="104" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <path d="M4,351.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,356)">
  <rect x="4" y="44" width="56" height="6" rx="2" fill="#dfe6d5"/>
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,47 h8 M30,47 h8 M46,47 h8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="6.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="364" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frictionless surface}$</div></foreignObject>
  <foreignObject x="78" y="389" width="172" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{no friction force}$</div></foreignObject>
  <rect x="258" y="387" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="262" y="390" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <path d="M4,423.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,434)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="27" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,42 L8,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M12.8,44.6 L8,42 L12.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="24.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M46,8 L62,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,5.4 L62,8 L57.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="428" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{slides on a rough surface}$</div></foreignObject>
  <foreignObject x="78" y="453" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sliding friction}$</div></foreignObject>
  <rect x="78" y="478" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="481" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <path d="M4,507.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,518)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L57,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.2,33.4 L57,36 L52.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L7,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.8,44.6 L7,42 L11.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="512" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{stays put although pulled}$</div></foreignObject>
  <foreignObject x="78" y="537" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{static friction}$</div></foreignObject>
  <rect x="78" y="562" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="565" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <path d="M4,591.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,602)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L60,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,33.4 L60,36 L55.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L4,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M8.8,44.6 L4,42 L8.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="596" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{is just about to slide}$</div></foreignObject>
  <foreignObject x="78" y="621" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{limiting friction}$</div></foreignObject>
  <rect x="78" y="646" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="649" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <path d="M4,675.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,683)">
  <rect x="17" y="24" width="20" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,40 L22,62" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M24.6,57.2 L22,62 L19.4,57.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,24 L32,3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.4,7.8 L32,3 L34.6,7.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="3.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\text{v}}$</div></foreignObject>
  <path d="M55,14 L55,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.6,41.2 L55,46 L52.4,41.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="680" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{falling, air resistance,}$</div></foreignObject>
  <foreignObject x="78" y="702" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{speed levels off}$</div></foreignObject>
  <foreignObject x="78" y="727" width="153" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{forces balance}$</div></foreignObject>
  <rect x="239" y="725" width="88" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="243" y="728" width="80" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <path d="M4,753.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 434" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the force diagram and see which sign of the task fits. Beside each sign is a small situation picture. Constant velocity or at rest: the acceleration is zero, so the sum of the forces is zero. The picture shows a box moving to the right at a steady velocity; its weight and the normal force are equally long. Starts from rest or speeds up: the sum of the forces is mass times acceleration. The picture shows a box pulled to the right by a force greater than the friction, with the acceleration pointing right. A rod or lever stays in place: the sum of the moments is zero too. The picture shows a plank resting on a triangular support point; a heavy body is on the left close to the support and a light body on the right far from it, the weights G one and G two drawn as arrows and the distances from the support r one and r two marked. Two bodies on a rope: a separate equation of motion for each body. The picture shows the masses m one and m two joined by a rope, the rope forces T one and T two along the rope, the right-hand body pulled with a force F and the acceleration pointing right. Frictionless surface: no friction force. The picture shows a box sliding to the right on ice, with only the weight and the normal force acting. Slides on a rough surface: sliding friction is the coefficient of friction times the normal force. The picture shows a box sliding to the right on a rough surface, with the sliding friction pointing left. Stays in place although pulled: static friction, at most the size of the maximum static friction. The picture shows a box pulled to the right by a force F with an equally large static friction to the left. Is just about to slide: the fully developed static friction, the maximum static friction, is the coefficient of static friction times the normal force. The picture shows the pulling force and the maximum static friction at their greatest and equal in size. Falls, air resistance, velocity levels off: the forces are in balance and the air resistance equals the weight. The picture shows a falling body with the weight down and an equally large air resistance up, the velocity pointing down." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{free-body diagram first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="12" y="5.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{constant velocity or at rest}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0\;\;$</div></foreignObject>
  <rect x="162" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="23" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,36 L62,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,33.4 L62,36 L57.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M23,40 L9,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M13.8,42.6 L9,40 L13.8,37.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3" y="49.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M10,12 L34,12" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.2,9.4 L34,12 L29.2,14.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{starts from rest or speeds up}$</div></foreignObject>
  <foreignObject x="436" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0\;\;$</div></foreignObject>
  <rect x="520" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <rect x="4" y="32" width="56" height="5" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,37 L24,48 L40,48 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="8" y="23" width="16" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="48" y="26" width="8" height="6" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,27 L16,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M18.6,41.2 L16,46 L13.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="7" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_1$</div></foreignObject>
  <path d="M52,29 L52,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.6,35.2 L52,40 L49.4,35.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="10.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_2$</div></foreignObject>
  <path d="M16,32 V58 M13,32 h6 M13,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,52 V58 M29,52 h6 M29,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="18" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_1$</div></foreignObject>
  <foreignObject x="36" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a rod or lever stays at rest}$</div></foreignObject>
  <foreignObject x="78" y="145" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{moments too}$</div></foreignObject>
  <rect x="210" y="143" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="146" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="34" width="14" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="36" y="30" width="16" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="3" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="37" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M17,43 H36" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17,43 L27,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,40.4 L27,43 L22.2,45.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,43 L26,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.8,45.6 L26,43 L30.8,40.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="24.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="26" y="12.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_2$</div></foreignObject>
  <path d="M52,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M16,8 L40,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,5.4 L40,8 L35.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two bodies on a rope}$</div></foreignObject>
  <foreignObject x="436" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{an equation each}$</div></foreignObject>
  <rect x="436" y="156" width="112" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="159" width="104" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <rect x="4" y="44" width="56" height="6" rx="2" fill="#dfe6d5"/>
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,47 h8 M30,47 h8 M46,47 h8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="6.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="204" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frictionless surface}$</div></foreignObject>
  <foreignObject x="78" y="229" width="172" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{no friction force}$</div></foreignObject>
  <rect x="258" y="227" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="262" y="230" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="27" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,42 L8,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M12.8,44.6 L8,42 L12.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="24.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M46,8 L62,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,5.4 L62,8 L57.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{slides on a rough surface}$</div></foreignObject>
  <foreignObject x="436" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sliding friction}$</div></foreignObject>
  <rect x="436" y="240" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="243" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,280)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L57,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.2,33.4 L57,36 L52.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L7,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.8,44.6 L7,42 L11.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="274" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{stays put although pulled}$</div></foreignObject>
  <foreignObject x="78" y="299" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{static friction}$</div></foreignObject>
  <rect x="78" y="324" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="327" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <path d="M4,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,280)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L60,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,33.4 L60,36 L55.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L4,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M8.8,44.6 L4,42 L8.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="274" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{is just about to slide}$</div></foreignObject>
  <foreignObject x="436" y="299" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{limiting friction}$</div></foreignObject>
  <rect x="436" y="324" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="327" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <path d="M362,353.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,361)">
  <rect x="17" y="24" width="20" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,40 L22,62" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M24.6,57.2 L22,62 L19.4,57.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,24 L32,3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.4,7.8 L32,3 L34.6,7.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="3.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\text{v}}$</div></foreignObject>
  <path d="M55,14 L55,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.6,41.2 L55,46 L52.4,41.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="358" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{falling, air resistance,}$</div></foreignObject>
  <foreignObject x="78" y="380" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{speed levels off}$</div></foreignObject>
  <foreignObject x="78" y="405" width="153" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{forces balance}$</div></foreignObject>
  <rect x="239" y="403" width="88" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="243" y="406" width="80" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <path d="M4,431.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 272" role="img" aria-label="Recognition chart: how do I know which law to use? Start from the force diagram and see which sign of the task fits. Beside each sign is a small situation picture. Constant velocity or at rest: the acceleration is zero, so the sum of the forces is zero. The picture shows a box moving to the right at a steady velocity; its weight and the normal force are equally long. Starts from rest or speeds up: the sum of the forces is mass times acceleration. The picture shows a box pulled to the right by a force greater than the friction, with the acceleration pointing right. A rod or lever stays in place: the sum of the moments is zero too. The picture shows a plank resting on a triangular support point; a heavy body is on the left close to the support and a light body on the right far from it, the weights G one and G two drawn as arrows and the distances from the support r one and r two marked. Two bodies on a rope: a separate equation of motion for each body. The picture shows the masses m one and m two joined by a rope, the rope forces T one and T two along the rope, the right-hand body pulled with a force F and the acceleration pointing right. Frictionless surface: no friction force. The picture shows a box sliding to the right on ice, with only the weight and the normal force acting. Slides on a rough surface: sliding friction is the coefficient of friction times the normal force. The picture shows a box sliding to the right on a rough surface, with the sliding friction pointing left. Stays in place although pulled: static friction, at most the size of the maximum static friction. The picture shows a box pulled to the right by a force F with an equally large static friction to the left. Is just about to slide: the fully developed static friction, the maximum static friction, is the coefficient of static friction times the normal force. The picture shows the pulling force and the maximum static friction at their greatest and equal in size. Falls, air resistance, velocity levels off: the forces are in balance and the air resistance equals the weight. The picture shows a falling body with the weight down and an equally large air resistance up, the velocity pointing down." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{free-body diagram first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="1" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="12" y="5.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{constant velocity or at rest}$</div></foreignObject>
  <foreignObject x="78" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a = 0\;\;$</div></foreignObject>
  <rect x="162" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = \overline{0}$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="23" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M45,36 L62,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,33.4 L62,36 L57.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M23,40 L9,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M13.8,42.6 L9,40 L13.8,37.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3" y="49.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M10,12 L34,12" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.2,9.4 L34,12 L29.2,14.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="36" y="5.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{starts from rest or speeds up}$</div></foreignObject>
  <foreignObject x="436" y="67" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ a \neq 0\;\;$</div></foreignObject>
  <rect x="520" y="65" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="68" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma\overline{F} = m\overline{a}$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,34)">
  <rect x="4" y="32" width="56" height="5" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,37 L24,48 L40,48 Z" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="8" y="23" width="16" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="48" y="26" width="8" height="6" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,27 L16,46" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M18.6,41.2 L16,46 L13.4,41.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="7" y="5.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_1$</div></foreignObject>
  <path d="M52,29 L52,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.6,35.2 L52,40 L49.4,35.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="10.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}_2$</div></foreignObject>
  <path d="M16,32 V58 M13,32 h6 M13,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,52 V58 M29,52 h6 M29,58 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="18" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_1$</div></foreignObject>
  <foreignObject x="36" y="45.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$r_2$</div></foreignObject>
  </g>
  <foreignObject x="794" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a rod or lever stays at rest}$</div></foreignObject>
  <foreignObject x="794" y="67" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{moments too}$</div></foreignObject>
  <rect x="926" y="65" width="80" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="930" y="68" width="72" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma M = 0$</div></foreignObject>
  <path d="M720,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,112)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="3" y="34" width="14" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="36" y="30" width="16" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="3" y="36.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="37" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M17,43 H36" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M17,43 L27,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,40.4 L27,43 L22.2,45.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,43 L26,43" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.8,45.6 L26,43 L30.8,40.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="24.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_1$</div></foreignObject>
  <foreignObject x="26" y="12.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{T}_2$</div></foreignObject>
  <path d="M52,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="23.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M16,8 L40,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,5.4 L40,8 L35.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{a}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two bodies on a rope}$</div></foreignObject>
  <foreignObject x="78" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{an equation each}$</div></foreignObject>
  <rect x="78" y="156" width="112" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="159" width="104" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Sigma F_i = m_i a_i$</div></foreignObject>
  <path d="M4,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,112)">
  <rect x="4" y="44" width="56" height="6" rx="2" fill="#dfe6d5"/>
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M12,47 h8 M30,47 h8 M46,47 h8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="13" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M18,36 L18,61" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M20.6,56.2 L18,61 L15.4,56.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="51.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M30,36 L30,9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,13.8 L30,9 L32.6,13.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="6.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{N}$</div></foreignObject>
  <path d="M40,36 L59,36" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M54.2,33.4 L59,36 L54.2,38.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="43" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frictionless surface}$</div></foreignObject>
  <foreignObject x="436" y="145" width="172" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{no friction force}$</div></foreignObject>
  <rect x="616" y="143" width="76" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="620" y="146" width="68" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = 0$</div></foreignObject>
  <path d="M362,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,112)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="27" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,42 L8,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M12.8,44.6 L8,42 L12.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="6" y="24.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M46,8 L62,8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,5.4 L62,8 L57.2,10.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="29" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{slides on a rough surface}$</div></foreignObject>
  <foreignObject x="794" y="131" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{sliding friction}$</div></foreignObject>
  <rect x="794" y="156" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="159" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\mu = \mu N$</div></foreignObject>
  <path d="M720,185.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,196)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L57,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.2,33.4 L57,36 L52.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L7,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M11.8,44.6 L7,42 L11.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{stays put although pulled}$</div></foreignObject>
  <foreignObject x="78" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{static friction}$</div></foreignObject>
  <rect x="78" y="240" width="96" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="243" width="88" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F \le F_{\mu_0}$</div></foreignObject>
  <path d="M4,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,196)">
  <path d="M4,44 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10,45 l-4,5 M20,45 l-4,5 M30,45 l-4,5 M40,45 l-4,5 M50,45 l-4,5" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="21" y="28" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M43,36 L60,36" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,33.4 L60,36 L55.2,38.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="20.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M21,42 L4,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M8.8,44.6 L4,42 L8.8,39.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="24.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu_0}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="190" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{is just about to slide}$</div></foreignObject>
  <foreignObject x="436" y="215" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{limiting friction}$</div></foreignObject>
  <rect x="436" y="240" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="243" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_{\mu_0} = \mu_0 N$</div></foreignObject>
  <path d="M362,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,196)">
  <rect x="17" y="24" width="20" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M22,40 L22,62" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M24.6,57.2 L22,62 L19.4,57.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="5" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M32,24 L32,3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M29.4,7.8 L32,3 L34.6,7.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="3.5" width="22" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\text{v}}$</div></foreignObject>
  <path d="M55,14 L55,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.6,41.2 L55,46 L52.4,41.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="49.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="193" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{falling, air resistance,}$</div></foreignObject>
  <foreignObject x="794" y="215" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{speed levels off}$</div></foreignObject>
  <foreignObject x="794" y="240" width="153" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{forces balance}$</div></foreignObject>
  <rect x="955" y="238" width="88" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="959" y="241" width="80" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{v} = G$</div></foreignObject>
  <path d="M720,269.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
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

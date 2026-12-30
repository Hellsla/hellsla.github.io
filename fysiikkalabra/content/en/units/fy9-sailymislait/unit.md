# Mechanical energy and momentum

> **Why** do two railway wagons that couple together move on more slowly than before coupling, even though nothing brakes them?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a winter railway yard in the middle of a forest on a bright day. On the left a reddish-brown covered goods wagon rolls to the right, with motion lines behind it. On the right stands an identical wagon that the rolling wagon is about to couple with. Above the tracks are the masts and the contact wire of an electrified railway, and in the background spruce forest and snowbanks." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sailymislait-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

A large share of the mechanics problems in the exam can be solved with two conservation laws. **Energy is always conserved**: mechanical energy is transformed into internal energy when friction, air resistance or the deformation of a body does work, but the total energy stays the same. **Momentum is conserved** when the sum of the external forces on the system is zero or their impulse during the collision is negligible.

```pysahdy
When is momentum conserved, and why can mechanical energy still decrease?
---
Momentum is conserved when the sum of the external forces is zero or their impulse is negligibly small. Mechanical energy decreases when friction, air resistance or deformation transforms it into internal energy; the total energy is conserved.
```

<svg data-fig="kartta" viewBox="0 0 344 706" role="img" aria-label="Recognition chart: how do I know which law to use? First see the sign of the task. Under each sign is a situation picture. No friction, only gravity: mechanical energy is conserved, so the sum of potential and kinetic energy at the start equals that at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Friction or a motor does work: the energy principle, where the work of the other forces is added to the initial mechanical energy. The picture shows a box pulled to the right by a force F over a distance s, with friction F mu pointing left. A body moves: kinetic energy is half m v squared. The picture shows a box of mass m moving to the right at velocity v. The height changes: potential energy is m g h. The picture shows a box of mass m at height h with its weight G pointing down. Collision or explosion: momentum is conserved, before equals after. The picture shows two carts, masses m one and m two, moving towards each other at velocities v one and v two. Elastic collision: kinetic energy is conserved too, its change is zero. The picture shows two elastic balls bouncing apart after the collision at velocities v one and v two. A force acts for some time: the impulse is the change in momentum. The picture shows a ball hitting a wall at velocity v and returning at velocity v prime, with the wall acting on the ball with a force F. Power or efficiency is asked: efficiency is the output power divided by the input power. The picture shows a wide arrow, the input power P o, splitting into a narrower output power arrow P a and a grey arrow of wasted power." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{the sign first, then the law}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,62)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{no friction, only gravity}$</div></foreignObject>
  <foreignObject x="78" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mechanical energy is conserved}$</div></foreignObject>
  <rect x="78" y="106" width="230" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="107.5" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,146)">
  <path d="M3,44 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="28" width="16" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,34 L48,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.2,31.4 L48,34 L43.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="16.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M14,39 L3,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,41.6 L3,39 L7.8,36.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1.5" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M14,58 H56 M14,54 v8 M56,54 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="44.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="78" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{friction or a motor does work}$</div></foreignObject>
  <foreignObject x="78" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work-energy principle}$</div></foreignObject>
  <rect x="78" y="190" width="256" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="191.5" width="248" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,232)">
  <path d="M4,48 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="30" width="24" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="14" y="32" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M36,38 L58,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,35.4 L58,38 L53.2,40.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a body is moving}$</div></foreignObject>
  <foreignObject x="78" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy}$</div></foreignObject>
  <rect x="78" y="274" width="124" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="277" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <path d="M4,307.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,318)">
  <path d="M4,60 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="12" y="18" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="19" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M28,34 L28,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.6,51.2 L28,56 L25.4,51.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="10" y="41.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M34,18 H52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M55,18 V60 M52,18 h6 M52,60 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="312" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{height changes}$</div></foreignObject>
  <foreignObject x="78" y="337" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potential energy}$</div></foreignObject>
  <rect x="78" y="362" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="363.5" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <path d="M4,391.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,402)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="5" y="32" width="20" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="38" y="30" width="20" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="41" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M6,22 L26,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M21.2,19.4 L26,22 L21.2,24.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M58,22 L38,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M42.8,24.6 L38,22 L42.8,19.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="396" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{collision or explosion}$</div></foreignObject>
  <foreignObject x="78" y="421" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{momentum is conserved}$</div></foreignObject>
  <rect x="78" y="446" width="210" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="447.5" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{before} = \overline{p}_\text{after}$</div></foreignObject>
  <path d="M4,475.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,486)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,34 L3,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,36.6 L3,34 L7.8,31.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M52,34 L62,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,31.4 L62,34 L57.2,36.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="480" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{elastic collision}$</div></foreignObject>
  <foreignObject x="78" y="505" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy stays}$</div></foreignObject>
  <rect x="78" y="530" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="531.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <path d="M4,559.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,564)">
  <rect x="41" y="6" width="6" height="52" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="33.5" cy="33" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3,18 L27,18" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,15.4 L27,18 L22.2,20.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M27,50 L3,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,52.6 L3,50 L7.8,47.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="52.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}'$</div></foreignObject>
  <path d="M61,33 L41,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.8,35.6 L41,33 L45.8,30.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="572" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a force acts for a time}$</div></foreignObject>
  <foreignObject x="78" y="597" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulse}$</div></foreignObject>
  <rect x="182" y="595" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="596.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <path d="M4,631.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,636)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$P_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="33" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$P_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="644" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{power or efficiency asked}$</div></foreignObject>
  <foreignObject x="78" y="669" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="210" y="667" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="668.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <path d="M4,703.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 360" role="img" aria-label="Recognition chart: how do I know which law to use? First see the sign of the task. Under each sign is a situation picture. No friction, only gravity: mechanical energy is conserved, so the sum of potential and kinetic energy at the start equals that at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Friction or a motor does work: the energy principle, where the work of the other forces is added to the initial mechanical energy. The picture shows a box pulled to the right by a force F over a distance s, with friction F mu pointing left. A body moves: kinetic energy is half m v squared. The picture shows a box of mass m moving to the right at velocity v. The height changes: potential energy is m g h. The picture shows a box of mass m at height h with its weight G pointing down. Collision or explosion: momentum is conserved, before equals after. The picture shows two carts, masses m one and m two, moving towards each other at velocities v one and v two. Elastic collision: kinetic energy is conserved too, its change is zero. The picture shows two elastic balls bouncing apart after the collision at velocities v one and v two. A force acts for some time: the impulse is the change in momentum. The picture shows a ball hitting a wall at velocity v and returning at velocity v prime, with the wall acting on the ball with a force F. Power or efficiency is asked: efficiency is the output power divided by the input power. The picture shows a wide arrow, the input power P o, splitting into a narrower output power arrow P a and a grey arrow of wasted power." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{the sign first, then the law}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{no friction, only gravity}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mechanical energy is conserved}$</div></foreignObject>
  <rect x="78" y="84" width="230" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="85.5" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M3,44 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="28" width="16" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,34 L48,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.2,31.4 L48,34 L43.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="16.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M14,39 L3,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,41.6 L3,39 L7.8,36.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1.5" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M14,58 H56 M14,54 v8 M56,54 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="44.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{friction or a motor does work}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work-energy principle}$</div></foreignObject>
  <rect x="436" y="84" width="256" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="248" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,126)">
  <path d="M4,48 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="30" width="24" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="14" y="32" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M36,38 L58,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,35.4 L58,38 L53.2,40.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a body is moving}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy}$</div></foreignObject>
  <rect x="78" y="168" width="124" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="171" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,126)">
  <path d="M4,60 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="12" y="18" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="19" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M28,34 L28,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.6,51.2 L28,56 L25.4,51.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="10" y="41.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M34,18 H52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M55,18 V60 M52,18 h6 M52,60 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="436" y="120" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{height changes}$</div></foreignObject>
  <foreignObject x="436" y="145" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potential energy}$</div></foreignObject>
  <rect x="436" y="170" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="171.5" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="5" y="32" width="20" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="38" y="30" width="20" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="41" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M6,22 L26,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M21.2,19.4 L26,22 L21.2,24.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M58,22 L38,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M42.8,24.6 L38,22 L42.8,19.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{collision or explosion}$</div></foreignObject>
  <foreignObject x="78" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{momentum is conserved}$</div></foreignObject>
  <rect x="78" y="256" width="210" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="257.5" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{before} = \overline{p}_\text{after}$</div></foreignObject>
  <path d="M4,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,212)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,34 L3,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,36.6 L3,34 L7.8,31.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M52,34 L62,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,31.4 L62,34 L57.2,36.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{elastic collision}$</div></foreignObject>
  <foreignObject x="436" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy stays}$</div></foreignObject>
  <rect x="436" y="256" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="257.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <path d="M362,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,290)">
  <rect x="41" y="6" width="6" height="52" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="33.5" cy="33" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3,18 L27,18" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,15.4 L27,18 L22.2,20.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M27,50 L3,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,52.6 L3,50 L7.8,47.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="52.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}'$</div></foreignObject>
  <path d="M61,33 L41,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.8,35.6 L41,33 L45.8,30.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="298" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a force acts for a time}$</div></foreignObject>
  <foreignObject x="78" y="323" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulse}$</div></foreignObject>
  <rect x="182" y="321" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="322.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <path d="M4,357.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,290)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$P_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="33" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$P_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="298" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{power or efficiency asked}$</div></foreignObject>
  <foreignObject x="436" y="323" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="568" y="321" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="322.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <path d="M362,357.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 276" role="img" aria-label="Recognition chart: how do I know which law to use? First see the sign of the task. Under each sign is a situation picture. No friction, only gravity: mechanical energy is conserved, so the sum of potential and kinetic energy at the start equals that at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Friction or a motor does work: the energy principle, where the work of the other forces is added to the initial mechanical energy. The picture shows a box pulled to the right by a force F over a distance s, with friction F mu pointing left. A body moves: kinetic energy is half m v squared. The picture shows a box of mass m moving to the right at velocity v. The height changes: potential energy is m g h. The picture shows a box of mass m at height h with its weight G pointing down. Collision or explosion: momentum is conserved, before equals after. The picture shows two carts, masses m one and m two, moving towards each other at velocities v one and v two. Elastic collision: kinetic energy is conserved too, its change is zero. The picture shows two elastic balls bouncing apart after the collision at velocities v one and v two. A force acts for some time: the impulse is the change in momentum. The picture shows a ball hitting a wall at velocity v and returning at velocity v prime, with the wall acting on the ball with a force F. Power or efficiency is asked: efficiency is the output power divided by the input power. The picture shows a wide arrow, the input power P o, splitting into a narrower output power arrow P a and a grey arrow of wasted power." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{the sign first, then the law}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,42)">
  <path d="M6,12 C16,44 30,54 56,54" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,8 H48" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="8" cy="8" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="32" cy="50" r="3.8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,42 L52,42" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.2,39.4 L52,42 L47.2,44.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="26.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M60,8 V54 M57,8 h6 M57,54 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="15.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="36" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{no friction, only gravity}$</div></foreignObject>
  <foreignObject x="78" y="61" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mechanical energy is conserved}$</div></foreignObject>
  <rect x="78" y="86" width="230" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="87.5" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M4,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,42)">
  <path d="M3,44 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="14" y="28" width="16" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M30,34 L48,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M43.2,31.4 L48,34 L43.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="16.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  <path d="M14,39 L3,39" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,41.6 L3,39 L7.8,36.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-1.5" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}_{\mu}$</div></foreignObject>
  <path d="M14,58 H56 M14,54 v8 M56,54 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="33" y="44.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$s$</div></foreignObject>
  </g>
  <foreignObject x="436" y="36" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{friction or a motor does work}$</div></foreignObject>
  <foreignObject x="436" y="61" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work-energy principle}$</div></foreignObject>
  <rect x="436" y="86" width="256" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="87.5" width="248" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\small E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <path d="M362,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,42)">
  <path d="M4,48 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="30" width="24" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="14" y="32" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M36,38 L58,38" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,35.4 L58,38 L53.2,40.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40" y="21.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a body is moving}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy}$</div></foreignObject>
  <rect x="794" y="84" width="124" height="28" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="87" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <path d="M720,117.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M4,60 H60" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="12" y="18" width="22" height="16" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="17" y="19" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <path d="M28,34 L28,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.6,51.2 L28,56 L25.4,51.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="10" y="41.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{G}$</div></foreignObject>
  <path d="M34,18 H52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M55,18 V60 M52,18 h6 M52,60 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="31.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$h$</div></foreignObject>
  </g>
  <foreignObject x="78" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{height changes}$</div></foreignObject>
  <foreignObject x="78" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potential energy}$</div></foreignObject>
  <rect x="78" y="172" width="106" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="173.5" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,128)">
  <path d="M3,50 H61" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="5" y="32" width="20" height="18" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="38" y="30" width="20" height="20" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="8" y="34.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_1$</div></foreignObject>
  <foreignObject x="41" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$m_2$</div></foreignObject>
  <path d="M6,22 L26,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M21.2,19.4 L26,22 L21.2,24.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M58,22 L38,22" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M42.8,24.6 L38,22 L42.8,19.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="44" y="3.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{collision or explosion}$</div></foreignObject>
  <foreignObject x="436" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{momentum is conserved}$</div></foreignObject>
  <rect x="436" y="172" width="210" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="173.5" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{before} = \overline{p}_\text{after}$</div></foreignObject>
  <path d="M362,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,128)">
  <circle cx="26" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="42" cy="34" r="8" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M16,34 L3,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,36.6 L3,34 L7.8,31.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_1$</div></foreignObject>
  <path d="M52,34 L62,34" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,31.4 L62,34 L57.2,36.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="46" y="13.5" width="16" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}_2$</div></foreignObject>
  </g>
  <foreignObject x="794" y="122" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{elastic collision}$</div></foreignObject>
  <foreignObject x="794" y="147" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy stays}$</div></foreignObject>
  <rect x="794" y="172" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="173.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <path d="M720,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,206)">
  <rect x="41" y="6" width="6" height="52" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="33.5" cy="33" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3,18 L27,18" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M22.2,15.4 L27,18 L22.2,20.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="1.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M27,50 L3,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M7.8,52.6 L3,50 L7.8,47.4" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="8" y="52.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{v}'$</div></foreignObject>
  <path d="M61,33 L41,33" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M45.8,35.6 L41,33 L45.8,30.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="49" y="15.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$\overline{F}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="214" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a force acts for a time}$</div></foreignObject>
  <foreignObject x="78" y="239" width="96" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulse}$</div></foreignObject>
  <rect x="182" y="237" width="116" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="186" y="238.5" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <path d="M4,273.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,206)">
  <rect x="2" y="24" width="22" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="25.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:10.5px;color:#1a4b2e">$P_\text{o}$</div></foreignObject>
  <path d="M24,25 H46 V19 L60,29 L46,39 V33 H24 Z" fill="#d76a10" stroke-linejoin="round"/>
  <foreignObject x="33" y="3.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1a4b2e">$P_\text{a}$</div></foreignObject>
  <path d="M24,42 L50,56" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round"/>
  <path d="M46.2,50.1 L50,56 L43.0,56.0" fill="none" stroke="#7d9a86" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="214" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{power or efficiency asked}$</div></foreignObject>
  <foreignObject x="436" y="239" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="568" y="237" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="572" y="238.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <path d="M362,273.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

A solution starts with choosing the law to suit the situation. When the question asks for a speed or a height at different points and the work done by the forces is known, use the work–energy principle. When bodies collide or push each other, use conservation of momentum. When the question asks for a force and the time is known, use the impulse–momentum principle. Many problems combine them: first energy, then a collision, then energy again.

This also answers the opening question. In the coupling the forces between the wagons are internal, so the momentum $32\,000\,\text{kg} \cdot 1.6\,\text{m/s} = 51\,200\,\text{kg} \cdot \text{m/s}$ is conserved. It is shared by twice the mass, so the speed is halved, $0.80\,\text{m/s}$. The kinetic energy $\tfrac12 mv^2$ then decreases from $41\,\text{kJ}$ to $20\,\text{kJ}$: half of it is transformed into internal energy of the buffers and couplings and into sound.

<svg data-fig="tormays" viewBox="0 0 420 560" role="img" aria-label="Diagram, velocities and bars to scale. At the top, before the collision: the left wagon moves to the right at 1.6 m/s, blue arrow, and the right wagon is at rest. Below it, after the collision: the wagons are coupled and move together at 0.80 m/s, an arrow half as long. At the bottom are bars. The total momentum is the same before and after, 51 200 kilogram metres per second. The kinetic energy is 41 kJ before and 20 kJ after; the missing half has been transformed into internal energy of the buffers and couplings." style="max-width:100%;font-size:20px">
  <foreignObject x="8" y="10" width="70" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{before}$</div></foreignObject>
  <line x1="0" y1="130" x2="420" y2="130" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="20" y="60" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="42" cy="114" r="9" fill="#1f2933"/>
  <circle cx="108" cy="114" r="9" fill="#1f2933"/>
  <rect x="290" y="60" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="312" cy="114" r="9" fill="#1f2933"/>
  <circle cx="378" cy="114" r="9" fill="#1f2933"/>
  <line x1="75" y1="44" x2="222" y2="44" stroke="#1971c2" stroke-width="4" stroke-linecap="butt"/>
  <path d="M235,44 L221,50.5 L221,37.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="119.5" y="8" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#1971c2">$1.6\,\text{m/s}$</div></foreignObject>
  <foreignObject x="327" y="29" width="36" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:18px">$v = 0$</div></foreignObject>
  <foreignObject x="8" y="148" width="60" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px">$\text{after}$</div></foreignObject>
  <line x1="0" y1="260" x2="420" y2="260" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <rect x="100" y="190" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="122" cy="244" r="9" fill="#1f2933"/>
  <circle cx="188" cy="244" r="9" fill="#1f2933"/>
  <rect x="214" y="190" width="110" height="46" rx="4" fill="#c8735f" stroke="#1f2933" stroke-width="2.5"/>
  <circle cx="236" cy="244" r="9" fill="#1f2933"/>
  <circle cx="302" cy="244" r="9" fill="#1f2933"/>
  <rect x="208" y="206" width="8" height="10" fill="#1f2933"/>
  <line x1="155" y1="176" x2="222" y2="176" stroke="#1971c2" stroke-width="4" stroke-linecap="butt"/>
  <path d="M235,176 L221,182.5 L221,169.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="290" y="152" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#1971c2">$0.80\,\text{m/s}$</div></foreignObject>
  <line x1="10" y1="500" x2="410" y2="500" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <rect x="40" y="340" width="52" height="160" fill="#6c757d" stroke="#1f2933" stroke-width="2"/>
  <rect x="110" y="340" width="52" height="160" fill="#6c757d" stroke="#1f2933" stroke-width="2"/>
  <rect x="230" y="340" width="52" height="160" fill="#d9b26a" stroke="#1f2933" stroke-width="2"/>
  <rect x="300" y="420" width="52" height="80" fill="#d9b26a" stroke="#1f2933" stroke-width="2"/>
  <rect x="300" y="340" width="52" height="80" fill="#dee2e6" stroke="#1f2933" stroke-width="1.5" stroke-dasharray="6 4"/>
  <foreignObject x="76" y="280" width="50" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$p_\text{tot}$</div></foreignObject>
  <foreignObject x="241.5" y="280" width="29" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$E_\text{k}$</div></foreignObject>
  <foreignObject x="35.5" y="512" width="61" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{before}$</div></foreignObject>
  <foreignObject x="110" y="512" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{after}$</div></foreignObject>
  <foreignObject x="225.5" y="512" width="61" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{before}$</div></foreignObject>
  <foreignObject x="300" y="512" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{after}$</div></foreignObject>
  <foreignObject x="242.5" y="312" width="167" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#6b7480">$\text{into internal energy}$</div></foreignObject>
  <foreignObject x="39.5" y="308" width="123" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$51\,200\,\text{kg} \cdot \text{m/s}$</div></foreignObject>
  <foreignObject x="230" y="410" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$41\,\text{kJ}$</div></foreignObject>
  <foreignObject x="300" y="450" width="52" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$20\,\text{kJ}$</div></foreignObject>
</svg>

## Formula: Mechanical energy and momentum

### Energy

```kaavat
kinetic energy :: E_\text{k} = \tfrac{1}{2}\,mv^2
gravitational potential energy near the Earth's surface :: E_\text{p} = mgh
```

where $m$ is the mass ($\text{kg}$), $v$ the speed ($\text{m/s}$), $g = 9.81\,\text{m/s}^2$ and $h$ the height above the chosen zero level ($\text{m}$). $E_\text{p} = mgh$ holds near the Earth's surface. The work–energy principle is

```kaavat
work-energy principle of mechanics :: E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}
```

where the index $0$ means the initial state and $W$ is the work done by forces other than the weight ($\text{J}$). The work done by a constant force is $W = F_\parallel\,s$, where $F_\parallel$ is the component of the force along the motion; the work done by friction and air resistance is negative. When $W = 0$, mechanical energy is conserved: $E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$.

```pysahdy
What is the sign of the work done by friction in the work-energy principle, and why?
---
The work of friction is negative, $W < 0$, because the friction force points against the motion. It therefore decreases the mechanical energy, which turns into internal energy.
```

### Momentum and impulse

```kaavat
momentum :: \overline{p} = m\overline{v}
impulse of a force :: \overline{I} = \overline{F}\Delta t
impulse-momentum principle :: \overline{I} = \Delta\overline{p}
```

where $\overline{p}$ is the momentum ($\text{kg} \cdot \text{m/s}$), $\overline{I}$ the impulse ($\text{N} \cdot \text{s}$) and $\overline{F}$ a constant force acting for the time interval $\Delta t$. The change in momentum is caused by the impulse of the net force, $\Sigma\overline{F}\,\Delta t = \Delta\overline{p}$. For a varying force the average force is $F_\text{avg} = |\Delta p| : \Delta t$. In one dimension a positive direction is chosen, and velocities pointing in the opposite direction are negative. When the impulse of the external forces is negligible,

```latex
m_1 v_1 + m_2 v_2 = m_1 v_1' + m_2 v_2'
```

In an elastic collision kinetic energy is also conserved. In a perfectly inelastic collision the bodies move on with a common velocity, $v_1' = v_2' = v'$, and the largest share of kinetic energy is transformed into internal energy.

```pysahdy
Two bodies collide perfectly inelastically and move on together. What is conserved and what is not?
---
Momentum is conserved, because the impulse of the external forces is negligibly small. Kinetic energy is transformed into internal energy, so it is not conserved.
```

### Applications

On a horizontal road the stopping distance $s_\text{p}$ ($\text{m}$) of a car is the reaction distance plus the braking distance. During the reaction time $t_\text{r}$ ($\text{s}$) the car moves at the constant speed $v_0$ ($\text{m/s}$), and during braking the speed falls to zero with a constant deceleration $a$ ($\text{m/s}^2$); at the limit of locking the wheels $a = \mu g$.

<svg data-fig="pysahtyminen" viewBox="0 0 600 360" role="img" aria-label="Diagram, no numerical values: the speed v of a car as a function of the time t. During the reaction time t r the speed stays at the initial speed v 0, so the graph is horizontal, and under it is a blue rectangle, the reaction distance s r. Then during the braking time t b the speed decreases steadily to zero, so the graph is a falling straight line, and under it is a sand-coloured triangle, the braking distance s b. The car stops at the instant t r + t b." style="max-width:100%;font-size:24px">
  <line x1="89" y1="300" x2="484" y2="300" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,300 L483,306 L483,294 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="90" y1="301" x2="90" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M90,44 L96,57 L84,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="60" y="305.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="285.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t$</div></foreignObject>
  <foreignObject x="80" y="13.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$v$</div></foreignObject>
  <polygon points="90,300 90,127.5 185,127.5 185,300" fill="#d0e6fb" fill-opacity="0.9"/>
  <polygon points="185,300 185,127.5 394,300" fill="#f1dfb5" fill-opacity="0.9"/>
  <polyline points="185,300 185,127.5" fill="none" stroke="#6b7480" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="6 5"/>
  <polyline points="90,127.5 185,127.5 394,300" fill="none" stroke="#1f2933" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>
  <foreignObject x="45" y="113" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$v_0$</div></foreignObject>
  <foreignObject x="168.5" y="311.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{r}$</div></foreignObject>
  <foreignObject x="359" y="311.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t_\text{r} + t_\text{b}$</div></foreignObject>
  <foreignObject x="121" y="199" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$s_\text{r}$</div></foreignObject>
  <foreignObject x="238" y="228" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$s_\text{b}$</div></foreignObject>
  <foreignObject x="92" y="93.5" width="91" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px;color:#6b7480">$\text{reaction}$</div></foreignObject>
  <foreignObject x="306.5" y="161.5" width="81" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{braking}$</div></foreignObject>
</svg>

```johda
A car is moving at the speed $v_0$ when the driver sees an obstacle. Derive the stopping distance $s_\text{p}$ when the reaction time is $t_\text{r}$ and the deceleration $a$ during braking is constant.
---
During the reaction time the car moves at a constant velocity. The position in uniformly accelerated linear motion with zero acceleration gives the reaction distance:

$$s_\text{r} = v_0\,t_\text{r}$$

During braking the acceleration is $-a$. The velocity in uniformly accelerated motion gives the braking time $t_\text{b}$, when the final velocity is zero:

$$0 = v_0 - a\,t_\text{b} \quad\Rightarrow\quad t_\text{b} = \frac{v_0}{a}$$

Substitute the braking time into the expression for the position. The braking distance is

$$s_\text{b} = v_0\,t_\text{b} - \tfrac12\,a\,t_\text{b}^2 = \frac{v_0^2}{a} - \frac{v_0^2}{2a} = \frac{v_0^2}{2a}$$

The stopping distance is the sum of the reaction distance and the braking distance:

$$s_\text{p} = s_\text{r} + s_\text{b} = v_0\,t_\text{r} + \frac{v_0^2}{2a}$$

The work–energy principle gives the same braking distance: by Newton's second law the net braking force is $ma$, and its work $-ma\,s_\text{b}$ removes all of the kinetic energy $\tfrac12 mv_0^2$. In the graph the distances are areas: the reaction distance is a rectangle and the braking distance a triangle of area $\tfrac12\,v_0 t_\text{b}$.
```

The electric power $P_\text{hydro}$ ($\text{W}$) of a hydropower plant is a part of the potential energy that the falling water loses per unit time, and the efficiency $\eta$ tells how large a part. Water of density $\rho$ ($\text{kg/m}^3$) flows through the plant at the flow rate $Q$ ($\text{m}^3\text{/s}$), the volume per second, and falls through the head $h$ ($\text{m}$).

```johda
Water flows through a hydropower plant at the flow rate $Q$, and the head is $h$. Derive the electric power $P_\text{hydro}$ of the plant when its efficiency is $\eta$.
---
In the time $\Delta t$ the volume of water $V = Q\,\Delta t$ flows through the plant. By the definition of density $\rho = \tfrac{m}{V}$ its mass is

$$m = \rho V = \rho Q\,\Delta t$$

When this water falls through the height $h$, its gravitational potential energy decreases by

$$\Delta E = mgh = \rho Q\,\Delta t\,gh$$

The speed of the water is about the same at the top and at the bottom of the fall, so this energy goes to the plant. Power is the change in energy per unit time, so the water gives the plant the input power

$$P_\text{o} = \frac{\Delta E}{\Delta t} = \rho Qgh$$

The efficiency $\eta = \tfrac{P_\text{a}}{P_\text{o}}$ tells what part of this power is obtained as electricity:

$$P_\text{hydro} = \eta P_\text{o} = \eta\rho Qgh$$
```

Likewise, the electric power $P_\text{wind}$ ($\text{W}$) of a wind turbine is a part of the kinetic energy that the air carries through the rotor per unit time. Air of density $\rho$ flows at the speed $v$ ($\text{m/s}$) perpendicularly through the area $A$ ($\text{m}^2$) swept by the rotor.

<svg data-fig="tuuli" viewBox="0 0 600 420" role="img" aria-label="Diagram from the side, no numerical values. On the right is a wind turbine: the tower, the nacelle and three blades. The area A swept by the rotor is drawn as an ellipse. The wind blows from the left at the speed v, blue arrows. To the left of the rotor is a light-blue cylinder of air whose base is the area A and whose length is v times delta t: the air that passes through the rotor in the time delta t." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-sailymislait-tuuli.webp" x="1.2" y="0" width="597" height="422.9" preserveAspectRatio="none"/>
  <foreignObject x="235" y="93.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$v$</div></foreignObject>
  <foreignObject x="458" y="73.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$A$</div></foreignObject>
  <foreignObject x="256" y="335.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$v\,\Delta t$</div></foreignObject>
  <foreignObject x="146" y="44" width="154" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:20px;color:#6b7480">$\text{air in the time } \Delta t$</div></foreignObject>
</svg>

```johda
The wind blows at the speed $v$ perpendicularly towards the rotor, and the area swept by the rotor is $A$. Derive the electric power $P_\text{wind}$ of the wind turbine when its efficiency is $\eta$.
---
In the time $\Delta t$ the air travels the distance $v\,\Delta t$. So a cylinder of air with base area $A$ and length $v\,\Delta t$ passes through the rotor (figure). By the definition of density its mass is

$$m = \rho V = \rho A v\,\Delta t$$

The kinetic energy of this cylinder of air is

$$E_\text{k} = \tfrac12\,mv^2 = \tfrac12\,\rho A v\,\Delta t \cdot v^2$$

Simplify:

$$E_\text{k} = \tfrac12\,\rho A v^3\,\Delta t$$

Power is energy per unit time, so the air brings the input power

$$P_\text{o} = \frac{E_\text{k}}{\Delta t} = \tfrac12\,\rho A v^3$$

With the efficiency $\eta = \tfrac{P_\text{a}}{P_\text{o}}$ the electric power is

$$P_\text{wind} = \eta P_\text{o} = \tfrac12\,\eta\rho A v^3$$

The speed is cubed because a faster wind carries both more air through the rotor and more energy in each kilogram of air. The result assumes a constant efficiency, so it holds when the turbine runs below its rated power.
```

## Common mistakes {Virheet}

- **Kinetic energy and momentum mixed up.** In a collision momentum is conserved, kinetic energy only in an elastic collision. Momentum is not converted into internal energy: what is converted into internal energy is kinetic energy.
- **Signs forgotten.** A ball that bounces back changes its momentum more than one that stops: for a ball bouncing back at the same speed $\Delta p = -mv - mv = -2mv$.
- **Friction disappears from the work–energy principle.** The work done by friction is negative, and it transforms mechanical energy into internal energy; it neither creates nor destroys energy.
- **Kilometres per hour substituted directly.** $72\,\text{km/h} = 72 \cdot \tfrac{1000\,\text{m}}{3600\,\text{s}} = 20\,\text{m/s}$, before the speed is squared.
- **The square of the speed forgotten.** Twice the speed makes the kinetic energy and the braking distance four times as large, and the wind power eight times as large.
- **Conservation of momentum without its condition.** Say why the external forces do not change the momentum during the collision.

## Review if needed {Kertaa}

- Forms of energy and the zero level: [*Kinetic energy, potential energy and mechanical energy*](fy4-7.html). Work and the work–energy principle: [*Conservation of mechanical energy and the work–energy principle*](fy4-8.html).
- Power plants: [*Hydro and wind power as energy converters*](fy4-15.html).
- Momentum, impulse and average force: [*Momentum and impulse*](fy4-9.html). Collisions: [*Conservation of momentum and one-dimensional collisions*](fy4-10.html).
- Stopping distance and safety equipment: [*Road safety: braking, seat belts and airbags*](fy4-11.html).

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

<svg data-fig="kartta" viewBox="0 0 380 1958" role="img" aria-label="Recognition chart: how do I know which law to use? First see the sign of the task. Under each sign is a situation picture. No friction, only gravity: mechanical energy is conserved, so the sum of potential and kinetic energy at the start equals that at the end. The picture shows a ball at the top of a track at height h and at the bottom, where its velocity is large. Friction or a motor does work: the energy principle, where the work of the other forces is added to the initial mechanical energy. The picture shows a box pulled to the right by a force F over a distance s, with friction F mu pointing left. A body moves: kinetic energy is half m v squared. The picture shows a box of mass m moving to the right at velocity v. The height changes: potential energy is m g h. The picture shows a box of mass m at height h with its weight G pointing down. Collision or explosion: momentum is conserved, before equals after. The picture shows two carts, masses m one and m two, moving towards each other at velocities v one and v two. Elastic collision: kinetic energy is conserved too, its change is zero. The picture shows two elastic balls bouncing apart after the collision at velocities v one and v two. A force acts for some time: the impulse is the change in momentum. The picture shows a ball hitting a wall at velocity v and returning at velocity v prime, with the wall acting on the ball with a force F. Power or efficiency is asked: efficiency is the output power divided by the input power. The picture shows a wide arrow, the input power P o, splitting into a narrower output power arrow P a and a grey arrow of wasted power." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{the sign first, then the law}$</div></foreignObject>
  <line x1="14" y1="217" x2="30" y2="217" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{no friction, only gravity}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{mechanical energy is conserved}$</div></foreignObject>
  <rect x="44" y="170" width="230" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="173" width="222" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_{\text{p}0} + E_{\text{k}0} = E_\text{p} + E_\text{k}$</div></foreignObject>
  <rect x="40" y="202" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,206) scale(1.6)">
  <path d="M10,14 C26,50 44,58 70,58 L134,58" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <line x1="10" y1="12" x2="118" y2="12" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <circle cx="12" cy="10" r="5" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <circle cx="60" cy="52" r="5" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="70" y1="46" x2="95" y2="46" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="96" y1="46" x2="88" y2="50.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="96" y1="46" x2="88" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="100" y="39.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="122" y1="14" x2="122" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="14" x2="126" y2="14" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="118" y1="58" x2="126" y2="58" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="129" y="29.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  </g>
  <line x1="14" y1="469" x2="30" y2="469" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="350" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="360.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{friction or a motor does work}$</div></foreignObject>
  <line x1="40" y1="390" x2="362" y2="390" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="396" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{work-energy principle}$</div></foreignObject>
  <rect x="44" y="422" width="290" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="425" width="282" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_{\text{p}0} + E_{\text{k}0} + W = E_\text{p} + E_\text{k}$</div></foreignObject>
  <rect x="40" y="454" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,458) scale(1.6)">
  <line x1="8" y1="48" x2="136" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="12" y1="49" x2="7" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="21" y1="49" x2="16" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="30" y1="49" x2="25" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="39" y1="49" x2="34" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="48" y1="49" x2="43" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="57" y1="49" x2="52" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="66" y1="49" x2="61" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="75" y1="49" x2="70" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="84" y1="49" x2="79" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="93" y1="49" x2="88" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="102" y1="49" x2="97" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="111" y1="49" x2="106" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="120" y1="49" x2="115" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="129" y1="49" x2="124" y2="55" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="36" y="30" width="28" height="18" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <line x1="64" y1="38" x2="93" y2="38" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,38 L92,41.5 L92,34.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="112" y="31.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <line x1="36" y1="48" x2="21" y2="48" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M14,48 L22,44.5 L22,51.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="11.5" y="27.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_{\mu}$</div></foreignObject>
  <line x1="50" y1="62" x2="100" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="50" y1="58" x2="50" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="58" x2="100" y2="66" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="71" y="63.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$s$</div></foreignObject>
  </g>
  <line x1="14" y1="706" x2="30" y2="706" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="602" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="612.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a body is moving}$</div></foreignObject>
  <line x1="40" y1="642" x2="362" y2="642" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="648" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy}$</div></foreignObject>
  <rect x="238" y="646" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="649" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{k} = \tfrac12 mv^2$</div></foreignObject>
  <rect x="40" y="676" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,680) scale(1.6)">
  <line x1="8" y1="50" x2="136" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="34" y="30" width="32" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="44" y="33.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="70" y1="40" x2="111" y2="40" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="112" y1="40" x2="104" y2="44.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="112" y1="40" x2="104" y2="35.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="118" y="33.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  </g>
  <line x1="14" y1="928" x2="30" y2="928" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="824" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="834.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{height changes}$</div></foreignObject>
  <line x1="40" y1="864" x2="362" y2="864" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="870" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{potential energy}$</div></foreignObject>
  <rect x="256" y="868" width="106" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="260" y="871" width="98" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E_\text{p} = mgh$</div></foreignObject>
  <rect x="40" y="898" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,902) scale(1.6)">
  <line x1="8" y1="62" x2="136" y2="62" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="46" y="8" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="54" y="11.5" width="12" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m$</div></foreignObject>
  <line x1="72" y1="28" x2="72" y2="51" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,58 L68.5,50 L75.5,50 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="80" y="45.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="110" y1="28" x2="110" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="106" y1="28" x2="114" y2="28" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="106" y1="62" x2="114" y2="62" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="118" y="39.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$h$</div></foreignObject>
  <line x1="88" y1="28" x2="106" y2="28" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  </g>
  <line x1="14" y1="1165" x2="30" y2="1165" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1046" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1056.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{collision or explosion}$</div></foreignObject>
  <line x1="40" y1="1086" x2="362" y2="1086" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1092" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{momentum is conserved}$</div></foreignObject>
  <rect x="44" y="1118" width="210" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1121" width="202" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{p}_\text{before} = \overline{p}_\text{after}$</div></foreignObject>
  <rect x="40" y="1150" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1154) scale(1.6)">
  <line x1="8" y1="50" x2="136" y2="50" stroke="#1f2933" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="22" y="30" width="28" height="20" rx="2" fill="#d0e6fb" stroke="#a97a35" stroke-width="2"/>
  <rect x="94" y="30" width="28" height="20" rx="2" fill="#f1dfb5" stroke="#a97a35" stroke-width="2"/>
  <foreignObject x="29" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_1$</div></foreignObject>
  <foreignObject x="101" y="33.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$m_2$</div></foreignObject>
  <line x1="50" y1="24" x2="69" y2="24" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="70" y1="24" x2="62" y2="28.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="24" x2="62" y2="19.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="33.5" y="5.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_1$</div></foreignObject>
  <line x1="94" y1="24" x2="75" y2="24" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="74" y1="24" x2="82" y2="19.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="74" y1="24" x2="82" y2="28.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="87.5" y="5.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1402" x2="30" y2="1402" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1298" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1308.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{elastic collision}$</div></foreignObject>
  <line x1="40" y1="1338" x2="362" y2="1338" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1344" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{kinetic energy stays}$</div></foreignObject>
  <rect x="262" y="1342" width="100" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="266" y="1345" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta E_\text{k} = 0$</div></foreignObject>
  <rect x="40" y="1372" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1376) scale(1.6)">
  <circle cx="56" cy="37" r="10" fill="#d0e6fb" stroke="#a97a35" stroke-width="2"/>
  <circle cx="86" cy="37" r="10" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="44" y1="37" x2="15" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="14" y1="37" x2="22" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="14" y1="37" x2="22" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="11.5" y="17.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_1$</div></foreignObject>
  <line x1="98" y1="37" x2="127" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="128" y1="37" x2="120" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="128" y1="37" x2="120" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="105.5" y="17.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1624" x2="30" y2="1624" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1520" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1530.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a force acts for a time}$</div></foreignObject>
  <line x1="40" y1="1560" x2="362" y2="1560" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1566" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{impulse}$</div></foreignObject>
  <rect x="246" y="1564" width="116" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="250" y="1567" width="108" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\overline{I} = \Delta\overline{p}$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <rect x="114" y="8" width="10" height="58" rx="1" fill="#adb5bd" stroke="#1f2933" stroke-width="2"/>
  <circle cx="105" cy="37" r="8" fill="#d9b26a" stroke="#a97a35" stroke-width="2"/>
  <line x1="30" y1="28" x2="69" y2="28" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="70" y1="28" x2="62" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="70" y1="28" x2="62" y2="23.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="40.5" y="9.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="70" y1="48" x2="31" y2="48" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="30" y1="48" x2="38" y2="43.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="30" y1="48" x2="38" y2="52.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="37.5" y="53.5" width="25" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}'$</div></foreignObject>
  <line x1="140" y1="37" x2="121" y2="37" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M114,37 L122,33.5 L122,40.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="124.5" y="15.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  </g>
  <line x1="14" y1="1846" x2="30" y2="1846" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{power or efficiency asked}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{efficiency}$</div></foreignObject>
  <rect x="238" y="1786" width="124" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="242" y="1789" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\eta = P_\text{a}/P_\text{o}$</div></foreignObject>
  <rect x="40" y="1816" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1820) scale(1.6)">
  <path d="M4,45 L48,45 L48,45 L48,34 L48,23 L48,23 L4,23 Z" fill="#ffc078" stroke-linejoin="round"/>
  <path d="M48,33 L98,33 L98,38 L112,26 L98,14 L98,19 L48,19 Z" fill="#e8590c" stroke-linejoin="round"/>
  <path d="M46.5,45.5 L89,62 L88,66 L100,62 L93.5,51 L92,54.5 L49.5,38.5 Z" fill="#d0d5da" stroke-linejoin="round"/>
  <foreignObject x="14.5" y="7.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$P_\text{o}$</div></foreignObject>
  <foreignObject x="114" y="19.5" width="28" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$P_\text{a}$</div></foreignObject>
  </g>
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

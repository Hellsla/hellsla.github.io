# Buoyancy

> **Why** does a small steel ball sink at once in water, while a steel ship weighing tens of thousands of tonnes floats?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a calm sea and sky. In the middle a heavy cargo ship floats on the surface of the water, and the lower part of its hull can be seen through the water. On the right the small white tip of an iceberg rises above the surface and its much larger part is under water. On the left a small steel ball sinks towards the sea floor, accompanied by air bubbles." class="fig-hero" style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy417h-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5d8ff"/><stop offset="1" stop-color="#eef5f9"/></linearGradient><linearGradient id="fy417h-sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient><linearGradient id="fy417h-hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c92a2a"/><stop offset="1" stop-color="#1f2933"/></linearGradient><linearGradient id="fy417h-ball" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c4ccd4"/><stop offset="1" stop-color="#6c757d"/></linearGradient></defs>
  <rect x="0" y="0" width="1200" height="330" fill="url(#fy417h-sky)"/>
  <path d="M130,110 Q128,76 168,80 Q184,44 224,56 Q260,36 280,74 Q316,78 312,110 Z" fill="#ffffff" stroke-linejoin="round"/>
  <path d="M888,146 Q886.5,119 918.5,122 Q931,93 963,103 Q992,87 1008,117 Q1037,120.5 1033.5,146 Z" fill="#ffffff" stroke-linejoin="round"/>
  <path d="M566,62 Q565,41.5 589,44 Q598.5,22.5 622.5,29.5 Q644,17.5 656,40.5 Q677.5,43 675,62 Z" fill="#ffffff" stroke-linejoin="round" fill-opacity="0.8"/>
  <rect x="0" y="330" width="1200" height="270" fill="url(#fy417h-sea)" stroke="none" stroke-width="0"/>
  <path d="M0,330 H1200" fill="none" stroke="#1971c2" stroke-width="3" stroke-linejoin="round"/>
  <path d="M41,344.5 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M192,346 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M351,345.5 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M500,353.5 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M668,346.5 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M806,346.5 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M957,352 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M1107,355 q20,-8 40,0 t40,0" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M330,300 H830 L790,372 Q780,392 750,392 H400 Q370,392 360,372 Z" fill="url(#fy417h-hull)" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <path d="M330,300 H830" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <rect x="350" y="250" width="46" height="50" rx="2" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <rect x="350" y="200" width="46" height="50" rx="2" fill="#2b8a3e" stroke="#1f2933" stroke-width="2"/>
  <rect x="400" y="250" width="46" height="50" rx="2" fill="#e8590c" stroke="#1f2933" stroke-width="2"/>
  <rect x="400" y="200" width="46" height="50" rx="2" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <rect x="450" y="250" width="46" height="50" rx="2" fill="#2b8a3e" stroke="#1f2933" stroke-width="2"/>
  <rect x="450" y="200" width="46" height="50" rx="2" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="500" y="250" width="46" height="50" rx="2" fill="#e9c98a" stroke="#1f2933" stroke-width="2"/>
  <rect x="500" y="200" width="46" height="50" rx="2" fill="#e8590c" stroke="#1f2933" stroke-width="2"/>
  <rect x="550" y="250" width="46" height="50" rx="2" fill="#c92a2a" stroke="#1f2933" stroke-width="2"/>
  <rect x="550" y="200" width="46" height="50" rx="2" fill="#e9c98a" stroke="#1f2933" stroke-width="2"/>
  <rect x="600" y="250" width="46" height="50" rx="2" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <rect x="600" y="200" width="46" height="50" rx="2" fill="#2b8a3e" stroke="#1f2933" stroke-width="2"/>
  <rect x="650" y="250" width="46" height="50" rx="2" fill="#e8590c" stroke="#1f2933" stroke-width="2"/>
  <rect x="650" y="200" width="46" height="50" rx="2" fill="#1971c2" stroke="#1f2933" stroke-width="2"/>
  <rect x="710" y="140" width="96" height="160" rx="3" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <rect x="722" y="154" width="72" height="22" rx="2" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <rect x="722" y="188" width="72" height="16" rx="2" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <rect x="722" y="216" width="72" height="16" rx="2" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <rect x="722" y="244" width="72" height="16" rx="2" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <rect x="742" y="96" width="20" height="44" rx="2" fill="#c92a2a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M960,334 L990,248 L1020,282 L1050,224 L1100,334 Z" fill="#ffffff" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <path d="M960,334 L1100,334 L1140,400 L1120,470 L1040,520 L960,490 L920,420 Z" fill="#a5d8ff" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" fill-opacity="0.8"/>
  <path d="M1050,224 L1065,262 L1052,300" fill="none" stroke="#d0e6fb" stroke-width="3" stroke-linejoin="round"/>
  <circle cx="170" cy="470" r="34" fill="url(#fy417h-ball)" stroke="#1f2933" stroke-width="3"/>
  <path d="M150,458 q8,-10 20,-8" fill="none" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"/>
  <circle cx="230" cy="420" r="8" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="244" cy="380" r="6" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="222" cy="346" r="5" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <circle cx="210" cy="500" r="5" fill="#eef5f9" stroke="#1f2933" stroke-width="2"/>
  <path d="M0,560 Q300,540 600,556 T1200,548 V600 H0 Z" fill="#d9b26a" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
</svg>

## Key idea

### A liquid pushes a body upwards
When a body is in a liquid or a gas, the surrounding substance presses on it from every side. The pressure is greater deeper down (chapter *Pressure and hydrostatic pressure*), so the force on the bottom surface of the body is greater than the force on its top surface. The forces on the sides cancel each other. What is left is an upward force, the **buoyant force** $\overline{F}_\text{buoyancy}$. The buoyant force is one of the forces acting on the body, like the weight $\overline{G}$, and it is caused by the liquid or gas around the body. When the liquid is at rest, the buoyant force points straight up. The figure shows the forces that hydrostatic pressure exerts on a submerged cube.

<svg data-fig="noste" viewBox="0 0 600 420" role="img" aria-label="A cube completely submerged in a container of water, and the pressure forces that the water exerts on it as red arrows; the length of an arrow is proportional to the depth. A short downward force acts on the top face and a longer upward force on the bottom face. On each side two arrows point towards the cube, the lower ones longer, and opposite arrows are equally long. Three arrows are drawn on the top face and on the bottom face. On the right, the buoyant force upwards: its length is the difference between one arrow of the bottom face and one arrow of the top face." style="max-width:100%;font-size:24px">
  <rect x="14" y="30" width="382" height="376" fill="#eef5f9"/>
  <rect x="14" y="56" width="382" height="350" fill="#a9d1f0"/>
  <line x1="14" y1="56" x2="396" y2="56" stroke="#2f74b5" stroke-width="3" stroke-linecap="butt"/>
  <path d="M14,30 V406 H396 V30" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <rect x="130" y="150" width="150" height="150" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="155" y1="116" x2="155" y2="135" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M155,150 L148,134 L162,134 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="155" y1="388" x2="155" y2="315" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M155,300 L162,316 L148,316 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="205" y1="116" x2="205" y2="135" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M205,150 L198,134 L212,134 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="205" y1="388" x2="205" y2="315" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M205,300 L212,316 L198,316 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="255" y1="116" x2="255" y2="135" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M255,150 L248,134 L262,134 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="255" y1="388" x2="255" y2="315" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M255,300 L262,316 L248,316 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="83.5" y1="185" x2="115" y2="185" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M130,185 L114,192 L114,178 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="326.5" y1="185" x2="295" y2="185" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M280,185 L296,178 L296,192 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="55" y1="265" x2="115" y2="265" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M130,265 L114,272 L114,258 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <line x1="355" y1="265" x2="295" y2="265" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M280,265 L296,258 L296,272 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="284" y="109.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{top}$</div></foreignObject>
  <foreignObject x="284" y="325.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{bottom}$</div></foreignObject>
  <foreignObject x="24" y="63.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{water surface}$</div></foreignObject>
  <foreignObject x="456.5" y="135.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{total:}$</div></foreignObject>
  <line x1="498" y1="278" x2="498" y2="241" stroke="#c92a2a" stroke-width="5" stroke-linecap="butt"/>
  <path d="M498,224 L506,242 L490,242 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="431.5" y="183.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{buoyancy}$</div></foreignObject>
  <foreignObject x="431.5" y="297.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{side forces}$</div></foreignObject>
  <foreignObject x="438" y="327.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{cancel out}$</div></foreignObject>
</svg>

### Archimedes' principle
According to **Archimedes' principle**, a body immersed in a liquid or a gas is acted on by a buoyant force whose magnitude is the weight of the liquid or gas that the body displaces. The displaced liquid is the liquid whose place is taken by the part of the body that is inside the liquid. The reason: if the body were replaced by a lump of liquid of the same size, the lump would stay in place, because the liquid around it would support its weight. The surrounding liquid pushes the body with the same force, whatever substance the body is made of. So the buoyant force depends neither on the substance of the body nor on its weight, but on how large a volume the body displaces.

### Sinks, floats or rises
Besides the weight and the buoyant force, a body in a liquid may be acted on by a string or the bottom, and a moving body also by the resistance of the liquid. The force diagrams of the figure below show the situation just after release, when the resistance is still almost zero. The motion of the body depends on which of the forces is greater. For a body released from rest: if the buoyant force is smaller than the weight, the body sinks. If it is greater than the weight, a body completely under water rises towards the surface. If the two are equal, a completely submerged body stays where it is; its average density equals that of the liquid. The forces set the direction of the acceleration, not always the direction of the motion at that instant. Once at the surface, the body sticks partly out of the water, so the displaced volume and the buoyant force decrease. When the buoyant force equals the weight, the body **floats** at rest, partly submerged.

<svg data-fig="ydin" viewBox="0 0 600 450" role="img" aria-label="Three situations in water, forces to scale. At the top a vessel of water and a body, below the free-body diagram of the body, in which the body is a rectangle. On the left an aluminium body, smaller than the wooden body, is completely under water: a blue velocity arrow down, the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, about 37 per cent of the weight, and an orange acceleration arrow down. In the middle a wooden body floats partly under water at rest: the weight down and the buoyant force up, equally long, the acceleration is zero. On the right a released wooden body is completely under water near the bottom: just after the release the buoyant force up is longer than the weight (the density of wood is 600 kg/m³), and an orange acceleration arrow points up." style="max-width:100%;font-size:30px">
  <defs><linearGradient id="fy417-t0" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient><linearGradient id="fy417-t200" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient><linearGradient id="fy417-t400" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient></defs>
  <line x1="14" y1="190" x2="586" y2="190" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <line x1="200" y1="36" x2="200" y2="440" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 6"/>
  <line x1="400" y1="36" x2="400" y2="440" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 6"/>
  <foreignObject x="61" y="7.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{sinks}$</div></foreignObject>
  <rect x="10" y="44" width="130" height="124" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="11" y="78" width="127.5" height="89" fill="url(#fy417-t0)" stroke="none" stroke-width="0"/>
  <line x1="11" y1="78" x2="139" y2="78" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <path d="M10,44 V168 H140 V44" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="57" y="96" width="36" height="36" rx="2" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="62" y1="102" x2="88" y2="102" stroke="#ffffff" stroke-width="2" stroke-linecap="butt"/>
  <line x1="148" y1="90" x2="148" y2="138" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M141.5,127 L148,140 L154.5,127" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="156" y="97" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <rect x="64" y="242" width="64" height="40" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="96" y1="262" x2="96" y2="325" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M96,342 L88,324 L104,324 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="136.5" y="324.5" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="72" y1="311.5" x2="72" y2="299" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M72,282 L80,300 L64,300 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="-5.5" y="362" width="143" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{F}_\text{buoyancy}$</div></foreignObject>
  <line x1="160" y1="236" x2="160" y2="274" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M153.5,263 L160,276 L166.5,263" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="140.5" y="276" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="6" y="406" width="180" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$F_\text{buoyancy} < G$</div></foreignObject>
  <foreignObject x="254.5" y="7.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{floats}$</div></foreignObject>
  <rect x="210" y="44" width="130" height="124" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="211" y="78" width="127.5" height="89" fill="url(#fy417-t200)" stroke="none" stroke-width="0"/>
  <line x1="211" y1="78" x2="339" y2="78" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <path d="M210,44 V168 H340 V44" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="250" y="58" width="50" height="50" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M254,70.5 q12.5,-4 25,0 t17,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M254,83 q12.5,-4 25,0 t17,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M254,95.5 q12.5,-4 25,0 t17,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <rect x="264" y="242" width="64" height="40" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="296" y1="262" x2="296" y2="293" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M296,310 L288,292 L304,292 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="322.5" y="292.5" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="272" y1="330" x2="272" y2="299" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M272,282 L280,300 L264,300 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="190.5" y="336.5" width="143" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{F}_\text{buoyancy}$</div></foreignObject>
  <foreignObject x="332.5" y="196" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px;color:#6b7480">$a = 0$</div></foreignObject>
  <foreignObject x="206" y="406" width="180" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$F_\text{buoyancy} = G$</div></foreignObject>
  <foreignObject x="461" y="7.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{rises}$</div></foreignObject>
  <rect x="410" y="44" width="130" height="124" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="411" y="78" width="127.5" height="89" fill="url(#fy417-t400)" stroke="none" stroke-width="0"/>
  <line x1="411" y1="78" x2="539" y2="78" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <path d="M410,44 V168 H540 V44" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="450" y="114" width="50" height="50" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M454,126.5 q12.5,-4 25,0 t17,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M454,139 q12.5,-4 25,0 t17,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M454,151.5 q12.5,-4 25,0 t17,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <line x1="548" y1="150" x2="548" y2="140" stroke="#1971c2" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M554.5,151 L548,138 L541.5,151" fill="none" stroke="#1971c2" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="556" y="126" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <rect x="464" y="242" width="64" height="40" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="496" y1="262" x2="496" y2="293" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M496,310 L488,292 L504,292 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="522.5" y="292.5" width="35" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="472" y1="362" x2="472" y2="299" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M472,282 L480,300 L464,300 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="390.5" y="368.5" width="143" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px;color:#c92a2a">$\overline{F}_\text{buoyancy}$</div></foreignObject>
  <line x1="560" y1="266" x2="560" y2="232" stroke="#e8590c" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M566.5,243 L560,230 L553.5,243" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="540.5" y="186" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px;color:#e8590c">$\overline{a}$</div></foreignObject>
  <foreignObject x="406" y="406" width="180" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$F_\text{buoyancy} > G$</div></foreignObject>
</svg>

```pysahdy
All that is known about a body completely under water is that its volume is $1.0\,\text{dm}^3$. Can its buoyant force be worked out?
---
Yes: the buoyant force is the weight of $1.0\,\text{dm}^3$ of water, about $9.8\,\text{N}$, whatever the substance of the body. The weight of the body is not needed, but it decides whether the body sinks.
```

## Formula: Archimedes' principle
The buoyant force is the weight of the displaced liquid. Its mass is the density times the displaced volume, and the weight is the mass times $g$:
```latex
\begin{aligned}
F_\text{buoyancy} &= G_\text{disp} \\
&= m_\text{disp}\,g \\
&= \rho_\text{liquid}\,V_\text{disp}\,g
\end{aligned}
```
where $F_\text{buoyancy}$ is the buoyant force ($\text{N}$), $\rho_\text{liquid}$ the density of the liquid or gas ($\text{kg/m}^3$), $V_\text{disp}$ the displaced volume, that is, the volume of the part of the body inside the liquid ($\text{m}^3$), and $g = 9.81\,\text{m/s}^2$. The density of water is $1000\,\text{kg/m}^3$, of sea water $1.02 \cdot 10^3\,\text{kg/m}^3$ and of air $1.29\,\text{kg/m}^3$.

### A floating body
When a body floats at rest, the net force is zero, so the buoyant force equals the weight. The weight of the body is its density times its volume times $g$. When these are set equal, $g$ cancels:
```latex
\begin{aligned}
&F_\text{buoyancy} = G \\
&\rho_\text{liquid}\,V_\text{disp}\,g = \rho_\text{body}\,V\,g \\
&\frac{V_\text{disp}}{V} = \frac{\rho_\text{body}}{\rho_\text{liquid}}
\end{aligned}
```
So the fraction of the volume of the body that is under water is given by the ratio of the densities of the body and the liquid. The body in the figure is wood with a density of $600\,\text{kg/m}^3$, so $60\,\%$ of its volume is under water. Floating is possible only if the density of the body is smaller than the density of the liquid, because the fraction cannot be more than $1$.

<svg data-fig="kaava" viewBox="0 0 600 370" role="img" aria-label="On the left a vessel of water in which a cube with a density of 600 kg/m³ floats: 60 per cent of the height of the cube is below the water surface, to scale. A vertical dimension line on the left of the cube marks the whole volume V of the cube, and one on the right marks the part under water, V_disp. On the right the free-body diagram of the cube: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. Below, the equation V_disp/V = ρ_body/ρ_liquid = 0.60." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy417-kaava-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient></defs>
  <rect x="100" y="40" width="210" height="250" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="101" y="120" width="207.5" height="169" fill="url(#fy417-kaava-w)" stroke="none" stroke-width="0"/>
  <line x1="101" y1="120" x2="309" y2="120" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <path d="M100,40 V290 H310 V40" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="155" y="80" width="100" height="100" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M159,105 q25,-4 50,0 t42,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M159,130 q25,-4 50,0 t42,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M159,155 q25,-4 50,0 t42,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <line x1="70" y1="80" x2="70" y2="180" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="80" x2="78" y2="80" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="62" y1="180" x2="78" y2="180" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="30" y="115.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$V$</div></foreignObject>
  <line x1="335" y1="120" x2="335" y2="180" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="327" y1="120" x2="343" y2="120" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="327" y1="180" x2="343" y2="180" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="350" y="135.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$V_\text{disp}$</div></foreignObject>
  <foreignObject x="88.5" y="297" width="233" height="58" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\dfrac{V_\text{disp}}{V} = \dfrac{\rho_\text{body}}{\rho_\text{liquid}} = 0.60$</div></foreignObject>
  <rect x="458" y="125" width="84" height="50" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="500" y1="150" x2="500" y2="233" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M500,250 L492,232 L508,232 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="507.5" y="233.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="476" y1="275" x2="476" y2="192" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M476,175 L484,193 L468,193 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="375.5" y="280.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{buoyancy}$</div></foreignObject>
  <foreignObject x="427.5" y="311.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$F_\text{buoyancy} = G$</div></foreignObject>
</svg>

### A submerged body
When a body is completely inside a liquid, $V_\text{disp} = V$ and the buoyant force is $\rho_\text{liquid} V g$. The buoyant force does not depend on the depth as long as the density of the liquid, the displaced volume and $g$ stay the same. If the body is at rest hanging on a string, the string and the buoyant force act upwards and the weight downwards: $T + F_\text{buoyancy} = G$. So a spring scale shows a reading smaller than the weight. If the body is released, the equation of motion at the moment of release, when the resistance of the liquid is still zero, is $F_\text{buoyancy} - G = ma$ with the positive direction up: a body denser than the liquid sinks and a less dense one rises. The equation ignores the motion of the surrounding liquid. In reality the acceleration is smaller, because some of the liquid must also be set in motion.

### Buoyant force in air
Air is a gas, so it also produces a buoyant force $\rho_\text{air} V g$ on every body. The buoyant force on the volume of $0.070\,\text{m}^3$ of a person is only about $0.9\,\text{N}$, while the weight of the person is about $690\,\text{N}$, so it goes unnoticed. In a helium balloon the buoyant force is greater than the weight of the balloon and the helium together, and the balloon rises. If the balloon is pressed against the ceiling, the ceiling pushes it down with the normal force $\overline{N}$, and in equilibrium $F_\text{buoyancy} = G + N$.

### Why does a steel ship float?
Steel is denser than water, but the hull of a ship is hollow and full of air. The ship displaces such a large volume of water that the weight of that water equals the weight of the ship with its cargo. The mean density of the ship, that is, its mass divided by the whole volume of the hull including the air spaces, is smaller than the density of water. A steel ball is solid and its density is greater than that of water, so it sinks.

## Worked example
A wooden cube with a side of $10.0\,\text{cm}$ and a mass of $0.640\,\text{kg}$ floats at rest in water. What fraction of the volume of the cube is under water, and how deep is the bottom surface of the cube below the surface of the water?

<!-- vaihe -->

**Knowns and unknown.** $m = 0.640\,\text{kg}$, side $L = 10.0\,\text{cm}$, from the table the density of water $\rho = 1000\,\text{kg/m}^3$ and $g = 9.81\,\text{m/s}^2$.

We want the fraction $\tfrac{V_\text{disp}}{V}$ and the depth $h$.

<!-- vaihe -->

**Principle.** We choose the cube as the body. The Earth (weight) and the water (buoyant force) act on it. The cube is at rest, so by Newton's second law the net force is zero. The cube floats, so only a part of it is under water, and by Archimedes' principle the buoyant force is the weight of the displaced water.

<!-- vaihe -->

**Free-body diagram.** In the free-body diagram the cube is a rectangle. The weight $\overline{G}$ starts from the centre downwards and the buoyant force $\overline{F}_\text{buoyancy}$ pointing up and ending at the bottom surface, and the cube is at rest, so the arrows are equally long. The positive direction is up.

<svg data-fig="esimerkki" viewBox="0 0 600 300" role="img" aria-label="The free-body diagram of the floating cube of the example, the cube as a rectangle: the weight G from the centre down and the buoyant force F_buoyancy pointing up and ending at the bottom surface, equally long. On the right a small arrow y pointing up: the positive direction is up." style="max-width:100%;font-size:24px">
  <rect x="245" y="88" width="90" height="44" fill="#f6f1e6" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="290" y1="110" x2="290" y2="168.5" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M290,185.5 L282,167.5 L298,167.5 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="299.5" y="167" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <line x1="264" y1="207.5" x2="264" y2="149" stroke="#c92a2a" stroke-width="4" stroke-linecap="butt"/>
  <path d="M264,132 L272,150 L256,150 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="163.5" y="219" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{buoyancy}$</div></foreignObject>
  <line x1="470" y1="190" x2="470" y2="133" stroke="#6b7480" stroke-width="2" stroke-linecap="butt"/>
  <path d="M470,124 L474.5,134 L465.5,134 Z" fill="#6b7480" stroke-linejoin="round"/>
  <foreignObject x="460" y="91.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$y$</div></foreignObject>
</svg>

<!-- vaihe -->

**Formula solved.** From the diagram we write the net force and solve the displaced volume, the fraction and the depth:
```latex
\begin{aligned}
&F_\text{buoyancy} - G = 0 \\
&\rho g V_\text{disp} = mg \\
&V_\text{disp} = \frac{m}{\rho} \\
&\frac{V_\text{disp}}{V} = \frac{m}{\rho L^3} \\
&h = \frac{V_\text{disp}}{L^2}
\end{aligned}
```

<!-- vaihe -->

**Unit conversions.** The side is converted into metres: $L = 10.0\,\text{cm} = 10.0 \cdot 0.01\,\text{m} = 0.100\,\text{m}$. The volume of the cube is $V = L^3 = (0.100\,\text{m})^3 = 1.00 \cdot 10^{-3}\,\text{m}^3$.

<!-- vaihe -->

**Substitution.** We calculate the displaced volume, the fraction and the depth:
```latex
\begin{aligned}
V_\text{disp} &= \frac{m}{\rho} \\
&= \frac{0.640\,\text{kg}}{1000\,\text{kg/m}^3} \\
&= 6.40 \cdot 10^{-4}\,\text{m}^3 \\
\frac{V_\text{disp}}{V} &= \frac{V_\text{disp}}{L^3} \\
&= \frac{6.40 \cdot 10^{-4}\,\text{m}^3}{1.00 \cdot 10^{-3}\,\text{m}^3} \\
&= 0.640 \\
h &= \frac{V_\text{disp}}{L^2} \\
&= \frac{6.40 \cdot 10^{-4}\,\text{m}^3}{(0.100\,\text{m})^2} \\
&= 0.0640\,\text{m}
\end{aligned}
```

<!-- vaihe -->

**Result.** $64.0\,\%$ of the volume of the cube is under water, and the bottom surface is at a depth of $h = 6.40\,\text{cm}$. The results have three significant figures, like the mass $0.640\,\text{kg}$ and the side $10.0\,\text{cm}$.

<svg data-fig="esimerkki-tulos" viewBox="0 0 600 320" role="img" aria-label="Situation picture to scale: a wooden cube with a side of 10.0 centimetres floats in a vessel of water. 64.0 per cent of the height of the cube is below the water surface, and the dimension h shows the depth of the bottom surface of the cube below the water surface. On the right the results: h = 6.40 cm and the fraction of the volume under water 0.640." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy417-ext-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9d1f0"/><stop offset="1" stop-color="#2f74b5"/></linearGradient></defs>
  <rect x="40" y="30" width="260" height="270" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="41" y="130" width="257.5" height="169" fill="url(#fy417-ext-w)" stroke="none" stroke-width="0"/>
  <line x1="41" y1="130" x2="299" y2="130" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <path d="M40,30 V300 H300 V30" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="108" y="85" width="125" height="125" fill="#d9b26a" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M112,116 q31,-4 62.5,0 t54.5,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M112,147.5 q31,-4 62.5,0 t54.5,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M112,179 q31,-4 62.5,0 t54.5,0" fill="none" stroke="#a97a35" stroke-width="1.5" stroke-linejoin="round"/>
  <line x1="262" y1="130" x2="262" y2="210" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="255" y1="130" x2="269" y2="130" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="255" y1="210" x2="269" y2="210" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="274" y="155.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$h$</div></foreignObject>
  <foreignObject x="400" y="115.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$h = 6.40\,\text{cm}$</div></foreignObject>
  <foreignObject x="387.5" y="186" width="145" height="58" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\dfrac{V_\text{disp}}{V} = 0.640$</div></foreignObject>
</svg>

<!-- vaihe -->

**Reasonableness.** The density of the cube is $\rho_\text{body} = 0.640\,\text{kg} : (1.00 \cdot 10^{-3}\,\text{m}^3) = 640\,\text{kg/m}^3$, which is smaller than the density of water, so the cube should indeed float. The ratio of the densities $640 : 1000 = 0.640$ is the same as the fraction. Because the cube has a uniform cross-section, the fraction of the volume equals the fraction of the height: $0.640 \cdot 10.0\,\text{cm} = 6.40\,\text{cm}$.

## Common misconception
It is often thought that a light body floats and a heavy one sinks. What decides, however, is the density: a big ship is enormously heavy but floats, and a small steel ball sinks. Another mistake is to think that the buoyant force is greater deeper down. When a body is completely in the liquid, the buoyant force does not change with depth, because the displaced volume stays the same. A third mistake is to claim that no buoyant force acts on a sinking body. The reading of a spring scale in water is smaller than in air, even if the body sinks. A fourth mistake is to always write $F_\text{buoyancy} = G$: the buoyant force equals the weight only when the body has no vertical acceleration and no other vertical force (a string, a rod or the bottom) acts on it, as for a floating body.

## Summary
- The buoyant force $\overline{F}_\text{buoyancy}$ is the force that a liquid or gas exerts on a body. In a liquid at rest it points straight up, and it arises because pressure increases with depth.
- Archimedes' principle: the buoyant force equals the weight of the displaced liquid or gas, $F_\text{buoyancy} = \rho_\text{liquid} V_\text{disp} g$. It does not depend on the substance of the body, nor on the depth when the body is completely in the liquid and the density of the liquid and $g$ are constant.
- A body sinks if the buoyant force is smaller than the weight and rises if it is greater. A floating body is at rest partly submerged, and then $F_\text{buoyancy} = G$.
- For a floating body $\tfrac{V_\text{disp}}{V} = \tfrac{\rho_\text{body}}{\rho_\text{liquid}}$. A body floats only if its density is smaller than the density of the liquid; the mean density of a ship is small because the hull is hollow.
- In a free-body diagram the weight points down and the buoyant force up. The buoyant force is calculated from the density of the liquid, not of the body, and it exists in air too.

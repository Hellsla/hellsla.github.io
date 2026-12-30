# Lenz's law and eddy currents

> **Why** does a strong magnet take several seconds to fall through a copper tube, although copper is not magnetic and an ordinary object falls the same distance in less than a second?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: on a laboratory bench a vertical copper tube stands in a stand, with a transparent plastic tube beside it. A small magnet is just emerging from the lower end of the copper tube above a soft pad. On the bench is a stopwatch showing that several seconds have passed." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy7/fy7-6-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

### The induced current opposes the change
In the chapter *Electromagnetic induction*, an induced current appeared in a closed conducting loop whenever the magnetic flux through the loop changed. The direction of the current follows one rule, **Lenz's law**: *the direction of the induced current is always such that its own magnetic field opposes the change that induces the current.* When the north pole of a magnet is pushed towards a copper ring, the flux through the ring increases. The induced current in the ring turns the ring into a small magnet whose side facing the magnet is a north pole, so the ring repels the approaching magnet. When the magnet is pulled away, the flux decreases. Now the current circulates in the other direction, the side of the ring facing the magnet is a south pole, and the ring attracts the magnet back. In both cases the force of the ring opposes the motion of the magnet.

<svg data-fig="ring" viewBox="0 0 600 360" role="img" aria-label="Two schematic diagrams, not to scale. The copper ring is cut in the plane of the paper, so the cross-sections of its upper and lower edges are visible. On the left a magnet moves towards the ring, north pole first. The induced current in the ring flows into the paper in the upper edge and out of the paper in the lower edge, and its magnetic field at the centre of the ring points to the left, towards the magnet: the side of the ring facing the magnet is a north pole, and the ring repels the magnet. The force on the magnet points to the left, against the motion. On the right the magnet moves away from the ring. The current is in the opposite direction, the field of the ring points to the right, the side facing the magnet is a south pole, and the ring attracts the magnet back. The force points to the right, again against the motion." style="max-width:100%;font-size:24px">
  <image href="pics/fy7/fy7-6-ring.webp" x="0" y="0" width="600" height="368.8" preserveAspectRatio="none"/>
  <foreignObject x="30" y="13.5" width="240" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{magnet approaching}$</div></foreignObject>
  <foreignObject x="330" y="13.5" width="240" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{magnet moving away}$</div></foreignObject>
  <foreignObject x="44" y="167.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{S}$</div></foreignObject>
  <foreignObject x="100" y="167.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{N}$</div></foreignObject>
  <foreignObject x="240" y="71.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="145" y="197.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}_\text{ind}$</div></foreignObject>
  <foreignObject x="172" y="137.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{N}$</div></foreignObject>
  <foreignObject x="124" y="125.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="28" y="211.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="65" y="315.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{ring repels}$</div></foreignObject>
  <foreignObject x="344" y="167.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{S}$</div></foreignObject>
  <foreignObject x="400" y="167.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{N}$</div></foreignObject>
  <foreignObject x="540" y="71.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="445" y="197.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}_\text{ind}$</div></foreignObject>
  <foreignObject x="472" y="137.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{S}$</div></foreignObject>
  <foreignObject x="414" y="125.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="403" y="211.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="365" y="315.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{ring attracts}$</div></foreignObject>
</svg>

```pysahdy
The S pole of a magnet is pushed towards a copper ring. What kind of pole is the side of the ring facing the magnet, and why?
---
The side of the ring facing the magnet is an S pole. The flux through the ring increases, and the field of the induced current opposes the increase, so the ring repels the magnet.
```

### The direction of the induced current in three steps
When there is no magnet nearby whose poles could be compared, the direction of the current is deduced from the flux. The example is the rod of the chapter *Electromagnetic induction* that slides to the right on rails. The left ends of the rails are connected by a resistor, and the magnetic field points into the page.

1. **The flux and its change.** A flux into the page passes through the loop bounded by the rails, the resistor and the rod. The area of the loop grows, so the flux grows.
2. **The direction of the field of the induced current.** By Lenz's law the field of the induced current opposes the growth, so inside the loop it points out of the page.
3. **The direction of the current.** The right-hand rule of the chapter *Magnetic field of a wire and a coil*: when the thumb points inside the loop in the direction of the field, that is out of the page, the curled fingers go round in the direction of the current. The current goes round the loop anticlockwise, so in the rod it flows upwards.

The result agrees with the force: in a field pointing into the page, a current flowing upwards experiences a force to the left (chapter *Force on a current-carrying wire: the electric motor and the loudspeaker*), that is, against the motion. If the flux decreased, the field of the induced current would point in the same direction as the original field, and the current would go round the other way.

<svg data-fig="induktio" viewBox="0 0 600 816" role="img" aria-label="Three pictures one above the other. In each, horizontal rails whose left ends are joined by a resistor, and a rod sliding to the right on the rails; the magnetic field B points into the page. In the first the area of the loop grows, so the flux into the page grows. In the second the field of the induced current points out of the page inside the loop and opposes the growth of the flux. In the third the current goes anticlockwise round the loop, that is upwards in the rod, and a force to the left, against the motion, acts on the rod." style="max-width:100%;font-size:24px">
  <foreignObject x="12" y="3.5" width="286" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$1.\ \text{Flux into the page grows}$</div></foreignObject>
  <rect x="90" y="76" width="300" height="130" fill="#e7f0fb"/>
  <line x1="142" y1="102" x2="158" y2="118" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="118" x2="158" y2="102" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="164" x2="158" y2="180" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="180" x2="158" y2="164" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="102" x2="248" y2="118" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="118" x2="248" y2="102" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="164" x2="248" y2="180" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="180" x2="248" y2="164" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="102" x2="338" y2="118" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="118" x2="338" y2="102" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="164" x2="338" y2="180" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="180" x2="338" y2="164" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="102" x2="498" y2="118" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="118" x2="498" y2="102" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="164" x2="498" y2="180" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="180" x2="498" y2="164" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="102" x2="558" y2="118" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="118" x2="558" y2="102" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="164" x2="558" y2="180" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="180" x2="558" y2="164" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="90" y1="76" x2="580" y2="76" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="90" y1="206" x2="580" y2="206" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="90" y1="76" x2="90" y2="206" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <rect x="77" y="111" width="26" height="60" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="48" y="126.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$R$</div></foreignObject>
  <rect x="383" y="62" width="14" height="158" rx="3" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="397" y1="141" x2="431" y2="141" stroke="#1971c2" stroke-width="5" stroke-linecap="butt"/>
  <path d="M448,141 L430,149 L430,133 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="452" y="126.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{v}$</span></div></foreignObject>
  <line x1="16" y1="48" x2="32" y2="64" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="16" y1="64" x2="32" y2="48" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <foreignObject x="40" y="41.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\overline{B}\ \text{in}$</div></foreignObject>
  <foreignObject x="196.5" y="126.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\Phi\ \text{grows}$</div></foreignObject>
  <line x1="12" y1="234" x2="588" y2="234" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <foreignObject x="12" y="253.5" width="424" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$2.\ \text{Field of the induced current opposes}$</div></foreignObject>
  <rect x="90" y="326" width="300" height="130" fill="#f0ecfd"/>
  <line x1="142" y1="352" x2="158" y2="368" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="368" x2="158" y2="352" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="414" x2="158" y2="430" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="430" x2="158" y2="414" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="352" x2="248" y2="368" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="368" x2="248" y2="352" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="414" x2="248" y2="430" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="232" y1="430" x2="248" y2="414" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="352" x2="338" y2="368" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="368" x2="338" y2="352" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="414" x2="338" y2="430" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="322" y1="430" x2="338" y2="414" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="352" x2="498" y2="368" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="368" x2="498" y2="352" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="414" x2="498" y2="430" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="430" x2="498" y2="414" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="352" x2="558" y2="368" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="368" x2="558" y2="352" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="414" x2="558" y2="430" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="430" x2="558" y2="414" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <circle cx="188" cy="360" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="188" cy="360" r="4" fill="#7048e8"/>
  <circle cx="188" cy="422" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="188" cy="422" r="4" fill="#7048e8"/>
  <circle cx="278" cy="360" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="278" cy="360" r="4" fill="#7048e8"/>
  <circle cx="278" cy="422" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="278" cy="422" r="4" fill="#7048e8"/>
  <circle cx="368" cy="360" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="368" cy="360" r="4" fill="#7048e8"/>
  <circle cx="368" cy="422" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="368" cy="422" r="4" fill="#7048e8"/>
  <line x1="90" y1="326" x2="580" y2="326" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="90" y1="456" x2="580" y2="456" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="90" y1="326" x2="90" y2="456" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <rect x="77" y="361" width="26" height="60" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="48" y="376.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$R$</div></foreignObject>
  <rect x="383" y="312" width="14" height="158" rx="3" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <line x1="397" y1="391" x2="431" y2="391" stroke="#1971c2" stroke-width="5" stroke-linecap="butt"/>
  <path d="M448,391 L430,399 L430,383 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="452" y="376.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{v}$</span></div></foreignObject>
  <circle cx="24" cy="306" r="12" fill="#ffffff" stroke="#7048e8" stroke-width="2.5"/>
  <circle cx="24" cy="306" r="4" fill="#7048e8"/>
  <foreignObject x="44" y="291.5" width="112" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$\overline{B}_\text{ind}\ \text{out}$</div></foreignObject>
  <line x1="12" y1="484" x2="588" y2="484" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <foreignObject x="12" y="503.5" width="474" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$3.\ \text{Current anticlockwise, force to the left}$</div></foreignObject>
  <rect x="90" y="576" width="300" height="130" fill="#e7f0fb"/>
  <line x1="142" y1="602" x2="158" y2="618" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="618" x2="158" y2="602" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="664" x2="158" y2="680" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="142" y1="680" x2="158" y2="664" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="602" x2="498" y2="618" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="618" x2="498" y2="602" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="664" x2="498" y2="680" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="482" y1="680" x2="498" y2="664" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="602" x2="558" y2="618" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="618" x2="558" y2="602" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="664" x2="558" y2="680" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="542" y1="680" x2="558" y2="664" stroke="#6b7480" stroke-width="3" stroke-linecap="butt"/>
  <line x1="90" y1="576" x2="580" y2="576" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="90" y1="706" x2="580" y2="706" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="90" y1="576" x2="90" y2="706" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <rect x="77" y="611" width="26" height="60" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="48" y="626.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$R$</div></foreignObject>
  <rect x="383" y="562" width="14" height="158" rx="3" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <path d="M226,576 L254,565 L254,587 Z" fill="#7048e8" stroke-linejoin="round"/>
  <path d="M254,706 L226,717 L226,695 Z" fill="#7048e8" stroke-linejoin="round"/>
  <path d="M90,704 L79,676 L101,676 Z" fill="#7048e8" stroke-linejoin="round"/>
  <path d="M390,586 L401,614 L379,614 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="230" y="585.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <line x1="397" y1="622" x2="431" y2="622" stroke="#1971c2" stroke-width="5" stroke-linecap="butt"/>
  <path d="M448,622 L430,630 L430,614 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="452" y="607.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{v}$</span></div></foreignObject>
  <line x1="383" y1="660" x2="301" y2="660" stroke="#c92a2a" stroke-width="6" stroke-linecap="butt"/>
  <path d="M282,660 L302,651 L302,669 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="243" y="645.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#c92a2a"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{F}$</span></div></foreignObject>
  <foreignObject x="102.5" y="735.5" width="395" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{Current: right hand, curled fingers}$</div></foreignObject>
  <foreignObject x="152.5" y="775.5" width="295" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{Force: right hand held flat}$</div></foreignObject>
</svg>

### Lenz's law is conservation of energy
Why could the induced current not help the change? If an approaching magnet pulled the ring towards itself, the magnet would accelerate towards the ring, the flux would change ever faster, the induced current would grow and the pull would strengthen. The kinetic energy of the magnet and the electrical energy of the ring would both increase without anyone doing work: a perpetual motion machine would produce energy from nothing. Conservation of energy rules this out. So the magnet has to be moved by a force that does work against the opposing force of the ring, and this work is what is converted into the electrical energy of the induced current. The current heats the conductor, so the energy ends up as internal energy of the conductor.

### Eddy currents
An induced current does not need a separate conducting loop. When the magnetic flux changes in a solid piece of metal, such as a plate or the wall of a tube, closed current loops, **eddy currents**, appear in the metal. In a copper tube, the flux through the cross-section below a falling magnet increases and above it decreases. By Lenz's law the eddy current below repels the magnet and the one above attracts it, so both brake the fall. The eddy currents are the greater, the faster the magnet moves, so the braking force also grows with the speed. When the braking force has grown equal to the weight of the magnet, the net force is zero and the magnet falls at a steady speed. No currents appear in a plastic tube, because plastic does not conduct electricity, and a copper tube does not brake a non-magnetised steel object, because its motion does not change the flux through the tube.

<svg data-fig="tube" viewBox="0 0 600 380" role="img" aria-label="Schematic diagram, not to scale. On the left, a vertical copper tube cut lengthwise, with a magnet falling inside it, north pole downwards. Below the magnet an eddy current circulates in the wall of the tube; it flows into the paper in the right wall and out of the paper in the left wall, and its field points upwards, towards the magnet. Above the magnet the eddy current circulates in the opposite direction, and its field points downwards. The weight acts on the magnet downwards and an equally large braking force upwards, and its velocity points downwards. On the right, the lower eddy-current ring seen from above: the current circulates anticlockwise, and at the centre of the ring the field points towards the viewer, that is, upwards." style="max-width:100%;font-size:24px">
  <image href="pics/fy7/fy7-6-tube.webp" x="0" y="0" width="600" height="388.8" preserveAspectRatio="none"/>
  <foreignObject x="140" y="156.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{S}$</div></foreignObject>
  <foreignObject x="140" y="194.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{N}$</div></foreignObject>
  <foreignObject x="70" y="257.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="70" y="93.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="12" y="287.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}_\text{ind}$</div></foreignObject>
  <foreignObject x="206" y="225.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{G}$</div></foreignObject>
  <foreignObject x="206" y="125.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{j}$</div></foreignObject>
  <foreignObject x="296" y="197.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="544" y="265.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$I$</div></foreignObject>
  <foreignObject x="436" y="217.5" width="60" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}_\text{ind}$</div></foreignObject>
  <foreignObject x="341" y="31.5" width="250" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{lower ring from above}$</div></foreignObject>
</svg>

<figure class="unit-photo"><img src="pics/fy7/eddy-current-brake.webp" alt="A grey axle with a large round metal disc around it; next to the disc is a box-like brake unit with cables and connectors."><figcaption>An eddy current brake on a train. Next to a metal disc that turns with the axle there are electromagnets. When the brake is applied, the magnetic field induces eddy currents in the disc, which by Lenz's law oppose the rotation. Kinetic energy turns into internal energy of the disc without brake pads wearing out.</figcaption></figure>

```pysahdy
The speed of a magnet falling in a copper tube increases. What happens to the braking force, and why?
---
The braking force increases. The greater the speed, the greater the eddy currents, and the more strongly they brake.
```

### The eddy-current brake, the induction hob and the metal detector
In an **induction brake**, or eddy-current brake, a metal plate or rail moves in a magnetic field, and the eddy currents brake the motion. Copper or aluminium plates fixed under a roller-coaster car pass between strong magnets on the track, and in trains the electromagnets of the brake are close to the rail. The brake does not wear out, because nothing rubs, and at ordinary speeds it brakes the more strongly, the greater the speed. Near standstill the braking weakens, so a conventional brake is needed for the final stop. In an induction hob, the alternating current in a coil under the glass changes the magnetic field tens of thousands of times a second, and eddy currents heat the base of the pan. Glass does not conduct electricity, so it warms up only because of the hot pan. The coil of a metal detector produces an alternating field, and the field of the eddy currents in a piece of metal in the ground is detected in the coil of the detector.

### When eddy currents are a nuisance
Eddy currents always convert electrical energy into internal energy. In the iron core of a transformer or an electric motor, the magnetic field varies continuously, and in a solid core large eddy currents would circulate, heating the core and wasting energy. So the core is built from thin laminations with a non-conducting insulating layer between them. The eddy currents can circulate only inside each narrow lamination, so they stay small. The transformer is discussed further in the chapter *The transformer and the transmission of electrical energy*. The same idea shows in a copper tube with a lengthwise slit sawn in it: the slit cuts the currents that circulate around the tube, and the magnet falls much faster. Smaller eddy currents still circulate in the wall around the slit, so the braking does not disappear completely.

<svg data-fig="core" viewBox="0 0 600 340" role="img" aria-label="Two schematic diagrams of the cross-section of the iron core of a transformer, not to scale. The alternating magnetic field points along the core into the paper, shown by the green crosses. On the left a solid iron core: one large eddy-current loop circulates around the whole cross-section. On the right the core is built from thin laminations with an insulating layer between them: the eddy currents circulate only inside each narrow lamination, as small and weak loops." style="max-width:100%;font-size:24px">
  <image href="pics/fy7/fy7-6-core.webp" x="0" y="0" width="600" height="351.2" preserveAspectRatio="none"/>
  <foreignObject x="40" y="13.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{solid core}$</div></foreignObject>
  <foreignObject x="325" y="13.5" width="250" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{laminated core}$</div></foreignObject>
  <foreignObject x="50" y="295.5" width="200" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{large eddy current}$</div></foreignObject>
  <foreignObject x="355" y="295.5" width="190" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{insulated laminations}$</div></foreignObject>
  <foreignObject x="365" y="49.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}\ \text{into the page}$</div></foreignObject>
</svg>

## Formula: Lenz's law and energy
The minus sign in the law of induction from the chapter *Electromagnetic induction* is Lenz's law:
```kaavat
voltage induced in a coil :: e_\text{ka} = -N \frac{\Delta \Phi}{\Delta t}
```
where $e_\text{ka}$ is the average induced voltage (V) in the time interval $\Delta t$, $N$ the number of turns of the loop, $\Delta\Phi$ the change in magnetic flux (Wb) and $\Delta t$ the time taken by the change (s). When the flux changes steadily, the voltage is constant, and it is written simply $e$. The minus sign tells us that the field of the induced current opposes the change in flux. The magnitude is calculated without the sign, and the direction is deduced from Lenz's law.

Conservation of energy tells us where the energy of a falling magnet goes. When a magnet starting from rest falls a height $h$, its potential energy decreases by $mgh$. Part of it is converted into kinetic energy, and the rest, through the eddy currents, into internal energy $Q$ of the tube (air resistance and friction are ignored):
```latex
\begin{aligned}
&mgh = \tfrac{1}{2} m v^2 + Q \\
&Q = mgh - \tfrac{1}{2} m v^2
\end{aligned}
```
where $m$ is the mass of the magnet (kg), $g = 9.81\,\text{m/s}^2$, $h$ the height of the fall (m), $v$ the speed at the end (m/s) and $Q$ the energy converted into internal energy (J). When the magnet falls at a steady speed, the braking force $F$ equals the weight $mg$. During a time $\Delta t$ the force acts over a distance $v \Delta t$ and does work $F v \Delta t$, so the internal energy increases at the rate
```kaavat
instantaneous power :: P = F v
```
where $P$ is the power (W), $F$ the magnitude of the braking force (N) and $v$ the speed (m/s). The force acts against the motion, so $P$ is the absolute value of its mechanical power. The same formula holds for every eddy-current brake: the magnitude of the braking force times the speed is the power at which mechanical energy is converted into internal energy.

<svg data-fig="energy" viewBox="0 0 600 360" role="img" aria-label="Bar chart to scale: the energies when a 20 g magnet has fallen through a tube one metre long. In the plastic tube the decrease of 196 mJ in potential energy has been converted entirely into kinetic energy, and no internal energy is produced. In the copper tube the potential energy decreases by the same amount, but the kinetic energy is only 0.2 mJ, so little that the bar cannot be seen, and almost all of it, 196 mJ, has been converted into internal energy of the tube." style="max-width:100%;font-size:24px">
  <line x1="100" y1="227.5" x2="560" y2="227.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="175" x2="560" y2="175" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="122.5" x2="560" y2="122.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="70" x2="560" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="280" x2="574" y2="280" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M586,280 L573,286 L573,274 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="281" x2="100" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,44 L106,57 L94,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="93" y1="227.5" x2="100" y2="227.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="55" y="213" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="93" y1="175" x2="100" y2="175" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="160.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="93" y1="122.5" x2="100" y2="122.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="108" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="93" y1="70" x2="100" y2="70" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="55.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$200$</div></foreignObject>
  <foreignObject x="70" y="285.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="90" y="13.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$E\ (\text{mJ})$</div></foreignObject>
  <rect x="139.5" y="74" width="46" height="206" fill="#2b8a3e"/>
  <foreignObject x="140" y="287.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\Delta E_\text{p}$</div></foreignObject>
  <rect x="198.5" y="74" width="46" height="206" fill="#e8590c"/>
  <foreignObject x="205" y="287.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$E_\text{k}$</div></foreignObject>
  <foreignObject x="270.5" y="287.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$Q$</div></foreignObject>
  <foreignObject x="146.5" y="327.5" width="150" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{plastic tube}$</div></foreignObject>
  <rect x="363" y="74" width="46" height="206" fill="#2b8a3e"/>
  <foreignObject x="363.5" y="287.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#2b8a3e">$\Delta E_\text{p}$</div></foreignObject>
  <foreignObject x="428.5" y="287.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c">$E_\text{k}$</div></foreignObject>
  <rect x="481" y="74" width="46" height="206" fill="#c92a2a"/>
  <foreignObject x="494" y="287.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#c92a2a">$Q$</div></foreignObject>
  <foreignObject x="370" y="327.5" width="150" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{copper tube}$</div></foreignObject>
  <line x1="445" y1="276" x2="445" y2="217" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="5 4"/>
  <foreignObject x="403.5" y="192" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e8590c"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$0.2\,\text{mJ}$</span></div></foreignObject>
</svg>

```pysahdy
A magnet of mass $20\,\text{g}$ falls in a copper tube at a constant speed of $0.30\,\text{m/s}$. At what rate does the internal energy of the tube increase?
---
The braking force equals the weight: $F = mg = 0.020\,\text{kg}\cdot 9.81\,\text{m/s}^2 \approx 0.196\,\text{N}$. The power is $P = Fv \approx 0.196\,\text{N}\cdot 0.30\,\text{m/s} \approx 0.059\,\text{W}$.
```

## Worked example
A student drops a $25\,\text{g}$ neodymium magnet into a vertical copper tube $1.20\,\text{m}$ long and measures that the magnet emerges from the lower end of the tube after $8.0\,\text{s}$. The magnet falls at a steady speed for almost the whole distance. By how much does the internal energy of the tube increase during the fall?

<!-- vaihe -->

**Given and find.** The mass of the magnet is $m = 25\,\text{g}$, the length of the tube, which is the height of the fall, is $h = 1.20\,\text{m}$, the falling time is $t = 8.0\,\text{s}$ and $g = 9.81\,\text{m/s}^2$. We are asked for the increase $Q$ in the internal energy of the tube.

<!-- vaihe -->

**Principle.** Energy is conserved: the eddy currents convert the part of the decrease in potential energy that does not remain as kinetic energy of the magnet into internal energy of the tube. Air resistance is negligible at such a low speed. The speed is almost the same over the whole distance, so it is obtained from the distance and the time.

<!-- vaihe -->

**Formula solved.**
```latex
\begin{aligned}
&v = \frac{h}{t} \\
&Q = mgh - \tfrac{1}{2} m v^2
\end{aligned}
```

<!-- vaihe -->

**Unit conversions.** The mass in kilograms: $m = 25\,\text{g} = 25 \cdot 0.001\,\text{kg} = 0.025\,\text{kg}$. The other quantities are in SI units.

<!-- vaihe -->

**Substitution.** First calculate the speed and then the energy:
```latex
\begin{aligned}
&v = \frac{h}{t} \\
&= \frac{1.20\,\text{m}}{8.0\,\text{s}} \\
&= 0.15\,\text{m/s} \\[6pt]
&Q = mgh - \tfrac{1}{2} m v^2 \\
&= 0.025\,\text{kg} \cdot 9.81\,\text{m/s}^2 \cdot 1.20\,\text{m} \\
&\quad - \tfrac{1}{2} \cdot 0.025\,\text{kg} \cdot (0.15\,\text{m/s})^2 \\
&= 0.29430\,\text{J} - 0.00028\,\text{J} \\
&= 0.29402\,\text{J}
\end{aligned}
```

<!-- vaihe -->

**Result.** The internal energy of the tube increases by about $0.29\,\text{J}$. The result is given to two significant figures, like the mass $25\,\text{g}$ and the time $8.0\,\text{s}$.

<!-- vaihe -->

**Reasonableness.** Only about $0.1\,\%$ of the decrease in potential energy remains as kinetic energy, so almost all the energy heats the tube, as it should in a steady fall. If the mass of the tube is $0.30\,\text{kg}$, the specific heat capacity of copper, $385\,\tfrac{\text{J}}{\text{kg}\cdot\text{K}}$, gives a temperature rise of only about $0.003\,\text{K}$: that is why the tube does not feel warm.

## Common misconception
Many people think that a copper tube slows the magnet because the magnet sticks to the copper. But copper is not a ferromagnetic material: a magnet at rest does not stick to the wall of a copper tube, and the tube does not brake a non-magnetised steel object of the same shape at all. The braking arises only from motion, because only a moving magnet changes the flux through the tube. Another common mistake is to say that the field of the induced current is always opposite to the field of the magnet. Lenz's law does not oppose the field but its **change**. When a magnet moves away from a ring, the flux through the ring decreases, and the field of the induced current at the centre of the ring points in the same direction as the field of the magnet, so the ring attracts the magnet.

## Summary
- Lenz's law: the magnetic field of the induced current opposes the change that induces the current. A ring repels an approaching magnet and attracts one that is moving away.
- Lenz's law follows from conservation of energy. The work done in moving the magnet is converted into the electrical energy of the induced current and further into internal energy of the conductor. For a magnet falling from rest, $Q = mgh - \tfrac{1}{2} m v^2$ when air resistance and friction are ignored.
- In a changing magnetic field, eddy currents appear in a piece of metal. At ordinary speeds they brake motion the more strongly, the greater the speed, and the power of the braking is $P = F v$.
- Eddy currents are used in the induction brake, the induction hob and the metal detector. The iron core of a transformer or a motor is built from insulated laminations so that the eddy currents and their energy loss stay small.

<svg data-fig="scene" viewBox="0 0 600 360" role="img" aria-label="Illustration: an induction hob with a steel pan on its glass surface. Water is boiling in the pan and steam is rising from it. Under the glass surface a copper coil is shown in cross-section. There is no flame or glowing plate." style="max-width:100%;font-size:24px">
  <image href="pics/fy7/fy7-6-scene.webp" x="0" y="0" width="600" height="360" preserveAspectRatio="none"/>
</svg>

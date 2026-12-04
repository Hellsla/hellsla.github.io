# Magnetism, induction and light

> **Why** does the electricity for the cottages on an island travel in a submarine cable at a voltage of $20\,\text{kV}$, although the cottages use a voltage of $230\,\text{V}$?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: an archipelago landscape in cross-section at dusk. On the left, on the mainland shore, a power-line pylon and a grey substation. A dark submarine cable leaves the substation, descends along the rocky shore to the seabed, runs under the water along the sandy bottom and rises on the right onto an island. On the island there is a second small substation and a red cottage with light shining from its window. Behind the cottage a birch and a spruce, on the horizon distant islands." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

The phenomena of the module are connected with two fields. A **magnetic field** $\overline{B}$ does not act on a charge at rest; on a moving charge and on a current-carrying wire it exerts a force when the motion or the current is not parallel to the field, and the force is perpendicular to both the motion and the field. A **changing magnetic flux** produces a voltage: the generator, the transformer, the induction hob and the eddy-current brake are based on this. When the electric and magnetic fields change and produce each other, an **electromagnetic wave** forms, and its visible part is light.

```pysahdy
What must happen to the magnetic flux through a coil for a voltage to be induced in it?
---
The magnetic flux must change. If the flux stays the same, no voltage is induced.
```

<svg data-fig="kartta" viewBox="0 0 380 2210" role="img" aria-label="Recognition chart: how do I know which law to use? First make a picture and mark the directions, then see which sign of the task fits. Under each sign is a picture; a magnetic field into the page is drawn as crosses. A particle moves in a field: the magnetic force is the charge times the velocity times the perpendicular flux density. The picture shows a positive particle moving at velocity v in field B, with the force F M perpendicular to the velocity. A current-carrying wire in a field: the force is the current times the length of the wire times the perpendicular flux density. The picture shows a current I in a wire in field B, with the force F M perpendicular to the wire. A particle goes in a circle: the magnetic force is the centripetal force, and the radius is mass times velocity divided by the product of charge and flux density. The picture shows a particle going round a circular path in the field, the velocity v tangent to the path and the force F M pointing to the centre. The magnetic flux changes: the voltage induced in a coil is minus the number of turns times the change in flux divided by time. The picture shows a magnet moving at velocity v towards a coil, the flux Phi through the coil changing and a voltage e induced. Transformer: the ratio of the numbers of turns is the ratio of the voltages. The picture shows an iron core with two coils round it, the numbers of turns N one and N two and the voltages U one and U two. A generator turns: the peak value of the induced voltage is the number of turns times area times flux density times two pi times frequency. The picture shows a rectangular coil of area A rotating at angular velocity omega in a magnetic field B. Light goes from one medium to another: use Snell&#x27;s law. The picture shows light going from medium n one to medium n two at angle of incidence alpha and bending to angle beta from the normal of the surface. Light cannot get out of a medium: the sine of the critical angle is the ratio of the refractive indices. The picture shows light in medium n one hitting the boundary at the critical angle alpha r and reflecting back. Light hits a grating: the grating equation, the product of the slit spacing and the sine of the angle equals the order times the wavelength. The picture shows light hitting a grating of slit spacing d and bending in a direction at angle alpha." style="max-width:100%;font-size:21px">
  <line x1="14" y1="80" x2="14" y2="2098" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="8" y="8" width="364" height="72" rx="12" fill="#f1dfb5" stroke="#d9b26a" stroke-width="2.5"/>
  <foreignObject x="25" y="21.5" width="330" height="25" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:21px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="20" y="52" width="340" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px">$\text{picture and directions first, then the sign}$</div></foreignObject>
  <line x1="14" y1="202" x2="30" y2="202" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="98" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="108.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a particle moves in a field}$</div></foreignObject>
  <line x1="40" y1="138" x2="362" y2="138" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="144" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="232" y="142" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="145" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <rect x="40" y="172" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,176) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <circle cx="50" cy="48" r="6" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="47" y1="48" x2="53" y2="48" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="50" y1="45" x2="50" y2="51" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="58" y1="48" x2="99" y2="48" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="100" y1="48" x2="92" y2="52.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="100" y1="48" x2="92" y2="43.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="106" y="41.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="50" y1="42" x2="50" y2="23" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M50,16 L53.5,24 L46.5,24 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="56" y="17.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="109" y="16.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{B}$</div></foreignObject>
  </g>
  <line x1="14" y1="424" x2="30" y2="424" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="320" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="330.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a current-carrying wire in a field}$</div></foreignObject>
  <line x1="40" y1="360" x2="362" y2="360" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="366" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="232" y="364" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="367" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <rect x="40" y="394" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,398) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="26" y="40" width="92" height="8" rx="2" fill="#e9ecef" stroke="#8a96a3" stroke-width="2"/>
  <line x1="44" y1="44" x2="91" y2="44" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="92" y1="44" x2="84" y2="48.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <line x1="92" y1="44" x2="84" y2="39.5" stroke="#1f2933" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="98" y="37.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$I$</div></foreignObject>
  <line x1="72" y1="40" x2="72" y2="21" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M72,14 L75.5,22 L68.5,22 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="80" y="17.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="109" y="16.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{B}$</div></foreignObject>
  </g>
  <line x1="14" y1="646" x2="30" y2="646" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="542" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="552.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a particle moves in a circle}$</div></foreignObject>
  <line x1="40" y1="582" x2="362" y2="582" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="588" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{centripetal force}$</div></foreignObject>
  <rect x="232" y="586" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="236" y="589" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <rect x="40" y="616" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,620) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <circle cx="62" cy="37" r="24" fill="none" stroke="#1971c2" stroke-width="2"/>
  <circle cx="62" cy="61" r="5" fill="#ffc078" stroke="#c92a2a" stroke-width="2"/>
  <line x1="67" y1="61" x2="91" y2="61" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="92" y1="61" x2="84" y2="65.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="92" y1="61" x2="84" y2="56.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="98" y="52.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <line x1="62" y1="56" x2="62" y2="48" stroke="#c92a2a" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M62,41 L65.5,49 L58.5,49 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="30" y="40.5" width="24" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <line x1="62" y1="37" x2="79" y2="20" stroke="#6b7480" stroke-width="1.2" stroke-linecap="butt" stroke-dasharray="3 3"/>
  <foreignObject x="80" y="20.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$r$</div></foreignObject>
  </g>
  <line x1="14" y1="883" x2="30" y2="883" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="764" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="774.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{the magnetic flux changes}$</div></foreignObject>
  <line x1="40" y1="804" x2="362" y2="804" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="810" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induction}$</div></foreignObject>
  <rect x="44" y="836" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="839" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <rect x="40" y="868" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,872) scale(1.6)">
  <path d="M92,18 Q100,37 92,56" fill="none" stroke="#1f2933" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M102,18 Q110,37 102,56" fill="none" stroke="#1f2933" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M112,18 Q120,37 112,56" fill="none" stroke="#1f2933" stroke-width="2.2" stroke-linejoin="round"/>
  <rect x="14" y="28" width="22" height="18" rx="2" fill="#ffd8d8" stroke="#1f2933" stroke-width="2"/>
  <rect x="36" y="28" width="22" height="18" rx="2" fill="#d8e6ff" stroke="#1f2933" stroke-width="2"/>
  <foreignObject x="21" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$N$</div></foreignObject>
  <foreignObject x="43" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$S$</div></foreignObject>
  <line x1="60" y1="37" x2="83" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="84" y1="37" x2="76" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="84" y1="37" x2="76" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="62.5" y="17.5" width="19" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="122" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$e$</div></foreignObject>
  <foreignObject x="98" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\Phi$</div></foreignObject>
  </g>
  <line x1="14" y1="1135" x2="30" y2="1135" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1016" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1026.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{transformer}$</div></foreignObject>
  <line x1="40" y1="1056" x2="362" y2="1056" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1062" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{turns and voltage}$</div></foreignObject>
  <rect x="44" y="1088" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1091" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <rect x="40" y="1120" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1124) scale(1.6)">
  <rect x="48" y="12" width="48" height="50" rx="2" fill="none" stroke="#868e96" stroke-width="8"/>
  <path d="M44,20 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,28 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,36 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,44 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M44,52 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,20 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,28 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,36 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,44 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <path d="M100,52 q8,4 0,8" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="13" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$N_1$</div></foreignObject>
  <foreignObject x="15" y="55.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U_1$</div></foreignObject>
  <foreignObject x="113" y="30.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$N_2$</div></foreignObject>
  <foreignObject x="113" y="55.5" width="18" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$U_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1372" x2="30" y2="1372" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1268" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1278.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{a generator rotates}$</div></foreignObject>
  <line x1="40" y1="1308" x2="362" y2="1308" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1314" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{peak voltage}$</div></foreignObject>
  <rect x="212" y="1312" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="1315" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <rect x="40" y="1342" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1346) scale(1.6)">
  <line x1="11" y1="9" x2="17" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="15" x2="17" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="31" x2="17" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="37" x2="17" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="53" x2="17" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="11" y1="59" x2="17" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="9" x2="39" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="15" x2="39" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="31" x2="39" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="37" x2="39" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="53" x2="39" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="33" y1="59" x2="39" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="9" x2="61" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="15" x2="61" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="31" x2="61" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="37" x2="61" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="53" x2="61" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="55" y1="59" x2="61" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="9" x2="83" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="15" x2="83" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="31" x2="83" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="37" x2="83" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="53" x2="83" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="77" y1="59" x2="83" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="9" x2="105" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="15" x2="105" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="31" x2="105" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="37" x2="105" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="53" x2="105" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="99" y1="59" x2="105" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="9" x2="127" y2="15" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="15" x2="127" y2="9" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="31" x2="127" y2="37" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="37" x2="127" y2="31" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="53" x2="127" y2="59" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <line x1="121" y1="59" x2="127" y2="53" stroke="#6b7480" stroke-width="1.5" stroke-linecap="round"/>
  <rect x="42" y="20" width="60" height="34" rx="2" fill="none" stroke="#1f2933" stroke-width="3"/>
  <path d="M118,30 A14,14 0 1 1 118,44" fill="none" stroke="#e8590c" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M118,44 l-5,-8 l10,0 z" fill="#e8590c" stroke-linejoin="round"/>
  <foreignObject x="108" y="1.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px;color:#e8590c">$\omega$</div></foreignObject>
  <foreignObject x="68" y="30.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$A$</div></foreignObject>
  <foreignObject x="21" y="16.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:11px">$\overline{B}$</div></foreignObject>
  </g>
  <line x1="14" y1="1609" x2="30" y2="1609" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1490" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1500.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{light enters another medium}$</div></foreignObject>
  <line x1="40" y1="1530" x2="362" y2="1530" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1536" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{refraction}$</div></foreignObject>
  <rect x="44" y="1562" width="130" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1565" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snell's law}$</div></foreignObject>
  <rect x="40" y="1594" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1598) scale(1.6)">
  <rect x="6" y="4" width="132" height="33" fill="#fbfaf6"/>
  <rect x="6" y="37" width="132" height="33" fill="#cfe5f5"/>
  <line x1="6" y1="37" x2="138" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="8" x2="72" y2="66" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <line x1="46.5" y1="6.5" x2="71.5" y2="36" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="37" x2="63.5" y2="34" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="70.5" y2="28" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="88.5" y2="72.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="73.5" x2="81.5" y2="68" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="89" y1="73.5" x2="89.5" y2="64" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="62" y="11.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$\alpha$</div></foreignObject>
  <foreignObject x="78" y="49.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\beta$</div></foreignObject>
  <foreignObject x="118" y="5.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_1$</div></foreignObject>
  <foreignObject x="118" y="53.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_2$</div></foreignObject>
  </g>
  <line x1="14" y1="1861" x2="30" y2="1861" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1742" width="342" height="238" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="1752.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{light cannot get out of a medium}$</div></foreignObject>
  <line x1="40" y1="1782" x2="362" y2="1782" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="1788" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total reflection}$</div></foreignObject>
  <rect x="44" y="1814" width="170" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="48" y="1817" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <rect x="40" y="1846" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,1850) scale(1.6)">
  <rect x="6" y="4" width="132" height="33" fill="#fbfaf6"/>
  <rect x="6" y="37" width="132" height="33" fill="#cfe5f5"/>
  <line x1="6" y1="37" x2="138" y2="37" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="8" x2="72" y2="66" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="4 3"/>
  <line x1="45" y1="66.5" x2="71.5" y2="37.5" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="72" y1="37" x2="70" y2="46" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="63.5" y2="40" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="72" y1="37" x2="98" y2="66" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="99" y1="66.5" x2="90" y2="64" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="99" y1="66.5" x2="97" y2="58" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <foreignObject x="52" y="45.5" width="14" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="118" y="5.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_2$</div></foreignObject>
  <foreignObject x="118" y="53.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$n_1$</div></foreignObject>
  </g>
  <line x1="14" y1="2098" x2="30" y2="2098" stroke="#c9c2b2" stroke-width="3" stroke-linecap="butt"/>
  <rect x="30" y="1994" width="342" height="208" rx="10" fill="#ffffff" stroke="#6b7480" stroke-width="2"/>
  <foreignObject x="44" y="2004.5" width="314" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\text{light hits a grating}$</div></foreignObject>
  <line x1="40" y1="2034" x2="362" y2="2034" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="44" y="2040" width="168" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interference}$</div></foreignObject>
  <rect x="212" y="2038" width="150" height="24" rx="8" fill="#1a4d2e" stroke="#1a4d2e" stroke-width="2"/>
  <foreignObject x="216" y="2041" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <rect x="40" y="2068" width="322" height="126" rx="8" fill="#fbfaf6" stroke="#c9c2b2" stroke-width="1.5"/>
  <g transform="translate(86,2072) scale(1.6)">
  <line x1="40" y1="4" x2="40" y2="70" stroke="#1f2933" stroke-width="4" stroke-linecap="butt"/>
  <line x1="40" y1="15" x2="40" y2="21" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="40" y1="27" x2="40" y2="33" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="40" y1="39" x2="40" y2="45" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="40" y1="51" x2="40" y2="57" stroke="#fbfaf6" stroke-width="5" stroke-linecap="butt"/>
  <line x1="6" y1="37" x2="35" y2="37" stroke="#1971c2" stroke-width="2" stroke-linecap="butt"/>
  <line x1="36" y1="37" x2="28" y2="41.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="36" y1="37" x2="28" y2="32.5" stroke="#1971c2" stroke-width="2" stroke-linecap="round"/>
  <line x1="44" y1="37" x2="110.5" y2="18" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="111.5" y1="17.5" x2="105" y2="24" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="111.5" y1="17.5" x2="102.5" y2="15.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="44" y1="37" x2="123" y2="37" stroke="#e8590c" stroke-width="2" stroke-linecap="butt"/>
  <line x1="124" y1="37" x2="116" y2="41.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <line x1="124" y1="37" x2="116" y2="32.5" stroke="#e8590c" stroke-width="2" stroke-linecap="round"/>
  <path d="M70,37 A26,26 0 0 0 66.5,30.5" fill="none" stroke="#1f2933" stroke-width="1.5" stroke-linejoin="round"/>
  <foreignObject x="78" y="23.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:11px">$\alpha$</div></foreignObject>
  <line x1="32" y1="18" x2="32" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="29" y1="18" x2="35" y2="18" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="29" y1="30" x2="35" y2="30" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="18" y="17.5" width="8" height="13" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:11px">$d$</div></foreignObject>
  </g>
</svg>

In exam problems it pays to ask first what changes. If the flux does not change, no voltage is produced. When light passes from one medium into another, the frequency stays the same, but the speed and the wavelength change. The colours of light and bright and dark spots are explained either by refraction or by interference, and in a problem you have to recognise which one it is.

This gives the answer to the opening question. A power of $40\,\text{kW}$ is transmitted along the cable from the mainland, and the resistance of the cable is $0.50\,\Omega$. At the voltage $230\,\text{V}$ the current in the cable would be $I = \tfrac{P}{U} \approx 174\,\text{A}$, and about $15\,\text{kW}$, or $38\,\%$ of the power, would be converted into internal energy in the resistance of the cable (the power loss is derived under *Induction and alternating current*). At the voltage $20\,\text{kV}$ the current is only $2.0\,\text{A}$, and the loss is $2.0\,\text{W}$. Transformers step the voltage up on the mainland and down on the island.

<svg data-fig="siirto" viewBox="0 0 600 360" role="img" aria-label="Diagram to scale: the same power of 40 kilowatts is transmitted through a cable whose resistance is 0.50 ohms. Upper bar: at a voltage of 230 volts the current is 174 amperes, and the reddish-brown part of the bar, the power of 15 kilowatts that is converted into internal energy of the cable, is 38 per cent of the whole bar. Lower bar: at a voltage of 20 kilovolts the current is 2.0 amperes, and only 2.0 watts is converted into internal energy, 0.005 per cent, which is thinner than a line in the bar." style="max-width:100%;font-size:24px">
  <foreignObject x="194.5" y="7.5" width="211" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$P = 40\,\text{kW},\ R = 0.50\,\Omega$</div></foreignObject>
  <foreignObject x="24" y="59.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U = 230\,\text{V}$</div></foreignObject>
  <foreignObject x="481" y="59.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I \approx 174\,\text{A}$</div></foreignObject>
  <rect x="24" y="100" width="552" height="46" rx="4" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="367.5" y="100" width="208.5" height="46" fill="#8f3b1b"/>
  <rect x="24" y="100" width="552" height="46" rx="4" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="36" y="108.5" width="183" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{delivered } 25\,\text{kW}$</div></foreignObject>
  <foreignObject x="494" y="108.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$15\,\text{kW}$</div></foreignObject>
  <foreignObject x="468" y="155.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#8f3b1b">$\text{loss } 38\,\%$</div></foreignObject>
  <foreignObject x="24" y="199.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U = 20\,\text{kV}$</div></foreignObject>
  <foreignObject x="481" y="199.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$I = 2.0\,\text{A}$</div></foreignObject>
  <rect x="24" y="240" width="552" height="46" rx="4" fill="#eef5f9" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="574" y="240" width="2" height="46" fill="#8f3b1b"/>
  <rect x="24" y="240" width="552" height="46" rx="4" fill="none" stroke="#1f2933" stroke-width="2.5"/>
  <foreignObject x="36" y="248.5" width="258" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{delivered almost } 40\,\text{kW}$</div></foreignObject>
  <foreignObject x="356" y="295.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#8f3b1b">$\text{loss } 2.0\,\text{W} = 0.005\,\%$</div></foreignObject>
</svg>

## Formula: Magnetism, induction and light

### Magnetic field and forces

```kaavat
magnetic force on a charged particle :: F_\text{M} = QvB_\perp
magnetic force on a straight conductor :: F_\text{M} = I\ell B_\perp
magnetic flux density of a straight current-carrying wire :: B = \frac{\mu_0}{2\pi r}\,I
magnetic flux density of a long solenoid :: B = N\,\frac{\mu_0}{\ell}\,I
```

where $F_\text{M}$ is the magnetic force ($\text{N}$), $Q$ the charge ($\text{C}$), $v$ the speed ($\text{m/s}$), $B$ the magnetic flux density ($\text{T}$), $B_\perp = B\sin\alpha$ its component perpendicular to the velocity or the wire, when $\alpha$ is the angle between the velocity or the wire and the field, $r$ the distance from the wire ($\text{m}$), $I$ the current ($\text{A}$), $\ell$ the length of the wire or the coil ($\text{m}$), $N$ the number of turns and $\mu_0 = 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$. The magnetic force does not change the speed. The formula for the wire holds for a long straight wire, and the formula for the coil at the middle of a long coil.

When a charged particle of mass $m$ ($\text{kg}$) and charge $Q$ moves with the speed $v$ perpendicular to a uniform magnetic field, the magnetic force is always perpendicular to the velocity. The particle then moves in uniform circular motion on a path of radius $r$ ($\text{m}$).

```pysahdy
Why does the magnetic force not change the speed of a charged particle?
---
The force is always perpendicular to the velocity, so it changes only the direction of motion.
```

<svg data-fig="ympyra" viewBox="0 0 600 420" role="img" aria-label="Diagram: a positive particle in a uniform magnetic field pointing into the paper (green crosses). The path of the particle is a dashed circle, which it goes round anticlockwise. At four points of the path a blue velocity arrow is along the path and a red arrow of the magnetic force points to the centre of the circle, perpendicular to the velocity. The radius r is marked from the centre to the path." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-ympyra.webp" x="0" y="0" width="600" height="425" preserveAspectRatio="none"/>
  <foreignObject x="302" y="169.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r$</div></foreignObject>
  <foreignObject x="241" y="342" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="381" y="202" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="241" y="62" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="101" y="202" width="18" height="24" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:20px">$+$</div></foreignObject>
  <foreignObject x="334" y="343.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
  <foreignObject x="264" y="299.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="416" y="387.5" width="174" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}\ \text{into the page}$</div></foreignObject>
</svg>

```johda
A charged particle (mass $m$, charge $Q$) moves with the speed $v$ perpendicular to a uniform magnetic field $B$. Derive the radius $r$ of its circular path.
---
The magnetic force is perpendicular to the velocity, so it does not change the speed, only the direction of motion: the particle is in uniform circular motion. The magnetic force is the only force acting, so by Newton's second law it gives the particle the centripetal acceleration $a_\text{n} = \tfrac{v^2}{r}$:

$$F_\text{M} = ma_\text{n} = m\frac{v^2}{r}$$

The velocity is perpendicular to the field, so $B_\perp = B$, and the magnetic force on a charged particle is $F_\text{M} = QvB$. Substitute:

$$QvB = m\frac{v^2}{r}$$

Divide both sides by $v$ and solve for the radius:

$$r = \frac{mv}{QB}$$

Here $Q$ is the magnitude of the charge. The result holds when the speed is small compared with the speed of light and gravity is negligible compared with the magnetic force.
```

### Induction and alternating current

```kaavat
voltage induced in a coil :: e = -N\frac{\Delta\Phi}{\Delta t}
peak value of the sinusoidal voltage induced in a generator coil :: u_0 = NAB\cdot 2\pi f
rms value of a sinusoidal alternating voltage :: U_\text{eff} = \frac{u_0}{\sqrt{2}}
transformer :: \frac{N_1}{N_2} = \frac{U_1}{U_2} \approx \frac{I_2}{I_1}
```

where $e$ is the induced voltage ($\text{V}$), $\Phi = BA$ the magnetic flux ($\text{Wb}$) when the field is perpendicular to the surface $A$, $u_0$ the peak value of the generator voltage, $f$ the rotation frequency ($\text{Hz}$), $U_\text{eff}$ and $u_0$ the rms value and the peak value, the indices $1$ and $2$ the primary and secondary side of the transformer. The minus sign is Lenz's law: the induced current opposes the change of flux. The voltage of a rod moving in a field is $e = vB\ell$ when the velocity $\overline{v}$, the field $\overline{B}$ and the rod are all perpendicular to each other. The transformer equation applies to an alternating voltage; the ratio of the currents is an equality only in an ideal, lossless transformer.

A transmission line carries the power $P$ ($\text{W}$) at the transmission voltage $U$ ($\text{V}$), and the resistance of the line is $R$ ($\Omega$). Part of the power is converted into internal energy of the line, which is transferred to the surroundings as heat, and this power loss $P_\text{h}$ ($\text{W}$) depends on the current in the line.

```johda
A transmission line carries the power $P$ at the voltage $U$, and the resistance of the line is $R$. Derive the power loss $P_\text{h}$ of the line first in terms of the current $I$ and then in terms of the power $P$ and the voltage $U$.
---
The current in the line follows from the transmitted power. The power consumed in a conductor is $P = UI$, so

$$I = \frac{P}{U}$$

The transmission voltage $U$ is not across the line. The voltage between the ends of the line is the voltage drop across a conductor, $RI$, and the power converted into internal energy in the line is this voltage times the current:

$$P_\text{h} = RI \cdot I = RI^2$$

Substitute the current:

$$P_\text{h} = R\left(\frac{P}{U}\right)^2 = \frac{RP^2}{U^2}$$

The loss is inversely proportional to the square of the transmission voltage. When a transformer raises the transmission voltage $10$-fold, the current falls to a tenth and the loss to a hundredth.
```

### Light

```kaavat
wave equation :: c = f\lambda
Wien's displacement law :: \lambda_\text{max} = \frac{b}{T}
law of refraction (Snell's law) :: \frac{\sin\alpha_1}{\sin\alpha_2} = \frac{v_1}{v_2} = \frac{n_2}{n_1}
grating equation :: d\sin\alpha = n\lambda
I = I_0\cos^2\theta
```

where $c = 3.00 \cdot 10^8\,\text{m/s}$, $f$ is the frequency, $\lambda$ the wavelength, $T$ the absolute temperature ($\text{K}$), $b = 2.898 \cdot 10^{-3}\,\text{m} \cdot \text{K}$, $n = \tfrac{c}{v}$ the refractive index and $v$ the speed of light in the material, $\alpha_1$ and $\alpha_2$ the angles of incidence and refraction from the normal, $d$ the grating constant, in the grating equation $\alpha$ the direction of a maximum and $n = 0, 1, 2, \ldots$ its order (here $n$ is not the refractive index; in exercises and exam answers the order is $k$), and $I_0$ the intensity of the polarised light before the analyser. In Malus's law $\theta$ is the angle between the direction of polarisation and the transmission axis of the analyser. In a thin film the path difference is $2nd$ when the light arrives almost perpendicularly. When only one of the reflections inverts the wave, $2nd = \left(k + \tfrac12\right)\lambda$ gives constructive interference; when both invert it, $2nd = k\lambda$.

When light passes from a medium of higher refractive index into one of lower refractive index ($n_1 > n_2$), the angle of refraction is larger than the angle of incidence. The angle of incidence at which the angle of refraction is $90^\circ$ is the critical angle $\alpha_\text{r}$, and at larger angles of incidence the light is totally internally reflected.

```pysahdy
Does light bend toward the normal or away from it when it passes from a medium of higher refractive index into one of lower refractive index?
---
The angle of refraction is then larger than the angle of incidence, so the ray bends away from the normal.
```

<svg data-fig="rajakulma" viewBox="0 0 600 330" role="img" aria-label="Schematic, no numbers. Below is a medium with the larger refractive index n 1, above a medium with the smaller refractive index n 2. A lamp at the bottom sends two light rays to the boundary. At each point where a ray meets the boundary the normal is drawn as a dashed line. The left ray meets the boundary at the critical angle alpha r: the refracted ray runs along the boundary, so the angle of refraction alpha 2 is 90 degrees, and a weak part is reflected back. The right ray meets the boundary at an angle larger than the critical angle: no light refracts into the upper medium, and the whole ray is reflected back, which is total internal reflection." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-magnetismi-valo-rajakulma.webp" x="1.2" y="1.2" width="597" height="335.8" preserveAspectRatio="none"/>
  <foreignObject x="226" y="195.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="309.5" y="81.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\alpha_2 = 90^\circ$</div></foreignObject>
  <foreignObject x="389.5" y="19.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_1 > \alpha_\text{r}$</div></foreignObject>
  <foreignObject x="24" y="85.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$n_2$</div></foreignObject>
  <foreignObject x="24" y="171.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$n_1$</div></foreignObject>
  <foreignObject x="275" y="275.5" width="295" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$\text{total internal reflection}$</div></foreignObject>
</svg>

```johda
Light travels in a medium of refractive index $n_1$ towards the boundary with a medium of refractive index $n_2 < n_1$. Derive the critical angle $\alpha_\text{r}$ of total internal reflection.
---
The law of refraction (Snell's law) relates the angle of incidence $\alpha_1$ and the angle of refraction $\alpha_2$:

$$\frac{\sin\alpha_1}{\sin\alpha_2} = \frac{n_2}{n_1}$$

At the critical angle the refracted ray runs along the boundary, so $\alpha_1 = \alpha_\text{r}$ and $\alpha_2 = 90^\circ$. Since $\sin 90^\circ = 1$,

$$\sin\alpha_\text{r} = \frac{n_2}{n_1}$$

At a larger angle of incidence the law of refraction would give $\sin\alpha_2 > 1$, which is impossible. The light then does not refract into the other medium but is reflected back completely.
```

## Common mistakes {Virheet}

- **Force in the direction of the field.** The magnetic force is perpendicular to the velocity and the field, and on a negative charge it points in the opposite direction.
- **Large field, large voltage.** The induced voltage depends on the rate of change of the flux, not on the size of the flux.
- **Lenz opposes the field.** The induced current opposes the change of flux: a ring attracts a receding magnet.
- **Loss from the formula $\tfrac{U^2}{R}$.** The transmission voltage is not across the line. First calculate the current $I = \tfrac{P}{U}$, then the power loss from the resistance of the line and the current.
- **Peak value and rms value mixed up.** The $230\,\text{V}$ of a socket is the rms value.
- **Angle from the surface.** The angles of incidence and refraction are measured from the normal.
- **Small angle in a grating.** First calculate the angle from the tangent $\tan\theta = \tfrac{x}{L}$, and only then the sine.
- **Wien in degrees Celsius.** The temperature is in kelvins.

## Review if needed {Kertaa}

- Field and forces: [*Magnets, the magnetic dipole and the magnetic field*](fy7-1.html), [*Charged particle in electric and magnetic fields*](fy7-2.html), [*Magnetic field of a wire and a coil*](fy7-3.html) and [*Force on a current-carrying wire: the electric motor and the loudspeaker*](fy7-4.html).
- Induction: [*Electromagnetic induction*](fy7-5.html), [*Lenz's law and eddy currents*](fy7-6.html), [*The generator and alternating current*](fy7-7.html) and [*The transformer and the transmission of electrical energy*](fy7-8.html).
- Radiation and the path of light: [*Electromagnetic radiation and the black-body spectrum*](fy7-9.html), [*Reflection and refraction of light*](fy7-10.html), [*Dispersion: the prism and the rainbow*](fy7-11.html) and [*Total internal reflection and optical fibre*](fy7-12.html).
- Light as a wave: [*Interference and diffraction of light*](fy7-13.html), [*Thin-film interference*](fy7-14.html) and [*Polarisation of light*](fy7-15.html).
- Applications: [*Applied chapter: wireless charging, the induction hob and the fibre link*](fy7-16.html).

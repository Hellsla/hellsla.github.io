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

<svg data-fig="kartta" viewBox="0 0 344 802" role="img" aria-label="Recognition chart: how do I know which law to use? First make a picture and mark the directions, then see which sign of the task fits. Beside each sign is a picture; a magnetic field into the page is drawn as crosses. A particle moves in a field: the magnetic force is the charge times the velocity times the perpendicular flux density. The picture shows a positive particle moving at velocity v in field B, with the force F M perpendicular to the velocity. A current-carrying wire in a field: the force is the current times the length of the wire times the perpendicular flux density. The picture shows a current I in a wire in field B, with the force F M perpendicular to the wire. A particle goes in a circle: the magnetic force is the centripetal force, and the radius is mass times velocity divided by the product of charge and flux density. The picture shows a particle going round a circular path in the field, the velocity v tangent to the path and the force F M pointing to the centre. The magnetic flux changes: the voltage induced in a coil is minus the number of turns times the change in flux divided by time. The picture shows a magnet moving at velocity v towards a coil, the flux Phi through the coil changing and a voltage e induced. Transformer: the ratio of the numbers of turns is the ratio of the voltages. The picture shows an iron core with two coils round it, the numbers of turns N one and N two and the voltages U one and U two. A generator turns: the peak value of the induced voltage is the number of turns times area times flux density times two pi times frequency. The picture shows a rectangular coil of area A rotating at angular velocity omega in a magnetic field B, about an axis that lies in the plane of the coil and is perpendicular to the field B. Light goes from one medium to another: use Snell&#x27;s law. The picture shows light going from medium n one to medium n two at angle of incidence alpha and bending to angle beta from the normal of the surface. Light cannot get out of a medium: the sine of the critical angle is the ratio of the refractive indices. The picture shows light in medium n one hitting the boundary at the critical angle alpha r and reflecting back. Light hits a grating: the grating equation, the product of the slit spacing and the sine of the angle equals the order times the wavelength. The picture shows light hitting a grating of slit spacing d and bending in a direction at angle alpha." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{picture and directions first, then the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M2.5,5.5 l5,5 M2.5,10.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,24.5 l5,5 M2.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,59.5 l5,5 M2.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,24.5 l5,5 M33.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,59.5 l5,5 M33.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,24.5 l5,5 M57.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,59.5 l5,5 M57.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18" cy="46" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15,46 h6 M18,43 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M25,46 L43,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.2,43.4 L43,46 L38.2,48.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="45" y="39" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M18,39 L18,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,18.8 L18,14 L20.6,18.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="13" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="49" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a particle moves in a field}$</div></foreignObject>
  <foreignObject x="78" y="89" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="162" y="87" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="88.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,131)">
  <path d="M2.5,4.5 l5,5 M2.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,21.5 l5,5 M2.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.5,55.5 l5,5 M14.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30.5,55.5 l5,5 M30.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46.5,55.5 l5,5 M46.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15.5,21.5 l5,5 M15.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="2" y="38" width="60" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M10,42.5 L40,42.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,39.9 L40,42.5 L35.2,45.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="24" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M30,38 L30,13" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,17.8 L30,13 L32.6,17.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="-1" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="48" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="128" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a current-carrying}$</div></foreignObject>
  <foreignObject x="78" y="150" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wire in a field}$</div></foreignObject>
  <foreignObject x="78" y="175" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="162" y="173" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="174.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <path d="M4,201.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,212)">
  <path d="M1.5,2.5 l5,5 M1.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,2.5 l5,5 M57.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1.5,57.5 l5,5 M1.5,62.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="29" r="21" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="30" cy="50" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,50 h6 M30,47 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,50 L53,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.2,47.4 L53,50 L48.2,52.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M30,44 L30,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,36.8 L30,32 L32.6,36.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="29" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <path d="M30,29 L45.1,13.9" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="30" cy="29" r="1.8" fill="#1a4b2e"/>
  <foreignObject x="30" y="10" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="206" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a particle moves in a circle}$</div></foreignObject>
  <foreignObject x="78" y="231" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{centripetal force}$</div></foreignObject>
  <rect x="78" y="256" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="257.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <path d="M4,285.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,296)">
  <rect x="2" y="24" width="14" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="16" y="24" width="14" height="16" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="4" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <rect x="18" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <foreignObject x="2.5" y="25" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="18.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$S$</div></foreignObject>
  <path d="M8,16 L28,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M23.2,13.4 L28,16 L23.2,18.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="-1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M38,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M45,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,46 V55 M52,46 V55" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40.5" y="2" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Phi$</div></foreignObject>
  <foreignObject x="41" y="52" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$e$</div></foreignObject>
  </g>
  <foreignObject x="78" y="290" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the magnetic flux changes}$</div></foreignObject>
  <foreignObject x="78" y="315" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induction}$</div></foreignObject>
  <rect x="78" y="340" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="341.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <path d="M4,369.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,380)">
  <path d="M18,10 H46 V46 H18 Z" fill="none" stroke="#7d9a86" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,17 L23,21" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,21 L51,17" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,25 L23,29" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,29 L51,25" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,33 L23,37" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,37 L51,33" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-2" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_1$</div></foreignObject>
  <foreignObject x="50" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_2$</div></foreignObject>
  <foreignObject x="2" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_1$</div></foreignObject>
  <foreignObject x="46" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="374" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{transformer}$</div></foreignObject>
  <foreignObject x="78" y="399" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{turns and voltage}$</div></foreignObject>
  <rect x="78" y="424" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="425.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <path d="M4,453.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,464)">
  <path d="M3.5,4.5 l5,5 M3.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,4.5 l5,5 M21.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.5,55.5 l5,5 M3.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,55.5 l5,5 M21.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39.5,55.5 l5,5 M39.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,55.5 l5,5 M57.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,4.5 l5,5 M57.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="16" width="34" height="34" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="2.5"/>
  <path d="M1,33 H63" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="20" y="17" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M56.8,41.7 A5.5,10 0 1 1 59.4,31.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M62.7,28.0 L59.4,31.3 L57.0,27.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51.5" y="10" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="35" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="458" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a generator rotates}$</div></foreignObject>
  <foreignObject x="78" y="483" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{peak voltage}$</div></foreignObject>
  <rect x="78" y="508" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="509.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <path d="M4,537.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,542)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M8,8 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.5,26.7 L32,32 L26.7,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L47.5,56.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.0,51.1 L47.5,56.5 L42.6,53.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <foreignObject x="34" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\beta$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  <foreignObject x="47" y="46" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="550" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light enters another medium}$</div></foreignObject>
  <foreignObject x="78" y="575" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{refraction}$</div></foreignObject>
  <rect x="210" y="573" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="574.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snell's law}$</div></foreignObject>
  <path d="M4,609.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,631)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M5,56 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M26.6,33.3 L32,32 L30.2,37.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L59,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M56.9,50.9 L59,56 L53.4,54.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,45 A13,13 0 0 1 22.3,40.7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="48" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  <foreignObject x="0" y="34" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  </g>
  <foreignObject x="78" y="614" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light cannot get}$</div></foreignObject>
  <foreignObject x="78" y="636" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{out of a medium}$</div></foreignObject>
  <foreignObject x="78" y="661" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total reflection}$</div></foreignObject>
  <rect x="78" y="686" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="687.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <path d="M4,715.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,726)">
  <path d="M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,40 L20,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.2,37.4 L20,40 L15.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L58,18" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.5,18.7 L58,18 L55.7,23.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,40 A18,18 0 0 0 42.6,29.4" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M16,19 V32 M13,19 h6 M13,32 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="18" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="720" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light hits a grating}$</div></foreignObject>
  <foreignObject x="78" y="745" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interference}$</div></foreignObject>
  <rect x="78" y="770" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="771.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <path d="M4,799.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 468" role="img" aria-label="Recognition chart: how do I know which law to use? First make a picture and mark the directions, then see which sign of the task fits. Beside each sign is a picture; a magnetic field into the page is drawn as crosses. A particle moves in a field: the magnetic force is the charge times the velocity times the perpendicular flux density. The picture shows a positive particle moving at velocity v in field B, with the force F M perpendicular to the velocity. A current-carrying wire in a field: the force is the current times the length of the wire times the perpendicular flux density. The picture shows a current I in a wire in field B, with the force F M perpendicular to the wire. A particle goes in a circle: the magnetic force is the centripetal force, and the radius is mass times velocity divided by the product of charge and flux density. The picture shows a particle going round a circular path in the field, the velocity v tangent to the path and the force F M pointing to the centre. The magnetic flux changes: the voltage induced in a coil is minus the number of turns times the change in flux divided by time. The picture shows a magnet moving at velocity v towards a coil, the flux Phi through the coil changing and a voltage e induced. Transformer: the ratio of the numbers of turns is the ratio of the voltages. The picture shows an iron core with two coils round it, the numbers of turns N one and N two and the voltages U one and U two. A generator turns: the peak value of the induced voltage is the number of turns times area times flux density times two pi times frequency. The picture shows a rectangular coil of area A rotating at angular velocity omega in a magnetic field B, about an axis that lies in the plane of the coil and is perpendicular to the field B. Light goes from one medium to another: use Snell&#x27;s law. The picture shows light going from medium n one to medium n two at angle of incidence alpha and bending to angle beta from the normal of the surface. Light cannot get out of a medium: the sine of the critical angle is the ratio of the refractive indices. The picture shows light in medium n one hitting the boundary at the critical angle alpha r and reflecting back. Light hits a grating: the grating equation, the product of the slit spacing and the sine of the angle equals the order times the wavelength. The picture shows light hitting a grating of slit spacing d and bending in a direction at angle alpha." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{picture and directions first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,37)">
  <path d="M2.5,5.5 l5,5 M2.5,10.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,24.5 l5,5 M2.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,59.5 l5,5 M2.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,24.5 l5,5 M33.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,59.5 l5,5 M33.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,24.5 l5,5 M57.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,59.5 l5,5 M57.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18" cy="46" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15,46 h6 M18,43 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M25,46 L43,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.2,43.4 L43,46 L38.2,48.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="45" y="39" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M18,39 L18,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,18.8 L18,14 L20.6,18.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="13" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="49" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="45" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a particle moves in a field}$</div></foreignObject>
  <foreignObject x="78" y="70" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="162" y="68" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="69.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <path d="M4,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,37)">
  <path d="M2.5,4.5 l5,5 M2.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,21.5 l5,5 M2.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.5,55.5 l5,5 M14.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30.5,55.5 l5,5 M30.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46.5,55.5 l5,5 M46.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15.5,21.5 l5,5 M15.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="2" y="38" width="60" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M10,42.5 L40,42.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,39.9 L40,42.5 L35.2,45.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="24" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M30,38 L30,13" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,17.8 L30,13 L32.6,17.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="-1" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="48" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a current-carrying}$</div></foreignObject>
  <foreignObject x="436" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wire in a field}$</div></foreignObject>
  <foreignObject x="436" y="81" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="520" y="79" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="80.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <path d="M362,107.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,118)">
  <path d="M1.5,2.5 l5,5 M1.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,2.5 l5,5 M57.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1.5,57.5 l5,5 M1.5,62.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="29" r="21" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="30" cy="50" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,50 h6 M30,47 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,50 L53,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.2,47.4 L53,50 L48.2,52.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M30,44 L30,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,36.8 L30,32 L32.6,36.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="29" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <path d="M30,29 L45.1,13.9" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="30" cy="29" r="1.8" fill="#1a4b2e"/>
  <foreignObject x="30" y="10" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a particle moves in a circle}$</div></foreignObject>
  <foreignObject x="78" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{centripetal force}$</div></foreignObject>
  <rect x="78" y="162" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="163.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <path d="M4,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,118)">
  <rect x="2" y="24" width="14" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="16" y="24" width="14" height="16" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="4" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <rect x="18" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <foreignObject x="2.5" y="25" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="18.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$S$</div></foreignObject>
  <path d="M8,16 L28,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M23.2,13.4 L28,16 L23.2,18.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="-1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M38,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M45,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,46 V55 M52,46 V55" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40.5" y="2" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Phi$</div></foreignObject>
  <foreignObject x="41" y="52" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$e$</div></foreignObject>
  </g>
  <foreignObject x="436" y="112" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the magnetic flux changes}$</div></foreignObject>
  <foreignObject x="436" y="137" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induction}$</div></foreignObject>
  <rect x="436" y="162" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="163.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <path d="M362,191.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,202)">
  <path d="M18,10 H46 V46 H18 Z" fill="none" stroke="#7d9a86" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,17 L23,21" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,21 L51,17" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,25 L23,29" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,29 L51,25" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,33 L23,37" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,37 L51,33" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-2" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_1$</div></foreignObject>
  <foreignObject x="50" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_2$</div></foreignObject>
  <foreignObject x="2" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_1$</div></foreignObject>
  <foreignObject x="46" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="196" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{transformer}$</div></foreignObject>
  <foreignObject x="78" y="221" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{turns and voltage}$</div></foreignObject>
  <rect x="78" y="246" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="247.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <path d="M4,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,202)">
  <path d="M3.5,4.5 l5,5 M3.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,4.5 l5,5 M21.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.5,55.5 l5,5 M3.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,55.5 l5,5 M21.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39.5,55.5 l5,5 M39.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,55.5 l5,5 M57.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,4.5 l5,5 M57.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="16" width="34" height="34" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="2.5"/>
  <path d="M1,33 H63" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="20" y="17" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M56.8,41.7 A5.5,10 0 1 1 59.4,31.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M62.7,28.0 L59.4,31.3 L57.0,27.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51.5" y="10" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="35" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="196" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a generator rotates}$</div></foreignObject>
  <foreignObject x="436" y="221" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{peak voltage}$</div></foreignObject>
  <rect x="436" y="246" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="247.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <path d="M362,275.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,297)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M8,8 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.5,26.7 L32,32 L26.7,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L47.5,56.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.0,51.1 L47.5,56.5 L42.6,53.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <foreignObject x="34" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\beta$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  <foreignObject x="47" y="46" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="305" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light enters another medium}$</div></foreignObject>
  <foreignObject x="78" y="330" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{refraction}$</div></foreignObject>
  <rect x="210" y="328" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="329.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snell's law}$</div></foreignObject>
  <path d="M4,381.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,297)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M5,56 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M26.6,33.3 L32,32 L30.2,37.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L59,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M56.9,50.9 L59,56 L53.4,54.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,45 A13,13 0 0 1 22.3,40.7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="48" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  <foreignObject x="0" y="34" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  </g>
  <foreignObject x="436" y="280" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light cannot get}$</div></foreignObject>
  <foreignObject x="436" y="302" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{out of a medium}$</div></foreignObject>
  <foreignObject x="436" y="327" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total reflection}$</div></foreignObject>
  <rect x="436" y="352" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="353.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <path d="M362,381.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,392)">
  <path d="M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,40 L20,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.2,37.4 L20,40 L15.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L58,18" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.5,18.7 L58,18 L55.7,23.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,40 A18,18 0 0 0 42.6,29.4" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M16,19 V32 M13,19 h6 M13,32 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="18" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="386" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light hits a grating}$</div></foreignObject>
  <foreignObject x="78" y="411" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interference}$</div></foreignObject>
  <rect x="78" y="436" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="437.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <path d="M4,465.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 306" role="img" aria-label="Recognition chart: how do I know which law to use? First make a picture and mark the directions, then see which sign of the task fits. Beside each sign is a picture; a magnetic field into the page is drawn as crosses. A particle moves in a field: the magnetic force is the charge times the velocity times the perpendicular flux density. The picture shows a positive particle moving at velocity v in field B, with the force F M perpendicular to the velocity. A current-carrying wire in a field: the force is the current times the length of the wire times the perpendicular flux density. The picture shows a current I in a wire in field B, with the force F M perpendicular to the wire. A particle goes in a circle: the magnetic force is the centripetal force, and the radius is mass times velocity divided by the product of charge and flux density. The picture shows a particle going round a circular path in the field, the velocity v tangent to the path and the force F M pointing to the centre. The magnetic flux changes: the voltage induced in a coil is minus the number of turns times the change in flux divided by time. The picture shows a magnet moving at velocity v towards a coil, the flux Phi through the coil changing and a voltage e induced. Transformer: the ratio of the numbers of turns is the ratio of the voltages. The picture shows an iron core with two coils round it, the numbers of turns N one and N two and the voltages U one and U two. A generator turns: the peak value of the induced voltage is the number of turns times area times flux density times two pi times frequency. The picture shows a rectangular coil of area A rotating at angular velocity omega in a magnetic field B, about an axis that lies in the plane of the coil and is perpendicular to the field B. Light goes from one medium to another: use Snell&#x27;s law. The picture shows light going from medium n one to medium n two at angle of incidence alpha and bending to angle beta from the normal of the surface. Light cannot get out of a medium: the sine of the critical angle is the ratio of the refractive indices. The picture shows light in medium n one hitting the boundary at the critical angle alpha r and reflecting back. Light hits a grating: the grating equation, the product of the slit spacing and the sine of the angle equals the order times the wavelength. The picture shows light hitting a grating of slit spacing d and bending in a direction at angle alpha." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{picture and directions first, then the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M2.5,5.5 l5,5 M2.5,10.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,24.5 l5,5 M2.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,59.5 l5,5 M2.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,24.5 l5,5 M33.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M33.5,59.5 l5,5 M33.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,24.5 l5,5 M57.5,29.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,59.5 l5,5 M57.5,64.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="18" cy="46" r="6" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M15,46 h6 M18,43 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M25,46 L43,46" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M38.2,43.4 L43,46 L38.2,48.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="45" y="39" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M18,39 L18,14" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.4,18.8 L18,14 L20.6,18.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="13" y="0" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="49" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="48" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a particle moves in a field}$</div></foreignObject>
  <foreignObject x="78" y="73" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="162" y="71" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="72.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = QvB_\perp$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <path d="M2.5,4.5 l5,5 M2.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2.5,21.5 l5,5 M2.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.5,55.5 l5,5 M14.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M30.5,55.5 l5,5 M30.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46.5,55.5 l5,5 M46.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M15.5,21.5 l5,5 M15.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="2" y="38" width="60" height="9" rx="1.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M10,42.5 L40,42.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M35.2,39.9 L40,42.5 L35.2,45.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="24" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M30,38 L30,13" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,17.8 L30,13 L32.6,17.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="21" y="-1" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <foreignObject x="48" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="37" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a current-carrying}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wire in a field}$</div></foreignObject>
  <foreignObject x="436" y="84" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{force}$</div></foreignObject>
  <rect x="520" y="82" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="524" y="83.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$F_\text{M} = I\ell B_\perp$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M1.5,2.5 l5,5 M1.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,2.5 l5,5 M57.5,7.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1.5,57.5 l5,5 M1.5,62.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,21.5 l5,5 M57.5,26.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="30" cy="29" r="21" fill="none" stroke="#1a4b2e" stroke-width="1.2"/>
  <circle cx="30" cy="50" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M27,50 h6 M30,47 v6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M36,50 L53,50" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M48.2,47.4 L53,50 L48.2,52.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M30,44 L30,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M27.4,36.8 L30,32 L32.6,36.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="29" width="20" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{F}_\text{M}$</div></foreignObject>
  <path d="M30,29 L45.1,13.9" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="30" cy="29" r="1.8" fill="#1a4b2e"/>
  <foreignObject x="30" y="10" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a particle moves in a circle}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{centripetal force}$</div></foreignObject>
  <rect x="794" y="84" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="85.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$r = mv/(QB)$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <rect x="2" y="24" width="14" height="16" rx="1" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="16" y="24" width="14" height="16" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <rect x="4" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <rect x="18" y="26" width="10" height="12" rx="2" fill="#ffffff"/>
  <foreignObject x="2.5" y="25" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="18.5" y="25" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$S$</div></foreignObject>
  <path d="M8,16 L28,16" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M23.2,13.4 L28,16 L23.2,18.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="11" y="-1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  <path d="M38,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M45,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M52,18 q9,14 0,28" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,46 V55 M52,46 V55" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="40.5" y="2" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Phi$</div></foreignObject>
  <foreignObject x="41" y="52" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$e$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the magnetic flux changes}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{induction}$</div></foreignObject>
  <rect x="78" y="168" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$e = -N\Delta\Phi/\Delta t$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <path d="M18,10 H46 V46 H18 Z" fill="none" stroke="#7d9a86" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,17 L23,21" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,21 L51,17" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,25 L23,29" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,29 L51,25" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,33 L23,37" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M41,37 L51,33" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="-2" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_1$</div></foreignObject>
  <foreignObject x="50" y="20" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_2$</div></foreignObject>
  <foreignObject x="2" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_1$</div></foreignObject>
  <foreignObject x="46" y="51" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$U_2$</div></foreignObject>
  </g>
  <foreignObject x="436" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{transformer}$</div></foreignObject>
  <foreignObject x="436" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{turns and voltage}$</div></foreignObject>
  <rect x="436" y="168" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="169.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N_1/N_2 = U_1/U_2$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,124)">
  <path d="M3.5,4.5 l5,5 M3.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,4.5 l5,5 M21.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.5,55.5 l5,5 M3.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M21.5,55.5 l5,5 M21.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39.5,55.5 l5,5 M39.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,55.5 l5,5 M57.5,60.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M57.5,4.5 l5,5 M57.5,9.5 l5,-5" fill="none" stroke="#7d9a86" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="8" y="16" width="34" height="34" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="2.5"/>
  <path d="M1,33 H63" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <foreignObject x="20" y="17" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  <path d="M56.8,41.7 A5.5,10 0 1 1 59.4,31.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M62.7,28.0 L59.4,31.3 L57.0,27.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51.5" y="10" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\omega$</div></foreignObject>
  <foreignObject x="35" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{B}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a generator rotates}$</div></foreignObject>
  <foreignObject x="794" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{peak voltage}$</div></foreignObject>
  <rect x="794" y="168" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="169.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$u_0 = NAB\,2\pi f$</div></foreignObject>
  <path d="M720,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,219)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M8,8 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M30.5,26.7 L32,32 L26.7,30.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L47.5,56.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M47.0,51.1 L47.5,56.5 L42.6,53.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="6" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <foreignObject x="34" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\beta$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  <foreignObject x="47" y="46" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  </g>
  <foreignObject x="78" y="227" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light enters another medium}$</div></foreignObject>
  <foreignObject x="78" y="252" width="124" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{refraction}$</div></foreignObject>
  <rect x="210" y="250" width="130" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="214" y="251.5" width="122" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Snell's law}$</div></foreignObject>
  <path d="M4,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,219)">
  <rect x="1" y="32" width="62" height="30" fill="#dfe6d5"/>
  <path d="M1,32 H63" fill="none" stroke="#1a4b2e" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V60" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M5,56 L32,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M26.6,33.3 L32,32 L30.2,37.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,32 L59,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M56.9,50.9 L59,56 L53.4,54.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,45 A13,13 0 0 1 22.3,40.7" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="48" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha_\text{r}$</div></foreignObject>
  <foreignObject x="47" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_2$</div></foreignObject>
  <foreignObject x="0" y="34" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$n_1$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light cannot get}$</div></foreignObject>
  <foreignObject x="436" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{out of a medium}$</div></foreignObject>
  <foreignObject x="436" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{total reflection}$</div></foreignObject>
  <rect x="436" y="274" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="275.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\sin\alpha_\text{r} = n_2/n_1$</div></foreignObject>
  <path d="M362,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,219)">
  <path d="M24,4 V15 M24,23 V28 M24,36 V41 M24,49 V60" fill="none" stroke="#1a4b2e" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M1,40 L20,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M15.2,37.4 L20,40 L15.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L62,40" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,37.4 L62,40 L57.2,42.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M28,40 L58,18" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.5,18.7 L58,18 L55.7,23.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M46,40 A18,18 0 0 0 42.6,29.4" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="48" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M16,19 V32 M13,19 h6 M13,32 h6" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="18" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="794" y="213" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light hits a grating}$</div></foreignObject>
  <foreignObject x="794" y="238" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{interference}$</div></foreignObject>
  <rect x="794" y="263" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="264.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$d\sin\alpha = n\lambda$</div></foreignObject>
  <path d="M720,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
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
```

where $c = 3.00 \cdot 10^8\,\text{m/s}$, $f$ is the frequency, $\lambda$ the wavelength, $T$ the absolute temperature ($\text{K}$), $b = 2.898 \cdot 10^{-3}\,\text{m} \cdot \text{K}$, $n = \tfrac{c}{v}$ the refractive index and $v$ the speed of light in the material, $\alpha_1$ and $\alpha_2$ the angles of incidence and refraction from the normal, $d$ the grating constant, in the grating equation $\alpha$ the direction of a maximum and $n = 0, 1, 2, \ldots$ its order (here $n$ is not the refractive index; in exercises and exam answers the order is $k$). In a thin film the path difference is $2nd$ when the light arrives almost perpendicularly. When only one of the reflections inverts the wave, $2nd = \left(k + \tfrac12\right)\lambda$ gives constructive interference; when both invert it, $2nd = k\lambda$.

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
  <foreignObject x="331.5" y="205.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\alpha_1 > \alpha_\text{r}$</div></foreignObject>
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

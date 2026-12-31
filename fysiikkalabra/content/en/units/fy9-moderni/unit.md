# Quantum phenomena, the nucleus and radiation

> **Why** do the bright red grow lights of a greenhouse not damage the DNA of the plants or of the gardener, even though their power is kilowatts, while even weak X-rays can?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a glass greenhouse on a snowy winter night. There are stars in the dark sky and spruce forest in the background. Under the roof of the greenhouse are rows of red and blue LED lamps whose light fills the greenhouse with a pink glow. Inside, rows of tomato plants with red tomatoes are growing. The light is reflected on the snow in front of the greenhouse." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-moderni-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

What joins the phenomena of the module is **quantised energy**. Light exchanges energy with matter as photons whose energy is $E = hf$, and one photon gives its energy to one electron. The electrons of an atom and the nucleons of a nucleus can only be in certain energy states, so in transitions a photon of a definite energy is created or disappears. The differences between electron levels are electronvolts, the energies of nuclear levels and nuclear reactions millions of electronvolts. In the nucleus mass and energy are linked: $E = mc^2$.

```pysahdy
To how many electrons does one photon give its energy?
---
One photon gives its energy to one electron.
```

<svg data-fig="kartta" viewBox="0 0 344 796" role="img" aria-label="Recognition chart: how do I know which law to use? First see which quantity the task gives, then which sign fits. Beside each sign is a picture. Photon frequency or wavelength: the photon energy is Planck&#x27;s constant times the frequency. The picture shows a light wave with its wavelength lambda marked and a photon energy of h f. Light releases electrons: in the photoelectric effect the photon energy is the work function plus the greatest kinetic energy of the electron. The picture shows light hitting a metal plate and an electron with kinetic energy E k leaving it. An atom emits or absorbs: a quantum jump, the photon energy is the difference of the upper and the lower energy level. The picture shows two energy levels, E y and E a, and a photon of energy h f leaving between them. A nucleus decays over time: the law of decay, the amount left is the initial amount times e to the power of minus the decay constant times time. The picture shows a falling exponential curve starting at N zero. How many decays per second: activity is the decay constant times the number of nuclei. The picture shows a set of N nuclei giving off radiation, the activity A. Mass difference of a nuclear reaction: the released energy is the mass difference times the square of the speed of light. The picture shows mass m one turning into two lighter particles, the mass difference delta m, and energy E released. The kind of radiation is taken into account: the equivalent dose is the radiation weighting factor times the absorbed dose. The picture shows three different kinds of radiation, alpha, beta and gamma. The distance from the source changes: the dose rate of a point source is inversely proportional to the square of the distance. The picture shows a point source radiating in all directions with the distances r and two r marked. Radiation passes through matter: the attenuation law, the intensity is the initial intensity times e to the power of minus the attenuation coefficient times the thickness. The picture shows a wide beam I zero narrowing to a thinner beam I after passing a layer of thickness d." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{which quantity is given? then the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,59)">
  <path d="M3.0,26.0 L3.6,24.3 L4.2,22.6 L4.8,21.0 L5.4,19.5 L6.0,18.2 L6.6,17.1 L7.2,16.2 L7.8,15.5 L8.4,15.1 L9.0,15.0 L9.6,15.1 L10.2,15.5 L10.8,16.2 L11.4,17.1 L12.0,18.2 L12.6,19.5 L13.2,21.0 L13.8,22.6 L14.4,24.3 L15.0,26.0 L15.6,27.7 L16.2,29.4 L16.8,31.0 L17.4,32.5 L18.0,33.8 L18.6,34.9 L19.2,35.8 L19.8,36.5 L20.4,36.9 L21.0,37.0 L21.6,36.9 L22.2,36.5 L22.8,35.8 L23.4,34.9 L24.0,33.8 L24.6,32.5 L25.2,31.0 L25.8,29.4 L26.4,27.7 L27.0,26.0 L27.6,24.3 L28.2,22.6 L28.8,21.0 L29.4,19.5 L30.0,18.2 L30.6,17.1 L31.2,16.2 L31.8,15.5 L32.4,15.1 L33.0,15.0 L33.6,15.1 L34.2,15.5 L34.8,16.2 L35.4,17.1 L36.0,18.2 L36.6,19.5 L37.2,21.0 L37.8,22.6 L38.4,24.3 L39.0,26.0 L39.6,27.7 L40.2,29.4 L40.8,31.0 L41.4,32.5 L42.0,33.8 L42.6,34.9 L43.2,35.8 L43.8,36.5 L44.4,36.9 L45.0,37.0 L45.6,36.9 L46.2,36.5 L46.8,35.8 L47.4,34.9 L48.0,33.8 L48.6,32.5 L49.2,31.0 L49.8,29.4 L50.4,27.7 L51.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60,26 l-7,-4.5 v9 Z" fill="#d76a10" stroke="#d76a10" stroke-width="1" stroke-linejoin="round"/>
  <path d="M9,30 V52 M33,30 V52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,47 H33 M9,43 v8 M33,43 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="16" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <foreignObject x="40" y="1" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frequency or}$</div></foreignObject>
  <foreignObject x="78" y="78" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wavelength of a photon}$</div></foreignObject>
  <foreignObject x="78" y="103" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{photon energy}$</div></foreignObject>
  <rect x="229" y="101" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="102.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <path d="M4,129.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,140)">
  <rect x="2" y="46" width="60" height="11" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3.0,26.0 L3.3,25.4 L3.5,24.8 L3.8,24.2 L4.0,23.6 L4.3,23.2 L4.6,22.8 L4.8,22.4 L5.1,22.2 L5.4,22.0 L5.6,22.0 L5.9,22.0 L6.2,22.2 L6.4,22.4 L6.7,22.8 L6.9,23.2 L7.2,23.6 L7.5,24.2 L7.7,24.8 L8.0,25.4 L8.2,26.0 L8.5,26.6 L8.8,27.2 L9.0,27.8 L9.3,28.4 L9.6,28.8 L9.8,29.2 L10.1,29.6 L10.3,29.8 L10.6,30.0 L10.9,30.0 L11.1,30.0 L11.4,29.8 L11.7,29.6 L11.9,29.2 L12.2,28.8 L12.4,28.4 L12.7,27.8 L13.0,27.2 L13.2,26.6 L13.5,26.0 L13.8,25.4 L14.0,24.8 L14.3,24.2 L14.6,23.6 L14.8,23.2 L15.1,22.8 L15.3,22.4 L15.6,22.2 L15.9,22.0 L16.1,22.0 L16.4,22.0 L16.6,22.2 L16.9,22.4 L17.2,22.8 L17.4,23.2 L17.7,23.6 L18.0,24.2 L18.2,24.8 L18.5,25.4 L18.8,26.0 L19.0,26.6 L19.3,27.2 L19.5,27.8 L19.8,28.4 L20.1,28.8 L20.3,29.2 L20.6,29.6 L20.9,29.8 L21.1,30.0 L21.4,30.0 L21.6,30.0 L21.9,29.8 L22.2,29.6 L22.4,29.2 L22.7,28.8 L22.9,28.4 L23.2,27.8 L23.5,27.2 L23.7,26.6 L24.0,26.0" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,26 L32,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,36.5 L32,42 L27.5,38.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  <circle cx="39" cy="34" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,34 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39,27 L39,6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M36.4,10.8 L39,6 L41.6,10.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{k}$</div></foreignObject>
  <foreignObject x="50" y="30" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="78" y="134" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light ejects electrons}$</div></foreignObject>
  <foreignObject x="78" y="159" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{photoelectric effect}$</div></foreignObject>
  <rect x="78" y="184" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="185.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <path d="M4,213.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,224)">
  <path d="M18,12 H50 M18,52 H50" fill="none" stroke="#1a4b2e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{u}$</div></foreignObject>
  <foreignObject x="0" y="45" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{l}$</div></foreignObject>
  <path d="M26,15 L26,49" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.6,44.2 L26,49 L23.4,44.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,32 q4,-8 8,0 t8,0 t8,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,32 L63,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,29.4 L63,32 L58.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="36" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="218" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{an atom emits or absorbs}$</div></foreignObject>
  <foreignObject x="78" y="243" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{quantum jump}$</div></foreignObject>
  <rect x="78" y="268" width="160" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="269.5" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{u} - E_\text{l}$</div></foreignObject>
  <path d="M4,297.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,302)">
  <path d="M13,52 L62,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,49.8 L62,52 L58.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,52 L13,4" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M10.8,7.9 L13,4 L15.2,7.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="18.5" y="-1" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="-3.5" y="8" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_0$</div></foreignObject>
  <path d="M13.0,14.0 L14.1,16.7 L15.2,19.3 L16.3,21.7 L17.4,23.8 L18.5,25.9 L19.6,27.8 L20.7,29.5 L21.8,31.1 L22.9,32.7 L24.0,34.1 L25.1,35.3 L26.2,36.6 L27.3,37.7 L28.4,38.7 L29.5,39.7 L30.6,40.6 L31.7,41.4 L32.8,42.1 L33.9,42.9 L35.0,43.5 L36.1,44.1 L37.2,44.7 L38.3,45.2 L39.4,45.7 L40.5,46.2 L41.6,46.6 L42.7,47.0 L43.8,47.3 L44.9,47.7 L46.0,48.0 L47.1,48.3 L48.2,48.6 L49.3,48.8 L50.4,49.0 L51.5,49.2 L52.6,49.4 L53.7,49.6 L54.8,49.8 L55.9,50.0 L57.0,50.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="310" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a nucleus decays as time passes}$</div></foreignObject>
  <foreignObject x="78" y="335" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{decay law}$</div></foreignObject>
  <rect x="191" y="333" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="334.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <path d="M4,369.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,374)">
  <circle cx="11" cy="28" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="21" cy="24" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="16" cy="37" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="27" cy="33" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="6" cy="38" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="24" cy="44" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="13" cy="47" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <path d="M34,27 L55,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,11.0 L55,10 L52.9,15.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,34 L60,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,31.4 L60,34 L55.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,40.5 L55,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.7,51.0 L55,56 L49.5,55.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="3" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="38" y="49" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="382" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{how many decays per second}$</div></foreignObject>
  <foreignObject x="78" y="407" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{activity}$</div></foreignObject>
  <rect x="191" y="405" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="406.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <path d="M4,441.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,463)">
  <circle cx="13" cy="27" r="12" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="20" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m_1$</div></foreignObject>
  <path d="M28,27 L37,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="47" cy="15" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="47" cy="39" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M44,55 q2.5,-6 5,0 t5,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,55 L63,55" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,52.4 L63,55 L58.2,57.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  <foreignObject x="3" y="45" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta m$</div></foreignObject>
  </g>
  <foreignObject x="78" y="446" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mass difference of}$</div></foreignObject>
  <foreignObject x="78" y="468" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a nuclear reaction}$</div></foreignObject>
  <foreignObject x="78" y="493" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{released energy}$</div></foreignObject>
  <rect x="78" y="518" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="519.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <path d="M4,547.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,558)">
  <path d="M4,12 L28,12" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round"/>
  <path d="M21.0,8.2 L28,12 L21.0,15.8" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="4" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M4,32 L46,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,29.4 L46,32 L41.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="24" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\beta$</div></foreignObject>
  <path d="M4.0,52.0 L4.4,50.8 L4.8,49.7 L5.3,48.7 L5.7,47.9 L6.1,47.3 L6.5,47.0 L7.0,47.0 L7.4,47.3 L7.8,47.9 L8.2,48.7 L8.7,49.7 L9.1,50.9 L9.5,52.1 L9.9,53.3 L10.4,54.4 L10.8,55.4 L11.2,56.2 L11.7,56.7 L12.1,57.0 L12.5,56.9 L12.9,56.6 L13.3,56.0 L13.8,55.2 L14.2,54.2 L14.6,53.1 L15.1,51.9 L15.5,50.7 L15.9,49.5 L16.3,48.6 L16.8,47.8 L17.2,47.3 L17.6,47.0 L18.0,47.1 L18.4,47.4 L18.9,48.0 L19.3,48.8 L19.7,49.9 L20.1,51.0 L20.6,52.2 L21.0,53.4 L21.4,54.5 L21.9,55.5 L22.3,56.2 L22.7,56.8 L23.1,57.0 L23.6,56.9 L24.0,56.6 L24.4,56.0 L24.8,55.1 L25.2,54.1 L25.7,52.9 L26.1,51.7 L26.5,50.5 L26.9,49.4 L27.4,48.5 L27.8,47.7 L28.2,47.2 L28.6,47.0 L29.1,47.1 L29.5,47.5 L29.9,48.1 L30.4,48.9 L30.8,50.0 L31.2,51.1 L31.6,52.4 L32.0,53.5 L32.5,54.6 L32.9,55.6 L33.3,56.3 L33.8,56.8 L34.2,57.0 L34.6,56.9 L35.0,56.5 L35.5,55.9 L35.9,55.0 L36.3,53.9 L36.7,52.8 L37.1,51.6 L37.6,50.4 L38.0,49.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,52 L46,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,49.4 L46,52 L41.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="44" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\gamma$</div></foreignObject>
  </g>
  <foreignObject x="78" y="552" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the type of radiation matters}$</div></foreignObject>
  <foreignObject x="78" y="577" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equivalent dose}$</div></foreignObject>
  <rect x="78" y="602" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="603.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <path d="M4,631.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,639)">
  <circle cx="6" cy="26" r="4.5" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M13.1,22.2 L55.4,-0.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.0,26.0 L62.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13.1,29.8 L55.4,52.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27.2,14.7 A24,24 0 0 1 27.2,37.3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M48.4,3.5 A48,48 0 0 1 48.4,48.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,31 V60" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 2"/>
  <path d="M6,53 H30 M30,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="54" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="43" y="49" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$2r$</div></foreignObject>
  </g>
  <foreignObject x="78" y="636" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the distance from}$</div></foreignObject>
  <foreignObject x="78" y="658" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the source changes}$</div></foreignObject>
  <foreignObject x="78" y="683" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{point source}$</div></foreignObject>
  <rect x="220" y="681" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="224" y="682.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <path d="M4,709.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,720)">
  <rect x="22" y="6" width="20" height="40" rx="2" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M1,26 L20,26" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round"/>
  <path d="M12.1,21.7 L20,26 L12.1,30.3" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44,26 L62,26" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,23.4 L62,26 L57.2,28.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="2" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_0$</div></foreignObject>
  <foreignObject x="50" y="5" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M22,53 H42 M22,49 v8 M42,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="47" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="714" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{radiation passes through matter}$</div></foreignObject>
  <foreignObject x="78" y="739" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{attenuation}$</div></foreignObject>
  <rect x="78" y="764" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="765.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu d}$</div></foreignObject>
  <path d="M4,793.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 474" role="img" aria-label="Recognition chart: how do I know which law to use? First see which quantity the task gives, then which sign fits. Beside each sign is a picture. Photon frequency or wavelength: the photon energy is Planck&#x27;s constant times the frequency. The picture shows a light wave with its wavelength lambda marked and a photon energy of h f. Light releases electrons: in the photoelectric effect the photon energy is the work function plus the greatest kinetic energy of the electron. The picture shows light hitting a metal plate and an electron with kinetic energy E k leaving it. An atom emits or absorbs: a quantum jump, the photon energy is the difference of the upper and the lower energy level. The picture shows two energy levels, E y and E a, and a photon of energy h f leaving between them. A nucleus decays over time: the law of decay, the amount left is the initial amount times e to the power of minus the decay constant times time. The picture shows a falling exponential curve starting at N zero. How many decays per second: activity is the decay constant times the number of nuclei. The picture shows a set of N nuclei giving off radiation, the activity A. Mass difference of a nuclear reaction: the released energy is the mass difference times the square of the speed of light. The picture shows mass m one turning into two lighter particles, the mass difference delta m, and energy E released. The kind of radiation is taken into account: the equivalent dose is the radiation weighting factor times the absorbed dose. The picture shows three different kinds of radiation, alpha, beta and gamma. The distance from the source changes: the dose rate of a point source is inversely proportional to the square of the distance. The picture shows a point source radiating in all directions with the distances r and two r marked. Radiation passes through matter: the attenuation law, the intensity is the initial intensity times e to the power of minus the attenuation coefficient times the thickness. The picture shows a wide beam I zero narrowing to a thinner beam I after passing a layer of thickness d." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{which quantity is given? then the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M3.0,26.0 L3.6,24.3 L4.2,22.6 L4.8,21.0 L5.4,19.5 L6.0,18.2 L6.6,17.1 L7.2,16.2 L7.8,15.5 L8.4,15.1 L9.0,15.0 L9.6,15.1 L10.2,15.5 L10.8,16.2 L11.4,17.1 L12.0,18.2 L12.6,19.5 L13.2,21.0 L13.8,22.6 L14.4,24.3 L15.0,26.0 L15.6,27.7 L16.2,29.4 L16.8,31.0 L17.4,32.5 L18.0,33.8 L18.6,34.9 L19.2,35.8 L19.8,36.5 L20.4,36.9 L21.0,37.0 L21.6,36.9 L22.2,36.5 L22.8,35.8 L23.4,34.9 L24.0,33.8 L24.6,32.5 L25.2,31.0 L25.8,29.4 L26.4,27.7 L27.0,26.0 L27.6,24.3 L28.2,22.6 L28.8,21.0 L29.4,19.5 L30.0,18.2 L30.6,17.1 L31.2,16.2 L31.8,15.5 L32.4,15.1 L33.0,15.0 L33.6,15.1 L34.2,15.5 L34.8,16.2 L35.4,17.1 L36.0,18.2 L36.6,19.5 L37.2,21.0 L37.8,22.6 L38.4,24.3 L39.0,26.0 L39.6,27.7 L40.2,29.4 L40.8,31.0 L41.4,32.5 L42.0,33.8 L42.6,34.9 L43.2,35.8 L43.8,36.5 L44.4,36.9 L45.0,37.0 L45.6,36.9 L46.2,36.5 L46.8,35.8 L47.4,34.9 L48.0,33.8 L48.6,32.5 L49.2,31.0 L49.8,29.4 L50.4,27.7 L51.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60,26 l-7,-4.5 v9 Z" fill="#d76a10" stroke="#d76a10" stroke-width="1" stroke-linejoin="round"/>
  <path d="M9,30 V52 M33,30 V52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,47 H33 M9,43 v8 M33,43 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="16" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <foreignObject x="40" y="1" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="37" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frequency or}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wavelength of a photon}$</div></foreignObject>
  <foreignObject x="78" y="84" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{photon energy}$</div></foreignObject>
  <rect x="229" y="82" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="83.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="2" y="46" width="60" height="11" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3.0,26.0 L3.3,25.4 L3.5,24.8 L3.8,24.2 L4.0,23.6 L4.3,23.2 L4.6,22.8 L4.8,22.4 L5.1,22.2 L5.4,22.0 L5.6,22.0 L5.9,22.0 L6.2,22.2 L6.4,22.4 L6.7,22.8 L6.9,23.2 L7.2,23.6 L7.5,24.2 L7.7,24.8 L8.0,25.4 L8.2,26.0 L8.5,26.6 L8.8,27.2 L9.0,27.8 L9.3,28.4 L9.6,28.8 L9.8,29.2 L10.1,29.6 L10.3,29.8 L10.6,30.0 L10.9,30.0 L11.1,30.0 L11.4,29.8 L11.7,29.6 L11.9,29.2 L12.2,28.8 L12.4,28.4 L12.7,27.8 L13.0,27.2 L13.2,26.6 L13.5,26.0 L13.8,25.4 L14.0,24.8 L14.3,24.2 L14.6,23.6 L14.8,23.2 L15.1,22.8 L15.3,22.4 L15.6,22.2 L15.9,22.0 L16.1,22.0 L16.4,22.0 L16.6,22.2 L16.9,22.4 L17.2,22.8 L17.4,23.2 L17.7,23.6 L18.0,24.2 L18.2,24.8 L18.5,25.4 L18.8,26.0 L19.0,26.6 L19.3,27.2 L19.5,27.8 L19.8,28.4 L20.1,28.8 L20.3,29.2 L20.6,29.6 L20.9,29.8 L21.1,30.0 L21.4,30.0 L21.6,30.0 L21.9,29.8 L22.2,29.6 L22.4,29.2 L22.7,28.8 L22.9,28.4 L23.2,27.8 L23.5,27.2 L23.7,26.6 L24.0,26.0" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,26 L32,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,36.5 L32,42 L27.5,38.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  <circle cx="39" cy="34" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,34 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39,27 L39,6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M36.4,10.8 L39,6 L41.6,10.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{k}$</div></foreignObject>
  <foreignObject x="50" y="30" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light ejects electrons}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{photoelectric effect}$</div></foreignObject>
  <rect x="436" y="84" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,124)">
  <path d="M18,12 H50 M18,52 H50" fill="none" stroke="#1a4b2e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{u}$</div></foreignObject>
  <foreignObject x="0" y="45" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{l}$</div></foreignObject>
  <path d="M26,15 L26,49" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.6,44.2 L26,49 L23.4,44.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,32 q4,-8 8,0 t8,0 t8,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,32 L63,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,29.4 L63,32 L58.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="36" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{an atom emits or absorbs}$</div></foreignObject>
  <foreignObject x="78" y="143" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{quantum jump}$</div></foreignObject>
  <rect x="78" y="168" width="160" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="169.5" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{u} - E_\text{l}$</div></foreignObject>
  <path d="M4,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,124)">
  <path d="M13,52 L62,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,49.8 L62,52 L58.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,52 L13,4" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M10.8,7.9 L13,4 L15.2,7.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="18.5" y="-1" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="-3.5" y="8" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_0$</div></foreignObject>
  <path d="M13.0,14.0 L14.1,16.7 L15.2,19.3 L16.3,21.7 L17.4,23.8 L18.5,25.9 L19.6,27.8 L20.7,29.5 L21.8,31.1 L22.9,32.7 L24.0,34.1 L25.1,35.3 L26.2,36.6 L27.3,37.7 L28.4,38.7 L29.5,39.7 L30.6,40.6 L31.7,41.4 L32.8,42.1 L33.9,42.9 L35.0,43.5 L36.1,44.1 L37.2,44.7 L38.3,45.2 L39.4,45.7 L40.5,46.2 L41.6,46.6 L42.7,47.0 L43.8,47.3 L44.9,47.7 L46.0,48.0 L47.1,48.3 L48.2,48.6 L49.3,48.8 L50.4,49.0 L51.5,49.2 L52.6,49.4 L53.7,49.6 L54.8,49.8 L55.9,50.0 L57.0,50.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="132" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a nucleus decays as time passes}$</div></foreignObject>
  <foreignObject x="436" y="157" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{decay law}$</div></foreignObject>
  <rect x="549" y="155" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="553" y="156.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <path d="M362,197.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,219)">
  <circle cx="11" cy="28" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="21" cy="24" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="16" cy="37" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="27" cy="33" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="6" cy="38" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="24" cy="44" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="13" cy="47" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <path d="M34,27 L55,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,11.0 L55,10 L52.9,15.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,34 L60,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,31.4 L60,34 L55.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,40.5 L55,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.7,51.0 L55,56 L49.5,55.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="3" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="38" y="49" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="78" y="227" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{how many decays per second}$</div></foreignObject>
  <foreignObject x="78" y="252" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{activity}$</div></foreignObject>
  <rect x="191" y="250" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="251.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <path d="M4,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,219)">
  <circle cx="13" cy="27" r="12" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="20" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m_1$</div></foreignObject>
  <path d="M28,27 L37,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="47" cy="15" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="47" cy="39" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M44,55 q2.5,-6 5,0 t5,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,55 L63,55" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,52.4 L63,55 L58.2,57.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  <foreignObject x="3" y="45" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta m$</div></foreignObject>
  </g>
  <foreignObject x="436" y="202" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mass difference of}$</div></foreignObject>
  <foreignObject x="436" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a nuclear reaction}$</div></foreignObject>
  <foreignObject x="436" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{released energy}$</div></foreignObject>
  <rect x="436" y="274" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="275.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <path d="M362,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,314)">
  <path d="M4,12 L28,12" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round"/>
  <path d="M21.0,8.2 L28,12 L21.0,15.8" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="4" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M4,32 L46,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,29.4 L46,32 L41.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="24" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\beta$</div></foreignObject>
  <path d="M4.0,52.0 L4.4,50.8 L4.8,49.7 L5.3,48.7 L5.7,47.9 L6.1,47.3 L6.5,47.0 L7.0,47.0 L7.4,47.3 L7.8,47.9 L8.2,48.7 L8.7,49.7 L9.1,50.9 L9.5,52.1 L9.9,53.3 L10.4,54.4 L10.8,55.4 L11.2,56.2 L11.7,56.7 L12.1,57.0 L12.5,56.9 L12.9,56.6 L13.3,56.0 L13.8,55.2 L14.2,54.2 L14.6,53.1 L15.1,51.9 L15.5,50.7 L15.9,49.5 L16.3,48.6 L16.8,47.8 L17.2,47.3 L17.6,47.0 L18.0,47.1 L18.4,47.4 L18.9,48.0 L19.3,48.8 L19.7,49.9 L20.1,51.0 L20.6,52.2 L21.0,53.4 L21.4,54.5 L21.9,55.5 L22.3,56.2 L22.7,56.8 L23.1,57.0 L23.6,56.9 L24.0,56.6 L24.4,56.0 L24.8,55.1 L25.2,54.1 L25.7,52.9 L26.1,51.7 L26.5,50.5 L26.9,49.4 L27.4,48.5 L27.8,47.7 L28.2,47.2 L28.6,47.0 L29.1,47.1 L29.5,47.5 L29.9,48.1 L30.4,48.9 L30.8,50.0 L31.2,51.1 L31.6,52.4 L32.0,53.5 L32.5,54.6 L32.9,55.6 L33.3,56.3 L33.8,56.8 L34.2,57.0 L34.6,56.9 L35.0,56.5 L35.5,55.9 L35.9,55.0 L36.3,53.9 L36.7,52.8 L37.1,51.6 L37.6,50.4 L38.0,49.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,52 L46,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,49.4 L46,52 L41.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="44" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\gamma$</div></foreignObject>
  </g>
  <foreignObject x="78" y="308" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the type of radiation matters}$</div></foreignObject>
  <foreignObject x="78" y="333" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equivalent dose}$</div></foreignObject>
  <rect x="78" y="358" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="359.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <path d="M4,387.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,314)">
  <circle cx="6" cy="26" r="4.5" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M13.1,22.2 L55.4,-0.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.0,26.0 L62.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13.1,29.8 L55.4,52.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27.2,14.7 A24,24 0 0 1 27.2,37.3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M48.4,3.5 A48,48 0 0 1 48.4,48.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,31 V60" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 2"/>
  <path d="M6,53 H30 M30,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="54" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="43" y="49" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$2r$</div></foreignObject>
  </g>
  <foreignObject x="436" y="311" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the distance from}$</div></foreignObject>
  <foreignObject x="436" y="333" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the source changes}$</div></foreignObject>
  <foreignObject x="436" y="358" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{point source}$</div></foreignObject>
  <rect x="578" y="356" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="582" y="357.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <path d="M362,387.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,398)">
  <rect x="22" y="6" width="20" height="40" rx="2" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M1,26 L20,26" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round"/>
  <path d="M12.1,21.7 L20,26 L12.1,30.3" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44,26 L62,26" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,23.4 L62,26 L57.2,28.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="2" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_0$</div></foreignObject>
  <foreignObject x="50" y="5" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M22,53 H42 M22,49 v8 M42,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="47" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="78" y="392" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{radiation passes through matter}$</div></foreignObject>
  <foreignObject x="78" y="417" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{attenuation}$</div></foreignObject>
  <rect x="78" y="442" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="443.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu d}$</div></foreignObject>
  <path d="M4,471.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 306" role="img" aria-label="Recognition chart: how do I know which law to use? First see which quantity the task gives, then which sign fits. Beside each sign is a picture. Photon frequency or wavelength: the photon energy is Planck&#x27;s constant times the frequency. The picture shows a light wave with its wavelength lambda marked and a photon energy of h f. Light releases electrons: in the photoelectric effect the photon energy is the work function plus the greatest kinetic energy of the electron. The picture shows light hitting a metal plate and an electron with kinetic energy E k leaving it. An atom emits or absorbs: a quantum jump, the photon energy is the difference of the upper and the lower energy level. The picture shows two energy levels, E y and E a, and a photon of energy h f leaving between them. A nucleus decays over time: the law of decay, the amount left is the initial amount times e to the power of minus the decay constant times time. The picture shows a falling exponential curve starting at N zero. How many decays per second: activity is the decay constant times the number of nuclei. The picture shows a set of N nuclei giving off radiation, the activity A. Mass difference of a nuclear reaction: the released energy is the mass difference times the square of the speed of light. The picture shows mass m one turning into two lighter particles, the mass difference delta m, and energy E released. The kind of radiation is taken into account: the equivalent dose is the radiation weighting factor times the absorbed dose. The picture shows three different kinds of radiation, alpha, beta and gamma. The distance from the source changes: the dose rate of a point source is inversely proportional to the square of the distance. The picture shows a point source radiating in all directions with the distances r and two r marked. Radiation passes through matter: the attenuation law, the intensity is the initial intensity times e to the power of minus the attenuation coefficient times the thickness. The picture shows a wide beam I zero narrowing to a thinner beam I after passing a layer of thickness d." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{which quantity is given? then the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,40)">
  <path d="M3.0,26.0 L3.6,24.3 L4.2,22.6 L4.8,21.0 L5.4,19.5 L6.0,18.2 L6.6,17.1 L7.2,16.2 L7.8,15.5 L8.4,15.1 L9.0,15.0 L9.6,15.1 L10.2,15.5 L10.8,16.2 L11.4,17.1 L12.0,18.2 L12.6,19.5 L13.2,21.0 L13.8,22.6 L14.4,24.3 L15.0,26.0 L15.6,27.7 L16.2,29.4 L16.8,31.0 L17.4,32.5 L18.0,33.8 L18.6,34.9 L19.2,35.8 L19.8,36.5 L20.4,36.9 L21.0,37.0 L21.6,36.9 L22.2,36.5 L22.8,35.8 L23.4,34.9 L24.0,33.8 L24.6,32.5 L25.2,31.0 L25.8,29.4 L26.4,27.7 L27.0,26.0 L27.6,24.3 L28.2,22.6 L28.8,21.0 L29.4,19.5 L30.0,18.2 L30.6,17.1 L31.2,16.2 L31.8,15.5 L32.4,15.1 L33.0,15.0 L33.6,15.1 L34.2,15.5 L34.8,16.2 L35.4,17.1 L36.0,18.2 L36.6,19.5 L37.2,21.0 L37.8,22.6 L38.4,24.3 L39.0,26.0 L39.6,27.7 L40.2,29.4 L40.8,31.0 L41.4,32.5 L42.0,33.8 L42.6,34.9 L43.2,35.8 L43.8,36.5 L44.4,36.9 L45.0,37.0 L45.6,36.9 L46.2,36.5 L46.8,35.8 L47.4,34.9 L48.0,33.8 L48.6,32.5 L49.2,31.0 L49.8,29.4 L50.4,27.7 L51.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M60,26 l-7,-4.5 v9 Z" fill="#d76a10" stroke="#d76a10" stroke-width="1" stroke-linejoin="round"/>
  <path d="M9,30 V52 M33,30 V52" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M9,47 H33 M9,43 v8 M33,43 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="16" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <foreignObject x="40" y="1" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="78" y="37" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frequency or}$</div></foreignObject>
  <foreignObject x="78" y="59" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wavelength of a photon}$</div></foreignObject>
  <foreignObject x="78" y="84" width="143" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{photon energy}$</div></foreignObject>
  <rect x="229" y="82" width="100" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="233" y="83.5" width="92" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = hf$</div></foreignObject>
  <path d="M4,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,40)">
  <rect x="2" y="46" width="60" height="11" rx="1" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M3.0,26.0 L3.3,25.4 L3.5,24.8 L3.8,24.2 L4.0,23.6 L4.3,23.2 L4.6,22.8 L4.8,22.4 L5.1,22.2 L5.4,22.0 L5.6,22.0 L5.9,22.0 L6.2,22.2 L6.4,22.4 L6.7,22.8 L6.9,23.2 L7.2,23.6 L7.5,24.2 L7.7,24.8 L8.0,25.4 L8.2,26.0 L8.5,26.6 L8.8,27.2 L9.0,27.8 L9.3,28.4 L9.6,28.8 L9.8,29.2 L10.1,29.6 L10.3,29.8 L10.6,30.0 L10.9,30.0 L11.1,30.0 L11.4,29.8 L11.7,29.6 L11.9,29.2 L12.2,28.8 L12.4,28.4 L12.7,27.8 L13.0,27.2 L13.2,26.6 L13.5,26.0 L13.8,25.4 L14.0,24.8 L14.3,24.2 L14.6,23.6 L14.8,23.2 L15.1,22.8 L15.3,22.4 L15.6,22.2 L15.9,22.0 L16.1,22.0 L16.4,22.0 L16.6,22.2 L16.9,22.4 L17.2,22.8 L17.4,23.2 L17.7,23.6 L18.0,24.2 L18.2,24.8 L18.5,25.4 L18.8,26.0 L19.0,26.6 L19.3,27.2 L19.5,27.8 L19.8,28.4 L20.1,28.8 L20.3,29.2 L20.6,29.6 L20.9,29.8 L21.1,30.0 L21.4,30.0 L21.6,30.0 L21.9,29.8 L22.2,29.6 L22.4,29.2 L22.7,28.8 L22.9,28.4 L23.2,27.8 L23.5,27.2 L23.7,26.6 L24.0,26.0" fill="none" stroke="#d76a10" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M24,26 L32,42" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,36.5 L32,42 L27.5,38.9" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="4" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  <circle cx="39" cy="34" r="5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M36,34 h6" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M39,27 L39,6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M36.4,10.8 L39,6 L41.6,10.8" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="5" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{k}$</div></foreignObject>
  <foreignObject x="50" y="30" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$W$</div></foreignObject>
  </g>
  <foreignObject x="436" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{light ejects electrons}$</div></foreignObject>
  <foreignObject x="436" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{photoelectric effect}$</div></foreignObject>
  <rect x="436" y="84" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="85.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = W + E_\text{k,max}$</div></foreignObject>
  <path d="M362,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,40)">
  <path d="M18,12 H50 M18,52 H50" fill="none" stroke="#1a4b2e" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="0" y="5" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{u}$</div></foreignObject>
  <foreignObject x="0" y="45" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E_\text{l}$</div></foreignObject>
  <path d="M26,15 L26,49" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M28.6,44.2 L26,49 L23.4,44.2" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,32 q4,-8 8,0 t8,0 t8,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M56,32 L63,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,29.4 L63,32 L58.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="39" y="36" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$hf$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{an atom emits or absorbs}$</div></foreignObject>
  <foreignObject x="794" y="59" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{quantum jump}$</div></foreignObject>
  <rect x="794" y="84" width="160" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="85.5" width="152" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$hf = E_\text{u} - E_\text{l}$</div></foreignObject>
  <path d="M720,113.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,135)">
  <path d="M13,52 L62,52" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M58.1,49.8 L62,52 L58.1,54.2" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13,52 L13,4" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round"/>
  <path d="M10.8,7.9 L13,4 L15.2,7.9" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="53" width="13" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$t$</div></foreignObject>
  <foreignObject x="18.5" y="-1" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="-3.5" y="8" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N_0$</div></foreignObject>
  <path d="M13.0,14.0 L14.1,16.7 L15.2,19.3 L16.3,21.7 L17.4,23.8 L18.5,25.9 L19.6,27.8 L20.7,29.5 L21.8,31.1 L22.9,32.7 L24.0,34.1 L25.1,35.3 L26.2,36.6 L27.3,37.7 L28.4,38.7 L29.5,39.7 L30.6,40.6 L31.7,41.4 L32.8,42.1 L33.9,42.9 L35.0,43.5 L36.1,44.1 L37.2,44.7 L38.3,45.2 L39.4,45.7 L40.5,46.2 L41.6,46.6 L42.7,47.0 L43.8,47.3 L44.9,47.7 L46.0,48.0 L47.1,48.3 L48.2,48.6 L49.3,48.8 L50.4,49.0 L51.5,49.2 L52.6,49.4 L53.7,49.6 L54.8,49.8 L55.9,50.0 L57.0,50.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="143" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a nucleus decays as time passes}$</div></foreignObject>
  <foreignObject x="78" y="168" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{decay law}$</div></foreignObject>
  <rect x="191" y="166" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="195" y="167.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$N = N_0 e^{-\lambda t}$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,135)">
  <circle cx="11" cy="28" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="21" cy="24" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="16" cy="37" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="27" cy="33" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="6" cy="38" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="24" cy="44" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <circle cx="13" cy="47" r="4" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.3"/>
  <path d="M34,27 L55,10" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M49.6,11.0 L55,10 L52.9,15.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,34 L60,34" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M55.2,31.4 L60,34 L55.2,36.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34,40.5 L55,56" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M52.7,51.0 L55,56 L49.5,55.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="3.5" y="3" width="11" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$N$</div></foreignObject>
  <foreignObject x="38" y="49" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$A$</div></foreignObject>
  </g>
  <foreignObject x="436" y="143" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{how many decays per second}$</div></foreignObject>
  <foreignObject x="436" y="168" width="105" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{activity}$</div></foreignObject>
  <rect x="549" y="166" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="553" y="167.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$A = \lambda N$</div></foreignObject>
  <path d="M362,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,135)">
  <circle cx="13" cy="27" r="12" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="4" y="20" width="18" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m_1$</div></foreignObject>
  <path d="M28,27 L37,27" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M32.2,24.4 L37,27 L32.2,29.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="47" cy="15" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="47" cy="39" r="7" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M44,55 q2.5,-6 5,0 t5,0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M53,55 L63,55" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M58.2,52.4 L63,55 L58.2,57.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="31" y="48" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$E$</div></foreignObject>
  <foreignObject x="3" y="45" width="22" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\Delta m$</div></foreignObject>
  </g>
  <foreignObject x="794" y="118" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mass difference of}$</div></foreignObject>
  <foreignObject x="794" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{a nuclear reaction}$</div></foreignObject>
  <foreignObject x="794" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{released energy}$</div></foreignObject>
  <rect x="794" y="190" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="191.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$E = \Delta m c^2$</div></foreignObject>
  <path d="M720,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,230)">
  <path d="M4,12 L28,12" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round"/>
  <path d="M21.0,8.2 L28,12 L21.0,15.8" fill="none" stroke="#d76a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="4" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\alpha$</div></foreignObject>
  <path d="M4,32 L46,32" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,29.4 L46,32 L41.2,34.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="24" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\beta$</div></foreignObject>
  <path d="M4.0,52.0 L4.4,50.8 L4.8,49.7 L5.3,48.7 L5.7,47.9 L6.1,47.3 L6.5,47.0 L7.0,47.0 L7.4,47.3 L7.8,47.9 L8.2,48.7 L8.7,49.7 L9.1,50.9 L9.5,52.1 L9.9,53.3 L10.4,54.4 L10.8,55.4 L11.2,56.2 L11.7,56.7 L12.1,57.0 L12.5,56.9 L12.9,56.6 L13.3,56.0 L13.8,55.2 L14.2,54.2 L14.6,53.1 L15.1,51.9 L15.5,50.7 L15.9,49.5 L16.3,48.6 L16.8,47.8 L17.2,47.3 L17.6,47.0 L18.0,47.1 L18.4,47.4 L18.9,48.0 L19.3,48.8 L19.7,49.9 L20.1,51.0 L20.6,52.2 L21.0,53.4 L21.4,54.5 L21.9,55.5 L22.3,56.2 L22.7,56.8 L23.1,57.0 L23.6,56.9 L24.0,56.6 L24.4,56.0 L24.8,55.1 L25.2,54.1 L25.7,52.9 L26.1,51.7 L26.5,50.5 L26.9,49.4 L27.4,48.5 L27.8,47.7 L28.2,47.2 L28.6,47.0 L29.1,47.1 L29.5,47.5 L29.9,48.1 L30.4,48.9 L30.8,50.0 L31.2,51.1 L31.6,52.4 L32.0,53.5 L32.5,54.6 L32.9,55.6 L33.3,56.3 L33.8,56.8 L34.2,57.0 L34.6,56.9 L35.0,56.5 L35.5,55.9 L35.9,55.0 L36.3,53.9 L36.7,52.8 L37.1,51.6 L37.6,50.4 L38.0,49.3" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M38,52 L46,52" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M41.2,49.4 L46,52 L41.2,54.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="50" y="44" width="12" height="16" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:13px;color:#1a4b2e">$\gamma$</div></foreignObject>
  </g>
  <foreignObject x="78" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the type of radiation matters}$</div></foreignObject>
  <foreignObject x="78" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{equivalent dose}$</div></foreignObject>
  <rect x="78" y="274" width="110" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="275.5" width="102" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$H = w_\text{R} D$</div></foreignObject>
  <path d="M4,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,230)">
  <circle cx="6" cy="26" r="4.5" fill="#d76a10" stroke="#1a4b2e" stroke-width="1.2"/>
  <path d="M13.1,22.2 L55.4,-0.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M14.0,26.0 L62.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M13.1,29.8 L55.4,52.3" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M27.2,14.7 A24,24 0 0 1 27.2,37.3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M48.4,3.5 A48,48 0 0 1 48.4,48.5" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M6,31 V60" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 2"/>
  <path d="M6,53 H30 M30,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="15" y="54" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$r$</div></foreignObject>
  <foreignObject x="43" y="49" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$2r$</div></foreignObject>
  </g>
  <foreignObject x="436" y="227" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the distance from}$</div></foreignObject>
  <foreignObject x="436" y="249" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{the source changes}$</div></foreignObject>
  <foreignObject x="436" y="274" width="134" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{point source}$</div></foreignObject>
  <rect x="578" y="272" width="120" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="582" y="273.5" width="112" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\dot{H} \propto 1/r^2$</div></foreignObject>
  <path d="M362,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,230)">
  <rect x="22" y="6" width="20" height="40" rx="2" fill="#7d9a86" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M1,26 L20,26" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round"/>
  <path d="M12.1,21.7 L20,26 L12.1,30.3" fill="none" stroke="#d76a10" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M44,26 L62,26" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M57.2,23.4 L62,26 L57.2,28.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="2" y="2" width="16" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I_0$</div></foreignObject>
  <foreignObject x="50" y="5" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  <path d="M22,53 H42 M22,49 v8 M42,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="47.5" y="47" width="9" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$d$</div></foreignObject>
  </g>
  <foreignObject x="794" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{radiation passes through matter}$</div></foreignObject>
  <foreignObject x="794" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{attenuation}$</div></foreignObject>
  <rect x="794" y="274" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="275.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$I = I_0 e^{-\mu d}$</div></foreignObject>
  <path d="M720,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

In a modern physics problem in the exam it pays to ask first what one particle does: what is the energy of one photon, which transition or decay happens and which numbers are conserved. Only then do you calculate how many photons or nuclei there are, that is the power, the activity or the dose.

This answers the opening question. The energy of a red photon of a grow light ($660\,\text{nm}$) is $E = \tfrac{hc}{\lambda} \approx 1.9\,\text{eV}$, which is much less than the ionisation energy of a water molecule, $12.6\,\text{eV}$. A larger power only brings more photons of the same kind, and not one of them frees an electron. The photon energy of a dental X-ray is about $60\,\text{keV}$, over $30\,000$ times as much, so a single photon can already ionise and damage DNA.

<svg data-fig="fotonit" viewBox="0 0 600 392" role="img" aria-label="Diagram, an energy axis on a logarithmic scale: the photon energy in electronvolts from a tenth to ten million, each division ten times the previous one. Visible light is a narrow coloured band 1.7–3.3 electronvolts, and the photon of red LED light is 1.9 electronvolts. A dashed line at 12.6 electronvolts is the ionisation energy of a water molecule: to its left a photon does not ionise water, to its right it does. The photon of a dental X-ray, about 60 kiloelectronvolts, and the gamma photon of caesium-137, 662 kiloelectronvolts, are far to the right. Brackets below the axis: the differences between the energy levels of the electrons of an atom are of the order of electronvolts, those of the nucleus of kilo- and megaelectronvolts." style="max-width:100%;font-size:24px">
  <defs><linearGradient id="fy9mo-vis" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c92a2a"/><stop offset="0.35" stop-color="#e8590c"/><stop offset="0.6" stop-color="#2b8a3e"/><stop offset="1" stop-color="#1971c2"/></linearGradient></defs>
  <rect x="184" y="92" width="374" height="104" fill="#f2a69c" fill-opacity="0.28"/>
  <rect x="130.5" y="182" width="18" height="28" fill="url(#fy9mo-vis)" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="40" y1="196" x2="576" y2="196" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M588,196 L575,202 L575,190 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="54" y1="196" x2="54" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="116" y1="196" x2="116" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="106" y="211.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="178" y1="196" x2="178" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="240" y1="196" x2="240" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="217.5" y="211.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10^{2}$</div></foreignObject>
  <line x1="302" y1="196" x2="302" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="364" y1="196" x2="364" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="341.5" y="211.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10^{4}$</div></foreignObject>
  <line x1="426" y1="196" x2="426" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="488" y1="196" x2="488" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="465.5" y="211.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10^{6}$</div></foreignObject>
  <line x1="550" y1="196" x2="550" y2="204" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="514" y="161.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$E\ (\text{eV})$</div></foreignObject>
  <line x1="184" y1="48" x2="184" y2="212" stroke="#1f2933" stroke-width="2" stroke-linecap="butt" stroke-dasharray="7 6"/>
  <foreignObject x="192" y="13.5" width="382" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{ionisation energy of water } 12.6\,\text{eV}$</div></foreignObject>
  <foreignObject x="0" y="55.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#2b8a3e">$\text{does not ionise}$</div></foreignObject>
  <foreignObject x="198" y="55.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\text{ionises}$</div></foreignObject>
  <line x1="133" y1="182" x2="133" y2="160" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="133" cy="182" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="12" y="97.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{red LED}$</div></foreignObject>
  <foreignObject x="12" y="127.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$1.9\,\text{eV}$</div></foreignObject>
  <line x1="412" y1="196" x2="412" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="412" cy="196" r="7.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="363" y="89.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{X-ray}$</div></foreignObject>
  <foreignObject x="356.5" y="119.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$60\,\text{keV}$</div></foreignObject>
  <line x1="477" y1="196" x2="477" y2="150" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <circle cx="477" cy="196" r="7.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="464" y="89.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{gamma}$</div></foreignObject>
  <foreignObject x="451.5" y="119.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$662\,\text{keV}$</div></foreignObject>
  <path d="M116,254 V262 H240 V254" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="86.5" y="271.5" width="183" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{electron levels}$</div></foreignObject>
  <path d="M364,254 V262 H550 V254" fill="none" stroke="#1f2933" stroke-width="2" stroke-linejoin="round"/>
  <foreignObject x="372" y="271.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{nuclear levels}$</div></foreignObject>
  <foreignObject x="124.5" y="311.5" width="283" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{visible light } 1.7\text{–}3.3\,\text{eV}$</div></foreignObject>
  <foreignObject x="380" y="347.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{logarithmic scale}$</div></foreignObject>
</svg>

## Formula: Photons, the nucleus and radiation

### The photon and the atom

```kaavat
photon energy :: E = hf = \frac{hc}{\lambda}
hf = W + E_\text{k,max}
hf = E_\text{u} - E_\text{l}
photon momentum :: p = \frac{E}{c} = \frac{h}{\lambda}
```

where $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$ is the Planck constant, $f$ the frequency, $\lambda$ the wavelength, $W$ the work function of the metal, $E_\text{k,max}$ the largest kinetic energy of an emitted electron, $E_\text{u}$ and $E_\text{l}$ the energies of the upper and the lower energy state and $p$ the momentum of the photon. Electrons are emitted only when $hf \geq W$. An atom absorbs only a photon whose energy is exactly the difference of levels, unless the photon ionises the atom. For hydrogen $E_n = -\tfrac{13.6\,\text{eV}}{n^2}$. At the threshold voltage of an LED $eU_\text{k} \approx hf$. Conversions: $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$ and $hc \approx 1240\,\text{eV}\,\text{nm}$.

```pysahdy
Are electrons released from a metal if the photon energy $hf$ is smaller than the work function $W$?
---
No, because electrons are released only when $hf \geq W$.
```

### The nucleus and decay

```kaavat
law of radioactive decay :: N = N_0 e^{-\lambda t}
activity :: A = \lambda N
decay constant :: \lambda = \frac{\ln 2}{T_{1/2}}
mass difference in a nuclear reaction :: \Delta m = m_\text{reactants} - m_\text{products}
energy released in a nuclear reaction :: E = \Delta m c^2
```

where $N$ is the number of undecayed nuclei at the time $t$, $N_0$ the number at the start, $T_{1/2}$ the half-life, $A$ the activity ($\text{Bq}$), $\lambda$ the decay constant, $\Delta m$ the mass difference and $E$ the energy released in the reaction. Because $e^{-\lambda T_{1/2}} = \tfrac12$, the decay law can also be written $N = N_0 \left(\tfrac12\right)^{t/T_{1/2}}$, and the same law holds for the activity, $A = A_0 e^{-\lambda t}$. In a decay equation the mass number and the charge number are conserved: in alpha decay $Z$ decreases by two and $A$ by four, in beta minus decay $Z$ increases by one. The decay law describes a large set of nuclei. The binding energy is $E_\text{B} = \Delta m\,c^2$, and $1\,\text{u} = 931.5\,\tfrac{\text{MeV}}{c^2}$. Fission and fusion release energy, because the binding energy per nucleon of the products is larger.

```pysahdy
What fraction of the nuclei has not decayed after the time $2T_{1/2}$?
---
By the decay law $N = N_0 \left(\tfrac12\right)^{t/T_{1/2}}$ we get $N = N_0 \left(\tfrac12\right)^{2} = \tfrac14 N_0$, that is, one quarter.
```

<svg data-fig="puolitus" viewBox="0 0 600 380" role="img" aria-label="Graph to scale: the remaining fraction as a function of the number n of half-lives or half-value thicknesses, n from zero to five. The curve starts at 1 and falls ever more gently. Dashed lines show that n = 1 gives a half, n = 2 a quarter and n = 3 an eighth. The curve approaches zero but does not reach it: decay and the attenuation of gamma radiation have no end point." style="max-width:100%;font-size:26px">
  <line x1="174" y1="312" x2="174" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="312" x2="248" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="322" y1="312" x2="322" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="396" y1="312" x2="396" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="470" y1="312" x2="470" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="281" x2="470" y2="281" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="249.5" x2="470" y2="249.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="218" x2="470" y2="218" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="187" x2="470" y2="187" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="156" x2="470" y2="156" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="124.5" x2="470" y2="124.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="93" x2="470" y2="93" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="62" x2="470" y2="62" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="312" x2="484" y2="312" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,312 L483,318 L483,306 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="313" x2="100" y2="48" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,36 L106,49 L94,49 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="174" y1="312" x2="174" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="163" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$1$</div></foreignObject>
  <line x1="248" y1="312" x2="248" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="237" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$2$</div></foreignObject>
  <line x1="322" y1="312" x2="322" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="311" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$3$</div></foreignObject>
  <line x1="396" y1="312" x2="396" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="385" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$4$</div></foreignObject>
  <line x1="470" y1="312" x2="470" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="459" y="320.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$5$</div></foreignObject>
  <line x1="93" y1="281" x2="100" y2="281" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="249.5" x2="100" y2="249.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="234" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$\tfrac14$</div></foreignObject>
  <line x1="93" y1="218" x2="100" y2="218" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="187" x2="100" y2="187" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="171.5" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$\tfrac12$</div></foreignObject>
  <line x1="93" y1="156" x2="100" y2="156" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="124.5" x2="100" y2="124.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="93" x2="100" y2="93" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="93" y1="62" x2="100" y2="62" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="66" y="46.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$1$</div></foreignObject>
  <foreignObject x="68" y="316.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:26px">$0$</div></foreignObject>
  <foreignObject x="502" y="296.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$n$</div></foreignObject>
  <foreignObject x="90" y="4.5" width="134" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$N/N_0,\ I/I_0$</div></foreignObject>
  <polyline points="100,62 103,69 106,76 109,82.5 112.5,89.5 115.5,95.5 118.5,102 121.5,108 124.5,113.5 128,119 131,124.5 134,130 137,135 140,140.5 143,145 146,150 149.5,154.5 152.5,159 155.5,163.5 158.5,167.5 161.5,171.5 165,175.5 168,179.5 171,183.5 174,187 177,190.5 180,194 183,197.5 186.5,200.5 189.5,204 192.5,207 195.5,210 198.5,213 202,215.5 205,218.5 208,221 211,223.5 214,226 217,228.5 220,231 223.5,233.5 226.5,235.5 229.5,237.5 232.5,240 235.5,242 239,244 242,246 245,247.5 248,249.5 251,251.5 254,253 257,254.5 260.5,256.5 263.5,258 266.5,259.5 269.5,261 272.5,262.5 276,264 279,265 282,266.5 285,268 288,269 291,270.5 294,271.5 297.5,272.5 300.5,273.5 303.5,275 306.5,276 309.5,277 313,278 316,279 319,280 322,281 325,281.5 328,282.5 331,283.5 334.5,284 337.5,285 340.5,285.5 343.5,286.5 346.5,287 350,288 353,288.5 356,289.5 359,290 362,290.5 365,291 368,291.5 371.5,292.5 374.5,293 377.5,293.5 380.5,294 383.5,294.5 387,295 390,295.5 393,296 396,296.5 399,297 402,297.5 405,297.5 408.5,298 411.5,298.5 414.5,299 417.5,299 420.5,299.5 424,300 427,300.5 430,300.5 433,301 436,301.5 439,301.5 442,302 445.5,302 448.5,302.5 451.5,302.5 454.5,303 457.5,303 461,303.5 464,303.5 467,304 470,304" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="174" y1="187" x2="174" y2="312" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="187" x2="174" y2="187" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="174" cy="187" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="248" y1="249.5" x2="248" y2="312" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="249.5" x2="248" y2="249.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="248" cy="249.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="322" y1="281" x2="322" y2="312" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="281" x2="322" y2="281" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="322" cy="281" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="100" cy="62" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="336" y="252" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\tfrac18$</div></foreignObject>
  <foreignObject x="277.5" y="79" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$n = t/T_{1/2}$</span></div></foreignObject>
  <foreignObject x="277.5" y="110" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\text{or}\ n = d/d_{1/2}$</span></div></foreignObject>
</svg>

### Radiation and dose

```kaavat
D = \frac{E}{m}
equivalent dose :: H = w_\text{R} D
+ H = \dot{H} t
attenuation law :: I = I_0 e^{-\mu d}
```

where $D$ is the absorbed dose ($\text{Gy}$), $E$ the absorbed energy, $m$ the mass of the tissue, $H$ the equivalent dose ($\text{Sv}$), $w_\text{R}$ the radiation weighting factor (alpha $20$, beta and gamma $1$), $I_0$ the intensity of the radiation arriving at the surface of the medium and $I$ the intensity of the radiation that passes through, $\mu$ the attenuation coefficient ($1/\text{m}$) and $d$ the thickness of the medium. The half-value thickness is $d_{1/2} = \tfrac{\ln 2}{\mu}$. It applies to photon radiation, because alpha and beta radiation have a range. The recession speed of galaxies is $v = H_0 d$, where $d$ is the distance of the galaxy, and for a small redshift $v = cz$.

The **dose rate** $\dot{H}$ ($\text{Sv/h}$) is the equivalent dose per unit time, and $t$ is the time over which the dose accumulates at a constant dose rate. Behind a shield the dose rate decreases as $\dot{H} = \dot{H}_0 \left(\tfrac12\right)^{d/d_{1/2}}$. The formula $H = \dot{H} t$ is extra information: it is not in the MAFY tables, and an exam gives it in the task when it is needed.

A point source radiates evenly in all directions, and the air does not attenuate the radiation. At the distance $r_1$ ($\text{m}$) from the source the dose rate is $\dot{H}_1$, and at the distance $r_2$ it is $\dot{H}_2$.

<svg data-fig="pallo" viewBox="0 0 530 372" role="img" aria-label="Schematic, no numerical values. On the left is a point source from which radiation leaves evenly in all directions. Around the source are two sphere surfaces, the nearer one at the distance r 1 and the farther one at the distance r 2. A beam of radiation from the source meets both surfaces. Farther away the same radiation is spread over a larger area. At the nearer surface the dose rate is H dot 1 and at the farther surface H dot 2." style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-moderni-pallo.webp" x="-1.1" y="0" width="532.7" height="379.5" preserveAspectRatio="none"/>
  <foreignObject x="125" y="120" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r_1$</div></foreignObject>
  <foreignObject x="149.5" y="233" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$r_2$</div></foreignObject>
  <foreignObject x="-2.5" y="210.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{point source}$</div></foreignObject>
  <foreignObject x="254" y="170.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\dot{H}_1$</div></foreignObject>
  <foreignObject x="424" y="170.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\dot{H}_2$</div></foreignObject>
  <foreignObject x="180.5" y="8.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{sphere surface}$</div></foreignObject>
</svg>

```johda
A point source radiates evenly in all directions. The dose rate is $\dot{H}_1$ at the distance $r_1$. Derive the dose rate $\dot{H}_2$ at the distance $r_2$.
---
The source radiates the power $P$ evenly in all directions. At the distance $r$ the radiation is spread over a sphere of area $A = 4\pi r^2$. The intensity is the power per unit area:

$$I = \frac{P}{A} = \frac{P}{4\pi r^2}$$

The dose rate is proportional to the intensity, because the greater the intensity, the more radiation energy reaches the tissue per unit time. Form the ratio of the dose rates, so that $P$ and $4\pi$ cancel:

$$\frac{\dot{H}_2}{\dot{H}_1} = \frac{I_2}{I_1} = \frac{P/(4\pi r_2^2)}{P/(4\pi r_1^2)} = \frac{r_1^2}{r_2^2}$$

Solve for $\dot{H}_2$:

$$\dot{H}_2 = \dot{H}_1 \left(\frac{r_1}{r_2}\right)^2$$

When the distance doubles, the dose rate falls to a quarter.
```

## Common mistakes {Virheet}

- **Brighter light, more energetic photons.** The intensity tells the number of photons; the frequency sets the energy of one photon.
- **The photon carries the energy of a level.** The photon energy is the difference of levels $E_\text{u} - E_\text{l}$, not $|E_n|$.
- **Electronvolts into a formula with $h$ in $\text{J}\,\text{s}$.** Convert first: $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$.
- **Two half-lives make everything decay.** After two half-lives a quarter is left, and each half-life halves what is left.
- **Mixing up mass number and mass.** The mass number is conserved, but the mass decreases when energy is released.
- **The background is not subtracted.** The background radiation is subtracted from the counts before ratios are calculated.
- **Doubling the distance halves the dose rate.** The dose rate of a point source falls to a quarter.

## Review if needed {Kertaa}

- The photon and the atom: [*The photoelectric effect and the photon*](fy8-1.html), [*Spectra reveal the energy levels of atoms*](fy8-2.html), [*Energy levels of the hydrogen atom and the Bohr model*](fy8-3.html), [*Light and electrons as waves and particles*](fy8-4.html) and [*The wave-mechanical model of the atom and orbitals*](fy8-5.html).
- Applications: [*Light from an LED and measuring the Planck constant*](fy8-6.html) and [*Lasers and quantum structures*](fy8-7.html).
- The nucleus: [*The atomic nucleus and radioactive decay*](fy8-8.html), [*The decay law and half-life*](fy8-9.html), [*Mass defect and nuclear binding energy*](fy8-10.html) and [*Fission, fusion and nuclear power*](fy8-11.html).
- Radiation: [*Ionising radiation and the body*](fy8-12.html), [*Radiation dose and radiation safety in Finland*](fy8-13.html) and [*Radiation in medicine and technology*](fy8-14.html).
- Particles and the universe: [*The Standard Model: elementary particles and interactions*](fy8-15.html) and [*The evolution of the universe*](fy8-16.html).

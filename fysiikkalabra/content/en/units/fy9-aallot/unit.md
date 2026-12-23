# Oscillation, waves and sound

> **Why** can the lifeguard's whistle also be heard under water, and does the sound change on its way from air into water?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a swimming hall in cross-section. In the background a tiled wall and tall windows. On the left, at the edge of the pool, is the lifeguard&#x27;s tall chair, with a whistle hanging from its armrest. From the whistle, closely spaced arcs of wavefronts spread through the air towards the pool. On the right the pool seen from the side: water, a lane rope with floats on the surface and a dark lane marking on the bottom. Under the water the same wavefronts continue about four times farther apart." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy9/fy9-aallot-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

All the phenomena of the module start from **oscillation**: a body moves back and forth on both sides of its equilibrium position, and the motion is described by the period $T$, the frequency $f$ and the amplitude $A$. The period of a spring and of a pendulum is set by the oscillator itself. A **wave** is an oscillation that travels through a medium: the particles oscillate in place, and the wave carries energy but not matter. **Sound** is a longitudinal pressure wave. Its pitch is set by the frequency and its loudness by the intensity.

<svg data-fig="kartta" viewBox="0 0 344 796" role="img" aria-label="Recognition chart: how do I know which law to use? Start by asking whether the task is about motion or a wave, and see which sign fits. Beside each sign is a situation picture. Mass on a spring: the period of the oscillator is two pi times the square root of mass divided by the spring constant. The picture shows a mass m at the end of a spring, spring constant k, fixed to a wall on a smooth surface. Pendulum, small angle: the period is two pi times the square root of length divided by the acceleration of free fall. The picture shows a pendulum string of length l at an angle theta from the vertical. Wave speed, frequency, wavelength: the wave equation, speed is frequency times wavelength. The picture shows a sine wave with its wavelength lambda marked and the velocity of propagation pointing right. Two sources, reinforcement: the path difference is a whole number times the wavelength. The picture shows two sources sending waves to a point over distances s one and s two, with a large wave at the point. Two sources, cancellation: the path difference is a whole number plus a half times the wavelength. The picture shows the same arrangement but a straight line at the point, so the wave has cancelled. String or open pipe: standing wave, the natural frequency is n times the speed divided by twice the length. The picture shows the standing wave of a string vibrating between fixed ends, length L. Two nearly equal frequencies: beats, the beat frequency is the absolute difference of the frequencies. The picture shows a wave whose strength varies along a dashed envelope. Source or observer moves: the frequency changes, the Doppler effect. The picture shows the wavefronts of a moving source close together ahead of it and far apart behind it, the source&#x27;s velocity pointing right. Sound level in decibels: the sound level is ten times the base-ten logarithm of the ratio of the intensity to the threshold intensity, in decibels. The picture shows a loudspeaker sending out sound of intensity I." class="fig-rows1" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="336" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="4" y="27" width="336" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{motion or wave? look at the sign}$</div></foreignObject>
  <path d="M4,51.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,56)">
  <path d="M4,18 V46 H62" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,24 L1,28" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,32 L1,36" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,40 L1,44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,36 h3 l3,-6 l4,12 l4,-12 l4,12 l4,-12 l4,12 l3,-6 h3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="37" y="27" width="18" height="18" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="40" y="29" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <foreignObject x="15" y="12" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$k$</div></foreignObject>
  <path d="M40,20 L56,20" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,17.4 L56,20 L51.2,22.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="64" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mass on a spring}$</div></foreignObject>
  <foreignObject x="78" y="89" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{period}$</div></foreignObject>
  <rect x="172" y="87" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="85.5" width="142" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = 2\pi\sqrt{m/k}$</div></foreignObject>
  <path d="M4,123.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,128)">
  <path d="M14,6 H50" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V56" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M32,6 L54.0,44.1" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="44" r="6.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,27 A21,21 0 0 0 42.5,24.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="27" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <foreignObject x="46" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  </g>
  <foreignObject x="78" y="136" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{pendulum, small angle}$</div></foreignObject>
  <foreignObject x="78" y="161" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{period}$</div></foreignObject>
  <rect x="172" y="159" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="157.5" width="142" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = 2\pi\sqrt{l/g}$</div></foreignObject>
  <path d="M4,195.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,217)">
  <path d="M2,32 H62" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.0,32.0 L3.6,30.6 L4.1,29.2 L4.7,27.8 L5.2,26.6 L5.8,25.3 L6.4,24.2 L6.9,23.2 L7.5,22.3 L8.1,21.5 L8.6,20.9 L9.2,20.5 L9.8,20.1 L10.3,20.0 L10.9,20.0 L11.4,20.2 L12.0,20.6 L12.6,21.1 L13.1,21.8 L13.7,22.6 L14.2,23.5 L14.8,24.6 L15.4,25.7 L15.9,27.0 L16.5,28.3 L17.1,29.7 L17.6,31.1 L18.2,32.5 L18.8,33.9 L19.3,35.3 L19.9,36.6 L20.4,37.9 L21.0,39.1 L21.6,40.1 L22.1,41.1 L22.7,42.0 L23.2,42.7 L23.8,43.3 L24.4,43.7 L24.9,43.9 L25.5,44.0 L26.1,43.9 L26.6,43.7 L27.2,43.3 L27.8,42.7 L28.3,42.0 L28.9,41.1 L29.4,40.1 L30.0,39.1 L30.6,37.9 L31.1,36.6 L31.7,35.3 L32.2,33.9 L32.8,32.5 L33.4,31.1 L33.9,29.7 L34.5,28.3 L35.1,27.0 L35.6,25.7 L36.2,24.6 L36.8,23.5 L37.3,22.6 L37.9,21.8 L38.4,21.1 L39.0,20.6 L39.6,20.2 L40.1,20.0 L40.7,20.0 L41.2,20.1 L41.8,20.5 L42.4,20.9 L42.9,21.5 L43.5,22.3 L44.1,23.2 L44.6,24.2 L45.2,25.3 L45.8,26.6 L46.3,27.8 L46.9,29.2 L47.4,30.6 L48.0,32.0 L48.6,33.4 L49.1,34.8 L49.7,36.2 L50.2,37.4 L50.8,38.7 L51.4,39.8 L51.9,40.8 L52.5,41.7 L53.1,42.5 L53.6,43.1 L54.2,43.5 L54.8,43.9 L55.3,44.0 L55.9,44.0 L56.4,43.8 L57.0,43.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10.5,20 V58 M40.5,20 V58" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M10.5,53 H40.5 M10.5,49 v8 M40.5,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="54" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <path d="M40,10 L58,10" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,7.4 L58,10 L53.2,12.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="23" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="200" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wave speed,}$</div></foreignObject>
  <foreignObject x="78" y="222" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frequency, wavelength}$</div></foreignObject>
  <foreignObject x="78" y="247" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{wave equation}$</div></foreignObject>
  <rect x="78" y="272" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="273.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = f\lambda$</div></foreignObject>
  <path d="M4,301.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,312)">
  <circle cx="6" cy="14" r="3" fill="#1a4b2e"/>
  <circle cx="6" cy="50" r="3" fill="#1a4b2e"/>
  <path d="M6,14 L38,32 L6,50" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="6" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_1$</div></foreignObject>
  <foreignObject x="17" y="45" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_2$</div></foreignObject>
  <circle cx="38" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M41.0,32.0 L41.2,31.1 L41.5,30.2 L41.7,29.3 L41.9,28.4 L42.1,27.5 L42.4,26.6 L42.6,25.8 L42.8,25.0 L43.1,24.2 L43.3,23.5 L43.5,22.8 L43.8,22.1 L44.0,21.5 L44.2,20.9 L44.4,20.4 L44.7,19.9 L44.9,19.4 L45.1,19.1 L45.4,18.7 L45.6,18.5 L45.8,18.3 L46.0,18.1 L46.3,18.0 L46.5,18.0 L46.7,18.0 L47.0,18.1 L47.2,18.3 L47.4,18.5 L47.6,18.7 L47.9,19.1 L48.1,19.4 L48.3,19.9 L48.6,20.4 L48.8,20.9 L49.0,21.5 L49.2,22.1 L49.5,22.8 L49.7,23.5 L49.9,24.2 L50.2,25.0 L50.4,25.8 L50.6,26.6 L50.9,27.5 L51.1,28.4 L51.3,29.3 L51.5,30.2 L51.8,31.1 L52.0,32.0 L52.2,32.9 L52.5,33.8 L52.7,34.7 L52.9,35.6 L53.1,36.5 L53.4,37.4 L53.6,38.2 L53.8,39.0 L54.1,39.8 L54.3,40.5 L54.5,41.2 L54.8,41.9 L55.0,42.5 L55.2,43.1 L55.4,43.6 L55.7,44.1 L55.9,44.6 L56.1,44.9 L56.4,45.3 L56.6,45.5 L56.8,45.7 L57.0,45.9 L57.3,46.0 L57.5,46.0 L57.7,46.0 L58.0,45.9 L58.2,45.7 L58.4,45.5 L58.6,45.3 L58.9,44.9 L59.1,44.6 L59.3,44.1 L59.6,43.6 L59.8,43.1 L60.0,42.5 L60.2,41.9 L60.5,41.2 L60.7,40.5 L60.9,39.8 L61.2,39.0 L61.4,38.2 L61.6,37.4 L61.9,36.5 L62.1,35.6 L62.3,34.7 L62.5,33.8 L62.8,32.9 L63.0,32.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="306" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two sources, reinforce}$</div></foreignObject>
  <foreignObject x="78" y="331" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{path difference}$</div></foreignObject>
  <rect x="78" y="356" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="357.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta s = n\lambda$</div></foreignObject>
  <path d="M4,385.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,396)">
  <circle cx="6" cy="14" r="3" fill="#1a4b2e"/>
  <circle cx="6" cy="50" r="3" fill="#1a4b2e"/>
  <path d="M6,14 L38,32 L6,50" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="6" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_1$</div></foreignObject>
  <foreignObject x="17" y="45" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_2$</div></foreignObject>
  <circle cx="38" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M41,32 H63" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="390" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two sources, cancel}$</div></foreignObject>
  <foreignObject x="78" y="415" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{path difference}$</div></foreignObject>
  <rect x="78" y="440" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="441.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta s = (n + 1/2)\lambda$</div></foreignObject>
  <path d="M4,469.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,480)">
  <path d="M5.0,26.0 L5.6,25.0 L6.1,23.9 L6.7,22.9 L7.2,21.9 L7.8,20.9 L8.4,19.9 L8.9,18.9 L9.5,18.0 L10.1,17.1 L10.6,16.3 L11.2,15.5 L11.8,14.7 L12.3,14.0 L12.9,13.3 L13.4,12.7 L14.0,12.1 L14.6,11.7 L15.1,11.2 L15.7,10.8 L16.2,10.5 L16.8,10.3 L17.4,10.1 L17.9,10.0 L18.5,10.0 L19.1,10.0 L19.6,10.1 L20.2,10.3 L20.8,10.5 L21.3,10.8 L21.9,11.2 L22.4,11.7 L23.0,12.1 L23.6,12.7 L24.1,13.3 L24.7,14.0 L25.2,14.7 L25.8,15.5 L26.4,16.3 L26.9,17.1 L27.5,18.0 L28.1,18.9 L28.6,19.9 L29.2,20.9 L29.8,21.9 L30.3,22.9 L30.9,23.9 L31.4,25.0 L32.0,26.0 L32.6,27.0 L33.1,28.1 L33.7,29.1 L34.2,30.1 L34.8,31.1 L35.4,32.1 L35.9,33.1 L36.5,34.0 L37.1,34.9 L37.6,35.7 L38.2,36.5 L38.8,37.3 L39.3,38.0 L39.9,38.7 L40.4,39.3 L41.0,39.9 L41.6,40.3 L42.1,40.8 L42.7,41.2 L43.2,41.5 L43.8,41.7 L44.4,41.9 L44.9,42.0 L45.5,42.0 L46.1,42.0 L46.6,41.9 L47.2,41.7 L47.8,41.5 L48.3,41.2 L48.9,40.8 L49.4,40.3 L50.0,39.9 L50.6,39.3 L51.1,38.7 L51.7,38.0 L52.2,37.3 L52.8,36.5 L53.4,35.7 L53.9,34.9 L54.5,34.0 L55.1,33.1 L55.6,32.1 L56.2,31.1 L56.8,30.1 L57.3,29.1 L57.9,28.1 L58.4,27.0 L59.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5.0,26.0 L5.6,27.0 L6.1,28.1 L6.7,29.1 L7.2,30.1 L7.8,31.1 L8.4,32.1 L8.9,33.1 L9.5,34.0 L10.1,34.9 L10.6,35.7 L11.2,36.5 L11.8,37.3 L12.3,38.0 L12.9,38.7 L13.4,39.3 L14.0,39.9 L14.6,40.3 L15.1,40.8 L15.7,41.2 L16.2,41.5 L16.8,41.7 L17.4,41.9 L17.9,42.0 L18.5,42.0 L19.1,42.0 L19.6,41.9 L20.2,41.7 L20.8,41.5 L21.3,41.2 L21.9,40.8 L22.4,40.3 L23.0,39.9 L23.6,39.3 L24.1,38.7 L24.7,38.0 L25.2,37.3 L25.8,36.5 L26.4,35.7 L26.9,34.9 L27.5,34.0 L28.1,33.1 L28.6,32.1 L29.2,31.1 L29.8,30.1 L30.3,29.1 L30.9,28.1 L31.4,27.0 L32.0,26.0 L32.6,25.0 L33.1,23.9 L33.7,22.9 L34.2,21.9 L34.8,20.9 L35.4,19.9 L35.9,18.9 L36.5,18.0 L37.1,17.1 L37.6,16.3 L38.2,15.5 L38.8,14.7 L39.3,14.0 L39.9,13.3 L40.4,12.7 L41.0,12.1 L41.6,11.7 L42.1,11.2 L42.7,10.8 L43.2,10.5 L43.8,10.3 L44.4,10.1 L44.9,10.0 L45.5,10.0 L46.1,10.0 L46.6,10.1 L47.2,10.3 L47.8,10.5 L48.3,10.8 L48.9,11.2 L49.4,11.7 L50.0,12.1 L50.6,12.7 L51.1,13.3 L51.7,14.0 L52.2,14.7 L52.8,15.5 L53.4,16.3 L53.9,17.1 L54.5,18.0 L55.1,18.9 L55.6,19.9 L56.2,20.9 L56.8,21.9 L57.3,22.9 L57.9,23.9 L58.4,25.0 L59.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="5" cy="26" r="2.8" fill="#1a4b2e"/>
  <circle cx="32" cy="26" r="2.8" fill="#1a4b2e"/>
  <circle cx="59" cy="26" r="2.8" fill="#1a4b2e"/>
  <path d="M5,50 H59 M5,46 v8 M59,46 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$L$</div></foreignObject>
  </g>
  <foreignObject x="78" y="474" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{string or open pipe}$</div></foreignObject>
  <foreignObject x="78" y="499" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{standing wave}$</div></foreignObject>
  <rect x="78" y="524" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="525.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$f_n = n\,v/(2L)$</div></foreignObject>
  <path d="M4,553.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,558)">
  <path d="M2.0,32.0 L2.6,19.3 L3.2,14.2 L3.9,19.5 L4.5,32.0 L5.1,44.1 L5.8,48.6 L6.4,43.4 L7.0,32.0 L7.6,21.4 L8.2,17.7 L8.9,22.4 L9.5,32.0 L10.1,40.4 L10.8,43.0 L11.4,39.1 L12.0,32.0 L12.6,26.4 L13.2,25.1 L13.9,27.9 L14.5,32.0 L15.1,34.5 L15.8,34.3 L16.4,32.8 L17.0,32.0 L17.6,31.2 L18.2,29.7 L18.9,29.5 L19.5,32.0 L20.1,36.1 L20.8,38.9 L21.4,37.6 L22.0,32.0 L22.6,24.9 L23.2,21.0 L23.9,23.6 L24.5,32.0 L25.1,41.6 L25.8,46.3 L26.4,42.6 L27.0,32.0 L27.6,20.6 L28.2,15.4 L28.9,19.9 L29.5,32.0 L30.1,44.5 L30.8,49.8 L31.4,44.7 L32.0,32.0 L32.6,19.3 L33.2,14.2 L33.9,19.5 L34.5,32.0 L35.1,44.1 L35.8,48.6 L36.4,43.4 L37.0,32.0 L37.6,21.4 L38.2,17.7 L38.9,22.4 L39.5,32.0 L40.1,40.4 L40.8,43.0 L41.4,39.1 L42.0,32.0 L42.6,26.4 L43.2,25.1 L43.9,27.9 L44.5,32.0 L45.1,34.5 L45.8,34.3 L46.4,32.8 L47.0,32.0 L47.6,31.2 L48.2,29.7 L48.9,29.5 L49.5,32.0 L50.1,36.1 L50.8,38.9 L51.4,37.6 L52.0,32.0 L52.6,24.9 L53.2,21.0 L53.9,23.6 L54.5,32.0 L55.1,41.6 L55.8,46.3 L56.4,42.6 L57.0,32.0 L57.6,20.6 L58.2,15.4 L58.9,19.9 L59.5,32.0 L60.1,44.5 L60.8,49.8 L61.4,44.7 L62.0,32.0" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,12.0 L5,13.0 L8,15.8 L11,20.2 L14,25.8 L17,32.0 L20,25.8 L23,20.2 L26,15.8 L29,13.0 L32,12.0 L35,13.0 L38,15.8 L41,20.2 L44,25.8 L47,32.0 L50,25.8 L53,20.2 L56,15.8 L59,13.0 L62,12.0" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M2,52.0 L5,51.0 L8,48.2 L11,43.8 L14,38.2 L17,32.0 L20,38.2 L23,43.8 L26,48.2 L29,51.0 L32,52.0 L35,51.0 L38,48.2 L41,43.8 L44,38.2 L47,32.0 L50,38.2 L53,43.8 L56,48.2 L59,51.0 L62,52.0" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  </g>
  <foreignObject x="78" y="566" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two almost equal frequencies}$</div></foreignObject>
  <foreignObject x="78" y="591" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{beats}$</div></foreignObject>
  <rect x="162" y="589" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="590.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$f_\text{H} = |f_1 - f_2|$</div></foreignObject>
  <path d="M4,625.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,636)">
  <circle cx="41" cy="28" r="4" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="37" cy="28" r="11" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="33" cy="28" r="18" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="29" cy="28" r="25" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="41" cy="28" r="3" fill="#1a4b2e"/>
  <path d="M34,59 L56,59" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,56.4 L56,59 L51.2,61.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="630" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{source or observer moves}$</div></foreignObject>
  <foreignObject x="78" y="655" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{frequency changes}$</div></foreignObject>
  <rect x="78" y="680" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="681.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Doppler}$</div></foreignObject>
  <path d="M4,709.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,720)">
  <path d="M4,25 H12 L24,13 V51 L12,39 H4 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M30.0,25.2 A8,8 0 0 1 30.0,38.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32.2,17.6 A17,17 0 0 1 32.2,46.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34.5,9.9 A26,26 0 0 1 34.5,54.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="714" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{loudness in decibels}$</div></foreignObject>
  <foreignObject x="78" y="739" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{intensity level}$</div></foreignObject>
  <rect x="78" y="764" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="765.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$L = 10\lg(I/I_0)\,\text{dB}$</div></foreignObject>
  <path d="M4,793.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-2" viewBox="0 0 702 462" role="img" aria-label="Recognition chart: how do I know which law to use? Start by asking whether the task is about motion or a wave, and see which sign fits. Beside each sign is a situation picture. Mass on a spring: the period of the oscillator is two pi times the square root of mass divided by the spring constant. The picture shows a mass m at the end of a spring, spring constant k, fixed to a wall on a smooth surface. Pendulum, small angle: the period is two pi times the square root of length divided by the acceleration of free fall. The picture shows a pendulum string of length l at an angle theta from the vertical. Wave speed, frequency, wavelength: the wave equation, speed is frequency times wavelength. The picture shows a sine wave with its wavelength lambda marked and the velocity of propagation pointing right. Two sources, reinforcement: the path difference is a whole number times the wavelength. The picture shows two sources sending waves to a point over distances s one and s two, with a large wave at the point. Two sources, cancellation: the path difference is a whole number plus a half times the wavelength. The picture shows the same arrangement but a straight line at the point, so the wave has cancelled. String or open pipe: standing wave, the natural frequency is n times the speed divided by twice the length. The picture shows the standing wave of a string vibrating between fixed ends, length L. Two nearly equal frequencies: beats, the beat frequency is the absolute difference of the frequencies. The picture shows a wave whose strength varies along a dashed envelope. Source or observer moves: the frequency changes, the Doppler effect. The picture shows the wavefronts of a moving source close together ahead of it and far apart behind it, the source&#x27;s velocity pointing right. Sound level in decibels: the sound level is ten times the base-ten logarithm of the ratio of the intensity to the threshold intensity, in decibels. The picture shows a loudspeaker sending out sound of intensity I." class="fig-rows2" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="486" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{motion or wave? look at the sign}$</div></foreignObject>
  <path d="M4,29.5 h694" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,34)">
  <path d="M4,18 V46 H62" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,24 L1,28" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,32 L1,36" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,40 L1,44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,36 h3 l3,-6 l4,12 l4,-12 l4,12 l4,-12 l4,12 l3,-6 h3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="37" y="27" width="18" height="18" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="40" y="29" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <foreignObject x="15" y="12" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$k$</div></foreignObject>
  <path d="M40,20 L56,20" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,17.4 L56,20 L51.2,22.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mass on a spring}$</div></foreignObject>
  <foreignObject x="78" y="67" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{period}$</div></foreignObject>
  <rect x="172" y="65" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="63.5" width="142" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = 2\pi\sqrt{m/k}$</div></foreignObject>
  <path d="M4,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,34)">
  <path d="M14,6 H50" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V56" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M32,6 L54.0,44.1" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="44" r="6.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,27 A21,21 0 0 0 42.5,24.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="27" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <foreignObject x="46" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  </g>
  <foreignObject x="436" y="42" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{pendulum, small angle}$</div></foreignObject>
  <foreignObject x="436" y="67" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{period}$</div></foreignObject>
  <rect x="530" y="65" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="534" y="63.5" width="142" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = 2\pi\sqrt{l/g}$</div></foreignObject>
  <path d="M362,101.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,123)">
  <path d="M2,32 H62" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.0,32.0 L3.6,30.6 L4.1,29.2 L4.7,27.8 L5.2,26.6 L5.8,25.3 L6.4,24.2 L6.9,23.2 L7.5,22.3 L8.1,21.5 L8.6,20.9 L9.2,20.5 L9.8,20.1 L10.3,20.0 L10.9,20.0 L11.4,20.2 L12.0,20.6 L12.6,21.1 L13.1,21.8 L13.7,22.6 L14.2,23.5 L14.8,24.6 L15.4,25.7 L15.9,27.0 L16.5,28.3 L17.1,29.7 L17.6,31.1 L18.2,32.5 L18.8,33.9 L19.3,35.3 L19.9,36.6 L20.4,37.9 L21.0,39.1 L21.6,40.1 L22.1,41.1 L22.7,42.0 L23.2,42.7 L23.8,43.3 L24.4,43.7 L24.9,43.9 L25.5,44.0 L26.1,43.9 L26.6,43.7 L27.2,43.3 L27.8,42.7 L28.3,42.0 L28.9,41.1 L29.4,40.1 L30.0,39.1 L30.6,37.9 L31.1,36.6 L31.7,35.3 L32.2,33.9 L32.8,32.5 L33.4,31.1 L33.9,29.7 L34.5,28.3 L35.1,27.0 L35.6,25.7 L36.2,24.6 L36.8,23.5 L37.3,22.6 L37.9,21.8 L38.4,21.1 L39.0,20.6 L39.6,20.2 L40.1,20.0 L40.7,20.0 L41.2,20.1 L41.8,20.5 L42.4,20.9 L42.9,21.5 L43.5,22.3 L44.1,23.2 L44.6,24.2 L45.2,25.3 L45.8,26.6 L46.3,27.8 L46.9,29.2 L47.4,30.6 L48.0,32.0 L48.6,33.4 L49.1,34.8 L49.7,36.2 L50.2,37.4 L50.8,38.7 L51.4,39.8 L51.9,40.8 L52.5,41.7 L53.1,42.5 L53.6,43.1 L54.2,43.5 L54.8,43.9 L55.3,44.0 L55.9,44.0 L56.4,43.8 L57.0,43.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10.5,20 V58 M40.5,20 V58" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M10.5,53 H40.5 M10.5,49 v8 M40.5,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="54" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <path d="M40,10 L58,10" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,7.4 L58,10 L53.2,12.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="23" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="106" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wave speed,}$</div></foreignObject>
  <foreignObject x="78" y="128" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frequency, wavelength}$</div></foreignObject>
  <foreignObject x="78" y="153" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{wave equation}$</div></foreignObject>
  <rect x="78" y="178" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="179.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = f\lambda$</div></foreignObject>
  <path d="M4,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,123)">
  <circle cx="6" cy="14" r="3" fill="#1a4b2e"/>
  <circle cx="6" cy="50" r="3" fill="#1a4b2e"/>
  <path d="M6,14 L38,32 L6,50" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="6" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_1$</div></foreignObject>
  <foreignObject x="17" y="45" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_2$</div></foreignObject>
  <circle cx="38" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M41.0,32.0 L41.2,31.1 L41.5,30.2 L41.7,29.3 L41.9,28.4 L42.1,27.5 L42.4,26.6 L42.6,25.8 L42.8,25.0 L43.1,24.2 L43.3,23.5 L43.5,22.8 L43.8,22.1 L44.0,21.5 L44.2,20.9 L44.4,20.4 L44.7,19.9 L44.9,19.4 L45.1,19.1 L45.4,18.7 L45.6,18.5 L45.8,18.3 L46.0,18.1 L46.3,18.0 L46.5,18.0 L46.7,18.0 L47.0,18.1 L47.2,18.3 L47.4,18.5 L47.6,18.7 L47.9,19.1 L48.1,19.4 L48.3,19.9 L48.6,20.4 L48.8,20.9 L49.0,21.5 L49.2,22.1 L49.5,22.8 L49.7,23.5 L49.9,24.2 L50.2,25.0 L50.4,25.8 L50.6,26.6 L50.9,27.5 L51.1,28.4 L51.3,29.3 L51.5,30.2 L51.8,31.1 L52.0,32.0 L52.2,32.9 L52.5,33.8 L52.7,34.7 L52.9,35.6 L53.1,36.5 L53.4,37.4 L53.6,38.2 L53.8,39.0 L54.1,39.8 L54.3,40.5 L54.5,41.2 L54.8,41.9 L55.0,42.5 L55.2,43.1 L55.4,43.6 L55.7,44.1 L55.9,44.6 L56.1,44.9 L56.4,45.3 L56.6,45.5 L56.8,45.7 L57.0,45.9 L57.3,46.0 L57.5,46.0 L57.7,46.0 L58.0,45.9 L58.2,45.7 L58.4,45.5 L58.6,45.3 L58.9,44.9 L59.1,44.6 L59.3,44.1 L59.6,43.6 L59.8,43.1 L60.0,42.5 L60.2,41.9 L60.5,41.2 L60.7,40.5 L60.9,39.8 L61.2,39.0 L61.4,38.2 L61.6,37.4 L61.9,36.5 L62.1,35.6 L62.3,34.7 L62.5,33.8 L62.8,32.9 L63.0,32.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="117" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two sources, reinforce}$</div></foreignObject>
  <foreignObject x="436" y="142" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{path difference}$</div></foreignObject>
  <rect x="436" y="167" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="168.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta s = n\lambda$</div></foreignObject>
  <path d="M362,207.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,218)">
  <circle cx="6" cy="14" r="3" fill="#1a4b2e"/>
  <circle cx="6" cy="50" r="3" fill="#1a4b2e"/>
  <path d="M6,14 L38,32 L6,50" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="6" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_1$</div></foreignObject>
  <foreignObject x="17" y="45" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_2$</div></foreignObject>
  <circle cx="38" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M41,32 H63" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="212" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two sources, cancel}$</div></foreignObject>
  <foreignObject x="78" y="237" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{path difference}$</div></foreignObject>
  <rect x="78" y="262" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="263.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta s = (n + 1/2)\lambda$</div></foreignObject>
  <path d="M4,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,218)">
  <path d="M5.0,26.0 L5.6,25.0 L6.1,23.9 L6.7,22.9 L7.2,21.9 L7.8,20.9 L8.4,19.9 L8.9,18.9 L9.5,18.0 L10.1,17.1 L10.6,16.3 L11.2,15.5 L11.8,14.7 L12.3,14.0 L12.9,13.3 L13.4,12.7 L14.0,12.1 L14.6,11.7 L15.1,11.2 L15.7,10.8 L16.2,10.5 L16.8,10.3 L17.4,10.1 L17.9,10.0 L18.5,10.0 L19.1,10.0 L19.6,10.1 L20.2,10.3 L20.8,10.5 L21.3,10.8 L21.9,11.2 L22.4,11.7 L23.0,12.1 L23.6,12.7 L24.1,13.3 L24.7,14.0 L25.2,14.7 L25.8,15.5 L26.4,16.3 L26.9,17.1 L27.5,18.0 L28.1,18.9 L28.6,19.9 L29.2,20.9 L29.8,21.9 L30.3,22.9 L30.9,23.9 L31.4,25.0 L32.0,26.0 L32.6,27.0 L33.1,28.1 L33.7,29.1 L34.2,30.1 L34.8,31.1 L35.4,32.1 L35.9,33.1 L36.5,34.0 L37.1,34.9 L37.6,35.7 L38.2,36.5 L38.8,37.3 L39.3,38.0 L39.9,38.7 L40.4,39.3 L41.0,39.9 L41.6,40.3 L42.1,40.8 L42.7,41.2 L43.2,41.5 L43.8,41.7 L44.4,41.9 L44.9,42.0 L45.5,42.0 L46.1,42.0 L46.6,41.9 L47.2,41.7 L47.8,41.5 L48.3,41.2 L48.9,40.8 L49.4,40.3 L50.0,39.9 L50.6,39.3 L51.1,38.7 L51.7,38.0 L52.2,37.3 L52.8,36.5 L53.4,35.7 L53.9,34.9 L54.5,34.0 L55.1,33.1 L55.6,32.1 L56.2,31.1 L56.8,30.1 L57.3,29.1 L57.9,28.1 L58.4,27.0 L59.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5.0,26.0 L5.6,27.0 L6.1,28.1 L6.7,29.1 L7.2,30.1 L7.8,31.1 L8.4,32.1 L8.9,33.1 L9.5,34.0 L10.1,34.9 L10.6,35.7 L11.2,36.5 L11.8,37.3 L12.3,38.0 L12.9,38.7 L13.4,39.3 L14.0,39.9 L14.6,40.3 L15.1,40.8 L15.7,41.2 L16.2,41.5 L16.8,41.7 L17.4,41.9 L17.9,42.0 L18.5,42.0 L19.1,42.0 L19.6,41.9 L20.2,41.7 L20.8,41.5 L21.3,41.2 L21.9,40.8 L22.4,40.3 L23.0,39.9 L23.6,39.3 L24.1,38.7 L24.7,38.0 L25.2,37.3 L25.8,36.5 L26.4,35.7 L26.9,34.9 L27.5,34.0 L28.1,33.1 L28.6,32.1 L29.2,31.1 L29.8,30.1 L30.3,29.1 L30.9,28.1 L31.4,27.0 L32.0,26.0 L32.6,25.0 L33.1,23.9 L33.7,22.9 L34.2,21.9 L34.8,20.9 L35.4,19.9 L35.9,18.9 L36.5,18.0 L37.1,17.1 L37.6,16.3 L38.2,15.5 L38.8,14.7 L39.3,14.0 L39.9,13.3 L40.4,12.7 L41.0,12.1 L41.6,11.7 L42.1,11.2 L42.7,10.8 L43.2,10.5 L43.8,10.3 L44.4,10.1 L44.9,10.0 L45.5,10.0 L46.1,10.0 L46.6,10.1 L47.2,10.3 L47.8,10.5 L48.3,10.8 L48.9,11.2 L49.4,11.7 L50.0,12.1 L50.6,12.7 L51.1,13.3 L51.7,14.0 L52.2,14.7 L52.8,15.5 L53.4,16.3 L53.9,17.1 L54.5,18.0 L55.1,18.9 L55.6,19.9 L56.2,20.9 L56.8,21.9 L57.3,22.9 L57.9,23.9 L58.4,25.0 L59.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="5" cy="26" r="2.8" fill="#1a4b2e"/>
  <circle cx="32" cy="26" r="2.8" fill="#1a4b2e"/>
  <circle cx="59" cy="26" r="2.8" fill="#1a4b2e"/>
  <path d="M5,50 H59 M5,46 v8 M59,46 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$L$</div></foreignObject>
  </g>
  <foreignObject x="436" y="212" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{string or open pipe}$</div></foreignObject>
  <foreignObject x="436" y="237" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{standing wave}$</div></foreignObject>
  <rect x="436" y="262" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="263.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$f_n = n\,v/(2L)$</div></foreignObject>
  <path d="M362,291.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,302)">
  <path d="M2.0,32.0 L2.6,19.3 L3.2,14.2 L3.9,19.5 L4.5,32.0 L5.1,44.1 L5.8,48.6 L6.4,43.4 L7.0,32.0 L7.6,21.4 L8.2,17.7 L8.9,22.4 L9.5,32.0 L10.1,40.4 L10.8,43.0 L11.4,39.1 L12.0,32.0 L12.6,26.4 L13.2,25.1 L13.9,27.9 L14.5,32.0 L15.1,34.5 L15.8,34.3 L16.4,32.8 L17.0,32.0 L17.6,31.2 L18.2,29.7 L18.9,29.5 L19.5,32.0 L20.1,36.1 L20.8,38.9 L21.4,37.6 L22.0,32.0 L22.6,24.9 L23.2,21.0 L23.9,23.6 L24.5,32.0 L25.1,41.6 L25.8,46.3 L26.4,42.6 L27.0,32.0 L27.6,20.6 L28.2,15.4 L28.9,19.9 L29.5,32.0 L30.1,44.5 L30.8,49.8 L31.4,44.7 L32.0,32.0 L32.6,19.3 L33.2,14.2 L33.9,19.5 L34.5,32.0 L35.1,44.1 L35.8,48.6 L36.4,43.4 L37.0,32.0 L37.6,21.4 L38.2,17.7 L38.9,22.4 L39.5,32.0 L40.1,40.4 L40.8,43.0 L41.4,39.1 L42.0,32.0 L42.6,26.4 L43.2,25.1 L43.9,27.9 L44.5,32.0 L45.1,34.5 L45.8,34.3 L46.4,32.8 L47.0,32.0 L47.6,31.2 L48.2,29.7 L48.9,29.5 L49.5,32.0 L50.1,36.1 L50.8,38.9 L51.4,37.6 L52.0,32.0 L52.6,24.9 L53.2,21.0 L53.9,23.6 L54.5,32.0 L55.1,41.6 L55.8,46.3 L56.4,42.6 L57.0,32.0 L57.6,20.6 L58.2,15.4 L58.9,19.9 L59.5,32.0 L60.1,44.5 L60.8,49.8 L61.4,44.7 L62.0,32.0" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,12.0 L5,13.0 L8,15.8 L11,20.2 L14,25.8 L17,32.0 L20,25.8 L23,20.2 L26,15.8 L29,13.0 L32,12.0 L35,13.0 L38,15.8 L41,20.2 L44,25.8 L47,32.0 L50,25.8 L53,20.2 L56,15.8 L59,13.0 L62,12.0" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M2,52.0 L5,51.0 L8,48.2 L11,43.8 L14,38.2 L17,32.0 L20,38.2 L23,43.8 L26,48.2 L29,51.0 L32,52.0 L35,51.0 L38,48.2 L41,43.8 L44,38.2 L47,32.0 L50,38.2 L53,43.8 L56,48.2 L59,51.0 L62,52.0" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  </g>
  <foreignObject x="78" y="310" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two almost equal frequencies}$</div></foreignObject>
  <foreignObject x="78" y="335" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{beats}$</div></foreignObject>
  <rect x="162" y="333" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="334.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$f_\text{H} = |f_1 - f_2|$</div></foreignObject>
  <path d="M4,375.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,302)">
  <circle cx="41" cy="28" r="4" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="37" cy="28" r="11" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="33" cy="28" r="18" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="29" cy="28" r="25" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="41" cy="28" r="3" fill="#1a4b2e"/>
  <path d="M34,59 L56,59" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,56.4 L56,59 L51.2,61.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="296" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{source or observer moves}$</div></foreignObject>
  <foreignObject x="436" y="321" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{frequency changes}$</div></foreignObject>
  <rect x="436" y="346" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="347.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Doppler}$</div></foreignObject>
  <path d="M362,375.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,386)">
  <path d="M4,25 H12 L24,13 V51 L12,39 H4 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M30.0,25.2 A8,8 0 0 1 30.0,38.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32.2,17.6 A17,17 0 0 1 32.2,46.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34.5,9.9 A26,26 0 0 1 34.5,54.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="78" y="380" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{loudness in decibels}$</div></foreignObject>
  <foreignObject x="78" y="405" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{intensity level}$</div></foreignObject>
  <rect x="78" y="430" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="431.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$L = 10\lg(I/I_0)\,\text{dB}$</div></foreignObject>
  <path d="M4,459.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>
<svg data-fig="kartta-3" viewBox="0 0 1060 306" role="img" aria-label="Recognition chart: how do I know which law to use? Start by asking whether the task is about motion or a wave, and see which sign fits. Beside each sign is a situation picture. Mass on a spring: the period of the oscillator is two pi times the square root of mass divided by the spring constant. The picture shows a mass m at the end of a spring, spring constant k, fixed to a wall on a smooth surface. Pendulum, small angle: the period is two pi times the square root of length divided by the acceleration of free fall. The picture shows a pendulum string of length l at an angle theta from the vertical. Wave speed, frequency, wavelength: the wave equation, speed is frequency times wavelength. The picture shows a sine wave with its wavelength lambda marked and the velocity of propagation pointing right. Two sources, reinforcement: the path difference is a whole number times the wavelength. The picture shows two sources sending waves to a point over distances s one and s two, with a large wave at the point. Two sources, cancellation: the path difference is a whole number plus a half times the wavelength. The picture shows the same arrangement but a straight line at the point, so the wave has cancelled. String or open pipe: standing wave, the natural frequency is n times the speed divided by twice the length. The picture shows the standing wave of a string vibrating between fixed ends, length L. Two nearly equal frequencies: beats, the beat frequency is the absolute difference of the frequencies. The picture shows a wave whose strength varies along a dashed envelope. Source or observer moves: the frequency changes, the Doppler effect. The picture shows the wavefronts of a moving source close together ahead of it and far apart behind it, the source&#x27;s velocity pointing right. Sound level in decibels: the sound level is ten times the base-ten logarithm of the ratio of the intensity to the threshold intensity, in decibels. The picture shows a loudspeaker sending out sound of intensity I." class="fig-rows3" style="max-width:100%;font-size:19px">
  <foreignObject x="4" y="1.5" width="202" height="23" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:19px">$\textbf{how do I tell the law?}$</div></foreignObject>
  <foreignObject x="212" y="4" width="844" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\text{motion or wave? look at the sign}$</div></foreignObject>
  <path d="M4,29.5 h1052" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,51)">
  <path d="M4,18 V46 H62" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,24 L1,28" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,32 L1,36" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M4,40 L1,44" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5,36 h3 l3,-6 l4,12 l4,-12 l4,12 l4,-12 l4,12 l3,-6 h3" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="37" y="27" width="18" height="18" rx="2" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <foreignObject x="40" y="29" width="12" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$m$</div></foreignObject>
  <foreignObject x="15" y="12" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$k$</div></foreignObject>
  <path d="M40,20 L56,20" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,17.4 L56,20 L51.2,22.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="42" y="1" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="78" y="59" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{mass on a spring}$</div></foreignObject>
  <foreignObject x="78" y="84" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{period}$</div></foreignObject>
  <rect x="172" y="82" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="176" y="80.5" width="142" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = 2\pi\sqrt{m/k}$</div></foreignObject>
  <path d="M4,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,51)">
  <path d="M14,6 H50" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32,6 V56" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M32,6 L54.0,44.1" fill="none" stroke="#1a4b2e" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="44" r="6.5" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5"/>
  <path d="M32,27 A21,21 0 0 0 42.5,24.2" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="34" y="27" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\theta$</div></foreignObject>
  <foreignObject x="46" y="17" width="8" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$l$</div></foreignObject>
  </g>
  <foreignObject x="436" y="59" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{pendulum, small angle}$</div></foreignObject>
  <foreignObject x="436" y="84" width="86" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{period}$</div></foreignObject>
  <rect x="530" y="82" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="534" y="80.5" width="142" height="26" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$T = 2\pi\sqrt{l/g}$</div></foreignObject>
  <path d="M362,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,51)">
  <path d="M2,32 H62" fill="none" stroke="#7d9a86" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M3.0,32.0 L3.6,30.6 L4.1,29.2 L4.7,27.8 L5.2,26.6 L5.8,25.3 L6.4,24.2 L6.9,23.2 L7.5,22.3 L8.1,21.5 L8.6,20.9 L9.2,20.5 L9.8,20.1 L10.3,20.0 L10.9,20.0 L11.4,20.2 L12.0,20.6 L12.6,21.1 L13.1,21.8 L13.7,22.6 L14.2,23.5 L14.8,24.6 L15.4,25.7 L15.9,27.0 L16.5,28.3 L17.1,29.7 L17.6,31.1 L18.2,32.5 L18.8,33.9 L19.3,35.3 L19.9,36.6 L20.4,37.9 L21.0,39.1 L21.6,40.1 L22.1,41.1 L22.7,42.0 L23.2,42.7 L23.8,43.3 L24.4,43.7 L24.9,43.9 L25.5,44.0 L26.1,43.9 L26.6,43.7 L27.2,43.3 L27.8,42.7 L28.3,42.0 L28.9,41.1 L29.4,40.1 L30.0,39.1 L30.6,37.9 L31.1,36.6 L31.7,35.3 L32.2,33.9 L32.8,32.5 L33.4,31.1 L33.9,29.7 L34.5,28.3 L35.1,27.0 L35.6,25.7 L36.2,24.6 L36.8,23.5 L37.3,22.6 L37.9,21.8 L38.4,21.1 L39.0,20.6 L39.6,20.2 L40.1,20.0 L40.7,20.0 L41.2,20.1 L41.8,20.5 L42.4,20.9 L42.9,21.5 L43.5,22.3 L44.1,23.2 L44.6,24.2 L45.2,25.3 L45.8,26.6 L46.3,27.8 L46.9,29.2 L47.4,30.6 L48.0,32.0 L48.6,33.4 L49.1,34.8 L49.7,36.2 L50.2,37.4 L50.8,38.7 L51.4,39.8 L51.9,40.8 L52.5,41.7 L53.1,42.5 L53.6,43.1 L54.2,43.5 L54.8,43.9 L55.3,44.0 L55.9,44.0 L56.4,43.8 L57.0,43.4" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10.5,20 V58 M40.5,20 V58" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M10.5,53 H40.5 M10.5,49 v8 M40.5,49 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="20" y="54" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\lambda$</div></foreignObject>
  <path d="M40,10 L58,10" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round"/>
  <path d="M53.2,7.4 L58,10 L53.2,12.6" fill="none" stroke="#7d9a86" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="23" y="2" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="794" y="34" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{wave speed,}$</div></foreignObject>
  <foreignObject x="794" y="56" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{frequency, wavelength}$</div></foreignObject>
  <foreignObject x="794" y="81" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{wave equation}$</div></foreignObject>
  <rect x="794" y="106" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="107.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$v = f\lambda$</div></foreignObject>
  <path d="M720,135.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,146)">
  <circle cx="6" cy="14" r="3" fill="#1a4b2e"/>
  <circle cx="6" cy="50" r="3" fill="#1a4b2e"/>
  <path d="M6,14 L38,32 L6,50" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="6" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_1$</div></foreignObject>
  <foreignObject x="17" y="45" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_2$</div></foreignObject>
  <circle cx="38" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M41.0,32.0 L41.2,31.1 L41.5,30.2 L41.7,29.3 L41.9,28.4 L42.1,27.5 L42.4,26.6 L42.6,25.8 L42.8,25.0 L43.1,24.2 L43.3,23.5 L43.5,22.8 L43.8,22.1 L44.0,21.5 L44.2,20.9 L44.4,20.4 L44.7,19.9 L44.9,19.4 L45.1,19.1 L45.4,18.7 L45.6,18.5 L45.8,18.3 L46.0,18.1 L46.3,18.0 L46.5,18.0 L46.7,18.0 L47.0,18.1 L47.2,18.3 L47.4,18.5 L47.6,18.7 L47.9,19.1 L48.1,19.4 L48.3,19.9 L48.6,20.4 L48.8,20.9 L49.0,21.5 L49.2,22.1 L49.5,22.8 L49.7,23.5 L49.9,24.2 L50.2,25.0 L50.4,25.8 L50.6,26.6 L50.9,27.5 L51.1,28.4 L51.3,29.3 L51.5,30.2 L51.8,31.1 L52.0,32.0 L52.2,32.9 L52.5,33.8 L52.7,34.7 L52.9,35.6 L53.1,36.5 L53.4,37.4 L53.6,38.2 L53.8,39.0 L54.1,39.8 L54.3,40.5 L54.5,41.2 L54.8,41.9 L55.0,42.5 L55.2,43.1 L55.4,43.6 L55.7,44.1 L55.9,44.6 L56.1,44.9 L56.4,45.3 L56.6,45.5 L56.8,45.7 L57.0,45.9 L57.3,46.0 L57.5,46.0 L57.7,46.0 L58.0,45.9 L58.2,45.7 L58.4,45.5 L58.6,45.3 L58.9,44.9 L59.1,44.6 L59.3,44.1 L59.6,43.6 L59.8,43.1 L60.0,42.5 L60.2,41.9 L60.5,41.2 L60.7,40.5 L60.9,39.8 L61.2,39.0 L61.4,38.2 L61.6,37.4 L61.9,36.5 L62.1,35.6 L62.3,34.7 L62.5,33.8 L62.8,32.9 L63.0,32.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="78" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two sources, reinforce}$</div></foreignObject>
  <foreignObject x="78" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{path difference}$</div></foreignObject>
  <rect x="78" y="190" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="82" y="191.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta s = n\lambda$</div></foreignObject>
  <path d="M4,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,146)">
  <circle cx="6" cy="14" r="3" fill="#1a4b2e"/>
  <circle cx="6" cy="50" r="3" fill="#1a4b2e"/>
  <path d="M6,14 L38,32 L6,50" fill="none" stroke="#7d9a86" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="17" y="6" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_1$</div></foreignObject>
  <foreignObject x="17" y="45" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$s_2$</div></foreignObject>
  <circle cx="38" cy="32" r="3" fill="#1a4b2e"/>
  <path d="M41,32 H63" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <foreignObject x="436" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two sources, cancel}$</div></foreignObject>
  <foreignObject x="436" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{path difference}$</div></foreignObject>
  <rect x="436" y="190" width="170" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="191.5" width="162" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\Delta s = (n + 1/2)\lambda$</div></foreignObject>
  <path d="M362,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,146)">
  <path d="M5.0,26.0 L5.6,25.0 L6.1,23.9 L6.7,22.9 L7.2,21.9 L7.8,20.9 L8.4,19.9 L8.9,18.9 L9.5,18.0 L10.1,17.1 L10.6,16.3 L11.2,15.5 L11.8,14.7 L12.3,14.0 L12.9,13.3 L13.4,12.7 L14.0,12.1 L14.6,11.7 L15.1,11.2 L15.7,10.8 L16.2,10.5 L16.8,10.3 L17.4,10.1 L17.9,10.0 L18.5,10.0 L19.1,10.0 L19.6,10.1 L20.2,10.3 L20.8,10.5 L21.3,10.8 L21.9,11.2 L22.4,11.7 L23.0,12.1 L23.6,12.7 L24.1,13.3 L24.7,14.0 L25.2,14.7 L25.8,15.5 L26.4,16.3 L26.9,17.1 L27.5,18.0 L28.1,18.9 L28.6,19.9 L29.2,20.9 L29.8,21.9 L30.3,22.9 L30.9,23.9 L31.4,25.0 L32.0,26.0 L32.6,27.0 L33.1,28.1 L33.7,29.1 L34.2,30.1 L34.8,31.1 L35.4,32.1 L35.9,33.1 L36.5,34.0 L37.1,34.9 L37.6,35.7 L38.2,36.5 L38.8,37.3 L39.3,38.0 L39.9,38.7 L40.4,39.3 L41.0,39.9 L41.6,40.3 L42.1,40.8 L42.7,41.2 L43.2,41.5 L43.8,41.7 L44.4,41.9 L44.9,42.0 L45.5,42.0 L46.1,42.0 L46.6,41.9 L47.2,41.7 L47.8,41.5 L48.3,41.2 L48.9,40.8 L49.4,40.3 L50.0,39.9 L50.6,39.3 L51.1,38.7 L51.7,38.0 L52.2,37.3 L52.8,36.5 L53.4,35.7 L53.9,34.9 L54.5,34.0 L55.1,33.1 L55.6,32.1 L56.2,31.1 L56.8,30.1 L57.3,29.1 L57.9,28.1 L58.4,27.0 L59.0,26.0" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M5.0,26.0 L5.6,27.0 L6.1,28.1 L6.7,29.1 L7.2,30.1 L7.8,31.1 L8.4,32.1 L8.9,33.1 L9.5,34.0 L10.1,34.9 L10.6,35.7 L11.2,36.5 L11.8,37.3 L12.3,38.0 L12.9,38.7 L13.4,39.3 L14.0,39.9 L14.6,40.3 L15.1,40.8 L15.7,41.2 L16.2,41.5 L16.8,41.7 L17.4,41.9 L17.9,42.0 L18.5,42.0 L19.1,42.0 L19.6,41.9 L20.2,41.7 L20.8,41.5 L21.3,41.2 L21.9,40.8 L22.4,40.3 L23.0,39.9 L23.6,39.3 L24.1,38.7 L24.7,38.0 L25.2,37.3 L25.8,36.5 L26.4,35.7 L26.9,34.9 L27.5,34.0 L28.1,33.1 L28.6,32.1 L29.2,31.1 L29.8,30.1 L30.3,29.1 L30.9,28.1 L31.4,27.0 L32.0,26.0 L32.6,25.0 L33.1,23.9 L33.7,22.9 L34.2,21.9 L34.8,20.9 L35.4,19.9 L35.9,18.9 L36.5,18.0 L37.1,17.1 L37.6,16.3 L38.2,15.5 L38.8,14.7 L39.3,14.0 L39.9,13.3 L40.4,12.7 L41.0,12.1 L41.6,11.7 L42.1,11.2 L42.7,10.8 L43.2,10.5 L43.8,10.3 L44.4,10.1 L44.9,10.0 L45.5,10.0 L46.1,10.0 L46.6,10.1 L47.2,10.3 L47.8,10.5 L48.3,10.8 L48.9,11.2 L49.4,11.7 L50.0,12.1 L50.6,12.7 L51.1,13.3 L51.7,14.0 L52.2,14.7 L52.8,15.5 L53.4,16.3 L53.9,17.1 L54.5,18.0 L55.1,18.9 L55.6,19.9 L56.2,20.9 L56.8,21.9 L57.3,22.9 L57.9,23.9 L58.4,25.0 L59.0,26.0" fill="none" stroke="#7d9a86" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <circle cx="5" cy="26" r="2.8" fill="#1a4b2e"/>
  <circle cx="32" cy="26" r="2.8" fill="#1a4b2e"/>
  <circle cx="59" cy="26" r="2.8" fill="#1a4b2e"/>
  <path d="M5,50 H59 M5,46 v8 M59,46 v8" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="27" y="51" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$L$</div></foreignObject>
  </g>
  <foreignObject x="794" y="140" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{string or open pipe}$</div></foreignObject>
  <foreignObject x="794" y="165" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{standing wave}$</div></foreignObject>
  <rect x="794" y="190" width="140" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="191.5" width="132" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$f_n = n\,v/(2L)$</div></foreignObject>
  <path d="M720,219.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(4,230)">
  <path d="M2.0,32.0 L2.6,19.3 L3.2,14.2 L3.9,19.5 L4.5,32.0 L5.1,44.1 L5.8,48.6 L6.4,43.4 L7.0,32.0 L7.6,21.4 L8.2,17.7 L8.9,22.4 L9.5,32.0 L10.1,40.4 L10.8,43.0 L11.4,39.1 L12.0,32.0 L12.6,26.4 L13.2,25.1 L13.9,27.9 L14.5,32.0 L15.1,34.5 L15.8,34.3 L16.4,32.8 L17.0,32.0 L17.6,31.2 L18.2,29.7 L18.9,29.5 L19.5,32.0 L20.1,36.1 L20.8,38.9 L21.4,37.6 L22.0,32.0 L22.6,24.9 L23.2,21.0 L23.9,23.6 L24.5,32.0 L25.1,41.6 L25.8,46.3 L26.4,42.6 L27.0,32.0 L27.6,20.6 L28.2,15.4 L28.9,19.9 L29.5,32.0 L30.1,44.5 L30.8,49.8 L31.4,44.7 L32.0,32.0 L32.6,19.3 L33.2,14.2 L33.9,19.5 L34.5,32.0 L35.1,44.1 L35.8,48.6 L36.4,43.4 L37.0,32.0 L37.6,21.4 L38.2,17.7 L38.9,22.4 L39.5,32.0 L40.1,40.4 L40.8,43.0 L41.4,39.1 L42.0,32.0 L42.6,26.4 L43.2,25.1 L43.9,27.9 L44.5,32.0 L45.1,34.5 L45.8,34.3 L46.4,32.8 L47.0,32.0 L47.6,31.2 L48.2,29.7 L48.9,29.5 L49.5,32.0 L50.1,36.1 L50.8,38.9 L51.4,37.6 L52.0,32.0 L52.6,24.9 L53.2,21.0 L53.9,23.6 L54.5,32.0 L55.1,41.6 L55.8,46.3 L56.4,42.6 L57.0,32.0 L57.6,20.6 L58.2,15.4 L58.9,19.9 L59.5,32.0 L60.1,44.5 L60.8,49.8 L61.4,44.7 L62.0,32.0" fill="none" stroke="#1a4b2e" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M2,12.0 L5,13.0 L8,15.8 L11,20.2 L14,25.8 L17,32.0 L20,25.8 L23,20.2 L26,15.8 L29,13.0 L32,12.0 L35,13.0 L38,15.8 L41,20.2 L44,25.8 L47,32.0 L50,25.8 L53,20.2 L56,15.8 L59,13.0 L62,12.0" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  <path d="M2,52.0 L5,51.0 L8,48.2 L11,43.8 L14,38.2 L17,32.0 L20,38.2 L23,43.8 L26,48.2 L29,51.0 L32,52.0 L35,51.0 L38,48.2 L41,43.8 L44,38.2 L47,32.0 L50,38.2 L53,43.8 L56,48.2 L59,51.0 L62,52.0" fill="none" stroke="#d76a10" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="3 2.5"/>
  </g>
  <foreignObject x="78" y="238" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{two almost equal frequencies}$</div></foreignObject>
  <foreignObject x="78" y="263" width="76" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{beats}$</div></foreignObject>
  <rect x="162" y="261" width="150" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="166" y="262.5" width="142" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$f_\text{H} = |f_1 - f_2|$</div></foreignObject>
  <path d="M4,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(362,230)">
  <circle cx="41" cy="28" r="4" fill="none" stroke="#1a4b2e" stroke-width="1.5"/>
  <circle cx="37" cy="28" r="11" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="33" cy="28" r="18" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="29" cy="28" r="25" fill="none" stroke="#7d9a86" stroke-width="1.5"/>
  <circle cx="41" cy="28" r="3" fill="#1a4b2e"/>
  <path d="M34,59 L56,59" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round"/>
  <path d="M51.2,56.4 L56,59 L51.2,61.6" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="19" y="51" width="14" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$\overline{v}$</div></foreignObject>
  </g>
  <foreignObject x="436" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{source or observer moves}$</div></foreignObject>
  <foreignObject x="436" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{frequency changes}$</div></foreignObject>
  <rect x="436" y="274" width="124" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="440" y="275.5" width="116" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$\text{Doppler}$</div></foreignObject>
  <path d="M362,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
  <g transform="translate(720,230)">
  <path d="M4,25 H12 L24,13 V51 L12,39 H4 Z" fill="#dfe6d5" stroke="#1a4b2e" stroke-width="1.5" stroke-linejoin="round"/>
  <path d="M30.0,25.2 A8,8 0 0 1 30.0,38.8" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M32.2,17.6 A17,17 0 0 1 32.2,46.5" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M34.5,9.9 A26,26 0 0 1 34.5,54.1" fill="none" stroke="#d76a10" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <foreignObject x="51" y="25" width="10" height="14" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:12px;color:#1a4b2e">$I$</div></foreignObject>
  </g>
  <foreignObject x="794" y="224" width="262" height="22" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:18px">$\text{loudness in decibels}$</div></foreignObject>
  <foreignObject x="794" y="249" width="262" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:17px;color:#6b7480">$\to\ \text{intensity level}$</div></foreignObject>
  <rect x="794" y="274" width="190" height="24" rx="7" fill="#1a4b2e"/>
  <foreignObject x="798" y="275.5" width="182" height="20" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:17px;color:#ffffff">$L = 10\lg(I/I_0)\,\text{dB}$</div></foreignObject>
  <path d="M720,303.5 h336" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var(--line,#e3dccb)"/>
</svg>

In the wave problems of the exam it pays to ask first what determines which quantity. The source determines the frequency, the medium the speed, and the wavelength follows from them. When a wave meets an obstacle, a gap or another wave, it reflects, diffracts or interferes, and in every case what decides is comparing distances with the wavelength.

This gives the answer to the opening question. The whistle vibrates at the frequency $3.0\,\text{kHz}$, and the same frequency is kept when the sound passes into water, so the pitch is the same. The speed of sound is about $350\,\text{m/s}$ in the warm air of the hall and about $1500\,\text{m/s}$ in water, so the wavelength grows from $0.12\,\text{m}$ to $0.50\,\text{m}$. Most of the sound is, however, reflected from the water surface, so under water the whistle sounds faint.

<svg data-fig="pilli" viewBox="0 0 600 380" role="img" aria-label="Diagram to scale: the sound of the same whistle as a pressure wave in air and in water, with a distance of one metre drawn equally long in both. Above, in air, the wavelength is 0.12 metres, so almost nine waves fit into a metre. Below, in water, the wavelength is 0.50 metres, and two waves fit into a metre. In both, one wavelength is marked with a bracket, and an arrow shows the direction of travel. The curve shows how the pressure varies. The frequency is the same in both, 3.0 kilohertz, but the speed of sound is about 350 metres per second in air and about 1500 in water." style="max-width:100%;font-size:26px">
  <foreignObject x="59.5" y="4.5" width="481" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$\text{pressure wave, same frequency } f = 3.0\,\text{kHz}$</div></foreignObject>
  <rect x="14" y="72" width="420" height="92" rx="8" fill="#eef5f9" stroke="#c9c2b2" stroke-width="1.5"/>
  <line x1="24" y1="118" x2="424" y2="118" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="5 5"/>
  <polyline points="24,118 25.5,111.5 27.5,105 29,99.5 30.5,94.5 32.5,91 34,89 35.5,88 37.5,89 39,91 40.5,94.5 42.5,99.5 44,105 45.5,111.5 47.5,118 49,124.5 50.5,131 52.5,136.5 54,141.5 55.5,145 57.5,147 59,148 60.5,147 62.5,145 64,141.5 65.5,136.5 67.5,131 69,124.5 70.5,118 72.5,111.5 74,105 75.5,99.5 77.5,94.5 79,91 80.5,89 82.5,88 84,89 85.5,91 87.5,94.5 89,99.5 90.5,105 92.5,111.5 94,118 95.5,124.5 97.5,131 99,136.5 100.5,141.5 102.5,145 104,147 105.5,148 107.5,147 109,145 110.5,141.5 112.5,136.5 114,131 115.5,124.5 117.5,118 119,111.5 120.5,105 122.5,99.5 124,94.5 125.5,91 127.5,89 129,88 130.5,89 132.5,91 134,94.5 135.5,99.5 137.5,105 139,111.5 140.5,118 142.5,124.5 144,131 145.5,136.5 147.5,141.5 149,145 150.5,147 152.5,148 154,147 155.5,145 157.5,141.5 159,136.5 160.5,131 162.5,124.5 164,118 165.5,111.5 167.5,105 169,99.5 170.5,94.5 172.5,91 174,89 175.5,88 177.5,89 179,91 180.5,94.5 182.5,99.5 184,105 185.5,111.5 187.5,118 189,124.5 190.5,131 192.5,136.5 194,141.5 195.5,145 197.5,147 199,148 200.5,147 202.5,145 204,141.5 205.5,136.5 207.5,131 209,124.5 210.5,118 212.5,111.5 214,105 215.5,99.5 217.5,94.5 219,91 220.5,89 222.5,88 224,89 225.5,91 227.5,94.5 229,99.5 230.5,105 232.5,111.5 234,118 235.5,124.5 237.5,131 239,136.5 240.5,141.5 242.5,145 244,147 245.5,148 247.5,147 249,145 250.5,141.5 252.5,136.5 254,131 255.5,124.5 257.5,118 259,111.5 260.5,105 262.5,99.5 264,94.5 265.5,91 267.5,89 269,88 270.5,89 272.5,91 274,94.5 275.5,99.5 277.5,105 279,111.5 280.5,118 282.5,124.5 284,131 285.5,136.5 287.5,141.5 289,145 290.5,147 292.5,148 294,147 295.5,145 297.5,141.5 299,136.5 300.5,131 302.5,124.5 304,118 305.5,111.5 307.5,105 309,99.5 310.5,94.5 312.5,91 314,89 315.5,88 317.5,89 319,91 320.5,94.5 322.5,99.5 324,105 325.5,111.5 327.5,118 329,124.5 330.5,131 332.5,136.5 334,141.5 335.5,145 337.5,147 339,148 340.5,147 342.5,145 344,141.5 345.5,136.5 347.5,131 349,124.5 350.5,118 352.5,111.5 354,105 355.5,99.5 357.5,94.5 359,91 360.5,89 362.5,88 364,89 365.5,91 367.5,94.5 369,99.5 370.5,105 372.5,111.5 374,118 375.5,124.5 377.5,131 379,136.5 380.5,141.5 382.5,145 384,147 385.5,148 387.5,147 389,145 390.5,141.5 392.5,136.5 394,131 395.5,124.5 397.5,118 399,111.5 400.5,105 402.5,99.5 404,94.5 405.5,91 407.5,89 409,88 410.5,89 412.5,91 414,94.5 415.5,99.5 417.5,105 419,111.5 420.5,118 422.5,124.5 424,131" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <foreignObject x="446" y="84.5" width="49" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{air}$</div></foreignObject>
  <foreignObject x="446" y="119.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\lambda \approx 0.12\,\text{m}$</div></foreignObject>
  <path d="M35.5,84 V78 H82.5 V84" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="49" y="47.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda$</div></foreignObject>
  <foreignObject x="24" y="167.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$v \approx 350\,\text{m/s}$</div></foreignObject>
  <rect x="14" y="232" width="420" height="92" rx="8" fill="#dcecf8" stroke="#c9c2b2" stroke-width="1.5"/>
  <line x1="24" y1="278" x2="424" y2="278" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="5 5"/>
  <polyline points="24,278 25.5,276.5 27.5,275 29,273.5 30.5,272 32.5,270 34,268.5 35.5,267 37.5,266 39,264.5 40.5,263 42.5,261.5 44,260.5 45.5,259 47.5,258 49,257 50.5,255.5 52.5,254.5 54,253.5 55.5,253 57.5,252 59,251.5 60.5,250.5 62.5,250 64,249.5 65.5,249 67.5,248.5 69,248.5 70.5,248 72.5,248 74,248 75.5,248 77.5,248 79,248.5 80.5,248.5 82.5,249 84,249.5 85.5,250 87.5,250.5 89,251.5 90.5,252 92.5,253 94,253.5 95.5,254.5 97.5,255.5 99,257 100.5,258 102.5,259 104,260.5 105.5,261.5 107.5,263 109,264.5 110.5,266 112.5,267 114,268.5 115.5,270 117.5,272 119,273.5 120.5,275 122.5,276.5 124,278 125.5,279.5 127.5,281 129,282.5 130.5,284 132.5,286 134,287.5 135.5,289 137.5,290 139,291.5 140.5,293 142.5,294.5 144,295.5 145.5,297 147.5,298 149,299 150.5,300.5 152.5,301.5 154,302.5 155.5,303 157.5,304 159,304.5 160.5,305.5 162.5,306 164,306.5 165.5,307 167.5,307.5 169,307.5 170.5,308 172.5,308 174,308 175.5,308 177.5,308 179,307.5 180.5,307.5 182.5,307 184,306.5 185.5,306 187.5,305.5 189,304.5 190.5,304 192.5,303 194,302.5 195.5,301.5 197.5,300.5 199,299 200.5,298 202.5,297 204,295.5 205.5,294.5 207.5,293 209,291.5 210.5,290 212.5,289 214,287.5 215.5,286 217.5,284 219,282.5 220.5,281 222.5,279.5 224,278 225.5,276.5 227.5,275 229,273.5 230.5,272 232.5,270 234,268.5 235.5,267 237.5,266 239,264.5 240.5,263 242.5,261.5 244,260.5 245.5,259 247.5,258 249,257 250.5,255.5 252.5,254.5 254,253.5 255.5,253 257.5,252 259,251.5 260.5,250.5 262.5,250 264,249.5 265.5,249 267.5,248.5 269,248.5 270.5,248 272.5,248 274,248 275.5,248 277.5,248 279,248.5 280.5,248.5 282.5,249 284,249.5 285.5,250 287.5,250.5 289,251.5 290.5,252 292.5,253 294,253.5 295.5,254.5 297.5,255.5 299,257 300.5,258 302.5,259 304,260.5 305.5,261.5 307.5,263 309,264.5 310.5,266 312.5,267 314,268.5 315.5,270 317.5,272 319,273.5 320.5,275 322.5,276.5 324,278 325.5,279.5 327.5,281 329,282.5 330.5,284 332.5,286 334,287.5 335.5,289 337.5,290 339,291.5 340.5,293 342.5,294.5 344,295.5 345.5,297 347.5,298 349,299 350.5,300.5 352.5,301.5 354,302.5 355.5,303 357.5,304 359,304.5 360.5,305.5 362.5,306 364,306.5 365.5,307 367.5,307.5 369,307.5 370.5,308 372.5,308 374,308 375.5,308 377.5,308 379,307.5 380.5,307.5 382.5,307 384,306.5 385.5,306 387.5,305.5 389,304.5 390.5,304 392.5,303 394,302.5 395.5,301.5 397.5,300.5 399,299 400.5,298 402.5,297 404,295.5 405.5,294.5 407.5,293 409,291.5 410.5,290 412.5,289 414,287.5 415.5,286 417.5,284 419,282.5 420.5,281 422.5,279.5 424,278" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round"/>
  <foreignObject x="446" y="244.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{water}$</div></foreignObject>
  <foreignObject x="446" y="279.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\lambda \approx 0.50\,\text{m}$</div></foreignObject>
  <path d="M74,244 V238 H274 V244" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round"/>
  <foreignObject x="164" y="207.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda$</div></foreignObject>
  <foreignObject x="24" y="327.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$v \approx 1500\,\text{m/s}$</div></foreignObject>
  <line x1="446" y1="362" x2="528" y2="362" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M540,362 L527,368 L527,356 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="446" y="321.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\text{travels}$</div></foreignObject>
  <line x1="24" y1="360" x2="424" y2="360" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="24" y1="352" x2="24" y2="368" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="424" y1="352" x2="424" y2="368" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="201.5" y="327.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$1\,\text{m}$</div></foreignObject>
</svg>

```pysahdy
Why does the pitch of a whistle stay the same when the sound passes from air into water, even though the wavelength changes?
---
The source determines the frequency, and it stays the same. The speed of sound is greater in water, so by the wave equation $v = f\lambda$ the wavelength grows.
```

## Formula: Oscillation, waves and sound

### Oscillators

```kaavat
frequency :: f = \frac{1}{T}
harmonic force :: \overline{F} = -k\overline{x}
period of a harmonic oscillator :: T = 2\pi\sqrt{\frac{m}{k}}
period of a simple pendulum :: T = 2\pi\sqrt{\frac{l}{g}}
```

where $f$ is the frequency ($\text{Hz}$), $T$ the period ($\text{s}$), $\overline{F}$ the spring force ($\text{N}$), $k$ the spring constant ($\text{N/m}$), $\overline{x}$ the displacement from the equilibrium position ($\text{m}$); the minus sign says that the force points towards the equilibrium position, $m$ the mass ($\text{kg}$) and $l$ the length of the pendulum ($\text{m}$). The spring force holds when the spring is not stretched too far. The period of the pendulum holds for small swings, and it does not depend on the mass. The elastic potential energy of a spring is $E_\text{p} = \tfrac12 kx^2$, and without friction the energy of the oscillation $\tfrac12 kA^2$ is conserved.

### Waves

```kaavat
wave equation :: v = f\lambda
\Delta s = n\lambda
\Delta s = \left(n + \tfrac12\right)\lambda
```

where $v$ is the speed of the wave ($\text{m/s}$), $\lambda$ the wavelength ($\text{m}$) and $\Delta s$ the path difference from two sources oscillating in phase ($\text{m}$), $n = 0, 1, 2, \ldots$ The first condition gives constructive and the second destructive interference. Diffraction is strong when the width of the gap or obstacle is about the wavelength or smaller. In reflection the angle of incidence equals the angle of reflection, when the angles are measured from the normal to the surface.

```pysahdy
Two sources oscillating in phase are at a path difference of $\Delta s = \tfrac12\lambda$ from the observation point. Does the wave get stronger or weaker?
---
It gets weaker. A path difference $\left(n + \tfrac12\right)\lambda$ ($n = 0$) is the condition for destructive interference.
```

In a standing wave the distance between neighbouring nodes is $\tfrac{\lambda}{2}$. A string and an open tube have the natural frequencies $f_n = n \cdot \tfrac{v}{2L}$, $n = 1, 2, 3, \ldots$, and a tube closed at one end $f_n = n \cdot \tfrac{v}{4L}$, $n = 1, 3, 5, \ldots$, where $L$ is the length of the string or the tube.

<svg data-fig="ominais" viewBox="0 0 600 466" role="img" aria-label="Diagram, not to scale: three standing waves at the fundamental frequency one below the other, each of length L. At the top a string fixed at both ends: there is a node at each end and an antinode in the middle, and the length of the string is half the wavelength. In the middle a tube open at both ends: the displacement antinodes of the air are at the ends of the tube and the node in the middle, and the length of the tube is half the wavelength. At the bottom a tube closed at one end: there is a node at the closed end and an antinode at the open end, and the length of the tube is a quarter of the wavelength." style="max-width:100%;font-size:26px">
  <image href="pics/fy9/fy9-aallot-ominais.webp" x="0" y="0" width="600" height="470" preserveAspectRatio="none"/>
  <foreignObject x="390" y="36.5" width="89" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{string}$</div></foreignObject>
  <foreignObject x="390" y="74.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$L = \lambda/2$</div></foreignObject>
  <foreignObject x="190" y="245.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{N}$</div></foreignObject>
  <foreignObject x="30" y="245.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{A}$</div></foreignObject>
  <foreignObject x="350" y="245.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{A}$</div></foreignObject>
  <foreignObject x="390" y="174.5" width="116" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{open tube}$</div></foreignObject>
  <foreignObject x="390" y="212.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$L = \lambda/2$</div></foreignObject>
  <foreignObject x="54" y="379.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{N}$</div></foreignObject>
  <foreignObject x="350" y="379.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{A}$</div></foreignObject>
  <foreignObject x="390" y="308.5" width="143" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$\text{closed tube}$</div></foreignObject>
  <foreignObject x="390" y="346.5" width="76" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:26px">$L = \lambda/4$</div></foreignObject>
  <foreignObject x="189" y="412.5" width="22" height="31" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:26px">$L$</div></foreignObject>
  <foreignObject x="390" y="431.5" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{N node, A antinode}$</div></foreignObject>
</svg>

### Sound

```kaavat
beat frequency :: f_\text{H} = |f_1 - f_2|
Doppler effect, source moving towards the observer :: f = f_0\,\frac{v}{v - v_\text{L}}
Doppler effect, source moving away from the observer :: f = f_0\,\frac{v}{v + v_\text{L}}
Doppler effect, observer moving towards the source :: f = f_0\,\frac{v + v_\text{H}}{v}
Doppler effect, observer moving away from the source :: f = f_0\,\frac{v - v_\text{H}}{v}
intensity :: I = \frac{P}{A}
sound intensity level :: L = 10\lg\left(\frac{I}{I_0}\right)\,\text{dB}
```

where $f_\text{H}$ is the beat frequency ($\text{Hz}$), $f_0$ the frequency of the source and $f$ the heard frequency ($\text{Hz}$), $v$ the speed of sound, $v_\text{L}$ the speed of the source and $v_\text{H}$ the speed of the observer relative to the air ($\text{m/s}$). The Doppler formulas hold when only one of them moves and the speed is smaller than the speed of sound. The intensity is the power $P$ per unit area $A$. The sound of a point source spreads at the distance $r$ over a sphere of area $A = 4\pi r^2$, when there are no reflections. $L$ is the intensity level and $I_0 = 1.0 \cdot 10^{-12}\,\text{W/m}^2$. The distance from an echo is $d = \tfrac{vt}{2}$, because the pulse travels the distance twice.

```pysahdy
A sound source moves towards the observer. Is the sound heard higher or lower than the original?
---
Higher. In $f = f_0\,\tfrac{v}{v - v_\text{L}}$ the denominator is smaller than $v$, so $f > f_0$.
```

## Common mistakes {Virheet}

- **Amplitude from one extreme position to the other.** The amplitude is measured from the equilibrium position, so it is half the distance between the extreme positions.
- **Half a period.** Two successive passes through the equilibrium position are only $\tfrac{T}{2}$ apart; a period is the interval between two peaks.
- **The frequency changes in the medium.** The frequency stays the same when a wave passes from one medium into another; the speed and the wavelength change.
- **A snapshot and the graph of one point mixed up.** Read the horizontal axis first: from an $(x, y)$ graph you read $\lambda$, from a $(t, y)$ graph $T$.
- **Decibels are added.** Two equally loud independent sources raise the level by about $3\,\text{dB}$, because the intensities are added.
- **An echo without dividing by two.** An echo travels the distance there and back, so $d = \tfrac{vt}{2}$.
- **The sign in the Doppler formula.** Check at the end that approaching gives $f > f_0$ and moving away $f < f_0$.

## Review if needed {Kertaa}

- The quantities of oscillation: [*Describing oscillation: period, frequency and amplitude*](fy5-7.html). The spring and its energy: [*Spring force and spring energy*](fy5-8.html). Periods: [*The mass–spring oscillator and the pendulum*](fy5-9.html).
- Waves: [*How waves form and travel*](fy5-10.html), [*A wave meets an obstacle or a gap*](fy5-11.html), [*When waves combine: superposition and interference*](fy5-12.html) and [*Standing waves: nodes, antinodes and natural frequencies*](fy5-13.html).
- Sound: [*Sound as a wave: pitch, timbre and the Doppler effect*](fy5-14.html), [*Intensity and the decibel scale*](fy5-15.html) and [*Noise, acoustics and sound reproduction*](fy5-16.html).
- Echoes and earthquakes: [*Applied chapter: ultrasound imaging and earthquake waves*](fy5-17.html).

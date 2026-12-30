# The photoelectric effect and the photon

> **Why** can light sometimes release electrons from a metal and sometimes not?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: on a laboratory bench there are two glass-domed electroscopes with a shiny zinc plate on top of each. Above the left one a small ultraviolet lamp glows violet, small blue electrons fly from the plate and the leaves of the electroscope hang down. Above the right one a large red lamp shines brightly, but no electrons are released and the leaves of the electroscope are still apart." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-1-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

### Light releases electrons from a metal
When a negatively charged zinc plate is illuminated with ultraviolet radiation of short enough wavelength, the plate quickly loses its charge: the radiation releases electrons from the surface of the plate. This phenomenon is called the **photoelectric effect**. A metal contains many electrons that move freely inside it but cannot leave through its surface on their own. The smallest energy needed to release an electron from a metal is called the **work function** $W$. It depends on the metal: for sodium it is about $2.4\,\text{eV}$ and for zinc about $4.3\,\text{eV}$. The electronvolt is a unit of energy: $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$ (the unit is explained further at the end of this chapter).

<svg data-fig="ilmio" viewBox="0 0 600 340" role="img" aria-label="Schematic figure, not to scale: a horizontal zinc plate at the bottom of the figure. On the left, four photons of red light, wavelength 650 nanometres, hit the plate, drawn as wavy arrows labelled hf. No electrons are released from the plate. On the right, only two photons of ultraviolet light, wavelength 254 nanometres, hit the plate, and from the point of impact of each one a blue electron, e minus, leaves with a velocity arrow, v with a bar above it, pointing up and to the right. A vertical dashed line separates the two situations." style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-1-ilmio.webp" x="2.5" y="1.2" width="594.1" height="346.5" preserveAspectRatio="none"/>
  <foreignObject x="240" y="303.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{zinc plate}$</div></foreignObject>
  <foreignObject x="40" y="13.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{red light}$</div></foreignObject>
  <foreignObject x="40" y="45.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\lambda = 650\,\text{nm}$</div></foreignObject>
  <foreignObject x="35" y="153.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#db0000">$hf$</div></foreignObject>
  <foreignObject x="334" y="13.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{ultraviolet light}$</div></foreignObject>
  <foreignObject x="334" y="45.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\lambda = 254\,\text{nm}$</div></foreignObject>
  <foreignObject x="317" y="153.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#7048e8">$hf$</div></foreignObject>
  <foreignObject x="512" y="231.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$e^-$</div></foreignObject>
  <foreignObject x="546" y="155.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$\overline{v}$</div></foreignObject>
</svg>

### The wave model does not explain the observations
Light is electromagnetic wave motion, and the intensity $I = P/A$ (unit $\text{W/m}^2$; $P$ is the power and $A$ the area) of a wave tells how much radiation energy passes each second through a unit area perpendicular to the direction of travel. According to the wave model, brighter light should therefore release electrons more easily and give them more kinetic energy, whatever the colour. With dim light, an electron should collect energy for some time before it is released. Experiments in the early 1900s, in which the number and kinetic energy of the released electrons were measured carefully, gave a completely different result:

- **Threshold.** According to the wave model, any light would release electrons if it were bright enough. In experiments no electrons are released at all if the frequency of the light is too low, however bright the light is.
- **Delay.** According to the wave model, with dim light the release would start after a delay. In experiments electrons are released immediately when the light hits the plate, even with dim light.
- **Intensity.** According to the wave model, brighter light would give the electrons more kinetic energy. In experiments brighter light of the same colour releases more electrons per second, but their maximum kinetic energy stays the same.
- **Frequency.** In experiments the maximum kinetic energy of the electrons grows as the frequency of the light grows. In the wave model the frequency has no such role.

### The photon: a quantum of light energy
Albert Einstein explained the observations in 1905. The energy of light is not spread evenly over a wave, but is packed into separate portions, or **quanta**. A quantum of light is called a **photon**. The energy of one photon is $E = hf$, where $f$ is the frequency of the light and $h$ is the **Planck constant**. A photon gives all of its energy to one electron at once, and in ordinary light an electron does not have time to collect energy from several photons. If $hf < W$, ordinary light does not release the electron, however many photons arrive. Only in very intense laser pulses can an electron get energy from several photons at once. If $hf > W$, the electron can be released and the excess energy remains with it as kinetic energy.

<svg data-fig="energia" viewBox="0 0 600 304" role="img" aria-label="Energy diagram to scale for sodium: the lower horizontal line is the energy of the most weakly bound electron in the metal, and the upper one, 2.36 electronvolts higher, is the energy at which an electron just gets free. The difference is the work function W. Three vertical photon arrows start from the lower line, and their length is the photon energy hf. The photon of red light, 650 nanometres and 1.91 electronvolts, stays below the line: hf is smaller than W, and the electron is not released. The photon of green light, 525 nanometres, reaches exactly the line: hf is equal to W. The photon of violet light, 405 nanometres and 3.06 electronvolts, reaches over the line; the part above it, 0.70 electronvolts, is the maximum kinetic energy of the electron, E k max, marked with a blue bracket." style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-1-energia.webp" x="0" y="2.5" width="600" height="316.2" preserveAspectRatio="none"/>
  <foreignObject x="92" y="66" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{free}$</div></foreignObject>
  <foreignObject x="11" y="207.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{in the metal}$</div></foreignObject>
  <foreignObject x="532" y="136.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$W$</div></foreignObject>
  <foreignObject x="214" y="150.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#db0000">$hf$</div></foreignObject>
  <foreignObject x="158.5" y="233.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$650\,\text{nm}$</div></foreignObject>
  <foreignObject x="171" y="263.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$hf < W$</div></foreignObject>
  <foreignObject x="334" y="136.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#3fc600">$hf$</div></foreignObject>
  <foreignObject x="278.5" y="233.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$525\,\text{nm}$</div></foreignObject>
  <foreignObject x="291" y="263.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$hf = W$</div></foreignObject>
  <foreignObject x="454" y="95.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6f00ac">$hf$</div></foreignObject>
  <foreignObject x="398.5" y="233.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$405\,\text{nm}$</div></foreignObject>
  <foreignObject x="411" y="263.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$hf > W$</div></foreignObject>
  <foreignObject x="153" y="191.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#1971c2">$e^-$</div></foreignObject>
  <foreignObject x="478" y="39" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$E_\text{k,max}$</div></foreignObject>
</svg>

```pysahdy
Suppose that in the wave model an electron can collect energy only from an area of $1.0 \cdot 10^{-19}\,\text{m}^2$ (about the cross-section of one atom) and the intensity of the dim light is $1.0 \cdot 10^{-3}\,\text{W/m}^2$. The work function of zinc is $4.3\,\text{eV}$. How long would collecting the energy take, and what is observed in the experiment?
---
The power received by one electron is $P = 1.0 \cdot 10^{-3}\,\text{W/m}^2 \cdot 1.0 \cdot 10^{-19}\,\text{m}^2 = 1.0 \cdot 10^{-22}\,\text{W}$ and $W = 4.3 \cdot 1.602 \cdot 10^{-19}\,\text{J} = 6.9 \cdot 10^{-19}\,\text{J}$. The time is $t = W/P = 6.9 \cdot 10^{3}\,\text{s}$, about $1.9\,\text{h}$. In the experiment electrons are still released immediately, so the wave model fails.
```

With this model every observation is explained. For light of one colour, the intensity tells how many photons hit the surface each second: brighter light therefore releases more electrons per second, but a single electron still receives only the energy of one photon. The frequency determines the energy of one photon and therefore the maximum kinetic energy of the electron. There is no delay, because already the first photon with enough energy can release an electron. In this model energy is **quantised**: radiation and matter exchange energy only in whole photon energies.

```pysahdy
The energy of a photon of red light is smaller than the work function $W$ of a metal, and no electrons are released. What is observed if the frequency is raised so that the photon energy is only slightly greater than $W$, while the intensity stays low?
---
Electrons are released immediately, because one photon is enough. The kinetic energy $hf - W$ is almost zero, and few electrons are released because few photons arrive per second.
```

<figure class="unit-photo"><img src="pics/fy8/photomultiplier-tube.webp" alt="A large round glass bulb with a mirror-like inner surface in a museum display case."><figcaption>A photomultiplier tube from the Super-Kamiokande neutrino detector in a museum in Tokyo. A photon hitting the inner surface of the bulb releases an electron in the photoelectric effect, and the tube amplifies it into a measurable electric pulse.</figcaption></figure>

### The electronvolt
The energies of photons and electrons are very small numbers in joules, so they are often given in the unit **electronvolt** ($\text{eV}$). One electronvolt is the energy an electron gains when it is accelerated in an electric field through a voltage of $1\,\text{V}$. Since the magnitude of the charge of the electron is $e = 1.602 \cdot 10^{-19}\,\text{C}$, we have $$
\begin{aligned}
&1\,\text{eV} \\
&= 1.602 \cdot 10^{-19}\,\text{C} \cdot 1\,\text{V} \\
&= 1.602 \cdot 10^{-19}\,\text{J}
\end{aligned}
$$. The conversion is done by substitution: for example $$
\begin{aligned}
&3.20 \cdot 10^{-19}\,\text{J} \\
&= \tfrac{3.20 \cdot 10^{-19}}{1.602 \cdot 10^{-19}}\,\text{eV} \\
&\approx 2.00\,\text{eV}
\end{aligned}
$$.

## Formula: Photon energy

### Frequency and wavelength
The energy of a photon of radiation with frequency $f$ is
```kaavat
photon energy :: E = hf
```
where $E$ is the photon energy ($\text{J}$), $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$ is the Planck constant and $f$ is the frequency of the radiation ($\text{Hz}$). Electromagnetic radiation travels in a vacuum at the speed of light $c = 2.998 \cdot 10^8\,\text{m/s}$, and the basic equation of wave motion gives $c = f\lambda$. Substituting $f = \tfrac{c}{\lambda}$ gives
```kaavat
photon energy :: E = \frac{hc}{\lambda}
```
where $\lambda$ is the wavelength of the radiation in a vacuum ($\text{m}$). The shorter the wavelength, the greater the photon energy. For example, the photon energy of green light, $\lambda = 500\,\text{nm}$, is $$
\begin{aligned}
&E \\
&= \tfrac{6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2.998 \cdot 10^8\,\text{m/s}}{500 \cdot 10^{-9}\,\text{m}} \\
&= 3.97 \cdot 10^{-19}\,\text{J}
\end{aligned}
$$, or $2.48\,\text{eV}$. For estimates it is worth converting the product $hc$ once into electronvolts and nanometres. Since $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$ and $1\,\text{m} = 10^{9}\,\text{nm}$, the product is

```latex
\begin{aligned}
hc &= 1.986 \cdot 10^{-25}\,\text{J}\,\text{m} \\
&= \tfrac{1.986 \cdot 10^{-25}}{1.602 \cdot 10^{-19}}\,\text{eV}\,\text{m} \\
&\approx 1.240 \cdot 10^{-6}\,\text{eV}\,\text{m} \\
&= 1240\,\text{eV}\,\text{nm}
\end{aligned}
```
With it you get a quick estimate: the energy of a $500\,\text{nm}$ photon is about $1240\,\text{eV}\,\text{nm} : 500\,\text{nm} \approx 2.5\,\text{eV}$.

### The photoelectric equation
When a photon releases an electron, its energy is used for the work function, and the rest remains as the kinetic energy of the electron. Conservation of energy gives Einstein's photoelectric equation
```latex
hf = W + E_\text{k,max}
```
where $hf$ is the photon energy, $W$ is the work function of the metal and $E_\text{k,max}$ is the maximum possible kinetic energy of the released electron. The kinetic energy is the *maximum* because an electron released from deeper in the metal loses part of its energy on the way to the surface, and its kinetic energy is then smaller. Electrons are released only if $hf \geq W$. The smallest frequency that releases electrons is the **threshold frequency** $f_0 = \tfrac{W}{h}$, and the corresponding longest wavelength that releases electrons is $\lambda_0 = \tfrac{hc}{W}$. For sodium $\lambda_0 \approx 525\,\text{nm}$, which is in the middle of green light. Red, yellow and yellowish-green light therefore do not release electrons from sodium, but blue-green, blue and violet light do.

<svg data-fig="kuvaaja" viewBox="0 0 600 400" role="img" aria-label="Graph to scale: the maximum kinetic energy of the released electrons in electronvolts as a function of the frequency of the light, the frequency axis from zero to 16 times 10 to the power 14 hertz. The line for sodium starts on the horizontal axis at the threshold frequency 5.7 times 10 to the power 14 hertz and rises to the value 4.3 electronvolts. The line for zinc starts at the threshold frequency 10.5 times 10 to the power 14 hertz and is parallel to the line for sodium. Below the threshold frequency no electrons are released. On the line for sodium a dashed triangle shows the slope, and the label says that the slope is the Planck constant h." style="max-width:100%;font-size:24px">
  <line x1="136.5" y1="340" x2="136.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="177" y1="340" x2="177" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="217.5" y1="340" x2="217.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="258" y1="340" x2="258" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="298.5" y1="340" x2="298.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="339" y1="340" x2="339" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="379.5" y1="340" x2="379.5" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="420" y1="340" x2="420" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="283" x2="420" y2="283" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="226.5" x2="420" y2="226.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="169.5" x2="420" y2="169.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="113" x2="420" y2="113" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="56" x2="420" y2="56" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="340" x2="434" y2="340" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M446,340 L433,346 L433,334 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="341" x2="96" y2="42" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,30 L102,43 L90,43 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="136.5" y1="340" x2="136.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="126.5" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="177" y1="340" x2="177" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="167" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="217.5" y1="340" x2="217.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="207.5" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="258" y1="340" x2="258" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="248" y="349.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$8$</div></foreignObject>
  <line x1="298.5" y1="340" x2="298.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="282" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10$</div></foreignObject>
  <line x1="339" y1="340" x2="339" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="322.5" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$12$</div></foreignObject>
  <line x1="379.5" y1="340" x2="379.5" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="363" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$14$</div></foreignObject>
  <line x1="420" y1="340" x2="420" y2="347" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="403.5" y="349.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$16$</div></foreignObject>
  <line x1="89" y1="283" x2="96" y2="283" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="268.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="89" y1="226.5" x2="96" y2="226.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="212" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="89" y1="169.5" x2="96" y2="169.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="155" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$3$</div></foreignObject>
  <line x1="89" y1="113" x2="96" y2="113" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="98.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="89" y1="56" x2="96" y2="56" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="64" y="41.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$5$</div></foreignObject>
  <foreignObject x="66" y="345.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="452" y="325.5" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$f\ (10^{14}\,\text{Hz})$</div></foreignObject>
  <foreignObject x="86" y="-0.5" width="137" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$E_\text{k,max}\ (\text{eV})$</div></foreignObject>
  <polyline points="211.5,340 420,98" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="211.5" cy="340" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="430" y="83.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$\text{sodium}$</div></foreignObject>
  <foreignObject x="170.5" y="305.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#e8590c">$f_0$</div></foreignObject>
  <polyline points="308.5,340 420,210.5" fill="none" stroke="#6c757d" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="308.5" cy="340" r="6.5" fill="#6c757d" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="430" y="196" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6c757d">$\text{zinc}$</div></foreignObject>
  <foreignObject x="267.5" y="305.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6c757d">$f_0$</div></foreignObject>
  <line x1="278" y1="262.5" x2="359" y2="262.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="359" y1="262.5" x2="359" y2="168.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <foreignObject x="120.5" y="115.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\text{slope} = h$</span></div></foreignObject>
</svg>

When the equation is written in the form $E_\text{k,max} = hf - W$, it is the equation of a straight line: the maximum kinetic energy grows steadily with the frequency, and the slope of the line is the Planck constant $h$ for all metals. The lines of different metals are therefore parallel, and each starts on the horizontal axis at the threshold frequency of its metal. Robert Millikan measured such lines in 1916 and obtained the Planck constant from the slope. The intensity of the light does not appear in the equation at all.

### Measuring the kinetic energy: the stopping voltage
The maximum kinetic energy of the electrons is measured with a photocell. Light releases electrons from a metal plate of the cell, the cathode. The electrons fly to the opposite plate, the anode, and a current flows in the circuit. When a voltage that slows the electrons down is connected between the plates, fewer and fewer electrons reach the anode. The **stopping voltage** $U_\text{s}$ is the smallest retarding voltage at which the current stops completely. Then the work $eU_\text{s}$ done by the electric field is just enough to stop even the fastest electrons:
```latex
eU_\text{s} = E_\text{k,max} = hf - W
```
where $e$ is the elementary charge and $U_\text{s}$ the stopping voltage ($\text{V}$). The stopping voltage in volts is the same number as the maximum kinetic energy in electronvolts: if $E_\text{k,max} = 0.78\,\text{eV}$, then $U_\text{s} = 0.78\,\text{V}$. In the graph $(f, U_\text{s})$ the points lie on a straight line whose slope is $\tfrac{h}{e}$ and which crosses the frequency axis at the threshold frequency $f_0$. Making the light brighter increases the current but does not change the stopping voltage.

The figure shows the photocell circuit and a schematic graph of the current as a function of the voltage for light of the same frequency at two light powers.

<svg data-fig="pysaytys" viewBox="0 0 600 776" role="img" aria-label="Top: a photocell: light releases electrons from the cathode, and they fly to the anode. The outer circuit has an ammeter and an adjustable voltage source whose positive terminal is on the cathode side and negative terminal on the anode side, so the voltage slows the electrons down. Bottom: a schematic graph of the current I as a function of the voltage U for light of the same frequency at two light powers. With the brighter light the current is twice as large, but both curves fall to zero at the same point U = −U_s, that is, at the stopping voltage. On the accelerating side the terminals of the source have been swapped." style="max-width:100%;font-size:24px">
  <ellipse cx="300" cy="140" rx="190" ry="78" fill="#eef5f9" stroke="#6c757d" stroke-width="3"/>
  <rect x="160" y="92" width="16" height="96" rx="4" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <rect x="424" y="92" width="16" height="96" rx="4" fill="#c4ccd4" stroke="#1f2933" stroke-width="2.5"/>
  <polyline points="284,22 282,21.5 280,21 278.5,20.5 277,21 276,21.5 276,22.5 276,24 276.5,26 277,28 278,30 278.5,32 279,34 279,35.5 278.5,36 277.5,36.5 276,36.5 274.5,36.5 272.5,36 270,35 268,34.5 266,34 264.5,34 263.5,34 263,35 263,36.5 263,38 263.5,40 264.5,42 265,44 265.5,46 266,47.5 266,49 265,49.5 264,50 262.5,50 260.5,49.5 258.5,49 256.5,48 254.5,47.5 252.5,47 251,47.5 250.5,48 250,49 250,50 250.5,52 251,54 251.5,56 252.5,58 253,60 253,61.5 252.5,62.5 251.5,63 250.5,63.5 249,63 247,62.5 244.5,62 242.5,61 240.5,60.5 239,60.5 238,60.5 237,61.5 237,62.5 237,64 237.5,66 238,68 239,70 239.5,72 240,74 240,75.5 239.5,76 238.5,76.5 237,76.5 235,76 233,75.5 231,75 229,74.5 227,74 225.5,74 224.5,74 224,75 223.5,76.5 224,78 224.5,80 225.5,82 226,84 226.5,86 227,87.5 226.5,89 226,89.5 225,90 223,90 221.5,89.5 219,88.5 217,88 215,87.5 213.5,87 212,87 211,88 210.5,89 210.5,90 211,92 212,94 212.5,96 213,98 213.5,100 213.5,101.5 213.5,102.5 212.5,103 211,103.5 209.5,103 207.5,102.5 205.5,101.5 203.5,101 201.5,100.5 199.5,100.5 198.5,100.5 198,101.5 197.5,102.5 198,104 198.5,106 199,108 199.5,110 200.5,112 200.5,114 200.5,115.5 200,116 199,116.5 197.5,116.5 195.5,116 193.5,115.5 192.5,115" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M179.5,128.5 L188.5,107 L201,119 Z" fill="#e8590c" stroke-linejoin="round"/>
  <circle cx="230" cy="120" r="13" fill="#d0e6fb" stroke="#1971c2" stroke-width="3"/>
  <line x1="224" y1="120" x2="236" y2="120" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="246" y1="120" x2="283" y2="120" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M294,120 L282,125.5 L282,114.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <circle cx="290" cy="160" r="13" fill="#d0e6fb" stroke="#1971c2" stroke-width="3"/>
  <line x1="284" y1="160" x2="296" y2="160" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="306" y1="160" x2="343" y2="160" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M354,160 L342,165.5 L342,154.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="290" y="11.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$\text{light}$</div></foreignObject>
  <line x1="102" y1="140" x2="156" y2="140" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="444" y1="140" x2="498" y2="140" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="1" y="125.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{cathode}$</div></foreignObject>
  <foreignObject x="504" y="125.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{anode}$</div></foreignObject>
  <foreignObject x="353.5" y="103.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#1971c2">$e^-$</div></foreignObject>
  <polyline points="168,188 168,290 196,290" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="220" cy="290" r="24" fill="#ffffff" stroke="#1f2933" stroke-width="3"/>
  <foreignObject x="210" y="275.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{A}$</div></foreignObject>
  <polyline points="244,290 330,290" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="330" y1="260" x2="330" y2="320" stroke="#1f2933" stroke-width="3" stroke-linecap="butt"/>
  <line x1="350" y1="275" x2="350" y2="305" stroke="#1f2933" stroke-width="8" stroke-linecap="butt"/>
  <polyline points="350,290 432,290 432,188" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="308" y1="324" x2="369" y2="263" stroke="#7048e8" stroke-width="3" stroke-linecap="butt"/>
  <path d="M378,254 L372.5,268.5 L363.5,259.5 Z" fill="#7048e8" stroke-linejoin="round"/>
  <foreignObject x="298" y="241.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$+$</div></foreignObject>
  <foreignObject x="366" y="301.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$-$</div></foreignObject>
  <foreignObject x="222" y="331.5" width="236" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{adjustable voltage}\ U$</div></foreignObject>
  <foreignObject x="84" y="331.5" width="112" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{current}\ I$</div></foreignObject>
  <line x1="12" y1="372" x2="588" y2="372" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 6"/>
  <line x1="40" y1="720" x2="548" y2="720" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M560,720 L547,726 L547,714 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="300" y1="721" x2="300" y2="404" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M300,392 L306,405 L294,405 Z" fill="#1f2933" stroke-linejoin="round"/>
  <foreignObject x="568" y="705.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$U$</div></foreignObject>
  <foreignObject x="314" y="383.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$I$</div></foreignObject>
  <polyline points="180,720 182.5,714.5 185,709 187,703.5 189.5,698 192,692.5 194.5,687.5 197,682 199,677 201.5,672 204,667 206.5,662 209,657 211,652 213.5,647 216,642.5 218.5,637.5 221,633 223,628.5 225.5,623.5 228,619 230.5,614.5 233,610.5 235,606 237.5,601.5 240,597.5 242.5,593.5 245,589 247,585 249.5,581 252,577 254.5,573.5 257,569.5 259,565.5 261.5,562 264,558.5 266.5,554.5 269,551 271,547.5 273.5,544 276,541 278.5,537.5 281,534 283,531 285.5,528 288,524.5 290.5,521.5 293,518.5 295,515.5 297.5,513 300,510 302.5,507 305,504.5 307,502 309.5,499 312,496.5 314.5,494 317,492 319,489.5 321.5,487 324,485 326.5,482.5 329,480.5 331,478.5 333.5,476.5 336,474.5 338.5,472.5 341,470.5 343,468.5 345.5,467 348,465 350.5,463.5 353,462 355,460.5 357.5,459 360,457.5 362.5,456 365,455 367,453.5 369.5,452.5 372,451 374.5,450 377,449 379,448 381.5,447 384,446.5 386.5,445.5 389,444.5 391,444 393.5,443.5 396,443 398.5,442.5 401,442 403,441.5 405.5,441 408,440.5 410.5,440.5 413,440.5 415,440 417.5,440 420,440 422.5,440 425,440 427,440 429.5,440 432,440 434.5,440 437,440 439,440 441.5,440 444,440 446.5,440 449,440 451,440 453.5,440 456,440 458.5,440 461,440 463,440 465.5,440 468,440 470.5,440 473,440 475,440 477.5,440 480,440 482.5,440 485,440 487,440 489.5,440 492,440 494.5,440 497,440 499,440 501.5,440 504,440 506.5,440 509,440 511,440 513.5,440 516,440 518.5,440 521,440 523,440 525.5,440 528,440 530.5,440 533,440 535,440 537.5,440 540,440" fill="none" stroke="#e8590c" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="180,720 182.5,717 185,714.5 187,711.5 189.5,709 192,706.5 194.5,703.5 197,701 199,698.5 201.5,696 204,693.5 206.5,691 209,688.5 211,686 213.5,683.5 216,681 218.5,679 221,676.5 223,674 225.5,672 228,669.5 230.5,667.5 233,665 235,663 237.5,661 240,659 242.5,656.5 245,654.5 247,652.5 249.5,650.5 252,648.5 254.5,646.5 257,644.5 259,643 261.5,641 264,639 266.5,637.5 269,635.5 271,634 273.5,632 276,630.5 278.5,628.5 281,627 283,625.5 285.5,624 288,622.5 290.5,621 293,619.5 295,618 297.5,616.5 300,615 302.5,613.5 305,612.5 307,611 309.5,609.5 312,608.5 314.5,607 317,606 319,604.5 321.5,603.5 324,602.5 326.5,601.5 329,600 331,599 333.5,598 336,597 338.5,596 341,595 343,594.5 345.5,593.5 348,592.5 350.5,592 353,591 355,590 357.5,589.5 360,589 362.5,588 365,587.5 367,587 369.5,586 372,585.5 374.5,585 377,584.5 379,584 381.5,583.5 384,583 386.5,582.5 389,582.5 391,582 393.5,581.5 396,581.5 398.5,581 401,581 403,580.5 405.5,580.5 408,580.5 410.5,580 413,580 415,580 417.5,580 420,580 422.5,580 425,580 427,580 429.5,580 432,580 434.5,580 437,580 439,580 441.5,580 444,580 446.5,580 449,580 451,580 453.5,580 456,580 458.5,580 461,580 463,580 465.5,580 468,580 470.5,580 473,580 475,580 477.5,580 480,580 482.5,580 485,580 487,580 489.5,580 492,580 494.5,580 497,580 499,580 501.5,580 504,580 506.5,580 509,580 511,580 513.5,580 516,580 518.5,580 521,580 523,580 525.5,580 528,580 530.5,580 533,580 535,580 537.5,580 540,580" fill="none" stroke="#e8590c" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="180" cy="720" r="7" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <line x1="180" y1="720" x2="180" y2="732" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <foreignObject x="157.5" y="737.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$-U_\text{s}$</div></foreignObject>
  <foreignObject x="312" y="731.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="383" y="401.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{bright light}$</div></foreignObject>
  <foreignObject x="420" y="541.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{dim light}$</div></foreignObject>
  <foreignObject x="30" y="737.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$\text{retarding}$</div></foreignObject>
  <foreignObject x="402" y="737.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$\text{accelerating}$</div></foreignObject>
  <foreignObject x="40" y="625.5" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{same}\ -U_\text{s}$</div></foreignObject>
  <line x1="100" y1="658" x2="174" y2="712" stroke="#1f2933" stroke-width="1.5" stroke-linecap="butt"/>
</svg>

```pysahdy
The work function of sodium is $2.4\,\text{eV}$. The energy of a photon increases from $3.0\,\text{eV}$ to $6.0\,\text{eV}$. Does the maximum kinetic energy of the electrons double?
---
No. From $E_\text{k,max} = hf - W$ we first get $3.0\,\text{eV} - 2.4\,\text{eV} = 0.6\,\text{eV}$ and then $6.0\,\text{eV} - 2.4\,\text{eV} = 3.6\,\text{eV}$. The work function is subtracted in both cases, so the kinetic energy grows to more than five times as large.
```

### Zinc needs short-wavelength ultraviolet
The threshold frequency corresponds to the **threshold wavelength** $\lambda_0 = hc : W$: radiation of longer wavelength does not release electrons. Electrons are released from zinc only if the photon energy of the radiation exceeds the work function of zinc. With the work function $4.34\,\text{eV}$ the threshold wavelength is $$
\begin{aligned}
\lambda_0 &\approx 1240\,\text{eV}\,\text{nm} : 4.34\,\text{eV} \\
&\approx 286\,\text{nm}
\end{aligned}
$$. For example, an ordinary $365\,\text{nm}$ UV-A lamp is therefore not enough, but ultraviolet radiation of short enough wavelength, such as $254\,\text{nm}$ UV-C, can release electrons. The experiment works best with a freshly polished zinc surface, because an oxide layer and dirt on the surface weaken the effect.

UV-C radiation damages the eyes and skin even in a short exposure. At school the experiment is not done with an unshielded UV-C lamp: it is done as a teacher demonstration with shielded apparatus, or studied with a simulation and ready-made measurement data.

## Worked example
A violet laser pointer emits light with a wavelength of $405\,\text{nm}$. The light hits a sodium surface whose work function is $2.36\,\text{eV}$. What is the maximum kinetic energy of the released electrons in electronvolts?

<!-- vaihe -->

**Given and asked.** Wavelength $\lambda = 405\,\text{nm}$, work function $W = 2.36\,\text{eV}$, Planck constant $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, speed of light $c = 2.998 \cdot 10^8\,\text{m/s}$ and $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$.

The maximum kinetic energy $E_\text{k,max}$ is asked.

<!-- vaihe -->

**Principle.** One photon gives all of its energy to one electron. Energy is conserved: of the photon energy, the work function $W$ is used to release the electron, and the rest remains as kinetic energy. The photoelectric equation holds because the photon energy is enough for the release (this is checked from the result).

<!-- vaihe -->

**Formula solved.** The photoelectric equation is solved for $E_\text{k,max}$, and the photon energy is expressed using the wavelength:
```latex
E_\text{k,max} = \frac{hc}{\lambda} - W
```

<!-- vaihe -->

**Unit conversions.** The wavelength in metres, $\lambda = 405\,\text{nm} = 405 \cdot 10^{-9}\,\text{m}$, and the work function in joules by substituting $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$: $W = 2.36\,\text{eV} = 2.36 \cdot 1.602 \cdot 10^{-19}\,\text{J} = 3.781 \cdot 10^{-19}\,\text{J}$.

<!-- vaihe -->

**Substitution.**
```latex
\begin{aligned}
&E_\text{k,max} = \frac{hc}{\lambda} - W \\
&= \frac{6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2.998 \cdot 10^8\,\tfrac{\text{m}}{\text{s}}}{405 \cdot 10^{-9}\,\text{m}} \\
&\quad - 3.781 \cdot 10^{-19}\,\text{J} \\
&= 4.905 \cdot 10^{-19}\,\text{J} - 3.781 \cdot 10^{-19}\,\text{J} \\
&= 1.124 \cdot 10^{-19}\,\text{J} \\
&= \frac{1.124 \cdot 10^{-19}}{1.602 \cdot 10^{-19}}\,\text{eV} \\
&= 0.702\,\text{eV}
\end{aligned}
```

<!-- vaihe -->

**Answer.** The maximum kinetic energy of the released electrons is $0.70\,\text{eV}$. The result is given to two decimal places because it is the difference of two almost equal energies and the work function $2.36\,\text{eV}$ is given to the nearest hundredth.

<!-- vaihe -->

**Reasonableness.** The photon energy is $3.06\,\text{eV}$, which is greater than the work function $2.36\,\text{eV}$, so electrons really are released. The kinetic energy is positive and smaller than the photon energy, as it should be. An estimate with round numbers: $E \approx 1240\,\text{eV}\,\text{nm} : 405\,\text{nm} \approx 3.1\,\text{eV}$ and $3.1\,\text{eV} - 2.4\,\text{eV} = 0.7\,\text{eV}$.

## Common misconception
Many people think that brighter light gives the electrons more energy, because bright light brings more energy to the surface. Brighter light does bring more *photons*, however, not more energetic photons. One electron always receives the energy of one photon, so making light of one colour brighter increases the number of electrons released per second but not their maximum kinetic energy. This is why even bright red light does not release electrons from zinc: the energy of every red photon remains smaller than the work function.

Another mistake is to think that a photon is a small "ball" of light with a definite position and size, and that light is therefore either a wave or a collection of particles. In the photoelectric effect the transfer of the energy of light shows up in quanta, but for example the interference of light is explained by the wave model. We return to the dual nature of light in the chapter *Light and electrons as waves and particles*.

## Summary
- In the photoelectric effect, light releases electrons from the surface of a metal. The smallest energy needed for the release is the work function $W$ of the metal. Zinc needs ultraviolet radiation with a wavelength below about $286\,\text{nm}$.
- The energy of light is quantised into photons. The photon energy is $E = hf = \tfrac{hc}{\lambda}$, where $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$.
- One photon gives its energy to one electron: $hf = W + E_\text{k,max}$. Electrons are released only when $hf \geq W$, that is $f \geq f_0 = \tfrac{W}{h}$.
- For light of one colour, the intensity determines the number of electrons released per second. The frequency determines their maximum kinetic energy.
- $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$.

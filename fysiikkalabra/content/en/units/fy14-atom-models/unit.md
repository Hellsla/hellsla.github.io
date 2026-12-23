# From Rutherford's nucleus to Bohr's atom

> **Why** does glowing hydrogen give off light of only a few colours, while a hot metal glows in all of them?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a darkened laboratory. On the left a thin glass tube on a stand glows with a soft pink-violet light. Its light passes through a narrow slit and a small glass grating on the bench. On a white screen on the right the light appears not as a rainbow but as four separate thin lines on each side of a dim central image: violet, blue, turquoise and red, with red bent farthest, and darkness between them." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-atom-models-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## The gold-foil evidence {Foil}

In 1909 Hans Geiger and the 20-year-old student Ernest Marsden worked in Ernest Rutherford's laboratory in Manchester. They shot **alpha particles**, fast and heavy positive particles from a radioactive source, at very thin metal foils. Each alpha particle that hit a zinc sulfide screen made a tiny flash of light. In a darkened room they counted the flashes through a microscope, for hours at a time.

Most alpha particles went through the foil and were turned aside by only a small angle. But a few bounced back: from a platinum reflector, about one alpha particle in 8000 was turned through more than $90^\circ$. Nobody had expected this. Rutherford later said that it was "almost as incredible as if you fired a 15-inch shell at a piece of tissue paper and it came back and hit you".

<figure class="unit-photo"><img src="units/fy14/pics/rutherford.jpg" alt="Black-and-white portrait photograph of Ernest Rutherford, a man with a moustache wearing a suit." width="1185" height="1600" loading="lazy"><figcaption>Ernest Rutherford (1871–1937) discovered the atomic nucleus in 1911 from the scattering of alpha particles by gold foil. <span class="photo-credit">Photo: Bain News Service, publisher, public domain, via Wikimedia Commons</span></figcaption></figure>

In 1911 Rutherford explained the result. Almost all the mass and all the positive charge of an atom sit in a tiny **nucleus** at its centre. An alpha particle that passes far from a nucleus hardly feels it. Only the rare one that comes very close is pushed back by the strong electric repulsion. The figure shows such paths near one gold nucleus, to scale.

<svg data-fig="scatter" viewBox="0 0 600 420" role="img" aria-label="Drawing to scale of alpha particles that move from left to right past one gold nucleus, a small red dot in the middle. Each path starts at a different distance b from the line through the centre of the nucleus. Paths that start far from the line bend only a little. Paths closer to the line bend more, and the closest ones turn back towards the left. A scale bar shows 50 femtometres. The whole atom would be about 600 times wider than this drawing." style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-atom-models-scatter.webp" x="0" y="0" width="600" height="425" preserveAspectRatio="none"/>
  <foreignObject x="314" y="247.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{nucleus}$</div></foreignObject>
  <foreignObject x="18" y="246" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$b$</div></foreignObject>
  <foreignObject x="470" y="3.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$50\ \text{fm}$</div></foreignObject>
</svg>

```pysahdy
Why were most alpha particles hardly deflected, while a very few bounced straight back?
---
Most alpha particles pass far from any nucleus and feel only a weak electric force. Only the rare one that comes very close to the tiny, heavy, positive nucleus is strongly repelled.
```

## The spectrum of hydrogen {Lines}

A **gas discharge tube** contains a thin gas, and a high voltage between its ends makes the gas glow. When you look at the glow of hydrogen through a **diffraction grating** or a spectroscope, you do not see a rainbow. You see a **line spectrum**: four bright, thin lines of visible light, always at the same wavelengths.

<svg data-fig="lines" viewBox="0 0 600 250" role="img" aria-label="The visible spectrum of hydrogen gas as seen through a grating, on a wavelength scale from 380 to 720 nanometres. On a dark background there are four thin bright lines: violet at 410 nanometres, blue at 434, turquoise at 486 and red at 656 nanometres. Weaker lines below 400 nanometres are not drawn." style="max-width:100%;font-size:24px">
  <rect x="40" y="60" width="520" height="90" fill="#15191e" stroke="#1f2933" stroke-width="2"/>
  <rect x="459.5" y="60" width="6" height="90" fill="#e03131"/>
  <rect x="199.5" y="60" width="6" height="90" fill="#15aabf"/>
  <rect x="119.5" y="60" width="6" height="90" fill="#3b5bdb"/>
  <rect x="83" y="60" width="6" height="90" fill="#7048e8"/>
  <foreignObject x="440" y="21.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$656$</div></foreignObject>
  <foreignObject x="180" y="21.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$486$</div></foreignObject>
  <foreignObject x="116.5" y="21.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$434$</div></foreignObject>
  <foreignObject x="47" y="21.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$410$</div></foreignObject>
  <line x1="70.5" y1="150" x2="70.5" y2="166" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="171.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$400$</div></foreignObject>
  <line x1="147" y1="150" x2="147" y2="160" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="223.5" y1="150" x2="223.5" y2="166" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="201" y="171.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$500$</div></foreignObject>
  <line x1="300" y1="150" x2="300" y2="160" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="376.5" y1="150" x2="376.5" y2="166" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="354" y="171.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$600$</div></foreignObject>
  <line x1="453" y1="150" x2="453" y2="160" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="529.5" y1="150" x2="529.5" y2="166" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="507" y="171.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$700$</div></foreignObject>
  <foreignObject x="486" y="209.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\lambda\ (\text{nm})$</div></foreignObject>
</svg>

In 1885 the Swiss teacher Johann Balmer found a simple formula that gives these four wavelengths, but nobody could say *why* it worked. Every element has its own pattern of lines, like a fingerprint. At the Fotoni lab visit you will look at the spectra of lamps and gas tubes yourself, at the station on spectra (unit *Fotoni lab visit: modern physics experiments*).

## Key idea

Rutherford's atom has a tiny, heavy, positive nucleus. The nucleus of gold has a radius of about $7\ \text{fm}$ ($1\ \text{fm} = 10^{-15}\ \text{m}$), while the gold atom has a radius of about $144\ \text{pm} = 1.44 \cdot 10^{-10}\ \text{m}$, about $20\,000$ times more. The atom is almost empty space, and the light **electrons** move around the nucleus.

But this atom raised a new problem. An electron moving round the nucleus is always accelerating, and classical physics says that an accelerating charge sends out electromagnetic radiation. The electron should lose energy, spiral into the nucleus and send out a continuous spectrum on the way. Real atoms are stable and give sharp lines. Classical physics had failed again.

```pysahdy
According to classical physics, why should an electron orbiting a nucleus spiral into it?
---
An orbiting electron is always accelerating, and an accelerating charge radiates electromagnetic waves. It therefore loses energy and its orbit shrinks.
```

## Bohr's quantum atom {Bohr}

In 1913 the Danish physicist Niels Bohr, who had worked with Rutherford in Manchester, combined the nuclear atom with Planck's and Einstein's quanta. His model of hydrogen rests on three ideas:

1. The electron can move only in certain allowed orbits, the **stationary states**. In them it does not radiate. Each state has its own **energy level** $E_n$, numbered by $n = 1, 2, 3, \ldots$
2. The electron can **jump** from a higher level to a lower one. The atom then sends out one photon that carries away the difference in energy.
3. A photon can lift the electron to a higher level only if its energy is exactly the difference between the two levels. A photon with enough energy to free the electron completely can also be absorbed: for the lowest level of hydrogen, this takes at least $13.6\ \text{eV}$.

So a hot gas sends out only the photon energies that match jumps between its levels: a line spectrum. A *bigger* jump gives a photon of *higher* energy, so a higher frequency and a *shorter* wavelength. The four visible lines of hydrogen are the jumps that end at $n = 2$. The jumps that end at $n = 1$ are much bigger and give ultraviolet light.

<svg data-fig="levels" viewBox="0 0 600 560" role="img" aria-label="Energy-level diagram of the hydrogen atom, drawn to scale. Horizontal lines: n = 1 at minus 13.6 electronvolts at the bottom, n = 2 at minus 3.40, n = 3 at minus 1.51, n = 4 at minus 0.85, then n = 5 and n = 6 crowding just below zero, which is the energy of a free electron. Downward arrows show jumps to n = 2 from n = 3, 4, 5 and 6, coloured red, turquoise, blue and violet, with the wavelengths 656, 486, 434 and 410 nanometres. A grey arrow from n = 2 to n = 1 gives ultraviolet light of 122 nanometres." style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-atom-models-levels.webp" x="0" y="0" width="600" height="562.5" preserveAspectRatio="none"/>
  <foreignObject x="478" y="25.5" width="49" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$0\ \text{eV}$</div></foreignObject>
  <foreignObject x="65" y="25.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$n = \infty$</div></foreignObject>
  <foreignObject x="65" y="498" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$n = 1$</div></foreignObject>
  <foreignObject x="478" y="498" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$-13.6\ \text{eV}$</div></foreignObject>
  <foreignObject x="65" y="151" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$n = 2$</div></foreignObject>
  <foreignObject x="478" y="151" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$-3.40\ \text{eV}$</div></foreignObject>
  <foreignObject x="65" y="92" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$n = 3$</div></foreignObject>
  <foreignObject x="478" y="92" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$-1.51\ \text{eV}$</div></foreignObject>
  <foreignObject x="65" y="59.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$n = 4$</div></foreignObject>
  <foreignObject x="478" y="59.5" width="99" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$-0.85\ \text{eV}$</div></foreignObject>
  <foreignObject x="227.5" y="181" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#e03131">$656$</div></foreignObject>
  <foreignObject x="287.5" y="181" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#15aabf">$486$</div></foreignObject>
  <foreignObject x="347.5" y="181" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#3b5bdb">$434$</div></foreignObject>
  <foreignObject x="407.5" y="181" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8">$410$</div></foreignObject>
  <foreignObject x="303" y="213" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\lambda\ \text{in nm}$</div></foreignObject>
  <foreignObject x="176" y="324.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$122\ \text{nm (UV)}$</div></foreignObject>
</svg>

```pysahdy
A hydrogen atom makes one jump from $n = 3$ to $n = 2$ and another from $n = 4$ to $n = 2$. Which jump gives the photon with the shorter wavelength?
---
The jump from $n = 4$ to $n = 2$. Its energy difference is bigger, so the photon has a higher frequency and, by $c = f\lambda$, a shorter wavelength.
```

Bohr's model gives the hydrogen lines very accurately, but it fails for atoms with more than one electron, and its electrons in neat circular orbits are not the whole truth. In the 1920s **quantum mechanics** replaced the orbits with waves and probabilities: the topic of the next unit. The idea of energy levels survived.

## Formula: Energy levels of hydrogen

The energy levels of the hydrogen atom are
```latex
E_n = -\frac{13.6\ \text{eV}}{n^2}, \qquad n = 1, 2, 3, \ldots
```
The energy is negative, because the electron is bound: $13.6\ \text{eV}$ is needed to free it from the lowest level $n = 1$, the **ground state**. In a jump from level $n_\text{u}$ (upper) to $n_\text{l}$ (lower), energy is conserved:
```latex
hf = \frac{hc}{\lambda} = E_{n_\text{u}} - E_{n_\text{l}}
```
A useful product for these calculations is $hc = 1240\ \text{eV} \cdot \text{nm}$.

## Worked example

Rutherford's reasoning showed how close an alpha particle can come to a nucleus. An alpha particle (charge $2e$, mass $6.64 \cdot 10^{-27}\ \text{kg}$) moves straight towards a gold nucleus (charge $79e$) at a speed of $2.0 \cdot 10^{7}\ \text{m/s}$. How close does it come before it turns back? Compare the distance with the size of the gold atom.

<!-- vaihe -->

**Given:** ${m = 6.64 \cdot 10^{-27}\ \text{kg}}$, ${v = 2.0 \cdot 10^{7}\ \text{m/s}}$, ${q_1 = 2e}$, ${q_2 = 79e}$, ${e = 1.602 \cdot 10^{-19}\ \text{C}}$, ${k = 8.988 \cdot 10^{9}\ \text{N} \cdot \text{m}^2/\text{C}^2}$. Find the closest distance $d$.

<!-- vaihe -->

**Principle:** Energy is conserved. Far from the nucleus the alpha particle has only kinetic energy. At the turning point it stops for a moment, and all its kinetic energy has become electric potential energy $E_\text{p} = kq_1q_2/r$. The heavy nucleus is assumed not to move.

<!-- vaihe -->

**Formula:** Solved in symbols:
```latex
\begin{aligned}
\tfrac{1}{2}mv^2 &= \frac{kq_1q_2}{d} \\
d &= \frac{kq_1q_2}{\tfrac{1}{2}mv^2}
\end{aligned}
```

<!-- vaihe -->

**Unit conversions:** The charges in coulombs: $q_1 = 2 \cdot 1.602 \cdot 10^{-19}\ \text{C} = 3.204 \cdot 10^{-19}\ \text{C}$ and $q_2 = 79 \cdot 1.602 \cdot 10^{-19}\ \text{C} = 1.266 \cdot 10^{-17}\ \text{C}$. The answer is changed to femtometres with $1\ \text{fm} = 10^{-15}\ \text{m}$.

<!-- vaihe -->

**Substitution:**
```latex
\begin{aligned}
E_\text{k} &= \tfrac{1}{2} \cdot 6.64 \cdot 10^{-27}\ \text{kg} \\
&\quad \cdot (2.0 \cdot 10^{7}\ \text{m/s})^2 \\
&= 1.328 \cdot 10^{-12}\ \text{J} \\[6pt]
kq_1q_2 &= 8.988 \cdot 10^{9}\ \tfrac{\text{N} \cdot \text{m}^2}{\text{C}^2} \\
&\quad \cdot 3.204 \cdot 10^{-19}\ \text{C} \\
&\quad \cdot 1.266 \cdot 10^{-17}\ \text{C} \\
&= 3.645 \cdot 10^{-26}\ \text{J} \cdot \text{m} \\[6pt]
d &= \frac{3.645 \cdot 10^{-26}\ \text{J} \cdot \text{m}}{1.328 \cdot 10^{-12}\ \text{J}} \\
&= 2.74 \cdot 10^{-14}\ \text{m} = 27\ \text{fm}
\end{aligned}
```

<!-- vaihe -->

**Answer:** The alpha particle turns back at about $d \approx 2.7 \cdot 10^{-14}\ \text{m} = 27\ \text{fm}$ from the centre of the nucleus. Two significant figures, like the speed. The gold atom ($1.44 \cdot 10^{-10}\ \text{m}$) is about $5000$ times larger.

<!-- vaihe -->

**Reasonableness:** Rutherford found the same order of magnitude: the nucleus must be smaller than about $3 \cdot 10^{-14}\ \text{m}$. Today's value for the radius of the gold nucleus, about $7\ \text{fm}$, is indeed smaller than $27\ \text{fm}$, so the alpha particle never touches it: only the electric force acts. The kinetic energy is about $8.3\ \text{MeV}$ ($1.328 \cdot 10^{-12}\ \text{J}$ divided by $1.602 \cdot 10^{-19}\ \text{J/eV}$). This is within the range of alpha particles from radioactive decay, about $4\text{–}9\ \text{MeV}$.

## Common misconception

"The atom is a tiny solar system." Bohr's circular orbits look like planets around the Sun, but electrons do not have paths like planets. The model was a bridge: it got the energy levels of hydrogen right, but quantum mechanics describes the electron with a wave and probabilities, not with a track.

A second mistake is to think that the wavelength of a line comes from one level alone. A photon carries the *difference* between two levels, $hf = E_{n_\text{u}} - E_{n_\text{l}}$, so you always need two levels. A third is to think that the electric repulsion stops the alpha particles in Thomson's atom too: there the positive charge was spread out, so the force on an alpha particle was never strong enough to turn it back.

## People in this story {People}

### Ernest Marsden (1889–1970)

<!-- photo: ernest-marsden -->

Ernest Marsden was born in Lancashire, England. In 1909 he was a 20-year-old undergraduate at the University of Manchester when Rutherford asked him to check whether any alpha particles bounce back from a metal foil. With Hans Geiger he found that a few did, the observation that led to the nucleus. Later Marsden moved to New Zealand. From 1926 he led the country's new Department of Scientific and Industrial Research. His story shows how a careful student's measurement can change science.

### Niels Bohr (1885–1962)

<figure class="unit-photo"><img src="units/fy14/pics/bohr.jpg" alt="Black-and-white portrait photograph of Niels Bohr as a young man in a suit and tie." width="1138" height="1600" loading="lazy"><figcaption>Niels Bohr (1885–1962) proposed in 1913 that electrons in atoms occupy fixed energy levels. He received the Nobel Prize in Physics in 1922. <span class="photo-credit">Photo: AB Lagrelius &amp; Westphal, public domain, via Wikimedia Commons</span></figcaption></figure>

Niels Bohr was born and died in Copenhagen. After his doctorate he worked with Rutherford in Manchester in 1912, and back in Copenhagen he published his model of the atom in three papers in 1913. His institute in Copenhagen, opened in 1921, became a meeting place for the young physicists who built quantum mechanics. He received the Nobel Prize in Physics in 1922 "for his services in the investigation of the structure of atoms and of the radiation emanating from them". Bohr linked Rutherford's nucleus with Planck's quanta.

## Summary

- The Geiger–Marsden experiment (1909) showed that a few alpha particles bounce back from a thin foil. Rutherford (1911) explained this with a tiny, positive, heavy **nucleus**; the atom is mostly empty.
- Classical physics could not explain why such an atom is stable or why gases give **line spectra**.
- Bohr's model (1913): the electron has only certain **energy levels**, and a jump between two levels sends out one photon, $hf = E_{n_\text{u}} - E_{n_\text{l}}$.
- For hydrogen, $E_n = -13.6\ \text{eV}/n^2$. The visible lines are jumps to $n = 2$: $656$, $486$, $434$ and $410\ \text{nm}$.
- The nucleus is tiny and positive, so two nuclei repel each other strongly: this is the first obstacle to fusion.

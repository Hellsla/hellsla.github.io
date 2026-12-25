# The decay law and half-life

> **Why** does the activity of a hospital's technetium preparation decrease so regularly, even though nobody can predict when a single nucleus will decay?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a hospital isotope laboratory. On a wooden table is a thick-walled lead shield, inside which is a small glass vial of radioactive medicine. Above the vial floats an enlarged group of nuclei: some are orange and undecayed, some are grey rings, that is, already decayed, and a ray is just leaving two of them. Next to it is a radiation meter whose probe points at the vial and whose needle trembles. On the wall is a clock." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-9-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea

<figure class="unit-photo"><img src="pics/fy8/cloud-chamber-radon.webp" alt="Many short, thick white tracks at random places and in random directions on a black background."><figcaption>Radon decays in a cloud chamber. Each thick track is an alpha particle emitted by a single nucleus. There is no way to predict which nucleus will decay next, but in a large collection decays happen at a steady rate.</figcaption></figure>

### The decay of a single nucleus is random
A radioactive nucleus decays: in alpha and beta decay it becomes another nuclide, in gamma decay its energy state changes (chapter *The atomic nucleus and radioactive decay*). The moment of decay cannot be predicted. Of two identical nuclei, one may decay at once and the other only after years. All that can be predicted is how likely a nucleus is to decay within a given time. This probability is the same for all nuclei of the same isotope, and in practice it does not depend on the temperature, the pressure or the chemical bonds of the surroundings. Nor does it depend on the age of the nucleus: a nucleus does not grow old. A nucleus that has survived without decaying for a long time is just as likely to decay during the next second as a newly formed one.

```pysahdy
A sample initially contains $8000$ nuclei and the half-life is $T_{1/2}$. A single nucleus has survived undecayed for two half-lives. What is the probability that it decays during the next half-life? Reason from the numbers of nuclei in the sample.
---
After two half-lives the sample contains $8000 \cdot \left(\tfrac{1}{2}\right)^2 = 2000$ nuclei. During the third half-life half of them decay, that is $1000$. The probability is $\tfrac{1000}{2000} = 0.50$, the same as for a newly formed nucleus.
```

### A large group of nuclei behaves regularly
Because every nucleus has the same probability of decaying, about the same *fraction* of the remaining nuclei decays in a given time. In the figure, of the same hundred nuclei about half are left after one half-life and about a quarter after two, but the decayed nuclei are in random places. In a small group chance shows: the fraction can differ clearly from a half. An ordinary sample, however, contains for example $10^{15}$ nuclei, and then the relative deviations are so small that they cannot be noticed.

<svg data-fig="ydin" viewBox="0 0 600 330" role="img" aria-label="Three grids side by side: the same 100 radioactive nuclei at three moments. An undecayed nucleus is an orange filled circle, a decayed nucleus a grey ring. At the time t = 0 all 100 are undecayed. After one half-life 52 are undecayed and after two half-lives 28. The decayed nuclei are in random places of the grid, and neither the place nor the age of a nucleus predicts its decay." style="max-width:100%;font-size:24px">
  <image href="pics/fy8/fy8-9-ydin.webp" x="10.7" y="2.4" width="568.7" height="322.3" preserveAspectRatio="none"/>
  <foreignObject x="82.5" y="15.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = 0$</div></foreignObject>
  <foreignObject x="70" y="237.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#b84700">$N = 100$</div></foreignObject>
  <foreignObject x="253.5" y="15.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = T_{1/2}$</div></foreignObject>
  <foreignObject x="266" y="237.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#b84700">$N = 52$</div></foreignObject>
  <foreignObject x="437.5" y="15.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$t = 2T_{1/2}$</div></foreignObject>
  <foreignObject x="456" y="237.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#b84700">$N = 28$</div></foreignObject>
  <foreignObject x="113" y="285.5" width="374" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{orange: undecayed,\ grey: decayed}$</div></foreignObject>
</svg>

### Half-life
The **half-life** $T_{1/2}$ is the time in which on average half of the undecayed nuclei of a sample decay: a single nucleus decays during it with the probability $\tfrac{1}{2}$. During the next half-life half of the *remaining* nuclei decay, so after two half-lives a quarter is left, not nothing. The half-life is a property of the isotope: it does not depend on the size of the sample or on when the timing is started. The table lists some half-lives; the unit $\text{d}$ is a day and $\text{a}$ a year.

```pysahdy
A sample initially contains $8000$ undecayed nuclei and its half-life is $2\,\text{h}$. About how many undecayed nuclei remain after $6\,\text{h}$?
---
$6\,\text{h}$ is three half-lives, so the number is halved three times: $8000 \cdot \left(\tfrac{1}{2}\right)^3 = 1000$.
```

| Isotope | $T_{1/2}$ | Where |
| --- | --- | --- |
| barium-$137\text{m}$ | $2.55\,\text{min}$ | school decay experiment |
| fluorine-18 | $110\,\text{min}$ | PET scan |
| technetium-$99\text{m}$ | $6.01\,\text{h}$ | isotope imaging |
| radon-222 | $3.82\,\text{d}$ | radon in indoor air |
| iodine-131 | $8.02\,\text{d}$ | thyroid treatment |
| caesium-137 | $30.1\,\text{a}$ | Chernobyl fallout |
| carbon-14 | $5700\,\text{a}$ | radiocarbon dating |
| uranium-238 | $4.47 \cdot 10^{9}\,\text{a}$ | bedrock |

Source: literature values from the NNDC NuDat 3 database (Brookhaven National Laboratory), rounded to three significant figures. For iodine-131 the established value $8.02\,\text{d}$ is used. Different evaluations give its half-life as about $8.021$–$8.025\,\text{d}$, so rounding can also give $8.03\,\text{d}$. The calculations in this chapter use $8.02\,\text{d}$; a more precise value would change the results only in the third significant figure.

<figure class="unit-photo"><img src="pics/fy8/geiger-counter.webp" alt="An old beige radiation meter on a white table: the box has a needle display and a control knob, and a round probe on a handle is connected to it by a cable."><figcaption>A Geiger–Müller counter counts the ionising particles that hit its probe. When the counter is kept in the same place, the count rate, after the background is subtracted, is proportional to the activity of the source.</figcaption></figure>

### Activity
The **activity** $A$ of a sample is the number of decays in it per unit of time. Its unit is the becquerel: $1\,\text{Bq}$ is one decay per second, that is, $1\,\tfrac{1}{\text{s}}$. Because every nucleus is equally likely to decay, the activity is directly proportional to the number of undecayed nuclei: when half of the nuclei are left, the activity has also halved. A radiation meter does not measure the activity directly. It counts the pulses from the ionising particles and photons that hit its detector. The number of pulses is proportional to the activity, but the **background radiation** of the surroundings is always added to it.

## Formula: The decay law

In this chapter three symbols mean something different from the chapter *The atomic nucleus and radioactive decay*. There $A$ was the mass number, $N$ the neutron number and $\lambda$ the wavelength. In the decay law $A$ is the activity, $N$ the number of undecayed nuclei and $\lambda$ the decay constant. The unit tells which is meant: activity is in becquerels and the decay constant in $\tfrac{1}{\text{s}}$, a wavelength in metres.

### The half-life in the form of a law
If a sample initially contains $N_0$ undecayed nuclei, every half-life multiplies the number by $\tfrac{1}{2}$. After a time $t$ the number of undecayed nuclei is
```latex
N = N_0 \left(\frac{1}{2}\right)^{t/T_{1/2}}
```
where $N$ is the number of undecayed nuclei at the time $t$, $N_0$ their number at the time $t = 0$ and $T_{1/2}$ the half-life. The exponent $\tfrac{t}{T_{1/2}}$ tells how many half-lives have passed, and it need not be an integer. The time $t$ and the half-life must be in the same unit. The law describes the behaviour of a large group of nuclei: in a small group the real $N$ deviates from it randomly.

<svg data-fig="kuvaaja" viewBox="0 0 600 400" role="img" aria-label="Graph to scale: the number N of undecayed nuclei as a function of time. On the horizontal axis the time in half-lives from zero to five, on the vertical axis N, marked at a quarter, a half and the initial number N zero. The curve starts from the value N zero and falls ever more gently. Dashed lines show that at one half-life a half of the initial number is left, at two a quarter and at three an eighth. The curve never reaches zero." style="max-width:100%;font-size:24px">
  <line x1="178" y1="332" x2="178" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="256.5" y1="332" x2="256.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="334.5" y1="332" x2="334.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="412.5" y1="332" x2="412.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="491" y1="332" x2="491" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="300.5" x2="530" y2="300.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="268.5" x2="530" y2="268.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="205" x2="530" y2="205" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="78.5" x2="530" y2="78.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="332" x2="544" y2="332" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M556,332 L543,338 L543,326 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="333" x2="100" y2="44" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,32 L106,45 L94,45 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="178" y1="332" x2="178" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="149" y="341.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$T_{1/2}$</div></foreignObject>
  <line x1="256.5" y1="332" x2="256.5" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="221.5" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2T_{1/2}$</div></foreignObject>
  <line x1="334.5" y1="332" x2="334.5" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="299.5" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$3T_{1/2}$</div></foreignObject>
  <line x1="412.5" y1="332" x2="412.5" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="377.5" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4T_{1/2}$</div></foreignObject>
  <line x1="491" y1="332" x2="491" y2="339" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="456" y="341.5" width="70" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$5T_{1/2}$</div></foreignObject>
  <line x1="93" y1="300.5" x2="100" y2="300.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="286" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\tfrac{1}{8}N_0$</div></foreignObject>
  <line x1="93" y1="268.5" x2="100" y2="268.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="254" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\tfrac{1}{4}N_0$</div></foreignObject>
  <line x1="93" y1="205" x2="100" y2="205" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="190.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\tfrac{1}{2}N_0$</div></foreignObject>
  <line x1="93" y1="78.5" x2="100" y2="78.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="55" y="64" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$N_0$</div></foreignObject>
  <foreignObject x="70" y="337.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="562" y="317.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t$</div></foreignObject>
  <foreignObject x="90" y="1.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$N$</div></foreignObject>
  <polyline points="100,78.5 103.5,86 107,94 111,101.5 114.5,108.5 118,115.5 121.5,122.5 125,129 128.5,135 132,141.5 136,147.5 139.5,153 143,158.5 146.5,164 150,169.5 154,174.5 157.5,179.5 161,184 164.5,189 168,193.5 171.5,197.5 175,202 179,206 182.5,210 186,213.5 189.5,217.5 193,221 197,224.5 200.5,228 204,231 207.5,234 211,237 214.5,240 218,243 222,246 225.5,248.5 229,251 232.5,253.5 236,256 240,258.5 243.5,261 247,263 250.5,265 254,267.5 257.5,269.5 261,271.5 265,273 268.5,275 272,277 275.5,278.5 279,280 283,282 286.5,283.5 290,285 293.5,286.5 297,288 300.5,289 304,290.5 308,292 311.5,293 315,294.5 318.5,295.5 322,296.5 326,297.5 329.5,299 333,300 336.5,301 340,302 343.5,303 347,303.5 351,304.5 354.5,305.5 358,306 361.5,307 365,308 369,308.5 372.5,309.5 376,310 379.5,310.5 383,311.5 386.5,312 390,312.5 394,313.5 397.5,314 401,314.5 404.5,315 408,315.5 412,316 415.5,316.5 419,317 422.5,317.5 426,318 429.5,318.5 433,319 437,319 440.5,319.5 444,320 447.5,320.5 451,320.5 455,321 458.5,321.5 462,321.5 465.5,322 469,322.5 472.5,322.5 476,323 480,323.5 483.5,323.5 487,324 490.5,324 494,324.5 498,324.5 501.5,325 505,325 508.5,325 512,325.5 515.5,325.5 519,326 523,326 526.5,326 530,326.5" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="178" y1="205" x2="178" y2="332" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="205" x2="178" y2="205" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="178" cy="205" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="256.5" y1="268.5" x2="256.5" y2="332" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="268.5" x2="256.5" y2="268.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="256.5" cy="268.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <line x1="334.5" y1="300.5" x2="334.5" y2="332" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="100" y1="300.5" x2="334.5" y2="300.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="334.5" cy="300.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="100" cy="78.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="213.5" y="89" width="195" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#b84700"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$</span></div></foreignObject>
</svg>

### The decay constant and activity
The probability of a nucleus decaying per unit of time is described by the **decay constant** $\lambda$, whose unit is $\tfrac{1}{\text{s}}$. When $\lambda \Delta t$ is much smaller than $1$, a single nucleus decays in a short time $\Delta t$ with a probability that is approximately $\lambda \Delta t$. When there are $N$ nuclei, on average $\lambda N$ decays happen per unit of time, so the activity is
```kaavat
activity :: A = \lambda N
```
where $A$ is the activity ($\text{Bq}$), $\lambda$ the decay constant ($\tfrac{1}{\text{s}}$) and $N$ the number of undecayed nuclei. The decay law can also be written with the natural exponential function:
```kaavat
law of radioactive decay :: N = N_0 e^{-\lambda t}
```
The number $e \approx 2.718$ is the base of the natural logarithm ($e^x$ on a calculator); here it is not the elementary charge. Both forms are the same law: since $\tfrac{1}{2} = e^{-\ln 2}$, we have $\left(\tfrac{1}{2}\right)^{t/T_{1/2}} = e^{-\ln 2 \cdot t/T_{1/2}}$, and this is $e^{-\lambda t}$ when $\lambda = \tfrac{\ln 2}{T_{1/2}}$.

At the half-life $N = \tfrac{1}{2}N_0$, so $e^{-\lambda T_{1/2}} = \tfrac{1}{2}$, that is, $\lambda T_{1/2} = \ln 2$. The decay constant and the half-life are therefore related by the equation
```kaavat
decay constant :: \lambda = \frac{\ln 2}{T_{1/2}}
```
where $\ln 2 \approx 0.693$. For example, for technetium-$99\text{m}$ $\lambda = \tfrac{0.693}{6.01 \cdot 3600\,\text{s}} \approx 3.20 \cdot 10^{-5}\,\tfrac{1}{\text{s}}$: of a million nuclei, on average about $32$ decay per second. Because $A = \lambda N$ and $\lambda$ is constant, the activity decreases according to the same law as the number of nuclei:
```latex
A = A_0 \left(\frac{1}{2}\right)^{t/T_{1/2}}
```
where $A_0$ is the activity at the time $t = 0$. The mass of the undecayed substance decreases in the same way, because it is proportional to the number of nuclei.

If the mass of a sample is known but not the number of nuclei, $N$ is calculated through the amount of substance: $N = \tfrac{m}{M} N_\text{A}$, where $m$ is the mass of the isotope, $M$ its molar mass and $N_\text{A} = 6.022 \cdot 10^{23}\,\tfrac{1}{\text{mol}}$ the Avogadro constant. For example, $1.0\,\text{g}$ of cobalt-60 contains $\tfrac{1.0\,\text{g}}{60\,\text{g/mol}} \cdot 6.022 \cdot 10^{23}\,\tfrac{1}{\text{mol}} \approx 1.0 \cdot 10^{22}$ nuclei.

### Time from the decay law
If the fraction of nuclei that remains is known and the elapsed time is wanted, the exponent $t/T_{1/2}$ has to be brought out of the power. This is done by taking the natural logarithm $\ln$ of both sides, because $\ln(a^b) = b\ln a$. The starting point is $N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}$, which is first divided by $N_0$:
```latex
\begin{aligned}
\frac{N}{N_0} &= \left(\frac{1}{2}\right)^{t/T_{1/2}} \\
\ln\frac{N}{N_0} &= \frac{t}{T_{1/2}}\ln\frac{1}{2} = -\frac{t}{T_{1/2}}\ln 2 \\
t &= T_{1/2}\,\frac{\ln(N_0/N)}{\ln 2}
\end{aligned}
```
The same formula works for activity when $N_0/N$ is replaced by the ratio $A_0/A$, and for mass with the ratio $m_0/m$. When the time is solved with this formula, $T_{1/2}$ and $t$ are in the same unit, and the ratio $N_0/N$ must be greater than $1$.

```pysahdy
The half-life of substance B is twice the half-life of substance A. Which has the larger decay constant, and by what factor?
---
Substance A has twice the decay constant, because $\lambda = \tfrac{\ln 2}{T_{1/2}}$ is inversely proportional to the half-life.
```

```pysahdy
The activity of an iodine-131 capsule is initially $550\,\text{MBq}$, and the half-life is $8.02\,\text{d}$. How soon is the activity $100\,\text{MBq}$?
---
$t = T_{1/2}\,\tfrac{\ln(A_0/A)}{\ln 2} = 8.02\,\text{d} \cdot \tfrac{\ln 5.50}{\ln 2} \approx 8.02\,\text{d} \cdot 2.46 \approx 19.7\,\text{d}$. The time is about two and a half half-lives, which fits with a little under a fifth being left.
```

### Fitting an exponential function to measurement data
The half-life is determined by measuring the number of pulses of a sample at regular intervals. In real series of measurements the data points are usually not exactly on the curve of the model, because of the randomness of decay and the measurement uncertainty. That is why the model
```latex
y = A\,e^{-Ct} + B
```
is fitted to the points, where $y$ is the number of pulses in a measuring period, $C$ the decay constant $\lambda$ and $B$ the number of pulses of the background radiation in the same period. The coefficient $A$ of the program is the number of pulses at the time $t = 0$ without the background, not the activity. The half-life is obtained from the coefficient of the fit: $T_{1/2} = \tfrac{\ln 2}{C}$.

In Graphical Analysis Pro the fit is made as follows:

1. In the start window, choose **Manual Entry** and type the time (s) and the number of pulses into the table.
2. Open the menu of graph tools from the icon in the lower left corner of the graph and choose **Curve Fit**.
3. From the drop-down menu, choose the exponential fit whose equation is of the form $A \cdot \exp(-C \cdot x) + B$ (*Natural Exponent*), and accept it with the **Apply** button.
4. Read the coefficients $A$, $B$ and $C$ from the result box.

The data in the figure are simulated from a decay experiment with barium-$137\text{m}$. The fit gives $C = 0.004564\,\tfrac{1}{\text{s}}$, so $T_{1/2} = 0.6931 : 0.004564\,\tfrac{1}{\text{s}} \approx 152\,\text{s}$. The literature value is $2.552\,\text{min} = 153\,\text{s}$, so the difference is less than one percent. The coefficient $B \approx 4.8$ pulses in a period of $10\,\text{s}$ is the level of the background radiation, towards which the points approach.

<svg data-fig="sovitus" viewBox="0 0 600 380" role="img" aria-label="Graph to scale, simulated example data: the number of pulses of a barium-137m sample in periods of 10 seconds as a function of time, time from zero to 900 seconds, 16 data points at intervals of 60 seconds. In the first period there are 249 pulses, and the number decreases exponentially towards the level of the background radiation, about 5 pulses in 10 seconds. A fitted curve A times e to the power minus C t plus B is drawn through the points, and the level B of the background radiation is a horizontal dashed line. The points are on both sides of the curve." style="max-width:100%;font-size:24px">
  <line x1="162.5" y1="312" x2="162.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="225.5" y1="312" x2="225.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="288" y1="312" x2="288" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="350.5" y1="312" x2="350.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="413.5" y1="312" x2="413.5" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="476" y1="312" x2="476" y2="58" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="263" x2="476" y2="263" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="214.5" x2="476" y2="214.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="165.5" x2="476" y2="165.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="116.5" x2="476" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="100" y1="68" x2="476" y2="68" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="99" y1="312" x2="490" y2="312" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M502,312 L489,318 L489,306 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="100" y1="313" x2="100" y2="44" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M100,32 L106,45 L94,45 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="162.5" y1="312" x2="162.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="140" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="225.5" y1="312" x2="225.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="203" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$300$</div></foreignObject>
  <line x1="288" y1="312" x2="288" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="265.5" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$450$</div></foreignObject>
  <line x1="350.5" y1="312" x2="350.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="328" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$600$</div></foreignObject>
  <line x1="413.5" y1="312" x2="413.5" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="391" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$750$</div></foreignObject>
  <line x1="476" y1="312" x2="476" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="453.5" y="321.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$900$</div></foreignObject>
  <line x1="93" y1="263" x2="100" y2="263" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="55" y="248.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$50$</div></foreignObject>
  <line x1="93" y1="214.5" x2="100" y2="214.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="200" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="93" y1="165.5" x2="100" y2="165.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="151" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$150$</div></foreignObject>
  <line x1="93" y1="116.5" x2="100" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="102" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="93" y1="68" x2="100" y2="68" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="43" y="53.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$250$</div></foreignObject>
  <foreignObject x="70" y="317.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="508" y="297.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="90" y="1.5" width="153" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{pulses}\ /\ 10\,\text{s}$</div></foreignObject>
  <polyline points="100,307.5 476,307.5" fill="none" stroke="#6b7480" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <foreignObject x="106.5" y="275" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#6b7480">$B$</div></foreignObject>
  <polyline points="100,63.5 103,71.5 106.5,79.5 109.5,87 112.5,94.5 115.5,101.5 119,108.5 122,115.5 125,122 128,128 131.5,134 134.5,140 137.5,145.5 140.5,151 144,156 147,161.5 150,166 153.5,171 156.5,175.5 159.5,180 162.5,184.5 166,188.5 169,192.5 172,196.5 175,200 178.5,203.5 181.5,207 184.5,210.5 187.5,214 191,217 194,220 197,223 200.5,225.5 203.5,228.5 206.5,231 209.5,233.5 213,236 216,238.5 219,241 222,243 225.5,245.5 228.5,247.5 231.5,249.5 234.5,251.5 238,253 241,255 244,257 247.5,258.5 250.5,260 253.5,261.5 256.5,263.5 260,265 263,266 266,267.5 269,269 272.5,270 275.5,271.5 278.5,272.5 281.5,274 285,275 288,276 291,277 294.5,278 297.5,279 300.5,280 303.5,281 307,282 310,282.5 313,283.5 316,284.5 319.5,285 322.5,286 325.5,286.5 328.5,287.5 332,288 335,288.5 338,289 341.5,290 344.5,290.5 347.5,291 350.5,291.5 354,292 357,292.5 360,293 363,293.5 366.5,294 369.5,294.5 372.5,295 375.5,295.5 379,295.5 382,296 385,296.5 388.5,297 391.5,297 394.5,297.5 397.5,298 401,298 404,298.5 407,299 410,299 413.5,299.5 416.5,299.5 419.5,300 422.5,300 426,300.5 429,300.5 432,301 435.5,301 438.5,301.5 441.5,301.5 444.5,301.5 448,302 451,302 454,302 457,302.5 460.5,302.5 463.5,302.5 466.5,303 469.5,303 473,303 476,303.5" fill="none" stroke="#1971c2" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="100" cy="68.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="125" cy="111" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="150" cy="171.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="175" cy="195" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="200.5" cy="233" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="225.5" cy="242.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="250.5" cy="263" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="275.5" cy="274" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="300.5" cy="276" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="325.5" cy="291.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="350.5" cy="291.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="375.5" cy="289.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="401" cy="298.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="426" cy="301.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="451" cy="303" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="476" cy="302" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="217" y="97" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$y = A\,e^{-Ct} + B$</span></div></foreignObject>
</svg>

## Worked example
An iodine-131 capsule made for the treatment of thyroid cancer has an activity of $550\,\text{MBq}$ at the time of manufacture. The half-life of iodine-131 is $8.02\,\text{d}$. What is the activity of the capsule $20.0\,\text{d}$ later?

<!-- vaihe -->

**Known and asked.** The initial activity is $A_0 = 550\,\text{MBq}$, the half-life $T_{1/2} = 8.02\,\text{d}$ and the time $t = 20.0\,\text{d}$. The activity $A$ at the time $t$ is asked.

<!-- vaihe -->

**Principle.** The activity is proportional to the number of undecayed nuclei, $A = \lambda N$, so it follows the same decay law: every half-life halves it. The capsule contains an enormous number of nuclei, so random deviations from the law are insignificant.

<!-- vaihe -->

**Formula solved.** The asked activity is obtained directly from the decay law:
```latex
A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}}
```

<!-- vaihe -->

**Unit conversions.** None are needed: the time and the half-life are both in days, so their ratio is a pure number, and the activity is obtained in the same unit as $A_0$, that is, in megabecquerels.

<!-- vaihe -->

**Substitution.**
```latex
\begin{aligned}
&A = A_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} \\
&= 550\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{20.0\,\text{d} / 8.02\,\text{d}} \\
&= 550\,\text{MBq} \cdot \left(\tfrac{1}{2}\right)^{2.4938} \\
&= 550\,\text{MBq} \cdot 0.17754 \\
&\approx 97.6\,\text{MBq}
\end{aligned}
```

<!-- vaihe -->

**Result.** After $20.0\,\text{d}$ the activity of the capsule is about $97.6\,\text{MBq}$, with three significant figures like the half-life $8.02\,\text{d}$ and the time $20.0\,\text{d}$.

<!-- vaihe -->

**Reasonableness.** A little less than two and a half half-lives passed. After two half-lives the activity would be $550\,\text{MBq} : 4 \approx 138\,\text{MBq}$ and after three $550\,\text{MBq} : 8 \approx 69\,\text{MBq}$. The result $97.6\,\text{MBq}$ is between these, as it should be.

## Common misconception
Many people think that if half of the nuclei decay in one half-life, the rest decay in the next, and after two half-lives the sample is empty. Decay, however, does not proceed at a constant rate. In every half-life half of the *remaining* nuclei decay, so a quarter is left, then an eighth, and so on. The activity decreases at the same pace, because the fewer nuclei are left, the fewer decays there are.

Another mistake is to think that a nucleus that has lasted a long time is "due" and therefore more likely to decay. A nucleus has no memory: its probability of decaying during the next second is always the same, and that is why the same fraction of the remaining nuclei decays in every half-life.

## Summary
- The moment of decay of a single nucleus cannot be predicted. Every nucleus of the same isotope has the same probability of decaying per unit of time, and it does not depend on the age of the nucleus.
- The half-life $T_{1/2}$ is the time in which on average half of the undecayed nuclei decay: $N = N_0 \left(\tfrac{1}{2}\right)^{t/T_{1/2}} = N_0 e^{-\lambda t}$.
- The decay constant is $\lambda = \tfrac{\ln 2}{T_{1/2}}$, and the activity is $A = \lambda N$, with the unit $1\,\text{Bq} = 1\,\tfrac{1}{\text{s}}$. The activity decreases according to the same decay law as the number of nuclei.
- The half-life is determined by fitting the function $y = A\,e^{-Ct} + B$ to the data points: $C$ is the decay constant and $B$ the background radiation, and $T_{1/2} = \tfrac{\ln 2}{C}$.

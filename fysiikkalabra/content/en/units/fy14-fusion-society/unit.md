# Fusion in the energy system

> **Why** is it so hard to say whether fusion will ever power our homes?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a wide landscape at dusk, seen from a hill. On the left, wind turbines turn on green fields and rows of solar panels face the low sun. In the middle, a coal power station with two chimneys sends grey smoke into the sky, and beside it a nuclear power station has a large cooling tower with white steam. Transmission-line pylons carry wires across the land to a small town of houses with lit windows. On the far right, a large new building with a round top stands behind cranes: a fusion experiment that is still being built. The sky is half clear, half cloudy." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-fusion-society-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## The world's energy challenge {Energy}

People use energy for heat, transport, industry and electricity. In 2024 the world used roughly $590\ \text{EJ}$ of **primary energy** (energy in the form we find it, such as coal, oil, wind or uranium), and more than four fifths of it still came from **fossil fuels**. Burning them releases carbon dioxide, the main cause of climate change. The IPCC concluded in 2018 that, to limit warming to $1.5\ ^\circ\text{C}$, net carbon dioxide emissions must fall about $45\ \%$ below the 2010 level by 2030 and reach **net zero** around 2050. These two dates are the climate milestones of this unit.

Electricity is a growing part of the answer: electric cars, heat pumps and data centres all use it. In 2025, world electricity demand grew by $2.8\ \%$. An electricity grid must match supply and demand every second. Some sources are **dispatchable**: operators can switch them up or down when needed (gas, hydro, nuclear). Wind and solar power are **variable**: their output depends on the weather and the time of day. A system with much wind and solar also needs storage, flexible demand, strong grids or **firm** low-carbon power that runs whatever the weather.

## Results, plans and claims {Claims}

News about fusion mixes three kinds of statements. Learn to tell them apart.

- An **established result** has already happened and has been measured, usually reported by a laboratory and checked by other scientists. Example: on 5 December 2022 the National Ignition Facility (NIF) released $3.15\ \text{MJ}$ from a fuel target hit by $2.05\ \text{MJ}$ of laser light.
- An **institutional plan** is what a government, an international organisation or a public laboratory intends to do. Plans change: ITER's 2024 baseline moved deuterium–tritium operation to 2039.
- A **corporate claim** is a goal or forecast announced by a private company. Companies need investors, so their announcements are also advertising. A claim is not necessarily false, but it is not yet evidence. This holds even for a company's report of a result that nobody independent has checked.

A good reader asks who says it, whether others can check it, and *when* it was said; the tense alone can mislead. A company may write "has reached", and a public body "is expected to". Every changing fact in this unit carries its date.

```pysahdy
A company announces that it will deliver fusion electricity in 2028. Is this an established result, an institutional plan or a corporate claim?
---
It is a corporate claim. It states a goal of a private company, not a measured and checked event, so it is not yet evidence.
```

## Uncertainties: engineering, money and time {Uncertain}

No fusion device has yet delivered electricity to a grid (as of November 2026). The **engineering** questions include materials that survive years of fast neutrons, breeding enough tritium, removing intense heat, and keeping a machine running reliably for months. Scientific gain $Q$ compares fusion power with heating power only; a power plant must also pay for its magnets, lasers, pumps and conversion losses.

```pysahdy
Why does a scientific gain $Q > 1$ not mean that a fusion power plant would produce net electricity?
---
$Q$ compares the fusion power only with the heating power of the plasma. A power plant must also pay for its magnets, lasers, pumps and conversion losses.
```

The **economic** questions are just as open. In 2006 ITER's construction was estimated at $5.9$ billion euros; later estimates of construction and operation together are $18\text{–}22$ billion euros. Nobody can yet give the price of fusion electricity: published figures for future power plants are estimates, not prices. Money comes from two directions: **public funding** (ITER, national programmes such as the UK's £2.5 billion announced in June 2025) and **private investment**. In a 2026 survey of 56 fusion companies, the Fusion Industry Association counted USD 14.24 billion raised in total, USD 4.48 billion of it in the year to July 2026.

## Key idea

Fusion could add **firm, low-carbon** power to a future energy system. It would emit no carbon dioxide while running, and its fuel is plentiful. But it competes with sources that already work and are getting cheaper: wind, solar, hydro and fission. Whether fusion becomes part of the system depends on results that have not happened yet: reliable machines, enough tritium, durable materials and an affordable price. So the honest answer to the opening question is a conditional one: *fusion could help, if* these problems are solved.

Timing is a separate question. No fusion plant has yet delivered electricity, and the public prototype plan (STEP) targets 2040. A prototype in 2040 cannot deliver the cuts of 2030, and many plants would have to be built after it before fusion mattered by 2050, which takes decades. Climate plans for those years must therefore rely on sources that already work.

## Fuel: deuterium, lithium and tritium {Fuel}

A deuterium–tritium (D–T) power plant burns two isotopes of hydrogen, deuterium ${}^{2}_{1}\text{H}$ and tritium ${}^{3}_{1}\text{H}$. They fuse into a helium-4 nucleus ${}^{4}_{2}\text{He}$ and a neutron $\text{n}$, and the energies of the products are given in brackets:

$$
\begin{aligned}
{}^{2}_{1}\text{H} + {}^{3}_{1}\text{H} &\to {}^{4}_{2}\text{He}\ (3.5\ \text{MeV}) \\
&\quad + \text{n}\ (14.1\ \text{MeV})
\end{aligned}
$$

**Deuterium** is in all water: about one hydrogen atom in 6420 in sea water is deuterium, about $0.035\ \text{g}$ in every litre. The energy per kilogram is enormous. In its last experiments in 2023, JET released $69.26\ \text{MJ}$ of heat in one pulse from only $0.21\ \text{mg}$ of fuel, about as much energy as $1.5\ \text{kg}$ of petrol gives when it burns.

**Tritium** is the problem. It is radioactive, with a **half-life** of $12.3$ years (it decays to helium-3 by beta decay), so almost none exists in nature. The world's civilian stock was only about $25\ \text{kg}$ in 2024, mostly from Canadian fission reactors. A power plant must therefore **breed** its own tritium. A **breeding blanket** that contains lithium surrounds the plasma: a fusion neutron and a lithium-6 nucleus give a new tritium nucleus and helium:

$$
{}^{6}_{3}\text{Li} + \text{n} \to {}^{3}_{1}\text{H} + {}^{4}_{2}\text{He}
$$

The blanket must make slightly more than one new tritium nucleus for every one burned; this has not yet been shown at power-plant scale, and ITER will test small **test blanket modules**.

<svg data-fig="cycle" viewBox="0 0 600 470" role="img" aria-label="Diagram of the fuel cycle of a deuterium–tritium fusion power plant. In the centre, a plasma ring where a deuterium nucleus and a tritium nucleus fuse into a helium-4 nucleus and a neutron. Deuterium comes in from water on the left (blue arrow). The neutron (teal arrow) flies out of the plasma into the surrounding green blanket that contains lithium-6. There the neutron and lithium-6 make a new tritium nucleus and a helium-4 nucleus, as the equation under the blanket says. A red arrow carries the new tritium back to the plasma. Heat from the blanket goes out to the right." style="max-width:100%;font-size:28px">
  <ellipse cx="320" cy="190" rx="200" ry="150" fill="#b2f2bb" stroke="#2b8a3e" stroke-width="3"/>
  <ellipse cx="320" cy="190" rx="140" ry="82" fill="#e5dbff" stroke="#7048e8" stroke-width="3"/>
  <foreignObject x="272.5" y="123" width="95" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#7048e8">$\text{plasma}$</div></foreignObject>
  <foreignObject x="243" y="175" width="154" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\text{D} + \text{T} \to {}^{4}_{2}\text{He} + \text{n}$</div></foreignObject>
  <foreignObject x="265" y="43" width="110" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#2b8a3e">$\text{blanket}$</div></foreignObject>
  <line x1="388" y1="230" x2="430.5" y2="269" stroke="#0b7285" stroke-width="3" stroke-linecap="butt"/>
  <path d="M440,278 L425.5,273 L434,264 Z" fill="#0b7285" stroke-linejoin="round"/>
  <foreignObject x="452" y="223" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:28px;color:#0b7285">$\text{n}$</div></foreignObject>
  <path d="M226,300 C176,286 176,250 200,234" fill="none" stroke="#c92a2a" stroke-width="3" stroke-linejoin="round"/>
  <line x1="194" y1="240" x2="196" y2="238.5" stroke="#c92a2a" stroke-width="3" stroke-linecap="butt"/>
  <path d="M206,230 L199.5,244 L191,234 Z" fill="#c92a2a" stroke-linejoin="round"/>
  <foreignObject x="153" y="295" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px;color:#c92a2a">$\text{T}$</div></foreignObject>
  <rect x="4" y="86" width="92" height="44" rx="4" fill="#d0e6fb" stroke="#1971c2" stroke-width="2"/>
  <foreignObject x="9.5" y="91" width="81" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px">$\text{water}$</div></foreignObject>
  <line x1="96" y1="118" x2="174.5" y2="163.5" stroke="#1971c2" stroke-width="3" stroke-linecap="butt"/>
  <path d="M186,170 L170.5,168.5 L177,157.5 Z" fill="#1971c2" stroke-linejoin="round"/>
  <foreignObject x="88.5" y="143" width="23" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#1971c2">$\text{D}$</div></foreignObject>
  <path d="M520,199 L576,199 L576,207 L594,190 L576,173 L576,181 L520,181 Z" fill="#ffc078" stroke-linejoin="round"/>
  <foreignObject x="522" y="133" width="66" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:28px;color:#e8590c">$\text{heat}$</div></foreignObject>
  <foreignObject x="201.5" y="383" width="197" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#2b8a3e">$\text{in the blanket:}$</div></foreignObject>
  <foreignObject x="201.5" y="423" width="197" height="34" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:28px;color:#2b8a3e">$\text{n} + {}^{6}_{3}\text{Li} \to \text{T} + {}^{4}_{2}\text{He}$</div></foreignObject>
</svg>

## Fusion and fission compared {Compare}

| Property | Fission | Fusion (D–T) |
| --- | --- | --- |
| reaction | heavy nuclei split | light nuclei join |
| fuel | uranium | deuterium, lithium |
| in electricity (2025) | $8.9\ \%$ | none yet |
| chain reaction | yes, controlled | no |
| main waste | spent fuel, long-lived | activated structure |

In a fission reactor, a **chain reaction** of neutrons keeps going and must be controlled. A fusion plasma holds only a few grams of fuel at a time, and any disturbance cools it within seconds, so it cannot run away. The product of the reaction, helium, is not radioactive.

```pysahdy
Why can a fusion plasma not run away like a fission chain reaction?
---
The plasma holds only a few grams of fuel, and any disturbance cools it within seconds. The reaction simply stops instead of growing.
```

Fusion still has real hazards. Tritium can escape into the environment, so it must be contained. The $14.1\ \text{MeV}$ neutrons make the steel and other materials of the machine radioactive. This **neutron activation** gives large volumes of low- and intermediate-level waste, but no long-lived high-level waste from the fuel. Most of the activity fades within about 100 years. Strong magnets, very cold helium and great heat are further, industrial hazards.

## Worked example

How much energy is released by the fusion of one kilogram of D–T fuel? Compare it with petrol, which gives $46.4\ \text{MJ}$ per kilogram when it burns.

<!-- vaihe -->

**Given:** One D–T reaction releases ${E_1 = 17.6\ \text{MeV}}$. The atomic masses of deuterium and tritium are about ${m_\text{D} = 2.014\ \text{u}}$ and ${m_\text{T} = 3.016\ \text{u}}$, with ${1\ \text{u} = 1.661 \cdot 10^{-27}\ \text{kg}}$ and ${1\ \text{MeV} = 1.602 \cdot 10^{-13}\ \text{J}}$. Petrol: ${e_\text{petrol} = 46.4\ \text{MJ/kg}}$. We want the energy per kilogram $e_\text{DT}$ and the ratio $e_\text{DT} : e_\text{petrol}$.

<!-- vaihe -->

**Principle:** Each reaction uses one deuterium and one tritium nucleus, so the fuel mass of one reaction is ${m_1 = m_\text{D} + m_\text{T}}$. The energy per kilogram is the energy of one reaction divided by the fuel mass of one reaction. Atomic masses include one electron each; their share is about $0.02\ \%$ of the fuel mass, so it does not change the result at three significant figures.

<!-- vaihe -->

**Formula:** Solved in symbols:
```latex
\begin{aligned}
e_\text{DT} &= \frac{E_1}{m_\text{D} + m_\text{T}} \\[6pt]
\text{ratio} &= \frac{e_\text{DT}}{e_\text{petrol}}
\end{aligned}
```

<!-- vaihe -->

**Unit conversions:** The energy of one reaction in joules: ${E_1 = 17.6 \cdot 1.602 \cdot 10^{-13}\ \text{J}}$ ${= 2.820 \cdot 10^{-12}\ \text{J}}$. The fuel mass in kilograms: ${m_1 = 5.030\ \text{u}}$ ${= 5.030 \cdot 1.661 \cdot 10^{-27}\ \text{kg}}$ ${= 8.355 \cdot 10^{-27}\ \text{kg}}$. Petrol: ${46.4\ \text{MJ/kg} = 4.64 \cdot 10^{7}\ \text{J/kg}}$.

<!-- vaihe -->

**Substitution:** Energy per kilogram, then the ratio (from unrounded values):
```latex
\begin{aligned}
e_\text{DT} &= \frac{2.820 \cdot 10^{-12}\ \text{J}}{8.355 \cdot 10^{-27}\ \text{kg}} \\
&= 3.3747 \cdot 10^{14}\ \text{J/kg} \\[6pt]
\text{ratio} &= \frac{3.3747 \cdot 10^{14}\ \text{J/kg}}{4.64 \cdot 10^{7}\ \text{J/kg}} \\
&= 7.27 \cdot 10^{6}
\end{aligned}
```

<!-- vaihe -->

**Answer:** One kilogram of D–T fuel releases about ${3.37 \cdot 10^{14}\ \text{J}}$, about seven million times as much as one kilogram of petrol. Three significant figures fit, because the reaction energy $17.6\ \text{MeV}$ has three.

<!-- vaihe -->

**Reasonableness:** JET's record pulse released $69.26\ \text{MJ}$ from $0.21\ \text{mg}$ of fuel, which is ${69.26 \cdot 10^{6}\ \text{J} : 0.21 \cdot 10^{-6}\ \text{kg}}$ ${\approx 3.3 \cdot 10^{14}\ \text{J/kg}}$, the same as our result. A chemical reaction releases a few electronvolts for each atom that takes part, a nuclear reaction millions of electronvolts, so a ratio of millions is expected. (ITER's website says "nearly four million times" compared with coal, oil or gas; such comparisons depend on the fuel chosen and on what mass is counted, but every version gives millions.)

## Common misconception

"Fusion is clean, so it makes no radioactive waste." This is false. The fuel's product, helium, is harmless, but tritium is radioactive and the neutrons activate the machine itself. The waste is short-lived compared with spent fission fuel, not absent.

A second mistake is to read a plan or a company's goal as a result. "Will deliver electricity in 2028" is a claim about the future. Only a measured, checked event is an established result.

## Summary

- The world still gets more than four fifths of its primary energy from fossil fuels; climate targets need net zero emissions around 2050.
- A grid needs both variable sources (wind, solar) and dispatchable or firm power; fusion could become a firm, low-carbon source.
- D–T fuel releases about $3.4 \cdot 10^{14}\ \text{J}$ per kilogram, millions of times more than chemical fuels. Deuterium is plentiful; tritium (half-life $12.3$ years) must be bred from lithium in a blanket.
- Fusion cannot run away like a fission chain reaction, and it makes no long-lived high-level waste from its fuel, but tritium and neutron activation are real hazards.
- No fusion device has yet delivered electricity (November 2026). Separate established results, institutional plans and corporate claims, and look at the date.

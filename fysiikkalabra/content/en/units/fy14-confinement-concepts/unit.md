# Pinches, lasers and other paths to fusion

> **Why** have fusion researchers built so many different kinds of machines instead of agreeing on one?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: a road on warm paper splits into three paths. The left path leads to a large metal sphere into which many thin green laser beams converge on a tiny bright point in its centre. The middle path leads to a compact, almost round machine shaped like a cored apple, with a pink glow inside. The right path leads to a long straight glass tube wrapped in copper-coloured ring coils. Small signposts stand at the fork, without any words." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-confinement-concepts-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Pinches: squeezing plasma with its own current {Pinches}

The earliest fusion machines of the 1950s were **pinches**. In a **Z-pinch** a large current flows *along* a column of plasma. The circular magnetic field of this current pushes the current-carrying plasma inward: parallel currents attract, so all the small currents in the column pull together. The column is squeezed, or *pinched*, and heats up.

<svg data-fig="pinch" viewBox="0 0 600 400" role="img" aria-label="Two diagrams, one above the other. Top, Z-pinch: a horizontal column of plasma carries a violet current I to the right. Above the column its magnetic field points out of the page (green dotted circles), below it into the page (green crossed circles): the field circles the column. Red force arrows on the top and bottom surfaces point inward, squeezing the column. Bottom, theta-pinch: a coil wound around a tube carries a current around it; inside, a green magnetic field arrow points along the axis, and red arrows squeeze the plasma inward from all sides." style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-confinement-concepts-pinch.webp" x="0" y="1.2" width="600" height="406.2" preserveAspectRatio="none"/>
  <foreignObject x="14" y="7.5" width="95" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{Z-pinch}$</div></foreignObject>
  <foreignObject x="290" y="99.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#7048e8"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$I$</span></div></foreignObject>
  <foreignObject x="472" y="43.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#2b8a3e">$\overline{B}$</div></foreignObject>
  <foreignObject x="423" y="25.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#c92a2a">$\overline{F}$</div></foreignObject>
  <foreignObject x="14" y="207.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{theta-pinch}$</div></foreignObject>
  <foreignObject x="244" y="213.5" width="186" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#7048e8">$I\ \text{around the tube}$</div></foreignObject>
  <foreignObject x="430" y="297.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#2b8a3e"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\overline{B}$</span></div></foreignObject>
</svg>

In a **theta-pinch** a coil around the tube carries a fast-rising current. Its magnetic field runs *along* the tube and squeezes the plasma from all sides.

Pinches compress plasma well but hold it badly. A Z-pinch column is unstable: it wriggles into **kinks** and pinches off into **sausages**. In 1958 the British machine ZETA reported neutrons, but they came from these instabilities, not from thermonuclear fusion. The theta-pinch Scylla I at Los Alamos made real thermonuclear fusion in 1958, but its plasma escaped through the open ends of the tube.

```pysahdy
Why does a Z-pinch compress plasma but hold it badly?
---
The plasma column is unstable: it wriggles into kinks and pinches off into sausages, so the plasma escapes before it can be held long enough.
```

## Inertial confinement: a very fast squeeze {Inertial}

**Inertial confinement fusion** uses no magnetic field at all. A tiny capsule of frozen deuterium and tritium is squeezed so fast that it fuses before it can fly apart: only its own **inertia** holds it together, for less than a billionth of a second.

<svg data-fig="icf" viewBox="0 0 600 300" role="img" aria-label="Four panels in a row. One: laser beams, green, enter a small gold cylinder, the hohlraum, through its two ends; a tiny fuel capsule sits in its centre. Two: the hot inner wall of the cylinder gives off X-rays, drawn as straight orange lines between the wall and the capsule. Three: the outer layer of the capsule boils away outward and pushes the rest inward: red arrows point to the centre. Four: the compressed fuel in the centre ignites, a bright spot, before it can fly apart." style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-confinement-concepts-icf.webp" x="31.1" y="8.1" width="553" height="284.6" preserveAspectRatio="none"/>
  <foreignObject x="21" y="11.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{1. lasers}$</div></foreignObject>
  <foreignObject x="171" y="11.5" width="108" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{2. X-rays}$</div></foreignObject>
  <foreignObject x="302.5" y="11.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{3. implosion}$</div></foreignObject>
  <foreignObject x="458.5" y="11.5" width="133" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{4. ignition}$</div></foreignObject>
  <foreignObject x="152.5" y="259.5" width="295" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px;color:#6b7480">$\text{a few billionths of a second}$</div></foreignObject>
</svg>

At the **National Ignition Facility (NIF)** in California, 192 laser beams shine into a centimetre-sized gold cylinder, the **hohlraum**. Its hot walls fill it with X-rays, which boil off the outer layer of a peppercorn-sized capsule. Like a rocket, this drives the rest of the capsule inward.

<figure class="unit-photo"><img src="units/fy14/pics/nif.jpg" alt="Colour photograph looking into the spherical target chamber of the National Ignition Facility: a blue-lit inner wall of panels and ports, with a pointed instrument reaching towards the centre." width="1600" height="1065" loading="lazy"><figcaption>Inside the target chamber of the National Ignition Facility in California. In December 2022 its 192 lasers reached a target gain above one for the first time. <span class="photo-credit">Photo: Lawrence Livermore National Security, CC BY-SA 3.0, via Wikimedia Commons</span></figcaption></figure>

On **5 December 2022** NIF's lasers delivered $2.05\ \text{MJ}$ to a target, and the target released $3.15\ \text{MJ}$ of fusion energy. For the first time, a fusion experiment released more energy than the laser energy delivered to its target: the **target gain** was about $1.5$. By mid-2026 NIF had reached ignition (here: more fusion energy than the laser energy on the target) eleven times in all, with target gains up to about $4$.

<svg data-fig="energy" viewBox="0 0 600 270" role="img" aria-label="Horizontal bar chart to scale, in megajoules, for NIF&#x27;s shot of 5 December 2022. Electricity drawn from the grid to fire the lasers: about 300 MJ, a bar across almost the whole width. Laser energy delivered to the target: 2.05 MJ, a sliver less than one percent as long. Fusion energy released: 3.15 MJ, a slightly longer sliver. The target gain is 3.15 MJ divided by 2.05 MJ, about 1.5." style="max-width:100%;font-size:24px">
  <line x1="220" y1="30" x2="220" y2="196" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="210" y="199.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$0$</div></foreignObject>
  <line x1="333.5" y1="30" x2="333.5" y2="196" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="311" y="199.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$100$</div></foreignObject>
  <line x1="446.5" y1="30" x2="446.5" y2="196" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="424" y="199.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$200$</div></foreignObject>
  <line x1="560" y1="30" x2="560" y2="196" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <foreignObject x="537.5" y="199.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$300$</div></foreignObject>
  <foreignObject x="506" y="229.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$E\ (\text{MJ})$</div></foreignObject>
  <foreignObject x="65" y="39.5" width="145" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{electricity}$</div></foreignObject>
  <rect x="220" y="38" width="340" height="32" rx="2" fill="#6c757d"/>
  <foreignObject x="463" y="39.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#ffffff">$\approx 300\ \text{MJ}$</div></foreignObject>
  <foreignObject x="40" y="95.5" width="170" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{laser on target}$</div></foreignObject>
  <rect x="220" y="94" width="2.32" height="32" fill="#2f9e44"/>
  <foreignObject x="232.5" y="95.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$2.05\ \text{MJ}$</span></div></foreignObject>
  <foreignObject x="52" y="151.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$\text{fusion energy}$</div></foreignObject>
  <rect x="220" y="150" width="3.57" height="32" fill="#e8590c"/>
  <foreignObject x="233.5" y="151.5" width="87" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$3.15\ \text{MJ}$</span></div></foreignObject>
</svg>

What it does *not* mean: making the $2.05\ \text{MJ}$ laser pulse took about $300\ \text{MJ}$ of electricity, about a hundred times the fusion energy. In 2014 NIF fired about one shot every two days, and most of its shots are not ignition attempts, while a power plant would need several shots every second, each with a cheap target. It is a scientific milestone, not a power plant.

```pysahdy
NIF's target gain was above one in 2022. Does this mean that the facility made more energy than it used?
---
No. The gain compares the fusion energy only with the laser energy delivered to the target. The lasers drew about $300\,\text{MJ}$ of electricity, far more than the $3.15\,\text{MJ}$ of fusion energy.
```

## Spherical tokamaks and stronger magnets {Compact}

A tokamak is a ring of plasma, and its **aspect ratio** is the major radius $R$ divided by the minor radius $a$. ITER has $R : a = 6.2\ \text{m} : 2.0\ \text{m} \approx 3$. A **spherical tokamak** has an aspect ratio below 2, which makes it look like a cored apple rather than a doughnut.

<svg data-fig="aspect" viewBox="0 0 600 300" role="img" aria-label="Two cross-sections side by side, each showing the central column on the left and the D-shaped plasma on the right. Left, conventional tokamak: the plasma&#x27;s centre is far from the machine&#x27;s axis, major radius R about three times the minor radius a, so the ring is like a doughnut. Right, spherical tokamak: the plasma&#x27;s centre is close to the axis, R less than twice a, so the ring is like a cored apple, with a narrow central column." style="max-width:100%;font-size:24px">
  <image href="pics/fy14/fy14-confinement-concepts-aspect.webp" x="0" y="0" width="600" height="300" preserveAspectRatio="none"/>
  <foreignObject x="105" y="269.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R$</div></foreignObject>
  <foreignObject x="203" y="113.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$a$</div></foreignObject>
  <foreignObject x="59" y="7.5" width="158" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{conventional}$</div></foreignObject>
  <foreignObject x="410" y="269.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$R$</div></foreignObject>
  <foreignObject x="489" y="113.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$a$</div></foreignObject>
  <foreignObject x="389" y="7.5" width="120" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{spherical}$</div></foreignObject>
</svg>

In 1991 the small START machine at Culham, England, showed that this shape can hold a high plasma pressure for a given magnetic field; its successor MAST Upgrade started in 2020. The weak point is the narrow central column, with little room for coils and for shielding against neutrons. The UK's STEP programme *plans* a prototype spherical tokamak power plant by 2040.

**High-temperature superconductors** (HTS) stay superconducting at about $20\ \text{K}$ in very strong fields; ITER's magnets use older superconductors at about $4\ \text{K}$. On 5 September 2021, a large HTS magnet built by MIT and the company Commonwealth Fusion Systems reached $20\ \text{T}$. A stronger field can hold the plasma in a much smaller machine.

## Private concepts: read the claims carefully {Private}

Many private companies now work on fusion. Some examples, with what they **claim**:

- **Commonwealth Fusion Systems** (USA) is building SPARC, a compact HTS tokamak, and plans its first plasma around 2027, hoping for a gain above one.
- **Helion** (USA) compresses rings of plasma in short pulses. In 2023 it agreed to sell electricity to Microsoft from 2028; in 2026 it was reported that full power would not come before 2029 or 2030.
- **General Fusion** (Canada) wants to compress plasma inside a liquid-metal wall driven by pistons; in 2025 it cut a quarter of its staff because of a funding gap; its shares are now traded on the Nasdaq stock exchange.

These dates are the companies' own targets, and many earlier targets in fusion have slipped. As of November 2026, no fusion device, public or private, has produced net electricity.

## Key idea

Every path to fusion trades one difficulty for another. Pinches compress plasma easily but are unstable. Lasers reach ignition but need far more efficient drivers and many cheap targets every second. Compact tokamaks with strong magnets save size but face heat, neutrons and stresses in a smaller space. That is why many concepts are still tried.

## Worked example

Use the NIF shot of 5 December 2022: laser energy on target $2.05\ \text{MJ}$, fusion energy $3.15\ \text{MJ}$, and about $300\ \text{MJ}$ of electricity drawn to fire the lasers. Calculate the target gain $G$ and the ratio of the fusion energy to the electricity drawn.

<!-- vaihe -->

**Given:** $E_\text{laser} = 2.05\ \text{MJ}$, $E_\text{fusion} = 3.15\ \text{MJ}$, $E_\text{el} \approx 300\ \text{MJ}$. Asked: the target gain $G$ and the ratio $E_\text{fusion} : E_\text{el}$.

<!-- vaihe -->

**Principle:** A gain compares the energy out with an energy in. The target gain uses the laser energy that reaches the target; the whole facility's balance uses the electricity that the lasers take from the grid.

<!-- vaihe -->

**Formula:**
```latex
\begin{aligned}
G &= \frac{E_\text{fusion}}{E_\text{laser}} \\[6pt]
\text{ratio} &= \frac{E_\text{fusion}}{E_\text{el}}
\end{aligned}
```

<!-- vaihe -->

**Unit conversions:** None: all energies are in megajoules, and the units cancel in each ratio.

<!-- vaihe -->

**Substitution:**
```latex
\begin{aligned}
G &= \frac{3.15\ \text{MJ}}{2.05\ \text{MJ}} = 1.54 \\[6pt]
\text{ratio} &= \frac{3.15\ \text{MJ}}{300\ \text{MJ}} = 0.0105
\end{aligned}
```

<!-- vaihe -->

**Answer:** The target gain was $G \approx 1.5$, but the fusion energy was only about $1\ \%$ of the electricity drawn. The gain has two significant figures; the electricity is known only roughly ("about $300\ \text{MJ}$"), so the second result is given as about one per cent.

<!-- vaihe -->

**Reasonableness:** $G > 1$ agrees with the claim that the target gave out more than it received. A ratio far below one agrees with the lasers' low efficiency: only about $2.05\ \text{MJ} : 300\ \text{MJ} \approx 0.7\ \%$ of the electricity reaches the target as laser light.

## Common misconception

"Ignition at NIF means that laser fusion power is ready." In LLNL's working definition, ignition means more fusion energy than the laser energy delivered to the target, $G > 1$; physically, it means that the fusion alpha particles heat the fuel faster than it loses heat. A power plant must also cover the electricity of the whole plant, turn heat into electricity (losing more than half), fire many times a second and breed its own tritium. The same caution holds for a magnetic machine's gain $Q$: plasma gain is not electricity.

## Summary

- **Z-pinch:** current along the plasma, circular field, inward squeeze; **theta-pinch:** current around the tube, field along it. Both compress plasma but suffer from instabilities or end losses; ZETA's 1958 neutrons were not thermonuclear.
- **Inertial confinement** squeezes a tiny capsule so fast that inertia holds it. NIF reached a target gain above one on 5 December 2022 ($3.15\ \text{MJ}$ from $2.05\ \text{MJ}$) and $4.13$ in April 2025, but the facility draws far more electricity than the fusion energy.
- **Spherical tokamaks** have a low aspect ratio and hold high pressure for a given field, but their central column is crowded. **HTS magnets** give stronger fields and smaller machines.
- Private concepts carry **claims and plans**, not results; as of November 2026 no fusion device has produced net electricity.

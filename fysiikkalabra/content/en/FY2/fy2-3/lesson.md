# Power: $P = \Delta E/\Delta t$

> **Why** can you not work out an electricity bill from the power of a device alone?

<svg data-fig="hero" viewBox="0 0 1200 600" role="img" aria-label="Illustration: in a kitchen, a steaming kettle on the left with a clock beside it showing a short time, and a small table lamp on the right with a clock beside it showing a long time. In the middle on the wall is an electricity meter, with wires running from it to the appliances." class="fig-hero" style="max-width:100%;font-size:24px">
  <image href="pics/fy2/fy2-3-hero.webp" x="0" y="0" width="1200" height="600" preserveAspectRatio="none"/>
</svg>

## Key idea
When a device transforms energy, two things matter: how much energy is transformed and how fast. A kettle transforms electrical energy into heat very quickly, so the water heats up in minutes. A small lamp transforms electrical energy into light and heat slowly.

How fast energy is transformed or transferred is called **power**. Power is energy per unit of time: if a device transforms $2000\,\text{J}$ every second, its power is $2000\,\text{J/s} = 2000\,\text{W}$.

<svg data-fig="bars" viewBox="0 0 600 330" role="img" aria-label="Graph to scale: horizontal bars show how much energy a device transforms in one second. A kettle with a power of 2000 W transforms 2000 J, a toaster of 1000 W transforms 1000 J and a television of 80 W only 80 J. The length of a bar is directly proportional to the power." style="max-width:100%;font-size:24px">
  <foreignObject x="121.5" y="11.5" width="357" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$\text{energy transformed in one second}$</div></foreignObject>
  <foreignObject x="30" y="75.5" width="199" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{kettle},\ P = 2000\,\text{W}$</div></foreignObject>
  <rect x="30" y="108" width="400" height="32" rx="3" fill="#ffc078" stroke="#e8590c" stroke-width="1.5"/>
  <foreignObject x="442" y="109.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$2000\,\text{J}$</div></foreignObject>
  <foreignObject x="30" y="159.5" width="211" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{toaster},\ P = 1000\,\text{W}$</div></foreignObject>
  <rect x="30" y="192" width="200" height="32" rx="3" fill="#ffc078" stroke="#e8590c" stroke-width="1.5"/>
  <foreignObject x="242" y="193.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$1000\,\text{J}$</div></foreignObject>
  <foreignObject x="30" y="243.5" width="224" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$\text{television},\ P = 80\,\text{W}$</div></foreignObject>
  <rect x="30" y="276" width="16" height="32" rx="3" fill="#ffc078" stroke="#e8590c" stroke-width="1.5"/>
  <foreignObject x="58" y="277.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$80\,\text{J}$</div></foreignObject>
  <line x1="30" y1="306" x2="570" y2="306" stroke="#c9c2b2" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
</svg>

Power does not tell you how much energy a device uses in total. For that you need power together with time: a low power for a long time can transform the same energy as a high power for a short moment. This is why an electricity bill depends on both the power of the device and how long it is used.

```pysahdy
Device A runs for $1\,\text{h}$ at $100\,\text{W}$ and device B for $1\,\text{min}$ at $2000\,\text{W}$. Which one transforms more energy?
---
Device A. Its energy is $100\,\text{W} \cdot 3600\,\text{s} = 360\,\text{kJ}$, while device B transforms only $2000\,\text{W} \cdot 60\,\text{s} = 120\,\text{kJ}$.
```

<figure class="unit-photo"><img src="pics/fy2/offshore-wind-sunset.webp" alt="Several wind turbines at sea on the horizon against an orange sunset sky."><figcaption>Offshore wind turbines at sunset. A turbine's power tells how fast it produces electrical energy. The energy produced in a day also depends on how long and how strongly the wind blows.</figcaption></figure>

## Formula: Power
Power is the quotient of the energy transformed or transferred and the time it takes:
```kaavat
power :: P = \frac{\Delta E}{\Delta t}
```
where $P$ is power (W), $\Delta E$ is the amount of energy transferred or transformed during the time interval considered (J), and $\Delta t$ is the length of that interval (s). In words: power is energy divided by time. If energy is transformed unevenly, the formula gives the average power over the time interval $\Delta t$. When a device runs steadily from the moment it is switched on, $\Delta E$ is the whole transformed energy $E$ and $\Delta t$ is the whole time $t$, so $P = E : t$. Energy and time can be solved from the formula:
```latex
\begin{aligned}
E &= P\,t \\
t &= \frac{E}{P}
\end{aligned}
```
The unit of power is the watt: $1\,\text{W} = 1\,\text{J/s}$. Prefixes work as with other quantities (chapter *Quantities, units and the SI system*): $1\,\text{kW} = 1000\,\text{W}$ and $1\,\text{MW} = 10^{6}\,\text{W}$. The power of power plants is measured in megawatts: the electrical power of the Olkiluoto 3 nuclear power unit is about $1600\,\text{MW}$ (TVO), as much as about $800\,000$ kettles.

```pysahdy
A lamp transforms $60\,\text{J}$ of energy in five seconds. What is the power of the lamp?
---
Power is energy divided by time: $P = 60\,\text{J} : 5\,\text{s} = 12\,\text{W}$.
```

If a device transforms energy steadily, energy as a function of time is a straight line starting from the origin. The slope of the line is the power: the greater the power, the more steeply the energy grows. In the figure, on the kettle's line the energy grows by $40\,\text{kJ}$ in a time interval of $20\,\text{s}$. Substituting $1\,\text{kJ} = 1000\,\text{J}$: $40\,\text{kJ} = 40 \cdot 1000\,\text{J} = 40\,000\,\text{J}$, so $P = 40\,000\,\text{J} : 20\,\text{s} = 2000\,\text{W}$.

<svg data-fig="graph" viewBox="0 0 600 340" role="img" aria-label="Graph: energy as a function of time for three devices that transform energy steadily. The 2000 W line of the kettle rises most steeply, the 1000 W line of the toaster rises half as steeply and the 80 W line of the television is almost horizontal. The slope of a line is the power: on the kettle&#x27;s line 40 kJ is used in 20 seconds. The scales are evenly spaced and the graph is to scale." style="max-width:100%;font-size:24px">
  <line x1="212.5" y1="290" x2="212.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="341.5" y1="290" x2="341.5" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="470" y1="290" x2="470" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="216.5" x2="470" y2="216.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="143.5" x2="470" y2="143.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="84" y1="70" x2="470" y2="70" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="83" y1="290" x2="484" y2="290" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M496,290 L483,296 L483,284 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="84" y1="291" x2="84" y2="56" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M84,44 L90,57 L78,57 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="212.5" y1="290" x2="212.5" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="196" y="299.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$20$</div></foreignObject>
  <line x1="341.5" y1="290" x2="341.5" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="325" y="299.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="470" y1="290" x2="470" y2="297" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="453.5" y="299.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$60$</div></foreignObject>
  <line x1="77" y1="216.5" x2="84" y2="216.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="202" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$40$</div></foreignObject>
  <line x1="77" y1="143.5" x2="84" y2="143.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="39" y="129" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$80$</div></foreignObject>
  <line x1="77" y1="70" x2="84" y2="70" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="27" y="55.5" width="45" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$120$</div></foreignObject>
  <foreignObject x="54" y="295.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="502" y="275.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{s})$</div></foreignObject>
  <foreignObject x="74" y="13.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$E\ (\text{kJ})$</div></foreignObject>
  <polyline points="84,290 470,70" fill="none" stroke="#e8590c" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="84,290 470,180" fill="none" stroke="#1971c2" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="84,290 470,281" fill="none" stroke="#6b7480" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="212.5" y1="216.5" x2="212.5" y2="143.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="212.5" y1="143.5" x2="341.5" y2="143.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="212.5" cy="216.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <circle cx="341.5" cy="143.5" r="6.5" fill="#e8590c" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="167.5" y="165.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\Delta E$</span></div></foreignObject>
  <foreignObject x="260.5" y="107" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$\Delta t$</span></div></foreignObject>
  <foreignObject x="484" y="55.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#e8590c">$2000\,\text{W}$</div></foreignObject>
  <foreignObject x="484" y="165.5" width="83" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px;color:#1971c2">$1000\,\text{W}$</div></foreignObject>
  <foreignObject x="406" y="240.5" width="58" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px;color:#6b7480">$80\,\text{W}$</div></foreignObject>
</svg>

### Kilowatt-hour
Electrical energy is billed in kilowatt-hours (kWh). One kilowatt-hour is the energy that a device with a power of $1\,\text{kW}$ transforms in one hour. In joules, an hour is $3600\,\text{s}$ and a kilowatt is $1000\,\text{W}$, so
```latex
\begin{aligned}
&1\,\text{kWh} = 1000\,\text{W} \cdot 3600\,\text{s}\\
&= 3\,600\,000\,\text{J}
\end{aligned}
```
A kilowatt-hour is therefore a unit of energy, not of power. The formula $E = P\,t$ gives kilowatt-hours directly when power is in kilowatts and time in hours: $\text{kW} \cdot \text{h} = \text{kWh}$.

In the figure the area of a rectangle is energy: a low-power device can use as much energy over a long time as a high-power one does in a short time.

<svg data-fig="kwh" viewBox="0 0 600 620" role="img" aria-label="Two (t, P) graphs on the same scale. In the upper one a power of 2 kW acts for half an hour: a narrow, tall rectangle. In the lower one a power of 0.1 kW acts for ten hours: a wide, low rectangle. The area of each is 1 kWh." style="max-width:100%;font-size:24px">
  <line x1="164" y1="260" x2="164" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="260" x2="248" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="332" y1="260" x2="332" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="416" y1="260" x2="416" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="500" y1="260" x2="500" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="160" x2="500" y2="160" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="60" x2="500" y2="60" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="79" y1="260" x2="514" y2="260" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M526,260 L513,266 L513,254 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="261" x2="80" y2="46" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,34 L86,47 L74,47 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="164" y1="260" x2="164" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="154" y="269.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="248" y1="260" x2="248" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="238" y="269.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="332" y1="260" x2="332" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="322" y="269.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="416" y1="260" x2="416" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="406" y="269.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$8$</div></foreignObject>
  <line x1="500" y1="260" x2="500" y2="267" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="483.5" y="269.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10$</div></foreignObject>
  <line x1="73" y1="160" x2="80" y2="160" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="145.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="73" y1="60" x2="80" y2="60" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="45.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <foreignObject x="50" y="265.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="532" y="245.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{h})$</div></foreignObject>
  <foreignObject x="70" y="3.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$P\ (\text{kW})$</div></foreignObject>
  <rect x="80" y="60" width="21" height="200" fill="#ffc078" stroke="#e8590c" stroke-width="2"/>
  <foreignObject x="207" y="105.5" width="208" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$2\,\text{kW} \cdot 0.5\,\text{h} = 1\,\text{kWh}$</span></div></foreignObject>
  <line x1="206" y1="140" x2="105" y2="160" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="164" y1="570" x2="164" y2="370" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="570" x2="248" y2="370" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="332" y1="570" x2="332" y2="370" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="416" y1="570" x2="416" y2="370" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="500" y1="570" x2="500" y2="370" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="470" x2="500" y2="470" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="80" y1="370" x2="500" y2="370" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="79" y1="570" x2="514" y2="570" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M526,570 L513,576 L513,564 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="80" y1="571" x2="80" y2="356" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M80,344 L86,357 L74,357 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="164" y1="570" x2="164" y2="577" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="154" y="579.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$2$</div></foreignObject>
  <line x1="248" y1="570" x2="248" y2="577" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="238" y="579.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$4$</div></foreignObject>
  <line x1="332" y1="570" x2="332" y2="577" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="322" y="579.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$6$</div></foreignObject>
  <line x1="416" y1="570" x2="416" y2="577" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="406" y="579.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$8$</div></foreignObject>
  <line x1="500" y1="570" x2="500" y2="577" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="483.5" y="579.5" width="33" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px">$10$</div></foreignObject>
  <line x1="73" y1="470" x2="80" y2="470" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="455.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$1$</div></foreignObject>
  <line x1="73" y1="370" x2="80" y2="370" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="48" y="355.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$2$</div></foreignObject>
  <foreignObject x="50" y="575.5" width="20" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:24px">$0$</div></foreignObject>
  <foreignObject x="532" y="555.5" width="62" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$t\ (\text{h})$</div></foreignObject>
  <foreignObject x="70" y="313.5" width="74" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px">$P\ (\text{kW})$</div></foreignObject>
  <rect x="80" y="560" width="420" height="10" fill="#ffc078" stroke="#e8590c" stroke-width="2"/>
  <foreignObject x="201" y="415.5" width="220" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$0.1\,\text{kW} \cdot 10\,\text{h} = 1\,\text{kWh}$</span></div></foreignObject>
  <line x1="206" y1="450" x2="206" y2="556" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt"/>
</svg>

```pysahdy
A device with a power of $2\,\text{kW}$ is on for three hours. How many kilowatt-hours appear on the electricity bill?
---
Energy is power times time: $2\,\text{kW} \cdot 3\,\text{h} = 6\,\text{kWh}$.
```

### Typical powers and the electricity bill
The table shows typical powers of household appliances, rounded from the typical values given by manufacturers. The power of a real appliance is on its rating plate. The power of a refrigerator is the power while its compressor runs, and the compressor does not run all the time.

| Appliance | Power |
| --- | --- |
| LED lamp | $8\,\text{W}$ |
| laptop | $50\,\text{W}$ |
| television | $80\,\text{W}$ |
| refrigerator | $100\,\text{W}$ |
| hair dryer | $1800\,\text{W}$ |
| kettle | $2000\,\text{W}$ |
| electric sauna heater | $8\,\text{kW}$ |

Many appliances use energy even when they seem to be switched off. The standby power is typically from less than a watt to a few watts per appliance. This is small, but standby lasts all $8760\,\text{h}$ of the year.

The part of an electricity bill that depends on consumption is the energy consumed times the unit price. A bill usually also has basic fees, which do not depend on consumption, and in some contracts a power charge, which depends on the highest power used. In this chapter we use the round example price $20\,\text{c/kWh}$, that is $0.20\,\text{€/kWh}$. This is the order of magnitude of the total price of household electricity in 2025 (Statistics Finland 2025: about $18\,\text{c/kWh}$ as a total price, when energy, transmission and taxes are added together); the example price is rounded up. The real price varies with the contract and the time of year.

## Worked example
The power of a television is $80\,\text{W}$, and it is on for $4.0\,\text{h}$ a day for $30\,\text{days}$. How much does watching television cost in a month when the price of electricity is $20\,\text{c/kWh}$?

<!-- vaihe -->

**Given and find.**

- Power $P = 80\,\text{W}$,
- usage time $4.0\,\text{h}$ a day for $30\,\text{days}$ and
- price $20\,\text{c/kWh}$.

We want the cost of electricity for the month.

<!-- vaihe -->

**Principle.** The television transforms energy at a steady power, so the energy consumed is power times time. The cost is found by multiplying the energy in kilowatt-hours by the unit price.

<!-- vaihe -->

**Rearranged formula.** The energy is $E = P\,t$ and the cost is the energy times the unit price:
```latex
\begin{aligned}
E &= P\,t \\
\text{cost} &= E \cdot \text{unit price}
\end{aligned}
```

<!-- vaihe -->

**Unit conversions.** For kilowatt-hours the power must be in kilowatts. Substitute $1\,\text{W} = 10^{-3}\,\text{kW}$: $80\,\text{W} = 80 \cdot 10^{-3}\,\text{kW} = 0.080\,\text{kW}$. The total time is $4.0\,\text{h} \cdot 30 = 120\,\text{h}$. The cost comes out in cents, and we convert to euros by substituting $1\,\text{c} = 0.01\,\text{€}$.

<!-- vaihe -->

**Substitution.**
```latex
\begin{aligned}
E &= P\,t \\
&= 0.080\,\text{kW} \cdot 120\,\text{h} \\
&= 9.6\,\text{kWh} \\
\text{cost} &= E \cdot \text{unit price} \\
&= 9.6\,\text{kWh} \cdot 20\,\text{c/kWh} \\
&= 192\,\text{c} \\
&= 192 \cdot 0.01\,\text{€} \\
&= 1.92\,\text{€}
\end{aligned}
```

<!-- vaihe -->

**Result.** Watching television costs about $1.9\,\text{€}$ a month.

The result is given with two significant figures because the power and the daily usage time are given with two figures.

<!-- vaihe -->

**Reasonableness.** One kilowatt-hour covers an $80\,\text{W}$ television for about $12\,\text{h}$, and in a month we watch for $120\,\text{h}$, which is about ten kilowatt-hours. That costs about ten times $20\,\text{c}$, which is about two euros.

## Common misconception
Many people think that a high power means high energy consumption. Power only tells the rate: the energy consumed is power times time. A hair dryer ($1800\,\text{W}$) runs for five minutes and consumes $0.15\,\text{kWh}$, but a $10\,\text{W}$ lamp that is on for a day consumes $0.24\,\text{kWh}$. Another mistake is to mix up the units: the watt is the unit of power and the kilowatt-hour the unit of energy, so "the power is $2\,\text{kWh}$" is wrong: the correct statement is that the power is $2\,\text{kW}$.

## Summary
- Power tells how fast energy is transformed or transferred: $P = \tfrac{\Delta E}{\Delta t}$. The unit is the watt, $1\,\text{W} = 1\,\text{J/s}$.
- At steady power $E = P\,t$ and $t = E : P$. In an energy–time graph the slope of the line is the power.
- $$ \begin{aligned} 1\,\text{kWh} &= 1000\,\text{W} \cdot 3600\,\text{s} \\ &= 3.6\,\text{MJ} \end{aligned} $$. The kilowatt-hour is a unit of energy, and the consumption-based part of an electricity bill is the energy in kWh times the unit price.
- A high power for a short time and a low power for a long time can use the same amount of energy; standby consumes energy all the time.

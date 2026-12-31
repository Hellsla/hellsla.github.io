## fy9-magnetismi-valo-s1

### a)
**Given:** turns $N = 60$, area $A = 0.060\,\text{m}^2$, magnetic flux density $B = 0.50\,\text{T}$, rotation frequency $f = 50\,\text{Hz}$
**Find:** the peak value $u_0$ and the rms value $U$ of the voltage
**Principle:** When a coil rotates steadily in a uniform field, the flux through it varies periodically, and by the law of induction a sinusoidal voltage is induced in the coil. The voltage is at its peak when the plane of the coil is parallel to the field, because the flux then changes fastest (chapters *Electromagnetic induction* and *The generator and alternating current*).

The rms value is the direct voltage that would give the same average power in a resistor; for a sinusoidal voltage it is the peak value divided by $\sqrt{2}$.
**Formula:** $u_0 = NBA \cdot 2\pi f$ and $U = \dfrac{u_0}{\sqrt{2}}$
**Conversions:** The quantities are in base units, so no conversions are needed.
**Substitution:** $$
\begin{aligned}
u_0 &= 60 \cdot 0.50\,\text{T} \cdot 0.060\,\text{m}^2 \\
&\cdot 2\pi \cdot 50\,\tfrac{1}{\text{s}} \\
&= 565.5\,\text{V}
\end{aligned}
$$ and $U = \dfrac{565.5\,\text{V}}{\sqrt{2}} = 399.9\,\text{V}$
**Answer:** The peak value is $u_0 \approx 570\,\text{V}$ and the rms value $U \approx 400\,\text{V}$, two significant figures like the magnetic flux density $0.50\,\text{T}$ and the area $0.060\,\text{m}^2$.
**Reasonableness:** The units match: $\text{T} \cdot \text{m}^2 \cdot \tfrac{1}{\text{s}} = \tfrac{\text{Wb}}{\text{s}} = \text{V}$. The rms value is smaller than the peak value, as it should be, and $400\,\text{V}$ is a common industrial voltage.

### b)
**Given:** rms voltage of the generator $U_1 = 400\,\text{V}$, line voltage $U_2 = 20.0\,\text{kV}$, power $P = 150\,\text{kW}$; the transformer is ideal
**Find:** the turns ratio $N_2 : N_1$ and the currents $I_1$ and $I_2$
**Principle:** In an ideal transformer the ratio of the voltages is the ratio of the numbers of turns, and power is conserved: $U_1 I_1 = U_2 I_2$ (chapter *The transformer and the transmission of electrical energy*). When the voltage increases, the current decreases in the same ratio. The voltages and currents are rms values, so $P = UI$.
**Formula:** $\dfrac{N_2}{N_1} = \dfrac{U_2}{U_1}$, $I_1 = \dfrac{P}{U_1}$ and $I_2 = \dfrac{P}{U_2}$
**Conversions:** $20.0\,\text{kV} = 20.0 \cdot 1000\,\text{V} = 20\,000\,\text{V}$ and $150\,\text{kW} = 150 \cdot 1000\,\text{W} = 150\,000\,\text{W}$
**Substitution:** $\dfrac{N_2}{N_1} = \dfrac{20\,000\,\text{V}}{400\,\text{V}} = 50$, $I_1 = \dfrac{150\,000\,\text{W}}{400\,\text{V}} = 375\,\text{A}$ and $I_2 = \dfrac{150\,000\,\text{W}}{20\,000\,\text{V}} = 7.50\,\text{A}$
**Answer:** The secondary coil has $50$ times as many turns as the primary coil. On the generator side the current is $I_1 \approx 375\,\text{A}$ and in the line $I_2 \approx 7.50\,\text{A}$, three significant figures like the voltage $20.0\,\text{kV}$ and the power $150\,\text{kW}$.
**Reasonableness:** The ratio of the currents $375 : 7.50 = 50$ is the same as the turns ratio, and $U_2 I_2 = 20\,000\,\text{V} \cdot 7.50\,\text{A} = 150\,\text{kW}$, the same as in the primary.

### c)
**Given:** line current $I_2 = 7.50\,\text{A}$ (part b), resistance $R = 6.0\,\Omega$, line voltage $U_2 = 20.0\,\text{kV}$, power $P = 150\,\text{kW}$; for comparison the voltage $U_1 = 400\,\text{V}$
**Find:** the fraction $\tfrac{P_\text{h}}{P}$ of the power that is converted into internal energy of the line, and what would happen at the voltage $400\,\text{V}$
**Principle:** In the resistance of the line electrical energy turns into internal energy at the rate $RI^2$. The transmission voltage $20\,\text{kV}$ is not across the resistance of the line, so the loss is calculated from the current, which is obtained from the transmitted power (chapter *The transformer and the transmission of electrical energy*).
**Formula:** $I = \dfrac{P}{U}$ and $P_\text{h} = RI^2$, so $P_\text{h} = \dfrac{RP^2}{U^2}$ and the fraction of the transmitted power lost is $\dfrac{P_\text{h}}{P} = \dfrac{RP}{U^2}$
**Conversions:** Finally the fraction as a percentage: multiply by $100\,\%$.
**Substitution:** $P_\text{h} = 6.0\,\Omega \cdot (7.50\,\text{A})^2 = 337.5\,\text{W}$, so $\dfrac{P_\text{h}}{P} = \dfrac{337.5\,\text{W}}{150\,000\,\text{W}} = 0.00225 = 0.225\,\%$. At the voltage $400\,\text{V}$: $I = 375\,\text{A}$ and $RI^2 = 6.0\,\Omega \cdot (375\,\text{A})^2 = 843\,750\,\text{W} \approx 844\,\text{kW}$
**Answer:** About $0.23\,\%$ of the power is converted into internal energy in the line, two significant figures like the resistance $6.0\,\Omega$. At the voltage $400\,\text{V}$ the expression $RI^2$ would give $844\,\text{kW}$, more than five times the transmitted power. This means that the transmission would not work at all: already the voltage drop of the line $RI = 6.0\,\Omega \cdot 375\,\text{A} = 2250\,\text{V}$ would be larger than the whole voltage.
**Reasonableness:** The loss is proportional to the square of the current, and the current is inversely proportional to the voltage, so a $50$ times higher voltage reduces the loss by a factor of $50^2 = 2500$: $844\,\text{kW} : 2500 \approx 340\,\text{W}$, the same result.

### d)
**Find:** whether the transformer works with a direct voltage
**Principle:** The secondary voltage of a transformer is produced by induction: the primary current produces a magnetic flux in the iron core, and only a change of the flux induces a voltage in the secondary coil (chapters *Electromagnetic induction* and *The transformer and the transmission of electrical energy*).
**Model answer:** The suggestion does not work. Direct current produces a constant flux in the iron core, and an unchanging flux induces no voltage in the secondary coil. Only at the moment the current is switched on does the flux change, and a short voltage spike appears in the secondary. That is why the direct voltage of the solar panels is first converted into an alternating voltage with an inverter, and only after that can the transformer step it up to the line voltage. In addition, with direct current the current in the primary coil is limited only by its small resistance, so the coil could overheat.

### Yleisiä virheitä
- In part a the peak value is given as the rms value, or the division goes the wrong way, $u_0 \cdot \sqrt{2} \approx 800\,\text{V}$.
- In part a the factor $2\pi$ is forgotten, which gives $u_0 = 90\,\text{V}$.
- In part b the currents are swapped: on the side of the higher voltage the current is smaller.
- In part c the loss is calculated from the expression $\tfrac{U^2}{R} = \tfrac{(20\,000\,\text{V})^2}{6.0\,\Omega} \approx 67\,\text{MW}$; the transmission voltage is not across the resistance of the line.

### Hyväksytään myös
- In part c the comparison as a ratio: $\tfrac{P_\text{h,400}}{P_\text{h,20k}} = \left(\tfrac{20\,000}{400}\right)^2 = 2500$, when it is stated that transmission at $400\,\text{V}$ is impossible.

## fy9-magnetismi-valo-s2

### a)
**Given:** refractive index of the core $n_1 = 1.470$, refractive index of the cladding $n_2 = 1.455$
**Find:** the smallest angle of incidence $\alpha_\text{r}$ at which the light stays in the core, and the largest angle between the ray and the axis of the fibre
**Principle:** The light stays in the core if it is totally internally reflected at the boundary between core and cladding. Total internal reflection is possible because the light goes from a medium with a larger refractive index towards a medium with a smaller refractive index, and it happens when the angle of incidence is larger than the critical angle (chapter *Total internal reflection and optical fibre*). The angle of incidence is measured from the normal of the boundary, and the normal is perpendicular to the axis of the fibre, so the angle between the ray and the axis is $90^\circ - \alpha$.
**Formula:** $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$, so $\sin\alpha_\text{r} = \dfrac{n_2}{n_1}$, and relative to the axis $\beta_\text{max} = 90^\circ - \alpha_\text{r}$
**Conversions:** Refractive indices have no unit, so no conversions are needed.
**Substitution:** $\sin\alpha_\text{r} = \dfrac{1.455}{1.470} = 0.9898$, so $\alpha_\text{r} = 81.81^\circ$ and $\beta_\text{max} = 90^\circ - 81.81^\circ = 8.19^\circ$
**Answer:** The angle of incidence must be at least $81.8^\circ$, that is, the ray may be at most at an angle of $8.2^\circ$ to the axis of the fibre. The difference of the refractive indices, $0.015$, is known only to two figures: a change of only $0.001$ in it shifts the critical angle by about $0.3^\circ$. The honest precision is therefore about $82^\circ$ and $8^\circ$; the tenth is given only for comparison.
**Reasonableness:** The refractive indices are almost equal, so the critical angle is close to $90^\circ$: only rays almost parallel to the axis stay in the core. Between glass and air the critical angle would be about $43^\circ$.

### b)
**Given:** length of the fibre $s = 14.0\,\text{km}$, refractive index of the core $n_1 = 1.470$, $c = 3.00 \cdot 10^8\,\text{m/s}$, $\sin\alpha_\text{r} = 0.9898$ (part a)
**Find:** the travel time $t$ of a pulse along the axis and the extra time $\Delta t$ of the steepest ray
**Principle:** In a medium light travels at the speed $v = \tfrac{c}{n}$ (chapter *Reflection and refraction of light*). A ray along the axis travels the length of the fibre. The steepest ray that stays in the core travels at the angle $90^\circ - \alpha_\text{r}$ to the axis, so the distance it covers is the length of the fibre divided by the cosine of this angle, that is $\tfrac{s}{\sin\alpha_\text{r}}$ (chapter *Total internal reflection and optical fibre*). Both rays travel in the core at the same speed.
**Formula:** $t = \dfrac{n_1 s}{c}$, for the steepest ray $t' = \dfrac{t}{\sin\alpha_\text{r}}$ and $\Delta t = t' - t$
**Conversions:** $14.0\,\text{km} = 14.0 \cdot 1000\,\text{m} = 14\,000\,\text{m}$ and finally $1\,\text{s} = 10^6\,\mu\text{s}$
**Substitution:** $t = \dfrac{1.470 \cdot 14\,000\,\text{m}}{3.00 \cdot 10^8\,\text{m/s}} = 6.860 \cdot 10^{-5}\,\text{s} = 68.60\,\mu\text{s}$, $t' = \dfrac{68.60\,\mu\text{s}}{0.9898} = 69.31\,\mu\text{s}$ and $\Delta t = 69.31\,\mu\text{s} - 68.60\,\mu\text{s} = 0.71\,\mu\text{s}$
**Answer:** A pulse along the axis covers the distance in the time $t \approx 68.6\,\mu\text{s}$, three significant figures like the length $14.0\,\text{km}$. The steepest pulse arrives about $0.7\,\mu\text{s}$ later; the difference is known only to one or two figures.
**Reasonableness:** Light travels in the fibre at the speed $\tfrac{3.00 \cdot 10^8\,\text{m/s}}{1.470} \approx 2.04 \cdot 10^8\,\text{m/s}$, about two thirds of the speed of light in a vacuum. The difference of about $1\,\%$ corresponds to the ratio of the distances $\tfrac{1}{0.9898} \approx 1.010$. If pulses were sent more often than about once a microsecond, they could get mixed up.

### c)
**Given:** attenuation coefficient $a = 0.22\,\text{dB/km}$, length $L = 14.0\,\text{km}$, four splices (number $N_\text{s} = 4$) with a loss $A_\text{s} = 0.10\,\text{dB}$ each, transmitted power $P_0 = 2.0\,\text{mW}$; the factor of the decibel scale $\beta = 10\,\text{dB}$ (by definition)
**Find:** the received power $P$
**Principle:** The glass of the fibre attenuates the light by the same ratio every kilometre, and the attenuation is given in decibels. The attenuations of successive sections and splices in decibels are added together (chapter *Applied chapter: wireless charging, the induction hob and the fibre link*).
**Formula:** $A = aL + N_\text{s}A_\text{s}$ and $A = \beta \cdot \lg \dfrac{P_0}{P}$, so $P = P_0 \cdot 10^{-A/\beta}$
**Conversions:** The length is already in kilometres and the power in milliwatts, so no conversions are needed.
**Substitution:** $A = 0.22\,\tfrac{\text{dB}}{\text{km}} \cdot 14.0\,\text{km} + 4 \cdot 0.10\,\text{dB} = 3.08\,\text{dB} + 0.40\,\text{dB} = 3.48\,\text{dB}$, so $P = 2.0\,\text{mW} \cdot 10^{-0.348} = 2.0\,\text{mW} \cdot 0.4487 = 0.897\,\text{mW}$
**Answer:** About $0.90\,\text{mW}$ reaches the receiver, two significant figures like the transmitted power $2.0\,\text{mW}$ and the attenuation coefficient $0.22\,\text{dB/km}$.
**Reasonableness:** $3\,\text{dB}$ corresponds to roughly halving the power, so $3.5\,\text{dB}$ leaves a little under half, $45\,\%$. The result is plausible, because in a telecommunications fibre light travels tens of kilometres without amplification.

### d)
**Find:** why a gently curving fibre guides the light but a sharp bend lets it out
**Principle:** The light stays in the core when the angle of incidence at the boundary between core and cladding is larger than the critical angle, in this fibre at least $81.8^\circ$ (chapter *Total internal reflection and optical fibre*).
**Model answer:** In a gentle curve the direction of the boundary changes only a little along the path of the ray, so the ray still hits the boundary almost parallel to it, and the angle of incidence stays larger than the critical angle. The light is totally internally reflected and follows the fibre.

In a sharp bend the boundary on the outer side of the curve turns in front of the ray, so the ray hits it more steeply: the angle of incidence falls below $81.8^\circ$, the light refracts into the cladding and leaks out. Because the critical angle is close to $90^\circ$, even a fairly small change in the angle of incidence is enough. That is why a minimum allowed bending radius is given for a fibre cable.

### Yleisiä virheitä
- In part a the refractive indices are swapped, $\sin\alpha_\text{r} = \tfrac{n_1}{n_2} > 1$, or the angle relative to the axis is given as the angle of incidence.
- In part b the speed of light in a vacuum is used, which gives $t \approx 46.7\,\mu\text{s}$.
- In part c the attenuation in decibels is divided by ten and the power is multiplied by that number, or the attenuation of the splices is forgotten, which gives $P \approx 0.98\,\text{mW}$.

## fy9-magnetismi-valo-s3

### a)
**Find:** a graph of the magnetic flux density as a function of distance, and whether it is inversely proportional to the distance
**Graph:** $r\ (\text{cm})$ is on the horizontal axis and $B\ (\mu\text{T})$ on the vertical axis, and the axes start from zero. The six points are plotted from the table. The points are not joined into a broken line; a smooth curve can be drawn through them.

<svg data-fig="fy9-magnetismi-valo-s3-B" viewBox="0 0 600 440" role="img" aria-label="Graph: the magnetic flux density B in microteslas as a function of the distance r in centimetres. Six black points at the distances 2–12 cm, values from 132 microteslas to 31 microteslas. A dashed curve through the points falls steeply and then levels off. When the distance doubles from 2 centimetres to 4 centimetres, the field decreases only from 132 to 72, not to half." style="max-width:100%;font-size:30px">
  <line x1="121.5" y1="380" x2="121.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="147.5" y1="380" x2="147.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="173" y1="380" x2="173" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="199" y1="380" x2="199" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="224.5" y1="380" x2="224.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="250" y1="380" x2="250" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="276" y1="380" x2="276" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="301.5" y1="380" x2="301.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="327" y1="380" x2="327" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="353" y1="380" x2="353" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="378.5" y1="380" x2="378.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="404.5" y1="380" x2="404.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="380" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="359.5" x2="430" y2="359.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="339.5" x2="430" y2="339.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="319" x2="430" y2="319" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="299" x2="430" y2="299" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="278.5" x2="430" y2="278.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="258.5" x2="430" y2="258.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="238" x2="430" y2="238" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="218" x2="430" y2="218" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="197.5" x2="430" y2="197.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="177.5" x2="430" y2="177.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="157" x2="430" y2="157" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="137" x2="430" y2="137" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="116.5" x2="430" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="96.5" x2="430" y2="96.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="76" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="380" x2="444" y2="380" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M456,380 L443,386 L443,374 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="381" x2="96" y2="62" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,50 L102,63 L90,63 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="121.5" y1="380" x2="121.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="147.5" y1="380" x2="147.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="135.5" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$2$</div></foreignObject>
  <line x1="173" y1="380" x2="173" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="199" y1="380" x2="199" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="187" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$4$</div></foreignObject>
  <line x1="224.5" y1="380" x2="224.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="250" y1="380" x2="250" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="238" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$6$</div></foreignObject>
  <line x1="276" y1="380" x2="276" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="301.5" y1="380" x2="301.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="289.5" y="386" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$8$</div></foreignObject>
  <line x1="327" y1="380" x2="327" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="353" y1="380" x2="353" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="333.5" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$10$</div></foreignObject>
  <line x1="378.5" y1="380" x2="378.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="404.5" y1="380" x2="404.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="385" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$12$</div></foreignObject>
  <line x1="430" y1="380" x2="430" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="359.5" x2="96" y2="359.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="339.5" x2="96" y2="339.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="319" x2="96" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="299" x2="96" y2="299" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="278.5" x2="96" y2="278.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="45" y="260.5" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$50$</div></foreignObject>
  <line x1="89" y1="258.5" x2="96" y2="258.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="238" x2="96" y2="238" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="218" x2="96" y2="218" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="197.5" x2="96" y2="197.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="177.5" x2="96" y2="177.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="159.5" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$100$</div></foreignObject>
  <line x1="89" y1="157" x2="96" y2="157" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="137" x2="96" y2="137" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="116.5" x2="96" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="96.5" x2="96" y2="96.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="76" x2="96" y2="76" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="58" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$150$</div></foreignObject>
  <foreignObject x="62" y="382" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$0$</div></foreignObject>
  <foreignObject x="462" y="362" width="91" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$r\ (\text{cm})$</div></foreignObject>
  <foreignObject x="86" y="16" width="75" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$B\ (\mu\text{T})$</div></foreignObject>
  <polyline points="142,86 144.5,99.5 147,112 149.5,123 152,133 154,142.5 156.5,151 159,158.5 161.5,166 164,173 166,179 168.5,185 171,190.5 173.5,196 176,201 178,205.5 180.5,210 183,214 185.5,217.5 188,221.5 190,225 192.5,228 195,231.5 197.5,234.5 200,237.5 202,240 204.5,242.5 207,245 209.5,247.5 212,250 214,252 216.5,254 219,256 221.5,258 224,260 226,262 228.5,263.5 231,265.5 233.5,267 236,268.5 238,270 240.5,271.5 243,273 245.5,274.5 248,275.5 250,277 252.5,278 255,279.5 257.5,280.5 259.5,282 262,283 264.5,284 267,285 269.5,286 271.5,287 274,288 276.5,289 279,290 281.5,290.5 283.5,291.5 286,292.5 288.5,293.5 291,294 293.5,295 295.5,295.5 298,296.5 300.5,297 303,298 305.5,298.5 307.5,299 310,300 312.5,300.5 315,301 317.5,302 319.5,302.5 322,303 324.5,303.5 327,304 329.5,304.5 331.5,305.5 334,306 336.5,306.5 339,307 341.5,307.5 343.5,308 346,308.5 348.5,309 351,309.5 353.5,309.5 355.5,310 358,310.5 360.5,311 363,311.5 365.5,312 367.5,312.5 370,312.5 372.5,313 375,313.5 377,314 379.5,314.5 382,314.5 384.5,315 387,315.5 389,315.5 391.5,316 394,316.5 396.5,317 399,317 401,317.5 403.5,318 406,318 408.5,318.5 411,318.5 413,319 415.5,319.5 418,319.5 420.5,320 423,320 425,320.5 427.5,320.5 430,321" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="147.5" cy="112.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="173" cy="197.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="199" cy="234" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="250" cy="278.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="301.5" cy="297" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="404.5" cy="317" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <foreignObject x="263" y="169.5" width="148" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px;color:#6b7480">$\text{levels off}$</div></foreignObject>
</svg>

**Model answer:** The field decreases ever more slowly as the distance increases, but it is not inversely proportional to the distance.

If it were, doubling the distance would halve the field, but from $2.0\,\text{cm}$ to $4.0\,\text{cm}$ the field decreases only from $132\,\mu\text{T}$ to $72\,\mu\text{T}$, and from $4.0\,\text{cm}$ to $8.0\,\text{cm}$ from $72\,\mu\text{T}$ to $41\,\mu\text{T}$. The product $Br$ also grows: $264$, $270$, $288$, $300$, $328$ and $372\,\mu\text{T} \cdot \text{cm}$. In an inversely proportional relationship it would be constant.

So the curve does not approach zero but some positive value: the field seems to contain a part that does not depend on the distance.

### b)
**Find:** a presentation of the data in which a straight line fits the points, the justification and the fitted line
**Graph:** The field of a long straight wire is $B = \tfrac{\mu_0 I}{2\pi r} = \tfrac{\mu_0 I}{2\pi} \cdot \tfrac{1}{r}$, so $B$ is directly proportional to the reciprocal of the distance. If there is also a constant field $b$, $B = k \cdot \tfrac{1}{r} + b$, which is still a straight line in the $(\tfrac{1}{r}, B)$ coordinates.

Calculate the reciprocals: $50.0$, $33.3$, $25.0$, $16.7$, $12.5$ and $8.33\,\tfrac{1}{\text{m}}$. $\tfrac{1}{r}\ (\tfrac{1}{\text{m}})$ is on the horizontal axis and $B\ (\mu\text{T})$ on the vertical axis.

The line is fitted between the points and not forced through the origin, so that a possible constant field shows.

<svg data-fig="fy9-magnetismi-valo-s3-lin" viewBox="0 0 600 440" role="img" aria-label="Graph: the magnetic flux density B in microteslas as a function of the reciprocal of the distance 1 over r in the unit 1 per metre. Six black points between 8 and 50 per metre, values from 31 to 132 microteslas. A rising straight line is fitted to the points and extended as a dashed line to the vertical axis, which it crosses at about 11 microteslas, clearly above the origin. Two points are circled on the line, (5.0; 23) and (50; 132), from which the slope of about 2.42 microteslas times metre is read." style="max-width:100%;font-size:30px">
  <line x1="126.5" y1="380" x2="126.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="156.5" y1="380" x2="156.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="187" y1="380" x2="187" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="217.5" y1="380" x2="217.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="248" y1="380" x2="248" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="278" y1="380" x2="278" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="308.5" y1="380" x2="308.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="339" y1="380" x2="339" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="369.5" y1="380" x2="369.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="399.5" y1="380" x2="399.5" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="430" y1="380" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="359.5" x2="430" y2="359.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="339.5" x2="430" y2="339.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="319" x2="430" y2="319" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="299" x2="430" y2="299" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="278.5" x2="430" y2="278.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="258.5" x2="430" y2="258.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="238" x2="430" y2="238" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="218" x2="430" y2="218" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="197.5" x2="430" y2="197.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="177.5" x2="430" y2="177.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="157" x2="430" y2="157" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="137" x2="430" y2="137" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="116.5" x2="430" y2="116.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="96.5" x2="430" y2="96.5" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="96" y1="76" x2="430" y2="76" stroke="#e3dccb" stroke-width="1.5" stroke-linecap="butt"/>
  <line x1="95" y1="380" x2="444" y2="380" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M456,380 L443,386 L443,374 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="96" y1="381" x2="96" y2="62" stroke="#1f2933" stroke-width="2.5" stroke-linecap="butt"/>
  <path d="M96,50 L102,63 L90,63 Z" fill="#1f2933" stroke-linejoin="round"/>
  <line x1="126.5" y1="380" x2="126.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="156.5" y1="380" x2="156.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="137" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$10$</div></foreignObject>
  <line x1="187" y1="380" x2="187" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="217.5" y1="380" x2="217.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="198" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$20$</div></foreignObject>
  <line x1="248" y1="380" x2="248" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="278" y1="380" x2="278" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="258.5" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$30$</div></foreignObject>
  <line x1="308.5" y1="380" x2="308.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="339" y1="380" x2="339" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="319.5" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$40$</div></foreignObject>
  <line x1="369.5" y1="380" x2="369.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="399.5" y1="380" x2="399.5" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="380" y="386" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:center;height:100%;font-size:30px">$50$</div></foreignObject>
  <line x1="430" y1="380" x2="430" y2="387" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="359.5" x2="96" y2="359.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="339.5" x2="96" y2="339.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="319" x2="96" y2="319" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="299" x2="96" y2="299" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="278.5" x2="96" y2="278.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="45" y="260.5" width="39" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$50$</div></foreignObject>
  <line x1="89" y1="258.5" x2="96" y2="258.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="238" x2="96" y2="238" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="218" x2="96" y2="218" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="197.5" x2="96" y2="197.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="177.5" x2="96" y2="177.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="159.5" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$100$</div></foreignObject>
  <line x1="89" y1="157" x2="96" y2="157" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="137" x2="96" y2="137" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="116.5" x2="96" y2="116.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="96.5" x2="96" y2="96.5" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <line x1="89" y1="76" x2="96" y2="76" stroke="#1f2933" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="29" y="58" width="55" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$150$</div></foreignObject>
  <foreignObject x="62" y="382" width="24" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-end;height:100%;font-size:30px">$0$</div></foreignObject>
  <foreignObject x="462" y="362" width="75" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$\tfrac{1}{r}\ (\tfrac{1}{\text{m}})$</div></foreignObject>
  <foreignObject x="86" y="16" width="75" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$B\ (\mu\text{T})$</div></foreignObject>
  <polyline points="146.5,318 399.5,113.5" fill="none" stroke="#1f2933" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
  <polyline points="96,358.5 146.5,318" fill="none" stroke="#1f2933" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 6"/>
  <circle cx="399.5" cy="112.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="298.5" cy="197.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="248" cy="234" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="197" cy="278.5" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="172" cy="297" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="146.5" cy="317" r="6.5" fill="#1f2933" stroke="#ffffff" stroke-width="2"/>
  <circle cx="126.5" cy="333.5" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="126.5" y1="333.5" x2="126.5" y2="380" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="333.5" x2="126.5" y2="333.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="399.5" cy="112.5" r="11" fill="none" stroke="#1f2933" stroke-width="1.5"/>
  <line x1="399.5" y1="112.5" x2="399.5" y2="380" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <line x1="96" y1="112.5" x2="399.5" y2="112.5" stroke="#6b7480" stroke-width="1.5" stroke-linecap="butt" stroke-dasharray="6 5"/>
  <circle cx="96" cy="358.5" r="6" fill="#2b8a3e"/>
  <line x1="101" y1="353.5" x2="114" y2="254.5" stroke="#2b8a3e" stroke-width="2" stroke-linecap="butt"/>
  <foreignObject x="105" y="216" width="102" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px;color:#2b8a3e"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$b \approx 11\,\mu\text{T}$</span></div></foreignObject>
  <foreignObject x="108" y="78.5" width="148" height="36" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:30px">$k \approx 2.42\,\mu\text{T}\cdot\text{m}$</div></foreignObject>
</svg>

**Model answer:** The points lie well on a straight line, so the model of a long straight wire describes the data. However, the line does not pass through the origin but crosses the vertical axis at about $10$–$11\,\mu\text{T}$. This is interpreted in part d.

### c)
**Given:** the fitted line in the graph; points read from the line $(5.0\,\tfrac{1}{\text{m}};\ 23\,\mu\text{T})$ and $(50\,\tfrac{1}{\text{m}};\ 132\,\mu\text{T})$; current $I = 12.0\,\text{A}$
**Find:** the vacuum permeability $\mu_0$ and its comparison with the table value
**Principle:** According to the model $B = \tfrac{\mu_0 I}{2\pi} \cdot \tfrac{1}{r} + b$ the slope of the $(\tfrac{1}{r}, B)$ graph is $k = \tfrac{\mu_0 I}{2\pi}$ (chapter *Magnetic field of a wire and a coil*). The slope is read from two points of the fitted line far apart, not from the measured points (chapter *Graphing and fitting a straight line*). The constant field shifts the line but does not change its slope, so it does not affect the result.
**Reading the graph:** At $\tfrac{1}{r} = 5.0\,\tfrac{1}{\text{m}}$ and $\tfrac{1}{r} = 50\,\tfrac{1}{\text{m}}$ the values $B \approx 23\,\mu\text{T}$ and $B \approx 132\,\mu\text{T}$ are read from the line.
**Formula:** $k = \dfrac{\Delta B}{\Delta(1/r)}$ and $k = \dfrac{\mu_0 I}{2\pi}$, so $\mu_0 = \dfrac{2\pi k}{I}$
**Conversions:** $1\,\mu\text{T} = 10^{-6}\,\text{T}$, and $\text{T} = \tfrac{\text{Vs}}{\text{m}^2}$, so $\tfrac{\text{T} \cdot \text{m}}{\text{A}} = \tfrac{\text{Vs}}{\text{Am}}$.
**Substitution:** $k = \dfrac{132\,\mu\text{T} - 23\,\mu\text{T}}{50\,\tfrac{1}{\text{m}} - 5.0\,\tfrac{1}{\text{m}}} = \dfrac{109\,\mu\text{T}}{45\,\tfrac{1}{\text{m}}} = 2.422\,\mu\text{T} \cdot \text{m} = 2.422 \cdot 10^{-6}\,\text{T} \cdot \text{m}$, so $\mu_0 = \dfrac{2\pi \cdot 2.422 \cdot 10^{-6}\,\text{T} \cdot \text{m}}{12.0\,\text{A}} = 1.268 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$
**Answer:** $\mu_0 \approx 1.27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$, three significant figures like the current $12.0\,\text{A}$ and the values read from the graph.
**Reasonableness:** The table value is $4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}} = 1.257 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$, so the difference is about $0.9\,\%$. The scatter of the readings, about $1\,\mu\text{T}$, is under $1\,\%$ at the largest $\tfrac{1}{r}$ values, so the difference is within the precision of the measurement.

### d)
**Given:** slope of the line $k \approx 2.42\,\mu\text{T} \cdot \text{m}$ and constant term $b \approx 10.9\,\mu\text{T}$ (from the points read in part c: $23\,\mu\text{T} - 2.422\,\mu\text{T} \cdot \text{m} \cdot 5.0\,\tfrac{1}{\text{m}}$), distance $r = 50\,\text{cm}$, length of the wire $2.0\,\text{m}$
**Find:** what the constant term tells about the measurement, and the sensor reading $50\,\text{cm}$ away
**Principle:** The wire's own field is inversely proportional to the distance, so the constant term is a field that depends neither on the current nor on the distance.

The sensor stayed in the same orientation and was not zeroed, so its reading includes the component of the Earth's magnetic field in the direction of the sensor and the sensor's own zero offset (chapters *Magnets, the magnetic dipole and the magnetic field* and *Measuring and the reliability of a measurement*). The reading further away is obtained from the equation of the fitted line, but the long-wire model holds only when the distance is much smaller than the length of the wire.
**Reading the graph:** The line crosses the $B$ axis at about $11\,\mu\text{T}$; from the points read, $b = 23\,\mu\text{T} - 2.422\,\mu\text{T} \cdot \text{m} \cdot 5.0\,\tfrac{1}{\text{m}} = 10.9\,\mu\text{T}$.
**Formula:** $B = \dfrac{k}{r} + b$
**Conversions:** $50\,\text{cm} = 50 \cdot 0.01\,\text{m} = 0.50\,\text{m}$
**Substitution:** $B = \dfrac{2.422\,\mu\text{T} \cdot \text{m}}{0.50\,\text{m}} + 10.9\,\mu\text{T} = 4.84\,\mu\text{T} + 10.9\,\mu\text{T} = 15.7\,\mu\text{T}$
**Answer:** The constant term of about $11\,\mu\text{T}$ is a constant field independent of the current in the wire: the component of the Earth's magnetic field in the direction of the sensor and the zero offset of the sensor.

This can be checked by measuring the reading with the current switched off, when the sensor should show about $11\,\mu\text{T}$. According to the model the sensor would show about $16\,\mu\text{T}$ at $50\,\text{cm}$, two significant figures, because the result depends on the constant term read from the graph.

The result is only an estimate, because $50\,\text{cm}$ is outside the measured range ($2$–$12\,\text{cm}$) and the length of the wire, $2.0\,\text{m}$, is no longer much larger than the distance, so the wire's own field is somewhat smaller than $4.8\,\mu\text{T}$.
**Reasonableness:** In southern Finland the horizontal component of the Earth's field is about $14\,\mu\text{T}$, so a component of $11\,\mu\text{T}$ in the direction of the sensor is plausible. The constant term can also be obtained from two measurements: if $B = \tfrac{k}{r} + b$, then $b = 2B(4.0\,\text{cm}) - B(2.0\,\text{cm}) = 2 \cdot 72\,\mu\text{T} - 132\,\mu\text{T} = 12\,\mu\text{T}$, almost the same.

### Yleisiä virheitä
- In part a the points are joined into a broken line, or inverse proportionality is concluded from a decreasing curve alone.
- In part b $B$ is plotted against the distance on a logarithmic scale without justification, or the line is forced through the origin, which makes the slope and $\mu_0$ too large.
- In part c microteslas are not converted to teslas or the distance to metres, which makes the result wrong by orders of magnitude.
- In part d the constant term is explained by random error; it raises all readings by the same amount.

### Hyväksytään myös
- In part c the slope $2.42\,\mu\text{T} \cdot \text{m}$ from fitting software and $\mu_0 \approx 1.27 \cdot 10^{-6}\,\tfrac{\text{Vs}}{\text{Am}}$.
- In part d the estimate $4.8\,\mu\text{T}$ of the wire's own field and the statement that the reading is about $16\,\mu\text{T}$ with the constant field.

## fy9-magnetismi-valo-s4

### a)
**Find:** how a rainbow forms and on which edge red is
**Principle:** The refractive index depends on the wavelength (dispersion): in water the refractive index of violet is the largest and that of red the smallest. In a rainbow light refracts into a drop, reflects from its back surface and refracts out (chapter *Dispersion: the prism and the rainbow*).
**Model answer:** Sunlight enters a drop, refracts at its front surface, reflects from the back surface of the drop and refracts out again. Because the refractive index of water is $1.331$ for red and $1.343$ for violet, the colours refract by different amounts and leave the drop in slightly different directions. The brightest light leaves at an angle of about $42^\circ$ for red and about $40.6^\circ$ for violet relative to the direction of the antisolar point.

The viewer sees red from the drops that are at an angle of $42^\circ$, and violet from drops slightly further in. That is why red is on the outer edge of the arc and violet on the inner edge.

For the rainbow the guest's claim is correct: the colours separate because different colours refract by different amounts in water.

### b)
**Find:** how the colours of a soap bubble arise and why the thinnest spot looks dark
**Principle:** The waves reflected from the two surfaces of a thin film interfere. At perpendicular incidence their path difference is $2nd$, and a wave is inverted when it reflects off a medium with a larger refractive index (chapter *Thin-film interference*).
**Model answer:** A bubble is a thin film of soapy water with air on both sides. Part of the light is reflected from the outer surface of the film and part from the inner surface, and these waves interfere.

Their path difference $2nd$ depends on the thickness $d$ of the film: at some wavelengths the waves reinforce each other and at others they weaken each other. What remains of white light is a mixture of wavelengths that is seen as a colour, and when the thickness of the film varies, the colour changes in stripes.

Only the reflection at the outer surface inverts the wave, because there the light reflects from air off soapy water. Just before bursting the top of the bubble is very thin, $2nd \approx 0$, so the reflected waves are almost in opposite phase and cancel each other at all wavelengths, and the spot looks dark.

For the bubble the claim is wrong: the colours arise from interference, not from refraction, and the colour depends on the thickness of the film.

### c)
**Find:** how a CD produces colours, the first-order angles of red and violet, and an assessment of the claim
**Principle:** Closely spaced tracks repeating at regular intervals act as a reflection grating. The waves reflected from adjacent tracks reinforce each other in the directions for which $d\sin\theta = k\lambda$ (chapter *Interference and diffraction of light*).
**Model answer:** The surface of a CD has a spiral track whose adjacent turns are $1.6\,\mu\text{m}$ apart. Each track reflects light, and the waves reflected from different tracks reinforce each other only in the directions in which their path difference is a whole number of wavelengths.

At perpendicular incidence the first order for red is $\sin\theta = \tfrac{650 \cdot 10^{-9}\,\text{m}}{1.6 \cdot 10^{-6}\,\text{m}} = 0.41$, that is $\theta \approx 24^\circ$, and for violet $\sin\theta = \tfrac{400 \cdot 10^{-9}\,\text{m}}{1.6 \cdot 10^{-6}\,\text{m}} = 0.25$, that is $\theta \approx 14.5^\circ$. So red deviates most, the opposite of a drop and a prism, which shows that the colours arise in a different way.

As a whole the guest's claim is wrong. It holds only for the rainbow. The colours of the bubble arise from the interference of the reflections from the two surfaces of the film, and the colours of the CD from the interference of the reflections from many tracks, and no refraction is needed in them.

### Yleisiä virheitä
- In part a it is said that red refracts most because its wavelength is the longest; in water violet refracts most.
- In part b the colours are explained by the dye of the soap or by refraction, or the inversion on reflection is forgotten, so that the thinnest spot is claimed to be bright.
- In part c the angle is calculated without the inverse sine, or violet is said to deviate most in a grating.

## fy9-magnetismi-valo-s5

### a)
**Given:** the grating has $N = 600$ lines per millimetre, $L = 80.0\,\text{cm}$, $x_1 = 27.0\,\text{cm}$, $x_2 = 66.4\,\text{cm}$
**Find:** the wavelength $\lambda$ of the laser from each maximum
**Principle:** The maxima of a grating lie in the directions for which $d\sin\theta = k\lambda$, and the grating constant is the line spacing (chapter *Interference and diffraction of light*). The angle is obtained from the right triangle at the screen, $\tan\theta = \tfrac{x}{L}$. The sine and the tangent are almost equal only at small angles, so the angle is calculated first from the tangent and only then its sine.
**Formula:** $d = \dfrac{1}{N}$, where $N$ is the number of lines per unit length, $\theta_k = \tan^{-1}\dfrac{x_k}{L}$ and $\lambda = \dfrac{d\sin\theta_k}{k}$, that is $\lambda = \dfrac{1}{kN}\sin\left(\tan^{-1}\dfrac{x_k}{L}\right)$
**Conversions:** $d = \dfrac{1\,\text{mm}}{600} = \dfrac{1 \cdot 10^{-3}\,\text{m}}{600} = 1.667 \cdot 10^{-6}\,\text{m}$; in the ratio of the distances the units cancel, and finally $1\,\text{m} = 10^9\,\text{nm}$.
**Substitution:** $\tan\theta_1 = \dfrac{27.0\,\text{cm}}{80.0\,\text{cm}} = 0.3375$, so $\theta_1 = 18.65^\circ$ and $\lambda = 1.667 \cdot 10^{-6}\,\text{m} \cdot \sin 18.65^\circ = 1.667 \cdot 10^{-6}\,\text{m} \cdot 0.3198 = 533.0\,\text{nm}$. $\tan\theta_2 = \dfrac{66.4\,\text{cm}}{80.0\,\text{cm}} = 0.830$, so $\theta_2 = 39.69^\circ$ and $\lambda = \dfrac{1.667 \cdot 10^{-6}\,\text{m} \cdot 0.6386}{2} = 532.2\,\text{nm}$
**Answer:** From the first order $\lambda \approx 533\,\text{nm}$ and from the second $\lambda \approx 532\,\text{nm}$, three significant figures like the distances.
**Reasonableness:** Both orders give the same result, and it is the wavelength of green light, as the colour of the laser shows. The angle $\theta_2 \approx 40^\circ$ is so large that $\sin\theta_2 = 0.64$ and $\tan\theta_2 = 0.83$ differ clearly.

### b)
**Find:** whether the group's conclusions are justified
**Principle:** The small-angle assumption $\sin\theta \approx \tfrac{x}{L}$ holds only at small angles. The result is compared with the manufacturer's value using the uncertainty, and the number of maxima is limited by the condition $k\lambda < d$ (chapters *Interference and diffraction of light* and *Measuring and the reliability of a measurement*).
**Model answer:** Neither conclusion is justified. The mistake is in the method of calculation, not in the laser. The small-angle assumption gives from the first order $\tfrac{1.667\,\mu\text{m} \cdot 0.270\,\text{m}}{0.800\,\text{m}} \approx 562\,\text{nm}$, about $6\,\%$ too much, and from the second $692\,\text{nm}$, about $30\,\%$ too much, because the difference between the tangent and the sine grows as the angle grows. Calculated correctly, the result is $532$–$533\,\text{nm}$.

If the distances are known to about $0.3\,\text{cm}$, the extreme values for the second order give about $530$–$535\,\text{nm}$, so the result agrees with the manufacturer's value $532\,\text{nm}$. In addition, the laser looked green, which already rules out red light.

The third order exists, because $$
\begin{aligned}
&3\lambda \\
&= 1.60\,\mu\text{m} \\
&< d \\
&= 1.667\,\mu\text{m}
\end{aligned}
$$, but $\sin\theta_3 = 0.958$, $\theta_3 \approx 73^\circ$ and the maximum is $x_3 = 0.800\,\text{m} \cdot \tan 73.3^\circ \approx 2.7\,\text{m}$ from the central maximum. It is probably beyond the edge of the wall or so faint that it was not noticed. So the grating is not faulty.

### c)
**Find:** how the measurement can be improved
**Principle:** The relative uncertainty decreases when the measured distance is large compared with the uncertainty of reading it. Systematic errors, such as a crooked set-up, are removed by the measuring method, and the result is given with its uncertainty (chapters *Measuring and the reliability of a measurement* and *Your own experimental investigation: planning, carrying out and reporting*).
**Model answer:** Measure the distance between the maxima $+k$ and $-k$ on both sides of the central maximum and halve it. Measuring the gap between two light spots is more precise than estimating the centre of the central maximum, and if the distances to the two sides are equal, the beam hits the grating perpendicularly.

Use the second order, whose $x$ is large, or increase the distance $L$, so that the reading uncertainty of about $0.3\,\text{cm}$ is a small part of the measured distance. Estimate $\Delta x$ and $\Delta L$, calculate the wavelength with their extreme values and give the result in the form $\lambda \pm \Delta\lambda$, for example $(532 \pm 3)\,\text{nm}$, so that it can be compared with the manufacturer's value.

Repeat the measurement, preferably with readings by different people, and use the tangent in the calculation instead of the small-angle assumption. Safety: do not look into the laser beam, do not point it at anyone's eyes, and do not leave reflecting objects in the path of the beam.

### Yleisiä virheitä
- In part a $\sin\theta = \tfrac{x}{L}$ is used, or $\sin\theta = \tfrac{x}{\sqrt{x^2 + L^2}}$ while forgetting to divide by the order.
- In part a the grating constant is taken as $600\,\text{mm}$ or $\tfrac{1}{600}\,\text{m}$.
- In part b the conclusion is accepted because the calculated number “looks red”, or the uncertainty is not compared with the difference.
- In part c only repetitions are suggested; they do not remove the systematic error of the calculation method.

## fy9-magnetismi-valo-s6

### a)
**Given:** magnetic flux density $B = 1.20\,\text{T}$, mass of the proton $m = 1.673 \cdot 10^{-27}\,\text{kg}$ and charge $q = 1.602 \cdot 10^{-19}\,\text{C}$; velocity perpendicular to the field
**Find:** a proof that the period of revolution does not depend on the speed, and the frequency $f$ of the voltage
**Principle:** The magnetic force $qvB$ is perpendicular to the velocity, so inside an electrode the proton is in uniform circular motion, and the force is its centripetal force (chapters *Charged particle in electric and magnetic fields* and *Centripetal acceleration and the equation of motion in a circle*). In one revolution the proton travels the circumference of the circle, $2\pi r$ (chapter *Moving in a circle: period and speed*). The direction of the voltage must change every half revolution, when the proton crosses the gap, so the frequency of the voltage is the same as the frequency of revolution.
**Formula:** $qvB = \dfrac{mv^2}{r}$, so $r = \dfrac{mv}{qB}$, and $T = \dfrac{2\pi r}{v} = \dfrac{2\pi m}{qB}$; the speed cancels, and $f = \dfrac{1}{T} = \dfrac{qB}{2\pi m}$
**Conversions:** The quantities are in base units; finally $1\,\text{MHz} = 10^6\,\text{Hz}$.
**Substitution:** $$
\begin{aligned}
T &= \dfrac{2\pi \cdot 1.673 \cdot 10^{-27}\,\text{kg}}{1.602 \cdot 10^{-19}\,\text{C} \cdot 1.20\,\text{T}} \\
&= 5.468 \cdot 10^{-8}\,\text{s}
\end{aligned}
$$, so $f = \dfrac{1}{5.468 \cdot 10^{-8}\,\text{s}} = 1.829 \cdot 10^{7}\,\text{Hz} = 18.29\,\text{MHz}$
**Answer:** The period of revolution $T = \tfrac{2\pi m}{qB}$ depends neither on the speed nor on the radius: a faster proton goes round a larger circle in the same time. The voltage must alternate at the frequency $f \approx 18.3\,\text{MHz}$, three significant figures like the magnetic flux density $1.20\,\text{T}$.
**Reasonableness:** Units: $\tfrac{\text{kg}}{\text{C} \cdot \text{T}} = \tfrac{\text{kg}}{\text{C} \cdot \tfrac{\text{N}}{\text{A} \cdot \text{m}}} = \tfrac{\text{kg} \cdot \text{m}}{\text{N} \cdot \text{s}} = \text{s}$. The frequency is in the radio-frequency range, as for the accelerating voltages of cyclotrons.

### b)
**Given:** kinetic energy $E_\text{k} = 8.0\,\text{MeV}$, $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$, $m$, $q$ and $B$ as in part a
**Find:** the speed $v$ of the proton and the radius $r$ of its path when it comes out
**Principle:** In classical mechanics the kinetic energy is $\tfrac12 mv^2$. The radius of the path is obtained from the equation of the centripetal force as in part a (chapter *Charged particle in electric and magnetic fields*). The condition is met if the speed stays clearly smaller than the speed of light.
**Formula:** $v = \sqrt{\dfrac{2E_\text{k}}{m}}$ and $r = \dfrac{mv}{qB}$
**Conversions:** $8.0\,\text{MeV} = 8.0 \cdot 10^6 \cdot 1.602 \cdot 10^{-19}\,\text{J} = 1.282 \cdot 10^{-12}\,\text{J}$
**Substitution:** $v = \sqrt{\dfrac{2 \cdot 1.282 \cdot 10^{-12}\,\text{J}}{1.673 \cdot 10^{-27}\,\text{kg}}} = 3.914 \cdot 10^{7}\,\text{m/s}$ and $r = \dfrac{1.673 \cdot 10^{-27}\,\text{kg} \cdot 3.914 \cdot 10^{7}\,\text{m/s}}{1.602 \cdot 10^{-19}\,\text{C} \cdot 1.20\,\text{T}} = 0.3406\,\text{m}$
**Answer:** The speed of the proton is $v \approx 3.9 \cdot 10^7\,\text{m/s}$ and the radius of its path $r \approx 0.34\,\text{m}$, two significant figures like the energy $8.0\,\text{MeV}$.
**Reasonableness:** $\tfrac{v}{c} = \tfrac{3.914 \cdot 10^7\,\text{m/s}}{3.00 \cdot 10^8\,\text{m/s}} \approx 0.13$, under a fifth, so by the condition of the problem the classical model is sufficient. An electrode diameter of about $70\,\text{cm}$ suits a hospital device.

### c)
**Given:** gap voltage $U = 50\,\text{kV}$ per crossing, two crossings per revolution, $E_\text{k} = 8.0\,\text{MeV}$, $T = 5.468 \cdot 10^{-8}\,\text{s}$ (part a)
**Find:** the number of revolutions $n$ and the duration $t$ of the acceleration
**Principle:** The magnetic force is perpendicular to the velocity, so it does no work and does not change the speed. Only the electric field of the gap does work: at each crossing the kinetic energy of the proton increases by $qU$ (chapter *Potential energy and potential in an electric field*). The proton crosses the gap twice per revolution, and the period of revolution stays the same throughout the acceleration (part a).
**Formula:** $n = \dfrac{E_\text{k}}{2qU}$ and $t = nT$
**Conversions:** The charge of the proton is the elementary charge, so $qU = 50\,\text{keV} = 0.050\,\text{MeV}$; finally $1\,\text{s} = 10^6\,\mu\text{s}$.
**Substitution:** $n = \dfrac{8.0\,\text{MeV}}{2 \cdot 0.050\,\text{MeV}} = 80$ and $t = 80 \cdot 5.468 \cdot 10^{-8}\,\text{s} = 4.37 \cdot 10^{-6}\,\text{s} = 4.37\,\mu\text{s}$
**Answer:** The proton makes about $80$ revolutions, and the acceleration lasts about $4.4\,\mu\text{s}$, two significant figures like the energy $8.0\,\text{MeV}$.
**Reasonableness:** Without the magnetic field the same energy would require a voltage of $8.0\,\text{MV}$; the cyclotron reaches it with a voltage of $50\,\text{kV}$ because the same gap is used $160$ times. The distance travelled is under $80 \cdot 2\pi \cdot 0.34\,\text{m} \approx 170\,\text{m}$, so the short time is plausible.

### d)
**Given:** $v = 3.914 \cdot 10^{7}\,\text{m/s}$ and $r = 0.3406\,\text{m}$ (part b)
**Find:** the acceleration $a$ and its direction when the proton comes out
**Principle:** Inside an electrode the proton is in uniform circular motion, so its acceleration is the centripetal acceleration, which points to the centre of the path (chapter *Centripetal acceleration and the equation of motion in a circle*). Newton's second law for the magnetic force gives the same.
**Formula:** $a_\text{n} = \dfrac{v^2}{r}$, and as a check $a = \dfrac{qvB}{m}$
**Conversions:** The quantities are in base units, so no conversions are needed.
**Substitution:** $a_\text{n} = \dfrac{(3.914 \cdot 10^{7}\,\text{m/s})^2}{0.3406\,\text{m}} = 4.498 \cdot 10^{15}\,\text{m/s}^2$
**Answer:** The acceleration is $a \approx 4.5 \cdot 10^{15}\,\text{m/s}^2$ and points to the centre of the path, two significant figures like the results of part b.
**Reasonableness:** $$
\begin{aligned}
\tfrac{qvB}{m} &= \tfrac{1.602 \cdot 10^{-19}\,\text{C} \cdot 3.914 \cdot 10^{7}\,\text{m/s} \cdot 1.20\,\text{T}}{1.673 \cdot 10^{-27}\,\text{kg}} \\
&\approx 4.5 \cdot 10^{15}\,\text{m/s}^2
\end{aligned}
$$, the same result. The acceleration is enormous because the mass of the proton is very small and the force about $7.5 \cdot 10^{-12}\,\text{N}$.

### Yleisiä virheitä
- In part a the period of revolution is calculated separately for some speed, and it is not stated that the speed cancels.
- In part b megaelectronvolts are not converted to joules, or the mass of the electron is used.
- In part c it is forgotten that the gap is crossed twice per revolution, which gives $160$ revolutions.
- In part d the acceleration is said to point in the direction of the velocity or to speed the proton up in the magnetic field.

### Hyväksytään myös
- In part a calculating the frequency directly from the expression $f = \tfrac{qB}{2\pi m}$.
- In part c the answer $n = 80$ without decimals, because the number of revolutions is a whole number.

## fy9-magnetismi-valo-s7

### a)
**Given:** from the source (CERN, checked 16 Nov 2026) the circumference of the LHC $l = 26\,659\,\text{m}$ and the number of turns $N = 11\,245$ in the time $t = 1\,\text{s}$; the speed of light $c = 2.99792458 \cdot 10^8\,\text{m/s}$
**Find:** the speed $v$ of the protons and its comparison with the speed of light
**Principle:** After the acceleration the protons go round the ring at constant speed, so the speed is the distance travelled divided by the time taken (chapter *Moving in a circle: period and speed*). In one turn a proton travels the circumference, so in one second it travels the distance $s = Nl$.
**Formula:** $v = \dfrac{s}{t} = \dfrac{Nl}{t}$
**Conversions:** The quantities are in base units, so no conversions are needed.
**Substitution:** $$
\begin{aligned}
v &= \dfrac{11\,245 \cdot 26\,659\,\text{m}}{1\,\text{s}} \\
&= 299\,780\,455\,\text{m/s} \\
&\approx 2.9978 \cdot 10^{8}\,\text{m/s}
\end{aligned}
$$
**Answer:** The speed of the protons is $v \approx 2.9978 \cdot 10^8\,\text{m/s}$, five significant figures like the figures of the source.

Comparison: $$
\begin{aligned}
\dfrac{v}{c} &= \dfrac{2.9978 \cdot 10^{8}\,\text{m/s}}{2.99792458 \cdot 10^{8}\,\text{m/s}} \\
&\approx 0.99996
\end{aligned}
$$ so the speed is practically the speed of light.

The calculated difference, about $12\,\text{km/s}$ or $0.004\,\%$, does not however tell how far the protons fall short of the speed of light. The figures of the source are rounded to whole metres and whole turns, and this rounding alone allows the speed the interval $2.9976 \cdot 10^8\,\text{m/s}$ … $2.9980 \cdot 10^8\,\text{m/s}$, which includes the speed of light.

From the source one can therefore conclude that the protons travel at the speed of light to the precision of these figures, but the real difference from it cannot be concluded. Because a proton has mass, its speed nevertheless always stays below the speed of light.
**Reasonableness:** Light travels about $300\,000\,\text{km}$ in a second, and a circumference of about $27\,\text{km}$ fits into this distance about $\tfrac{300\,000\,\text{km}}{27\,\text{km}} \approx 11\,000$ times. The $11\,245$ turns per second of the source agree with this.

### b)
**Given:** energy of one proton $E_1 = 6.8\,\text{TeV}$ (source, checked 16 Nov 2026), $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$
**Find:** the energy $E_1$ in joules
**Principle:** The electronvolt is a unit of energy: it is the energy that a charge of the size of the elementary charge gains across a voltage of one volt (chapter *Potential energy and potential in an electric field*). The prefix tera (T) means the factor $10^{12}$.
**Formula:** $E_1 = 6.8\,\text{TeV} = 6.8 \cdot 10^{12}\,\text{eV}$, and the unit $\text{eV}$ is replaced by $1.602 \cdot 10^{-19}\,\text{J}$
**Conversions:** $1\,\text{TeV} = 10^{12}\,\text{eV}$ and $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$
**Substitution:** $$
\begin{aligned}
E_1 &= 6.8 \cdot 10^{12} \cdot 1.602 \cdot 10^{-19}\,\text{J} \\
&= 1.0894 \cdot 10^{-6}\,\text{J}
\end{aligned}
$$
**Answer:** The energy of one proton is $E_1 \approx 1.1 \cdot 10^{-6}\,\text{J}$, or about $1.1\,\mu\text{J}$, two significant figures like the energy $6.8\,\text{TeV}$.
**Reasonableness:** On an everyday scale the energy is small: a $2\,\text{mg}$ mosquito at the speed $1\,\text{m/s}$ has the kinetic energy $\tfrac12 \cdot 2 \cdot 10^{-6}\,\text{kg} \cdot (1\,\text{m/s})^2 = 1 \cdot 10^{-6}\,\text{J}$. For a single proton it is enormous. If the speed were calculated from the classical kinetic energy $\tfrac12 mv^2$ with the proton mass $1.673 \cdot 10^{-27}\,\text{kg}$, the result would be $$
\begin{aligned}
v &= \sqrt{\dfrac{2 \cdot 1.0894 \cdot 10^{-6}\,\text{J}}{1.673 \cdot 10^{-27}\,\text{kg}}} \\
&\approx 3.6 \cdot 10^{10}\,\text{m/s}
\end{aligned}
$$ or about $120$ times the speed of light. The result is impossible and contradicts part a, so the classical expression for kinetic energy does not hold at energies this large: the energy grows although the speed stays below the speed of light.

### c)
**Given:** about $2500$ bunches in one beam and $1.6 \cdot 10^{11}$ protons in a bunch (source, checked 16 Nov 2026); energy of one proton $E_1 = 1.0894 \cdot 10^{-6}\,\text{J}$ (part b)
**Find:** the energy $E$ stored in one proton beam
**Principle:** The energy of the beam is the sum of the energies of its protons. All the protons have the same energy, so the sum is the number of protons $N$ times the energy of one proton. There are two beams in the ring; here the energy of one beam is calculated.
**Formula:** $E = NE_1$, where $N$ is the number of bunches times the number of protons in a bunch
**Conversions:** $1\,\text{MJ} = 10^6\,\text{J}$
**Substitution:** $N = 2500 \cdot 1.6 \cdot 10^{11}$, that is, $N = 4.0 \cdot 10^{14}$, so $$
\begin{aligned}
E &= 4.0 \cdot 10^{14} \cdot 1.0894 \cdot 10^{-6}\,\text{J} \\
&= 4.357 \cdot 10^{8}\,\text{J} \\
&= 435.7\,\text{MJ}
\end{aligned}
$$
**Answer:** The energy stored in one proton beam is $E \approx 4.4 \cdot 10^8\,\text{J} = 4.4 \cdot 10^2\,\text{MJ}$, two significant figures like the energy $6.8\,\text{TeV}$ and the number of protons $1.6 \cdot 10^{11}$.
**Reasonableness:** Order of magnitude: $4 \cdot 10^{14}$ protons, each with about $10^{-6}\,\text{J}$, give $4 \cdot 10^{8}\,\text{J}$. The total mass of the protons is only $4.0 \cdot 10^{14} \cdot 1.673 \cdot 10^{-27}\,\text{kg} \approx 6.7 \cdot 10^{-13}\,\text{kg}$, less than a nanogram, so the large energy comes from the energy of the protons and not from the amount of matter.

### d)
**Given:** mass of the car $m = 1500\,\text{kg}$ and speed $v = 100\,\text{km/h}$; energy of one beam $E = 4.357 \cdot 10^8\,\text{J}$ (part c)
**Find:** the kinetic energy $E_\text{k}$ of the car and the ratio $\tfrac{E}{E_\text{k}}$, that is, the kinetic energy of how many cars the energy of the beam corresponds to
**Principle:** The kinetic energy of a body in translational motion is $\tfrac12 mv^2$ (chapter *Kinetic energy, potential energy and mechanical energy*). The speed of the car is vanishingly small compared with the speed of light, so the classical expression fits the car, unlike the proton in part b.
**Formula:** $E_\text{k} = \tfrac12 mv^2$, and the number of cars is the ratio $\dfrac{E}{E_\text{k}}$
**Conversions:** $v = 100\,\text{km/h} = \dfrac{100 \cdot 1000\,\text{m}}{3600\,\text{s}} = 27.778\,\text{m/s}$
**Substitution:** $$
\begin{aligned}
E_\text{k} &= \tfrac12 \cdot 1500\,\text{kg} \cdot (27.778\,\text{m/s})^2 \\
&= 5.787 \cdot 10^{5}\,\text{J} \\
&= 0.5787\,\text{MJ}
\end{aligned}
$$ and $\dfrac{E}{E_\text{k}} = \dfrac{4.357 \cdot 10^{8}\,\text{J}}{5.787 \cdot 10^{5}\,\text{J}} = 753$
**Answer:** The kinetic energy of the car is $E_\text{k} \approx 0.579\,\text{MJ}$, three significant figures like the speed $100\,\text{km/h}$. The energy of one proton beam corresponds to the kinetic energy of about $750$ such cars, two significant figures like the energy of the beam.
**Reasonableness:** Units: $\text{kg} \cdot \left(\tfrac{\text{m}}{\text{s}}\right)^2 = \text{N} \cdot \text{m} = \text{J}$. The kinetic energy of a car at highway speed is of the order of half a megajoule, so a beam of hundreds of megajoules corresponds to hundreds of cars. So much energy in less than a nanogram of matter explains why the beam must be steered precisely: if it hit the structures of the machine, the energy would turn into their internal energy in an instant.

### e)
**Find:** the role of the magnetic fields and of superconductivity in the operation of the LHC
**Principle:** A charged particle moving in a magnetic field experiences a magnetic force that is perpendicular to the velocity of the particle (chapter *Charged particle in electric and magnetic fields*). A force perpendicular to the direction of motion does no work. The magnetic flux density of a coil is proportional to the current in the coil (chapter *Magnetic field of a wire and a coil*), and in a conductor of resistance $R$ electrical energy turns into internal energy at the rate $P = RI^2$ (chapter *Electric power and the heating of a resistor*).
**Model answer:** According to the source (checked 16 Nov 2026) the $1232$ dipole magnets of the LHC bend the paths of the beams and the $392$ quadrupole magnets focus the beams, the magnets are cooled with superfluid helium to the temperature $1.9\,\text{K}$, and the protons are accelerated in accelerating cavities.

The magnetic force is perpendicular to the velocity of the proton, so it changes only the direction of the velocity: in the field of the dipole magnets the path of a proton, which would otherwise go straight on, bends into an arc of a circle, and the proton stays in the ring. The field of the quadrupole magnets steers protons drifting towards the edges back towards the centre of the beam, so the beam stays narrow.

Because the force is perpendicular to the direction of motion, it does no work, and the magnetic field therefore does not increase the energy of the proton. The energy comes from the electric field of the accelerating cavities, which exerts a force on the proton in the direction of its motion and does work on every turn.

The larger the energy of the proton, the stronger the field needed to keep it on the same path, and a strong field needs a very large current in the coil. In an ordinary conductor electrical energy would turn into internal energy at the rate $P = RI^2$, which grows as the square of the current: the coils would heat up, and the internal energy would have to be removed continuously by cooling.

At the temperature $1.9\,\text{K}$ the conductor of the coils is in the superconducting state, in which its resistance is zero. Then $RI^2 = 0$, and a large current flows in the coil with no power loss. Superconductivity thus makes the strong fields possible, and its price is cooling close to absolute zero.

The radius of the path cannot be calculated from the expression $r = \tfrac{mv}{qB}$ used in this course with the mass of the proton, because the protons travel at almost the speed of light and classical mechanics does not hold for them (part b).

### Yleisiä virheitä
- In part a it is concluded that the protons travel at exactly the speed of light or faster, or the calculated difference of $12\,\text{km/s}$ is presented as a precise result although the figures of the source are rounded.
- In part b the prefix tera is forgotten or replaced by mega, or one divides by the number $1.602 \cdot 10^{-19}$.
- In part c the energy of only one bunch is calculated, or the energy of both beams, about $870\,\text{MJ}$, although the energy of one beam is asked for.
- In part d the speed is not converted to the unit $\text{m/s}$, which gives a kinetic energy of $7.5\,\text{MJ}$ and only $58$ cars.
- In part e it is said that the magnetic field accelerates the protons or gives them energy, or that a superconductor by itself produces a field without a current.

### Hyväksytään myös
- In part a a comparison with the value $c = 3.00 \cdot 10^8\,\text{m/s}$, when it is stated that the figures are not enough to distinguish the speed from the speed of light and that a proton, which has mass, stays below it.
- In part b the answer $1.1\,\mu\text{J}$.
- In part c a calculation with the rounded value $1.1 \cdot 10^{-6}\,\text{J}$ of part b, which gives the same result $4.4 \cdot 10^8\,\text{J}$.
- In part d a calculation with rounded intermediate results, $\tfrac{4.4 \cdot 10^8\,\text{J}}{5.79 \cdot 10^5\,\text{J}} \approx 760$ cars.

## fy9-magnetismi-valo-s8

### a)
**Given:** a graph with $\sin\alpha_1$ on the vertical axis and $\sin\alpha_2$ on the horizontal axis and a fitted line; refractive index of air $n_1 = 1.00$
**Find:** the refractive index $n$ of acrylic
**Principle:** When light goes from air into acrylic, Snell's law is $n_1 \sin\alpha_1 = n \sin\alpha_2$ (chapter *Reflection and refraction of light*). With $n_1 = 1.00$, $\sin\alpha_1 = n \sin\alpha_2$, so the slope of the line in the $(\sin\alpha_2, \sin\alpha_1)$ graph is $n$. The slope is read from the fitted line, not from individual data points (chapter *Graphing and fitting a straight line*).
**Reading the graph:** Two points far apart are read from the line: $(0.30;\ 0.44)$ and $(0.60;\ 0.89)$.
**Formula:** $n = \dfrac{\Delta(\sin\alpha_1)}{\Delta(\sin\alpha_2)}$
**Conversions:** None needed: sines are dimensionless numbers.
**Substitution:** $$
\begin{aligned}
n &= \dfrac{0.89 - 0.44}{0.60 - 0.30} \\
&= \dfrac{0.45}{0.30} \\
&= 1.5
\end{aligned}
$$
**Answer:** $n = 1.5$ (no unit). The result has two significant figures, like the values read from the graph.
**Reasonableness:** The refractive index of acrylic is greater than $1$, as for all transparent materials, and about $1.5$ is the right size for ordinary acrylic or glass. Light entering acrylic bends towards the normal, so $\sin\alpha_2 < \sin\alpha_1$ and the slope of the line must be greater than $1$.

### b)
**Given:** $n = 1.5$ (part a), $c = 3.00 \cdot 10^8\,\text{m/s}$, thickness of the plate $d = 15\,\text{cm}$
**Find:** the speed $v$ of light in acrylic and the travel time $t$ through the plate
**Principle:** The refractive index of a material is the ratio of the speed of light in vacuum (air) to the speed in the material, $n = \dfrac{c}{v}$ (chapter *Reflection and refraction of light*). Light travelling perpendicular to the surface is not refracted, so it covers the distance $d$ at the constant speed $v$.
**Formula:** $v = \dfrac{c}{n}$ and $t = \dfrac{d}{v}$
**Conversions:** $d = 15\,\text{cm} = 0.15\,\text{m}$
**Substitution:** $$
\begin{aligned}
v &= \dfrac{3.00 \cdot 10^8\,\text{m/s}}{1.5} \\
&= 2.0 \cdot 10^8\,\text{m/s}
\end{aligned}
$$ and $$
\begin{aligned}
t &= \dfrac{0.15\,\text{m}}{2.0 \cdot 10^8\,\text{m/s}} \\
&= 7.5 \cdot 10^{-10}\,\text{s} \\
&= 0.75\,\text{ns}
\end{aligned}
$$
**Answer:** The speed of light in acrylic is $v = 2.0 \cdot 10^8\,\text{m/s}$ and the travel time through the plate is $t = 0.75\,\text{ns}$. The results have two significant figures, like the refractive index.
**Reasonableness:** The speed is one third lower than in air, and $n > 1$ means exactly that light travels more slowly in the material. In air the same distance takes $\dfrac{0.15\,\text{m}}{3.00 \cdot 10^8\,\text{m/s}} = 0.50\,\text{ns}$, so $0.75\,\text{ns}$ is reasonable.

### c)
**Given:** $n = 1.5$ (acrylic), refractive index of air $1.00$
**Find:** the critical angle $\alpha_\text{c}$ of total internal reflection when light goes from acrylic into air
**Principle:** Total internal reflection is possible only when light goes from a denser medium into a less dense one, here from acrylic into air. At the critical angle the angle of refraction is $90^\circ$ (chapter *Total internal reflection and optical fibre*), and Snell's law gives $n \sin\alpha_\text{c} = 1.00 \cdot \sin 90^\circ$.
**Formula:** $\sin\alpha_\text{c} = \dfrac{1.00}{n}$, so $\alpha_\text{c} = \arcsin\dfrac{1.00}{n}$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
\alpha_\text{c} &= \arcsin\dfrac{1.00}{1.5} \\
&= \arcsin 0.667 \\
&= 41.8^\circ
\end{aligned}
$$
**Answer:** The critical angle is $\alpha_\text{c} \approx 42^\circ$. The result has two significant figures, like the refractive index $1.5$. At larger angles of incidence the light is totally reflected.
**Reasonableness:** The critical angle is smaller than $90^\circ$, and the greater the refractive index, the smaller it is. For glass ($n \approx 1.5$) the familiar value is of the same size, about $42^\circ$.

### d)
**Find:** why the line should pass through the origin and why the refractive index is determined from the slope
**Principle:** The model is $\sin\alpha_1 = n \sin\alpha_2$ (chapter *Reflection and refraction of light*), and the data are fitted with a straight line (chapter *Graphing and fitting a straight line*).
**Model answer:** When the angle of incidence is zero, the light goes straight through without refraction, so the angle of refraction is also zero. Then $\sin\alpha_1 = 0$ and $\sin\alpha_2 = 0$, and the model gives a line through the point $(0;\ 0)$. The line in the graph passes almost through the origin, so the model fits the measurement.

A single data point contains the random error of reading the angles, and the points lie on both sides of the line. A line fitted to the whole data averages these errors, so its slope is more reliable than the quotient $\sin\alpha_1 : \sin\alpha_2$ of one point. The refractive index is a property of the material and does not depend on the angle of incidence, so all the points lie on the same line and the slope is the same for small and large angles.

### Yleisiä virheitä
- In part a the slope is calculated from the axes the wrong way round ($0.30 : 0.45$), which gives $0.67$, and the refractive index would be less than $1$.
- In part a the slope is read from data points and not from the fitted line, or neighbouring points are used, which increases the reading error.
- In part b the thickness $15\,\text{cm}$ is not converted to metres, or the speed is calculated as $n c = 4.5 \cdot 10^8\,\text{m/s}$, which is greater than the speed of light in air.
- In part c $\arcsin 1.5$ or $\arcsin\dfrac{n}{1.00}$ is calculated, which does not exist because a sine is at most $1$.
- In part d it is said that the line must pass through the origin "because the graph is a straight line", without the justification with the zero angle.

### Hyväksytään myös
- In part c the result $42^\circ$ or $41.8^\circ$, as long as it is calculated from the refractive index; with the refractive index $1.49$ the result is $42.2^\circ$.
- In part b the time given as $0.75 \cdot 10^{-9}\,\text{s}$.

## fy9-magnetismi-valo-s9

### a)
**Given:** number of turns $N = 120$; the turning points of the graph $(0\,\text{s};\ 5.0\,\text{mWb})$, $(0.40\,\text{s};\ -3.0\,\text{mWb})$, $(0.60\,\text{s};\ -3.0\,\text{mWb})$ and $(0.80\,\text{s};\ 0\,\text{mWb})$
**Find:** the magnitude of the induced voltage during $0$–$0.40\,\text{s}$ and during $0.60$–$0.80\,\text{s}$
**Principle:** When the flux through a coil changes, a voltage $e = -N\,\dfrac{\Delta\Phi}{\Delta t}$ is induced in the coil (chapter *Electromagnetic induction*). The graph is a straight line in both intervals, so the flux changes uniformly and the voltage is constant. The magnitude of the voltage is the change of flux divided by the time, multiplied by the number of turns.
**Reading the graph:** During $0$–$0.40\,\text{s}$ the flux changes from $5.0\,\text{mWb}$ to $-3.0\,\text{mWb}$, and during $0.60$–$0.80\,\text{s}$ from $-3.0\,\text{mWb}$ to $0\,\text{mWb}$.
**Formula:** $\lvert e \rvert = N\,\dfrac{\lvert \Delta\Phi \rvert}{\Delta t}$
**Conversions:** $1\,\text{mWb} = 10^{-3}\,\text{Wb}$, so $\lvert\Delta\Phi_1\rvert = 8.0\,\text{mWb} = 8.0 \cdot 10^{-3}\,\text{Wb}$ and $\lvert\Delta\Phi_3\rvert = 3.0 \cdot 10^{-3}\,\text{Wb}$.
**Substitution:** $$
\begin{aligned}
\lvert e_1 \rvert &= 120 \cdot \dfrac{8.0 \cdot 10^{-3}\,\text{Wb}}{0.40\,\text{s}} \\
&= 120 \cdot 0.020\,\text{V} \\
&= 2.4\,\text{V}
\end{aligned}
$$ and $$
\begin{aligned}
\lvert e_3 \rvert &= 120 \cdot \dfrac{\lvert\Delta\Phi_3\rvert}{0.20\,\text{s}} \\
&= 120 \cdot \dfrac{3.0 \cdot 10^{-3}\,\text{Wb}}{0.20\,\text{s}} \\
&= 120 \cdot 0.015\,\text{V} \\
&= 1.8\,\text{V}
\end{aligned}
$$
**Answer:** During $0$–$0.40\,\text{s}$ the voltage is $2.4\,\text{V}$ and during $0.60$–$0.80\,\text{s}$ it is $1.8\,\text{V}$. The results have two significant figures, like the flux values read from the graph.
**Reasonableness:** In the first interval the flux changes more ($8.0\,\text{mWb}$ compared with $3.0\,\text{mWb}$), but the time is also twice as long. The line in the graph is steeper in the first interval ($20\,\text{mWb/s}$ compared with $15\,\text{mWb/s}$), so the voltage must be greater: $2.4\,\text{V} > 1.8\,\text{V}$.

### b)
**Given:** the voltages $2.4\,\text{V}$ and $1.8\,\text{V}$ of part a, resistance of the circuit $R = 8.0\,\Omega$, intervals of $0.40\,\text{s}$ and $0.20\,\text{s}$, and the interval $0.40$–$0.60\,\text{s}$ during which the flux is constant
**Find:** the electrical energy $W$ converted into internal energy during the whole time $0$–$0.80\,\text{s}$
**Principle:** During $0.40$–$0.60\,\text{s}$ the flux is constant, so the voltage and the current are zero and no energy is converted. In the other intervals the voltage is constant, and the heating power of a resistance $R$ is $P = \dfrac{e^2}{R}$ (chapter *Electric power and the heating of a resistor*). Energy is power times time, $W = P\,\Delta t$.
**Formula:** $W = \dfrac{e_1^2}{R}\,\Delta t_1 + \dfrac{e_3^2}{R}\,\Delta t_3$
**Conversions:** None needed: the voltage is in volts, the resistance in ohms and the time in seconds, so the result is in joules.
**Substitution:** $$
\begin{aligned}
W &= \dfrac{(2.4\,\text{V})^2}{8.0\,\Omega} \cdot 0.40\,\text{s} \\
&+ \dfrac{(1.8\,\text{V})^2}{8.0\,\Omega} \cdot 0.20\,\text{s} \\
&= 0.72\,\text{W} \cdot 0.40\,\text{s} \\
&+ 0.41\,\text{W} \cdot 0.20\,\text{s} \\
&= 0.29\,\text{J} + 0.082\,\text{J} \\
&\approx 0.37\,\text{J}
\end{aligned}
$$
**Answer:** The energy converted into internal energy is $W \approx 0.37\,\text{J}$. The result has two significant figures, like the resistance $8.0\,\Omega$.
**Reasonableness:** The powers are below one watt ($0.72\,\text{W}$ and $0.41\,\text{W}$) and the time is less than a second, so the energy is less than a joule. Unit: $\dfrac{\text{V}^2}{\Omega}\,\text{s} = \text{W}\,\text{s} = \text{J}$.

### c)
**Find:** the direction of the induced current in the different intervals and the effect of the zero value of the flux
**Principle:** A voltage is induced only when the flux changes, and it depends on the rate of change of the flux (chapter *Electromagnetic induction*). By Lenz's law the magnetic field of the induced current opposes the change of the flux (chapter *Lenz's law and eddy currents*).
**Model answer:** During $0.40$–$0.60\,\text{s}$ the flux is constant, so the voltage and the current are zero.

During $0$–$0.40\,\text{s}$ the flux decreases. The induced current opposes the decrease, so its own magnetic field points in the positive direction of the flux, and the induced voltage is positive.

During $0.60$–$0.80\,\text{s}$ the flux increases towards zero. The induced current opposes the increase, so its field points in the negative direction, and the current flows in the opposite direction to that in the first interval ($e = -1.8\,\text{V}$).

The flux is zero at $t = \dfrac{5.0\,\text{mWb}}{20\,\text{mWb/s}} = 0.25\,\text{s}$. At that moment the rate of change of the flux is the same $-20\,\text{mWb/s}$ as before and after, and the induced voltage is still $2.4\,\text{V}$. The voltage depends on the rate of change of the flux, not on its value, so the direction of the current does not change although the sign of the flux does.

### Yleisiä virheitä
- In part a the change of flux is calculated as $5.0\,\text{mWb} - 3.0\,\text{mWb}$, or only the final value $3.0\,\text{mWb}$ is used, although the flux changes its sign; the correct change is $8.0\,\text{mWb}$.
- In part a $\text{mWb}$ is not converted to $\text{Wb}$, so the voltage comes out a thousand times too large ($2400\,\text{V}$ instead of $2.4\,\text{V}$).
- In part b the energy is calculated for the whole time with one voltage, or the interval $0.40$–$0.60\,\text{s}$ is included with a nonzero voltage.
- In part c it is said that the direction of the current changes when the flux is zero, or that the current is zero then; the current depends on the rate of change, not on the value of the flux.

### Hyväksytään myös
- In part b the power as $P = e I$ through the current $I = \dfrac{e}{R}$: $I_1 = 0.30\,\text{A}$ and $I_3 = 0.225\,\text{A}$ give the same result $0.37\,\text{J}$.

## fy9-magnetismi-valo-s10

### a)
**Given:** distance between the rails (length of the rod in the field) $l = 0.40\,\text{m}$, magnetic flux density $B = 0.25\,\text{T}$, speed $v = 1.6\,\text{m/s}$
**Find:** the voltage $e$ induced in the rod
**Principle:** When the rod moves, the area bounded by the rod, the rails and the resistor increases and the flux through the circuit changes, so a voltage is induced in the circuit (chapter *Electromagnetic induction*). The field is perpendicular to the plane of the circuit and the rod moves perpendicular to the field, so the rate of change of the flux is $B\,l\,v$.
**Formula:** $\Delta\Phi = B\,l\,\Delta x$, so $e = \dfrac{\Delta\Phi}{\Delta t} = B\,l\,\dfrac{\Delta x}{\Delta t} = B\,l\,v$
**Conversions:** None needed: all quantities are in SI units.
**Substitution:** $$
\begin{aligned}
e &= 0.25\,\text{T} \cdot 0.40\,\text{m} \cdot 1.6\,\text{m/s} \\
&= 0.16\,\text{V}
\end{aligned}
$$
**Answer:** The voltage induced in the rod is $e = 0.16\,\text{V}$. The result has two significant figures, like the given values.
**Reasonableness:** Unit: $\text{T}\,\text{m}\,\text{m/s} = \dfrac{\text{V}\,\text{s}}{\text{m}^2}\,\text{m}\,\dfrac{\text{m}}{\text{s}} = \text{V}$. The voltage is small because the speed and the field are small.

### b)
**Given:** the voltage of part a $e = 0.16\,\text{V}$, resistance $R = 0.50\,\Omega$, $l = 0.40\,\text{m}$, $B = 0.25\,\text{T}$, constant speed
**Find:** the current $I$ through the rod and the force $F$ that pulls the rod
**Principle:** The only resistance in the circuit is the resistor, so the current is obtained from Ohm's law. The magnetic field exerts a force on a rod carrying a current (chapter *Force on a current-carrying wire: the electric motor and the loudspeaker*). The speed is constant, so the sum of the forces on the rod is zero: the pulling force is equal in magnitude to the magnetic force and opposite in direction.
**Formula:** $I = \dfrac{e}{R}$ and $F = I\,l\,B$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
I &= \dfrac{0.16\,\text{V}}{0.50\,\Omega} \\
&= 0.32\,\text{A}
\end{aligned}
$$ and $$
\begin{aligned}
F &= 0.32\,\text{A} \cdot 0.40\,\text{m} \cdot 0.25\,\text{T} \\
&= 0.032\,\text{N}
\end{aligned}
$$
**Answer:** The current is $I = 0.32\,\text{A}$ and the pulling force $F = 0.032\,\text{N} = 32\,\text{mN}$, two significant figures.
**Reasonableness:** The force is small, about the weight of three grams, because the field and the current are small. Unit: $\text{A}\,\text{m}\,\text{T} = \text{N}$.

### c)
**Given:** $F = 0.032\,\text{N}$, $v = 1.6\,\text{m/s}$, $e = 0.16\,\text{V}$, $R = 0.50\,\Omega$
**Find:** the power $P_\text{mek}$ of the pulling force, the electric power $P_\text{sähkö}$ of the resistor and a comparison of them
**Principle:** The power of a force is force times speed. In the resistor electrical energy becomes internal energy at the power $\dfrac{e^2}{R}$ (chapter *Electric power and the heating of a resistor*). If energy is conserved, the powers must be equal.
**Formula:** $P_\text{mek} = F\,v$ and $P_\text{sähkö} = \dfrac{e^2}{R}$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
P_\text{mek} &= 0.032\,\text{N} \cdot 1.6\,\text{m/s} \\
&= 0.051\,\text{W}
\end{aligned}
$$ and $$
\begin{aligned}
P_\text{sähkö} &= \dfrac{(0.16\,\text{V})^2}{0.50\,\Omega} \\
&= 0.051\,\text{W}
\end{aligned}
$$
**Answer:** Both powers are $0.051\,\text{W}$ (two significant figures). The work done by the puller becomes internal energy in the resistor in its entirety, so energy is conserved.
**Reasonableness:** The powers are equal, as they must be by the conservation of energy. If the pulling force were smaller than the magnetic force, the rod would slow down.

### d)
**Find:** the direction of the induced current as seen from above and the direction of the magnetic force relative to the motion
**Principle:** Lenz's law: the magnetic field of the induced current opposes the change of the flux (chapter *Lenz's law and eddy currents*). The direction is obtained with the right-hand rule.
**Model answer:** When the rod moves away from the resistor, the area bounded by the rod, the rails and the resistor increases. The upward flux increases.

By Lenz's law the field of the induced current opposes the increase, so it must point downwards inside the circuit. By the right-hand rule the current circulates around such a field clockwise as seen from above.

The current in the rod is in the field, and a magnetic force acts on it. The force must oppose the motion: if the force pushed the rod in the direction of the motion, the rod would accelerate, the flux would change ever faster and the current would grow. Energy would be created from nothing. Because the force opposes the motion, the work of the puller is the energy that becomes internal energy in the resistor (part c).

### Yleisiä virheitä
- In part a the speed and the field are multiplied but the length $l$ of the rod is forgotten, so the unit is not the volt.
- In part b the magnetic force is calculated as $F = e\,B\,l$, or the voltage is used in place of the current; the current is obtained by dividing the voltage by the resistance.
- In part c the force and the power are compared, or the conclusion is left out; the equality of the powers follows from the conservation of energy.
- In part d the direction of the current is said to be anticlockwise because the change of the flux is confused with the direction of the flux: the flux points up and increases, so the field of the induced current points down.

### Hyväksytään myös
- In part c the electric power in the form $$
\begin{aligned}
P &= e\,I \\
&= 0.16\,\text{V} \cdot 0.32\,\text{A} \\
&= 0.051\,\text{W}
\end{aligned}
$$ or in the form $P = R\,I^2$.

## fy9-magnetismi-valo-s11

### a)
**Given:** drop heights $h = 0.050\,\text{m}$ and $h = 0.400\,\text{m}$, acceleration of free fall $g = 9.81\,\text{m/s}^2$
**Find:** the speed $v$ of the magnet at the upper edge of the coil from the smallest and the largest height
**Principle:** When air resistance is neglected, mechanical energy is conserved: the decrease of the potential energy of the magnet becomes kinetic energy (chapter *Kinetic energy, potential energy and mechanical energy*). Assumption: air resistance is negligible, so the drop is free fall.
**Formula:** $m g h = \tfrac12 m v^2$, so $v = \sqrt{2gh}$
**Conversions:** None needed: the heights are in metres.
**Substitution:** $$
\begin{aligned}
v_1 &= \sqrt{2 \cdot 9.81\,\text{m/s}^2 \cdot 0.050\,\text{m}} \\
&= 0.99\,\text{m/s}
\end{aligned}
$$ and $$
\begin{aligned}
v_6 &= \sqrt{2 \cdot 9.81\,\text{m/s}^2 \cdot 0.400\,\text{m}} \\
&= 2.8\,\text{m/s}
\end{aligned}
$$
**Answer:** The speed is $0.99\,\text{m/s}$ from the smallest height and $2.8\,\text{m/s}$ from the largest, two significant figures like the height $0.050\,\text{m}$. Assumption: air resistance is negligible.
**Reasonableness:** The height becomes eight times larger, so the speed grows by the factor $\sqrt{8} \approx 2.8$: $0.99 \cdot 2.8 \approx 2.8\,\text{m/s}$. Unit: $\sqrt{\text{m/s}^2 \cdot \text{m}} = \text{m/s}$.

### b)
**Given:** six pairs $(h_i,\ U_i)$ in the table, $g = 9.81\,\text{m/s}^2$
**Find:** the constant $k$ in the model $U_\text{max} = k\,v$
**Principle:** An induced voltage arises when the flux changes. When the magnet is not moving ($v = 0$), the flux does not change and there is no voltage, so the line must pass through the origin. Calculate the speeds from the conservation of energy and fit a line through the origin by the method of least squares; the constant is the slope of the line (chapter *Electromagnetic induction*).
**Formula:** $v_i = \sqrt{2 g h_i}$ and $k = \dfrac{\sum v_i U_i}{\sum v_i^2}$
**Conversions:** None needed.
**Substitution:** The speeds are $0.99$, $1.40$, $1.72$, $1.98$, $2.43$ and $2.80$ (in $\text{m/s}$). The sums: $$
\begin{aligned}
\sum v_i U_i &= 0.99 \cdot 0.42 \\
&\; + 1.40 \cdot 0.58 \\
&\; + 1.72 \cdot 0.72 \\
&\; + 1.98 \cdot 0.82 \\
&\; + 2.43 \cdot 0.98 \\
&\; + 2.80 \cdot 1.08 \\
&= 9.5\,\text{V}\,\text{m/s}
\end{aligned}
$$ and $$
\begin{aligned}
\sum v_i^2 &= 2g\,\sum h_i \\
&= 2 \cdot 9.81\,\text{m/s}^2 \cdot 1.20\,\text{m} \\
&= 23.5\,\text{m}^2/\text{s}^2
\end{aligned}
$$ so $$
\begin{aligned}
k &= \dfrac{9.5\,\text{V}\,\text{m/s}}{23.5\,\text{m}^2/\text{s}^2} \\
&\approx 0.40\,\text{V}\,\text{s/m}
\end{aligned}
$$
**Answer:** The constant is $k \approx 0.40\,\text{V}\,\text{s/m}$, two significant figures like the voltages.
**Reasonableness:** The individual ratios $\dfrac{U_i}{v_i}$ are $0.39$–$0.42\,\text{V}\,\text{s/m}$, so $k$ lies between them. Unit: $\text{V}/(\text{m/s}) = \text{V}\,\text{s/m}$.

### c)
**Given:** $N = 500$, $k \approx 0.403\,\text{V}\,\text{s/m}$, displacement $\Delta x = 1.0\,\text{cm}$
**Find:** the change $\Delta\Phi$ of the flux through one turn over the displacement $\Delta x$
**Principle:** The coil has $N$ turns, so $U = N\,\dfrac{\Delta\Phi}{\Delta t}$. Over a small displacement the change of the flux in time is $\dfrac{\Delta\Phi}{\Delta t} = \dfrac{\Delta\Phi}{\Delta x}\,v$, so $U_\text{max} = N\,\dfrac{\Delta\Phi}{\Delta x}\,v$, and comparison with the model $U_\text{max} = k\,v$ gives $k = N\,\dfrac{\Delta\Phi}{\Delta x}$. Assumption: the change of the flux per displacement is approximately constant over this short distance.
**Formula:** $\Delta\Phi = \dfrac{k\,\Delta x}{N}$
**Conversions:** $\Delta x = 1.0\,\text{cm} = 0.010\,\text{m}$.
**Substitution:** $$
\begin{aligned}
\Delta\Phi &= \dfrac{0.403\,\text{V}\,\text{s/m} \cdot 0.010\,\text{m}}{500} \\
&= 8.1 \cdot 10^{-6}\,\text{V}\,\text{s} \\
&= 8.1 \cdot 10^{-6}\,\text{Wb}
\end{aligned}
$$
**Answer:** The change of the flux is $\Delta\Phi \approx 8.1\,\mu\text{Wb}$, two significant figures.
**Reasonableness:** A small cylindrical magnet gives a flux through one turn whose order of magnitude is microwebers: the product of the field of the magnet ($\sim 0.1\,\text{T}$) and the area of the turn ($\sim 10^{-4}\,\text{m}^2$) is $\sim 10\,\mu\text{Wb}$. Unit: $\text{V}\,\text{s} = \text{Wb}$.

### d)
**Find:** the decrease of the ratio $U_\text{max}/v$, its cause, an improvement of the measurement and the validity of the model
**Principle:** Errors of a measurement are either random (scatter around the correct value) or systematic (a deviation in the same direction). The validity of a model is judged by the range over which it fits the data.
**Model answer:** The ratios $\dfrac{U_i}{v_i}$ are $0.42$, $0.41$, $0.42$, $0.41$, $0.40$ and $0.39\,\text{V}\,\text{s/m}$. They do not vary randomly but decrease at high speeds, so the deviation is systematic.

A possible cause is too sparse sampling by the data logger: when the magnet passes through the coil quickly, the voltage peak is narrow and a sample can miss it, so the measured peak value is too small. Other possible causes are air resistance (the real speed is smaller than $\sqrt{2gh}$) and eddy currents in the frame of the coil.

The measurement could be improved with denser sampling, by repeating each drop several times and by using more heights.

The model $U_\text{max} = k\,v$ is good at low speeds and the scatter is small, but at high speeds it is only approximate. The constant $k$ should not be used far outside the measured range.

### e)
**Given:** $h = 1.00\,\text{m}$, $k \approx 0.403\,\text{V}\,\text{s/m}$, $g = 9.81\,\text{m/s}^2$
**Find:** the voltage $U_\text{max}$ from a height of $1.00\,\text{m}$ and the reliability of the estimate
**Principle:** Use the fitted model $U_\text{max} = k\,v$ and the speed $v = \sqrt{2gh}$. The height is more than twice the largest measured height $0.400\,\text{m}$, so the estimate is an extrapolation.
**Formula:** $U_\text{max} = k\sqrt{2gh}$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
U_\text{max} &= 0.403\,\text{V}\,\text{s/m} \\
&\; \cdot \sqrt{2 \cdot 9.81\,\text{m/s}^2 \cdot 1.00\,\text{m}} \\
&= 0.403\,\text{V}\,\text{s/m} \cdot 4.43\,\text{m/s} \\
&= 1.8\,\text{V}
\end{aligned}
$$
**Answer:** The voltage is estimated to be $1.8\,\text{V}$, two significant figures. The estimate is unreliable: the height is far from the measured range, and a high speed reduced the measured ratio, so the real voltage is probably smaller than the estimate.
**Reasonableness:** The value continues the increasing trend of the data ($1.08\,\text{V}$ at the height $0.400\,\text{m}$) and is reasonable in its order of magnitude.

### Yleisiä virheitä
- In part a the formula $v = gt$ or $v = \sqrt{gh}$ is used; the correct formula follows from the conservation of energy, and the mass cancels.
- In part b a line with a free constant term is fitted, or the slope is calculated from only two points; $v = 0$ gives zero voltage, so the line must pass through the origin.
- In part c the change of the flux is calculated as $\Delta\Phi = k\,\Delta x$ without the number of turns $N$, so the result is $500$ times too large.
- In part d the deviation is explained only as "measurement error" or "inaccuracy" without stating that it is systematic and naming the cause.
- In part e the result is considered as reliable as a value within the data.

### Hyväksytään myös
- In part b the slope as the mean of the ratios $\dfrac{U_i}{v_i}$, $0.41\,\text{V}\,\text{s/m}$; the least-squares line through the origin gives $0.40\,\text{V}\,\text{s/m}$.
- In part d another plausible source of error (for example the magnet tilting in the coil), when its effect on the measured peak value is justified.

## fy9-magnetismi-valo-s12

### a)
**Given:** voltage of the plates $U = 900\,\text{V}$, separation $d = 2.0\,\text{cm}$, magnetic flux density $B_1 = 0.30\,\text{T}$
**Find:** the electric field strength $E$ and the speed $v$ that passes the selector
**Principle:** The field between the plates is uniform, so $E = U/d$ (chapter *Uniform electric field*). The electric force $qE$ and the magnetic force $qvB_1$ act on the ion in opposite directions (chapter *Charged particle in electric and magnetic fields*). The ion travels straight when the forces are equal in magnitude.
**Formula:** $E = \dfrac{U}{d}$ and $q E = q v B_1$, so $v = \dfrac{E}{B_1}$
**Conversions:** $d = 2.0\,\text{cm} = 0.020\,\text{m}$.
**Substitution:** $$
\begin{aligned}
E &= \dfrac{900\,\text{V}}{0.020\,\text{m}} \\
&= 4.5 \cdot 10^{4}\,\text{V/m} \\
&= 45\,\text{kV/m}
\end{aligned}
$$ and $$
\begin{aligned}
v &= \dfrac{4.5 \cdot 10^{4}\,\text{V/m}}{0.30\,\text{T}} \\
&= 1.5 \cdot 10^{5}\,\text{m/s}
\end{aligned}
$$
**Answer:** The electric field strength is $45\,\text{kV/m}$ and the speed that passes the selector is $1.5 \cdot 10^{5}\,\text{m/s}$ ($150\,\text{km/s}$). The results have two significant figures, like the given values. The speed does not depend on the mass or the charge of the ion.
**Reasonableness:** The speed is about $0.05\,\%$ of the speed of light, so classical calculation is valid. Unit: $\dfrac{\text{V/m}}{\text{T}} = \dfrac{\text{V}}{\text{m}} \cdot \dfrac{\text{m}^2}{\text{V}\,\text{s}} = \dfrac{\text{m}}{\text{s}}$.

### b)
**Given:** $v = 1.5 \cdot 10^{5}\,\text{m/s}$, $B_2 = 0.50\,\text{T}$, $m = 20\,\text{u}$, $q = e$
**Find:** the radius $r$ of the path
**Principle:** The ion moves along a circular path in the magnetic field because the magnetic force is perpendicular to the velocity and acts as a centripetal force (chapter *Charged particle in electric and magnetic fields*). Newton's second law gives $e v B_2 = \dfrac{m v^2}{r}$.
**Formula:** $r = \dfrac{m v}{e B_2}$
**Conversions:** $$
\begin{aligned}
m &= 20\,\text{u} \\
&= 20 \cdot 1.6605 \cdot 10^{-27}\,\text{kg} \\
&= 3.32 \cdot 10^{-26}\,\text{kg}
\end{aligned}
$$.
**Substitution:** $$
\begin{aligned}
r &= \dfrac{m v}{e B_2} \\
&= \dfrac{4.98 \cdot 10^{-21}\,\text{kg}\,\text{m/s}}{8.01 \cdot 10^{-20}\,\text{C}\,\text{T}} \\
&= 0.062\,\text{m} \\
&= 62\,\text{mm}
\end{aligned}
$$
**Answer:** The radius of the path is $r \approx 62\,\text{mm}$, two significant figures.
**Reasonableness:** The radius is of the size of a laboratory device (six centimetres). Unit: $\dfrac{\text{kg} \cdot \text{m/s}}{\text{C}\,\text{T}} = \dfrac{\text{N}\,\text{s}}{\text{A}\,\text{s}\,\text{T}} = \text{m}$.

### c)
**Given:** $r_{20} = 62.2\,\text{mm}$, $$
\begin{aligned}
m_{22} - m_{20} &= 2\,\text{u} \\
&= 3.32 \cdot 10^{-27}\,\text{kg}
\end{aligned}
$$, $v$, $B_2$ and $e$ as above
**Find:** the distance $\Delta x$ between the impact points of the isotopes
**Principle:** The ion hits the detector after a semicircle, so the distance of the impact point from the entry point is the diameter $2r$. The radius is directly proportional to the mass when the speed, the charge and the field are the same.
**Formula:** $\Delta x = 2 r_{22} - 2 r_{20} = \dfrac{2\,\Delta m\,v}{e B_2}$
**Conversions:** $2\,\text{u} = 2 \cdot 1.6605 \cdot 10^{-27}\,\text{kg} = 3.32 \cdot 10^{-27}\,\text{kg}$.
**Substitution:** $$
\begin{aligned}
\Delta x &= \dfrac{2\,\Delta m\,v}{e B_2} \\
&= \dfrac{9.96 \cdot 10^{-22}\,\text{kg}\,\text{m/s}}{8.01 \cdot 10^{-20}\,\text{C}\,\text{T}} \\
&= 0.012\,\text{m} \\
&= 12\,\text{mm}
\end{aligned}
$$
**Answer:** The impact points are $\Delta x \approx 12\,\text{mm}$ apart. The result has two significant figures.
**Reasonableness:** The mass of $^{22}\text{Ne}^+$ is $10\,\%$ greater than that of $^{20}\text{Ne}^+$, so the diameter $124\,\text{mm}$ increases by $10\,\%$, that is, by about $12\,\text{mm}$.

### d)
**Find:** the purpose of the velocity selector and the effect of leaving it out
**Principle:** The radius of the path is $r = \dfrac{m v}{e B_2}$, so it depends on both the mass and the speed (chapter *Charged particle in electric and magnetic fields*). In the velocity selector the electric and the magnetic force are opposite in direction.
**Model answer:** Besides the mass, the radius of the path depends on the speed. If the ions started with different speeds, even ions of the same isotope would hit different points, and a wide distribution would form on the detector, in which the peaks of $^{20}\text{Ne}^+$ and $^{22}\text{Ne}^+$ would overlap.

In the selector the electric force $qE$ and the magnetic force $qvB_1$ are opposite in direction. Only at the speed $v = E/B_1$ is the sum of the forces zero and the ion continues straight to the opening. A faster ion is deflected in the direction of the magnetic force and a slower one in the direction of the electric force, and neither gets through the opening. All the ions that get through therefore have the same speed, and the radius depends only on the mass.

### Yleisiä virheitä
- In part a the distance is not converted from centimetres to metres, so the electric field is a hundred times too small.
- In part b the number $20$ is used as the mass in kilograms, or the atomic mass unit is used without converting it to kilograms.
- In part c the difference $r_{22} - r_{20}$ is calculated instead of the difference of the diameters; the impact points are a diameter away from the entry point.
- In part d the selector is said to "slow down" the ions; it does not change the speed of the ions that get through, but lets through only one speed.

### Hyväksytään myös
- In part c separate calculation of $r_{22} = 68.4\,\text{mm}$ and $2(r_{22} - r_{20}) = 12.4\,\text{mm}$; the result is the same.

## fy9-magnetismi-valo-s13

### a)
**Given:** six pairs $(I_i,\ \Delta m_i)$ in the table
**Find:** the slope $k$ of the line $\Delta m = k\,I$
**Principle:** The force on the conductor is directly proportional to the current (chapter *Force on a current-carrying wire: the electric motor and the loudspeaker*), so the decrease of the reading is also proportional to the current. When $I = 0$ there is no force and the balance has been zeroed, so the line must pass through the origin. Fit a line through the origin by the method of least squares.
**Formula:** $k = \dfrac{\sum I_i\,\Delta m_i}{\sum I_i^2}$
**Conversions:** None needed: at first the calculation uses the units $\text{A}$ and $\text{g}$.
**Substitution:** $$
\begin{aligned}
\sum I_i\,\Delta m_i &= 0.50 \cdot 0.45 \\
&\; + 1.00 \cdot 0.92 \\
&\; + 1.50 \cdot 1.37 \\
&\; + 2.00 \cdot 1.84 \\
&\; + 2.50 \cdot 2.30 \\
&\; + 3.00 \cdot 2.72 \\
&= 20.8\,\text{A}\,\text{g}
\end{aligned}
$$ and $$
\begin{aligned}
\sum I_i^2 &= 0.25 + 1.00 + 2.25 \\
&\quad + 4.00 + 6.25 + 9.00 \\
&= 22.75\,\text{A}^2
\end{aligned}
$$ so $$
\begin{aligned}
k &= \dfrac{20.8\,\text{A}\,\text{g}}{22.75\,\text{A}^2} \\
&\approx 0.91\,\text{g/A}
\end{aligned}
$$
**Answer:** The slope is $k \approx 0.91\,\text{g/A}$, two significant figures like the readings. The points are close to the line and no systematic deviation is visible, so the scatter is small.
**Reasonableness:** The individual ratios $\dfrac{\Delta m_i}{I_i}$ are $0.90$–$0.92\,\text{g/A}$, so $k$ lies between them. Unit: mass divided by current is $\text{g/A}$.

### b)
**Given:** $k \approx 0.914\,\text{g/A}$, length of the conductor $l = 5.0\,\text{cm}$, $g = 9.81\,\text{m/s}^2$
**Find:** the magnetic flux density $B$
**Principle:** The magnet exerts on the conductor carrying a current a force $F = I\,l\,B$ (the field is perpendicular to the conductor). By Newton's third law the conductor exerts on the magnet a force of equal magnitude and opposite direction, which the balance registers as a change of the reading: $F = \Delta m\,g$.
**Formula:** $I\,l\,B = \Delta m\,g$, so $B = \dfrac{\Delta m}{I}\cdot\dfrac{g}{l} = \dfrac{k\,g}{l}$
**Conversions:** $k = 0.914\,\text{g/A} = 0.914 \cdot 10^{-3}\,\text{kg/A}$ and $l = 5.0\,\text{cm} = 0.050\,\text{m}$.
**Substitution:** $$
\begin{aligned}
B &= \dfrac{k\,g}{l} \\
&= \dfrac{8.97 \cdot 10^{-3}\,\text{kg}\,\text{m/(A}\,\text{s}^2\text{)}}{0.050\,\text{m}} \\
&= 0.179\,\text{T}
\end{aligned}
$$
**Answer:** The magnetic flux density is $B \approx 0.18\,\text{T}$, two significant figures.
**Reasonableness:** The result is of the order of magnitude of the field between the poles of a small permanent magnet ($0.1$–$0.5\,\text{T}$). Unit: $\dfrac{\text{kg}}{\text{A}} \cdot \dfrac{\text{m/s}^2}{\text{m}} = \dfrac{\text{N}}{\text{A}\,\text{m}} = \text{T}$.

### c)
**Find:** the direction of the current in the conductor
**Principle:** The direction of the force is obtained with the right-hand rule (chapter *Force on a current-carrying wire: the electric motor and the loudspeaker*): thumb in the direction of the current, index finger in the direction of the field, middle finger in the direction of the force. Newton's third law connects the reading of the balance with the force on the conductor.
**Model answer:** The reading of the balance decreases, so because of the current an upward force acts on the magnet. By Newton's third law an equally large downward force acts on the conductor.

The field points to the right and the force downwards. By the right-hand rule this requires the current to flow away from the viewer. Check: if the current were towards the viewer, the force would point upwards, a downward reaction force would act on the magnet and the reading would increase.

### d)
**Given:** $k \approx 0.914\,\text{g/A}$, extent of the field along the conductor $l = 4.6\,\text{cm}$
**Find:** the magnetic flux density again and the change compared with part b
**Principle:** The magnetic force acts only on the part of the conductor that is in the field, so the length that is in the field is used in the calculation.
**Formula:** $B = \dfrac{k\,g}{l}$
**Conversions:** $l = 4.6\,\text{cm} = 0.046\,\text{m}$, $k = 0.914 \cdot 10^{-3}\,\text{kg/A}$.
**Substitution:** $$
\begin{aligned}
B &= \dfrac{k\,g}{l} \\
&= \dfrac{8.97 \cdot 10^{-3}\,\text{kg}\,\text{m/(A}\,\text{s}^2\text{)}}{0.046\,\text{m}} \\
&= 0.195\,\text{T}
\end{aligned}
$$
**Answer:** The magnetic flux density is $B \approx 0.19\,\text{T}$ (more precisely $0.195\,\text{T}$). The result is about $9\,\%$ greater than in part b, because only the length that is in the field contributes to the force.
**Reasonableness:** The length becomes $\dfrac{4.6}{5.0} = 0.92$ times as large, so $B$ grows by the factor $\dfrac{1}{0.92} \approx 1.09$: $$
\begin{aligned}
&0.179\,\text{T} \cdot 1.09 \\
&\approx 0.195\,\text{T}
\end{aligned}
$$.

### Yleisiä virheitä
- In part a the slope is calculated from two measurement points, or a line with a free constant term is fitted, although $I = 0$ gives a change of zero.
- In part b grams are not converted to kilograms or centimetres to metres, so $B$ is wrong by a factor of a thousand or a hundred.
- In part c Newton's third law is forgotten and the direction is deduced directly from the decrease of the reading: the reading tells the force on the magnet, and the force on the conductor is its reaction force in the opposite direction.
- In part d the length is not changed, although the force acts only on the part that is in the field.

### Hyväksytään myös
- In part a the slope as the mean of the ratios $\dfrac{\Delta m_i}{I_i}$: $0.91\,\text{g/A}$.
- In part d the result $0.19\,\text{T}$ when $k = 0.91\,\text{g/A}$ is rounded first ($0.194\,\text{T}$).

## fy9-magnetismi-valo-s14

### a)
**Given:** peak-to-peak value $u_\text{pp} = 34.0\,\text{V}$, period $T = 8.00\,\text{ms}$
**Find:** the frequency $f$, the peak value $u_0$ and the effective value $U$
**Principle:** The frequency is the reciprocal of the period. A sine wave is symmetric about zero, so the peak value is half of the peak-to-peak value. The effective value of a sinusoidal voltage is the peak value divided by $\sqrt{2}$ (chapter *The generator and alternating current*).
**Formula:** $f = \dfrac{1}{T}$, $u_0 = \dfrac{u_\text{pp}}{2}$ and $U = \dfrac{u_0}{\sqrt{2}}$
**Conversions:** $T = 8.00\,\text{ms} = 8.00 \cdot 10^{-3}\,\text{s}$.
**Substitution:** $$
\begin{aligned}
f &= \dfrac{1}{8.00 \cdot 10^{-3}\,\text{s}} \\
&= 125\,\text{Hz}
\end{aligned}
$$ and $$
\begin{aligned}
u_0 &= \dfrac{34.0\,\text{V}}{2} = 17.0\,\text{V}
\end{aligned}
$$ and $$
\begin{aligned}
U &= \dfrac{17.0\,\text{V}}{\sqrt{2}} \\
&= 12.0\,\text{V}
\end{aligned}
$$
**Answer:** The frequency is $125\,\text{Hz}$, the peak value $17.0\,\text{V}$ and the effective value $12.0\,\text{V}$. All the results have three significant figures, like the values that were read, $34.0\,\text{V}$ and $8.00\,\text{ms}$.
**Reasonableness:** The frequency is in the audible range and greater than the $50\,\text{Hz}$ of the mains, because the period is shorter than $20\,\text{ms}$. The effective value is smaller than the peak value, as it should be ($12.0 < 17.0$).

### b)
**Given:** $R = 12\,\Omega$, $U = 12.0\,\text{V}$, $u_0 = 17.0\,\text{V}$
**Find:** the average power $P$ and the largest instantaneous power $P_\text{max}$
**Principle:** The power in a resistor is $\dfrac{u^2}{R}$. The average power is calculated with the effective value, because it corresponds to the same heating as a direct voltage $U$. The instantaneous power is at its largest when the voltage is at its peak value.
**Formula:** $P = \dfrac{U^2}{R}$ and $P_\text{max} = \dfrac{u_0^2}{R}$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
P &= \dfrac{(12.0\,\text{V})^2}{12\,\Omega} \\
&= 12\,\text{W}
\end{aligned}
$$ and $$
\begin{aligned}
P_\text{max} &= \dfrac{(17.0\,\text{V})^2}{12\,\Omega} \\
&= 24\,\text{W}
\end{aligned}
$$
**Answer:** The average power is $12\,\text{W}$ and the largest instantaneous power $24\,\text{W}$, two significant figures like the resistance.
**Reasonableness:** The largest power is twice the average power: $P_\text{max} = \dfrac{(\sqrt{2}\,U)^2}{R} = 2P$. The power is proportional to the square of the voltage, and $\sin^2$ varies between zero and one, so its mean is $\tfrac12$.

### c)
**Find:** why the effective value is not calculated as a mean, and what it means
**Principle:** The power of a resistor depends on the square of the voltage (chapter *Electric power and the heating of a resistor*), and an alternating voltage is alternately positive and negative (chapter *The generator and alternating current*).
**Model answer:** The mean of a sinusoidal voltage over one period is zero, because the positive and the negative halves cancel each other. The mean therefore tells nothing about the heating of the resistor, although the resistor is heated all the time.

The power depends on the square of the voltage, and a square is always positive regardless of the direction of the voltage. The effective value is obtained by taking the mean of the square of the voltage and its square root, and that is why $U = \dfrac{u_0}{\sqrt{2}}$ for a sinusoidal voltage.

The effective value is the magnitude of the direct voltage that would give the same resistor the same average power as the alternating voltage.

### d)
**Given:** effective voltage $U = 230\,\text{V}$, frequency $f = 50\,\text{Hz}$, time $t = 2.0\,\text{ms}$ from the zero crossing (voltage rising)
**Find:** the peak value $u_0$ and the instantaneous voltage $u$ at the moment $t$
**Principle:** The peak value of a sinusoidal voltage is $\sqrt{2}$ times the effective value. When the voltage is rising through zero at the moment $t = 0$, the instantaneous value is $u = u_0 \sin(2\pi f t)$ (chapter *The generator and alternating current*).
**Formula:** $u_0 = \sqrt{2}\,U$ and $u = u_0 \sin(2\pi f t)$
**Conversions:** $t = 2.0\,\text{ms} = 2.0 \cdot 10^{-3}\,\text{s}$. The angle is $2\pi f t = 2\pi \cdot 50\,\text{Hz} \cdot 2.0 \cdot 10^{-3}\,\text{s} = 0.63\,\text{rad}$, that is, $36^\circ$; the calculator is set to radians (or the angle is converted to degrees).
**Substitution:** $$
\begin{aligned}
u_0 &= \sqrt{2} \cdot 230\,\text{V} \\
&= 325\,\text{V}
\end{aligned}
$$ and $$
\begin{aligned}
u &= 325\,\text{V} \cdot \sin(0.63\,\text{rad}) \\
&= 325\,\text{V} \cdot 0.59 \\
&= 191\,\text{V}
\end{aligned}
$$
**Answer:** The peak value is $325\,\text{V}$ and the instantaneous voltage $191\,\text{V}$, three significant figures like the effective value $230\,\text{V}$.
**Reasonableness:** The time $2.0\,\text{ms}$ is a tenth of the period ($20\,\text{ms}$), so the angle is $36^\circ$ and the voltage is the fraction $\sin 36^\circ = 0.59$ of the peak value. The voltage is smaller than the peak value ($191\,\text{V} < 325\,\text{V}$) and still rising, because the angle $36^\circ$ is smaller than $90^\circ$.

### Yleisiä virheitä
- In part a the peak-to-peak value is taken as the peak value, so the effective value is too large by a factor of two ($24.0\,\text{V}$).
- In part b the average power is calculated with the peak value, or the largest power with the effective value; the average power belongs to the square of the effective value.
- In part c the mean is said to be zero, but it is concluded from this that the resistor is not heated; the power depends on the square of the voltage.
- In part d the calculator is in degrees when the angle is given in radians, or the other way round; this gives $$
\begin{aligned}
u &= 325\,\text{V} \sin(0.63) \\
&= 3.6\,\text{V}
\end{aligned}
$$ or another wrong value.

### Hyväksytään myös
- In part d the angle in degrees: $$
\begin{aligned}
&360^\circ \cdot 50\,\text{Hz} \cdot 0.0020\,\text{s} \\
&= 36^\circ
\end{aligned}
$$.

## fy9-magnetismi-valo-s15

### a)
**Given:** number of turns of the primary coil $N_1 = 4600$, primary voltage $U_1 = 230\,\text{V}$, secondary voltage $U_2 = 5.0\,\text{V}$
**Find:** the number of turns $N_2$ of the secondary coil
**Principle:** The same changing flux passes through the coils of a transformer, so the voltages are directly proportional to the numbers of turns (chapter *The transformer and the transmission of electrical energy*).
**Formula:** $\dfrac{U_2}{U_1} = \dfrac{N_2}{N_1}$, so $N_2 = N_1\,\dfrac{U_2}{U_1}$
**Conversions:** None needed: the voltages are in the same unit, and the unit cancels.
**Substitution:** $$
\begin{aligned}
N_2 &= 4600 \cdot \dfrac{5.0\,\text{V}}{230\,\text{V}} \\
&= 100
\end{aligned}
$$
**Answer:** The secondary coil has about $100$ turns. The number of turns is an integer, and the result has been calculated from a voltage with two significant figures.
**Reasonableness:** The voltage becomes $46$ times smaller ($230/5.0 = 46$), so there are $46$ times fewer turns: $4600/46 = 100$.

### b)
**Given:** $U_2 = 5.0\,\text{V}$, $I_2 = 2.0\,\text{A}$, $U_1 = 230\,\text{V}$, $I_1 = 0.052\,\text{A}$; the voltage and the current are in phase
**Find:** the output power $P_\text{anto}$ of the transformer and the efficiency $\eta$
**Principle:** When the voltage and the current are in phase, the average power of an alternating current is the product of the effective values (chapter *The generator and alternating current*). The efficiency is the quotient of the output power and the input power.
**Formula:** $P = U I$ and $\eta = \dfrac{P_\text{anto}}{P_\text{otto}}$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
P_\text{anto} &= 5.0\,\text{V} \cdot 2.0\,\text{A} \\
&= 10\,\text{W}
\end{aligned}
$$ and $$
\begin{aligned}
P_\text{otto} &= 230\,\text{V} \cdot 0.052\,\text{A} \\
&= 11.96\,\text{W}
\end{aligned}
$$ so $$
\begin{aligned}
\eta &= \dfrac{10\,\text{W}}{11.96\,\text{W}} \\
&= 0.84
\end{aligned}
$$
**Answer:** The output power is $10\,\text{W}$ and the efficiency $\eta \approx 84\,\%$, two significant figures like the current $0.052\,\text{A}$.
**Reasonableness:** The efficiency is below $100\,\%$, as it should be. About $2.0\,\text{W}$ of the input power becomes internal energy of the charger, which is transferred to the surroundings as heat; a charger in use is slightly warm, so the result fits.

### c)
**Find:** why a transformer works only with alternating current and what would happen with a direct voltage
**Principle:** An induced voltage arises only when the flux changes (chapter *Electromagnetic induction*). The operation of a transformer is based on the change of the current of the primary coil creating a changing flux (chapter *The transformer and the transmission of electrical energy*).
**Model answer:** When an alternating current flows in the primary coil, the magnetic flux in the core changes continuously, and the changing flux induces a voltage in the secondary coil. With a direct current the flux is constant, so no voltage is induced in the secondary coil.

With an alternating current a back voltage of its own is also induced in the primary coil, and it limits the current. With a direct voltage the flux does not change, there is no back voltage, and the current is limited only by the small resistance of the coil wire. The current would grow large, the coil would heat up, and the fuse would blow or the device would be damaged.

The core is made of thin iron sheets insulated from each other so that the eddy currents arising in the core and the losses they cause are smaller (chapter *Lenz's law and eddy currents*).

### d)
**Given:** $U_1 = 230\,\text{V}$, $I_1 = 0.052\,\text{A}$ (effective values), voltage and current in phase
**Find:** the peak values $u_0$ and $i_0$; a check of the average power
**Principle:** The peak value of a sinusoidal quantity is $\sqrt{2}$ times the effective value. In phase the instantaneous power is $p = u_0 i_0 \sin^2(\omega t)$. Because the mean of $\sin^2$ is $\tfrac12$, the average power is $\tfrac12 u_0 i_0$.
**Formula:** $u_0 = \sqrt{2}\,U_1$, $i_0 = \sqrt{2}\,I_1$ and $P = \tfrac12 u_0 i_0$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
u_0 &= \sqrt{2} \cdot 230\,\text{V} \\
&= 325\,\text{V}
\end{aligned}
$$ and $$
\begin{aligned}
i_0 &= \sqrt{2} \cdot 0.052\,\text{A} \\
&= 0.074\,\text{A}
\end{aligned}
$$ and $$
\begin{aligned}
P &= \tfrac12 \cdot 325\,\text{V} \cdot 0.074\,\text{A} \\
&= 12\,\text{W}
\end{aligned}
$$
**Answer:** The peak value of the primary voltage is $325\,\text{V}$ and that of the current $0.074\,\text{A}$ ($74\,\text{mA}$). The average power calculated from the peak values is $12\,\text{W}$, the same as the input power in part b. The result has been calculated from a current with two significant figures.
**Reasonableness:** $\tfrac12 u_0 i_0 = \tfrac12 \sqrt{2}\,U\,\sqrt{2}\,I = U I$, so the same result is necessary. Unit: $\text{V}\,\text{A} = \text{W}$.

### Yleisiä virheitä
- In part a the number of turns is calculated inversely as $N_2 = N_1 \cdot \dfrac{U_1}{U_2}$, which gives $211\,600$.
- In part b the efficiency is calculated as $\dfrac{I_1}{I_2}$ or as the ratio of the voltages; the efficiency is the ratio of the powers.
- In part c it is only said that a transformer "needs alternating current"; what is needed is a change of the flux and the induction it causes.
- In part d the average power is calculated as the product of the peak values $u_0 i_0 = 24\,\text{W}$ without the factor $\tfrac12$.

### Hyväksytään myös
- In part d the peak values with three significant figures, if the result is justified ($i_0 = 0.0735\,\text{A}$).
- In part c an explanation of the operation of the transformer purely through Faraday's law, when the change of the flux is mentioned.

## fy9-magnetismi-valo-s16

### a)
**Given:** distance $s = 1.00\,\text{m}$, $g = 9.81\,\text{m/s}^2$, measured time in the plastic tube $0.45\,\text{s}$
**Find:** the time $t$ of free fall and a comparison with the plastic tube
**Principle:** If only gravity acts on the magnet, it falls freely: uniformly accelerated motion with an initial speed of zero (chapter *Acceleration and uniformly accelerated motion*).
**Formula:** $s = \tfrac12 g t^2$, so $t = \sqrt{\dfrac{2s}{g}}$
**Conversions:** None needed.
**Substitution:** $$
\begin{aligned}
t &= \sqrt{\dfrac{2 \cdot 1.00\,\text{m}}{9.81\,\text{m/s}^2}} \\
&= 0.45\,\text{s}
\end{aligned}
$$
**Answer:** The time of free fall is $0.45\,\text{s}$, two significant figures like the measured time. It is the same as the measured time in the plastic tube, so the plastic tube does not affect the motion of the magnet. In the copper tube $6.8\,\text{s}$ is more than fifteen times as long, so the slowing is due to copper being a conducting material.
**Reasonableness:** Unit: $\sqrt{\text{m}/(\text{m/s}^2)} = \text{s}$. A drop of a metre takes less than a second, as experience says.

### b)
**Given:** $m = 12\,\text{g}$, $s = 1.00\,\text{m}$, $t = 6.8\,\text{s}$, speed almost constant
**Find:** the speed $v$ and the power $P$ at which the potential energy becomes internal energy
**Principle:** At constant speed the sum of the forces on the magnet is zero (Newton's first law), so the magnetic drag force is equal in magnitude to the weight $m g$. The power of gravity is force times speed, and at the same power the potential energy becomes internal energy in the tube.
**Formula:** $v = \dfrac{s}{t}$ and $P = m g v$
**Conversions:** $m = 12\,\text{g} = 0.012\,\text{kg}$ and $v$ is rounded only at the end.
**Substitution:** $$
\begin{aligned}
v &= \dfrac{1.00\,\text{m}}{6.8\,\text{s}} \\
&= 0.147\,\text{m/s}
\end{aligned}
$$ and $$
\begin{aligned}
P &= 0.012\,\text{kg} \cdot 9.81\,\text{m/s}^2 \\
&\;\cdot 0.147\,\text{m/s} \\
&= 0.0173\,\text{W} \\
&= 17\,\text{mW}
\end{aligned}
$$
**Answer:** The speed is $v \approx 0.15\,\text{m/s}$ and the power $P \approx 17\,\text{mW}$. The results have two significant figures, like the mass and the time.
**Reasonableness:** The speed is about $7\,\%$ of the average speed in free fall ($2.2\,\text{m/s}$), which corresponds to the ratio of the times $0.45/6.8$. The power is small because the magnet is light and the motion is slow. Unit: $\text{kg} \cdot \text{m/s}^2 \cdot \text{m/s} = \text{W}$.

### c)
**Find:** why the magnet falls slowly in the copper tube and what its potential energy becomes
**Principle:** A changing magnetic flux induces a voltage and eddy currents in a conducting material (chapter *Lenz's law and eddy currents*). By Lenz's law the induced current opposes the change of the flux.
**Model answer:** When the magnet falls, the magnetic flux through the copper rings of the tube changes: below the magnet the flux increases and above it decreases. The change of the flux induces a voltage in the copper, and because copper is a good conductor, eddy currents flow in the rings.

By Lenz's law the magnetic field of the eddy currents opposes the change of the flux. Below the magnet the field pushes the magnet upwards, and above it pulls the magnet upwards. The force opposes the fall and slows the magnet. The faster the magnet moves, the faster the flux changes, the greater the current and the greater the drag force. The magnet therefore reaches a constant speed at which the drag force is equal to the weight.

Potential energy is not lost. The eddy currents flow through the resistance of the copper, and electrical energy becomes internal energy. The copper tube warms up, and the internal energy is transferred to the surroundings as heat.

### d)
**Find:** the falling time in a slit tube and the effect of turning the magnet
**Principle:** An eddy current needs a closed path (chapter *Lenz's law and eddy currents*). Lenz's law opposes the change of the flux regardless of the direction of the field.
**Model answer:** A longitudinal slit stops the current from circulating all the way around the tube, but the eddy currents do not vanish. Above the magnet the current circulates one way and below it the opposite way, so the current can close along the edges of the slit. Its path becomes only a little longer, so the drag force decreases somewhat: the magnet falls faster than in the intact tube but clearly more slowly than in free fall.

If the magnet is turned the other way round, the flux changes at the same rate, only the direction of the field is the other. The direction of circulation of the induced current changes, but by Lenz's law its field still opposes the change of the flux, so the drag force and the falling time stay the same.

The prediction can be tested by measuring the falling time in the slit tube and comparing it with the times in the intact tube and the plastic tube.

### Yleisiä virheitä
- In part a the falling time is calculated with the formula $t = \sqrt{s/g}$ or $t = s/g$.
- In part b the mass is not converted to kilograms, so the power is a thousand times too large; or the power is calculated as the change of potential energy $mgh$ without dividing by the time.
- In part c it is said that the magnet is "attracted to the copper" or that copper is magnetic; copper is not magnetic, but a voltage is induced when the flux changes.
- In part c the energy is said to "disappear" or to "turn into heat"; correctly, it becomes internal energy, which is transferred to the surroundings as heat.
- In part d it is claimed that turning the magnet the other way round would speed up the fall, although Lenz's law opposes the change in both cases.

### Hyväksytään myös
- In part b the power through energy: $P = \dfrac{m g s}{t}$ gives the same result $0.017\,\text{W}$.

## fy7-4-L1-01
**Given:** length of the wire in the field $l = 0.40\,\text{m}$, current $I = 12\,\text{A}$, magnetic flux density $B = 0.050\,\text{T}$, wire perpendicular to the field, so $\alpha = 90^\circ$
**Find:** force $F$ on the wire in newtons
**Principle:** A magnetic field exerts a force on a current-carrying wire, because a magnetic force acts on the charges moving in the wire. The field is uniform and the wire is straight, so the formula $F = I l B \sin\alpha$ can be used for the whole piece of wire.
**Formula:** $F = I l B \sin\alpha$, and when $\alpha = 90^\circ$, $F = I l B$
**Conversions:** None needed: all quantities are in SI units, and $\text{A} \cdot \text{m} \cdot \text{T} = \text{N}$.
**Substitution:** $F = 12\,\text{A} \cdot 0.40\,\text{m} \cdot 0.050\,\text{T} = 0.24\,\text{N}$
**Answer:** $0.24\,\text{N}$, two significant figures like the data.
**Reasonableness:** The force is about the weight of a $25\,\text{g}$ object, which suits a laboratory magnet: the wire swings clearly, but the force is small. Doubling the current would double the force.

## fy7-4-L1-02
**Given:** $l = 15\,\text{cm}$, $I = 8.0\,\text{A}$, $B = 0.25\,\text{T}$, angle between the wire and the field $\alpha = 40^\circ$
**Find:** force $F$ on the piece of wire in newtons
**Principle:** The wire is oblique to the field, so only the component of the field perpendicular to the wire, $B \sin\alpha$, produces a force. The field is uniform, so the force is $F = I l B \sin\alpha$.
**Formula:** $F = I l B \sin\alpha$
**Conversions:** $$\begin{aligned} l &= 15\,\text{cm} \\ &= 15 \cdot 0.01\,\text{m} \\ &= 0.15\,\text{m} \end{aligned}$$
**Substitution:** $F = 8.0\,\text{A} \cdot 0.15\,\text{m} \cdot 0.25\,\text{T} \cdot \sin 40^\circ = 0.30\,\text{N} \cdot 0.6428 = 0.1928\,\text{N}$
**Answer:** $0.19\,\text{N}$, two significant figures like the data.
**Reasonableness:** For a perpendicular wire the force would be $0.30\,\text{N}$. For an oblique wire it must be smaller, and $\sin 40^\circ \approx 0.64$ reduces it to about two thirds. With the cosine the result would wrongly be $0.23\,\text{N}$.

## fy7-4-L1-03
**Given:** $l = 6.0\,\text{cm}$, $I = 4.5\,\text{A}$, $F = 27\,\text{mN}$, wire perpendicular to the field, so $\alpha = 90^\circ$
**Find:** magnetic flux density $B$ in teslas
**Principle:** The force that a field exerts on a straight current-carrying wire is $F = I l B \sin\alpha$. When the force, the current and the length are known, the magnitude of the field can be solved from the formula. A current balance is thus a way of measuring a magnetic field.
**Formula:** $F = I l B$, so $B = \dfrac{F}{I l}$
**Conversions:** $l = 6.0\,\text{cm} = 6.0 \cdot 0.01\,\text{m} = 0.060\,\text{m}$ and $F = 27\,\text{mN} = 27 \cdot 0.001\,\text{N} = 0.027\,\text{N}$
**Substitution:** $B = \dfrac{0.027\,\text{N}}{4.5\,\text{A} \cdot 0.060\,\text{m}} = \dfrac{0.027\,\text{N}}{0.27\,\text{A}\cdot\text{m}} = 0.10\,\text{T}$
**Answer:** $0.10\,\text{T}$, two significant figures like the data.
**Reasonableness:** Between the poles of a horseshoe magnet the field is typically from hundredths to tenths of a tesla, so $0.10\,\text{T}$ is plausible. Check: $$\begin{aligned} &4.5\,\text{A} \cdot 0.060\,\text{m} \cdot 0.10\,\text{T} \\ &= 0.027\,\text{N} \end{aligned}$$.

## fy7-4-L1-04
**Given:** $l = 100\,\text{m}$, $I = 200\,\text{A}$, the Earth's field $B = 53\,\mu\text{T}$, angle between the wire and the field $\alpha = 74^\circ$
**Find:** force $F$ that the Earth's magnetic field exerts on the piece of wire, in newtons
**Principle:** Over a region the length of the wire the Earth's magnetic field is practically uniform, so the force is $F = I l B \sin\alpha$. The wire runs north–south as shown by a compass, and the field points towards magnetic north at $74^\circ$ to the horizontal, so the angle between the wire and the field is $74^\circ$.
**Formula:** $F = I l B \sin\alpha$
**Conversions:** $B = 53\,\mu\text{T} = 53 \cdot 10^{-6}\,\text{T}$
**Substitution:** $$\begin{aligned} F &= 200\,\text{A} \cdot 100\,\text{m} \cdot 53 \cdot 10^{-6}\,\text{T} \\ &\cdot \sin 74^\circ \\ &= 1.06\,\text{N} \cdot 0.9613 \\ &= 1.0189\,\text{N} \end{aligned}$$
**Answer:** $1.0\,\text{N}$, two significant figures like the magnetic flux density $53\,\mu\text{T}$.
**Reasonableness:** The force is about the weight of a $100\,\text{g}$ object over the whole $100\,\text{m}$, which is negligible compared with the weight of the wire: a power line carrying $200\,\text{A}$ weighs about $1\,\text{kg}$ per metre, so $100\,\text{m}$ of wire weighs about $1000\,\text{N}$. The Earth's field is weak, so the result is as expected.

## fy7-4-L1-05
**Given:** $l = 5.0\,\text{cm}$, $B = 0.20\,\text{T}$, $F = 0.030\,\text{N}$, wire perpendicular to the field, so $\alpha = 90^\circ$
**Find:** current $I$ in the wire in amperes
**Principle:** The field exerts on a current-carrying wire a force $F = I l B \sin\alpha$, which is directly proportional to the current. When the force, the length and the field are known, the current can be solved.
**Formula:** $F = I l B$, so $I = \dfrac{F}{l B}$
**Conversions:** $l = 5.0\,\text{cm} = 5.0 \cdot 0.01\,\text{m} = 0.050\,\text{m}$
**Substitution:** $I = \dfrac{0.030\,\text{N}}{0.050\,\text{m} \cdot 0.20\,\text{T}} = \dfrac{0.030\,\text{N}}{0.010\,\text{T}\cdot\text{m}} = 3.0\,\text{A}$
**Answer:** $3.0\,\text{A}$, two significant figures like the data.
**Reasonableness:** A current of a few amperes is usual for a laboratory power supply. Units: $\tfrac{\text{N}}{\text{T}\cdot\text{m}} = \tfrac{\text{N}}{\frac{\text{N}}{\text{A}\cdot\text{m}}\cdot\text{m}} = \text{A}$.

## fy7-4-L1-06
**Find:** the direction of the force that the magnetic field exerts on the current-carrying wire when the field points north and the current flows east.
**Principle:** The force $\overline{F}$ is perpendicular to both the current and the magnetic field $\overline{B}$, and its direction is obtained with the right-hand rule: the thumb points in the direction of the current, the fingers in the direction of the field and the palm in the direction of the force.

The directions of the current and the field are perpendicular to each other, so the force is greatest and its direction is the third direction, perpendicular to both.
**Model answer:** The force points upwards. When the thumb points east and the fingers north, the palm points up. The force is not in the direction of the field or of the current, and it is not an attraction downwards like weight: it is perpendicular to both. If the current or the field were reversed, the force would point downwards.

## fy7-4-L1-07
**Given:** distance $r_1 = 4.0\,\text{cm}$, force $F_1 = 0.60\,\text{N}$, new distance $r_2 = 8.0\,\text{cm}$; the currents $I_1$ and $I_2$ and the length $l = 1.0\,\text{m}$ stay the same
**Find:** force $F_2$ in newtons at the new distance
**Principle:** The magnitude of the field of the other wire is $B_1 = \dfrac{\mu_0 I_1}{2\pi r}$, and it decreases as the distance increases. The force on the second wire is $F = I_2 l B_1$, so the force is inversely proportional to the distance when the currents and the length do not change.
**Formula:** $$\begin{aligned} F &= I_2 l B_1 \\ B_1 &= \dfrac{\mu_0 I_1}{2\pi r} \\ F &= \dfrac{\mu_0 I_1 I_2 l}{2\pi r} \\ F_1 r_1 &= F_2 r_2 \\ F_2 &= F_1 \cdot \dfrac{r_1}{r_2} \end{aligned}$$
**Conversions:** None needed: the distances are compared with each other, so the centimetres cancel.
**Substitution:** $F_2 = 0.60\,\text{N} \cdot \dfrac{4.0\,\text{cm}}{8.0\,\text{cm}} = 0.60\,\text{N} \cdot 0.50 = 0.30\,\text{N}$
**Answer:** $0.30\,\text{N}$, two significant figures like the data.
**Reasonableness:** The distance doubled, so the field and the force halved: $0.60\,\text{N} : 2 = 0.30\,\text{N}$. The force does not drop to a quarter, because it is inversely proportional to the distance, not to the square of the distance.

## fy7-4-L1-08
**Given:** angle $\alpha_1 = 20^\circ$, force $F_1 = 0.050\,\text{N}$, new angle $\alpha_2 = 40^\circ$; $I$, $l$ and $B$ stay the same
**Find:** force $F_2$ in newtons at the new angle
**Principle:** The force is $F = I l B \sin\alpha$, and $I$, $l$ and $B$ do not change, so the force is proportional to the sine of the angle, $\sin\alpha$, and not to the angle $\alpha$ itself. Doubling the angle therefore does not double the force.
**Formula:** $$\begin{aligned} F_1 &= I l B \sin\alpha_1 \\ F_2 &= I l B \sin\alpha_2 \\ \dfrac{F_2}{F_1} &= \dfrac{\sin\alpha_2}{\sin\alpha_1} \\ F_2 &= F_1 \cdot \dfrac{\sin\alpha_2}{\sin\alpha_1} \end{aligned}$$
**Conversions:** None needed: the force is in newtons, and the angles are given in degrees directly for the sine function.
**Substitution:** $F_2 = 0.050\,\text{N} \cdot \dfrac{\sin 40^\circ}{\sin 20^\circ} = 0.050\,\text{N} \cdot \dfrac{0.6428}{0.3420} = 0.09397\,\text{N}$
**Answer:** $0.094\,\text{N}$, two significant figures like the force $0.050\,\text{N}$.
**Reasonableness:** The force increases as the angle approaches $90^\circ$, but by less than a factor of two: $0.094\,\text{N} < 2 \cdot 0.050\,\text{N} = 0.100\,\text{N}$. The greatest possible force would be $$
\begin{aligned}
&0.050\,\text{N} : 0.3420 \\
&= 0.146\,\text{N}
\end{aligned}
$$, and $0.094\,\text{N}$ stays below it.

## fy7-4-L2-01
**Given:** currents of the wires $I_1 = I_2 = 10\,\text{A}$ in the same direction, distance $r = 5.0\,\text{mm}$, length of the parallel part $l = 0.80\,\text{m}$, $\mu_0 \approx 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$
**Find:** force $F$ between the wires in millinewtons
**Principle:** The magnetic field of wire $1$ circles around it, so at wire $2$ it is perpendicular to wire $2$. The field at wire $2$ is the same along the whole length, because the distance stays the same. A force $F = I_2 l B_1$ therefore acts on wire $2$. Currents in the same direction attract each other.
**Formula:** $B_1 = \dfrac{\mu_0 I_1}{2\pi r}$ and $F = I_2 l B_1$
**Conversions:** $r = 5.0\,\text{mm} = 5.0 \cdot 0.001\,\text{m} = 0.0050\,\text{m}$. Finally $1\,\text{mN} = 0.001\,\text{N}$.
**Substitution:** $B_1 = \dfrac{4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}} \cdot 10\,\text{A}}{2\pi \cdot 0.0050\,\text{m}} = 4.0 \cdot 10^{-4}\,\text{T}$ and $F = 10\,\text{A} \cdot 0.80\,\text{m} \cdot 4.0 \cdot 10^{-4}\,\text{T} = 0.0032\,\text{N} = 3.2\,\text{mN}$
**Answer:** $3.2\,\text{mN}$, two significant figures like the distance and the length. The wires attract each other.
**Reasonableness:** The field at wire $2$ is $B_1 = 4.0 \cdot 10^{-4}\,\text{T}$, less than a tenth of the field of a fridge magnet, so the force is small, about the weight of a $0.3\,\text{g}$ object. The force grows if the wires are brought closer together.

## fy7-4-L2-02
**Given:** length of the wire in the field $l = 4.0\,\text{cm}$, wire perpendicular to the field; in the graph the change $\Delta m$ of the balance reading as a function of the current $I$; $g = 9.81\,\text{m/s}^2$
**Find:** magnetic flux density $B$ in teslas
**Principle:** The field exerts on the wire a force $F = I l B$, and by Newton's third law the wire exerts an equal and opposite force on the magnet. The reading of the balance therefore changes: the change $\Delta m$ corresponds to a force $F = \Delta m \cdot g$. The line passes through the origin, because without current there is no force.
**Reading the graph:** The data points deviate slightly from the line because of measurement uncertainty, so we use the line fitted to the points, which smooths out the deviations. The line passes through the origin and the grid point ($5.0\,\text{A}$; $1.50\,\text{g}$).

We therefore read the current $I = 5.0\,\text{A}$ and the corresponding change $\Delta m = 1.50\,\text{g}$ from the line, not from a single data point: the last data point, $1.47\,\text{g}$, is slightly below the line.
**Formula:** $$\begin{aligned} F &= I l B \\ F &= \Delta m \cdot g \\ \Delta m \cdot g &= I l B \\ B &= \dfrac{\Delta m \cdot g}{I l} \end{aligned}$$
**Conversions:** $\Delta m = 1.50\,\text{g} = 1.50 \cdot 0.001\,\text{kg} = 0.00150\,\text{kg}$ and $l = 4.0\,\text{cm} = 4.0 \cdot 0.01\,\text{m} = 0.040\,\text{m}$
**Substitution:** $B = \dfrac{0.00150\,\text{kg} \cdot 9.81\,\text{m/s}^2}{5.0\,\text{A} \cdot 0.040\,\text{m}} = \dfrac{0.014715\,\text{N}}{0.20\,\text{A}\cdot\text{m}} = 0.0736\,\text{T}$
**Answer:** $0.074\,\text{T}$, two significant figures like the length $4.0\,\text{cm}$.
**Reasonableness:** The value is typical of a horseshoe magnet, of the order of a tenth of a tesla. Check with another point of the line: at $3.0\,\text{A}$ the line gives $0.90\,\text{g}$, and $$\begin{aligned} &0.00090\,\text{kg} \cdot 9.81\,\text{m/s}^2 \\ &: (3.0\,\text{A} \cdot 0.040\,\text{m}) \\ &= 0.074\,\text{T} \end{aligned}$$.

## fy7-4-L2-03
**Given:** $B = 0.40\,\text{T}$, $l = 0.50\,\text{m}$, $I = 5.0\,\text{A}$, $F = 0.50\,\text{N}$
**Find:** angle $\alpha$ between the wire and the field in degrees
**Principle:** The force depends on the angle between the wire and the field: $F = I l B \sin\alpha$. The greatest possible force, $I l B$, would be obtained with a perpendicular wire, so the ratio of the measured force to the greatest force gives the sine of the angle.
**Formula:** $F = I l B \sin\alpha$, so $\sin\alpha = \dfrac{F}{I l B}$ and $\alpha = \sin^{-1}\dfrac{F}{I l B}$
**Conversions:** None needed: the quantities are in SI units, and the expression for the sine has no unit.
**Substitution:** $\sin\alpha = \dfrac{0.50\,\text{N}}{5.0\,\text{A} \cdot 0.50\,\text{m} \cdot 0.40\,\text{T}} = \dfrac{0.50\,\text{N}}{1.0\,\text{N}} = 0.50$, so $\alpha = \sin^{-1} 0.50 = 30^\circ$
**Answer:** $30^\circ$, to two significant figures like the data.
**Reasonableness:** For a perpendicular wire the force would be $1.0\,\text{N}$. The measured force is half of that, and half of the greatest force is obtained at the angle $30^\circ$, because $\sin 30^\circ = 0.5$.

## fy7-4-L2-04
**Given:** distance between the rails, that is the part of the rod in the path of the current, $l = 8.0\,\text{cm}$, $B = 0.30\,\text{T}$ vertical, $I = 15\,\text{A}$, mass of the rod $m = 20\,\text{g}$, no friction
**Find:** acceleration $a$ of the rod in the unit $\text{m/s}^2$
**Principle:** The current flows through the rod from one rail to the other, so the $l = 8.0\,\text{cm}$ part of the rod is a current-carrying wire perpendicular to the vertical field.

The force $F = I l B$ is horizontal and along the rails. The weight and the normal force of the rails cancel each other and there is no friction, so by Newton's second law $F = m a$.
**Formula:** $$\begin{aligned} \Sigma F &= m a \\ \Sigma F &= I l B \\ I l B &= m a \\ a &= \dfrac{I l B}{m} \end{aligned}$$
**Conversions:** $l = 8.0\,\text{cm} = 8.0 \cdot 0.01\,\text{m} = 0.080\,\text{m}$ and $m = 20\,\text{g} = 20 \cdot 0.001\,\text{kg} = 0.020\,\text{kg}$
**Substitution:** $a = \dfrac{15\,\text{A} \cdot 0.080\,\text{m} \cdot 0.30\,\text{T}}{0.020\,\text{kg}} = \dfrac{0.36\,\text{N}}{0.020\,\text{kg}} = 18\,\text{m/s}^2$
**Answer:** $18\,\text{m/s}^2$, two significant figures like the data.
**Reasonableness:** The acceleration is almost twice the acceleration of free fall, which is plausible for a light rod acted on by a force equal to the weight of a $37\,\text{g}$ object. In reality friction would reduce the acceleration.

## fy7-4-L2-05
**Given:** the measurements of the table $(l;\ \Delta m)$: $(2.0\,\text{cm};\ 0.35\,\text{g})$, $(3.0\,\text{cm};\ 0.51\,\text{g})$, $(4.0\,\text{cm};\ 0.71\,\text{g})$, $(5.0\,\text{cm};\ 0.86\,\text{g})$ and $(6.0\,\text{cm};\ 1.04\,\text{g})$; current $I = 2.0\,\text{A}$, $g = 9.81\,\text{m/s}^2$
**Find:** the mean of the magnetic flux density $B_{\text{mean}}$ in teslas and the spread
**Principle:** When a current flows in the field, a force $F = I l B$ acts on the wire, and the balance measures it as a change in weight, $F = \Delta m \cdot g$. Each measurement gives its own value of $B$. The results are usually not exactly the same because of measurement uncertainty, so they are averaged.
**Formula:** $$\begin{aligned} F &= I l B \\ F &= \Delta m \cdot g \\ \Delta m \cdot g &= I l B \\ B &= \dfrac{\Delta m \cdot g}{I l} \end{aligned}$$
**Conversions:** $\Delta m$ from grams to kilograms and $l$ from centimetres to metres: for example $0.35\,\text{g} = 0.35 \cdot 10^{-3}\,\text{kg}$ and $2.0\,\text{cm} = 0.020\,\text{m}$.
**Substitution:** First row: $B = \dfrac{0.35 \cdot 10^{-3}\,\text{kg} \cdot 9.81\,\text{m/s}^2}{2.0\,\text{A} \cdot 0.020\,\text{m}} = 0.0858\,\text{T}$. The other rows give in the same way $0.0834\,\text{T}$, $0.0871\,\text{T}$, $0.0844\,\text{T}$ and $0.0850\,\text{T}$. The sum is $0.4257\,\text{T}$, so $B_{\text{mean}} = 0.4257\,\text{T} : 5 = 0.08513\,\text{T}$. The spread is $$\begin{aligned} &(0.0871\,\text{T} - 0.0834\,\text{T}) : 2 \\ &= 0.0018\,\text{T} \end{aligned}$$.
**Answer:** $B_{\text{mean}} = 0.085\,\text{T}$, two significant figures like the current and the lengths; the spread is approximately $0.002\,\text{T}$, so the result is $(0.085 \pm 0.002)\,\text{T}$. The spread is a simple estimate of the variation of the measurements, not the uncertainty of the mean.
**Reasonableness:** The length tripled ($2.0\,\text{cm} \to 6.0\,\text{cm}$) and the change in the reading grew $0.35\,\text{g} \to 1.04\,\text{g}$, that is, about threefold, as the formula $F = I l B$ predicts. The field is typical of a laboratory magnet, about a tenth of a tesla.

## fy7-4-L2-06
**Given:** length of the horizontal part of the wire $6.0\,\text{cm}$, length in the field $l = 2.5\,\text{cm}$, current $I = 3.0\,\text{A}$, change in the reading $\Delta m = 0.31\,\text{g}$, $g = 9.81\,\text{m/s}^2$
**Find:** a) the student's error; b) magnetic flux density $B$ in teslas
**Principle:** In the formula $F = I l B$ the length $l$ is only the length of the part of the wire that is in the field, because the field exerts a force only on that part.

The student used the length of the whole wire, $6.0\,\text{cm}$, although only $2.5\,\text{cm}$ is in the field. The divisor was therefore too large and $B$ too small.
**Formula:** $$\begin{aligned} F &= I l B \\ F &= \Delta m \cdot g \\ \Delta m \cdot g &= I l B \\ B &= \dfrac{\Delta m \cdot g}{I l} \end{aligned}$$
**Conversions:** $\Delta m = 0.31\,\text{g} = 0.31 \cdot 10^{-3}\,\text{kg}$ and $l = 2.5\,\text{cm} = 0.025\,\text{m}$
**Substitution:** $B = \dfrac{0.31 \cdot 10^{-3}\,\text{kg} \cdot 9.81\,\text{m/s}^2}{3.0\,\text{A} \cdot 0.025\,\text{m}} = \dfrac{3.041 \cdot 10^{-3}\,\text{N}}{0.075\,\text{A}\cdot\text{m}} = 0.04055\,\text{T}$
**Answer:** a) The student divided the force by the length of the whole wire, $6.0\,\text{cm}$, instead of the length in the field, $2.5\,\text{cm}$. b) $B = 0.041\,\text{T}$, two significant figures like the change in the reading $0.31\,\text{g}$.
**Reasonableness:** The student's result $0.017\,\text{T}$ relates to the correct one by the ratio $2.5 : 6.0 = 0.42$, and $0.041\,\text{T} \cdot 0.42 = 0.017\,\text{T}$, so the error explains exactly that difference. The correct value is larger, because the same force arises from a shorter wire only if the field is stronger.

## fy7-4-L2-07
**Given:** the points of the table $(I;\ F)$: $(0.20\,\text{A};\ 1.18\,\text{N})$, $(0.40\,\text{A};\ 2.27\,\text{N})$, $(0.60\,\text{A};\ 3.52\,\text{N})$, $(0.80\,\text{A};\ 4.58\,\text{N})$ and $(1.00\,\text{A};\ 5.83\,\text{N})$; $B = 1.1\,\text{T}$, field perpendicular to the wire
**Find:** total length $l$ of the wire in the coil in metres
**Principle:** In a radial field every part of the wire is perpendicular to the field, so the force is $F = I l B$ and $l$ is the length of the whole wire.

When $B$ and $l$ do not change, $F$ is directly proportional to the current $I$. The line passes through the origin, because without current there is no force on the coil.
**Reading the graph:** The points lie on a rising line with points on both sides of it. The fitted line passes through the origin and the point $(1.00\,\text{A};\ 5.8\,\text{N})$. The slope is read from the line, not from two adjacent data points.
**Formula:** $$\begin{aligned} F &= I l B \\ k &= \dfrac{F}{I} = B l \\ l &= \dfrac{k}{B} \end{aligned}$$
**Conversions:** None needed: $\text{N}/\text{A} = \text{T}\cdot\text{m}$, so $k : B$ is in metres.
**Substitution:** $k = \dfrac{5.8\,\text{N} - 0\,\text{N}}{1.00\,\text{A} - 0\,\text{A}} = 5.8\,\dfrac{\text{N}}{\text{A}}$ and $l = \dfrac{5.8\,\text{N/A}}{1.1\,\text{T}} = 5.27\,\text{m}$
**Answer:** $5.3\,\text{m}$, two significant figures like the field $1.1\,\text{T}$. Because the fit is done by eye, an answer of $5.1\text{–}5.5\,\text{m}$ is good.
**Reasonableness:** The wire of the coil is wound into many turns: if the radius of the coil is the same as in the example of the chapter, $1.3\,\text{cm}$, the length of one turn is $2\pi \cdot 0.013\,\text{m} = 0.082\,\text{m}$, so $5.3\,\text{m}$ corresponds to about $65$ turns, which is close to the number of turns of the loudspeaker coil in the chapter, $60$.

For example, with a current of $1.0\,\text{A}$ the force is $5.8\,\text{N}$, which is many times the weight of the cone.

## fy7-4-L3-01
**Given:** mass of the rod $m = 12\,\text{g}$, length in the field $l = 20\,\text{cm}$, $B = 0.25\,\text{T}$, rod perpendicular to the horizontal field; $g = 9.81\,\text{m/s}^2$
**Find:** current $I$ at which the wires go slack
**Principle:** The wires are slack when their tension is zero. Then only the weight, downwards, and the magnetic force act on the rod. The rod is at rest, so by Newton's first law the forces must cancel: the magnetic force must point upwards and equal the weight.

The field is horizontal and the rod is perpendicular to it, so the force $I l B$ is vertical; the direction of the current is chosen so that the force points upwards.
**Formula:** $$\begin{aligned} \Sigma F_y &= F_\text{m} - m g = 0 \\ F_\text{m} &= I l B \\ I l B &= m g \\ I &= \dfrac{m g}{l B} \end{aligned}$$
**Conversions:** $m = 12\,\text{g} = 12 \cdot 0.001\,\text{kg} = 0.012\,\text{kg}$ and $$\begin{aligned} l &= 20\,\text{cm} \\ &= 20 \cdot 0.01\,\text{m} \\ &= 0.20\,\text{m} \end{aligned}$$
**Substitution:** $I = \dfrac{0.012\,\text{kg} \cdot 9.81\,\text{m/s}^2}{0.20\,\text{m} \cdot 0.25\,\text{T}} = \dfrac{0.11772\,\text{N}}{0.050\,\text{T}\cdot\text{m}} = 2.354\,\text{A}$
**Answer:** $2.4\,\text{A}$, two significant figures like the data.
**Reasonableness:** A current of a few amperes is enough to support a light rod, which suits a laboratory experiment. If the direction of the current were reversed, the force would point downwards and the wires would tighten: the tension would then be twice the weight.

## fy7-4-L3-02
**Given:** distance between the busbars $r = 0.30\,\text{m}$, currents $I_1 = I_2 = 20\,\text{kA}$ in opposite directions, length considered $l = 1.0\,\text{m}$, $\mu_0 \approx 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$
**Find:** force $F$ on a $1.0\,\text{m}$ length of a busbar and its direction; the force is given as positive if the busbars attract each other and negative if they repel each other
**Principle:** Each busbar is in the magnetic field of the other. The field of one busbar at the other is perpendicular to it and the same along its whole length, so the force is $F = I_2 l B_1$. Currents in opposite directions repel each other, so the force pushes the busbars apart.
**Formula:** $B_1 = \dfrac{\mu_0 I_1}{2\pi r}$ and $F = I_2 l B_1$
**Conversions:** $I_1 = I_2 = 20\,\text{kA} = 20 \cdot 1000\,\text{A} = 20\,000\,\text{A}$
**Substitution:** $B_1 = \dfrac{4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}} \cdot 20\,000\,\text{A}}{2\pi \cdot 0.30\,\text{m}} = 0.013\,333\,\text{T}$ and $F = 20\,000\,\text{A} \cdot 1.0\,\text{m} \cdot 0.013\,333\,\text{T} = 266.7\,\text{N}$
**Answer:** The magnitude of the force is $270\,\text{N}$, two significant figures like the current and the distance. The busbars repel each other, so by the sign rule of the task the answer is $-270\,\text{N}$.
**Reasonableness:** The field at the other busbar is $B_1 = 0.013\,\text{T}$ and the current is very large, so the force per metre corresponds to the weight of a $27\,\text{kg}$ object. This is why the busbars of a substation are fixed firmly: a short circuit could otherwise bend them.

## fy7-4-L3-03
**Given:** length of the wire $l = 1.0\,\text{m}$, mass $m = 2.7\,\text{g}$, wire horizontal and east–west by the compass; the Earth's field $B = 53\,\mu\text{T}$ towards magnetic north and downwards at $74^\circ$ to the horizontal; $g = 9.81\,\text{m/s}^2$
**Find:** current $I$ in kiloamperes
**Principle:** Split the field into a horizontal and a vertical component. The wire runs east–west by the compass, so it is perpendicular to the horizontal component, which points to magnetic north, and also perpendicular to the vertical component.

The vertical component exerts on the wire a horizontal force, which does not support the wire. The horizontal component $B_\text{horizontal} = B \cos 74^\circ$ points to magnetic north, and by the right-hand rule a current flowing east experiences from it a vertical force upwards. The weight is balanced when this force equals the weight. The horizontal force caused by the vertical component is about $3.5$ times the weight, so the wire stays in place only if supports stop it from moving sideways.
**Formula:** $$\begin{aligned} \Sigma F_y &= F_\text{m} - m g = 0 \\ F_\text{m} &= I l B \cos 74^\circ \\ I l B \cos 74^\circ &= m g \\ I &= \dfrac{m g}{l B \cos 74^\circ} \end{aligned}$$
**Conversions:** $m = 2.7\,\text{g} = 2.7 \cdot 0.001\,\text{kg} = 0.0027\,\text{kg}$ and $B = 53\,\mu\text{T} = 53 \cdot 10^{-6}\,\text{T}$. Finally $1\,\text{kA} = 1000\,\text{A}$.
**Substitution:** $I = \dfrac{0.0027\,\text{kg} \cdot 9.81\,\text{m/s}^2}{1.0\,\text{m} \cdot 53 \cdot 10^{-6}\,\text{T} \cdot \cos 74^\circ} = \dfrac{0.026487\,\text{N}}{1.4609 \cdot 10^{-5}\,\text{T}\cdot\text{m}} = 1813\,\text{A} = 1.813\,\text{kA}$
**Answer:** $1.8\,\text{kA}$, two significant figures like the data.
**Reasonableness:** The required current is enormous: a thin wire would melt at once. The result shows how weak the Earth's magnetic field is, about $0.05\,\text{mT}$, compared with a tenth of a tesla for a laboratory magnet. A compass needle still turns, because it is a magnet and not a current-carrying wire.

## fy7-4-L3-04
**Given:** distance between the rails (length of the rod in the field) $l = 12\,\text{cm}$, mass of the rod $m = 45\,\text{g}$, vertical field, sliding friction constant; the points of the table $(I;\ a)$: $(4.0\,\text{A};\ 1.8\,\text{m/s}^2)$, $(6.0\,\text{A};\ 3.6\,\text{m/s}^2)$, $(8.0\,\text{A};\ 5.6\,\text{m/s}^2)$, $(10.0\,\text{A};\ 7.3\,\text{m/s}^2)$ and $(12.0\,\text{A};\ 9.3\,\text{m/s}^2)$; $g = 9.81\,\text{m/s}^2$
**Find:** magnetic flux density $B$ in teslas (and in addition the coefficient of sliding friction $\mu$)
**Principle:** The field is vertical, so the magnetic force $I l B$ is horizontal. The weight and the normal force cancel each other, so the normal force is $m g$ and the sliding friction $\mu m g$ opposes the motion.

By Newton's second law $m a = I l B - \mu m g$, that is, $a = kI + b$: the acceleration is a linear function of the current. Friction makes the constant term negative, so the line does not pass through the origin: the acceleration of the moving rod is positive only when $I l B > \mu m g$.
**Reading the graph:** The points lie on a rising line with points on both sides of it. The fitted line passes approximately through the points $(4.0\,\text{A};\ 1.78\,\text{m/s}^2)$ and $(12.0\,\text{A};\ 9.26\,\text{m/s}^2)$, and it crosses the vertical axis at $-1.96\,\text{m/s}^2$. The points are read from the line and chosen far apart from each other.
**Formula:** $$\begin{aligned} \Sigma F &= m a \\ F_\mu &= \mu N = \mu m g \\ \Sigma F &= I l B - \mu m g \\ a &= \dfrac{l B}{m} \cdot I - \mu g \\ k &= \dfrac{l B}{m} \\ B &= \dfrac{k m}{l} \\ b &= -\mu g \\ \mu &= -\dfrac{b}{g} \end{aligned}$$
**Conversions:** $m = 45\,\text{g} = 0.045\,\text{kg}$ and $l = 12\,\text{cm} = 0.12\,\text{m}$
**Substitution:** $k = \dfrac{9.26\,\text{m/s}^2 - 1.78\,\text{m/s}^2}{12.0\,\text{A} - 4.0\,\text{A}} = 0.935\,\dfrac{\text{m/s}^2}{\text{A}}$, so $B = \dfrac{0.935\,\text{m/s}^2\text{/A} \cdot 0.045\,\text{kg}}{0.12\,\text{m}} = 0.351\,\text{T}$. In addition $\mu = \dfrac{1.96\,\text{m/s}^2}{9.81\,\text{m/s}^2} = 0.200$.
**Answer:** $B = 0.35\,\text{T}$, two significant figures like the mass and the length; the coefficient of sliding friction is $\mu = 0.20$.
**Reasonableness:** When $I = 8.0\,\text{A}$, the magnetic force is $0.336\,\text{N}$ and the friction $0.088\,\text{N}$, so $a = 0.248\,\text{N} : 0.045\,\text{kg} = 5.5\,\text{m/s}^2$, which matches the value in the table, $5.6\,\text{m/s}^2$.

## fy7-4-L3-05
**Given:** length of the upper wire $l = 0.50\,\text{m}$, mass $m = 3.0\,\text{g}$, distance between the wires $r = 1.0\,\text{cm}$, the same current $I$ in both; $g = 9.81\,\text{m/s}^2$, $\mu_0 \approx 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}}$
**Find:** a) the directions of the currents and the current $I$ in amperes; b) whether the floating is stable in the vertical direction
**Principle:** The upper wire floats when the forces on it cancel each other: the weight points down, so the force of the field of the lower wire must point up, that is, the wires must repel each other.

Repulsion requires currents in opposite directions, because currents in the same direction would attract the wires towards each other. The field of the lower wire is perpendicular to the upper wire, so the force is $F = I l B_1$, where $B_1 = \dfrac{\mu_0 I}{2\pi r}$.
**Formula:** $$\begin{aligned} \Sigma F &= 0 \\ I l B_1 &= m g \\ B_1 &= \dfrac{\mu_0 I}{2\pi r} \\ \dfrac{\mu_0 I^2 l}{2\pi r} &= m g \\ I^2 &= \dfrac{2\pi r m g}{\mu_0 l} \\ I &= \sqrt{\dfrac{2\pi r m g}{\mu_0 l}} \end{aligned}$$
**Conversions:** $m = 3.0\,\text{g} = 0.0030\,\text{kg}$ and $r = 1.0\,\text{cm} = 0.010\,\text{m}$
**Substitution:** The denominator is $\mu_0 l = 4\pi \cdot 10^{-7}\,\tfrac{\text{Vs}}{\text{Am}} \cdot 0.50\,\text{m} = 6.283 \cdot 10^{-7}\,\text{Vs/A}$. The numerator is $$\begin{aligned} 2\pi r m g &= 2\pi \cdot 0.010\,\text{m} \\ &\cdot 0.0030\,\text{kg} \cdot 9.81\,\text{m/s}^2 \\ &= 1.849 \cdot 10^{-3}\,\text{N}\cdot\text{m} \end{aligned}$$. So $I = \sqrt{\dfrac{1.849 \cdot 10^{-3}}{6.283 \cdot 10^{-7}}}\,\text{A} = \sqrt{2943}\,\text{A} = 54.25\,\text{A}$
**Answer:** a) The currents flow in opposite directions, and $I = 54\,\text{A}$, two significant figures like the mass and the distance.

b) The floating is stable in the vertical direction: if the upper wire rises, the distance $r$ increases and the force $F \propto 1 : r$ drops below the weight, so the weight pulls the wire back; if it sinks, the distance decreases, the force grows above the weight and pushes the wire back up.

Sideways the arrangement is not stable: a wire displaced sideways could turn or tip over, so the result applies only to the vertical direction.
**Reasonableness:** The field at the upper wire is $B_1 = 1.085 \cdot 10^{-3}\,\text{T}$ and the force is $$\begin{aligned} &54.25\,\text{A} \cdot 0.50\,\text{m} \\ &\cdot 1.085 \cdot 10^{-3}\,\text{T} \\ &= 0.0294\,\text{N} \end{aligned}$$, which equals the weight $$\begin{aligned} &0.0030\,\text{kg} \cdot 9.81\,\text{m/s}^2 \\ &= 0.0294\,\text{N} \end{aligned}$$.

A current of over $50\,\text{A}$ heats a thin wire, so it is switched on only for a short time.

## fy7-4-L2-08
**Find:** in which direction a copper wire hanging between the poles of a horseshoe magnet swings when the field points from left to right and the current in the wire flows downwards, and which reason explains it.
**Principle:** A magnetic field exerts on a current-carrying wire a force that is perpendicular to both the current and the field. The direction is given by the right-hand rule: the thumb in the direction of the current, the other fingers in the direction of the field, and the palm pushes in the direction of the force.

The direction of the current is the direction of motion of a positive charge, so the rule is not reversed because of the electrons. Copper is not ferromagnetic, so the magnet does not move a wire with no current.
**Model answer:** The wire swings towards the viewer. The thumb points down in the direction of the current and the other fingers to the right in the direction of the field.

Then the palm of the right hand faces the viewer, so the force points towards the viewer. The force is perpendicular to both the vertical wire and the horizontal field, so the wire does not move towards either pole.

Reason: the force is perpendicular to the current and to the field, and the right-hand rule gives its direction. The idea that the wire would move along the field lines towards the south pole is a misconception in which a current-carrying wire is thought of like a piece of iron.

It is true that copper is not ferromagnetic, but that only explains why a wire with no current is not pulled.

The electrons do move upwards, but their negative charge turns the force back, so the result is the same as applying the rule directly to the direction of the current. If the direction of the current is reversed, the wire swings away from the viewer.

## fy7-4-L2-09
**Given:** current $I = 6.0\,\text{A}$, length of the wire in the field $l = 25\,\text{cm}$; in the graph the force $F$ as a function of the angle $\alpha$ between the wire and the field
**Find:** magnetic flux density $B$ in teslas
**Principle:** The field exerts on the wire a force $F = I l B \sin\alpha$. The force is greatest when the wire is perpendicular to the field ($\alpha = 90^\circ$, $\sin 90^\circ = 1$), so then $F_{\max} = I l B$.
**Reading the graph:** The data points deviate slightly from the curve because of measurement uncertainty, so we read the value from the fitted curve, not from a single point. The curve is at its highest at $\alpha = 90^\circ$ and passes through the grid point ($90^\circ$; $0.45\,\text{N}$). We therefore read $F_{\max} = 0.45\,\text{N}$.
**Formula:** $F_{\max} = I l B$, so $B = \dfrac{F_{\max}}{I l}$
**Conversions:** $$\begin{aligned} l &= 25\,\text{cm} \\ &= 25 \cdot 0.01\,\text{m} \\ &= 0.25\,\text{m} \end{aligned}$$
**Substitution:** $B = \dfrac{0.45\,\text{N}}{6.0\,\text{A} \cdot 0.25\,\text{m}} = \dfrac{0.45\,\text{N}}{1.5\,\text{A}\cdot\text{m}} = 0.30\,\text{T}$
**Answer:** $0.30\,\text{T}$, two significant figures like the current $6.0\,\text{A}$.
**Reasonableness:** Check with another point: at $30^\circ$ the curve gives about $0.225\,\text{N}$, and $$\begin{aligned} &0.225\,\text{N} \\ &: (6.0\,\text{A} \cdot 0.25\,\text{m} \cdot \sin 30^\circ) \\ &= 0.30\,\text{T} \end{aligned}$$. The value is common in the gap of a magnet.

## fy7-4-L2-10
**Find:** the direction of the total force on the middle wire
**Principle:** Parallel currents in the same direction attract each other and currents in opposite directions repel. The total force is the vector sum of the forces.
**Model answer:** The currents in the left and middle wires are in the same direction, so the left wire pulls the middle one to the left. The current in the right wire is in the opposite direction, so it repels the middle one, that is, pushes it to the left. The forces are in the same direction, so the total force points to the left.

## fy7-4-L1-09
**Find:** the reason why the current loop starts to rotate
**Principle:** A magnetic field exerts on a current-carrying wire a force whose direction is reversed when the direction of the current is reversed. Two forces in opposite directions that do not act along the same line have a turning effect.
**Model answer:** The current flows in opposite directions in the sides, so forces in opposite directions act on them. The forces act along different lines on different sides of the axle, so they turn the loop.

## fy7-4-L1-10
**Find:** the direction of motion of the cone and its cause
**Principle:** The voice coil of a loudspeaker is in the field of a magnet. The force on the coil is perpendicular to the current and the field, and its direction is reversed when the direction of the current is reversed.
**Model answer:** When the battery is connected the other way round, the current in the coil flows in the opposite direction. The field of the magnet does not change, so the direction of the force is reversed and the cone moves inwards.

## fy7-4-L2-11
**Find:** a method that reverses the direction of rotation of the motor
**Principle:** The direction of the force on a side of the loop is reversed when the direction of the current or of the field is reversed. If both are reversed, the direction of the force does not change.
**Model answer:** When the leads are connected the other way round, the direction of the current is reversed but the field stays the same. The forces and their turning effect are reversed, so the motor rotates in the opposite direction. The commutator still reverses the direction of the current in the loop every half turn, so the rotation continues.

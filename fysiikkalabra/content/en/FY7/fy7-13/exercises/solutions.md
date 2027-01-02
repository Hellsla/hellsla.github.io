## fy7-13-L1-01
**Given:** line density $N = 300$ lines per millimetre
**Find:** the grating spacing $d$ in micrometres
**Principle:** The grating spacing is the distance between adjacent lines. When $N$ evenly spaced lines fit into a millimetre, the spacing of the lines is a millimetre divided by the number of lines.
**Formula:** $d = \dfrac{1\,\text{mm}}{N}$
**Conversions:** $1\,\text{mm} = 1 \cdot 10^{-3}\,\text{m}$ and finally $1\,\mu\text{m} = 1 \cdot 10^{-6}\,\text{m}$.
**Substitution:** $d = \dfrac{1 \cdot 10^{-3}\,\text{m}}{300} = 3.333 \cdot 10^{-6}\,\text{m} = 3.333\,\mu\text{m}$
**Answer:** $3.33\,\mu\text{m}$, three significant figures like the line density $300$.
**Reasonableness:** The grating spacing is a few wavelengths of visible light ($3.33\,\mu\text{m} = 3330\,\text{nm}$), so diffraction and interference are clearly visible. Check: $300 \cdot 3.333\,\mu\text{m} = 1000\,\mu\text{m} = 1\,\text{mm}$.

## fy7-13-L1-02
**Given:** wavelength $\lambda = 650\,\text{nm}$, grating spacing $d = 2.00\,\mu\text{m}$, order $k = 1$
**Find:** the angle $\theta$ of the first-order maximum in degrees
**Principle:** Light arrives perpendicular to the grating, so the directions of the maxima obey the grating equation: a maximum forms in the direction where the path difference $d\sin\theta$ of adjacent slits is a whole number of wavelengths.
**Formula:** $d\sin\theta = k\lambda$, so $\theta = \sin^{-1}\dfrac{k\lambda}{d}$
**Conversions:** $650\,\text{nm} = 650 \cdot 10^{-9}\,\text{m}$ and $2.00\,\mu\text{m} = 2.00 \cdot 10^{-6}\,\text{m}$.
**Substitution:** $\theta = \sin^{-1}\dfrac{1 \cdot 650 \cdot 10^{-9}\,\text{m}}{2.00 \cdot 10^{-6}\,\text{m}} = \sin^{-1} 0.325 = 18.97^\circ$
**Answer:** $19.0^\circ$, three significant figures like the grating spacing $2.00\,\mu\text{m}$.
**Reasonableness:** The wavelength is about a third of the grating spacing, so $\sin\theta$ is about $0.33$ and the angle about $19^\circ$, clearly less than $90^\circ$. Check: $$\begin{aligned} &2.00\,\mu\text{m} \cdot \sin 18.97^\circ \\ &= 0.650\,\mu\text{m} \end{aligned}$$.

## fy7-13-L1-03
**Given:** grating spacing $d = 2.50\,\mu\text{m}$, order $k = 2$, angle of the maximum $\theta = 30.0^\circ$
**Find:** the wavelength $\lambda$ of the light in nanometres
**Principle:** Light arrives perpendicular to the grating, so the direction of the maximum obeys the grating equation. In the second-order maximum the path difference of adjacent slits is two wavelengths.
**Formula:** $d\sin\theta = k\lambda$, so $\lambda = \dfrac{d\sin\theta}{k}$
**Conversions:** $2.50\,\mu\text{m} = 2.50 \cdot 10^{-6}\,\text{m}$ and finally $1\,\text{nm} = 1 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\lambda = \dfrac{2.50 \cdot 10^{-6}\,\text{m} \cdot \sin 30.0^\circ}{2} = \dfrac{2.50 \cdot 10^{-6}\,\text{m} \cdot 0.500}{2} = 6.25 \cdot 10^{-7}\,\text{m} = 625\,\text{nm}$
**Answer:** $625\,\text{nm}$, three significant figures like the grating spacing and the angle.
**Reasonableness:** The wavelength is in the range of visible light, $400$–$700\,\text{nm}$; $625\,\text{nm}$ is orange-red light. If the order had been forgotten, the result $1250\,\text{nm}$ would be infrared, so dividing by two is necessary. Check: $2 \cdot 625\,\text{nm} = 1250\,\text{nm} = 2500\,\text{nm} \cdot 0.500$.

## fy7-13-L1-04
**Given:** distance from the grating to the screen $L = 1.20\,\text{m}$, distance of the first maximum from the central maximum $x = 30.0\,\text{cm}$
**Find:** the angle $\theta$ of the maximum from the direction of the central maximum in degrees
**Principle:** The screen is perpendicular to the laser beam, so the grating, the central maximum and the maximum form a right-angled triangle whose legs are $L$ and $x$. The tangent of the angle is the ratio of the opposite leg to the adjacent leg.
**Formula:** $\tan\theta = \dfrac{x}{L}$, so $\theta = \tan^{-1}\dfrac{x}{L}$
**Conversions:** $x = 30.0\,\text{cm} = 30.0 \cdot 0.01\,\text{m} = 0.300\,\text{m}$.
**Substitution:** $\theta = \tan^{-1}\dfrac{0.300\,\text{m}}{1.20\,\text{m}} = \tan^{-1} 0.250 = 14.04^\circ$
**Answer:** $14.0^\circ$, three significant figures like the distances $1.20\,\text{m}$ and $30.0\,\text{cm}$.
**Reasonableness:** The maximum is a quarter of the distance of the screen to the side, so the angle must be clearly less than $45^\circ$, at which $x$ would equal $L$. Check: $$\begin{aligned} &1.20\,\text{m} \cdot \tan 14.04^\circ \\ &= 0.300\,\text{m} \end{aligned}$$.

## fy7-13-L1-05
**Given:** wavelength $\lambda = 633\,\text{nm}$, order $k = 1$, angle of the maximum $\theta = 22.0^\circ$
**Find:** the grating spacing $d$ in micrometres
**Principle:** Light arrives perpendicular to the grating, so the direction of the maximum obeys the grating equation. In the first-order maximum the path difference of adjacent slits is one wavelength.
**Formula:** $d\sin\theta = k\lambda$, so $d = \dfrac{k\lambda}{\sin\theta}$
**Conversions:** $633\,\text{nm} = 633 \cdot 10^{-9}\,\text{m}$ and finally $1\,\mu\text{m} = 1 \cdot 10^{-6}\,\text{m}$.
**Substitution:** $d = \dfrac{1 \cdot 633 \cdot 10^{-9}\,\text{m}}{\sin 22.0^\circ} = \dfrac{633 \cdot 10^{-9}\,\text{m}}{0.3746} = 1.690 \cdot 10^{-6}\,\text{m} = 1.690\,\mu\text{m}$
**Answer:** $1.69\,\mu\text{m}$, three significant figures like the wavelength and the angle.
**Reasonableness:** The grating spacing must be larger than the wavelength for a first maximum to form, and $1.69\,\mu\text{m}$ is about $2.7$ times $0.633\,\mu\text{m}$. It corresponds to about $590$ lines per millimetre, which is a common school grating.

## fy7-13-L1-10
**Given:** wavelength $\lambda = 633\,\text{nm}$, slit separation $d = 0.20\,\text{mm}$, distance to the screen $L = 2.0\,\text{m}$
**Asked:** the order of magnitude of the distance $\Delta y$ between neighbouring bright fringes, in metres.
**Principle:** The bright fringes of a double slit form in directions where $d\sin\theta = k\lambda$. The angles are small, so $\sin\theta \approx \tan\theta = y : L$ and neighbouring fringes are equally spaced. For an order of magnitude it is enough that the numbers have the right powers of ten.
**Model answer:** The estimate is made first in the head and then checked with a closer calculation.

**Assumptions.** The wavelength $633\,\text{nm}$, the slit separation $0.20\,\text{mm}$ and the distance $2.0\,\text{m}$ are given; for a distance of $1.5\ldots2.5\,\text{m}$ the result stays in the same order of magnitude. The angle is small.

**Formula in symbols.** The bright fringes satisfy $d\sin\theta = k\lambda$. For small angles $\sin\theta \approx \tan\theta = y_k : L$, where $y_k$ is the distance of fringe $k$ from the centre. So $y_k = k\lambda L : d$. Neighbouring fringes differ by one order, so $\Delta y = y_{k+1} - y_k$ and

$$\Delta y = \lambda L : d$$

**Estimate in your head.** $\lambda \approx 6 \cdot 10^{-7}\,\text{m}$, $L \approx 2\,\text{m}$ and $d \approx 2 \cdot 10^{-4}\,\text{m}$ give $\Delta y \approx 6 \cdot 10^{-3}\,\text{m}$, so about $10^{-2}\,\text{m}$.

**Closer calculation.** $\Delta y = \lambda L : d$ with

$$\lambda L = 1.27 \cdot 10^{-6}\,\text{m}^2$$

$$d = 2.0 \cdot 10^{-4}\,\text{m}$$

$$\Delta y = 6.3 \cdot 10^{-3}\,\text{m}$$

The factor $6.3$ is above $3$, so it rounds up and the order of magnitude is $10^{-2}\,\text{m}$.

**Answer:** $10^{-2}\,\text{m}$.

**Reasonableness:** For a distance of $1.5\ldots2.5\,\text{m}$ the spacing is $4.7\ldots7.9\,\text{mm}$, always the same order of magnitude. The small angle holds: $\Delta y : L \approx 0.003$, so $\sin\theta \approx \tan\theta$. A fringe spacing of a few millimetres is visible to the eye, as in the double-slit experiment.

## fy7-13-L2-01
**Given:** wavelength $\lambda = 450\,\text{nm}$, line density $N = 600$ lines per millimetre
**Find:** the number of dots of light that form on the screen
**Principle:** Each maximum is one dot of light. According to the grating equation $\sin\theta = k\lambda : d$, and since the sine is at most $1$, a maximum forms only for orders for which $k\lambda < d$. On each side of the central maximum there are equally many maxima.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ d\sin\theta &= k\lambda \\ k\lambda &= d\sin\theta < d \\ k &< \frac{d}{\lambda} \end{aligned}$$ The number of dots is $2k_\text{max} + 1$, where $k_\text{max}$ is the largest whole number that satisfies the condition.
**Conversions:** $$\begin{aligned} d &= 1 \cdot 10^{-3}\,\text{m} : 600 \\ &= 1.667 \cdot 10^{-6}\,\text{m} \end{aligned}$$ and $450\,\text{nm} = 450 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\dfrac{d}{\lambda} = \dfrac{1.667 \cdot 10^{-6}\,\text{m}}{450 \cdot 10^{-9}\,\text{m}} = 3.70$, so $k_\text{max} = 3$ and the number of dots is $2 \cdot 3 + 1 = 7$.
**Answer:** $7$ dots of light: the central maximum and the orders $\pm 1$, $\pm 2$ and $\pm 3$. The answer is a whole number, so no rounding is needed.
**Reasonableness:** In the third-order maximum $\sin\theta = 3 \cdot 0.450 : 1.667 = 0.81$, that is $\theta = 54^\circ$, which is possible. In the fourth $\sin\theta = 1.08$, which is impossible, so a fourth-order maximum does not form.

## fy7-13-L2-02
**Given:** wavelength $\lambda = 650\,\text{nm}$, line density $N = 100$ lines per millimetre, distance of the screen $L = 2.50\,\text{m}$, order $k = 1$
**Find:** the distance $x$ of the first maximum from the central maximum in centimetres
**Principle:** Light arrives perpendicular to the grating, so the angle of the maximum comes from the grating equation. The screen is perpendicular to the beam, so the position of the maximum comes from the right-angled triangle whose legs are $L$ and $x$.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ d\sin\theta &= k\lambda \\ \tan\theta &= \frac{x}{L} \\ x &= L\tan\theta \\ &= L\tan\bigl(\sin^{-1}\frac{k\lambda}{d}\bigr) \end{aligned}$$
**Conversions:** $d = 1 \cdot 10^{-3}\,\text{m} : 100 = 1.00 \cdot 10^{-5}\,\text{m}$, $650\,\text{nm} = 650 \cdot 10^{-9}\,\text{m}$ and finally $1\,\text{m} = 100\,\text{cm}$.
**Substitution:** $\theta = \sin^{-1}\dfrac{650 \cdot 10^{-9}\,\text{m}}{1.00 \cdot 10^{-5}\,\text{m}} = \sin^{-1} 0.0650 = 3.727^\circ$ and $x = 2.50\,\text{m} \cdot \tan 3.727^\circ = 2.50\,\text{m} \cdot 0.06514 = 0.1628\,\text{m} = 16.28\,\text{cm}$
**Answer:** $16.3\,\text{cm}$, three significant figures like the distance $2.50\,\text{m}$.
**Reasonableness:** The angle for a sparse grating is small, so $\tan\theta \approx \sin\theta = 0.065$ and $x \approx 2.50\,\text{m} \cdot 0.065 = 16\,\text{cm}$. The spacing of the dots is easy to measure with a tape measure.

## fy7-13-L2-03
**Given:** wavelength $\lambda = 532\,\text{nm}$, distance of the screen $L = 1.00\,\text{m}$, separation of the maxima $\pm 1$ $66.8\,\text{cm}$, order $k = 1$
**Find:** the line density $N$ of the grating, that is the number of lines per millimetre
**Principle:** The maxima are symmetric on both sides of the central maximum, so the first maximum is half of the separation of the dots from the central maximum. The angle comes from the right-angled triangle, the grating spacing from the grating equation and the line density from the grating spacing.
**Formula:** $$\begin{aligned} \tan\theta &= \frac{x}{L} \\ d\sin\theta &= k\lambda \\ d &= \frac{k\lambda}{\sin\theta} \\ d &= \frac{1\,\text{mm}}{N} \\ N &= \frac{1\,\text{mm}}{d} \end{aligned}$$
**Conversions:** $x = 66.8\,\text{cm} : 2 = 33.4\,\text{cm} = 33.4 \cdot 0.01\,\text{m} = 0.334\,\text{m}$, $532\,\text{nm} = 532 \cdot 10^{-9}\,\text{m}$ and $1\,\text{mm} = 1 \cdot 10^{-3}\,\text{m}$.
**Substitution:** $\theta = \tan^{-1}\dfrac{0.334\,\text{m}}{1.00\,\text{m}} = 18.47^\circ$, $d = \dfrac{532 \cdot 10^{-9}\,\text{m}}{\sin 18.47^\circ} = \dfrac{532 \cdot 10^{-9}\,\text{m}}{0.3168} = 1.6793 \cdot 10^{-6}\,\text{m}$ and $N = \dfrac{1 \cdot 10^{-3}\,\text{m}}{1.6793 \cdot 10^{-6}\,\text{m}} = 595.5$
**Answer:** about $595$ lines per millimetre, three significant figures like the distances. The grating is probably the manufacturer's $600$-line-per-millimetre grating, and the difference is due to measurement uncertainty.
**Reasonableness:** With $600$ lines per millimetre the first maximum of green light is at an angle of $18.6^\circ$, which is close to the obtained $18.5^\circ$. Check: $$\begin{aligned} &1.679\,\mu\text{m} \cdot 0.3168 \\ &= 0.532\,\mu\text{m} \end{aligned}$$.

## fy7-13-L2-04
**Given:** wavelengths $\lambda_\text{v} = 400\,\text{nm}$ (violet edge) and $\lambda_\text{r} = 700\,\text{nm}$ (red edge), line density $N = 300$ lines per millimetre, distance of the screen $L = 1.00\,\text{m}$, order $k = 1$
**Find:** the width $\Delta x$ of the first-order spectrum on the screen in centimetres
**Principle:** Each wavelength is deviated to its own angle according to the grating equation, so the spectrum begins at the maximum of violet light and ends at the maximum of red light. Each position comes from a right-angled triangle, and the width is their difference.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ d\sin\theta &= k\lambda \\ \tan\theta &= \frac{x}{L} \\ x_\text{v} &= L\tan\bigl(\sin^{-1}\frac{k\lambda_\text{v}}{d}\bigr) \\ x_\text{r} &= L\tan\bigl(\sin^{-1}\frac{k\lambda_\text{r}}{d}\bigr) \\ \Delta x &= x_\text{r} - x_\text{v} \end{aligned}$$
**Conversions:** $$\begin{aligned} d &= 1 \cdot 10^{-3}\,\text{m} : 300 \\ &= 3.333 \cdot 10^{-6}\,\text{m} \end{aligned}$$, wavelengths $400 \cdot 10^{-9}\,\text{m}$ and $700 \cdot 10^{-9}\,\text{m}$, finally $1\,\text{m} = 100\,\text{cm}$.
**Substitution:** $\theta_\text{v} = \sin^{-1}\dfrac{400 \cdot 10^{-9}\,\text{m}}{3.333 \cdot 10^{-6}\,\text{m}} = \sin^{-1} 0.120 = 6.892^\circ$, $\theta_\text{r} = \sin^{-1} 0.210 = 12.12^\circ$, $x_\text{v} = 1.00\,\text{m} \cdot \tan 6.892^\circ = 0.1209\,\text{m}$, $x_\text{r} = 1.00\,\text{m} \cdot \tan 12.12^\circ = 0.2148\,\text{m}$ and $\Delta x = 0.2148\,\text{m} - 0.1209\,\text{m} = 0.0939\,\text{m} = 9.39\,\text{cm}$
**Answer:** $9.39\,\text{cm}$, three significant figures like the distance $1.00\,\text{m}$ and the wavelengths.
**Reasonableness:** At small angles $x$ is approximately proportional to the wavelength, so the width must be a little over $(700 - 400) : 700$, that is $43\,\%$, of the distance $21.5\,\text{cm}$ of the red maximum: $9.39\,\text{cm}$ is $44\,\%$, as it should be.

## fy7-13-L3-01
**Given:** wavelength of the second order ($k = 2$) $\lambda_2 = 700\,\text{nm}$, third order $k = 3$, wavelengths of white light $400$–$700\,\text{nm}$
**Find:** the wavelength $\lambda_3$ whose third-order maximum is in the same direction, and what this tells about the spectra
**Principle:** In the same direction $\theta$ the left-hand side $d\sin\theta$ of the grating equation is the same for both wavelengths, so the right-hand sides are equal too. The grating spacing is not needed, because it cancels: the result holds for every grating.
**Formula:** $$\begin{aligned} d\sin\theta &= 2\lambda_2 \\ d\sin\theta &= 3\lambda_3 \\ 3\lambda_3 &= 2\lambda_2 \\ \lambda_3 &= \frac{2\lambda_2}{3} \end{aligned}$$
**Conversions:** Not needed: the wavelengths stay in nanometres, because the unit cancels in the ratio $2 : 3$.
**Substitution:** $\lambda_3 = \dfrac{2 \cdot 700\,\text{nm}}{3} = 466.7\,\text{nm}$
**Answer:** $467\,\text{nm}$, three significant figures like the wavelength $700\,\text{nm}$. Blue $467\,\text{nm}$ is present in white light, and the third-order spectrum begins from violet, $400\,\text{nm}$, at an even smaller angle. So the red end of the second-order spectrum and the violet and blue part of the third-order spectrum overlap.
**Reasonableness:** The first- and second-order spectra do not overlap, because the second-order violet, $2 \cdot 400\,\text{nm} = 800\,\text{nm}$, is more than the first-order red, $700\,\text{nm}$. Between the second and third orders $3 \cdot 400\,\text{nm} = 1200\,\text{nm}$ is less than $2 \cdot 700\,\text{nm} = 1400\,\text{nm}$, so overlap is to be expected.

## fy7-13-L3-02
**Given:** wavelength $\lambda = 650\,\text{nm}$, distance of the screen from the disc $L = 10.0\,\text{cm}$, separation of the maxima $\pm 1$ $89\,\text{mm}$, order $k = 1$
**Find:** the track spacing $d$ in micrometres
**Principle:** The evenly spaced tracks of a CD act as a reflection grating: for light arriving perpendicularly the reflected maxima obey the same grating equation as in a transmission grating, and $d$ is the track spacing.

The screen is parallel to the disc, that is perpendicular to the incident beam, so the angle comes from a right-angled triangle. The maximum is half of the separation of the dots from the hole.
**Formula:** $$\begin{aligned} \tan\theta &= \frac{x}{L} \\ d\sin\theta &= k\lambda \\ d &= \frac{k\lambda}{\sin\theta} \end{aligned}$$
**Conversions:** $x = 89\,\text{mm} : 2 = 44.5\,\text{mm} = 4.45\,\text{cm}$; for the angle it is enough that $x$ and $L$ are in the same unit. $650\,\text{nm} = 0.650\,\mu\text{m}$.
**Substitution:** $\theta = \tan^{-1}\dfrac{4.45\,\text{cm}}{10.0\,\text{cm}} = \tan^{-1} 0.445 = 23.99^\circ$ and $d = \dfrac{1 \cdot 0.650\,\mu\text{m}}{\sin 23.99^\circ} = \dfrac{0.650\,\mu\text{m}}{0.4066} = 1.599\,\mu\text{m}$
**Answer:** $1.6\,\mu\text{m}$, two significant figures like the separation of the dots $89\,\text{mm}$.
**Reasonableness:** The track spacing given in the CD standard is $1.6\,\mu\text{m}$, so the measurement hits the mark. The track spacing is about $2.5$ times the wavelength, so there are only two orders on each side, and the first-order angle of $24^\circ$ is reasonable.

## fy7-13-L3-03
**Given:** wavelength of the red laser $\lambda_\text{r} = 650\,\text{nm}$, distance of the screen $L = 1.00\,\text{m}$, distance of the first maximum of red $x_\text{r} = 19.9\,\text{cm}$ and of green $x_\text{g} = 16.2\,\text{cm}$, order $k = 1$
**Find:** the wavelength $\lambda_\text{g}$ of the green laser in nanometres
**Principle:** The grating is the same for both lasers, so the measurement of the red laser, whose wavelength is known, first gives the grating spacing; that is, the grating is calibrated. After that the wavelength of green light comes from the same grating equation. The angles come from right-angled triangles, because the screen is perpendicular to the beam.
**Formula:** $$\begin{aligned} \tan\theta &= \frac{x}{L} \\ d\sin\theta &= k\lambda \\ d &= \frac{\lambda_\text{r}}{\sin\theta_\text{r}} \\ \lambda_\text{g} &= d\sin\theta_\text{g} \end{aligned}$$
**Conversions:** $x_\text{r} = 19.9 \cdot 0.01\,\text{m} = 0.199\,\text{m}$, $x_\text{g} = 0.162\,\text{m}$ and $650\,\text{nm} = 650 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\theta_\text{r} = \tan^{-1}\dfrac{0.199\,\text{m}}{1.00\,\text{m}} = 11.25^\circ$, $d = \dfrac{650 \cdot 10^{-9}\,\text{m}}{\sin 11.25^\circ} = \dfrac{650 \cdot 10^{-9}\,\text{m}}{0.1952} = 3.330 \cdot 10^{-6}\,\text{m}$, $\theta_\text{g} = \tan^{-1} 0.162 = 9.202^\circ$ and $\lambda_\text{g} = 3.330 \cdot 10^{-6}\,\text{m} \cdot \sin 9.202^\circ = 3.330 \cdot 10^{-6}\,\text{m} \cdot 0.1599 = 5.326 \cdot 10^{-7}\,\text{m} = 532.6\,\text{nm}$
**Answer:** $533\,\text{nm}$, three significant figures like the distances $19.9\,\text{cm}$ and $16.2\,\text{cm}$.
**Reasonableness:** The stated wavelength of a green laser pointer is $532\,\text{nm}$, and the green maximum is closer to the central maximum than the red one, because a shorter wavelength is deviated less. The grating spacing $3.33\,\mu\text{m}$ corresponds to $300$ lines per millimetre, which is a common school grating.

## fy7-13-L1-06
**Find:** how the width of a diffraction pattern changes when the slit is made narrower
**Principle:** Diffraction is stronger the closer the slit width is to the wavelength. In a narrow slit the light bends at the edges of the slit into a wider range of angles, and the wavelength is determined by the light source and does not change in the slit.
**Model answer:** The pattern becomes wider, because in a narrow slit the light bends more strongly to the sides. The option that the pattern becomes narrower is not true, because even a narrow slit does not let through only the light that travels straight ahead.

The option that the width of the pattern depends only on the wavelength ignores the slit width, although it is exactly what decides the bending.

The option that the slit shortens the wavelength and moves the maxima further out is wrong, because the slit does not change the wavelength; the pattern becomes wider because the light bends more, not because the wavelength changes.

## fy7-13-L1-07
**Given:** line density $N = 500$ lines per millimetre, wavelength $\lambda = 532\,\text{nm}$, order $k = 2$
**Find:** the angle $\theta$ of the second-order maximum in degrees
**Principle:** The light hits the grating perpendicularly, so the direction of the maximum follows the grating equation. The grating spacing is first obtained from the line density, and in the second-order maximum the path difference of adjacent slits is two wavelengths.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ d\sin\theta &= k\lambda \\ \sin\theta &= \frac{k\lambda}{d} \\ \theta &= \sin^{-1}\frac{k\lambda}{d} \end{aligned}$$
**Conversions:** $d = 1 \cdot 10^{-3}\,\text{m} : 500 = 2.00 \cdot 10^{-6}\,\text{m}$ and $532\,\text{nm} = 532 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\theta = \sin^{-1}\dfrac{2 \cdot 532 \cdot 10^{-9}\,\text{m}}{2.00 \cdot 10^{-6}\,\text{m}} = \sin^{-1} 0.532 = 32.14^\circ$
**Answer:** $32.1^\circ$, three significant figures like the wavelength.
**Reasonableness:** For the first-order maximum $\sin\theta = 0.266$, that is the angle is $15.4^\circ$, and the sine of the second order is twice this, $0.532$. The angle is below $90^\circ$, so the maximum forms. Check: $2.00\,\mu\text{m} \cdot \sin 32.14^\circ = 1.064\,\mu\text{m} = 2 \cdot 0.532\,\mu\text{m}$.

## fy7-13-L1-08
**Given:** wavelength $\lambda = 589\,\text{nm}$, line density $N = 400$ lines per millimetre
**Find:** the highest order $k_\text{max}$ for which a maximum forms
**Principle:** The sine is at most $1$, so a maximum forms only for orders for which $k\lambda < d$. The largest integer that satisfies the condition is the highest order.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ d\sin\theta &= k\lambda \\ k\lambda &= d\sin\theta < d \\ k &< \frac{d}{\lambda} \end{aligned}$$
**Conversions:** $d = 1 \cdot 10^{-3}\,\text{m} : 400 = 2.50 \cdot 10^{-6}\,\text{m}$ and $589\,\text{nm} = 589 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\dfrac{d}{\lambda} = \dfrac{2.50 \cdot 10^{-6}\,\text{m}}{589 \cdot 10^{-9}\,\text{m}} = 4.24$, so $k < 4.24$ and $k_\text{max} = 4$
**Answer:** $4$, an integer, so no rounding is needed.
**Reasonableness:** In the fourth order $\sin\theta = 4 \cdot 0.589 : 2.50 = 0.942$, that is $\theta = 70.5^\circ$, which is possible. In the fifth $\sin\theta = 5 \cdot 0.589 : 2.50 = 1.18$, which is impossible.

## fy7-13-L2-05
**Given:** line density $N = 100$ lines per millimetre, screen distance $L = 1.00\,\text{m}$, positions $x_k$ of the maxima for orders $k = 1, \ldots, 8$
**Find:** the wavelength $\lambda$ of the laser in nanometres
**Principle:** From the grating equation $\sin\theta_k = \dfrac{\lambda}{d} \cdot k$, so the points $(k, \sin\theta_k)$ lie on a straight line that passes through the origin and whose slope is $\lambda : d$. The angle of each maximum is obtained from a right triangle through the tangent, because the screen is perpendicular to the beam.
**Reading the graph:** From the $x_k$ of the table we calculate $\theta_k = \tan^{-1}(x_k : L)$ and $\sin\theta_k$: the values are $0.0629$, $0.1250$, $0.1914$, $0.2516$, $0.3176$, $0.3801$, $0.4429$ and $0.5081$. The points are close to a straight line through the origin.

The least-squares line through the origin (with a calculator or a spreadsheet) gives a slope of $0.06337$, and the line drawn by hand likewise about $0.063$; an individual point deviates slightly from the line because of measurement error.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ \sin\theta_k &= \frac{\lambda}{d}\,k \\ a &= \frac{\lambda}{d} \\ \lambda &= a\,d \end{aligned}$$
**Conversions:** $d = 1 \cdot 10^{-3}\,\text{m} : 100 = 1.00 \cdot 10^{-5}\,\text{m}$ and finally $1\,\text{nm} = 1 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\lambda = 0.06337 \cdot 1.00 \cdot 10^{-5}\,\text{m} = 6.337 \cdot 10^{-7}\,\text{m} = 633.7\,\text{nm}$
**Answer:** $634\,\text{nm}$, three significant figures like the distance $L$. The wavelength of a red laser is usually about $630$–$650\,\text{nm}$, so the result fits.
**Reasonableness:** A single point gives the same order of magnitude: $k = 8$ gives $\lambda = 0.5081 \cdot 10.0\,\mu\text{m} : 8 = 635\,\text{nm}$. For the most distant maximum the same measurement error in $x_k$ is a smaller part, so fitting a line to the whole data set confirms the result.

## fy7-13-L2-06
**Given:** line density $N = 600$ lines per millimetre, $L = 1.00\,\text{m}$, $x = 33.7\,\text{cm}$, order $k = 1$; the student's result $562\,\text{nm}$
**Find:** a) the error in the student's reasoning, b) the correct wavelength, c) the deviation of the student's result from the correct one in percent
**Principle:** From the triangle of the screen we get $\tan\theta = x : L$, not $\sin\theta = x : L$. The sine and the tangent are almost equal only for small angles, and here the angle is almost $19^\circ$.

The correct wavelength is calculated from the sine of the angle, and the error is the difference between the student's result and the correct one relative to the correct result.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ \tan\theta &= \frac{x}{L} \\ \lambda &= d\sin\theta \\ \text{error} &= \frac{\lambda_\text{st} - \lambda}{\lambda} \cdot 100\,\% \end{aligned}$$
**Conversions:** $x = 33.7\,\text{cm} = 0.337\,\text{m}$ and $$\begin{aligned} d &= 1 \cdot 10^{-3}\,\text{m} : 600 \\ &= 1.667 \cdot 10^{-6}\,\text{m} \end{aligned}$$.
**Substitution:** $\theta = \tan^{-1}\dfrac{0.337\,\text{m}}{1.00\,\text{m}} = 18.62^\circ$, $\lambda = 1.667 \cdot 10^{-6}\,\text{m} \cdot \sin 18.62^\circ = 1.667 \cdot 10^{-6}\,\text{m} \cdot 0.3193 = 5.323 \cdot 10^{-7}\,\text{m} = 532.3\,\text{nm}$ and error $$\begin{aligned} &= \dfrac{561.7\,\text{nm} - 532.3\,\text{nm}}{532.3\,\text{nm}} \cdot 100\,\% \\ &= 5.53\,\% \end{aligned}$$
**Answer:** $5.5\,\%$, two significant figures. The student's error: the student used $\sin\theta \approx x : L$, although the triangle of the screen gives $\tan\theta = x : L$, and the angle is too large for the small-angle approximation. The correct wavelength is $532\,\text{nm}$, and the student's $562\,\text{nm}$ is too large.
**Reasonableness:** At the angle $18.6^\circ$ the tangent is larger than the sine: $\tan\theta : \sin\theta = 0.337 : 0.3193 = 1.055$, so the student's result is $5.5\,\%$ too large. The correct result $532\,\text{nm}$ matches the stated wavelength of a green laser. The error grows with the angle.

## fy7-13-L2-07
**Find:** which change reduces the relative uncertainty of the wavelength when the reading uncertainty $\Delta x$ is always the same
**Principle:** The wavelength is calculated from the distance $x$, and the relative uncertainty is approximately $\Delta x : x$. When $\Delta x$ stays the same, the uncertainty is a smaller part the larger $x$ is. So the measurement should be made so that $x$ is as large as possible.
**Model answer:** The relative uncertainty decreases when a more distant maximum is measured: the same reading uncertainty is then a smaller part of a larger distance. Moving the screen closer to the grating makes $x$ smaller, so the same $\Delta x$ is a larger part and the uncertainty grows.

A sparser grating makes the angles and so $x$ smaller, so the relative uncertainty grows too, and the error is not divided among several maxima. A brighter laser does not change the positions of the maxima, because they are determined by the wavelength, the grating spacing and the distance $L$.

## fy7-13-L2-08
**Find:** how the distance $x$ of the first-order maximum from the central maximum changes when the grating is replaced with a denser one and the screen is moved closer.
**Principle:** The direction of the maximum is determined by the grating equation $d\sin\theta = k\lambda$, and the angle does not depend on the position of the screen. On the screen the distance of the maximum from the central maximum comes from a right-angled triangle, $x = L\tan\theta$.

The change therefore has two opposite effects: the denser grating increases the angle, and the closer screen decreases the distance at the same angle. We calculate $x$ for both situations.
**Model answer:** In the initial situation the grating constant is $$\begin{aligned} d_1 &= 1\,\text{mm} : 100 \\ &= 1.00 \cdot 10^{-5}\,\text{m} \end{aligned}$$.

$$\begin{aligned}
&\sin\theta_1 = \frac{650 \cdot 10^{-9}\,\text{m}}{1.00 \cdot 10^{-5}\,\text{m}} = 0.0650 \\
&\theta_1 = 3.727^\circ \\
&x_1 = 2.00\,\text{m} \cdot \tan 3.727^\circ \\
&x_1 = 0.130\,\text{m}
\end{aligned}$$

The result agrees with the given distance $13.0\,\text{cm}$. The grating constant of the new grating is $$\begin{aligned} d_2 &= 1\,\text{mm} : 300 \\ &= 3.333 \cdot 10^{-6}\,\text{m} \end{aligned}$$.

$$\begin{aligned}
&\sin\theta_2 = \frac{650 \cdot 10^{-9}\,\text{m}}{3.333 \cdot 10^{-6}\,\text{m}} = 0.195 \\
&\theta_2 = 11.24^\circ \\
&x_2 = 1.00\,\text{m} \cdot \tan 11.24^\circ \\
&x_2 = 0.199\,\text{m}
\end{aligned}$$

The ratio is $$\begin{aligned} x_2 : x_1 &= 19.9\,\text{cm} : 13.0\,\text{cm} \\ &\approx 1.5 \end{aligned}$$. The distance therefore grows to about $1.5$ times the original, from $13.0\,\text{cm}$ to about $19.9\,\text{cm}$.

For small angles $\tan\theta \approx \sin\theta$, so $x \approx L\lambda : d$. The grating constant decreases to a third, which makes the distance about three times as large, and the distance of the screen halves, which halves the distance.

Together the factor is $3 : 2 = 1.5$. The exact factor $1.53$ is slightly larger, because at the new angle $11.2^\circ$ the tangent is already clearly larger than the sine. If you took only the grating into account, you would get three times the distance, and from the move of the screen alone a half of it.

The denser grating does not bend the light less but more, because when the line density grows, the grating constant decreases.

## fy7-13-L3-04
**Given:** slit separation $d = 0.250\,\text{mm}$, screen distance $L = 2.00\,\text{m}$, intensity table
**Find:** a) the wavelength $\lambda$ in nanometres, b) the position of the second-order maximum, c) the position of the first maximum with a grating and the difference between the patterns
**Principle:** The maxima of a double slit form under the same condition as in a grating: $d\sin\theta = k\lambda$. The position of the first maximum is read from the peak of the intensity in the table, the angle is obtained from a right triangle, and the wavelength from the grating equation.

With the same $d$ and wavelength the directions of the maxima are the same.
**Reading the graph:** In the graph $I(x)$ there is a peak $I = 1.00$ at the central maximum $x = 0.0\,\text{mm}$, a minimum $I = 0.00$ at $2.5\,\text{mm}$ and the next peak $I = 1.00$ at $5.0\,\text{mm}$; the readings at $4.5\,\text{mm}$ and $5.5\,\text{mm}$ ($0.91$ and $0.89$) are almost equal.

So the first-order maximum is at $x_1 = 5.0\,\text{mm}$. The next peak in the table is at $10.0\,\text{mm}$ ($I = 1.00$, the readings at $9.5\,\text{mm}$ and $10.5\,\text{mm}$ are $0.91$ and $0.89$), and between them the minimum is at $7.5\,\text{mm}$ ($I = 0.00$).
**Formula:** $$\begin{aligned} \tan\theta &= \frac{x}{L} \\ d\sin\theta &= k\lambda \\ \lambda &= \frac{d\sin\theta}{k} \\ x_k &= L\tan\theta_k \end{aligned}$$
**Conversions:** $d = 0.250\,\text{mm} = 2.50 \cdot 10^{-4}\,\text{m}$ and $x_1 = 5.0\,\text{mm} = 5.0 \cdot 10^{-3}\,\text{m}$.
**Substitution:** a) $\theta_1 = \tan^{-1}\dfrac{5.0 \cdot 10^{-3}\,\text{m}}{2.00\,\text{m}} = \tan^{-1} 0.00250 = 0.143^\circ$ and $\lambda = 2.50 \cdot 10^{-4}\,\text{m} \cdot \sin 0.143^\circ = 2.50 \cdot 10^{-4}\,\text{m} \cdot 0.00250 = 6.25 \cdot 10^{-7}\,\text{m} = 625\,\text{nm}$.

b) $\sin\theta_2 = \dfrac{2 \cdot 625 \cdot 10^{-9}\,\text{m}}{2.50 \cdot 10^{-4}\,\text{m}} = 0.00500$, so $x_2 = 2.00\,\text{m} \cdot \tan 0.2865^\circ = 0.0100\,\text{m} = 10.0\,\text{mm}$; in the table the peak $I = 1.00$ is exactly at this position.

c) The first maximum of the grating appears at the same position, $x_1 = 5.0\,\text{mm}$.
**Answer:** $\lambda \approx 6.3 \cdot 10^2\,\text{nm}$ (calculated value $625\,\text{nm}$), two significant figures, because the position of the maximum read from the table, $x_1 = 5.0\,\text{mm}$, has two. The second-order maximum is at $10.0\,\text{mm}$, which fits the table.

The maxima of the grating are at the same positions, because $d$ and the condition $d\sin\theta = k\lambda$ are the same, but they are narrower and brighter, and between them there is a wide dark region.
**Reasonableness:** The wavelength $625\,\text{nm}$ is orange-red light. The spacing of the maxima is $5.0\,\text{mm}$, so the minima are at $2.5\,\text{mm}$ and $7.5\,\text{mm}$, and in the table the intensity is $0.00$ there.

A grating spacing of $0.250\,\text{mm}$ means only $4$ lines per millimetre, so the grating of part c) is imaginary; the line density of a real grating is hundreds of lines per millimetre. The angle is small, so $\lambda \approx d x_1 : L = 625\,\text{nm}$.

## fy7-13-L3-05
**Given:** wavelength $\lambda = 532\,\text{nm}$, order $k = 1$, measurements $(L; 2x)$: $(4.0\,\text{cm}; 8.3\,\text{cm})$, $(6.0\,\text{cm}; 12.5\,\text{cm})$, $(8.0\,\text{cm}; 16.7\,\text{cm})$ and $(10.0\,\text{cm}; 20.9\,\text{cm})$, reference value $0.74\,\mu\text{m}$
**Find:** a) the distance $d$ between the tracks and its mean $d_\text{avg}$ in micrometres, b) whether a second order exists, the number of dots of light and the direction of the zeroth-order reflection, c) the deviation of the mean from the reference value
**Principle:** The evenly spaced tracks of a DVD act as a reflection grating: the reflected maxima of perpendicularly incident light follow the grating equation $d\sin\theta = k\lambda$.

The cardboard is parallel to the disc, that is perpendicular to the incident beam, so the angle is obtained from a right triangle. A maximum is half of the distance $2x$ away from the hole.
**Formula:** $$\begin{aligned} \tan\theta &= \frac{x}{L} \\ d\sin\theta &= k\lambda \\ d &= \frac{\lambda}{\sin\theta} \end{aligned}$$
**Conversions:** $532\,\text{nm} = 0.532\,\mu\text{m}$; for the angle it is enough that $x$ and $L$ are in the same unit (centimetres).
**Substitution:** a) The angles are $\theta_1 = \tan^{-1}\dfrac{4.15}{4.0} = 46.05^\circ$, $\theta_2 = \tan^{-1}\dfrac{6.25}{6.0} = 46.17^\circ$, $\theta_3 = \tan^{-1}\dfrac{8.35}{8.0} = 46.23^\circ$ and $\theta_4 = \tan^{-1}\dfrac{10.45}{10.0} = 46.26^\circ$. From them $d_1 = \dfrac{0.532\,\mu\text{m}}{\sin 46.05^\circ} = 0.7389\,\mu\text{m}$, $d_2 = 0.7375\,\mu\text{m}$, $d_3 = 0.7368\,\mu\text{m}$ and $d_4 = 0.7363\,\mu\text{m}$. The sum is $2.9495\,\mu\text{m}$, so $d_\text{avg} = 2.9495\,\mu\text{m} : 4 = 0.7374\,\mu\text{m}$.

b) For the second order $\sin\theta_2 = 2 \cdot 0.532\,\mu\text{m} : 0.7374\,\mu\text{m} = 1.44$, which is impossible.

The zeroth-order reflection returns along the path of the perpendicularly incident beam through the hole towards the laser, so no dot forms on the cardboard at $k = 0$.

c) $\dfrac{0.7374 - 0.74}{0.74} \cdot 100\,\% = -0.36\,\%$.
**Answer:** $0.74\,\mu\text{m}$, two significant figures like the distances $L$ (for example $4.0\,\text{cm}$) (a more precise intermediate result is $0.737\,\mu\text{m}$). No second-order maximum forms, because the value of the sine, $1.44$, is greater than $1$.

Two dots of light are seen on the cardboard (the maxima $k = \pm 1$); the zeroth-order reflection returns through the hole towards the laser, so there are three maxima ($k = 0, \pm 1$) but two dots. The mean is $0.36\,\%$ smaller than the reference value.
**Reasonableness:** The wavelength is only about $0.7$ times the track spacing, so $\sin\theta_1 = 0.532 : 0.7374 = 0.72$ and the angle $46^\circ$ is possible; the maximum is further to the side than $L$ ($\tan 46^\circ = 1.04$). Different values of $L$ give almost the same $d$, so the data is consistent.

## fy7-13-L1-09
**Given:** line density $N = 600$ lines per millimetre, order $k = 1$; the wavelength of the yellow helium line is looked up in the MAFY table *Spektriviivoja*: $\lambda = 587.56\,\text{nm}$
**Asked:** the angle $\theta$ of the first-order maximum in degrees
**Principle:** The light hits the grating perpendicularly, so the direction of a maximum follows the grating equation. The grating spacing is first obtained from the line density, and in the first order the path difference of neighbouring slits is one wavelength.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ d\sin\theta &= k\lambda \\ \sin\theta &= \frac{k\lambda}{d} \\ \theta &= \sin^{-1}\frac{k\lambda}{d} \end{aligned}$$
**Conversions:** $$\begin{aligned} d &= 1 \cdot 10^{-3}\,\text{m} : 600 \\ &= 1.667 \cdot 10^{-6}\,\text{m} \end{aligned}$$ and $587.56\,\text{nm} = 587.56 \cdot 10^{-9}\,\text{m}$.
**Substitution:** $\theta = \sin^{-1}\dfrac{1 \cdot 587.56 \cdot 10^{-9}\,\text{m}}{1.667 \cdot 10^{-6}\,\text{m}} = \sin^{-1} 0.3525 = 20.64^\circ$
**Answer:** $20.6^\circ$, three significant figures like the line density.
**Reasonableness:** The sine is below $1$, so the maximum exists, and the angle is moderate. Check: $$\begin{aligned} &1.667\,\mu\text{m} \cdot \sin 20.64^\circ \\ &= 0.588\,\mu\text{m} \end{aligned}$$, which is the wavelength of the line.

## fy7-13-L2-09
**Given:** line density $N = 400$ lines per millimetre, order $k = 2$; from the figure the distance from the grating to the screen $L = 1.20\,\text{m}$ and the position of the second-order maximum $x_2 = 70.0\,\text{cm}$
**Asked:** the wavelength $\lambda$ of the laser in nanometres
**Principle:** The screen is perpendicular to the beam, so the angle follows from the right-angled triangle through the tangent, and the direction of the maximum follows the grating equation. In the second-order maximum the path difference is two wavelengths.
**Reading the figure:** The distance $L$ is read from the dimension line at the bottom of the figure: $L = 1.20\,\text{m}$. The second-order maximum is the one of the two light spots on a side that is farther from the central maximum.

Its position is read on the scale: the spot is between $60\,\text{cm}$ and $80\,\text{cm}$, near the middle at $70\,\text{cm}$, so $x_2 \approx 70.0\,\text{cm}$ (reading accuracy about $\pm 1\,\text{cm}$). The first-order spot is closer to the central maximum.
**Formula:** $$\begin{aligned} d &= \frac{1\,\text{mm}}{N} \\ \tan\theta_2 &= \frac{x_2}{L} \\ d\sin\theta_2 &= 2\lambda \\ \lambda &= \frac{d\sin\theta_2}{2} \end{aligned}$$
**Conversions:** $d = 1 \cdot 10^{-3}\,\text{m} : 400 = 2.50 \cdot 10^{-6}\,\text{m}$ and $x_2 = 70.0\,\text{cm} = 0.700\,\text{m}$.
**Substitution:** $\theta_2 = \tan^{-1}\dfrac{0.700\,\text{m}}{1.20\,\text{m}} = 30.26^\circ$ and $\lambda = \dfrac{2.50 \cdot 10^{-6}\,\text{m} \cdot \sin 30.26^\circ}{2} = \dfrac{2.50 \cdot 10^{-6}\,\text{m} \cdot 0.5039}{2} = 6.30 \cdot 10^{-7}\,\text{m} = 630\,\text{nm}$
**Answer:** $630\,\text{nm}$, three significant figures like the distance $L$ and the line density.
**Reasonableness:** A wavelength of $630\,\text{nm}$ is red light, which fits a red laser. The first-order maximum would be at $$\begin{aligned} x_1 &= L\tan\theta_1 \\ &= 1.20\,\text{m} \\ &\cdot \tan\bigl(\sin^{-1}\dfrac{630\,\text{nm}}{2.50\,\mu\text{m}}\bigr) \\ &= 31.2\,\text{cm} \end{aligned}$$, which in the figure is closer to the central maximum than the second order.

## fy7-13-L2-10
**Given:** distance from the grating to the screen $L = 1.00\,\text{m}$, first order $k = 1$, wavelength of the red edge $\lambda = 700\,\text{nm}$; from the figure the position of the red edge $x = 17.8\,\text{cm}$
**Asked:** the line density $N$ of the grating in lines per millimetre
**Principle:** Red is deviated most, so the outer edge of the spectrum is the first-order maximum of red. Its angle follows from the right-angled triangle on the screen through the tangent, the grating spacing from the grating equation, and the line density is the reciprocal of the spacing.
**Reading the figure:** The white central maximum is at the zero of the scale. The outer edge of the spectrum is the red edge; it is on the scale between $15\,\text{cm}$ and $20\,\text{cm}$, a little under $18\,\text{cm}$: $x \approx 17.8\,\text{cm}$ (reading accuracy about $\pm 0.3\,\text{cm}$). The inner edge is violet at about $10\,\text{cm}$.
**Formula:** $$\begin{aligned} \tan\theta &= \frac{x}{L} \\ d\sin\theta &= k\lambda \\ d &= \frac{k\lambda}{\sin\theta} \\ N &= \frac{1\,\text{mm}}{d} \end{aligned}$$ Here $N$ is the number of lines per millimetre.
**Conversions:** $x = 17.8\,\text{cm} = 0.178\,\text{m}$, $700\,\text{nm} = 7.00 \cdot 10^{-7}\,\text{m}$ and $1\,\text{mm} = 1 \cdot 10^{-3}\,\text{m}$.
**Substitution:** $\theta = \tan^{-1}\dfrac{0.178\,\text{m}}{1.00\,\text{m}} = 10.09^\circ$, $d = \dfrac{7.00 \cdot 10^{-7}\,\text{m}}{\sin 10.09^\circ} = \dfrac{7.00 \cdot 10^{-7}\,\text{m}}{0.1752} = 3.99 \cdot 10^{-6}\,\text{m}$ and $N = \dfrac{1 \cdot 10^{-3}\,\text{m}}{3.99 \cdot 10^{-6}\,\text{m}} = 250$ lines per millimetre
**Answer:** $250$ lines per millimetre, three significant figures like the distance $L$ and the read position.
**Reasonableness:** Check with violet ($400\,\text{nm}$): $$
\begin{aligned}
x &= 1.00\,\text{m} \\
&\cdot \tan\bigl(\sin^{-1}\dfrac{400\,\text{nm}}{4.00\,\mu\text{m}}\bigr) \\
&= 10.1\,\text{cm}
\end{aligned}
$$, and in the figure the inner edge is at about $10\,\text{cm}$. A grating with $250$ lines per millimetre is a common school grating.

## fy7-13-L1-11
**Find:** how a side maximum arises
**Principle:** In diffraction light spreads from a narrow slit. A maximum arises in a direction where the path difference of neighbouring slits is a whole number of wavelengths.
**Model answer:** Each slit spreads light in many directions because of diffraction, so the waves from different slits overlap. In the direction of the spot the path difference of neighbouring slits is a whole number of wavelengths, so the waves are in phase and reinforce each other.

## fy7-13-L2-11
**Find:** why the maxima of a grating are narrow
**Principle:** In the direction of a maximum the waves from all the slits are in phase. In other directions the waves are out of phase.
**Model answer:** In the direction of a maximum the wave from every slit arrives in phase. A little to the side, the waves from neighbouring slits are only slightly out of phase. With hundreds of slits the small differences add up along the grating: for each wave there is a wave from another slit in nearly opposite phase, and the waves cancel each other almost completely. Therefore the maxima are narrow and the spaces between them almost dark.

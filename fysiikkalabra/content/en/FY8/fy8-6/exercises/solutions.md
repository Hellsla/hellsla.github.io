## fy8-6-L1-01
**Given:** threshold voltage $U_\text{k} = 1.95\,\text{V}$, elementary charge $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the energy $E$ that the electron receives from the voltage source, in joules
**Principle:** When a charge $q$ passes across a voltage $U$, the electric field does work $qU$ on it. The magnitude of the charge of an electron is the elementary charge $e$, so it receives the energy $eU$ from the voltage source. This is exactly the energy available in the LED for creating a photon.
**Formula:** $E = eU_\text{k}$
**Conversions:** None are needed: $1\,\text{C} \cdot 1\,\text{V} = 1\,\text{J}$.
**Substitution:** $E = 1.602 \cdot 10^{-19}\,\text{C} \cdot 1.95\,\text{V} = 3.1239 \cdot 10^{-19}\,\text{J}$
**Answer:** $3.12 \cdot 10^{-19}\,\text{J}$, three significant figures like the voltage $1.95\,\text{V}$.
**Reasonableness:** In electronvolts the energy is exactly $1.95\,\text{eV}$, because $1\,\text{eV}$ is the energy that an electron receives in a voltage of $1\,\text{V}$. It is of the order of the energy of a photon of orange light: $$
\begin{aligned}
&1240\,\text{eV}\,\text{nm} : 605\,\text{nm} \\
&\approx 2.0\,\text{eV}
\end{aligned}
$$.

## fy8-6-L1-02
**Given:** wavelength $\lambda = 525\,\text{nm}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$
**Asked:** the energy $E$ of the photon in electronvolts
**Principle:** The energy of light is quantised into photons, and the energy of one photon is $E = hf$. The frequency is obtained from the wavelength, because light travels at the speed $c = f\lambda$.
**Formula:** $E = hf$ and $f = \dfrac{c}{\lambda}$, so $E = \dfrac{hc}{\lambda}$
**Conversions:** $\lambda = 525\,\text{nm} = 525 \cdot 10^{-9}\,\text{m}$; the result from joules to electronvolts by dividing by $1.602 \cdot 10^{-19}\,\tfrac{\text{J}}{\text{eV}}$
**Substitution:** $$
\begin{aligned}
hc &= 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2.998 \cdot 10^8\,\text{m/s} \\
&= 1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, so $E = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{525 \cdot 10^{-9}\,\text{m}} = 3.7838 \cdot 10^{-19}\,\text{J} = \dfrac{3.7838 \cdot 10^{-19}}{1.602 \cdot 10^{-19}}\,\text{eV} = 2.362\,\text{eV}$
**Answer:** $2.36\,\text{eV}$, three significant figures like the wavelength $525\,\text{nm}$.
**Reasonableness:** With round numbers $$
\begin{aligned}
&1240\,\text{eV}\,\text{nm} : 525\,\text{nm} \\
&\approx 2.4\,\text{eV}
\end{aligned}
$$. Green light is in the middle of the visible range, and the energy of its photon is between that of red, about $2.0\,\text{eV}$, and that of violet, about $3.1\,\text{eV}$.

## fy8-6-L1-03
**Given:** wavelength $\lambda = 650\,\text{nm}$, speed of light $c = 2.998 \cdot 10^8\,\text{m/s}$
**Asked:** the frequency $f$ of the light in hertz
**Principle:** The light of a laser diode is electromagnetic wave motion that travels at the speed of light. The basic equation of wave motion, $c = f\lambda$, connects the frequency and the wavelength.
**Formula:** $c = f\lambda$, so $f = \dfrac{c}{\lambda}$
**Conversions:** $\lambda = 650\,\text{nm} = 650 \cdot 10^{-9}\,\text{m}$
**Substitution:** $f = \dfrac{2.998 \cdot 10^8\,\text{m/s}}{650 \cdot 10^{-9}\,\text{m}} = 4.612 \cdot 10^{14}\,\tfrac{1}{\text{s}}$
**Answer:** $4.61 \cdot 10^{14}\,\text{Hz}$, three significant figures like the wavelength $650\,\text{nm}$.
**Reasonableness:** The frequencies of visible light are about $4 \cdot 10^{14}\,\text{Hz}$–$8 \cdot 10^{14}\,\text{Hz}$, and red light is at the low-frequency end of the range. An estimate: $3 \cdot 10^8\,\text{m/s} : (6.5 \cdot 10^{-7}\,\text{m}) \approx 4.6 \cdot 10^{14}\,\text{Hz}$.

## fy8-6-L1-04
**Given:** energy gap $E_\text{g} = 1.42\,\text{eV}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$
**Asked:** the wavelength $\lambda$ of the light of the LED in nanometres
**Principle:** In an LED an electron falls from the conduction band into a hole of the valence band and gives up its energy as one photon. The energy of the photon is approximately equal to the energy gap, $\tfrac{hc}{\lambda} \approx E_\text{g}$.
**Formula:** The photon energy is $E = hf$ and $c = f\lambda$. The photon energy equals the energy gap, $E = E_\text{g}$, so $$
\begin{aligned}
E_\text{g} &= hf \\
&= \frac{hc}{\lambda} \\
\lambda &= \frac{hc}{E_\text{g}}
\end{aligned}
$$
**Conversions:** $E_\text{g} = 1.42\,\text{eV} = 1.42 \cdot 1.602 \cdot 10^{-19}\,\text{J} = 2.2748 \cdot 10^{-19}\,\text{J}$; the result from metres to nanometres, $1\,\text{m} = 10^{9}\,\text{nm}$
**Substitution:** $$
\begin{aligned}
hc &= 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2.998 \cdot 10^8\,\text{m/s} \\
&= 1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, so $\lambda = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{2.2748 \cdot 10^{-19}\,\text{J}} = 8.733 \cdot 10^{-7}\,\text{m} = 873.3\,\text{nm}$
**Answer:** $873\,\text{nm}$, three significant figures like the energy gap $1.42\,\text{eV}$.
**Reasonableness:** With round numbers $$
\begin{aligned}
&1240\,\text{eV}\,\text{nm} : 1.42\,\text{eV} \\
&\approx 870\,\text{nm}
\end{aligned}
$$. The wavelength is over $700\,\text{nm}$, so the light is infrared. That fits, because the energy gap is smaller than the energy of a photon at the red edge of visible light, about $1.8\,\text{eV}$.

## fy8-6-L1-05
**Given:** slope of the fitted line $k = 4.10 \cdot 10^{-15}\,\text{V}\,\text{s}$, elementary charge $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the Planck constant $h$ in the unit $\text{J}\,\text{s}$
**Principle:** At the threshold voltage the energy received by an electron is approximately the energy of a photon, $eU_\text{k} \approx hf$. So the threshold voltage is approximately a line with respect to the frequency, $U_\text{k} \approx \tfrac{h}{e} f$, whose slope in the model is about $\tfrac{h}{e}$.
**Formula:** At the threshold voltage $eU_\text{k} \approx hf$, and the line is $U_\text{k} = kf + b$, so $$
\begin{aligned}
U_\text{k} &\approx \dfrac{h}{e}\,f + b \\
k &= \dfrac{\Delta U_\text{k}}{\Delta f} \approx \dfrac{h}{e} \\
h &= ek
\end{aligned}
$$
**Conversions:** None are needed: $\text{C} \cdot \text{V}\,\text{s} = \text{J}\,\text{s}$, because $1\,\text{C} \cdot 1\,\text{V} = 1\,\text{J}$.
**Substitution:** $h = 1.602 \cdot 10^{-19}\,\text{C} \cdot 4.10 \cdot 10^{-15}\,\text{V}\,\text{s} = 6.568 \cdot 10^{-34}\,\text{J}\,\text{s}$
**Answer:** $6.57 \cdot 10^{-34}\,\text{J}\,\text{s}$, three significant figures like the slope $4.10 \cdot 10^{-15}\,\text{V}\,\text{s}$.
**Reasonableness:** The accepted value is $6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, and the result differs from it by $$
\begin{aligned}
&(6.568 - 6.626) : 6.626 \\
&\approx -0.9\,\%
\end{aligned}
$$. In a measurement based on threshold voltages a difference of a few per cent is usual, so the result is credible.

## fy8-6-L2-01
**Given:** wavelength $\lambda = 470\,\text{nm}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the threshold voltage $U_\text{k}$, in volts
**Principle:** The current and light of an LED grow steeply when each electron receives from the voltage source approximately the energy of one photon. At the threshold voltage the energy $eU_\text{k}$ of an electron is equal to the energy $\tfrac{hc}{\lambda}$ of a photon.
**Formula:** At the threshold voltage the electron's energy is one photon's energy, $eU_\text{k} = E$, and $E = hf$, $c = f\lambda$, so $$
\begin{aligned}
eU_\text{k} &= hf \\
&= \frac{hc}{\lambda} \\
U_\text{k} &= \frac{hc}{e\lambda}
\end{aligned}
$$
**Conversions:** $\lambda = 470\,\text{nm} = 470 \cdot 10^{-9}\,\text{m}$; $1\,\tfrac{\text{J}}{\text{C}} = 1\,\text{V}$
**Substitution:** $$
\begin{aligned}
hc &= 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2.998 \cdot 10^8\,\text{m/s} \\
&= 1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, so $e\lambda = 1.602 \cdot 10^{-19}\,\text{C} \cdot 470 \cdot 10^{-9}\,\text{m} = 7.5294 \cdot 10^{-26}\,\text{C}\,\text{m}$ and $U_\text{k} = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{7.5294 \cdot 10^{-26}\,\text{C}\,\text{m}} = 2.638\,\text{V}$
**Answer:** about $2.64\,\text{V}$, three significant figures like the wavelength $470\,\text{nm}$.
**Reasonableness:** With round numbers $$
\begin{aligned}
1240\,\text{V}\,\text{nm} : 470\,\text{nm} &\approx 2.6\,\text{V}
\end{aligned}
$$. The voltage is greater than that of a red LED, about $1.9\,\text{V}$, because a photon of blue light needs more energy. In the data sets of this chapter the measured threshold voltage is slightly smaller than this estimate; the difference is about $0.1\,\text{V}$.

## fy8-6-L2-02
**Given:** peak wavelength $\lambda = 605\,\text{nm}$, threshold voltage $U_\text{k} = 1.95\,\text{V}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the value of the Planck constant $h$ from the measurement of one LED, in the unit $\text{J}\,\text{s}$
**Principle:** We assume that at the threshold voltage the energy $eU_\text{k}$ received by an electron is exactly the energy $\tfrac{hc}{\lambda}$ of one photon. The Planck constant can be solved from the equation.
**Formula:** At the threshold voltage the electron's energy is one photon's energy, $eU_\text{k} = E$, and $E = hf$, $c = f\lambda$, so $$
\begin{aligned}
eU_\text{k} &= hf \\
&= \frac{hc}{\lambda} \\
h &= \frac{eU_\text{k}\lambda}{c}
\end{aligned}
$$
**Conversions:** $\lambda = 605\,\text{nm} = 605 \cdot 10^{-9}\,\text{m}$; $1\,\text{C} \cdot 1\,\text{V} = 1\,\text{J}$
**Substitution:** $eU_\text{k} = 1.602 \cdot 10^{-19}\,\text{C} \cdot 1.95\,\text{V} = 3.1239 \cdot 10^{-19}\,\text{J}$ and $$
\begin{aligned}
eU_\text{k}\lambda &= 3.1239 \cdot 10^{-19}\,\text{J} \\
&\cdot 605 \cdot 10^{-9}\,\text{m} \\
&= 1.8900 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, so $h = \dfrac{1.8900 \cdot 10^{-25}\,\text{J}\,\text{m}}{2.998 \cdot 10^8\,\text{m/s}} = 6.304 \cdot 10^{-34}\,\text{J}\,\text{s}$
**Answer:** $6.30 \cdot 10^{-34}\,\text{J}\,\text{s}$, three significant figures like the voltage and the wavelength.
**Reasonableness:** The result is of the right order of magnitude but $$
\begin{aligned}
&(6.304 - 6.626) : 6.626 \\
&\approx -4.9\,\%
\end{aligned}
$$ smaller than the accepted value. The difference arises because the measured threshold voltage is slightly smaller than $\tfrac{hf}{e}$. This is why the Planck constant is determined from the slope of the line of many LEDs, which this almost constant difference does not affect.

## fy8-6-L2-03
**Given:** current $I = 20\,\text{mA}$, wavelength $\lambda = 630\,\text{nm}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$; every electron creates one photon that gets out
**Asked:** the light power $P$ in milliwatts
**Principle:** The current tells how much charge passes every second, so the number of electrons per second is $N = \tfrac{I}{e}$. By the assumption, the same number of photons is created every second, and each carries away the energy $\tfrac{hc}{\lambda}$. The light power is the energy carried away by the photons per second.
**Formula:** The current is $I = Ne$ ($N$ electrons per second), the photon energy is $E = hf$, $c = f\lambda$, and the power is $P = NE$ (energy per second), so $$
\begin{aligned}
N &= \frac{I}{e} \\
E &= hf \\
&= \frac{hc}{\lambda} \\
P &= NE \\
&= \frac{Ihc}{e\lambda}
\end{aligned}
$$
**Conversions:** $I = 20\,\text{mA} = 0.020\,\text{A}$, $\lambda = 630\,\text{nm} = 630 \cdot 10^{-9}\,\text{m}$; finally $1\,\text{W} = 1000\,\text{mW}$
**Substitution:** $N = \dfrac{0.020\,\text{C/s}}{1.602 \cdot 10^{-19}\,\text{C}} = 1.2484 \cdot 10^{17}\,\tfrac{1}{\text{s}}$, the energy of a photon is $\dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{630 \cdot 10^{-9}\,\text{m}} = 3.1532 \cdot 10^{-19}\,\text{J}$, so $$
\begin{aligned}
P &= 1.2484 \cdot 10^{17}\,\tfrac{1}{\text{s}} \\
&\cdot 3.1532 \cdot 10^{-19}\,\text{J} \\
&= 0.03937\,\text{W} \\
&= 39.4\,\text{mW}
\end{aligned}
$$
**Answer:** about $39\,\text{mW}$, two significant figures like the current $20\,\text{mA}$.
**Reasonableness:** The energy of a photon is about $2\,\text{eV}$, so the light power is about $2\,\text{V} \cdot 0.020\,\text{A} = 40\,\text{mW}$, as was obtained. A real LED emits less than this, because not all the electrons create a photon and some of the photons are absorbed inside the LED.

## fy8-6-L2-04
**Given:** wavelength of the blue photon $\lambda_1 = 450\,\text{nm}$, wavelength of the yellow photon $\lambda_2 = 560\,\text{nm}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$
**Asked:** the energy $\Delta E$ left as internal energy per photon, in electronvolts
**Principle:** In fluorescence (chapter *Spectra reveal the energy levels of atoms*) a substance absorbs a photon and emits a photon of lower energy. Energy is conserved, so the difference between the energies of the absorbed and the emitted photon is left in the phosphor as internal energy.
**Formula:** The photon energy is $E = hf$ and $c = f\lambda$. Energy is conserved, so the energy left in the material is the difference of the absorbed and emitted photon energies, so $$
\begin{aligned}
\Delta E &= E_1 - E_2 \\
&= hf_1 - hf_2 \\
&= \frac{hc}{\lambda_1} - \frac{hc}{\lambda_2}
\end{aligned}
$$
**Conversions:** $\lambda_1 = 450 \cdot 10^{-9}\,\text{m}$, $\lambda_2 = 560 \cdot 10^{-9}\,\text{m}$; the energies from joules to electronvolts by dividing by $1.602 \cdot 10^{-19}\,\tfrac{\text{J}}{\text{eV}}$
**Substitution:** $\dfrac{hc}{\lambda_1} = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{450 \cdot 10^{-9}\,\text{m}} = 4.4144 \cdot 10^{-19}\,\text{J} = 2.7556\,\text{eV}$ and $\dfrac{hc}{\lambda_2} = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{560 \cdot 10^{-9}\,\text{m}} = 3.5473 \cdot 10^{-19}\,\text{J} = 2.2143\,\text{eV}$, so $\Delta E = 2.7556\,\text{eV} - 2.2143\,\text{eV} = 0.5413\,\text{eV}$
**Answer:** $0.541\,\text{eV}$, three significant figures like the wavelengths.
**Reasonableness:** With round numbers $1240 : 450 - 1240 : 560 \approx 2.76 - 2.21 = 0.55$, that is about $0.5\,\text{eV}$. The emitted photon has a longer wavelength than the absorbed one, so the difference must be positive, as it always is in fluorescence. About a fifth of the energy of the blue photon turns into internal energy.

## fy8-6-L3-01
**Given:** the peak wavelengths and threshold voltages of four LEDs: $625\,\text{nm}$ and $1.86\,\text{V}$, $590\,\text{nm}$ and $1.97\,\text{V}$, $520\,\text{nm}$ and $2.27\,\text{V}$, $465\,\text{nm}$ and $2.55\,\text{V}$; $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the Planck constant $h$ in the unit $\text{J}\,\text{s}$
**Principle:** At the threshold voltage $eU_\text{k} \approx hf$, so the points $(f, U_\text{k})$ are approximately on a line whose slope in the model is about $\tfrac{h}{e}$. The points are usually not exactly on the same line because of measurement uncertainty, so the line is fitted to all the points.

If the deviation is almost the same for all the LEDs, it mainly shifts the line and hardly changes the slope.

**Reading the graph:** When the frequencies are calculated and the line is fitted in Graphical Analysis Pro with the choices **Curve Fit** and **Linear**, the result box shows $m = 4.212 \cdot 10^{-15}\,\tfrac{\text{V}}{\text{Hz}}$ and $b = -0.164\,\text{V}$.

**Formula:** $f = \dfrac{c}{\lambda}$ and $k = \dfrac{h}{e}$, so $h = ek$

**Conversions:** wavelengths to metres, for example $625\,\text{nm} = 625 \cdot 10^{-9}\,\text{m}$; $\tfrac{\text{V}}{\text{Hz}} = \text{V}\,\text{s}$

**Substitution:** $f_1 = \dfrac{2.998 \cdot 10^8\,\text{m/s}}{625 \cdot 10^{-9}\,\text{m}} = 4.797 \cdot 10^{14}\,\text{Hz}$, in the same way $f_2 = 5.081 \cdot 10^{14}\,\text{Hz}$, $f_3 = 5.765 \cdot 10^{14}\,\text{Hz}$ and $f_4 = 6.447 \cdot 10^{14}\,\text{Hz}$. From the slope of the fit, $$
\begin{aligned}
h &= 1.602 \cdot 10^{-19}\,\text{C} \\
&\cdot 4.212 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&= 6.748 \cdot 10^{-34}\,\text{J}\,\text{s}
\end{aligned}
$$

**Answer:** $6.75 \cdot 10^{-34}\,\text{J}\,\text{s}$, three significant figures like the threshold voltages.

**Reasonableness:** A check from the farthest points: $$
\begin{aligned}
&(2.55\,\text{V} - 1.86\,\text{V}) \\
&: (1.650 \cdot 10^{14}\,\text{Hz}) \\
&= 4.18 \cdot 10^{-15}\,\text{V}\,\text{s}
\end{aligned}
$$, close to the value of the fit. The result differs from the accepted value $6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$ by about $+1.8\,\%$, which is a usual accuracy for this method.

## fy8-6-L3-02
**Given:** slope of the steepest line $k_\text{max} = 4.25 \cdot 10^{-15}\,\text{V}\,\text{s}$, of the gentlest $k_\text{min} = 3.95 \cdot 10^{-15}\,\text{V}\,\text{s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the uncertainty $\Delta h$ of the Planck constant in the unit $\text{J}\,\text{s}$
**Principle:** Each slope gives a value for the Planck constant, $h = ek$. The steepest and the gentlest line that fit the points bound an *estimated* interval in which the slope probably lies; the uncertainty is estimated as half the width of the interval.
**Formula:** $h_\text{max} = ek_\text{max}$ and $h_\text{min} = ek_\text{min}$, so $\Delta h = \dfrac{h_\text{max} - h_\text{min}}{2} = \dfrac{e\,(k_\text{max} - k_\text{min})}{2}$
**Conversions:** None are needed: $\text{C} \cdot \text{V}\,\text{s} = \text{J}\,\text{s}$.
**Substitution:** $$
\begin{aligned}
&k_\text{max} - k_\text{min} \\
&= 4.25 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&- 3.95 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&= 0.30 \cdot 10^{-15}\,\text{V}\,\text{s}
\end{aligned}
$$, so $$
\begin{aligned}
\Delta h &= 1.602 \cdot 10^{-19}\,\text{C} \\
&\cdot 0.30 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&: 2 \\
&= 2.403 \cdot 10^{-35}\,\text{J}\,\text{s}
\end{aligned}
$$
**Answer:** $\Delta h \approx 2.4 \cdot 10^{-35}\,\text{J}\,\text{s}$, two significant figures like the difference of the slopes $0.30 \cdot 10^{-15}\,\text{V}\,\text{s}$.
**Reasonableness:** The middle value is $e \cdot 4.10 \cdot 10^{-15}\,\text{V}\,\text{s} = 6.57 \cdot 10^{-34}\,\text{J}\,\text{s}$, so the result is $h = (6.6 \pm 0.2) \cdot 10^{-34}\,\text{J}\,\text{s}$. The uncertainty is about $4\,\%$, and the accepted value $6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$ is within this interval.

## fy8-6-L3-03
**Given:** wavelength $\lambda = 365\,\text{nm}$, current $I = 20\,\text{mA}$, radiated power $P = 15\,\text{mW}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Asked:** the share of the number of photons that get out, of the number of electrons passing through the LED, as a percentage
**Principle:** The radiated power is the energy carried away by the photons per second, so the number of photons per second is the power divided by the energy of one photon. The current tells the number of electrons per second, $\tfrac{I}{e}$. One electron can create at most one photon, so the share is at most $100\,\%$.
**Formula:** The power is $P = N_\text{f}E$ (photon energy per second), $E = hf$, $c = f\lambda$, and the current is $I = N_\text{e}e$ (charge per second), so $$
\begin{aligned}
N_\text{f} &= \frac{P}{E} \\
&= \frac{P}{hc/\lambda} \\
&= \frac{P\lambda}{hc} \\
N_\text{e} &= \frac{I}{e} \\
\frac{N_\text{f}}{N_\text{e}} &= \frac{P\lambda e}{hcI}
\end{aligned}
$$
**Conversions:** $P = 15\,\text{mW} = 0.015\,\text{W}$, $I = 20\,\text{mA} = 0.020\,\text{A}$, $\lambda = 365 \cdot 10^{-9}\,\text{m}$; finally the share to a percentage by multiplying by $100\,\%$
**Substitution:** $N_\text{f} = \dfrac{0.015\,\text{J/s} \cdot 365 \cdot 10^{-9}\,\text{m}}{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}} = 2.756 \cdot 10^{16}\,\tfrac{1}{\text{s}}$ and $N_\text{e} = \dfrac{0.020\,\text{C/s}}{1.602 \cdot 10^{-19}\,\text{C}} = 1.2484 \cdot 10^{17}\,\tfrac{1}{\text{s}}$, so $\dfrac{N_\text{f}}{N_\text{e}} = \dfrac{2.756 \cdot 10^{16}}{1.2484 \cdot 10^{17}} = 0.2208 = 22.1\,\%$
**Answer:** about $22\,\%$, two significant figures like the power $15\,\text{mW}$ and the current $20\,\text{mA}$.
**Reasonableness:** The energy of a photon is $$
\begin{aligned}
&1240\,\text{eV}\,\text{nm} : 365\,\text{nm} \\
&\approx 3.4\,\text{eV}
\end{aligned}
$$, so if every electron created a photon, the radiated power would be about $3.4\,\text{V} \cdot 0.020\,\text{A} = 68\,\text{mW}$. The measured $15\,\text{mW}$ is about a fifth of that, as was obtained. The share is less than $100\,\%$, as it must be.

## fy8-6-L1-06
**Find:** why an LED lights up only at the threshold voltage
**Principle:** In an LED an electron drops from the conduction band into a hole in the valence band and gives up its energy as one photon whose energy is approximately $hf \approx E_\text{g}$. The electron receives the energy $eU$ from the voltage source, and at the threshold voltage $eU_\text{k} \approx hf$.
**Model answer:** Photons are produced in large numbers only when the energy $eU$ received by the electron is approximately equal to the energy $hf$ of the photon. At a clearly smaller voltage the energy is usually not enough, so very few photons are produced and the LED looks dark.

After the threshold voltage the current increases steeply and more photons are produced, so the LED shines brighter.

The other options are wrong explanations: the light of an LED is not produced by heating, the colour of the light of the same LED does not change when the voltage is adjusted because the energy of a photon is determined by the energy gap, and the casing of the LED does not prevent photons from getting out.

## fy8-6-L1-07
**Given:** threshold voltage $U_\text{k} = 2.30\,\text{V}$, $eU_\text{k} = \tfrac{hc}{\lambda}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Find:** the wavelength $\lambda$ of the light of the LED in nanometres
**Principle:** At the threshold voltage the energy $eU_\text{k}$ that an electron receives from the voltage source is approximately the energy of one photon, $\tfrac{hc}{\lambda}$. The wavelength can be solved from the equation because the frequency and the wavelength of light are related by the equation $c = f\lambda$.
**Formula:** At the threshold voltage the electron's energy is one photon's energy, $eU_\text{k} = E$, and $E = hf$, $c = f\lambda$, so $$
\begin{aligned}
eU_\text{k} &= hf \\
&= \frac{hc}{\lambda} \\
\lambda &= \frac{hc}{eU_\text{k}}
\end{aligned}
$$
**Conversions:** Only the conversion of the result from metres to nanometres is needed: $1\,\text{m} = 10^{9}\,\text{nm}$. In the product $e \cdot U_\text{k}$, $1\,\text{C} \cdot 1\,\text{V} = 1\,\text{J}$.
**Substitution:** $$
\begin{aligned}
hc &= 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot 2.998 \cdot 10^8\,\text{m/s} \\
&= 1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$ and $eU_\text{k} = 1.602 \cdot 10^{-19}\,\text{C} \cdot 2.30\,\text{V} = 3.6846 \cdot 10^{-19}\,\text{J}$, so $\lambda = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{3.6846 \cdot 10^{-19}\,\text{J}} = 5.391 \cdot 10^{-7}\,\text{m} = 539.1\,\text{nm}$
**Answer:** $539\,\text{nm}$, three significant figures like the threshold voltage $2.30\,\text{V}$.
**Reasonableness:** With round numbers $$
\begin{aligned}
1240\,\text{V}\,\text{nm} : 2.30\,\text{V} &\approx 539\,\text{nm}
\end{aligned}
$$. The wavelength is in the green region of visible light ($500$–$570\,\text{nm}$), as it should be according to the colour of the LED.

## fy8-6-L1-08
**Given:** current $I = 10.0\,\text{mA}$, elementary charge $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Find:** the number of electrons passing through the LED per second, $N = x \cdot 10^{16}\,\tfrac{1}{\text{s}}$, with the number $x$ in the answer box
**Principle:** An electric current tells how much charge passes per second: $I = \tfrac{Q}{t}$. The charge of each electron has the magnitude $e$, so $N = \tfrac{I}{e}$ electrons pass per second.
**Formula:** $I = \dfrac{Ne}{t}$, so $N = \dfrac{I}{e}$ (the number of electrons per second)
**Conversions:** $I = 10.0\,\text{mA} = 0.0100\,\text{A} = 0.0100\,\tfrac{\text{C}}{\text{s}}$
**Substitution:** $N = \dfrac{0.0100\,\text{C/s}}{1.602 \cdot 10^{-19}\,\text{C}} = 6.242 \cdot 10^{16}\,\tfrac{1}{\text{s}}$
**Answer:** $6.24 \cdot 10^{16}\,\tfrac{1}{\text{s}}$, that is, $x = 6.24$, three significant figures like the current $10.0\,\text{mA}$.
**Reasonableness:** A current of $1\,\text{A}$ corresponds to about $6.2 \cdot 10^{18}$ electrons per second, and $10\,\text{mA}$ is one hundredth of this, that is, $6.2 \cdot 10^{16}$ electrons per second. If every electron created a photon, the LED would emit the same number of photons per second.

## fy8-6-L2-05
**Given:** the $(U, I)$ measurements of a red LED from the table, peak wavelength $\lambda = 650\,\text{nm}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Find:** the threshold voltage $U_\text{k}$ in volts and its comparison with the value $\tfrac{hc}{e\lambda}$
**Principle:** The threshold voltage is the voltage at which the current begins to increase steeply. It is obtained by extending the straight part of the graph $(U, I)$ to the voltage axis, where $I = 0$. The method is more repeatable than estimating by eye when the glow begins.
**Reading the graph:** The points $U = 0.50\,\text{V}$–$1.70\,\text{V}$ are in the gentle initial part of the graph, and the point $1.80\,\text{V}$ is still in the curved part. The points $1.90\,\text{V}$–$2.30\,\text{V}$ are on a straight line, because at every step of $0.10\,\text{V}$ the current increases by approximately the same amount, about $6\,\text{mA}$.

The line fitted to these five points is $I = k(U - U_\text{k})$ with the slope $k = 61.5\,\tfrac{\text{mA}}{\text{V}}$, and it intersects the voltage axis at $U_\text{k}$.

**Formula:** For the line $I = k(U - U_\text{k})$, so from a point $(U_1, I_1)$ on the line: $I_1 = k(U_1 - U_\text{k})$ and $U_\text{k} = U_1 - \dfrac{I_1}{k}$. The reference voltage: $eU = hf$ and $c = f\lambda$, so $U = \dfrac{hf}{e} = \dfrac{hc}{e\lambda}$.

**Conversions:** Not needed in part b); in part c) $\lambda = 650\,\text{nm} = 650 \cdot 10^{-9}\,\text{m}$ and $1\,\tfrac{\text{J}}{\text{C}} = 1\,\text{V}$.

**Substitution:** The fitted line passes through the mean point of these five points $(2.10\,\text{V};\ 14.92\,\text{mA})$, so $U_\text{k} = 2.10\,\text{V} - \dfrac{14.92\,\text{mA}}{61.5\,\text{mA/V}} = 2.10\,\text{V} - 0.243\,\text{V} = 1.857\,\text{V}$. Comparison: $\dfrac{hc}{e\lambda} = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{1.602 \cdot 10^{-19}\,\text{C} \cdot 650 \cdot 10^{-9}\,\text{m}} = 1.908\,\text{V}$

**Answer:** $U_\text{k} = 1.86\,\text{V}$, three significant figures like the voltages. The measured threshold voltage is about $0.05\,\text{V}$ smaller than $\tfrac{hc}{e\lambda} = 1.91\,\text{V}$, which is a usual small difference.

**Reasonableness:** The threshold voltage of a red LED is typically $1.8$–$2.0\,\text{V}$, and the result is within this. Check from the point $(2.30\,\text{V};\ 27.3\,\text{mA})$: $$
\begin{aligned}
&2.30\,\text{V} - 27.3 : 61.5\,\text{V} \\
&= 1.856\,\text{V}
\end{aligned}
$$, the same value.

The result $1.86\,\text{V}$ is larger than the voltage $1.80\,\text{V}$ at which the current is only $0.6\,\text{mA}$: the extension of the line intersects the voltage axis after the curved initial part.

## fy8-6-L2-06
**Given:** peak wavelength $\lambda = 630\,\text{nm}$; threshold voltages Aino $1.74\,\text{V}$, Eero $1.88\,\text{V}$, Salla $2.04\,\text{V}$; $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$, accepted $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$
**Find:** the Planck constant $h$ given by each reading method and the deviation of Salla’s value from the accepted value as a percentage
**Principle:** When $eU_\text{k} = \tfrac{hc}{\lambda}$, the threshold voltage gives $h = \tfrac{eU_\text{k}\lambda}{c}$, so $h$ is directly proportional to the voltage read. A systematic error in the way the threshold voltage is read shifts all measurements in the same direction and shows directly in the result.
**Reading the graph:** The voltages in the table were read from the same graph $(U, I)$: Aino read the voltage from the curved beginning at $I = 0.1\,\text{mA}$, Eero from the extension of the straight part at $I = 0$, and Salla from the upper end of the straight part at $I = 10\,\text{mA}$.

The voltages read are $1.74\,\text{V}$, $1.88\,\text{V}$ and $2.04\,\text{V}$.

**Formula:** At the threshold voltage $eU_\text{k} = hf$ and $c = f\lambda$, so $$
\begin{aligned}
eU_\text{k} &= hf \\
&= \frac{hc}{\lambda} \\
h &= \frac{eU_\text{k}\lambda}{c}
\end{aligned}
$$, and the deviation is $\dfrac{h - h_0}{h_0} \cdot 100\,\%$, where $h_0 = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$ (accepted value)

**Conversions:** $\lambda = 630\,\text{nm} = 630 \cdot 10^{-9}\,\text{m}$; $1\,\text{C} \cdot 1\,\text{V} = 1\,\text{J}$

**Substitution:** For Aino’s value $$
\begin{aligned}
eU_\text{k}\lambda &= 1.602 \cdot 10^{-19}\,\text{C} \\
&\cdot 1.74\,\text{V} \\
&\cdot 630 \cdot 10^{-9}\,\text{m} \\
&= 1.7561 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, so $h = \dfrac{1.7561 \cdot 10^{-25}\,\text{J}\,\text{m}}{2.998 \cdot 10^8\,\text{m/s}} = 5.858 \cdot 10^{-34}\,\text{J}\,\text{s}$, Eero’s value similarly $6.329 \cdot 10^{-34}\,\text{J}\,\text{s}$, and for Salla’s value $$
\begin{aligned}
eU_\text{k}\lambda &= 1.602 \cdot 10^{-19}\,\text{C} \\
&\cdot 2.04\,\text{V} \\
&\cdot 630 \cdot 10^{-9}\,\text{m} \\
&= 2.0589 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$, so $h = \dfrac{2.0589 \cdot 10^{-25}\,\text{J}\,\text{m}}{2.998 \cdot 10^8\,\text{m/s}} = 6.868 \cdot 10^{-34}\,\text{J}\,\text{s}$. Salla’s deviation is $\dfrac{6.868 - 6.626}{6.626} \cdot 100\,\% = 3.65\,\%$.

**Answer:** Salla’s Planck constant deviates from the accepted value by $3.65\,\%$ upwards, three significant figures like the voltages. The other results are, for Aino, $5.86 \cdot 10^{-34}\,\text{J}\,\text{s}$ ($-11.6\,\%$) and, for Eero, $6.33 \cdot 10^{-34}\,\text{J}\,\text{s}$ ($-4.5\,\%$). Part b): Aino’s and Salla’s reading methods are incorrect because the result depends on the current chosen.

Aino’s reading is too small because the current $0.1\,\text{mA}$ already flows before the threshold given by the extension of the line, and Salla’s too large because at the current $10\,\text{mA}$ the electrons need extra voltage, on top of the threshold, to make the current larger. Eero’s method does not depend on the current chosen.

Salla’s value happens to come closer to the accepted value because her extra $0.16\,\text{V}$ or so cancels the fact that the threshold voltage is in this data set about $0.1\,\text{V}$ smaller than $\tfrac{hf}{e}$, and overshoots it a little.

A result close to the table value does not prove the reading method correct; the remaining difference of the extension of the line disappears from the slope.

**Reasonableness:** Eero’s $h$ still deviates from the accepted value by $-4.5\,\%$, and the difference is exactly the difference of about $0.1\,\text{V}$ mentioned in the chapter ($\tfrac{hc}{e\lambda} = 1.97\,\text{V}$ and Eero’s $1.88\,\text{V}$), so it should not be regarded as an incorrect reading method. The direction agrees: $5.86 < 6.33 < 6.87$ corresponds to the order of the voltages $1.74\,\text{V} < 1.88\,\text{V} < 2.04\,\text{V}$.

## fy8-6-L2-07
**Given:** the table of the spectrum, where $I_\text{rel}$ is at its greatest, $1.00$, at $630\,\text{nm}$ and half of the maximum, $0.50$, at $620\,\text{nm}$ and $640\,\text{nm}$; $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Find:** the wavelength $\lambda_\text{p}$ of the peak, the width $\Delta\lambda$ of the spectrum and the difference $\Delta E$ between the energies of the photons in electronvolts
**Principle:** The spectrum of an LED is a narrow band, not a single line. The peak is given as the wavelength because it is a measurable and repeatable value, whereas the eye’s impression of the shade of a colour varies. The energy of a photon is $E = \tfrac{hc}{\lambda}$, so photons of different wavelengths have different energies.
**Reading the graph:** In the graph $I_\text{rel}(\lambda)$ drawn on paper, the greatest intensity $1.00$ is at $630\,\text{nm}$, so $\lambda_\text{p} = 630\,\text{nm}$. The intensity is half of the maximum, $0.50$, at $\lambda_1 = 620\,\text{nm}$ and $\lambda_2 = 640\,\text{nm}$, so the width is $\Delta\lambda = 640\,\text{nm} - 620\,\text{nm} = 20\,\text{nm}$.

The width of a laser diode is about $1\,\text{nm}$, so the band of the LED is about $20$ times wider.

**Formula:** The photon energy is $E = hf$ and $c = f\lambda$. The difference of two photon energies is $\Delta E = E_1 - E_2$, so $$
\begin{aligned}
\Delta E &= E_1 - E_2 \\
&= hf_1 - hf_2 \\
&= \frac{hc}{\lambda_1} - \frac{hc}{\lambda_2}
\end{aligned}
$$

**Conversions:** $\lambda_1 = 620 \cdot 10^{-9}\,\text{m}$, $\lambda_2 = 640 \cdot 10^{-9}\,\text{m}$; energies from joules to electronvolts by dividing by $1.602 \cdot 10^{-19}\,\tfrac{\text{J}}{\text{eV}}$

**Substitution:** $hc = 1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}$, so $\dfrac{hc}{\lambda_1} = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{620 \cdot 10^{-9}\,\text{m}} = 3.2040 \cdot 10^{-19}\,\text{J} = 2.0000\,\text{eV}$ and $\dfrac{hc}{\lambda_2} = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{640 \cdot 10^{-9}\,\text{m}} = 3.1039 \cdot 10^{-19}\,\text{J} = 1.9375\,\text{eV}$, so $\Delta E = 2.0000\,\text{eV} - 1.9375\,\text{eV} = 0.0625\,\text{eV}$

**Answer:** $\Delta E \approx 0.06\,\text{eV}$. Significant figures are lost in the difference of two nearly equal energies: an uncertainty of $0.5\,\text{nm}$ in the wavelengths gives a difference of $0.059\ldots0.066\,\text{eV}$. An LED is not monochromatic because the energies of its photons vary: the intensity is at least half of the maximum when the energy of a photon is between $1.94\,\text{eV}$ and $2.00\,\text{eV}$, and these photons make up the main part of the spectrum.

The energy of a photon at the peak is about $1.97\,\text{eV}$. The energy gap is a property of the material, but the electrons and holes in the bands are at slightly different energies because of thermal motion, so the energies of the photons are distributed over a narrow interval around the energy gap.

**Reasonableness:** With round numbers $1240 : 620 - 1240 : 640 \approx 2.00 - 1.94 = 0.06\,\text{eV}$. The difference is about $3\,\%$ of the energy of a photon at the peak, $1.97\,\text{eV}$, which fits a narrow but not infinitely narrow band.

## fy8-6-L2-08
**Find:** which conclusion from the data of the five LEDs is justified.
**Principle:** At the threshold voltage the energy gained by an electron is approximately the energy of a photon, $eU_\text{k} \approx hf$, so in the model the slope of the graph $(f, U_\text{k})$ is $k \approx \tfrac{h}{e}$ and the estimate of the Planck constant is $h \approx ek$.

The uncertainty of the slope transfers to the Planck constant with the same factor, $\Delta h = e\,\Delta k$. The result agrees with the accepted value if the accepted value is between $h - \Delta h$ and $h + \Delta h$.

**Model answer:** The Planck constant and its uncertainty:

$$\begin{aligned}
&h = ek \\
&= 1.602 \cdot 10^{-19}\,\text{C} \\
&\quad \cdot 3.98 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&= 6.376 \cdot 10^{-34}\,\text{J}\,\text{s}
\end{aligned}$$

$$\begin{aligned}
&\Delta h = e\,\Delta k \\
&= 1.602 \cdot 10^{-19}\,\text{C} \\
&\quad \cdot 0.21 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&= 0.336 \cdot 10^{-34}\,\text{J}\,\text{s}
\end{aligned}$$

The result of the group is $h = (6.38 \pm 0.34) \cdot 10^{-34}\,\text{J}\,\text{s}$, that is, the interval is $(6.04\text{–}6.71) \cdot 10^{-34}\,\text{J}\,\text{s}$. The difference from the accepted value is

$$\begin{aligned}
&6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\quad - 6.376 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&= 0.25 \cdot 10^{-34}\,\text{J}\,\text{s},
\end{aligned}$$

which is smaller than $\Delta h$. So the accepted value is within the interval of the group, and the Planck constant of the group agrees with the accepted value.

The points also fit the line. For the red LED the line gives the voltage

$$\begin{aligned}
&3.98 \cdot 10^{-15}\,\text{V}\,\text{s} \cdot 4.76 \cdot 10^{14}\,\text{Hz} \\
&\quad - 0.07\,\text{V} \\
&= 1.82\,\text{V},
\end{aligned}$$

and the measured $1.85\,\text{V}$ differs from it by less than the measurement uncertainty $0.05\,\text{V}$.

The other conclusions are not justified. The line does not have to pass through the origin, because the measured threshold voltage differs from the value $\tfrac{hf}{e}$; when the difference is about the same for all LEDs, it mainly shifts the line and hardly changes the slope.

A systematic error cannot be concluded, because the difference $0.25 \cdot 10^{-34}\,\text{J}\,\text{s}$ is within the uncertainty $0.34 \cdot 10^{-34}\,\text{J}\,\text{s}$. Nor can the difference be compared directly with the uncertainty $\Delta k$ of the slope, because it has a different unit; the comparison is made with the uncertainty of the Planck constant, $\Delta h = e\,\Delta k$.

## fy8-6-L3-04
**Given:** the wavelengths and measured voltages of five LEDs from the table, zero-point error $+0.05\,\text{V}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$, accepted $h_0 = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$
**Find:** the Planck constant $h$ from the slope of the line in the unit $\text{J}\,\text{s}$, and the effect of the correction on the line and on the result of a single LED
**Principle:** At the threshold voltage $eU_\text{k} \approx hf$, so $U_\text{k}$ is approximately a straight line with respect to the frequency, with the slope about $\tfrac{h}{e}$ in the model. The zero-point error of the meter adds the same constant $0.05\,\text{V}$ to every voltage.

Adding a constant shifts the line upwards but does not change its slope, so the error shows in the intercept.

**Reading the graph:** The frequencies are $4.759$, $5.081$, $5.260$, $5.710$ and $6.447$ in the unit $10^{14}\,\text{Hz}$. A fit to all five measured points gives the slope $m = 4.208 \cdot 10^{-15}\,\text{V}\,\text{s}$ and the intercept $b = -0.062\,\text{V}$. A fit to the corrected voltages $U = U_\text{measured} - 0.05\,\text{V}$ gives the same slope $4.208 \cdot 10^{-15}\,\text{V}\,\text{s}$ and the intercept $-0.112\,\text{V}$.

**Formula:** The frequency is $f = \dfrac{c}{\lambda}$ and at the threshold voltage $eU_\text{k} \approx hf$, so $U_\text{k} \approx \dfrac{h}{e}\,f + b$. The slope is $k = \dfrac{\Delta U_\text{k}}{\Delta f} \approx \dfrac{h}{e}$, so $h = ek$. For a single LED $eU_\text{k} = hf = \dfrac{hc}{\lambda}$, so $h = \dfrac{eU_\text{k}\lambda}{c}$.

**Conversions:** $\lambda = 630 \cdot 10^{-9}\,\text{m}$ etc.; $\tfrac{\text{V}}{\text{Hz}} = \text{V}\,\text{s}$ and $1\,\text{C} \cdot 1\,\text{V} = 1\,\text{J}$

**Substitution:** $$
\begin{aligned}
h &= 1.602 \cdot 10^{-19}\,\text{C} \\
&\cdot 4.208 \cdot 10^{-15}\,\text{V}\,\text{s} \\
&= 6.742 \cdot 10^{-34}\,\text{J}\,\text{s}
\end{aligned}
$$, deviation $\dfrac{6.742 - 6.626}{6.626} \cdot 100\,\% = 1.7\,\%$. For the red LED of $630\,\text{nm}$ before the correction $$
\begin{aligned}
eU_\text{k}\lambda &= 1.602 \cdot 10^{-19}\,\text{C} \\
&\cdot 1.93\,\text{V} \\
&\cdot 630 \cdot 10^{-9}\,\text{m} \\
&= 1.9479 \cdot 10^{-25}\,\text{J}\,\text{m}
\end{aligned}
$$ and $h = \dfrac{1.9479 \cdot 10^{-25}\,\text{J}\,\text{m}}{2.998 \cdot 10^8\,\text{m/s}} = 6.497 \cdot 10^{-34}\,\text{J}\,\text{s}$, and after the correction ($1.88\,\text{V}$) $6.329 \cdot 10^{-34}\,\text{J}\,\text{s}$.

**Answer:** $6.74 \cdot 10^{-34}\,\text{J}\,\text{s}$, three significant figures like the voltages; it deviates from the accepted value by $1.7\,\%$. The correction changed the intercept from $-0.062\,\text{V}$ to $-0.112\,\text{V}$ but not the slope.

Justification for the slope: the zero-point error is a constant, so the slope does not depend on it, and the $h$ given by the line is the same before and after the correction.

The $h$ of a single LED, on the other hand, changes: the zero-point error $0.05\,\text{V}$ is about $2.6\,\%$ of the voltage $1.93\,\text{V}$, and the result for the red LED changes by the same amount.

Even the corrected value of a single LED is $4.5\,\%$ too small, because the measured threshold voltage is usually slightly smaller than $\tfrac{hf}{e}$; the corrected intercept $-0.112\,\text{V}$ shows this difference of about $0.1\,\text{V}$.

When the difference is almost the same for all the LEDs, fitting the line removes most of its effect on the slope, so the Planck constant is determined from the slope and not from a single LED.

**Reasonableness:** From the outermost points $$
\begin{aligned}
&(2.64\,\text{V} - 1.93\,\text{V}) \\
&: (6.447 \cdot 10^{14}\,\text{Hz} \\
&- 4.759 \cdot 10^{14}\,\text{Hz}) \\
&= 4.21 \cdot 10^{-15}\,\text{V}\,\text{s}
\end{aligned}
$$, the same as the slope of the fit. The corrected intercept $-0.11\,\text{V}$ is of the same order of magnitude as the difference of about $0.1\,\text{V}$ mentioned in the chapter.

## fy8-6-L3-05
**Given:** calibration line $U_\text{k} = kf + b$, $k = 4.15 \cdot 10^{-15}\,\text{V}\,\text{s}$, $b = -0.10\,\text{V}$; the unknown LED’s $U_\text{k} = 2.46\,\text{V}$ ($\pm 0.05\,\text{V}$), spectrometer peak $483\,\text{nm}$; $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^8\,\text{m/s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Find:** the wavelength $\lambda$ of the light of the unknown LED in nanometres using the calibration line, and its uncertainty
**Principle:** LEDs measured with the same method lie on the same line $U_\text{k}(f)$, so the frequency of the unknown LED is obtained by solving $f$ from the equation of the line.

The line also contains the constant difference $b$ between the measured threshold voltage and the value $\tfrac{hf}{e}$, so it is more accurate than the equation $eU_\text{k} = \tfrac{hc}{\lambda}$, which assumes $b = 0$.

**Formula:** $U_\text{k} = kf + b$, so $f = \dfrac{U_\text{k} - b}{k}$ and $\lambda = \dfrac{c}{f}$. Uncertainty: $\Delta f = \dfrac{\Delta U}{k}$ and $\Delta\lambda = \lambda\,\dfrac{\Delta f}{f}$. Comparison: $eU_\text{k} = hf$ and $c = f\lambda$, so $\lambda = \dfrac{hc}{eU_\text{k}}$.

**Conversions:** Not needed in part a); the results from metres to nanometres, $1\,\text{m} = 10^{9}\,\text{nm}$.

**Substitution:** $f = \dfrac{2.46\,\text{V} - (-0.10\,\text{V})}{4.15 \cdot 10^{-15}\,\text{V}\,\text{s}} = 6.169 \cdot 10^{14}\,\text{Hz}$ and $\lambda = \dfrac{2.998 \cdot 10^8\,\text{m/s}}{6.169 \cdot 10^{14}\,\text{Hz}} = 4.860 \cdot 10^{-7}\,\text{m} = 486.0\,\text{nm}$. Directly from the formula $\lambda = \dfrac{1.9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{1.602 \cdot 10^{-19}\,\text{C} \cdot 2.46\,\text{V}} = 5.041 \cdot 10^{-7}\,\text{m} = 504.1\,\text{nm}$. Uncertainty: $\Delta f = \dfrac{0.05\,\text{V}}{4.15 \cdot 10^{-15}\,\text{V}\,\text{s}} = 1.205 \cdot 10^{13}\,\text{Hz}$ and $\Delta\lambda = 486.0\,\text{nm} \cdot \dfrac{1.205 \cdot 10^{13}\,\text{Hz}}{6.169 \cdot 10^{14}\,\text{Hz}} = 9.5\,\text{nm}$.

**Answer:** $\lambda = 486\,\text{nm}$, three significant figures like the slope $4.15 \cdot 10^{-15}\,\text{V}\,\text{s}$. The uncertainty is $\Delta\lambda \approx 10\,\text{nm}$, so $\lambda = (486 \pm 10)\,\text{nm}$. The calibration line differs from the spectrometer result $483\,\text{nm}$ by only $0.6\,\%$, whereas the direct formula $eU_\text{k} = \tfrac{hc}{\lambda}$ gives $504\,\text{nm}$, $4.4\,\%$ too much.

The line is the better method because it takes into account the constant difference $b = -0.10\,\text{V}$: the measured threshold voltage is about $0.1\,\text{V}$ smaller than $\tfrac{hf}{e}$, and the formula assumes that the difference is zero.

**Reasonableness:** Check backwards: $\tfrac{hc}{e\lambda} = 1240\,\text{V}\,\text{nm} : 486\,\text{nm} = 2.55\,\text{V}$, and subtracting the difference $0.10\,\text{V}$ from this gives $2.45\,\text{V}$, close to the measured value $2.46\,\text{V}$. The spectrometer result $483\,\text{nm}$ is within the uncertainty interval $476\,\text{nm}$–$496\,\text{nm}$, but the result of the direct formula, $504\,\text{nm}$, is not.

## fy8-6-L2-09
**Given:** the fitted line of the figure, on which $U_\text{k} = 2.30\,\text{V}$; the speed of light $c = 2.998 \cdot 10^8\,\text{m/s}$
**Find:** the peak wavelength $\lambda$ of the LED in nanometres and the colour of the LED
**Principle:** The fitted line describes how the threshold voltage of the group's LEDs depends on the frequency, so a frequency that belongs to a given threshold voltage can be read from the line. Wavelength and frequency are connected by $c = f\lambda$, because light is an electromagnetic wave.
**Reading the graph:** The horizontal grid line $U_\text{k} = 2.30\,\text{V}$ meets the fitted line at the vertical grid line $5.8$. The unit of the frequency axis is $10^{14}\,\text{Hz}$, so the frequency read is $f = 5.8 \cdot 10^{14}\,\text{Hz}$.

Check from the points of the line: it passes through $(4.6;\ 1.80)$ and $(7.0;\ 2.80)$, and the voltage rises by $1.00\,\text{V}$ when the frequency rises by $2.4 \cdot 10^{14}\,\text{Hz}$.

**Formula:** The speed of light is $c = f\lambda$, so $\lambda = \dfrac{c}{f}$.

**Conversions:** The frequency is $f = 5.8 \cdot 10^{14}\,\text{Hz}$. The result is converted from metres to nanometres: $1\,\text{m} = 10^9\,\text{nm}$.

**Substitution:** $\lambda = \dfrac{2.998 \cdot 10^8\,\text{m/s}}{5.8 \cdot 10^{14}\,\text{Hz}} = 5.169 \cdot 10^{-7}\,\text{m}$. In nanometres $5.169 \cdot 10^{-7}\,\text{m} = 5.169 \cdot 10^{-7} \cdot 10^9\,\text{nm} = 516.9\,\text{nm}$.

**Answer:** $\lambda \approx 520\,\text{nm}$ (calculated $516.9\,\text{nm}$), two significant figures like the frequency read from the graph, $5.8 \cdot 10^{14}\,\text{Hz}$. The wavelength is in the region of green light, so the LED is green.

**Reasonableness:** The peak wavelength of a green LED is about $500$–$550\,\text{nm}$ and its threshold voltage about $2.3\,\text{V}$, so the result fits. With round numbers $c : f$ is about $5 \cdot 10^{-7}\,\text{m}$. For $2.30\,\text{V}$ the formula would give the wavelength $\tfrac{hc}{eU_\text{k}} = 539\,\text{nm}$; the measured line gives a shorter wavelength because the measured threshold voltage is lower than $\tfrac{hc}{e\lambda}$.

## fy8-6-L2-10
**Given:** the fitted line of the figure, $f = 7.0 \cdot 10^{14}\,\text{Hz}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $e = 1.602 \cdot 10^{-19}\,\text{C}$
**Find:** the difference $\Delta U$ in volts between $\tfrac{hf}{e}$ of the model and the threshold voltage read from the line, and a verbal explanation
**Principle:** In the simple model the energy $eU_\text{k}$ of an electron is the energy $hf$ of one photon, so $U_\text{k} = \tfrac{hf}{e}$. The measured threshold voltage is an approximation found by a method, so it is compared with the model.
**Reading the graph:** The vertical grid line $f = 7.0 \cdot 10^{14}\,\text{Hz}$ meets the fitted line at the horizontal grid line $2.80\,\text{V}$. The threshold voltage read is $U_\text{line} = 2.80\,\text{V}$. The line does not pass through the origin: its extension would cross the vertical axis about $0.12\,\text{V}$ below zero.
**Formula:** The model gives $eU_\text{model} = hf$, so $U_\text{model} = \dfrac{hf}{e}$, and the difference is $\Delta U = U_\text{model} - U_\text{line}$.
**Conversions:** None needed: $f$ is already in hertz and $1\,\tfrac{\text{J}}{\text{C}} = 1\,\text{V}$.
**Substitution:** First the photon energy: $hf = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 7.0 \cdot 10^{14}\,\text{Hz} = 4.638 \cdot 10^{-19}\,\text{J}$. Then the model: $U_\text{model} = \dfrac{4.638 \cdot 10^{-19}\,\text{J}}{1.602 \cdot 10^{-19}\,\text{C}} = 2.895\,\text{V}$. Finally the difference: $\Delta U = 2.895\,\text{V} - 2.80\,\text{V} = 0.095\,\text{V}$.
**Answer:** $\Delta U \approx 0.10\,\text{V}$. The voltage read from the line, $2.80\,\text{V}$, is known to hundredths of a volt, so the difference is also given to hundredths (calculator result $0.095\,\text{V}$). The measured value is about $0.1\,\text{V}$ lower than the model.
**Model answer (c):** The model assumes that all the energy $eU_\text{k}$ the electron gets becomes one photon. In a real LED the threshold voltage is an approximation found by a method: the structure and material of the LED, the temperature, the chosen current range and the place where the line is fitted all affect it.

The electrons also get a little energy from thermal motion. So the measured voltage is usually a little lower, and the difference varies from one LED to another.

**Reasonableness:** The difference $0.095\,\text{V}$ is about $3\,\%$ of the voltage $2.9\,\text{V}$ and of the same order as in the data of the chapter, about $0.1\,\text{V}$. With round numbers $1240 : 430 = 2.9\,\text{V}$, when $\lambda = \tfrac{c}{f} \approx 430\,\text{nm}$.

## fy8-6-L2-11
**Given:** current–voltage measurements

**Asked:** the threshold voltage $U_\text{k}$

**Principle:** The threshold voltage is found by extending the straight line fitted to the straight part of the graph to the voltage axis, where $I = 0$.

**Reading the graph:** The line passes through the points $(2.70\,\text{V};\ 1.0\,\text{mA})$ and $(3.00\,\text{V};\ 7.0\,\text{mA})$, and its extension crosses the voltage axis at $2.65\,\text{V}$.

**Formula:** slope of the line $k = \tfrac{\Delta I}{\Delta U}$ and $U_\text{k} = U_1 - \tfrac{I_1}{k}$, where $(U_1, I_1)$ is a point on the line.

**Conversions:** none needed: the voltages are in volts and the currents in milliamperes, and the unit of current cancels.

**Substitution:** $k = \tfrac{7.0\,\text{mA} - 1.0\,\text{mA}}{3.00\,\text{V} - 2.70\,\text{V}} = 20\,\tfrac{\text{mA}}{\text{V}}$ and $U_\text{k} = 2.70\,\text{V} - \tfrac{1.0\,\text{mA}}{20\,\text{mA/V}} = 2.65\,\text{V}$.

**Answer:** the threshold voltage is about $2.65\,\text{V}$.

**Reasonableness:** the energy of a photon of blue light is about $2.6\,\text{eV}$, so the threshold voltage should be about $2.6\,\text{V}$.

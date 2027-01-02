## fy8-16-L1-01
**Given:** wavelength of the $\text{H}\beta$ line in the laboratory $\lambda_0 = 486.1\,\text{nm}$ and in the spectrum of the galaxy $\lambda = 511.0\,\text{nm}$

**Asked:** the redshift $z$, a pure number without a unit

**Principle:** In the light of the galaxy we see the same hydrogen line as in the laboratory, but shifted to a longer wavelength. Redshift is the change in wavelength relative to the laboratory wavelength of the line.

**Formula:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$

**Conversions:** None needed: both wavelengths are in nanometres, and the unit cancels.

**Substitution:** $z = \dfrac{511.0\,\text{nm} - 486.1\,\text{nm}}{486.1\,\text{nm}} = \dfrac{24.9\,\text{nm}}{486.1\,\text{nm}} = 0.05122$

**Answer:** $0.0512$, three significant figures, as in the wavelength difference $24.9\,\text{nm}$.

**Reasonableness:** The line shifted by about $25\,\text{nm}$, about five percent of its wavelength, so $z \approx 0.05$ is of the right order of magnitude. The redshift is positive because the line shifted to a longer wavelength.

## fy8-16-L1-02
**Given:** redshift $z = 0.0250$, speed of light $c = 2.998 \cdot 10^{5}\,\text{km/s}$

**Asked:** the recession speed $v$ in kilometres per second

**Principle:** When the redshift is small, about $z < 0.1$, the recession speed of a galaxy is the product of the redshift and the speed of light. Here $z = 0.0250$ is small, so the equation holds.

**Formula:** $v = c\,z$

**Conversions:** None needed: the speed of light is already in kilometres per second, and the redshift is a pure number.

**Substitution:** $v = 2.998 \cdot 10^{5}\,\text{km/s} \cdot 0.0250 = 7495\,\text{km/s}$

**Answer:** $7.50 \cdot 10^{3}\,\text{km/s}$, three significant figures, as in the redshift $0.0250$.

**Reasonableness:** A redshift of $0.025$ means that the speed is $2.5\,\%$ of the speed of light: $$
\begin{aligned}
&0.025 \cdot 300\,000\,\text{km/s} \\
&= 7500\,\text{km/s}
\end{aligned}
$$. The speed is much smaller than the speed of light, as it should be for a small redshift.

## fy8-16-L1-03
**Given:** distance of the galaxy $d = 120\,\text{Mpc}$, Hubble constant $H_0 = 70\,\tfrac{\text{km/s}}{\text{Mpc}}$

**Asked:** the recession speed $v$ in kilometres per second

**Principle:** According to the Hubble–Lemaître law, the recession speed of a galaxy is directly proportional to its distance, because the expansion of space increases, on average, the distances between distant galaxies in the same proportion. The own motion of the galaxy is ignored.

**Formula:** $v = H_0\,d$

**Conversions:** None needed: the distance is in megaparsecs, so the megaparsec cancels and the speed comes out in kilometres per second.

**Substitution:** $v = 70\,\tfrac{\text{km/s}}{\text{Mpc}} \cdot 120\,\text{Mpc} = 8400\,\text{km/s}$

**Answer:** $8.4 \cdot 10^{3}\,\text{km/s}$, two significant figures, as in the Hubble constant $70\,\tfrac{\text{km/s}}{\text{Mpc}}$.

**Reasonableness:** For every megaparsec the speed grows by $70\,\text{km/s}$, so at $100\,\text{Mpc}$ the speed is $7000\,\text{km/s}$ and at $120\,\text{Mpc}$ a little more. The speed is less than $3\,\%$ of the speed of light.

## fy8-16-L1-04
**Given:** recession speed $v = 5250\,\text{km/s}$, Hubble constant $H_0 = 70\,\tfrac{\text{km/s}}{\text{Mpc}}$

**Asked:** the distance of the galaxy $d$ in megaparsecs

**Principle:** According to the Hubble–Lemaître law, the speed is directly proportional to the distance. When the speed is known, the distance is obtained by dividing the speed by the Hubble constant. The own motion of the galaxy is ignored.

**Formula:** $v = H_0\,d$, so $d = \dfrac{v}{H_0}$

**Conversions:** None needed: kilometres per second cancel, and the distance comes out in megaparsecs.

**Substitution:** $d = \dfrac{5250\,\text{km/s}}{70\,\tfrac{\text{km/s}}{\text{Mpc}}} = 75\,\text{Mpc}$

**Answer:** $75\,\text{Mpc}$, two significant figures, as in the Hubble constant $70\,\tfrac{\text{km/s}}{\text{Mpc}}$.

**Reasonableness:** Check by multiplying: $70\,\tfrac{\text{km/s}}{\text{Mpc}} \cdot 75\,\text{Mpc} = 5250\,\text{km/s}$, the same as the given speed. The distance is of the same order of magnitude as nearby galaxy clusters, tens of megaparsecs.

## fy8-16-L1-05
**Given:** wavelength $\lambda = 1.06\,\text{mm}$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^{8}\,\text{m/s}$, $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$

**Asked:** the energy of the photon $E$ in the unit $10^{-3}\,\text{eV}$

**Principle:** The background radiation is electromagnetic radiation whose energy is quantised into photons (chapter *The photoelectric effect and the photon*). The energy of a photon is inversely proportional to its wavelength.

**Formula:** $E = hf$ and $$
\begin{aligned}
&f = \dfrac{c}{\lambda} \\
&E = h\,\dfrac{c}{\lambda} \\
&= \dfrac{hc}{\lambda}
\end{aligned}
$$

**Conversions:** $1.06\,\text{mm} = 1.06 \cdot 10^{-3}\,\text{m}$. To change from joules to electronvolts, substitute $1\,\text{J} = \dfrac{1}{1.602 \cdot 10^{-19}}\,\text{eV}$.

**Substitution:** $$
\begin{aligned}
E &= 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot \dfrac{2.998 \cdot 10^{8}\,\text{m/s}}{1.06 \cdot 10^{-3}\,\text{m}} \\
&= 1.8740 \cdot 10^{-22}\,\text{J} \\
&= \dfrac{1.8740 \cdot 10^{-22}}{1.602 \cdot 10^{-19}}\,\text{eV} \\
&= 1.1698 \cdot 10^{-3}\,\text{eV}
\end{aligned}
$$

**Answer:** $1.17 \cdot 10^{-3}\,\text{eV}$, three significant figures, as in the wavelength $1.06\,\text{mm}$.

**Reasonableness:** A photon of visible light has an energy of $1.7$–$3.3\,\text{eV}$ and a wavelength of about $500\,\text{nm}$. The wavelength of the background radiation is about $2000$ times longer, so the energy is about $2000$ times smaller: $2\,\text{eV} : 2000 = 1 \cdot 10^{-3}\,\text{eV}$.

## fy8-16-L2-01
**Given:** the $\text{H}\alpha$ line in the laboratory $\lambda_0 = 656.3\,\text{nm}$ and in the spectrum of the galaxy $\lambda = 671.0\,\text{nm}$, $H_0 = 70\,\tfrac{\text{km/s}}{\text{Mpc}}$, $c = 2.998 \cdot 10^{5}\,\text{km/s}$

**Asked:** the distance of the galaxy $d$ in megaparsecs

**Principle:** The shift of the line gives the redshift $z$, and from it the recession speed $v = cz$, because the redshift is small. According to the Hubble–Lemaître law, the speed is proportional to the distance, so the distance is the speed divided by the Hubble constant.

**Formula:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$ and $$
\begin{aligned}
&v = c\,z \\
&v = H_0\,d \\
&d = \dfrac{v}{H_0} \\
&= \dfrac{c\,z}{H_0} \\
&= \dfrac{c\,(\lambda - \lambda_0)}{H_0\,\lambda_0}
\end{aligned}
$$

**Conversions:** None needed: the nanometres cancel in the redshift, and the kilometres per second cancel when the speed is divided by the Hubble constant.

**Substitution:** $z = \dfrac{671.0\,\text{nm} - 656.3\,\text{nm}}{656.3\,\text{nm}} = \dfrac{14.7\,\text{nm}}{656.3\,\text{nm}} = 0.022398$, $v = 2.998 \cdot 10^{5}\,\text{km/s} \cdot 0.022398 = 6715\,\text{km/s}$ and $d = \dfrac{6715\,\text{km/s}}{70\,\tfrac{\text{km/s}}{\text{Mpc}}} = 95.93\,\text{Mpc}$

**Answer:** $96\,\text{Mpc}$, two significant figures, as in the Hubble constant $70\,\tfrac{\text{km/s}}{\text{Mpc}}$.

**Reasonableness:** The redshift $z \approx 0.022$ is small, so $v = cz$ holds. With the estimate $v \approx 0.022 \cdot 300\,000\,\text{km/s} = 6600\,\text{km/s}$ and $6600 : 70 \approx 94$, close to the result.

## fy8-16-L2-02
**Given:** Hubble constant $H_0 = 67.4\,\tfrac{\text{km/s}}{\text{Mpc}}$, $1\,\text{Mpc} = 3.086 \cdot 10^{19}\,\text{km}$, $1\,\text{a} = 3.156 \cdot 10^{7}\,\text{s}$

**Asked:** the estimate of the age of the universe $t$ in billions of years

**Principle:** If the speed of the expansion has stayed the same, a galaxy that is now at distance $d$ and recedes at the speed $v = H_0\,d$ was in the same place as we were a time $t = \tfrac{d}{v}$ ago. The distance cancels, so the time is the same for all galaxies.

**Formula:** $t = \dfrac{d}{v}$ and $$
\begin{aligned}
&v = H_0\,d \\
&t = \dfrac{d}{H_0\,d} \\
&= \dfrac{1}{H_0}
\end{aligned}
$$

**Conversions:** For the megaparsec, substitute $1\,\text{Mpc} = 3.086 \cdot 10^{19}\,\text{km}$ so that the kilometres cancel, and change seconds into years by substituting $1\,\text{s} = \dfrac{1}{3.156 \cdot 10^{7}}\,\text{a}$.

**Substitution:** $t = \dfrac{1\,\text{Mpc}}{67.4\,\text{km/s}} = \dfrac{3.086 \cdot 10^{19}\,\text{km}}{67.4\,\text{km/s}} = 4.5786 \cdot 10^{17}\,\text{s} = \dfrac{4.5786 \cdot 10^{17}}{3.156 \cdot 10^{7}}\,\text{a} = 1.4508 \cdot 10^{10}\,\text{a}$

**Answer:** $14.5 \cdot 10^{9}\,\text{a}$, that is, about $14.5$ billion years, three significant figures, as in the Hubble constant $67.4\,\tfrac{\text{km/s}}{\text{Mpc}}$.

**Reasonableness:** With $70\,\tfrac{\text{km/s}}{\text{Mpc}}$ the estimate is about $14.0$ billion years; a smaller Hubble constant means slower expansion and therefore a longer time. The accurate age of $13.8$ billion years is close, because the expansion first slowed down and then accelerated.

## fy8-16-L2-03
**Given:** present wavelength $\lambda_\text{now} = 1.06\,\text{mm}$, stretching factor $1100$, $h = 6.626 \cdot 10^{-34}\,\text{J}\,\text{s}$, $c = 2.998 \cdot 10^{8}\,\text{m/s}$, $1\,\text{eV} = 1.602 \cdot 10^{-19}\,\text{J}$

**Asked:** the energy of a photon $E$ when the radiation was released, in electronvolts

**Principle:** The expansion has stretched every wavelength by a factor of $1100$, so when it was released, the wavelength was $1100$ times shorter than now. The energy of a photon is obtained from the wavelength, as in the chapter *The photoelectric effect and the photon*.

**Formula:** $\lambda = \dfrac{\lambda_\text{now}}{1100}$ and $$
\begin{aligned}
&E = hf \\
&f = \dfrac{c}{\lambda} \\
&E = \dfrac{hc}{\lambda} \\
&= \dfrac{1100\,hc}{\lambda_\text{now}}
\end{aligned}
$$

**Conversions:** $1.06\,\text{mm} = 1.06 \cdot 10^{-3}\,\text{m}$, and to change from joules to electronvolts, substitute $1\,\text{J} = \dfrac{1}{1.602 \cdot 10^{-19}}\,\text{eV}$.

**Substitution:** $\lambda = \dfrac{1.06 \cdot 10^{-3}\,\text{m}}{1100} = 9.636 \cdot 10^{-7}\,\text{m}$ and $$
\begin{aligned}
E &= 6.626 \cdot 10^{-34}\,\text{J}\,\text{s} \\
&\cdot \dfrac{2.998 \cdot 10^{8}\,\text{m/s}}{9.636 \cdot 10^{-7}\,\text{m}} \\
&= 2.0615 \cdot 10^{-19}\,\text{J} \\
&= \dfrac{2.0615 \cdot 10^{-19}}{1.602 \cdot 10^{-19}}\,\text{eV} \\
&= 1.287\,\text{eV}
\end{aligned}
$$

**Answer:** $1.3\,\text{eV}$, two significant figures, as in the stretching factor $1100$.

**Reasonableness:** The wavelength $964\,\text{nm}$ is near-infrared, a little below the limit of visible light, $1.7\,\text{eV}$. A typical photon was therefore much weaker than the $13.6\,\text{eV}$ needed to ionise hydrogen. However, there are vastly more photons than atoms, so the atoms stayed ionised for as long as there were enough of the rare photons above $13.6\,\text{eV}$.

When the temperature fell to about $3000\,\text{K}$, there were too few of them, the electrons bound to atoms and the light could travel freely.

## fy8-16-L2-04
**Given:** galaxy A: $d_\text{A} = 42.0\,\text{Mpc}$, $v_\text{A} = 2950\,\text{km/s}$; galaxy B: $v_\text{B} = 11\,300\,\text{km/s}$

**Asked:** the distance of galaxy B, $d_\text{B}$, in megaparsecs

**Principle:** According to the Hubble–Lemaître law, all galaxies have the same Hubble constant, so the ratio of speed to distance is the same: the number of times faster a galaxy recedes is the number of times farther away it is. The own motion of the galaxies is ignored.

**Formula:** $v = H_0\,d$ and $$
\begin{aligned}
&H_0 = \dfrac{v_\text{A}}{d_\text{A}} \\
&H_0 = \dfrac{v_\text{B}}{d_\text{B}} \\
&\dfrac{v_\text{B}}{d_\text{B}} = \dfrac{v_\text{A}}{d_\text{A}} \\
&d_\text{B} = d_\text{A} \cdot \dfrac{v_\text{B}}{v_\text{A}}
\end{aligned}
$$

**Conversions:** None needed: the unit of the speeds cancels, and the distance comes out in megaparsecs.

**Substitution:** $d_\text{B} = 42.0\,\text{Mpc} \cdot \dfrac{11\,300\,\text{km/s}}{2950\,\text{km/s}} = 42.0\,\text{Mpc} \cdot 3.8305 = 160.88\,\text{Mpc}$

**Answer:** $161\,\text{Mpc}$, three significant figures, as in the given distance and speeds.

**Reasonableness:** Galaxy B recedes about four times faster, so it must be about four times farther away: $4 \cdot 42\,\text{Mpc} \approx 170\,\text{Mpc}$. The Hubble constant obtained from galaxy A is $2950 : 42.0 \approx 70\,\tfrac{\text{km/s}}{\text{Mpc}}$, the known value.

## fy8-16-L3-01
**Given:** seven protons for every neutron, all neutrons in helium-4 nuclei (two protons and two neutrons), the masses of the proton and the neutron equal

**Asked:** the fraction of helium in the total mass of the nuclei, as a percentage

**Principle:** Because the masses of the proton and the neutron are assumed equal, the mass fraction is the same as the fraction of nucleons. For every two neutrons of a helium nucleus, two protons are needed in the helium nucleus, so helium contains twice as many nucleons as there are neutrons.

The total number of nucleons does not change in fusion.

**Formula:** Let $m$ be the mass of a nucleon. $m_\text{He} = 2n\,m$ and $$
\begin{aligned}
&m_\text{tot} = (n + p)\,m \\
&Y = \dfrac{m_\text{He}}{m_\text{tot}} \\
&= \dfrac{2n}{n + p}
\end{aligned}
$$

**Conversions:** None needed: we count numbers of nucleons, and finally the fraction is changed into a percentage by multiplying by $100\,\%$.

**Substitution:** Consider a group with $n = 1$ and $p = 7$: $Y = \dfrac{2 \cdot 1}{1 + 7} = \dfrac{2}{8} = 0.25 = 25\,\%$

**Answer:** $25\,\%$; the ratio $1 : 7$ is approximate, so the result is about a quarter.

**Reasonableness:** For example, of $16$ nucleons, $2$ are neutrons and $14$ protons: one helium nucleus ($4$ nucleons) and $12$ hydrogen nuclei form, and $\tfrac{4}{16} = 25\,\%$. The result matches the helium fraction observed in the oldest stars and gas clouds, about a quarter of the mass.

## fy8-16-L3-02
**Given:** mass of the helium-4 atom $m_\text{He} = 4.002603\,\text{u}$, mass of the carbon-12 atom $m_\text{C} = 12.000000\,\text{u}$, $1\,\text{u} = 931.5\,\tfrac{\text{MeV}}{c^2}$

**Asked:** the energy $Q$ released in the reaction $3\,{}^{4}_{2}\text{He} \to {}^{12}_{6}\text{C}$ in megaelectronvolts

**Principle:** In fusion, energy is released when the nucleus that forms is more tightly bound than the starting nuclei and therefore lighter than they are together (chapter *Mass defect and nuclear binding energy*). Atomic masses can be used, because there are six electrons on both sides.

**Formula:** $Q = \Delta m\,c^2$ and $$
\begin{aligned}
&\Delta m = m_\text{initial} - m_\text{final} \\
&\Delta m = 3\,m_\text{He} - m_\text{C} \\
&Q = (3\,m_\text{He} - m_\text{C})\,c^2
\end{aligned}
$$

**Conversions:** The mass is not converted into kilograms: substitute $931.5\,\tfrac{\text{MeV}}{c^2}$ for the unit $\text{u}$, so that $c^2$ cancels.

**Substitution:** $m_\text{initial} - m_\text{final} = 3 \cdot 4.002603\,\text{u} - 12.000000\,\text{u} = 12.007809\,\text{u} - 12.000000\,\text{u} = 0.007809\,\text{u}$, so $Q = 0.007809 \cdot 931.5\,\tfrac{\text{MeV}}{c^2} \cdot c^2 = 7.2741\,\text{MeV}$

**Answer:** $7.27\,\text{MeV}$, three significant figures are enough.

**Reasonableness:** $Q > 0$, so the reaction releases energy, as it must in fusion to the left of the peak of the binding energy curve. Per nucleon, the energy released is $7.27\,\text{MeV} : 12 \approx 0.6\,\text{MeV}$, which matches the rise of the curve from $7.07\,\text{MeV}$ for helium-4 to $7.68\,\text{MeV}$ for carbon-12.

## fy8-16-L3-03
**Given:** lines of the galaxy $447.2\,\text{nm}$, $500.9\,\text{nm}$ and $676.2\,\text{nm}$; laboratory lines $434.0\,\text{nm}$, $486.1\,\text{nm}$ and $656.3\,\text{nm}$; $H_0 = 70.0\,\tfrac{\text{km/s}}{\text{Mpc}}$, $c = 2.998 \cdot 10^{5}\,\text{km/s}$

**Asked:** the distance of the galaxy $d$ in megaparsecs

**Principle:** In redshift every wavelength grows in the same proportion, so the order of the lines is preserved: the shortest corresponds to the shortest and the longest to the longest. The pairs are checked with the ratio: $\tfrac{447.2}{434.0} = 1.030$, $\tfrac{500.9}{486.1} = 1.030$ and $\tfrac{676.2}{656.3} = 1.030$. The ratio is the same, so the pairs are correct, and $z = 0.030$ is small, so $v = cz$.

The distance is obtained from the Hubble–Lemaître law. The most accurate $z$ comes from the longest line, whose shift is the greatest.

**Formula:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$ and $$
\begin{aligned}
&v = c\,z \\
&v = H_0\,d \\
&d = \dfrac{v}{H_0} \\
&= \dfrac{c\,z}{H_0} \\
&= \dfrac{c\,(\lambda - \lambda_0)}{H_0\,\lambda_0}
\end{aligned}
$$

**Conversions:** None needed: the nanometres and the kilometres per second cancel.

**Substitution:** $z = \dfrac{676.2\,\text{nm} - 656.3\,\text{nm}}{656.3\,\text{nm}} = \dfrac{19.9\,\text{nm}}{656.3\,\text{nm}} = 0.030322$, $v = 2.998 \cdot 10^{5}\,\text{km/s} \cdot 0.030322 = 9090.5\,\text{km/s}$ and $d = \dfrac{9090.5\,\text{km/s}}{70.0\,\tfrac{\text{km/s}}{\text{Mpc}}} = 129.9\,\text{Mpc}$

**Answer:** $1.30 \cdot 10^{2}\,\text{Mpc}$, three significant figures, as in the Hubble constant $70.0\,\tfrac{\text{km/s}}{\text{Mpc}}$ and the shift $19.9\,\text{nm}$.

**Reasonableness:** The shifts $13.2\,\text{nm}$, $14.8\,\text{nm}$ and $19.9\,\text{nm}$ are not equal, but each is $3.0\,\%$ of its own wavelength, as it should be in redshift. Estimate: $$
\begin{aligned}
&0.03 \cdot 300\,000\,\text{km/s} \\
&= 9000\,\text{km/s}
\end{aligned}
$$ and $9000 : 70 \approx 130$.

## fy8-16-L1-06
**Asked:** what causes the shift of the spectral lines of distant galaxies to longer wavelengths, that is, the redshift.

**Principle:** The space of the universe expands, and the expansion stretches light travelling in space. The wavelength of the light grows in the same proportion as space stretches during the journey, so the redshift $z = \tfrac{\Delta\lambda}{\lambda_0}$ is the same fraction of each line's own wavelength.

**Model answer:** The cause of the redshift is the expansion of space: when space stretches during the journey of the light, the wavelength of the light stretches too, and all spectral lines shift to longer wavelengths.

The colour of the galaxy or the temperature of its stars does not explain it, because the shift applies as an equal fraction to every line. Dust and gas remove light only at certain wavelengths, but they do not move the positions of the lines.

The motion of galaxies through space (the Doppler effect) does not explain the shift of distant galaxies, because it describes only the galaxy's own motion, whereas the shift arises from the expansion of space and grows with distance.

## fy8-16-L1-07
**Given:** distance of the galaxy $d = 185\,\text{Mpc}$ and recession speed $v = 12\,800\,\text{km/s}$

**Asked:** the Hubble constant $H_0$ in the unit $\tfrac{\text{km/s}}{\text{Mpc}}$

**Principle:** According to the Hubble–Lemaître law, the speed is directly proportional to the distance, and the constant of proportionality is the Hubble constant. It is obtained by dividing the speed by the distance. The own motion of the galaxy is ignored.

**Formula:** $v = H_0\,d$, so $H_0 = \dfrac{v}{d}$

**Conversions:** None needed: the speed is in kilometres per second and the distance in megaparsecs, so the result comes directly in the right unit.

**Substitution:** $H_0 = \dfrac{12\,800\,\text{km/s}}{185\,\text{Mpc}} = 69.19\,\tfrac{\text{km/s}}{\text{Mpc}}$

**Answer:** $69.2\,\tfrac{\text{km/s}}{\text{Mpc}}$, three significant figures, as in the given values $185\,\text{Mpc}$ and $12\,800\,\text{km/s}$.

**Reasonableness:** Check by multiplying: $69.2\,\tfrac{\text{km/s}}{\text{Mpc}} \cdot 185\,\text{Mpc} = 12\,800\,\text{km/s}$. The value is close to the known value of the Hubble constant, $70\,\tfrac{\text{km/s}}{\text{Mpc}}$, and in the measurement of a single galaxy the small difference is due to measurement uncertainty and the galaxy's own motion.

## fy8-16-L1-08
**Asked:** where the cosmic background radiation, which arrives almost uniformly from every direction, comes from.

**Principle:** About $380\,000$ years after the Big Bang, protons and electrons formed atoms. The photons no longer scattered continuously from free electrons, so the universe became transparent and the radiation could travel freely. It arrives from every direction because the hot, dense universe was the same everywhere.

The expansion has since stretched its wavelengths about $1100$-fold, so the radiation is now microwaves with a temperature of $2.725\,\text{K}$.

**Model answer:** The background radiation is radiation that was released when atoms formed, and the expansion of space has stretched it into microwaves. It is not the light of stars and galaxies, because they are only in certain directions and formed only after the background radiation was released.

Nor is it radiation from dark matter, because dark matter does not emit radiation. Supernovae do not explain it, because they are individual events and do not produce almost exactly the same radiation from every direction.

## fy8-16-L2-05
**Given:** distances $d$ and speeds $v$ of nine galaxies in the table (sample data)

**Asked:** a) the Hubble constant $H_0$ in the unit $\tfrac{\text{km/s}}{\text{Mpc}}$; b) the point that deviates most from the line in relative terms, and the cause of the deviation

**Principle:** According to the Hubble–Lemaître law $v = H_0\,d$, the points $(d, v)$ should lie on a straight line through the origin whose slope is $H_0$. The measured points are not exactly on the line, because the measurements have uncertainty and the galaxies also have their own motion.

**Reading the graph:** Draw $d$ ($0\text{–}250\,\text{Mpc}$) on the horizontal axis and $v$ ($0\text{–}17\,000\,\text{km/s}$) on the vertical axis and mark the nine points. The fitted line through the origin passes, for example, through the point $(200\,\text{Mpc}, 13\,700\,\text{km/s})$, and its slope is $\dfrac{13\,700\,\text{km/s}}{200\,\text{Mpc}} = 68.5\,\tfrac{\text{km/s}}{\text{Mpc}}$. A line fitted by eye gives about $65$–$71\,\tfrac{\text{km/s}}{\text{Mpc}}$.

Check your graph: the line must pass through the origin.

**Formula:** $v = H_0\,d$. The slope from the graph and the least-squares fit through the origin by calculation: $$
\begin{aligned}
&H_0 = \dfrac{\Delta v}{\Delta d} \\
&H_0 = \dfrac{\sum d\,v}{\sum d^{2}}
\end{aligned}
$$

**Conversions:** None needed: the distance is in megaparsecs and the speed in kilometres per second, so the slope comes directly in the unit $\tfrac{\text{km/s}}{\text{Mpc}}$.

**Substitution:** The sums are $\sum d\,v = 11\,439\,330\,\tfrac{\text{km}}{\text{s}}\,\text{Mpc}$ and $\sum d^{2} = 167\,127\,\text{Mpc}^{2}$, so $H_0 = \dfrac{11\,439\,330}{167\,127}\,\tfrac{\text{km/s}}{\text{Mpc}} = 68.45\,\tfrac{\text{km/s}}{\text{Mpc}}$.
b) At the distance $28\,\text{Mpc}$ the line gives the speed $68.45 \cdot 28\,\text{km/s} = 1917\,\text{km/s}$, but the measured value is $2260\,\text{km/s}$. The deviation is $343\,\text{km/s}$, or $18\,\%$. The other points deviate by at most $3\,\%$ from the value of the line.

**Answer:** $68\,\tfrac{\text{km/s}}{\text{Mpc}}$ (more precisely $68.4\,\tfrac{\text{km/s}}{\text{Mpc}}$), two significant figures. b) The point that deviates most is the nearest galaxy, at $28\,\text{Mpc}$.

The deviation is due to the galaxy's own motion, typically a few hundred kilometres per second: nearby the expansion speed is small, so the same own motion is a large part of the speed there and a small part far away.

**Reasonableness:** The ratio $\tfrac{v}{d}$ of every point is $66$–$81\,\tfrac{\text{km/s}}{\text{Mpc}}$, and for eight of the nine it is $66$–$70\,\tfrac{\text{km/s}}{\text{Mpc}}$, so the result $68\,\tfrac{\text{km/s}}{\text{Mpc}}$ lies between them. It is close to the known value of the Hubble constant, $67$–$70\,\tfrac{\text{km/s}}{\text{Mpc}}$.

## fy8-16-L2-06
**Given:** $\lambda_0 = 486.1\,\text{nm}$, $\lambda = 505.5\,\text{nm}$, $H_0 = 70\,\tfrac{\text{km/s}}{\text{Mpc}}$, $c = 2.998 \cdot 10^{5}\,\text{km/s}$; the student's result $d = 8.4 \cdot 10^{5}\,\text{Mpc}$

**Asked:** a) the student's error; b) the distance $d$ of the galaxy in megaparsecs

**Principle:** The student's redshift $z$ and speed $v = c\,z$ are correct, because $z$ is small. The error is in the last step: the Hubble–Lemaître law is $v = H_0\,d$, so the distance is obtained by dividing the speed by the Hubble constant, not by multiplying. The multiplication gives the unit $\tfrac{\text{km}^2}{\text{s}^2\,\text{Mpc}}$, which is not a unit of distance.

**Formula:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$ and $$
\begin{aligned}
&v = c\,z \\
&v = H_0\,d \\
&d = \dfrac{v}{H_0}
\end{aligned}
$$

**Conversions:** None needed: the nanometres cancel in the redshift, and the kilometres per second cancel when the speed is divided by the Hubble constant.

**Substitution:** $z = \dfrac{505.5\,\text{nm} - 486.1\,\text{nm}}{486.1\,\text{nm}} = \dfrac{19.4\,\text{nm}}{486.1\,\text{nm}} = 0.03991$, $v = 2.998 \cdot 10^{5}\,\text{km/s} \cdot 0.03991 = 11\,965\,\text{km/s}$ and $d = \dfrac{11\,965\,\text{km/s}}{70\,\tfrac{\text{km/s}}{\text{Mpc}}} = 170.9\,\text{Mpc}$

**Answer:** $1.7 \cdot 10^{2}\,\text{Mpc}$, two significant figures, as in the Hubble constant $70\,\tfrac{\text{km/s}}{\text{Mpc}}$. The student's error was to multiply the speed by the Hubble constant instead of dividing.

**Reasonableness:** Check by multiplying: $70\,\tfrac{\text{km/s}}{\text{Mpc}} \cdot 170.9\,\text{Mpc} \approx 11\,960\,\text{km/s}$, the same as the speed. The student's result $8.4 \cdot 10^{5}\,\text{Mpc}$ is about $4900$ times too large: the speed $12\,000\,\text{km/s}$ is only $4\,\%$ of the speed of light, so the galaxy must be hundreds, not hundreds of thousands, of megaparsecs away.

## fy8-16-L2-07
**Asked:** what is wrong in the student's reasoning and which correction is correct.

**Principle:** The Big Bang was not an explosion at a certain point in space; space itself began to expand everywhere. In the expansion, the distances between distant galaxies grow on average in the same proportion, so viewed from any galaxy the other galaxies recede in the same way: the speed is proportional to the distance, $v = H_0\,d$.

Therefore the expansion has no centre and no edge.

**Model answer:** The student's observation is correct, but the conclusion is wrong: the fact that galaxies recede from us in every direction does not make the Milky Way a centre. Space expands everywhere, so viewed from any galaxy the others recede in the same way and there is no centre.

If the explosion had a location, the recession would look different from different galaxies, but observations do not support that. According to the Hubble–Lemaître law, distant galaxies recede faster, not slower, so the claim of slower recession far away is wrong. The claim of tired light is also wrong, because the distances between galaxies really do grow as space expands.

## fy8-16-L2-08
**Asked:** how many times the distance of galaxy A, $d_\text{A}$, the distance of galaxy B, $d_\text{B}$, is.

**Principle:** The redshift $z = \tfrac{\Delta\lambda}{\lambda_0}$ is the same fraction of the wavelength of each line itself, so the redshifts calculated from different lines are comparable, but the shifts in nanometres are not. At a small redshift $v = cz$, and by the Hubble–Lemaître law $d = \tfrac{v}{H_0}$, so $d = \tfrac{cz}{H_0}$ is directly proportional to the redshift. In the ratio $c$ and $H_0$ cancel.

**Model answer:** The redshift of galaxy A:

$$\begin{aligned}
&z_\text{A} = \frac{662.9\,\text{nm} - 656.3\,\text{nm}}{656.3\,\text{nm}} \\
&\phantom{z_\text{A}} = \frac{6.6\,\text{nm}}{656.3\,\text{nm}} = 0.010056
\end{aligned}$$

The redshift of galaxy B:

$$\begin{aligned}
&z_\text{B} = \frac{500.7\,\text{nm} - 486.1\,\text{nm}}{486.1\,\text{nm}} \\
&\phantom{z_\text{B}} = \frac{14.6\,\text{nm}}{486.1\,\text{nm}} = 0.030035
\end{aligned}$$

The ratio of the distances:

$$\begin{aligned}
&\frac{d_\text{B}}{d_\text{A}} = \frac{c z_\text{B} : H_0}{c z_\text{A} : H_0} = \frac{z_\text{B}}{z_\text{A}} \\
&\phantom{\frac{d_\text{B}}{d_\text{A}}} = \frac{0.030035}{0.010056} = 2.987
\end{aligned}$$

The distance of galaxy B is about $3.0$ times the distance of galaxy A, two significant figures like the shift $6.6\,\text{nm}$. Both redshifts are below $0.1$, so $v = cz$ holds. The wrong options: comparing the shifts in nanometres gives $14.6 : 6.6 \approx 2.2$, comparing the measured wavelengths gives $500.7 : 662.9 \approx 0.76$, and the inverse dependence gives $0.010056 : 0.030035 \approx 0.33$.

Reasonableness: the line of galaxy B has shifted about $3\,\%$ and the line of galaxy A about $1\,\%$ of its own wavelength, so B recedes about three times faster and is therefore about three times farther away.

## fy8-16-L3-04
**Given:** sample data: orbital speeds $v_\text{obs}$ and model speeds $v_\text{vis}$ at seven distances $r = 2$–$30\,\text{kpc}$ in the table; $r = 10\,\text{kpc}$: $v_\text{obs} = 207\,\text{km/s}$, $v_\text{vis} = 185\,\text{km/s}$; $r = 30\,\text{kpc}$: $v_\text{obs} = 213\,\text{km/s}$, $v_\text{vis} = 113\,\text{km/s}$

**Asked:** a) the relative changes of the speeds between $10$–$30\,\text{kpc}$; b) the ratio $\tfrac{v_\text{obs}}{v_\text{vis}}$ at the distance $30\,\text{kpc}$; c) the interpretation about mass and dark matter

**Principle:** If all the matter of the galaxy were visible as stars, gas and dust, the orbital speed should fall towards the edges, because further out the mass inside the orbit no longer grows while the distance does. This is the column $v_\text{vis}$.

If the observed speed stays high, the galaxy contains other matter in addition to the visible matter, and it affects the stars through its gravity.

**Formula:** The relative change is $\dfrac{v_{30} - v_{10}}{v_{10}} \cdot 100\,\%$, and the ratio of the speeds is $q = \dfrac{v_\text{obs}}{v_\text{vis}}$

**Conversions:** None needed: all the speeds are in kilometres per second, so the unit cancels in the ratio.

**Substitution:** a) Observed: $\dfrac{213 - 207}{207} \cdot 100\,\% = +2.9\,\%$. Model: $\dfrac{113 - 185}{185} \cdot 100\,\% = -38.9\,\%$. b) $\dfrac{v_\text{obs}}{v_\text{vis}} = \dfrac{213\,\text{km/s}}{113\,\text{km/s}} = 1.885$

**Answer:** $1.88$, three significant figures, as in the speeds of the table. a) The observed speed grows by $2.9\,\%$, the model speed falls by $38.9\,\%$. c) At the edge the stars orbit almost twice as fast as visible matter alone would allow, so the galaxy contains a lot of matter that cannot be seen.

This is dark matter: it neither emits nor absorbs light, but it affects the stars through its gravity.

**Reasonableness:** The difference is not random: the ratio grows steadily outwards, $\tfrac{214}{160} = 1.34$ at $15\,\text{kpc}$, $\tfrac{211}{138} = 1.53$ at $20\,\text{kpc}$, $\tfrac{217}{124} = 1.75$ at $25\,\text{kpc}$ and $1.88$ at $30\,\text{kpc}$. A measurement error of a few kilometres per second does not produce an almost twofold difference at four successive points.

Near the centre, at $2\,\text{kpc}$ and $5\,\text{kpc}$, the ratio is $\tfrac{95}{98} = 0.97$ and $\tfrac{168}{172} = 0.98$, that is, about $1$, so the model works where visible matter dominates.

## fy8-16-L3-05
**Given:** the Lyman-alpha line in the laboratory $\lambda_0 = 121.6\,\text{nm}$ and in the spectrum of the quasar $\lambda = 486.4\,\text{nm}$; present temperature of the background radiation $T_\text{now} = 2.725\,\text{K}$; the temperature is inversely proportional to the stretching of space

**Asked:** a) the redshift $z$; b) why $v = c\,z$ does not hold; c) the temperature $T$ of the background radiation when the light set out, in kelvins

**Principle:** The wavelength of the light has stretched in the same proportion as space, so the stretching factor is $k = \tfrac{\lambda}{\lambda_0} = 1 + z$. The formula $v = c\,z$ is an approximation only for a small redshift, about $z < 0.1$. The temperature of the background radiation was then $k$ times the present one. The rule checks out: $2.725\,\text{K} \cdot 1100 \approx 3000\,\text{K}$.

**Formula:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$ and $$
\begin{aligned}
&k = 1 + z \\
&T = k\,T_\text{now} \\
&T = (1 + z)\,T_\text{now}
\end{aligned}
$$

**Conversions:** None needed: the wavelengths are in nanometres, and the unit cancels.

**Substitution:** a) $z = \dfrac{486.4\,\text{nm} - 121.6\,\text{nm}}{121.6\,\text{nm}} = \dfrac{364.8\,\text{nm}}{121.6\,\text{nm}} = 3.000$. b) $v = c\,z = 3.000\,c = 8.99 \cdot 10^{5}\,\text{km/s}$. c) $k = 1 + 3.000 = 4.000$ and $T = 4.000 \cdot 2.725\,\text{K} = 10.9\,\text{K}$

**Answer:** $10.9\,\text{K}$, three significant figures, as in the redshift $z = 3.00$. a) $z = 3.00$. b) The formula $v = c\,z$ is an approximation for a small redshift ($z < 0.1$), and here $z = 3.00$ is much larger, so the result cannot be regarded as the speed of the galaxy.

**Reasonableness:** A common slip is to use $z = 3$ as the stretching factor instead of $1 + z = 4$, which would wrongly give the temperature $8.2\,\text{K}$.

The temperature $10.9\,\text{K}$ is greater than the present $2.725\,\text{K}$ but much smaller than the $3000\,\text{K}$ when the background radiation was released, as it should be, because the light of the quasar set out much later than the background radiation.

The typical wavelength was then $1.06\,\text{mm} : 4 = 0.265\,\text{mm}$, and the product $T \cdot \lambda$ is the same as now: $$
\begin{aligned}
10.9\,\text{K} \cdot 0.265\,\text{mm} &= 2.89\,\text{K mm}
\end{aligned}
$$ and $$
\begin{aligned}
2.725\,\text{K} \cdot 1.06\,\text{mm} &= 2.89\,\text{K mm}
\end{aligned}
$$.

## fy8-16-L2-09
**Given:** $\lambda_0 = 434.0\,\text{nm}$, $\lambda = 449.3\,\text{nm}$, $c = 2.998 \cdot 10^{5}\,\text{km/s}$ and the line of the figure through the point $(250\,\text{Mpc}, 18\,000\,\text{km/s})$

**Asked:** a) the redshift $z$ and the speed $v$; b) the Hubble constant $H_0$ from the figure; c) the distance $d$ of the galaxy in megaparsecs

**Principle:** The shift of the line is the redshift $z = \tfrac{\Delta\lambda}{\lambda_0}$. It is small, so $v = c\,z$. By the Hubble–Lemaître law $v = H_0\,d$, the distance is obtained by dividing the speed by the Hubble constant, which is read from the line of the figure.

**Reading the graph:** The line passes through the origin and the grid point $(250\,\text{Mpc}, 18\,000\,\text{km/s})$, so its slope is $H_0 = \dfrac{18\,000\,\text{km/s}}{250\,\text{Mpc}} = 72.0\,\tfrac{\text{km/s}}{\text{Mpc}}$.

**Formula:** $z = \dfrac{\lambda - \lambda_0}{\lambda_0}$ and $$
\begin{aligned}
&v = c\,z \\
&v = H_0\,d \\
&d = \dfrac{v}{H_0} \\
&= \dfrac{c\,z}{H_0}
\end{aligned}
$$

**Conversions:** None needed: the nanometres cancel in the redshift, and the speed is in kilometres per second and $H_0$ in $\tfrac{\text{km/s}}{\text{Mpc}}$, so the distance comes out in megaparsecs.

**Substitution:**
a) $z = \dfrac{449.3\,\text{nm} - 434.0\,\text{nm}}{434.0\,\text{nm}} = \dfrac{15.3\,\text{nm}}{434.0\,\text{nm}} = 0.035253$
$v = c\,z = 2.998 \cdot 10^{5}\,\text{km/s} \cdot 0.035253 = 10\,569\,\text{km/s}$
b) $H_0 = 72.0\,\tfrac{\text{km/s}}{\text{Mpc}}$
c) $d = \dfrac{v}{H_0} = \dfrac{10\,569\,\text{km/s}}{72.0\,\tfrac{\text{km/s}}{\text{Mpc}}} = 146.8\,\text{Mpc}$

**Answer:** $1.47 \cdot 10^{2}\,\text{Mpc}$, about $147\,\text{Mpc}$, three significant figures, as in the difference of the wavelengths, $15.3\,\text{nm}$. Along the way $z = 0.0353$, $v = 1.06 \cdot 10^{4}\,\text{km/s}$ and $H_0 = 72.0\,\tfrac{\text{km/s}}{\text{Mpc}}$.

**Reasonableness:** The redshift $0.035$ is below $0.1$, so the formula $v = c\,z$ holds. The speed $10\,569\,\text{km/s}$ is about $3.5\,\%$ of the speed of light. The distance $147\,\text{Mpc}$ lies between the points $120\,\text{Mpc}$ and $160\,\text{Mpc}$ of the figure, whose speeds $8300\,\text{km/s}$ and $11\,900\,\text{km/s}$ are on either side of $10\,569\,\text{km/s}$. Check by multiplying: $72.0 \cdot 146.8 = 10\,570\,\text{km/s}$.

## fy8-16-L3-06
**Given:** the line of the figure through the point $(250\,\text{Mpc}, 18\,000\,\text{km/s})$; $c = 2.998 \cdot 10^{5}\,\text{km/s}$; $v = c\,z$ holds when $z < 0.10$; the farthest point is about $285\,\text{Mpc}$ away

**Asked:** a) the Hubble constant $H_0$ from the figure; b) the distance at which the line gives the speed $0.10\,c$; c) why the estimate is uncertain and why $v = c\,z$ does not hold for large redshifts

**Principle:** The line is the graph of the equation $v = H_0\,d$, whose slope is the Hubble constant. Extending the line assumes that the same proportionality holds farther away than the points of the figure.

**Reading the graph:** The line passes through the origin and the grid point $(250\,\text{Mpc}, 18\,000\,\text{km/s})$, so $H_0 = \dfrac{18\,000\,\text{km/s}}{250\,\text{Mpc}} = 72.0\,\tfrac{\text{km/s}}{\text{Mpc}}$. The speed $0.10\,c = 2.998 \cdot 10^{4}\,\text{km/s}$ is greater than the top of the figure, $21\,000\,\text{km/s}$, so the point lies outside the figure.

**Formula:** $v = H_0\,d$ and $$
\begin{aligned}
&d = \dfrac{v}{H_0} \\
&v = 0.10\,c \\
&d = \dfrac{0.10\,c}{H_0}
\end{aligned}
$$

**Conversions:** None needed: the speed and $H_0$ are in kilometres per second and $\tfrac{\text{km/s}}{\text{Mpc}}$, so the distance comes out in megaparsecs.

**Substitution:**
a) $H_0 = \dfrac{18\,000\,\text{km/s}}{250\,\text{Mpc}} = 72.0\,\tfrac{\text{km/s}}{\text{Mpc}}$
b) $v = 0.10 \cdot 2.998 \cdot 10^{5}\,\text{km/s} = 2.998 \cdot 10^{4}\,\text{km/s}$
$d = \dfrac{v}{H_0} = \dfrac{2.998 \cdot 10^{4}\,\text{km/s}}{72.0\,\tfrac{\text{km/s}}{\text{Mpc}}} = 416.4\,\text{Mpc}$

**Answer:** b) $4.2 \cdot 10^{2}\,\text{Mpc}$, about $416\,\text{Mpc}$; a) $72.0\,\tfrac{\text{km/s}}{\text{Mpc}}$. Two significant figures in b), because the speed $0.10\,c$ is given with two figures; $H_0$ comes from the grid point with three figures.

c) The estimate is uncertain because the points reach only about $285\,\text{Mpc}$ and the estimate is about $1.5$ times that. Extending the line assumes that the proportionality holds outside the figure too, which the points do not show.

The formula $v = c\,z$ is only an approximation for a small redshift ($z < 0.1$). At large redshifts the result cannot be taken as the speed of the galaxy: for example, $z = 3.00$ would give $v = 3.00\,c$, a sign that the approximation has broken down.

**Reasonableness:** Check by multiplying: $72.0\,\tfrac{\text{km/s}}{\text{Mpc}} \cdot 416.4\,\text{Mpc} = 2.998 \cdot 10^{4}\,\text{km/s}$, the same as $0.10\,c$. The speed at the top of the figure, $21\,000\,\text{km/s}$, corresponds to $z = 0.070$, so all the points of the figure are below the limit $0.10$ and $v = c\,z$ is valid for them.

The result $416\,\text{Mpc}$ is greater than the axis $300\,\text{Mpc}$, as it should be, because $21\,000\,\text{km/s}$ is less than $29\,980\,\text{km/s}$.

## fy8-16-L2-10
**Asked:** where the nuclei of hydrogen, carbon and gold mainly formed

**Principle:** The lightest nuclei date from the Big Bang. Nuclei up to iron form in the fusion of stars, and heavier ones mainly by neutron capture.

**Model answer:** Protons existed already in the first seconds. Carbon forms when three helium nuclei combine in a star. Gold is heavier than iron, so its nuclei mainly form when nuclei capture neutrons and some of the neutrons change into protons in beta minus decay. Most gold forms in rapid neutron capture, for example in collisions of two neutron stars. Slow neutron capture in red giant stars produces only a small part of gold.

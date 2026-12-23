## fy1-3-L1-01
**Given:** $t_1 = 0.52\,\text{s}$, $t_2 = 0.48\,\text{s}$, $t_3 = 0.55\,\text{s}$, $t_4 = 0.49\,\text{s}$; the number of measurements is $n = 4$
**Find:** the mean of the series $\bar{t}$ in the unit $\text{s}$
**Principle:** Every measurement has a random error, which throws the result in one direction or another. When the results are added up and the sum is divided by the number of measurements, the deviations partly cancel each other. So the mean is a better estimate than a single result.
**Formula:** $$\begin{aligned} \bar{t} &= \dfrac{\sum t_i}{n} \\ &= \dfrac{t_1 + t_2 + t_3 + t_4}{4} \end{aligned}$$
**Conversions:** All times are in seconds, so there is no need to convert units.
**Substitution:** The sum is $0.52\,\text{s} + 0.48\,\text{s} + 0.55\,\text{s} + 0.49\,\text{s} = 2.04\,\text{s}$, so $\bar{t} = \dfrac{2.04\,\text{s}}{4} = 0.51\,\text{s}$
**Answer:** $0.51\,\text{s}$, two significant figures like the measurement results (the divisor $4$ is an exact count).
**Reasonableness:** The mean must be between the smallest result $0.48\,\text{s}$ and the largest result $0.55\,\text{s}$, and $0.51\,\text{s}$ is. Check backwards: $4 \cdot 0.51\,\text{s} = 2.04\,\text{s}$ is the sum of the results.

## fy1-3-L1-02
**Given:** true value (reference length) $x_\text{true} = 20.0\,\text{cm}$, measurement result $x = 20.3\,\text{cm}$
**Find:** the measurement error $x - x_\text{true}$ with its sign in the unit $\text{cm}$
**Principle:** The measurement error is the difference between the measurement result and the true value. The sign tells the direction: plus means that the result is too large, and minus that it is too small.
**Formula:** The measurement error is the difference between the result and the true value: $$\begin{aligned} &\text{measurement error} \\ &= x - x_\text{true} \end{aligned}$$
**Conversions:** Both lengths are in centimetres, so no conversions are needed.
**Substitution:** $x - x_\text{true} = 20.3\,\text{cm} - 20.0\,\text{cm} = +0.3\,\text{cm}$
**Answer:** $+0.3\,\text{cm}$, that is, the result is too large. The difference is known only to one decimal place, because both lengths are given with one decimal place.
**Reasonableness:** The result $20.3\,\text{cm}$ is larger than the true value $20.0\,\text{cm}$, so the error must be positive.

Relative to the length the error is $\dfrac{0.3\,\text{cm}}{20.0\,\text{cm}} \approx 1.5\,\%$, which is a large error for a tape measure (a tape is usually accurate to about a millimetre), so the cause is probably systematic, for example a worn start of the tape or a wrong zero.

## fy1-3-L1-03
**Given:** the five results of the figure on the time axis; the smallest result $t_\text{min} = 12.2\,\text{s}$ and the largest $t_\text{max} = 12.9\,\text{s}$
**Find:** half of the range $\Delta t$ in the unit $\text{s}$
**Principle:** The scatter of the results tells the size of the random error. The simplest estimate is half of the range, that is, half of the difference between the largest and the smallest result, because a single result can deviate from the middle in either direction.

Only the two extremes determine the range, so the other points are not needed.
**Reading the graph:** The vertical lines of the axis are $0.1\,\text{s}$ apart and the numbers $0.2\,\text{s}$ apart. The leftmost point is on the line $12.2\,\text{s}$, so $t_\text{min} = 12.2\,\text{s}$. The rightmost point is on the line that is one interval to the right of the number $12.8$, so $t_\text{max} = 12.9\,\text{s}$.

The other points are at $12.4\,\text{s}$, $12.6\,\text{s}$ and $12.7\,\text{s}$.
**Formula:** $$\begin{aligned} \Delta t &= \tfrac{1}{2}\left(t_\text{max} - t_\text{min}\right) \\ &= \dfrac{t_\text{max} - t_\text{min}}{2} \end{aligned}$$
**Conversions:** All times are in seconds, so no conversions are needed.
**Substitution:** $\Delta t = \dfrac{12.9\,\text{s} - 12.2\,\text{s}}{2} = \dfrac{0.7\,\text{s}}{2} = 0.35\,\text{s}$
**Answer:** $0.35\,\text{s}$ is exactly half of the range. The uncertainty is stated with one significant figure, so in a report it is $0.4\,\text{s}$. Both answers are accepted.
**Reasonableness:** In the figure the extreme points are seven squares apart, that is, $0.7\,\text{s}$, and half of it is smaller than the range, as it should be. The middle of the range is $12.55\,\text{s}$, and $12.55\,\text{s} \pm 0.35\,\text{s}$ gives exactly the interval $12.2\,\text{s}$–$12.9\,\text{s}$, onto which all the points fall.

## fy1-3-L1-04
**Given:** the reading of the scale when empty (zero reading) $m_0 = 0.9\,\text{g}$, the reading with the object $m_\text{reading} = 36.4\,\text{g}$
**Find:** the mass of the object $m$ in the unit $\text{g}$
**Principle:** The scale adds the same amount $0.9\,\text{g}$ to every reading, because it already shows it when empty. This is a systematic error, and it is corrected by subtracting the zero reading from the reading.
**Formula:** $$\begin{aligned} m_\text{reading} &= m + m_0 \\ m &= m_\text{reading} - m_0 \end{aligned}$$
**Conversions:** Both readings are in grams, so no conversions are needed.
**Substitution:** $m = 36.4\,\text{g} - 0.9\,\text{g} = 35.5\,\text{g}$
**Answer:** $35.5\,\text{g}$, three significant figures; both readings are known to one decimal place.
**Reasonableness:** The scale shows too much, so the true mass must be smaller than the reading, and $35.5\,\text{g} < 36.4\,\text{g}$. Check: $35.5\,\text{g} + 0.9\,\text{g} = 36.4\,\text{g}$.

## fy1-3-L1-05
**Given:** the smallest scale division $d = 1.0\,\text{mm}$
**Find:** the uncertainty of the reading $\Delta x$ in the unit $\text{mm}$
**Principle:** A reading is taken from the scale according to the nearest scale mark.

In a simple situation the uncertainty of the reading is estimated as half of a scale division; the total uncertainty can be larger if, for example, the edge of the object is unclear or the scale is viewed from the side.
**Formula:** $$\begin{aligned} \Delta x &= \tfrac{1}{2} d \\ &= \dfrac{d}{2} \end{aligned}$$
**Conversions:** The scale division is already in millimetres, so no conversions are needed.
**Substitution:** $\Delta x = \dfrac{1.0\,\text{mm}}{2} = 0.5\,\text{mm}$
**Answer:** $0.5\,\text{mm}$; the error estimate is a rough estimate, so it is stated with one significant figure.
**Reasonableness:** If $23.0\,\text{mm}$ is read from a ruler, on the basis of the reading the length is estimated to be between $22.5\,\text{mm}$ and $23.5\,\text{mm}$, and this interval is one scale division, that is, $1.0\,\text{mm}$ wide.

So the uncertainty of the reading is smaller than a scale division, but the total uncertainty of the measurement can be larger than this.

## fy1-3-L2-01
**Given:** $t = 1.84\,\text{s}$, $1.91\,\text{s}$, $1.78\,\text{s}$, $1.88\,\text{s}$, $1.96\,\text{s}$ and $1.82\,\text{s}$; $n = 6$, $t_\text{min} = 1.78\,\text{s}$, $t_\text{max} = 1.96\,\text{s}$
**Find:** the ratio of the estimate of random error $\Delta t$ to the mean $\bar{t}$ as a percentage
**Principle:** The estimate of random error is half of the range, and the precision of the result is best described by its ratio to the result, the relative uncertainty. The mean is taken as the result, because it reduces the effect of random error.
**Formula:** $$\begin{aligned} \bar{t} &= \dfrac{t_1 + \dots + t_6}{6} \\ \Delta t &= \dfrac{t_\text{max} - t_\text{min}}{2} \\ \varepsilon &= \dfrac{\Delta t}{\bar{t}} \cdot 100\,\% \end{aligned}$$
**Conversions:** The times are in seconds and the ratio has no unit. It is multiplied by a hundred to get percent.
**Substitution:** $\bar{t} = \dfrac{11.19\,\text{s}}{6} = 1.865\,\text{s}$ and $\Delta t = \dfrac{1.96\,\text{s} - 1.78\,\text{s}}{2} = 0.09\,\text{s}$, so $\varepsilon = \dfrac{0.09\,\text{s}}{1.865\,\text{s}} \cdot 100\,\% = 4.83\,\%$
**Answer:** $5\,\%$, one significant figure like the error estimate $0.09\,\text{s}$ (calculator value $4.83\,\%$).
**Reasonableness:** Rough estimate: $0.09\,\text{s}$ is about $\tfrac{1}{20}$ of the time $1.87\,\text{s}$, that is, about $5\,\%$. For a hand-timed measurement a random error of a few percent is usual.

## fy1-3-L2-02
**Given:** the length of the rod $L_0 = 1.000\,\text{m}$ and the readings of the tape $L_1 = 1.012\,\text{m}$, $L_2 = 1.009\,\text{m}$, $L_3 = 1.011\,\text{m}$
**Find:** the average error of the tape $\Delta L_\text{sys}$ in the unit $\text{mm}$
**Principle:** The rod is the same length all the time, and the worn start of the tape adds the same amount to every reading: this is a systematic error.

The readings vary slightly because of random error, so the error is estimated as the difference between the mean of the readings and the true value.
**Formula:** $$\begin{aligned} \bar{L} &= \dfrac{L_1 + L_2 + L_3}{3} \\ \Delta L_\text{sys} &= \bar{L} - L_0 \end{aligned}$$
**Conversions:** The result comes out in metres. Since $1\,\text{m} = 1000\,\text{mm}$, $1000\,\text{mm}$ is written in place of the metre.
**Substitution:** The sum is $$\begin{aligned} &1.012\,\text{m} + 1.009\,\text{m} \\ &+ 1.011\,\text{m} \\ &= 3.032\,\text{m} \end{aligned}$$, so $\bar{L} = \dfrac{3.032\,\text{m}}{3} = 1.01067\,\text{m}$ and $\Delta L_\text{sys} = 1.01067\,\text{m} - 1.000\,\text{m} = 0.01067\,\text{m}$, that is, $\Delta L_\text{sys} = 0.01067 \cdot 1000\,\text{mm} = 10.67\,\text{mm}$
**Answer:** $10.7\,\text{mm}$ (calculator value $10.67\,\text{mm}$). The half-range of the readings is $1.5\,\text{mm}$; its first figure is 1, so it is given with two figures and the result to tenths of a millimetre: $10.7\,\text{mm} \pm 1.5\,\text{mm}$.
**Reasonableness:** Each reading is $9\,\text{mm}$–$12\,\text{mm}$ too large, so the result $10.7\,\text{mm}$ is between these. The tape shows about $1\,\%$ too much, and the sign of the error is positive, because the readings exceed the true value.

## fy1-3-L2-03
**Given:** $L_1 = 12.4\,\text{cm}$, $L_2 = 0.125\,\text{m}$, $L_3 = 123\,\text{mm}$
**Find:** the mean $\bar{L}$ in the unit $\text{cm}$
**Principle:** A mean can be calculated only from numbers in the same unit, because numbers in different units cannot be added. So convert all results to centimetres first.
**Formula:** $$\begin{aligned} \bar{L} &= \dfrac{\sum L_i}{n} \\ &= \dfrac{L_1 + L_2 + L_3}{3} \end{aligned}$$
**Conversions:** $100\,\text{cm}$ is written in place of the metre and $0.1\,\text{cm}$ in place of the millimetre: $0.125 \cdot 100\,\text{cm} = 12.5\,\text{cm}$ and $123 \cdot 0.1\,\text{cm} = 12.3\,\text{cm}$.
**Substitution:** The sum is $$\begin{aligned} &12.4\,\text{cm} + 12.5\,\text{cm} \\ &+ 12.3\,\text{cm} \\ &= 37.2\,\text{cm} \end{aligned}$$, so $\bar{L} = \dfrac{37.2\,\text{cm}}{3} = 12.4\,\text{cm}$
**Answer:** $12.4\,\text{cm}$, three significant figures like the measurement results.
**Reasonableness:** The mean is between the smallest result $12.3\,\text{cm}$ and the largest result $12.5\,\text{cm}$. If the numbers had not been converted, the sum $12.4 + 0.125 + 123$ would give the absurd mean $45.2$, so the conversion is necessary.

## fy1-3-L2-04
**Given:** instrument A: $5.2$, $5.6$, $5.4$, $5.3$ and $5.5\,\text{cm}$; instrument B: $5.40$, $5.43$, $5.41$, $5.42$ and $5.44\,\text{cm}$
**Find:** the ratio $k = \dfrac{\Delta x_\text{A}}{\Delta x_\text{B}}$, where $\Delta x$ is half of the range
**Principle:** Half of the range describes the size of the random error, that is, how well the measurement repeats. A smaller half means better repeatability, so the ratio tells how much better one instrument repeats.
**Formula:** $$\begin{aligned} \Delta x_\text{A} &= \dfrac{x_\text{max,A} - x_\text{min,A}}{2} \\ \Delta x_\text{B} &= \dfrac{x_\text{max,B} - x_\text{min,B}}{2} \\ k &= \dfrac{\Delta x_\text{A}}{\Delta x_\text{B}} \end{aligned}$$
**Conversions:** All lengths are in centimetres. In the ratio the units cancel, so no conversions are needed.
**Substitution:** $\Delta x_\text{A} = \dfrac{5.6\,\text{cm} - 5.2\,\text{cm}}{2} = 0.2\,\text{cm}$ and $\Delta x_\text{B} = \dfrac{5.44\,\text{cm} - 5.40\,\text{cm}}{2} = 0.02\,\text{cm}$, so $k = \dfrac{0.2\,\text{cm}}{0.02\,\text{cm}} = 10$
**Answer:** $10$ times; the differences $0.4\,\text{cm}$ and $0.04\,\text{cm}$ are one-figure numbers, so the ratio is given with one significant figure.
**Reasonableness:** The results of instrument B fit in an interval $0.04\,\text{cm}$ wide and the results of instrument A in one $0.4\,\text{cm}$ wide, that is, ten times wider. Good repeatability still does not tell whether the mean of instrument B is accurate.

## fy1-3-L3-01
**Given:** starting delay $\tau_1 = 0.18\,\text{s}$ (the stopwatch starts too late), stopping delay $\tau_2 = 0.12\,\text{s}$ (the stopwatch stops too late), reading $t_\text{reading} = 3.44\,\text{s}$

**Find:** the share of the systematic error $\Delta t_\text{sys}$ (reading − true time) in the true time, $\varepsilon_\text{sys}$ as a percentage, with its sign

**Principle:** The delays are the same in every measurement, so they are systematic. A stopwatch that starts late lags behind and the reading is too short, and a stopwatch that stops late shows too much. So the delays act in opposite directions. The true time is obtained by subtracting the error from the reading, and the relative share is calculated by dividing the error by the true time.

**Formula:** $$\begin{aligned} t_\text{reading} &= t_\text{true} - \tau_1 + \tau_2 \\ \Delta t_\text{sys} &= t_\text{reading} - t_\text{true} = \tau_2 - \tau_1 \\ t_\text{true} &= t_\text{reading} - \Delta t_\text{sys} \\ \varepsilon_\text{sys} &= \dfrac{\Delta t_\text{sys}}{t_\text{true}} \cdot 100\,\% \end{aligned}$$

**Conversions:** All times are in seconds, so no conversions are needed.

**Substitution:** $\Delta t_\text{sys} = 0.12\,\text{s} - 0.18\,\text{s} = -0.06\,\text{s}$, so $t_\text{true} = 3.44\,\text{s} - (-0.06\,\text{s}) = 3.50\,\text{s}$ and $\varepsilon_\text{sys} = \dfrac{-0.06\,\text{s}}{3.50\,\text{s}} \cdot 100\,\% = -1.714\,\%$

**Answer:** $-2\,\%$, because the difference of the delays, $-0.06\,\text{s}$, has only one significant figure, and the relative share cannot be more precise than that. Two figures, $-1.7\,\%$, is also accepted. The minus sign tells that the reading is too short.

**Reasonableness:** The starting delay is larger than the stopping delay, so the reading comes out short, and the sign is negative. The delays cancel each other for the most part: the error is only a third of the starting delay. Check: the true time $3.50\,\text{s}$ gives, after the delays, the reading $3.44\,\text{s}$, and $0.06\,\text{s} : 3.5\,\text{s} \approx 0.017$.

## fy1-3-L3-02
**Given:** the number of sheets $n = 250$, the smallest scale division $d = 1.0\,\text{mm}$
**Find:** the error estimate of the thickness of one sheet $\Delta h_1$ in the unit $\mu\text{m}$
**Principle:** The thickness of the stack is the sum of $n$ equally thick sheets, $h = n h_1$. The reading of the stack's thickness has an uncertainty, and because the number of sheets is exact, the uncertainty of the thickness of one sheet is the uncertainty of the stack divided by $n$.
**Formula:** $$\begin{aligned} \Delta h &= \dfrac{d}{2} \\ \Delta h_1 &= \dfrac{\Delta h}{n} \\ &= \dfrac{d}{2n} \end{aligned}$$
**Conversions:** The result comes out in millimetres. Since $1\,\text{mm} = 1000\,\mu\text{m}$, $1000\,\mu\text{m}$ is written in place of the millimetre.
**Substitution:** $\Delta h_1 = \dfrac{1.0\,\text{mm}}{2 \cdot 250} = \dfrac{0.5\,\text{mm}}{250} = 0.0020\,\text{mm}$, that is, $\Delta h_1 = 0.0020 \cdot 1000\,\mu\text{m} = 2.0\,\mu\text{m}$
**Answer:** $2\,\mu\text{m}$, one significant figure, because the error estimate is rounded to one significant figure; the number of sheets is an exact number.
**Reasonableness:** The thickness of ordinary copy paper is about $0.1\,\text{mm} = 100\,\mu\text{m}$, so the relative uncertainty is about $2\,\%$. Measuring one sheet directly with a ruler would give an uncertainty of $0.5\,\text{mm}$, that is, about $500\,\%$ of its thickness, so measuring the stack reduces the relative uncertainty to a 250th.

## fy1-3-L3-03
**Given:** true value $x_\text{true} = 8.00\,\text{cm}$; readings $8.04\,\text{cm}$, $8.07\,\text{cm}$, $80.5\,\text{mm}$, $0.0809\,\text{m}$ and $8.05\,\text{cm}$; $n = 5$

**Find:** a) the estimate of the systematic error $\Delta x_\text{sys}$ in the unit $\text{cm}$; b) the estimate of random error $\Delta x$ and its comparison with the systematic error

**Principle:** The readings are close together but all above the true value. The mean reduces random error, so its difference from the true value describes the systematic error that remains. Random error is estimated with half of the range, and the error is clear only if it exceeds this scatter.

**Formula:** $$\begin{aligned} \bar{x} &= \dfrac{x_1 + \dots + x_5}{5} \\ \Delta x_\text{sys} &= \bar{x} - x_\text{true} \\ \Delta x &= \dfrac{x_\text{max} - x_\text{min}}{2} \end{aligned}$$

**Conversions:** The readings are converted to centimetres: $80.5\,\text{mm} = 8.05\,\text{cm}$ and $0.0809\,\text{m} = 8.09\,\text{cm}$.

**Substitution:** The sum is $$\begin{aligned} &8.04\,\text{cm} + 8.07\,\text{cm} + 8.05\,\text{cm} \\ &+ 8.09\,\text{cm} + 8.05\,\text{cm} \\ &= 40.30\,\text{cm} \end{aligned}$$, so $\bar{x} = \dfrac{40.30\,\text{cm}}{5} = 8.06\,\text{cm}$ and $\Delta x_\text{sys} = 8.06\,\text{cm} - 8.00\,\text{cm} = 0.06\,\text{cm}$. In part b) $\Delta x = \dfrac{8.09\,\text{cm} - 8.04\,\text{cm}}{2} = 0.025\,\text{cm}$.

**Answer:** a) $0.06\,\text{cm}$, one significant figure; the difference is to two decimal places. b) $\Delta x = 0.025\,\text{cm} \approx 0.03\,\text{cm}$, so the systematic error is about twice the scatter, that is, clearly larger than the scatter.

**Reasonableness:** All the readings are above the true value and the shift is larger than the scatter, so this is not chance but a systematic error, for example a wrong zero of the callipers. Its size $0.6\,\text{mm}$ is plausible for vernier callipers. If $0.06\,\text{cm}$ is subtracted from all the readings, they are $7.98\,\text{cm}$–$8.03\,\text{cm}$, that is, close to the true value.

## fy1-3-L1-06
**Find:** which of the situations is a systematic error.
**Principle:** A systematic error is almost the same in direction and size in every measurement, for example a wrong zero point of an instrument. A random error varies at random in either direction, and a gross error is a single mistake that shows up as a result differing from the others.
**Model answer:** The systematic error is the wrong zero point of the thermometer: in ice water the thermometer reads about $1.5\,{}^\circ\text{C}$ too high every time, so all readings shift in the same direction.

Repeating and averaging do not remove it, but comparison with a known value (ice water is $0\,{}^\circ\text{C}$) reveals it, and the readings are corrected by subtracting the error. The varying moment of stopping the clock and the varying viewing direction are random errors, which the mean reduces.

The wrongly recorded number $34.2\,\text{s}$ is a gross error, which is checked and corrected.

## fy1-3-L1-07
**Given:** $x_1 = 5.41\,\text{cm}$, $x_2 = 5.47\,\text{cm}$, $x_3 = 5.39\,\text{cm}$, $x_4 = 5.44\,\text{cm}$, $x_5 = 5.43\,\text{cm}$; $n = 5$
**Find:** the mean $\bar{x}$ in $\text{cm}$, rounded to the precision of the error estimate $\Delta x$
**Principle:** The result is given in the form $\bar{x} \pm \Delta x$. The error estimate is rounded to one significant figure (two if the first figure is 1), and the mean is rounded to the same decimal place, because the figures after the decimal place of the error estimate are already uncertain.
**Formula:** $$\begin{aligned} \bar{x} &= \dfrac{x_1 + x_2 + x_3 + x_4 + x_5}{5} \\ \Delta x &= \dfrac{x_\text{max} - x_\text{min}}{2} \end{aligned}$$
**Conversions:** All lengths are in centimetres, so no conversions are needed.
**Substitution:** The sum of the results is $$\begin{aligned} &5.41\,\text{cm} + 5.47\,\text{cm} + 5.39\,\text{cm} \\ &+ 5.44\,\text{cm} + 5.43\,\text{cm} \\ &= 27.14\,\text{cm} \end{aligned}$$, so $\bar{x} = \dfrac{27.14\,\text{cm}}{5} = 5.428\,\text{cm}$ and $\Delta x = \dfrac{5.47\,\text{cm} - 5.39\,\text{cm}}{2} = 0.04\,\text{cm}$
**Answer:** $5.43\,\text{cm}$, because the error estimate $0.04\,\text{cm}$ is a one-figure number at the hundredths place (the first figure is not 1). The result is $5.43\,\text{cm} \pm 0.04\,\text{cm}$.
**Reasonableness:** The interval $5.43\,\text{cm} \pm 0.04\,\text{cm}$, that is $5.39\,\text{cm}$–$5.47\,\text{cm}$, covers all five results. The result $5.428\,\text{cm}$ would be too precise, because it would imply knowing the width to the thousandths, although the error estimate is in hundredths.

## fy1-3-L1-08
**Given:** the smallest scale division of the ruler $d_\text{r} = 1.0\,\text{mm}$, the smallest step of the calliper display $d_\text{c} = 0.01\,\text{mm}$
**Find:** how many times smaller the uncertainty of the calliper reading $\Delta x_\text{c}$ is than that of the ruler $\Delta x_\text{r}$
**Principle:** The uncertainty of each reading is estimated as half of the smallest reading interval: when reading a scale, the reading is placed between the marks, and a digital display rounds the reading to the nearest step.

A smaller reading interval means a smaller reading uncertainty, so the calliper is the more precise instrument. This is an estimate of the reading; the total uncertainty of a measurement can also be affected by the instrument and the method.
**Formula:** $$\begin{aligned} \Delta x_\text{r} &= \dfrac{d_\text{r}}{2} \\ \Delta x_\text{c} &= \dfrac{d_\text{c}}{2} \\ \Delta x_\text{r} : \Delta x_\text{c} &= \dfrac{\Delta x_\text{r}}{\Delta x_\text{c}} \end{aligned}$$
**Conversions:** Both intervals are in millimetres, so no conversions are needed.
**Substitution:** $\Delta x_\text{r} = \dfrac{1.0\,\text{mm}}{2} = 0.5\,\text{mm}$ and $\Delta x_\text{c} = \dfrac{0.01\,\text{mm}}{2} = 0.005\,\text{mm}$, so $0.5\,\text{mm} : 0.005\,\text{mm} = 100$
**Answer:** $100$ times smaller. The ratio is exact, because both uncertainties are estimated with the same rule (half of the reading interval). The reading uncertainty of the calliper is a hundredth of that of the ruler.
**Reasonableness:** The ratio is the same as the ratio of the reading intervals $1.0\,\text{mm} : 0.01\,\text{mm} = 100$, because halving cancels out. With a ruler the thickness is read to half a millimetre and with a calliper to half a hundredth of a millimetre, which matches everyday experience that a calliper is more precise.

## fy1-3-L2-05
**Given:** the eight times $t_{10}$ (10 revolutions) of the table: $18.12\,\text{s}$, $18.31\,\text{s}$, $18.05\,\text{s}$, $18.27\,\text{s}$, $18.19\,\text{s}$, $18.35\,\text{s}$, $18.10\,\text{s}$ and $18.22\,\text{s}$; $n = 8$
**Find:** the mean time of one revolution $\bar{T}$ and its error estimate $\Delta T$ in the unit $\text{s}$
**Principle:** A time taken by hand has a random error, so the result is the mean and the error estimate is half of the range.

The time of one revolution is obtained from the time of ten revolutions by dividing both the mean and the error estimate by the exact number $10$.
**Formula:** $$\begin{aligned} \bar{t}_{10} &= \dfrac{t_1 + \dots + t_8}{8} \\ \Delta t_{10} &= \dfrac{t_\text{max} - t_\text{min}}{2} \\ \bar{T} &= \dfrac{\bar{t}_{10}}{10} \\ \Delta T &= \dfrac{\Delta t_{10}}{10} \end{aligned}$$
**Conversions:** Not needed: all times are in seconds.
**Substitution:** The sum is $145.61\,\text{s}$, so $\bar{t}_{10} = \dfrac{145.61\,\text{s}}{8} = 18.20125\,\text{s}$ and $\Delta t_{10} = \dfrac{18.35\,\text{s} - 18.05\,\text{s}}{2} = 0.15\,\text{s}$. Thus $\bar{T} = \dfrac{18.20125\,\text{s}}{10} = 1.820125\,\text{s}$ and $\Delta T = \dfrac{0.15\,\text{s}}{10} = 0.015\,\text{s}$.
**Answer:** The error estimate $0.015\,\text{s}$ is a two-figure number because the first figure is 1, so the result is rounded to thousandths: $T = 1.820\,\text{s} \pm 0.015\,\text{s}$.
**Reasonableness:** The usual speed of a turntable is $33.33$ revolutions per minute, so one revolution takes $60\,\text{s} : 33.33 = 1.800\,\text{s}$. The measured $1.820\,\text{s} \pm 0.015\,\text{s}$ has the right order of magnitude, but $1.800\,\text{s}$ falls just outside that interval; the turntable may therefore be turning slightly slowly, or the timing may have a small systematic error.

Timing ten revolutions reduces the relative share of the reaction time: the error estimate $0.15\,\text{s}$ is only about $0.8\,\%$ of the time $18.2\,\text{s}$.

## fy1-3-L2-06
**Given:** known volume $V_\text{true} = 50.0\,\text{ml}$; the results of group A $50.9\,\text{ml}$, $51.1\,\text{ml}$, $50.8\,\text{ml}$, $51.0\,\text{ml}$, $50.9\,\text{ml}$ and the results of group B $49.4\,\text{ml}$, $50.5\,\text{ml}$, $49.8\,\text{ml}$, $50.3\,\text{ml}$, $50.1\,\text{ml}$
**Find:** the deviation of the mean of series A $\bar{V}_\text{A} - V_\text{true}$ with its sign in $\text{ml}$; which series is more repeatable and which is closer to the true value
**Principle:** Repeatability tells about random error, and it is described by the half-range $\Delta V$. The difference between the mean and the known value tells about systematic error, which repeating does not reduce.
**Formula:** $$\begin{aligned} \bar{V} &= \dfrac{V_1 + \dots + V_5}{5} \\ \Delta V &= \dfrac{V_\text{max} - V_\text{min}}{2} \\ \text{deviation} &= \bar{V}_\text{A} - V_\text{true} \end{aligned}$$
**Conversions:** Not needed: all volumes are in millilitres.
**Substitution:** $\bar{V}_\text{A} = \dfrac{254.7\,\text{ml}}{5} = 50.94\,\text{ml}$, so the deviation is $50.94\,\text{ml} - 50.0\,\text{ml} = 0.94\,\text{ml}$. In addition $\Delta V_\text{A} = \dfrac{51.1\,\text{ml} - 50.8\,\text{ml}}{2} = 0.15\,\text{ml}$ and $\Delta V_\text{B} = \dfrac{50.5\,\text{ml} - 49.4\,\text{ml}}{2} = 0.55\,\text{ml}$; $\bar{V}_\text{B} = 50.02\,\text{ml}$.
**Answer:** $+0.94\,\text{ml}$. The readings are three-figure numbers, and since the error estimate $\Delta V_\text{A} = 0.15\,\text{ml}$ is to hundredths, the deviation is also given in hundredths. Series A is more repeatable ($0.15\,\text{ml} < 0.55\,\text{ml}$), but all its results are over $50\,\text{ml}$, so it has a systematic error.

The mean of series B is closer to the true value, although its scatter is larger.
**Reasonableness:** All of A's results are on the same side of the true value, and the deviation $0.94\,\text{ml}$ is many times larger than the scatter $\Delta V_\text{A} = 0.15\,\text{ml}$, so the deviation is probably not random. Good repeatability therefore does not guarantee a correct result.

## fy1-3-L2-07
**Given:** period $T \approx 1.5\,\text{s}$; uncertainty due to reaction time for the whole measured time $\Delta t = 0.2\,\text{s}$ (an estimate); required relative uncertainty at most $1\,\%$
**Find:** the minimum number of swings $N$
**Principle:** Reaction time acts once at the start and once at the end, whether the measured time is short or long. When $N$ swings are timed and the time is divided by $N$, the uncertainty is divided by $N$ as well.
**Formula:** $$\begin{aligned} \Delta T &= \dfrac{\Delta t}{N} \\ \dfrac{\Delta T}{T} &\le 0.01 \\ \dfrac{\Delta t}{N \cdot T} &\le 0.01 \\ N &\ge \dfrac{\Delta t}{0.01 \cdot T} \end{aligned}$$
**Conversions:** Not needed: all times are in seconds, and $1\,\% = 0.01$.
**Substitution:** $N \ge \dfrac{0.2\,\text{s}}{0.01 \cdot 1.5\,\text{s}} = 13.33\ldots$
**Answer:** At least $14$ swings must be timed, because $N$ is an integer and $13$ is not enough ($0.2\,\text{s} : (13 \cdot 1.5\,\text{s}) \approx 1.03\,\%$).
**Reasonableness:** Check: $N = 14$ gives $\Delta T = 0.2\,\text{s} : 14 \approx 0.0143\,\text{s}$ and $0.0143\,\text{s} : 1.5\,\text{s} \approx 0.95\,\%$, so the requirement is met. Timing a single swing would give the uncertainty $0.2\,\text{s} : 1.5\,\text{s} \approx 13\,\%$.
**Model answer:** The error from reaction time does not grow with the length of the time; it is about the same at the start and at the end. A long measurement is divided among many swings, so the share per swing becomes smaller. Repeating also reduces random error through the mean.

## fy1-3-L3-04
**Given:** the eight times of the table; the sixth result $2.97\,\text{s}$ differs from the others, and the laboratory notebook has a note at it that the clock was stopped late
**Find:** may the result be left out, the mean $\bar{t}$ in $\text{s}$, and what would be done if no reason had been recorded
**Principle:** A clearly deviating result is checked, but it is not removed merely because it deviates. It may be left out only if the reason for the gross error is found and the omission is justified and recorded. Here the notebook note gives the reason: the clock was stopped late.

If no reason is found, the result stays in the data and the deviation is described in the uncertainty.
**Formula:** $$\begin{aligned} \bar{t} &= \dfrac{\sum t_i}{n} \\ &= \dfrac{t_1 + \dots + t_n}{n} \\ n &= 7 \end{aligned}$$
**Conversions:** Not needed: all times are in seconds.
**Substitution:** The sum of the results is $$\begin{aligned} &2.41\,\text{s} + 2.38\,\text{s} + 2.44\,\text{s} + 2.40\,\text{s} \\ &+ 2.43\,\text{s} + 2.39\,\text{s} + 2.42\,\text{s} \\ &= 16.87\,\text{s} \end{aligned}$$, so $\bar{t} = \dfrac{16.87\,\text{s}}{7} = 2.41\,\text{s}$
**Answer:** The result may be left out, because the notebook note gives the reason and the omission is recorded; the mean is $2.41\,\text{s}$, three significant figures like the measurements. The half-range is $(2.44\,\text{s} - 2.38\,\text{s}) : 2 = 0.03\,\text{s}$.

If no reason had been found, the result would stay in the data: the mean would be $19.84\,\text{s} : 8 = 2.48\,\text{s}$ and the half-range $(2.97\,\text{s} - 2.38\,\text{s}) : 2 \approx 0.3\,\text{s}$, ten times as large. The result would be given with this uncertainty, $t = 2.5\,\text{s} \pm 0.3\,\text{s}$, the deviation would be mentioned, and it would be worth repeating the measurement.
**Reasonableness:** With the deviating result the mean shifts by $0.07\,\text{s}$, which is over twice the half-range $0.03\,\text{s}$. The omission is based on the recorded reason and not on the size of the deviation $2.97\,\text{s} - 2.41\,\text{s} = 0.56\,\text{s}$: on the basis of the notebook note the result is a gross error.

## fy1-3-L3-05
**Given:** $\rho_\text{A} = 2.74\,\text{g/cm}^3$, $\Delta\rho_\text{A} = 0.05\,\text{g/cm}^3$; $\rho_\text{B} = 2.60\,\text{g/cm}^3$, $\Delta\rho_\text{B} = 0.05\,\text{g/cm}^3$; the student's conclusion: the difference is about $5\,\%$, so the results are consistent
**Find:** the error in the student's reasoning, whether the results are consistent, and the gap $E$ between the uncertainty intervals in $\text{g/cm}^3$
**Principle:** Here the consistency of two results is judged in a simplified way with the intervals of the stated uncertainty estimates, not with the percentage by which the results differ.

If the intervals $\rho \pm \Delta\rho$ overlap, a difference cannot be shown; if they do not, the difference is greater than the stated uncertainties explain. The uncertainties are estimates, not certain limits.
**Formula:** the gap is the difference between the difference of the results and the sum of the uncertainties: $E = |\rho_\text{A} - \rho_\text{B}| - (\Delta\rho_\text{A} + \Delta\rho_\text{B})$
**Conversions:** Not needed: all values are in $\text{g/cm}^3$.
**Substitution:** $$\begin{aligned} E &= |2.74\,\text{g/cm}^3 - 2.60\,\text{g/cm}^3| \\ &- (0.05\,\text{g/cm}^3 + 0.05\,\text{g/cm}^3) \\ &= 0.14\,\text{g/cm}^3 - 0.10\,\text{g/cm}^3 \\ &= 0.04\,\text{g/cm}^3 \end{aligned}$$
**Answer:** $0.04\,\text{g/cm}^3$, two decimal places like the results. The student's error is to judge consistency by the percentage difference: the intervals $2.69$–$2.79\,\text{g/cm}^3$ and $2.55$–$2.65\,\text{g/cm}^3$ do not overlap, and a gap of $0.04\,\text{g/cm}^3$ is left between them.

Because the given uncertainty intervals do not overlap, the results are not consistent according to these stated uncertainty estimates. The uncertainty estimates are not certain limits, however, and the separation of the intervals alone does not decide whether the difference is statistically significant.

The cause of the difference is worth looking for, for example in a systematic error. The difference still does not prove either result wrong.
**Reasonableness:** The uncertainties are about $2\,\%$ of the results, so the $5\,\%$ difference is over twice as large as they are. If B were $2.66\,\text{g/cm}^3$, the intervals would overlap although the results would still differ by $0.08\,\text{g/cm}^3$.

## fy1-3-L2-08
**Given:** light ball: $14.3\,\text{s}$, $14.1\,\text{s}$, $14.4\,\text{s}$, $14.2\,\text{s}$, $14.5\,\text{s}$; heavy ball: $14.4\,\text{s}$, $14.2\,\text{s}$, $14.5\,\text{s}$, $14.3\,\text{s}$, $14.4\,\text{s}$; uncertainty of the hand-timed measurement $\Delta t = 0.2\,\text{s}$ for each result
**Find:** which conclusion the data support when the difference of the averages is compared with the uncertainty $\Delta t$
**Principle:** The difference of two averages is compared with the uncertainty. If the difference is smaller than the uncertainty, a difference cannot be shown by the measurement; this does not, however, prove that the quantities are equal. A result must also not be given more precisely than the uncertainty allows.
**Model answer:** The averages given by the calculator are $\bar{t}_\text{light} = \dfrac{71.5\,\text{s}}{5} = 14.30\,\text{s}$ and $\bar{t}_\text{heavy} = \dfrac{71.8\,\text{s}}{5} = 14.36\,\text{s}$, so the difference is $14.36\,\text{s} - 14.30\,\text{s} = 0.06\,\text{s}$. This is a third of the uncertainty $0.2\,\text{s}$. The variation within a series is described by the range, the difference between the largest and smallest result: $14.5\,\text{s} - 14.1\,\text{s} = 0.4\,\text{s}$ for the light ball and $14.5\,\text{s} - 14.2\,\text{s} = 0.3\,\text{s}$ for the heavy ball. The range of each series is at least five times the difference of the averages and the series largely overlap, so the difference can be mere random variation.

The correct conclusion is that the data do not show that the mass of the ball affects the swing time. The claim "the heavy ball swings more slowly" goes beyond the data, because it treats a difference within the uncertainty as real.

The claim "mass has no effect" goes too far, because the measurement cannot tell apart even a small real difference.

The time of ten swings $14.300\,\text{s}$ is over-precise, because the uncertainty $0.2\,\text{s}$ allows only a tenth of a second, for example a time of ten swings of $14.3\,\text{s} \pm 0.2\,\text{s}$ (the time of one swing is about $1.43\,\text{s} \pm 0.02\,\text{s}$).

To detect a difference, more accurate timing would be needed, for example a light gate, or a longer measured time.

## fy1-3-L1-09
**Given:** measurements $1.004$; $1.012$; $1.008$; $1.014$; $1.012$ (in $\text{g/cm}^3$); from the table (MAFY table, density of water at different temperatures) $\rho_\text{table} = 0.998206\,\text{g/cm}^3$ at $20\,{}^\circ\text{C}$
**Asked:** the deviation of the mean $\bar{x}$ from the table value in percent
**Principle:** The measurement result is the mean $\bar{x}$, and it is compared with the known table value. The deviation is divided by the table value and given as a percentage.
**Formula:** $$\begin{aligned} \bar{x} &= \dfrac{x_1 + x_2 + x_3 + x_4 + x_5}{5} \\ \text{deviation} &= \dfrac{\bar{x} - \rho_\text{table}}{\rho_\text{table}}\cdot100\,\% \end{aligned}$$
**Conversions:** All densities are in $\text{g/cm}^3$, so no conversions are needed; the deviation is a dimensionless ratio multiplied by one hundred to give percent.
**Substitution:** $$\begin{aligned} \bar{x} &= \dfrac{\begin{matrix} 1.004 + 1.012 + 1.008 \\ {} + 1.014 + 1.012 \end{matrix}}{5}\,\dfrac{\text{g}}{\text{cm}^3} \\ &= 1.010\,\dfrac{\text{g}}{\text{cm}^3} \end{aligned}$$ and $$\begin{aligned} &\text{deviation} \\ &= \dfrac{1.010 - 0.998206}{0.998206} \\ &\cdot100\,\% \\ &= 1.18\,\% \end{aligned}$$
**Answer:** $1.2\,\%$ (more precisely $1.18\,\%$), two significant figures, because the difference $$\begin{aligned} &1.010\,\text{g/cm}^3 \\ &- 0.998\,\text{g/cm}^3 \\ &= 0.012\,\text{g/cm}^3 \end{aligned}$$ has two significant figures. The table value is from the MAFY table (density of water at different temperatures); an answer within about $\pm 4\,\%$ is accepted.

Additionally: the error estimate is $$\begin{aligned} \Delta x &= \tfrac{1.014 - 1.004}{2}\,\text{g/cm}^3 \\ &= 0.005\,\text{g/cm}^3 \end{aligned}$$, so the interval $\bar{x} \pm \Delta x$ is $1.005\ldots1.015\,\text{g/cm}^3$ and does not contain the table value: the measurements probably have a systematic error.
**Reasonableness:** All measurements are above the table value and the deviation is over one percent, but the density of water is about $1\,\text{g/cm}^3$, so the mean is of the right size and the deviation is small.

## fy1-3-L3-06
**Given:** CERN's press release of 23 September 2011 and its updates: a distance of about $730\,\text{km}$ between the source and the detector, measured with an uncertainty of $20\,\text{cm}$; the neutrinos' time of flight measured to better than $10\,\text{ns}$; over $15\,000$ neutrino events.

The speed of light in a vacuum $c = 2.998\cdot10^{8}\,\text{m/s}$ and the deviation $\Delta t = 60\,\text{ns}$.

**Find:** a) the measurement and its accuracy, why the result was surprising; b) the light travel time $t$, the relative deviation $\dfrac{\Delta t}{t}$ as a percentage and the distance $\Delta s$ light travels in the time $\Delta t$; c) what was found later and the kind of error; d) why one deviating result does not overturn a theory

**Principle:** A speed is found by measuring a distance and a travel time. If the neutrinos arrive sooner than light could, their speed would be greater than $c$. The size of the deviation is judged by comparing it with the whole travel time and with the uncertainties of the measurements.

**Model answer a):** The researchers measured the time the neutrinos took from CERN to the Gran Sasso laboratory. The distance was measured with an uncertainty of $20\,\text{cm}$ and the time to better than $10\,\text{ns}$, with GPS systems and atomic clocks.

The neutrinos seemed to arrive about $60\,\text{ns}$ sooner than light could have. The result was surprising because by Einstein's theory of relativity nothing travels faster than light, and many earlier experiments had found no deviation from the theory.

**Formula:** $$\begin{aligned} s &= ct \\ t &= \dfrac{s}{c} \\ \Delta s &= c\,\Delta t \\ \text{relative deviation} &= \dfrac{\Delta t}{t} \end{aligned}$$

**Conversions:** $s = 730\,\text{km} = 7.30\cdot10^{5}\,\text{m}$ and $\Delta t = 60\,\text{ns} = 60\cdot10^{-9}\,\text{s} = 6.0\cdot10^{-8}\,\text{s}$

**Substitution:** The light travel time:

$$\begin{aligned}
t &= \dfrac{s}{c} \\
&= \dfrac{7.30\cdot10^{5}\,\text{m}}{2.998\cdot10^{8}\,\text{m/s}} \\
&\approx 2.435\cdot10^{-3}\,\text{s}
\end{aligned}$$

The relative deviation:

$$\begin{aligned}
\dfrac{\Delta t}{t} &= \dfrac{6.0\cdot10^{-8}\,\text{s}}{2.435\cdot10^{-3}\,\text{s}} \\
&\approx 2.46\cdot10^{-5} \\
&= 0.00246\,\%
\end{aligned}$$

The distance light travels during the deviation:

$$\begin{aligned}
\Delta s &= c\,\Delta t \\
&= 2.998\cdot10^{8}\,\text{m/s} \cdot 6.0\cdot10^{-8}\,\text{s} \\
&\approx 18\,\text{m}
\end{aligned}$$

**Model answer b):** Light takes about $2.4\,\text{ms}$ for the distance, and the deviation is only about $0.0025\,\%$ of it, about $25$ parts per million. CERN's press release rounds the same result to “$20$ parts per million”.

The deviation corresponds to $18\,\text{m}$ of distance, almost a hundred times the distance uncertainty $20\,\text{cm}$. The distance measurement could not explain the result, so the error was worth looking for in the timing.

**Model answer c):** The researchers found two possible sources of error in the measuring system: the oscillator of the GPS synchronization and the optical fibre connector that brings the GPS signal to the experiment's master clock.

Later the original result was attributed to a faulty element of the experiment's fibre optic timing system.

The independent ICARUS experiment measured a neutrino time of flight consistent with the speed of light, and next four experiments at Gran Sasso (Borexino, ICARUS, LVD and OPERA) all measured a time of flight consistent with the speed of light.

The error was systematic. The faulty timing system shifted every measurement in the same direction, so the result stayed the same although more than $15\,000$ neutrinos were observed.

A random error shrinks when there are many measurements, but a systematic error does not shrink when the measurement is repeated with the same equipment. That is why independent measurements with different equipment were needed.

**Model answer d):** The theory of relativity has been tested in many experiments, and no deviations have been found. When one measurement contradicts all of them, it is more likely that the measurement has an unnoticed systematic error than that all the earlier results are wrong.

An everyday example: if a thermometer shows boiling water at normal pressure to be at $80\,{}^\circ\text{C}$, we first suspect the thermometer, not the boiling point of water. A deviating result can still be a sign of new physics, so it is not dismissed but checked.

The theory would change only if independent experiments repeated the result. OPERA acted correctly when it published its result for others to examine.

**Answer:** The relative deviation is $\dfrac{\Delta t}{t} \approx 0.0025\,\%$, or $2.5\cdot10^{-5}$ (calculated value $0.00246\,\%$), two significant figures, because the deviation $60\,\text{ns}$ is given to two figures.

**Reasonableness:** Light travels a kilometre in about $3.3\,\mu\text{s}$, so $730\,\text{km}$ takes about $730 \cdot 3.3\,\mu\text{s} \approx 2.4\,\text{ms}$. The deviation $60\,\text{ns}$ is about $40\,000$ times smaller than the travel time, which matches the ratio $2.5\cdot10^{-5}$. That is why the result was taken seriously only once the accuracy of the timing had been checked.

## fy1-3-L1-10
**Find:** the order of magnitude of the mass $m$ of the water in the tub.
**Principle:** One litre of water has a mass of about $1\,\text{kg}$ (given in the task), so the mass of the water in kilograms is the number of litres times $1\,\text{kg/l}$. For an order of magnitude it is enough that the volume has the right power of ten.
**Model answer:** The estimate uses $m = V\cdot1\,\text{kg/l}$.
**Assumptions.** A full tub holds $V \approx 150\,\textsf{l}$ (everyday experience: a bucket is about $10\,\textsf{l}$ and a tub takes about $15$ bucketfuls; a reasonable range is $100\ldots250\,\textsf{l}$). Check: according to the MAFY table the density of water is $998.2\,\text{kg/m}^3$ ($20\,{}^\circ\text{C}$), so a litre has a mass of $0.998\,\text{kg}$.
**Conversion.** The volume stays in litres, because the mass is given per litre: no conversion is needed.
**Formula in symbols.** $m = V\cdot1\,\text{kg/l}$.
**Estimate in your head.** $V \approx 150\,\textsf{l}$ gives $m \approx 150\,\text{kg}$, so about $10^{2}\,\text{kg}$.
**Calculation.** $m = 150\,\textsf{l}\cdot1\,\text{kg/l} = 150\,\text{kg}$, that is $1.5\cdot10^{2}\,\text{kg}$. The factor $1.5$ is below $3$, so the order of magnitude is $10^{2}\,\text{kg}$.
**Answer:** $10^{2}\,\text{kg}$.
**Reasonableness:** With other assumptions ($V = 100\ldots250\,\textsf{l}$) the mass is $100\ldots250\,\text{kg}$, always the same order of magnitude. The result is sensible: a litre of water weighs about a kilogram and a tub takes about a hundred litres or more, so the mass is about a hundred kilograms, the mass of a couple of adults.

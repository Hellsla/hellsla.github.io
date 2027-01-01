## fy1-8-L1-01
**Given:** measured time $t = 4.0\,\text{s}$, timing uncertainty $\Delta t = 0.2\,\text{s}$
**Find:** the relative uncertainty $\varepsilon$ of the time as a percentage
**Principle:** The relative uncertainty tells what fraction of the measurement result is uncertainty. You get it by dividing the uncertainty by the measured value.
**Formula:** $$\begin{aligned} \varepsilon &= \dfrac{\Delta t}{t} \end{aligned}$$
**Conversions:** Both $\Delta t$ and $t$ are in seconds, so the units cancel. The quotient is multiplied by one hundred to get a percentage.
**Substitution:** $\varepsilon = \dfrac{0.2\,\text{s}}{4.0\,\text{s}} = 0.050 = 5.0\,\%$
**Answer:** $5\,\%$, one significant figure like the uncertainty $0.2\,\text{s}$ (calculator value $5.0\,\%$).
**Reasonableness:** Four seconds is 20 times the uncertainty $0.2\,\text{s}$, so the uncertainty is about $\tfrac{1}{20} = 5\,\%$ of the measured time.

## fy1-8-L1-02
**Given:** five measurements $12.3\,\text{s}$, $12.5\,\text{s}$, $12.2\,\text{s}$, $12.6\,\text{s}$ and $12.4\,\text{s}$
**Find:** the mean $\bar{t}$ of the measurements in seconds
**Principle:** Random timing errors are sometimes too high and sometimes too low. When the measurement is repeated, the errors partly cancel, so the mean is a better estimate than a single measurement.
**Formula:** $$\begin{aligned} \bar{t} &= \dfrac{t_1 + t_2 + t_3 + t_4 + t_5}{5} \end{aligned}$$
**Conversions:** All times are already in seconds, so no conversions are needed.
**Substitution:** the sum of the times is $62.0\,\text{s}$, so $\bar{t} = \dfrac{62.0\,\text{s}}{5} = 12.4\,\text{s}$
**Answer:** $12.4\,\text{s}$, three significant figures like the measurements.
**Reasonableness:** The mean lies between the smallest measurement $12.2\,\text{s}$ and the largest $12.6\,\text{s}$, as a mean must. It is also at the middle measurement $12.4\,\text{s}$, because the deviations are fairly symmetrical.

## fy1-8-L1-03
**Given:** distance $s = 1.50\,\text{m}$, time $t = 3.6\,\text{s}$
**Find:** the speed $v$ of the car in $\text{m/s}$
**Principle:** The car moves at constant speed, so the distance is directly proportional to time: $s = vt$. The speed is the ratio of distance to time.
**Formula:** $$\begin{aligned} s &= vt \\ v &= \dfrac{s}{t} \end{aligned}$$
**Conversions:** The distance is in metres and the time in seconds, so the result comes out directly in $\text{m/s}$.
**Substitution:** $v = \dfrac{1.50\,\text{m}}{3.6\,\text{s}} = 0.4167\,\text{m/s}$
**Answer:** $0.42\,\text{m/s}$, two significant figures like the time $3.6\,\text{s}$.
**Reasonableness:** The result is of the order of the speed of an ordinary toy car, less than a third of walking pace ($1.4\,\text{m/s}$). Rough check: $0.4\,\text{m/s} \cdot 3.6\,\text{s} \approx 1.4\,\text{m}$, which is close to the distance $1.5\,\text{m}$.

## fy1-8-L1-04
**Given:** five measurements $24.1\,\text{cm}$, $24.4\,\text{cm}$, $24.0\,\text{cm}$, $24.3\,\text{cm}$ and $24.2\,\text{cm}$
**Find:** the uncertainty $\Delta x$ in centimetres
**Principle:** Here the uncertainty is estimated simply as half of the range: it describes the spread of the repeated measurements around the mean. Repeats do not reveal a systematic error.
**Formula:** $$\begin{aligned} \Delta x &= \dfrac{x_\text{max} - x_\text{min}}{2} \end{aligned}$$
**Conversions:** All lengths are in centimetres, so no conversions are needed.
**Substitution:** $\Delta x = \dfrac{24.4\,\text{cm} - 24.0\,\text{cm}}{2} = \dfrac{0.4\,\text{cm}}{2} = 0.2\,\text{cm}$
**Answer:** $0.2\,\text{cm}$, one significant figure (two if the first digit is 1), because the uncertainty is given with one figure.
**Reasonableness:** The uncertainty is two millimetres, which suits a measurement made with a ruler whose smallest scale division is a millimetre. The largest deviation of the measurements from the mean $24.2\,\text{cm}$ is $0.2\,\text{cm}$.

## fy1-8-L1-05
**Given:** on the row of the lab record, distance $s = 2.00\,\text{m}$, mean of the times $\bar{t} = 4.73\,\text{s}$ and half of the range $\Delta t = 0.15\,\text{s}$
**Find:** the relative uncertainty $\varepsilon$ of the time as a percentage
**Principle:** The relative uncertainty tells what fraction of the measured time the uncertainty is. You get it by dividing the uncertainty written in the lab record by the mean time; the distance is not needed.
**Formula:** $$\begin{aligned} \varepsilon &= \dfrac{\Delta t}{\bar{t}} \end{aligned}$$
**Conversions:** Both times are in seconds, so no conversions are needed. The quotient is multiplied by one hundred to get a percentage.
**Substitution:** $\varepsilon = \dfrac{0.15\,\text{s}}{4.73\,\text{s}} = 0.0317 = 3.2\,\%$
**Answer:** $3.2\,\%$, two significant figures like the uncertainty $0.15\,\text{s}$.
**Reasonableness:** Rough estimate: $0.15 : 4.7$ is about $0.03$, that is, about $3\,\%$. The result agrees with the value $3.2\,\%$ in the table of the lab record and is below $5\,\%$, so the distance $2.00\,\text{m}$ is enough.

## fy1-8-L2-01
**Given:** five times $7.8\,\text{s}$, $8.2\,\text{s}$, $7.9\,\text{s}$, $8.1\,\text{s}$ and $8.0\,\text{s}$
**Find:** the relative uncertainty $\varepsilon$ of the result as a percentage, when the uncertainty is half of the range
**Principle:** First calculate the mean and a simple estimate of the uncertainty, half of the range. The relative uncertainty is the uncertainty divided by the mean, so it tells the quality of the measurement regardless of the unit.
**Formula:** $$\begin{aligned} \bar{t} &= \dfrac{\sum t_i}{5} \\ \Delta t &= \dfrac{t_\text{max} - t_\text{min}}{2} \\ \varepsilon &= \dfrac{\Delta t}{\bar{t}} \end{aligned}$$
**Conversions:** All times are in seconds, so no conversions are needed. The quotient is multiplied by one hundred to get a percentage.
**Substitution:** $\bar{t} = \dfrac{40.0\,\text{s}}{5} = 8.0\,\text{s}$ and $\Delta t = \dfrac{8.2\,\text{s} - 7.8\,\text{s}}{2} = 0.2\,\text{s}$, so $\varepsilon = \dfrac{0.2\,\text{s}}{8.0\,\text{s}} = 0.025 = 2.5\,\%$
**Answer:** $2.5\,\%$ (calculator value). The uncertainty $0.2\,\text{s}$ is a rough estimate with one figure, so in a report it is enough to round the relative uncertainty to one significant figure, about $3\,\%$.
**Reasonableness:** Eight seconds is 40 times the uncertainty $0.2\,\text{s}$, so the fraction is about $\tfrac{1}{40} = 2.5\,\%$. It is smaller than the $5.0\,\%$ of the $4.0\,\text{s}$ measurement, as it should be for a longer time.

## fy1-8-L2-02
**Given:** speed $v = 1.5\,\text{m/s}$, distance $s = 3.0\,\text{m}$, timing uncertainty $\Delta t = 0.20\,\text{s}$
**Find:** the relative uncertainty $\varepsilon$ of the time as a percentage
**Principle:** The car moves at constant speed, so the travel time follows from the model of uniform motion $s = vt$. After that the relative uncertainty is the uncertainty divided by the time.
**Formula:** $$\begin{aligned} s &= vt \\ t &= \dfrac{s}{v} \\ \varepsilon &= \dfrac{\Delta t}{t} \\ &= \dfrac{\Delta t\, v}{s} \end{aligned}$$
**Conversions:** The distance is in metres and the speed in $\text{m/s}$, so the time comes out in seconds. The quotient is multiplied by one hundred to get a percentage.
**Substitution:** $t = \dfrac{3.0\,\text{m}}{1.5\,\text{m/s}} = 2.0\,\text{s}$, so $\varepsilon = \dfrac{0.20\,\text{s}}{2.0\,\text{s}} = 0.10 = 10\,\%$
**Answer:** $10\,\%$, that is $0.10$, two significant figures like the distance, the speed and the uncertainty $0.20\,\text{s}$.
**Reasonableness:** In a two-second measurement, the timing uncertainty $0.20\,\text{s}$ is a tenth of the total time. The result is twice a limit of, for example, $5\,\%$, which is why the short distance is a poor choice.

## fy1-8-L2-03
**Given:** points $(t_1, s_1) = (2.0\,\text{s}, 110\,\text{cm})$ and $(t_2, s_2) = (8.0\,\text{s}, 362\,\text{cm})$
**Find:** the speed $v$ in $\text{m/s}$
**Principle:** The motion is uniform, so the distance changes steadily with time, and the speed is the ratio of the change in distance to the change in time, that is, the slope between two points.
**Formula:** $$\begin{aligned} v &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \end{aligned}$$
**Conversions:** Convert the distances to metres: $110\,\text{cm} = 1.10\,\text{m}$ and $362\,\text{cm} = 3.62\,\text{m}$.
**Substitution:** $v = \dfrac{3.62\,\text{m} - 1.10\,\text{m}}{8.0\,\text{s} - 2.0\,\text{s}} = \dfrac{2.52\,\text{m}}{6.0\,\text{s}} = 0.42\,\text{m/s}$
**Answer:** $0.42\,\text{m/s}$, two significant figures, because the time difference $6.0\,\text{s}$ is given with two figures.
**Reasonableness:** Between the points $6.0\,\text{s}$ has passed and the distance has grown by just under three metres, so the speed is about $\tfrac{2.5\,\text{m}}{6\,\text{s}} \approx 0.4\,\text{m/s}$. The line crosses the distance axis at $s_0 = 1.10\,\text{m} - 0.42\,\text{m/s} \cdot 2.0\,\text{s} = 0.26\,\text{m}$, so it does not pass through the origin, and the speed must not be calculated from the ratio $s_2 : t_2$.

## fy1-8-L2-04
**Given:** speed predicted by the hypothesis $v_\text{pred} = 0.500\,\text{m/s}$, measured speed $v_\text{meas} = 0.420\,\text{m/s}$
**Find:** the deviation of the measured value from the predicted value as a percentage
**Principle:** A hypothesis is tested by comparing the measurement with its prediction. The deviation is expressed relative to the prediction, so that the difference can be compared with the uncertainty of the measurement regardless of the unit.
**Formula:** $$\begin{aligned} \delta &= \dfrac{\left| v_\text{pred} - v_\text{meas} \right|}{v_\text{pred}} \end{aligned}$$
**Conversions:** Both speeds are in $\text{m/s}$, so the units cancel. The quotient is multiplied by one hundred to get a percentage.
**Substitution:** $\delta = \dfrac{\left| 0.500\,\text{m/s} - 0.420\,\text{m/s} \right|}{0.500\,\text{m/s}} = \dfrac{0.080}{0.500} = 0.16 = 16\,\%$
**Answer:** $16\,\%$, two significant figures like the difference of the speeds $0.080\,\text{m/s}$.
**Reasonableness:** The measured speed is below the prediction, and the difference $0.080\,\text{m/s}$ is about a sixth of the prediction ($\tfrac{1}{6} \approx 17\,\%$). If the uncertainty of the speed were only a few per cent, the difference would be too large to be chance, and the hypothesis should be rejected or checked.

## fy1-8-L3-01
**Given:** slope of the steepest line $v_\text{max} = 0.463\,\text{m/s}$, of the shallowest $v_\text{min} = 0.397\,\text{m/s}$
**Find:** the uncertainty $\Delta v$ of the speed in $\text{m/s}$
**Principle:** All lines that fit the data points within their uncertainties are plausible, so the speed is probably between the slopes of the steepest and the shallowest line. The best estimate is their mean, and the uncertainty is half of the difference.
**Formula:** $$\begin{aligned} v &= \dfrac{v_\text{max} + v_\text{min}}{2} \\ \Delta v &= \dfrac{v_\text{max} - v_\text{min}}{2} \end{aligned}$$
**Conversions:** The slopes are already in the same unit, $\text{m/s}$, so no conversions are needed.
**Substitution:** $\Delta v = \dfrac{0.463\,\text{m/s} - 0.397\,\text{m/s}}{2} = \dfrac{0.066\,\text{m/s}}{2} = 0.033\,\text{m/s}$
**Answer:** $0.033\,\text{m/s}$ (calculated value; the difference $0.066\,\text{m/s}$ is a two-figure number). As a stated uncertainty it is rounded to one significant figure, so the speed is $v = 0.43\,\text{m/s} \pm 0.03\,\text{m/s}$.
**Reasonableness:** The uncertainty is about $\tfrac{0.033}{0.430} \approx 8\,\%$ of the speed, which suits motion measured with a hand stopwatch. If the hypothesis predicted $0.50\,\text{m/s}$, it would be more than two uncertainties above the measured value: the interval is $0.397$–$0.463\,\text{m/s}$, and the prediction does not fit in it.

## fy1-8-L3-02
**Given:** temperatures $80.0\,{}^\circ\text{C}$ at time $0\,\text{min}$, $68.0\,{}^\circ\text{C}$ at $5.0\,\text{min}$, $52.0\,{}^\circ\text{C}$ at $15.0\,\text{min}$ and $47.0\,{}^\circ\text{C}$ at $20.0\,\text{min}$
**Find:** the difference between the rates of fall during the first and the last five minutes in $\text{K/min}$
**Principle:** The hypothesis "the temperature falls steadily" predicts the same rate of fall everywhere. So calculate the rate of fall for two periods and compare them. A temperature change is the same in kelvins and in degrees Celsius.
**Formula:** $$\begin{aligned} r &= -\dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T_\text{start} - T_\text{end}}{t_\text{end} - t_\text{start}} \\ \Delta r &= r_1 - r_2 \end{aligned}$$
**Conversions:** A fall in temperature in degrees Celsius equals the fall in kelvins, so a change of $1\,{}^\circ\text{C}$ is $1\,\text{K}$ and no conversion is needed.
**Substitution:** $r_1 = \dfrac{80.0\,{}^\circ\text{C} - 68.0\,{}^\circ\text{C}}{5.0\,\text{min}} = \dfrac{12.0\,\text{K}}{5.0\,\text{min}} = 2.4\,\text{K/min}$ and $r_2 = \dfrac{52.0\,{}^\circ\text{C} - 47.0\,{}^\circ\text{C}}{5.0\,\text{min}} = \dfrac{5.0\,\text{K}}{5.0\,\text{min}} = 1.0\,\text{K/min}$, so $r_1 - r_2 = 2.4\,\text{K/min} - 1.0\,\text{K/min} = 1.4\,\text{K/min}$
**Answer:** $1.4\,\text{K/min}$, two significant figures, because the time intervals $5.0\,\text{min}$ and the fall $5.0\,\text{K}$ in the last interval are given with two significant figures.
**Reasonableness:** The first rate of fall is more than twice the last one, and this difference cannot come from the reading uncertainty alone, which from the precision of the readings is about $0.1\,\text{K}$. So the hypothesis of a steady fall does not hold: the temperature falls more slowly the closer the water is to room temperature.

## fy1-8-L3-03
**Given:** total time $60\,\text{min}$, preparation $12\,\text{min}$, number of distances $N = 6$, one repeat $2.0\,\text{min}$
**Find:** the number of repeats $n$ for each distance
**Principle:** The time available for measuring is the total time minus the preparation. It is divided equally among all the repeats: there are $n$ repeats at each of the $N$ distances, and each repeat takes the same time.
**Formula:** $$\begin{aligned} t_\text{tot} &= t_\text{prep} + N\, n\, t_\text{rep} \\ t_\text{tot} - t_\text{prep} &= N\, n\, t_\text{rep} \\ n &= \dfrac{t_\text{tot} - t_\text{prep}}{N\, t_\text{rep}} \end{aligned}$$
**Conversions:** All times are in minutes, so no conversions are needed.
**Substitution:** $n = \dfrac{60\,\text{min} - 12\,\text{min}}{6 \cdot 2.0\,\text{min}} = \dfrac{48\,\text{min}}{12\,\text{min}} = 4.0$
**Answer:** $4$ repeats. The number of repeats is an exact whole number, and here the division comes out exactly.
**Reasonableness:** Four repeats at six distances make 24 measurements, and $24 \cdot 2.0\,\text{min} = 48\,\text{min}$ plus the preparation of $12\,\text{min}$ gives $60\,\text{min}$. No time is left unused, and the time set aside is not exceeded.

## fy1-8-L1-06
**Find:** the independent (manipulated) variable of the investigation.
**Principle:** The independent variable is the one the investigator changes on purpose. The dependent variable is the one that is measured and expected to change. The controlled variables are kept the same in all measurements, so that the change can be linked to the independent variable.
**Model answer:** The independent variable is the temperature of the water, because the student chooses it himself. The dependent variable is the dissolving time of the sugar cube, which he measures.

The amount of water and the size of the sugar cube are controlled, that is, they are kept the same. The clock is a measuring instrument and not a variable of the investigation.

## fy1-8-L1-07
**Find:** which of the questions presented is a good research question.
**Principle:** A good research question is precise and can be answered by measuring. It names one variable that is changed and one quantity that is measured, and the experiment can be done with the equipment available.
**Model answer:** A good question is “How does the length of the pendulum string affect the period?” The length of the string can be changed, the period can be measured, and the other factors can be kept the same.

The questions “What is a pendulum like and what parts is it made of?” and “Why does a pendulum swing back and forth at all?” are too vague or too broad for one experiment.

The question “Is a pendulum nice?” does not concern a measurable quantity.

## fy1-8-L1-08
**Find:** which sentence belongs in the results of the report and not in the discussion or the conclusion.
**Principle:** The results tell what was measured and calculated: tables, graphs, means and uncertainties. The discussion evaluates sources of error and reliability and suggests what to do differently next time. The conclusion answers the research question and takes a stand on whether the results support the hypothesis.
**Model answer:** The sentence “The mean of the five measurements was $12.4\,\text{s}$ and half of the range was $0.2\,\text{s}$.” belongs in the results, because it states calculated values without interpretation. The evaluation of a source of error (reaction time) and the suggestion for improvement (photogate) belong in the discussion, and the stand on the hypothesis belongs in the conclusion.

## fy1-8-L1-09
**Find:** which of the five statements about the research plan are true.
**Principle:** In a fair test one variable is changed, another is measured and the others are kept constant. The measurement is repeated so that the spread shows, and a difference can be demonstrated only if it exceeds the uncertainty. A result that refutes the hypothesis is still a result.
**Model answer:** 1 true: the mass is the variable to change and the travel time the variable to measure.

2 false: the angle of the ramp must be controlled, otherwise it is not known which change affected the time.

3 false: what the clock shows does not tell the uncertainty $0.2\,\text{s}$ of timing by hand, and a single run does not show the spread, so the run is repeated. 4 true: a difference smaller than $0.2\,\text{s}$ can be caused by the timing alone, so the difference cannot be demonstrated; however, this does not prove that there is no effect.

5 false: the refutation of a hypothesis is a research result, and a failed investigation is one from which nothing can be concluded.

## fy1-8-L2-05
**Given:** times of the light ball $3.12\,\text{s}$, $3.08\,\text{s}$, $3.16\,\text{s}$, $3.10\,\text{s}$ and $3.14\,\text{s}$; times of the heavy ball $3.06\,\text{s}$, $3.12\,\text{s}$, $3.04\,\text{s}$, $3.10\,\text{s}$ and $3.08\,\text{s}$
**Find:** the difference of the means as a percentage of the uncertainty, and the conclusion on whether the data supports the claim
**Principle:** When the means of two groups are compared, the difference must be compared with the spread of the measurements. Here half of the range is used as a simple estimate of the spread. If the difference does not exceed the spread and the intervals overlap, the difference cannot be shown.
**Formula:** $$\begin{aligned} \bar{t} &= \dfrac{t_1 + \dots + t_5}{5} \\ \Delta t &= \dfrac{t_\text{max} - t_\text{min}}{2} \\ p &= \dfrac{|\bar{t}_{50} - \bar{t}_{200}|}{\Delta t} \cdot 100\,\% \end{aligned}$$
**Conversions:** All times are in seconds, so no conversions are needed.
**Substitution:** The sum of the times of the light ball is $15.60\,\text{s}$, so $\bar{t}_{50} = \dfrac{15.60\,\text{s}}{5} = 3.12\,\text{s}$ and $\Delta t_{50} = \dfrac{3.16\,\text{s} - 3.08\,\text{s}}{2} = 0.04\,\text{s}$. The sum for the heavy ball is $15.40\,\text{s}$, so $\bar{t}_{200} = \dfrac{15.40\,\text{s}}{5} = 3.08\,\text{s}$ and $\Delta t_{200} = \dfrac{3.12\,\text{s} - 3.04\,\text{s}}{2} = 0.04\,\text{s}$. The difference of the means is $3.12\,\text{s} - 3.08\,\text{s} = 0.04\,\text{s}$, so $\dfrac{0.04\,\text{s}}{0.04\,\text{s}} \cdot 100\,\% = 100\,\%$.
**Answer:** $100\,\%$. The difference of the means is as large as the uncertainty. The intervals $3.12\,\text{s} \pm 0.04\,\text{s}$, that is $3.08$–$3.16\,\text{s}$, and $3.08\,\text{s} \pm 0.04\,\text{s}$, that is $3.04$–$3.12\,\text{s}$, overlap, so the data does not support the claim “the heavy ball is faster”. The test is also not fair: the balls differ in size and material as well as mass, so even a real difference could not be attributed to mass alone.
**Reasonableness:** The times of the light ball vary between $3.08$ and $3.16\,\text{s}$ and those of the heavy ball between $3.04$ and $3.12\,\text{s}$, and both balls have times in the interval $3.08$–$3.12\,\text{s}$.

So the difference is not greater than the variation within one ball.

This does not prove that mass has no effect: the difference simply cannot be shown in these measurements. More repeats and more accurate timing could show whether there is a difference.

## fy1-8-L2-06
**Find:** which change fixes the plan.
**Principle:** For the difference in times to be linked to the mass, only the mass may change. The other factors, such as the ramp angle, are kept constant. When two variables change at the same time, the difference may be caused by either.
**Model answer:** The plan is fixed by using the same ramp angle for both carts and changing only the mass of the cart.

In the original plan the mass and the angle change at the same time, so the difference in time does not tell which of them caused it.

Repeats and a more accurate clock reduce random error and the uncertainty of the measurement, but they do not remove this flaw in the design. An even heavier cart and a steeper ramp would make it worse.

## fy1-8-L2-07
**Given:** the points of the table $(t;\,s) = (0.0\,\text{s};\,0.00\,\text{m})$, $(2.0\,\text{s};\,0.62\,\text{m})$, $(4.0\,\text{s};\,1.18\,\text{m})$, $(6.0\,\text{s};\,1.83\,\text{m})$, $(8.0\,\text{s};\,2.39\,\text{m})$; the slope read by the student is $3.3$
**Find:** the speed $v$ of the car in $\text{m/s}$ and what the number $3.3$ describes
**Principle:** In uniform motion $s = vt$, so when time is on the horizontal axis and distance on the vertical axis, the slope of the line is the speed.

The student swapped the axes: when distance is on the horizontal axis, the slope is $(t_2 - t_1) : (s_2 - s_1) = 1 : v$, the reciprocal of the speed.

In addition, the axes lacked quantities and units, so from the reading $3.3$ you cannot see what it describes before the axes are named.
**Reading the graph:** The points lie almost on a line through the origin. The fitted line passes, for example, through the points $(2.0\,\text{s};\,0.60\,\text{m})$ and $(8.0\,\text{s};\,2.40\,\text{m})$. The slope is read from two points of the line, not from two adjacent measurement points.
**Formula:** $$\begin{aligned} v &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \end{aligned}$$
**Conversions:** The distance is in metres and the time in seconds, so no conversions are needed.
**Substitution:** $v = \dfrac{2.40\,\text{m} - 0.60\,\text{m}}{8.0\,\text{s} - 2.0\,\text{s}} = \dfrac{1.80\,\text{m}}{6.0\,\text{s}} = 0.30\,\text{m/s}$
**Answer:** $0.30\,\text{m/s}$, two significant figures like the points read. The student's number $3.3$ is a reciprocal: $\dfrac{1}{0.30\,\text{m/s}} = 3.3\,\text{s/m}$. In a correctly drawn graph $t$ is on the horizontal axis and $s$ on the vertical axis, and the axes have a quantity and a unit, for example $t\,(\text{s})$ and $s\,(\text{m})$.
**Reasonableness:** In the measurement points the distance grows by about $0.6\,\text{m}$ every two seconds, so the speed is about $0.3\,\text{m/s}$. The result is of the order of the speed of a toy car.

## fy1-8-L3-04
**Given:** $\bar{t}_{50} = 3.12\,\text{s} \pm 0.04\,\text{s}$, $\bar{t}_{200} = 3.08\,\text{s} \pm 0.04\,\text{s}$; hand-timing uncertainty $\Delta t_\text{hand} = 0.15\,\text{s}$; the claims of the discussion “the experiment went well”, “the hypothesis was correct” and “there were few errors”
**Find:** how many times larger than the difference of the means $\Delta t_\text{hand}$ is, and which claims the data supports
**Principle:** The discussion evaluates what the results show and how reliable they are.

The difference of the means is compared with their uncertainties. Here the uncertainty intervals of the measured values overlap, so this data does not allow a reliable conclusion that the rolling times of the balls differ.

The uncertainty of hand timing must also be taken into account when the results are interpreted.

An experiment is not said to prove a hypothesis for certain, and the sentence “there were few errors” must not be left without numbers.
**Formula:** $$\begin{aligned} d &= \bar{t}_{50} - \bar{t}_{200} \\ k &= \dfrac{\Delta t_\text{hand}}{d} \end{aligned}$$
**Conversions:** All times are in seconds, so no conversions are needed.
**Substitution:** $d = 3.12\,\text{s} - 3.08\,\text{s} = 0.04\,\text{s}$, so $k = \dfrac{0.15\,\text{s}}{0.04\,\text{s}} = 3.75 \approx 3.8$. The intervals are $3.08$–$3.16\,\text{s}$ and $3.04$–$3.12\,\text{s}$, and they overlap in the interval $3.08$–$3.12\,\text{s}$.
**Answer:** about $3.8$ times. The difference has only one significant figure, so the ratio is rough.

The data does not support the claim “the hypothesis was correct”, because the difference $0.04\,\text{s}$ is as large as the uncertainty $0.04\,\text{s}$ and the intervals overlap; a smaller mean alone is not enough.

The claim “there were few errors” does not hold either: the hand-timing uncertainty is several times as large as the difference.

The claim “the experiment went well” is too strong, because the experiment could not show a difference.

Better sentences: “The difference of the means $0.04\,\text{s}$ is as large as the uncertainty $0.04\,\text{s}$, so the data does not show a difference in the travel times of the balls; however, this does not prove that mass has no effect.”

and “The hand-timing uncertainty $0.15\,\text{s}$ is about $3.8$ times the difference, so in future a photogate should be used and the number of repeats increased.”
**Reasonableness:** When the uncertainty of the hand stopwatch is several times as large as the measured difference, a small difference ($0.04\,\text{s}$, about $1.3\,\%$ of the time) does not stand out reliably from the measurement error. The conclusion “no difference can be shown” is therefore suitably cautious. No deviating measurement was removed and the hypothesis was not declared certain.

## fy1-8-L3-05
**Given:** temperatures of the preliminary experiment in the glass container: $80.0\,{}^\circ\text{C}$ at $0.0\,\text{min}$ and $74.0\,{}^\circ\text{C}$ at $3.0\,\text{min}$; uncertainty of the fall $\Delta T_\text{fall} = 1.0\,\text{K}$, largest allowed relative uncertainty $\varepsilon_\text{max} = 5.0\,\%$
**Find:** the minimum length $t$ of the measurement period in $\text{min}$, three variables to be controlled and the way of comparing the cooling curves
**Principle:** The initial cooling rate is estimated from the change during the first three minutes of the table.

The relative uncertainty stays within the limit only if the measured fall is large enough compared with the uncertainty, just as in a time measurement where the uncertainty of the time is constant.

First the smallest sufficient fall is calculated, and then the time in which the water cools by this amount at the initial rate.
**Formula:** $$\begin{aligned} r &= -\dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T_\text{start} - T_3}{t_3 - t_\text{start}} \\ \varepsilon &= \dfrac{\Delta T_\text{fall}}{T_\text{fall}} \\ \varepsilon &\le \varepsilon_\text{max} \\ T_\text{fall} &\ge \dfrac{\Delta T_\text{fall}}{\varepsilon_\text{max}} \\ t &= \dfrac{T_\text{fall}}{r} \end{aligned}$$
**Conversions:** A percent is a hundredth: $5.0\,\% = 0.050$. A fall in temperature is the same in kelvins and degrees Celsius, so $\text{K}$ is suitable as the unit.
**Substitution:** $r = \dfrac{80.0\,{}^\circ\text{C} - 74.0\,{}^\circ\text{C}}{3.0\,\text{min}} = \dfrac{6.0\,\text{K}}{3.0\,\text{min}} = 2.0\,\text{K/min}$. Then $T_\text{fall} \ge \dfrac{1.0\,\text{K}}{0.050} = 20\,\text{K}$, so $t = \dfrac{20\,\text{K}}{2.0\,\text{K/min}} = 10\,\text{min}$.
**Answer:** at least $10\,\text{min}$, two significant figures like the time interval $3.0\,\text{min}$ and the uncertainty $1.0\,\text{K}$.

Variables to be controlled: the amount of water (otherwise the heat capacity and the surface area change), the initial temperature of the water (the cooling rate depends on the temperature difference to the room) and the surroundings, that is, the temperature of the room and the air flow, and whether there is a lid or not.

The curves are drawn in the same graph and compared by their initial slopes (the cooling rate for the same fall in temperature $T_\text{fall}$, for example during the first $20\,\text{K}$ fall), taking the uncertainty into account.
**Reasonableness:** The fall in temperature must be $20\,\text{K}$, which is 20 times the uncertainty $1.0\,\text{K}$, so the relative uncertainty is $\tfrac{1}{20} = 5\,\%$.

In reality cooling slows down (compare the earlier cooling exercise), and in the container that cools most slowly the fall is smaller, so $10\,\text{min}$ is a lower limit: the period should be planned longer and checked with a preliminary experiment.

## fy1-8-L1-10
**Given:** timing uncertainty $\Delta t = 0.2\,\text{s}$, largest allowed relative uncertainty $\varepsilon_\text{max} = 5\,\% = 0.05$; from the table (MAFY table, Äänen nopeuksia eri väliaineissa, air $20\,{}^\circ\text{C}$) the speed of sound $v = 343.4\,\text{m/s}$
**Find:** shortest measured distance $s$ in $\text{km}$
**Principle:** The relative uncertainty is $\Delta t : t$, and it must be at most $\varepsilon_\text{max}$. So the measured time must be at least $\Delta t : \varepsilon_\text{max}$. Sound travels at a constant speed, so the distance for this time is $s = vt$.
**Formula:** $$\begin{aligned} \varepsilon &= \dfrac{\Delta t}{t} \\ \varepsilon &\le \varepsilon_\text{max} \\ t &\ge \dfrac{\Delta t}{\varepsilon_\text{max}} \\ t_\text{min} &= \dfrac{\Delta t}{\varepsilon_\text{max}} \\ s &= v\,t_\text{min} \end{aligned}$$
**Conversions:** $1\,\text{km} = 1000\,\text{m}$, so $s$ is converted from metres to kilometres by dividing by $1000$.
**Substitution:** $t_\text{min} = \dfrac{0.2\,\text{s}}{0.05} = 4\,\text{s}$ and $s = 343.4\,\tfrac{\text{m}}{\text{s}} \cdot 4\,\text{s} = 1373.6\,\text{m} = 1.3736\,\text{km}$
**Answer:** $1.4\,\text{km}$ (more precisely $1.37\,\text{km}$), a design estimate given to practical precision and rounded up so that the $5\,\%$ limit is surely met.
**Reasonableness:** Check backwards: $0.2\,\text{s} : 4.0\,\text{s} = 0.05 = 5\,\%$. Sound travels about $1.4\,\text{km}$ in four seconds, so with hand timing the distance has to be long.

## fy1-8-L2-08
**Find:** what is wrong with the question, a new research question and a hypothesis
**Principle:** A research question can be answered by measuring. A hypothesis is a justified prediction that a measurement can show to be false.
**Model answer:** The word “good” does not say what is measured. A better question is, for example: “By how many percentage points does the charge of the phone battery rise in $30$ minutes with a fast charger, and by how many with an ordinary charger?” The independent variable is the charger and the dependent variable is the rise in charge. Hypothesis: “With a fast charger the charge rises more in $30$ minutes than with an ordinary charger, because a phone that supports fast charging draws more power from it.” The hypothesis turns out to be false if the charge rises as much or less with the fast charger. The phone, the charging cable, the use of the phone during charging and the initial charge are kept the same.

## fy1-8-L3-06
**Find:** a research question, a hypothesis and a result that would disprove the hypothesis
**Principle:** A research question connects the quantity that is changed with the quantity that is measured. A hypothesis leads to something measurable that can turn out to be false.
**Model answer:** Research question: “How does the flight distance $d$ of the rubber band depend on the stretch $x$, when the band, the launch height and the direction are kept the same?” Hypothesis: “The larger the stretch $x$, the farther the band flies, because rubber that is stretched more pulls harder, so the band leaves at a higher speed.” The hypothesis would turn out to be false if $d$ did not increase when $x$ increases, or if it decreased, and the difference was clearly larger than the measurement uncertainty. Another justified hypothesis is also fine if a measurement can disprove it.

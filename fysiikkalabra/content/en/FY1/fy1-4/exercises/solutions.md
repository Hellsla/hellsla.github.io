## fy1-4-L1-01
**Given:** two points on the line $(t_1;\ s_1) = (1.0\,\text{s};\ 2.3\,\text{m})$ and $(t_2;\ s_2) = (7.0\,\text{s};\ 10.1\,\text{m})$
**Find:** the slope $k$ of the line in $\text{m/s}$
**Principle:** On a straight line, $s$ increases by the same amount per unit of time everywhere, so the slope is the same whichever two points of the line it is calculated from.

The points are on the line and far apart, so the reading error has only a small effect on the result.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \end{aligned}$$
**Conversions:** None needed: the distances are in metres and the times in seconds, so the result comes directly in $\text{m/s}$.
**Substitution:** $k = \dfrac{10.1\,\text{m} - 2.3\,\text{m}}{7.0\,\text{s} - 1.0\,\text{s}} = \dfrac{7.8\,\text{m}}{6.0\,\text{s}} = 1.3\,\text{m/s}$
**Answer:** $1.3\,\text{m/s}$, two significant figures, because the differences $7.8\,\text{m}$ and $6.0\,\text{s}$ are known to two figures.
**Reasonableness:** The slope is positive, because the distance increases with time. Between the points the trolley travels about $8\,\text{m}$ in about 6 seconds, that is, about 1.3 metres per second, which is the speed of a leisurely walk.

## fy1-4-L1-02
**Given:** the line $h = 0.50\,\tfrac{\text{cm}}{\text{min}} \cdot t + 12\,\text{cm}$, that is, $k = 0.50\,\tfrac{\text{cm}}{\text{min}}$ and $b = 12\,\text{cm}$; time $t = 30\,\text{min}$
**Find:** the height $h$ of the water at $t = 30\,\text{min}$ in centimetres
**Principle:** The line fitted to the measurements is a linear model of the filling of the pool: the slope tells you the rise per minute and the constant term the height at the start. Substituting the time into the equation of the line gives the height.
**Formula:** $$\begin{aligned} h &= k t + b \end{aligned}$$
**Conversions:** None needed: the time is in minutes as in the unit of the slope, and the height comes out in centimetres.
**Substitution:** $h = 0.50\,\tfrac{\text{cm}}{\text{min}} \cdot 30\,\text{min} + 12\,\text{cm} = 15\,\text{cm} + 12\,\text{cm} = 27\,\text{cm}$
**Answer:** $27\,\text{cm}$, two significant figures, like the slope $0.50$ and the constant term $12\,\text{cm}$.
**Reasonableness:** In 30 minutes the surface rises about $0.5\,\tfrac{\text{cm}}{\text{min}} \cdot 30\,\text{min} = 15\,\text{cm}$ from the starting height of $12\,\text{cm}$, so the height is about $27\,\text{cm}$, which is greater than at the start, as it should be when the pool is filling.

## fy1-4-L1-03
**Given:** the line $h = 0.60\,\tfrac{\text{cm}}{\text{day}} \cdot t + 4.0\,\text{cm}$, that is, $k = 0.60\,\tfrac{\text{cm}}{\text{day}}$ and $b = 4.0\,\text{cm}$; height $h = 10\,\text{cm}$
**Find:** the time $t$ in days
**Principle:** The line gives the length as a function of time. Here the length is known and the time is asked for, so the equation of the line is solved for the time.
**Formula:** $$\begin{aligned} h &= k t + b \\ k t &= h - b \\ t &= \dfrac{h - b}{k} \end{aligned}$$
**Conversions:** None needed: the lengths are in centimetres and the slope gives centimetres per day.
**Substitution:** $t = \dfrac{10\,\text{cm} - 4.0\,\text{cm}}{0.60\,\tfrac{\text{cm}}{\text{day}}} = \dfrac{6.0\,\text{cm}}{0.60\,\tfrac{\text{cm}}{\text{day}}} = 10\,\text{days}$
**Answer:** $10\,\text{days}$, two significant figures, because $6.0\,\text{cm}$ and $0.60\,\tfrac{\text{cm}}{\text{day}}$ are known to two figures.
**Reasonableness:** The lawn grows six centimetres from the starting $4.0\,\text{cm}$, and that takes about $6 : 0.6 = 10$ days. Check: $0.60\,\tfrac{\text{cm}}{\text{day}} \cdot 10\,\text{days} + 4.0\,\text{cm} = 10\,\text{cm}$.

## fy1-4-L1-04
**Given:** points on the line $(t_1;\ y_1) = (0.0\,\text{h};\ 20.0\,\text{cm})$ and $(t_2;\ y_2) = (4.0\,\text{h};\ 14.0\,\text{cm})$, where $y$ is the length of the candle
**Find:** the slope $k$ of the line in $\text{cm/h}$
**Principle:** The candle gets shorter steadily, so the length is a linear function of time. The slope is the change in length divided by the change in time, and it is negative when the quantity decreases.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta y}{\Delta t} \\ &= \dfrac{y_2 - y_1}{t_2 - t_1} \end{aligned}$$
**Conversions:** None needed: the lengths are in centimetres and the times in hours.
**Substitution:** $k = \dfrac{14.0\,\text{cm} - 20.0\,\text{cm}}{4.0\,\text{h} - 0.0\,\text{h}} = \dfrac{-6.0\,\text{cm}}{4.0\,\text{h}} = -1.5\,\tfrac{\text{cm}}{\text{h}}$
**Answer:** $-1.5\,\text{cm/h}$, two significant figures, like the differences $-6.0\,\text{cm}$ and $4.0\,\text{h}$.
**Reasonableness:** The minus sign belongs in the result, because the length of the candle decreases. A candle $20\,\text{cm}$ long would burn out in about $20 : 1.5 \approx 13$ hours, which suits an ordinary candle.

## fy1-4-L1-05
**Given:** the stack has $N = 250$ sheets and a mass $m = 1.2\,\text{kg}$; the mass is represented by a line through the origin
**Find:** the mass of one sheet, that is, the slope $k$ in grams per sheet
**Principle:** The mass is directly proportional to the number of sheets, so the line passes through the origin and its equation is $m = kN$. The slope tells you the mass of one sheet.
**Formula:** $$\begin{aligned} m &= kN \\ k &= \dfrac{m}{N} \end{aligned}$$
**Conversions:** $1.2\,\text{kg} = 1200\,\text{g}$, because $1\,\text{kg} = 1000\,\text{g}$.
**Substitution:** $k = \dfrac{1200\,\text{g}}{250} = 4.8\,\text{g}$
**Answer:** $4.8\,\text{g}$, two significant figures, like the mass $1.2\,\text{kg}$ (the number of sheets is an exact count).
**Reasonableness:** The mass of an ordinary A4 sheet is about $5\,\text{g}$, so the result is reasonable. Check: $250 \cdot 4.8\,\text{g} = 1200\,\text{g} = 1.2\,\text{kg}$.

## fy1-4-L2-01
**Given:** points on the line $(t_1;\ s_1) = (2.0\,\text{min};\ 0.30\,\text{km})$ and $(t_2;\ s_2) = (10.0\,\text{min};\ 1.50\,\text{km})$
**Find:** the slope $k$ in $\text{m/s}$
**Principle:** The slope of the line in a distance–time graph is the change in distance divided by the change in time. It is the same for any two points on the line, and the units must be converted to SI units before the result is given.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \end{aligned}$$
**Conversions:** $\Delta s = 1.50\,\text{km} - 0.30\,\text{km} = 1.20\,\text{km} = 1200\,\text{m}$ and $$\begin{aligned} \Delta t &= 10.0\,\text{min} - 2.0\,\text{min} \\ &= 8.0\,\text{min} \\ &= 480\,\text{s} \end{aligned}$$.
**Substitution:** $k = \dfrac{1200\,\text{m}}{480\,\text{s}} = 2.5\,\text{m/s}$
**Answer:** $2.5\,\text{m/s}$, two significant figures, because the time interval $8.0\,\text{min}$ is given to two figures.
**Reasonableness:** The result is about $2.5\,\text{m/s} = 2.5 \cdot 3.6\,\text{km/h} = 9\,\text{km/h}$. Check with kilometres and minutes: $1.20\,\text{km} : 8.0\,\text{min} = 0.15\,\text{km/min} = 9\,\text{km/h}$, which is the speed of leisurely cycling.

## fy1-4-L2-02
**Given:** the measured points $(t;\ s)$: $(1.0\,\text{s};\ 1.3\,\text{m})$, $(2.0\,\text{s};\ 2.0\,\text{m})$, $(3.0\,\text{s};\ 3.1\,\text{m})$, $(4.0\,\text{s};\ 3.6\,\text{m})$, $(5.0\,\text{s};\ 4.6\,\text{m})$ and $(6.0\,\text{s};\ 5.2\,\text{m})$; the time asked about is $t = 8.0\,\text{s}$
**Find:** the distance $s$ travelled by the trolley at $8.0\,\text{s}$ in metres
**Principle:** The trolley moves steadily, so the distance increases linearly with time and a line $s = kt + b$ is fitted to the points. The points deviate randomly from the line, so the line is drawn through the middle of the set of points, with roughly equal numbers of points on both sides of it. The line does not have to hit the data points. The prediction assumes that the motion continues in the same way after the measured range too.
**Reading the graph:** The line drawn runs through the middle of the points: there are points on both sides of it, and it passes close to the points but not necessarily through any of them. Read two points from the line, far apart, $(1.0\,\text{s};\ 1.3\,\text{m})$ and $(6.0\,\text{s};\ 5.3\,\text{m})$, and extend the line to the time $8.0\,\text{s}$.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_2 - s_1}{t_2 - t_1} \\ s - s_1 &= k\,(t - t_1) \\ s &= s_1 + k\,(t - t_1) \end{aligned}$$
**Conversions:** None needed: the times are in seconds and the distances in metres.
**Substitution:** $k = \dfrac{5.3\,\text{m} - 1.3\,\text{m}}{6.0\,\text{s} - 1.0\,\text{s}} = 0.80\,\tfrac{\text{m}}{\text{s}}$, so $s = 1.3\,\text{m} + 0.80\,\tfrac{\text{m}}{\text{s}} \cdot (8.0\,\text{s} - 1.0\,\text{s}) = 6.9\,\text{m}$
**Answer:** $s \approx 6.9\,\text{m}$, two significant figures, because the values read from the line are known to two figures. A fit by eye varies, so an answer of $6.5\ldots7.3\,\text{m}$ is accepted, and it is within the tolerance of the task.
**Reasonableness:** The trolley travels about $0.8\,\text{m}$ every second, so from $6.0\,\text{s}$ ($5.3\,\text{m}$) it moves about $1.6\,\text{m}$ further in two seconds: $5.3\,\text{m} + 1.6\,\text{m} \approx 6.9\,\text{m}$. A prediction outside the measured range is more uncertain than a value read within the measured range.

## fy1-4-L2-03
**Given:** points on the line $(V_1;\ m_1) = (3.0\,\textsf{l};\ 3.9\,\text{kg})$ and $(V_2;\ m_2) = (9.0\,\textsf{l};\ 9.9\,\text{kg})$, where $m$ is the combined mass of the canister and the water
**Find:** the mass of the empty canister, that is, the constant term $b$ in kilograms
**Principle:** The combined mass is $m = kV + b$: the water adds mass by the amount of the slope per litre, and when $V = 0$ only the mass of the empty canister remains. This is the point where the line crosses the $m$-axis, the constant term $b$.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta m}{\Delta V} \\ &= \dfrac{m_2 - m_1}{V_2 - V_1} \\ m_1 &= kV_1 + b \\ b &= m_1 - kV_1 \end{aligned}$$
**Conversions:** None needed: the masses are in kilograms and the volumes in litres, so $k$ comes out in $\text{kg/l}$.
**Substitution:** $k = \dfrac{9.9\,\text{kg} - 3.9\,\text{kg}}{9.0\,\textsf{l} - 3.0\,\textsf{l}} = 1.0\,\tfrac{\text{kg}}{\textsf{l}}$ and $b = 3.9\,\text{kg} - 1.0\,\tfrac{\text{kg}}{\textsf{l}} \cdot 3.0\,\textsf{l} = 0.9\,\text{kg}$
**Answer:** $0.9\,\text{kg}$, one decimal place like the given masses $3.9\,\text{kg}$ and $9.9\,\text{kg}$.
**Reasonableness:** The slope $1.0\,\text{kg/l}$ is the density of water, so the result is plausible. An empty plastic canister has a mass of about $1\,\text{kg}$, so $0.9\,\text{kg}$ is reasonable.

## fy1-4-L2-04
**Given:** starting charge $b = 4.0\,\text{€}$ and price per kilometre $k = 2.5\,\tfrac{\text{€}}{\text{km}}$; distances $x_1 = 5.0\,\text{km}$ and $x_2 = 10\,\text{km}$
**Find:** the ratio of the prices $r = \dfrac{y(x_2)}{y(x_1)}$
**Principle:** The price is a linear function of distance, $y = kx + b$. Since the constant term $b$ is not zero, the price is not directly proportional to the distance: twice the distance does not cost twice the price.
**Formula:** $$\begin{aligned} y &= kx + b \\ r &= \dfrac{y_2}{y_1} \\ &= \dfrac{kx_2 + b}{kx_1 + b} \end{aligned}$$
**Conversions:** None needed: the distances are in kilometres and the prices in euros.
**Substitution:** $r = \dfrac{2.5\,\tfrac{\text{€}}{\text{km}} \cdot 10\,\text{km} + 4.0\,\text{€}}{2.5\,\tfrac{\text{€}}{\text{km}} \cdot 5.0\,\text{km} + 4.0\,\text{€}} = \dfrac{29.0\,\text{€}}{16.5\,\text{€}} = 1.76$
**Answer:** $1.8$ times, two significant figures, like the price per kilometre $2.5\,\tfrac{\text{€}}{\text{km}}$.
**Reasonableness:** The ratio is less than 2, because the starting charge $4.0\,\text{€}$ is paid even for a short trip. If the price were directly proportional to the distance ($b = 0$), the ratio would be exactly 2.

## fy1-4-L3-01
**Given:** the line $s = 0.85\,\tfrac{\text{m}}{\text{s}} \cdot t + 0.40\,\text{m}$, that is, $k = 0.85\,\tfrac{\text{m}}{\text{s}}$ and $b = 0.40\,\text{m}$; the trolley is at the start of the track when $s = 0$
**Find:** the stopwatch reading $t$ when $s = 0$
**Principle:** The constant term $b = 0.40\,\text{m}$ is the position at $t = 0$, that is, when the stopwatch was started: the trolley was already $0.40\,\text{m}$ from the start of the track.

So the trolley was at the start of the track before the watch was started, and extending the line backwards gives a negative stopwatch reading.
**Formula:** $$\begin{aligned} s &= kt + b \\ kt &= s - b \\ t &= \dfrac{s - b}{k} \end{aligned}$$
**Conversions:** None needed: the position is in metres and the slope gives metres per second.
**Substitution:** $t = \dfrac{0 - 0.40\,\text{m}}{0.85\,\tfrac{\text{m}}{\text{s}}} = -0.4706\,\text{s}$
**Answer:** $-0.47\,\text{s}$, two significant figures like the slope $0.85\,\tfrac{\text{m}}{\text{s}}$ and the constant term $0.40\,\text{m}$. The minus sign means that the trolley was at the start of the track $0.47\,\text{s}$ before the stopwatch was started.

The result assumes that the trolley was already moving at the same speed before the watch was started, because the line is extended outside the measured range ($t < 0$).
**Reasonableness:** Check: in 0.47 seconds at $0.85\,\text{m/s}$ the trolley travels about $0.85\,\tfrac{\text{m}}{\text{s}} \cdot 0.47\,\text{s} = 0.40\,\text{m}$, which equals the constant term. The result is the same as if the watch had been started $0.47\,\text{s}$ earlier and the constant term were zero.

## fy1-4-L3-02
**Given:** the temperature $T$ of the coffee: $90\,{}^\circ\text{C}$ ($0\,\text{min}$), $72\,{}^\circ\text{C}$ ($10\,\text{min}$), $60\,{}^\circ\text{C}$ ($20\,\text{min}$) and $51\,{}^\circ\text{C}$ ($30\,\text{min}$)
**Find:** the ratio of the absolute values of the slopes $\dfrac{|k_1|}{|k_3|}$ in the first and last ten-minute intervals, and a justification of why one line does not fit
**Principle:** If the data points followed a straight line, the slope would be the same in every time interval. Calculate the slope for the first and last intervals and compare them.
**Formula:** $$\begin{aligned} k_1 &= \dfrac{\Delta T_1}{\Delta t_1} \\ k_3 &= \dfrac{\Delta T_3}{\Delta t_3} \\ \text{ratio} &= \dfrac{|k_1|}{|k_3|} \end{aligned}$$
**Conversions:** None needed: a temperature difference is the same in degrees Celsius and in kelvins, and the time is in minutes.
**Substitution:** $k_1 = \dfrac{72\,{}^\circ\text{C} - 90\,{}^\circ\text{C}}{10\,\text{min}} = -1.8\,\tfrac{{}^\circ\text{C}}{\text{min}}$ and $k_3 = \dfrac{51\,{}^\circ\text{C} - 60\,{}^\circ\text{C}}{10\,\text{min}} = -0.90\,\tfrac{{}^\circ\text{C}}{\text{min}}$, so $\dfrac{|k_1|}{|k_3|} = \dfrac{1.8}{0.90} = 2.0$
**Answer:** about $2$ times ($2.0$ on the calculator). The temperature difference of the last interval, $51\,{}^\circ\text{C} - 60\,{}^\circ\text{C} = -9\,{}^\circ\text{C}$, has only one significant figure. One line does not fit, because the slope is not constant: the coffee first cools twice as fast as at the end, and the interval 10–$20\,\text{min}$ gives a third value, $-1.2\,\tfrac{{}^\circ\text{C}}{\text{min}}$.

The points do not lie on a straight line.
**Reasonableness:** The slopes are negative, because the coffee cools. The cooling slows down because the coffee approaches room temperature and the temperature difference to the surroundings gets smaller, which fits what you know about a hot drink cooling.

## fy1-4-L3-03
**Given:** line $y = 2.0\,x$; the reading error of a $y$ value is at most $\Delta y_\text{read} = 0.1$, so the error of the difference $\Delta y$ of two readings is, in the worst case, $2\,\Delta y_\text{read} = 2 \cdot 0.1 = 0.2$; close together $\Delta x_1 = 4.5 - 4.0 = 0.5$, far apart $\Delta x_2 = 9.0 - 1.0 = 8.0$
**Find:** how many times greater the relative uncertainty of the slope is when it is calculated from the close points
**Principle:** The slope is $k = \Delta y : \Delta x$. When the $x$ values are known accurately, the relative uncertainty of the slope is equal to the relative uncertainty of the difference $\Delta y$.

On a straight line $\Delta y = k\,\Delta x$, so the difference grows with the distance $\Delta x$ between the points, but the reading error stays the same. Here $\Delta y$ and $\Delta x$ are differences between two points, whereas $\Delta k$ and $\Delta y_\text{read}$ are uncertainties.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta y}{\Delta x} \\ \Delta y &= k\,\Delta x \\ \dfrac{\Delta k}{k} &= \dfrac{2\,\Delta y_\text{read}}{\Delta y} \\ &= \dfrac{2\,\Delta y_\text{read}}{k\,\Delta x} \\ \dfrac{(\Delta k : k)_\text{near}}{(\Delta k : k)_\text{far}} &= \dfrac{\Delta x_2}{\Delta x_1} \end{aligned}$$
**Conversions:** None needed: the ratio has no unit.
**Substitution:** Near: $\Delta y = 2.0 \cdot 0.5 = 1.0$ and $\dfrac{\Delta k}{k} = \dfrac{0.2}{1.0} = 0.20$. Far: $\Delta y = 2.0 \cdot 8.0 = 16$ and $\dfrac{\Delta k}{k} = \dfrac{0.2}{16} = 0.0125$. The ratio is $\dfrac{0.20}{0.0125} = \dfrac{8.0}{0.5} = 16$.
**Answer:** $16$ times. The reading error cancels out of the ratio, so the number is determined only by the ratio of the $\Delta x$ values, $8.0 : 0.5 = 16$, which is exact; two significant figures are enough. Points far apart are the better choice, because the difference $\Delta y$ is large compared with the reading error.
**Reasonableness:** An uncertainty of $20\,\%$ for the close points is too large, while about $1.3\,\%$ for the far points is good. The ratio 16 is the same as the ratio of the $\Delta x$ values, $8.0 : 0.5$, as it must be according to the formula.

## fy1-4-L1-06
**Find:** how a line is fitted to scattered data points.
**Principle:** Data points do not usually lie exactly on one line because of measurement uncertainty.

Every point tells you about the position of the line, but every point also has random error, so the line is chosen to be close to all the points, with roughly as many points above it as below it. A fitted line is a model, not a combination of the points.
**Model answer:** The line passes through the middle of the set of points, with points left on both sides of it. It does not have to pass through any single data point.

The line is not tied to two end points and the points are not joined into a broken line, because then the scatter would be read as a property of the phenomenon. A point may be ignored only if a gross error has been identified in it and the reason is recorded.

## fy1-4-L1-07
**Find:** what the slope $7.9$ of the line in the mass–volume graph of objects made of the same metal tells you.
**Principle:** The slope is $k = \Delta y : \Delta x$, so its unit is the unit of $y$ divided by the unit of $x$. Here $y$ is the mass in grams and $x$ the volume in cubic centimetres, so the unit is $\text{g/cm}^3$.

The line passes through the origin, so the constant term is $b = 0$ and the mass is directly proportional to the volume.
**Model answer:** The slope is $7.9\,\text{g/cm}^3$. For every cubic centimetre added, the mass increases by $7.9$ grams, so the slope is the density of this metal.

The slope is the density only because all the objects are made of the same material; one line would not be fitted to objects made of different materials.

It is not the mass at zero volume (that would be the constant term), nor is it a number without a unit or the inverse $\text{cm}^3/\text{g}$.

## fy1-4-L1-08
**Given:** a point on the line $(m_1;\ l_1) = (3.0\,\text{kg};\ 7.0\,\text{cm})$ and the slope $k = 1.5\,\tfrac{\text{cm}}{\text{kg}}$
**Find:** the length of the spring without a load, that is, the constant term $b$ in centimetres
**Principle:** The length of the spring is a linear function of the load, $l = km + b$. Without a load $m = 0$, so the length of the spring is where the line crosses the vertical axis, that is, the constant term $b$.

It is calculated from one point of the line and the slope.
**Formula:** $$\begin{aligned} l &= km + b \\ l_1 &= km_1 + b \\ b &= l_1 - km_1 \end{aligned}$$
**Conversions:** None needed: the lengths are in centimetres and the masses in kilograms, as in the unit of the slope.
**Substitution:** $b = 7.0\,\text{cm} - 1.5\,\tfrac{\text{cm}}{\text{kg}} \cdot 3.0\,\text{kg} = 7.0\,\text{cm} - 4.5\,\text{cm} = 2.5\,\text{cm}$
**Answer:** $2.5\,\text{cm}$, two significant figures, like the given values $7.0\,\text{cm}$ and $1.5\,\tfrac{\text{cm}}{\text{kg}}$.
**Reasonableness:** The load $3.0\,\text{kg}$ stretches the spring by about $4.5\,\text{cm}$, so the spring without a load is this much shorter than $7.0\,\text{cm}$. The result is positive and smaller than the loaded length, as it should be.

## fy1-4-L2-05
**Given:** the data points of the table $(m;\ x)$: $(50.0\,\text{g};\ 4.1\,\text{mm})$, $(100.0\,\text{g};\ 8.3\,\text{mm})$, $(150.0\,\text{g};\ 11.8\,\text{mm})$, $(200.0\,\text{g};\ 16.5\,\text{mm})$, $(250.0\,\text{g};\ 20.2\,\text{mm})$ and $(300.0\,\text{g};\ 23.9\,\text{mm})$
**Find:** the slope $k$ of the fitted line in $\text{mm/g}$
**Principle:** The extension of a spring increases steadily with the load as long as the spring is not stretched too far, so a linear model $x = km + b$ fits the points. The slope tells you the increase in extension per additional gram.

The line is drawn through the middle of the set of points, and the slope is calculated from points on the line, not from data points.
**Reading the graph:** The points lie on a rising line with points on both sides of it. The fitted line passes approximately through the points $(0\,\text{g};\ 0.2\,\text{mm})$ and $(300\,\text{g};\ 24.1\,\text{mm})$. They are read from the line and chosen far apart.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta x}{\Delta m} \\ &= \dfrac{x_2 - x_1}{m_2 - m_1} \end{aligned}$$
**Conversions:** None needed: the extension is in millimetres and the mass in grams, as in the requested unit.
**Substitution:** $k = \dfrac{24.1\,\text{mm} - 0.2\,\text{mm}}{300\,\text{g} - 0\,\text{g}} = \dfrac{23.9\,\text{mm}}{300\,\text{g}} = 0.0797\,\tfrac{\text{mm}}{\text{g}}$
**Answer:** $0.080\,\text{mm/g}$, two significant figures, because the line is fitted by eye and the slope is therefore obtained only to two figures. Fitting by eye varies, so about $0.076\text{–}0.084\,\text{mm/g}$ is a good answer.
**Reasonableness:** A load of $100\,\text{g}$ stretches the spring by about $0.080\,\tfrac{\text{mm}}{\text{g}} \cdot 100\,\text{g} = 8\,\text{mm}$, which matches the second row of the table. The line passes almost through the origin, as it should, because an unloaded spring does not stretch.

## fy1-4-L2-06
**Given:** the data points of the table $(t;\ x)$: $(0.0\,\text{s};\ 0.82\,\text{m})$, $(1.0\,\text{s};\ 1.31\,\text{m})$, $(2.0\,\text{s};\ 1.68\,\text{m})$, $(3.0\,\text{s};\ 2.22\,\text{m})$, $(4.0\,\text{s};\ 2.57\,\text{m})$ and $(5.0\,\text{s};\ 3.09\,\text{m})$
**Find:** the constant term $b$ of the fitted line in metres, and an explanation of why the line does not pass through the origin
**Principle:** The trolley moves steadily, so the position is a linear function of time, $x = vt + b$. The constant term is the position at the moment $t = 0$, that is, where the line crosses the position axis.

It is read from the fitted line and not from a data point, because the points have scatter.
**Reading the graph:** The points lie on a rising line that starts on the vertical axis clearly above zero. The fitted line passes approximately through the points $(0.0\,\text{s};\ 0.83\,\text{m})$ and $(5.0\,\text{s};\ 3.07\,\text{m})$, so the intercept is $0.83\,\text{m}$.

The points $(0.0\,\text{s};\ 0.83\,\text{m})$ and $(5.0\,\text{s};\ 3.07\,\text{m})$ also give the slope, that is, the speed of the trolley.
**Formula:** $$\begin{aligned} v &= \dfrac{\Delta x}{\Delta t} \\ &= \dfrac{x_2 - x_1}{t_2 - t_1} \\ x_1 &= vt_1 + b \\ b &= x_1 - vt_1 \end{aligned}$$
**Conversions:** None needed: the times are in seconds and the positions in metres.
**Substitution:** $v = \dfrac{3.07\,\text{m} - 0.83\,\text{m}}{5.0\,\text{s} - 0.0\,\text{s}} = 0.448\,\tfrac{\text{m}}{\text{s}}$ and $b = 0.83\,\text{m} - 0.448\,\tfrac{\text{m}}{\text{s}} \cdot 0.0\,\text{s} = 0.83\,\text{m}$
**Answer:** $0.83\,\text{m}$, two decimal places, like the positions. Fitting by eye varies, so about $0.75\text{–}0.91\,\text{m}$ is a good answer. The line does not pass through the origin, because when the clock was started the trolley was already $0.83\,\text{m}$ from the mark on the track from which the position is measured.

The constant term is therefore the position of the trolley when the clock was started, and a line through the origin would not fit this measurement.
**Reasonableness:** A speed of $0.45\,\text{m/s}$ takes the trolley about $2.2\,\text{m}$ further in five seconds: $0.83\,\text{m} + 2.2\,\text{m} \approx 3.0\,\text{m}$, which matches the last measurement. The constant term is positive, because the trolley was already ahead of the mark.

## fy1-4-L2-07
**Given:** the volumes of the table $V = 10.0\text{–}50.0\,\text{cm}^3$ and the masses $m_\text{A}$: $27.4$, $53.8$, $82.1$, $108.9$ and $135.2\,\text{g}$ and $m_\text{B}$: $78.6$, $156.8$, $237.1$, $313.5$ and $392.0\,\text{g}$
**Find:** the ratio $\dfrac{k_\text{B}}{k_\text{A}}$, the meaning of the slope in this graph and which material is denser
**Principle:** Each metal is uniform and the objects are made of the same material, so the mass is a linear function of the volume, $m = kV$. The slope $k = \Delta m : \Delta V$ is the mass per unit of volume, that is, in this graph the density of the material.

A separate line is fitted for each material in the same coordinate system, and the steeper line belongs to the denser material.
**Reading the graph:** Both sets of points rise along lines close to the origin, but the points of B are much higher than those of A at every volume. The fitted lines pass approximately through the points $(0\,\text{cm}^3;\ 0.3\,\text{g})$ and $(50\,\text{cm}^3;\ 135.6\,\text{g})$ (A) and $(0\,\text{cm}^3;\ 0.5\,\text{g})$ and $(50\,\text{cm}^3;\ 392.3\,\text{g})$ (B).
**Formula:** $$\begin{aligned} k_\text{A} &= \dfrac{\Delta m_\text{A}}{\Delta V} \\ k_\text{B} &= \dfrac{\Delta m_\text{B}}{\Delta V} \\ \text{ratio} &= \dfrac{k_\text{B}}{k_\text{A}} \end{aligned}$$
**Conversions:** None needed: the ratio has no unit, and the slope of each line comes out in $\text{g/cm}^3$.
**Substitution:** $k_\text{A} = \dfrac{135.6\,\text{g} - 0.3\,\text{g}}{50\,\text{cm}^3} = 2.71\,\tfrac{\text{g}}{\text{cm}^3}$ and $k_\text{B} = \dfrac{392.3\,\text{g} - 0.5\,\text{g}}{50\,\text{cm}^3} = 7.84\,\tfrac{\text{g}}{\text{cm}^3}$, so $\dfrac{k_\text{B}}{k_\text{A}} = \dfrac{7.84}{2.71} = 2.89$
**Answer:** $2.9$ times, two significant figures, because the lines are fitted by eye and the slopes $2.7\,\text{g/cm}^3$ and $7.8\,\text{g/cm}^3$ are reliable only to two figures, although the masses are given to three.

Here the slope means the density of the material (mass per cubic centimetre), and B is denser, because its slope is greater.
**Reasonableness:** The slopes $2.7\,\text{g/cm}^3$ and $7.8\,\text{g/cm}^3$ are close to the densities of aluminium and iron, so the materials could be aluminium and iron. At the same volume of $50\,\text{cm}^3$, B has roughly three times the mass of A, which matches the ratio.

## fy1-4-L3-04
**Given:** the data points of the table $(m;\ x)$ over the range $100\text{–}700\,\text{g}$; extensions $8.1$, $16.3$, $24.2$, $32.5$, $40.1$, $51.8$ and $68.9\,\text{mm}$
**Find:** the interval of loads over which the linear model holds, the slope $k$ of its line in $\text{mm/g}$, and a justification of why the model does not hold over the whole range
**Principle:** The linear model fits the range of loads over which the points lie on a line. Fit a line to the points that are on the line, and check where the other points no longer fit.

Among the measured points, over the range $100\text{–}500\,\text{g}$ the extension increases steadily, but with greater loads the spring stretches more than the line predicts.
**Reading the graph:** The first five points lie on a line with points on both sides of it. The fitted line passes approximately through the points $(0\,\text{g};\ 0.2\,\text{mm})$ and $(500\,\text{g};\ 40.3\,\text{mm})$.

The points $600\,\text{g}$ and $700\,\text{g}$ are above the line, and the difference grows: the line would give $48.3\,\text{mm}$ and $56.3\,\text{mm}$, but the measured values are $51.8\,\text{mm}$ and $68.9\,\text{mm}$. The deviations are $3.5\,\text{mm}$ and $12.6\,\text{mm}$, while inside the range the deviation is at most $0.3\,\text{mm}$.
**Formula:** $$\begin{aligned} k &= \dfrac{\Delta x}{\Delta m} \\ &= \dfrac{x_2 - x_1}{m_2 - m_1} \end{aligned}$$
**Conversions:** None needed: the extension is in millimetres and the mass in grams.
**Substitution:** $k = \dfrac{40.3\,\text{mm} - 0.2\,\text{mm}}{500\,\text{g} - 0\,\text{g}} = \dfrac{40.1\,\text{mm}}{500\,\text{g}} = 0.0802\,\tfrac{\text{mm}}{\text{g}}$
**Answer:** $0.080\,\text{mm/g}$, two significant figures, because the line is fitted by eye.

Among the measured points, the linear model holds over the range $100\text{–}500\,\text{g}$, and by extrapolation it can be assumed to hold also for smaller loads all the way to an unloaded spring, because the line passes approximately through the origin and an unloaded spring does not stretch.

The loads $600\,\text{g}$ and $700\,\text{g}$ deviate from the line clearly more than the scatter of the measurements explains: the linear range of the spring is exceeded, so the extension is no longer directly proportional to the load. If the load is increased further, the spring may stretch permanently.

The line must not be extended to this range of loads.
**Reasonableness:** The slope of the first part, $0.080\,\text{mm/g}$, corresponds to a spring under a small load (compare $8\,\text{mm}$ with a load of $100\,\text{g}$). If a line were fitted to all seven points, the slope would increase and the range $100\text{–}500\,\text{g}$ would be described worse.

## fy1-4-L3-05
**Given:** the data points of the table $(t;\ s)$: $(1.0\,\text{s};\ 0.75\,\text{m})$, $(2.0\,\text{s};\ 1.40\,\text{m})$, $(3.0\,\text{s};\ 1.80\,\text{m})$, $(4.0\,\text{s};\ 2.30\,\text{m})$, $(5.0\,\text{s};\ 2.60\,\text{m})$ and $(6.0\,\text{s};\ 3.50\,\text{m})$; the steeper line passes through the points $(1.0\,\text{s};\ 0.55\,\text{m})$ and $(6.0\,\text{s};\ 3.45\,\text{m})$, the gentler line through the points $(1.0\,\text{s};\ 0.95\,\text{m})$ and $(6.0\,\text{s};\ 3.05\,\text{m})$
**Find:** the uncertainty of the slope as a percentage of the slope, and a comparison with the slope read from your own fitted line
**Principle:** The steeper and the gentler line pass through the band of points so that measurement points are left on both sides. The steeper line is drawn from the lower edge of the band at the start of the series to the upper edge at the end, and the gentler line from the upper edge at the start to the lower edge at the end. They need not pass through any data point. They bound an estimated range for the slope.

The value of the slope is the middle of the range and the uncertainty is half the width of the range, because the range extends by the uncertainty to both sides of the middle.

The estimate is simple and does not guarantee that the true value is within the range.
**Reading the graph:** The plotted points rise roughly along a line. Between the times $1.0\,\text{s}$ and $6.0\,\text{s}$ the steeper line rises $3.45\,\text{m} - 0.55\,\text{m} = 2.90\,\text{m}$ and the gentler line over the same interval $3.05\,\text{m} - 0.95\,\text{m} = 2.10\,\text{m}$. The slope read from a line fitted by eye through the middle of the set of points is about $0.5\,\tfrac{\text{m}}{\text{s}}$.

The figure shows the measurement points and three lines that you can compare your own drawing with.

<svg data-fig="fy1-4/three-lines"></svg>

**Formula:** $$\begin{aligned} k_\text{max} &= \dfrac{\Delta s_\text{max}}{\Delta t} \\ k_\text{min} &= \dfrac{\Delta s_\text{min}}{\Delta t} \\ k &= \dfrac{k_\text{max} + k_\text{min}}{2} \\ \Delta k &= \dfrac{k_\text{max} - k_\text{min}}{2} \\ \varepsilon_k &= \dfrac{\Delta k}{k} \cdot 100\,\% \end{aligned}$$
**Conversions:** None needed: the slopes come out in $\text{m/s}$, and the percentage is a ratio without a unit multiplied by $100$.
**Substitution:** $k_\text{max} = \dfrac{2.90\,\text{m}}{5.0\,\text{s}} = 0.58\,\tfrac{\text{m}}{\text{s}}$ and $k_\text{min} = \dfrac{2.10\,\text{m}}{5.0\,\text{s}} = 0.42\,\tfrac{\text{m}}{\text{s}}$. The mean is $k = \dfrac{0.58 + 0.42}{2}\,\tfrac{\text{m}}{\text{s}} = 0.50\,\tfrac{\text{m}}{\text{s}}$ and $\Delta k = \dfrac{0.58 - 0.42}{2}\,\tfrac{\text{m}}{\text{s}} = 0.080\,\tfrac{\text{m}}{\text{s}}$, so $\dfrac{\Delta k}{k} \cdot 100\,\% = \dfrac{0.080}{0.50} \cdot 100\,\% = 16\,\%$
**Answer:** The uncertainty is $16\,\%$ of the slope, two significant figures, like the coordinates of the points (for example $0.75\,\text{m}$). The slope is therefore about $(0.50 \pm 0.08)\,\tfrac{\text{m}}{\text{s}}$. The slope read from your own fitted line, about $0.5\,\tfrac{\text{m}}{\text{s}}$, is in the middle of this range.

The estimate tells you how much the slope can vary because of the scatter of the points, but it does not guarantee that the true speed is within this range: the range is an estimated bound and not a certain limit.
**Reasonableness:** The range $(0.50 \pm 0.08)\,\tfrac{\text{m}}{\text{s}}$ is $0.42\text{–}0.58\,\tfrac{\text{m}}{\text{s}}$, that is, exactly the slopes of the gentler and the steeper line. The slope of the best line fitted to all six points, about $0.51\,\tfrac{\text{m}}{\text{s}}$, is inside the range. The scatter of the points is about $\pm 0.2\,\text{m}$, which is about $7\,\%$ of the whole rise of $2.75\,\text{m}$, and the full width of the band, about $0.4\,\text{m}$, is about $15\,\%$ of the rise. The slope uncertainty of lines drawn in this way is of the same order, so about $16\,\%$ is reasonable.

## fy1-4-L2-08
**Find:** on which line the calculation of the slope has an error.
**Principle:** The slope is $k = \dfrac{\Delta y}{\Delta x}$, and it is calculated from two chosen points of the fitted line. The change in both the numerator and the denominator is the final value minus the initial value of the same pair of points.

The unit of the slope is the unit of $y$ divided by the unit of $x$, here $\tfrac{\textsf{l}}{\text{min}}$.
**Model answer:** The error is on line 3. The change in time is $$\begin{aligned} \Delta t &= 10.0\,\text{min} - 2.0\,\text{min} \\ &= 8.0\,\text{min} \end{aligned}$$, not $12.0\,\text{min}$.

The number $12.0$ arises when the times are added or when the number of the change in volume is copied into the denominator. Lines 1 and 2 are correct: the points are read from the fitted line far apart, and $\Delta V = 17.0\,\textsf{l} - 5.0\,\textsf{l} = 12.0\,\textsf{l}$.

The formula and the division on line 4 are correct, but it uses the wrong number from line 3. The correct slope is $k = \dfrac{12.0\,\textsf{l}}{8.0\,\text{min}} = 1.5\,\tfrac{\textsf{l}}{\text{min}}$. Check: $1.5\,\tfrac{\textsf{l}}{\text{min}} \cdot 8.0\,\text{min} = 12.0\,\textsf{l}$, which matches the change in volume, whereas $1.0\,\tfrac{\textsf{l}}{\text{min}} \cdot 8.0\,\text{min} = 8.0\,\textsf{l}$ does not.

## fy1-4-L1-09
**Given:** volume $V = 45\,\text{cm}^3$; from the table (MAFY table, densities of solids, aluminium) $\rho = 2.70\cdot10^{3}\,\text{kg/m}^3$
**Asked:** the mass $m$ of the object in $\text{g}$
**Principle:** The line of a mass–volume graph passes through the origin, so $m = kV$, and the slope $k$ is the density $\rho$ of the material. The density of aluminium is read from the table and used as the slope.
**Formula:** $$\begin{aligned} m &= kV \\ &= \rho V \end{aligned}$$
**Conversions:** $$\begin{aligned} &2.70\cdot10^{3}\,\text{kg/m}^3 \\ &= 2.70\,\text{g/cm}^3 \end{aligned}$$, because $1\,\text{kg} = 10^{3}\,\text{g}$ and $1\,\text{m}^3 = 10^{6}\,\text{cm}^3$. This way the volume can be used in cubic centimetres and the mass comes out in grams.
**Substitution:** $m = 2.70\,\dfrac{\text{g}}{\text{cm}^3} \cdot 45\,\text{cm}^3 = 121.5\,\text{g}$
**Answer:** $m \approx 1.2\cdot10^{2}\,\text{g}$ (calculated value $121.5\,\text{g}$), two significant figures as in the volume $45\,\text{cm}^3$. The density is from the MAFY table (densities of solids); an answer within about $\pm 4\,\%$ is accepted.
**Reasonableness:** Aluminium is about three times as dense as water, and $45\,\text{cm}^3$ of water would have a mass of about $45\,\text{g}$. The result $121.5\,\text{g}$ is about $2.7$ times that.

## fy1-4-L2-09
**Given:** the air temperature $T$ every two hours for one day. Your own data depends on the station and the day, so here is the method with the example table of the task.

The measured points of the interval $6\text{–}12\,\text{h}$ of part b) are $(6\,\text{h};\ 7.2\,{}^\circ\text{C})$, $(8\,\text{h};\ 10.4\,{}^\circ\text{C})$, $(10\,\text{h};\ 13.5\,{}^\circ\text{C})$ and $(12\,\text{h};\ 16.3\,{}^\circ\text{C})$.

**Find:** a) the graph $T(t)$; b) the mean rate of change $k = \dfrac{\Delta T}{\Delta t}$; c) a linear model and its comparison with the measurements; d) the range in which the model is valid

**Principle:** The mean rate of change is the change in temperature divided by the time it takes, that is, the slope of the straight line fitted to the points of the interval. A linear model describes the measurements only in the range where the points lie roughly on a line.

**Model answer a):** Axis names and units: $t\,(\text{h})$ and $T\,({}^\circ\text{C})$. The points are marked separately and they are not joined with a line or a curve, because every measurement has an uncertainty.

**Reading the graph:** Time $t$ in hours goes on the horizontal axis and temperature $T$ in degrees Celsius on the vertical axis. The points rise from the early morning to the afternoon and fall after that, so the graph is an arc, not a line.

The temperature is lowest at $4$ o'clock and highest at $16$ o'clock. From $6$ to $12$ o'clock the points lie roughly on a line: the two-hour changes are $3.2$, $3.1$ and $2.8\,{}^\circ\text{C}$. Fit a straight line by eye to these four points; it does not have to hit the data points. Read two points far apart from the line, $(6\,\text{h};\ 7.3\,{}^\circ\text{C})$ and $(12\,\text{h};\ 16.4\,{}^\circ\text{C})$.

**Formula:** $$\begin{aligned} k &= \dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T_2 - T_1}{t_2 - t_1} \\ T - T_1 &= k\,(t - t_1) \\ T(t) &= T_1 + k\,(t - t_1) \end{aligned}$$

**Conversions:** None: the times are in hours and the temperatures in degrees Celsius. A change in temperature is the same in degrees Celsius and in kelvins, so $1\,{}^\circ\text{C/h} = 1\,\text{K/h}$.

**Substitution:** Part b):

$$\begin{aligned}
k &= \dfrac{T_2 - T_1}{t_2 - t_1} \\
&= \dfrac{16.4\,{}^\circ\text{C} - 7.3\,{}^\circ\text{C}}{12\,\text{h} - 6\,\text{h}} \\
&\approx 1.52\,{}^\circ\text{C/h}
\end{aligned}$$

**Model answer c):** The model is $T(t) = T_1 + k(t - t_1)$, where $T_1 = 7.3\,{}^\circ\text{C}$ is the temperature read from the line, $k = 1.52\,{}^\circ\text{C/h}$ and $t_1 = 6\,\text{h}$. It gives $10.3\,{}^\circ\text{C}$ at $8$ o'clock (measured $10.4\,{}^\circ\text{C}$) and $13.4\,{}^\circ\text{C}$ at $10$ o'clock (measured $13.5\,{}^\circ\text{C}$). The line does not hit the data points exactly, and inside the interval the difference is at most $0.1\,{}^\circ\text{C}$, so the model describes the measurements well.

Outside the interval the model fails. At $16$ o'clock it gives $22.5\,{}^\circ\text{C}$, although the measured temperature is $18.1\,{}^\circ\text{C}$, and at $0$ o'clock it would give $-1.8\,{}^\circ\text{C}$, although the measured one is $8.1\,{}^\circ\text{C}$. The model is good only in the range of the measurements it was made from.

**Model answer d):** The morning rise happens because the Sun heats the ground and the air more and more effectively. In the afternoon the heating weakens and at night the air cools, so the temperature cannot rise evenly all day.

The next day's temperature also depends on the cloud cover, the wind and the kind of air mass that arrives. One morning's straight line contains none of this, so it cannot forecast another day.

That needs a weather forecast based on models of the physics of the atmosphere and on a large body of observations.

**Answer:** The mean rate of change of the temperature between $6$ and $12$ o'clock is $1.5\,{}^\circ\text{C/h}$ (value given by the points read from the line, $1.517\,{}^\circ\text{C/h}$), two significant figures, because the change $9.1\,{}^\circ\text{C}$ has two and the interval $6\,\text{h}$ is exact. With your own data the rate and the interval are different, but the method is the same.

**Reasonableness:** In six hours the temperature rises by $6\,\text{h} \cdot 1.52\,{}^\circ\text{C/h} \approx 9.1\,{}^\circ\text{C}$, which matches the difference in the table. A daily range of about $10\,{}^\circ\text{C}$ inland on a spring day is common, so a rise of about $1$–$2\,{}^\circ\text{C}$ per hour is plausible.

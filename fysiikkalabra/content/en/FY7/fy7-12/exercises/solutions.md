## fy7-12-L1-01
**Given:** refractive index of water $n_1 = 1.33$, refractive index of air $n_2 = 1.00$
**Find:** the critical angle $\alpha_\text{r}$ at the boundary between water and air, in degrees
**Principle:** The light of the lamp goes from water into air, that is from a substance with a larger refractive index into one with a smaller refractive index, so a critical angle exists. At the critical angle the angle of refraction is $90^\circ$, so the sine of the critical angle follows from the law of refraction $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$.
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \alpha_\text{r} &= \sin^{-1}\frac{n_2}{n_1} \end{aligned}$$
**Conversions:** Not needed: the refractive indices are numbers without units, and the angle comes out in degrees.
**Substitution:** $\alpha_\text{r} = \sin^{-1}\dfrac{1.00}{1.33} = \sin^{-1} 0.7519 = 48.75^\circ$
**Answer:** $48.8^\circ$, three significant figures like the refractive indices $1.33$ and $1.00$.
**Reasonableness:** The critical angle must lie between $0^\circ$ and $90^\circ$. The refractive index of water is smaller than that of glass ($1.50$, critical angle $41.8^\circ$), so the critical angle of water must be larger than that of glass, as in the result. Check: $1.33 \cdot \sin 48.75^\circ = 1.00$.

## fy7-12-L1-02
**Given:** refractive index of diamond $n_1 = 2.42$, refractive index of air $n_2 = 1.00$
**Find:** the critical angle $\alpha_\text{r}$ at the boundary between diamond and air, in degrees
**Principle:** The light goes from diamond into air, that is from a substance with a larger refractive index into one with a smaller refractive index, so a critical angle exists. At the critical angle the angle of refraction is $90^\circ$, and the law of refraction $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$ gives the sine of the critical angle.
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \alpha_\text{r} &= \sin^{-1}\frac{n_2}{n_1} \end{aligned}$$
**Conversions:** Not needed: the refractive indices are numbers without units.
**Substitution:** $\alpha_\text{r} = \sin^{-1}\dfrac{1.00}{2.42} = \sin^{-1} 0.4132 = 24.41^\circ$
**Answer:** $24.4^\circ$, three significant figures like the refractive indices.
**Reasonableness:** The refractive index of diamond is large, so the critical angle must be much smaller than that of water, $48.8^\circ$, or of glass, $41.8^\circ$, as in the result. The small critical angle explains why light is easily totally internally reflected inside a diamond and why a diamond sparkles. Check: $2.42 \cdot \sin 24.41^\circ = 1.00$.

## fy7-12-L1-03
**Given:** refractive index of glass $n_1 = 1.52$, refractive index of water $n_2 = 1.33$
**Find:** the critical angle $\alpha_\text{r}$ at the boundary between glass and water, in degrees, when light goes from the glass into the water
**Principle:** The refractive index of glass is larger than that of water, so light going from glass into water has a critical angle. At the critical angle the angle of refraction is $90^\circ$, and the law of refraction $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$ gives the sine of the critical angle.
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \alpha_\text{r} &= \sin^{-1}\frac{n_2}{n_1} \end{aligned}$$
**Conversions:** Not needed: the refractive indices are numbers without units.
**Substitution:** $\alpha_\text{r} = \sin^{-1}\dfrac{1.33}{1.52} = \sin^{-1} 0.8750 = 61.04^\circ$
**Answer:** $61.0^\circ$, three significant figures like the refractive indices.
**Reasonableness:** The refractive indices of glass and water are closer to each other than those of glass and air, so the critical angle must be larger than the critical angle between glass and air, about $41^\circ$, as in the result. Check: $1.52 \cdot \sin 61.04^\circ = 1.33$.

## fy7-12-L1-04
**Given:** refractive index of the glass $n = 1.47$, speed of light in a vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the speed of light $v$ in the glass of the fibre, in kilometres per second
**Principle:** The refractive index tells how many times larger the speed of light in a vacuum is than the speed of light in the substance. Therefore light travels in glass at the speed $c : n$.
**Formula:** $n = \dfrac{c}{v}$, so $v = \dfrac{c}{n}$
**Conversions:** At the end $1\,\text{km} = 1000\,\text{m}$, so $1\,\tfrac{\text{m}}{\text{s}} = \tfrac{1}{1000}\,\tfrac{\text{km}}{\text{s}}$.
**Substitution:** $v = \dfrac{3.00 \cdot 10^8\,\text{m/s}}{1.47} = 2.041 \cdot 10^8\,\text{m/s} = 2.041 \cdot 10^5\,\text{km/s}$
**Answer:** $2.04 \cdot 10^5\,\text{km/s}$, three significant figures like the refractive index $1.47$.
**Reasonableness:** The speed is about two thirds of the speed of light in a vacuum, $300\,000\,\text{km/s}$, as it should be for glass. It is smaller than $c$ because the refractive index is larger than one.

## fy7-12-L1-05
**Given:** speed of light in the fibre $v = 2.0 \cdot 10^8\,\text{m/s}$, length of the fibre $s = 100\,\text{km}$
**Find:** the travel time $t$ in milliseconds
**Principle:** The pulse travels in the fibre at a constant speed, so the travel time is the distance divided by the speed.
**Formula:** $v = \dfrac{s}{t}$, so $t = \dfrac{s}{v}$
**Conversions:** $s = 100\,\text{km} = 100 \cdot 1000\,\text{m} = 1.00 \cdot 10^5\,\text{m}$. At the end $1\,\text{s} = 1000\,\text{ms}$.
**Substitution:** $t = \dfrac{1.00 \cdot 10^5\,\text{m}}{2.0 \cdot 10^8\,\text{m/s}} = 5.0 \cdot 10^{-4}\,\text{s} = 0.50\,\text{ms}$
**Answer:** $0.50\,\text{ms}$, two significant figures like the speed $2.0 \cdot 10^8\,\text{m/s}$.
**Reasonableness:** Light travels $200\,\text{km}$ in a fibre in a millisecond, so half of that distance, $100\,\text{km}$, takes half a millisecond. The time is short, as it should be at the speed of light.

## fy7-12-L2-01
**Given:** refractive index of the core $n_1 = 1.47$, critical angle at the boundary between the core and the cladding $\alpha_\text{r} = 75.0^\circ$
**Find:** the refractive index $n_2$ of the cladding
**Principle:** Light goes from the core into the cladding, and at the critical angle the angle of refraction is $90^\circ$. The law of refraction $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$ gives a relation between the critical angle and the refractive indices, and the refractive index of the cladding can be solved from it.
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ n_2 &= n_1 \sin\alpha_\text{r} \end{aligned}$$
**Conversions:** Not needed: the refractive indices have no units, and the angle is in degrees.
**Substitution:** $n_2 = 1.47 \cdot \sin 75.0^\circ = 1.47 \cdot 0.9659 = 1.420$
**Answer:** $1.42$, three significant figures like the refractive index of the core $1.47$ and the angle $75.0^\circ$.
**Reasonableness:** The refractive index of the cladding must be smaller than that of the core for total internal reflection to be possible, and a critical angle this large means that the refractive indices are close to each other. The result $1.42$ is slightly smaller than $1.47$, as it should be.

## fy7-12-L2-02
**Given:** angle of incidence on the short side face (the leg face) of the prism $\alpha = 45^\circ$, air outside the prism $n_2 = 1.00$
**Find:** the smallest refractive index $n$ of the glass of the prism for which the light is totally internally reflected
**Principle:** Light is totally internally reflected from glass into air when the angle of incidence is larger than the critical angle or equal to it. The critical angle can therefore be at most $45^\circ$. The critical angle decreases as the refractive index of the glass increases, so the smallest allowed refractive index is the one for which the critical angle is exactly $45^\circ$.
**Formula:** $$\begin{aligned} n \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n} \\ \alpha_\text{r} &= \alpha \\ \sin\alpha &= \frac{n_2}{n} \\ n &= \frac{n_2}{\sin\alpha} \end{aligned}$$
**Conversions:** Not needed: the refractive indices have no units.
**Substitution:** $n = \dfrac{1.00}{\sin 45^\circ} = \dfrac{1.00}{0.7071} = 1.414$
**Answer:** at least $1.42$ (more precisely $1.414$); a minimum value is rounded up.
**Reasonableness:** The refractive index of ordinary glass is about $1.5$ and its critical angle against air about $42^\circ$, so an angle of incidence of $45^\circ$ exceeds it, and the glass prism of a pair of binoculars works as a mirror. Water ($1.33$) would not be enough, because its critical angle of $48.8^\circ$ is more than $45^\circ$.

## fy7-12-L2-03
**Given:** critical angle at the boundary between the plastic and air $\alpha_\text{r} = 42.0^\circ$, refractive index of air $n_2 = 1.00$, speed of light in a vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the speed of light $v$ in the plastic, in kilometres per second
**Principle:** The refractive index of the plastic follows from the critical angle, because at the critical angle the angle of refraction in the air is $90^\circ$. The refractive index in turn tells how many times more slowly light travels in the plastic than in a vacuum.
**Formula:** $$\begin{aligned} n \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n} \\ n &= \frac{n_2}{\sin\alpha_\text{r}} \\ v &= \frac{c}{n} \\ &= \frac{c \sin\alpha_\text{r}}{n_2} \end{aligned}$$
**Conversions:** At the end $1\,\text{km} = 1000\,\text{m}$.
**Substitution:** $n = \dfrac{1.00}{\sin 42.0^\circ} = \dfrac{1.00}{0.6691} = 1.494$ and $v = \dfrac{3.00 \cdot 10^8\,\text{m/s}}{1.494} = 2.007 \cdot 10^8\,\text{m/s} = 2.007 \cdot 10^5\,\text{km/s}$
**Answer:** $2.01 \cdot 10^5\,\text{km/s}$, three significant figures like the critical angle $42.0^\circ$.
**Reasonableness:** The refractive index of the plastic, $1.49$, is of the same order as that of glass, so the speed of light is about two thirds of the speed of light in a vacuum, as in glass. The speed is smaller than $c$.

## fy7-12-L2-04
**Given:** length of the fibre $s = 250\,\text{km}$, refractive index of the glass $n = 1.46$, speed of light in a vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the travel time $t$ of the light pulse in milliseconds
**Principle:** In glass light travels at a constant speed $v = c : n$. The pulse travels along the axis of the fibre, so the distance it covers is the length of the fibre, and the travel time is the distance divided by the speed.
**Formula:** $$\begin{aligned} v &= \frac{c}{n} \\ t &= \frac{s}{v} \\ &= \frac{n s}{c} \end{aligned}$$
**Conversions:** $s = 250\,\text{km} = 250 \cdot 1000\,\text{m} = 2.50 \cdot 10^5\,\text{m}$. At the end $1\,\text{s} = 1000\,\text{ms}$.
**Substitution:** $t = \dfrac{1.46 \cdot 2.50 \cdot 10^5\,\text{m}}{3.00 \cdot 10^8\,\text{m/s}} = 1.217 \cdot 10^{-3}\,\text{s} = 1.217\,\text{ms}$
**Answer:** $1.22\,\text{ms}$, three significant figures like the refractive index $1.46$ and the length of the fibre $250\,\text{km}$.
**Reasonableness:** In a fibre light travels about $200\,\text{km}$ in a millisecond, so a distance of $250\,\text{km}$ takes a little over a millisecond. In a vacuum the time would be $0.833\,\text{ms}$, and in glass it is $1.46$ times as long.

## fy7-12-L3-01
**Given:** depth of the lamp $h = 1.80\,\text{m}$, refractive index of water $n_1 = 1.33$, refractive index of air $n_2 = 1.00$
**Find:** the radius $r$ of the circle from which light comes out of the water surface
**Principle:** The rays from the lamp meet the water surface at a larger angle of incidence the farther from the point above the lamp they hit the surface. Light gets into the air only when the angle of incidence is smaller than the critical angle; at larger angles of incidence the light is totally internally reflected. At the edge of the circle the ray meets the surface exactly at the critical angle, and the normal to the surface is vertical, so the depth, the radius and the ray of light form a right-angled triangle.
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \tan\alpha_\text{r} &= \frac{r}{h} \\ r &= h \tan\alpha_\text{r} \end{aligned}$$
**Conversions:** Not needed: the depth is in metres, and the radius comes out in metres.
**Substitution:** $\alpha_\text{r} = \sin^{-1}\dfrac{1.00}{1.33} = 48.75^\circ$ and $r = 1.80\,\text{m} \cdot \tan 48.75^\circ = 1.80\,\text{m} \cdot 1.140 = 2.053\,\text{m}$
**Answer:** $2.05\,\text{m}$, three significant figures like the depth $1.80\,\text{m}$ and the refractive index $1.33$.
**Reasonableness:** The critical angle is a little more than $45^\circ$, and at an angle of $45^\circ$ the radius would equal the depth. So the radius must be a little larger than $1.80\,\text{m}$, as in the result.

## fy7-12-L3-02
**Given:** refractive index of the core $n_1 = 1.480$, refractive index of the cladding $n_2 = 1.420$, length of the fibre $L = 1.00\,\text{km}$, speed of light in a vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the difference $\Delta t$ between the arrival times of the light that zigzags and the light that travels along the axis, in nanoseconds
**Principle:** Both travel in the core at the same speed $v = c : n_1$, but the path of the zigzagging light is longer. When the ray meets the wall at the critical angle, it travels at an angle of $90^\circ - \alpha_\text{r}$ to the axis. For each part $\Delta x$ of the distance along the axis, the ray's own path is $\Delta x : \sin\alpha_\text{r}$, so the whole path is $L : \sin\alpha_\text{r}$.
**Formula:** $$\begin{aligned} t_1 &= \frac{L}{v} \\ &= \frac{n_1 L}{c} \\ t_2 &= \frac{L}{v \sin\alpha_\text{r}} \\ &= \frac{n_1 L}{c \sin\alpha_\text{r}} \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \Delta t &= t_2 - t_1 \\ &= \frac{n_1 L}{c}\left(\frac{n_1}{n_2} - 1\right) \end{aligned}$$
**Conversions:** $L = 1.00\,\text{km} = 1.00 \cdot 1000\,\text{m}$. At the end $1\,\text{s} = 10^9\,\text{ns}$.
**Substitution:** $$\begin{aligned} &\Delta t \\ &= \dfrac{1.480 \cdot 1000\,\text{m}}{3.00 \cdot 10^8\,\text{m/s}} \cdot \left(\dfrac{1.480}{1.420} - 1\right) \\ &= 4.933 \cdot 10^{-6}\,\text{s} \cdot 0.04225 \\ &= 2.085 \cdot 10^{-7}\,\text{s} \\ &= 208.5\,\text{ns} \end{aligned}$$
**Answer:** $2.1 \cdot 10^{2}\,\text{ns}$, two significant figures, because the difference of the refractive indices $1.480 - 1.420 = 0.060$ is known to two significant figures.
**Reasonableness:** The path of the zigzagging light is only about $4.2\,\%$ longer, and the whole travel time is about $4.9\,\mu\text{s}$, so the difference is about $4.2\,\%$ of that, that is about two hundred nanoseconds. The difference grows with the distance, so on long links short pulses would spread out. That is why in telecommunications fibres the difference between the refractive indices of the core and the cladding is made very small.

## fy7-12-L3-03
**Given:** refractive index of the glass $n_1 = 1.50$, refractive index of the water $n_2 = 1.33$, angle of incidence $\alpha_1 = 60^\circ$
**Find:** the angle of refraction $\alpha_2$ in the water drop, in degrees
**Principle:** First we check whether the ray is also totally internally reflected against water: the critical angle between glass and water is given by $\sin\alpha_\text{r} = 1.33 : 1.50$, so $\alpha_\text{r} = 62.46^\circ$. The angle of incidence $60^\circ$ is smaller than the critical angle, so the ray is not totally internally reflected but refracts into the water. The angle of refraction follows from the law of refraction. Against air the critical angle is only $41.8^\circ$, so against air the ray is totally internally reflected.
**Formula:** $n_1 \sin\alpha_1 = n_2 \sin\alpha_2$, so $\alpha_2 = \sin^{-1}\dfrac{n_1 \sin\alpha_1}{n_2}$
**Conversions:** Not needed: the refractive indices have no units, and the angles are in degrees.
**Substitution:** $\alpha_2 = \sin^{-1}\dfrac{1.50 \cdot \sin 60^\circ}{1.33} = \sin^{-1}\dfrac{1.299}{1.33} = \sin^{-1} 0.9767 = 77.61^\circ$
**Answer:** $77.6^\circ$, three significant figures like the refractive indices.
**Reasonableness:** The light comes from a substance with a larger refractive index, so it refracts away from the normal: the angle of refraction is larger than the angle of incidence $60^\circ$, as in the result. The angle of incidence is close to the critical angle $62.46^\circ$, so the angle of refraction is close to $90^\circ$. This explains why water that sticks to the surface of a bare fibre lets light out.

## fy7-12-L1-06
**Find:** in which situation a ray of light meeting a boundary is totally internally reflected.
**Principle:** Total internal reflection requires two things. The light must go from a substance with a larger refractive index into one with a smaller refractive index, because only then does a critical angle exist: $\sin\alpha_\text{r} = n_2 : n_1$ is smaller than $1$ only when $n_1 > n_2$. In addition, the angle of incidence must be larger than the critical angle, because then the law of refraction gives no angle of refraction and there is no refracted ray.
**Model answer:** The ray is totally internally reflected when the light goes from a substance with a larger refractive index into one with a smaller refractive index and the angle of incidence exceeds the critical angle. If light goes from a substance with a smaller refractive index into one with a larger refractive index, it is refracted towards the normal at all angles of incidence, and total internal reflection does not occur. A small angle of incidence is not enough, because then the light mostly goes through the boundary. Light going from air into a substance is not totally internally reflected either, even if the angle of incidence is large, and the phenomenon does not need a mirror surface.

## fy7-12-L1-07
**Given:** refractive index of acrylic $n_1 = 1.49$, refractive index of water $n_2 = 1.33$
**Find:** the critical angle $\alpha_\text{r}$ at the boundary between acrylic and water, in degrees
**Principle:** The light goes from acrylic into water, that is from a substance with a larger refractive index into one with a smaller refractive index, so a critical angle exists. At the critical angle the angle of refraction is $90^\circ$, so the sine of the critical angle follows from the law of refraction $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$.
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \alpha_\text{r} &= \sin^{-1}\frac{n_2}{n_1} \end{aligned}$$
**Conversions:** Not needed: the refractive indices are numbers without units, and the angle comes out in degrees.
**Substitution:** $\alpha_\text{r} = \sin^{-1}\dfrac{1.33}{1.49} = \sin^{-1} 0.8926 = 63.20^\circ$
**Answer:** $63.2^\circ$, three significant figures like the refractive indices.
**Reasonableness:** The refractive indices of acrylic and water are fairly close to each other, so the critical angle must be large. The critical angle between glass and water is $61.0^\circ$ ($1.52$ and $1.33$), and the ratio of the refractive indices of acrylic and water, $1.49 : 1.33$, is even closer to one, so the critical angle must be even larger, as in the result. Check: $1.49 \cdot \sin 63.20^\circ = 1.33$.

## fy7-12-L1-08
**Given:** refractive index of the glass $n = 1.45$, time $t = 0.500\,\text{ms}$, speed of light in a vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the distance $s$ travelled by the pulse, in kilometres
**Principle:** Light travels in glass at a constant speed $v = c : n$. The pulse travels along the axis of the fibre, so its distance is the speed multiplied by the time.
**Formula:** $$\begin{aligned} v &= \frac{c}{n} \\ s &= v t \\ &= \frac{c t}{n} \end{aligned}$$
**Conversions:** $t = 0.500\,\text{ms} = 0.500 \cdot 10^{-3}\,\text{s}$. At the end $1\,\text{km} = 1000\,\text{m}$.
**Substitution:** $s = \dfrac{3.00 \cdot 10^8\,\text{m/s} \cdot 0.500 \cdot 10^{-3}\,\text{s}}{1.45} = 1.034 \cdot 10^5\,\text{m} = 103.4\,\text{km}$
**Answer:** $103\,\text{km}$, three significant figures like the refractive index $1.45$, the time $0.500\,\text{ms}$ and the speed of light.
**Reasonableness:** In a vacuum light would travel $150\,\text{km}$ in $0.500\,\text{ms}$. In glass light is slower and travels only a part of that in this time: $150\,\text{km} : 1.45 = 103\,\text{km}$.

## fy7-12-L2-05
**Given:** the critical angles of the table $41.8^\circ$, $42.6^\circ$, $41.5^\circ$, $42.3^\circ$ and $42.0^\circ$; refractive index of air $n_2 = 1.00$; table values: acrylic $1.49$ and polystyrene $1.59$
**Find:** the refractive index $n$ of the plastic from the mean of the critical angle, the scatter of the measurements and the identification of the plastic
**Principle:** The light goes from the plastic into air, that is from a substance with a larger refractive index into one with a smaller refractive index, so at the critical angle $n \sin\alpha_\text{r} = n_2 \sin 90^\circ$. The result of a repeated measurement is the mean, and half of the range is a simple estimate of the scatter of the series of measurements. The scatter tells the range in which the value of the refractive index probably lies.
**Formula:** $$\begin{aligned} n \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n} \\ n &= \frac{n_2}{\sin\alpha_\text{r}} \end{aligned}$$
**Conversions:** Not needed: the angles are in degrees, and the refractive index has no unit.
**Substitution:** The sum of the measurements is $$\begin{aligned} &41.8^\circ + 42.6^\circ + 41.5^\circ \\ &+ 42.3^\circ + 42.0^\circ \\ &= 210.2^\circ \end{aligned}$$, so the mean is $\alpha_\text{r} = 210.2^\circ : 5 = 42.04^\circ$, so $n = \dfrac{1.00}{\sin 42.04^\circ} = \dfrac{1.00}{0.6696} = 1.493$. The scatter is $\tfrac{1}{2} \cdot (42.6^\circ - 41.5^\circ) = 0.55^\circ$. The refractive indices corresponding to the extreme values are $n = 1.00 : \sin 42.6^\circ = 1.477$ and $n = 1.00 : \sin 41.5^\circ = 1.509$.
**Answer:** $n \approx 1.49$, three significant figures like the critical angles. The refractive index is probably in the range $1.48\ldots 1.51$. The value $1.49$ of acrylic is in this range, but the value $1.59$ of polystyrene is not, so the piece is probably acrylic.
**Reasonableness:** Check: $1.493 \cdot \sin 42.04^\circ = 1.00$. The result is between the refractive indices of water ($1.33$) and diamond ($2.42$), as can be expected of a plastic. The value $1.59$ of polystyrene would correspond to a critical angle $\sin^{-1}(1.00 : 1.59) = 39.0^\circ$, which is clearly smaller than all the measured angles.

## fy7-12-L2-06
**Given:** the intensities $I$ of the table as a function of time $t$, refractive index of the core $n = 1.48$, length of the fibre $s = 10.0\,\text{km}$, speed of light in a vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the width $\Delta t$ of the pulse in nanoseconds
**Principle:** The pulse that arrives is wider than the one sent because light travels along different routes in the fibre: the ray along the axis takes the shortest route and the rays travelling in a zigzag a longer one, so they arrive later. The width is read from the table according to the given definition, and the travel time of the light along the axis is calculated with the formula $t = n s : c$.
**Reading the table:** The intensity is at least $50\,\%$ for the first time on the row $t = 49.4\,\mu\text{s}$ ($52\,\%$) and for the last time on the row $t = 50.2\,\mu\text{s}$ ($63\,\%$). The adjacent rows ($0\,\%$ and $21\,\%$) remain below the limit. The width is the difference of the times of the rows.
**Formula:** $\Delta t = t_\text{end} - t_\text{start}$ and for the light along the axis $t_0 = \dfrac{n s}{c}$
**Conversions:** $s = 10.0\,\text{km} = 1.00 \cdot 10^4\,\text{m}$. At the end $1\,\mu\text{s} = 1000\,\text{ns}$.
**Substitution:** a) $\Delta t = 50.2\,\mu\text{s} - 49.4\,\mu\text{s} = 0.8\,\mu\text{s} = 800\,\text{ns}$. b) $t_0 = \dfrac{1.48 \cdot 1.00 \cdot 10^4\,\text{m}}{3.00 \cdot 10^8\,\text{m/s}} = 4.933 \cdot 10^{-5}\,\text{s} = 49.33\,\mu\text{s}$
**Answer:** $800\,\text{ns}$ or $0.8\,\mu\text{s}$; the accuracy is limited by the time interval of the table, $0.2\,\mu\text{s}$. The travel time of the light along the axis, $49.33\,\mu\text{s}$, agrees with the table: the pulse begins to arrive between the moments $49.2\,\mu\text{s}$ ($0\,\%$) and $49.4\,\mu\text{s}$ ($52\,\%$). No light can arrive earlier, because the route along the axis is the shortest. The pulse is wider than the one sent because the distance travelled by the zigzagging light is longer and it arrives later.
**Reasonableness:** The width of the pulse is $0.8\,\mu\text{s} : 49.33\,\mu\text{s} = 1.6\,\%$ of the travel time. This is plausible, because the difference between the refractive indices of the core and the cladding is small and the distance travelled by the zigzagging light is only a few per cent longer than that of the light along the axis.

## fy7-12-L2-07
**Given:** refractive index of air $n_1 = 1.00$, refractive index of glass $n_2 = 1.50$, angle of incidence $\alpha_1 = 70^\circ$
**Find:** a) the error in the student's reasoning, b) the angle of refraction $\alpha_2$ in the glass, in degrees
**Principle:** a) A critical angle exists only when light goes from a substance with a larger refractive index into one with a smaller refractive index. Here light goes from air into glass, that is from a smaller one into a larger one, so there is no critical angle and no total internal reflection. The student turned the ratio of the refractive indices the wrong way round: when the formula $\sin\alpha_\text{r} = n_2 : n_1$ is written correctly for this situation, its value would be $1.50 : 1.00 = 1.50$, and a sine cannot be over $1$. b) The light is refracted towards the normal, and the angle of refraction follows from the law of refraction.
**Formula:** $n_1 \sin\alpha_1 = n_2 \sin\alpha_2$, so $\alpha_2 = \sin^{-1}\dfrac{n_1 \sin\alpha_1}{n_2}$
**Conversions:** Not needed: the refractive indices are numbers without units, and the angles are in degrees.
**Substitution:** $\alpha_2 = \sin^{-1}\dfrac{1.00 \cdot \sin 70^\circ}{1.50} = \sin^{-1}\dfrac{0.9397}{1.50} = \sin^{-1} 0.6265 = 38.79^\circ$
**Answer:** $38.8^\circ$, three significant figures like the refractive indices. So the light is refracted into the glass and is not totally internally reflected, although the angle of incidence is large.
**Reasonableness:** The light comes from a substance with a smaller refractive index, so it must be refracted towards the normal: the angle of refraction $38.8^\circ$ is smaller than the angle of incidence $70^\circ$. Check: $1.50 \cdot \sin 38.79^\circ = 0.9397 = 1.00 \cdot \sin 70^\circ$.

## fy7-12-L3-04
**Given:** refractive index of air $n_0 = 1.00$; refractive indices of fibre A $n_1 = 1.48$ and $n_2 = 1.46$, of fibre B $n_1 = 1.50$ and $n_2 = 1.47$, of fibre C $n_1 = 1.46$ and $n_2 = 1.45$
**Find:** the acceptance angle $\theta_\text{max}$ for fibres B, A and C in degrees, and the comparison with the ratio $\dfrac{n_1}{n_2} - 1$
**Principle:** A ray travelling in the core stays in the fibre when it is totally internally reflected at the boundary between the core and the cladding, that is when it meets the boundary at least at the critical angle $\alpha_\text{r}$, for which $\sin\alpha_\text{r} = n_2 : n_1$. A ray that meets the wall at the critical angle travels at the angle $\varphi = 90^\circ - \alpha_\text{r}$ to the axis, so the largest allowed angle to the axis is $\varphi_\text{max} = 90^\circ - \alpha_\text{r}$. At the end face the ray is refracted from air into the core, and the larger the angle $\varphi$ may be, the larger the angle of incidence $\theta$ can be.
**Formula:** $$\begin{aligned} \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \varphi_\text{max} &= 90^\circ - \alpha_\text{r} \\ n_0 \sin\theta_\text{max} &= n_1 \sin\varphi_\text{max} \\ &= n_1 \cos\alpha_\text{r} \\ \theta_\text{max} &= \sin^{-1}\left(n_1 \cos\alpha_\text{r}\right) \\ &= \sin^{-1}\sqrt{n_1^2 - n_2^2} \end{aligned}$$
**Conversions:** Not needed: the refractive indices are numbers without units, and the angles are in degrees.
**Substitution:** For fibre B $\alpha_\text{r} = \sin^{-1}\dfrac{1.47}{1.50} = 78.52^\circ$, $\varphi_\text{max} = 90^\circ - 78.52^\circ = 11.48^\circ$ and $\sin\theta_\text{max} = 1.50 \cdot \sin 11.48^\circ = 0.2985$, so $\theta_\text{max} = 17.37^\circ$. For fibres A and C with the shorter formula: $\theta_\text{max} = \sin^{-1}\sqrt{1.48^2 - 1.46^2} = \sin^{-1} 0.2425 = 14.03^\circ$ and $\theta_\text{max} = \sin^{-1}\sqrt{1.46^2 - 1.45^2} = \sin^{-1} 0.1706 = 9.82^\circ$. The delay ratios are

A: $\dfrac{1.48}{1.46} - 1 = 0.0137$,

B: $\dfrac{1.50}{1.47} - 1 = 0.0204$ and

C: $\dfrac{1.46}{1.45} - 1 = 0.0069$.
**Answer:** The acceptance angle of fibre B is $17.3^\circ$, three significant figures like the refractive indices. The limit $17.37^\circ$ is rounded down, because light arriving at a larger angle does not stay in the core. The difference of the refractive indices $n_1 - n_2 = 0.03$ is small, so the result is sensitive to the rounding of the refractive indices. For fibres A and C the acceptance angles are $14.0^\circ$ and $9.8^\circ$. For fibre B the difference of the refractive indices is the largest, and therefore both the acceptance angle and the delay ratio ($2.0\,\%$) are the largest: the fibre accepts the most light, but the pulse spreads the most. For fibre C both are the smallest.
**Reasonableness:** Check for fibre B: when the ray in the core is at the angle $11.48^\circ$ to the axis, it meets the boundary at the angle $78.52^\circ$, that is exactly at the critical angle, and $1.50 \cdot \sin 11.48^\circ = 0.2985 = 1.00 \cdot \sin 17.37^\circ$. The acceptance angles are small because the refractive indices are almost equal. For fibre B the delay is $2.0\,\%$ and for fibre C only $0.69\,\%$, that is about a third.

## fy7-12-L3-05
**Given:** diameter of the core $2a = 1.0\,\text{mm}$, so the radius of the core $a = 0.50\,\text{mm}$, refractive index of the core $n_1 = 1.49$, refractive index of the cladding $n_2 = 1.40$; the power of the table as a function of the bending radius $R$ ($5.0\,\text{mm}$: $31\,\%$, $10.0\,\text{mm}$: $62\,\%$, $15.0\,\text{mm}$: $88\,\%$, $20.0\,\text{mm}$: $96\,\%$, $30.0\,\text{mm}$: $98\,\%$, $50.0\,\text{mm}$: $99\,\%$)
**Find:** the smallest bending radius $R_\text{min}$ in millimetres at which even the most dangerous ray is still totally internally reflected
**Principle:** A ray parallel to the axis arriving at the bend continues straight and meets the boundary at the outer edge. Measured from the centre $\text{O}$ of the bend, the radius of the outer edge is $R + a$, and the distance of the ray travelling next to the inner edge from the centre is $R - a$. The ray is perpendicular to the radius at the start of the bend, so the perpendicular drawn from the centre to the path of the ray has the length $R - a$. In the right-angled triangle whose hypotenuse is the radius of the outer edge $R + a$, the sine of the angle of incidence $\alpha$ is $\sin\alpha = (R - a) : (R + a)$. This is the smallest of all the angles of incidence, because the paths of the other rays are farther from the centre, so the ray travelling next to the inner edge leaks out first. Total internal reflection requires $\alpha \ge \alpha_\text{r}$, for which $\sin\alpha_\text{r} = n_2 : n_1$.

<svg data-fig="fy7-12/kuitu"></svg>

**Formula:** $$\begin{aligned} \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \sin\alpha &= \frac{R - a}{R + a} \\ \alpha &= \alpha_\text{r} \\ \frac{R - a}{R + a} &= \frac{n_2}{n_1} \\ n_1 (R - a) &= n_2 (R + a) \\ R_\text{min} &= a\,\frac{n_1 + n_2}{n_1 - n_2} \end{aligned}$$
**Conversions:** Not needed: $R_\text{min}$ comes out in the same unit as $a$, in millimetres.
**Substitution:** $R_\text{min} = 0.50\,\text{mm} \cdot \dfrac{1.49 + 1.40}{1.49 - 1.40} = 0.50\,\text{mm} \cdot \dfrac{2.89}{0.09} = 0.50\,\text{mm} \cdot 32.11 = 16.06\,\text{mm}$
**Answer:** $R_\text{min} \approx 16.1\,\text{mm}$. The answer has three significant figures like the refractive indices, but the small difference $n_1 - n_2 = 0.09$ makes the result sensitive to their rounding. The limit is a minimum value, so it is rounded up. In a sharper bend some of the light leaks into the cladding.
**Reasonableness:** Check: when $R = 16.06\,\text{mm}$, the ratio $(R - a) : (R + a)$ is $15.56 : 16.56 = 0.9396$. Likewise $1.40 : 1.49 = 0.9396$, so the angle of incidence is exactly the critical angle $\sin^{-1} 0.9396 = 70.0^\circ$. The table agrees with the result: at the radii $20.0\,\text{mm}$ and larger the power is at least $96\,\%$, but at the radii $15.0\,\text{mm}$ and $5.0\,\text{mm}$ it is only $88\,\%$ and $31\,\%$. The power does not drop to zero exactly at $R_\text{min}$, because below it at first only a thin part of the light travelling next to the inner edge leaks out, and the leaking share grows gradually as the radius gets smaller. Obliquely travelling rays leak already at slightly larger radii.

## fy7-12-L2-08
**Find:** what happens at the water surface to the laser beam coming from the bottom of the aquarium, and why.
**Principle:** When light goes from a substance with a larger refractive index into one with a smaller refractive index, the critical angle follows from the equation $\sin\alpha_\text{r} = n_2 : n_1$, where $n_1$ belongs to the substance the light comes from. If the angle of incidence is larger than the critical angle, there is no refracted beam, and all the light is reflected back. The angle of incidence is measured from the normal of the boundary, not from the surface.
**Model answer:** The normal is perpendicular to the water surface, so the angle of incidence is

$\alpha_1 = 90^\circ - 40.0^\circ = 50.0^\circ$

The light goes from water into air, so $n_1 = 1.33$ and $n_2 = 1.00$. The critical angle is

$\sin\alpha_\text{r} = \dfrac{n_2}{n_1} = \dfrac{1.00}{1.33}$

$\sin\alpha_\text{r} = 0.7519$

$\alpha_\text{r} = 48.75^\circ \approx 48.8^\circ$

The angle of incidence $50.0^\circ$ is larger than the critical angle $48.8^\circ$. The law of refraction would give $\sin\alpha_2 = 1.33 \cdot \sin 50.0^\circ$, that is $\sin\alpha_2 = 1.02 > 1$, so there is no refracted beam. The beam is totally internally reflected: all the light is reflected from the water surface back into the water at the angle of reflection $50.0^\circ$.

The reason is therefore that the angle of incidence $50.0^\circ$ is larger than the critical angle $48.8^\circ$ of water and air. If you take $40.0^\circ$ as the angle of incidence, you have measured the angle from the surface, and you wrongly end up with partial refraction into the air. If the refractive indices change places, the sine of the critical angle becomes $1.33$, and it looks as if there is no critical angle. The statement about refraction away from the normal is true, but it does not tell whether the angle of incidence exceeds the critical angle. The light would travel along the water surface only if the angle of incidence were exactly the critical angle.

## fy7-12-L1-09
**Given:** refractive index of sapphire $n_1 = 1.77$, refractive index of air $n_2 = 1.00$, a graph of the critical angle as a function of the refractive index
**Find:** the critical angle $\alpha_\text{r}$ of sapphire and air in degrees
**Principle:** Light goes from sapphire into air, that is, from the substance with the larger refractive index to the smaller, so the critical angle exists. The curve of the graph shows exactly this dependence, so the critical angle can be read straight from the curve. The reading can be checked with the formula $\sin\alpha_\text{r} = n_2 : n_1$.
**Reading the graph:** From $n_1 = 1.77$ on the horizontal axis a vertical line is drawn to the curve. From the point on the curve one goes horizontally to the vertical axis, and the angle is read from the grid lines: it is between the lines $30^\circ$ and $35^\circ$, very near the $35^\circ$ line. The reading is $\alpha_\text{r} \approx 34^\circ$ (reading accuracy about $\pm 1^\circ$).
**Formula:** $$\begin{aligned} n_1 \sin\alpha_\text{r} &= n_2 \sin 90^\circ \\ \sin\alpha_\text{r} &= \frac{n_2}{n_1} \\ \alpha_\text{r} &= \sin^{-1}\frac{n_2}{n_1} \end{aligned}$$
**Conversions:** Not needed: the refractive indices have no unit, and the angle is read in degrees.
**Substitution:** Check: $\alpha_\text{r} = \sin^{-1}\dfrac{1.00}{1.77} = \sin^{-1} 0.5650 = 34.40^\circ$
**Answer:** $34^\circ$, as far as the graph can be read; the calculated value is $34.4^\circ$. At a sapphire–air boundary light is totally reflected when the angle of incidence is larger than about $34^\circ$.
**Reasonableness:** The refractive index of sapphire is larger than that of glass ($1.50$, critical angle $41.8^\circ$) and smaller than that of diamond ($2.42$, critical angle $24.4^\circ$), so its critical angle must lie between them. It does.

## fy7-12-L2-09
**Given:** critical angle of the plastic and air $\alpha_\text{r} = 35.0^\circ$, refractive index of air $n_2 = 1.00$, speed of light in vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** the refractive index $n_1$ of the plastic from the graph and the speed of light $v$ in the plastic in kilometres per second
**Principle:** The refractive index of the plastic determines the critical angle, so it is found by reading the graph the other way: from the critical angle to the refractive index. Once the refractive index is known, the speed of light in the substance is $v = c : n_1$.
**Reading the graph:** From $35^\circ$ on the vertical axis a horizontal line is drawn to the curve. From the point on the curve one goes vertically down to the horizontal axis: the place is between the vertical lines $1.7$ and $1.8$, about $0.4$ of a square after the line $1.7$. The reading is $n_1 \approx 1.74$ (reading accuracy about $\pm 0.02$).
**Formula:** $n_1 \sin\alpha_\text{r} = n_2 \sin 90^\circ$ (for the check), $v = \dfrac{c}{n_1}$
**Conversions:** $1\,\text{m/s} = 10^{-3}\,\text{km/s}$, so $v = \dfrac{3.00 \cdot 10^8\,\text{m/s}}{n_1} = \dfrac{3.00 \cdot 10^5\,\text{km/s}}{n_1}$.
**Substitution:** $v = \dfrac{3.00 \cdot 10^5\,\text{km/s}}{1.74} = 1.724 \cdot 10^5\,\text{km/s}$. Check from the formula: $n_1 = \dfrac{1.00}{\sin 35.0^\circ} = 1.743$.
**Answer:** about $1.7 \cdot 10^5\,\text{km/s}$, two significant figures, because the accuracy is limited by how accurately the graph can be read ($n_1 = 1.74 \pm 0.02$).
**Reasonableness:** Light travels more slowly in a substance than in vacuum ($3.00 \cdot 10^5\,\text{km/s}$), and here the speed is about $57\,\%$ of it. The refractive index $1.74$ lies between glass ($1.50$) and diamond ($2.42$), so the speed must lie between the speed in glass ($2.00 \cdot 10^5\,\text{km/s}$) and in diamond ($1.24 \cdot 10^5\,\text{km/s}$).

## fy7-12-L2-10
**Asked:** the order of magnitude of the time $t$, in seconds, light takes to travel through the fibre.
**Principle:** In a material light travels at the speed $v = c : n$, and the distance at constant speed is $L = vt$. So the time is $t = L : v = nL : c$.
**Model answer:** The estimate is made first in the head and then checked with a closer calculation.

**Assumptions.** Length $L = 100\,\text{km} = 1.00\cdot10^{5}\,\text{m}$ and refractive index $n = 1.47$ (given). The speed of light in vacuum is $c = 3.00\cdot10^{8}\,\text{m/s}$. The light travels straight along the fibre, so it does not zigzag inside it. A reasonable range for the refractive index is $1.45\ldots1.50$.

**Formula in symbols.** $t = \dfrac{L}{v} = \dfrac{nL}{c}$.

**Estimate in your head.** $t \approx \dfrac{1.5\cdot10^{5}}{3\cdot10^{8}}\,\text{s} = 5\cdot10^{-4}\,\text{s}$, so about $10^{-3}\,\text{s}$.

**Closer calculation.** $t = nL : c = 4.9\cdot10^{-4}\,\text{s}$. The boundary between orders of magnitude is a factor of about $3$ (more precisely $\sqrt{10} \approx 3.2$), and $4.9$ is above it, so the order of magnitude is $10^{-3}\,\text{s}$ (chapter *Physics as a science and the scales of the universe*).

**Answer:** $10^{-3}\,\text{s}$. Reasoning: $t = nL : c$ with the length in metres.

**Reasonableness:** With refractive indices $1.45\ldots1.50$ the time is $4.8\cdot10^{-4}\ldots5.0\cdot10^{-4}\,\text{s}$, always the same order of magnitude, $10^{-3}\,\text{s}$. In vacuum the same distance would take $3.3\cdot10^{-4}\,\text{s}$, and in the fibre the time is $1.47$ times that, as it should be when light slows down to $2.0\cdot10^{8}\,\text{m/s}$. A delay of half a millisecond over a hundred kilometres fits the delays of long-distance links.

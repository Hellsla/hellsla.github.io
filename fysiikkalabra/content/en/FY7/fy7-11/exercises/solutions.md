## fy7-11-L1-01
**Given:** angle of incidence $\alpha_1 = 50.0^\circ$, refractive index of water for red light $n = 1.332$, the light arrives from air
**Find:** angle of refraction $\alpha_2$ in degrees
**Principle:** Light is refracted at the boundary according to the law of refraction. The light arrives from air, whose refractive index is rounded to $1$, so $\sin\alpha_1 = n \sin\alpha_2$. For red light we use the refractive index of red light, because the refractive index depends on wavelength.
**Formula:** $\sin\alpha_1 = n \sin\alpha_2$, so $\sin\alpha_2 = \dfrac{\sin\alpha_1}{n}$
**Conversions:** Not needed: the refractive index has no unit, and the angles are in degrees.
**Substitution:** $\sin\alpha_2 = \dfrac{\sin 50.0^\circ}{1.332} = 0.57511$, so $\alpha_2 = 35.11^\circ$
**Answer:** $35.1^\circ$, three significant figures like the angle of incidence $50.0^\circ$.
**Reasonableness:** The angle of refraction is smaller than the angle of incidence, because light slows down in water and bends towards the normal. The ratio $\sin 50.0^\circ : \sin 35.1^\circ = 0.766 : 0.575 \approx 1.33$ is the refractive index of water.

## fy7-11-L1-02
**Given:** refractive index of crown glass for violet light $n = 1.530$, speed of light in vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** speed $v$ of violet light in the glass in kilometres per second
**Principle:** The refractive index tells how many times slower light travels in a material than in vacuum. For violet light we use the refractive index of violet light.
**Formula:** $n = \dfrac{c}{v}$, so $v = \dfrac{c}{n}$
**Conversions:** $c = 3.00 \cdot 10^8\,\text{m/s} = 3.00 \cdot 10^5\,\text{km/s}$, because $1\,\text{km} = 1000\,\text{m}$.
**Substitution:** $v = \dfrac{3.00 \cdot 10^5\,\text{km/s}}{1.530} = 196\,078\,\text{km/s}$
**Answer:** $1.96 \cdot 10^5\,\text{km/s}$, that is, about $196\,000\,\text{km/s}$, three significant figures like the speed of light $3.00 \cdot 10^8\,\text{m/s}$.
**Reasonableness:** The speed is about two thirds of the speed of light in vacuum, as it should be in glass, because $1 : 1.53 \approx 0.65$. The speed of red light in glass is slightly greater, because its refractive index is smaller.

## fy7-11-L1-03
**Given:** angle of incidence $\alpha_1 = 45.0^\circ$, angle of refraction $\alpha_2 = 27.8^\circ$, the light arrives from air
**Find:** refractive index $n$ of the glass for green light (no unit)
**Principle:** Light is refracted at the boundary according to the law of refraction, and the refractive index of air is rounded to $1$. When both angles are known, the refractive index is obtained from the ratio of the sines of the angles. The result applies only to green light, because the refractive index depends on wavelength.
**Formula:** $\sin\alpha_1 = n \sin\alpha_2$, so $n = \dfrac{\sin\alpha_1}{\sin\alpha_2}$
**Conversions:** Not needed: the angles are in degrees, and the refractive index has no unit.
**Substitution:** $n = \dfrac{\sin 45.0^\circ}{\sin 27.8^\circ} = \dfrac{0.70711}{0.46639} = 1.516$
**Answer:** $1.52$, three significant figures like the measured angles.
**Reasonableness:** The refractive index of ordinary glass is about $1.5$, and the result lies between the table values for crown glass for red ($1.5143$) and blue ($1.5224$), which is where green light belongs. The refractive index is greater than $1$, because the light bent towards the normal.

## fy7-11-L1-04
**Given:** apex angle of the prism $A = 60.0^\circ$, angle of incidence $\alpha_1 = 45.0^\circ$, angle of refraction of the emerging ray $\alpha_4 = 52.0^\circ$
**Find:** angle of deviation $\delta$ in degrees
**Principle:** In a prism the ray turns by $\alpha_1 - \alpha_2$ at the first surface and by $\alpha_4 - \alpha_3$ at the second. Because the geometry of the prism gives $\alpha_2 + \alpha_3 = A$, the total turning depends only on the outer angles and the apex angle.
**Formula:** $$\begin{aligned} \delta &= (\alpha_1 - \alpha_2) + (\alpha_4 - \alpha_3) \\ \alpha_2 + \alpha_3 &= A \\ \delta &= \alpha_1 + \alpha_4 - (\alpha_2 + \alpha_3) \\ &= \alpha_1 + \alpha_4 - A \end{aligned}$$
**Conversions:** Not needed: all the angles are in degrees.
**Substitution:** $\delta = 45.0^\circ + 52.0^\circ - 60.0^\circ = 37.0^\circ$
**Answer:** $37.0^\circ$, to one decimal like the angles.
**Reasonableness:** The angle of deviation is positive, that is, the ray turns towards the base of the prism, as it should in a prism. It is of the same order of magnitude as the angles of deviation of the crown-glass prism in the simulation of the chapter, about $38\text{–}40^\circ$ when the apex angle is $60^\circ$.

## fy7-11-L1-05
**Given:** angle of incidence at the surface of the droplet $\alpha = 55.0^\circ$, angle of refraction $\beta = 38.0^\circ$, one reflection from the back surface of the droplet
**Find:** angle $\theta$ from the direction of the antisolar point in degrees
**Principle:** The ray turns by $\alpha - \beta$ at the point of entry, by $180^\circ - 2\beta$ at the reflection and by $\alpha - \beta$ at the point of exit. The total turning is $180^\circ + 2\alpha - 4\beta$, so the light leaves at $180^\circ$ minus the turning, measured from the direction the sunlight came from.
**Formula:** $$\begin{aligned} \delta_\text{t} &= (\alpha - \beta) \\ &+ (180^\circ - 2\beta) + (\alpha - \beta) \\ &= 180^\circ + 2\alpha - 4\beta \\ \theta &= 180^\circ - \delta_\text{t} \\ &= 4\beta - 2\alpha \end{aligned}$$
**Conversions:** Not needed: the angles are in degrees.
**Substitution:** $\theta = 4 \cdot 38.0^\circ - 2 \cdot 55.0^\circ = 152.0^\circ - 110.0^\circ = 42.0^\circ$
**Answer:** $42.0^\circ$, to one decimal like the angles.
**Reasonableness:** The result is close to the angle of a rainbow, $42^\circ$. From the angles the refractive index is $\sin 55.0^\circ : \sin 38.0^\circ = 0.819 : 0.616 \approx 1.33$, which is the refractive index of water, so the situation is possible.

## fy7-11-L2-01
**Given:** length of the fibre $L = 5.00\,\text{km}$, refractive index of red $n_\text{r} = 1.5143$, of violet $n_\text{v} = 1.5302$, speed of light in vacuum $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** difference $\Delta t$ in arrival times in nanoseconds
**Principle:** According to the assumption of the problem, each colour travels in the glass at speed $v = c : n$; a real short flash travels slightly more slowly at the group velocity, but that is ignored here. The refractive index depends on wavelength. The refractive index of violet is greater, so violet travels more slowly and arrives later. Each colour travels the same distance at a steady speed, so the travel time is $t = L : v$.
**Formula:** $$\begin{aligned} v &= \frac{c}{n} \\ t &= \frac{L}{v} \\ &= \frac{L n}{c} \\ \Delta t &= t_\text{v} - t_\text{r} \\ &= \frac{L n_\text{v}}{c} - \frac{L n_\text{r}}{c} \end{aligned}$$
**Conversions:** $L = 5.00\,\text{km} = 5.00 \cdot 1000\,\text{m} = 5000\,\text{m}$. Finally $1\,\text{s} = 10^9\,\text{ns}$.
**Substitution:** $t_\text{v} = \dfrac{5000\,\text{m} \cdot 1.5302}{3.00 \cdot 10^8\,\text{m/s}} = 2.55033 \cdot 10^{-5}\,\text{s}$ and $t_\text{r} = \dfrac{5000\,\text{m} \cdot 1.5143}{3.00 \cdot 10^8\,\text{m/s}} = 2.52383 \cdot 10^{-5}\,\text{s}$, so $$\begin{aligned} \Delta t &= 2.55033 \cdot 10^{-5}\,\text{s} \\ &- 2.52383 \cdot 10^{-5}\,\text{s} \\ &= 2.650 \cdot 10^{-7}\,\text{s} \\ &= 265\,\text{ns} \end{aligned}$$
**Answer:** $265\,\text{ns}$, three significant figures like the difference of the refractive indices $0.0159$ and the length $5.00\,\text{km}$.
**Reasonableness:** Each travel time is about $25\,\mu\text{s}$, and the difference is about $1\,\%$ of it, as the ratio of the refractive indices $1.5302 : 1.5143 \approx 1.01$ leads us to expect. The intermediate results must be kept accurate: the difference of times rounded to three figures would come out wrong.

## fy7-11-L2-02
**Given:** apex angle $A = 60.0^\circ$, refractive index of the glass for yellow light $n = 1.52$, angle of incidence $\alpha_1 = 40.0^\circ$, the light arrives from air
**Find:** angle of incidence $\alpha_3$ at the second surface of the prism in degrees
**Principle:** At the first surface the ray is refracted according to the law of refraction, and the refractive index of air is rounded to $1$. Inside the glass the normals of the surfaces of the prism and the ray form a triangle, and the sum of its angles gives $\alpha_2 + \alpha_3 = A$.
**Formula:** $\sin\alpha_1 = n \sin\alpha_2$, so $\sin\alpha_2 = \dfrac{\sin\alpha_1}{n}$, and $\alpha_2 + \alpha_3 = A$, so $\alpha_3 = A - \alpha_2$
**Conversions:** Not needed: the angles are in degrees, and the refractive index has no unit.
**Substitution:** $\sin\alpha_2 = \dfrac{\sin 40.0^\circ}{1.52} = 0.42289$, so $\alpha_2 = 25.02^\circ$, and $\alpha_3 = 60.0^\circ - 25.02^\circ = 34.98^\circ$
**Answer:** $35.0^\circ$, three significant figures like the angle of incidence $40.0^\circ$.
**Reasonableness:** The sum of the angles $\alpha_2$ and $\alpha_3$ is the apex angle $60.0^\circ$. At the second surface $n \sin\alpha_3 = 1.52 \cdot \sin 35.0^\circ = 0.87 < 1$, so the ray can leave, at an angle of refraction of about $61^\circ$.

## fy7-11-L2-03
**Given:** graph of the refractive index of flint glass as a function of wavelength, wavelength $\lambda = 450\,\text{nm}$, $c = 3.00 \cdot 10^8\,\text{m/s}$
**Find:** speed $v$ of blue light in the glass in kilometres per second
**Principle:** The refractive index depends on wavelength, so it is read from the graph at exactly the wavelength $450\,\text{nm}$. The speed of light in a material is $v = c : n$.
**Reading the graph:** At $450\,\text{nm}$ on the horizontal axis there is a measured point on the curve. From the point, reading horizontally to the vertical axis gives $n \approx 1.639$: the point lies between the grid lines $1.638$ and $1.640$, close to halfway between them.
**Formula:** $n = \dfrac{c}{v}$, so $v = \dfrac{c}{n}$
**Conversions:** $c = 3.00 \cdot 10^8\,\text{m/s} = 3.00 \cdot 10^5\,\text{km/s}$, because $1\,\text{km} = 1000\,\text{m}$.
**Substitution:** $v = \dfrac{3.00 \cdot 10^5\,\text{km/s}}{1.639} = 183\,038\,\text{km/s}$
**Answer:** $1.83 \cdot 10^5\,\text{km/s}$, three significant figures like the speed of light $3.00 \cdot 10^8\,\text{m/s}$; a reading uncertainty of $\pm 0.001$ in the refractive index changes the speed by only about $0.1\,\%$.
**Reasonableness:** The refractive index of flint glass is greater than that of crown glass, so light travels more slowly in it than in crown glass (about $196\,000\text{–}198\,000\,\text{km/s}$). The speed is about $61\,\%$ of the speed of light in vacuum, because $1 : 1.64 \approx 0.61$.

## fy7-11-L2-04
**Given:** height of the sun $h = 25.0^\circ$, angle of incidence of the rays at the violet edge $\alpha = 58.8^\circ$, refractive index of water for violet light $n = 1.343$, one reflection from the back surface of the droplet
**Find:** height $h_\text{v}$ of the top of the violet arc above the horizon in degrees
**Principle:** At the surface of the droplet light is refracted according to the law of refraction, and the refractive index of air is rounded to $1$. The ray turns in two refractions and one reflection, so violet light is seen at the angle $\theta = 4\beta - 2\alpha$ from the direction of the antisolar point. The antisolar point is as far below the horizon as the sun is above it, so the top of the arc is at the height $\theta - h$.
**Formula:** $\sin\alpha = n \sin\beta$, so $\sin\beta = \dfrac{\sin\alpha}{n}$, $\theta = 4\beta - 2\alpha$ and $h_\text{v} = \theta - h$
**Conversions:** Not needed: the angles are in degrees.
**Substitution:** $\sin\beta = \dfrac{\sin 58.8^\circ}{1.343} = 0.63691$, so $\beta = 39.5615^\circ$; $\theta = 4 \cdot 39.5615^\circ - 2 \cdot 58.8^\circ = 158.246^\circ - 117.600^\circ = 40.646^\circ$ and $h_\text{v} = 40.646^\circ - 25.0^\circ = 15.646^\circ$
**Answer:** $15.6^\circ$, to one decimal like the height of the sun $25.0^\circ$.
**Reasonableness:** The angle of violet, $40.6^\circ$, is smaller than that of red, $42^\circ$, so the violet edge is lower than the red one, whose top is at a height of about $17^\circ$. If the sun were higher than $40.6^\circ$, the top of the violet arc would be below the horizon.

## fy7-11-L3-01
**Given:** apex angle $A = 50.0^\circ$, angle of incidence $\alpha_1 = 45.0^\circ$, refractive index of red $n_\text{r} = 1.5143$, of violet $n_\text{v} = 1.5302$, prism in air
**Find:** angle between the emerging rays $\Delta\delta = \delta_\text{v} - \delta_\text{r}$ in degrees
**Principle:** Each colour is refracted at both surfaces with its own refractive index, because the refractive index depends on wavelength. Both colours arrive from the same direction, so the angle between the emerging rays is the difference of the angles of deviation. From the geometry of the prism $\alpha_2 + \alpha_3 = A$ and $\delta = \alpha_1 + \alpha_4 - A$.
**Formula:** $$\begin{aligned} \sin\alpha_2 &= \frac{\sin\alpha_1}{n} \\ \alpha_3 &= A - \alpha_2 \\ \sin\alpha_4 &= n \sin\alpha_3 \\ \delta &= \alpha_1 + \alpha_4 - A \\ \Delta\delta &= \delta_\text{v} - \delta_\text{r} \\ &= \alpha_{4,\text{v}} - \alpha_{4,\text{r}} \end{aligned}$$
**Conversions:** Not needed: the angles are in degrees, and the refractive indices have no unit.
**Substitution:** Red: $\sin\alpha_2 = \dfrac{\sin 45.0^\circ}{1.5143} = 0.46695$, $\alpha_2 = 27.837^\circ$, $\alpha_3 = 50.0^\circ - 27.837^\circ = 22.163^\circ$, $\sin\alpha_4 = 1.5143 \cdot \sin 22.163^\circ = 0.57127$, $\alpha_4 = 34.839^\circ$. Violet: $\sin\alpha_2 = \dfrac{\sin 45.0^\circ}{1.5302} = 0.46210$, $\alpha_2 = 27.523^\circ$, $\alpha_3 = 22.477^\circ$, $\sin\alpha_4 = 1.5302 \cdot \sin 22.477^\circ = 0.58502$, $\alpha_4 = 35.804^\circ$. $\Delta\delta = 35.804^\circ - 34.839^\circ = 0.966^\circ$ (from the unrounded angles)
**Answer:** $0.97^\circ$, two significant figures, because the result is the difference of two almost equal angles.
**Reasonableness:** The angles of deviation are $\delta_\text{r} = 29.84^\circ$ and $\delta_\text{v} = 30.80^\circ$, and violet is deviated more, as it should be. The difference is greater than at one surface of glass of uniform thickness (about $0.3^\circ$), because the second surface of the prism increases it.

## fy7-11-L3-02
**Given:** angle of incidence $\alpha = 80.0^\circ$, refractive index of water for red light $n = 1.332$, one reflection from the back surface of the droplet
**Find:** angle $\theta$ from the direction of the antisolar point in degrees, and its comparison with the angle of the red edge, $42.2^\circ$ (for the refractive index $1.332$)
**Principle:** At the surface of the droplet light is refracted according to the law of refraction, and the refractive index of air is rounded to $1$. The ray turns in two refractions and one reflection, so the angle of the emerging light from the direction of the antisolar point is $\theta = 4\beta - 2\alpha$. The red edge of a rainbow is at an angle that no red ray exceeds.
**Formula:** $\sin\alpha = n \sin\beta$, so $\sin\beta = \dfrac{\sin\alpha}{n}$, and $\theta = 4\beta - 2\alpha$
**Conversions:** Not needed: the angles are in degrees.
**Substitution:** $\sin\beta = \dfrac{\sin 80.0^\circ}{1.332} = 0.73935$, so $\beta = 47.676^\circ$, and $\theta = 4 \cdot 47.676^\circ - 2 \cdot 80.0^\circ = 190.70^\circ - 160.0^\circ = 30.70^\circ$
**Answer:** $30.7^\circ$, three significant figures like the angle of incidence $80.0^\circ$. The angle is smaller than the angle of the red edge, $42.2^\circ$, so the light is seen inside the arc.
**Reasonableness:** The angle of red light cannot exceed $42.2^\circ$, and the result is smaller than that. Rays that hit near the edge like this light the sky inside the arc, which is therefore brighter than the sky outside the arc.

## fy7-11-L3-03
**Given:** red edge: angle of incidence $\alpha_\text{r} = 59.5^\circ$, refractive index $n_\text{r} = 1.3315$; violet edge: $\alpha_\text{v} = 58.8^\circ$, $n_\text{v} = 1.3431$; one reflection from the back surface of the droplet
**Find:** width of the arc $\Delta\theta = \theta_\text{r} - \theta_\text{v}$ in degrees
**Principle:** The angle of the edge of each colour from the direction of the antisolar point follows from the geometry of the droplet, $\theta = 4\beta - 2\alpha$, when the angle of refraction $\beta$ is calculated from the law of refraction with its own refractive index. The width of the arc is the difference between the angles of the red and violet edges, because red is on the outer edge of the primary rainbow.
**Formula:** $\sin\beta = \dfrac{\sin\alpha}{n}$, $\theta = 4\beta - 2\alpha$ and $\Delta\theta = \theta_\text{r} - \theta_\text{v}$
**Conversions:** Not needed: the angles are in degrees.
**Substitution:** Red: $\sin\beta_\text{r} = \dfrac{\sin 59.5^\circ}{1.3315} = 0.64711$, $\beta_\text{r} = 40.324^\circ$, $\theta_\text{r} = 4 \cdot 40.324^\circ - 2 \cdot 59.5^\circ = 42.296^\circ$. Violet: $\sin\beta_\text{v} = \dfrac{\sin 58.8^\circ}{1.3431} = 0.63686$, $\beta_\text{v} = 39.558^\circ$, $\theta_\text{v} = 4 \cdot 39.558^\circ - 2 \cdot 58.8^\circ = 40.632^\circ$. $\Delta\theta = 42.296^\circ - 40.632^\circ = 1.664^\circ$
**Answer:** about $1.66^\circ$, that is, rounded $1.7^\circ$: the result is the difference of two almost equal angles, so significant figures are lost.
**Reasonableness:** The width is about three times the apparent diameter of the sun, $0.5^\circ$, which fits experience: a rainbow is a narrow band. The angle of red is greater, so red is on the outer edge of the primary rainbow.

## fy7-11-L1-06
**Find:** why violet light is refracted more than red light in glass
**Principle:** According to the law of refraction $\sin\alpha_1 = n\sin\alpha_2$, the angle of refraction depends on the refractive index $n$, and the refractive index depends on wavelength (dispersion). In glass the refractive index of violet is greater than that of red, so at the same angle of incidence the angle of refraction of violet is smaller and the change of direction is greater.
**Model answer:** The correct statement is the one saying that the refractive index of glass is greater for violet than for red, so violet light slows down more in the glass. The statement about an increase of frequency is wrong, because the frequency does not change at the boundary. The statement that glass colours the light is wrong, because the colours are already present in white light. The statement that red light travels in glass at the speed of light in vacuum is wrong, because all colours slow down in glass, and red is refracted too, only less.

## fy7-11-L1-07
**Given:** wavelength in vacuum $\lambda_0 = 405\,\text{nm}$, refractive index $n = 1.530$, frequency $f$ does not change at the boundary
**Find:** wavelength in the glass $\lambda$ in nanometres
**Principle:** In vacuum $c = f\lambda_0$ and in glass $v = f\lambda$. The frequency is the same, so the wavelength decreases in the same ratio as the speed, and the speed is $v = c : n$.
**Formula:** $c = f\lambda_0$, $v = f\lambda$ and $v = \dfrac{c}{n}$, so $f\lambda = \dfrac{f\lambda_0}{n}$ and $\lambda = \dfrac{\lambda_0}{n}$
**Conversions:** Not needed: the wavelength stays in nanometres, and the refractive index has no unit.
**Substitution:** $\lambda = \dfrac{405\,\text{nm}}{1.530} = 264.71\,\text{nm}$
**Answer:** $265\,\text{nm}$, three significant figures like the refractive index $1.530$ and the wavelength $405\,\text{nm}$.
**Reasonableness:** The wavelength in glass is smaller than in vacuum, because light slows down but the frequency stays the same. The ratio $265\,\text{nm} : 405\,\text{nm} = 0.654$ is close to $1 : 1.530 = 0.654$.

## fy7-11-L1-08
**Given:** angle of the red edge from the antisolar point $\theta = 42.3^\circ$, height of the sun $h = 30.0^\circ$, the antisolar point is $30.0^\circ$ below the horizon
**Find:** height $h_\text{r}$ of the top of the red edge above the horizon in degrees
**Principle:** The arc is a circle around the antisolar point. Its top is at the angle $\theta$ straight up from the antisolar point, and the antisolar point is below the horizon, so part of the height of the top is used up by the depth of the antisolar point.
**Formula:** $h_\text{r} = \theta - h$
**Conversions:** Not needed: all angles are in degrees.
**Substitution:** $h_\text{r} = 42.3^\circ - 30.0^\circ = 12.3^\circ$
**Answer:** $12.3^\circ$, to one decimal like the angles $42.3^\circ$ and $30.0^\circ$.
**Reasonableness:** The result is positive, because the sun is lower than $42.3^\circ$, so the arc is visible. If the sun were $42.3^\circ$ high, the top would be exactly at the horizon: $42.3^\circ - 42.3^\circ = 0^\circ$.

## fy7-11-L2-05
**Given:** angle of incidence $\alpha_1 = 60.0^\circ$, light arrives from air; from the table for flint glass $n_\text{r} = 1.6150$ and $n_\text{v} = 1.6498$, for crown glass $1.5143$ and $1.5302$, for acrylic glass $1.4892$ and $1.5062$
**Find:** difference of the angles of refraction $\Delta\alpha = \alpha_\text{r} - \alpha_\text{v}$ in degrees; first for flint glass
**Principle:** Each colour is refracted according to the law of refraction with its own refractive index, and the angle of incidence is the same for both, because the colours arrive in the same beam. The task has one surface of a glass plate, like the first surface of a prism. The refractive index of air is rounded to $1$, so $\sin\alpha_1 = n\sin\alpha_2$.
**Formula:** $\sin\alpha_2 = \dfrac{\sin\alpha_1}{n}$ and $\Delta\alpha = \alpha_\text{r} - \alpha_\text{v}$
**Conversions:** Not needed: the refractive indices have no unit, and the angles are in degrees.
**Substitution:** Flint: $\sin\alpha_\text{r} = \dfrac{\sin 60.0^\circ}{1.6150} = 0.53624$, $\alpha_\text{r} = 32.428^\circ$ and $\sin\alpha_\text{v} = \dfrac{\sin 60.0^\circ}{1.6498} = 0.52493$, $\alpha_\text{v} = 31.663^\circ$, so $\Delta\alpha = 32.428^\circ - 31.663^\circ = 0.765^\circ$. Similarly for crown glass $\Delta\alpha = 34.883^\circ - 34.469^\circ = 0.414^\circ$ and for acrylic glass $\Delta\alpha = 35.559^\circ - 35.098^\circ = 0.461^\circ$
**Answer:** $0.76^\circ$ in flint glass, two significant figures, because the result is the difference of two almost equal angles. In crown glass the difference is $0.41^\circ$ and in acrylic glass $0.46^\circ$.
**Model answer:** Flint glass separates the colours most: the difference of its refractive indices $1.6498 - 1.6150 = 0.0348$ is greater than that of crown glass, $0.0159$, and of acrylic glass, $0.0170$, and the difference of the angles of refraction is roughly proportional to the difference of the refractive indices. In a spectrometer the colours should be separated as much as possible, so flint glass is a better choice than crown or acrylic glass.
**Reasonableness:** The difference of the angles of refraction is approximately $\Delta\alpha \approx \dfrac{\Delta n}{n}\tan\alpha_2$ in radians. For flint $\dfrac{0.0348}{1.63} \cdot \tan 32.0^\circ$ is about $0.0133$, that is, about $0.76^\circ$, so the result agrees. The difference is less than one degree in every glass, because a single surface separates the colours only a little.

## fy7-11-L2-06
**Given:** angle of incidence $\alpha = 59.0^\circ$, refractive index of water for red $n_\text{r} = 1.3315$ and for violet $n_\text{v} = 1.3431$, one reflection from the back surface of the droplet
**Find:** angle $\theta$ from the direction of the antisolar point for red and violet in degrees, and the error in the student's reasoning
**Principle:** In the droplet the ray is refracted, reflected and refracted out, so the total turning is $180^\circ + 2\alpha - 4\beta$ and the angle from the antisolar point is $\theta = 180^\circ$ minus the turning, that is, $\theta = 4\beta - 2\alpha$. The angle of refraction $\beta$ is obtained from the law of refraction for each colour with its own refractive index.
**Formula:** $\sin\beta = \dfrac{\sin\alpha}{n}$ and $\theta = 4\beta - 2\alpha$
**Conversions:** Not needed: the angles are in degrees, and the refractive index has no unit.
**Substitution:** Red: $\sin\beta_\text{r} = \dfrac{\sin 59.0^\circ}{1.3315} = 0.64376$, $\beta_\text{r} = 40.073^\circ$ and $\theta_\text{r} = 4 \cdot 40.073^\circ - 2 \cdot 59.0^\circ = 42.29^\circ$. Violet: $\sin\beta_\text{v} = \dfrac{\sin 59.0^\circ}{1.3431} = 0.63820$, $\beta_\text{v} = 39.658^\circ$ and $\theta_\text{v} = 4 \cdot 39.658^\circ - 2 \cdot 59.0^\circ = 40.63^\circ$
**Answer:** $42.3^\circ$ for red, three significant figures like the angle of incidence $59.0^\circ$. For violet $\theta$ is $40.6^\circ$.
**Model answer:** It is correct that red is refracted the least and turns the least in the droplet: the turning is $$\begin{aligned} &180^\circ + 2 \cdot 59.0^\circ - 4 \cdot 40.07^\circ \\ &= 137.7^\circ \end{aligned}$$ for red and $139.4^\circ$ for violet. It is wrong to conclude from this that red is at the inner edge. The angle from the antisolar point is $\theta = 180^\circ$ minus the turning, so a smaller turning gives a greater angle: for red $\theta$ is $42.3^\circ$ and for violet $40.6^\circ$. The arc is a circle around the antisolar point, and a greater angle is farther from the antisolar point, that is, farther out. So red is at the outer edge and violet at the inner edge.
**Reasonableness:** The results are close to the angles of the rainbow, $42^\circ$ and $40.6^\circ$, and the angle of red is greater than that of violet. The angles of refraction are smaller than the angle of incidence $59.0^\circ$, as they must be when light enters water.

## fy7-11-L2-07
**Given:** graph of the refractive index of crown glass, vacuum wavelength $\lambda_0 = 600\,\text{nm}$, $c = 3.00 \cdot 10^8\,\text{m/s}$, frequency does not change
**Find:** speed of light in the glass $v$ in kilometres per second (and the wavelength in the glass $\lambda$)
**Principle:** The refractive index depends on wavelength, so it is read from the graph at the wavelength $600\,\text{nm}$. The speed of light in a material is $v = c : n$, and because the frequency stays the same, the wavelength in the glass is $\lambda = \lambda_0 : n$.
**Reading the graph:** At the wavelength $600\,\text{nm}$ there is no measured point. The curve passes between the point $589\,\text{nm}$ ($n \approx 1.5167$, a value from the manufacturer's table) and the point $656\,\text{nm}$ ($n \approx 1.5143$), and the vertical line drawn at $600\,\text{nm}$ meets the curve a little below the point $589\,\text{nm}$. Reading horizontally to the vertical axis gives $n \approx 1.516$ (reading accuracy about $\pm 0.002$).
**Formula:** $n = \dfrac{c}{v}$, so $v = \dfrac{c}{n}$, and $\lambda = \dfrac{\lambda_0}{n}$
**Conversions:** $c = 3.00 \cdot 10^8\,\text{m/s} = 3.00 \cdot 10^5\,\text{km/s}$, because $1\,\text{km} = 1000\,\text{m}$.
**Substitution:** $v = \dfrac{3.00 \cdot 10^5\,\text{km/s}}{1.516} = 197\,889\,\text{km/s}$ and $\lambda = \dfrac{600\,\text{nm}}{1.516} = 395.8\,\text{nm}$
**Answer:** $1.98 \cdot 10^5\,\text{km/s}$, three significant figures like the speed of light $3.00 \cdot 10^8\,\text{m/s}$. The wavelength in the glass is about $396\,\text{nm}$.
**Reasonableness:** The speed is about $66\,\%$ of the speed of light in vacuum, because $1 : 1.516 \approx 0.66$. It lies between the speeds of red light ($n = 1.5143$) and yellow light ($n = 1.5167$), close to them, as the speed of orange light should. A reading accuracy of $\pm 0.002$ changes the speed by only about $0.15\,\%$.

## fy7-11-L3-04
**Given:** the six rows of the table $(\alpha,\ \theta_\text{solution})$ and $(\alpha,\ \theta_\text{water})$, one reflection from the back surface of the droplet, refractive index of water for red $1.3315$
**Find:** refractive index $n$ of the solution (no unit) as the mean of the rows, and the difference of the greatest angles $\theta$ of the droplets and the relative positions of the arcs
**Principle:** In the droplet $\theta = 4\beta - 2\alpha$, so when $\alpha$ and $\theta$ are known, the angle of refraction is $\beta = (\theta + 2\alpha) : 4$. The refractive index is obtained from the law of refraction from air into the droplet, and because the measured points have slight variation, the mean of all rows is taken.
**Formula:** $$\begin{aligned} \theta &= 4\beta - 2\alpha \\ \beta &= \frac{\theta + 2\alpha}{4} \\ \sin\alpha &= n \sin\beta \\ n &= \frac{\sin\alpha}{\sin\beta} \end{aligned}$$
**Conversions:** Not needed: the angles are in degrees, and the refractive index has no unit.
**Substitution:** $\alpha = 40.0^\circ$: $\beta = \dfrac{29.35^\circ + 2 \cdot 40.0^\circ}{4} = 27.337^\circ$, $n = \dfrac{\sin 40.0^\circ}{\sin 27.337^\circ} = 1.3997$; $\alpha = 50.0^\circ$: $\beta = \dfrac{32.67^\circ + 2 \cdot 50.0^\circ}{4} = 33.168^\circ$, $n = \dfrac{\sin 50.0^\circ}{\sin 33.168^\circ} = 1.4002$; $\alpha = 55.0^\circ$: $\beta = \dfrac{33.26^\circ + 2 \cdot 55.0^\circ}{4} = 35.815^\circ$, $n = \dfrac{\sin 55.0^\circ}{\sin 35.815^\circ} = 1.3999$; $\alpha = 58.0^\circ$: $\beta = \dfrac{33.10^\circ + 2 \cdot 58.0^\circ}{4} = 37.275^\circ$, $n = \dfrac{\sin 58.0^\circ}{\sin 37.275^\circ} = 1.4002$; $\alpha = 62.0^\circ$: $\beta = \dfrac{32.41^\circ + 2 \cdot 62.0^\circ}{4} = 39.102^\circ$, $n = \dfrac{\sin 62.0^\circ}{\sin 39.102^\circ} = 1.3999$; $\alpha = 66.0^\circ$: $\beta = \dfrac{30.91^\circ + 2 \cdot 66.0^\circ}{4} = 40.727^\circ$, $n = \dfrac{\sin 66.0^\circ}{\sin 40.727^\circ} = 1.4002$. The sum of the refractive indices of the rows is $8.4001$, so the mean is $1.4000$. The greatest angles in the table are $42.25^\circ$ for water and $33.26^\circ$ for the solution, so the difference is $42.25^\circ - 33.26^\circ = 8.99^\circ$
**Answer:** $n = 1.40$, three significant figures like the angles $\alpha$. The greatest angles are about $42.3^\circ$ for water and about $33.3^\circ$ for the solution, so the arc of the solution would be seen at an angle about $9^\circ$ smaller.
**Model answer:** In the table $\theta$ increases with the angle of incidence only up to its greatest value and decreases after that. For water $\theta$ changes only $0.10^\circ$ between the rows $58.0^\circ$ and $62.0^\circ$ although the angle of incidence changes $4.0^\circ$, whereas between the rows $40.0^\circ$ and $50.0^\circ$ $\theta$ changes $5.03^\circ$ and the angle of incidence $10.0^\circ$. Near the maximum, rays arriving from a wide range of angles of incidence leave in almost the same direction, and a bright arc is seen in that direction. The refractive index of the solution, $1.40$, is greater than that of water, $1.3315$, and a greater refractive index decreases the greatest angle $\theta$, as the comparison of violet and red shows. So the arc of the solution droplets would be inside the arc of water rain.
**Reasonableness:** The refractive indices of the rows are close to each other ($1.3997$–$1.4002$), so the model fits all rows. The greatest value in the water column, $42.25^\circ$, is close to the angle of the red edge of the rainbow, $42.3^\circ$, and the greatest value of the solution, $33.26^\circ$, is smaller than that, which fits a greater refractive index.

## fy7-11-L3-05
**Given:** $n_\text{r} = 1.6150$, $n_\text{v} = 1.6498$, angle of incidence $\alpha_1 = 50.0^\circ$, prism in air, apex angle $A = 64.0^\circ$ (part b)
**Find:** greatest apex angle $A_\text{max}$, difference of the angles of deviation $\Delta\delta = \delta_\text{v} - \delta_\text{r}$ in degrees and its change at the apex angle $60.0^\circ$
**Principle:** Each colour is refracted at both surfaces with its own refractive index. From the geometry of the prism $\alpha_2 + \alpha_3 = A$ and $\delta = \alpha_1 + \alpha_4 - A$. The ray can leave only if $\sin\alpha_4 = n\sin\alpha_3 \le 1$; in the limiting case $\alpha_4 = 90^\circ$, so $\sin\alpha_3 = 1 : n$.
**Formula:** $\sin\alpha_2 = \dfrac{\sin\alpha_1}{n}$, $\alpha_3 = A - \alpha_2$, $\sin\alpha_4 = n\sin\alpha_3$ and $\delta = \alpha_1 + \alpha_4 - A$; in the limiting case $A_\text{max} = \alpha_2 + \alpha_{3,\text{max}}$, where $\sin\alpha_{3,\text{max}} = \dfrac{1}{n}$
**Conversions:** Not needed: the angles are in degrees, and the refractive indices have no unit.
**Substitution:** a) Violet: $\sin\alpha_2 = \dfrac{\sin 50.0^\circ}{1.6498} = 0.46433$, $\alpha_2 = 27.667^\circ$, $\sin\alpha_{3,\text{max}} = \dfrac{1}{1.6498} = 0.60613$, $\alpha_{3,\text{max}} = 37.310^\circ$ and $A_\text{max} = 27.667^\circ + 37.310^\circ = 64.98^\circ$. Red: $\alpha_2 = 28.316^\circ$, $\alpha_{3,\text{max}} = 38.257^\circ$ and $A_\text{max} = 66.57^\circ$. b) Red: $\alpha_3 = 64.0^\circ - 28.316^\circ = 35.684^\circ$, $\sin\alpha_4 = 1.6150 \cdot \sin 35.684^\circ = 0.94206$, $\alpha_4 = 70.40^\circ$ and $\delta_\text{r} = 50.0^\circ + 70.40^\circ - 64.0^\circ = 56.40^\circ$. Violet: $\alpha_3 = 64.0^\circ - 27.667^\circ = 36.333^\circ$, $\sin\alpha_4 = 1.6498 \cdot \sin 36.333^\circ = 0.97748$, $\alpha_4 = 77.82^\circ$ and $\delta_\text{v} = 50.0^\circ + 77.82^\circ - 64.0^\circ = 63.82^\circ$. So $\Delta\delta = 63.82^\circ - 56.40^\circ = 7.42^\circ$. c) When $A = 60.0^\circ$, calculating in the same way, $\delta_\text{r} = 48.02^\circ$, $\delta_\text{v} = 51.93^\circ$ and $\Delta\delta = 3.91^\circ$
**Answer:** $\Delta\delta = 7.4^\circ$ (with accurate intermediate values $7.42^\circ$), two significant figures, because the result is the difference of two almost equal angles. Violet limits the apex angle: $A_\text{max} = 64.98^\circ$ for violet and $66.57^\circ$ for red.
**Model answer:** Increasing the apex angle increases the separation of the colours: at $60.0^\circ$ the difference is $3.9^\circ$ and at $64.0^\circ$ it is $7.4^\circ$, that is, $3.5^\circ$ greater. The greatest allowed apex angle is determined by violet light, because its refractive index is the greatest and $\alpha_{3,\text{max}}$ is therefore the smallest. The apex angle $65.0^\circ$ is not worth choosing, because it is only $0.02^\circ$ above the limit $A_\text{max} = 64.98^\circ$: then for violet $n_\text{v}\sin\alpha_3 = 1.0005 > 1$, so the violet ray cannot leave and cannot be measured. The apex angle $64.0^\circ$ is close to the limit, so the violet ray leaves at a very shallow angle ($\alpha_4 = 77.8^\circ$) and its direction is sensitive to rounding.
**Reasonableness:** Violet is deviated more than red ($\delta_\text{v} > \delta_\text{r}$), as it should be. The angle $64.0^\circ$ is smaller than $A_\text{max} = 64.98^\circ$, and the check $n_\text{v}\sin\alpha_3 = 0.977 < 1$ confirms that the ray can leave. The difference at a single surface would be only about $0.65^\circ$, and two surfaces and a large deviation increase it.

## fy7-11-L1-09
**Find:** which of the six statements about the dispersion of a prism and about the rainbow are true and which are false.
**Principle:** The refractive index depends on wavelength (dispersion): in glass the refractive index of violet is greater than that of red, so violet slows down more and is refracted more. The speed of light in a material is $v = c : n$. At a boundary the frequency of light, and so the colour, is preserved, but the speed and the wavelength change. In a rainbow each colour is seen at its own angle from the direction of the antisolar point, and if the sun is at altitude $h$, the top of the red edge is at altitude $42^\circ - h$.
**Model answer:** Statement 1 is false. The refractive index of glass is $1.530$ for violet and $1.514$ for red, so violet is refracted more at both surfaces of the prism and deviates the most. Red deviates the least, although its wavelength is the longest.

Statement 2 is true. The speeds of light in the glass are

$v_\text{v} = \dfrac{3.00 \cdot 10^{8}\,\text{m/s}}{1.530}$

$v_\text{v} = 1.961 \cdot 10^{8}\,\text{m/s}$

$v_\text{r} = \dfrac{3.00 \cdot 10^{8}\,\text{m/s}}{1.514}$

$v_\text{r} = 1.982 \cdot 10^{8}\,\text{m/s}$

So violet travels more slowly.

Statement 3 is false. The frequency is determined by the light source, and it does not change at the boundary. When the light slows down, its wavelength becomes shorter according to the equation $v = f\lambda$, but the colour, which is determined by the frequency, stays the same.

Statement 4 is true. The colours are already present in white light, and the prism only separates them. The separated red light is refracted in the second prism, but it does not split, because it contains no other colours.

Statement 5 is true. The droplets seen at the same angle from the direction of the antisolar point form a circle. The angle of violet, $40.6^\circ$, is smaller than that of red, $42^\circ$, so the circle of violet is smaller and violet is at the inner edge of the arc.

Statement 6 is false. When the sun is at an altitude of $45^\circ$, the antisolar point is $45^\circ$ below the horizon. The top of the red edge is at the altitude

$42^\circ - 45^\circ = -3^\circ$

that is, below the horizon, so the arc cannot be seen on level ground.

Answer: statements 2, 4 and 5 are true, and statements 1, 3 and 6 are false.

## fy7-11-L2-08
**Find:** the light coming out of the prism when the refractive index does not depend on wavelength
**Principle:** A prism disperses light because the refractive index depends on wavelength. Each colour obeys the law of refraction with its own refractive index.
**Model answer:** All colours have the same refractive index and the same angle of incidence, so they take the same path at both surfaces. The beam is refracted and deviates from its original direction but stays white.

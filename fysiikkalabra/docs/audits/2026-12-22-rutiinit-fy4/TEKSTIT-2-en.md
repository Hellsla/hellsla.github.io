# FY4:n rutiinipohjat: kaikki tekstit (englanti)

## Inclined plane: components of weight (`fy4-r-kalteva-taso`)

### Variantti `komponentti`

![Left: a box slides on an inclined plane that makes the angle α with the horizontal. Right: the free-body diagram of the box: the weight G straight down, the normal force N perpendicular to the surface, outward, and the components of the weight, G_x along the slope and G_y perpendicular to the surface. The angle between the weight and the component G_y is α.](../../../assets/pics/fy4/rutiini-kalteva.webp)

**Kuvan vaihtoehtoinen teksti:** Left: a box slides on an inclined plane that makes the angle α with the horizontal. Right: the free-body diagram of the box: the weight G straight down, the normal force N perpendicular to the surface, outward, and the components of the weight, G_x along the slope and G_y perpendicular to the surface. The angle between the weight and the component G_y is α.

**Esimerkki:** A sledge of mass $m=12.0\,\text{kg}$ is sliding down an icy hill. The angle of inclination of the hill is $\alpha=25.0^\circ$. There is no friction or air resistance, and $g=9.81\,\text{m/s}^2$. How large is the component $G_x$ of the weight along the slope?

**Vastaus:** 49.8 N

**Tilanteet:**

- kelkka: A sledge of mass $m={{m}}\,\text{kg}$ is sliding down an icy hill. The angle of inclination of the hill is $\alpha={{alpha}}^\circ$. There is no friction or air resistance, and $g={{g}}\,\text{m/s}^2$.
- karry: A cart of mass $m={{m}}\,\text{kg}$ is sliding down an inclined track. The angle of inclination of the track is $\alpha={{alpha}}^\circ$. There is no friction or air resistance, and $g={{g}}\,\text{m/s}^2$.
- laatikko: A box of mass $m={{m}}\,\text{kg}$ is sliding down a slippery loading ramp. The angle of inclination of the ramp is $\alpha={{alpha}}^\circ$. There is no friction or air resistance, and $g={{g}}\,\text{m/s}^2$.

**Kysymys:** How large is the component $G_x$ of the weight along the slope?

**Ratkaisu:**

1. **Given and asked.** Given: $m={{m}}\,\text{kg}$, $\alpha={{alpha}}^\circ$, $g={{g}}\,\text{m/s}^2$. Asked: the component $G_x$.
2. **Principle.** The weight $G=mg$ points straight down. It is split into a component along the slope and a component perpendicular to the slope. The angle between the weight and the perpendicular component is $\alpha$.
3. **Formula.** $G_x=mg\sin\alpha$
4. **Conversions.** None needed: the mass is in kilograms and the angle in degrees.
5. **Substitution.** $G_x={{m}}\,\text{kg}\cdot {{g}}\,\text{m/s}^2\cdot\sin {{alpha}}^\circ$
6. **Answer.** $G_x={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** $G_x$ is smaller than the whole weight $mg$, and it grows as the slope gets steeper.

### Variantti `tukivoima`

![Left: a box slides on an inclined plane that makes the angle α with the horizontal. Right: the free-body diagram of the box: the weight G straight down, the normal force N perpendicular to the surface, outward, and the components of the weight, G_x along the slope and G_y perpendicular to the surface. The angle between the weight and the component G_y is α.](../../../assets/pics/fy4/rutiini-kalteva.webp)

**Kuvan vaihtoehtoinen teksti:** Left: a box slides on an inclined plane that makes the angle α with the horizontal. Right: the free-body diagram of the box: the weight G straight down, the normal force N perpendicular to the surface, outward, and the components of the weight, G_x along the slope and G_y perpendicular to the surface. The angle between the weight and the component G_y is α.

**Esimerkki:** A sledge of mass $m=12.0\,\text{kg}$ is sliding down an icy hill. The angle of inclination of the hill is $\alpha=25.0^\circ$. There is no friction or air resistance, and $g=9.81\,\text{m/s}^2$. How large is the normal force?

**Vastaus:** 107 N

**Tilanteet:**

- kelkka: A sledge of mass $m={{m}}\,\text{kg}$ is sliding down an icy hill. The angle of inclination of the hill is $\alpha={{alpha}}^\circ$. There is no friction or air resistance, and $g={{g}}\,\text{m/s}^2$.
- karry: A cart of mass $m={{m}}\,\text{kg}$ is sliding down an inclined track. The angle of inclination of the track is $\alpha={{alpha}}^\circ$. There is no friction or air resistance, and $g={{g}}\,\text{m/s}^2$.
- laatikko: A box of mass $m={{m}}\,\text{kg}$ is sliding down a slippery loading ramp. The angle of inclination of the ramp is $\alpha={{alpha}}^\circ$. There is no friction or air resistance, and $g={{g}}\,\text{m/s}^2$.

**Kysymys:** How large is the normal force?

**Ratkaisu:**

1. **Given and asked.** Given: $m={{m}}\,\text{kg}$, $\alpha={{alpha}}^\circ$, $g={{g}}\,\text{m/s}^2$. Asked: the normal force $N$.
2. **Principle.** The body does not move or accelerate perpendicular to the slope. So the normal force is as large as the component $G_y$ of the weight in that direction.
3. **Formula.** $N=G_y=mg\cos\alpha$
4. **Conversions.** None needed: the mass is in kilograms and the angle in degrees.
5. **Substitution.** $N={{m}}\,\text{kg}\cdot {{g}}\,\text{m/s}^2\cdot\cos {{alpha}}^\circ$
6. **Answer.** $N={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** On a slope the normal force is smaller than the weight $mg$.

### Virhepalautteet

- `kt-vaihdettu`: You used the cosine. The angle between the weight and the perpendicular component $G_y$ is $\alpha$, so the component $G_x$ along the slope is the side opposite to $\alpha$: use the sine.
- `kt-massa`: You put the mass in place of the weight. The component is calculated from the weight $G=mg$, which is in newtons.
- `kt-paino`: This is the whole weight. The component along the slope is only part of it: multiply the weight by the sine of $\alpha$.
- `kn-vaihdettu`: You used the sine. The normal force matches the component $G_y$ perpendicular to the slope, which is the side adjacent to $\alpha$: use the cosine.
- `kn-paino`: This is the whole weight. On a slope the normal force is only as large as the component of the weight perpendicular to the slope.
- `kn-massa`: You put the mass in place of the weight. The component is calculated from the weight $G=mg$.

## Coefficient of sliding friction (`fy4-r-kitkakerroin`)

### Variantti `kerroin`

**Esimerkki:** A box of mass $m=8.50\,\text{kg}$ is pulled horizontally on a floor with a force $F=25.0\,\text{N}$. The box moves at a constant velocity, and $g=9.81\,\text{m/s}^2$. How large is the coefficient of sliding friction $\mu$?

**Vastaus:** 0.300

**Tilanteet:**

- laatikko: A box of mass $m={{m}}\,\text{kg}$ is pulled horizontally on a floor with a force $F={{F}}\,\text{N}$. The box moves at a constant velocity, and $g={{g}}\,\text{m/s}^2$.
- palikka: A wooden block of mass $m={{m}}\,\text{kg}$ is pulled horizontally on a table with a spring balance with a force $F={{F}}\,\text{N}$. The block moves at a constant velocity, and $g={{g}}\,\text{m/s}^2$.
- arkku: A chest of mass $m={{m}}\,\text{kg}$ is pulled horizontally on a storeroom floor with a force $F={{F}}\,\text{N}$. The chest moves at a constant velocity, and $g={{g}}\,\text{m/s}^2$.

**Kysymys:** How large is the coefficient of sliding friction $\mu$?

**Ratkaisu:**

1. **Given and asked.** Given: $m={{m}}\,\text{kg}$, $F={{F}}\,\text{N}$, $g={{g}}\,\text{m/s}^2$. Asked: the coefficient of sliding friction $\mu$.
2. **Principle.** In uniform motion the net force is zero. So the sliding friction $F_\mu$ equals the pull $F$, and the normal force $N$ equals the weight $mg$.
3. **Formula.** $F_\mu=\mu N$, which gives $\mu=\dfrac{F_\mu}{N}=\dfrac{F}{mg}$.
4. **Conversions.** None needed: the units are newton, kilogram and $\text{m/s}^2$.
5. **Substitution.** $\mu=\dfrac{ {{F}}\,\text{N} }{ {{m}}\,\text{kg}\cdot {{g}}\,\text{m/s}^2 }$
6. **Answer.** $\mu={{a}}$. The coefficient of friction has no unit. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** On ordinary surfaces the coefficient of sliding friction is usually below 1, so the pull is smaller than the weight.

### Virhepalautteet

- `kk-massa`: You divided the force by the mass. The coefficient of friction is the ratio of the friction force to the normal force. On a horizontal surface the normal force is as large as the weight $mg$, which is in newtons.
- `kk-nurin`: You divided the normal force by the friction force. The coefficient of friction is the friction force divided by the normal force.

## Speed from conservation of energy (`fy4-r-energianopeus`)

### Variantti `heitto`

**Esimerkki:** A ball is thrown horizontally from a balcony with speed $v_0=5.00\,\text{m/s}$. The starting height is $h=4.00\,\text{m}$ above the ground, and $g=9.81\,\text{m/s}^2$. Air resistance is ignored. What is the speed just before it hits?

**Vastaus:** 10.2 m/s

**Tilanteet:**

- parveke: A ball is thrown horizontally from a balcony with speed $v_0={{v0}}\,\text{m/s}$. The starting height is $h={{h}}\,\text{m}$ above the ground, and $g={{g}}\,\text{m/s}^2$. Air resistance is ignored.
- silta: A stone is thrown horizontally from a bridge with speed $v_0={{v0}}\,\text{m/s}$. The bridge is $h={{h}}\,\text{m}$ above the water, and $g={{g}}\,\text{m/s}^2$. Air resistance is ignored.
- kallio: A diver jumps horizontally off a cliff with speed $v_0={{v0}}\,\text{m/s}$. The cliff is $h={{h}}\,\text{m}$ above the water, and $g={{g}}\,\text{m/s}^2$. Air resistance is ignored.

**Kysymys:** What is the speed just before it hits?

**Ratkaisu:**

1. **Given and asked.** Given: $v_0={{v0}}\,\text{m/s}$, $h={{h}}\,\text{m}$, $g={{g}}\,\text{m/s}^2$. Asked: the speed $v$ at the bottom.
2. **Principle.** With no air resistance the mechanical energy is conserved: the kinetic and potential energy at the start add up to the kinetic energy at the end. The zero level is at the final height.
3. **Formula.** $\dfrac12mv_0^2+mgh=\dfrac12mv^2$; the mass cancels and $v=\sqrt{v_0^2+2gh}$.
4. **Conversions.** None needed: the values are in SI units.
5. **Substitution.** $v_0^2=({{v0}}\,\text{m/s})^2$ and $2gh=2\cdot {{g}}\,\text{m/s}^2\cdot {{h}}\,\text{m}$, so $v=\sqrt{v_0^2+2gh}$.
6. **Answer.** $v={{a}}\,\text{m/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The final speed is larger than the initial speed but smaller than $v_0+\sqrt{2gh}$.

### Variantti `levosta`

**Esimerkki:** A sledge starts from rest at the top of an icy hill. The height of the hill is $h=5.00\,\text{m}$, and $g=9.81\,\text{m/s}^2$. There is no friction or air resistance. What is the speed at the bottom?

**Vastaus:** 9.90 m/s

**Tilanteet:**

- kelkka: A sledge starts from rest at the top of an icy hill. The height of the hill is $h={{h}}\,\text{m}$, and $g={{g}}\,\text{m/s}^2$. There is no friction or air resistance.
- liukumaki: A swimmer starts from rest at the top of a water slide. The bottom is $h={{h}}\,\text{m}$ lower, and $g={{g}}\,\text{m/s}^2$. There is no friction or air resistance.
- pallo: A ball is dropped from rest from a height of $h={{h}}\,\text{m}$, and $g={{g}}\,\text{m/s}^2$. Air resistance is ignored.

**Kysymys:** What is the speed at the bottom?

**Ratkaisu:**

1. **Given and asked.** Given: $h={{h}}\,\text{m}$, $g={{g}}\,\text{m/s}^2$, initial speed $v_0=0$. Asked: the speed $v$ at the bottom.
2. **Principle.** There is no friction or air resistance, so the mechanical energy is conserved: the potential energy at the start turns into kinetic energy. The zero level is at the final height.
3. **Formula.** $mgh=\dfrac12mv^2$; the mass cancels and $v=\sqrt{2gh}$.
4. **Conversions.** None needed: the values are in SI units.
5. **Substitution.** $v=\sqrt{2\cdot {{g}}\,\text{m/s}^2\cdot {{h}}\,\text{m}}$
6. **Answer.** $v={{a}}\,\text{m/s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The speed grows with the height but not in direct proportion: four times the height gives twice the speed.

### Virhepalautteet

- `en-summa`: You added the speeds directly. It is the energies that add, and in them the speeds are squared: $v=\sqrt{v_0^2+2gh}$.
- `en-ei-v0`: You left out the initial speed. The object already has kinetic energy when it starts: $v=\sqrt{v_0^2+2gh}$.
- `en-ei-juurta`: You forgot the square root. The equation gives $v^2$, and the speed is its square root.
- `el-kaksi`: The factor 2 is missing. In $mgh=\dfrac12mv^2$ the one half moves to the other side as a factor of 2.
- `el-ei-juurta`: You forgot the square root. The equation gives $v^2$, and the speed is its square root.

## Distance in accelerating motion (`fy4-r-kiihtyva-matka`)

### Variantti `alkunopeus`

![A sketch in (t, v) axes: the velocity grows in a straight line from v₀ to v during the time t. The area under the line is shaded.](../../../assets/pics/fy4/rutiini-matka.webp)

**Kuvan vaihtoehtoinen teksti:** A sketch in (t, v) axes: the velocity grows in a straight line from v₀ to v during the time t. The area under the line is shaded.

**Esimerkki:** A car is moving at $4.00\,\text{m/s}$ and accelerates uniformly with acceleration $1.50\,\text{m/s}^2$ for a time of $6.00\,\text{s}$. How far does it travel in this time?

**Vastaus:** 51.0 m

**Tilanteet:**

- auto: A car is moving at ${{v0}}\,\text{m/s}$ and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ for a time of ${{t}}\,\text{s}$.
- pyora: A cyclist is moving at ${{v0}}\,\text{m/s}$ and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ for a time of ${{t}}\,\text{s}$.
- raitiovaunu: A tram is moving at ${{v0}}\,\text{m/s}$ and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ for a time of ${{t}}\,\text{s}$.

**Kysymys:** How far does it travel in this time?

**Ratkaisu:**

1. **Given and asked.** Given: the initial velocity $v_0={{v0}}\,\text{m/s}$, the acceleration $a={{acc}}\,\text{m/s}^2$ and the time $t={{t}}\,\text{s}$. Asked: the distance $s$.
2. **Principle.** In uniformly accelerated motion the distance is the area under the $(t, v)$ graph: the rectangle of the initial velocity and the triangle of the velocity increase.
3. **Formula.** $s=v_0t+\dfrac{1}{2}at^2$
4. **Conversions.** None needed: the values are already in $\text{m/s}$, $\text{m/s}^2$ and $\text{s}$.
5. **Substitution.** $s={{v0}}\,\text{m/s}\cdot {{t}}\,\text{s}+\dfrac{1}{2}\cdot {{acc}}\,\text{m/s}^2\cdot({{t}}\,\text{s})^2$
6. **Answer.** $s={{a}}\,\text{m}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** An accelerating body gets farther than one that keeps its initial velocity, so the result must be larger than $v_0t$.

### Variantti `levosta`

**Esimerkki:** A car starts from rest and accelerates uniformly with acceleration $2.00\,\text{m/s}^2$ for a time of $5.00\,\text{s}$. How far does it travel in this time?

**Vastaus:** 25.0 m

**Tilanteet:**

- auto: A car starts from rest and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ for a time of ${{t}}\,\text{s}$.
- pyora: A cyclist starts from rest and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ for a time of ${{t}}\,\text{s}$.
- kelkka: A sledge starts from rest on a hill and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ for a time of ${{t}}\,\text{s}$.

**Kysymys:** How far does it travel in this time?

**Ratkaisu:**

1. **Given and asked.** Given: the initial velocity $v_0=0$, the acceleration $a={{acc}}\,\text{m/s}^2$ and the time $t={{t}}\,\text{s}$. Asked: the distance $s$.
2. **Principle.** The body starts from rest, so its initial velocity is zero. The distance is the area of the triangle under the $(t, v)$ graph.
3. **Formula.** $s=v_0t+\dfrac{1}{2}at^2=\dfrac{1}{2}at^2$
4. **Conversions.** None needed: the values are already in $\text{m/s}^2$ and $\text{s}$.
5. **Substitution.** $s=\dfrac{1}{2}\cdot {{acc}}\,\text{m/s}^2\cdot({{t}}\,\text{s})^2$
6. **Answer.** $s={{a}}\,\text{m}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The distance is half of what the body would travel if it moved all the time at its final velocity $at$.

### Variantti `aika`

**Esimerkki:** A car starts from rest and accelerates uniformly with acceleration $2.50\,\text{m/s}^2$ over a distance of $45.0\,\text{m}$. How long does this distance take?

**Vastaus:** 6.00 s

**Tilanteet:**

- auto: A car starts from rest and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ over a distance of ${{s}}\,\text{m}$.
- pyora: A cyclist starts from rest and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ over a distance of ${{s}}\,\text{m}$.
- kelkka: A sledge starts from rest on a hill and accelerates uniformly with acceleration ${{acc}}\,\text{m/s}^2$ over a distance of ${{s}}\,\text{m}$.

**Kysymys:** How long does this distance take?

**Ratkaisu:**

1. **Given and asked.** Given: the initial velocity $v_0=0$, the acceleration $a={{acc}}\,\text{m/s}^2$ and the distance $s={{s}}\,\text{m}$. Asked: the time $t$.
2. **Principle.** The body starts from rest, so the distance is the area of the triangle under the $(t, v)$ graph. The time is solved from this equation.
3. **Formula.** $s=\dfrac{1}{2}at^2$, which gives $t=\sqrt{\dfrac{2s}{a}}$.
4. **Conversions.** None needed: the values are already in $\text{m}$ and $\text{m/s}^2$.
5. **Substitution.** $t=\sqrt{\dfrac{2\cdot {{s}}\,\text{m}}{ {{acc}}\,\text{m/s}^2 }}$
6. **Answer.** $t={{a}}\,\text{s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** Putting the result into $\dfrac12at^2$ gives back the given distance. A longer distance takes longer.

### Virhepalautteet

- `km-puoli`: The factor one half is missing. The area of the accelerating part is a triangle, so take half of it: $\dfrac{1}{2}at^2$.
- `km-nelio`: The time was not squared. The accelerating term is $\dfrac{1}{2}at^2$: the velocity increase $at$ is multiplied by the time once more.
- `km-v0`: The initial velocity is missing. The body already has a velocity at the start, so the distance also includes the rectangle $v_0t$.
- `kl-puoli`: The factor one half is missing. The distance from rest is the area of a triangle, so take half of it: $\dfrac{1}{2}at^2$.
- `kl-nelio`: The time was not squared. The distance is $\dfrac{1}{2}at^2$, where the time is to the second power.
- `ka-juuri`: The square root is missing. The equation gives $t^2$, and the time is its square root.
- `ka-kaksi`: The factor 2 is missing. From $s=\dfrac12at^2$ you get $t^2=\dfrac{2s}{a}$.

## Velocity from a (t, x) graph (`fy4-r-kuvaajanopeus`)

### Variantti `paikka`

![A (t, x) graph with two straight lines. Cart A starts at 0 m at time 0 s and is at 60 m at time 10 s. Cart B starts at 40 m and is at 20 m at time 10 s.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, x) graph with two straight lines. Cart A starts at 0 m at time 0 s and is at 60 m at time 10 s. Cart B starts at 40 m and is at 20 m at time 10 s.

**Esimerkki:** The figure shows the $(t, x)$ graph of two carts. Cart A keeps the same velocity after the figure ends. Where is cart A at time $t=15.0\,\text{s}$?

**Vastaus:** 90.0 m

**Tilanteet:**

- *: The figure shows the $(t, x)$ graph of two carts. Cart A keeps the same velocity after the figure ends.

**Kysymys:** Where is cart A at time $t={{t}}\,\text{s}$?

**Ratkaisu:**

1. **Given and asked.** Given: the graph and the time $t={{t}}\,\text{s}$. Asked: the position $x$ of cart A at that time.
2. **Principle.** Cart A moves uniformly, because its graph is a straight line. The slope of the line is the cart's velocity, and the cart starts at the origin.
3. **Formula.** $v=\dfrac{\Delta x}{\Delta t}$ and $x=vt$.
4. **Conversions.** None needed. Read the points $(0\,\text{s};\,0\,\text{m})$ and $(10\,\text{s};\,60\,\text{m})$ from the graph, so $v=\dfrac{60\,\text{m}}{10\,\text{s}}=6.0\,\text{m/s}$.
5. **Substitution.** $x=vt=6.0\,\text{m/s}\cdot {{t}}\,\text{s}$
6. **Answer.** $x={{a}}\,\text{m}$. The graph readings are taken as exact, so the answer has as many significant figures as the time, {{sn}}.
7. **Reasonableness.** At $10\,\text{s}$ the cart is at $60\,\text{m}$, and later it is farther from the origin. The result is larger than this.

### Variantti `hetki`

![A (t, x) graph with two straight lines. Cart A starts at 0 m at time 0 s and is at 60 m at time 10 s. Cart B starts at 40 m and is at 20 m at time 10 s.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, x) graph with two straight lines. Cart A starts at 0 m at time 0 s and is at 60 m at time 10 s. Cart B starts at 40 m and is at 20 m at time 10 s.

**Esimerkki:** The figure shows the $(t, x)$ graph of two carts. Cart B keeps the same velocity after the figure ends. At what time is cart B at the position $x=10.0\,\text{m}$?

**Vastaus:** 15.0 s

**Tilanteet:**

- *: The figure shows the $(t, x)$ graph of two carts. Cart B keeps the same velocity after the figure ends.

**Kysymys:** At what time is cart B at the position $x={{x}}\,\text{m}$?

**Ratkaisu:**

1. **Given and asked.** Given: the graph and the position $x={{x}}\,\text{m}$. Asked: the time $t$ at which cart B is there.
2. **Principle.** Cart B moves uniformly, because its graph is a straight line. It starts at the position $x_0$ and moves towards the origin, so its position decreases.
3. **Formula.** $x=x_0-vt$, which gives $t=\dfrac{x_0-x}{v}$.
4. **Conversions.** None needed. Read $x_0=40\,\text{m}$ and the point $(10\,\text{s};\,20\,\text{m})$ from the graph, so the speed of B is $v=\dfrac{40\,\text{m}-20\,\text{m}}{10\,\text{s}}=2.0\,\text{m/s}$.
5. **Substitution.** $t=\dfrac{40\,\text{m}-{{x}}\,\text{m}}{2.0\,\text{m/s}}$
6. **Answer.** $t={{a}}\,\text{s}$. The graph readings are taken as exact, so the answer has {{sn}} significant figures, like the given position.
7. **Reasonableness.** At $10\,\text{s}$ the cart is at $20\,\text{m}$. The asked position is closer to the origin, so the time is later than $10\,\text{s}$.

### Variantti `paikka2`

![A (t, x) graph with two straight lines. Cart A starts at 10 m at time 0 s and is at 50 m at time 10 s. Cart B starts at 70 m and is at 40 m at time 10 s.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja2.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, x) graph with two straight lines. Cart A starts at 10 m at time 0 s and is at 50 m at time 10 s. Cart B starts at 70 m and is at 40 m at time 10 s.

**Esimerkki:** The figure shows the $(t, x)$ graph of two carts. Cart A keeps the same velocity after the figure ends. Where is cart A at time $t=15.0\,\text{s}$?

**Vastaus:** 70.0 m

**Tilanteet:**

- *: The figure shows the $(t, x)$ graph of two carts. Cart A keeps the same velocity after the figure ends.

**Kysymys:** Where is cart A at time $t={{t}}\,\text{s}$?

**Ratkaisu:**

1. **Given and asked.** Given: the graph and the time $t={{t}}\,\text{s}$. Asked: the position $x$ of cart A at that time.
2. **Principle.** Cart A moves uniformly, because its graph is a straight line. The slope of the line is the cart's velocity, and the cart starts at the position $x_0=10\,\text{m}$.
3. **Formula.** $v=\dfrac{\Delta x}{\Delta t}$ and $x=x_0+vt$.
4. **Conversions.** None needed. Read the points $(0\,\text{s};\,10\,\text{m})$ and $(10\,\text{s};\,50\,\text{m})$ from the graph, so $v=\dfrac{50\,\text{m}-10\,\text{m}}{10\,\text{s}}=4.0\,\text{m/s}$.
5. **Substitution.** $x=10\,\text{m}+4.0\,\text{m/s}\cdot {{t}}\,\text{s}$
6. **Answer.** $x={{a}}\,\text{m}$. The graph readings are taken as exact, so the answer has as many significant figures as the time, {{sn}}.
7. **Reasonableness.** At $10\,\text{s}$ the cart is at $50\,\text{m}$, and later it is farther from the origin. The result is larger than this.

### Variantti `hetki2`

![A (t, x) graph with two straight lines. Cart A starts at 10 m at time 0 s and is at 50 m at time 10 s. Cart B starts at 70 m and is at 40 m at time 10 s.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja2.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, x) graph with two straight lines. Cart A starts at 10 m at time 0 s and is at 50 m at time 10 s. Cart B starts at 70 m and is at 40 m at time 10 s.

**Esimerkki:** The figure shows the $(t, x)$ graph of two carts. Cart B keeps the same velocity after the figure ends. At what time is cart B at the position $x=10.0\,\text{m}$?

**Vastaus:** 20.0 s

**Tilanteet:**

- *: The figure shows the $(t, x)$ graph of two carts. Cart B keeps the same velocity after the figure ends.

**Kysymys:** At what time is cart B at the position $x={{x}}\,\text{m}$?

**Ratkaisu:**

1. **Given and asked.** Given: the graph and the position $x={{x}}\,\text{m}$. Asked: the time $t$ at which cart B is there.
2. **Principle.** Cart B moves uniformly, because its graph is a straight line. It starts at the position $x_0$ and moves towards the origin, so its position decreases.
3. **Formula.** $x=x_0-vt$, which gives $t=\dfrac{x_0-x}{v}$.
4. **Conversions.** None needed. Read $x_0=70\,\text{m}$ and the point $(10\,\text{s};\,40\,\text{m})$ from the graph, so the speed of B is $v=\dfrac{70\,\text{m}-40\,\text{m}}{10\,\text{s}}=3.0\,\text{m/s}$.
5. **Substitution.** $t=\dfrac{70\,\text{m}-{{x}}\,\text{m}}{3.0\,\text{m/s}}$
6. **Answer.** $t={{a}}\,\text{s}$. The graph readings are taken as exact, so the answer has {{sn}} significant figures, like the given position.
7. **Reasonableness.** At $10\,\text{s}$ the cart is at $40\,\text{m}$. The asked position is closer to the origin, so the time is later than $10\,\text{s}$.

### Variantti `paikka3`

![A (t, x) graph with two straight lines. Cart A starts at 20 m at time 0 s and is at 100 m at time 10 s. Cart B starts at 100 m and is at 30 m at time 10 s.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja3.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, x) graph with two straight lines. Cart A starts at 20 m at time 0 s and is at 100 m at time 10 s. Cart B starts at 100 m and is at 30 m at time 10 s.

**Esimerkki:** The figure shows the $(t, x)$ graph of two carts. Cart A keeps the same velocity after the figure ends. Where is cart A at time $t=15.0\,\text{s}$?

**Vastaus:** 140 m

**Tilanteet:**

- *: The figure shows the $(t, x)$ graph of two carts. Cart A keeps the same velocity after the figure ends.

**Kysymys:** Where is cart A at time $t={{t}}\,\text{s}$?

**Ratkaisu:**

1. **Given and asked.** Given: the graph and the time $t={{t}}\,\text{s}$. Asked: the position $x$ of cart A at that time.
2. **Principle.** Cart A moves uniformly, because its graph is a straight line. The slope of the line is the cart's velocity, and the cart starts at the position $x_0=20\,\text{m}$.
3. **Formula.** $v=\dfrac{\Delta x}{\Delta t}$ and $x=x_0+vt$.
4. **Conversions.** None needed. Read the points $(0\,\text{s};\,20\,\text{m})$ and $(10\,\text{s};\,100\,\text{m})$ from the graph, so $v=\dfrac{100\,\text{m}-20\,\text{m}}{10\,\text{s}}=8.0\,\text{m/s}$.
5. **Substitution.** $x=20\,\text{m}+8.0\,\text{m/s}\cdot {{t}}\,\text{s}$
6. **Answer.** $x={{a}}\,\text{m}$. The graph readings are taken as exact, so the answer has as many significant figures as the time, {{sn}}.
7. **Reasonableness.** At $10\,\text{s}$ the cart is at $100\,\text{m}$, and later it is farther from the origin. The result is larger than this.

### Variantti `hetki3`

![A (t, x) graph with two straight lines. Cart A starts at 20 m at time 0 s and is at 100 m at time 10 s. Cart B starts at 100 m and is at 30 m at time 10 s.](../../../assets/pics/fy4/rutiini-nopeuskuvaaja3.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, x) graph with two straight lines. Cart A starts at 20 m at time 0 s and is at 100 m at time 10 s. Cart B starts at 100 m and is at 30 m at time 10 s.

**Esimerkki:** The figure shows the $(t, x)$ graph of two carts. Cart B keeps the same velocity after the figure ends. At what time is cart B at the position $x=10.0\,\text{m}$?

**Vastaus:** 12.9 s

**Tilanteet:**

- *: The figure shows the $(t, x)$ graph of two carts. Cart B keeps the same velocity after the figure ends.

**Kysymys:** At what time is cart B at the position $x={{x}}\,\text{m}$?

**Ratkaisu:**

1. **Given and asked.** Given: the graph and the position $x={{x}}\,\text{m}$. Asked: the time $t$ at which cart B is there.
2. **Principle.** Cart B moves uniformly, because its graph is a straight line. It starts at the position $x_0$ and moves towards the origin, so its position decreases.
3. **Formula.** $x=x_0-vt$, which gives $t=\dfrac{x_0-x}{v}$.
4. **Conversions.** None needed. Read $x_0=100\,\text{m}$ and the point $(10\,\text{s};\,30\,\text{m})$ from the graph, so the speed of B is $v=\dfrac{100\,\text{m}-30\,\text{m}}{10\,\text{s}}=7.0\,\text{m/s}$.
5. **Substitution.** $t=\dfrac{100\,\text{m}-{{x}}\,\text{m}}{7.0\,\text{m/s}}$
6. **Answer.** $t={{a}}\,\text{s}$. The graph readings are taken as exact, so the answer has {{sn}} significant figures, like the given position.
7. **Reasonableness.** At $10\,\text{s}$ the cart is at $30\,\text{m}$. The asked position is closer to the origin, so the time is later than $10\,\text{s}$.

### Virhepalautteet

- `kv-ruutu`: You read the height of one grid square as the velocity. The velocity is the slope $v=\Delta x/\Delta t$: read two points and divide the change of position by the change of time.
- `kv-loppupiste`: This is the position at the last time shown in the figure. The cart keeps moving in the same way, so continue the line to the asked time.
- `kv-alkupaikka`: You divided the position by the speed. That works only if the body starts at the origin. Cart B starts at $x_0$, so take it into account in $x=x_0-vt$.
- `kv-ruutunopeus`: You read the height of one grid square as the speed. The speed comes from the slope of the line: the change of position between two points divided by the change of time.
- `kv-merkki`: You added the start position and the position. Cart B moves towards the origin, so its position decreases: the distance travelled is the difference of the start position and the current position.
- `kv-ei-alkupaikkaa`: The start position is missing. Cart A does not start at the origin, so the position is $x=x_0+vt$.
- `kv-suhde`: You divided the position by the time. That gives the velocity only if the body starts at the origin. Calculate the velocity from the change of position between two points.

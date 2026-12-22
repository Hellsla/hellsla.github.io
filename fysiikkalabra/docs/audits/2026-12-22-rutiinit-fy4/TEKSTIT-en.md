# FY4:n rutiinipohjat: kaikki tekstit (englanti)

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

### Virhepalautteet

- `kv-ruutu`: You read the height of one grid square as the velocity. The velocity is the slope $v=\Delta x/\Delta t$: read two points and divide the change of position by the change of time.
- `kv-loppupiste`: This is the position at the last time shown in the figure. The cart keeps moving in the same way, so continue the line to the asked time.
- `kv-alkupaikka`: You divided the position by the speed. That works only if the body starts at the origin. Cart B starts at $x_0$, so take it into account in $x=x_0-vt$.
- `kv-ruutunopeus`: You read the height of one grid square as the speed. The speed comes from the slope of the line: the change of position between two points divided by the change of time.
- `kv-merkki`: You added the start position and the position. Cart B moves towards the origin, so its position decreases: the distance travelled is the difference of the start position and the current position.

## Two bodies meeting (`fy4-r-kohtaaminen`)

### Variantti `kohti`

**Esimerkki:** On a straight running track two runners are $120\,\text{m}$ apart. They start at the same time and run towards each other with speeds $5.00\,\text{m/s}$ and $3.00\,\text{m/s}$. How long does it take until they meet?

**Vastaus:** 15.0 s

**Tilanteet:**

- juoksijat: On a straight running track two runners are ${{d}}\,\text{m}$ apart. They start at the same time and run towards each other with speeds ${{v1}}\,\text{m/s}$ and ${{v2}}\,\text{m/s}$.
- pyorailijat: On a straight cycle path two cyclists are ${{d}}\,\text{m}$ apart. They start at the same time and ride towards each other with speeds ${{v1}}\,\text{m/s}$ and ${{v2}}\,\text{m/s}$.
- veneet: On a calm lake two racing rowing boats are ${{d}}\,\text{m}$ apart. They start at the same time and row towards each other with speeds ${{v1}}\,\text{m/s}$ and ${{v2}}\,\text{m/s}$.

**Kysymys:** How long does it take until they meet?

**Ratkaisu:**

1. **Given and asked.** Given: the separation $d={{d}}\,\text{m}$ and the speeds $v_1={{v1}}\,\text{m/s}$ and $v_2={{v2}}\,\text{m/s}$. Asked: the time $t$.
2. **Principle.** The bodies meet when they are at the same position at the same time. Put the origin at the start of the first one and take the positive direction towards the other.
3. **Formula.** $x_1=v_1t$ and $x_2=d-v_2t$. At the meeting $x_1=x_2$, so $v_1t=d-v_2t$, which gives $t=\dfrac{d}{v_1+v_2}$.
4. **Conversions.** None needed: the units are $\text{m}$ and $\text{m/s}$.
5. **Substitution.** $t=\dfrac{{{d}}\,\text{m}}{{{v1}}\,\text{m/s}+{{v2}}\,\text{m/s}}$
6. **Answer.** $t={{a}}\,\text{s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** When the bodies move towards each other, the separation shrinks by the sum of the speeds every second, so the time is shorter than if only one of them moved.

### Variantti `saavutus`

**Esimerkki:** On a straight running track the faster runner is $120\,\text{m}$ behind the slower one. Both run in the same direction: the faster one with speed $5.00\,\text{m/s}$ and the slower one with speed $3.00\,\text{m/s}$. How long does it take the faster one to catch up with the slower one?

**Vastaus:** 60.0 s

**Tilanteet:**

- juoksijat: On a straight running track the faster runner is ${{d}}\,\text{m}$ behind the slower one. Both run in the same direction: the faster one with speed ${{v1}}\,\text{m/s}$ and the slower one with speed ${{v2}}\,\text{m/s}$.
- pyorailijat: On a straight road the faster cyclist is ${{d}}\,\text{m}$ behind the slower one. Both ride in the same direction: the faster one with speed ${{v1}}\,\text{m/s}$ and the slower one with speed ${{v2}}\,\text{m/s}$.
- veneet: On a calm lake the faster boat is ${{d}}\,\text{m}$ behind the slower one. Both move in the same direction: the faster one with speed ${{v1}}\,\text{m/s}$ and the slower one with speed ${{v2}}\,\text{m/s}$.

**Kysymys:** How long does it take the faster one to catch up with the slower one?

**Ratkaisu:**

1. **Given and asked.** Given: the separation $d={{d}}\,\text{m}$ and the speeds $v_1={{v1}}\,\text{m/s}$ and $v_2={{v2}}\,\text{m/s}$. Asked: the time $t$.
2. **Principle.** The one behind catches up with the one ahead when they are at the same position at the same time. Put the origin at the start of the one behind and take the positive direction along the motion.
3. **Formula.** $x_1=v_1t$ and $x_2=d+v_2t$. At the moment of catching up $x_1=x_2$, so $v_1t=d+v_2t$, which gives $t=\dfrac{d}{v_1-v_2}$.
4. **Conversions.** None needed: the units are $\text{m}$ and $\text{m/s}$.
5. **Substitution.** $t=\dfrac{{{d}}\,\text{m}}{{{v1}}\,\text{m/s}-{{v2}}\,\text{m/s}}$
6. **Answer.** $t={{a}}\,\text{s}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The separation shrinks only by the difference of the speeds every second, so catching up takes longer than covering the distance $d$ at the faster speed.

### Virhepalautteet

- `ko-vahennys`: You subtracted the speeds. When the bodies move towards each other, both motions shorten the separation, so the speeds are added.
- `ko-yksinopeus`: You used only one speed. The other body moves too, so its speed has to be included.
- `sa-summa`: You added the speeds. When both move in the same direction, the one ahead runs away, so the separation shrinks only by the difference of the speeds.
- `sa-yksinopeus`: You used only the faster speed. The one ahead keeps moving forward all the time, so its speed has to be included.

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

### Virhepalautteet

- `km-puoli`: The factor one half is missing. The area of the accelerating part is a triangle, so take half of it: $\dfrac{1}{2}at^2$.
- `km-nelio`: The time was not squared. The accelerating term is $\dfrac{1}{2}at^2$: the velocity increase $at$ is multiplied by the time once more.
- `km-v0`: The initial velocity is missing. The body already has a velocity at the start, so the distance also includes the rectangle $v_0t$.
- `kl-puoli`: The factor one half is missing. The distance from rest is the area of a triangle, so take half of it: $\dfrac{1}{2}at^2$.
- `kl-nelio`: The time was not squared. The distance is $\dfrac{1}{2}at^2$, where the time is to the second power.

## Connected bodies (`fy4-r-kytketyt`)

### Variantti `kytketyt-a`

![A cart of mass m1 is on a table, and a string tied to it runs over a pulley to a hanging weight of mass m2. Next to it are free-body diagrams: the cart (normal force N, weight G1, tension T1) and the weight (tension T2 upwards, weight G2 downwards).](../../../assets/pics/fy4/rutiini-kytketyt.webp)

**Kuvan vaihtoehtoinen teksti:** A cart of mass m1 is on a table, and a string tied to it runs over a pulley to a hanging weight of mass m2. Next to it are free-body diagrams: the cart (normal force N, weight G1, tension T1) and the weight (tension T2 upwards, weight G2 downwards).

**Esimerkki:** A string is tied to a light cart on a table (mass $m_1=$ $0.800\,\text{kg}$). The string runs over a pulley to a hanging weight of mass $m_2=$ $0.200\,\text{kg}$. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g=9.81\,\text{m/s}^{2}$. What is the acceleration of the cart?

**Vastaus:** 1.96 m/s²

**Tilanteet:**

- pieni: A string is tied to a light cart on a table (mass $m_1=$ ${{m1}}\,\text{kg}$). The string runs over a pulley to a hanging weight of mass $m_2=$ ${{m2}}\,\text{kg}$. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g={{g}}\,\text{m/s}^{2}$.
- kuormattu: A loaded cart of mass $m_1=$ ${{m1}}\,\text{kg}$ is on a table. A string runs from it over a pulley to a hanging weight of mass $m_2=$ ${{m2}}\,\text{kg}$. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g={{g}}\,\text{m/s}^{2}$.
- mittaus: In a physics measurement, a cart (mass $m_1=$ ${{m1}}\,\text{kg}$) moves on a table while a hanging weight (mass $m_2=$ ${{m2}}\,\text{kg}$) pulls it with a string that runs over a pulley. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** What is the acceleration of the cart?

**Ratkaisu:**

1. **Given and asked.** Given: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the acceleration $a$.
2. **Principle.** The string does not stretch, so the bodies have the same acceleration $a$. The string and the pulley are light, so the tension force $T$ is the same at both ends of the string. For each one, write the equation of motion $\Sigma F=ma$ from Newton's second law.
3. **Formula.** Cart and weight: $T=m_1a$ and $m_2g-T=m_2a$. Adding the equations cancels $T$: $m_2g=(m_1+m_2)a$, so $a=\dfrac{m_2g}{m_1+m_2}$.
4. **Conversions.** None needed: the masses are in kilograms.
5. **Substitution.** $a=\dfrac{ {{m2}}\,\text{kg}\cdot{{g}}\,\text{m/s}^{2} }{ {{m1}}\,\text{kg}+{{m2}}\,\text{kg} }$
6. **Answer.** $a={{a}}\,\text{m/s}^{2}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness check.** The acceleration is smaller than $g$, because the weight of the hanging mass also accelerates the cart.

### Variantti `kytketyt-t`

![A cart of mass m1 is on a table, and a string tied to it runs over a pulley to a hanging weight of mass m2. Next to it are free-body diagrams: the cart (normal force N, weight G1, tension T1) and the weight (tension T2 upwards, weight G2 downwards).](../../../assets/pics/fy4/rutiini-kytketyt.webp)

**Kuvan vaihtoehtoinen teksti:** A cart of mass m1 is on a table, and a string tied to it runs over a pulley to a hanging weight of mass m2. Next to it are free-body diagrams: the cart (normal force N, weight G1, tension T1) and the weight (tension T2 upwards, weight G2 downwards).

**Esimerkki:** A string is tied to a light cart on a table (mass $m_1=$ $0.800\,\text{kg}$). The string runs over a pulley to a hanging weight of mass $m_2=$ $0.200\,\text{kg}$. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g=9.81\,\text{m/s}^{2}$. What is the tension force in the string?

**Vastaus:** 1.57 N

**Tilanteet:**

- pieni: A string is tied to a light cart on a table (mass $m_1=$ ${{m1}}\,\text{kg}$). The string runs over a pulley to a hanging weight of mass $m_2=$ ${{m2}}\,\text{kg}$. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g={{g}}\,\text{m/s}^{2}$.
- kuormattu: A loaded cart of mass $m_1=$ ${{m1}}\,\text{kg}$ is on a table. A string runs from it over a pulley to a hanging weight of mass $m_2=$ ${{m2}}\,\text{kg}$. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g={{g}}\,\text{m/s}^{2}$.
- mittaus: In a physics measurement, a cart (mass $m_1=$ ${{m1}}\,\text{kg}$) moves on a table while a hanging weight (mass $m_2=$ ${{m2}}\,\text{kg}$) pulls it with a string that runs over a pulley. There is no friction or air resistance, the string is light and does not stretch, the pulley is light and $g={{g}}\,\text{m/s}^{2}$.

**Kysymys:** What is the tension force in the string?

**Ratkaisu:**

1. **Given and asked.** Given: $m_1={{m1}}\,\text{kg}$, $m_2={{m2}}\,\text{kg}$, $g={{g}}\,\text{m/s}^{2}$. Asked: the tension force $T$ in the string.
2. **Principle.** The string does not stretch, so the bodies have the same acceleration $a$. The string and the pulley are light, so the tension force $T$ is the same at both ends of the string. For each one, write the equation of motion $\Sigma F=ma$.
3. **Formula.** Cart and weight: $T=m_1a$ and $m_2g-T=m_2a$. Adding them gives $a=\dfrac{m_2g}{m_1+m_2}$, and from the cart's equation $T=m_1a=\dfrac{m_1m_2g}{m_1+m_2}$.
4. **Conversions.** None needed: the masses are in kilograms.
5. **Substitution.** $T=\dfrac{ {{m1}}\cdot{{m2}}\cdot{{g}} }{ {{m1}}+{{m2}} }\,\dfrac{\text{kg}\cdot\text{m}}{\text{s}^{2}}$
6. **Answer.** $T={{a}}\,\text{N}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness check.** The tension force is smaller than the weight $m_2g$ of the hanging mass, because the mass accelerates downwards.

### Virhepalautteet

- `kytketyt-a-vain-karry`: You divided by the mass of the cart only. The weight of the hanging mass accelerates both the cart and the hanging mass, so the denominator is the total mass $m_1+m_2$.
- `kytketyt-a-karryn-paino`: You used the weight of the cart as the driving force. The cart's weight and the support force of the table cancel each other; only the weight $m_2g$ of the hanging mass accelerates the bodies.
- `kytketyt-t-punnuksen-paino`: The tension force is not the weight of the hanging mass. The mass accelerates downwards, so the string holds it with a force smaller than its weight. Calculate the force from the equation of motion.
- `kytketyt-t-vaara-massa`: You multiplied the acceleration by the hanging mass. The only horizontal force on the cart is the tension force, so the cart's equation of motion uses the cart's mass: $T=m_1a$.

## Recoil (`fy4-r-rekyyli`)

### Variantti `rekyyli-v`

**Esimerkki:** Two carts at rest are pushed apart by a compressed spring on a horizontal track. The mass of cart 1 is $0.600\,\text{kg}$ and the mass of cart 2 is $0.400\,\text{kg}$. Cart 1 gets a speed of $1.50\,\text{m/s}$. Friction is ignored. What speed does cart 2 get?

**Vastaus:** 2.25 m/s

**Tilanteet:**

- jousi: Two carts at rest are pushed apart by a compressed spring on a horizontal track. The mass of cart 1 is ${{m1}}\,\text{kg}$ and the mass of cart 2 is ${{m2}}\,\text{kg}$. Cart 1 gets a speed of ${{v1}}\,\text{m/s}$. Friction is ignored.
- magneetit: Two small carts have magnets that repel each other. The carts are held on a horizontal track facing each other and then released. The mass of cart 1 is ${{m1}}\,\text{kg}$, the mass of cart 2 is ${{m2}}\,\text{kg}$, and cart 1 gets a speed of ${{v1}}\,\text{m/s}$. Friction is ignored.
- liukurit: On an air track, two glider carts at rest are pushed apart by a spring. The mass of cart 1 is ${{m1}}\,\text{kg}$ and the mass of cart 2 is ${{m2}}\,\text{kg}$. Cart 1 gets a speed of ${{v1}}\,\text{m/s}$. There is no friction.

**Kysymys:** What speed does cart 2 get?

**Ratkaisu:**

1. **Given and asked.** Given: $m_1={{m1}}\,\text{kg}$, $v_1={{v1}}\,\text{m/s}$, $m_2={{m2}}\,\text{kg}$. Asked: the speed $v_2$ of cart 2.
2. **Principle.** The sum of the external forces is zero horizontally, so momentum is conserved. At the start the carts are at rest and the total momentum is zero.
3. **Formula.** Take the direction of cart 1 as positive: $0=m_1v_1-m_2v_2$, so $v_2=\dfrac{m_1v_1}{m_2}$.
4. **Conversions.** None needed: the masses are in kilograms and the speed is in $\text{m/s}$.
5. **Substitution.** $v_2=\dfrac{ {{m1}}\,\text{kg}\cdot{{v1}}\,\text{m/s} }{ {{m2}}\,\text{kg} }$
6. **Answer.** $v_2={{a}}\,\text{m/s}$, in the direction opposite to cart 1. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness check.** The momenta are equal in magnitude, $m_2v_2=m_1v_1$: the lighter cart gets the greater speed.

### Virhepalautteet

- `rekyyli-v-kaanteinen`: The ratio of the masses is the wrong way round. The momenta are equal in magnitude, $m_1v_1=m_2v_2$, so the heavier cart moves more slowly.
- `rekyyli-v-sama`: You gave both carts the same speed. The masses differ, so it is the momentum $mv$ that is conserved, not the speed.
- `rekyyli-v-yhteismassa`: You divided by the total mass. The carts do not move together but separate: each has its own mass and its own speed, and $m_1v_1=m_2v_2$.

## Floating (`fy4-r-kelluminen`)

### Variantti `kelluminen-upos`

![An object floats partly submerged in a container of water. Dimension lines mark the volume V of the whole object and the volume of the submerged part. Next to it is a free-body diagram: the buoyant force upwards and the weight downwards.](../../../assets/pics/fy4/rutiini-kelluminen.en.webp)

**Kuvan vaihtoehtoinen teksti:** An object floats partly submerged in a container of water. Dimension lines mark the volume V of the whole object and the volume of the submerged part. Next to it is a free-body diagram: the buoyant force upwards and the weight downwards.

**Esimerkki:** A wooden block floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). Its volume is $2.40\,\text{dm}^{3}$ and its density is $650\,\text{kg/m}^{3}$. What volume of the object is below the surface?

**Vastaus:** 1.56 dm³

**Tilanteet:**

- puupalikka: A wooden block floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). Its volume is ${{V}}\,\text{dm}^{3}$ and its density is ${{r}}\,\text{kg/m}^{3}$.
- muovi: A plastic object floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). Its volume is ${{V}}\,\text{dm}^{3}$ and its density is ${{r}}\,\text{kg/m}^{3}$.
- polli: A log floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). Its volume is ${{V}}\,\text{dm}^{3}$ and its density is ${{r}}\,\text{kg/m}^{3}$.

**Kysymys:** What volume of the object is below the surface?

**Ratkaisu:**

1. **Given and asked.** Given: $V={{V}}\,\text{dm}^{3}$, $\rho={{r}}\,\text{kg/m}^{3}$, $\rho_\text{water}=1.00\cdot10^{3}\,\text{kg/m}^{3}$. Asked: the submerged volume $V_\text{sub}$.
2. **Principle.** A floating object is in equilibrium, $\Sigma\overline{F}=\overline{0}$: the buoyant force and the weight are equal. By Archimedes' principle, the buoyant force is the weight of the displaced water.
3. **Formula.** $F_\text{buoyancy}=G$, that is $\rho_\text{water}V_\text{sub}g=\rho Vg$. Cancelling $g$ gives $V_\text{sub}=\dfrac{\rho}{\rho_\text{water}}\,V$.
4. **Conversions.** None needed: the density units cancel, so the volume comes out in $\text{dm}^{3}$.
5. **Substitution.** $V_\text{sub}=\dfrac{ {{r}}\,\text{kg/m}^{3} }{1.00\cdot10^{3}\,\text{kg/m}^{3}}\cdot{{V}}\,\text{dm}^{3}$
6. **Answer.** $V_\text{sub}={{a}}\,\text{dm}^{3}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness check.** The density of the object is smaller than that of water, so the submerged volume $V_\text{sub}$ is smaller than the whole volume $V$.

### Variantti `kelluminen-koko`

![An object floats partly submerged in a container of water. Dimension lines mark the volume V of the whole object and the volume of the submerged part. Next to it is a free-body diagram: the buoyant force upwards and the weight downwards.](../../../assets/pics/fy4/rutiini-kelluminen.en.webp)

**Kuvan vaihtoehtoinen teksti:** An object floats partly submerged in a container of water. Dimension lines mark the volume V of the whole object and the volume of the submerged part. Next to it is a free-body diagram: the buoyant force upwards and the weight downwards.

**Esimerkki:** A wooden block of density $650\,\text{kg/m}^{3}$ floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). The volume of its part below the surface is $1.56\,\text{dm}^{3}$. What is the volume of the whole object?

**Vastaus:** 2.40 dm³

**Tilanteet:**

- puupalikka: A wooden block of density ${{r}}\,\text{kg/m}^{3}$ floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). The volume of its part below the surface is ${{vu}}\,\text{dm}^{3}$.
- muovi: A plastic object of density ${{r}}\,\text{kg/m}^{3}$ floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). The volume of its part below the surface is ${{vu}}\,\text{dm}^{3}$.
- polli: A log of density ${{r}}\,\text{kg/m}^{3}$ floats in water (density $1.00\cdot10^{3}\,\text{kg/m}^{3}$). The volume of its part below the surface is ${{vu}}\,\text{dm}^{3}$.

**Kysymys:** What is the volume of the whole object?

**Ratkaisu:**

1. **Given and asked.** Given: $V_\text{sub}={{vu}}\,\text{dm}^{3}$, $\rho={{r}}\,\text{kg/m}^{3}$, $\rho_\text{water}=1.00\cdot10^{3}\,\text{kg/m}^{3}$. Asked: the whole volume $V$.
2. **Principle.** A floating object is in equilibrium, $\Sigma\overline{F}=\overline{0}$: the buoyant force and the weight are equal. By Archimedes' principle, the buoyant force is the weight of the displaced water.
3. **Formula.** $F_\text{buoyancy}=G$, that is $\rho_\text{water}V_\text{sub}g=\rho Vg$. Cancelling $g$ gives $V=\dfrac{\rho_\text{water}}{\rho}\,V_\text{sub}$.
4. **Conversions.** None needed: the density units cancel, so the volume comes out in $\text{dm}^{3}$.
5. **Substitution.** $V=\dfrac{1.00\cdot10^{3}\,\text{kg/m}^{3}}{ {{r}}\,\text{kg/m}^{3} }\cdot{{vu}}\,\text{dm}^{3}$
6. **Answer.** $V={{a}}\,\text{dm}^{3}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness check.** The density of the object is smaller than that of water, so the submerged volume $V_\text{sub}$ is smaller than the whole volume $V$.

### Virhepalautteet

- `kelluminen-upos-pinnan-yla`: You calculated the part above the surface. The submerged fraction of the volume is $\rho/\rho_\text{water}$.
- `kelluminen-upos-kaanteinen`: The ratio of the densities is the wrong way round: no more than the whole object can be submerged. The fraction is $\rho/\rho_\text{water}$.
- `kelluminen-koko-kaanteinen`: The ratio of the densities is the wrong way round. The whole object is larger than its submerged part, so divide the submerged volume by the fraction $\rho/\rho_\text{water}$.
- `kelluminen-koko-pinnan-yla`: You used the fraction above the surface, $1-\rho/\rho_\text{water}$. The submerged fraction is $\rho/\rho_\text{water}$.

## Mechanical energy lost (`fy4-r-energiahavio`)

### Variantti `havio-j`

![Energy bar diagram without numbers: at the start only the potential energy bar, then the negative work W of the resistive forces, and at the end only the kinetic energy bar, which is lower than the initial bar by the amount of W.](../../../assets/pics/fy4/rutiini-energiahavio.en.webp)

**Kuvan vaihtoehtoinen teksti:** Energy bar diagram without numbers: at the start only the potential energy bar, then the negative work W of the resistive forces, and at the end only the kinetic energy bar, which is lower than the initial bar by the amount of W.

**Esimerkki:** A child with a mass of $27.0\,\text{kg}$ starts from rest at the top of a slide and slides $2.00\,\text{m}$ down in the vertical direction. At the bottom the speed is $4.00\,\text{m/s}$. Use $g=9.81\,\text{m/s}^2$. How much mechanical energy is converted into other forms of energy on the way down? Give the answer in $\text{J}$.

**Vastaus:** 314 J

**Tilanteet:**

- liukumaki: A child with a mass of ${{m}}\,\text{kg}$ starts from rest at the top of a slide and slides ${{h}}\,\text{m}$ down in the vertical direction. At the bottom the speed is ${{v}}\,\text{m/s}$. Use $g={{g}}\,\text{m/s}^2$.
- kelkka: A sledder and sled have a combined mass of ${{m}}\,\text{kg}$. They start from rest and slide down a slope with a height difference of ${{h}}\,\text{m}$, reaching a speed of ${{v}}\,\text{m/s}$. Use $g={{g}}\,\text{m/s}^2$.
- rullalauta: A skateboarder with a total mass of ${{m}}\,\text{kg}$ starts from rest at the top of a ramp and rolls ${{h}}\,\text{m}$ down in the vertical direction. At the bottom the speed is ${{v}}\,\text{m/s}$. Use $g={{g}}\,\text{m/s}^2$.

**Kysymys:** How much mechanical energy is converted into other forms of energy on the way down? Give the answer in $\text{J}$.

**Ratkaisu:**

1. **Given and asked.** Given: $m={{m}}\,\text{kg}$, $h={{h}}\,\text{m}$, $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^2$, initial speed zero. Asked: the lost mechanical energy $|W|$ in $\text{J}$.
2. **Principle.** Choose the zero level at the bottom. At the start there is only potential energy and at the end only kinetic energy. The resistive forces do negative work $W$, so the mechanical energy decreases by $|W|$: it becomes internal energy, which is transferred to the surroundings as heat.
3. **Formula.** $mgh+W=\tfrac12mv^2$, so $|W|=mgh-\tfrac12mv^2$
4. **Conversions.** Not needed: all values are in SI units.
5. **Substitution.** $E_\text{p}={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$ and $E_\text{k}=\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2$, so $|W|=E_\text{p}-E_\text{k}$.
6. **Answer.** $|W|={{a}}\,\text{J}$. The mass, height and speed have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The lost energy and the kinetic energy add up to the initial potential energy: ${{a}}\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$.

### Variantti `havio-kj`

![Energy bar diagram without numbers: at the start only the potential energy bar, then the negative work W of the resistive forces, and at the end only the kinetic energy bar, which is lower than the initial bar by the amount of W.](../../../assets/pics/fy4/rutiini-energiahavio.en.webp)

**Kuvan vaihtoehtoinen teksti:** Energy bar diagram without numbers: at the start only the potential energy bar, then the negative work W of the resistive forces, and at the end only the kinetic energy bar, which is lower than the initial bar by the amount of W.

**Esimerkki:** A skier with a mass of $55.0\,\text{kg}$, equipment included, starts from rest and skis down a slope with a height difference of $4.00\,\text{m}$. At the bottom the speed is $7.00\,\text{m/s}$. Use $g=9.81\,\text{m/s}^2$. How much mechanical energy is converted into other forms of energy on the way down? Give the answer in $\text{kJ}$.

**Vastaus:** 0.811 kJ

**Tilanteet:**

- laskija: A skier with a mass of ${{m}}\,\text{kg}$, equipment included, starts from rest and skis down a slope with a height difference of ${{h}}\,\text{m}$. At the bottom the speed is ${{v}}\,\text{m/s}$. Use $g={{g}}\,\text{m/s}^2$.
- pulkka: A toboggan and rider have a combined mass of ${{m}}\,\text{kg}$. They start from rest and slide down a snowy hill with a height difference of ${{h}}\,\text{m}$, reaching a speed of ${{v}}\,\text{m/s}$. Use $g={{g}}\,\text{m/s}^2$.
- pyora: A cyclist and bicycle have a combined mass of ${{m}}\,\text{kg}$. Starting from rest, the cyclist rolls downhill without pedalling. The height difference is ${{h}}\,\text{m}$ and the speed at the bottom is ${{v}}\,\text{m/s}$. Use $g={{g}}\,\text{m/s}^2$.

**Kysymys:** How much mechanical energy is converted into other forms of energy on the way down? Give the answer in $\text{kJ}$.

**Ratkaisu:**

1. **Given and asked.** Given: $m={{m}}\,\text{kg}$, $h={{h}}\,\text{m}$, $v={{v}}\,\text{m/s}$, $g={{g}}\,\text{m/s}^2$, initial speed zero. Asked: the lost mechanical energy $|W|$ in $\text{kJ}$.
2. **Principle.** Choose the zero level at the bottom. At the start there is only potential energy and at the end only kinetic energy. The resistive forces do negative work $W$, so the mechanical energy decreases by $|W|$: it becomes internal energy, which is transferred to the surroundings as heat.
3. **Formula.** $mgh+W=\tfrac12mv^2$, so $|W|=mgh-\tfrac12mv^2$
4. **Conversions.** The result is converted to kilojoules: $1\,\text{kJ}=1000\,\text{J}$.
5. **Substitution.** $E_\text{p}={{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$ and $E_\text{k}=\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2$, so $|W|=E_\text{p}-E_\text{k}$.
6. **Answer.** $|W|={{a}}\,\text{kJ}$. The mass, height and speed have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The lost energy and the kinetic energy add up to the initial potential energy: ${{a}}\cdot1000\,\text{J}+\tfrac12\cdot{{m}}\,\text{kg}\cdot({{v}}\,\text{m/s})^2\approx{{m}}\,\text{kg}\cdot{{g}}\,\text{m/s}^2\cdot{{h}}\,\text{m}$.

### Virhepalautteet

- `havio-j-potentiaali`: This is the potential energy at the start. Part of it is still there as kinetic energy at the bottom: the loss is the initial potential energy minus the final kinetic energy.
- `havio-j-liike`: This is the kinetic energy at the end. The question asks for the energy lost on the way: compare the kinetic energy with the initial potential energy $mgh$.
- `havio-j-summa`: The energies have been added. The loss is a difference: initial mechanical energy minus final mechanical energy.
- `havio-j-ei-nelio`: The speed has not been squared. Kinetic energy is $E_\text{k}=\tfrac12mv^2$.
- `havio-kj-potentiaali`: This is the potential energy at the start. Part of it is still there as kinetic energy at the bottom: the loss is the initial potential energy minus the final kinetic energy.
- `havio-kj-liike`: This is the kinetic energy at the end. The question asks for the energy lost on the way: compare the kinetic energy with the initial potential energy $mgh$.
- `havio-kj-summa`: The energies have been added. The loss is a difference: initial mechanical energy minus final mechanical energy.
- `havio-kj-ei-nelio`: The speed has not been squared. Kinetic energy is $E_\text{k}=\tfrac12mv^2$.
- `havio-kj-ei-kj`: The result is in joules. For kilojoules divide by 1000: $1\,\text{kJ}=1000\,\text{J}$.

## Impulse and average force (`fy4-r-impulssi`)

### Variantti `voima`

![A ball before and after hitting a wall: it first moves towards the wall and then away from it. The momentum arrow p after the bounce is shorter than the arrow p₀ before it.](../../../assets/pics/fy4/rutiini-impulssi.en.webp)

**Kuvan vaihtoehtoinen teksti:** A ball before and after hitting a wall: it first moves towards the wall and then away from it. The momentum arrow p after the bounce is shorter than the arrow p₀ before it.

**Esimerkki:** A football with a mass of $0.430\,\text{kg}$ hits a wall horizontally at $12.0\,\text{m/s}$ and bounces straight back at $8.00\,\text{m/s}$. The contact lasts $0.0150\,\text{s}$. What is the magnitude of the average force that the wall exerts on the ball? Give the answer in $\text{N}$.

**Vastaus:** 573 N

**Tilanteet:**

- jalkapallo: A football with a mass of ${{m}}\,\text{kg}$ hits a wall horizontally at ${{v1}}\,\text{m/s}$ and bounces straight back at ${{v2}}\,\text{m/s}$. The contact lasts ${{dt}}\,\text{s}$.
- kasipallo: A player throws a handball with a mass of ${{m}}\,\text{kg}$ against a wall. The ball hits the wall horizontally at ${{v1}}\,\text{m/s}$ and returns in the opposite direction at ${{v2}}\,\text{m/s}$. The contact time is ${{dt}}\,\text{s}$.
- koripallo: A basketball with a mass of ${{m}}\,\text{kg}$ is passed horizontally against a wall at ${{v1}}\,\text{m/s}$. It bounces straight back at ${{v2}}\,\text{m/s}$ and touches the wall for ${{dt}}\,\text{s}$.
- kumipallo: A rubber ball with a mass of ${{m}}\,\text{kg}$ hits a wall horizontally at ${{v1}}\,\text{m/s}$ and bounces back at ${{v2}}\,\text{m/s}$. The collision lasts ${{dt}}\,\text{s}$.

**Kysymys:** What is the magnitude of the average force that the wall exerts on the ball? Give the answer in $\text{N}$.

**Ratkaisu:**

1. **Given and asked.** Given: $m={{m}}\,\text{kg}$, speed towards the wall $v_1={{v1}}\,\text{m/s}$, speed away from it $v_2={{v2}}\,\text{m/s}$, $\Delta t={{dt}}\,\text{s}$. Asked: the average force $F$.
2. **Principle.** By the impulse–momentum theorem the impulse of the wall's force equals the change in the ball's momentum. Take the direction away from the wall as positive: the velocity changes from $-v_1$ to $+v_2$.
3. **Formula.** $F\Delta t=mv_2-(-mv_1)$, so $F=\dfrac{m(v_1+v_2)}{\Delta t}$
4. **Conversions.** Not needed: all values are in SI units.
5. **Substitution.** $F=\dfrac{ {{m}}\,\text{kg}\cdot({{v1}}+{{v2}})\,\text{m/s} }{ {{dt}}\,\text{s} }$
6. **Answer.** $F={{a}}\,\text{N}$, directed away from the wall. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The impulse matches the change in momentum: ${{a}}\,\text{N}\cdot{{dt}}\,\text{s}\approx{{m}}\,\text{kg}\cdot({{v1}}+{{v2}})\,\text{m/s}$.

### Virhepalautteet

- `vahennetty`: The speeds have been subtracted. The direction of motion reverses, so the velocities have opposite signs and the magnitude of the change in momentum is $m(v_1+v_2)$.
- `vain-tulonopeus`: The rebound is missing. The ball does not just stop: the wall also has to give it the momentum $mv_2$ away from the wall.
- `ei-aikaa`: This is the change in momentum (the impulse), not the force. The average force is $F=\Delta p/\Delta t$.

## Stopping distance (`fy4-r-pysahtymismatka`)

### Variantti `matka`

![A (t, v) graph without numbers: the speed stays constant during the reaction time and then decreases uniformly to zero. The area under the graph is divided into the reaction distance and the braking distance.](../../../assets/pics/fy4/rutiini-pysahtyminen.webp)

**Kuvan vaihtoehtoinen teksti:** A (t, v) graph without numbers: the speed stays constant during the reaction time and then decreases uniformly to zero. The area under the graph is divided into the reaction distance and the braking distance.

**Esimerkki:** A car travels at $80.0\,\text{km/h}$ when the driver sees an obstacle. The reaction time is $1.00\,\text{s}$, after which the car brakes with a constant deceleration of $7.00\,\text{m/s}^2$. How long is the stopping distance? Give the answer in $\text{m}$.

**Vastaus:** 57.5 m

**Tilanteet:**

- auto: A car travels at ${{v}}\,\text{km/h}$ when the driver sees an obstacle. The reaction time is ${{tr}}\,\text{s}$, after which the car brakes with a constant deceleration of ${{d}}\,\text{m/s}^2$.
- mopo: A moped travels at ${{v}}\,\text{km/h}$. A ball rolls onto the road, and the rider reacts after ${{tr}}\,\text{s}$. The deceleration during braking is ${{d}}\,\text{m/s}^2$.
- moottoripyora: A motorcyclist rides at ${{v}}\,\text{km/h}$ and notices an elk on the road. The reaction time is ${{tr}}\,\text{s}$ and the braking deceleration ${{d}}\,\text{m/s}^2$.
- linja-auto: A bus travels at ${{v}}\,\text{km/h}$ when the traffic ahead stops. The driver's reaction time is ${{tr}}\,\text{s}$ and the bus then decelerates at ${{d}}\,\text{m/s}^2$.

**Kysymys:** How long is the stopping distance? Give the answer in $\text{m}$.

**Ratkaisu:**

1. **Given and asked.** Given: initial speed $v_0={{v}}\,\text{km/h}$, reaction time $t_\text{r}={{tr}}\,\text{s}$, deceleration $a={{d}}\,\text{m/s}^2$. Asked: the stopping distance $s$.
2. **Principle.** During the reaction time the speed is constant, and during braking it decreases uniformly to zero. The stopping distance is the reaction distance plus the braking distance (the two areas in the $(t,v)$ graph).
3. **Formula.** $s=s_\text{r}+s_\text{j}=v_0t_\text{r}+\dfrac{v_0^2}{2a}$
4. **Conversions.** The speed is in $\text{km/h}$: $v_0=\dfrac{ {{v}} }{3.6}\,\text{m/s}$.
5. **Substitution.** $s=\dfrac{ {{v}} }{3.6}\,\text{m/s}\cdot{{tr}}\,\text{s}+\dfrac{\left(\dfrac{ {{v}} }{3.6}\,\text{m/s}\right)^2}{2\cdot{{d}}\,\text{m/s}^2}$
6. **Answer.** $s={{a}}\,\text{m}$. The given values have {{sn}} significant figures, so the answer has {{sn}}.
7. **Reasonableness.** The braking part fits uniformly decelerated motion: $2a\left(s-v_0t_\text{r}\right)\approx v_0^2$, and the stopping distance is longer than the reaction distance $v_0t_\text{r}$ alone.

### Virhepalautteet

- `ei-muunnosta`: The speed is still in $\text{km/h}$. Convert it first: $1\,\text{km/h}=\dfrac{1}{3.6}\,\text{m/s}$.
- `vain-jarrutus`: The reaction distance is missing. Before braking starts, the vehicle travels $v_0t_\text{r}$ at its initial speed.
- `vain-reaktio`: The braking distance is missing. After the reaction time the vehicle still travels $\dfrac{v_0^2}{2a}$ while slowing down.
- `ei-puolta`: The factor 2 is missing from the braking distance. It is $\dfrac{v_0^2}{2a}$, because the average speed during braking is $\dfrac{v_0}{2}$.

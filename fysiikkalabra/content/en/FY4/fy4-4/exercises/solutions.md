## fy4-4-L1-01
**Given:** $m = 2.5\,\text{kg}$, net force $\Sigma F = 6.0\,\text{N}$ horizontally
**Find:** the acceleration $a$ in $\text{m/s}^2$
**Principle:** By Newton's second law the net force determines the acceleration: $\Sigma F = ma$. The net force is given directly, so the forces do not need to be added.
**Formula:** $\Sigma F = ma$, so $a = \dfrac{\Sigma F}{m}$
**Conversions:** The quantities are in SI units, and $\tfrac{\text{N}}{\text{kg}} = \tfrac{\text{m}}{\text{s}^2}$, so no conversions are needed.
**Substitution:** $a = \dfrac{6.0\,\text{N}}{2.5\,\text{kg}} = 2.4\,\text{m/s}^2$
**Answer:** $2.4\,\text{m/s}^2$ in the direction of the net force, two significant figures like the data $6.0\,\text{N}$ and $2.5\,\text{kg}$.
**Reasonableness:** The net force has a little more than twice as many newtons as the mass has kilograms, so the acceleration is a little over $2\,\text{m/s}^2$. The speed of the toy car increases by $2.4\,\text{m/s}$ every second, which fits a brisk push.

## fy4-4-L1-02
**Given:** total mass $m = 80\,\text{kg}$, acceleration $a = 1.5\,\text{m/s}^2$
**Find:** the net force $\Sigma F$ in $\text{N}$
**Principle:** Newton's second law: the acceleration is produced by the net force, and $\Sigma F = ma$. The cyclist and the bicycle are treated as one object because they move together.
**Formula:** $\Sigma F = ma$
**Conversions:** The quantities are in SI units, and $\text{kg}\cdot\tfrac{\text{m}}{\text{s}^2} = \text{N}$, so no conversions are needed.
**Substitution:** $\Sigma F = 80\,\text{kg}\cdot 1.5\,\text{m/s}^2 = 120\,\text{N}$
**Answer:** $120\,\text{N}$ or $1.2\cdot 10^{2}\,\text{N}$ in the direction of motion, two significant figures like the mass $80\,\text{kg}$ and the acceleration $1.5\,\text{m/s}^2$.
**Reasonableness:** The net force is about one sixth of the weight of the cyclist and the bicycle, $80\,\text{kg}\cdot 9.81\,\text{m/s}^2 \approx 785\,\text{N}$, so the acceleration is about one sixth of the free-fall acceleration, $1.5\,\text{m/s}^2$. The net force is what is left when the resistive forces are subtracted from the force of the road on the tyre.

## fy4-4-L1-03
**Given:** net force $\Sigma F = 45\,\text{N}$, acceleration $a = 3.0\,\text{m/s}^2$
**Find:** the mass $m$ in $\text{kg}$
**Principle:** By Newton's second law $\Sigma F = ma$. When the net force and the acceleration are known, the mass is obtained by solving the law for the mass: the mass tells how much force is needed for a given acceleration.
**Formula:** $\Sigma F = ma$, so $m = \dfrac{\Sigma F}{a}$
**Conversions:** The quantities are in SI units, and $\dfrac{\text{N}}{\text{m/s}^2} = \dfrac{\text{kg}\cdot\text{m/s}^2}{\text{m/s}^2} = \text{kg}$, so no conversions are needed.
**Substitution:** $m = \dfrac{45\,\text{N}}{3.0\,\text{m/s}^2} = 15\,\text{kg}$
**Answer:** $15\,\text{kg}$, two significant figures like the data $45\,\text{N}$ and $3.0\,\text{m/s}^2$.
**Reasonableness:** Check by multiplying: $15\,\text{kg}\cdot 3.0\,\text{m/s}^2 = 45\,\text{N}$, which is the given net force. The unit comes out as kilograms, as it must for a mass.

## fy4-4-L1-04
**Given:** $m = 12\,\text{kg}$, pulling force $F = 38\,\text{N}$ horizontally, friction force $F_\mu = 20\,\text{N}$
**Find:** the acceleration $a$ of the box in $\text{m/s}^2$
**Principle:** By Newton's second law the acceleration is determined by the net force, not by the pulling force alone. In the vertical direction the box does not accelerate, so the vertical forces cancel and the net force is horizontal.
**Free-body diagram:** The box as a rectangle, the positive direction the direction of the pull. The weight $\overline{G}$ points down from the centre and the normal force $\overline{N}$ from the floor points up from the bottom surface, equally long.

The pulling force $\overline{F}$ points forward and the friction force $\overline{F}_\mu$ from the floor points backward from the back corner of the bottom surface, shorter than the pulling force.
```voimakuvio
pinta 0
G 117,72
N 117,72
F 38 oikea
F_mu 20 vasen
a oikea
```
**Formula:** Newton's second law is $\Sigma F = ma$. In the horizontal direction the net force is $\Sigma F = F - F_\mu$, so $F - F_\mu = ma$ and $a = \dfrac{F - F_\mu}{m}$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $a = \dfrac{38\,\text{N} - 20\,\text{N}}{12\,\text{kg}} = \dfrac{18\,\text{N}}{12\,\text{kg}} = 1.5\,\text{m/s}^2$
**Answer:** $1.5\,\text{m/s}^2$ in the direction of the pull, two significant figures like the data.
**Reasonableness:** Without friction the acceleration would be $38\,\text{N} : 12\,\text{kg} \approx 3.2\,\text{m/s}^2$. Friction takes more than half of the pulling force, so the acceleration is less than half of that, as it should be.

## fy4-4-L1-05
**Given:** $m = 8.0\,\text{kg}$, the bucket rises at constant velocity; $g = 9.81\,\text{m/s}^2$
**Find:** the tension $T$ in the rope in $\text{N}$
**Principle:** In uniform motion the acceleration is zero, so by Newton's second law the net force is zero even though the bucket is moving.
**Free-body diagram:** The bucket as a rectangle, the positive direction up. The tension $\overline{T}$ of the rope points up from the top surface and the weight $\overline{G}$ points down from the centre, equally long. The velocity is not drawn as a force.
```voimakuvio
T 78,48 ylös
G 78,48
a 0
```
**Formula:** Newton's second law is $\Sigma F = ma$, and in uniform motion $a = 0$, so $\Sigma F = 0$. The net force is $\Sigma F = T - G$ and the weight is $G = mg$, so $T - mg = 0$ and $T = mg$
**Conversions:** The mass is in kilograms, so no conversions are needed.
**Substitution:** $T = 8.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 78.48\,\text{N}$
**Answer:** $78\,\text{N}$, two significant figures like the mass $8.0\,\text{kg}$.
**Reasonableness:** The weight of one kilogram is about $10\,\text{N}$, so the weight of an eight-kilogram bucket is about $80\,\text{N}$. The rope supports the whole weight and no more, because moving upward at constant velocity does not require a net force.

## fy4-4-L2-01
**Given:** $m = 1200\,\text{kg}$, initial velocity $v_0 = 0$, final velocity $v = 90\,\text{km/h}$, time $\Delta t = 10\,\text{s}$, uniform acceleration
**Find:** the net force $\Sigma F$ in $\text{N}$
**Principle:** The velocity of the car increases steadily, so its acceleration is constant and is obtained from the change in velocity. By Newton's second law the net force is the mass times the acceleration.
**Formula:** $a = \dfrac{v - v_0}{\Delta t}$ and $\Sigma F = ma$, so $\Sigma F = \dfrac{m(v - v_0)}{\Delta t}$
**Conversions:** $90\,\text{km/h} = 90 : 3.6\,\text{m/s} = 25\,\text{m/s}$
**Substitution:** $\Sigma F = \dfrac{1200\,\text{kg}\cdot(25\,\text{m/s} - 0)}{10\,\text{s}} = 1200\,\text{kg}\cdot 2.5\,\text{m/s}^2 = 3000\,\text{N}$
**Answer:** $3000\,\text{N}$ or $3.0\,\text{kN}$ in the direction of motion, two significant figures like the time $10\,\text{s}$ and the velocity $90\,\text{km/h}$.
**Reasonableness:** An acceleration of $2.5\,\text{m/s}^2$ is a brisk acceleration for an ordinary passenger car. The net force is about a quarter of the weight of the car, $$\begin{aligned} &1200\,\text{kg}\cdot 9.81\,\text{m/s}^2 \\ &\approx 12\,\text{kN} \end{aligned}$$, just as the acceleration is about a quarter of the free-fall acceleration.

## fy4-4-L2-02
**Given:** $m = 900\,\text{kg}$, downward acceleration $a = 1.5\,\text{m/s}^2$; $g = 9.81\,\text{m/s}^2$
**Find:** the tension $T$ in the supporting rope in $\text{N}$
**Principle:** The elevator accelerates downward, so by Newton's second law the net force points down and equals $ma$. The weight is therefore greater than the force of the rope.
**Free-body diagram:** The elevator car with its passengers as a rectangle, the positive direction down, the direction of the acceleration. The weight $\overline{G}$ points down from the centre and the tension $\overline{T}$ of the rope points up from the top surface, shorter than the weight. The acceleration is marked separately, not as a force.
```voimakuvio
G 8829
T 7479 ylös
a alas
```
**Formula:** Newton's second law is $\Sigma F = ma$. With down as the positive direction the net force is $\Sigma F = G - T$ and the weight is $G = mg$, so $mg - T = ma$ and $T = m(g - a)$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $T = 900\,\text{kg}\cdot(9.81\,\text{m/s}^2 - 1.5\,\text{m/s}^2) = 900\,\text{kg}\cdot 8.31\,\text{m/s}^2 = 7479\,\text{N}$
**Answer:** $7500\,\text{N}$ or $7.5\,\text{kN}$, two significant figures like the acceleration $1.5\,\text{m/s}^2$.
**Reasonableness:** The weight of the elevator is $$\begin{aligned} &900\,\text{kg}\cdot 9.81\,\text{m/s}^2 \\ &\approx 8.8\,\text{kN} \end{aligned}$$. The force of the rope is $ma = 1.35\,\text{kN}$ smaller than this, so that the net force points down. When an elevator starts to go down, a passenger feels lighter for a moment.

## fy4-4-L2-03
**Given:** $m = 120\,\text{kg}$, downward velocity $v_0 = 2.0\,\text{m/s}$, final velocity $v = 0$, time $\Delta t = 2.0\,\text{s}$, uniform slowing down; $g = 9.81\,\text{m/s}^2$
**Find:** the tension $T$ in the rope in $\text{N}$
**Principle:** The load moves down but slows down, so its acceleration points up. By Newton's second law the net force points in the direction of the acceleration, that is up, so the force of the rope is greater than the weight.
**Free-body diagram:** The load as a rectangle, the positive direction up. The tension $\overline{T}$ of the rope points up from the top surface, longer than the weight, and the weight $\overline{G}$ points down from the centre. The downward velocity and the upward acceleration are marked separately next to the diagram.
```voimakuvio
T 1297,2 ylös
G 1177,2
a ylös
v alas
```
**Formula:** The magnitude of the acceleration is $a = \dfrac{|v - v_0|}{\Delta t}$ upward. Newton's second law is $\Sigma F = ma$. With up as the positive direction the net force is $\Sigma F = T - G$ and the weight is $G = mg$, so $T - mg = ma$ and $T = m(g + a)$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $a = \dfrac{2.0\,\text{m/s}}{2.0\,\text{s}} = 1.0\,\text{m/s}^2$ and $T = 120\,\text{kg}\cdot(9.81\,\text{m/s}^2 + 1.0\,\text{m/s}^2) = 120\,\text{kg}\cdot 10.81\,\text{m/s}^2 = 1297.2\,\text{N}$
**Answer:** $1300\,\text{N}$ or $1.3\,\text{kN}$, two significant figures like the velocity $2.0\,\text{m/s}$ and the time $2.0\,\text{s}$.
**Reasonableness:** The weight of the load is $$\begin{aligned} &120\,\text{kg}\cdot 9.81\,\text{m/s}^2 \\ &\approx 1.18\,\text{kN} \end{aligned}$$. The force of the rope is $ma = 120\,\text{N}$ greater than this, so that the net force points up and stops the downward-moving load. If the rope held up only the weight, the load would keep going down at constant velocity.

## fy4-4-L2-04
**Given:** $m = 30\,\text{kg}$, forces $F_\text{a} = 60\,\text{N}$ and $F_\text{b} = 45\,\text{N}$ horizontally in opposite directions, no friction
**Find:** the acceleration $a$ of the cart in $\text{m/s}^2$
**Principle:** The acceleration is determined by the net force. Forces in opposite directions are subtracted from each other, and in the vertical direction the weight and the normal force from the ground cancel.
**Free-body diagram:** The cart as a rectangle, the positive direction the direction of the greater pull. The weight $\overline{G}$ points down from the centre and the normal force $\overline{N}$ points up from the bottom surface, equally long. The force of the rope $\overline{F}_\text{a}$ points forward from one side and $\overline{F}_\text{b}$ points backward from the other side, shorter.
```voimakuvio
pinta 0
G 294,3
N 294,3
F_a 60 oikea
F_b 45 vasen
a oikea
```
**Formula:** Newton's second law is $\Sigma F = ma$. The net force of the opposite horizontal forces is $\Sigma F = F_\text{a} - F_\text{b}$, so $F_\text{a} - F_\text{b} = ma$ and $a = \dfrac{F_\text{a} - F_\text{b}}{m}$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $a = \dfrac{60\,\text{N} - 45\,\text{N}}{30\,\text{kg}} = \dfrac{15\,\text{N}}{30\,\text{kg}} = 0.50\,\text{m/s}^2$
**Answer:** $0.50\,\text{m/s}^2$ in the direction of the greater pull, two significant figures like the data.
**Reasonableness:** The cart accelerates in the direction of the stronger puller, as in a tug of war. If both pulled with $60\,\text{N}$, the net force and the acceleration would be zero. The net force $15\,\text{N}$ is much smaller than either pull, so the acceleration is small.

## fy4-4-L3-01
**Given:** mass of the student $m = 60.0\,\text{kg}$, reading of the scale $54.0\,\text{kg}$, so the normal force of the scale is $N = 54.0\,\text{kg}\cdot g$; $g = 9.81\,\text{m/s}^2$
**Find:** the acceleration $a$ of the elevator (and the student) in $\text{m/s}^2$ and its direction
**Principle:** The scale does not measure mass but the normal force with which it pushes on the student. The student accelerates with the elevator, so by Newton's second law the difference between the normal force and the weight is $ma$.
**Free-body diagram:** The student as a rectangle, the positive direction up. The weight $\overline{G}$ points down from the centre and the normal force $\overline{N}$ from the scale points up from the bottom surface. The reading is smaller than the mass, so $\overline{N}$ is shorter than $\overline{G}$ and the net force points down.
```voimakuvio
pinta 0
G 588,6
N 529,74
a alas
```
**Formula:** Newton's second law is $\Sigma F = ma$. With up as the positive direction the net force is $\Sigma F = N - G$ and the weight is $G = mg$, so $N - mg = ma$ and $a = \dfrac{N - mg}{m}$
**Conversions:** The reading of the scale is converted to a force: $N = 54.0\,\text{kg}\cdot 9.81\,\text{m/s}^2 = 529.74\,\text{N}$.
**Substitution:** $a = \dfrac{529.74\,\text{N} - 60.0\,\text{kg}\cdot 9.81\,\text{m/s}^2}{60.0\,\text{kg}} = \dfrac{529.74\,\text{N} - 588.6\,\text{N}}{60.0\,\text{kg}} = -0.981\,\text{m/s}^2$
**Answer:** $0.98\,\text{m/s}^2$ downward, two significant figures, because the difference of the readings, $6.0\,\text{kg}$, is known to two figures.
**Reasonableness:** The scale shows ten percent too little, so the acceleration is a tenth of the free-fall acceleration, $0.1\cdot 9.81\,\text{m/s}^2$. The minus sign means an acceleration downward: the elevator starts moving down. The same reading would also be shown if an elevator moving upward were slowing down.

## fy4-4-L3-02
**Given:** mass of the empty truck $m_1 = 10\,\text{t}$, of the loaded truck $m_2 = 25\,\text{t}$, change in velocity $\Delta v = 36\,\text{km/h}$, time of the empty truck $\Delta t_1 = 8.0\,\text{s}$, the same net force
**Find:** the acceleration time $\Delta t_2$ of the loaded truck in $\text{s}$
**Principle:** The net force is obtained from the acceleration of the empty truck by Newton's second law. The same net force gives a greater mass a smaller acceleration, and with a smaller acceleration the same change in velocity takes longer.
**Formula:** Newton's second law is $\Sigma F = ma$ and the acceleration is $a = \dfrac{\Delta v}{\Delta t}$, so $\Sigma F = m_1 \dfrac{\Delta v}{\Delta t_1}$ and $\Sigma F = m_2 \dfrac{\Delta v}{\Delta t_2}$. From the second, $\Delta t_2 = \dfrac{m_2 \Delta v}{\Sigma F}$
**Conversions:** $36\,\text{km/h} = 36 : 3.6\,\text{m/s} = 10\,\text{m/s}$, $10\,\text{t} = 10\,000\,\text{kg}$ and $25\,\text{t} = 25\,000\,\text{kg}$
**Substitution:** $\Sigma F = 10\,000\,\text{kg}\cdot\dfrac{10\,\text{m/s}}{8.0\,\text{s}} = 12\,500\,\text{N}$ and $\Delta t_2 = \dfrac{25\,000\,\text{kg}\cdot 10\,\text{m/s}}{12\,500\,\text{N}} = 20\,\text{s}$
**Answer:** $20\,\text{s}$, two significant figures like the time $8.0\,\text{s}$.
**Reasonableness:** The mass grows $2.5$ times, so the acceleration becomes $2.5$ times smaller and the time becomes $2.5$ times longer: $2.5\cdot 8.0\,\text{s} = 20\,\text{s}$. This explains why a loaded truck is left behind at the traffic lights.

## fy4-4-L3-03
**Given:** $m = 30\,\text{kg}$, initial velocity $v_0 = 4.0\,\text{m/s}$, final velocity $v = 0$, friction force $F_\mu = 18\,\text{N}$
**Find:** the time $\Delta t$ in $\text{s}$ after which the sled stops
**Principle:** The sled is neither pulled nor pushed, so the only horizontal force is the friction, which points against the motion. The friction is constant, so by Newton's second law the deceleration is constant, and the stopping time follows from the change in velocity.
**Free-body diagram:** The sled and the child as a rectangle, the positive direction the direction of motion. The weight $\overline{G}$ points down from the centre and the normal force $\overline{N}$ from the snow points up from the bottom surface, equally long.

The friction force $\overline{F}_\mu$ from the snow points backward from the back corner of the bottom surface. There is no force pushing forward.
```voimakuvio
pinta 0
G 294,3
N 294,3
F_mu 18 vasen
a vasen
```
**Formula:** Newton's second law is $\Sigma F = ma$, and the net force is the friction $\Sigma F = -F_\mu$. The acceleration is $a = \dfrac{v - v_0}{\Delta t}$, so $-F_\mu = m\dfrac{v - v_0}{\Delta t}$ and $\Delta t = \dfrac{m(v_0 - v)}{F_\mu}$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $\Delta t = \dfrac{30\,\text{kg}\cdot(4.0\,\text{m/s} - 0)}{18\,\text{N}} = \dfrac{120\,\text{kg}\cdot\text{m/s}}{18\,\text{N}} = 6.67\,\text{s}$
**Answer:** $6.7\,\text{s}$, two significant figures like the data $4.0\,\text{m/s}$, $18\,\text{N}$ and $30\,\text{kg}$.
**Reasonableness:** The deceleration is $18\,\text{N} : 30\,\text{kg} = 0.60\,\text{m/s}^2$, so the speed decreases by $0.6\,\text{m/s}$ every second, and losing $4.0\,\text{m/s}$ takes about seven seconds. The sled keeps moving forward the whole time even though the net force points backward: it just slows down.

## fy4-4-L1-06
**Find:** in which direction the net force $\Sigma\overline{F}$ acting on the elevator points when the elevator rises and slows down
**Principle:** By Newton's second law $\Sigma\overline{F} = m\overline{a}$, so the net force always points in the direction of the acceleration. The direction of the acceleration is the direction of the change of velocity: when the speed decreases, the acceleration points against the velocity.
**Model answer:** The correct statement is the one saying that the net force points down, because the speed decreases and the acceleration points down. The elevator is still moving upward, but its speed decreases, so the acceleration and the net force point down.

The force of the rope is then smaller than the weight. The statement that the direction of the velocity decides the direction of the net force confuses velocity and acceleration. The statement about a zero net force would hold only in a steady rise.

The statement that the force of the rope is always greater than the weight holds only when the rise begins.

## fy4-4-L1-07
**Given:** $m = 170\,\text{g}$, $a = 400\,\text{m/s}^2$
**Find:** the net force $\Sigma F$ in $\text{N}$
**Principle:** By Newton's second law the acceleration is produced by the net force: $\Sigma F = ma$. The acceleration and the mass of the puck are known, so the net force is obtained once the mass is first in kilograms.
**Formula:** $\Sigma F = ma$
**Conversions:** $170\,\text{g} = 170 : 1000\,\text{kg} = 0.170\,\text{kg}$
**Substitution:** $\Sigma F = 0.170\,\text{kg}\cdot 400\,\text{m/s}^2 = 68.0\,\text{N}$
**Answer:** $68.0\,\text{N}$ in the direction of motion, three significant figures like the data.
**Reasonableness:** The weight of the puck is $0.170\,\text{kg}\cdot 9.81\,\text{m/s}^2 \approx 1.67\,\text{N}$, so the hit is about $40$ times the weight, since the acceleration is about $40$ times the free-fall acceleration: $400 : 9.81 \approx 41$. A small puck needs a large force because the acceleration is large.

## fy4-4-L1-08
**Given:** $\Sigma F = 0.60\,\text{kN}$, $a = 1.5\,\text{m/s}^2$
**Find:** the mass $m$ in $\text{kg}$
**Principle:** Newton's second law $\Sigma F = ma$ connects the net force, the mass and the acceleration. When two of them are known, the third is obtained by solving the law for it.
**Formula:** $\Sigma F = ma$, so $m = \dfrac{\Sigma F}{a}$
**Conversions:** $0.60\,\text{kN} = 0.60 \cdot 1000\,\text{N} = 600\,\text{N}$
**Substitution:** $m = \dfrac{600\,\text{N}}{1.5\,\text{m/s}^2} = 400\,\text{kg}$
**Answer:** $4.0\cdot 10^{2}\,\text{kg}$ or $400\,\text{kg}$, two significant figures like the data.
**Reasonableness:** Check by multiplying: $400\,\text{kg}\cdot 1.5\,\text{m/s}^2 = 600\,\text{N}$. The mass of a snowmobile is realistically a few hundred kilograms.

## fy4-4-L2-05
**Given:** the points $(F, a)$ of the table, for example $F = 1.00\,\text{N}$ and $a = 2.03\,\text{m/s}^2$; the mass is constant, friction is ignored
**Find:** the mass $m$ of the cart in $\text{kg}$
**Principle:** Friction is small, so the pulling force is the net force, and by Newton's second law $a = \dfrac{1}{m}F$. The acceleration is proportional to the force, so the line of the graph passes through the origin (no force, no acceleration) and its slope is $\dfrac{1}{m}$.
**Reading the graph:** The points are drawn in the $(F, a)$ coordinate system and a straight line through the origin is fitted between the points. From the line we read the point $F = 1.00\,\text{N}$, $a = 2.01\,\text{m/s}^2$. The slope is calculated using the origin and this point, not from two neighbouring measurement points.
**Formula:** Newton's second law is $\Sigma F = ma$, and without friction $\Sigma F = F$, so $a = \dfrac{1}{m}F$. The slope of the line is $k = \dfrac{a}{F} = \dfrac{1}{m}$, so $m = \dfrac{1}{k}$
**Conversions:** The quantities are in SI units, and $\dfrac{\text{m/s}^2}{\text{N}} = \dfrac{1}{\text{kg}}$, so no conversions are needed.
**Substitution:** $k = \dfrac{2.01\,\text{m/s}^2 - 0\,\text{m/s}^2}{1.00\,\text{N} - 0\,\text{N}} = 2.01\,\tfrac{1}{\text{kg}}$ and $m = \dfrac{1}{2.01\,\tfrac{1}{\text{kg}}} = 0.4975\,\text{kg}$
**Answer:** $0.50\,\text{kg}$, two significant figures, because the slope is read from the graph to an accuracy of about two figures.
**Reasonableness:** At the measurement points $a : F$ is $0.41 : 0.20 \approx 2.05\,\tfrac{1}{\text{kg}}$ and $2.03 : 1.00 = 2.03\,\tfrac{1}{\text{kg}}$, so all the ratios are close to $2.0\,\tfrac{1}{\text{kg}}$. A mass of $0.5\,\text{kg}$ fits a small air-track cart. The points are not exactly on the line because of the random variation of the measurement.

## fy4-4-L2-06
**Given:** the pulling force is constant, the points $(m, a)$ of the table, for example $m = 0.20\,\text{kg}$ and $a = 6.1\,\text{m/s}^2$; friction is ignored
**Find:** the magnitude of the pulling force $F$ in $\text{N}$
**Principle:** With a constant force $a = F \cdot \dfrac{1}{m}$, so the acceleration is proportional to the reciprocal of the mass $\dfrac{1}{m}$. With the reciprocal, the curve $(m, a)$ becomes a straight line, and the slope of the line is the force $F$.

The line passes through the origin, because with a very large mass the acceleration would be almost zero. The condition for the slope and the straight line to make sense is that only the mass changes: the pulling force, the surface and the friction must stay the same.
**Reading the graph:** The reciprocals are $5.0$, $3.3$, $2.5$, $2.0$ and $1.7\,\tfrac{1}{\text{kg}}$. The points $(1/m, a)$ lie on a straight line, and from the line we read the points $(0, 0)$ and $(5.0\,\tfrac{1}{\text{kg}}, 6.0\,\text{m/s}^2)$.
**Formula:** Newton's second law is $\Sigma F = ma$, and without friction $\Sigma F = F$, so $a = F \cdot \dfrac{1}{m}$. The slope is $k = \dfrac{\Delta a}{\Delta(1/m)} = F$
**Conversions:** The quantities are in SI units, and $\text{kg}\cdot\dfrac{\text{m}}{\text{s}^2} = \text{N}$, so no conversions are needed.
**Substitution:** $F = k = \dfrac{6.0\,\text{m/s}^2 - 0\,\text{m/s}^2}{5.0\,\tfrac{1}{\text{kg}} - 0\,\tfrac{1}{\text{kg}}} = 1.2\,\text{N}$
**Answer:** a) the slope is the pulling force $F$; b) the pulling force, the track and the friction were kept constant, and only the mass changed. The magnitude of the force is $1.2\,\text{N}$, two significant figures like the readings of the accelerations.
**Reasonableness:** At every point $ma$ is close to the same value: $0.20\,\text{kg} \cdot 6.1\,\text{m/s}^2 = 1.22\,\text{N}$ and $0.50\,\text{kg} \cdot 2.4\,\text{m/s}^2 = 1.20\,\text{N}$. If the mass doubles, the acceleration halves: $0.30\,\text{kg}$ gives $3.9\,\text{m/s}^2$ and $0.60\,\text{kg}$ gives $2.0\,\text{m/s}^2$.

## fy4-4-L2-07
**Given:** $m = 820\,\text{kg}$, magnitude of the acceleration $a = 1.20\,\text{m/s}^2$, the element moves down and slows down; $g = 9.81\,\text{m/s}^2$
**Find:** the tension $T$ in the rope in $\text{N}$ and the error in the student's solution
**Principle:** By Newton's second law $\Sigma\overline{F} = m\overline{a}$ the net force points in the direction of the acceleration, not the direction of the velocity. The element moves down but slows down, so its speed decreases and the acceleration points up.

The student chose the direction of motion, that is, down, as the direction of the acceleration. The rope must pull upward harder than the weight so that the net force points up.
**Free-body diagram:** The concrete element as a rectangle, the positive direction up. The tension $\overline{T}$ of the rope points up from the top surface and the weight $\overline{G}$ points down from the centre. The arrow $\overline{T}$ is longer than $\overline{G}$. The velocity points down and the acceleration up.
```voimakuvio
T 9028 ylös
G 8044
a ylös
v alas
```
**Formula:** Newton's second law is $\Sigma F = ma$. With up as the positive direction the net force is $\Sigma F = T - G$ and the weight is $G = mg$, so $T - mg = ma$ and $T = m(g + a)$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $$\begin{aligned} &T \\ &= 820\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &+ 1.20\,\text{m/s}^2) \\ &= 820\,\text{kg}\cdot 11.01\,\text{m/s}^2 \\ &= 9028.2\,\text{N} \end{aligned}$$
**Answer:** $9030\,\text{N}$ or $9.03\,\text{kN}$, three significant figures like the acceleration $1.20\,\text{m/s}^2$. The student's error was to take the direction of motion, down, as the direction of the acceleration: the acceleration points up, because the element slows down.
**Reasonableness:** The weight is $$\begin{aligned} &820\,\text{kg}\cdot 9.81\,\text{m/s}^2 \\ &= 8044.2\,\text{N} \end{aligned}$$. For the slowing acceleration an additional $820\,\text{kg}\cdot 1.20\,\text{m/s}^2 = 984\,\text{N}$ is needed, and the sum is $9028.2\,\text{N}$. The student's result $7.06\,\text{kN}$ would be smaller than the weight, and then the element would accelerate down instead of slowing down.

## fy4-4-L3-04
**Given:** the points $(F, a)$ of the table for $F = 2.0 \ldots 6.0\,\text{N}$; the mass is constant, the friction force is constant
**Find:** the magnitude of the friction force $F_\mu$ in $\text{N}$ (and also the mass $m$ of the cart)
**Principle:** On the moving cart the pulling force acts in the direction of motion and friction against it, so by Newton's second law $F - F_\mu = ma$, that is, $a = \dfrac{1}{m}F - \dfrac{F_\mu}{m}$. The graph is a straight line whose slope is $\dfrac{1}{m}$.

The line does not pass through the origin, because part of the pulling force is used to overcome friction: the acceleration is zero when $F = F_\mu$, so the line crosses the $F$-axis at the value of the friction force.
**Reading the graph:** A straight line is fitted between the points. From the line we read two points far from each other: $(2.0\,\text{N}, 0.41\,\text{m/s}^2)$ and $(6.0\,\text{N}, 2.40\,\text{m/s}^2)$. The slope is calculated from them, and the crossing point on the $F$-axis is obtained from the first point with the slope.
**Formula:** Newton's second law is $\Sigma F = ma$, and the net force is $\Sigma F = F - F_\mu$, so $a = \dfrac{1}{m}F - \dfrac{F_\mu}{m}$. The slope is $k = \dfrac{\Delta a}{\Delta F} = \dfrac{1}{m}$, so $m = \dfrac{1}{k}$. At the point $(F_1, a_1)$ we have $a_1 = k(F_1 - F_\mu)$, so $F_\mu = F_1 - \dfrac{a_1}{k}$
**Conversions:** The quantities are in SI units, so no conversions are needed.
**Substitution:** $k = \dfrac{2.40\,\text{m/s}^2 - 0.41\,\text{m/s}^2}{6.0\,\text{N} - 2.0\,\text{N}} = 0.4975\,\tfrac{1}{\text{kg}}$, $m = \dfrac{1}{0.4975\,\tfrac{1}{\text{kg}}} = 2.01\,\text{kg}$ and $F_\mu = 2.0\,\text{N} - \dfrac{0.41\,\text{m/s}^2}{0.4975\,\tfrac{1}{\text{kg}}} = 1.18\,\text{N}$
**Answer:** $1.2\,\text{N}$ ($1.18\,\text{N}$ before rounding), two significant figures. The mass of the cart is about $2.0\,\text{kg}$. The points are not exactly on the line because of the random variation of the measurement, so the result is an estimate.
**Reasonableness:** When $F = 4.0\,\text{N}$, the net force is $4.0\,\text{N} - 1.18\,\text{N} = 2.82\,\text{N}$ and $$\begin{aligned} &a = 2.82\,\text{N} : 2.01\,\text{kg} \\ &= 1.40\,\text{m/s}^2 \end{aligned}$$, which matches the value $1.42\,\text{m/s}^2$ of the table. Friction is small compared with the weight $$\begin{aligned} &2.01\,\text{kg}\cdot 9.81\,\text{m/s}^2 \\ &\approx 19.7\,\text{N} \end{aligned}$$, about $6\,\%$ of it, which fits a smooth surface.

## fy4-4-L3-05
**Given:** $m = 70\,\text{kg}$, phase 1: $0 \ldots 3.0\,\text{s}$, $a_1 = 1.0\,\text{m/s}^2$; phase 2: $3.0 \ldots 9.0\,\text{s}$, $a_2 = 0$; phase 3: $9.0 \ldots 13.0\,\text{s}$, uniform slowing down to a stop; initial velocity $0$; $g = 9.81\,\text{m/s}^2$
**Find:** the greatest velocity $v_{\max}$, the acceleration $a_3$ and the normal force $N$ from the floor in phase 3
**Principle:** In uniformly accelerated motion the change of velocity is $\Delta v = a\Delta t$. The elevator accelerates only in phase 1, so the greatest velocity is at the end of phase 1 and it is kept in phase 2. In phase 3 the elevator slows down to a stop.

The forces on the person are from the Earth (weight) and from the floor (normal force), and by Newton's second law their sum is $ma$.
**Free-body diagram:** The person as a rectangle, the positive direction up. The weight $\overline{G}$ points down from the centre and the normal force $\overline{N}$ from the floor points up from the bottom surface. The arrow $\overline{N}$ is shorter than $\overline{G}$, because the acceleration points down. The velocity points up.
```voimakuvio
pinta 0
N 634,2 ylös
G 686,7
a alas
v ylös
```
**Formula:** The acceleration is $a = \dfrac{\Delta v}{\Delta t}$, so $v_{\max} = a_1\Delta t_1$ and $a_3 = \dfrac{0 - v_{\max}}{\Delta t_3}$. Newton's second law is $\Sigma F = ma_3$. With up as the positive direction the net force is $\Sigma F = N - G$ and the weight is $G = mg$, so $N - mg = ma_3$ and $N = m(g + a_3)$
**Conversions:** The quantities are in SI units, so no conversions are needed. The duration of phase 3 is $\Delta t_3 = 13.0\,\text{s} - 9.0\,\text{s} = 4.0\,\text{s}$.
**Substitution:** $v_{\max} = 1.0\,\text{m/s}^2 \cdot 3.0\,\text{s} = 3.0\,\text{m/s}$ and $a_3 = \dfrac{0 - 3.0\,\text{m/s}}{4.0\,\text{s}} = -0.75\,\text{m/s}^2$. The normal force is $$\begin{aligned} &N \\ &= 70\,\text{kg}\cdot(9.81\,\text{m/s}^2 \\ &- 0.75\,\text{m/s}^2) \\ &= 70\,\text{kg}\cdot 9.06\,\text{m/s}^2 \\ &= 634.2\,\text{N} \end{aligned}$$
**Answer:** $630\,\text{N}$ ($634\,\text{N}$ before rounding), two significant figures like the mass $70\,\text{kg}$ and the acceleration. The greatest velocity is $3.0\,\text{m/s}$ and the acceleration in phase 3 is $0.75\,\text{m/s}^2$ downward. The normal force is smaller than the weight $mg = 686.7\,\text{N}$, because the net force and the acceleration point down.
**Reasonableness:** The elevator stops: $$\begin{aligned} &3.0\,\text{m/s} \\ &- 0.75\,\text{m/s}^2 \cdot 4.0\,\text{s} \\ &= 0 \end{aligned}$$. The difference between the weight and the normal force is $686.7\,\text{N} - 634.2\,\text{N} = 52.5\,\text{N} = 70\,\text{kg}\cdot 0.75\,\text{m/s}^2$, so the forces agree with the equation of motion. In phase 1 the normal force would correspondingly be greater than the weight, $$\begin{aligned} &70\,\text{kg}\cdot 10.81\,\text{m/s}^2 \\ &= 756.7\,\text{N} \end{aligned}$$, and in the steady phase 2 equal to the weight.

## fy4-4-L2-08
**Find:** whether there is an error in the student's calculation and on which line, when the acceleration $a$ of a horizontally pushed shopping trolley is calculated.
**Principle:** By Newton's second law $\Sigma F = ma$, so the acceleration is the net force divided by the mass. First the positive direction is chosen and the net force is written with its signs: the pushing force in the direction of motion and the friction force against it.

On a horizontal floor the weight and the normal force cancel each other, so the weight does not oppose the motion; the acceleration is reduced by the mass. The calculation can be checked line by line: the expression for the net force, its value, the weight and the acceleration.
**Model answer:** Line 1: $\Sigma F = F - F_\mu$ is correct, because friction points against the pushing force.

Line 2 is wrong: the friction has been added, although by line 1 it is subtracted. The correct calculation is $\Sigma F = 45\,\text{N} - 9.0\,\text{N} = 36\,\text{N}$.

Line 3: $G = 18\,\text{kg} \cdot 9.81\,\text{m/s}^2$, that is $G = 176.58\,\text{N} \approx 177\,\text{N}$, is calculated correctly, although the weight is not needed.

Line 4: the net force is rightly divided by the mass, but the wrong sum of line 2 has been substituted. The correct calculation:

$a = \dfrac{\Sigma F}{m}$

$a = \dfrac{36\,\text{N}}{18\,\text{kg}}$, that is $a = 2.0\,\text{m/s}^2$

The acceleration is $2.0\,\text{m/s}^2$ in the direction of the pushing force, two significant figures like the forces and the mass. Check with units: $\text{N} : \text{kg} = \text{kg}\cdot\text{m/s}^2 : \text{kg}$, that is $\text{m/s}^2$. The correct answer is line 2.

## fy4-4-L1-09
**Given:** mass $m = 15\,000\,\text{kg}$, acceleration $a = 0.50\,\text{m/s}^2$ upward; from the table (MAFY table, Solar System, Moon) free-fall acceleration $g = 1.622\,\text{m/s}^2$
**Find:** the magnitude of the thrust $F$ in $\text{kN}$
**Principle:** The force diagram has two forces: the thrust $\overline{F}$ up and the weight $\overline{G}$ down. By Newton's second law the net force is $\Sigma F = ma$. Upward is chosen as positive because the acceleration points up.
**Formula:** $\Sigma F = ma$, so $F - G = ma$. The weight is $G = mg$, which gives $F = m(g + a)$
**Conversions:** The quantities are in SI units. The result comes out in newtons, and $1\,\text{kN} = 1000\,\text{N}$, so $31\,830\,\text{N} = 31.83\,\text{kN}$.
**Substitution:** $$\begin{aligned} &F \\ &= 15\,000\,\text{kg} \\ &\cdot (1.622\,\text{m/s}^2 \\ &+ 0.50\,\text{m/s}^2) \\ &= 31\,830\,\text{N} \\ &= 31.83\,\text{kN} \end{aligned}$$
**Answer:** $32\,\text{kN}$, two significant figures like the acceleration $0.50\,\text{m/s}^2$. The table value $g = 1.622\,\text{m/s}^2$ is more precise than the acceleration; different tables give slightly different values, and the answer is accepted within about $\pm 4\,\%$.
**Reasonableness:** When hovering ($a = 0$) the thrust would equal the spacecraft's weight on the Moon, $$\begin{aligned} &15\,000\,\text{kg} \cdot 1.622\,\text{m/s}^2 \\ &\approx 24\,\text{kN} \end{aligned}$$. Slowing down needs $ma = 7.5\,\text{kN}$ more, $31.8\,\text{kN}$ in all. The thrust is greater than the weight because the net force points up.

## fy4-4-L1-10
**Given:** from the graph a point on cart A's line with net force $\Sigma F = 3.0\,\text{N}$ and acceleration $a = 6.0\,\text{m/s}^2$
**Find:** the mass of cart A, $m$, in $\text{kg}$
**Principle:** By Newton's second law $\Sigma F = ma$. Cart A's line passes through the origin, so the acceleration is directly proportional to the net force and the mass is the same at every point of the line.
**Reading the graph:** Cart A's line is the steeper one (dark). Its rightmost data point is at a grid crossing: $\Sigma F = 3.0\,\text{N}$ on the horizontal axis and $a = 6.0\,\text{m/s}^2$ on the vertical axis. A point far from the origin gives the most accurate value.
**Formula:** $\Sigma F = ma$, so $m = \dfrac{\Sigma F}{a}$
**Conversions:** The force is in newtons and the acceleration in $\text{m/s}^2$, and $1\,\text{N} = 1\,\text{kg}\cdot\text{m/s}^2$, so the result comes out in kilograms. No conversions are needed.
**Substitution:** $m = \dfrac{3.0\,\text{N}}{6.0\,\text{m/s}^2} = 0.50\,\text{kg}$
**Answer:** $0.50\,\text{kg}$, two significant figures like the values read from the graph.
**Reasonableness:** The second point $(2.0\,\text{N};\, 4.0\,\text{m/s}^2)$ gives the mass $2.0\,\text{N} : 4.0\,\text{m/s}^2 = 0.50\,\text{kg}$, the same. Cart A's line is steeper than B's, so its mass is smaller: a smaller mass accelerates more with the same force.

## fy4-4-L2-09
**Given:** net force $\Sigma F = 2.4\,\text{N}$; from the graph a point on cart A's line $\Sigma F_1 = 3.0\,\text{N}$, $a_1 = 6.0\,\text{m/s}^2$
**Find:** the acceleration of cart A, $a$, in $\text{m/s}^2$
**Principle:** By Newton's second law $\Sigma F = ma$. The mass is a property of the cart and the same for every force, so it is found from a point of the graph and then used to find the acceleration for the new force.
**Reading the graph:** Cart A's line is the steeper one (dark grey). Its rightmost data point is at a grid crossing: $\Sigma F_1 = 3.0\,\text{N}$ and $a_1 = 6.0\,\text{m/s}^2$. The force $2.4\,\text{N}$ lies between data points, so the acceleration is calculated through the mass.
**Formula:** Newton's second law is $\Sigma F = ma$, so the mass is $m = \dfrac{\Sigma F_1}{a_1}$. The acceleration for the new force is $a = \dfrac{\Sigma F}{m}$
**Conversions:** The forces are in newtons and the accelerations in $\text{m/s}^2$, so no conversions are needed.
**Substitution:** $m = \dfrac{3.0\,\text{N}}{6.0\,\text{m/s}^2} = 0.50\,\text{kg}$ and $a = \dfrac{2.4\,\text{N}}{0.50\,\text{kg}} = 4.8\,\text{m/s}^2$
**Answer:** $4.8\,\text{m/s}^2$ in the direction of the force, two significant figures like the force $2.4\,\text{N}$.
**Reasonableness:** The force $2.4\,\text{N}$ is smaller than $3.0\,\text{N}$, so the acceleration must be smaller than $6.0\,\text{m/s}^2$. In the graph A's line at $\Sigma F = 2.4\,\text{N}$ lies between $a = 4\,\text{m/s}^2$ and $a = 6\,\text{m/s}^2$, close to $4.8\,\text{m/s}^2$.

## fy4-4-L2-10
**Asked:** the order of magnitude of the horizontal net force $F$ acting on the train.
**Principle:** By Newton's second law the net force is mass times acceleration, $F = ma$. The acceleration is uniform, so $a = \Delta v : \Delta t$. The order of magnitude is a power of ten. If the factor in front of the power of ten is greater than $3$, choose the next larger power of ten.
**Model answer:** The estimate is made first in the head and then checked with a closer calculation.

**Assumptions.** Mass $m \approx 400\,\text{t} = 4.0\cdot10^{5}\,\text{kg}$ (given). The speed changes from $0$ to $80\,\text{km/h}$ in $60\,\text{s}$ (given; a reasonable range is $50\ldots70\,\text{s}$). The acceleration is uniform and horizontal, and the net force is the horizontal force that accelerates the train.

**Conversions.** $$\begin{aligned} &80\,\text{km/h} \\ &= 80 : 3.6\,\text{m/s} \\ &\approx 22.2\,\text{m/s} \end{aligned}$$ and $400\,\text{t} = 400 \cdot 1000\,\text{kg}$.

**Formula in symbols.** $a = \dfrac{\Delta v}{\Delta t}$ and $F = ma$.

**Estimate in your head.** $v \approx 22\,\text{m/s}$, so $a \approx 22 : 60 \approx 0.4\,\text{m/s}^2$ and $$\begin{aligned} &F \\ &\approx 4\cdot10^{5}\,\text{kg} \cdot 0.4\,\text{m/s}^2 \\ &\approx 1.6\cdot10^{5}\,\text{N} \end{aligned}$$, about $10^{5}\,\text{N}$.

**Closer calculation.** $$\begin{aligned} &a \\ &= 22.2\,\text{m/s} : 60\,\text{s} \\ &\approx 0.37\,\text{m/s}^2 \end{aligned}$$ and $$\begin{aligned} &F \\ &= 4.0\cdot10^{5}\,\text{kg} \cdot 0.37\,\text{m/s}^2 \\ &\approx 1.5\cdot10^{5}\,\text{N} \end{aligned}$$. The factor $1.5$ is below $3$, so the order of magnitude is $10^{5}\,\text{N}$. The limit is about $3$ ($\sqrt{10} \approx 3.2$; see the FY1 chapter Physics as a science and the scales of the universe).

**Answer:** $10^{5}\,\text{N}$. Reasoning: $a = \Delta v : \Delta t$ and $F = ma$, with the mass in kilograms and the speed in metres per second.

**Reasonableness:** With $50\ldots70\,\text{s}$ the force is $1.3\cdot10^{5}\ldots1.8\cdot10^{5}\,\text{N}$, always the same order of magnitude. The net force here is traction minus rolling and air resistance. Comparison: the force equals the weight of about $15$ tonnes, which fits a $400$-tonne train accelerating gently.

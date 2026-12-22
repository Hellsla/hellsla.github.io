## Quick start

1. Turn the meter to a DC voltage range (V with a straight line). The black lead is in the COM jack and the red one in the V jack.
2. Touch the plus terminal of an AA battery with the red probe and the minus terminal with the black one.
3. Read the voltage and write it down with its unit.

### Try

Connect a red LED and a $330\,\Omega$ resistor to the battery holder. Measure the voltage in parallel and the current in series (first move the red lead to the mA jack, if it is a separate one (not the 10 A jack), and turn the dial to the mA range, Steps 3–6). Estimate the battery life.

### Modify

Take out a battery before the change and repeat Steps 3–6. Replace the LED and the resistor with a buzzer and measure its current. Connect the buzzer's plus leg to the battery holder's plus terminal through the meter.

### Challenge yourself

Compare the battery life estimates for the LED and the buzzer. Think about why the real life can differ from the estimate.

## Challenge

You find out by measuring how many hours the battery could keep the LED lit.

## Learning goals

After this work you can

- measure a voltage with the meter connected in parallel
- measure a current with the meter connected in series
- estimate a battery's life from its capacity and the current.

## Starting level and prior skills

You have built the LED circuit of lesson 7. The way of measuring is explained in the chapter [Measurements in a circuit](fy6-2.html).

## Equipment and materials

Ahjo's equipment is still being bought, so the models of the supplies will be settled later. You need a multimeter, a new and a used AA battery, two good AA batteries and a holder for them, a red LED, a $330\,\Omega$ resistor, a 3 V active buzzer and wires.

## Safety and induction

Ahjo's safety instructions are still being prepared. See the topic [Soldering and electronics work](ahjo-turvallisuus.html#elektroniikka), and follow the teacher's induction.

Measure voltage by connecting the meter in parallel with the part you measure. Measure current only by connecting the meter in series in the circuit. Do not connect a meter set to a current range straight across the battery's terminals: that is a short circuit and can blow the meter's fuse.

## Steps

1. Measure the battery's voltage as in the quick start.
2. Build the circuit: battery holder, resistor and LED in series. Make sure the LED is lit.
3. Take out a battery. Move the red lead to the meter's mA jack and choose the largest DC mA range.
4. Open the circuit at one point and connect the meter into the gap so that the current goes through it.
5. Put the battery back, read the current and take the battery out.
6. Move the red lead back to the V jack.

## Diagrams and example code

On the left the meter measures the voltage of the battery holder in parallel, on the right the current of the circuit in series. No code is needed.

<svg data-fig="kytkenta"></svg>

## Test and measure

Estimate: the life in hours is the capacity (mAh) divided by the current (mA). If the capacity is, for example, $2000\,\text{mAh}$ and the current $4\,\text{mA}$, the estimate is about $500\,\text{h}$. The result is rough, because a battery's real capacity depends on the current and the temperature, and its voltage drops as it runs down.

## If something does not work

| Symptom | Likely cause | Fix |
|---|---|---|
| The reading is negative | The probes are the wrong way round | Swap the probes. |
| The current is zero | The circuit is broken or the LED is the wrong way round | Check the connections and the LED's direction. |
| The current is zero although the LED was fine | The meter's fuse has blown or the red lead is in the wrong jack | Tell the teacher. |

## Extension

Change to a larger resistor, measure the current again and work out a new estimate.

## Document your work

Write down the voltages and the current with their units, the estimate and one reason why the real life can differ from it.

## For the teacher: preparation

This is a draft: the guide has not yet been tried with Ahjo's own equipment. The names of the jacks vary between meters, so check them on your own meters. Check the fuses of the current range before the lesson.

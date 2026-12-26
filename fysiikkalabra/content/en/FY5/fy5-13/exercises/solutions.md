## fy5-13-L1-01
**Given:** length of the vibrating part of the string $L = 1.05\,\text{m}$, speed of the wave in the string $v = 86.1\,\text{m/s}$; the string is fixed at both ends
**Find:** the fundamental frequency $f_1$ of the string in hertz
**Principle:** There is a node at each fixed end. At the fundamental frequency the string has one antinode, so half a wavelength fits on the string: $\lambda_1 = 2L$. The frequency follows from the basic wave equation $v = f\lambda$.
**Formula:** $$\begin{aligned} L &= n\dfrac{\lambda_n}{2} \\ v &= f_n\lambda_n \\ f_n &= \dfrac{v}{\lambda_n} = n\dfrac{v}{2L} \\ f_1 &= \dfrac{v}{2L} \quad (n = 1) \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the speed in metres per second, so $\tfrac{\text{m/s}}{\text{m}} = \tfrac{1}{\text{s}} = \text{Hz}$.
**Substitution:** $f_1 = \dfrac{86.1\,\text{m/s}}{2 \cdot 1.05\,\text{m}} = \dfrac{86.1\,\text{m/s}}{2.10\,\text{m}} = 41.0\,\text{Hz}$
**Answer:** $41.0\,\text{Hz}$, three significant figures as in the length $1.05\,\text{m}$ and the speed $86.1\,\text{m/s}$.
**Reasonableness:** The lowest note of a double bass is very low, about $40\,\text{Hz}$, and the result matches it. A check the other way round: the wavelength is $\lambda_1 = 2.10\,\text{m}$ and $f_1 \lambda_1 = 41.0\,\text{Hz} \cdot 2.10\,\text{m} = 86.1\,\text{m/s}$, which is the given speed.

## fy5-13-L1-02
**Given:** tube open at both ends, length $L = 0.330\,\text{m}$; speed of sound in air $v = 340\,\text{m/s}$
**Find:** the fundamental frequency $f_1$ of the air column in hertz
**Principle:** At the open ends the air can move, so there is a displacement antinode at each end. At the fundamental frequency there is one node between the two antinodes, so half a wavelength fits in the tube and the natural frequencies are the same as for a string fixed at both ends.
**Formula:** $$\begin{aligned} L &= n\dfrac{\lambda_n}{2} \\ v &= f_n\lambda_n \\ f_n &= \dfrac{v}{\lambda_n} = n\dfrac{v}{2L} \\ f_1 &= \dfrac{v}{2L} \quad (n = 1) \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the speed in metres per second.
**Substitution:** $f_1 = \dfrac{340\,\text{m/s}}{2 \cdot 0.330\,\text{m}} = \dfrac{340\,\text{m/s}}{0.660\,\text{m}} = 515.2\,\text{Hz}$
**Answer:** $515\,\text{Hz}$, three significant figures as in the length of the tube $0.330\,\text{m}$ and the speed of sound.
**Reasonableness:** A whistle about thirty centimetres long sounds at a few hundred hertz, like the middle notes of a recorder or a flute. The wavelength is $2L = 0.660\,\text{m}$, and $$515\,\text{Hz} \cdot 0.660\,\text{m} \approx 340\,\text{m/s}$$.

## fy5-13-L1-03
**Given:** organ pipe closed at its upper end, length $L = 2.60\,\text{m}$; speed of sound in air $v = 340\,\text{m/s}$
**Find:** the fundamental frequency $f_1$ of the pipe in hertz
**Principle:** At the closed end the air cannot move, so there is a displacement node; at the open end there is an antinode. From a node to an antinode is a quarter of a wavelength, so at the fundamental frequency $L = \tfrac{\lambda_1}{4}$, that is, $\lambda_1 = 4L$.
**Formula:** $$\begin{aligned} L &= n\dfrac{\lambda_n}{4} \quad (n = 1, 3, 5, \ldots) \\ v &= f_n\lambda_n \\ f_n &= \dfrac{v}{\lambda_n} = n\dfrac{v}{4L} \\ f_1 &= \dfrac{v}{4L} \quad (n = 1) \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the speed in metres per second.
**Substitution:** $f_1 = \dfrac{340\,\text{m/s}}{4 \cdot 2.60\,\text{m}} = \dfrac{340\,\text{m/s}}{10.4\,\text{m}} = 32.69\,\text{Hz}$
**Answer:** $32.7\,\text{Hz}$, three significant figures as in the length of the pipe $2.60\,\text{m}$.
**Reasonableness:** The largest organ pipes produce the lowest sounds a person can only just hear (about $20$–$40\,\text{Hz}$). An open pipe of the same length would sound twice as high, $65.4\,\text{Hz}$, so by closing the upper end of the pipe the same low sound is obtained with a pipe half as long.

## fy5-13-L1-04
**Given:** standing wave in a rope, distance between two adjacent nodes $d = 0.35\,\text{m}$
**Find:** the wavelength $\lambda$ of the waves travelling in the rope in metres
**Principle:** A standing wave is the sum of waves travelling in opposite directions in the rope. The nodes are points where the waves cancel each other, and they repeat at intervals of half a wavelength.
**Formula:** $d = \dfrac{\lambda}{2}$, so $\lambda = 2d$
**Conversions:** None are needed: the distance is in metres.
**Substitution:** $\lambda = 2 \cdot 0.35\,\text{m} = 0.70\,\text{m}$
**Answer:** $0.70\,\text{m}$, two significant figures as in the distance between the nodes $0.35\,\text{m}$.
**Reasonableness:** One wavelength contains two loops, that is, three nodes, so the wavelength must be greater than the distance between nodes. Between two adjacent nodes there is one antinode, which is $\tfrac{\lambda}{4} = 0.175\,\text{m}$ from each node.

## fy5-13-L1-05
**Given:** fundamental frequency of a cello string $f_1 = 98.0\,\text{Hz}$; the string is fixed at both ends
**Find:** the fourth natural frequency $f_4$ in hertz
**Principle:** At the natural frequencies of a string fixed at both ends, $n$ half wavelengths fit on the string and the string has $n$ antinodes. The natural frequencies are multiples of the fundamental frequency, because the speed of the wave and the length of the string stay the same.
**Formula:** $f_n = n \cdot \dfrac{v}{2L} = n f_1$, so four antinodes correspond to $n = 4$: $f_4 = 4 f_1$
**Conversions:** None are needed.
**Substitution:** $f_4 = 4 \cdot 98.0\,\text{Hz} = 392\,\text{Hz}$
**Answer:** $392\,\text{Hz}$, three significant figures as in the fundamental frequency $98.0\,\text{Hz}$.
**Reasonableness:** Four antinodes mean that the wavelength is a quarter of the wavelength at the fundamental frequency. Since $v = f\lambda$ stays the same, the frequency must be four times as high. The frequency $392\,\text{Hz}$ is two octaves above the fundamental frequency, because $98.0\,\text{Hz}$ doubled twice is $392\,\text{Hz}$.

## fy5-13-L2-01
**Given:** length of the vibrating part of the string $L = 0.650\,\text{m}$; speed of the wave before tightening $v_1 = 141.0\,\text{m/s}$ and after it $v_2 = 148.0\,\text{m/s}$
**Find:** the change in the fundamental frequency $\Delta f = f_\text{2} - f_\text{1}$ in hertz
**Principle:** The string is fixed at both ends, so at the fundamental frequency $f = \tfrac{v}{2L}$. Tightening changes only the speed of the wave; the length of the vibrating part of the string stays the same. The fundamental frequency is therefore directly proportional to the speed.
**Formula:** $$\begin{aligned} \lambda &= 2L \\ f &= \dfrac{v}{\lambda} = \dfrac{v}{2L} \\ \Delta f &= \dfrac{v_2}{2L} - \dfrac{v_1}{2L} \\ &= \dfrac{v_2 - v_1}{2L} \end{aligned}$$
**Conversions:** None are needed: the speeds are in metres per second and the length in metres.
**Substitution:** $\Delta f = \dfrac{148.0\,\text{m/s} - 141.0\,\text{m/s}}{2 \cdot 0.650\,\text{m}} = \dfrac{7.0\,\text{m/s}}{1.300\,\text{m}} = 5.385\,\text{Hz}$
**Answer:** $5.4\,\text{Hz}$, two significant figures, because the difference of the speeds $7.0\,\text{m/s}$ is known to two figures.
**Reasonableness:** The fundamental frequencies are $108.46\,\text{Hz}$ before and $113.85\,\text{Hz}$ after, and their difference is the same $5.39\,\text{Hz} \approx 5.4\,\text{Hz}$. The speed increases by about $5\,\%$, so the frequency also increases by about $5\,\%$: $0.05 \cdot 108\,\text{Hz} \approx 5\,\text{Hz}$. The frequency rises, as is heard when a string is tightened.

## fy5-13-L2-02
**Given:** tuning fork $f = 440\,\text{Hz}$; shortest resonating air column $L = 19.3\,\text{cm}$, closed at its lower end by the water surface
**Find:** the speed of sound in air $v$ in metres per second
**Principle:** At the water surface the air cannot move, so there is a displacement node, and at the open mouth of the tube there is an antinode.

The sound is first amplified when the length of the air column corresponds to the fundamental frequency of a closed tube, that is, a quarter of a wavelength from the node to the antinode. The end correction of the tube is ignored. The speed follows from the basic wave equation.
**Formula:** $$\begin{aligned} L &= \dfrac{\lambda}{4} \\ v &= f\lambda = 4Lf \end{aligned}$$
**Conversions:** $L = 19.3\,\text{cm} = 0.193\,\text{m}$
**Substitution:** $v = 4 \cdot 0.193\,\text{m} \cdot 440\,\text{Hz} = 0.772\,\text{m} \cdot 440\,\text{Hz} = 339.68\,\text{m/s}$
**Answer:** $340\,\text{m/s}$, three significant figures as in the length of the air column $19.3\,\text{cm}$.
**Reasonableness:** The result is the speed of sound in air at room temperature, about $340\,\text{m/s}$. The next resonance would be at three quarters, $\tfrac{3\lambda}{4} = 0.579\,\text{m}$; in a real measurement the end correction makes the shortest air column slightly shorter than the true quarter wavelength, but this task ignores it.

## fy5-13-L2-03
**Given:** tube open at both ends, third natural frequency $f_3 = 1530\,\text{Hz}$; speed of sound in air $v = 340\,\text{m/s}$
**Find:** the length of the tube $L$ in centimetres
**Principle:** There is a displacement antinode at the open ends, so the natural frequencies are the same as for a string fixed at both ends, $f_n = n \cdot \tfrac{v}{2L}$. The third natural frequency corresponds to $n = 3$, so three half wavelengths fit in the tube.
**Formula:** $$\begin{aligned} L &= 3\cdot\dfrac{\lambda_3}{2} \\ v &= f_3\lambda_3 \\ f_3 &= \dfrac{v}{\lambda_3} = \dfrac{3v}{2L} \\ L &= \dfrac{3v}{2 f_3} \end{aligned}$$
**Conversions:** Finally metres to centimetres: $1\,\text{m} = 100\,\text{cm}$.
**Substitution:** $L = \dfrac{3 \cdot 340\,\text{m/s}}{2 \cdot 1530\,\text{Hz}} = \dfrac{1020\,\text{m/s}}{3060\,\text{Hz}} = 0.3333\,\text{m} = 33.33\,\text{cm}$
**Answer:** $33.3\,\text{cm}$, three significant figures as in the frequency $1530\,\text{Hz}$ and the speed of sound.
**Reasonableness:** The fundamental frequency of the tube is $1530\,\text{Hz} : 3 = 510\,\text{Hz}$, and the check gives $\tfrac{340\,\text{m/s}}{2 \cdot 0.3333\,\text{m}} = 510\,\text{Hz}$. The wavelength of the third natural frequency is $\tfrac{2L}{3} = 0.222\,\text{m}$, and $$1530\,\text{Hz} \cdot 0.222\,\text{m} \approx 340\,\text{m/s}$$.

## fy5-13-L2-04
**Given:** frequency of the vibrator $f = 100\,\text{Hz}$; the positions of the vibrator and the pulley are nodes; the length of the vibrating part of the rope and the number of loops are read from the figure
**Find:** the speed of the wave in the rope $v$ in metres per second
**Principle:** The rope vibrates as a standing wave in which the distance between adjacent nodes is half a wavelength. When we know how many half wavelengths fit on the vibrating part, we get the wavelength, and the speed follows from the basic wave equation $v = f\lambda$.
**Reading the figure:** According to the ruler the vibrator is at $0$ and the pulley at $1.20\,\text{m}$, so the length of the vibrating part is $L = 1.20\,\text{m}$. The rope has four loops, that is, four antinodes and five nodes counting the ends, so $L$ is four half wavelengths: $n = 4$.
**Formula:** $$\begin{aligned} L &= n\dfrac{\lambda}{2} \\ \lambda &= \dfrac{2L}{n} \\ v &= f\lambda = \dfrac{2Lf}{n} \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the frequency in hertz.
**Substitution:** $v = \dfrac{2 \cdot 1.20\,\text{m} \cdot 100\,\text{Hz}}{4} = \dfrac{240\,\text{m/s}}{4} = 60.0\,\text{m/s}$
**Answer:** $60.0\,\text{m/s}$, three significant figures as in the length $1.20\,\text{m}$ read from the ruler and the frequency $100\,\text{Hz}$.
**Reasonableness:** One loop is $0.30\,\text{m}$ long, so the wavelength is $0.60\,\text{m}$, and $100\,\text{Hz} \cdot 0.60\,\text{m} = 60\,\text{m/s}$. The fundamental frequency of the rope would be $100\,\text{Hz} : 4 = 25\,\text{Hz}$, so the vibrator excites the fourth natural frequency.

## fy5-13-L2-08
**Find:** how the fundamental frequency of a pipe of length $L$ that is open at both ends changes when the pipe is made half as long and one end is closed
**Principle:** A pipe open at both ends has a displacement antinode at each end, so at the fundamental frequency half a wavelength fits into the length of the pipe and $f_1 = \tfrac{v}{2L}$.

In a pipe closed at one end the closed end is a node and the open end an antinode, so a quarter of a wavelength fits into the length and $f_1 = \tfrac{v}{4L}$. The speed of sound $v$ is the same in both, because the air temperature does not change.
**Model answer:** The fundamental frequency stays the same. The fundamental frequency of the first pipe is

$f_1 = \dfrac{v}{2L}$

The length of the second pipe is $\tfrac{L}{2}$, and it is closed at one end:

$f_1' = \dfrac{v}{4 \cdot \tfrac{L}{2}}$

$f_1' = \dfrac{v}{2L}$

The frequencies are the same, that is, $f_1' = f_1$. Halving the length doubles the fundamental frequency, and the plug halves it, so the changes cancel each other. Doubling would be the result if the closed pipe were calculated like an open pipe or a string.

Dropping to half takes into account only the plug, and becoming four times as high reads the effect of the plug the wrong way round.

## fy5-13-L3-01
**Given:** fundamental frequency of the open organ pipe $f_\text{o} = 262\,\text{Hz}$; the length of the pipe $L$ and the speed of sound $v$ stay the same when the upper end is closed
**Find:** the fundamental frequency $f_\text{c}$ of the closed pipe in hertz
**Principle:** In an open pipe there is a displacement antinode at each end, so at the fundamental frequency $L = \tfrac{\lambda}{2}$. At the closed end there is a node, so at the fundamental frequency of the closed pipe $L = \tfrac{\lambda}{4}$.

The same length therefore corresponds to a wavelength twice as long, and since the speed of sound is the same, the frequency is halved.
**Formula:** $$\begin{aligned} f_\text{o} &= \dfrac{v}{2L} \\ f_\text{c} &= \dfrac{v}{4L} = \dfrac{1}{2} \cdot \dfrac{v}{2L} \\ &= \dfrac{f_\text{o}}{2} \end{aligned}$$
**Conversions:** None are needed: the length and the speed are not needed as numbers, because they cancel.
**Substitution:** $f_\text{c} = \dfrac{262\,\text{Hz}}{2} = 131\,\text{Hz}$
**Answer:** $131\,\text{Hz}$, three significant figures as in the fundamental frequency $262\,\text{Hz}$.
**Reasonableness:** A halved frequency is a note an octave lower, as it should be for a stopped pipe. For example, at the speed $340\,\text{m/s}$ the length of the pipe would be $\tfrac{340\,\text{m/s}}{2 \cdot 262\,\text{Hz}} = 0.649\,\text{m}$, and when closed $\tfrac{340\,\text{m/s}}{4 \cdot 0.649\,\text{m}} = 131\,\text{Hz}$.

## fy5-13-L3-02
**Given:** string fixed at both ends; two successive resonance frequencies $f_a = 330\,\text{Hz}$ and $f_b = 440\,\text{Hz}$, no resonance between them
**Find:** the fundamental frequency $f_1$ of the string in hertz
**Principle:** The string resonates only at its natural frequencies $f_n = n f_1$, so the resonance frequencies are multiples of the fundamental frequency. Since there are no other resonances in between, the frequencies are successive natural frequencies $f_n$ and $f_{n+1}$, and their difference is one fundamental frequency.
**Formula:** $$\begin{aligned} f_n &= nf_1 \\ f_b - f_a &= f_{n+1} - f_n = (n + 1) f_1 - n f_1 \\ f_1 &= f_b - f_a \end{aligned}$$
**Conversions:** None are needed.
**Substitution:** $f_1 = 440\,\text{Hz} - 330\,\text{Hz} = 110\,\text{Hz}$
**Answer:** $110\,\text{Hz}$, three significant figures, because the frequencies are given to the nearest hertz and the difference $110\,\text{Hz}$ has three digits.
**Reasonableness:** Both measured frequencies are whole-number multiples of the fundamental frequency: $330\,\text{Hz} = 3 \cdot 110\,\text{Hz}$ and $440\,\text{Hz} = 4 \cdot 110\,\text{Hz}$, so the measured resonances are the third and the fourth natural frequency. The fundamental frequency is lower than either measured frequency, as it should be.

## fy5-13-L3-03
**Given:** tube closed at one end; successive resonance frequencies $f_a = 510\,\text{Hz}$ and $f_b = 850\,\text{Hz}$; speed of sound in air $v = 340\,\text{m/s}$
**Find:** the length of the tube $L$ in metres
**Principle:** At the closed end there is a displacement node and at the open end an antinode, so the natural frequencies are $f_n = n \cdot \tfrac{v}{4L} = n f_1$ only for the odd numbers $n = 1, 3, 5, \ldots$ The difference between successive natural frequencies $n$ and $n + 2$ is therefore two fundamental frequencies. Once the fundamental frequency is known, the length follows from the formula for the fundamental frequency.
**Formula:** $$\begin{aligned} f_n &= nf_1 \\ f_b - f_a &= (n + 2) f_1 - n f_1 = 2 f_1 \\ f_1 &= \dfrac{f_b - f_a}{2} = \dfrac{v}{4L} \\ L &= \dfrac{v}{4 f_1} \end{aligned}$$
**Conversions:** None are needed: the speed is in metres per second and the frequencies in hertz.
**Substitution:** $f_1 = \dfrac{850\,\text{Hz} - 510\,\text{Hz}}{2} = \dfrac{340\,\text{Hz}}{2} = 170\,\text{Hz}$ and $L = \dfrac{340\,\text{m/s}}{4 \cdot 170\,\text{Hz}} = \dfrac{340\,\text{m/s}}{680\,\text{Hz}} = 0.500\,\text{m}$
**Answer:** $0.500\,\text{m}$, three significant figures as in the frequencies and the speed of sound.
**Reasonableness:** The measured frequencies are odd multiples of the fundamental frequency: $510\,\text{Hz} = 3 \cdot 170\,\text{Hz}$ and $850\,\text{Hz} = 5 \cdot 170\,\text{Hz}$, as is right for a closed tube. If the difference $340\,\text{Hz}$ had been taken to be the fundamental frequency, $510\,\text{Hz}$ would not be a whole-number multiple of it, which reveals the mistake.

## fy5-13-L1-06
**Find:** which statement describes an antinode of a standing wave correctly
**Principle:** A standing wave forms when waves travelling in opposite directions add up. At points where the waves are in the same phase at every moment they reinforce each other and the amplitude of the vibration is greatest: this is an antinode.

At points where the waves are in opposite phases at every moment they cancel each other and the displacement is zero: this is a node.
**Model answer:** An antinode is a point where the string vibrates with the greatest amplitude, because the waves travelling in opposite directions are always in the same phase there. The statement about a string that stays still all the time describes a node.

A wave crest does not travel in a standing wave, so the statement about a crest travelling to the antinode is wrong. At the fixing point the string cannot move, so there is a node, not an antinode. An antinode is always halfway between two nodes, $\tfrac{\lambda}{4}$ from each of them.

## fy5-13-L1-07
**Find:** which of the given frequencies is a natural frequency of a tube closed at one end when the fundamental frequency is $f_1 = 150\,\text{Hz}$
**Principle:** At the closed end there is a displacement node and at the open end an antinode. From a node to an antinode is a quarter of a wavelength, so the length of the tube is an odd number of quarter wavelengths. The natural frequencies are therefore $f_n = n f_1$ only for the odd numbers $n = 1, 3, 5, \ldots$
**Model answer:** The correct option is $450\,\text{Hz}$, because the natural frequencies are odd multiples of the fundamental frequency and $3 f_1 = 3 \cdot 150\,\text{Hz} = 450\,\text{Hz}$. The next natural frequencies would be $750\,\text{Hz}$, $1050\,\text{Hz}$ and so on.

The option $300\,\text{Hz}$ is twice the fundamental frequency, which is a natural frequency for a string but not for a closed tube. The option $600\,\text{Hz}$ is four times the fundamental frequency, and an even multiple does not fit a closed tube.

The option $75\,\text{Hz}$ is lower than the fundamental frequency, but the fundamental frequency is the lowest natural frequency.

## fy5-13-L1-08
**Given:** length of the vibrating part of the string $L = 0.60\,\text{m}$, speed of the wave $v = 120\,\text{m/s}$; the string is fixed at both ends; the student's result $200\,\text{Hz}$
**Find:** a) the student's error; b) the correct fundamental frequency $f_1$ in hertz
**Principle:** There is a node at each fixed end. At the fundamental frequency the string has one antinode in the middle, so the length of the string is only half a wavelength: $L = \tfrac{\lambda_1}{2}$.

The student took the length of the whole string as the wavelength, so the wavelength was half of what it should be and the frequency twice too large. The fundamental frequency follows from the equation $v = f\lambda$.
**Formula:** $$\begin{aligned} v &= f_1\lambda_1 \\ \lambda_1 &= 2L \\ f_1 &= \dfrac{v}{\lambda_1} = \dfrac{v}{2L} \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the speed in metres per second.
**Substitution:** $f_1 = \dfrac{120\,\text{m/s}}{2 \cdot 0.60\,\text{m}} = \dfrac{120\,\text{m/s}}{1.20\,\text{m}} = 100\,\text{Hz}$
**Answer:** $1.0 \cdot 10^{2}\,\text{Hz}$, that is, $100\,\text{Hz}$, two significant figures as in the length $0.60\,\text{m}$. The error is that the student took the length of the string as the wavelength ($\lambda = L$), although at the fundamental frequency the length of the string is half a wavelength ($\lambda_1 = 2L$).
**Reasonableness:** The correct wavelength is $\lambda_1 = 1.20\,\text{m}$, and $100\,\text{Hz} \cdot 1.20\,\text{m} = 120\,\text{m/s}$, which is the given speed. A longer wavelength means a lower frequency, so the correct result is smaller than the student's result.

## fy5-13-L2-05
**Given:** length of the vibrating part of the string $L = 0.640\,\text{m}$; the string is fixed at both ends; $n$ and $f$ of the table (example data), five rows
**Find:** the speed of the wave in the string $v$ in metres per second
**Principle:** The natural frequency of a string fixed at both ends is $f_n = n \cdot \tfrac{v}{2L} = n f_1$, so on each row the ratio $\tfrac{f}{n}$ is the fundamental frequency. The measurements differ slightly from one another, so the fundamental frequency is estimated as the mean of the five ratios. Once $f_1$ is known, the speed follows from the formula for the fundamental frequency.
**Formula:** $$\begin{aligned} f_n &= nf_1 \\ f_1 &= \dfrac{f_n}{n} \\ f_1 &= \dfrac{v}{2L} \\ v &= 2L f_{1,\text{av}} \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the frequency in hertz.
**Substitution:** The ratios are $96.0\,\text{Hz}$, $95.5\,\text{Hz}$, $96.33\,\text{Hz}$, $95.75\,\text{Hz}$ and $96.2\,\text{Hz}$. Their sum is $479.78\,\text{Hz}$, so $f_{1,\text{av}} = 479.78\,\text{Hz} : 5 = 95.96\,\text{Hz}$. The speed is $v = 2 \cdot 0.640\,\text{m} \cdot 95.96\,\text{Hz} = 122.8\,\text{m/s}$
**Answer:** $123\,\text{m/s}$, three significant figures as in the length $0.640\,\text{m}$ and the frequencies.
**Reasonableness:** The wavelength at the fundamental frequency is $\lambda_1 = 2L = 1.28\,\text{m}$, and $$95.96\,\text{Hz} \cdot 1.28\,\text{m} = 122.8\,\text{m/s}$$. The fifth natural frequency would be $5 \cdot 95.96\,\text{Hz} = 479.8\,\text{Hz}$, which differs from the measured $481.0\,\text{Hz}$ by less than $0.3\,\%$. Small deviations are normal in real measurements.

## fy5-13-L2-06
**Given:** tuning fork $f = 512\,\text{Hz}$; lengths of the air column at the resonances $L_1 = 16.3\,\text{cm}$, $L_2 = 49.9\,\text{cm}$ and $L_3 = 83.3\,\text{cm}$; the water surface is a closed end
**Find:** a) the speed of sound in air $v$ in metres per second; b) the deviation of the first length from a quarter of a wavelength and its cause
**Principle:** At the water surface there is a displacement node and at the mouth of the tube an antinode, so at resonance the length of the air column is an odd number of quarter wavelengths.

The distance between successive resonances is half a wavelength, so the difference between the lengths of the first and the third resonance is a whole wavelength. When the difference is used, the end correction of the tube disappears, because it affects all the lengths equally.
**Formula:** $$\begin{aligned} L_1 &= \dfrac{\lambda}{4} - e \\ L_3 &= \dfrac{5\lambda}{4} - e \\ \lambda &= L_3 - L_1 \\ v &= f\lambda \\ e &= \dfrac{\lambda}{4} - L_1 \end{aligned}$$
**Conversions:** $L_3 - L_1$ is calculated in centimetres and converted to metres: $67.0\,\text{cm} = 0.670\,\text{m}$.
**Substitution:** $\lambda = 83.3\,\text{cm} - 16.3\,\text{cm} = 67.0\,\text{cm} = 0.670\,\text{m}$, so $v = 512\,\text{Hz} \cdot 0.670\,\text{m} = 343.0\,\text{m/s}$. In part b) $\tfrac{\lambda}{4} = 0.670\,\text{m} : 4 = 16.75\,\text{cm}$ and $e = 16.75\,\text{cm} - 16.3\,\text{cm} = 0.45\,\text{cm}$.
**Answer:** $343\,\text{m/s}$, three significant figures as in the frequency and the lengths. Part b): the lengths are read to $0.1\,\text{cm}$, so the first length is about $0.5\,\text{cm}$ shorter than $\tfrac{\lambda}{4}$, because the antinode is slightly above the mouth of the tube and not exactly at the mouth; the effective length of the air column is $L_1 + e$.
**Reasonableness:** The third length $L_3$ is $\tfrac{5\lambda}{4} - e = 83.75\,\text{cm} - 0.45\,\text{cm} = 83.3\,\text{cm}$, which matches the measurement, and the second, $\tfrac{3\lambda}{4} - e = 49.8\,\text{cm}$, differs from the measured $49.9\,\text{cm}$ by only $0.1\,\text{cm}$. The speed $343\,\text{m/s}$ is close to the speed of sound in air at room temperature.

## fy5-13-L2-07
**Find:** what explains the rise in pitch when the string is pressed against the fingerboard and the tension does not change
**Principle:** At the fundamental frequency of a string fixed at both ends $\lambda = 2L$ and $f = \tfrac{v}{2L}$. The speed of the wave depends on the tension and the thickness of the string, which do not change when the string is pressed. Only the length of the vibrating part changes.
**Model answer:** The correct explanation is that the vibrating part becomes shorter, so the wavelength decreases and the frequency increases when the speed of the wave does not change.

The statement that the speed of the wave would increase in a shorter string is wrong, because the speed depends on the tension and the thickness and not on the length. The statement that the wavelength stays the same is wrong, because $\lambda = 2L$ becomes shorter with the string.

The statement about the amplitude is wrong, because the amplitude determines neither the speed of the wave nor the frequency.

## fy5-13-L3-04
**Given:** length of the vibrating part of the string $L = 0.650\,\text{m}$ (does not change); $F$ and $f_1$ of the table (example data): $20.0\,\text{N}$, $40.0\,\text{N}$, $60.0\,\text{N}$, $80.0\,\text{N}$ and $81.0\,\text{Hz}$, $115.5\,\text{Hz}$, $140.0\,\text{Hz}$, $163.0\,\text{Hz}$; tension for the prediction $120\,\text{N}$
**Find:** a) which ratio, $\tfrac{f_1}{F}$ or $\tfrac{f_1^2}{F}$, is constant; b) the change in the fundamental frequency when $F$ is quadrupled; c) the fundamental frequency $f_1$ at the tension $120\,\text{N}$ in hertz
**Principle:** If $f_1 \propto F$, the ratio $\tfrac{f_1}{F}$ would be constant. If $f_1 \propto \sqrt{F}$, that is, $f_1^2 \propto F$, the ratio $\tfrac{f_1^2}{F}$ would be constant. In real measurements the ratios are not exactly equal, so a ratio whose variation is small and random is accepted as constant.

The length of the string stays the same, so the change in the fundamental frequency is caused by the change in the speed of the wave when the tension of the string changes.
**Formula:** $\dfrac{f_1^2}{F} = k$, so $f_1 = \sqrt{kF}$, where $k$ is the mean of the ratios
**Conversions:** None are needed: the forces are in newtons and the frequencies in hertz.
**Substitution:** a) The ratios $\tfrac{f_1}{F}$ are $4.05$, $2.89$, $2.33$ and $2.04$ in the unit $\tfrac{\text{Hz}}{\text{N}}$, so they decrease steadily and are not constant. The ratios $\tfrac{f_1^2}{F}$ are $328.1$, $333.5$, $326.7$ and $332.1$ in the unit $\tfrac{\text{Hz}^2}{\text{N}}$ and deviate randomly from their mean by only about $1\,\%$.

b) Since $f_1 \propto \sqrt{F}$, a quadrupled $F$ produces a frequency $\sqrt{4} = 2$ times as high. c) The sum of the ratios is $1320.3\,\tfrac{\text{Hz}^2}{\text{N}}$, so $k = 1320.3 : 4 = 330.1\,\tfrac{\text{Hz}^2}{\text{N}}$. Then $f_1 = \sqrt{330.1\,\tfrac{\text{Hz}^2}{\text{N}} \cdot 120\,\text{N}} = \sqrt{39610\,\text{Hz}^2} = 199.0\,\text{Hz}$
**Answer:** $199\,\text{Hz}$, three significant figures as in the measurement results. The proportionality $f_1 \propto \sqrt{F}$ fits the data, but $f_1 \propto F$ does not.
**Reasonableness:** The measured frequencies $81.0\,\text{Hz}$ and $163.0\,\text{Hz}$ correspond to the forces $20.0\,\text{N}$ and $80.0\,\text{N}$, which differ by a factor of four, and the frequency doubles: $163.0 : 81.0 = 2.01$, which supports part b). The prediction is extrapolation instead of interpolation: $120\,\text{N}$ is $50\,\%$ greater than the greatest measured tension $80.0\,\text{N}$.

The prediction is reasonably reliable, because the same string and the same model describe the whole measured range, but it does not hold if the string approaches breaking or stretches in a different way.

The prediction is greater than the frequency $163.0\,\text{Hz}$ measured at the greatest measured force, as it should be, because the force is greater.

## fy5-13-L3-05
**Given:** two tubes, each of length $L = 0.800\,\text{m}$; the three lowest resonance frequencies (example data): tube A $207\,\text{Hz}$, $413\,\text{Hz}$, $621\,\text{Hz}$ and tube B $103\,\text{Hz}$, $311\,\text{Hz}$, $517\,\text{Hz}$; the end correction of the tubes is ignored
**Find:** a) which tube is open and which is closed; b) the speed of sound in air $v$ in metres per second, taking the mean of the results of the tubes; c) why the tubes sound different
**Principle:** The natural frequencies of a tube open at both ends are $f_n = n \cdot \tfrac{v}{2L}$, $n = 1, 2, 3, \ldots$, so the resonances are in the ratio $1 : 2 : 3$. The natural frequencies of a tube closed at one end are $f_n = n \cdot \tfrac{v}{4L}$ only for odd $n$, so the resonances are in the ratio $1 : 3 : 5$.

The ratios reveal the type of the tube, and each data set gives its own estimate of the speed.
**Formula:** $$\begin{aligned} f_1 &= \dfrac{f_n}{n} \\ v_\text{open} &= f_1 \cdot 2L \\ v_\text{closed} &= f_1 \cdot 4L \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the frequencies in hertz.
**Substitution:** a) For tube A the frequencies are about $207\,\text{Hz} \cdot (1, 2, 3)$, so A is open. For tube B they are about $103\,\text{Hz} \cdot (1, 3, 5)$, so B is closed.

b) Open A: the sum of the ratios $207.0$, $206.5$ and $207.0$ is $620.5\,\text{Hz}$, so $f_{1,\text{A}} = 206.83\,\text{Hz}$ and $v_\text{A} = 2 \cdot 0.800\,\text{m} \cdot 206.83\,\text{Hz} = 330.9\,\text{m/s}$. Closed B: the sum of the ratios $103.0$, $103.67$ and $103.4$ is $310.07\,\text{Hz}$, so $f_{1,\text{B}} = 103.36\,\text{Hz}$ and $v_\text{B} = 4 \cdot 0.800\,\text{m} \cdot 103.36\,\text{Hz} = 330.7\,\text{m/s}$. The mean is $v = (330.9\,\text{m/s} + 330.7\,\text{m/s}) : 2 = 330.8\,\text{m/s}$
**Answer:** $331\,\text{m/s}$, three significant figures as in the frequencies and the length $0.800\,\text{m}$. Tube A is open and tube B is closed.

The tubes sound different because in an open tube all multiples of the fundamental frequency sound but in a closed tube only the odd ones, so the overtones of the sounds are different.

In addition, the fundamental frequency of the closed tube is half of that of the open tube, that is, the sound is an octave lower.
**Reasonableness:** The two independent results, $330.9\,\text{m/s}$ and $330.7\,\text{m/s}$, are almost the same, which supports the identification of the tubes. If the types had been swapped, the speeds would be $165\,\text{m/s}$ and $662\,\text{m/s}$, which is implausible.

The result $331\,\text{m/s}$ corresponds to the speed of sound in air at about $0\,{}^\circ\text{C}$, which suits a cold warehouse and is smaller than $340\,\text{m/s}$.

## fy5-13-L1-09
**Given:** length of the pipe $L = 0.50\,\text{m}$, open at both ends; from the table (MAFY table, Aaltoliike, speeds of sound in different media, gases at $0\,{}^\circ\text{C}$) the speed of sound in helium $v_\text{He} = 971\,\text{m/s}$ and in air $v_\text{air} = 331.5\,\text{m/s}$
**Find:** the difference of the fundamental frequencies $\Delta f = f_{1,\text{He}} - f_{1,\text{air}}$ in hertz
**Principle:** In a pipe open at both ends there is an antinode at each end, so at the fundamental frequency half a wavelength fits in the pipe and $L = \tfrac{\lambda_1}{2}$. The length is the same in both gases but the speed of sound differs, so the fundamental frequencies differ. Both gases are at $0\,{}^\circ\text{C}$, so the comparison is fair.
**Formula:** $$\begin{aligned} \lambda_1 &= 2L \\ f_1 &= \dfrac{v}{\lambda_1} = \dfrac{v}{2L} \\ \Delta f &= f_{1,\text{He}} - f_{1,\text{air}} \\ &= \dfrac{v_\text{He} - v_\text{air}}{2L} \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the speeds in metres per second.
**Substitution:** $f_{1,\text{He}} = \dfrac{971\,\text{m/s}}{2 \cdot 0.50\,\text{m}} = 971\,\text{Hz}$ and $f_{1,\text{air}} = \dfrac{331.5\,\text{m/s}}{1.00\,\text{m}} = 331.5\,\text{Hz}$, so $\Delta f = 971\,\text{Hz} - 331.5\,\text{Hz} = 639.5\,\text{Hz}$
**Answer:** $6.4 \cdot 10^{2}\,\text{Hz}$, that is about $640\,\text{Hz}$, two significant figures like the length $0.50\,\text{m}$. The table values are $971\,\text{m/s}$ and $331.5\,\text{m/s}$; different tables give slightly different values, and the answer is accepted within about $\pm 4\,\%$.
**Reasonableness:** Sound travels in helium at $971 : 331.5 = 2.93$ times the speed, so the fundamental frequency is the same multiple: $971\,\text{Hz} : 331.5\,\text{Hz} = 2.93$.

The note rises to almost three times, about one and a half octaves, but a voice does not change the same way: the voice of a person who has breathed helium sounds odd because the resonances of the vocal tract rise, while the fundamental frequency of the vocal folds hardly changes.

The difference is positive, as it should be, because helium is a lighter gas than air.

## fy5-13-L2-09
**Given:** speed of the wave $v = 75.0\,\text{m/s}$; the positions of the vibrator and the pulley are nodes; the length of the vibrating part of the rope and the present number of loops are read from the figure; the new pattern has five loops
**Find:** the rise of the vibrator's frequency $\Delta f$ in hertz
**Principle:** The rope vibrates as a standing wave at its natural frequencies $f_n = n\dfrac{v}{2L}$. The vibrator excites the rope at the natural frequency of the loop pattern it makes. The change from four loops to five is the difference of two natural frequencies.
**Reading the figure:** According to the ruler the vibrator is at $0$ and the pulley at $1.20\,\text{m}$, so $L = 1.20\,\text{m}$. The rope has four loops, so the present pattern is $n = 4$ and the new one is $n = 5$.
**Formula:** $$\begin{aligned} L &= n\dfrac{\lambda_n}{2} \\ f_n &= \dfrac{v}{\lambda_n} = n\dfrac{v}{2L} \\ \Delta f &= f_5 - f_4 \\ &= (5 - 4)\dfrac{v}{2L} = \dfrac{v}{2L} \end{aligned}$$
**Conversions:** None are needed: the length is in metres and the speed in metres per second.
**Substitution:** $f_4 = \dfrac{4 \cdot 75.0\,\text{m/s}}{2 \cdot 1.20\,\text{m}} = 125\,\text{Hz}$ and $f_5 = \dfrac{5 \cdot 75.0\,\text{m/s}}{2 \cdot 1.20\,\text{m}} = 156.25\,\text{Hz}$, so $\Delta f = 156.25\,\text{Hz} - 125\,\text{Hz} = 31.25\,\text{Hz}$
**Answer:** $31.3\,\text{Hz}$, three significant figures like the speed $75.0\,\text{m/s}$ and the length $1.20\,\text{m}$ read from the ruler.
**Reasonableness:** The difference of two successive natural frequencies is the fundamental frequency $f_1 = \dfrac{75.0\,\text{m/s}}{2 \cdot 1.20\,\text{m}} = 31.25\,\text{Hz}$, the same as the calculated rise. The frequency must rise, since more loops means a shorter wavelength.

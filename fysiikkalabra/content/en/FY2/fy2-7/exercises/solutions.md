## fy2-7-L1-01
**Given:** energy fed into the network $E_\text{sent} = 500\,\text{MWh}$, loss $4.0\,\%$ of the sent energy
**Find:** the energy that arrives $E_\text{arrived}$ in megawatt-hours
**Principle:** The loss percentage is taken of the sent energy. When $4.0\,\%$ is lost, the remaining $96.0\,\%$ arrives, so the efficiency of the transfer is $\eta = 0.960$.
**Formula:** $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$, so $E_\text{arrived} = \eta\, E_\text{sent}$
**Conversions:** The efficiency is obtained from the percentage: $\eta = 100\,\% - 4.0\,\% = 96.0\,\% = 96.0 : 100 = 0.960$. The unit of energy stays the same.
**Substitution:** $E_\text{arrived} = 0.960 \cdot 500\,\text{MWh} = 480\,\text{MWh}$
**Answer:** $480\,\text{MWh}$, three significant figures as in the given data.
**Reasonableness:** The loss is $$
4.0\,\% \cdot 500\,\text{MWh} = 20\,\text{MWh}
$$, and $$
\begin{aligned}
&480\,\text{MWh} + 20\,\text{MWh} \\
&= 500\,\text{MWh}
\end{aligned}
$$, so the energy is conserved. The arriving energy is smaller than the sent energy, as it should be.

## fy2-7-L1-02
**Given:** energy sent into the district heating network $E_\text{sent} = 360\,\text{MWh}$; the share of the loss is read from the figure
**Find:** the loss $E_\text{loss}$ in megawatt-hours
**Principle:** Energy does not disappear. The part of the sent energy that does not arrive is transferred as heat to the surroundings on the way, that is, it is transmission loss. The share of the loss is taken of the sent energy, so the loss is the share times the sent energy.
**Reading the graph:** The lower energy flow in the figure is the district heating network.

At its branch that curves downward it says $9\,\%$ (loss), and at the branch that continues to the end it says $91\,\%$ (arrives); together they are the $100\,\%$ of the sent flow. So the share of the loss is $9\,\% = 0.09$.

The upper flow is the electricity grid and is not needed.

**Formula:** $E_\text{sent} = E_\text{arrived} + E_\text{loss}$ and the loss share $p = \dfrac{E_\text{loss}}{E_\text{sent}}$, so $E_\text{loss} = p\, E_\text{sent}$
**Conversions:** Percentage to decimal number: $9\,\% = 9 \cdot 0.01 = 0.09$. The energy stays in megawatt-hours.
**Substitution:** $E_\text{loss} = 0.09 \cdot 360\,\text{MWh} = 32.4\,\text{MWh}$
**Answer:** about $32\,\text{MWh}$, two significant figures, because the percentage in the figure is rounded to whole percent.
**Reasonableness:** One tenth of $360\,\text{MWh}$ is $36\,\text{MWh}$, and $9\,\%$ is a little less than a tenth, so about $32\,\text{MWh}$ is the right order of magnitude. The energy that arrives is $$
\begin{aligned}
&360\,\text{MWh} - 32.4\,\text{MWh} \\
&\approx 328\,\text{MWh}
\end{aligned}
$$, or $91\,\%$, as in the figure.

## fy2-7-L1-03
**Given:** sent energy $E_\text{sent} = 80.0\,\text{MWh}$ and arrived energy $E_\text{arrived} = 76.8\,\text{MWh}$
**Find:** the efficiency of the transfer $\eta$ as a percentage
**Principle:** The efficiency is the share of the sent energy that arrives.
**Formula:** $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$
**Conversions:** The ratio is a decimal number, which is changed into a percentage by multiplying by one hundred: $0.960 = 0.960 \cdot 100\,\% = 96.0\,\%$.
**Substitution:** $\eta = \dfrac{76.8\,\text{MWh}}{80.0\,\text{MWh}} = 0.960 = 96.0\,\%$
**Answer:** $96.0\,\%$, three significant figures as in the energies.
**Reasonableness:** The efficiency is below $100\,\%$, as it should be, and the loss $$
\begin{aligned}
&80.0\,\text{MWh} - 76.8\,\text{MWh} \\
&= 3.2\,\text{MWh}
\end{aligned}
$$ is $4.0\,\%$ of the sent energy, which is a usual loss for an electricity grid.

## fy2-7-L1-04
**Given:** sent power $P_\text{sent} = 125\,\text{MW}$, loss $4.0\,\%$ of the sent power
**Find:** the power that arrives $P_\text{arrived}$ in megawatts
**Principle:** The loss percentage applies to power in the same way as to energy. When $4.0\,\%$ is lost, $96.0\,\%$ of the sent power arrives.
**Formula:** $\eta = \dfrac{P_\text{arrived}}{P_\text{sent}}$, so $P_\text{arrived} = \eta\, P_\text{sent}$
**Conversions:** $\eta = 100\,\% - 4.0\,\% = 96.0\,\% = 96.0 : 100 = 0.960$.
**Substitution:** $P_\text{arrived} = 0.960 \cdot 125\,\text{MW} = 120.0\,\text{MW}$
**Answer:** $120\,\text{MW}$, three significant figures as in the sent power $125\,\text{MW}$.
**Reasonableness:** The power lost is $$
\begin{aligned}
&4.0\,\% \cdot 125\,\text{MW} \\
&= 5.0\,\text{MW}
\end{aligned}
$$, and $$
\begin{aligned}
&120.0\,\text{MW} + 5.0\,\text{MW} \\
&= 125\,\text{MW}
\end{aligned}
$$. The result is a little below $125\,\text{MW}$, as it should be.

## fy2-7-L1-05
**Given:** loss power $P_\text{loss} = 2.5\,\text{kW}$ and time $t = 24\,\text{h}$
**Find:** the energy lost $E_\text{loss}$ in kilowatt-hours
**Principle:** At a steady power, energy is power times time, because power tells the rate at which energy is transferred (chapter *Power: $P = \Delta E/\Delta t$*).
**Formula:** $P = \dfrac{E}{t}$, so $E_\text{loss} = P_\text{loss} \cdot t$
**Conversions:** Not needed: a kilowatt times an hour is directly a kilowatt-hour.
**Substitution:** $E_\text{loss} = 2.5\,\text{kW} \cdot 24\,\text{h} = 60\,\text{kWh}$
**Answer:** $60\,\text{kWh}$, two significant figures as in the power $2.5\,\text{kW}$.
**Reasonableness:** Estimate: $2.5\,\text{kW}$ is about $3\,\text{kW}$, and $3 \cdot 24 = 72$, so the result $60\,\text{kWh}$ is of the right size.

## fy2-7-L2-01
**Given:** arrived energy $E_\text{arrived} = 600\,\text{MWh}$, loss $20\,\%$ of the sent energy
**Find:** the energy lost $E_\text{loss}$ in megawatt-hours
**Principle:** The loss percentage belongs to the sent energy, not to the energy that arrived. So first calculate the sent energy using the efficiency, and then the loss as a difference.
**Formula:** $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$ and $E_\text{loss} = E_\text{sent} - E_\text{arrived}$, so $E_\text{sent} = \dfrac{E_\text{arrived}}{\eta}$ and $E_\text{loss} = \dfrac{E_\text{arrived}}{\eta} - E_\text{arrived}$
**Conversions:** $\eta = 100\,\% - 20\,\% = 80\,\% = 80 : 100 = 0.80$. The unit of energy stays megawatt-hours.
**Substitution:** $E_\text{loss} = \dfrac{600\,\text{MWh}}{0.80} - 600\,\text{MWh} = 750\,\text{MWh} - 600\,\text{MWh} = 150\,\text{MWh}$
**Answer:** $150\,\text{MWh}$, two significant figures as in the loss percentage $20\,\%$.
**Reasonableness:** The loss is $$
20\,\% \cdot 750\,\text{MWh} = 150\,\text{MWh}
$$, which matches. If the percentage were taken of the energy that arrived, we would get $$
0.20 \cdot 600\,\text{MWh} = 120\,\text{MWh}
$$, which is too little: the sent energy would then be $720\,\text{MWh}$, and $120\,\text{MWh}$ of that is only about $17\,\%$, not $20\,\%$.

## fy2-7-L2-02
**Given:** arrived energy $E_\text{arrived} = 1.20\,\text{GWh}$, efficiency $\eta = 80\,\%$
**Find:** the energy to be fed into the network $E_\text{sent}$ in megawatt-hours
**Principle:** The efficiency of the network tells what share of the sent energy arrives, so the sent energy is the quotient of the arrived energy and the efficiency.
**Formula:** $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$, so $E_\text{sent} = \dfrac{E_\text{arrived}}{\eta}$
**Conversions:** $80\,\% = 80 : 100 = 0.80$ and $1\,\text{GWh} = 1000\,\text{MWh}$, so $1.20\,\text{GWh} = 1.20 \cdot 1000\,\text{MWh} = 1200\,\text{MWh}$.
**Substitution:** $E_\text{sent} = \dfrac{1200\,\text{MWh}}{0.80} = 1500\,\text{MWh}$
**Answer:** $1500\,\text{MWh}$, or $1.5 \cdot 10^3\,\text{MWh}$, two significant figures as in the efficiency $80\,\%$.
**Reasonableness:** The loss is $$
\begin{aligned}
&1500\,\text{MWh} - 1200\,\text{MWh} \\
&= 300\,\text{MWh}
\end{aligned}
$$, which is $20\,\%$ of $1500\,\text{MWh}$. The sent energy is larger than the need, as it should be.

## fy2-7-L2-03
**Given:** energy fed into the network $E_\text{sent} = 2.40\,\text{TWh}$, loss $4.0\,\%$ of the sent energy, time $t = 8760\,\text{h}$
**Find:** the average power of the losses $P_\text{loss}$ in megawatts
**Principle:** The energy lost is the loss percentage of the sent energy. The average power is this energy divided by the time, because power tells the rate at which energy is transferred (chapter *Power: $P = \Delta E/\Delta t$*).
**Formula:** $P = \dfrac{E}{t}$ and $E_\text{loss} = p\, E_\text{sent}$, where $p$ is the loss fraction, so $P_\text{loss} = \dfrac{E_\text{loss}}{t} = \dfrac{p\, E_\text{sent}}{t}$
**Conversions:** $p = 4.0 : 100 = 0.040$ and $1\,\text{TWh} = 1\,000\,000\,\text{MWh}$, so $2.40\,\text{TWh} = 2.40 \cdot 1\,000\,000\,\text{MWh} = 2\,400\,000\,\text{MWh}$.
**Substitution:** $P_\text{loss} = \dfrac{0.040 \cdot 2\,400\,000\,\text{MWh}}{8760\,\text{h}} = \dfrac{96\,000\,\text{MWh}}{8760\,\text{h}} = 10.96\,\text{MW}$
**Answer:** $11\,\text{MW}$, two significant figures, because the loss percentage $4.0\,\%$ is known to two figures (the least precise value).
**Reasonableness:** Estimate: $4\,\%$ of $2400$ is about $100$, and $100\,000\,\text{MWh} : 8760\,\text{h}$ is about $11\,\text{MW}$. So the loss power of the electricity grid is on average about as large as the power of a small power plant.

## fy2-7-L2-04
**Given:** power needed by the building $P_\text{arrived} = 40.0\,\text{kW}$, loss $20\,\%$ of the sent power, time $t = 24\,\text{h}$
**Find:** the energy fed in by the heating plant per day $E_\text{sent}$ in kilowatt-hours
**Principle:** The loss percentage applies to the sent power, so first calculate the sent power using the efficiency. The power is steady, so the energy is obtained from the power and the time.
**Formula:** $\eta = \dfrac{P_\text{arrived}}{P_\text{sent}}$ and $E = Pt$, so $P_\text{sent} = \dfrac{P_\text{arrived}}{\eta}$ and $E_\text{sent} = P_\text{sent}\, t = \dfrac{P_\text{arrived}\, t}{\eta}$
**Conversions:** $\eta = 100\,\% - 20\,\% = 80\,\% = 80 : 100 = 0.80$. A kilowatt times an hour is directly a kilowatt-hour.
**Substitution:** $E_\text{sent} = \dfrac{40.0\,\text{kW} \cdot 24\,\text{h}}{0.80} = \dfrac{960\,\text{kWh}}{0.80} = 1200\,\text{kWh}$
**Answer:** $1200\,\text{kWh}$, or $1.2 \cdot 10^3\,\text{kWh}$, two significant figures as in the loss percentage $20\,\%$ (the least precise value).
**Reasonableness:** Without losses the energy would be $40.0\,\text{kW} \cdot 24\,\text{h} = 960\,\text{kWh}$. The loss is $$
\begin{aligned}
&1200\,\text{kWh} - 960\,\text{kWh} \\
&= 240\,\text{kWh}
\end{aligned}
$$, which is $20\,\%$ of $1200\,\text{kWh}$, and the result is $25\,\%$ larger than the need.

## fy2-7-L2-08
**Find:** in which network more energy is lost per week and why.
**Principle:** The loss is a share of the energy sent into the network: $E_\text{loss} = p\, E_\text{sent}$. The loss percentage alone does not tell the amount of energy lost, because different amounts of energy are sent into the networks.
**Model answer:** More energy is lost in the electricity grid. Reason: the loss is obtained by multiplying the energy sent out by the loss share, so a smaller percentage can give a larger loss when much more energy is sent out. Let us calculate both:

Electricity grid: $E_\text{loss} = 0.040 \cdot 1000\,\text{MWh}$, so $E_\text{loss} = 40\,\text{MWh}$

District heating network: $E_\text{loss} = 0.090 \cdot 300\,\text{MWh}$, so $E_\text{loss} = 27\,\text{MWh}$

The loss of the electricity grid, $40\,\text{MWh}$, is larger than that of the district heating network, $27\,\text{MWh}$, even though the loss percentage of the district heating network is more than double.

The lost energy is transferred as heat to the surroundings: in the electricity grid it has first been converted into thermal energy in the wires, in the district heating network it passes from the hot water through the pipes. Energy does not disappear.

## fy2-7-L3-01
**Given:** energy needed at the destination $E_\text{arrived} = 600\,\text{MWh}$; loss before $9.0\,\%$ and after $6.0\,\%$ of the sent energy
**Find:** the decrease in the energy fed in by the heating plant in megawatt-hours
**Principle:** Customers need the same energy in both cases. A smaller loss means a higher efficiency, so less sent energy is needed. Calculate the sent energy in both cases and subtract.
**Formula:** $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$, so $E_\text{sent} = \dfrac{E_\text{arrived}}{\eta}$, and saving $\Delta E = E_\text{sent,1} - E_\text{sent,2} = E_\text{arrived} \left(\dfrac{1}{\eta_1} - \dfrac{1}{\eta_2}\right)$
**Conversions:** $\eta_1 = 100\,\% - 9.0\,\% = 91.0\,\% = 0.910$ and $\eta_2 = 100\,\% - 6.0\,\% = 94.0\,\% = 0.940$.
**Substitution:**
$$\begin{aligned}
\Delta E &= E_\text{arrived}\left(\dfrac{1}{\eta_1} - \dfrac{1}{\eta_2}\right) \\
&= 600\,\text{MWh}\left(\dfrac{1}{0.910} - \dfrac{1}{0.940}\right) \\
&= 659.3\,\text{MWh} - 638.3\,\text{MWh} \\
&= 21.0\,\text{MWh}
\end{aligned}$$
**Answer:** $21\,\text{MWh}$, two significant figures: the precision of the difference is limited by the loss percentages $9.0\,\%$ and $6.0\,\%$.
**Reasonableness:** The loss decreases by three percentage points, and three per cent of $600\,\text{MWh}$ is $18\,\text{MWh}$. The result $21\,\text{MWh}$ is slightly larger because the percentages are taken of the sent energy, not of $600\,\text{MWh}$.

## fy2-7-L3-02
**Given:** network A: $E_\text{sent,A} = 500\,\text{MWh}$, $\eta_\text{A} = 91.0\,\%$; network B: $E_\text{sent,B} = 520\,\text{MWh}$, $\eta_\text{B} = 85.0\,\%$
**Find:** which network brings more heat to customers and how many megawatt-hours more
**Principle:** For customers, what matters is the energy that arrives, not the energy fed into the network. The arrived energy is the efficiency times the sent energy, so it is calculated for each network separately and compared.
**Formula:** $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$, so $E_\text{arrived} = \eta\, E_\text{sent}$, and difference $\Delta E = E_\text{arrived,A} - E_\text{arrived,B} = \eta_\text{A} E_\text{sent,A} - \eta_\text{B} E_\text{sent,B}$
**Conversions:** $\eta_\text{A} = 91.0 : 100 = 0.910$ and $\eta_\text{B} = 85.0 : 100 = 0.850$. The energies are in the same unit.
**Substitution:** $E_\text{arrived,A} = 0.910 \cdot 500\,\text{MWh} = 455.0\,\text{MWh}$ and $E_\text{arrived,B} = 0.850 \cdot 520\,\text{MWh} = 442.0\,\text{MWh}$, so $\Delta E = 455.0\,\text{MWh} - 442.0\,\text{MWh} = 13.0\,\text{MWh}$
**Answer:** network A brings customers $13.0\,\text{MWh}$ more, three significant figures as in the efficiencies and energies.
**Reasonableness:** Network B feeds in $20\,\text{MWh}$ more, but its loss $$
\begin{aligned}
&520\,\text{MWh} - 442.0\,\text{MWh} \\
&= 78.0\,\text{MWh}
\end{aligned}
$$ is $33.0\,\text{MWh}$ larger than the loss of network A, $45.0\,\text{MWh}$. The difference $$
\begin{aligned}
&33.0\,\text{MWh} - 20\,\text{MWh} \\
&= 13.0\,\text{MWh}
\end{aligned}
$$ matches.

## fy2-7-L3-03
**Given:** loss power $P_\text{loss} = 150\,\text{kW}$ steadily, time $t = 8760\,\text{h}$, annual consumption of one house $E_\text{house} = 20\,\text{MWh}$
**Find:** the number of houses $N$ whose annual consumption the loss corresponds to
**Principle:** The power is steady, so the energy lost in a year is power times time. The number of houses is obtained by comparing this energy with the consumption of one house, and the comparison makes the size of the loss easier to grasp.
**Formula:** $P = \dfrac{E}{t}$, so $E_\text{loss} = P_\text{loss}\, t$, and $N = \dfrac{E_\text{loss}}{E_\text{house}} = \dfrac{P_\text{loss}\, t}{E_\text{house}}$
**Conversions:** $1\,\text{kWh} = 0.001\,\text{MWh}$, so the energy is converted into megawatt-hours in the substitution.
**Substitution:** $N = \dfrac{150\,\text{kW} \cdot 8760\,\text{h}}{20\,\text{MWh}} = \dfrac{1\,314\,000\,\text{kWh}}{20\,\text{MWh}} = \dfrac{1314\,\text{MWh}}{20\,\text{MWh}} = 65.7$
**Answer:** about $66$ houses, two significant figures as in the consumption of a house, $20\,\text{MWh}$ (the least precise value).
**Reasonableness:** Estimate: $$
\begin{aligned}
&150\,\text{kW} \cdot 9000\,\text{h} \\
&\approx 1350\,\text{MWh}
\end{aligned}
$$ and $1350 : 20 \approx 68$, so the result is of the right size. So the small loss power of the pipework corresponds to the whole heating of dozens of houses.

## fy2-7-L1-06
**Find:** why electrical energy is transmitted at a high voltage in the national grid.
**Principle:** In the transmission of electricity, the loss occurs when current heats the conductors. The power of electricity depends on the voltage and the current, so the higher the voltage, the smaller the current that is enough for the same power. A smaller current heats the conductors less.
**Model answer:** At a high voltage, a smaller current is enough for the same power, so the conductors heat up less and the loss becomes smaller.

Voltage does not add energy, and the loss still does not disappear completely: about $4\,\%$ of the sent energy is still lost in the grid. The cause of the loss is not the speed of electricity but the heating of the conductor as current flows.

## fy2-7-L1-07
**Given:** sent energy $E_\text{sent} = 250\,\text{MWh}$ and arrived energy $E_\text{arrived} = 238\,\text{MWh}$
**Find:** the share of the sent energy that is lost, as a percentage
**Principle:** The loss is the difference between the sent and the arrived energy, and the share of the loss is calculated from the sent energy.
**Formula:** $E_\text{sent} = E_\text{arrived} + E_\text{loss}$, so $E_\text{loss} = E_\text{sent} - E_\text{arrived}$, and the share $p = \dfrac{E_\text{loss}}{E_\text{sent}} = \dfrac{E_\text{sent} - E_\text{arrived}}{E_\text{sent}}$
**Conversions:** The quotient is a decimal number, which is converted into a percentage by multiplying by one hundred: $$
\begin{aligned}
0.048 &= 0.048 \cdot 100\,\% \\
&= 4.8\,\%
\end{aligned}
$$.
**Substitution:** $p = \dfrac{250\,\text{MWh} - 238\,\text{MWh}}{250\,\text{MWh}} = \dfrac{12\,\text{MWh}}{250\,\text{MWh}} = 0.048 = 4.8\,\%$
**Answer:** $4.8\,\%$, two significant figures, because the difference $12\,\text{MWh}$ is a two-digit number.
**Reasonableness:** Four per cent of $250\,\text{MWh}$ would be $10\,\text{MWh}$, and the loss $12\,\text{MWh}$ is slightly greater, so $4.8\,\%$ is of the right size. Also $$
\begin{aligned}
&238\,\text{MWh} + 12\,\text{MWh} \\
&= 250\,\text{MWh}
\end{aligned}
$$.

## fy2-7-L1-08
**Given:** sent power $P_\text{sent} = 800\,\text{kW}$ and arrived power $P_\text{arrived} = 728\,\text{kW}$
**Find:** the loss power $P_\text{loss}$ in kilowatts
**Principle:** Power is the rate of energy transfer, so the sent power divides into the arrived power and the lost power in the same way as energy does.
**Formula:** $P_\text{sent} = P_\text{arrived} + P_\text{loss}$, so $P_\text{loss} = P_\text{sent} - P_\text{arrived}$
**Conversions:** Not needed: both powers are in kilowatts.
**Substitution:** $P_\text{loss} = 800\,\text{kW} - 728\,\text{kW} = 72\,\text{kW}$
**Answer:** $72\,\text{kW}$, two significant figures, because the precision of the difference is limited by the power $728\,\text{kW}$ in whole kilowatts.
**Reasonableness:** The share of the loss is $72\,\text{kW} : 800\,\text{kW} = 0.090 = 9.0\,\%$, which is a typical loss of a district heating network. Also $$
728\,\text{kW} + 72\,\text{kW} = 800\,\text{kW}
$$.

## fy2-7-L2-05
**Given:** from the table, the sent energies of four months $820$, $760$, $640$ and $430\,\text{MWh}$ and the arrived energies $745$, $692$, $577$ and $381\,\text{MWh}$
**Find:** the share $p$ of the loss over the whole period as a percentage; the monthly shares and an explanation
**Principle:** The share of the loss over the whole period is calculated from the sent energy of the whole period, so the energies are added up first. The average of the monthly percentages is not used, because the energies of the months differ in size.
**Formula:** $E_\text{loss} = E_\text{sent} - E_\text{arrived}$ and $p = \dfrac{E_\text{loss}}{E_\text{sent}}$
**Conversions:** The quotient is converted into a percentage by multiplying by one hundred. The energies are in the same unit, megawatt-hours.
**Substitution:** The sum of the sent energies is $2650\,\text{MWh}$ and that of the arrived energies $2395\,\text{MWh}$. So $E_\text{loss} = 2650\,\text{MWh} - 2395\,\text{MWh} = 255\,\text{MWh}$ and $p = \dfrac{255\,\text{MWh}}{2650\,\text{MWh}} = 0.0962 = 9.62\,\%$
**Answer:** $9.62\,\%$, three significant figures, because the energies are given with three digits (example data set). The monthly share of the loss is $9.1\,\%$ in January, $8.9\,\%$ in February, $9.8\,\%$ in March and $11\,\%$ in April, so it is greatest in April.

Explanation: the need for heat decreases in spring. The energy fed in decreases ($820 \to 430\,\text{MWh}$) by about $48\,\%$, but the loss ($75 \to 49\,\text{MWh}$) only by about $35\,\%$. The loss decreases less because the pipes are hot and the ground is cold in spring too, so the loss is a greater share of a smaller energy.

**Reasonableness:** The monthly shares are between $8.9\,\%$ and $11\,\%$, so the $9.62\,\%$ of the whole period lies between them. Also $$
\begin{aligned}
&2395\,\text{MWh} + 255\,\text{MWh} \\
&= 2650\,\text{MWh}
\end{aligned}
$$.

## fy2-7-L2-06
**Given:** transmitted power $100\,\text{MW}$; the loss power at voltages $20$, $40$, $80$ and $160\,\text{kV}$ is $16$, $4.0$, $1.0$ and $0.25\,\text{MW}$
**Find:** the loss power $P_\text{loss}$ at a voltage of $320\,\text{kV}$ in megawatts, and the justification
**Principle:** A regularity is looked for in the table: the loss powers at consecutive voltages are compared, each voltage being double the previous one. It is assumed that the power line and the transmitted power $100\,\text{MW}$ stay the same, so the same pattern continues and the next value can be estimated.
**Formula:** When the voltage doubles, the loss power is divided by $k$: $k = \dfrac{P_\text{loss,previous}}{P_\text{loss,next}}$, and the estimate is $P_\text{loss,320} = \dfrac{P_\text{loss,160}}{k}$
**Conversions:** Not needed: the voltages are in kilovolts and the powers in megawatts. The voltage $320\,\text{kV}$ is double the voltage $160\,\text{kV}$.
**Substitution:** $k = \dfrac{16\,\text{MW}}{4.0\,\text{MW}} = \dfrac{4.0\,\text{MW}}{1.0\,\text{MW}} = \dfrac{1.0\,\text{MW}}{0.25\,\text{MW}} = 4.0$, so $P_\text{loss,320} = \dfrac{0.25\,\text{MW}}{4.0} = 0.0625\,\text{MW}$
**Answer:** about $0.063\,\text{MW}$, two significant figures as in the table value $0.25\,\text{MW}$. When the voltage is doubled, the loss power becomes one quarter.

The values in the table are idealised model values in which the loss power is inversely proportional to the square of the voltage. Justification: at a higher voltage the same power is transmitted with a smaller current, and a smaller current heats the conductors less.

When the voltage doubles, the current halves, and the loss decreases faster than the current: a current half as great gives a quarter of the loss.

**Reasonableness:** The voltage increases sixteen-fold between $20\,\text{kV}$ and $320\,\text{kV}$, and the loss power falls by a factor of $256$, because $$
\begin{aligned}
&16\,\text{MW} : 0.0625\,\text{MW} \\
&= 256
\end{aligned}
$$. The result is smaller than $0.25\,\text{MW}$ but positive, as it should be, and it continues the pattern of the table.

## fy2-7-L2-07
**Find:** which answer corrects the claim “electricity travels at the speed of light, so there are no losses”.
**Principle:** The transmission loss occurs when current heats the conductors: part of the electrical energy is converted into thermal energy of the conductors, which is transferred as heat to the surroundings. The loss does not depend on how fast the energy is transferred. Energy also does not disappear but is converted into a form that is useless to the user.
**Model answer:** The claim is wrong, because speed does not tell about losses. The current heats the conductor, and this heat does not reach the user, so less energy arrives than is sent.

The loss is not the disappearance of energy: electrical energy is converted into thermal energy of the conductor, which is transferred as heat to the surroundings.

About $4\,\%$ of the sent energy is lost in the electricity grid, and that is why a high voltage, which reduces the current, reduces the loss.

## fy2-7-L3-04
**Given:** from the table, the loss powers: external walls $2.4\,\text{kW}$, roof (top-floor ceiling) $1.5\,\text{kW}$, windows $1.8\,\text{kW}$; reductions $50\,\%$, $60\,\%$ and $40\,\%$; loss of the district heating network $20\,\%$ of the sent energy; time $t = 5000\,\text{h}$
**Find:** the energy that the best improvement saves at the heating plant in megawatt-hours; the justification of the choice
**Principle:** An improvement reduces the loss power by a certain share, and energy is obtained from power and time. The saving of the house is heat that has arrived. The loss of the network is calculated from the sent energy, so the saving of the heating plant is the saving of the house divided by the efficiency.
**Formula:** $\Delta P = r\, P_\text{loss}$, $\Delta E_\text{house} = \Delta P\, t$ and $\eta = \dfrac{E_\text{arrived}}{E_\text{sent}}$, so $\Delta E_\text{plant} = \dfrac{\Delta E_\text{house}}{\eta} = \dfrac{r\, P_\text{loss}\, t}{\eta}$
**Conversions:** $\eta = 100\,\% - 20\,\% = 80\,\% = 0.80$ and $r$ is the reduction as a decimal number, for example $50\,\% = 0.50$. A kilowatt times an hour is directly a kilowatt-hour, and $1000\,\text{kWh} = 1\,\text{MWh}$.
**Substitution:** A: $\Delta P = 0.50 \cdot 2.4\,\text{kW} = 1.2\,\text{kW}$ and $\Delta E_\text{house} = 1.2\,\text{kW} \cdot 5000\,\text{h} = 6000\,\text{kWh}$. B: $$
\begin{aligned}
&0.40 \cdot 1.8\,\text{kW} \cdot 5000\,\text{h} \\
&= 3600\,\text{kWh}
\end{aligned}
$$. C: $$
\begin{aligned}
&0.60 \cdot 1.5\,\text{kW} \cdot 5000\,\text{h} \\
&= 4500\,\text{kWh}
\end{aligned}
$$. A saves the most, and $\Delta E_\text{plant} = \dfrac{0.50 \cdot 2.4\,\text{kW} \cdot 5000\,\text{h}}{0.80} = \dfrac{6.0\,\text{MWh}}{0.80} = 7.5\,\text{MWh}$
**Answer:** $7.5\,\text{MWh}$, two significant figures as in the loss power $2.4\,\text{kW}$.

Choice: insulating the external walls, because the loss power of the walls is the greatest and its reduction of $50\,\%$ is large, so the saving of $6000\,\text{kWh}$ beats improvements B ($3600\,\text{kWh}$) and C ($4500\,\text{kWh}$).

The extra saving of the plant is a result of this model: it follows from the assumption that the loss of the network is always $20\,\%$ of the sent energy. The loss of a real pipe depends mainly on its temperature and hardly at all on the demand of one house, so in practice the extra saving may be smaller. In the model the saving of the plant is greater than the saving of the house, because the heat that the house needs passes through the network: when the house needs $6.0\,\text{MWh}$ less, the plant also saves the part that would be lost on the way.

The improvement should be aimed at the greatest loss, and in reality the price and the effect on living also influence the decision.

**Reasonableness:** The part of the saving that is the loss of the network is $$
\begin{aligned}
&7.5\,\text{MWh} - 6.0\,\text{MWh} \\
&= 1.5\,\text{MWh}
\end{aligned}
$$, and $1.5\,\text{MWh} : 7.5\,\text{MWh} = 0.20 = 20\,\%$, as the loss of the network. The total loss power of the house, $8.0\,\text{kW}$, is more than $1.2\,\text{kW}$, so the saving is a sensible part of it.

## fy2-7-L3-05
**Given:** from the table, the durations of the periods $7$, $5$, $7$ and $5\,\text{h}$, the fed-in powers $18$, $42$, $50$ and $66\,\text{MW}$, and the loss shares $1.5\,\%$, $3.5\,\%$, $4.2\,\%$ and $5.5\,\%$
**Find:** the share $p$ of the energy fed in that is lost during the day, as a percentage; the comparison and the justification
**Principle:** The power is steady during each period, so the energy fed in during a period is power times time. The loss is the loss share of the period times the energy fed in during the period.

The share for the whole day is obtained from the sums, not from the average of the percentages of the periods, because different amounts of energy are fed in during the periods.

**Formula:** $E_\text{sent} = P_\text{sent}\, t$, $E_\text{loss} = p_i\, E_\text{sent}$ for period $i$, and for the whole day $p = \dfrac{E_\text{loss,total}}{E_\text{sent,total}}$
**Conversions:** The loss shares are converted into decimal numbers, for example $1.5\,\% = 1.5 : 100 = 0.015$. A megawatt times an hour is directly a megawatt-hour.
**Substitution:** The energies fed in during the periods (hours · megawatts = megawatt-hours) and the losses (share · energy, in megawatt-hours) are
```latex
\begin{aligned}
E_1 &= 7 \cdot 18 = 126\,\text{MWh} \\
H_1 &= 0.015 \cdot 126 = 1.89\,\text{MWh} \\
E_2 &= 5 \cdot 42 = 210\,\text{MWh} \\
H_2 &= 0.035 \cdot 210 = 7.35\,\text{MWh} \\
E_3 &= 7 \cdot 50 = 350\,\text{MWh} \\
H_3 &= 0.042 \cdot 350 = 14.70\,\text{MWh} \\
E_4 &= 5 \cdot 66 = 330\,\text{MWh} \\
H_4 &= 0.055 \cdot 330 = 18.15\,\text{MWh}
\end{aligned}
```
The sum of the energies fed in is $1016\,\text{MWh}$ and the sum of the losses $42.09\,\text{MWh}$. So $p = \dfrac{42.09\,\text{MWh}}{1016\,\text{MWh}} = 0.0414 = 4.1\,\%$
**Answer:** $4.1\,\%$, two significant figures as in the loss shares (example data set). The result is close to the loss of about $4\,\%$ in the Finnish electricity grid (Finnish Energy, 2024), that is, of the same order of magnitude.

The lost energy is greatest in the period 19–24, when $18.15\,\text{MWh}$ is lost, about $43\,\%$ of the loss of the whole day.

A greater power requires a greater current, and the loss grows faster than the current (a doubled current gives about a fourfold loss), so the loss grows faster than the power fed in, and its share increases.

**Reasonableness:** The ordinary average of the loss shares of the periods would be $3.7\,\%$, which is too small, because a lot of energy is fed in during the evening and the share is then the greatest. The result $4.1\,\%$ lies between the shares $1.5\,\%$ and $5.5\,\%$, and $$
\begin{aligned}
&0.041 \cdot 1016\,\text{MWh} \\
&\approx 42\,\text{MWh}
\end{aligned}
$$ matches the sum $42.09\,\text{MWh}$.

## fy2-7-L1-09
**Given:** energy fed into the grid $E_\text{sent} = 500\,\text{kWh}$; loss $4.0\,\%$ of the energy fed in; conversion from the MAFY table (Yksikkömuunnoksia, energy/work, kilowatt-hour) $1\,\text{kWh} = 3.6 \cdot 10^{6}\,\text{J}$
**Find:** the energy lost $E_\text{loss}$ in megajoules
**Principle:** The loss is a given share of the energy fed into the grid. We first calculate it in kilowatt-hours and then convert it to joules.
**Formula:** $p = \dfrac{E_\text{loss}}{E_\text{sent}}$, so $E_\text{loss} = p\, E_\text{sent}$
**Conversions:** $4.0\,\% = 0.040$ and $1\,\text{kWh} = 3.6 \cdot 10^{6}\,\text{J} = 3.6\,\text{MJ}$.
**Substitution:** $E_\text{loss} = 0.040 \cdot 500\,\text{kWh} = 20\,\text{kWh}$ and $20\,\text{kWh} \cdot 3.6\,\tfrac{\text{MJ}}{\text{kWh}} = 72\,\text{MJ}$
**Answer:** $72\,\text{MJ}$, two significant figures like the loss percentage $4.0\,\%$. The conversion factor is from the MAFY table (Yksikkömuunnoksia); the conversion $1\,\text{kWh} = 3.6\,\text{MJ}$ is exact, and the answer is accepted within about $\pm 4\,\%$.
**Reasonableness:** One kilowatt-hour is $3.6\,\text{MJ}$, so $20\,\text{kWh}$ is about $20 \cdot 4 = 80\,\text{MJ}$ reduced a little. The result $72\,\text{MJ}$ fits.

## fy2-7-L2-09
**Given:** energy fed into each network $E_\text{sent} = 250\,\text{MWh}$; the loss shares are read from the figure
**Find:** the difference of the losses $\Delta E$ in megawatt-hours
**Principle:** The loss is a share of the energy fed into the network. We calculate the loss of each network and subtract the loss of the electricity grid from that of the district heating network.
**Reading the graph:** From the flow of the electricity grid $4\,\%$ branches off as a loss, and from the flow of the district heating network $9\,\%$. The energy fed in is $100\,\%$ in both, so the shares can be used directly.
**Formula:** $E_\text{loss} = p\, E_\text{sent}$ and $\Delta E = E_\text{loss,dh} - E_\text{loss,el}$, so $\Delta E = (p_\text{dh} - p_\text{el})\, E_\text{sent}$
**Conversions:** $9\,\% = 0.09$ and $4\,\% = 0.04$.
**Substitution:** $\Delta E = (0.09 - 0.04) \cdot 250\,\text{MWh} = 0.05 \cdot 250\,\text{MWh} = 12.5\,\text{MWh}$
**Answer:** $\Delta E \approx 13\,\text{MWh}$ (calculated $12.5\,\text{MWh}$), two significant figures, because the percentages in the figure, $9\,\%$ and $4\,\%$, are rounded to whole percent.
**Reasonableness:** The difference of the shares is $9\,\% - 4\,\% = 5\,\%$, and $5\,\%$ of $250\,\text{MWh}$ is $12.5\,\text{MWh}$. More is lost in the district heating network, as the wider loss flow in the figure shows.
## fy2-7-L2-10
**Given:** from the table (Fingrid, read 16 November 2026 at 10:48) consumption power $P_\text{c} = 11\,603\,\text{MW}$, production power $P_\text{p} = 11\,341\,\text{MW}$, net import $210\,\text{MW}$ (the table value is $-210\,\text{MW}$, because import is negative), wind power $5571\,\text{MW}$ and nuclear power $2594\,\text{MW}$; the time interval $\Delta t = 1\,\text{h}$ is set by the task and exact.
**Find:** a) the difference between consumption power and production power compared with the net import; b) the energy consumed $E$ in $\text{GWh}$; c) the shares of wind and nuclear power in the production
**Principle:** Power is energy divided by time, $P = \Delta E : \Delta t$, so at a steady power $E = P\,\Delta t$. The consumption power in the table is the reading of one moment; when it is assumed to stay the same for an hour, the formula for a steady power applies. A share is the ratio of a part to the whole.
**Formula:** $P = \dfrac{\Delta E}{\Delta t}$, so $E = P\,\Delta t$, hence $E = P_\text{c}\,\Delta t$. In part a) the difference is $\Delta P = P_\text{c} - P_\text{p}$ and in part c) the share is $p = P_\text{source} : P_\text{p}$.
**Conversions:** $1\,\text{MW} \cdot 1\,\text{h} = 1\,\text{MWh}$ and $1000\,\text{MWh} = 1\,\text{GWh}$.
**Substitution:** b)

$$\begin{aligned} E &= 11\,603\,\text{MW} \cdot 1\,\text{h} \\ &= 11\,603\,\text{MWh} \\ &= 11.603\,\text{GWh} \end{aligned}$$

a) $\Delta P = 11\,603\,\text{MW} - 11\,341\,\text{MW} = 262\,\text{MW}$, and the net import is $210\,\text{MW}$. c) Wind power $p = 5571\,\text{MW} : 11\,341\,\text{MW} = 0.491$ and nuclear power $p = 2594\,\text{MW} : 11\,341\,\text{MW} = 0.229$.
**Answer:** b) $E \approx 11.6\,\text{GWh}$, three significant figures. The time $1\,\text{h}$ is exact, but the small inaccuracy of real-time measurements shows in the difference $262\,\text{MW} - 210\,\text{MW} = 52\,\text{MW}$ in part a), about $0.45\,\%$ of the consumption, so relying on more figures is not justified.

In addition: a) The consumption is $262\,\text{MW}$, about $2.3\,\%$ more than the production. The net import of $210\,\text{MW}$ is almost as large as this difference; the remaining $52\,\text{MW}$ comes from small differences between real-time measurements. c) Wind power is about $49\,\%$ and nuclear power about $23\,\%$ of the production. These are shares of one moment, not annual averages.
**Reasonableness:** The result is $11\,603\,\text{MWh}$, and $1\,\text{GWh} = 1000\,\text{MWh}$, so the conversion is right. The shares $0.491$ and $0.229$ add up to less than $1$, as they should, because there are other sources too. The model assumes that the power stays the same for an hour, but consumption changes all the time, so the result is an estimate.

## fy2-7-L2-11
**Asked:** the order of magnitude of the yearly electrical energy $E$ of a household, in joules.

**Principle:** Energy is power times time, $E = Pt$, when the power is constant or when the mean power is used. The mean power describes the use over the whole year. A kilowatt-hour is converted to joules because the order of magnitude is asked in joules. For an order of magnitude it is enough that the numbers have the right power of ten and the units are right.

**Model answer:** The energy is estimated from the mean power and the length of a year.

**Assumptions.** The mean power $P = 0.5\,\text{kW}$ is given. The length of a year is $t = 365\cdot 24\,\text{h} = 8760\,\text{h}$. The mean power of flats varies, so the calculation should also be done with the extremes $P = 0.25\ldots0.9\,\text{kW}$ (from a small flat for one person to a flat for a big family, no electric heating).

**Conversion.** $1\,\text{kWh} = 3.6\cdot10^{6}\,\text{J}$ (given in the task), because $1\,\text{kW} = 1000\,\text{W}$ and $1\,\text{h} = 3600\,\text{s}$.

**Formula in symbols.** $E = Pt$.

**Estimate in your head.** $P \approx 0.5\,\text{kW}$ and $t \approx 9000\,\text{h}$ give $E \approx 4500\,\text{kWh}$, and $4500\cdot 3.6\cdot10^{6}\,\text{J} \approx 1.6\cdot10^{10}\,\text{J}$.

**Closer calculation.** $E = Pt$ gives $E = 4380\,\text{kWh}$. With the conversion $E = 1.58\cdot10^{10}\,\text{J}$. The factor $1.6$ is below $3$, so the order of magnitude is $10^{10}\,\text{J}$.

**Answer:** $10^{10}\,\text{J}$.

**Reasonableness:** With the extremes $0.25\ldots0.9\,\text{kW}$ the energy is $7.9\cdot10^{9}\ldots2.8\cdot10^{10}\,\text{J}$, always the same order of magnitude $10^{10}\,\text{J}$. The result $4380\,\text{kWh}$ is a few thousand kilowatt-hours, which suits a large flat. The joule is a small unit: $1\,\text{kWh}$ is already $3.6\,\text{MJ}$, so a year takes about $16\,\text{GJ}$.

## fy2-7-L1-10
**Find:** the parts of the route of electricity in the correct order.
**Principle:** Electricity is sent over a long distance at a high voltage, and the voltage is changed with transformers.
**Model answer:** After the power station a transformer raises the voltage, the electricity travels a long distance in the power lines of the national grid, and closer to the user transformers lower the voltage, finally to the $230\,\text{V}$ of the wall socket.

## fy2-7-L2-12
**Find:** a diagram of the routes of the electricity and the heat.
**Principle:** Electrical energy is carried in the electricity grid and thermal energy as hot water in the district heating network. In both, part of the energy is transferred to the surroundings as heat on the way.
**Model answer:** The electricity route: plant → step-up transformer → power line → step-down transformers → wall socket at home. The heat route: plant → district heating supply pipe (hot water) → heat exchanger or heating system of the home → return pipe (cooled water) → plant. Heat is transferred to the surroundings from the power lines, transformers and pipes. It is also right to mark that heat is transferred to the surroundings at the plant, for example with the flue gases.

Assess your answer: (1) the electricity and the heat have their own routes, (2) the transformers are in the correct order, (3) the water returns to the plant in a return pipe, (4) the losses are marked on both routes.

## fy2-7-L2-13
**Find:** the errors in the diagram and how to correct them.
**Principle:** The voltage is raised before a long transmission distance, and district heating water circulates in a closed network.
**Model answer:** The first error: the transformer after the power station must raise the voltage, so that the electricity can be sent a long distance at a high voltage. The second error: a return pipe must lead from the home to the heating plant, along which the cooled water flows back to be heated.

Assess your answer: (1) you found both errors, (2) you suggested a correction for each, (3) you justified the corrections.

## fy2-7-L2-14
**Find:** a justification for a high transmission voltage and for why the voltage is lowered before the homes.
**Principle:** The higher the voltage, the smaller the current needed for the same power. A conductor warms up more, the larger the current in it.
**Model answer:** If the same power is sent at a voltage of $20\,\text{kV}$, the current must be much larger than at, for example, $110\,\text{kV}$. A large current heats similar wires much more, so a much larger share of the energy is transferred to the surroundings as heat than at a high voltage. At a high voltage the current and the losses stay smaller. Home appliances are designed for $230\,\text{V}$. Even that can be deadly, but a voltage of tens or hundreds of kilovolts would require much thicker insulation and long safety distances in the home. That is why the voltage is lowered with transformers before the user.

Assess your answer: (1) a high voltage means a smaller current for the same power, (2) a smaller current heats the wires less, (3) you justify why a low voltage is brought into the home.

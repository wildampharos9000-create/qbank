---
type: drill-set
generated: drill_to_md
drill: ppe-variable-load-alco
area: Power and Industrial Plant Engineering (PIPE)
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "Agulan Lesson 3.0 & ALCO Variable Load Problems"
companion: "[[Variable Load Problems]]"
tags:
  - drill
---
# Variable Load Problems - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[Variable Load Problems]].

## Formulas from memory

> [!question]- VLF1. Load factor
> $\text{LF} = \dfrac{\text{Average load}}{\text{Peak load}} = \dfrac{\text{kWh}}{\text{MD}\times\text{hours}}$

> [!question]- VLF2. Annual capacity factor
> $\text{CF} = \dfrac{\text{Annual kWh}}{\text{Capacity (kW)}\times 8760}$

> [!question]- VLF3. Use factor
> $\dfrac{\text{kWh}}{\text{Capacity}\times\text{hours of operation}}$

> [!question]- VLF4. Hours of operation from the two factors
> $t = 8760\,\dfrac{\text{CF}}{\text{Use factor}}$

> [!question]- VLF5. Reserve over peak
> $\text{Plant capacity} - \text{Peak load}$

> [!question]- VLF6. Average load from daily energy
> $\text{kWh per day}/24$

> [!question]- VLF7. Capacity factor from load factor
> $\text{CF} = \text{LF}\times\text{UF}$, UF = maximum demand / capacity

> [!question]- VLF8. Hours in a day, month (30 days), year, leap year
> 24; 720; 8760; 8784

> [!question]- VLF9. Demand factor
> $\text{DF} = \dfrac{\text{Maximum demand}}{\text{Connected load}}$ ($\le 1$)

> [!question]- VLF10. Diversity factor
> $\text{DivF} = \dfrac{\sum \text{individual maximum demands}}{\text{Maximum simultaneous demand}}$ ($\ge 1$)

> [!question]- VLF11. Generation cost per kWh from annual fixed charges and running cost
> $\text{Cost/kWh} = \dfrac{\text{Annual fixed charges}}{\text{Annual kWh}} + \text{running cost per kWh}$

> [!question]- VLF12. Straight-line and sinking-fund annual depreciation
> Straight line: $D = \dfrac{P - S}{n}$; sinking fund: $q = \dfrac{(P - S)\,i}{(1 + i)^n - 1}$


## Problems with fresh numbers

### VLA1

A 50 MW power plant has an average load of 31500 kW and a load factor of 0.7.

> [!question]- Part 1. Find the peak load.
> **Hint**
>
> $\text{LF} = \text{average}/\text{peak}$
>
> **Work**
>
> $\text{Peak} = 31500/0.7$ kW $= 45.00$ MW
>
> **Answer:** $Peak = 45.00$ MW

> [!question]- Part 2. Find the reserve over peak.
> **Hint**
>
> plant capacity less peak load
>
> **Work**
>
> $\text{Reserve} = 50 - 45.00 = 5.00$ MW
>
> **Answer:** $Reserve = 5.000$ MW

### VLA2

The daily energy produced in a certain power plant is 600000 kWh. The plant capacity is 30 MW.

> [!question]- Part 1. Find the daily average load.
> **Hint**
>
> energy divided by 24 h
>
> **Work**
>
> $\text{Average} = 600000/24 = 25.00$ MW
>
> **Answer:** $Average load = 25.00$ MW

> [!question]- Part 2. Find the daily plant factor (average load over capacity).
> **Hint**
>
> average load / capacity
>
> **Work**
>
> $\text{Plant factor} = 25.00/30 = 0.833$
>
> **Answer:** $Plant factor = 0.8333$

### VLA3

The annual energy produced in a 90 MW power plant is 438 GWh (438 million kWh).

> [!question]- Part 1. Find the annual capacity factor.
> **Hint**
>
> $\text{CF} = E/(C\times 8760)$ with $E$ in MWh and $C$ in MW
>
> **Work**
>
> $\text{CF} = 438\times 1000/(90\times 8760) = 0.556$
>
> **Answer:** $CF = 0.5556$

> [!question]- Part 2. Find the equivalent full-load hours.
> **Hint**
>
> $\text{CF}\times 8760$
>
> **Work**
>
> $h = 0.556\times 8760 = 4,867$ h
>
> **Answer:** $h = 4,867$ h

### VLA4

A power plant has a use factor of 0.6 and a capacity factor of 0.44.

> [!question]- Part 1. How many hours did it operate during the year?
> **Hint**
>
> $t = 8760\,\text{CF}/\text{UF}$
>
> **Work**
>
> $t = 8760(0.44/0.6) = 6,424.0$ h
>
> **Answer:** $t = 6,424.0$ h

> [!question]- Part 2. How many days is that?
> **Hint**
>
> divide by 24
>
> **Work**
>
> $t/24 = 267.7$ days
>
> **Answer:** $days = 267.7$ days

### VLA5

A station of 100 MW capacity has a maximum demand of 80 MW and an annual load factor of 0.4.

> [!question]- Part 1. Find the annual energy.
> **Hint**
>
> $E = \text{LF}\times\text{MD}\times 8760$
>
> **Work**
>
> $E = 0.4\times80\times 8760 = 280,320$ MWh
>
> **Answer:** $E = 280,320$ MWh

> [!question]- Part 2. Find the capacity factor.
> **Hint**
>
> $\text{CF} = \text{LF}\times\text{MD}/\text{capacity}$
>
> **Work**
>
> $\text{CF} = 0.320$
>
> **Answer:** $CF = 0.3200$

> [!question]- Part 3. Find the reserve over peak.
> **Hint**
>
> capacity less maximum demand
>
> **Work**
>
> $100 - 80 = 20$ MW
>
> **Answer:** $Reserve = 20.00$ MW

### VLA6

A plant with an installed capacity of 30000 kW has a utilization factor of 0.8 and a capacity factor of 0.6.

> [!question]- Part 1. Find the load factor in percent.
> **Hint**
>
> $\text{CF} = \text{LF}\times\text{UF}$, so $\text{LF} = \text{CF}/\text{UF}$
>
> **Work**
>
> $\text{LF} = 0.6/0.8 = 0.7500 = 75.00\%$
>
> **Answer:** $LF = 75.00$ %

> [!question]- Part 2. Find the maximum demand and average load in kW.
> **Hint**
>
> $\text{MD} = \text{UF}\times C$; $\text{Avg} = \text{CF}\times C$
>
> **Work**
>
> $\text{MD} = 24,000$ kW; $\text{Avg} = 18,000$ kW
>
> **Answer:** $MD = 24,000$ kW; $Average load = 18,000$ kW

### VLA7

A generating station supplies four regions with peak loads of 12 MW, 5 MW, 8 MW, and 9 MW. The diversity factor at the station is 1.6 and the annual load factor is 0.65.

> [!question]- Part 1. Find the maximum demand on the station.
> **Hint**
>
> $\text{MD} = (\sum \text{regional peaks})/\text{DivF}$
>
> **Work**
>
> $\text{MD} = 34/1.6 = 21.25$ MW
>
> **Answer:** $MD = 21.25$ MW

> [!question]- Part 2. Find the annual energy supplied in MWh.
> **Hint**
>
> $E = \text{LF}\times\text{MD}\times 8760$
>
> **Work**
>
> $E = 0.65\times 21.25\times 8760 = 120,998$ MWh
>
> **Answer:** $E = 120,998$ MWh

> [!question]- Part 3. Find the recommended installed capacity with a 20% growth margin.
> **Hint**
>
> $C = 1.20\times\text{MD}$
>
> **Work**
>
> $C = 1.20(21.25) = 25.50$ MW
>
> **Answer:** $Capacity = 25.50$ MW

### VLA8

A power station with a maximum demand of 40 MW cost PHP 3.6 billion to build. Annual fixed charges are 0.12 of capital cost, running cost is PHP 3.5/kWh, and the annual load factor is 0.7.

> [!question]- Part 1. Find the fixed charge component in PHP/kWh.
> **Hint**
>
> $F = (\text{fcr})(\text{capital cost})$; $E = \text{LF}\times\text{MD}\times 8760$
>
> **Work**
>
> $F = 432.0$ million PHP/yr; $E = 245.28$ million kWh/yr; $F/E = 1.76$ PHP/kWh
>
> **Answer:** $Fixed/kWh = 1.761$ PHP/kWh

> [!question]- Part 2. Find the total cost of generation in PHP/kWh.
> **Hint**
>
> add running cost per kWh
>
> **Work**
>
> $\text{Total} = 1.76 + 3.5 = 5.26$ PHP/kWh
>
> **Answer:** $Total cost = 5.261$ PHP/kWh


## Terms

> [!question]- VLT1. Load factor, at most what?
> 1; equal to 1 only for a constant load.

> [!question]- VLT2. Diversity factor, at least what?
> 1; equal to 1 when all the maxima occur together.

> [!question]- VLT3. Use factor against capacity factor
> Use factor divides by hours of operation, so it is at least the capacity factor.

> [!question]- VLT4. Reserve over peak
> Plant capacity less the peak load.

> [!question]- VLT5. Utilization factor
> Maximum demand over rated capacity.

> [!question]- VLT6. Operation factor
> Hours of service over hours in the period.

> [!question]- VLT7. Plant factor
> Average load over the rating of the equipment; the same as the capacity factor.

> [!question]- VLT8. Base-load vs peak-load plant cost structure
> Base-load: high capital cost, low running cost, high load factor. Peak-load: low capital cost, high running cost, low load factor.

> [!question]- VLT9. Cold, hot and spinning reserve
> Cold: available but not running. Hot: running but not in service. Spinning: running, synchronized and connected to the bus, ready to take load.

> [!question]- VLT10. Firm, prime and dump power
> Firm: always available even in emergency; prime: maximum power constantly available for conversion; dump: surplus hydro power above load requirements.


## Theory check

> [!question]- VLQ1. Which quantity does a 'load factor' problem want first when given average load and capacity?
> The peak load, average over load factor; capacity enters only for the reserve.

> [!question]- VLQ2. A stem gives kWh and a capacity in MW. What is the usual slip?
> A factor of 1000; put both in kW or both in MW.

> [!question]- VLQ3. What hours go with 'daily' and 'annual'?
> 24 and 8760 (8784 in a leap year).

> [!question]- VLQ4. Can a computed use factor be below the capacity factor?
> No. If it is, the ratio was inverted.

> [!question]- VLQ5. Given CF and use factor, what follows without the energy?
> The hours of operation, 8760 CF/UF.

> [!question]- VLQ6. What do higher load factor and diversity factor do to cost per kWh?
> Both lower it.

> [!question]- VLQ7. Which reserve covers the sudden trip of the largest running unit, and why?
> Spinning reserve, because it is already synchronized and connected to the bus and picks up load within seconds before frequency collapses.

> [!question]- VLQ8. How do demand factor and diversity factor act when moving upstream from consumers to the station?
> Demand factor multiplies connected load; diversity factor divides the sum of individual maximum demands. Going back toward consumers, both operations reverse.

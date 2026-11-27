---
type: drill-set
generated: drill_to_md
drill: ppe-variable-load-alco
area: Power and Industrial Plant Engineering
subject: Power Plant Engineering
semester: 4th Year - 1st Semester
topic: "ALCO Variable Load Problems 1 to 4"
companion: "[[P4C.7 Variable Load Problems]]"
board-subject: PIPE
tags:
  - drill
---
# Variable Load Problems (ALCO board items) - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[P4C.7 Variable Load Problems]].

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

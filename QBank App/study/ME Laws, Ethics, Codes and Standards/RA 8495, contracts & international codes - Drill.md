---
type: drill-set
generated: drill_to_md
drill: melaw-ra-8495-contracts-and-international
area: Mathematics, Engineering Economics and Basic Engineering Sciences (MESL)
subject: ME Laws, Ethics, Codes and Standards
semester: 4th Year - 2nd Semester
topic: "RA 8495, contracts & international codes"
companion: "[[RA 8495, contracts & international codes - Reviewer]]"
tags:
  - drill
---
# RA 8495, contracts & international codes - Drill

> [!abstract] How to use this
> - Open the question folds only after you have written your own answer.
> - Recall items: write the formula or the sentence first, then check.
> - Problems: one set of numbers is printed here. The Drill tab of the app draws new numbers each time; use it to practise.
> - Read first: [[RA 8495, contracts & international codes - Reviewer]].

## Formulas from memory

> [!question]- RCF1. Statutory total installed plant capacity under RA 8495 Sec. 3(d) and kW-to-hp conversion
> $$P_{\text{total}} = \sum P_{\text{prime movers}}$$ in kW (including standby prime movers, excluding driven machines), with $1\text{ hp} = 0.7457\text{ kW}$ ($P_{\text{hp}} = P_{\text{kW}} / 0.7457$).

> [!question]- RCF2. RA 8495 Sec. 34 plant-operation capacity tiers (kW and hp)
> Tier 1: $100\text{ to }300\text{ kW}$ ($134.1\text{ to }402.3\text{ hp}$) requires CPM, RME, or PME; Tier 2: $>300\text{ to }2000\text{ kW}$ ($>402.3\text{ to }2682\text{ hp}$) requires RME or PME; Tier 3: $>2000\text{ kW}$ ($>2682\text{ hp}$) requires PME in responsible charge.

> [!question]- RCF3. Cost-Plus-Incentive-Fee (CPIF) contractor fee and owner payout with a Guaranteed Maximum Price (GMP)
> $$F = F_T + s_c(C_T - C_{\text{actual}})$$ and $$P_{\text{owner}} = \min(C_{\text{actual}} + F,\ \text{GMP})$$ where $s_c$ is the contractor's share fraction. If capped at GMP, effective fee is $F_{\text{eff}} = \text{GMP} - C_{\text{actual}}$.

> [!question]- RCF4. RA 9184 Sec. 68 daily liquidated damages and contract rescission cap
> $$\text{LD}_{\text{daily}} = 0.001 \times C_{\text{unperformed}}$$ ($1/10$ of $1\%$ of the unperformed portion per day), with termination/rescission cap at $$\text{LD}_{\text{cap}} = 0.10 \times C_{\text{total}}$$ ($10\%$ of total contract price).

> [!question]- RCF5. Philippine Labor Code ordinary-day overtime rate and combined ordinary OT + Night Shift Differential (DOLE compound rule)
> $$r_{\text{OT}} = 1.25\,r_{\text{hr}}$$ and for work between 10:00 PM and 6:00 AM, $$r_{\text{OT+NSD}} = 1.25 \times 1.10\,r_{\text{hr}} = 1.375\,r_{\text{hr}}$$ where $r_{\text{hr}} = \text{Daily Wage}/8$.

> [!question]- RCF6. Philippine Labor Code statutory multipliers for rest day, special non-working day, regular holiday, and rest-day/holiday OT
> Rest day or special non-working day: $130\%$ ($1.30\times$); regular holiday: $200\%$ ($2.00\times$); overtime on a rest day or holiday: $+30\%$ ($1.30\times$) of that day's hourly rate; 13th-month pay (PD 851): $1/12$ of total basic salary earned in the calendar year.

> [!question]- RCF7. ASME BPVC Section VIII Div. 1 (`UG-27`) minimum cylindrical shell thickness and required thickness with corrosion allowance
> $$t_{\min} = \frac{P R}{S E - 0.6 P}, \qquad t_{\text{req}} = t_{\min} + c$$ valid for thin-wall shells ($t \le 0.5R$ or $P \le 0.385SE$), where $R$ is inside radius in the corroded condition, $S$ is allowable stress, $E$ is weld joint efficiency, and $c$ is corrosion allowance.

> [!question]- RCF8. ASME BPVC Section VIII Div. 1 (`UG-99`) minimum hydrostatic test pressure (current vs. Section I / B31.3 / legacy)
> Current Sec. VIII Div. 1 (`UG-99`): $$P_{\text{test}} = 1.3 \times \text{MAWP} \times \frac{S_{\text{test}}}{S_{\text{design}}}$$ ASME Sec. I (`PG-99`), ASME B31.3, and pre-1999 Sec. VIII use a **$1.5\times$** multiplier.

> [!question]- RCF9. NFPA 20 fire pump acceptance curve bounds (churn, rated, and 150% overload) and maximum system working pressure
> Churn (0% flow): $1.01\,P_{\text{rated}} \le P_{\text{churn}} \le 1.40\,P_{\text{rated}}$; Rated (100% flow): $P_{100\%} \ge 1.00\,P_{\text{rated}}$; Overload (150% flow): $P_{150\%} \ge 0.65\,P_{\text{rated}}$; Maximum system pressure: $$P_{\text{sys,max}} = P_{\text{churn}} + P_{\text{suction,max}}$$

> [!question]- RCF10. Civil Code Article 1723 collapse liability window and prescriptive period to file suit
> Collapse liability window: **15 years** from completion of the structure; legal action must be filed within **10 years** following the collapse.


## Problems with fresh numbers

### RCP1

An industrial food-processing plant plans an expansion with a 650 kW chilled-water compressor system, a 1200 kW standby diesel generator set, and a 450 kW steam boiler. Under RA 8495 Sec. 3(d), all installed prime movers (including standby units) count toward total plant capacity ($1\text{ hp} = 0.7457\text{ kW}$).

> [!question]- Part 1. Find the statutory total installed capacity in kW and in hp.
> **Hint**
>
> Sum all prime movers including the standby diesel generator, then divide kW by $0.7457$.
>
> **Work**
>
> $P_{\text{total}} = 650 + 1200 + 450 = 2300\text{ kW}$; $P_{\text{hp}} = 2300 / 0.7457 = 3,084.4\text{ hp}$
>
> **Answer:** $P_total = 2,300.0$ kW; $P_hp = 3,084.4$ hp

### RCP2

A mechanical contractor executes a chilled-water plant retrofit under a Cost-Plus-Incentive-Fee contract with a Guaranteed Maximum Price (GMP): Target Cost $C_T = \text{PHP } 24.0\text{ M}$, Target Fee $F_T = \text{PHP } 1.8\text{ M}$, contractor share ratio $s_c = 25\%$, and $\text{GMP} = \text{PHP } 27.2\text{ M}$.

> [!question]- Part 1. Case A (Underrun): If actual auditable cost is $C_A = \text{PHP } 23.2\text{ M}$, find the contractor's fee and the total owner payout in PHP millions.
> **Hint**
>
> $F_A = F_T + s_c(C_T - C_A)$ and $P_A = C_A + F_A$ (verify $P_A \le \text{GMP}$).
>
> **Work**
>
> $F_A = 1.8 + 0.25(24.0 - 23.2) = 2.000\text{ M}$; $P_A = 23.2 + 2.000 = 25.200\text{ M} < 27.2\text{ M}$
>
> **Answer:** $F_A = 2.000$ PHP M; $P_owner,A = 25.200$ PHP M

> [!question]- Part 2. Case B (Overrun): If actual auditable cost is $C_B = \text{PHP } 26.8\text{ M}$, find the total owner payout and the contractor's effective fee in PHP millions after applying the GMP cap.
> **Hint**
>
> Compute $P_{\text{uncapped}} = C_B + F_T + s_c(C_T - C_B)$. Because it exceeds GMP, $P_{\text{owner},B} = \text{GMP}$ and $F_{\text{eff}} = \text{GMP} - C_B$.
>
> **Work**
>
> $P_{\text{uncapped}} = 26.8 + 1.100 = 27.900\text{ M} > 27.2\text{ M}$, so $P_{\text{owner},B} = 27.200\text{ M}$ and $F_{\text{eff}} = 27.2 - 26.8 = 0.400\text{ M}$
>
> **Answer:** $P_owner,B = 27.200$ PHP M; $F_eff,B = 0.4000$ PHP M

### RCP3

A public hospital awards a $\text{PHP } 30\text{ million}$ contract for a central chilled-water plant. By the contract completion date, 25% of the scope remains unperformed, and the contractor finishes the remaining work 35 days late with no approved time extension.

> [!question]- Part 1. Under RA 9184 Sec. 68, compute the daily liquidated damages (PHP/day) and the total liquidated damages deducted for the 35-day delay (PHP).
> **Hint**
>
> $\text{LD}_{\text{daily}} = 0.001 \times C_{\text{unperformed}}$; multiply by delay days.
>
> **Work**
>
> $C_{\text{unperf}} = (25/100)(30000000) = 7500000$; $\text{LD}_{\text{daily}} = 0.001(7500000) = 7,500.00\text{ PHP/day}$; $\text{LD}_{\text{total}} = 35 \times 7,500.00 = 262,500.00\text{ PHP}$
>
> **Answer:** $LD_daily = 7,500.00$ PHP/day; $LD_total = 262,500.00$ PHP

> [!question]- Part 2. How many delay days on this unperformed balance would reach the 10% total-contract rescission cap?
> **Hint**
>
> $\text{LD}_{\text{cap}} = 0.10 \times C_{\text{total}}$, then $N_{\text{cap}} = \text{LD}_{\text{cap}} / \text{LD}_{\text{daily}}$.
>
> **Work**
>
> $\text{LD}_{\text{cap}} = 0.10(30000000) = 3000000$; $N_{\text{cap}} = 3000000 / 7,500.00 = 400.0\text{ days}$
>
> **Answer:** $N_cap = 400.0$ days

### RCP4

A plant maintenance RME earns a basic daily wage of PHP 1920 for an 8-hour ordinary workday. After completing a regular 8-hour shift ending at 10:00 PM, the engineer performs 4.0 hours of emergency pump-seal overtime starting at 10:00 PM (inside the 10:00 PM to 6:00 AM night-shift window).

> [!question]- Part 1. Using the DOLE compound-multiplier rule, compute the night-shift overtime hourly rate (PHP/h) and the engineer's total gross pay for the day (PHP).
> **Hint**
>
> $r_{\text{hr}} = \text{Daily Wage}/8$; $r_{\text{OT+NSD}} = 1.25 \times 1.10 \times r_{\text{hr}} = 1.375\,r_{\text{hr}}$.
>
> **Work**
>
> $r_{\text{hr}} = 1920/8 = 240.00\text{ PHP/h}$; $r_{\text{OT+NSD}} = 1.375(240.00) = 330.00\text{ PHP/h}$; $\text{Pay}_{\text{total}} = 1920 + (4.0)(330.00) = 3,240.00\text{ PHP}$
>
> **Answer:** $r_OT+NSD = 330.00$ PHP/h; $Pay_total = 3,240.00$ PHP

### RCP5

An unfired cylindrical compressed-air receiver is designed to ASME BPVC Section VIII, Division 1 (`UG-27`) with internal design pressure $P = 2.30\text{ MPa}$, corroded inside radius $R = 900\text{ mm}$, allowable stress $S = 115\text{ MPa}$ (same at design and ambient test temperatures), weld joint efficiency $E = 0.85$, and corrosion allowance $c = 3.0\text{ mm}$. Assume $\text{MAWP} = P$.

> [!question]- Part 1. Find the corroded minimum shell thickness $t_{\min}$ and the required nominal thickness $t_{\text{req}}$ (including corrosion allowance) in mm.
> **Hint**
>
> $t_{\min} = PR / (SE - 0.6P)$, then $t_{\text{req}} = t_{\min} + c$.
>
> **Work**
>
> $t_{\min} = (2.30)(900) / [(115)(0.85) - 0.6(2.30)] = 21.480\text{ mm}$; $t_{\text{req}} = 21.480 + 3.0 = 24.48\text{ mm}$
>
> **Answer:** $t_min = 21.480$ mm; $t_req = 24.48$ mm

> [!question]- Part 2. Compute the minimum hydrostatic test pressure in MPa under current ASME Sec. VIII Div. 1 (`UG-99`, $1.3\times$) and under legacy pre-1999 practice ($1.5\times$).
> **Hint**
>
> With $S_{\text{test}}/S_{\text{design}} = 1.0$, $P_{\text{test,current}} = 1.3\,\text{MAWP}$ and $P_{\text{test,legacy}} = 1.5\,\text{MAWP}$.
>
> **Work**
>
> $P_{\text{test,current}} = 1.3(2.30) = 2.99\text{ MPa}$; $P_{\text{test,legacy}} = 1.5(2.30) = 3.45\text{ MPa}$
>
> **Answer:** $P_test (1.3x) = 2.990$ MPa; $P_test (1.5x) = 3.450$ MPa

### RCP6

A listed horizontal split-case fire pump is rated at net pressure $P_{\text{rated}} = 110\text{ psi}$. During factory acceptance testing, the measured churn (0% flow) pressure is $P_{\text{churn}} = 146.3\text{ psi}$, and the maximum static suction pressure at the site is $P_{\text{suction,max}} = 20\text{ psi}$.

> [!question]- Part 1. Under NFPA 20, find the maximum allowable churn pressure (140% limit) and the minimum required net pressure at 150% overload flow (65% limit), both in psi.
> **Hint**
>
> $P_{\text{churn,max}} = 1.40\,P_{\text{rated}}$ and $P_{150\%,\min} = 0.65\,P_{\text{rated}}$.
>
> **Work**
>
> $P_{\text{churn,max}} = 1.40(110) = 154.0\text{ psi}$; $P_{150\%,\min} = 0.65(110) = 71.5\text{ psi}$
>
> **Answer:** $P_churn,max = 154.0$ psi; $P_150%,min = 71.50$ psi

> [!question]- Part 2. Compute the maximum system working pressure $P_{\text{sys,max}}$ in psi to compare against standard 175 psi system fittings.
> **Hint**
>
> $P_{\text{sys,max}} = P_{\text{churn}} + P_{\text{suction,max}}$.
>
> **Work**
>
> $P_{\text{sys,max}} = 146.3 + 20 = 166.3\text{ psi}$
>
> **Answer:** $P_sys,max = 166.3$ psi


## Terms

> [!question]- RCT1. Temporary Special Permit (TSP) under RA 8495 Sec. 31
> A project-specific permit issued by the Board of Mechanical Engineering (with PRC approval) to a foreign mechanical engineer only when no qualified Filipino PME is available, requiring a Filipino understudy for technology transfer.

> [!question]- RCT2. Obligation (Civil Code Art. 1156) and its four essential elements
> A juridical necessity to give, to do, or not to do. Its four elements are: (1) active subject (creditor/obligee), (2) passive subject (debtor/obligor), (3) prestation (object/conduct), and (4) juridical tie (*vinculum juris*).

> [!question]- RCT3. Essential requisites of a valid contract (Civil Code Art. 1318)
> (1) Consent of the contracting parties (offer and unqualified acceptance), (2) Object certain (lawful, possible, determinate or determinable), and (3) Cause or consideration of the obligation.

> [!question]- RCT4. Six classes of damages under Civil Code Arts. 2197 to 2235 (MENTAL)
> Moral, Exemplary, Nominal, Temperate, Actual (or Compensatory), and Liquidated damages.

> [!question]- RCT5. Four construction surety bonds (Bid, Performance, Payment, Warranty/Maintenance)
> Bid Bond guarantees signing the contract; Performance Bond guarantees completing the work per plans/specs; Payment Bond guarantees paying subcontractors and suppliers; Warranty/Maintenance Bond covers defects during the defects liability period (typically 1 year).

> [!question]- RCT6. Substantial Completion vs. Final Acceptance (CIAP Document 102)
> Substantial completion occurs when the mechanical system can be safely operated for its intended purpose (stopping liquidated damages and starting the warranty clock), with minor punch-list items left; final acceptance occurs after all punch-list items, commissioning tests, and as-built drawings are approved and final retention is released.

> [!question]- RCT7. LCRB, MEARB, and HRRB in Philippine government procurement (RA 9184 and RA 12009)
> LCRB (Lowest Calculated and Responsive Bid): traditional award rule for goods/infrastructure under RA 9184; MEARB (Most Economically Advantageous Responsive Bid): quality-and-cost award rule added by RA 12009 (NGPA); HRRB (Highest Rated and Responsive Bid): award rule for consulting services.

> [!question]- RCT8. ASME BPVC stamps `S`, `H`, `U` vs. NBIC `R` stamp
> `S` = Power Boiler (Sec. I), `H` = Heating Boiler (Sec. IV), `U` = Unfired Pressure Vessel (Sec. VIII Div. 1) for new construction; `R` = National Board Inspection Code (NBIC NB-23) stamp for welded repair or alteration of in-service boilers/vessels.

> [!question]- RCT9. NFPA 704 Hazard Identification Diamond four quadrants
> Rated 0 (minimal) to 4 (severe): Blue (Left) = Health, Red (Top) = Flammability, Yellow (Right) = Instability/Reactivity, White (Bottom) = Special hazards (`W` with slash = reacts with water, `OX` = oxidizer).

> [!question]- RCT10. DTI-BPS PS Mark vs. ICC Mark under Philippine National Standards (PNS)
> PS (Philippine Standard) Mark is issued to local or foreign manufacturers whose factory quality system and products pass DTI-BPS audits; ICC (Import Commodity Clearance) Mark is issued per shipment to importers after port sampling and lab testing.


## Theory check

> [!question]- RCC1. Can an RME with 15 years of experience sign and seal mechanical permit plans for a small 80 kW building chiller plant?
> No. Under RA 8495 Sec. 33(a) and Sec. 35, preparing, signing, and sealing mechanical plans and specifications is reserved exclusively to a PME regardless of plant size or RME experience.

> [!question]- RCC2. Can an SEC-registered engineering corporation hold a PRC Mechanical Engineering license under RA 8495 Sec. 35?
> No. Licensure attaches only to natural persons. A corporation may offer mechanical services only through licensed PMEs/RMEs within their scopes, and a natural-person PME must personally sign and seal every plan.

> [!question]- RCC3. What distinguishes a voidable contract (Art. 1390) from a void/inexistent contract (Art. 1409)?
> A voidable contract (incapacity or vitiated consent) is valid until annulled and can be ratified by the injured party within 4 years. A void contract (illegal object/cause or missing essential element) has no legal effect from the start (*ab initio*), cannot be ratified, and the action never prescribes.

> [!question]- RCC4. Under Civil Code Art. 1723, when is a designing engineer solidarily liable with the contractor for a building collapse?
> When the engineer who drew the plans also supervised the construction and the structure collapses within 15 years of completion due to construction defects or inferior materials.

> [!question]- RCC5. Under RA 9184 or RA 12009 (MEARB), can a Bids and Awards Committee award a chiller contract to a superior high-COP bidder whose bid price is 2% above the ABC?
> No. Under both RA 9184 and RA 12009, the Approved Budget for the Contract (ABC) is an absolute upper ceiling, so any bid exceeding the ABC is automatically disqualified.

> [!question]- RCC6. Why did ASME BPVC Sec. VIII Div. 1 (`UG-99`) lower its hydrostatic test factor from $1.5\times$ to $1.3\times$ MAWP in 1999?
> In 1999, Sec. VIII Div. 1 lowered its design margin on ultimate tensile strength from $4.0$ to $3.5$, raising allowable stresses and thinning shells; keeping $1.5\times$ risked localized yielding during shop hydrotesting.

> [!question]- RCC7. What is the ASHRAE 34 safety group of R-717 (ammonia), and which ASME B31 code governs its piping?
> R-717 (ammonia, molecular weight 17) is **B2L** (higher toxicity, lower flammability with burning velocity $\le 10\text{ cm/s}$), and its refrigerant lines are governed by **ASME B31.5** (Refrigeration Piping).

> [!question]- RCC8. Decode `AISI 4140` steel and `AWS E7018` welding electrode.
> `AISI 4140` is a Cr-Mo alloy steel (`41xx`) with $0.40\%$ nominal carbon (`40`). `AWS E7018` is an arc-welding electrode with $70\text{ ksi}$ ($483\text{ MPa}$) minimum weld tensile strength, usable in all welding positions (`1`), with a low-hydrogen iron-powder coating (`8`).

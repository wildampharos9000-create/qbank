---
type: reviewer
area: "Machine Design, Materials and Shop Practice"
subject: Workshop Theory and Practice
topic: "Hand tools & bench work"
drill: wshop-workshop-joining-sheet-metal
lesson: "Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking"
board-subject: MD
tags:
  - workshop-theory-and-practice
  - workshop-joining
  - sheet-metal
  - blacksmithing
  - patternmaking
  - reviewer
---
# Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking - Reviewer

> [!abstract] What this lesson asks for
> - Distinguish soldering from brazing (liquidus cutoff, fillers, fluxes, clearance) and size lap joints in shear.
> - Apply oxy-acetylene safety limits, flame chemistry, cutting rules, SMAW polarity, AWS electrode codes, and weld defects.
> - Identify sheet-metal gauges, snips, stakes, hems, seams, and compute flat blanks for seams, wired edges, and bends.
> - Name smithy hearth and anvil parts, match forging tools to operations, and solve constant-volume stock lengths.
> - Classify pattern types, woodworking tools, color codes, and the five allowances, and compute pattern/core-box dimensions.

Full treatment: [[Workshop Joining, Sheet-Metal Benchwork, Blacksmithing, and Patternmaking]].

## 1. Terms

- **Capillary joining:** Base metals stay solid while non-ferrous filler draws into a tight gap ($0.025\text{–}0.20\text{ mm}$ optimal). Soldering filler melts $\le 450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$); brazing melts $> 450\ ^\circ\text{C}$ under AWS A3.0 (PSME Code 2008 cites $425\ ^\circ\text{C}$ / $800\ ^\circ\text{F}$).
- **Soft solders:** `63Sn-37Pb` (eutectic, $183\ ^\circ\text{C}$, electrical); `50Sn-50Pb` and `60Sn-40Pb` (sheet metal/plumbing); `30Sn-70Pb` (wide pasty range, lead-pipe wiping); SAC `96.5Sn-3.0Ag-0.5Cu` ($217\text{–}221\ ^\circ\text{C}$, potable water/RoHS).
- **Fluxes:** Non-corrosive **rosin** for electrical work. Corrosive **zinc chloride** ($\text{ZnCl}_2$), **ammonium chloride** ($\text{NH}_4\text{Cl}$), and **muriatic acid** ($\text{HCl}$) for galvanized iron, brass, and heavy copper; wash immediately after soldering.
- **Sweating vs. wiping:** **Sweating** pre-tins two faces, clamps them, and reheats. **Wiping** molds pasty `30Sn-70Pb` around lead pipes with a greased cloth pad. The **copper bit** conducts heat well and must be **tinned**.
- **Brazing and braze welding:** Fillers are silver (`Ag-Cu-Zn`, $620\text{–}800\ ^\circ\text{C}$), brass spelter (`60Cu-40Zn`, $880\text{–}900\ ^\circ\text{C}$), and `Cu-P` (self-fluxing on pure copper only, never steel/iron); flux is **borax**. **Braze welding** fills an open V-groove without capillary draw (common for cast-iron repair).
- **Oxy-acetylene flames:** **Neutral** ($1:1$, mild/stainless steel, cast iron, Cu, Al); **carburizing** (excess $\text{C}_2\text{H}_2$, white feather, high-C steel, hardfacing, lead); **oxidizing** (excess $\text{O}_2$, brass/bronze to suppress zinc fuming).
- **Oxy-fuel cutting (OFC):** Heats carbon steel to kindling ($815\text{–}870\ ^\circ\text{C}$), then jets $\text{O}_2$ to oxidize iron into $\text{Fe}_3\text{O}_4$ slag. Fails cleanly on stainless steel, cast iron, and aluminum.
- **SMAW polarity and code (`E XX Y Z`):** **DCEP** (reverse) gives deep penetration (`E6010`, `E7018`); **DCEN** (straight) gives shallow penetration (`E6012`, `E6013`); **AC** reduces arc blow. `XX` = min tensile strength (ksi); `Y` = position (`1` all, `2` flat/horizontal fillet); `Z` = coating/current (`0` cellulose Na/DCEP, `1` cellulose K/AC-DCEP, `3` titania K/all, `8` low-H iron powder/AC-DCEP, oven-dried).
- **Sheet-metal gauges and tools:** Higher gauge = thinner. **MSG/USS** = ferrous (galvanized thicker than bare mild steel); **B&S/AWG** = non-ferrous/wire. Aviation snips: **Red** (left), **Green** (right), **Yellow** (straight). **Hollow punch** cuts holes up to $25\text{ mm}$; **folding bars** make $90^\circ$ folds.
- **Stakes and seams:** **Blowhorn** (tapered pipes), **half-moon** (disc flanges), **funnel** (cones), **hatchet** (sharp bends/hems). **Hems** fold edges $180^\circ$; **wired edge** rolls over wire; **grooved seam** locks two $180^\circ$ hooks; **Pittsburgh lock** joins HVAC ducts; **double seam** locks can bottoms.
- **Hearth and anvil:** Air enters at the **tuyere**; low-sulfur coke avoids **hot shortness**. Anvil parts: hardened **face**, tapered **horn**, unhardened **step**, square **hardy hole** (bottom tools), and round **pritchel hole** (punch clearance).
- **Forging operations:** **Upsetting** thickens/shortens; **drawing out** thins/lengthens; **swaging** trues round rods between swages; **punching/drifting** opens holes; **forge welding** joins scarfs at white heat ($\approx 1{,}300\ ^\circ\text{C}$) with borax/silica sand.
- **Patterns and allowances:** Types: **solid**, **split** (dowel pins), **match-plate**, **cope-and-drag**, **sweep** (large symmetrical parts), **skeleton/loose-piece**. Colors: red/black = as-cast, yellow = machined, black = core prints, green = loose pieces. Five allowances: **shrinkage**, **draft** ($0.5^\circ\text{–}3^\circ$), **machining**, **distortion**, and **shake/rapping** (only negative allowance).
- **Green-sand mold:** Silica sand ($70\text{–}85\%$), bentonite ($8\text{–}15\%$), water ($4\text{–}8\%$) in a **flask** (**cope** top, **drag** bottom, **cheek** middle). Pouring basin, tapered sprue, runner, ingate; **risers** feed shrinkage; **fettling** cleans the casting.

![[wj-01-capillary-soldering-brazing.webp|420]]
*Shear strength vs. clearance ($0.025\text{–}0.20\text{ mm}$) and lap, wiped, and braze-weld joints. Fig. 1.*

![[wj-02-oxyacetylene-rig-and-smaw.webp|420]]
*Oxy-acetylene station ($15\text{ psig}$ acetylene limit) and SMAW polarity split. Fig. 2.*

![[wj-03-sheet-metal-stakes-and-seams.webp|420]]
*Bench stakes, edge stiffening, and mechanical seams. Fig. 3.*

![[wj-05-anvil-and-forging-ops.webp|420]]
*Anvil anatomy and hand-forging operations. Fig. 5.*

## 2. Formulas

- **Capillary lap shear:** $L = \frac{F}{\tau_{\text{allow}}w}$ (flat), $L = \frac{F}{\pi D\tau_{\text{allow}}}$ (tube), check $L \ge 3t$. Units: $F$ in N, $\tau_{\text{allow}}$ in MPa, $w,D,t$ in mm.
- **Oxy-acetylene & SMAW:** $V_{\text{total}} = (V_o+V_a)L$, $t = L/v$, $H_{\text{net}} = \eta VI/v$. Note $1\text{ ft}^3 = 0.028317\text{ m}^3$; for $H_{\text{net}}$ (J/mm), use $v$ in mm/s and $\eta = 0.75\text{–}0.85$.
- **Sheet blanks & bends:** Grooved seam $= 3W$; wired edge $= 2.5d_w$.
$$BA = \frac{\pi}{180}\theta(R+Kt), \quad OSSB = (R+t)\tan\left(\frac{\theta}{2}\right), \quad BD = 2OSSB - BA, \quad L_{\text{flat}} = \sum L_i - \sum BD_j$$
$\theta$ = bend angle from flat ($180^\circ -$ included angle); $K = 0.33$ sharp, $0.40$ default, $0.45\text{–}0.50$ generous.
- **Forging volume:** $A_1L_1 = k_s A_2L_2$, with $k_s = 1 + \text{scale loss}$ ($1.03\text{–}1.05$; $1.00$ if omitted).
- **Pattern allowances:** $\text{OD}_{\text{pat}} = (\text{OD}_{\text{fin}}+2m)(1+s)$, $\text{ID}_{\text{core}} = (\text{ID}_{\text{fin}}-2m)(1+s)$, $\Delta\text{OD}_{\text{draft}} = 2H_{\text{pat}}\tan\alpha$. Shrinkage $s$: gray CI $0.008\text{–}0.010$, Al $0.013$, brass/bronze $0.015\text{–}0.016$, cast steel $0.016\text{–}0.021$, white CI $0.021$.

![[wj-04-sheet-bending-geometry.webp|420]]
*Neutral-axis shift $Kt$, $BA$, $OSSB$, and multi-bend flat pattern. Fig. 4.*

![[wj-06-pattern-and-greensand-mold.webp|420]]
*Split wood pattern and green-sand mold cross-section. Fig. 6.*

## 3. Worked answers

**1. Brazed tube sleeve ($D=28\text{ mm}, t=1.5\text{ mm}, F=8.5\text{ kN}, \tau=35\text{ MPa}$):**
$$A_s = \frac{8500\text{ N}}{35\text{ N/mm}^2} = 242.86\text{ mm}^2$$
$$L_{\text{shear}} = \frac{242.86}{\pi(28)} = 2.76\text{ mm}, \quad L_{\text{shop}} = 3(1.5) = \boxed{4.50\text{ mm}}$$

**2. Oxy-fuel cut ($4\times 8\text{ ft}$, $v=320\text{ mm/min}$), gas ($4.5\text{ ft}$, $9+7\text{ ft}^3/\text{ft}$), SMAW ($24\text{ V}, 135\text{ A}, 180\text{ mm/min}, \eta=0.80$):**
$$t = \frac{8\times 304.8\text{ mm}}{320\text{ mm/min}} = \boxed{7.62\text{ min}} \; (\boxed{457.2\text{ s}})$$
$$V_{\text{total}} = (9+7)(4.5) = \boxed{72.00\text{ ft}^3} = \boxed{2.04\text{ m}^3}$$
$$H_{\text{net}} = \frac{0.80(24)(135)}{180/60} = 864.0\text{ J/mm} = \boxed{0.864\text{ kJ/mm}}$$

**3. Sheet-metal can ($D=150, H=220, W=6, d_w=3.2$, base flange $6\text{ mm}$):**
$$L_{\text{blank}} = \pi(150) + 3(6) = \boxed{489.24\text{ mm}}$$
$$H_{\text{blank}} = 220 + 2.5(3.2) + 6 = \boxed{234.00\text{ mm}}$$
$$A_{\text{blank}} = (489.24)(234.00)\times 10^{-6} = \boxed{0.1145\text{ m}^2}$$

**4. Two-bend bracket ($t=1.52, R=3.0, K=0.40, A=45, B=80, C=50\text{ mm}, \theta_1=90^\circ, \theta_2=60^\circ$):**
$$R_{\text{NA}} = 3.0 + 0.40(1.52) = 3.608\text{ mm}, \quad R+t = 4.520\text{ mm}$$
$$BA_1 = 5.667, \; OSSB_1 = 4.520, \; BD_1 = 2(4.520)-5.667 = 3.373\text{ mm}$$
$$BA_2 = 3.778, \; OSSB_2 = 2.610, \; BD_2 = 2(2.610)-3.778 = 1.441\text{ mm}$$
$$L_{\text{flat}} = 45 + 80 + 50 - 3.373 - 1.441 = \boxed{170.19\text{ mm}}$$

**5. Forged bolt head ($20\text{ mm}$ bar, $36\times 18\text{ mm}$ head, $90\text{ mm}$ shank, $4\%$ scale) & drawn rod ($25\text{ mm}$ sq $\times 120$ to $16\text{ mm}$ rd):**
$$V_{\text{gross}} = 1.04\frac{\pi}{4}(36)^2(18) = 19054.64\text{ mm}^3$$
$$L_{\text{total}} = 90 + \frac{19054.64}{\frac{\pi}{4}(20)^2} = \boxed{150.65\text{ mm}}$$
$$L_{\text{out}} = \frac{25^2(120)}{\frac{\pi}{4}(16)^2} = \boxed{373.02\text{ mm}}$$

**6. Gray CI hub pattern ($\text{OD}=160, \text{ID}=50, H=90\text{ mm}, m=3.0\text{ mm/face}, s=0.010, \alpha=2.0^\circ$):**
$$\text{OD}_{\text{base}} = [160+2(3)](1.010) = \boxed{167.66\text{ mm}}$$
$$\text{ID}_{\text{core}} = [50-2(3)](1.010) = \boxed{44.44\text{ mm}}$$
$$H_{\text{pat}} = [90+2(3)](1.010) = \boxed{96.96\text{ mm}}$$
$$\text{OD}_{\text{parting}} = 167.66 + 2(96.96)\tan 2^\circ = \boxed{174.43\text{ mm}}$$

## 4. Traps

1. **Soldering-brazing cutoff:** AWS A3.0/ISO 857-2 uses **$450\ ^\circ\text{C}$ ($840\ ^\circ\text{F}$)**; PSME Code 2008 cites **$425\ ^\circ\text{C}$ ($800\ ^\circ\text{F}$)**.
2. **Muriatic acid:** Wash and neutralize corrosive fluxes ($\text{HCl}$, $\text{ZnCl}_2$) right after soldering to prevent ongoing corrosion.
3. **Acetylene safety:** Never exceed **$15\text{ psig}$ ($103\text{ kPa}$)**. Red hose = acetylene (left-hand notched nut); green hose = oxygen (right-hand thread, zero oil).
4. **OFC and lengthwise cuts:** OFC fails cleanly on stainless steel, cast iron, and aluminum. Lengthwise cuts follow the **longer** side; convert $\text{mm/min}$ to $\text{mm/s}$ for $H_{\text{net}}$.
5. **Sheet gauges and mallets:** Higher gauge = thinner; MSG/USS ferrous, B&S/AWG non-ferrous. Use wood/rawhide/rubber mallets, never steel hammers.
6. **Bend angle vs. included angle:** $\theta = 180^\circ - \text{included angle}$; subtract $BD$ so $L_{\text{flat}} < \sum L_i$.
7. **Cast iron and anvil holes:** Cast iron **cannot be forged**. **Hardy hole** is square; **pritchel hole** is round.
8. **Upsetting shank:** Add the un-upset shank length back to the consumed head length.
9. **Bore machining allowance:** Subtract $2m$ from cored bores before multiplying by $(1+s)$.
10. **Cast-steel shrinkage split:** Starrett lists **$1/4\text{ in./ft}$ ($20.8\text{ mm/m}$)**; older handbooks list **$3/16\text{ in./ft}$ ($15.6\text{ mm/m}$)**.
11. **Shake allowance:** Only negative pattern allowance; all others add stock or counter-camber.
12. **Tool classes:** Band saw = power machine saw; carpenter's vise and C-clamp = holding tools.

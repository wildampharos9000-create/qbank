# Worked solutions — cards recovered on 9 August 2026

Five cards became solvable only after their text was recovered from the source. Two of them had
their operands printed as graphics and had to be read out of a page image; the others had lost an
option set or a key.

---

### `MATH|MATH|30` — Determinant of a 2 × 2 matrix

The matrix is printed as a graphic in `IBONG TIRIRIT (MATH 1).pdf` page 6, item 33, which is why
the operand was missing from the card: the numbers are not in the PDF's text layer at all. Read
from the rasterised page, it is

$$\begin{pmatrix} 7 & 6 \\ 5 & 9 \end{pmatrix}$$

$$D = 7(9) - 5(6) = 63 - 30 = \mathbf{33}$$

Key **B**. The distractors are $-33$, $\pm 43$ — sign errors and a slip on the cross product.

### `MATH|MATH|31` — Determinant of a 3 × 3 matrix

Same page, item 34, same reason for the loss.

$$\begin{pmatrix} 1 & 2 & -1 \\ 2 & -1 & 1 \\ 1 & 1 & 1 \end{pmatrix}$$

Expanding on the first row:

$$D = 1\big[(-1)(1) - (1)(1)\big] - 2\big[(2)(1) - (1)(1)\big] + (-1)\big[(2)(1) - (-1)(1)\big]$$

$$= 1(-2) - 2(1) - 1(3) = -2 - 2 - 3 = \mathbf{-7}$$

Key **D**. Note that both minus signs matter: dropping either gives 6 or $-6$, and both are on the
option list.

### `MD|MDSP IBONG|327` — Punching force for a brass plate

Machinery's Handbook gives the punching force for brass as $F = 65\,d\,t$ tons with $d$ and $t$ in
inches:

$$F = 65(2)(0.25) = \mathbf{32.5\ \text{tons}}$$

Key **B**. The source prints the same working and adds that the constant is **80 for steel plate**
— which is the fact worth carrying away, because the constant is the whole question.

### `MD|MDSP IBONG|757` — Dividing head, 3 holes in a 27-hole circle

A standard dividing head turns the work once for 40 turns of the crank, so one crank turn is
$360/40 = 9°$ of work rotation. One hole in a 27-hole circle is $1/27$ of a crank turn:

$$\frac{1}{27}\left(\frac{360}{40}\right) = \frac{9}{27} = 0.333°$$

Three holes are therefore $3(0.333) = \mathbf{1.0°}$.

Key **D**. The 40:1 ratio is the only thing to memorise here; everything else follows.

### `PIPE|PIPE Bank 1-2399|3329` — Air–fuel ratio of a diesel at idle

A compression-ignition engine is **quantity-governed**: the air is unthrottled and only the fuel is
cut back, so idle is the leanest point on its whole map. At idle the excess-air factor reaches
about $\lambda = 7$, and

$$7 \times 14.5 = 101$$

so the air–fuel ratio is of the order of **100**. Key **D**.

Do not let the 16-to-55 band often quoted for diesel engines talk you out of this — that band
describes *loaded* running, from full load up to light load, and stops well short of idle. The card
carries a note saying so, because the discrepancy is the trap.

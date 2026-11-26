import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = r"C:\Users\mqrkd\Desktop\ME REVIEW\READINGS\Mathematics, Engineering Economics and Basic Engineering Sciences\Calculus 1\Images"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.9,
})

BLUE = "#1f5a99"
RED = "#c0392b"
GREEN = "#1e8449"
AMBER = "#d35400"
GRAY = "#7f8c8d"
LIGHT = "#eef3f8"

# ---------------------------------------------------------
# 1. c1-2-01-secant-to-tangent.png
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=180)
f = lambda x: 0.35 * x**2 + 0.6
df = lambda x: 0.70 * x
xs = np.linspace(0.3, 4.1, 300)
ax.plot(xs, f(xs), color=BLUE, lw=2.4, label=r"$y = f(x)$")

a = 1.4
fa = f(a)
m_tan = df(a)

# Tangent line
xt = np.linspace(0.4, 3.6, 100)
ax.plot(xt, fa + m_tan * (xt - a), color=RED, lw=2.0, ls="-", label=r"Tangent line ($m = f'(a)$)")

# Secant Q1 (dx = 1.8) and Q2 (dx = 0.9)
for dx, col, lbl, alp in [
    (1.8, GRAY, r"Secant $PQ_1$ ($\Delta x = 1.8$)", 0.75),
    (0.9, AMBER, r"Secant $PQ_2$ ($\Delta x = 0.9$)", 0.90),
]:
    q_x = a + dx
    q_y = f(q_x)
    m_sec = (q_y - fa) / dx
    xsec = np.linspace(0.7, q_x + 0.45, 50)
    ax.plot(xsec, fa + m_sec * (xsec - a), color=col, lw=1.5, ls="--", alpha=alp, label=lbl)
    ax.scatter([q_x], [q_y], color=col, zorder=5, s=42)

# Right triangle for Q1
q1x, q1y = a + 1.8, f(a + 1.8)
ax.plot([a, q1x, q1x], [fa, fa, q1y], color="#555555", lw=1.1, ls=":")
ax.text((a + q1x) / 2, fa - 0.25, r"$\Delta x = h$", ha="center", va="top", fontsize=10, color="#333333")
ax.text(q1x + 0.08, (fa + q1y) / 2, r"$\Delta y = f(a+h) - f(a)$", ha="left", va="center", fontsize=10, color="#333333")

ax.scatter([a], [fa], color=RED, zorder=6, s=55)
ax.annotate(r"$P(a, f(a))$", xy=(a, fa), xytext=(a - 0.55, fa + 0.65),
            arrowprops=dict(arrowstyle="->", color=RED, lw=1.0), fontsize=10, color=RED, fontweight="bold")
ax.annotate(r"$Q_1$", xy=(q1x, q1y), xytext=(q1x - 0.15, q1y + 0.45), fontsize=10, color="#444444")
ax.annotate(r"$Q_2$", xy=(a + 0.9, f(a + 0.9)), xytext=(a + 0.72, f(a + 0.9) + 0.45), fontsize=10, color=AMBER)

ax.set_xlim(0.2, 4.55)
ax.set_ylim(0.4, 5.2)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.set_title("Secant lines approaching the tangent line as $\\Delta x \\to 0$", fontsize=11.5, pad=10)
ax.grid(True, alpha=0.25)
ax.legend(loc="upper left", fontsize=8.8, frameon=True)
fig.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "c1-2-01-secant-to-tangent.png"))
plt.close(fig)

# ---------------------------------------------------------
# 2. c1-2-02-non-differentiable-cases.png
# ---------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(7.6, 5.4), dpi=180)
x0 = np.linspace(-0.8, 2.8, 400)

# (a) Corner: |x - 1|
ax = axes[0, 0]
ax.plot(x0, np.abs(x0 - 1), color=BLUE, lw=2.2)
ax.scatter([1], [0], color=RED, s=45, zorder=5)
ax.text(1.05, 0.35, "Left slope $= -1$\nRight slope $= +1$", fontsize=8.5, color="#333333")
ax.set_title("(a) Corner: $f(x) = |x-1|$ at $x = 1$", fontsize=10)
ax.set_ylim(-0.3, 2.0)

# (b) Cusp: (x - 1)^(2/3)
ax = axes[0, 1]
xc = np.linspace(-0.8, 2.8, 500)
yc = np.abs(xc - 1)**(2/3)
ax.plot(xc, yc, color=BLUE, lw=2.2)
ax.axvline(1, color=RED, ls="--", lw=1.1, alpha=0.8)
ax.scatter([1], [0], color=RED, s=45, zorder=5)
ax.text(1.32, 0.15, r"$f'(1^-) \to -\infty$" + "\n" + r"$f'(1^+) \to +\infty$", fontsize=8.5, color="#333333")
ax.set_title(r"(b) Cusp: $f(x) = (x-1)^{2/3}$ at $x = 1$", fontsize=10)
ax.set_ylim(-0.3, 1.8)

# (c) Vertical tangent: (x - 1)^(1/3)
ax = axes[1, 0]
xv = np.linspace(-0.8, 2.8, 600)
yv = np.sign(xv - 1) * np.abs(xv - 1)**(1/3)
ax.plot(xv, yv, color=BLUE, lw=2.2)
ax.axvline(1, color=RED, ls="--", lw=1.2, alpha=0.85, label="Vertical tangent")
ax.scatter([1], [0], color=RED, s=45, zorder=5)
ax.text(1.12, -0.75, "Continuous, but\n" + r"$f'(1^\pm) \to +\infty$", fontsize=8.5, color="#333333")
ax.set_title(r"(c) Vertical tangent: $f(x) = (x-1)^{1/3}$", fontsize=10)
ax.set_ylim(-1.4, 1.4)

# (d) Jump discontinuity
ax = axes[1, 1]
xl = np.linspace(-0.8, 0.98, 100)
xr = np.linspace(1.02, 2.8, 100)
ax.plot(xl, 0.4 * xl + 0.2, color=BLUE, lw=2.2)
ax.plot(xr, 0.4 * xr + 1.0, color=BLUE, lw=2.2)
ax.scatter([1], [0.6], facecolors="white", edgecolors=BLUE, lw=1.8, s=50, zorder=5)
ax.scatter([1], [1.4], color=BLUE, s=50, zorder=5)
ax.text(1.12, 0.45, "Discontinuous at $x=1$\n" + r"$\Rightarrow$ not differentiable", fontsize=8.5, color="#333333")
ax.set_title("(d) Jump discontinuity at $x = 1$", fontsize=10)
ax.set_ylim(-0.3, 2.4)

for a_i in axes.flat:
    a_i.axhline(0, color="#aaaaaa", lw=0.7)
    a_i.grid(True, alpha=0.25)
    a_i.set_xlim(-0.8, 2.8)

fig.suptitle("Four ways a derivative $f'(a)$ fails to exist", fontsize=12, y=0.98)
fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig(os.path.join(OUT_DIR, "c1-2-02-non-differentiable-cases.png"))
plt.close(fig)

# ---------------------------------------------------------
# 3. c1-2-03-product-rule-geometry.png
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=180)
u, v = 3.2, 2.2
du, dv = 0.75, 0.55

# Main u x v
ax.add_patch(patches.Rectangle((0, 0), u, v, facecolor="#d6e4f0", edgecolor=BLUE, lw=1.8))
ax.text(u/2, v/2, r"$u \cdot v$", ha="center", va="center", fontsize=13, color=BLUE, fontweight="bold")

# v * du (right strip)
ax.add_patch(patches.Rectangle((u, 0), du, v, facecolor="#d5f5e3", edgecolor=GREEN, lw=1.5))
ax.text(u + du/2, v/2, r"$v\,\Delta u$", ha="center", va="center", fontsize=10.5, color=GREEN, fontweight="bold")

# u * dv (top strip)
ax.add_patch(patches.Rectangle((0, v), u, dv, facecolor="#fdebd0", edgecolor=AMBER, lw=1.5))
ax.text(u/2, v + dv/2, r"$u\,\Delta v$", ha="center", va="center", fontsize=10.5, color=AMBER, fontweight="bold")

# du * dv (corner)
ax.add_patch(patches.Rectangle((u, v), du, dv, facecolor="#fadbd8", edgecolor=RED, lw=1.5))
ax.text(u + du + 0.12, v + dv/2, r"$\Delta u\,\Delta v$ (vanishes as $\Delta x \to 0$)",
        ha="left", va="center", fontsize=9.2, color=RED)

# Dimension labels
ax.text(u/2, -0.18, r"$u(x)$", ha="center", va="top", fontsize=10.5, color="#222222")
ax.text(u + du/2, -0.18, r"$\Delta u$", ha="center", va="top", fontsize=10.5, color=GREEN)
ax.text(-0.15, v/2, r"$v(x)$", ha="right", va="center", fontsize=10.5, color="#222222")
ax.text(-0.15, v + dv/2, r"$\Delta v$", ha="right", va="center", fontsize=10.5, color=AMBER)

ax.set_xlim(-0.7, u + du + 2.3)
ax.set_ylim(-0.55, v + dv + 0.4)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(r"Geometric origin of the product rule: $\Delta(uv) = u\,\Delta v + v\,\Delta u + \Delta u\,\Delta v$", fontsize=11, pad=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "c1-2-03-product-rule-geometry.png"))
plt.close(fig)

# ---------------------------------------------------------
# 4. c1-2-04-implicit-circle-tangent.png
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.2, 5.6), dpi=180)
theta = np.linspace(0, 2*np.pi, 400)
ax.plot(5*np.cos(theta), 5*np.sin(theta), color=BLUE, lw=2.3, label=r"$x^2 + y^2 = 25$")

# Tangent at (3, 4): y - 4 = (-3/4)(x - 3)
xt = np.linspace(0.0, 6.2, 50)
ax.plot(xt, 4 - 0.75*(xt - 3), color=RED, lw=2.0, label=r"Tangent at $(3,4)$: $m = -3/4$")
ax.scatter([3], [4], color=RED, s=55, zorder=5)
ax.annotate(r"$(3, 4),\ m = -3/4$", xy=(3, 4), xytext=(3.6, 4.9),
            arrowprops=dict(arrowstyle="->", color=RED, lw=1.0), fontsize=9.8, color=RED, fontweight="bold")

# Tangent at (3, -4): y + 4 = (+3/4)(x - 3)
ax.plot(xt, -4 + 0.75*(xt - 3), color=GREEN, lw=2.0, label=r"Tangent at $(3,-4)$: $m = +3/4$")
ax.scatter([3], [-4], color=GREEN, s=55, zorder=5)
ax.annotate(r"$(3, -4),\ m = +3/4$", xy=(3, -4), xytext=(3.6, -5.0),
            arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0), fontsize=9.8, color=GREEN, fontweight="bold")

# Vertical tangents at (5,0) and (-5,0)
ax.axvline(5, color=GRAY, ls="--", lw=1.1, alpha=0.8)
ax.axvline(-5, color=GRAY, ls="--", lw=1.1, alpha=0.8)
ax.scatter([5, -5], [0, 0], color=GRAY, s=40, zorder=5)
ax.text(5.15, 0.35, "Vertical tangent\n$(y = 0)$", fontsize=8.5, color="#444444")

ax.axhline(0, color="#888888", lw=0.8)
ax.axvline(0, color="#888888", lw=0.8)
ax.set_xlim(-6.8, 7.6)
ax.set_ylim(-6.5, 6.5)
ax.set_aspect("equal")
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.set_title(r"Implicit differentiation on $x^2 + y^2 = 25$: $\dfrac{dy}{dx} = -\dfrac{x}{y}$", fontsize=11, pad=10)
ax.grid(True, alpha=0.25)
ax.legend(loc="upper left", fontsize=8.5, frameon=True)
fig.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "c1-2-04-implicit-circle-tangent.png"))
plt.close(fig)

# ---------------------------------------------------------
# 5. c1-2-05-trig-and-exp-derivatives.png
# ---------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 4.0), dpi=180)

# Left: sin x and cos x
xr = np.linspace(-np.pi, np.pi, 300)
ax1.plot(xr, np.sin(xr), color=BLUE, lw=2.2, label=r"$y = \sin x$")
ax1.plot(xr, np.cos(xr), color=RED, lw=2.0, ls="--", label=r"$y' = \cos x$")
ax1.plot([-0.9, 0.9], [-0.9, 0.9], color=GREEN, lw=1.5, ls=":", label=r"Tangent at $0$: slope $=1$")
ax1.scatter([0, np.pi/2], [0, 1], color=GREEN, s=36, zorder=5)
ax1.annotate("Max: slope $= 0$", xy=(np.pi/2, 1), xytext=(0.45, 1.28),
             arrowprops=dict(arrowstyle="->", color="#444444", lw=0.9), fontsize=8.5)
ax1.axhline(0, color="#888888", lw=0.7)
ax1.axvline(0, color="#888888", lw=0.7)
ax1.set_xticks([-np.pi, -np.pi/2, 0, np.pi/2, np.pi])
ax1.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
ax1.set_ylim(-1.45, 1.55)
ax1.set_xlabel("$x$ (radians)")
ax1.set_title(r"$\dfrac{d}{dx}(\sin x) = \cos x$ (radian measure)", fontsize=10.2)
ax1.grid(True, alpha=0.25)
ax1.legend(loc="lower right", fontsize=8, frameon=True)

# Right: e^x and tangents at x=0 and x=1
xe = np.linspace(-1.5, 1.8, 300)
ax2.plot(xe, np.exp(xe), color=BLUE, lw=2.3, label=r"$y = e^x$")
# Tangent at x=0: y = 1 + x
x_t0 = np.linspace(-1.0, 1.0, 50)
ax2.plot(x_t0, 1 + x_t0, color=GREEN, lw=1.6, ls="--", label=r"At $x=0$: $y = 1,\ m = 1$")
# Tangent at x=1: y = e + e*(x-1) = e*x
x_t1 = np.linspace(0.3, 1.7, 50)
ax2.plot(x_t1, np.e * x_t1, color=RED, lw=1.6, ls="--", label=r"At $x=1$: $y = e,\ m = e$")
ax2.scatter([0, 1], [1, np.e], color=[GREEN, RED], s=42, zorder=5)
ax2.axhline(0, color="#888888", lw=0.7)
ax2.axvline(0, color="#888888", lw=0.7)
ax2.set_ylim(-0.3, 6.2)
ax2.set_xlabel("$x$")
ax2.set_title(r"$y = e^x$: slope equals height at every point", fontsize=10.2)
ax2.grid(True, alpha=0.25)
ax2.legend(loc="upper left", fontsize=8, frameon=True)

fig.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "c1-2-05-trig-and-exp-derivatives.png"))
plt.close(fig)

# ---------------------------------------------------------
# 6. c1-2-06-parametric-curve-derivatives.png
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(6.8, 4.8), dpi=180)
ts = np.linspace(-2.7, 1.7, 400)
xp = 4 - ts**2
yp = ts**2 + 4*ts
ax.plot(xp, yp, color=BLUE, lw=2.3, label=r"$x = 4 - t^2,\ y = t^2 + 4t$")

# Mark t points
for tv, offset in [(-2, (-0.35, -0.95)), (-1, (-1.05, 0.20)), (0, (0.25, -0.35)), (1, (0.25, 0.25))]:
    xv = 4 - tv**2
    yv = tv**2 + 4*tv
    ax.scatter([xv], [yv], color=BLUE, s=38, zorder=5)
    ax.text(xv + offset[0], yv + offset[1], f"$t={tv}$\n$({xv},{yv})$", fontsize=8.5, color="#222222")

# Horizontal tangent at t = -2 -> (0, -4)
ax.plot([-1.8, 1.8], [-4, -4], color=GREEN, lw=1.7, ls="--", label=r"Horizontal tangent at $t=-2$ ($\dot{y}=0$)")
ax.scatter([0], [-4], color=GREEN, s=50, zorder=6)

# Vertical tangent at t = 0 -> (4, 0)
ax.plot([4, 4], [-2.2, 2.2], color=AMBER, lw=1.7, ls="--", label=r"Vertical tangent at $t=0$ ($\dot{x}=0$)")
ax.scatter([4], [0], color=AMBER, s=50, zorder=6)

# Tangent at t = 1 -> (3, 5), dy/dx = -3
xt1 = np.linspace(2.2, 3.8, 50)
ax.plot(xt1, 5 - 3*(xt1 - 3), color=RED, lw=1.9, label=r"At $t=1$: $dy/dx = -3,\ d^2y/dx^2 = -1$")
ax.scatter([3], [5], color=RED, s=52, zorder=6)

ax.axhline(0, color="#888888", lw=0.7)
ax.axvline(0, color="#888888", lw=0.7)
ax.set_xlim(-3.2, 5.4)
ax.set_ylim(-5.6, 7.2)
ax.set_xlabel("$x$")
ax.set_ylabel("$y$")
ax.set_title(r"Parametric curve derivatives: $\frac{dy}{dx} = \frac{\dot{y}}{\dot{x}}$ and tangents at $\dot{y}=0$, $\dot{x}=0$", fontsize=10.5, pad=10)
ax.grid(True, alpha=0.25)
ax.legend(loc="upper left", fontsize=8.2, frameon=True)
fig.tight_layout()
fig.savefig(os.path.join(OUT_DIR, "c1-2-06-parametric-curve-derivatives.png"))
plt.close(fig)

print("Generated all 6 figures in", OUT_DIR)

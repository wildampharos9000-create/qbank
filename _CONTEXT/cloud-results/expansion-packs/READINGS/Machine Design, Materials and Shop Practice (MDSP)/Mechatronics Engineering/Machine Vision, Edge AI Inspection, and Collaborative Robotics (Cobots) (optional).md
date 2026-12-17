---
type: reading-pack
area: "Machine Design, Materials and Shop Practice"
subject: Mechatronics Engineering
topic: "Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional)"
subtopic:
  - "Industrial optics, illumination & camera calibration"
  - "Image processing, edge AI defect inspection & throughput"
  - "Collaborative robotics, ISO/TS 15066 & ISO 10218:2025 safety"
  - "Hand-eye calibration & visual servoing"
concepts:
  - depth of field, circle of confusion, lens f-number and diffraction limit
  - conveyor motion blur, exposure time limits and global vs rolling shutter CMOS sensors
  - entocentric perspective parallax error vs object-space telecentric lenses
  - industrial illumination geometry (brightfield, darkfield, collimated backlight, dome and coaxial)
  - full 3D pinhole camera projection matrix K[R|t], Brown-Conrady radial/tangential lens distortion and Zhang checkerboard calibration
  - stereo triangulation, baseline-disparity depth equation and quadratic depth uncertainty
  - Otsu automatic thresholding, Sobel/Canny gradient edges, morphological opening/closing and sub-pixel parabolic edge localization
  - rule-based vision vs deep-learning CNNs, semantic segmentation and unsupervised anomaly detection on edge accelerators
  - confusion matrix metrics (precision, recall, F1, false reject vs escape rate), asymmetric inspection cost optimization and FP32 vs INT8 latency budgeting
  - collaborative robot mechanical architecture, joint torque sensing, ISO 13849-1 PL d Cat. 3 safety functions and ISO 10218:2025 integration of ISO/TS 15066
  - four collaborative operation modes (SRMS, HG, SSM, PFL), protective separation distance Sp and PFL two-body inelastic impact velocity limits
  - eye-in-hand vs eye-to-hand calibration (AX = XB), Position-Based Visual Servoing (PBVS), Image-Based Visual Servoing (IBVS) and interaction matrix Ls
sources:
  - "Carsten Steger, Markus Ulrich & Christian Wiedemann, Machine Vision Algorithms and Applications (2nd ed., Wiley-VCH, 2018)"
  - "Richard Szeliski, Computer Vision: Algorithms and Applications (2nd ed., Springer, 2022)"
  - "Alexander Hornberg (ed.), Handbook of Machine and Computer Vision (2nd ed., Wiley-VCH, 2017)"
  - "Bruno Siciliano, Lorenzo Sciavicco, Luigi Villani & Giuseppe Oriolo, Robotics: Modelling, Planning and Control (Springer, 2009), Ch. 10"
  - "Peter Corke, Robotics, Vision and Control: Fundamental Algorithms in Python (3rd ed., Springer, 2023)"
  - "ISO 10218-1:2025 & ISO 10218-2:2025 (Robotics — Safety requirements) incorporating ISO/TS 15066:2016 (Collaborative robots)"
  - "ISO 13849-1:2023 (Safety of machinery — Safety-related parts of control systems)"
status: unread
board-subject: MD
tags:
  - mechatronics-engineering
  - machine-vision
  - edge-ai-inspection
  - collaborative-robotics
  - optional
  - reading-pack
semester: 4th Year - 1st Semester
needs:
  - "[[Robotics kinematics, dynamics & control]]"
  - "[[Sensors, encoders & signal conditioning]]"
---

# Machine Vision, Edge AI Inspection, and Collaborative Robotics (Cobots) (optional)

> [!abstract] Overview
> - **Section 1 (Industrial optics, illumination, and motion blur):** Extends the 2D pinhole model from [[Sensors, encoders & signal conditioning]] to depth of field, $f$-number vs. diffraction limits, conveyor exposure limits, global vs. rolling shutters, telecentric lenses, and industrial lighting geometry (Worked Example 1).
> - **Section 2 (Camera calibration, lens distortion, and 3D stereo metrology):** Develops the intrinsic matrix $K$, extrinsic pose $[R \mid \mathbf{t}]$, Brown-Conrady radial distortion, Zhang's planar calibration, and stereo depth resolution $\Delta Z \propto Z^2$ (Worked Example 2).
> - **Section 3 (Classical image processing and sub-pixel feature extraction):** Covers Otsu automatic thresholding, Sobel and Canny edge gradients, morphological opening and closing, blob moments, and parabolic sub-pixel edge localization (Worked Example 3).
> - **Section 4 (Edge AI visual inspection, metrics, and throughput budgeting):** Compares rule-based vision with deep-learning CNNs and anomaly detectors, derives asymmetric false-reject vs. escape cost thresholds, and budgets FP32 vs. INT8 edge inference latency on high-speed conveyors (Worked Example 4).
> - **Section 5 (Collaborative robotics architecture and safety standards):** Details cobot mechanical and torque-sensing hardware, ISO 10218-1/2:2025 integration of ISO/TS 15066:2016, the four collaborative operation modes, Speed and Separation Monitoring ($S_p$), and Power and Force Limiting biomechanical velocity bounds (Worked Example 5).
> - **Section 6 (Vision-guided robotics: hand-eye calibration and visual servoing):** Connects camera frames to the homogeneous transformations ${}^A T_B$, manipulator Jacobian $J(\mathbf{q})$, and impedance control from [[Robotics kinematics, dynamics & control]] via eye-in-hand/eye-to-hand calibration, PBVS, and IBVS (Worked Example 6).
> - **Section 7 and study aids:** Six folded self-checks, the **Board-Exam Solving Guide (Under 3 Minutes)**, Appendix A (Formula Sheet), Appendix B (Board Traps), and Appendix C (Source Index and Figure Specifications).

**Sources.** Carsten Steger, Markus Ulrich, and Christian Wiedemann, *Machine Vision Algorithms and Applications* (2nd ed., Wiley-VCH, 2018), cited as *(Steger et al. Ch. n)*; Richard Szeliski, *Computer Vision: Algorithms and Applications* (2nd ed., Springer, 2022), cited as *(Szeliski Ch. n)*; Alexander Hornberg (ed.), *Handbook of Machine and Computer Vision* (2nd ed., Wiley-VCH, 2017), cited as *(Hornberg Ch. n)*; Bruno Siciliano, Lorenzo Sciavicco, Luigi Villani, and Giuseppe Oriolo, *Robotics: Modelling, Planning and Control* (Springer, 2009), Ch. 10, cited as *(Siciliano et al. Ch. 10)*; Peter Corke, *Robotics, Vision and Control: Fundamental Algorithms in Python* (3rd ed., Springer, 2023), cited as *(Corke Ch. n)*; ISO 10218-1:2025 and ISO 10218-2:2025 incorporating ISO/TS 15066:2016, cited as *(ISO 10218-2:2025; ISO/TS 15066:2016)*; and ISO 13849-1:2023, cited as *(ISO 13849-1:2023)*. Worked examples are engineering-format problems built directly on these governing relations.

**How to read this pack.** Sections 1 through 3 build the optical and algorithmic foundation of industrial machine vision, moving from lens physics and lighting to 3D calibration and sub-pixel measurement. Section 4 introduces edge AI defect inspection and real-time conveyor throughput constraints. Section 5 covers the mechanical design and quantitative safety math of collaborative robots. Section 6 unites both halves by closing a vision-guided robot control loop.

**Assumed background.** The 2D thin-lens pinhole model ($f = Z\,W_s / \text{FOV}$), spatial pixel resolution ($\Delta x_{\text{px}} = \text{FOV}/N_{\text{px}}$), Nyquist sampling, and strain-gauge/load-cell sensing from [[Sensors, encoders & signal conditioning]]; $4 \times 4$ homogeneous transformations ${}^A T_B$, manipulator Jacobian $J(\mathbf{q})$, static force-torque duality $\boldsymbol{\tau} = J^T \mathbf{F}$, and Cartesian impedance control from [[Robotics kinematics, dynamics & control]].

## 1. Industrial machine vision optics, illumination, and motion blur

An automated inspection station over a high-speed packaging conveyor consists of an anodized aluminum gantry holding a C-mount industrial CMOS camera, a fixed-focal-length lens with locking thumbscrews on focus and iris rings, and a strobed LED ring or bar illuminator wired to an optical trigger sensor. As stamped brackets or machined shafts pass beneath the lens at $0.5\text{ to }2.0\ \text{m/s}$, the trigger fires a microsecond LED pulse and grabs one sharp frame into an embedded vision processor. If the lens aperture is too wide, taller features blur out of focus; if the exposure window is too long, moving edges smear across several pixels; if overhead shop lights reflect off oiled steel, downstream edge detectors and neural networks fail before a single line of software executes *(Hornberg Ch. 1-2, pp. 1-95; Steger et al. Ch. 1, pp. 1-64)*.

### 1.1 Depth of field, f-number, and diffraction limits

In [[Sensors, encoders & signal conditioning]], the thin-lens pinhole approximation related lens focal length $f$, working distance $Z$, sensor width $W_s$, and field of view $\text{FOV}$ by $f = Z\,W_s/\text{FOV}$. A real glass lens has a finite entrance aperture diameter $D$, characterized by its dimensionless **f-number**:

$$N = \frac{f}{D}$$

Because rays enter through a cone of diameter $D$ rather than an infinitesimal pinhole, an object point shifted away from the exact focus plane projects onto the sensor as a blur disk rather than a sharp point. The largest blur disk diameter that still looks sharp on a discrete pixel grid is the **circle of confusion** $c$, typically set to $1\text{ to }2$ times the camera's pixel pitch $p_{\text{px}}$ (for example, $c = 2p_{\text{px}}$ for reliable metrology) *(Steger et al. Ch. 1; Hornberg Ch. 2)*.

> [!info] Depth of field (DoF)
> **Depth of field** is the axial distance range along the optical axis (from the near focus limit $D_{\text{near}}$ to the far focus limit $D_{\text{far}}$) within which an object's image blur circle remains smaller than or equal to the permissible circle of confusion $c$.
>
> Using the optical magnification $m = f / (Z - f)$, the industrial DoF approximation is:
> $$\text{DoF} \approx \frac{2 N c (m + 1)}{m^2}$$
>
> Units: $\text{mm}$ (with $c$ in $\text{mm}$ and $N, m$ dimensionless).
>
> *(Steger et al. Ch. 1; Hornberg Ch. 2)*

Closing the iris (increasing $N$ from $f/2.8$ to $f/8$) narrows the ray cone and widens the depth of field linearly with $N$, at two physical costs:

1. **Light throughput drops quadratically:** Illuminance at the sensor scales as $1/N^2$, so doubling $N$ cuts light by a factor of four and forces either brighter strobing or longer exposure.
2. **Diffraction blur grows linearly:** Light passing through a small aperture diffracts into an **Airy disk** of diameter $d_{\text{Airy}} = 2.44\,\lambda\,N$ (where $\lambda \approx 0.55\ \mu\text{m}$ for green light). Once $d_{\text{Airy}}$ exceeds roughly $2p_{\text{px}}$, closing the aperture further degrades sharpness across the entire frame rather than improving it *(Hornberg Ch. 2)*.

> [!tip] Quick fact
> Most industrial C-mount lenses reach peak optical sharpness between **$f/4$ and $f/8$**. Stopping down past $f/11$ on small-pixel CMOS sensors ($p_{\text{px}} \approx 3.45\ \mu\text{m}$) triggers diffraction blur because $d_{\text{Airy}} = 2.44(0.55\ \mu\text{m})(11) = 14.8\ \mu\text{m}$ and spans more than four pixels *(Hornberg Ch. 2)*.

### 1.2 Global vs. rolling shutter and conveyor motion blur

Industrial CMOS cameras expose pixels using one of two electronic shutter architectures *(Steger et al. Ch. 1)*:

- **Global shutter:** Every pixel across the sensor array starts and stops integrating photons at the exact same instant. Moving parts freeze cleanly without geometric skew, making global shutter mandatory for conveyors, rotating spindles, and robot-mounted cameras.
- **Rolling shutter:** Pixel rows expose sequentially from top to bottom over a readout period of $5\text{ to }30\ \text{ms}$. A fast-moving part shifts horizontally between the first row and the last row and shears rectangles into parallelograms, which corrupts dimensional gauges.

Even with a global shutter, a part traveling at conveyor speed $v$ perpendicular to the optical axis moves a distance $v\,t_{\text{exp}}$ during exposure time $t_{\text{exp}}$. To hold **motion blur** within a budget of $b_{\text{px}}$ pixels (typically $b_{\text{px}} \le 0.5\text{ px}$ for precision gauging or $\le 1.0\text{ px}$ for presence/AI classification) at spatial resolution $\Delta x_{\text{px}}$:

$$t_{\text{exp,max}} = \frac{b_{\text{px}}\,\Delta x_{\text{px}}}{v}$$

Because $t_{\text{exp,max}}$ often falls below $50\ \mu\text{s}$ on fast lines, engineers overdrive industrial LED illuminators with short high-current **strobe pulses** synchronized to the camera trigger, delivering high photon flux during the exposure window without overheating the LEDs *(Hornberg Ch. 2; Steger et al. Ch. 1)*.

### 1.3 Entocentric parallax vs. telecentric optics and illumination geometry

Standard (**entocentric**) lenses collect chief rays converging to a single optical center. Any raised feature of height $\Delta h$ sitting at radial offset $r$ from the optical axis projects outward along a slanted ray, producing an apparent radial position error (**perspective parallax**):

$$\Delta r = \frac{r\,\Delta h}{Z - \Delta h} \approx \frac{r\,\Delta h}{Z}$$

If a stamped pin sits $40\ \text{mm}$ off-center and varies in seating height by $8\ \text{mm}$, an entocentric lens reports a false diameter or hole-position error even after full distortion calibration. **Object-space telecentric lenses** place an internal aperture stop at the lens's rear focal point so that only chief rays parallel to the optical axis reach the sensor. Magnification remains strictly constant regardless of $\Delta h$ within the telecentric depth of field, eliminating parallax error at the cost of a front lens element at least as wide as the field of view *(Steger et al. Ch. 1; Hornberg Ch. 2)*.

Illumination geometry controls feature contrast before pixels ever reach the ADC:

| Lighting technique | Optical path and angle | Surface response | Primary factory applications |
|---|---|---|---|
| **Brightfield (ring / bar)** | High angle ($> 45^\circ$ from surface) | Flat specular surfaces reflect brightly into lens; pits and dark markings appear dark | High-contrast labels, matte plastics, general part presence |
| **Darkfield (low-angle ring)** | Grazing angle ($10^\circ\text{ to }25^\circ$ from surface) | Smooth flat surfaces bounce light away (appear black); scratches, burrs, and raised edges scatter light into lens (bright) | Machined metal scratches, embossed codes, glass edge chips |
| **Collimated backlight** | Behind part, aimed straight into lens | Opaque part blocks rays cleanly, forming a razor-sharp dark silhouette | Outer diameter gauging, hole diameters, stamped bracket profiles |
| **Diffuse dome (cloudy day)** | Hemisphere scattering from all angles | Suppresses specular hot spots on curved shiny metal | Chrome bearings, solder fillets, shrink-wrapped bottles |
| **Coaxial (beam-splitter)** | Half-silvered mirror aligns light with optical axis | Uniform bright reflection on flat specular surfaces; angled facets appear dark | Silicon wafers, polished valve seats, laser-etched flat metal |

*(Hornberg Ch. 2; Steger et al. Ch. 1)*

![[mv-cobot-01-optics-illumination.webp|480]]
*Depth of field vs. aperture f-number showing the diffraction blur zone (a), entocentric perspective parallax compared with object-space telecentric parallel rays (b), and brightfield, darkfield, and backlight illumination paths (c). Based on Steger et al. Ch. 1 and Hornberg Ch. 2.*

> [!tip] Quick fact
> **Lighting solves 80% of machine-vision difficulty.** Use **backlight** for silhouette dimensional gauging, **darkfield** for scratches on shiny metal, and a **diffuse dome** for curved specular parts like solder joints or bearings *(Hornberg Ch. 2)*.

> [!example] Worked Example 1. Depth of field, conveyor motion blur, and perspective parallax *(Engineering-format worked example)*
> A global-shutter CMOS camera with pixel pitch $p_{\text{px}} = 3.45\ \mu\text{m}$ inspects stamped aluminum housings on a conveyor moving at $v = 0.60\ \text{m/s}$. The station uses an entocentric lens with $f = 25.0\ \text{mm}$ set at $f/5.6$ ($N = 5.6$) at a working distance $Z = 400\ \text{mm}$ with a spatial resolution $\Delta x_{\text{px}} = 50\ \mu\text{m/px}$.
> (a) Using a circle of confusion $c = 2p_{\text{px}} = 6.90\ \mu\text{m}$, calculate the magnification $m$ and the approximate depth of field $\text{DoF}$.
> (b) Find the maximum exposure time $t_{\text{exp,max}}$ to limit conveyor motion blur to $0.5\ \text{px}$.
> (c) A boss of height $\Delta h = 8.0\ \text{mm}$ sits at radial distance $r = 40.0\ \text{mm}$ from the optical axis. Compute the perspective parallax shift $\Delta r$ in $\text{mm}$ and pixels, and state the optical remedy.
>
> **Basis:** Thin-lens magnification $m = f/(Z - f)$; industrial DoF formula $\text{DoF} \approx 2Nc(m+1)/m^2$; exact parallax shift $\Delta r = r\,\Delta h/(Z - \Delta h)$.
>
> **Step 1. Magnification and depth of field**
> $$m = \frac{f}{Z - f} = \frac{25.0\ \text{mm}}{400\ \text{mm} - 25.0\ \text{mm}} = \frac{25.0}{375.0} = 0.06667$$
> $$\text{DoF} \approx \frac{2 N c (m + 1)}{m^2} = \frac{2(5.6)(6.90 \times 10^{-3}\ \text{mm})(1.06667)}{(0.06667)^2} = \frac{0.08243\ \text{mm}}{0.004444} = 18.55\ \text{mm}$$
> *(Exact hyperfocal calculation gives $D_{\text{near}} = 390.94\ \text{mm}$, $D_{\text{far}} = 409.49\ \text{mm}$, and $\text{DoF} = 18.56\ \text{mm}$.)*
>
> **Step 2. Maximum exposure time for $0.5\ \text{px}$ motion blur**
> $$t_{\text{exp,max}} = \frac{b_{\text{px}}\,\Delta x_{\text{px}}}{v} = \frac{(0.5\ \text{px})(0.050\ \text{mm/px})}{600\ \text{mm/s}} = 4.167 \times 10^{-5}\ \text{s} = 41.7\ \mu\text{s}$$
>
> **Step 3. Entocentric perspective parallax error**
> $$\Delta r = \frac{r\,\Delta h}{Z - \Delta h} = \frac{(40.0\ \text{mm})(8.0\ \text{mm})}{400\ \text{mm} - 8.0\ \text{mm}} = \frac{320.0}{392.0} = 0.816\ \text{mm}$$
> $$\Delta r_{\text{px}} = \frac{0.816\ \text{mm}}{0.050\ \text{mm/px}} = 16.3\ \text{px}$$
> Replacing the entocentric lens with an **object-space telecentric lens** (or measuring the boss height separately via 3D triangulation) eliminates this $0.816\ \text{mm}$ parallax shift.
>
> > [!success] Answer
> > (a) $m = 0.0667$, $\text{DoF} = 18.6\ \text{mm}$; (b) $t_{\text{exp,max}} = 41.7\ \mu\text{s}$ (requires strobed LED lighting); (c) $\Delta r = 0.816\ \text{mm}$ ($16.3\ \text{px}$), remedied by an object-space telecentric lens.

## 2. Camera calibration, lens distortion, and 3D stereo metrology

Before a vision system can measure a bearing bore to $\pm 0.02\ \text{mm}$ or send a 3D pick coordinate to a robot arm, it must translate raw pixel coordinates $(u, v)$ into metric real-world coordinates $(X_w, Y_w, Z_w)$. Wide-angle industrial lenses bend straight lines near the image corners, and the camera's mounting bracket sits at an unknown 3D translation and tilt relative to the inspection fixture. **Camera calibration** measures both the internal optical geometry of the camera-lens pair and its external 3D pose in space *(Szeliski Ch. 2, pp. 35-72; Steger et al. Ch. 3, pp. 185-230; Corke Ch. 11)*.

### 2.1 Pinhole projection matrix: intrinsics and extrinsics

Following the $4 \times 4$ homogeneous transformation notation from [[Robotics kinematics, dynamics & control]], a 3D world point $\tilde{\mathbf{P}}_w = [X_w, Y_w, Z_w, 1]^T$ first transforms into the camera coordinate frame $\{C\}$ (origin at the optical center, $z_c$ pointing out along the optical axis) via the **extrinsic matrix** $[R \mid \mathbf{t}]$:

$$\begin{bmatrix} X_c \\ Y_c \\ Z_c \end{bmatrix} = R \begin{bmatrix} X_w \\ Y_w \\ Z_w \end{bmatrix} + \mathbf{t}$$

Dividing by depth $Z_c$ projects the point onto the normalized image plane ($Z_c = 1$):

$$x_n = \frac{X_c}{Z_c}, \qquad y_n = \frac{Y_c}{Z_c}$$

Finally, the $3 \times 3$ **intrinsic camera matrix** $K$ scales normalized coordinates by focal lengths in pixel units ($f_x = f/p_x$, $f_y = f/p_y$), accounts for any sensor skew $s$ (virtually zero on modern CMOS sensors), and shifts the origin to the **principal point** $(c_x, c_y)$ where the optical axis pierces the image plane *(Szeliski Ch. 2; Corke Ch. 11)*:

$$s_p \begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = K \begin{bmatrix} R & \mathbf{t} \end{bmatrix} \begin{bmatrix} X_w \\ Y_w \\ Z_w \\ 1 \end{bmatrix}, \qquad K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}$$

Here $s_p = Z_c$ is the projective scale factor.

> [!info] Intrinsic vs. extrinsic camera parameters
> **Intrinsic parameters** ($f_x, f_y, c_x, c_y, s$, plus lens distortion coefficients) belong solely to the camera-lens assembly and remain constant unless focus, zoom, or aperture rings move. **Extrinsic parameters** ($R \in SO(3)$ and $\mathbf{t} \in \mathbb{R}^3$, 6 DOF total) specify the rigid pose of the camera relative to the world or fixture frame and must be re-calibrated whenever the camera bracket is bumped or repositioned.
>
> *(Szeliski Ch. 2; Steger et al. Ch. 3)*

### 2.2 Brown-Conrady lens distortion and Zhang's calibration

Real multi-element lenses deviate from ideal collinear projection. The **Brown-Conrady model** maps ideal normalized coordinates $(x_n, y_n)$ with squared radius $r^2 = x_n^2 + y_n^2$ to distorted normalized coordinates $(x_d, y_d)$ before applying $K$ *(Steger et al. Ch. 3; Szeliski Ch. 2)*:

$$x_d = x_n\left(1 + k_1 r^2 + k_2 r^4 + k_3 r^6\right) + \left[2 p_1 x_n y_n + p_2(r^2 + 2 x_n^2)\right]$$

$$y_d = y_n\left(1 + k_1 r^2 + k_2 r^4 + k_3 r^6\right) + \left[p_1(r^2 + 2 y_n^2) + 2 p_2 x_n y_n\right]$$

- **Radial distortion ($k_1, k_2, k_3$):** Caused by lens curvature. Negative $k_1$ produces **barrel distortion** (straight lines bow outward, common in short focal-length wide-angle lenses); positive $k_1$ produces **pincushion distortion** (straight lines pinch inward, common in telephoto lenses).
- **Tangential (decentering) distortion ($p_1, p_2$):** Caused by lens elements not being perfectly parallel to the sensor chip.

To solve for $K$, distortion coefficients, and extrinsics without a costly 3D micrometer target, **Zhang's calibration method** captures $10\text{ to }20$ images of a flat checkerboard or dot-grid calibration plate tilted across different angles and depths covering the entire field of view. Each planar view defines a $3 \times 3$ homography $H$, from which closed-form linear equations initialize $K$, followed by nonlinear Levenberg-Marquardt refinement minimizing the **reprojection error** (root-mean-square pixel distance between observed corners and projected model points, ideally $< 0.2\text{ px}$) *(Szeliski Ch. 2; Steger et al. Ch. 3)*.

### 2.3 3D vision: stereo triangulation and structured light

A single calibrated 2D camera loses depth $Z_c$ because every point along a ray projects to the same pixel $(u, v)$. Recovering 3D point clouds for bin picking or weld-seam tracking requires triangulation from two viewpoints or from a calibrated projector:

1. **Rectified stereo vision:** Two identical cameras separated by a known horizontal **baseline** $B$ view the same 3D point. After epipolar rectification aligns scanlines horizontally, the point appears at horizontal pixel $u_L$ in the left image and $u_R$ in the right image. The **disparity** $d = u_L - u_R$ (in pixels) yields depth by similar triangles *(Szeliski Ch. 12; Corke Ch. 14)*:

$$Z = \frac{f_x\,B}{d}$$

Differentiating with respect to $d$ yields the **stereo depth uncertainty** $\Delta Z$ for a sub-pixel matching uncertainty $\Delta d$:

$$\Delta Z = \left|\frac{\partial Z}{\partial d}\right|\Delta d = \frac{Z^2}{f_x\,B}\,\Delta d$$

Depth error grows with the **square of working distance** ($Z^2$). Doubling the camera-to-part distance quadruples the depth uncertainty unless baseline $B$ or focal length $f_x$ increases proportionally.

2. **Structured light and laser line profiling:** Passive stereo struggles on featureless matte or painted metal because correspondence matching needs surface texture. **Structured-light 3D scanners** replace one camera with a calibrated DLP projector casting binary Gray-code or phase-shifted sinusoidal fringes, while **laser line profilers** project a fan-shaped laser sheet onto a moving conveyor part so a tilted camera triangulates height profiles at kilohertz rates *(Hornberg Ch. 6; Steger et al. Ch. 3)*.

![[mv-cobot-02-camera-calibration-3d.webp|480]]
*Brown-Conrady radial distortion comparing ideal grid, barrel ($k_1 < 0$), and pincushion ($k_1 > 0$) warping (a), and stereo depth uncertainty $\Delta Z$ growing quadratically with working distance $Z$ across three baselines (b). Based on Szeliski Ch. 2, 12 and Steger et al. Ch. 3.*

> [!tip] Quick fact
> In stereo triangulation, depth uncertainty scales as **$\Delta Z = (Z^2 / (f_x B))\,\Delta d$**. Because of the $Z^2$ penalty, widening the baseline $B$ improves depth precision linearly, but a baseline that is too wide creates **occlusion zones** where one camera cannot see inside narrow bins or pockets *(Szeliski Ch. 12)*.

> [!example] Worked Example 2. Radial lens distortion and stereo depth uncertainty *(Engineering-format worked example)*
> A calibrated industrial camera has intrinsic parameters $f_x = f_y = 2400\ \text{px}$, $c_x = 960\ \text{px}$, $c_y = 540\ \text{px}$, zero skew, radial distortion coefficients $k_1 = -0.18$ and $k_2 = 0.04$, and negligible tangential distortion ($p_1 = p_2 = 0$).
> (a) A 3D feature sits at $(X_c, Y_c, Z_c) = (60.0, -30.0, 300.0)\ \text{mm}$ in the camera frame. Compute its ideal undistorted pixel coordinates, its distorted pixel coordinates, and the radial pixel error if distortion correction is skipped.
> (b) Two identical cameras of this specification form a rectified stereo rig with baseline $B = 150\ \text{mm}$. If a welded bracket feature shows disparity $d = 450\ \text{px}$ with matching uncertainty $\Delta d = 0.25\ \text{px}$, find the working distance $Z$ and depth uncertainty $\Delta Z$.
>
> **Basis:** Normalized pinhole projection $x_n = X_c/Z_c$, $y_n = Y_c/Z_c$; radial distortion factor $1 + k_1 r^2 + k_2 r^4$; rectified stereo $Z = f_x B / d$.
>
> **Step 1. Normalized coordinates and ideal pixel projection**
> $$x_n = \frac{60.0\ \text{mm}}{300.0\ \text{mm}} = 0.2000, \qquad y_n = \frac{-30.0\ \text{mm}}{300.0\ \text{mm}} = -0.1000$$
> $$u_{\text{ideal}} = f_x x_n + c_x = (2400)(0.2000) + 960 = 1440.00\ \text{px}$$
> $$v_{\text{ideal}} = f_y y_n + c_y = (2400)(-0.1000) + 540 = 300.00\ \text{px}$$
>
> **Step 2. Radial distortion factor and distorted pixel coordinates**
> $$r^2 = x_n^2 + y_n^2 = (0.2000)^2 + (-0.1000)^2 = 0.0400 + 0.0100 = 0.05000$$
> $$1 + k_1 r^2 + k_2 r^4 = 1 + (-0.18)(0.05000) + (0.04)(0.05000)^2 = 1 - 0.00900 + 0.00010 = 0.99110$$
> $$x_d = (0.2000)(0.99110) = 0.19822, \qquad y_d = (-0.1000)(0.99110) = -0.09911$$
> $$u_{\text{dist}} = (2400)(0.19822) + 960 = 1435.73\ \text{px}$$
> $$v_{\text{dist}} = (2400)(-0.09911) + 540 = 302.14\ \text{px}$$
> $$\text{Pixel error} = \sqrt{(1435.73 - 1440.00)^2 + (302.14 - 300.00)^2} = \sqrt{18.23 + 4.58} = 4.78\ \text{px}$$
>
> **Step 3. Stereo depth and uncertainty**
> $$Z = \frac{f_x\,B}{d} = \frac{(2400\ \text{px})(150\ \text{mm})}{450\ \text{px}} = 800.0\ \text{mm}$$
> $$\Delta Z = \frac{Z^2}{f_x\,B}\,\Delta d = \frac{(800.0\ \text{mm})^2}{(2400\ \text{px})(150\ \text{mm})}(0.25\ \text{px}) = \frac{640\,000}{360\,000}(0.25) = 0.444\ \text{mm}$$
>
> > [!success] Answer
> > (a) Ideal pixel is $(1440.0, 300.0)\ \text{px}$, distorted pixel is $(1435.7, 302.1)\ \text{px}$ (a $4.78\ \text{px}$ barrel-distortion error); (b) $Z = 800.0\ \text{mm}$ with depth uncertainty $\Delta Z = 0.444\ \text{mm}$.

## 3. Classical image processing and sub-pixel feature extraction

Once a calibrated, distortion-corrected grayscale image $I(x, y)$ enters memory (typically 8-bit integers from $0$ to $255$, or 12-bit for high dynamic range), classical machine vision extracts deterministic geometric measurements (diameters, thread pitches, hole centroids, and part angles) in under $5\ \text{ms}$ on an industrial CPU. Unlike neural networks, classical operators require no labeled training dataset and have mathematically predictable failure modes *(Steger et al. Ch. 3; Szeliski Ch. 3)*.

### 3.1 Spatial filtering, Sobel gradients, and Canny edge detection

A **2D spatial convolution** slides a small kernel $K$ (typically $3 \times 3$ or $5 \times 5$) across the image to compute a weighted sum at each pixel. Smoothing kernels (such as a **Gaussian filter**) suppress high-frequency sensor shot noise before differentiation, whereas **median filters** remove isolated salt-and-pepper impulses without blurring sharp part edges.

Edges correspond to rapid spatial changes in intensity. The **$3 \times 3$ Sobel operator** combines 1D central differencing with perpendicular smoothing to approximate the horizontal and vertical intensity gradients $G_x$ and $G_y$:

$$K_x = \begin{bmatrix} -1 & 0 & +1 \\ -2 & 0 & +2 \\ -1 & 0 & +1 \end{bmatrix}, \qquad K_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ +1 & +2 & +1 \end{bmatrix}$$

From the local convolutions $G_x = I * K_x$ and $G_y = I * K_y$, the **gradient magnitude** and **edge normal orientation** are:

$$|G| = \sqrt{G_x^2 + G_y^2}, \qquad \theta = \operatorname{atan2}(G_y, G_x)$$

The **Canny edge detector** builds a clean, single-pixel-wide contour from these gradients in four sequential stages: (1) Gaussian smoothing to reject noise, (2) Sobel gradient magnitude and direction, (3) **non-maximum suppression** (keeping only pixels that are local maxima along the gradient direction $\theta$), and (4) **hysteresis thresholding** using a high threshold $T_{\text{high}}$ to seed strong edges and a low threshold $T_{\text{low}}$ to trace connected weak segments without picking up background speckles *(Szeliski Ch. 4; Steger et al. Ch. 3)*.

### 3.2 Otsu thresholding, mathematical morphology, and blob analysis

When backlit parts or high-contrast markings produce a bimodal grayscale histogram (one peak for background, one peak for foreground), **binarization** converts $I(x, y)$ into a binary mask using a threshold $T$. Rather than hard-coding $T$, **Otsu's method** selects the threshold $T^*$ that maximizes the **between-class variance** $\sigma_B^2(T)$:

$$\sigma_B^2(T) = \omega_0(T)\,\omega_1(T)\left[\mu_0(T) - \mu_1(T)\right]^2$$

where $\omega_0, \omega_1$ are the pixel fractions and $\mu_0, \mu_1$ are the mean intensities of the two classes split at $T$. Maximizing $\sigma_B^2(T)$ is mathematically equivalent to minimizing the weighted within-class variance *(Steger et al. Ch. 3)*.

Raw binary masks almost always contain dust specks or internal reflections (pinholes). **Mathematical morphology** cleans binary regions using a small **structuring element** $B$ (a disk or square of $3 \times 3$ or $5 \times 5$ pixels):

- **Erosion ($A \ominus B$):** Keeps a foreground pixel only if the entire structuring element fits inside the region; shrinks boundaries and eliminates thin protrusions.
- **Dilation ($A \oplus B$):** Sets a pixel to foreground if any part of the structuring element touches the region; expands boundaries and bridges small gaps.
- **Opening ($A \circ B = (A \ominus B) \oplus B$):** Erosion followed by dilation. Removes isolated bright noise specks and thin burrs while preserving the original outer size of large parts.
- **Closing ($A \bullet B = (A \oplus B) \ominus B$):** Dilation followed by erosion. Fills internal pinholes and bridges tiny cracks without permanently inflating outer part dimensions *(Steger et al. Ch. 3; Corke Ch. 12)*.

From each cleaned connected region (**blob**), spatial **image moments** $m_{pq} = \sum_{(x,y) \in R} x^p y^q$ yield exact geometric descriptors: area $A = m_{00}$, centroid $(\bar{x}, \bar{y}) = (m_{10}/m_{00}, m_{01}/m_{00})$, and principal axis orientation $\phi = \frac{1}{2}\operatorname{atan2}(2\mu_{11}, \mu_{20} - \mu_{02})$ from central moments $\mu_{pq}$ *(Corke Ch. 12)*.

### 3.3 Sub-pixel edge localization

Integer pixel grids cap naive edge precision at $\pm 0.5\ \text{px}$. Industrial gauging achieves **$0.05\text{ to }0.10\ \text{px}$ repeatability** by fitting a continuous parabola through the gradient magnitude peak $g_0$ at integer location $x_0$ and its two immediate neighbors $g_{-1}$ (at $x_0 - 1$) and $g_{+1}$ (at $x_0 + 1$). Setting the derivative of the fitted quadratic to zero gives the **sub-pixel offset** $\delta$ *(Steger et al. Ch. 3)*:

$$\delta = \frac{g_{-1} - g_{+1}}{2\left(g_{-1} - 2g_0 + g_{+1}\right)}, \qquad x_{\text{edge}} = x_0 + \delta$$

> [!info] Sub-pixel parabolic interpolation
> **Parabolic sub-pixel localization** treats the discrete gradient magnitude around an edge peak as samples of a smooth curve and locates its analytical vertex between pixel centers. Provided the image is well-lit (high signal-to-noise ratio) and not clipped at saturation ($0$ or $255$), sub-pixel fitting improves dimensional repeatability by a factor of $5\text{ to }10$ without buying a higher-megapixel camera.
>
> *(Steger et al. Ch. 3)*

![[mv-cobot-03-image-pipeline-morphology.webp|480]]
*Bimodal grayscale histogram split at the Otsu optimal threshold $T^*$ (a), discrete Sobel gradient magnitudes with 3-point parabolic sub-pixel peak localization (b), and morphological opening vs. closing on binary part masks (c). Based on Steger et al. Ch. 3 and Corke Ch. 12.*

> [!tip] Quick fact
> Remember the morphological order by the first operation: **Opening** starts with **erosion** (removes outside specks); **Closing** starts with **dilation** (fills inside holes). Both pairs restore nominal part dimensions after the second step *(Steger et al. Ch. 3)*.

> [!example] Worked Example 3. Sobel edge gradient and sub-pixel parabolic edge localization *(Engineering-format worked example)*
> (a) A $3 \times 3$ grayscale window centered on pixel $(x, y)$ across a machined chamfer edge contains the intensity matrix:
> $$I = \begin{bmatrix} 40 & 50 & 180 \\ 42 & 110 & 210 \\ 44 & 150 & 220 \end{bmatrix}$$
> Compute the Sobel gradient components $G_x$, $G_y$, gradient magnitude $|G|$, and gradient angle $\theta$.
> (b) Along a horizontal gauge scanline, three consecutive pixels at $x = 100, 101, 102\ \text{px}$ record gradient magnitudes $g_{-1} = 310$, $g_0 = 520$, and $g_{+1} = 410$. Calculate the sub-pixel edge position $x_{\text{edge}}$.
>
> **Basis:** Standard $3 \times 3$ Sobel kernels $K_x, K_y$ (correlation form for symmetric/antisymmetric industrial edge response); 3-point parabolic peak fit $\delta = (g_{-1} - g_{+1}) / [2(g_{-1} - 2g_0 + g_{+1})]$.
>
> **Step 1. Horizontal and vertical Sobel responses**
> $$G_x = (-1)(40) + (1)(180) + (-2)(42) + (2)(210) + (-1)(44) + (1)(220) = -40 + 180 - 84 + 420 - 44 + 220 = 652.0$$
> $$G_y = (-1)(40) + (-2)(50) + (-1)(180) + (1)(44) + (2)(150) + (1)(220) = -40 - 100 - 180 + 44 + 300 + 220 = 244.0$$
>
> **Step 2. Gradient magnitude and edge normal orientation**
> $$|G| = \sqrt{G_x^2 + G_y^2} = \sqrt{652.0^2 + 244.0^2} = \sqrt{425\,104 + 59\,536} = \sqrt{484\,640} = 696.2$$
> $$\theta = \operatorname{atan2}(244.0, 652.0) = 20.52^\circ$$
>
> **Step 3. Sub-pixel parabolic edge location around $x_0 = 101\ \text{px}$**
> $$\delta = \frac{g_{-1} - g_{+1}}{2(g_{-1} - 2g_0 + g_{+1})} = \frac{310 - 410}{2\left[310 - 2(520) + 410\right]} = \frac{-100}{2(-320)} = +0.1563\ \text{px}$$
> $$x_{\text{edge}} = 101 + 0.1563 = 101.156\ \text{px}$$
> Because $g_{+1} = 410 > g_{-1} = 310$, the true peak shifts positively toward $x = 102\ \text{px}$. This matches the positive sign of $\delta$.
>
> > [!success] Answer
> > (a) $G_x = 652$, $G_y = 244$, $|G| = 696.2$, $\theta = 20.52^\circ$; (b) $x_{\text{edge}} = 101.156\ \text{px}$.

## 4. Edge AI visual inspection, classification metrics, and throughput budgeting

Classical edge and blob rules excel at rigid geometric metrology (hole diameter within $\pm 0.05\ \text{mm}$), yet they break down on organic or high-variability cosmetic defects: hairline casting porosity, irregular weld spatter, brushed-steel texture streaks, or torn foil seals whose exact shape changes on every bad unit. Modern factories deploy **Edge AI visual inspection**, running compact deep neural networks directly on a ruggedized fanless industrial PC (with an embedded GPU, NPU, or FPGA) wired to the camera via GigE Vision or CoaXPress, eliminating cloud round-trip latency and keeping plant quality data on premise *(Szeliski Ch. 5; Hornberg Ch. 7)*.

### 4.1 Rule-based vision vs. deep-learning inspection architectures

Industrial edge AI vision maps onto four task families, chosen strictly by what the defect looks like and how much labeled bad-part data exists:

| Vision approach | Network / method | Output | Best industrial fit |
|---|---|---|---|
| **Classical rule-based** | Sub-pixel edges, blob moments, template matching | Exact metric dimensions ($\text{mm}$, degrees) | Precision metrology, fiducial alignment, barcode and printed character reading |
| **Image classification** | Lightweight CNN (ResNet, MobileNet, EfficientNet) | Single pass/fail or defect-class label per ROI | Whole-part sorting, assembly presence/absence with variable textures |
| **Object detection** | Single-stage detector (YOLO, SSD, RT-DETR) | Bounding boxes + class scores for multiple defects | Counting components, locating fasteners, multi-defect PCB boards |
| **Semantic segmentation** | U-Net, DeepLab, Mask R-CNN | Pixel-level defect mask (area, length, shape) | Measuring crack length, adhesive bead continuity, solder void % |
| **Unsupervised anomaly detection** | Autoencoder, PatchCore, PaDiM | Pixel anomaly heatmap trained on **good parts only** | Low-scrap lines where defective samples are rare or unseen defect modes occur |

*(Szeliski Ch. 5; Hornberg Ch. 7)*

> [!tip] Quick fact
> **Do not replace classical sub-pixel metrology with a neural network.** Hybrid pipelines perform best in production: use classical calibrated optics and sub-pixel edge fitting for $\pm 0.01\ \text{mm}$ dimensional tolerances, and reserve Edge AI for subjective cosmetic defects and complex surface textures *(Steger et al. Ch. 3; Hornberg Ch. 7)*.

### 4.2 Confusion matrix, asymmetric inspection cost, and threshold tuning

On a manufacturing line where $98\%$ of parts are good and only $2\%$ are defective, overall **accuracy** is a misleading metric: a broken classifier that labels every single part "PASS" still achieves $98\%$ accuracy while letting $100\%$ of defects escape to the customer. Industrial vision engineers evaluate inspection models using four confusion-matrix counts, treating **Defective = Positive (P)** and **Good = Negative (N)**:

- **True Positive (TP):** Defective part correctly rejected.
- **False Positive (FP) / False Reject (overkill):** Good part wrongly rejected that adds scrap or manual re-inspection labor.
- **False Negative (FN) / Escape (underkill):** Defective part wrongly passed that risks downstream line jams or warranty claims.
- **True Negative (TN):** Good part correctly passed.

From these counts come the standard quality metrics:

$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}, \qquad \text{Recall (TPR)} = \frac{\text{TP}}{\text{TP} + \text{FN}}, \qquad F_1 = \frac{2\,\text{Precision}\cdot\text{Recall}}{\text{Precision} + \text{Recall}}$$

$$\text{False Reject Rate (FPR)} = \frac{\text{FP}}{\text{FP} + \text{TN}}, \qquad \text{Escape Rate (FNR)} = \frac{\text{FN}}{\text{TP} + \text{FN}} = 1 - \text{Recall}$$

Because an escaped defect typically costs $10\times$ to $100\times$ more than a false reject ($C_{\text{FN}} \gg C_{\text{FP}}$), leaving the classifier's probability threshold at the software default $\tau = 0.50$ is rarely economical. Engineers tune $\tau$ along the Precision-Recall curve to minimize expected total inspection cost per batch:

$$C_{\text{total}} = C_{\text{FP}}\,\text{FP}(\tau) + C_{\text{FN}}\,\text{FN}(\tau)$$

Lowering $\tau$ catches more subtle defects (higher recall, lower $C_{\text{FN}}$) at the price of rejecting more borderline good parts (higher FPR, higher $C_{\text{FP}}$).

### 4.3 Edge hardware quantization and deterministic conveyor latency budgeting

A neural network trained in 32-bit floating point (**FP32**) often runs too slowly for a high-speed bottling or stamping line. Deploying to an edge GPU/NPU applies **model quantization**, compressing weights and activations from FP32 to **FP16** (half precision) or **INT8** (8-bit integer with calibration scaling), cutting memory bandwidth by $4\times$ and accelerating matrix multiply-accumulate operations by $2\times\text{ to }4\times$ with under $1\%$ drop in $F_1$ score when calibrated on representative shop-floor frames.

Every part moving past a rejector nozzle imposes a strict **deterministic cycle time** $t_{\text{cycle}} = 60 / R_{\text{ppm}}$ (seconds, for line rate $R_{\text{ppm}}$ parts per minute). The end-to-end latency sum must stay safely below $t_{\text{cycle}}$ with headroom for operating-system jitter:

$$t_{\text{total}} = t_{\text{acq}} + t_{\text{pre}} + t_{\text{inf}} + t_{\text{post}} + t_{\text{act}} \le t_{\text{cycle}}$$

where $t_{\text{acq}}$ is camera exposure plus GigE/CoaXPress frame transfer, $t_{\text{pre}}$ is undistortion/resizing, $t_{\text{inf}}$ is neural inference, $t_{\text{post}}$ is post-processing (non-maximum suppression and PLC Profinet/EtherNet/IP output), and $t_{\text{act}}$ is the pneumatic blow-off or diverter valve actuation margin.

![[mv-cobot-04-edge-ai-pipeline-metrics.webp|480]]
*Asymmetric inspection cost per 10,000 parts versus confidence threshold $\tau$ demonstrating why cost-optimal thresholds sit below 0.50 (a), and conveyor cycle latency budget comparing an unquantized FP32 model that misses the 100 ms deadline against an INT8 quantized model passing with 45 ms headroom (b).*

> [!example] Worked Example 4. Edge AI confusion matrix, asymmetric cost, and conveyor throughput budget *(Engineering-format worked example)*
> An Edge AI vision station inspects $10\,000$ automotive fuel-injector O-rings on a conveyor running at $600\ \text{parts/min}$. Validation yields $\text{TP} = 188$, $\text{FP} = 32$, $\text{FN} = 12$, and $\text{TN} = 9768$ (Defective = Positive). Each false reject costs $\text{USD }1.50$ in rework/scrap, whereas each escaped defective O-ring costs $\text{USD }85.00$ in downstream assembly testing and warranty risk.
> (a) Compute accuracy, precision, recall, $F_1$ score, false reject rate (FPR), and escape rate (FNR).
> (b) Compute the total inspection error cost for the $10\,000$-part lot and the cost share caused by escapes.
> (c) The station's fixed pipeline timings are $t_{\text{acq}} = 12.0\ \text{ms}$, $t_{\text{pre}} = 6.0\ \text{ms}$, $t_{\text{post}} = 4.0\ \text{ms}$, and pneumatic rejector margin $t_{\text{act}} = 15.0\ \text{ms}$. Compare an FP32 model ($t_{\text{inf}} = 68.0\ \text{ms}$) against an INT8 quantized model ($t_{\text{inf}} = 18.0\ \text{ms}$) against the conveyor cycle time, and find the maximum vision frame rate (fps) of the INT8 pipeline.
>
> **Basis:** Positive = Defective; $t_{\text{cycle}} = 60\,000 / R_{\text{ppm}}$ (ms); vision frame rate ceiling excludes parallel pneumatic actuation once pipelined.
>
> **Step 1. Classification metrics**
> $$\text{Accuracy} = \frac{188 + 9768}{10\,000} = 99.56\%$$
> $$\text{Precision} = \frac{188}{188 + 32} = \frac{188}{220} = 85.45\%$$
> $$\text{Recall} = \frac{188}{188 + 12} = \frac{188}{200} = 94.00\%$$
> $$F_1 = \frac{2(0.8545)(0.9400)}{0.8545 + 0.9400} = 89.52\%$$
> $$\text{FPR} = \frac{32}{32 + 9768} = 0.327\%, \qquad \text{FNR (Escape Rate)} = \frac{12}{200} = 6.00\%$$
>
> **Step 2. Asymmetric inspection cost**
> $$C_{\text{FP,tot}} = 32 \times \text{USD }1.50 = \text{USD }48.00$$
> $$C_{\text{FN,tot}} = 12 \times \text{USD }85.00 = \text{USD }1020.00$$
> $$C_{\text{total}} = 48.00 + 1020.00 = \text{USD }1068.00 \quad (\text{USD }0.1068\text{/part})$$
> Escaped defects account for $1020 / 1068 = 95.5\%$ of total inspection error cost, indicating the engineer should lower the confidence threshold $\tau$ to trade a few extra false rejects for higher recall.
>
> **Step 3. Conveyor cycle time and FP32 vs. INT8 latency budget**
> $$t_{\text{cycle}} = \frac{60\,000\ \text{ms/min}}{600\ \text{parts/min}} = 100.0\ \text{ms/part}$$
> $$t_{\text{overhead}} = 12.0 + 6.0 + 4.0 + 15.0 = 37.0\ \text{ms} \implies t_{\text{inf,avail}} = 100.0 - 37.0 = 63.0\ \text{ms}$$
> $$t_{\text{total,FP32}} = 37.0 + 68.0 = 105.0\ \text{ms} > 100.0\ \text{ms} \quad (\text{FAILS cycle deadline by } 5.0\ \text{ms})$$
> $$t_{\text{total,INT8}} = 37.0 + 18.0 = 55.0\ \text{ms} < 100.0\ \text{ms} \quad (\text{PASSES with } 45.0\ \text{ms headroom})$$
> $$\text{Vision throughput ceiling (INT8)} = \frac{1000\ \text{ms/s}}{12.0 + 6.0 + 18.0 + 4.0\ \text{ms}} = \frac{1000}{40.0} = 25.0\ \text{fps}$$
>
> > [!success] Answer
> > (a) Accuracy $99.56\%$, Precision $85.45\%$, Recall $94.00\%$, $F_1 = 89.52\%$, FPR $0.327\%$, FNR $6.00\%$; (b) Total error cost is $\text{USD }1068.00$ per $10\,000$ parts ($95.5\%$ from escapes); (c) FP32 fails at $105.0\ \text{ms}$ vs. the $100.0\ \text{ms}$ cycle, while INT8 passes at $55.0\ \text{ms}$ with a $25.0\ \text{fps}$ vision ceiling.

## 5. Collaborative robotics (cobots) architecture and safety standards

Unlike the heavy fenced articulated welding robot introduced in [[Robotics kinematics, dynamics & control]], a **collaborative robot (cobot)** mounts directly onto a mobile cart or assembly workbench beside a human technician with no perimeter safety cage. Its cast-aluminum or carbon-fiber links carry smooth, rounded housings with zero pinch gaps between joints; internal cables route through hollow-shaft frameless motors and zero-backlash harmonic drives so nothing snags on a sleeve. Inside every joint (or inside the robot base and wrist), dual-channel safety encoders and strain-gauge torque sensors continuously compare measured joint torque against the dynamic model $M(\mathbf{q})\ddot{\mathbf{q}} + C(\mathbf{q},\dot{\mathbf{q}})\dot{\mathbf{q}} + \mathbf{G}(\mathbf{q})$ from [[Robotics kinematics, dynamics & control]]. The instant an unexpected external force touches any link, the torque residual spikes and triggers a Category 0 or Category 1 protective stop within milliseconds *(ISO 10218-2:2025; ISO/TS 15066:2016)*.

### 5.1 ISO 10218:2025 and the four collaborative operation modes

For nearly a decade, collaborative robot safety was governed by **ISO/TS 15066:2016** supplementing ISO 10218-1/2:2011. In **February 2025**, **ISO 10218-1:2025** (robot design) and **ISO 10218-2:2025** (robot system integration) formally incorporated the collaborative requirements and Annex A biomechanical limits of ISO/TS 15066 directly into the core standard, while adding mandatory **industrial cybersecurity** controls so unauthorized network changes cannot alter safety speed or force limits *(ISO 10218-2:2025)*.

> [!info] Collaboration is an application property
> Under **ISO 10218-2:2025**, no robot arm is "inherently safe" by itself. Safety applies to the entire **collaborative application** (robot + end-of-arm tooling + workpiece + workspace layout). A traditional industrial arm with certified safety scanners can operate collaboratively, whereas a lightweight cobot holding a sharp sheet-metal blank, hot soldering iron, or pressurized laser cannot run unguarded in Power and Force Limiting mode.
>
> *(ISO 10218-2:2025)*

Safety-related control functions (safe torque off, safety-rated monitored speed, joint torque monitoring) must meet **ISO 13849-1 Performance Level d (PL d), Category 3** (dual-channel redundant architecture where a single fault does not lead to loss of the safety function) unless the risk assessment justifies a different level *(ISO 13849-1:2023; ISO 10218-1:2025)*.

The standards define **four collaborative operation modes** (which may be combined in one cell):

1. **Safety-Rated Monitored Stop (SRMS):** The robot halts under active servo power (Category 2 stop) whenever a human enters the collaborative workspace, and resumes automatically only after the human leaves. No motion occurs while human and robot share space.
2. **Hand Guiding (HG):** The operator manually moves the robot arm using a force-sensing guiding handle equipped with a three-position **enabling switch** and emergency stop, while the controller enforces gravity compensation and a reduced speed limit (commonly $\le 250\ \text{mm/s}$ in manual guiding).
3. **Speed and Separation Monitoring (SSM):** Safety laser scanners, 3D ToF safety cameras, or pressure mats continuously measure the separation distance between human and robot. As the operator approaches, the robot scales down speed across warning zones and stops completely before contact can occur.
4. **Power and Force Limiting (PFL):** Incidental physical contact between human and robot is treated as a credible event. The cell restricts moving mass, velocity, joint torque, and contact geometry so impact forces and pressures stay strictly below human pain-onset biomechanical thresholds *(ISO/TS 15066:2016; ISO 10218-2:2025)*.

### 5.2 Speed and Separation Monitoring (SSM) protective distance

In SSM mode, the instantaneous distance between the human and any moving part of the robot must never drop below the **protective separation distance** $S_p$ *(ISO/TS 15066:2016; ISO 10218-2:2025)*:

$$S_p = S_h + S_r + S_s + C + Z_d + Z_r$$

- $S_h = v_h (T_r + T_s)$: distance the human can walk or reach toward the robot during system reaction time $T_r$ and robot stopping time $T_s$. When human speed is not directly tracked, the standard assigns a default approach speed $v_h = 1.6\ \text{m/s}$ (for $S_p > 0.5\ \text{m}$) or $2.0\ \text{m/s}$ (for $S_p \le 0.5\ \text{m}$).
- $S_r = v_r\,T_r$: distance the robot moves at speed $v_r$ during sensor and safety-PLC reaction time $T_r$ before braking begins.
- $S_s$: robot braking distance during stopping time $T_s$ (for constant deceleration from $v_r$ to zero, $S_s = \frac{1}{2} v_r T_s$).
- $C$: **intrusion distance** that a part of the human body (such as a hand or arm) can reach past the sensing plane before triggering detection (per ISO 13855).
- $Z_d$ and $Z_r$: position measurement uncertainties of the safety sensor ($Z_d$) and robot controller ($Z_r$).

### 5.3 Power and Force Limiting (PFL): biomechanical limits and transient impact speed

ISO/TS 15066 Annex A (retained in ISO 10218-2:2025) tabulates pain-onset **force ($F$)** and **pressure ($p$)** limits across 29 human body areas for two distinct contact regimes:

- **Quasi-static contact (clamping):** The human body part is trapped against a rigid fixture, workbench, or robot link and cannot recoil. Load persists beyond $0.5\ \text{s}$; the baseline ($1\times$) limits govern.
- **Transient contact (free impact):** The body part sits in open space and can recoil freely, so impact duration stays under $0.5\ \text{s}$ (typically $< 50\ \text{ms}$). For body regions **outside the head, face, and front neck**, transient limits allow up to **$2\times$** the quasi-static force and pressure limits. Contact with the **skull, forehead, and face is not permitted** in transient impact and must be eliminated by workspace geometry *(ISO/TS 15066:2016; ISO 10218-2:2025)*.

| Body region (ISO/TS 15066 Table A.2) | Quasi-static force $F_{\text{qs}}$ (N) | Quasi-static pressure $p_{\text{qs}}$ ($\text{N/cm}^2$) | Transient multiplier ($< 0.5\ \text{s}$) | Effective body mass $m_H$ (kg) | Effective spring constant $k$ (N/mm) |
|---|---|---|---|---|---|
| **Skull / Forehead** | 130 | 130 | Not permitted (avoid) | 4.4 | 150 |
| **Face (jaw)** | 65 | 110 | Not permitted (avoid) | 4.4 | 75 |
| **Chest (sternum / pectoral)** | 140 | 120 / 170 | $2\times$ (280 N) | 40.0 | 25 |
| **Abdomen** | 110 | 140 | $2\times$ (220 N) | 40.0 | 10 |
| **Upper arm (deltoid)** | 150 | 190 | $2\times$ (300 N) | 3.0 | 30 |
| **Hand & fingers (back / pad)** | 140 | 190 / 300 | $2\times$ (280 N) | 0.6 | 75 |

*(ISO/TS 15066:2016 Annex A, Tables A.2–A.4; retained in ISO 10218-2:2025)*

Modeling a transient impact as a one-dimensional inelastic collision between the robot's **effective moving mass** $m_R$ (approximated per ISO/TS 15066 A.3.2 as $m_R = M/2 + m_L$, where $M$ is the total mass of the robot's moving links and $m_L$ is the payload plus tooling mass) and the human body region's effective mass $m_H$ with tissue spring stiffness $k$, the **reduced mass** is:

$$\mu = \left(\frac{1}{m_H} + \frac{1}{m_R}\right)^{-1} = \frac{m_H\,m_R}{m_H + m_R}$$

Equating the maximum transferable impact kinetic energy $E_{\max} = \frac{1}{2}\mu v_{\text{rel,max}}^2$ to the elastic strain energy stored in the human tissue at peak force $F_{\text{gov}}$, $E_{\max} = F_{\text{gov}}^2 / (2k)$, yields the **maximum permissible relative impact speed**:

$$v_{\text{rel,max}} = \frac{F_{\text{gov}}}{\sqrt{\mu\,k}}$$

Both force and pressure limits must hold simultaneously: for a contact patch area $A_c$ (in $\text{cm}^2$), the governing peak force is $F_{\text{gov}} = \min(F_{\max},\; p_{\max} A_c)$. Small or sharp contact edges fail the **pressure limit** long before the force limit is reached; rounding gripper edges or adding compliant foam padding increases $A_c$ and allows higher safe cycle speeds *(ISO/TS 15066:2016)*.

![[mv-cobot-05-cobot-safety-ssm-pfl.webp|480]]
*Speed and Separation Monitoring protective distance components $S_p$ with safety laser scanner zones (a), and ISO/TS 15066 transient permissible velocity $v_{\max}$ versus robot effective mass $m_R$ across hand, upper arm, and chest contact zones (b). Based on ISO/TS 15066:2016 and ISO 10218-2:2025.*

> [!tip] Quick fact
> In PFL commissioning tests using a biofidelic force-measuring device (PFMD), **pressure ($\text{N/cm}^2$) fails before total force ($\text{N}$)** on almost every unpadded metallic gripper. Increasing contact area with rounded chamfered fingers or elastomer pads is cheaper and preserves more cycle throughput than slashing robot speed *(ISO/TS 15066:2016)*.

> [!example] Worked Example 5. Cobot SSM separation distance and PFL transient speed limit *(Engineering-format worked example)*
> (a) **Speed and Separation Monitoring (SSM):** A cobot tending a CNC lathe moves toward an open loading aisle at $v_r = 0.80\ \text{m/s}$. The safety laser scanner and safety PLC have combined reaction time $T_r = 80\ \text{ms}$, and the robot stops uniformly in $T_s = 140\ \text{ms}$. Assume default human approach speed $v_h = 1.60\ \text{m/s}$, intrusion distance $C = 200\ \text{mm}$, scanner uncertainty $Z_d = 50\ \text{mm}$, and robot uncertainty $Z_r = 15\ \text{mm}$. Compute the minimum protective separation distance $S_p$.
> (b) **Power and Force Limiting (PFL):** The same cobot has moving arm mass $M = 12.0\ \text{kg}$ and carries a gripper plus workpiece totaling $m_L = 2.5\ \text{kg}$. Its rounded gripper finger presents a contact area $A_c = 0.60\ \text{cm}^2$. For an unobstructed transient impact with the **back of an operator's hand** ($F_{\text{qs}} = 140\ \text{N}$, $p_{\text{qs}} = 190\ \text{N/cm}^2$, $m_H = 0.60\ \text{kg}$, $k = 75\ \text{N/mm} = 75\,000\ \text{N/m}$), determine whether force or pressure governs, and compute the maximum permissible relative speed $v_{\text{rel,max}}$ and maximum transferable energy $E_{\max}$.
>
> **Basis:** ISO/TS 15066:2016 / ISO 10218-2:2025 SSM equation; transient multiplier $= 2\times$ for hand; $m_R = M/2 + m_L$.
>
> **Step 1. SSM separation components**
> $$S_h = v_h(T_r + T_s) = (1.60\ \text{m/s})(0.080\ \text{s} + 0.140\ \text{s}) = 0.3520\ \text{m} = 352.0\ \text{mm}$$
> $$S_r = v_r\,T_r = (0.80\ \text{m/s})(0.080\ \text{s}) = 0.0640\ \text{m} = 64.0\ \text{mm}$$
> $$S_s = \frac{1}{2} v_r\,T_s = 0.5(0.80\ \text{m/s})(0.140\ \text{s}) = 0.0560\ \text{m} = 56.0\ \text{mm}$$
> $$S_p = 352.0 + 64.0 + 56.0 + 200.0 + 50.0 + 15.0 = 737.0\ \text{mm} = 0.737\ \text{m}$$
> *(Because $S_p > 0.5\ \text{m}$, the $v_h = 1.60\ \text{m/s}$ assumption is self-consistent.)*
>
> **Step 2. Robot effective mass and reduced two-body mass**
> $$m_R = \frac{M}{2} + m_L = \frac{12.0\ \text{kg}}{2} + 2.5\ \text{kg} = 8.50\ \text{kg}$$
> $$\mu = \frac{m_H\,m_R}{m_H + m_R} = \frac{(0.60\ \text{kg})(8.50\ \text{kg})}{0.60\ \text{kg} + 8.50\ \text{kg}} = \frac{5.10}{9.10} = 0.5604\ \text{kg}$$
>
> **Step 3. Transient force limit vs. pressure-capped force**
> $$F_{\max,\text{trans}} = 2\,F_{\text{qs}} = 2(140\ \text{N}) = 280.0\ \text{N}$$
> $$p_{\max,\text{trans}} = 2\,p_{\text{qs}} = 2(190\ \text{N/cm}^2) = 380.0\ \text{N/cm}^2$$
> $$F_{\text{pressure}} = p_{\max,\text{trans}}\,A_c = (380.0\ \text{N/cm}^2)(0.60\ \text{cm}^2) = 228.0\ \text{N}$$
> Since $228.0\ \text{N} < 280.0\ \text{N}$, **contact pressure governs** ($F_{\text{gov}} = 228.0\ \text{N}$).
>
> **Step 4. Maximum permissible transient speed and impact energy**
> $$v_{\text{rel,max}} = \frac{F_{\text{gov}}}{\sqrt{\mu\,k}} = \frac{228.0\ \text{N}}{\sqrt{(0.5604\ \text{kg})(75\,000\ \text{N/m})}} = \frac{228.0}{205.01} = 1.112\ \text{m/s} = 1112\ \text{mm/s}$$
> $$E_{\max} = \frac{F_{\text{gov}}^2}{2k} = \frac{(228.0\ \text{N})^2}{2(75\,000\ \text{N/m})} = 0.3466\ \text{J}$$
> *(Had the engineer checked only the $280\ \text{N}$ force limit, they would have over-estimated the safe speed at $1366\ \text{mm/s}$ and failed the PFMD pressure audit.)*
>
> > [!success] Answer
> > (a) Minimum protective separation distance is $S_p = 737\ \text{mm}$; (b) Contact pressure governs at $F_{\text{gov}} = 228.0\ \text{N}$ and caps transient speed at $v_{\text{rel,max}} = 1.112\ \text{m/s}$ ($1112\ \text{mm/s}$) and impact energy at $E_{\max} = 0.347\ \text{J}$.

## 6. Vision-guided robotics: hand-eye calibration and visual servoing

In a flexible collaborative workcell, parts rarely arrive in expensive machined locating jigs; they arrive loosely arranged on trays or moving belts. Coupling a calibrated machine-vision camera to a cobot eliminates hard fixturing, but the camera reports part locations in its own optical frame $\{C\}$, whereas the robot's inverse kinematics and Jacobian from [[Robotics kinematics, dynamics & control]] operate in the robot base frame $\{B\}$ or end-effector flange frame $\{E\}$. Bridging those two coordinate worlds requires **hand-eye calibration** and **visual servoing** *(Siciliano et al. Ch. 10, pp. 407-468; Corke Ch. 15)*.

### 6.1 Eye-to-hand vs. eye-in-hand calibration ($AX = XB$)

Two physical camera mounting geometries cover industrial vision-guided robotics:

1. **Eye-to-hand (fixed overhead camera):** The camera mounts on an external gantry overlooking the workspace. Its constant pose relative to the robot base is ${}^B T_C$. Once calibrated, any object pose ${}^C T_O$ measured by vision transforms into robot base coordinates by direct matrix multiplication:

$${}^B T_O = {}^B T_C \, {}^C T_O$$

Eye-to-hand setups inspect the next part while the robot is still placing the previous part (zero vision cycle overhead), though the robot arm can momentarily occlude the camera's view.

2. **Eye-in-hand (wrist-mounted camera):** A compact camera bolts directly onto the cobot's tool flange $\{E\}$ with an unknown rigid offset $X = {}^E T_C$. The object pose in base coordinates becomes:

$${}^B T_O = {}^B T_E \, {}^E T_C \, {}^C T_O$$

To solve for the unknown flange-to-camera transform $X = {}^E T_C$, the cobot moves to multiple poses ($i = 1, 2, \dots, m$) viewing a stationary calibration checkerboard. Between any two poses $i$ and $j$, the relative flange motion $A = ({}^B T_{E,i})^{-1} ({}^B T_{E,j})$ and relative camera-to-target motion $B = ({}^C T_{O,i})({}^C T_{O,j})^{-1}$ satisfy the classical **hand-eye matrix equation** *(Corke Ch. 15; Tsai & Lenz)*:

$$A X = X B$$

Because one motion pair leaves rotation about the screw axis ambiguous, solving for $X$ uniquely requires at least **two relative motions with non-parallel rotation axes** (in practice, 10 to 15 diverse 6-DOF wrist poses) *(Corke Ch. 15)*.

### 6.2 Position-Based (PBVS) vs. Image-Based Visual Servoing (IBVS)

Once calibrated, vision can guide the robot in **open-loop ("look-then-move")** fashion for rigid pick-and-place, or inside a **closed-loop visual servoing** controller that updates robot velocity every camera frame ($30\text{ to }100\ \text{Hz}$) to track moving parts or compensate for thermal drift *(Siciliano et al. Ch. 10, pp. 407-468; Corke Ch. 15)*:

> [!info] PBVS versus IBVS
> - **Position-Based Visual Servoing (PBVS):** Uses camera intrinsics and a known 3D CAD model (via Perspective-$n$-Point, PnP) to estimate the object's 3D Cartesian pose error $(\Delta\mathbf{p}, \Delta\mathbf{R})$, then drives the robot along a straight 3D trajectory. PBVS produces clean Cartesian paths, but calibration errors directly bias the final grasp, and features can drift outside the camera's field of view mid-motion.
> - **Image-Based Visual Servoing (IBVS):** Computes the error vector $\mathbf{e}(t) = \mathbf{s}(t) - \mathbf{s}^*$ directly in 2D normalized image coordinates (such as corner points $(x_n, y_n)$ or blob centroids) and maps image error directly to camera velocity $\mathbf{v}_c$. IBVS tolerates rough camera calibration well and keeps features inside the image frame, though poorly conditioned views can generate curved 3D wrist paths.
>
> *(Siciliano et al. Ch. 10, pp. 407-468; Corke Ch. 15)*

For a single 2D point feature $\mathbf{s} = [x_n, y_n]^T$ at depth $Z$ viewed by a moving camera with 6-DOF spatial velocity twist $\mathbf{v}_c = [v_x, v_y, v_z, \omega_x, \omega_y, \omega_z]^T$, differentiating the pinhole projection yields $\dot{\mathbf{s}} = L_s\,\mathbf{v}_c$, where the $2 \times 6$ **image Jacobian (interaction matrix)** $L_s$ is *(Siciliano et al. Ch. 10, pp. 407-468; Corke Ch. 15)*:

$$L_s = \begin{bmatrix} -\dfrac{1}{Z} & 0 & \dfrac{x_n}{Z} & x_n y_n & -(1 + x_n^2) & y_n \\[8pt] 0 & -\dfrac{1}{Z} & \dfrac{y_n}{Z} & 1 + y_n^2 & -x_n y_n & -x_n \end{bmatrix}$$

To drive the image error $\mathbf{e} = \mathbf{s} - \mathbf{s}^*$ exponentially to zero ($\dot{\mathbf{e}} = -\lambda \mathbf{e}$, with proportional gain $\lambda > 0$), the IBVS velocity law uses the Moore-Penrose pseudoinverse $\hat{L}_s^+$ (evaluated with estimated depth $\hat{Z}$):

$$\mathbf{v}_c = -\lambda\,\hat{L}_s^+ (\mathbf{s} - \mathbf{s}^*)$$

Transforming $\mathbf{v}_c$ from the camera frame to the robot end-effector frame and multiplying by the manipulator Jacobian pseudoinverse $J(\mathbf{q})^+$ from [[Robotics kinematics, dynamics & control]] generates the commanded joint velocities $\dot{\mathbf{q}}$. During final peg-in-hole insertion, the cobot blends vision alignment in free space with **Cartesian impedance control** ($\mathbf{F} = K_e(\mathbf{x}_d - \mathbf{x})$) upon contact so millimeter-level vision noise never jams the part or trips the ISO/TS 15066 force limit *(Siciliano et al. Ch. 10)*.

![[mv-cobot-06-hand-eye-visual-servoing.webp|480]]
*Eye-to-hand and eye-in-hand homogeneous transform chains including the $AX = XB$ hand-eye loop (a), and closed-loop Image-Based Visual Servoing (IBVS) block diagram feeding the manipulator Jacobian and cobot impedance controller (b). Based on Siciliano et al. Ch. 10 and Corke Ch. 15.*

> [!tip] Quick fact
> **IBVS still needs a depth estimate $\hat{Z}$** inside the translational columns of $L_s$ ($-1/Z$ and $x_n/Z$), even though it never reconstructs a full 3D pose. Fortunately, IBVS remains locally stable even when $\hat{Z}$ is off by $\pm 30\%$, whereas PBVS loses final positioning accuracy directly in proportion to calibration error *(Corke Ch. 15)*.

> [!example] Worked Example 6. Eye-to-hand coordinate transformation and IBVS velocity command *(Engineering-format worked example)*
> (a) **Eye-to-hand transform:** An overhead vision camera sits bolted above a cobot workbench at base-frame coordinates $\mathbf{p}_C^B = [0.500, 0.200, 0.900]^T\ \text{m}$, looking vertically downward so that $\hat{\mathbf{x}}_C = +\hat{\mathbf{x}}_B$, $\hat{\mathbf{y}}_C = -\hat{\mathbf{y}}_B$, and $\hat{\mathbf{z}}_C = -\hat{\mathbf{z}}_B$. The camera locates a gear blank centroid at ${}^C \mathbf{p}_O = [0.045, -0.030, 0.720]^T\ \text{m}$. Compute the gear blank's pick coordinates ${}^B \mathbf{p}_O$ in the robot base frame.
> (b) **IBVS translational command:** A wrist-mounted eye-in-hand camera hovers at fixed height $Z = 0.50\ \text{m}$ above a fiducial dot ($v_z = 0$, pure planar translation $v_x, v_y$). The dot appears at normalized image coordinates $(x_n, y_n) = (0.12, -0.08)$ while the desired centered target is $(x_n^*, y_n^*) = (0, 0)$. Using proportional IBVS gain $\lambda = 2.5\ \text{s}^{-1}$, compute the commanded camera velocities $v_x$ and $v_y$.
>
> **Basis:** Right-handed rotation matrix check $\det({}^B R_C) = +1$; planar translational sub-block of $L_s$ is $L_{xy} = \operatorname{diag}(-1/Z, -1/Z)$.
>
> **Step 1. Assemble ${}^B T_C$ and verify right-handedness**
> $${}^B T_C = \begin{bmatrix} 1 & 0 & 0 & 0.500 \\ 0 & -1 & 0 & 0.200 \\ 0 & 0 & -1 & 0.900 \\ 0 & 0 & 0 & 1 \end{bmatrix}$$
> Checking determinant: $\det({}^B R_C) = (1)(-1)(-1) = +1$ (valid rotation in $SO(3)$).
>
> **Step 2. Transform object centroid into robot base frame**
> $${}^B \tilde{\mathbf{p}}_O = {}^B T_C \, {}^C \tilde{\mathbf{p}}_O = \begin{bmatrix} 1 & 0 & 0 & 0.500 \\ 0 & -1 & 0 & 0.200 \\ 0 & 0 & -1 & 0.900 \\ 0 & 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 0.045 \\ -0.030 \\ 0.720 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.500 + 0.045 \\ 0.200 - (-0.030) \\ 0.900 - 0.720 \\ 1 \end{bmatrix} = \begin{bmatrix} 0.545 \\ 0.230 \\ 0.180 \\ 1 \end{bmatrix}\ \text{m}$$
> The gear blank sits at $(545.0, 230.0, 180.0)\ \text{mm}$ in the robot base frame (standing $180.0\ \text{mm}$ above the base plane).
>
> **Step 3. IBVS planar camera velocity command**
> With pure $x, y$ camera translation, $\dot{\mathbf{s}} = L_{xy}\mathbf{v}_{xy}$ where $L_{xy} = \begin{bmatrix} -1/Z & 0 \\ 0 & -1/Z \end{bmatrix}$, so $L_{xy}^{-1} = \begin{bmatrix} -Z & 0 \\ 0 & -Z \end{bmatrix}$.
> $$\mathbf{e} = \mathbf{s} - \mathbf{s}^* = \begin{bmatrix} 0.12 \\ -0.08 \end{bmatrix}$$
> $$\begin{bmatrix} v_x \\ v_y \end{bmatrix} = -\lambda\,L_{xy}^{-1}\,\mathbf{e} = +\lambda\,Z\,\mathbf{e} = (2.5\ \text{s}^{-1})(0.50\ \text{m}) \begin{bmatrix} 0.12 \\ -0.08 \end{bmatrix} = \begin{bmatrix} +0.150 \\ -0.100 \end{bmatrix}\ \text{m/s}$$
> Sanity check on signs: the dot sits at $+x_n$ (to the right of center), so moving the camera in $+x_c$ ($+150\ \text{mm/s}$) shifts the dot leftward toward the optical center $x_n^* = 0$.
>
> > [!success] Answer
> > (a) ${}^B \mathbf{p}_O = (545.0, 230.0, 180.0)\ \text{mm}$; (b) $v_x = +0.150\ \text{m/s}$ ($+150\ \text{mm/s}$) and $v_y = -0.100\ \text{m/s}$ ($-100\ \text{mm/s}$).

## 7. Self-checks

> [!question]- 1. Why does closing an industrial lens aperture from $f/5.6$ to $f/22$ often make a machine-vision inspection *worse* instead of sharper?
> > [!success]- Answer
> > Although geometric depth of field widens linearly with $f$-number $N$, light reaching the sensor drops as $1/N^2$ (forcing noisy gain or longer exposure with motion blur) and the **Airy diffraction disk** grows as $d_{\text{Airy}} = 2.44\,\lambda\,N$. At $f/22$ and $\lambda = 0.55\ \mu\text{m}$, $d_{\text{Airy}} \approx 29.5\ \mu\text{m}$ and spans more than 8 pixels on a $3.45\ \mu\text{m}$ sensor, which blurs the entire frame.

> [!question]- 2. A stereo camera rig calibrated at $Z = 0.60\ \text{m}$ achieves a depth uncertainty of $\Delta Z = 0.25\ \text{mm}$. If the camera is raised to $Z = 1.20\ \text{m}$ without changing lenses or baseline, what is the new depth uncertainty?
> > [!success]- Answer
> > Because $\Delta Z = (Z^2 / (f_x B))\,\Delta d$ scales with $Z^2$, doubling $Z$ quadruples the depth uncertainty to $\Delta Z = 4(0.25\ \text{mm}) = 1.00\ \text{mm}$.

> [!question]- 3. A binary mask of a backlit punched gasket has bright dust specks floating in the background and tiny dark glare pinholes inside the gasket ring. Which sequence of morphological operations cleans both without permanently changing the gasket's outer diameter?
> > [!success]- Answer
> > Apply **opening** (erosion followed by dilation) to remove the isolated background dust specks, followed by **closing** (dilation followed by erosion) to fill the internal glare pinholes. Both operations restore nominal outer dimensions after their second step.

> [!question]- 4. An Edge AI defect classifier reports $99.2\%$ accuracy on a line with a $0.8\%$ true defect rate. Why could this model still be completely unusable in production?
> > [!success]- Answer
> > With a $0.8\%$ defect rate, a dummy model that predicts "PASS" on every part achieves $99.2\%$ accuracy while having **$0\%$ recall** and a **$100\%$ escape rate (FNR)**. Always inspect recall, precision, FNR, and asymmetric error cost rather than raw accuracy on imbalanced factory data.

> [!question]- 5. A cobot arm rated for Power and Force Limiting (PFL) is fitted with a sharp pneumatic sheet-metal shear to trim burrs beside an operator. Does the cobot's factory PFL certification make the cell safe without guarding?
> > [!success]- Answer
> > No. Under **ISO 10218-2:2025**, collaboration is an **application property**, not a hardware label. The sharp shear introduces cutting and extreme contact-pressure hazards that violate Annex A biomechanical limits; the application must use guarding, SRMS, or SSM instead of unguarded PFL.

> [!question]- 6. Why does eye-in-hand calibration ($AX = XB$) fail to return a unique transform $X = {}^E T_C$ if the robot only translates in $x, y, z$ or rotates about a single fixed axis?
> > [!success]- Answer
> > Pure translations yield $R_A = R_B = I$, providing zero constraint on the orientation of $X$; rotating about only one fixed axis leaves the rotation angle and translation component along that axis unconstrained. Solving $AX = XB$ uniquely requires at least two relative motions with non-parallel rotation axes.

## Board-Exam Solving Guide (Under 3 Minutes)

### Pattern 1: Industrial optics (DoF, motion blur, and parallax)
- **Spot it:** Given focal length $f$, working distance $Z$, $f$-number $N$, pixel pitch $p_{\text{px}}$, conveyor speed $v$, or off-axis feature height $\Delta h$.
- **3-Minute Steps:**
  1. Compute magnification $m = f / (Z - f)$ and circle of confusion $c$ (usually $2p_{\text{px}}$ unless stated).
  2. Compute $\text{DoF} \approx 2Nc(m + 1)/m^2$ with consistent mm units.
  3. For motion blur, compute $t_{\text{exp,max}} = b_{\text{px}}\,\Delta x_{\text{px}} / v$ (convert $v$ to $\text{mm/s}$ if $\Delta x_{\text{px}}$ is in $\text{mm/px}$).
  4. For entocentric parallax, compute $\Delta r = r\,\Delta h / (Z - \Delta h)$.
- **Traps & conventions:** Mixing $\mu\text{m}$ and $\text{mm}$ inside DoF or motion blur; forgetting that $m = f/(Z - f)$ rather than $f/Z$ at close working distances.
- **Sanity check:** Typical industrial DoF at $f/5.6$ and $Z = 400\ \text{mm}$ is $10\text{ to }30\ \text{mm}$; conveyor exposure times at $0.5\text{ to }1.5\ \text{m/s}$ are typically $20\text{ to }100\ \mu\text{s}$.

### Pattern 2: Camera projection, radial distortion, and stereo depth
- **Spot it:** Given camera intrinsics $(f_x, f_y, c_x, c_y)$, radial coefficients $(k_1, k_2)$, 3D point $(X_c, Y_c, Z_c)$, or stereo baseline $B$ and disparity $d$.
- **3-Minute Steps:**
  1. Normalize first: $x_n = X_c/Z_c$, $y_n = Y_c/Z_c$, then $r^2 = x_n^2 + y_n^2$.
  2. Apply distortion on **normalized** coordinates: $x_d = x_n(1 + k_1 r^2 + k_2 r^4)$, $y_d = y_n(1 + k_1 r^2 + k_2 r^4)$.
  3. Map to pixels last: $u = f_x x_d + c_x$, $v = f_y y_d + c_y$.
  4. For stereo, compute $Z = f_x B / d$ and $\Delta Z = (Z^2 / (f_x B))\,\Delta d$.
- **Traps & conventions:** Never plug raw pixel coordinates $(u, v)$ into $r^2$ in the Brown-Conrady formula; distortion acts on dimensionless normalized coordinates $(x_n, y_n)$.
- **Sanity check:** Negative $k_1$ (barrel distortion) always pulls distorted pixels slightly *closer* to the principal point $(c_x, c_y)$ than the ideal pinhole pixel.

### Pattern 3: Sobel edge gradient and sub-pixel peak fit
- **Spot it:** Given a $3 \times 3$ pixel intensity patch or three adjacent gradient magnitudes $(g_{-1}, g_0, g_{+1})$.
- **3-Minute Steps:**
  1. Multiply the $3 \times 3$ patch elementwise by $K_x$ and $K_y$ and sum to obtain $G_x$ and $G_y$.
  2. Compute $|G| = \sqrt{G_x^2 + G_y^2}$ and $\theta = \operatorname{atan2}(G_y, G_x)$.
  3. Compute sub-pixel offset $\delta = (g_{-1} - g_{+1}) / [2(g_{-1} - 2g_0 + g_{+1})]$ and add to center pixel $x_0$.
- **Traps & conventions:** Forgetting the factor of $2$ in the denominator of $\delta$, or dropping the negative sign when $g_{-1} - 2g_0 + g_{+1} < 0$.
- **Sanity check:** The sub-pixel offset must satisfy $|\delta| \le 0.5\ \text{px}$, and its sign must lean toward whichever neighbor ($g_{-1}$ or $g_{+1}$) is larger.

### Pattern 4: Edge AI inspection metrics, cost, and cycle latency
- **Spot it:** Given TP, FP, FN, TN counts, false-reject vs. escape unit costs, or conveyor parts/min with stage timings.
- **3-Minute Steps:**
  1. Lock convention: **Defective = Positive**. Compute $\text{Precision} = \text{TP}/(\text{TP}+\text{FP})$, $\text{Recall} = \text{TP}/(\text{TP}+\text{FN})$, $\text{FNR} = 1 - \text{Recall}$.
  2. Compute total error cost $C_{\text{total}} = C_{\text{FP}}\,\text{FP} + C_{\text{FN}}\,\text{FN}$.
  3. Convert conveyor rate to cycle time $t_{\text{cycle}} = 60\,000 / R_{\text{ppm}}$ (ms) and compare against $t_{\text{total}} = \sum t_i$.
- **Traps & conventions:** Swapping Precision and Recall denominators, or quoting raw accuracy on imbalanced defect lots.
- **Sanity check:** $F_1$ always lies strictly between Precision and Recall, closer to the smaller of the two.

### Pattern 5: Cobot SSM separation distance and PFL impact velocity
- **Spot it:** Given human speed $v_h$, robot speed $v_r$, reaction/stopping times $(T_r, T_s)$, or ISO/TS 15066 body-region force/pressure limits with arm mass $M$ and payload $m_L$.
- **3-Minute Steps:**
  1. For SSM: compute $S_h = v_h(T_r + T_s)$, $S_r = v_r T_r$, $S_s = \frac{1}{2} v_r T_s$, then sum $S_p = S_h + S_r + S_s + C + Z_d + Z_r$.
  2. For PFL: compute $m_R = M/2 + m_L$ and reduced mass $\mu = m_H m_R / (m_H + m_R)$.
  3. Apply the $2\times$ transient multiplier (never for head/face), check both $F_{\max}$ and $p_{\max} A_c$, and take $F_{\text{gov}} = \min(F_{\max}, p_{\max} A_c)$.
  4. Convert $k$ from $\text{N/mm}$ to $\text{N/m}$ ($\times 1000$) before computing $v_{\text{rel,max}} = F_{\text{gov}} / \sqrt{\mu k}$.
- **Traps & conventions:** Forgetting to multiply $k$ ($\text{N/mm}$) by $1000$ to get $\text{N/m}$, skipping the pressure check $p_{\max} A_c$, or applying the $2\times$ transient multiplier to clamping or head/face contact.
- **Sanity check:** Typical PFL transient speeds sit between $300\ \text{mm/s}$ (heavy arm toward chest) and $1500\ \text{mm/s}$ (light arm toward hand).

### Pattern 6: Hand-eye transform and IBVS velocity command
- **Spot it:** Given camera pose ${}^B T_C$, detected object ${}^C \mathbf{p}_O$, or normalized image error $(x_n, y_n)$ with depth $Z$ and gain $\lambda$.
- **3-Minute Steps:**
  1. Check $\det({}^B R_C) = +1$ and multiply ${}^B \tilde{\mathbf{p}}_O = {}^B T_C \, {}^C \tilde{\mathbf{p}}_O$ (eye-to-hand) or ${}^B T_E {}^E T_C {}^C \tilde{\mathbf{p}}_O$ (eye-in-hand).
  2. For planar IBVS ($v_z = 0$), use $v_x = \lambda Z (x_n - x_n^*)$ and $v_y = \lambda Z (y_n - y_n^*)$.
- **Traps & conventions:** Reversing matrix multiplication order (${}^C T_O {}^B T_C$ is invalid) or flipping the sign of $v_x, v_y$.
- **Sanity check:** Verify physically that moving the camera in the computed direction shifts the feature *toward* the image center.

## Appendix A. Formula Sheet

### Machine vision optics, calibration, and image processing

| Quantity | Formula | Key symbols and units |
|---|---|---|
| Lens f-number | $N = \dfrac{f}{D}$ | $f$ focal length (mm), $D$ entrance aperture (mm) |
| Thin-lens magnification | $m = \dfrac{f}{Z - f}$ | $Z$ working distance (mm) |
| Depth of field (approx.) | $\text{DoF} \approx \dfrac{2 N c (m + 1)}{m^2}$ | $c$ circle of confusion (mm, $\approx 2p_{\text{px}}$) |
| Diffraction Airy disk | $d_{\text{Airy}} = 2.44\,\lambda\,N$ | $\lambda$ wavelength ($\approx 0.55\ \mu\text{m}$ green) |
| Conveyor exposure limit | $t_{\text{exp,max}} = \dfrac{b_{\text{px}}\,\Delta x_{\text{px}}}{v}$ | $b_{\text{px}}$ blur limit (px), $\Delta x_{\text{px}}$ (mm/px), $v$ (mm/s) |
| Entocentric parallax error | $\Delta r = \dfrac{r\,\Delta h}{Z - \Delta h}$ | $r$ radial offset (mm), $\Delta h$ feature height (mm) |
| Pinhole projection | $s_p [u, v, 1]^T = K [R \mid \mathbf{t}] [X_w, Y_w, Z_w, 1]^T$ | $K$ intrinsic matrix (px), $R \in SO(3)$, $\mathbf{t}$ (m) |
| Radial lens distortion | $x_d = x_n(1 + k_1 r^2 + k_2 r^4),\; r^2 = x_n^2 + y_n^2$ | $(x_n, y_n) = (X_c/Z_c, Y_c/Z_c)$ normalized |
| Stereo depth & uncertainty | $Z = \dfrac{f_x B}{d}, \qquad \Delta Z = \dfrac{Z^2}{f_x B}\,\Delta d$ | $B$ baseline (mm), $d$ disparity (px), $\Delta d$ (px) |
| Sobel gradient | $|G| = \sqrt{G_x^2 + G_y^2}, \quad \theta = \operatorname{atan2}(G_y, G_x)$ | $G_x = I * K_x$, $G_y = I * K_y$ |
| Otsu between-class variance | $\sigma_B^2(T) = \omega_0(T)\omega_1(T)[\mu_0(T) - \mu_1(T)]^2$ | $\omega_i$ class weights, $\mu_i$ class means |
| Sub-pixel parabolic peak | $\delta = \dfrac{g_{-1} - g_{+1}}{2(g_{-1} - 2g_0 + g_{+1})}$ | $x_{\text{edge}} = x_0 + \delta$ (px) |

### Edge AI inspection, cobot safety, and visual servoing

| Quantity | Formula | Key symbols and units |
|---|---|---|
| Precision, Recall, $F_1$ | $P = \dfrac{\text{TP}}{\text{TP}+\text{FP}},\; R = \dfrac{\text{TP}}{\text{TP}+\text{FN}},\; F_1 = \dfrac{2PR}{P+R}$ | Defective = Positive |
| False reject & escape rates | $\text{FPR} = \dfrac{\text{FP}}{\text{FP}+\text{TN}}, \quad \text{FNR} = \dfrac{\text{FN}}{\text{TP}+\text{FN}}$ | $\text{FNR} = 1 - \text{Recall}$ |
| Conveyor cycle latency | $t_{\text{total}} = t_{\text{acq}} + t_{\text{pre}} + t_{\text{inf}} + t_{\text{post}} + t_{\text{act}} \le \dfrac{60\,000}{R_{\text{ppm}}}$ | $t_i$ (ms), $R_{\text{ppm}}$ (parts/min) |
| SSM protective distance | $S_p = v_h(T_r + T_s) + v_r T_r + \frac{1}{2} v_r T_s + C + Z_d + Z_r$ | $v_h = 1.6\ \text{m/s}$ ($S_p > 0.5\ \text{m}$) or $2.0\ \text{m/s}$ |
| PFL effective & reduced mass | $m_R = \dfrac{M}{2} + m_L, \qquad \mu = \dfrac{m_H m_R}{m_H + m_R}$ | $M$ moving arm mass, $m_L$ payload, $m_H$ body (kg) |
| PFL transient speed & energy | $v_{\text{rel,max}} = \dfrac{F_{\text{gov}}}{\sqrt{\mu k}}, \qquad E_{\max} = \dfrac{F_{\text{gov}}^2}{2k}$ | $F_{\text{gov}} = \min(F_{\max}, p_{\max} A_c)$ (N), $k$ (N/m) |
| Hand-eye transforms | ${}^B T_O = {}^B T_C {}^C T_O$ (eye-to-hand); $AX = XB$ (eye-in-hand) | $X = {}^E T_C \in SE(3)$ |
| IBVS control law | $\mathbf{v}_c = -\lambda\,\hat{L}_s^+ (\mathbf{s} - \mathbf{s}^*)$ | $\lambda > 0$ ($\text{s}^{-1}$), $L_s$ interaction matrix |

## Appendix B. Board Traps

1. **Over-stopping the aperture into diffraction:** Setting an industrial lens to $f/16$ or $f/22$ widens geometric depth of field but creates an Airy disk wider than several pixels and softens the entire image. Keep apertures near $f/4\text{ to }f/8$.
2. **Using a rolling-shutter camera on a moving conveyor:** Rolling shutters expose rows sequentially over milliseconds and shears fast-moving parts, which ruins dimensional accuracy. Always specify a global-shutter CMOS sensor for moving lines.
3. **Ignoring entocentric parallax on tall parts:** Calibrating radial distortion fixes lens curvature on a single plane, not perspective magnification shifts on raised bosses ($\Delta r = r\Delta h/(Z - \Delta h)$). Use an object-space telecentric lens for tall-part 2D gauging.
4. **Plugging raw pixels into radial distortion equations:** Brown-Conrady coefficients ($k_1, k_2$) apply to dimensionless normalized coordinates $(x_n, y_n) = (X_c/Z_c, Y_c/Z_c)$, never directly to pixel coordinates $(u, v)$.
5. **Assuming stereo depth error grows linearly with distance:** Stereo uncertainty scales with $Z^2$, so moving a stereo camera twice as far away quadruples depth error.
6. **Judging imbalanced inspection models by accuracy:** On a $99\%$ good production line, $99\%$ accuracy can hide a $100\%$ defect escape rate. Always report recall, FNR, precision, and asymmetric error cost.
7. **Leaving the AI threshold at $\tau = 0.50$:** When escaped defects cost $50\times$ more than false rejects, $\tau = 0.50$ is rarely cost-optimal; shift $\tau$ downward along the Precision-Recall curve.
8. **Forgetting fixed overhead in conveyor FPS budgets:** A model running at $50\ \text{ms}$ inference ($20\ \text{fps}$ alone) will still miss a $60\ \text{ms}$ conveyor cycle once camera transfer, preprocessing, PLC I/O, and pneumatic valve actuation are added.
9. **Treating a cobot arm as "inherently safe":** Under ISO 10218-2:2025, safety belongs to the complete application. Sharp grippers, heavy payloads, or clamping pinch points against a rigid table violate PFL regardless of the robot brand.
10. **Applying the $2\times$ transient multiplier to clamping or head contact:** Quasi-static clamping (body trapped against a fixture) is restricted to $1\times$ baseline limits, and transient impact to the skull, forehead, or face is not permitted.
11. **Checking only force and forgetting contact pressure in PFL:** A small unpadded metallic gripper edge ($A_c < 1\ \text{cm}^2$) violates the $\text{N/cm}^2$ pressure limit long before reaching the $\text{N}$ force limit.
12. **Forgetting the $\text{N/mm} \to \text{N/m}$ conversion in $v_{\text{rel,max}}$:** ISO/TS 15066 tables list tissue spring constants $k$ in $\text{N/mm}$. Multiply by $1000$ to get $\text{N/m}$ before evaluating $v_{\text{rel,max}} = F_{\text{gov}}/\sqrt{\mu k}$ in $\text{m/s}$.

## Appendix C. Source Index and Figure Specifications

### Source mapping

| Authoritative reference | Chapters / Clauses used | Sections in this pack |
|---|---|---|
| Steger, Ulrich & Wiedemann, *Machine Vision Algorithms and Applications* (2nd ed., 2018) | Ch. 1 (Image acquisition & optics), Ch. 3 (Calibration, segmentation, sub-pixel edges) | Sections 1, 2, 3 |
| Hornberg (ed.), *Handbook of Machine and Computer Vision* (2nd ed., 2017) | Ch. 1–2 (Industrial optics & illumination), Ch. 6 (3D vision), Ch. 7 (Inspection) | Sections 1, 2, 4 |
| Szeliski, *Computer Vision: Algorithms and Applications* (2nd ed., 2022) | Ch. 2 (Image formation & calibration), Ch. 3–5 (Filtering, edges, deep learning), Ch. 12 (Stereo) | Sections 2, 3, 4 |
| ISO 10218-1:2025 & ISO 10218-2:2025 incorporating ISO/TS 15066:2016 | Collaborative modes (SRMS, HG, SSM, PFL), Annex A Tables A.2–A.4, cybersecurity | Section 5 |
| ISO 13849-1:2023 | Safety-related control systems (PL d, Category 3) | Section 5 |
| Siciliano, Sciavicco, Villani & Oriolo, *Robotics: Modelling, Planning and Control* (2009) | Ch. 10 (Visual servoing: PBVS, IBVS, interaction matrix $L_s$) | Section 6 |
| Corke, *Robotics, Vision and Control* (3rd ed., 2023) | Ch. 11–12 (Camera models & blobs), Ch. 14–15 (Stereo, hand-eye $AX = XB$, IBVS) | Sections 2, 3, 6 |

### Figure inventory (`Images/`)

| Filename | Section | Content and technical basis |
|---|---|---|
| `mv-cobot-01-optics-illumination.webp` | Section 1.3 | DoF vs. f-number curve with diffraction zone, entocentric vs. telecentric ray paths, and brightfield/darkfield/backlight illumination geometry (Steger et al. Ch. 1; Hornberg Ch. 2). |
| `mv-cobot-02-camera-calibration-3d.webp` | Section 2.3 | Brown-Conrady radial distortion grid (ideal, barrel $k_1 < 0$, pincushion $k_1 > 0$) and quadratic stereo depth uncertainty $\Delta Z$ vs. working distance $Z$ (Szeliski Ch. 2, 12). |
| `mv-cobot-03-image-pipeline-morphology.webp` | Section 3.3 | Bimodal histogram with Otsu threshold $T^*$, 3-point parabolic sub-pixel gradient peak fit, and morphological opening vs. closing schematic (Steger et al. Ch. 3). |
| `mv-cobot-04-edge-ai-pipeline-metrics.webp` | Section 4.3 | Asymmetric inspection cost curve vs. confidence threshold $\tau$ and stacked FP32 vs. INT8 conveyor latency budget against a 100 ms cycle deadline (Worked Example 4). |
| `mv-cobot-05-cobot-safety-ssm-pfl.webp` | Section 5.3 | SSM protective separation distance $S_p$ breakdown with scanner zones and ISO/TS 15066 PFL transient velocity curves vs. robot effective mass $m_R$ (ISO/TS 15066:2016; ISO 10218-2:2025). |
| `mv-cobot-06-hand-eye-visual-servoing.webp` | Section 6.2 | Eye-to-hand and eye-in-hand ($AX = XB$) homogeneous transform loops and closed-loop IBVS control block diagram feeding $J(\mathbf{q})^+$ and cobot impedance control (Siciliano et al. Ch. 10; Corke Ch. 15). |

---
type: reading-pack
area: "Mathematics, Engineering Economics and Basic Engineering Sciences"
subject: Computer Fundamentals and Programming
semester: 2nd Year - 2nd Semester
topic: "Machine learning & surrogate modeling"
subtopic:
  - "Supervised learning & regularization"
  - "Surrogate modeling, POD & physics-informed ML"
concepts:
  - supervised vs unsupervised learning, loss functions (MSE, RMSE, MAE, cross-entropy), bias-variance decomposition, and k-fold cross-validation
  - feature scaling (standardization, min-max), Ridge (L2) and Lasso (L1) regularization, condition numbers, and gradient descent stability
  - binary classification, confusion matrix, precision, recall, F1 score, ROC-AUC, Random Forests, gradient boosted trees, and multilayer perceptrons (MLPs) with backpropagation
  - design of computer experiments (DoCE), Latin Hypercube Sampling (LHS), Response Surface Methodology (RSM), Radial Basis Functions (RBF), and Gaussian Process Regression (Kriging)
  - surrogate-based optimization, Bayesian Optimization, Expected Improvement (EI), Lower Confidence Bound (LCB), and Proper Orthogonal Decomposition (POD / SVD)
  - Physics-Informed Neural Networks (PINNs), composite PDE residual loss, Buckingham Pi dimensionless feature engineering, and surrogate break-even analysis
sources:
  - "Forrester, A. I. J., Sobester, A., & Keane, A. J., Engineering Design via Surrogate Modelling: A Practical Guide (Wiley, 2008), Ch. 1 to 3"
  - "Brunton, S. L., & Kutz, J. N., Data-Driven Science and Engineering: Machine Learning, Dynamical Systems, and Control (2nd ed., Cambridge University Press, 2022), Ch. 1, 4, 6, and 11"
  - "Hastie, T., Tibshirani, R., & Friedman, J., The Elements of Statistical Learning (2nd ed., Springer, 2009), Ch. 2, 3, 7, 10, and 15"
  - "Rasmussen, C. E., & Williams, C. K. I., Gaussian Processes for Machine Learning (MIT Press, 2006), Ch. 2 and 4"
  - "Goodfellow, I., Bengio, Y., & Courville, A., Deep Learning (MIT Press, 2016), Ch. 6 to 8"
  - "Raissi, M., Perdikaris, P., & Karniadakis, G. E., Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear PDEs, J. Comput. Phys. 378, pp. 686-707 (2019)"
status: unread
board-subject: MESL
tags:
  - machine-learning
  - surrogate-modeling
  - kriging
  - gaussian-processes
  - bayesian-optimization
  - pod-svd
  - pinns
  - optional-enrichment
  - reading-pack
needs:
  - "[[Programming, data structures & engineering computing]]"
  - "[[Statistical inference, regression & DOE]]"
---

# Machine Learning and Surrogate Modeling for Mechanical Systems (optional)

> [!abstract] Overview
> - **Optional enrichment scope:** This pack extends numerical computing and statistical regression beyond the core Philippine ME board curriculum into machine learning, surrogate modeling, reduced-order modeling, and physics-informed neural networks for mechanical design and diagnostics.
> - **Section 1 (Supervised learning, loss functions, and bias-variance trade-offs):** Motivates surrogate models from expensive CFD and FEA simulations, defines regression loss metrics ($\text{MSE}$, $\text{RMSE}$, $\text{MAE}$, $R^2$), derives the bias-variance decomposition, and establishes $k$-fold cross-validation (Worked Example 1).
> - **Section 2 (Regularized regression, feature scaling, and gradient descent):** Extends ordinary least squares from [[Statistical inference, regression & DOE]] to ill-conditioned engineering datasets via standardization, Ridge ($L_2$) and Lasso ($L_1$) penalties, and batch gradient descent stability bounds (Worked Example 2).
> - **Section 3 (Classification, tree ensembles, and neural networks):** Covers logistic regression, imbalanced fault-diagnosis metrics (Precision, Recall, $F_1$, ROC-AUC), Random Forests, gradient boosted trees, and feedforward multilayer perceptrons with backpropagation (Worked Example 3).
> - **Section 4 (Design of computer experiments and surrogate models):** Contrasts deterministic computer experiments against physical DOE, introducing Latin Hypercube Sampling (LHS), quadratic Response Surface Methodology (RSM), Radial Basis Functions (RBF), and Gaussian Process Regression (Kriging) with posterior uncertainty (Worked Example 4).
> - **Section 5 (Bayesian optimization and Proper Orthogonal Decomposition):** Uses Kriging mean and variance inside Expected Improvement (EI) infill sampling for global design optimization, then applies Singular Value Decomposition (POD/SVD) to compress high-dimensional thermal and flow fields (Worked Example 5).
> - **Section 6 (Physics-informed machine learning and engineering verification):** Embeds governing PDEs into Physics-Informed Neural Networks (PINNs), applies dimensionless feature engineering, and evaluates surrogate computational break-even (Worked Example 6).
> - **Section 7 and review tools:** Seven folded self-checks, a 3-Minute Solving Guide for quantitative patterns, Appendix A (formula sheet), Appendix B (common modeling traps), and Appendix C (source and figure index).

**Sources.** Authoritative engineering and statistical learning references cited by chapter or paper: Forrester, Sobester, and Keane, *Engineering Design via Surrogate Modelling: A Practical Guide* (Wiley, 2008), cited as *(Forrester Ch. n)*; Brunton and Kutz, *Data-Driven Science and Engineering* (2nd ed., Cambridge University Press, 2022), cited as *(Brunton & Kutz Ch. n)*; Hastie, Tibshirani, and Friedman, *The Elements of Statistical Learning* (2nd ed., Springer, 2009), cited as *(Hastie Ch. n)*; Rasmussen and Williams, *Gaussian Processes for Machine Learning* (MIT Press, 2006), cited as *(Rasmussen & Williams Ch. n)*; Goodfellow, Bengio, and Courville, *Deep Learning* (MIT Press, 2016), cited as *(Goodfellow Ch. n)*; and Raissi, Perdikaris, and Karniadakis, *Journal of Computational Physics* 378, pp. 686-707 (2019), cited as *(Raissi et al. 2019)*.

**How to read this pack.** Sections 1 through 3 build core supervised learning concepts (error metrics, regularization, classification, and neural networks) directly on linear regression and numerical algorithms. Sections 4 and 5 address the central mechanical engineering problem: replacing slow FEA or CFD simulations with fast surrogates, Bayesian optimization loops, and reduced-order models. Section 6 shows how conservation laws constrain learned models. Work through the 3-Minute Solving Guide and Self-checks after finishing Section 6.

**Assumed background.** Matrix linear systems, Gaussian elimination, condition-sensitive floating-point arithmetic, and Big-O complexity from [[Programming, data structures & engineering computing]]; ordinary least squares (OLS), sums of squares ($\text{SST} = \text{SSR} + \text{SSE}$), $R^2$, multicollinearity ($\text{VIF}$), normal probabilities, and $2^k$ factorial DOE from [[Statistical inference, regression & DOE]].

---

## 1. From physical simulations to supervised learning and bias-variance trade-offs

### 1.1 Why mechanical systems need surrogate models

Consider designing a centrifugal pump impeller or a gas-turbine blade cooling passage. Evaluating one candidate geometry with a 3D turbulent Navier-Stokes CFD solver or a nonlinear thermal-structural FEA model can take 2 to 12 hours on a workstation. If an optimization algorithm needs 1,000 design evaluations to minimize drag or peak von Mises stress, running the high-fidelity solver directly requires months of compute time *(Forrester Ch. 1)*.

A **surrogate model** (also called a **metamodel** or **response surface**) resolves that bottleneck. You run the expensive physics solver at a carefully chosen set of $n$ design points (for example, 30 to 60 geometries), fit a fast mathematical approximation $\hat{f}(\mathbf{x})$ to the input-output pairs $\{(\mathbf{x}_i, y_i)\}_{i=1}^n$, and then run optimization or uncertainty propagation on $\hat{f}(\mathbf{x})$ in milliseconds *(Forrester Ch. 1; Brunton & Kutz Ch. 4)*.

Machine learning in mechanical engineering spans two broad settings *(Hastie Ch. 1; Brunton & Kutz Ch. 4)*:
- **Supervised learning:** Every training sample carries a known target $y_i$. Predicting a continuous quantity (pressure drop, fatigue life, drag coefficient) is **regression**; predicting a discrete label (healthy bearing vs. inner-race spall vs. misalignment) is **classification**.
- **Unsupervised learning:** Only input measurements $\mathbf{x}_i$ exist, with no target labels. Engineers use unsupervised methods to cluster operating regimes or compress high-dimensional sensor and simulation fields into dominant physical modes (Section 5.2).

> [!info] Surrogate model (metamodel)
> A **surrogate model** is an analytical or statistical approximation $\hat{f}(\mathbf{x})$ trained on a limited budget of expensive high-fidelity simulations or physical tests to predict system responses across a design space at negligible evaluation cost.
>
> Formula: $y = f(\mathbf{x}) + \varepsilon \approx \hat{f}(\mathbf{x})$
>
> Units: matches the physical response $y$ (for example, $\text{MPa}$, $\text{kPa}$, or dimensionless $C_D$).
>
> *(Forrester Ch. 1, pp. 1-4)*

### 1.2 Regression loss functions and validation metrics

In [[Statistical inference, regression & DOE]], ordinary least squares minimized the sum of squared residuals $\text{SSE} = \sum_{i=1}^n (y_i - \hat{y}_i)^2$. Machine learning expresses error on a per-sample basis so models can be compared across datasets of different sizes *(Hastie Ch. 2, 7)*:

$$\text{MSE} = \frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_i)^2, \qquad \text{RMSE} = \sqrt{\text{MSE}}, \qquad \text{MAE} = \frac{1}{n}\sum_{i=1}^n |y_i - \hat{y}_i|$$

- **RMSE** shares the exact physical units of $y$ (for example, $\text{kPa}$ or ${}^\circ\text{C}$) and penalizes large outlier errors heavily because residuals are squared before averaging.
- **MAE** also shares the units of $y$ but weights every residual linearly. That linear weighting reduces sensitivity to occasional faulty sensor spikes.
- **Out-of-sample $R^2$** uses the same ratio $R^2 = 1 - \text{SSE}/\text{SST}$ from [[Statistical inference, regression & DOE]], evaluated on unseen validation data. Unlike training $R^2$ in OLS, **validation $R^2$ can be negative** if the surrogate predicts worse than simply guessing the test-set mean $\bar{y}$.

> [!tip] Quick fact
> **RMSE vs. MAE inequality.** For any set of residuals, $\text{MAE} \le \text{RMSE} \le \sqrt{n}\,\text{MAE}$, with equality $\text{RMSE} = \text{MAE}$ only when all absolute errors $|e_i|$ are identical. A large gap between RMSE and MAE signals that a few extreme outlier predictions dominate the error. *(Hastie Ch. 2)*

### 1.3 Bias-variance decomposition and $k$-fold cross-validation

A flexible model (such as a degree-9 polynomial fit to 10 pump test points) can drive training MSE to zero while oscillating wildly between data points. Evaluating a model on its own training set therefore gives an optimistically biased estimate of real-world accuracy *(Hastie Ch. 7)*.

At any unseen test point $\mathbf{x}_0$, suppose the true data-generating process is $Y = f(\mathbf{x}_0) + \varepsilon$ with $\mathbb{E}[\varepsilon] = 0$ and $\text{Var}(\varepsilon) = \sigma_\varepsilon^2$. Taking the expectation over repeated random training sets splits the **Expected Prediction Error (EPE)** into three non-negative components *(Hastie Ch. 7.3, Eq. 7.9)*:

$$\mathbb{E}\!\left[(Y - \hat{f}(\mathbf{x}_0))^2\right] = \underbrace{\left(\mathbb{E}[\hat{f}(\mathbf{x}_0)] - f(\mathbf{x}_0)\right)^2}_{\text{Bias}^2} + \underbrace{\mathbb{E}\!\left[\left(\hat{f}(\mathbf{x}_0) - \mathbb{E}[\hat{f}(\mathbf{x}_0)]\right)^2\right]}_{\text{Variance}} + \underbrace{\sigma_\varepsilon^2}_{\text{Irreducible noise}}$$

- **High bias (underfitting):** The chosen function family is too rigid to capture the true physical curvature (for example, fitting a straight line to a parabolic pump head-flow curve). Both training error and validation error remain high.
- **High variance (overfitting):** A high-capacity surrogate has too many free parameters relative to the sample count $n$, so it memorizes sensor noise. Training error is very low, while validation error climbs sharply.
- **Irreducible noise ($\sigma_\varepsilon^2$):** Random measurement scatter in physical experiments (transducer noise, ambient fluctuations). No model can achieve an expected MSE below $\sigma_\varepsilon^2$. In deterministic CFD or FEA simulations without mesh noise, $\sigma_\varepsilon^2 = 0$.

To select model complexity and hyperparameters without touching the final test set, engineers partition the dataset into three roles: a **training set** (fits model parameters), a **validation set** (selects hyperparameters such as polynomial degree or penalty $\lambda$), and a locked **test set** (reports final unbiased generalization error once). When engineering simulations are expensive ($n = 20$ to $200$), holding out a large validation split wastes precious runs. **$k$-fold cross-validation** partitions the training data into $k$ equal folds (typically $k = 5$ or $k = 10$), fits the surrogate $k$ times while holding out one fold each round, and averages the validation errors *(Hastie Ch. 7.10; Brunton & Kutz Ch. 4)*:

$$\text{MSE}_{\text{CV}} = \frac{1}{k}\sum_{j=1}^k \text{MSE}_j, \qquad \text{RMSE}_{\text{CV}} = \sqrt{\text{MSE}_{\text{CV}}}$$

When $k = n$, every single simulation point is left out once; this special case is **Leave-One-Out Cross-Validation (LOOCV)**, whose residual sum of squares is called the **PRESS** (Predicted Residual Error Sum of Squares) statistic *(Forrester Ch. 2)*.

![[mlsm-01-bias-variance-cv.webp|480]]
*(a) Bias-variance decomposition showing total validation MSE reaching a minimum at intermediate complexity while training MSE drops monotonically; (b) 5-fold cross-validation workflow with a locked held-out test set. Drawn from Hastie Ch. 7 and Brunton & Kutz Ch. 4.*

> [!example] Worked Example 1. Regression error metrics, 4-fold CV, and bias-variance trade-off
> A mechanical engineer tests a candidate surrogate predicting centrifugal pump efficiency $y$ (%) at four unseen operating points:
>
> | Operating point $i$ | Measured $y_i$ (%) | Predicted $\hat{y}_i$ (%) |
> |---|---|---|
> | 1 | 78.0 | 76.5 |
> | 2 | 82.5 | 84.0 |
> | 3 | 85.0 | 83.0 |
> | 4 | 80.5 | 81.5 |
>
> (a) Compute $\text{SSE}$, $\text{MSE}$, $\text{RMSE}$, $\text{MAE}$, and out-of-sample $R^2$.
> (b) In 4-fold cross-validation across the full dataset, the four fold validation MSEs are $2.25$, $3.61$, $1.96$, and $3.06\ (\%^2)$. Find $\text{MSE}_{\text{CV}}$ and $\text{RMSE}_{\text{CV}}$.
> (c) At a rated design point where true efficiency is $f(\mathbf{x}_0) = 84.0\%$ and test-rig sensor noise has $\sigma_\varepsilon = 0.60\%$, Model A (low-order polynomial) has $\mathbb{E}[\hat{f}_A] = 82.8\%$ and $\text{Std}[\hat{f}_A] = 0.50\%$, while Model B (high-order spline) has $\mathbb{E}[\hat{f}_B] = 83.9\%$ and $\text{Std}[\hat{f}_B] = 1.60\%$. Compare their expected prediction errors and select the better model. *(Hastie Ch. 7 style)*
>
> **Basis.** Definitions of $\text{MSE}$, $\text{RMSE}$, $\text{MAE}$, $R^2$, $k$-fold CV, and bias-variance decomposition.
>
> **Step 1. Compute residuals, SSE, MSE, RMSE, and MAE.**
> $$e_1 = 78.0 - 76.5 = +1.5\%, \quad e_2 = 82.5 - 84.0 = -1.5\%, \quad e_3 = 85.0 - 83.0 = +2.0\%, \quad e_4 = 80.5 - 81.5 = -1.0\%$$
> $$\text{SSE} = (1.5)^2 + (-1.5)^2 + (2.0)^2 + (-1.0)^2 = 2.25 + 2.25 + 4.00 + 1.00 = 9.50\ \%^2$$
> $$\text{MSE} = \frac{9.50}{4} = 2.3750\ \%^2, \qquad \text{RMSE} = \sqrt{2.3750} = 1.5411\%$$
> $$\text{MAE} = \frac{|1.5| + |-1.5| + |2.0| + |-1.0|}{4} = \frac{6.0}{4} = 1.5000\%$$
>
> **Step 2. Compute out-of-sample $R^2$.**
> $$\bar{y} = \frac{78.0 + 82.5 + 85.0 + 80.5}{4} = 81.50\%$$
> $$\text{SST} = (78.0 - 81.5)^2 + (82.5 - 81.5)^2 + (85.0 - 81.5)^2 + (80.5 - 81.5)^2 = 12.25 + 1.00 + 12.25 + 1.00 = 26.50\ \%^2$$
> $$R^2 = 1 - \frac{\text{SSE}}{\text{SST}} = 1 - \frac{9.50}{26.50} = 0.6415 \quad (64.15\%)$$
>
> **Step 3. Compute 4-fold cross-validation error.**
> $$\text{MSE}_{\text{CV}} = \frac{2.25 + 3.61 + 1.96 + 3.06}{4} = \frac{10.88}{4} = 2.7200\ \%^2$$
> $$\text{RMSE}_{\text{CV}} = \sqrt{2.7200} = 1.6492\%$$
>
> **Step 4. Decompose Expected Prediction Error (EPE) for Models A and B.**
> $$\sigma_\varepsilon^2 = (0.60)^2 = 0.3600\ \%^2$$
> $$\text{EPE}_A = (82.8 - 84.0)^2 + (0.50)^2 + 0.3600 = 1.4400 + 0.2500 + 0.3600 = 2.0500\ \%^2 \implies \text{RMSE}_A = 1.4318\%$$
> $$\text{EPE}_B = (83.9 - 84.0)^2 + (1.60)^2 + 0.3600 = 0.0100 + 2.5600 + 0.3600 = 2.9300\ \%^2 \implies \text{RMSE}_B = 1.7117\%$$
>
> Model B is nearly unbiased ($\text{Bias}^2 = 0.01\ \%^2$), but its high variance ($2.56\ \%^2$) produces a larger total prediction error than Model A.
>
> > [!success] Answer
> > (a) $\text{SSE} = \mathbf{9.50\ \%^2}$, $\text{MSE} = \mathbf{2.375\ \%^2}$, $\text{RMSE} = \mathbf{1.54\%}$, $\text{MAE} = \mathbf{1.50\%}$, $R^2 = \mathbf{0.6415}$.
> > (b) $\text{MSE}_{\text{CV}} = \mathbf{2.72\ \%^2}$, $\text{RMSE}_{\text{CV}} = \mathbf{1.65\%}$.
> > (c) **Select Model A** ($\text{EPE}_A = \mathbf{2.05\ \%^2}$, $\text{RMSE}_A = \mathbf{1.43\%}$ vs. $\text{EPE}_B = \mathbf{2.93\ \%^2}$, $\text{RMSE}_B = \mathbf{1.71\%}$).

---

## 2. Regularized regression, feature scaling, and gradient-based optimization

### 2.1 Feature scaling and why raw physical units break optimization

Engineering datasets combine variables separated by many orders of magnitude: pressure in $\text{Pa}$ ($10^5$), wall thickness in $\text{m}$ ($10^{-3}$), and fluid temperature in $\text{K}$ ($10^2$). In unregularized OLS, rescaling a column simply rescales its regression slope $b_j$. Once you introduce a weight penalty (Section 2.2) or iterative gradient descent (Section 2.3), raw unit scales distort the problem severely: a penalty on $\beta_j^2$ unfairly crushes the coefficient of a small-magnitude variable (like thickness in meters, which needs a large slope), and gradient descent oscillates back and forth across steep narrow valleys *(Hastie Ch. 3; Goodfellow Ch. 8)*.

Before training regularized linear models, distance-based surrogates (RBF, Kriging), or neural networks, transform every input feature $x_j$ using one of two standard scalers:
- **Standardization (Z-score scaling):** centers each feature to zero mean and unit standard deviation:
  $$z_{ij} = \frac{x_{ij} - \mu_j}{\sigma_j}$$
- **Min-max normalization:** maps each feature onto $[0, 1]$ (standard in Latin Hypercube Sampling and Kriging design spaces):
  $$\tilde{x}_{ij} = \frac{x_{ij} - x_{j,\min}}{x_{j,\max} - x_{j,\min}}$$

> [!warning] Data leakage during scaling
> Always compute $\mu_j, \sigma_j$ (or $x_{j,\min}, x_{j,\max}$) **strictly on the training fold**, then apply those same training statistics to transform the validation and test sets. Computing scaling statistics across the entire dataset before splitting leaks test-set distribution information into training and artificially lowers validation error *(Hastie Ch. 7)*.

### 2.2 Ridge ($L_2$), Lasso ($L_1$), and Elastic Net regularization

In [[Statistical inference, regression & DOE]], severe multicollinearity ($\text{VIF} > 10$) caused $(\mathbf{X}^T\mathbf{X})$ to become nearly singular. That near-singularity inflates OLS coefficient variance and can flip physical signs. In numerical linear algebra from [[Programming, data structures & engineering computing]], this corresponds to a huge **condition number** $\kappa(\mathbf{X}^T\mathbf{X}) = \lambda_{\max}/\lambda_{\min} \gg 1$.

**Regularization** adds a penalty term proportional to the magnitude of the fitted weights $\boldsymbol{\beta}$ (excluding the intercept $\beta_0$, which is left unpenalized) to trade a small amount of bias for a large drop in variance *(Hastie Ch. 3.4; Brunton & Kutz Ch. 4)*:

- **Ridge regression ($L_2$ penalty):** minimizes squared error plus the squared Euclidean norm of the weights:
  $$J_{\text{ridge}}(\boldsymbol{\beta}) = \|\mathbf{y} - \mathbf{X}\boldsymbol{\beta}\|_2^2 + \lambda \|\boldsymbol{\beta}\|_2^2, \qquad \lambda \ge 0$$
  Setting the gradient to zero yields the closed-form Ridge estimator:
  $$\hat{\boldsymbol{\beta}}_{\text{ridge}} = (\mathbf{X}^T\mathbf{X} + \lambda \mathbf{I})^{-1}\mathbf{X}^T\mathbf{y}$$
  Adding $\lambda \mathbf{I}$ shifts every eigenvalue of $\mathbf{X}^T\mathbf{X}$ upward by $\lambda$, reducing the condition number to $(\lambda_{\max} + \lambda)/(\lambda_{\min} + \lambda)$ and making the matrix invertible even when predictors outnumber samples ($p > n$). Ridge shrinks correlated weights smoothly toward zero, but never sets them to exact zero.

- **Lasso regression ($L_1$ penalty):** replaces the squared norm with the absolute-value norm:
  $$J_{\text{lasso}}(\boldsymbol{\beta}) = \|\mathbf{y} - \mathbf{X}\boldsymbol{\beta}\|_2^2 + \lambda \|\boldsymbol{\beta}\|_1 = \|\mathbf{y} - \mathbf{X}\boldsymbol{\beta}\|_2^2 + \lambda \sum_{j=1}^p |\beta_j|$$
  Geometrically, the $L_1$ constraint region $\sum |\beta_j| \le t$ is a diamond (cross-polytope) with sharp corners sitting directly on the coordinate axes. Expanding MSE ellipses frequently touch a corner first and force irrelevant weights to **exact zero**. Lasso therefore performs automatic **feature selection** and builds sparse physical models *(Hastie Ch. 3.4; Brunton & Kutz Ch. 4)*.

- **Elastic Net:** combines both penalties via $\lambda_1 \|\boldsymbol{\beta}\|_1 + \lambda_2 \|\boldsymbol{\beta}\|_2^2$, retaining Lasso's sparsity while keeping correlated sensor groups together like Ridge *(Hastie Ch. 18)*.

> [!info] Regularization parameter ($\lambda$)
> The **regularization hyperparameter** $\lambda \ge 0$ controls the strength of the weight penalty. At $\lambda = 0$, Ridge and Lasso reduce to ordinary least squares; as $\lambda \to \infty$, all penalized slopes shrink to zero and the predictor reduces to the constant mean $\hat{y} = \bar{y}$. Engineers choose $\lambda$ by minimizing $k$-fold cross-validation error. *(Hastie Ch. 3.4)*

### 2.3 Gradient descent and learning-rate stability

For large datasets, Lasso ($L_1$), logistic regression, or neural networks, closed-form matrix inversion $(\mathbf{X}^T\mathbf{X})^{-1}$ either does not exist or scales as $O(p^3)$ via Gaussian elimination ([[Programming, data structures & engineering computing]] Section 7.3). Instead, training uses **first-order iterative optimization** *(Goodfellow Ch. 4, 8; Brunton & Kutz Ch. 4)*.

At iteration $t$, **batch gradient descent** moves the weight vector $\mathbf{w}$ opposite the gradient of the objective $J(\mathbf{w})$:

$$\mathbf{w}^{(t+1)} = \mathbf{w}^{(t)} - \eta \nabla J(\mathbf{w}^{(t)})$$

where $\eta > 0$ is the **learning rate (step size)**. For a quadratic objective $J(\mathbf{w}) = \frac{1}{2}\mathbf{w}^T \mathbf{H}\mathbf{w} - \mathbf{c}^T\mathbf{w}$ with symmetric positive-definite Hessian $\mathbf{H}$ (such as Ridge regression, where $\mathbf{H} = \mathbf{X}^T\mathbf{X} + \lambda \mathbf{I}$), gradient descent converges if and only if:

$$0 < \eta < \frac{2}{\lambda_{\max}(\mathbf{H})}$$

If $\eta$ is too small, convergence crawls; if $\eta \ge 2/\lambda_{\max}(\mathbf{H})$, iterations overshoot the valley and diverge exponentially. On large datasets, **mini-batch Stochastic Gradient Descent (SGD)** estimates $\nabla J$ on small random subsets of $B$ samples (for example, $B = 32$ or $64$) per step, while **Adam** maintains exponentially decaying moving averages of both the gradient and its squared magnitude to adapt the step size per parameter *(Goodfellow Ch. 8.3 to 8.5)*.

> [!tip] Quick fact
> **Condition number controls GD speed.** On a quadratic bowl, the worst-case convergence factor of gradient descent depends on the Hessian condition number $\kappa = \lambda_{\max}/\lambda_{\min}$. Standardizing input features brings $\kappa$ close to 1 so gradient descent moves almost directly toward the minimum instead of zig-zagging. *(Goodfellow Ch. 8)*

![[mlsm-02-regularization-gd.webp|480]]
*(a) Geometric comparison of Ridge ($L_2$ circular constraint) vs. Lasso ($L_1$ diamond constraint intersecting MSE contours on the axis at $\beta_2 = 0$); (b) gradient descent zig-zagging on unscaled features vs. direct convergence after standardization. Drawn from Hastie Ch. 3 and Goodfellow Ch. 8.*

> [!example] Worked Example 2. Ridge stabilization of a collinear thermal dataset and gradient descent
> A thermal contact conductance study records centered response $y$ ($\text{kW}/(\text{m}^2\cdot\text{K})$) across $n = 4$ tests with two strongly collinear standardized predictors (contact pressure $z_1$ and surface finish index $z_2$):
>
> $$\mathbf{X} = \begin{bmatrix} -1.0 & -0.9 \\ -0.5 & -0.5 \\ 0.5 & 0.5 \\ 1.0 & 0.9 \end{bmatrix}, \qquad \mathbf{y} = \begin{bmatrix} -2.0 \\ -0.8 \\ 1.1 \\ 1.7 \end{bmatrix}$$
>
> (a) Form $\mathbf{X}^T\mathbf{X}$ and $\mathbf{X}^T\mathbf{y}$, find the OLS weights $\hat{\boldsymbol{\beta}}_{\text{OLS}}$, and verify the severe condition number $\kappa(\mathbf{X}^T\mathbf{X})$.
> (b) Apply Ridge regularization with $\lambda = 0.5$ to compute the new condition number and $\hat{\boldsymbol{\beta}}_{\text{ridge}}$.
> (c) Starting from $\mathbf{w}^{(0)} = [0,\; 0]^T$, check the maximum stable learning rate $\eta_{\max}$ for $J(\mathbf{w}) = \frac{1}{2}\|\mathbf{X}\mathbf{w} - \mathbf{y}\|_2^2 + \frac{\lambda}{2}\|\mathbf{w}\|_2^2$ and perform two iterations of batch gradient descent with $\eta = 0.10$. *(Hastie Ch. 3.4 & Goodfellow Ch. 8 style)*
>
> **Basis.** Normal equations $\mathbf{X}^T\mathbf{X}\hat{\boldsymbol{\beta}} = \mathbf{X}^T\mathbf{y}$, Ridge normal equations $(\mathbf{X}^T\mathbf{X} + \lambda \mathbf{I})\hat{\boldsymbol{\beta}}_{\text{ridge}} = \mathbf{X}^T\mathbf{y}$, and Hessian $\mathbf{H} = \mathbf{X}^T\mathbf{X} + \lambda \mathbf{I}$.
>
> **Step 1. Compute $\mathbf{X}^T\mathbf{X}$, $\mathbf{X}^T\mathbf{y}$, and the OLS solution.**
> $$\mathbf{X}^T\mathbf{X} = \begin{bmatrix} 1.0 + 0.25 + 0.25 + 1.0 & 0.9 + 0.25 + 0.25 + 0.9 \\ 0.9 + 0.25 + 0.25 + 0.9 & 0.81 + 0.25 + 0.25 + 0.81 \end{bmatrix} = \begin{bmatrix} 2.50 & 2.30 \\ 2.30 & 2.12 \end{bmatrix}$$
> $$\mathbf{X}^T\mathbf{y} = \begin{bmatrix} (-1.0)(-2.0) + (-0.5)(-0.8) + (0.5)(1.1) + (1.0)(1.7) \\ (-0.9)(-2.0) + (-0.5)(-0.8) + (0.5)(1.1) + (0.9)(1.7) \end{bmatrix} = \begin{bmatrix} 4.65 \\ 4.28 \end{bmatrix}$$
> $$\det(\mathbf{X}^T\mathbf{X}) = (2.50)(2.12) - (2.30)^2 = 5.30 - 5.29 = 0.0100$$
> $$\hat{\boldsymbol{\beta}}_{\text{OLS}} = \frac{1}{0.0100}\begin{bmatrix} 2.12 & -2.30 \\ -2.30 & 2.50 \end{bmatrix}\begin{bmatrix} 4.65 \\ 4.28 \end{bmatrix} = \begin{bmatrix} 1.400 \\ 0.500 \end{bmatrix}$$
> Eigenvalues of $\mathbf{X}^T\mathbf{X}$ satisfy $\mu^2 - 4.62\mu + 0.01 = 0$, giving $\mu_{\max} = 4.6178$ and $\mu_{\min} = 0.002166$:
> $$\kappa(\mathbf{X}^T\mathbf{X}) = \frac{4.6178}{0.002166} = 2132.4$$
>
> **Step 2. Compute the Ridge-regularized matrix, condition number, and weights ($\lambda = 0.5$).**
> $$\mathbf{H} = \mathbf{X}^T\mathbf{X} + 0.5\mathbf{I} = \begin{bmatrix} 3.00 & 2.30 \\ 2.30 & 2.62 \end{bmatrix}$$
> Eigenvalues shift upward by $0.5$: $\mu_{\max,\text{ridge}} = 5.1178$, $\mu_{\min,\text{ridge}} = 0.5022$:
> $$\kappa(\mathbf{H}) = \frac{5.1178}{0.5022} = 10.19$$
> $$\det(\mathbf{H}) = (3.00)(2.62) - (2.30)^2 = 7.86 - 5.29 = 2.5700$$
> $$\hat{\boldsymbol{\beta}}_{\text{ridge}} = \frac{1}{2.5700}\begin{bmatrix} 2.62 & -2.30 \\ -2.30 & 3.00 \end{bmatrix}\begin{bmatrix} 4.65 \\ 4.28 \end{bmatrix} = \begin{bmatrix} 0.9101 \\ 0.8346 \end{bmatrix}$$
> Notice how Ridge cuts the condition number by a factor of over 200 and balances the two collinear weights instead of letting one dominate.
>
> **Step 3. Check GD stability bound and run two iterations ($\eta = 0.10$).**
> $$\eta_{\max} = \frac{2}{\mu_{\max,\text{ridge}}} = \frac{2}{5.1178} = 0.3908 \quad (\eta = 0.10 < 0.3908 \text{ is stable})$$
> Gradient is $\nabla J(\mathbf{w}) = \mathbf{H}\mathbf{w} - \mathbf{X}^T\mathbf{y}$:
> $$\nabla J(\mathbf{w}^{(0)}) = \mathbf{H}\begin{bmatrix} 0 \\ 0 \end{bmatrix} - \begin{bmatrix} 4.65 \\ 4.28 \end{bmatrix} = \begin{bmatrix} -4.65 \\ -4.28 \end{bmatrix}$$
> $$\mathbf{w}^{(1)} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} - 0.10\begin{bmatrix} -4.65 \\ -4.28 \end{bmatrix} = \begin{bmatrix} 0.4650 \\ 0.4280 \end{bmatrix}$$
> $$\nabla J(\mathbf{w}^{(1)}) = \begin{bmatrix} 3.00 & 2.30 \\ 2.30 & 2.62 \end{bmatrix}\begin{bmatrix} 0.4650 \\ 0.4280 \end{bmatrix} - \begin{bmatrix} 4.65 \\ 4.28 \end{bmatrix} = \begin{bmatrix} 2.3794 - 4.65 \\ 2.1909 - 4.28 \end{bmatrix} = \begin{bmatrix} -2.2706 \\ -2.0891 \end{bmatrix}$$
> $$\mathbf{w}^{(2)} = \begin{bmatrix} 0.4650 \\ 0.4280 \end{bmatrix} - 0.10\begin{bmatrix} -2.2706 \\ -2.0891 \end{bmatrix} = \begin{bmatrix} 0.6921 \\ 0.6369 \end{bmatrix}$$
>
> > [!success] Answer
> > (a) $\hat{\boldsymbol{\beta}}_{\text{OLS}} = \mathbf{[1.400,\; 0.500]^T}$, $\kappa(\mathbf{X}^T\mathbf{X}) = \mathbf{2132.4}$.
> > (b) $\kappa(\mathbf{H}) = \mathbf{10.19}$, $\hat{\boldsymbol{\beta}}_{\text{ridge}} = \mathbf{[0.9101,\; 0.8346]^T}$.
> > (c) $\eta_{\max} = \mathbf{0.3908}$; after two GD steps, $\mathbf{w}^{(1)} = \mathbf{[0.4650,\; 0.4280]^T}$ and $\mathbf{w}^{(2)} = \mathbf{[0.6921,\; 0.6369]^T}$ (converging monotonically toward $\hat{\boldsymbol{\beta}}_{\text{ridge}}$).

---

## 3. Classification, tree ensembles, and neural networks for mechanical diagnostics

### 3.1 Logistic regression and imbalanced fault-diagnosis metrics

In rotating machinery maintenance, an accelerometer mounted on a centrifugal pump or gearbox streams vibration features (RMS velocity, kurtosis, bearing-defect harmonic amplitudes). The goal is binary classification: $y = 1$ (fault present) or $y = 0$ (healthy) *(Brunton & Kutz Ch. 5)*.

Linear regression is unsuitable for classification because its output is unbounded. **Logistic regression** passes the linear score $z = \beta_0 + \mathbf{w}^T\mathbf{x}$ through the **logistic sigmoid function** to produce a calibrated fault probability $\hat{p} \in (0, 1)$ *(Hastie Ch. 4.4)*:

$$\hat{p} = \sigma(z) = \frac{1}{1 + e^{-z}}, \qquad \ln\!\left(\frac{\hat{p}}{1 - \hat{p}}\right) = \beta_0 + \mathbf{w}^T\mathbf{x}$$

Parameters are fitted by minimizing **binary cross-entropy (log loss)** rather than squared error:

$$J_{\text{BCE}} = -\frac{1}{n}\sum_{i=1}^n \left[y_i \ln(\hat{p}_i) + (1 - y_i)\ln(1 - \hat{p}_i)\right]$$

Converting $\hat{p}$ to a binary alarm requires a decision threshold $\tau$ (default $\tau = 0.5$, or lower when missed faults carry high downtime cost). Evaluating the alarm produces a $2 \times 2$ **confusion matrix** of True Positives ($\text{TP}$), False Positives ($\text{FP}$, false alarms), False Negatives ($\text{FN}$, missed faults), and True Negatives ($\text{TN}$) *(Hastie Ch. 4; Brunton & Kutz Ch. 5)*:

$$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{N}, \qquad \text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP}}, \qquad \text{Recall (TPR)} = \frac{\text{TP}}{\text{TP} + \text{FN}}$$

$$F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}, \qquad \text{FPR} = \frac{\text{FP}}{\text{FP} + \text{TN}}$$

> [!warning] The accuracy trap in predictive maintenance
> Industrial machinery runs healthy 95% to 99% of the time. A broken classifier that predicts "healthy" on every single window achieves 99% accuracy while missing 100% of bearing failures ($\text{Recall} = 0$, $F_1 = 0$). Always judge imbalanced fault detectors using **Recall**, **Precision**, **$F_1$**, and the **ROC-AUC** (area under the True Positive Rate vs. False Positive Rate curve across all thresholds $\tau \in [0, 1]$). *(Brunton & Kutz Ch. 5)*

### 3.2 Decision trees, Random Forests, and gradient boosted trees

When sensor relationships are nonlinear and involve sharp operating-regime switches (for example, laminar-to-turbulent transition or cavitation onset), tree-based models often outperform linear models on tabular engineering data without requiring feature scaling *(Hastie Ch. 9, 10, 15)*:

- **Decision tree (CART):** Recursively splits the feature space along axis-aligned thresholds ($x_j \le s$) that maximize variance reduction (regression) or reduce **Gini impurity** $G = 1 - \sum_c p_c^2$ (classification). A single deep tree has low bias but high variance: small changes in training data alter the entire tree structure.
- **Random Forest (Bagging + feature subsampling):** Trains $B$ independent deep trees on bootstrap resamples of the training data, restricting each split to a random subset of $m \approx \sqrt{p}$ (classification) or $p/3$ (regression) features, then averages their predictions. Averaging decorrelated trees cuts variance substantially while preserving low bias *(Hastie Ch. 15)*.
- **Gradient Boosted Decision Trees (GBDT, e.g., XGBoost, LightGBM):** Builds shallow trees **sequentially**, where each new tree fits the negative gradient (pseudo-residuals) of the loss left behind by the previous ensemble: $\hat{f}_m(\mathbf{x}) = \hat{f}_{m-1}(\mathbf{x}) + \nu h_m(\mathbf{x})$ with shrinkage rate $\nu \in (0.01, 0.1]$. Boosting reduces bias step by step and is widely used for structured manufacturing and plant telemetry datasets *(Hastie Ch. 10)*.

### 3.3 Multilayer Perceptrons (MLPs) and backpropagation

A **Multilayer Perceptron (MLP)** stacks affine matrix transformations with element-wise nonlinear **activation functions** $\phi(\cdot)$ to approximate arbitrary smooth multivariable functions *(Goodfellow Ch. 6; Brunton & Kutz Ch. 6)*. For layer $\ell \in \{1, \dots, L\}$ taking previous activations $\mathbf{a}^{(\ell-1)}$ (with $\mathbf{a}^{(0)} = \mathbf{x}$):

$$\mathbf{z}^{(\ell)} = \mathbf{W}^{(\ell)}\mathbf{a}^{(\ell-1)} + \mathbf{b}^{(\ell)}, \qquad \mathbf{a}^{(\ell)} = \phi\!\left(\mathbf{z}^{(\ell)}\right)$$

Common hidden-layer activations and their derivatives:
- **ReLU (Rectified Linear Unit):** $\phi(z) = \max(0, z)$, with $\phi'(z) = 1$ for $z > 0$ and $0$ for $z < 0$. Prevents vanishing gradients in deep networks, though neurons stuck at $z < 0$ output zero gradient ("dying ReLU").
- **Hyperbolic tangent ($\tanh$):** $\phi(z) = \tanh(z) \in (-1, 1)$, with $\phi'(z) = 1 - \tanh^2(z)$. Smooth and infinitely differentiable ($C^\infty$), making it the standard activation inside Physics-Informed Neural Networks (Section 6.1) where second derivatives $\partial^2 \hat{u}/\partial x^2$ are needed *(Raissi et al. 2019)*.
- **Linear output layer:** Regression networks omit nonlinear activation on the final output node so predictions $\hat{y}$ can span $(-\infty, +\infty)$.

**Backpropagation** is reverse-mode automatic differentiation (the multivariable chain rule applied backward from the scalar loss $\mathcal{L}$ to every weight matrix). Defining the layer error signal $\boldsymbol{\delta}^{(\ell)} = \partial \mathcal{L} / \partial \mathbf{z}^{(\ell)}$ *(Goodfellow Ch. 6.5)*:

$$\boldsymbol{\delta}^{(L)} = \nabla_{\mathbf{a}^{(L)}}\mathcal{L} \odot \phi'\!\left(\mathbf{z}^{(L)}\right), \qquad \boldsymbol{\delta}^{(\ell)} = \left((\mathbf{W}^{(\ell+1)})^T \boldsymbol{\delta}^{(\ell+1)}\right) \odot \phi'\!\left(\mathbf{z}^{(\ell)}\right)$$

$$\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(\ell)}} = \boldsymbol{\delta}^{(\ell)}\left(\mathbf{a}^{(\ell-1)}\right)^T, \qquad \frac{\partial \mathcal{L}}{\partial \mathbf{b}^{(\ell)}} = \boldsymbol{\delta}^{(\ell)}$$

> [!tip] Quick fact
> **MLP parameter count.** A fully connected layer mapping $n_{\text{in}}$ inputs to $n_{\text{out}}$ neurons contains $(n_{\text{in}} + 1) \times n_{\text{out}}$ trainable parameters (weights plus one bias per neuron). A 3-layer network with architecture $4\text{-}16\text{-}16\text{-}1$ has $(4+1)(16) + (16+1)(16) + (16+1)(1) = 80 + 272 + 17 = 369$ parameters. *(Goodfellow Ch. 6)*

![[mlsm-03-classification-mlp.webp|480]]
*(a) ROC curves comparing bearing fault classifiers alongside the Worked Example 3 operating point ($\text{FPR} = 0.02$, $\text{TPR} = 0.84$); (b) 2-3-1 feedforward MLP showing forward activation flow and backward gradient propagation. Drawn from Hastie Ch. 4 and Goodfellow Ch. 6.*

> [!example] Worked Example 3. Bearing fault confusion matrix and 2-2-1 MLP backpropagation
> **(a) Fault classification:** A vibration monitoring classifier evaluates $N = 1000$ ten-second bearing windows containing 50 genuine inner-race faults (5% prevalence) and 950 healthy windows. It produces $\text{TP} = 42$, $\text{FN} = 8$, $\text{FP} = 19$, and $\text{TN} = 931$. Compute Accuracy, trivial majority-class accuracy, Precision, Recall, $F_1$ score, and False Positive Rate (FPR).
> **(b) MLP forward and backward pass:** A 2-2-1 MLP with ReLU hidden units and a linear output predicts normalized turbine creep strain $y$ from standardized stress and temperature $\mathbf{x} = [1.2,\; 0.8]^T$, with target $y = 2.50$. Current parameters are:
> $$\mathbf{W}^{(1)} = \begin{bmatrix} 0.6 & 0.5 \\ -0.4 & 0.8 \end{bmatrix}, \quad \mathbf{b}^{(1)} = \begin{bmatrix} 0.1 \\ -0.2 \end{bmatrix}, \quad \mathbf{W}^{(2)} = \begin{bmatrix} 1.2 & 0.9 \end{bmatrix}, \quad b^{(2)} = 0.3$$
> Compute the forward prediction $\hat{y}$, squared error loss $\mathcal{L} = \frac{1}{2}(\hat{y} - y)^2$, exact gradients $\partial \mathcal{L}/\partial \mathbf{W}^{(2)}$ and $\partial \mathcal{L}/\partial \mathbf{W}^{(1)}$, and updated output weights $\mathbf{W}^{(2)}_{\text{new}}, b^{(2)}_{\text{new}}$ using learning rate $\eta = 0.10$. *(Goodfellow Ch. 6.5 style)*
>
> **Basis.** Confusion-matrix definitions and backpropagation chain rule with ReLU derivative $\phi'(z) = \mathbf{1}_{z > 0}$.
>
> **Step 1. Compute classification metrics (Part a).**
> $$\text{Accuracy} = \frac{42 + 931}{1000} = 0.9730 \quad (97.30\%), \qquad \text{Trivial accuracy} = \frac{950}{1000} = 0.9500 \quad (95.00\%)$$
> $$\text{Precision} = \frac{42}{42 + 19} = \frac{42}{61} = 0.6885 \quad (68.85\%)$$
> $$\text{Recall (TPR)} = \frac{42}{42 + 8} = \frac{42}{50} = 0.8400 \quad (84.00\%)$$
> $$F_1 = \frac{2(0.6885)(0.8400)}{0.6885 + 0.8400} = 0.7568 \quad (75.68\%)$$
> $$\text{FPR} = \frac{19}{19 + 931} = \frac{19}{950} = 0.0200 \quad (2.00\%)$$
>
> **Step 2. Execute the MLP forward pass (Part b).**
> $$\mathbf{z}^{(1)} = \begin{bmatrix} 0.6 & 0.5 \\ -0.4 & 0.8 \end{bmatrix}\begin{bmatrix} 1.2 \\ 0.8 \end{bmatrix} + \begin{bmatrix} 0.1 \\ -0.2 \end{bmatrix} = \begin{bmatrix} 0.72 + 0.40 + 0.10 \\ -0.48 + 0.64 - 0.20 \end{bmatrix} = \begin{bmatrix} 1.22 \\ -0.04 \end{bmatrix}$$
> Applying ReLU ($\max(0, z)$) shuts off hidden neuron 2:
> $$\mathbf{a}^{(1)} = \begin{bmatrix} 1.22 \\ 0.00 \end{bmatrix}$$
> $$\hat{y} = \mathbf{W}^{(2)}\mathbf{a}^{(1)} + b^{(2)} = (1.2)(1.22) + (0.9)(0.00) + 0.3 = 1.7640$$
> $$\mathcal{L} = \frac{1}{2}(1.7640 - 2.50)^2 = \frac{1}{2}(-0.7360)^2 = 0.2708$$
>
> **Step 3. Backpropagate gradients from output to input.**
> $$\delta^{(2)} = \frac{\partial \mathcal{L}}{\partial \hat{y}} = \hat{y} - y = 1.7640 - 2.50 = -0.7360$$
> $$\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(2)}} = \delta^{(2)} (\mathbf{a}^{(1)})^T = (-0.7360)\begin{bmatrix} 1.22 & 0.00 \end{bmatrix} = \begin{bmatrix} -0.8979 & 0.0000 \end{bmatrix}, \qquad \frac{\partial \mathcal{L}}{\partial b^{(2)}} = -0.7360$$
> $$\boldsymbol{\delta}^{(1)} = \left((\mathbf{W}^{(2)})^T \delta^{(2)}\right) \odot \phi'(\mathbf{z}^{(1)}) = \begin{bmatrix} 1.2(-0.7360) \\ 0.9(-0.7360) \end{bmatrix} \odot \begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} -0.8832 \\ 0.0000 \end{bmatrix}$$
> $$\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(1)}} = \boldsymbol{\delta}^{(1)}\mathbf{x}^T = \begin{bmatrix} -0.8832 \\ 0.0000 \end{bmatrix}\begin{bmatrix} 1.2 & 0.8 \end{bmatrix} = \begin{bmatrix} -1.0598 & -0.7066 \\ 0.0000 & 0.0000 \end{bmatrix}$$
> Notice that neuron 2 receives zero gradient because $z_2^{(1)} = -0.04 < 0$ (ReLU gating).
>
> **Step 4. Update output-layer weights ($\eta = 0.10$).**
> $$\mathbf{W}^{(2)}_{\text{new}} = \begin{bmatrix} 1.2 & 0.9 \end{bmatrix} - 0.10\begin{bmatrix} -0.8979 & 0.0000 \end{bmatrix} = \begin{bmatrix} 1.2898 & 0.9000 \end{bmatrix}$$
> $$b^{(2)}_{\text{new}} = 0.3000 - 0.10(-0.7360) = 0.3736$$
>
> > [!success] Answer
> > (a) $\text{Accuracy} = \mathbf{97.30\%}$ (vs. $95.00\%$ trivial), $\text{Precision} = \mathbf{68.85\%}$, $\text{Recall} = \mathbf{84.00\%}$, $F_1 = \mathbf{75.68\%}$, $\text{FPR} = \mathbf{2.00\%}$.
> > (b) $\hat{y} = \mathbf{1.7640}$, $\mathcal{L} = \mathbf{0.2708}$, $\partial\mathcal{L}/\partial\mathbf{W}^{(2)} = \mathbf{[-0.8979,\; 0.0000]}$, $\mathbf{W}^{(2)}_{\text{new}} = \mathbf{[1.2898,\; 0.9000]}$, $b^{(2)}_{\text{new}} = \mathbf{0.3736}$.

---

## 4. Design of computer experiments and surrogate modeling (RSM, RBF, Kriging)

### 4.1 Why computer experiments differ from physical DOE

In [[Statistical inference, regression & DOE]], physical experiments relied on randomization, replication, and blocking because repeated measurements at the same lathe speed produce random noise. Deterministic FEA and CFD solvers behave differently: running the exact same mesh and boundary conditions twice yields the **exact same number** down to floating-point precision ($\sigma_\varepsilon = 0$). Replicating a simulation point wastes compute hours without adding information, and classical $2^k$ factorial designs place all points at the boundary corners, leaving the interior of a nonlinear design space completely unsampled *(Forrester Ch. 1.3)*.

**Design of Computer Experiments (DoCE)** therefore replaces corner-heavy factorials with **space-filling sampling plans**:
- **Curse of dimensionality in full factorial grids:** Sampling $m$ levels across $d$ design variables requires $m^d$ runs (for $m = 3$ and $d = 10$, $3^{10} = 59{,}049$ CFD runs).
- **Latin Hypercube Sampling (LHS):** For any desired budget of $n$ runs across $d$ dimensions, LHS divides each axis into $n$ equal-probability intervals (strata) and places exactly one sample in each row and column of every 1D projection *(Forrester Ch. 1.4)*. Even if several design variables turn out to have negligible effect on the output, projecting the $n$ points onto the active variables still gives $n$ distinct, non-overlapping values.
- **Maximin LHS and Sobol sequences:** Because a random LHS can accidentally place points along a diagonal, engineers optimize the LHS permutation to maximize the minimum Euclidean distance between any pair of points (**maximin criterion**), or use deterministic low-discrepancy **Sobol sequences** that allow adding new points sequentially without restarting the design *(Forrester Ch. 1.4)*.

### 4.2 Response Surface Methodology (RSM) and Radial Basis Functions (RBF)

Once $n$ training simulations $\{(\mathbf{x}_i, y_i)\}_{i=1}^n$ finish, three surrogate families dominate mechanical engineering practice *(Forrester Ch. 2)*:

1. **Polynomial Response Surface Methodology (RSM):** Fits a second-order polynomial by ordinary least squares (extending [[Statistical inference, regression & DOE]] Section 6.2):
   $$\hat{y}(\mathbf{x}) = \beta_0 + \sum_{i=1}^d \beta_i x_i + \sum_{i=1}^d \beta_{ii} x_i^2 + \sum_{i=1}^{d-1}\sum_{j=i+1}^d \beta_{ij} x_i x_j$$
   The total number of unknown coefficients in a $d$-dimensional quadratic RSM is:
   $$p = \frac{(d + 1)(d + 2)}{2}$$
   RSM is fast, smooth, and easy to differentiate, but it fails on multimodal or strongly non-polynomial responses (such as shock-wave drag rise) and requires at least $n \ge p$ (practically $n \approx 1.5p$ to $2p$) simulations *(Forrester Ch. 2.1)*.

2. **Radial Basis Functions (RBF):** Builds an **exact interpolant** as a weighted sum of radially symmetric basis functions centered at every training point $\mathbf{x}_i$ *(Forrester Ch. 2.3)*:
   $$\hat{f}(\mathbf{x}) = \sum_{i=1}^n w_i \psi\!\left(\|\mathbf{x} - \mathbf{x}_i\|_2\right)$$
   Common kernels include Gaussian $\psi(r) = e^{-r^2/(2\ell^2)}$, multiquadric $\psi(r) = \sqrt{r^2 + c^2}$, and thin-plate spline $\psi(r) = r^2 \ln r$. Enforcing exact interpolation $\hat{f}(\mathbf{x}_j) = y_j$ yields the $n \times n$ linear system $\boldsymbol{\Psi}\mathbf{w} = \mathbf{y}$, solved in $O(n^3)$ time.

### 4.3 Gaussian Process Regression (Kriging)

RSM and plain RBF provide a point prediction $\hat{f}(\mathbf{x}_*)$, but neither tells you **how uncertain** that prediction is far away from your training simulations. **Gaussian Process Regression** (called **Kriging** in aerospace and mechanical optimization) solves this by treating the unknown function $f(\mathbf{x})$ as a realization of a Gaussian random process defined by a mean function $m(\mathbf{x})$ (often zero after centering, or a constant $\mu$) and a positive-definite **covariance kernel** $k(\mathbf{x}, \mathbf{x}')$ *(Rasmussen & Williams Ch. 2; Forrester Ch. 2.4)*.

The most widely used engineering kernel is the **Squared-Exponential (RBF) kernel** (infinitely smooth) or the **Matérn 5/2 kernel** (twice differentiable, better suited to sharp physical transitions) *(Rasmussen & Williams Ch. 4)*:

$$k_{\text{SE}}(\mathbf{x}, \mathbf{x}') = \sigma_f^2 \exp\!\left(-\frac{\|\mathbf{x} - \mathbf{x}'\|_2^2}{2\ell^2}\right)$$

Here $\sigma_f^2$ is the signal variance (output amplitude scale) and $\ell$ is the **correlation length scale** (how far you must move in design space before function values become uncorrelated). For noiseless computer simulations with zero-mean prior and training covariance matrix $K_{ij} = k(\mathbf{x}_i, \mathbf{x}_j)$, the conditional Gaussian distribution at any new design point $\mathbf{x}_*$ gives both the **posterior predictive mean** $\mu_*(\mathbf{x}_*)$ and the **posterior predictive variance** $s_*^2(\mathbf{x}_*)$ *(Rasmussen & Williams Ch. 2.2, Eqs. 2.23-2.24)*:

$$\mu_*(\mathbf{x}_*) = \mathbf{k}_*^T \mathbf{K}^{-1}\mathbf{y} = \mathbf{k}_*^T \boldsymbol{\alpha}, \qquad \text{where } \mathbf{K}\boldsymbol{\alpha} = \mathbf{y}$$

$$s_*^2(\mathbf{x}_*) = k(\mathbf{x}_*, \mathbf{x}_*) - \mathbf{k}_*^T \mathbf{K}^{-1}\mathbf{k}_*$$

where $\mathbf{k}_* = [k(\mathbf{x}_1, \mathbf{x}_*), \dots, k(\mathbf{x}_n, \mathbf{x}_*)]^T$. If the training data contain measurement noise with variance $\sigma_n^2$, replace $\mathbf{K}$ with $\mathbf{K} + \sigma_n^2 \mathbf{I}$ (called a **nugget** term, which also stabilizes near-singular matrices).

> [!info] Gaussian Process (Kriging) exact interpolation property
> For a noiseless Gaussian Process ($\sigma_n^2 = 0$), evaluating at any training point $\mathbf{x}_* = \mathbf{x}_i$ reproduces the exact simulation output $\mu_*(\mathbf{x}_i) = y_i$ and sets the predictive variance to zero ($s_*^2(\mathbf{x}_i) = 0$). Between training points, $s_*(\mathbf{x}_*)$ grows smoothly and maps where the surrogate is uncertain. *(Rasmussen & Williams Ch. 2.2; Forrester Ch. 2.4)*

> [!tip] Quick fact
> **Kriging computational scaling.** Standard GP training requires Cholesky factorization of the $n \times n$ covariance matrix $\mathbf{K}$ at $O(n^3)$ time and $O(n^2)$ memory, followed by $O(n)$ mean evaluation and $O(n^2)$ variance evaluation per query. Kriging excels for $n \approx 20$ to $2{,}000$ expensive simulations; above $n \approx 5{,}000$, engineers switch to sparse GPs, gradient boosted trees, or neural networks. *(Rasmussen & Williams Ch. 2, 8)*

| Surrogate model | Exact interpolation (noiseless)? | Built-in uncertainty $s_*(\mathbf{x})$? | Best sample regime ($n$) | Typical ME strength |
|---|---|---|---|---|
| Quadratic RSM | No (OLS regression) | Parametric CI only | $n \ge (d+1)(d+2)/2$ | Smooth, low-curvature local fits |
| RBF | Yes | No | $10$ to $1{,}000$ | Fast nonlinear interpolation |
| Kriging (GP) | Yes (with $\sigma_n^2 = 0$) | Yes (exact posterior) | $20$ to $2{,}000$ | Bayesian optimization and UQ |
| Tree Ensemble / MLP | No | Ensemble / dropout approx. | $500$ to $10^6+$ | High-dimensional telemetry and large datasets |

![[mlsm-04-lhs-kriging.webp|480]]
*(a) Comparison of a $3 \times 3$ full factorial grid (only 3 distinct projections per axis) against a 9-point Latin Hypercube design (9 distinct projections per axis); (b) 1D Kriging surrogate trained on 5 CFD runs showing exact interpolation at data points and widening $\pm 2 s_*$ uncertainty envelopes in unsampled gaps. Drawn from Forrester Ch. 1-2 and Rasmussen & Williams Ch. 2.*

> [!example] Worked Example 4. RSM design sizing and 3-point Gaussian Process (Kriging) prediction
> **(a) RSM sample sizing:** An aerospace engineer wants to fit a full quadratic Response Surface Model to winglet drag across $d = 5$ geometric parameters. Find the minimum number of unknown RSM coefficients $p$ and compare it to a 3-level full factorial grid ($3^d$).
> **(b) 1D Kriging surrogate:** A noiseless 1D airfoil drag solver produces three centered outputs at $x \in \{0.0, 1.0, 2.0\}$: $\mathbf{y} = [1.20,\; 0.80,\; 1.40]^T$. Using a zero-mean Gaussian Process with squared-exponential kernel $k(x, x') = \sigma_f^2 \exp\!\left(-(x - x')^2 / (2\ell^2)\right)$ where $\sigma_f = 1.0$ and $\ell = 1.0$, compute: (1) the $3 \times 3$ kernel matrix $\mathbf{K}$ and dual weights $\boldsymbol{\alpha} = \mathbf{K}^{-1}\mathbf{y}$; (2) the posterior mean $\mu_*$ and predictive standard deviation $s_*$ at the unseen midpoint $x_* = 0.5$; and (3) verify exact interpolation at $x_* = 1.0$. *(Rasmussen & Williams Ch. 2.2 & Forrester Ch. 2.4 style)*
>
> **Basis.** Quadratic RSM count $p = (d+1)(d+2)/2$; GP posterior equations with $k(x, x') = e^{-(x-x')^2/2}$.
>
> **Step 1. Compare quadratic RSM and full factorial budgets (Part a).**
> $$p = \frac{(5 + 1)(5 + 2)}{2} = \frac{6 \times 7}{2} = 21 \text{ coefficients (minimum 21 simulations)}$$
> $$3^d = 3^5 = 243 \text{ simulations (11.6 times more expensive than RSM minimum)}$$
>
> **Step 2. Build the $3 \times 3$ kernel matrix $\mathbf{K}$ and solve $\mathbf{K}\boldsymbol{\alpha} = \mathbf{y}$ (Part b).**
> Evaluate kernel entries using $e^{-0} = 1.0000$, $e^{-1^2/2} = e^{-0.5} = 0.6065$, and $e^{-2^2/2} = e^{-2.0} = 0.1353$:
> $$\mathbf{K} = \begin{bmatrix} 1.0000 & 0.6065 & 0.1353 \\ 0.6065 & 1.0000 & 0.6065 \\ 0.1353 & 0.6065 & 1.0000 \end{bmatrix}$$
> Solving the symmetric linear system $\mathbf{K}\boldsymbol{\alpha} = [1.20,\; 0.80,\; 1.40]^T$ via Gaussian elimination (or Cholesky factorization):
> $$\boldsymbol{\alpha} = \begin{bmatrix} 1.9234 \\ -1.6736 \\ 2.1547 \end{bmatrix}$$
>
> **Step 3. Compute kernel vector $\mathbf{k}_*$, posterior mean $\mu_*$, and standard deviation $s_*$ at $x_* = 0.5$.**
> Distances from $x_* = 0.5$ to $\{0.0, 1.0, 2.0\}$ are $\{0.5, 0.5, 1.5\}$:
> $$k(0.0, 0.5) = e^{-0.25/2} = 0.8825, \qquad k(1.0, 0.5) = e^{-0.25/2} = 0.8825, \qquad k(2.0, 0.5) = e^{-2.25/2} = 0.3247$$
> $$\mathbf{k}_* = \begin{bmatrix} 0.8825 \\ 0.8825 \\ 0.3247 \end{bmatrix}$$
> $$\mu_*(0.5) = \mathbf{k}_*^T\boldsymbol{\alpha} = (0.8825)(1.9234) + (0.8825)(-1.6736) + (0.3247)(2.1547) = 0.9201$$
> Solving $\mathbf{K}\mathbf{v} = \mathbf{k}_*$ yields $\mathbf{v} = [0.5567,\; 0.5567,\; -0.0885]^T$, so:
> $$s_*^2(0.5) = k(0.5, 0.5) - \mathbf{k}_*^T\mathbf{v} = 1.0000 - \left[(0.8825)(0.5567) + (0.8825)(0.5567) + (0.3247)(-0.0885)\right] = 1.0000 - 0.9821 = 0.0179$$
> $$s_*(0.5) = \sqrt{0.0179} = 0.1338$$
>
> **Step 4. Verify exact interpolation at training point $x_* = 1.0$.**
> At $x_* = 1.0$, $\mathbf{k}_*$ equals column 2 of $\mathbf{K}$, so $\mathbf{K}^{-1}\mathbf{k}_* = [0,\; 1,\; 0]^T$:
> $$\mu_*(1.0) = [0,\; 1,\; 0]\mathbf{y} = 0.8000, \qquad s_*^2(1.0) = 1.0000 - 1.0000 = 0.0000$$
>
> > [!success] Answer
> > (a) Quadratic RSM requires at least $p = \mathbf{21}$ runs vs. $\mathbf{243}$ runs for a $3^5$ full factorial.
> > (b) At $x_* = 0.5$: $\mu_* = \mathbf{0.9201}$ and $s_* = \mathbf{0.1338}$ (95% band $\approx [0.65,\; 1.19]$). At $x_* = 1.0$: $\mu_* = \mathbf{0.8000}$ and $s_* = \mathbf{0.0000}$.

---

## 5. Active learning, Bayesian optimization, and model order reduction (POD / SVD)

### 5.1 Surrogate-based optimization and Expected Improvement (EI)

Fitting a Kriging surrogate once on an initial LHS plan and simply minimizing $\mu_*(\mathbf{x})$ can trap an engineer in a false optimum if the true global minimum lies in a poorly sampled gap. **Bayesian Optimization** (known in mechanical design as **Efficient Global Optimization, EGO**) turns the surrogate into an adaptive search loop *(Forrester Ch. 3.2)*:

1. Run an initial space-filling LHS plan ($n_0 \approx 10d$ simulations) and fit a Kriging model.
2. Maximize a fast **acquisition function** $\alpha(\mathbf{x})$ over the design space to pick the single most informative next design $\mathbf{x}_{\text{next}}$ (infill point).
3. Run the expensive CFD/FEA solver at $\mathbf{x}_{\text{next}}$, append $(\mathbf{x}_{\text{next}}, y_{\text{next}})$ to the dataset, refit the Kriging model, and repeat until the compute budget expires.

The acquisition function balances **exploitation** (sampling where $\mu_*(\mathbf{x})$ is already low) against **exploration** (sampling where uncertainty $s_*(\mathbf{x})$ is high). Two acquisition criteria dominate engineering optimization *(Forrester Ch. 3.2)*:

- **Lower Confidence Bound (LCB, for minimization):**
  $$\text{LCB}(\mathbf{x}) = \mu_*(\mathbf{x}) - \kappa s_*(\mathbf{x}), \qquad \kappa \in [1, 3]$$
  Minimize $\text{LCB}(\mathbf{x})$; larger $\kappa$ favors exploration.

- **Expected Improvement (EI, for minimization):** Let $y_{\min} = \min_{i} y_i$ be the best objective value observed so far. Define improvement $I(\mathbf{x}) = \max(y_{\min} - Y(\mathbf{x}),\; 0)$, where $Y(\mathbf{x}) \sim \mathcal{N}(\mu_*(\mathbf{x}), s_*^2(\mathbf{x}))$. Integrating over the Gaussian predictive density yields the closed-form Expected Improvement *(Forrester Ch. 3.2, Eq. 3.5)*:
  $$\text{EI}(\mathbf{x}) = (y_{\min} - \mu_*(\mathbf{x}))\,\Phi(Z) + s_*(\mathbf{x})\,\phi(Z), \qquad Z = \frac{y_{\min} - \mu_*(\mathbf{x})}{s_*(\mathbf{x})}$$
  where $\Phi(Z)$ and $\phi(Z) = \frac{1}{\sqrt{2\pi}}e^{-Z^2/2}$ are the standard normal CDF and PDF from [[Statistical inference, regression & DOE]]. At every existing training point, $s_*(\mathbf{x}_i) = 0$ and therefore $\text{EI}(\mathbf{x}_i) = 0$, guaranteeing the optimizer never wastes compute re-running an already evaluated design.

> [!tip] Quick fact
> **Two terms of Expected Improvement.** In $\text{EI}(\mathbf{x}) = (y_{\min} - \mu_*)\Phi(Z) + s_*\phi(Z)$, the first term drives **exploitation** (large when predicted mean beats $y_{\min}$), while the second term drives **exploration** (large when $s_*$ is wide). Even a point with $\mu_* > y_{\min}$ can win the next simulation if its uncertainty $s_*$ is sufficiently large. *(Forrester Ch. 3.2)*

### 5.2 Reduced-order modeling via Proper Orthogonal Decomposition (POD / SVD)

Scalar surrogates predict one number at a time (drag, peak stress). Often, however, an engineer needs the **entire 3D temperature, pressure, or displacement field** across $N = 100{,}000$ finite-element nodes for rapid digital-twin updates. Fitting 100,000 independent Kriging models is impractical, yet physical fields are strongly correlated in space because they obey conservation PDEs *(Brunton & Kutz Ch. 1, 11)*.

**Proper Orthogonal Decomposition (POD)** extracts an optimal orthonormal spatial basis directly from $m$ simulation snapshots. Stack each $N$-node field snapshot $\mathbf{u}^{(j)} \in \mathbb{R}^N$ (typically mean-subtracted) as column $j$ of the **snapshot matrix** $\mathbf{X} \in \mathbb{R}^{N \times m}$, and compute its **Singular Value Decomposition (SVD)** *(Brunton & Kutz Ch. 1.2, 11.2)*:

$$\mathbf{X} = \mathbf{U}\boldsymbol{\Sigma}\mathbf{V}^T = \sum_{i=1}^p \sigma_i \mathbf{u}_i \mathbf{v}_i^T, \qquad \sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_p \ge 0$$

- Columns $\mathbf{u}_i \in \mathbb{R}^N$ of $\mathbf{U}$ are the orthonormal **POD spatial modes** (coherent physical patterns such as fundamental thermal gradients or dominant vortex shedding modes).
- Singular values $\sigma_i$ measure each mode's amplitude; $\sigma_i^2$ measures its **modal energy** (variance).
- By the **Eckart-Young-Mirsky theorem**, truncating the SVD to the first $r \ll \min(N, m)$ modes gives the mathematically optimal rank-$r$ approximation $\mathbf{X}_r = \mathbf{U}_r \boldsymbol{\Sigma}_r \mathbf{V}_r^T$ minimizing Frobenius error $\|\mathbf{X} - \mathbf{X}_r\|_F$ *(Brunton & Kutz Ch. 1.2)*.

Engineers choose the truncation rank $r$ using the **cumulative relative energy fraction** $E_r$ (typical threshold $E_r \ge 0.99$ or $0.999$):

$$E_r = \frac{\sum_{i=1}^r \sigma_i^2}{\sum_{i=1}^p \sigma_i^2}$$

Once the $r$ dominant spatial modes $\mathbf{U}_r$ are fixed, any field snapshot is represented by just $r$ scalar modal coefficients $\mathbf{a}(\boldsymbol{\theta}) = \mathbf{U}_r^T \mathbf{u}(\boldsymbol{\theta}) \in \mathbb{R}^r$. Training $r$ tiny Kriging or RBF surrogates (say, $r = 3$ to $10$) on $\mathbf{a}(\boldsymbol{\theta})$ allows reconstructing the entire $100{,}000$-node field $\hat{\mathbf{u}}(\boldsymbol{\theta}) = \bar{\mathbf{u}} + \mathbf{U}_r \hat{\mathbf{a}}(\boldsymbol{\theta})$ in milliseconds (**POD-Kriging** or **non-intrusive ROM**) *(Brunton & Kutz Ch. 11)*.

> [!info] Proper Orthogonal Decomposition (POD)
> **POD** (identical mathematically to Principal Component Analysis, PCA, on centered snapshots) compresses a high-dimensional mechanical field into a low-dimensional linear subspace spanned by the first $r$ left singular vectors $\mathbf{U}_r$ of the snapshot matrix $\mathbf{X}$.
>
> Formula: $\hat{\mathbf{u}}(\boldsymbol{\theta}) = \bar{\mathbf{u}} + \sum_{i=1}^r a_i(\boldsymbol{\theta})\,\mathbf{u}_i$
>
> *(Brunton & Kutz Ch. 1.2, 11.2)*

![[mlsm-05-bo-pod.webp|480]]
*(a) Expected Improvement acquisition curve derived from the Figure 4b Kriging surrogate, selecting the next infill simulation at $x_{\text{next}} = 1.18$ while vanishing at all existing training points; (b) POD singular value decay and cumulative energy reaching 99.60% at $r = 3$ modes (Worked Example 5). Drawn from Forrester Ch. 3 and Brunton & Kutz Ch. 1.*

> [!example] Worked Example 5. Expected Improvement infill selection and POD energy truncation
> **(a) Bayesian Optimization infill choice:** In minimizing turbine-blade pressure-loss coefficient $y$, the best CFD result observed so far is $y_{\min} = 0.800$. A Kriging surrogate evaluates two candidate blade designs:
> - **Candidate A (exploitation):** $\mu_A = 0.780$, $s_A = 0.040$
> - **Candidate B (exploration):** $\mu_B = 0.820$, $s_B = 0.150$
>
> Compute $\text{EI}$ and $\text{LCB}$ (with $\kappa = 2.0$) for both candidates and determine which blade geometry should be simulated next.
> **(b) POD modal truncation:** An SVD of a 2D heat-exchanger temperature snapshot matrix yields six non-zero singular values: $\boldsymbol{\sigma} = [42.0,\; 15.0,\; 6.0,\; 2.5,\; 1.2,\; 0.6]$. Find the minimum number of POD modes $r$ required to capture at least $99.0\%$ of total thermal field energy. *(Forrester Ch. 3.2 & Brunton & Kutz Ch. 1.2 style)*
>
> **Basis.** Standard normal PDF $\phi(Z) = \frac{1}{\sqrt{2\pi}}e^{-Z^2/2}$ and CDF $\Phi(Z)$ from [[Statistical inference, regression & DOE]]; POD cumulative energy $E_r = \sum_{i=1}^r \sigma_i^2 / \sum_{i=1}^p \sigma_i^2$.
>
> **Step 1. Evaluate Expected Improvement and LCB for Candidate A.**
> $$Z_A = \frac{y_{\min} - \mu_A}{s_A} = \frac{0.800 - 0.780}{0.040} = +0.5000$$
> From standard normal tables: $\Phi(0.5000) = 0.6915$, $\phi(0.5000) = 0.3521$.
> $$\text{EI}_A = (0.800 - 0.780)(0.6915) + (0.040)(0.3521) = 0.01383 + 0.01408 = 0.02791$$
> $$\text{LCB}_A = 0.780 - 2.0(0.040) = 0.7000$$
>
> **Step 2. Evaluate Expected Improvement and LCB for Candidate B.**
> $$Z_B = \frac{y_{\min} - \mu_B}{s_B} = \frac{0.800 - 0.820}{0.150} = -0.1333$$
> From standard normal tables: $\Phi(-0.1333) = 0.4470$, $\phi(-0.1333) = 0.3954$.
> $$\text{EI}_B = (0.800 - 0.820)(0.4470) + (0.150)(0.3954) = -0.00894 + 0.05931 = 0.05037$$
> $$\text{LCB}_B = 0.820 - 2.0(0.150) = 0.5200$$
> Even though Candidate B has a worse predicted mean ($0.820 > 0.800$), its wide uncertainty gives both higher $\text{EI}$ ($0.05037 > 0.02791$) and lower $\text{LCB}$ ($0.520 < 0.700$). Both criteria select Candidate B.
>
> **Step 3. Compute POD squared singular values and cumulative energy (Part b).**
> $$\sigma_i^2 = [1764.00,\; 225.00,\; 36.00,\; 6.25,\; 1.44,\; 0.36]$$
> $$\sum_{i=1}^6 \sigma_i^2 = 1764.00 + 225.00 + 36.00 + 6.25 + 1.44 + 0.36 = 2033.05$$
> $$E_1 = \frac{1764.00}{2033.05} = 86.77\%, \qquad E_2 = \frac{1764.00 + 225.00}{2033.05} = 97.83\%, \qquad E_3 = \frac{1989.00 + 36.00}{2033.05} = 99.60\%$$
> Retaining $r = 3$ modes exceeds the $99.0\%$ energy threshold while cutting the state dimension in half (and by orders of magnitude relative to the mesh node count $N$).
>
> > [!success] Answer
> > (a) **Simulate Candidate B next**: $\text{EI}_B = \mathbf{0.0504} > \text{EI}_A = \mathbf{0.0279}$ (and $\text{LCB}_B = \mathbf{0.520} < \text{LCB}_A = \mathbf{0.700}$).
> > (b) Minimum POD rank is $r = \mathbf{3}$ modes, capturing $\mathbf{99.60\%}$ of total thermal energy.

---

## 6. Physics-informed machine learning (PINNs) and engineering verification

### 6.1 Physics-Informed Neural Networks (PINNs)

Purely data-driven ML models know nothing about conservation of mass, momentum, or energy. Inside the convex hull of training data, a neural network or tree ensemble interpolates well; outside that region, it can predict negative Kelvin temperatures, violate the First Law of Thermodynamics, or diverge wildly *(Raissi et al. 2019; Brunton & Kutz Ch. 6)*.

**Physics-Informed Neural Networks (PINNs)** solve this limitation by training a smooth neural network $\hat{u}(\mathbf{x}, t; \boldsymbol{\theta})$ (typically using $\tanh$ activations) against a **composite loss function** that penalizes both measurement error and violation of the governing differential equation *(Raissi et al. 2019)*:

$$\mathcal{L}_{\text{total}}(\boldsymbol{\theta}) = w_{\text{data}}\mathcal{L}_{\text{data}} + w_{\text{BC}}\mathcal{L}_{\text{BC}} + w_{\text{PDE}}\mathcal{L}_{\text{PDE}}$$

For a general PDE $\mathcal{N}[u](\mathbf{x}, t) = 0$ on domain $\Omega$ with boundary condition $\mathcal{B}[u] = g$ on $\partial\Omega$:
- **$\mathcal{L}_{\text{data}}$** measures MSE at sparse sensor locations $\{(\mathbf{x}_i, u_i)\}_{i=1}^{N_d}$.
- **$\mathcal{L}_{\text{BC}}$** measures MSE against known boundary and initial conditions at $N_b$ boundary points.
- **$\mathcal{L}_{\text{PDE}}$** evaluates the exact derivatives $\partial \hat{u}/\partial x, \partial^2 \hat{u}/\partial x^2, \partial \hat{u}/\partial t$ via **automatic differentiation** at $N_c$ interior **collocation points** (which need zero labeled data!) and minimizes the squared PDE residual:
  $$\mathcal{L}_{\text{PDE}} = \frac{1}{N_c}\sum_{j=1}^{N_c} \left|\mathcal{N}[\hat{u}](\mathbf{x}_j, t_j)\right|^2$$

For example, in 1D steady heat conduction through a plane wall with thermal conductivity $k$ and uniform internal heat generation $\dot{q}'''$, the governing ODE residual is $R(x) = k \frac{d^2\hat{T}}{dx^2} + \dot{q}'''$. Always **nondimensionalize** the PDE residual (for instance, dividing $R(x)$ by $\dot{q}'''$) before adding $\mathcal{L}_{\text{PDE}}$ to $\mathcal{L}_{\text{data}}$ so that mismatched physical units (such as $10^5\ \text{W/m}^3$ vs. $10^1\ {}^\circ\text{C}$) do not drown out the boundary or sensor terms *(Raissi et al. 2019)*.

> [!info] Collocation points in a PINN
> **Collocation points** are unlabeled coordinates sampled across the physical interior $\Omega$ (often via Latin Hypercube Sampling) where the PINN evaluates and penalizes the governing PDE residual $\mathcal{N}[\hat{u}] = 0$. Because collocation points require no experimental sensors or FEA runs, they allow a PINN to extrapolate accurately across unmeasured regions of a component. *(Raissi et al. 2019)*

### 6.2 Dimensionless feature engineering and engineering verification (VVUQ)

Even without a full PINN, mechanical engineers inject domain physics into standard surrogates through **Buckingham $\Pi$ dimensionless feature engineering**: instead of feeding raw velocity $V$, diameter $D$, density $\rho$, viscosity $\mu$, and pipe roughness $\varepsilon$ into a 5D pressure-drop regressor, transform the inputs into Reynolds number $\text{Re} = \rho V D/\mu$ and relative roughness $\varepsilon/D$. Reducing 5 raw variables to 2 dimensionless groups cuts the required training budget and automatically enforces dynamic similarity across pipe sizes and fluids.

Before deploying any ML surrogate into a design loop or control system, run three **Verification, Validation, and Uncertainty Quantification (VVUQ)** checks:
1. **Out-of-distribution (OOD) guardrails:** Flag any query point outside the training bounding box or whose Kriging predictive standard deviation $s_*(\mathbf{x}_*)$ exceeds a safety threshold; never trust black-box extrapolation.
2. **Physical sanity checks:** Verify boundary values, sign constraints (positive absolute pressures, efficiency $\eta \in [0, 1]$), and known monotonicity (higher flow rate increases pipe friction loss).
3. **Computational break-even check:** A surrogate is only justified when the total number of required design evaluations $N$ exceeds the **break-even evaluation count** $N_{\text{BE}}$ where upfront training cost pays back the per-evaluation savings:
   $$N_{\text{train}} t_{\text{sim}} + t_{\text{fit}} + N_{\text{BE}} t_{\text{surr}} = N_{\text{BE}} t_{\text{sim}} \implies N_{\text{BE}} = \frac{N_{\text{train}} t_{\text{sim}} + t_{\text{fit}}}{t_{\text{sim}} - t_{\text{surr}}}$$
   where $t_{\text{sim}}$ is the cost of one high-fidelity simulation, $N_{\text{train}}$ is the training sample count, $t_{\text{fit}}$ is surrogate training time, and $t_{\text{surr}}$ is one surrogate prediction time.

> [!tip] Quick fact
> **When NOT to build a surrogate.** If your design study only needs 15 to 20 FEA evaluations total and a 5D surrogate requires $N_{\text{train}} = 40$ LHS runs to train, running the solver directly is faster and exact. Surrogates pay off when $N \gg N_{\text{train}}$ (optimization loops, Monte Carlo uncertainty propagation, or real-time digital twins). *(Forrester Ch. 1)*

![[mlsm-06-pinn-extrapolation.webp|480]]
*(a) 1D steady heat conduction with internal generation: a pure data-driven fit overfits noisy left-half thermocouple data and diverges on the right half, whereas a PINN tracks the exact PDE solution across the entire wall; (b) surrogate break-even analysis from Worked Example 6 showing payback at $N = 41$ evaluations. Drawn from Raissi et al. 2019 and Forrester Ch. 1.*

> [!example] Worked Example 6. Composite PINN loss for 1D conduction and surrogate break-even
> **(a) PINN composite loss:** A plane nuclear fuel plate of thickness $L = 0.10\ \text{m}$ and conductivity $k = 20\ \text{W/(m}\cdot\text{K)}$ generates uniform heat $\dot{q}''' = 4.0 \times 10^5\ \text{W/m}^3$, governed by $k \frac{d^2 T}{dx^2} + \dot{q}''' = 0$ with boundary conditions $T(0) = 100\ {}^\circ\text{C}$ and $T(0.10) = 100\ {}^\circ\text{C}$. One mid-plane thermocouple at $x = 0.050\ \text{m}$ reads $T_{\text{meas}} = 125.0\ {}^\circ\text{C}$. At an intermediate training epoch, a PINN output behaves locally as $\hat{T}(x) = 101 + 920x - 9000x^2$ (${}^\circ\text{C}$, with $x$ in $\text{m}$). Compute: (1) $\mathcal{L}_{\text{data}}$ at $x = 0.050\ \text{m}$, (2) $\mathcal{L}_{\text{BC}}$ across both walls, (3) the dimensionless PDE residual loss $\mathcal{L}_{\text{PDE}} = (R/\dot{q}''')^2$, and (4) the weighted total loss $\mathcal{L}_{\text{total}} = 1\,\mathcal{L}_{\text{data}} + 10\,\mathcal{L}_{\text{BC}} + 100\,\mathcal{L}_{\text{PDE}}$.
> **(b) Surrogate break-even:** A steady-state CFD simulation takes $t_{\text{sim}} = 2.5\ \text{hr}$ per run. Building a Kriging surrogate requires $N_{\text{train}} = 40$ LHS CFD runs plus $t_{\text{fit}} = 0.5\ \text{hr}$ of hyperparameter fitting, after which each prediction takes $t_{\text{surr}} = 0.001\ \text{hr}$ ($3.6\ \text{s}$). Find the break-even number of design evaluations $N_{\text{BE}}$ and the speedup factor for an optimization study requiring $N = 500$ evaluations. *(Raissi et al. 2019 & Forrester Ch. 1 style)*
>
> **Basis.** 1D conduction PDE residual $R = k\hat{T}'' + \dot{q}'''$ normalized by $\dot{q}'''$; break-even equation $N_{\text{BE}} = (N_{\text{train}} t_{\text{sim}} + t_{\text{fit}})/(t_{\text{sim}} - t_{\text{surr}})$.
>
> **Step 1. Evaluate data loss and boundary condition loss (Part a).**
> $$\hat{T}(0.050) = 101 + 920(0.050) - 9000(0.050)^2 = 101 + 46.0 - 22.5 = 124.50\ {}^\circ\text{C}$$
> $$\mathcal{L}_{\text{data}} = (124.50 - 125.0)^2 = (-0.50)^2 = 0.2500\ \text{K}^2$$
> $$\hat{T}(0) = 101.00\ {}^\circ\text{C}, \qquad \hat{T}(0.10) = 101 + 920(0.10) - 9000(0.01) = 103.00\ {}^\circ\text{C}$$
> $$\mathcal{L}_{\text{BC}} = \frac{1}{2}\left[(101.00 - 100.0)^2 + (103.00 - 100.0)^2\right] = \frac{1}{2}(1.00 + 9.00) = 5.0000\ \text{K}^2$$
>
> **Step 2. Evaluate the dimensionless PDE residual loss and total loss.**
> $$\frac{d^2\hat{T}}{dx^2} = -18{,}000\ \text{K/m}^2$$
> $$R = k\frac{d^2\hat{T}}{dx^2} + \dot{q}''' = (20)(-18{,}000) + 4.0 \times 10^5 = -3.60 \times 10^5 + 4.00 \times 10^5 = +4.00 \times 10^4\ \text{W/m}^3$$
> $$R_{\text{dimless}} = \frac{4.00 \times 10^4}{4.00 \times 10^5} = 0.1000, \qquad \mathcal{L}_{\text{PDE}} = (0.1000)^2 = 0.0100$$
> $$\mathcal{L}_{\text{total}} = 1(0.2500) + 10(5.0000) + 100(0.0100) = 0.2500 + 50.0000 + 1.0000 = 51.2500$$
>
> **Step 3. Compute break-even evaluations and 500-evaluation speedup (Part b).**
> $$N_{\text{BE}} = \frac{(40)(2.5\ \text{hr}) + 0.5\ \text{hr}}{2.5\ \text{hr} - 0.001\ \text{hr}} = \frac{100.5}{2.499} = 40.22 \implies \lceil N_{\text{BE}} \rceil = 41 \text{ evaluations}$$
> $$T_{\text{direct}}(500) = 500 \times 2.5\ \text{hr} = 1250.0\ \text{hr}$$
> $$T_{\text{surr}}(500) = (40)(2.5) + 0.5 + 500(0.001) = 100.0 + 0.5 + 0.5 = 101.0\ \text{hr}$$
> $$\text{Speedup} = \frac{1250.0\ \text{hr}}{101.0\ \text{hr}} = 12.38\times$$
>
> > [!success] Answer
> > (a) $\mathcal{L}_{\text{data}} = \mathbf{0.250\ \text{K}^2}$, $\mathcal{L}_{\text{BC}} = \mathbf{5.000\ \text{K}^2}$, $\mathcal{L}_{\text{PDE}} = \mathbf{0.0100}$, $\mathcal{L}_{\text{total}} = \mathbf{51.25}$.
> > (b) Break-even occurs at $\mathbf{41}$ evaluations; at $500$ evaluations, the surrogate cuts compute time from $1250\ \text{hr}$ to $101\ \text{hr}$ ($\mathbf{12.38\times}$ speedup).

---

## 7. Self-checks

> [!question]- 1. A strain-gauge test rig has irreducible random noise $\sigma_\varepsilon = 0.50\ \text{MPa}$. An engineer claims their deep neural network will reach a test-set RMSE of $0.20\ \text{MPa}$ if given enough hidden layers. Why is that claim impossible?
> > [!success]- Answer
> > By the bias-variance decomposition, $\text{EPE} = \text{Bias}^2 + \text{Var} + \sigma_\varepsilon^2 \ge \sigma_\varepsilon^2 = 0.25\ \text{MPa}^2$, so the theoretical lower bound on expected test RMSE is $\sigma_\varepsilon = \mathbf{0.50\ \text{MPa}}$. Adding more layers can drive *training* RMSE toward $0.20\ \text{MPa}$ by memorizing noise, which increases variance and worsens test RMSE.

> [!question]- 2. Why should you never standardize a dataset using the mean and standard deviation of all $n$ rows before splitting into training and test sets?
> > [!success]- Answer
> > Computing $\mu_j$ and $\sigma_j$ across the full dataset causes **data leakage**: statistical information from the held-out test set enters the training pipeline, producing an optimistically biased validation score that overstates real-world deployment accuracy. Always fit scalers on the training split only.

> [!question]- 3. How many unknown coefficients are in a full quadratic Response Surface Model (RSM) for $d = 4$ design variables?
> > [!success]- Answer
> > $p = \dfrac{(d + 1)(d + 2)}{2} = \dfrac{5 \times 6}{2} = \mathbf{15}$ coefficients (1 intercept, 4 linear terms, 4 squared terms, and $\binom{4}{2} = 6$ two-way interactions).

> [!question]- 4. A singular matrix $\mathbf{X}^T\mathbf{X}$ has eigenvalues $\lambda_1 = 10$ and $\lambda_2 = 0$ (infinite condition number). What is the condition number after adding Ridge regularization $\lambda = 1.0$?
> > [!success]- Answer
> > Adding $\lambda \mathbf{I}$ shifts every eigenvalue upward by $\lambda = 1.0$ to $\mu_1 = 11$ and $\mu_2 = 1$. The new condition number is $\kappa = 11 / 1 = \mathbf{11.0}$, so the system is well-conditioned and invertible.

> [!question]- 5. A gearbox fault detector runs on telemetry where faults occur in 2% of windows. A baseline model predicts "healthy" for every window. What are its Accuracy, Recall, and $F_1$ score?
> > [!success]- Answer
> > $\text{Accuracy} = \mathbf{98\%}$, $\text{Recall} = 0 / \text{actual faults} = \mathbf{0\%}$, and $F_1 = \mathbf{0}$ (undefined precision $0/0$ treated as $0$). High accuracy on imbalanced data masks complete failure to detect faults.

> [!question]- 6. In a noiseless Gaussian Process (Kriging) surrogate, what are the predictive standard deviation $s_*(\mathbf{x}_i)$ and the Expected Improvement $\text{EI}(\mathbf{x}_i)$ evaluated right on top of an already simulated training point $\mathbf{x}_i$?
> > [!success]- Answer
> > Both are **exactly zero**: $s_*(\mathbf{x}_i) = 0$ (exact interpolation) and $\text{EI}(\mathbf{x}_i) = 0$. This ensures Bayesian Optimization never wastes a high-fidelity simulation re-evaluating an existing design point.

> [!question]- 7. A POD snapshot matrix yields three singular values $\boldsymbol{\sigma} = [10,\; 3,\; 1]$. What percentage of total energy is captured by Mode 1 alone, and by Modes 1 and 2 together?
> > [!success]- Answer
> > Total energy is $10^2 + 3^2 + 1^2 = 100 + 9 + 1 = 110$. Mode 1 alone captures $100/110 = \mathbf{90.91\%}$; Modes 1 and 2 together capture $(100 + 9)/110 = \mathbf{99.09\%}$.

---

## Board-Exam Solving Guide (Under 3 Minutes)

Although this topic is optional enrichment outside the core Philippine ME board syllabus, its quantitative calculations follow five repeatable patterns that appear in engineering computing exams and graduate design coursework.

### Pattern 1: Regression Error Metrics, CV, and Bias-Variance Decomposition
- **Spot it:** Given measured $y_i$ and predicted $\hat{y}_i$ values, fold MSEs, or model mean/std and noise $\sigma_\varepsilon$.
- **3-Minute Steps:**
  1. Compute residuals $e_i = y_i - \hat{y}_i$, then $\text{SSE} = \sum e_i^2$, $\text{MSE} = \text{SSE}/n$, $\text{RMSE} = \sqrt{\text{MSE}}$, and $\text{MAE} = \frac{1}{n}\sum |e_i|$.
  2. For $R^2$, compute $\bar{y}$, $\text{SST} = \sum (y_i - \bar{y})^2$, and $R^2 = 1 - \text{SSE}/\text{SST}$.
  3. For $k$-fold CV, average the fold MSEs first, then take the square root ($\text{RMSE}_{\text{CV}} = \sqrt{\frac{1}{k}\sum \text{MSE}_j}$).
  4. For bias-variance, add $\text{EPE} = (\mathbb{E}[\hat{f}] - f)^2 + (\text{Std}[\hat{f}])^2 + \sigma_\varepsilon^2$.
- **Traps & conventions:** Never average fold RMSEs directly when exact fold MSEs are given; remember $\text{Bias}$ and $\sigma_\varepsilon$ must be **squared** before adding to variance.
- **Sanity check:** $\text{MAE} \le \text{RMSE}$ always; $\text{EPE} \ge \sigma_\varepsilon^2$ always.

### Pattern 2: Ridge Regularization and Gradient Descent Step Bounds
- **Spot it:** Given design matrix $\mathbf{X}$, response $\mathbf{y}$, penalty $\lambda$, or Hessian eigenvalues $\mu_{\max}, \mu_{\min}$.
- **3-Minute Steps:**
  1. Form $\mathbf{H} = \mathbf{X}^T\mathbf{X} + \lambda \mathbf{I}$ (adding $\lambda$ to diagonal entries only) and $\mathbf{X}^T\mathbf{y}$.
  2. Solve $\mathbf{H}\hat{\boldsymbol{\beta}}_{\text{ridge}} = \mathbf{X}^T\mathbf{y}$ (for $2 \times 2$, invert directly via $\frac{1}{ad-bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$).
  3. Check stability bound $\eta_{\max} = 2/\mu_{\max}(\mathbf{H})$; iterate $\mathbf{w}^{(t+1)} = \mathbf{w}^{(t)} - \eta(\mathbf{H}\mathbf{w}^{(t)} - \mathbf{X}^T\mathbf{y})$.
- **Traps & conventions:** Do not penalize the intercept $\beta_0$; remember $\lambda$ shifts every eigenvalue upward by $+\lambda$ so $\kappa = (\mu_{\max}+\lambda)/(\mu_{\min}+\lambda)$ decreases.
- **Sanity check:** Ridge weight norm $\|\hat{\boldsymbol{\beta}}_{\text{ridge}}\|_2$ must be strictly smaller than $\|\hat{\boldsymbol{\beta}}_{\text{OLS}}\|_2$ for $\lambda > 0$.

### Pattern 3: Imbalanced Classification and MLP Forward/Backprop Pass
- **Spot it:** Given TP/FP/FN/TN counts or a small 2-layer neural network with weights $\mathbf{W}^{(1)}, \mathbf{W}^{(2)}$ and ReLU activation.
- **3-Minute Steps:**
  1. Confusion matrix: $\text{Prec} = \text{TP}/(\text{TP}+\text{FP})$, $\text{Rec} = \text{TP}/(\text{TP}+\text{FN})$, $F_1 = 2(\text{Prec})(\text{Rec})/(\text{Prec}+\text{Rec})$, $\text{FPR} = \text{FP}/(\text{FP}+\text{TN})$.
  2. MLP forward: $\mathbf{z}^{(1)} = \mathbf{W}^{(1)}\mathbf{x} + \mathbf{b}^{(1)}$, apply $\mathbf{a}^{(1)} = \max(0, \mathbf{z}^{(1)})$, then $\hat{y} = \mathbf{W}^{(2)}\mathbf{a}^{(1)} + b^{(2)}$.
  3. MLP backward (squared loss $\frac{1}{2}(\hat{y}-y)^2$): $\delta^{(2)} = \hat{y} - y$, $\partial\mathcal{L}/\partial\mathbf{W}^{(2)} = \delta^{(2)}(\mathbf{a}^{(1)})^T$, and zero out $\delta_j^{(1)}$ wherever $z_j^{(1)} \le 0$.
- **Traps & conventions:** Watch the sign of $\delta^{(2)} = \hat{y} - y$ (not $y - \hat{y}$) when subtracting $\eta \nabla \mathcal{L}$.
- **Sanity check:** $F_1$ always lies strictly between Precision and Recall (closer to the smaller of the two).

### Pattern 4: RSM Parameter Count and 1D Kriging Prediction
- **Spot it:** Given design dimension $d$ for quadratic RSM, or 2-3 training points with kernel $k(x, x') = \sigma_f^2 e^{-(x-x')^2/(2\ell^2)}$.
- **3-Minute Steps:**
  1. RSM count: $p = (d+1)(d+2)/2$.
  2. Kriging: fill symmetric matrix $K_{ij} = k(x_i, x_j)$ (diagonal entries equal $\sigma_f^2$), solve $\mathbf{K}\boldsymbol{\alpha} = \mathbf{y}$.
  3. Evaluate $\mathbf{k}_*$ at query $x_*$, compute mean $\mu_* = \mathbf{k}_*^T\boldsymbol{\alpha}$, solve $\mathbf{K}\mathbf{v} = \mathbf{k}_*$, and compute $s_* = \sqrt{\sigma_f^2 - \mathbf{k}_*^T\mathbf{v}}$.
- **Traps & conventions:** Do not forget the factor of $2$ in the denominator of $-(x - x')^2 / (2\ell^2)$.
- **Sanity check:** At any training point $x_i$, $\mu_*$ must equal $y_i$ and $s_*$ must equal $0$; between points, $0 < s_* \le \sigma_f$.

### Pattern 5: Expected Improvement, POD Energy, and Surrogate Break-Even
- **Spot it:** Given $y_{\min}, \mu_*, s_*$ for Bayesian Optimization, singular values $\sigma_i$ for POD, or simulation times $t_{\text{sim}}, N_{\text{train}}$ for break-even.
- **3-Minute Steps:**
  1. EI (minimization): $Z = (y_{\min} - \mu_*)/s_*$, look up $\Phi(Z)$ and $\phi(Z)$, compute $\text{EI} = (y_{\min} - \mu_*)\Phi(Z) + s_*\phi(Z)$.
  2. POD energy: square every singular value first ($\sigma_i^2$), sum them, and accumulate $\sum_{i=1}^r \sigma_i^2 / \sum \sigma_i^2$ until $\ge 0.99$.
  3. Break-even: $N_{\text{BE}} = \lceil (N_{\text{train}} t_{\text{sim}} + t_{\text{fit}})/(t_{\text{sim}} - t_{\text{surr}}) \rceil$.
- **Traps & conventions:** POD energy uses **squared** singular values $\sigma_i^2$, never raw $\sigma_i$. For minimization EI, the numerator of $Z$ is $y_{\min} - \mu_*$ (flipped to $\mu_* - y_{\max}$ for maximization).
- **Sanity check:** $\text{EI} \ge 0$ always; $N_{\text{BE}}$ is always slightly larger than $N_{\text{train}}$ when $t_{\text{surr}} \ll t_{\text{sim}}$.

---

## Appendix A. Formula sheet

### Supervised learning and regularization

| Relation | Formula | Symbols and units |
|---|---|---|
| Regression error metrics | $\text{MSE} = \frac{1}{n}\sum (y_i - \hat{y}_i)^2$, $\text{RMSE} = \sqrt{\text{MSE}}$, $\text{MAE} = \frac{1}{n}\sum |y_i - \hat{y}_i|$ | $y_i, \hat{y}_i$: target & prediction (response units); $n$: samples |
| Out-of-sample $R^2$ | $R^2 = 1 - \dfrac{\text{SSE}}{\text{SST}}$ | $\text{SST} = \sum (y_i - \bar{y})^2$; dimensionless |
| Bias-variance decomposition | $\mathbb{E}[(Y - \hat{f})^2] = (\mathbb{E}[\hat{f}] - f)^2 + \text{Var}(\hat{f}) + \sigma_\varepsilon^2$ | $\sigma_\varepsilon^2$: irreducible noise variance (units$^2$) |
| $k$-fold cross-validation | $\text{MSE}_{\text{CV}} = \frac{1}{k}\sum_{j=1}^k \text{MSE}_j$, $\text{RMSE}_{\text{CV}} = \sqrt{\text{MSE}_{\text{CV}}}$ | $k$: number of folds (typically 5 or 10) |
| Feature scaling | $z_{ij} = \dfrac{x_{ij} - \mu_j}{\sigma_j}$, $\tilde{x}_{ij} = \dfrac{x_{ij} - x_{j,\min}}{x_{j,\max} - x_{j,\min}}$ | $\mu_j, \sigma_j$: training-set mean & std |
| Ridge ($L_2$) estimator | $\hat{\boldsymbol{\beta}}_{\text{ridge}} = (\mathbf{X}^T\mathbf{X} + \lambda \mathbf{I})^{-1}\mathbf{X}^T\mathbf{y}$ | $\lambda \ge 0$: regularization penalty |
| Lasso ($L_1$) objective | $J_{\text{lasso}}(\boldsymbol{\beta}) = \|\mathbf{y} - \mathbf{X}\boldsymbol{\beta}\|_2^2 + \lambda \sum_{j=1}^p |\beta_j|$ | Promotes exact zero weights (sparsity) |
| Gradient descent & stability | $\mathbf{w}^{(t+1)} = \mathbf{w}^{(t)} - \eta \nabla J(\mathbf{w}^{(t)})$, $\quad 0 < \eta < \dfrac{2}{\lambda_{\max}(\mathbf{H})}$ | $\eta$: learning rate; $\mathbf{H}$: Hessian matrix |

### Classification and neural networks

| Relation | Formula | Symbols and units |
|---|---|---|
| Logistic sigmoid | $\hat{p} = \sigma(z) = \dfrac{1}{1 + e^{-z}}$ | $z = \beta_0 + \mathbf{w}^T\mathbf{x}$; $\hat{p} \in (0, 1)$ |
| Precision, Recall, $F_1$ | $\text{Prec} = \dfrac{\text{TP}}{\text{TP}+\text{FP}}$, $\text{Rec} = \dfrac{\text{TP}}{\text{TP}+\text{FN}}$, $F_1 = \dfrac{2\,\text{Prec}\cdot\text{Rec}}{\text{Prec}+\text{Rec}}$ | $\text{TP}, \text{FP}, \text{FN}$: confusion-matrix counts |
| False Positive Rate | $\text{FPR} = \dfrac{\text{FP}}{\text{FP} + \text{TN}}$ | Horizontal axis of ROC curve |
| MLP layer forward pass | $\mathbf{z}^{(\ell)} = \mathbf{W}^{(\ell)}\mathbf{a}^{(\ell-1)} + \mathbf{b}^{(\ell)}$, $\quad \mathbf{a}^{(\ell)} = \phi(\mathbf{z}^{(\ell)})$ | $\phi$: ReLU ($\max(0,z)$) or $\tanh(z)$ |
| MLP parameter count | $N_{\text{params}} = \sum_{\ell=1}^L (n_{\ell-1} + 1)\,n_\ell$ | $n_\ell$: width of layer $\ell$ |

### Surrogate modeling, Bayesian optimization, POD and PINNs

| Relation | Formula | Symbols and units |
|---|---|---|
| Quadratic RSM parameters | $p = \dfrac{(d + 1)(d + 2)}{2}$ | $d$: number of design variables |
| Squared-exponential kernel | $k(\mathbf{x}, \mathbf{x}') = \sigma_f^2 \exp\!\left(-\dfrac{\|\mathbf{x} - \mathbf{x}'\|_2^2}{2\ell^2}\right)$ | $\sigma_f^2$: signal variance; $\ell$: length scale |
| GP (Kriging) posterior | $\mu_* = \mathbf{k}_*^T\mathbf{K}^{-1}\mathbf{y}$, $\quad s_*^2 = k(\mathbf{x}_*, \mathbf{x}_*) - \mathbf{k}_*^T\mathbf{K}^{-1}\mathbf{k}_*$ | Add $+\sigma_n^2\mathbf{I}$ to $\mathbf{K}$ for noisy data |
| Expected Improvement (min) | $\text{EI}(\mathbf{x}) = (y_{\min} - \mu_*)\Phi(Z) + s_*\phi(Z)$, $\quad Z = \dfrac{y_{\min} - \mu_*}{s_*}$ | $\Phi, \phi$: standard normal CDF & PDF |
| Lower Confidence Bound | $\text{LCB}(\mathbf{x}) = \mu_*(\mathbf{x}) - \kappa s_*(\mathbf{x})$ | $\kappa \in [1, 3]$: exploration weight |
| POD cumulative energy | $E_r = \dfrac{\sum_{i=1}^r \sigma_i^2}{\sum_{i=1}^p \sigma_i^2}$ | $\sigma_i$: singular values of snapshot matrix $\mathbf{X}$ |
| PINN composite loss | $\mathcal{L}_{\text{total}} = w_{\text{data}}\mathcal{L}_{\text{data}} + w_{\text{BC}}\mathcal{L}_{\text{BC}} + w_{\text{PDE}}\mathcal{L}_{\text{PDE}}$ | Nondimensionalize PDE residual before summing |
| Surrogate break-even | $N_{\text{BE}} = \dfrac{N_{\text{train}} t_{\text{sim}} + t_{\text{fit}}}{t_{\text{sim}} - t_{\text{surr}}}$ | $t_{\text{sim}}, t_{\text{fit}}, t_{\text{surr}}$: compute times (hr) |

---

## Appendix B. Common modeling and exam traps

1. **Fitting scalers before splitting data:** Computing $\mu_j$ and $\sigma_j$ on the combined train+test dataset leaks test information into training. Fit scalers on the training fold only.
2. **Judging imbalanced fault detectors by accuracy:** When 98% of bearing samples are healthy, predicting "healthy" always yields 98% accuracy with zero fault detection. Report Recall, Precision, $F_1$, and ROC-AUC.
3. **Penalizing the intercept $\beta_0$ in Ridge or Lasso:** Regularization shrinks slopes only. Penalizing $\beta_0$ biases predictions toward zero whenever $\bar{y} \ne 0$.
4. **Skipping feature scaling before Ridge, Lasso, or Kriging:** Mixing $\text{Pa}$ ($10^5$) with $\text{m}$ ($10^{-3}$) skews $L_1$/$L_2$ penalties and isotropic kernel distances $\|\mathbf{x} - \mathbf{x}'\|_2$.
5. **Replicating deterministic CFD/FEA runs:** Physical DOE uses replicates to estimate random noise; deterministic computer experiments have zero replicate noise, so duplicates waste compute and make $\mathbf{K}$ singular.
6. **Assuming validation $R^2$ must lie in $[0, 1]$:** Out-of-sample $R^2 = 1 - \text{SSE}/\text{SST}$ becomes negative whenever a poorly generalized surrogate performs worse than the constant mean $\bar{y}$.
7. **Using raw singular values $\sigma_i$ instead of $\sigma_i^2$ for POD energy:** Variance and kinetic/thermal energy scale with $\sigma_i^2$. Using $\sigma_i$ severely underestimates how much energy the leading modes capture.
8. **Ignoring the factor of $2$ in the squared-exponential kernel:** Writing $\exp(-\|\Delta\mathbf{x}\|^2/\ell^2)$ instead of $\exp(-\|\Delta\mathbf{x}\|^2/(2\ell^2))$ rescales the effective length scale by $\sqrt{2}$.
9. **Using ReLU activations inside a second-order PINN:** ReLU has zero second derivative everywhere ($z \ne 0$), so $\partial^2 \hat{u}/\partial x^2 = 0$ identically and heat-conduction or beam-bending PDE residuals cannot be computed. Use smooth $\tanh$ or $\sin$ activations.
10. **Adding unscaled physical PDE residuals to data loss:** Combining $\mathcal{L}_{\text{data}}$ in $\text{K}^2$ with $\mathcal{L}_{\text{PDE}}$ in $(\text{W/m}^3)^2$ causes gradients differing by $10^{10}$ and stalls training. Always nondimensionalize the governing equation first.
11. **Trusting black-box surrogate extrapolation:** Outside the training bounding box, polynomial RSM diverges and zero-mean Kriging reverts to its prior mean. Monitor $s_*(\mathbf{x})$ or enforce physics residuals.
12. **Forgetting to check surrogate break-even:** Building a 50-run LHS Kriging model to run only 25 design checks costs more than running the high-fidelity solver directly.

---

## Appendix C. Source index

### Reference mapping

| Reference | Chapters / Scope | Sections in this pack |
|---|---|---|
| Forrester, Sobester, & Keane, *Engineering Design via Surrogate Modelling* (Wiley, 2008) | Ch. 1 (Sampling plans, LHS), Ch. 2 (RSM, RBF, Kriging), Ch. 3 (Expected Improvement, EGO) | Sections 1.1, 4.1 to 4.3, 5.1, 6.2; Worked Examples 4 to 6 |
| Brunton & Kutz, *Data-Driven Science and Engineering* (2nd ed., Cambridge, 2022) | Ch. 1 (SVD/POD), Ch. 4 (Regression, CV, regularization), Ch. 5 (Classification), Ch. 6 (Neural networks), Ch. 11 (Reduced-order models) | Sections 1.1, 1.3, 2.2, 3.1, 3.3, 5.2, 6.1; Worked Example 5 |
| Hastie, Tibshirani, & Friedman, *The Elements of Statistical Learning* (2nd ed., Springer, 2009) | Ch. 2 (Loss functions), Ch. 3 (Ridge, Lasso), Ch. 4 (Logistic regression), Ch. 7 (Bias-variance, CV), Ch. 10 & 15 (Boosting, Random Forests) | Sections 1.2, 1.3, 2.1, 2.2, 3.1, 3.2; Worked Examples 1 & 2 |
| Rasmussen & Williams, *Gaussian Processes for Machine Learning* (MIT Press, 2006) | Ch. 2 (GP regression posterior mean and variance), Ch. 4 (Squared-exponential & Matern kernels), Ch. 8 (Scaling) | Section 4.3; Worked Example 4 |
| Goodfellow, Bengio, & Courville, *Deep Learning* (MIT Press, 2016) | Ch. 6 (MLPs, activations, backpropagation), Ch. 8 (Gradient descent, SGD, Adam) | Sections 2.1, 2.3, 3.3; Worked Examples 2 & 3 |
| Raissi, Perdikaris, & Karniadakis, *J. Comput. Phys.* 378, pp. 686-707 (2019) | Physics-informed neural networks, composite PDE/BC/data loss, collocation points | Sections 3.3, 6.1; Worked Example 6 |

### Figure manifest (`Images/`)

| Figure file | Embedded in | Content & generation basis |
|---|---|---|
| `mlsm-01-bias-variance-cv.webp` | Section 1.3 | Two-panel plot: (a) bias-variance decomposition vs. polynomial degree; (b) 5-fold cross-validation + locked test set schematic (Hastie Ch. 7). |
| `mlsm-02-regularization-gd.webp` | Section 2.3 | Two-panel plot: (a) Ridge ($L_2$) vs. Lasso ($L_1$) constraint geometry intersecting MSE contours; (b) gradient descent on unscaled vs. standardized quadratic bowl (Hastie Ch. 3; Goodfellow Ch. 8). |
| `mlsm-03-classification-mlp.webp` | Section 3.3 | Two-panel plot: (a) bearing fault ROC curves with Worked Example 3 operating point; (b) 2-3-1 feedforward MLP forward/backprop diagram (Hastie Ch. 4; Goodfellow Ch. 6). |
| `mlsm-04-lhs-kriging.webp` | Section 4.3 | Two-panel plot: (a) $3 \times 3$ full factorial grid vs. 9-point Latin Hypercube marginal projections; (b) 1D Kriging surrogate with $\pm 2 s_*$ uncertainty envelope (Forrester Ch. 1-2). |
| `mlsm-05-bo-pod.webp` | Section 5.2 | Two-panel plot: (a) Expected Improvement acquisition curve selecting next infill point $x_{\text{next}} = 1.18$; (b) POD singular value decay and cumulative energy reaching 99.60% at $r = 3$ (Forrester Ch. 3; Brunton & Kutz Ch. 1). |
| `mlsm-06-pinn-extrapolation.webp` | Section 6.2 | Two-panel plot: (a) data-only polynomial divergence vs. PINN adherence to 1D conduction PDE; (b) surrogate break-even cost curve at $N = 41$ evaluations (Raissi et al. 2019; Forrester Ch. 1). |

# Passing between one instant and a trajectory

Here are details to make the argument independent of the decay and geometry theorems in [#2344](https://github.com/OpenRSI-Foundation/physics-commons/issues/2344). We use the same smoothing method as [its compactness proof](https://github.com/DelicateNorman/pc-90220/blob/ba1dd659e2208cd4ea92ee02f6982640ce43738f/compactness.md). All spatial norms use normalized area. For a pair of velocity and temperature use the sum of squared component norms as squared norm.

**Analyticity.** Write $\mathcal Y=(u,\theta)$ and start at $t_0$ with spatial $H^2$ norm at most $B_0$. Use the norm
$$
 Z_m(t)=\sum_{l\in\mathbb Z^2} e^{(t-t_0)\min(|l|,m)}|\widehat{\mathcal Y}(l,t)|
$$
for $0\le t-t_0\le1$. The initial bound is $C B_0$ by Cauchy–Schwarz. Projecting off pressure costs bounded Fourier multipliers; advection is a divergence of products. The exponential weight is submultiplicative in frequency. For $0<s\le1$ the heat multiplier including the weight increment obeys
$$
 (1+|l|)e^{s|l|-\min(\nu,\kappa)s|l|^2}\le C s^{-1/2}
$$
by scaling, with a constant bound without $1+|l|$. Duhamel's formula and convolution therefore give
$$
 Z_m(t)\le C(1+B_0)+C\int_{t_0}^t
 (t-\tau)^{-1/2}(Z_m+Z_m^2)(\tau)\,d\tau .
$$
Choose a positive length $a\le1$ small enough that $2C\sqrt a(M+M^2)<M/2$ with $M=2C(1+B_0)$. Continuity prevents first crossing of $M$ on that interval. At its end take $m\to\infty$. Starting slightly earlier than any interior time gives spatial analyticity, uniformly on compact time intervals. All fixed time derivatives are analytic there too, by the projected equations and differentiation on smaller strips. Thus patch identities at a single time suffice.

**Two-sided uniqueness.** For $\xi=\theta_1-\theta_2$, $\Theta=(\theta_1+\theta_2)/2$, the differences satisfy
$$
 \begin{aligned}
 w_t+U\cdot\nabla w+w\cdot\nabla U+\nabla\pi&=\nu\Delta w-\mu w+\beta\xi e_z,\\
 \xi_t+U\cdot\nabla\xi+w\cdot\nabla\Theta&=\kappa\Delta\xi+\gamma w\cdot e_z .
 \end{aligned} \tag{3}
$$
Write the projected form for $y=(w,\xi)$ as $y_t+\mathcal A y=F$ with $\mathcal A=\operatorname{diag}(-\nu\Delta,-\kappa\Delta)$. Then $\|F\|_2\le C(\|y\|_2+\|\mathcal A^{1/2}y\|_2)$ on compact intervals. Forward uniqueness at zero follows by the energy test. While $y\ne0$, put $Q=\langle\mathcal A y,y\rangle/\|y\|_2^2$. Direct differentiation gives
$$
 Q'=\frac{-2\|(\mathcal A-Q)y\|_2^2+
 2\langle(\mathcal A-Q)y,F\rangle}{\|y\|_2^2}\le C'(1+Q).
$$
From any nonzero starting time up to a putative first zero, $Q$ stays bounded, so $(\log\|y\|_2^2)'=-2Q+2\langle y,F\rangle/\|y\|_2^2$ stays bounded below. This excludes a first zero and completes Theorem 1.

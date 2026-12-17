# Scope and tests at the boundary

**Nonempty spectral class.** At $\beta\gamma=\kappa m^2(\nu m^2+\mu)$ and positive integer $m$, the steady
$$
 \theta=\gamma a\sin(mx),\qquad u=\kappa m^2 a\sin(mx)e_z
$$
has zero advection and constant pressure. For $a\ne0$ it gives an admissible pair $(\theta,0)$ for the observation hypotheses on complete trajectories. The earlier [#2344 grid example](https://github.com/DelicateNorman/pc-90220/blob/ba1dd659e2208cd4ea92ee02f6982640ce43738f/grid.md) used the same family. Here $A,H$ depend on $x$ alone, the scalar data are independent of $z$, and the [eight-column test of #2248](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/local.md) is singular: $H$ is proportional to $\sin(mx)$, $D=-\partial_x$ on functions of $x$, and several columns are dependent. For instance $C_6=(\kappa-\nu)\Delta H+2\operatorname{curl}(D u)$ is a constant multiple of $H$ for this velocity.

**Horizontal dependence matters.** A zero temperature and $u=(a e^{-(\nu+\mu)t}\sin z,0)$ give identical temperatures for different $a$ on any bounded interval. These solutions are not all bounded into the infinite past. Even nonzero vertical-only initial temperature $\theta=e^{-\kappa t}\sin z$ works with these velocities: use $p=-\beta e^{-\kappa t}\cos z$. Thus a single-instant result without the horizontal assumption cannot hold in this local class.

**The two lowest observations can agree for different instantaneous velocities.** As smooth initial data set $S=z+\sin x$, $f(s)=\sin s$, $w=f(S)b$ and $u_1=w/2$, $u_2=-w/2$. These are periodic, solenoidal, mean zero ($w=J\nabla(-\cos S)$). At the initial instant $U=0$, $S_t=\kappa H$ for both, so the two lowest data agree and both are Fourier polynomials with the required radii. But $w_t=\nu\Delta w-\mu w$ there, since the initial nonlinear terms cancel and this right side is solenoidal. Subtracting the time-differentiated scalar equations gives
$$
 \frac{\theta_{1,tt}-\theta_{2,tt}}\gamma
 =-\nu D(f'A+fH)+\kappa f DH.
$$
At $x=\pi/4,\ z=-\sin x$ we have $S=0$, $D A=1$ and the difference divided by $\gamma$ is $-\nu$. These data have local forward solutions: in $C([0,T];H^m)$, $m>2$ integral, apply the projected heat formula; multiplication is bounded on $H^m$ and one heat-smoothed derivative costs $C t^{-1/2}$, giving a contraction on a ball for small $T$. One can take $m$ arbitrarily high for these data, in particular high enough for the two derivatives at zero. This is a test at an initial instant, not a construction of distinct ancient solutions.

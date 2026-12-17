# One temperature snapshot with two time derivatives

We give a partial solution to [PC-90220](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90220). For the same strictly positive constants $\nu,\mu,\kappa,\beta,\gamma$ consider smooth real solutions on the square torus of periods $2\pi$ with mean-zero velocity and temperature, periodic pressure, and
$$
 \begin{aligned}
 u_t+u\cdot\nabla u+\nabla p&=\nu\Delta u-\mu u+\beta\theta e_z,\qquad
 \operatorname{div}u=0,\\
 \theta_t+u\cdot\nabla\theta&=\kappa\Delta\theta+\gamma u\cdot e_z .
 \end{aligned}
$$
Coordinates are $(x,z)$, $e_z=(0,1)$. The Fourier radius of a trigonometric polynomial is the maximum Euclidean length of a frequency with a nonzero coefficient (zero for the zero polynomial).

**Theorem 1.** Suppose at one time in the interior of their common interval the two solutions have identical
$$
 \theta,\qquad \theta_t,\qquad \theta_{tt}
$$
on a nonempty open spatial patch. Suppose that globally at that time

1. the first temperature is a trigonometric polynomial of radius $R$ with $\partial_x\theta\not\equiv0$;
2. its time derivative is a trigonometric polynomial of radius strictly below $3R$.

Then the velocities and temperatures coincide throughout the common time interval. **Neither the velocities nor $\theta_{tt}$ need have finite Fourier support.** No positive time interval of polynomiality, local determinant condition or bound on the variation of a label distribution is required.

In particular this answers PC-90220 affirmatively under these two conditions at a single time. For example, a common temperature history with a fixed finite Fourier band on some open time interval and with horizontal dependence there suffices: choose a time with horizontal dependence in a smaller open interval where that dependence persists, at which the largest frequency length occurring anywhere in the smaller interval is attained. Frequencies absent throughout have zero derivative. If the common temperature depends only on $z$ for all time in the original problem, buoyancy is a periodic pressure gradient; the velocity energy decays at least exponentially, so boundedness in the past forces zero velocity, then zero temperature by the mean-zero heat equation.

We also give **Theorem 2** for complete bounded flows. At a positive upper density of past integer times, approximate spectral conditions on the first temperature and equality of just three nearby images, each on a finite spatial grid in a patch, suffice. The resolutions and tolerance are not effective. We do not prove that every bounded trajectory meets our hypotheses.

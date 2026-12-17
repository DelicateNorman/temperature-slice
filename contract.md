# Contraction from a short burst of observations

The limiting normalized pair is analytic in space at interior times. For clarity, the same exponential estimate as for the base fields applies to (3): both first-order products are sums of divergences since the transported terms have solenoidal advectors. On a small time interval of length at most the base analytic radius, the product bound in the integral inequality for $Z_m$ becomes $C(1+M)Z_m$ for the normalized solution, with $M$ now a uniform weighted coefficient bound. Shorten the interval so the integrated coefficient is less than $1/2$; the supremum is then bounded by twice the initial unweighted Fourier sum times the heat bound. The latter sum is finite by interior smoothing. Time derivative analyticity follows as before.

## Arbitrary contraction factor

For **any** prescribed $L>0$, choose $\epsilon$ sufficiently small and $n_0$ sufficiently large. We claim that one interval satisfying the two data conditions of Theorem 2 has
$$
 d(j+1)\le e^{-L}d(j).
$$
Otherwise take counterexamples with tolerances $1/i$, resolutions $n_i\ge i$ and shift the unit intervals to $[0,1]$. Divide the difference by $d(0)>0$, leaving the base fields unchanged. Pass to smooth limiting coefficients and normalized differences near $[1/2,1]$. The final normalized norm is at least $e^{-L}$.

At $t=1/2$, the first temperature and derivative equal a pair from $\mathcal C$ on the patch: take a convergent subsequence of the minimizing pairs. The forward differences converge to the derivative with uniform error $O(1/n_i)$ by bounded second derivatives, and the grids become dense. These identities extend globally by spatial analyticity. Likewise for the **normalized** temperature difference the values, first differences and forward second differences at the sampled points are zero. The second difference is
$$
 n_i^2\big(\xi(t+2/n_i)-2\xi(t+1/n_i)+\xi(t)\big)
$$
in normalized variables. Its uniform discrepancy from the second derivative tends to zero by the uniform interior third derivative bound. Therefore the limiting normalized scalar and both its time derivatives vanish globally **at that time**, by the same patch argument.

Since the initial norms used as divisors are bounded above, the two base temperature jets through order two are also equal at that time. The limiting midpoint velocity therefore transports the common label, and the limiting normalized velocity satisfies precisely the two tangencies and momentum difference used in (1), by (3) and its scalar time derivative. Its spatial mean is zero. The instantaneous proof forces that velocity to vanish, whether or not the two limiting base velocities themselves are distinct. By the growth bound the normalized norm at the end is zero, contradicting the lower bound. This step explains why matching finitely many images does not require analyticity in time.

## Accumulation

Choose $L$ so large that $(L+K)\rho/2>K$. On a sequence of integer lengths $m\to\infty$, at least a fraction $\rho/2$ of the last $m$ unit intervals have the two properties. Multiply the contraction factors there and the growth bounds elsewhere to get
$$
 d(0)\le 2B_0\exp\{[K-(L+K)\rho/2]m\}.
$$
This tends to zero. Two-sided uniqueness proves Theorem 2.

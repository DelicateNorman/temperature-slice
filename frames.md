# Three images on occasional past intervals

Fix the parameters, an open rectangular patch in a coordinate chart, and a common uniform bound $B_0$ on the spatial $H^2$ norms of two complete solutions. Fix a nonempty compact set $\mathcal C$ of pairs of real trigonometric polynomials $(p_0,p_1)$ of bounded degree, every pair satisfying
$$
 \partial_x p_0\not\equiv0,\qquad \operatorname{rad}(p_1)<3\operatorname{rad}(p_0).
$$
For instance take coefficient balls with radii in frequency at most $M$ and $2M$, respectively, imposing a positive lower bound on horizontal dependence of $p_0$ and on its norm in frequencies $|k|\ge M$ (choose integer $M\ge1$). No restriction is imposed on a second time derivative. Fix any $0<\rho\le1$.

For each integer $j<0$ take three measurements on an $n\times n$ array of cell centers in the patch at
$$
 t_j=j+1/2,\quad t_j+1/n,\quad t_j+2/n\qquad(n\ge5).
$$
Compute the following distance using just the **first** solution, where the norm is maximum absolute value on the array:
$$
 d_{j,n}=\min_{\mathcal C}\left(
 \|\theta_1(t_j)-p_0\|_{\rm grid}
 +\|n(\theta_1(t_j+1/n)-\theta_1(t_j))-p_1\|_{\rm grid}
 \right).
$$

**Theorem 2.** There exist $\epsilon>0$ and $n_0$ depending only on the fixed data such that the following holds for each $n\ge n_0$. Suppose a set $J$ of negative integers has
$$
 \limsup_{m\to\infty} \frac{\#(J\cap[-m,-1])}{m}\ge\rho.
$$
If, just for $j\in J$, we have $d_{j,n}\le\epsilon$ and the two solutions have identical readings at all three sampled images, they coincide for all time. In particular $\rho$ can be arbitrarily small if the tolerance and resolution are chosen accordingly. Only the first solution is tested for approximate agreement with a polynomial pair, and only on the patch. The readings shared by the two solutions must agree exactly. The theorem gives no explicit values of the thresholds.

## Uniform estimates for the proof

For $d(t)=\|y(t)\|_2$ in (3), $d(t)\le e^{K(t-s)}d(s)$ for $t\ge s$, with a fixed $K>0$. Indeed the base fields have uniformly bounded derivatives by the exponential estimate and the equations, so use the energy test on (3). The base fields on any unit interval are compact up to subsequences in smooth norms by Arzelà–Ascoli and diagonal extraction.

If differences in (3) are divided by constants so that their initial norm on $[0,1]$ is one, they too have smoothly convergent subsequences on closed subintervals of $(0,1]$. Here are details, since the normalized differences need not have bounded initial $H^2$ norms. Their $L^2$ norms are bounded by $e^K$. For the sum $E_m$ of squared spatial derivative norms through order $m$, we have
$$
 E_m'+c_m E_{m+1}\le C_m E_m,\qquad c_m>0 .
$$
Indeed differentiate (3), integrate against the corresponding derivatives, use solenoidality to eliminate top advection and pressure, and bound the undifferentiated coefficients and all required coefficient derivatives uniformly. The missing zeroth-order term of the dissipation is paid on the right. On nested time intervals a uniform $E_m$ bound controls the time integral of $E_{m+1}$, hence its value at some time before the next interval; the next inequality propagates it. Induct for every $m$. Time derivatives are bounded by the projected equations and spatial embedding. Thus smooth compactness holds up to the right endpoint.

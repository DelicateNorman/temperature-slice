# The frequency obstruction

Choose a frequency $k$ of $P$ with $|k|=R$. Order lattice frequencies by their dot product with a vector $\omega$ sufficiently close to $k$, with rationally independent coordinates. Then $k$ is the unique top frequency of $P$, of weight $d=\omega\cdot k>0$, and the weight $d_q$ of $q$ is strictly less than $3d$. This uses the strict radius assumption and Cauchy–Schwarz at $\omega=k$ before the perturbation.

Use the top exponent of a Laurent polynomial, and numerator minus denominator top exponents for a nonzero rational function. Product exponents add, so the definition is independent of representation. Write $\deg$ for their weights, assigning $-\infty$ to zero and the maximum component weight to vectors. A partial derivative does not raise weight. Its coefficient at the old leading exponent $j$ is the old leading coefficient times the corresponding component of $ij$, by the quotient rule. In particular $D$ raises weight by exactly $d$ if $j$ is not parallel to $k$: the coefficient multiplier is $-P_k Jk\cdot j$.

Here $A^2$ has weight $4d$ and every member of $\mathcal V$ has weight at most $3d$. We have
$$
 \deg n=-d,\qquad \deg v,\deg r\le d_q-d,\qquad
 \deg Y_0\le d_q .
$$
In $C_5$ all terms except $2a_* L$ have weight strictly less than $4d$. If $C_5\notin\mathcal V$, the top exponent of $2a_*L$ must therefore be $4k$.

## Nonparallel support

Suppose the support of $P$ is not contained in the line of $k$. Let $l$ be the highest nonparallel frequency. Its weight $e$ is positive by reality and the irrational ordering, and $e<d$. We claim that $DA$ has leading exponent $2k+l$, of weight $2d+e$.

Indeed the cubic part uses three frequencies of $P$. Three parallel ones give zero, and the largest possible sum involving a nonparallel one is $2k+l$. Terms of lower order, including the tilt $z$, have weight at most $2d$. At the proposed exponent the coefficient is
$$
 2(Jk\cdot l)(k\cdot l-|k|^2)P_k^2 P_l ,
$$
by differentiating the $2k$ and $k+l$ terms of the quadratic part of $A$. It is nonzero by the choice of $k,l$.

Thus the required leading exponent of $a_*$ would be $2k-l$, not parallel to $k$. This gives $\deg(Da_*)=3d-e>2d$, whereas $\deg r\le d_q-d<2d$. This contradicts $Da_*=r$.

## Parallel support

Now $P$ depends only on $\phi=p\cdot(x,z)$ for a primitive integer vector $p$ parallel to $k$. In particular $p_x\ne0$. On functions of $\phi$, $D=-\partial_x$, so $L$ has top exponent $2k$. The putative top exponent of $a_*$ is $2k$.

To justify retaining that frequency under $D$, complete $p$ to an integral basis and denote the two Laurent variables in this basis by $V,W$. In fact $a_*$ is a finite Laurent polynomial in $W$ with rational functions of $V$ as coefficients: solve the expression for $C_5$ for $2a_*L$. All denominators there come from $A$ and $L$, functions of $V$ only, since $C_5$ is a Laurent polynomial. The $W^0$ coefficient of $a_*$ therefore has top exponent $2k$ (use a common denominator). Differentiation by $D$ preserves each $W$ degree, and on that coefficient acts as $-\partial_x$. Thus the $W^0$ coefficient of $Da_*$ still has top exponent $2k$, again contradicting $\deg r<2d$.

## Conclusion

In either case $C_5\in\mathcal V$, so $\deg(a_*L)<4d$ and $\deg a_*<2d$ by the estimates on $L$. Hence $\deg Y_*<4d$ by $Y_*=Y_0+a_* B$ and $\deg B\le2d$. In particular $\deg C_6<4d$. Apply the level-arc test to (2) on **every** label in the box. Comparing weight $4d$ forces $f'''=0$ throughout that interval, impossible for nonzero $w$ by the polynomial exclusion. This proves the instantaneous velocity claim.

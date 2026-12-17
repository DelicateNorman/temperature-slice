# A level arc tests rational identities

Use $X=e^{ix}$ and $Z=e^{iz}$. Call a function rational if it belongs to $\mathbb C(X,Z)$; only work where denominators are nonzero. Spatial derivatives preserve this field. In any box where $S_x\ne0$, restriction to **one open arc of one level** detects rational identities: a rational function vanishing there is zero in the field.

Indeed $z$ varies on the arc, and an assumed nonzero Laurent polynomial relation between $X,Z$ makes $X$ algebraic over $\mathbb C(Z)$ as an analytic germ on that arc. Hence $P(X,Z)=s-z$ is algebraic there as well. After clearing denominators this would give a nonzero polynomial relation between $e^{iz}$ and $z$, identically by analyticity. At any fixed $z$ replace it by $z+2\pi n$ for all integers $n$: the polynomial in its second argument has infinitely many zeros. Each coefficient vanishes for infinitely many values of the first argument, impossible. Consequently the rational kernel of $D$ consists only of constants: apply this test after subtracting the value on an arc.

## Eliminating the unknown velocity on an arc

Define $n=g/A$, $N=n\cdot\nabla$, $v=q n$, $r=-\operatorname{div}v$. Write locally
$$
 U=v+a b,\qquad Da=r,\qquad
 Y=D U=Y_0+a B,\quad Y_0=Dv+r b,\quad B=Db .
$$
All the displayed coefficients except $U,Y,a$ are rational. The commutator satisfies $[D,N]=(\operatorname{div}n)D$. Indeed it kills $S$ and $\det(b,n)=-1$; differentiating that determinant along $n$ gives the coefficient, or use flow coordinates with $D=\partial_y$, $N=\partial_s+c\partial_y$ and constant area density. Thus $D(Na)=Nr+(\operatorname{div}n)r$ is rational too.

Write $L=b\cdot B=DA/2$ and $M=\operatorname{curl}B=DH$ (differentiate using incompressibility). Then
$$
 b\cdot Y=b\cdot Y_0+aL,\qquad
 \operatorname{curl}Y=\operatorname{curl}Y_0+aM+(Na)L+(r/A)\det(b,B).
$$
Here $\nabla a=(Na)g+(r/A)b$ and $\det(g,B)=L$. Neither $L$ nor $D(M/L)$ is identically zero. Otherwise $A$ or $H-c A$ for some constant $c$ would be constant by the kernel test. At a longest frequency $k$ of $P$, $A$ has nonzero coefficient $-|k|^2P_k^2$ at $2k$ (expose by $k$), whereas $H=\Delta P$ has radius $R$ and is nonconstant.

Shrink the flow box to avoid these zeros and to have $S_x f\ne0$; this is possible by analyticity, nontriviality of $w$ and the preceding tests. On a fixed level put $c=f'/f$, a constant on that arc. On expanding (1) and dividing by $2fL$ we obtain
$$
 Na+(c+M/L)a=G
$$
where $G$ is rational **with the label values of the derivatives of $f,h$ frozen as constants**. Applying $D$ gives
$$
 a=\frac{DG-Nr-(\operatorname{div}n)r-(c+M/L)r}{D(M/L)}
$$
on this arc. Call the rational expression on the right $a_*$. It follows that $Da_*=r$ on the arc and hence as a rational identity. We have constructed one rational particular solution $U_*=v+a_* b$ to the two constraints $\operatorname{div}U_*=0$, $U_*\cdot g=q$. We only need it locally and as a field element, with no claim of regularity on the full torus. In the box $U-U_*=\lambda(S)b$ for a smooth scalar $\lambda$.

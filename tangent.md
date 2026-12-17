# What the common temperature derivatives imply

By spatial analyticity the three equalities hold everywhere at the indicated time (regularity details below). In this section work just at that time. Set
$$
 U=(u_1+u_2)/2,\quad w=u_1-u_2,\quad
 S=z-\theta/\gamma=z+P,\quad S_t=-\theta_t/\gamma .
$$
Use a lift of $S$ on the plane. Write $g=\nabla S$, $H=\Delta S$, $A=g\cdot g$, $b=Jg$ with $J(v_1,v_2)=(-v_2,v_1)$, and $D=b\cdot\nabla$. Here $P$ is a Fourier polynomial. Subtract the scalar equations and then their time derivatives. With $w_t$ the velocity derivative difference, one obtains
$$
 U\cdot g=q:=\kappa H-S_t,\qquad
 w\cdot g=0,\quad w_t\cdot g+w\cdot\nabla S_t=0 .
$$
The momentum equation gives
$$
 w_t+U\cdot\nabla w+w\cdot\nabla U+\nabla\pi=\nu\Delta w-\mu w .
$$
These four identities, spatial analyticity of $w$, solenoidality of $U,w,w_t$ and the zero mean of $w$ will suffice to show $w=0$. The rationality assumption used below is just that $P,q$ are trigonometric polynomials with the stated radius bounds and $P_x\not\equiv0$. In particular these arguments will also apply to a normalized difference obtained by compactness.

In a small regular flow box, the first tangency and incompressibility give $w=f(S)b$ for a smooth scalar $f$ on an interval of labels. The second tangency gives
$$
 w_t=J\nabla(f(S) S_t)+k(S)b .
$$
Indeed the first term has scalar product $-f D S_t$ with $g$ and is solenoidal; the remainder is treated as for $w$. This does not differentiate an assumption of tangency on an interval of time.

Use $h=k+\mu f$, $Y=D U$ and $\operatorname{curl}v=\partial_xv_z-\partial_zv_x$. The equation after taking curl is
$$
 0=h'A+h H+\kappa\Delta(f H)-\nu\Delta(f'A+fH)+2\operatorname{curl}(fY). \tag{1}
$$
In fact, $U\cdot\nabla w=J\nabla(f\,U\cdot g)+f D U$ by $\operatorname{div}U=0$; also $\Delta w=J\nabla(f'A+fH)$. A prime denotes a label derivative. This uses the local idea in [the proposal's rank test](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/bf9b13e7c3d4b51d65d72c731b648d5ca322fdc7/charney/local.md), but the rank test itself is not assumed.

Suppose from now on that $w\not\equiv0$. On **no** open label interval of such a box can $f$ be polynomial or a constant times a real exponential. Otherwise analytic continuation in space gives $w=f(S)b$ with that formula on the entire plane. Translation by a vertical period forces the formula to be periodic (compare on an open label interval). It must be constant, hence zero because $b$ has nonzero mean. In particular we may shrink a box to keep $f\ne0$, and there will be two labels there with linearly independent pairs $(f',f)$.

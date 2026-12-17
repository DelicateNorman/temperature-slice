# From two labels to a finite-dimensional span

Write $Y_*=DU_*$. Define
$$
 \begin{aligned}
 C_4&=(\kappa-2\nu)AH-2\nu g\cdot\nabla A,\\
 C_5&=(\kappa-\nu)(H^2+2g\cdot\nabla H)-\nu\Delta A+2b\cdot Y_*,\\
 C_6&=(\kappa-\nu)\Delta H+2\operatorname{curl}Y_* .
 \end{aligned}
$$
Since $Y=Y_*+\lambda B$, expanding (1) now gives
$$
 h'A+hH-\nu f'''A^2+f''C_4+f'C_5+f C_6
 +2(f\lambda)'L+2f\lambda M=0 . \tag{2}
$$
To see the terms of highest order, $\Delta(f'A)$ contributes $f'''A^2+f''(HA+2g\cdot\nabla A)+f'\Delta A$. Also $\Delta(fH)$ contributes $f''AH+f'(H^2+2g\cdot\nabla H)+f\Delta H$. The curl product contributes $2f'b\cdot Y+2f\operatorname{curl}Y$. These are identities with ordinary real spatial derivatives; the dot product has no conjugation upon complexification.

Let $\mathcal V=\operatorname{span}_{\mathbb C}\{A,H,C_4,L,M\}$. On each of the two labels selected above, (2) is a rational identity after freezing the scalar coefficients. Invert the two-by-two matrix with rows $(f',f)$. We obtain
$$
 C_5,C_6\in\mathcal V+\mathbb C A^2 .
$$
In particular $2b\cdot Y_*$ is a Laurent polynomial. The point is now to rule out an $A^2$ component. The velocity $U_*$ was constructed using just one arc; the **same** rational function is used on both labels.

## Why freezing the data twice is legitimate

There are two different operations here.

1. On the first arc the measured polynomial $q$ gives the rational normal field $v$. The actual tangential coefficient $a$ need not be rational, even locally as a function of the two independent phase variables. The equation with $Na$ holds on the arc. We take only a **tangential** derivative of that equation; the unknown transverse derivative is eliminated by the commutator. This produces a rational expression equal to $a$ along the arc. Equality on the arc licenses one more tangential differentiation, giving $Da_*=r$ there. Because both sides of this last identity are rational it holds in the field. We never infer $Na_*=Na$ on the arc.
2. Once $U_*$ is fixed, the unknown difference from the true field has been replaced by a new scalar $\lambda$. Its normal derivative enters (2) through the ordinary label derivative of $f\lambda$. All the coefficients multiplying the label functions in (2) are now rational on a common two-dimensional box. At two labels we obtain two identities in **the same rational field**. Even if $\lambda$ and its derivative are large at either label, their contributions already lie in $\mathcal V$.

Eliminating the original normal derivative without controlling this distinction would leave an unknown function in the coefficient of $f'$ and invalidate a comparison of Laurent exponents.

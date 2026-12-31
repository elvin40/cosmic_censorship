# 115.0 The balance of pulse and correction scales

**PROVED under stated inputs.** Consider [114](ROUND12_JET.md) with $k(p)=0$. Set $r=\rho\lambda$, $0<\lambda\ll1$, and use the same fixed $q$ of [110.2](ROUND11_NONLOCAL.md). The prescribed change in scaled coordinates is $v=(0,a\rho q(X/\lambda))$, $0\le a\le A$, where $A>0$ is fixed. Put
\[
            T=\rho\lambda^{3/2},\qquad E=H^2\times H^1
\]
on the unit-scale chart, using supported fields as in 114. Thus the second form of the pulse has $L^2$ size proportional to $aT$. The correction is supported on $B_3$ in these coordinates. Take $\rho,\lambda$ small.

* **Necessary.** Even without (114.2), at $a=A$ any smooth correction $w$ giving exact vacuum data, with $\|w\|_E\le C_0 T$ for fixed $C_0$, requires $T\le C\rho^3$.
* **Sufficient.** With (114.2), if $T\le c\rho^3$ for sufficiently small $c>0$, there is a smooth family of exact vacuum corrections, zero at zero amplitude, with
\[
   \|w\|_E\le C_A(\rho T+T^2/\rho^3),\qquad
   \|\partial w\|_E\le C_A(\rho^2\lambda^{1/2}+\rho T+T^2/\rho^3).
                                                                    \tag{115.1}
\]
The intrinsic loop of 110 on the prescriber's slice has $H=I+a r B+o_A(r)$ and length $O(r)$ there, uniformly through this interval, with $B$ the same unit boost up to orientation.

Thus the threshold, up to constants for this correction class, is $r\asymp\rho^{7/3}$. The estimates apply on moving slices with uniform Taylor bounds as in 114 and uniformly $H^3\times H^2$ bounded columns $L$ and uniformly bounded inverse of the finite matrix used below. The general condition with varying matrix is given in 115.4. No assertion here bounds the return cost to the original slice.


## 115.1 Necessity

Use constants uniform on bounded sets of the Taylor coefficients and remainders in 114 with derivatives through order four. Write $P=P_\rho$ and
$N(z)=\Phi(d_\rho+z)-\Phi(d_\rho)-Pz$.
Extend coefficients by cutoff outside a slightly larger ball containing $\overline V$, retaining the expansion about flat data. Smooth map bounds from $E$ into $F$ near zero, including one derivative with respect to background translation, are uniform by 110.1. For the pulse
\[
 \|v\|_E\le C\rho\sqrt\lambda,\quad \|\partial v\|_E\le C\rho/\sqrt\lambda,
 \quad\|v\|_2\le CT,\quad \|v\|_1\le C\rho\lambda^3
\]
where single number subscripts here are Lebesgue exponents. On its support the metric discrepancy is $O(\rho^2\lambda^2)$, its derivative and the old second form are $O(\rho^2\lambda)$, and their next derivatives are bounded by $C\rho^2$. Flat momentum cancels. Thus $Pv$ has size $O(\rho^3\lambda)$ and derivative $O(\rho^3)$. The term $N(v)$ is the Hamiltonian quadratic in the added second form and has size $O(\rho^2)$ with derivative $O(\rho^2/\lambda)$.

Use the constant-lapse row corrected through order two by [109.4](ROUND11_CHARGE.md), denoting this pairing by $\ell$. The formal adjoint $P^*\ell$ is $O(\rho^3)$ pointwise. Hence $|\ell Pv|\le C\rho^4\lambda^3=o(T^2)$ and $|\ell Pw|\le C\rho^3 C_0T$. At $a=A$,
\[
 \ell N(v)=(-c_q A^2+o(1))T^2,\qquad
 c_q=\int (|q|^2-(\operatorname{tr}q)^2)>0 .
\]
Indeed flat momentum vanishes and the column curl is nonzero, so [109.1](ROUND11_CHARGE.md) gives strict negativity of the flat charge.

For $\|w\|_E\le C_0T$ we claim
$|\ell(N(v+w)-N(v)-N(w))|=o(T^2)$.
Write $w=(h,l)$. In the Hamiltonian only algebraic second-form terms enter this mixed expression. Those quadratic in $v$ gain $\|h\|_\infty=O(T)$ from the coefficient difference. The others are bounded by a constant times the integral of $|v|(|l|+|h|)$. In momentum, terms with $\partial v$ have a metric coefficient difference. Integrate once by parts onto the row and this coefficient difference. Its derivative is bounded by $C(|h|+|\partial h|)$. Connection terms obey the same bound times $|v|$. On the pulse the $L^2$ norms of $l,h,\partial h$ are $O(\lambda T)$ by Hölder and $H^1\subset L^6$. This proves the claim.

For exact corrections $\limsup\ell N(w)/T^2\le0$ as both scales tend to zero. Indeed $P_0 w/T\to0$ in $F$ by the equation, since $\|Pv+N(v)\|_2=O(\rho T)$, $\|P-P_0\|=O(\rho^2)$ and
$\|N(v+w)-N(v)\|_2\le C(\|v\|_E+\|w\|_E)\|w\|_E$.
Pass to a weakly convergent subsequence of $w/T$ in $E$, strongly convergent in $H^1\times L^2$ by compactness on bounded supports. The limit belongs to $T_0$. After division by $T^2$ one may replace $\ell N(w)$ by half the flat integrated second variation on $w$, with error $o(1)$ by smooth dependence. That quadratic expression is continuous for this strong convergence. Indeed its only second derivatives occur in $h\,\partial^2 h$ with constant coefficients and can be integrated once by parts. Its limit is nonpositive by 109.1, whose Fourier computation applies at this regularity by the same integrations and Plancherel. This argument applies also to any sequence violating the limsup bound.

Pairing the exact equation gives $c_q A^2 T^2/2\le C\rho^3 C_0T$ for small scales. This proves necessity. In fact $C\rho^3$ here can be replaced by the actual supremum of $|P^*\ell|$ up to a fixed factor.

## 115.2 Separating moments from oscillations

Take the row map $\Lambda_0$ of all ten flat pairings and smooth compactly supported dual bumps $W$ in the inner ball of 96.1, with averaging supports inside $B_4$, so $\Lambda_0 W=I$. Put $\Pi=I-W\Lambda_0$. There are polynomial corrections $Z'_a$ with
$P_2^* Z_a+P_0^* Z'_a=0$.
Indeed on passing from the densitized differential of 114.1 back to coordinate measure, the extra row at order two is a polynomial multiple of $P_0$. The input variable change adds zero after integration. The remaining covector in §114.2 is represented by an affine metric variation and constant second-form variation. The polynomial symmetrized gradient and Hessian constructed there represent it by a polynomial shift and lapse under $P_0^*$, by integration by parts. Negate the resulting row. These corrections can be chosen by a bounded linear operation on the coefficients. Use
\[
 \Lambda=(Z_a+\rho^2 Z'_a,Z_b),\quad
 D_\rho=\operatorname{diag}(\rho^{-3} I_4,\rho^{-2}I_6).
\]
Pairings are denoted by their test fields. Then $\|D_\rho\Lambda P\|_{E\to\mathbb R^{10}}\le C$ on supported fields by Taylor after integration by parts. On $T_0$ this operator equals (114.1) up to $O(\rho)$.

**CITED inputs as in [96.1](ROUND10_LOCAL.md) and [110.1](ROUND11_NONLOCAL.md), including Isett–Mao–Oh–Tao, Proposition 5.19 and Corollary 5.20, opened there.** At flat data take $R_0=\mathcal A D^{-1}$ of 96.2 in order zero. Then $P_0 R_0=\Pi$ on supported sources, by $\Lambda_0D=C$ there in the notation of 96. It preserves support in $\overline V$. Use the whole-space realization there with all outputs of $\mathcal A$ supported inside a fixed slightly larger ball where the coefficients are unchanged. Extend the pairing fields by cutoff equal to one on that larger ball. Put
\[
       R=R_0[ I+\Pi(P-P_0)R_0]^{-1}.
\]
The inverse exists by a norm-convergent series as the perturbation is $O(\rho^2)$. It preserves the supported space. There $\Pi P R=\Pi$, by multiplying by the bracket on the right. Translated conjugates of $R$ are smooth in operator norm with uniform first derivative by 96.2, smooth coefficients and differentiation of the bounded inverse. In particular
$\|\partial R f\|_E\le C(\|\partial f\|_2+\|f\|_2)$ by differentiating translated inputs. Higher derivatives follow for smooth data with constants allowed to depend on the patch.

Choose ten smooth supported columns $L$ of $T_0$ on which (114.1) is invertible. They exist by 114 and density from the projection $I-R_0P_0$ on supported data, which preserves smoothness by translation. Let
\[
        L_\rho=L-RPL,\qquad M=D_\rho\Lambda P L_\rho .
\]
Then $\Pi P L_\rho=0$, and $L_\rho=L+O(\rho^2)$ in $E$ and one more derivative since $P_0 L=0$. Thus $M$ tends to the invertible matrix of 114 on $L$. Uniform versions require uniformly bounded columns in these orders and bounded inverse matrices. Set
\[
 \mathcal R f=R f+L_\rho b(f),\qquad
 b(f)=M^{-1}D_\rho\Lambda(f-PRf).
\]
For supported $f$, $P\mathcal R f-f$ lies in the span of $W$ and is killed by $\Lambda$. Since $\Lambda W=I+O(\rho^2)$ this proves exact inversion. Also
\[
       \|\mathcal R f\|_E+|b(f)|
            \le C(\|f\|_2+\rho^{-3}|\Lambda f|).                \tag{115.2}
\]
This bound holds on the whole space too since $Rf$ always has support where the adjoint bound holds. Translated conjugates of $\mathcal R$ are smooth for each fixed scale by the same argument and smoothness of the finite rows and columns.


## 115.3 Exact correction and signal

Let $f(w)=-Pv-N(v+w)$. By the pointwise bounds of 115.1 and support volume $O(\lambda^3)$,
\[
 \|f(0)\|_2\le C\rho T,\quad \|\partial f(0)\|_2\le C\rho^2\sqrt\lambda,
 \quad |\Lambda f(0)|\le CT^2.
\]
On a ball of radius $d\le T$ in $E$ the Lipschitz constants of $f$ and $\Lambda f$ are bounded respectively by
$C(\rho\sqrt\lambda+d)$ and $C(T+d)$. The first follows from the smooth map bounds. For the second differentiate at $v$ first. One $v$ factor needs only $L^2$ against a differentiated metric or undifferentiated second form, by the integration by parts of 115.1 with any of the smooth rows. Two $v$ factors cost $O(T^2)$ against an undifferentiated metric. Changing the evaluation point by $w$ costs $O(d)$ by bounded second derivatives.

Solve $w=\mathcal R f(w)$ on this ball. For $d=C_*(\rho T+T^2/\rho^3)$ with $C_*$ sufficiently large the value at zero is at most $d/2$ by (115.2). For sufficiently small $\rho$ and $T/\rho^3$ the radius is at most $T$ and the Lipschitz constant is less than $1/2$ by the preceding bounds. The solution obtained by iteration from zero has the required support, and $\Phi(d_\rho+v+w)=0$ by right inversion. At $a=0$ it vanishes. The derivative in $w$ of the fixed point equation minus identity is invertible by a norm series on the whole space. Translating this equation as in 96.3 gives smooth dependence on translation and amplitude by the implicit function theorem. Indeed all coefficients, operators and the seed translate smoothly in the indicated norms, and translation of the solution is continuous so agrees with that implicit solution locally. Differentiating against tests and applying Sobolev embedding gives joint smoothness.

Write $w=R f(w)+L_\rho b(f(w))$. The coefficient $b$ has size $O(d)$ by (115.2) and the Lipschitz estimates. To differentiate spatially it is constant. Thus
\[
 \|\partial w\|_E\le C\left[d+\rho^2\sqrt\lambda+
 (\|v\|_E+d)\|\partial w\|_E+(1+\|\partial v\|_E)d\right].
\]
Indeed $\|f(w)\|_2\le C d$. Differentiate $N(v+w)-N(v)$ by simultaneous translation of the background and both inputs. The background derivative costs $O(d)$ by smooth dependence, the difference of input derivatives multiplying $\partial v$ costs $O(d)\|\partial v\|_E$, and the derivative multiplying $\partial w$ is $O(\|v\|_E+d)$. Use the derivative bound for $R$. Absorb the small term and use $d\rho/\sqrt\lambda\le\rho^2\lambda$ to obtain (115.1).

Consequently $\|w_g\|_{C^1}+\|w_k\|_{C^0}=o(\rho)$ by embedding. In scaled coordinates the spatial connection on the square is the boost from $a\rho q(X/\lambda)$ plus $o(\rho)$ uniformly, using the old coefficient estimates of 115.1. Its integral is the one in 110.2 times $\rho\lambda$, and the second and higher iterates cost $O_A(r^2)$ by integrating its absolute norm. Length rescales by $\rho$ and the transported frame changes by $O_A(r)$. This proves the signal assertion.

## 115.4 Moving slices

If $M$ is merely invertible with $\kappa=\max(1,\|M^{-1}\|)$, keeping the other bounds uniform, one may use
\[
                 \kappa(\rho+T/\rho^3)\le c_A
\]
and multiply the $\rho T+T^2/\rho^3$ terms of (115.1) by $\kappa$. Indeed only (115.2) and the contraction estimates acquire that factor. The new $d$ is still at most $T$ and the derivative argument uses $R$ and $L_\rho$ separately. This is sufficient only.

For either construction the profile also satisfies (112.1) at $a=A$. Subtract the value of the metric at the origin. The zeroth and first metric errors in inner coordinates and the rescaled second form error in supremum are $o(\rho\lambda)$ by the preceding bounds. On the pulse the $L^2$ norms of $\partial^2 w_g,\partial w_k$ in outer coordinates are at most $C\lambda\|w\|_{H^3\times H^2}$ by $H^1\subset L^6$. Changing to inner coordinates costs a further factor $\sqrt\lambda$ including the scaling of the second form. The old smooth variation contributes $O(\rho^2\lambda^2)$ there. This verifies all requirements.

**HEURISTIC limit.** The power $7/3$ comes from the $L^2$ mass of a particular prescribed change and the allowed correction size. It does not exclude larger corrections or a different loop-producing deformation. Neither uniform Taylor control nor uniform rank follows from a Lipschitz exit.

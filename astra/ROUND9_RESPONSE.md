# 88.0 Perturbing all finite measurements in 87

**PROVED under cited inputs.** Use [77](ROUND8_SETUP.md) and [87](ROUND8_LINEAR.md). Take an actual smooth one-parameter family of smooth vacuum constraint data, through arbitrary data, in the specified topology. Every parameter derivative is assumed continuous locally in all spatial orders. A formal linearized solution without a constraint curve is insufficient. Fix **one** finite network of paths, concatenations and meetings, and a parameter interval on which they remain regular in common identifications, aligned at the anchor $p$, with all lengths strictly below $L$. In these identifications the paths are fixed piecewise smooth curves (piecewise $C^1$ suffices). All estimates below hold to the same endpoints. A different choice of identification amounts to a different choice of the varied paths.

## 88.1 Differentiability on the regular domain

**CITED input.** Use the compact regular stability and smooth wave reduction in 77, with the opening status there. Here are the additional parameter details. Work in wave gauges with fixed gauge sources on compact regular slabs with a dependence margin, using one smooth background metric as wave-map target. Prescribe the initial lapse and shift of the reference solution and solve the wave gauge conditions for their normal derivatives. These conditions are algebraic and smooth in the initial first jet because the initial conormal is timelike. In a local chart the four contracted Christoffels have as their terms involving the unknown $\partial_0 g_{0\mu}$, after lowering the free index, $g^{00}\partial_0 g_{0i}$ for spatial indices and $g^{00}\partial_0 g_{00}/2$ for index zero. The spatial metric velocity is obtained from the second form. Hence the initial jets vary smoothly.

In this reduction the unknown metric $u$ satisfies a diagonal system
\[
          u^{ab}\partial_a\partial_b u=F(x,u,\partial u)
\]
with smooth right side on the fixed strictly hyperbolic range. For clarity a linear equation with these principal coefficients, bounded smooth first and zeroth order terms, and forcing $f$ has on a short comparison slab
\[
 \sup_t (\|v\|_{H^{m+1}}+\|\partial_t v\|_{H^m})
 \le C_m\left(E_m(0)+\int\|f\|_{H^m}dt\right).
\]
Here $E_m(0)$ is the same data norm. Use a compact extension with cutoffs on a larger chart as in 77, or inward moving boundaries faster than the cones. For the estimate reduce to $v$, its spatial gradient and its derivative along the unit normal. The two derivative equations have principal parts normal derivative of the gradient equal to spatial gradient of the normal derivative and normal derivative of the latter equal to spatial divergence of the gradient. Their cross products cancel by integration by parts in the positive spatial metric. Coefficient derivatives and commutators through $m$ spatial derivatives cost a bounded multiple of the energy using the equation for time derivatives. The forcing pairs with the top fields by Cauchy–Schwarz. Gronwall gives the displayed bound with constants controlled by uniform smooth norms and cone margins, available locally from 77.

Subtract the equations at two parameter values and divide by their separation. Put the first principal coefficient on the left. Differences of coefficients and lower terms are integrals of first derivatives along the straight segment of jets times the quotient, multiplying only derivatives through order one of the quotient, with smooth bounded coefficients (including second derivatives of the second solution). These coefficients converge in every fixed order by compact stability. The estimate bounds the quotients in every fixed order. Subtract two quotient equations and use the same estimate, with two spare derivatives for the principal coefficient error. This proves convergence to the differentiated equation and continuity by subtraction. Repeat for the first derivative equation, whose coefficients now have continuous first parameter derivatives, to get two continuous parameter derivatives. Compact domains are covered by finitely many steps as in 77, in the same gauge by wave uniqueness. The observer chain and transported frame are then twice differentiable by the smooth finite ODE. Translate the moving anchor to the fixed one in an interior chart with cutoff. The resulting extra Lie derivatives are included in the following $g',g''$. On longer parameter intervals use any given smooth common identifications, or subdivide in overlapping regular neighborhoods. No lifespan lower bound for a varying sequence of networks follows.

## 88.2 Exact first and second transport equations

Use parameter $\lambda$, primes for its derivatives and dots for path derivatives. Put $h=g'$, $k=g''$, $C=\partial_\lambda\nabla$, $D=\partial_\lambda^2\nabla$. Define
\[
 B(h)_{abc}=\nabla_b h_{ac}+\nabla_c h_{ab}-\nabla_a h_{bc}.
\]
Then $C=\tfrac12g^{-1}B(h)$ and $D=\tfrac12g^{-1}B(k)-2g^{-1}hC$. These follow by expanding the connection difference from a fixed member with its derivative operator, differentiating the inverse and then evaluating at that member.

On each entire path from the anchor let $P$ be the continuing parallel frame, $V=P^{-1}\dot\gamma$, and define
\[
 U=P^{-1}P',\qquad Z=P^{-1}P'',\qquad
 c=P^{-1}C(\dot\gamma,\cdot)P,\quad d=P^{-1}D(\dot\gamma,\cdot)P.
\]
Differentiating transport in coordinates and multiplying by $P^{-1}$ gives
\[
 \dot U=-c,\quad \dot Z=-2cU-d,\qquad
 V'=-UV,\qquad V''=(2U^2-Z)V .
\]
The initial values use the actual anchor derivatives. They can be computed by differentiating the geodesic-chain ODE $Y_\tau=f(\lambda,Y)$, giving $Y'_\tau=f_Y Y'+f_\lambda$ and $Y''_\tau=f_Y Y''+f_{YY}[Y',Y']+2f_{Y\lambda}Y'+f_{\lambda\lambda}$ on each piece. For two paths meeting with relative matrix $H=P_1^{-1}P_2$,
\[
 H'=-U_1H+HU_2,\qquad
 H''=(2U_1^2-Z_1)H-2U_1HU_2+HZ_2.
\]
On a segment write $\ell=\int|V|$ and $u=\int V$ in the Euclidean frame norm. For $n=V/|V|$ where nonzero,
\[
 u'=\int V',\quad u''=\int V'',\quad
 \ell'=\int n\cdot V',\qquad
 \ell''=\int n\cdot V''+\int\frac{|V'|^2-(n\cdot V')^2}{|V|}.
\]
Use zero integrands at stationary path times since these are stationary for every parameter. Differentiation under the integral is justified by the bounds below and fixed integrable coordinate speeds.

Take $A$ to dominate $\|U(0)\|+\int\|c\|$ on every whole path, and $B$ to dominate $\|Z(0)\|+\int\|d\|+2A\int\|c\|$. These are evaluated at each parameter, using operator norms. By integration they bound $U,Z$. Put $J=3A^2+B$. The derivatives of $u,\ell$ are bounded respectively in orders one and two by $A\ell,J\ell$. For $\ell^2$ the bounds are $2A\ell^2,2(A^2+J)\ell^2$, and for $H$ they are $2A\|H\|,(4A^2+2B)\|H\|$. These estimates use the connection only through its two variations along the paths. With uniform $A$, an original whole length $\ell_0$ remains below $L$ if $\ell_0 e^{A|\lambda|}<L$, as long as the path exists in the common regular region.

## 88.3 A sharp finite-dimensional remainder test

Take the finite rows in 87.1 for a fixed scalar index, augmented as in 87.6. Write them $|D_\lambda x-c|\le b_\lambda$ componentwise, reusing $D,c$ here for the row matrix and right side. Every feasible solution has $|x|_\infty\le2$. For a row multiplier $a$ of $\ell^1$ norm one set
\[
     G_a(\lambda)=a\cdot c-|a|\cdot b_\lambda-2\|D_\lambda^T a\|_1 .
\]
Then **infeasibility is equivalent to some $G_a>0$**. The two compact convex sets $D_\lambda[-2,2]^n$ and $c+[-b_\lambda,b_\lambda]$ are disjoint exactly when strictly separated. Indeed the nearest point of their difference to zero then has strictly positive inner product with all differences oriented toward it, by minimization along segments. Maximizing the box terms gives the displayed formula. Infeasibility gives a literal (87.2) by projection as in 87.6. This device avoids differentiating a choice of exact cancellations, which can change rank.

Let the first-order prediction $\widehat G_a(\tau)$ use $D_0+\tau D'_0,b_0+\tau b'_0$ **inside** the norm. For $\tau\ge0$,
\[
 |G_a(\tau)-\widehat G_a(\tau)|
 \le \int_0^\tau(\tau-v)\left[|a|\cdot|b''_v|+
                             2\|(D''_v)^Ta\|_1\right]dv .       \tag{88.1}
\]
This is Taylor's integral formula and the reverse triangle inequality. Each entry is explicitly bounded by 88.2 and the row formulas, multiplying length terms by $K$ as required. The costs depend on the same finite endpoints, not a shortened time interval. A strictly positive prediction after subtracting this error proves an actual violation. If the starting network is feasible and no violation occurs through time $\tau$, **every** positive prediction forces a second variation of at least $2\widehat G_a(\tau)/\tau^2$ somewhere in the square bracket. In particular pure first-variation growth does not decide the question.

There is a sharper exact obstruction for a fixed arc and fixed network. On any subdivision of $[0,\tau]$ replace the predicted $D,b$ by their initial values plus the sum of left derivatives times step lengths, and the right side by the sum of (88.1)'s error bounds on individual steps with their local origins. The same proof applies, adding errors before using the norm. For a regular closed interval this error tends to zero with mesh, uniformly in normalized $a$, by bounded second derivatives. Therefore **some finite subdivision and multiplier pass the strict lower test if and only if the terminal measurement violates feasibility**. The derivative terms must accumulate coherently before loss of the path or its budget. This equivalence is for continuing networks. A network available only after a change of regular domain is not thereby pulled back to the original datum.

**HEURISTIC limit.** This supplies a quantitative obstruction and a verification method. It does not force the required gain on any prescribed open data set. The constants need not be uniform as the endpoint tends to a missing boundary.

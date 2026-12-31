# 137.0 Return of a null pulse to the marked slice

**PROVED under stated inputs.** Use the smooth vacuum data and marked topology of [77](ROUND8_SETUP.md) in either time orientation, the strip prescription of [132](ROUND13_RADIATION.md), and a fixed integer $m\ge0$. This is a necessary condition on any actual realization to the future of the marked Cauchy slice $\Sigma$. It applies to every moving strip. There are no spacetime slab, uniform transverse existence, injectivity or achronality assumptions. It gives an exact formula for the cost in initial curvature energy and a lower bound in a finite seminorm of the original smooth topology. The energy can be traced all the way back to the marked slice even if only one side of the null surface was constructed locally.

## 137.1 Signal, width and result

Use $v$ as physical affine time, $u=v/h$, $L=\partial_v$, and any compact disk of labels $D$ on which the cutoff in [133](ROUND13_GERM.md) is one. Let $A>0$ be its **initial area**, $dA_0$ its initial measure, and $W=A/h^2$. Work on a smooth null immersion, with initial metric orthonormal label bases, $r(0)=1$, and area ratio $r^2$ as in 132. Use $a>0$ in the interval of 132 and choose a sufficiently large integer frequency $n$. The threshold may depend on $m$, the smooth strip and $a$. No lower bound on $W$ is implied by the one-dimensional test in 126. In 133 for sufficiently small scales chosen at each regular event one may take $W$ bounded below by an absolute positive constant, by using a disk of radius $h$ in the retained patch and making the cutoff one there. This works by continuity at each event after choosing orthonormal coordinates.

There is a measurable set $H$ in the pulse, depending only on $m,n$ and the fixed profile, of product measure at least $c_m hA$ in $dv\,dA_0$. Use the normalized restriction of this measure, denoting averages by brackets. Section 137.2 gives the curvature on $H$. Sections 137.3–4 define the following quantities on **the returned development**.

* Choose any smooth future unit field $N$ equal to the normal on $\Sigma$. Let $\nu=-g(L,N)$ at the pulse, and let $\lambda\ge1$ be any fixed weight in physical units for this experiment.
* There is an explicitly defined smooth future timelike current $J$ with an arbitrarily small positive regularization $\delta$. Follow its integral curves back to $\Sigma$. Write $\pi:H\to\Sigma$ for the feet and $M$ for the number of preimages in $H$ of the same foot, counting distinct parameters. Write $\mathcal A=\int\operatorname{div}J\,d\sigma$ from foot to pulse, where the curve velocity in parameter $\sigma$ is $J$.
* On the initial slice write $E=\sum_{j=0}^m\lambda^{-2j}|\nabla^j R|_N^2$ in the positive frame norm and $\rho_0$ for a fixed positive smooth probability density relative to its induced volume. Then
\[
 \boxed{\displaystyle
 \int_{\pi(H)}(E+\delta\rho_0)\,dV_\Sigma
 =\int_H\frac{e^{-\mathcal A}}{M}[-g(J,L)]r^2\,dv\,dA_0
 \ \ge\ c_m\, W\,\frac{a^2}{h}\,n^2
           \left(\frac n{\lambda h}\right)^{2m}
       \left\langle\frac{e^{-\mathcal A}}{M\nu^{2m+3}}\right\rangle.} \tag{137.1}
\]
Constants $c_m>0$ may decrease from line to line and are independent of the old strip. The equality works for every compact measurable portion of any smooth null immersion above $\Sigma$.

For data converging in 77 to $d_*$ the left side is bounded above by
\[
               \int_{\pi(H)} E_{*,\lambda}\,dV_*+o(1)+\delta,       \tag{137.2}
\]
using the same marked subset and weight on the limiting data. The error is uniform in the subset and $\lambda\ge1$. For data in a sufficiently small fixed neighborhood it is bounded in absolute size by $C_{*,m}$ times the weighted seminorm of the difference through order $m+2$ in both entries, as detailed below. This gives a quantitative test independent of how a return or change of slice was obtained.

For example take $a^2=BKh$ as in 132.3. With $W$ bounded below, the required unweighted null flux at $m=0,1,2$ scales at least as $BK$ times $n^2,n^4/h^2,n^6/h^4$, respectively. On a moving sequence, if the initial data converge and $\delta\le1$, then for every fraction $0<\eta<1$ on all but at most fraction $\eta$ of $H$,
\[
      \mathcal A+\log M+(2m+3)\log\nu
      \ \ge\ \log\left[c_{*,m}\eta\, W\, BK\, n^2
                    (n/(\lambda h))^{2m}\right].                \tag{137.3}
\]
Indeed the average of the inverse exponential is bounded by (137.1)–(137.2), so the fraction on which it exceeds $1/\eta$ times that bound is at most $\eta$. Compactness of the initial footprint can be replaced by small limiting energy there, gaining the denominator on the right of (137.2) directly in this argument. In particular, concentration on sets of vanishing marked volume, or complete escape of the feet from compact sets, worsens the cost when $\delta\to0$.

## 137.2 Extracting the radiative component without transverse derivatives

In this paragraph use primes in $u$ and use $b$ for the **new** polarization
$b_{\rm old}\pm a\phi(u)\sin(nu)/n$. Suppress labels. On the parallel screen along a generator write $D_i$ for the two Jacobi columns, $E_1=D_1/(r e^b)$ and $E_2=(D_2-zD_1)/(r e^{-b})$. They form an orthonormal pair. Write $l=r'/r$ and $\omega=e^{2b}z'/2$. We have
\[
 l'=-l^2-(b')^2-\omega^2,\qquad
 E_1'=\omega E_2,\quad E_2'=-\omega E_1 .
\]
Indeed the radius equation gives the first. By symmetry of the optical endomorphism,
$\langle D_1',D_i\rangle=G_{1i}'/2$ for $G_{ij}=\langle D_i,D_j\rangle$. This gives the rotation rate $(G_{12}'-zG_{11}')/(2r^2)=\omega$.

Let $\mathcal T$ be the screen tidal matrix for $\partial_u$, with sign so $D_i''=-\mathcal T D_i$. By differentiating $D_1=r e^b E_1$ twice and using vacuum,
\[
 \mathcal T_{11}=-b''-2lb'+2\omega^2,\qquad
 \mathcal T_{21}=-\omega'-2(l+b')\omega,\qquad
 \mathcal T_{22}=-\mathcal T_{11},\quad \mathcal T_{12}=\mathcal T_{21}.
\]
The entry 11 of the $m$-fold parallel derivative of $\mathcal T$ in $u$ is
\[
            \mp a n^{m+1}\phi(u)\sin(nu+(m+2)\pi/2)+O(n^m).       \tag{137.4}
\]
For detail, $r$ is uniformly bounded below on $[1/4,1/2]$ by $1/3$ using concavity and positivity through $3/2$. Also $l$ is bounded there by concavity with positive endpoints. On this interval $b^{(j)}=O(n^{j-1})$ for each $j\ge1$, $\omega^{(j)}=O(n^{\max(0,j-1)})$, and the equation for $l$ gives $l^{(j)}=O(n^{j-1})$ inductively for $j\ge1$. Hence the ordinary derivatives of order $m$ of all displayed entries other than the $-b''$ term are $O(n^m)$. Passing to parallel derivatives adds terms of order at most $n^m$, since each replacement of a differentiation by a rotation multiplies by $\omega$, and subsequent derivatives distribute over the products. The constants in this intermediate error bound may depend on the strip. Differentiation of the fixed-envelope sinusoid gives (137.4).

Choose a fixed closed subinterval of $(1/4,1/2)$ where $|\phi|$ is bounded below by a positive constant. Take its subset where the absolute sine in (137.4) is at least $1/2$, times all the labels in the disk. This gives compact $H$ of the asserted product size by counting complete periods. Choose $n$ large enough for the error to be at most half the leading magnitude on $H$. Reverting to physical time gives
\[
 \big|(\nabla^m R)(L,\ldots,L\,;\ L,E_1,L,E_1)\big|
                          \ge c_m a\,n^{m+1}/h^{m+2}.          \tag{137.5}
\]
Indeed affine parallel differentiation on the screen is ambient covariant differentiation with the derivative slots evaluated on the affine tangent and the other arguments parallel modulo $L$. Antisymmetry removes all changes of representative by $L$ in the two screen slots.

For scales taken sufficiently small at each regular event one need not let the frequency tend to infinity for this lower bound. If on the scaled interval the old $b,z$ tend to zero in $C^{m+2}_u$ with norm $o(a)$ uniformly in labels, and $r'(0)=o(a)$ in scaled time, then the bound holds for each fixed sufficiently large $n$ as $a\to0$. In that case $l=o(a)$ and its derivatives through order $m$ are $o(a)$ by the equation and integration on $[0,1/2]$ under these smallness hypotheses there. All nonleading terms except the envelope derivatives are $o(a)$ at fixed $n$, with the envelope derivative errors bounded by $C_m a n^m$. For 133 the smallness follows on a fixed smooth disk by scaling since all these differences and scaled derivatives are $O(h)$ and $a^2=BKh$. Along moving disks one may take each scale sufficiently small for the statement at a fixed order. This last observation concerns the curvature bound alone.

## 137.3 Current and exact transport

Use the Bianchi currents $J_j$ of [112.2](ROUND12_ENERGY.md) and [117.2](ROUND12_HIERARCHY.md) for $U_j=\nabla^j R$, using the first curvature pair as the two-form indices. The construction works with any $N$. In an orthonormal frame with first vector $N$, for each tuple of spectator indices write $e_i=U_{0i}$, $b_i=\epsilon_{ikl}U_{kl}/2$ suppressing those indices. Sum the vector with time component $2(|e|^2+|b|^2)$ and spatial components $-4 e\times b$. This is independent of spatial frame, future causal or zero by the square inequality, and $-g(J_j,N)=|U_j|_N^2$. Take a smooth positive $\rho$ with $\operatorname{div}(\rho N)=0$ and value $\rho_0$ on $\Sigma$. Integrate $N\log\rho=-\operatorname{div}N$ along $N$ from its unique intersection with the Cauchy slice. Every maximal flow line is inextendible as a timelike curve in the relevant direction since a finite limiting point would allow continuation and a smooth nonzero timelike field cannot stay converging to such a point for infinite parameter time. Transversality and smooth dependence give smoothness. Set
\[
                     J=\delta\rho N+\sum_{j=0}^m\lambda^{-2j}J_j .
\]
This is strictly future timelike, so the same intersection and smoothness proof applies. The positive density $\rho_0$ may be obtained by normalizing any smooth positive function decaying as $(1+|x|)^{-5}$ on the ends. An admissible $N$ can be constructed by extending the normal locally and using a partition of unity in the future timelike cone followed by normalization.

At an event on the strip take $L=\nu(N+e_3)$. Directly from the sums,
\[
  -g(J_m,L)
 =2\nu\sum\left((e_1+b_2)^2+(e_2-b_1)^2+e_3^2+b_3^2\right).
\]
Here the indexed scalars inside the sum refer to electric and magnetic components, and the spatial basis vector in $L$ is the third frame vector. The first two squares are the squares of the two-form on $(L,\text{spatial axis }1,2)$ divided by $\nu^2$ respectively. By rotation take $E_1$ represented by the first spatial axis. Contract the remaining slots with $m+1$ copies of $L$ and one spatial unit vector. Each copy of $L$ costs $\sqrt2\nu$ in positive array norm. Thus (137.5) gives
\[
      -g(J,L)\ \ge\
         c_m\lambda^{-2m}\nu^{-2m-3} a^2 n^{2m+2}h^{-2m-4}.
\]

The flow-box volume density in coordinates (foot, flow parameter) is $(E+\delta\rho_0)\,dV_\Sigma\, d\sigma$ at time zero by contraction with $J$. At time $\sigma$ it is this times $\exp(\int_0^\sigma\operatorname{div}J)$ by differentiating the determinant of the flow in any coordinate box. Contract with $J$ and restrict to a section with variable stopping time. Derivatives of the stopping time add multiples of $J$ and drop out. On the null immersion this absolute density is $[-g(J,L)]r^2\,dv\,dA_0$, by completing the two orthonormal screen vectors and $L$ with a second null vector pairing to $-1$ with $L$. Hence the foot map is locally invertible by transversality. Compactness gives a finite cover by inverse charts, so multiplicity is finite and measurable by partition into disjoint Borel pieces in those charts. Changing variables with $1/M$ counts each initial point once. This proves the equality in (137.1). Integration of the lower bound with $r\ge1/3$ gives the inequality. In particular, if the immersion is injective with achronal image then $M=1$ because the flow curves are timelike.

## 137.4 Original data and geometric cost

On $\Sigma$ the estimates of 117.1 yield (137.2). Explicitly, in a spatial frame obtained by Gram–Schmidt and completed by the unit normal the curvature components are smooth combinations of $g,g^{-1},\partial g,\partial^2g,k,\partial k$ by Gauss, Codazzi and vacuum. Compute an outer spatial derivative by differentiation and the adapted connection, which uses the spatial connection and $k$. Outer normal derivatives of $\nabla^{j-1}R$ are obtained by commuting them to the inside, applying differential and contracted Bianchi to the inner derivative and commuting the resulting spatial derivative to the outside. The errors are sums of products of derivatives of curvature of total order $j-2$, by the curvature commutator and Leibniz rule. Thus $U_j$ uses derivatives through $j+2$ of the metric and $j+1$ of the second form. On compacta use finitely many charts and smooth dependence with positive lower metric bound. On an end at radius $s$ each $U_j$ is $O(s^{-2-q-j})$ and the difference is bounded by that power times $C_{*,m}$ times the indicated seminorm difference. Indeed this holds initially by the explicit derivative orders in Gauss and Codazzi, with an extra inverse power per spatial derivative, and persists under the recursion since the connection is $O(s^{-1-q})$ and products decay at least as fast. Here $q$ is the decay exponent in 77. The volume ratio has difference from one bounded by the same seminorm times a constant. The squared powers are integrable on the ends, giving the asserted uniform error after integration on arbitrary subsets. This costs only finitely many original derivatives for each fixed $m$.

There is a useful upper bound for the signed exponent along the very same curves. Put $d\ell=-g(N,J)d\sigma$, $P=|\nabla N|_N$. Then
\[
 \mathcal A\le\int\left[C(m+4)P+
          C_m\sum_{i=0}^{\lfloor(m-1)/2\rfloor}
                      \lambda^{-1-i}|U_i|_N\right]d\ell .       \tag{137.6}
\]
The sum is empty at order zero. By 112.2 and the commutations in 117.2 the divergence of $J_j$ in absolute value is bounded by $C(j+4)P|U_j|_N^2$ plus
$C_j |U_j|_N\sum_{a+b=j-1}|U_a|_N |U_b|_N$.
This follows pointwise by an adapted frame with spatial rotation coefficients zero at the point. Differentiating the electric and magnetic squares cancels the curl terms against spatial flux divergence. The remaining connection actions cost one $CP$ per slot, and the commuted divergence and exterior derivative contribute the curvature products. For $a\le b$ multiply by $\lambda^{-2j}$. Bound the product of $\lambda^{-j}|U_j|_N$ and $\lambda^{-b}|U_b|_N$ by the sum of their squares. The remaining factor is $\lambda^{-1-a}|U_a|_N$. Summing and dividing by $-g(N,J)$ gives (137.6).

At the terminal end $\nu$ may also be bounded using the actual observer path. Carry the designated future null direction backwards by parallel transport through the launch, base and prefix to the anchor. In the forward direction write the path velocity as $V$. Then
\[
 \log\nu\le\log\nu_{\rm anchor}
                +\sqrt2\int |\nabla N|_N\, |V|_N .
\]
The integral uses the chosen path parameter. This follows by differentiating $-g(N,L)$ and using $|L|_N=\sqrt2\nu$. The original frame-length budget alone does not bound that integral for arbitrary $N$.

## 137.5 A simultaneous rate and its limitation

**PROVED under stated inputs.** At $m=2$ no derivative of curvature enters the right side of (137.6). Suppose all three integrals and multiplicity have the following upper bounds, uniform on $H$ for a given experiment and for the chosen current,
\[
      \int P\,d\ell\le D,\quad \int |R|_N\,d\ell\le B_0,\quad
       \nu\le Z,\quad M\le M_0.
\]
For this corollary take $\lambda=1+B_0$ where $B_0$ is specified in advance, e.g. by an upper bound on the curvature integral on all relevant timelike curves. With $a^2=BKh$, $\delta\le1$, smooth marked convergence requires
\[
           M_0 Z^7 e^{CD}(1+B_0)^4
                   \ \ge\ c_{*,2}\, W\, BK\, n^6 h^{-4}.       \tag{137.7}
\]
Indeed (137.6) bounds $\mathcal A$ by $CD+C_2$, and substitution in (137.1)–(137.2) proves this. In particular even a fixed usable frequency requires an inverse fourth power on the right if $W$ is bounded below. At fixed $W,B,K,n$ and bounded $M_0,Z,D$ this requires a curvature integral at least of order $1/h$. With bounded $M_0,Z,B_0$ it requires at least logarithmically increasing deformation. At $m=0$ neither $\mathcal A$ nor its upper bound requires a curvature term, and increasing frequency by itself raises the required amplification. No uniformity of a transverse neighborhood of the characteristic solution is needed.

**HEURISTIC.** Embedding a finite null pulse and keeping a short path are insufficient for convergence of the original data. The exact identity measures a separate price in the original data, even for a patch of vanishing width. It is exact for the specified curvature energies only. It gives no converse construction. In particular neither the available observer bound nor the one-sided local theorem controls all current curves back to $\Sigma$. Multiple crossings, large boost, amplification of the current and reduction of width can all weaken the obstruction. I did not prove smooth transfer, or exclude it outside the stated tests. My subjective probability of forcing an obstruction on all possible returns in a comparable round is below 2 percent.

**HEURISTIC failure log.** A direct estimate of the scalar $R_{abcd}R^{abcd}$ as in 112 fails for pure radiation. The leading pair contractions can vanish. A flux bound with no multiplicity discount silently assumes that a timelike trajectory cannot encounter the patch twice. The flow argument discounts the precise crossing count. Tracing the unmodified current can fail at zeros. Adding a divergence-free positive field supplies timelike flow with arbitrarily small total initial cost. Optimizing the weight after tracing just one flow is invalid since the flow changes with the weight. The bound in 137.7 uses a prescribed integral budget.

**HEURISTIC search record.** 18 query strings in three six-site groups for characteristic gluing, curvature flux continuation, and energy-current transport. Each group used arXiv, GitHub, Zenodo, Hexagon, Physics Commons and alphaXiv. No priority claim. All geometric calculations use the earlier numbered proofs as specified above.

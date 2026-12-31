# 107.0 A weak cut forces an extension or unbounded identifications

**PROVED under stated inputs.** Take any of the full smooth vacuum data of [77](ROUND8_SETUP.md). Use any smooth inward ray experiment $F(y,t)$ of [90](ROUND9_RAYS.md), $y$ of dimension three, with terminal parameter $q=(y_0,b)$ where $0<b=A(y_0)<\infty$. Assume the full parallel curvature bound (90.1) near $q$, and independence of the four limiting Jacobi columns of $dF$. Suppose on some neighborhood of $q$ the relative frame transformations between regular parameters mapping to the same point are uniformly bounded.

Then the sheet is injective on a neighborhood of $q$ in its regular parameter domain. For each fixed finite $p>4$ the development admits a proper extension to a smooth four-manifold with a continuous nondegenerate $W^{1,p}_{loc}$ Lorentzian metric and smooth isometric embedding. This includes locally square integrable connection. The atlas may depend on $p$. No uniform timelike curvature integral is required. The metric regularity claimed here is weaker than Lipschitz.

## 107.1 The local transition

Use [90.1](ROUND9_RAYS.md) through its subgraph conclusion, which uses no timelike curvature hypothesis. In coordinates centered at zero, the regular parameter domain $D$ near zero is a strict subgraph below a Lipschitz graph with constant two. The pullback metric has a smooth orthonormal frame $E$ tending to the coordinate frame at zero, with bounded connection matrices $\omega$ in coordinate directions. The map $F$ is a local isometry on $D$. Approaches to any missing point in the box escape compact sets in the spacetime, and a past causal curve from a regular point cannot run into a missing point inside the box. Every sufficiently small strict past cone with spatial slope bound $\beta<1$ lies in $D$, shrinking the box for each $\beta$. Let $M\ge1$ bound the Euclidean operator norms of the relative frame transformations near zero.

Suppose distinct $x_i,x'_i\to0$ in $D$ have equal images. Pass to a limit $H$ of the relative Lorentz matrices taking frame components at $x_i$ to those at $x'_i$. The matrices preserve time orientation by continuity on the connected sheet. Write $\mathcal C$ for the open past timelike cone of the limiting Minkowski metric and $\mathcal V$ for its Euclidean unit directions.

We construct a smooth local diffeomorphism $T$ defined in a region of $\mathcal C$ containing all sufficiently short rays with directions in each compact subset of $\mathcal V$, with the cutoff allowed to depend on the compact subset. It satisfies
\[
             F T=F,\qquad T(x)=H x+o(|x|),\qquad dT(x)=H+o(1)
\]
uniformly on those compact directional subsets. Moreover $T$ is a locally uniform limit of maps taking $x$ to the endpoint of the lift from $x'_i$ of the $F$-image of the straight segment from $x_i$ to $x$.

Here are details. Exhaust $\mathcal V$ by increasing relatively compact open subsets $V_j$. For $x=h v$, $v\in V_j$, take $\sqrt{|x_i|+|x'_i|}<h<h_j$ with $h_j$ sufficiently small. The straight segment is strictly past timelike and regular, by the cone margin, frame limit and past property. Lift its image from $x'_i$ by local inversion. Along the paired paths $\sigma,\sigma'$ the relative matrix $G$ satisfies
\[
   \dot\sigma'=E(\sigma')G E(\sigma)^{-1}\dot\sigma,\qquad
   \dot G=-\omega(\dot\sigma')G+G\omega(\dot\sigma).
\]
This follows by comparing parallel transport. The uniform bound $M$ gives $\dot\sigma'=O(h)$ and $G=G(0)+O(h)$ using segment parameter in $[0,1]$. Thus both paths stay inside a small box of radius $C h$. A premature end has a parameter limit. Missingness is ruled out by the past property and a regular limit permits continuation by inversion. The lift exists throughout. Its endpoint $T_i(x)$ is smooth by persistence through finitely many local inversions along the path. It has derivative $E(T_i(x))G(1)E(x)^{-1}$ by the endpoint identity. Integration and these bounds give
\[
 |T_i(x)-Hx|\le h e_j(h,i),\qquad |dT_i(x)-H|\le e_j(h,i)
\]
where one can use $C(h+|G(0)-H|+\sup_{D\cap B_{Ch}}|E-I|)$ for $e_j$ by increasing $C$. In particular on each compact parameter subregion of this truncated cone, the endpoints for all large $i$ lie in a common compact regular set. Indeed $H\overline{V_j}$ lies strictly inside the past cone and away from the origin. Shrink $h_j$ to use this margin. A diagonal compactness argument on the union of the open truncated cones now gives $T$. Continuity gives $FT=F$, and local inversion gives smoothness, derivative convergence locally and the stated estimates. The diagonal argument uses uniform bounds and equicontinuity on compact neighborhoods, or successively convergent values on a countable dense set followed by the derivative bound.


## 107.2 Uniform iteration at a fixed timelike scale

For each fixed integer $n$ the iterate $T^n$ is defined for sufficiently small radii in each compact set of strict past directions since the finitely many powers of $H$ preserve $\mathcal C$. Its relative matrix tends to $H^n$ by composition, so $\|H^n\|\le M$. There is a fixed past timelike vector $v$ of $H$. Average the first $N$ powers applied to a past unit timelike vector and take a convergent subsequence. The averages remain in the closed convex set of past timelike vectors of Lorentz length at least one (the hypograph of $-\sqrt{1+|x|^2}$). Applying $H-I$ to the averages tends to zero by telescoping.

Choose a small ordinary ball $U$ about $v$ with closure in $\mathcal C$, so $H^n\overline U$ all lie inside a larger fixed compact ball in $\mathcal C$. This is possible by the uniform power bound. We claim that for one $h_*>0$, all iterates are defined at $x=h w$, $0<h<h_*$, $w\in U$, with
\[
          T^n(h w)=h H^n w+o(h),\qquad
                    d(T^n)(h w)=H^n+o(1)                       \tag{107.1}
\]
uniformly in $n,w$. The assertion does not follow merely by iterating an asymptotic expansion.

Choose a still larger compact ball $K\subset\mathcal C$ around $v$ leaving a positive gap about all $H^n\overline U$. Take $h_*$ so $T$ is defined at all $h K$ for $h<h_*$. Assume inductively $T^n(h w)\in hK$ throughout the indicated set. Then $T^{n+1}$ is defined there, and the one-step expansion on $h K$ bounds its values by $C h$ with $C$ independent of $n$. Shrink the original $h_*$ so all these values lie inside the box with relative bound $M$. Along the radial segment $\lambda w$, $0<\lambda\le h$, compare the original path with its $T^{n+1}$-image. Their relative matrix is bounded by $M$ since the $F$-images agree. Its radial derivative is uniformly bounded by the equations of 107.1, using $|\dot\sigma|=|w|$ and bounded $E,E^{-1}$. At zero its limit for this finite iterate is $H^{n+1}$. Integration gives an $O(h)$ bound on the difference from that limit, independent of $n$. Conversion back to coordinate matrices gives derivative error at most $C'(h+\sup_{D\cap B_{Ch}}|E-I|)$ with constants independent of $n$. Integrating radially gives the first estimate of (107.1). Choosing $h_*$ at the outset to make this error after division by $h$ smaller than the gap to $\partial K$ closes the induction, starting with the identity.

Fix $h>0$ small. On the closed ball $J$ centered at $hv$ of radius half that of $hU$, define
\[
                 f_N(x)=\frac1N\sum_{j=0}^{N-1}H^{-j} T^j(x).
\]
The inverse powers have norm at most $M$ by Lorentz orthogonality. Thus uniformly $\sup_J|f_N(x)-x|=o(h)$ and $\sup_J|df_N-I|=o(1)$ as $h\downarrow0$. At the chosen small $h$ take a uniformly convergent subsequence to $f$ on $J$. The map $f-I$ has Lipschitz constant below $1/2$ and norm bounded by the same $o(h)$. For $x,T(x)\in J$, shifting indices shows $f(Tx)=H f(x)$ since the omitted end terms are bounded times $1/N$. The contraction $x\mapsto hv-(f(x)-x)$ of $J$ has a fixed point $x_*$ with $f(x_*)=hv$ and $|x_*-hv|=o(h)$. Then $T(x_*)\in J$ by the one-step expansion at $x_*$ and $Hv=v$. Thus $f(Tx_*)=f(x_*)$, so $T(x_*)=x_*$ by injectivity. For large $i$ the same equality holds for $T_i$ at $x_*$ by local inversion of $F$ at this regular point. Uniqueness of the reversed lift by local inversion forces $x_i=x'_i$. This contradiction proves injectivity near zero.

## 107.3 A coframe correction

In the resulting injective subgraph take the coframe $\theta=E^{-1}$, a column of four one-forms. Its exterior derivative is bounded by $d\theta=-\omega\wedge\theta$. In particular a bound on every coordinate derivative of $E$ is unnecessary. We construct coordinates by **multiplying** the coframe by a matrix $I+\beta$ to make it exact. The additive decomposition $\theta=dz+\xi$ with $\xi$ of Sobolev class would not suffice, since the coordinate change would pull $\xi$ back by a matrix with uncontrolled derivatives.

Use a small dilation in parameter coordinates so the graph description holds on a large fixed box, writing the coframe coefficients in the rescaled variables, equivalently dividing the pulled back coframe by the scale factor. The metric then has a fixed positive constant prefactor for this construction. The error $\xi=\theta-dx$ has arbitrarily small $L^\infty$ norm and $d\xi$ is arbitrarily small in $L^\infty$ by the scaling factor. Extend $\xi$ to a fixed compactly supported form on $\mathbb R^4$ preserving these small bounds up to constants. Specifically reflect it by pullback under the fold $(t,x')\mapsto(\min(t,2f(x')-t),x')$ for the Lipschitz subgraph boundary $t=f(x')$. Multiply by a fixed smooth cutoff equal to one on a small ball, supported well inside the initial box even after reflection. The exterior derivative rule here holds weakly. First shift the folded time down by $\delta>0$ to stay in the smooth region. For fixed $\delta$ smooth the Lipschitz fold locally by convolution, with uniformly bounded derivatives converging almost everywhere. Apply the rule and pass by dominated convergence. Let $\delta\downarrow0$ using the two uniform bounds and that the folded image lies strictly in the interior almost everywhere. This proves the assertion with no derivative of the boundary slope.


Write $\delta$ now for Euclidean codifferentiation and $\Delta=d\delta+\delta d$ for the positive flat Laplacian. For compactly supported two-forms $w$ in the fixed box and $p>4$, the Newtonian operator $P=\delta\Delta^{-1}$ obeys
\[
                \|Pw\|_{W^{1,p}(\mathbb R^4)}\le C_p\|w\|_p,
     \qquad \delta Pw=0,\qquad dPw=w\ \text{ if }dw=0.          \tag{107.2}
\]
A proof of the estimate follows in 107.4. The identities follow from $\delta^2=0$ and commuting derivatives in convolution with the fundamental solution.

Solve
\[
             \beta=-P\, d\big((I+\beta)\xi\big)
\]
row by row as a coupled affine fixed point in $W^{1,p}(\mathbb R^4)$. The product rule gives $d\beta\wedge\xi+(I+\beta)d\xi$ for the argument of $P$, valid by smooth approximation of $\beta$ in this norm. Thus the linear part has norm at most $C_p(\|\xi\|_\infty+\|d\xi\|_\infty)$ and the constant part is arbitrarily small in $W^{1,p}$. This gives a unique small solution by summing the geometric series. It is uniformly small and continuous by the Sobolev estimate. To recall the latter, a smooth scalar differs from its average on a ball of radius $r$ containing the point by at most $C r^{1-4/p}\|\nabla u\|_{L^p}$, integrating on straight segments from the point and using Hölder on the kernel $C|x-y|^{-3}$. Taking a ball containing both points gives the Hölder estimate, and taking radius one gives the supremum estimate from the full norm. Approximation gives the continuous representative.

Set $\Theta=dx+\xi$. Then
\[
      d((I+\beta)\Theta)=0,\qquad \delta(\beta\, dx)=0
\]
where $\beta\, dx$ denotes the one-forms with coefficient rows $\beta$. On the regular interior of the smaller ball $\Theta=\theta$ is smooth and $\beta$ is smooth as well. Here are local regularity details. Denote $\beta\,dx$ by $b$. The system reads $db=-d(\beta\xi)-d\xi$, $\delta b=0$. For any compactly supported one-form $v$ the flat identity $\|\nabla v\|_2^2=\|dv\|_2^2+\|\delta v\|_2^2$ follows by integration by parts and holds by density in $H^1$. Suppose $b\in H^k_{loc}$ for $k\ge1$, true first for $k=1$. Apply this identity to a cutoff times a first coordinate difference quotient of each derivative of $b$ of order $k-1$, on a smaller compact subregion. All terms from differentiating the cutoff, from the source, and from derivatives or difference quotients falling on $\xi$ have $L^2$ bound by a local constant times $1+\|b\|_{H^k}$ on a slightly larger region. Indeed a difference quotient on derivatives of $b$ through order $k-1$ is controlled by derivatives through order $k$ by integrating on segments. The only term with one higher derivative is the cutoff times the gradient of the differentiated difference quotient multiplied by the possibly translated $\xi$ and antisymmetrized in the exterior derivative. Moving the cutoff inside this gradient costs the already bounded terms. Its norm is bounded by $C\|\xi\|_\infty\|\nabla v\|_2$ plus the lower terms, with $C$ independent of $k$ because the top product has coefficient one. Absorb by the initial smallness choice. Weak $L^2$ limits as the difference step tends to zero give $H^{k+1}_{loc}$. Iteration and Sobolev embedding give smoothness.

On the whole smaller ball write $dz=(I+\beta)\Theta$. For detail, smooth the closed forms by convolution on an intermediate ball and integrate on radial segments from zero. Closedness gives the desired smooth gradients before passage to the limit. They differ uniformly from identity by less than $1/4$. A uniformly convergent subsequence of their primitives normalized at zero gives $z$ with this weak differential and $z-I$ Lipschitz of constant at most $1/4$. Thus $z$ is bi-Lipschitz and maps onto a neighborhood of zero by contraction. On the regular interior it is a smooth local diffeomorphism by the gradient formula. The inverse metric in these coordinates, omitting the constant prefactor, is
\[
                     [(I+\beta)\eta(I+\beta)^t]\circ z^{-1}
\]
with $\eta$ the standard Minkowski matrix. It provides a continuous nondegenerate extension in $W^{1,p}$ across the graph. For the composition statement, Lipschitz changes of variables and their inverses distort Lebesgue measure by bounded factors by coverings with cubes. Composition of a smooth function with a Lipschitz map has weak first derivatives controlled by the Lipschitz constant times the composed gradient by absolute continuity on coordinate lines. Smooth approximation therefore gives the Sobolev assertion on smaller balls, and inversion of the uniformly nondegenerate matrices preserves it by the same chain rule.

Glue a small ball in $z$ coordinates to the original spacetime along this injective sheet. Take the ball so the artificial parameter sides cannot enter it by the bi-Lipschitz lower bound from zero. Convergence in the new ball forces a unique parameter limit. At a missing point the images escape every compact subset of the original spacetime by 90.1. At a regular limit point the identifications agree. Hence the gluing graph is closed and the open identification gives a Hausdorff manifold as in [78.3](ROUND8_CERTIFICATE.md). The overlap is smooth. Zero is a new point and the original manifold embeds properly.


## 107.4 Newtonian estimate

In four dimensions the fundamental solution of the positive Laplacian is $c|x|^{-2}$, with $c$ fixed by unit outward flux of its negative gradient on the unit sphere. This follows by radial differentiation and integration by parts outside a shrinking sphere. Its first derivative kernel has size at most $C|x|^{-3}$, integrable on bounded sets. Convolution on a fixed enlargement of the source box is thus bounded on $L^p$ by the triangle inequality for translated functions. Outside a large ball the result is bounded by $C|x|^{-3}\|w\|_1$, giving the required global $L^p$ estimate.

For completeness, each second derivative operator $S=\partial_i\partial_j\Delta^{-1}$ is bounded on $L^2$ by the bounded Fourier multiplier $-\xi_i\xi_j/|\xi|^2$ and Plancherel. Off the support the ordinary kernel $K$ has $|\nabla K(x)|\le C|x|^{-5}$. These facts give the weak estimate $|\{|Sg|>\lambda\}|\le C\|g\|_1/\lambda$ as follows. For smooth compact input take maximal dyadic cubes on which the average of $|g|$ exceeds $\lambda$. They exist above each bad cube because the averages on sufficiently large cubes tend uniformly to zero. They are disjoint, have total volume at most $\|g\|_1/\lambda$, and their averages are at most $16\lambda$ by the parent test. Off their union $|g|\le\lambda$ by continuity. Replace $g$ by its signed average on each cube to get $a$, leaving mean-zero errors $b_Q$. Then $\|a\|_2^2\le16\lambda\|g\|_1$, controlling the contribution of $Sa$ by Chebyshev. Discard fixed tenfold dilates of all cubes at the stated volume cost. Outside each dilate subtract $K(x-x_Q)$ at the cube center from $K(x-y)$ for $y\in Q$. The remaining kernel has integral in $x$ bounded by $C$ there by integrating $C\,\mathrm{diam}(Q)|x-x_Q|^{-5}$. Consequently the exterior $L^1$ norm of the summed errors is at most $C\sum_Q\|b_Q\|_1\le2C\|g\|_1$. The sum is the correct $L^2$ limit by disjointness before applying $S$. This proves the weak estimate, extending by simultaneous $L^1,L^2$ approximation and almost everywhere subsequence convergence.

For $1<q<2$ split at $|g|=\lambda$ and use the weak estimate on the larger part and the $L^2$ estimate on the smaller part. Integrating the distribution estimate for $|Sg|>2\lambda$ against $\lambda^{q-1}d\lambda$ gives a multiple of $\int |g|^q$. Indeed after interchanging integrals the inner factors are
\[
 |g|\int_0^{|g|}\lambda^{q-2}\,d\lambda,\qquad
 |g|^2\int_{|g|}^\infty\lambda^{q-3}\,d\lambda.
\]
Duality with $q=p/(p-1)$ and symmetry of $S$ now give the $L^p$ derivative estimate in (107.2). The estimates first proved on smooth inputs pass by convolution approximation and distributional convergence.

## 107.5 Joint obstruction

**PROVED under stated inputs.** Assume the hypotheses giving [95.1](ROUND9_PATCH.md), including absence on every subopen of the dense regular observation alternative of 86. Shrink as in 95.2 for the common full curvature integral and invertible Jacobi columns. For a fixed $p>4$, suppose there is a dense set here of data with no proper extension of the class in 107.0. Then on every bounded launch box strictly inside the common cap beyond the new cutoff the unbounded overlap tests $Q_n$ in 95.3 are dense open in the product of data and labels for **all** $n$. Indeed for each datum in that dense set every label satisfies all these tests by the theorem. The tests are open by finite persistence and inverse mapping on the two regular sheets. Intersect over $n$ and use the countable projections of 95.3 to obtain a residual set of data with residual labels obeying every test. If the inextendible data are not dense, an entire data subopen admits such extensions. This dichotomy also applies if one tests density of inextendibility in the larger class of continuous metrics with locally square integrable Christoffel symbols, since the constructed extension belongs to it. For that version the alternative to density is an open of extensions in the larger class only.

**HEURISTIC limit.** The previous timelike concentration branch is unnecessary for this weaker extension threshold. This does not yield the Lipschitz metric needed by S2. The Newtonian gradient bound in 107.4 is a finite exponent estimate. No bound at exponent infinity is used. An unbounded sequence of relative boosts can send a fixed timelike direction to directions tending to null after normalization. Uniform timelike margins for the limiting transitions then disappear, so 107.2's iteration does not apply.

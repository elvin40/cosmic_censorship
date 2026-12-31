# 3.0 A one-ray test for metric extension

**PROVED.** This label covers Theorem 3 and its derivation except for the explicit attribution.

## 3.1 Class of solutions

Use spherical symmetry in four dimensions. Take a real neutral massless scalar, Maxwell charge $Q$ constant, and any real cosmological constant $\Lambda$. No genericity is required. In future coordinates let
\[
 g=-H\,du\,dv+r^2\sigma,\qquad U=\log H,\qquad -1\le v<0,\quad u\in I ,
\]
where $\sigma$ is the unit round metric and $I$ is a bounded open interval. The solution is smooth, including at $v=-1$. Suppose
\[
 0<c\le r,H\le C<\infty .
\]
No boundary differentiability, scalar limit, or continuous limit of $H$ is assumed. For precision the reduced equations and normalization are
\[
 (rr_u)_v=(rr_v)_u=H f(r),\qquad
 U_{uv}=2r_u r_v/r^2+H j(r)-2\phi_u\phi_v,\qquad
 (r\phi_u)_v=-r_u\phi_v,
\]
\[
 r_{ii}-U_i r_i=-r\phi_i^2\quad(i=u,v),\qquad
 f=-(1-Q^2/r^2-\Lambda r^2)/4,\quad
 j=(1-2Q^2/r^2)/(2r^2).
\]
These are equivalently the base Ricci equations with extra term $(\Lambda-Q^2/r^4)g_{AB}$ and sphere Ricci equation with right side $(\Lambda+Q^2/r^4)g_{ij}$, by the contraction in 1.2. The wave equation gives also $(r\phi_v)_u=-r_v\phi_u$. A radial electric field $QH\,du\wedge dv/(2r^2)$ is closed and its dual is, up to orientation, $Q$ times the unit sphere area form. These give the Maxwell equations and the indicated stress in the convention $2(F_{ac}F_b{}^c-g_{ab}F_{cd}F^{cd}/4)$.

## 3.2 Statement

Fix any $u_*\in I$ and form the nondecreasing function
\[
 P(v)=\int_{-1}^v \phi_v(u_*,s)^2\,ds .
\]
A crossing in this theorem means the following local property of a smooth isometric embedding into a smooth four-manifold with a continuous nondegenerate metric. In a relatively compact chart with uniformly timelike future $\partial_t$, a positive Lebesgue measure set of spatial labels $y$ has terminal vertical segments $(t,y)$ in the embedded strip. They stay in a fixed compact subinterval of $I$ in $u$, and $v\to0$ towards their future boundary endpoints in the chart. The segments and endpoints can be taken in a common compact subset of the chart. We take measurable families of segments, for instance those ending on a continuous graph. This condition does not require a symmetric extension. Embed the open interior $-1<v<0$. We allow restriction to an open subinterval of $I$ for the local extension. The compact interval for the segments must lie inside that actual open subinterval. The embedding preserves time orientation.

**Theorem 3.** For $1\le p<\infty$ the following are equivalent if $r_u\le0$ on the late strip.

1. $P\in L^p(-1,0)$.
2. There is a local crossing with metric in $C^0\cap W^{1,p}_{\rm loc}$.

The implication from 1 to 2 needs no sign on $r_u$ and works near every interior $u$. Condition 1 is independent of the chosen ray and always holds for $p=1$. It is equivalent to
\[
 \sum_{n\ge1}2^{-n}P(-2^{-n})^p<\infty .
\]
This concerns only the metric. No weak field equations on or beyond the new boundary are asserted. For a continuous nondegenerate metric the local $L^p$ connection criterion is equivalent in smooth charts to this Sobolev condition, by the Christoffel formula and $\partial_i g_{jk}=\Gamma^l_{ij}g_{lk}+\Gamma^l_{ik}g_{jl}$ for the metric-compatible weak connection.

**CITED provenance.** The necessity argument uses the angular current and vertical-line device of Yangcheng Li, [A Sharp Sobolev Threshold…](https://hexagonmath.org/pdf/2612.01235v1), Lemmas 2.1–2.2, opened at that URL. Its identifier is ambiguous, as explained in the log. The calculation is included below so the theorem needs no unverified global result. For a different extension class see Cameron and Sbierski, [arXiv:2609.05167](https://arxiv.org/pdf/2609.05167), Theorem 1.1, opened.

## 3.3 Radius and scalar estimates

Work on any compact interval $J\Subset I$ containing the chosen ray and any other rays under consideration. Constants may depend on $J$. The bounded mixed equation, integrated from $v=-1$, bounds $r_u$. Integrated in $u$ it gives
\[
 |r r_v(u,v)-r r_v(u_*,v)|\le C_J.
\]
On the chosen ray $(r_v/H)_v=-r\phi_v^2/H$. Thus for some positive constants, uniformly on $J$,
\[
 -r_v(u,v)\ge c_J P(v)-C_J,\qquad
 |r_v(u,v)|\le C_J(1+P(v)).                                      \tag{3}
\]
Integrating the first inequality on the chosen ray and using the radius bounds gives $\int_{-1}^0 P<\infty$. Changing the order of the nonnegative integral gives $\int_{-1}^0 |v|\phi_v^2\,dv<\infty$ there. Repeating (3) with another ray gives the same $L^p$ test by comparison with $1+|r_v|$. The series criterion follows by bounding $P$ on each dyadic interval by its two endpoint values and shifting the index.

In particular $r$ converges uniformly on $J$ to a continuous trace. To control derivatives of $H$ use $\ell(v)=1+\log(1/|v|)$. There is a nonnegative envelope $B(v)$ for $|\phi_v|$ on $J$ satisfying
\[
 \int_{-1}^v B(s)\,ds\le C_J\sqrt{\ell(v)} .                     \tag{4}
\]
Here is one verification that avoids any assumption about simultaneous suprema of fluxes. Put $M(v)=\sup_J|\phi_u(\cdot,v)|$. Integrating the two wave equations in their respective directions yields
\[
 |\phi_v|\le C_J\bigl(|\phi_v(u_*,v)|+(1+P)M(v)\bigr),\quad
 M(v)\le C_J+C_J\int_{-1}^v\sup_J|\phi_v(\cdot,s)|\,ds .
\]
The integral of $|\phi_v(u_*,s)|$ up to $v$ is bounded by $C_J\sqrt{\ell(v)}$ by Cauchy–Schwarz with weights $|s|,1/|s|$. Substitution gives $M(v)\le C_J\sqrt{\ell(v)}+C_J\int_{-1}^v (1+P)M$. Freeze the increasing first term at the desired endpoint and differentiate the resulting integral majorant. This bounds $M$ there by $C_J\sqrt{\ell(v)}\exp(C_J\int_{-1}^v (1+P))$. Taking $B$ equal to the first right hand side above proves (4).

## 3.4 Tangential estimates and an affine coordinate

Integrating the $U_{uv}$ equation and using (3)–(4) gives $|U_u|\le C_J\ell$. The $uu$ constraint gives $|r_{uu}|\le C_J\ell$. Also
\[
 |r_{uv}|\le C_J(1+P),\qquad
 |\phi_{uv}|\le C_J[B+(1+P)\sqrt\ell] .
\]
Differentiate $(r\phi_u)_v=-r_u\phi_v$ in $u$. Integrating gives
\[
 |r\phi_{uu}+r_u\phi_u|
 \le C_J+C_J\int_{-1}^v(\ell B+B+(1+P)\sqrt\ell)\,ds
 \le C_J\ell(v)^{3/2}.
\]
Therefore $|\phi_{uu}|\le C_J\ell^{3/2}$. Next differentiate $U_{uv}$ in $u$. The geometric terms are bounded by $C_J\ell(1+P)$ using $H_u=HU_u$ and bounded $j,j'$ on the radius range. The matter terms are bounded by $C_J(\ell^{3/2}B+\ell(1+P))$. Integrate again, using monotonicity of $\ell$ and (4), to obtain $|U_{uu}|\le C_J\ell^2$. Hence
\[
 |H_u|\le C_J\ell,\qquad |H_{uu}|\le C_J\ell^2 .
\]
These estimates do not require integrability of $\ell P$ at zero. Every integral to $v<0$ was bounded by pulling out the largest logarithm up to $v$.

Set $X(u,v)=\int_{-1}^v H(u,s)\,ds$. It is smooth inside, with Jacobian bounded above and below. $X,X_u,X_{uu}$ have continuous traces by the uniform integrable bounds. The boundary is $X=b(u)=X(u,0)$ of class $C^2$ by integration of these derivatives in $u$. Write $h(u,X)=X_u(u,v(u,X))$ and $\rho(u,X)=r(u,v(u,X))$. Then
\[
 g=-du\,dX+h\,du^2+\rho^2\sigma ,
\quad h_X=U_u,\quad h_u|_X=X_{uu}-X_u U_u,\quad
 \rho_X=r_v/H,\quad \rho_u|_X=r_u-X_u r_v/H .
\]
All coefficients have continuous traces, including $h$ even if $H$ has none. The first derivatives are bounded by $C_J(1+\ell+P)$, which belongs to $L^p$ under condition 1 since $\int_0^1|\log x|^p\,dx<\infty$ by exponential substitution.

Across the graph reflect $h,\rho$ by $X\mapsto 2b(u)-X$ locally. This map has bounded derivative and absolute Jacobian one. It preserves the bounds in integral form and the traces match. To check weak derivatives, flatten by $Y=X-b(u)$. Integrate by parts on $Y<-\epsilon$ and $Y>\epsilon$ against compactly supported tests. The normal boundary terms cancel in the limit by uniform continuity on compact subsets up to each side, and the omitted integrals tend to zero by integrability. This proves the desired Sobolev regularity. The base determinant is $-1/4$ and the angular radius stays positive. For a crossing use straight lines with $u$ increasing and $dX/du$ constant larger than both $h$ and $b'$ on a small patch. They are future timelike on the original side and cross transversely for an open set of labels. These are vertical lines after a linear chart change. The construction uses ordinary smooth $(u,X)$ charts and does not require a new smooth structure on the original interior.

## 3.5 Necessity without assuming a spherical extension

Suppose $P$ fails the test. By monotonicity it tends to infinity, so (3) gives $-r_v\ge c'P$ late on a slightly enlarged compact interval around the crossing family. Use a smooth nonnegative cutoff $\eta(u)$ supported there and one on that family. Use also a nonnegative chart cutoff $\chi$ compactly supported and one on the terminal segments. Choose the chart with uniformly timelike $\partial_t$ on this support. On the embedded smooth region write $T=\partial_t/\sqrt{-g_{tt}}$, and measure vectors by $|Z|_T^2=g(Z,Z)+2g(Z,T)^2$. This positive norm and coordinate norms are uniformly comparable by compactness. By metric compatibility and differentiation of the normalization, $|\nabla T|_T\le C|\Gamma|$ there. The chart density of volume is bounded above and below.

Let $U_s$ denote the projection of $T$ to the spherical plane, $q=g(U_s,U_s)$ and $W=U_s/(1+q)$. Then $|U_s|_T^2=q+2q^2$, so $W$ is bounded and kills base functions. For an orthonormal sphere frame $E_i$, the symbols in 1.2 give
$g(\nabla_{E_i}(T-U_s),E_j)=T(\log r)\delta_{ij}$. The derivative of a vertical vector along a base direction stays vertical. Thus
\[
 \operatorname{div}U_s=\sum_i g(\nabla_{E_i}T,E_i)-2T(\log r),
\qquad U_s(q)=2g(\nabla_{U_s}T,U_s)-2qT(\log r).
\]
The quotient rule gives
\[
 \operatorname{div}W=\frac{-2T(\log r)}{(1+q)^2}+E,\quad
 |E|\le C|\Gamma|.
\]
Indeed the two error terms are the frame sum divided by $1+q$ and $-2g(\nabla_{U_s}T,U_s)/(1+q)^2$. Use $\sum |E_i|_T^2=2+2q$ and $|g(A,B)|\le|A|_T|B|_T$, the latter by a frame with time axis $T$.

Along almost every selected vertical the integral of $|\Gamma|$ in chart time is finite by Fubini, since the chart cutoff is compact and $p\ge1$. Proper time and chart time are comparable. For the three rotation fields $Z_i(n)=e_i\times n$ on the unit sphere set $J_i=g(T,Z_i)$. Rotations preserve the metric, hence the Killing equation gives
\[
 |T J_i|=|g(\nabla_T T,Z_i)|\le C|\Gamma|\sqrt{r^2+J_i^2}.
\]
This uses the projection to $T^\perp$. Integrating the derivative of $\operatorname{arsinh}(J_i/C_0)$ for an upper bound $C_0$ on $r$ shows each $J_i$ is bounded along that segment. Since $\sum J_i^2=r^2 q$ by the cross product identity, $q$ is bounded there too. By countable exhaustion take a positive measure subset with common bound and a common terminal $v$ interval $(v_1,0)$ covered on every segment. Indeed $v$ is strictly increasing there, and one can take integer bounds and a sequence of starting levels tending to zero. The sets can be measured by testing continuous quantities along the segments at rational chart times.

## 3.6 Testing the divergence

For nonnegative smooth $\psi$ supported compactly in $(v_1,0)$, sufficiently late for the signs, integrate the divergence of $\chi\eta\psi W$. Its support is compact inside the overlap, since the reference factors restrict to a compact subset of $I\times(-1,0)\times S^2$ and the chart factor has compact support. The integral vanishes by coordinate integration of a divergence density. Only $\chi$ contributes a cutoff derivative. On the support $-T(\log r)\ge c''P(v)T(v)$ by the signs and the future orientation. Restrict the nonnegative main term to the selected segments. There $T(v)$ times chart time measure is comparable to $dv$, and $q$ is bounded. Integration over the positive measure set of labels gives
\[
 \int_{v_1}^0 P\psi\,dv
 \le C\int_{\rm overlap}\psi(v)(1+|\Gamma|)\,d\mu_g
 \le C'\|\psi\|_{L^{p'}(dv)} .
\]
The overlap on the right is restricted to the fixed compact chart support and the compact $u$ range. The last estimate uses Hölder and the reference density $Hr^2\,du\,dv\,d\sigma/2$. For $p>1$ test with $P^{p-1}$ times smooth cutoffs between zero and one exhausting the late interval where $P>0$. The right side is bounded by $C'$ times the left integral to power $1/p'$ since the cutoff raised to $p'$ only decreases. Exhaustion gives $\int P^p<\infty$, a contradiction. The case $p=1$ already follows from 3.3. This completes the proof.

## 3.7 Lipschitz endpoint

**PROVED.** With the same hypotheses and notion of crossing, local Lipschitz extension is equivalent to bounded $P$. If $P$ is bounded, the scalar integral on the chosen ray is bounded in absolute variation by $\sqrt{\sup P}$ by Cauchy–Schwarz. Thus one may replace $\ell$ by 1 in 3.3–3.4. The reflected coefficients have bounded derivatives on both sides. After flattening the graph the straight segment estimate on each half and matching traces give local Lipschitz continuity. In the reverse direction the smooth interior metric in the candidate chart has bounded derivatives by the local Lipschitz bound on compact sets. The estimate of 3.6 therefore holds with $p'=1$. A nonnegative test supported where $P>C'$ would contradict that estimate.

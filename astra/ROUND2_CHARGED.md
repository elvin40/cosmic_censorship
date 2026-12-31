# 1.0 Charged collapse. A logarithmic threshold from horizon radiation

**PROVED.** The claims below are conditional on the cited black-hole estimates. They apply to a local part of a Cauchy horizon in a characteristic problem. No exterior spacetime is constructed from spacelike data.

## 1.1 Data and meaning of extension

**CITED setup.** Use [Van de Moortel, Stability and instability of the sub-extremal Reissner–Nordström black hole interior](https://arxiv.org/pdf/1704.05790), hereafter V, opened, Sections 2.4 and 3, Theorems 3.1–3.3. Take the spherical four-dimensional Einstein–Maxwell–Klein–Gordon system of V with zero cosmological constant, field mass squared $m^2\ge0$, scalar charge $q_0\ne0$, and complex scalar $\phi$. Use smooth characteristic data satisfying V's constraints and Assumptions 1–7, with smooth development at finite interior parameters. Explicitly, the outgoing edge $U=0,\ v\ge v_0>0$ is affine complete. On it $r_U<0$ and $-H_H/(4r_U)=1$ where $g=-H_H\,dU\,dv+r^2\sigma$, $\sigma$ the unit sphere metric. The ingoing edge $v=v_0$ has $r_U=-1$, bounded $|D_U\phi|$ and positive radius. Use V's electromagnetic gauge $A_v=0$, $A_U=0$ on the ingoing edge. On the outgoing edge require
\[
 r\to r_+>0,\qquad Q\to e,\qquad 0<|e|<r_+,\qquad
 |f(v)|+|f'(v)|\le C v^{-s},\quad s>1/2,\quad f(v)=\phi(0,v).
\]
Here $Q$ is Maxwell charge. We assume the limit explicitly. Put $r_-=e^2/r_+$. Write $g=-H\,du\,dv+r^2\sigma$ in V's interior coordinates, where the event horizon is at $u=-\infty$. We study strips $u\in I$ for bounded open intervals with closure sufficiently far in the negative $u$ range of V and $v$ sufficiently large. 

**Definition.** Put $L\log^a L=\{F:\int |F|\log^a(2+|F|)<\infty\}$ locally in charts, $a\ge0$. A crossing means the one in [Section 3.2](LEMMA_3_HORIZON.md) with $v\to+\infty$. It is a smooth time-oriented isometric embedding of the open strip or a substrip into a smooth manifold with a continuous nondegenerate metric. A positive-measure family of future uniformly timelike chart verticals has terminal segments in the image, with boundary endpoints, $v\to\infty$ and $u$ staying in a compact subset of the actual open interval of the embedding. Take a measurable family and a common compact containment of segments and endpoints in the chart. We impose no symmetry of this extension. We ask for weak first derivatives of its metric in $L\log^a L$, equivalently local Christoffels in that class by metric compatibility and the Christoffel formula. Smooth coordinate changes preserve the condition by local boundedness of the first two derivatives and of the inverse Jacobian. No field equations are required beyond the face.

## 1.2 The theorem

**PROVED.** Fix a ray $u_*\in I$. An $L\log^a L$ crossing exists if and only if
\[
             \int^\infty v^a|\partial_v\phi(u_*,v)|^2\,dv<\infty .       \tag{1}
\]
In particular it always exists for $0\le a<2s-1$. It can be chosen around each interior ray when (1) holds. This includes a continuous metric crossing for $1/2<s\le1$.

Define the conservative horizon tail
\[
 B(v)=\frac{r_+^2}{2}\int_v^\infty |f'|^2\,dt
 - |q_0 e| (r_+/r_- -1)r_+
        \left|\int_v^\infty\Im(\bar f f')\,dt\right|.
\]
For $0<d<\min(2s,4s-2)$ assume
\[
                 \int^\infty v^{d-1}\max(B(v),0)\,dv=\infty.          \tag{2}
\]
Then there is no $L\log^d L$ crossing anywhere on these strips. This rules out every $W^{1,p}$ crossing with $p>1$ since $t\log^d(2+t)\lesssim 1+t^p$. In particular if (2) holds with $d=2s-1$ then the threshold is exact, with failure at equality. The examples in Section 1.6 include a relatively open family in a weighted characteristic data topology and a family with arbitrarily long gaps in horizon radiation. There is no genericity assertion for spacelike data.

## 1.3 Stability estimates and the exact interior test

**CITED.** From V, Proposition 4.11, (4.81)–(4.84), footnote 80, the radius limit following the proposition, and (5.10)–(5.19), on compact $u$ intervals as above and sufficiently late $v$,
\[
 c\le r\le C,\quad -C\le\nu=r_u<0,\quad
 0<-\lambda=-r_v\le C v^{-2s},\quad |\phi_v|\le C v^{-s},\quad
 -C\le\partial_v\log H\le-c<0 .                                    \tag{3}
\]
These are stability estimates alone. Fixed compact intervals enter V's late blueshift region as $v\to\infty$. In the last inequality (5.10) supplies the upper bound. Equation (4.82) and footnote 80 bound the difference from $2K_-$, where $K_-<0$ is V's signed inner surface gravity. Constants may vary by interval. In particular $c'e^{-Cv}\le H\le C'e^{-cv}$.

**PROVED.** On such intervals call a bound polynomial if it is at most $C(1+v)^N$ for some finite $N$. Write $L=\log H$ and $\chi=D_u\phi=\phi_u+iq_0A_u\phi$. By (3), integrating $\phi_v$ gives a polynomial bound on $\phi$. Equations (2.21)–(2.22) of V bound $|Q_v|$ by $C|\phi||\phi_v|$ and give $(A_u)_v=-QH/(2r^2)$. Thus $Q,A_u$ have polynomial bounds. By V (2.28),
\[
 (r\chi)_v=-\nu\phi_v-H(iq_0 Q/(4r)+m^2r/4)\phi .
\]
This bounds $\chi$ polynomially by integration, hence also $\phi_u$ and $Q_u$ by (2.20). Equation (2.16) is
\[
 L_{uv}=-2\Re(\chi\overline{\phi_v})+H/(2r^2)+2\nu\lambda/r^2-HQ^2/r^4 .
\]
It gives a polynomial bound for $L_u$, so $H_u=H L_u$. Now $\nu_u=L_u\nu-r|\chi|^2$, and (2.15) gives
\[
             (r\lambda)_u=\tfrac H4(-1+Q^2/r^2+m^2r^2|\phi|^2).
                                                                    \tag{4}
\]
These identities bound $\nu_u,\lambda_u$ polynomially. The equation for $\chi_v$ and the potential identity bound $\phi_{uv}$ polynomially. Differentiate the displayed equation for $(r\chi)_v$ in $u$. All terms on the right already have polynomial bounds. Integrate from a fixed finite level to bound $\partial_u\chi$. Differentiate $L_{uv}$ in $u$ and integrate once more. This bounds $L_{uu}$ polynomially, hence $|H_{uu}|\le H\,C(1+v)^N$.

Let $b_J(v)=\inf_{u\in J}(-\lambda(u,v))$ on a compact interval $J$ of positive length. Enlarge $J$ to include $u_*$ when comparing rays. Equation (4) and the polynomial bounds imply
\[
      |r\lambda(u,v)-r\lambda(u_*,v)|\le C e^{-c'v}                 \tag{5}
\]
for some $c'>0$. Hence finiteness of $\int v^a b_J(v)\,dv$ is equivalent to finiteness of the same moment of $-\lambda(u_*,v)$, or of $\sup_J(-\lambda)$, by the radius bounds and exponential error. The null constraint gives, for $v\ge v_1$ on the chosen ray,
\[
 -\lambda(v)=\frac{H(v)}{H(v_1)}(-\lambda(v_1))+
       \int_{v_1}^v \frac{H(v)}{H(t)}r(t)|\phi_v(t)|^2\,dt .
\]
The ratio in the integral is between $e^{-C(v-t)}$ and $e^{-c(v-t)}$. Tonelli's theorem gives equivalence with (1), since for either exponent $k>0$ the integral $\int_t^\infty v^a e^{-k(v-t)}\,dv$ is comparable to $t^a$ for $t\ge1$. For the lower bound integrate on $[t,t+1]$. For the upper bound use $v^a\le t^a(1+v-t)^a$.

## 1.4 Metric extension and the obstruction in arbitrary charts

**PROVED.** Suppose (1) holds. Set $X=\int_{v_1}^v H(u,t)\,dt$. Then $X,X_u,X_{uu}$ converge uniformly on compact subintervals by the estimates of 1.3, defining a $C^2$ terminal graph $X=b(u)$ by integration in $u$. The radius has continuous positive trace by (3) and $2s>1$. In the smooth interior chart $(u,X)$ put $h=X_u$ and $\rho=r$ as functions of these coordinates. Then
\[
 g=-du\,dX+h\,du^2+\rho^2\sigma,\quad
 h_X=L_u,\quad h_u|_X=X_{uu}-X_u L_u,\quad
 \rho_X=\lambda/H,\quad \rho_u|_X=\nu-X_u\lambda/H .
\]
The coefficients have continuous traces and nonzero base determinant $-1/4$. The derivatives have size at most a polynomial plus $C|\lambda|/H$. Their logarithms with 2 added inside are bounded above by $C(1+v)$ by (3). The volume element for integration in these coordinates is $du\,dX=H\,du\,dv$. Thus $L\log^a L$ integrability follows from the polynomial estimates with exponential weight and the moment of $\sup_J(-\lambda)$. Reflect the coefficients $h,\rho$ across the graph by $X\mapsto 2b(u)-X$. The absolute Jacobian is one with bounded differential. The matching traces cancel all boundary terms by the integration by parts argument of Section 3.4 of LEMMA_3_HORIZON.md. Timelike lines of constant $dX/du$ larger than $\sup(h,b')$ on a small patch yield a crossing. This proves sufficiency. It also shows why no uniform lower bound for $H$ at the face and no limit for the scalar are required.

For necessity suppose a crossing exists and choose $J$ covering its selected $u$ range with a margin. The angular current argument in Sections 3.5–3.6 of LEMMA_3_HORIZON.md applies up to its first integral estimate, giving for all late nonnegative compactly supported smooth tests
\[
 \int b_J(v)\psi(v)\,dv
       \le C\int_D \psi(v)(1+|\Gamma|)\,d\mu_g .                     \tag{6}
\]
Here $D$ is the overlap of the fixed compact chart support with the late strip over $J$. In detail the current there is the spherical projection of a unit timelike chart observer divided by one plus the squared length of that projection. Its error is bounded by $C|\Gamma|$. Its good term is nonnegative by (3), with $-T(\log r)\ge c b_J T(v)$. The subfamily with bounded angular momentum exists by $L^1$ integrability of the chart connection. On its verticals $T(v)$ cancels in the change to $dv$. Compact support in $v$ suffices for every test. None of these steps uses a positive lower bound for the reference $H$ at infinity. The original source is [Yangcheng Li, direct Hexagon PDF](https://hexagonmath.org/pdf/2612.01235v1), opened, Lemmas 2.1–2.2 and Proposition 2.3, with the bibliographic caveat in LITERATURE.md.

Use $\psi=v^a$ times cutoffs in $[0,1]$ exhausting the late interval. The part of the right side with $|\Gamma|\le e^{cv/2}$ is bounded by integrating $C v^a e^{-cv/2}$ since $d\mu_g=Hr^2\,du\,dv\,d\sigma/2$ and (3) holds. On the remaining part $v^a\le C\log^a(2+|\Gamma|)$ and the chart volume density is bounded on the compact support. Thus (6) gives the finite moment of $b_J$ by Fatou. Section 1.3 now yields (1). The unconditional positive range follows by integrating $v^{a-2s}$.


## 1.5 Transfer from the horizon, allowing gaps

**CITED.** Use V, Proposition 5.1, (5.21), and Lemma 5.2, (5.27), opened. In (5.21) the horizon expression is at least $B(v)$, since we subtracted the absolute value of its current term. The left side is bounded above by a constant times $\int_v^\infty|\phi_v(u_\gamma(t),t)|^2dt$ on V's curve $\gamma$, since $\iota^{-1}\ge0$ and $\kappa^{-1}$ is bounded on $\gamma$. The second estimate then bounds this integral by the one on $u_*$ plus errors. For clarity, these two inequalities precede use of V's Assumption 8. The proof of (5.21) integrates the mass and charge identities with the Section 5.1 stability bounds. It invokes Assumption 8 for (5.22), unused here. The proof of (5.27) integrates (2.27) from $\gamma$ with (5.11), (5.13)–(5.14) and (5.18)–(5.19), then squares and integrates the difference. It uses no horizon lower bound. This distinction is essential for the example with gaps.

**PROVED.** Together these estimates give, for small $\eta>0$,
\[
 B(v)_+\le C\int_v^\infty|\phi_v(u_*,t)|^2dt+
 C_\eta\left(v^{2-4s}\log v+v^{-2s}\log^2 v+v^{3-6s+4\eta}\right)
\]
at late $v$. Take $4\eta<6s-3-d$, possible since $d<4s-2$ and $2s>1$. All errors are integrable against $v^{d-1}dv$ by the stated strict inequalities. If the moment (1) with $a=d$ were finite, the first term would also be integrable against that weight by Tonelli and $\int_{v_1}^t v^{d-1}\,dv\le t^d/d$. This contradicts (2). For a uniform lower bound $B(v)\gtrsim v^{-d}$ one can instead use Theorem 3.3 of V, (3.5), directly when $d\ge2s-1$.

## 1.6 Nonempty relatively open class and sparse example

**PROVED.** Consider $m=0$, any fixed $q_0\ne0$, $r_+=2$, $e=1$, and a fixed $s>1/2$. On the event-horizon edge take $f(v)=\varepsilon v^{-s}\sin v$ with $\varepsilon>0$. The current vanishes and
\[
       \int_v^\infty |f'(t)|^2dt\asymp\varepsilon^2 v^{1-2s}
\]
for large $v$. The upper bound follows from the pointwise bound. For the lower bound integrate on $[v,2v]$, using $(A+B)^2\ge A^2/2-B^2$, $\int_v^{2v}\cos^2 t\,dt\ge v/2-1/2$ and the extra factor $v^{-1}$ in the derivative of the envelope. Thus (2) holds for $d=2s-1$. This property persists for nearby complex horizon profiles in the norm $\sup_{v\ge v_0}v^s(|f|+|f'|)$ and nearby values of $r_+,e$. Indeed for a norm difference $\delta$ the changes in each tail integral are at most $C_s(2\|f\|+\delta)\delta\,v^{1-2s}$ by the product rule for differences. The coefficients of the two integrals are continuous in $r_+,e$ here. Thus a common positive lower constant remains for small perturbations. Take the relative topology on admissible smooth characteristic data induced by those quantities and smooth convergence on compact pieces of the initial rays in the fixed gauge. This is an open condition on horizon data within the stated class. It does not assert openness of any set of spacelike initial data.

To verify nonemptiness, prescribe the real profile above and $Q=e$ along both rays. In the massless case set $\lambda=r'$ on the outgoing ray, and solve
\[
 r(v)=2-\int_v^\infty\lambda(t)\,dt,\qquad
 k(v)=(1-e^2/r(v)^2-\lambda(v))/r(v),\qquad
 \lambda(v)=\int_v^\infty \exp\left(-\int_v^t k(\tau)\,d\tau\right)
                               r(t)|f'(t)|^2dt .
\]
Here $k$ is an auxiliary function, distinct from the gauge quantity $\kappa$. For completeness let $\sup v^s|f'|\le C_0\varepsilon$ and take the closed ball of continuous functions $\|\lambda\|_*=\sup v^{2s}|\lambda|\le M_0\varepsilon^2$. For fixed $M_0$ and sufficiently large $v_0$, $|r-2|\le M_0\varepsilon^2 v_0^{1-2s}/(2s-1)$ and $\sup|\lambda|\le M_0\varepsilon^2v_0^{-2s}$, so $r\in[3/2,5/2]$ and $k\ge c_0>0$ with $c_0$ independent of $M_0$. The last integral maps the ball into itself when $M_0>3C_0^2/c_0$. The differences of $r,k$ in sup norm are each at most $C_s v_0^{1-2s}\|\Delta\lambda\|_*$. The exponential kernels differ by at most $(t-v)e^{-c_0(t-v)}\|\Delta k\|_\infty$ by the mean value theorem. This gives contraction factor $C_s C_0^2\varepsilon^2 v_0^{1-2s}<1/2$ in the weighted norm for large $v_0$. Geometric iteration in the complete ball yields a fixed point. Differentiation gives $\lambda'=k\lambda-r|f'|^2$ and then smoothness by the equations.

Set $H_H(0,v)=4\exp\int_{v_0}^v k$. The outgoing Raychaudhuri constraint holds and the horizon is affine complete. On $v=v_0$ set $r=r(v_0)-U$, $H_H=4$, $\phi=f(v_0)$, $A_U=0$ for a short positive $U$ interval. The ingoing constraint holds. Both Maxwell charge constraints have zero current. Use $A_v=0$ and recover $A_U$ by (2.22). On the outgoing edge $\nu_H=r_U$ satisfies $(r\nu_H)'=-H_H(1-e^2/r^2)/4$ by (4). The function $-H_H/4$ satisfies this equation with the same initial value since $rk+\lambda=1-e^2/r^2$. Thus the asserted gauge and negative sign hold. This verifies V's data hypotheses. Smooth regularity on finite interior rectangles follows by differentiating the mixed characteristic equations on positive-radius patches. In detail one can use the unknowns $Y=(r,\log H_H,\phi)$, whose mixed derivative is a smooth function of $Y,Y_U,Y_v,Q,A_U$ by V (2.15), (2.16), (2.19). The first derivatives of $Q$ are algebraic from (2.20)–(2.21). For pure derivatives of $A_U$ in $U$ integrate (2.22) in $v$ after differentiation. Given $C^j$ control, mixed derivatives of $Y$ of order $j+1$ thus use only order $j$. Pure $U$ derivatives of order $j+1$ of $Y$ solve a linear system along $v$ with bounded coefficients and continuous source after $j$ differentiations of the mixed equation. Pure $v$ derivatives work in the other direction. The linear equations follow rigorously by difference quotients of the order $j$ integral equations, since their coefficients converge uniformly by the preceding continuity, and the integral difference bound on a length $L$ interval is multiplied by at most $e^{CL}$ by iteration. Then the $Q$ equations and (2.22) give order $j+1$ for $Q,A_U$. Starting from V's $C^1$ development gives smoothness on compact rectangles by induction.

For the example with gaps, multiply the same real $f$ by $\sum_n \chi_0(v/T_n)$ where $\chi_0$ is smooth, supported in $(1,2)$, equal to one on $[5/4,7/4]$, and $T_1$ large, $T_{n+1}=T_n^{n+2}$. The weighted upper bound still holds, so the construction applies. The horizon energy after $2T_n$ is at most $C T_{n+1}^{1-2s}$. This is smaller than every fixed inverse power of $2T_n$ along the sequence. Nevertheless $\int^\infty v^{2s-1}|f'|^2dv$ diverges, since every central interval contributes at least a fixed positive amount by the cosine estimate. By Tonelli and the zero current, (2) again holds at $d=2s-1$. This realizes the same sharp threshold without any eventual polynomial lower bound.

## 1.7 Relation to prior statements

**CITED.** All links here were opened. [Dafermos, The interior of charged black holes and the problem of uniqueness](https://arxiv.org/pdf/gr-qc/0307013), Theorems 1.1–1.2, obtains continuous extensions and, under a lower bound, mass blow-up in the neutral scalar model with Maxwell charge. [Luk–Oh I](https://arxiv.org/pdf/1702.05715), Theorem 3.14, gives generic global $C^2$ future inextendibility in its two-ended asymptotically flat data class. [Van de Moortel, Mass inflation and the $C^2$-inextendibility of spherically symmetric charged scalar field dynamical black holes](https://arxiv.org/pdf/2001.11156), Theorems A–C, treats the charged scalar with quantitative exterior hypotheses and distinguishes the one-ended central obstruction. The present proof uses V for the interior propagation. Its metric regularity conclusion is local and applies only to crossings. Li's direct text cited at (6) gives the angular projection transfer, including a convex-integrability approach in Proposition 2.3 and following results. We use that device on an exponentially small volume element.

**CITED.** [Kehle–Van de Moortel, Strong cosmic censorship in the presence of matter](https://arxiv.org/pdf/2105.04604), Theorem IV and discussion immediately following, presents a restriction on admissible continuous extensions involving double-null coordinates for nonoscillating data. The text attributes the proof to a companion work. Here $(u,X)$ is generally not double-null since $h$ need not vanish. No continuity of the scalar, no extendible double-null chart and no extension of the field equations are asserted by the affine construction. A crossing for a positive-radius open face does not by itself decide global inextendibility at other parts of the future boundary.


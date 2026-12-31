# Independent audit of the weak cosmic censorship campaign

## 1. Errors and verification of the mathematical results

### 1.1 Scope and notation

I read the requested reports in order, inspected `feedback/review_scan/dn.py`, and spot-checked some of the other local numerical implementations and the locally available literature. I did not use the web, modify files, or run numerical experiments.

I use the following notation throughout:

- \(v\) is the initial area radius labeling an ingoing ray.
- \(y\) labels the outgoing cone whose vertex is the arrival of ray \(y\).
- \(u=U(y)\) is proper time at the center.
- \(\lambda=r_v=e^{-K}\), \(C(y)=\lambda(y,y)\), and \(N=1-\mu\).
- \(h=(r\phi)_r\), \(\theta=h-\phi\), with the derivative taken on an outgoing cone.
- \(s\) is the amplitude of the initial datum, \(\sigma=s^2\), \(W=1-\lambda\), and \(\kappa=s\partial_sK\).

The regular equations imply

\[
\begin{aligned}
r_y&=-C\bar g, &
U'(y)&=2C(y),\\
K_y&=C\frac{g-\bar g}{r}
=\frac{C}{r^2}\int_0^r\theta^2g\,d\rho, &
h_y&=K_y\theta,\\
g&=\exp\int_0^r\theta^2\frac{d\rho}{\rho},&
N&=\frac{\bar g}{g}.
\end{aligned}
\]

In particular, \(K\) increases towards the center along a fixed ingoing ray.

My principal findings are that one of the proposed global concavity assumptions is false, the long second-variation estimate has substantial gaps, and the claimed implications from linear instability to smooth genericity remain incomplete.

### 1.2 The ingoing-ray identity

**Files:** `PAIRING.md` §4.1, `REVIEW_PAIRING.md`.

**Verdict: correct on a regular triangle.**

Write the double-null metric as

\[
ds^2=-\Omega^2\,dy\,dv+r^2d\omega^2.
\]

The mass identity and the incoming constraint give

\[
N=4\frac{-r_y}{\Omega^2}\lambda,
\qquad
\partial_y\log\frac{-r_y}{\Omega^2}
=\frac{r\phi_y^2}{-r_y}.
\]

On the incoming ray \(v=V\), define

\[
\zeta=r\frac{d\phi}{dr}=r\frac{\phi_y}{r_y}.
\]

Integrating from the initial cone to the center gives

\[
\log\left(\frac{N_c/\lambda_c}{N_0/\lambda_0}\right)
=\int_0^V\zeta^2\frac{dr}{r}.
\]

Since \(N_c=1\), \(\lambda_0=1\), and \(\lambda_c=e^{-K(V)}\),

\[
\boxed{
K(V)=\int_0^V\zeta^2\frac{dr}{r}
+\log(1-\mu_0(V)).
}
\]

The sign of the boundary term in `PAIRING.md` is correct. The derivative in \(\zeta\) must be the derivative on the incoming ray. Replacing it by the outgoing derivative \(\theta\) would invalidate the identity.

For initial data \(sh_0\), the quantity

\[
\log N_0(V)
=\log\left(\frac1V\int_0^V e^{s^2 A(r)}dr\right)-s^2A(V),
\qquad A'(r)\geq0,
\]

is nonincreasing in \(s\). Thus the amplitude derivative of the incoming energy must overcome a boundary term of the unfavorable sign.

I also find the scaling argument in `PAIRING.md` §3.4 valid. A constant rescaling solves the linearized equations even though it rescales the action. These two facts are compatible. The translation identity is consistent with the independently derived mass variation equation

\[
(g\,\delta m)'=\bar g\,r^2\phi_r\psi_r
\]

in fixed area-radius gauge.

**Qualification.** The proposed symplectic-gradient interpretation in §4.5 needs a function-space argument. Nondegeneracy of a weak symplectic form does not imply that every continuous linear functional has a Hamiltonian vector field in the chosen space. The conserved current alone supplies no positivity theorem.

### 1.3 The weak-field kernel

**Files:** `PAIRING.md` §6.1, `REDSHIFT.md` §5.

**Verdict: correct.**

For initial data \(sh_0\),

\[
h(y,w)=sh_0(w)+O(s^3),\qquad
r(y,w)=w-y+O(s^2).
\]

Put

\[
m_y(w)=\frac1{w-y}\int_y^w h_0(t)\,dt.
\]

The coefficient of \(s^2\) in \(K(V)\) is

\[
K_2(V)=\int_0^V\frac{P(y,V)}{(V-y)^2}\,dy,
\]

where

\[
P(y,V)=\int_y^V(h_0(w)-m_y(w))^2\,dw.
\]

There is a useful exact variance identity,

\[
P(y,V)=\int_y^V(h_0(w)-m_y(V))^2\,dw.
\]

Both sides vanish at \(V=y\), and differentiation in \(V\) gives the same endpoint integrand. Consequently,

\[
P(y,V)=\frac1{2(V-y)}
\iint_{[y,V]^2}(h_0(w)-h_0(w'))^2\,dw\,dw'.
\]

Interchanging integrals yields

\[
\boxed{
K_2(V)=\frac14\iint_{[0,V]^2}
\left[
\frac1{(V-\min(w,w'))^2}-\frac1{V^2}
\right]
(h_0(w)-h_0(w'))^2\,dw\,dw'.
}
\]

This is a positive quadratic form, with constants as its null space. As a normalization check, \(h_0(w)=2w\) gives \(K_2=V^2/6\).

The formula supports strict small-amplitude ordering for a fixed nonconstant profile on compact ranges of arrival labels where the quadratic term is bounded away from zero. It does not by itself give a uniform neighborhood of convexity over all directions.

**Error in generality.** `PAIRING.md` §6.2.1 needs regularity conditions on the monotone functions used to transform the data. An arbitrary nondecreasing function can turn \(C^1\) data into discontinuous data outside the domain of the claimed quadratic form. For example, a smooth profile oscillating about a level infinitely often near the endpoint can be mapped by a step function to alternating jumps on increasingly short intervals. The \(K_2\) energy can diverge. The sign of the mixed form is valid whenever the form exists. Lipschitz transformations avoid the immediate problem.

### 1.4 Convexity in the incoming-ray data

**File:** `CONVEX_PROOF_2.md` §6.

**Verdict: correct, with an essential restriction on the independent variable.**

Let

\[
H(r)=\frac{d(r\phi)}{dr},\qquad
\Theta(r)=H(r)-\frac1r\int_0^rH(t)\,dt
\]

on the incoming ray. Then \(\Theta=\zeta\). Define

\[
A(r)=\int_0^r\Theta(t)^2\frac{dt}{t},
\qquad G(r)=e^{A(r)}.
\]

The mass equation along this ray is

\[
(rN)'=1-N\Theta^2.
\]

Therefore

\[
(rNG)'=G,\qquad
N(V)G(V)=\frac1V\int_0^VG(r)\,dr.
\]

Combining this with §1.2 gives

\[
\boxed{
e^{K(V)}=\frac1V\int_0^V
\exp\left(\int_0^r\Theta(t)^2\frac{dt}{t}\right)dr.
}
\]

Every \(A(r)\) is convex quadratic in \(H\). Hölder's inequality proves convexity of the logarithm of this mean. More explicitly, with exponential weights normalized to a probability measure,

\[
D^2K[\delta H,\delta H]
=
\left\langle
2\int_0^r\frac{(\delta\Theta)^2}{t}\,dt
\right\rangle
+\operatorname{Var}(\delta A)\geq0.
\]

The obstacle is the nonlinear map \(\mathcal S:h_0\mapsto H\). Reflection of a regular triangle, with the necessary area-radius relabeling, gives an involution. It does not give an affine map. If \(K=\mathcal G\circ\mathcal S\), the missing inequality is

\[
D^2K[f,f]
=
D^2\mathcal G[D\mathcal S f,D\mathcal S f]
+D\mathcal G[D^2\mathcal S[f,f]].
\]

The second term has no established sign. The identity \(\mathcal S^2=I\) does not eliminate it.

The claim in §11.3 about the scope of the focusing identity also needs qualification. The null Raychaudhuri equation itself requires the corresponding null-null stress component. Vanishing mixed stress is relevant to other parts of the special reduction used here.

### 1.5 The implication from convexity of \(\sqrt S\)

**File:** `ATOMS.md` §4.2.

**Verdict: correct.**

At fixed labels,

\[
S(y,V)=V-y-r(y,V)=\int_y^V W(y,w)\,dw\geq0.
\]

If \(\sqrt S\) is convex in the initial data, then \(S\) is convex by composition with the increasing convex square on the nonnegative half-line. Hence \(r\) is concave.

For fixed \(V\),

\[
\lim_{y\uparrow V}\frac{r(y,V)}{V-y}
=\lambda(V,V).
\]

Taking this limit in the concavity inequality shows that the arrival value of \(\lambda\) is concave. Since \(-\log x\) is decreasing and convex on \(x>0\), \(K(V)\) is convex.

The same argument gives convexity of \(\sqrt{W(V)}\). It also gives convexity of \(\sqrt{K(V)}\) by composition with

\[
f(n)=\sqrt{-\log(1-n^2)},\qquad 0\leq n<1.
\]

The required sign follows from

\[
(1+n^2)[-\log(1-n^2)]\geq n^2.
\]

For radial amplitude variations, convexity of \(\sqrt W\) and \(W(0)=0\) imply that \(W(s)/s^2\) is nondecreasing.

One must take the limit at the vertex. Differentiating a concavity inequality in \(V\) at an interior point would be invalid. The subsequent interior-label counterexample does not refute the implication in this section.

### 1.6 Convexity of \(K\) and convexity of the regular-data set

**Files:** `PAIRING.md` §7.2, `REVIEW_PAIRING.md` §3.6.3, `CONVEX_PROOF.md` §8.2.

**Verdict: the conditional result is valid, given the appropriate extension and local existence theorems.**

Let \(D_R\) be the set of data for which all rays through \(R\) arrive regularly. Suppose the following hold.

1. Local existence and continuation are open properties in the data topology.
2. A finite first failure cannot occur with uniformly bounded \(K\) on the preceding regular triangle, under the other hypotheses of the extension theorem.
3. On every regular prefix, the second variation of the arrival value \(K(V;\cdot)\) is nonnegative along every regular data segment.

Take \(h_0,h_1\in D_R\), and let \(h_t=(1-t)h_0+th_1\). Local existence gives a common initial prefix for the compact family \(0\leq t\leq1\).

On any common regular prefix,

\[
K(V;h_t)\leq(1-t)K(V;h_0)+tK(V;h_1).
\]

The right side is uniformly bounded for \(V\leq R\). Since \(K_y\geq0\), this bounds the entire common regular triangle for every \(t\).

If the supremum of common prefixes were less than \(R\), any member failing there could be extended by hypothesis 2. The remaining members are regular there already. Openness and compactness in \(t\) give a larger common prefix, a contradiction.

This proves convexity of \(D_R\) under the full local Hessian assumption. A version restricted to the component containing zero requires keeping the continuation inside that component.

There is no circularity if hypothesis 3 is genuinely a local differential inequality. A formulation that assumes convexity as a function on an already convex global domain would be circular.

The Minkowski functional

\[
p_R(h)=\inf\{a>0:h/a\in D_R\}
\]

is then a continuous seminorm, using sign symmetry and a ball about zero. Finiteness of the threshold in every nonconstant direction needs an additional argument. Strict positivity of a focusing quantity at one amplitude alone does not establish that the quantity reaches its limiting value at finite amplitude.

### 1.7 The null-dust theorem

**File:** `CONVEX_PROOF.md` §3.2.

**Verdict: correct for its stated Vaidya-type problem.**

Write

\[
r_v=F(r,\alpha)=\frac12\left(1-\frac{\alpha^2}{r}\right),
\qquad
\alpha(v)=\|a\|_{L^2[v_0,v]}.
\]

The quadratic-over-linear function is jointly convex on \(r>0\), as follows from

\[
\frac{\alpha^2}{r}=\sup_{\xi\in\mathbb R}
(2\xi\alpha-\xi^2r).
\]

Thus \(F\) is jointly concave, increasing in \(r\), and decreasing in nonnegative \(\alpha\).

For interpolated amplitude \(a_t\), the triangle inequality gives

\[
\alpha_t\leq(1-t)\alpha_0+t\alpha_1.
\]

Set \(b=(1-t)r_0+tr_1\). Then

\[
b_v\leq F(b,\alpha_t).
\]

Scalar comparison yields \(r_t\geq b\). The same inequalities, applied to the right-hand side once more, give

\[
(r_t)_v\geq(1-t)(r_0)_v+t(r_1)_v.
\]

Positivity of the endpoint derivatives ensures continuation in the required region. Convexity of the negative logarithm of the normalized expansion follows.

This theorem uses a prescribed cumulative incoming mass and a fixed advanced coordinate. The scalar field has a dynamically determined mass flux, reflection through the center, and an evolving coordinate conversion. None of those features is encoded by the dust comparison.

The proposed scalar-field generalization in §3.5 is conditional. Starting a comparison at \(r=0\) requires control of the singular ODE coefficient, or an argument starting at positive radius and passing to the limit. In addition, numerical failure of concavity of \(b/b(0,v)\) is not literally failure of concavity of \(b\).

### 1.8 Convexity and extension permit a naked interval

**Files:** `SHARP.md` §3.6, `ANALYTIC.md` §5.1.

**Verdict: correct as a logical counterexample.**

For \(s>0\), set \(v_*(s)=1/s\), and on \(y\leq V\), \(y<1/s\), put

\[
F(y,V;s)=1-\frac{s^2y^3}{V}.
\]

Then

\[
K=-\log F,\qquad
r=V-y-s^2y^3\log(V/y).
\]

The stated properties follow directly:

- \(F>0\) throughout the specified regular domain.
- \(F\) is concave in \(s\).
- \(W/s^2=y^3/V\) is constant in \(s\).
- \(K_y\geq0\).
- At \(V=v_*(s)\), \(K\) diverges as \(y\uparrow V\).
- No positive-radius sphere in the domain has \(F=0\).

Thus the abstract assumptions permit every amplitude above \(1/R\) to be classified as a naked candidate.

This example is excluded by additional field-equation information. In particular, for a regular scalar-field center,

\[
K_y(y,V)=O(V-y)
\]

at fixed regular \(y\). The example has \(F_y(y,y)=-3s^2y\), which violates this center condition.

The logical conclusion in both reports stands. A proof of sharp transition needs extra dynamical information.

### 1.9 A false global concavity assumption at interior labels

**Files:** `ATOMS.md` §3.1, `SHARP.md` §2.3 assumption (C), `ANALYTIC.md` §7.

**Verdict: (C), as stated in `SHARP.md`, is false.**

This deserves more prominence in the later reports. The first-cone construction gives an analytic counterexample independent of the numerical experiment.

Choose smooth incoming initial-cone derivatives

\[
\theta_0=x f_1+z f_2
\]

with disjoint supports, the first near radius \(\epsilon V\), the second immediately below \(V\), normalized by

\[
\int f_i^2\,\frac{dr}{r}=1.
\]

They correspond to actual smooth Bondi data through

\[
h_0(r)=\theta_0(r)+\int_0^r\theta_0(t)\frac{dt}{t}.
\]

The map from \((x,z)\) to these data is linear.

In the limit of narrow pulses, followed by \(\epsilon\to0\),

\[
V K_y(0,V)\longrightarrow
f(x,z)=e^{x^2}(e^{z^2}-1).
\]

For small nonzero \(z\),

\[
\det D^2f
=4e^{2x^2}z^2(1-2x^2)+O(z^4).
\]

This is negative for \(x^2>1/2\). A strict midpoint violation persists for sufficiently narrow smooth pulses. Regular local evolution then gives

\[
K(y,V)=yK_y(0,V)+o(y)
\]

and consequently

\[
F(y,V)=1-yK_y(0,V)+o(y).
\]

The desired concavity of \(F\) fails for sufficiently small positive \(y\). A compact, short data segment has a common regular region there.

The counterexample requires no assertion that every member disperses up to \(V\). Assumption (C) concerns the regular interior domain in §2.3, which these solutions satisfy.

Three questions remain distinct.

- Convexity of arrival \(K(V)\) in all data directions remains open.
- Concavity of interior \(F(y,V;s)\) along radial amplitude lines remains open.
- Concavity of interior \(F(y,V;h)\) in all initial-data directions is false.

The Gaussian-measure theorem relying on the third statement has no demonstrated application to the equations.

### 1.10 The long second-variation proof

**File:** `CONVEX_PROOF.md` §§1.3–1.6, 4–6.

**Verdict: the algebraic decomposition appears substantially correct for smooth solutions. The estimates labeled PROVED in §§5.2, 5.8, 6.1–6.3 are not established by the supplied argument.**

The moving-center terms in (4.5) are important. The cancellation obtained by differentiating \(r(\tau,c_t)=0\) is consistent with the formulas. The decomposition into a positive main term, a square, and an indefinite error is credible.

I find the following specific failures in the estimates.

**1.10.1 The first-variation approximation in §5.8 is false in its stated pointwise form.**

The exact equation for \(\alpha=\delta h\) is

\[
\alpha_\tau=K_\tau\alpha+\kappa_\tau\theta-K_\tau\dot\phi.
\]

Consequently,

\[
\alpha(\tau,w)
=e^{K(\tau,w)}\delta(w)
+e^{K(\tau,w)}
\int_0^\tau e^{-K}
(\kappa_\tau\theta-K_\tau\dot\phi)\,dt.
\]

The report replaces the direct term in \(\alpha-\delta\) by \(K\delta\), with the remaining terms bounded by \(O(q^2\widehat D)\).

This loses

\[
(e^K-1-K)\delta(w).
\]

A weighted integral norm \(\widehat D\) cannot bound this term pointwise. Fix a regular interior point with \(K>0\), and take smooth unit-height perturbations concentrating there. Their integral norm tends to zero, while the omitted multiplier at the peak remains nonzero.

The exact factor \(e^K-1\) could plausibly be retained throughout the oscillation argument. The proof as written cannot make the stated replacement.

**1.10.2 The operator estimates in §§5.5–5.7 are incomplete.**

The claimed pointwise factors involving \(r/\rho\) require either an additional comparison for \(p\) or explicit use of comparability constants. Several source terms \(e_1,e_2\) are described by examples rather than a full inequality.

In particular, differentiating \(K_\tau=pA\) gives both \(p\dot A\) and \(A\dot p\). The latter is nonlocal. The source estimates need to show explicitly how its weighted integral is controlled.

The large-data closure in §5.7 asserts that every return to the unknown gains a small factor, then changes the unknown from \(\chi_\tau\) to \(\ddot A\) to avoid an offending term. No resulting operator system and norm estimate are provided. Small support of the near-center integration region alone does not establish small operator norm for a singular kernel.

**1.10.3 Regularity requires a separate argument.**

Analytic dependence at fixed \((y,v)\) does not automatically justify twice differentiating a data-dependent change of coordinates in \(C^1\). A smooth approximation argument with estimates uniform in the higher derivatives would address this.

**1.10.4 The last-ray conclusion in §6.2 is plausible, with a weaker intermediate error.**

An estimate

\[
\|e\|^2\leq C\epsilon N^2
\]

gives a cross term of size \(O(\sqrt\epsilon\,N^2)\) by Cauchy–Schwarz. It does not give \(O(\epsilon N^2)\) without further cancellation. The weaker error would suffice for convergence of the ratio.

**1.10.5 The localization conclusion in §6.3 is stronger than the proved inequality.**

An inequality \(N^2\leq C\widehat D^2\) for a negative direction does not automatically imply the claimed quantitative share of its norm on an earlier fixed interval. A localization estimate for the two norms is needed.

I would retain the small-slope convexity and last-ray positivity theorems as conjectures pending a rewritten proof. The separate small-slope amplitude theorem in `CONVEX_PROOF_2.md` has a different, more limited conclusion.

### 1.11 The autonomous-flow proof

**File:** `CONVEX_PROOF_2.md` §§3–7, 12.

**Verdict: mostly credible, with several qualifications.**

The Duhamel formulas in §§3.2–3.3 should first be derived with a finite terminal time \(T\). Differentiating the remaining value \(K(h(T))\) produces terminal terms. The infinite-time identity requires their convergence to zero. Smoothness at the endpoint of a regular triangle should give exponential decay of the nonconstant part of the rescaled data and its variations. That argument should be supplied.

I found no decisive arithmetic contradiction in the explicit small-slope estimates of §4. They establish a restricted amplitude-ordering result, subject to this terminal-limit justification. They do not establish arbitrary-direction convexity or (E).

The kernel normalization in §12.1 needs attention. Differentiating

\[
\frac14\iint J(h-h')^2
\]

and using symmetry gives gradient \(\int J(h-h')\,dw'\), without an additional factor \(1/2\).

The mass-exponent deduction in §7 requires the scaling law for the particular initial label or threshold quantity entering the convexity argument. A physical length scaling like \(|s-s_*|^\gamma\) can correspond to a label displacement scaling like \(|s-s_*|^{\gamma(1-\bar a)}\). The mass law alone does not identify these exponents.

### 1.12 Extension and maximum-redshift claims

**Files:** `SCAN.md` §5.5.3, `REDSHIFT.md` §3.5.1, `REVIEW_SCAN.md` §3.6.3.

**Verdict: the assertion that finite maximum redshift excludes trapping is unproved and the stated proof fails.**

The lower bound involving \((R-r)/(R\mathcal R)\) is derived in the regular Bondi domain preceding the first marginal sphere. It cannot be used to continue that domain across its boundary.

The outgoing null constraint controls the outward variation of \(\lambda/\Omega^2\). At the first marginal sphere it is possible for \(\lambda\) to vanish while \(\bar g=-2r_u\) remains finite. The Bondi area-radius coordinate then degenerates. The proof has no estimate for what happens beyond that degeneration.

`REVIEW_SCAN.md` correctly identifies this defect. Its consequence also invalidates the unconditional use of the contrapositive in `REDSHIFT.md`.

For §3.5.2 of `REDSHIFT.md`, the Fatou argument at a positive radius \(r_0\) requires that the cones actually reach that radius within the specified domain as the singular time is approached. The self-similar or periodic conclusion also requires a nontrivial limiting outgoing cone. Interior echoing alone does not supply all these hypotheses.

### 1.13 Near-arrival signs

**File:** `RATIO.md` §5.1.

For \(d=v-y\), regularity gives

\[
r=C(y)d+o(d),\qquad
\theta=\frac12h_v(y,y)d+o(d).
\]

Substitution gives

\[
K_y(y,v)=\frac{h_v(y,y)^2}{12}d+o(d).
\]

The coefficient is correct. The claim that the sign of the amplitude derivative is exactly the sign of the differentiated coefficient needs two qualifications. One must differentiate the remainder with control, and the differentiated leading coefficient must be nonzero. When it vanishes, higher-order terms decide the sign.

The decomposition into positive and negative contributions should also distinguish the positive and negative parts of \(\kappa_y\) from variations of the positive and negative parts of other quantities.

### 1.14 Sharp-transition theorems

**File:** `SHARP.md` §§2–6.

**Verdict: the density arguments are substantially valid under their full assumptions. Several summaries overstate those assumptions or their consequences.**

Theorem 1 uses two properties of (E). The differential inequality where \(F>0\) is one. Persistence of the zero or trapped region as amplitude increases is another. The latter is built into §2.3. It needs proof if the intended input is only \(sK_s\geq2(e^K-1)\) on regular solutions.

For the measure-zero argument, at a differentiability point of the monotone \(v_*(s)\), choose intervals of length \((V-y_j)/c\) to the right of \(s_0\). The hypotheses imply that all except an initial interval of relative size tending to zero are trapped. This proves the desired failure of density. The argument is sound with these explicit intervals.

Theorem 2 uses radial concavity of \(F\) in addition to (E). This requirement must be retained in the summary and the research checklist. A growing mode by itself does not prove

\[
\sup_{y<V}(V-y)\kappa(y,V;s_0)=\infty.
\]

One needs nonzero projection, a growth rate relative to the translation, and control of the observable \(\kappa\).

Theorem 3 is a valid conditional disintegration argument on an appropriate separable space with a full-support Gaussian measure and measurable exceptional set. Its assumption (C) is false by §1.9.

Theorem 4 is valid convex geometry. Its application to a truncated domain excludes tangency to a manifold avoiding that truncated dispersing domain. A perturbation may move the singular ray. Such a moving-ray family need not avoid the truncated domain.

Theorem 5 assumes much of the desired nonlinear conclusion. If the entire naked set locally equals a hypersurface and the complementary open outcomes exhaust the two connected sides, the conclusion follows. A count of one unstable linear mode supplies neither that identification nor the nonlinear outcome classification. Conversely, three growing modes at one solution do not alone prove that the full naked set cannot locally be a hypersurface.

**Theorem §5.1 is too strong as written.** Continuity excludes satisfying a strict trapped-surface criterion by arbitrarily small amplitude changes on a fixed compact family of annuli with a uniform strict margin. It does not exclude approach to equality, degenerating annuli, or a changing cone or scale.

There is also a citation problem. The local copy of Christodoulou's 1999 paper, pp. 192–193, states the earlier criterion with

\[
\eta=\frac{2(m_2-m_1)}{r_2},\qquad
\delta=\frac{r_2}{r_1}-1\leq c_0\leq1/e,
\qquad
\eta>c_1\delta\log(1/\delta).
\]

The explicit expression in `SHARP.md` combines this normalization with a different An–Lim statement. `PRIOR_WORK_3.md` §4.1 already records differences between the criteria. An explicit numerical comparison needs a single theorem with consistent hypotheses and constants.

### 1.15 Analytic dependence

**File:** `ANALYTIC.md` §§2–7.

**Verdict: local analytic dependence is credible. Its proposed global consequences need restrictions.**

The Volterra argument of §2.2 handles the center by subtracting the appropriate average. The underlying integral operators act continuously on the chosen \(C^k\) spaces. On a compact regular triangle the nonlinear operations have a complex neighborhood on which the denominators stay separated from zero. I find no circularity in this argument.

Analytic continuation through a marginal sphere at positive radius in regular double-null coordinates is also locally reasonable. The physical \(\lambda\) can continue with either sign. The clipped quantity \(F\) of `SHARP.md`, defined as zero after a previous failure, is generally not analytic.

Specific issues follow.

- **§2.4.1.** Failure of the physical solution at \(s_y\) does not by itself bound the radius of a scalar Taylor series of an individual observable. For the full solution in a norm controlling all labels, an extension-theorem blowup argument can provide the bound. For an individual \(K(y,y)\), a jump in the first-failure label can obstruct the argument.
- **§2.4.2.** The assertion that analytic dependence of \(h(\rho\,\cdot)\) implies analyticity of \(h\) at the origin is false. Take \(h(x)=e^{-1/x}\) for \(x>0\), extended by zero at \(0\). The map \(\rho\mapsto e^{-1/(\rho x)}\) is holomorphic into \(C^k\) near positive \(\rho\), although \(h\) is flat and nonanalytic at zero. A nonanalytic point at a positive radius is a different matter.
- **§4.1.** Pringsheim's theorem works given positivity of every coefficient. Thirty coefficients do not establish its hypothesis. At the first singular ray, divergence establishes a singularity of \(K\). The corresponding \(W\) can be entire, as the polynomial counterexample illustrates.
- **§6.2(i).** Under the stated separation and convexity hypotheses, a sequence of naked amplitudes approaching from the dispersing side already contradicts the open inward cone. The distinction between containment and equality of manifolds needs to be made specifically for the other side or for moving singular rays.
- **§6.4.** Hyperbolicity modulo symmetries requires a slice or quotient and a stable-manifold theorem in the appropriate spaces. The assertion that every datum on the local stable manifold produces a naked singularity is an additional global outcome assumption. A local analytic coefficient might also vanish identically on the amplitude curve unless this possibility is excluded.
- **§7.2.** From the supremum defining \(P(y)\), one must choose a maximizing or sufficiently near-maximizing \(V'\) for each \(y\). The displayed conclusion does not hold for arbitrary fixed \(V'\). With strict slack the proof is repairable.

The identity-theorem argument in §6.1 is correct. Its hypothesis that the entire exceptional set is locally an analytic zero set is the difficult missing assertion.

### 1.16 The nonspherical and other-model claims

**Files:** `SHARP.md` §§7–15, `STAR4.md` §§3–4, 9, `PROPERTIES.md`.

The first-cone comparison through the Riccati equation is valid with fixed affine normalization and prescribed free focusing data. The maximum-principle exclusion of closed trapped surfaces by a foliation with strictly positive outgoing expansion in `STAR4.md` §3.2 is also valid under its geometric hypotheses.

I found several overextensions.

- `SHARP.md` §15.4.1 uses ratios involving \(P(R)=R-\Delta R+|\nabla R|^2/R\). This expression can change sign or vanish. Dividing by it and taking a minimum is invalid without restrictions. A threshold can instead be defined as a supremum over feasible strict inequalities.
- `SHARP.md` §9.2 proves a statement about vanishing area in the plane-wave model. Vanishing area alone does not prove a curvature singularity. Sections of a null shell and arbitrary closed trapped surfaces in its development also require distinct conclusions.
- `STAR4.md` §3.3.7 needs fixed normalization, comparable affine parameters, and ordered initial expansions on the later cones. Monotonicity of the shear source alone is insufficient.
- `STAR4.md` §§3.4.5 and 9.2 do not justify the uniform regularity of the deformed foliation needed for the claimed converse threshold. Short-pulse transversal derivatives can grow like inverse powers of pulse width. A uniform \(C^3\) metric bound cannot simply be presumed. The construction must remain within the region covered by the estimates, including the cutoff radii and the small-amplitude endpoint.
- `STAR4.md` §3.6 requires uniform derivative estimates on a neighborhood of the deformed sections, with enough norm slack for the proposed deformation. The conditional argument does not establish such estimates.
- `PROPERTIES.md` makes comparisons across fluids, scalar fields, and other matter models. The fluid sign arguments require positive density and the indicated parameter range. The static examples need their nonvacuum hypotheses. Numerical absence of growing modes in a fluid example supplies no theorem about the scalar-field spectrum.

These issues do not decide the spherical scalar-field conjecture.

### 1.17 Weak echoing interiors and their linearization

**Files:** `ECHOING.md` §§1–3, 5–6, `ECHOING2.md` §§2–6, `REVIEW_THREE.md`.

**Verdict: there is a plausible weak-amplitude instability argument for a restricted class. The PROVED label on several intermediate statements exceeds what is written.**

**1.17.1 Error estimates on an infinite spatial interval.**

`ECHOING.md` §§2.5–2.8 uses weak-field expansions on \(0\leq\xi<\infty\). A uniform \(O(\epsilon^3)\) error cannot automatically be integrated against a bounded perturbation over this interval in the quadratic pairing \(Q\). One needs an integrable estimate, for instance a bound by

\[
C\epsilon^3(1+\xi)^m e^{-\xi}
\]

for the relevant differentiated combination. The characteristic estimates suggest such a repair. It is absent from the stated argument.

The shift control identified in `REVIEW_THREE.md` §3.1 is necessary. Estimating the shift by elapsed time times a uniform speed error gives a secular error.

The estimate in `ECHOING.md` §2.8 also needs a lower bound on mean focusing to turn an additive \(O(\epsilon^4)\) error into a relative \(O(\epsilon^2)\) error. The window assumptions in `UNIFORM.md` can supply such a lower bound in a restricted class.

**1.17.2 Existence and drift.**

The contraction space must be complete. A Lipschitz closed ball followed by a regularity argument is a possible repair to the \(C^1\) formulation. A general periodic central derivative does not imply a periodic central scalar field. Zero drift follows from alternation or an independently imposed mean condition.

The exterior gluing argument in `REVIEW_THREE.md` §4 therefore applies only after its additional hypotheses have been proved. The cited exterior theorem and all the matching regularity conditions were not independently checked.

**1.17.3 Spectral continuation.**

The amendments in `REVIEW_THREE.md` §2, including a uniform gap from \(\langle a\rangle=1\), control of ray escape, and a fixed weight exponent smaller than the gap, are genuine additional hypotheses.

An estimate on the complementary block of a linear operator does not bound its quotient dynamics when the preferred growing line leaks into the complement. One needs an invariant graph, an invariant quotient, or a direct estimate for the second exterior power.

The weak-end argument also needs window lengths compatible with its error estimates. An arbitrarily long period cannot automatically be inserted into a perturbative expansion valid on a shorter interval.

**1.17.4 A false density assertion in `REVIEW_THREE.md` §2.7.**

The common kernel of the two moment conditions used there is not dense in the claimed weighted space \(Y\).

Indeed, let \(x=1-e^{-\xi}\). If both

\[
\int W\,d\xi=0,\qquad
\int xW\,d\xi=0,
\]

then

\[
\int e^{-\xi}W\,d\xi=0.
\]

The last functional is continuous on \(Y\) for \(\delta<1\), since

\[
\left|\int e^{-\xi}W\,d\xi\right|
\leq \frac{\|W\|_Y}{1-\delta}.
\]

Its kernel is a proper closed subspace. Moving correcting bumps arbitrarily far out cannot enforce both constraints while approximating arbitrary elements of \(Y\).

A possible repair is to enforce only the required weighted moment and use the constant scalar-field freedom to arrange vanishing near the cone. The precise reconstruction of \(\delta h,\delta\phi\) must be checked.

**1.17.5 Symmetry rates.**

`ECHOING2.md` §2.3 and `REVIEW_THREE.md` §3.2 distinguish changes of reference ray from time translations, but their identification with physical perturbations needs greater care.

A change of similarity coordinates includes both time and spatial derivatives of the background. In the relevant normalization the variation contains a combination proportional to

\[
\frac{\lambda}{r_C}(h_t+xh_x).
\]

Using only \(xh_x\) loses a term. A translation at fixed physical radius and a shift in the initial ray label need not have the same exponent. Bounded periodic changes of the time origin preserve exponential rates, while data-dependent changes of the reference ray can change the observable being measured.

**1.17.6 Further sign and mode assertions.**

- `ECHOING.md` §5.2.1 needs a non-strict discriminant inequality for existence of a non-strict invariant cone. The example \(g=3,p=1,\tau=\sigma=1,\kappa=1\) gives equality and an invariant cone. Actual exponential growth also requires growth of the product of the lower expansion factors.
- The sign arguments in `ECHOING2.md` §4.1 require control of the entire nonlocal response to a bump. Parity alone cannot provide that control.
- An alternating function need not have a simple zero. Assertions about a simple pole or crossing in `ECHOING.md` §6 and `ECHOING2.md` §4.2 need a nondegeneracy hypothesis.
- Independent trace prescriptions in `ECHOING2.md` §5.3 must satisfy the characteristic constraints.
- A finite sign crossing, as used in §§6.1–6.4, does not establish nonzero first derivative. The scalar function \(s^3\) is the elementary obstruction. A neutral linear direction also need not integrate to a family of exact solutions.

### 1.18 Uniform transfer and weighted spaces

**File:** `UNIFORM.md` §§2–5.

**Verdict: the abstract upper-semicontinuity principle is valid. Some of its stated applications are unproved, and one advertised counterexample uses an inconsistent norm.**

**1.18.1 The slow-period argument in §5.1 fails for fixed \(Y\).**

The space is defined by

\[
\|f\|_Y=\sup_{\xi\geq0} e^{-\delta\xi}|f(\xi)|,\qquad \delta>0.
\]

Already in flat space the translation \(f(\xi)\mapsto f(\xi+t)\) has norm \(e^{\delta t}\). This follows by choosing a bump far out on the half-line.

For the asymptotic transport in the report, the corresponding essential growth rate contains

\[
\bar a+\delta(1-\bar a).
\]

It cannot tend to zero as \(\bar a\to0\) with fixed \(\delta>0\). The claim that the top rate in this fixed \(Y\) equals \(2\bar a(1+O(\epsilon^2))\to0\) is therefore false in that formulation.

One can investigate a family of weights satisfying \(\delta=o(\epsilon^2)\), or a bounded perturbation norm. That changes the statement about uniformity over a single Banach space.

**1.18.2 The compact-operator argument in §3.3.3 needs derivative control.**

Uniform convergence \(j_n\to I\) of homeomorphisms does not imply convergence in \(L^1\) of the pushed-forward densities. For example,

\[
j_n(x)=x+\frac{\sin(nx)}{2n}
\]

converges uniformly to the identity, while its Jacobian retains order-one oscillations. Uniform bounds and convergence of the ray-map derivatives, or an equivalent change-of-variable estimate, are needed.

**1.18.3 The closing argument in §3.4 is incomplete.**

The discussion of the stitched periodic central field sketches a backward stability argument for the infinite characteristic tail. It needs a uniform bootstrap ensuring existence before using estimates that presume existence up to the limiting cone. The comparison across each seam and the uniform control of the integral of \(a\) need explicit bounds.

There is also a compactness issue. A closed bound on four classical derivatives is not automatically inherited by a limit taken only in \(C^3\). A formulation with an appropriate weak derivative or Lipschitz highest derivative would avoid this.

The invariant measure and time parameter need consistent use. Where \(dt/dU=\nu/R\), averages in \(U\) and \(t\) cannot be interchanged without the corresponding weight.

**1.18.4 The transfer inequality itself is correct conditionally.**

If the cocycle is well defined, the fixed-time logarithmic norm is continuous with the required integrability, and the periodic orbit measures converge, then

\[
\limsup_k r_{P_k}
\leq
\inf_{\tau>0}\frac1\tau
\int\log\|\Phi_\omega(\tau)\|\,dm
=\Lambda(m).
\]

This does not yield the exponent of the original nonrecurrent solution. The matrix example in §4.4 correctly exhibits that obstruction for general cocycles.

The window theorem in §4.5 also needs a continuous bounded dual projection in the stated weighted space, a nonvanishing normalized axis, and a way of realizing a late-time growing vector by perturbing the original smooth data. Growth started at an arbitrarily late time does not automatically give the last property.

### 1.19 Determinants and the certified path

**File:** `REVIEW_CHAIN.md` §§3–6.

**Verdict: the repair of the determinant multiplicity argument is incomplete. The path certificate does not certify instability at the strong end.**

In §4.5 the proposed proof takes finite spatial rank \(M\) and differentiates an ordinary Fredholm determinant of \(1-\epsilon V_z\).

Finite spatial rank leaves an infinite-dimensional time variable. A Volterra integration operator on a finite interval has singular values of order \(1/n\). It is Hilbert–Schmidt and generally not trace class.

Thus the ordinary determinant and the diagonal trace differentiation invoked in the finite-rank step are not automatically defined. A choice of the one-sided kernel diagonal does not remedy this.

A possible proof should use a block operator on initial data and time-dependent forcing, with analytic Schur complements. One elimination produces the monodromy pencil, the other produces the regularized integral-operator pencil. A theorem on analytic equivalence and algebraic multiplicities would then be applicable. This argument has not been completed here.

The sign test also needs the comparison radius strictly outside the uncontrolled essential spectrum unless boundary resolvent estimates have been established. Equality at a quoted essential bound is insufficient by itself.

The correction for even repetitions in §5.3 is important. The sign after an even repetition involves the negative real multipliers as well as the positive ones.

I did not independently rerun the ball-arithmetic path certificate or audit every cell bound. Even accepting that certificate, it establishes existence and selected geometric bounds along a prescribed family. It does not check all the spectral continuation hypotheses, including the required separation and exclusion of loss of the growing mode.

The strong-end growth lemma remains open, as §6.4 of the review ultimately acknowledges.

## 2. Logical gaps in the censorship argument

### 2.1 The outcome sets need fixed definitions

At least four properties are called dispersal or its complement in different reports.

| Property | Meaning |
|---|---|
| \(D_R\) | All ingoing rays initially labeled through \(R\) reach a regular center |
| Global regularity | The maximal development remains regular in the relevant future domain |
| Physical dispersal | Appropriate decay or scattering and the desired asymptotic completeness |
| Numerical dispersal | The evolution reaches its stopping rule without triggering a collapse indicator |

These properties require separate equivalence theorems or explicit restrictions.

For a fixed cutoff, I would define \(B_R\) using a strictly trapped sphere at positive radius in the regular development before the first singular center. Then set

\[
N_R=X_R\setminus(D_R\cup B_R).
\]

The members of \(N_R\) are **naked candidates**. This definition does not establish that a singularity is globally visible from future null infinity.

For global smooth data, one needs an asymptotic class, a topology, and a statement explaining how these finite-radius events exhaust the possible failures of weak cosmic censorship.

### 2.2 Analytic dependence gives openness, with no threshold classification

The regular solution map can be analytic on every compact subset of the regular domain while the boundary of that domain is complicated.

Analyticity establishes neither a smooth threshold hypersurface nor analytic dependence of the first failing ray. Those quantities involve a supremum, a limiting process, and often a singular rescaling.

The analytic-flow counterexample in `ANALYTIC.md` §6.3 correctly isolates another difficulty. Exit from a hyperbolic neighborhood can depend on phase and produce infinitely many exceptional parameters accumulating at one parameter.

### 2.3 Two extension statements are being used

The campaign needs to distinguish the following.

**Triangle extension.** A suitable uniform bound on the preceding regular triangle prevents a first singularity.

**Last-ray extension.** If ray \(V\) is the first singular ray, then

\[
K(y,V)\longrightarrow\infty
\quad\text{as } y\uparrow V.
\]

The second statement concerns a particular terminal characteristic. It is stronger than the generic assertion that some norm on the preceding domain diverges.

The convexity bootstrap in §1.6 can use the first form. Several of the sharp-transition and rate arguments require the second.

The local notes in `papers/gemini/TWO_PREPRINTS.md` §2.3 describe a hierarchy involving an absolutely continuous continuation at the terminal ray, an additional proposition, and another extension theorem for \(C^1\) data. The hypotheses concerning the terminal characteristic and the available extension of the initial data need to be matched exactly. The quoted first theorem alone should not be treated as a smooth continuation theorem.

Proofs of those recent external extension results were **not checked**.

### 2.4 What amplitude ordering actually gives

Suppose throughout this subsection that the relevant extension theorem holds.

The arrival inequality

\[
K(V;s_1)\leq K(V;s_2),\qquad s_1<s_2
\]

on common regular prefixes gives the interval property for \(D_R\). One can also obtain it from the local differential inequality by applying it on each connected component of the regular amplitude set and excluding a positive lower endpoint through extension.

The stronger inequality is

\[
\boxed{
sK_s\geq2(e^K-1)
\iff sW_s\geq2W.
}
\]

It gives, for \(0<s<t<s_R\),

\[
W(V;s)\leq(s/t)^2W(V;t).
\]

Letting \(t\uparrow s_R\),

\[
K(V;s)\leq-\log\left(1-\frac{s^2}{s_R^2}\right).
\]

Taking \(s\downarrow0\) in the other direction gives

\[
W(V;s)\geq s^2K_2(V).
\]

These imply finite thresholds for nonconstant data on a nontrivial prefix, and strict decrease of the finite first-failure label under the relevant extension hypothesis.

They do not imply a trapped sphere on the other side of the endpoint.

### 2.5 Continuity of the threshold requires less than full convexity

There is a useful consequence of (E) which deserves emphasis.

Assume \(h_n\to h\) in a topology with local continuous dependence. Openness of \(D_R\) gives lower semicontinuity of \(s_R(h)\).

For upper semicontinuity, suppose along a subsequence

\[
s_R(h_n)>t>s>s_R(h).
\]

The preceding bound gives

\[
K(V;sh_n)\leq-\log(1-s^2/t^2)
\]

uniformly for \(V\leq R\). On every regular prefix of \(sh\), pass to the limit by continuous dependence. The uniform bound remains valid there, contradicting the assumed extension theorem at its first failure.

Hence \(s_R(h_n)\to s_R(h)\) at finite thresholds under these hypotheses. At infinite thresholds the appropriate conclusion follows from openness on every finite amplitude interval.

Full convexity of the dispersing set is unnecessary for this continuity argument.

There is a separate issue concerning \(s\mapsto v_*(s)\). Monotonicity and openness give the required right continuity. They do not exclude downward jumps from the left. The phrase in `SHARP.md` §3.2 that \(s_y\) is the value where ray \(y\) becomes the first singular ray presupposes that no label is skipped. It is safer to define \(s_y\) by the infimum used in `ANALYTIC.md`.

### 2.6 The missing step is nonlinear trapping

The route from ordering to sharp transition still needs an estimate comparing two events:

1. Loss of positive outgoing expansion at a positive-radius sphere.
2. Loss of the regular center required to construct the outgoing cone containing that sphere.

The polynomial counterexample shows that the second event can always occur first under the abstract assumptions.

Even a proof that every boundary point has trapped data immediately above it would require interpretation. It would exclude an initial naked interval on that line. It would not automatically exclude a later reappearance of naked data unless trapping persists, or the no-interval or isolation argument applies at every naked candidate.

For Baire genericity, a weaker conclusion would suffice. If every naked candidate has arbitrarily close trapped or regular data, and the exceptional set has the requisite closed or countable-union-of-closed-sets description, the desired category statement follows. A full one-sided interval of trapping is a stronger goal.

### 2.7 The label conventions are not interchangeable

Several numerical and formal claims concern distinct Hessians.

| Fixed quantities | Data-dependent motion involved |
|---|---|
| \(u,v\) | The outgoing cone's initial-ray label changes |
| \(y,v\) | The central proper time changes |
| \(r,V\) on an incoming ray | The cone label changes |
| \(V\) at arrival | Both physical coordinates approach a data-dependent vertex |
| Similarity coordinates | The singular time, scale, and often phase change |

For example, a second amplitude derivative after replacing \(y\) by \(y(s)\) contains cross terms involving \(K_{ys}\), \(K_{yy}\), and \(y''\). There is no sign-preserving coordinate-invariance principle here.

`PAIRING.md` §8.3, `ATOMS.md` §3, and `RATIO.md` §6.3 concern different failures of convexity. The later arguments should consistently state which one they need.

The actual meaning of “cone fixed on the initial cone” is particularly important. The outgoing cone \(y\) is constructed from the arrival of an initially labeled ingoing ray. It exists only while that center event exists.

### 2.8 Trapping and visibility

A trapped sphere supplies a strong geometric conclusion through the null energy condition and the global structure of the asymptotically flat spherical development. Turning this into the exact weak censorship statement requires the appropriate global theorem, including the hypotheses at infinity.

A trapped sphere found after a separate, earlier naked singularity would not establish censorship of that earlier event. The insistence on a sphere in the development before the first singular center is consequential.

The structural results cited in `LIT.md` can potentially supply the global implication once their data and causal hypotheses are matched. I did not independently check those full proofs.

### 2.9 Route 1 has additional missing implications

The desired assertion is that every smooth naked singularity has a growing physical linear perturbation.

The campaign has not established that every relevant singularity admits an echoing, asymptotically echoing, or sufficiently compact renormalized interior. Bounded similarity derivatives, recurrence, an escape gap, and a periodic approximation theorem are all substantive assumptions.

Even universal linear growth would leave at least five tasks.

1. Separate gauge, time translation, and reference-ray variations from physical growth.
2. Realize the growing direction by an admissible smooth perturbation of the original characteristic data.
3. Control nonlinear errors up to exit from the singular regime.
4. Identify the outcome after exit and exclude passage to another naked regime.
5. Obtain sufficient uniformity over all possible limiting interiors to prove the chosen genericity statement.

A positive Lyapunov exponent at almost every limiting interior does not by itself solve the second or third task for the original solution.

## 3. Numerical methodology

### 3.1 Independence of the discretizations

The campaign has more than a single implementation. `review_scan/dn.py` uses label coordinates, \(h,K\) as unknowns, integral reconstruction of the geometry, and a Heun step. This is a meaningful independent check of the other evolution schemes on regular domains.

The implementations still share the core equations, characteristic geometry, center reconstruction, and similar quadratures. Agreement between them does not bound a common error at a singular center.

A genuinely different comparison would evolve a regular double-null formulation directly in \(r,\Omega,\phi\), allowing the outgoing derivative to pass through zero.

### 3.2 A concrete defect in `review_scan/dn.py`

The center quadrature in lines 9–15 cannot resolve collapse in the last remaining cell.

When only the center and one outer point remain, the trapezoidal formula gives

\[
\bar g=\frac{1+g}{2},\qquad
\mu=1-\frac{\bar g}{g}
=\frac12-\frac1{2g}<\frac12.
\]

Thus the default \(\mu\geq0.995\) classifier cannot trigger in that cell, however large \(g\) becomes.

There is already an error in the leading weak-field center coefficient. For a locally linear datum of slope \(b\) at the initial cone and first-cell width \(\Delta\), the code gives

\[
K_y\simeq\frac{b^2\Delta}{8},
\]

while the continuum expansion gives

\[
K_y\simeq\frac{b^2\Delta}{12}.
\]

This is a 50 percent relative error in the first-cell coefficient. For a fixed smooth solution its absolute contribution may converge away. Near a critical solution whose active scale follows the grid, that argument is unavailable.

The code also checks the collapse criterion on the uncorrected current state, checks the predictor primarily for finiteness, and returns success after the final update without a comprehensive corrected-state validity check. Exponential underflow or overflow can create a misleading terminal classification.

### 3.3 The collapse classifier is not a theorem

A condition such as

\[
\max\mu>0.995
\]

is a numerical warning of strong focusing. It is not a verified trapped sphere, which requires the appropriate signed expansions at a regular positive-radius sphere.

The local implementations also disagree in their treatment of indeterminate results.

- The independent `dn.py` threshold example places every nonzero return code on the high-amplitude side.
- The pairing threshold implementation likewise treats numerical failures as high-side events in relevant searches.
- `scan/ev.py` declares success when at most four rays remain and treats its exceptional return differently in its bisection logic.
- Some gap searches exclude the terminal few cells.

Such differences are especially damaging when the question is whether there is a narrow unresolved interval between two outcomes.

Every run should have three separate outcome classes: verified regularity on the requested prefix, verified trapping, and unresolved. An unresolved result should never update a mathematical threshold bracket in either direction.

### 3.4 Threshold uncertainty can exceed the reported effect

The resolution shifts recorded in the scan, including changes of approximately \(3.14\times10^{-5}\) to \(8.2\times10^{-6}\) in one threshold comparison, exceed some of the claimed fine-scale separations.

A bisection tolerance of \(10^{-9}\) only locates the transition of a particular discrete classifier to that tolerance. It does not establish a continuum threshold to nine decimal places.

A useful error budget must separate

\[
\text{parameter search error},\quad
\text{spatial error},\quad
\text{time error},\quad
\text{classifier error},\quad
\text{roundoff}.
\]

### 3.5 Numerical differentiation near the threshold

A central finite difference for a second derivative has truncation and roundoff terms of the schematic form

\[
O(\Delta s^2\,\sup|K^{(4)}|)
+
O(\epsilon_{\rm mach}|K|/\Delta s^2).
\]

Near a singular threshold, the high derivatives can diverge much faster than \(K\). An apparently converged function value gives little assurance about the Hessian.

Differentiating the discrete evolution exactly improves the parameter derivative of that discrete system. It leaves the convergence question for the differentiated continuum equations.

Further complications arise from:

- amplitude-dependent grids and clustering centers,
- moving arrival indices,
- loss of resolution at the center,
- subtraction of large positive and negative contributions,
- selection of maxima or minimum eigenvalues after many tests.

The small residual in (E) is particularly delicate near zero amplitude because both sides agree at quadratic order. The first meaningful test is generally quartic.

### 3.6 Random tests and targeted tests

A sample of hundreds or thousands of regular, smooth, low-frequency profiles gives limited information about a universal functional inequality on an infinite-dimensional space.

The two-pulse Hessian counterexample in §1.9 illustrates the problem. Its mechanism requires separated concentrations of different strengths and a particular mixture of perturbation directions.

The next searches should deliberately include:

1. Multiple separated pulses with widely different radii and widths.
2. Narrow perturbations placed at the center and near the last incoming ray.
3. Logarithmically distributed scales and approximate scale invariance.
4. Directions minimizing a generalized Hessian eigenvalue relative to \(K_2\).
5. Directions orthogonal to the leading unstable mode.
6. Data close to cancellation of the signed terms in the exact variation formula.

A minimum ratio of \(2.006\) over sampled directions is evidence about the sample. It is not a stable lower bound of \(2\) on the continuum problem.

### 3.7 The last ray and series experiments

The most sensitive tests in `SHARP.md` already exhibit a sign reversal that moves with clustering and a group of near-terminal cells whose magnitudes do not converge. Those cells must remain unresolved.

The Taylor-series calculations in `ANALYTIC.md` use modest truncation orders and, in some implementations, grids or threshold estimates transferred between resolutions. The radius inferred from coefficient ratios is sensitive to competing complex singularities, logarithmic corrections, and endpoint interpolation.

In particular, I would not use the first 15–30 coefficients to assert positivity at all orders or identify a precise singular exponent.

Some tests also evaluate \(b(1-10^{-4})\) in place of the endpoint \(b\). Conclusions concerning the exact endpoint require a separate limiting argument.

### 3.8 Route 1 spectral numerics

The numerical constructions in `SECOND.md` and `THIRD.md` support investigations of additional echoing branches. They do not certify their existence or full spectra.

The difficult features are:

- nonanalytic branches at the cone,
- approximate boundary matching,
- dimension-dependent changes in regularity,
- unresolved modes near the rough transport spectrum,
- winding counts sensitive to contour resolution and determinant conditioning,
- finite-basis approximation of nonnormal operators.

The disagreement between some winding counts and resolved modes needs a quantitative explanation before interpreting the count as a theorem.

The harmonic surrogate used in the continuation campaign is a separate prescribed background. Certifying a path to that background does not certify a path to an exact smooth threshold solution without an error estimate connecting the two.

### 3.9 Numerical claims I would not rely on

I would not rely on the following as mathematical inputs.

- Absence of an interval of naked amplitudes in any scan.
- Ordering or concavity at the last unresolved cells.
- Universal positivity of the generalized Hessian.
- The numerical lower bound of \(2\) in (E).
- Positivity of all Taylor coefficients.
- Precise near-threshold growth rates obtained over only a few similarity periods.
- Universal mode counts on the higher echoing branches.
- A strong-end instability certificate inferred from an existence certificate for the background.

I would use converged regular-domain values, independent implementations of the variational equations, and reproducible strict sign violations as guides to subsequent proofs. Numerical evidence of a strict counterexample is generally more informative here than numerical absence of one.

## 4. Overclaims and unstated assumptions

### 4.1 Status of the literature

The reports sometimes move between “cited,” “proved from cited estimates,” and “proved” without carrying the dependency into the headline.

The two recent extension preprints are central dependencies. The local references include `arXiv:2610.20469` and `arXiv:2612.33501`. I did not independently verify their publication status or their complete proofs. `REDSHIFT.md` should not identify a theorem as published merely from the available preprint reference.

The same caution applies to claims relying on recently reported echoing solutions, external numerical repositories, and recent low-regularity or exterior existence theorems.

For each essential external result the campaign needs a dependency record containing its exact theorem statement, data space, gauge, endpoint assumptions, conclusion, and the local argument matching those assumptions.

### 4.2 Smoothness has several meanings here

The following are different regularity properties.

- Smooth characteristic data on the initial cone.
- Smoothness through the regular center.
- Smoothness at the limiting similarity cone.
- Smoothness of a rescaled limiting profile.
- Smoothness of a perturbation in a weighted spectral space.
- Smooth dependence of a global scattering or exit map.

A rough limiting interior can potentially arise as a limit of smooth evolutions if sufficiently high derivatives diverge. Conversely, a growing vector in a very weak space may fail to arise from admissible smooth initial data.

`SECOND.md` §2.6 gives a formal argument against one kind of nonanalytic limit using a bounded third derivative. The bound must be established uniformly for the actual evolving solution and in a neighborhood large enough to pass to the limit. A boundary ODE for the derivative at one point alone is insufficient.

### 4.3 The meaning of genericity is not fixed

The campaign discusses at least four possible conclusions:

| Conclusion | Required additional structure |
|---|---|
| Empty interior | A perturbation escaping the exceptional set near every exceptional datum |
| Nowhere density | Empty interior plus suitable closedness |
| Gaussian nullity | A specified separable space, measurable set, and suitable transverse directions |
| Christodoulou-type exceptional-set theorem | Explicit perturbation families satisfying the required uniqueness or transversality properties |

These conclusions are not interchangeable.

For a global residual-set theorem, a possible construction is to cover the bad data by countably many closed sets expressing first failure before a specified radius and absence of a trapped sphere in the relevant development. Showing each has empty interior would suffice. The definition must ensure the trapping event has the right causal relation to the first singularity.

### 4.4 The 1999 theorem does not automatically restrict to smooth data

The local copy of Christodoulou's 1999 paper makes the regularity of its exceptional perturbations important. The instability construction uses perturbations with a jump or with limited regularity, depending on the case.

An exceptional set that is small in a larger \(BV\)-type space may contain a relatively open subset of a smooth subspace. Density of smooth functions in a weaker topology is insufficient to transfer the theorem.

Approximating a rough perturbation smoothly is useful if trapping occurs with a verified strict margin on a regular compact domain, and if the approximation can be made arbitrarily small in the requested smooth topology. The second requirement is precisely what becomes difficult near a narrow perturbation.

### 4.5 Independent review is narrower than the campaign presents it

Several reviews independently reproduce algebra or reimplement finite-dimensional computations. Other passages accept a prior proof after introducing a repair whose own central estimate remains unproved.

Examples include the common-kernel density assertion, convergence of the changes of variables on weighted \(L^1\) densities, and the ordinary determinant used in the multiplicity repair.

A second review by itself does not remove any of these dependencies. The final theorem statements need to reflect the weakest unproved input.

## 5. Additional proof strategies

### 5.1 Compute and attack the first genuinely nonlinear coefficient of (E)

The weak-field kernel is quadratic. It cannot decide (E), since the proposed inequality is an equality at that order.

Write

\[
W(V;s)=s^2W_2(V)+s^4W_4(V)+O(s^6).
\]

Then

\[
sW_s-2W=2s^4W_4+O(s^6).
\]

A negative \(W_4\) for one smooth datum would disprove (E) arbitrarily close to zero.

There is a direct expression for this coefficient using the reflected-ray formulation. I did not find this particular reduction in the requested reports.

For the initial profile \(h\), write

\[
m(u,w)=\frac1{w-u}\int_u^w h(t)\,dt,
\]

and define

\[
q_2(u,w)=
\frac{\int_u^w(h(t)-m(u,w))^2dt}{(w-u)^2}.
\]

This is the leading coefficient of \(K_y\). Put \(d=V-r\), and let \(\psi=r\phi\) on the incoming ray at fixed area radius \(r\).

The equations \(r_{yv}=-\lambda K_y\) and \(\psi_{yv}=r_{yv}\phi\), integrated on the characteristic rectangle with opposite corners \((0,d)\) and \((d,V)\), give

\[
\psi(r;s)
=s\int_d^Vh(w)\,dw+s^3\psi_3(r)+O(s^5),
\]

with

\[
\boxed{
\psi_3(r)=
\int_0^d\int_d^V
q_2(u,w)\,[h(d)-m(u,w)]\,dw\,du.
}
\]

The \(h(d)\) term comes from the change of cone label required to keep \(r\) fixed. Omitting it changes the quartic problem.

Set

\[
H_1=h(V-r),\qquad H_3=\psi_3'(r),
\]

and let \(Z_i=H_i-r^{-1}\int_0^rH_i\). Define

\[
A_2(r)=\int_0^r Z_1^2\frac{dt}{t},
\qquad
A_4(r)=2\int_0^r Z_1Z_3\frac{dt}{t}.
\]

Expansion of the exact exponential mean gives

\[
\boxed{
W_4=\langle A_4\rangle+
\frac12\langle A_2^2\rangle-\langle A_2\rangle^2,
}
\]

where \(\langle\cdot\rangle\) denotes the uniform mean on \([0,V]\).

This isolates a single quartic functional of the original initial data, without solving a nonlinear PDE for each amplitude.

**First check.** Evaluate the expression exactly on low-degree polynomials and on piecewise polynomial two- and three-pulse data. Search for a negative direction of the quartic form, including optimization over width ratios. If all tests remain positive, look for a sum-of-squares representation after lifting the coefficients to products \(h_i h_j\), allowing identities that vanish on rank-one products.

A proof at fourth order would still leave the global inequality open. It would identify whether its first nonlinear mechanism has a genuine positive structure.

### 5.2 Use the incomplete-ray exponential identity

The incoming-ray mean also has a useful form before arrival.

Let \(r_e>0\) be the radius at the observed point, \(N_e=N(r_e)\), and

\[
G_e(r)=\exp\left(\int_{r_e}^r\zeta^2\frac{dt}{t}\right).
\]

The same mass equation and incoming constraint as in §1.4 yield

\[
\boxed{
e^{K(y,V)}
=
\frac{r_e}{V}
+\frac1{VN_e}\int_{r_e}^V G_e(r)\,dr.
}
\]

This formula makes the missing endpoint terms explicit.

Set \(L=e^K\). The desired inequality becomes

\[
sL_s\geq2L(L-1).
\]

The curvature of the exponential mean supplies positive terms. The motion of \(r_e\), the variation of \(N_e\), and the nonlinear response of the reflected field are the remaining terms.

**First check.** Differentiate this formula at fixed \((y,V)\) and substitute the linearized mass equation before estimating any individual term. Check whether the endpoint motion cancels the negative contributions found in `RATIO.md`. This would be a more targeted calculation than seeking convexity of an arbitrary local scalar quantity.

### 5.3 A verified trapping argument on logarithmic scales

The sharp-transition problem suggests a computer-assisted proof with a different target from the existing threshold scans.

For a candidate limiting solution, work in a regular double-null gauge and choose a family of shrinking spacetime rectangles indexed by similarity scale. Seek interval enclosures proving the following two facts.

1. At a lower amplitude endpoint, the center remains regular up to a chosen cone.
2. Over a neighboring amplitude interval, a positive-radius sphere has strictly negative outgoing expansion and strictly negative incoming expansion.

For a discretely self-similar limiting solution, it may suffice to cover a compact range of phases and use a quantitative return-map estimate to repeat the argument.

The natural scale comparison is the criterion in `ANALYTIC.md` §7.2,

\[
P(y)=
\sup_{V'\in[y,R]}
\frac{\kappa(y,V';s_0)(s_y-s_0)}{s_0}.
\]

A verified lower bound \(P>1\) on all sufficiently late scales would support sharp transition under the other hypotheses. A sequence of scales with \(P>1\) would already support a weaker empty-interior argument, provided the corresponding trapping intervals approach the datum.

**First check.** Establish a single rigorous bracket consisting of a regular center event and a strictly trapped sphere on opposite parameter sides, at a scale where both are resolved. Include the continuum truncation error. The existing \(\mu\)-cutoff computation cannot serve as that bracket.

This approach avoids demanding a complete spectral count before demonstrating a particular unstable outcome.

### 5.4 A critical-capacity approach to smooth genericity

There is a possible connection between convex dispersing sets, the scale-critical half-derivative norm mentioned in `PRIOR_WORK_3.md`, and Christodoulou's first instability condition.

I regard this as a research proposal. Its principal estimate is open.

Suppose the following two statements can be established in compatible data spaces:

1. Every truncated \(D_R\) is convex.
2. There is a scale-uniform small-data ball in a suitable homogeneous \(H^{1/2}\) norm.

The precise small-data assertion and its applicability to this characteristic norm need independent verification.

The gauge would then satisfy

\[
|p_R(g)-p_R(h)|
\leq p_R(g-h)
\leq C\|g-h\|_{\dot H^{1/2}},
\]

uniformly in the relevant prefixes.

Now suppose there were an open set of smooth naked candidates. Take a radial amplitude line through it, and choose an amplitude at which the monotone first-failure label is differentiable with finite derivative. Write \(V=v_*(h)\).

The gauge inequality, applied to prefixes close to \(V\), compares \(h+tf\) with amplitude changes of size \(O(|t|\|f\|_{\dot H^{1/2}})\). Provided the prefix gauges stay bounded below there, this gives

\[
|v_*(h+tf)-V|
=O(|t|\|f\|_{\dot H^{1/2}}).
\]

One can then align the singular ray by dilation. The resulting first-order perturbation differs from \(f\) by a multiple of \(rh'(r)\) whose coefficient is \(O(\|f\|_{\dot H^{1/2}})\).

The relevant capacity fact is that a point has zero critical \(H^{1/2}\) capacity in one dimension. There exist smooth logarithmic cutoff functions \(f_n\) with

\[
f_n(V)=1,\qquad
\|f_n\|_{\dot H^{1/2}}\to0,
\]

localized in shrinking neighborhoods of \(V\). The standard construction is the trace of a logarithmic cutoff on a half-annulus. Its Dirichlet energy is of order \(1/\log(b/a)\), where \(a\ll b\).

The first instability argument in the local 1999 paper requires, in the relevant exceptional case, an equality of the form

\[
\theta_0(V)=I_\infty.
\]

The left side has a point-evaluation contribution. Along the aligned \(f_n\) its first variation tends to one, since the averaging part and ray displacement can be made small.

If the right side had first variation tending to zero along the same sequence, an open set of naked candidates would be impossible.

**The missing estimate is precisely**

\[
D I_\infty[h](f_n^{\rm aligned})\longrightarrow0.
\]

There is a serious obstruction. The limiting integral may itself acquire a point-evaluation contribution through its infinite-time tail. Finite-time smoothing or weak convergence alone cannot exclude this.

**First check.** Write the derivative of the finite-time integral \(I(T)\) as an initial-data functional using the adjoint linearized equations. Determine whether its representing measures develop an atom at the singular label as \(T\to\infty\). Estimate the tail uniformly on logarithmic cutoffs.

This would address the regularity obstacle in the 1999 argument directly. The perturbations are smooth for every fixed \(n\), and the amplitude variation is taken to zero before sending \(n\) to infinity. No uniform \(C^k\) bound on the cutoff sequence is required for this open-set contradiction.

Even success would initially prove an empty-interior result. Reproducing Christodoulou's stronger exceptional-plane statement would require more.

### 5.5 A nonlinear alternative to counting modes

The route 1 campaign concentrates heavily on continuation of Floquet multipliers. For a fixed smooth echoing solution, another option is a quantitative graph transform on a phase-fixed Poincaré section.

The required objects would be:

- a rigorously enclosed return map on a neighborhood of the solution,
- a finite-dimensional expanding cone,
- a bound on the complementary dynamics,
- an estimate mapping genuine smooth initial-data perturbations into the expanding cone,
- validated exit neighborhoods leading to regularity and trapping.

This uses familiar invariant-cone and stable-manifold methods. It permits a nonlinear outcome theorem for one solution without proving a spectral statement for every rough periodic interpolation on a path from weak amplitude.

**First check.** Construct a projection removing the two relevant coordinate freedoms, and enclose the return map and its derivative over one or two periods for a small neighborhood of the numerical threshold solution. Test whether the cone inequalities close in a norm controlling smooth realizability. The existing truncated mode calculation is insufficient for this purpose.

## 6. Overall assessment

### 6.1 Results I regard as solid

Subject to the regularity and domain qualifications above:

- The null constraint, mass, incoming-ray, and weak-field variance identities.
- Convexity of \(K\) as a functional of the incoming-ray field in area-radius coordinates.
- The implication from convexity of \(\sqrt S\) to arrival concavity and ordering.
- The null-dust comparison theorem.
- Local analytic dependence on compact regular triangles.
- The conditional convexity bootstrap using a suitable extension theorem.
- The conditional amplitude-threshold and density arguments under their complete assumptions.
- The abstract counterexample permitting an interval of naked amplitudes.
- Failure of full data-space concavity of \(e^{-K}\) at interior labels.
- The distinction between exponents of limiting interiors and the exponent of the original evolution.

### 6.2 Results I consider plausible but unproved

- Global arrival amplitude ordering for smooth scalar-field data.
- The stronger arrival inequality (E).
- Small-slope convexity in all data directions.
- Positivity of the arrival Hessian on sufficiently late supported perturbations of any fixed regular solution.
- A physical growing mode for the particular smooth critical echoing solution.
- A sharp transition near that solution for transverse families in a suitable basin.
- The weak-amplitude instability theorem after completing the weighted estimates and specifying its perturbation space.

The numerical evidence does not justify assigning the same degree of confidence to their universal versions.

### 6.3 Results I consider doubtful or false

- Full interior-label data-space concavity, which has a direct counterexample.
- The claimed implication from bounded maximum \(\bar g\) to exclusion of a trapped sphere.
- The unrestricted common-kernel density assertion in `REVIEW_THREE.md`.
- The slow-period top-exponent conclusion in a fixed exponentially weighted \(Y\).
- The existing proof of the large-data second-variation estimate.
- A universal inference from one growing linear mode to sharp nonlinear transition.
- A genericity theorem for smooth data inferred directly from the 1999 result by approximation.
- The assertion that the currently certified path establishes strong-end instability.

### 6.4 The single most valuable next step

**Determine the sign of the quartic functional \(W_4\) in §5.1, beginning with an exact targeted counterexample search and proceeding to an analytic sign argument.**

This is a finite-order question about the actual scalar-field equations. It avoids singular evolution, uncertain trapping classification, and the recent extension-theorem dependencies. A negative example would eliminate the strongest amplitude conjecture near flat space and redirect the campaign immediately. A positive representation would identify a nonlinear cancellation that the existing variation and pairing arguments have not exposed.

The campaign has not established smooth-data weak cosmic censorship. The principal unresolved issue is the dynamical mechanism that forces a smooth perturbation of a singular solution to produce a regular or trapped outcome before the singular center removes the domain on which that outcome must be detected. Neither convexity nor linear instability, in the forms presently established, supplies that mechanism.
# Referee report on INTERIOR_PROOF_V2.md

## 0. Overall verdict

**Version 2 is a substantial improvement. I find the main finite-codimension stability argument mathematically convincing, subject to several repairs. I would not certify the entire document as a complete and correct proof in its present form.**

In particular, I find no remaining fundamental obstruction in the microlocal argument, the quasilinear estimates at \(k=5\), the selection argument, or the Lipschitz argument at \(k=6\).

I find two more significant problems elsewhere.

1. Proposition 5.2 does not establish its final assertion about continuous parameters. Its proof of compactness of the frames also needs an argument.
2. The definitions of the null second fundamental forms in Section 6.3 contradict the weights in Section 6.1.2. With the definitions actually printed, even the background fails one of the claimed estimates.

Both problems admit repairs. I give them below.

### 0.1 Summary of verdicts

| Item | Verdict |
|---|---|
| 1. Defect measures, transport, final-time estimate | **CORRECT WITH REPAIR** |
| 2. Product estimates at \(k=5\), linear estimates at \(k\geq1\) | **CORRECT** |
| 3. Andersson–Moncrief reduction | **CORRECT WITH REPAIR** |
| 4. Difference estimates and (5.9) | **CORRECT** |
| 5. Hypotheses (H1)–(H21) and nonlinear iteration | **CORRECT WITH REPAIR** |
| 6. Theorem 3′ | **CORRECT** |
| 7. Proposition 5.2, quantitative counting assertion | **CORRECT WITH REPAIR** |
| 7. Proposition 5.2, conclusion about continuous parameters | **GAP**, and **WRONG** under one natural interpretation |
| 8. Certificate and Theorem 1 | **CORRECT**, conditional on the specified input and recorded computation |
| 8. Proposition 5.1 and analytic Weyl argument | **CORRECT WITH REPAIR** |
| 9. Theorem 5, causal geometry and exponent | **CORRECT WITH REPAIR** |
| 9. Theorem 5, literal normalization of the second fundamental forms | **WRONG** |
| 10. Weakened Theorem 4 assuming (M′) | **CORRECT WITH REPAIR** |

### 0.2 Scope of my verification

I read version 2, the two earlier reviews, the description of the Lean formalization, the relevant definitions in CONE_GENERAL.md, and the permitted scripts and logs.

I checked the published Reiterer–Trubowitz formulas and the Andersson–Moncrief theorem against their original papers. I searched for the three additional primary sources. Section 11 records what I could verify directly.

I did not run the certificate. Its default input and Python environment are in `rigor/`, which is outside the directories authorized for this review. I inspected the complete new script and its recorded output. I distinguish verification of the algorithm from independent reproduction of the computation.

I did not inspect or rebuild the Lean source files. My comparison with Lean uses LEAN_INTERIOR.md.

Line numbers below refer to INTERIOR_PROOF_V2.md.

---

## 1. The high-frequency argument

### 1.1 The reduced system and sign equivariance

**Verdict — CORRECT.**

Lines 79–90 and 121–125.

The choice of the reduced scalar equation is important.

With the background connection fixed, its linearization is

\[
\Box_1\varphi=H^{ab}\nabla^1_a\nabla^1_b\phi_1.
\]

There is no first derivative of \(H\) on the right.

The metric equation has the first-order scalar source

\[
-4\bigl(\partial_a\phi_1\partial_b\varphi+
\partial_b\phi_1\partial_a\varphi\bigr).
\]

Consequently, the first-order transport system is block upper triangular.

The correction concerning the half-period is right. The first-order matrices satisfy

\[
L^c(\tau+2\pi)=JL^c(\tau)J^{-1}.
\]

They are generally \(4\pi\)-periodic. The off-diagonal block is antiperiodic.

The corresponding transport matrices satisfy the same conjugacy under translation of both endpoints by \(2\pi\). Since \(J\) is orthogonal, this has no effect on the amplification norm.

Using the compact space with time taken modulo \(4\pi\) resolves the issue raised in the earlier review.

### 1.2 The transport equation and conformal weight

**Verdict — CORRECT.**

Lines 127–143.

Let

\[
q=\partial_{\zeta_\tau}p,\qquad
p=G_1^{cd}\zeta_c\zeta_d.
\]

For a divergence-form operator with first-order symbol \(i\ell\), the transport matrix satisfies

\[
\frac{dY}{d\tau}=-\frac{\ell}{q}Y.
\]

I obtain the same sign.

For the physical bundle wave operator, multiplication by the volume density gives

\[
|\det g_1|^{1/2}\Box_1
=
\partial_c\bigl(|\det g_1|^{1/2}g_1^{cd}\partial_d\bigr)
+2|\det g_1|^{1/2}g_1^{cd}\omega_c\partial_d
+\text{order zero}.
\]

The connection term gives ordinary parallel transport.

Multiplying this operator by \(f\) changes the transport equation by the scalar term

\[
\frac12\frac{d}{d\tau}\log f.
\]

Here

\[
f=\frac{e^{2\Lambda\tau}}{|\det\widehat g_1|^{1/2}}.
\]

Thus the scalar transport factor is comparable to

\[
e^{\Lambda(\tau-\tau_0)}.
\]

This factor is correct. Omitting it would produce a materially different essential spectral radius.

### 1.3 The tensor amplification

**Verdict — CORRECT.**

Lines 132–143.

In the radial null coordinates, the fields used in (3.3) form a parallel frame along a generator, up to the stated choices of signs.

The radial two-surfaces are totally geodesic. A normalized null partner of the affine tangent is parallel. The angular orthonormal vectors obtained by division by the area radius are parallel as well.

The components of the rescaled tensor \(h=e^{2\Lambda\tau}H\) acquire the five weights

\[
e^{2\kappa\Lambda\tau},\quad
e^{\kappa\Lambda\tau},\quad
1,\quad
e^{-\kappa\Lambda\tau},\quad
e^{-2\kappa\Lambda\tau}.
\]

The largest growth rate for the tensor transport is consequently

\[
(1+2\kappa)\Lambda.
\]

The scalar-to-tensor coupling is bounded after division by \(q\). Its contribution is controlled by

\[
\int_{\tau_0}^{\tau}
e^{(1+2\kappa)\Lambda(\tau-s)}
e^{\Lambda(s-\tau_0)}\,ds
\leq
\frac{e^{(1+2\kappa)\Lambda(\tau-\tau_0)}}{2\kappa\Lambda}.
\]

The strict positivity of \(\kappa\) is used here.

On a generator,

\[
\frac{|\zeta(\tau)|}{|\zeta(\tau_0)|}
=e^{-\mu(\tau-\tau_0)}.
\]

Therefore the full exponent is

\[
\begin{aligned}
s_k
&=1+2\kappa-(k-\tfrac12)(1-\kappa)\\
&=3\kappa-(k-\tfrac32)(1-\kappa).
\end{aligned}
\]

The scalar exponent is

\[
s_k^{\rm scalar}
=\kappa-(k-\tfrac32)(1-\kappa).
\]

The numerical values in Section 3.3.2 agree with these formulas.

### 1.4 From the generators to all surviving rays

**Verdict — CORRECT.**

Lines 144–146.

The argument uses exactly the dynamical conclusion supplied by Theorem 1.

For a fixed block length \(T_1\), continuity of the bicharacteristic flow and of the transport matrix gives a neighborhood of the generator set on which the block amplification has the required bound.

If there were arbitrarily long surviving segments whose middle points stayed outside this neighborhood, compactness of the normalized phase space would give a complete surviving orbit outside the generator set.

This contradicts Theorem 1.

The two ends of a surviving orbit have uniformly bounded lengths. Their contribution is absorbed into a constant depending on \(T_1,T_2\).

Submultiplicativity is sufficient. No simultaneous diagonalization or uniform control of the individual polarization directions is needed.

I find no gap here.

### 1.5 Construction of the defect measure

**Verdict — CORRECT WITH REPAIR.**

Lines 151–160.

The cutoff construction with

\[
\langle D\rangle^k(\chi w_j)
\]

is valid. The exhaustion and diagonal subsequence give a single local matrix measure.

The measure is positive Hermitian. Lower-order errors disappear by the strong \(H^{k-1}_{\rm loc}\) convergence.

There are two minor qualifications.

First, the lemma should explicitly assume that the principal coefficients are real, symmetric in their spacetime indices, and scalar on the bundle. These properties are used in (3.5a). They hold for the application.

Second, the statement concerning pseudodifferential operators should use compactly supported Schwartz kernels, or explicitly localized properly supported operators. A compactly supported principal symbol alone does not suffice on a noncompact manifold. I discuss this point in Section 11.1.

Neither qualification affects the concrete system.

### 1.6 The mollifier argument

**Verdict — CORRECT.**

Lines 161–166.

This is one of the most important repairs.

For fixed \(j\), write

\[
P_j^0=\partial_cG_j^{cd}\partial_d.
\]

One knows

\[
v_j\in H^1_{\rm loc},\qquad
P_j^0v_j\in L^2_{\rm loc}.
\]

The formal commutator identity cannot simply be applied to \(v_j\) at this regularity.

The new argument supplies the required approximation. With \(J_\delta\) a spacetime mollifier,

\[
P_j^0J_\delta v_j-J_\delta P_j^0v_j
=
\partial_c[G_j^{cd},J_\delta]\partial_dv_j.
\]

For \(G\in C^1\) and \(f\in L^2\),

\[
\partial_c[G,J_\delta]f\longrightarrow0
\quad\text{in }L^2_{\rm loc}.
\]

One direct verification uses

\[
\partial_c[G,J_\delta]f
=
(\partial_cG)J_\delta f
+[G,\partial_cJ_\delta]f.
\]

The second term converges to \(-(\partial_cG)f\). This follows first for smooth \(f\), then for arbitrary \(L^2\) functions by the uniform commutator estimate.

The two limiting terms cancel.

Thus the approximants converge in the graph norm needed on the right side of (3.5a). The commutator expansion gives a bounded quadratic form on \(H^1\) on the left.

The order of the limits is important. First take \(\delta\to0\) for fixed \(j\). Subsequently take \(j\to\infty\).

The text does this correctly.

### 1.7 The commutator and the sign in (3.5)

**Verdict — CORRECT.**

Let \(\gamma_j=G_j-G_1\). The decomposition is

\[
\begin{aligned}
[\partial_c\gamma_j^{cd}\partial_d,A]
={}&\partial_c[\gamma_j^{cd},A]\partial_d\\
&+[\partial_c,A]\gamma_j^{cd}\partial_d\\
&+\partial_c\gamma_j^{cd}[\partial_d,A].
\end{aligned}
\]

The first term uses Coifman–Meyer. In the second term the order-one operator acts from \(L^2\) to \(H^{-1}\). The third term is handled by integration by parts.

Together they give

\[
\left|
\langle[\partial_c\gamma_j^{cd}\partial_d,A]v_j,v_j\rangle
\right|
\leq C_A\|\gamma_j\|_{W^{1,\infty}}\|v_j\|_{H^1}^2.
\]

This tends to zero.

The principal symbol of \(P^0\) is \(-p\), with the convention \(D=-i\partial\). Hence the commutator symbol is \(iH_pa\).

The first-order terms on the right side give \(i(\ell^*a+a\ell)\).

The resulting identity is

\[
\int\operatorname{tr}
\bigl((H_pa-\ell^*a-a\ell)\,dm\bigr)=0.
\]

The sign is correct.

### 1.8 The passage to general \(k\)

**Verdict — CORRECT.**

Line 167.

The prolonged vector consists of

\[
v_j^\alpha=\partial^\alpha w_j,\qquad |\alpha|=k-1.
\]

The corresponding measure is

\[
dM^{\alpha\beta}=\zeta^\alpha\zeta^\beta\,dm.
\]

The powers of \(i\) cancel since the two multi-indices have equal order.

Using

\[
c_\alpha=\frac{(k-1)!}{\alpha!},
\qquad
\sum_\alpha c_\alpha\zeta^{2\alpha}=|\zeta|^{2k-2},
\]

the differentiated principal coefficients contribute

\[
-a'\sum_l\partial_{z_l}p\,
\partial_{\zeta_l}|\zeta|^{2k-2}.
\]

This is

\[
a'H_p(|\zeta|^{2k-2}).
\]

It combines with the transport derivative of \(a'\) to give \(H_pa\).

This is the correct prolongation calculation. In particular, the extra power of frequency in the transport of differentiated solutions has been accounted for.

### 1.9 The localized energy at a fixed time

**Verdict — CORRECT WITH REPAIR.**

Lines 195–197.

The use of the energy associated with the geometric unit normal is essential. The coordinate time vector becomes null on the cone.

For clarity I would define the density explicitly as the positive flux density through a \(\tau\)-slice of the quadratic wave energy tensor contracted with a uniformly timelike multiplier.

Choose \(0\leq\chi\leq1\). Uniformly near the background, this produces

\[
c|\partial v|^2\leq\mathfrak e(v)\leq C|\partial v|^2.
\]

The differentiated equation and the finite-time estimates give an absolutely continuous localized energy with

\[
|e_j'(\tau)|\leq C(T)
\]

almost everywhere.

The derivatives of \(\chi\) are harmless. They are estimated by the energy on a slightly larger spatial region.

For energy-class solutions the identity can be obtained by the same sort of approximation used in Section 3.4, or by the standard energy identity for weak wave solutions.

The missing details are routine.

### 1.10 The repaired averaging interval

**Verdict — CORRECT.**

Lines 195–207.

The old problem has genuinely been fixed.

With

\[
\theta_1(\tau)=\eta^{-1}
\theta\left(\frac{\tau-T}{\eta}\right),
\]

the averaging interval is contained in \((T,T+\eta)\), and hence in \([T,T+1]\).

Absolute continuity gives

\[
e_j(T)\leq \int\theta_1e_j\,d\tau+C(T)\eta.
\]

This estimate does not require \(C(T)\) to be independent of \(T\).

The proof subsequently lets \(\eta\) tend to zero with \(T\) fixed.

This resolves the principal error in version 1.

### 1.11 The backward transport test

**Verdict — CORRECT.**

Lines 198–205.

Set \(\sigma=\operatorname{sign}q\) on each characteristic sheet. The proposed symbol is

\[
a_0=
\sigma\int_{\tau_0}^{\infty}
\theta_1(\tau)\chi(x(\tau))
\frac{|\zeta(\tau)|^{2k}}{|q(\tau)|}
Y(\tau,\tau_0)^*Y(\tau,\tau_0)\,d\tau.
\]

Differentiating with respect to the starting point along its characteristic gives

\[
H_pa-\ell^*a-a\ell
=-\theta_1\chi|\zeta|^{2k}I.
\]

The factor \(\sigma\) is necessary. It corrects the sign on the second sheet.

The degree of homogeneity is \(2k-1\). The operators act on compact spacetime regions for each fixed \(T\). Smooth extension from the characteristic set is legitimate because \(H_p\) is tangent to it.

Multiplication by the initial time cutoff \(\eta_0\) gives precisely (3.8).

There is no unaccounted integration over negative times or over an initial trace measure.

### 1.12 Uniformity of the operator estimate

**Verdict — CORRECT.**

The key inequality is

\[
\begin{aligned}
|q_0|\,|a_0|
&\leq
C\int\theta_1(\tau)|\zeta_0|
|\zeta(\tau)|^{2k-1}|Y(\tau,\tau_0)|^2\,d\tau\\
&\leq
C\overline A_k(T)^2|\zeta_0|^{2k}.
\end{aligned}
\]

For each nonzero integrand the final point lies inside \(\xi_2\).

The outflow property implies that the entire preceding characteristic segment stays inside \(\xi_2\). It follows that this segment is among those in the definition of \(\overline A_k(T)\).

The constant uses only uniform characteristic inequalities for the background.

The initial integral is bounded using the energy estimate on \([0,1]\). This constant is independent of \(T\).

For full precision, insert a fixed compact spatial cutoff equal to one on \(\{\xi\leq\xi_2\}\) in the initial measure integral.

Now the limiting argument is valid.

1. Fix \(T\) and choose a subsequence attaining the limsup.
2. Extract the defect measure.
3. Apply the transport identity for fixed \(\eta\).
4. Take \(j\to\infty\).
5. Take \(\eta\to0\).

No seminorms of the transported symbol enter the final bound.

In particular, there is no hidden exponential constant from the derivatives of the flow.

### 1.13 Essential spectral radius and compatibility of levels

**Verdict — CORRECT.**

Lines 212–216.

The weakly null sequence characterization in Section 1.4.2 gives

\[
\|S^n\|_{\rm ess}
\leq C_\delta e^{(s_k+\delta)Kn}.
\]

Taking the \(n\)-th root and then \(\delta\downarrow0\) gives

\[
r_{\rm ess}(S|_{X^k})\leq e^{Ks_k}.
\]

The argument concerning the exterior resolvent component is now correct. Removing a locally finite discrete set from the exterior of a disk leaves a connected open set.

The resolvents agree on the denser space for sufficiently large \(|z|\), and therefore throughout this common exterior resolvent set.

The finite-dimensional density argument identifies the spectral spaces. Iteration yields smoothness up to the boundary.

Rotation invariance then gives only finitely many angular representations in each exceptional spectral space.

**Conclusion on Theorem 2.** I see no substantive remaining gap in its proof once the background certificate and the routine energy details are accepted.

---

## 2. The product estimates and the linear case

### 2.1 The \(k=5\) principal-part table

**Verdict — CORRECT.**

Lines 180–193.

At this regularity the available embeddings are

\[
\partial^{\leq3}U_j=O(\delta_j)\quad\text{in }L^\infty_x,
\]

and

\[
\partial^{\leq3}w_j=O(1)\quad\text{in }L^\infty_x.
\]

All estimates are uniform on the fixed finite time interval.

The individual rows give the following.

| Derivatives on \(G\) | Assessment |
|---|---|
| 0 | The sixth derivative belongs to the principal operator. No \(L^2\) bound on it is required. |
| 1 | The background derivative produces the prolongation term. The perturbative part tends to zero in \(L^\infty\). |
| 2 | The coefficient is bounded in \(L^\infty\). The fourth derivative of \(w_j\) tends to zero in \(L^2\). |
| 3 | The differentiated coefficient remains bounded in \(L^\infty\). The third derivative of \(w_j\) tends to zero in \(L^2\). |
| 4 | A fourth derivative of \(U_j\) is small in \(L^2\), and its companion \(\partial^2w_j\) is bounded in \(L^\infty\). All other products are easier. |

The products arising from several derivatives of \(U_j\) inside \(G(z,U_j)\) obey the same estimates.

I find no endpoint failure.

### 2.2 The lower-order nonlinearities

**Verdict — CORRECT.**

Line 194.

The quadratic dependence on first derivatives has now been stated explicitly.

In the contribution from \(f_2\partial U\partial U\), the two main differentiated factors have orders satisfying

\[
|\beta|+|\gamma|\leq k+1.
\]

After removal of the top first-order term, neither needs more than \(k-1\) derivatives.

At \(k=5\), the potentially dangerous pairs are \((4,2),(3,3),(2,4)\). All are admissible.

Derivatives landing on the coefficient \(f_2(z,U)\) reduce the number landing on the two derivative factors. If all \(k-1\) derivatives hit the coefficient, its highest differentiated factor is small in \(L^2\) and the remaining factors are bounded in \(L^\infty\).

The terms from \(f_0\) and \(f_1\) are also controlled.

The general \(k\geq5\) argument is sound.

### 2.3 Mixed time derivatives

**Verdict — CORRECT.**

The product estimates use three-dimensional spatial Sobolev embeddings at each fixed time.

They do not require four-dimensional \(H^2\) to embed in \(L^\infty\).

The equation expresses second and higher time derivatives through spatial derivatives and lower time derivatives because \(G^{\tau\tau}\) stays uniformly negative.

Induction gives the asserted mixed bounds.

This distinction is important at the endpoint \(k=5\).

### 2.4 The independent linear argument

**Verdict — CORRECT.**

Lines 175–179.

For the linear equation, the solution operator is bounded at every integer level \(k\geq1\).

A weakly null sequence of initial data gives a weakly null sequence of solutions in spacetime \(H^k\).

Local Rellich compactness gives strong convergence at order \(k-1\).

At a fixed time, the same conclusion follows by applying the bounded linear evaluation map at level \(k\), followed by spatial compactness.

For \(k=1\), all that is needed at lower order is strong local \(L^2\) convergence of the position variable. There is no need for a nonlinear evolution on \(X^0\), or for a separate negative-order energy theory.

This repairs the earlier ambiguity completely.

---

## 3. Local well-posedness

### 3.1 The primary theorem

**Verdict — CORRECT WITH REPAIR.**

Lines 62–73.

I checked Definition 2.2, Remark 2.1, and Theorem 2.3 of [Andersson–Moncrief, *Elliptic-hyperbolic systems and the Einstein equations*](https://arxiv.org/pdf/gr-qc/0110111#page=7).

Their system uses

\[
\partial_tu-Nv-\widehat\nabla_Xu,\qquad
\partial_tv-N\widehat\Delta_gu-\widehat\nabla_Xv.
\]

The rough Laplacian is constructed using a fixed background bundle connection and the evolving spatial metric.

They explicitly allow the generalization from symmetric tensors to vector bundles.

Their hypotheses include local Lipschitz estimates at every lower Sobolev level, bounds for the first Fréchet derivatives, and Lipschitz dependence of those derivatives in the designated operator norms.

Order of regularity \(m=1\) is sufficient for strong local well-posedness.

The citation is applicable to the type of system in this paper.

### 3.2 Normal velocity

**Verdict — CORRECT.**

Let

\[
v=N^{-1}(\partial_\tau U-X^i\partial_iU).
\]

In ADM form the principal operator is

\[
-N^{-2}(\partial_\tau-X^i\partial_i)^2
+\gamma^{ij}\partial_i\partial_j
+\text{first-order terms}.
\]

Substitution gives

\[
\partial_\tau v
=N\widehat\Delta_\gamma U+X^i\partial_iv+\widetilde F.
\]

Differentiation of \(N,X,\gamma\) introduces first derivatives of \(U\). The resulting terms have degree at most two in \((\partial_xU,v)\).

The difference between the divergence-form spatial Laplacian in Andersson–Moncrief and any other spatial Laplace convention belongs in \(\widetilde F\).

The normal-velocity reduction is correct.

### 3.3 Adding time as an unknown

**Verdict — CORRECT.**

The auxiliary equations

\[
\partial_\tau\theta=Nv_\theta+X\cdot\nabla\theta+1,
\qquad
\partial_\tau v_\theta=N\widehat\Delta_\gamma\theta
+X\cdot\nabla v_\theta
\]

have the solution

\[
\theta=\tau,\qquad v_\theta=0.
\]

This remains true when the coefficients depend on all the unknowns.

The constant source belongs to every Sobolev space on the compact torus.

The augmented system is autonomous. Its coefficients are smooth functions of \((x,\theta,U)\) in the region of uniform Lorentzian signature.

There is no circularity.

### 3.4 Verification of the differentiability hypotheses

**Verdict — CORRECT WITH REPAIR.**

Line 73 compresses the last condition of Definition 2.2.

For the coefficient map \(h=(\gamma,N,X)\), one needs, among other estimates,

\[
\|Dh(U)-Dh(U')\|_{\mathcal L(\mathcal H^{s-1},H^{s-1})}
\leq C\|U-U'\|_{\mathcal H^s}.
\]

For the source map one needs

\[
\|D\mathcal F(U)-D\mathcal F(U')\|
_{\mathcal L(\mathcal H^{s-1},\mathcal H^{s-1})}
\leq C\|U-U'\|_{\mathcal H^s}.
\]

These follow by differentiating the smooth coefficient functions and using

\[
H^{s-1}\cdot H^{s-2}\subset H^{s-2},
\qquad s\geq4.
\]

The variation of the source contains expressions of the forms

\[
A(U,\partial U,v)\,\delta U,\qquad
B(U,\partial U,v)\,\partial\delta U,\qquad
C(U,\partial U,v)\,\delta v.
\]

Their coefficient differences are controlled in \(H^{s-1}\), or in a stronger space.

I would insert these estimates explicitly. The hypotheses hold.

### 3.5 The torus and the extension to \(\mathbb R^3\)

**Verdict — CORRECT WITH REPAIR.**

The first imprecise passage is the combination of lines 68 and 99–102.

A solution on the one fixed torus in Section 1.5 does not immediately supply a global finite-energy solution on \(\mathbb R^3\) for arbitrary time \(T\). Periodically lifting the torus solution gives infinite energy in general.

This has two easy repairs.

**Repair A.** Conduct the entire finite-time argument on the fixed torus. Use the local version of the defect-measure theorem on the torus in coordinate charts.

**Repair B.** For each fixed \(T\), use a sufficiently large torus with a flat collar wider than the largest possible domain of dependence up to \(T+1\). Cut the solution off through a region where it is identically zero.

For Repair B, the initial energy bound on \([0,1]\) must be independent of the torus size. This follows either from local finite propagation or from ordinary Euclidean energy estimates with compactly supported initial data.

I prefer Repair A. The backward characteristics contributing to the estimate stay inside \(\xi_2\), so periodic copies cannot affect the estimate.

The distinction matters for the written proof of uniformity in \(n\). It does not change the conclusion.

### 3.6 Linear evolution at low regularity

**Verdict — CORRECT WITH REPAIR.**

The Andersson–Moncrief nonlinear existence theorem has \(s>5/2\). It does not directly establish the asserted linear existence for \(k=1,2\).

For the smooth linearized system, standard energy estimates and approximation by smooth initial data give existence, uniqueness and continuity at these levels.

This should be stated separately.

### 3.7 Gauge propagation

**Verdict — CORRECT.**

Lines 92–96.

The reduced scalar equation gives

\[
\Box_g\phi=-V^c\partial_c\phi.
\]

The contracted Bianchi identity then yields

\[
\Box_gV_b+R_b{}^aV_a
=4V^c\partial_c\phi\partial_b\phi.
\]

The normal contraction of the reduced Einstein equation, with \(V=0\) initially, determines \(\nabla_nV=0\).

The outflow geometry gives uniqueness in the domain.

The sign and the initial normal derivative calculation agree with my derivation.

---

## 4. Difference estimates

### 4.1 Estimate (2.6)

**Verdict — CORRECT.**

Lines 103–105.

Write \(d=U-U'\). Its equation takes the form

\[
G(U)\partial^2d
+B(U,U',\partial U,\partial U')\partial d
+C(U,U',\partial U,\partial U')d
+(A(U,U')d)\partial^2U'=0.
\]

The coefficient \(\partial^2U'\) has \(H^{k-2}\) regularity.

For \(1\leq j\leq k-1\),

\[
\|d\,\partial^2U'\|_{H^{j-1}}
\leq
C\|d\|_{H^j}\|\partial^2U'\|_{H^{k-2}}.
\]

Indeed, \(H^{k-2}\) is a multiplier on \(H^{j-1}\) for the levels in question.

The relevant endpoint \(j=k-1\) requires an estimate in \(H^{k-2}\). It is available.

The first-order coefficients are controlled in \(H^{k-1}\). Ordinary differentiated energy estimates give

\[
\sup_{\tau\leq T}
\|(d,\partial_\tau d)(\tau)\|_{X^j}
\leq C_T\|(d,\partial_\tau d)(0)\|_{X^j}.
\]

Higher time derivatives follow from the equation.

This is a genuine lower-level Lipschitz estimate. It makes no unsupported assertion of top-level Lipschitz continuity for the quasilinear flow.

### 4.2 Estimate (5.8)

**Verdict — CORRECT.**

Line 334.

The equation for the difference between \(d\) and its linearized evolution has source terms of the form

\[
(G(U)-G_1)\partial^2d,\qquad
(G(U)-G(U'))\partial^2U',
\]

and products involving a small solution factor and either \(d\) or \(\partial d\).

At level \(k-2\), the source needs to belong to \(H^{k-3}\).

Since \(k\geq6\), all required multiplications are comfortably above the algebra threshold. Estimate (2.6) at level \(k-1\) supplies the necessary control of \(d\).

The result is exactly (H16).

### 4.3 The normalization in Section 5.5.2

**Verdict — CORRECT.**

The contradiction argument sets

\[
\delta_j=\|u_j-u'_j\|_{k-1},
\qquad
w_j=\frac{U_j-U'_j}{\delta_j}.
\]

The two solutions can be much closer to each other than either is to the background. This causes no difficulty.

Estimate (2.6) at level \(k-1\) gives boundedness of \(w_j\) at that order.

Violation of the proposed estimate gives

\[
\frac{\|u_j-u'_j\|_{k-2}}{\delta_j}\longrightarrow0.
\]

Estimate (2.6) at level \(k-2\) then gives strong convergence to zero at order \(k-2\).

This was missing in the earlier proof. It is now supplied.

### 4.4 The averaged coefficients

**Verdict — CORRECT.**

Lines 338–340.

The formula

\[
G(U)-G(U')=
\left(\int_0^1G_U(U'+sd)\,ds\right)d
\]

is exact.

The same construction for the derivatives of \(F\) gives the asserted first- and zeroth-order matrices.

After normalization, the additional principal-coefficient difference term is

\[
(\mathcal A_jw_j)\partial^2U'_j.
\]

There is no uncancelled factor \(\delta_j^{-1}\).

The limiting principal and first-order coefficients are those of the original linearized system.

### 4.5 The \(k=6\) product table

**Verdict — CORRECT.**

Lines 341–348.

After four differentiations, the additional term has products satisfying

\[
|\gamma|+(|\beta|-2)+\sum_i|\beta_i|\leq4.
\]

The normalized difference is bounded at order five.

The five highest-order pairs are

\[
(6,0),\quad(5,1),\quad(4,2),\quad(3,3),\quad(2,4).
\]

For the first four, the \(U'_j\) factor tends to zero in \(L^2\), and the \(w_j\) factor is bounded in \(L^\infty\).

For the last pair, \(\partial^2U'_j\) tends to zero in \(L^\infty\), and \(\partial^4w_j\) is bounded in \(L^2\).

Derivatives of \(\mathcal A_j\) introduce factors with at most four derivatives of \(U_j,U'_j\). These belong to \(L^\infty\).

For the averaged first-order coefficient \(\mathfrak L_j\), four derivatives can produce a fifth derivative of a background perturbation. That factor is small in \(L^2\), with a low derivative of \(w_j\) in \(L^\infty\).

I find no missing product.

### 4.6 Estimate (5.9)

**Verdict — CORRECT.**

The preceding argument verifies the complete hypotheses of the defect-measure argument at order \(k-1\).

It therefore gives

\[
\begin{aligned}
\|\Phi^n(u)-\Phi^n(u')\|_{k-1}
\leq{}&
C_0\bigl(\overline A_{k-1}(2\pi n)+e^{-(2\pi n)^2}\bigr)
\|u-u'\|_{k-1}\\
&+C_n\|u-u'\|_{k-2}.
\end{aligned}
\]

The same independence of \(C_0\) from \(n\) holds.

For sufficiently large \(n_0\), the first coefficient is bounded by

\[
\frac14\rho^{n_0}.
\]

This proves (H17).

I regard the new Section 5.5.2 as a successful repair.

---

## 5. The hypotheses of the nonlinear theorem

### 5.1 The constraint right inverse

**Verdict — CORRECT.**

Lines 222–246.

I independently checked the main steps.

The gauge equations solve algebraically for the missing four normal derivatives.

The conformal variation of the spatial metric supplies the scalar elliptic block. The trace-free symmetrized gradient supplies the vector block.

There is a harmless sign convention in calling the displayed diagonal system strongly elliptic. Multiply the vector equation by \(-1\) if positive principal symbols are required.

The full constraint operator has closed range because its range contains the range of a Fredholm operator of finite codimension.

For surjectivity, the extension of an annihilating functional to a distribution supported in the closed ball is valid. It produces an adjoint equation across the boundary.

The finite-type system for

\[
(\nu,\nabla\nu,X,\nabla X)
\]

is sufficient. Smoothness follows by local Sobolev bootstrapping of the first-order system. Vanishing in the exterior collar then implies vanishing everywhere by transport along curves.

This avoids any inappropriate assumption that the background has no Killing initial data.

The common right inverse at all levels follows from elliptic regularity and a fixed finite-dimensional correction.

The constraint chart and both one-point and two-point estimates follow.

### 5.2 Audit of (H1)–(H21)

The following table concerns the actual Einstein–scalar system.

| Hypothesis | Verdict | Reason |
|---|---|---|
| H1 | CORRECT | Choice of \(r,C,\epsilon_1\). |
| H2 | CORRECT | Choose nested Sobolev norms. |
| H3 | CORRECT | The common bounded right inverse gives the projection. |
| H4 | CORRECT | Linear energy bounds and linearized gauge propagation. |
| H5 | CORRECT | Exterior Riesz projection and preservation of the constrained space. |
| H6 | CORRECT | The spectral projection commutes with \(S\) and is bounded. |
| H7 | CORRECT | Spectral radius formula on the complementary subspace and on the inverse of the exceptional block. |
| H8 | CORRECT | Analytic continuation of the resolvent on the exterior component. |
| H9 | CORRECT | Proposition 3.3(b) and the strict rate inequality. |
| H10 | CORRECT WITH REPAIR | The intermediate estimate at line 305 uses an insufficient norm as printed. |
| H11 | CORRECT | Estimate (2.6) at level \(k-1\). |
| H12 | CORRECT | Lemma 2.1 and the outflow domain. |
| H13 | CORRECT | The common chart and its two-point estimate. |
| H14 | CORRECT | Compatibility of the lower-level projections and the common right inverse. |
| H15 | CORRECT | The same spectral argument at level \(k-2\). |
| H16 | CORRECT | The source estimate in Section 5.5.1. |
| H17 | CORRECT | The normalized difference argument in Section 5.5.2. |
| H18 | CORRECT | The chart estimate at level \(k-2\geq4\). |
| H19 | CORRECT | Boundedness of the right inverse at the top level. |
| H20 | CORRECT | Local uniqueness in the implicit function theorem. |
| H21 | CORRECT | Theorem 2. |

### 5.3 The error in the proof of (H10)

**Verdict — CORRECT WITH REPAIR.**

The first failing expression is line 305.

The text bounds the nonlinear source by

\[
C\|U\|_{H^{k-1}}
\cdot(\text{norm of }U\text{ of order }k).
\]

If \(H^{k-1}\) is the spatial norm of \(U\), this is false.

For example, take a perturbation with zero position and nonzero scalar velocity on a slice. The metric source contains a term quadratic in that velocity. The displayed right side vanishes.

The repair is to use the full lower Cauchy-data norm,

\[
\|(U,\partial_\tau U)\|_{X^{k-1}},
\]

or the complete mixed norm of order \(k-1\).

Then

\[
\|F_{\rm nonlinear}\|_{H^{k-2}}
\leq
C\|(U,\partial_\tau U)\|_{X^{k-1}}
\|(U,\partial_\tau U)\|_{X^k},
\]

with higher time derivatives eliminated by the equation.

The claimed hypothesis follows immediately from (2.5).

### 5.4 A quantifier problem in Section 5.2

**Verdict — CORRECT WITH REPAIR.**

Line 275 asks for

\[
e^{K(s_{k-2}+\delta)}<\rho
\]

whenever \(k\geq6\).

Theorem 3(i) does not assume this. It assumes only

\[
e^{Ks_{k-1}}<\rho<1.
\]

There are admissible existence rates for which the stronger inequality is impossible.

The repair is to demand the additional inequality only when proving (ii), (iii), or Theorem 3′.

The existence proof uses only the first thirteen hypotheses and finite dimensionality.

This is a real mismatch in the written choice of constants. It does not invalidate the stronger existence range.

### 5.5 Correspondence with the abstract theorem

**Verdict — CORRECT WITH REPAIR.**

The numbered hypotheses match the substantive estimates described in LEAN_INTERIOR.md.

The table should additionally state the structural assumptions that are implicit in the definitions.

- \(Z\) and \(E\) are linear subspaces.
- \(\Pi\) is a linear projection with range \(Z\).
- \(P\) maps \(Z\) into \(E\).
- \(\Sigma\) is linear.
- The strong and weaker norms are compatible.
- The chart takes its values in the ambient data space.

These are all true in the application.

The use of a total function in Lean causes no mathematical problem. The local evolution can be assigned arbitrary values outside its domain of use. The induction keeps every relevant iterate inside the genuine domain.

The later part of LEAN_INTERIOR.md also describes formalized abstract spectral and chart arguments. This strengthens confidence in the abstract reasoning.

It supplies no independent verification of the PDE estimates or the computer certificate.

### 5.6 The bootstrap

**Verdict — CORRECT.**

Lines 309–314.

The order of the constants closes.

Choose \(C_3\), then \(A\), then \(A'\), then the smallness radius.

The top-level estimate controls \(u_{j+1}\) without needing a prior bound for \(p_{j+1}\).

The lower-level estimate then follows whenever the bound on \(p_{j+1}\) is part of the bootstrap assumptions.

This is the correct direction of the induction.

The case \(f=0\) is now handled separately.

### 5.7 Selection by degree

**Verdict — CORRECT.**

Lines 316–328.

The domains are correctly arranged.

The map \(\pi_{m+1}\) is defined on \(\mathcal K_m\). Continuity into the lower topology follows from the chart estimate and (H11).

The open sets \(\mathcal U_m\) are open in the finite-dimensional parameter space. Their closures lie in \(\mathcal K_m\).

On \(\partial\mathcal U_m\), earlier iterates have norm less than \(1/2\). Thus the last iterate has norm one.

The homotopy is admissible because

\[
|r^{-1}\Sigma\pi_m|\geq4,
\qquad
|\widetilde g_m|\leq\tfrac12.
\]

The excision step is valid.

The decreasing compact sets have nonempty intersection. The final series gives the quadratic size of the selected parameter.

There is no missing differentiability hypothesis for the nonlinear period map.

### 5.8 The cone argument for differences

**Verdict — CORRECT.**

Lines 351–366.

The estimates give

\[
M_{n+1}\leq \frac{3r}{8}M_n+\frac r8|a_n|,
\]

and

\[
|a_{n+1}|\geq4r|a_n|-rM_n.
\]

The stated choices of \(\eta\) and \(\epsilon\) suffice.

If \(|a_n|>M_n\), the next unstable component grows by at least \(3r\), while the remaining part is bounded by \(r|a_n|/2\).

Strict domination persists.

For decaying orbits this contradicts the prescribed \(r^n\) bound, even if \(3r<1\). The ratio of the two rates is three.

Once \(|a_n|\leq M_n\),

\[
D_n\leq\eta^{-1}(r/2)^nM_0.
\]

The inverse expansion estimate makes the backward series convergent, and gives

\[
|a_0|\leq C\epsilon\|d_0\|_{k-1}.
\]

Absorbing the chart error proves the asserted Lipschitz estimate for \(b-b'\).

### 5.9 Meaning of the graph

**Verdict — CORRECT.**

Theorem 3(iii) now fixes the decay constant \(K\) and allows the neighborhood to depend on it.

The domain is a ball in the strong topology. The Lipschitz estimate uses the weaker distance.

The quadratic bound gives differentiability of the graph function at the origin with derivative zero.

No \(C^1\) assertion away from the origin is made.

I would retain these qualifications in every summary of the theorem.

---

## 6. Theorem 3′

### 6.1 Definition of the set

**Verdict — CORRECT.**

Lines 269–272.

The relevant set is

\[
\mathcal S_{C',\epsilon}=
\left\{
u\in X^k:
\mathcal C(u)=0,\ 
\Phi^n(u)\text{ exists and }
\sup_{n\geq0}\|\Phi^n(u)\|_k\leq C'\epsilon
\right\}.
\]

The argument concerns this set in fixed coordinates and fixed gauge.

Smallness at every discrete time implies a comparable continuous-time bound by the local evolution estimate on one half-period.

The converse is immediate.

The text should distinguish the two smallness constants when making this comparison. The formulation already allows that through \(C'\).

### 6.2 The spectral splitting

**Verdict — CORRECT.**

Since

\[
r_{\rm ess}(S|_{X^{k-2}})<1,
\]

the multipliers outside the unit circle form a finite set.

One can choose \(\rho_c>1\) sufficiently close to one that no multiplier lies in

\[
1<|z|\leq\rho_c.
\]

The corresponding projection selects exactly the generalized spectral space with \(|z|>1\).

Jordan blocks at \(|z|=1\) remain in the complementary spectral space. Their polynomial growth is absorbed by the strict inequality \(1<\rho_c\).

This also works if there are no unstable multipliers. In that case the theorem has a vacuous unstable conclusion.

### 6.3 The bounded-orbit argument

**Verdict — CORRECT.**

Set

\[
r=\rho_c^{n_0}>1.
\]

The estimates in Section 5.5.3 remain valid.

If the unstable difference dominates, it grows by a factor at least \(3r>1\) at each subsequent step. This contradicts boundedness of the two orbits.

The estimate

\[
D_n\leq \eta^{-1}(r/2)^nM_0
\]

need not decay for this choice of \(r\). The proof does not require it to decay.

The series for \(a_0\) has ratio bounded by \(1/8\), independently of the value of \(r\).

This is a particularly useful feature of the argument.

### 6.4 Conversion into a graph

**Verdict — CORRECT.**

The text gives the estimate

\[
|P_u\Pi(u-u')|
\leq C\epsilon\|u-u'\|_{k-1}.
\]

To obtain a graph, write

\[
\Pi u=f+b,\qquad \Pi u'=f'+b'.
\]

The chart gives

\[
\|u-u'\|_{k-1}
\leq2\bigl(\|f-f'\|_{k-1}+|b-b'|\bigr).
\]

Hence, for sufficiently small \(\epsilon\),

\[
|b-b'|
\leq C'\epsilon\|f-f'\|_{k-1}.
\]

In particular, equal \(f\)'s imply equal \(b\)'s.

The graph is defined over the projected subset

\[
(1-P_u)\Pi\mathcal S_{C',\epsilon}.
\]

I would insert these three lines directly after the proof of (5.12).

### 6.5 Scaling and scalar shift

**Verdict — CORRECT.**

The scaling mode has multiplier \(+1\). The scalar-shift mode has multiplier \(-1\).

Both are excluded from \(E_u\).

The exact scaled or shifted backgrounds give bounded nearby solutions. They are consistent with the graph conclusion.

There is no requirement to tune these two modes in Theorem 3′.

The sentence that neutral modes can drift should be understood as a warning about possible nonlinear dynamics. The individual exact symmetry families themselves do not drift.

### 6.6 Does every small \(f\) occur?

**Verdict — CORRECT as a limitation of the theorem.**

The paper does not prove that all small complementary data occur. It also does not prove that some arbitrarily small complementary data fail to occur.

This distinction should be preserved.

The abstract hypotheses alone cannot establish a full domain for the bounded-orbit graph.

For example, consider

\[
F(x,y)=(2x,y+y^2).
\]

The unstable coordinate is \(x\). Small positive \(y\) eventually leaves every fixed small neighborhood, irrespective of \(x\). Small negative \(y\) gives bounded forward orbits when \(x=0\).

The bounded-orbit set is a graph over a proper subset of the complementary space.

Conversely, \(F(x,y)=(2x,y)\) gives a graph over the full small complementary ball.

Neither example establishes the concrete Einstein–scalar dynamics.

Theorem 3′ is a valid containment theorem. It establishes no general existence theorem for bounded orbits with arbitrary prescribed complementary data.

---

## 7. Infinite-dimensionality modulo gauge and symmetries

### 7.1 The linear invariant

**Verdict — CORRECT.**

Lines 375 and 383–384.

The pseudoscalar

\[
\mathcal W=C_{abcd}{}^*C^{abcd}
\]

vanishes in spherical symmetry.

Its first variation on the background is a nonzero constant multiple of

\[
E_1^{ij}\delta B_{ij}.
\]

The background electric Weyl tensor has radial and angular eigenvalues in the ratio \(-2:1:1\). The variation of the magnetic tensor is trace-free because the background magnetic tensor vanishes.

Therefore

\[
\delta\mathcal W
=\mathrm{const}\,\lambda\,\delta B_{ss}.
\]

This quantity vanishes on infinitesimal diffeomorphisms, on scaling and scalar shifts, and on spherical perturbations.

It is a valid physical linearized invariant.

### 7.2 The axial data

**Verdict — CORRECT.**

The trace-free and Hamiltonian constraints hold for the displayed choice of \(\mathbf k'\).

The angular momentum constraint reduces to

\[
a'+2\frac{R'}R a-
\frac{l(l+1)-2}{2R^2}\beta=0.
\]

The radial momentum equation vanishes.

The curl gives

\[
\delta B_{ss}
=c_lR^{-2}a(s)Y_{lm},
\qquad c_l\neq0.
\]

There is no contribution from the variation of the spatial connection since \(\gamma'=0\).

The finite number of spectral conditions \(Pf_a=0\) leaves an infinite-dimensional space of such profiles.

The linearized quotient statement in Section 5.6.1 is proved.

### 7.3 The curvature expansion

**Verdict — CORRECT WITH REPAIR.**

Line 389.

The argument needs an expansion on the short spacetime region \(\mathcal R\), including its negative-time part.

The estimate (5.4) is stated for the discrete evolution. Its proof is a finite-time source estimate and applies equally to every time in this fixed short region, including backward evolution on the smaller ball.

Consequently,

\[
\mathcal W(g_a)=\epsilon\mathcal W'_a+O(\epsilon^2)
\quad\text{in }C^0(\mathcal R).
\]

At \(k=5\), the error in the metric has order four. Its second derivatives have spatial \(H^2\) regularity, which suffices for uniform continuity and the required \(C^0\) estimate.

The linearized family is finite-dimensional and smooth. Its \(C^1\) norms are uniformly bounded.

One should also normalize the parameter ball so that the actual data have norm at most \(\epsilon\), as required in Proposition 5.2. Multiplying the profiles by a fixed small constant depending on \(N\) suffices.

### 7.4 Compactness of Lorentz frames

**Verdict — CORRECT WITH REPAIR.**

The first insufficient justification is line 390.

The assertion about an adapted radial plane needs care. A generic small perturbation of a Petrov type D Weyl tensor need not remain type D. Its repeated principal null directions can split.

One cannot simply invoke the radial plane of the perturbed Weyl tensor without constructing it.

The underlying compactness assertion is nevertheless true here.

I give an invariant construction.

At an image point set

\[
v=\frac{\nabla\phi}{\sqrt{|\nabla\phi\cdot\nabla\phi|}}.
\]

The quantity \(|\nabla\phi\cdot\nabla\phi|\) is bounded below at the source and at every possible image point, by Ricci invariance.

The nonzero background Weyl eigenvalue at the source also gives a lower bound for the absolute value of a quadratic Weyl invariant. Hence all possible image points stay in a compact region where the background Weyl tensor is nonzero.

There are two cases.

**Case 1. \(v\) is timelike.**

Its stabilizer in the Lorentz group is compact. Both source and target normalized vectors have uniformly bounded coordinate components.

The possible frame transformations are uniformly bounded.

**Case 2. \(v\) is spacelike.**

Consider the invariant endomorphism on \(v^\perp\),

\[
A^a{}_c=C^a{}_{bcd}v^bv^d.
\]

On the spherical background, \(v\) lies in the radial Lorentzian two-plane.

The other radial direction in \(v^\perp\) is timelike. It is a simple eigendirection of \(A\). The angular two-plane carries the remaining repeated eigenvalue.

The separation between these eigenvalues is a nonzero multiple of \(|\lambda|\).

A small perturbation preserves the isolated simple real eigenline. Its spectral projection varies continuously, and the line remains uniformly timelike.

Normalizing it gives a timelike unit vector determined up to sign by the curvature and Ricci data.

An isometry must map this line to the corresponding target line.

We are reduced to Case 1.

This supplies the compactness that the proof needs. It also avoids assuming that the perturbed metric has an exact Petrov type D structure.

### 7.5 Dimension and covering number of the frame set

**Verdict — CORRECT WITH REPAIR.**

The dimension count is right.

The image point contributes four parameters. The Lorentz frame contributes six.

There is a small technical qualification. The target metrics vary with the parameter \(a'\), so their orthonormal frames do not literally lie in a single fixed ten-dimensional orthonormal frame bundle.

For the counting argument, fix the target \(g_{a'}\) first. Use a smoothly chosen local reference frame for that metric and parameterize the remaining freedom by a Lorentz matrix.

The uniform compactness established above gives

\[
N(\eta)\leq C\eta^{-10},
\]

with a constant independent of the chosen target.

Finitely many coordinate patches suffice.

This is all that is needed in the pigeonhole argument.

### 7.6 Dependence of the isometry on its initial frame

**Verdict — CORRECT WITH REPAIR.**

Lines 390–391.

The source metrics in the comparison are different. Thus the assertion that an isometry depends Lipschitz continuously on its initial frame alone omits a dependence on the source metric.

The appropriate estimate is

\[
\|\psi-\psi_1\|_{C^0(\mathbf A)}
\leq C\left(
|F_\psi-F_{\psi_1}|
+\|g_a-g_{a_1}\|_{C^2(\mathcal O)}
\right).
\]

Here \(F_\psi\) denotes the image point and frame data.

To prove it, use the isometry equation along finitely many short source curves,

\[
\partial_i\partial_j\psi^\alpha
=
\Gamma(g_a)^k_{ij}\partial_k\psi^\alpha
-\Gamma(g_{a'})^\alpha_{\beta\gamma}(\psi)
\partial_i\psi^\beta\partial_j\psi^\gamma.
\]

Uniform bounds on the initial frames and compactness of the target give local ODE stability. Continue through finitely many patches covering the compact source annulus.

For continuation, the same invariant frame bound can be used at all points of the annulus, after shrinking the annulus inside the nondegenerate region.

The extra source metric term is \(O(\epsilon)\).

The desired estimate is therefore

\[
\|\psi-\psi_1\|_{C^0(\mathbf A)}
\leq C(c\eta+\epsilon).
\]

This is the estimate actually needed in step 3.

### 7.7 The counting argument

**Verdict — CORRECT WITH REPAIR.**

The relation called “isometric near the slice” at line 387 need not be transitive.

An isometry from a fixed neighborhood into an arbitrary open subset of a larger region need not admit composition with another isometry of the stated kind.

It is therefore unsafe to divide the number of separated points by the size of an “isometry class.”

This has a simple repair.

Take the maximal \(\eta\)-separated set as the vertex set of a directed graph.

Draw an arrow from \(a\) to \(a'\) if the allowed isometry from \(g_a\) to \(g_{a'}\) exists.

The preceding argument bounds the in-degree of each vertex by \(C\eta^{-10}\).

The underlying undirected graph has average degree at most \(2C\eta^{-10}\). A greedy independent-set argument, applied successively to induced subgraphs, gives an independent set of size at least

\[
\frac{c\eta^{-N}}{1+2C\eta^{-10}}
\geq c_N\eta^{10-N}.
\]

No two vertices in this set are related in either direction.

Thus the quantitative conclusion of Proposition 5.2 survives.

The quantification should be \(0<\epsilon\leq\epsilon(\eta,N)\). At \(\epsilon=0\) the asserted multiplicity is impossible.

### 7.8 Does the count imply that no finite number of continuous parameters describes the family?

**Verdict — GAP.**

The first failing inference is the final sentence of line 387, repeated as assertion 0.6.

The count establishes a lower bound on the number of distinguishable solutions in an \(\epsilon\)-dependent family.

There is no specified metric on the quotient. There is no upper modulus of continuity assumed for a parameterization. There is no assertion that a parameterization has a continuous inverse.

A continuous map from a low-dimensional space can have a high-dimensional image.

The elementary counterexample is a Peano curve from an interval onto a square. More generally, continuous surjections from a Cantor set onto compact metric spaces can have arbitrarily large or infinite-dimensional images.

Consequently, a packing estimate by itself does not exclude a finite number of continuous generating parameters.

**Under the interpretation that arbitrary continuous surjections are excluded, the assertion is WRONG.**

In fact, the continuous-image formulation is unsuitable for detecting the number of physical degrees of freedom.

There is a stronger and mathematically useful interpretation that can be proved.

### 7.9 A repair establishing nonlinear infinite-dimensionality

I recommend replacing assertion 0.6 by the following precise statement.

> For every positive integer \(d\), there is a continuous family indexed by a closed \(d\)-ball of arbitrarily small decaying solutions such that distinct parameters give inequivalent solutions under the local comparisons in Proposition 5.2, even allowing constant metric scaling and scalar shift.

This implies that no finite collection of continuous real-valued invariants can classify the family.

Here is a way to establish it.

#### 7.9.1 Work at a higher fixed regularity

Use Theorem 3 at a sufficiently large integer \(K_*\), with the desired decay rate \(\rho\).

The compatibility of the spectral projections allows this. For any of the lower regularities under consideration, the resulting data belong to the original family of decaying solutions.

Restrict the construction to an \(N\)-dimensional space of smooth axial profiles, with \(N\) to be chosen later.

Write the resulting family as \(g_a\), with \(a\) in a small Euclidean ball.

The Lipschitz graph estimate and the finite-time difference estimates, applied at sufficiently high regularity, give

\[
g_a-g_b=\epsilon\,h_{a-b}
+O(\epsilon^2|a-b|)
\quad\text{in }C^3
\]

on a short fixed spacetime region.

The same estimate holds for the first curvature variation in \(C^1\), after increasing \(K_*\) if necessary.

The estimate follows from (H16) on a fixed time interval, the quadratic two-point chart estimate, and the \(O(\epsilon)\) Lipschitz bound for the graph function.

#### 7.9.2 Use geometrically selected sample points

Choose a point \(p\) and \(N\) nearby sample points \(p_i\) on the initial annulus so that

\[
a\longmapsto
\bigl(\mathcal W'_a(p_1),\ldots,\mathcal W'_a(p_N)\bigr)
\]

is invertible.

Such points exist because the first variations are linearly independent functions. The profiles can be chosen supported in a small annulus inside a normal neighborhood.

Choose a smoothly varying orthonormal frame \(E_a\) at \(p\).

Represent the background sample points by fixed tangent vectors \(v_i\) in the background frame. For the perturbed metric use

\[
p_i(a)=\exp^{g_a}_p(E_av_i).
\]

For sufficiently small perturbations these points remain in the prescribed neighborhood.

Define

\[
Q(a)=\epsilon^{-1}
\bigl(\mathcal W(g_a)(p_i(a))\bigr)_{i=1}^N.
\]

The background invariant vanishes identically. The movement of the sample points therefore contributes only a lower-order error to the linearization.

Consequently,

\[
Q(a)-Q(b)=L(a-b)+O(\epsilon|a-b|),
\]

where \(L\) is invertible.

For small \(\epsilon\), \(Q\) is bi-Lipschitz onto its image.

#### 7.9.3 Describe the pairs related by a geometric symmetry

If \(g_a\) is locally isometric to \(g_b\), the image of the sample configuration is determined by an image point \(q\) and a target orthonormal frame \(F\).

The invariance of the exponential map and of \(\mathcal W\), up to orientation, gives

\[
Q(a)=
\pm\epsilon^{-1}
\bigl(\mathcal W(g_b)(\exp_q^{g_b}(Fv_i))\bigr)_{i=1}^N.
\]

The right side is locally Lipschitz in \(b,q,F\).

The inverse of \(Q\) is Lipschitz on its image. It can be extended componentwise to the ambient Euclidean space.

It follows that the set of related pairs \((a,b)\) is contained in a countable union of Lipschitz images of subsets of \(\mathbb R^{N+10}\).

Allowing constant positive metric scaling adds one real parameter. The curvature invariant has a known scaling weight, and the tangent vectors in the exponential map acquire the corresponding length factor. Thus the upper bound becomes \(N+11\).

Scalar shift contributes no further parameter to this test because the test depends only on the metric.

One can use countably many bounded patches for the point, frame and scaling variables. No global compactness assertion for all possible homotheties is required for this argument.

#### 7.9.4 Find a ball of pairwise inequivalent solutions

Choose

\[
N>11+2d.
\]

The set of related distinct pairs then has Hausdorff dimension at most \(N+11<2N-2d\).

A generic affine \(d\)-plane in \(\mathbb R^N\) contains no distinct related pair.

For completeness, parameterize affine maps by \(x\mapsto t+Mx\). For fixed distinct \(x,y\), the map

\[
(t,M)\longmapsto(t+Mx,t+My)
\]

is a submersion onto \(\mathbb R^{2N}\).

On coordinate patches away from \(x=y\), the inverse function theorem and the dimension bound show that the exceptional affine-map parameters, after allowing \(x,y\) to vary, have dimension at most

\[
\dim(t,M)+11+2d-N
<\dim(t,M).
\]

Their countable union has measure zero.

Choose a nonexceptional affine map of rank \(d\) whose restriction to a small closed ball lies in the original parameter ball.

Its image gives the required continuous \(d\)-parameter family of pairwise inequivalent solutions.

Finally, if finitely many continuous invariants classified the solutions, their restriction to these balls would give continuous injections of arbitrarily high-dimensional balls into one fixed finite-dimensional Euclidean space. This contradicts invariance of dimension.

This establishes a precise nonlinear infinite-dimensionality assertion. It requires a separate argument of this kind. The count in version 2 alone does not establish it.

---

## 8. The certificate, Theorem 1, and the Weyl tensor

### 8.1 The published error bound

**Verdict — CORRECT.**

I checked [Reiterer–Trubowitz, Section 5, page 44](https://arxiv.org/pdf/1203.3766#page=44).

The paper explicitly bounds the combined correction from RefA to the exact solution by \(2^{-24}\), including the parameter correction.

It also supplies the corresponding supremum estimate on the cylinder.

Thus

\[
|\mu-\mu_{\rm RefA}|\leq2^{-24}
\]

and

\[
\sup|\omega_i-\omega_{i,\rm RefA}|\leq2^{-24}
\]

are legitimate individual bounds.

The new script uses a conservative allocation of this error.

The earlier \(2^{-25}\) issue has been resolved.

### 8.2 Exact reading of the input

**Verdict — CORRECT, subject to input identity.**

`certificate.py`, lines 9–19.

The file uses Python integers for mantissas and exponents before conversion to Arb.

The 120-bit working precision exceeds the reported maximum mantissa length of 68 bits.

The Fourier multiplicities are powers of two. The parity factor is exactly \(1\) or \(-1\).

There is no binary64 conversion in the bound.

The field layout agrees with [RT, Section 6, pages 45–46](https://arxiv.org/pdf/1203.3766#page=45). The indices run over rectangular sectors, with a common binary exponent for each field and a separate dyadic parameter.

The code tests the offsets and the total number of coefficients.

I would add explicit assertions for the number of fields, their compatible dimensions in part (a), the reference value of \(\mu\), and the expected file hash.

The recorded SHA-256 is

`5776e6038f994e06b4b82fc638d797154f630aeee37b251058512d3cb4cd450b`.

The script currently prints the hash. It does not reject a different input automatically.

I could verify the existence of the [arXiv ancillary reference file](https://arxiv.org/abs/1203.3766), but the web interface did not provide its raw bytes for an independent hash comparison.

### 8.3 Fourier–Chebyshev reconstruction

**Verdict — CORRECT.**

The reconstruction agrees with [RT equation (17)](https://arxiv.org/pdf/1203.3766#page=20).

For nonnegative indices the series is expressed using

\[
W(m)W(n)
\operatorname{Re}\bigl(v_{mn}e^{im\tau/2}\bigr)
\cos(n\theta),
\]

where \(W(0)=1\), \(W(j)=2\) for \(j>0\), and \(\xi=\cos\theta\).

The matrix multiplication in lines 21–23 gives the real part with the correct minus sign for the imaginary coefficient.

Reflection of \(\xi\) multiplies the \(n\)-th Chebyshev coefficient by \((-1)^n\).

The parity conventions agree with

\[
\omega_i^-=\omega_i,\qquad
\omega_i^+=-P\omega_i.
\]

The first three fields are \(2\pi\)-periodic. The fourth is antiperiodic. The products used in the Weyl and mass calculations are periodic.

Hence the \(\tau\)-grid covers the whole required range.

### 8.4 Cell enclosures

**Verdict — CORRECT.**

The script obtains the derivative bounds from the finite reference series,

\[
L_\tau=
\sum_{m,n}(|\Re c_{mn}|+|\Im c_{mn}|)\frac m2,
\]

and

\[
L_\theta=
\sum_{m,n}(|\Re c_{mn}|+|\Im c_{mn}|)n.
\]

The cell half-widths are

\[
\frac{\pi}{n_t},\qquad
\frac{\theta_{\max}}{2(n_x-1)}.
\]

The error term

\[
L_\tau\frac{\pi}{n_t}
+L_\theta\frac{\theta_{\max}}{2(n_x-1)}
+k\,2^{-24}
\]

is conservative.

It is sufficient to differentiate the finite reference series. The unknown correction is controlled directly in the supremum norm.

The use of the same cell width to enclose \(\cos\theta\) is valid since its derivative has absolute value at most one.

Arb arithmetic encloses the matrix operations and the final rational comparisons.

### 8.5 The nontrapping expression

**Verdict — CORRECT.**

From [RT equations (8)–(9)](https://arxiv.org/pdf/1203.3766#page=15), put

\[
q=\mu+\xi^2Q.
\]

Then

\[
D^\sigma\log q=\omega_2^\sigma-\omega_3^\sigma.
\]

Since

\[
D^++D^-=2\mu\partial_\xi,
\]

one obtains

\[
\partial_\xi\log q
=
\frac{\omega_2-P\omega_2-\omega_3+P\omega_3}{2\mu}.
\]

With \(R=\mu X/q\),

\[
\frac XR\partial_XR
=
1-\xi\partial_\xi\log q.
\]

This is exactly the expression implemented in lines 29–33.

The recorded smallest lower endpoint is approximately \(0.101857\), safely above

\[
\frac2{25}=0.08.
\]

The comparison is made inside Arb.

### 8.6 The mass and Weyl formulas

**Verdict — CORRECT.**

The physical area radius is

\[
r=\frac{e^{-\zeta}\xi}{q}.
\]

Direct differentiation gives

\[
D^\sigma\log r=\frac{\mu}{\xi}-\omega_2^\sigma.
\]

Consequently,

\[
1-\frac{2m}{r}
=
\frac{(\mu-\xi\omega_2^+)(\mu-\xi\omega_2^-)}{q^2}.
\]

Also,

\[
r^2|\nabla\phi|^2
=
\frac{\xi^2\omega_4^+\omega_4^-}{q^2}.
\]

The angular sectional curvature is \(2m/r^3\), and the angular Ricci components vanish.

The Weyl decomposition therefore gives

\[
r^2C_{\hat\vartheta\hat\varphi\hat\vartheta\hat\varphi}
=
\frac{2m}{r}+\frac13r^2|\nabla\phi|^2.
\]

This agrees with the stated Newman–Penrose convention for \(-2r^2\Psi_2\).

The signs in line 39 of the script are right.

### 8.7 The three certified inequalities

The log records the following results.

| Quantity | Required threshold | Reported smallest lower endpoint |
|---|---:|---:|
| \(j\) | \(2/25=0.08\) | \(0.101857\) |
| \(-2r^2\Psi_2\) | \(3/100=0.03\) | \(0.0324243\) |
| \(1-2m/r\) on \(C\) | \(14/25=0.56\) | \(0.566895\) |

All three comparisons are rigorous ball comparisons in the script.

For the mass inequality, \(x=0\) in the grid loop corresponds to \(\theta=0\), hence \(\xi=1\). The angular interval enclosure there is wider than the cone itself, which is harmless.

I find no mathematical defect in the certificate algorithm.

My acceptance of the numerical conclusions remains conditional on the specified reference file and successful execution with assertions enabled.

### 8.8 Theorem 1

**Verdict — CORRECT.**

Lines 111–119.

The conformal reduction is legitimate for null geodesic paths. Affine parameters in the angular-momentum argument should be affine for the conformal metric

\[
-dT^2+dX^2+R^2d\sigma^2.
\]

For \(\xi>1\), both relevant null coordinate differentials are nonnegative along future causal curves. The logarithmic ratio increases sufficiently rapidly to exclude indefinite residence in the exterior collar.

For zero angular momentum, the radial alternatives and smooth passage through the center leave only the generator.

For nonzero angular momentum,

\[
X''=\frac{L^2R_X}{R^3}>0.
\]

If \(X'\) becomes nonnegative, the later evolution contradicts \(X\to0\).

Otherwise \(X'<0\), and convexity gives a uniform lower bound for \(X'\) after a fixed time.

Since \(R\leq C_0X\),

\[
T'\geq \frac{|L|}{C_0X},
\qquad
\frac{dX}{dT}\geq-CX.
\]

Integration up to the finite endpoint \(T=0\) gives a positive lower bound for \(X\), contradicting \(X\leq|T|\).

The proof establishes the required two-sided nontrapping statement.

### 8.9 The analytic proof of nonzero Weyl curvature

**Verdict — CORRECT.**

Lines 380–382.

For the Einstein–scalar equations, the Schouten tensor is

\[
\mathcal P_{ab}
=\partial_a\phi\partial_b\phi-\frac16\sigma g_{ab},
\qquad
\sigma=|\nabla\phi|^2.
\]

Vanishing Weyl curvature implies the Codazzi identity for \(\mathcal P\).

On a neighborhood where the scalar gradient is timelike, write

\[
d\phi=yu^\flat,\qquad g(u,u)=-1.
\]

The contractions in the text imply that the spatial Hessian is pure trace, that the mixed Hessian vanishes, and that \(y\) has zero spatial gradient.

The congruence is hypersurface orthogonal, geodesic and shear-free.

Writing its expansion as \(3H\), the wave and Raychaudhuri equations give

\[
y'=-3Hy,
\qquad
H'=-H^2-\frac23y^2.
\]

The scalar on the central curve is analytic, periodic in \(\tau\), and nonconstant.

Its proper-time derivative therefore has a zero of finite order \(m\) at a regular point.

On a one-sided interval approaching this point,

\[
H=-\frac{m}{3(s-s_0)}+O(1),
\]

and analyticity gives

\[
H'=\frac{m}{3(s-s_0)^2}+O(1)>0.
\]

This contradicts Raychaudhuri.

The argument proves that the Weyl tensor does not vanish identically.

### 8.10 The choice of initial phase

**Verdict — CORRECT WITH REPAIR.**

Line 373 claims that it is sufficient to establish the nonspherical assertion for initial phases outside a discrete set.

Taken literally, changing the initial time changes the data space and the period map. One should explain the identification.

For the concrete theorem at \(\tau=0\), the certificate already establishes the required nonvanishing. There is no problem.

For a completely analytic alternative, choose a nearby phase where the Weyl eigenvalue is nonzero, and use short-time dependence on initial data to test the invariant at that phase.

Equivalently, take smooth axial initial data and use a nonzero time derivative of the background Weyl eigenvalue at the exceptional phase. Analyticity ensures that such a derivative exists at a suitable spatial point.

One can perform this subsidiary argument at higher regularity and then regard the resulting solutions as members of the lower-regularity family.

This closes the phase qualification.

### 8.11 Proposition 5.1

**Verdict — CORRECT.**

The finite-dimensional shooting correction is \(O(\epsilon^2)\).

The constraint chart correction is also \(O(\epsilon^2)\).

The curvature invariant consequently has a nonzero linear term for a suitable axial profile,

\[
\mathcal W
=\epsilon\,\mathrm{const}\,\lambda\,\delta B_{ss}
+O(\epsilon^2).
\]

A spherically symmetric spacetime has identically vanishing \(\mathcal W\).

The constructed solution cannot be locally isometric to a spherically symmetric spacetime near the tested region.

This proves a physical breaking of spherical symmetry. It does not imply that the limiting cone itself is nonround.

---

## 9. Theorem 5

### 9.1 Raychaudhuri and the cone time

**Verdict — CORRECT.**

Line 409.

For a background generator parametrized by future affine parameter \(s\), spherical symmetry gives

\[
r_1''=-r_1(\phi_1')^2\leq0.
\]

Thus \(r_1'\) is nonincreasing.

If \(r_1'\geq0\) at one point, it would be nonnegative at every earlier point. Then the earlier radius would be bounded above by its value at that point.

Discrete self-similarity forces \(r_1\to\infty\) toward the past.

This is a contradiction.

Hence \(r_1'<0\) everywhere.

The periodicity of \(dt/d\tau\), where \(t=-\log r_1\), gives positive upper and lower bounds. Therefore

\[
t=\Lambda\tau+\text{bounded periodic function}.
\]

The replacement of the numerical monotonicity argument by Raychaudhuri is fully successful.

### 9.2 The normalized Hamilton equations

**Verdict — CORRECT.**

Lines 414–417.

For the unperturbed metric the incoming root of the characteristic equation has the expansion

\[
\zeta_\tau
=\mu(1-\xi)\zeta_\xi
+O(|\zeta_A|^2/|\zeta_\xi|).
\]

The radial and angular normalized equations have linear part

\[
\dot a=\mu a,\qquad
\dot b=\mu b.
\]

The angular velocity vanishes to first order in \(b\), and

\[
(\log|\zeta_\xi|)^{\cdot}
=-\mu+O(|a|^2+|b|^2).
\]

The perturbation of the Hamiltonian vector field uses first derivatives of the metric. Its \(C^{k-3}\) bound follows from (5.1) and the mixed Sobolev estimates.

I agree with (6.2).

### 9.3 The weighted fixed point

**Verdict — CORRECT WITH REPAIR.**

Lines 418–420.

The weighted contraction estimate is valid.

Let

\[
A=\sup e^{c'\tau}|\delta\nu|,
\qquad B=\sup|\delta\vartheta|.
\]

The estimates have the form

\[
A_{\rm new}\leq C\epsilon(A+B),
\qquad
B_{\rm new}\leq CA+C\epsilon B.
\]

With norm \(A+\sqrt\epsilon B\), the contraction constant is \(O(\sqrt\epsilon)\).

The integrability of the angular equation follows from the decay of \(b\) and the metric perturbation.

There is a minor geometric omission. The variable \(b\) is a covector in \(T^*_\vartheta S^2\). Embedding the angular position in \(\mathbb R^3\) does not by itself trivialize this cotangent variable.

A clean repair uses finitely many angular charts with uniform bounds. The angular displacement is \(O(\epsilon)\), so an orbit starting in a smaller chart remains in an enlarged chart. Alternatively one can use the round metric to embed tangent covectors and extend the full vector field with its tangency conditions.

The fixed points agree on overlaps by uniqueness.

### 9.4 Regularity and the recovered derivative

**Verdict — CORRECT.**

Lines 421–423.

The spatial Hölder estimate follows from

\[
H^2(\mathbb R^3)\hookrightarrow C^{0,1/2}.
\]

The time Hölder estimate follows from the interpolation inequality

\[
\|f\|_\infty
\leq C\|f\|_{H^1}^{1/2}\|f\|_{H^2}^{1/2},
\]

applied to a time difference.

The derivative equations for the weighted fixed point have the same invertible linear part. Their forcing terms obey the claimed decay bounds.

The normalized phase graph therefore has \(k-3\) derivatives.

The canonical one-form argument is correct after restriction to the characteristic manifold.

For the normalized form \(\widehat\alpha=\alpha/\zeta_\xi\), invariance gives

\[
\widehat\alpha(v)
=
\frac{\zeta_\xi(\tau)}{\zeta_\xi(\tau_0)}
\widehat\alpha(D\varphi\,v).
\]

The first factor tends exponentially to zero. Tangent variations along the graph remain bounded.

Thus \(\widehat\alpha\) annihilates the graph.

Consequently,

\[
\partial_Aa=-b_A,\qquad
\partial_\tau a=-\frac{\zeta_\tau}{\zeta_\xi}.
\]

The right sides have \(k-3\) derivatives and decay.

This gives the additional derivative of \(a\).

The claimed \(C^{k-2}\) regularity is justified.

### 9.5 Identification with the causal boundary

**Verdict — CORRECT.**

Lines 424–427.

The minimum of \(d\mathcal V\) over normalized future causal vectors varies smoothly in the relevant region. The spatial covector being minimized is nonzero.

For the background,

\[
m=\mu(\xi-1).
\]

For the perturbation, nullness gives \(m=0\) on the constructed graph. The radial derivative remains positive.

Therefore

\[
m=(\mu+O(\epsilon))\mathcal V.
\]

The exterior and interior comparison inequalities are correct.

The inward timelike continuation from \(\xi\leq3/4\) has a uniform timelike margin.

A point on the graph cannot enter the interior by any future causal curve.

The conclusion concerns the causal past computed inside the evolved region. This is now explicitly stated.

No global causal conclusion outside the evolved region follows.

### 9.6 Curvature blow-up

**Verdict — CORRECT.**

Line 428.

If the central scalar were constant, antiperiodicity would make it zero.

For a regular analytic spherical solution, the radial power-series recursion for the scalar wave equation determines successive even radial coefficients from the earlier coefficients and their time derivatives.

Vanishing central data for every time would therefore force the scalar to vanish identically.

The RT solution has nonzero scalar field. Hence there is a phase \(\tau_*\) with

\[
\partial_\tau\phi_1(\tau_*,0)\neq0.
\]

All spatial derivatives of first order vanish at the center by spherical symmetry.

At the corresponding repeated phases,

\[
R_1(\tau_*+2\pi j,0)
=-c_*e^{2\Lambda(\tau_*+2\pi j)}.
\]

The perturbative error is relatively \(O(\epsilon e^{-c'\tau})\).

Thus the scalar curvature is unbounded along a finite-proper-time curve.

This supplies the missing central nonvanishing argument.

### 9.7 The affine tangent and lapse

**Verdict — CORRECT WITH REPAIR.**

Lines 431–432.

The lapse calculation is correct, but I would display the deterministic conformal factor.

Let the physical affine tangent be

\[
\mathcal K=g^{-1}\zeta.
\]

With \(\underline Lu=1\),

\[
\mathcal K^ \tau
=e^{2\Lambda\tau}\zeta_\xi
\,A(\widehat g,a,b),
\]

where \(A\) is smooth and bounded away from zero.

Also,

\[
\frac{du}{d\tau}=e^{-\Lambda\tau}B(\tau),
\]

where \(B\) is positive and periodic.

Therefore

\[
\log\omega
=-\Lambda\tau-\log|\zeta_\xi|
+\text{bounded smooth term}
+\text{generator constant}.
\]

This is the precise version of step 1.

The explicit \(-\Lambda\tau\) cancels in the background difference.

The derivative of the difference uses only the first metric derivatives and the normalized phase graph. Its integral from \(\tau\) to infinity gives

\[
\log(\omega/\omega_1)
=O_{C^{k-3}}(\epsilon e^{-c'\tau}).
\]

This calculation is sound.

### 9.8 Construction of the null coordinates

**Verdict — CORRECT WITH REPAIR.**

Line 433.

The prescribed \(u\) on \(N\) has nonzero generator derivative. This selects the transverse null branch of the eikonal equation.

The outgoing hypersurfaces are therefore locally well defined around each cut.

The initial data for \(v\) on the first outgoing hypersurface can be chosen so that the normal derivative at its intersection with \(N\) has the required angle-dependent positive factor.

This selects the incoming eikonal branch and realizes the free affine normalization.

The resulting \(v=0\) hypersurface coincides with \(N\).

For extension along any compact generator interval, absence of intersections of the distinguished generators is needed. The proof gives this through the angular diffeomorphism.

One should also mention local nondegeneracy of the neighboring characteristic map. The original angular Jacobian is invertible. The additional transverse variation is independent because the optical covector pairs nontrivially with it, and this pairing is transported along the null geodesic flow.

This prevents loss of rank at the distinguished hypersurface. Compactness then provides a sufficiently small neighborhood of each finite segment.

The neighborhood may shrink toward the endpoint. This is sufficient for the intrinsic estimates.

At \(k=5\), one obtains an initial optical function of class \(C^2\). This is sufficient for the intrinsic quantities used here. Higher transverse regularity should not be inferred.

### 9.9 The second fundamental form normalization

**Verdict — WRONG as written.**

The first failing line is **435**.

The text defines

\[
\underline\chi(X,Y)
=g(\nabla_X\underline L,Y),
\qquad
\chi(X,Y)=g(\nabla_XL,Y),
\]

where

\[
\underline Lu=1,\qquad
g(L,\underline L)=-2\Omega^2.
\]

But line 410 requires

\[
r\Omega\operatorname{tr}\underline\chi+2
=O(\epsilon e^{-ct}).
\]

These conventions are incompatible.

#### 9.9.1 Counterexample using the background

On the exact spherical background,

\[
u=-r,\qquad \underline Lu=1.
\]

Thus

\[
\underline Lr=-1.
\]

With the definition on line 435,

\[
\operatorname{tr}\underline\chi
=\frac{2\underline Lr}{r}
=-\frac2r.
\]

It follows that

\[
r\Omega\operatorname{tr}\underline\chi+2
=2(1-\Omega).
\]

The background lapse satisfies

\[
\Omega^2\asymp e^{-\kappa t}.
\]

Hence the displayed quantity tends to \(2\).

For the background perturbation one has \(\epsilon=0\). The claimed bound would force the quantity to vanish identically.

This is a direct counterexample.

#### 9.9.2 Repair

Define the normalized null second fundamental forms by

\[
\boxed{
\begin{aligned}
\underline\chi(X,Y)
&=g(\nabla_X(\Omega^{-1}\underline L),Y),\\
\chi(X,Y)
&=g(\nabla_X(\Omega^{-1}L),Y).
\end{aligned}}
\]

Since \(X,Y\) are tangent to the cut, these equal

\[
\Omega^{-1}g(\nabla_X\underline L,Y),
\qquad
\Omega^{-1}g(\nabla_XL,Y).
\]

Then

\[
r\Omega\operatorname{tr}\underline\chi=-2
\]

on the background, exactly as required.

The normalized null pair has inner product \(-2\). This is the convention consistent with the weighted quantities in CONE_GENERAL.md.

Equivalently, retain the unnormalized definitions and change the weights everywhere. The incoming quantity would use \(r\), and the outgoing quantity would use \(r\Omega^{-2}\).

I recommend the first repair.

### 9.10 Tensor norms and rescaled geometry

**Verdict — CORRECT WITH REPAIR.**

The angular one-form convention

\[
|\eta|_{r^{-2}\gamma}=r|\eta|_\gamma
\]

is correct.

For the section metric itself, the difference

\[
r^{-2}\gamma-\gamma_{\mathbb S^2}
\]

must be measured in a fixed round frame or with the rescaled section metric.

It cannot also be evaluated as an unweighted covariant two-tensor in the physical orthonormal frame. That would introduce another factor \(r^{-2}\).

This should be stated separately from the physical-frame convention for the scale-weighted connection coefficients.

With the repaired null normalization, the scale-invariant quantities can be expressed through

\[
r^{-2}\gamma,\qquad
r\underline L,\qquad
r\Omega^{-2}L,\qquad
\log(\omega/\omega_1),
\]

the rescaled metric and their tangential derivatives.

They have \(k-3\) derivatives before taking the connection derivative. The connection quantities have \(k-4\).

The normal connection identity for the torsions requires only tangential differentiation of the normalized null frame, together with the angular lapse gradient.

The derivative count survives.

### 9.11 The blueshift exponent

**Verdict — CORRECT.**

The background affine tangent has weight

\[
|\mathcal K_1^\tau|
\asymp e^{(2\Lambda-\mu)\tau}.
\]

The normalized coordinate tangent has weight

\[
|\underline L_1^\tau|
\asymp e^{\Lambda\tau}.
\]

Therefore

\[
\omega_1
=e^{-(\Lambda-\mu)\tau}
\times\text{positive periodic factor}.
\]

Since \(t=\Lambda\tau+O(1)\),

\[
\log\omega_1+\kappa t=O(1).
\]

The decaying lapse difference preserves the bounded remainder.

The same \(\kappa\) holds for all generators.

The warning in Section 6.3.2 is also correct. A uniformly small persistent error in the logarithmic derivative would allow a secular change of exponent.

### 9.12 Conclusion on Theorem 5

The geometric construction is convincing.

The causal boundary, central curvature blow-up, recovered derivative, optical normalization and asymptotic lapse exponent all survive scrutiny.

The statement that the cone belongs to the precise class in CONE_GENERAL.md fails under the second fundamental form definitions printed in Section 6.3.

After the normalization repair and the explicit convention for the rescaled section metric, I would accept the intended theorem.

---

## 10. The weakened conditional Theorem 4

### 10.1 Lemma 7.0

**Verdict — CORRECT.**

Lines 447–450.

For

\[
\sigma_{ab}=\frac12\mathcal L_Wg_{1,ab},
\]

the differentiated Killing equation gives

\[
\nabla_a\nabla_bW_c
=
\nabla_a\sigma_{bc}
+\nabla_b\sigma_{ac}
-\nabla_c\sigma_{ab}
+\mathrm{Riem}\cdot W.
\]

On the initial slice, the spatial and mixed second derivatives of \(W\) are controlled by derivatives of the gauge perturbation and lower derivatives of \(W\).

The time derivative of the tensor perturbation is part of its Cauchy data.

Thus

\[
\|W\|_{H^{k+1}\times H^k}
\leq
C\left(
\|\mathfrak g_W\|_{X^k}
+\|W\|_{H^k\times H^{k-1}}
\right).
\]

Compactness of the lower embedding gives a finite-dimensional kernel and closed range by the standard compactness argument.

The residual wave equation is preserved by the half-period transformation. The scalar sign is exactly the sign required for \(W\phi_1\).

The asserted closed invariant gauge subspace follows.

### 10.2 The symmetry modes

**Verdict — CORRECT.**

Lemma 7.1 establishes independence of scaling and scalar shift modulo residual gauge.

The argument using spherical averaging is legitimate since averaging preserves the relevant linear equations and the spherical targets.

For a scalar-shift gauge representative, the averaged vector field would have to differentiate the periodic central scalar to a nonzero constant. This is impossible at a central critical point.

For a scaling gauge representative, the averaged vector field must vanish on the central curve wherever the scalar derivative is nonzero. Continuity then forces vanishing on the whole curve. Its tangential derivative vanishes there as well, contradicting the required homothety equation on the central time direction.

The use of distinct multipliers separates the two modes.

### 10.3 Lemma 7.2 and the two balls

**Verdict — CORRECT WITH REPAIR.**

Lines 460–461.

For a normalized causal curve in the background,

\[
\frac{d\xi}{d\tau}\geq\mu(\xi-1).
\]

If the endpoint lies in \(B'\), its earlier radius satisfies

\[
\xi(0)-1
\leq e^{-\mu T}(\xi_1'-1)
\]

whenever the curve remains in the exterior collar.

Choosing \(T=2\pi m\) sufficiently large yields the required domain of dependence.

Thus

\[
S'^m=\mathsf A\mathsf R,\qquad
S^m=\mathsf R\mathsf A.
\]

The intertwining relation follows. In fact, since restriction is surjective,

\[
S'\mathsf A\mathsf R
=S'^{m+1}
=\mathsf A S\mathsf R
\]

implies

\[
S'\mathsf A=\mathsf A S.
\]

The injection argument for nonzero generalized eigenvalues is correct.

There is a small error in the surjectivity argument. For arbitrary \(z\neq0\), the generalized eigenspace need not have been proved finite-dimensional. Theorem 2 proves finite dimensionality only in the specified exterior spectral region.

The repair is elementary.

On \(\ker(S-z)^j\), write \(S=zI+N\) with \(N^j=0\). Then

\[
S^{-1}
=z^{-1}\sum_{i=0}^{j-1}(-N/z)^i
\]

on that space.

This proves invertibility there without any dimension assumption.

For constrained eigenvectors, extend arbitrary data and use propagation of the constraints in the relevant domain of dependence.

For gauge eigenvectors, extend the Cauchy data of the generating vector field, solve its wave equation and then form the gauge perturbation. Domain dependence identifies the result with \(\mathsf A\) applied to the original gauge data.

This proves the needed compatibility. The finite-dimensional qualification can simply be removed from this proof.

### 10.4 The revised mode hypothesis

**Verdict — CORRECT.**

The formulation of (M′) now uses the quotient of the generalized exceptional spectral space.

This resolves the Jordan-block objection.

A gauge eigenvector and a physical generalized eigenvector can form a single Jordan block. The quotient may nevertheless have a simple physical eigenvalue.

The proof requires a basis whose images span the quotient, together with a basis of the gauge intersection.

Such a basis exists under (M′).

There is no requirement that \(Y\) itself be an eigenvector of the full reduced map.

### 10.5 The quotient spectral projection

**Verdict — CORRECT WITH REPAIR.**

Line 497.

Since \(\mathcal G\) is closed and invariant, the exterior resolvent preserves it by the same argument as for \(Z\).

Therefore the exterior Riesz projection preserves \(\mathcal G\), and

\[
\widehat P\mathcal G
=\mathcal G\cap E_0.
\]

The induced finite-dimensional spectral block on the quotient is \(E_0/\mathcal G_0\).

For completeness, one should explicitly split

\[
Z=E_0\oplus Z_{\rm rem},
\qquad
\mathcal G=\mathcal G_0\oplus
(\mathcal G\cap Z_{\rm rem}).
\]

The complementary quotient block has spectral radius bounded by that of the complementary original block.

This proves the claimed correspondence of generalized exceptional spaces and algebraic multiplicities on the quotient.

The remaining physical spectral computation is genuinely open.

### 10.6 Wave-map coordinates

**Verdict — CORRECT WITH REPAIR.**

Lines 475–478.

Equation (7.2) is the wave-map equation because the original metric satisfies

\[
g^{ab}(\Gamma(g)-\Gamma(g_1))^c_{ab}=0.
\]

Consequently the identity map is a wave map for every original solution in the stated gauge.

The linearization in the map variable at the background identity is the Jacobi operator

\[
\Box_1W+\mathrm{Ric}_1(W).
\]

The choice of the initial flow of \(-W_v\) gives the correct sign for the eventual pushforward perturbation.

The semilinear equation has the required local regularity with the given metric coefficients.

There is a minor domain detail. The time-one flow of the spacetime vector field must be defined in a slightly larger collar than the region where the map is used. This follows by choosing nested balls and shrinking the time interval.

For the selection argument, continuity is required jointly in \(p,v,\sigma,c_\phi\), for fixed \(f\).

The text explicitly mentions continuity in \(v\). Joint continuity follows from the same energy estimates, together with continuous dependence of \(g\) on the initial data and of the wave-map solution on the metric coefficients.

This should be written.

### 10.7 The estimate for the wave-map remainder

**Verdict — CORRECT.**

Line 481.

Write

\[
F_v=\operatorname{id}-W_v+\mathcal P_v.
\]

The pure metric variation of the wave-map operator at the identity vanishes because the identity solves the equation for each gauged metric.

The remaining source consists of quadratic terms in the map perturbation and terms involving the small metric difference multiplying derivatives of the map perturbation.

The highest such term has the form

\[
(g-g_1)\partial^2(F_v-\operatorname{id}).
\]

The \(H^{k+2}\) estimates give the necessary \(H^k\) source bound for the one-derivative-lower wave estimate.

The initial data of \(\mathcal P_v\) are quadratic in \(v\), since they come from the time-one flow of a smooth finite-dimensional vector field.

Thus

\[
\|\mathcal P_v\|_{H^{k+1}}
\leq C\bigl(|v|^2+\epsilon|v|\bigr).
\]

There is enough regularity for the claimed remainder.

### 10.8 Expansion (7.3)

**Verdict — CORRECT.**

Lines 479–486.

The transport of the smooth background has the expansion

\[
(F_v)_*g_1
=g_1+\mathcal L_{W_v}g_1+O(\epsilon^2)
\quad\text{in }H^k.
\]

The positive Lie derivative sign agrees with pushforward by a map whose first variation is \(-W_v\).

For the perturbation \(G=g-g_1\), Sobolev composition and the integral formula for a small displacement give

\[
\|(F_v)_*G-G\|_{H^k}
\leq C\|F_v-\operatorname{id}\|_{H^{k+1}}
\|G\|_{H^{k+1}}.
\]

The right side is \(O(\epsilon^2)\).

The same applies to the scalar.

At \(v=0\), Taylor expansion of the constraint chart gives

\[
\Psi(\Pi\mathcal D_p+f)
=p\partial_p\mathcal D_0+f+O(\epsilon^2).
\]

Scaling contributes \(-2\sigma\mathsf S\), and scalar shift contributes \(-c_\phi\mathsf C\).

The spacetime trace estimate is

\[
H^k\longrightarrow
H^{k-1/2}\times H^{k-3/2}
\subset X^{k-1}.
\]

One obtains exactly

\[
u_0(\theta)
=f+p\partial_p\mathcal D_0
+\sum_i v_i\mathfrak g_{W_i}
-2\sigma\mathsf S-c_\phi\mathsf C
+O(\epsilon^2)
\]

in \(X^{k-1}\).

The loss of derivatives in moving the initial slice has been paid for by the stronger data assumption.

### 10.9 Selection of the parameters

**Verdict — CORRECT.**

Lines 488–489.

The quotient transversality assumption gives invertibility of the finite-dimensional linear map \(\mathsf L\).

The parameter radius \(C_0\epsilon\) is chosen first. Its constant can be taken large enough to dominate the initial offset \(Pf\).

Subsequently choose \(\epsilon\) small enough to absorb the quadratic remainder, whose constant can depend on \(C_0\).

The initial unstable bound is \(\epsilon\). The initial total and complementary data can have size \(C\epsilon\), with \(C\) depending on \(C_0\).

This is sufficient for the bootstrap.

The degree on the initial parameter domain is the sign of \(\det\mathsf L\). The later degree induction is unchanged.

There is no circular choice of constants.

### 10.10 The revised geometric conclusion

**Verdict — CORRECT.**

The theorem now controls the change of coordinates only near the initial slice.

That is what the argument proves.

The transformed data have a future development in their own gauge and coordinates. Local geometric uniqueness identifies this development with the original solution on the common initial neighborhood.

Nothing establishes a uniformly small coordinate change along the entire future development.

Version 2 correctly removes that assertion.

Subject to the preceding repairs, I would accept Theorem 4 as an implication from (M′).

---

## 11. External results checked against primary sources

### 11.1 Gérard's microlocal defect measure theorem

**Verdict — CORRECT WITH REPAIR to the quotation.**

I located the original paper, [Patrick Gérard, *Microlocal defect measures*, Communications in Partial Differential Equations 16 (1991)](https://doi.org/10.1080/03605309108820822), and inspected the [available reproduction of Section 1 and Theorem 1](https://www.scribd.com/document/1065787203/Microlocal-Defect-Measures).

The original theorem is more general in its fiber space. It treats weakly convergent sequences in local \(L^2\) with values in a separable Hilbert space. Its operator-valued measure is positive and trace-class valued.

For finite-dimensional fibers, this gives exactly the positive Hermitian matrix measure used in Section 3.4.

The original test operators have compactly supported kernels.

The quotation in line 54 refers only to compact support of the principal symbol. Taken without any further localization, that is too broad.

For example, let \(A\) be a nonzero translation-invariant smoothing Fourier multiplier on \(\mathbb R^n\). Its principal symbol of order zero is zero. Take \(u_j\) to be translates of one fixed compactly supported function escaping to infinity.

Then \(u_j\rightharpoonup0\), while

\[
\langle Au_j,u_j\rangle
\]

can be a nonzero constant.

A principal-symbol-only formula for such unrestricted operators would give zero.

The repair is to state the compact-kernel version of Gérard's theorem. The concrete proof already localizes its tests and satisfies this requirement.

The use of Gérard's theorem is sound.

### 11.2 Nussbaum's formula

**Verdict — CORRECT.**

The original article is [Roger D. Nussbaum, *The radius of the essential spectrum*, Duke Mathematical Journal 37 (1970), 473–478](https://doi.org/10.1215/S0012-7094-70-03759-2).

I could locate its bibliographic record and publisher entry. I could not retrieve a readable copy of the original six pages through the available web interface.

I therefore cannot claim direct verification of the precise wording of the 1970 theorem.

I did verify Nussbaum's own later account, with Mallet-Paret, in [*Generalizing the Krein–Rutman theorem, measures of noncompactness and the fixed point index*](https://sites.math.rutgers.edu/~nussbaum/Pubs/krein100122.pdf#page=5). It states the finite algebraic multiplicity conclusion outside the essential spectral radius and discusses the original formula in terms of the Kuratowski measure of noncompactness, explicitly referring to the 1970 paper in [the discussion on page 10](https://sites.math.rutgers.edu/~nussbaum/Pubs/krein100122.pdf#page=10).

The compact-operator-distance formula in version 2 is independently correct.

Indeed, in the Calkin algebra,

\[
r([S])
=
\lim_{n\to\infty}\|[S]^n\|^{1/n}
=
\lim_{n\to\infty}
\left(\inf_{K\text{ compact}}\|S^n-K\|\right)^{1/n}.
\]

Outside this radius, \(z-S\) is Fredholm. The index is zero by connectedness and invertibility at infinity.

The analytic Fredholm theorem gives isolated poles with finite-rank principal parts. On a closed annulus outside the essential radius, there are finitely many.

This is sufficient for every spectral conclusion used here.

I recommend retaining the direct proof and treating Nussbaum as historical attribution. The precise formulation of the original article is unnecessary for the argument.

### 11.3 Coifman–Meyer

**Verdict — CORRECT.**

I checked the original Coifman–Meyer monograph [*Au-delà des opérateurs pseudo-différentiels*, Astérisque 57, Proposition 7 in the proof of Theorem 17](https://www.numdam.org/item/AST_1978__57__1_0.pdf#page=110).

It treats a classical pseudodifferential operator of order one and multiplication by a Lipschitz function. It establishes boundedness of the commutator on \(L^2\).

I also inspected their original article [*Commutateurs d'intégrales singulières et opérateurs multilinéaires*, Annales de l'Institut Fourier 28 (1978), 177–202](https://www.numdam.org/item/AIF_1978__28_3_177_0.pdf#page=2).

The estimate used in version 2 is correct for the localized classical operators occurring in the proof.

Apply the scalar theorem entry by entry. The principal metric coefficient is scalar on the fiber, so there is no additional order-one matrix commutator.

The dependence

\[
\|[A,m]\|_{L^2\to L^2}
\leq C_A\|m\|_{W^{1,\infty}}
\]

is sufficient and valid.

This removes the external-reference concern for the crucial commutator step.

---

## 12. Remaining defects

### 12.1 Defects affecting the literal correctness of claims

| Location | Defect | Required repair |
|---|---|---|
| 54 | Gérard quotation permits unrestricted operators with compact principal symbol. | Require compact kernel or equivalent localization. |
| 68, 99–102 | Fixed torus construction is used as though it automatically gave finite-energy Euclidean evolution for arbitrary \(T\). | Work on the torus throughout, or choose the torus size depending on \(T\). |
| 152–155 | Symmetry and scalar-bundle structure of the principal coefficient are implicit. | Add explicit assumptions. |
| 275 | The stronger spectral inequality is imposed even for existence-only applications at \(k\geq6\). | Require it only for the difference and graph assertions. |
| 305 | The intermediate quadratic source estimate omits the lower velocity norm. | Use the lower Cauchy-data norm. |
| 373 | Moving the initial phase is asserted to suffice for the analytic nonspherical proof. | Use the certificate at the original phase, or supply the short-time argument. |
| 386 | The multiplicity assertion should exclude \(\epsilon=0\). | State \(0<\epsilon\leq\epsilon(\eta,N)\). |
| 389 | The data-size normalization and negative-time curvature expansion are implicit. | Rescale the profile ball and invoke the local two-sided source estimate. |
| 390 | The compactness argument assumes a sufficiently canonical perturbed radial plane. | Use the non-null Ricci direction and the isolated timelike Weyl eigendirection. |
| 390 | Dependence of the isometry on the source metric is suppressed. | Add the \(O(\epsilon)\) source-metric term in the ODE stability estimate. |
| 392 | The local comparison relation is treated as an equivalence relation. | Use the directed-graph independent-set argument. |
| 387, 16 | Counting is used to exclude finite continuous parameterizations. | Replace the claim by a defined topological statement and prove it separately. |
| 410, 435 | The second fundamental form definitions and the weights disagree. | Normalize both null normals by \(\Omega^{-1}\) in the definitions of \(\chi,\underline\chi\). |
| 410, 434 | The norm of the rescaled section metric is insufficiently distinguished from physical frame norms. | Use the round or rescaled section metric for this particular tensor. |
| 461 | Arbitrary nonzero generalized eigenspaces are called finite-dimensional. | Use the finite nilpotent inverse formula on \(\ker(S-z)^j\). |

### 12.2 Details that should be added for a fully written proof

These are shorter omissions.

1. Verify the operator-norm Lipschitz bounds for the first derivatives of the Andersson–Moncrief coefficient maps.
2. State the separate smooth-coefficient linear well-posedness argument for \(k=1,2\).
3. Specify the positive localized energy density and its approximation at energy regularity.
4. Insert the compact initial spatial cutoff in the defect-measure integral.
5. State the structural linear assumptions accompanying (H1)–(H21).
6. Write the final chart absorption for the bounded-orbit graph.
7. Specify angular cotangent coordinates in the cone fixed-point argument.
8. Display the deterministic conformal factor in the affine lapse formula.
9. State the transverse nondegeneracy argument for the optical coordinate construction.
10. Write the joint continuity in the finite-dimensional parameters of Theorem 4.
11. State the direct decomposition that identifies the quotient exceptional spectrum.

### 12.3 Computational qualifications

The certificate should preferably verify its expected hash and field dimensions automatically.

I found no need to increase its working precision, change its error allocation, refine its grids, or weaken any of its three rational thresholds.

I have not independently reproduced the run.

### 12.4 Questions correctly left open

The following are outside the proved conclusions.

- The actual dimension of the unstable physical spectral space.
- Hypothesis (M′).
- A validated exclusion of all additional physical multipliers.
- An effective upper angular cutoff.
- A global coordinate comparison in Theorem 4.
- Uniqueness of the tuned physical parameter.
- Nonroundness of the perturbed singular cone.
- An existence theorem over the full complementary ball in Theorem 3′.
- Extension to unrestricted asymptotically flat initial data.
- Any conclusion about cosmic censorship.

The absence of these results does not invalidate the finite-codimension stability theorem.

---

## 13. Strongest statement I would sign

Assume the Reiterer–Trubowitz existence and error theorem, together with the reference-data certificate for the nontrapping inequality.

Let

\[
s_j=3\kappa-(j-\tfrac32)(1-\kappa),
\qquad
\kappa=1-\frac{\mu}{\Lambda}.
\]

Consider the identified echoing solution and the reduced Einstein–massless scalar equations in the stated background wave-map gauge, on a ball extending strictly beyond the past cone.

Then the following conclusions hold.

**13.1 Linear evolution.** For every integer \(k\geq1\), the linearized half-period map on \(H^k\times H^{k-1}\) has essential spectral radius at most \(e^{Ks_k}\). Its exceptional exterior spectral spaces have the stated finite-dimensionality, angular finiteness and regularity compatibility properties.

**13.2 Nonlinear existence.** For every \(k\geq5\) and admissible multiplier-free rate

\[
e^{Ks_{k-1}}<\rho<1,
\]

there is a finite-dimensional exceptional space \(E\) in the linearized constraint manifold. Every sufficiently small complementary datum \(f\) admits a correction \(b\in E\) with

\[
|b|\leq C\|f\|_k^2.
\]

The corresponding constrained solution exists throughout the future similarity-time evolution and satisfies

\[
\|(U,\partial_\tau U)(\tau)\|_{X^k}
\leq C\|f\|_k\rho^{\tau/(2\pi)}.
\]

**13.3 Lipschitz graph.** For \(k\geq6\) and

\[
\rho>e^{Ks_{k-2}},
\]

the correction is unique in the stated decay class. It defines a graph over a strong-topology ball, and

\[
|\beta(f)-\beta(f')|
\leq C\epsilon\|f-f'\|_{k-1}.
\]

The graph is tangent at zero to the complementary linearized subspace.

**13.4 Bounded orbits.** For \(k\geq6\), all sufficiently small constrained forward orbits that remain uniformly small lie in one Lipschitz graph over a subset of the complement of the spectral space with \(|z|>1\). The Lipschitz constant is \(O(\epsilon)\). No convergence rate is required.

**13.5 Physical solutions.** These families contain genuinely nonspherical spacetimes. Their linearized physical quotient has infinite dimension. The nonlinear families admit arbitrarily high-dimensional continuous subfamilies of pairwise inequivalent solutions, using the additional geometric argument in Section 7.9 of this report.

**13.6 Cone geometry.** The central curve has finite proper time and unbounded curvature. Its causal past boundary inside the evolved region is a \(C^{k-2}\) null hypersurface. With consistently normalized null second fundamental forms, its scale-invariant intrinsic data converge with \(k-4\) derivatives and exponential decay in cone time. The lapse has the same mean exponent \(\kappa\) on every generator.

**13.7 Conditional physical tuning.** Assuming (M′), the one-parameter tuning statement of the weakened Theorem 4 holds, with local control of the initial coordinate transformation and convergence in the resulting development's coordinates.

These conclusions do not determine the physical codimension.

---

## 14. Probabilities

I distinguish the mathematical validity of a statement from the literal completeness of the document.

The following are my subjective probabilities that the specified theorem is true with its stated substantive hypotheses and conclusions, and that the present argument survives specialist scrutiny with only local repairs. They are conditional on the RT theorem and the reported certificate being authentic and correctly executed.

| Statement | Probability |
|---|---:|
| Theorem 2, full coupled system | **97%** |
| Theorem 3(i), existence for \(k\geq5\) | **94%** |
| Theorem 3(ii)–(iii), Lipschitz graph for \(k\geq6\) | **92%** |
| Theorem 3′, bounded-orbit graph | **94%** |
| Theorem 5, intended geometric statement after consistent normalization | **94%** |
| Theorem 5, literally including the definitions on line 435 | **0%** |

The last figure follows from the explicit background counterexample. It is independent of any uncertainty about the nonlinear PDE argument.

For context, I assign approximately **91%** to the weakened conditional Theorem 4 as an implication from (M′). This assigns no probability to (M′) itself.

**Final assessment.** Version 2 appears to contain the essential ingredients of a valid finite-codimension nonlinear stability proof without symmetry. The most serious analytic concern from version 1, the uniform high-frequency estimate, has been addressed successfully. The new difference argument also withstands detailed examination. I recommend another revision focused on the normalization of the cone geometry, the precise meaning and proof of nonlinear infinite-dimensionality, and the smaller explicit repairs listed in Section 12.
# Referee report on INTERIOR_PROOF.md

## 0. Overall verdict

**The manuscript is substantially stronger than INTERIOR.md. I would recommend revision before accepting it as a complete proof.**

I find the main mathematical strategy convincing. In particular, I think the author has overcome the principal difficulty identified in REVIEW_INTERIOR_ASTRA.md. The argument using a spacetime defect measure, a localized energy, and averaging at the final time can give the required estimate with a constant independent of the number of periods.

There is an error in the time intervals in that argument. It has a short repair.

I find no counterexample to the principal assertions of Theorems 1, 2, 3, or 5. I find a genuine remaining gap in the formulation and proof of Theorem 4. There are also several places where the hypotheses of an auxiliary result need to be stated more carefully.

My assessment is as follows.

| Result | Verdict |
|---|---|
| Theorem 1, nontrapping | CORRECT WITH REPAIR, subject to verification of the numerical certificate |
| Proposition 3.1, transport exponent | CORRECT WITH REPAIR |
| Lemma 3.2, defect-measure transport | CORRECT WITH REPAIR |
| Proposition 3.3, uniform high-order estimate | CORRECT WITH REPAIR |
| Theorem 2, essential spectral radius | CORRECT WITH REPAIR |
| Lemma 4.1, constraint right inverse | CORRECT |
| Lemma 4.2, constraint chart | CORRECT |
| Theorem 3(i), existence | CORRECT WITH REPAIR |
| Theorem 3(ii), uniqueness and Lipschitz dependence | CORRECT WITH REPAIR |
| Proposition 5.1, nonspherical interiors | CORRECT WITH REPAIR |
| Theorem 5, cone geometry | CORRECT WITH REPAIR |
| Lemma 7.1, symmetry modes | CORRECT |
| Theorem 4, conditional one-parameter result | GAP in the stated coordinate conclusion |
| Hypothesis (M′) | Unproved |

Throughout this report, CORRECT WITH REPAIR means that I can supply a local repair without introducing another substantial mathematical hypothesis. GAP means that I cannot justify the inference from what is written.

Line numbers refer to the 449-line version of `INTERIOR_PROOF.md` in the current directory.

I read the complete manuscript, the relevant earlier reviews, the relevant portions of `INTERIOR.md`, `CONE_GENERAL.md` and `RIGOR.md`, and the scripts and logs in the two permitted subdirectories.

I respected the directory restriction. In particular, I did not inspect `review_interior/check.py`, the RT data loader in `rigor/`, or the local copy of the RT reference data. This limits my independent certification of the computer-assisted assertions. I distinguish that limitation from defects in the mathematical argument.

---

# 1. Transport and the high-frequency exponent

## 1.1 The reduced equations, lines 57–67

**Verdict — CORRECT.**

The choice of reduced scalar equation is important.

Write

\[
V^c=g^{ab}\bigl(\Gamma^c_{ab}(g)-\Gamma^c_{ab}(g_1)\bigr).
\]

Then

\[
\Box_g\phi
=g^{ab}\nabla^1_a\nabla^1_b\phi-V^c\partial_c\phi.
\]

Consequently, equation (2.2) implies

\[
\Box_g\phi=-V^c\partial_c\phi.
\]

This is exactly the identity needed in the gauge propagation argument.

The linearization of (2.2) is

\[
\Box_1\varphi
=H^{ab}\nabla^1_a\nabla^1_b\phi_1.
\]

There are no derivatives of \(H\) on the right.

The linearization of the reduced Einstein equation has first-order scalar coupling

\[
-4\bigl(
\partial_a\phi_1\partial_b\varphi+
\partial_b\phi_1\partial_a\varphi
\bigr).
\]

The remaining curvature and matter terms are of order zero in \(H\).

The author has correctly repaired the defect in the earlier manuscript.

## 1.2 The complete first-order transport matrix

**Verdict — CORRECT WITH REPAIR at line 95.**

I give the matrix explicitly since it is central to the claim.

Put

\[
G^{cd}=\widehat g_1^{cd},\qquad
p=G^{cd}\zeta_c\zeta_d,\qquad
q=\partial_{\zeta_\tau}p.
\]

Let \(\omega_c\) denote the connection matrix of \(\nabla^1\) on covariant symmetric two-tensors. Thus

\[
(\omega_c H)_{ab}
=-\Gamma^e_{ca}H_{eb}-\Gamma^e_{cb}H_{ae}.
\]

Define

\[
d^j
=G^{cj}\partial_c\log\left(e^{-2\Lambda\tau}
\sqrt{|\det\widehat g_1|}\right).
\]

In coordinate divergence form the scalar diagonal block is

\[
\ell_s=d^j\zeta_j.
\]

The tensor block for the rescaled perturbation \(h\) is

\[
\ell_h
=\ell_s I+
2G^{cj}\zeta_j
\bigl(\omega_c-2\Lambda\,\delta_c^\tau I\bigr).
\]

The off-diagonal scalar-to-tensor block is

\[
(B(\zeta)v)_{ab}
=4\bigl(
\partial_a\phi_1\,\zeta_b+
\partial_b\phi_1\,\zeta_a
\bigr)v.
\]

The precise sign of this last block depends on the convention for moving the right side of (2.3) to the left. With the conventions in the manuscript the displayed sign is positive.

The full matrix is

\[
\ell=
\begin{pmatrix}
\ell_h & B(\zeta)\\
0 & \ell_s
\end{pmatrix}.
\]

In particular, the lower-left block vanishes.

There is a small error in line 95. The coefficient \(B\) is antiperiodic under a half-period translation. It is periodic under a full-period translation. Alternatively, the full matrix is equivariant under the scalar sign involution

\[
J=\operatorname{diag}(I_{10},-1).
\]

Thus

\[
\ell(\tau+2\pi)=J\ell(\tau)J^{-1}.
\]

This suffices for every compactness and amplification argument in Section 3. The author already understands the sign convention elsewhere in the manuscript.

For clarity, the passage to the rescaled unknown is essential. Omitting the term \(-2\Lambda\delta_c^\tau I\) in the tensor connection would give the wrong exponent.

## 1.3 Lemma 3.2, step 1, line 129

**Verdict — CORRECT WITH REPAIR.**

Gérard's theorem is applicable.

The relevant original source is [Patrick Gérard, *Microlocal defect measures*, Theorem 1](https://doi.org/10.1080/03605309108820822). I also checked the original theorem in an accessible text reproduction and compared it with [Tartar, *H-measures*, Theorem 1.1](https://doi.org/10.1017/S0308210500020606).

Gérard's formulation permits Hilbert-space-valued sequences and compact-operator-valued symbols. In finite dimension the resulting measure is a positive Hermitian matrix measure. This gives exactly the version needed here.

For a sequence bounded in \(H^k\) and converging strongly to zero in \(H^{k-1}\), apply the theorem locally to

\[
\langle D\rangle^k(\chi w_j).
\]

To obtain a single measure on the entire spacetime region, take a countable exhaustion and a diagonal subsequence. The measures agree on overlaps by the principal-symbol calculus and the strong lower-order convergence.

This is routine. The manuscript compresses it into one sentence.

The homogeneous extension convention should be specified. All integrals can be taken over the Euclidean unit cosphere after restricting the homogeneous symbol to that cosphere.

## 1.4 Lemma 3.2, step 2, support, line 131

**Verdict — CORRECT.**

The estimate involving the coefficient error uses one integration by parts.

For compactly supported \(B_0\) of order zero,

\[
\left|
\langle B_0\partial_c(\gamma_j^{cd}\partial_dv_j),v_j\rangle
\right|
\leq C\|\gamma_j\|_\infty\|v_j\|_{H^1}^2.
\]

The lower-order terms pair a bounded \(L^2\) sequence with a strongly vanishing \(L^2\) sequence.

The principal-symbol identity follows. Since \(p\) is real and scalar, it implies support on the characteristic set.

There is no loss associated with the eleven components.

## 1.5 Lemma 3.2, step 2, transport, lines 132–136

**Verdict — CORRECT WITH REPAIR.**

The sign in (3.5) is correct.

Use \(D=-i\partial\) and the inner product linear in the first argument. The scalar principal symbol of \(P^0\) is \(-p\). Hence

\[
\sigma_2([P^0,A])=iH_pa.
\]

The first-order operator \(L'^c\partial_c\) has symbol \(i\ell\). Substituting

\[
P^0v_j=F_j-L'^c\partial_cv_j
\]

into the commutator identity gives

\[
i\int\operatorname{tr}(H_pa\,dm)
=
i\int\operatorname{tr}
\left((\ell^*a+a\ell)\,dm\right).
\]

Thus

\[
\boxed{
\int\operatorname{tr}
\left((H_pa-\ell^*a-a\ell)\,dm\right)=0.
}
\]

The damping test in line 427 is also correct.

The coefficient-error commutator in line 135 is the right one. The identity is

\[
[\partial_c\gamma^{cd}\partial_d,A]
=
\partial_c[\gamma^{cd},A]\partial_d
+[\partial_c,A]\gamma^{cd}\partial_d
+\partial_c\gamma^{cd}[\partial_d,A].
\]

The middle term is estimated by moving the order-one operator to the other factor. The first term uses the order-one commutator estimate.

I verified that [Burq, Dehman and Le Rousseau, Theorem 3.2](https://arxiv.org/pdf/2306.01023#page=17) gives precisely the Coifman–Meyer bound quoted in the manuscript, including the \(W^{1,\infty}\) dependence.

There is one technical omission. At the regularity stated in Lemma 3.2, the commutator identity should first be justified by regularization. The expressions on the two sides are well defined as quadratic forms, but one cannot simply apply a second-order operator to \(Av_j\) and manipulate everything as classical functions.

Spatial and temporal Friedrichs regularization on a slightly larger compact set suffices. Equivalently, use the bounded quadratic form defined by the expanded commutator and pass to the limit in the graph norm of \(P_j^0\).

For the applications in this manuscript the coefficients are considerably smoother than the minimum stated in the lemma.

I would insert this argument. I do not regard it as an unresolved analytical obstacle.

## 1.6 Lemma 3.2, step 3, line 137

**Verdict — CORRECT.**

This is one of the most important calculations in the paper.

Let \(m=k-1\). The differentiated unknown has components

\[
v^\alpha=\partial^\alpha w,\qquad |\alpha|=m.
\]

Its polarization measure has blocks

\[
M^{\alpha\beta}=\zeta^\alpha\zeta^\beta\,dm.
\]

The phases \(i^m\) cancel.

The additional first-order operator produced by commuting the principal coefficient has symbol

\[
\sum_l\alpha_l(\partial_lG^{cd})
\zeta_c\,v^{\alpha-e_l+e_d}.
\]

Evaluating its two contributions against the polarized measure and summing with multinomial weights gives

\[
-2a'\sum_{\alpha,l}
c_\alpha\alpha_l\zeta^\alpha\zeta^{\alpha-e_l}
\partial_lp.
\]

Since

\[
\sum_{|\alpha|=m}c_\alpha\zeta^{2\alpha}
=|\zeta|^{2m},
\]

this is

\[
-a'\partial_zp\cdot\partial_\zeta|\zeta|^{2m}
=a'H_p|\zeta|^{2m}.
\]

Together with the derivative of \(a'\), it gives

\[
H_p(a'|\zeta|^{2m})=H_pa.
\]

There is no missing multiplicity or factor of two.

In particular, the differentiated principal coefficients survive in the limit exactly as required. The earlier manuscript did not establish this.

## 1.7 Proposition 3.1, step 1, line 103

**Verdict — CORRECT.**

On the conormal sheet,

\[
\zeta_\tau=\mu(1-\xi)\zeta_\xi.
\]

Hamilton's equations with \(\tau\) as parameter give

\[
\dot\xi=\mu(\xi-1),\qquad
\dot\zeta_\xi=-\mu\zeta_\xi.
\]

The angular covector vanishes identically on this orbit.

In the Cartesian coordinates used to define \(X^k\), the radial covector has Euclidean length \(|\zeta_\xi|\) on the cone. The claimed exponential frequency ratio follows.

## 1.8 Proposition 3.1, step 2, line 104

**Verdict — CORRECT.**

Consider first the physical wave operator multiplied by the volume density.

Its principal divergence coefficient is

\[
A^{cd}=\sqrt{|g_1|}\,g_1^{cd}.
\]

The first-order bundle connection term is

\[
2A^{cd}\omega_c\partial_d.
\]

Upon division by the Hamiltonian time velocity, this produces the connection along the null ray.

Replacing the operator by \(fP\) changes the divergence form by the first-order coefficient

\[
-(\partial_cf)A^{cd}\partial_d.
\]

Consequently,

\[
\frac{\ell_{\rm new}}{q_{\rm new}}
=
\frac{\ell_{\rm old}}{q_{\rm old}}
-\frac12\frac{d}{d\tau}\log f.
\]

Here

\[
f=\frac{e^{2\Lambda\tau}}
{\sqrt{|\det\widehat g_1|}}.
\]

The scalar transport amplitude therefore gains

\[
\left(\frac{f(\tau)}{f(s)}\right)^{1/2}
\asymp e^{\Lambda(\tau-s)}.
\]

This is the correct factor. The physical \(1/r\) behavior is a useful independent check.

## 1.9 Proposition 3.1, steps 3–4, lines 105–113

**Verdict — CORRECT.**

The parallel null frame has the claimed sizes.

Along the generator,

\[
\mathcal K\asymp e^{(2\Lambda-\mu)\tau}\partial_\tau,
\qquad
\mathcal L=-\partial_{u_-},
\qquad
E_A\asymp e^{\Lambda\tau}\partial_{\vartheta^A}.
\]

The normalization \(g_1(\mathcal K,\mathcal L)=-1\), the geodesic equation and the radial two-dimensional geometry imply parallel transport of \(\mathcal L\). The normalized angular frame is parallel along a radial generator.

For a covariant tensor, the evaluation on the bounded transverse vector \(e^{-\mu\tau}\mathcal L\), followed by the rescaling of \(H\), gives

\[
e^{2\Lambda\tau}e^{-2\mu\tau}
=e^{2\kappa\Lambda\tau}.
\]

The other listed components give the lower weights in the table.

Combining the frame conversion with the scalar density factor gives

\[
\|Y_h(\tau,s)\|
\leq Ce^{(1+2\kappa)\Lambda(\tau-s)}.
\]

The constant can be chosen uniformly in the starting time because the remaining frame changes and periodic factors are uniformly bounded.

## 1.10 Proposition 3.1, step 5, line 114

**Verdict — CORRECT.**

The triangular system established above gives

\[
Y_{h\varphi}(\tau,s)
=
-\int_s^\tau
Y_h(\tau,v)\frac{B(v)}{q(v)}
Y_\varphi(v,s)\,dv.
\]

The quotient \(B/q\) is uniformly bounded on the compact set of normalized characteristic directions.

Thus

\[
\|Y_{h\varphi}(\tau,s)\|
\leq C e^{(1+2\kappa)\Lambda(\tau-s)}
\int_0^{\tau-s}e^{-2\kappa\Lambda v}\,dv.
\]

Since \(\kappa>0\), this has the tensor exponent.

The amplification is therefore bounded by

\[
\exp\left(
\left[(1+2\kappa)\Lambda-
(k-\tfrac12)\mu\right](\tau-s)
\right).
\]

Using \(\mu=(1-\kappa)\Lambda\) gives

\[
\boxed{
s_k=3\kappa-(k-\tfrac32)(1-\kappa).
}
\]

For the scalar alone,

\[
\boxed{
s_k^{\mathrm{scalar}}
=\kappa-(k-\tfrac32)(1-\kappa).
}
\]

I find no missing exponential growth factor.

## 1.11 Proposition 3.1, steps 6–8, lines 115–117

**Verdict — CORRECT WITH REPAIR.**

The compactness argument handles long transient trajectories correctly.

For a prescribed block length \(T_1\), continuity gives the desired bound in a neighborhood of the trapped generator set. If trajectories could stay arbitrarily long in both time directions while avoiding that neighborhood at the midpoint, compactness would give a complete trapped orbit outside the neighborhood.

This contradicts Theorem 1.

All but two bounded end intervals therefore lie in the good region. Submultiplicativity gives the result.

The sign convention in line 95 should be repaired by using the full period or the bundle with sign identification. The argument does not require the matrices at different times to commute.

## 1.12 Numerical exponents, line 120

**Verdict — CORRECT.**

Using the RT parameter values, I obtain

\[
\begin{aligned}
\kappa&=0.38614472517\ldots,\\
s_4&=-0.376204011\ldots,\\
s_5&=-0.990059286\ldots,\\
s_6&=-1.603914561\ldots.
\end{aligned}
\]

The threshold for the system is approximately \(3.38715\). The scalar threshold is approximately \(2.12905\).

The corresponding essential-radius bound at level four is approximately \(0.52304\).

The manuscript correctly describes these as sufficient thresholds.

---

# 2. The product estimates at \(k=5\)

## 2.1 Proposition 3.3, step 1, lines 144–145

**Verdict — CORRECT.**

Negating the desired estimate for a fixed \(n\) produces a sequence with

\[
\delta_j=\|u_j\|_{X^k}\longrightarrow0,
\qquad
\frac{\|u_j\|_{X^{k-1}}}{\delta_j}\longrightarrow0.
\]

The first assertion uses the freedom to choose the smallness threshold. The second uses the fixed-time ordinary energy estimate.

After normalization,

\[
\sup_\tau\|w_j[\tau]\|_{X^k}\leq C_T,
\qquad
\sup_\tau\|w_j[\tau]\|_{X^{k-1}}\longrightarrow0.
\]

Mixed derivatives of the required orders follow by the equation.

This is the correct contradiction sequence.

## 2.2 Proposition 3.3, step 2, lines 146–149

**Verdict — CORRECT WITH REPAIR in the description of the products.**

I checked the borderline case \(k=5\).

At each fixed time, for a spacetime derivative of total order \(d\), the ordinary energy bounds give

\[
\|\partial^d U_j\|_{H^{5-d}}\leq C_T\delta_j,
\qquad
\|\partial^d w_j\|_{H^{5-d}}\leq C_T.
\]

The relevant table is

| \(d\) | Spatial regularity | Available bound |
|---|---|---|
| 0 | \(H^5\) | \(L^\infty\) |
| 1 | \(H^4\) | \(L^\infty\) |
| 2 | \(H^3\) | \(L^\infty\) |
| 3 | \(H^2\) | \(L^\infty\) |
| 4 | \(H^1\) | \(L^6\), hence \(L^2\) on the ball |
| 5 | \(L^2\) | \(L^2\) |

The embedding \(H^2(B)\hookrightarrow L^\infty(B)\) is valid in three dimensions.

The difficult principal-coefficient products have the form

\[
(\partial^\beta G_j)
\partial^{\alpha-\beta}\partial^2w_j,
\qquad |\alpha|=4.
\]

For one derivative on the coefficient, the background part survives and gives the commutator in (3.4). The perturbative part is small in \(L^\infty\).

For two or more derivatives on the coefficient the worst distributions are

\[
(2,4),\qquad (3,3),\qquad (4,2).
\]

They are controlled respectively by

\[
L^\infty L^2,\qquad
L^\infty L^2,\qquad
L^2L^\infty.
\]

Every genuinely nonlinear product has a small factor.

There is no \(H^1\cdot H^1\to L^2\) endpoint problem here.

The same reasoning applies to derivatives of the inverse metric. Expanding a derivative of \(G(z,U)\) by the chain rule produces products of derivatives of \(U\). Their total order is bounded by the number of derivatives applied to the coefficient.

The description in line 148 should be sharpened for the lower-order nonlinearities. A general smooth function of \(\partial U\) may produce more than two differentiated factors. The bound on the sum of all their derivative orders is then not literally \(k+1\).

For the actual reduced Einstein–scalar equations this causes no difficulty. The dependence on first derivatives is at most quadratic, with smooth coefficients depending on \(z,U\). One should state this explicitly. Alternatively, one can use the full chain rule and count derivatives placed beyond the first derivative of each factor.

In either formulation the required \(L^2\) estimates hold at \(k=5\).

## 2.3 Mixed time derivatives

**Verdict — CORRECT.**

The proof uses Sobolev multiplication on the three-dimensional slices. It does not require an \(H^2\to L^\infty\) embedding in four spacetime dimensions.

The difference matters at the endpoint.

The equation can be solved algebraically for \(\partial_\tau^2U\), since

\[
G^{\tau\tau}\leq-c<0.
\]

The estimates for the remaining mixed derivatives follow inductively. Their coefficients and products satisfy exactly the same three-dimensional bounds.

This is sufficient for the \(C^1\) convergence of the principal coefficients and the \(C^0\) convergence of the first-order coefficients used in Lemma 3.2.

---

# 3. The passage to the final time

## 3.1 Proposition 3.3, step 3, line 150

**Verdict — CORRECT.**

The localized energy is the right object.

For precision, one may take the sum of the stress-energy densities of the components of \(\partial^\alpha w_j\), contracted with a uniformly timelike multiplier transverse to the slices. The energy must include the corresponding positive slice-density factor.

Uniform hyperbolicity and the fixed compact support of \(\chi\) imply

\[
c\int\chi|\partial v_j|^2
\leq e_j(\tau)
\leq C\int\chi|\partial v_j|^2.
\]

The constants are uniform for metrics sufficiently close to the background.

The commuted equation has bounded first-order terms and a source bounded in \(L^\infty_\tau L^2_x\). The terms involving the derivatives of the cutoff are bounded by the ordinary energy on the larger domain.

Consequently,

\[
|e_j'(\tau)|\leq C_T
\]

almost everywhere, with \(C_T\) independent of \(j\).

This estimate is adequate even though \(C_T\) can grow rapidly with \(T\).

The order of the two limits is crucial.

First take \(j\to\infty\) at fixed \(T\) and fixed averaging width. Then let the averaging width tend to zero.

The factor \(C_T\) disappears.

This resolves the substantive objection in Section 1.5 of the previous review.

## 3.2 Proposition 3.3, step 4, the transport test, lines 151–154

**Verdict — CORRECT.**

Let

\[
W(\tau)=\theta_1(\tau)\chi(x(\tau))
|\zeta(\tau)|^{2k}.
\]

On a characteristic sheet define

\[
a(s)=\sigma\int_s^\infty
\frac{W(\tau)}{|q(\tau)|}
Y(\tau,s)^*Y(\tau,s)\,d\tau,
\qquad \sigma=\operatorname{sign}q.
\]

Differentiating with respect to the starting time \(s\) gives

\[
\frac{d}{ds}Y(\tau,s)
=Y(\tau,s)\frac{\ell(s)}{q(s)}.
\]

It follows that

\[
q\frac{d}{ds}a-\ell^*a-a\ell
=-\theta_1\chi|\zeta|^{2k}I.
\]

This is exactly the required adjoint transport identity.

The appearance of \(1/|q|\) is essential. It gives the homogeneous degree \(2k-1\) and ultimately the half-derivative in the exponent.

The multiplication by the primitive of \(\theta_0\) gives (3.7). The sign of \(q\) is correctly accounted for.

For an entirely literal proof, extend the symbol homogeneously from each characteristic sheet in a conic neighborhood and use a smooth cutoff away from the zero section. The two sheets are separated on the unit cosphere.

## 3.3 Proposition 3.3, step 4, line 155

**Verdict — CORRECT WITH REPAIR. First failing line of the final-time estimate.**

There is a time-window mismatch.

By line 98,

\[
\overline A_k(T+1)
\]

controls rays terminating at times in

\[
[T,T+1].
\]

The weight \(\theta_1\) in line 151 is supported in

\[
(T-\eta-\eta^2,T+\eta^2).
\]

Most of the interval used to estimate the energy lies before \(T\).

Therefore the bound by \(\overline A_k(T+1)^2\) in line 155 does not follow from the definition.

This is a real error in the written proof. It has an especially simple repair because the solutions have already been extended to \(T+1\).

Choose a nonnegative smooth function \(\theta\) supported in \((0,1)\), with integral one. Set

\[
\theta_{1,\eta}(\tau)
=\eta^{-1}\theta((\tau-T)/\eta).
\]

Then

\[
\operatorname{supp}\theta_{1,\eta}
\subset(T,T+\eta).
\]

By the localized energy estimate,

\[
e_j(T)
\leq\int\theta_{1,\eta}(\tau)e_j(\tau)\,d\tau
+C_T\eta.
\]

All terminal times now belong to the interval in the definition of \(\overline A_k(T+1)\).

The outflow argument remains valid. Every backward ray reaching the support of \(\chi\) stays in \(B_2\) at earlier times.

The conclusion is

\[
\begin{aligned}
|q(s)|\,\|a(s)\|
&\leq C
\int\theta_{1,\eta}(\tau)
|\zeta(s)|\,|\zeta(\tau)|^{2k-1}
\|Y(\tau,s)\|^2\,d\tau\\
&\leq C\overline A_k(T+1)^2
|\zeta(s)|^{2k}.
\end{aligned}
\]

The constant is independent of \(T\) and \(\eta\).

This repairs the error without changing Proposition 3.3.

## 3.4 Proposition 3.3, steps 4–5, lines 156–158

**Verdict — CORRECT after the preceding repair.**

After extraction of the defect measure,

\[
\limsup_j\int \theta_{1,\eta}e_j
\leq C\overline A_k(T+1)^2.
\]

The possible dependence of the derivatives of the test symbol on \(T\) and \(\eta\) is harmless. The defect-measure limit is taken for each fixed test symbol.

The constants in the resulting measure inequality depend on uniform pointwise coefficient bounds, the early-time energy bound, and the choice of extension.

They do not depend on derivatives of the backward-transported symbol.

Hence

\[
\limsup_j e_j(T)
\leq C\overline A_k(T+1)^2+C_T\eta.
\]

Taking \(\eta\downarrow0\) gives the desired result.

The comparison between \(e_j(T)\) and the top-order Cauchy norm is legitimate. The sum over spacetime derivatives contains the spatial derivatives of order \(k\) and the spatial derivatives of order \(k-1\) of \(\partial_\tau w_j\). The lower-order norm tends to zero.

This gives

\[
\limsup_j\|w_j[T]\|_{X^k(B)}
\leq C\overline A_k(T+1).
\]

The contradiction argument is valid.

**I consider the principal nonlinear estimate (5.3) established by this repaired argument.**

## 3.5 Proposition 3.3, step 6, line 159

**Verdict — CORRECT WITH REPAIR at \(k=1\).**

For the smooth linear equation the commuted calculation is easier.

At \(k=1\), however, the notation \(X^{k-1}\) becomes

\[
X^0=L^2(B)\times H^{-1}(B).
\]

The manuscript has not defined the negative-order boundary convention or proved a compatible extension estimate at that level.

There is a way to avoid this issue for the essential-radius theorem.

Take a bounded weakly null sequence in \(X^1\). Extend it with the fixed bounded extension operator at level one. For fixed \(T\) the extended solution sequence converges weakly to zero in the energy space. Rellich compactness gives strong \(L^2\) convergence on compact spacetime subsets.

This is exactly the lower-order convergence needed for the \(k=1\) defect measure.

It proves the essential-norm bound directly. No negative-order evolution theorem is needed.

For the precise version of (3.6) at \(k=1\), define a compact weaker norm and use the same contradiction argument.

---

# 4. Spectral theory and regularity compatibility

## 4.1 Nussbaum's formula, line 49

**Verdict — CORRECT WITH REPAIR to the attribution.**

The mathematical assertion used in the proof is correct.

Let \(\mathcal K(X)\) denote the compact operators. For a bounded operator \(S\) on a complex Hilbert space,

\[
\|[S]\|_{\mathcal B(X)/\mathcal K(X)}
=\|S\|_{\mathrm{ess}}.
\]

The spectral radius formula in the quotient algebra gives

\[
r_{\mathrm{ess}}(S)
=\lim_{n\to\infty}\|S^n\|_{\mathrm{ess}}^{1/n}.
\]

The original [Nussbaum paper, *The radius of the essential spectrum*](https://doi.org/10.1215/S0012-7094-70-03759-2), is particularly associated with the formula using measures of noncompactness.

The publisher's full text of the 1970 paper was inaccessible through the available web interface. I checked the attribution against Nussbaum's own later statement with Mallet-Paret, [equation (1.10)](https://sites.math.rutgers.edu/~nussbaum/Pubs/krein100122.pdf), which explicitly attributes the measure-of-noncompactness formula to that paper.

The formula needed here follows directly from the quotient-algebra argument. The paper should use that argument, with a separate reference to analytic Fredholm theory for the exterior spectrum.

The compact-embedding estimate in line 49 is correct. A compact operator composed with the complementary projections converges to zero in operator norm.

## 4.2 Theorem 2, essential radius, lines 165–166

**Verdict — CORRECT after the repair to Proposition 3.3.**

The essential norm satisfies

\[
\|S^n\|_{\mathrm{ess}}
\leq C_\delta e^{(s_k+\delta)Kn}.
\]

Taking \(n\)-th roots and then \(\delta\downarrow0\) gives

\[
r_{\mathrm{ess}}(S)\leq e^{Ks_k}.
\]

The exterior of this disk belongs to the Fredholm component containing infinity, apart from the discrete eigenvalues.

The analytic Fredholm theorem gives isolated poles of the resolvent with finite-rank principal parts.

For every strictly larger radius there are only finitely many such eigenvalues outside the circle.

The manuscript's all-angular-numbers conclusion is justified. The operator commutes with the rotation action on the full Cauchy space. A finite-dimensional rotation-invariant spectral subspace contains only finitely many irreducible angular representations.

The finite-dimensionality is obtained before any angular decomposition.

This is a substantial strength of the argument.

## 4.3 Compatibility of Riesz projections, line 166

**Verdict — CORRECT WITH REPAIR to the wording.**

Let \(J:X^k\hookrightarrow X^{k-1}\) be the natural inclusion.

The two linear evolution maps agree on the more regular space. Hence, for sufficiently large \(|z|\),

\[
J(z-S_k)^{-1}
=(z-S_{k-1})^{-1}J.
\]

They continue to agree on the common exterior resolvent component.

One does not need the entire common resolvent set to be connected. It suffices to work outside a disk containing both essential spectra and to delete the finitely many exterior eigenvalues.

The appropriate common contour then gives

\[
JP_k=P_{k-1}J.
\]

Since \(JX^k\) is dense in \(X^{k-1}\),

\[
P_{k-1}JX^k
\]

is dense in \(\operatorname{ran}P_{k-1}\). It is also finite-dimensional and therefore closed. Thus the ranges agree.

Repeating the argument at all higher levels proves smoothness up to the outer boundary.

The author should specify \(k\geq2\) for the comparison with \(X^{k-1}\), unless the level-zero realization is established separately.

If there is a multiplier exactly on the radius denoted by \(\rho\), use nearby contours enclosing the desired finite set. The statement about generalized eigenspaces does not require that the original radius be multiplier-free.

## 4.4 The multiplier-free circle

**Verdict — CORRECT.**

There is no hidden hypothesis here in Theorem 3. Line 204 explicitly assumes the absence of multipliers of modulus \(\rho\).

For the difference proof one also needs \(\rho\) above the essential-radius bound at level \(k-2\). This is explicitly imposed in line 207.

The projection compatibility argument ensures that the same circle works on these levels.

For Theorem 4, replacing \(c\) by a slightly larger number below \(c_0\) is legitimate. The resulting stronger decay implies the originally requested decay.

---

# 5. The constraint map and its right inverse

## 5.1 Section 4.1, lines 174–176

**Verdict — CORRECT.**

For \(k\geq4\), the induced metric belongs to \(H^k\), the second fundamental form belongs to \(H^{k-1}\), and the scalar normal derivative belongs to \(H^{k-1}\).

The gauge constraint takes values in \(H^{k-1}\). The Hamiltonian and momentum constraints take values in \(H^{k-2}\).

In three dimensions \(H^{k-2}\) is an algebra at the lowest level considered.

The map is smooth near the background, after restricting to the open set of nondegenerate metrics with spacelike initial slice.

The invariance of the constraint surface follows from Lemma 2.1. Its differentiated version gives invariance of the linearized constraint space.

## 5.2 Lemma 4.1, step 1, line 181

**Verdict — CORRECT.**

The gauge part is algebraically solvable.

In a background normal frame the normal derivative terms of the linearized gauge are

\[
V'_i=-\nabla_nH_{ni}+\text{known terms},
\]

and

\[
V'_n=-\frac12\nabla_nH_{nn}
+\text{known terms}.
\]

The prescribed variations of the induced metric and second fundamental form determine the other normal derivatives.

The conversion from normal derivatives to coordinate time derivatives uses the positive lapse and the shift, together with first spatial derivatives of the prescribed field.

All terms have the advertised regularity.

## 5.3 Lemma 4.1, step 2, lines 182–184

**Verdict — CORRECT.**

For a conformal variation \(\delta\gamma=v\gamma\) in spatial dimension three,

\[
D R_\gamma(v\gamma)
=-2\Delta_\gamma v-R_\gamma v.
\]

The variation of the other Hamiltonian terms is of order zero in \(v\) and at most first order in \(W\).

For the momentum constraint, the second-order part in \(W\) is

\[
\operatorname{div}_\gamma\mathbb LW.
\]

The variation of the metric contributes at most one derivative of \(v\).

The principal symbol of the vector operator is invertible away from the zero section. With the appropriate sign it is strongly elliptic.

The Dirichlet kernel is trivial. Integration by parts gives

\[
\int_B|\mathbb LW|^2\,d\mu_\gamma=0.
\]

A conformal Killing field vanishing on the entire boundary is zero. One may justify the last assertion by the finite-type conformal Killing equations or the conformal Korn inequality with zero boundary data.

The sign of the vector block can be reversed when invoking the strongly elliptic Dirichlet theory. This has no effect on invertibility.

The lower-order terms are compact from \(H^k\cap H^1_0\) into \(H^{k-2}\).

The derivative count is correct. The solution has

\[
v,W\in H^k,\qquad
\delta\gamma\in H^k,\qquad
\delta K\in H^{k-1}.
\]

The use of a conformal factor and a trace-free gradient is a good simplification.

## 5.4 Lemma 4.1, step 3, line 185

**Verdict — CORRECT.**

A vector subspace containing a closed finite-codimensional subspace is itself closed and finite-codimensional.

The range of the full linearized constraint operator contains the range of the elliptic auxiliary operator.

This proves closed range.

The earlier review correctly asked for this argument. It is now present.

## 5.5 Lemma 4.1, step 4, lines 186–190

**Verdict — CORRECT.**

I checked the matter dependence and the distributional boundary argument.

Let \((\nu,X)\) annihilate the full constraint range. Regarding it as a distribution supported on the closed ball is legitimate. Every smooth variation on the larger RT domain restricts to an admissible variation on the ball.

The second fundamental form variation gives

\[
-\nabla_{(i}X_{j)}
+\gamma_{ij}\operatorname{div}X
+2\nu(\gamma_{ij}\operatorname{tr}K-K_{ij})=0
\]

up to the conventional sign of \(K\).

Taking the trace determines \(\operatorname{div}X\). Thus the symmetric gradient of \(X\) is algebraic in \(\nu\).

The metric variation gives

\[
\nabla_i\nabla_j\nu-\gamma_{ij}\Delta\nu
=\mathcal A_{ij}(\nu,X,\nabla X).
\]

In the induced-data formulation the scalar matter terms add lower-order terms. They do not change the leading Hessian structure.

Taking the trace determines \(\Delta\nu\). Differentiating the symmetric-gradient equation determines \(\nabla^2X\) in terms of \(\nu,\nabla\nu,X\).

The enlarged vector

\[
Z=(\nu,\nabla\nu,X,\nabla X)
\]

therefore satisfies a system

\[
\partial_iZ=A_iZ
\]

with smooth coefficients on a neighborhood of the closed ball.

This also proves the asserted distributional regularity. A compactly supported distribution has finite negative Sobolev order locally. The system improves that order by one, and iteration gives smoothness.

As \(Z\) vanishes in the exterior collar, ordinary differential equation uniqueness along paths gives \(Z=0\).

There is no residual boundary distribution.

This last point depends on the freedom to vary data at the boundary. The manuscript has that freedom. The Dirichlet condition was imposed only on the auxiliary elliptic problem.

No assumption excluding Killing initial data on the original ball is needed.

## 5.6 Lemma 4.1, step 5, line 191

**Verdict — CORRECT.**

Elliptic regularity makes the Dirichlet kernel smooth and independent of the Sobolev level.

The range compatibility follows by elliptic regularity applied to an existing lower-level solution with higher-level right side.

Choose smooth complementary variations at level four and use the same variations at all higher levels. The inverse on the \(L^2\)-orthogonal complement of the kernel is bounded at each level.

This produces the common right inverse required for the subsequent difference and projection arguments.

## 5.7 Lemma 4.2, lines 194–197

**Verdict — CORRECT.**

The map

\[
(z,q)\longmapsto\mathcal C(z+Rq)
\]

has identity derivative in \(q\) at the background.

The implicit function theorem gives the constraint chart and the quadratic correction.

Compatibility at different levels follows from the common right inverse and local uniqueness.

The difference estimate

\[
\|(1-\Pi)(u-u')\|_{X^j}
\leq C(\|u\|_{X^j}+\|u'\|_{X^j})
\|u-u'\|_{X^j}
\]

is valid.

I consider Section 4 complete, subject only to the usual clarification of the elliptic sign convention.

---

# 6. The nonlinear iteration and the degree argument

## 6.1 Section 5.2, spectral estimates, lines 212–216

**Verdict — CORRECT.**

The spectral-radius formula on the complementary space gives the contraction estimate after a sufficiently large number \(n_0\) of half periods.

The inverse on the finite-dimensional exceptional space gives

\[
\|\Sigma^{-1}|_E\|\leq (4r)^{-1}.
\]

Possible Jordan blocks are absorbed by the strict spectral gap.

By the repaired Proposition 3.3 and the strict inequality

\[
e^{Ks_k}<\rho,
\]

one can choose the same \(n_0\) to obtain

\[
\|F(u)\|_{X^k}
\leq\frac r4\|u\|_{X^k}+C_1\|u\|_{X^{k-1}}.
\]

The smallness threshold may depend on \(n_0\). This causes no circularity.

## 6.2 Equations (5.4) and (5.5), lines 217–219

**Verdict — CORRECT.**

The difference between the nonlinear solution and the linearized solution contains the principal source

\[
(G(U)-G_1)\partial^2U.
\]

At level \(k-1\) the required source norm is \(H^{k-2}\). Sobolev multiplication gives

\[
\|(G(U)-G_1)\partial^2U\|_{H^{k-2}}
\leq C\|U\|_{H^{k-1}}\|U\|_{H^k}.
\]

The remaining nonlinearities obey the same estimate.

The finite-time Lipschitz comparison of two solutions at the lower level is valid for bounded data at the upper level.

The argument correctly allows one derivative of loss.

## 6.3 Preservation of \(Z\), line 220

**Verdict — CORRECT WITH A MINOR QUALIFICATION.**

The analytic continuation of the resolvent proves that \(P\) preserves \(Z\).

The iteration uses

\[
z_n=\Pi u_n\in Z.
\]

This removes the need to adjust linearly constraint-violating modes as independent shooting parameters.

The full nonlinear solution still has a component \(u_n-z_n\). It is quadratic and enters the recurrence through a bounded error.

The words that constraint-violating modes are never projected on should be read in this restricted sense.

The recurrence itself is correct.

## 6.4 Section 5.3, lines 223–227

**Verdict — CORRECT.**

The projected recurrence is

\[
z_{n+1}=\Sigma z_n+g_n,
\qquad
\|g_n\|_{k-1}
\leq C\|u_n\|_{k-1}\|u_n\|_k.
\]

The bootstrap constants can be chosen in the displayed order.

While the exceptional coordinate satisfies

\[
|p_j|\leq\varepsilon^{3/2}r^j,
\]

the complementary coordinate obeys

\[
\|q_{j+1}\|
\leq \frac r4 C_3\varepsilon r^j
+CAA'\varepsilon^2r^{2j}.
\]

Smallness closes this estimate.

The quadratic constraint correction is absorbed using the already available small upper bound for \(u_{j+1}\).

The strong norm uses the previous weak norm. Thus the induction can produce the strong estimate one step further than the exceptional-coordinate hypothesis.

That extra step is important for the topology of the shooting sets.

## 6.5 Section 5.4, definition of the shooting sets, lines 232–233

**Verdict — CORRECT WITH A MINOR REPAIR.**

For \(\varepsilon=0\), take \(b=0\) separately.

For \(\varepsilon>0\), the normalization is legitimate.

One should state explicitly that the maps involved are defined on open neighborhoods of the relevant compact sets. This follows from finite-time strong continuity, the uniform bootstrap bound, and strict smallness inside the fixed-time existence ball.

It follows inductively that \(\mathcal U_m\) is open, \(\mathcal K_m\) is compact, and

\[
\overline{\mathcal U_m}\subseteq\mathcal K_m.
\]

The use of \(\leq1\) in the definition of \(\mathcal K_m\) is correct.

## 6.6 Section 5.4, step 1, line 235

**Verdict — CORRECT.**

If an earlier normalized coordinate satisfies \(|\pi_n|\geq1/2\), then

\[
|\pi_{n+1}|
\geq4|\pi_n|-\frac12
\geq\frac32.
\]

This is inconsistent with membership in \(\mathcal K_m\).

No continuity of a discrete exit time is required.

## 6.7 Section 5.4, step 2, line 236

**Verdict — CORRECT.**

On the boundary of \(\mathcal U_m\), none of the previous inequalities can be saturated.

If the final inequality were strict as well, continuity would make the point interior.

Thus

\[
|\pi_m|=1
\quad\text{on }\partial\mathcal U_m.
\]

The Brouwer degree is defined even when \(\mathcal U_m\) has several connected components.

## 6.8 Section 5.4, step 3, line 237

**Verdict — CORRECT.**

The homotopy

\[
r^{-1}\Sigma\pi_m+s\widetilde g_m
\]

avoids zero on the boundary.

The degree is multiplied by the orientation sign of the real invertible linear map \(\Sigma|_E\).

Complex conjugate eigenspaces should be combined into their underlying real invariant subspaces. This is the natural interpretation of the manuscript.

## 6.9 Section 5.4, step 4, line 238

**Verdict — CORRECT.**

Every zero of \(\pi_{m+1}\) inside \(\mathcal U_m\) belongs to \(\mathcal U_{m+1}\).

Excision gives

\[
d_{m+1}=\pm d_m.
\]

There is no omission involving boundary zeros.

## 6.10 Section 5.4, step 5 and conclusion, lines 239–241

**Verdict — CORRECT.**

The nested nonempty compact sets have nonempty intersection.

For a parameter in the intersection, the bootstrap holds for every step.

The quadratic estimate on \(b\) follows from the convergent backward identity

\[
b=-\sum_{n=0}^\infty
\Sigma^{-n-1}Pg_n.
\]

Indeed,

\[
|b|
\leq C\varepsilon^2
\sum_{n=0}^\infty(4r)^{-n-1}r^{2n}
\leq C'\varepsilon^2.
\]

The passage from the long discrete steps to arbitrary intermediate times uses the ordinary fixed-time energy estimate, with a fixed constant.

**The earlier discontinuous-exit-map objection is fully resolved.**

The nested-degree argument is cleaner than the extension argument suggested in the previous review.

---

# 7. Uniqueness and Lipschitz dependence

## 7.1 Equation (5.8), lines 248 and 251

**Verdict — CORRECT.**

Let \(d=U-U'\).

The principal terms in the difference of nonlinear remainders are

\[
(G(U)-G_1)\partial^2d
+
(G(U)-G(U'))\partial^2U'.
\]

The required source space is \(H^{k-3}\).

At \(k=6\) this is \(H^3\), comfortably above the algebra threshold.

The first term requires \(d\) at order \(k-1\). The second requires \(U'\) at order \(k-1\) or better. Both are available.

The bound in (5.8) follows after the ordinary finite-time difference estimate.

The source signs in line 251 depend on which equation is subtracted. Only their norms are used.

## 7.2 Equation (5.9), line 252

**Verdict — CORRECT WITH REPAIR.**

This step needs its own normalized difference argument. It cannot be deduced solely from the estimate for one solution.

The manuscript provides the essential additional product calculation. I would expand the proof as follows.

Suppose the estimate fails. Choose the two sequences of initial data tending to zero at level \(k\), and put

\[
\delta_j=\|u_j-u'_j\|_{X^{k-1}},
\qquad
w_j=\frac{U_j-U'_j}{\delta_j}.
\]

The ordinary difference estimates give

\[
\sup_\tau\|w_j[\tau]\|_{X^{k-1}}\leq C_T.
\]

The contradiction inequality implies

\[
\frac{\|u_j-u'_j\|_{X^{k-2}}}{\delta_j}
\longrightarrow0.
\]

One needs a second difference estimate,

\[
\sup_\tau\|U_j[\tau]-U'_j[\tau]\|_{X^{k-2}}
\leq C_T\|u_j-u'_j\|_{X^{k-2}}.
\]

It follows by placing the principal perturbation of the difference on the left and estimating

\[
(G(U_j)-G(U'_j))\partial^2U'_j
\]

in \(H^{k-3}\).

Hence \(w_j\to0\) at order \(k-2\), as required by the defect-measure argument.

Now write

\[
G(U_j)-G(U'_j)=A_j(U_j-U'_j),
\]

using the integral form of the derivative of \(G\).

After normalization and \(k-2\) commutations, the genuinely new terms include

\[
\partial^\beta U'_j\,\partial^\gamma w_j,
\qquad
|\beta|+|\gamma|\leq k,
\]

together with smooth coefficient factors and differentiated factors from \(A_j\).

At the endpoint \(k=6\), the normalized difference has order five. The worst pairs include

\[
(6,0),\quad(5,1),\quad(4,2),
\quad(3,3),\quad(2,4).
\]

For the first four, use the \(L^2\) bound and smallness of the first factor and the \(L^\infty\) bound of the second.

For the last pair, use smallness of the first factor in \(L^\infty\) and boundedness of the second in \(L^2\).

The differentiated coefficient factors satisfy the same multiplication bounds.

The principal and surviving first-order terms have the background transport matrix in the limit.

This proves the counterpart of Proposition 3.3 at level \(k-1\), with a weaker norm at level \(k-2\).

Since

\[
s_{k-1}<s_{k-2},
\]

the prescribed stronger hypothesis on \(\rho\) allows the contraction factor \(r/4\).

The only missing ingredients are the explicit lower-level difference bound, the expansion of the averaged coefficients, and the repaired time window from Section 3 of this report.

There is no additional derivative loss beyond the two levels already reserved in the manuscript.

## 7.3 Section 5.5, step 2, lines 253–254

**Verdict — CORRECT.**

The constraint-chart estimate at level \(k-2\) gives

\[
\|d_n-\Pi d_n\|_{k-2}
\leq C\varepsilon D_n.
\]

Combining this with (5.8) gives the exceptional and complementary coordinate inequalities.

The third inequality uses (5.9) and

\[
\|d_n\|_{k-2}
\leq |a_n|+|c_n|+C\varepsilon D_n.
\]

All constants are uniform along the decaying trajectories.

The projection compatibility proved earlier is needed here and is sufficient.

## 7.4 Section 5.5, step 3, lines 255–257

**Verdict — CORRECT.**

The cone argument is sound.

Taking

\[
M_n=|c_n|+\eta D_n
\]

and choosing \(\eta\) first gives

\[
M_{n+1}\leq \frac r2 M_n+\frac r8|a_n|.
\]

For sufficiently small \(\varepsilon\),

\[
|a_{n+1}|\geq4r|a_n|-rM_n.
\]

If \(M_n\leq|a_n|\), then

\[
|a_{n+1}|\geq3r|a_n|
\]

and the same cone condition persists.

Even if \(3r<1\), this contradicts the prescribed \(r^n\) decay unless \(a_0=0\).

The argument uses relative growth. Absolute instability is unnecessary.

## 7.5 Section 5.5, step 4, line 258

**Verdict — CORRECT.**

The chart gives

\[
D_0\leq C_5
\left(\|f-f'\|_{k-1}+|b-b'|\right).
\]

Using the preceding cone inequality and choosing \(\eta C_5\leq1/2\) gives

\[
|b-b'|\leq C\|f-f'\|_{k-1}.
\]

In particular, \(f=f'\) implies \(b=b'\).

This is a valid uniqueness argument in the stated small decaying class.

## 7.6 The exact meaning of the Lipschitz graph, lines 207 and 260

**Verdict — CORRECT WITH REPAIR.**

There are two distinct topology statements.

The graph is defined over a small ball in

\[
(1-P)Z^k.
\]

Its defining function is Lipschitz with respect to the weaker \(X^{k-1}\) distance.

This implies a Lipschitz graph in the \(X^k\) constraint manifold. It also gives the stronger dependence estimate in the weaker distance on that domain.

A small \(X^k\) ball is not an open neighborhood in \(X^{k-1}\).

For example, arbitrarily high-frequency functions can tend to zero in \(X^{k-1}\) while having arbitrarily large \(X^k\) norm.

Thus the last sentence of line 207 should not be interpreted as constructing a local Lipschitz submanifold of the full \(X^{k-1}\) constraint manifold.

I would state the result as follows.

> On a sufficiently small \(X^k\) ball in \((1-P)Z^k\), the decaying data form a codimension-\(D\) Lipschitz graph in the \(X^k\) constraint manifold. Its exceptional coordinate is Lipschitz in the \(X^{k-1}\) distance.

There is also a minor quantifier issue with “only one” for every \(C'\). The proof gives at most one solution satisfying the specified bound. Existence with a particular \(C'\) requires that \(C'\) be large enough.

At \(k=5\), the proof gives existence above every sufficiently small complementary coordinate. It does not establish continuous selection or a manifold structure.

---

# 8. The Weyl scalar and explicit axial data

## 8.1 Proposition 5.1, step 1, line 266

**Verdict — CORRECT.**

The pseudoscalar

\[
\mathcal W=C_{abcd}{}^\star C^{abcd}
\]

vanishes in a spherically symmetric spacetime.

The electric and magnetic decomposition gives

\[
\mathcal W=cE^{ij}B_{ij}
\]

for a nonzero convention-dependent constant.

At the spherical background \(B=0\), so

\[
\delta\mathcal W=cE_1^{ij}\delta B_{ij}.
\]

Since \(E_1\) has eigenvalues \((-2,1,1)\lambda\) and \(\delta B\) is trace-free,

\[
\delta\mathcal W=c'\lambda\,\delta B_{ss},
\qquad c'\neq0.
\]

This is a suitable gauge-independent diagnostic at first order.

## 8.2 Proposition 5.1, step 2, lines 267–269

**Verdict — CORRECT for the geometric identity. CORRECT WITH REPAIR for the numerical certification.**

The angular sectional curvature of a spherically symmetric metric is

\[
R_{\hat\vartheta\hat\phi\hat\vartheta\hat\phi}
=\frac{2m}{r^3}.
\]

The angular Ricci tensor vanishes because the scalar field is spherical.

The four-dimensional Weyl decomposition gives

\[
C_{\hat\vartheta\hat\phi\hat\vartheta\hat\phi}
=\frac{2m}{r^3}+\frac16R.
\]

Since \(R=2|\nabla\phi|^2\),

\[
r^2C_{\hat\vartheta\hat\phi\hat\vartheta\hat\phi}
=\frac{2m}{r}+\frac13r^2|\nabla\phi|^2.
\]

The sign is correct. The Lorentzian norm of the scalar gradient need not be positive.

The RT formulas also check out using equations (8) and (9) of [Reiterer–Trubowitz, Section 2](https://arxiv.org/pdf/1203.3766#page=15).

Writing \(q=\mu+\xi^2Q\), one obtains

\[
1-\frac{2m}{r}
=\frac{(\mu-\xi\omega_2^+)(\mu-\xi\omega_2^-)}{q^2}
\]

and

\[
r^2|\nabla\phi|^2
=\frac{\xi^2\omega_4^+\omega_4^-}{q^2}.
\]

## 8.3 Audit of `interior_proof/weyl.py`

**Verdict — CORRECT WITH REPAIR.**

The overall interval method is appropriate.

The script constructs a Fourier–Chebyshev evaluation with Arb, computes rigorous derivative majorants for the finite reference series, and enlarges the result for each grid cell.

The parity factors and the multiplicities of the positive Fourier and Chebyshev indices agree with the RT series convention.

The angular grid in \(\theta=\arccos\xi\) is appropriate near \(\xi=1\).

The following points need attention.

**8.3.1. Reference error.** The script uses \(2^{-25}\) as the field error. RT equation (39b) gives a bound on the reference correction \(\omega_{\rm refB}\). Their final solution includes an additional much smaller correction. The explicit combined bound near the end of [RT Section 5](https://arxiv.org/pdf/1203.3766#page=44) is \(2^{-24}\) for the combined parameter and field discrepancy.

The simplest rigorous repair is to use \(2^{-24}\) for the field enclosure, or to add the separate final correction bound to \(2^{-25}\).

The numerical margin is sufficiently large that this change should be harmless. That expectation should be confirmed by the actual interval calculation.

**8.3.2. Conversion to floating point.** The script calls `arb(float(...))` on the reference coefficients. This encloses the converted floating-point value. It does not automatically enclose the original RT dyadic coefficient.

If every coefficient in RefA is exactly representable in binary64 after the relevant multiplicity factors, this is harmless. Otherwise the conversion requires an additional error bound.

I could not establish this from the permitted files. RT's data structure permits arbitrary dyadic integers.

The clean repair is to load the integer mantissas and powers of two directly into Arb, or certify explicitly that the floating-point conversions are exact.

**8.3.3. Final comparisons.** The script converts interval endpoints back to floats and prints rounded decimal numbers. For a formal certificate I would include explicit Arb comparisons against the actual rational thresholds.

For example, certify

\[
w>0.032,\qquad 1-2m/r>0.56.
\]

There is no need to certify the best available decimal lower bound.

**8.3.4. Reported results.** The log reports

\[
w\geq0.0324,\qquad h\geq0.5669,
\]

and a cell at \(\tau=0\) with \(w\geq0.2494\).

The first and third numbers provide considerable safety margin for the claims at line 269.

The log does not justify rounding the second lower bound upward to \(0.567\), as done in line 287.

The independent finite-difference calculation is a useful consistency test. It has no role as a rigorous enclosure.

## 8.4 Proposition 5.1, step 3, line 270

**Verdict — CORRECT.**

I checked the momentum constraint directly.

For the warped spatial metric

\[
\gamma=ds^2+R(s)^2\sigma,
\]

take

\[
\delta K_{sA}=aS_A,\qquad
\delta K_{AB}=\beta S_{AB}.
\]

The trace vanishes because \(S_A\) is divergence-free. The contraction with the background second fundamental form vanishes because its angular part is spherical.

For the angular divergence,

\[
\nabla^j\delta K_{jA}
=
\left(a'+2\frac{R'}R a\right)S_A
+\frac{\beta}{R^2}D^BS_{BA}.
\]

On the unit sphere,

\[
D^BS_{BA}
=-\frac{\ell(\ell+1)-2}{2}S_A.
\]

Hence

\[
\beta=
\frac{2R^2}{\ell(\ell+1)-2}
\left(a'+2\frac{R'}R a\right).
\]

This is smooth and compactly supported when \(a\) is.

The radial component of the momentum constraint vanishes.

For the radial magnetic Weyl component, the Codazzi relation gives the angular curl of \(\delta K_{sA}\). The symmetric angular terms disappear on contraction with the angular volume form. Thus

\[
\delta B_{ss}
=\pm\frac{\ell(\ell+1)}{R^2}a(s)Y_{\ell m},
\]

up to the chosen harmonic normalization.

The matter correction does not affect this component for the prescribed data.

This is a genuine infinite-dimensional family in the linearized constraint space.

## 8.5 Proposition 5.1, step 4, line 271

**Verdict — CORRECT.**

The finite rank of \(P\) implies that its restriction to the infinite-dimensional space of profiles \(a\) has a nonzero kernel.

The map from \(a\) to \(\delta B_{ss}\) is injective.

The nonlinear chart and the shooting correction give

\[
u_\varepsilon=\varepsilon f_a+O(\varepsilon^2)
\quad\text{in }X^k.
\]

At \(k\geq5\), the curvature components on the slice depend smoothly on the required derivatives of these data, with values at least in \(C^0\).

Consequently the nonzero first variation survives for sufficiently small \(\varepsilon\).

The conclusion concerns nonspherical spacetime geometry near the slice. It does not imply non-roundness of the perturbed past cone.

The author now makes that distinction correctly.

## 8.6 An analytic alternative to the Weyl certificate

There is a useful way to reduce the numerical burden of this proposition.

One need only prove that the RT spacetime is not conformally flat on an open spacetime neighborhood.

Suppose it were conformally flat there. Analyticity would make it conformally flat throughout the connected RT domain.

Near the center, on an interval where the scalar derivative is nonzero, the scalar gradient is timelike. Put

\[
d\phi=y\,n^\flat
\]

with \(n\) unit timelike.

The vanishing Cotton tensor, applied to the Schouten tensor

\[
P_{ab}=\partial_a\phi\partial_b\phi
-\frac16|\nabla\phi|^2g_{ab},
\]

implies that the spatial derivative of \(y\) vanishes and the normal congruence is geodesic and shear-free. The spatial second fundamental form has the form \(H\gamma\).

The scalar wave equation and Raychaudhuri equation imply, in proper time along the center,

\[
y'=-3Hy,\qquad
H'=-H^2-\frac23y^2.
\]

The center scalar is nonconstant, analytic, and periodic in similarity time. Its proper-time derivative has an isolated zero of finite order at some regular point. If

\[
y(s)\sim A(s-s_0)^m,\qquad m\geq1,
\]

then the first equation gives

\[
H(s)\sim-\frac{m}{3(s-s_0)}.
\]

Its derivative is positive near \(s_0\). This contradicts the second equation.

Thus the Weyl tensor is not identically zero.

Analyticity then supplies some finite time derivative of its spherical electric coefficient on the initial slice that is nonzero on an annulus. One can use the same axial construction there and apply the corresponding time derivative to the pseudoscalar. For smooth profiles the higher regularity needed for this argument is available by choosing the constraint chart at a sufficiently high finite level.

This route needs to be written carefully if adopted. It would remove the necessity of proving a quantitative Weyl lower bound for Proposition 5.1.

The numerical calculation remains useful as an independent check.

---

# 9. The cone theorem

## 9.1 The choice of cone time, line 287

**Verdict — CORRECT WITH REPAIR.**

The asserted bound \(1-2m/r\geq0.567\) is stronger than the displayed numerical certificate.

There is a direct geometric proof of the property needed here.

Let \(s\) be a future affine parameter along an RT generator. The spherical Raychaudhuri equation gives

\[
\frac{d^2r_1}{ds^2}
=-r_1\left(\frac{d\phi_1}{ds}\right)^2\leq0.
\]

If \(dr_1/ds\geq0\) at one point, then it is nonnegative at all earlier points of the generator.

This is impossible because discrete self-similarity gives \(r_1\to\infty\) toward the past and \(r_1\to0\) toward the future.

Therefore \(dr_1/ds<0\) everywhere.

Periodicity then gives a positive lower bound on \(dt/d\tau\) and a finite upper bound.

In particular,

\[
t=-\log r_1=\Lambda\tau+\text{bounded periodic function}
\]

is a valid time coordinate.

No numerical mass estimate is needed for this step.

## 9.2 Section 6.2, step 1, lines 291–294

**Verdict — CORRECT.**

The Sobolev bounds give \(C^{k-2}\) control of the perturbation in the sense required for the coefficient estimates.

For normalized conormal variables near \(\xi=1\), the radial position and angular covector ratios both have linear growth rate \(\mu\).

In spherical symmetry the angular momentum is conserved in the appropriate sense. The radial covector decays at rate \(\mu\), so its ratio with the angular covector has the displayed forward growth.

The angular velocity has a linear term in the angular ratio. The correction to the radial position and radial covector rate is quadratic in the normal variables.

The differentiated Hamilton equations use one derivative of the metric. Thus the perturbative coefficients possess \(k-3\) derivatives.

The displayed normal form is correct.

## 9.3 Section 6.2, step 2, lines 295–297

**Verdict — CORRECT WITH REPAIR.**

The future integral equation is the correct one for the expanding normal directions.

Let

\[
N=\sup_{\tau\geq\tau_0}e^{c'\tau}|\nu(\tau)|,
\qquad
A=\sup_{\tau\geq\tau_0}|\vartheta(\tau)-\vartheta_0|.
\]

For two trajectories in the proposed small ball, the estimates have the form

\[
\begin{aligned}
\|\Delta\nu_{\rm new}\|_N
&\leq C\varepsilon
\left(\|\Delta\nu\|_N+\|\Delta\vartheta\|_\infty\right),\\
\|\Delta\vartheta_{\rm new}\|_\infty
&\leq C\|\Delta\nu\|_N+
C\varepsilon\|\Delta\vartheta\|_\infty.
\end{aligned}
\]

The constants depend on \(c'\) and \(\mu\), which are fixed.

The weighted norm

\[
N+\sqrt\varepsilon A
\]

therefore gives a contraction for sufficiently small \(\varepsilon\).

The sphere-valued angular variable should be handled in uniform local charts, or by the exponential map on the sphere. Include an explicit bound on the angular displacement in the invariant set.

The uniqueness argument for any bounded nearby orbit is also correct.

## 9.4 Section 6.2, step 3, line 298

**Verdict — CORRECT WITH REPAIR.**

The parameter-dependent contraction theorem applies once the function space and the angular charts are specified.

The highest spatial derivative available from \(H^k\) has the requisite Hölder control. For mixed spacetime derivatives at the top continuous order, one can obtain the joint Hölder bound by combining the spatial \(H^2\) estimate with the \(H^1\) estimate for the next time derivative.

The weighted integral maps remain differentiable through order \(k-3\). Each differentiation in the angular parameter either preserves the exponential decay or introduces another already controlled variation.

The angular flow is \(C^{k-3}\)-close to the identity on each slice. Its limiting map is also close to the identity. Inverting the finite-time angular maps therefore gives a \(C^{k-3}\) graph.

The graph time derivatives follow from the invariance equation, with the angular transport term included.

The argument is short but viable at \(k=5\).

## 9.5 Section 6.2, step 4, lines 299–300

**Verdict — CORRECT.**

This is the decisive repair to the earlier derivative count.

Let \(\alpha=\zeta\,dz\) be the canonical one-form.

For the homogeneous quadratic Hamiltonian \(p\),

\[
\alpha(H_p)=2p.
\]

With the usual Hamiltonian sign convention,

\[
\mathcal L_{H_p}\alpha=dp.
\]

Thus its restriction to tangent vectors of the characteristic manifold vanishes. The same holds after rescaling the flow to use \(\tau\) as parameter.

The manuscript's equality \(\mathcal L_{H_p}\alpha=0\) should be understood after pullback to the characteristic manifold.

The normalized covector satisfies

\[
\widehat\alpha(v)
=
\frac{\zeta_\xi(\tau)}{\zeta_\xi(\tau_0)}
\widehat\alpha(D\Phi_{\tau,\tau_0}v).
\]

The first factor decays exponentially. The second remains bounded because the angular flow and the graph have uniformly bounded derivatives.

The limiting argument proves that the graph is conormal.

Consequently,

\[
\partial_Aa=-b_A,\qquad
\partial_\tau a=-\frac{\zeta_\tau}{\zeta_\xi}.
\]

Both right sides are \(C^{k-3}\) functions with the required decay.

Therefore

\[
\boxed{a\in C^{k-2}.}
\]

The extra derivative is real. It is obtained from the conormal relation, without differentiating the Hamiltonian vector field another time.

The earlier review's objection on this point is resolved.

## 9.6 Section 6.2, step 5, lines 301–304

**Verdict — CORRECT.**

The minimum of the differential of the defining function over future causal velocities with unit \(\tau\)-component is a smooth function in the region considered.

For the background it is

\[
m=\mu(\xi-1).
\]

For the perturbation, the spatial differential of the defining function remains nonzero near the graph. The minimizing null vector is smooth there.

The null graph and its time orientation imply \(m=0\) on the graph.

Thus

\[
m=(\mu+O(\varepsilon))\mathcal V.
\]

The exterior inequality forces finite-time escape from the outer ball.

On the interior side the minimizing direction carries the trajectory into the region \(\xi\leq3/4\). The explicitly prescribed radial timelike path reaches the center.

A standard comparison argument also prevents a causal trajectory starting on the graph from crossing to the interior.

This identifies the null graph with the boundary of the causal past of the central future curve in the constructed spacetime.

## 9.7 Section 6.2, step 6, line 305

**Verdict — CORRECT WITH REPAIR.**

Finite proper time along the central curve is clear.

For the curvature argument, the assertion that the periodic background curvature is somewhere nonzero in spacetime does not, by itself, establish blowup along that particular curve.

The required extra fact is available.

The RT scalar restricted to the center is nonconstant. Otherwise its antiperiodicity makes it zero there, and the regular analytic radial wave equation forces its entire Taylor series in the radius to vanish.

Since the scalar is nonconstant on the center, its time derivative is nonzero at some central phase. Spatial derivatives vanish there by spherical regularity.

At that phase the background scalar curvature is nonzero.

Repeating the phase at arbitrarily large similarity times gives

\[
|R_g(\tau_j,0)|\longrightarrow\infty.
\]

The perturbation is exponentially smaller in the rescaled curvature norm.

This proves curvature blowup along a finite-proper-time curve.

The phrase “singular point” should be interpreted in that local sense. A global construction of a causal boundary or a theorem about uniqueness of singular endpoints would require additional definitions.

## 9.8 Section 6.3, step 1, line 308

**Verdict — CORRECT.**

The Hamiltonian covector determines an affinely parametrized null geodesic for the physical metric when raised with the physical inverse metric.

The rescaled and physical null Hamiltonian flows have identical unparametrized characteristic curves and covector evolution in the parameter \(\tau\).

The normalization \(\underline Lu=1\) fixes the tangential vector. The remaining normalization of the affine tangent is constant along each generator.

The relation between the radial covector and the lapse includes an explicit scale factor from the physical metric and the change from \(\tau\) to \(u\). It cancels in the difference from the background.

This justifies use of the first-order Hamilton equation for \(\log\omega\).

## 9.9 Section 6.3, step 2, line 309

**Verdict — CORRECT WITH REPAIR.**

The derivative count here is sound.

The log-lapse difference along a generator is computed from the radial covector evolution and smooth functions of the rescaled metric and the normalized direction. It requires only \(g,\partial g,a,b\).

The resulting integrand has \(k-3\) derivatives and decays like \(e^{-c'\tau}\).

The terminal integral and its angular derivatives converge. Thus

\[
\log(\omega/\omega_1)\in C^{k-3}
\]

with the required decay.

The remaining issue is the implementation of the generator-dependent normalization as an optical coordinate.

I would add the following construction.

Choose a defining function for \(N\) on the initial spacelike slice. Multiply it by a positive angular factor giving the desired normalization of its differential on the initial cut. Solve the null eikonal equation with this initial data, choosing the characteristic branch tangent to \(N\).

Uniqueness of the null geodesic flow implies that the zero level set agrees with \(N\). The angular diffeomorphism established in Section 6.2 prevents intersections of the prescribed neighboring generators of the zero level set.

Along every finite segment one obtains an optical coordinate in a neighborhood of \(N\). The neighborhood may shrink toward the singular end.

The angular normalization is free at the initial cut, so it can remove the limiting integration constant in \(\log(\omega/\omega_1)\).

One also constructs the transverse optical function \(u\) locally from its prescribed values along \(N\). Its differential along the generator is nonzero, so this is a noncharacteristic eikonal prescription for the other branch.

This supplies the missing geometric realization. No uniform transverse neighborhood is required for the estimates on \(N\).

## 9.10 Section 6.3, step 3, line 310

**Verdict — CORRECT.**

The author's answer to the angular-label objection is valid.

The coordinates \(\vartheta\) are the fixed angular coordinates inherited from the ambient Cartesian coordinate system.

The section embedding is

\[
\vartheta\longmapsto
(1+a(\tau,\vartheta))\,\vartheta.
\]

The graph and the metric converge in these fixed coordinates.

Therefore the rescaled section metric converges to the prescribed round metric.

The angular drift of the generators is retained as the shift in the tangential null generator.

If instead the author used angular labels transported from the initial cut, a limiting angular diffeomorphism would generally enter. The present formulation avoids that issue.

## 9.11 Section 6.3, step 4, line 311

**Verdict — CORRECT WITH REPAIR to the tensor conventions.**

The derivative count is now

| Quantity | Available regularity |
|---|---|
| Rescaled metric perturbation | \(C^{k-2}\) |
| Normalized phase-space graph | \(C^{k-3}\) |
| Position graph \(a\) | \(C^{k-2}\) |
| Rescaled null frame and lapse ratio | \(C^{k-3}\) |
| Null second fundamental forms | \(C^{k-4}\) |
| Torsions and lapse connection coefficients | \(C^{k-4}\) |
| Rescaled first scalar derivatives | \(C^{k-3}\) |

The null second fundamental forms use one derivative of the normalized null normals.

The torsions can be recovered from the normal bundle connection along the sections and the angular logarithmic lapse derivative. This avoids an independent transverse derivative of the unknown optical extension.

The scale-invariant factors in `CONE_GENERAL.md` must be interpreted consistently.

In particular,

\[
|\eta|_{r^{-2}\gamma}=r|\eta|_\gamma
\]

for an angular one-form.

For a covariant two-tensor, the norm conversion carries two powers of \(r\). One must specify whether a displayed null second fundamental form is a covariant tensor, a mixed endomorphism, or an orthonormal frame component.

The factors \(r\Omega\widehat{\underline\chi}\) and \(r\Omega^{-1}\widehat\chi\) have their standard interpretation in physical orthonormal components or as shape operators. They should not acquire additional unintended powers of \(r\) by applying a second rescaling of all indices.

The cleanest formulation uses physical orthonormal components throughout, with explicit weights, or consistently uses the rescaled section metric and converts the tensors themselves.

With that interpretation the desired estimate holds through order \(k-4\).

At \(k=5\), the result gives one derivative of the rescaled connection coefficients. The previous derivative-count objection is resolved.

## 9.12 Section 6.3, step 5, line 312

**Verdict — CORRECT.**

For the background,

\[
\mathcal K_1\asymp
e^{(2\Lambda-\mu)\tau}\partial_\tau,
\qquad
\underline L_1\asymp e^{\Lambda\tau}\partial_\tau.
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

The exponentially decaying logarithmic lapse difference preserves this bound.

Thus every generator has the same mean exponent,

\[
\lim_{t\to\infty}-\frac{\log\omega(t,\vartheta)}{t}
=\kappa.
\]

This conclusion is independent of the generator-dependent multiplicative constant in the lapse.

## 9.13 Lines 314–316

**Verdict — CORRECT WITH A MINOR QUALIFICATION.**

The derivative count is correct.

The correction to the uniform-smallness alternative in `CONE_GENERAL.md` is also correct. A uniformly small constant error in the derivative of the logarithmic lapse produces a secular error in the logarithmic lapse.

The bounded distortion statement should refer to the angular flow and the rescaled section distances. Ordinary physical distances shrink like \(r\).

With that clarification, integration of the angular velocity gradient gives the claimed distortion bound

\[
e^{-C\varepsilon/c}
\leq\text{distortion factor}
\leq e^{C\varepsilon/c}.
\]

The asymptotic distortion exponent is zero.

---

# 10. The conditional one-parameter theorem

## 10.1 Corrected gauge modes, line 323

**Verdict — CORRECT.**

An infinitesimal diffeomorphism contributes

\[
\delta\widehat g
=e^{2\Lambda\tau}\mathcal L_Wg_1
=\mathcal L_W\widehat g_1
-2\Lambda W^\tau\widehat g_1.
\]

The scalar variation is \(W\phi_1\).

The residual wave-gauge equation is

\[
\Box_1W^a+R_1{}^a{}_bW^b=0
\]

with the curvature-sign convention of the manuscript.

The correction to the scaling term is essential and is now present.

The field \(\partial_\tau\) is not automatically an allowed residual gauge generator.

## 10.2 Hypothesis (M′), line 325

**Verdict — CORRECT WITH REPAIR as a hypothesis.**

The corrected hypothesis includes the two compulsory symmetry directions and the full generalized spectral space.

It should specify the following points explicitly.

1. The growing physical mode \(Y\) is real and one-dimensional modulo the gauge and symmetry space.

2. The residual gauge directions in the relevant spectral subspace form a linear invariant subspace.

3. The span decomposition is direct after eliminating redundancies.

4. The hypothesis pertains to the same reduced evolution and the same signed half-period convention as Theorem 2.

5. The choice of outer ball is compatible with its later use on \(B'\).

The transversality condition in Theorem 4 effectively enforces some of these requirements. They are still worth including in the hypothesis itself.

There is no proof of (M′) in the manuscript.

## 10.3 Lemma 7.1, lines 327–328

**Verdict — CORRECT.**

Constant scaling of the metric gives the multiplier \(+1\). Scalar translation gives the multiplier \(-1\).

For a scalar-translation gauge representation, averaging over rotations preserves the proposed Lie equations. On the center it would give a periodic scalar with nowhere vanishing derivative. This is impossible.

For scaling, averaging gives \(W\phi_1=0\) along the center. Since the center scalar is analytic and nonconstant, \(W^\tau=0\) there. Rotational symmetry eliminates the spatial component at the center.

Then the Lie derivative of the central time-time metric component vanishes along the center, contradicting the proposed homothety.

A linear combination of these two symmetry directions cannot lie in the invariant gauge space either. The two multipliers are distinct, so spectral projection would separate them.

The earlier hypothesis (M) was indeed false.

## 10.4 Theorem 4, step 1, line 336

**Verdict — CORRECT WITH REPAIR.**

There is an unproved compatibility assertion when the manuscript applies Theorem 2 on \(B'\).

Sobolev-level compatibility on a fixed ball does not automatically prove compatibility between two different outer balls.

Fortunately, strict outflow beyond the cone supplies a short proof.

Let

\[
R:X^k(B')\to X^k(B)
\]

be restriction. Then

\[
RS_{B'}=S_BR.
\]

All future causal curves beginning in the exterior collar \(B'\setminus B\) leave \(B'\) in a uniformly bounded similarity time. Consequently, for some integer \(m\),

\[
S_{B'}^m\ker R=0.
\]

Moreover, the solution at time \(2\pi m\) throughout \(B'\) depends only on the initial restriction to \(B\).

This gives a bounded factorization

\[
S_{B'}^m=AR
\]

for a suitable operator \(A\).

Restriction is then an isomorphism on generalized spectral spaces associated with nonzero eigenvalues. On those spaces \(S^m\) is invertible.

The same argument applies to constrained solutions because the gauge and constraints propagate in the domain of dependence. It can also be applied to the residual gauge-vector evolution.

The smooth extension of exceptional modes into the collar follows.

Alternatively, the argument needs only smooth extensions of the initial gauge-vector jets, followed by a local solution of the vector wave equation. One can avoid most of the ball-independence discussion by formulating (M′) on \(B\) and using such extensions.

The sentence deriving smoothness of \(W\) from the smooth Lie derivative uses the finite-type Killing identity. This is legitimate, including the inhomogeneous case.

## 10.5 Theorem 4, step 2, local change of coordinates, lines 337–339

**Verdict — CORRECT WITH REPAIR for a local coordinate change.**

The wave-map equation is correct.

The ordinary coordinate expression is

\[
g^{ab}\left(
\partial_a\partial_b F^c
-\Gamma(g)^d_{ab}\partial_dF^c
+\Gamma(g_1)^c_{de}(F)
\partial_aF^d\partial_bF^e
\right)=0.
\]

The gauge condition on \(g\) permits replacement of the contracted source connection by the background connection.

The identity is a solution when the coordinate-change parameters vanish.

The hierarchy of nested balls permits a two-sided short-time development and accommodates the moving initial hypersurface.

The \(k+2\) assumption gives ample regularity for the wave-map Cauchy problem, local inversion and Sobolev composition in four dimensions.

A transformed metric loses one derivative through the differential of the inverse diffeomorphism. It therefore belongs to \(H^{k+1}\) on a smaller spacetime neighborhood.

Tracing to the new slice gives

\[
H^{k+1/2}\times H^{k-1/2},
\]

which embeds continuously into \(X^k\).

The use of the shifted slice is legitimate.

The statement that the solution exists on this short strip for the parameters under consideration should include the condition \(|p|\leq C_0\varepsilon\), which appears immediately afterward.

## 10.6 Theorem 4, step 3, lines 340–342

**Verdict — CORRECT WITH REPAIR.**

The asserted first-order expansion is plausible at exactly the claimed regularity. I would require its proof.

A short proof can be organized without twice differentiating the entire quasilinear solution map in its strongest topology.

Let \(F=\mathrm{id}+W_v+R_v\), where the linearized wave map has generator \(-\sum_i v_iW_i\).

The coefficient perturbation from the original small solution is \(O(\varepsilon)\). The wave-map perturbation is \(O(|v|)\). Since the identity solves the wave-map equation for every original metric satisfying the relative gauge, the error in the \(v\)-linearized equation has size

\[
O(|v|^2+\varepsilon|v|).
\]

The Cauchy data of the time-one flow have the same quadratic remainder.

The local energy estimate gives the corresponding bound for \(R_v\) in a Sobolev norm with the required spare derivative.

For the pullback or pushforward of the original perturbation, the difference introduced by composition is bounded by

\[
C|v|\|g-g_1\|_{H^{k+1}}
=O(\varepsilon^2).
\]

The analogous scalar estimate is easier.

The Lie derivative of the smooth background gives the stated linear gauge variation. The sign is correct for a pushforward by the flow of \(-W\).

The chart satisfies

\[
\Psi(\Pi\mathcal D_p+f)
=p\partial_p\mathcal D_0+f+O(\varepsilon^2)
\]

because \(\mathcal D_0=0\) and \(\partial_p\mathcal D_0\in Z\).

Taking traces with one spare derivative yields (7.2) in the manuscript's \(X^{k-1}\) topology, referring here to the expansion in line 341.

The finite-dimensional map is invertible under the stated transversality.

The two additional derivatives in the data are sufficient.

The author should supply these estimates. Merely saying that Taylor's formula loses one derivative does not establish a quadratic remainder for a moving-hypersurface operation.

## 10.7 Theorem 4, step 4, line 343

**Verdict — CORRECT for the adjusted initial data.**

The expansion gives

\[
P\Pi u_0(\theta)=\mathsf L\theta+Pf+O(\varepsilon^2),
\]

where \(\mathsf L\) is invertible.

Choose a parameter ball of radius \(C_0\varepsilon\) with \(C_0\) sufficiently large. The affine displacement and quadratic error cannot create a zero on its boundary.

The degree is the orientation sign of \(\mathsf L\).

The initial complementary coordinate depends on \(\theta\), but the bootstrap needs only a uniform \(O(\varepsilon)\) bound on that coordinate.

The nested-degree proof therefore applies.

This establishes a decaying future development of the adjusted data.

## 10.8 The remaining coordinate problem

**Verdict — GAP. First failing assertion at line 331, with the unsupported inference at line 343.**

The theorem says that the solution with the original data, in suitable coordinates that are \(O(\varepsilon)\)-close to \((\tau,x)\), satisfies the global estimate (7.1).

The actual construction produces a wave map on a short two-sided interval.

It then takes the transformed Cauchy data on a new slice and evolves those data for all future similarity times.

That proves a statement about a future development in a newly chosen gauge. Geometric uniqueness gives local agreement with the original development in the region where the coordinate change has been constructed.

It does not prove that there is a coordinate transformation between the original gauge and the new gauge that remains \(O(\varepsilon)\)-close to the identity for all \(\tau\geq0\).

This distinction is substantive. The exceptional gauge space may include growing residual gauge directions. Removing such a direction by changing the initial embedding can require a coordinate displacement that grows in the original similarity coordinates.

Even in elementary blowup problems, changing the physical blowup time by a small amount produces an unbounded relative change in similarity coordinates near the original blowup time.

No estimate in Section 7 excludes that behavior.

There are two possible resolutions.

**10.8.1. Weaken the coordinate conclusion.**

State that the physical initial data possess a development with a nearby initial embedding and a relative wave-gauge coordinate system in which the decay estimate holds. Require the coordinate adjustment to be \(O(\varepsilon)\) on the initial neighborhood.

This is what the proof supports after the repairs above.

**10.8.2. Retain a global coordinate-closeness conclusion.**

Define the norm and the common domain of the two coordinate systems. Prove global existence, invertibility, and uniform smallness of the transition map or an equivalent theorem.

The current manuscript does not do this.

I would accept the first formulation as the natural geometric one-parameter implication. I would not accept the second as proved.

## 10.9 Section 7.3, the mode hypothesis and quotient

**Verdict — GAP as a proposed route to (M′).**

The numerical table is not a proof of (M′). The author acknowledges this.

There is an additional algebraic issue at line 350.

Showing that the quotient by gauge has the desired spectrum does not automatically produce the asserted decomposition of the full generalized spectral space into gauge modes and eigenvector representatives.

For example, consider

\[
S=
\begin{pmatrix}
\lambda&1\\
0&\lambda
\end{pmatrix},
\qquad
G=\operatorname{span}\{e_1\}.
\]

The gauge subspace \(G\) is invariant. The quotient has a simple eigenvalue \(\lambda\), represented by the class of \(e_2\). There is no eigenvector outside \(G\) lifting that quotient eigenvector.

Thus a quotient calculation can miss a Jordan extension involving gauge directions.

For the degree argument it may suffice to choose a generalized representative of the physical direction. In that case (M′) and the transversality statement should be formulated accordingly.

A rigorous quotient calculation also needs a well-defined closed gauge subspace in the chosen function space and a proof of equivalence between vanishing gauge invariants and membership in that subspace.

The regular axial dipole assertion agrees with [Martín-García and Gundlach, equations (61)–(62)](https://arxiv.org/pdf/gr-qc/9809059#page=6). Their [numerical tables](https://arxiv.org/pdf/gr-qc/9809059#page=19) support the earlier review's concern about the polar dipole.

The reported quadrupole rate is plausible. Its sign remains a numerical assertion.

The statement in line 364 about the required operator error is only a heuristic. A validated spectral exclusion requires a resolvent estimate on a specified contour, including approximation and tail errors. A numerical gap in eigenvalue modulus alone does not supply that estimate.

---

# 11. Background, well-posedness and nontrapping

## 11.1 RT background, lines 29–35

**Verdict — CORRECT.**

I checked [Reiterer and Trubowitz, main result and Sections 2 and 5](https://arxiv.org/pdf/1203.3766).

Their theorem gives a real analytic Einstein–massless scalar field solution in the domain specified in the manuscript, with the stated scaling and scalar-sign properties.

The conversion of the outer boundary gives

\[
|\xi|<\frac{41}{40}.
\]

The center is a removable polar singularity. The frame formulation is regular in Cartesian coordinates there.

The smaller closed balls in line 35 are strictly inside the analytic domain.

There is no hidden assumption of regularity at the actual limiting boundary \(\xi=41/40\). All required background bounds follow from the strict inequalities for \(\xi_1,\xi_2,\xi_3\).

The time slices are uniformly spacelike for the rescaled metric on these compact regions.

The outer spheres are strictly outflow. This persists for sufficiently small \(C^0\) perturbations.

## 11.2 The half-period map, lines 41–43

**Verdict — CORRECT WITH REPAIR.**

The signed half-period evolution is an autonomous map near the background.

The relative gauge is preserved under the discrete background symmetry. The signed scalar identification correctly restores the background.

The notation

\[
S=D\Phi(0)
\]

is stronger than what the proof establishes if \(D\) means Fréchet differentiation \(X^k\to X^k\).

Equation (5.4) establishes differentiation with a derivative of loss. It also identifies the ordinary linearized evolution.

For quasilinear wave equations, strong-space Fréchet differentiability should not be presumed. Small low-frequency perturbations can change the propagation speed of high-frequency perturbations and produce order-one phase changes relative to the high-frequency amplitude.

Nothing in the spectral and shooting arguments requires strong-space Fréchet differentiability.

Define \(S\) directly as the bounded linear evolution of (2.3)–(2.4), with the signed endpoint identification. State that it agrees with the derivative into the weaker space.

This removes an unnecessary assertion.

## 11.3 Andersson–Moncrief, line 46

**Verdict — CORRECT WITH REPAIR to the citation and formulation.**

I checked [Andersson and Moncrief, *Elliptic–hyperbolic systems and the Einstein equations*, Section 2, Definition 2.2 and Theorem 2.3](https://arxiv.org/pdf/gr-qc/0110111#page=7).

The quoted regularity threshold and the order-of-regularity condition are accurate.

There are two qualifications.

First, their Einstein application uses constant-mean-curvature spatial harmonic gauge. The theorem in Section 2 is the more general hyperbolic result that is relevant here.

Second, their continuation statement includes control of the hyperbolicity parameters and the coefficient Lipschitz constants. It also allows departure from the open coefficient domain. Calling it a continuation criterion in \(C^1\) alone suppresses these conditions.

The present application remains routine.

Indeed, define the normal velocity

\[
V=N^{-1}(\partial_\tau U-\beta^i\partial_iU).
\]

The second-order system becomes

\[
\begin{aligned}
\partial_\tau U&=NV+\beta^i\partial_iU,\\
\partial_\tau V&=
N\gamma^{ij}\partial_i\partial_jU
+\beta^i\partial_iV+
F(\tau,x,U,\partial_xU,V).
\end{aligned}
\]

The coefficients are smooth in \(U\), and the lower-order nonlinearities are smooth combinations of the first derivatives.

This has the structure of their equation (2.8), up to the sign convention for the shift and the smooth explicit dependence on time.

One can alternatively introduce

\[
W_i=\partial_iU
\]

and use the first-order symmetric hyperbolic system for \((U,V,W_i)\) at Sobolev level \(k-1\).

At \(k=4\), the level is three, which exceeds \(3/2+1\). The coefficients satisfy the necessary multiplication and Lipschitz estimates on bounded subsets.

The standard first-order formulation is also covered by the framework explained in [Ifrim and Tataru, *Local well-posedness for quasilinear problems*, Theorems 1–2](https://arxiv.org/pdf/2008.05684#page=3).

The explicit time dependence causes no problem on a fixed compact time interval.

The adaptation to \(\mathbb R^3\) can be implemented directly or by compactly supported extension to a sufficiently large flat torus and finite propagation speed.

**My judgment is that this adaptation is routine at the regularities used in this manuscript.** It needs a short paragraph. It does not require a new low-regularity Einstein well-posedness theorem.

## 11.4 Lemma 2.1, lines 70–73

**Verdict — CORRECT.**

The divergence calculation gives

\[
\nabla^aT_{ab}
=-2V^c\partial_c\phi\,\partial_b\phi.
\]

Taking the divergence of the trace-reversed reduced Einstein equation yields

\[
\Box_gV_b+R_b{}^aV_a
=4V^c\partial_c\phi\,\partial_b\phi.
\]

The initial gauge condition eliminates the tangential derivatives of \(V\).

The Einstein constraints then imply

\[
\nabla_nV_b=0.
\]

The homogeneous linear wave equation with zero Cauchy data and outflow boundary forces \(V=0\).

The argument is compatible with the altered scalar reduction.

## 11.5 Extension and ordinary energy bounds, lines 76–79

**Verdict — CORRECT WITH REPAIR.**

Positive lapse and positive spatial metrics can be interpolated as claimed.

Choose the cutoff to complete the interpolation on a compact annulus strictly inside the RT analytic domain. This avoids any assumption on the limiting outer boundary.

Use a fixed extension operator and multiply the extended perturbation data by a fixed cutoff equal to one on the original ball.

The resulting ordinary quasilinear problem has a smooth background, with hyperbolicity uniform for sufficiently small perturbations.

On each fixed interval an ordinary energy inequality has the schematic form

\[
E_k'(\tau)
\leq C_TE_k(\tau)+C_TE_k(\tau)^2
\]

as long as the data remain small.

This gives the existence time and bound required in (2.5).

For the lower-order estimate, the coefficients can be controlled by the higher-order norm, while the unknown occurs linearly in the lower-order energy inequality.

The dependence on \(T\) is harmless for the later fixed-\(T\) contradiction argument.

## 11.6 Theorem 1, line 88, numerical premise

**Verdict — CORRECT WITH REPAIR, subject to certificate verification.**

The identity

\[
j
=1-\frac{\xi}{2\mu}
(\omega_2-P\omega_2-\omega_3+P\omega_3)
\]

follows from the RT variables.

The parity reduction and interpolation variables in `interior/nontrapping.py` are correct.

The existing floating-point log reports grid minimum \(0.109366\), grid error approximately \(0.00721\), and a reference-data error at the scale of \(10^{-7}\).

These numbers are consistent with a positive lower bound near \(0.102\).

The floating-point script does not constitute a formal interval certificate. Its rounding allowance is an estimate for the actual numerical implementation.

The earlier `REVIEW_INTERIOR.md`, line 100, reports a separate Arb calculation with lower bound \(0.088\). The new paper relies on that calculation.

I could not inspect the actual interval script under the directory restriction. I therefore cannot certify that calculation independently.

For a submission, include the interval code, the reference-data conversion proof, the precise data identification, and a machine-checked comparison with a fixed positive rational threshold.

The numerical margin is large. I consider the assertion highly credible.

## 11.7 Theorem 1, step 1, line 90

**Verdict — CORRECT.**

For \(\xi>1\),

\[
u_->0,\qquad u_+<0.
\]

Both null coordinates are nondecreasing toward the future.

Thus

\[
d\log\frac{u_-}{|u_+|}
=\frac{du_-}{u_-}+\frac{du_+}{|u_+|}
\]

is nonnegative.

On the specified bounded radial region, the denominators are controlled by \((1+\xi_2)|T|\).

The claimed inequality for \(d\tau\) follows.

The logarithm is bounded above while \(\xi\leq\xi_2\). Therefore every causal trajectory entering this exterior region escapes in finite similarity time.

## 11.8 Theorem 1, step 2, line 91

**Verdict — CORRECT.**

Radial ingoing null rays inside the cone reach the regular center. Their continuation is outgoing.

An outgoing radial ray crosses \(u_-=0\) before the singular time.

The only nonescaping radial rays are the generators.

## 11.9 Theorem 1, step 3, line 92

**Verdict — CORRECT given \(j>0\).**

Use the affine parameter of the conformally related metric and take \(L\) to be the nonnegative angular momentum magnitude.

The warped-product geodesic equations give

\[
X''=\frac{L^2R_X}{R^3}>0.
\]

Since \(X\to0\) as \(T\uparrow0\), \(X'\) must remain negative and increase toward zero.

For \(T\geq T_0\),

\[
|X'|\leq |X'(T_0)|=q.
\]

The null constraint and \(R\leq C_0X\) imply

\[
T'\geq\frac{L}{C_0X}.
\]

Thus

\[
\frac{dX}{dT}\geq-\frac{qC_0}{L}X.
\]

The resulting exponential lower bound contradicts \(X\to0\).

The argument uses no unverified asymptotic approximation of the geodesic.

---

# 12. Comparison with the primary sources and the earlier review

## 12.1 What is supplied by the literature

The [Reiterer–Trubowitz existence theorem](https://arxiv.org/pdf/1203.3766) supplies the analytic background, its echoing symmetry, a neighborhood across the cone, quantitative parameter bounds, and reference data.

It does not supply the stability theorem under consideration.

[Reiterer, *Finite codimension stability of some time-periodic hyperbolic equations*](https://arxiv.org/pdf/1510.05310), proves an abstract linear theorem under a substantial high-frequency positivity assumption. His introduction explicitly leaves the Einstein application open.

The manuscript's null-geodesic transport argument gives a different sufficient criterion. The result cannot be obtained merely by citing Reiterer.

[Donninger and Moscatelli, *Blowup stability of wave maps without symmetry*](https://arxiv.org/pdf/2601.19516), provide a genuine precedent for the use of high-order coercivity modulo finite rank, spectral decomposition, symmetry adjustments and a finite-dimensional fixed-point argument.

Their paper treats a semilinear wave-map problem around an explicit profile. It does not establish the quasilinear endpoint estimate or the moving-gauge argument required here.

The use of Gérard, Tartar and Coifman–Meyer is appropriate after the minor regularization qualifications discussed above.

The essential spectral-radius calculation is standard and can be proved directly in the Calkin algebra.

## 12.2 Assessment of the responses in Section 8.2

| Earlier objection | My assessment of the new response |
|---|---|
| Spacetime measure to final-time estimate | Substantively resolved. Correct the time window at line 155. |
| Floating-point nontrapping bound | Separate interval result reported. Independent certificate unavailable within the permitted files. |
| Long transient rays | Resolved. |
| Full tensor transport | Resolved, with the signed-periodicity correction. |
| Sufficient regularity thresholds | Resolved. |
| Surviving differentiated coefficients | Resolved. |
| Spectral projection compatibility | Resolved on a fixed ball. |
| Off-gauge scalar equation | Resolved. |
| Constraint closed range and cokernel | Resolved. |
| Constraint-violating modes | Resolved. |
| Explicit axial perturbations | Resolved. |
| Background Weyl certification | Formula resolved. Numerical implementation needs the stated checks. |
| Non-round cone | Correctly left unproved. |
| Meaning of finite codimension at \(k=5\) | Correctly qualified in Section 5.5.1. The introduction should match it. |
| Discontinuous discrete exit map | Resolved. |
| Uniqueness and derivative loss | Substantively resolved. State the lower-level normalized difference bound. |
| Conormality and causal identification | Resolved. |
| Cone derivative count | Resolved. |
| Torsion scaling | Resolved for one-forms. Clarify the remaining tensor conventions. |
| Angular limiting diffeomorphism | Author's response is correct for the chosen coordinates. |
| Lapse normalization | Viable. Add the local optical-coordinate construction. |
| Uniform errors and secular lapse drift | Resolved. |
| Residual gauge formula | Resolved. |
| Algebraic multiplicities | Included in (M′). Gauge-quotient lifting still needs care. |
| Nonlinear gauge adjustment | Local construction substantially improved. Global coordinate claim remains unsupported. |
| Polar dipole discrepancy | Correctly left unresolved. |
| Cubic amplitude argument | Correctly excluded from the proof. |

The author has addressed the earlier review seriously. Most of the identified objections no longer justify rejecting the main argument.

---

# 13. Strongest statement I would sign now

Subject to the RT background theorem and a verified positive lower bound for the nontrapping quantity \(j\), I would sign the following statement with the short analytical repairs described in this report.

Let \(S\) be the signed half-period evolution of the linearized reduced Einstein–scalar system in the specified background wave gauge. Let \(X^k\) be the full Sobolev Cauchy space on a closed ball strictly extending beyond the RT past cone.

Then

\[
\boxed{
r_{\mathrm{ess}}(S|_{X^k})
\leq
\exp\left[
K\left(3\kappa-(k-\tfrac32)(1-\kappa)\right)
\right]
}
\]

for positive integer \(k\), with the level-one realization understood as in Section 3.5 of this report.

Outside every strictly larger spectral circle there are finitely many generalized modes of finite algebraic multiplicity, involving only finitely many angular numbers. The corresponding spectral spaces agree across sufficiently regular Sobolev levels and consist of smooth data.

For \(k\geq5\), choose

\[
e^{Ks_{k-1}}<\rho<1
\]

with a multiplier-free circle.

There is a finite-dimensional exceptional space \(E\) in the linearized constraint space such that every sufficiently small complementary constrained coordinate \(f\) admits a correction \(b\in E\) with

\[
|b|\leq C\|f\|_{X^k}^2.
\]

The resulting nonlinear constrained data have a future similarity-time development satisfying

\[
\|U[\tau]\|_{X^k}
\leq C\|f\|_{X^k}\rho^{\tau/(2\pi)}.
\]

For \(k\geq6\) and \(\rho>e^{Ks_{k-2}}\), the correction is unique in the specified small decaying class and satisfies

\[
|b(f)-b(f')|
\leq C\|f-f'\|_{X^{k-1}}.
\]

This gives a codimension-\(\dim E\) Lipschitz graph on the small \(X^k\) domain.

With the Weyl nonvanishing input, the resulting family contains geometrically nonspherical interiors.

The future endpoint of the central curve has finite proper time and curvature blowup. The boundary of its causal past in the constructed interior is a nearby null graph. With a suitable optical normalization and consistent scale-invariant tensor conventions, the rescaled cone geometry converges with \(k-4\) derivatives and the same mean blueshift exponent \(\kappa\).

I would also sign the local-coordinate version of the conditional one-parameter implication after supplying the estimates in Section 10.6 and the domain compatibility argument in Section 10.4.

I would not sign an unconditional physical codimension-one stability theorem, a global coordinate-closeness conclusion in the original similarity gauge, a non-round-cone theorem, or a statement about generic asymptotically flat collapse.

---

# 14. Remaining gaps and first failing lines

I collect all the outstanding issues affecting the claimed proof or its precise formulation.

## 14.1 Issues affecting Theorems 1–3

| First line | Issue | Required repair |
|---|---|---|
| 43 | Strong-space derivative \(D\Phi(0)\) is asserted without proof. | Define \(S\) as the linearized evolution. State differentiation into the weaker space. |
| 46 | The quoted continuation criterion suppresses part of the Andersson–Moncrief hypotheses. | State the coefficient and hyperbolicity controls. Give the normal-velocity reduction. |
| 48–49 | The citations from memory omit details of the operator-valued and essential-spectrum formulations. | Cite Gérard's actual theorem and give the quotient-algebra argument. |
| 76 | The extension and well-posedness adaptation is compressed. | Specify the compact collar and finite-time symmetric hyperbolic estimate. |
| 88 | The interval nontrapping calculation is invoked through an external script. | Supply the complete interval certificate and exact reference-data conversion. |
| 95 | The full first-order matrix is called \(2\pi\)-periodic. | Use signed equivariance or the full period. |
| 129 | Extraction of a single global local defect measure is implicit. | Add exhaustion and diagonal extraction. |
| 133 | The commutator quadratic-form identity is used at energy regularity without regularization. | Add a Friedrichs or graph-norm approximation argument. |
| 148 | The product classification is imprecise for arbitrary smooth dependence on first derivatives. | State the actual quadratic structure or use a full chain-rule count. |
| 155 | The final-time averaging interval lies partly outside the amplification window. | Average after \(T\) inside \((T,T+\eta)\). |
| 159 | The \(k=1\) weaker-space realization is unspecified. | Use weakly null energy sequences and local Rellich compactness. |
| 165 | Compatibility with \(X^0\) is asserted without defining that realization. | Restrict that clause to \(k\geq2\), or supply the level-zero theory. |
| 166 | Connectedness is stated too broadly for the common resolvent set. | Use the common exterior resolvent component. |
| 207 | The graph topology and the quantifier on \(C'\) are ambiguous. | Specify the \(X^k\) domain and at-most-one conclusion for arbitrary \(C'\). |
| 232 | Zero disturbance and open neighborhoods of the shooting sets are implicit. | Treat zero separately and state the neighborhood argument. |
| 252 | The lower-level normalized difference estimate is omitted. | Add the \(X^{k-2}\) difference energy estimate and the averaged-coefficient expansion. |

The only substantive incorrect inequality in the central high-frequency argument that I found is line 155. Its repair is local and preserves the desired exponential rate.

## 14.2 Issues affecting Proposition 5.1

| First line | Issue | Required repair |
|---|---|---|
| 269 | The stated quantitative Weyl certification depends on the external data conversion and reference enclosure. | Verify exact dyadic conversion and include the final RT correction. |
| `weyl.py` 15–18 | Floating-point coefficients are passed to Arb without proving exact conversion from the RT data. | Use exact dyadic loading or enclose the conversion error. |
| `weyl.py` 18 | The field error is identified with the RefB bound alone. | Add the final correction or use RT's conservative combined bound. |
| `weyl.py` 24–27 | Final threshold certification uses floating-point conversions and rounded output. | Compare Arb intervals directly against rational thresholds. |

The explicit axial construction itself is sound.

## 14.3 Issues affecting Theorem 5

| First line | Issue | Required repair |
|---|---|---|
| 287 | The printed lower bound \(0.5669\) is rounded upward to \(0.567\). | Use a weaker certified bound or the affine Raychaudhuri argument. |
| 288 | Blanket rescaled-metric language can introduce unintended powers of \(r\) for higher-rank tensors. | Specify frame components or the exact tensor rescalings. |
| 297 | The invariant function space for angular variables is incompletely specified. | Use uniform charts and an explicit angular displacement bound. |
| 298 | Differentiability of the weighted fixed-point map is summarized. | Add the parameter differentiation and uniform flow derivative estimates. |
| 299 | The Lie derivative of the canonical one-form vanishes only after restriction to the characteristic manifold. | State the restricted identity. |
| 305 | Curvature nonvanishing somewhere is used to assert a singular central endpoint. | Establish nonvanishing at some central phase. |
| 309 | The generator-dependent affine normalization is asserted to arise from an optical coordinate. | Give the initial optical-data and eikonal construction. |
| 311 | The formulas recovering both torsions and the precise weighted coefficients are implicit. | State the normal bundle identities and rescaled tensor conventions. |
| 316 | The distortion assertion needs its metric specified. | Refer to angular or rescaled section distances. |

I find the claimed \(k-4\) derivative count correct after these clarifications.

## 14.4 Issues affecting Theorem 4 and (M′)

| First line | Issue | Required repair |
|---|---|---|
| 325 | The precise physical quotient and directness of the spectral decomposition are implicit. | Specify the invariant gauge sector, algebraic multiplicities and physical representative. |
| 331 | Global \(O(\varepsilon)\) coordinate closeness is not defined or established. | Restrict the closeness to the initial neighborhood or prove a global transition-map theorem. |
| 336 | Compatibility of exceptional spectral spaces on \(B\) and \(B'\) is used without proof. | Use finite-time escape from the exterior collar. |
| 341 | The moving-slice quadratic Taylor remainder is asserted without estimates. | Establish the wave-map perturbation and Sobolev composition bounds. |
| 343 | A decay theorem for transformed initial data is identified with the stated global coordinate conclusion. | Formulate the geometric development statement precisely. |
| 350 | A physical quotient mode count is treated as sufficient for the full generalized spectral decomposition. | Address gauge Jordan extensions and the quotient realization. |
| 363 | Analytic-mode computations need not exhaust smooth Sobolev eigenmodes. | Prove analytic regularity or perform the exclusion in Sobolev spaces. |
| 364 | Numerical spectral accuracy is discussed without a validated resolvent bound. | Supply contour estimates and truncation error control. |
| 365 | No explicit high-angular-number exclusion is available for the mode computation. | Obtain a quantitative estimate or another rigorous uniform exclusion. |

The last three issues are acknowledged in substance by the author. They concern proving the mode hypothesis. They do not invalidate Theorems 2, 3, or 5.

---

# 15. Probabilities

These are my subjective probabilities that the mathematical statements are correct in their intended interpretation, with ordinary local repairs permitted. They include my uncertainty about the computer-assisted inputs.

They are separate from my judgment about whether the present manuscript is ready for publication.

| Statement | Probability |
|---|---:|
| Theorem 1 | 97% |
| Theorem 2, scalar | 98% |
| **Theorem 2, full reduced system** | **94%** |
| **Theorem 3(i), existence for \(k\geq5\)** | **89%** |
| **Theorem 3(ii), Lipschitz graph for \(k\geq6\)** | **84%** |
| Proposition 5.1, assuming Theorem 3 | 97% |
| **Theorem 5, assuming (5.1)** | **90%** |
| Theorem 4, with the local coordinate interpretation and assuming (M′) | 83% |
| Theorem 4, with uniform global closeness to the original similarity coordinates | 40% |

For the four principal statements requested, my probabilities are therefore **94%, 89%, 84%, and 90%**, respectively.

**Final referee judgment.** The earlier central objections have largely been overcome. I find the combination of conormal transport, the repaired endpoint estimate, the free-boundary constraint right inverse, and the nested degree argument mathematically persuasive. The proof of finite-codimension nonlinear stability is close to a defensible complete proof. The present text still requires the corrections listed above, a reproducible numerical certificate, and a more precise formulation of the one-parameter coordinate conclusion.
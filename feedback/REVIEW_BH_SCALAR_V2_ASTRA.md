# Independent referee report on BH_SCALAR_V2.md

## 0. Overall verdict

**I recommend major revision.** The manuscript contains a credible argument for a substantially stronger result than the first version. In particular, the spherical decay argument deserves serious attention. I found no counterexample to the proposed large-data convergence theorem under the stated restrictions.

I would nevertheless reject the present designation **PROVED** for Theorems 4 and 5. There are gaps in the continuation argument beyond the horizons, in the higher derivative argument, and in the passage from decay of the derivatives of the scalar field to convergence of the scalar field itself.

Several of these gaps have relatively short repairs. I give them below.

| Result | Verdict |
|---|---|
| Theorem 1. Slowly rotating stability | **CORRECT WITH REPAIR** |
| Theorem 2. Full subextremal stability | **CORRECT WITH REPAIR, CONDITIONAL** |
| Theorem 3(a). Free scalar data | **CORRECT** |
| Theorem 3(b). Additional free data and parametrization | **CORRECT WITH REPAIR** |
| Theorem 3(c). Absence of Killing fields | **CORRECT WITH REPAIR** for the global assertion. **GAP** for the strongest local assertion |
| Theorem 4. Large spherical collapse | **GAP** |
| Proposition 4.4. Decay from finite flux | **CORRECT WITH REPAIR** |
| Theorem 5. Open set of collapse data | **GAP** as an unconditional theorem. **CORRECT WITH REPAIR** given the late-slice conclusion of Theorem 4 |
| Section 5.3. Data far from trapped | **GAP** in the written proof. There is a better published input |
| Section 5.4. Glued example | **CORRECT WITH REPAIR** |

The most important positive finding is that the damping mechanism in Section 4 is genuine. The most important negative finding is that a volume estimate used to prove infinite time is false in the stated generality. The latter has a good repair.

### 0.1 Scope of the examination

I read the two manuscripts, the previous referee report, and the supplied scripts and logs in `bh_scalar_v2/`. I did not inspect other directories.

I consulted the primary sources specified in the question. I also consulted the original unique continuation paper and Costa's separate paper on formation of trapped surfaces with positive cosmological constant.

I independently checked the displayed spherical equations and constraint identities. The supplied symbolic script could not be rerun in the available Python environment because SymPy was unavailable. I inspected its equations and its existing log. I did not rerun the numerical evolution. None of my mathematical conclusions depends on that evolution.

I could access the bibliographic record, but not the full text of Christodoulou's 1991 paper through the publisher. I checked the relevant criterion against subsequent work, including Costa's direct positive-\(\Lambda\) theorem. I could not independently verify Zenodo record 24146364.

I take the cited microlocal and hyperbolic PDE theorems as external mathematical inputs. I have checked their applicability here. I have not undertaken a fresh refereeing of their entire proofs.

---

# 1. Theorem 1

## 1.1 What Hintz–Vasy actually prove

The relevant source is Hintz–Vasy, [The global non-linear stability of the Kerr–de Sitter family of black holes](https://arxiv.org/pdf/1606.04014), especially Sections 3–5 and 10–11.

The distinction between their linear and nonlinear results matters.

Their Theorem 11.2 is a vacuum Einstein theorem. It cannot be cited directly as a theorem for Einstein–scalar fields.

Their Theorem 5.14 is a theorem for systems of principally scalar wave equations on stationary vector bundles. This is the correct theorem to use.

I checked the following details.

**1.1.1 Stationary bundle. CORRECT.**

Section 5.1 permits a stationary complex vector bundle of arbitrary finite rank. The complexification of

\[
E=S^2{}^{\mathrm b}T^*M\oplus\mathbb R
\]

is admissible.

The superscript \(\mathrm b\) should be included when working on the compactification. On the physical spacetime the identification with ordinary spacetime covectors is understood.

**1.1.2 Function spaces. CORRECT.**

In physical coordinates, the weighted Sobolev spaces used here are equivalent to exponentially weighted Sobolev spaces in \(t_*\) and the spatial variables. The bars denote extendibility at the relevant faces.

Definition 5.6 gives

\[
\mathcal D^{s,\alpha}
 =
 \bar H_{\mathrm b}^{s,\alpha}(\Omega;E)
 \oplus \bar H^{s+1}(\Sigma_0;E)
 \oplus \bar H^s(\Sigma_0;E).
\]

The two Cauchy components are the restriction of the unknown and its \(t_*\)-derivative.

This last point matters for the proposed scalar modification.

**1.1.3 Stationary operator hypotheses. CORRECT.**

The stationary operator satisfies the following conditions.

- Its principal symbol is the Kerr–de Sitter dual metric times the identity.
- The radial-point subprincipal eigenvalue bound used in Theorem 5.14 is \(\widehat\beta\geq-1\).
- At trapping one needs a pseudodifferential conjugation controlling the skew-adjoint subprincipal symbol. Equation (5.5) gives the precise condition.
- The stationary normal family has the Fredholm and high-frequency properties of Theorem 5.4.

The radial regularity threshold has the form

\[
s>\frac12+\alpha\sup\beta-\widehat\beta.
\]

The scalar wave operator has zero contribution to both relevant skew-adjoint conditions.

**1.1.4 Nonstationary perturbations. CORRECT WITH REPAIR.**

Equations (5.28)–(5.32) describe small, exponentially decaying perturbations of the stationary operator. The coefficients may have finite Sobolev regularity. The perturbation vanishes at the reference point.

The regularity index for the coefficients starts at 14. Remark 5.13 explicitly discusses the two-derivative shift between a metric and the coefficients of its linearized equation.

There is a technical issue with the literal uniform Lipschitz estimate in (5.32). I discuss it in Section 1.6.

**1.1.5 Finite-dimensional modifications. CORRECT.**

Theorem 5.14 allows a continuous family of maps

\[
z(w,\widetilde w,\cdot):
\mathbb C^{N_Z}\longrightarrow\mathcal D^{s,\alpha},
\]

linear in the last variable.

The surjectivity condition in (5.33) is imposed at the reference operator. It concerns the dual of the generalized resonant space in the half-plane above the chosen weight.

The range of \(z\) can include Cauchy data. It need not consist solely of spacetime forcing terms.

For smooth coefficients and smooth data the theorem produces a smooth exponentially decaying solution and finite-dimensional parameters. Its estimates are, schematically,

\[
|c|\leq C\|d\|_{13,\alpha},
\]

\[
\|u\|_{s,\alpha}
 \leq C_s\left(
 \|d\|_{s+3,\alpha}
 +(1+\|\widetilde w\|_{s+4,\alpha})
 \|d\|_{13,\alpha}\right),
 \qquad s\geq10.
\]

These are exactly the estimates relevant here.

See [HV, Theorems 5.4 and 5.14, pp. 49–60](https://arxiv.org/pdf/1606.04014#page=49).

## 1.2 The signature and constraint equations

**CORRECT WITH REPAIR.**

The change of spacetime metric from \(g\) to \(-g\) preserves the connection and the covariant Ricci tensor. Thus the sign change of the cosmological term in the manuscript is correct.

There is a minor convention that should be made explicit. HV Section 2 uses the negative definite metric induced on a spacelike surface by their spacetime signature. Section 2 of the manuscript uses a positive definite \(h\) and

\[
k=\frac12\mathcal L_Nh.
\]

One must make the corresponding identification when inserting the data into HV's map \(i_{b_0}\). With a consistent normal and the definitions in HV, the induced metric changes sign and the second fundamental form is identified according to its defining formula.

This is a convention issue. It has no effect on the stability claim or on the Sobolev indices.

The constraints in Section 2 of version 2 are correct for its stated conventions.

A separate elementary correction is needed throughout. Write \(M>0\) together with \(9\Lambda M^2<1\). The latter inequality alone permits zero or negative mass. Those cases do not have the two positive black-hole and cosmological horizon radii used here.

## 1.3 The gauge-fixed equations and constraint propagation

**Version 1, Section 1, Lemma 1.1. CORRECT.**

Let

\[
\eta=\Upsilon(g)-\Upsilon(g_{b_0,b})-\theta.
\]

With the HV sign convention,

\[
\delta_gG_g(2d\phi\otimes d\phi)
    =2(\Box_g\phi)d\phi.
\]

Indeed,

\[
G_g(2d\phi\otimes d\phi)
 =2d\phi\otimes d\phi-|d\phi|_g^2g.
\]

The Hessian terms cancel after taking the divergence.

Consequently, on a solution of the scalar equation, the gauge constraint satisfies

\[
\delta_gG_g\widetilde\delta^*\eta=0.
\]

There is no additional matter source.

The construction of \(i_{b_0}\) in [HV, Proposition 3.10](https://arxiv.org/pdf/1606.04014#page=39) does not require the vacuum constraints. It supplies the initial gauge condition.

The Einstein–scalar constraints then give

\[
(G_g\widetilde\delta^*\eta)(N,\cdot)=0
\]

on the initial hypersurface. Since \(\eta\) vanishes there, its tangential derivatives vanish there. The preceding equation gives its normal derivative.

Uniqueness for the constraint propagation equation gives \(\eta=0\).

Two facts must be kept separate.

1. HV Theorem 4.2 supplies exponential stability of the modified constraint propagation operator at the stationary background. This enters the microlocal construction.
2. Uniqueness for the homogeneous constraint propagation equation on the resulting spacetime establishes the physical Einstein equation.

Both uses survive the scalar coupling.

## 1.4 Linearization

**Version 1, Section 2, equations (2.1) and (2.2). CORRECT.**

For a metric variation \(q\) and scalar variation \(\psi\), the matter contribution to the metric equation is

\[
-4d\widetilde\phi\otimes_s d\psi.
\]

For \(\Box_g=-\nabla^\mu\nabla_\mu\),

\[
(D_g\Box)(q)\widetilde\phi
 =
 q^{\mu\nu}\nabla_\mu\partial_\nu\widetilde\phi
 +\left(
 \nabla^\mu q_{\mu\nu}
 -\frac12\partial_\nu\operatorname{tr}_gq
 \right)\partial^\nu\widetilde\phi.
\]

Thus the linearization has the form

\[
\mathcal L
 =
 \begin{pmatrix}
 L_{b,\widetilde g}
 &
 -4d\widetilde\phi\otimes_s d
 \\[2mm]
 \frac12(D_g\Box)(\,\cdot\,)\widetilde\phi
 &
 \frac12\Box_g
 \end{pmatrix}.
\]

The off-diagonal entries have differential order at most one in the variations.

At every constant-scalar stationary background they vanish.

They generally do not vanish at later steps of the nonlinear iteration. The manuscript understands this correctly.

## 1.5 Lemma 2.1, steps 1–4

**Step 1. CORRECT.**

Multiplication of the system by two gives the common wave principal symbol.

**Step 2. CORRECT.**

The stationary part is the direct sum of the stationary gauge-fixed Einstein operator and the scalar wave operator.

Terms in the transition region of the interpolated metric belong to the decaying part.

**Step 3. CORRECT.**

The radial-point bound for a direct sum is the lower of the two bounds. The scalar contribution is zero. The tensor analysis of HV Section 9.2 is unchanged.

**Step 4. CORRECT.**

The block conjugation \(Q\oplus1\) works at the trapped set.

These arguments concern the stationary limiting operator. The off-diagonal coefficients during iteration have exponential decay and are treated by the nonstationary theory.

## 1.6 Lemma 2.1, step 5

**CORRECT WITH REPAIR.**

The regularity count is right. The literal assertion about the coefficient estimate needs correction.

The first failing sentence is the last sentence of step 5 in version 1. It says that the stated tame Lipschitz bound follows from product estimates.

As printed, HV (5.32) has a uniform high-norm Lipschitz bound on a neighborhood prescribed by a low norm. General nonlinear coefficient maps do not satisfy this estimate literally.

Already the map \(F(u)=u^2\) illustrates the problem. Take a sequence \(u_n\) bounded in a low Sobolev norm and unbounded in \(H^s\). Let \(v_n=u_n+\epsilon\chi\), where \(\chi\) is fixed and equals one on the support of \(u_n\). Then

\[
F(v_n)-F(u_n)=2\epsilon u_n+\epsilon^2\chi^2
\]

on that support. Its high norm cannot be bounded uniformly by a constant times \(\|v_n-u_n\|_{H^s}\).

The standard valid estimate has an additional term,

\[
\begin{aligned}
\|F(u)-F(v)\|_s
\leq C_s\big(&\|u-v\|_s\\
& +(1+\|u\|_s+\|v\|_s)\|u-v\|_{s_0}\big).
\end{aligned}
\]

The same qualification applies to inverse metrics and to products of coefficients involving the scalar field.

**Repair.** Use the linear perturbation result with the coefficient arrays themselves as parameters. The dependence of the perturbation operator on these arrays is linear. The proof of HV Section 5.2 permits parameter spaces of this type. Its estimates concern the coefficient norms. The parameter does not enter as another unknown in the differential equation.

Alternatively state the corresponding version of the result with ordinary tame dependence, and verify the continuity argument in Proposition 5.16 with the displayed difference estimate.

After composition with the physical coefficient map one obtains

\[
\|\widetilde L\|_{H^{s,\alpha}_{\mathrm b}\mathrm{Diff}^2_{\mathrm b}}
 \leq C_s\big(
 |b-b_0|+\|\widetilde g\|_{s+2,\alpha}
 +\|\widetilde\phi\|_{s+2,\alpha}\big).
\]

The new coefficients are combinations of \(d\widetilde\phi\), second derivatives of \(\widetilde\phi\), and products of first derivatives of the metric and the scalar field.

There is no additional derivative loss.

This issue also occurs in the way HV phrase their own nonlinear application. The first referee noticed it. I would require the repair to be written down.

## 1.7 Lemma 2.2, scalar resonances

**Step 1. CORRECT.**

For \(\operatorname{Im}\sigma>0\), outgoing regularity produces exponential decay at both ends of the static tortoise coordinate. The integrated radial equation gives

\[
\int\mu r^2|v'|^2
 +\ell(\ell+1)\int|v|^2
 =
 \sigma^2\int\frac{r^2}{\mu}|v|^2.
\]

A nonzero solution would require \(\sigma^2\) to be real and nonnegative. This is impossible in the open upper half-plane.

**Step 2. CORRECT.**

For a nonzero real frequency the conserved imaginary Wronskian has opposite outgoing signs at the two horizons. Both leading coefficients vanish.

The regular singular equation then gives the zero solution.

**Step 3. CORRECT.**

At zero frequency the integration by parts forces the mode to be constant.

**Step 4. CORRECT.**

For a possible generalized mode \(Ct_*+f\), equality of the fluxes at the two horizons gives

\[
(r_+^2+r_-^2)C=0.
\]

This excludes a Jordan chain at zero. Repeated differentiation in \(t_*\) excludes higher polynomial powers.

**Step 5. CORRECT WITH REPAIR.**

The regular singular uniqueness argument should include its short justification, especially at zero frequency. There the second independent solution can have a logarithm. Smoothness eliminates it.

There is a simpler external justification for all five steps. Apply Dyatlov's [Theorem 1, Exponential energy decay for Kerr–de Sitter black holes beyond event horizons](https://arxiv.org/pdf/1010.5201#page=1).

That theorem gives decay modulo a rank-one constant term, for a forward solution with forcing, on a region extending beyond both horizons. Multiply a putative nondecaying generalized mode by a time cutoff. The resulting forcing is compactly supported in time. Dyatlov's theorem excludes that mode unless it is constant.

This also settles the question of states supported on the other side of a horizon in the smooth class under consideration.

## 1.8 Lemma 2.3, the scalar modification

**CORRECT.**

The scalar constant is a particularly simple asymptotic parameter because the equations are invariant under addition of a constant.

The augmented parameter space has dimension

\[
4+4+N_\Theta+1.
\]

The last parameter produces scalar Cauchy data \((c',0)\).

At the background the generalized dual resonant space is the direct sum of the tensor dual space and a one-dimensional scalar dual space.

The datum with scalar Cauchy values \((1,0)\) produces the solution \(1\). It cannot have zero pairing with the scalar obstruction, since zero pairing would produce an exponentially decaying solution with the same data.

This is the correct use of HV Proposition 5.7 and the initial-value modification formalism.

The \(b\)-derivative in the scalar equation is also correct. At a nonstationary iterate it contains

\[
\frac12(D_g\Box)(\chi g_b'(b'))\widetilde\phi.
\]

It is exponentially decaying. At the reference solution it vanishes.

No scalar term needs to be added to the gauge modification \(\theta\).

Choosing a smaller common weight \(\alpha>0\) for the two stationary blocks is legitimate.

## 1.9 Nonlinear iteration, steps 1–6

**Step 1. CORRECT WITH REPAIR.**

With the coefficient qualification of Section 1.6, the right inverse has the estimate

\[
\|R(x)d\|_s
 \leq C_s\big(
 \|d\|_{s+3}
 +(1+\|x\|_{s+6})\|d\|_{13}\big),
 \qquad s\geq10.
\]

The scalar block changes neither the \(s+3\) nor the \(s+6\).

**Step 2. CORRECT.**

The nonlinear map has the same differential order as the vacuum map. The new quadratic terms satisfy tame product estimates. The weight causes no problem because a product of two decaying terms has better time decay.

The trace map loses fewer than the two derivatives allowed in the nonlinear estimates.

**Step 3. CORRECT.**

The smoothing operators extend to the scalar component. They can preserve real sections and act as the identity on the finite-dimensional factors.

**Step 4. CORRECT WITH REPAIR.**

The manuscript follows [HV, Theorems 11.1 and 11.2](https://arxiv.org/pdf/1606.04014#page=129) in taking \(d=10\), with initial error in \(\mathcal D^{20,\alpha}\).

The Cauchy components therefore require \(H^{21}\) and \(H^{20}\).

There is a subtle uniformity issue. In the displayed version of HV Theorem 11.1 the smallness threshold depends on constants in estimates for the nonlinear map at high regularity. If one includes the prescribed data in that map, the high-order bound on the map itself can depend on high norms of those data.

For a statement uniform over smooth data small only in the asserted finite norm, I would formulate the Nash–Moser argument for a fixed map with variable right-hand side. This is the intended use of these estimates.

Here is a way to check the claimed regularity which avoids that ambiguity.

Let \(P(0)=0\) be the fixed map, including the two traces, with the reference data subtracted. Solve \(P(x)=f\). Write \(S_j\) for smoothing at frequency \(2^j\).

Use the iteration

\[
h_j=R(S_jx_j)d_j,\qquad x_{j+1}=x_j+h_j,
\]

where

\[
\begin{aligned}
e_j&=P(x_j+h_j)-P(x_j)-DP(S_jx_j)h_j,\\
E_j&=\sum_{k\leq j}e_k,\\
d_j&=S_j(f-E_{j-1})-S_{j-1}(f-E_{j-2}).
\end{aligned}
\]

Use the usual zero conventions for negative indices.

For example, take \(p=16.5\). The induction estimates are

\[
\|h_j\|_s\lesssim \epsilon\,2^{j(s-p)}
\]

for \(10\leq s\leq24\). The second-order tame bounds give

\[
\|e_j\|_s\lesssim
 \epsilon^2\,2^{j(s+12-2p)},\qquad 13\leq s\leq22.
\]

The factor 12 comes from the two derivatives in the equation and use of the \(H^{10}\) low norm of the increment or smoothing remainder.

The smoothed differences of the accumulated errors then give the bound required for \(d_j\), with a gain since \(p>15\). Smallness of \(f\) in \(\mathcal D^{20,\alpha}\) suffices. The coefficient term in the right inverse closes because \(p>16\).

The series converges in \(H^{16,\alpha}_{\mathrm b}\). For smooth \(f\), repeat the estimates with higher exponents. The error improves the exponent from \(p\) to any number strictly below \(2p-15\). The constants in these subsequent estimates can depend on high norms of \(f\). They do not enter the first smallness requirement.

This is one direct way to justify the low-norm assertion. A suitable explicit tame submersion theorem with uniform low-norm smallness is another.

I see no reason to raise the indices in Theorem 1.

**Step 5. CORRECT.**

Constraint propagation was checked in Section 1.3.

**Step 6. CORRECT.**

Weighted Sobolev embedding gives all the asserted pointwise decay estimates.

For the stronger smooth-tame dependence claim in version 1, retain the smooth tame submersion argument used by HV. Existence of an arbitrary continuous right inverse alone would not establish that claim.

Version 2 does not need this stronger assertion.

## 1.10 The Maxwell precedent

**CORRECT.**

I checked [Hintz, The non-linear stability of the Kerr–Newman–de Sitter family of charged black holes](https://arxiv.org/pdf/1612.04489), Remark 1.2, Theorem 4.4 and the proof of Theorem 9.2.

The relevant observations are these.

1. Hintz works with a metric and an electromagnetic potential. The bundle is a sum of symmetric tensors and one-forms.
2. The two fields have their own gauge conditions.
3. A charged background produces genuine stationary coupling. This requires analysis additional to the uncoupled vacuum theory.
4. The nonlinear iteration uses the same \(s+3\), \(s+6\), and \(s\geq10\) estimates.
5. The real-valued problem is recovered using the reality of the operators and the modification spaces.
6. Remark 1.2 explicitly discusses the massless neutral scalar field and a constant scalar limit.

The manuscript describes the precedent accurately.

The scalar statement in the remark is an announced consequence of the techniques. It is appropriate to present Theorem 1 as a proof of its uncharged case.

## 1.11 Massive scalar field

**CORRECT WITH REPAIR.**

With the HV signature and their wave-operator convention, the trace-reversed potential term and the equation

\[
\Box_g\phi=m^2\phi
\]

give the divergence identity used in version 1.

For fixed positive mass, the static radial energy has the additional positive potential term. Even the constant zero mode is excluded.

The slow-rotation neighborhood and spectral gap may depend on the mass. The theorem should say so.

---

# 2. Theorem 2

**CORRECT WITH REPAIR, CONDITIONAL.**

I consulted [Hintz–Petersen–Vasy, Conditional non-linear stability of Kerr–de Sitter spacetimes in the full subextremal range](https://arxiv.org/pdf/2508.06620).

## 2.1 The actual gravitational assumption

Assumption 1.2 includes two assertions.

1. Nonzero upper-half-plane modes of the ungauged linearized Einstein equation are pure gauge.
2. Generalized zero-frequency solutions are accounted for by linearized Kerr–de Sitter solutions and gauge terms.

Both are needed. A statement excluding growing nonzero modes alone would be insufficient.

The abstract perturbation theorem is Theorem 2.13. Its hypotheses accommodate vector bundles and finite-dimensional modifications much as in HV. The trapping analysis and constraint propagation are specific additional inputs for the rotating problem.

The manuscript's use of this framework is reasonable.

## 2.2 Scalar frequencies

**CORRECT WITH REPAIR.**

[Hintz, Theorem 1.1](https://arxiv.org/pdf/2608.25868#page=2) excludes all nonzero outgoing modes in the closed upper half-plane and identifies the generalized zero mode with the constants.

Under passage from \(\partial_{t_*}\) to \(T=\partial_{t_*}+c\partial_{\varphi_*}\), the frequency on an azimuthal Fourier component changes by a real multiple of its azimuthal number.

The imaginary part is unchanged.

One must also address a zero frequency for one stationary field which becomes a nonzero frequency for the other. The scalar constant has azimuthal number zero. Thus the zero resonance remains zero. All other possibilities are excluded by the source theorem.

The mass range in version 2 agrees with Theorem 1.2 of the scalar paper.

## 2.3 Status

The conditional assertion is supported after the same tame-estimate qualification as Theorem 1.

I would remove the categorical statement about what every human expert has or has not checked. I could not independently establish it.

I would retain the conditional formulation without any reliance on that record.

---

# 3. The constraint manifold

## 3.1 Spaces and topology

**Section 2. CORRECT.**

The indicated constraint set with the relative product Sobolev topology is a legitimate space in which to formulate openness.

Taking smooth elements with the topology inherited from

\[
H^{22}\times H^{21}\times H^{22}\times H^{21}
\]

is particularly useful here.

A neighborhood in this topology allows arbitrarily large higher derivatives.

The claim about arbitrary extensions should refer to extensions satisfying the Einstein–scalar constraints and having a development in the usual sense. The assertions proved using domains of dependence are local to that domain.

## 3.2 Lemma 3.1

**CORRECT WITH REPAIR.**

For

\[
h=x^{-2}dr^2+r^2d\sigma^2,\qquad y=rk_T,
\]

the scalar curvature is

\[
R_h=\frac{2}{r^2}(1-x^2)-\frac2r(x^2)'.
\]

The momentum constraint gives

\[
k_s=k_T+rk_T'+r\phi_1\phi_0'.
\]

Substitution into the Hamiltonian constraint gives the asserted equation for \(m\).

The equation is linear in \(m\). The regular-center solution has \(m=r^3\) times a smooth even function for smooth even free data.

The smoothness conditions for the radial metric and extrinsic curvature are those stated.

The continuity assertion has ample regularity margin.

**Repair.** In the smoothing consequence, the instruction to retain the old \(k_T\) on the exterior is inappropriate if the old exterior embedding has only finite regularity. Approximate \(k_T\) there as well, or first choose a smooth exterior embedding.

Constancy of the scalar and vanishing normal derivative suffice for the exterior mass to be constant. Birkhoff's theorem then gives the desired local Schwarzschild–de Sitter geometry.

The one-derivative loss at the center is correctly identified. See [Kehle–Unger, proof of Corollary 1, footnote 7](https://arxiv.org/pdf/2211.15742#page=38).

## 3.3 Theorem 3(a) and (b), numbered steps

### 3.3.1 Step 1. CORRECT

A smooth datum on a closed ball admits a smooth extension to a closed manifold. The metric can be extended positively.

There is no need for the extension to satisfy the constraints outside the ball.

### 3.3.2 Step 2. CORRECT

The conformal ansatz is correct.

The scalar Hamiltonian term transforms with the powers of \(u\) displayed in (3.1). The momentum constraint transforms according to the divergence law for a conformally scaled trace-free tensor.

In particular, the physical normal derivative \(\phi_1\) has not been silently rescaled.

The method is permissible without a constant mean curvature assumption because it is a local implicit-function argument at an existing solution.

### 3.3.3 Step 3. CORRECT

The fixed residual \(f\) is smooth and zero on \(K\).

### 3.3.4 Step 4. CORRECT

The linearization has scalar coefficient

\[
c_1=\widehat R+7|\widehat A|^2+
5\left(\frac23\tau^2-2\Lambda-2\phi_1^2\right)
-2|d\phi_0|_{\widehat h}^2.
\]

The two mixed operators have orders one and zero.

The principal blocks are elliptic. On the closed manifold their index is zero.

The adjoint term requires a factor of four. Indeed,

\[
\int -2\nu\langle\widehat A,LW\rangle
 =\int 4\langle\operatorname{div}(\nu\widehat A),W\rangle.
\]

The manuscript has this factor right.

### 3.3.5 Step 5. CORRECT

This is an important successful addition to version 2.

Let \(p=\nabla\nu\) and \(q=\operatorname{div}X\). The vector equation has principal expression

\[
\Delta X+\frac13\nabla q.
\]

Differentiating the scalar equation introduces \(\nabla X\) and lower derivatives only.

Taking the divergence of the vector equation gives

\[
\frac43\Delta q
 =
 O(X,\nabla X,\nu,\nabla\nu,\nabla p).
\]

The commutators of covariant derivatives introduce curvature times \(X\) or \(\nabla X\).

The potentially dangerous term is

\[
\nabla^i\nabla^j(\nu\widehat A_{ij}).
\]

Its highest derivative of the unknown is a component of \(\nabla p\). This is a first derivative of the augmented unknown.

Consequently the local coordinate components of

\[
U=(\nu,p,X,q)
\]

satisfy

\[
|\Delta_{\widehat h}U|
 \leq C(|U|+|\partial U|).
\]

All components have the same scalar principal part.

This is the system covered by Remark 3 of [Aronszajn's original unique continuation paper](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf#page=8).

There is no outstanding unique continuation gap in this step.

### 3.3.6 Step 6. CORRECT

A nontrivial linear combination of adjoint kernel elements cannot vanish on the entire exterior open set.

Therefore test sections supported in that open set can be chosen to give a nonsingular pairing matrix.

The restricted linearized map with the exterior correction is an isomorphism after choosing the complement of the kernel.

A fixed \(L^2\)-orthogonal complement is convenient. It is compatible with all the Sobolev orders used in elliptic bootstrapping.

### 3.3.7 Step 7. CORRECT WITH REPAIR

Use a local chart for pairs \((\widehat h,\widehat A)\) with \(\widehat A\) trace-free relative to \(\widehat h\).

For example, project a background trace-free tensor onto the trace-free subspace for the nearby metric. The projection is a local isomorphism between the appropriate spaces.

With \(N\geq4\), the indicated Sobolev multiplication and composition statements hold.

The implicit-function theorem applies.

### 3.3.8 Step 8. CORRECT

The exterior modification is zero on \(K\). Smoothness follows from elliptic regularity for the coupled system.

The restriction to \(K\) satisfies the physical constraints.

### 3.3.9 Step 9. CORRECT for (a). CORRECT WITH REPAIR for (b)

The extension of the two scalar functions can be made bounded in the indicated Sobolev spaces and smoothness preserving. This proves (a).

The final sentence of step 9 does not prove the stronger parametrization assertion in (b) for the actual implicit-function selection made in steps 6–8.

A constrained datum on \(K\) satisfies the equations with \(u=1,W=0\) on \(K\). Its arbitrary extension need not satisfy

\[
\mathcal P_\zeta(1,0)=f+z
\]

on the closed manifold.

Here is a repair.

Fix a smoothness-preserving bounded extension operator \(\mathcal E\) for the residuals. Replace the fixed exterior residual in the construction by

\[
f_\zeta
 =
 \mathcal P_\zeta(1,0)
 -
 \mathcal E\big(\mathcal P_\zeta(1,0)|_K\big).
\]

It vanishes on \(K\). At the base point it equals the old \(f\).

Solve

\[
\mathcal P_\zeta(u,W)-f_\zeta-z=0.
\]

The derivative in the unknowns is unchanged.

If a nearby constrained datum is inserted as its own free datum, its restricted residual is zero. Hence \(u=1,W=0,z=0\) solves the global equation. The implicit-function selection returns this solution.

This gives the asserted local surjectivity of the parametrization.

The phrase “free part of \(k\)” should mean the chosen trace-free seed \(\widehat A\). The resulting physical trace-free tensor contains \(LW\). An arbitrarily prescribed physical trace-free tensor is a stronger assertion.

## 3.4 Theorem 3(c)

### 3.4.1 Step 1. CORRECT WITH REPAIR

A metric Killing field preserves the Ricci tensor. Thus it preserves \(d\phi\otimes d\phi\).

Where \(d\phi\neq0\), this implies

\[
d(Z\phi)=0.
\]

On the interior of the zero set of \(d\phi\), the same identity holds because \(Z\phi=0\). Continuity handles the remaining points.

The finite-type property of the Killing equation is correct. A nonzero Killing field has a nonzero first jet at any point of a connected region on which it is defined.

For a spacetime treatment it is most convenient to normalize the spacetime Killing jet \((Z,\nabla Z)\).

### 3.4.2 Step 2. CORRECT WITH REPAIR

On a fixed connected annulus, use Killing transport,

\[
\nabla_a\nabla_b Z_c=R_{cba}{}^dZ_d,
\]

with the appropriate curvature convention.

The smooth family of constrained data gives locally smoothly convergent developments. One can obtain the required finite number of derivative bounds by choosing \(N\) larger when constructing this particular sequence.

Normalized Killing jets then give a nonzero limiting Killing field on that annulus.

The local Killing algebra of nonzero-mass Schwarzschild–de Sitter is generated by the static Killing field and rotations. This also follows from the nonconstant Weyl invariant proportional to \(M^2/r^6\), together with the warped-product geometry.

### 3.4.3 Step 3. CORRECT

On the fixed annulus one obtains

\[
a\nu_0(r)m(r)+\Omega(Y)=\mathrm{constant}.
\]

The radial shift acts trivially on the chosen angular function.

### 3.4.4 Step 4. CORRECT WITH REPAIR

Averaging over the whole sphere eliminates the rotational term. A generic degree-two spherical harmonic with three distinct principal axes has no continuous rotational stabilizer. The suggested choice of \(Y\) also works.

On a spherical annulus where \(r\) is a coordinate, one can choose \(m\) so that \(\nu_0m\) is nonconstant.

This proves absence of a nonzero Killing field on any neighborhood containing the fixed annulus. In particular it excludes a nonzero global spacetime Killing field.

Two qualifications remain.

First, Theorem 3(c) is stated for more general spherical data than those with an areal coordinate. On a constant-radius spacelike piece in a nonstatic part of Schwarzschild–de Sitter, the lapse of the static Killing field can vanish identically. Use proper radial distance and allow an additional radial component in \(\psi\) in that case.

Second, the argument does not exclude Killing fields defined on arbitrarily small open subsets of \(A'\). Such subsets need not contain the normalization point or an entire sphere.

**Verdict for the phrase “not even a local one.” GAP.**

A way to repair this stronger assertion is to use a finite-jet obstruction to Killing fields at every point of a compact subannulus.

Choose \(Y\) real analytic with trivial infinitesimal rotational stabilizer and arrange that the action of the static field on the scalar perturbation has a strictly varying radial component. Use the prolonged Killing equations and the differentiated identities \(d(Z\phi)=0\).

At a limiting point the normalized Killing jet must belong to the background local Killing algebra. The radial identities exclude its static component. The angular identities force all derivatives of \(\Omega Y\) of positive order to vanish at that point. Analyticity of \(Y\) makes \(\Omega Y\) constant, hence zero, on the sphere.

One must justify the limiting jet statement and the uniform finite order on the compact subannulus. The manuscript does not do this.

For Theorem 5, exclusion of a global Killing field already suffices.

---

# 4. Theorem 4

## 4.1 What the cited literature supplies

The description of the earlier literature is substantially accurate.

Costa's [2013 comparison paper](https://arxiv.org/pdf/1309.6982#page=17) identifies the large-data exterior decay problem as a natural objective.

Costa–Girão–Natário–Silva study an interior problem with assumed decay on the event horizon. See [On the occurrence of mass inflation with an exponential Price law](https://arxiv.org/pdf/1707.08975).

Costa–Natário–Oliveira's [Theorem 1.1](https://arxiv.org/pdf/1801.06549#page=5) assumes a complete null line with specified limiting radius and renormalized mass, among other hypotheses. Their result controls an expanding region to the cosmological side.

These results do not prove the exterior relaxation theorem claimed here.

There is also an important omitted reference. Costa's [2020 theorem on trapped-surface formation with positive cosmological constant](https://arxiv.org/pdf/2005.03434) is directly relevant to Section 5.3.

I would make no claim of priority for Theorem 4 on the basis of the searches alone.

## 4.2 The class of data

**Conditions 1–3. CORRECT.**

The combination is geometrically sensible.

The increasing area radius and the sign of \(r_v\) exclude initially future trapped symmetry spheres.

The sign requirement on \(r_u\) in the inner region allows the renormalized mass to be controlled there. The exterior is permitted to become anti-trapped.

The exact exterior and the outer-radius condition provide more geometric room than is needed for some of the estimates. They are useful for locating the cosmological boundary inside the domain of dependence.

**Condition 4. CORRECT WITH REPAIR.**

The class explicitly assumes formation of a trapped or marginally trapped symmetry sphere. It does not deduce this from conditions 1–3.

Specify that the sphere lies in the **future** development determined by the ball.

For a marginally trapped sphere one needs strict trapping shortly afterwards, or a separate argument giving the horizon bound without strict trapping.

At a zero of \(r_v\) with \(r<r_0\),

\[
\partial_u(rr_v)
 =-\frac{\Omega^2}{4}(1-\Lambda r^2)<0.
\]

Thus strict trapping follows immediately in the \(u\)-direction once the inner location is established.

A future zero at \(r\geq r_0\) is excluded by the sign argument below.

The statement in item 0.8 of the manuscript is broader than the actual theorem. The exact exterior, mass bound and expansion assumptions must be retained in any summary.

## 4.3 Equations (4.1)–(4.7)

**CORRECT.**

Put

\[
F=1-\mu=1-\frac{2\varpi}{r}-\frac{\Lambda r^2}{3}.
\]

The relevant mixed equations are

\[
r_{uv}
 =-\frac{r_ur_v}{r}
 -\frac{\Omega^2}{4r}(1-\Lambda r^2),
\]

\[
\phi_{uv}
 =-\frac{r_u\phi_v+r_v\phi_u}{r}.
\]

For \(\zeta=\phi_u/r_u\),

\[
\begin{aligned}
\partial_v\zeta
 &=\frac{\phi_{uv}}{r_u}
   -\zeta\frac{r_{uv}}{r_u}\\
 &=-\frac{\phi_v}{r}
   -\kappa\frac{1-\Lambda r^2}{r}\zeta.
\end{aligned}
\]

For \(\xi=\phi_v/r_v\),

\[
\partial_u\xi
 =-\frac{\phi_u}{r}
   +\gamma\frac{1-\Lambda r^2}{r}\xi.
\]

The cancellation of the \(r_ur_v\) terms is exact.

The mass and lapse equations also have the displayed factors and signs.

There is an important qualification to the damping claim.

- The \(\zeta\) assertion requires \(r_u<0\), hence \(\kappa>0\).
- The \(\xi\) assertion requires \(r_v>0\), hence \(\gamma>0\).

These are established in the regions where the respective estimates are used. The signs are not universal assertions about all double-null regions.

The normalized fields may be undefined on a zero of their denominators. Later claims should respect that distinction.

## 4.4 The special radius and the Nariai issue

**CORRECT.**

For a positive mass satisfying \(9\Lambda M^2<1\),

\[
F_M(r_0)
 =\frac23-2M\sqrt\Lambda>0,
 \qquad r_0=\Lambda^{-1/2}.
\]

The function \(F_M\) is negative near zero and at large radius. It has precisely two positive simple zeros. Hence

\[
r_-(M)<r_0<r_+(M).
\]

The manuscript's damping radius is not the same as the radius where the derivative of the static lapse vanishes. The latter is

\[
r_{\mathrm{stat}}=(3M/\Lambda)^{1/3}.
\]

The distinction is essential. The manuscript uses the right radius for its normalized scalar derivatives.

If one proves

\[
0<M\leq M_0<\frac{1}{3\sqrt\Lambda},
\]

then a Nariai limit is indeed excluded. There is a strictly positive lower bound for \(F\) at \(r_0\) depending on \(M_0\).

No uniform gap is obtained as the initial mass approaches the extremal value.

## 4.5 The extension principle

**CORRECT as an external input, with a qualification about the domain.**

The statement quoted from [Tapia del Moral, Section 7, pp. 56–57](https://arxiv.org/pdf/2611.34542#page=56) is accurate. It covers the positive cosmological constant Einstein–scalar system, including the massless case and smooth regularity.

The source explicitly refers to Kommemi's proof.

[Kommemi, Theorem 1.8 and Section 4.3](https://arxiv.org/pdf/1107.0949#page=19) establish the finite-volume extension principle for the zero-\(\Lambda\) system with more general matter.

For the massless system here the adaptation is especially credible. On a rectangle with

\[
0<c\leq r\leq C
\]

one has

\[
|(rr_u)_v|+|(rr_v)_u|\leq C'\Omega^2.
\]

Finite volume gives integrable one-variable majorants for \(|r_u|\) and \(|r_v|\).

Writing \(w=r\phi\), one finds

\[
w_{uv}=\frac{r_{uv}}r w.
\]

The coefficient has finite \(L^1\) norm since it is controlled by \(\Omega^2\) and the product of the preceding one-variable majorants. Subdivision and the integral equation control \(w\), then its null derivatives in the corresponding integrable norms.

The mixed equation for \(\log\Omega^2\) has integrable terms involving the product of the scalar derivatives, the product of the radius derivatives, and bounded multiples of \(\Omega^2\). One obtains upper and lower bounds on \(\Omega^2\), followed by the usual continuation estimates.

The added cosmological terms have exactly the harmless form required in this argument.

The manuscript should specify why it is applying a maximal-development extension principle in a development determined by a ball. The corner must lie away from the artificial outgoing boundary of the domain of dependence. The estimates locating \(v_C\) strictly inside the initial ball are designed to provide this fact.

## 4.6 The volume identity

**The differential identity is CORRECT. The stated uniform volume conclusion is WRONG.**

The first failing line is the final paragraph of Section 4.2.

The identity

\[
\frac14\iint_D\Omega^2(1-\Lambda r^2)
 =
 -\iint_D(rr_u)_v
\]

gives a useful bound on a characteristic rectangle \(D\) lying wholly on one side of \(r_0\), with appropriate radius bounds.

It does not imply a time-independent volume bound for an arbitrary subregion obtained by intersecting a rectangle with \(r\leq\rho\) or \(r\geq\rho'\).

**Counterexample.** Take exact subextremal Schwarzschild–de Sitter. Choose

\[
r_-<a<b<r_0.
\]

The region

\[
0\leq t\leq T,\qquad a\leq r\leq b
\]

has two-dimensional quotient volume proportional to \(T(b-a)\). It lies uniformly on the supposed favorable side of \(r_0\). It can be enclosed in larger and larger double-null rectangles. Its volume is unbounded as \(T\to\infty\).

The same example works on the cosmological side.

The missing term comes from the moving radial boundary. The integral of \(rr_u\) on a constant-\(v\) edge cannot be substituted for an integral on \(r=\rho\).

**Repair.** Integrate the signed identity on the entire characteristic rectangle. For a rectangle with corners \((U,V),(U',V),(U,V'),(U',V')\),

\[
\frac14\iint_D\Omega^2(1-\Lambda r^2)
 =
 -\frac12
 \big[
 r^2(U',V')-r^2(U,V')
 -r^2(U',V)+r^2(U,V)
 \big].
\]

The right side is bounded by a constant depending on the radius bound.

Thus if the volume of one side of a decomposition is already bounded, the signed identity controls the volume of the other side, provided the coefficient has a fixed strict sign there.

This is sufficient for the intended proof of Lemma 4.2.

---

# 4.7 Section 4.3, Step 1, the region between the horizons

## 4.7.1 Item 1. CORRECT

Along the initial hypersurface, increasing radius corresponds to decreasing \(u\) and increasing \(v\).

In the untrapped part,

\[
\varpi_u\leq0,\qquad \varpi_v\geq0.
\]

Hence the renormalized mass increases outward from zero. It is constant on the prescribed exterior.

## 4.7.2 Item 2. CORRECT

One may write the mass equation without \(\gamma\),

\[
\varpi_u=-\frac{2r^2r_v}{\Omega^2}\phi_u^2.
\]

Consequently a segment with \(r_v\geq0\) has nonincreasing mass in the future \(u\) direction.

At \(r=r_0\), the stated lower bound for \(F\) follows.

## 4.7.3 Item 3. CORRECT WITH REPAIR

The first crossing of \(r=r_0\) on a ray from smaller radius has \(r_v\geq0\), and Raychaudhuri gives \(r_v>0\) before that crossing.

The sentence invoking item 2 at the crossing needs a justification on the **other** null ray.

Item 2 requires nonnegativity of \(r_v\) on the entire incoming segment back to \(K\).

Here is a direct argument.

The incoming segment terminating at the first crossing must start on \(K\) at radius at least \(r_0\). If it started at smaller radius, \(r_u<0\) there and the ingoing Raychaudhuri inequality would prevent it from increasing to \(r_0\).

Along that incoming segment, \(r_u/\Omega^2\) is nonincreasing. Therefore the radius has no strict interior minimum. Its endpoint radii are at least \(r_0\), so the whole segment has \(r\geq r_0\).

It follows from (4.5) that \(rr_v\) is nondecreasing in \(u\) along that segment. It starts strictly positive. Thus it is strictly positive at the crossing.

Now item 2 applies and gives \(F>0\), hence \(r_u<0\).

The curve of crossings exists locally and satisfies

\[
v_*'(u)=-r_u/r_v>0.
\]

This repair removes a possible circularity between items 3 and 4.

## 4.7.4 Item 4. CORRECT WITH REPAIR

The sign in this item is correct.

At \(r>r_0\),

\[
(rr_v)_u>0.
\]

The first-zero argument requires a precise past-closed region to which the first-zero reasoning applies.

One can use the same incoming-segment argument as in item 3. If a point on the outer side has \(r\geq r_0\), its incoming segment from \(K\) stays at least \(r_0\). Thus \(rr_v\) remains positive.

In particular a future-directed outgoing ray that has crossed \(r_0\) cannot turn back.

Include also the rays starting on \(K\) outside \(r_0\), where no first crossing from below is required.

## 4.7.5 Item 5. CORRECT WITH REPAIR

This item contains an important and useful idea.

Every ray in the component reaching \(r_0\) has \(r_v>0\) before the crossing and afterwards. Consequently a trapped sphere bounds the component in its outgoing label.

The proof needs a regular choice of labels before the later horizon normalization. Take labels inherited from regular characteristic coordinates on the initial surface and the regular center.

For a trapped sphere \(p_t\) in the globally hyperbolic future development, its past down to the original compact initial surface is regular. In particular any center segment needed to define the outgoing labels up to the ray through \(p_t\) is regular if that ray originates at the center.

If a ray originates on \(K\) itself, this center argument is unnecessary.

This gives a finite endpoint in the original regular labeling. It does not imply finite affine length or finite normalized time. Those quantities are different.

The manuscript should explicitly distinguish these coordinates. It later uses \(u\to\infty\) for the approach to the same endpoint.

There is no general conclusion here that a naked singularity can never form during spherical collapse. The hypothesis that a trapped sphere belongs to the regular development is doing real work.

## 4.7.6 Item 6. CORRECT WITH REPAIR

The region below both limiting labels must be understood inside the physical double-null domain, respecting \(K\) and the axis.

A point strictly below both labels can be placed in the causal past of a sufficiently late point of the crossing curve. This gives its existence in the development.

On the inner side the sign \(r_u<0\) follows from (4.5) along outgoing rays originating on the regular center or in the initial inner region.

The lower mass bound then follows by integrating \(\varpi_v\geq0\) from the axis or from \(K\).

For an outer point, follow the incoming segment to the crossing curve. Along it \(\varpi_u\leq0\), so its mass is at least the nonnegative mass at that crossing.

This proves

\[
0\leq\varpi\leq M_0
\]

in the indicated region.

The argument for the lower bound in the outer part is particularly important. It would be incorrect to assert outward mass monotonicity everywhere in an anti-trapped region. The manuscript uses a different argument, which works.

## 4.7.7 Item 7. CORRECT

On the incoming segment from \(K\) to the crossing curve, the maximum radius occurs at a point with \(r_u=0\), at an initial endpoint with \(r_u\leq0\), or at the inner endpoint.

In every relevant case,

\[
0\leq F
 =1-\frac{2\varpi}{r}-\frac{\Lambda r^2}{3}.
\]

Since \(\varpi\geq0\),

\[
r\leq\sqrt{3/\Lambda}.
\]

The strict inequality \(r_K>\sqrt{3/\Lambda}\) places the initial endpoint of the limiting incoming ray inside \(K\).

This is the reason for the seemingly excessive outer-radius requirement.

## 4.7.8 Item 8. CORRECT WITH REPAIR

The extension argument for the inner limiting ray is sound once it has a regular initial segment.

At a hypothetical first missing point with \(v_1<v_C\), choose \(U<u_H\) with \(v_*(U)>v_1\). Choose \(V\) in the existing regular segment of the limiting ray.

One has a rectangle with

\[
0<r(u_H,V)\leq r\leq r(U,v_1)<r_0.
\]

The signed rectangle identity now has a fixed strict sign. Hence its volume is finite.

The extension principle excludes the first missing point.

State explicitly how the first regular segment is obtained when the limiting ray originates on the center. This follows from item 5 and local existence.

## 4.7.9 Item 9. CORRECT WITH REPAIR

The incoming limiting ray begins at an interior point of \(K\).

Use a first-missing-point argument and a rectangle to its past whose radius is bounded below by \(\rho'>r_0\).

The radius bound follows from the absence of an interior minimum on incoming rays and from uniform strict endpoint inequalities after choosing the rectangle sufficiently small near the proposed missing point.

The full-rectangle volume identity applies.

Strict positivity of \(r_v\) follows by integrating (4.5) from the initial endpoint, including on the limiting ray.

## 4.7.10 Item 10. CORRECT

If the corner were regular, continuity along the crossing curve would give \(r=r_0\) there.

The mass bound gives \(F\geq c_0>0\). The two null derivatives have the required strict opposite signs.

The implicit-function theorem then continues the crossing curve. This contradicts its maximality.

## 4.7.11 Are these really the two event horizons?

**GAP in the identification as stated.**

The preceding argument constructs two limiting null cones. It does not yet give a definition of event horizon for Theorem 4 or prove coincidence with that definition.

A sufficient repair is to define the future observers by the unbounded timelike tube \(r=r_0\), after proving its future completeness.

In the spherical quotient its causal past has the corresponding two limiting null boundaries. For a point in the interior rectangle, choose a later point on the crossing curve with both labels larger. The timelike connection follows in double-null coordinates.

A point strictly beyond the outgoing limiting label cannot send a future causal signal to that curve. The same applies beyond the incoming limiting label.

This identifies the two cones as the respective causal horizons of the exterior observers within the domain determined by \(K\).

An identification with a black-hole region defined using an entire global de Sitter conformal boundary would require additional results about the exterior continuation.

---

# 4.8 Section 4.4, Step 2, bounds and infinite time

## 4.8.1 Lemma 4.1 and estimate (4.8)

**CORRECT WITH REPAIR.**

The central estimate is right.

Consider the integrating-factor formula on an outgoing ray in \(r\leq\rho_1<r_0\),

\[
\begin{aligned}
|\zeta(v)|
\leq {}&
e^{-a_0\int_{V_1}^v\kappa}
|\zeta(V_1)|\\
&+C\int_{V_1}^v
e^{-a_0\int_{v'}^v\kappa}
|\phi_v(v')|\,dv'.
\end{aligned}
\]

The Cauchy–Schwarz step gives the two factors

\[
\left(\int_{V_1}^v\frac{\phi_v^2}{\kappa}\,dv'\right)^{1/2}
\]

and

\[
\left(
\int_{V_1}^v\kappa(v')
 e^{-2a_0\int_{v'}^v\kappa}\,dv'
\right)^{1/2}.
\]

The second squared factor is exactly

\[
\frac{1-e^{-2a_0\int_{V_1}^v\kappa}}{2a_0}.
\]

It is bounded independently of every pointwise upper or lower bound for \(\kappa\).

This is one of the strongest parts of the manuscript.

The first integral is at most

\[
\frac{2M_0}{r_{\min}^2},
\]

where \(r_{\min}>0\) is a lower bound in the corner rectangle. It is not literally bounded by \(M_0\) without the radius factor.

The uniform positive lower radius comes from restricting to a late rectangle away from the center.

Integration of the lapse equation gives

\[
\log\kappa(u,v)
 =
 \int_{r_H(v)}^{r(u,v)}r'\zeta^2\,dr'.
\]

Consequently \(1\leq\kappa\leq C\).

Across the middle interval, \(F\geq c>0\), so

\[
\int \kappa\,dv=\int\frac{dr}{F}
\]

is uniformly bounded. This permits transport with a bounded unfavorable integrating factor there.

The mirrored proof for \(\xi\) uses the mass loss

\[
-\varpi_u=\frac{r^2\phi_u^2}{2\gamma}
\]

and

\[
\log\gamma(u,v)
 =
 -\int_{r(u,v)}^{r_C(u)}r'\xi^2\,dr'.
\]

It gives \(C^{-1}\leq\gamma\leq1\).

The proof should explicitly state that an incoming ray in the high-radius region cannot have entered that region in the future from below \(\rho_2\) through the central interval. There \(r_u=-\gamma F<0\). This supplies the needed backward transport geometry.

## 4.8.2 Lemma 4.2, infinite normalized time

**CORRECT WITH REPAIR.**

The first failing line is the application of the uniform volume bound to \(\{r\geq\rho_2\}\).

Use the signed identity of Section 4.6 instead.

Suppose the normalized \(v\)-range is finite. On a finite truncation of the corner rectangle,

\[
\operatorname{Vol}\{r\leq\rho_2\}
 \leq4\int \int \kappa\,|dr|\,dv
 \leq C.
\]

Here \(r_u<0\) in the portion under consideration and Lemma 4.1 applies.

On the complement,

\[
1-\Lambda r^2\leq-(\Lambda\rho_2^2-1)<0.
\]

The signed integral over the whole rectangle is uniformly bounded by its four corner radii. The contribution from the first portion is already bounded absolutely. Thus the volume of the complement is bounded too.

Pass to the increasing limit of the truncated rectangles. The whole corner has finite volume. Its radius is bounded above and below away from zero. The extension principle contradicts item 10.

The \(u\) argument is the reflected version. If its range were finite, first bound the volume in \(r\geq\rho_1\) using \(\gamma\), and then bound the remaining portion using the signed identity.

This proves both infinite normalized ranges.

## 4.8.3 Lemma 4.3, limits

**CORRECT.**

On the outgoing limiting ray, with \(\kappa=1\),

\[
r_v=F,\qquad \varpi_v=\frac12r^2\phi_v^2.
\]

Both radius and mass have limits. Thus \(F\) has a limit. Since \(F\geq0\) and its integral is finite, that limit is zero.

The limiting radius lies below \(r_0\). It is strictly positive. Therefore

\[
M=\frac{R}{2}\left(1-\frac{\Lambda R^2}{3}\right)>0.
\]

The root is \(r_-(M)\).

On the incoming limiting ray, with \(\gamma=1\),

\[
r_u=-F,\qquad
\varpi_u=-\frac12r^2\phi_u^2.
\]

The radius is eventually monotone and bounded. The same limiting argument yields the outer root \(r_+(M')\).

It is useful to record a stronger sign here. On the cosmological limiting ray one cannot eventually have \(r_u<0\). If so, \(r\) would decrease while the outer root associated to the decreasing mass would increase. The limiting root identity would be impossible.

Thus \(r_C(u)\) is nondecreasing, with finite total variation. The event horizon radius also has finite total variation.

The equality \(M=M'\) still requires Proposition 4.4.

## 4.8.4 Lemma 4.2, affine completeness

**CORRECT WITH REPAIR.**

The argument should come after Lemma 4.3.

In a regular transverse null coordinate, the affine length of an outgoing null generator is proportional to \(\int\Omega^2\,dv\).

On the outgoing limiting ray,

\[
\partial_v\log|rr_u|=\kappa a=a.
\]

Eventually \(a\geq c>0\). Thus \(|r_u|\) grows exponentially in the chosen transverse gauge. With \(\kappa=1\), the affine integral diverges.

On the cosmological ray,

\[
\partial_u\log(rr_v)=-\gamma a=-a,
\]

which is eventually strictly positive.

The manuscript uses a simultaneous horizon normalization in which the two limiting labels become infinite. Do the affine calculation in a chart regular transversely to the individual horizon, keeping the stated normalization along that horizon. There is no obstruction to this.

---

# 4.9 Section 4.5, Proposition 4.4

## 4.9.1 Step 1. CORRECT

On the inner limiting ray,

\[
\int_{V_1}^\infty |\phi_v|^2\,dv
 \leq\frac{2M_0}{r_{\min}^2}<\infty.
\]

At fixed \(v\),

\[
\partial_r(r\phi_v)=-r_v\zeta.
\]

The identity (4.9) follows.

The bound on \(r_v\) follows from \(\kappa\leq C\), the mass bound, and the positive lower radius.

## 4.9.2 Step 2. CORRECT

The limsup function is bounded and nondecreasing.

For precision define

\[
G_v(s)=
\sup_{\substack{0\leq r-r_H(v)\leq s\\r\leq\rho_2}}
|\zeta(v,r)|.
\]

Then

\[
g(s)=\limsup_{v\to\infty}G_v(s).
\]

The radial domain is compact and the functions are continuous at finite times.

## 4.9.3 Step 3. CORRECT

For fixed \(L\), a backward segment of length \(L\) has

\[
r(u,v-t)-r_H(v-t)
 \leq s+r_H(v)-r_H(v-t).
\]

The error tends uniformly to zero for \(0\leq t\leq L\).

Time in the middle interval is uniformly bounded. The favorable inner damping and the bound \(\kappa\geq1\) give a kernel bounded by

\[
Ce^{-ct}.
\]

This yields the asserted triangular radial integral estimate.

## 4.9.4 Step 4 and (4.10). CORRECT WITH REPAIR

The term containing \(H(v)=|\phi_v(u_H,v)|\) tends to zero for each fixed \(L\), since

\[
\int_0^L H(v-t)\,dt
 \leq L^{1/2}
 \left(\int_{v-L}^vH(w)^2\,dw\right)^{1/2}.
\]

The manuscript says that all terms are bounded. The function \(H\) itself need not be bounded merely because it belongs to \(L^2\). Remove the integrated \(H\) term before taking the limsup.

For the remaining integral define the tail envelopes

\[
G^A(y)=\sup_{v\geq A}G_v(y).
\]

For large \(v\), replace every \(G_{v-t}\) by \(G^A\), and replace the upper integration limit by \(s+\delta\).

The resulting functions are bounded and monotone in \(y\). As \(A\to\infty\), \(G^A(y)\) decreases to \(g(y)\).

Dominated convergence gives

\[
g(s)\leq Ce^{-cL}+C\int_0^{s+\delta}g(y)\,dy.
\]

Let \(\delta\downarrow0\) and then \(L\to\infty\). The constants are independent of \(L\).

Thus

\[
\boxed{g(s)\leq C\int_0^s g(y)\,dy.}
\]

The conclusion \(g=0\) follows directly from Gronwall's inequality.

No decay rate or smallness of the flux is required.

This part of the proposed argument works.

## 4.9.5 Step 5. CORRECT

Once \(\zeta\to0\) uniformly, the radial lapse equation gives \(\kappa\to1\).

The radial mass equation

\[
\partial_r\varpi=\frac12r^2F\zeta^2
\]

gives convergence of the mass to the event horizon limit throughout the inner region.

## 4.9.6 Step 6. CORRECT WITH REPAIR

The asymmetry between the two arguments is real. The manuscript correctly identifies it.

For the outer argument use the distance

\[
s=r_C(u)-r(u,v).
\]

For \(r\geq r_0\),

\[
(rr_u)_v\geq0.
\]

Consequently,

\[
rr_u(u,v)\leq r_C(u)r_C'(u).
\]

The positive part of the right side is integrable. This controls the possible increase of \(r\) along an incoming ray, which is the unfavorable direction when following the ray backwards.

In \(r\in[\rho_1,r_0]\) the sign \(r_u<0\) already gives the needed inequality.

Combining the two facts gives

\[
r_C(u-t)-r(u-t,v)
 \leq s+o(1)
\]

uniformly for bounded \(t\).

The mirrored Volterra inequality follows.

The proof uses finite scalar flux on the cosmological horizon as well. That flux follows from the mass bound established earlier. The remark claiming to use only the event horizon flux is imprecise.

## 4.9.7 Step 7. CORRECT

Along the timelike crossing curve \(r=r_0\), both normalized null times go to infinity.

The two uniform mass limits must agree there.

Thus \(M=M'\).

## 4.9.8 Assessment of Proposition 4.4

This is the most convincing new part of Section 4.

The normalized transverse derivative is the right variable. Its particular damping coefficient is essential. The radial Volterra estimate is genuinely useful because it has no small coefficient requirement.

I would accept Proposition 4.4 after the repairs above, given the preceding geometric and lapse estimates.

---

# 4.10 Lemma 4.5, extension beyond the horizons

**GAP.**

This lemma requires a complete rewrite as a continuation and bootstrap argument.

## 4.10.1 The first failing line

The assertion

\[
|\varpi|\leq C(1+\varepsilon_MB^2)
\]

does not follow directly from the displayed radial mass equation when integrating towards smaller \(r\).

Indeed that equation is

\[
\partial_r\varpi+r\zeta^2\varpi
 =\frac12r^2\left(1-\frac{\Lambda r^2}{3}\right)\zeta^2.
\]

The integrating factor grows in the inward direction. The direct absolute-value estimate gives

\[
|\varpi|
 \leq C(1+\varepsilon_MB^2)
          \exp(C\varepsilon_MB^2).
\]

There is no uniform linear estimate of the asserted form for arbitrary \(B\) from this ODE alone.

The same issue can be seen by freezing the radius coefficients and choosing \(\zeta=B\) on a short radial interval.

An a priori bootstrap bound for \(B\) is necessary.

## 4.10.2 Repair of the mass and lapse estimates

Choose a late starting time \(V\) and a trial bound \(B_*\) larger than the horizon and initial transverse derivative bounds. By smoothness one can choose a small initial segment across the horizon with this bound.

Assume on the bootstrap region that

\[
|\zeta|\leq B_*.
\]

Take \(\varepsilon_M\) sufficiently small that

\[
C\varepsilon_MB_*^2\ll1.
\]

The integrating factor then gives, uniformly,

\[
|\varpi-\varpi_H(v)|
 \leq C\varepsilon_MB_*^2,
\]

and

\[
e^{-C\varepsilon_MB_*^2}\leq\kappa\leq1.
\]

The flux control on each outgoing ray is obtained from the difference of its endpoint masses. Its initial mass on the short transverse segment is close to \(\varpi_H(V)\).

The remaining horizon mass increase

\[
M-\varpi_H(V)
\]

can be made small by choosing \(V\) late.

Use these bounds in (4.8). With the constants chosen in that order one obtains a strict improvement of \(B_*\).

This closes the bootstrap.

If \(B_*\) has to be chosen using values at a late transverse segment, the width must subsequently be shrunk. No uniform width over different solutions is claimed.

## 4.10.3 Repair of the geometry of the extended region

The statement that all earlier points on the same ray lie in the region needs the starting boundary to be specified.

On the inner side take a radial strip ending at a fixed level \(r_-(M)-\varepsilon_M\). Choose the initial transverse segment inside that strip.

The function \(r\) along a fixed outgoing ray has no interior minimum. This follows from (4.7). Its values between the initial point and any point still in the strip therefore remain above the lower radial cutoff.

One must show that the bootstrap region fills the required radial interval at every sufficiently late time.

An important available estimate is

\[
\partial_v\log|rr_u|=\kappa a\geq c>0
\]

in the inner strip.

It gives exponential growth of \(|rr_u|\) along each outgoing ray while it remains in the strip.

A fixed segment of positive transverse width cannot remain entirely within the strip for all time. Integrate the growing transverse derivative across that segment. The difference of \(r^2\) at its ends would exceed the available radial width.

It follows that the lower radial boundary is reached. A first missing interior point before reaching it can be excluded by the extension principle on a suitable rectangle wholly below \(r_0\).

The same construction is needed on the outer side. There one uses

\[
\partial_u\log(rr_v)=-\gamma a\geq c>0.
\]

The mass equation is stable in the outward radial direction, but the lapse now satisfies \(\gamma\geq1\). A bootstrap provides the upper bound for \(\gamma\).

The monotonicity of \(rr_u\) in \(v\) and the sign on the cosmological ray give the corresponding radial strip geometry.

## 4.10.4 Repair of the decay argument

After the uniform bounds are proved, repeat the Volterra argument with the radial distance measured **into** the new strip.

On the inner side this distance is

\[
s=r_H(v)-r(u,v).
\]

The inequality

\[
rr_v(u,v)\leq r_H(v)r_H'(v)
\]

provides the integrable positive part needed for backward comparison.

On the outer side the analogous distance is \(r(u,v)-r_C(u)\).

The horizon fluxes remain the source terms. The lapse bounds supply the uniform damping factors.

I expect these repairs to establish the intended lemma. The manuscript currently gives neither the bootstrap nor the proof of a uniform late radial collar. The extension principle by itself gives no such collar.

---

# 4.11 Lemma 4.6, convergence of all derivatives

**GAP in the written proof.**

The radial induction is promising. The mixed and time derivatives need a triangular argument.

There is also an error in the literal statement concerning the two lapses.

## 4.11.1 Step 1. CORRECT WITH REPAIR

Use the inner chart \((v,r)\). Put

\[
\beta=\kappa F,\qquad
T=\partial_v|_r+\beta\partial_r,
\qquad\omega=\phi_v|_u.
\]

The basic equations are

\[
\partial_r\kappa=r\kappa\zeta^2,\qquad
\partial_r\varpi=\tfrac12r^2F\zeta^2,\qquad
\partial_r(r\omega)=-\beta\zeta.
\]

In particular there is an exact useful cancellation,

\[
\partial_r\beta
 =
 \kappa\left(\frac{2\varpi}{r^2}
                    -\frac{2\Lambda r}{3}\right).
\]

Terms involving \(\zeta^2F\) cancel.

Commuting the scalar transport equation gives

\[
T\zeta_j
 =
 -(\kappa a+j\partial_r\beta)\zeta_j+F_j,
\]

where the terms of \(F_j\) have the lower derivative structure stated in the manuscript.

At the limiting black-hole radius,

\[
F_M'(r_-)=\frac{1-\Lambda r_-^2}{r_-}>0.
\]

Hence there is favorable damping for every fixed \(j\).

On a compact interval strictly separated from that root, \(F_M\) is bounded away from zero. After the zeroth-order convergence is obtained, the time an outgoing ray spends in that interval is uniformly bounded.

The proof should explicitly use the already established zeroth-order convergence to obtain this last assertion. The same reasoning applies in the narrow interior part of the collar.

On the cosmological side write

\[
D=\partial_u|_r-\gamma F\partial_r.
\]

The differentiated transport coefficient at the outer root has the favorable sign because \(a(r_+)<0\) and \(F_M'(r_+)<0\).

The forcing involving \(\omega\) is controlled in \(L^2\) on translated unit intervals. Convolution with an exponentially decaying kernel tends to zero. This suffices for the radial induction. Pointwise boundedness of the horizon derivative has not yet been proved at this stage.

## 4.11.2 Step 2. CORRECT WITH REPAIR

On the overlap introduce

\[
A=\partial_r|_v=\frac1{r_u}\partial_u,\qquad
B=\partial_r|_u=\frac1{r_v}\partial_v.
\]

Both are regular there.

The identities in the manuscript give

\[
B\zeta=-\frac{\xi}{r}-\frac{a}{F}\zeta,
\qquad
A\xi=-\frac{\zeta}{r}-\frac{a}{F}\xi.
\]

The missing commutator is

\[
[A,B]=\left(\frac{a}{F}-\frac1r\right)(A-B).
\]

Also,

\[
A\varpi=\frac12r^2F\zeta^2,
\qquad
B\varpi=\frac12r^2F\xi^2.
\]

Since \(F\geq c>0\) on the overlap, commuting \(A,B\) and applying the two cross equations controls arbitrary mixed derivatives of the scalar variables.

They are finite sums of products of the pure radial derivatives already estimated, with bounded smooth functions of \(r\) and \(\varpi\) as coefficients.

The statement about polynomials in just \(\zeta_j,\xi_j\) is too abbreviated. The coefficient and commutator estimates are needed.

This proves the corresponding mixed scalar and mass estimates in the normalized radial frames.

## 4.11.3 Step 3. GAP, with a repair

The first missing justification is the instruction to repeat the argument for arbitrarily many \(v\)-derivatives.

The expression

\[
r\omega(v,r)
 =\rho_2\omega(v,\rho_2)
   +\int_r^{\rho_2}\beta\zeta\,dr'
\]

requires derivatives of the boundary value at \(\rho_2\), and derivatives of \(\beta\) at the same order. Derivatives of the lapse are among the unknowns.

A workable induction is the following.

Assume all radial derivatives and all mixed derivatives through time order \(m-1\) have been controlled on the inner chart, and similarly on the outer chart.

First obtain time order \(m\) of \(\zeta\) from

\[
\partial_v|_r\zeta
 =
 -\beta\partial_r\zeta-\frac{\omega}{r}-\kappa a\zeta.
\]

The right side requires time derivatives only through \(m-1\).

Obtain time order \(m\) of \(\varpi\) from

\[
\partial_v|_r\varpi
 =
 \frac{r^2\omega^2}{2\kappa}
 -\beta\partial_r\varpi.
\]

For the lapse use

\[
\log\kappa(v,r)
  =\int_{r_H(v)}^r r'\zeta(v,r')^2\,dr'.
\]

The derivatives of the lower endpoint follow inductively from

\[
r_H'=F(v,r_H(v)).
\]

The \(m\)-th derivative of \(r_H\) needs time derivatives of \(F\) only through \(m-1\).

Thus time order \(m\) of \(\kappa\) and \(\beta\) is now controlled.

On the overlap the relation

\[
\partial_v|_r=\beta(B-A)
\]

and the mixed frame estimates give the required time derivatives of \(\xi\). Therefore the boundary values of \(\omega=\beta\xi\) are controlled.

Finally integrate the radial equation for \(\omega\) from \(\rho_2\).

This closes the induction. Use the reflected induction for the outer chart.

The time derivatives with positive order tend to zero. All derivatives of the differences from the stationary functions tend to zero.

## 4.11.4 The literal two-lapse assertion

**WRONG if read as applying to both lapses on both charts.**

The quantity

\[
\gamma=\frac{\Omega^2}{4r_v}
\]

is undefined at a zero of \(r_v\). Such zeros occur in the inner region during collapse and in the exact stationary model on the black-hole horizon when using regular transverse coordinates.

Likewise \(\kappa\) is undefined at a zero of \(r_u\).

The correct assertion concerns \(\kappa\) on the inner chart and \(\gamma\) on the outer chart. Both quantities are available in the overlap.

The same restriction applies to the two normalized scalar derivatives.

This is a statement-level correction.

---

# 4.12 The limiting scalar field

**GAP.**

The last paragraph of the proof admits that the scalar may be close to a constant depending on the slice.

The statement of Theorem 4 claims convergence to a Schwarzschild–de Sitter solution with constant scalar field.

These are different assertions.

Even convergence of every positive-order derivative to zero and square-integrability of a time derivative do not imply convergence of the function. For example,

\[
f(t)=\log(1+t)
\]

has all positive-order derivatives tending to zero and \(f'\in L^2(0,\infty)\).

The manuscript's argument is sufficient for the application to Theorem 1 once the geometric late-slice statement has been established. It does not directly prove a fixed scalar limit.

## 4.12.1 A direct repair using the wave equation

There is a useful conservation identity,

\[
\partial_u(r^2\phi_v)+\partial_v(r^2\phi_u)=0.
\]

Choose a family of spacelike cuts through the exterior rectangle joining the two limiting horizons. The cuts should be the ones constructed from the asymptotic stationary charts. Let \(v_H(T)\) and \(u_C(T)\) be their endpoints.

Integrate the identity over the spacetime region between two such cuts.

The sum of the two signed horizon integrals is determined by the scalar current on the cuts,

\[
\int^{v_H(T)}r_H^2\phi_H'\,dv+
\int^{u_C(T)}r_C^2\phi_C'\,du.
\]

Both horizon terms have the same sign in this formula. The orientation follows by taking the outward future boundaries of the double-null rectangle.

The current on a late cut tends to zero. Its geometric length is uniformly bounded in regular stationary coordinates, and \(d\phi\to0\) uniformly there.

The sum of the two horizon integrals therefore has a finite limit.

Write

\[
A(T)=r_H(v_H(T))^2,\qquad
B(T)=r_C(u_C(T))^2.
\]

Both are bounded, have finite total variation, and approach positive limits. Let

\[
p(T)=\phi_H(v_H(T)),\qquad
q(T)=\phi_C(u_C(T)).
\]

The small spatial oscillation on the cut gives

\[
p(T)-q(T)\longrightarrow0.
\]

Set

\[
J(T)=\int^T A\,dp+\int^T B\,dq.
\]

The conservation identity gives convergence of \(J(T)\).

Put \(D=A+B\). Then

\[
\int^T D\,dp
 =
 J(T)+\int^T B\,d(p-q).
\]

The last integral converges by integration by parts, since \(B\) has bounded variation and \(p-q\to0\).

It follows that \(\int^T D\,dp\) converges. Since \(D\) stays positive and \(1/D\) has bounded variation, integration by parts once more gives convergence of \(p(T)\).

Consequently \(q(T)\) converges to the same constant.

The uniform oscillation estimate on the cuts gives convergence throughout the exterior and then throughout the collars.

This repair uses the actual scalar conservation equation. It does not assume an extra decay rate.

## 4.12.2 An alternative repair

State Theorem 4 first as convergence of the metric, of \(d\phi\), and of the scalar modulo constants.

Apply the repaired Theorem 1 to one sufficiently late slice. This gives a single scalar limit for the full future development of that slice.

For the spherical solution the limiting stationary geometry can be identified with the Schwarzschild–de Sitter limit already obtained.

The direct conservation argument is preferable because it keeps Theorem 4 independent of the nonlinear stability theorem.

---

# 4.13 The final coordinate construction

**CORRECT WITH REPAIR, conditional on the collar and derivative estimates.**

The two metric expressions are

\[
g=-4\kappa^2F\,dv^2+4\kappa\,dv\,dr+r^2d\sigma^2
\]

and

\[
g=-4\gamma^2F\,du^2-4\gamma\,du\,dr+r^2d\sigma^2.
\]

Their transition satisfies

\[
\partial_vu|_r=\kappa/\gamma,\qquad
\partial_ru|_v=-1/(\gamma F).
\]

These are correct, with the stated coordinate normalization.

The proof still needs to handle the relative additive time origins. A derivative tending to one does not imply that the difference of the coordinates tends to a constant. Slow time drift is possible.

For each desired late slice, synchronize the two charts at \(r=r_0\). Express the stationary slice independently in the two charts, choosing the integration constants to coincide at that radius.

Their graph functions then differ by a small \(C^j\) quantity on the fixed compact overlap, by integration in the radial variable.

Interpolate the two graph functions with a fixed smooth radial cutoff. Spacelikeness holds by the uniform stationary margin.

This gives the required late slices. For a global asymptotic coordinate statement, use the matching along \(r=r_0\) as a smooth time-dependent reparametrization. Its first derivative tends to one and the higher derivatives are controlled by the mixed estimates.

The induced metric and the second fundamental form need the corresponding derivatives of the embedding and of the spacetime metric. The all-orders assertion gives sufficient margin. State this explicitly when selecting a slice for Section 5.

## 4.14 Numerical illustration

**CORRECT as an illustration only.**

The numerical log for the \(A=0.45,\ N=8000\) run contains the quoted decrease of \(|\xi|\) near \(r=1\).

The two mass samples agree to the displayed accuracy around the indicated time.

A conclusion that the late residual is definitely a grid effect requires resolution and convergence tests beyond the two displayed runs. The finer run suggests this interpretation.

The experiment does not establish finite flux, a regular limiting horizon, or nonlinear asymptotic stability.

## 4.15 Section 4.7, proposed generalizations

**Condition 4. CORRECT as a limitation of the proof.**

Without a trapped sphere, the finite upper bound for the outgoing horizon label is lost. Dispersal is another possible outcome.

I would avoid claiming a specific threshold singularity behavior without a separate source for the positive cosmological constant problem.

**Condition 2. CORRECT WITH REPAIR.**

The proof suggests that an exact exterior can be weakened substantially. Much of the argument uses the mass bound, the initial expansion signs, and enough room in the initial surface.

The proposed replacement is not established as written. In particular, if the outer-radius condition is also weakened, one needs a new argument ensuring that the limiting incoming label is strictly inside the available initial surface.

Retain all the other hypotheses and prove the needed initial mass and domain bounds separately before stating the generalization as a theorem.

**Rate. CORRECT.**

The Volterra proof gives convergence without a quantitative rate. The subsequent stability theorem can supply exponential convergence from a sufficiently small late slice.

---

# 5. Theorem 5

## 5.1 Definition (5.1)

**CORRECT as a restricted, observer-dependent definition.**

The definition is

\[
\mathcal B=
\{p\in W:r(p)<r_c,\ J^+(p)\cap A=\varnothing\},
\]

with

\[
W=K\cup\Omega_T^\circ,\qquad
A=W\cap\{r\geq r_c\}.
\]

It avoids the first version's most immediate problem. A point beyond the cosmological horizon is no longer classified as a black-hole point merely because it cannot signal to the central observer.

The definition is mathematically legitimate. Its limitations must be stated carefully.

1. It depends on the chosen exterior slab, the coordinates on it, the reference radius on \(K\), and the choice of \(r_c\).
2. It defines a subset of \(W\). Most of the finite-time collapse region is outside \(W\).
3. It does not give a global black-hole region on the maximal development.
4. It does not identify a global event horizon as the boundary of the past of a specified component of conformal infinity.
5. Initial points with \(r\geq r_c\) are excluded by definition.

For the theorem as formulated, choose \(r_c=r_0\). There is a quantitative subextremal margin at that radius.

The assertion that the definition is essentially independent of \(r_c\) is justified in a fixed late timelike subregion. It has not been proved for its restriction to the entire initial ball.

## 5.2 Step 1, Cauchy stability to the late slice

**CORRECT WITH REPAIR, given the late-slice conclusion of Theorem 4.**

This step does not need a uniform long-time estimate over the spherical class.

Fix the spherical development and choose one late spacelike slice whose data lie strictly inside the small-data neighborhood of Theorem 1.

There are four technical requirements.

### 5.2.1 Compactness

The selected slice should lie strictly inside the domain of dependence of \(K\), with a slightly larger compact neighborhood also available.

This is why the collar conclusion and the strict interior location of the incoming limiting cone matter.

Work first with a slightly wider late slice. Restrict to the desired stability slab afterwards.

### 5.2.2 Gauge

Choose a common wave gauge relative to the smooth spherical background on the finite region. Specify the same identification of the late slice for nearby developments.

The reduced Einstein–scalar equations are quasilinear hyperbolic equations with the usual differentiated energy estimates. The constraints and gauge condition propagate.

### 5.2.3 Regularity

The initial perturbation has regularity

\[
(h,\phi_0)\in H^{22},\qquad
(k,\phi_1)\in H^{21}.
\]

Finite-time Cauchy stability gives the metric and scalar with their corresponding first-order Cauchy regularity on a nearby spacelike slice.

There is room to take the induced geometric data in

\[
H^{21}\times H^{20}\times H^{21}\times H^{20}.
\]

There is no missing twenty-second derivative of the extrinsic curvature. The latter is obtained from first derivatives of the metric and the fixed embedding.

An alternative is to choose a foliation of the compact region with the desired late slice as a level surface. This avoids using a crude four-dimensional trace argument.

### 5.2.4 Scalar constant

Choose the reference constant \(c_0\) from the spherical late slice. The small-data threshold in Theorem 1 is independent of this constant by translation invariance.

The spherical argument only needs closeness modulo a constant for this step.

With these specifications, the Cauchy stability argument is correct. It is one of the reasons the proof of the full scalar limit can be separated from the proof of Theorem 5.

## 5.3 Step 2, trapped surfaces and exclusion of a return to \(A\)

**CORRECT WITH REPAIR.**

Choose the late radial band strictly between two fixed radii below the reference black-hole horizon, with positive distance from it.

At the stationary solution the gradient of \(r\) there is timelike with \(r\) decreasing towards the future.

This gives a uniform inequality on future causal directions after normalizing their \(t_*\)-component.

The two null expansions of the fixed coordinate spheres are strictly negative. This persists under sufficiently small \(C^1\) perturbations.

The argument that a future causal curve cannot return requires slightly more than the fact that it exits through a spacelike boundary.

Make explicit that the late slab is contained in the future domain of dependence of the late slice, with both lateral boundaries future outflow boundaries. Every past causal curve from a point of that slab remains in the slab until it reaches the late initial slice.

Thus a future causal curve starting in the late inner band cannot leave through the inner boundary and later return to the slab. Otherwise the reversed curve would give a past entry through a future outflow boundary.

Nor can it return to \(K\), since \(K\) is an initial achronal surface and the band is in its future development.

This proves that the band is contained in the restricted \(\mathcal B\) and contains closed trapped surfaces.

The conclusion persists in any constrained extension of \(K\).

## 5.4 Step 3, the initial ball

**CORRECT WITH REPAIR under the additional hypothesis in item 3.**

The statement of Theorem 5 contains an important conditional clause which should also appear in every summary.

It assumes that the spherical event horizon does not intersect \(K\).

The existence of a future trapped surface does not imply that the initial surface is disjoint from the event horizon. Event horizons can extend backwards through regions with positive outgoing expansion.

An instructive example is an initial slice passing through the regular center after the initial endpoint of an event horizon, while the collapsing pulse is still outside its eventual trapped region. Such slices are compatible with initially untrapped symmetry spheres.

For the claimed conclusion use \(r_c=r_0\).

On \(K\cap\{r\leq r_0\}\), the additional assumption gives \(u<u_H\). The position of the initial endpoint of \(v_C\) also gives \(v<v_C\).

Each such point is chronologically prior to a sufficiently late point of the timelike crossing curve.

The strict chronological relation matters. A causal relation realized by only a null ray need not persist under perturbation.

Compactness gives finitely many timelike witness curves and a common finite late time. Their persistence follows from finite-time Cauchy stability.

For points with \(r\geq r_c\), the conclusion follows from the definition.

The proof needs no global stability theorem for the event horizon itself.

**The unconditional claim that all data of \(\mathcal S\) start with no point in the black hole is unsupported.** The conditional version in the actual theorem is the one to retain.

## 5.5 Step 4, future null incompleteness

**CORRECT.**

The null convergence condition is

\[
\operatorname{Ric}(L,L)=2(L\phi)^2\geq0.
\]

The cosmological term vanishes on null vectors.

For a globally hyperbolic development with a noncompact Cauchy surface and a closed future trapped surface, the Penrose singularity theorem gives future null geodesic incompleteness.

See, for example, the precise formulation in [The 1965 Penrose singularity theorem](https://arxiv.org/pdf/1410.5226).

The assumption of completeness of the initial Riemannian surface is stronger than is needed for that version of the theorem.

This conclusion does not establish curvature blow-up, the nature of the singular boundary, or inextendibility.

## 5.6 Step 5, free scalar perturbations and absence of symmetry

**CORRECT WITH REPAIR.**

Theorem 3(a), with \(N=22\), supplies constrained nearby smooth data for each sufficiently close smooth scalar pair.

Theorem 3(c), even in its weaker global form, gives perturbations whose developments have no global Killing vector field.

For this application the exterior annulus is in an areal coordinate region. The lapse issue discussed in Section 3.4 does not obstruct the argument.

The neighborhood contains spherical data as well. Phrase the result as stability under unrestricted perturbations, with genuinely nonsymmetric examples in the open set.

It does not prove that the subset of data without Killing fields is dense in that open set.

## 5.7 Openness and topology

**CORRECT.**

For each fixed spherical datum, the construction uses strict inequalities at a finite time.

The resulting neighborhood is relatively open among smooth constrained data for the \(H^{22}\times H^{21}\) product topology.

Taking the union over the spherical class gives another relatively open set.

This statement does not require the spherical class itself to be open in the nonsymmetric constraint space.

It is also unnecessary to require nearby data to retain an exactly Schwarzschild–de Sitter outer annulus.

## 5.8 Section 5.2, behavior near the threshold

**GAP in the asserted limiting behavior.**

The proof supplies a positive neighborhood radius depending on each spherical solution. It gives no quantitative lower bound on that radius.

The sentence asserting that the radius tends to zero at the threshold requires a definition of the threshold, a fixed parametrization or metric distance, and a specified choice of neighborhood size.

A simple correct statement is available.

Let \(X\) be the constrained data space with the specified topology. Let \(P\subset X\) be the property established by the theorem. Suppose \(x_n\in\operatorname{int}P\) tends to \(x_*\notin\operatorname{int}P\).

Then

\[
\operatorname{dist}(x_n,X\setminus\operatorname{int}P)
 \longrightarrow0.
\]

This controls the maximal inscribed ball for that property.

For the manuscript's intended threshold one would first have to exhibit the threshold family and verify that its limiting datum does not belong to the interior of the established property.

The current text proves no uniform neighborhood size. That is the appropriate conclusion.

## 5.9 Section 5.3, data far from trapped

**GAP in the written argument. A direct positive-\(\Lambda\) repair is available.**

### 5.9.1 The criterion

Christodoulou's [1991 paper](https://doi.org/10.1002/cpa.3160440305) is the classical source for a trapped-surface criterion in terms of concentration of mass on an outgoing null cone.

The manuscript has the correct qualitative dependence on relative shell width.

A substantially better reference for this manuscript is Costa's [The formation of trapped surfaces in the gravitational collapse of spherically symmetric scalar fields with a positive cosmological constant, Theorem 1](https://arxiv.org/pdf/2005.03434#page=2).

Costa considers a complete outgoing cone from a regular center. Among the assumptions are

\[
r(0,v_2)<\Lambda^{-1/2},\qquad
r_u<0<r_v\quad\text{up to }v_2,
\]

and a condition ensuring that the inner incoming ray reaches the regular axis.

He defines

\[
\delta_0=\frac{r_2-r_1}{r_1},
\qquad
\eta_0=\frac{2(\varpi_2-\varpi_1)}{r_2}.
\]

For sufficiently small \(\delta_0\), a sufficient condition is

\[
\eta_0>c_1\delta_0\log(1/\delta_0).
\]

The conclusion includes the formation of a marginally trapped sphere on \(v=v_2\) and strict trapping immediately afterwards.

Remark 1.1 explicitly discusses arbitrarily small initial mass-to-radius ratio on the cone.

This result eliminates the need to change the cosmological constant.

### 5.9.2 The first failing line of the manuscript

The first substantial omission is

> Smooth the data, solve backward in a thin strip, and choose K there.

Characteristic data close to an outgoing null cone are not automatically spacelike constrained data with the prescribed global properties.

The proposed argument has to control all of the following.

- Regularity at the center.
- The expansions on the new spacelike slice.
- The mass-to-radius ratio on the entire relevant inner part.
- Exact constancy of the scalar and its normal derivative on an outer annulus.
- The outer radius and subextremal mass bound.
- Inclusion of the future trapped sphere in the development determined by the ball.
- Disjointness of the initial ball from the event horizon.

The last condition is teleological. Cauchy stability of a trapped sphere alone does not prove it.

### 5.9.3 A construction that should close the gap

Work directly with \(\Lambda>0\).

Fix a desired small mass ratio \(\delta\). Choose a radius \(r_2\) much smaller than \(r_0\). Give this radius a fixed margin from \(r_0\).

Choose a smooth characteristic pulse supported in a thin shell inside \(r_2\). Make the cone exactly de Sitter in a neighborhood of its vertex and up to the inner shell.

Choose the shell narrow enough that Costa's required mass ratio is much smaller than \(\delta\). Choose its amplitude with strict margins both above the formation criterion and below the prescribed initial mass bound.

The characteristic mass constraint allows this adjustment. In a radius gauge its right side is a positive scalar energy density multiplied by \(F\) in the untrapped part. Small total mass ensures a fixed positive lower bound for \(F\) up to and slightly beyond the shell.

Continue the characteristic cone with constant scalar values outside the shell. Verify the complete-cone hypothesis in Costa's theorem. In an affine null gauge the outgoing radius is then linear outside the support with positive derivative.

The de Sitter interior also verifies the required regular-axis condition for the inner incoming cone if the support starts strictly outside that cone.

Use the characteristic equations on a thin strip to the past of the outgoing segment through the shell. One may choose a transverse incoming segment in the exact de Sitter part. The mixed characteristic system is regular away from the axis. The exact de Sitter piece handles the center.

Choose a smooth spacelike surface slightly to the past of the outgoing cone on the shell. At the center use a regular de Sitter cap. On compact portions away from the center the scalar invariants, radii, mass, and expansion signs are continuous under this displacement.

To arrange an exact exterior, continue the induced free spherical data a short distance beyond the last part needed to determine the trapped sphere. Cut off \(\phi_0'\) and \(\phi_1\) smoothly there. Use Lemma 3.1 to determine the constraints throughout the transition.

Choose the transition sufficiently short after the spacelike slice has been fixed. The derivatives of the cutoff may be large. The mass equation involves the values of \(\phi_0'\) and \(\phi_1\), not derivatives of \(\phi_1\). The added mass can be bounded by the available strict margin.

An exact Schwarzschild–de Sitter spacelike slice can then be continued past \(\sqrt{3/\Lambda}\), choosing its embedding to keep the outgoing expansion positive.

The new outer annulus must be sufficiently far out that the trapped sphere supplied by Costa is in the domain of dependence of the unchanged data.

Finally use a characteristic witness for the event-horizon assertion. A regular outgoing ray starting at the center after the initial slice reaches the large shell radius \(r_2\), whereas the horizon radius is bounded above by \(r_-(M_0)\). For the small mass ratios under consideration,

\[
r_-(M_0)\ll r_2.
\]

At the corresponding incoming label in the inner region the radius decreases strictly with \(u\). The witness ray therefore lies strictly before the event horizon. The center of the initial slice is earlier still.

This gives a way to establish the desired absence of an initial black hole using the geometric estimates of Section 4.3 and Lemma 4.3.

I would require the characteristic-to-spacelike construction and these margins in a separate lemma. The result is plausible and has unusually strong published support. It is not proved by the paragraph currently in Section 5.3.

## 5.10 Section 5.4, the glued example

**CORRECT WITH REPAIR.**

The relevant statements are [Kehle–Unger, Theorem 2A and Corollary 1](https://arxiv.org/pdf/2211.15742), and the [sketch of Corollary 2 in their subsequent paper](https://arxiv.org/pdf/2304.08455#page=23).

The first source supplies spherical characteristic gluing to Schwarzschild. The second explains the use of spheres slightly inside the final event horizon and a limiting Cauchy stability argument.

For positive \(\Lambda\), [Tapia del Moral, Theorem B1](https://arxiv.org/pdf/2611.34542#page=29) is the appropriate direct analogue for gluing to the black-hole horizon. Theorem C1 concerns the cosmological horizon.

The distinction should be corrected in the source table.

For version 1's slightly interior variant, I agree with the following parts of the construction.

1. The scalar Raychaudhuri equation in the chosen null gauge is unchanged.
2. The cosmological factor \(1-\Lambda r^2\) has favorable sign on the chosen characteristic segment.
3. The parity in the pulse amplitudes gives the required odd map of transverse scalar derivatives.
4. At fixed pulse amplitude scale, taking the final negative expansion sufficiently small gives a subextremal mass and a sphere near the inner horizon.
5. The transverse derivative of \(rr_v\) is bounded away from zero. The displacement of the event horizon is of order \(\eta\).
6. Uniform finite-regularity bounds and a compactness argument provide the common local-existence width needed to go to the past.

The derivative-loss repair is appropriate.

Two further changes are needed for literal membership in \(\mathcal S\).

Version 1 only requires the initial exterior to reach \(r_++\varepsilon_M\). This need not exceed \(\sqrt{3/\Lambda}\). Continue the exact exterior farther.

After smoothing, use strict expansion inequalities on the original compact slice and strict trapping at a compact future witness sphere. Both persist. The exact exterior persists with a nearby mass after constrained smoothing, as explained in Section 3.2.

These repairs give an independent route to a nonempty open family of examples even if the general spherical theorem is withheld.

---

# 6. Remaining defects

In decreasing order of mathematical importance, the outstanding issues are the following.

| No. | Defect | Required action |
|---|---|---|
| 6.1 | Lemma 4.5 uses an unjustified inward mass bound | Supply the integrating-factor bootstrap |
| 6.2 | Existence of fixed radial collars for all sufficiently late times | Prove continuation and transverse expansion estimates |
| 6.3 | Lemma 4.6 omits the mixed and time derivative induction | Give the commutator and moving-endpoint induction |
| 6.4 | Theorem 4 claims one limiting scalar constant | Use the conserved scalar current or a subsequent stability argument |
| 6.5 | The volume bound on radially truncated rectangles is false | Use the signed full-rectangle identity |
| 6.6 | The geometric construction of the horizon rectangle has omitted implications | Supply the incoming-segment and first-missing-point arguments |
| 6.7 | Event horizons in Theorem 4 are not defined precisely | Identify the two causal boundaries of an exterior observer tube |
| 6.8 | The late coordinate construction ignores relative time drift | Synchronize charts along the central timelike tube |
| 6.9 | Section 5.3 omits the characteristic-to-spacelike construction | Use Costa's positive-\(\Lambda\) theorem and construct the ball with strict margins |
| 6.10 | The no-initial-black-hole assertion needs its additional hypothesis | Retain the condition on \(u_H\) in every statement |
| 6.11 | The threshold neighborhood assertion has no precise limiting formulation | State only nonuniformity or formulate a distance-to-complement result |
| 6.12 | Theorem 3(b) does not prove surjectivity of its chosen parametrization | Modify the exterior residual |
| 6.13 | Theorem 3(c) conflates a field on a fixed annulus with arbitrary local Killing germs | Weaken the claim or provide the uniform jet obstruction |
| 6.14 | The literal high-norm Lipschitz condition in the HV application is too strong | Use coefficient parameters and ordinary tame difference estimates |
| 6.15 | The Nash–Moser smallness argument needs uniformity in the prescribed data | Formulate the fixed-map, variable-right-hand-side iteration |
| 6.16 | Regularity and signature conventions are occasionally implicit | Specify the data identification, the smoothness of iterates, and the separate horizon charts |
| 6.17 | The glued example has insufficient stated outer extent | Extend its exact exterior beyond \(\sqrt{3/\Lambda}\) |
| 6.18 | The extension principle is used on a ball development without an explicit localization argument | Verify distance from the artificial domain boundary |
| 6.19 | Theorem 2 has an unverified gravitational input | Retain its conditional status |
| 6.20 | The numerical interpretation is stronger than the numerical evidence | Describe the grid effect as a plausible explanation |

Section 8 concerns a separate asymptotically flat program. Its revised list appropriately identifies additional open problems. I make no independent finding of completeness for that program. The positive cosmological constant arguments provide no proof of the asymptotically flat assertion.

---

# 7. The strongest statements I would sign

## 7.1 Local nonlinear stability without symmetry

**Theorem A.** Let \(\Lambda>0\), \(M>0\), and \(9\Lambda M^2<1\). Fix the horizon-crossing stability domain of the Schwarzschild–de Sitter metric of mass \(M\).

There exist \(\epsilon,\alpha>0\) such that smooth constrained Einstein–massless scalar initial data satisfying

\[
\|h-h_M\|_{21}+\|k-k_M\|_{20}
+\|\phi_0-c_0\|_{21}+\|\phi_1\|_{20}<\epsilon
\]

have a future solution on that domain which converges exponentially in every derivative to a slowly rotating Kerr–de Sitter metric and a constant scalar field.

The smallness threshold is independent of \(c_0\).

The exact inputs are the stationary and nonstationary linear theory of HV, their gravitational mode stability, trapping and constraint damping results, the scalar resonance statement, the modification argument, and the tame iteration with the qualifications in Section 1.

The scalar resonance input can be proved by the radial argument in the manuscript or obtained from Dyatlov.

I would sign this theorem after the technical repairs. I regard its mathematical content as well supported.

## 7.2 Local constrained data

**Theorem B.** Let \(x_1\) be a smooth Einstein–massless scalar constrained datum on a closed ball. For any integer \(N\geq4\), every sufficiently close smooth pair of scalar Cauchy data in \(H^N\times H^{N-1}\) is attained by smooth constrained data with gravitational data close in the corresponding norms.

The remaining conformal seed data may also be varied locally. Near a spherical datum with a nonzero-mass Schwarzschild–de Sitter annulus in an areal radius coordinate, every such neighborhood contains data whose development has no nonzero global Killing field.

The exact inputs are Sobolev extension, elliptic Fredholm theory, the common-principal-part unique continuation theorem of Aronszajn, and the Banach implicit-function theorem.

The essential new elliptic argument is correct.

## 7.3 A spherical exterior convergence result

**Theorem C, with the geometric hypotheses stated explicitly.** Suppose a smooth spherical Einstein–massless scalar development contains a double-null exterior rectangle with regular limiting black-hole and cosmological null sides, positive lower and finite upper radius bounds, nonnegative mass bounded by a strictly subextremal \(M_0\), and the expansion signs of Sections 4.3–4.4. Suppose the future corner is absent and the continuation principle applies there.

Then the two normalized null times are infinite. The two horizon radii converge to the inner and outer radii of one common positive subextremal mass. The horizon generators are future affinely complete. The normalized transverse scalar derivatives tend uniformly to zero in their respective exterior regions. The corresponding lapse functions tend to one, and the mass tends uniformly to that common mass.

This follows from the signed volume repair, the lapse-independent estimate, and the radial Volterra argument.

The initial hypotheses of \(\mathcal S\) appear sufficient to construct this rectangle after the geometric repairs in Section 4.7.

I would sign this zeroth-order exterior result with those repairs. I would require the full proof of the collars and derivative induction before signing the all-orders version of Theorem 4.

## 7.4 The open-set theorem with an explicit late-slice hypothesis

**Theorem D.** Suppose a smooth spherical datum on \(K\) has a development containing a compact spacelike hypersurface strictly inside its domain of dependence, with induced data sufficiently close to the Schwarzschild–de Sitter stability data of a positive subextremal mass and a constant scalar field in the norms of Theorem A.

Suppose also that every point of the designated inner part of \(K\) is chronologically prior to a fixed compact portion of the future exterior observer tube.

Then there is a relatively open neighborhood of the datum in the smooth constrained data with the \(H^{22}\times H^{21}\) topology such that each development has the following properties.

1. It contains a future-complete exterior observer region extending slightly beyond both limiting horizons.
2. On that region the metric and scalar field converge exponentially in all derivatives to Kerr–de Sitter and a constant scalar.
3. It contains closed trapped surfaces in the restricted black-hole region of (5.1).
4. The initial ball has empty intersection with that restricted black-hole region.
5. Each development arising from a complete noncompact Cauchy extension is future null geodesically incomplete.

If the base datum has the Schwarzschild–de Sitter annulus of Theorem B, the open neighborhood contains genuinely nonsymmetric data and permits arbitrary sufficiently small smooth scalar perturbations.

The exact inputs are Theorems A and B, finite-time Cauchy stability, geometric uniqueness and domain of dependence, and the Penrose singularity theorem.

The corrected spherical gluing construction gives examples satisfying the explicit late-slice and visibility hypotheses. For a finite-regularity glued solution one first uses finite-time stability at the glued solution and constrained smoothing. One then applies Theorem A to the smooth nearby data.

I would sign this open-set result after the stated repairs to the gluing example.

The additional universal claim that every datum in \(\mathcal S\) supplies the required late slice depends on completing Theorem 4. The additional assertion about the initial ball requires its separate visibility hypothesis.

---

# 8. What kind of weak cosmic censorship statement this would be

Theorem 5 describes **stable examples of gravitational collapse with a regular future exterior**, for positive cosmological constant and a genuine matter field, allowing perturbations with no symmetry.

The result would have real content.

A spherical solution forms a trapped sphere after a possibly large dynamical evolution. At sufficiently late time its exterior enters a regime controlled by black-hole stability. Small perturbations of the original data can then be evolved through that entire finite dynamical phase. They enter the same stability regime.

This produces an open family in the full constrained data space. The perturbations can carry nonspherical scalar radiation and nonspherical gravitational degrees of freedom.

Exterior observers in the prescribed region can continue indefinitely. The future geometry they see settles to Kerr–de Sitter. Closed trapped surfaces occur on their inner side.

For data satisfying the initial visibility condition, the restricted black-hole region forms during the evolution.

There are important limits to this interpretation.

1. **Genericity.** An open family does not establish a generic weak cosmic censorship conjecture. No density result is supplied.
2. **Global infinity.** The construction does not prove completeness of an entire future de Sitter conformal boundary. The exterior slab ends slightly beyond the cosmological horizon.
3. **Global visibility.** Definition (5.1) supplies a restricted causal classification. It does not prove a global absence of naked singularities relative to every possible exterior extension.
4. **Threshold behavior.** No theorem is obtained for critical data or singularities at the boundary of black-hole formation.
5. **Interior structure.** Null incompleteness does not classify the singularity or establish strong cosmic censorship.
6. **Cosmological constant.** Nothing here settles weak cosmic censorship for asymptotically flat spacetimes.
7. **Initial horizon position.** Formation of trapped surfaces and the absence of an initial event horizon are separate properties.

If Theorem 4 is completed, the particularly interesting advance would be extension of this stability-of-collapse argument from specially glued examples to every spherical solution satisfying the stated class assumptions, including solutions with a long nonlinear dynamical phase.

That would be a substantially stronger result than the version examined by the first referee.

---

# 9. Ranking

From best supported to least supported, my ranking is as follows.

| Rank | Theorem | Reason |
|---|---|---|
| 1 | **Theorem 1** | Strong published analytical framework. The scalar linearization and resonance argument fit it. Remaining issues concern tame-estimate formulation and uniformity. |
| 2 | **Theorem 3** | The coupled unique continuation argument succeeds. The main free-scalar result is proved. The parametrization and strongest local symmetry assertion need repairs. |
| 3 | **Theorem 4** | The damping, flux, mass, and Volterra arguments are persuasive. The full continuation and all-orders theorem still requires substantial proof. |
| 4 | **Theorem 5** | Its conditional Cauchy stability argument is strong. Its full scope inherits the unfinished parts of Theorem 4 and adds initial visibility and threshold qualifications. |

If evaluated solely as an implication from a precisely stated late-slice hypothesis, Theorem 5 would rank above Theorem 4.

**Final assessment.** The first referee was substantially right about the small-data stability mechanism. Version 2 successfully supplies the central elliptic unique continuation argument. Its most interesting new contribution is the normalized transverse derivative method and the radial Gronwall argument for large spherical data. Those deserve preservation and expansion.

The central task of the next revision is a rigorous proof of the uniform horizon collars and their higher derivatives. Together with the signed volume correction and the scalar-current argument, that would address the main barriers to a full proof of Theorems 4 and 5.
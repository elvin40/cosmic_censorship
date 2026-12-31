# Independent referee report on INTERIOR.md

## 0. Overall assessment

**Recommendation: major revision.**

I think the proposed mechanism for finite-codimension nonlinear stability is credible. I would take it seriously as a research program. I would not accept Theorem 3 as proved in its present form.

The first referee correctly identified the two missing symmetry modes. I found several additional problems. The most important concern the passage from microlocal propagation to a uniform estimate for the evolution map, the regularity of the invariant null hypersurface, and the normalization of the cone quantities.

There is also a distinction between a proof of existence with finitely many adjustable parameters and a stable-manifold theorem. The report occasionally moves between these statements.

I found no counterexample to the central nonlinear existence assertion of Section 5.1. I found a counterexample to one interpretation of the cone estimate, and several places where the conclusions exceed the argument.

### 0.1 Summary of verdicts

| Question | Verdict | Principal finding |
|---|---|---|
| 1. Hyperbolicity, outflow, RT domain | **CORRECT** | The outer boundary is legitimate. |
| 1. Quasilinear estimate (5.3) | **GAP** | The limiting transport calculation needs a uniform estimate for the final Cauchy energy. |
| 2. Nontrapping criterion | **CORRECT WITH REPAIR** | The geometric argument works. The numerical certificate needs a precise arithmetic qualification. |
| 2. Essential spectral radius | **CORRECT WITH REPAIR** | Both proposed exponents appear correct. The proof needs a microlocal propagation lemma with the appropriate norms. |
| 2. Uniformity in angular number | **CORRECT**, given that lemma | The argument really can control all angular numbers together. |
| 3. Constraints and gauge | **CORRECT WITH REPAIR** | A suitable right inverse can be constructed. The reduction must be specified. |
| 3. Non-spherical solutions | **CORRECT WITH REPAIR** | The Weyl argument can be completed using explicit axial data. |
| 4. Discrete stable-set construction | **CORRECT WITH REPAIR**, conditional on (5.3) | The exit map in the report is discontinuous. A degree argument works. |
| 5. Cone geometry | **GAP** | There is a derivative-count problem and an ambiguity in the torsion norms. |
| 5. Exact mean blueshift | **CORRECT WITH REPAIR** | Exponential convergence suffices. Uniform smallness alone does not. |
| 6. Original mode hypothesis | **WRONG** | The two symmetry modes identified by the first referee are genuine. |
| 6. Repaired one-parameter theorem | **GAP** | The nonlinear gauge adjustment is a separate problem. |
| 7. Numerical consistency | **CORRECT WITH QUALIFICATIONS** | The quadrupole agrees. The polar dipole discrepancy is substantial. |

My probability that **the nonlinear existence theorem in Section 5.1 can be proved by essentially the proposed method is 75%**. My probability for the complete package, including the cone conclusion with the stated regularity and conventions, is lower.

I have treated the Reiterer–Trubowitz existence theorem as given. I examined the permitted script and log. I did not execute the script, since it imports code and reads data outside the directories authorized for this review. I have not independently reproduced the first referee's interval-arithmetic computation.

---

## 1. The hyperbolic problem

### 1.1 The background and the size of the domain

**Verdict: CORRECT.**

The main result of [Reiterer–Trubowitz, arXiv:1203.3766](https://arxiv.org/pdf/1203.3766), on pages 3–4, gives analyticity in the region

\[
u_+<0,\qquad u_+<u_-<-\frac{u_+}{81}.
\]

Their center is removable in Cartesian coordinates. Their construction gives an actual neighborhood across the incoming characteristic cone.

In the coordinates of INTERIOR.md,

\[
\frac{u_-}{|u_+|}=\frac{\xi-1}{\xi+1}.
\]

Consequently the outer endpoint of the RT existence region is

\[
\xi=\frac{41}{40}.
\]

Any fixed \(\xi_1\) strictly between 1 and \(41/40\) is allowed. There is room for several nested balls.

This last observation is useful for the gauge construction. The sizes of those balls should be fixed before the smallness parameters are chosen.

### 1.2 Does the operator degenerate at the cone?

**Verdict: CORRECT.**

The RT frame in their equation (7) gives

\[
g^{-1}(d\tau,d\tau)=-e^{2\zeta},
\qquad
g^{-1}(d\xi,d\xi)=\mu^2(1-\xi^2)e^{2\zeta}.
\]

The conformal rescaling preserves the signs. The rescaled coefficients are bounded on a compact period cylinder.

At \(\xi=1\), the radial second derivative has a vanishing coefficient in the coordinate expression for the wave operator. The mixed time-radial derivative remains. The operator is strictly hyperbolic with respect to \(\tau\).

There is no loss of the ordinary Cauchy energy estimate there.

A stationary or Floquet boundary-value formulation would have a characteristic degeneracy at this location. That is a different analytical problem. Using the evolution map avoids it.

### 1.3 The outer boundary

**Verdict: CORRECT.**

The radial coordinate speeds of the two future null directions are

\[
\frac{d\xi}{d\tau}=\mu(\xi-1),
\qquad
\frac{d\xi}{d\tau}=\mu(\xi+1).
\]

Every future causal direction therefore has strictly positive radial speed at \(\xi_1>1\).

The outer boundary is spacelike and is a future exit boundary. Its energy flux has the favorable sign. The property persists under a sufficiently small \(C^0\) perturbation.

A clean local-existence construction is to extend the Cauchy data and coefficients to a larger domain, solve there for a short time, and restrict. Causal independence gives uniqueness on the original domain. The procedure can be repeated.

The extension need not satisfy the Einstein constraints outside the original ball when it is used only to construct the reduced evolution.

### 1.4 The ordinary quasilinear estimate

**Verdict: CORRECT WITH REPAIR.**

Write \(q=K/(2\pi)\). After rescaling, the reduced system has the schematic form

\[
A^{ab}(\tau,x,h)\partial_a\partial_bh
+B^a(\tau,x,h)\partial_a h
+C(\tau,x)h
=F(\tau,x,h,\partial h).
\]

One should implement the scalar sign change in the periodic identification. Strictly speaking, the coefficients are equivariant under this identification.

On every fixed time interval \([0,T]\), the usual quasilinear estimates give

\[
\sup_{0\leq\tau\leq T}\|h[\tau]\|_{X^k}
\leq C_T\|h[0]\|_{X^k}
\]

for sufficiently small data. Here \(k\geq5\) is more than adequate.

Commuting \(k-1\) spatial derivatives with the equation produces terms of the form

\[
(\partial A)\partial^k h,\qquad
(\partial^i A)\partial^{k+1-i}h.
\]

The first belongs in the energy estimate. The remaining products are controlled using Sobolev multiplication and the equation for the highest time derivatives.

There is no derivative loss in this estimate. There is a loss in comparing two evolutions, or in subtracting the linearized evolution.

The distinction is familiar from [Ifrim–Tataru, *Local well-posedness for quasilinear problems: a primer*, Sections 3–4](https://arxiv.org/pdf/2008.05684).

### 1.5 The decisive improvement (5.3)

**Verdict: GAP.**

The first incomplete line in the nonlinear proof is INTERIOR.md, line 154.

> So the defect measure is transported by the flow of solution 1, and 4.2 gives a limit ≤ ρ̂/8 for large n₀.

The first review deals with an important part of this assertion. It does not establish the whole assertion.

Suppose (5.3) fails. Set

\[
\delta_j=\|h_j[0]\|_{X^k},
\qquad w_j=h_j/\delta_j.
\]

For fixed \(T=2\pi n_0\), the contradiction sequence has

\[
\sup_\tau\|w_j[\tau]\|_{X^k}\leq C_T,
\qquad
\sup_\tau\|w_j[\tau]\|_{X^{k-1}}\longrightarrow0.
\]

The second estimate follows from a lower-regularity energy estimate. The coefficients converge to the background in \(C^1\).

After differentiation, the problematic term is

\[
(A_j-A_1)\partial^2 v_j,
\qquad v_j=\partial^{k-1}w_j.
\]

Smallness of \(A_j-A_1\) does not make this small in \(L^2\). The first reviewer correctly recognizes that one must use a commutator.

The relevant order-one commutator result is available. See [Burq–Dehman–Le Rousseau, Section 3.3, Theorem 3.2](https://arxiv.org/pdf/2306.01023). Their argument treats the convergence of commutators for coefficients converging in \(W^{1,\infty}\).

I think the coefficient problem is manageable.

**What remains missing is the passage from a spacetime defect measure to the norm of the final Cauchy data, with the correct factor independent of \(T\).**

A spacetime defect measure does not automatically have a trace on \(\tau=T\). Weak convergence integrated in time does not imply the claimed bound at that time. The boundary of the ball also needs attention.

Here is a plausible repair.

1. Use an extended strictly hyperbolic system on a slightly larger region.
2. Derive a transport equation for the differentiated energy measure, with its matrix of polarizations.
3. Apply the local energy inequality on intervals of a fixed small length near the final time. The outflow flux has the correct sign.
4. Estimate the final energy by the average of earlier energies on that interval, with a constant independent of the number of periods.
5. Use propagation between these short intervals, with the initial energy measured by the analogous construction near time zero.
6. Allow rays that end on the boundary. Take the supremum over the closed surviving set.

This loses a bounded amount of propagation time. It preserves the exponential rate.

An alternative is to work directly with the half-wave evolution and time-dependent spatial defect measures. That would make the endpoint issue more transparent.

I would require this lemma in the paper. It is the central analytical result of the nonlinear argument. It should include the commuted system, the symmetrizer, the normalization of its microlocal measure, and both endpoint estimates.

The first referee's conclusion that (5.3) is essentially established is too confident.

---

## 2. Nontrapping and the linear spectral argument

### 2.1 The criterion \(j>0\)

**Verdict: CORRECT.**

The conformally related metric is

\[
\widetilde g=-dT^2+dX^2+R(T,X)^2d\sigma^2,
\qquad
R=\frac{\mu X}{\mu+\xi^2Q}.
\]

For an affinely parametrized null geodesic of this metric, spherical symmetry gives conserved angular momentum \(L\). Its equations include

\[
X''=\frac{L^2R_X}{R^3},
\qquad
T'^2=X'^2+\frac{L^2}{R^2}.
\]

Suppose \(L\neq0\) and the geodesic stays in \(0<X\leq -T\) until \(T=0\).

Positivity of \(R_X\) implies that \(X'\) increases. Therefore \(X'<0\) throughout the remaining interval. Its absolute value is bounded by its initial value.

Since \(R\leq C X\),

\[
\frac{dX}{dT}\geq-C'X.
\]

This precludes \(X\to0\) in a finite interval of \(T\).

The radial case is elementary, including continuation through the regular center.

For the exterior, the lower bound

\[
\frac{d}{d\tau}(\xi-1)\geq\mu(\xi-1)
\]

already proves escape in finite time.

The surviving future null rays are precisely the cone generators.

### 2.2 The formula and its numerical verification

**Verdict: CORRECT WITH REPAIR.**

The formula

\[
j=\frac XR R_X
=1-\frac{\xi}{2\mu}
(\omega_2-P\omega_2-\omega_3+P\omega_3)
\]

follows from equations (9b), (13), and (14) in [RT, Sections 2.1–2.2](https://arxiv.org/pdf/1203.3766).

The parity selection in `interior/nontrapping.py` is correct. The Lipschitz estimate is in the variables \(\tau\) and \(\theta=\arccos\xi\). This is a useful choice. It avoids the large derivative of a Chebyshev polynomial with respect to \(\xi\) near the endpoints.

From the printed values alone, I obtain

\[
0.109366-
\frac{0.247\pi/1201+5.441\pi/9600}{2\mu}
\simeq0.102157.
\]

The specified reference error is negligible compared with this margin. The values used in the script agree with the RT parameter bounds in Section 5.

The floating-point allowance is less satisfactory as a formal certificate. It needs bounds for the actual evaluation of the transcendental functions and the matrix products. An enormous empirical safety factor does not specify those bounds.

The first referee reports an independent ball-arithmetic lower bound of \(0.088\). I would accept the geometric result provisionally on that basis. I would require the interval computation to accompany a submission.

For the rest of this report I assume \(j>0\).

### 2.3 How nontrapping gives an asymptotic operator bound

**Verdict: CORRECT WITH REPAIR.**

Nontrapping by itself does not prove exponential decay.

There are rays arbitrarily close to the generators that remain in the ball for arbitrarily many periods. Radial incoming rays with very small nonzero \(u_-\) already demonstrate this.

The missing ingredient is the amplification of the appropriately normalized energy during that residence time.

There is a useful direct compactness argument.

Let \(F\) be the period flow on the normalized characteristic bundle. Let \(D_n\) consist of the directions that survive for \(n\) periods. Include both frequency branches. Let \(A_n(y)\) be the corresponding transport matrix on the order-\(k\) energy fibers.

For a sequence of nearly maximizing surviving segments, consider the empirical measures

\[
\nu_n=\frac1n\sum_{i=0}^{n-1}\delta_{F^i y_n}.
\]

Every weak limit is invariant and supported on rays that survive indefinitely. By Section 2.1 it is supported on the conormal rays over the cone.

For a matrix transport one applies subadditivity to

\[
a_n(y)=\log\|A_n(y)\|.
\]

An elementary decomposition into blocks of length \(m\), averaged over the \(m\) possible starting offsets, gives the required upper bound on the maximal asymptotic growth. One then lets \(m\) tend to infinity.

This argument handles arbitrarily long transient motion away from the cone. It also handles noncommuting transport matrices.

The report should give this proof or an appropriate precise version of the subadditive variational principle. Simply referring to a continuous cocycle misses the fact that the evolution is open and the survivor sets depend on time.

### 2.4 The scalar exponent

**Verdict: CORRECT.**

Put

\[
a=1-\kappa=\frac{2\pi\mu}{K}.
\]

Along a generator, a displacement in the rescaled transverse coordinate grows like \(e^{at}\). The corresponding transverse covector shrinks like \(e^{-at}\).

The physical geometric-optics amplitude of a scalar wave grows like \(1/r\), hence like \(e^t\). This follows from the transport equation for the amplitude and the area of the spherical cross sections.

There are three factors in the Sobolev norm of a packet concentrated near the generator.

| Contribution | Factor |
|---|---:|
| Scalar amplitude | \(e^t\) |
| \(k\) transverse derivatives | \(e^{-kat}\) |
| Square root of transverse width | \(e^{at/2}\) |

Their product is

\[
e^{[1-(k-1/2)a]t}
=e^{[\kappa-(k-3/2)a]t}.
\]

Thus the proposed scalar exponent is correct.

The width factor is important. Omitting it would produce an incorrect threshold.

### 2.5 The tensor exponent and scalar coupling

**Verdict: CORRECT WITH REPAIR.**

Let \(\mathcal K\) be an affine tangent to a generator for the physical metric. Let \(\mathcal L\) be a parallel null vector satisfying

\[
g(\mathcal K,\mathcal L)=-1.
\]

The two relevant sizes are

\[
\mathcal K\asymp e^{(1+\kappa)t}\partial_t,
\qquad
\partial_\zeta\asymp e^{-(1-\kappa)t}\mathcal L.
\]

Bounded periodic factors are understood. One can choose the transverse coordinate vector in a double-null frame. Other regular coordinate choices add bounded triangular changes of frame.

For a physical covariant metric perturbation \(H\), the worst conversion back to the rescaled coordinate components is

\[
e^{2t}H(\partial_\zeta,\partial_\zeta)
\asymp e^{2\kappa t}H(\mathcal L,\mathcal L).
\]

This adds \(2\kappa\) to the scalar rate.

There is a qualification about the scalar equation, discussed further in Section 3.1. With the appropriate reduced scalar equation, the leading transport system is triangular. The potentially growing tensor component has an integrable scalar forcing in its parallel frame. The mixed component can acquire a polynomial factor in \(t\). Neither changes the exponential rate.

The proposed system exponent is therefore

\[
s_k^{\rm sys}=3\kappa-(k-3/2)(1-\kappa).
\]

I do not see an omitted exponential factor.

I would require the full transport matrix in a revised paper. The assertion about nilpotent coupling depends on the exact reduced equations used away from the constraint surface.

### 2.6 The numerical thresholds

The RT constants give

\[
\kappa=0.3861447251724137\ldots,
\qquad
\frac{\kappa}{1-\kappa}=0.629048476093767\ldots.
\]

I obtain the following values.

| \(k\) | Scalar \(s_k\) | System \(s_k\) |
|---:|---:|---:|
| 3 | −0.534638 | +0.237651 |
| 4 | −1.148493 | −0.376204 |
| 5 | −1.762349 | −0.990059 |
| 6 | −2.376204 | −1.603915 |

The two thresholds are

\[
k>2.129048476093767\ldots
\]

and

\[
k>3.387145428281301\ldots.
\]

The arithmetic in both reports is correct.

These are sufficient thresholds from the proposed essential-radius bound. An upper bound on the essential radius does not establish optimality. A claim that these thresholds are necessary requires a matching lower bound, preferably using localized high-frequency packets.

The first reviewer's example involving \(\zeta_+^s\) is a useful formal check. It is insufficient by itself to establish the spectrum of the full coupled system.

### 2.7 The microlocal step

**Verdict: GAP in the written proof, with a convincing route to repair.**

The first incomplete line of the linear argument is INTERIOR.md, line 126.

> Lower-order terms of the equation and commutators of order \(k-1\) tend to zero for these sequences.

This is ambiguous and, read literally, false.

For example, after commuting \(k-1\) derivatives through a variable-coefficient wave operator, the terms

\[
(\partial A)\partial^k w_j
\]

generally survive. First-order terms of the original equation can also survive. These terms determine the subprincipal transport.

The subsequent calculations in the report recognize some of these contributions. A proof must retain all of them.

The required statement is essentially a propagation theorem for a system with scalar real principal symbol, matrix-valued lower-order terms, and a specified positive Cauchy energy. The transport has to include the change of fiber norm and the change of the frequency length.

A relevant primary example is [Klein, *Best exponential decay rate of energy for the vectorial damped wave equation*, Proposition 8](https://arxiv.org/pdf/1707.07893). The paper explicitly propagates a matrix-valued defect measure by a matrix transport equation. Its model is simpler than the present one.

The additional endpoint issue described in Section 1.5 applies here too.

For the smooth linear problem I consider this repair substantially easier than for the nonlinear one. One can use the ordinary Fourier integral representation of the Cauchy evolution, localized in phase space. The canonical transformation is the Hamilton flow on each half-wave branch. Conjugating the energy by the propagator gives the relevant principal symbol.

Caustics in physical space do not invalidate this procedure. The canonical flow in phase space remains smooth.

### 2.8 Fredholm theory and the large-\(\ell\) limit

**Verdict: CORRECT, conditional on the essential-radius estimate.**

Suppose one has established

\[
r_{\rm ess}(S)\leq e^{Ks_k}.
\]

For a bounded operator on a Hilbert space, the essential radius is computed by the spectral radius of its class modulo compact operators. Equivalently,

\[
r_{\rm ess}(S)=
\inf_{n\geq1}\|S^n\|_{\rm ess}^{1/n}.
\]

The weakly null sequence characterization used in the report is valid.

Outside any larger circle, the spectrum consists of finitely many isolated eigenvalues of finite algebraic multiplicity. The complement of the associated Riesz projection has spectral radius strictly below the selected radius. The spectral radius formula gives the power bound.

See [Gouëzel, *Limit theorems in dynamical systems using the spectral method*, Section 2](https://gouezel.pages.math.cnrs.fr/webpage/articles/lausanne_gouezel.pdf).

There is a minor qualification to the Fredholm argument. One uses the component of the Fredholm set containing infinity. On the exterior of the essential-radius disk this presents no problem.

The conclusion about angular numbers is genuine. The full Cauchy space carries the rotation representation. The period map is equivariant. The exceptional spectral subspace is finite dimensional and rotation invariant. It therefore contains only finitely many irreducible angular representations.

In particular, the large-\(\ell\) bound follows in operator norm on the common Sobolev space. One does not have to prove separate estimates for each spherical harmonic equation and then show that their constants remain bounded.

This is the strongest aspect of the proposed method.

Two qualifications are important.

1. The permitted decay rate depends on \(k\). An arbitrarily fast chosen rate requires increasing \(k\).
2. The argument supplies no explicit angular cutoff.

The finite exceptional spectrum also depends initially on the chosen regularity. The paper should prove compatibility of its projections on successive Sobolev spaces. This follows by comparing the resolvents where their Neumann series converge, continuing to a common contour, and using density and finite dimensionality.

### 2.9 Relation to Reiterer's theorem

[Reiterer, arXiv:1510.05310](https://arxiv.org/pdf/1510.05310), explicitly leaves the application to the linearized Einstein equations around Choptuik's spacetime open.

His assumption (iii) is substantial. His Remark 7.4 discusses finite differentiability. Neither supplies the present theorem automatically.

The proposed nontrapping argument is an interesting replacement for his positivity condition. Its success depends on establishing the propagation estimate above.

---

## 3. Constraints, gauge, and physical perturbations

### 3.1 The reduced system must be specified

**Verdict: CORRECT WITH REPAIR.**

Let

\[
F^\alpha=g^{ab}(\Gamma^\alpha_{ab}(g)
                   -\Gamma^\alpha_{ab}(g_1)).
\]

The usual reduced Ricci equation subtracts the symmetrized covariant derivative of \(F\).

There are at least two natural extensions of the scalar equation off the gauge surface. One retains \(\Box_g\phi=0\). Another uses

\[
g^{ab}\nabla^{(1)}_a\nabla^{(1)}_b\phi=0.
\]

These agree when \(F=0\).

Their linearizations on the full unconstrained space differ by a term involving the first derivatives of the metric perturbation.

This matters because Theorem 2 concerns the full reduced period map. Section 4.2, step 6, uses the second choice, or an equivalent adjustment. It is not enough to specify the gauge condition alone.

With the second choice, the scalar equation has no differentiated metric perturbation in its linearization. The contracted Bianchi identity produces a homogeneous propagation system for \(F\), including terms proportional to \(F\) from the scalar equation.

The initial gauge condition and Einstein constraints give zero Cauchy data for that system. Outflow uniqueness gives \(F=0\).

For the standard generalized harmonic constraint mechanism, see [Lindblom et al., equations (14)–(16)](https://arxiv.org/pdf/gr-qc/0512093).

Once this is written down, the constructed constrained evolutions are genuine Einstein–scalar solutions.

### 3.2 A right inverse for the constraints

**Verdict: CORRECT WITH REPAIR.**

The first incomplete line is INTERIOR.md, line 150.

> The linearized constraint map with free boundary is surjective on B and has a bounded right inverse.

Injectivity of an adjoint does not establish closed range. This is a real omission. It is particularly relevant in the presence of Killing initial data.

I suggest the following construction.

Use geometric initial data \((\gamma,K,\phi,\pi)\). Denote the linearized constraints by \(L\). The spaces are

\[
H^k\times H^{k-1}\times H^k\times H^{k-1}
\longrightarrow H^{k-2}\times H^{k-2}.
\]

Consider variations

\[
\delta\gamma=f\gamma,\qquad
\delta K=\mathcal L_\gamma W,\qquad
\delta\phi=\delta\pi=0,
\]

where \(\mathcal L_\gamma W\) is the trace-free symmetrized gradient.

The principal diagonal blocks of the resulting system are a scalar Laplacian and the conformal vector Laplacian. The off-diagonal terms are lower order. Dirichlet conditions on \(f,W\) give a Fredholm elliptic problem with the desired regularity.

Its range is a closed finite-codimension subspace of the target. The range of the full constraint map contains this subspace, hence is closed.

An annihilator of the full range extends by zero to a distribution on a larger ball satisfying the distributional adjoint constraint equations. Interior elliptic regularity for the adjoint system makes it smooth across the original boundary. The adjoint equations are the Killing initial data equations with the matter conditions. Their finite-type uniqueness, or analytic unique continuation for this background, rules out a nonzero solution vanishing on the exterior collar.

This deals with the cokernel. A bounded right inverse follows by taking a complementary subspace to the kernel.

The lapse and shift data can then be chosen freely at the appropriate regularity. Their missing normal derivatives are determined by the initial wave-gauge equations.

This would give the required local constraint chart and quadratic correction by the implicit function theorem.

The free boundary is essential here. The same argument would be wrong for a compact slice without boundary and nontrivial Killing fields.

### 3.3 Constraint-violating growing modes

**Verdict: CORRECT WITH REPAIR.**

The first review is right about invariance of the spectral projection.

If \(Z\) is the closed constrained subspace, the resolvent preserves \(Z\) for large spectral parameter. Analytic continuation to a Riesz contour in the exterior region gives \(PZ\subset Z\).

One must use the constrained spaces at the same Sobolev level as the projection.

Write

\[
\operatorname{ran}P=E\oplus F,\qquad E=PZ.
\]

The component in \(F\) vanishes on \(Z\). The nonlinear constraint chart gives

\[
\|\Pi_F Ph\|_{X^{k-1}}\leq C\|h\|_{X^k}^2.
\]

Thus these directions are quadratically slaved to the constrained data.

There is no need to tune them independently.

### 3.4 The Weyl scalar argument

**Verdict: CORRECT WITH REPAIR.**

The first referee's proposed invariant is a good choice:

\[
\mathcal W=C_{abcd}{}^\star C^{abcd}.
\]

It vanishes in every spherically symmetric spacetime. Its first variation around the background is invariant under infinitesimal diffeomorphisms.

The deficiency is the assertion that admissible axial data give a nonzero first variation. Random samples of the background Weyl tensor establish neither an exact nonvanishing result nor the existence of the required perturbation.

There is an explicit construction.

Write the initial spatial metric locally as

\[
\gamma=ds^2+R(s)^2d\sigma^2.
\]

Let \(S_A\) be an axial vector spherical harmonic of degree \(\ell\geq2\), and define

\[
S_{AB}=D_{(A}S_{B)}.
\]

Choose the perturbation

\[
\begin{aligned}
\delta\gamma&=0,\qquad \delta\phi=\delta\pi=0,\\
\delta K_{ss}&=0,\\
\delta K_{sA}&=a(s)S_A,\\
\delta K_{AB}&=b(s)S_{AB}.
\end{aligned}
\]

The trace and linearized Hamiltonian constraint vanish by parity and spherical symmetry. The remaining momentum constraint is

\[
a'+2\frac{R'}R a
-\frac{\ell(\ell+1)-2}{2R^2}b=0.
\]

Thus an arbitrary smooth compactly supported radial function \(a\), away from the center, determines \(b\).

The magnetic Weyl tensor on the slice is obtained from the curl of the second fundamental form. Its perturbed radial-radial component contains a nonzero multiple of

\[
\frac{a(s)}{R^2}\ell(\ell+1)Y_{\ell m}.
\]

The spherical background has vanishing magnetic Weyl tensor. Its electric Weyl tensor has one radial and two equal tangential eigenvalues. Wherever its radial eigenvalue is nonzero, the contraction

\[
\delta\mathcal W
=\text{constant}\cdot E^{ij}\delta B_{ij}
\]

is nonzero for a suitable \(a\).

This gives an infinite-dimensional family detected by the invariant. Finitely many spectral conditions cannot remove the whole family.

The remaining background requirement is to certify a nonzero electric Weyl tensor on some open annulus of a slice. A single interval evaluation of a suitable curvature component would suffice. One can also use the analytic Einstein–scalar equations to exclude conformal flatness of the nontrivial echoing solution.

The nonlinear correction is \(o(\varepsilon)\) in a topology controlling curvature on the slice. It cannot cancel a nonzero linear variation.

This is a substantially more satisfactory proof than the argument with nearby Killing fields.

### 3.5 Non-spherical interior versus non-round cone

The first reviewer correctly distinguishes these.

A curvature invariant in the interior need not imply a non-round past cone.

There is a promising stronger construction using the same axial data. Take \(\ell\) beyond the exceptional angular range. Choose \(a\) vanishing at the initial cone cross section with nonzero derivative there. Then \(b\) is nonzero there.

At linear order the axial perturbation produces no scalar displacement of the spherical cone. The trace-free angular part of \(\delta K\) contributes to its initial null shear.

This offers a direct route to a cone with nonzero shear, subject to the graph and gauge estimates of Section 5 below. It is worth proving separately.

### 3.6 Meaning of finite codimension

**Verdict: CORRECT WITH QUALIFICATION.**

The report establishes, at best, a shooting statement.

For every small \(f\) in a closed finite-codimension subspace, there exists a small correction in a finite-dimensional space giving a decaying solution.

This is meaningful. It ensures the existence of many solutions.

Without continuity or uniqueness of the correction, the resulting set need not be a topological submanifold. Its codimension in the usual differential-geometric sense has not been established.

The integer \(D\) counts exceptional directions in the fixed gauge and with a fixed limiting representative. It can include residual coordinate directions, scaling, scalar translation, and physical modes that decay too slowly for the chosen rate.

It does not determine the physical codimension of the critical threshold.

---

## 4. The discrete nonlinear argument

### 4.1 Derivative loss

**Verdict: CORRECT WITH REPAIR, conditional on (5.3).**

The choice to project in \(X^{k-1}\) is sound.

For an evolution over a fixed interval, the difference between the nonlinear solution and the linear evolution has a source containing

\[
h\,\partial^2h.
\]

Its \(H^{k-2}\) norm is controlled by

\[
C_T\|h\|_{X^{k-1}}\|h\|_{X^k}.
\]

This yields (5.2). It gives no quadratic estimate in \(X^k\).

The role of (5.3) is precisely to provide the missing control of the top derivative without applying a differentiable stable-manifold theorem to the nonlinear evolution map.

This is a legitimate strategy.

The condition

\[
\rho>e^{Ks_{k-1}}
\]

is important. The spectral splitting must exist on the weaker space. For \(k=5\), the system exponent at that level is approximately \(-0.3762\), which leaves sufficient room for small positive decay rates.

### 4.2 The long-step bootstrap

Choose a sufficiently large integer \(N\). Set

\[
q=\rho^N,\qquad A=S^N|_E.
\]

Equivalent norms on the finite-dimensional space \(E\) can be chosen so that

\[
\|qA^{-1}\|<1.
\]

The stable complement can be estimated by a rate strictly smaller than \(q\). All Jordan factors are absorbed by increasing \(N\).

The weak-norm recurrence then gives a geometrically summable convolution. The top-order recurrence has the form

\[
H_{n+1}\leq\frac q4H_n+C_N L_n,
\]

where \(H_n\) and \(L_n\) are the strong and weak norms.

The constants must be chosen in the order indicated by the first referee. This closes the bootstrap while the normalized exceptional component remains small.

I found no further difficulty here.

### 4.3 The exit argument

**Verdict: WRONG as written. CORRECT WITH REPAIR as a shooting argument.**

The first failing line is INTERIOR.md, line 158.

> The exit point gives a continuous map of the ball to its boundary.

This is false for discrete evolution.

For example, consider the planar map \(x\mapsto2R_{\pi/2}x\) in the unit disk, where \(R_{\pi/2}\) is a quarter turn. The direction of the first escaping iterate jumps at every circle of radius \(2^{-n}\). Radial projection of the escaping point does not restore continuity.

The first reviewer notices the issue but does not give the repair.

Here is one.

Normalize the exceptional component by

\[
x_n=\frac{p_n}{\varepsilon^{3/2}q^n}.
\]

While the bootstrap holds, the recurrence becomes

\[
x_{n+1}=Bx_n+e_n,\qquad B=A/q,
\]

with

\[
\|B^{-1}\|<1,\qquad
|e_n|\leq C_N\varepsilon^{1/2}q^n.
\]

For a fixed terminal integer \(M\), consider the dependence on the initial shooting parameter \(b\).

Each \(e_n\) is continuous on the closed set of parameters for which the preceding iterates remain in the bootstrap region. Extend it continuously to the whole parameter ball, preserving a uniform constant in its bound. This can be done componentwise by the Tietze extension theorem.

Solve the finite-dimensional equation

\[
x_0(b)+\sum_{j=0}^{M-1} B^{-j-1}\widetilde e_j(b)=0.
\]

The second term is uniformly \(O(\varepsilon^{1/2})\). The initial coordinate map is the identity after normalization, up to a uniformly small perturbation. Brouwer degree gives a solution.

For that solution, the recurrence implies, up to any hypothetical first exit,

\[
x_n=-\sum_{j=n}^{M-1} B^{n-1-j}\widetilde e_j.
\]

This gives \(|x_n|<1/2\) for sufficiently small \(\varepsilon\). Thus no exit occurs through time \(M\).

Compactness of the shooting ball and continuity on each fixed time interval then give a parameter valid for all \(n\).

This repair uses continuity in a weaker norm. It does not require differentiability of the strong evolution map.

### 4.4 Uniqueness

**Verdict: GAP in the first reviewer's proposed improvement.**

REVIEW_INTERIOR.md, line 52, suggests that uniqueness follows after increasing regularity.

The proposed estimate for differences is plausible. It requires a separate proof.

The difference equation contains, schematically,

\[
(A(h)-A(\widetilde h))\partial^2\widetilde h.
\]

When estimating a normalized difference in \(X^{k-1}\), the high derivative of the second solution must be controlled uniformly. One must also show that the constraint-chart correction satisfies the required difference estimate in the weaker topology.

An expansion relative to \(q\) follows only after controlling the complementary component of the difference and the constraint-violating component.

I suspect this can be done. I would not count uniqueness, Lipschitz dependence, or manifold regularity as established.

### 4.5 Comparison with the two nonlinear templates

[Donninger–Moscatelli, arXiv:2601.19516](https://arxiv.org/pdf/2601.19516), is an excellent conceptual precedent. Their Theorem 1.1 treats unrestricted angular perturbations at high regularity and incorporates symmetry parameters. They use autonomous semigroup estimates and a finite-dimensional fixed-point argument.

[Glogić–Hilditch–Wallauch, arXiv:2512.16623](https://arxiv.org/pdf/2512.16623), Theorem 1.3, proves the existence and finite-codimension stability of discretely self-similar blowup for a semilinear model, with radial data in dimensions at least two.

Neither paper supplies the quasilinear estimate needed here.

The significance of INTERIOR.md, if completed, would lie largely in obtaining that estimate for a genuinely time-periodic geometric background.

---

## 5. The geometry of the perturbed past cone

### 5.1 Existence of a nearby invariant graph

**Verdict: CORRECT WITH REPAIR.**

The background geometry is favorable.

Near an incoming conormal generator, let the normal variables be the transverse position and the two angular components of the normalized covector. The linearized radial displacement grows like \(e^{at}\). Conservation of angular momentum and the shrinking transverse covector give the same forward growth rate for the angular ratios.

The backward evolution contracts these normal variables. The tangential angular dynamics is neutral on the background.

A nonautonomous graph transform, or an integral equation with a future terminal condition, should produce a unique nearby graph of rays remaining close to the cone indefinitely.

The perturbation is asymptotically periodic and decays exponentially. A weighted graph argument should preserve that decay.

There is a further geometric requirement. A graph in the space of null directions has to project to a hypersurface whose rays are its null generators.

One way to prove this is to start with null wavefronts at very late times, propagate them backward, and pass to the invariant limit. The conormal or contact condition is preserved under Hamiltonian evolution.

This should be stated explicitly.

The identification with the boundary of the causal past also needs a barrier argument. One can use inward causal motion on the interior side and strict escape on the exterior side. Normal hyperbolicity alone is not the causal identification.

### 5.2 The derivative count

**Verdict: GAP.**

This is a shared error in the two reports.

INTERIOR.md, line 172, gives a \(C^{k-3}\) graph. Line 174 then uses two derivatives of that graph and claims \(k-4\) derivatives of the resulting quantities.

Taken literally,

\[
C^{k-3}\xrightarrow{\text{two derivatives}}C^{k-5}.
\]

The first review repeats the same count at line 87.

At \(k=5\), their argument gives continuity after two derivatives of the graph. It does not give one continuous derivative.

There is a natural repair involving the conormal part of the graph.

If the graph consists of a position \(F(t,\vartheta)\) and a normalized conormal \(p(t,\vartheta)\), and both have \(C^{k-3}\) control, the conormal relation gives

\[
\partial_A F=-\frac{p_A}{p_\xi}.
\]

The eikonal relation gives the time derivative. Provided these relations have been established with the required estimates, the position graph gains one derivative.

The second fundamental form then uses one derivative of the conormal, which gives the desired \(k-4\) count.

This is a plausible repair. The report has to prove the conormal relation and the differentiated estimates. Until then the claimed endpoint regularity is unsupported.

A simpler conservative revision is to request one additional Sobolev derivative throughout.

### 5.3 Torsion scaling

**Verdict: WRONG under the ordinary physical tensor norm. Repairable by specifying a rescaled norm.**

This is the most concrete problem I found in the interface with CONE_GENERAL.md.

Its equation (2.1) lists

\[
r\Omega\widehat{\underline\chi},
\quad
\eta,\quad\underline\eta,\quad
r\nabla\log\Omega.
\]

Here \(\eta,\underline\eta\) are angular one-forms. The identity used in both papers is

\[
\eta+\underline\eta=2\nabla\log\Omega.
\]

Under the physical section metric \(\gamma\sim r^2\gamma_{\mathbb S^2}\), an angular covector of coordinate size \(O(\varepsilon e^{-ct})\) has physical norm

\[
O(\varepsilon r^{-1}e^{-ct}).
\]

The scale-invariant quantity is \(r|\eta|_\gamma\), and likewise for \(\underline\eta\).

The first review simply adopts the assertion that all the listed quantities are scale invariant. The notation does not support that assertion.

There is an elementary counterexample to the inference used in line 174. Take an angular variation of the lapse

\[
\log\Omega-\log\Omega_1
=\varepsilon r^cY_{\ell m}(\vartheta),
\qquad 0<c<1.
\]

This has the claimed rescaled coordinate decay. Yet

\[
|\eta+\underline\eta|_\gamma
\asymp\varepsilon r^{c-1}
\]

at angles where the spherical gradient is nonzero. It grows without bound.

Such behavior can already be introduced on the exact spherical spacetime by changing the cuts of its null cone through an angle-dependent reparametrization

\[
u'=u\bigl(1+\varepsilon(-u)^cY_{\ell m}\bigr).
\]

The corresponding lapse transformation contains the angular dependence of \(du/du'\). This also illustrates the importance of fixing the optical gauge.

This example does not disprove existence of some more favorable foliation. It disproves the claim that the unweighted physical estimate follows from the stated smooth dependence on the rescaled fields.

There are two straightforward options.

- Measure angular one-forms using \(r^{-2}\gamma\).
- Insert \(r\eta\) and \(r\underline\eta\) explicitly into (2.1).

The weighted conventions in [An–Wu, arXiv:2609.04723, Proposition 2.4](https://arxiv.org/pdf/2609.04723), are consistent with the usual dimensional scaling of the Ricci coefficients. Their \(L^2(S)\) estimates must be converted carefully into pointwise estimates on shrinking sections.

I believe a scale-invariant interpretation is intended in CONE_GENERAL.md. It should be made unambiguous before claiming that hypothesis 7.1 has been delivered.

### 5.4 Angular coordinates and distortion

There is another small but important issue.

Integrability of the generator drift gives bounded distortion:

\[
\int_t^\infty |\dot\vartheta(s)|\,ds
\leq C\varepsilon e^{-ct}/c.
\]

It gives a limiting angular diffeomorphism. This diffeomorphism need not be the identity in coordinates transported from the initial cut.

Consequently the rescaled section metric can converge to the pullback of the round metric by a nontrivial limiting diffeomorphism.

The decay estimate relative to the particular round metric in (1.2) requires choosing angular labels by their limiting values, or explicitly composing with the limiting diffeomorphism.

The weaker uniform-smallness conclusion is less sensitive to this choice.

### 5.5 The mean blueshift rate

**Verdict: CORRECT WITH REPAIR.**

I agree with the intended conclusion that exponential convergence fixes the exact mean rate.

Here is a direct derivation.

Fix the parameter \(u=-e^{-t}\) on the cone. Let

\[
U=r\underline L.
\]

Choose angular labels transported along the generators. Then \(U(t)=1\). Write

\[
\nabla_UU=\alpha U.
\]

The affine tangent is proportional to \(\omega^{-1}\underline L\), where \(\omega=\Omega^2\). Hence

\[
U\log\omega=1+\alpha.
\]

The important point is that the non-affinity coefficient can be computed from the normalized generator, the metric, and their first derivatives. After the graph estimates, it should satisfy

\[
|\alpha-\alpha_1|
\leq C\varepsilon e^{-ct}.
\]

Integration gives

\[
\log\omega(t,\vartheta)-\log\omega_1(t)
=B(\vartheta)+O(\varepsilon e^{-ct}/c).
\]

Since the background satisfies

\[
\log\omega_1(t)=-\kappa t+\text{bounded periodic function},
\]

every generator has

\[
\lim_{t\to\infty}-\frac{\log\omega(t,\vartheta)}t
=\kappa.
\]

This conclusion is independent of the angular integration constant.

The stronger assertion that \(\nabla\log(\omega/\omega_1)\) decays requires removing \(B(\vartheta)\). There is freedom to normalize the transverse optical function on the initial outgoing hypersurface. One must check its compatibility with the chosen foliation and the outgoing null frame, including derivatives.

That is a modest but genuine extra construction.

### 5.6 A further error in CONE_GENERAL.md 7.1

The weaker alternative in that hypothesis is insufficient to recover the asserted exact blueshift rate by the argument given there.

Suppose

\[
U\log\omega-U\log\omega_1=\delta
\]

for a small constant \(\delta>0\). The difference is uniformly small for all time, with every differentiated bound of the same type. Nevertheless,

\[
\log\omega-\log\omega_1=\delta t+\mathrm{constant}.
\]

The resulting mean rate is \(\kappa-\delta\).

The periodicity of the reference functions does not prevent this secular accumulation.

This is a counterexample to the deduction from uniform coefficient closeness alone. It is not a construction of an Einstein–scalar interior with altered rate.

Exponential convergence removes the problem. So does a separately established bounded primitive of the difference.

The first reviewer's discussion in Section 6.4 should be qualified accordingly. A constant scaling of the background is harmless because it changes the phase of the periodic functions and preserves their mean. An arbitrary uniformly small perturbation need not have that property.

### 5.7 What the cone argument currently delivers

I would accept the following conditional conclusion.

Given the nonlinear decay estimate, a suitable invariant conormal graph theorem, and consistent scale-invariant angular norms, the perturbed cone has exponentially convergent rescaled geometry and the same mean blueshift rate as RT.

I would initially allow \(k-5\) derivatives. I expect \(k-4\) after proving the extra regularity from the conormal relation.

The assertion in both existing reports that the cone lemma is already proved is premature.

---

## 6. Symmetries and the mode hypothesis

### 6.1 The two omitted modes

**Verdict: WRONG for the original (M).**

The first referee's main objection is correct.

The exact families

\[
(g,\phi)=(\lambda^2g_1,\phi_1),
\qquad
(g,\phi)=(g_1,\phi_1+c)
\]

preserve the equations, the constraints, and the relative wave gauge.

Their tangent vectors give multipliers \(+1\) and \(-1\), respectively, for the signed half-period map.

They are physically distinct if the phase and scalar origin are fixed. Both must be allowed or explicitly removed by normalization.

The corresponding full-period multipliers are both \(+1\).

### 6.2 Phase and time translation

There is a useful distinction between three operations.

1. Translation of the physical blowup event.
2. Translation of the periodic similarity-time variable.
3. Constant rescaling of the physical metric.

In an unrestricted local geometric formulation, moving the assigned coordinates of the blowup event is a diffeomorphism freedom.

The periodic phase derivative satisfies

\[
\partial_\tau\widehat g_1
=e^{2q\tau}\mathcal L_{\partial_\tau}g_1
+2q\widehat g_1.
\]

The scalar component is \(\partial_\tau\phi_1\).

Thus a similarity-phase translation is a combination of a diffeomorphism and constant metric scaling. It supplies no additional independent physical neutral direction after these two operations are included.

There is an important gauge qualification. The vector field \(\partial_\tau\) need not generate a residual transformation preserving the fixed relative wave gauge.

One must distinguish an infinitesimal diffeomorphism of the geometric equations from a solution of the gauge-fixed linearized equations.

### 6.3 Translations, rotations, and boosts

Spatial translations of the assigned singular point and changes of the time origin are coordinate freedoms in this local problem.

An infinitesimal spacetime rotation around the spherical center gives zero variation of the background. This is an isotropy direction. It should not be counted as a nonzero eigenvector.

A boost is also a coordinate transformation locally. Its status would be different in a global formulation with prescribed asymptotic frame.

For each of these transformations, the corresponding gauge-fixed representative must satisfy the residual gauge wave equation. The multipliers of naive coordinate generators cannot simply be read off in an arbitrary coordinate system.

The sentence in INTERIOR.md, line 40, asserting that the pure gauge modes include the time shift and translations of \(O\), needs this qualification.

### 6.4 Correct expression for a pure gauge variation

There is a small formula error in the original hypothesis.

If \(V\) generates a diffeomorphism of the physical metric, its action on the chosen rescaled unknown is

\[
\delta\widehat g
=e^{2q\tau}\mathcal L_Vg_1
=\mathcal L_V\widehat g_1-2qV^\tau\widehat g_1.
\]

Its scalar action is \(V\phi_1\).

Writing only \(\mathcal L_V\widehat g_1\) misses the second term. This omission mixes the gauge and scaling directions. It is particularly relevant for the discussion of phase.

### 6.5 Other neutral modes

I find no additional compulsory continuous physical symmetry of the single real massless scalar equations in this local setting.

The reflection \(\phi\mapsto-\phi\) is discrete. It does not generate a tangent eigenvector.

An axial \(\ell=1\) angular-momentum perturbation merits separate mention. In a vacuum black-hole problem this can represent the infinitesimal Kerr family. For the present regular-center scalar background, the axial dipole has no regular nonzero angular-momentum integration constant. [Martín-García–Gundlach, equations (61)–(62)](https://arxiv.org/pdf/gr-qc/9809059), explain this point.

The polar dipole does contain physical perturbations. They cannot all be identified with translations.

There is also no general argument excluding accidental gauge-invariant zero modes, generalized neutral eigenvectors, or nontrivial unit-circle multipliers. A family of nearby echoing solutions with varying dimensionless geometric invariants could generate such a direction. RT's existence construction does not establish its absence in the full non-spherical Cauchy space.

The repaired mode conjecture is therefore a substantive spectral conjecture.

### 6.6 A more precise mode conjecture

Let \(G\) denote the subspace of residual gauge solutions in the constrained Cauchy space. Its definition must use the physical Lie variation and the residual gauge equation.

Let

\[
H=(\widehat g_1,0),\qquad C=(0,1)
\]

denote the scaling and scalar-translation solutions, with their full Cauchy data understood.

A suitable conjecture is the following.

For some \(c_0>0\) satisfying the required essential-radius restriction, the entire generalized spectral subspace with

\[
|z|\geq e^{-Kc_0}
\]

is spanned by its residual gauge directions, \(H,C\), and one simple real physical growing eigenmode \(Y\).

One must include algebraic multiplicities. A statement about ordinary eigenvectors leaves open generalized modes with polynomial growth.

It is also sufficient to formulate and prove the conjecture on a properly constructed physical quotient, with the symmetry directions subsequently restored.

### 6.7 The one-parameter implication

**Verdict: GAP.**

The first review treats the corrected implication as essentially complete. I disagree.

The first failing line is INTERIOR.md, line 165.

> The gauge components of b are changes of coordinates of the same spacetime.

This is a statement about linear tangent vectors. The desired conclusion concerns finite changes of constrained data in a fixed gauge.

A proof needs the following ingredients.

1. A family of changes of initial embedding and spatial coordinates, with tangent vectors spanning the exceptional residual gauge directions.
2. A subsequent solution of the relative wave-coordinate problem.
3. Control of the resulting data in \(X^k\).
4. Sufficient continuity and differentiability of their finite-dimensional spectral projections in the weaker space.
5. A domain construction allowing the change of initial hypersurface.
6. A transversality statement for the actual physical parameter after quotienting the gauge and two symmetry directions.

Composition and re-slicing of Sobolev data lose derivatives. The finite-dimensional projection and the spare weaker topology may suffice. They need to be used explicitly.

I would also require that the reference one-parameter family pass through the background at its reference value. The wording “near the data of solution 1” does not imply that. The estimate \(p=O(\varepsilon)\) needs a centered formulation.

The first referee's constant-shift counterexample decisively refutes (M). It illustrates the defect of convergence to an absolutely fixed scalar representative. Its argument for excluding every possible \(p\) in every allowed coordinate system also assumes a local regular coordinate parametrization. That assumption should be made explicit.

The appropriate target is convergence to

\[
(\lambda^2g_1,\phi_1+c)
\]

in suitably chosen coordinates, with one physical parameter tuned and the two limiting constants determined by the perturbation.

I regard this implication as plausible once the finite-dimensional geometric parametrization has been established.

---

## 7. Comparison with numerical work

### 7.1 Martín-García and Gundlach

[Martín-García–Gundlach, gr-qc/9809059, Tables I and II](https://arxiv.org/pdf/gr-qc/9809059#page=19), report eigenvalue estimates in units of the full echoing period \(\Delta\).

Using \(\Delta=2K=3.4454524\ldots\), their polar quadrupole estimate gives

\[
\Re\sigma\simeq-\frac{0.07}{\Delta}=-0.02032,
\qquad
\Im\sigma\simeq\frac{0.3(2\pi)}{\Delta}=0.5471.
\]

The report's value of \(-0.0174\) is compatible with the accuracy of this numerical evidence.

The comparison for the other sectors is as follows.

| Sector | INTERIOR.md | Approximate MGG value |
|---|---:|---:|
| Polar \(\ell=1\) | −1.04 | −0.087 |
| Polar \(\ell=2\) | −0.0174 | −0.020 |
| Polar \(\ell=3\) | −0.481 | −0.482 |
| Polar \(\ell=4\) | −0.875 | around −0.87 |
| Axial \(\ell=2\) | −0.673 | −0.668 |
| Axial \(\ell=3\) | −0.956 | −0.952 |
| Axial \(\ell=4\) | −1.246 | −1.239 |

The polar dipole discrepancy deserves investigation. The old computation has resolution dependence and a noisy entry, but several of its resolutions cluster near a much slower decay rate than the value reported in INTERIOR.md.

Possible explanations include different residual gauge removal, variable normalization, missed modes, or contamination by numerical error.

The first referee's unqualified numerical verdict overlooks this discrepancy.

It does not challenge the sign of the leading non-spherical rate. It does weaken confidence that all the physical sectors have been compared correctly.

MGG also expressly acknowledge in their numerical discussion that they checked only the lowest few angular numbers. Their extrapolation to all angular numbers is heuristic.

### 7.2 Baumgarte

[Baumgarte, arXiv:1807.10342, Figures 12–14](https://arxiv.org/pdf/1807.10342#page=10), finds slowly damped oscillations for small deformations. For larger deformations the damping weakens and eventually becomes growth.

This is compatible with a sufficiently small neighborhood of nonlinear stability.

The paper gives no quantitative lower bound for the neighborhood in the Sobolev norm used here. Its deformation parameter is family dependent.

### 7.3 Arithmetic of the slow mode

For the proposed rate \(-0.0174\), I find

\[
e^{-0.0174K}=0.97047,
\]

and

\[
\frac{1}{0.0174(2K)}=16.68
\]

full echoes per e-fold of damping.

The report's numerical arithmetic is sound.

### 7.4 The proposed nonlinear amplitude equation

The heuristic in INTERIOR.md, line 196, is considerably less justified.

A polar quadrupole has five angular components. The leading oscillatory Floquet mode also has a complex phase.

Moreover,

\[
2\otimes2
\]

contains angular degree 2. Quadratic self-interaction can therefore return to the quadrupole sector. Angular symmetry alone does not force the first nonlinear correction to be cubic.

A nonresonant normal-form transformation might remove quadratic terms from an envelope equation. This requires an analysis of the Floquet frequencies, the other modes, and the modulation parameters.

The proposed scalar cubic equation is an interesting model. It does not support a quantitative estimate of the admissible perturbation size.

---

## 8. What I would require in a revised proof

I would prioritize the following tasks in this order.

### 8.1 A standalone microlocal estimate

Prove a theorem for quasilinear wave systems converging to a smooth periodic background on an outflow domain.

It should establish the essential-radius estimate and the nonlinear high-derivative estimate from a common transport argument.

The proof should contain an explicit final-time estimate. Its constants must be uniform in the number of periods in the sense required by the contradiction argument.

This is the main outstanding analytical task.

### 8.2 A complete reduced Einstein–scalar formulation

Specify the off-constraint scalar equation. Compute the full subprincipal transport matrix. Establish constraint propagation and the right inverse at the two Sobolev levels.

### 8.3 The finite-dimensional selection argument

Replace the first-exit assertion by the finite-horizon degree construction or another valid discrete-time selection theorem.

State precisely whether the result is existence, a continuous graph, or a Lipschitz manifold.

### 8.4 A separate cone theorem

Prove the invariant conormal graph construction. Give the derivative count. Fix the optical and angular normalizations. Define the tensor norms unambiguously.

Establish the blueshift rate through the non-affinity equation.

### 8.5 The physical content

Complete the axial Weyl construction. If the application needs a genuinely shearing cone, prove that statement separately.

### 8.6 The one-parameter conjecture

Include the scaling and scalar-translation modes. Define the residual gauge subspace correctly. Supply a nonlinear coordinate adjustment lemma.

Only then does the unresolved physical mode count become the principal remaining obstacle to the one-parameter theorem.

---

## 9. Strongest statement I would sign

### 9.1 Presently defensible mathematical statement

Assume the Reiterer–Trubowitz background and the verified positivity of \(j\).

The similarity-coordinate Einstein–scalar evolution is a regular quasilinear hyperbolic problem on a fixed ball extending beyond the past cone, with a strictly outgoing spacelike outer boundary. Its only future-trapped null directions are the conormal directions of the spherical past cone.

The geometric-optics transport on those directions gives the candidate essential growth exponents

\[
s_k^{\rm scalar}
=\kappa-(k-3/2)(1-\kappa),
\]

\[
s_k^{\rm system}
=3\kappa-(k-3/2)(1-\kappa),
\]

for the indicated triangular relative-wave-gauge reduction.

A uniform propagation estimate realizing these bounds would imply finite-dimensional exceptional spectrum for all angular numbers together. Combined with its small-coefficient quasilinear version, the constraint chart and the discrete selection argument would yield finite-parameter nonlinear stability in high Sobolev regularity.

The resulting solutions include genuinely non-spherical perturbations, provided the elementary background curvature nonvanishing condition in Section 3.4 is certified.

Exponential convergence of the rescaled geometry, together with the invariant conormal graph and optical gauge constructions, implies the exact RT mean blueshift rate on every generator.

### 9.2 Statement I expect to survive completion

I expect the following theorem to be true.

*For sufficiently large finite \(k\), there exists a finite-dimensional exceptional subspace of the constrained wave-gauge data near the RT solution. Every sufficiently small perturbation in a complementary subspace admits a small correction in the exceptional directions for which the nonlinear Einstein–scalar evolution remains regular on the similarity cylinder and converges exponentially to the background in \(X^k\). The family contains non-spherical solutions. Their past cones approach the RT cone in scale-invariant norms, with a finite loss of derivatives, and have mean blueshift rate \(0.3861447251724\ldots\) on each generator.*

This is a local statement. I would make no assertion about asymptotically flat extensions, global critical thresholds, the number of physical unstable modes, or weak cosmic censorship.

I would also refrain from calling the selected set a stable manifold until its dependence on the free data has been established.

### 9.3 My probabilities

These are subjective judgments about mathematical correctness after the indicated repairs.

| Assertion | Probability |
|---|---:|
| Nontrapping for RT solution 1 | 98% |
| Scalar essential-radius bound | 94% |
| Coupled reduced-system essential-radius bound | 87% |
| Quasilinear estimate (5.3) | 82% |
| Nonlinear existence theorem of Section 5.1 by this method | **75%** |
| Genuine non-spherical members, given nonlinear existence | 97% |
| Cone conclusion with consistent rescaled norms and sufficient regularity | 85% |
| Complete Theorem 3 application with exactly the stated regularity and cone conventions | 58% |
| Corrected mode conjecture, for some sufficiently small spectral gap | 80% |
| Corrected one-parameter implication, assuming that conjecture and the preceding nonlinear theorem | 75% |
| Original mode conjecture | 0% |

### 9.4 Final judgment

The most promising new idea is the use of the surviving null directions to control the essential spectrum of the period map. It could genuinely resolve the large-angular-number problem without separating the perturbation equations.

The second promising idea is to combine that estimate with a weaker-space spectral splitting and finite-dimensional shooting. This offers a credible way around the usual derivative-loss obstruction.

The major shared blind spot is the assumption that a formal high-frequency transport calculation already gives the required uniform Cauchy evolution estimate. That implication is the heart of the proposed nonlinear theorem.

I would encourage a full proof. I would remove the label **PROVED** from Theorems 2 and 3, and from the cone lemma, until the missing arguments are supplied.
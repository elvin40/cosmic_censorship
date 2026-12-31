# Skim: OpenAI forced Navier–Stokes blow-up, and the later unforced paper

Date of this note: 28 December 2026.

Source marks:

- [Primary, Section x]: I read it in the paper or in the code repository.
- [Secondary, name]: I read it in a source about the paper.
- [Abstract]: I read only a summary of the arXiv abstract page.
- [Inference]: my own conclusion.
- [Background]: general knowledge. I did not open the source for this note.

I skimmed. I did not check the detailed estimates of any paper. I did not build any Lean code.

## 1. Main result of this skim

1. The OpenAI paper does not prove a stability, instability, or codimension statement. It does not linearize about its singular solution in similarity variables to control growing directions. The external force absorbs the final error. It gives little for our step 2. [Primary, Sections 2, 3, and 10; the negative statement also rests on a text search of all 166 pages for "codimension", "generic", "spectr", "semigroup", and "Brouwer", with no hits; "stability" occurs only in citations of classical fluid work]
2. A second paper is much closer to our problem: L. Alpöge and T. Buckmaster, "Finite-time blow-up for the Navier–Stokes equations", 79 pages, version of 20 November 2026. It has no force. Its singular solution is discretely self-similar. It proves a finite-codimension statement for an arbitrary spectrum of the linearization. [Primary, Section 1]
3. That second paper is not verified. The numerical data that its existence proof needs are not public. [Primary, repository README; Section 7 below]
4. Two papers on wave equations are closer still. Our LIT.md does not list them.
   - Glogić, Hilditch, and Wallauch, arXiv:2512.16623: finite-codimension nonlinear stability of discretely self-similar blow-up for a wave equation.
   - Cadiot, Ionescu, and Palasek, arXiv:2610.06678: computer-assisted construction of smooth discretely self-similar solutions of a wave equation, analytic across the past light cone.

### 1.1 Sources

| Source | Location | What I read |
|---|---|---|
| OpenAI, "Finite time blowup for Navier–Stokes", 166 pages | https://cdn.openai.com/pdf/32d9f210-8b73-45e0-91bc-82a30aef8a9a/navier-stokes.pdf | Sections 1 to 3; Sections 10.4 and 10.5; references; text search of the rest |
| OpenAI Lean repository | https://github.com/openai/NavierStokesAndEuler, commit f9e8bc5 | README, formal statement, metadata, file sizes |
| OpenAI announcement | https://openai.com/index/navier-stokes-solution/ | Not opened directly (the fetch tool refused the domain); search excerpts only |
| Alpöge–Buckmaster paper and Lean package | https://github.com/tristanbuckmaster/navier-stokes, commit ad53419 | Sections 1 to 4; Sections 7.1 to 7.4 and 7.8; end of Appendix B; Appendix C; Lean READMEs and selected files |
| Constantin, Ignatova, and Vicol | arXiv:2609.20803v2 | Abstract, start of Section 1, Appendix A.6 |
| Bastounis, Circelli, and Hansen | arXiv:2610.08144v1 | Introduction and Section 3 in part |
| Glogić, Hilditch, and Wallauch | arXiv:2512.16623v1 | Section 1 and parts of Sections 2 and 3 |
| Cadiot, Ionescu, and Palasek | arXiv:2610.06678v3 | Section 1 and parts of Sections 2, 4, and 5 |

Levent Alpöge works at Anthropic, and the authors used Claude models for the second paper. [Secondary, The Next Web; Primary, Section 1.6] This note was written by a Claude model. Treat my preference for that paper with the usual care.

## 2. Question 1: what the OpenAI paper proves

### 2.1 Theorem, verbatim

[Primary, Theorem 1.1; mathematical symbols transcribed]

> Theorem 1.1. For every ν > 0 there exist a force f ∈ C_c^∞(R³ × (0,∞); R³), a compact set K ⊂ R³, and smooth velocity and pressure fields u, p on R³ × [0,1) satisfying
> ∂_t u + (u·∇)u − ν∆u + ∇p = f, ∇·u = 0, u(·,0) = 0, (1.1)
> such that supp u(·,t) ∪ supp p(·,t) ⊂ K for every 0 ≤ t < 1,
> sup_{0≤t<1} ‖u(t)‖_{L²(R³)} < ∞, lim sup_{t↑1} ‖u(t)‖_{L^∞(R³)} = ∞.
> Consequently, there is no smooth solution (u, P) on R³ × [0,∞) with the same force and initial datum whose kinetic energy is uniformly bounded sup_{t≥0} ½∫_{R³}|u(x,t)|² dx < ∞.

Corollary 10.6 gives the same result on the torus. These are alternatives (C) and (D) of the Clay problem statement. [Primary, Sections 1 and 10.5]

### 2.2 Function spaces

1. The solution is C^∞ with compact support for t < 1. The force is C^∞ with compact support in space and time. [Primary, Theorem 1.1]
2. The working estimates are pointwise bounds on every Cartesian space-time derivative of the residual. The bound is O(q^N) for every N. Here q is about (1−t) + |z|^{1/D}, with D = 1/2 − h. [Primary, Theorem 3.1]
3. L² energy estimates appear only at the end. They give bounded energy and uniqueness against a hypothetical global solution. [Primary, Lemmas 10.4 and 10.5]

### 2.3 Role of the force

1. The authors choose the flow first. They then define f as the residual of the equation. "The challenge is to choose a flow that blows up while this residual remains smooth." [Primary, Section 2]
2. All derivatives of the residual vanish to infinite order at the singular point. [Primary, Theorem 3.1(iii)]
3. The force also starts each oscillating pulse with an exponentially small amplitude. [Primary, Section 2.2]
4. The force cannot be removed by a small change of this method. For constructions with the same two structural properties, the force can neither vanish identically near the singular point nor be real-analytic in space there. [Primary, Constantin–Ignatova–Vicol, abstract]

### 2.4 Type of blow-up

1. The leading core is self-similar with two different length scales: radius (1−t)^{1/2} and height (1−t)^{1/2−h}, with 0 < h < 1/100. The velocity grows like (1−t)^{−1/2−h}. This is faster than the scale-invariant rate (Type II). [Primary, Sections 2.1 and 3.1; the name Type II is from arXiv:2609.20803]
2. The full solution is neither exactly self-similar nor discretely self-similar. It contains correction series in powers of q^{2h} and pulses on infinitely many finer scales. [Primary, Sections 3.2 to 3.4; the classification is my inference]
3. The profile is not numerical. The proof does not use interval arithmetic. It builds the profile near the axis by a contraction in a space of analytic functions about an explicit profile with a large parameter. It then joins this piece to an exact heat flow outside. [Primary, Section 3.2 and Appendix B; "not numerical" rests on a text search]

## 3. Question 2: proof architecture

### 3.1 OpenAI paper

1. Write the flow as an axisymmetric core, an annulus, and an exterior that solves the radial heat equation exactly. [Primary, Section 2]
2. Choose profiles so that the leading momentum error is zero in the core and in the exterior. The error is then the divergence of a stress supported in the annulus. [Primary, Section 3.2]
3. Match five radial integrals so that the pieces join without a change of the exterior. [Primary, Lemma 4.4]
4. Add axisymmetric corrections in powers of q^{2nh}. Sum them with cutoffs. [Primary, Section 5]
5. Add two families of divergence-free oscillating pulses. Their averaged quadratic flux T = c₁v₁ + c₂v₂, with c₁, c₂ > 0, cancels the stress. This is the method of convex integration, used here with smooth fields. [Primary, Sections 3.3 and 7; the comparison to convex integration is supported by the citation of Daneri–Székelyhidi in Section 1.1]
6. The shear of the core amplifies each pulse. Viscosity then damps it. So the proof uses an instability of the core as a tool. [Primary, Section 2.2]
7. Repeat a four-step correction cycle. The decay exponent of the residual grows by 1/10 per cycle: σ_{j+1} = σ_j + 1/10. [Primary, Section 3.4]
8. Sum all corrections with shrinking cutoffs. The residual then vanishes to infinite order. [Primary, Proposition 9.9]
9. Cut off in space. Call the residual f. [Primary, Section 10]

Direct answers:

- Passage from approximate to exact solution: there is no such step for the unforced equation. The approximate solution is exact for the equation with force f.
- Linearization: the paper linearizes about the background only to transport the pulses and to correct errors. It does not study the spectrum of a linearized operator in similarity variables.
- Growing directions: the paper does not need to control them. The force cancels every remaining error. It uses no modulation, no Brouwer argument, and no finite-codimension choice of data.
- Coercivity: none is used. Non-self-adjointness does not arise as a difficulty. [These four lines: Primary, Section 3, plus text search]

### 3.2 Alpöge–Buckmaster paper: from the singular solution to nearby smooth data

1. Assume a smooth discretely self-similar solution W(s,y) with period S, up to a linear isometry R. Assume |W| ≤ C/(1+|y|). [Primary, Section 1.1]
2. Work in the homogeneous space Ḣ¹. This norm is subcritical, so the free flow over one period has norm at most e^{−S/4} in similarity variables. [Primary, Lemma 4.4]
3. Define the period map M: solve the linearized equation over one period, rescale, and apply R^{−1}. [Primary, (4.10)]
4. M minus the free period map is compact. So the essential spectral radius of M is at most e^{−S/4} < 1. Only finitely many eigenvalues lie outside a circle of radius Θ with e^{−S/4} < Θ < 1. [Primary, Lemmas 4.4 and 4.5]
5. "We assume nothing about these eigenvalues." [Primary, Section 1.3]
6. Use the Riesz projection P_u for the spectrum outside the circle. This handles non-self-adjointness. No coercive norm is needed. [Primary, Lemma 4.5; the last sentence is my inference]
7. Solve the recursion χ_{n+1} = Mχ_n + f_n forward on the decaying part and backward from n = ∞ on the finite-dimensional part. This is the Lyapunov–Perron method. It fixes the unstable component of the data. [Primary, Proposition 4.3]
8. Close the nonlinear problem with a contraction in the norm sup (1−t)^{1/4−κ}‖v(t)‖_{Ḣ¹}. [Primary, Lemma 4.8]
9. Do not modulate the blow-up time, the blow-up point, or the phase. The correction of the data absorbs these directions. [Primary, Section 1.3]
10. Smooth compactly supported fields are dense. So the finite-dimensional correction space E can consist of such fields. No regularity of the eigenfunctions is needed. [Primary, Section 1.3]

### 3.3 Alpöge–Buckmaster paper: from the approximate to the exact profile

1. Rescale time so that the unknown period becomes a coefficient. [Primary, Section 7.1]
2. The linearized operator can fail to be invertible, because time translation is in its kernel. Add a force with finitely many unknown coefficients and add the same number of linear constraints. [Primary, Section 7.2]
3. Assume an a priori estimate for this extended linear problem with explicit constants. Finite-dimensional conditions checked by interval arithmetic imply this estimate. [Primary, Section 7.3 and Appendix B]
4. Use the Schauder–Tychonoff theorem on the pair (parameter, quadratic term) in the weak topology. It gives a parameter value for which the added force is zero. [Primary, Proposition 7.10]
5. The constants are concrete: c_L > 98.3, residual scale ε < 0.0075, and deviation in Ḣ¹ below 0.017. The approximate field has gradient norm of order 10⁴. [Primary, Appendix B and Section 1.1]

## 4. Question 3: statements about the set of data that blows up

1. OpenAI paper: none. It constructs one force and one solution for each viscosity, with zero initial data. [Primary, Theorem 1.1]
2. Alpöge–Buckmaster paper, verbatim after Theorem 1.1: "There exist ε₀ > 0 and a finite-dimensional space E of smooth, compactly supported, divergence-free fields such that every divergence-free w₀ ∈ C_c^∞(R³;R³) with ‖∇(w₀ − W(0,·))‖_{L²} ≤ ε₀ becomes, after the addition of an element of E, the datum of a smooth solution of finite energy on [0,1) × R³ which satisfies (1.6) ... In this sense the blow-up is stable in finite codimension." [Primary, Section 1.1]
3. That statement bounds the codimension from above. It does not say that the blow-up is unstable. It does not say that data off the set avoid blow-up. It does not state that the set is a manifold. It does not compute the number of growing directions. [Inference from Primary, Proposition 2.1]
4. The dimension of E is not the codimension. E also contains directions with eigenvalue modulus between Θ and 1, which decay, and the directions generated by symmetries. [Inference from Primary, Section 4]
5. Glogić–Hilditch–Wallauch give the exact count. Their solution number n ≥ 2 is stable with codimension n−1 for radial data in dimension d ≥ 2, after they remove the symmetry directions. On the threshold question they write: "we have no rigorous statement to that effect." [Primary, arXiv:2512.16623, Theorem 1.3 and Section 1]

## 5. Question 4: transfer to our problem

All statements in this section are my inference unless marked.

### 5.1 Our step 2: from a linear growing direction to a codimension statement

What transfers:

1. The period map plus Riesz projection plus Lyapunov–Perron recursion (Section 3.2 above). It is made for a time-periodic singular solution and a non-self-adjoint linearization. It needs no spectral information except a gap below modulus 1.
2. A short addition gives the direction that we need. If a perturbation decays at the chosen rate, then the backward sum forces its unstable component to equal −Σ M_u^{−(m+1)} P_u f_m. So the unstable component is a function of the stable component. Locally, the data that converge to the given singular solution then lie on a Lipschitz graph over the stable space. Its codimension is the number of growing directions that symmetries do not generate. One such direction gives codimension at least one. The paper proves the existence half and does not state the uniqueness half.
3. To get the correct count, place the circle just inside modulus 1 and modulate the symmetries, or subtract them from the count.

What does not transfer, or needs new work:

1. Compactness. For Navier–Stokes, the heat flow makes the difference of period maps compact. A wave equation has no such smoothing. A zeroth-order potential is still compact relative to the wave flow. First-order terms are not. Glogić–Hilditch–Wallauch meet this exact obstruction for a discretely self-similar solution: the perturbation "exhibits no compactness relative to the free wave operator". They name a zeroth-order term in the time derivative of the perturbation as the main obstruction. They note that in some other problems a conjugation restores compactness. They replace compactness by explicit resolvent bounds for a radial ordinary differential equation and the Gearhart–Prüss–Greiner theorem. [Primary, arXiv:2512.16623, Section 1] Our linearization has first-order and nonlocal terms, so expect the same obstruction.
2. Coefficients periodic in T. In the Glogić–Hilditch–Wallauch model, the linearized operator in similarity variables does not depend on time, although the solution is discretely self-similar. [Primary, formula for L′_n in Section 1] The Choptuik solution has no such reduction that I know. We need the period map or a Floquet problem.
3. Loss of a derivative. The contraction uses a bounded bilinear term. The Einstein–scalar-field system in radial gauge is quasilinear: the characteristics depend on the solution. A direct contraction then loses one derivative. A bootstrap in a high norm with a Brouwer argument, or a contraction in a weaker norm, is the usual repair.
4. Regularity on the past light cone. The essential growth bound of a wave flow in similarity variables depends on the number of derivatives in the norm. Glogić–Hilditch–Wallauch use k = 2n + ⌈d/2⌉ + 1 derivatives. [Primary, Theorem 1.3] If the singular solution has only limited regularity on the cone, the available norm may not push the essential spectrum below modulus 1. Check this before all other parts of step 2.
5. Data off the set. No method here shows that such data form a black hole or disperse. The Lyapunov–Perron method is local. It says only that the solution leaves the neighborhood of the singular solution. The outcome after that is a separate large-data problem.
6. Data that lead to the singularity without decay at a rate. The graph statement covers only solutions that converge at the chosen rate, or that stay close for all T. A naked singularity that is not asymptotic to a known self-similar solution is not covered.

Practical suggestion: split step 2 into two claims. Claim 2a: near a given singular solution, the data that stay close lie on a graph of codimension at least one. Claim 2b: data off the graph form a black hole or disperse. The methods here address only 2a. Instability in the weak sense (every neighborhood contains data that leave) needs only one growing direction and a nonlinear solution that follows it backward in T. That is easier than 2a.

### 5.2 Our interior construction problem

What transfers:

1. Cadiot–Ionescu–Palasek is the closest method. It treats a radial wave equation in a past light cone, with a solution periodic in −log(time left). It expands in Fourier modes in time and Chebyshev polynomials in the squared radius. A Newton–Kantorovich argument with an approximate inverse gives an exact solution. [Primary, arXiv:2610.06678, Section 1]
2. It treats the cone as a singular point of each mode equation. The singular branch there is (1−ρ)^{s_c−1/2−inω}, and smoothness excludes it. The authors state: "there are no small divisors". [Primary, Section 1] The code is public, in Julia: https://github.com/matthieucadiot/NLW_Supercritial.jl. [Primary, reference list; I did not run it]
3. The Alpöge–Buckmaster device of finitely many extra force terms and matching constraints is useful if our linearized interior problem is close to singular. It needs a bound for the extended inverse only.
4. Reiterer–Trubowitz (already in LIT.md) is the only one of these works that treats the Einstein–scalar-field system itself.

What does not transfer directly:

1. Cadiot–Ionescu–Palasek search for a free smooth solution and find the period with it. Our problem prescribes data on the cone. The prescribed data select the branch at the cone. If those data have only Hölder regularity there, the solution contains the singular branch. A purely analytic function space then excludes the solution. The basis must contain the singular powers explicitly.
2. For the exactly self-similar case, the problem is a system of ordinary differential equations. Validated integration from the center and from the cone, with a match in the middle, is simpler than any method here.
3. The certificate conditions of Alpöge–Buckmaster (weighted multipliers for a dissipative operator) use the Laplacian term. They do not apply to a wave operator.

### 5.3 What does not transfer from the OpenAI paper

1. The force is a free function. In our problem the Einstein equations fix the stress-energy tensor. A residual is not a scalar field and has no permitted interpretation.
2. The pulses are not axisymmetric. Spherical symmetry removes the angular variable that carries them. The method also needs an averaged quadratic flux of a chosen sign. In spherical symmetry the energy flux of a scalar field is nonnegative, so rapid radial oscillation can give only one sign.
3. The construction uses viscosity to damp each pulse.
4. One general idea remains: replace "find an exact solution" by "make the residual vanish to infinite order at the singular point". Then a separate stability estimate removes the residual. For our equation that last step again needs control of the growing directions. The finite-dimensional freedom in the data supplies that control.

### 5.4 Related techniques that they cite

The OpenAI paper cites none of the names in your list. Its closest related citations are Albritton–Brué–Colombo, Tao, Córdoba–Martínez-Zoroa, and Daneri–Székelyhidi. [Primary, reference list] The Alpöge–Buckmaster paper cites most of them. The descriptions below are from its Section 1.2 unless marked. I did not open the cited works, except the two wave papers.

| Work | What it provides for us |
|---|---|
| Merle–Raphaël–Rodnianski–Szeftel, Ann. of Math. 196 (2022) | Smooth implosion with finitely many unstable directions controlled by the data. It treats a quasilinear hyperbolic system, so it is the best model for the loss-of-derivative problem in step 2 [last sentence: Background and Inference]. |
| Buckmaster–Cao-Labora–Gómez-Serrano, Forum Math. Pi 13 (2025) | Smooth self-similar profiles with a computer-assisted part, and finite-codimension stability. A model for a smooth passage through a characteristic singular point [last sentence: Inference]. |
| Cao-Labora–Gómez-Serrano–Shi–Staffilani, Camb. J. Math. 13 (2025) | The same stability result without symmetry. |
| Chen–Hou | A computer-assisted estimate for the linearization about an approximate profile: a coercive part plus a part of finite rank. It proves stability, so it suits a problem without growing directions [last sentence: Inference]. |
| Elgindi; Elgindi–Ghoul–Masmoudi | Self-similar blow-up with limited (Hölder) regularity, and stability up to one condition on the data. |
| Donninger; Donninger–Schörkhuber | Lyapunov–Perron for self-similar blow-up of wave equations. The growing direction comes from time translation, and a shift of the blow-up time removes it. |
| Glogić–Hilditch–Wallauch, arXiv:2512.16623 | Discretely self-similar blow-up of a wave equation, exact unstable spectrum, and exact codimension. Best match for claim 2a. |
| Collot–Raphaël–Szeftel, Mem. AMS 260 (2019) | A Lipschitz manifold of finite codimension of data that blow up near a given profile. Best model for the wording of our step 2 theorem [last sentence: Inference]. |
| Bricmont–Kupiainen (1994) | A fixed-point argument that selects one data parameter for each unstable direction. |
| Buckmaster–Coiculescu–Li | A discretely self-similar solution whose linearization has a growing Floquet mode, and a nonlinear solution that follows this mode. Best model for our step 1 with periodic coefficients and for the weak form of instability [last sentence: Inference]. |
| Cadiot–Ionescu–Palasek, arXiv:2610.06678 | Computer-assisted discretely self-similar solutions, analytic across the light cone. Best match for the interior problem. |
| Reiterer–Trubowitz, Comm. Math. Phys. 368 (2019) | Computer-assisted existence of the Choptuik solution. |

## 6. Question 5: Lean

### 6.1 OpenAI development

1. The top-level statement for R³ is [Primary, `ComparatorChallenges/NavierStokes.lean`]:

```lean
theorem navier_stokes_breakdown_R3 (nu : ℝ) (hnu : nu > 0) :
    ∃ (u₀ : ℝ³ → ℝ³) (f : ℝ³ → ℝ → ℝ³),
    InitialVelocityConditionDecay u₀ ∧ ForceConditionDecay f ∧
    ¬ (∃ v p, NavierStokesExistenceAndSmoothnessRn nu u₀ f v p)
```

2. The definitions come from the Formal Conjectures project of Google DeepMind. They predate the proof. [Primary, repository]
3. The formal statement is weaker than Theorem 1.1. It says that no global smooth solution of bounded energy exists. It does not mention the blow-up time, the growth rate, zero initial data, or compact support. [Inference from the two statements]
4. There is no computer-assisted numerical part. No certified numerics enter Lean. [Primary, Section 3; metadata]
5. The project metadata reports zero `sorry` and three axioms: `propext`, `Classical.choice`, and `Quot.sound`. [Primary, `formalization.yaml`] My text search found no `sorry`, no `native_decide`, and no `axiom` declaration.
6. Outside the kernel, the reader trusts the match between the formal statement and the Clay statement, and the tools that compare and replay the proof. [Inference]
7. Size at commit f9e8bc5: 816 files and about 429,000 lines for Navier–Stokes; 1,839 files and about 212,000 lines for Euler. [Primary, my count] Secondary sources give other totals (230,000 and 750,000 lines).
8. The formal proof took 17 additional hours after the natural-language proof. [Secondary, search excerpt of the OpenAI announcement]
9. The project contains its own files on Volterra equations, ordinary differential equations with parameters, the radial heat equation, pressure and Riesz kernels on R³, periodic Sobolev bounds, and uniqueness by energy estimates. [Primary, file names only]
10. License: Apache-2.0. [Primary]

### 6.2 Alpöge–Buckmaster development

1. The formal Theorem 1.1 is an implication: `PeriodicSimilarityProfileExists → BreakdownOnSpace`. The existence of the profile is not proved in Lean. [Primary, `Challenge.lean`]
2. Lean also proves that data that satisfy `CellSystemCondition` (fifteen conditions on finitely many functions and numbers) give blow-up. [Primary, `lean/README.md`]
3. "The formalization contains no data." The interval arithmetic uses Arb through FLINT at 128 bits. It is outside Lean and is not public. So the unforced theorem is not verified from start to end. [Primary, README]
4. The package was changed on 20 November 2026 and "was not rebuilt when this repository was assembled". [Primary, README]
5. The formal statement omits the blow-up rate and the convergence to the profile. Lean therefore does not state the finite-codimension result as a public theorem. [Primary, `lean/README.md`; the second sentence is my inference]
6. Size: 2,271 Lean files and about 616,000 lines. [Primary, my count]
7. The repository has no license file. Issue 5 asks for one and is open. We may read the code but should not copy it without permission. [Primary for the facts; Inference for the advice]

### 6.3 What we can reuse

1. `Breakdown/Spectral/RealDichotomy.lean`, theorem `exists_dichotomy`. Input: a real Hilbert space, an operator T₀ with ‖T₀‖ ≤ b, a compact operator C, and numbers b ≤ α < β. Output: a finite-rank projection that commutes with T₀ + C, decay of powers on one part, and growth bounds on the other. This is the spectral statement of our step 2, and it does not mention the heat equation. The `Spectral` folder has about 1,450 lines. [Primary]
2. `Breakdown/Transfer/StatementsAbstract.lean`. It states the discrete Lyapunov–Perron inverse and the nonlinear contraction for abstract Banach spaces. [Primary] The nonlinear term there is a bounded bilinear map, so it covers semilinear equations and not a quasilinear system. [Inference]
3. If compactness fails for our operator, `exists_dichotomy` does not apply. The abstract recursion still applies if we prove the splitting by another method. [Inference]
4. `Breakdown/Held/ConvexCompactFixedPoint.lean` proves a fixed-point theorem for a convex compact set in finite dimension. [Primary, statement name and proof start]
5. Good practice to copy: a short statement file that imports only Mathlib, a separate proof, and a Comparator configuration with a fixed list of permitted axioms. [Primary for the practice]
6. For our work in spherical symmetry, avoid Sobolev spaces on R³. State results for functions of (T, x) on a fixed interval, with `ContDiffOn` and explicit norms. State the period map as a bounded operator on one Banach space. [Inference]
7. For certified numerics, neither project puts interval arithmetic inside Lean. We would need our own approach: rational certificates checked by the kernel, or a stated external hypothesis. The formal-conditional form ("data that satisfy these inequalities imply the theorem") is a good intermediate target. [Inference]

## 7. Question 6: reception

### 7.1 OpenAI forced result

1. 22 September 2026, NPR: Javier Gómez-Serrano says the Lean code compiled and "the community seems to have the consensus that it is correct." He also says "The paper is not written for humans." James Maynard says it is "very difficult to really extract any human understanding" from the proof. [Secondary, KPBS copy of the NPR article]
2. 11 to 13 September 2026: two public GitHub audits (CrystalArchitect; francescoantoniodeluca) report that the build passes the Lean kernel and that the statement matches alternative (C). Their authors' expertise is not known to me. [Secondary, README files]
3. 17 September 2026, revised 29 September: Constantin, Ignatova, and Vicol prove that solutions with the same structure and a real-analytic force are regular. They state that they do not claim to have verified the OpenAI construction. [Primary, arXiv:2609.20803]
4. 6 October 2026: Bastounis, Circelli, and Hansen argue that the Lean proof does not follow the written proof. Examples are Lemma 8.6 and the pressure bound (10.19). They write: "We do not make claims about the correctness of OpenAI's NL proof". They also write: "The Lean code merely tells us that the theorem is correct". So the criticism concerns the written argument, not the formal theorem. [Primary, arXiv:2610.08144, Sections 1 and 3]
5. November 2026: arXiv:2611.41379 gives a simplified and self-contained proof of the forced result. It replaces the infinite correction series with a fixed-point problem. I did not find an independent check of it. [Primary, abstract]
6. OpenAI said it does not claim the Clay prize money for this result. There is a public dispute with Buckmaster about priority. [Secondary, Wikipedia] It has no effect on the mathematics.
7. I did not find a peer-reviewed publication.

### 7.2 Alpöge–Buckmaster unforced result

1. Status: not confirmed. The certificate and the interval-arithmetic code were not public in the repository on 28 December 2026. [Primary, repository; Secondary, Wikipedia]
2. 21 November 2026, The Next Web: Terence Tao calls the paper "technically human-readable" and says that a properly written proof needs more work. [Secondary]
3. Open repository issues ask for the certificate (28 and 30 November; 1 December) and report gaps between the paper and the Lean conditions (17 December). A closed issue of 20 November reported a missing condition in Proposition B.1. It said that the final theorem is not affected. [Primary, issue titles and first lines]
4. The part that matters for us (Section 4 of the paper, from a profile to finite codimension) does not depend on the certificate. It is about six pages and uses standard operator theory. I read it and found no error, but I did not check it line by line.

### 7.3 Stated limitations and open problems

1. The OpenAI paper has no section on limitations or open problems. [Primary, table of contents and text search] The unforced alternatives (A) and (B) are outside its scope.
2. The Alpöge–Buckmaster paper states that two steps of the derivation from its certificate conditions are proved only in the Lean code. [Primary, Section 1.1]

## 8. Recommended next actions

1. Add arXiv:2512.16623 and arXiv:2610.06678 to LIT.md.
2. Read arXiv:2512.16623, Sections 2 to 4, before we write step 2. Look for the function space, the treatment of first-order terms, and the removal of symmetry directions.
3. Read Section 4 of the Alpöge–Buckmaster paper in full and write the uniqueness half (Section 5.1, item 2 above) for an abstract period map.
4. Compute the essential growth bound of our linearized flow as a function of regularity at the past light cone. This decides whether step 2 can work for a given singular solution.
5. For the interior problem, first determine whether the Cicortas–Kehle cone data select the singular branch at the cone. That decides whether the Cadiot–Ionescu–Palasek function space can be used.

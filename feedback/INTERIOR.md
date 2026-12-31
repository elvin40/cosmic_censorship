# Non-spherical interiors near echoing solution 1 (2026-12-30)

> **Referee note (2026-12-30, REVIEW_INTERIOR.md; one session, proof outline read, not a certification).** Theorems 1 and 2: CORRECT (Theorem 1 given Reiterer–Trubowitz; independent ball-arithmetic run gives j ≥ 0.088). Theorem 3 (nonlinear, finite codimension): no failing line found; label it "proof outlined", not PROVED; still to write: a commutator step, a right inverse for the constraints without derivative loss, the discrete-time exit argument. **Hypothesis (M) is FALSE and Theorem 4 is WRONG as stated:** the exact symmetries g → λ²g and φ → φ + c give non-gauge modes with multipliers +1 and −1 (counterexample: add a constant to φ). Repair: include the two modes in (M) and state convergence to (λ²g₁, φ₁ + c). The codimension counts gauge and symmetry directions and is not the physical codimension. Exact changes: REVIEW_INTERIOR.md Section 9.

One author, no second reader. Script and log: `interior/nontrapping.py`, `interior/nontrapping.log`. No other file was changed.
Model: Einstein–massless scalar field, Ric = 2dφdφ, four dimensions.

**Labels.** PROVED: the argument is written here, and it uses only cited theorems and standard facts. CONDITIONAL: an implication from a stated hypothesis. FORMAL: a derivation with unproved steps. NUMERICAL: no error bounds. All results use Reiterer–Trubowitz (RT, arXiv:1203.3766) for solution 1. "PROVED" does not mean refereed. Several proofs below are short and leave routine estimates to the reader; Section 8 lists the points to check.

**Sources read for this file (TeX):** Reiterer 1510.05310 (all statements, main proofs), Donninger–Moscatelli 2601.19516 (introduction, outline), Glogić–Hilditch–Wallauch 2512.16623 (theorems, outline), RT (Sections on variables, metric, and constants).

## 0. Results

- 0.1 **Theorem 1 [PROVED, computer-assisted].** Solution 1 has no trapped null geodesics in its past cone. The only null geodesics that stay in the closed past cone C up to the singular point O are the generators of C. This follows from one inequality, which I verified with a margin (≥ 0.102, needed > 0).
- 0.2 **Theorem 2 [PROVED].** Linear theory, all angular numbers together. In H^k with k large enough, only finitely many modes fail to decay at a given rate. So non-decaying modes exist for finitely many l only. Scalar test field: k ≥ 3. Linearized Einstein–scalar equations in wave gauge: k ≥ 4. No hypothesis on modes is used.
- 0.3 **Theorem 3 [PROVED, but long and unchecked].** Nonlinear stability of solution 1 without symmetry, on a set of **finite codimension**. The codimension D is finite but not known. So there are non-spherical solutions whose past cone satisfies the interior hypothesis of CONE_GENERAL.md 7.1, with κ = 0.386144725….
- 0.4 **Theorem 4 [CONDITIONAL].** If hypothesis (M) holds (the only non-decaying modes are one spherical mode and gauge modes), one tuned parameter is sufficient. This is the target statement.
- 0.5 **The decisive missing step is (M).** It is a statement about finitely many l. The evidence for it is numerical. The bound on l from Theorem 2 is not explicit.
- 0.6 The least-damped non-round mode is polar l = 2, with rate −0.0174 (NUMERICAL). It decays by a factor e in 17 periods. The permitted disturbances are therefore small.
- 0.7 Trapping by exterior noise around these cones needs, in addition, input (E) of CONE_GENERAL.md 4.1. That input is not proved.

**Plain meaning.** A singular interior does not have to be exactly round. Slightly non-round interiors exist that have the same light-cone behavior as solution 1. What is not proved is how many parameters must be tuned to get them. Numerics say one.

---

## 1. The exact statement

### 1.1 Coordinates
RT use (τ,x) ∈ ℝ × B, ξ = |x|, with null coordinates u_± = −(1±ξ)e^{−μτ}, μ = μ_RT = 0.168307…. The center is ξ = 0, C = {ξ = 1}, and O is τ → ∞. The metric is regular and analytic for ξ < 41/40. The map Θ: τ → τ+2π is the half-period map: Θ*g = e^{−2K}g, φ∘Θ = −φ. In terms of t = −log r: dt = (K/2π)dτ on average, K = 1.7227…, and 2πμ/K = 1−κ (RIGOR.md 3).
- 1.1.1 τ-slices are space-like. For 1 < ξ₁ < 41/40, the boundary {ξ = ξ₁} is space-like, and everything leaves through it. So **no boundary condition is needed, and the unknown position of the perturbed cone causes no difficulty.** Fix such ξ₁ and B = {|x| ≤ ξ₁}.
- 1.1.2 Put g = e^{−2Kτ/2π}·ĝ. Then ĝ₁ (solution 1) is smooth and 2π-periodic on ℝ × B. It is the rescaled metric. Write ĝ = ĝ₁+h, φ = φ₁+ϕ, and h for the pair (h,ϕ).

### 1.2 Function spaces and gauge
- 1.2.1 X^k = H^k(B) × H^{k−1}(B) for (h, ∂_τh), components in the coordinates (τ,x). Smoothness across C is part of the space. It is essential: rough disturbances at C grow (Section 4.3).
- 1.2.2 Gauge: wave gauge relative to solution 1, g^{ab}(Γ^c_{ab} − Γ₁^c_{ab}) = 0. The reduced equations are quasilinear wave equations with principal part g^{cd}∂_c∂_d on each component, and with coefficients that are periodic in τ.
- 1.2.3 Floquet setting: S = linearized reduced evolution over 2π, composed with Θ* (so ϕ gets a sign). Multiplier z = e^{Kσ}, σ = rate per unit of t. Let Z ⊂ X^k be the closed subspace of data that satisfy the linearized constraints and gauge condition. S maps Z to Z.

### 1.3 Hypothesis on modes
**(M)** There is c₀ > 0 such that each generalized eigenvector of S in Z with |z| ≥ e^{−Kc₀} is a combination of (i) one spherical growing mode Y, and (ii) pure gauge modes L_Vĝ₁ (with the matching change of φ).
- Pure gauge modes include the time shift and the translations of O. Other growing solutions of the gauge wave equation for V can occur. Their number is finite by Theorem 2.

### 1.4 Target statement (Theorem 4)
*Let k ≥ 5, and let (M) hold. Let 0 < c < c₀. There is ε₀ > 0 with this property. Let 𝒟_p be a smooth one-parameter family of initial data near the data of solution 1 on a τ-slice, transversal to the decaying directions (nonzero component along Y). For each disturbance f of the data with ‖f‖ ≤ ε ≤ ε₀ in X^k, without any symmetry, that satisfies the constraints, there is p = O(ε) such that the solution with data 𝒟_p + f has a singular point O′, and in suitable coordinates*
 (1.1) ‖(h,∂_τh)(τ)‖_{X^k} ≤ Cε e^{−ct}.
*Its past cone N satisfies, for each rescaled quantity X in (2.1), (2.2) of CONE_GENERAL.md and n₀ = k−4,*
 (1.2) Σ_{i+j≤n₀} |(r∇)^i(rL̲)^j(X−X₁)| ≤ Cε e^{−ct}, |log ω + κt| ≤ C, κ = 0.386144725….
*So N is in the class 𝒩(κ, Cε, n₀).*
("Data 𝒟_p + f" means the nearby solution of the constraints; see 5.2.)
- 1.4.1 This is what "converges back to solution 1 on the cone" must mean. CONE_GENERAL.md needs only the bound without decay. The decay is what the proof gives.
- 1.4.2 The statement is local. It does not exclude other singular points outside this cone.

---

## 2. Templates

| template | what it proves | what fits | what does not fit |
|---|---|---|---|
| **Reiterer 1510.05310** | Finite-codimension stability of time-periodic *linear* symmetric hyperbolic systems with outflow boundary, in spaces of C^∞ functions, by compact resolvents. Written for this problem | Periodic coefficients, no symmetry, outflow. A remark sketches the version with finitely many derivatives | Needs a positivity condition on the principal part, not verified for solution 1. "This paper leaves open whether its results can be applied to the linearized Einstein equations about Choptuik's critical spacetime." Linear only |
| **Donninger–Moscatelli 2601.19516** | Wave maps, no symmetry, d ≥ 3: nonlinear stability up to symmetries, H^k with k large | Structure of the argument: high derivatives give decay up to finite rank, then mode stability, then symmetry parameters | Stationary profile, explicit profile, semilinear |
| **Glogić–Hilditch–Wallauch 2512.16623** | Echoing blow-up, S¹-valued field, radial data for d ≥ 2: codimension n−1 for the n-th solution | Echoing | Semilinear and explicitly solvable. The linearized operator reduces to an autonomous problem with a hypergeometric equation. No true Floquet problem |

**Best fit:** Reiterer's setting for the linear part, with the logic of Donninger–Moscatelli. I replace Reiterer's positivity condition by the behavior of null geodesics (Theorem 1). The nonlinear part must also treat quasilinear terms, which none of the three does.

### Ingredients

| no. | ingredient | status |
|---|---|---|
| (a) | background: existence, regularity, large enough region | **Done** (RT). The region contains C and a neighborhood. Theorem 1 adds the absence of trapping |
| (b) | modes | Finitely many non-decaying modes: **PROVED** (Theorem 2). Exactly one physical one, (M): **NUMERICAL** for low l; polar l = 2 claimed under assumptions (Zenodo 24845615, AI, unrefereed); spherical count claimed by several unrefereed works (RIGOR.md 2.2) |
| (c) | linear decay from modes | **PROVED** here (Theorem 2). No resolvent bound at high frequency is needed: the period map is used, and its spectrum outside a small disk is discrete |
| (d) | nonlinear argument and gauge | **Written here** (Section 5); long, needs a second reader |
| (e) | geometry of the cone from decay | **PROVED** (Section 6) |

---

## 3. Theorem 1: no trapped null geodesics

### 3.1 Criterion [PROVED]
Let X = (u₋−u₊)/2 = ξe^{−μτ}, T = (u₋+u₊)/2 = −e^{−μτ}. The metric is conformal to
 g̃ = −dT²+dX²+R²dσ², R = μX/(μ+ξ²Q), Q from RT.
**Lemma.** If ∂_XR > 0 for 0 < ξ < 1, a null geodesic that starts in {ξ ≤ 1} and stays there up to T = 0 is a generator of C.
*Proof.* Use an affine parameter of g̃, prime = derivative, L = angular momentum.
1. *L = 0, inside C.* An incoming ray has u₋ = const < 0 and reaches the center before T = 0. An outgoing ray has u₊ = const < 0 and reaches u₋ = 0. It leaves.
2. *Start on C, not along the generator.* The curve leaves J⁻(O) at once. Otherwise a broken causal curve from the starting point to O could be deformed to a time-like one.
3. *L ≠ 0, inside C.* The equations are X″ = L²∂_XR/R³ > 0 and T′² = X′²+L²/R². Since X ≤ |T|, X → 0 as T → 0. If X′ ≥ 0 at one time, X does not decrease after it, a contradiction. So X′ < 0 always, and |X′| ≤ q, its initial absolute value. Next, R ≤ C₀X. So T′ ≥ L/(C₀X), and dX/dT ≥ −qC₀X/L. Then X(T) ≥ X(T₀)exp(−qC₀|T₀|/L) > 0 up to T = 0, a contradiction. ∎

- 3.1.1 In RT variables, with (Pf)(τ,ξ) = f(τ,−ξ),
 (3.1) (X/R)∂_XR = j := 1 − ξ(ω₂−Pω₂−ω₃+Pω₃)/(2μ).
 *Derivation.* D^σ log R = μ/ξ − ω₂^σ + ω₃^σ, and ∂_X = (e^{μτ}/2μ)(D⁺+D⁻).
- 3.1.2 *Region outside C.* For z = u₋/|u₊| > 0, both u_± do not decrease along causal curves. So log z does not decrease, and dt ≤ C·d log z. Each causal curve in 1 < ξ ≤ ξ₁ leaves in finite time. PROVED.

### 3.2 Verification [PROVED, floating point with bounded error]
`nontrapping.py`: ω₂, ω₃ from the data file of RT, 1201 × 2401 grid.

| quantity | value |
|---|---|
| grid minimum of j | 0.10937, at ξ = 0.493 |
| loss between grid points (Lipschitz sums) | 0.0072 |
| distance of the data file from the exact solution (RT: 2^(−25) in the weighted sum norm) | 4·10⁻⁷ |
| rounding | 4·10⁻¹⁰ (estimate of the usual type, not interval arithmetic) |
| **lower bound for j** | **0.102** |

- 3.2.1 Control: the same data give max 2m/r = 0.5328 inside C and 0.33480 on C. Our independent background of `route_near/` gives 0.5325 and 0.33479.
- 3.2.2 For solutions 2 and 3, j becomes negative (−0.14, −0.23, NUMERICAL). The criterion is only sufficient, so this decides nothing. ROUTE_NEAR.md 4.5 found no trapped rays there.
- 3.2.3 This replaces the grid search ROUTE_NEAR.md 4.5.2 for solution 1 by a proof.

---

## 4. Theorem 2: linear theory

### 4.1 Statement [PROVED]
*(i) Scalar test field on solution 1. On X^k, k ≥ 3, the essential spectral radius of S is at most exp(K·s_k), s_k = κ − (k−3/2)(1−κ) < 0.*
*(ii) Linearized reduced Einstein–scalar system. The same with s_k = 3κ − (k−3/2)(1−κ), which is negative for k ≥ 4.*
*So for each ρ > e^{Ks_k}, S has finitely many multipliers with |z| ≥ ρ, each of finite multiplicity. If P is the spectral projection on them, ‖S^n(1−P)‖ ≤ Cρ^n.*

| k | 3 | 4 | 5 |
|---|---|---|---|
| s_k, scalar | −0.535 | −1.148 | −1.762 |
| s_k, system | +0.238 | −0.376 | −0.990 |

- 4.1.1 **All l at once.** X^k contains all angular numbers. Multipliers of different l are multipliers of the same S. So for each ρ only finitely many l have a multiplier with |z| ≥ ρ. This answers the question "uniform in l" of ROUTE_NEAR.md 5.4.3 and 7.2 up to an explicit bound. For the test field and the axial sector it leaves finitely many l to check, but the number is not explicit.
- 4.1.2 For k ≥ 3 (scalar) and l ≥ 1: decay of all solutions ⇔ no multiplier with |z| ≥ 1. The l = 0 test field has the neutral solutions ψ = const and ψ = φ₁.

### 4.2 Proof
1. *Reduction to weakly convergent sequences.* In a Hilbert space, the essential norm of S^n is the supremum of limsup‖S^nu_j‖ over u_j → 0 weakly, ‖u_j‖ ≤ 1.
2. *Transport of high frequencies.* Extend data from B to ℝ³ with a fixed bounded extension operator, and extend the metric smoothly. Lower-order terms of the equation and commutators of order k−1 tend to zero for these sequences. So the measure that describes the energy of the order-k derivatives (microlocal defect measure, matrix-valued for the system) is transported along null geodesics by the linear transport equation of the principal and subprincipal parts. The past of the region ξ ≤ ξ₁ is contained in the region. So the energy in B after n steps comes only from null geodesics that stay in B during n steps. Hence ‖S^n‖_ess ≤ C·sup A_k(n) over these geodesics, with C independent of n, where A_k is the amplification factor. It is a cocycle over the flow on the compact space of periodic directions.
3. *Which geodesics stay.* By Theorem 1 and 3.1.2, the invariant set of geodesics that stay for all n consists of the generators of C (frequency covector normal to C). The growth rate of a continuous cocycle over geodesics that stay for n steps tends to its largest mean over this set.
4. *Rate on C, scalar.* Let ζ be the transversal coordinate u₋/|u₊|.
 - Distances from C grow as e^{(1−κ)t}, since 2πμ/K = 1−κ.
 - r∂_{u₋}ψ is conserved at leading order. So ∂_ζψ ~ e^{κt}, and ∂_ζ^kψ ~ e^{(κ−(k−1)(1−κ))t}.
 - The width in L² gives the factor e^{(1−κ)t/2}. Sum: s_k.
5. *Rate on C, tensor components.* Let 𝒦 = affine tangent of the generator, 𝓛 = the parallel null transversal with g(𝒦,𝓛) = −1. The affine length to O is ~ e^{−(1+κ)t}. So 𝒦 ~ e^{(1+κ)t}∂_t, and ∂_ζ ~ e^{−(1−κ)t}𝓛. In the parallel frame each component of h is transported like a scalar. The largest factor from the change of frame is for the component e^{2t}h(∂_ζ,∂_ζ) = e^{2κt}h(𝓛,𝓛). This adds 2κ.
6. *Coupling.* The only first-order coupling is dφ₁⊗dϕ in the equation of h. In wave gauge the equation of ϕ contains h without derivatives. So the coupling matrix is nilpotent. Its size in the parallel frame is bounded for h(𝓛,𝓛) (∫e^{−2κt}dt) and linear in t for h(𝒦,𝓛). No exponential rate is added.
7. Spectral theory of operators with essential radius below ρ gives the last statement. ∎

### 4.3 Remarks
- 4.3.1 The scalar rate agrees with the formal rule ROUTE_NEAR.md 3.4 (there k−1 counts derivatives of (xp)_x). It needs k > 3/2+e, e = κ/(1−κ) = 0.629. The lower bound on k is real, not technical: rough disturbances at C grow.
- 4.3.2 Reiterer's question (Section 2) gets the answer yes in this form: finite codimension for the linearized equations in wave gauge, in H^k. I do not verify his condition (iii); I use a different argument.
- 4.3.3 For solutions 2 and 3 the same theorem holds if existence and Theorem 1 are given. The minimal k is larger.

---

## 5. Theorem 3: nonlinear stability with finite codimension

### 5.1 Statement [PROVED, unchecked]
*Let k ≥ 5 and 0 < ρ < 1, ρ > e^{Ks_{k−1}}, with no multiplier of modulus ρ. Let E = the (finite-dimensional) space of generalized modes in Z with |z| > ρ, D = dim E. There is ε₀ > 0 such that for each f ∈ Z with zero component in E and ‖f‖_{X^k} = ε ≤ ε₀, there are b ∈ E, ‖b‖ ≤ ε^{3/2}, and initial data h₀ = f + b + O(ε²) that satisfy the full constraints and the gauge, whose solution exists for all τ and satisfies*
 (5.1) ‖h(τ)‖_{X^k} ≤ Cερ^{τ/2π}.

### 5.2 Proof
1. *Constraints.* The linearized constraint map with free boundary is surjective on B and has a bounded right inverse. (The adjoint is overdetermined elliptic. An element of the cokernel has zero Cauchy data on ∂B, so it is zero by unique continuation.) So data near f+b that satisfy the constraints exist, with a quadratic correction. Also each h that satisfies the nonlinear constraints and gauge has distance ≤ C‖h‖²_{X^k} from Z in X^{k−1}.
2. *One long step.* Let Φ be the nonlinear evolution over n₀ half periods, ρ̂ = ρ^{n₀}. For small h:
 - (5.2) Φ(h) = S^{n₀}h + N(h), ‖N(h)‖_{X^{k−1}} ≤ C‖h‖_{X^{k−1}}‖h‖_{X^k}. The loss of one derivative comes from h∂²h.
 - (5.3) ‖Φ(h)‖_{X^k} ≤ (ρ̂/4)‖h‖_{X^k} + C‖h‖_{X^{k−1}}, if n₀ is large and ‖h‖_{X^k} ≤ ε(n₀).
 *Proof of (5.3).* Suppose that it fails for a sequence h_j → 0. Normalize: h_j/‖h_j‖_{X^k} is bounded in X^k and tends to 0 in X^{k−1}. It solves linear wave equations whose metrics ĝ₁+h_j tend to ĝ₁ in C¹. Commutator terms of top order have small coefficients, and the others tend to 0 by interpolation. So the defect measure is transported by the flow of solution 1, and 4.2 gives a limit ≤ ρ̂/8 for large n₀. Contradiction.
 This estimate is the reason that the quasilinear terms do no harm: at top order nothing is lost, and at order k−1 the loss is covered.
3. *Splitting in X^{k−1}.* Let P = spectral projection for |z| > ρ. P maps Z to Z. So the part of Ph outside E is a functional that vanishes on Z. By step 1 it is ≤ C‖h‖² at every step. It is not a free direction. Constraint-violating growing modes are therefore harmless.
4. *Bootstrap.* Assume ‖h_n‖_{X^{k−1}} ≤ Aερ̂^n and ‖h_n‖_{X^k} ≤ A′ερ̂^n. The part (1−P)h_n contracts faster than ρ̂, with a source ≤ Cε²ρ̂^{2n}. The component p_n in E obeys p_{n+1} = S^{n₀}p_n + O(ε²ρ̂^{2n}), and S^{n₀} on E expands relative to ρ̂. (5.3) gives the bound in X^k from the bound in X^{k−1}. The bounds improve if ε is small, as long as |p_n| ≤ ε^{3/2}ρ̂^n.
5. *Choice of b.* If for each b in the ball of radius ε^{3/2} the last condition fails at some step, the exit point gives a continuous map of the ball to its boundary that is homotopic to the identity on the boundary. Brouwer's theorem excludes this. (Continuity in b holds in X^{k−1}.) So one b works for all n. ∎

- 5.2.1 The proof gives existence of b, not uniqueness. So it does not give a C¹ manifold.
- 5.2.2 **Non-spherical members [PROVED, short].** The axial l = 2 data in Z that are not gauge have infinite dimension. So some f with E-component zero is not gauge and is purely axial, l = 2. If the solutions with data εf were spherically symmetric about some center, their Killing fields would be within O(ε) of the rotations of solution 1. A change of coordinates of size O(ε) would make them spherical in the standard form. The gauge-invariant axial l = 2 part would be O(ε²). It is ε times a nonzero quantity plus O(ε^{3/2})-terms in E. Choose f with an axial invariant that is not in the axial invariants of E. This is possible, since E has finite dimension. Contradiction for small ε. ∎
- 5.2.3 O is singular: the rescaled curvature tends to that of solution 1. So curvature grows as e^{2t}. Before O the solution is regular in the region.

### 5.3 Theorem 4 [CONDITIONAL on (M)]
With (M), E = span(Y) + gauge modes, for ρ = e^{−Kc}, c < c₀. The gauge components of b are changes of coordinates of the same spacetime: replace the initial coordinates by their image under a finite-parameter family of diffeomorphisms with derivatives V_j. This uses the solution on a slightly larger ball, so choose a larger ξ₁ < 41/40 first. The remaining component is the parameter p. The map (p, gauge parameters) → E-component is a local diffeomorphism, by transversality. Step 5 applies with these parameters, on a ball of radius Cε. ∎

---

## 6. The cone

**Lemma [PROVED].** Let h satisfy (5.1), and let c = −log ρ/K. Then:
- 6.1 *The cone exists.* On the space of null directions near the generators of C, the backward flow of solution 1 contracts the two normal variables (ζ and the ratio of angular to transversal frequency) with mean rate 1−κ. It is neutral along (τ,ϑ). By invariant-manifold theory, the perturbed flow has a unique invariant graph nearby. It is as smooth as the flow (C^{k−3}), and its distance from C is ≤ Cεe^{−ct}, with derivatives. The graph consists of the generators of a null hypersurface N = {ξ = 1+O(εe^{−ct})}. Points outside N leave the region, since the distance from N grows. Points inside are in the past of the central curve. So N is the past cone of O′.
- 6.2 *Bounded distortion.* The angle along a generator obeys |dϑ/dt| ≤ Cεe^{−ct}. So generators converge in angle, and distances between them change by a factor in [e^{−Cε/c}, e^{Cε/c}]. The distortion rate m of CONE_GENERAL.md 5.4 is 0.
- 6.3 *Shear, torsion, and the other quantities.* rΩχ̲̂, rΩtrχ̲+2, η, η̲, rΩ^{−1}χ̂, rΩ^{−1}trχ, r∇φ, rL̲φ, and rΩ^{−2}Lφ are smooth functions of (ĝ, ∂ĝ, φ, ∂φ) and of two derivatives of the graph. So they differ from their values on solution 1 by Cεe^{−ct}, with n₀ = k−4 derivatives. In particular **incoming shear and torsion decay as e^{−ct}**; the class 𝒩 would permit that they stay of size ε.
- 6.4 *Blueshift.* The affine length along N is an integral of a ratio of rescaled quantities. So log ω = log ω₁ + O(ε∫e^{−ct}dt), that is, |log ω − log ω₁| ≤ Cε/c. Since log ω₁+κt is periodic, **the mean blueshift rate is exactly κ = 0.386144725…, the same for all generators.** It does not change with the disturbance. The free factor of the affine parameter on each generator is chosen so that log(ω/ω₁) → 0; then ∇log Ω also decays. ∎

So (1.1) implies (1.2). Theorem 3 gives (1.2) with a finite number of tuned parameters, and Theorem 4 with one.

**Corollary [CONDITIONAL on (E) of CONE_GENERAL.md 4.1, for cones with periodic rescaled quantities].** For the non-spherical interiors of Theorem 3, almost every shear noise of Hölder exponent β < 0.629 outside N produces closed trapped surfaces that accumulate at O′. The noise must start at N. *Proof.* CONE_GENERAL.md, Theorem 2, with n₀(β) derivatives: choose k = n₀+4. ∎

---

## 7. The slowest mode and the size of disturbances

| sector (ROUTE_NEAR.md 4.1, NUMERICAL) | rate per t | literature (gr-qc/9809059) |
|---|---|---|
| **polar l = 2** | **−0.0174**, second −0.747 | −0.02 ± 0.55i |
| polar l = 3 | −0.481 | −0.48 |
| polar l = 1, physical | −1.04 | −0.09, noisy |
| polar l = 4 | −0.875 | −0.84 to −0.87 |
| axial l = 2, 3, 4 | −0.673, −0.956, −1.246 | −0.67, −0.95, −1.24 |

- 7.1 So c₀ ≤ 0.0174 in (M). The multiplier over a half period has modulus 0.970. The mode decays by e in t = 57, that is, 17 periods. It oscillates once in about 3.4 periods.
- 7.2 *Cone.* The accumulated change of log ω and of log(distance between generators) is up to Cε/c₀ ≈ 57Cε. So "small on the cone" needs ε well below 1/57 in units of these quantities.
- 7.3 *Nonlinear condition.* The bootstrap needs C_S²C_Nε ≲ c₀K = 0.030, where C_S bounds the linear evolution and C_N the quadratic terms. I did not compute C_S and C_N. So ε₀ is **not explicit**. If C_S and C_N are of order one or larger, it is at most of order 10⁻² (ESTIMATE).
- 7.4 *Heuristic.* Quadratic terms change the l = 2 amplitude A at third order: A′ = −0.0174A + c₃A³. So the natural scale is A ~ (0.0174/|c₃|)^{1/2} ≈ 0.13|c₃|^{−1/2}. FORMAL, c₃ unknown. This is consistent with the growth that Baumgarte (1807.10342) sees only for large deformations. A theorem for all deformations of moderate size is not expected.
- 7.5 With more tuned parameters (Theorem 3 with smaller ρ) the slow mode is removed, and the decay is faster. Then the bound of 7.2 is better.

---

## 8. First failing lines and points to check

| step | first line that is not closed |
|---|---|
| **(M), all non-round l** | "Finitely many l" in 4.1.1: no explicit l₀. The compactness proof gives none |
| (M), polar l = 2 | Zenodo 24845615 is conditional and unrefereed. The gap to modulus 1 is 0.03, and its class of functions must be matched with H^k (smooth modes are analytic at C or not: not shown) |
| (M), polar l = 1, 3, …; axial l ≥ 2 | no proof exists; numerics for l ≤ 4 here |
| (M), l = 0 | unrefereed claims; translation from their variables to wave gauge |
| Theorem 4, manifold | uniqueness of p (5.2.1). Loss of one derivative prevents a direct contraction |
| explicit ε₀ | C_S and C_N in 7.3 |
| corollary on noise | (E): An–Wu, bootstrap assumption of their Section 4.1 (5 derivatives, self-similar cones) |
| complete statement on asymptotically flat data | extension of the data from the slice to infinity by a constraint-gluing argument: FORMAL, not written. Complete null infinity: open |

**What a second reader should check first.**
1. 4.2 step 5: the exponent 3κ. An error there changes only the minimal k, if the rate stays finite.
2. (5.3), the argument by contradiction with coefficients in H^k. This is the main place where the quasilinear structure enters.
3. 5.2 step 3: constraint-violating modes.
4. 5.2 step 1: the right inverse on the closed ball, with the stated regularity.
5. The statement that the invariant set in 4.2 step 3 is only the set of generators. Theorem 1 covers it for solution 1.

**What a proof of (M) needs.**
1. An explicit l₀. The positivity j ≥ 0.102 suggests a direct energy estimate with the vector field ∂_X for large l. This is the natural first problem. For the test field it is one scalar equation.
2. For l ≤ l₀: a verified bound that S has no multiplier with |z| ≥ e^{−Kc₀} apart from gauge. The background is known to 80 digits (RT). For the axial sector the gap is large (0.67). For polar l = 2 it is 0.0174.
3. Removal of gauge modes for l = 0, 1.

---

## 9. Distance to a full theorem

| statement | label | my probability that it survives a second reader |
|---|---|---|
| Theorem 1 (no trapping, solution 1) | PROVED, computer-assisted | 95 % |
| Theorem 2 (i), scalar test field | PROVED | 92 % |
| Theorem 2 (ii), linearized Einstein–scalar | PROVED | 85 % |
| Lemma of Section 6 (cone from decay) | PROVED | 88 % |
| Theorem 3 (finite codimension, nonlinear) | PROVED, unchecked | 70 % |
| non-spherical members, 5.2.2 | PROVED, short | 80 % given Theorem 3 |
| Theorem 4 (one parameter) | CONDITIONAL on (M) | 70 % for the implication |
| (M) is true | NUMERICAL | 95 % |

- 9.1 **To a refereed version of Theorem 3:** a full write-up of Section 5 with local existence in the outflow domain. No new idea is known to be needed.
- 9.2 **To Theorem 4 without hypothesis:** (M). This is a large computer-assisted project. The axial sector is within reach. Polar l = 2 is the hardest fixed l.
- 9.3 ROUTE_NEAR.md 5 gave "Conjecture A" 8 % and listed the nonlinear framework as out of reach. I now think that the framework (its part (a)) is accessible, because the region is compact, the boundary is outflow, and rescaling smooths high frequencies. The main open part is its part (b). Black hole formation on one side of the threshold (parts (d), (e)) is not touched here.
- 9.4 **Novelty.** PRIOR_WORK_5.md topic 3 found no nonlinear theorem without symmetry. Two more web searches today found none. They are weak evidence. Reiterer 1510.05310 must be credited for the finite-codimension idea, and RT for the background. Do not claim novelty before a wider search.
- 9.5 This does not prove any form of weak cosmic censorship. The interiors here are exceptional (codimension at least one). The result removes the assumption "exactly spherical interior" from the noise theorem, given (E).

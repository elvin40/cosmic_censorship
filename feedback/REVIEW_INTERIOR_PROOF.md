# Referee report on INTERIOR_PROOF.md (2026-12-30)

One referee, one session. The reviewed files were not changed. New script and log: `review_interior_proof/transport.py`, `transport.log` (floating point, 3 seconds). The parallel review was not read.
I am the same kind of author as the writer of the text. Agreement between us is weaker evidence than agreement with a human specialist.

Method: I derived each key estimate from the equations and then compared. "Checked by hand" means this. Sources opened in TeX: arXiv 1203.3766, gr-qc/0110111 (Section 2), 2306.01023 (Section 3).

## 0. Verdicts

| no. | item | verdict |
|---|---|---|
| 1 | exponent s_k = 3κ − (k−3/2)(1−κ) | **CORRECT** (hand derivation, and an independent 11×11 integration) |
| 2 | bound for ‖Sⁿ‖_ess with C independent of n | **CORRECT WITH REPAIR** (one wrong time window, routine) |
| 3 | quasilinear estimate at k = 5 | **CORRECT** |
| 4 | right inverse of the constraints | **CORRECT** |
| 5 | degree argument and Lipschitz graph | **CORRECT**; a stronger statement follows (5.4 below) |
| 6 | scripts | **CORRECT**; they prove what is claimed, given the RT data and the RT error bounds |
| 7 | hidden hypotheses; infinite-dimensional family | **CORRECT WITH REPAIR**: the text proves existence of non-spherical members only. The infinite-dimensional statement is true; proof in 7.2 |
| 8 | Theorem 5 | **CORRECT WITH REPAIR** (local meaning of "causal past", regularity of v) |
| – | Theorem 4 as an implication from (M′) | **CORRECT WITH REPAIR** (one missing line, 9.1) |
| – | cited theorems | adequate, but the well-posedness theorem does not literally apply; repair in 2.5 |

- 0.1 I found no line that fails and cannot be repaired in a few sentences.
- 0.2 The weakest point is not a wrong step. It is that the existence and stability estimate (2.5) of the text is taken from a theorem with different hypotheses. All of Theorem 3 rests on (2.5).

## 1. The exponent

1.1 *Scalar part by exact waves.* On C, u₋ = (ξ−1)e^{−μτ} is constant along generators, and r ~ e^{−Λτ}. A radial wave |u₋|^σ/r equals |ξ−1|^σ e^{(Λ−σμ)τ}, up to bounded factors. It is in H^k exactly for σ > k−1/2. The limiting rate is Λ(1−(k−1/2)(1−κ)) = Λ(κ−(k−3/2)(1−κ)). This is the scalar s_k.

1.2 *Conformal weight.* Let P = ∂_cG₁^{cd}∂_d+L′^c∂_c with G₁ = ĝ₁^{-1}, w = |ĝ₁|^{1/2}. Since |g₁|^{1/2}g₁^{-1} = e^{−2Λτ}wG₁, the first-order term is L′ = −G₁∇log f, f = e^{2Λτ}/w. So ℓ = −½∂_ζp·∂ log f, and dY/dτ = −(ℓ/∂_{ζ_τ}p)Y gives Y = (f(τ)/f(τ₀))^{1/2} ~ e^{Λ(τ−τ₀)}. The factor is right. It agrees with 1/r in 1.1.

1.3 *Tensor part.* The vector ∂_{u₋} is parallel along the generator, because the radial 2-metric is conformally flat in (u₋,u₊). Along ξ = 1, ∂_ξ = e^{−μτ}∂_{u₋}+(multiple of ∂_τ). So h(∂_ξ,∂_ξ) = e^{2Λτ}H(∂_ξ,∂_ξ) contains e^{2Λτ−2μτ}H(∂_{u₋},∂_{u₋}). The extra factor is e^{2κΛτ}. The other components give e^{κΛτ}, 1, e^{−κΛτ}, e^{−2κΛτ}. So (𝓛,𝓛) is the worst one.

1.4 *Coupling.* In the gauge of the text, (2.2) linearizes to □₁ϕ = H^{ab}∇¹_a∇¹_bφ₁. There is no first derivative of H. So the coupling is triangular. In the parallel frame, the source of the (𝓛,𝓛) component is ∂_{u₋}φ₁ ds ~ e^{μτ}e^{−(2Λ−μ)τ}dτ = e^{−2κΛτ}dτ. It is integrable. There is no resonance and no polynomial factor in the worst component.

1.5 *Independent computation.* `transport.py` integrates the full transport of the 10 components of h in the coordinates (τ,x), together with ϕ, along ξ = 1. It uses Christoffel symbols of solution 1 from finite differences. It does not use a parallel frame. Exponents in units of Λτ:

| found | 1.7723 | 1.3861 (twice) | 1.0000 (5 times) | 0.6139 (twice) | 0.2277 |
|---|---|---|---|---|---|
| table of the text | 1+2κ | 1+κ | 1 | 1−κ | 1−2κ |

The norm of the full matrix, coupling included, grows at 1.77229. So s₄, s₅, s₆ = −0.37620, −0.99006, −1.60391. Label: NUMERICAL.

1.6 **Verdict: CORRECT.** Only the upper bound is claimed and used.

## 2. The operator bound

### 2.1 My construction
Take u_j bounded in X^k with u_j → 0 in X^{k−1}. The space-time measure m of the top-order derivatives lives on the characteristic set and satisfies a linear transport equation. Integrate it against a symbol that is the backward transport of the final energy density. This bounds the time-averaged final energy by the initial energy times the supremum of A_k² over segments that survive. The local energy is Lipschitz in τ. So the average can be taken over an interval of length η, and η → 0 after j → ∞. The final constant contains the energy constant of the interval [0,1] only. This is the argument of the text.

### 2.2 The points that I was asked to test
1. *Sign and form of (3.5).* With P⁰ = ∂G∂ (symbol −p), [P⁰,A] has symbol iH_pa, and the right side is i(ℓ*a+aℓ). I obtain (3.5) with the same sign. The commutator with G_j−G₁ is bounded by its W^{1,∞} norm.
2. *General k.* The sum in (3.4) contributes −a′∂_lp·∂_{ζ_l}|ζ|^{2(k−1)} = a′H_p(|ζ|^{2(k−1)}). It combines to H_pa. I agree.
3. *Is a a legitimate symbol?* Yes. The flow is that of the extended smooth metric on ℝ×ℝ³. No cutoff is made when a ray leaves the ball. The cutoff χ is applied at the final time only. So a is a smooth function on the cone, homogeneous, and of compact support in x for bounded times. There is no problem at ∂B, because no boundary exists for the extended system.
4. *Rays that leave.* The surface ξ = ξ₂ is space-like and is crossed outward. A ray with χ ≠ 0 at time τ was in {ξ ≤ ξ₂} at all earlier times. So the values of the extended metric outside do not enter the bound of a.
5. *Extension off the cone.* m lives on {p = 0}, and H_p is tangent to {p = 0}. So the extension does not matter.
6. *Time derivatives.* The measure sees all derivatives in (τ,x). They are bounded, because the equation expresses ∂_τ^iU, 2 ≤ i ≤ k, by the data. On the characteristic set |ζ_τ| ≤ C|ζ_x|. The full energy on [0,1] is ≤ C(1)‖u_j‖². No loss.
7. *Subexponential loss.* None is needed. The statement has δ > 0, and Nussbaum's formula sees only exponential rates.
8. *Step 7 of Proposition 3.1.* Valid. The space of null codirections over {ξ ≤ ξ₂}, τ mod 2π, is compact, the flow is continuous, and the limit orbit is complete and stays in the closed set. The two-sided time interval in the statement is essential: segments near one end need not be near C. The text handles both ends with the factor C(T₂). Step 8 is correct.

### 2.3 Repair 1: time window
Line of (3.6), used in step 4: Ā_k(2πn+1) is a supremum over final times in [T,T+1], T = 2πn. The function θ₁ lives on (T−η−η²,T+η²). A ray can leave between T−η and T. It is then not counted. *Repair:* define Ā_k(T) with τ′ ∈ [T−2,T]. Proposition 3.1 covers this without change.

### 2.4 Repair 2: small analytic points
- ⟨P⁰_jAv_j,v_j⟩ is a pairing of H^{−2} with H¹. Define it by mollifying v_j, or by the commutator identity. Standard (it is done in 2306.01023).
- For k = 1 the level k−1 is L²×H^{−1}. Stein's operator is quoted for H^k, k ≥ 0. Here only weak convergence is needed: the extended data are bounded in X¹ and tend weakly to 0, so they tend to 0 in L²×H^{−1} on compact sets.

### 2.5 Sources
| cited | what I found | sufficient? |
|---|---|---|
| Andersson–Moncrief, Theorem in Section 2 | The quotation is accurate. **But M is a compact manifold, and L[𝒰], F[𝒰] depend on the unknown only, not on time.** | Not literally. *Repair:* put the extended problem on a large flat torus T³ (the extended metric is flat near the edge, finite speed). Add an unknown function θ with ∂_tθ = 1, θ(0) = 0, and write the time dependence through θ. The system is then autonomous with smooth coefficients. s = k ≥ 4 > 5/2, and all listed regularity conditions hold |
| energy estimate (2.5) of the text | It follows from the standard linear estimate, applied to the solution with its own coefficients | yes |
| Coifman–Meyer | read as Theorem C–M in 2306.01023, exact hypotheses as used | yes |
| propagation for C¹-convergent metrics | the same paper has a proposition on wave operators with metrics that converge in this sense. It supports Lemma 3.2; the version for systems is the author's own and is correct | yes |
| Gérard | original not accessible. 2306.01023 uses "[Ge91, Theorem 1]" for scalar sequences. A secondary source states it for values in ℂ^N or a separable Hilbert space | yes. The matrix form also follows from the scalar one by polarization |
| Nussbaum | original not accessible. The formula r_ess = lim‖Sⁿ‖_ess^{1/n} is the spectral radius formula in the Calkin algebra. The isolated eigenvalues follow from analytic Fredholm theory | yes, no citation is needed |
| RT main result | quotation accurate, with the domain u₋ < −u₊/81, that is ξ < 41/40 | yes. RT is a computer-assisted preprint; I did not rerun it |

2.6 The proof of Theorem 1 of the text is correct. I checked the equations X″ = L²R_X/R³, T′² = X′²+L²/R², and the case ξ > 1. I reran the ball-arithmetic bound: j ≥ 0.0885.

2.7 The remaining parts of Theorem 2 (finitely many l, the same eigenvectors on all levels, smoothness) are correct.

**Verdict: CORRECT WITH REPAIR (2.3, 2.5).**

## 3. Derivative count at k = 5

At each time ∂^βU ∈ H^{5−|β|}, |β| ≤ 5, including time derivatives. So ∂^βU → 0 in L^∞ for |β| ≤ 3 and in L² for |β| ≤ 5. Apply ∂^α, |α| = 4. Terms from G(z,U)∂²U, normalized:

| derivatives on G | factors | estimate |
|---|---|---|
| 0 | G_j·∂²∂^αw | principal part. It is not estimated in L². It enters by the commutator, with G_j → G₁ in C¹ |
| 1 | ∂_lG₁·∂⁵w, and ∂_l(G_j−G₁)·∂⁵w | the first is the sum in (3.4); the second is o(1)·O(1) |
| 2 | ∂²(G(U))·∂⁴w | coefficient bounded in L^∞, w → 0 in L²; correct |
| 3 | ∂³U·∂³w | L^∞·L², → 0 |
| 4 | ∂⁴U·∂²w | L²·L^∞, ∂⁴U → 0 in L², ∂²w bounded in H³ |

Terms from F(z,U,∂U): the top term F_{∂U}∂^α∂w is in P_j, and L_j → L in C⁰. The products ∂^βU·∂^γw, |β|+|γ| ≤ 6, have orders (4,2), (3,3), (2,4), (5,1). The order (5,1) comes from derivatives that fall on the coefficient ∂U; it is part of the first-order term of the linearized operator, since U_j = δ_jw_j. Products with more factors have at most one factor of order 4 or more. Pure z-derivatives of the coefficients leave ∂^{≤4}w. So F_j^α → 0 in L².

- 3.1 Estimate (5.4) of the text: the source is quadratic, in H³, and H³ is an algebra. Correct.
- 3.2 Estimate (5.8), k = 6: source in H^{k−3} = H³. Correct.
- 3.3 Estimate (5.9), k = 6, |α| = 4: the new products are ∂^βU′·∂^γw with |β|+|γ| ≤ 6. The orders (6,0), (5,1), (4,2), (3,3) are L²·L^∞, because w ∈ H⁵. The order (2,4) is L^∞·L². Correct.
- 3.4 Lemma 2.1 of the text: I obtain the same equation □V_b+R_b{}^aV_a = 4V^c∂_cφ∂_bφ and the same evaluation of the constraints, ½∇_nV_b = 0.

**Verdict: CORRECT.**

## 4. Right inverse of the constraints

- 4.1 *Gauge rows.* V′_i contains −∇_nH_{ni}, V′_n contains −½∇_nH_{nn}. Both are solvable without loss. Correct.
- 4.2 *Elliptic part.* In dimension 3, R′(vγ) = −2Δv−Rv. div∘𝕃 is strongly elliptic, with trivial Dirichlet kernel (a conformal Killing field that vanishes on the boundary sphere is zero). The other terms are of order ≤ 1 in a second-order system. So 𝓔 has index 0. v and W gain two derivatives; γ′ ∈ H^k, 𝐤′ ∈ H^{k−1}. No loss.
- 4.3 *Closed range.* ran 𝓛 contains a closed space of finite codimension. So it is closed.
- 4.4 *Is the functional supported in B?* Yes. A bounded functional on H^{k−2}(B) = {restrictions} is a distribution on ℝ³ supported in the closed ball. It vanishes on 𝓛 of **all** variations that are smooth up to ∂B, with no boundary condition. So the adjoint equation holds in the larger open ball |x| < 41/40, across ∂B.
- 4.5 *Finite type with matter.* I derived the adjoint. The 𝐤-row gives ∇_{(i}X_{j)} as an algebraic expression in ν. The γ-row gives ∇²ν from ν, X, ∇X. The matter terms are algebraic in ν and X. With the commutation identity for ∇²X, all first derivatives of (ν,∇ν,X,∇X) are linear in these functions. Correct.
- 4.6 *Analyticity.* It is not needed. Smooth coefficients are sufficient, since the system is an ordinary differential equation along curves, and the distribution is smooth by iteration. It is zero in the shell ξ₁ < |x| < 41/40, so it is zero.
- 4.7 *One R for all levels.* Correct. The finite-rank correction uses functionals that are continuous on H², so on each H^{j−2}, j ≥ 4.
- 4.8 Lemma 4.2 of the text is correct: ΠΨ(z) = z because ΠR = 0.

**Verdict: CORRECT.**

## 5. Selection and uniqueness

- 5.1 *Bootstrap.* The constants close in the order C₃, A, A′, ε₀. The step uses |p_j| only for j ≤ n and gives u_{n+1}. Correct.
- 5.2 *Degree.* 𝒰_m is open, because each π_n is continuous on 𝒦_{n−1}. On ∂𝒰_m only |π_m| = 1 is possible. On ∂𝒰_m, |r^{−1}Σπ_m| ≥ 4 and |g̃_m| ≤ 1/2, so the homotopy is admissible. All zeros of π_{m+1} in 𝒰_m lie in 𝒰_{m+1}. d₀ = 1. Correct.
- 5.3 *Cone condition.* From the three inequalities, M_{n+1} ≤ (3r/8)M_n+(r/8)|a_n| and |a_{n+1}| ≥ 4r|a_n|−rM_n. If M_n ≤ |a_n|, then |a_{n+1}| ≥ 3r|a_n| and M_{n+1} ≤ (r/2)|a_n|. The conclusion of the text follows. (5.9) is the estimate of Section 3.5 one level down, and s_{k−1} < s_{k−2} gives the factor. Correct.
- 5.4 **Stronger statement.** The same condition applies at each time n, so |a_n| ≤ M_n for all n. Then M_{n+1} ≤ (5r/8)M_n and D_n ≤ M_n/η. From a₀ = −ΣΣ^{−n−1}e_n, |e_n| ≤ Cεr^nD_n, one gets
 |b−b′| ≤ Cε‖f−f′‖_{X^{k−1}}.
 So the Lipschitz constant tends to 0 with ε, and the graph is tangent at 0 to {z ∈ Z: Pz = 0}. Since E is finite-dimensional and ‖·‖_{k−1} ≤ C‖·‖_k, the map is also Lipschitz in the X^k norm. The text states the X^{k−1} version only.
- 5.5 "The set of small data that satisfy (5.1)" must be read with a fixed constant C in (5.1). Then the set is exactly the graph.

**Verdict: CORRECT.**

## 6. Scripts

| script | output reproduced | arithmetic | what it proves |
|---|---|---|---|
| `weyl.py` | w ≥ 0.0324; on C 1−2m/r ≥ 0.5669, q ≥ 0.2225; one cell with w ≥ 0.2494 | Arb balls, 90 bits, 241×601 cells, Lipschitz sums from coefficient norms | the bounds for w on 0.3 ≤ ξ ≤ 1, all τ, and for 1−2m/r on ξ = 1, for the exact RT solution |
| `weyl_check.py` | max difference 1.7·10⁻⁴ at 60 random points | double precision | nothing rigorous. It confirms the formula for w |
| `review_interior/check.py` | j ≥ 0.0885 | Arb balls for part 1 | the input of Theorem 1 |

- 6.1 The cells cover the domain: half widths π/nt in τ and θ₁/(2(nx−1)) in θ = arccos ξ. The derivative bounds are correct (frequency m/2 in τ, n in θ). The products are even under φ → −φ, so τ ∈ [0,2π) is sufficient.
- 6.2 Input: RefA.dat. It is byte-identical to the file in the arXiv package. RT state |μ_B| ≤ 43·2⁻⁴⁰ and ‖ω_B‖ ≤ 2⁻²⁵, and a much smaller final correction. The script uses these numbers correctly.
- 6.3 I checked 1−2m/r = (μ−ξω₂⁺)(μ−ξω₂⁻)/(μ+ξ²Q)² from RT's definitions: r = e^{−ζ}ξ/(μ+ξ²Q) and D^σ log r = μ/ξ−ω₂^σ. The relation (5.10) is also correct.
- 6.4 So λ ≠ 0 and r₁ is monotone on C. Both are proved, given RT.

**Verdict: CORRECT.**

## 7. Hidden hypotheses, and the size of the family

### 7.1 Hypotheses that must be visible in the theorem
1. The RT theorem (computer-assisted, preprint). The sign s_{k−1} < 0 uses the value of κ; two digits are enough.
2. Data in H^k×H^{k−1} on a ball slightly larger than the past cone. Nothing is said on asymptotically flat data or on a neighborhood of O outside this ball.
3. ε₀ depends on k and ρ. No size is known. D depends on ρ and is unknown. D ≥ 3 if the known spherical growing mode is accepted, and D ≥ 2 by the two symmetries alone.
4. The gauge V = 0 and the background coordinates. The time and place of the singular point are fixed by the gauge directions in E.
5. In Theorem 3 the limit is exactly solution 1, not a rescaled or shifted copy.

### 7.2 Is the family infinite-dimensional after gauge and symmetries are removed?
Yes. The text proves only that non-spherical members exist. The following closes the point for k ≥ 5.
1. *Linear level.* The first variation of 𝒲 is zero on gauge directions, on 𝖲, on 𝖢, and on all spherical modes. On the axial data f_a it is a nonzero multiple of λa(s)R^{−2}Y_{lm}. The space {a: Pf_a = 0} has finite codimension in C_c^∞. So the image of {f: Pf = 0} in the quotient has infinite dimension.
2. *Nonlinear level.* Fix l = 2, m = 0, and N. Choose a_* with Pf_{a_*} = 0, a_* > 0 on an interval J, and an N-dimensional space of v supported in J with Pf_v = 0. Let g_v be the solution of Theorem 3 with f = ε(f_{a_*}+f_v), |v| ≤ c.
3. Suppose that g_v and g_{v′} are isometric near the slice for a sequence ε → 0. By compactness the isometries converge to a local isometry of solution 1. The Killing algebra of solution 1 is so(3): the norm of the orbits is preserved, and one more Killing field would be a stationary symmetry, which the argument of Lemma 7.1 excludes. So the limit is a rotation or reflection, combined with one of finitely many discrete maps.
4. 𝒲 is O(ε) in C¹ (H³ ⊂ C¹). So the L²-norms of 𝒲 on the spheres, as functions of s, agree up to O(ε²). They determine ε(a_*+v) on J up to O(ε²). So |v−v′| ≤ Cε for each fixed discrete map.
5. So there are at least c_Nε^{−N} pairwise non-isometric solutions at size ε, for every N. No finite number of parameters describes the family. ∎

For k ≥ 6 this agrees with 5.4: the set is a graph over an infinite-dimensional space, tangent to it.
The non-roundness of the *cone* is still not proved. The text says so.

### 7.3 Axial data
I derived the momentum constraint a′+2(R′/R)a−((l(l+1)−2)/(2R²))β = 0 and δB_{ss} ∝ l(l+1)aR^{−2}Y. Both agree with the text. Matter terms do not contribute to the symmetric part of the curl.

**Verdict: CORRECT WITH REPAIR.** Proposition 5.1 is correct as stated.

## 8. Theorem 5

- 8.1 *Conormal argument.* The set Γ of normalized covectors that stay near the conormal of C is invariant. α(H_p) = 2p = 0 on {p = 0}, and α is invariant under the flow there, for each parameter. The normalized form α̂ satisfies α̂(v) = (ζ_ξ(τ)/ζ_ξ(τ₀))α̂(Dφ·v). The factor decays like e^{−μ(τ−τ₀)}, and Dφ·v is bounded because Γ is a C¹ graph with bounded derivatives (k−3 ≥ 2). So α̂ = 0 on Γ. Then ∂_Aa = −b_A and ∂_τa = −ζ_τ/ζ_ξ are C^{k−3}, and a is C^{k−2}. **One derivative is recovered. The argument is right.** Both normal directions a and b expand at the rate μ, and ϑ is neutral. So no gap condition limits the smoothness.
- 8.2 *Lapse.* On N, Ω^{−2}L̲ is proportional to the affine tangent g^{−1}ζ, with ζ a multiple of dv. L̲u = 1 gives ω^{−1} = const·ζ_ξ·(smooth function of τ, g, a, b). The Hamilton equation for log ζ_ξ contains ∂g and not ∂²a. Its difference from solution 1 is integrable. So log(ω/ω₁) is C^{k−3} and decays after the choice of one constant on each generator.
- 8.3 *That choice.* It multiplies ∂_v at S₀ by a function of class C^{k−3} of the angle. So the function v on the initial outgoing hypersurface has only C^{k−3} regularity in the angle. This is enough for hypothesis 7.1, which contains only quantities on N and no ∂_v log Ω. **It must be stated**, because the exterior theorem of CONE_GENERAL.md needs exterior data with n₀ angular derivatives. Taking k large solves this.
- 8.4 *Count.* Metric of S_t, L̲, L, Ω are C^{k−3}. The null second fundamental forms, torsions, and ∇log Ω are C^{k−4}. So n₀ = k−4. Correct.
- 8.5 *Rate.* ω₁ = e^{−(Λ−μ)τ}·(periodic) = e^{−κΛτ}·(periodic). Correct. The torsion must be measured with the factor r, as the text says.
- 8.6 *Causal past.* The function m(z) is C¹ because a ∈ C², and m = 0 on N. So m = (μ+O(ε))𝒱. Both causal statements follow. *Repair of wording:* the identification holds inside the evolved region {τ ≥ 0, ξ ≤ ξ₁}. The text should say "causal past in the evolved region".
- 8.7 *Singularity.* R = 2|∇φ|² is unbounded along the approach to O′ and the proper time is finite. Correct.

**Verdict: CORRECT WITH REPAIR.**

## 9. Theorem 4

- 9.1 The implication from (M′) is correct. One line is missing in step 1: the eigenvectors are given on B and are used on B′. *Repair:* outgoing causal curves satisfy dξ/dτ ≥ μ(ξ−1). So data on B determine the solution at later times on a larger ball, and u = z^{−n}Sⁿu extends each eigenvector to B′. The field W extends by its wave equation in the same way.
- 9.2 Lemma 7.1 and the correction of (M) are correct.
- 9.3 (M′) is open. The text says so.

## 10. Remaining gaps

1. Well-posedness: write the torus version with the added variable θ (2.5). Routine.
2. The time window in Ā_k (2.3). Trivial.
3. Regularity of v and local causal past in Theorem 5 (8.3, 8.6). Statement only.
4. The infinite-dimensional statement (7.2), if it is to be claimed.
5. Not in the scope of the proof, and open: (M′), explicit D, ε₀, and l₀, a non-round cone, asymptotically flat data, the exterior.

## 11. The strongest statement that I would sign

*Assume the Reiterer–Trubowitz theorem. Let k ≥ 5 and e^{Ks_{k−1}} < ρ < 1, with no multiplier of modulus ρ, s_j = 3κ−(j−3/2)(1−κ), κ = 0.3861…. On a ball slightly larger than the past cone, consider small H^k×H^{k−1} perturbations of solution 1 that satisfy the Einstein–scalar constraints and the gauge condition. There is a finite-dimensional space E, of unknown dimension D, such that for each small linearized solution f of the constraints without E-component there is b ∈ E, |b| ≤ C‖f‖², for which the solution with data Ψ(f+b) exists up to a singular point and converges to solution 1 like ρ^{τ/2π}. For k ≥ 6 and ρ > e^{Ks_{k−2}}, b is unique and is a Lipschitz function of f with constant O(‖f‖), so the set is a Lipschitz graph of codimension D. D includes gauge directions and the two symmetry directions. The family contains, at each small size, more non-isometric non-spherical solutions than any finite number of parameters describes. In the evolved region the past cone of the singular point is a C^{k−2} null hypersurface, and it satisfies hypothesis 7.1 of CONE_GENERAL.md with k−4 derivatives, with decay, and with the same κ.*

This is not a statement about cosmic censorship, and not a one-parameter threshold theorem.

## 12. Probabilities (statement and written proof survive a specialist, up to repairs of the size listed above)

| statement | probability |
|---|---|
| Theorem 2, system | 94 % |
| Theorem 3, existence, k ≥ 5 | 90 % |
| Theorem 3, Lipschitz graph, k ≥ 6 | 87 % |
| Theorem 5, given (5.1) | 90 % |
| infinite-dimensional family (7.2) | 90 %, given Theorem 3 |
| implication (M′) ⇒ Theorem 4 | 83 % |

The main uncertainty is shared error between the author and me, not a specific step that I doubt. A human specialist in microlocal analysis should read Sections 3.4 and 3.5 of the text first.

**Plain meaning.** I tried to break the proof at each place named in the request and did not succeed. Nearly round, non-symmetric singular interiors exist in great variety, once finitely many conditions are met. Nobody knows yet how many conditions are needed.

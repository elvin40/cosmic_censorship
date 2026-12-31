# Referee report on INTERIOR.md (2026-12-30)

One referee, one session. Script and log: `review_interior/check.py`, `review_interior/check.log`. INTERIOR.md was not changed.
Read in TeX: Reiterer–Trubowitz 1203.3766 (main result, Sections on 4D/2D reduction, reference data, parameter values); Reiterer 1510.05310 (introduction, assumptions, main theorems, first lemmas, remark on finite differentiability); Donninger–Moscatelli 2601.19516 (main theorem, outline); Glogić–Hilditch–Wallauch 2512.16623 (abstract only); Baumgarte 1807.10342 (abstract and the parts on deformations).

## 0. Verdicts

| no. | part | verdict |
|---|---|---|
| 1 | nonlinear estimate (5.3), Theorem 3 | **CORRECT WITH REPAIR.** I found no failing line. Four routine steps must be written (1.6) |
| 2 | Theorem 2, linear theory for all l | **CORRECT.** The essential spectral radius bound is proved, up to standard facts that need citations |
| 3 | constraints, gauge, non-trivial set | **CORRECT WITH REPAIR.** The set consists of Einstein solutions and contains non-spherical ones. A shorter proof is in 3.3 |
| 4 | exponent 3κ, cone geometry | **CORRECT** |
| 5 | Theorem 1, no trapped null geodesics | **CORRECT.** Reproduced, and confirmed in ball arithmetic with j ≥ 0.088 |
| 6 | does the report deliver hypothesis 7.1? | **Theorem 3: yes. Theorem 4: only after the repair in Section 6** |
| 6.1 | **hypothesis (M) and Theorem 4 as stated** | **WRONG.** (M) is false. The conclusion (1.1) of Theorem 4 has a counterexample |
| 7 | consistency with numerics | **CORRECT**, no conflict |

- 0.1 **The most serious error.** Two exact symmetries of the equations were omitted: constant rescaling g → λ²g, and the shift φ → φ + c. They give two eigenvectors with |z| = 1 that satisfy the constraints and the gauge condition. They are not gauge modes. So (M) fails for every c₀ > 0.
- 0.2 The error does not affect Theorems 1, 2, and 3 or the cone lemma. It affects 0.4, 0.5, 1.3, 1.4, 5.3, and the row "(M) is true, 95 %" of Section 9. The repair is short (6.3).
- 0.3 I expected a gap in the quasilinear step. I tried to find one and did not. This is one reading of a sketch, not a certification of a full proof. No complete write-up exists, and "PROVED" in the report should be read as "proof outlined".

---

## 1. The top-order estimate (5.3)

### 1.1 The proof by contradiction works
1. If (5.3) fails, there are h_j → 0 in X^k with ‖Φ(h_j)‖_k > (ρ̂/4)‖h_j‖_k + j‖h_j‖_{k−1}. The standard quasilinear energy estimate over the fixed time n₀ gives ‖Φ(h_j)‖_k ≤ C(n₀)‖h_j‖_k. So w_j = h_j/‖h_j‖_k tends to 0 in X^{k−1}, as claimed.
2. w_j solves a wave equation with principal part g_j = ĝ₁ + O(h_j). After k−1 derivatives, the terms of top order are of three types.
 - Derivatives of ĝ₁ times ∂^k w_j. They are part of the linear problem and are in A_k.
 - ∂h_j·∂^k w_j. The coefficient tends to 0, since H^k ⊂ C¹ for k ≥ 3.
 - ∂^i h_j·∂^{k+1−i}w_j with i ≥ 2. They tend to 0 in L² by product estimates.
3. The term (g_j−ĝ₁)∂²v_j with v_j = ∂^{k−1}w_j is not small in L². It must be treated in the commutator with a pseudodifferential operator A of order 1. The commutator [g_j−ĝ₁, A] is bounded on L² with norm ≤ C‖g_j−ĝ₁‖_{C¹}. So its contribution to the transport equation tends to 0. The report does not say this. It is the one place where C¹ convergence of the metrics is needed, and it is available.
4. So the defect measure obeys the transport equation of the linear problem. The limit of ‖Φ(h_j)‖_k/‖h_j‖_k is at most C·sup A_k(n₀), with C independent of n₀. This is below ρ̂/8 for large n₀, since ρ > e^{Ks_{k−1}} > e^{Ks_k}.

### 1.2 Loss of derivatives
(5.2) loses one derivative, and the splitting is done in X^{k−1}. The bound in X^k comes from (5.3) alone, without a splitting. This is consistent. It needs P on X^{k−1}, so ρ > e^{Ks_{k−1}}, and k ≥ 5 is the right condition (s₄ = −0.376).

### 1.3 The past cone
In the coordinates (τ,x) nothing degenerates at C. The metric ĝ₁ is analytic there, and τ is a time function: g⁻¹(dτ,dτ) = −e^{2ζ} in the frame of RT. The cone enters only through the null geodesics that do not leave.

### 1.4 No boundary condition
From the frame of RT, g⁻¹(dξ,dξ) = μ²(1−ξ²)e^{2ζ}. This is negative for ξ > 1. So {ξ = ξ₁} is space-like for ξ₁ > 1, and future causal curves cross it outward. It stays space-like for metrics close to ĝ₁ in C⁰. RT's domain u₋ < −u₊/81 is exactly ξ < 41/40. The claim is correct.

### 1.5 Constants and iteration
The order is: n₀ from the linear theory, then C(n₀), then the bootstrap constants, then ε₀. No constant depends on the number of iterated steps. Each step restarts from the periodic linear map. The bootstrap closes.

### 1.6 Repairs needed for a complete proof
- 1.6.1 The commutator argument of 1.1.3, and well-posedness in the outflow domain. Standard.
- 1.6.2 **Right inverse of the constraints.** The usual choice L∘L* on the ball loses one derivative in the first fundamental form, because the adjoint of the momentum constraint enters it through ∂X. Repair: solve with γ = (γ-part of the adjoint of the Hamiltonian constraint)(N) and k = (k-part of the adjoint of the momentum constraint)(X), with Dirichlet conditions. The couplings then have lower order, so the map is Fredholm in the stated spaces. Its finite-dimensional cokernel is removed with smooth data, since the full linearized map is surjective by the cited unique continuation.
- 1.6.3 **Step 5 is discrete in time.** The exit point jumps over the boundary of the ball. One needs the usual argument with nested sets or a degree argument. It works, because S^{n₀} on E expands relative to ρ̂ and the source is O(ε²), much smaller than ε^{3/2}.
- 1.6.4 "Finite codimension" is weak as stated: there is one b for each f, without uniqueness or continuity. **Improvement (sketch):** for k ≥ 6 and ρ > e^{Ks_{k−2}}, uniqueness follows. The difference of two solutions obeys (5.3) with (k−1,k−2) in place of (k,k−1), and its nonlinear error is ≤ Cε‖d‖_{k−1} in X^{k−2}. If b ≠ b′, the E-part dominates and grows relative to ρ̂. This contradicts (5.1). So b is a Lipschitz function of f. This also closes the row "uniqueness of p" of Section 8.

**Verdict: CORRECT WITH REPAIR.**

---

## 2. Linear theory

- 2.1 **Is quasi-compactness proved?** Yes. Weakly null sequences give the essential norm of S^n in a Hilbert space. Domain of dependence makes the extension of the data irrelevant. The energy after n steps comes only from bicharacteristics that stay in B, so ‖S^n‖_ess ≤ C·sup A_k(n) with C independent of n. The growth rate of a continuous cocycle over orbits that stay n steps is bounded by its maximal rate over invariant measures (subadditive ergodic theorem, uniform version). By Theorem 1, 3.1.2, and L = 0, these measures live on the conormal directions of C. The report should cite this theorem and the transport theorem for defect measures of systems.
- 2.2 **Regularity threshold.** It is tied to the cone in the right way. The function ζ₊^s at C has rate κ−(s−1)(1−κ), and it is in H^k exactly for s > k−1/2. This reproduces s_k. The threshold is k > 3/2 + κ/(1−κ) = 2.129 for the scalar and k > 3/2 + 3κ/(1−κ) = 3.387 for the system. So k ≥ 3 and k ≥ 4 are correct for κ = 0.3861. The table of s_k is reproduced.
- 2.3 **All l together.** X^k contains all angular numbers, and only finitely many eigenvalues lie in |z| ≥ ρ, each of finite multiplicity. So the claim follows. It gives no explicit bound on l. The report says so.
- 2.4 **Coupling.** Correct. The first-order term enters h(𝓛,𝓛) with dφ₁(𝓛)ds = O(e^{−2κt})dt and h(𝒦,𝓛) with dφ₁ along the generator. No rate is added. The background gauge removes the derivative of h from the equation of ϕ.
- 2.5 **Projection.** P preserves Z: the resolvent preserves the closed invariant space Z for large |z|, and {|z| ≥ ρ} without finitely many points is connected to infinity.
- 2.6 **Reiterer's theorem.** His assumptions are: (i) periodic symmetric hyperbolic with smooth coefficients, (ii) outflow, (iii) a positivity condition on derivatives of the principal part with auxiliary matrices, (iv) growth bounds on all derivatives. After gauge fixing, (i) and (ii) hold here. (iii) is not verified by RT, by Reiterer, or by this report. The report does not use his theorem, so this is no gap. It must not say that his theorem applies.

**Verdict: CORRECT** (as an outline with citations missing).

---

## 3. Constraints, gauge, and content of the set

- 3.1 **Genuine solutions.** The data satisfy the full nonlinear constraints and the gauge condition. The gauge vector solves a homogeneous linear wave equation with zero data in an outflow domain. So it vanishes. No constraint damping is needed.
- 3.2 **Growing constraint-violating modes.** The argument is correct. PX = E ⊕ F with E = PZ. A solution is within C‖h‖² of Z in X^{k−1}, so its F-part is O(‖h‖²) at every step. It is not an independent unknown.
- 3.3 **The set contains non-spherical data.** The free data are all f in (1−P)Z. This space has infinite dimension and contains disturbances of every l. Axial l = 2 data contain two free radial functions after the constraint and the gauge freedom. The proof in 5.2.2 uses closeness of Killing fields, which is plausible but not written. **Shorter proof:** consider the scalar W = C_{abcd}*C^{abcd} (Weyl tensor and its dual). W = 0 for every spherically symmetric metric. On solution 1 its first variation is a nonzero constant times Ψ₂·δ(Im Ψ₂), and it is gauge-invariant since W₁ = 0. Ψ₂ of solution 1 is not zero: `check.py` gives a normalized value between 0.51 and 1.15 at 40 random points with 0.3 ≤ ξ ≤ 0.97 (numerical). For axial l = 2 data with δ(Im Ψ₂) ≠ 0, W = ε·(nonzero) + O(ε^{3/2}). So the solution is not spherical and not a coordinate change of solution 1. E does not matter, since ‖b‖ ≤ ε^{3/2}.
- 3.4 **Meaning of D.** D counts all modes in Z with |z| > ρ: physical growing modes, the two symmetry modes of Section 6, and gauge modes. So D is not the physical codimension. The physical number is smaller. The report should say this.
- 3.5 The theorem gives non-spherical *solutions*. It does not prove that the *cone* N is not round. The statement 0.3 is worded correctly. "Non-round interiors" is correct, "non-round cones" would need one more line.

**Verdict: CORRECT WITH REPAIR** (3.3, 3.4).

---

## 4. Tensor exponent and cone geometry

- 4.1 On C, g_{+−} ~ r²/u₊². So ds ~ e^{−(1+κ)t}dt, 𝓛 ∝ ∂_{u₋}, and ∂_ζ = |u₊|∂_{u₋} ~ e^{−(1−κ)t}𝓛. Then e^{2t}h(∂_ζ,∂_ζ) = e^{2κt}h(𝓛,𝓛). The component (∂_ζ, sphere) gets e^{κt}, the component (∂_ζ,∂_t) gets 1. So the maximum is 3κ.
- 4.2 **Independent check.** A rough gauge vector with V^t ~ ζ₊^{σ+1} has rate 1+2κ−σ(1−κ) by the transport law. The tensor rule gives the same number for h_{ζζ} ~ ζ₊^σ. So 3κ is also attained, by gauge solutions.
- 4.3 The invariant-manifold argument of 6.1 is correct. The two normal directions expand at rate 1−κ > 0 and the tangential directions are neutral, so all orders of smoothness are allowed. With h in H^k ⊂ C^{k−2}, the flow is C^{k−3}, and two derivatives of N give n₀ = k−4.
- 4.4 Shear and torsion decay, and the exact mean rate κ on each generator, follow by integration of e^{−ct}. The normalization of ω on each generator is allowed, because v on the initial outgoing cone may depend on the angle.

**Verdict: CORRECT.**

---

## 5. The computation for Theorem 1

- 5.1 The lemma of 3.1 is correct. I checked each step, the metric form from RT, and the geodesic equations. ∂_XR > 0 is sufficient, not necessary.
- 5.2 Formula (3.1) follows from RT's equations for ω₂ and ω₃. Numerical differentiation of R agrees to 10⁻⁴.
- 5.3 Rerun of `nontrapping.py`: identical output, j ≥ 0.1022. The file RefA.dat is identical to the file in the arXiv package (same checksum).
- 5.4 Error of the data: RT set ‖ω_refB‖ ≤ 2⁻²⁵ in a norm with weights ≥ 1, |μ_refB| ≤ 43·2⁻⁴⁰, and a much smaller final correction. The script uses 4·2⁻²⁵ for the four terms. Correct.
- 5.5 Floating point: the script uses an estimate for rounding, with margin 10⁸. I repeated the bound in ball arithmetic (Arb) on a 301 × 1201 grid, with rigorous Lipschitz sums. Result: **j ≥ 0.088**. So the label "computer-assisted proof" is justified, given RT.
- 5.6 The exterior statement 3.1.2 is correct.

**Verdict: CORRECT.**

---

## 6. Hypothesis (M), Theorem 4, and hypothesis 7.1

### 6.1 (M) is false
- 6.1.1 *Field shift.* (h,ϕ) = (0,1) solves the linearized equations, the constraints, and the gauge condition. It is an eigenvector of S with z = −1.
- 6.1.2 *Scaling.* λ²g₁ with φ₁ is an exact solution, since Ric does not change. So (h,ϕ) = (ĝ₁,0) solves the linearized equations. The gauge condition holds, since the connection does not change. It is an eigenvector with z = 1.
- 6.1.3 *Neither is gauge.* For 6.1.1, V would be a Killing field of g₁ with Vφ₁ = 1. After averaging over rotations, V is time-like on the central curve and maps it to itself. φ₁ would be strictly monotone there, but φ₁∘Θ² = φ₁. For 6.1.2, V would be a homothetic field with Vφ₁ = 0. On the center φ₁ is not constant, so V = 0 there by analyticity. But a homothety must rescale proper time along the center. Contradiction.
- 6.1.4 *They are not combinations with Y.* The multipliers are different.
- 6.1.5 The project already had this information. INTERIOR.md 4.1.2 lists ψ = const as neutral. `papers/ZENODO_THRESHOLD.md` Section 4 lists the multipliers 1 and −1 in the counts of Matuzas and Kuang (four spherical multipliers: one physical, three symmetries). RIGOR.md 2.2 says "three are symmetries".

### 6.2 Counterexample to Theorem 4
Take f = (0,ε), the constant shift of φ. Suppose that (1.1) holds for some p = O(ε), in coordinates O(ε)-close. A solution that decays as in (1.1) has initial E-component O(ε²), where E now contains all modes with |z| ≥ e^{−Kc}. So pY + (gauge) + ε(0,1) = O(ε²). This is impossible for small ε, since (0,1) is independent of Y and the gauge modes. For p = 0 it is visible directly: the solution is (g₁, φ₁+ε), and the range of φ near O is shifted by ε for all time. The same holds for f = εĝ₁: the echoes have a shifted phase.

### 6.3 Repair
- 6.3.1 Replace (M) by **(M′)**: each generalized eigenvector in Z with |z| ≥ e^{−Kc₀} is a combination of Y, pure gauge modes, (ĝ₁,0), and (0,1).
- 6.3.2 Replace the conclusion of Theorem 4 by convergence to (λ²g₁, φ₁+c) for some λ = 1+O(ε), c = O(ε), which depend on f.
- 6.3.3 *Proof.* Both symmetries are exact for the nonlinear equations. Apply (λ⁻²g, φ−c) to the data. This adds λ and c to the parameters of 5.3, exactly like the gauge parameters. The map (p, gauge, λ, c) → E-component is a local diffeomorphism, and the rest of 5.3 is unchanged. One physical parameter p is still tuned, because λ and c only label the limit.
- 6.3.4 This is how Donninger–Moscatelli state their theorem: the parameters of all symmetries are part of the conclusion.

### 6.4 Does this give hypothesis 7.1 of CONE_GENERAL.md?
- 6.4.1 From Theorem 3: yes. X → X₁ with rate e^{−ct}, n₀ = k−4, for each k ≥ 5 (ε₀ depends on k). κ is exact. The class 𝒩(κ,Cε,n₀) follows.
- 6.4.2 From the repaired Theorem 4: yes for the reference values of solution 1 with time shifted by log λ. With the unshifted reference only the weaker form "≤ ε₀ for all t" follows, with ε₀ replaced by Cε. 7.1 permits this form. The class 𝒩 contains only derivatives of φ, so c has no effect.
- 6.4.3 "First singular point" is meant locally, inside the evolved region.
- 6.4.4 The corollary on noise stays conditional on (E), extended to periodic cones. Its label is correct.

**Verdict: Theorem 4 and (M) as stated WRONG; with (M′) CORRECT as an implication.**

---

## 7. Numerics

- 7.1 Baumgarte: for ε² = 0.01 the deformation decays, with the rate −0.07/Δ of the linear theory. For ε² = 0.5 it does not decay visibly. For ε² = 0.75 it grows. Theorem 3 covers only sizes below an unknown ε₀. There is no conflict.
- 7.2 The arithmetic of Section 7 is correct: multiplier 0.970, e-folding time 57 = 17 periods, one oscillation in 3.4 periods.
- 7.3 7.4 is a heuristic with unknown c₃. Its label FORMAL is right. It does not support any statement about the size of ε₀.
- 7.4 The slow mode is a reason to state Theorem 3 with ρ just below 1 or just below 0.970 explicitly. In the second case the l = 2 modes (5 values of m, complex pair: 10 real dimensions) are counted in D.

**Verdict: CORRECT.**

---

## 8. The strongest statement that survives

**8.1 Statement (proof outlined, given Reiterer–Trubowitz).** *Let k ≥ 5 and ρ < 1 as in 5.1. Near the data of solution 1 on {τ = const, |x| ≤ ξ₁} there is a set of solutions of the Einstein–scalar constraints, parameterized by a small ball in a closed subspace of finite codimension D of the linearized solutions, such that each solution exists up to a singular point, converges to solution 1 at rate ρ^{τ/2π} in H^k, and has a past cone that satisfies hypothesis 7.1 with the same κ. The set contains solutions without spherical symmetry. D is finite, not known, and counts gauge and symmetry directions.*

**8.2 One parameter.** Conditional on (M′), with convergence to (λ²g₁, φ₁+c).

**8.3 Fallback.** If a full write-up of (5.3) fails, Theorems 1 and 2 stand alone: no trapped null geodesics, and finite codimension at the linear level for all l together.

**8.4 What it does not say.** No explicit ε₀, D, or bound on l. No asymptotically flat data (FORMAL in the report). No statement on weak cosmic censorship.

## 9. Required changes in INTERIOR.md

1. 0.4, 1.3, 1.4, 5.3, 8, 9: replace (M) by (M′), and add λ and c to the conclusion.
2. 0.3: say that D includes gauge and symmetry directions.
3. 5.2 steps 1, 2, and 5: add 1.6.1 to 1.6.3. Optional: uniqueness by 1.6.4.
4. 5.2.2: use the proof in 3.3.
5. Theorem 2: cite the theorems on defect measures and on subadditive cocycles.
6. Use "proof outlined" in place of "PROVED" for Theorem 3 until a complete text exists.

## 10. My confidence

| statement | probability |
|---|---|
| Theorem 1 | 98 % |
| Theorem 2 (i), (ii) | 95 %, 91 % |
| cone lemma | 91 % |
| Theorem 3 with the repairs | 82 % |
| non-spherical members, given Theorem 3 | 96 % |
| (M) as stated | false |
| implication (M′) ⇒ repaired Theorem 4 | 82 % |

- 10.1 Not checked: the computer runs of RT; the numerical rates of ROUTE_NEAR.md; An–Wu; novelty. The uniqueness argument 1.6.4 is a sketch of mine and has no second reader.

**Plain meaning.** The main claim holds up in this check: slightly non-round singular interiors exist, on a set cut out by finitely many conditions. The sharper claim "one condition is enough" was stated incorrectly. The solution can converge to a rescaled or shifted copy of the first echoing solution, and the statement must allow this.

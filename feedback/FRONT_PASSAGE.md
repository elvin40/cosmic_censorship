# The front passage: a two-sided cone that is regular at theta = 0 (2026-12-31)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. An invariant cone for the linearized half-period map is the one candidate method. This file proves no case of either conjecture.

**Result.**
1. *(H3) of CORE_REFLECTION is false for zero drift* whenever the leading multiplier is negative and (H4) holds (Theorem A, PROVED). Both conditions hold numerically for solutions 2, 3, and 4. A cone with the one-sided condition S ≥ 0 contains narrow perturbations whose sign the front reverses. The violation is exponentially small, so linear programs with resolved widths do not show it.
2. *Replacement.* The pair F₁ = τ−ρ₋m, F₂ = ρ₊m−τ, with a new rule for the label of the outgoing cones, is regular at θ = 0. Its evolution equations are exact and pointwise. They give explicit background inequalities (J0) to (J3) under which the cone is invariant **outside the core, front included** (Theorem B, PROVED).
3. *Test.* With the leading mode as comparison perturbation, the outer width falls to 0.03 to 0.48 of its initial value over one half period (period for drift), for solutions 2, 3, 4 and (3,2), (5,1), (6,1), on two backgrounds each [NUMERICAL].
4. *The theorem does not close.* One input from the flow remains: a bound on one scalar ratio at the edge of the core, x ≈ 1.2 to 2.5ρ_c, and on the core at the end of the half period ((C1), (C2), Section 5). It holds numerically, and the outer estimate tolerates twice the measured value in all six cases and three times in five of them.
5. *Solution 4.* On a converged background with node spacing at most 0.041 in log x, the old (H3) test passes at the widths 0.05, 0.035, and 0.02. The earlier failure came from the resolution.

**Implication:** the time interval "front between C and the edge of the core" no longer needs a hypothesis on the flow. What remains is the response of the core while the front crosses it. The old Theorem 3 of CORE_REFLECTION is empty for zero drift and must be replaced by Theorem C below.
**Verdict: good for the method, bad for the earlier theorem, neutral for the conjecture.** The target "only background hypotheses" is not reached.

One author (AI), no second reader. Labels: **PROVED** (argument here, not refereed), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**. Scripts and logs: `front_passage/`. Solution 5 was not tested: no converged background was available to this run.

---

## 1. The old cone is not invariant

Notation of CORE_REFLECTION: ψ = δh, τ = ψ−ψ̄, m = δlog(1+a), N = (xm)_x, S = e₀{2θxψ_x+λN}, V the shift mode, σ̂ the sign of the leading multiplier.

> **Theorem A [PROVED].** *Let the drift be zero and σ̂ = −1. Let K contain a smooth ψ₀ that satisfies all its inequalities strictly on [y₁,1], y₁ < 1, and let (H4) hold (S(V) takes both signs). Then −S_H does not map K into K, for any λ.*
> *Proof.* C is an ingoing ray that never reaches the center. By continuity, a ray that starts at some y₀ in (y₁,1) is still at x₁ ∈ (0,1) after the time H, and θ(t₀,x₁) ≠ 0 for y₀ near 1. Add g with τ[g] = ε·s((x−y₀)/w), s a smooth increasing step. For small fixed ε, ψ₀+g ∈ K for every w: xψ_x changes by a nonnegative peak plus O(ε), and N and m change by O(ε). The singular part of ψ_x obeys Dp = (2aB/x−1)p, all other terms of (1.1) are bounded. So the image has a peak of height c ε/w, c > 0, in p at x₁. Its S after multiplication by −1 is −2|θ|x₁cε/w+O(1). A multiple cV can remove this only if |c| → ∞ as w → 0. Then S < 0 at a point where S(V) has the other sign. ∎

- For drift with σ̂ = +1 the peak returns with its original sign, and this obstruction is absent.
- *Check* (`atoms2.py`). A jump of τ grows by A = exp∫(aB/x)dt along the ray. The predicted height is 2|θ|x₁A²e^{−H}/(2w). Measured against predicted for solutions 2 and 3: 0.99 and 0.94 (w = 0.01 minus 0.02), 0.89 and 0.83 (w = 0.005 minus 0.01, near the grid limit), with the negative sign. For (3,2) the sign is positive.
- *Why the programs passed* (`atoms.log`). Rays from x > x_* = 0.373, 0.285, 0.210 (solutions 2, 3, 4) survive. A jump is multiplied by A/|z₁| = 4·10⁻⁴, 5·10⁻⁶, 5·10⁻⁸ relative to the leading mode. So S becomes negative only for widths of order 10⁻⁶ or less.
- *Consequence.* The condition on the highest derivative must be two-sided, or it must be absent. K\* of CONE_UNIFORM has this property. The cone below is of the same type.

## 2. Exact equations that are regular at theta = 0

Let L = x∂_x, 𝒦 = (x/B)D (ingoing derivative per unit of −log r), κ = −ζ, κ̂ = δκ, k = −b, T = L+𝒦. Then T is tangent to r = const, and Tθ = σ−θ+aθ−κ, P₂ = θ²−κ².

> **Lemma 1 [PROVED].**
> (2.1) 𝒦τ = aτ−κ̂+(1+a)θm−(Tθ)k,  (2.2) 𝒦m = (1+a)m−2κκ̂−P₂k,
> (2.3) Lm = 2θτ−(1+a)m,  (2.4) Lκ̂ = τ−aκ̂−(1+a)κm,  (2.5) Lk = −(1+a)m.
> *Proof.* Linearize 𝒦θ = aθ−κ, 𝒦log(1+a) = a−κ², Llog(1+a) = θ²−a, Lκ = θ−aκ, and Llog B = a at fixed r. The perturbation of the ingoing derivative is kT. ∎

**Label rule.** k is fixed up to a function of t. I impose **k(t,x_g(t)) = 0**. While θ has a zero x_f in (0,1), x_g = max(x_f,x_i); otherwise x_g = x_i. So ψ is replaced by ψ′ = ψ−c(t)V, where c solves c′ = (1−a_C)c−∫_{x_g}^1(1+a)m[ψ′]dy/y. The evolution modulo V does not change.

With ρ = τ/m, χ = κ̂/m, η = k/m (all for ψ′):
> (2.6) Lχ = ρ−2θρχ+χ−(1+a)κ,  (2.7) Lη = −(1+a)+(1+a)η−2θρη,
> (2.8) 𝒦ρ = −ρ−χ+2κρχ+(1+a)θ−ηTθ+P₂ρη,  (2.9) 𝒦log m = (1+a)−2κχ−P₂η.

- No coefficient is singular at θ = 0, and no derivative of the background above σ = xh_x enters. **F₁ = τ−ρ₋m and F₂ = ρ₊m−τ have the leading coefficient ±1 in τ on both sides of the front and on it.** They replace E and (∂_y+3/2)Z. I did not find a pointwise form of E on a general background: E is nonlocal in x.
- *Check* (`ratio2.py`, leading mode): relative residuals 6·10⁻⁴ to 4·10⁻² for (2.1) and (2.2), 10⁻⁵ to 2·10⁻⁴ for (2.4). The larger values include the one time step at which x_g jumps to C.
- **Positivity in this label [NUMERICAL].** For solutions 2, 3, 4 some label c(t) gives m > 0 on all of (0,1] at each of the 51 sampled times (`gauge_*.log`). For (3,2) this fails at one sampled time by a small amount. With the rule above, m > 0 on x ≥ x_i at all times in all six cases of Section 4. So the mass perturbation of the mode does not change sign during the front passage, if the outgoing cones are labelled suitably.

## 3. The outer region, front included

Let (ρ\*,χ\*,η\*) be **comparison functions**: any functions on x ≥ x_i(t) that satisfy (2.6) to (2.8) up to defects e_χ, e_η, e_ρ, with η\*(x_g) = 0.

> **Theorem B [PROVED].** *Let w_ρ, w_χ, w_η ≥ 0 be bounded and piecewise C¹, and assume for t₀ ≤ t ≤ t₁, x_i(t) ≤ x ≤ 1:*
> *(J0) ẋ_i ≥ x_i−B(x_i) (no ingoing ray enters through x = x_i);*
> *(J1) Lw_χ ≥ (1−2θρ\*+2|θ|w_ρ)w_χ+|1−2θχ\*|w_ρ+|e_χ|;*
> *(J2) w_η(x_g) = 0; Lw_η ≥ (1+a−2θρ\*+2|θ|w_ρ)w_η+2|θη\*|w_ρ+|e_η| for x > x_g; −Lw_η ≥ −(1+a−2θρ\*−2|θ|w_ρ)w_η+2|θη\*|w_ρ+|e_η| for x < x_g;*
> *(J3) 𝒦w_ρ ≥ (−1+2κχ\*+P₂η\*+2|κ|w_χ+|P₂|w_η)w_ρ+|2κρ\*−1|w_χ+|P₂ρ\*−Tθ|w_η+|e_ρ|.*
> *If m > 0 and |ρ−ρ\*| ≤ w_ρ at t₀, and |χ−χ\*| ≤ w_χ at x = x_i(t) for all t, then m > 0 and |ρ−ρ\*| ≤ w_ρ for all x ∈ [x_i,1], t ∈ [t₀,t₁].*
> *Proof.* The deviations satisfy exactly
> Lδχ = (1−2θρ\*)δχ+(1−2θχ\*)δρ−2θδρδχ−e_χ, Lδη = (1+a−2θρ\*)δη−2θη\*δρ−2θδρδη−e_η,
> 𝒦δρ = (−1+2κχ\*+P₂η\*)δρ+(2κρ\*−1)δχ+(P₂ρ\*−Tθ)δη+2κδρδχ+P₂δρδη−e_ρ.
> Replace w_ρ by w_ρ+εe^{Ct}; for large C all inequalities become strict, on bounded sets, up to O(ε²). Let t_* be the first time of equality |δρ| = w_ρ. Up to t_*, (J1) and (J2) with Gronwall in x give |δχ| ≤ w_χ, |δη| ≤ w_η. By (J0) the ingoing ray through the point of equality comes from the outer region. Along it (J3) gives a strict inequality for the derivative of w_ρ∓δρ, a contradiction. Let ε → 0. For m: in t, log m(t,x_i(t)) has a bounded derivative by (2.9) and (2.3); in x, Llog m = 2θρ−1−a is bounded. So m stays positive. ∎

**What this gives.** (J0) to (J3) are inequalities between the background at (t,x) and the comparison functions. The sign change of θ is not a special point. No evolution of the perturbation enters except the value of χ at x = x_i.

**Joining of cones.** One cone field covers plateau and front, so no inclusion between different cones is needed. The condition at the end is w_ρ(t₀+H) ≤ w_ρ(t₀). The cone of CORE_REFLECTION Theorem 1 cannot be joined: by Theorem A its image leaves every cone with S ≥ 0. The smallest change is to replace the lower bound of S by a two-sided bound of τ/m (N/m = 2θρ−a, so this is a two-sided bound of N/m).

## 4. Test of the outer region

Constant initial width w₀, equality in (J1) to (J3), x_i the smallest curve with x_i ≥ gρ_c and (J0) (`linear_core.py`). ω(t) is the exact bound of |δχ| at x_i for small w₀ (Section 5). Entries: w_ρ(t₀+H)/w₀, maximum over x, for w₀ = 0.02.

| solution | g | x_i, largest | ω = 0 | ω measured | 2ω | 3ω | linear programs, ω | linear programs, 2ω | rate bound (J5) at ω | true rate | w₀ = 0.05, ω measured |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2.0 | 0.48 | 0.069 | 0.249 | 0.440 | 0.642 | 0.256 | 0.454 | 2.83 | 2.877 | 0.275 |
| 3 | 2.0 | 0.29 | 0.045 | 0.217 | 0.406 | 0.616 | 0.229 | 0.432 | 3.01 | 3.092 | 0.262 |
| 4 | 2.0 | 0.18 | 0.034 | 0.333 | 0.700 | 1.135 | 0.373 | 0.795 | 3.10 | 3.213 | 0.401 |
| 4 | 2.5 | 0.22 | 0.012 | 0.097 | 0.190 | 0.290 | 0.101 | 0.197 | 3.15 | 3.213 | 0.111 |
| (3,2) | 1.5 | 0.58 | 0.005 | 0.027 | 0.050 | 0.076 | 0.031 | 0.060 | 2.54 | 2.557 | 0.030 |
| (5,1) | 1.2 | 0.56 | 0.146 | 0.335 | 0.558 | 0.826 | 0.339 | 0.568 | 2.29 | 2.315 | 0.457 |
| (6,1) | 1.2 | 0.56 | 0.193 | 0.468 | 0.801 | 1.213 | 0.482 | 0.834 | 2.24 | 2.274 | 0.660 |

The two columns "linear programs" use ω at the finite width w₀ = 0.02 (`enclose.py`, `enc_*.log`, `enc2_*.log`, 28 or fewer times, dense near the peak). They come from another algorithm and agree with the linear functional to 15 % or better.
- *Second backgrounds* (`lin_*A.log`), "ω measured": 0.255 (2), 0.216 (3), 0.099 (4, g = 2.5), 0.027 (3,2), 0.319 (5,1), 0.486 (6,1). A doubled radial grid was run only before the correction of the sign error below; it changed the outer estimate by at most 0.004.
- *Limits.* The width rises before it falls: up to 6.7w₀, 51w₀, 211w₀ for solutions 2, 3, 4 at g = 2, when the front reaches x_i (65w₀ for solution 4 at g = 2.5). So the admissible w₀ is small, about 0.05 for solutions 3 and 4. It does not increase with the period at fixed g. **Uniformity for long periods is not established.**
- For g = 1.5 the estimate still closes for solution 3 (0.60) and marginally for solution 2 (0.975).
- *Two errors found during the run.* (1) The first version used x_i = gρ_c without (J0). For g ≥ 2 rays then enter from the core, and the bound is not valid. (2) `linear_core.py` counted δm with the wrong sign when the computed mode has negative mass at C, and ω was too small by a factor of up to 3. The comparison with the linear programs showed this. The old logs are in `superseded/`. All numbers here are from the corrected scripts.

**Comparison functions without the mode** (`testfun.py`). Take ψ₀ with N = X²/(1+X²), X = x/ρ_c, and ψ₁ = σ̂S_Hψ₀. In units of the cone, ψ₁ and its image ψ₂ differ (modulo the shift) by 0.0078, 0.0028, 0.0012, below 10⁻⁴, 0.0060, 0.0077 in the order of the table. So the trajectory of ψ₁ over one half period can serve as comparison function with w₀ = 0.02: distance plus image width stays below 0.0175. The existence of a mode is then a conclusion and not an input. The widths were computed around the mode and not again around ψ₁.

## 5. The theorem, and the inequality that is missing

> K = {ψ : for some c, ψ′ = ψ−cV has m(x_i) > 0, |τ′−ρ\*m′| ≤ w₀m′ on [x_i,1], and |τ′−r\*m′(x_i)| ≤ w₀(x/x_i)m′(x_i) on (0,x_i)} at t₀, r\* = τ\*/m\*(x_i).

> **Theorem C [PROVED; input L5].** *Assume (J0) to (J3) on [t₀,t₀+H] with w_ρ(t₀) = w₀ and w_ρ(t₀+H) ≤ w₀, comparison functions that return after H, and*
> *(J4) a smooth element of K exists;*
> *(J5) ∫₀^H[(1+a)−2κχ\*−P₂η\*−2|κ|w_χ−|P₂|w_η]_{x=1}dt ≥ log g with g > e^H;*
> *(J6) V and −V are not in the closure of K;*
> *(C1) |χ−χ\*| ≤ w_χ at x_i(t), for all t ∈ [t₀,t₀+H] and all data in K;*
> *(C2) the core condition of K holds at t₀+H for all data in K.*
> *Then a smooth physical mode of rate ≥ log g/H > 1 exists.*
> *Proof.* Theorem B, (C1), and (C2) give σ̂S_HK ⊂ K. By (2.9) at x = 1 and (J5), m′(1) grows by at least g per step. The infimum over c of ‖ψ′−cV‖_{L^p} is at least δm′(1) on K, for some δ > 0: otherwise a sequence with m′(1) = 1 gives ψ′_n−c_nV → 0. If c_n is bounded, a multiple of V lies in the closure of K; if |c_n| → ∞, divide by |c_n|. Both contradict (J6), since m(x) for x > 0 is continuous on L^p and the inequalities for τ pass to the limit almost everywhere. So the spectral radius of S_H on L^p/V is at least g. Its rate is above 1 > ρ_p. The shift has rate 1−κ_mean < 1, so the eigenvalue is one of S_H, and by L5 its eigenvector is smooth. ∎

**(C1) and (C2) are the missing inequalities [OPEN].** They concern only the core, and replace (H3).
- *Measured* (`linear_core.py`, exact flow; norm of the linear functional): largest ω/w₀ = 1.4 (solution 2), 3.5 (3), 18.5 (4, g = 2), 2.7 (4, g = 2.5), about 3 (3,2), 1.3 (5,1), 1.3 (6,1). It occurs in one short interval, when the zero of θ enters the core. Away from it ω/w₀ falls from 0.6 to below 0.05.
- *(C2):* the image of the core is at most 0.16, 0.03, 0.04, 0.0005, 0.02, 0.02 of its bound.
- *Margin of (C1):* at w₀ = 0.02 the outer estimate tolerates 3ω (for solution 4 at g = 2.5), except for (6,1), where it tolerates 2ω.
- *At finite width* (linear programs, w₀ = 0.02): m(x_i) > 0 on K at all tested times, and the same margins (factor 2 tested, all pass). At w₀ = 0.05 the factor 1 passes in the four cases run (0.29, 0.28, 0.43 for solutions 2, 3, 4 at g = 2; 0.47 for (5,1)); the factor 2 fails for solution 4 at g = 2 and is marginal for (5,1) (1.01).

**Where a pointwise estimate fails in the core** (`ptw.py`, `mixed.py`). I also computed a pointwise majorant on all of (0,1], with ψ_x in place of τ. On the plateau, core included, it contracts to 0.2 to 0.5. When the front enters the core it grows by factors above 10⁹. If the exact propagator is used on one interval around the arrival at the center (length 1.5 of H = 3.85 for solution 2; 2.4 of 5.66 for solution 3), the multiplier of the whole is below 0.5. With half that length it is above 1. The exact kernel alone gives multipliers 0.009 and 0.006, against the expected 0.014 and 0.006; the time stepping is of first order. The reason for the failure is the reflection at the center, where the kernel has both signs.

## 6. The hypotheses, one by one

| hypothesis | 2 | 3 | 4 | (3,2) | (5,1) | (6,1) | 5 |
|---|---|---|---|---|---|---|---|
| (J0) | by construction of x_i | same | same | same | same | same | not tested |
| (J1) to (J3) with return, w₀ = 0.02 | 0.26 | 0.23 | 0.10 (g = 2.5) | 0.031 | 0.34 | 0.48 | not tested |
| (J4) | mode, and ψ₁ | same | same | same | same | same | – |
| (J5): rate bound, needed > 1 | 2.83 | 3.01 | 3.15 | 2.54 | 2.28 | 2.24 | – |
| (J6): largest distance of V from the cone, needed > 0.02 | 4.6 | m[V] changes sign | same | same | same | same | – |
| (C1), (C2) | hold; flow used | same | same | same | same | same | – |
| old (H3) for S ≥ 0 | **false** (Theorem A) | **false** | **false** | not excluded | not excluded | not excluded | **false** |

All entries NUMERICAL except the last row for zero drift. The last row uses (H4) at t₀, which is numerical.

**(H2), strict version.** *The zero margin has two sources.* For x < y the condition is β(y)S_b(x) ≥ 0, an exact sign condition: β = 0 for y ≥ y₀, the first zero of S_b, and β ≥ 0 below. It has no margin by construction and needs none. For y < x I measure ε = min(K+βS_b)/(3y/x), 3y/x being the plateau kernel (`strict.py`).
- With λ_A, ε = 0.01 to 0.02 at shift 0.65 for (3,2) and 4 up to C, and for 3 up to x = 0.65; it is 0.00 (positive, rounded) for solution 2 up to 0.5. The minimum lies at the inner end of the grid, where the two terms cancel as x → 0. At shift 1.0 and 1.5 ε rounds to 0.00. So positivity is found and a uniform strict margin is not.
- λ_B violates the condition near the diagonal (ε = −0.1 to −0.3). λ = 0 fails strongly. For (5,1) and (6,1) no tested λ works beyond x = 0.35 with this measure.
- *Decision:* a strict version relative to 3y/x is not available near the center. This no longer matters for the front, since Theorem B does not use (H2).

## 7. Solution 4

`state.py` reads the converged state of the parallel run (residual below 10⁻³ off the nodes) and evolves it on 521 nodes, spacing at most 0.041 in log x for x > 0.2ρ_c. Rates 3.2126, 2.4424, 2.0135, 1.5583, 1.2036, as in LADDER.
- The unchanged test of CORE_REFLECTION with its frozen constants (`hm.log`): **solution 4 passes at widths 0.05, 0.035, and 0.02 at the shifts 0.60, 0.65, and 0.70.** Width 0.012 was not completed for solution 4.
- Solutions 2, 3, (3,2), (5,1), (6,1) pass down to width 0.012.
- So the failure reported earlier came from the background or grid resolution. By Theorem A the pass is a statement at finite width only.

## 8. Controls

**Finite-dimensional systems** (`controls.py`, 22 stored and 6 optimized; computed). Modulo the constant and the shift the largest rate is 0.000 for the 22 and 0.037 for the 6 (defect of the optimized systems). So **(J5) is violated in all 28**: no invariant cone modulo the shift can have growth above rate 1. Second computation, on the sign of the mass response: a response of constant sign over one half period exists in all 28, over two in 4, over three in none. One system shows a solution over six and none over three; this is inconsistent, so it is a tolerance error of the programs. These systems have no radial profile, so (J0) to (J3) are not defined for them.

**K = 1/3.** m[V] is proportional to θ²−ζ², which is positive on (0,1] (computed). The rates modulo the shift are 0, −0.96, −0.96, −1.82. The leading one is the constant, with m = 0, so it gives no comparison function with m > 0. **(J5) fails**, and a cone around V violates (J6).

## 9. Weak points of these proofs

1. **(C1) and (C2) are hypotheses on the flow.** Theorem C has less input from the flow than Theorem 3 of CORE_REFLECTION, and not none.
2. The comparison functions in Section 4 come from the computed mode or from one computed trajectory. They are functions of the background, but no formula is known for an infinite family. For such a family one needs explicit comparison functions, for example from the exact transition and a limiting core profile. This is not done, so **nothing uniform in the period is proved**.
3. The width system was solved with equality by a first-order scheme with linear interpolation. The inequalities were not verified with error bounds, and the defects of the discrete comparison functions were not added.
4. ω was measured at 161 times (linear functional) and at 28 or fewer times (linear programs), at the nodes of one grid. A peak between two times could be missed; its width is about 0.2 in time.
5. Theorem B is proved for smooth perturbations and piecewise smooth x_g. At the times where x_g jumps, the label changes its rule and ψ′ is continuous. I state this and did not write out the approximation argument for data in L^p.
6. In Theorem A, σ̂ = −1 is numerical for each solution. The predicted peak was checked to 1 to 17 %; the direct violation of S ≥ 0 at widths near 10⁻⁶ was not computed.
7. In Theorem C the return of the comparison functions is exact for the mode. For ψ₁ the return defect must be added to w_ρ(t₀+H).
8. The width in the outer region grows by a factor of up to 211 before it falls. This amplification increases from solution 2 to solution 4 at fixed g.
9. One author, no referee, and no interval arithmetic.

## 10. Prior work

Two web searches on 2026-12-31, and the search of CORE_REFLECTION Section 7.
- Christodoulou, math/9901147 (text read in part: introduction and Section 4). His perturbations (4.7) agree with the given data on (−∞,0), so "the corresponding solutions coincide in the interior of C₀⁻". They live outside the past cone. Here all perturbations live inside. No statement of that paper is used in a proof. In the parts read and in a word search I found no linearized mode and no cone.
- Li and Liu, arXiv:1710.02922 (text searched, not read in full). They write that for this system "the mass m governs the whole system and has good monotone properties". This concerns the nonlinear mass and not δm. Not used.
- Christodoulou 1986 (Commun. Math. Phys. 105) could not be opened with the tools. The papers of 1987, 1991, and 1993 were not opened. A monotone class for h there may overlap with CORE_REFLECTION Theorem 1.
- Gundlach, gr-qc/9604019 (abstract): "exactly one growing perturbation mode" of solution 1, numerical. Used as context only.
- Martín-García and Gundlach, gr-qc/9809059 (abstract): "all nonspherical perturbations decay". Not used.
- Comparison by differential inequalities for coupled systems is standard (Müller, Nagumo). **No novelty is claimed.**

## 11. Next steps
1. (C1): the core for the short time in which the zero of θ crosses it. If the core profiles of long-period solutions converge, this is one fixed problem on a bounded region, and a computation with error bounds could settle it.
2. Explicit comparison functions outside the core from the exact transition, with the defects e_χ, e_η, e_ρ bounded by 1−a on the plateau.
3. The growth of the width near x_i for long periods, at x_i chosen with the period.

## 12. Files (`front_passage/`; run with `../.venv/bin/python`)
`state.py` (backgrounds, evolution), `atoms.py`, `atoms2.py` (Theorem A), `hm.py`, `hm.sh` (old test, Section 7), `gauge.py`, `gauge2.py` (labels), `ratio2.py` (equations (2.1) to (2.9), x_i, comparison functions), `linear_core.py` (Sections 4, 5; `lin_*.log`), `enclose.py` (finite width), `testfun.py`, `shiftout.py` ((J6)), `ptw.py`, `mixed.py` (majorant on the whole cone), `strict.py` ((H2)), `controls.py`. `superseded/`: logs with an invalid x_i or with the sign error. `data/`: cached propagators, can be deleted.

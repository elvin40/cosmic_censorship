# Three tools for the core response at long periods: weight, projective metric, quotient by the shift (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. An invariant cone for the linearized half-period map is the one candidate method. It works for single solutions; the step to all long periods has no argument. This file proves no case of either conjecture.

**Result.**
1. **The working hypothesis is wrong in its stated form.** The maximum of the core kernel is not proportional to L = log(1/min ρ_c). It follows 0.069·L² to 5 % for solutions 2 to 7 [NUMERICAL]. The measure dy/y in the core is not the source: the core problem does not contain ρ_c at all (Proposition 1, PROVED).
2. **The quotient by the shift removes the growth of the core kernels.** The maxima 0.33, 0.83, 1.40, 2.16, 3.06, 4.31 (solutions 2 to 7) become 0.77, 0.86, 0.77, 0.70, 0.66, 0.61. With another functional they are 0.27 to 0.44, and level off [NUMERICAL; 6 and 7 are approximate].
3. **The quotient alone does not close the cone.** The front needs another representative than the core. A cone with two representatives closes (Theorem 1, PROVED as a criterion).
4. **The weight x^δ, δ = 1/2, does not stop the growth of the kernels. It removes the logarithm from the quadratic terms outside the core.** With it the cone closes at w₀ = 0.3 for each of solutions 3 to 7. Before, the largest width that closes fell: 0.20, 0.15, 0.10 for solutions 3 to 5.
5. **The projective diameter of the image of the quotient cone of CONE_LONG_PERIOD is finite and decreases:** 0.149, 0.088, 0.073, 0.061, 0.059 for solutions 3 to 7 [NUMERICAL]. Birkhoff's theorem then gives more than the old criterion: a real, simple multiplier with a gap (Theorem 2, PROVED as a criterion). It does not replace the estimates of the flow.
6. **Cycles of cones are not needed for solutions 1, 2, and (2,1).** The cone of CONE_LONG_PERIOD fails there for every number of steps, because the mode is not in it. Another cone, given by one rule, is invariant in one step for all three on two grids.
7. **Uniformity is still open.** The outer estimate loses more for each longer period: its product is 0.044, 0.034, 0.034, 0.059, 0.135 for solutions 3 to 7, while the exact flow gives 0.0046, 0.0025, 0.0016, 0.0010 for solutions 3 to 6.

**Implication:** the growth of the core response was an effect of the label and not of the dynamics. In the quotient the measured contraction and gap of the *exact* map over a whole half period improve with the period, and the core kernels stay bounded. The remaining problem moved from the core to the pointwise estimate outside the core. No statement for all long periods is proved.
**Verdict: good for the method, neutral for the conjecture.**

One author (AI), no second reader. Labels: **PROVED** (argument here, not refereed), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **CITED**. Scripts and logs: `center_tools/`. Notation of CONE_THEOREM. Solution 5 is s5A, s5B (P = 18.685); the old background is not used. **Solutions 6 (t6c, t6s) and 7 (y7) are approximate; their rows show trends only.** T denotes σ_bS_H. "Quotient" means modulo constants and the shift mode V.

---

## 1. Where the growth comes from

> **Proposition 1 [PROVED].** *The core problem (2.1), (2.2) of CONE_THEOREM is unchanged if x, x_i, x_g, and B on the core are multiplied by one constant λ > 0. So its kernels depend on the fields as functions of x/x_i(t), and on ψ\* in the core up to a factor. The number ρ_c does not enter.*
> *Proof.* θ, a, κ solve equations in x∂_x and do not change. B is determined by x∂_x log B = a up to a factor, which is λ. Then D = ∂_t−(B−x)∂_x, aB/x, B/x, V = (B/x)(σ+aθ), and s do not change. (1.2) for m and κ̂ and the equation for k contain only dy/y and quotients of B. A factor of ψ\* cancels in all kernels. ∎

So log(1/ρ_c) can enter only through ψ\*, that is, through its V-component. This excludes "∫τ dy/y over a range of length log(1/ρ_c)" as an explanation: the core is a region of fixed size in x/ρ_c.

**Fits** (`mellin.py`; maxima 0.329, 0.835, 1.403, 2.156, 3.063, 4.313 at L = 2.164, 3.291, 4.450, 5.607, 6.741, 7.861; relative rms error):

| law | solutions 2 to 5 | solutions 2 to 7 |
|---|---|---|
| a L+b | 0.087 | 0.34 |
| c L², c = 0.069 | 0.049 | 0.045 |
| L^p | p = 1.96, 0.041 | p = 1.95, 0.036 |
| e^{qL} | 0.134 | 0.183 |

K/L² = 0.070, 0.077, 0.071, 0.069, 0.067, 0.070. The local slope dK/dL rises from 0.45 to 1.12.
- *The ratio χ\*_i itself* has the peak 0.29, 0.77, 1.26, 1.84, 2.40 (solutions 2 to 6). This is linear in L, with slope 0.42 to 0.50. It is the V-component of the comparison function, as in CONE_LONG_PERIOD.
- *Why two factors* [HEURISTIC]. If Ξ contains b̃V, then δχ_i contains b̃(κ̂_V−χ\*m_V)_i/m\*_i. Here χ\* ~ L is one factor. The response b̃/m\*_i is the second one. I did not derive the exponent 2.

**Mellin transform in log x** (`mellin.py`, `logs/mellin.log`).
- *Kernel of the initial data.* Per unit of dlog y, the kernel of K₀(t₀) tends to 0.123, 0.106, 0.095, 0.088 as y → 0 for solutions 2 to 5. The prediction B(t₀,0)/B_i of (4.3) is 0.126, 0.109, 0.098, 0.092. So its Mellin transform has a simple pole at z = 0. **This is the logarithm log(1/(t−t₀)) of (K1′). It is independent of ρ_c**, and the coefficient falls slowly with the period.
- *Kernel K_ρ at its maximum.* The kernel vanishes at y → 0. The fitted exponents are 1.25, 1.26, 1.45, 1.38 for solutions 4 to 7, so the first pole is to the left of z = −1. For solutions 2 and 3 the fit is unreliable (0.25 and 2.44). There is no pole at z = 0, so no logarithm from dy/y. This agrees with (4.4) of CONE_THEOREM.

## 2. Tool 3: the quotient by the shift

**Definition.** For a state ψ put
> ℓ_t(ψ) = coefficient of N[V] in the least-squares fit of N[ψ] on (0,x_i(t)), weight (x_i/x)²dlog x; ψ̂ = ψ−ℓ_t(ψ)V.

ℓ_t is fixed by the background, bounded on L², and ℓ_t(V) = 1. It is defined where N[V] is not identically 0 on the core. Second choice ℓ^T: least squares of τ on τ[V], weight dx.
ψ̂ solves (1.4) with a label rate k̂, and dℓ_t(ψ̂)/dt = 0 fixes k̂ at x_i as a functional of the core.

**The kernels in the quotient** (`quotker.py`; τ_i given with size m̂\*_i, response κ̂_i/m̂\*_i). Maximum over t of ∫|K_ρ|:

| solution | 2 | 3 | 4 | 5 | 6 (approx.) | 7 (approx.) | (3,2) | (5,1) | (6,1) |
|---|---|---|---|---|---|---|---|---|---|
| old label | 0.329 | 0.835 | 1.403 | 2.156 | 3.06 | 4.31 | 0.417 | 1.78 | 1.02 |
| **ℓ** | 0.769 | 0.864 | 0.767 | 0.703 | 0.660 | 0.613 | 0.148 | 0.127 | 0.100 |
| ℓ^T | 0.265 | 0.376 | 0.383 | 0.420 | 0.434 | 0.439 | 0.156 | 0.150 | 0.119 |

The largest |τ| in the core falls from 2.2, 4.6, 7.9, 12.2, 17.6, 24.9 (old label) to 1.8, 2.1, 2.0, 2.0, 1.9, 1.8 (ℓ). A doubled time resolution changes the entries that I repeated (solutions 2 and 3) by at most 0.005.
- **Answer to the task: yes, the maxima become bounded within the computed range.** The value for solution 2 increases. So the gain is the trend and not the size.
- *Control.* If only the normalization is changed (old label, division by sup|τ\*| in the core), the maxima are 0.19, 0.23, 0.28, 0.31, 0.33, 0.34. So part of the old growth is division by the small number m\*_i while ψ\* carries a large V-component. Both descriptions have the same cause.
- m̂\* > 0 on x ≥ x_i at all times for solutions 2 to 5 with ℓ. With ℓ^T this fails, so ℓ is used below.

**The quotient alone does not close.** With ℓ_t(ψ) = 0 at all times the outer widths grow by 1200, 1900, 2200, 2250 for solutions 2 to 5 (`close.py`, `logs/close_N.log`), and the cone fails at w₀ = 0.05 and 0.02. Reason: V is concentrated at two places, the core and the front. The difference of their labels is ∫(1+a)m dy/y over the plateau, where m varies slowly. This integral is of order L. **So this is the place of the logarithm: the relative delay between core and front.** One representative cannot be small at both places. Between them V is small (minimum over x of |V| relative to the core: 10⁻² to 10⁻³ for solutions 4 and 5).

## 3. A cone on the quotient with two representatives

**Rule** (`two.py`). x_i as before (g = 3).
- *Cone* K_q at t₀: the inequalities of K′ for ψ̂ = ψ−ℓ_{t₀}(ψ)V, with widths w₀ω(x), ω = x^δ on [x_i,1], and the constant bound βw₀ω(x_i) in the core, β = 0.5. K_q is a cone on the quotient.
- *Phase 1*, t₀ ≤ t < t_s: start with ψ′ = ψ̂, label rule k(t,x_g) = 0. x_g is the zero of θ while it exists, otherwise **x_g = (6ρ_c)^{|θ(t,1)|}**. This moves the label from the core to C while the new front enters. The old rule jumps, and this jump caused the width growth 9.6 of solution 5 in CONE_THEOREM (`where.py`), not the core.
- *Change of representative* at t_s, the first time when the zero of θ is at x ≤ x_i.
- *Phase 2*, t_s ≤ t ≤ t₀+H: ℓ_t(ψ̂) = 0.

**Conversion at t_s.** Let ψ′ = gψ′\*+Ξ, b = ℓ(Ξ), b̃ = b/g, μ̄ = exp(∫_{x_i}^x2|θ|w_ρdy/y)−1. A hat is the new representative. Then exactly
> (3.1) (τ−ρ̂\*m)[ψ̂] = m′δρ+(ρ′\*−ρ̂\*)m[Ξ]−b(τ_V−ρ̂\*m_V), m[ψ̂] = gm̂\*+m[Ξ]−bm_V,
> (3.2) ŵ_ρ = [m′\*(1+μ̄)w_ρ+|ρ′\*−ρ̂\*|m′\*μ̄+β̄|τ_V−ρ̂\*m_V|]/[m̂\*−m′\*μ̄−β̄|m_V|] ≥ |δρ̂|,

if the denominator is positive and β̄ ≥ |b̃|. The normalization becomes ĝ = g(1+a₁). Bounds β̄ and ā₁ < 1 of |b̃| and |a₁| come from core kernels, as in (K1′).

> **Theorem 1 [PROVED; uses Lemmas 1, 2, 4 and Propositions 1 to 3 of CONE_THEOREM].** *Let (B1), (B2) hold and N[V] ≢ 0 on the core for t = t₀ and t ∈ [t_s,t₀+H]. Assume (J0) to (J3), and (K1′) with the kernels of the two phases; (3.2) at t_s with a positive denominator and ā₁ < 1; m′\* > 0 and m̂\* > 0 on x ≥ x_i; (K2), (K3) with the weights ω, for ψ̂ at t₀ and t₀+H; and (K4), with the loss of m at C from (3.2) included. Then T maps K_q into K_q, m[ψ̂](1) grows by at least G₀ > e^H in each step, and S_H has a smooth physical eigenvector of rate ≥ log G₀/H.*
> *(K5) is not needed.*
> *Proof.* 1. *Kernels in phase 2.* Write ℓ_t(ψ) = ∫₀^{x_i}λ(t,x)τ[ψ]dx. θ = O(x) and N[V] = O(x²), so λ is bounded and smooth. Insert Dψ̂ = 𝓛₀ψ̂−Vk̂, k̂ = k̂_i+∫_x^{x_i}(1+a)m dy/y, into dℓ_t(ψ̂)/dt = 0. ℓ_t(V) = 1 gives k̂_i = bounded functional of ψ̂ on the core plus a boundary term c(t)τ_i with bounded c. So Steps 1 to 6 of Lemma 4 hold for κ̂_i, with the second projection, which is bounded. For k̂_i they hold with one additional atom at s = t of bounded size.
> 2. *Invariance.* In the proof of Proposition 3 of CONE_THEOREM the atom gives q ≤ C₁ℓεE, as in the case x_g > x_i there, and not a small factor. (5.8) to (5.10) need no more, because C₁ does not depend on C₀. At t_s, (3.1) holds for the enlarged widths too, and (3.2) changes by O(εE). Restart the comparison at t_s with this error. Two phases, so ε → 0 is possible.
> 3. *Growth and eigenvector.* ψ ↦ m[ψ̂](1) is a bounded linear functional on L²/⟨1,V⟩, since ℓ_{t₀} is bounded. So the distance from ℝV is at least δm[ψ̂](1) automatically. The rest is Section 5.4 of CONE_THEOREM. ∎

**Margins** (`two.py`, LAB = 6, TH = 0, SM = 1, t_s as above; δ = 0.5, w₀ = 0.1; defects of the return of ψ₁ included):

| solution (state, time steps) | (K3), needed < 1 | (K2), needed < 1 | rate from (K4), needed > 1 | growth of the width | K_χρ, K_χη, K_ηρ maxima | product without defect, w₀ → 0 |
|---|---|---|---|---|---|---|
| 2 (B, 200; 400) | 0.80; 0.98 | 0.30; 0.34 | 2.77 | 3.6 | 1.48, 0.55, 1.62 | 0.40 |
| 3 (B, 250; 500) | 0.090; 0.094 | 0.16; 0.16 | 3.01 | 1.3; 1.4 | 1.39, 0.36, 1.46 | 0.044; 0.047 |
| 4 (B, 350; 700) | 0.064; 0.066 | 0.12; 0.11 | 3.15 | 1.0 | 1.15, 0.28, 1.20 | 0.034; 0.036 |
| 5 (B, 500; 1000) | 0.058; 0.060 | 0.12; 0.10 | 3.23 | 1.0 | 1.01, 0.29, 0.99 | 0.034; 0.035 |
| 6 (t6c, approx.) | 0.083 | 0.15 | 3.30 | 1.1 | 0.93, 0.26, 0.92 | 0.059 |
| 7 (y7, approx.) | 0.16 | 0.32 | 3.33 | 2.3 | 0.85, 0.25, 0.83 | 0.135 |
| (3,2) | 0.010 | 0.33 | 2.53 | 4.0 | 0.15, 0.35, 0.30 | 0.003 |
| (5,1) | 0.032 | 0.78 | 2.29 | 1.0 | 0.12, 0.20, 0.14 | 0.008 |
| (6,1) | 0.061 | 0.90 | 2.25 | 1.0 | 0.10, 0.21, 0.14 | 0.009 |

Second backgrounds (A, full resolution): (K3) 0.88, 0.095, 0.064, 0.061 and (K2) 0.31, 0.16, 0.11, 0.10 for solutions 2 to 5; (K3) 0.007, 0.032, 0.093 and (K2) 0.15, 0.76, 0.21 for (3,2), (5,1), (6,1). *All kernel maxima now decrease with the period.*
- For solution 2 and the drift solutions the old cone has the better margins. For solution 2 the change at t_s costs a factor 16. The margin of solution 2 is near its limit.
- The value 0.90 for (6,1) is a return defect of ψ₁ (0.88) and differs between the grids (0.21 on A). It can be reduced by one more application of T [HEURISTIC].
- *Choice of t_s.* With the zero of θ at 0.6x_i the growth is 1.00, 1.00, 1.00, 1.02 and the product 0.018, 0.020, 0.038, 0.108 for solutions 3, 5, 6, 7. But then the kernels increase again (0.64, 1.16, 1.28, 1.73). An earlier time, 1.3x_i, gives the products 0.21, 0.10, 0.15, 0.30.

**What fails.** The last column falls from solution 2 to 5 and rises from 5 to 7. In phase 1 the width at the entry of the front and at its arrival in the core is a larger multiple of the minimum before (`where.py`). Two of the three values that show the rise are approximate. **A bound independent of the period is not supported by these numbers.**

## 4. Tool 1: the weight x^δ

> **Proposition 2 [PROVED].** *(i) In the core, let the data satisfy |τ₀(x)| ≤ (x/x_i)^δm_i. Then ‖K₀(t)‖ ≤ C(1+1/δ) for all t ≥ t₀, instead of Cℓ(t), with the C of Lemma 4.*
> *(ii) But no cone with a core bound that tends to 0 as x → 0 is invariant, if a ray from x > x_i reaches the center within H.*
> *(iii) Outside the core write w_ρ = x^δv_ρ, w_χ = x^δv_χ, w_η = x^δv_η. (J1) to (J3) become the same inequalities for v with |θ|w replaced by |θ|x^δv, |κ|w_χ by |κ|x^δv_χ, |P₂|w_η by |P₂|x^δv_η, and the linear changes*
> *Lv_χ ≥ (… −δ)v_χ, Lv_η ≥ (… −δ)v_η, 𝒦v_ρ ≥ (−1+δ(1−x/B)+…)v_ρ.*
> *(iv) If w_ρ ≤ q w₀x^δ then ∫_{x_i}^1|θ|w_ρdy/y ≤ sup|θ|·q w₀/δ. Without weight the bound is sup|θ|·q w₀log(1/x_i).*
> *Proof.* (i) In Step 3 of Lemma 4, |Ξ₀(y)| ≤ M₀(1+∫_0^{x_i}(z/x_i)^δdz/z) = M₀(1+1/δ). (ii) This is Proposition 3 of CORE_RESPONSE: the jump of τ carried by that ray keeps a height c > 0 at positions x → 0. (iii) 𝒦x^δ = −δ(1−x/B)x^δ and Lx^δ = δx^δ. (iv) Integrate. ∎

**The expected effect on the core kernels does not occur [NUMERICAL].**
- Weights normalized at the moving core edge multiply K_ρ(t,ds) by (x_i(s)/x_i(t))^δ. Since x_i decreases before the maximum, the kernel increases. Maxima for δ = 0, 0.25, 0.5, 0.75: solution 2: 0.33, 0.34, 0.34, 0.35; 3: 0.83, 0.95, 1.09, 1.24; 4: 1.40, 1.82, 2.37, 3.11; 5: 2.16, 3.12, 4.56, 6.74; 6: 3.1, 4.9, 7.9, 13; 7: 4.3, 7.5, 13, 25.
- **So no δ stops the growth of the kernels in the old label.** The reason is Section 1: K_ρ has no pole at z = 0.
- The kernel of the initial data behaves as in (i): ∫|k|y^δdy/y at t₀ is 0.59, 0.83, 1.11, 1.42 for δ = 1, 1/2, 1/4, 1/8 (solution 5), and nearly the same for solutions 2 to 7 (0.57 to 0.61 at δ = 1). By (ii) this weight cannot be used inside the core.

**Where the weight helps: outside.** By (iv) it bounds the quadratic terms independently of the length of the plateau.

| solution | 3 | 4 | 5 | 6 (approx.) | 7 (approx.) |
|---|---|---|---|---|---|
| largest w₀ that closes, CONE_THEOREM cone | 0.20 | 0.15 | 0.10 | – | – |
| w₀ = 0.1; 0.3 with δ = 0, cone of Section 3 | yes; no | yes; no | yes; no | no; no | no; no |
| **w₀ = 0.3 with δ = 0.5** | yes | yes | yes | yes | yes |
| w₀ = 0.4 with δ = 0.5 | yes | no | no | no | no |

- *Cost in the rate.* The expected loss δ does not occur in the growth rate. (K4) is a statement at x = 1, where the weight is 1, and the widths near C become smaller. At w₀ = 0.1 the rate bound of solution 5 rises from 2.92 (δ = 0) to 3.23 (δ = 0.5). The cost is δ(1−x/B) in the contraction of v_ρ per unit of −log r. So δ < 1 is needed.
- *Second cost.* The return defect near the core is divided by x_i^δ. For δ = 0.75 and w₀ = 0.05 the defect in (K2) is 0.50 for solution 5 and above 1 for solution 7. δ = 0.25 to 0.5 is suitable.
- With the old label and δ = 0.5 the cone also closes for solutions 2 to 5 (`logs/old_dl.log`), but its kernels grow.

## 5. Tool 2: the projective metric

**The theorem used** [CITED: Eveson and Nussbaum, Math. Proc. Camb. Phil. Soc. 117 (1995), 31–55, Theorem 3.5; and the second paper of the same year, "Applications of the Birkhoff-Hopf theorem to the spectral theory of positive linear operators", Lemma 1.2 and Theorem 2.2; both texts read in these parts]. *Let C be a closed normal cone in a Banach space and T linear with T(C) ⊂ C. Let Δ be the diameter of T(C) in the projective metric d(x,y) = log[M(x/y)M(y/x)], and Δ < ∞, T² ≠ 0 on C. Then T contracts d by η = tanh(Δ/4), it also contracts the oscillation osc(ψ/u) for all ψ comparable to u, and T has exactly one normalized eigenvector u in C with positive eigenvalue. The normalized component of a cone is complete in d if and only if the component is normal.*

**Comparison of the hypotheses with this problem.**
| hypothesis | here |
|---|---|
| Banach space | Y = {ψ : τ[ψ] ∈ L^∞(0,1)} modulo constants, norm sup\|τ\|. S_H is bounded on Y (Lemma 4, Step 3, on [0,1]). C^k spaces are not suitable: the cone does not bound ψ_x |
| closed cone, C ∩ (−C) = 0 | K_q on Y/⟨V⟩ = {ℓ_{t₀}(ψ) = 0} |
| normal | yes: on K_q sup\|τ\| ≤ C m_i, and m_i is a bounded functional that is nonnegative on K_q. So 0 ≤ ψ ≤ φ gives ‖ψ‖ ≤ C m_i[ψ] ≤ C m_i[φ] ≤ C′‖φ‖ |
| finite Δ | to be verified |

> **Theorem 2 [PROVED, with the cited theorem].** *Let the hypotheses of Theorem 1 hold, with the left sides of (K2), (K3) at most q < 1. Then:*
> *(5.1) Δ ≤ 2log[(1+q)/(1−q)]+4∫_{x_i}^1|θ(t₀,x)|w_ρ(t₀+H,x)dx/x < ∞, and the last term is ≤ 4 sup|θ| q w₀/δ.*
> *S_H has a real eigenvalue σ_bλ, λ ≥ G₀, with a smooth eigenvector u, û ∈ K_q. λ is simple modulo V. All other spectrum of S_H on Y/⟨V⟩ lies in |z| ≤ ηλ, η = tanh(Δ/4). For each ψ ∈ K_q, ψ ≠ 0, the directions T^nψ̂ converge to û at the rate η^n.*
> *Proof.* 1. *Diameter.* K_q is given by the functionals F^±_x = w₀ωm∓(τ−ρ\*m) for x ≥ x_i, and G^±_x = βw₀ω_im_i∓(τ−(τ\*/m\*_i)m_i) for x < x_i. On the image, F^±_x lies between (1−q) and (1+q) times w₀ωm(x), and G^±_x between the same multiples of βw₀ω_im_i. For two elements 1, 2 of the image, F_x(1)F_y(2)/(F_x(2)F_y(1)) is at most ((1+q)/(1−q))² times m₁(x)m₂(y)/(m₂(x)m₁(y)). By (1.7) the logarithm of the last factor is ∫_y^x2θ(ρ₁−ρ₂)dz/z, and |ρ₁−ρ₂| ≤ 2w_ρ. The core corresponds to y = x_i. Proposition 2 (iv) gives the last bound.
> 2. *Data in L^∞.* Theorem 1 is proved for smooth data. Let ψ ∈ K_q, ρ−ρ\* = δ(x). Move ψ slightly toward ψ\*, which makes the inequalities strict; mollify δ and the core data, replace τ by (τ\*/m\*_i)m_i for x < 1/n, and correct m_i and ℓ by a small smooth function. This gives smooth ψ_n ∈ K_q, bounded in Y, that converge almost everywhere and in L². The inequalities of the image pass to the limit almost everywhere.
> 3. The cited theorem gives û. The image lies in the interior of K_q since q < 1 and m ≥ cm_i there. So |·|_u is equivalent to the norm of Y/⟨V⟩, osc(·/u) is equivalent to the norm of the quotient by u, and it contracts by ηλ. This gives simplicity and the bound of the other spectrum. λ ≥ G₀ by (K4).
> 4. Tû = λû modulo V, and TV = ±e^{(1−κ_m)H}V with e^{(1−κ_m)H} < λ. So a combination û+cV is an eigenvector on Y ⊂ L². It is smooth by Proposition 2 of CONE_THEOREM. ∎

**What is new against Theorem 1 of CONE_THEOREM:** the multiplier is real, with the sign σ_b; it is simple; there is a gap. The other growing modes are not counted. Solution 2 has three growing modes.

**The diameter for the cone of CONE_LONG_PERIOD** (`hilbert.py`; K̂ with the constants (0, 2.2, −1, 4), shift 1.0, factor 1.7, not changed; one linear program for each ratio of two constraint functionals, about 28 functionals, exact pairs for the 8 worst):

| solution (states) | Δ | η = tanh(Δ/4) | \|z₂/z₁\| (true gap) |
|---|---|---|---|
| 3 (A; B) | 0.147; 0.149 | 0.037 | 0.0061 |
| 4 (B; C) | 0.088; 0.088 | 0.022 | 0.0031 |
| 5 (A; B) | 0.070; 0.073 | 0.018 | 0.0018 |
| 6 (t6s, approx.) | 0.061 | 0.015 | 0.0011 |
| 7 (y7, approx.) | 0.059 | 0.015 | 0.0007 |
| (3,1) (A; B) | 0.131; 0.121 | 0.033; 0.030 | 0.0017 |
| (4,1) (A; B) | 0.054; 0.055 | 0.014 | 0.0026 |
| (5,1) (A; B) | 0.065; 0.064 | 0.016 | 0.0034 |
| (6,1) (A; B) | 0.085; 0.083 | 0.021 | 0.0040 |
| (3,2) (A; B) | 0.0012 | 0.0003 | 0.00004 |

- **Δ is bounded in the computed range and decreases for solutions 3 to 7.** Always η ≥ |z₂/z₁|, as the theorem requires. The sample gives a lower bound of Δ; the triangle inequality gives upper bounds for the sampled functionals: 0.17, 0.13, 0.11, 0.095, 0.092.
- For the cone K_q the bound (5.1) at w₀ = 0.1, δ = 0.5 is 0.68, 0.48, 0.49, 0.63, 1.36 for solutions 3 to 7, and 4.4 for solution 2. So for K_q the bound is not monotone. It has the loss of the outer estimate.

**Which part of the half period contracts?** (`phases.py`: exact linear flow, old label; a full tube at the start of each interval, largest ratio at its end; outer region, then core.)

| solution | plateau, until \|θ(t,1)\| = 0.9 | front between C and core | front in the core | rest | whole half period |
|---|---|---|---|---|---|
| 2 | – | 0.13, 0.43 | 0.27, 1.6 | 0.65, 0.71 | 0.032, 0.031 |
| 3 | 0.53, 0.71 | 0.22, 0.51 | 0.29, 3.0 | 0.76, 0.80 | 0.0098, 0.012 |
| 4 | 0.39, 0.30 | 0.31, 0.62 | 0.40, 4.6 | 0.74, 0.86 | 0.0049, 0.0059 |
| 5 | 0.32, 0.18 | 0.39, 0.68 | 0.49, 6.2 | 0.77, 0.90 | 0.0034, 0.0043 |
| 6 (approx.) | 0.28, 0.12 | 0.45, 0.68 | 0.60, 8.5 | 0.80, 0.93 | 0.0027, 0.0042 |

The plateau contracts more for longer periods. The passage of the front contracts less. The core ratio while the front is in the core exceeds 1 and grows with the period: this is the label effect of Section 2. The whole is smaller than the product of its parts. So a proof by products of separate steps loses the effect that one wants to show.

**Does the metric replace (K1′) to (K3)?** *It repackages them for the cone K_q.* A tube with return ratio q has Δ ≈ 4 artanh q for small widths, and tanh(Δ/4) = q. For K̂ the finite Δ comes from the computed flow, so one still needs an estimate of the flow. The gain is the conclusion (simple real multiplier, gap), and that no ψ\* is needed for K̂. The Gronwall constant e^{𝒜} is not needed for Theorem 2 beyond Lemma 4, but the enclosure of the flow is.

**Cones of positive functions.**
> **Proposition 3 [PROVED].** *Let K₊ be a cone given by N̂ ≥ 0 on [y₁,1], y₁ < 1, without upper bound for N̂, with a smooth element with N̂ > 0 there. Assume θ(t₀,·) ≠ 0 near C. (i) For σ_b = −1, T does not map K₊ into K₊. (ii) For σ_b = +1, if T maps K₊ into K₊, then Δ = ∞. The same holds for T^k (sign σ_b^k).*
> *Proof.* Take a ray from y₀ < 1 near C that is at x₁ ∈ (y₁,1) after kH. Add a peak of N of height M/w and width w at y₀ with the sign allowed in K₊. Its integral is bounded. The singular part of τ is carried with the factor A = exp∫(aB/x)dt > 0, and all other changes are bounded. After multiplication by σ_b^k the peak of N at x₁ has the height σ_b^kA|θ(t₀,x₁)/θ(t₀,y₀)|M/w up to O(1), and the added multiple of V is bounded. For σ_b^k = −1 the sign is wrong. For +1, the ratio of N̂(x₁) to N̂ at another point is unbounded on the image, so Δ = ∞. ∎

*A smoothing step does not exist here:* the singular part is carried by rays for all times, and the rays near C stay near C for any number of steps. So "the cone after one smoothing step" is not available. The remedy is a two-sided bound of N or τ, as in K̂ and K_q.

**Narrow perturbations.** (`attack2.py`, `cycle.py`; NUMERICAL.) *K_q, δ = 0.5, w₀ = 0.1:* the exact flow on all grid data of the cone, single rays and single jumps included, gives the largest ratio 0.023, 0.0046, 0.0025, 0.0016, 0.0010 (outer) and 0.030, 0.013, 0.0066, 0.0037, 0.0023 (core) for solutions 2 to 6; for (3,2), (5,1), (6,1) at most 0.010. A single jump gives at most 0.0045. m > 0 at the end for the worst data. **The cone survives.** *K̂:* a jump of N on one ray is multiplied by at most 2·10⁻⁴ (solution 3), 10⁻⁵ (4), 2·10⁻⁷ (5) relative to the mode, less for 6 and 7, and by at most 2·10⁻³ for the drift solutions (`logs/narrow_long.log`). The smallest margin is 0.2. θ(t₀,·) has no zero in (0,1) in these cases. This matters: see Section 6.

## 6. Cones that return after several steps, and cycles of cones

> **Proposition 4 [PROVED; uses L5].** *(i) Let K_0,…,K_{k−1} be closed convex cones in the quotient, T(K_j) ⊂ K_{j+1}, K_k = K_0. Let f be a bounded functional, f ≥ 0 on K_0, f ≢ 0, and f(T^kψ) ≥ g f(ψ) on K_0 with log g > kH. Then S_H has a smooth physical mode with rate ≥ log g/(kH).*
> *(ii) Such a cycle with given K_0 exists if and only if T^k(K_0) ⊂ K_0. So intermediate cones do not add generality. The same holds for finite unions of convex cones that T permutes.*
> *(iii) If T^kK_0 ⊂ K_0, then K_0+TK_0+…+T^{k−1}K_0 is a convex cone that T maps into itself. It contains no line if one bounded functional is strictly positive on all T^jK_0∖{0}, in a uniform way.*
> *(iv) Let z₁ be a simple dominant eigenvalue of T, real, with left eigenvector ℓ₁. If T^kK_0 ⊂ K_0, K_0 is closed, and ℓ₁ ≢ 0 on K_0, then the eigenvector or its negative is in K_0.*
> *Proof.* (i) f(T^{kn}ψ) ≥ gⁿf(ψ). So the spectral radius of T^k is ≥ g. By L5 for S_H^k there is a smooth eigenvector of S_H^k with |z| ≥ g. The finite-dimensional eigenspace is invariant under S_H, so it contains an eigenvector of S_H. (ii) Take K_{j} = T^jK_0 (closure). A permuted union contains, for each member, a power of T that maps it into itself. (iii) Direct. (iv) T^{kn}ψ/|z₁|^{kn} converges to ±ℓ₁(ψ)u, up to the sign of z₁^{kn}, for ℓ₁(ψ) ≠ 0. ∎

**Test (a): the cone K̂ with its fixed constants** (`cycle.py`, `quot.py mode`). Solution 1 was computed for this test in the same format, three grids: P = 3.445452, κ = 0.386145, rates 2.674, 0.614.
- **It fails for every k.** For solutions 1 and 2 the leading mode is not in K̂ at any of 12 phases (shift 0.2 to 3.5). For solution 2 N̂/JN̂ goes down to −0.2 to −3.9. For solution 1 its lower value is negative at each phase. For (2,1) the upper value is 2.4 to 7.5 against the bound 2.2. By Proposition 4 (iv) no number of steps and no cycle helps. The computed images for k = 1, 2, 3 agree with this.
- *The fixed-label cone* (0, 2.2, −3.5, 5): solution 2 is invariant for k = 1, 2, 3 at shift 1.0. At shift 0.6 it is invariant for k = 2 and 3 and not for k = 1. **So the effect of several steps is real, but the margin there is 1 % and another phase does not need it.** For (2,1) the mode is in the cone at shifts 0.6 and 1.0, but the image contains elements with JN ≤ 0 for k = 1, 2, 3. For solution 1 the mode is not in the cone.
- **For solution 1 every cone with bounds of N fails under narrow perturbations** at the phases tested. θ(t₀,·) has a zero y\* in (0,1). Near y\* a bound of N = 2θτ−am does not bound τ. A jump of τ there with a small jump of N is carried to a point with θ ≠ 0 and gives an unbounded N, for every k. The linear programs do not show this on a coarse grid. So bounds of τ are necessary.

**Test (b): a cone given by a rule** (`cycle2.py`). ψ₁ = T²ψ₀, with ψ₀ from N[ψ₀] = X²/(1+X²), X = x/ρ_c; τ̂ = τ of ψ−G(ψ)V; ℓ₁ = coefficient of τ̂₁ in L²(dx);
> K_ϖ = {|τ̂[ψ]−ℓ₁(ψ)τ̂₁| ≤ ϖ sup|τ̂₁| ℓ₁(ψ) on (0,1]}. One ϖ for all solutions, one phase (shift 1.0).

Largest ratio of the image (needed < ϖ); in parentheses the rate bound on grid C:

| solution | ϖ = 0.1, k = 1: B; C | ϖ = 0.1, k = 2: B; C | ϖ = 0.05, k = 1: B; C | ϖ = 0.05, k = 2: B; C |
|---|---|---|---|---|
| 1 | 0.096; 0.028 (2.60) | 0.0031; 0.0010 (2.64) | **0.094, fails**; 0.014 (2.64) | 0.0030; 0.0006 (2.66) |
| 2 | 0.0077; 0.0046 (2.83) | 0.0001; one program not solved | 0.0075; 0.0021 (2.85) | 0.0001; 0.0001 (2.86) |
| (2,1) | 0.0050; 0.0020 (2.43) | < 10⁻⁴; < 10⁻⁴ (2.50) | 0.0038; 0.0008 (2.50) | < 10⁻⁴; < 10⁻⁴ (2.53) |

- **With ϖ = 0.1 the cone is invariant in one step (k = 1) for all three solutions on the grids B and C.** For solution 1 on B the margin is only 4 %. With k = 2 and ϖ = 0.05 it is invariant for all three on both grids with large room. On grid C also ϖ = 0.2 passes for k = 1. So two steps give more room, and they are not necessary.
- *The coarse grid A fails* in all cases with k = 1, and for solutions 1 and (2,1) also with k = 2. The data are arbitrary values at the nodes, and polynomials through rough data overshoot. The ratios for k = 1 still fall by a factor of 1.7 to 7 from B to C, so the numbers are not converged.
- *Narrow perturbations.* The factor of a jump of τ on one ray relative to the mode is at most 0.064 (solution 1), 8·10⁻⁴ (2), 7·10⁻⁴ ((2,1)) for one step, and at most 2·10⁻³ for two steps. A jump in the cone has height ≤ 2ϖ in units of sup|τ̂₁|. So its image is at most 0.13ϖ, 0.002ϖ, 0.002ϖ. **The cone survives.**
- *Solutions 3 and 5* pass with ϖ = 0.1 for k = 1 at shift 0.6 on grid B (0.0034 and 0.0039). For solution 5 with ϖ = 0.05 the program for k = 1 gives a nonpositive ℓ₁, although the result for the larger cone excludes this. So this entry is an error of the linear program.
- *Phase and width are not free.* At shift 0.6 the rule fails for solution 1 (the zero of θ makes ψ₀ depend on the grid, and T²ψ₀ is not close to the mode). For ϖ ≥ 0.5 ℓ₁ is not positive on the image in most cases.
- *What this shows.* K_ϖ is a neighborhood of a vector that two half periods have moved close to the mode. Near a simple dominant multiplier with a gap, such a cone is always invariant for some k. The content is that one rule works for these three solutions, with k = 1 on the finer grids. It is no evidence for long periods, since ψ₁ uses the full flow over two half periods.

## 7. Controls

- **K = 1/3** (`k13.py`, copied; repeated). Rates 0.667 (shift), 0, −0.99. Growth rate of m\*(1): 0.673, needed > 1: **(K4) fails.** (K3), (K2) fail also (13 and 28). Modulo the shift the largest rate is 0.
- **28 finite-dimensional systems** (`controls_fd.py`, repeated). The largest rate modulo constant and shift is 0.000 for the 22 stored and 0.037 for the 6 optimized systems. **The growth hypothesis fails in all 28**, for each cone, for each k, and with each weight: by Proposition 4 (i) a cone with growth above e^{kH} would give a mode of rate above 1.
- *Theorem 2:* the diameter alone does not exclude the controls. A cone with finite Δ can exist around a vector of rate ≤ 1. Growth is a separate hypothesis and is the one that fails.

## 8. Combined statement for long periods

> **Conditional statement [PROVED as an implication; its hypotheses are OPEN].** *Let constants g, β, w₀, δ ∈ (0,1), q < 1, ε₀ > 0, and P₀ exist such that every zero-drift echoing solution with P ≥ P₀ and P(1−κ_m) bounded satisfies the hypotheses of Theorem 1 with the rule of Section 3, with (K2), (K3) ≤ q and log G₀ ≥ (1+ε₀)H. Then each of these solutions has a real, simple (modulo the shift) growing multiplier of rate ≥ 1+ε₀, with sign −1 for the half-period map. All other multipliers satisfy |z| ≤ η|z₁|, η = tanh(Δ₀/4), Δ₀ = 2log[(1+q)/(1−q)]+4 sup|θ| q w₀/δ, uniformly in P.*

sup|θ| is bounded for each solution; a bound that is uniform in P is part of the hypotheses.

**Which tool is needed.**
| tool | needed? | for what |
|---|---|---|
| quotient, two representatives | yes | bounded core kernels; without it K ~ L² |
| weight x^δ outside the core | yes, for finite w₀ | quadratic terms bounded by w₀/δ in place of w₀L |
| weight in the core | no, and not allowed | Proposition 2 (ii) |
| projective metric | not for existence | simplicity, sign, gap, a uniform formulation |
| several steps | no | more room only |

**What remains unproved.**
1. *Core.* Bounds of K_χρ, K_χη, K_ηρ, and K₀ in the quotient that hold for all long periods. Measured: at most 1.5, 0.6, 1.6, 0.8, with decreasing trend for the first three. By Proposition 1 it is enough to control the fields as functions of x/ρ_c for a bounded time. This would follow from convergence of the core background and Lemma 4 of CORE_RESPONSE. CORE_RESPONSE 6.4 found convergence of the background near t_f, and not yet of B/x half a unit earlier.
2. *Outer region.* A bound of the product of the width. The present majorant loses a factor 9.6, 14, 21, 59 against the exact flow for solutions 3 to 6. **This is now the main obstacle.** Absolute values are taken where the exact flow has cancellations. Candidates: keep the sign of δη across the plateau, or estimate the passage of the front as one operator.
3. *Nondegeneracy.* m′\* > 0 and m̂\* > 0 outside the core, and N[V] ≢ 0 in the core with a lower bound independent of P. The minimum of m\*/m\*(t,1) is 0.59, 0.38, 0.39, 0.21, 0.11, 0.055 for solutions 2 to 7. (J1) to (J3) contain only ratios, so a small value is not a violation, but a proof must handle it.
4. *Return of ψ₁* within qw₀x^δ, and the growth (K4) above e^{(1+ε₀)H}. The measured rate bounds increase, 3.01 to 3.33.
5. *Existence* of solutions with P ≥ P₀, a uniform bound of sup|θ|, and an enclosure for any single solution.
6. *Not needed any more:* a lower bound for the source of the shift along the plateau (CONE_LONG_PERIOD, Section 7). It would prove that the cone K\* fails. It does not enter the quotient.

## 9. Weak points

1. One author, no second reader. Check first: Step 1 of Theorem 1 (atom of the kernel of k̂_i), and Step 2 of Theorem 2 (approximation of L^∞ data).
2. No enclosure. The inequalities are solved with equality.
3. **The rule of Section 3 was found by trial on solutions 2 to 7** (about ten versions of x_g, seven choices of t_s). The A backgrounds, the finer time steps, and the drift solutions were not used for the choice. Solutions 6 and 7 were used, so they are not an independent test here.
4. The law L² rests on six numbers, two of them approximate. It has no derivation.
5. The rise of the product from solution 5 to 7 rests on approximate backgrounds. For solution 7 the return defect (0.24 in (K2)) also contains the error of the background. The product itself is a functional of the background and should be less sensitive; I did not test this.
6. The Mellin exponents of K_ρ are fits on few nodes. Only the absence of a pole at z = 0 is safe, since it follows from (4.4).
7. The diameters are maxima over samples of functionals, so they are lower bounds. The upper bounds are also restricted to sampled functionals.
8. The linear programs for Section 6 are not converged in the grid. Some programs were not solved (entries "nan" in the logs, for solutions 2, 3, and 4 at single values); these cases are not counted as passed.
9. Several quantities were computed at one resolution only: Sections 5 (phases) and the margins of 6 and 7.
10. In the first run for K_q I obtained a wrong (K2) defect, because I interpolated the end of the trajectory linearly. The control against the old margins (0.3239, 0.3135 for solution 2) showed it. All tables use cubic interpolation.
11. The runs of `cycle2.py` at shift 1.4 on grid C, and for solution 5 beyond shift 0.6, were stopped. No statement uses them.
12. The table of `cycle.py` with ψ₁ = Tψ₀ (first run) is superseded by `cycle2.py` for Test (b).

## 10. Prior work

Three web searches and three documents on 2027-01-01.
- **Eveson and Nussbaum 1995, two papers** (author's site, text read in the parts used). Theorem 3.5: contraction constant and oscillation constant equal tanh(Δ/4), for cones in real vector spaces, no topology. Lemma 1.2: completeness of the component is equivalent to its normality; they credit Thompson, and Zabreiko, Krasnosel'skii and Pokornyi. Theorem 2.2: closed normal cone, L linear, Δ(L^m) < ∞, L^{m+1} ≠ 0. *Use here: exactly this statement, with m = 1 and with m = k in Section 6.* Theorem 2.2 does not say that λ is the spectral radius, as the authors note; Theorem 2 above shows it from the interior property.
- **Lemmens and Nussbaum, arXiv:1304.7921** (text read through a page extraction): Theorem 2.9 (Birkhoff) and Theorem 2.11 (eigenvector) agree with the above.
- **Birkhoff 1957, Bushell 1973, Liverani 1995: not opened.** The search returned no text of them. They are named for the history only, and no statement is taken from them. According to the second Eveson-Nussbaum paper, Birkhoff's version is for Banach lattices.
- One search for the projective metric together with critical collapse or self-similar blowup returned nothing on that combination. One search is not sufficient for a statement on novelty, and **no novelty is claimed**. Contraction in the projective metric for transfer operators is standard. The logarithmic delay between core and front was not searched.

## 11. Next steps
1. Repeat Section 3 on a converged solution 6. This decides whether the product rises.
2. Replace the majorant for the passage of the front between C and the core by the exact operator of the plateau, with an error term.
3. Limit of the core background in x/ρ_c on the window [t_f−2,t_f+1], to turn item 1 of Section 8 into one fixed problem.

## 12. Files (`center_tools/`; run with `../.venv/bin/python`, for `cone.py`, `quot.py` with `PYTHONPATH=../cone_long_period`)
- Copies: `base.py`, `state.py` (entries for solutions 6 and 7), `resp.py` (new label rule: environment variables TH, SM), `kern.py`, `margins.py`, `attack.py`, `corelimit.py`, `k13.py`, `cone.py`, `quot.py`, `controls_fd.py`.
- New: `diag.py`, `mellin.py` (Section 1), `quotker.py`, `outer.py`, `close.py` (Section 2), `two.py`, `where.py` (Section 3; `logs/final_*.log`), `hilbert.py`, `phases.py`, `attack2.py` (Section 5), `sol1.py`, `gridc.py`, `cycle.py`, `cycle2.py` (Section 6). `st/`: solution 1 (three grids), grid C for solutions 2 and (2,1).
- `logs/`: all numbers of the tables. `logs/two_*.log`: trials for the rule. `data/`: cache, emptied; the scripts write it again.

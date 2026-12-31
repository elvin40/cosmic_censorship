# The response of the core: a cone theorem with background hypotheses only (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. An invariant cone for the linearized half-period map is the one candidate method. This file proves no case of either conjecture.

**Result.**
1. *(C1) and (C2) of FRONT_PASSAGE are replaced* by inequalities (K1) and (K2) on explicit Volterra kernels of the core (Theorem 1, PROVED). To compute the kernels one solves a linear problem on 0 < x < x_i(t) only. No information on the perturbation outside the core, and none from the leading mode, enters.
2. *The leading mode is removed.* The comparison function is the trajectory of ψ₁ = σ̂S_Hψ₀, with ψ₀ an explicit function of ρ_c. The widths are recomputed around it.
3. *All hypotheses hold numerically* with one set of constants for solutions 2, 3, 4, 5, (3,2), (5,1), and (6,1), on two backgrounds each and on two or three time steps for one of them. The return ratios (needed < 1) are at most 0.34. The rate bounds (needed > 1) are at least 2.25.
4. *The width growth of 210 came mainly from the label of the outgoing cones.* Another label rule reduces it to 1.4 for solution 4. It still grows with the period at fixed constants. For solutions 3 to 5 the contraction compensates almost all of this growth.
5. *One claim of FRONT_PASSAGE is corrected.* (C2) with the weight x/x_i is false for narrow perturbations. A constant weight repairs it.

**Implication:** for each single solution, the existence of a growing mode now follows from finitely many inequalities on the background. A computer-assisted proof could verify them. For an infinite family nothing is proved: (K1), (K2), and the outer inequalities are not derived from the structure of long-period solutions.
**Verdict: good for the method, neutral for the conjecture.**

One author (AI), no second reader. Labels: **PROVED** (argument here, not refereed), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**. Scripts and logs: `core_response/`. `CONE_LONG_PERIOD.md` did not exist during this run. I used the converged states of that run for solution 5 (s5A, s5B).

---

## 1. Setting

Notation of FRONT_PASSAGE: L = x∂_x, 𝒦 = (x/B)D, D = ∂_t−(B−x)∂_x, κ = −ζ, τ = ψ−ψ̄, m = δlog(1+a), κ̂ = δκ, k = −b, ρ = τ/m, χ = κ̂/m, η = k/m, P₂ = θ²−κ², Tθ = xh_x−θ+aθ−κ, V = shift mode. ρ_c(t) is the core radius (CONE_UNIFORM 2.2). A star marks the comparison function. An index i means the value at x = x_i(t).

**Constants and curves (the same for all solutions).**
- x_i(t): the smallest curve with x_i ≥ min(3ρ_c, 0.95) and (J0) ẋ_i ≥ x_i−B(x_i).
- **New label rule:** k(t,x_g) = 0, where x_g is the zero of θ while it is in (0,1), *also inside the core*. Otherwise x_g = min(1, 6ρ_c).
- Core bound β = 0.5, width w₀ = 0.05.

**Cone.** K′ = {ψ′ : m′_i ≥ 0; |τ′−ρ\*m′| ≤ w₀m′ on [x_i,1]; |τ′−(τ\*/m\*_i)m′_i| ≤ βw₀m′_i on (0,x_i)} at t₀, and K = K′+ℝV. The bound in the core is constant in x (Section 5).

**Comparison function.** ψ₀ has N[ψ₀] = X²/(1+X²), X = x/ρ_c(t₀). ψ\* is the trajectory of ψ₁ = σ̂S_Hψ₀ over [t₀,t₀+H], minus c(t)V. Here c follows the label rule, and c(t₀) is the value that returns after H. So ψ\* is a function of the background.

## 2. The core as a boundary-value problem

For ψ in the cone put **g = m_i[ψ′]/m\*_i** and **Ξ = ψ′−gψ\***. Let s = (ẋ_i−x_i+B_i)/x_i ≥ 0, and write δρ, δχ, δη for the deviations from the comparison functions.

> **Lemma 1 [PROVED].** *Ξ solves on 0 < x < x_i(t) the linear problem*
> *(2.1) 𝒦τ[Ξ] = aτ−κ̂+(1+a)θm−(Tθ)k − (x/B)g′τ\*, with regular center;*
> *(2.2) m_i[Ξ] = 0; τ_i[Ξ] = g m\*_i δρ_i where rays enter (s > 0);*
> *(2.3) k_i[Ξ] = g m\*_i δη_i if x_g > x_i, and k[Ξ](x_g) = 0 if x_g ≤ x_i.*
> *Its solution is linear in the data, and exactly*
> *(2.4) δχ_i(t) = ∫K_ρ(t,s)(g(s)/g(t))δρ_i(s)ds+∫K_η(t,s)(g(s)/g(t))δη_i(s)ds+(g(t₀)/g(t))K₀(t)[data in the core at t₀].*
> *For x_g < x_i the same form holds for δη_i(t). The same form holds for τ[Ξ](t,x)/(g m\*_i). The kernels depend on the background in x ≤ x_i, on the curves x_i and x_g, and on ψ\*. Moreover*
> *(2.5) (log g)′ = (B_i/x_i)(−2κ_iδχ_i−P₂δη_i)+2θ_i s δρ_i.*
> *Proof.* ψ′ and ψ\* solve the same linear equations; subtract. (2.2) holds because m_i[Ξ] = m_i[ψ′]−g m\*_i = 0 and τ_i[Ξ] = (ρ−ρ\*)_i m_i[ψ′]. (2.5) is the difference of (2.9) and (2.3) of FRONT_PASSAGE for ψ′ and ψ\*, along x_i(t). By (2.5), g′ is a linear functional of Ξ and of the data gδρ_i and gδη_i. m, κ̂, and k are integrals over (0,x): xBm = ∫₀^x2θτB dy, and Bκ̂ = ∫₀^xB(τ−(1+a)κm)dy/y. In terms of ψ the equation is Dψ = (aB/x)τ−Vk+(B/x)θ(1+a)m, whose coefficients are bounded at the center. On ingoing rays this is a Volterra equation in t with bounded operators on bounded functions. So the solution exists, is unique, and is linear in the data. ∎

- The nonlinearity of the ratios is only in g(s)/g(t). (2.5) bounds this factor by the widths.
- K_ρ(t,·) is a density plus one atom. The atom is the value that arrives at the center at time t. No atom sits at s = t.
- **No sign.** The kernels have both signs (reflection at the center). I use their absolute values. I found no maximum principle in the core and no smallness: the crossing time of the core is of order 1 in t.

## 3. The theorem

Widths w_ρ, w_χ, w_η are functions on x ≥ x_i(t), as in FRONT_PASSAGE Theorem B. Put γ̄ = (B_i/x_i)(2|κ_i|w_χ+|P₂|w_η)_i+2|θ_i|s w_ρ,i and Γ(s,t) = ∫_s^tγ̄.

**Hypotheses.**
- (J0) to (J3) as in FRONT_PASSAGE. In (J2), if x_g < x_i, the value w_η(x_i) from (K1) replaces "w_η(x_g) = 0".
- **(K1)** w_χ(t,x_i) ≥ ∫_{t₀}^t|K_ρ(t,s)|e^{Γ(s,t)}w_ρ(s,x_i)ds+∫_{t₀}^t|K_η(t,s)|e^{Γ(s,t)}w_η(s,x_i)ds+βw₀e^{Γ(t₀,t)}‖K₀(t)‖. For x_g < x_i, w_η(t,x_i) satisfies the same inequality with the kernels of δη_i.
- **(K2)** The same right side, with the kernels of τ[Ξ](t₀+H,x)/(g m\*_i), plus the return defect d_in, is ≤ βw₀ for all x < x_i.
- **(K3)** w_ρ(t₀+H,x)+d_out ≤ w₀ on [x_i,1]. Here d_out = max|ρ\*(t₀+H,·)−ρ\*(t₀,·)| on [x_i,1], with ρ\* multiplied by the sign change of θ. d_in is the same for τ\*/m\*_i on (0,x_i).
- **(K4)** m\* > 0 on x ≥ x_i(t), and log[m\*(t₀+H,1)/m\*(t₀,1)]−∫(2|κ|w_χ+|P₂|w_η)_{x=1}dt ≥ log G₀ with G₀ > e^H.
- **(K5)** m[V] changes sign on [x_i,1], or |ρ_V−ρ\*| > w₀ somewhere there.

> **Theorem 1 [PROVED; input L5].** *If (J0) to (J3) and (K1) to (K5) hold for one t₀, then a smooth physical mode of rate ≥ log G₀/H > 1 exists.*
> *Proof.* (i) *Invariance.* Take a smooth ψ′ ∈ K′ with m′_i > 0. For ε > 0 replace w_ρ by w_ρ+εe^{Ct}, and enlarge w_χ and w_η as (K1), (J1), and (J2) require. Since no kernel has an atom at s = t, ∫e^{Cs}|K|(t,ds) = o(1)e^{Ct} as C → ∞. So w_χ,i, w_η,i (for x_g < x_i), and Γ change by o(1)εe^{Ct}, and by (J1) and (J2) w_χ and w_η change by O(εe^{Ct}). In (J3) the new term on the left is at least cCεe^{Ct}. So (J3) becomes strict for large C and small ε. Let t_\* be the first time with |δρ| = w_ρ at some x ≥ x_i. Before t_\*, (2.4), (2.5), and (K1) give |δχ_i| ≤ w_χ and |δη_i| ≤ w_η, by a continuity argument in t. (J1) and (J2) give the bounds for x > x_i. By (J0) the ingoing ray through the point of equality comes from the outer region. (J3) then gives a contradiction as in Theorem B. Let ε → 0. m′ stays positive by (2.5) and (2.3) of FRONT_PASSAGE. (K2) and (K3) with the triangle inequality give σ̂S_Hψ ∈ K. (ii) *Growth.* By (2.9) of FRONT_PASSAGE at x = 1 and (K4), m′(1) grows by at least G₀ in each step. The start ψ₁ is smooth and lies in K′. (iii) *Quotient.* There is δ > 0 with inf_c‖ψ′−cV‖_{L^p} ≥ δm′(1) on K′. Otherwise ψ′_n ∈ K′ with m′_n(1) = 1 and ψ′_n−c_nV → 0. If c_n has a bounded subsequence, a nonzero multiple of V lies in the L^p-closure of K′. If |c_n| → ∞, divide by |c_n|; then V or −V lies there. The inequalities of K′ pass to the limit almost everywhere, and both cases contradict (K5). (iv) So the spectral radius of S_H on L^p/V is at least G₀, and its rate is above 1 > ρ_p. The shift has rate 1−κ_mean < 1. By L5 the eigenvector is smooth. ∎

**What the hypotheses contain.** (J0) to (J3) are pointwise. (K1) and (K2) are not pointwise: their kernels come from the linear equations on the core. In that sense the flow is still used, but only for x < x_i and without knowledge of a mode. At x_i = 1 the hypotheses would be a statement on the full flow. The reduction has content because x_i is small. The largest x_i is 0.17 for solution 5, 0.27 for solution 4, 0.43 for solution 3, and 0.73 for solution 2. For the drift solutions x_i reaches 0.95 at some times. **There the gain is small.**

> **Lemma 2 (no loss on a plateau) [PROVED].** *Where 2κρ\* ≥ 1, 2θχ\* ≤ 1, P₂ = 0, and Tθ = 0, the linear parts of (J1) and (J3) with equality are the exact linearized equations for (δρ,δχ).* So the widths follow the largest true deviation and the majorant loses nothing.
> *Proof.* Compare with the equations in the proof of Theorem B: the coupling coefficients 1−2θχ\* and 2κρ\*−1 are nonnegative, and δη decouples. ∎

The two sign conditions hold on 67, 82, 87, and 90 % of the region x ≥ x_i (in t and log x) for solutions 2 to 5 [NUMERICAL, `plateau.log`].

## 4. The hypotheses on all stored solutions [NUMERICAL]

`margins.py`, `logs/fin_*.log`. The grid moves with the ingoing rays, so no interpolation of the perturbation is needed. All integrals along rays and in x use the trapezoidal rule (second order). n is the number of time steps. Entries: ratio of the left side to the bound, defect included.

| solution | n | (K3), needed < 1 | (K2), needed < 1 | return defects in them | largest width/w₀ | (K4) rate, needed > 1 | min m\*/m\*(1) | (K3), (K2) with (K1) doubled | closes up to w₀ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 200, 400, 800 | 0.324, 0.336, 0.331 | 0.314, 0.318, 0.313 | 0.22, 0.27 | 1.0 | 2.84 | 1.000 | 0.54, 0.34 | 0.30 |
| 3 | 250, 500, 1000 | 0.104, 0.104, 0.104 | 0.117, 0.114, 0.113 | 0.06, 0.08 | 1.0 | 3.04 | 0.696 | 0.32, 0.16 | 0.20 |
| 4 | 350, 700, 1050 | 0.066, 0.066, 0.066 | 0.053, 0.052, 0.051 | 0.02, 0.03 | 1.4 | 3.14 | 0.388 | 0.65, 0.13 | 0.15 |
| 5 | 500, 1000 | 0.068, 0.068 | 0.035, 0.038 | 0.01, 0.02 | 9.6 | 3.19 | 0.212 | **fails** | 0.10 |
| (3,2) | 200, 400, 800 | 0.002, 0.002, 0.001 | 0.002, 0.002, 0.002 | 0.001, 0.002 | 1.1 | 2.55 | 0.856 | 0.003, 0.002 | 0.50 |
| (5,1) | 200, 400, 800 | 0.130, 0.132, 0.129 | 0.193, 0.196, 0.192 | 0.12, 0.18 | 1.0 | 2.30 | 0.748 | 0.15, 0.20 | 0.50 |
| (6,1) | 200, 400, 800 | 0.166, 0.169, 0.166 | 0.253, 0.257, 0.253 | 0.15, 0.24 | 1.0 | 2.26 | 0.728 | 0.18, 0.26 | 0.50 |

- *Second backgrounds* (A): 0.314, 0.104, 0.066, 0.068, 0.001, 0.129, 0.178 for (K3) and 0.310, 0.114, 0.052, 0.048, 0.002, 0.191, 0.270 for (K2). The rates are the same to 0.01.
- *(J0) to (J2), and (K1):* solved with equality. (J3) is integrated with equality.
- *(K5):* |ρ_V−ρ\*| reaches at least 1.2, against w₀ = 0.05.
- "Closes up to" refers to tested values between 0.03 and 0.5; 0.50 is the largest tested.
- *Solution 5 has the smallest tolerance.* With (K1) doubled it fails at w₀ = 0.05 and passes at w₀ = 0.02 (0.76, 0.15). With 4ρ_c in place of 3ρ_c it passes at w₀ = 0.05 (0.23, 0.07) (`margins_w02.log`, `margins_g4.log`; n = 500).

## 5. Correction to FRONT_PASSAGE

> **Proposition 3 [PROVED].** *Condition (C2) of FRONT_PASSAGE, with the core bound w₀(x/x_i)m_i, fails for data in its cone K.*
> *Proof.* The ray that reaches x = 0 at t₀+H starts at some y₁ in (0,1). If y₁ > x_i, the cone permits a jump of τ of fixed size at y slightly above y₁, smoothed on an arbitrarily small interval. The singular part of τ is carried by the ray with the nonzero factor exp∫(aB/x)dt, which stays bounded because a = O(x²). So at t₀+H τ has a jump of size c > 0 at x, with c bounded below as x → 0. The bound tends to 0. ∎

- For the seven solutions y₁ > x_i holds, because the ray that starts at x_i reaches the center before t₀+H (numerical).
- *Check* (`c2.log`, solution 2, n = 200, 400, 800): with the weight x/x_i the largest ratio is 0.25, 0.31, 0.42. It grows with the resolution and occurs at the first nodes. With the constant weight it is 0.041 in all three cases.
- The earlier numbers for (C2) were limited by the grid. The jump is small (Section 7), so they looked safe.
- *(J6) of FRONT_PASSAGE* must be read for the cone without the quotient, as (K5) here. In the quotient cone V ≡ 0 is always present.

## 6. Dependence on the period

**6.1 Label.** At x_i = 2ρ_c with the old rule, the width of solution 4 grows by 149 (w₀ → 0, β = 0.5). With the central label it grows by 1700. With x_g = 4ρ_c it grows by 8. With x_g = 1, which is the fixed label of C, the cone does not return at x_i = 2.5ρ_c. So x_g is a parameter to be chosen between the core and C. The new rule also improves the positivity of m\*: m\* ≤ 0 occurs only below 1.15, 1.28, 1.37, 1.43ρ_c for solutions 2 to 5 (`pos.log`). The steps 0.13, 0.09, 0.06 decrease, so a constant multiple of ρ_c may be sufficient for all periods [HEURISTIC].

**6.2 Growth and contraction** (`scaling_*.log`, w₀ → 0, x_i = gρ_c, x_g = γρ_c). Growth = largest width/w₀. Product = final width/w₀. Both are without the return defect.

| g, γ | growth: 2, 3, 4, 5 | product: 2, 3, 4, 5 |
|---|---|---|
| 3, 4 | 1.0, 1.1, 6.1, 28 | 0.101, 0.032, 0.030, 0.035 |
| 3, 6 | 1.0, 1.0, 1.0, 6.0 | 0.103, 0.036, 0.032, 0.038 |
| 3, 8 | 1.0, 1.0, 1.0, 1.9 | 0.101, 0.044, 0.040, 0.049 |
| 4, 6 | 1.0, 1.0, 1.0, 4.4 | 0.053, 0.013, 0.011, 0.012 |
| 2.5, 6 | 1.0, 1.0, 1.2, 7.2 | 0.216, 0.080, 0.075, 0.128 |

- At fixed (g,γ) the growth increases by about 4.7 from solution 4 to 5 (g = 3, γ = 4). That is e^{0.84ΔH}. The contraction after the maximum strengthens by 4.0, or e^{−0.75ΔH}. **So the two factors nearly cancel, and the product stays between 0.03 and 0.05 for solutions 3 to 5 at g = 3.** These rates come from one pair of solutions.
- The product rises slightly from 4 to 5 (factor 1.2 at g = 3 and 1.1 at g = 4). I cannot decide whether it is bounded.
- *Decision.* The linear part of the cone method closes with room for all computed periods. The first obstacle is the quadratic terms: the largest admissible w₀ falls as 0.30, 0.20, 0.15, 0.10. It must stay above the return defect of ψ₁, which falls faster: 0.011, 0.003, 0.0012, 0.0007.
- *Choice of x_i and x_g.* x_i = 3ρ_c or 4ρ_c, and γ increasing slowly with the period, for example 4, 6, 8. With γ = 8 the growth at solution 5 is 1.9. Whether such a choice suffices for all periods is **OPEN**.

**6.3 The front.** The loss at the front is bounded in the exact transition. By (3.2) of CORE_REFLECTION a mass wave of U-frequency q is multiplied by a factor T(q), positive for 0.232 < q < 0.866. The modes have q = 0.522, 0.581, 0.615, 0.636, with T = 0.095, 0.085, 0.077, 0.071. If q → 0.75 (CONE_UNIFORM 2.3), then T → 0.038 and the loss stays finite [HEURISTIC].

**6.4 Is there a limiting core?** (`limit.log`, fields as functions of x/ρ_c, time counted from the arrival t_f of the zero of θ at ρ_c.)
- *Background:* yes, near t_f [NUMERICAL]. Largest difference of θ between consecutive solutions (2–3, 3–4, 4–5): 0.28, 0.13, 0.020 at t_f−0.5; 0.014, 0.016, 0.011 at t_f; 0.14, 0.04, 0.013 at t_f+0.5. The slope of log ρ_c at t_f+1 is 0.748, 0.773, 0.786, 0.792.
- *Response:* no convergence yet. B/x at t_f−0.5 still changes by about 10 % between solutions 4 and 5. The core kernel without normalization by ψ\* grows by a factor of 2.1 to 3.8 per solution (`corelimit.log`). The normalized ∫|K_ρ|ds has the maximum 0.33, 0.83, 1.40, 2.15 for solutions 2 to 5, attained near t_f. So **a limiting response operator is not established**, and (K1) is not reduced to one fixed problem.

> **Lemma 4 (error term) [PROVED].** *Let two core problems on the same rescaled region be written in coordinates in which their ingoing rays coincide. Let them have generators 𝓛 and 𝓛+E, with E bounded by ε on bounded functions. Let Λ be the supremum over t of the time integral of the norm of the propagator of the first problem, and Λ_b the norm of its solution operator for the boundary data. If εΛ < 1, the solution operators differ by at most ΛΛ_bε/(1−εΛ).*
> *Proof.* Duhamel's formula and a Neumann series. ∎

The change of coordinates also needs the convergence of B. The lemma applies if the core backgrounds converge on a window that contains the memory of the kernel. By the numbers above this is not yet visible.

## 7. Adversarial test: narrow perturbations

`attack.py` uses the full linear flow on (0,1], and no majorant. The data are *all* grid functions allowed by the cone, including perturbations on a single ray and single jumps.

| solution | sup of \|δρ\|/w₀ at t₀+H, full flow | bound of Theorem 1 | worst data, exact ratio, w₀ = 0.05 | worst single jump | factor of a jump carried by one ray |
|---|---|---|---|---|---|
| 2 | 0.034 | 0.103 | 0.035 | 0.005 | 3·10⁻⁴ |
| 3 | 0.010 | 0.036 | 0.009 | 0.006 | 8·10⁻⁶ |
| 4 | 0.005 | 0.032 | 0.005 | 0.003 | 2·10⁻⁷ |
| 5 | 0.003 | 0.039 | 0.003 | 0.003 | 4·10⁻⁹ |
| (3,2) | 0.0001 | 0.0009 | 0.0001 | below 10⁻⁴ | 6·10⁻⁸ |
| (5,1) | 0.006 | 0.010 | 0.006 | 0.0007 | 2·10⁻⁴ |
| (6,1) | 0.007 | 0.012 | 0.007 | 0.0006 | 2·10⁻⁴ |

- **The cone survives.** m > 0 on x ≥ x_i at all times for the worst data. A jump of ρ has a bounded size, so its width does not matter. The attack of Theorem A needs ψ_x, and no condition on ψ_x is in the cone.
- The full flow is below the bound in every case. This is an independent check of the theorem and of the code.
- The bound exceeds the true value by 1.7 to 11. The factor increases with the period.
- Deviations are measured from the comparison trajectory computed by the same solver. It differs from the element solution by 2·10⁻⁴ to 3·10⁻³ in ρ.

## 8. Controls

**K = 1/3** (`k13.log`). The same construction gives m\*(1) the rate 0.660, close to the shift rate 0.667. **(K4) is violated** (needed > 1). (K3) and (K2) are violated also: the widths return with 14 and 31, and the return defects are 3.1 and 5.6.

**28 stored finite-dimensional systems** (`controls_*.log`, computed again). Modulo the constant and the shift, the largest rate is 0.000 for the 22 and 0.037 for the 6. A cone that satisfies (K2) to (K5) would give a rate above 1. So **(K4) is violated in all 28**, for every cone. They have no radial profile, so (J0) to (J3), (K1), and (K2) are not defined for them.

## 9. The missing inequality for an infinite family [OPEN]

> *There are constants g, β, w₀, P₀, and a rule for x_g, such that the solution of (J1) to (J3) and (K1) with equality satisfies (K2), (K3), and (K4) for every zero-drift echoing solution with P ≥ P₀ and P(1−κ) bounded.*

It is true for solutions 2 to 5 with g = 3, β = 0.5, w₀ = 0.05, γ = 6, with the margins of Section 4. Two parts have no argument: (a) a bound of the core kernels near t_f that does not depend on the period; (b) a bound of the product in 6.2. The measured values are ∫|K_ρ|ds ≤ 2.15 and product ≤ 0.103.

## 10. Weak points of these proofs

1. (K1) and (K2) are hypotheses on kernels, and one obtains the kernels by solving linear equations on the core. They are not pointwise inequalities. ψ₁ is also computed by the linear flow, over one half period.
2. Nothing is verified with error bounds. Solving the inequalities with equality leaves no room for the discretization error. An enclosure would need a small surplus in each of them.
3. The label rule, g, γ, β, and w₀ were chosen after computations on all seven solutions. Only the A backgrounds and the other time steps were not used in the choice. The final values also passed with neighboring constants (6.2).
4. The outer step x_g → 1, when a new zero of θ appears at C, is one time step wide in the code. The proof treats a jump of the label rule as harmless because ψ′ is continuous in t. I did not write out this step for the kernels.
5. In Lemma 1, κ̂_i contains the value of ψ at the center, which is defined for smooth ψ. The iteration in Theorem 1 uses smooth data only, so this is sufficient. For data in L^p I give no pointwise statement.
6. For the drift solutions the core covers up to 95 % of the cone at some times.
7. Solution 5 has a small tolerance, and it is the only indication of the behavior for long periods. No solution 6 was available.
8. In (K4) the sign σ̂ and the gain are numerical for each solution.
9. *An error found during the run.* The first scans used the leading mode as comparison function because of a wrong index. All tables use ψ₁. *A second error:* the first attack compared two different discretizations of ψ\*. Both are corrected.
10. One author, no referee.

## 11. Prior work

Two web searches and seven page requests on 2027-01-01, plus the searches of the earlier files.
- Christodoulou 1986 (Commun. Math. Phys. 105): the page at Project Euclid returned no text. The papers of 1987, 1991, and 1993 did not appear in the search and were not opened. A comparison argument for the core there may overlap with Section 2.
- Christodoulou 1999, math/9901147: abstract page only in this run. No statement is used.
- Li and Liu, arXiv:1710.02922: abstract. A priori estimates give a direct proof of the instability of naked singularities. Not used.
- J. Li, arXiv:2508.07655 (theorems read in the text): Theorem 1.3 gives trapped surfaces after arbitrarily small **interior** perturbations of general singular solutions, absolutely continuous and small in BV. **This is close to the subject.** Those perturbations are not claimed to be smooth, and the statement is not a growing mode of a linearized map. The question of a smooth growing mode is not answered there, as far as I read. It should be read in full. It qualifies the remark in FRONT_PASSAGE that known perturbations live outside the past cone.
- arXiv:2605.16095 (abstract): linearized stability of Christodoulou's self-similar C^{1,α} naked singularities at the regularity of the background. Another background and another regularity. Not used.
- Gundlach, gr-qc/9604019 (abstract): "exactly one growing perturbation mode" of solution 1, numerical. Context only. Martín-García and Gundlach, gr-qc/9809059: as cited in FRONT_PASSAGE, not opened again.
- Comparison for integral and differential inequalities and Neumann series are standard. **No novelty is claimed.**

## 12. Next steps
1. An enclosure of (J0) to (J3) and (K1) to (K5) for one solution. Solution 3 or 4 has the best margins. The remaining input would be an enclosure of the background.
2. Solution 6, to decide the product in 6.2 and the kernel growth in 6.4.
3. Replace absolute values of the kernel near t_f by a two-sided bound that keeps the sign of the reflection.

## 13. Files (`core_response/`; run with `../.venv/bin/python`)
`base.py` (backgrounds, ψ₁), `resp.py` (characteristic grid, label rule, fields), `kern.py` (kernels, widths), `margins.py`, `final.sh` (Section 4), `c2.py` (Section 5), `scan.py`, `pos.py`, `plateau.py`, `limit.py`, `corelimit.py`, `kt.py` (Section 6), `attack.py` (Section 7), `k13.py` (Section 8; the finite systems use `../front_passage/controls.py`). Environment variable `LAB` = γ (`i`: the old rule). `logs/`: all numbers of the tables. `superseded/`: scans with the leading mode, or with the weight x/x_i in the core; none of the tables uses them; the numbers for 2ρ_c in 6.1 are in `logs/label.log`. `data/`: cache, emptied; the scripts write it again.

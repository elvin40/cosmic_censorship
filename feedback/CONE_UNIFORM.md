# One cone for all periodic solutions with a plateau (2026-12-31)

**Link to WCC/SCC.** Weak and strong cosmic censorship for generic smooth data both need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. It is open even in the spherically symmetric Einstein-scalar model. A proof there is the first candidate for a method. This file proves no case of either conjecture.

**Result.** One cone, with four fixed constants and with phase and core radius given by a formula in the background, is mapped strictly into itself by the half-period map for solutions 2, 3, 4, and 5 and for the drift solutions (3,2), (5,1), and (6,1) [NUMERICAL]. The earlier cone failed for 2, 5, and (3,2). For the limit operator of long periods, including reflection at the core, invariance of a cone with growth is proved. For the true operator the proof does not close. Section 5 names the missing inequalities.

**Implication:** the cone method no longer depends on constants fitted to each solution. The lower bound outside the core is now only "N ≥ 0", which is the form that the limit operator gives. One core constant still moves toward its bound from solution 2 to solution 5, so uniformity for all long periods is not established.
**Verdict: good for the method, neutral for the conjecture (no proof).**

One author (AI), one session, no second reader. Scripts and logs: `cone_uniform/`. Labels: **PROVED** (argument here, not refereed), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Notation of OPEN_PROBLEM and THREE_INPUTS: τ = δθ, J = average over (0,x), H = P/2 for zero drift and P for drift, σ = sign of the leading multiplier, L = 2+√3.

---

## 1. The variable

Let **m = δlog(1+a)** at fixed r and fixed label of C, and **N = ∂_x(x m)**. So m = JN, and m at x = 1 is the mass response q. Multiply N by the sign of θ_C.

> **Lemma 1 [PROVED].** *For every background: (i) 2θτ = N + a·JN. (ii) m(x) = (x ḡ)^{-1}∫₀^x 2θτ ḡ dy. (iii) If m(x₁) ≥ 0 and N ≥ 0 on [x₁,1], then θτ ≥ 0 there. (iv) If m(x₁) = 0 and θτ is not identically 0 on (0,x₁), then θτ changes sign in (0,x₁).*
> *Proof.* x∂_x log(1+a) = θ²−a. Its linearization is x m′ + (1+a)m = 2θτ, which is (i). Multiply by ḡ and use (xḡ)′ = g = (1+a)ḡ. This gives (xḡm)′ = 2θτḡ, which is (ii). For (iii), m ≥ 0 on [x₁,1] and a ≥ 0. For (iv) use (ii). ∎

So the sign change of δθ in the core is a consequence of a zero of the mass perturbation m. Where θ has no zero in (0,x₁), δθ itself changes sign.

## 2. The limit operator for long periods

**Setting (from LADDER and MODECOUNT).** On a plateau (a = 1, |θ| = 1), Y = x·m·e^{−t} (up to a constant factor) satisfies Y_UV = ¾Y. Here V = 2 log x on a cone and U = const + 2t. Consecutive plateaus join by the boost (U,V) → (LU, V/L), up to the transition terms of 2.3. C is V = 0. The core acts as a curve V = V_c(U) < 0. On each cone N = 2Y_V·(positive factor).

### 2.1 The operator with reflection
Put y = Y_V. If Y = b(U) on the core curve, the evolution is
> (2.1) **∂_U y(U,V) = ¾[ b(U) + ∫_{V_c(U)}^V y(U,V′)dV′ ], V_c(U) ≤ V ≤ 0.**

The reflection at the core is the boundary term b and the moving lower limit. Total reflection with a change of sign is b = 0.

> **Theorem 1 [PROVED for (2.1)].** *Let V_c be nondecreasing and b ≥ 0. (i) The cone {y ≥ 0} is invariant, and y does not decrease in U at fixed V. (ii) The same holds if ¾ is replaced by any bounded coefficient c(U,V) ≥ 0. (iii) Let b = 0 and U|V_c| = Z²/3. If j_{ν,1} = Z with ν > 0 (j_{ν,1} the first positive zero of J_ν), then the spectral radius of the map over one boost is L^ν. The rate is λ = 1+ν log L/H. So λ > 1 if and only if Z > j_{0,1} = 2.405.*
> *Proof.* (i), (ii): V_c does not decrease, so no new values of V enter. (2.1) is a Volterra equation with nonnegative kernel and source; its Picard series has nonnegative terms.
> (iii): Y = (U/|V|)^{ν/2}J_ν(s), s = √(3U|V|), solves the equation, has weight L^ν, and vanishes at s = Z. Up to a power of U it is s^{−ν}J_ν(s), whose derivative is −s^{−ν}J_{ν+1}(s). This is negative on (0,Z], since j_{ν+1,1} > j_{ν,1}. So y_ν = Y_V is positive and bounded below on [V_c,0]. Each bounded y satisfies |y| ≤ C y_ν. By (i) this bound is preserved, so the spectral radius on bounded functions is at most L^ν. It is attained by y_ν. The factor e^{t} between Y and x·m adds the 1. The function j_{ν,1} increases in ν, so Z > j_{0,1} gives ν > 0. If Z ≤ j_{0,1}, compare with J₀(s), which has weight 1, positive Y_V, and boundary value J₀(Z) ≥ 0. So the spectral radius is at most 1. ∎

*Check* (`limit.py`): the discretized operator has no negative entry. Its spectral radius gives the exponents 0.407, 1.910, 4.17, 7.60, 11.14 for Z = 3, 5, 7.74, 11.67, 15.57. The Bessel values are 0.401, 1.893, 4.13, 7.51, 10.98.
The condition J_ν(Z) = 0 and the curve U|V| = const are from MODECOUNT. The invariant cone and the comparison argument are the additions here.

### 2.2 Where the sign changes, and the scale of the core radius
- *Model.* m = 0 at x_c(t) = exp(−Z²/(6U)). By Lemma 1 (iv) the sign change of δθ is at a smaller radius.
- **Core radius from the background.** Let ρ_c(t) = |u|/(2r_C), u the central proper time to the tip: ρ_c(t) = e^{t}∫_t^∞B(s,0)e^{−s}ds. This uses no perturbation.
- **[NUMERICAL]** (`nodes.py`) On the plateaus of solutions 3, 4, and 5, from time 0.9 after the minimum of ρ_c until the next front, the last zero of δθ is at 0.68 to 1.05 ρ_c and that of m at 0.75 to 1.45 ρ_c. Near and shortly after a front the zeros leave the core (up to x ≈ 0.95).
- **Scaling [HEURISTIC; tested].** With Z = cH, log(1/x_c) = c²H²/(6U) + O(1), and U is proportional to H. So the core radius decreases exponentially: **log(1/x₀) = c²H²/(6U(t₀)) + O(1)**, about 0.65H for c = 2.06. Measured with 1.35ρ_c, Z/H is 2.07 to 2.13 for solutions 2 to 4 over the first 60 % of the half period after the minimum, and 1.95 to 2.00 for solution 5. Measured slope of log(1/x₀) in H: 0.60 (2→3), 0.62 (3→4), 0.39 (4→5).
- The step 4→5 does not follow the law. The background of solution 5 has a residual that does not vanish. This may be the reason; it is not proved.
- **The earlier radii are explained.** x₀ = 0.15 (solution 3) and 0.05 (solution 4) are both 2.7ρ_c at their phases.
- **The earlier constants cannot be uniform [HEURISTIC].** At C the logarithmic slope of Y tends to 3U/(2ν). With c = 2.06 this is about 0.8 at a fixed time after the minimum of ρ_c. A cone τ ≥ 1.07Jτ then excludes the mode for long periods.

### 2.3 The transition
- For the variable Z̃ of MODECOUNT (3.1), the exact transition has the coefficient ¼(2+⅓sech²) > 0. So Theorem 1 (ii) applies to Z̃ at a single transition.
- **The mass wave can change sign [algebra PROVED by `front.py`].** For a wave with exponent m₀ along the front, the ratio of δμ to the gauge-invariant variable D is multiplied by **−(2m₀−3)/(2m₀+3)**. This agrees with MODECOUNT 7.1. So δμ keeps its sign only if m₀ < 3/2, that is, for U-frequencies in (0.232, 0.866).
- The leading mode has the frequency ν/U at the front on C. With the measured rates it is 0.52, 0.58, 0.61, and 0.60 for solutions 2 to 5. For c = 2.06 the limit is 0.75. All lie in the window. This agrees with the sign of q, which does not change for the mode in any computed case of Section 3.
- So positivity of N is not preserved through a transition for all data, and Theorem 1 does not transfer directly.

## 3. The cone

> **Definition.** t₀ = argmin ρ_c + 0.9, x₀ = 1.7ρ_c(t₀), e = JN(x₀).
> **K\* = { 0 ≤ N ≤ 2.2·JN for x ≥ x₀ ; −3.5(x/x₀)e ≤ N ≤ 5(x/x₀)e for x < x₀ }.**

> **Criterion [PROVED; input L5].** *If σS maps K\* into K\* and q(σSψ) ≥ g·q(ψ) on K\* with log g/H > max(ρ_p,1), then a smooth physical mode of rate ≥ log g/H exists.* The proof is that of THREE_INPUTS 3.2, with q in place of ∫τ. The functional q is bounded on L^p and nonnegative on K\*. ∎

**Test** (`imgN.py`). For each constraint, a linear-fractional program gives the exact range of the image over K\*. The image is tested at the nodes and at all midpoints. The cone is constrained at the nodes only, which makes the domain larger. So the restriction to nodes in THREE_INPUTS is removed within the discrete space.

| solution (grids) | x₀ | min N/JN (bound 0) | max N/JN (2.2) | lower core (−3.5) | upper core (5) | rate ≥ | true rate |
|---|---|---|---|---|---|---|---|
| 2 (two) | 0.282 | 0.365 | 1.89; 1.93 | −0.22; −0.23 | 3.26; 3.28 | 2.23 | 2.877 |
| 3 (two) | 0.094 | 0.99 | 1.70; 1.71 | −0.78; −0.74 | 3.28; 3.29 | 2.56 | 3.092 |
| 4 (two) | 0.030 | 1.02 | 1.58; 1.65 | −2.18; −2.07 | 3.54; 3.55 | 2.67 | 3.213 |
| 5 (one; background not resolved) | 0.0145 | 1.00 | 1.70 | −2.93 | 4.25 | 2.65 | 3.15 |
| (3,2) (one) | 0.240 | 1.07 | 1.73 | −0.47 | 3.04 | 2.30 | 2.558 |
| (5,1) (one) | 0.476 | 0.88 | 1.58 | −0.14 | 2.83 | 1.97 | 2.316 |
| (6,1) (one) | 0.446 | 0.89 | 1.55 | −0.13 | 2.81 | 1.96 | 2.275 |
| 1 (one) | 0.655 | – | – | – | – | **not invariant** | 2.674 |

- **All seven solutions with a plateau pass [NUMERICAL].** The smallest relative distance to a bound is 12 % (upper outer bound, solution 2, second grid). For solution 5 it is 15 %.
- *Robustness* (`k1/`). Phase shifts 0.9 and 1.0 with radius factors 1.6, 1.7, and 1.8 give 60 cases. One fails (solution 2, second grid, 1.0 and 1.6: 2.22 against 2.2). At shift 0.8 solutions 4 and 5 fail at the lower core bound.
- *A second set of constants* (0, 3, −7, 5.7) with factor 1.5 passes for all seven solutions at the four shifts 0.8 to 1.1 (`k2/`). With factor 1.6 it fails for solutions 4 and 5.
- *Response through the transition* (`qpos.log`). For every element of K\* the response q keeps the sign of the mode during the whole next half period, in all seven cases.
- Solution 1 has no plateau (κ = 0.386), and the leading mode is not in a cone of this type. This is outside the claim.
- (2,1), (3,1), and (4,1) were not tested: the common loader has no background for them.

**Selection, stated openly.**
1. The form of the cone and the constants were chosen after the modes of solutions 2 to 5 were known. "No choice after seeing the mode" holds for t₀ and x₀ within one formula, not for the numbers 0.9, 1.7, 2.2, 3.5, and 5.
2. The three drift solutions, the second grids, and the midpoints were not used in the choice. They are the independent part of the test.
3. Near a simple dominant real multiplier with a gap, some cone is always invariant after enough periods. The content is one cone, one half period, and one formula.
4. *Rejected versions* (`rejected/`): the cone of THREE_INPUTS with formula radius fails for 2 and 5; wider constants in τ fail for all solutions; core bounds that do not vanish at x = 0 fail for all four solutions in the variable N.

**Why the variable N works [NUMERICAL]** (`left.log`). The left eigenvector ℓ, as a density in N, has one sign on 0.5 ≤ x/ρ_c ≤ 4 for solutions 2 to 5 at the shifts 0.5 and 0.9, except for solution 2, where it changes sign between 2.4 and 4ρ_c. Outside, the opposite sign occurs with relative size up to 2 % (solution 2) and 5·10⁻⁵ (solution 5, shift 0.5). So a perturbation with N ≥ 0 has ℓ > 0 up to a small outer correction.

## 4. Is it uniform? The trend

Leading mode in the units of K\*, at factor 1.6 (`crit.log`):

| solution | lower core value | critical lower bound | upper core value | critical upper bound | outer maximum | critical outer bound |
|---|---|---|---|---|---|---|
| 2 | −0.20 | below −40 | 3.20 | 7.8 | 2.06 | 6.2 |
| 3 | −0.74 | below −40 | 3.22 | 7.8 | 1.97 | 6.9 |
| 4 | −2.05 | −16.9 | 3.46 | 7.1 | 1.75 | 7.0 |
| 5 | −2.81 | −18.4 | 4.16 | 7.1 | 1.84 | 4.7 |

"Critical" is the value at which ℓ > 0 fails on the cone if the other constants stay fixed. ℓ > 0 is necessary for invariance.
- A gap exists for each constant: 1.7 or more for the upper core bound, 2.5 or more for the outer bound, and 6 or more for the lower core bound. The gaps are smaller for a larger core: at factor 1.8 and solution 5 they are 1.2 (upper core), 1.36 (lower core), and 3.1 (outer).
- **The lower core value increases in size with the period, and four values do not show a limit.** If it has no limit, K\* fails for a larger period. This is the main numerical doubt about uniformity. The last value uses an unresolved background.

> **Conjecture [OPEN].** *Constants (0, M, −α, β), a shift, a factor, and P₀ exist such that K\* of this form is strictly invariant with rate above 1 for every zero-drift echoing solution with P ≥ P₀ and P(1−κ) bounded.* Then N₁ ≥ 1 for all of these.

## 5. Status of the proof

**What is available.** Lemma 1, the criterion, and Theorem 1. By them, positivity outside the core holds on a plateau with reflection b ≥ 0, for the limit operator.

**What is missing.** Let ψ be in K\* and ψ₁ = σSψ. L1 to L5 give none of the following:
1. **Background.** Each solution with P ≥ P₀ and P(1−κ) bounded is close, in a norm that controls K\*, to a chain of plateaus and exact transitions outside xρ_c^{-1} = O(1), and its core profile converges at the phase t₀. (H1) to (H3) of LADDER 5 are the outer part. OPEN.
2. **Transition.** *N[ψ₁] ≥ 0 for x ≥ x₀.* By 2.3 the mass wave changes sign for frequencies outside (0.232, 0.866). One needs an upper bound for that part of ψ relative to the part inside. Numerical margin: N[ψ₁] ≥ 0.365·JN for solution 2 and ≥ 0.87·JN for the others. This inequality has the largest margin.
3. **Core reflection.** *−3.5(x/x₀)e₁ ≤ N[ψ₁] ≤ 5(x/x₀)e₁ for x < x₀, and N[ψ₁] ≤ 2.2JN[ψ₁] near x₀.* **This is the first inequality without any argument.** The core background is not near an explicit state, and it has no small parameter that I found. Smallest margins: 15 % (upper core, solution 5), 16 % (lower core, solution 5), 12 % (outer upper bound, solution 2).
4. **Gain.** q(ψ₁) ≥ g·q(ψ) with log g > H. Margin: the rate bound is at least 1.96 against the needed 1.

> **Conditional statement [PROVED, immediate from the criterion].** *If inequalities 2 to 4 hold with constants independent of the solution for all P ≥ P₀, then N₁ ≥ 1 for all these solutions.* This only restates the task as four inequalities. It is not a reduction to known facts.

So task 3 is **not** solved. The present gain is that the outer part has a proved model and that the core part is reduced to bounds on one function on 0 < x < 1.7ρ_c.

## 6. Controls

**Four-dimensional periodic systems** (all laws, no growing physical mode).
- *Rate condition.* The criterion with rate above 1 cannot hold: it would give an eigenvalue of rate above 1, and the largest rate there is the shift, 1−κ < 1. A cone around the shift that is invariant at one phase does exist when the shift is a simple dominant multiplier. Its growth is 1−κ. So invariance alone proves nothing, and the growth or the next property is necessary.
- *Response through the transition.* For ψ in K\*, σ^j q(t₀+s+jH) > 0 for all s and j.

> **Proposition 2 [PROVED; inputs L3, L4].** *Consider a system of PERIODIC_INDEX 2.1 with zero drift whose fourth multiplier has modulus below 1. If σ^j q(t+jH) ≥ 0 for all t in [0,H] and j ≥ 0, with σ = −1, then the components of ψ along the shift and along h′ are zero, and q decays exponentially. If the fourth multiplier is positive, then q ≡ 0.*
> *Proof.* The shift response is e^{(1−κ)t} times a periodic function with the sign of f = θ²−ζ² up to the alternation, and f takes both signs. If the shift component is not zero, it dominates and q violates the condition. So it is zero. The response of h′ is (log(1+a))′, which has mean zero and takes both signs if a is not constant. So this component is zero. Constants have q = 0. The rest decays. If its multiplier is positive, its response does not alternate, so the condition forces q ≡ 0. ∎

- **Numerical check** (`controls4.log`). In the 28 stored systems (22 and 6), at 24 phases each, a perturbation with a correctly signed response exists over one half period in all 28, over two in 4, and over three or six in none.
- The six optimized systems have small defects: the computed rate of h′ is up to 0.037 instead of 0.
- **So the method is not refuted.** The excluding property is: *the mass response keeps its sign, for a whole invariant cone, across the sign change of θ.* The systems have no radial profile, so N ≥ 0 has no direct analog there. The comparison uses only q.

**K = 1/3.** N₁ = 0, so no cone can satisfy the criterion. Here ρ_c = 0.943 is constant, and 1.7ρ_c > 1, so K\* does not exist: there is no region between core and C. With the smaller factors 0.6, 0.8, and 1.0 the cone is not invariant after 1, 2, and 4 steps of length 1.72; the response is negative for some element (gain −0.49 to −0.82) (`k13.log`).

## 7. Prior work

Searched on 2026-12-31: six web queries (critical collapse with positive operators, invariant cones, and Krein-Rutman arguments; rigorous instability of discretely self-similar solutions; Wyman's solution and higher echoing solutions; Floquet theory for characteristic problems with moving boundary).
- Reiterer and Trubowitz, arXiv:1203.3766: existence of Choptuik's spacetime. The text says "We do not study perturbations." Checked in the paper.
- Gundlach, gr-qc/9604019: one growing mode, λ₁ = −2.674 ± 0.009, found numerically. The rate agrees with solution 1. The part read (extraction by a tool) has no positivity argument.
- Martín-García and Gundlach, gr-qc/0304070 and gr-qc/9809059: seen in search results only; not used.
- The plateau state, its exponents, and the count 2n−1 are credited as in LADDER 3.4 and MODECOUNT 2.
- General Krein-Rutman theory (for example arXiv:1606.04377, 1803.02060) is known; it is not used. The proofs here need only comparison and L5.
- I found no cone argument for critical collapse. This search is short, and **I claim no novelty.**

## 8. Limits
- No enclosure and no referee. Linear programs in double precision; the gains for solutions 4 and 5 are 0.02 and 0.01 relative to the leading multiplier.
- Solution 5 is provisional. The drift solutions were tested on one grid each.
- Theorem 1 concerns the limit operator, whose derivation from the field equations is formal (MODECOUNT 3).
- *Next steps:* a converged solution 5 and a solution 6, to decide the trend of Section 4; then the core problem of 5.3 on an explicit family of core backgrounds.

## 9. Files (`cone_uniform/`; run with `../.venv/bin/python`)
`nodes.py` (zeros of the mode, ρ_c), `img.py` (image range, variable τ), `imgN.py` (image range, variable N), `left.py` (left eigenvector), `env.py`, `sens.py`, `crit.py` (choice and range of the constants), `qpos.py` (response through the transition), `limit.py` (limit operator, scaling), `front.py` (transition factor), `controls4.py`, `k13.py` (controls), `runall.sh`. Logs: same names; `k1/` is K\*, `k2/` the second set, `rejected/` the versions that fail. `env.py` writes a cache `cases.pkl`, which was deleted.

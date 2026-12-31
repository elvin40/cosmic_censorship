# The interior field equation of the background and the invariant cone (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. In the spherically symmetric Einstein-scalar model, two reviewed criteria reduce it, for a given limit set, to hypothesis (H1): a strictly invariant cone field for the linearized flow over the limit set. (H1) is the single hard step. It must use the field equations of the background in the interior.

**Result.** (H1) is **not** proved for any background with a zero of θ in the past cone.
1. *Two-sided comparison with the exact solutions is excluded* (Theorem 1, PROVED HERE). If all ratios to finitely many exact solutions of rate ≤ 1 stayed bounded, no rate above 1 could exist. The exact solutions can serve only as lower bounds.
2. *The failing line is local* (Theorem 2, PROVED HERE). The equation of the ratio has no zeroth-order term, but its memory kernel has the sign of (1+a)θ²−a = (1+a)(θ²−2m/r) next to the diagonal. This does not depend on the exact solution. At each zero of θ it equals −a < 0. So the maximum principle for the ratio of ∂_xδh fails at every time of the passage, for every combination of exact solutions.
3. *Where the interior equation enters* (Lemma 3, PROVED HERE). It enters the cone equations through the propagation law of the mass perturbation, and through the freedom of the label. For a loop that does not solve the equation, both have explicit defects. The defect of the mass law is as large as the term that gives the contraction.
4. *A correction to the controls* (NUMERICAL). The loop of DOMINATION 2.4, row 4, has rate 0.74 with the label fixed at C, but **2.58 with the label fixed at the center**. So that control depended on the label. I found another loop with largest rates 0.62 and 0.93 in the two labels. The conclusion of the control survives.
5. *(H1) and (H2) are proved for one class of backgrounds* (Theorem 4, PROVED HERE), defined by one inequality k ≥ c₀xw on an explicit kernel. The exact change of the singular time gives the lower bound of the growth. The class contains K = 1/3 (NUMERICAL, closed-form background). **It contains no zero-drift echoing solution, and none of the seven other stored solutions tested.** It has no zero of θ.
6. *Finitely many linearized monotone quantities never give (H1)* (Proposition 5, PROVED HERE).

**Implication:** the exact solutions explain rate 1 and exclude the stable case, but they do not produce the cone during the passage. The next attempt must use bounds that are not one-sided and not relative to exact solutions. The class of item 5 is on the stable side, or on the trapped side, of the problem.
**Verdict: bad for the proposed route (it is excluded for a uniform reason); neutral for WCC and SCC; good for the location of the interior equation and for the controls.**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `cone_from_equation/`.
[D] DOMINATION, [RD] REVIEW_DOMINATION, [CT] CONE_THEOREM, [CR] CORE_REFLECTION, [CC] CENTER_TOOLS, [FP] FRONT_PASSAGE.

---

## 1. The exact solutions and the equation of p

Notation of [CT]: x = r/r_C, t = −log r_C, h, θ, σ = xh_x, a, B, κ, μ = 2m/r = a/(1+a); ψ = δh, τ = ψ−ψ̄, m = δlog(1+a), V = (B/x)(σ+aθ), D = ∂_t−(B−x)∂_x. Put p = ψ_x.

**Label.** "Label of C" means b(t,1) = 0. "Label of the center" means b(t,0) = 0. The second one is the perturbation at fixed central proper time and fixed r, since du/dt = 2e^{−t}B(t,0) is then not perturbed. The two generators differ by V⊗M, M[ψ] = ∫₀¹(1+a)m dy/y ([CR] 2.1).

**Exact solutions, label of the center.** Let ρ_c = |u|/(2r_C) = e^t∫_t^∞B(s,0)e^{−s}ds.
> E₁ = e^t V/B(t,0) (change of the singular time, rate 1), E₂ = xh_x−ρ_cV/B(t,0) (change of the unit of length, rate 0).

E₁ is ∂_uh at fixed r up to a constant. E₂ is (u−u_\*)∂_uh+r∂_rh. Both exist because the background solves h_t = (B−x)h_x+(aB/x)θ. *Check:* on solution 1 the generator has the rates 1.000 and −0.002 in this label (`loops_c.log`). The direct residual of E₁, E₂ is 0.06 in the maximum norm on the finer grid and falls by a factor of about 15 to 25 from the coarser one (`twoexact.log`). It is not small, so the rates are the stronger check.
*(CONE_THEOREM Section 2 prints a factor ½ in ρ_c. The scripts do not have it.)*

**Equation of p.** From [CR] (1.1) with b = ∫₀^x(1+a)m dy/y:
> (1.1) Dp = (2aB/x−1)p+(B/x²)∫₀^x k(t,x,w)p(w)dw,
> k = (w/x)·3[(1+a)θ²−a]+(1+a)(2σ−3θ+θ³)m_w(x)+Q M_w(x), Q = (x²/B)V_x,
> m_w(x) = (w/(xB(x)))∫_w^x2θB ds/s, M_w(x) = ∫_w^x(1+a)m_w(y)dy/y.

*Check* (`kcheck.py`): the memory term agrees with the full Jacobian to 4·10⁻⁴ to 2·10⁻² at five phases of solution 1. Near a regular center, with g = h_x(t,0), k = g²(xw−w²/2)+higher order. **So the reflection at the center does not have the wrong sign in this variable and label**, whatever the sign of θ. In the variables ψ and τ it has.

---

## 2. Ratios to exact solutions

> **Theorem 1 [PROVED HERE].** *Let 𝒬 be a linear map from perturbations to functions on (0,1], and let e₁,…,e_n be exact solutions with |𝒬e_i(t)| ≤ Ce^t. Suppose that for each ψ in a dense set (a closed set for sup|𝒬ψ|) the bound |𝒬ψ| ≤ MΣ|𝒬e_i| at t₀ implies |𝒬ψ| ≤ C′MΣ|𝒬e_i| at all later times. Then sup|𝒬ψ(t)| ≤ C″Me^t for these ψ. So if a mode of rate λ > 1 satisfies the bound at t₀ for some M, the hypothesis is false.*
> *Moreover, under (H1) on a compact S with growth above rate 1, no combination of exact solutions of rate ≤ 1 lies in ±𝒞.*
> *Proof.* The first part is the inequality itself. The second part: by [RD] Lemma 1 (ii), (iii) each nonzero element of ±𝒞 grows like the leading direction. ∎

*Meaning.* A two-sided bound relative to exact solutions, preserved by a maximum principle, proves stability up to rate 1. It cannot be a part of an instability proof. The Sturm and Perron arguments use an exact solution differently: a positive operator with a *sign-changing* exact solution has a larger rate. That argument needs a cone from another source (Section 4).

**The maximum principle.** Let e = ∂_xE for an exact solution E (label of the center), and q = p/e where e ≠ 0. Then exactly
> (2.1) Dq = (B/x²)∫₀^x k(t,x,w)[e(w)/e(x)]·[q(w)−q(x)]dw (on an interval where e has no zero; otherwise the terms with e(w) are kept in the form p(w)/e(x)−q(x)e(w)/e(x)).

> **Theorem 2 [PROVED HERE].** *(i) (2.1) satisfies a maximum principle on (0,x₁] only if k(t,x,w)e(w)/e(x) ≥ 0 for w < x ≤ x₁. (ii) If (1+a)θ² < a, that is θ² < 2m/r, at (t,x), it fails there for every exact E with e(t,x) ≠ 0. (iii) Each zero of θ in (0,1] is such a point, if the background is not flat near the center. If e(t,x) = 0, the ratio is not defined there.*
> *Proof.* (i), (ii): k(t,x,w)e(w)/e(x) → 3[(1+a)θ²−a] < 0 for w → x−. Take q = q(x) except for a negative bump just inside x. Then q has its maximum at x and Dq(x) > 0. (iii) x∂_xlog(1+a) = θ²−a and θ ≢ 0 near 0 give a > 0 for x > 0. At θ = 0 the value is −3a. ∎

- **This is the exact failing line of the proposed route.** The nonlocal effect of a perturbation on the zone θ² < 2m/r has the sign opposite to the transported part. The interior equation does not enter this sign: k uses one outgoing cone only.
- *Limit of the statement.* It holds for the variable p. For S = 2θp+λN the diagonal value changes with λ. For zero drift with negative multiplier no λ ≥ 0 gives an invariant one-sided cone ([FP] Theorem A).

**Zeros of the exact solutions [NUMERICAL]** (`exact.log`, 70 phases per solution).

| solution | sign changes of V; of V_x | of h_t; of h_tx | share of phases with a zero of θ; with θ² < 2m/r somewhere | first x with k < 0 for some w, median in units of ρ_c | phases with k ≥ 0 up to C |
|---|---|---|---|---|---|
| 2 | 0–1; 2–5 | 0–1; 2–4 | 0.59; 0.86 | 0.92 | none |
| 3 | 0–1; 2–5 | 0–1; 2–6 | 0.47; 0.66 | 0.93 | none |
| 4 | 0–3; 2–7 | 0–1; 2–6 | 0.39; 0.54 | 0.91 | none |
| 5 (s5B) | 0–1; 2–7 | 0–1; 2–6 | 0.36; 0.47 | 0.89 | none |
| (3,2) | 0–4; 2–6 | 0–2; 2–6 | 0.46; 0.57 | 0.95 | none |
| (5,1) | 0–2; 2–6 | 0–2; 2–6 | 0.36; 0.50 | 0.92 | none |
| (6,1) | 0–2; 2–6 | 0–2; 2–5 | 0.33; 0.46 | 0.94 | none |

- No combination h_tx−cV_x has one sign on (0,1] at any tested phase of any of the seven solutions. The mode (modulo V) is monotone in x at 0 to 46 % of the phases.
- *The zeros do not cover the passage.* Put w = |𝒬E₁|/max+|𝒬E₂|/max. For 𝒬 = τ (divided by min(1,x/ρ_c)) its minimum is 1.5·10⁻⁴, 5·10⁻⁵, 4·10⁻⁶, 4·10⁻⁶ for solutions 2 to 5, at x/ρ_c = 6, 10, 56, 143. Both exact solutions are nearly 0 at the same place, the plateau between core and front. This agrees with [CC] Section 2 (V is small there).

**Where the ratio of the leading mode grows [NUMERICAL]** (`twoexact.log`). Entry: growth of log sup|τ^mode|/(|τ[E₁]|+|τ[E₂]|), E₁ taken without e^t and one unit of rate subtracted. The total must be (λ−1)H, and it is.

| solution | no zero of θ | zero outside 2.5ρ_c | zero inside 2.5ρ_c | total |
|---|---|---|---|---|
| 2 | 0.63 (time 1.50) | 2.51 (0.71) | 4.08 (1.64) | 7.22 |
| 3 | 3.46 (2.94) | 0.97 (1.25) | 7.42 (1.47) | 11.85 |
| 4 | 9.08 (4.50) | −0.14 (1.61) | 7.67 (1.42) | 16.61 |
| 5 | 9.49 (5.98) | −0.60 (1.92) | 12.50 (1.45) | 21.39 |
| (3,2) | 3.14 (4.87) | 3.68 (0.89) | 7.56 (3.47) | 14.37 |
| (5,1) | 2.81 (3.53) | – | 4.62 (2.12) | 7.43 |
| (6,1) | 2.74 (4.02) | – | 5.02 (2.07) | 7.75 |

So no two-sided bound relative to E₁, E₂ is preserved. The factor e^{7.2} to e^{21.4} per step is lost. The width of the cones of [CC] shrinks by 10² to 10³ in the same time. **The cones of [CC] are not of this type, and by Theorem 1 their center cannot be an exact solution.** Per unit of time the growth is largest while the zero of θ is in the core for 3, 4, 5, (5,1), (6,1), and while it is outside the core for 2 and (3,2). The partial values depend on the near common zeros; only the total is robust.

---

## 3. Where the interior equation enters

Let h(t,x) be any function (a loop), 𝔢 = h_t−(B−x)h_x−(aB/x)θ its residual, and let ψ solve the linear equation ψ_t = 𝓛[h]ψ+V_{op}b with V_{op} = (B/x)(σ+aθ). Γ[ψ] = ∫₀^x2θτ[ψ]ds/s. ⟨·⟩_x is the mean over (0,x) with density (1+a)B.

> **Lemma 3 [PROVED HERE].** *(i) The equation of τ holds for every loop. (ii) The mass law becomes*
> (3.1) 𝒦m = (1+a)m−2κκ̂−P₂k+(x/B)X, X = Π−⟨Π⟩_x−⟨Γ[ψ]Γ[𝔢]⟩_x+⟨Γ[ψ]⟩_x⟨Γ[𝔢]⟩_x, Π = 2∫₀^xτ[ψ]τ[𝔢]ds/s.
> *(iii) So (1.7) of [CT] becomes 𝒦ρ = (right side)−ρ(x/B)X/m, 𝒦log m = (right side)+(x/B)X/m. (iv) V_{op}−(h_t+xh_x) = −𝔢. If 𝔢 ≠ 0, the change of the label from C to the center is not a change by a solution.*
> *Proof.* On one cone τ = Tψ and m = 𝔐′(h)ψ with 𝔐 = log(1+a), T linear. Let F be the vector field. The identities of [CT] Lemma 1 are identities on one cone: 𝔐′(h)F(h) = 𝒢(h) for every h. Differentiate in the direction ψ: 𝔐′(h)F′(h)ψ = 𝒢′(h)ψ−𝔐″(h)[ψ,F]. Along the loop d/dt(𝔐′(h)ψ) = 𝔐′F′ψ+𝔐″[ψ,h_t]. The sum is 𝒢′ψ+𝔐″[ψ,𝔢]. For T the second derivative vanishes. 𝔐 = log g−log ḡ with log g = ∫θ²ds/s, and ḡ the mean of g over (0,x); the second derivative of −log ḡ is −⟨Π⟩−Cov. (iv) is the definition. ∎

*In words.* The transport of δθ does not know whether the background solves the equation. The transport of the mass perturbation does. The term −ρ in 𝒦ρ, which contracts the width in (J3), is a − (1+a): the second number comes from the mass law.

**Size on the loops [NUMERICAL]** (`defect.log`, leading real mode, at C, rms over a half period in units of (1+a)q, finer grid):

| background | law without X | law with X | size of X |
|---|---|---|---|
| solution 1 | 0.002 | 0.002 | 0.00 |
| 0.8·(solution 1) | 0.84 | 0.002 | 0.84 |
| 0.5·(solution 1) | 1.00 | 0.002 | 1.00 |
| loop3 of [D] (laws on C) | 1.14 | 0.015 | 1.14 |

So (3.1) is confirmed. On the loops the defect is as large as the term that gives the contraction. This is the named step at which the construction of [CT] and [FP] is not available for a loop. *It is not a proof that X removes the growth.*

**The two labels on loops [NUMERICAL]** (`loops_c.log`, `loops_search.log`, `loops_both_*.log`, `loops_check.log`). Largest rate:

| background | laws on C | label of C | label of the center | sup\|𝔢\| relative to h_t+xh_x |
|---|---|---|---|---|
| solution 1 | yes | 2.674 | 2.674 | 0 |
| 0.9; 0.8; 0.6·(solution 1) | no | 3.51; 3.32; 1.09 | 1.53; 0.33; −0.94 | 0.15; 0.29; 0.59 |
| 0.5·(solution 1) | no | −0.62 | −0.94 | 0.72 |
| loop3 of [D] | to 6·10⁻³ | 0.74 | **2.58** | 0.93 |
| loop from my search, label of the center | to 7·10⁻³ | **3.36** | 0.98 | 1.39 |
| **loop from my search, both labels** (`data/loopb_-1.npz`) | to 1.4·10⁻² (rms 8·10⁻³) | **0.62** | **0.93** | 3.12 |

- For an exact background the two labels give the same multipliers modulo the shift. For a loop they give two different operators. **So row 4 of the table in [D] 2.4 was not a control for the class of operators, but for one label.**
- The last row repairs it. The rates are unchanged on three grids (46×200 to 96×700). Both leading multipliers are complex pairs. Three other searches ended at 1.15 to 1.34 in the label of the center.
- *What follows:* operator structure and approximate laws on C do not force a rate above 1 in either label. The laws hold to about 1 % only. Necessity of the interior equation is still not proved.
- *Controls for the comparison of Section 2.* On a loop E₁ is not a solution. The source of its equation is of relative size 0.15 to 3.1, so (2.1) gets a zeroth-order term, and the lower bound e^t in Theorem 4 step 2 fails. For K = 1/3 the comparison works, and it proves the rate 1 (Section 4): the step that fails there is "E₁ is not in the cone".

---

## 4. A class of backgrounds for which (H1) and (H2) are proved

**Standing assumptions.** S is a compact set of smooth eternal states on 0 ≤ x ≤ 1 in the label of the center, invariant, regular centers, no flat member. *Uniform gap:* ∫_s^t(1−a_C) ≥ c_g(t−s)−C. *Rays:* a ray from x ≤ 1−d reaches x = 0 within a time τ(d), uniformly on S. Norm: ‖ψ‖ = sup_{[0,1]}|p|, that is C¹ modulo constants.

> **(P)** There is c₀ > 0 with k(z;x,w) ≥ c₀xw for all z ∈ S, 0 < w < x ≤ 1.

(P) is a statement on each single outgoing cone. It contains a, B, θ, h_x, h_xx only. For w → x it gives **θ² ≥ 2m/r+c₀x²/(3(1+a))**. So θ has no zero in (0,1], and its sign s(z) is locally constant on S.

> **Theorem 4 [PROVED HERE].** *Under (P) there are ε, τ₀ > 0 such that the constant cones 𝒞(z) = {ψ : s(z)p ≥ 0, inf s(z)p ≥ ε sup s(z)p} satisfy (H1) in the norm above, on [0,1]. (H2) holds on 𝒞 for R_q with each level q < min_S∫₀¹a dx/x. Moreover:*
> *(a) if V_x > 0 (or V_x < 0) on [0,1] at one state of an orbit, all perturbations grow at most like e^t along it, and E₁ spans the leading direction;*
> *(b) if V_x has a zero in [0,1] at arbitrarily late times of an orbit, the elements of the cone grow at least like e^{(1+ν)t}, ν > 0.*

*Proof.* The solution operator of (1.1) preserves p ≥ 0: integrate along rays, all rays leave at x = 0, and the Picard series has nonnegative terms. C, c depend on S only. ℓ(p) = ∫₀¹p dw, 𝒩 = sup p.
1. *Spreading.* Let p ≥ 0 at time 0, 𝒩 ≤ Aℓ, ℓ = 1. With d = 1/(4A) the mass in [d,1−d] is at least ½. |ẋ| ≤ 1 on rays, so during a time d/2 a part ≥ c(A) of it stays in [d/2,1−d/2], and it stays inside each ray that starts at x ≥ 1−d. On those rays (1.1) and (P) give p ≥ c(A) at time d/2, and later p decreases at most like e^{−t}, since 2aB/x−1 ≥ −1. After the time τ(d)+d all of [0,1] is covered by these rays. So **p(t,x) ≥ c(A,t)ℓ(p(0)) on [0,1] for t ≥ τ_\*(A).**
2. *Growth from the exact solution.* e = ∂_xE₁ solves (1.1), |e| ≤ Ce^t, and sup_x|e(t)| ≥ ce^t: V_x ≡ 0 at a state would give E₁ = 0 modulo constants, so the solution would be stationary and flat. Step 1 gives p(τ_\*) ≥ c(A)ℓ|e(τ_\*)|. Positivity applied to p∓c(A)ℓe gives p(t) ≥ c(A)ℓ|e(t)|, so 𝒩(t) ≥ c′(A)e^t𝒩(0) for t ≥ τ_\*(A). *Here the interior equation of the background is used. E₁ can change sign.*
3. *Transport.* On C the factor in (1.1) has the integral ∫(2a_C−1) ≤ (1−2c_g)t+C. Rays away from C leave in a bounded time, and near C the coefficients are close to those on C. So the transport norm is ≤ C₂e^{(1−c_g)t}. Also (B/x²)k ≤ C. By Duhamel's formula 𝒩(t) ≤ C₂e^{(1−c_g)R}𝒩(t−R)+C_R∫_{t−R}^tℓ(s)ds.
4. *Good times.* Fix R with 2C₂e^{(1−c_g)R} ≤ e^{(1−c_g/2)R}. If 𝒩(t) ≥ e^{(1−c_g/2)R}𝒩(t−R), then 𝒩(t) ≤ 2C_RR max_{[t−R,t]}ℓ. Let s\* be the time of this maximum. 𝒩(s\*) ≤ C𝒩(t−R) ≤ C𝒩(t), so 𝒩(s\*) ≤ A₁ℓ(s\*) with A₁ depending on S only. If no good time existed in {s+jR}, j ≤ J, 𝒩 would grow at most at the rate 1−c_g/2, against step 2. So a good time comes within a time L(A). After the first one, step 2 with A₁ gives further ones with gaps ≤ L₁, L₁ depending on S only.
5. *Uniform shape.* For large t take the latest s\* ≤ t−τ_\*(A₁). Then t−s\* ≤ L₁+τ_\*(A₁)+R+1. Step 1 and the upper bound of the flow give c ≤ p(t,x)/ℓ(s\*) ≤ C. So **inf p(t) ≥ ε₂ sup p(t) for t ≥ T(A)**, ε₂ depends on S only.
6. *(H1).* Put ε = ε₂/2. For ψ ∈ 𝒞, 𝒩 ≤ ℓ/ε, so 5 holds from τ₀ = T(1/ε) on. The image has inf p ≥ 2ε sup p. Each E with ‖E‖ ≤ ε₁ sup p, ε₁ = ε/(1+ε), keeps it in 𝒞. The cones are constant where s is constant, so they are the same at nearby z′. ‖S_τψ‖ ≥ c₁‖ψ‖ follows from step 1. The relative margin is uniform.
7. *(H2).* Let s = 1. In the label of the center, δA(x) = ∫₀^x(1+a)m dy/y. τ = x^{−1}∫₀^xwp dw ≥ ½εx𝒩, θ ≥ cx by (P), so m ≥ cx²𝒩 and δA(x_q) ≥ c𝒩, since x_q is bounded below. −DlogR_q = δA/a ≥ c₂‖ψ‖. For s = −1 both θ and p change sign.
8. *(a), (b).* (a) |p| ≤ C|e| at one time is preserved, and |e| ≤ Ce^t. (b) If ±E₁ ∈ 𝒞 at one time, step 5 gives V_x ≠ 0 on [0,1] at all late times. So E₁ ∉ ±𝒞 at late times, and [RD] Lemma 1 (iv) applies; its proof uses only (H1) and the exact rate of E₁. ∎

**What this is.** (b) is the Sturm or Perron form of the task: a sign change of the exact solution gives a rate above 1, *if* the flow has an invariant cone. Growth is a conclusion.

| condition | follows from "untrapped exterior"? | verified on stored solutions? |
|---|---|---|
| (P) | **No for zero drift** [PROVED HERE]: ⟨aθ⟩ = 0 forces a zero of θ_C. For drift not known | K = 1/3: min k/(xw) = 0.1875 (NUMERICAL, `class_k13.log`). Fails at every tested phase of solutions 2 to 5, (3,2), (5,1), (6,1) |
| uniform gap, rays | proved for one periodic orbit ([CT] Proposition 1) | yes |
| V_x with a zero at late times | OPEN | not for K = 1/3: V_x ≥ 0.61. So case (a) |

- *K = 1/3* (`class_k13.py`): rate 1.000, and the next one near −1.1 to −1.2 (not converged). The images of smooth bumps of width 0.08 at 21 positions have inf p/sup p = 0.0023 from time 4 on. The limit min V_x/max V_x is 0.0023. So the uniform shape of step 5 is confirmed.
- *Is the class larger than {K = 1/3}?* OPEN. I know no other member. The other smooth self-similar solutions K = 0.576 and 0.697 are not in it: k is negative near C, where V_x < 0 (`kernel.log`).
- *Limits.* The cones are on [0,1] and in C¹. [D] needs a neighborhood [0,X], X > 1. This passage is not written, so I do not claim the conclusion of [D] Theorem 1 here.

**The passage.** A zero of θ in (0,1) is excluded by (P) at the diagonal. No choice of c₀ or of an exact solution changes this. **(H1) stays OPEN for each background with a passage.** In the zone θ² < 2m/r the transported part of p keeps its sign and the memory part near the diagonal has the opposite sign. So an invariant cone there must bound the transported part by the memory part in both directions. The bound of the memory part from below by the background alone is missing. This is the same place as the failing line of [D] Section 6, now as an inequality: θ² ≥ 2m/r.

---

## 5. Linearized monotone quantities

> **Proposition 5 [PROVED HERE].** *(i) Let S₀ be a bounded operator and ℓ₁, ℓ₂ bounded functionals, ℓ₁ ≠ 0. S₀{ℓ₁ ≥ 0} ⊂ {ℓ₂ ≥ 0} if and only if S₀\*ℓ₂ = cℓ₁, c ≥ 0. (ii) A cone {ℓ₁ ≥ 0,…,ℓ_n ≥ 0} in an infinite-dimensional space never satisfies (H1).*
> *Proof.* (i) ℓ₂∘S₀ ≥ 0 on the half-space vanishes on ker ℓ₁, so it is a multiple of ℓ₁. (ii) The common kernel contains D ≠ 0 with ±D in the cone. By (H1) ±S₀D lie in the cone with a ball of radius ε₁‖S₀D‖ > 0 around each. Their sum is 0, so the cone is the whole space, which (H1) excludes. ∎

- *Mass at C.* q′ = (1+a)q−2ζδζ ([D] 2.2). An invariant half-space {q ≥ 0} needs δζ to be a multiple of q. It is not: [D] Proposition 1 (i) gives perturbations with q > 0 before and q < 0 after a sign change of θ_C. **REFUTED for zero drift.** The failing term is −2ζδζ. The nonlinear flux −ζ² has a sign, and its linearization at ζ ≠ 0 has none.
- *General reason.* A monotone quantity gives the sign of a flux that is quadratic. At a nonflat background the first variation of this flux has no sign.
- *Two masses on one cone* (the type of quantity in Christodoulou's 1991 criterion). By (ii) one or finitely many such functionals cannot suffice. The family "δmass ≥ 0 at all radii" contains q, so it fails in the same way. I did not open the 1991 paper, so I do not state its function here.

---

## 6. Theorem statement in short, and status

| item of the task | outcome |
|---|---|
| cone by two-sided ratios to exact solutions | **REFUTED** as a source of growth (Theorem 1) |
| maximum principle for the ratio | exact equation (2.1); fails where θ² < 2m/r (Theorem 2) |
| two exact solutions with interlacing zeros | do not cover the passage: every common choice fails at θ = 0; both are nearly 0 on the plateau (NUMERICAL) |
| role of the interior equation | Lemma 3: mass law, label, and exactness of E₁ |
| class with (H1), uniform margin, (H2) | Theorem 4, without passage |
| class with a passage | **OPEN** |
| monotone quantities | finitely many never suffice (Proposition 5) |

---

## 7. Weak points, and search record

1. No second reader. Check first: Theorem 4 steps 1, 4, and 5, and the sign in (3.1).
2. (P) for K = 1/3 is computed from an ODE solution on a grid. It is not proved in closed form. The class has no other known member, so Theorem 4 can be of small use.
3. Theorem 2 concerns the variable ∂_xδh. It does not exclude that another variable moves the bad sign away from one zero of θ at one time.
4. The search for loops was done with least squares from four starts, with 28 basis functions in time and 12 in x. The laws on C hold to 1.4·10⁻² on the finest grid, and to 10⁻³ on the grid of the search. The value 0.93 is close to 1; the search was stopped and not converged. A loop with exact laws was not constructed.
5. Rate 1 has no meaning of its own for a loop.
6. The zone boundaries in the table of Section 2 use a zero of θ at x > 0.02ρ_c and the value 2.5ρ_c. One mode per solution was used, one grid per solution. Solution 1 is not in these tables.
7. I tested the ratios with the leading mode only, and not with random elements of a cone. Theorem 1 makes this sufficient for the negative statement.
8. During the run two search scripts first wrote their own checkpoints into `domination/data/`. I moved these five files to `cone_from_equation/data/`. No existing file was changed.

**Prior work** (2027-01-01).
- *Zero number.* Lou, arXiv:1809.00309 (abstract read through a page extraction): linear one-dimensional **parabolic** equations. Not applicable to (1.1): there is no second derivative, and the memory term can create zeros. Fusco–Oliva, Mallet-Paret–Sell, Smith (Pacific J. Math. 144): seen in a search summary only, for finite-dimensional or delay systems with a fixed sign of the feedback. Here the sign of k changes. I made no numerical test of a zero count.
- *Sign change of the time-shift mode.* Bizoń, math-ph/9910026 (text searched, Section on stability read in part): for the self-similar wave maps the gauge mode has n zeros and "exactly n positive eigenvalues" follow from Sturm–Liouville theory. This uses a self-adjoint second-order problem. Theorem 4 (b) is the analog for a positive memory kernel. The idea is not new.
- *Positive transport equations with memory.* arXiv:2409.01868 (main part read through a page extraction): Floquet principal eigenvalue for time-periodic linear transport with a **nonnegative** kernel that is positive near the diagonal. This is close to the periodic case of Theorem 4. Differences: their setting is L¹, and it has no rays that stay at a boundary with a rate, and no exact solution of known rate. Here the failing hypothesis is exactly the sign near the diagonal.
- *Critical collapse.* Gundlach, gr-qc/9604019, and others: seen in search summaries. No Sturm, ratio, or zero-number argument for this problem was found.
- *Channels.* Six web searches; arXiv interface, four queries (no relevant entry); OpenAlex, one; INSPIRE, one (0 hits); Zenodo, one (mostly unrelated; two titles on wave maps and Choptuik's spacetime, not opened); GitHub, one (no result). *Not opened:* Christodoulou 1986 to 1994, Matano, Angenent, Fusco–Oliva, Mallet-Paret–Sell, Smith.
- **No novelty is claimed.** No copy of a paper is stored.

**Next steps.** (1) A referee for Theorem 4 and Lemma 3. (2) A lower bound of the memory part over the time in which θ² < 2m/r, in units of the mass before the passage. (3) Another member of the class (P), or a proof that K = 1/3 is the only one.

## 8. Files (`cone_from_equation/`; run inside with `../.venv/bin/python`)
`loops_c.py` (two labels), `loops_search.py`, `loops_both.py`, `loops_check.py` (searches; checkpoints in `data/`), `defect.py` (Lemma 3), `kernel.py` (k, self-similar solutions), `kcheck.py` (check of (1.1)), `exact.py`, `twoexact.py` (Section 2), `class_k13.py` (Section 4), `state.py` (copy from `center_tools/`). Backgrounds are read from `cone_long_period/st/`, modes from `domination/data/`. `logs/`: same names.

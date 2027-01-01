# What the stability statement needs: the mass response on the past cone (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_WHY_GROWTH.md`, Section 8, for nine corrections. Theorems 1 and 2 hold. In Theorem 1, M is the response at the fixed ray; the theorem needs a positive lower limit of r^(-s) M, not only "does not tend to 0"; hypothesis (c) can be removed by averaging over unit windows of t. Hypothesis (b), bounded variation of the singular label, is an independent open step, so more than one scalar inequality is left. (MR) and the cone hypothesis are not comparable; "weaker than a cone field" must not be said.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. In the spherically symmetric Einstein-scalar model, reviewed criteria reduce it to a strictly invariant cone field for the linearized flow. What is missing is the reason: an argument that uses the field equation of the background and "untrapped" to force growth. That argument, and not the numerics, could transfer to vacuum.

**Result.** The stability statement is not proved. A new sufficient condition is proved. It needs bounded variation of one number along a line of data, and it needs no cone field, no echoing, and no rate.
1. **Theorem 1 (PROVED HERE).** Take a line of smooth data on which every solution is singular at its first singular ray, with the mass ratio below 1 up to that ray. Let the label of this ray be continuous and of bounded variation along the line. Then the mean over the line of the *change of the Hawking mass on the past cone at radius r* tends to 0 as r → 0. So an open set of untrapped collapses is impossible if one smooth perturbation changes this mass with one sign by an amount that does not tend to 0.
2. **Where the field equation enters.** On the past cone this change M obeys M′ = ζ²M−r(1−μ)ζδζ, t = −log r. If the added mass does not cause too much extra outflow, M cannot tend to 0. The border is exact: a change of the singular ray, which is the only response of K = 1/3, has mean relative extra outflow 2κ. Growth needs less than 2κ.
3. **Numbers (NUMERICAL).** On the leading modes of eleven echoing solutions the mean relative extra outflow is −1.43 to −0.42, against 2κ = 0.77 to 1.72. M has one sign at all phases on all eleven.
4. **Theorem 2 (PROVED HERE, nonlinear).** For two collapses, the excess mass on one ray equals the weighted excess outflow through it. If the excess outflow is smaller, the ray meets a marginal sphere. This gives "becomes enclosed" without the criterion of 1991.
5. **Reversed order.** Openness, Baire category, and Sard's theorem alone give nothing new. Lebesgue's theorem for a monotone function helps only together with a response that exceeds a change of the singular time.
6. **Christodoulou's transversal quantity is useless for smooth data (PROVED HERE).** It vanishes identically on smooth collapses with bounded θ on the cone, both trapped and untrapped ones.
7. **On the plateaus of long-period solutions the condition holds** for a whole invariant cone (Proposition 5, PROVED HERE, for the exact plateau state). It is open during the passage of a zero of θ.
8. **"M4′ is equivalent to one linear response functional" is REFUTED as a general principle** by a model flow. The exact nonlinear functional exists, and it is a restatement of "trapped".

**Implication:** the open step is now one inequality for one perturbation on the past cone: extra outflow below a stated border. It concerns one scalar and not a cone of perturbations; I did not prove that the cone hypothesis implies it. K = 1/3 sits exactly at the border. The hypothesis is still a statement on the perturbation flow, and "untrapped" does not yet imply it.
**Verdict: good for the criterion, neutral for WCC and SCC (no case is proved), bad for purely topological arguments.**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **[file]** (project statement, not checked again), **NUMERICAL** (double precision, no enclosure), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `why_growth/`.
[D] DOMINATION, [RD] REVIEW_DOMINATION, [TT] TOPOLOGICAL_TOOLS, [RS] ROUND_SMOOTH, [EE] EXIT_ECHO, [GA] GROWTH_A, [NM] NO_MODE, [RM] RETURN_MAP, [Syn] SYNTHESIS, [GM] GLOBAL_MONOTONE, [OP] OPEN_PROBLEM.

---

## 1. Setting

- Data h = smooth data on one outgoing cone. c = label of an ingoing ray. V(h) = label of the first singular ray, C = {c = V} its past cone, O its tip. t = −log r on C.
- μ = 2m/r, a = μ/(1−μ), γ = ∫a dt on C, κ = mean of a on C (echoing case), ζ = r dφ/dr along an ingoing ray, θ = r∂_rφ along an outgoing cone, f = θ²−ζ² on C.
- **P_R** = data with V ≤ R and no trapped sphere before O. It is closed ([RS] Lemma 1). In this model M4′ is: int P_R = ∅ for each R ([RS] 2.6). A datum outside P_R has a trapped sphere before its first singular ray, or a first singular ray beyond R, or none.
- m(h,c,r) = Hawking mass on the ray c at radius r. At r > 0 and labels near V(h) it is a smooth function of smooth finite-parameter data.

**Two facts on one cone [PROVED HERE, one line each].** With r as parameter on an ingoing ray,
> (1.1) dm/dr = ½(1−2m/r)ζ².

On C, at fixed r, with r_v = ∂r/∂c along the outgoing cone,
> (1.2) ∂_c m = ½(1−μ)f·r_v, r_v = λ₀e^{−γ}.

*Proof.* (1.1): Christodoulou (1.8a), math/9901147. (1.2): m_v = ½(1−μ)θ²r_v, and (1.1) removes the change of r. ∂_u log r_v = −aν/r gives the factor e^{−γ}. ∎ *Check:* K = 1/3 in closed form gives ∂_c m = ¼r^{1/3}, equal to (1.2) at four radii down to 10⁻⁶ (`check.log`).

Equation (1.1) is **linear in m**. This is the only special structure used below.

---

## 2. Question 1: what the stability statement needs

### 2.1 Instability without linear growth
> **Lemma 1 [PROVED HERE, elementary].** *Let a limit set have one neutral physical direction and otherwise decay, so that the flow reduces to x′ = g(x), g(0) = g′(0) = 0, on a line. (i) If g(x)x > 0 for x ≠ 0 near 0, each x ≠ 0 leaves, and the data that approach the set are exceptional. (ii) If g(x)x < 0 on one side, an open set of data approaches it, and M4′ fails at each of these data.*

- So x′ = x³ is sufficient without linear growth. **x′ = x² is not:** the side x < 0 is attracted (`check.log`; the same example is in [TT] 1.3 and [RD] 7).
- For zero drift the half-period map has the sign −1, and a neutral multiplier −1 gives a map x → −x+ax³. The sign of a decides. The reduction to a line (a center manifold) is not written for this transport equation [OUTLINE].
- No echoing solution with a neutral leading mode is known. This case does not help with the known solutions.

**Algebraic growth is sufficient in the argument of [D].**
> **Lemma 2 [PROVED HERE].** *Let h_p ∈ P_R, p ∈ J, be a line of data with continuous singular time u_\*(p). Let R(p,u) be a length with cℓ ≤ R ≤ Cℓ, ℓ = u_\*(p)−u. If log R decreases in p at a rate ≥ ω(ℓ)/ℓ with ω(ℓ) → ∞ for ℓ → 0, uniformly on J, this is a contradiction.*
> *Proof.* [D] steps 5 and 6 give a monotone u_\* and a point p₀ with |u_\*(p)−u_\*(p₀)| ≤ L|p−p₀|, L > 0. For u = u_\*(p₀)−2Lρ the change of log R over [p₀,p₀+ρ] is at most log(2C/c). There Lρ ≤ ℓ ≤ 3Lρ, so the change is at least inf_{ℓ≤3Lρ}ω(ℓ)/(3L) → ∞. ∎

The growth e^T, T = −log ℓ, is the change of the singular time itself. So each excess over it suffices, for example Te^T. An excess is needed: a pure shift satisfies all other hypotheses.

### 2.2 The threshold argument
"Each untrapped collapse is a limit of enclosed data" implies M4′.

| class | is it known? |
|---|---|
| bounded variation | Christodoulou 1999: each exceptional datum lies on a 2-plane of data that otherwise satisfy the conclusion "apparent horizon from O". CITED, Theorem 4.1, math/9901147. The perturbations vanish inside C; f₁ jumps at C, f₂ is absolutely continuous |
| interior, bounded variation | Li, arXiv:2508.07655, Theorem 1.3 (read through a page extraction): a sequence of interior perturbations, small in BV, gives trapped surfaces. Theorem 1.1: the rough self-similar family, below its regularity threshold |
| non-spherical | Li–Li arXiv:2609.15107, An–Wu arXiv:2609.04723 (abstracts only): trapped surfaces from perturbations small in norms at or below the threshold of the rough family. Li–Liu 1710.02422 in an earlier class |
| C^k with k large, C^∞ | **OPEN** in 3+1. arXiv:2605.19143 states this (quoted in [RS] 1.2) |

- "In the closure of enclosed data" can be stronger than M4′: the nearby data may also be regular.
- Even for the rough self-similar solutions, no dispersing perturbation is known (2508.07655, introduction, [TT] 1.5).

### 2.3 Openness, category, Sard, Lebesgue

| tool | what it gives | what it lacks |
|---|---|---|
| trapped data open, regular data open | P_R closed | density, which is M4′ itself |
| Baire category | "bounds at each datum" become "uniform bounds on an open set" (used in 3.3) | no exit |
| Sard's theorem for V | **nothing.** Scaling gives V(h(s·)) = V(h)/s. So V is strictly monotone along each scaling orbit, and it has no critical set that could be excluded [PROVED HERE] | – |
| monotone V along a line | V is differentiable almost everywhere | an interval of data on which V moves smoothly and nothing else happens is consistent. K = 1/3 realizes it: V(s) decreases smoothly with the amplitude s (AMPLITUDE 6.1, NUMERICAL) |
| **monotone bounded scalar along a line** | its derivative in p cannot tend to ∞ on a set of positive measure (Fatou) | sign and divergence of a response: Section 3 |

So the reversed order works if there is a scalar that reads something other than V. The next section uses the smallest such scalar: the mass on the own past cone at a given radius. It does not contain V, and it lies in [0,r/2].

---

## 3. The criterion

### 3.1 Theorem 1
Let J be a compact interval and h_p = h₀+pW, W smooth. Assume for p ∈ J:
- **(a)** V(p) < ∞, and μ < 1 on the past cone C_p and inside it. (True if h_p ∈ P_R. It is also true for a collapse of type K = 1/3, where trapped spheres lie outside C.)
- **(b)** V is continuous and of bounded variation on J.
- **(c)** sup_{p∈J} r^{−s}e^{−γ_p(r)}|f_p(r)| → 0 as r → 0, for a fixed s ∈ [0,1).

Put **M_p(r) = ∂_p m(h_p,c,r) at c = V(p)**: the change of the mass at fixed ray and fixed radius.

> **Theorem 1 [PROVED HERE].** *r^{−s}∫_J M_p(r)dp → 0 as r → 0. So it is impossible that M_p(r) ≥ 0 for all p ∈ J, r ≤ r₀, and liminf_{r→0}r^{−s}M_p(r) > 0 on a set of p of positive measure.*

*Proof.*
1. Let G(p) = m(h_p,V(p),r) at fixed r. It lies in [0,r/2], since 0 ≤ μ < 1.
2. The function (p,c) ↦ m(h_p,c,r) is C¹ near the compact curve {(p,V(p))}: the sphere at radius r on C_p is a regular point, and so are its neighbors. V is continuous, so a fine partition of J gives
 G(p_{i+1})−G(p_i) = M_{p_i}(r)Δp+∂_cm·ΔV+o(1)(|Δp|+|ΔV|), with o(1) uniform.
 Since V has bounded variation, the sum converges: [G]_J = ∫_JM_p dp+∫_J∂_cm dV.
3. So |∫_JM_p(r)dp| ≤ r/2+½λ_max·sup_p e^{−γ_p(r)}|f_p(r)|·TV(V), by (1.2). Multiply by r^{−s} and use (c). λ_max is the largest λ₀ at a fixed starting radius.
4. The second statement is Fatou's lemma. ∎

**On the hypotheses.**
- *(c) with s = 0* follows from γ_p → ∞ and a common bound of θ, ζ on the cones C_p. γ_p(r) is continuous in p and increasing in t, so Dini's theorem makes e^{−γ_p} → 0 uniform. γ → ∞ holds at each smooth first singular point ([GA] Theorem 2: γ ≥ (m₀−o(1))t). The bound of θ, ζ holds if the rescaled states are bounded in C¹. In general it is known only in the mean.
- *(c) with s > 0* holds if γ_p ≥ s′t−C uniformly, s′ > s. So s can be taken up to the mean blueshift.
- *(b)* is a true hypothesis. [D] steps 4 and 5 prove that the singular time is monotone if one length of the cone data decreases in p. The radius R_q of [D] does this numerically on eleven solutions, along the leading mode. I have no proof of (b) from M ≥ 0. A sign on all rays c ≤ V would suffice, but the leading modes do not have it near the center ([TT] `modes.log`).
- *Not used:* compactness of a limit set, echoing, a cone, a splitting, the exterior of C.
- *Earlier gap closed.* [TT] 4.3 could not use the mass on C, because C depends on the unknown singular ray. The Stieltjes term in step 2 handles this, with no smallness of the variation.

### 3.2 The law of M
> **Proposition 1 [PROVED HERE; same content as law L4 of [OP]].** *On C, with ′ = d/dt, t = −log r, at fixed ray and radius:*
> (3.1) M′ = ζ²M−r(1−μ)ζδζ, *that is* M′/M = ζ²−ℒ, ℒ := 2ζδζ/δlog(1+a).
> *If M(r₀) > 0 and ℒ ≤ ζ² for r ≤ r₀, then M(r) ≥ M(r₀) for all r ≤ r₀.*
> *Proof.* Linearize (1.1) at fixed ray: dM/dr = −ζ²M/r+(1−μ)ζδζ. Use δlog(1+a) = 2M/(r(1−μ)). ∎

*In words.* Added mass makes the field lose less energy through the cone. This is the term ζ²M, and it has a sign because of the field equation on C. The perturbation also changes the wave that leaves. This is ζδζ, and it has no sign. ℒ is the relative extra outflow.

**The border.** For the pure change of the singular ray M = ∂_cm, so M ~ e^{−γ}f and, for an echoing or self-similar solution, the mean of ζ²−ℒ is −κ. Since ⟨ζ²⟩ = κ: **⟨ℒ⟩ = 2κ exactly.** By Theorem 1 with s close to κ, a response of one sign with ⟨ℒ⟩ < 2κ is excluded on a line in an open set of singular data. For one echoing orbit this border is criterion (b) of [NM] Theorem 1.

### 3.3 From single data to an open set
> **Proposition 2 [PROVED HERE].** *Let 𝒪 be open in the smooth data, V continuous on 𝒪, 𝒪 ⊂ P_R, and (c) with one s < 1 on compact segments. Suppose that for one fixed smooth W and every h ∈ 𝒪 there are n, k with M_h[W](r) ≥ r^s/k for r ≤ 1/n. Then V is not of bounded variation on any segment parallel to W inside some open 𝒪′ ⊂ 𝒪.*
> *Proof.* For fixed r, h ↦ M_h[W](r) is continuous on 𝒪, since V is continuous. So A_{n,k} = {h ∈ 𝒪 : M_h[W](r) ≥ r^s/k for r ≤ 1/n} is closed in 𝒪. The countable union of these sets is 𝒪, so one of them contains an open 𝒪′ (Baire). Each segment in 𝒪′ with (b) contradicts Theorem 1. ∎

A countable family of W is also permitted. Case (I) of [RS] Theorem 5 supplies an open set on which V is continuous.

---

## 4. Question 2: monotone families and the interior response

### 4.1 Order of the data
The premise "Christodoulou's theory has monotonicity in the data" is **not correct as stated.**
- *The criterion of 1991* (CITED as "Theorem\*" in math/9901147, text read; the 1991 paper was not opened). On an annulus of an outgoing cone with δ₀ = r₂/r₁−1 ≤ c₀ and η₀ = 2(m₂−m₁)/r₂ > c₁δ₀log(1/δ₀), the outer ray meets an apparent horizon before the inner one reaches the center. This is a threshold for one solution. Nothing is said on two ordered solutions.
- *The 1999 paper.* (2.9a): θ_C(t) = e^{γ(t)}(θ_C(0)−I(t)), I = −∫e^{−γ}ζ_C. It compares data with the same interior only.
- *Orders by φ_v, θ², or m(r) on the data* do not order the outcome ([GM] 4.3, 4.4). A pair of data with the larger mass function at each radius dispersed, while the smaller one trapped (NUMERICAL).

### 4.2 What replaces an order: an exact balance on one ray
Take two solutions f and g, and one ingoing ray in each, parametrized by r ≤ r₀. Put D = m_g−m_f and E(r) = exp∫_r^{r₀}ζ_g²dx/x ≥ 1. μ_f < 1 on the ray of f, and it reaches r = 0.

> **Theorem 2 [PROVED HERE].** *While μ_g ≤ 1,*
> (4.1) D(r)/E(r) = D(r₀)−Σ(r), Σ(r) = ∫_r^{r₀}½(1−μ_f)(ζ_g²−ζ_f²)E^{−1}dx.
> *(i) If the ray of g also reaches r = 0 with μ_g < 1, singular or regular, then Σ(0) = D(r₀): the excess outflow equals the excess mass. (ii) If it meets a sphere with μ_g = 1 at r_h > 0, then D(r₀)−Σ(r_h) = ½r_h(1−μ_f(r_h))/E(r_h) > 0. (iii) If D(r₀) > 0 and Σ(r) ≤ (1−η)D(r₀) for all r that the ray reaches, η > 0, then the ray does not reach r = 0 with μ_g < 1. It meets a marginal sphere at some r_h ≥ 2ηD(r₀), or the solution g is singular at the center on an earlier ray.*
> *Proof.* By (1.1), dD/dr = −ζ_g²D/r+½(1−μ_f)(ζ_g²−ζ_f²). Divide by E and integrate. (i) |D| ≤ r/2 → 0 and E ≥ 1. (ii) D(r_h) = r_h/2−m_f(r_h). (iii) D ≥ ηD(r₀), and μ_g < 1 gives D < r/2, so r > 2ηD(r₀). ∎

*Checks* (`check.log`): on two synthetic rays the two sides of (i) agree to 10⁻⁷. For equal ζ and extra mass 10⁻², 10⁻⁴, 10⁻⁶ the marginal sphere is at 5.6·10⁻², 1.6·10⁻³, 4.4·10⁻⁵, above the bound 2D(r₀).

- **This gives "becomes enclosed" from one inequality, without the 1991 criterion.** For g = f+pW one must control the outflow down to r of size p. There the perturbation is no longer small, so the linear law does not suffice. Theorem 1 avoids this step and loses the information which alternative occurs.
- K = 1/3 and regular rays satisfy (i). So adding mass is always paid for by outflow until something traps.

### 4.3 The interior response and the factor e^γ
> **Proposition 3 [PROVED HERE].** *(i) Let θ_C be bounded at a sequence t_n → ∞ on the past cone of a smooth singular datum with γ ≥ mt−C, m > 0. Then θ_C(0) = lim I(t). So the quantity θ_C(0)−lim I, which makes the exceptional set of 1999 transversal, vanishes on all such data. This includes the trapped K = 1/3.*
> *(ii) For a smooth perturbation with fixed V put σ_\* = θδa+δζ on C. Then δθ_C(t) = e^{γ}[δθ_C(0)+∫₀^te^{−γ}σ_\*]. If all modes of an echoing solution, the shift included, have rates below κ, the bracket tends to 0 for every smooth perturbation. If δθ_C(0) ≥ 0 and σ_\* ≥ 0, not identically 0, a mode of rate ≥ κ exists.*
> *Proof.* (i) ζ_C is bounded in L² on unit windows ([NL] 3.3 = NOLIMIT 3.3), so I converges. e^{−γ}θ_C → 0 along t_n. (ii) Variation of constants in θ′ = aθ+ζ; the first claim is the spectral expansion of [EE] Lemma 2.1, the second is the lower bound δθ_C ≥ ce^{γ}. ∎

- **So for smooth data the blueshift factor is cancelled, unless the interior response itself grows.** This is the exact form of the earlier remark that the perturbation vanishes to first order at C.
- In (ii) the mode can be the shift if 1−κ ≥ κ. This is why the mass M is the better quantity: for it the shift decays.

### 4.4 Is the criterion of 1991 met inside a smooth perturbation family?
> **Lemma 3 [PROVED HERE, given the cited criterion].** *On an annulus 1 < r/r_C ≤ 1+δ₀ with |θ| ≤ B one has η₀ ≤ 2B²δ₀. So the criterion can hold only if c₁log(1/δ₀) < 2B².*

*Proof.* m_r = ½(1−μ)θ² ≤ ½B². ∎ So on the scale of a smooth collar the criterion for thin annuli is met only after θ has become large there. A solution that stays near a compact limit set has bounded θ. Within this method, "leaves the limit set" comes before "becomes enclosed". It is not an independent shorter route.

For solutions 1 to 3 both signs are decided: amplitude (1+ε) traps, (1−ε) disperses, ε = 0.001 to 0.1 (AMPLITUDE 5.3, NUMERICAL; one of the cases unresolved on the coarse grid). For an unknown collapse nothing is known.

### 4.5 Does the response keep its sign? [NUMERICAL]
`flux.py`, leading mode, label of C fixed. κ̄ and rates agree with the earlier reports. Two grids for solutions 1, 2, 3 and all drift solutions, one for 4 and 5; the values differ by at most 0.02 except for (6,1).

| solution | κ | rate | sign of M | mean of ℒ | border 2κ | share of phases with ℒ ≤ 0 | share with M increasing | largest temporary fall of log M |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.386 | 2.674 | one | −1.29 | 0.77 | 0.75 | 0.80 | 0.22 |
| 2 | 0.661 | 2.877 | one | −1.22 | 1.32 | 0.88 | 0.91 | 0.11 |
| 3 | 0.768 | 3.092 | one | −1.32 | 1.54 | 0.95 | 0.96 | 0.04 |
| 4 | 0.825 | 3.213 | one | −1.39 | 1.65 | 0.97 | 0.97 | 0.02 |
| 5 | 0.859 | 3.289 | one | −1.43 | 1.72 | 0.98 | 0.98 | 0.01 |
| (2,1) | 0.550 | 2.564 | one | −1.01 | 1.10 | 0.74 | 0.81 | 0.96 |
| (3,1) | 0.682 | 2.451 | one | −0.77 | 1.36 | 0.70 | 0.83 | 1.65 |
| (4,1) | 0.758 | 2.372 | one | −0.61 | 1.52 | 0.68 | 0.85 | 1.84 |
| (3,2) | 0.730 | 2.557 | one | −0.83 | 1.46 | 0.78 | 0.89 | 0.92 |
| (5,1) | 0.805 | 2.316 | one | −0.51 | 1.61 | 0.66 | 0.87 | 1.69 |
| (6,1) | 0.838 to 0.845 | 2.27 | one | −0.42 to −0.44 | 1.68 | 0.63 | 0.87 | 1.40 to 1.46 |
| **K = 1/3**, shift | 1/3 | 2/3 | one | **2/3** | **2/3** | 0 | 0 (M ~ r^{1/3}) | unbounded |

- **M has one sign and grows by e^{(λ−1)H} on all eleven.** The pointwise form "M never decreases" fails on all of them. So the averaged form must be used.
- On the zero-drift solutions the exceptional phases shrink as the period increases. This is the only trend here that points to a uniform statement.
- *Limits.* The mean of ℒ is 1+κ−λ, an identity ([RM] Proposition 1). So its value adds nothing to the known rate. New are the pointwise shares and the one sign in terms of M. A known mode does not prove a reason.

---

## 5. Question 3: where "untrapped" enters

### 5.1 The facts for K = 1/3 [closed form]
- On C: 2m/r = 1/4, θ² = 3, ζ² = 1/3, f = 8/3. The outgoing expansion on C is positive. **C is not an apparent horizon.** The first marginal sphere on the same outgoing cone is at r/r_C = (4/3)√(2/3) = 1.0887. The tip is enclosed by spheres outside C.
- Shift: M = ¼r^{1/3} per unit of label, one sign, tends to 0, ⟨ℒ⟩ = 2κ. All other smooth modes have rates ≤ −4/3 ([GA] Proposition 1). So M → 0 for every smooth perturbation.
- **Theorem 1 holds there and its conclusion is true.** The failing hypothesis of an exit is the non-vanishing of M, and not its sign.

### 5.2 Two uses of the exterior, and one non-use
1. *Non-use.* Theorem 1 takes from "untrapped" only μ < 1 up to C. This holds for K = 1/3 too. So the exterior cannot appear in Theorem 1. It must appear in the proof that M does not vanish.
2. *Sign of f.* The shift contributes f·e^{−γ} to M. For zero drift f changes sign in every period ([OP] L3). So a response of one sign cannot be a pure shift there. Then a weaker condition suffices for one echoing orbit: one sign and no exponential decay of δlog(1+a) give a growing or neutral mode ([NM] Theorem 1 (a)). K = 1/3 has f > 0 and escapes here. "Untrapped implies f < 0 somewhere" is open for drift ([OP] 7.2). Solution (4,1) has f ≥ 0.01 on C and a trapped exterior, in agreement.
3. *M4′ at enclosed tips* asks for nothing, because "enclosed" already holds. The statement for untrapped tips is the only one with content.

### 5.3 The requested equivalence
> **Proposition 4 [PROVED HERE].** *(i) (sufficient) A response with the properties in Theorem 1 on a segment in each open set of untrapped collapses implies M4′ in this model. (ii) (one echoing orbit) If r^{−s}M does not tend to 0 for one smooth perturbation and some s < κ, a smooth growing physical mode exists. (iii) (not necessary in general) "M4′ ⇔ some linear response does not vanish" is REFUTED as a general principle: x′ = x³ satisfies the exit statement at x = 0, and its linear response is constant in time; with an additional weight r, as for M, it tends to 0. (iv) (exact nonlinear form) f ∈ P_R is a limit of data with a marginal sphere on a ray before the singular one if and only if some g arbitrarily near f and such a ray have D(r₀)−Σ > 0 in Theorem 2 (ii).*
> *Proof.* (i) Theorem 1, P_R closed, [RS] 2.6. (ii) δlog(1+a) = 2M/(r(1−μ)) then has growth rate ≥ 1−s > 1−κ along a sequence; use [NM] Theorem 1 (b). (iii) Lemma 1. (iv) Theorem 2. ∎

- In (iv) D(r₀)−Σ is never negative. It is positive exactly when the ray meets a marginal sphere. So it is the mass that stays on the ray, with a weight. **It is a restatement of "trapped" and not progress.** In the linear theory its derivative at f is 0 where it exists (SPECTRAL_ROUTE Section 3).
- (iii) uses a model flow. Within the field equations no exit without a growing mode is known. Also a physical growing mode of rate ≤ 1−κ would be invisible in M.

---

## 6. Question 4: vacuum

| step | vacuum | status |
|---|---|---|
| P_R closed, Baire category | the same, given the weak compactness of towers | [file: REVERSE_ORDER Theorem 1, TOP_DOWN_4] |
| step 1 of Theorem 1: the scalar on the own past cone is O(r) | any quantity of weight one in length on the sections of the cone, bounded by C·r | holds along towers, by their bounds [OUTLINE]. For a scale-invariant bounded quantity multiply by r |
| step 2: the tip moves along the line | the tip has four coordinates; each must be continuous and of bounded variation in p | **OPEN.** No monotone length is known |
| the response to a move of the tip | rate at most 1 in proper time, so a bounded contribution to a weight-one quantity, if the coordinate modes have rates ≤ 1 | OUTLINE. Then only "M bounded in the mean" follows, and one needs M → ∞ in place of "M does not vanish". It can fail for vertices with special Killing fields ([NM] Section 7) |
| equation (1.1), linear in m | the Hawking mass on a cone has a flux law with correction terms for sections that are not round | **MISSING.** This is the symmetric part |

**Which quantity can replace m?** One candidate has both bounds without symmetry. On a vacuum past cone with affine sections W(s) = 8πs−∮θ_out dA satisfies W′ = 2∮|torsion|²dA (MONOTONE_VACUUM Theorem 4, project proof for a regular vertex). If the mean outgoing expansion is positive, W < 8πs. So 0 ≤ W ≤ 8πs, as 0 ≤ m ≤ r/2, and the upper bound **uses "not trapped"**.
- *Same gap as here:* the first variation of 2∮|torsion|²dA has no sign.
- *Additional gap [HEURISTIC]:* in (3.1) the term ζ²M raises M, because mass reduces outflow. In the law of W at fixed affine parameter I see no such term. It could be hidden in the normalization of s at the tip.
- *Not done:* W at a singular tip, where the affine parameter has no normalization.

The short-pulse theorems (Christodoulou 2008, Klainerman–Rodnianski, An–Luk; not opened in this run) give openness of trapping and a sufficient size. They give no response of one sign and no smallness in C^k. They correspond to the 1991 criterion, and 4.4 applies to them in spirit [HEURISTIC].

**What survives without symmetry:** closedness, Baire category, and the Fatou step for a bounded weight-one scalar. **What does not:** the law (3.1).

---

## 7. Question 5: strongest and weakest statements

**Strongest proved:** Theorem 1 with Proposition 1; Theorem 2.

> **Open statement (MR).** *Let h be a smooth collapse in P_R. There is a smooth perturbation W with M_h[W](r) > 0 for small r and*
> (7.1) ∫_{t₀}^t(ℒ−ζ²)dt′ ≤ st+C for some s < liminf γ(t)/t.
> *The choice of W, t₀, C, s is uniform on one open subset of each open set of such h, and V is of bounded variation along segments parallel to W.*

- (7.1) gives r^{−s}M ≥ const > 0. With (c) of Theorem 1, (MR) implies int P_R = ∅ for each R. Then smooth data with complete null infinity are residual ([RS] Theorem 1, [Syn] Theorem A).
- *For one echoing orbit* only one W and one phase are needed: ⟨ℒ⟩ < 2κ with M > 0. No uniformity, no bounded variation. This is [NM] Theorem 1 (b) again.
- *Logical caution.* Stated for all open subsets of P_R, (MR) is equivalent to M4′ in the model, because both are empty if P_R has no interior. Its use is that (7.1) can be tested and attacked on each single untrapped solution. There it asks for one scalar inequality, in place of a cone field.
- **Difference from the cone field (H1):** (MR) concerns one perturbation and one scalar on one cone. It needs no margin, no domination, and no statement on other perturbations. A leading complex pair violates it, as it violates (H1).

**Controls.**

| control | sign of M | M does not vanish | conclusion | correct? |
|---|---|---|---|---|
| eleven echoing solutions | yes (NUMERICAL, leading mode) | yes | exit, as known from the mode | yes |
| K = 1/3 | yes, shift | **no**, M ~ r^{1/3} | none | yes: an open set of data converges to it |
| self-similar K = 0.576, trapped | not computed | yes if M ≠ 0 on the mode, rate 1.064 > 1 | exit from this limit; the tip is enclosed anyway | yes |
| Christodoulou's rough perturbations | M = 0, they vanish inside C | no | none. Instability comes from the jump at C, which Theorem 1 does not see | yes |
| sigma model, stable and untrapped | – | – | Theorem 1 does not apply: κ = 0 on C (AMPLITUDE 6.2), so (c) fails, and a shift keeps M of order one | yes [not computed] |
| loop ½·(solution 1), not a solution | one sign ([D] 2.4) | no, rate −0.62 | none | yes: sign without growth gives nothing |
| loop with both rates below 1 | both signs possible | no, rates 0.62, 0.93 | none | yes |
| 28 systems of dimension 4 | response of one sign over 1.5 periods in none ([D] 2.4) | no | none | yes |
| solenoid (open basin) | no scalar increases along its leaves ([RD] 7) | growth yes | none | yes: the sign cannot be dropped |
| x′ = x² (open basin) | yes | no, the response tends to 0 for x < 0 | none | yes |

The loops show again that the sign alone and the structure alone are insufficient. They do not test (7.1), which fails on them.

**Ranking of what to attack.**
1. **(7.1) for one interior perturbation on an unknown zero-drift orbit**, in the averaged form. Proposition 5 below settles the plateaus. The phases with ℒ > ζ² occupy a share of 4 %, 3 %, 2 % on solutions 3, 4, 5 (table 4.5). So one needs a bound of ∫ℒ during the passage of a zero of θ by a multiple of the plateau length. This asks less than invariance of a cone through the passage. *First failing line:* M must stay positive through the passage. No lower bound is known.
2. **Bounded variation of V** in a general family. A proof from M ≥ 0 would remove (b).
3. **The quantity W in vacuum** at a singular tip: its linear law and a possible term of the type ζ²M.
4. Theorem 2 as a direct proof of trapping, which needs the outflow in the nonlinear range. Hard.
5. *Not recommended:* Sard, Conley, or category arguments alone; neutral directions; the 1991 criterion as the first step; the functional θ_C(0)−lim I.

> **Proposition 5 [PROVED HERE; input R1 Theorem 2].** *At the exact plateau state a = 1, θ = 1, ζ = −1 each bounded perturbation with δθ ≥ 0, not identically 0, has M > 0 and ℒ ≤ 1 = ζ². So M does not decrease, and ℒ stays below the border 2κ = 2. The cone δθ ≥ 0 is invariant there.*
> *Proof.* For δθ = e^{αs}: δa = 4/(α+2) and δζ = (2−α)/((α+1)(α+2)). On C, ℒ = 2ζδζ/(δa/2) = −4δζ/δa. So ℒ ≤ 1 means δa+4δζ ≥ 0. This is 12/((α+1)(α+2)), the transform of the kernel 12(e^{s}−e^{2s}) ≥ 0 on s ≤ 0. δa has the kernel 4e^{2s} > 0. ∎

*Limit:* the exact plateau has no core and no zero of θ. On an echoing solution it is approached only between the passages.

---

## 8. Weak points and search record

**Check first.**
1. *Theorem 1, step 2:* the chain rule for a C¹ function along a continuous curve of bounded variation, and regularity of m for labels slightly beyond V(p) at fixed r > 0.
2. *Theorem 1, (c):* uniformity in p. The bound of θ_C and ζ_C is a hypothesis outside the C¹-bounded case.
3. *Hypothesis (b)* is the real price. If V(p) has unbounded variation on every segment, Theorem 1 says nothing. With a growing mode of rate λ > 1 at one datum, V is expected to behave there like |p|^{1/λ} [HEURISTIC]. This is of bounded variation but not Lipschitz, so (b) must not be replaced by "Lipschitz".
4. *Theorem 2 (iii):* the last alternative (an earlier singular ray) is not excluded.
5. *Proposition 3 (i)* uses [GA] Theorem 2 for the linear growth of γ.
6. *Table 4.5:* ℒ is computed from the law (3.1) and not from δζ directly. So the table does not test the law. The law was tested in [RM]. The mode of each solution is the stored one of [D].
7. Theorem 1 was not tested on a nonlinear family of data. K = 1/3 confirms the shift term only.
8. I read ESTABLISHED_2 only from its additions on, and only the heads of FAMILY_STRUCTURE, REVIEW_QUADRATIC_CHAIN, and REVIEW_PLATEAU_ASYMPTOTICS.

**Overlap inside the project.** Law (3.1) is L4. The border 2κ for one orbit is [NM] 3.1, 3.2. Lebesgue's theorem for the singular time is [D] 3.2. Lemma 2, Theorem 1, Theorem 2, and Propositions 2, 3 (i), and 5 were not found in the files that I searched by keyword.

**Prior work** (2027-01-01).
- *Opened:* Christodoulou 1999, math/9901147: Sections 1, 2 (start), Theorems 2.1, \*, 3.1, 4.1 read. Li, arXiv:2508.07655: page extraction of the first part (Theorems 1.1 to 1.3, Remark 1.7). It reports no comparison of masses of two solutions and no derivative in the parameter. Review of critical phenomena, arXiv:2507.07636: page extraction of the first third; transversality of families is assumed and not proved there.
- *Abstracts only:* 2609.15107 (Li–Li), 2609.04723 and 2607.07134 (An–Wu), 2402.16250 (An–Tan). From title or search summary: 2605.16235 (Zheng), 2605.16095 (Singh–Zheng), 1710.02422 (Li–Liu), 2605.19143 (Cicortas), 2609.23357 (perfect fluid, C^{1,α}), and "Naked singularity censoring with anisotropic apparent horizon", Ann. of Math. 2025.
- *Channels:* three web searches; INSPIRE (8 records, all titles read); OpenAlex (first 20 of 204 titles); Zenodo (reply cut off after four titles); arXiv interface (0 results, query possibly too narrow). GitHub was not searched.
- *Not opened:* Christodoulou 1991, 1993, 1994, 2008; Klainerman–Rodnianski; An–Luk; the full texts of the An–Wu, An–Tan, and Li–Li papers.
- (1.1) is standard, and Theorem 2 is an elementary comparison for a linear equation. I found no text that uses either theorem for instability. The search is limited. **No claim of novelty.** No copy of a paper is stored.

**Files** (`why_growth/`; run inside with `../.venv/bin/python`): `flux.py` with the names listed in `flux.log`; `check.py`, `check.log` ((1.2), Theorem 2, Lemma 1). Each run takes seconds. No existing file was changed. No git command was run.

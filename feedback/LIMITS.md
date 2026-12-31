# Self-similar limits of smooth collapse, and limits that are not classified (2026-12-30)

> **Referee note (2026-12-30, REVIEW_SIX.md).** Theorems 1 to 7 correct. Theorems 3 to 5 need v_* < R. (H2) always holds (arXiv:2612.33501 Prop. 3.3). 'Rough limits do not occur' holds only for full limits of mu near the cone; sparse-scale limits without (H3) stay open. Sections 4.6 and 11.1 combine two different notions of limit.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, smooth data. One author, no second reader. Scripts and logs: `limits/`.
Labels: PROVED (complete argument here, given the cited inputs), CONDITIONAL (assumptions listed), NUMERICAL (double precision), FORMAL (argument with a gap), OPEN, CITED.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Collar theorem.** Let the mass ratio stay away from 1 on the past cone C of the first singular point, and let the blueshift have a uniform gap (H2, H3 in 2.3). Then every derivative ∂_σ^jθ is bounded, uniformly up to the singular point, in a collar of fixed logarithmic width on both sides of C. Late bounds do not depend on the data. | PROVED (Theorems 1, 2); input: the 1991 trapping criterion |
| 1.2 | **Rough self-similar limits do not occur for smooth data.** If the mass profile near C converges to that of a self-similar interior with 0 < K < 1, then this interior is smooth at C: K = 1/3, or K/(1−K) in (n, n+1) from the smooth list. | PROVED (Theorem 4). Convergence almost everywhere of the mass ratio is sufficient |
| 1.3 | **A self-similar limit is never naked.** In 1.2 trapped spheres accumulate at the singular point. More generally, this holds if only the data on C become constant: a → K in (0,1) and ζ → ∓√K in the mean. No interior information is needed. | PROVED (Theorems 3, 4) |
| 1.4 | So amplitudes with a self-similar limit are not in the naked set N. They are in the open set B. This uses neither the amplitude order (E) nor the extension theorem (X). They need not be isolated. | PROVED (4.6) |
| 1.5 | One sequence of scales is sufficient if H2 and H3 hold for all late times. | PROVED (Theorem 5) |
| 1.6 | Smooth data can follow a rough self-similar interior only for a logarithmic time −log r_C ≤ (1/(1−K) + ε)·log(1/w) + C, where w is the smoothing width. | PROVED (5.2). NUMERICAL slope for K = 0.2: 1.254, predicted 1.250 |
| 1.7 | **Weak singularities do not occur for smooth data.** There is a universal ε_* > 0 such that every first singular point of smooth data has limsup sup (1−x)abs(∂_xh) ≥ ε_*. This covers weak echoing and weak non-repeating interiors. | PROVED (Theorem 6), given Christodoulou's small-variation theorem and (X) |
| 1.8 | Perturbations that are flat to infinite order at C, and vanish inside, give trapped spheres if the mean blueshift tends to 1 along record times. | PROVED under listed hypotheses (Theorem 7). No example is known |
| 1.9 | "Every eternal bounded interior is self-similar or echoing" is probably **false**: connecting orbits between echoing solutions are expected. The statement must be restricted to recurrent interiors. | FORMAL, from numerical evidence (6.4) |
| 1.10 | What stays open: singular points with an echoing limit that has monotone blueshift, points with no limit, and points for which H2 or H3 fails. | OPEN |

1.11 **Plain meaning.** Christodoulou's 1994 naked examples are rough at the past cone. Smooth data can look like them for some time, but not at all small scales. The no-trapping condition limits the scalar field on every short interval next to the cone. The cone geometry then damps high derivatives. So smooth data stay uniformly smooth there, and every limit is smooth there. A smooth, exactly scale-invariant limit always hides behind trapped spheres.

1.12 **Decision on the topology.** The collar theorem bounds θ in C^m in the variable σ = log(r/r_C). Such a bound passes to every weak limit. So it does not matter that weak convergence permits rough limits in general.

## 2. Setting

2.1 **Notation.** O = first singular point at the center. v = V is its past cone C. t = −log r on C, σ = log(r/r_C) on each outgoing cone, θ = r∂_rφ, a = μ/(1−μ), N = 1−μ = 1/(1+a), ζ = −r∂_uφ/ν with ν = −∂_ur, and W = −∂_t log r at fixed v. Subscript C means the value on C; W_C = 1. D = ∂_t + (1−W)∂_σ is the derivative along ingoing rays. The equations (ROUTE_TRAP.md 4.1, SMOOTH_NAKED.md 2.0) are

 (2.1) Dθ = W(aθ+ζ),
 (2.2) W_σ = W(a−1), a_σ = (1+a)(θ²−a), ζ_σ = −aζ−θ,
 (2.3) on C: θ_C′ = a_Cθ_C + ζ_C, a_C′ = (1+a_C)(a_C − ζ_C²).

2.2 **Trapping criterion** [CITED: Christodoulou 1991, as Theorem* in his 1999 paper, pp. 192–193, read]. Let S₁, S₂ be spheres on one outgoing cone with a regular vertex, r₁ < r₂, δ = r₂/r₁ − 1 ≤ c₀ ≤ 1/e. If 2(m₂−m₁)/r₂ > c₁δ log(1/δ), then the ingoing cone of S₂ meets an apparent horizon before the ingoing cone of S₁ shrinks to a point.

2.3 **Hypotheses on C**, for t ≥ t₀:
- (H2) a_C ≤ A < ∞.
- (H3) ∫_{t′}^{t}(1−a_C)ds ≥ c(t−t′) − C₀ for all t ≥ t′ ≥ t₀, with c in (0,1).

 *No bound on ζ_C is assumed.* By (2.3), ∫ζ_C² = ∫a_C − [log(1+a_C)]. So
 (2.4) ∫_{t′}^{t}ζ_C²ds ≤ A(t−t′) + log(1+A).
 These two hypotheses are what IDEAS_ASTRA.md calls bounded cone geometry and a uniform blueshift gap.

2.4 **No trapped sphere for v ≤ V.** If ∂_vr ≤ 0 at a sphere on a ray v < V, then ∂_vr < 0 later on this ray, because ∂_u(r∂_vr) < 0. But this ray arrives at a regular center, where ∂_vr > 0. If ∂_vr = 0 on v = V, then ∂_vr < 0 later on v = V, and by continuity also for v < V, which was excluded. ∎

2.5 **Constants.** C denotes constants that depend only on m, A, c, C₀, c₀, c₁, unless other arguments are given.

## 3. The collar theorem

### 3.1 Commuted equation

Put U_m = ∂_σ^mθ. Since D∂_σf = ∂_σDf + W_σ∂_σf,
 (3.1) DU_m = W((m+1)a − m)U_m + F_m.
- *Structure of F_m.* F_m = W·(P + ζQ). P and Q are polynomials in a, U₀, …, U_{m−1}. Each monomial ∏U_{j_i} has Σj_i ≤ m−1.
- *Proof.* The case m = 0 is (2.1). Induct: DU_m = ∂_σ(DU_{m−1}) + W(a−1)U_m. The coefficient changes by a−1. By (2.2), a σ-derivative of W, a, or ζ adds no derivative of θ. A σ-derivative of a monomial adds one. The derivative of the coefficient (ma−m+1)W gives terms times U_{m−1} without further derivatives. (2.2) and (2.1) keep the degree in ζ at most 1. ∎ Checked by algebra for m ≤ 6 (`algebra.py`).

### 3.2 Bounds near C from no trapping

3.2.1 *Lemma 1.* Assume (H2). There is d₀ = d₀(A,c₀) > 0 such that for t ≥ t₀:
- (i) N ≥ 1/(2(1+A)) and a ≤ 2A+1 for −d₀ ≤ σ ≤ 0;
- (ii) ∫_Iθ²dσ ≤ Cℓ log(1/ℓ) for every interval I ⊂ [−d₀,0] of length ℓ;
- (iii) for abs(σ) ≤ d ≤ d₀: abs(a−a_C) ≤ Cd log(1/d), and W − 1 = (1−a_C+e)abs(σ) with abs(e) ≤ Cd log(1/d);
- (iv) abs(ζ) ≤ C(1+abs(ζ_C)).

*Proof.* (i) m increases with r. So μ(σ) ≤ e^{−σ}μ_C, and N ≥ 1 − e^{abs(σ)}A/(1+A) ≥ 1/(2(1+A)) if e^{d₀} − 1 ≤ 1/(2A).
(ii) Let I = [σ₁,σ₂], first with σ₂ < 0. Both spheres are on rays v < V. The ray of S₁ arrives at the center before O. By 2.4 the ray of S₂ meets no apparent horizon. So the criterion fails: 2(m₂−m₁)/r₂ ≤ c₁δ log(1/δ), δ = e^ℓ−1 ≤ 2ℓ. From 2m_r = Nθ², the left side is ∫_INθ²e^{σ−σ₂}dσ ≥ e^{−ℓ}∫_Iθ²/(2(1+A)). The case σ₂ = 0 follows by continuity.
(iii) ∂_σlog(1+a) = θ²−a. So abs(log((1+a)/(1+a_C))) ≤ ∫θ² + (2A+1)abs(σ) ≤ Cd log(1/d). Also log W = ∫_σ^0(1−a)dσ′ = (1−a_C)abs(σ) + O(abs(σ)d log(1/d)). Exponentiate; the quadratic term is O(σ²).
(iv) Integrate ζ_σ = −aζ−θ from σ = 0, with a bounded and ∫abs(θ) ≤ C. ∎

- *Remark.* On this side the criterion applies to **all** short intervals, also those that do not touch C. For intervals outside C that do not touch C it cannot be used in this way, because their inner ray does not reach a point before the time of O. So the interior and the exterior need different proofs.

3.2.2 *Lemma 2 (interpolation).* Let f be in C^m on an interval of length at least d, let abs(f^{(m)}) ≤ M there, and let ∫_If² ≤ C₂ℓlog(1/ℓ) for all subintervals of length ℓ ≤ d. Then for 0 ≤ j < m
 (3.2) abs(f^{(j)}) ≤ C(m,d,C₂)(1+M)^{j/m}(log(2+M))^{1/2}.
*Proof.* On an interval of length ℓ, write f = p + R, p the Taylor polynomial of degree m−1 at a point of it. abs(R^{(j)}) ≤ Mℓ^{m−j}. All norms on polynomials of degree below m are equivalent. After scaling, abs(p^{(j)}) ≤ Cℓ^{−j−1/2}‖p‖_{L²}, and ‖p‖_{L²} ≤ ‖f‖_{L²} + Mℓ^{m+1/2}. So abs(f^{(j)}) ≤ C(ℓ^{−j}(log(1/ℓ))^{1/2} + Mℓ^{m−j}). Take ℓ = min(d, 1/2, (1+M)^{−1/m}). ∎

### 3.3 Interior side

**Theorem 1 [PROVED; input 2.2].** Assume (H2), (H3), an integer m ≥ 1 with (m+1)c > 1, and θ in C^m up to C on each outgoing cone before O (data h₀ in C^m are sufficient). There are d > 0, B < ∞, and ν > 0 that depend only on m, A, c, C₀, c₀, c₁, such that for t ≥ t₀ and −d ≤ σ ≤ 0
 (3.3) abs(∂_σ^mθ) ≤ B + CM₀e^{−ν(t−t₀)}, M₀ = sup of abs(∂_σ^mθ(t₀,·)) on [−e^{C₀}d, 0].
The derivatives of order j < m are then bounded by (3.2).

*Proof.*
- 3.3.1 *Region.* Put 2ν₀ = (m+1)c − 1 > 0. Along an ingoing ray, by Lemma 1 (iii), D log abs(σ) = (W−1)/abs(σ) = 1 − a_C + e. Choose d₁ ≤ d₀ so small that, for abs(σ) ≤ d₁, abs(e) ≤ c/2 and abs(W((m+1)a−m) − ((m+1)a_C−m)) ≤ ν₀. This is possible, because by Lemma 1 (iii) both a−a_C and W−1 are O(d₁log(1/d₁)). d₁ does not depend on U_m. Put d = e^{−C₀}d₁. By (H3), a ray that is at σ, abs(σ) ≤ d, at time t has at earlier times t′
  abs(σ(t′)) ≤ abs(σ)e^{C₀−(c/2)(t−t′)} ≤ d₁.
 Let R be the union of these backward rays, and R_t its section at time t. Rays do not cross, so R_t is an interval [−ρ(t),0] with d ≤ ρ(t) ≤ d₁. R is closed under backward rays down to t₀.
- 3.3.2 *Homogeneous part.* In R the coefficient in (3.1) is (m+1)a_C − m + (error ≤ ν₀) = 1 − (m+1)(1−a_C) + (error ≤ ν₀). By (H3) its integral over [t′,t] is at most (m+1)C₀ − ν₀(t−t′).
- 3.3.3 *Source.* Let y(t) = sup over R_t of abs(U_m). It is finite and locally bounded, since the solution is C^m for v ≤ V before O. By 3.1, (3.2) on R_t (length ≥ d), and Lemma 1 (iv),
  (3.4) abs(F_m) ≤ C(1+abs(ζ_C(t)))G(y(t)), G(y) = (1+y)^{1−1/m}(log(2+y))^{C}.
 The power is (m−1)/m because Σj_i ≤ m−1.
- 3.3.4 *Integral inequality.* (3.1) along rays gives
  y(t) ≤ Ce^{−ν₀(t−t₀)}M₀ + C∫_{t₀}^{t}e^{−ν₀(t−t′)}(1+abs(ζ_C(t′)))G(y(t′))dt′.
 For each η > 0, G(y) ≤ ηy + C_η. By (2.4) and Cauchy–Schwarz on unit intervals, ∫e^{−κ(t−t′)}(1+abs(ζ_C))dt′ ≤ C(κ). Let Y(t) = sup_{t₀≤t′≤t}e^{ν₀(t′−t₀)/2}y(t′). Then
  Y(t) ≤ CM₀ + CηY(t) + C_ηe^{ν₀(t−t₀)/2}.
 Take Cη ≤ 1/2. So y(t) ≤ 2CM₀e^{−ν₀(t−t₀)/2} + 2C_η. This is (3.3) with ν = ν₀/2. ∎
- For smooth data this holds for every large m, so for all derivatives.

### 3.4 Exterior side

**Theorem 2 [PROVED].** Let the hypotheses of Theorem 1 hold with (m−1)c > 1 in place of (m+1)c > 1, and let the solution be C^m across C. There are s₂ > 0 and B′, which depend on the constants of Theorem 1 only, and a time t₂, such that for t ≥ t₂ the exterior exists for 0 ≤ σ ≤ s₂, has no trapped sphere there, and abs(∂_σ^jθ) ≤ B′ for j ≤ m−1. *Absence of trapped spheres outside C is not assumed.*

*Proof.* Take t large, so that (3.3) gives bounds B that do not depend on the data.
- 3.4.1 *Reference function.* θ_j(t) = ∂_σ^jθ(t,0) is the same from both sides. Let Θ = Σ_{j<m}θ_j(t)σ^j/j!, and let â, ζ̂, Ŵ solve (2.2) with Θ from the values a_C, ζ_C, 1 on C. For σ ≤ s₁(A,B) they are bounded in C^m by C, C(1+abs(ζ_C)), C.
- 3.4.2 *Residual.* Let R = Θ_t + (1−Ŵ)Θ_σ − Ŵ(âΘ+ζ̂). Its Taylor coefficient of order j ≤ m−1 at σ = 0 uses the jets of a, ζ, W only up to order j, and Θ_σ only up to order j−1, because 1−Ŵ = O(σ). These agree with the jets of the solution. So these coefficients vanish by (2.1). Θ_t is a polynomial of degree m−1. So abs(R) ≤ C(1+abs(ζ_C))σ^m.
- 3.4.3 *Difference.* δ = θ − Θ is O(σ^m) at each fixed t. Assume for the moment abs(δ) ≤ 1. Gronwall in σ for (2.2) gives, for the differences of a and W, bounds C∫₀^σabs(δ), and for ζ the bound C(1+abs(ζ_C))∫₀^σabs(δ). So along rays
  Dabs(δ) ≤ (a_C + Cσ)abs(δ) + C(1+abs(ζ_C))(∫₀^σabs(δ) + σ^m), D log σ = (1−W)/σ = 1 − a_C + O(σ).
- 3.4.4 *Weight.* Let p = m − 1. Then (p+1)c > 1 and p < m. With q = abs(δ)σ^{−p}:
  Dq ≤ (1 − (p+1)(1−a_C) + Cσ)q + C(1+abs(ζ_C))(σE(t) + σ), E(t) = sup of q over the region at time t.
- 3.4.5 *Region.* Let s₂ = e^{−C₀−1}s₁ with s₁ small. Fix t₁, and a ray that starts at σ = ε at t₁. The region consists of the backward rays of the points with σ ≤ s₂ whose label is at most that of this ray. As in 3.3.1 it lies in σ ≤ s₁. At t₁ it lies in σ ≤ ε, so E(t₁) ≤ C(t₁)ε. By (H3) the ray moves outward at least like εe^{−C₀}e^{(c/2)(t−t₁)}. So after a finite time the region contains [0,s₂].
- 3.4.6 *Closing.* Integrate 3.4.4 with (H3) and (2.4): sup E ≤ CE(t₁) + Cs₁ sup E + Cs₁. For s₁ and ε small, sup E ≤ 4Cs₁, so abs(δ) ≤ 1 is improved, and the bootstrap closes. Then θ, a, W are bounded, so N > 0 and ∂_vr > 0. The solution continues in this region, because r > 0 and φ, a are bounded (standard double-null continuation).
- 3.4.7 *Derivatives.* Repeat 3.3 for the exterior from time t₂ on. Condition (ii) of Lemma 1 is replaced by ∫_Iθ² ≤ Cℓ. (3.1) holds, and (m−1)c > 1 gives (m+1)c > 1. ∎

3.5 **What the hypotheses mean, and if they can be removed.**
- (H3) *cannot be removed with uniform constants* [NUMERICAL reason]. ⟨a⟩ increases along the sequence of echoing solutions (0.386, 0.661, 0.768, candidate 0.824), with long intervals of a near 1. So no universal c exists. For a solution that tends to one echoing or self-similar solution, (H3) is automatic with c slightly below 1 − ⟨a⟩.
- (H2) follows if the mass profile converges (4.3, step 1). In general I have no proof. If a_C → ∞ along a sequence, (2.3) forces ζ_C² to be large as well, or a trapped sphere forms.
- For weak interiors both hold with absolute constants (Section 7).
- The estimate is false without smooth data. A rough k-family interior has M₀ = ∞ for every m ≥ 1.

## 4. Constant cone data and self-similar limits

4.1 **Smooth self-similar collar.** For 0 < K < 1, k = √K, κ = K/(1−K), let θ_K(σ) be the solution of (2.1), (2.2) that does not depend on t, has a_C = K, ζ_C = −k, θ_C = 1/k, and is analytic at σ = 0. It exists and is unique if κ is not an integer. If κ = n ≥ 1 no such C^n solution exists, because the coefficient of the logarithm is positive (COUNTING.md 4.1.1 to 4.1.3).

4.2 **Input.** For every K in (0,1), κ not an integer, the exterior continuation of θ_K reaches a trapped sphere at a finite σ = s_K, with r > 0. Sources: K > 1/3: SS_EXTERIOR.md 1.3, 1.4 (referee: correct). K = 1/3: closed form. K < 1/3: Christodoulou 1994, Theorem 3.1, with the comparison in papers/CHRISTODOULOU_1994.md 4.1, valid for K < 1/2 (no second reader; my runs in 8.3 agree).

4.3 **Theorem 3 [PROVED, inputs 2.2, 4.2].** Let O be a first singular point of smooth data. Assume, as t → ∞, a_C(t) → K in (0,1), and ∫_t^{t+1}ζ_Cds → −√K (or → +√K). Then κ is not an integer, θ → θ_K (or −θ_K) uniformly on a collar [−d,s₂], and trapped spheres accumulate at O. In particular O is not naked.

*Proof.* Take the first sign.
- *Step 1.* (H2) holds, and (H3) holds with every c < 1−K from some time on. Theorems 1 and 2 give uniform bounds for all derivatives on [−d,s₂]. Here d and s₂ depend on m. Fix one integer m ≥ 4 with (m−2)(1−K) > 2. Then (m−1)c > 1 for c near 1−K, and m−2 > κ+1, because κ+1 = 1/(1−K).
- *Step 2: ζ.* For each L, ∫_t^{t+L}ζ_C² = ∫a_C − [log(1+a_C)] → KL, and ∫_t^{t+L}ζ_C → −kL (first for integers L, then for all L by Cauchy–Schwarz on short intervals and by the first limit). So ∫_t^{t+L}(ζ_C+k)² → KL − 2KL + KL = 0. The convergence to −k is strong in L² on windows. (For non-integer L: on each unit window ∫(ζ_C+k)² → 0 already, and this is sufficient.)
- *Step 3: limits.* Let t_n → ∞. θ(t_n+·,·) is bounded in C^{m−1} in σ, and θ_t = W(aθ+ζ) − (1−W)θ_σ is bounded in L² on windows. By Arzelà–Ascoli a subsequence converges in C^{m−2} in σ, locally uniformly in t, to a solution θ_∞ on ℝ×[−d,s₂] with a_C = K, ζ_C = −k, θ_∞ in C^{m−2,1}, with uniform bounds.
- *Step 4: jets.* On C, θ₀′ = Kθ₀ − k. The only bounded solution on ℝ is 1/k. Suppose the jets below order j are constant. By (3.1) on C, θ_j′ = ((j+1)K−j)θ_j + F_j with constant F_j. If κ ≠ j, the only bounded solution on ℝ is constant, and it is the jet of θ_K. If κ = j, boundedness needs F_j = 0. Then a stationary formal solution without logarithm exists up to order j, against 4.1. So κ is not an integer, and all jets up to order m−2 agree with θ_K.
- *Step 5: equality.* So δ = θ_∞ − θ_K satisfies abs(δ) ≤ C abs(σ)^{m−1}, uniformly for t in ℝ. Take p = m−2 > κ. So K − p(1−K) < 0, and sup over ℝ of E is finite. On abs(σ) ≤ s₃ the inequality 3.4.3 holds with R = 0 (θ_K is an exact solution, and all quantities are bounded). Rays move away from C in both directions, so backward rays stay in abs(σ) ≤ s₃. Integrate q = abs(δ)abs(σ)^{−p} from −T to t:
  q ≤ e^{−ν(t+T)}sup E + Cs₃ sup E.
 sup E is finite. Let T → ∞, and take Cs₃ < 1. So E = 0 and θ_∞ = θ_K for abs(σ) ≤ s₃. Every sequence t_n has such a subsequence with the same limit. So θ → θ_K uniformly there.
- *Step 6: trapped spheres.* Rescale to r_C = 1 at time t. Solve the characteristic problem with data on C, times [t,t+L], and on the outgoing cone, 0 ≤ σ ≤ s₃. For the limit data the solution is θ_K continued. In double-null coordinates it is regular with r > 0 up to and slightly beyond its trapped sphere, which it reaches for a finite L (along v = const, the similarity variable increases without bound). The data converge: φ on C in H¹ (Step 2), θ and a uniformly on the outgoing cone. The characteristic problem with r > 0 depends continuously on such data, and ∂_vr with it. So ∂_vr < 0 at a sphere of the original solution, for all large t, with r of size e^{−t}. ∎

4.4 **Theorem 4: self-similar limits [PROVED, same inputs].** Let O be a first singular point of smooth data. Assume that for some d* > 0 and some 0 < K < 1
 (4.1) μ(t,σ) → μ_K(σ) as t → ∞, for almost every σ in (−d*,0),
where μ_K is the mass ratio of the self-similar interior with field shift k = √K and a regular center (any regularity at C). Then:
- (i) this interior is C^∞ at C. So K = 1/3, or K > 1/3 with κ in some (n,n+1) from the smooth list. The k-family with 0 < K < 1/3 is excluded;
- (ii) trapped spheres accumulate at O, and O is not naked.

*Proof.*
- *Step 1: a_C → K.* m increases in r, and μ_K is continuous with μ_K(0) = K/(1+K). From m_C ≥ m(σ): liminf μ_C ≥ e^{σ}μ_K(σ). From the criterion for the spheres σ and 0: μ_C ≤ e^{σ}μ(t,σ) + 2c₁·2abs(σ)log(1/abs(σ)). Let t → ∞, then σ → 0. So μ_C → K/(1+K), and (H2), (H3) hold.
- *Step 2: limits.* As in 4.3, Step 3, each sequence has a subsequence with θ → θ_∞ in C^{m−2} on ℝ×[−d,0]. (On the interior side only Theorem 1 is used. ζ_C converges weakly in L², which is sufficient to pass to the limit in (2.1) and (2.2), because ζ enters linearly and θ, a, W converge locally uniformly.) By (4.1) and (2.2), θ_∞² = a_σ/(1+a) + a = θ_{int}², where θ_{int} is the profile of the self-similar interior and θ_{int}(0) = ±1/k ≠ 0.
- *Step 3: (i).* So abs(θ_{int}) is C^{m−2,1} near σ = 0. If the interior is not on the smooth list, θ_{int} contains c·abs(σ)^κ with c ≠ 0, or σⁿlog abs(σ) with a nonzero coefficient (SECOND_READ.md 3.3 for K < 1/3; by definition of the list for K > 1/3; COUNTING.md 4.1.3 for integers). For m−2 > κ+1 this is a contradiction.
- *Step 4: (ii).* θ_∞ is continuous and abs(θ_∞) ≥ 1/(2k) near C. So its sign is constant in t and σ, and θ_∞ = ±θ_{int} near C. Then (2.1) at σ = 0 gives 0 = Kθ_C + ζ_C, so ζ_C = ∓k. A change of the sign between late times is impossible, because θ_C is continuous and abs(θ_C) → 1/k. So the hypothesis of Theorem 3 holds. ∎

4.5 **Theorem 5: a sequence of scales [PROVED].** Assume (H2) and (H3) for all t ≥ t₀. Assume that for some t_n → ∞ and every T > 0, μ(t_n+t,σ) → μ_K(σ) for almost every (t,σ) in (0,T)×(−d*,0). Then (i) of Theorem 4 holds, and trapped spheres accumulate at O.
*Proof.* A subsequence of the collars converges on [0,∞)×[−d,s₂] by Theorems 1 and 2. As in 4.4 the limit has the exact smooth self-similar interior for t ≥ 0, and it is C^{m−2,1} across C. So on σ ≥ 0, θ_∞ − θ_K = O(σ^{m−1}) at t = 0, with m−1 > max(κ,1). SS_EXTERIOR.md Theorem 4.2 (REVIEW_THREE.md 5.4) applies to the limit solution. It gives a trapped sphere at a finite time L. The step to the original solution is Step 6 of 4.3, at t = t_n. ∎
- *Can the global (H2), (H3) be weakened?* Yes, for (i). By (3.3) it is sufficient that they hold on [t_n−T_n,t_n+T] with T_n ≥ C log(2+M(t_n−T_n)), where M is the size of ∂_σ^mθ in the interior collar at the start of the window. (For the trapped spheres one also needs the same for the exterior derivatives next to C.) For a sequence of scales with a shorter window I have no proof. A rough self-similar limit along such sparse scales is OPEN.

4.6 **Amplitude lines [PROVED].** Let s be an amplitude on any line of smooth data, and let its first singular point have a self-similar limit in the sense of (4.1). Then s is in B. B is open. So these amplitudes are at positive distance from N.
- They need not be isolated. Ordinary collapse gives the limit K = 1/3 on open sets (ANALYTIC.md 3.5 [NUMERICAL]; SMOOTH_CASE.md 2.8.1).
- So hypothesis (L) of SHARP2.md 5.1 can be replaced by the weaker one: "each naked datum has a limit, and this limit is self-similar or echoing with non-monotone blueshift". Theorem 2 of SHARP2.md then holds with the same proof. The self-similar case is empty.

4.7 **Christodoulou's 1994 examples.** They have K < 1/3 and θ = 1/k + c abs(σ)^κ + …, c ≠ 0. By Theorem 4, smooth data do not approach them, also not in the weak sense (4.1). There is no conflict with the 2026 stability theorems for these solutions [arXiv:2605.16235, abstract]: a smooth perturbation of the rough datum is still rough at C.

4.8 **Echoing cone data [PROVED].** Let (a_C,ζ_C) be asymptotic to a P-periodic pair (a_p,ζ_p) (a uniformly, ζ in L² on unit windows), with 0 < ⟨a_p⟩ < 1, and (j+1)⟨a_p⟩ ≠ j for all integers j ≥ 1. Then the collar tends to the unique periodic collar with these cone data that is smooth at C. If the smooth periodic exterior has a trapped sphere at finite σ, trapped spheres accumulate at O. In every case an echoing limit that is not smooth at C is excluded.
*Proof.* Steps 3 to 6 of 4.3, with periodic linear equations in Step 4. Their mean rates (j+1)⟨a⟩ − j are not zero, so the bounded solution on ℝ is unique, and it is periodic. In Step 5 rays move outward by the factor e^{(1−⟨a⟩)P} per period, so one uses regions of the type 3.4.5. ∎ (For fields that change sign after P/2 the condition on j is not needed, SECOND.md 2.5.2.)

## 5. How long smooth data can follow a rough limit

5.1 **Proposition [PROVED].** Let K be such that the self-similar interior is not smooth at C, and m > κ+1. There are ε₁ > 0 and C, depending on K and m, with this property. If abs(μ − μ_K) ≤ ε₁ on [t₁,t₁+T]×[−d*,0], then T ≤ (1/ν)log(2+M(t₁)) + C, for every ν < (1−K)(m−κ), with ε₁ and C depending on ν.
*Proof.* By 4.4, Step 1, abs(a_C−K) is small, so (H2), (H3) hold on the window with c near 1−K and C₀ = O(1). In 3.3 the rate is ν₀ up to small errors, where 2ν₀ is replaced by (m+1)c−1, which tends to (m+1)(1−K) − 1 = (1−K)(m−κ). (The factors ½ in 3.3 can be replaced by any factor below 1.) After the time T the bound is a constant B. On [−d,0] the functions with abs(∂_σ^jθ) ≤ B, j ≤ m, form a compact set in C⁰. The rough profile has a positive distance from it, also for μ, by 4.4, Step 3. ∎

5.2 **Smoothing width.** Smooth the rough datum over the relative width w. Then M(t₁) ≤ Cw^{κ−m}. So T ≤ ((m−κ)/ν)log(1/w) + C, and (m−κ)/ν can be taken as close to 1/(1−K) as desired. This rate is sharp: by domain of dependence, the solution on rays v ≤ V(1−Cw) is the exact rough one, and 1−v/V = w corresponds to r_C ~ w^{1/(1−K)}.

## 6. Singular points without a known limit

6.1 **Compactness: what is true.** The natural scale-invariant quantity is TV(t) = ∫₀^{r_C}abs(∂_rh)dr = ∫₀^∞abs(w)dξ, with h = ∂_r(rφ), x = r/r_C, ξ = −log(1−x), w = ∂_ξh = (1−x)∂_xh.
- 6.1.1 *Lower bound* [PROVED, given the small-variation theorem, 7.2, and (X)]. TV(t) ≥ ε₀ for every t before O, with a universal ε₀.
- 6.1.2 *Upper bound.* I found no theorem that sup_tTV(t) < ∞ for a first singular point of smooth data. The bound (3.3) controls only the part in the collar, and only under (H2), (H3). **This is the first missing step.** If TV(t) → ∞, no scale-invariant compactness is available.
- 6.1.3 *If sup TV < ∞.* Helly's theorem gives h(t_n,·) → h_∞ almost everywhere and in L¹. Three losses are possible: (a) variation concentrates at the center, at scales much below r_C; (b) variation spreads over long intervals of ξ next to C, as in weak interiors; (c) constants φ_n → ±∞, which are removed by a field shift. Theorem 1 excludes (b) under (H2), (H3). I have no argument against (a) at a given time t_n. So a nonzero limit is not proved in this class.
- 6.1.4 **Proposition [CONDITIONAL on (H2), (H3), (X), and sup_{t,x}(abs(∂_xh)+abs(∂_x²h)) < ∞].** For every t_n → ∞ a subsequence of the translated interiors converges to an interior that exists for all t in ℝ. The convergence of h (up to a field shift) is in C¹ in x. The limit has a regular center, the same bounds, is C^∞ near C with uniform bounds, and is not flat: its TV is at least ε₀ at every time.
 *Proof.* h − φ_C and ∂_xh are uniformly Lipschitz in x. Along rays, Dh and D∂_xh are bounded in L² on windows, since they are given by θ, a, W, ζ and ∂_xh, and ζ is an integral of θ over the cone. Arzelà–Ascoli gives convergence in C¹. The equations in integrated form pass to the limit. TV is continuous in C¹, and TV(t_n+t) ≥ ε₀ by 6.1.1. ∎
 By UNIFORM.md Theorem 2, also a ≥ a_* > 0. The hypothesis on ∂_xh and ∂_x²h is proved here only in the collar.
- 6.1.5 This is the same situation as in parabolic blow-up at a bounded rate, where limits are ancient or eternal solutions, and as the critical elements of Kenig and Merle, which are precompact up to scaling.

6.2 **Must a limit be self-similar or echoing? No, not by compactness.** The limits are eternal solutions with bounded scale-invariant norm. The limit set Ω is compact, connected, and invariant under time translation. It contains a minimal invariant subset. This can be a point (self-similar), a circle (echoing), or a more complicated set.

6.3 **Test of the first calculation proposed in IDEAS_ASTRA.md 3.3.1.** From (2.1) to (2.3),
 (6.1) ∂_tN = −(1−N) + (1−W)Nθ² + WNζ² (checked by `algebra.py`).
For an invariant measure this gives, for every weight, ⟨∫x^p(1−N)⟩ = ⟨∫x^pN(Wζ² − (W−1)θ²)⟩.
- Near C and near the center W > 1, so the right side is a difference of two squares. It is an identity and has no sign. It gives no rigidity.
- A strictly monotone, scale-invariant quantity that is constant only on self-similar solutions **cannot exist** on a class that contains an echoing solution, because it would be periodic and strictly monotone there. So the role of energy flux in the wave map proofs has no direct replacement. PROVED (one line).

6.4 **Why the simple rigidity statement is probably false.** Solution 2 has 3 growing modes, and solution 1 has 1. Numerically, data near a slice of solution 2 or 3, tuned with one amplitude, leave it and end at solution 1 (SHARP2.md 6.6). In the limit of data closer and closer to solution 2, one expects eternal interiors that tend to solution 2 as t → −∞ and to solution 1 as t → +∞. They are bounded, smooth, without trapped spheres, and neither self-similar nor echoing. FORMAL (it needs the unstable manifold and the crossing with the stable manifold).
- The same objection applies to the statement in IDEAS_ASTRA.md 3.3, for orbits that start at a smooth self-similar solution with several growing modes.
- For one given singular point the limit set is chain recurrent. So single connecting orbits do not occur there, but cycles of connecting orbits are not excluded by this argument.

6.5 **Cleanest conjecture.**
- (R1) *Every* interior on t in ℝ that is recurrent in t, has a regular center, no trapped sphere, and bounded ∂_xh and ∂_x²h, is flat, self-similar, or echoing, up to symmetries.
- (R2) These solutions can be ordered so that every connecting orbit goes strictly down (no cycles).
- *Consequence* [PROVED, standard]. Assume (R1), (R2), that the nonflat solutions in (R1) with a given bound are finitely many up to symmetry and are isolated invariant sets, and the hypotheses of 6.1.4. Then the limit set of each first singular point is one of these orbits. Reason: Ω is compact and chain transitive. With finitely many isolated invariant sets and no cycles (a Morse decomposition), a chain transitive invariant set is contained in one of them.
- Then Section 4 excludes the self-similar case for naked points, and SHARP2.md Theorem 1 gives countability, if the echoing solutions have non-monotone blueshift.

6.6 **What is provable now.** (R1) for weak interiors, without recurrence: *an eternal interior, t in ℝ, with abs(∂_xh) ≤ M and sup abs(w) ≤ ε₀ (absolute) is flat* [PROVED: ECHOING.md 3.1 with limsup replaced by the supremum. Trace a ray back by τ: abs(w) ≤ Me^{−(1−Cl²)τ} + Cl³. Let τ → ∞. So l ≤ Cl³, and l = 0]. For strong interiors nothing is proved.

6.7 **Comparison with known theorems** [statements from abstracts and search summaries only]. Kenig–Merle: compactness up to scaling plus rigidity. Jendrej–Lawrie, arXiv:2106.10738: every finite energy equivariant wave map resolves, continuously in time, into harmonic maps and radiation; k = 1 is due to Duyckaerts, Kenig, Martel, and Merle. Jia–Kenig, arXiv:1503.06715: a version along a sequence of times. These proofs use a conserved energy at the critical scaling, or a flux through the cone that tends to zero. Here the mass is not scale invariant, and the flux through C per unit t does not tend to zero: ∫ζ_C² = ∫a_C + O(1).

6.8 **The complexity bound of IDEAS_ASTRA.md 3.3.2.** If blocks have ratio ρ, each block contains a decrease with a fixed margin, and histories are coded **including the accumulated additive constant** with accuracy below the margin, then Step 2 of SHARP2.md Theorem 1 excludes separations in (τ₀ρ^{M+1},τ₀ρⁿ] inside one code class. So dim_box v_*(E_n) ≤ limsup log N(M)/(M abs(log ρ)). PROVED UNDER (E_c) and these hypotheses. If the exponent is below 1, the labels contain no interval, so v_* is not continuous on any interval of such amplitudes. This is a statement on labels and not on the measure of amplitudes.

## 7. Weak interiors

7.1 **Theorem 6 [PROVED, given 2.2, 7.2, and (X)].** There is a universal ε_* > 0 such that for every first singular point O of smooth data, limsup_{t→∞}sup_ξabs(w(t,ξ)) ≥ ε_*.
*Proof.* Suppose sup_ξabs(w) ≤ ε for t ≥ t₁. From θ = x^{−1}∫₀^xx′∂_xh dx′, abs(θ) ≤ ε(1+ξ). So a_C ≤ Cε² (μ_C ≤ ∫₀¹θ²dx). For ε small, (H2) and (H3) hold with A = 1, c = 1/2, C₀ = 0. Theorem 1 with m = 2 gives abs(θ_σ), abs(θ) ≤ B_* in the collar for t ≥ t₂, with a **universal** B_* and a universal d. h_σ = θ_σ + θ. So abs(w) ≤ min(ε, 2B_*e^{d}e^{−ξ}) for all ξ beyond a universal ξ₀, and
 TV(t) ≤ ε(ξ₀ + 1 + log(1+2B_*e^d/ε)) → 0 as ε → 0.
For ε < ε_* this is below ε₀ of 7.2. This contradicts 7.2. ∎

7.2 **Input.** Christodoulou 1993, Theorem 6.2, as quoted in Luk–Oh, arXiv:1402.2984, Theorem 5.12 [read there]: if λ = 1/2 on an initial outgoing cone and the total variation of ∂_v(rφ) is below a universal ε₀, the solution is future complete, with 1/3 ≤ λ ≤ 1/2.
- *Use.* Take the cone at time t as initial cone. Keep h on [0,r_C] and continue it by a constant. The total variation is TV(t)/2. The solution in the past of O does not change. Since λ ≥ 1/3, the blueshift K is bounded up to C. By (X) the smooth solution extends beyond O. So O is not a singular point. This also proves 6.1.1.

7.3 **Consequences.**
- The weak interiors of ECHOING.md and UNIFORM.md 2.3 (repeating or not) are never limits of smooth data, and smooth data do not approach that class. The question in UNIFORM.md, if a smooth non-repeating weak interior exists, has the answer no.
- ε_* is not explicit. The first echoing solution has sup abs(w) = 12.5 (ECHOING.md 3.2).
- This improves UNIFORM.md Theorem 2 for this purpose: no bound on ∂_xh or ∂_x²h is assumed.

## 8. Numerical probes (`limits/`)

8.1 **Exit from rough self-similar data** (`exit.py`; datum of SHARP2.md 11, Gaussian width w, amplitude 1, 800 and 1600 rays). Exit = first label at which the slope of K_c differs by 20 % from the run with the unsmoothed datum.

| K | w | (1 − label)/w at exit | r_C at exit, 800 and 1600 rays |
|---|---|---|---|
| 0.2 | 1e−2 | 0.58 | 2.912e−3, 2.912e−3 |
| 0.2 | 1e−3 | 0.56 | 1.590e−4, 1.591e−4 |
| 0.2 | 1e−4 | 0.56 | 9.10e−6, 9.12e−6 |
| 0.1 | 1e−2 | 1.70 | 1.321e−2, 1.321e−2 |
| 0.1 | 3e−4 | 1.34 | 2.128e−4, 2.129e−4 |
| 0.1 | 1e−4 | 0.49 | 2.146e−5, 2.147e−5 |

- Slope d log r_C/d log w: 1.254 for K = 0.2 (five widths, both grids; predicted 1/(1−K) = 1.250). For K = 0.1 it is 1.35 over all widths and 1.18 without the last one (predicted 1.111). There the exit label jumps from 1.3w to 0.5w at the last width, because the 20 % condition is met at a different place. So K = 0.1 agrees only roughly.
- This run mainly confirms domain of dependence. It does not test the upper bound 5.1 for data that are tuned to stay longer.

8.2 **After the exit** (`leave.py`, part C). With the amplitude tuned to the threshold, the first singular ray moves to V between 1.01 and 1.57. sup of abs(∂_σθ) on −0.2 ≤ σ ≤ 0, at times more than 2 units after the start:

| K | w = 1e−2 | 3e−3 | 1e−3 | 3e−4 | 1e−4 |
|---|---|---|---|---|---|
| 0.1, 800 rays | 1.80 | 1.73 | 2.47 | 3.74 | 4.65 |
| 0.1, 1600 rays | 1.43 | 1.72 | 1.54 | 6.79 | 8.08 |
| 0.2, 800 rays | 1.99 | 4.62 | 4.97 | 0.60 | 6.93 |
| 0.2, 1600 rays | 1.90 | 1.64 | 1.56 | 1.94 | 2.15 |

- Early values reach 0.4 to 17. For K = 0.2 at 1600 rays the late value is 1.6 to 2.2 for all widths, as Theorem 1 predicts (a late bound that does not depend on the data).
- The grids do not agree for K = 0.1, w ≤ 3e−4, and for K = 0.2 at 800 rays. These entries are not resolved. The second derivative is not resolved in general.
- That these runs then follow the known threshold solution was measured in SHARP2.md 11.2 and not repeated.

8.3 **Exterior with constant cone data** (`collar.py`). θ(t₀,σ) = 1/k + bσ + cσ² with random b, c. These data are smooth and not self-similar.

| K | position of the trapped sphere, three random data | θ at σ = 0.01 |
|---|---|---|
| 0.1 | 0.0427, 0.0427, 0.0427 | 3.64072 (all three) |
| 0.2 | 0.0711, 0.0711, 0.0711 | 2.43698 (all three) |
| 0.3 | 0.0844, 0.0844, 0.0844 | 1.97815 to 1.97818 |
| 1/3 | 0.0850, 0.0850, 0.0850 (exact 0.08495) | 1.88428 to 1.88433 |
| 0.4 | 0.0785, 0.0787, 0.0786 | 1.7623 to 1.7630 |

 This agrees with Theorem 3 and with 4.2, also for K < 1/3.

8.4 **A probe that gave no information.** I fitted the decay of ∂_σθ on the ray v = 1 against the homogeneous rate 2K−1 of (3.1). The fit fails (`exit.log`: slopes −0.33 to +0.43 against −0.8 and −0.6). For these widths θ − 1/k ~ w^κ is not small, so the source F₁ dominates. The equation itself is checked by algebra. Parts A and B of `leave.py` have the same defect, and the exit columns in `leave.log` are wrong; use `exit.log`.

## 9. Referee report on IDEAS_ASTRA.md Section 3

| item | verdict | reason |
|---|---|---|
| 3.1 equations and (3.1) | CORRECT | Derived again; algebra to m = 6. "At most m−1" can be sharpened: the total count of derivatives is at most m−1 |
| 3.1 "a_C, ζ_C bounded" | CORRECT, not needed for ζ_C | (2.4) replaces it |
| 3.1 choice (m+1)c > 1 | CORRECT | The collar width does not depend on M, because a − a_C is controlled by (3.3) and not by derivatives. This point is essential, and the text does not state it |
| 3.1.1 (3.3) | CORRECT inside C for all short intervals; **not available** outside C for intervals that do not touch C | 3.2.1, remark. The lower bound of N follows from monotonicity of m |
| 3.1.1 (3.4) | CORRECT | Lemma 2 |
| 3.1.1 (3.5) | CORRECT AFTER REPAIR | Factor 1 + abs(ζ_C) is needed; it is integrable on windows |
| 3.1.1 "first maximum" | CORRECT AFTER REPAIR | The rate is negative only on average. Use the integral inequality 3.3.4 |
| 3.1.2 moving width | CORRECT | F(t)−F(s) ≥ (c/2)(t−s)−C gives the lower bound for d. The region of backward rays (3.3.1) is simpler |
| 3.1.3 smooth collar, exclusion of the rough family | CORRECT AFTER REPAIR | Interior: Theorem 1. Exterior: needs the separate proof of Theorem 2. "a_C → k²" with "bounded cone fields" is sufficient |
| 3.1.3 transfer of the trapped sphere | CORRECT | Theorems 3 and 4 |
| 3.2 one sequence of scales | CORRECT under (H2), (H3) for all late times | Theorem 5. Convergence forward in time is sufficient. Without the global window bound: OPEN (4.5) |
| 3.2 same argument for echoing limits with trapped exterior | CORRECT AFTER REPAIR | 4.8 |
| 3.2 remark on SHARP2 | CORRECT | – |
| 3.3 "compactness alone does not give a periodic limit" | CORRECT | 6.2 |
| 3.3 proposed rigidity statement | probably WRONG as stated | 6.4. Restrict to recurrent interiors |
| 3.3.1 averaged moments | the identity is (6.1); it has no sign | No coercive form found. The test quantity 2a−1+θζ: UNCHECKED |
| 3.3.2 dimension bound | CORRECT AFTER REPAIR | The additive constant must be part of the code (6.8) |
| 3.3.2 sparse echoing limits are insufficient | CORRECT | – |
| 3.4 flatness and scales | CORRECT | Rederived in 10.2 |
| 3.4.1 bootstrap | CORRECT AFTER REPAIR | Theorem 7. The interaction with the smaller shells is harmless: only sup abs(f) on v ≤ v_n enters. Needed: p > 2q+2 (their p > 2q+3 is sufficient) |
| 3.4 "when the mean blueshift approaches one" | too short as a summary | (3.6), and a background exterior of fixed width, are also needed |
| 3.5 isolation | UNCHECKED (program, no claim to verify) | – |

## 10. Flat exterior perturbations when the mean blueshift tends to 1

10.1 **Theorem 7 [PROVED; input 2.2].** Notation of ROUTE_TRAP.md 4.1: v = 0 on C, λ = ∂_vr, γ = ∫a_C, B(t) = t − γ(t). Assume
- (A1) a_C and θ_C are bounded for t ≥ t₀;
- (A3) the background exists for 0 ≤ σ ≤ σ₀, with θ bounded;
- (A4) there are t_n → ∞ with B(t_n) = max_{t₀≤t≤t_n}B, B(t_n) → ∞, and B(t_n) + log t_n = o(γ(t_n)).

Then there is f in C^∞, zero for v ≤ 0 and flat at v = 0, such that for each ε ≠ 0 the data w₀ + εf (w = r∂_vφ on the initial cone) give trapped spheres that accumulate at O.

10.2 *Proof.* Let q = 1, p = 5. Put v_n = e^{−B(t_n)}t_n^{−p}, A_n = e^{−γ(t_n)}t_n^{q}. Pass to a subsequence with v_{n+1} < v_n/4 and A_n decreasing. f = ΣA_nψ(v/v_n), ψ a smooth bump on [1/2,1].
- *Flat.* A_nv_n^{−j} = exp(−γ(t_n)+jB(t_n))t_n^{q+pj} → 0 for each j, by (A4). So all derivatives tend to 0 as v → 0.
- *Envelope.* abs(f) ≤ CA_n for v ≤ v_n. The proof uses only this and the size of f on the shell v ~ v_n.
- *Contradiction hypothesis.* Suppose that for some v̄ > 0 there is no trapped or marginal sphere for v ≤ v̄. Index 1 is the new solution, 2 the background. Consider n large, v ≤ v_n, t₀ ≤ t ≤ t_n.
- *Collar.* The criterion with S₁ on C (this is Christodoulou's (2.12)) gives ∫₀^σθ₁² ≤ Cσlog(1/σ). As in Lemma 1, a_i − a_C, W_i − 1 = O(σlog(1/σ)). So D log σ = 1 − a_C + O(σ log(1/σ)), and as long as σ is small,
  σ_i(t) ≤ Cve^{B(t)} ≤ Cv_ne^{B(t_n)} =: Cσ_n, σ_n = t_n^{−p}.
 This is where the record condition is used. The accumulated error is O(t_nσ_nlog(1/σ_n)) → 0. So the bound holds up to t_n, σ_i(t_n) ≈ σ_nv/v_n, and λ_i = λ_i(t₀)e^{−γ(t)}(1+o(1)).
- *Differences.* Let L(t) = A_ne^{γ(t)}. It is nondecreasing, and L(t_n) = L_n = t_n^{q}. Bootstrap assumption: abs(Δw) ≤ C₃A_n and ℓ = abs(Δlog λ) ≤ 1. Let ℓ*(t) be the supremum of ℓ up to t. Then abs(Δθ) ≤ C(L+ℓ*), abs(θ₁) ≤ C(1+L). At equal (t,v), integrate the v-equations (4.2) of ROUTE_TRAP.md. By Gronwall with ∫(1+θ_i²)dσ ≤ Cσ_nlog(1/σ_n),
  abs(Δa) + abs(ΔW) + abs(Δζ)/(1+abs(ζ_C)) ≤ Cσ_n(L+L²) + Cσ_n(log(1/σ_n)+L)ℓ*.
 ∂_tlog λ = −aW gives ℓ*(t) ≤ Ct_nσ_n(L+L²) + Ct_nσ_n(log(1/σ_n)+L_n)ℓ*(t). The last factor is O(t_n^{1+q−p}log t_n) → 0. So ℓ*(t) ≤ Ct_nσ_n(L(t)+L(t)²) ≤ Ct_n^{1+2q−p} → 0.
- *Transport.* ∂_tw = λζW. So abs(∂_tΔw) ≤ Ce^{−γ(t)}(1+abs(ζ_C))t_nσ_n(L+L²) = C(1+abs(ζ_C))t_nσ_nA_n(1+L(t)). Integrate with (2.4): abs(Δw − εf) ≤ Ct_n²σ_n(1+L_n)A_n ≤ Ct_n^{2+q−p}A_n = o(A_n). The bootstrap closes.
- *End.* At t_n, on the part of the shell where abs(ψ) ≥ ½max abs(ψ), abs(θ₁) ≥ c abs(ε)L_n − C. So ∫θ₁²dσ ≥ c_εσ_nL_n² = c_εσ_nt_n^{2q}. The criterion gives at most Cσ_nlog(1/σ_n) = Cpσ_nlog t_n. This is a contradiction for large n. So a trapped or marginal sphere exists with v ≤ v̄, for each v̄ > 0. A sphere just after a marginal one is trapped. For fixed t, small v is untrapped. So trapped spheres tend to O. ∎

10.3 **Scope.** (A4) forces γ(t_n)/t_n → 1. Every fixed self-similar or echoing solution has B ≥ ct − C, so it does not satisfy (A4). In the regime (A4), (H3) fails, so Theorem 2 does not supply (A3). No example is known. If B(t_n) stays bounded along the records, the rays v > 0 stay near C, and the theorem says nothing.

## 11. Which singular points of smooth data are covered

(E_c), (X): SHARP2.md 2.2. "Naked" = first singular point, no trapped sphere.

| class of first singular point | conclusion | argument | status |
|---|---|---|---|
| rough self-similar limit (k-family; all K not on the smooth list), full family | does not occur | Theorem 4 | **PROVED** (input: 1991 criterion) |
| smooth self-similar limit, full family | trapped, not naked | Theorem 4 | **PROVED** (inputs 2.2, 4.2) |
| constant cone data in the limit, any interior | trapped, not naked | Theorem 3 | **PROVED** (same) |
| self-similar limit along one sequence of scales | rough: does not occur; smooth: trapped | Theorem 5 | CONDITIONAL: (H2), (H3) for all late times |
| rough echoing limit | does not occur | 4.8, Theorem 1 | **PROVED** (⟨a⟩ < 1, a_C bounded) |
| weak interiors, echoing or non-repeating | do not occur | Theorem 6 | **PROVED** (inputs 2.2, 7.2, (X)) |
| smooth echoing limit, non-monotone blueshift | countable on each line | SHARP2.md Theorem 1 | CONDITIONAL: (X), (E_c). Property itself NUMERICAL for solutions 1 to 3 |
| smooth echoing limit with trapped smooth exterior | trapped | 4.8 | PROVED; no example known |
| smooth echoing limit, naked exterior, monotone blueshift | – | – | OPEN; no example known |
| strong, bounded, no single limit (recurrent or cycles) | labels: dimension bound only | 6.8, SHARP2.md (3.4) | OPEN; 6.8 CONDITIONAL |
| a_C → K, but ζ_C changes sign again and again with bounded gaps | – | the limit is not stationary | OPEN (belongs to the previous row) |
| (H3) fails: mean blueshift → 1 on long windows | flat exterior perturbations trap | Theorem 7 | CONDITIONAL: (A1), (A3), (A4) |
| (H2) fails, or the scale-invariant variation is unbounded | – | – | OPEN |

11.1 **Combined statement [CONDITIONAL on (X), (E_c)].** If every naked datum has a limit that is self-similar or echoing, and all smooth echoing limits have non-monotone blueshift with countably many pairs (ρ,β), then N is closed and countable on each line through 0. The self-similar part of the hypothesis is now used without any extra assumption.

## 12. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 survives a second reader | 90 % |
| Theorem 2 survives (possibly with small repairs) | 85 % |
| Theorems 3 and 4 survive | 84 % |
| Theorem 5 / Theorem 6 / Theorem 7 survive | 82 % / 85 % / 80 % |
| Rough limits are also impossible along sparse scales without (H3) | true 75 %, proved in one to two years 15 % |
| (H2) holds for every first singular point of smooth data | true 75 %, proved 10 % |
| sup TV < ∞ for every first singular point of smooth data | true 65 %, proved 3 % |
| (R1) true / proved | 45 % / below 1 % |
| Every smooth naked point has a self-similar or echoing limit | true 60 %, proved 2 % (as in SHARP2.md 13.7) |
| Censorship for smooth data in this model from this route | below 2 %, unchanged |

12.1 The new results remove one of the two gaps, limits that are self-similar. The second gap, no known limit, is the harder one, and it is only made more precise here.

12.2 **Next steps.** (i) Second reading of 3.3.3, 3.4.2, and 4.3 Steps 4 and 5. (ii) A proof of (H2). (iii) The interior version of the collar bound: do rays leave the collar for the center in a bounded time? This would remove the hypotheses on ∂_xh in 6.1.4. It is not automatic, because on solution 2 the function B − x changes sign inside C (SECOND.md 3.2).

## 13. Literature check (short)

- Criterion 2.2: read in Christodoulou 1999 (local copy). The 1991 original was not opened.
- Small-variation theorem: read as quoted in [arXiv:1402.2984](https://arxiv.org/pdf/1402.2984), Theorem 5.12.
- Rigidity and resolution: [arXiv:2106.10738](https://arxiv.org/abs/2106.10738) (abstract), [arXiv:1503.06715](https://arxiv.org/pdf/1503.06715v1) (search summary).
- Rough self-similar solutions: [arXiv:2605.16235](https://arxiv.org/abs/2605.16235), [arXiv:2508.07655](https://arxiv.org/abs/2508.07655), [arXiv:2210.11325](https://arxiv.org/abs/2210.11325) (abstracts or summaries). The last one uses scalar field perturbations that vanish to high order at the singular point; it treats backgrounds of the k-family, and I did not check its regularity class at C.
- Two searches for a statement like Theorems 1, 3, or 4 (smooth data, self-similar limits excluded, regularity at the past cone) found none. This is not a complete search. No novelty is claimed. The idea of 3.1 is from IDEAS_ASTRA.md.
- Interpolation, Arzelà–Ascoli, Helly, Morse decompositions: standard [memory].

## 14. Not checked

- 14.1 No second reader.
- 14.2 Continuous dependence of the characteristic problem in Step 6 of 4.3 for φ in H¹ on C is standard for r > 0 and is not written out (same use as SHARP2.md 10.2, Step 3).
- 14.3 4.2 for K < 1/3 depends on a comparison without a second reader. It matters only for Theorem 3 with K < 1/3, not for Theorem 4.
- 14.4 4.8 is written briefly. 6.1.4 assumes two bounded derivatives in the whole interior.
- 14.5 No certified numerics. Section 8 uses one scheme and two grids.

## 15. Files (`limits/`, under 1 MB; run inside after `. ./env.sh` with `$PY`; algebra.py with `../.venv/bin/python`)

algebra.py (3.1, 6.3), exit.py and exit.log (8.1, 8.4), leave.py, leave.log, out/ (8.2), collar.py and collar.log (8.3).

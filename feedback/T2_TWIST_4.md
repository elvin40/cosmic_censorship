# T²-symmetric vacuum data with twist on T³, part 4: (R) for generic data in the C² topology, and an exact bounded type III solution (2027-01-02)

**Link to WCC/SCC:** strong cosmic censorship (SCC) in the restricted form (R) says: generic vacuum data on a closed 3-manifold have no extension (continuous metric, locally integrable connection) through a boundary chart whose past has bounded Kretschmann scalar 𝒦. For T²-symmetric data with twist on T³, T2_TWIST_3.md reduced (R) to one estimate, (E). This report attacks (E). Weak censorship is not treated.

**Result:** closes (R) at the contracting end of this class if "generic" is measured in the C² topology of the metric. Does not close it in the C^∞ topology. (All claimed, no review.)
1. *Theorem 4.* In the space of twisted data with metric in C² and second fundamental form in C¹, a residual set has this property: **𝒦 is unbounded in the past light cone of every angle.** So there is no boundary chart with bounded 𝒦 in its past. No estimate of z, J, or w is needed. For this topology (E) is true, because no angle satisfies its hypothesis.
2. *Smooth data.* For each Λ, the smooth twisted data with |𝒦| > Λ somewhere in every cone form a set that is open in C^∞ and dense in the C² topology. Density in C^∞ is not proved.
3. *Part 2 of the task is false as stated.* A complete bounded type III cone exists: the constant state z = 0, J = (±√6,0), w = 2. It is the metric (r²/x³)(dx²+dy²) − 2du dr + (3/2)x du², with 𝒦 ≡ 0.
4. *Theorem 6.* No twisted datum on T³ has an angle at which the state stays close to this type III state at all late times.
5. *Open:* parts 1, 3, and 4 of the task in the form "for generic data in the C^∞ topology". The exact remaining statement is (E^∞) in Section 6.

**Implication:** in this class, no failure of (R) with bounded 𝒦 is stable under perturbations that are small in C². A failure for an open set of smooth data must use a neighborhood that also restricts derivatives of the metric above the second order.

**Verdict: good** for (R) with C² genericity; **bad** for the route "type III limits do not exist"; **neutral** for (R) with C^∞ genericity, which stays open.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = campaign statement or standard theorem, used as stated; **[NUM]** = numerical, no error bounds; **[INFERENCE]**; **[OPEN]**.
[T2], [T2b], [T2c] = T2_TWIST.md, T2_TWIST_2.md, T2_TWIST_3.md. Scripts and logs: `t2_twist_4/`.

---

## 1. Notation and transport identities

Notation of [T2c]: τ = −ln R, Y = R√α∂_θ, D_± = ∂_τ ± Y, x = z−e_P, N the lapse of τ, Z_± = (z_P±J_P)+i(z_Q±J_Q), F = N⁴𝒦 = 8 Re tr Q², C(θ₀) the past cone of an angle, I(τ) its slice. Put P_± = YZ_±. A characteristic of D_+ or D_− is a null curve of the quotient.

> **Lemma 1 [PROVED, symbolic, `identities.py` (1) to (4)].**
> (1.1) D_±Z_± = ½(w−1)Z_± + ½Z_∓ + i Im Z_∓ (Z_±−1).
> (1.2) *Put W_± = P_± ∓ [¼Z_∓ + (i/2) Im Z_∓ (Z_±−1)]. Then D_±W_± = (w − 3/2 + i Im Z_∓)W_± + (a polynomial in z, J, w, without derivatives).*
> (1.3) *There are Ψ_± = P_± + (polynomial in z, J, w) and a polynomial F₀(z,J,√w) with* **F = −4 Re(Ψ₊Ψ̄₋) + F₀.**
> (1.4) **w − 3/2 − 2D_± ln N = ½(|x∓J|² + w).**
> (1.5) D_± ln w = 2 + ½w − ½|z∓J|².

*Use of (1.2).* The derivative of Z_∓ that enters D_±P_± is ±½D_±Z_∓ plus terms without derivatives. So it is absorbed in W_±.

Put Γ_± = exp∫(w−3/2)dτ, and I_±(p) = ∫(|x∓J|²+w)dτ. Both integrals are along the D_± characteristic from the slice τ = 0 to p. Let f_± be the start of this characteristic. By (1.4),

> (1.6) **Γ₊Γ₋/N⁴ (p) = N(f₊)^{−2}N(f₋)^{−2} exp(½I₊(p)+½I₋(p)).**

*Meaning.* By (1.2) the derivative of a short wave grows by the factor Γ_±. By (1.6) its curvature, in units of N⁻², never decreases.

> **Lemma 2 [PROVED].** *Let w ≥ w₀ > 0 on the slice τ = 0. There is T₀(w₀) such that I_±(p) ≥ τ(p)/2 for each p with τ(p) ≥ T₀.*

*Proof.* Put y = x∓J. Then |z∓J|² = |e_P+y|² ≤ 2+2|y|². So (1.5) gives D_± ln w ≥ 1+½w−|y|². Let T = τ(p), and suppose I_±(p) < T/2. For t ∈ [3T/4,T] it follows that ln w(t) ≥ ln w₀+t−T/2 ≥ ln w₀+T/4. Then ∫w dτ ≥ (T/4)w₀e^{T/4}, and this exceeds T/2 for T ≥ T₀(w₀). Contradiction. ∎

This holds for each twisted datum, at each angle, along each characteristic. It needs w > 0, so it uses the twist. It needs no bound on z, J, or w.

---

## 2. The space of data

𝒳 is the set of areal data on a slice R = R₁ (τ = 0 after scaling): U, A, ln α, G, H ∈ C², z ∈ C¹, a constant K ≠ 0, and a free constant in ln w. J is given by U and A, and ln w is given by the constraint ∂_θ ln w = (z·J)/(R√α). The only condition is the periodicity condition ∮(z·J)α^{−1/2}dθ = 0. The topology is C² for the metric and C¹ for the second fundamental form.

𝒳\* is the set of data in 𝒳 whose C¹ solution (z, J, ln α, ln w) exists for all τ ≥ 0.
- The equations for (Z₊, Z₋, ln α, ln w) form a diagonal hyperbolic system with one space variable. So solutions in C¹ exist locally and depend continuously on the data. [CITED, standard]
- So 𝒳\* is a countable intersection of open subsets of 𝒳. Hence 𝒳\* is a Baire space.
- All smooth twisted data, except flat Kasner data, are in 𝒳\*. [CITED: Isenberg–Weaver, quoted in [T2] 1.1]
- Smooth data are dense in 𝒳.

For Λ > 0 put **B_Λ = {d ∈ 𝒳\* : there is θ with |𝒦| ≤ Λ on C(θ)}.**

> **Lemma 3 [PROVED].** *B_Λ is closed in 𝒳\*.*

*Proof.* Let d_i → d and θ_i → θ. Each interior point of C(θ) for d lies in C(θ_i) for d_i, for large i. On compact sets of τ the curvature converges uniformly, because the metrics converge in C². ∎

---

## 3. Main theorem

> **Theorem 4 [PROVED].** *B_Λ has no interior in 𝒳\*, for each Λ. So there is a residual set 𝓡 ⊂ 𝒳\* such that for each datum in 𝓡, 𝒦 is unbounded on C(θ₀) for **every** angle θ₀. If the datum d is smooth, then it is a limit in the C² topology of smooth data outside B_Λ.*

*Proof.* Let d ∈ 𝒳\* and ε ∈ (0,1). We construct data d_k ∉ B_Λ at distance at most Cε from d.

*Step 0.* We may assume J ≢ 0 on the slice. If J ≡ 0, change U by a small function δU. With z fixed, the periodicity condition is one linear condition on (δU,δA). So admissible perturbations with J ≢ 0 exist.

*Step 1, perturbation.* Keep U, A, α, G, H, K, and J. Replace z_P+iz_Q by
 z_P+iz_Q + ε e^{ikθ}/(ikR√α) + t_k(J_P+iJ_Q), k ∈ ℕ.
The real number t_k is chosen so that the periodicity condition holds. Since ∮|J|²α^{−1/2}dθ > 0, t_k = O(1/k). Then ln w is given by the constraint, and it changes by O(1/k) in C⁰. So
 δZ_± = O(1/k), δP_± = εe^{ikθ}+O(1/k).
The distance to d is at most Cε for large k. If d is smooth, then d_k is smooth.

*Step 2, evolution to a fixed time T.* By (1.2), W_± satisfies a linear equation along D_± whose coefficients contain no derivatives. So the solutions for d_k have C¹ bounds on [0,T+1] that do not depend on k, as long as the C⁰ norms are bounded. The C⁰ distance to the solution of d is then O(1/k) by Gronwall's inequality, and continuation in τ closes this argument. Subtract the two equations (1.2). The functions W_± of d are uniformly continuous. So on [0,T+1]
 (3.1) δP_±(q) = ε G_±(q) e^{ikΘ_±(q)} + o(1), |G_±| = Γ_±, uniformly as k → ∞.
Here Θ_±(q) is the angle at which the D_± characteristic of the perturbed solution through q starts. G_± does not depend on k and is continuous.

*Step 3, curvature.* Fix q with τ(q) = T. The function Θ₊ is constant along D₊, and Θ₋ is constant along D₋. Their derivatives in the other characteristic direction have a positive lower bound on [0,T+1], independent of k. So (Θ₊,Θ₋) are coordinates. In a space-time ball of radius C_T/k at q, the pair of phases (kΘ₊,kΘ₋) takes all values mod 2π. Choose four points q_{ab}, a, b ∈ {1,−1}, at which εG₊e^{ikΘ₊} = aεΓ₊ and εG₋e^{ikΘ₋} = bεΓ₋, up to o(1). At these points the state and the unperturbed Ψ_± differ only by o(1). By (1.3) the alternating sum is
 (3.2) Σ ab F(q_{ab}) = −4 Re Σ ab(Ψ₊+aεΓ₊)(Ψ̄₋+bεΓ₋)+o(1) = −16ε²Γ₊Γ₋+o(1).
So at least one of the four points has **|F| ≥ 4ε²Γ₊Γ₋(q) − o(1).** This bound does not depend on the values of Ψ_± and F₀. No cancellation in tr Q² can avoid it.

*Step 4, conclusion.* N for d_k is uniformly close to N for d on [0,T+1]. By (1.6) and Lemma 2, one of the four points satisfies
 (3.3) |𝒦| ≥ c₀ε²e^{T/2} − o(1), c₀ = 2(max N(0,·))^{−4}, if T ≥ T₀.
Choose T with c₀ε²e^{T/2} > 2Λ, and then k large, uniformly for all angles of q. For each angle θ₀, C(θ₀) contains a ball of fixed radius around the point (T,θ₀). So |𝒦| > Λ somewhere in every cone, and d_k ∉ B_Λ.
With Lemma 3, 𝓡 = 𝒳\* ∖ ∪_{Λ∈ℕ}B_Λ is residual. ∎

> **Theorem 5 [PROVED from Theorem 4 and the first step of [T2c] Theorem 12]: (R) with C² genericity.** *Each datum in 𝓡 has no boundary chart at the contracting end with 𝒦 bounded in its past. This holds for each regularity of the extension, so also for continuous metrics with locally integrable connection.*

*Proof.* Let θ₀ be a limit of angles along a vertical curve of the chart. Each point (τ,θ₀) is in the quotient past of a late point of this curve. So 𝒦 is bounded on C(θ₀), which contradicts Theorem 4. ∎

*Comments.*
- *General Cauchy slices.* Data on another T²-symmetric slice in the development depend on the areal data homeomorphically in the same topology, on compact parts. So the slice R = R₁ is a normalization. [INFERENCE: not written out]
- *Every angle.* Theorem 4 treats all angles at once. It does not use density points, the set ∫w dτ < ∞, or a classification of limits.
- *Type of genericity.* 𝓡 is residual in a space of data of finite regularity, and most of its elements are not smooth. This is weaker than a residual set of smooth data in the C^∞ topology. A bound in C² does not see the third derivatives of the perturbation, which grow like k.

---

## 4. Part 2: an exact type III cone

> **Proposition 5 [PROVED, symbolic, `identities.py` (5) and (7)].** *(a) The only states with w > 0 that are constant in τ and θ are z = 0, J = (±√6,0), w = 2. There tr Q² = tr Q³ = 0, Q² ≠ 0, and Q³ = 0. So the curvature is of type III.*
> *(b) The corresponding metric, for x, r > 0, is*
> (4.1) ds² = (r²/x³)(dx²+dy²) − 2du dr + (3/2)x du², R² = (3/2)r²/x², |∇R|² = −3/(4x) < 0.
> *It is vacuum, with Killing fields ∂_y and ∂_u and nonzero twist. The areal slices fill the region x, r > 0, and (τ,Y-length) ranges over all of ℝ².*

*Proof of (a).* Set all derivatives in the state equations to zero. The equations are: ½wz_P = z_Q²−J_Q²; (½w−1)J_P = 0; (½w+z_P−1)z_Q = J_PJ_Q; (½w−z_P)J_Q+J_Pz_Q = 0; |z|²+|J|² = 4+w; z·J = 0.
- Let J_P ≠ 0. Then w = 2, J_Q = z_Pz_Q/J_P, and z·J = 0 gives z_P(J_P²+z_Q²) = 0. So z_P = J_Q = z_Q = 0 and J_P² = 6.
- Let J_P = 0. Then z_QJ_Q = 0. If z_Q = 0 ≠ J_Q, then z_P = w/2 and z_P² = −J_Q². If z_Q = J_Q = 0, then z_P = 0 and 0 = 4+w. If z_Q ≠ 0 = J_Q, then z_P = 1−w/2, and the energy condition gives w = −2. None of these is possible. ∎

The metric (4.1) is, as I recall it, Petrov's type III vacuum metric in the Robinson–Trautman class. [From memory, no source opened.]

**Consequences.**
- "No complete bounded type III cone exists" is **false**. For this state I(τ) has infinite length, so C(θ₀) is the whole quotient plane.
- The search in [T2c] 2.3 used random starts. It could not find one unstable state.
- On this cone 𝒦 ≡ 0, sup w = 2, and Q² ≠ 0. So bounded 𝒦 with bounded z and J does not imply w < 2, and it does not imply type N limits, without more hypotheses.

### 4.1 Instability, and exclusion on T³ for every datum

Linearize at J_P = j = √6. Write z = (p,S), J = (j+u,q), w = 2(1+ω). The equations are
 ṗ = −u′+p, u̇ = jω−p′, ω̇ = ω−ju, ω′ = jp, Ṡ = −q′−jq, q̇ = −S′+q+jS.
Modes e^{λτ+iξX} satisfy λ²−λ+6+ξ² = 0. So **Re λ = ½ for every wave number ξ.** The quadratic form
 (4.2) V = p²+u²+ω²−uω/j+S²+q²+Sq/j
is positive definite, and it satisfies **V̇+(flux)′ = V** [PROVED, `identities.py` (6)].

> **Theorem 6 [PROVED].** *There is ε₀ > 0 with this property. For no twisted datum on T³ and no angle θ₀ does the state on I(τ) stay within ε₀ of the type III state, in C¹ with respect to Y, for all late τ.*

*Proof.* Suppose that it does for τ ≥ n. Let D be the deviation. Work on the universal cover of the circle, with the coordinate X such that Y = ∂_X and X = 0 at θ₀. Let h be the right end of I(τ), and A(X) = ∫₀^X(1−½w). Then vertical curves have speed A(X), and
 (4.3) ḣ = A(h)−1.
1. *Weighted energy.* Let c(τ) be a causal curve in C(θ₀), at distance d(τ) from the ends of I(τ). Put 𝒱 = ∫e^{−μ|X−c|}V dX over I(τ). Motion of the center, the flux, and the quadratic errors change the rate by at most C(μ+ε₀). So for small μ and ε₀, 𝒱˙ ≥ ½𝒱−Cε₀²e^{−μd}. Since 𝒱 is bounded for all time,
 (4.4) 𝒱(τ₁) ≤ C∫_{τ₁}^∞ e^{−(τ−τ₁)/2}ε₀²e^{−μd(τ)}dτ.
2. *If both ends are infinite,* (4.4) gives D ≡ 0. Then J_P = ±√6 on the whole circle. But ∮J_PdX = 2∮dU = 0. Contradiction.
3. *Let one end be finite,* say h, and assume the bound |D| ≤ C₁ε₀e^{−cd}+δ on I(τ) for all τ ≥ n. This is true with δ = C₁ε₀. Then |A(h)| ≤ Cε₀+Cδh. If h < 1/(4Cδ) at some time, then (4.3) gives ḣ ≤ −½ from then on, and h reaches 0 in finite time. This is not possible. So h ≥ c/δ, and the same holds at the other end, if it is finite.
4. *Improvement.* For a point p₁ at distance d₁ from the nearer end, let c(τ) be the inward characteristic from p₁ that is parallel to this end, until it reaches X = 0. Then let c stay at X = 0. By the assumed bound ḋ ≥ −Cδd−Cε₀ on the first part, and d ≥ c/δ on the second part. So d ≥ d₁/4 or d ≥ c/δ, for a time of at least min(cd₁/ε₀, c/δ). Now (4.4) and the interpolation |D|³ ≤ C𝒱 sup|YD| give the same bound with a new δ′ = C₁ε₀e^{−c/δ}. The constants C₁ and c do not change. For small ε₀, δ′ ≤ δ/2. By iteration the bound holds with δ = 0.
5. Then |A(h)| ≤ Cε₀ < ½, and (4.3) gives ḣ < −½. So h reaches 0 in finite time. Contradiction. ∎

So the type III state (4.1) is not the limit at any angle, for each datum on T³. A datum can still come close to it on long finite time intervals. Other type III cones, which are not constant, are not classified. **[OPEN]**

---

## 5. Parts 1, 3, and 4: what the invariants do and do not control

**5.1 Invariants on one slice.** With a_θ = Q_θθ, tr Q² = 2(a+ib)(a−ib)+(3/2)a_θ²+2(Q_θx²+Q_θy²). Here a+ib = −½Ψ₊ and a−ib = ½Ψ̄₋. [PROVED, `identities.py` (3)]
- Bounded tr Q² and tr Q³ do not bound z and J on a slice. By [T2c] 2.3, the two conditions tr Q² = tr Q³ = 0 can be solved for Yz and YJ at generic (z,J,w). So part 1 cannot follow from algebra. It needs the evolution.
- Re(Ψ₊Ψ̄₋) contains only a product. One factor can be unbounded if the other is small. Both can be unbounded if they are orthogonal in ℂ.

**5.2 Purely imaginary tr Q².** Let M = |z|+|J| be large, with w ~ M². Then the time scale is M⁻², and the leading part of the system is linear for z and J along null coordinates: two waves f(u) and g(v), complex valued, that do not interact. The leading curvature is tr Q² ~ f″(u)·ḡ″(v). So two waves of orthogonal polarization have Re tr Q² = 0 and unbounded Im tr Q² at leading order. [INFERENCE: formal scaling; the next order is not computed]
This explains why 𝒦 alone is a weak hypothesis, and why the search in [T2c] 2.3 was inconclusive. An exact complete cone with Re tr Q² ≡ 0 and tr Q² ≢ 0 is neither found nor excluded. **[OPEN]**

**5.3 Why Theorem 4 does not need these cases.** Step 3 of the proof perturbs Ψ₊ and Ψ₋ independently. The bound (3.2) holds for each background, so also for type N, type III, imaginary tr Q², unbounded z and J, and w ≥ 2. In the C² topology this answers all four parts together: generic data have no cone with bounded 𝒦.

**5.4 Repeated passages with w ≥ 2.** I have no bound for their number or duration on a cone with bounded 𝒦 in the C^∞ setting. **[OPEN]** The wave number of a short wave in units of Y changes by exp∫(w/2−1). So near w = 2 waves are not stretched. There the perturbation in Theorem 4 needs less extra frequency than near the flat state. [INFERENCE]

---

## 6. Assembly and the exact remaining statement

| topology for "generic" | (E) | (R) at the contracting end, twisted class |
|---|---|---|
| metric in C², second fundamental form in C¹ | true: no angle has bounded 𝒦 (Theorem 4) | **closed** (Theorem 5), claimed |
| smooth data, C^∞ topology | open | open |

> **(E^∞) [OPEN].** *For each Λ, the closed set B_Λ ∩ C^∞ has no interior in the C^∞ topology.*

- (E^∞) implies (R) in the class for a residual set of smooth data. [PROVED: Lemma 3, Baire, and Theorem 5]
- (E^∞) and (E) are equivalent. If (E^∞) holds, then generic data have no angle with bounded 𝒦. Conversely, (E) with Theorems 7 and 11 of [T2c] excludes all such angles for generic data. [PROVED from [T2c]] So (E^∞) is not logically weaker. It is simpler: it contains no normalized variables, no classification, and no bound on w.
- By Theorem 4, B_Λ ∩ C^∞ already has no interior in the C² topology. So only perturbations that are small in C^m, m ≥ 3, remain.

*Why the proof stops.* A perturbation that is small in C^m and has frequency k has amplitude ε ~ k^{−(m−2)} in the second derivatives. Theorem 4 then needs e^{T/2} ≫ k^{2(m−2)}. But k must be large compared with the scale of the cone at time T, which is at least of order e^{T} near the flat state. There I_± = T, so each factor in (3.2) grows like e^{T/2}. This suggests the exact threshold C^{2,1/2} near the flat state for this method. [INFERENCE] Above it one must use modes of low frequency, as in [T2c] Theorem 11.

**Supported theorem.** "(R) holds at the contracting end for a residual set of T²-symmetric vacuum data with nonzero twist on T³, in the space of data with metric in C² and second fundamental form in C¹." (Claimed, one report, no review.)
**Not supported:** the same statement with "residual set of smooth data" in the C^∞ topology.

---

## 7. Search for a counterexample

| candidate | decision |
|---|---|
| set of data, open in C², with a bounded cone | **excluded** (Theorem 4) |
| the constant type III state as the late state at an angle | **excluded for every datum on T³** (Theorem 6) |
| other constant states with w > 0 | **do not exist** (Proposition 5) |
| set of smooth data, open only in C^∞, with a bounded cone | **not excluded.** None found |
| nonconstant type III cones, cones with imaginary tr Q² | not decided |

The type III solution (4.1) has 𝒦 ≡ 0 and R → 0. Its state is constant along θ, but U and ln N are linear in the coordinate X. So it has no quotient that is a datum on T³. Every perturbation mode grows, so it is not a model for an open set.

**Numerical tests [NUM].**
- *`waves_flat.py`:* background close to the flat state (z_P = 2, w = 10⁻⁶), ε = ½. Here (3.3) with the exact I_± predicts max|𝒦| = 4ε²e^{τ}.

| k | τ | max\|𝒦\| | predicted 4ε²e^{τ} | \|𝒦\| without perturbation |
|---|---|---|---|---|
| 10⁴ | 1 | 2.72 | 2.72 | 2·10⁻⁴ |
| 10⁴ | 2 | 7.38 | 7.39 | 0.012 |
| 10⁴ | 3 | 20.7 | 20.1 | 0.65 |

 At τ ≥ 4 the twist dominates, and 𝒦 is large without a perturbation (1.1·10⁵ at τ = 6). This agrees with [T2]: with twist the flat state is passed.
- *`waves.py`:* θ-dependent data with two polarizations and twist (K = 0.5). The ratio |δP_±|/(εΓ_±) has median 0.99 to 1.01 at τ = 1, 2, 3 for k = 128. Its 5% and 95% values at τ = 3 are 0.86 and 1.14, against 0.44 and 1.52 for k = 32. So (3.1) is confirmed with an error that decreases in k. The bound for |F| is satisfied, but this does not test (3.2), since the background value of |F| is already larger.

---

## 8. Status

| statement | status | depends on |
|---|---|---|
| Lemma 1 (transport identities) | claimed, symbolic | [T2] Lemma 1, [T2b] Lemma 1 |
| Lemma 2 (I_± ≥ τ/2), Lemma 3 | claimed | Lemma 1 |
| Theorem 4 (𝒦 unbounded at every angle, C² generic) | claimed | Lemmas 1 to 3, standard C¹ theory |
| Theorem 5 ((R), C² generic) | claimed | Theorem 4, first step of [T2c] Theorem 12 |
| Proposition 5 (type III state and metric) | claimed, symbolic | [T2] Lemma 1 |
| Theorem 6 (exclusion on T³) | claimed | Proposition 5 |
| (E) or (E^∞) for smooth data in C^∞ | **open** | |

**Next step.** Referee Theorem 4, Steps 2 and 3. Then extend the same argument to C^{2,β} data, and after that to classes with less symmetry: (1.4) and (1.6) are the Raychaudhuri effect on short waves, so an analog can exist without T² symmetry. [INFERENCE]

## 9. Weak points and record
1. Step 2 of Theorem 4 uses bounds that depend on T and d in an uncontrolled way. This is allowed, because T is fixed before k. It is also the reason why no Hölder exponent is claimed.
2. The result concerns data of finite regularity. A reader who requires C^∞ genericity will count (R) as open.
3. 𝒳\* requires global C¹ solutions. I use only that it is a Baire space that contains all smooth twisted data except flat Kasner.
4. Theorem 6 is written with unnamed constants. The iteration in item 4 is the point to check.
5. Part 5.2 is a formal scaling.
6. Only the contracting end is treated, as in [T2].
7. *Scripts:* `identities.py`, `waves.py`, and `waves_flat.py`, each with a text log. They use `../t2_twist_2/curvature.py`. Two larger runs (k = 512 and k = 10⁵) were stopped because of the time limit. No binary output.
8. *Sources:* one abstract page was opened (LeFloch–Smulevici, arXiv:1012.5931). It is not used. No search for earlier work was done. So no priority is claimed, for Theorem 4 or for the use of (4.1).

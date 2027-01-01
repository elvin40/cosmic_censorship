# T²-symmetric vacuum data with twist on T³, part 2: the steps (M1) and (M2) (2027-01-01)

**Link to WCC/SCC:** strong cosmic censorship (SCC) in the restricted form (R) says: generic smooth vacuum data on a closed 3-manifold have no extension (continuous metric, locally integrable connection) through a boundary chart whose past has bounded Kretschmann scalar 𝒦. T² symmetry with nonzero twist is the smallest class in which (R) is open. T2_TWIST.md left two steps, (M1) and (M2). This report works on these steps only. Weak censorship is not treated.

**Result:** does not close (R) for this class. It replaces (M1) and (M2) by one statement, and it refutes one proposed route by an exact example (all claimed, no review).
1. *One remaining statement.* A chart with bounded 𝒦 in its past forces ∫(w/2−P)dτ → ∞ in measure along its vertical curves. Here w is the twist density, and P ≥ 0 is the flux integrand. So (R) holds for each datum for which this cannot occur. No harmonic time and no condition on a lapse are needed.
2. *Exact example.* There are smooth T² data on T³ with nonzero twist and one angle θ₀ at which ∫w dτ = ∞ and **𝒦 ≡ 0 in the whole past of θ₀**. So "𝒦 is unbounded, or the twist is integrable" is false at single angles. This datum still has no boundary chart over θ₀.
3. *(M1), partial.* At each single angle, 𝒦 is unbounded unless the normalized Kretschmann scalar tends to 0 in measure.
4. *(M2), partial.* Concentration at one angle is excluded when the light cone has comparable twist density. In the example the flux at θ₀ tends to 0. The corrected density statement is (D-Ψ) in Section 6.

**Implication:** the two open cases of T2_TWIST.md are now one inequality along causal curves. Any proof must use genericity, or must use more than 𝒦 on single light cones, because the exact example has 𝒦 ≡ 0 there.

**Verdict: good** for the reduction and for the example; **bad** for the route "𝒦 is unbounded in every light cone for every datum"; **neutral** for (R) in the class, which stays open.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = source opened and compared with the use; **[PROJECT]** = statement of a campaign file, not checked again; **[NUM]** = numerical, no error bounds; **[INFERENCE]**; **[OPEN]**.
[T2] = T2_TWIST.md, [RS2] = RESTRICTED_SCC_2.md. Scripts and logs: `t2_twist_2/`.

*Scope.* By a change of the task during the run, [T2] was not refereed here. Its Theorem 1, Theorem 2, and Propositions 1 and 2 are used as stated. Section 7 lists which results depend on them.

---

## 1. Notation and new formulas

Notation of [T2]: τ = −ln R, z = (z_P,z_Q), J = (J_P,J_Q), w the normalized twist density, Y = R√α∂_θ, e = |z|²+|J|², κ = ((z_P−1)²+z_Q²+|J|²+w+3)/4, P = κ−λ_max(k) ≥ 0, N the proper lapse of τ. Further:
- dℓ = α^{−1/2}dθ, and ℓ_τ(B) is the ℓ-measure of a set B of angles at time τ. Since (ln α)˙ = w ≥ 0, ℓ_τ(B) does not increase, and its limit is μ_∞(B) = ∫_B α_∞^{−1/2}dθ.
- L(θ) = ∫₀^θ α_∞^{−1/2}. After time τ a causal curve changes L by at most R(τ) ([T2], proof of Theorem 2).
- C(θ₀) is the union of the quotient pasts of the points (τ,θ₀), and I(τ) is its slice.
- F = N⁴𝒦, the normalized Kretschmann scalar.

> **Lemma 1 [PROVED, symbolic, `curvature.py`].** *F is an explicit polynomial in z, J, √w, Yz, and YJ. The normalized electric and magnetic parts are in `curvature.log`. The constraints, both traces, and the symmetry of the magnetic part are satisfied identically. In particular:*
> (1.1) *for states without θ-dependence and with z_Q = J = 0:* **F = ¼z_P²(w+(z_P−2)²)(w+z_P²−2z_P+4)**;
> (1.2) *near the flat state, with ζ = z_P−2, b = Yz_Q, and the quasi-static values of [T2] 4.3, the leading part is* **F = 4ζ²+4w−b².**

(1.1) is positive unless z_P = 0, or w = 0 and z_P = 2. (1.2) is not definite. It vanishes at ζ = 0, w = b²/4. This is also a fixed point of the leading equations (4.3) of [T2]. Section 4 shows that an exact solution corresponds to it.

---

## 2. Curvature at a single angle

> **Lemma 2 [PROVED].** *Let T be the upper bound of the proper time from the initial slice to the contracting end. Let |𝒦| ≤ Λ on the line of an angle θ₀. This can be any angle. Then for each ε > 0*
> (2.1) |{τ ≥ τ₀ : |F(τ,θ₀)| ≥ ε}| ≤ T(Λ/ε)^{1/4}.

*Proof.* The areal slices have mean curvature κ/N ≥ 3/(4N) > 0 toward the contracting end. By Raychaudhuri's inequality T is finite. On the set in (2.1), N⁴ = F/𝒦 gives N ≥ (ε/Λ)^{1/4}. The normal line has proper length ∫N dτ ≤ T. ∎

*Consequences for (M1).*
- If |F| ≥ ε on infinitely many time intervals of a fixed length, then 𝒦 is unbounded at θ₀. No set of measure zero is lost.
- By (1.1) this applies to each infinite sequence of twist passages that are close, for a fixed time each, to homogeneous passages at a fixed distance from z_P = 0 and from the flat state.

> **Proposition 3 [PROVED].** *Let z, J, w, and all their Y-derivatives be bounded on C(θ₀), and let 𝒦 be bounded there. Then N → 0 and F → 0 uniformly on I(τ). Each limit of time translates of the solution is a T²-symmetric vacuum solution on a full cone, for all τ ∈ ℝ, with 𝒦 ≡ 0.*

*Proof.* (ln N)˙ = w/2−κ and Y ln N = (z·J−J_P)/2 are bounded. Since ∫N dτ < ∞, N → 0 at θ₀. The cell has bounded length in the variable of Y, so N → 0 on the cell. So |F| ≤ ΛN⁴ → 0. Derivative bounds give compactness, and F is continuous in the state and its first derivatives. ∎

So with bounded normalized variables, (M1) is a classification problem: which such solutions have 𝒦 ≡ 0? The flat solutions are not the only ones (Section 4).

---

## 3. One condition that replaces (M1) and (M2)

[T2], Proposition 1, uses the label measure dθdxdy. Use instead the flux of −∇τ, with label density α^{−1/2}dθdxdy. This flux does not increase toward the singularity.

> **Lemma 4 [PROVED from [T2] Proposition 1].** *Along a vertical curve of a boundary chart, E = −g(∂_s,n):*
> (3.1) d ln(EN)/dτ = −[κ−k(v,v)] + w/2 + (an error bounded by C|Γ|ds/dτ).

*Proof.* N = V√α, V the density in [T2] (2.2). Along the curve d(½ln α)/dτ = ½(w+v^θg_α). The terms with g_α = Y ln α cancel. ∎

The derivative g_α, which caused the open point in [T2] 5.1, is absent. The cost is the term w/2. Put, along a vertical curve over z,

 S_τ(z) = ∫^τ (w/2−[κ−k(v,v)])dτ′ ≤ ∫^τ(w/2−P)dτ′.

> **Theorem 5 [PROVED, from [T2] Theorem 1 and Lemma 4].** *Let a smooth T²-symmetric vacuum solution on T³ have nonzero twist, not flat Kasner. Let W be a boundary chart at the contracting end with Γ ∈ L¹ and 𝒦 bounded on J⁻(W)∩J⁺(Σ). Then, for a smaller chart over a connected compact D:*
> *(a) L has the same limit λ along all vertical curves. So the chart lies over one level set {L = λ}, a point or a closed interval with ∫w dτ = ∞ almost everywhere;*
> *(b) with A_τ the set of angles of the curves at time τ, ℓ_τ(A_τ) → 0;*
> *(c) there is C(z) < ∞ almost everywhere with ∫_D C(z)^{−1}e^{−S_τ(z)}dz ≤ C₁ℓ_τ(A_τ). So* **S_τ → ∞ in measure on D.**

*Proof.* (a) L converges along each curve, uniformly, so the limit λ(z) is continuous on D. If λ is not constant, λ(D) is an interval of positive length. Then some regular angle θ₀ of [T2] Theorem 1 has L(θ₀) ∈ λ(D), and {L = L(θ₀)} = {θ₀}, since almost every point of G is a density point. The curve over the corresponding z ends at θ₀. As in [T2] Theorem 2, 𝒦 is then bounded on C(θ₀). This contradicts [T2] Theorem 1 (e).
(b) A_τ ⊂ B_τ = {|L−λ| ≤ 2R(τ)}. The closed sets B_τ decrease to {L = λ}. For τ ≥ τ′, ℓ_τ(A_τ) ≤ ℓ_{τ′}(B_τ). Let τ → ∞ and then τ′ → ∞. The limit is at most μ_∞({L = λ}) = 0.
(c) Each vertical curve crosses each late areal slice once, and different curves cross at different points. The flux of −∇τ through these points is ∫_D√|g| dz/(EN), up to a constant factor. It is at most C₁ℓ_τ(A_τ). By (3.1), EN ≤ C(z)e^{S_τ(z)}, with C(z) < ∞ almost everywhere because ∫|Γ|ds < ∞ there. ∎

Cases (A) and (B) of [T2] Theorem 2 are treated together. The exact remaining statement is:

> **(M) [OPEN].** *For generic data there is no chart as in Theorem 5 for which S_τ → ∞ in measure.*
> *Sufficient: along a set of positive measure of its vertical curves, lim inf ∫(w/2−P)dτ < ∞.*

**(M) implies (R) in the class. [PROVED from Theorem 5]** If (M) holds for every datum, then (R) holds without a generic condition.

*Meaning.* By the definition of S, a curve with v along a unit orbit direction a has S = ln(N/|a|) + const in the homogeneous case. So the chart needs an orbit direction that contracts faster than the proper lapse of ln R. Near the flat state the twist can do this only for a short time: at leading order w/2−P = (w−ζ²−b²/4)/4, and ∫(w−b²/4)dτ is the change of ζ. So S has no linear growth there at leading order. [INFERENCE: higher orders are not controlled]

---

## 4. An exact example: ∫w = ∞ and 𝒦 ≡ 0 in a light cone

> **Theorem 6 [PROVED, symbolic checks in `planewave.py` and `pw_state.py`].** *Let c² > 32ω² > 0. The metric*
> (4.1) ds² = dx²+dy²+2ω(y dx−x dy)dz − 2dzdT + (2ω²y²−cωxy−cT)dz²
> *is vacuum, with 𝒦 ≡ 0 and nonzero curvature (a plane wave). The fields S = ∂_z and 𝒴 = ∂_x−ωy∂_T are commuting Killing fields, with*
> |𝒴|² = 1, S·𝒴 = 2ωy, **R² = −cT−cωxy−2ω²y²**, |∇R²|² = −c²R²+16ω⁴y².
> *The twist constants of S and 𝒴 are 0 and 2ω. In η = y/R the normalized variables do not depend on R. At η = 0:*
> (4.2) z = (2,0), J = (0,4ω/c), **w = w₀ := 16ω²/c² < ½.**

*Domain.* Put q = √(1−2w₀). The light cone of the point y = R = 0 in the quotient is |η| ≤ η_\* = 4/(c(1+q)). There ∇R is timelike, since 16ω⁴η_\*² = c²(1−q)²/4 < c². The normalized variables satisfy the reduced equations of [T2] (residuals 10⁻¹⁶ at a test point).

> **Corollary 7 [PROVED].** *There are smooth T²-symmetric vacuum data on T³ with nonzero twist, not flat Kasner, and an angle θ₀ such that C(θ₀) is isometric, near the contracting end, to the cone of Theorem 6. So:*
> *(a) 𝒦 ≡ 0 there, and the curvature is bounded in a smooth frame. But w(τ,θ₀) = w₀, ∫w dτ = ∞, and α ~ R^{−w₀};*
> *(b) there is a future incomplete timelike geodesic with 𝒦 ≡ 0 in its late past. So the conclusion of (R⁺) fails for this datum;*
> *(c) no boundary chart with Γ ∈ L¹_loc has all its vertical curves ending at θ₀.*

*Proof.* Take the slice R = R₁ for |y| ≤ η_\*R₁+δ. There U and U_R are even in y, and A and A_R are odd. Extend them to the circle with the same parity, and extend α as an even positive function. The one constraint is β_θ = 2R(U_RU_θ+e^{4U}A_RA_θ/(4R²)). Its right side is odd, so β is periodic. The orbits are divided by the lattice of S and 𝒴. By uniqueness the development contains the cone. Here R → 0 on the line of θ₀.
(a) is Theorem 6. (b) Take a timelike geodesic of (4.1) that ends at a point with y = T = 0.
(c) The maximum of w on the cone is at η_\*, and it equals 2(1−q)/(1+q) < 2. So S_τ ≤ aτ+C with a < 1. By homogeneity, ℓ_τ(I(τ)) = C₀R. Theorem 5 (c) needs ∫_D C(z)^{−1}e^{−S_τ}dz ≤ CR. But e^{−S_τ} ≥ cR^{a}, and R^{a}/R → ∞. Contradiction. ∎

*Values.* For ω = 0.05, c = 1: w₀ = 0.04, η_\* = 2.04, and P−w/2 lies between −0.0008 and 0 on the cone. It is 0 at η = 0, so EN is constant along the curve in the direction S. [NUM for the range]

**What the example decides.**

| proposed step | decision |
|---|---|
| "𝒦 is unbounded in C(θ₀) for every θ₀", for every datum | **false** |
| the same for a dense set of data ([T2] 5.1, "stronger single statement") | open |
| (M1), at almost every angle | not refuted: the example is at one angle |
| (M1) replaced by "the flux integral diverges", in areal time | fails on the curve above: ∫(P−w/2)dτ stays bounded |
| (R) | consistent, by (c) |

*Relation to earlier work.* [RS2] Proposition 3 studies Ori's local vacuum metric with an isolated closed null geodesic. The example is a twisted relative. It has closed null orbits of S at y = T = 0. Here the region before these orbits lies in the development of smooth vacuum data on T³, and no matter is needed.

### 4.1 Flux of a harmonic time at θ₀
> **Proposition 8 [PROVED].** *Let s = R²(1−c²(1−q)²η²/16) and p = −(1−q)/4. Then t = s^p is harmonic with timelike gradient on the cone, and t → ∞ at θ₀. Its flux through I(τ) is C R^{(1+q)/2} → 0.*

*Proof.* |∇s|² = −c²s and □s = c²(q−5)/4 (checked). So □s^p = 0 for p = 1+(q−5)/4. The zero of s is at η = 4/(c(1−q)) > η_\*, so s > 0 on the cone. The density Y-dual to t is of order R^{2p}, and ℓ(I(τ)) = C₀R. ∎

So t blows up at θ₀, but no flux concentrates there. By comparison (the equations of y_± in [T2] 2.2 preserve order), each T²-invariant harmonic time with timelike gradient on the closed initial cone has flux tending to 0 at θ₀.

### 4.2 Is the example stable?
`perturb.py` multiplies w on one slice by 1+δ. This satisfies the constraint. F at θ₀ for ω = 0.05, c = 1: [NUM]

| δ | F at τ = 0 | largest \|F\|, 0 ≤ τ ≤ 10 | \|F\|/N⁴ at τ = 10, N = 1 at τ = 0 |
|---|---|---|---|
| 0 | 6·10⁻¹² | 2·10⁻¹¹ (discretization error) | not resolved |
| 10⁻³ | 1.6·10⁻⁴ | 1.9·10⁻⁴ | 2·10¹³ |
| 10⁻² | 1.6·10⁻³ | 1.9·10⁻³ | 2·10¹⁴ |
| 10⁻¹ | 1.6·10⁻² | 1.9·10⁻² | 1.4·10¹⁵ |

- F is linear in δ. It oscillates slowly and changes sign, and it does not decay in this time. The factor N^{−4} grows like e^{4τ}.
- So an arbitrarily small perturbation of this type makes |𝒦| large at θ₀. The example is expected to be nongeneric. [INFERENCE: one family of perturbations, symmetric about θ₀]

---

## 5. Partial results on concentration (M2)

Put λ(τ) = ℓ_τ(I(τ))/R. By [T2] 4.1 λ ≥ 2, since each half of the cone has ℓ-length at least R. The mean of w on I(τ) with respect to ℓ is w̄(τ).

> **Proposition 9 [PROVED].** (5.1) λ̇ = λ(1−w̄/2) − 2. *So if λ ≤ Λ₀ at all late times, the time average of w̄ has upper limit at most 2−4/Λ₀.*

*Proof.* ℓ changes at the rate −½∫w dℓ inside, and each end moves inward with dℓ = R dτ. Divide (5.1) by λ and take the average over time; ln λ is bounded. ∎

> **Theorem 10 [PROVED from Theorem 5].** *Let all vertical curves of a chart as in Theorem 5 end at θ₀, and let λ ≤ Λ₀. Then for almost every z there are times τ_n → ∞ with*
> (5.2) ∫^{τ_n}(w/2−P)dτ ≥ τ_n − C *along the curve.*
> *So the time average of w on the curve exceeds the bound for the cell average in Proposition 9 by at least 4/Λ₀ on these times. The chart does not exist if sup_{I(τ)}w ≤ r w̄ at late times with r(1−2/Λ₀) < 1.*

*Proof.* Theorem 5 (c) with ℓ(A_τ) ≤ Λ₀R, and Fatou's lemma for e^{−S_τ}/R. ∎

**Without a bound on λ** there is a result for one open set of large polarized data.

> **Theorem 11 [PROVED].** *Let A ≡ 0, and z_P±J_P ≥ m₀ > 0 on one slice (or ≤ −m₀). Then a chart as in Theorem 5 satisfies ℓ_τ(A_τ) ≤ CR^{1/2}, and for almost every z there are τ_n → ∞ with ∫^{τ_n}(w/2−P)dτ ≥ ½τ_n−C. So the average of w on the curve up to τ_n is at least 1−o(1).*

*Proof.* The bound z_P±J_P ≥ m₀ persists ([T2] Section 6). The density z_Pα^{−1/2} is conserved, with the causal current RJ_P. So the charge in A_τ is at least m₀ℓ_τ(A_τ). At each later time τ″ it lies in the set {|L−λ| ≤ 3R(τ)}. By the Cauchy–Schwarz inequality and [T2] (3.1), this charge is at most (H₀ℓ_{τ″}({|L−λ| ≤ 3R(τ)}))^{1/2}, H₀ = ∫ρ_H dθ at the initial time. Let τ″ → ∞. The ℓ-measure tends to the L-length, which is at most 6R(τ). So m₀ℓ_τ(A_τ) ≤ (6H₀R(τ))^{1/2}. Use Theorem 5 (c) and Fatou's lemma. ∎

> **Proposition 12 [PROVED]: a threshold for w.** *At each angle, for all twisted data,* (wα^{−1/2})˙ = wα^{−1/2}(2−e/2). *Let e ≥ 4+2d with d > 0 at θ₀ for all late times. Then either w decays exponentially and α_∞(θ₀) < ∞, or w(τ,θ₀) ≥ 2d at all late times.*

*Proof.* The first identity is (1.1) of [T2]. Also (ln w)˙ ≤ −d+w/2. If w < 2d at one late time, then w decreases from then on, and w decays exponentially. ∎

> **Corollary 13 [PROVED].** *Let A ≡ 0 and z_P±J_P ≥ m₀ on one slice, with m₀² > 5. Let 𝒥 be an open interval with ∫w dτ = ∞ almost everywhere. Then no light cone slice I(τ) of an angle stays inside 𝒥 for all late τ. So the slices of no cone shrink to an interior point of 𝒥.*

*Proof.* Let I(τ) ⊂ 𝒥 for τ ≥ τ₁, and let m(τ) be the minimum of z_P±J_P on I(τ). The bound m₀ holds at all angles and all later times, so e ≥ m₀². By Proposition 12 and continuity, w ≥ m₀²−4 on 𝒥. The equations of z_P±J_P along the characteristics in the cone give ṁ ≥ ½wm. So m(τ) ≥ m₀e^{(m₀²−4)(τ−τ₁)/2}. On the other hand ℓ(I(τ)) ≥ 2R and [T2] (3.1) give 2Rm² ≤ H₀, so m ≤ Ce^{τ/2}. This is a contradiction for m₀²−4 > 1. ∎

*What is left in this polarized set:* one angle with the strong lower bound on w, or an interval that characteristics cross completely at arbitrarily late times. I did not exclude them. **[OPEN]**

**Does concentration occur?** The flux at one angle tends to 0 in the exact example. I found no example of a positive limit in the polarized class. I have no general proof that it cannot occur. **[OPEN]**

---

## 6. The corrected form of (D-Φ) for this class

Let m̃(q) be the infimum of ∫(κ−k(v,v)−w/2)dτ over timelike curves from Σ to q. For a late areal slice Σ_τ put

 Ψ_Λ(d,τ) = ∫ e^{−m̃(q)}dℓdxdy over {q ∈ Σ_τ : |𝒦| ≤ Λ on J⁻(q)∩J⁺(Σ)}.

> **Theorem 14 [PROVED, from [RS2] Theorem A and Lemma 4].** *(a) For each ε and Λ, the set of twisted data with Ψ_{Λ′}(d,τ) < ε for some τ and some Λ′ > Λ is open in the class. (b) If a datum lies in these sets for all ε and Λ, then it has no boundary chart at the contracting end with Γ ∈ L¹_loc and bounded 𝒦 in the past.*

*Proof.* The proofs of [RS2] Theorem A apply, with (3.1) in place of the identity in harmonic time. The flux density is at least c dz/(EN) ≥ cC(z)^{−1}e^{−S_τ}dz, and e^{−m̃} ≥ c e^{S_τ} at the crossing point. The factor cancels. R is a geometric function, so no lapse occurs. Cauchy stability gives (a). ∎

> **(D-Ψ) [OPEN].** *For each ε and Λ, the open set in Theorem 14 (a) is dense in the twisted class.*

- (D-Ψ) implies (R) in the class, by Baire's theorem. Here the additional statement (Lap) of [RS2] 1.3 is not needed.
- (D-Ψ) has content only on level sets {L = λ} with μ_∞ = 0. Since ℓ_τ → 0 there, **a lower bound m̃ ≥ −M on {|𝒦| ≤ Λ} near these sets is sufficient.** This is (M) in uniform form.
- At the angle of Section 4, the part of Ψ on the cone is at most CR^{1−a} → 0. So this angle causes no difficulty for (D-Ψ), although 𝒦 ≡ 0 there.

---

## 7. Final statement

| statement | status | depends on |
|---|---|---|
| Lemma 1 (curvature), Theorem 6 (plane wave) | claimed, symbolic | the metric form only |
| Lemma 2, Proposition 3 (curvature at each angle) | claimed | [T2] Section 1 |
| Corollary 7 (a), (b) (datum with 𝒦 ≡ 0 in a cone) | claimed | areal form of the constraints |
| Theorem 5 (one condition), Corollary 7 (c), Theorems 10 and 14 | claimed | [T2] Theorem 1 and Proposition 1; [RS2] Theorem A |
| Proposition 9, Theorem 11, Proposition 12, Corollary 13 | claimed | [T2] Sections 1 to 3; Theorem 5 |
| (M1) for all data, in the form "𝒦 unbounded at each angle with ∫w = ∞" | **false** (Corollary 7) | |
| (M1) almost everywhere, (M2) | **open**; both replaced by (M) | |
| (R) in the twisted class | **open**; follows from (M), or from (D-Ψ) | |
| open set of counterexamples to (R) | none found | |

**Search for a counterexample to (R).** The flat and plane wave states are the natural candidates, because they have bounded curvature. (i) Flat limits are excluded at almost every angle of integrable twist by [T2]. (ii) The plane wave cone ends at a set of dimension 2, and a chart needs dimension 3; Corollary 7 (c) excludes the chart. (iii) Small changes of the plane wave make 𝒦 large numerically. (iv) An interval of angles that all behave as θ₀ would be needed. In (4.1) the curves of fixed angle near θ₀ leave each region |η| ≤ const. So the example does not give such an interval.

**Next step.** Prove a lower bound for ∫(P−w/2)dτ along causal curves. First case: bounded normalized variables on the cone. By Proposition 3 the limits have 𝒦 ≡ 0. So classify the twisted T²-symmetric vacuum solutions with 𝒦 ≡ 0 on a full cone, and compute P−w/2 on them.

**Supported wording:** "For T²-symmetric vacuum solutions on T³ with twist, a boundary chart with bounded Kretschmann scalar in its past requires that the time integral of w/2−P diverges along its curves. There is a smooth example with an angle at which the twist is not integrable and the Kretschmann scalar vanishes in the whole light cone. (One report, no review.)"
**Not supported:** "(R) holds for T² data", "(M1) is proved", and "flux concentration is excluded".

## 8. Weak points and record
1. Theorem 5 uses the error term of [T2] Proposition 1 and the regular angles of [T2] Theorem 1. [T2] Sections 4.1 and 4.3 were marked there for review. This review was not done here.
2. Theorem 14 refers to the proof of [RS2] Theorem A. The division in two parts there was not written again for areal slices.
3. Corollary 7 uses only the cone. The behavior of the same solution at other angles is not known.
4. Section 4.2 is one family of symmetric perturbations at one value of ω, up to τ = 10.
5. Theorem 10 assumes a bound on λ. I have no proof of this bound at exceptional angles.
6. *Opened:* Ringström, Commun. Math. Phys. 334 (2015) 1299, author's copy, pages 1 to 6 [CITED]. His Theorem 3 treats the **expanding** direction: for K ≠ 0 a bounded average of α^{−1/2} implies a pseudo-homogeneous solution. It gives no estimate toward R = 0, so it does not help for (M1). He writes that curvature blow-up "remains open for T²-symmetric solutions". Isenberg–Weaver is used only through [T2] (R → 0) [PROJECT].
7. *Search:* two web queries on T² symmetry with twist. The result lists showed no statement like Theorem 5 or Corollary 7. This is not a claim of priority. The symmetric plane waves themselves are probably known. The downloaded file is deleted.
8. *Scripts:* `curvature.py`, `planewave.py`, `pw_state.py`, and `perturb.py`, each with a text log. No binary output.

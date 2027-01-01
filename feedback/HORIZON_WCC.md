# Horizon form of weak censorship: no area condition, all directions, full completeness (2027-01-01)

**Link to WCC/SCC:** this is the campaign's candidate for a true form of weak cosmic censorship (WCC): a theorem with hypotheses on the event horizon and on the far zone. This file makes its conclusion full completeness in Christodoulou's 1999 sense, and it isolates the hypotheses that remain. There is no consequence for SCC.

**Result:** closes the implication (claimed, not reviewed); does not close WCC from data.
- *Main theorem (Theorem 5.1, vacuum).* If no visible singular end exists at finite advanced time, and the far zone obeys a uniform bound for bounded retarded time, then null infinity is complete in every direction. The area condition (H2) is not used.
- *Horizon version (Corollary 5.2).* The first hypothesis follows from (H1) plus one of three conditions. One of them is new and allows crossing points on the horizon.
- *(H2)* cannot be removed from Theorem 3.1 of [TC] in the generality stated there. A flat example shows this (Example 3.1). In vacuum the far-zone bound replaces it.
- *New class of data:* none. Every class found with (H1) and (H2) is already complete by a stability theorem or by the external papers.
- *Converse:* false at b = C. Theorem 7.1 gives the exact form of its failure.

**Implication:** an incomplete null infinity in vacuum has only three causes: (1) a singular end that touches the horizon, (2) a visible end whose light reaches the horizon only at advanced times that tend to infinity, or (3) a breakdown in the far zone. The papers' counterexample is cause (1). Cause (3) is the only part that is a pure problem of estimates. It is open.

**Verdict: good** for the implication: it is stronger than before, and it covers loss in single directions. **Neutral** for WCC: the hypotheses are not derived from data, and the class gives no new completeness result.

One author (AI), one session, no second reader, no Lean. Every "[P]" means claimed and unreviewed.

Marks: **[P]** proved here. **[C]** cited, statement opened in this run unless noted. **[S]** read in the external papers at commit a2bbc6fd79 (statement, construction not verified). **[R]** taken from an internal report. **[I]** inference.
[TC] = TRAPPED_COMPLETENESS.md, [EC] = EXTERIOR_CENSORSHIP.md, [CS] = CORRECTED_WCC_STATEMENTS.md, [M1] = M1_ATTACK.md, [PW] = PRIOR_WORK_AFTER_COUNTEREXAMPLE.md. [II], [VI] = external Papers II and VI, `build/main.tex`; theorem numbers computed from the source counters.

---

## 1. Definitions

- (M,g) is the maximal globally hyperbolic development of data on Σ. Σ is connected, noncompact, with one asymptotically flat end. r is a proper function on Σ, and B_c = {r < c}.
- **Advanced time.** ρ(p) = max{r(z) : z ∈ J⁻(p)∩Σ} for p ∈ J⁺(Σ). It is continuous, and it does not decrease along future causal curves ([M1] Lemma 1, [TC] 3.4) [R]. Also {ρ ≤ c} = J⁺(Σ)∖I⁺(Σ∖B̄_c).
- **Compact trace.** A future inextendible causal curve has a past with compact trace on Σ if and only if ρ is bounded on it ([M1] Lemma 1) [R].
- **Null infinity.** 𝓘⁺ is the maximal attached null infinity, as in [EC] 1.2, with the anchoring condition (A) of [EC] 1.4. u_last(ω) is the last Bondi time of the generator ω.
- **Black region.** F = J⁺(Σ)∖I⁻(𝓘⁺), and H = ∂F. F may be empty. int F is a future set, and J⁺(int F) ⊂ int F.
- **Exterior up to advanced time c.** E_c = {p ∈ J⁺(Σ) : ρ(p) ≤ c}∖int F. It is closed in M.
- **Fronts.** C_c = ∂J⁺(Σ∖B_c)∩D⁺(B_c)‾, the incoming front from ∂B_c. Its generators are γ_z, z ∈ ∂B_c.

**Conditions.**
> **(H1)** H∩{ρ ≤ c} is compact for every c.
>
> **(EX)** E_c is compact for every c.
>
> **(V)** For every c there is c′ with {ρ ≤ c}∖F ⊂ J⁻(H∩{ρ ≤ c′}).

- In words, (V): each exterior event of bounded advanced time can send a signal into the black hole before a bounded advanced time.
- (H1) with ρ implies (H1) for each other advanced time α. If α is monotone and proper on Σ, then {α ≤ a} ⊂ {ρ ≤ c(a)}. [P, one line] So ρ needs no far-region setting. This removes the function y of [TC] 3.1 from the horizon condition.

---

## 2. The exterior: what (H1) gives, without field equations

> **Lemma 2.1 [P].** *(EX) holds if and only if each future inextendible causal curve in J⁺(Σ) with compact trace enters int F. (EX) implies (H1).*

*Proof.*
1. Let (EX) hold. A curve with ρ ≤ c that never enters int F stays in the compact set E_c. This is impossible for an inextendible causal curve in a globally hyperbolic spacetime.
2. Let E_c be noncompact. Take p_n ∈ E_c without accumulation point. Join p_n to Σ by causal curves μ_n. They start in the compact set B̄_c. A limit curve λ is future inextendible, and ρ ≤ c on λ by continuity.
3. If a point of λ is in int F, then μ_n meets the open set int F for large n. So p_n ∈ int F, a contradiction. Hence λ never enters int F.
4. H∩{ρ ≤ c} is a closed subset of E_c. This gives (H1). ∎

> **Proposition 2.2 (exact alternative) [P].** *Let (H1) hold and (EX) fail. Then there is a future inextendible causal curve λ with compact trace and λ∩F = ∅. For every c′, λ finally lies outside J⁻(H∩{ρ ≤ c′}).*

*Proof.* Take λ from Lemma 2.1 with ρ ≤ c. If λ met F, it would stay in F∖int F ⊂ H from then on. So it would stay in the compact set H∩{ρ ≤ c}, which is impossible. So λ∩F = ∅. The set J⁻(H∩{ρ ≤ c′})∩J⁺(Σ) is compact by (H1). λ leaves it, and it does not return, since the set is closed to the past. ∎

So under (H1) the light of a visible singular end reaches the horizon only at advanced times that tend to infinity, or never.

> **Proposition 2.3 (sufficient conditions for (EX)) [P].** *Each of the following implies (EX).*
> - *(i) (H1) and (V).*
> - *(ii) (H1), and for a sequence c_n → ∞ no focal or crossing point of C_{c_n} lies on H ([TC] Theorem 3.4), with F∩Σ bounded.*
> - *(iii) Each future inextendible causal curve with compact trace meets I⁺(S) for some closed strictly future-trapped surface S ⊂ J⁺(Σ). No condition on H is needed.*

*Proof.*
- (i) E_c is a closed subset of the compact set [J⁻(H∩{ρ ≤ c′})∩J⁺(Σ)] ∪ (H∩{ρ ≤ c}).
- (ii) [TC] Theorem 3.4 (b) gives E_{c_n} compact, and E_c ⊂ E_{c_n} for c ≤ c_n. The referee report in [EC] 4.2 confirms the openness step. [R]
- (iii) By [EC] Theorem 2.3, J⁺(S) does not meet I⁻(𝓘⁺). So I⁺(S) ⊂ int F. Use Lemma 2.1. ∎

**Remarks.**
- *(V) is not stronger than needed.* If (EX) holds and I⁺(p) meets F for each exterior p, then (V) holds. For p ∈ E_c choose a point x ∈ int F∩I⁺(p). The sets I⁻(x) cover the compact set E_c, so finitely many x suffice. A timelike curve to x crosses H at ρ ≤ ρ(x). [P]
- *Two black holes.* Crossing points of C_c can lie on H, so (ii) can fail. (i) has no such restriction. This answers the question on the crossing-point condition.
- *(iii) is the correct role of trapped surfaces.* One trapped surface is not sufficient ([VI] Theorem 21.8). Trapped surfaces that catch every compact-trace end are sufficient. The number of surfaces can be infinite. So the defect of [M1] Theorem 3 (one finite Ω for all c, [TC] 2.2) does not occur.

---

## 3. Is the area condition (H2) needed?

### 3.1 Without maximality: yes

> **Example 3.1 (flat) [P].** *There is a globally hyperbolic flat spacetime in the setting [TC] 3.1, with F = black region, in which (H1) holds, (H2) fails, and null infinity ends at the same finite retarded time in all directions.*

*Construction.* In Minkowski space put M = {t < √(1+r²)}, Σ = {t = −1}, u = t−r, and v = t+r.
1. M is the region below an achronal graph. So it is a past set, and J⁺(p)∩J⁻(q) ⊂ M is the Minkowski diamond for q ∈ M. So M is globally hyperbolic with Cauchy surface Σ.
2. In J⁺ of the origin, M = {uv < 1}. So M contains the whole cone {u = 0}, and u < 1/v near infinity. 𝓘⁺ has the times u < 0 and no others.
3. I⁻(𝓘⁺) = {u < 0}. So F = {u ≥ 0}∩M ≠ ∅ and H = {u = 0}.
4. H∩{v ≤ c} is a compact piece of a cone, so (H1) holds. Its section area at advanced time v is πv². So (H2) fails.
5. The setting of [TC] 3.1 holds with y = 1/v for large v, N proportional to ∂_u, and X = ∂_t. ∎

So the proof of [TC] Theorem 3.1 is sharp. That theorem assumes no field equation and no maximality, and then (H2) is necessary.

### 3.2 Null energy condition and a curvature singularity

> **Example 3.2 [P; the blowup was also checked numerically].** *The same M carries a metric g = χ^{−2}η that is flat for u ≤ 0, satisfies Ric(k,k) ≥ 0 for all null k, and has unbounded curvature at {t = √(1+r²)}. (H1) holds, (H2) fails, and 𝓘⁺ ends at u = 0.*

*Proof.* Let s = t²−r². For t > r put χ = 1+G(s), and χ = 1 elsewhere. G is smooth on ℝ∩{s < 1}, zero for s ≤ 0, increasing, and convex, with G → ∞ at s = 1, for example G = e^{−1/s}/(1−s).
1. In four dimensions Ric(k,k) = 2χ^{−1}(Hess χ)(k,k) for null k, and Hess is taken in η.
2. Hess s = −2η vanishes on null vectors. So Ric(k,k) = 2χ^{−1}G″(s)(ds(k))² ≥ 0.
3. Inside the cone g is an open Friedmann metric with scale factor a = τ/χ, τ = √s. Here a → 0 in finite proper time, and the energy density 3(ȧ²−1)/a² tends to ∞. ∎

*Limit.* The energy density is negative at first, so the dominant energy condition fails. The data are flat, so the matter is not determined by the data.

### 3.3 A Cauchy problem with matter

**Scalar field with a negative potential [C for the solution, I for the use].** Lozanov–Sasaki, arXiv:2411.07692 (TeX source, sections on the light cone, read in part), describe a bubble in an asymptotically flat spacetime.
- The metric is ω²(ξ)η with ξ² = r²−t². It is regular at and outside the cone t = r, and it has a crunch singularity inside.
- So the causal picture is that of Example 3.1: H = {t = r}, (H1) and (EX) hold, area ~ r², and 𝓘⁺ ends at u = 0. [I]
- If φ ~ A/ξ² at large ξ, the radiation field is rφ → A/(2|u|). It is regular for u < 0 and unbounded as u → 0. [P, one line]
- So the far zone breaks down through concentrated radiation. A scalar field satisfies the null energy condition, and here the dominant energy condition fails.

**Consequence.** Even for a well-posed matter model with the null energy condition, (EX) alone does not imply completeness. A far-zone hypothesis is necessary in that generality. In the next sections it is condition (R).

### 3.4 In vacuum
- (H2) is replaced by maximality plus (R) (Theorem 5.1).
- I did not use an area bound by mass. [VI] Theorem 19.38 claims that horizon section areas exceed each multiple of E² [R: CS]. It is in the phase B < b < C, where (H1) fails.
- In spherical symmetry with the dominant energy condition, r ≤ 2M_f on H ([C, through TC: Dafermos, gr-qc/0403032]). So (H2) is automatic there.
- *Open:* a vacuum development with (EX) in which (H2) fails.

---

## 4. The far zone

### 4.1 What follows from the data, and what does not
Let the data be in X_R: smooth, vacuum, and equal to a Kerr slice outside B_R.
- **Early part: automatic.** D⁺(Σ∖B_R) is exact Kerr. It contains the outgoing front C₀⁺ of a large ball B₀, and it contains the part of each C_c up to C₀⁺ for large c. [P, clear]
- **Smooth AF data.** The same needs the stability of the far exterior (Klainerman–Nicolò; not opened). [II] Theorem 14.1 [S] gives it near a reference solution.
- **Late part: not automatic.** Uniform bounds up to the last time cannot be a consequence of the decay of the data alone by any theorem that I know. They are an extension criterion. Section 3.3 shows that they fail in a matter model.

### 4.2 The minimal condition used here
Let s be the affine parameter on γ_z, with initial vector T−N on Σ, and s = 0 on C₀⁺. Let c be large.

> **(R)** *For each T < ∞ there are a radius c and a constant K such that:*
> - *(R1) the generators of C_c have no focal or crossing point at parameters s ≤ T, as far as they exist in M;*
> - *(R2) let t\* ≤ T be the supremum of numbers t with this property: a section S of C_c with s ≥ t on S has a complete outgoing null cone in M with finite Li–Zhu norm, and the region between it and C₀⁺ outside C_c lies in M. If t\* < T, there are such sections S_j with s → t\* uniformly on S_j and with Li–Zhu norm ≤ K.*

- **Li–Zhu norm:** the sum 𝒪₀+ℛ₀ in arXiv:1406.0048, Main Theorem. It contains weighted connection coefficients and curvature on the outgoing cone.
- (R) concerns one front per T, at a radius c as large as one likes. It asks nothing near the horizon, and nothing uniform as T → ∞.
- For bounded geometry of size c ≫ T, (R1) is the expected behavior: the front sphere has radius about c/2, and it contracts only by an amount O(T). [I]

### 4.3 The extension theorem
> **Theorem 4.1 (Li–Zhu, arXiv:1406.0048, Main Theorem) [C].** *Let vacuum data be given on a complete outgoing null cone and on an incoming null cone from the same sphere, with finite norms 𝒪₀, ℛ₀ (outgoing) and ℛ̲₀ (incoming). Then there is ε > 0, which depends only on these norms, such that the solution exists in a global double null foliation with 0 ≤ u ≤ ε. The function u tends to the affine parameter of the incoming generators at infinity.*

*Comparison with the use.* The data are not required to be small. The abstract and the introduction state that a segment of 𝓘⁺ results. The theorem is for smooth data on full cones. This is the use below. The proof was not checked.

> **Variant [S, II Theorem 13.1] (uniform characteristic evolution).** A collar exists along the full length of an incoming front, "with a transverse width independent of its distance from null infinity". The width depends on bounds of the conformal data on the faces.

- With this variant (R2) can be replaced by a bound on the front alone: for each T there is c such that the conformal data on C_c∩{0 ≤ s ≤ T} have a bound K(c,T) whose collar width is larger than the conformal depth ~1/c of the front. [I]
- Under (EX) the number K(c,T) is finite for each fixed c, since the front stays in a compact set. So only growth of K(c,T) as c → ∞ can violate the condition. Bounded K is not required, and slow growth is allowed.
- *One point is not verified:* 13.1 fixes a lower bound for the depth of the rectangle. The use needs a small depth. I expect no problem, because shorter rectangles are easier.

---

## 5. Main theorem

> **Theorem 5.1 (horizon form of weak censorship) [P, from Theorem 4.1].** *Let M be the maximal vacuum development of data in X_R. Suppose:*
> - *(EX) each future inextendible causal curve with compact trace enters int F (equivalently, each E_c is compact);*
> - *(R) the far-zone condition of 4.2.*
>
> *Then future null infinity is complete:*
> - *(a) in the sense of Christodoulou (1999): for every T there is a ball B_c such that every generator of ∂D⁺(B_c) has affine length ≥ T after C₀⁺;*
> - *(b) each generator of 𝓘⁺ exists for infinite retarded time.*
>
> *F may be empty. No condition on horizon area and no condition on focusing at the horizon is used.*

*Proof.* Fix T, and take c, K from (R). Let t\* be as in (R2). The Kerr region gives t\* ≥ 0. Suppose t\* < T.

*Step 1: the front is visible before t\*.* Let p = γ_z(s) with s < t\*. By definition of t\* there is a section S of C_c, with parameters > s, that has a complete outgoing cone of finite norm. By Theorem 4.1 a segment of 𝓘⁺ lies beyond this cone. The generator γ_z goes from p to S. So p ∈ I⁻(𝓘⁺), and p ∉ F.

*Step 2: the front stays in a compact set.* By (R1) γ_z has not left C_c before the parameter t\*. So ρ = c there. With step 1, C_c∩{0 ≤ s < t\*} ⊂ E_c, and E_c is compact by (EX). If γ_z existed only for s < t\*, or for a shorter time, it would be future inextendible and would stay in a compact set. This is impossible. So each γ_z exists at s = t\*.

*Step 3: the front extends a little.* By (R1) there is no focal or crossing point at s ≤ t\*. The parameter at which γ_z leaves C_c or ends is lower semicontinuous in z, and it is > t\* for each z. ∂B_c is compact. So there is δ > 0 such that C_c∩{0 ≤ s ≤ t\*+δ} is a compact smooth null hypersurface in M. Its incoming norms have a common finite bound K′.

*Step 4: extension.* Take S_j from (R2). Apply Theorem 4.1 to the outgoing cone of S_j and to C_c between S_j and {s = t\*+δ}. The width ε depends only on K and K′, and not on j. On C_c the function u is comparable with s, with constants that depend on K and K′. For large j the sections S_j are closer to t\* than a small fraction of min(ε,δ). So there is a section beyond s = t\*+κ, κ > 0, with a complete outgoing cone of finite norm.
The solution of Theorem 4.1 is a globally hyperbolic development of data induced from M. By uniqueness and maximality it lies in M. This contradicts the definition of t\*. So t\* = T.

*Step 5: (a).* Steps 1 and 2 with t\* = T show that each generator of C_c exists and stays on C_c up to each parameter s < T. T is arbitrary, and B₀ does not depend on T.

*Step 6: (b).* The cones from sections near s = T are complete and reach 𝓘⁺. Their retarded times tend to infinity with T, because u tends to the affine parameter on the incoming generators at infinity, and the normalization in the early Kerr region is fixed up to a factor 1+O(1/c). So no generator of 𝓘⁺ ends. ∎

> **Corollary 5.2 (horizon hypotheses) [P].** *Let F ≠ ∅, let (H1) and (R) hold, and let (V) hold, or let no focal or crossing point of C_{c_n} lie on H for some c_n → ∞. Then 𝓘⁺ is complete in the senses (a) and (b).*

> **Corollary 5.3 (trapped surfaces) [P].** *Let (R) hold, and let each future inextendible causal curve with compact trace meet I⁺(S) for some closed trapped surface S. Then 𝓘⁺ is complete in the senses (a) and (b).*

> **Corollary 5.4 (the three causes) [P].** *Let M be as in 5.1, F ≠ ∅, and let 𝓘⁺ be incomplete in some direction. Then at least one of these holds.*
> 1. *(H1) fails: a singular end with compact trace is a limit of horizon points.*
> 2. *(H1) holds, and there is a visible singular end as in Proposition 2.2. Its light reaches the horizon only at advanced times that tend to infinity, or never.*
> 3. *(R) fails: for some T, every far front focuses or has no uniform extension data before retarded time T.*

**What this adds to [TC] and [EC].**

| item | before | now |
|---|---|---|
| (H2) | needed in [TC] 3.1 | replaced by maximality and (R); necessary without maximality (3.1) |
| loss in single directions | needed no crossing point on H, and the bound (Φ) | covered; (V) is an alternative to the crossing condition |
| conclusion | "not bounded in all directions" | complete in every direction, with Christodoulou's test |
| gap condition and (Φ) in [TC] 3.5 | assumed | not used |
| EX′ of [EC] 4.3 | open | proved under (R), with "enters int F" in place of "enters F" |

---

## 6. The focusing bound (Φ)

[TC] 3.5 assumes (Φ): −(√j)′ ≤ K/c along γ_z, where j is the area ratio. Let σ̂ be the shear of C_c along γ_z, and Q(s) = ∫₀^s (|σ̂|²+Ric(γ̇,γ̇)).

> **Lemma 6.1 [P].** *Put f = √j. Before a focal point f″ = −½(|σ̂|²+Ric(γ̇,γ̇))f. So −f′(s) = −f′(0)+½∫₀^s(|σ̂|²+Ric)f. If f(0) = 1 and f′(0) ≤ 0, then −f′(s) ≤ −f′(0)+½Q(s). If also f ≥ ¼ on [0,s], then −f′(s) ≥ −f′(0)+Q(s)/8.*

*Proof.* θ = 2f′/f and θ′ = −θ²/2−|σ̂|²−Ric. So f″/f = θ′/2+θ²/4 = −½(|σ̂|²+Ric). Integrate, and use f ≤ 1. ∎

**Consequences in vacuum.** Here −f′(0) = O(1/c).
- While f ≥ ¼, (Φ) is equivalent to Q ≤ K′/c along γ_z. It is a bound on the radiation that crosses one incoming ray.
- *Under regular far-zone bounds (Φ) holds.* With |σ̂| ≤ K/r, as for radiation of bounded amplitude, Q = O(T/c²) on a bounded interval. This is smaller than required by a factor c. [I: the weight of σ̂ is the standard one]
- *(Φ) fails on a ray only if* the radiation received per unit solid angle is at least of order c. Finite total energy excludes this for most directions. This agrees with the solid angle O(M/c) of S1_WEAK, Theorem 2 [R, without referee].
- **Decision.** (Φ) does not follow from the vacuum equations and the decay of the data by an argument that I have. Finite energy gives it in measure only. It follows from (R). Theorem 5.1 makes it unnecessary.

---

## 7. The converse

> **Theorem 7.1 [P].** *Let 𝓘⁺ be as in Section 1, with (A), with a sphere of generators, and complete. If (EX) fails, there are visible points p_n with ρ(p_n) bounded that leave every compact subset of M. For each such sequence the first arrival times at 𝓘⁺ tend to +∞, uniformly over the sphere of generators.*

*Proof.*
1. By Lemma 2.1 E_c is noncompact for some c. A point of E_c is visible, or it is in H. Points of H off Σ are limits of visible points, and H∩Σ∩{ρ ≤ c} is compact. So visible p_n with ρ(p_n) ≤ c+1 exist that leave every compact set.
2. Suppose that first arrivals of a subsequence are at times ≤ U. Then p_n ∈ J⁻(q_n) with q_n in a compact subset of 𝓘⁺. Take limit curves backward from a limit q of q_n, as in [EC] Theorem 3.1. There are three cases.
3. *A subsequence of p_n converges in M.* This is excluded.
4. *p_n ∈ D⁺(Σ∖B_r) with r > c+1.* Then ρ(p_n) > c+1, a contradiction.
5. *p_n → q′ ∈ 𝓘⁺.* By (A) I⁻(q′) contains a point x ∈ D⁺(Σ∖B_r) for each r. For large n, p_n ∈ I⁺(x). So ρ(p_n) > r, a contradiction. ∎

**Meaning.** The converse "complete 𝓘⁺ and F ≠ ∅ imply (H1)" fails only through ends of infinite time delay. Their advanced time is finite, and their light arrives at infinite Bondi time.
- This occurs in the phase b = C. [S: VI, Theorem A (3) and the text after it: "the event horizon with one generator omitted"; VI, text after Corollary 19.36: "At contact the visible emitter approaching the singularity precludes this last compactness conclusion."]
- *Points near the horizon are not meant.* In Schwarzschild arrival times also tend to infinity at H. Those points converge in M.

> **Sharp form [conjecture, open].** *For generic data in X_R: 𝓘⁺ is complete if and only if (EX) holds.*

- "If" is Theorem 5.1, given (R). "Only if" says that infinite time delay at finite advanced time is exceptional.
- In the family of [VI] this is true: the exceptional phase is b = C, a hypersurface of codimension one in their chart ([EC] 3.3) [R].
- It is weaker than statement (DC) of [CS] in one respect: it says nothing on curvature near future timelike infinity.
- "Generic" cannot be removed, by b = C.

---

## 8. (EX) and (H1) from data

### 8.1 Classes

| class | (EX), (H1), (H2) | complete 𝓘⁺ | new? |
|---|---|---|---|
| data near subextremal Kerr, interior arbitrary | hold. In Kerr {r ≥ r₊, v ≤ c} above Σ is compact, and the theorems give this structure up to the horizon [I] | stability theorems: Szeftel 2609.40068, Hintz 2606.28253 (preprints) [R: PW 3] | **no** |
| a near-Kerr exterior, with arbitrary vacuum data inserted in a ball that is strictly black | the same: the visible region does not change ([VI] Theorem 21.3) [S through TC] | the same | **no**: domain of dependence plus stability |
| near Minkowski data | F = ∅ and (EX) holds, since no compact-trace end exists | Christodoulou–Klainerman [R] | **no** |
| [VI], b > C | (EX) holds: "the rest of 𝒱‾ on or above A is relatively compact in MG", and the late region settles to Kerr up to the horizon ([VI] Corollary 19.36) [S; combination I] | [VI] Theorem A (2) [S] | **no** |
| [VI], b = C | (H1) and (EX) fail | complete [S] | – |
| [VI], B < b < C | (H1) fails: horizon sections near the cut are open disks just above B ([VI], after Proposition 19.30) [S] | ends in every direction [S] | – |

**Answer: no class found gives a new completeness result.** Theorem 5.1 explains the known cases in one form. It does not extend them.

### 8.2 A condition on trapped surfaces that is stable up to each finite advanced time
For data d and c < ∞ let **(T_c)** be: there are finitely many closed strictly trapped surfaces S_i ⊂ J⁺(Σ) such that {ρ ≤ c}∖∪I⁺(S_i) is compact.

> **Proposition 8.1 [P].** *(1) The set 𝒢_c ⊂ X_R of data with (T_c) is open. (2) If d ∈ 𝒢 = ∩_c 𝒢_c, then (EX) holds. So with (R) 𝓘⁺ is complete. (3) 𝒢 is a G_δ set. If 𝒢 is dense in an open set 𝒪, then (EX) holds for a residual subset of 𝒪.*

*Proof.* (1) Put W = ∪I⁺(S_i)∪I⁺(Σ∖B̄_c). It is open, and J⁺(Σ)∖W is the compact set in (T_c). Choose a Cauchy hypersurface Σ′ that lies to the future of this compact set over a neighborhood of B̄_c. The part of Σ′ that is needed is compact, and it lies in W. Points of W are reached by timelike curves. By Cauchy stability on the compact slab below Σ′, the surfaces S_i stay strictly trapped and the compact part of Σ′ stays in W for nearby data. So the complement of the new W lies below Σ′, and it is compact. (2) A curve with ρ ≤ c leaves the compact set, so it meets some I⁺(S_i). Use Proposition 2.3 (iii). (3) 𝒢_c decreases in c, so integers c suffice. Use Baire's theorem. ∎

- So (T_c) is a quantitative condition on trapped surfaces. It can be checked in a compact part of the development, and it is open. It excludes visible ends with advanced time ≤ c.
- 𝒢 is not dense in X_R, by the open sets of [VI] [S]. So this is a local tool, and not a proof of WCC.

### 8.3 No condition on a compact part of the data is sufficient
**[I, outline; depends on VI Theorem 10.1 and on gluing.]** Let d be a datum and B_c a ball. Put d in one cone and a distant datum of [VI] Theorem 10.1 in a second cone by Carlotto–Schoen gluing (arXiv:1407.4766), as in [TC] 1.5.
- The new data equal d on B_c. 𝓘⁺ ends at finite time in an open set of directions.
- The estimates of the strip near the last cut were not checked ([TC] 1.5 has the same gap).
- So a class with (EX) must restrict the data up to infinity. Condition (T_c) for one c is never enough.

---

## 9. Search for counterexamples to each step

| step | attack | outcome |
|---|---|---|
| Lemma 2.1 | the limit curve runs to infinity | excluded: ρ ≤ c and a compact set of starting points |
| Lemma 2.1 | F∩Σ has interior in Σ | E_c then contains a compact piece of Σ. No effect |
| Proposition 2.2 | λ runs inside H | excluded by (H1) |
| Proposition 2.3 (iii) | trapped surface visible | excluded by [EC] Theorem 2.3, also if 𝓘⁺ ends early |
| 5.1, step 1 | black points on the front before t\* | excluded, since the front reaches a later section with a complete cone |
| 5.1, step 2, in the phase B < b < C | the front ends at the Cauchy horizon at the last time | (EX) fails there. The theorem does not apply. This is exactly the step that the counterexample violates |
| 5.1, step 4, in the flat Example 3.1 | the extension is not in M | M is not maximal. The theorem does not apply |
| 5.1 with matter (3.3) | concentrated radiation at infinity | (R2) fails. So (R) is necessary for that matter model |
| horizon reaches 𝓘⁺ at the last cut, in vacuum | would give u_last < ∞ with (H1) | compatible with [VI] only on a crease, where neighboring fronts end ([VI] Proposition 19.30). With (EX) and (R) it is excluded |
| 5.1 (b) | the 𝓘⁺ built here differs from a given attachment | 𝓘⁺ is the maximal one by definition. [VI] Proposition 19.35 treats uniqueness for that class [S] |
| Theorem 7.1 | points near H have late arrivals | they converge in M, so they are not in the sequence |
| (R) could be empty | Kerr and near-Kerr exteriors | uniform bounds hold for each T [I] |

**No counterexample found** to Theorem 5.1 or to its corollaries.

**Is (EX) too close to the conclusion?** (EX) is a statement on the region of finite advanced time. Completeness is a statement at infinity. By Section 3.3 the first does not give the second without field equations. By b = C the second does not give the first. So the theorem has content. But (EX) is close to "no visible singularity", so the main difficulty of WCC stays in (EX).

---

## 10. What is open

1. **(R) in vacuum.** Does (EX) imply (R)? Equivalent question: can vacuum radiation concentrate at infinity at a finite retarded time, if the region of each finite advanced time is regular? Positive Bondi mass bounds the total flux. This excludes the 1/|u| mechanism of Section 3.3, whose flux is infinite. It does not bound the norms in (R2).
2. **(V) from (H1).** Can cause 2 of Corollary 5.4 occur? It needs a horizon that the light of the singular end reaches only at advanced times that tend to infinity. No example and no proof.
3. **(EX) or (H1) for a class of large data** that is not near Kerr in its exterior. No method.
4. **The sharp form** in Section 7: infinite time delay at finite advanced time is not generic.
5. **(H2) in vacuum** as a separate statement: is the horizon area o(r²) if (EX) holds?
6. **Data that are not exact Kerr near infinity.** The theorem should hold for the Smooth AF class, given the early strip (4.1). Not written out.

## 11. Weak points for a referee

1. *Theorem 5.1, step 4.* Theorem 4.1 uses its own optical function. I use only that the cones of that function start on C_c at sections comparable with the affine parameter. The constant was not computed.
2. *(R1)* is an assumption on the front, in place of a proof that far fronts have no crossing points at bounded s.
3. *(R2)* is an assumption on outgoing cones. The variant with [II] Theorem 13.1 would weaken it to a growth bound on the front. The use of 13.1 for small depth is an inference.
4. *Uniqueness in step 4* uses the standard theorem for maximal developments, applied to characteristic data inside M.
5. *Proposition 2.3 (iii)* depends on [EC] Theorem 2.3, which has no second reader.
6. *Section 3.3* is an inference from a physics paper. I did not check existence of the bounce or the decay of φ. Examples 3.1 and 3.2 do not depend on it.
7. *Theorem 7.1, step 5* repeats the argument of [EC] Theorem 3.2.

## 12. Sources and search record

- **Opened in this run.** [II], statements of 13.1, 13.5, and 14.1, and the proof of 13.5. [VI], Theorem A, the proof of 19.30 and the area text after it, Corollary 19.36 with proof, and the start of 19.35. Li–Zhu 1406.0048, Main Theorem (statement). Hilditch–Valiente Kroon–Zhao 2104.14948, theorem on local extension of null infinity, and 2006.13757, main theorem (statements; both are variants of Theorem 4.1 for the conformal equations). Luk 1107.0898, abstract. Lozanov–Sasaki 2411.07692, parts.
- **Not opened.** Christodoulou 1999, Christodoulou–Klainerman, Klainerman–Nicolò, Carlotto–Schoen, and the Kerr stability papers. They are used through internal reports.
- **Search (2027-01-01).** arXiv: three queries on characteristic extension of null infinity, completeness with horizons, and weak censorship with horizons. Web: two queries. No statement like Theorem 5.1 was found. Dafermos, gr-qc/0403032, is the spherical analog: absence of first singularities away from the center plays the role of (EX). Coverage is weak. **No novelty claim.**
- **Files.** This report is the only file written in the repository. Downloads were deleted.

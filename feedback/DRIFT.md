# Slow drift along the self-similar family (2026-12-30)

> **Note (2026-12-30, NODUST.md, unrefereed).** NODUST.md claims that no null dust (ingoing or outgoing) appears in any rescaled limit on or inside the past cone of a first singular point, with strong L² convergence in every window and no blueshift hypothesis. If it stands: in 6.1.4 infinitely fast oscillation of ζ_C is excluded; sign changes at a bounded rate remain open.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `drift/`.
Labels: PROVED (argument here, given the listed inputs), PROVED UNDER (hypotheses listed), CITED, CONDITIONAL, FORMAL (argument with a named gap), NUMERICAL (double precision), FAILS, OPEN.
Notation of LIMITS.md: C = past cone of the first singular point O, t = −log r on C, σ = log(r/r_C), a = μ/(1−μ), θ = r∂_rφ, ζ = −r∂_uφ/ν. Subscript C = value on C. K = k² = parameter of the self-similar family, κ = K/(1−K). θ_K = self-similar collar that is smooth at C. γ = ∫a_C dt.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Smooth data do not drift slowly.** Let O be a first singular point of smooth data, v_* < R, and ε ≤ a_C ≤ 1−ε at late times. If a_C varies slowly and the mean of ζ_C follows ∓√a_C, trapped spheres accumulate at O. No limit and no rate of the drift is assumed. | PROVED (Theorem 4; input: 1991 criterion, exterior classification) |
| 1.2 | **Quantitative form.** There are S, η > 0 that depend only on ε. For smooth **naked** O with ε ≤ a_C ≤ 1−ε, the cone data at late times deviate by more than η from every constant state on **every** window of length S. | PROVED (Theorem 5) |
| 1.3 | **Collar theorem without hypothesis (H3).** At every late time the solution is smooth at C with universal bounds, on a width d·e^{−D(t)}. D is an explicit function of the past blueshift. The same holds outside C, without trapped spheres there. | PROVED (Theorems 1, 2; input: 1991 criterion) |
| 1.4 | **Sparse scales** (open case of REVIEW_SIX.md 4.3.3). Settled if the window is longer than D/(1−K−c). For example, windows [t_n, (1+q)t_n] with q above an explicit constant always suffice. Shorter windows after a long phase of mean blueshift near 1 stay OPEN. | PROVED in the stated range (Theorem 3) |
| 1.5 | Drift to zero amplitude: if a_C → 0 and ζ_C has one sign at late times, O is not singular. | PROVED, given the last-cone extension theorem (Theorem 6) |
| 1.6 | **There is no autonomous drift equation.** For rough data the drift K(t) is a free function. The data next to the singular ray fix it. For data smoother than the background the drift is zero. | Rough existence: PROVED for small K, NUMERICAL for K up to 0.25. Law (2.3): FORMAL |
| 1.7 | So **rough interiors with slow drift, no limit, and rising blueshift exist.** That they have naked exteriors is not proved. | as 1.6 |
| 1.8 | The growth rate of the unstable mode is 2.00K to 2.11K per unit t for 0 < K < 1/3. It is **not** bounded below on the whole family. It is bounded below on K ≥ K₀, and in the clock γ on the whole family. | NUMERICAL; certified at four K and on two intervals; small K: PROVED for weak interiors |
| 1.9 | Every slowly drifting rough interior is linearly unstable. | Small K: PROVED (cited files). K in a compact range: PROVED UNDER a spectral hypothesis (Theorem 7) |
| 1.10 | "Data that stay near the family form a set of positive codimension." Smooth data, K in a compact part of (0,1): the set contains no naked datum. Rough data: | Smooth: PROVED. Rough: CONDITIONAL on one nonlinear estimate (4.4) |
| 1.11 | "Null on amplitude lines" for rough drift by the race of growth against translation. | **FAILS**: for K < 1/3 the mode grows more slowly than the translation (4.5) |
| 1.12 | Two-parameter search, 94 threshold runs: no monotone history of K_c, except at the end of the data. | NUMERICAL (Section 5) |

1.13 **Plain meaning.** A steadily and slowly rising blueshift would be a singularity that slides along Christodoulou's family of exact solutions. For smooth data this cannot be naked. Smooth data stay smooth at the past cone, and Christodoulou's naked solutions are rough there. A smooth, almost constant state always produces trapped spheres. For rough data the sliding is possible, and its speed is chosen by the data.

1.14 **What this does not do.** It does not close weak censorship. A steadily rising blueshift that comes from cone data which vary by a fixed amount at every scale is still open (Section 6).

## 2. Task 1: the drift equation

2.1 **The dynamical system.** Take the interior as a function of the central field φ_c(U), U = −log(proper time to O). The state at time U depends only on φ_c on [U,∞) (PATH.md 2.1). The evolution is the translation φ_c(·) → φ_c(·+s). This is autonomous. The equations in collar form are LIMITS.md (2.1) to (2.3).
- *Stationary states modulo φ → φ + const:* φ_c = −kU. So they form one curve, with parameter k. This is Christodoulou's family.
- *Kernel.* The derivative Z_K of the state in K is a zero mode modulo field shift. With the field shift it forms a Jordan block of size 2: ∂_k(kU) = U.

2.2 **Drift in rough classes is a free function.**
- 2.2.1 **Proposition 1 [PROVED for small amplitude].** Let k₁(U) be bounded in C², with values in a compact subset of (0,∞). For small δ₀ > 0 there is an interior, with a regular center and bounds H1 to H3 of UNIFORM.md 2.1, whose central value of ∂_ξh is δ₀k₁. If k₁′ → 0 and k₁″ → 0, its limits along t_n → ∞ are exactly the self-similar interiors with k in δ₀·(limit set of k₁).
 *Proof.* Existence is UNIFORM.md 2.3, which needs no repetition. The translates of k₁ are compact in C¹ on compact sets. The fixed point is unique and depends continuously on the central function, by the contraction in the norm sup e^{−ξ/4}abs(w). A limit has a constant central function. By uniqueness it is self-similar. ∎
- 2.2.2 Example: k₁ = 2 + sin log(1+U). The drift never stops, and every k in δ₀[1,3] is a limit. With k₁ monotone and bounded, k converges.
- 2.2.3 So the limit histories of K_c are the lines κ·x, κ > 0. They are nondecreasing, and there is no single limit. **The open class is not empty for rough interiors.**
- 2.2.4 *Larger K* (`adiab.py`, exact interiors from φ_c, −φ_c′ = k(U) = k₀ + k₁cos(2πU/P)). Two grids agree to 1e−4.

| k₀, k₁ | P | range of a_C | range of k² | max abs(a_C(t) − k(t+δ)²), best δ | dK_c/dU, min to max |
|---|---|---|---|---|---|
| 0.4, 0.1 | 10 | 0.108 to 0.223 | 0.090 to 0.250 | 0.0274, δ = 1.1 | 0.105 to 0.228 |
| 0.4, 0.1 | 20 | 0.096 to 0.241 | same | 0.0093, δ = 1.2 | 0.095 to 0.242 |
| 0.4, 0.1 | 40 | 0.092 to 0.247 | same | 0.0026, δ = 1.3 | 0.091 to 0.248 |
| 0.3, 0.15 | 40 | 0.024 to 0.199 | 0.023 to 0.203 | 0.0034, δ = 1.3 | 0.023 to 0.200 |

 So K(t) = k(t+δ)² + O(k″). The central blueshift rises at every time in all 12 runs, at the rate K(t). NUMERICAL.

2.3 **The law, in terms of the data [FORMAL].**
- Near C, on the ray with label x = V−v, (2.1) of LIMITS.md gives θ − θ_C = e^{γ(t)}ψ(x) + (smoother). Here ψ is carried by the ray, and abs(σ) ≈ x·e^{b(t)}, b = t − γ.
- In the state K the rough part is c(K)abs(σ)^κ with c(K) ≠ 0 for K < 1/3. Compare at the time t_x with b(t_x) = log(1/x):
 (2.1) ψ(x) = c(K)e^{−γ(t_x)}, and so
 (2.2) **K/(1−K) at time t_x = d log abs(ψ)/d log x + O(K′/K)**.
- So the parameter at time t_x is the local Hölder exponent of the data at distance x from the singular ray. The drift can have every slow rate. There is no universal law and no logarithmic correction.
- *Solvability condition.* Insert θ = θ_{K(t)} + w, ∂_tw = L_Kw − K′Z_K + (quadratic). The rough part of Z_K is c·κ′(K)·abs(σ)^κ log abs(σ). The adjoint zero mode is a functional of the leading rough term at C. For w with regularity above κ it gives **K′ = 0** at every order. For w at regularity κ, K′ is the incoming datum (2.2).
- *Gap.* I did not write the error bounds in (2.2), or the adjoint operator in a fixed space.

2.4 **Can a drift stay in the naked range for infinite time?** Rough interiors: yes (2.2). Smooth data: no (Section 3).

2.5 **Comparison.** Abstracts were read, except where marked.

| equation | behavior | source |
|---|---|---|
| critical wave maps, critical Yang–Mills | rough solutions with a continuum of prescribed rates | Krieger–Schlag–Tataru, [math/0610248](https://arxiv.org/abs/math/0610248), [0809.2114](https://arxiv.org/abs/0809.2114) ("prescribed rate"); that the roughness is on the light cone: [memory], UNVERIFIED |
| the same, smooth data | one stable law, sharp asymptotics; later a discrete list of rates | Raphaël–Rodnianski, [0911.0692](https://arxiv.org/abs/0911.0692); Jeong, [2312.16452](https://arxiv.org/abs/2312.16452) |
| harmonic map heat flow | law (T−t)/abs(log(T−t))² in the stable regime | Raphaël–Schweyer, [1106.0914](https://arxiv.org/abs/1106.0914) (rate from a search summary) |
| this model, rough data | free drift | 2.2 |
| this model, smooth data | the smooth self-similar states are isolated, and slow drift is trapped | Section 3 |

 The pattern is the same: roughness at the cone gives a continuum, and smoothness gives a discrete set. The mechanism is different. In those equations the slow variable is the scale of a static solution. Here scaling is exact, and the slow variable is the field shift rate k.
- *Work on this model.* Singh, [2210.11325](https://arxiv.org/abs/2210.11325) [abstract]: naked singularities near the k-family without exact self-similarity, with perturbations that vanish to high order at O. This is not a persistent drift, as far as the abstract says. Singh–Zheng [2605.16095](https://arxiv.org/abs/2605.16095) and Zheng [2605.16235](https://arxiv.org/abs/2605.16235) claim stability of the family at the regularity of the background; k_selfsimilar/THEOREM.md disputes the linear step. Li [2508.07655](https://arxiv.org/abs/2508.07655): interior instability below that regularity.
- *Search.* Five web searches (one aimed at GitHub and Zenodo) and nine arXiv API requests. I found no statement on slow drift, on "type II" singularities in this sense, or like Theorems 1 to 5. This is not a complete search. I claim no novelty.

## 3. Task 2: smooth data

### 3.1 The lag function

Put b(t) = t − γ(t), so b′ = 1−a_C. By NOLIMIT.md 3.1, a_C ≤ A, A universal. For c in (0,1) define
 D_c(t) = sup_{t₀≤t′≤t}[c(t−t′) − (b(t)−b(t′))] ≥ 0.
So D_c is the height of ct − b(t) above its running minimum. It is 0 exactly at new minima. (H3) says that D_c is bounded. The definition gives, for t′ ≤ t, τ = t−t′, Δb = b(t)−b(t′):
- (3.1) D_c(t) ≥ D_c(t′) + cτ − Δb.
- (3.2) D_c ≥ (1+η₁)D_{c₁} for c₁ < c, η₁ = (c−c₁)/(c₁+A). (Use the best t′ for c₁. There D_{c₁} ≤ (c₁+A)τ, and D_c ≥ D_{c₁} + (c−c₁)τ.)
- (3.3) D_c′ = c−1+a_C where D_c > 0. So if a_C ≤ 1−c−δ on a window, D_c decreases there at least at rate δ until it is 0.
`lag.py` tests (3.1), (3.2), and the propagator bounds below on 300 random histories.

### 3.2 Collar theorems

**Theorem 1 [PROVED; input: criterion of 1991, LIMITS.md 2.2].** Let O be any first singular point of smooth data. Let c in (0,1), and let m be an integer with mc ≥ A+3. There are universal d, B (depending on c, m only) and a time t₂ (depending on the data) such that for t ≥ t₂, ρ(t) = d·e^{−D_c(t)}, −ρ(t) ≤ σ ≤ 0, and j ≤ m
 (3.4) ρ^j·abs(∂_σ^jθ) ≤ B(1+D_c(t))^{1/2} for j < m, and ρ^m·abs(∂_σ^mθ) ≤ B.

*Proof.* The proof of LIMITS.md Theorem 1, with a width that depends on time.
- *Region.* LIMITS.md Lemma 1 needs only (H2), which always holds. For small d and abs(σ) ≤ d: D log abs(σ) = b′ + e, abs(e) ≤ c/4. If abs(σ(t)) ≤ ρ(t), then backward along the ray
 abs(σ(t′)) ≤ d·exp(−D_c(t) − Δb + cτ/4) ≤ ρ(t′)e^{−3cτ/4} by (3.1).
 So the regions abs(σ) ≤ ρ(t) are closed under backward rays.
- *Homogeneous part.* U_m = ∂_σ^mθ has the propagator exp(τ − (m+1)Δb + e′τ), abs(e′) ≤ 1 for small d. The weight gives (ρ(t)/ρ(t′))^m ≤ exp(−mcτ + mΔb). The product is exp(τ − Δb − mcτ + e′τ) ≤ e^{−τ}, because −Δb ≤ Aτ.
- *Source.* Put z(t) = ρ^m sup abs(U_m). Rescale σ = ρs. Lemma 1 (ii) becomes ∫_Iθ²ds ≤ Cℓ(1+log(1/ℓ)+D_c). LIMITS.md Lemma 2 gives ρ^j abs(U_j) ≤ C(1+D_c)^{1/2}(1+z)^{j/m}(log(2+z))^{1/2}. In the source of LIMITS.md (3.1) each monomial has at most m−1 derivatives. So
 ρ^m abs(F_m) ≤ C(1+abs(ζ_C))·ρ(1+D_c)^C·G(z), G(z) = (1+z)^{1−1/m}(log(2+z))^C.
 The factor ρ(1+D_c)^C is bounded.
- *Closing.* z(t) ≤ Ce^{−(t−t₀)}z(t₀) + C∫e^{−(t−t′)}(1+abs(ζ_C))G(z)dt′. G is sublinear, and ζ_C is square integrable on unit windows with a universal bound (LIMITS.md (2.4)). So z ≤ B + C·z(t₀)e^{−(t−t₀)/2}. ∎

**Theorem 2 [PROVED; same input].** Let c₁ < c, and (m−1)c₁ ≥ A+3. There are universal s, B and a time t₃ such that for t ≥ t₃ the exterior exists for 0 ≤ σ ≤ R(t) = s·e^{−D_c(t)}, has no trapped sphere there, and
 (3.5) abs(θ(t,σ) − Θ(t,σ)) ≤ B(σ/ρ₁(t))^{m−1}, ρ₁ = d·e^{−D_{c₁}}, Θ = Σ_{j<m}∂_σ^jθ(t,0)σ^j/j!.

*Proof.* As LIMITS.md 3.4, with weights.
- By (3.2), R/ρ₁ ≤ (s/d)e^{−η₁D_{c₁}}. So (1+D_{c₁})^N·R/ρ₁ ≤ C_Ns for each N. This absorbs all powers of D_{c₁}.
- Theorem 1 with c₁ bounds the jets. So ∫₀^RΘ² ≤ Cs, and the reference functions â, Ŵ, ζ̂/(1+abs(ζ_C)) are bounded. In the variable σ/ρ₁ their derivatives are at most C(1+D_{c₁})^N. The residual vanishes to order m at C. So it is at most C(1+abs(ζ_C))(1+D_{c₁})^N(σ/ρ₁)^m.
- Put δ = θ−Θ, p = m−1, E = sup ρ₁^p abs(δ)σ^{−p}. While abs(δ) ≤ 1,
 D abs(δ) ≤ (a_C+e′)abs(δ) + C(1+abs(ζ_C))(1+D_{c₁})^N[∫₀^σabs(δ) + (σ/ρ₁)^m].
 The weighted propagator is at most exp(τ−Δb−pc₁τ+e′τ) ≤ e^{−τ}. The weighted source is at most C(1+abs(ζ_C))(1+D_{c₁})^N(Eσ + σ/ρ₁) ≤ C(1+abs(ζ_C))s(E+1).
- Start at t₁ with rays σ ≤ ε, where E(t₁) ≤ C(t₁)ε. So E ≤ CE(t₁) + Cs(1+sup E), and E ≤ Cs. This improves abs(δ) ≤ 1.
- The region fills [0,R(t)]: the ray from ε satisfies σ(t) ≥ ε·e^{Δb−cτ/4} while it is in the region, and R(t) ≤ s·e^{Δb−cτ} by (3.1). The quotient tends to infinity. ∎
- *So trapped spheres outside C always keep the distance s·e^{−D_c(t)} from C.* No hypothesis on O is used, except that it is a first singular point of smooth data.

### 3.3 Almost constant windows

**Theorem 3 [PROVED; inputs: LIMITS.md 2.2 and 4.2, COUNTING.md 4.1].** Let O be a first singular point of smooth data with v_* < R. Let t_n → ∞, S_n → ∞, 0 < K < 1, 0 < c < 1−K, and
- (i) sup abs(a_C − K) → 0 on I_n = [t_n, t_n+S_n];
- (ii) ∫_τ^{τ+1}ζ_Cdt → −√K, uniformly for [τ,τ+1] in I_n (or +√K);
- (iii) S_n − D_c(t_n)/(1−K−c) → ∞.

Then κ is not an integer, and trapped spheres accumulate at O.

*Proof.*
- *Step 1.* By (3.3) and (iii) there is a part J_n of I_n with length tending to infinity on which D_c ≤ 1. So Theorems 1 and 2 hold on J_n with fixed widths.
- *Step 2.* ∫ζ_C² = ∫a_C − [log(1+a_C)] over unit windows tends to K. With (ii), ∫(ζ_C+k)² → 0.
- *Step 3, jets.* θ_j = ∂_σ^jθ(t,0), j < m, solve θ_j′ = ((j+1)a_C−j)θ_j + F_j. They are bounded on J_n. A limit far from both ends of J_n is a bounded solution on ℝ with constant coefficients. As in LIMITS.md 4.3 Step 4, it is the jet of θ_K, and κ is not an integer. So the jets converge, uniformly on the part of J_n at distance at least L_n from its ends, for some L_n → ∞.
- *Step 4, profile.* Take m with p = m−1 > κ. By (3.4), (3.5), and Step 3, Δ = θ−θ_K satisfies abs(Δ) ≤ ω_n + C abs(σ)^p for small abs(σ), with ω_n → 0. Trace rays back by the time T. The starting points satisfy abs(σ′) ≤ C abs(σ)e^{−(1−K−e′)T}. The growth of Δ is at most Ce^{(K+e′)T}. So
 abs(Δ(t)) ≤ Ce^{(K+e′)T}[ω_n + Ce^{−p(1−K−e′)T} + ω_n(T)], ω_n(T) → 0 for fixed T.
 p(1−K) > K. Take T large and then n large. So θ → θ_K uniformly on abs(σ) ≤ s₃.
- *Step 5.* LIMITS.md 4.3, Step 6, gives a trapped sphere at radius of order e^{−t_n}. ∎

3.3.1 **Rough limits along sparse scales.** Let μ(t_n+t,σ) → μ_K(σ) for −d* < σ < 0 on windows of length S_n → ∞, uniformly in the window, where μ_K belongs to a self-similar interior.
- LIMITS.md 4.4 Step 1 gives (i). If (iii) holds, Theorem 1 gives C^m bounds on J_n. So the interior is smooth at C. This excludes every member with K < 1/3, and every rough one.
- *Always sufficient length.* D_c(t) ≤ (c+A)(t−t₀). So S_n ≥ q·t_n with q > (c+A)/(1−K−c) is enough.
- *For almost every naked amplitude* on a line [UNDER (X), (E)]: λ(y,v) ≥ C⁻¹(V−y) on whole cones (NOLIMIT.md 2.5), and r_C ≤ V−y because λ ≤ 1. So e^{−γ} ≥ C⁻¹e^{−t}, that is **b(t) ≥ −C**. So D_c ≤ (1+c)t + C, and every q > 1/(1−K) is enough.
- *Still OPEN:* windows with S_n ≤ D_c(t_n)/(1−K−c), for every c. They need a long earlier phase in which b is far below its past maximum. First failing line: Step 1.
- So this settles the referee's case (i) of REVIEW_SIX.md 4.3.3 in part, and case (ii), slow drift of a_C, completely for ε ≤ a_C ≤ 1−ε.

### 3.4 No slow drift

**Theorem 4 [PROVED, same inputs].** Let O be a first singular point of smooth data, v_* < R. Assume slow variation: a_C(t+x)−a_C(t) → 0 for each x, uniformly for x in compact sets, and a sign ϵ = ±1 with ∫_t^{t+1}(ζ_C + ϵ√a_C)ds → 0. Assume limsup a_C > 0 and one of
- (a) a_C ≤ 1−ε at late times; or
- (b) limsup(b(t) − ct) = ∞ for some c > 0.

Then trapped spheres accumulate at O. So O is not naked. No convergence of a_C and no rate is assumed.

*Proof.* (a) implies (b). Let (b) hold with c. There are arbitrarily late times t′ at which b−ct has a new maximum. There D_c(t′) = 0 and a_C(t′) ≤ 1−c.
- If a_C(t′_n) ≥ ε′ > 0 along a sequence, take a subsequence with a_C(t′_n) → K in [ε′,1−c]. By slow variation (i) and (ii) hold on windows of some length S_n → ∞. Use c/2 in place of c. D_{c/2} ≤ D_c = 0 at t′_n, and c/2 < 1−K. So Theorem 3 applies.
- If a_C(t′) → 0 along these times, take ε′ < min(limsup a_C, c/2). After t′_n let t″_n be the next time with a_C = ε′. Up to t″_n, a_C ≤ ε′, so D_{c/2} stays 0. Apply Theorem 3 at t″_n with K = ε′. ∎

**Theorem 5: a universal speed [PROVED, same inputs].** For each ε > 0 and C₀ there are S, η > 0 with this property. Let O be as above and t ≥ T(data). Let D_{ε/2}(t) ≤ C₀. If for some K in [ε,1−ε] and some sign
 abs(a_C−K) ≤ η on [t,t+S], and abs(∫_τ^{τ+1}(ζ_C ± √K)) ≤ η for [τ,τ+1] in [t,t+S],
then there is a trapped sphere with radius between C⁻¹e^{−t} and Ce^{−t}, C = C(ε,C₀).
*Proof.* If not, there are data h_n, constants S_n → ∞, η_n → 0, and times t_n ≥ T(h_n), without such a sphere. The constants in Theorems 1 and 2 are universal after the time T(h_n). So the proof of Theorem 3 applies to this sequence of different solutions, with K_n → K along a subsequence. Contradiction. ∎
- If ε ≤ a_C ≤ 1−ε at all late times, D_{ε/2} → 0. This is 1.2.
- S and η are not explicit, because the proof uses compactness. For small K the natural scale is S ~ 1/K, since θ_C relaxes at rate K.

3.4.1 **Closeness to the rough family at one time is impossible.** Let 𝒞 be a compact set of K in (0,1) for which the interior is rough at C. There is ε₁(𝒞,C₀,c) > 0 such that at every late time with D_c(t) ≤ C₀, the sup distance of μ(t,·) on [−d*,0] from {μ_K : K in 𝒞} is at least ε₁. PROVED: Theorem 1 puts θ(t,·) in a set that is compact in C⁰ and consists of C^{m−1} functions. For K in 𝒞, a positive distance of μ_K from this set follows from LIMITS.md 4.4 Step 3. **So slowness is not needed at all for drift along the naked part of the family.** Slowness is needed only in Theorem 4, which has no hypothesis on the interior.

3.4.2 **Drift to K = 1.** (b) covers it if b grows at least linearly along a sequence. If b(t) ≤ o(t), the mean of a_C tends to 1 along a sequence of times. OPEN. If also K_c has growth rate β > 1 in log 1/(V−y), such amplitudes have measure zero on lines UNDER (X), (E_c) (NOLIMIT.md 4.4). In a drift with a_C → K > 1/2 this holds.

### 3.5 Drift to zero

**Theorem 6 [PROVED, given arXiv:2612.33501 for the last cone].** There is a universal k_* > 0. Let O be a first singular point of smooth data, a_C ≤ 1/2 at late times, and let ζ_C have one sign at late times. Then limsup abs(ζ_C) ≥ k_*.
*Proof.* With c = 1/4, D_c → 0 by (3.3). By Theorem 1, abs(θ_C) ≤ B at late times, B universal. From θ_C′ = a_Cθ_C + ζ_C,
 (3.6) abs(∫_{t₁}^tζ_C) ≤ 2B + B∫_{t₁}^ta_C.
From (2.3) of LIMITS.md, ∫a_C ≤ ∫ζ_C² + 1. If ζ_C has one sign and abs(ζ_C) ≤ 1/(2B), then ∫abs(ζ_C) ≤ 2B + ½∫abs(ζ_C) + B. So ∫abs(ζ_C) ≤ 6B, and ∫a_C < ∞. Then γ is bounded on the last cone. By the extension theorem O is not singular (NOLIMIT.md 5.3, with the remark there on smooth data). ∎
- (3.6) holds without a sign. So for weak smooth singular points the mean of ζ_C is of second order: abs⟨ζ_C⟩ ≤ B⟨a_C⟩.
- In words: a weak smooth singular point must oscillate. A slow drift k ~ 1/t is the borderline of (3.6), and it has finite blueshift.

## 4. Task 3: instability along the family

4.1 **Growth rate per unit t** (k_selfsimilar/scan.csv, 34 values):

| K | 0.01 | 0.05 | 0.12 | 0.2 | 0.3 | 0.33 |
|---|---|---|---|---|---|---|
| rate/K | 2.019 | 2.075 | 2.106 | 2.083 | 2.022 | 2.002 |

- Certified: K = 1/10, 1/100, 1/1000, 1/10000, and, without review, intervals around 0.1 and 0.01 (THEOREM.md 5.6). For all small K: PROVED through INEQUALITY.md 1.2.
- **No uniform lower bound for K → 0.** For K ≥ K₀ the bound is about 2K₀. In the clock γ the rate is about 2 on the whole naked part. γ → ∞ at every singular point (2612.33501), so the total growth is infinite for every drift, also for K → 0.
- This mode is rough at C (THEOREM.md L4). It is not an instability in C^∞.

4.2 **Weak drift [PROVED, UNIFORM.md Theorem 1].** On each interior of Proposition 1, an open set of perturbations, with smooth ones supported strictly inside C, grows at least like e^{(2−Cδ₀²)γ(t)}.

4.3 **Theorem 7 [PROVED UNDER (S)].** Y = the space of UNIFORM.md 1.2. (S): for K in [K₀,K₁], the linear flow at the state K has a simple real top rate Λ(K) in Y, continuous in K, and all other spectrum has rate at most Λ(K)−g, g > 0. Assume that the interiors with parameter in [K₀,K₁] lie in the class 𝒢 of UNIFORM.md 3.2. Then there is δ₁ > 0 such that every drift in this class with abs(k′)+abs(k″)+abs(k‴) ≤ δ₁ has an open cone of growing perturbations, with rate at least the mean of Λ(K(t)) minus o(1) as δ₁ → 0.
*Proof.* Let ℓ_K be the adjoint eigenfunctional and e_K the eigenvector. On a window of fixed length L the flow of the drift is Φ_KJ + o(1) in norm, with J a change of variable close to the identity (UNIFORM.md Lemma 1). J is not close to 1 in norm. But ℓ_K is an integral against an L¹ density, so ‖ℓ_K∘J−ℓ_K‖ → 0, and e_K is one continuous function, so ‖Je_K−e_K‖ → 0. Write f = βe_K + G, ℓ_K(G) = 0. Then
 β₁ = e^{ΛL}β + o(1)(abs(β)+‖G‖), ‖G₁‖ ≤ Ce^{(Λ−g/2)L}‖G‖ + o(1)(abs(β)+‖G‖).
Fix L with Ce^{−gL/2} ≤ ¼. The cone ‖G‖ ≤ abs(β) is preserved. K changes by O(δ₁L) from window to window, and ℓ_K, e_K are continuous in K. ∎
- *Status of (S).* Existence of the mode: 4.1. Essential rate in Y: K+δ(1−K), below 2K for small δ. One zero in the scanned box: NUMERICAL (THEOREM.md 9.7). The box is −1 < Re σ < 5, so it includes all relative rates above 0. Transfer of the scan from the weighted Hölder class to Y: not checked.
- That ℓ_K is an integral against an L¹ density uses the compact part of the flow (REVIEW_THREE.md 2.4). I did not write this out again.

4.4 **Center-stable statement.**
- *Smooth data.* Nothing is necessary. By Section 3, the smooth data with v_* < R that stay near the family with K in a compact part of (0,1) are not naked. For K in the rough part there are none.
- *Rough data.* Let 𝒲 be the set of interiors, compared **on the same cone C**, that stay within δ₂ of the family with K in [K₀,K₁] for all t ≥ 0. Claim: differences of two elements of 𝒲 lie outside the unstable cone, so 𝒲 is a Lipschitz graph of codimension at least one. CONDITIONAL on (S) and on
 **(ND)** If w₁, w₂ are two interiors in the δ₂-tube on a window of length L, then ‖(w₂−w₁)(L) − Φ_{w₁}(L)(w₂−w₁)(0)‖_Y ≤ ω(δ₂)‖(w₂−w₁)(0)‖_Y, ω(δ₂) → 0.
- *Proof from (ND).* Suppose a difference is in the cone. Then β grows by a factor above 1 in each window, and the difference stays in the cone. After a finite time it exceeds 2δ₂. Contradiction.
- *Exact missing input.* (ND) is a nonlinear difference estimate in the sup norm. First failing line: the ray displacement term (ρ₂−ρ₁)∂_ξw₂. It contains a derivative of the state, which the tube in Y does not bound. In weak interiors H2 bounds ∂_ξw, and ECHOING.md 2.5.2 treats the term by partial integration in t. For this I expect (ND) to hold for K₀ small, by replacing 2B(w,ẇ) with the exact identity a₂−a₁ ≈ 2B(½(w₁+w₂),w₂−w₁). FORMAL.
- *Different singular rays.* If the data differ by τ′g, g supported strictly inside C, the labels V₁ and V₂ can differ. FORMAL argument that this is harmless: let t_V = log(1/abs(V₁−V₂))/(1−K). If the mode is still small at t_V, the two solutions are close there. But one of them is singular on a ray on which the other one is regular for a bounded further time. This contradicts continuous dependence. So the mode reaches size of order one before the shift is visible. The same input (ND) is needed.

4.5 **Null on amplitude lines: FAILS by the known methods.**
- Per unit of log 1/(V−y) the mode has the exponent 2K/(1−K)·(1+small). It is below 1 at all 34 values of K in 4.1 (0.87 at K = 0.3, 0.99 at 0.33) [NUMERICAL]. The translation of the singular ray has exponent 1.
- So the argument "growth exponent above 1 implies measure zero" (NOLIMIT.md 4.4, SHARP2.md Theorem 5) stops exactly on the naked range. First failing line: (V−y)·∂_sK_c does not tend to infinity. SHARP2.md 6.7 sees this numerically at K = 0.1 and 0.2.
- The order argument (SHARP2.md Theorem 1) needs a decrease of K_c. Here K_c rises.

## 5. Task 4: numerical search for a monotone history

5.1 **Method** (`mono.py`, refcode/ref.py, 401 rays, clustered at V). Lines s(h₁+p·h₂). For each p the amplitude is tuned to the threshold (relative distance 1e−13). The second parameter p is scanned. I record the longest interval in L = −log(1−y/V) on which K_c does not decrease. Families: pp (two Gaussian pulses), pl (a smoothed logarithm plus a pulse, made to imitate the k-family), sm (v e^{−v} plus a pulse).

5.2 **Results.** 31 or 32 values of p in [−1.5,1.5] per family, 94 runs. The resolved range has length 4.4 to 6.2 in L.
- **89 runs with V < 0.99R:** the smallest slope of K_c is between −2.43 and −0.76 in every run. The longest interval without a decrease has length 1.82, 1.79, and 1.56 (pp, pl, sm). So no monotone history was found.
- **5 runs (sm, p = −0.1 to 0.3) have V at the last ray, R = 5.** Four of them have a monotone K_c with slope 0.34 to 0.98. This is an end-point effect: ordinary collapse, cut at the end of the data (NOLIMIT.md 7.3). *Check:* the data for p = −0.1, 0, 0.1, and 0.2 on R = 20 with 801 rays have V = 14.85, 14.43, 13.21, and 10.79, and the smallest slope is between −0.86 and −0.94. At R = 12 three of them still end at the last ray. So such lines need a large domain.

5.3 **Limits of the test.** 401 rays in the scan, one scheme, no second grid except for the check above, three families, about two to three half periods. Tuned data with one growing mode always meet the first echoing solution. So this test cannot find a solution with two or more growing modes, except when p is exactly at its threshold. It supports Theorem 4, and it does not test the open cases of Section 6.

5.4 LIMITS.md Section 8 already contains the related test: smoothed rough data leave the k-family after the time log(1/w)/(1−K).

## 6. What remains of the class

6.1 Smooth data, v_* < R, naked O, nondecreasing limit history of K_c. After this file, one of these must hold:

| case | description | status |
|---|---|---|
| 6.1.1 | **Not slow.** The cone data deviate by at least η from every constant state on every window of length S, and still K_c rises | OPEN. This is now the main case |
| 6.1.2 | **Mean blueshift near 1.** b(t) = t−γ(t) is at most o(t). No time with a uniform collar is known | OPEN. If β > 1: measure zero on lines UNDER (X), (E_c) |
| 6.1.3 | a_C comes close to 0 again and again or stays small, and ζ_C changes sign | OPEN |
| 6.1.4 | Slow variation of a_C, but ζ_C oscillates rapidly, so that its mean is not ∓√a_C | OPEN. Fast oscillation is the null dust limit of NOLIMIT.md 3.4. Theorem 1 excludes dust in the collar at times with bounded D_c, but it does not control ζ_C |

6.2 **Slow center against slow cone.** Theorem 4 is about slow variation on the cone C. A central blueshift with linear limit histories does not obviously give it. Missing: *an eternal interior with K_c exactly linear in log 1/(V−y) is self-similar.* This is one functional equation for one function φ_c. OPEN. If the whole rescaled solution is slow, both conditions hold.

6.3 So "slow drift along a family of near-stationary states" is closed for smooth data, for blueshift bounded away from 0 and 1. The larger class "monotone K_c" of NOLIMIT.md 6.1 is not closed.

6.4 **Effect on the chain.** In NOLIMIT.md 6.4.1, (M), one may now assume that the limit history does not come from slowly varying cone data with the stated bounds. The assumption (H3) of LIMITS.md Theorem 5 and Proposition 6.1.4 can be replaced by bounded D_c at the times t_n, for the collar part.

## 7. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 survives a second reader | 88 % |
| Theorem 2 survives (possibly with small repairs) | 83 % |
| Theorems 3 to 5 survive | 82 % |
| Theorem 6 survives, given its input | 85 % |
| Theorem 7 survives, given (S) | 78 % |
| (ND) true for small K₀ / proved in one year | 70 % / 20 % |
| Case 6.1.1 is empty / proved empty in two years | 60 % / 3 % |
| Weak censorship for smooth data in this model from this route | below 2 %, unchanged |

## 8. What to check first

- 8.1 Theorem 1: the weighted propagator, and the interpolation on an interval of length ρ(t).
- 8.2 Theorem 2: absorption of the powers of D_{c₁} by (3.2), and the reference functions in the scaled variable.
- 8.3 Theorem 3, Step 4. It replaces the passage to an eternal limit in LIMITS.md 4.3.
- 8.4 *Used and not checked again:* the 1991 criterion, LIMITS.md 4.2 for K < 1/3, COUNTING.md 4.1, both extension preprints, UNIFORM.md 2.3 and Lemma 1.
- 8.5 The constant A is universal but very large (NOLIMIT.md 3.1). The largest a_C on threshold runs is about 1.1.

## 9. Files (`drift/`, run inside after `. ./env.sh` with `$PY`)

lag.py (3.1), adiab.py and adiab.log (2.2.4), mono.py, mono_*.jsonl, and mono_*.log (Section 5; sm12 and sm20 are the larger domains; resumable, one line per p).

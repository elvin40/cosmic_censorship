# Random smooth data and naked singularities (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, Bondi form. Data h = ∂_r(rφ) on the first cone, label v = r there. Notation of WCC.md, SHARP2.md, and NOLIMIT.md. One author, no second reader. Script and logs: `smoothnoise/`.
Labels: PROVED (proof here), PROVED UNDER (hypotheses listed), CITED, NUMERICAL (double precision, not certified), FORMAL, OPEN, REFUTED.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem A.** For every n ≥ 1 there is one Gaussian measure γ_n on C^n([0,R]), with full support, such that for **every** C^∞ datum h₀ and every noise strength a > 0, h₀ + a·(noise) has probability zero of a first singular point of the types in 3.2. These types include limits on the echoing solutions 1, 2, and 3. | PROVED UNDER (X), (E_c). The property of solutions 1 to 3 that is used is NUMERICAL |
| 1.2 | **Theorem B.** The same for *every* probability measure on C^∞, C^k, analytic, or Gevrey data, for all strengths a outside a countable set (a Lebesgue null set for the growth and entropy types). | PROVED UNDER (X), (E_c) |
| 1.3 | **Theorem C.** The set is shy in C^n, n ≥ 1, and in C^∞, and null for every nondegenerate Gaussian measure, if one local condition (D) holds: near each such datum, the amplitude derivative of the central blueshift dominates the derivative in all other directions, for late rays. | PROVED UNDER (X), (D) or the weaker (D′) |
| 1.4 | (D) holds in tests: three lines, up to nine other directions, distances 1e−1 to 1e−10 from threshold, both sides. The ratio of derivatives is bounded and tends to one constant. | NUMERICAL (Section 6) |
| 1.5 | **The jet argument for solutions 2 and 3 fails.** For smooth data the jet of the exterior at the singular ray is fixed by the interior, and it is automatically the correct one. It gives no condition, so no probability zero. | PROVED (Proposition 1) |
| 1.6 | "Countable on each line through 0" does **not** imply shy, also not for closed sets. | PROVED (Proposition 2) |
| 1.7 | Shy in C^n or C^∞ with no hypothesis beyond (X), (E_c). | OPEN |

1.8 **What is new against WCC.md Theorem 3.** That theorem uses noise outside the cone, and it stops at regularity e (0.63, 1.95, 3.30). Theorem A uses noise in the interior, and it has no upper limit of regularity. The price is hypothesis (E_c). Theorem A does not say "shy": base data are restricted to H^{n+1}, not to all of C^n.

## 2. Exterior noise cannot work for smooth data

2.1 **Setting.** O is the first singular point, N its past cone, V its label, t = −log r on N, σ = log(r/r_N), γ = ∫a_N. (H3) is the blueshift gap with constant c (LIMITS.md 2.3). (H2) always holds (NOLIMIT.md 3.1).

2.2 **Proposition 1 [PROVED; input: LIMITS.md Theorems 1 and 2, and so the 1991 trapping criterion].** Let m be an integer with (m−1)c > 1. Let h₁, h₂ be in C^m([0,R]), equal on [0,V], V < R the first singular label, with (H3). Then:
- (i) All derivatives of h₁ and h₂ up to order m agree at V. All jets ∂_σ^jθ, j ≤ m, agree on N.
- (ii) There are s₂ > 0, t₂, C, and ν > 0 such that both exteriors exist without trapped spheres for 0 ≤ σ ≤ s₂, t ≥ t₂, and abs(θ₁−θ₂) ≤ Ce^{−ν(t−t₂)}σ^{m−1} there.
- (iii) Let S > s₂. If the first exterior is regular for σ ≤ S, t ≥ t₂, with uniform bounds for a, abs(θ), and W^{±1}, then the second is regular there for late t, and the difference tends to 0. So trapped spheres at bounded σ occur for both or for neither.

*Proof.*
- (i) A C^m function on [0,R] has two-sided derivatives. The left ones are fixed by the interior. The jets of θ on N at time t depend only on the solution for v ≤ V.
- (ii) LIMITS.md Theorem 2 applies to both. Its reference function Θ is built from jets on N. So Θ is the same, and abs(θ_i−Θ) ≤ Cσ^{m−1} for t ≥ t₂. Put Δ = θ₁−θ₂ and p = m−1. The two solutions are exact, so the inequality LIMITS.md 3.4.3 holds without the residual term:
 D abs(Δ) ≤ (a_C+Cσ)abs(Δ) + C(1+abs(ζ_C))∫₀^σabs(Δ), D log σ = 1−a_C+O(σ).
 With q = abs(Δ)σ^{−p}, and E(t) = the supremum of q over the backward rays of {σ ≤ s₂},
 Dq ≤ (1−(p+1)(1−a_C)+Cσ)q + C(1+abs(ζ_C))σE(t).
 (H3) and (p+1)c = mc > 1 give a rate −ν₀ < 0 for the first term. By LIMITS.md (2.4), ζ_C has bounded square integral over unit intervals. Take the weight e^{ν₀(t−t₂)/2} as in LIMITS.md 3.3.4. The second term is at most Cs₁ times the weighted supremum. For small s₁ it is absorbed. So E(t) ≤ Ce^{−ν(t−t₂)}E(t₂).
- (iii) In the region the ray from σ = s₂ reaches σ = S after a bounded time, because W is bounded above and below and rays move outward. So the region s₂ ≤ σ ≤ S at time t is determined by data on σ = s₂ and on one cone at a time t−C, on bounded characteristic rectangles with r > 0. There the solution depends continuously on the data, also through a zero of ∂_vr. The data differ by o(1). Repeat over finitely many rectangles. ∎

2.3 **Consequences.**
- 2.3.1 In (3.5) of WCC.md, F(v) = O(v^m) for two smooth exteriors. The bound is about v^e. For m > e there is no contradiction. So Theorem 1 of WCC.md gives nothing for smooth data. This is stronger than WCC.md 3.7.1. It is not only the noise that is flat. The whole jet has no freedom.
- 2.3.2 **The proposal "⌈e⌉ jet conditions on a Gaussian vector with a density" is REFUTED.** For smooth noise the jet at V is known from the noise before V. It is not a vector with a density, given the interior. By (ii) the smooth continuation of the interior never makes a trapped sphere in the collar. So its jet is the correct one, with probability one.
- 2.3.3 Rough noise is different. For noise of regularity p < e the derivatives near order p are new after V. This is the exact range of WCC.md Theorem 3.
- 2.3.4 With c close to 1−⟨a⟩ the condition is m > 1 + 1/(1−⟨a⟩) = e+2: m ≥ 3, 4, 6 for solutions 1, 2, 3. For regularity between e and e+2, Proposition 1 is not proved.
- 2.3.5 *Not covered:* the region near the Cauchy horizon, σ → ∞. So "the interior decides nakedness" is proved only for trapped spheres at bounded σ.
- 2.3.6 So for smooth data, thinness must come from the interior: the growing modes.

## 3. Hypotheses and the set 𝓔

3.1 **Hypotheses**, for data in C^n, n ≥ 1. K_c(y;h) = blueshift −log ∂_vr of ray y at its arrival. v_*(h) = first singular label (∞ if none).
- (X) If sup_{y<V}K_c(y;h) < ∞, then v_*(h) ≠ V. CITED: arXiv:2610.20469, preprint.
- (E_c) (1−e^{−K_c(y;sh)})/s² is nondecreasing in s while v_*(sh) > y. Not proved; numerical support in REDSHIFT.md and RATIO.md.

3.2 **The set 𝓔_R** = all h in C^n([0,R]) with V = v_*(h) < R and one of these:
- (i) *Echoing type.* K_c(V−η) − k(η) → 0 as η → 0, for a continuous k with k(ρη) = k(η) + β log(1/ρ) that is not nonincreasing. The pair (ρ,β) is in a fixed countable set.
- (ii) *Fast growth.* liminf K_c(V−η)/log(1/η) > 1.
- (iii) *Low entropy.* The conditions of NOLIMIT.md Theorem 2 with h_top < β, (B) included, for countably many sets Ω_j.

 Nakedness is not required. So 𝓔 contains more than naked data.
- Solutions 2 and 3 have growth rate e = 1.95 and 3.30. So they are in (ii), and only the leading order of K_c must converge. Solution 1 has e = 0.63 and non-monotone blueshift (NUMERICAL, margin of order 1). It is in (i) if the additive constant and the phase converge, and in (iii) if only the limit histories are the echoing ones and (B) holds.

3.3 **Lemma 1 [PROVED UNDER (X), (E_c)].** For every h in C^n([0,R]), the set {s > 0 : sh ∈ 𝓔_R} has Lebesgue measure zero. For type (i) it is countable.
*Proof.*
- *(i)* SHARP2.md Theorem 1. There k is C¹. Only this is used: there are η₀ > τ₀ > 0 and c > 0 with k(η₀−τ) ≤ k(η₀)−4c for τ in [ρτ₀,τ₀]. For continuous k take η₁ < η₂ with k(η₁) < k(η₂), let η₀ be the first maximum point of k on [η₁,η₂], and τ₀ = η₀−η₁. Compactness gives c. A small change makes η₀, τ₀, and c rational.
- *(ii)* Split into countably many pieces with K_c(V−η;s) ≥ β log(1/η) − j for η ≤ 1/j, with β > 1 rational, and s in a compact interval of (0,∞). Let s < s′ be in one piece with labels V > V′ (v_* is strictly decreasing, SHARP2.md Lemma 1) and V−V′ ≤ δ. Take y = V−2δ < V′. By (E_c), 1 > (s′/s)²(1−e^{−K_c(y;s)}). So 1−(s/s′)² ≤ e^{j}(2δ)^β and s′−s ≤ C_jδ^β. Cover [0,R] by R/δ+1 label intervals of length δ. So the piece has outer measure at most C_jδ^{β−1}(R+δ) → 0.
- *(iii)* NOLIMIT.md Theorem 2. ∎

3.4 **Lemma 2 [PROVED].** (a) 𝓔_R is a Borel set. (b) h ∈ 𝓔_R if and only if h(λ·) ∈ 𝓔_{R/λ}. (c) If R < R′, h ∈ C^n([0,R′]), and h restricted to [0,R] is in 𝓔_R, then h ∈ 𝓔_{R′}.
*Proof.*
- (a) {(y,h) : v_*(h) > y} is open and K_c is continuous there (ANALYTIC.md Theorem 1). So v_* is Borel. For type (i) the convergence says that the functions K_c(V−ρ^mη) − mβ log(1/ρ) on [ρ,1] are uniformly Cauchy in m. The limit satisfies the functional equation. "Not nonincreasing" is a countable condition on the limit. Types (ii) and (iii) are countable combinations of continuous functionals. (In (iii), ω(s) ⊂ Ω says that the distance of the translates to the compact set Ω tends to 0.)
- (b) The equations are invariant under r → r/λ. So K_c(y;h(λ·)) = K_c(λy;h), v_* → v_*/λ. The change η → λη only shifts log η. All conditions are invariant.
- (c) The conditions depend only on h on [0,V], and V < R. ∎

## 4. Theorems A and B

4.1 **The noise.** For n ≥ 1 let Z(v) = P(v) + ∫₀^v((v−s)^n/n!)dB(s) = P + W, with B a Brownian motion and P = Σ_{i≤n}ξ_iv^i, ξ_i independent standard normal variables, independent of B. γ_{n,R} is the law of Z on C^n([0,R]).
- Z is in C^{n,β} for each β < ½. Put p = n+½. W(λ·) and λ^pW have the same law.
- The Cameron–Martin space is H^{n+1}(0,R). It is dense in C^n([0,R]). So γ_{n,R} has full support.

4.2 **Theorem A [PROVED UNDER (X), (E_c)].** For every n ≥ 1, R, a > 0, and h₀ in H^{n+1}(0,R): P(h₀ + aZ ∈ 𝓔_R) = 0. In particular this holds for each h₀ in C^∞([0,R]).

*Proof.*
- **Step 1.** h₀ is in the Cameron–Martin space of aZ. So the laws of h₀+aZ and aZ have the same null sets. It is sufficient to take h₀ = 0.
- **Step 2, amplitude lines.** By Lemma 1, for each outcome, {s > 0 : saZ ∈ 𝓔_R} is Lebesgue null. By Fubini (Lemma 2 (a)), S := {s > 0 : P(saZ ∈ 𝓔_R) > 0} is Lebesgue null.
- **Step 3, dilation.** Suppose P(aZ ∈ 𝓔_R) = δ > 0. Let λ ≥ 1, and define Z on [0,∞). By Lemma 2 (c), P(aZ|_{[0,λR]} ∈ 𝓔_{λR}) ≥ δ. By Lemma 2 (b), P(aZ(λ·)|_{[0,R]} ∈ 𝓔_R) ≥ δ.
- **Step 4, equivalence.** Z(λ·) = P(λ·) + W(λ·). The two parts are independent, and W(λ·) has the law of λ^pW. P(λ·) and λ^pP are nondegenerate Gaussian vectors in the same finite-dimensional space. So their laws are equivalent. Equivalence is preserved when the same independent variable is added. So the law of Z(λ·) is equivalent to the law of λ^pP + λ^pW = λ^pZ.
- **Step 5.** So P(λ^paZ ∈ 𝓔_R) > 0 for every λ ≥ 1. So S contains [1,∞). This contradicts Step 2. ∎

4.3 **Remarks.**
- 4.3.1 *Reason.* A larger amplitude is equivalent in law to a larger piece of the same random function. A larger piece can only have more singular points. So the probability cannot be positive at one amplitude and zero at almost all larger ones.
- 4.3.2 *Exactly what is used:* a local Borel property that is invariant under dilation and null on almost every amplitude line. So for γ_n, "null on almost every amplitude line" and "null for every amplitude" are equivalent. This repairs the gap of SHARP2.md 8.2 and 13.12 for these measures. The example there (law of large numbers) has no such invariance.
- 4.3.3 *(E_c) is needed only for almost every random line.*
- 4.3.4 *Smoother noise.* Take p > n and Z = v^pY(log v), with Y a stationary Gaussian process with covariance e^{−τ²/2}. Almost surely Z is **real-analytic on (0,R]**, and it is in C^n at v = 0. Z(λ·) has the law of λ^pZ. So P(aZ ∈ 𝓔_R) = 0 for every a > 0, by Steps 2, 3, and 5. The finite regularity is only at the first center v = 0, which is far from the singular label. Here h₀ must be 0 or in the Cameron–Martin space.
- 4.3.5 *More base data.* Theorem A holds for each h₀ in C^n for which s^{−1}h₀(s^{1/p}·) − h₀ is in H^{n+1}(0,R) for a set of s ≥ 1 of positive measure. *Proof:* repeat Steps 2 to 5 for h₀+aZ, with λ = s^{1/p}. The law of (h₀+aZ)(λ·) is equivalent to that of h₀(λ·)+saZ = s(s^{−1}h₀(λ·)+aZ), and so to that of s(h₀+aZ). h₀ must be given on the longer interval [0,λR]. This does not include all h₀ in C^n.

4.4 **Theorem B [PROVED UNDER (X), (E_c)].** Let μ be any Borel probability measure on C^n([0,R]), n ≥ 1, or on a space of smoother functions with a stronger Polish topology. For almost every a > 0, a random datum X with law μ satisfies P(aX ∈ 𝓔_R) = 0. For type (i) this holds for all a outside a countable set. If μ is a centered Gaussian measure with Cameron–Martin space H_μ, then for the same a, P(h₀ + aX ∈ 𝓔_R) = 0 for all h₀ in H_μ.
*Proof.* Fubini and Lemma 1 give almost every a. For type (i), {(ω,a) : aX(ω) ∈ 𝓔} is Borel with countable sections. By the Lusin–Novikov theorem it is a countable union of graphs of Borel functions a = U_j(ω). P(aX ∈ 𝓔) > 0 implies P(U_j = a) > 0 for some j. Each U_j has at most countably many such values. The last statement is the Cameron–Martin theorem. ∎
- The almost-every-a statement for one class of data was noted in REVIEW_FOUR.md 7.3.1.
- So there are Gaussian measures with full support on C^∞([0,R]) that give 𝓔 measure zero. Take any one, and a good a.

4.5 **What this says about naked data.** Assume (X), (E_c). For smooth h₀ and almost every sample of the noise γ_n, a naked first singular point with label V < R, if it exists, must be of one of the kinds that NOLIMIT.md 6.1 leaves open:
- a nondecreasing limit history with growth rate at most 1, which is not excluded by 4.5.1;
- entropy at least β; or
- failure of (B).
- 4.5.1 Self-similar limits: trapped spheres accumulate at O if the cone data become constant with mass parameter K in (0,1), n ≥ 4, and (n−2)(1−K) > 2 (LIMITS.md Theorem 3, whose proof uses only this many derivatives). So they are not naked, with no use of probability.
- 4.5.2 *The first kind is not empty in rough classes.* For small k² the rough self-similar naked singularities are stable in a threshold Hölder class (CITED: Zheng, arXiv:2605.16235, through LIT.md). There the naked data contain an open set, so they are not shy. Their blueshift is monotone with rate below 1. So a theorem with no condition of the type 3.2 is false in that class.

## 5. Shy sets

5.1 **Proposition 2 [PROVED].** For every n ≥ 0, C^n([0,R]) contains a closed set 𝒜 that meets each line through 0 in at most one point and that is not shy.
*Proof.*
- *In c₀(ℕ×ℕ).* Let (d_i) be dense, ε_n = 1/(n+8), and α = (α(n)) a sequence of positive integers. Put x(α) = Σ_n2^{−n}e_{(n,α(n))}. Let 𝒦(α) be the set of all k such that, for every n, k has distance at most 2^{−n} from {d_i : i ≤ α(n)}, and abs(k_{(n,q)}) ≤ 2^{−n}ε_n for all q ≥ α(n). Let 𝒜₀ = ∪_α(x(α)+𝒦(α)).
- *Not shy.* Let C be compact. Finite nets exist, and sup_{k∈C}abs(k_{(n,q)}) → 0 as q → ∞. So C ⊂ 𝒦(α) for some α. So 𝒜₀ contains a translate of every compact set. Every probability measure on a Polish space has a compact set of positive measure. So no measure makes all translates of 𝒜₀ null.
- *Closed.* Let z_j = x(α_j)+k_j → z. If α_j(n) is unbounded for some n, then along a subsequence q_j = α_j(n) → ∞, and (z_j)_{(n,q_j)} ≥ 2^{−n}(1−ε_n). But z_{(n,q_j)} → 0 and z_j → z uniformly. Contradiction. So a subsequence of α_j converges at each n to α. Then x(α_j) → x(α), k_j → z−x(α), and each condition of 𝒦(α) is closed and is satisfied for late j.
- *Lines.* Let z = x(α)+k, z′ = x(α′)+k′ be in 𝒜₀ and z′ = cz, c ≠ 0. If α(n) < α′(n) for infinitely many n, the entry (n,α′(n)) gives 1−ε_n ≤ abs(c)ε_n, which is impossible for large n. If α(n) > α′(n) for infinitely many n, the entry (n,α(n)) gives abs(c)(1−ε_n) ≤ ε_n, also impossible. So α(n) = α′(n) for large n, and c lies between (1−ε_n)/(1+ε_n) and its inverse. So c = 1. Also 0 is not in 𝒜₀.
- *In C^n.* C^n([0,R]) is isomorphic to C([0,1]) ⊕ ℝ^n and is separable. It contains c₀, and c₀ is complemented (Sobczyk). So it is isomorphic to c₀ ⊕ Y. Take 𝒜 = 𝒜₀×Y. It is closed. A compact set lies in the product of its projections. A line through 0 meets 𝒜 in at most one point, by the c₀ component. ∎
- So SHARP2.md 8.2 has a definite answer: the implication "countable on lines through 0 ⇒ shy" is **false**. An input from the equations is necessary. 𝒜 is not invariant under dilation. I did not decide if dilation invariance and locality are sufficient for shyness.

5.2 **The missing input.** Let h* be in 𝓔.
- **(D)** There are a neighborhood 𝒰 of h*, y₀ < v_*(h*), and C with
 (5.1) abs(∂K_c(y;h)[g]) ≤ C‖g‖·∂K_c(y;h)[h] for all h in 𝒰, all g, and y₀ ≤ y < v_*(h).
- **(D′)** There are a convex neighborhood 𝒰 of h*, a nonempty open set 𝒢 of directions, y₀ < v_*(h*), and c > 0 with
 (5.2) ∂K_c(y;h)[g] ≥ c(e^{K_c(y;h)}−1) for h in 𝒰, g in 𝒢, y₀ ≤ y < v_*(h).
- (D) and (E_c) imply (D′): (E_c) gives ∂K_c[h] ≥ 2(e^{K_c}−1). Take 𝒰 and 𝒢 in the ball of radius 1/(4C) about h*. Then ∂K_c[g] ≥ ½∂K_c[h] ≥ e^{K_c}−1.
- (D′) says that the order in the amplitude is stable under a small change of the direction. It concerns late rays near one datum only.

5.3 **Theorem C [PROVED UNDER (X), and (D′) at each point of 𝓔].** Let 𝓔 consist of data of types (i) and (ii). Then 𝓔 is shy in C^n([0,R]), n ≥ 1, and in C^∞([0,R]), and it is null for every Gaussian measure with full support and every translate of it. Near h* the probe is one line, with any direction in 𝒢.
*Proof.*
- **Step 1, order.** Shrink 𝒰 such that v_* > y₀ on 𝒰 (v_* is lower semicontinuous). Fix g in 𝒢 and a line b+tg. Its part in 𝒰 is a segment. Write v_*(t) and K_c(y;t).
 *Claim: v_* is strictly decreasing where it is finite.* Let t₁ < t₂, V₁ = v_*(t₁) < ∞, and suppose v_*(t₂) ≥ V₁.
 Case 1: v_*(t) ≥ V₁ on [t₁,t₂]. For y₀ ≤ y < V₁, (5.2) says ∂_t(1−e^{−K_c}) ≥ c(1−e^{−K_c}). So 1−e^{−K_c(y;t₁)} ≤ e^{−c(t₂−t₁)}. So K_c(·;t₁) is bounded up to V₁, against (X).
 Case 2: v_* takes a value below V₁ on (t₁,t₂). It has a minimum m < V₁ on [t₁,t₂], at some t₃ < t₂. Then v_* ≥ m on [t₃,t₂] and v_*(t₂) > m. Apply Case 1 to t₃ and t₂ for y < m. This is again a contradiction.
- **Step 2, consequence.** Let t < t′ with finite labels. Then v_* ≥ v_*(t′) on [t,t′]. So for y₀ ≤ y < v_*(t′), K_c(y;t) ≤ K_c(y;t′), and 1−e^{−K_c(y;t)} ≤ e^{−c(t′−t)}.
- **Step 3, one line.** For type (i), the proof of SHARP2.md Theorem 1 uses only strict decrease of v_* and the order of K_c at rays y → V. Take n there so large that y ≥ y₀. So the set of t is countable. For type (ii), the proof of Lemma 1 (ii) holds with s′−s replaced by t′−t: 1−e^{−c(t′−t)} ≤ e^{−K_c(y;t)}. So the set of t is null.
- **Step 4, global.** For each x, {t : x+tg ∈ 𝓔∩𝒰} is null. So 𝓔∩𝒰 is shy, with the uniform measure on a segment of ℝg as test measure. The space is separable, so countably many 𝒰 cover 𝓔. A countable union of shy sets is shy. For a Gaussian measure with full support the Cameron–Martin space is dense, so g can be chosen in it. Disintegration along g gives measure zero of 𝓔∩𝒰, also for translates. ∎

5.4 **Comparison.** SHARP2.md Theorem 8 needs global convexity (S). SHARP2.md 8.5 needs a C¹ stable manifold, (H1) and (H2). (D′) needs neither. It does not mention growing modes or a limit solution.

5.5 **When (D) is expected [FORMAL].**
- One growing mode: near a naked datum K_c depends on the data mainly through the mode coefficient c(h). So ∂K_c[g] ≈ Φ_c·dc[g], and the ratio in (5.1) tends to dc[g]/dc[h]. It is bounded if Φ_c is positive and dominates the translation term. (E_c) gives Φ_c·dc[h] > 0. This is confirmed in Section 6.
- Solutions 2 and 3 (three and five growing modes): (D) needs that the direction h has a nonzero coefficient in the fastest mode, and that this mode has one sign in K_c. I did not test this.
- (D) must fail at data where the coefficient of h in the fastest mode is zero.

5.6 **Extensions that fail or stay open.**

| extension | result |
|---|---|
| fresh smooth noise outside the cone | no effect in the collar (Proposition 1) |
| finitely many jet conditions at V for e > 1 | satisfied automatically (2.3.2) |
| shy from countability on lines through 0 | false in general (Proposition 2) |
| Theorem A for all h₀ in C^n | OPEN. The step s^{−1}h₀(s^{1/p}·)−h₀ ∈ H^{n+1} fails for rough h₀ |
| Theorem A for one C^∞ noise at every strength a | OPEN. Steps 3 and 4 need noise that is self-similar under dilation. A process that is self-similar with index p has finite regularity at v = 0, or it is a polynomial. Theorem B gives all a outside a null set |
| analyticity in place of (D) | ANALYTIC.md 2.4: the coefficient of the growing mode is only smooth in s for C^∞ data. An analytic function that vanishes on no line segment would be sufficient, but near O analyticity is lost |

## 6. Numerical test of (D) (`smoothnoise/domin.py`)

6.1 **Method.** `refcode/ref.py` carries first Taylor coefficients. So ∂K_c(y;h)[g] is the derivative of the discrete solution, not a difference quotient. Data t(1±ε)h, t = threshold, ε = 1e−1 to 1e−10, rays 0.6V ≤ y < min(v_*,R), constraint error below 0.02. Lines: pulse, pair (as in REVIEW_SIX.md), and wave = sin(3v)exp(−((v−1)/0.8)²). Ratio ρ_g(y) = ∂K_c(y;h_t)[g]/∂K_c(y;h_t)[h_t], h_t = the datum. All directions have sup norm at most 1, except the last two rows.

6.2 **Results, 801 rays.** Range of ρ_g over all y, both signs, 1e−7 ≤ ε ≤ 1e−10; last number: independent value −t^{−2}dt/dδ from the threshold t of h+δg.

| direction g | pulse | pair | wave |
|---|---|---|---|
| bump at 0.5 | −0.22 to −0.21; −0.213 | −0.11; −0.108 | 0.24 to 0.25; 0.238 |
| bump at 1 | 0.16 to 0.17; 0.169 | 0.51 to 0.53; 0.508 | 0.14 to 0.16; 0.145 |
| bump at 1.5 | 0.28 to 0.32; 0.321 | −0.05 to −0.04; −0.046 | −0.61 to −0.59; −0.610 |
| v e^{−v} | 0.04; 0.042 | 0.05 to 0.06; 0.054 | −0.01 to 0.00; −0.010 |
| cos 4v | 0.29 to 0.35; 0.338 | −0.32 to −0.17; −0.166 | −1.12 to −1.03; −1.120 |
| h′ | −0.17 to −0.07; −0.167 | −0.14 to −0.10; −0.138 | −0.17 to −0.08; −0.167 |
| v h′ (dilation) | 0.00 to 0.19; 0.001 | 0.00 to 0.12; 0.001 | 0.00 to 0.17; 0.001 |

- **The ratio is bounded for all y and ε**, while ∂K_c[h] grows to 4e9. For each direction whose limit is not close to 0, it has one sign. For y → V it tends to the derivative of the threshold. So near these data the order holds along every direction that is not tangent to the threshold.
- The largest ratio is 0.63 (pulse), 0.53 (pair), and 1.46 (wave), all at ε = 0.1 or in the limit. So C is of order one for these directions.
- 1601 rays, pulse, ε = 1e−1, 1e−4, 1e−7, and 1e−10: all ranges agree with 801 rays to 0.03. Two more directions: a bump of width 0.05 at V−0.1 gives abs(ρ) ≤ 0.02, and cos 20v gives abs(ρ) ≤ 0.10.
- κ/(2(e^{K_c}−1)) ≥ 2.0 in all runs (κ = ∂K_c[h]; (E_c) needs ≥ 1).
- *Limits.* Few directions. (D) asks for all g. Only thresholds of solution 1. Data with rough or very oscillating g near V were not tested. Not certified.

## 7. Literature

- Six web searches in this session: three on prevalence or Gaussian measures and naked singularities (one of them aimed at GitHub and Zenodo), one on random data and scaling, and two on Haar null and Gaussian null sets. No statement of Theorems A to C was found. Our notes PRIOR_WORK*.md and LIT.md contain no such statement. This is not a complete search. I claim no novelty.
- Nearest: Christodoulou 1999 (positive codimension, rough perturbations); Li–Liu, arXiv:1710.02422; Li, arXiv:2508.07655; Cicortas, arXiv:2605.19143 (2+1 dimensions) [all through our notes].
- Proposition 2 uses a known type of construction (sets that contain a translate of every compact set, Solecki). I did not find the version with lines through 0. It can be known.
- The survey arXiv:1606.06607 was opened only for definitions.

## 8. Summary

| data space | measure or notion | result for 𝓔 | conditions |
|---|---|---|---|
| C^{j,β}, j+β < e | shy | yes (WCC.md Theorem 3) | none beyond the cone type |
| C^n, every n ≥ 1 | γ_n, any strength, any shift in H^{n+1} | null (Theorem A) | (X), (E_c) |
| C^∞, analytic, Gevrey | any law, almost every strength | null (Theorem B) | (X), (E_c) |
| C^n, n ≥ 1, and C^∞ | shy; every full-support Gaussian measure | yes (Theorem C) | (X), (D′); types (i), (ii) |
| C^n, C^∞ | shy | OPEN | with (X), (E_c) only |
| naked data without the types 3.2 | any | OPEN | 4.5 |

## 9. Open items

- 9.1 (E_c) for all C^n data. It is the main hypothesis.
- 9.2 (D) near a naked datum with limit solution 1. This is a linear statement on one hyperbolic background. It is more accessible than (E_c) in general. (D′) alone, with (X), gives Theorem C.
- 9.3 (D) near solutions 2 and 3: test the fastest mode in the direction h.
- 9.4 Is a dilation-invariant local set that is null on amplitude lines always shy?
- 9.5 Certified non-monotone blueshift for solution 1 (SHARP2.md 13.4).
- 9.6 Every smooth naked singular point is of type (i), (ii), or (iii): OPEN, no approach known.

## 10. What to check first

- 10.1 Theorem A, Step 4 (equivalence of the laws of Z(λ·) and λ^pZ), and Lemma 2 (c). The whole theorem is these two facts and Lemma 1.
- 10.2 Lemma 1 (i) with SHARP2.md Theorem 1. All results inherit its correctness.
- 10.3 Theorem C, Step 1, Case 2.
- 10.4 Proposition 1 (ii), the absorption step. I rely on the text of LIMITS.md 3.4.
- 10.5 *Not checked by me:* the two cited preprints on extension; the entropy theorem of NOLIMIT.md (used only for type (iii)); Borel measurability for type (iii) in detail.

## 11. Plain meaning

If one takes any smooth starting wave and adds a random smooth wave, the chance to hit one of the known kinds of naked singularity is exactly zero, provided that two properties hold which are supported by theory preprints and computer tests but not fully proved here. Randomness outside the collapsing core cannot give this result for smooth waves, so the argument uses randomness in the whole wave, and unknown kinds of naked singularity are still not excluded.

## 12. Files (`smoothnoise/`)

domin.py (Section 6; run after `. ./env.sh` with `$PY domin.py LINE RAYS`; it uses the existing environment of `pairing/`), domin_*.json, and domin_*.log. No new .venv was created.
The 1601-ray run was stopped after all derivative rows, before the threshold check. So it has a log and no json file.

# Singular points without a known limit (2026-12-30)

> **Lean note (2026-12-30, LEAN_COUNTABLE.md).** The covering core of Theorem 2 (dimension ≤ h, or h/β for amplitudes) is proved in Lean (lean/Countable/Dimension.lean, no sorry) with two inputs as hypotheses (entropy ≤ h gives few classes; late translates lie near Ω) and one ADDED hypothesis in part (i): K_c ≥ 0 (Step 4 uses the ordering only where K_c ≥ 0). Not formalized: entropy and compactness steps, the countable union, Corollary 4.5, sharpness of h < β.

> **Note (2026-12-30, NODUST.md, unrefereed).** NODUST.md claims that no null dust (ingoing or outgoing) appears in any rescaled limit on or inside the past cone of a first singular point, with strong L² convergence in every window and no blueshift hypothesis. If it stands: in Theorem 2′ the words "possibly with null dust" can be deleted.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, smooth data, amplitude lines s·h. One author, no second reader. Scripts and logs: `nolimit/`.
Labels: PROVED (all steps here, from the listed inputs), CITED (statement read here or in a project note, proof not checked), CONDITIONAL, FORMAL, NUMERICAL, OPEN.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **The case is not closed.** It is reduced to three properties of one scalar function, the central blueshift K_c near the singular ray (6.2). | – |
| 1.2 | "Order plus the gap in (E) makes every amplitude just above a naked one trapped" does **not** follow. The first singular ray moves inward before the marginal sphere appears. The abstract example SHARP.md 3.6 has all the properties used and has only naked amplitudes. | PROVED (Section 2) |
| 1.3 | **Entropy theorem.** No limit solution is assumed. If the limit histories of K_c are never monotone and have topological entropy h, the naked amplitudes of this kind have dimension at most h/β. β is the growth rate of K_c. For h < β they have measure zero. | PROVED UNDER (X), (E_c), (B) (Theorem 2) |
| 1.4 | So connecting orbits and cycles between echoing solutions give dimension zero. Only **recurrent** histories must be classified. The conditions (R2), "finitely many", and "isolated" of LIMITS.md 6.5 are not needed. | PROVED UNDER the same (4.5) |
| 1.5 | The condition h < β is sharp for the list (X), (E_c), (B), non-monotone: an explicit example with h = β = 1 has an interval of naked amplitudes. | PROVED for the abstract example (4.6) |
| 1.6 | Hypothesis **(H2) of LIMITS.md always holds**, with a universal constant: 1−μ ≥ g_* on and inside the past cone of every first singular point. | PROVED (3.1). The statement is Proposition 3.3 of arXiv:2612.33501. It was in our notes, but LIMITS.md did not use it |
| 1.7 | **New outflow law:** on every ingoing ray before the singular point, the mass that leaves while r falls by the fraction δ is at most (2 + log 1/δ)δr. | PROVED (3.2) |
| 1.8 | **Compactness without assumptions:** rescaled interiors of every first singular point converge along a subsequence. The limit is an eternal solution of Einstein–scalar field, possibly with two streams of null dust. For a strong point it is not flat. | PROVED (3.4); input: the 1991 criterion |
| 1.9 | For almost every naked amplitude, λ = ∂_vr ≥ c(V−y) on the **whole** late outgoing cones, also outside the past cone. | PROVED UNDER (X), (E) at all labels (2.5) |
| 1.10 | λ → 0 along the past cone of every first singular point of smooth data. A naked point with λ bounded below there does not exist. | follows from CITED 2612.33501 (Section 5) |
| 1.11 | Tests on five singular amplitudes, among them both amplitudes of a two-pulse line: a trapped sphere is found at every resolved amplitude above. It appears long before the estimate (E) forces it. | NUMERICAL (Section 7) |

1.12 **Plain meaning.** One does not need to know which pattern a singularity repeats. It is enough that the central blueshift goes up and down forever and that its history is not too random. "Too random" has an exact limit: the entropy per scale must reach the growth rate of the blueshift. What remains is the opposite case, a blueshift that rises steadily and slowly.

## 2. Line 1: order and gap without a limit

2.1 **Notation and inputs** (SHARP2.md 2). λ(y,v;s) = ∂_vr = e^{−K} on the outgoing cone y at the ray v ≥ y. K_c(y;s) = K(y,y;s). v_*(s) = first singular ray. N = amplitudes with no trapped or marginal sphere on cones y < v_*(s), v_*(s) < R (last ray). It is closed. s_y = inf{s > s₀ : v_*(s) ≤ y}.
- (X): if sup_{y<V}K_c(y;s) < ∞ for V = v_*(s), the solution extends. This needs only the triangle statement, arXiv:2610.20469.
- (E_c): (1−e^{−K_c(y;s)})/s² is nondecreasing while v_*(s) > y. (E): the same at all labels (y,v), as long as λ > 0; after λ = 0 no positive value returns.

2.2 **Exact algebra [PROVED].** Let q = (s₂/s₁)², u = e^K − 1. (E) integrated is W₂ ≥ qW₁ with W = 1−e^{−K} = u/(1+u). So
 (2.1) u₂ ≥ qu₁/(1−(q−1)u₁) as long as (q−1)u₁ < 1.
The formula e^{K₂}−1 ≥ q(e^{K₁}−1) is correct but weaker. For (q−1)u₁ ≥ 1 no regular value of K₂ exists at this label.

2.3 **What (2.1) means at a label [PROVED UNDER (E)].** Let s₁ be in N, V = v_*(s₁), and s₂ > s₁. Let (y,v) be a label with e^{K(y,v;s₁)} ≥ q/(q−1). Then either
- (i) v_*(s₂) > y. The cone y is regular at s₂ up to its center, λ(y,v;s₂) ≤ 0, and s₂ is trapped (a sphere just after a marginal one is trapped, since ∂_u(r∂_vr) < 0). Or
- (ii) v_*(s₂) ≤ y. The cone y does not exist at s₂. The first singular ray moved past it. Nothing follows.

 If v = y, only (ii) is possible, because λ > 0 at a regular center. **So K_c = ∞ at V, and λ → 0 on the singular ray, only move v_*. They give no trapped sphere.**

2.4 **The candidates of the task.**

| candidate | verdict |
|---|---|
| (a) K → ∞ at a naked point | True for sup K_c by (X). True on the past cone by 2612.33501 (Section 5) |
| (b) v_* strictly decreasing | True under (X), (E_c) (SHARP2.md Lemma 1, REVIEW_FOUR.md 7.2) |
| (c) "λ(s₂) vanishes earlier, so s₂ is trapped" | **Not a consequence.** The loss is alternative (ii) |

- *Counterexample to (c) as a deduction [PROVED].* λ = 1 − s²y³/V′ on y ≤ V′, y < 1/s (SHARP.md 3.6). It has (X), (E), concavity, λ(y,V) → 0 on the singular ray, and v_* = 1/s. It is polynomial in s. Every s ≥ 1/R is naked. It is not a solution of the field equations. So a proof must use one more property of the equations.
- *What is needed exactly.* Put Y(ε) = the first cone on which min_vλ(y,v;s₀) ≤ 1−(1+ε)^{−2}. Then s₀(1+ε) is trapped by (E) if v_*(s₀(1+ε)) > Y(ε). At the known threshold V−v_* ~ ε^{0.23} and V−Y ~ ε^{1.59}. So the condition fails by a large power there, although trapped spheres form (Section 7).
- *A consistency remark.* In ordinary collapse of an open set of amplitudes, K_c = ½log 1/(V−y) + O(1), and λ → 0 on the singular ray too. So no statement that uses only the interior and only monotone growth can separate naked data from black holes.

2.5 **Theorem 1 [PROVED UNDER (X), (E)].** For almost every s₀ in N there are c > 0 and y₀ < V = v_*(s₀) with
 (2.2) λ(y,v;s₀) ≥ c(V−y) for y₀ < y < V and **all** v in [y,R].
*Proof.* v_* is monotone, so for almost every s₀ it has a finite derivative. Almost every s₀ in N is a density point. Take both. There is D with V−v_*(s) ≤ D(s−s₀) for s slightly above s₀, so s_y−s₀ ≥ (V−y)/D for y near V. By density there is s in N with (V−y)/(2D) < s−s₀ < (V−y)/D for y near V. Then s < s_y, so v_*(s) > y. Since s is in N, λ(y,v;s) > 0 for all v. So λ(y,v;·) > 0 on [s₀,s], and (E) gives
 1 > 1−λ(y,v;s) ≥ (s/s₀)²(1−λ(y,v;s₀)).
So λ(y,v;s₀) ≥ 1−(s₀/s)² ≥ c(V−y). ∎
- With v = y only (X), (E_c) are used: K_c(y;s₀) ≤ log 1/(V−y) + C for almost every s₀ with v_*(s₀) < ∞. Nakedness is not used here. (Repeat the proof with any s < s_y.)
- With v up to V: r_C(y) = ∫_y^Vλdv ≥ c(V−y)². So V−y ≤ Ce^{−t/2}.
- This extends SHARP.md Theorem 1 from the singular ray to whole cones.

## 3. Line 3: compactness

3.1 **Proposition 1 [PROVED; statement CITED from arXiv:2612.33501, Proposition 3.3].** There is a universal g_* > 0 with 1−μ ≥ g_* at every sphere with v ≤ V that is in the past of a first singular point O = (V,V), if no sphere with v < V is trapped or marginal. By LIMITS.md 2.4 the last condition always holds. (Points on v = V follow by continuity.)

*Notation.* ν = −∂_ur > 0, E = ν/(1−μ), P = −∂_um = (1−μ)ζ²ν/2, y = 1−μ (in this proof only). The equations give
 (3.1) ∂_vlog E = θ²λ/r, ∂_v(rν) = λE, ∂_v(r∂_uφ) = ν∂_vφ, P = (r∂_uφ)²/(2E),
 (3.2) ∂_uy = 2P/r − (1−y)ν/r.
*Proof.* Let R = r(u₀,v₂), δ = 1/8, and let v₁ < v₂ be the ray with r(u₀,v₁) = (1−δ)R. Index i means "on the ray v_i".
- *Step 1.* ν increases in v (∂_vlog ν = (μ/(1−μ))λ/r ≥ 0). So r₂−r₁ decreases in u, and r₂−r₁ ≤ δR. Let u₁ be the time with r₂(u₁) = (1−δ/2)R. On [u₀,u₁]: r₁ ≤ (1−δ)R, so r₂−r₁ ≥ δR/2. Also r₁ ≥ (1−3δ/2)R. So the ray v₁ has not reached the center.
- *Step 2.* r₂ν₂ ≥ ∫_{v₁}^{v₂}λE dv ≥ E₁δR/2, because E increases in v. So E₁ ≤ 2ν₂/δ, and E₁/E₂ ≤ 2y₂/δ.
- *Step 3.* By (3.1), (r∂_uφ)₂ = (r∂_uφ)₁ + ∫ν∂_vφ dv. Cauchy–Schwarz with ν∂_vφ = νθλ/r:
 (∫νθλ/r dv)² ≤ ∫Eθ²(λ/r)dv · ∫(ν²/E)(λ/r)dv ≤ E₂·ν₂·Λ, Λ = log(r₂/r₁).
 (The first factor is E₂−E₁. In the second, ν²/E = ν(1−μ) ≤ ν₂.) So
 (3.3) P₂ ≤ 2P₁E₁/E₂ + ν₂Λ.
- *Step 4.* Λ ≤ δ/(1−3δ/2) < 0.16. With Step 2, ∂_uy₂ ≤ Ay₂ − (1−2Λ)ν₂/r₂ ≤ Ay₂ − ν₂/(2r₂), where A = 8P₁/(δr₂) + ν₂/r₂.
- *Step 5.* ∫_{u₀}^{u₁}P₁du ≤ m₁(u₀) ≤ R/2. So ∫A ≤ 4/(δ(1−δ/2)) + log(1/(1−δ/2)) =: A₀ < 35. Since y₂(u₁) ≥ 0, y₂(u₀) ≥ ½e^{−A₀}log(1/(1−δ/2)) =: g_*. ∎
- The constant is very small. On threshold runs the smallest value found is 0.467 (Section 7).

3.2 **Proposition 2: outflow law [PROVED].** Let v ≤ V, 0 < δ ≤ 1/2, u₀ < u₁, R = r(u₀,v), r(u₁,v) = (1−δ)R. Then
 (3.4) m(u₀,v) − m(u₁,v) ≤ δR(2 + log(1/δ)).
*Proof.* Take v₂ = v, and let v₁ be the ray with r(u₀,v₁) = 2δR (for δ = 1/2 take the limit δ ↑ 1/2). Since ν₁ ≤ ν₂, r₁ ≥ 2δR − δR = δR on [u₀,u₁]. So Λ ≤ log(1/δ). Use (3.3) with E₁ ≤ E₂. ∫2P₁du ≤ 2m₁(u₀) ≤ r₁(u₀) = 2δR, and ∫ν₂Λdu ≤ δR log(1/δ). ∎
- By (3.1), ζ²ν = 2P/(1−μ). So with 3.1, on any ray v ≤ V and any interval of length ℓ ≤ ½ in log r: ∫ζ²(ν/r)du ≤ Cℓ log(1/ℓ), C universal.
- So the outgoing flux obeys the same law that the 1991 criterion gives for the ingoing flux. No criterion is used for (3.4).

3.3 **Universal bounds [PROVED; input: criterion of 1991, LIMITS.md 2.2].** For every first singular point, at all spheres with v ≤ V, with universal C:
- a = μ/(1−μ) ≤ A_* = 1/g_* − 1;
- ∫_Iθ²dσ ≤ Cℓ log(1/ℓ) on each interval I of length ℓ ≤ c₀ in log r on an outgoing cone. (LIMITS.md Lemma 1 (ii), whose proof now works on the whole cone, since 1−μ ≥ g_*.)
- the same for ζ on ingoing rays (3.2);
- abs(φ−φ′) ≤ Cℓ(log 1/ℓ)^{1/2} for two spheres at distance ℓ in log r on one cone or on one ray (Cauchy–Schwarz);
- a has the modulus of continuity Cℓ log(1/ℓ) in both directions.

3.4 **Theorem 2′: compactness [PROVED; same input].** Let t_n → ∞. Rescale the interior at time t_n to r_C = 1, and subtract φ_C(t_n) from φ. A subsequence converges, locally uniformly on {t in ℝ, σ in (−∞,0]}, in (φ, a, log ν, log λ). Here λ is normalized by ∂_vr = r on the cone t = 0, for the rays that cross it; for other rays use another cone. The limit satisfies in the sense of distributions
 (3.5) r_uv = −aλν/r, (rφ)_uv = φr_uv,
 (3.6) ∂_vm = ½(1−μ)λ^{−1}[(rφ_v)² + F(v)], −∂_um = ½(1−μ)ν^{−1}[(rφ_u)² + G(u)], F, G ≥ 0.
 So it is an eternal solution of Einstein–scalar field with null dust. If μ does not tend to 0 on the past cone, the sequence can be chosen such that a_C(0) > 0 in the limit.
*Proof.*
- *Convergence.* The rays satisfy σ′ = 1−W, W = exp∫_σ^0(1−a) (LIMITS.md (2.2)). a is bounded, so W and its inverse are bounded for σ ≥ −L. log ν = log ν_C − ∫_σ^0a dσ′ and D log λ = −aW. By 3.3, φ, a, log ν, log λ are bounded and equicontinuous on compact sets. Arzelà–Ascoli and a diagonal sequence give the limit.
- *(3.5).* Its right sides are products of uniformly convergent functions, and r converges uniformly.
- *(3.6).* By 3.3, rφ_v and rφ_u are bounded in L² along v and u, and they converge weakly. Let F be the weak limit of (rφ_v)² minus the square of the limit. F ≥ 0. By the wave equation (rφ_v)_u = −λφ_u, so
  ∂_u[(rφ_v)²] = −2rλφ_uφ_v, and φ_uφ_v = ½(φ²)_uv − φφ_uv.
 φ_uv = −(r_uφ_v+r_vφ_u)/r converges weakly in L², and φ converges uniformly. So φ_uφ_v converges to its value for the limit. The limit satisfies the same identity, since its rφ_v is in H¹ in u with values in L²_v. So ∂_uF = 0. In the same way ∂_vG = 0. The mass equations 2m_v = (1−μ)(rφ_v)²/λ and its counterpart pass to the limit.
- *Not flat.* Choose t_n with a_C(t_n) ≥ ε. ∎
- *Center.* The convergence is on r > 0. Mass and variation can still concentrate at r = 0 (LIMITS.md 6.1.3 (a)). By 3.3, no mass concentrates on a sphere r > 0.
- *Dust.* F is constant on rays. If a limit ray enters, backward in time, the collar in which LIMITS.md Theorem 1 gives smooth convergence, then F = 0 on it. So dust is possible only where (H3) fails, or on rays that stay for an unbounded time at a fixed ratio r/r_C. Fine oscillation of the field is the only loss of compactness at r > 0.

3.5 **Consequences for LIMITS.md.**
- (H2) is no longer a hypothesis in Theorems 1, 2, 5, 6 and in 6.1.4. The row "(H2) fails" is empty.
- (H3) remains. One part is always true:
 **Proposition 3 [PROVED].** liminf_{t→∞}γ(t)/t ≤ 1, where γ = ∫a_C.
 *Proof.* Suppose γ ≥ (1+2ε)t for large t. By LIMITS.md Lemma 1 (iii), a ray near C satisfies d log abs(σ)/dt = 1−a_C+e, abs(e) ≤ ε while abs(σ) ≤ d. So log abs(σ(t)) ≤ log abs(σ(T)) + C_T − ε(t−T). If abs(σ(T)) is small, the ray stays in abs(σ) < d for all t. But each ray v < V reaches the center at a finite time. ∎
- *Bounded variation.* sup TV < ∞ is not proved by 3.3. The bounds 3.3 control θ in L² with a modulus, not ∂_σθ. The first missing estimate is a bound of ∂_σθ away from the collar, and at the center. OPEN.

3.6 **What Section 4 needs from the limit.** Not convergence of the solution, but only compactness of the history of K_c, assumption (B) below. I did not derive (B) from 3.3. OPEN.

## 4. Line 4: recurrent and non-recurrent histories, with no classification

4.1 **Histories.** For s with V = v_*(s) ≤ R put g_s(ℓ) = K_c(V−e^{−ℓ};s), ℓ large.
- **(B)** limsup_{y→V}(V−y)abs(∂_yK_c(y;s)) < ∞. So g_s is Lipschitz for large ℓ.
- *Limit histories* ω(s): all locally uniform limits of G_n(x) = g_s(ℓ_n+x) − g_s(ℓ_n), ℓ_n → ∞, x in ℝ. ω(s) is compact and invariant under the flow (S_rG)(x) = G(x+r) − G(r).
- A self-similar limit gives G(x) = βx. An echoing limit gives βx + periodic. "Non-monotone" means: not nondecreasing in x.
- h_top = topological entropy of the flow, per unit of ℓ. If β is the growth rate of K_c in ℓ, then for bounded comparison of labels β = ⟨a⟩/(1−⟨a⟩). So h_top < β means: entropy per unit of −log r_C below the mean of a.

4.2 **Theorem 2 [PROVED UNDER (X), (E_c)].** Let Ω be a compact invariant set of Lipschitz histories, without nondecreasing elements, with topological entropy h. Let 𝓔 be a bounded set of amplitudes away from 0 with v_* ≤ R, (B), and ω(s) ⊂ Ω for each s in 𝓔. Then:
- (i) v_*(𝓔) has Hausdorff dimension at most h;
- (ii) if also liminf K_c(y;s)/log(1/(V−y)) ≥ β > 0 for s in 𝓔, then 𝓔 has Hausdorff dimension at most h/β. In particular 𝓔 has measure zero if h < β.

 Nakedness, compactness of the solution, and a limit solution are not assumed.

4.3 *Proof.*
- **Step 1: uniform decrease.** *Claim.* There are Q, c > 0 and a neighborhood 𝒪 of Ω (locally uniform topology) such that for G in 𝒪 there is η in [1+1/Q, Q] with
 (4.1) k(η−1) ≤ k(η) − 4c, k(η) := G(−log η).
 If not, compactness gives G in Ω with k(η−1) ≥ k(η) for all η > 1. Put k_j(x) = k(jx) − k(j). This is a history in Ω (shift by −log j). For i < jx: k_j(x−i/j) ≥ k_j(x). Take a limit k_∞ in Ω and i/j → x−x′, 0 < x′ < x. So k_∞(x′) ≥ k_∞(x). So k_∞ belongs to a nondecreasing history in Ω. Contradiction.
- **Step 2: decomposition.** Fix κ > 0 and a small ε′. By the definition of entropy there is an integer p such that Ω is covered by at most e^{p(h+κ)} open sets, and two histories G, G′ in one of them satisfy abs[(G(x)−G(j)) − (G′(x)−G′(j))] ≤ ε′ for x in [j,j+1], 0 ≤ j < p. The union of these sets contains a neighborhood of Ω. For s in 𝓔 the translates of g_s tend to Ω. So 𝓔 is the union of sets 𝓔_n, on which, for all ℓ ≥ n, the translate is in this neighborhood and in 𝒪, g_s has Lipschitz constant ≤ n, and (for (ii)) g_s(ℓ) ≥ (β−κ)ℓ − n. It is sufficient to treat one 𝓔_n.
- **Step 3: number of histories.** Consider ℓ in [n,n+M]. By Step 2, 𝓔_n is a union of at most Ce^{M(h+κ)} classes with the property: in one class, the increments on each unit block differ by at most ε′.
 *The additive constant.* In a class, D_j = g_s(n+j) − g_{s′}(n+j) changes by at most ε′ per block. Divide the blocks into groups of length b = ⌊c/(4ε′)⌋. At the start of each group record the integer part of g_s/(c/4). In one group D changes by at most c/4. So if two members had equal records at the start of a group, their records at the next start differ by at most 3. So at each group the class splits into at most 7 parts, and at the first group into finitely many parts, because g_s(n) is bounded on 𝓔_n: it is at most K_c on a compact set if 𝓔_n is first cut into countably many parts with g_s(n) ≤ i. In one part, abs(g_s−g_{s′}) ≤ c on [n,n+M], for ε′ ≤ c/4. The number of parts is at most C·7^{M/b}. Choose ε′ so small that 7^{1/b} ≤ e^κ. **So the additive constant costs no entropy.** Total: Ce^{M(h+2κ)} parts.
- **Step 4: separation of labels.** Let s < s′ be in one part, V = v_*(s), V′ = v_*(s′), τ = V−V′ > 0 (SHARP2.md Lemma 1). Suppose Qe^{−(n+M)} ≤ τ ≤ e^{−n}/Q. Apply (4.1) to the translate of g_s at ℓ = log(1/τ). It gives η₀ in [1+1/Q,Q]. With η = τη₀ and y = V−η: V′−y = η−τ > 0. Both ℓ-values −log η and −log(η−τ) are in [n,n+M] (η−τ ≥ τ/Q). By (E_c) K_c(y;s) ≤ K_c(y;s′). But
 K_c(y;s′) = g_{s′}(−log(η−τ)) ≤ g_s(−log(η−τ)) + c ≤ g_s(−log η) − 4c + c < K_c(y;s).
 Contradiction. So the labels of one part lie in at most C_n intervals of length ρ = Qe^{−(n+M)}. So v_*(𝓔_n) is covered by Ce^{M(h+2κ)} intervals of length Ce^{−M}. Its upper box dimension is at most h+2κ.
- **Step 5: amplitudes.** Let s < s′ be in one part with τ ≤ ρ. Take y = V−2ρ < V′. By (E_c), 1 > (s′/s)²(1−e^{−K_c(y;s)}), so
 1−(s/s′)² ≤ e^{−K_c(y;s)} ≤ C(2ρ)^{β−κ}.
 So s′−s ≤ Cρ^{β−κ}. So 𝓔_n is covered by Ce^{M(h+2κ)} intervals of length Ce^{−M(β−κ)}, and its box dimension is at most (h+2κ)/(β−κ).
- **Step 6.** Countable unions keep the bound for Hausdorff dimension. Let κ → 0. ∎

4.4 **Remarks.**
- Step 5 without Step 4 gives: {s : liminf K_c/log(1/(V−y)) ≥ β, (X), (E_c)} has Hausdorff dimension at most 1/β. (Cover the labels by e^M intervals.) So it is null for β > 1. This is a quantitative form of SHARP.md Theorem 1. It needs neither (B) nor non-monotone histories.
- For one echoing family with the same ratio, SHARP2.md Theorem 1 gives "countable". For h = 0 Theorem 2 gives only "dimension zero".
- Compared with LIMITS.md 6.8: the code of the additive constant is not needed, bounded gaps follow from compactness, and the amplitudes are bounded, not only the labels.

4.5 **Corollary: only recurrent histories matter [PROVED UNDER (X), (E_c), (B)].** Let Ω be a compact invariant set of histories. Assume that every recurrent element of Ω is of the form βx + periodic and is non-monotone. Then Ω has no nondecreasing element and h_top(Ω) = 0. So the amplitudes with ω(s) ⊂ Ω and positive growth rate have dimension zero, in particular measure zero.
*Proof.* The set of nondecreasing elements of Ω is closed and invariant. If it is not empty, it contains a minimal set, whose elements are recurrent. This contradicts the assumption. By Poincaré recurrence every ergodic invariant measure on Ω is carried by recurrent elements. These are periodic points of the flow, so the measure is carried by one periodic orbit and has entropy zero. The variational principle gives h_top = 0. ∎
- So single connecting orbits, cycles, and infinite chains between echoing solutions are included. **LIMITS.md (R2) and the finiteness assumption are not needed.** (R1) is needed only for recurrent central histories.
- Quasi-periodic histories (h = 0) are also covered by Theorem 2 if they are non-monotone.

4.6 **Sharpness [PROVED for an abstract function; checked by `example.py`].** Let χ_m be a smooth partition of unity in log₂(1/η), χ_m supported in abs(log₂(1/η)−m) ≤ 1. Put
 (4.2) L(y;V) = η[1 + εΣ_mχ_m(η) sin(2πA2^my)], η = V−y, A a large integer, ε small, εA large.
- ∂_VL at fixed y is 1+O(ε) > ½. L → 0 as y → V. At fixed V the slope of log L in log η has size εA and takes both signs in every block [2^{−m},2^{1−m}]. So the histories of K_c = −log L satisfy (B) and are uniformly non-monotone, with β = 1.
- Let v_*(s) = V(s) be decreasing with s·abs(V′(s)) ≥ 4, and K_c(y;s) = −log L(y;V(s)) for V(s)−y small enough. Then −s∂_se^{−K_c} ≥ 2 ≥ 2(1−e^{−K_c}). So (E_c) holds, and (X) holds. All amplitudes of an interval have such a singular point.
- The phase of block m is A2^mV mod 1. So the histories contain the doubling map: entropy log 2 per factor 2 of η, h = 1 = β.
- So order, gap, compactness, and non-monotone blueshift do not exclude an interval of naked amplitudes. A bound on the entropy, or a property of the field equations, is necessary. The check: ∂_VL in [0.92,1.08], slopes between −7.8 and 9.4, and each of 12 blocks for 2000 values of V contains a slope below −7.8.

4.7 **What an interval of naked amplitudes must look like [PROVED UNDER (X), (E), (B)].** For almost every amplitude s of the interval: λ ≥ c(V−y) on whole cones (2.5), so the growth rate of K_c is at most 1; and no set Ω as in 4.2 with h < β contains ω(s) on a positive measure of amplitudes. So for almost every s, up to such sets, one of these holds: a nondecreasing limit history exists, or the histories have entropy at least β.

## 5. Line 2: does λ tend to zero?

5.1 On the past cone λ = λ(t₀)e^{−γ(t)}, γ = ∫a_C.
5.2 **Christodoulou 1999, read here (Section 2).** Lemma 2: γ bounded implies μ → 0 on the cone. He then *assumes* γ unbounded, with reference to the extension criterion. His exceptional case is θ₀(0) = lim I(t). He proves no converse of Lemma 2.
- *Short proof of a stronger form of Lemma 2.* (log(1+a_C))′ = a_C − ζ_C². If ∫a_C < ∞, then ∫ζ_C² < ∞, since log(1+a) ≥ 0. So log(1+a_C) has a limit, and it is 0. PROVED.
5.3 **Extension with finite γ on the last cone:** arXiv:2612.33501 for absolutely continuous data. Its contrapositive: γ → ∞, so λ → 0 on the past cone of every first singular point. CITED. For smooth data one also needs that the extension is smooth. The combination with 2610.20469 (triangle bound, C¹) should give this; I did not check it. Both abstract pages were opened now; both are version 1 preprints and both mention an independent proof by Cicortas and collaborators.
5.4 So a naked point with λ bounded below on its past cone is excluded by 5.3, and not by LIMITS.md Theorem 6. That theorem concerns small sup abs((1−x)∂_xh). The two notions of "weak" differ.
5.5 *Self-similar and echoing cones:* λ ~ r_C^{⟨a⟩} → 0. PROVED.
5.6 **A gap.** "μ → 0 on the past cone implies regular" is not proved here. Then a_C → 0 is compatible with γ = ∞. By 3.4 all limits at r > 0 are flat, but the field can concentrate at radii much smaller than r_C. ROUTE_TRAP.md 3.4.1 states the equivalence as cited; the 1999 paper as read here does not contain it.
5.7 **The proposal of AUDIT_ASTRA.md 5.4 fails [FORMAL].** It wants D(lim I)(f_n) → 0 for perturbations f_n with f_n(V) = 1 and small critical norm. But θ_C stays bounded and γ → ∞ also at the first singular point of ordinary collapse (K = 1/3). This gives θ₀(0) = lim I on an open set of smooth data. So D(lim I) equals the derivative of θ₀(0) there and contains the evaluation at V. The proposal can work only if it also uses the exterior. (The open set is numerical evidence, ANALYTIC.md 3.5.)

## 6. Line 5: the state of the sharp transition

6.1 **Table.** "Dimension" is Hausdorff dimension on a line. Input 1991 = trapping criterion.

| kind of first singularity | conclusion for naked amplitudes | status |
|---|---|---|
| self-similar limit, rough or smooth | none | PROVED (LIMITS.md 4; input 1991) |
| self-similar along one sequence of scales | none | CONDITIONAL on (H3) only; (H2) removed here |
| rough echoing limit; small weighted derivative | do not occur | PROVED (LIMITS.md; inputs 1991, 1993, (X)) |
| growth rate β > 1 of K_c (⟨a⟩ > 1/2) | measure zero, dimension ≤ 1/β | PROVED UNDER (X), (E_c) |
| echoing limit, non-monotone history | countable | PROVED UNDER (X), (E_c). Non-monotone: NUMERICAL for solutions 1 to 3 |
| connecting orbits, cycles, chains of such echoing solutions | dimension 0 | PROVED UNDER (X), (E_c), (B) (4.5). New |
| non-recurrent or recurrent, non-monotone histories, h < β | dimension ≤ h/β, measure zero | PROVED UNDER (X), (E_c), (B) (Theorem 2). New |
| 1−μ → 0 on the past cone | does not occur | PROVED (3.1) |
| **a nondecreasing limit history, growth rate ≤ 1**, not a self-similar solution | – | **OPEN** |
| **non-monotone, entropy ≥ β** | – | **OPEN** |
| **(B) fails** | – | **OPEN** |
| μ → 0 on the past cone, γ = ∞ | – | OPEN (5.6) |

 The last open row overlaps with the other three. Theorem 2 needs no assumption on μ. The limit statements for mean blueshift near 1, LIMITS.md Theorem 7, stay as they are.

6.2 **Theorem 3: smooth data, precise form [PROVED UNDER (X), (E_c)].** Let h be smooth and not constant. Let N be the naked amplitudes with v_* < R on the line s·h, s > 0. Call s in N *unresolved* if one of these holds: (B) fails at s; ω(s) contains a nondecreasing history; the set ω(s) is not contained in any of countably many given compact invariant sets Ω_j, each without nondecreasing elements and with h_top(Ω_j) < β_j, where β_j is a lower bound of the growth rate for the amplitudes assigned to Ω_j. Then:
- (i) N minus the unresolved set has Lebesgue measure zero.
- (ii) If the unresolved set has measure zero, N is closed and of measure zero, so nowhere dense in the line. If s₀ is in N, the amplitudes s > s₀ outside a closed set of measure zero, and outside the end-point effect v_*(s) = R, have a trapped sphere before the first singular point.
- (iii) If this holds on every line through 0, N has empty interior and is nowhere dense in the space of smooth data. For s·h with s random with a density, the probability of a naked point is zero.
- (iv) Almost every unresolved amplitude has growth rate of K_c at most 1. A self-similar solution as limit in the sense of LIMITS.md (4.1) does not occur among naked amplitudes.
*Proof.* (i) Theorem 2 for each j. (ii) N is closed. For s > s₀, s does not disperse (Lemma 1). There is at most one s with v_*(s) = R, by strict monotonicity. (iii) An open set of naked data contains an interval of a line; Fubini. (iv) 2.5 and LIMITS.md Theorem 4. ∎
- "All amplitudes just above are trapped" is **not** proved in any new case. It needs isolation from above, for example P(y) > 1 (ANALYTIC.md 7.2).

6.3 **Assumptions, one by one.**

| input | where used |
|---|---|
| (X) in the triangle form, arXiv:2610.20469 (C¹ data, bound on the triangle) | Lemma 1, Theorems 1 to 3 |
| last-cone form, arXiv:2612.33501 (absolutely continuous data) | only Section 5. Its Proposition 3.3 is proved again in 3.1 |
| (E) at arrival, (E_c) | Theorems 2 and 3 |
| (E) at interior labels | only 2.3 and Theorem 1 for v > y |
| Christodoulou 1991 (trapping criterion, as quoted in 1999) | 3.3, 3.4, and LIMITS.md. Not used in Theorem 2 |
| Christodoulou 1993 (small variation) | LIMITS.md Theorem 6 only |
| trapped sphere ⇒ complete null infinity (Christodoulou; Dafermos, gr-qc/0403032) | the last step to censorship, for asymptotically flat data. Not used in the theorems. UNVERIFIED here |

6.4 **Exact missing statements, in order of value.**
- 6.4.1 *(M)* If a limit history of a naked point is nondecreasing, then it comes from a self-similar solution (then LIMITS.md applies) or the exterior of the limit has a trapped sphere. By 4.5 it is sufficient to prove it for recurrent histories.
- 6.4.2 *(B)* (V−y)∂_yK_c is bounded near a first singular point.
- 6.4.3 h_top < β for the limit histories of smooth data. By the variational principle: every ergodic measure on limit histories has entropy below the growth rate.
- 6.4.4 (E_c) itself.
- Either 6.4.1 to 6.4.3 together, or the race estimate limsup P > 1 for almost all naked s₀ (SHARP2.md Theorem 5), closes the measure-zero statement.

## 7. Numerical tests (reference code `refcode/ref.py`, 801 and 1601 rays, clustered at V)

7.1 **Setting.** `above.py`, `shell.py`. s₀ = threshold, ε = s/s₀−1 from 1e−2 to 1e−9. A verdict "trapped" needs outgoing expansion and 1−2m/r below −0.02 at least 12 cells from the center, with constraint error below 0.01.

| line | s₀ | V | ε for which a trapped sphere is found | V−y at the trapped cone, ε = 1e−3, 1e−6, 1e−9 |
|---|---|---|---|---|
| one pulse | 1.128446 | 3.071 | all | 1.145, 0.313, 0.063 |
| pair | 1.200941 | 4.21 | all | 1.455, 0.429, 0.084 |
| two opposite | 1.082093 | 3.16 | all | 0.792, 0.230, 0.044 |
| two pulses, shell, R = 9 | 0.886507 | 7.03 | all | 1.315, 0.370, 0.072 |
| two pulses, inner core | 1.000000 | 2.604 | all | 1.006, 0.273, 0.056 |

- Values are at 1601 rays. At 801 rays the class is the same. The grid positions differ by up to 0.03.
- *Comparison with (E) alone.* At ε = 1e−2, (E) forces a trapped sphere only for V−y ≤ 0.19 to 0.35. The last cone with a regular center has V−y between 0.81 and 1.47 there. So alternative (ii) of 2.3 always comes first. For ε ≤ 1e−4 the cone Y(ε) is below the resolution. This is the numerical form of 1.2: trapped spheres do form, but not because of (E).
- The first trapped ray has (v−V)/(V−y) between −0.64 and 0.34 in all runs.

7.2 **Other quantities at s₀(1−1e−13).** Smallest 1−μ for v ≤ V: 0.467 on all threshold lines. Largest quotient (m loss)/(δ(2+log 1/δ)r): 0.10 to 0.12. (3.4) holds with a wide margin. S = (V−y)∂_yK_c, for V−y between 0.003V and 0.5V: between −0.95 and 6.2. So (B) and non-monotone histories hold on these lines, over about three half periods.

7.3 **An end-point effect in earlier files.** On the domain [0,6.5] of ANALYTIC.md 7.1, the shell amplitude s_R has its first singular ray at the last ray (V = 6.4998 here, K_c ~ ½log). This is ordinary collapse, cut at the end of the data. On [0,9] and [0,12] the shell has a threshold point at V ≈ 7.02, with s₀ = 0.88651. So a line with two threshold amplitudes exists, but the shell must be tested with R ≥ 9.

7.4 The tests are not certified. They use threshold solutions of one type, so they do not test 6.4.1 or 6.4.3.

## 8. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 2 survives a second reader (possibly with small repairs) | 87 % |
| Propositions 1, 2 / Theorem 2′ survive | 93 % / 85 % |
| (B) true for smooth data / proved in one to two years | 75 % / 8 % |
| 6.4.1 true / proved | 60 % / 3 % |
| h_top < β true / proved | 85 % / 2 % |
| (E_c) true / proved | 88 % / 12 % (unchanged) |
| "N null on every line" for smooth data, from this route | 1 % |
| Weak censorship for smooth data in this model from this route | below 2 %, unchanged |

8.1 The reduction is real, but it does not change the final probability much. The case that remains, steady slow growth, is the case in which a naked singularity could be stable. In the abstract examples it is not excluded, and for a fluid it is the expected behavior (PROPERTIES.md).

## 9. Not checked

- 9.1 No second reader. Read first: 4.3 Steps 1 and 3, 3.4 (the products), 3.2.
- 9.2 The variational principle, Poincaré recurrence, Arzelà–Ascoli, and the density theorem are standard [memory]. The idea of 4.3 Step 3 is that of Bowen's theorem on isometric extensions [memory].
- 9.3 The relation β = ⟨a⟩/(1−⟨a⟩) in 4.1 is for self-similar and echoing cones. In general it needs a comparison of K_c with K on the past cone. Theorem 2 uses only β.
- 9.4 A regular center of the limit in 3.4 is not claimed. The limit was not compared with known theorems on high-frequency limits (Burnett; [arXiv:1907.10743](https://arxiv.org/abs/1907.10743), title seen only). One search found no statement like 3.4. No novelty is claimed.
- 9.5 Li–Liu, Li, An–Chen–He, and Christodoulou 1991, 1993 were used through project notes and abstracts: UNVERIFIED for their proofs. Opened now: the abstract pages of [2610.20469](https://arxiv.org/abs/2610.20469) and [2612.33501](https://arxiv.org/abs/2612.33501), and the local copy of the 1999 paper, Sections 1 and 2.

## 10. Files (`nolimit/`, about 1 MB; run inside after `. ./env.sh` with `$PY`)

above.py, shell.py and logs (Section 7), example.py and log (4.6). shell.py is above.py with other lines.

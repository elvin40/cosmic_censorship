# Blind derivation: continuous past extensions of flat FLRW with a(t) = t^p, 0 < p < 1, and the volume criterion

Parts 1 and 2 were written on 2026-12-31 before the files SCC_CASES.md, REVIEW_SCC_CASES.md, KASNER_SCC.md, REVIEW_KASNER_SCC.md, STRONG_REDUCTION.md, REVIEW_STRONG.md were opened. The task text itself disclosed that the project's tool is a volume criterion and that a referee drew an FLRW consequence; nothing else of the project's proof was known. The literature of Part 1 (in particular the volume-distance ratio of Le and Section 5 of arXiv:2609.11979) was read before Part 2 was written down; the main steps of Part 2 (rescaling by the homothety, removal of the boost, limit isometry) do not occur in the papers read.

**Link to strong cosmic censorship.** Strong censorship asserts inextendibility of maximal developments in a stated regularity class; the weakest class in common use is that of continuous metrics. Flat FLRW with 0 < p < 1 is the isotropic model of a big bang with particle horizons.

Notation: n = spatial dimension; m_0 = Minkowski metric -dT² + |dX|²; κ_n = 2^{-n} ω_n/(n+1) = volume of the Minkowski diamond of unit height (ω_n = volume of the unit ball of R^n).

---

## Part 1. Literature

Channels: arXiv listing queries and full texts, web search (four queries), Zenodo (two queries), OpenAlex, GitHub. Quotations below are from the arXiv PDFs, read on 2026-12-31, unless marked otherwise.

### 1.1 Extendible cases
- n = 1: every FLRW spacetime is past C⁰-extendible. Sbierski, arXiv:2312.07443v2, Section 1.2: "in dimension d = 1 all FLRW spacetimes are past C⁰-extendible, which also shows that the assumption d ≥ 2 is crucial in our main theorems." (Observed first in Galloway–Ling, arXiv:1610.03008, Section 3.2.)
- K = -1, Milne-like: Galloway–Ling, arXiv:1610.03008, Theorem 3.4: "Let (M, g) be any Milne-like spacetime. Then (M, g) is C⁰-extendible." These have a(t) ~ t and no particle horizon.
- K = 0, big bang at t = -∞ with a(t)∫_t^1 ds/a → c ∈ (0,∞), for example a = e^t: extendible (Ling, arXiv:2404.08257v2, Remark (5)).

### 1.2 Inextendible cases, no particle horizon
- K = +1, d ≥ 2: "Each such spacetime (M, g) is past C⁰-inextendible" (arXiv:2312.07443v2, Theorem 1.5). K = -1 under a(t) exp(∫_t^1 ds/a) → ∞ (Theorem 1.6).
- K = 0, t ∈ R, a → 0 and a(t)∫_t^1 ds/a → ∞ as t → -∞ (Ling, arXiv:2404.08257v2, Theorem 1.1).

### 1.3 Particle horizons (this includes a = t^p, 0 < p < 1)
- C^{0,1}_loc: Sbierski, arXiv:2007.12049, Theorem 3.7, as quoted in arXiv:2409.13799, Theorem 9: "Let (M, g) be a (d + 1)-dimensional FLRW spacetime (d ≥ 1) with particle horizon. Then (M, g) is past C^{0,1}_loc-inextendible."
- C⁰ with symmetry of the extension: Galloway–Ling Corollary 4.2; Graf–van den Beld-Serrano, arXiv:2409.13799, Theorem 14 (strongly spherically symmetric, respectively a subclass of axisymmetric extensions).
- Statement of openness: arXiv:2409.13799v1 (2024), Introduction: "that works for flat FLRW spacetimes with a Big Bang at finite time and particle horizon the question of C⁰-(in-)extendibility is still very open"; Section 2.2: "there unfortunately does at this point not exist a general C⁰-inextendibility result ('general' in the sense of only imposing conditions on the scale factor) for flat FLRW spacetimes."
- Le, arXiv:2507.23097v4 and arXiv:2508.03263v3 (28 Jun 2026): the ratio (volume of a diamond)/(distance of its vertices)^{n+1} (VDR). arXiv:2508.03263v3, Theorem 1.10: "For the spatially flat FLRW spacetime ... with scale factor a(t) = t^α, α ∈ (0, 1), there exists at least one nonzero critical exponent. Moreover, every nonzero critical exponent lies in (1 - log 2, 1). The spacetime admits no local C^{0,1} strongly-causal extension at any past timelike boundary point if α is not a critical exponent." For 0 < α < 1 Le has no C⁰ statement. His C⁰ criterion (Theorem 1.6 there) assumes in addition that the extension is strongly causal and "locally null-non-accumulating".
- Gunara, arXiv:2609.11979v2 (28 Dec 2026), Proposition 5.1 and Corollary 5.6: n = 3, η^{2q}b(η,x)(-dη² + k_flat) with |q - 1/2| < ε_*, b continuous and positive up to η = 0, has no past C⁰ extension; hence "There exists p_* > 1/3 such that, for every p ∈ [1/3, p_*)" the flat FLRW solution with a = A t^p is C⁰-inextendible, and "The endpoint p_* is existential; no optimal range is asserted." The proof uses the volume ratio, uniformly up to the null direction. **This is C⁰, without symmetry or causality assumption, and settles n = 3 and p near 1/3.**
- GitHub, tomato414941/truth-mines, pull request 1727: claims inextendibility in C⁰ ∩ W^{1,s}_loc, 1 ≤ s ≤ ∞, for all p ∈ (0,1), n = 3. This is not a C⁰ claim. Not verified here.

### 1.4 Decision
"Flat FLRW, a = t^p, 0 < p < 1, n ≥ 2, has no C⁰ past extension": stated as open in 2024; known for n = 3 and p in an unspecified neighborhood of 1/3 (arXiv:2609.11979, 2026); **no proof for the full range was found**, and no counterexample. The restriction n ≥ 2 is necessary. A search cannot exclude an unindexed proof.

---

## Part 2. Proof

### 2.0 Definitions and result
Timelike curves are piecewise C¹ with timelike one-sided derivatives. A C⁰ extension is an isometric embedding of (M,g) onto a proper open subset of a connected Lorentzian manifold (M̃,g̃), g̃ continuous, same dimension. A point q ∈ ∂M is in ∂⁻M (∂⁺M) if there is a timelike curve γ:[0,1) → M, past (future) directed in M, that extends to a timelike curve of M̃ with γ(1) = q. Known: if an extension exists, ∂⁺M ∪ ∂⁻M ≠ ∅ (Sbierski, arXiv:1507.00601; quoted in arXiv:2404.08257). No causality condition, time-orientability, or symmetry is assumed of M̃.

**Theorem A.** Let n ≥ 2, 0 < p < 1, M = (0,∞)×R^n, g = -dt² + t^{2p}|dx|². Then (M,g) is C⁰-inextendible; in particular ∂⁻M = ∅ for every C⁰ extension.

Conformal form. With η = t^{1-p}/(1-p) and m = p/(1-p) > 0: g = C²η^{2m}(-dη² + |dx|²), C > 0, on {η > 0}. Timelike curves of g are those of m_0.

**Heuristic of the task text corrected.** The volume of I⁻(t,x) is ∫_0^t s^{np} ω_n(η(t)-η(s))^n ds = const · t^{np + n(1-p) + 1} = const · t^{n+1}, not t^{np+1}. It has the same power as in Minkowski space, because (t,x) → (λt, λ^{1-p}x) is a homothety. Hence there is no contradiction from powers; it must come from constants or from finer structure.

### 2.1 Lemma 1 (chart)
Let q ∈ ∂⁻M. There is a chart U ≅ {|X| < 10R} ⊂ R^{n+1} with q = 0, g̃(0) = m_0, such that γ is past directed with respect to ∂_T near its end, and |g̃ - m_0| is so small on U that every timelike V has |V'| ≤ 2|V^0|. A timelike curve in U between two points of {|X| < R/10} then stays in {|X| < R}. Proof: linear algebra; the coordinate T is monotone, and the Euclidean length is at most 3|ΔT|. ∎

### 2.2 Lemma 2 (interior curves do not leave the chart)
Let x, y ∈ M ∩ {|X| < R/10} be joined by a timelike curve α_0 contained in M ∩ U. Then every timelike curve of M from x to y (same time direction) is contained in U. Consequently D_M(x,y) := I⁺_M(x) ∩ I⁻_M(y) ⊂ D_U(x,y), and d_M(x,y) ≤ d_U(x,y).

Proof. In (η,x) coordinates, M is a convex subset of R^{n+1} and the future timelike cone is convex. Parametrize α_0 and the given curve α_1 by the same parameter; α_u = (1-u)α_0 + uα_1 is a homotopy of timelike curves in M with fixed endpoints. Let I = {u : α_u ⊂ U}. I contains 0 and is open. By Lemma 1, u ∈ I implies α_u ⊂ {|X| < R}, so I is closed. (The time orientation is constant along the homotopy, by continuity at x.) ∎

### 2.3 Lemma 3 (no future boundary)
∂⁺M = ∅ for every C⁰ extension.
Proof. This is Galloway–Ling–Sbierski, arXiv:1704.00353, Theorem 3.6 (g is future timelike geodesically complete). A direct proof: let γ → q ∈ ∂⁺M in a chart as in Lemma 1. γ has no limit in M, so η(γ(s)) → ∞. Fix s_0 < s_1 close to the end. For s > s_1 write Δη, Δx for the differences between γ(s_0) and γ(s). Then Δη - |Δx| ≥ c := [η(s_1)-η(s_0)] - |x(s_1)-x(s_0)| > 0. The straight segment has length ≥ (c/Δη)^{1/2} ∫ Cη^m dη ~ η^{m+1/2} → ∞. By Lemma 2 this length is at most d_U(γ(s_0),γ(s)), which is bounded. Contradiction. ∎

### 2.4 Lemma 4 (diamonds agree, and the future of q)
Let q ∈ ∂⁻M, with γ and U as above.
(a) I⁺(z,U) ⊂ M for z ∈ M ∩ U (same component and orientation as γ), and I⁺(q,U) ⊂ M.
(b) For x, y ∈ M ∩ {|X| < R/10}, y ∈ I⁺(x,U): D_M(x,y) = D_U(x,y) and d_M(x,y) = d_U(x,y).
(c) x(γ(s)) converges to some x_0, η(γ(s)) → 0, and I⁺_M(γ) := ∪_s I⁺_M(γ(s)) = {η > |x - x_0|}.
(d) For P ∈ I⁺(q,U), |P| < R/10: I⁺(q,U) ∩ I⁻(P,U) = {|x-x_0| < η} ∩ I⁻_M(P).

Proof. (a) A future directed timelike curve that starts in M and leaves M has a first exit point, and this point is in ∂⁺M = ∅. For z ∈ I⁺(q,U) the set I⁻(z,U) is open and contains q, hence contains γ(s) for s near 1. (b) ⊂ is Lemma 2; ⊃ and d_U ≤ d_M follow from (a). (c) If η(γ(s)) → η_* > 0, then |dx/dη| < 1 gives a limit of γ in M, which contradicts the Hausdorff property. So η → 0, x → x_0, |x(γ(s)) - x_0| ≤ η(γ(s)); the formula follows from the triangle inequality in one direction and openness in the other. (d) As in (a), I⁺(q,U) ∩ I⁻(P,U) = ∪_s D_U(γ(s),P), and (b), (c) apply. ∎

### 2.5 The two rescalings
Let J = {X ∈ R^{n+1} : 0 ≪ X ≪ e_0}, e_0 = (1,0), with respect to m_0; J̄ its compact closure. For b ∈ [0,1] put
  ĝ_b = Ω_b² m_0,  Ω_b = (T + bX¹)^m on J̄.
On I⁺(0) we have T + bX¹ > 0 for all b ∈ [0,1], **including b = 1**. On J̄, 0 ≤ Ω_b ≤ 1. The map (b,X) → Ω_b(X) is continuous on the compact set [0,1]×J̄.

*Cosmological side.* Let P ∈ {η > |x-x_0|}, S² = η_P² - |x_P-x_0|², velocity b = |x_P-x_0|/η_P ∈ [0,1), Γ = (1-b²)^{-1/2}. Let Λ be the composition of the dilation by S, the boost that takes e_0 to the direction of P - (0,x_0), and the translation to (0,x_0). Then Λ(J) = {|x-x_0|<η} ∩ I⁻(P), Λ(e_0) = P, η∘Λ = SΓ(T + bX¹) after a rotation, and
  Λ*g = ρ² ĝ_b, ρ = C Γ^m S^{m+1}.   (1)

*Chart side.* Let r_k → 0, P_k = (r_k,0,...,0) ∈ U. The segment from q to P_k is timelike, so P_k ∈ I⁺(q,U) ⊂ M. Put h_k(X) = g̃(r_k X); h_k → m_0 uniformly on bounded sets because g̃ is continuous at q. Let D_k = I⁺_{h_k}(0) ∩ I⁻_{h_k}(e_0).

By Lemma 4(d) and (1), F_k := Λ_k^{-1}∘(X → r_kX) is a bijection D_k → J, extended by e_0 → e_0, that satisfies
  d_k(X,Y) = λ_k δ_{b_k}(F_kX, F_kY), λ_k = ρ_k/r_k, b_k ∈ [0,1),   (2)
where d_k is the time separation of h_k and δ_b that of ĝ_b on J̄. (Curves between points of these diamonds remain in the diamonds.) Put d_k(0,X) = sup_{Y∈D_k} d_k(Y,X) and δ_b(0,z) = sup_{w∈J} δ_b(w,z); these are the separations from the vertex, since a curve from the vertex may be truncated near the vertex, and (2) holds for them also.

*Remark.* b_k may tend to 1: the axis of the chart may become null relative to the comoving frame. Nothing in the extension excludes this in advance. The normalization by the boost together with Ω_1 > 0 on I⁺(0) handles this case.

### 2.6 Lemma 5 (convergence of time separations)
(a) d_k → d_0 := time separation of m_0, uniformly on bounded sets of pairs, d_0 = ((ΔT² - |ΔX|²)_+)^{1/2} for ΔT > 0.
(b) δ_b is continuous in (b,z,w) ∈ [0,1]×J̄×J̄; δ_b(z,w) > 0 iff z ≪ w for m_0 (z,w ∈ J ∪ {0,e_0}).
(c) 1/(m+1) ≤ δ_b(0,e_0) ≤ 1.

Proof. (a) If |h_k - m_0| ≤ ε, then for h_k-timelike V: (1-cε)(V^0)² - |V'|² ≤ -h_k(V,V) ≤ (1+cε)(V^0)² - |V'|², after a constant rescaling absorbed in c. Straight lines maximize for the two constant-coefficient metrics, so ((1-cε)ΔT² - |ΔX|²)_+^{1/2} ≤ d_k ≤ ((1+cε)ΔT² - |ΔX|²)_+^{1/2} (up to a factor 1+O(ε)).
(b) Length differences for b, b' are at most sup|Ω_b - Ω_{b'}| times the Minkowski length (≤ 1), so it suffices to fix b. Causal curves between points of J̄ remain in J̄. Upper semicontinuity: Minkowski length is upper semicontinuous under uniform convergence of causal curves (parametrized by T, hence equi-Lipschitz), and Ω_b is uniformly continuous. Lower semicontinuity at (z,w) is trivial unless z ≪ w. In that case take a causal curve α with nearly maximal length; (1-ε)α + ε(segment zw) is strictly timelike and has length ≥ (1-ε)·(length of α) - o(1); it can be approximated by a piecewise linear curve with a uniform bound away from the cone, and a linear map close to the identity takes its endpoints to z',w'. Positivity: Ω_b > 0 in J.
(c) Ω_b ≤ 1 and the Minkowski length is ≤ 1; on the segment 0e_0 the length is ∫_0^1 T^m dT. ∎

### 2.7 Proposition 6 (limit isometry)
If ∂⁻M ≠ ∅, there are b ∈ [0,1], λ ∈ (0,∞) and a bijection f: J → J with d_0(X,Y) = λ δ_b(f(X), f(Y)) for all X,Y ∈ J.

Proof. By (2) and Lemma 5, λ_k δ_{b_k}(0,e_0) = d_k(0,e_0) → 1, so λ_k ∈ [1/2, 2(m+1)] for large k. Pass to a subsequence: b_k → b, λ_k → λ.
Let Q ⊂ J be countable and dense. For X ∈ Q, X ∈ D_k for large k (Lemma 5(a)). By a diagonal argument F_k(X) → Φ(X) ∈ J̄ for all X ∈ Q. For z ∈ Q the points F_k^{-1}(z) ∈ D_k are bounded; a further subsequence gives F_k^{-1}(z) → Ψ(z), and Ψ(z) ∈ J̄ by Lemma 5(a).
Let 𝓡 = {(X,Φ(X))} ∪ {(Ψ(z),z)}, X,z ∈ Q. By (2) and Lemma 5, d_0(X,Y) = λδ_b(z,w) for all (X,z),(Y,w) ∈ 𝓡 ∪ {(0,0),(e_0,e_0)}. For (X,z) ∈ 𝓡 one of the entries is in J, so d_0(0,X) = λδ_b(0,z) and d_0(X,e_0) = λδ_b(z,e_0) are positive; by Lemma 5(b) both entries are in J.
Let 𝓡̄ be the closure in J×J; the identity persists. Both projections of 𝓡 are dense. The projections of 𝓡̄ are onto: if X_j → X ∈ J with (X_j,z_j) ∈ 𝓡, a limit point z ∈ J̄ of z_j has λδ_b(0,z) = d_0(0,X) > 0 and λδ_b(z,e_0) > 0, so z ∈ J; the other projection is analogous. 𝓡̄ is a graph: if (X,z),(X,z') ∈ 𝓡̄, then δ_b(z,·) = δ_b(z',·) on a dense set, hence on J, so I⁺(z)∩J = I⁺(z')∩J and z = z'. The same argument gives injectivity. ∎

### 2.8 Lemma 7 (ĝ_b is not flat)
For n ≥ 2, m > 0, b ∈ [0,1], ĝ_b is not flat on any nonempty open subset of J.
Proof. Let φ = ln Ω_b = m ln w, w = T + bX¹, ℓ = dw, m_0(ℓ,ℓ) = -(1-b²). In dimension n+1 ≥ 3, e^{2φ}m_0 is flat iff ∇²φ - dφ⊗dφ + ½|dφ|²m_0 = 0. Here the left side is
  -w^{-2}[ m(m+1) ℓ⊗ℓ + ½m²(1-b²) m_0 ].
If b = 1 it is -m(m+1)w^{-2}ℓ⊗ℓ ≠ 0. If b < 1, m_0 has rank n+1 ≥ 3 and ℓ⊗ℓ has rank 1, so the sum is not zero. ∎
(For n = 1 flatness is □φ = 0, and □φ = m(1-b²)/w² vanishes exactly for b = 1. So for n = 1 the argument leaves the case b_k → 1. This agrees with the known extensions for n = 1.)

### 2.9 End of the proof of Theorem A
By Hawking–King–McCarthy (J. Math. Phys. 17 (1976) 174; in Beem–Ehrlich–Easley, Global Lorentzian Geometry, 2nd ed., Theorem 4.17; cited from memory), a surjective map between strongly causal smooth spacetimes that preserves the time separation up to a constant factor is a smooth homothety; continuity is not assumed. Apply it to f:(J,m_0) → (J,λ²ĝ_b). Both are strongly causal, and δ_b is the intrinsic separation of J, since J is causally convex. Hence ĝ_b is flat on J, which contradicts Lemma 7. So ∂⁻M = ∅. With Lemma 3 no extension exists. ∎

*Direct argument in place of the citation.* f is a homeomorphism (diamonds generate both topologies). It maps points Z with d_0(X,Z)+d_0(Z,Y) = d_0(X,Y), that is segments, to maximizing geodesics with proportional parameter. So f(X+sV) = exp_{f(X)}(s F_X(V)) for unit timelike V and small s. The first-order expansion of the separation of X+sV and X+tW gives λ²ĝ_b(F_XV,F_XW) = m_0(V,W), so F_X is the restriction of a linear isometry, and f is smooth with isometric differential on the open cone X + {timelike}. Every point of J lies in such a cone.

### 2.10 Extensions of the statement
**Theorem A'.** Let n ≥ 2, K ∈ {-1,0,1}, a(t) = c t^p(1+o(1)) as t → 0, c > 0, 0 < p < 1, simply connected slices. If ∂⁺M = ∅ for every C⁰ extension (for example if g is future timelike geodesically complete), then (M,g) is C⁰-inextendible. The conclusion remains true if g is multiplied by a function b(η,x), continuous and positive up to η = 0, provided that ∂⁺M = ∅ still holds.
Proof. K = 0: A(η) = a(t(η)) satisfies A = Cη^m(1+o(1)), so the factor in (1) is Ω_{b_k}(1+o(1)) uniformly on J̄, because η∘Λ_k ≤ η(P_k) → 0. The factor b tends to b(0,x_0). Lemma 5 applies without change. K = ±1: -dη² + h_K is conformal to m_0 near (0,x_0) through U = 2tan(u/2), V = 2tan(v/2) (tanh for K = -1), u,v = η∓r, with a conformal factor continuous and equal to 1 at (0,x_0). In I⁺(0), u,v > 0, so η/T → 1 uniformly at the vertex. For η(P) small, all timelike curves between the points considered lie in this patch, and the homotopy in Lemma 2 may be taken linear in (T,X). ∎
Regular variation is sufficient for K = 0: A(sη)/A(s) → η^m locally uniformly with m > 0. A bound on a alone, without such a limit, is not covered; then one needs that no subsequential limit of the rescaled factors is flat.

### 2.11 The general volume criterion
Definitions: for a past-inextendible timelike curve σ in M and P ∈ I⁺(σ): τ_σ(P) = sup_s d(σ(s),P), V_σ(P) = Vol(I⁺(σ) ∩ I⁻(P)).

**Theorem B.** Let (M,g) be a C² spacetime of dimension n+1 such that
(H1) in every C⁰ extension ∂⁺M = ∅ (true if g is globally hyperbolic and future timelike geodesically complete);
(H2) any two timelike curves of M with common endpoints are homotopic with fixed endpoints through timelike curves (it is sufficient to have this for short curves near the past end of each past-inextendible timelike curve).
If ∂⁻M ≠ ∅ for some C⁰ extension, there is a past-inextendible timelike curve σ:(0,ε) → M such that, as r → 0, for every a ∈ (0,1),
 (i) V_σ(σ(r))/τ_σ(σ(r))^{n+1} → κ_n;
 (ii) Vol D(σ(ar),σ(r))/d(σ(ar),σ(r))^{n+1} → κ_n;
 (iii) d(σ(ar),σ(r))/τ_σ(σ(r)) → 1-a, and τ_σ(σ(r)) → 0.
**Criterion.** If for *every* past-inextendible timelike curve σ at least one of (i)–(iii) fails, then (M,g) has no past C⁰ extension.
Proof. Lemmas 1, 2, 4(a),(b) use only (H1),(H2). Take σ(r) = (r,0,...,0) in the chart. The rescaled metrics h_k → m_0 uniformly; the diamonds are between two straight double cones with speeds 1+O(ε), and separations converge by Lemma 5(a). I⁺(q,U)∩I⁻(P,U) = I⁺_M(σ)∩I⁻_M(P) as in Lemma 4(d). ∎

**Theorem B' (rigidity form).** Under (H1),(H2), if ∂⁻M ≠ ∅, then for σ as above the sets I⁺(σ)∩I⁻(σ(r)) with separation d/τ_σ(σ(r)) converge to the Minkowski diamond J in the sense of Proposition 6. So M has no past C⁰ extension if for every σ the rescaled diamonds have a subsequential limit (in the same sense, as time-separation spaces) that is a smooth nonflat spacetime.

**One diamond is not sufficient.** For a = t^p let G(n,p,β) be the ratio in (i) divided by κ_n, for P with comoving velocity β.
 β = 0: G = (m+1)^{n+1}·∫_0^1 T^{m(n+1)} min(T,1-T)^n dT / ∫_0^1 min(T,1-T)^n dT.
 β → 1: G = z^h Γ(zh)Γ(2h)/(Γ(zh+h)Γ(h)), h = (n+1)/2, z = (1+p)/(1-p).
Numerical values (quadrature, evidence only): G(n,p,0) = 1 at p ≈ 0.8860 (n = 2), 0.8186 (n = 3), 0.7733 (n = 4). For n = 3: G(3,1/3,0) = 1.35, G(3,1/3,1) = 1.2 (agrees with arXiv:2609.11979, Lemma 5.3); G(3,1/2,·) = 1.414, 1.286 and G(3,2/3,·) = 1.266, 1.364 at β = 0, 1. For p = 0.9, n = 3: G = 0.875 at β = 0 and 1.462 at β = 1, so by continuity G = 1 for some β ∈ (0,1). Hence for p at or above the critical exponent, condition (i) alone is satisfied along some curves, and test (i) proves nothing. A complete proof for all p needs (ii),(iii) or Theorem B'. The existence of a critical exponent at β = 0 is Le's Theorem 1.10; the crossing in β is computed here.

### 2.12 Perturbed cosmologies and the lapse
Let g = -N²dt² + h_ij dx^i dx^j be compared with a model g_0.
1. V and τ depend on N. For test (i) with a limit different from κ_n by a fixed factor, N must be asymptotically determined up to a constant factor N_0(x_0) on the past of each boundary point. Two-sided bounds 0 < c ≤ N ≤ C are not sufficient for this. They are sufficient only if the ratio in the model tends to 0 or to ∞ for every σ.
2. An upper bound N ≤ C on (0,T] is used to have τ_σ → 0 and finite; a lower bound on the spatial metric relative to N (∫ N/|h^{-1}|^{-1/2} dt < ∞) is used to have x(σ) → x_0.
3. Relative errors ε(t) → 0 in N or h_ij that change the light cones are **not** automatically harmless. In the frame adapted to P they are multiplied by Γ² = (1-β²)^{-1}, and β → 1 cannot be excluded in advance. One needs either estimates uniform up to the null direction, or a test that is valid for all β with a margin, or an argument that excludes β → 1. Conformal errors (Theorem A') are harmless.
4. (H1) must be verified for the perturbed spacetime; (H2) must be verified also (for example through a time function and convexity of the cones along the short past segments).

### 2.13 Evidence level
Theorems A, A', B, B': complete written proofs, not machine-checked, not refereed. External inputs: the statement that an extension has a nonempty future or past timelike boundary (Sbierski), and Hawking–King–McCarthy (a direct argument is sketched in 2.9). Numerical statements in 2.11: quadrature only.

---

## Part 3. Comparison (written 2026-12-31, after Parts 1 and 2 were complete)

Files opened only now: SCC_CASES.md, REVIEW_SCC_CASES.md, and Proposition A with Lemma 2 of KASNER_SCC.md. Parts 1 and 2 were not changed after this point.

### 3.1 The two criteria are different statements

| | Theorem 4 (SCC_CASES, signed form REVIEW 1.1) | Theorems B, B' above |
|---|---|---|
| quantity | spacetime volume of the slab {T/2 ≤ t ≤ T}, against the height of this slab along the vertical curves of a boundary chart | volume and time separation of diamonds, or their full rescaled limit |
| hypotheses on g | tN(‖S‖+\|∇ln N\|) ≤ P; normal charts of size r_0 t with C⁵ bounds; ½ ≤ N ≤ 2; Vol(Σ_t) ≤ C't^m; P < m | (H1), (H2); convergence of rescaled diamonds, uniform up to the null direction |
| use of continuity of g̃ | successive directions of a vertical curve differ from parallel transport by a rapidity O(δ² + ϖ) in each step | one limit at the boundary point |
| rigidity of the limit | not used | B' uses it |
| flat FLRW, 0 < p < 1, n ≥ 2 | excluded: P = p < m = np | excluded: Theorem A |
| limit of the diamonds flat (Kasner (1,0,0), Gowdy v = ±1) | can still apply through the volume | gives nothing |

Neither implies the other. Theorem 4 is not a statement on the ratio Vol/d^{n+1}, so the critical exponents of Le and of 2.11 do not affect it.

### 3.2 The FLRW consequence
The corollary in REVIEW 1.4 is the past half of Theorem A. **The two proofs share only the boundary chart and the continuity of g̃.** Theorem A uses no slab volume, no curvature bound, no normal charts, and no transport of the tilt. So the FLRW statement has two arguments that do not depend on each other.
One correction to the literature line there: arXiv:2609.11979v2, Corollary 5.6 covers p ∈ [1/3, p_*) with some p_* > 1/3, n = 3, and Proposition 5.1 covers a two-sided neighborhood of 1/3, not only p = 1/3.

A third argument is contained in the project already: Proposition A of KASNER_SCC with Lemma 1 replaced by the homothety. For FLRW at t = 1, L = ∂_t + b n and E ⊥ n: R(L,E,L,E) = p(1-p) + b²p². For b = 1 this is p ≠ 0, against (iii); for b < 1 the curvature is not zero, against (ii). This needs n ≥ 2 (E must exist) and does not use p < 1, so it would also exclude past exits for flat a = t^p with p ≥ 1. Level: consequence of Proposition A as written; I read its proof and found no error, and did not derive it again.

### 3.3 Check of the steps of Theorem 4
I read each step against my own analysis.
1. *Boost.* In 2.12, item 3, I state that relative C⁰ errors are multiplied by Γ². Theorem 4 avoids this: it uses boxes of normal time δT and C⁵ bounds in normal coordinates. The boosted box has proper size ℓ = δT/E, and its curvature is at most ℓ²E²·|Riem| ~ δ² for every E. This is correct, and it agrees with (1): the boosted model ĝ_b stays regular as b → 1. **So 2.12, item 3 is a limitation of C⁰ comparison with a model, not of comparison with C^k bounds.**
2. *Linear error.* The number of steps is (C/δ) ln(t_1/T); an error Cε with ε = δ² + ϖ ≤ 2δ² in each step gives an exponent C_0δ. Correct. An error ε^{1/2} would not be sufficient, as the author says. The anchors, with both repairs of the referee, span, and the Gram matrix argument is linear.
3. *Growth of E.* dt = (E/N)ds up to sign and |dE/ds| ≤ ‖S‖(E²-1) + |a|E(E²-1)^{1/2} give the bound. *Control:* in FLRW the momentum a(t)(E²-1)^{1/2} of a geodesic is constant, so E ~ t^{-p}; the exponent P = p is attained.
4. *Volume.* Column height ≥ cT/E, chart volume ≥ cT^{1+P+C_0δ}, slab volume ≤ CT^{1+m}. Correct.
5. *Lapse.* The repair is necessary for the proof as written (step ratio, number of steps). Any bounds 0 < c ≤ N ≤ C are sufficient; ½ and 2 have no role. This differs from test (i) of Theorem B, for which two-sided bounds are not sufficient (2.12, item 1).
6. *Not necessary:* the norm ‖S‖ can be replaced by the largest eigenvalue of the second fundamental form, with the sign for which contraction toward the singularity is positive. Expanding directions decrease E. For Kasner this replaces max|p_i| by max p_i. No application changes.

**I found no wrong step in Theorem 4 with the referee's repairs.** This is a third reading of the project's proof. It is not an independent derivation of that criterion.

### 3.4 Hypotheses that I need and they do not
- (H2) homotopy of timelike curves in M. They lift curves through normal charts, so quotients and non-injective boxes are permitted.
- (H1) no future boundary. Theorem 4 uses the boundary chart {y⁰ > f} ⊂ ι(M) of Sbierski. *With that chart (H1) can be removed from Theorems B, B' for globally hyperbolic M:* let a future directed timelike curve c in U start in M near q and have a first exit point q_2 on the graph of f. Then c is future inextendible in M, so the Cauchy time t tends to its supremum along c. Take w at height h above q_2. For c(u) close to q_2, a vertical piece followed by a steep segment joins c(u) to w above the graph, since f is Lipschitz. So t(c(u)) < t(w) for u near the end. Contradiction. For Theorem A this is not needed (Lemma 3).

### 3.5 Do the applications satisfy my hypotheses?

| application | (H1) | (H2) | rescaled limits needed in B' | result with B, B' |
|---|---|---|---|---|
| exact flat FLRW, 0 < p < 1; also A' | yes | yes | yes, uniform up to the null direction | excluded |
| Theorem 5, polarized Gowdy, labels v ≠ ±1 | yes (future complete) | not verified | limits on boxes are nonflat Kasner; convergence of whole diamonds down to the vertex, uniform up to the null direction, not verified | **not established by my criterion** |
| Theorem 5, labels v = ±1 | yes | not verified | limit is flat | **my criterion does not apply**; Theorem 4 with the endpoint map is necessary there |
| Theorems 1, 2(b),(c), 3 (two directions) | yes (future complete) | not verified | nonflat limits, same uniformity not verified for perturbed data | **not established by my criterion** |
| Theorem 2(a), Bianchi IX (both ends singular) | not from completeness; 3.4 is used | not verified | as above | not established |

So the blind argument supports the exact FLRW statement and a conformal class around it. It does not replace Theorem 4 for perturbed or anisotropic data. For Theorem 5 I recomputed the exponents: slab volume T^{2+(v²-1)/2} for an interval of labels and T^{3+(v²-1)/2} for one label; column height T^{1+(v²-1)/4+P(v)}; differences (|v|-1)²/4 or more, and at least 1. They agree with SCC_CASES.

### 3.6 Open points
- Theorem 4 has now an author, a referee, and this reading, all in the same project. It has no independent derivation in full generality.
- Before any public statement on FLRW: a human reader for 2.5 to 2.9, and a check of the wording of the theorem of Hawking–King–McCarthy at the source.

---

**Line.** FLRW statement (a = t^p, 0 < p < 1, n ≥ 2, flat): **proved independently** (Theorem A; known in the literature only for n = 3 and p near 1/3, arXiv:2609.11979; stated as open in 2024, arXiv:2409.13799). Volume criterion: **differs** — the blind criterion compares causal diamonds with Minkowski diamonds, and the project's Theorem 4 compares slab volume with tilt; the FLRW consequence of Theorem 4 is confirmed independently, and Theorem 4 itself was read without finding an error but was not derived independently.

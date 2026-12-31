# Referee report on VOLUME_BLIND.md

Date: 2026-12-31. AI referee. No human expert has read the argument.

**Link to WCC/SCC.** Strong cosmic censorship asserts inextendibility of maximal developments in a stated class. The weakest natural class is that of continuous metrics. The cosmological cases of the project rest on inextendibility criteria for continuous metrics. Flat FLRW with a = t^p, 0 < p < 1, is the isotropic model of a big bang with particle horizons. It is one exact metric and not a generic datum. So the result tests the method. It does not prove a case of the conjecture for generic data.

**Result.** Theorem A holds after the repairs R1 to R4 below, which are given in full. No line fails without a repair. The proof no longer needs Hawking–King–McCarthy: Section 2.9 below gives a complete direct proof. No published proof for the full range of p was found.

---

## 1. Literature

### 1.1 The two papers, read in full text at the relevant places

**arXiv:2409.13799v1** (Graf, van den Beld-Serrano, 20 Sep 2024).
- Introduction: "While there is a C^{0,1}_loc-inextendibility result based on local holonomy, see [14], that works for flat FLRW spacetimes with a Big Bang at finite time and particle horizon the question of C⁰-(in-)extendibility is still very open."
- Section 2.2: "there unfortunately does at this point not exist a general C⁰-inextendibility result ('general' in the sense of only imposing conditions on the scale factor) for flat FLRW spacetimes."
- Last section: "we are still lacking any general C⁰-inextendibility results for flat FLRW spacetimes with a Big Bang as t → 0⁺."
- Proved there (Theorem 1 and Theorem 14): dimension 3+1, a′(0) ∈ (0,∞], no "natural strongly axisymmetric" extension compatible with the strongly spherically symmetric coordinates of Galloway–Ling. This is an assumption on the symmetry of the extension.
- The quotations in VOLUME_BLIND 1.3 are correct.

**arXiv:2609.11979v2** (Gunara, 28 Dec 2026).
- Proposition 5.1: X = Γ\R³ (n = 3, Euclidean quotients), g = η^{2q}b(η,x)(−dη²+k_flat), |q−1/2| < ε_*, b continuous and positive up to η = 0: "has no past C⁰ extension. Spatial homogeneity of b is not required, and no symmetry, field equation or global causal condition is imposed on a candidate extension."
- Corollary 5.6: "There exists p_* > 1/3 such that, for every p ∈ [1/3, p_*)", with a = At^p; "The endpoint p_* is existential; no optimal range is asserted."
- Method: ratio volume/separation⁴ of one diamond, uniform up to the null direction.
- Section 11, on what is open: "Neither proves continuous inextendibility for general anisotropic all-positive Kasner-scalar asymptotics." and "A volume-based proof would require diamond control uniform in directions approaching the null cone."
- VOLUME_BLIND 1.3 reports this correctly.

### 1.2 Search for a proof of the full range

| channel | what was read | result |
|---|---|---|
| arXiv abstract search "inextendibility" (93 hits) and "inextendible spacetime" (61 hits), all titles 2023 to 31 Dec 2026 | FLRW titles: 2312.07443, 2404.08257, 2409.13799, 2507.23097, 2508.03263, 2609.11979 | none covers the range |
| arXiv API | "inextendible AND FLRW" (8 hits) returned; other API queries failed (rate limit) and were replaced by the search page | same papers |
| Semantic Scholar, citing papers of 2409.13799, 2312.07443, 2507.23097 | all titles. Queries for papers citing 2404.08257 and 2508.03263 gave no usable result | none |
| Web search | 3 queries on flat FLRW (3 more on the theorem of Beem and Hawking–King–McCarthy) | none |
| Zenodo | "+inextendibility +FLRW": 0 records; "+inextendibility": 12 records, titles read | none |
| GitHub pull requests and repositories | truth-mines 1727 (C⁰∩W^{1,1}_loc, 3+1 dimensions, all p ∈ (0,1)); 1417 (C⁰, needs a negative exponent α₁ < 0, so FLRW is excluded) | not C⁰ for FLRW |
| OpenAlex | 0 hits for all three queries, so this channel gives no information | – |

Papers whose title could suggest coverage:
- Le, 2508.03263v3. For flat a ~ t^α, 0 < α < 1, only C^{0,1} strongly causal extensions are excluded (Theorems 1.8, 1.10), and only for α that is not a critical exponent. His C⁰ criterion (Theorem 1.6) assumes that the extension is strongly causal and "locally null-non-accumulating". He asks (Problem 1.11) how many critical exponents exist.
- Gunara, 2607.14741v2: needs expansion of one longitudinal direction. Miethke, 2408.05257: Kasner. FLRW is in neither class.
- Sbierski 2312.07443 and Ling 2404.08257: no particle horizon.
- 2603.20802 (curvature bounds): inextendibility as a *regular Lorentzian length space*, for spaces with a condition on inextendible maximizers. This is not the class of continuous metrics.

**Implication:** the statement for all p ∈ (0,1) and all n ≥ 2 appears to be new. It is not new for n = 3 and p near 1/3. A search cannot exclude an unindexed or simultaneous proof; 2609.11979v2 is three days old and uses a closely related first half (Section 4 below). **Verdict: good.**

### 1.3 Known extendible examples

| example | why there is no contradiction |
|---|---|
| Milne-like (Galloway–Ling 1610.03008, Theorem 3.4) | K = −1, a ~ t, no particle horizon |
| flat, a → 0 as t → −∞, a∫_t^1 ds/a → c (Ling 2404.08257v2, Remark 5; e^t) | big bang at t = −∞, no particle horizon |
| n = 1, every FLRW (Sbierski 2312.07443v2, Section 1.2: "in dimension d = 1 all FLRW spacetimes are past C⁰-extendible") | n ≥ 2 is used in Lemma 7 only |

**n = 1, checked here.** g = −(u+v)^{2m}du dv, u,v = η∓x (constant factors omitted). Put s = (u+v)^{2m+1}/(2m+1). Then

  g = −ds dv + η^{2m}dv², η^{2m} = ((2m+1)s₊)^{2m/(2m+1)}.

This is continuous and nondegenerate for s ≤ 0 also. So there is an extension. A timelike curve that reaches s = 0 with nonzero ds and dv has η ~ s^{1/(2m+1)}, much larger than Δv. So b_k → 1. This confirms two statements of the author: n ≥ 2 is necessary, and the null case b_k → 1 cannot be excluded in advance. For n ≥ 2 the same coordinates give the additional term η^{2m}|dy|², which degenerates.

---

## 2. Line by line

Conventions to be added to 2.0: manifolds are Hausdorff; a timelike curve has all one-sided derivatives in one time cone (else T is not monotone at a corner).

| line | verdict |
|---|---|
| 2.0 ∂⁺M∪∂⁻M ≠ ∅ | **holds**; Sbierski, Lemma 1.8 of 2312.07443v2. Short proof: take p ∈ ∂M, a chart with g̃ close to η, and z slightly to the T-future of p. If z ∈ M, follow the segment from z to p to its first exit. If z ∉ M, follow the segment from a point x ∈ M near p to z. The segment is timelike, and its first exit point is in ∂⁺M or ∂⁻M |
| 2.0 conformal form, t^{n+1} | **holds**: np+n(1−p)+1 = n+1; (t,x) → (λt,λ^{1−p}x) multiplies g by λ² |
| 2.1 Lemma 1 | **holds**: \|ΔT\| ≤ R/5, Euclidean length ≤ √5 R/5, total < R |
| 2.2 Lemma 2 | **holds**. I is open by compactness. I is closed: {\|X\| ≤ R} is compact, so it is closed in the Hausdorff space M̃, and the limit curve is in M by convexity of {η > 0} |
| 2.3 Lemma 3 | **holds**, self-contained: the length is ≥ (c/Δη)^{1/2}∫Cη^m dη, which grows as η^{m+1/2} |
| 2.4 (a), (b), (c), (d) | **hold**. In (a), the orientation of M and of ∂_T agree along each curve by continuity. In (c), \|x(γ(s))−x₀\| ≤ η(γ(s)) is sufficient |
| 2.5 formula (1) | **holds**: checked, ρ = CΓ^m S^{m+1}; 0 < T+bX¹ ≤ T+\|X\| ≤ 1 on J, also for b = 1 |
| 2.5 formula (2) | **holds after repair R1** |
| 2.6 Lemma 5 | **holds**. (a): the additional factor 1+O(ε) is not needed. (b): concavity of √(1−\|v\|²) gives upper semicontinuity and the lower bound. For z ∈ J̄, δ_b(0,z) > 0 implies 0 ≪ z directly; Prop. 6 needs this and (b) states it only for z ∈ J∪{0,e₀} |
| 2.7 Prop. 6 | **holds** |
| 2.8 Lemma 7 | **holds**; also checked by computer algebra (n = 2, Ricci tensor for general b). For b = 1 the metric is a plane wave: with ds = w^{2m}dw the transverse factor is a(s) ~ s^{m/(2m+1)}, and a″ ≠ 0 |
| 2.9 citation | **wrong source, repair R2** |
| 2.9 direct argument | **incomplete as written, repair R3 (full proof)** |
| 2.10 Theorem A′ | **holds after repair R4** |
| 2.11 Theorem B | **holds after repair R5** |
| 2.11 Theorem B′ | **not a theorem as stated; repair R6** |
| 2.11 formulas for G | **hold**: derived again and checked numerically (Section 3) |
| 2.12 items 1 to 4 | remarks without proof; no error found. Not signed |
| 3.2 "share only the boundary chart and the continuity of g̃" | **too strong**; see Section 4 |
| 3.2 third argument (p ≥ 1) | curvature formula p(1−p)+b²p² confirmed; the conclusion depends on Proposition A of KASNER_SCC. **Not checked** |
| 3.3, 3.5 | outside this assignment. **Not checked** |
| 3.4 removal of (H1) | **holds for curves that start on the M-side of the graph**. It is remark (2.4) of Sbierski 2312.07443v2 (time-reversed) and Prop. 2.1 there. Cite it |

### R1. Formula (2) for all pairs
Lemma 4(b) gives d_M = d_U only if Y ∈ I⁺(X,U). If Y ∈ I⁺_M(X) but the curve is not known to be in U, Lemma 2 does not apply to (X,Y). Repair: let X,Y ∈ D_U(q,P) and let c be a timelike curve of M from X to Y. By 4(d), X ∈ I⁺_M(γ(s)) for some s, and Y ∈ I⁻_M(P). So c is part of a timelike curve of M from γ(s) to P. Lemma 2 for the pair (γ(s),P), for which a curve in U exists, gives c ⊂ U. Hence Y ∈ I⁺_M(X) ⇔ Y ∈ I⁺(X,U), and d_M = d_U on D_U(q,P), also where both are zero. The author's parenthesis after (2) indicates this. ∎

### R2. The citation
- The abstract and secondary descriptions of Hawking–King–McCarthy (J. Math. Phys. 17 (1976) 174, doi 10.1063/1.522874) concern a topology on strongly causal spacetimes that determines the causal, differential, and conformal structures. gr-qc/0308074 describes the result as: "every homeomorphism which maps null geodesics to null geodesics must be a conformal isometry". This assumes a homeomorphism and gives only a conformal map. I could not read the paper itself.
- The statement that the author needs is attributed to **J. K. Beem, "Homothetic maps of the space-time distance function and differentiability", Gen. Relativ. Gravit. 9 (1978) 793–799** (doi 10.1007/bf00760868). J.-H. Kim, Bull. Austral. Math. Soc. 42 (1990) 483–486, says: Beem "has shown that for strongly causal space-times, any distance homothetic map is a homothetic map"; Kim extends this to distinguishing spacetimes, for surjective maps. I read these sentences only as search extracts; the publisher refused the full text. The number "Theorem 4.17" of Beem–Ehrlich–Easley was not verified.
- The hypotheses are met: (J,m₀) and (J,λ²ĝ_b) are smooth and strongly causal, since ĝ_b is conformal to m₀ on J and J is causally convex; f is a bijection. But R3 makes the citation unnecessary.

### R3. Complete proof that ĝ_b is flat (replaces 2.9)
Let N = (J,h), h = λ²ĝ_b, δ = λδ_b its time separation, and f: J → J a bijection with d₀(X,Y) = δ(f(X),f(Y)) for all X,Y.

1. *f is a homeomorphism.* f and f⁻¹ preserve ≪, so they map diamonds onto diamonds. Diamonds are a basis of the topology of J on both sides, because both cone structures are that of m₀.
2. *Choice of neighborhoods.* Fix Y₀ ∈ J. Let 𝒩 ∋ f(Y₀) be open and geodesically convex for h (a normal neighborhood of each of its points), and W ⊂ 𝒩 a diamond with f(Y₀) ∈ W such that each h-causal curve of J with endpoints in W is in 𝒩. For z ≪ w in W, the unique h-geodesic of 𝒩 from z to w is then the only longest curve from z to w, and δ(z,w) = |exp_z^{-1}(w)|_h. Let B ⊂ f⁻¹(W) be an open Euclidean ball about Y₀.
3. *Segments go to geodesics.* Let X ∈ B, V unit future timelike, and c(s) = f(X+sV) for X+sV ∈ B, s ≥ 0. For s < s′ < s″ we have δ(c(s),c(s″)) = δ(c(s),c(s′))+δ(c(s′),c(s″)). The two geodesics c(s)c(s′) and c(s′)c(s″) together are a longest curve, so they are one unbroken geodesic. So c is a unit-speed h-geodesic, c(s) = exp_{f(X)}(sF_X(V)) with F_X(V) unit future timelike.
4. *F_X preserves inner products.* Let V,W′ be unit future timelike and κ so large that κW′−V is future timelike. For small ε, −|κW′−V|²_{m₀}ε² = δ(c_V(ε),c_{W′}(κε))². In h-normal coordinates at f(X), scaled by ε, the metric tends to the constant h_{f(X)} uniformly. By Lemma 5(a) the right side is −|κF_XW′−F_XV|²_h ε²+o(ε²). If κF_XW′−F_XV were not future timelike, the right side would be o(ε²), a contradiction. Expansion gives h(F_XV,F_XW′) = m₀(V,W′).
5. *F_X is linear.* Take unit future timelike vectors V₀,…,V_n that form a basis. Their Gram matrix is nondegenerate and is preserved, so F_XV_i is a basis of T_{f(X)}J. The numbers h(F_XV,F_XV_i) = m₀(V,V_i) determine F_XV. So F_X is the restriction of a linear isometry (T_XJ,m₀) → (T_{f(X)}J,h).
6. *f is smooth and isometric.* By 3 and 5, f(Z) = exp_{f(X)}(F_X(Z−X)) for Z ∈ B∩I⁺(X). So f is smooth there. At such Z the differential of f on a unit timelike V is F_Z(V), by 3 applied at Z. So df_Z = F_Z is an isometry. Choose X ∈ B with Y₀ ∈ I⁺(X). Then f is a smooth isometry near Y₀. (The author's text does not make the size of the cone at X uniform in X. The choice of B in step 2 does.)
7. So h is flat near f(Y₀) for every Y₀. f is onto, so ĝ_b is flat on J. This contradicts Lemma 7. ∎

### R4. Theorem A′
- Add: η(P_k) → 0. Proof: given s, γ(s) ∈ I⁺(q,U), so P_k ∈ I⁻(γ(s),U) for large k, and η(P_k) < η(γ(s)). Since η∘Λ_k = η(P_k)(T+b_kX¹), all points used have η ≤ η(P_k).
- Formula (2) becomes d_k = λ_kδ′_k(F_k,F_k) with sup|δ′_k−δ_{b_k}| → 0. Prop. 6 is unchanged.
- K = ±1: r_{flat} = sin r/(cos(u/2)cos(v/2)), and the conformal factor is 1/(cos²(u/2)cos²(v/2)). Checked. {η > 0} is {T > 0}, and η/T → 1 on {η > r} at the vertex. Lemma 2 is needed only for pairs (γ(s),P) with small η, whose M-diamond is in the patch. Correct.
- Regular variation with index m > 0 is sufficient: then A(sη)/A(s) → η^m uniformly on (0,1] (uniform convergence theorem for positive index). "Locally uniformly" alone does not cover the vertex; positivity of the index does.
- Quotients of the slices are permitted, although the author assumes simple connectivity. If 2η(P) is smaller than the injectivity radius at x₀, two timelike curves with the same endpoints in the past of P differ by a contractible loop, and Lemma 2 applies to lifts. (My addition; no second reader.)

### R5. Theorem B
(H2) is too strong, and the phrase in parentheses "short curves near the past end" has no definition. Replace it by:

(H2′) for every past-inextendible timelike curve σ there is r₀ > 0 such that for 0 < s < r < r₀ any two timelike curves of M from σ(s) to σ(r) are homotopic with fixed endpoints through timelike curves.

The proof uses exactly these pairs: 4(d) with P = σ(r), and (ii) with (σ(ar),σ(r)). The volume in (i) is that of a set between two cones of speed 1±O(ε), with density 1+O(ε). So V = κ_n r^{n+1}(1+o(1)), τ = r(1+o(1)), κ_n = 2ω_n(1/2)^{n+1}/(n+1). Correct.

### R6. Theorem B′, exact form
"Converge in the sense of Proposition 6" has no definition for a general limit. The proof needs compactness and no loss of points. A correct statement:

> Assume (H1),(H2′). For σ and r_k → 0 put D_k = I⁺(σ)∩I⁻(σ(r_k)). Suppose that for every past-inextendible timelike σ with τ_σ(σ(r)) → 0 there are r_k → 0, a compact metrizable space N̄ with points o,e, continuous functions δ_k, δ: N̄² → [0,∞) with δ_k → δ uniformly, and bijections F_k: D_k → N := {z : δ(o,z) > 0, δ(z,e) > 0}, such that d/τ_σ(σ(r_k)) = δ_k∘(F_k×F_k) on D_k, with the corresponding equalities for the vertices; and N is a smooth manifold of dimension n+1, open and dense in N̄, with a strongly causal smooth Lorentzian metric h that is not flat and has time separation δ. Then M has no past C⁰ extension.

Proof: Prop. 6 and R3 with (N,h) in place of (J,λ²ĝ_b). If τ_σ does not tend to 0 for some σ, this σ does not end at a boundary point, by (iii). ∎

---

## 3. The four questions

**3.1 The boost.** The boost parameter is not bounded, and no bound is necessary. The boost acts only on the cosmological side, inside the bijection F_k. Only the time separation enters the comparison, and an isometry does not change it. After the boost the metric is ρ²Ω_b²m₀ with b ∈ [0,1]. This set is compact, and (b,X) → Ω_b(X) is continuous on [0,1]×J̄. The scale λ_k is between two positive constants by Lemma 5(c), uniformly in b. No uniform convergence of charts is claimed or needed.

**3.2 What C⁰ convergence preserves.** Uniform convergence h_k → m₀ gives uniform convergence of the time separation on bounded sets (Lemma 5(a)), and so of diamonds and volumes. It does not give convergence of geodesics or curvature, and the proof does not use them. The relation ≪ is recovered in the limit as {d₀ > 0}. Points can go to the boundary of J only if d₀(0,X) = 0 or d₀(X,e₀) = 0; the proof excludes this. The limit relation is a bijection because J is distinguishing.

**3.3 The null case.** For b = 1 the limit is w^{2m}m₀, w = T+X¹, positive on J. The obstruction is −m(m+1)w^{−2}ℓ⊗ℓ with ℓ null. It is not zero for n ≥ 2. The limit is a conformally flat plane wave: its Ricci tensor is a nonzero multiple of ℓ⊗ℓ, and its scalar invariants vanish. For n = 1 the case b = 1 is flat, in agreement with 1.3. Complete.

**3.4 Volumes.** V ~ t^{n+1} is correct. For one diamond, with h = (n+1)/2, z = (1+p)/(1−p):

| p (n = 3) | G at β = 0 | G at β → 1 |
|---|---|---|
| 1/3 | 1.3500 | 1.2000 |
| 1/2 | 1.4142 | 1.2857 |
| 2/3 | 1.2663 | 1.3636 |
| 0.9 | 0.8754 | 1.4615 |

G(n,p,0) = 1 at p = 0.88600, 0.81857, 0.77328 for n = 2, 3, 4. All the author's numbers agree. Monte Carlo for β → 1, p = 1/2, n = 3: 1.2855 against 1.2857. In a sample of 500 values of p, G at β → 1 is larger than 1 for n = 2, 3, 4. So the ratio of one diamond cannot exclude all curves for p in the sampled part of (p_c,1). Two limits of the text: "at or above the critical exponent" is numerical evidence, not a proof (uniqueness of the critical exponent is Le's Problem 1.11), and it concerns test (i) alone.

---

## 4. Independence and attribution

- **Confirmed from the texts:** Sections 2.0 to 2.9 use no slab volume, no curvature bound on normal charts, no growth of the tilt, and no result of SCC_CASES. In particular Theorem 4 there is not used. The FLRW corollary in REVIEW_SCC_CASES 1.4 uses Theorem 4 in localized form.
- **Correction to 3.2:** the two proofs also share the homotopy of timelike curves that keeps diamonds in the chart, and the comparison of lengths in a nearly flat chart with flat lengths (SCC_CASES Theorem 4, Step 2, uses Proposition A, Step 3 of KASNER_SCC). An error in these two ingredients would affect both. I checked both in Sections 2.2 and 2.6.
- The author knew the statement before the derivation. So the proofs are separate, and the choice of the statement is not. That the project files were opened only after Part 2 is the author's statement; I cannot verify it from the text.
- **Attribution needed in any public text:** timelike homotopy (Sbierski's future one-connectedness, 1507.00601; Gunara 2609.11979, Lemma 3.5); diamonds at a boundary point (Le 2507.23097); uniformity up to the null direction for the FLRW diamond (Gunara, Section 5); empty future boundary (Galloway–Ling–Sbierski 1704.00353, Theorem 3.6); distance homothetic maps (Beem 1978, Kim 1990). The step that I did not find elsewhere for this problem is the full limit isometry f: (J,m₀) → (J,λ²ĝ_b) in place of one volume ratio.

---

## 5. The theorem that I sign

> **Theorem.** Let n ≥ 2, 0 < p < 1, c > 0, M = (0,∞)×ℝⁿ, g = −dt²+c²t^{2p}|dx|². There is no isometric embedding of (M,g) onto a proper open subset of a connected Hausdorff smooth manifold of dimension n+1 with a continuous nondegenerate Lorentzian metric. No symmetry, field equation, time orientation, or causality condition is assumed for the larger manifold.

> **Theorem (local form).** Let n ≥ 2, K ∈ {−1,0,1}, (Σ_K,h_K) the simply connected space form, and g = b(t,x)²(−dt²+a(t)²h_K) on (0,t₀)×Σ_K, t₀ ≤ ∞, where a and b are smooth and positive, a(t) = ct^p(1+o(1)) as t → 0, c > 0, 0 < p < 1, and b extends continuously and positively to t = 0. If ∂⁺M = ∅ for a continuous extension, that extension does not exist. The hypothesis ∂⁺M = ∅ holds for every extension if g is globally hyperbolic and future timelike geodesically complete (Galloway–Ling–Sbierski, Theorem 3.6).

(For K = 1, t₀ is finite in many examples; then ∂⁺M = ∅ must be proved separately.)

I sign Theorem B with (H2′) and Theorem B′ in the form R6. I do not sign p ≥ 1, perturbed metrics that change the light cones, or any vacuum statement.

**Level.** The full-range FLRW statement now has two separate arguments. This one has one AI referee. **Before any public claim:** one human expert should read 2.2, 2.4, 2.7, and R3.

---

## 6. Lean: what a formalization of the core needs

Present in `../lean/Rigidity` (INDEX.md 5.3): `lorentz_of_dense`, `lorentz_of_additive`, `equality_flat`, `exists_boost`, `IsBoost.isLorentz`. The structure `LimitData` does not fit directly: it assumes a limit metric that is normal at the vertex, and Ω_b²m₀ vanishes at the vertex.

| number | lemma | type | remark |
|---|---|---|---|
| 6.1 | formula (1): pull-back by dilation, boost, and translation; 0 < T+bX¹ ≤ 1 on J | algebra | direct from `exists_boost` |
| 6.2 | Lemma 7: m(m+1)ℓ⊗ℓ+½m²(1−b²)m₀ ≠ 0 for n ≥ 2, m > 0 | algebra | rank argument; short |
| 6.3 | conformal flatness equation, or the Riemann tensor of w^{2m}m₀ from the definitions | algebra, calculus | as in `KasnerCurvature` |
| 6.4 | length of a segment ≥ (c/Δη)^{1/2}∫Cη^m (Lemma 3) | one-variable analysis | short |
| 6.5 | Lemma 5(a) for a Lipschitz curve and a metric within ε of m₀ | reverse Minkowski inequality for integrals | needs a definition of time separation by curves |
| 6.6 | Lemma 5(b): joint continuity of δ_b | Arzelà–Ascoli, upper semicontinuity of length | the longest analytic item. State it first as a hypothesis |
| 6.7 | Prop. 6 as an abstract lemma: compact metric spaces, continuous δ_k → δ, bijections F_k with d_k = λ_kδ_k(F_k,F_k); conclusion: a bijection f with d₀ = λδ(f,f) | pure metric topology | no geometry. **Recommended first target** |
| 6.8 | R3 steps 4 and 5: a map of unit timelike vectors that preserves inner products is linear Lorentz | algebra | extend by homogeneity and use `lorentz_of_dense` |
| 6.9 | R3 steps 2, 3, 6: convex neighborhoods, longest curves are geodesics | Lorentzian geometry | not in the library. Keep as a hypothesis for the explicit family Ω_b²m₀ |
| 6.10 | Lemmas 2 and 4: homotopy and first exit in a manifold | topology of open embeddings | needs a definition of C⁰ extension; the convexity part is elementary |

With 6.1, 6.2, 6.7, and 6.8 machine-checked, the remaining paper part is Lemmas 2 to 5 and R3 steps 2, 3, and 6.

---

**Line.** Theorem A **holds after stated repairs** (R1, R3; citation R2). A′ and B hold after R4 and R5. B′ holds in the form R6. Full range apparently new; n = 3 with p near 1/3 is known (arXiv:2609.11979v2).
**Implication:** the ledger entry on flat FLRW can drop the caveat on the citation. It should name one referee for this argument and note the shared ingredients of Section 4. **Verdict: good for the FLRW statement, neutral for strong cosmic censorship.**

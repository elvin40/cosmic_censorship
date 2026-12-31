# Continuous inextendibility of the stable Kasner-like big bangs (2026-12-31)

One author (AI), one session, not refereed. Prior work first (Section 1).
Read in full: ESTABLISHED, REVIEW_ASTRA_S3, LEAN_RIGIDITY, AUDIT, astra ROUND4_RIGIDITY (48), ROUND4_TIDAL (49), ROUND4_SCALE (45.8), ROUND5_GOWDY. In part: REVIEW_STRONG (Section 2), STRONG_REDUCTION (2.3), REVIEW_ASTRA_GOWDY, ROUND4_VOLUME (45), ROUND4_KASNER (48.5, 48.6), TOP_DOWN_4 (6), lean/INDEX (Rigidity).
Marks: **PROVED** = proof here. **CITED** = published or preprint text, opened and quoted. **PROJ** = project result with one internal review. **SEARCH** = result of a search, not proof of priority.

Abbreviations: [FRS] arXiv:2012.05888. [GPR] arXiv:2309.11370v3. [FR] arXiv:2602.02373v2 (Franco-Grisales, Ringström; preprint). [GLS] arXiv:1704.00353. [FL] arXiv:2003.13591.

## 0. Result

| case | C² | continuous metric, singular direction | verdict |
|---|---|---|---|
| 3+1 vacuum, no symmetry, open set | – | no open set with proved Kasner-like asymptotics exists in the literature that I found | **does not close** |
| n+1 vacuum, n ≥ 10, no symmetry, all sub-critical Kasner exponents | known | **Theorem 1**. Not found in the literature. One example on T¹⁰ was already in astra 48.6 | **closes** (given [FR], a preprint) |
| 3+1 with scalar field, no symmetry, all sub-critical solutions | known | **Theorem 1**. Not found in the literature. The S³ example was already in astra 45–46 | **closes** (same condition). Not vacuum |
| 3+1 vacuum, polarized U(1), near Kasner with three distinct exponents | known | **Theorem 2(a)**. Not found in the literature | **closes** in the symmetry class |
| same, near (−1/3, 2/3, 2/3) | known | **Theorem 2(b)**, uses Proposition 2 of STRONG_REDUCTION (PROJ) | **closes**, weaker support |
| vacuum Gowdy T³, generic | known | known in the project (54) | already known |

- "Continuous metric" includes the class "continuous metric and locally square-integrable Christoffel symbols": each extension of the second class is an extension of the first. For all cases of the table Theorem 3 also gives the second class by a separate argument, without rigidity.
- **Nothing here concerns generic vacuum data in 3+1 dimensions, or the expanding direction.**

**Implication:** the known stability theorems for quiescent big bangs give the continuous form of strong censorship at the singularity, on open sets, for the complete sub-critical range. **Verdict: good for the scalar and high-dimensional cases; neutral for the conjecture in 3+1 vacuum.**

---

## 1. Prior work

### 1.1 What the stability papers state (CITED)
- [FRS] Theorem 6.1: "The spacetime is past-inextendible as a C² Lorentzian manifold." After it: "C²-inextendibility is a direct consequence of the curvature-blowup."
- [GPR] Theorem 12: "so that (M, g) is C² past inextendible. Moreover, every past directed causal geodesic in M is incomplete and K_g blows up along every past inextendible causal curve."
- [FR] Theorem 11: the same sentence.
- Dong, arXiv:2601.06957, Theorem 5.2(4), polarized U(1): "The spacetime (M_{0,t₀}, g) is C²-inextendible at t = 0."
- Beyer–Oliynyk–Zheng 2502.09210, Zheng 2601.21677, Franco-Grisales 2604.02104, Urban 2412.03396: C² only.

I searched the full text of these papers for "inextend", "extendib", "C⁰" and "censorship". None states a result for continuous metrics. [FRS] Section 1.3 mentions the C⁰ form only for black holes.

### 1.2 Results for continuous metrics near Kasner-like singularities

| work | statement | why it does not give Theorems 1, 2 |
|---|---|---|
| Miethke 2408.05257 | exact Kasner with a negative exponent | homogeneous |
| Li, hexagon:2612.05769v1, Theorem 10.3 | "Under any C¹ isometric embedding into a spacetime of the same dimension with continuous Lorentzian metric, no past inextendible causal curve of Theorem A has an accumulation point at its singular end." Local hypotheses: an integrable speed bound and smooth rescaled convergence "to a Kasner metric with distinct exponents" | constructed oscillating 3+1 vacuum solutions, not an open set. **Closest method**: his local hypotheses hold in Theorem 2(a). He does not state this application |
| hexagon:2612.08052v1, Theorem 1.6 | collars with τ^{α_i+α_j}A_ij, α₁ < 0, log-Lipschitz coefficients; [FL] solutions | needs a negative exponent and convergent coordinate coefficients; no Cauchy data |
| truth-mines pull request 1727 (GitHub) | particle-horizon collars, class C⁰∩W^{1,1} | needs a weak derivative; no Cauchy data |
| Gunara 2609.11979v2 | homogeneous solutions; flat stiff-scalar cosmology. It says of its criteria: "Neither proves continuous inextendibility for general anisotropic all-positive Kasner-scalar asymptotics." | states as unproved a case that Theorem 1 contains |
| Chruściel–Klinger 1801.06037 | in "globally expanding" singularities the boundary of a continuous past extension is null at points of differentiability | does not exclude null boundaries |
| Sbierski 2312.07443, Ling 2404.08257, Le 2507.23097 and 2508.03263, Graf–van den Beld-Serrano 2409.13799 | FLRW and related | exact or symmetric metrics |
| astra 45, 46, 48.5–48.6 | scalar S³ near one solution; vacuum T¹⁰ near one Kasner solution with multiplicities 3 and 7 | special backgrounds. The S³ result has a review, 48.6 has none |

### 1.3 Search record
arXiv listings, sorted by date: "inextendibility", "strong cosmic censorship", "Kasner" (100 entries each; I read the titles since 2024). Hexagon: catalog pages gave no readable list; two papers opened. Zenodo: three queries. GitHub: code, issues, pull requests, repositories. General web: eight queries with the exact statement. **SEARCH: no source states Theorem 1, 2 or 3.** Limits: MathSciNet and zbMATH were not searched, and preprints of the last days can be missed.

---

## 2. Vacuum in 3+1 dimensions without symmetry

**There is no open set.** CITED:
- [FRS] 1.5.2: in 1+3 vacuum "the condition (1.8) is violated by all Kasner solutions". (1.10): max{q_I+q_J−q_B} ≥ 1−2 min q_B > 1.
- [FRS] Section 1.5.1: in vacuum the condition is possible for D ≥ 10, "while for D ≤ 9, (1.8) is algebraically impossible".
- [GPR] Remark 19: for n = 3 the condition is equivalent to σ_p/2 < p̄_I < 1−σ_p for all I. So all exponents are positive. Vacuum 3+1 excludes this.
- Petersen 2609.20809, abstract: quiescent 4-dimensional vacuum big bangs "are expected to be highly unstable"; the paper describes the linear instability "without symmetry assumptions".
- [FL] abstract: the 3+1 vacuum solutions without symmetry "are expected to be highly non-generic". Athanasiou–Fournodavlos 2412.16630 localizes this construction. Li (1.2) constructs families. None is an open set of data.
- [FRS] Section 1: "the results of Dafermos–Luk provide the only known open sets of solutions to the Einstein-vacuum equations in 1+3 dimensions without symmetry for which the precise nature of geodesic incompleteness has been understood." These are Kerr interiors, where continuous extensions exist. My searches for 2024–2026 found nothing later.

---

## 3. Definitions and inputs

**Extension.** (M,g) smooth, connected, time oriented, dimension n+1 ≥ 4. An extension is a smooth isometric embedding ι onto a proper open subset of a connected Hausdorff smooth manifold M̃ of the same dimension with a continuous Lorentzian metric g̃. No equation, symmetry, causality, or time orientation is assumed for M̃. An **exit** in the past direction is a smooth timelike curve c:[0,1]→M̃, past directed on [0,1), c([0,1)) ⊂ ι(M), c(1) ∉ ι(M). *Past C⁰-inextendible* means that no extension has a past exit. ([GLS] Lemma 3.2: each extension has a past or a future exit.)

**Input [FR] Theorem 19 (CITED).** The variables are N, e_I^i, ω^I_i, γ_IJK, k_IJ, φ in the constant mean curvature foliation tr k = 1/t with zero shift and a Fermi–Walker frame. *Basic supremum assumptions* ([FR] Definition 17), for t ≤ t₀:
- (25a) t^{1−3ε}(‖e‖_{C¹}+‖ω‖_{C¹}) + t^{1−2ε}(‖γ‖_{C¹}+‖e⃗φ‖_{C¹}) ≤ C;
- (25b) t‖k‖_{C¹}+t‖e₀φ‖_{C¹} ≤ C; (25c) ‖N−1‖_{C²} ≤ Ct^ε;
- (26) t²‖t^{−2}−k_IJk_IJ−(e₀φ)²‖_{C¹} ≤ Ct^{2ε}.

Conclusion, "for every ℓ ∈ ℕ₀":
- (27a) t^{1−2ε}(‖e‖_{C^ℓ}+‖ω‖_{C^ℓ}) + t^{1−ε}(‖γ‖_{C^ℓ}+‖e⃗φ‖_{C^ℓ}) ≤ C_ℓ;
- (27b) t‖k‖_{C^ℓ}+t‖e₀φ‖_{C^ℓ} ≤ C_ℓ; (27c) t^{1−3ε}‖e⃗N‖_{C^ℓ}+t^{−ε/2}‖N−1‖_{C^ℓ} ≤ C_ℓ;
- (28) ‖tk_IJ−K̊_IJ‖_{C^ℓ} ≤ C_ℓt^{ε/4}, ‖te₀φ−Ψ̊‖_{C^ℓ}+‖φ−Ψ̊ ln t−Φ̊‖_{C^ℓ} ≤ C_ℓt^{ε/4}, with K̊, Ψ̊, Φ̊ smooth.

[FR] Remark 20: "The eigenvalues of the expansion normalised Weingarten map are not assumed to be distinct in this theorem." The theorem has no sub-criticality hypothesis and no lower bound on φ. It includes φ ≡ 0, V ≡ 0, and n = 3. This matters for Theorem 2.

**Where the hypotheses are proved, line by line**

| solutions | source of (25), (26) | condition on exponents |
|---|---|---|
| (A) [GPR] Theorem 12: closed Σ, n ≥ 3, σ_p-admissible CMC data, distinct eigenvalues, mean curvature > ζ₁, admissible V ≥ 0 | [FR], proof of Theorem 11: "(25) with ε = σ is an immediate consequence of [33, (110)] and [33, Lemma 100] … The estimate (26) is an immediate consequence of [33, (147)] … the conclusions of Theorem 19 hold." | p̊_I+p̊_J−p̊_K < 1 for I ≠ J (GPR (15)) |
| (B) [GPR] Theorem 33: neighborhoods of quiescent model solutions, repeated exponents allowed; contains the case without symmetry of [FRS] Theorem 1.6 (GPR Example 35) | [FR] Remark 15: "the first part of the proof of Theorem 11, which simply consists of an application of Theorem 19, still applies." | same (GPR Theorem 33 and Theorem 12) |
| (C) [FRS] Theorem 6.6: polarized U(1), Σ = T³, vacuum, background any Kasner with max q̃_I < 1 | checked here, below | none; q̊ close to q̃ |

*Check for (C).* [FRS] (6.3a), valid by Theorem 6.6, with N₀ ≥ 1 and max|q̃_I|+2σ < q < 1−2σ. The background frame is e = t^{−q̃_I}∂_I.
- ‖e‖, ‖ω‖, ‖γ‖ ≤ Ct^{−q} in W^{N₀,∞}. So (25a) holds if 3ε ≤ 1−q.
- t‖k‖ ≤ C in W^{N₀+1,∞}: (25b). t^{−σ}‖n−1‖_{W^{N₀+1,∞}} ≤ C, N₀+1 ≥ 2: (25c) if ε ≤ σ.
- (6.4a): ‖tk_IJ−κ^∞_IJ‖_{W^{N₀+1,∞}} ≤ Cα̊t^σ, and by (6.7) κ^∞_IJκ^∞_IJ = 1. So (26) holds if 2ε ≤ σ.
- The equations are the same: [FR] 1.4 describes its system as a "slight reformulation" of the equations "introduced in [22]", that is [FRS]. The sign of k is opposite. Smooth data give smooth solutions. ∎

---

## 4. Rescaled limits

> **Lemma 1 (PROVED, given [FR] Theorem 19).** *Let (M,g,φ) satisfy (25), (26), V admissible or 0. Let P_j = (T_j,x_j), T_j → 0, x_j → x_∞. There are r₀ > 0 and orthonormal frames at P_j with first vector −e₀ (toward the singularity) such that E_j(y) = exp_{P_j}(T_jy) is defined on |y| < r₀ and is a local diffeomorphism. The metrics h_j = T_j^{−2}E_j^\*g are bounded in each C^m, and |h_j−η| ≤ 1/100. After a subsequence h_j → h_∞ in each C^m. h_∞ is the metric of the Kasner solution K(p̊), p̊ = eigenvalues of K̊(x_∞), in normal coordinates at time 1.*

E_j is not claimed to be injective. Section 5 does not need this.

*Proof.* Use G = T^{−2}g and the G-orthonormal frame E_a = Te_a, on T/2 ≤ t ≤ 2T. Let 𝒞 be the set of families of functions with spatial C^ℓ norms bounded uniformly in T, for every ℓ.
1. *Connection.* The coefficients are Tγ, Tk_IJ, and TE-components of e_I(ln N) (from ∇_{e₀}e_I = e_I(ln N)e₀). By (27), Tγ = O(T^ε), Te_I(ln N) = O(T^{3ε}), Tk ∈ 𝒞, all in every C^ℓ. For f ∈ 𝒞: E_If = Te_I^i∂_if = O(T^{2ε}) in every C^ℓ. So E_I maps 𝒞 to 𝒞.
2. *Curvature.* F_a = E_aφ ∈ 𝒞. By Gauss and Codazzi all components of Riem_G with at most one time index are in 𝒞. The components R_{0I0J} follow from the field equation Ric = dφ⊗dφ+(2/(n−1))(V∘φ)g. The term T²V(φ) and its derivatives are O(T^{2σ_V}) up to a constant, because |φ| ≤ |ln t|+C.
3. *Derivatives.* Claim: all frame components of ∇^mRiem_G and ∇^mF are in 𝒞. Induct on m, and for fixed m on the number of time slots of the derivative.
 - A spatial derivative slot can be commuted to the outside. The Ricci identity gives products of terms of lower order. Then E_I maps 𝒞 to 𝒞, and the connection coefficients in direction E_I are in 𝒞.
 - If all derivative slots are time slots, use the innermost one. For a spatial pair I,J: ∇₀R_{IJcd} = −∇_IR_{J0cd}−∇_JR_{0Icd}. For a pair 0,I: the contracted identity ∇^aR_{aIcd} = ∇_cRic_{Id}−∇_dRic_{Ic}. For F: ∇₀F_I = ∇_IF₀, and □φ = V′(φ). Each gives fewer time slots.
 - No time derivative of N is used.
4. *Charts.* t stays in [T/2,2T] on G-geodesics from P of length r₀, because |dt| ≤ C T·(length). Σ is compact. So exp is defined. The Jacobi equation gives d(exp) = Id+O(r₀²) in frames parallel along rays. So E_j is a local diffeomorphism. The bounds of step 3 give C^m bounds of h_j in normal coordinates (differentiate the Jacobi equation in the initial velocity; this is 45.8.3).
5. *Limit.* On the ball the spatial coordinates change by O(T·T^{−1+2ε}) → 0. So Tk_IJ → K̊_IJ(x_∞)/u, u = lim t/T. The fields E_a, pulled back, have bounded covariant derivatives. A subsequence converges uniformly, and the derivatives converge:
 ∇_{E_I}E₀ = u^{−1}K̊_IJE_J, ∇_{E_I}E_J = u^{−1}K̊_IJE₀, ∇_{E₀}E_a = 0, E₀u = 1, E_Iu = 0.
 So the limit fields are smooth. Rotate to K̊ = diag(p̊). The fields E₀ and u^{p̊_I}E_I commute. In their coordinates h_∞ = −du²+Σu^{2p̊_I}(dx^I)². ∎

If Σ has no global frame, [GPR] and [FR] pass to a finite cover. Lemma 1 stays valid, because a covering map is a local isometry.

---

## 5. The exclusion criterion

> **Proposition A (PROVED).** *Let c be an exit in an extension of (M,g), and P_j ∈ c, P_j → c(1). Let T_j > 0 and let E_j be maps as in Lemma 1: local diffeomorphisms on |y| < r₀ with E_j(y) = exp_{P_j}(T_jy) in a frame with first vector in the direction of the exit, h_j bounded in C⁵, |h_j−η| ≤ 1/100, h_j → h_∞ in C². Then there are a unit vector n ⊥ e₀ and 0 ≤ b ≤ 1 with, at y = 0 and L = e₀+bn:*
> - *(i) Ric_{h_∞}(L,L) = 0, and R_{h_∞}(L,E,L,E) = 0 for every spatial E ⊥ n;*
> - *(ii) if b < 1, then Riem_{h_∞}(0) = 0;*
> - *(iii) if b = 1, then R_{h_∞}(L,E,L,E) = 0 for all E ⊥ L along a segment of the null geodesic y = rL, r ≥ 0.*

This is astra 48 and 49 with three changes: E_j can be non-injective, dimension is general, and (iii) has a shorter proof. Both sources have one review (REVIEW_ASTRA_GOWDY 2.2, 2.3).

*Proof.* C depends only on n, r₀ and the C⁵ bound. δ is small, fixed, 200δ < r₀. "Future" = direction of the exit.

**Step 1. The curve reaches normal time δ.** Lift c from P_j through E_j, starting at y = 0. The lift is timelike for h_j, so y⁰ increases and |y⃗| ≤ 1.1y⁰. Suppose that it does not reach y⁰ = δ. It is Lipschitz as a function of y⁰ and stays in a compact set, so it has a limit y\*. If the lift ends at a parameter s < 1, it can be continued. So s = 1, and c(1) = ι(E_j(y\*)) ∈ ι(M). Contradiction. Let y_j be the lift point with y⁰ = δ, and q_j ∈ c its image. In normal coordinates y_j is in the open η-future cone of 0 (Gauss lemma). Write y_j = ℓ_jU_j, η(U_j,U_j) = −1, U_j = U_j⁰(e₀+b_jn_j), b_j < 1, ℓ_jU_j⁰ = δ.

**Step 2. A boosted chart, with bounds that do not depend on the boost.** Let B_j be the pure boost with B_je₀ = U_j, ‖B_j‖ ≤ 2U_j⁰. Put y = ℓ_jB_jx and G_j = ℓ_j^{−2}(ℓ_jB_j)^\*h_j on |x| ≤ 100. *Claim:* ‖G_j−η‖_{C³} ≤ Cδ².
- Let H = h_j−η. In normal coordinates H_y(y,·) = 0. If A is a covector field with A_y(y) = 0, differentiation gives A_{ty}(W) = −t(D_WA)_{ty}(y), so
 A_y(W) = ∫₀¹ t[(D_yA)_{ty}(W)−(D_WA)_{ty}(y)]dt.
- Apply this to the first slot: H_y(W,Z) = C_y(y,W;Z), C_y(a,b;Z) = ∫₀¹t[(D_aH)_{ty}(b,Z)−(D_bH)_{ty}(a,Z)]dt, antisymmetric in a,b. From H_z(b,z) = 0: (D_aH)_{ty}(b,y) = −H_{ty}(a,b)/t, symmetric. So C_y(a,b;y) = 0. Apply the formula to the slot Z.
- Result: H_y(W,Z) = Q_y(y∧W, y∧Z), Q bounded in C³ by the C⁵ bound.
- (G_j−η)_x(W,Z) = H_y(B_jW,B_jZ), and y∧B_jW = ℓ_j∧²B_j(x∧W). The norm of ∧²B_j is at most 2U_j⁰ and not its square (Lean `IsBoost.bivSq_le`). So |y∧B_jW| ≤ 2δ|x||W|. Each x-derivative of Q costs a factor ≤ 2δ. ∎(claim)

After a subsequence b_j → b, n_j → n, G_j → G_\* in C² on |x| ≤ 90. For small δ any two points of |x| ≤ 6 that are timelike related are joined by one G_j-geodesic in |x| < 50, and it is the longest timelike curve between them there (Gauss lemma). Let d_G be its length. A curve with the same length is this geodesic. In G_j-coordinates 0 is still a normal center: d_{G_j}(0,x) = √(−η(x,x)).

**Step 3. The extension chart.** Take a chart of M̃ at c(1) with g̃ = η at c(1), and c on the time axis. Let P_j, q_j have time coordinates a_j and a_j+d_j; d_j → 0. Rescaled coordinates z = (point−a_je₀)/d_j. Put g̃_j = d_j^{−2}g̃. Then g̃_j → η uniformly on |z| ≤ 20. Ψ_j = z∘ι∘E_j∘(ℓ_jB_j) is a local diffeomorphism where defined, Ψ_j(0) = 0, and e₀ is over e₀. Ψ_j^\*g̃_j = λ_j^{−2}G_j, λ_j = d_j/(ℓ_jT_j).

*Lifting.* Let 𝒟 be the open Minkowski diamond between 0 and e₀. Let σ be a chain of straight, strictly timelike segments in the closure of 𝒟 from 0 to e₀, with interior vertices in 𝒟. For large j, σ has a lift through Ψ_j from 0 to e₀ in |x| < 4.
 The axis has such a lift (Step 1). Deform the axis linearly to σ. All curves σ_τ are g̃_j-timelike for large j. The set of τ with such a lift is open, because Ψ_j is a local diffeomorphism and the fibre over e₀ is discrete. It is closed: the lifts are G_j-timelike from 0 to e₀, so they stay in |x| ≤ 2 and are equi-Lipschitz for fixed j. A limit of lifts is a lift. This also proves σ ⊂ ι(M). ∎

*The map F_j.* For a ∈ 𝒟 let F_j(a) be the lift of a in the lift of the chain 0,a,e₀. For a ≪ b in 𝒟 the lift of 0,a,b,e₀ goes through F_j(a) and F_j(b): move b to a point of the segment [a,e₀] through timelike chains. The lift of a changes continuously in a discrete fibre, so it is constant. The same holds for b. So **no injectivity of E_j is needed**.

*Lengths.* Let a ≪ b in 𝒟∪{0,e₀}, |b−a| = √(−η(b−a,b−a)).
 (≥) The lifted segment has G_j-length λ_j(1+o(1))|b−a|. So d_{G_j}(F_j(a),F_j(b)) ≥ λ_j(1+o(1))|b−a|.
 (≤) Deform the lifted segment β to the geodesic: go along the geodesic from F_j(a) to β(τ), then along β. All these curves are timelike with fixed ends. Their images under ι stay in |z| < 10: the set of such τ is open. It is closed, because a g̃_j-timelike curve from a to b in |z| < 10 has increasing z⁰ and slope ≤ 1.1, so it stays in |z| ≤ 3. The length integrand in z is at most √(1+o(1)−|v|²), v = slope. By concavity the length is at most |b−a|+o(1). So d_{G_j}(F_j(a),F_j(b)) ≤ λ_j(|b−a|+o(1)).
 For a = 0, b = e₀ the left side is 1. So λ_j → 1. After a diagonal subsequence F_j(a) → F(a) for all rational a ∈ 𝒟, F(0) = 0, F(e₀) = e₀, and
 **d_{G_\*}(F(a),F(b)) = |b−a| for all rational a ≪ b.** (1)

**Step 4. G_\* is flat.** For rational 0 < r < 1, (1) for 0, ra, a is equality in the reverse triangle inequality. So F(ra) is on the radial segment to F(a), and F(ra) = rF(a). Put ra, rb into (1), divide by r, let r → 0. As G_\* = η+O(|x|²) at 0, η(F(b)−F(a),F(b)−F(a)) = η(b−a,b−a). A map on a dense subset of 𝒟 that preserves the length of each point and of each timelike difference is the restriction of one Lorentz map A (Lean `lorentz_of_dense`). Ae₀ = e₀. Now (1) for b = a+rW, r → 0, gives (G_\*)_{Aa}(AW,AW) = η(W,W) for timelike W. So G_\* = η on A𝒟. So Riem(G_\*) = 0 at 0 (continuity) and at re₀, 0 < r < 1.

**Step 5. Return to h_j.** B_je₀ = U_j and B_jE = E for spatial E ⊥ n_j. At x = re₀, that is y = rδ(e₀+b_jn_j):
 R_{G_j}(e₀,E,e₀,E) = ℓ_j²R_{h_j}(U_j,E,U_j,E) = δ²R_{h_j}(L_j,E,L_j,E), and Ric_{G_j}(e₀,e₀) = δ²Ric_{h_j}(L_j,L_j), L_j = e₀+b_jn_j. (2)
 The left sides tend to 0, for r = 0 and for 0 < r < 1. δ is fixed. Take E_j ⊥ n_j, E_j → E. This gives (i). It also gives, for b = 1, R_{h_∞}(L,E,L,E) = 0 at y = rδL for constant spatial E ⊥ n. By the Gauss lemma h_∞(L,E) = η(L,E) = 0 and h_∞(L,L) = 0 there. So L and these E span L^⊥. This is (iii). If b < 1, B_j and ℓ_j converge to invertible limits, so Riem_{h_∞}(0) = 0. ∎

---

## 6. Which Kasner limits are excluded

K(p): −du²+Σu^{2p_I}(dx^I)², Σp_I = 1, Σp_I² = 1−Ψ². At u = 1, with D = diag(p) and spatial v,w:
 R(v,w,v,w) = D(v,v)D(w,w)−D(v,w)², R(∂_u,w,∂_u,w) = D(w,w)−|Dw|², mixed components 0, Ric = Ψ²du².

> **Lemma 2 (PROVED).** *The limit K(p) contradicts Proposition A in each of these cases:*
> - *(a) Ψ ≠ 0, any n;*
> - *(b) Ψ = 0, n ≥ 3, and p_I+p_J−p_K < 1 for all I,J,K with I ≠ J;*
> - *(c) Ψ = 0, n = 3, p₁,p₂,p₃ distinct.*

*Proof.*
**(a)** Ric(L,L) = Ψ² > 0, against (i).

**(c)** Riem ≠ 0: the numbers p_I(1−p_I) are distinct, so not all are zero. So b = 1. (iii) contradicts Lean `kasner_no_tidal_free_null_segment`: for distinct exponents "on no segment of a null geodesic with nonzero tangent L does R(L,E,L,E) = 0 hold for all E ⊥ L" (paper proof: 49.2).

**(b)** *Curvature is not zero.* Riem = 0 requires p_I ∈ {0,1} for all I, so p = (1,0,…,0). Then p₁+p₂−p₃ = 1. This is excluded. So b = 1. Let q = D(n,n). For E ⊥ n:
 0 = R(L,E,L,E) = (1+q)D(E,E)−|DE|²−D(n,E)².
 So the diagonal matrix 𝓜 = λD−D², λ = 1+q, restricted to the hyperplane n^⊥, equals the square of one linear form. Its restriction has rank ≤ 1, so 𝓜 has rank ≤ 3. So at least n−3 of the p_I are in {0,λ}.
 *At most one index has p_I = λ ≠ 0.* Suppose p_I = p_J = λ, I ≠ J, and p_K = min p. Then p_K ≤ q, and 1 > 2λ−p_K ≥ 2+2q−q. So q < −1. But q ≥ min p ≥ −1, contradiction. (If λ = 0, the set is {0}.)
 So at most 4 of the p_I are nonzero, m ≤ 4. The nonzero ones satisfy Σp = Σp² = 1 and the same strict inequalities. *This is impossible:*
 - m = 1: p = 1. As n ≥ 3, take p_I = 1, p_J = p_K = 0: the sum is 1. Excluded.
 - m = 2: Σp = Σp² = 1 gives p₁p₂ = 0. Excluded.
 - m = 3, 4: not all are ≥ 0, else each p−p² ≥ 0 with sum 0 gives p ∈ {0,1}. Let p₁ ≤ p₂ ≤ …, p₁ = −a < 0.
 - m = 3: p₂+p₃−p₁ = 1+2a > 1. Excluded.
 - m = 4: p₃+p₄−p₁ < 1 = Σp gives p₂ > 2a. From (1+a)²−(1−a²) = 2(p₂p₃+p₂p₄+p₃p₄): p₂p₃+p₂p₄+p₃p₄ = a(1+a). Also 2a < p₂ ≤ (1+a)/3, so a < 1/5. The left side is larger than p₂(1+a−p₂). This is concave in p₂, so it is at least the smaller of its values at 2a and (1+a)/3. These are 2a(1−a) > a(1+a), as a < 1/3, and 2(1+a)²/9 > a(1+a), as a < 2/7. Contradiction. ∎

*Remarks.* The argument for m = 3, 4 also shows again that vacuum n = 3, 4 is never sub-critical. *Numerical check* (Section 9): for 25 random sub-critical vacuum exponent sets in each of n = 10, 11, 12, the smallest norm of the tidal form on n^⊥ over n and b ∈ {0, 0.5, 0.9, 1} was 0.53. For n = 3 it is 0 (as Lean `pointwise_fails` says), so the segment is necessary in (c).

---

## 7. Theorems

> **Theorem 1 (PROVED, given [GPR] and [FR]).** *Let n ≥ 3, Σ closed, V a non-negative admissible potential (V = 0 allowed). Let I be smooth data for the Einstein–scalar field equations as in [GPR] Theorem 12 or Theorem 33. φ ≡ 0 is allowed: vacuum, with V = 0, nonempty for n ≥ 10. Then the maximal globally hyperbolic development is past C⁰-inextendible. So it is also past inextendible in the class of continuous metrics with locally square-integrable Christoffel symbols.*

*Proof.*
1. *Each past exit runs to t = 0.* c is past inextendible in M: a limit in M would be c(1) by the Hausdorff property. The slices are Cauchy hypersurfaces, and J^−(ι(Σ)) = (0,t₀]×Σ ("CMC foliation" in [GPR] Theorem 12). So c crosses every slice, and t → 0.
2. *The position converges.* On a causal curve |dx/dt| ≤ N|e| ≤ Ct^{−1+2ε} by (27a), integrable. So x → x_∞ ∈ Σ. This holds for every exit and every x_∞. No boundary point is omitted.
3. *Limit.* Lemma 1 applies to points P_j ∈ c. The limit is K(p̊(x_∞)), with Σp̊² = 1−Ψ̊(x_∞)², and p̊_I+p̊_J−p̊_K < 1 for I ≠ J.
4. If Ψ̊(x_∞) ≠ 0, Lemma 2(a) contradicts Proposition A. If Ψ̊(x_∞) = 0, Lemma 2(b) does. ∎

> **Corollary 1 (open sets without symmetry and without a condition on the mean curvature).** *Let V = 0 and let I be as in Theorem 1. All smooth data on Σ sufficiently close to I in a suitable C^m norm, solving the constraints, have past C⁰-inextendible developments. In particular this holds for data near each Kasner(–scalar) solution on T^n with p_I+p_J−p_K < 1: in 3+1 dimensions with scalar field for all p_I > 0, and in vacuum for n ≥ 10.*

*Proof.* By Cauchy stability the nearby development contains a slab close to the given one. The linearized mean curvature of graphs over the slice is Δ−(|k|²+Ric(ν,ν)), and |k|²+Ric(ν,ν) = |k|²+φ₁² > 0, because tr k > 0. So it is an isomorphism, and the implicit function theorem gives a slice with mean curvature θ̄ and nearby data. (For near-Kasner data this is [FRS] Remark 1.5. For tori and S³ the details are in 45.4.) The slice is compact and spacelike, so it is Cauchy. The hypotheses of [GPR] Theorems 12 and 33 are open conditions. ∎

> **Theorem 2.** *Let g̃ be a 3+1 vacuum Kasner metric on (0,∞)×T³ with max q̃_I < 1, and take smooth polarized U(1)-symmetric vacuum data close to it, as in [FRS] Theorem 6.6.*
> - *(a) (PROVED, given [FRS], [FR]) If the q̃_I are distinct, the development is past C⁰-inextendible. The extension need not be symmetric.*
> - *(b) (given in addition Proposition 2 of STRONG_REDUCTION, PROJ) The same holds if q̃ is a permutation of (−1/3, 2/3, 2/3).*
> *The set of data is open in the set of polarized U(1)-symmetric data, not in the set of all vacuum data.*

*Proof of (a).* Steps 1 to 3 of Theorem 1 hold, by the check (C) in Section 3. [FRS] (6.6): |p̊_I−q̃_I| ≤ Cα̊. So the p̊_I(x_∞) are distinct for small α̊. Lemma 2(c). ∎

*Proof of (b).* At x_∞ the p̊_I are distinct, and (a) applies, or p̊(x_∞) = (−1/3, 2/3, 2/3) up to order. (Two equal exponents close to these are exactly these.) In the second case use Corollary 3 of STRONG_REDUCTION in the form of REVIEW_STRONG 2.2, 2.3: "excludes all nonflat Kasner limits" along points of the exit curve. Its hypothesis is stronger than that of Proposition A: *embedded* spacelike pieces of fixed rescaled size, bounded in C². Bounds: Lemma 1. *Embedding:*
- The metric on a slice is h₂+g₃₃(dx³)² on a surface times a circle, e₃ = g₃₃^{−1/2}∂₃. The circle has rescaled length ~√g₃₃/T → ∞, because p̊₃ < 1.
- On a fixed coordinate disk U of the surface take h₂/T² with frame E₁, E₂. The distance from x_j to ∂U is ≥ cT^{−2ε} → ∞. Its connection form and curvature are O(T^ε) by (27a).
- Suppose that the injectivity radius at x_j is < R on a subsequence. There are no conjugate points at this distance. So there is a simple geodesic loop of length ≤ 2R with one corner. It bounds a disk in U, on which the frame is defined. The rotation of the tangent relative to the frame is O(RT^ε) along the loop, plus a corner angle ≤ π in absolute value. The total must be ±2π. Contradiction.
- So balls of each fixed rescaled radius R are embedded. The slices are Cauchy, so the pieces are achronal. ∎

> **Theorem 3 (PROVED, given [FR]; no rigidity).** *In all cases (A), (B), (C), including (−1/3, 2/3, 2/3), there is no extension with a past exit, continuous metric, and Christoffel symbols of g in L¹_loc up to the boundary in charts of M̃.*

*Proof.* This is criterion 45.1 (PROJ; REVIEW_ASTRA_S3 row 8: "Holds as written"): it suffices that Vol(Σ_t) ≤ Ct and limsup t·B(t) < 1, B = max N(‖k‖_op+|∇ln N|).
- ∂_t ln√det h_t = N/t = 1/t+O(t^{−1+ε/2}), so Vol(Σ_t) ≤ Ct.
- t|∇ln N| ≤ Ct^{3ε} by (27c), and t‖k‖_op → max|p̊_I| uniformly.
- max|p̊_I| < 1: p̊_I < 1 in (A), (B) (take K = J in the inequality) and in (C) by (6.6). |p̊_I| = 1 with Σp̊² ≤ 1 leaves only ±1 and zeros, against Σp̊ = 1 and p̊_I < 1. Σ is compact. ∎

Theorem 3 is weaker than Theorems 1 and 2 as a statement, and it is an independent check for the L²-connection class. For Theorem 2(b) it removes the dependence on Proposition 2 in that class.

---

## 8. What this gives for the conjecture

| case | line |
|---|---|
| 3+1 vacuum, no symmetry | **does not close.** No open set with Kasner-like asymptotics is known. Kasner is linearly unstable (Petersen) |
| vacuum, n ≥ 10, no symmetry | **closes** the statement "an open set of data, continuous metric, singular direction". Not the conjecture as posed (dimension 4) |
| 3+1 scalar field, no symmetry | **closes** the same statement. Not vacuum |
| 3+1 vacuum, polarized U(1) | **closes** it for an open set in the symmetry class. The class is nongeneric in all vacuum data |
| C² form in all these cases | **already known** ([FRS], [GPR], [FR]) |

- *Only open sets near sub-critical solutions.* No density or genericity statement follows.
- *Only the singular direction.* In the expanding direction [GLS] Theorem 3.6 would exclude a future boundary if the development is future timelike geodesically complete. The theorems used here do not give completeness. So "past inextendible" cannot be replaced by "inextendible".
- *New compared with the project:* all sub-critical exponents instead of two examples; variable exponents; general closed Σ; polarized U(1); one criterion instead of a volume argument for scalar and a rigidity argument for vacuum. The hard part, stability up to the singularity, is in the cited papers.
- *No priority claim.* The mechanism overlaps with Li (Theorem 10.3). For (a) of Theorem 2 his local statement appears to be sufficient.

---

## 9. Three places where an error is most likely

1. **Non-injective rescaled charts (Lemma 1, Proposition A Step 3).** The known bounds e, ω = O(t^{−1+2ε}) do not show that the ball of rescaled size 1 is embedded. 45.8 and 48.5 needed 1−2p_max+p_min > 0, or equal exponents. This can fail in the sub-critical range: p = (0.05, 0.05, 0.9) gives −0.75. *Check:* each use of injectivity in 48.3 was replaced by lifting of homotopies with fixed ends. The points used are Step 1 (continuation of the lift), openness and closedness of the lifting set, and independence of F_j(a) from the chain. *Remaining doubt:* none found; a second reader should check the closedness argument.
2. **Uniformity in the boost (Step 2).** A bound with ‖B‖² for each bivector would give an error (U⁰)²δ², without control. *Check:* the identity H = Q(y∧·,y∧·) was derived again above, including the symmetry that permits the second application. ∧²B has norm ≤ 2U⁰ (Lean). It needs h_j in C⁵, and Lemma 1 gives every C^m.
3. **Use of [FR] Theorem 19 outside the setting of its main theorem (cases B and C), and Lemma 2(b).** *Check:* the hypotheses (25), (26) were compared with [FRS] (6.3a), (6.4a), (6.7) line by line. The theorem states no sub-criticality and no distinctness. For case (B) the source is a remark of the authors. I did not re-prove Theorem 19. Lemma 2(b) was checked by a random numerical search (75 exponent sets, four values of b, four starts each; script not kept in the repository).

**Dependence.** Theorem 1 rests on two texts: [GPR] and [FR] (preprint, v2). Without [FR], the finite-order bounds of [GPR] Theorem 90 with k₀ large would be sufficient for Lemma 1 (C⁵ bounds need finitely many derivatives). I did not write this version. Lean covers `lorentz_of_dense`, `IsBoost.bivSq_le`, and Lemma 2(c); it does not cover Lemma 1, Steps 1 to 3 and 5, or Lemma 2(b).

**Next steps:** an independent referee for Sections 4 to 6; Lemma 2(b) in Lean (finite algebra).

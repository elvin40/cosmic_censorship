# Cases of strong cosmic censorship that can be stated as complete theorems (2026-12-31)

One author (AI), one session, no second reader. Script: `scc_cases/check.py`, `check.log`.
**PROVED** = argument here, not refereed, given the inputs that the statement names. **CITED** = text opened and compared. **PROJ** = project file, its level in the ledger. **OUTLINE** = steps named and not written. **SEARCH** = result of a search, not priority.
[K] = KASNER_SCC with REVIEW_KASNER_SCC. [G] = astra ROUND5_GOWDY with REVIEW_ASTRA_GOWDY. [S3] = astra 45, 46 with REVIEW_ASTRA_S3. [SR] = STRONG_REDUCTION. [FT] = FRAME_TRANSLATION, [RF] its review.
[GPR] arXiv:2309.11370. [FR] 2602.02373. [FRS] 2012.05888. [FU] = Fajman–Urban 2211.08052. [Inv] = Ringström, Invent. Math. 173 (2008) 123–208. [GLS] 1704.00353. [CIM] = Chruściel–Isenberg–Moncrief, Class. Quantum Grav. 7 (1990) 1671. [Ann] = Ringström, Ann. of Math. 170 (2009) 1181. [CU3] = Cacciatori–Ursino 2308.00080v4 (T³). [CUS] = Cacciatori–Ursino 2612.31023 (S³). [Hex] = hexagon:2612.08052v1. [KS] = 2104.11857.

**Link to WCC/SCC.** Strong censorship asserts, for generic data, that the maximal development is inextendible in a weak class. Each theorem below is a case of this statement for one class of data. None is the conjecture for generic 3+1 vacuum data without symmetry. Weak censorship is not touched.

## 0. Result

| task | line |
|---|---|
| 1. Expanding direction | **Closes** for four families of open sets without symmetry (Theorems 1 to 3). **Does not close** on T³ near Kasner with a massless scalar field, for vacuum with n ≥ 10 and Λ = 0, and for polarized U(1) vacuum. In these three cases no published theorem on the future was found |
| 1, S³ | **Already closed** in [S3]: both ends are singular, and both are covered |
| 2. Open to generic | **Closes** for polarized vacuum Gowdy on T³: open dense set, both directions, continuous metric (Theorem 5). The C² form is known (1990). S³ and S²×S¹ polarized: outline |
| 3. Kerr | **Does not close.** The admissible-layer condition is not shown to be open. "Nonmeagre" is not easier than "contains an open set" (Section 5) |
| 4. Table | Section 6 |

Also new: **Theorem 4**, a volume criterion for extensions with *continuous* metric. It uses no rigidity of the limit. It gives a second proof of [K] Theorem 1, and it removes Proposition 2 of [SR] from [K] Theorem 2(b).

**Implication:** five classes now have a statement with no direction left open. One of them (polarized Gowdy) is generic in its class and is 3+1 vacuum. **Verdict: good for the classes named, neutral for the conjecture.** Theorems 4 and 5 need a second reader before use.

---

## 1. Prior work

### 1.1 Is the statement already published?

| statement | nearest source | status |
|---|---|---|
| Theorem 1 (FLRW, negative curvature) | [FU] Theorem 1.2 (global stability), abstract: censorship "in the C²-sense" | C² known. C⁰ not found |
| Theorem 2 (homogeneous backgrounds) | [GPR] Theorems on past and future global stability; conclusion C² | C² known. C⁰ not found |
| Theorem 3 (vacuum, Λ > 0, n ≥ 10) | parts: [GPR], [Inv] | not found as a statement |
| Theorem 4 (volume criterion, C⁰) | Le 2507.23097v4 (ratio of volume to distance; extra conditions on C⁰ extensions); GitHub truth-mines pull request 1727 (class C⁰∩W^{1,1}); astra 45.1 (integrable connection) | not found for C⁰ without extra conditions |
| Theorem 5 (polarized Gowdy) | [CIM]: open dense, smooth extensions; [CU3]: C², if the velocity differs from 1 on a dense set; [Hex] Theorem 1.6(1) | see 1.2 |
| homogeneous vacuum on compact Heisenberg quotients, any dimension | Gunara 2609.11979v2, abstract: extendible data "form a closed smooth submanifold of explicit codimension", "all remaining developments and their universal covers are continuously inextendible" | **already published** (preprint): generic, both directions, C⁰, in a finite-dimensional class |

### 1.2 The overlap for polarized Gowdy
[Hex] Theorem 1.6(1) excludes exits at each label with one negative exponent and αᵢ−q < 1, for local collars with log-Lipschitz coefficients. For Gowdy αᵢ−q < 1 is (v±1)² > 0. So at labels with v ≠ ±1 the exclusion follows from [Hex] and the expansions of [CIM]. [Hex] states one explicit polarized Gowdy example, on ℝ³, and no generic statement.
*Labels with v = ±1 are not covered.* They occur for an open set of data, because v can cross 1 transversally. Theorem 5 treats them.
[CU3] and [CUS] use the volume of a collar and an endpoint map for C² extensions. Section 4.3 uses the same endpoint map. The bound for t in terms of depth there needs bounded curvature. Here Theorem 4 replaces it.

### 1.3 The expanding direction, what is published
- [FU], Section 1: apart from Speck's S³ result, theirs "is the only open set of initial data for cosmological spacetimes (i.e., without symmetry assumptions) with Λ = 0 and in absence of accelerated expansion for which the global (future and past) dynamics are now fully understood". So T³ near Kasner was open for these authors (arXiv source of June 2025). My searches found nothing later for T³ and a massless field.
- Bernhardt 2508.15303 (abstract page): future stability on T³ for an exponential potential, a = t^p, p ∈ (2/3, 1). This is not the massless case.
- Ringström, Comm. Math. Phys. 334 (2015) 1299, title: "Instability of spatially homogeneous solutions in the class of T²-symmetric solutions to Einstein's vacuum equations". I read only the title and secondary descriptions. It indicates that closeness to Kasner is not kept in the expanding direction. It does not decide completeness.
- Gunara 2609.11979v2: future completeness for homogeneous data only.
- Dafermos–Rendall, "Inextendibility of expanding cosmological models with symmetry", gr-qc/0509106 (title and the description in [Ann], Section 1): for Gowdy the future statement "can also be achieved by another argument" that "does not prove future causal geodesic completeness", in the C² setting. I did not check whether it extends to one Killing field or to continuous metrics. It is a possible route for the polarized U(1) row of 3.4.

### 1.4 Search record
arXiv listings by date: "inextendibility" (35, to 18 Dec 2026), "Gowdy" with "censorship", "inextendible" with "cosmological", "future stability" with "Einstein", "Kasner" with "expanding", "exterior stability". Three further listing queries were refused (code 429). Web: ten queries. Zenodo titles: "Gowdy" (3 records), "inextendib*" (3 records), none relevant to C⁰; "cosmic censorship" refused twice. GitHub: three queries, no result. TeX or PDF opened: [GPR], [FR], [FU], [CUS], [CU3], [KS], 2609.40068, 2302.13804, 2609.11979, [Hex], [CIM], [Inv], [Ann]. *Limits:* MathSciNet, zbMATH not searched. **SEARCH: no source states Theorems 1 to 5 for continuous metrics.**

---

## 2. Definitions and the general step

**Extension.** Smooth isometric embedding onto a proper open subset of a connected Hausdorff manifold of the same dimension with continuous Lorentzian metric ([K] Section 3). *C⁰-inextendible* = no extension. This includes the class "continuous metric, Christoffel symbols in L²_loc".

> **Lemma 0 (both directions; CITED parts).** *Let (M,g) be globally hyperbolic and time oriented. If each time direction is of one of these two kinds, M is C⁰-inextendible: (a) future (past) timelike geodesically complete; (b) no extension has an exit in this direction.*

*Proof.* [GLS] Theorem 3.6: "Let (M,g) be a smooth (at least C²) globally hyperbolic spacetime. Suppose (M_ext,g_ext) is a C⁰-extension of (M,g). If (M,g) is future timelike geodesically complete, then ∂⁺M = ∅." If the extension is not time orientable, pass to the orientation cover (REVIEW_ASTRA_GOWDY 2.5). Each extension has a future or a past exit ([GLS] Lemma 3.2). ∎

---

## 3. Task 1: complete theorems for open sets without symmetry

"Close" always means: in some C^m norm, among all smooth solutions of the constraints on Σ. No constant mean curvature is assumed.

### 3.1 Negative spatial curvature, Λ = 0, massless scalar field

> **Theorem 1 (PROVED, given [FU], [GPR], [FR] or [GPR] with k₀ ≥ 8, [GLS]).** *Let (Σ,γ) be a closed hyperbolic 3-manifold, sectional curvature −1, with smallest positive eigenvalue of −Δ_γ on functions larger than 1. Let g = −dt²+a(t)²γ, φ′ = Ca^{−3}, C ≠ 0, be the FLRW solution. The maximal development of every datum close to the data of this solution on a slice is C⁰-inextendible.*

| hypothesis | source | check |
|---|---|---|
| future | [FU] Theorem 1.2: "is future (causally) complete", if the eigenvalue "is strictly greater than 1/9" | [FU] normalizes Ric[γ] = −(2/9)γ, curvature −1/9. Scaling to −1 multiplies the eigenvalue by 9: larger than 1 |
| the condition is not empty | [FU]: verified numerically for the Weeks manifold and "also verified by the recent result" that they cite | taken from [FU]; I did not open that source |
| past | [GPR], last example: this solution "is then a quiescent model solution", "past globally non-linearly stable starting at any initial hypersurface" | exponents 1/3, so p_I+p_J−p_K = 1/3 < 1. [K] Theorem 1, case (B) |
| field equations | [FU] has 8πT | replace φ by √(8π)φ |
| not CMC | [FU] remark on the CMC slice; [K] Corollary 1 | |k|²+φ₁² > 0 there. The new slice lies in the same maximal development |
| parallelizable | [GPR], [FR] | an orientable closed 3-manifold is parallelizable; else a double cover. An exit lifts to the cover |

Lemma 0 with (a) in the future and (b) in the past. ∎

### 3.2 Homogeneous backgrounds, with or without a potential

> **Theorem 2 (PROVED, given [GPR], [FR], [GLS] and the works that [GPR] cites).** *The maximal development of every datum close to the following backgrounds is C⁰-inextendible.*
> - *(a) S³ and its quotients by subgroups of SU(2), V = 0: every Bianchi type IX solution with nontrivial scalar field. Both ends are singular.*
> - *(b) Compact quotients of the other Bianchi class A groups (T³ included), with a potential V > 0 as in [GPR] (positive lower bound, V → ∞ at ±∞, V′ with simple zeros, growth bounds; for example a positive polynomial of this kind), for the backgrounds in the set 𝒢 of [GPR].*
> - *(c) The same groups, V = V₀e^{−λφ}, λ in the range of [GPR], backgrounds in 𝒢.*

| part | cited statement | use |
|---|---|---|
| (a) | [GPR], example on the degenerate case: "*all* Bianchi type IX solutions to the Einstein-scalar field equations (with a non-trivial scalar field matter content) are globally non-linearly stable" | asymptotic data at both ends, all p̊ > 0, sum 1. So p̊_I+p̊_J−p̊_K < 1. [K] Theorem 1 at each end, after time reversal |
| (b) | [GPR]: "the development is future causally geodesically complete; past causally geodesically incomplete; it has past asymptotics as described in the statement of Theorem 12" | Lemma 0 |
| (c) | the same with "future causally geodesically complete" for exponential potentials | Lemma 0. λ < √2, so V is admissible |

*Non-CMC data:* the linearization is Δ−(|k|²+φ₁²−2V/(n−1)). It is an isomorphism where the last bracket is positive, which [GPR] requires on the background slice. The statement holds for data close to the background data on such a slice, and by finite-time Cauchy stability on every other slice of the background. ∎
- (a) contains the result of [S3], which is the isotropic case. [S3] is a separate proof for that case. **So the S³ case needs no further work in either direction.**
- (b) and (c) contain open sets on T³. The potential supplies the accelerated expansion. The massless case on T³ is not contained.

### 3.3 Vacuum with positive cosmological constant, n ≥ 10

> **Theorem 3 (PROVED, given [GPR], [FR], [Inv], [GLS]).** *Let n ≥ 10, Λ > 0, and let p satisfy Σp_i = Σp_i² = 1 and p_i+p_j−p_k < 1 for i ≠ j. On (0,∞)×T^n let*
> *g = −dτ²+Σa_i²(dx^i)², a_i = sinh(nHτ)^{1/n} tanh(nHτ/2)^{p_i−1/n}, Λ = n(n−1)H²/2.*
> *Every smooth solution of the vacuum constraints with this Λ on T^n that is close to the data of g on a slice has a C⁰-inextendible maximal development.*

*Proof.*
1. g solves Ric = nH²g (checked for n = 10 at three times, residual below 10^{−37}).
2. *Past.* Take V(φ) = Λ+φ². It is non-negative and admissible for every σ_V < 1. Data with φ₀ = φ₁ = 0 stay at φ = 0, since V′(0) = 0. The normalized Weingarten map has entries 1/n+(p_i−1/n)/cosh(nHτ). They converge to p_i at rate τ² ~ θ^{−2}. So g is a quiescent model solution ([GPR] Definition 32). The quantity |k|²−2V(0)/(n−1) = n²H²/sinh²(nHτ) is positive at all τ. [GPR] Theorem 33, then [K] Theorem 1 with V ≠ 0, for the subset φ = 0.
3. *Future.* [Inv] Theorem 2: "V(0) = V₀ > 0, V′(0) = 0 and V″(0) > 0", n ≥ 3; if in a unit coordinate ball ‖h−16H^{−2}δ‖+‖κ−16H^{−1}δ‖+‖φ₀‖+‖φ₁‖ ≤ ε in the stated norms, then "all causal geodesics that start in i{x^{−1}[B_{1/4}(0)]} are future complete". On a late slice use y^i = Ha_ix^i/4. Then h = 16H^{−2}δ exactly, κ−16H^{−1}δ → 0, and unit balls embed because a_i → ∞. Cauchy stability carries nearby data to this slice. Finitely many balls of radius 1/4 cover it.
4. Lemma 0. ∎

*Example:* n = 10, the exponents of astra 45.6, max(p_i+p_j−p_k) = 0.951. This is an open set of **vacuum** data without symmetry, both directions, but with Λ > 0 and in 10+1 dimensions or more.

### 3.4 What does not close, and the missing input

| class | singular direction | missing for the other direction |
|---|---|---|
| T³, massless scalar field, Λ = 0, near sub-critical Kasner | closed ([K] S1) | "Data close to a Kasner–scalar solution on T³ have future timelike geodesically complete developments." Not found. Completeness is needed, not stability |
| T^n, n ≥ 10, vacuum, Λ = 0 | closed ([K] S1) | the same for vacuum |
| T³, vacuum, polarized U(1), Λ = 0, near Kasner | closed ([K] S3; S4 improved in 4.2) | the same in this class. Data with a second Killing field are in 4.3 |
| the same with Λ > 0 | the big bang theorem [FRS] 6.6 is for Λ = 0; no version with Λ was found | the past input; the future is [Inv] |

A weaker statement is sufficient in the first three rows: no future exit in any extension.

---

## 4. Task 2: a criterion without rigidity, and generic data in a class

### 4.1 The volume criterion for continuous metrics

**Setting (E).** A neighborhood of the past end of M is (0,t₀]×Σ, Σ closed of dimension n ≥ 2, slices Σ_t Cauchy, lapse N ≤ 2, unit normal ν, second fundamental form S, acceleration a = ∇ln N, with
1. t·N(‖S‖_op+|a|) ≤ P for t ≤ t₀;
2. for some r₀, C: at each point y with t(y) = T the map E_y = exp_y(T·) is defined on |·| < r₀, is a local diffeomorphism, and T^{−2}E_y^\*g is bounded by C in C⁵ and within 1/100 of η.

> **Theorem 4 (PROVED).** *Assume (E) and Vol(Σ_t) ≤ C′t. If P < 1, no extension with continuous metric has a past exit.*

**Boundary chart** (CITED through astra 45.1: Sbierski, IMRN 2024, Proposition 2.3). At an exit point there is a chart with g̃ close to η, a closed ball D, and a Lipschitz function f with {f(z) < y⁰ < b, z ∈ D} ⊂ ι(M), and the vertical curves end at the graph. By [K] Theorem 1 step 1, t → 0 on each vertical curve, monotonically. By compactness of the base, uniformly for z ∈ D.

*Proof.* Let δ be small and fixed. Constants C do not depend on δ. ϖ(d) is the modulus of continuity of g̃.

**Step 1 (chain on one vertical curve).** Start at y₀ with t(y₀) = t₁ small. Given y_k, T_k = t(y_k), lift the vertical curve below y_k through E_{y_k}. It reaches each normal time ≤ 4δ before it ends ([K] Proposition A, Step 1). Let y_{k+1} be its point at normal time δ, d_k the chart length from y_k to y_{k+1}, U_k the unit vector at y_k with y_{k+1} on the geodesic of U_k, and E_k = −g(ν,U_k).

**Step 2 (the direction changes by a rapidity ≤ Cε, ε = δ²+ϖ(100d_k)).** Use the coordinates of [K] Proposition A: x, boosted by U_k and scaled so that y_{k+1} = e₀, with metric G, ‖G−η‖_{C³} ≤ Cδ² for every boost; and z, the extension chart at y_k scaled by d_k and normalized at y_k, with metric within Cϖ of η. Let F be the lift of the flat diamond between 0 and 3e₀ ([K] Proposition A, Step 3).
- The two length estimates of that step are quantitative. The lifted segment has G-length ≥ λ(1−Cϖ)|b−a|. The concavity bound gives ≤ λ(|b−a|+Cϖ) for pairs with |b−a| ≥ c. The G-distance is the η-distance up to Cδ². From the pair (0,e₀), λ = 1+O(ε). So squared separations agree up to Cε for all pairs that are timelike with a fixed margin.
- *Three points on the axis are not sufficient:* their separations determine the angle only up to Cε^{1/2}. Use anchors off the axis: a_j = s_je₀+0.05e_j with distinct s_j ∈ (0.2,0.8), and 0. They are mutually timelike with a margin, and span. The Gram matrices agree up to Cε. So F(a_j) = Aa_j+O(ε) with A a Lorentz map, and by pairing with the anchors F(b) = Ab+O(ε) for b on the axis between 0.9e₀ and 3e₀. Compose so that Ae₀ = e₀. The points F(se₀), 0.9 ≤ s ≤ 3, are se₀+O(ε).
- The chart direction from y_{k+1} to y_{k+2} is therefore e₀+O(ε) in x-coordinates (y_{k+2} lies at s between 1.5 and 2.5, by Step 3). The Christoffel symbols of G are O(δ²). So U_{k+1} differs from the parallel transport V of U_k along the geodesic by a rapidity ≤ Cε. The rapidity is measured in the frame of U_k and does not contain the boost.

**Step 3 (growth of E).** Along the geodesic with velocity V, |d ln(−g(ν,V))/dt| ≤ N(‖S‖+|a|) ≤ P/t, because dt = −(E/N)ds and |g(∇_Vν,V)| ≤ ‖S‖(E²−1)+|a|E√(E²−1). Rapidities add. So
 ln E_{k+1} ≤ ln E_k+P ln(T_k/T_{k+1})+Cε.
E changes by a factor e^{O(δ)} in one step. So (1−Cδ)T_k ≤ T_{k+1} ≤ (1−cδ)T_k, and the number of steps from t₁ to T is ≤ (C/δ)ln(t₁/T)+1. Since ε/δ = δ+ϖ/δ, for t₁ small depending on δ:
 **E ≤ C(δ)·T^{−P−C₀δ}, uniformly for z ∈ D.** (1)
(At the start E ≤ C(t₁), by compactness.)

**Step 4 (volume).** The proper length of one step is comparable with δT_k/E_k, and so is d_k. So by (1) the chart height of {T/2 ≤ t ≤ T} on each vertical curve is ≥ c(δ)T^{1+P+C₀δ}. The set R_T = {z ∈ D, T/2 ≤ t ≤ T} in the chart has volume ≥ c(δ)|D|T^{1+P+C₀δ}. It lies in ι({T/2 ≤ t ≤ T}), and ι is injective. The volume there is ∫N Vol(Σ_t)dt ≤ CT². Choose δ with P+C₀δ < 1 and let T → 0. Contradiction. ∎

**Localized form (PROVED, the same proof).** *Let the vertical curves over D end at positions x(z) ∈ Q ⊂ Σ, and let R_T lie in a set 𝒬_T ⊂ {T/2 ≤ t ≤ T}. Only points in 𝒬_T enter, and (1) needs P on these sets only. If Vol₄(𝒬_T) ≤ CT^{A} with A > 1+P, there is no such D.*

*Controls.* (i) Flat Kasner (1,0,0): P = 1, Vol(Σ_t) = Ct. The criterion does not apply, and the metric is extendible. On the horizon chart E ~ 1/t, so (1) is attained. So P < 1 cannot be replaced by P ≤ 1. (ii) Kerr interior: Vol(Σ_t) does not tend to zero at this rate. The criterion does not apply, as it must not.

### 4.2 Consequences for the Kasner-type sets of [K]
For all cases (A), (B), (C) of [K], (E) holds after decreasing t₀: 1. with P = max|p̊_I|+o(1) < 1 (computed in [K] Theorem 3), 2. by [K] Lemma 1, Vol(Σ_t) ≤ Ct ([K] Theorem 3). So:

> **Corollary 4 (PROVED, given the inputs of [K]).** *[K] Theorem 1 and [K] Theorem 2(a), (b) hold by Theorem 4. For data near (−1/3, 2/3, 2/3) (2(b)), Proposition 2 of [SR] is not needed.*

For the class C⁰ this is a second argument (volume in place of rigidity). It is not independent of [K] in full: it uses Lemma 1 and Step 3 of Proposition A of [K].

### 4.3 Polarized vacuum Gowdy: generic data, both directions

Metric (54.0 of [G]) with Q = 0 on (0,∞)×T³: g = A²(−dt²+dθ²)+t(e^Pdx²+e^{−P}dy²), A² = e^{(τ−λ)/2}, t = e^{−τ}. Data (P,P_τ) at a fixed time, ∫P_θP_τdθ = 0, plus the constant in λ, smooth topology.

**Inputs from [CIM] (CITED).** (i) The expansion U = π ln t+ω+… with all θ-derivatives of the remainder controlled. Here v := lim P_τ is 1−2π or its negative, up to the choice of the axis; it is smooth and can have any real value. (ii) The evolution "induces a smooth diffeomorphism" from data to asymptotic data (ω,π;α) with ∫π∂_θω dθ = 0. (iii) Future: "we establish this geodesic completeness for all cases" (T³). [Ann], Section 1, also states "that T³-Gowdy spacetimes are future causally geodesically complete".

> **Theorem 5 (PROVED, given [CIM], [GLS]).** *Let 𝒪 be the set of polarized T³ Gowdy data for which v−1 and v+1 have only simple zeros. 𝒪 is open and dense in the constrained polarized data. For each datum in 𝒪 the maximal development is C⁰-inextendible, in both time directions. The extension need not be symmetric. The same holds for every polarized datum for which {θ : v(θ) ≠ ±1} is dense.*

*Open and dense.* v depends continuously on the data in C¹, by (ii). Simple zeros on a circle are an open condition in C¹. Density: replace v by v+s, s constant, with ω fixed. The constraint ∫v∂_θω dθ = 0 does not change, since ∫∂_θω dθ = 0. By Sard's theorem ±1 are regular values of v+s for almost every s. ∎ ([CIM] write that they "may essentially ignore" the constraint. The shift removes this point.)

*Future.* (iii) and Lemma 0.

*Past.*
1. *(E) near the singularity.* On boxes of rescaled size one about (t_j,θ_j) the metric, divided by a constant s_j², converges to the Kasner metric with parameter v(θ_\*), smoothly and uniformly in θ_\*. This is 54.3 of [G]; for Q = 0 it needs only (i), and it holds for every real v. For v = ±1 a box can fail to embed because one torus circle does not shrink. Then the chart is a local diffeomorphism from the covering space, which (E) permits. In time t the constant in (E).1 is P(v) = max(|v²−1|/4, |1−v|/2, |1+v|/2), plus o(1). (With t in place of proper time, normal charts have size A·t. The steps of Theorem 4 are unchanged; the chart height in Step 4 is AT/E.)
2. *Endpoint map.* On causal curves |dθ/dt| ≤ 1. So each vertical curve has a limit Θ(z), and |θ−Θ(z)| ≤ t on it. Θ is continuous on D: for z′ close to z, points of the vertical curve of z′ near its end lie in the past of a fixed point of the vertical curve of z, at time s; so |Θ(z′)−Θ(z)| ≤ 2s.
3. *Θ is not constant on any ball.* Suppose Θ = θ₀, v = v(θ₀). Then R_T lies in {|θ−θ₀| ≤ t}, of volume ≤ C∫_{T/2}^{T}A²·t·2t dt = O(T^{3+(v²−1)/2−o(1)}). The chart height is ≥ T^{1+(v²−1)/4+P(v)+C₀δ+o(1)}. Contradiction if (v²+7)/4 > P(v). This holds for **every** real v: (v²+7)/4−(1+|v|)/2 = ((|v|−1)²+4)/4 ≥ 1, and (v²+7)/4−|v²−1|/4 ≥ 3/2.
4. *A good interval.* By 2 and 3, Θ(D) contains an interval. It contains a closed interval J on which v ≠ ±1. Take a ball D′ ⊂ D with Θ(D′) ⊂ J, and J so short that v varies by at most κ on it. Now R_T lies in {θ within T of J}, of volume O(T^{2+(v²−1)/2−Cκ}). Contradiction if (v²+3)/4 > P(v)+C(κ+δ). Now (v²+3)/4 > P(v) if and only if v ≠ ±1: (v²+3)/4−(1+|v|)/2 = (|v|−1)²/4. For small κ, δ this is a contradiction.

So there is no past exit. With Lemma 0 the areal region is C⁰-inextendible, and it is therefore the maximal development. ∎

*Remarks.*
- The open dense set is necessary: if v = 1 on an interval, [CIM] Section 4 constructs extensions.
- The project's full Gowdy theorem [G] does not contain Theorem 5. Polarized data are nowhere dense in the full Gowdy class.
- *A second proof of [G].* For Ringström's set 𝒢_c, steps 2 to 4 apply with (54.1) of [G] at every angle. The true spikes need step 3 only. This is a second argument for the exclusion; it uses the rescaled limits of [G]. Level: PROVED here in the same sense, by reference to 54.2.
- *S³ and S²×S¹, polarized (OUTLINE).* [CIM] state the expansions and an open dense set for both. Both ends are singular. At an axis the limiting velocity in the regular description is forced by regularity (values that give Kasner exponents (0,0,1) or (2,2,−1)/3), and the volume in step 3 is smaller by a factor T. Steps 2 and 4 are unchanged away from the axes. Not written: (E) up to the axes, and openness and density with the constraints on these topologies beyond the text of [CIM].
- *S³ without polarization.* [CUS] (preprint, December 2026) has a dense G_δ and an open set, C² only. Missing for C⁰: (E) near the axes for generic data. For their open set the small-data lemma at the axes appears to be sufficient (OUTLINE).

### 4.4 Other classes with generic asymptotics

| class | generic behaviour | C⁰ result |
|---|---|---|
| vacuum Gowdy T³, full | [Ann], open dense | [G]: yes, both directions |
| vacuum Gowdy T³, polarized | [CIM], open dense | Theorem 5 |
| vacuum Gowdy S³, S²×S¹, polarized | [CIM] | outline |
| vacuum Gowdy S³, full | [CUS], residual, C² | axis estimates missing |
| T²-symmetric vacuum with twist | open sets near special solutions; no generic asymptotics found; expected oscillations | not available. Zenodo 25267147: Sobolev class only |
| homogeneous vacuum, compact Heisenberg quotients | Gunara | **already published**, C⁰ |
| Bianchi IX with nontrivial massless scalar field | [GPR] with its sources: *every* solution | **every datum**: C⁰-inextendible in both directions, by Theorem 2(a) at the background itself. Finite-dimensional class |
| Einstein–scalar field near sub-critical solutions, no symmetry | open sets | **not dense.** No density statement was found. Data in the vacuum subset are not of this type |
| spherically symmetric scalar field, asymptotically flat | Christodoulou | known, C⁰. Not cosmological |

---

## 5. Task 3: data that contain an admissible layer

**Definition (CITED, [KS] 3.4.2).** The layer "is admissible if it lies in the future of an asymptotically flat initial data set, supported on a spacelike hypersurface Σ₀, of ADM mass m₀ and angular momentum a₀", and it is (ε₀,k)-admissible if ℑ_k ≤ ε₀². The exterior part of ℑ₀ is sup over the exterior layer of r²|Γ_g|+r|Γ_b|+r^{7/2+δ_B/2}(|A|+|B|), in an outgoing principal geodesic frame. ℑ_k has k derivatives.

1. **One example exists.** The exact Kerr layer has ℑ_k = 0. The inequality is strict there.
2. **Openness does not follow from Cauchy stability.** The exterior layer is 0 ≤ u ≤ 3, r unbounded. Finite-time Cauchy stability controls r ≤ R for each fixed R. The supremum is over all r, with weights. A bound that is uniform up to null infinity, in k_large+10 derivatives, is necessary. This is the content of assertion (L).
3. **"Not meagre" is not weaker, up to one derivative (OUTLINE).** Let 𝒴_k be the data in 𝒱 with an (ε₀,k)-admissible layer. Claim: the closure of 𝒴_{k+1} in 𝒱 lies in 𝒴_k. For d_i → d the developments converge on compact sets, the frames have bounded k+1 derivatives there, a subsequence converges with k derivatives, and suprema are lower semicontinuous. If this is written, then "𝒴_{k+1} is nonmeagre" implies "𝒴_k contains a nonempty open set". So [RF]'s phrase "or only not meagre" does not give an easier target. *Not written:* the choice of the frame, and that the limits of the boundaries are boundaries of a layer.
4. **A published input for a part of (L).** Hintz, arXiv:2302.13804, main theorem: smooth data on {|x| > R} with r^{−1−ℓ₀} decay to Schwarzschild, ℓ₀ ∈ (0,1), small in N derivatives. It gives a development of {r_\*−t > R+1}, up to null infinity, and a tame estimate at every order m. [FT] does not cite it. It is stronger in derivatives than Shen 2303.12758. *It does not suffice:* (i) the region ends at r_\*−t = R+1, before the layer 0 ≤ u ≤ 3; (ii) the rates r^{−ℓ₀+} for the metric are weaker than r^{7/2+δ_B/2}|A|, and ℓ₀ < 1; (iii) the gauge is wave type, and the principal geodesic frame must be constructed with the normalization at null infinity of [RF] 2.3.
5. **What would prove it.** (L₁) an estimate for 0 ≤ u ≤ 3, r ≥ R, on a cone problem with data from item 4, all orders; (L₂) decay of A, B with the data weight, by commuted transport equations; (L₃) the frame. Each is standard in kind. None was found as a citable theorem.

**Line: does not close.** Theorem A⁻ stays a theorem on a set that is not shown to be large. In one respect the position is clearer: a proof must show an open set of admissible data.

---

## 6. Cases that the project can state as theorems

Level: [B] = one report and one review. [C] = one report. "PRE" = depends on an unrefereed preprint. Classes: C⁰ = continuous metric; X = continuous metric and L²_loc Christoffel symbols.

| no. | class of data | genericity | extension class | directions | inputs | level | novelty (SEARCH) |
|---|---|---|---|---|---|---|---|
| 1 | vacuum T³ Gowdy | open dense in the class | C⁰ | both | [Ann], [GLS], astra 48, 49 | [B] | not found; method overlaps with Li, hexagon:2612.05769 |
| 2 | **vacuum polarized T³ Gowdy** | open dense in the class | C⁰ | both | [CIM], [GLS], Theorem 4 | [C] | not found; C² known; labels v ≠ ±1 follow from [Hex] |
| 3 | scalar field, S³, near the isotropic solution | open set, no symmetry | C⁰ | both | [GPR] | [B] | not found |
| 4 | **scalar field, S³ and quotients, near every Bianchi IX solution** | open set | C⁰ | both | [GPR], [FR] or k₀ ≥ 8, [K] | [C] for the assembly | not found; C² known |
| 5 | **scalar field, closed hyperbolic 3-manifolds, eigenvalue condition** | open set | C⁰ | both | [FU], [GPR], [GLS], [K] | [C] for the assembly | not found; C² known |
| 6 | **scalar field with potential, Bianchi class A quotients (T³ included)** | open sets | C⁰ | both | [GPR], [Inv], Ringström's power-law theorem, [GLS], [K] | [C] for the assembly | not found; C² known |
| 7 | **vacuum, Λ > 0, T^n, n ≥ 10** | open set | C⁰ | both | [GPR], [Inv], [GLS], [K] | [C] for the assembly | not found |
| 8 | vacuum, Λ = 0, T^n, n ≥ 10, near sub-critical Kasner | open set | C⁰ | **singular only** | [FRS] | [B] | not found |
| 9 | scalar field, T³, near sub-critical Kasner | open set | C⁰ | **singular only** | [FRS] | [B] | not found |
| 10 | vacuum T³, polarized U(1) in the coordinate form of REVIEW_KASNER_SCC 3.3, near Kasner, distinct exponents | open in the class | C⁰ | **singular only** | [FRS] | [B] | corollary of Li and [FRS], not stated by them |
| 11 | the same near (−1,2,2)/3 | open in the class | C⁰ | **singular only** | [FRS], Theorem 4 | [C]; by the older route [B] with Proposition 2 | not found |
| 12 | vacuum, data inside the hole near subextremal rotating Kerr | meagre exceptional set | X | part u < u_f; two ends: the full inner horizon | Dafermos–Luk, Luk | [B] | ledger 6.3 (a), (b) |
| 13 | vacuum Cauchy data near Kerr, fast tails | meagre exceptional set | X | two ends: every extension, future and past; one end: u < u_f | PRE: ledger 6.3 (e) (α), or 2609.40068 with (L) | [B], conditional | ledger 6.3 |
| 14 | data whose development contains an admissible layer | meagre exceptional set | X | as 13 | PRE 2609.40068 | [C]; **may be empty of content** | – |

- Rows 1 to 7 are complete statements for their class: no boundary direction is left.
- Rows 1 and 2 are the only ones with a genericity statement for an infinite-dimensional class, a continuous metric, and no unrefereed external input.
- Rows 8 to 11 must carry "in the direction of the singularity". Row 13 is false for C⁰, given the same inputs (ledger 6.3 (g)).
- A separate astra result (one potential, every closed 3-manifold; [SR] 7, no. 3) has internal checks only and was not read here.

---

## 7. Three places where an error is most likely

1. **Theorem 4, Step 2: the error per step must be linear in ε.** The number of steps is (C/δ)ln(1/T). An error Cε^{1/2} ~ Cδ per step would give T^{−C} in (1), and the proof would fail. *Check.* Three points on the axis give only ε^{1/2}: from separations 2+O(ε), 1, 1+O(ε) one obtains cosh(a)−1 = O(ε). The anchors off the axis repair this, since pairings are linear in the unknown position. The curvature contributes δ² for every boost ([K] Step 2; the bivector bound). So the total exponent is C₀(δ+ϖ/δ). *Control:* flat Kasner attains E ~ T^{−1} with P = 1. *Remaining doubt:* the lift of the diamond of size 3 needs the vertical curve to reach normal time about 3δ, which Step 1 gives; a second reader should check this together with the passage from y_k to y_{k+1}.
2. **Theorem 5, step 3: the case v = ±1, where the limit is flat.** Rigidity gives nothing there. *Check.* The exponents were computed again: volume 3+(v²−1)/2, height 1+(v²−1)/4+P(v). The difference (v²+7)/4−P(v) has minimum 1, by the formula and on a grid (`check.log`). At v = ±1 it is 2−1 = 1. The factor A of proper time against t is included in the height. The strip |θ−θ₀| ≤ t is a statement on M only, and does not depend on the extension.
3. **The future direction in Theorems 1 to 3: hypotheses of cited theorems.** *Check.* (i) [FU]: the eigenvalue condition is scaled correctly (1/9 at curvature −1/9). (ii) [Inv] needs V″(0) > 0, so Λ alone is not permitted; V = Λ+φ² repairs this, and φ = 0 is preserved. (iii) [Inv] Theorem 4 is for three space dimensions; Theorem 2 is for n ≥ 3 and is used. (iv) [GPR] states (b) for V → ∞ at ±∞, so V = Λ constant is not in the list there. (v) Data near a slice that is not CMC: the implicit function theorem needs the sign condition, which was checked for each background.

**Not checked:** the proofs of [GPR], [FR], [FU], [Inv], [CIM]; [CIM]'s references for expansions and completeness; Sbierski's Proposition 2.3 (through astra 45.1); the eigenvalue of the Weeks manifold; the power-law future theorem that [GPR] cites. No Lean.

**Proposed ledger changes (not made).** 6.9: add Theorems 1 to 3 as [C] with "both directions"; 6.9 (d): "given Proposition 2" → "or Theorem 4 of SCC_CASES, [C]". 6.3: the Kerr line stays unchanged.

**Next step:** a referee for Theorem 4 and Theorem 5. After that, the polarized S³ and S²×S¹ cases can be written.

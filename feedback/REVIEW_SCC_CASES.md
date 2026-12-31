# Referee report: SCC_CASES.md (2026-12-31)

One referee (AI), one session. No Lean run. Script: `review_scc_cases/check.py`, `check.log`.
Abbreviations as in SCC_CASES ([C] below = that file; [K], [GPR], [FR], [FU], [Inv], [GLS], [CIM], [Ann], [Hex], [KS]). [CU3] = arXiv:2308.00080v4.
**PROVED** = argument here, one reader. **CITED** = text opened and quoted. **SEARCH** = search result, not priority.

**Link to WCC/SCC.** Strong censorship asserts that the maximal development of generic data is inextendible. [C] proves cases of this for continuous metrics: open sets of data in four settings, and an open dense set in one symmetry class (polarized vacuum Gowdy on T³). No case is generic 3+1 vacuum without symmetry. Weak censorship is not touched.

## 0. Result

| item | verdict |
|---|---|
| Theorem 4 (volume criterion) | **holds after stated repair**: lapse bounded below; anchors in Step 2 (1.2). The error per step is linear, as claimed |
| Localized form, Corollary 4 | **hold**, same repairs. Proposition 2 of STRONG_REDUCTION is not needed for [K] Theorem 2(b) |
| Theorem 5 (polarized Gowdy) | **holds**. v = ±1 is treated correctly. The input from [CIM] is replaced by a short proof (2.2) |
| Theorem 1 (hyperbolic) | **holds**, given [FU], [GPR], [GLS] |
| Theorem 2 (Bianchi class A) | **holds**, given [GPR] and its sources. (a) rests on an assertion in an *example* of [GPR] |
| Theorem 3 (vacuum, Λ > 0, n ≥ 10) | **holds**, given [GPR], [Inv], [GLS] |
| "same data for past and future theorem" | **no gap**: in each case both neighborhoods are of the same background (Section 3) |
| Table, 14 rows | corrections in rows 2, 6, 11, 12, 14 (Section 5) |
| Kerr item | reasoning **holds** as an outline; "may be empty of content" must be reworded (Section 6) |

No line fails without a repair.
**Implication:** the five theorems can enter the ledger at [B]. **Verdict: good for the classes named, neutral for the conjecture in 3+1 vacuum without symmetry.**

---

## 1. Theorem 4

### 1.1 Signed statement
> **Theorem 4 (signed).** *Let a neighborhood of the past end of a smooth globally hyperbolic M be (0,t₀]×Σ, Σ closed, dim Σ = n ≥ 2, with Cauchy slices Σ_t, lapse **½ ≤ N ≤ 2**, and unit normal ν. Assume (1) tN(‖S‖_op+|∇ln N|) ≤ P; (2) for some r₀, C and every y, T = t(y): E_y = exp_y(T·), in an orthonormal frame **whose first vector is ±ν**, is a local diffeomorphism on |·| < r₀, T^{−2}E_y^\*g is bounded by C in C⁵ and within 1/100 of η; (3) Vol(Σ_t) ≤ C′t^m. If P < m, no extension with continuous metric has a past exit.*

[C] has m = 1. The proof is the same: chart volume ≥ c(δ)T^{1+P+C₀δ}, against ∫N Vol dt ≤ CT^{1+m}.

### 1.2 Proof, line by line

| line | verdict |
|---|---|
| Boundary chart | **holds.** Sbierski 2007.12049, Prop. "PropBoundaryChart" (opened; same content as the source used through astra 45.1): for each p̃ ∈ ∂⁺ι(M) and δ > 0 a chart with \|g̃−m\| < δ and a Lipschitz f with {x₀ < f} ⊂ ι(I⁺(Σ)) and graph f ⊂ ∂⁺ι(M). Time-reversed here |
| Uniform t → 0 | **holds**: vertical curves over D are inextendible in M, t is monotone, Dini |
| Step 1 | **holds** ([K] Prop. A, Step 1) |
| Step 2, lengths | **holds, linear.** Lower: the lifted segment. Upper: ∫√(1+Cϖ−\|v\|²) ≤ √(\|b−a\|²+Cϖh²) by concavity, h = time difference; so ≤ \|b−a\|+Cϖ if \|b−a\| ≥ c. G against η: O(δ²) in the boosted chart, for every boost |
| Step 2, diamond up to 3e₀ | **holds, one line to add.** Let s\* be the axis parameter at normal time 4δ. If s\* < 3, rigidity on the diamond [0,s\*e₀] (s\* > 1) gives F(s\*e₀) = s\*e₀+O(ε), of normal time s\*δ(1+O(ε)) < 4δ. Contradiction. This answers the author's "remaining doubt" |
| Step 2, anchors | **two repairs.** (i) With 0.05e_j and n distinct s_j ∈ (0.2,0.8) the anchors are mutually timelike with a margin only for small n (spacing 0.6/(n+1) against 0.0707: false from n = 8 on, and the theorem is used for n ≥ 10). Use e_j/(8n). (ii) 0 and a₁,…,a_n give n vectors in ℝ^{n+1}: they do not span. Add 0.1e₀; it has a margin to every a_j and to b ∈ [0.9e₀,3e₀], also when b is close to e₀ |
| Step 2, Gram matrix | **holds.** F(b) is bounded (F(3e₀) = 3e₀+O(√ε) from the axis). M^TηM = η+O(ε) and M bounded give a Lorentz map within O(ε). Numerically error/ε is constant (about 22 for n = 3, 140–190 for n = 10); the axis alone gives √(2ε), as the author says |
| y_{k+2} at s ∈ [1.5,2.5] | **holds, not circular**: for s in this range the direction is e₀+O(ε), E changes by e^{O(δ)}, and normal time is (s−1)δ(1+O(δ)). So it equals δ at s = 2+O(δ) |
| direction → rapidity → ln E | **holds.** Both vectors are e₀+O(ε) in x-coordinates with G ≈ η. ln cosh is 1-Lipschitz |
| Step 3, ODE | **holds.** dE/ds = −[S(V_⊥,V_⊥)+E a·V_⊥], \|V_⊥\|² = E²−1, \|dt\| = (E/N)ds. So \|d ln E/dt\| ≤ N(‖S‖+\|a\|) |
| Step 3, step ratio | **repair:** T_{k+1} ≥ (1−Cδ)T_k uses N ≥ c > 0. [C] assumes only N ≤ 2. All uses have N → 1, or N/N(y) → a bounded function on each box |
| (1) | **holds.** d_k ≤ CδT_k → 0, so ϖ(100d_k) ≤ δ² for t₁ ≤ t₁(δ). At most (C/δ)ln(t₁/T)+1 steps, error Cε each: exponent C₀(δ+ϖ/δ) |
| Step 4 | **holds.** ι injective; vertical curves in {T/2 ≤ t ≤ T} have chart length ≥ cT/E |
| Localized form | **holds** |

**The place that the author flags (linear error) is closed.**

### 1.3 Controls
| case | P | m | outcome |
|---|---|---|---|
| flat Kasner (1,0,0) | 1 | 1 | not excluded; it is extendible. Good |
| FLRW a = t^p, n = 1 (1+1 dimensions) | p | p | not excluded. Continuous extensions exist (Sbierski 2312.07443, null coordinates). Good: P < m cannot be weakened |
| FLRW a = t^p, n ≥ 2, 0 < p < 1 | p | np | excluded (1.4) |
| compact quotient of Milne | 1 | n | excluded. No contradiction: only the cover extends |

### 1.4 A consequence that [C] does not state
> **Corollary (PROVED here, given Theorem 4; no second reader).** *−dt²+t^{2p}|dx|² on (0,∞)×ℝⁿ, n ≥ 2, 0 < p < 1, has no continuous extension with a past exit.*

*Proof.* N = 1, tN‖S‖ = p. The scaling isometry gives (2) with uniform constants. ∫t^{−p}dt < ∞, so the vertical curves over D have limits in a bounded set and lie in 𝒬_T with volume ≤ CT^{1+np}. np > p. Use the localized form. ∎

Published status: Graf–van den Beld-Serrano 2409.13799: for FLRW "with a Big Bang at finite time and particle horizon the question of C⁰-(in-)extendibility is still very open". Known: C^{0,1}_loc (Sbierski 2007.12049), C⁰∩W^{1,1} (GitHub truth-mines pull request 1727), p = 1/3 in 3+1 (Gunara 2609.11979v2). **This is the most direct test for an outside reader of Theorem 4: a simple exact metric and a question named as open.** It also means that Theorem 4 needs an independent derivation before any public claim.

### 1.5 Prior work
**Not a corollary of a criterion that I found.**

| source | criterion | relation |
|---|---|---|
| Sbierski 1507.00601 | spacelike diameter | different quantity; needs control of the topology of futures |
| Sbierski 2007.12049 | holonomy; particle horizons | C^{0,1}_loc only |
| Sbierski 2208.07752 | uniqueness of anchored extensions | source of the boundary chart; no volume criterion |
| Sbierski 2312.07443, Ling 2404.08257 | FLRW **without** particle horizons | complementary range |
| Galloway–Ling 1610.03008; [GLS] | special extensions; timelike completeness | no volume statement |
| Miethke 2408.05257 | exact Kasner, a negative exponent | adapts 1507.00601 |
| Chruściel–Klinger 1801.06037 | expanding singularity ⇒ boundary "null at all its differentiability points" | "We suspect that null extensions cannot occur either … but we have not been able to establish this in general". Theorem 4 closes this for its class |
| Le 2507.23097v4 | "V_k/d_k^{n+1} ↛" the Minkowski value ⇒ no "C⁰ locally null-non-accumulating strongly-causal" extension | ratio for one diamond; extra conditions on the extension |
| **astra 45.1** | Vol(Σ_t)exp∫B → 0, extension with locally integrable connection | **the same comparison of volume and tilt.** New in Theorem 4: the bound on the acceleration in the extension is replaced by chart rigidity on each scale |
| truth-mines pull request 1727 | the same for C⁰∩W^{1,1} | as above |
| [CU3], abstract | "compares the spacetime volume of a timelike boundary collar with that of a shrinking angular cone" | **same volume comparison and endpoint map, for C² extensions of Gowdy.** Must be cited for Theorem 5, steps 2 to 4 |

*Novelty status (SEARCH):* not found for continuous metrics. The volume–tilt comparison is known at higher regularity; the passage to C⁰ is what was not found.

---

## 2. Theorem 5

### 2.1 Proof

| line | verdict |
|---|---|
| 𝒪 open | **holds**: data ↦ v is continuous into C¹ (2.2) |
| 𝒪 dense | **holds**: v+s with ω fixed keeps ∫vω′ = 0; Sard |
| Future | **holds.** [Ann], Remark after Corollary 1: "All T³-Gowdy spacetimes have the property that every causal geodesic is complete to the future and incomplete to the past; cf. [18]." Polarized data are included (Q = 0) |
| Past 1, (E) | **holds**, uniformly in θ, for every real v. t\|∂_θ ln A\| = t\|P_θP_τ\|/2 → 0. P(v) follows from t∂_t ln A = (v²−1)/4 and (1∓v)/2. For v = ±1 the chart is a local diffeomorphism from the cover; (E) permits it |
| Past 1, "t in place of proper time" | **holds**: normal charts have size A·t, dt = (E/A)ds, so Δt ≈ δT, and A varies by a bounded factor on a box. One should say that this replaces ½ ≤ N ≤ 2 |
| Past 2, continuity of Θ | **holds.** The segment from q on the curve of z to a late point of the curve of z′ stays on the side of the graph in M, since f is Lipschitz and \|z−z′\| is small compared with the height of q |
| Past 3, Θ constant | **holds**, also at v = ±1. Volume exponent 3+(v²−1)/2, height 1+(v²−1)/4+P(v). The minimum of the difference is 1 (recomputed) |
| Past 4, Θ not constant | **holds.** Θ^{−1}(int J) is open and not empty. The difference is (\|v\|−1)²/4 or 1, zero only at \|v\| = 1 |
| Every datum with {v ≠ ±1} dense | **holds** |
| Maximality | **holds** ([G] 54.3) |

### 2.2 The input from [CIM]
I could not open [CIM] (closed access; no repository copy). Two replacements:
- *CITED:* Isenberg, arXiv:1505.06390, Section 4: solutions satisfy |P−P̃| < Ce^{−2τ}, P̃ = vτ+φ, with "∫v dφ/dθ dθ = 0"; "The bijectivity and continuity of the map from Π_pol to Q_pol readily follow". Theorem 4.1 there: an open dense set (C^∞ topology) with inextendible developments; the mechanism is curvature blow-up.
- **PROVED.** For Q = 0 the equation is linear: P_ττ = e^{−2τ}P_θθ.
 1. ½∫(∂^kP_τ)²+e^{−2τ}(∂^{k+1}P)² is nonincreasing. So ∂^kP_τ is bounded and ∂^kP = O(1+τ) for every k. So P_ττ = O(τe^{−2τ}) in every C^k. Hence P_τ → v and P−vτ → ω smoothly, with errors O(τe^{−2τ}).
 2. The mode n ≠ 0 is a combination of J₀(nt), Y₀(nt), t = e^{−τ}. The map (P,P_τ)|_{t=1} ↦ (v,ω) is invertible on each mode, with norm and inverse norm polynomial in n (the Wronskian is constant; checked to n = 1000). So it is an isomorphism of C^∞×C^∞.
 3. ∫P_θP_τ dθ is conserved and tends to ∫vω′dθ. So constrained data correspond to pairs with ∫vω′ = 0. ∎

(The error in the review above should read Cτe^{−2τ}; this has no effect.) **So Theorem 5 needs [GLS] and the future completeness quoted in [Ann], and not [CIM].** The remark "if v = 1 on an interval, [CIM] constructs extensions" was not checked.

### 2.3 Relation to the non-polarized result [G]
**Independent, not a consequence.** [G] is for Ringström's set 𝒢_c, open and dense in the full class; polarized data are a closed nowhere dense subset, so a dense open set can miss them. Moreover 𝒢_c needs velocities in (0,1) or (1,2). Polarized data in 𝒢_c have 0 < |v| < 1 everywhere, which is not dense in the polarized class. Conversely Theorem 5 gives nothing for Q ≠ 0.

| limit velocity | excluded by |
|---|---|
| \|v\| ∉ {0,1,3} | [K] Proposition A with Lemma 2(c); also [Hex] Theorem 1.6(1), as [C] says; also Theorem 4 |
| v = 0, ±3 (limit (−1,2,2)/3) | Theorem 4; [Hex] (it "explicitly accommodates … p₂ = p₃") at the level of leading terms |
| v = ±1 at isolated angles | **Theorem 4 only** |

Velocity ±1 occurs on an open set of data. So Theorem 4 is essential for "open dense", and Theorem 5 has the level of Theorem 4.

### 2.4 Novelty
Known: C² form ([CIM] 1990; [CU3] Theorem: C²-inextendible if {v_∞ ≠ 1} is dense, all T³ Gowdy data). Not found: the C⁰ form for generic polarized data. *Caveat to state:* the metric form sets some constants of the general polarized T³ metric to zero, as in [Ann].

*Remark "second proof of [G]":* correct in structure. (E) near true spikes must be uniform for boxes at all angles θ_j → θ_\* that vertical curves over D can use; along each curve |θ−Θ(z)| ≤ t, and 54.2 gives this for one label at a time. Uniformity in the label near a true spike is not in 54.2. **Not checked; do not enter.**

---

## 3. Expanding directions, and the intersection of the two open sets

**Which completeness is needed.** Timelike is sufficient. [GLS] Theorem 3.6: "Let (M,g) be a smooth (at least C²) globally hyperbolic spacetime. Suppose (M_ext,g_ext) is a C⁰-extension of (M,g). If (M,g) is future timelike geodesically complete, then ∂⁺M = ∅." Reason: if ∂⁺M ≠ ∅, a longest curve toward a boundary point yields a *timelike* geodesic of M that leaves through ∂⁺M; its length is finite because g_ext is continuous at the end point. Null completeness is not used. All cited theorems give causal completeness, which is stronger.

**The intersection.** The gap named in the task would arise if the past theorem were for data near one background and the future theorem near another. It does not occur:

| case | past: data near | future: data near | same background? | link |
|---|---|---|---|---|
| 1 | FLRW with γ, C ≠ 0; [GPR]: "past globally non-linearly stable starting at any initial hypersurface" | the same FLRW; [FU] Theorem 1.2 is for "initial data as in Theorem 1.1", close to (M,a(t₀)²γ,−ȧaγ,0,Ca^{−3}) | yes, also the same slice | none needed. [FU] proves both directions for the same data |
| 2(b), (c) | background in 𝒢 | the same | yes: one theorem of [GPR] gives both conclusions for the same 𝕴 | none needed |
| 2(a) | Bianchi IX solution at the big bang | the same at the big crunch | yes | Cauchy stability on a compact slab ([GPR] uses its Lemma "CauchystabEinstein") |
| 3 | Kasner–de Sitter, slice τ₀ | the same, late slice τ₁ | yes | Cauchy stability from τ₀ to τ₁ |

Finite-time Cauchy stability maps a neighborhood at τ₀ into the required one at τ₁. Gauges do not matter: each theorem is a statement on data and on geometric properties of the maximal development. The intersection is a neighborhood of the background data, so it is nonempty and open (take the larger of the two Sobolev orders).

### 3.1 Theorem 1: holds
- [FU] Theorem 1.2, quoted: if "the smallest positive eigenvalue of −Δ_γ acting on scalar functions is strictly greater than 1/9", the maximal development "is future (causally) complete". Class: closed 3-manifold, Ric[γ] = −(2/9)γ, scalar field with 8πT, no symmetry. Scaling to curvature −1: γ_FU = 9γ, so the condition is "> 1". Correct.
- C < 0: φ → −φ. Add this ([FU] has C > 0).
- Non-CMC data: [FU] Remark on the CMC hypersurface (a sketch), and [K] Corollary 1. Correct.
- Non-orientable Σ: use [GPR] on the cover for the past only. The eigenvalue condition must be imposed on Σ, not on the cover; [FU] is applied on Σ. Correct as written.
- Condition nonempty: [FU]: "verifies that it is satisfied, for example, by an analogue of Weeks space"; also a cited 2025 result. Read in [FU] only.

### 3.2 Theorem 2: holds
- (b), quoted from [GPR]: "If G is not of Bianchi type IX, the development is future causally geodesically complete; past causally geodesically incomplete; it has past asymptotics as described in the statement of Theorem 12". (c): the same with 0 < λ < √2, and smaller bounds for types VI₀, VII₀, VIII.
- 𝒢 contains only backgrounds with **strictly positive** limiting eigenvalues, which are non-LRS initial data. So p_I+p_J−p_K < 1, and [K] Theorem 1 applies.
- (a), quoted: "In particular, *all* Bianchi type IX solutions to the Einstein-scalar field equations (with a non-trivial scalar field matter content) are globally non-linearly stable." This is in the *example* on the degenerate case, with a one-sentence reason. It needs convergence at a rate θ^{−δ}, uniformly for LRS and non-LRS solutions; [GPR] refers to Ringström's Bianchi IX paper, Theorem 19.1. I did not check the rate. **Mark this input as "asserted in an example".** The generic (non-LRS) case is a theorem of [GPR]; the isotropic case is Speck 1709.06477.
- 1−σ and the order k₀ ≥ 8 as in REVIEW_KASNER_SCC 4.

### 3.3 Theorem 3: holds
- [Inv] Theorem 2 (opened): "Let V be a smooth function such that V(0) = V₀ > 0, V′(0) = 0 and V″(0) > 0 … let n ≥ 3 … ‖h−16H^{−2}δ‖_{H^{k₀+1}(U)}+‖κ−16H^{−1}δ‖_{H^{k₀}(U)}+‖φ₀‖_{H^{k₀+1}(U)}+‖φ₁‖_{H^{k₀}(U)} ≤ ε … then all causal geodesics that start in i{x^{−1}[B_{1/4}(0)]} are future complete." Used with φ₀ = φ₁ = 0. V = Λ+φ² satisfies the hypotheses; φ = 0 is preserved by uniqueness.
- Each causal geodesic of M meets the late Cauchy slice. So all are future complete.
- Chart: h_ij = a_i²·16/(H²a_i²)δ = 16H^{−2}δ. κ → Hh. Correct.
- Past: [GPR] Definition 32 and Theorem 33 permit repeated exponents and have the condition |k|²+φ_τ²−2V/(n−1) > 0; here it is n²H²/sinh²(nHτ). [GPR]: "by adding a constant to V, we can eliminate the cosmological constant". V = Λ alone is already admissible for the past; φ² is necessary for [Inv] only.
- Normalization: Ric = (2V/(n−1))g = nH²g for V = n(n−1)H²/2. Correct.
- n ≥ 10 is necessary for this proof, since sub-critical vacuum exponents do not exist for n ≤ 9.

### 3.4 "What does not close": correct
[FU], Section 1, quoted correctly on the only open set with Λ = 0 and no accelerated expansion. My searches found no future completeness theorem near Kasner(–scalar) on T³ without symmetry (big bang papers to September 2026; Bernhardt 2508.15303 has a potential). Gödeke–Rendall-type results (Gunara 2609.11979v2) are for homogeneous data.

---

## 4. Lemma 0
**Holds.** An extension has ∂⁺ or ∂⁻ nonempty ([GLS] Lemma 3.2). For an extension that is not time orientable, the orientation cover is used, as in REVIEW_ASTRA_GOWDY 2.5.

---

## 5. The table of cases

All rows: extension = smooth isometric embedding in a connected Hausdorff manifold of the same dimension, continuous metric (C⁰), unless X is written. Level = level at which the row may enter the ledger.

| no. | class | genericity | directions | inputs, corrected | level | novelty (SEARCH) | row signed? |
|---|---|---|---|---|---|---|---|
| 1 | vacuum T³ Gowdy | open dense in the class | both | [Ann], [GLS], astra 48, 49 | [B] | C⁰ not found; C² known | yes |
| 2 | vacuum polarized T³ Gowdy | open dense in the class | both | **[Ann] remark (future), [GLS], Theorem 4; [CIM] not needed (2.2)** | **[B]** | C⁰ not found; C² known 1990; method for C² in [CU3] | after correction |
| 3 | scalar field, S³, near isotropic | open, no symmetry | both | [GPR] | [B] | not found | yes |
| 4 | scalar field, S³ and quotients, near every Bianchi IX solution with nontrivial φ | open | both | [GPR] **example (assertion) for LRS backgrounds; theorem for non-LRS**, [K] | [B], with this mark | C⁰ not found; C² known | after correction |
| 5 | scalar field, closed hyperbolic 3-manifolds, eigenvalue > 1 | open | both | [FU], [GPR], [GLS], [K] | [B] | C⁰ not found; C² known | yes |
| 6 | scalar field with potential, compact quotients of class A groups other than IX, **backgrounds in 𝒢 (positive limiting eigenvalues, non-LRS)** | open | both | [GPR], [Inv], Ringström power law, [GLS], [K] | [B] | C⁰ not found; C² known | after correction |
| 7 | vacuum, Λ > 0, Tⁿ, n ≥ 10, near Kasner–de Sitter with p_i+p_j−p_k < 1 | open | both | [GPR], [Inv], [GLS], [K] | [B] | not found | yes |
| 8 | vacuum, Λ = 0, Tⁿ, n ≥ 10 | open | singular only | [FRS] | [B] | not found | yes |
| 9 | scalar field, T³, near sub-critical Kasner | open | singular only | [FRS] | [B] | not found | yes |
| 10 | vacuum T³, x³-independent, g₁₃ = g₂₃ = k₁₃ = k₂₃ = 0, distinct exponents | open in the class | singular only | [FRS] | [B] | corollary of Li and [FRS] | yes |
| 11 | the same near (−1,2,2)/3 | open in the class | singular only | [FRS], Theorem 4 | **[B], and no longer conditional on Proposition 2** (that route is a second argument; both use [K] Lemma 1) | not found | after correction |
| 12 | vacuum, data inside the hole near Kerr, **0 < \|a\| < M, rate faster than v^{−1}** | meagre exceptional set | X; u < u_f; two ends: whole inner horizon | Dafermos–Luk, Luk | [B] | ledger 6.3 (a), (b) | after correction |
| 13 | Cauchy data near Kerr, fast tails | meagre exceptional set | X; as in [C] | preprints, ledger 6.3 (e), or 2609.40068 with (L) | [B], conditional | ledger 6.3 | yes; compared with the ledger only |
| 14 | data with an admissible layer | meagre exceptional set | X | 2609.40068 | [C] | – | **reword** (Section 6) |

- Rows 1 to 7: "no boundary direction is left" is **correct**.
- "Rows 1 and 2 are the only ones with genericity in an infinite-dimensional class, a continuous metric, and no unrefereed external input": **correct**. Both still depend on project files that no human expert has refereed.
- Section 4.4, homogeneous rows: Bianchi IX, every datum with nontrivial scalar field: correct, with the mark of row 4. Heisenberg quotients: the abstract of 2609.11979v2 is quoted correctly.
- New candidate row (1.4): FLRW t^p, 0 < p < 1, n ≥ 2, exact metric, singular direction, C⁰: [C].

---

## 6. The Kerr item
| step of Section 5 of [C] | verdict |
|---|---|
| Definition | quoted correctly ([KS], Definition of admissible layer: "ADM mass m₀ and angular momentum a₀", ℑ_k ≤ ε₀²) |
| 1 | holds |
| 2, openness does not follow from Cauchy stability | **holds.** The supremum is over 0 ≤ u ≤ 3, r unbounded, with growing weights. This says "not implied", not "not open" |
| 3, closure of 𝒴_{k+1} in 𝒴_k | **holds as an outline.** The logic is correct: a nonmeagre set has a closure with interior. Also needed and not listed by the author: (m₀,a₀) must stay in a compact set with \|a₀\| < m₀, and ADM mass and angular momentum must be continuous in the topology of 𝒱 |
| 4, Hintz 2302.13804 | quoted correctly: domain r_\*−t > R+1, weights ℓ₀ ∈ (0,1). The three reasons why it does not suffice are correct |
| 5 | a program, not a proof |

**Row 14, "may be empty of content": reword.** [KS], Remark after the definition: the results of Klainerman–Nicolò and Caciotta–Nicolò "identify large classes of initial data sets on Σ₀ which generate (ε₀,k)-admissible initial data layers". The project found that the cited papers control at most two derivatives (ledger), so this is not a proof. But a nontrivial family exists (OUTLINE, mine): data equal to a Kerr slice outside a ball B_R and close to Kerr inside. Place 0 ≤ u ≤ 3 before the outgoing cone from ∂B_R. Then the exterior layer is exactly Kerr and only a compact part is perturbed, so finite-time Cauchy stability is enough. This family is infinite-dimensional, but meagre in the data space with tails, so meagreness of the exceptional set *in that space* says nothing about it. **Correct wording:** "admissible data exist beyond Kerr; it is not proved that they are nonmeagre, so the statement is not known to have content in the category sense."

---

## 7. Search record
arXiv interface, by date: "inextendibility" (45 records to 18 Dec 2026), abstracts with "strong cosmic censorship" (40), "Gowdy" (20), "future stability" with "Einstein" (20), "big bang" with "stability" (25). Abstracts opened: 2308.00080v4, 2607.14741v2, 2610.35012, 2603.20802, 2605.31585, 2612.08523, 2612.13819. TeX or PDF opened: [GPR], [FU], [GLS], [Inv], [Ann], 2007.12049, 2312.07443, 2507.23097, 2508.03263, 2308.00080, 2609.11979, 2409.13799, 1801.06037, 1505.06390, 2302.13804, [KS], [Hex]. Web: eight queries. GitHub: pull request 1727. Zenodo: "gowdy" (3 records) and "cosmic censorship" (20 titles), none relevant; the title query for "inextendib" failed. MathSciNet, zbMATH, and the Hexagon catalog were not searched. **No source states Theorems 1 to 5 for continuous metrics.** This is not priority.

## 8. Not checked
[CIM] itself; the proofs of [GPR], [FR], [FU], [Inv], [Ann]; the convergence rate for LRS Bianchi IX solutions; the eigenvalue of the Weeks manifold; Ringström's power-law theorem (through [GPR]); uniformity near true spikes (2.4); polarized S³ and S²×S¹ (OUTLINE in [C], remains so); rows 12, 13 beyond the ledger.

## 9. Changes to SCC_CASES.md
- Line 133: "½ ≤ N ≤ 2"; first frame vector ±ν. Line 137: state Vol ≤ C′t^m, P < m.
- Line 147: anchors e_j/(8n) and 0.1e₀; add the line on s\* (1.2).
- Lines 35, 42: say that astra 45.1 and [CU3] have the same volume comparison at higher regularity.
- Lines 72, 88, 94: C < 0; backgrounds in 𝒢; "asserted in an example".
- Line 173: replace [CIM] by 2.2. Line 192: mark as OUTLINE.
- Row 14 and line 245: wording of Section 6.

**Proposed ledger wording (not made).** 6.9: "Theorem 4 of SCC_CASES, in the form of REVIEW_SCC_CASES 1.1, [B]; strong censorship for continuous metrics in both time directions for rows 1 to 7, [B]; (d) no longer needs Proposition 2."

# Referee report: KASNER_SCC.md (2026-12-31)

One referee (AI), one session. No Lean run. [K] = KASNER_SCC.md, [FRS] arXiv:2012.05888, [GPR] arXiv:2309.11370v3, [FR] arXiv:2602.02373v2, [Li] hexagon:2612.05769v1, [48], [49], [45] = astra ROUND4 files.
Read: ESTABLISHED, [K], STRONG_REDUCTION, REVIEW_STRONG in full; [48] (from 48.2), [49], 45.1, 45.4, 45.8.2, 45.8.3, 48.5, 48.6; REVIEW_ASTRA_S3; REVIEW_ASTRA_GOWDY (Section 2, start of 3); lean/INDEX (Rigidity). In part: ROUND5_GOWDY, LEAN_RIGIDITY.
Published texts were read in the TeX source. Script: `review_kasner_scc/check.py`, `check.log`.
**PROVED** = argument here, not refereed. **CITED** = text opened and quoted.

**Link to WCC/SCC.** Strong censorship asserts inextendibility of the maximal development for generic data. [K] proves it for open sets of data, for continuous metrics, in the direction of the singularity only. No case is generic 3+1 vacuum without symmetry. Weak censorship is not touched.

## 0. Result

| item | verdict |
|---|---|
| Lemma 1 (rescaled limits) | **holds**; two small text repairs (2.1) |
| Proposition A (exclusion criterion) | **holds after a one-line repair** in Step 3 (2.2). Non-injective charts and the boost are treated correctly |
| Lemma 2(a), 2(b), 2(c) | **hold**. 2(b) was derived again line by line |
| Theorem 1 | **holds**, given [GPR] and [FR] |
| Corollary 1 | **holds** |
| Theorem 2(a) | **holds**, given [FRS]. The words "open set" need a repair (3.3). [FR] is **not needed** (4.2). Close to a corollary of [Li] and [FRS] |
| Theorem 2(b) | **holds, conditional** on Proposition 2 of STRONG_REDUCTION in its repaired form (one report, one review) |
| Theorem 3 | **holds**; [FR] is **not needed** |
| use of [FR] Theorem 19 | **correct in all three cases**; one hypothesis is missing in the quotation (3.2) |
| "every boundary point" | past exits: yes. **A stronger statement is true** and is proved in 5 |
| novelty | no source found that states Theorem 1, 2, or 3. Overlaps in Section 6 |

**No line fails without a repair.** The new observation is 4: the parts near Kasner (without symmetry and polarized) rest on the published paper [FRS] alone, without a preprint.
**Implication:** the results can enter the ledger at the level "one report, reviewed". **Verdict: good for the scalar, high-dimensional, and polarized cases; neutral for the conjecture in 3+1 vacuum.**

---

## 1. The cited texts

### 1.1 [FR], arXiv:2602.02373
- *Record.* Andrés Franco-Grisales, Hans Ringström, "Complete asymptotics in the formation of quiescent big bang singularities". v1 2 Feb 2026, v2 2 Mar 2026, "45 pages, minor corrections, updated references". The arXiv page shows no journal reference. *Method of production:* the text contains no statement about computer or AI assistance; the acknowledgments name two funders. The method is classical energy estimates.
- *Setting (Section 1.4).* "Let (Σ,h_ref) be a closed parallelisable Riemannian manifold of dimension n", global frame, equations of [GPR] Proposition 70, mean curvature k_II = t^{−1}, N > 0.
- *Theorem 19, verbatim:* "Consider a solution to (16)–(23) as described in Subsection 1.4. Assume, in addition, that V is a σ_V-admissible potential for some σ_V ∈ (0,1) and that the basic supremum assumptions, see Definition 17, are satisfied **with 3ε ≤ σ_V**. Then there is, for every ℓ ∈ ℕ₀, a constant C_ℓ such that
 (27a) t^{1−2ε}‖e‖_{C^ℓ}+t^{1−2ε}‖ω‖_{C^ℓ}+t^{1−ε}‖γ‖_{C^ℓ}+t^{1−ε}‖e⃗φ‖_{C^ℓ} ≤ C_ℓ, (27b) t‖k‖_{C^ℓ}+t‖e₀φ‖_{C^ℓ} ≤ C_ℓ, (27c) t^{1−3ε}‖e⃗N‖_{C^ℓ}+t^{−ε/2}‖N−1‖_{C^ℓ} ≤ C_ℓ hold for all ℓ ∈ ℕ₀ and all t ≤ t₀. Moreover, there are Φ̊,Ψ̊ ∈ C^∞(Σ) and, for every I,J ∈ {1,…,n}, K̊_IJ ∈ C^∞(Σ) such that (28a) ‖tk_IJ(·,t)−K̊_IJ‖_{C^ℓ} ≤ C_ℓt^{ε/4}, (28b) ‖t(e₀φ)(·,t)−Ψ̊‖_{C^ℓ}+‖φ(·,t)−Ψ̊ ln t−Φ̊‖_{C^ℓ} ≤ C_ℓt^{ε/4} hold for all ℓ ∈ ℕ₀, all I,J ∈ {1,…,n} and all t ≤ t₀."
 (I wrote the equation numbers and symbols in plain text.) Definition 17 adds t₀ ∈ (0,1] and that the solution exists on (0,t₀].
- *Proof.* I read Section 2 (the proof of Theorem 19) once in full. Structure: energies with the lapse identity and the momentum constraint; ∂_tE_ℓ ≥ −8t^{−1}E_ℓ − lower order; so E_ℓ ≤ C_ℓt^{−9} for every ℓ; interpolation with (25); integration of ∂_t(tk). I recomputed the constants of the sum (3 for the scalar field, 2 for k, 4 for γ, 7 for a_I) and the exponents of the last step. **No wrong step found.** The sub-critical condition is not used: γ_IJK is controlled at low order by (25a), and at high order any power t^{−9} is sufficient. Not checked: each product estimate, the algorithm of 2.4 term by term. Section 3 of [FR] is not used by [K]; I did not read it.

### 1.2 [GPR]
- Theorem 12: hypotheses (closed Σ, n ≥ 3, σ_p-admissible CMC data, |p_I−p_J| > ζ₀^{−1}, θ > ζ₁, V ≥ 0 admissible) as in [K]. "Sub-critical" is (15): p̊_I+p̊_J−p̊_K < 1 for all I, J, K with I ≠ J (K = I or J permitted). Convergence: ‖p_I(t)−p̊_I‖ and the same for Φ₀, Φ₁ ≤ Ct^σ in C^{k₀+1}. The CMC foliation statement gives (0,t₀]×Σ ≅ J^−(ι(Σ)) with Cauchy slices.
- Theorem 33 (repeated exponents): the same conclusions "with the following modifications: the p̊_I are only C⁰" and the C⁰ norm in the estimates. The proof says for the change in the degenerate case: "We leave the details of this modification to the reader." The needed part is short: t k_IJ is Cauchy at rate t^σ, and D(t) ≤ Ct₀^σ.
- Theorem 90 gives the bounds in terms of D+L_N+H_N ≤ Ct₀^σ, without distinctness. Lemma 100 (e, ω, k, e₀φ, N in C^{k₀+1}; γ, e⃗φ in C^{k₀}) and (147) follow for **both** theorems, because both proofs run through the same bootstrap assumption.

### 1.3 [FRS]
- Theorem 6.1, (6.3a): in W^{N₀,∞}: t^q|e−ẽ|, t^q|ω−ω̃|, t^q|γ|, t^q|e⃗ψ|, t^{q−σ}|e_In| ≤ Cα̊; in W^{N₀+1,∞}: t|k−k̃|, t^{−σ}|n−1| ≤ Cα̊. (6.4a): |tk_IJ−κ^∞_IJ| ≤ Cα̊t^σ in W^{N₀+1,∞}. (6.6): |q_I^∞−q̃_I| ≤ Cα̊. "N₀ ≥ 1 is a fixed positive integer (**we are free to choose N₀**)."
- Theorem 6.6: "the conclusions stated in Theorem 6.1 hold", for Σ₁ = T³, CMC data tr k = −1, X = ∂₃, max|q̃_I|+2σ < q < 1−2σ. The excluded background is flat Kasner.
- The theorem gives a solution on (0,1]×T^D. It does not state that this is all of J^−(Σ₁) in the maximal development. See 3.3.

---

## 2. Sections 4 and 5 of [K], line by line

### 2.1 Lemma 1

| step | verdict |
|---|---|
| 1 connection | **holds.** E_I = Te_I^i∂_i costs one spatial derivative and gains T^{2ε} |
| 2 curvature | **holds after repair:** ∂^m(V∘φ) contains powers of ln T. So the bound is O(T^{2σ_V}⟨ln T⟩^m), not O(T^{2σ_V}). It is still in 𝒞 |
| 3 derivatives | **holds.** Order: F before Riem at each order m, then the number of time slots. The Ricci identity gives only orders i+j = m−2. The contracted identity needs ∇₀Ric, which contains ∇₀F, already known. No time derivative of N appears |
| 4 charts | **holds.** E_j is a local diffeomorphism by the Jacobi equation. 45.8.3 uses its provisional coordinates for injectivity only, and injectivity is not claimed here |
| 5 limit | **holds after a change of words.** "The fields E_a have bounded covariant derivatives" is proved for the *first* derivative only (Tk, Tγ, E_I ln N). This is enough: E_a converges uniformly, and ∇E_a converges uniformly by the displayed formulas. So the limit frame is C¹, then smooth. Signs of the five formulas checked |

**The first flagged place (non-injective charts): closed for Lemma 1.** The statement about finite covers is correct for the same reason.

### 2.2 Proposition A

| step | verdict |
|---|---|
| 1 lift to normal time δ | **holds.** Continuation at y\* uses that E_j is a local diffeomorphism at y\* and that M̃ is Hausdorff |
| 2 formula H = Q(y∧·,y∧·) | **holds.** I derived it again, with the symmetry (D_aH)(b,y) = −H(a,b)/t. It costs two derivatives, C⁵ → C³ |
| 2 boost | **holds.** (G−η)(W,Z) = H(BW,BZ), y∧BW = ℓ∧²B(x∧W), ‖∧²B‖ = e^χ ≤ 2U⁰. So the factor is 2δ for each bivector, and no power of U⁰ remains. **The second flagged place is closed.** The Lean theorem `bivSq_le` is for dimension 4 only (`boost : Matrix (Fin 4) (Fin 4)`). For n ≥ 4 the one-line proof by singular values e^χ, 1, …, 1, e^{−χ} must be written |
| 3 chart, λ_j | **holds** |
| 3 "The axis has such a lift (Step 1)" | **one line missing.** Step 1 bounds the lift in y, not in \|x\| < 4. **Repair:** in y-coordinates deform the lift radially: from 0 along the radial segment to y(τ), then along the lift to y_j. All paths are timelike. At a first contact with \|x\| = 4 a path has x⁰ monotone from 0 to 1 and slope ≤ 1.1, so \|x\| < 2. Contradiction. ([48] 48.3 has this argument) |
| 3 openness and closedness of the lifting set | **holds.** This is the place where [K] asks for a second reader. Closedness: the lifts are in \|x\| ≤ 2. The set {\|x\| ≤ 2, ι∘E_j∘ℓ_jB_j(x) ∈ K}, K = the compact union of the curves σ_τ, is compact (M̃ is Hausdorff). Ψ_j is a local diffeomorphism on it, so lifts are equi-Lipschitz for fixed j, and a limit of lifts is a lift. The end point stays e₀, because the fibre over e₀ is discrete near e₀ |
| 3 F_j independent of the chain | **holds.** Convexity of the diamond keeps the chains timelike. A compact family of chains has one margin, so one j is sufficient |
| 3 lengths | **holds.** For (≤): the deformed curves stay in \|z\| ≤ 3, because z⁰ is increasing from a to b |
| 4 flatness | **holds** in every dimension. Lean `lorentz_of_dense` is for general n. Ae₀ = e₀, so A𝒟 = 𝒟 |
| 5 return | **holds.** Factors: R_G(e₀,E,e₀,E) = ℓ²R_h(U,E,U,E) = δ²R_h(L,E,L,E); Ric_G(e₀,e₀) = δ²Ric_h(L,L). (iii) is correct: L and the constant E ⊥ n span L^⊥ along y = rδL by the Gauss lemma. This is shorter than [49] |

**Signed form of Proposition A:** as in [K], with M̃ Hausdorff, dimension n+1 ≥ 3, and the repair above. No global hyperbolicity, field equation, or time orientation of M̃ is used.

### 2.3 Lemma 2
- Curvature formulas and signs checked (de Sitter as control).
- **(a)** holds. **(c)** holds: distinct exponents are nonflat; Lean covers it.
- **(b) holds.** Checked: the form is λD−D²−(Dn)⊗(Dn) on n^⊥, so rank(λD−D²) ≤ 1+2; the estimate 2λ−p_min ≥ 2+q; the case K = J is included in the hypothesis; m = 4: p₂ > 2a, p₂p₃+p₂p₄+p₃p₄ = a(1+a), concavity, the bounds a < 1/3 and a < 2/7. For 3 ≤ n ≤ 9 the case is empty in vacuum.
- *Numerical check* (own script, 25 sets for each n): smallest tidal norm at b = 1 is 0.53, 0.52, 0.51 for n = 10, 11, 12. For (−1/3,2/3,2/3) and n = axis it is 0. A value away from 0 is good. The author did not keep a script; this one is kept.

---

## 3. Theorems

### 3.1 Theorem 1, Corollary 1

| step | verdict |
|---|---|
| 1 exit runs to t = 0 | **holds** ([GPR] CMC foliation) |
| 2 x → x_∞ | **holds**: ∫t^{−1+2ε}dt < ∞ |
| 3, 4 | **hold**. (15) is strict, and Lemma 2(b) uses it at the limit point |
| Corollary 1 | **holds.** For V = 0, Δ−(\|k\|²+φ₁²) is an isomorphism, and the mean curvature of the new slice is exactly θ̄, as Theorem 33 requires. The same proof works for V ≠ 0 under [GPR] (28), \|k\|²+φ₁²−2V/(n−1) > 0 |

### 3.2 Use of Theorem 19, line by line

| use in [K] | hypotheses | verdict |
|---|---|---|
| Section 3, quotation | "3ε ≤ σ_V", Σ closed and parallelizable, t₀ ≤ 1 are missing | **add them.** All are true in (A), (B), (C) |
| (A) | ε = σ ≤ σ_V/3; [GPR] Lemma 100, (147) | **correct** (this is [FR]'s own use) |
| (B) | [FR] Remark 15 says it. Checked independently: Lemma 100 and (147) hold under the bootstrap assumption, without distinctness | **correct**, and not only by the remark |
| (C) | (25a) 3ε ≤ 1−q; (25b); (25c) ε ≤ σ, N₀+1 ≥ 2; (26) 2ε ≤ σ, from (6.4a) and κ^∞_IJκ^∞_IJ = 1; V = 0, ε < 1/3. [FRS] γ are connection coefficients; structure coefficients are linear in them. The sign of k is opposite | **correct** |
| Lemma 1 | (27), (28) | **correct** |
| Theorem 3 | (27c), (28a) at order 0 | **correct**, not needed (4.2) |

**The third flagged place is closed:** outside its main setting Theorem 19 is used within its hypotheses.

### 3.3 Theorem 2
- **(a) holds after two repairs.**
 1. *Exhaustion.* [FRS] does not state J^−(Σ₁) = (0,1]×T³. If a point of J^−(Σ₁) in the maximal development were missed, the smooth maximal development would be an extension of the slab with a past exit. Lemma 1, Lemma 2(c), and Proposition A exclude it. (Or: the Kretschmann scalar blows up by (6.9).) ∎
 2. *"The set of data is open in the set of polarized U(1)-symmetric data."* As written, Theorem 6.6 treats CMC data with tr k = −1 and with g₁₃ = g₂₃ = k₁₃ = k₂₃ = 0 in the standard coordinates of T³. (i) *Non-CMC data:* the slice given by the implicit function theorem is unique, so it is invariant under x³-translations and under x³ → −x³. So its data are again polarized. This sentence is missing. (ii) *Holonomy:* a hypersurface-orthogonal ∂₃ on T³ permits metrics h+g₃₃(dx³+a₁dx¹+a₂dx²)² with constants a₁, a₂. For (a₁,a₂) ≠ 0 small they are near Kasner and polarized in the geometric sense, but not in the coordinate sense. They live on a sheared lattice, and Theorem 6.6 does not contain them literally. **Signed wording:** *open in the set of smooth vacuum data on T³ that are independent of x³ and satisfy g₁₃ = g₂₃ = k₁₃ = k₂₃ = 0.*
- **(b) holds, given Proposition 2** (form of REVIEW_STRONG 2.2).
 - *Why (−1/3,2/3,2/3) needs more:* for L along the axis R(L,E,L,E) = 0 for all E ⊥ L on the whole null geodesic. So Proposition A does not exclude it.
 - *Embedding argument:* **holds.** Circle length: ∂_t ln√g₃₃ = Nk₃₃, so √g₃₃/T ~ T^{p̊₃−1} → ∞. Surface: injectivity radius < R without conjugate points gives a simple geodesic loop with one corner, in a disk U. Total rotation ≤ π+O(RT^ε), against 2π.
 - *Mechanism, checked again for this limit (outline).* At a point near the exit curve, Proposition A forces the limit direction of ∂_t to be an axis direction k = ∂_T±T^{1/3}∂_x (the only directions with (iii)). One chart diamond moves transversally by G-length δe^{−β} and turns the direction by ≤ Cεe^{−β}, ε = δ²+o(1). So along E_y the direction is parallel up to C(δ+o(1)) per unit length, for every boost. But ∇_{E_y}k = (2/3T)E_y. Contradiction for small δ.
 - Points x_∞ with p̊ ≠ this triple are distinct, and (a) applies. Correct.
- *Role of the background.* The special background is needed only at points x where p̊(x) is exactly the triple. Without Proposition 2, (b) holds for exits with x_∞ outside the closed set {p̊ = (−1/3,2/3,2/3)}.

### 3.4 Theorem 3
**Holds.** 45.1 derived again: d ln E/ds ≤ (E/n)·n(|a|+‖S‖)+|A|, E ds = n|dt|, d Vol = √|g̃|/(LE) dx. So V(t)exp(∫B) ≥ c > 0, against V ≤ Ct and tB → max|p̊_I| < 1. p̊_I < 1 from K = J. p̊_I = −1 would force the others to 0 and the sum to −1. Uniform by compactness.

---

## 4. A version without the preprint [FR]

> **Lemma 1′ [PROVED].** *Let L ≥ 7. Assume for t ≤ t₀, with some ε > 0: e, ω, γ, e⃗φ, e⃗N = O(t^{−1+ε}) in C^L; tk, te₀φ bounded in C^{L+1}; N−1 = O(t^ε) in C^{L+1}; tk_IJ → K̊_IJ, te₀φ → Ψ̊ uniformly; V = 0 (or T²V^{(m)}(φ) = O(T^ε) for m ≤ L+1). Then Lemma 1 holds with "bounded in C⁵, convergent in C⁴" in place of "each C^m".*

*Proof.* The connection coefficients of the rescaled frame are bounded in C^L (spatial derivatives), Riem_G in C^{L−1}, F in C^L. Each covariant derivative costs one spatial derivative: ∇^mRiem in C^{L−1−m}, ∇^mF in C^{L−m}. ∇^mRic contains ∇^mF at most. For m ≤ 6 this needs L ≥ 7. 45.8.3 obtains five derivatives of h in normal coordinates from ∇^mRiem, m ≤ 6. Steps 4 and 5 use order zero and one only. ∎

Proposition A needs C⁵ bounds and C² convergence only. So:

| statement | support |
|---|---|
| 4.1 No symmetry, data near a sub-critical Kasner(–scalar) solution on T^n (vacuum n ≥ 10; scalar field n ≥ 3) | [FRS] Theorem 6.1 with N₀ = 8. **No preprint** |
| 4.2 Theorem 2(a) | [FRS] Theorem 6.6 with N₀ = 8. **No preprint** |
| 4.3 Theorem 1 for [GPR] Theorem 12 or 33 with k₀ ≥ 8 | [GPR] Theorem 90, Lemma 100. No [FR]. (The thresholds ζ₁ and ε depend on k₀) |
| 4.4 Theorem 1 for smaller k₀ | [GPR] and [FR] |
| 4.5 Theorem 3 | order-zero bounds of [FRS] or [GPR]. No [FR] |

For 4.1 and 4.2 the last hypothesis of Lemma 1′ holds with ε = min(1−q, σ), and e⃗n = O(t^{−q+σ}). This is the version [K] says it "did not write". I recommend it as the main text.

---

## 5. What is covered at the boundary (item 7)

**Definition used in [K]:** a *past exit* is a smooth curve c:[0,1] → M̃, timelike also at s = 1, past directed on [0,1), with c([0,1)) ⊂ ι(M) and c(1) ∉ ι(M). This is ∂^−ι(M) of Galloway–Ling–Sbierski, Definition 3.1. No exit is omitted: each one reaches t = 0 with a limit x_∞, and the argument uses points of the curve itself, not a region that the curve could leave.

The possible gap: a point of ∂ι(M) that is a limit of points with t → 0, but is the end point of no past exit. It is empty:

> **Proposition B [PROVED].** *Let M be as in Theorem 1 or 2, so ∂^−ι(M) = ∅ for every extension. Then ι((0,t₀]×Σ) is closed in M̃. In particular no sequence x_k ∈ M with t(x_k) → 0 has ι(x_k) convergent in M̃. The x_k need not lie on a causal curve.*

*Proof.* Let ι(x_k) → p, x_k = (t_k,y_k), t_k ≤ t₀. If a subsequence has t_k ≥ c > 0, compactness of [c,t₀]×Σ gives p ∈ ι((0,t₀]×Σ). Suppose t_k → 0. Take a chart at p with g̃ close to η. Through ι(x_k) take the vertical timelike line, in the direction that is past for M at x_k, up to a fixed chart length a > 0. If it stays in ι(M), it is a past directed timelike curve of M that starts at time t_k and has proper length ≥ a/2. But such a curve has length ≤ ∫₀^{t_k}max N dt ≤ 2t_k → 0. So it leaves ι(M). Its first point outside is the end of a past exit. Contradiction. ∎

**So the exact statement is:** *every continuous extension attaches only through the other time direction: M̃\ι(M) has positive distance, in the sense of sequences, from the end {t → 0}.* An extension through the expanding direction is not excluded. Section 8 of [K] says this correctly. Theorem 3.6 of Galloway–Ling–Sbierski would exclude it under future timelike completeness, which no cited theorem gives. So "past inextendible" must not be shortened to "inextendible", and "strong censorship holds on an open set" must carry "in the direction of the singularity".

---

## 6. Prior work

**Channels.** arXiv interface (all records with "inextendibility", 60 by date to 18 Dec 2026; Sbierski; Miethke; "quiescent" with "big bang"; "strong cosmic censorship" with "Kasner"; "C⁰" with "big bang"); INSPIRE forward citations of [GPR] (34), [FR] (9), [FRS] (57), Miethke (7), Sbierski 2312.07443 (12), titles since mid-2025; seven web queries with the statement; GitHub (pull requests, issues, repositories, code); Zenodo (one query answered, three refused with code 429, also after a wait); Hexagon (two papers opened; its search page gave no readable list). MathSciNet and zbMATH: not searched.

**No source states Theorem 1, 2, or 3.** This is a search result, not priority.

| work | relation |
|---|---|
| **[Li], Theorem 10.3** | "Under any C¹ isometric embedding into a spacetime of the same dimension with continuous Lorentzian metric, no past inextendible causal curve of Theorem A has an accumulation point at its singular end." Its proof lists local assumptions: an integrable speed bound h(s) and, along each timelike curve, a sequence of centres "with smooth convergence … to a Kasner metric with distinct exponents". These hold in Theorem 2(a) by [FRS]. **So 2(a) is a corollary of [Li]'s local argument and [FRS], which nobody states in the texts that I found.** His proof is different (second variation of time separation). It is a second proof of the local criterion for 3+1 vacuum with distinct exponents. It uses the vacuum identity, and it does not cover Theorem 1 or 2(b) |
| Gunara 2607.14741**v2** (29 Dec 2026), Theorem 1.1 | **not cited in [K]; add.** Warped ends with an expanding direction; exactly diagonal metrics Σr^{2p_i}ℓ_i(x)^{−2}dx_i² with some p_j < 0, constant p_i, local concavity. Excludes arbitrary sequences, like Proposition B. No Cauchy data |
| Gunara 2609.11979**v2** | the title is now "Horizon Rigidity and Future Completeness in Homogeneous Einstein Spacetimes". The quoted sentence "Neither proves continuous inextendibility for general anisotropic all-positive Kasner-scalar asymptotics" is in v2, Section 11 |
| hexagon:2612.08052v1, Theorem 1.6 | local collars, a negative exponent, no Cauchy data. Permits p₂ = p₃. Whether it applies near (−1/3,2/3,2/3) was not checked; it needs coordinate asymptotics that [FR] gives for distinct exponents only |
| truth-mines pull request 1727 (GitHub) | C⁰∩W^{1,1}, 3+1, no symmetry, local integral conditions on the metric. **Overlaps with Theorem 3 in dimension 3+1**; probably applicable there. Says that the C⁰ case is open |
| Miethke 2408.05257; Sbierski 2312.07443, 2007.12049; Ling 2404.08257; Le 2507.23097, 2508.03263; Mosani 2606.25755; Mosani–Sämann–Solanki 2611.02133 | exact or symmetric metrics |
| Cacciatori–Ursino 2612.31023 (S³ Gowdy) | C² only |
| [FRS] Section 1.3 | "curvature-blowup shows that a C²-extension of the solution past the Big Bang is impossible"; C⁰ is discussed for Kerr only |

*Novelty status.* Theorem 1: not found; the new content is Lemma 1 without injectivity, Lemma 2(b), and the application. Theorem 2(a): not found as a statement, small distance from [Li]. Theorem 2(b): not found. Theorem 3: not found as a statement on data; the method is in 45.1 and, for 3+1, close to pull request 1727.

*Quotations in [K] Section 2 on 3+1 vacuum:* checked for [FRS] (three places), [GPR] Remark 19, Petersen 2609.20809, and Fournodavlos–Luk 2003.13591. All correct. "No open set is known" is a search statement and is marked as such.

---

## 7. Statements that I sign

1. **Theorem S1** (inputs: [FRS] Theorem 6.1). *Let n ≥ 3 and let K be a Kasner–scalar solution on (0,∞)×T^n with p_I+p_J−p_K < 1 for all I ≠ J, K (vacuum permitted; then n ≥ 10). All smooth solutions of the constraints sufficiently close to its data in some C^m norm have maximal developments with ∂^−ι(M) = ∅ for every extension with continuous metric. Proposition B holds.*
2. **Theorem S2** (inputs: [GPR] Theorems 12, 33, 90; [FR] Theorem 19 if k₀ < 8). Theorem 1 and Corollary 1 of [K].
3. **Theorem S3** (inputs: [FRS] Theorem 6.6). *Smooth vacuum data on T³, independent of x³, with g₁₃ = g₂₃ = k₁₃ = k₂₃ = 0, close to a Kasner solution with three distinct exponents: the same conclusion. The extension need not be symmetric. The set is open in this class, not in all vacuum data.*
4. **Theorem S4** (inputs: [FRS] Theorem 6.6, [FR] Theorem 19 or Lemma 1′, **and Proposition 2 of STRONG_REDUCTION in the form of REVIEW_STRONG 2.2**). The same near (−1/3,2/3,2/3).
5. **Theorem S5** (inputs: [FRS] or [GPR]). Theorem 3 of [K].

**Ledger.** All five may enter at the level **"one report, reviewed"** (note 2: a review is not an independent derivation). S4 must carry its extra dependence and stay below the others. For S3 the local criterion has a second proof in the literature ([Li]); the statement itself has one source. The two earlier examples (T¹⁰, S³) are special cases or have the same method; they are not independent sources.

| case | line |
|---|---|
| 3+1 vacuum, no symmetry | **does not close** |
| vacuum n ≥ 10, open set, singular direction, continuous metric | **closes** (S1, S2) |
| 3+1 scalar field, open set, singular direction | **closes** (S1, S2) |
| 3+1 vacuum polarized U(1), distinct exponents, singular direction | **closes** in the class (S3) |
| the same near (−1/3,2/3,2/3) | **closes**, conditional on Proposition 2 (S4) |
| C² form of all of these | **already known** |
| expanding direction, any case | **does not close** |

---

## 8. Lines of [K] to change
- 14 to 17, 197, 209: add the support without [FR] (Section 4).
- 72: add "3ε ≤ σ_V, Σ closed and parallelizable, t₀ ≤ 1".
- 108: logarithms. 114: "first covariant derivatives".
- 137, 254: Lean covers the bivector bound in dimension 4 only.
- 147: the bound |x| < 4 for the lift of the axis.
- 200, 214: exhaustion in case (C). 201: add Proposition B.
- 212: the class in which the set is open; non-CMC polarized data; holonomy.
- 38 to 49: add Gunara 2607.14741v2. 246: say that 2(a) follows from [Li]'s local argument and [FRS].

## 9. Not checked, and likely places for an error
1. Not checked: the proofs of [GPR] and [FRS]; Section 3 of [FR]; the proof of [Li] beyond Theorem 10.3; the Lean files (no build); the proofs of hexagon:2612.08052 and pull request 1727; Ringström's book for Cauchy stability.
2. Lemma 1′: the count of derivatives (L ≥ 7) follows 45.8.2 and 45.8.3. A larger L costs nothing, because N₀ and k₀ are free.
3. S4: the re-derivation in 3.3 is an outline. The adaptive path of Proposition 2 has one review.

# Referee report: `FRSBounds₂` and `Flrw.Gen.no_big_bang_point_U1_all'` (2026-12-31)

One referee (AI), one session. No Lean run: the `.lean` files were read. [FRS] = Fournodavlos–Rodnianski–Speck, arXiv:2012.05888v2; I downloaded the TeX source again. Equation numbers are those of REVIEW_LEAN_U1.md. **A** = right-hand side Cα̊ in Lean; **𝖠** = exponent of the high-order time weight in the source. The order-zero fields (`FRSBounds`) were compared in REVIEW_LEAN_U1.md and are not repeated.

**Link to WCC/SCC.** Strong cosmic censorship for vacuum data. The theorem is the singularity half (extensions with continuous metric) for vacuum data on T³ with **one** symmetry (polarized U(1)), near nonflat Kasner data, conditional on [FRS]. It says nothing on data without symmetry, on t → ∞, or on weak censorship.

## 1. The source

| item | text of the source |
|---|---|
| norm | "‖v‖_{W^{M,∞}(Σ_t)} := Σ_{\|ι\|≤M} ‖∂^ι v‖_{L^∞(Σ_t)}", "∂^ι is the corresponding operator involving repeated differentiation with respect to the transported spatial coordinate vectorfields {∂_i}"; L^∞ is the essential supremum over T³ (Section "Sobolev norms of the reduced variables") |
| tensors | componentwise, scalar functions: "‖ω−ω̃‖_{W^{M,∞}} := Σ_{I,i}‖ω_i^I−ω̃_i^I‖_{W^{M,∞}}", the same for k_IJ (frame components) |
| background | ñ = 1, ω̃_i^I = t^{q̃_I}δ_i^I, k̃_IJ = −(q̃_I/t)δ_IJ |
| (6.3a), all t ∈ (0,1] | Σt^q‖e_I^i−ẽ_I^i‖_{W^{N₀,∞}} + Σt^q‖ω_i^I−ω̃_i^I‖_{W^{N₀,∞}} + Σt^q‖γ_IJB‖_{W^{N₀,∞}} + Σt‖k_IJ−k̃_IJ‖_{W^{N₀+1,∞}} + (scalar field) + t^{−σ}‖n−1‖_{W^{N₀+1,∞}} + Σt^{q−σ}‖e_In‖_{W^{N₀,∞}} ≤ Cα̊ |
| (6.3b), all t ∈ (0,1] | Σt^{𝖠+q}‖ω_i^I−ω̃_i^I‖_{Ḣ^N} + … + Σt^{𝖠+1}‖k_IJ‖_{Ḣ^N} + … + t^𝖠‖n‖_{Ḣ^N} + … ≤ Cα̊ |
| parameters (Theorem 6.1) | "N₀ ≥ 1 is a fixed positive integer (we are free to choose N₀)"; 𝖠 "sufficiently large in a manner that depends on D and the parameters q and σ"; N "sufficiently large in a manner that depends on N₀, 𝖠, D, q, and σ"; α̊ "sufficiently small in a manner that depends on N, N₀, 𝖠, D, q, and σ" |
| constant | "there exists a constant C = C_{N,N₀,𝖠,D,q,σ}" |
| α̊ | Σ‖g̊_ij−δ_ij‖_{H^{N+1}(T³)} + Σ‖k̊_ij+q̃_iδ_ij‖_{H^N(T³)} (vacuum), T³ = [−π,π]³ |
| Theorem 6.6 | background with "Σq̃_I = Σq̃_I² = 1, max q̃_I < 1" (6.9); "polarized U(1)-symmetric initial data" for the vacuum equations with "the CMC condition tr k̊ = −1"; "Assume that the parameters N, N₀, 𝖠, q, σ, α̊ satisfy the assumptions of Theorem 6.1", with 0 < 2σ < 2σ+max\|q̃_I\| < q < 1−2σ (6.10); "Then the conclusions stated in Theorem 6.1 hold" |

- **N₀.** Each integer N₀ ≥ 1 is permitted, so N₀ = 2 is. N, C, and the bound for α̊ then depend on this choice.
- **Weights.** The weight of each term is the same for all orders up to N₀ (or N₀+1). There is no loss t^{−δ} per derivative at low order. The loss is in (6.3b), t^{−𝖠}, at order N only.
- **Smallness.** The Lean A is one number that bounds each term of (6.3a). It stands for Cα̊. C does not depend on α̊.

**Item 1: the quotations in LEAN_U1_2.md, 2.1, agree with the source. Holds.**

### 1.1 Is (6.3a) proved at orders 1 and 2 with these weights?
I read the statements on which the orders N₀ and N₀+1 depend (not the complete energy estimates).
- The low-order proposition (Section 5, "Integral inequality for the low order solution norms") bounds Q², which contains [t∂^ι(k−k̃)]² for |ι| ≤ N₀+1 and [t^q∂^ι(ω−ω̃)]² for |ι| ≤ N₀. The error terms at order N₀+1 for k are ≤ Ct^{−1+σ}𝔻(t), which is integrable. So t∂^ι(k−k̃) is bounded without a loss.
- These error terms contain n at order N₀+3 and γ at order N₀+2. The source gets them by interpolation with order N, with a loss t^{−δ𝖠}, δ → 0 for N → ∞. The loss is absorbed in t^σ. This is the reason for "N sufficiently large". The interpolation lemma is stated for N ≥ N₀+4+⌊D/2⌋, so N ≥ 7 for N₀ = 2, D = 3.
- The lapse: the maximum principle for ∂^ι(n−1), |ι| ≤ N₀+1, gives ‖n−1‖_{W^{N₀+1,∞}} ≲ t^σ𝔻(t).
- In the polarized U(1) case only the estimate for the structure coefficients changes; the orders do not.

## 2. The added fields of `FRSBounds₂`

`vc t x` = (t,x). `pd j f x` = `fderiv ℝ f x (Pi.single j 1)` = ∂_jf(x). `pd l (pd j f)` = ∂_l∂_jf. Functions on T³ are read as periodic functions on ℝ³; the derivatives agree. For C² functions each field for all x is equivalent to the bound of the essential supremum.

| field | exact assertion, all t ∈ (0,1] | source | verdict |
|---|---|---|---|
| `reg_ω` | x ↦ ω_i^I(t,x) is C² | (6.3a) and (6.3b): ω_i^I(t,·) ∈ H^N(T³). H^N ⊂ C² for N > 3/2+2, so for N ≥ 4; the source has N ≥ 7 | **implied** |
| `reg_k` | x ↦ k_IJ(t,x) is C² | the same, from t^{𝖠+1}‖k_IJ‖_{Ḣ^N} | **implied** |
| `reg_N` | x ↦ n(t,x) is C² | the same, from t^𝖠‖n‖_{Ḣ^N} | **implied** |
| `ω_bd1` | t^q\|∂_jω_i^I\| ≤ A | second term of (6.3a), \|ι\| = 1 ≤ N₀; ∂_jω̃ = 0 | **implied** |
| `ω_bd2` | t^q\|∂_l∂_jω_i^I\| ≤ A | the same term, \|ι\| = 2 ≤ N₀. This needs **N₀ = 2** | **implied** |
| `k_bd1` | t\|∂_jk_IJ\| ≤ A | fourth term, \|ι\| = 1 ≤ N₀+1; ∂_jk̃ = 0 | **implied** |
| `k_bd2` | t\|∂_l∂_jk_IJ\| ≤ A | fourth term, \|ι\| = 2 ≤ N₀+1 | **implied** |
| `N_bd1` | t^{−σ}\|∂_jn\| ≤ A | lapse term, \|ι\| = 1 ≤ N₀+1 | **implied** |
| `N_bd2` | t^{−σ}\|∂_l∂_jn\| ≤ A | lapse term, \|ι\| = 2 ≤ N₀+1 | **implied** |

**No field is stronger than the source.** Points where an error was possible:
- *Powers of t.* The weights q, 1, −σ are those of (6.3a) at every order used. No field assumes a better power.
- *Constant.* The left side of (6.3a) is a sum of nonnegative terms. Each term, and each derivative in it, is ≤ Cα̊. The same A can be used in all fields.
- *Mixed derivatives.* For l = j and l ≠ j, ∂_l∂_j is one ∂^ι with |ι| = 2 (order of the derivatives is irrelevant for C²).
- *Frame derivatives.* The source states coordinate derivatives. No passage from e_I to ∂_i is made, and none would be sufficient. From order zero only, ∂_in = Σω_i^Ie_In gives |∂_in| ≤ 3(1+A)A t^{σ−2q}, which is unbounded, because q > 2/3 for every nonflat vacuum solution. The separate term ‖n−1‖_{W^{N₀+1,∞}} is necessary.
- *Transported coordinates.* The x^i are constant along ∂_t (zero shift), so all norms use one fixed coordinate system. No commutator occurs in the comparison. The Lean fields contain no statement on ∂_t∂_jω.
- *Uniformity for t → 0.* The six bounds are uniform in (0,1] with their weights. The three regularity fields are statements for each fixed t. The source has no uniform C² bound beyond (6.3a), and Lean does not assume one. W^{2,∞} alone would give C^{1,1} only, so (6.3b) is needed for C².
- *Tensors.* k_IJ and ω_i^I are differentiated as scalar functions, in the source and in Lean.

### 2.1 Where the fields are used; weaker fields that are sufficient
The fields are used in `N_Bd1`, `tk_Bd1`, `ω_Bd1` (file `U1All.lean`), and only if q̃₃ > 0. If q̃₃ < 0 the proof uses `FRSBounds` only.
- `ω_bd1`, `ω_bd2`, `reg_ω`: at t = 1 only. There the source proves more: ‖e̊_I^i−δ_I^i‖_{H^{N+1}} ≲ α̊ for the data (proof of the lemma that bounds the initial norms by Cα̊, Section "The near-Kasner smallness condition"), hence the same for ω. So `ω_bd2` at t = 1 holds also for N₀ = 1, and **N₀ = 1 is sufficient for the Lean proof** with this weaker field. LEAN_U1_2 is correct that N₀ = 2 enters through `ω_bd2` only.
- `k_bd1`, `k_bd2`, `N_bd1`, `N_bd2`: Lean replaces them by a bound B = 1+A for t∂k, t∂²k, ∂n, ∂²n. The proof does not use that these are small. Any constant independent of t is sufficient; A₀ does not depend on it. Only the order-zero fields must be small.
- Of the second derivatives only ∂_l∂_a is used, a = direction of the negative exponent.
- A loss t^{−δ} in `k_bd2` is not permitted by the present lemmas (`Bd1 a (Ioc 0 1) 0`). The source has no loss, so this is not a gap.

**Item 2: holds, without a repair.**

## 3. The smallness condition
- *Lean.* `no_big_bang_point_U1_all`: 3600A ≤ |q̃_I| and 3600A ≤ 1−q̃_I for all I. `…_all'`: A₀ = B/3600, B = min_I min(|q̃_I|, 1−q̃_I). B > 0: no exponent of a nonflat vacuum solution is 0 or 1 (`exp_ne_zero`; checked by hand: x+y = x²+y² = 1 gives xy = 0). A₀ depends on q̃ only, not on q, σ, Λ, N. The chain in the proof is correct: ε = min(−q̃_a, 1−q̃_I)/150 and 24A ≤ ε follow from 3600A ≤ B; the deviation of −tnk from diag(q̃) is ≤ 3A ≤ ε/8.
- *Source.* q, σ with (6.10) exist, because max|q̃_I| < 1. Fix in this order: q̃, then q, σ, N₀ = 2, 𝖠, N, then C and the bound ε₁ of Theorem 6.6. Put ε(q̃,N) = min(ε₁, A₀(q̃)/C). C does not depend on α̊, so ε(q̃,N) > 0. If α̊ < ε(q̃,N), then `FRSBounds₂` holds with A = Cα̊ ≤ A₀.
- *No circularity.* The Lean quantifiers are "∃A₀ for all q, σ, A, …". So q and σ can be fixed before A₀ is compared with C.

> **Consequence.** *For each nonflat vacuum exponent triple q̃ there is N*(q̃) such that for each N ≥ N*(q̃) there is ε(q̃,N) > 0 with the following property. Let (g̊,k̊) be vacuum data on T³ = (ℝ/2πℤ)³, tr k̊ = −1, with components independent of x³ and g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ = 0, and α̊ = Σ‖g̊_ij−δ_ij‖_{H^{N+1}} + Σ‖k̊_ij+q̃_iδ_ij‖_{H^N} < ε(q̃,N). Then the conclusion of the Lean theorem holds for the solution on (0,1]×T³.*

This is a full neighborhood of the Kasner datum in the class, in the topology of the source. ε and N* are not uniform: A₀ → 0 at the three flat points of the Kasner circle.

**Item 3: holds.**

## 4. The set of data and the wording
Let 𝒟 be the class of data in the box above (without the bound for α̊).
- REVIEW_LEAN_U1.md, Section 5, is confirmed, and now holds for all backgrounds: for each nonflat q̃ the covered set is relatively open in 𝒟 and contains the Kasner datum. The union over all nonflat q̃ is relatively open in 𝒟 for the C^∞ topology. It is not open in all vacuum data, nor in all U(1)-symmetric data. No density or genericity in 𝒟 is proved.
- **A restriction that the texts do not state.** Theorem 6.6 is stated for one torus, T³ = [−π,π]³, and for backgrounds with g̃ = Σ(dx^I)² at t = 1. The periods of an exact Kasner solution are free parameters; a change of the time unit removes one of them only. So "every nonflat Kasner solution" means literally: *every exponent triple, on the torus with periods 2π, in the normalization of the source*. The Lean theorem has arbitrary periods Λ_j, but the source supplies `FRSBounds₂` for this torus (and its quotients and scalings).
- *Extension to all rectangular tori* (derived here, one derivation, not in the source and not in Lean). Put t = t₀s and divide the metric by t₀². The Kasner solution with periods Λ_j has at s = 1 the periods Λ_jt₀^{q̃_j−1}, which tend to 0 for t₀ → ∞, because q̃_j < 1. Choose integers n_j with c_j = n_jΛ_jt₀^{q̃_j−1}/2π → 1. On the n₁n₂n₃-fold covering torus, in coordinates with periods 2π, the datum is g_ij = c_j²δ_ij, k_ij = −q̃_jc_j²δ_ij, so α̊ → 0. Fix t₀ with α̊ < ε/2. By continuous dependence on the compact time interval between t = 1 and t = t₀, data near the Kasner datum with periods Λ_j (C^∞ topology) give α̊ < ε on the cover. By uniqueness the solution is invariant under the covering group. So `FRSBounds₂` holds with periods 2π/n_j, and the Lean theorem applies. With this step the words "every nonflat Kasner solution on a rectangular T³" are correct as a paper statement. A second reader has not read it.
- Not covered literally: sheared lattices.
- The conclusion concerns limits of points with t → 0. "Inextendible" without this restriction is not permitted (t → ∞ is open). "No continuous extension through the singularity" is permitted if it is explained by the precise sentence.
- The class 𝒟 contains data with two symmetries (polarized Gowdy). That it contains data with exactly one symmetry near each Kasner datum is expected and is not shown in the repository.

**Item 4: holds after stated repair** (name the class; name the torus and the normalization, or cite the extension above).

## 5. Concurrent work and novelty
I opened the three texts again. Two of them are declared as primarily AI-generated and not checked by a human; I did not check their proofs.

**Gunara**, arXiv:2607.14741v2, Lemma 3.11 (confinement of a short orbit of a flow of conformal maps), has the mechanism of the case q̃₃ < 0; his Theorem 1.1 covers warped products, and diagonal metrics Σr^{2p_i}ℓ_i(x)^{−1}dx_i² with constant p_i and concave ℓ_i, not the metrics of [FRS]. **Li**, hexagon:2612.05769, Theorem 10.3, excludes accumulation points of past inextendible causal curves for his oscillatory solutions; its proof states local hypotheses, with rescaled smooth limits "to a Kasner metric with distinct exponents". **Tanaka**, hexagon:2612.08052, Theorem 1.6, reports a Lean theorem for collars Στ^{α_i(x)+α_j(x)}A_ij dx^idx^j, α₁ < 0, with A_ij convergent to a positive definite limit. None of the three states the result for the solutions of [FRS], and [FRS] itself claims C² inextendibility only. But the result is near to them. In a block with two separated exponents, (6.4a) and a Levinson-type asymptotic integration should give Tanaka's form in the coordinates of Lemma U; this would give, on paper, the exclusion of end points of timelike curves for all backgrounds except those with q̃₁ = q̃₂ (exponents (2/3,2/3,−1/3), negative along x³). I made this derivation as a sketch only. What is in the present theorem and not in the three texts: the passage from the bounds (6.3a) to inextendibility, without the existence of rescaled limits of the metric components; one statement for all backgrounds, including the one with q̃₁ = q̃₂; arbitrary sequences and C¹ embeddings together with these solutions; and the machine check of this passage. **Status: a new application with a machine check, near to concurrent work; not a new method.** A "first" claim is not supported. My search in this run was limited to these texts and [FRS].

**Item 5: holds**; add the remark on Tanaka's theorem to LEAN_U1_2.md, Section 4.

## 6. Summary

| item | verdict |
|---|---|
| 1. quotations, norms, N₀, meaning of A | **holds** |
| 2. `reg_ω`, `reg_k`, `reg_N`, `ω_bd1`, `ω_bd2`, `k_bd1`, `k_bd2`, `N_bd1`, `N_bd2` | **each implied**; holds |
| 3. smallness, quantifiers, neighborhood | **holds** |
| 4. set of data, wording | **holds after stated repair** (class; torus and normalization) |
| 5. novelty | **holds** as "application and machine check" |

**May the project state the theorem for every nonflat Kasner background? Yes, in these words:** *"Machine-checked, conditional on Theorem 6.6 of Fournodavlos–Rodnianski–Speck (arXiv:2012.05888) with N₀ = 2: for every triple of nonflat vacuum Kasner exponents, polarized U(1)-symmetric CMC vacuum data on T³ = (ℝ/2πℤ)³ that are sufficiently close, in the norm of that theorem, to the Kasner data at t = 1 have a solution on (0,1]×T³ such that in every extension with continuous Lorentzian metric no point outside the solution is a limit of points with t → 0."*

The sentence uses, outside Lean, the correspondence of a chart of an extension with `TorusChart` (REVIEW_LEAN_U1.md, Section 3).

**Lines to change.** README.md, table row of `no_big_bang_point_U1_all'`: replace "(the second-derivative bounds not yet by a second reader)" by a reference to this file, and add "on the torus of the source". ESTABLISHED_2.md, last entry of the Lean list: the added fields now have a second reader; add the torus and normalization. lean/INDEX.md, last "Not verified" list of this section: delete the last sentence. LEAN_U1_2.md: Sections 1 and 6, add the torus; Section 4, add the remark on Tanaka.

**Implication:** the published Lean statement assumes nothing that the source does not prove; the public claim is correct for the class named above. **Verdict: good for the class with one symmetry; neutral for the conjecture without symmetry.**

## 7. Not checked
The energy estimates and the local existence theory of [FRS]; the JAMS version; a Lean build or `#print axioms` (`lean/Flrw` contains no `sorry`, `axiom`, or `native_decide` by text search); the Lean proofs of `ode_upper`, `ode_lower`, `exists_flow`, and `kasnerOn_of_columns` line by line (the calls in `U1All.lean`, and the statements and proofs of `system_decay` and `coord_of_columns`, were read); the proofs and the Lean code of Gunara, Li, and Tanaka; the sketch in Section 5 on Tanaka's form.

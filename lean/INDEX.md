# Lean index: headline theorems and their unproved hypotheses (2026-12-30)

Entry point: `lean/Censorship/Index.lean` (since 2026-12-31 a small root; the headline statements are in `lean/Censorship/<library>.lean`, see 5.7.5). Build: `cd lean && LEAN_NUM_THREADS=2 lake build Censorship`.

Lean checks that each conclusion follows from the listed hypotheses. It does not check that the definitions describe gravity.

## 1. How to read the tables

1.1 The column "assumed" gives the numbers of the hypothesis groups in Section 3. "None" means that the statement has no hypothesis about the model. Ordinary parameter conditions (for example ρ < 1) stay in the statement column.

1.2 No project file declares an `axiom`. So every input is a theorem argument, a `structure` field, or a definition.

## 2. Headline theorems

### 2.1 Interior (stability near the echoing solution, abstract form)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Interior.existence` | `Interior/Theorems.lean` | For each small admissible datum there is a correction b = O(‖f‖²) such that the orbit decays like rⁿ, r < 1. | 3.1 |
| `Interior.lipschitz` | `Interior/Theorems.lean` | b is unique and Lipschitz in f with constant O(ε). r < 1. | 3.1, 3.2 |
| `Interior.graph` | `Interior/Theorems.lean` | The decaying small data are exactly the graph of a function β. r < 1. | 3.1, 3.2, 3.3 |
| `Interior.reduced_main` | `Interior/Levels2.lean` | The three statements above, from a shorter list, for all large n. ρ < 1. | 3.4 |
| `Interior.theoremA` | `Interior/TheoremA.lean` | The data whose orbit obeys bounds b n ≤ B rⁿ form a closed set that meets each line in direction y at most once. It is nowhere dense and shy. | 3.1, 3.2, 3.8 |
| `Interior.theoremA_bounded` | `Interior/TheoremA.lean` | The same for r ≥ 1 and all data whose orbit stays in a small ball. No rate. | 3.1, 3.2, 3.8 |
| `Interior.theorem4` | `Interior/Theorem4.lean` | Parameters θ = O(‖f‖) can be tuned such that the orbit decays. r < 1. | 3.1, 3.9 |

### 2.2 Spectral (discrete spectrum, symmetry slice, energy estimates)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Spectral.exists_spectral_projection` | `Spectral/Projection.lean` | A bounded operator with the two-norm estimate has a finite-rank spectral projection for \|z\| ≥ ρ. | 3.5 |
| `Spectral.QCAt.finite_spectrum` | `Spectral/Discrete.lean` | It has finitely many spectrum points with \|z\| ≥ ρ. | 3.5 |
| `Spectral.Reduced₀.existence` | `Spectral/Radii.lean` | In each interval (ρ₀,ρ₁), ρ₁ ≤ 1, there is a rate ρ with existence. | 3.6 |
| `Spectral.Reduced₀.main` | `Spectral/Radii.lean` | The same with existence, Lipschitz dependence, and graph. | 3.6, 3.7 |
| `Spectral.fields_of_energy` | `Spectral/Energy.lean` | An energy inequality and two product estimates imply the estimates (5.4), (5.5), (5.8). | 3.11 |
| `Spectral.tube_theorem` | `Spectral/Tube.lean` | Data that stay near the symmetry orbit of solution 1 meet each line in direction y at most once. The set is nowhere dense and shy. 2r₀ ≤ r. | 3.1, 3.2, 3.10 |

### 2.3 Assemble (from the estimates to probability zero)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Assemble.stable_set` | `Assemble/Main.lean` | Existence, Lipschitz dependence, and graph at a rate ρ in (ρ₀,ρ₁), ρ₁ ≤ 1. | 3.6, 3.7 |
| `Assemble.thin` | `Assemble/Main.lean` | The bad set (orbit stays near the symmetry orbit for all time) lies in a closed set that meets each line in direction y at most once. ρ₁ > 1. | 3.6, 3.7, 3.12 |
| `Assemble.main` | `Assemble/Main.lean` | The bad set is nowhere dense, shy, and null for every translate of a Gaussian measure with y in its Cameron–Martin space. | 3.6, 3.7, 3.12, 3.13 |
| `Assemble.null_noise` | `Assemble/Main.lean` | A subset of a closed line-thin set has probability zero for noise z(w) + t·y with t independent and atomless. | none (the set condition is an argument) |
| `Assemble.null_gaussian` | `Assemble/Main.lean` | The same for Gaussian noise. | 3.13 |
| `Assemble.Example.thin_example` | `Assemble/Example.lean` | A linear example satisfies all hypotheses of `thin`. So they are consistent. | none |

### 2.4 Certificates (fourth-order results, spherical model)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Certificates.solution_exists_unique` | `Certificates/Main.lean` | For C¹ data s·h with \|s\| < 1/(400000(L+1)) a regular solution exists, with unique K and h. | 4.1 (definition) |
| `Certificates.small_data_positivity` | `Certificates/Main.lean` | The solutions exist and 1 − e^(−K(1,1)) = s²K₂ + s⁴W + O(s⁶) with W ≥ (3/20)K₂². h is C¹. | 4.1 |
| `Certificates.above_quadratic` | `Certificates/Main.lean` | If K₂ > 0, then for small s ≠ 0 the blueshift exceeds s²K₂ + (s²K₂)²/10. | 4.1; a solution family (supplied by `small_data_positivity`) |
| `Certificates.two_fields` | `Certificates/Main.lean` | The same expansion for two fields. The α²β² coefficient E₁ is at least (1/30)K₂(f)K₂(g). | 4.1 |
| `Certificates.fourth_order_positivity` | `Certificates/Target.lean` | The expansion and W ≥ (3/20)K₂², for a given solution family. | 4.1; a solution family |
| `Certificates.expansion` | `Certificates/Target.lean` | K(1,1) = s²K₂ + s⁴K₄ + O(s⁶). | 4.1; a solution family |
| `Certificates.raymean_solutions` | `Certificates/RayMean.lean` | ½κ − K − T = s⁴A + O(s⁶) with A ≥ (13/20)K₂² + (157/519)∫E². | 4.1, 3.14 |
| `Certificates.raymean_two_solutions` | `Certificates/RayMean.lean` | The two-field form, with A ≥ (31/30)K₂(f)K₂(g). | 4.1, 3.14 |
| `Certificates.system_exists` | `Certificates/Existence.lean` | The multi-field system has a solution for small data. | 4.1 |
| `Certificates.system_unique` | `Certificates/Existence.lean` | That solution is unique. | 4.1 |
| `Certificates.reduction` | `Certificates/Reduction.lean` | K₄ − K₂²/2 = W₄ for Lipschitz data. | 4.2 |
| `Certificates.theorem_B` | `Certificates/FourthOrder.lean` | W₄ ≥ (3/20)K₂² for every admissible profile g. | 4.2 |
| `Certificates.theorem_B_data` | `Certificates/FromData.lean` | The same for Lipschitz data h. | 4.2 |
| `Certificates.raymean_theorem_1` | `Certificates/FourthOrder.lean` | W₄ + K₂²/2 − S ≥ (13/20)K₂² + (157/519)∫E². | 4.2 |
| `Certificates.TwoField.theorem_C` | `Certificates/TwoFieldSum.lean` | E₁(f,g) ≥ (1/30)K₂(f)K₂(g). | 4.2 |
| `Certificates.TwoField.raymean_two_fields` | `Certificates/TwoFieldSum.lean` | E₁ + K₂K₂′ − ∫EE′ ≥ (31/30)K₂K₂′. | 4.2 |
| `Certificates.onecone_lemma_1` | `Certificates/OneConeLink.lean` | Φ ≥ (3/20)κE + (1/5)E² on one cone. | 4.2 |
| `Certificates.flat_solution` | `Certificates/OneConeLink.lean` | Flat space satisfies `BondiSolution`. | none |

### 2.5 Countable (echoing and entropy)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Countable1.countable_of_echoing` | `Countable/Echoing.lean` | Only countably many amplitudes on a line have a non-monotone echoing profile with given ρ, β. | 3.15, 3.16 |
| `Countable1.countable_of_countably_many_pairs` | `Countable/Echoing.lean` | The same for countably many pairs (ρ,β). | 3.15, 3.16 |
| `Countable1.entropy_bound` | `Countable/Dimension.lean` | Naked labels have dimension ≤ h, and amplitudes have dimension ≤ h/β under a growth bound. | 3.15, 3.17 |
| `Countable1.not_right_continuous` | `Countable/Examples.lean` | (X) and (E_c) do not imply right continuity of v_*. | none (counterexample) |
| `Countable1.sharp_line` | `Countable/Examples.lean` | An abstract example satisfies (X), (E_c) on an interval of amplitudes. | none |
| `Countable1.sharp_nonmonotone` | `Countable/Examples.lean` | Its blueshift is not monotone in every dyadic block. | none |

### 2.6 Prevalence ("almost every perturbation")

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Prevalence.SmoothNoise.null` | `Prevalence/SmoothNoise.lean` | Noise of any strength a > 0 gives the set probability zero. | 3.18 |
| `Prevalence.SmoothNoise.shifted` | `Prevalence/SmoothNoise.lean` | The same with a Cameron–Martin base datum. | 3.18 |
| `Prevalence.step4` | `Prevalence/SmoothNoise.lean` | The law of the dilated noise is absolutely continuous with respect to the rescaled noise. | 3.18.3 (its inputs are arguments) |
| `Prevalence.ae_amplitude` | `Prevalence/SmoothNoise.lean` | If almost every amplitude line meets A in a null set, then almost every amplitude gives probability zero. | the line condition |
| `Prevalence.countable_amplitude` | `Prevalence/SmoothNoise.lean` | With countable line sections, only countably many amplitudes give positive probability. | the line condition |
| `Prevalence.fast_growth_null` | `Prevalence/SmoothNoise.lean` | Fast-growth amplitudes on a line form a null set. | 3.15 |
| `Prevalence.CMPair.translate_null` | `Prevalence/Gaussian.lean` | Null line sections in a Cameron–Martin direction give Gaussian measure zero for every translate. | 3.13 |
| `Prevalence.CMPair.quasiInvariant` | `Prevalence/Gaussian.lean` | Cameron–Martin theorem, one direction. | 3.13 |
| `Prevalence.chart_closed_shy` | `Prevalence/Probe.lean` | A chart preimage that meets each line once is closed, nowhere dense, and shy. | the line condition |
| `Prevalence.chart_random` | `Prevalence/Probe.lean` | Random data with atomless conditional laws miss the set almost surely. | the line condition |
| `Prevalence.not_shy_line_once` | `Prevalence/NotShy.lean` | "At most once on each line through 0" does not imply shy. | none (counterexample) |

### 2.7 Nontrap (the inequality j > 0)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Nontrap.jN_lower` | `Nontrap/Main.lean` | The truncated 100-term function satisfies j ≥ 0.094. | none |
| `Nontrap.abs_j_sub` | `Nontrap/Main.lean` | Truncation bound for j with summable coefficient differences and μ > 0. | none |
| `Nontrap.j_lower` | `Nontrap/Main.lean` | j ≥ 0.0939 for every function within the stated distance of the data file. | 3.19 |

### 2.8 Older libraries

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `KerrW1s.lemma_3_2` | `KerrW1s/Assembly.lean` | Averaged holonomy bound on curvature outside a small set. | 3.20 |
| `KerrW1s.lemma_3_2_geom` | `KerrW1s/Geom.lean` | The same, with curvature defined from the connection. | 3.20 |
| `KerrW1s.corollary_3_3_combined_geom` | `KerrW1s/Corollary.lean` | \|D\| ≤ ε r^((1−1/s)/4) outside a set whose measure tends to zero. s > 1. | 3.20 |
| `KSelfSimilar.translation_not_multiple_of_out` | `KSelfSimilar/Coeff.lean` | The translation solution is not a multiple of the outgoing solution at σ = −1. k ≠ 0, λ₀ ≠ 0. | 3.21 |
| `KSelfSimilar.out_not_multiple_of_translation` | `KSelfSimilar/Coeff.lean` | The converse, with A₀ ≠ 0. | 3.21 |
| `KSelfSimilar.first_order_outgoing_iff` | `KSelfSimilar/Coeff.lean` | The first-order outgoing relations hold on exactly one line. | 3.21 |
| `Reduction.reduction` | `Reduction/Lifetime.lean` | On a Baire space with (L): {l = ∞} is G_δ; residual iff dense iff (J). | 3.22 |
| `Reduction.residual_of_jump` | `Reduction/Lifetime.lean` | (L) and (J) imply that {l = ∞} is residual. | 3.22 |
| `Reduction.residual_of_local_jump` | `Reduction/Lifetime.lean` | The same on a countable open cover. | 3.22 |
| `SinghZheng.shift_not_multiple` | `SinghZheng/Main.lean` | (0, r̊) is not a multiple of the outgoing solution. | 3.23 |
| `SinghZheng.def_5_39_fails` | `SinghZheng/Main.lean` | Definition 5.39 of the paper fails. | 3.23 |
| `SinghZheng.lemma_5_36_fails` | `SinghZheng/Main.lean` | Lemma 5.36 of the paper contradicts its other printed statements. | 3.23 |
| `SinghZheng.no_reading_of_outgoing` | `SinghZheng/Main.lean` | No reading of "outgoing" repairs the proof. | 3.23 |
| `SinghZheng.printed_consistent` | `SinghZheng/Witness.lean` | The printed hypotheses have an instance. | none |

## 3. Hypotheses that Lean assumes and does not prove

This is the gap between what Lean checked and the informal theorems.

Labels for the status. "Paper" means a written proof in a project note, not checked by Lean and not read by a human specialist. "Not proved" means that no document proves it. "IP3" is `feedback/INTERIOR_PROOF_V3.md`. Its reviewer read version 2, not the repairs in version 3. I took each status from the named documents. I did not check the proofs.

**One gap applies to 3.1 to 3.12.** Lean has no definition of the Einstein–scalar half-period map Φ (or F). Its existence and the identification with the fields is IP3 Sections 1.3, 1.5, 2 (paper).

### 3.1 `Interior.Hyp` (`Interior/Statement.lean`)

The numbers (H1)–(H22) are those of IP3 Section 5.2.

| number | fields | content | status |
|---|---|---|---|
| 3.1.1 | `r_pos, C_nonneg, ε₁_pos, low_le` | constants, norm order (H1, H2) | choice and norms |
| 3.1.2 | `Pr_idem, Pr_low, S_low, S_Z` | constraint projection and linear map (H3, H4) | paper, IP3 2.5 (2.5), 4.1–4.3 |
| 3.1.3 | `e_norm, e_Z, P_e, P_low, P_S, contract, expand` | spectral splitting (H5–H7) | paper, IP3 5.2.1–5.2.2; Lean derives it in `Spectral` from 3.4.3 |
| 3.1.4 | **`top`** | top-order estimate (5.3) (H9) | paper, IP3 Proposition 3.3; **microlocal, main risk** |
| 3.1.5 | `quad, cont` | (5.4), (5.5) (H10, H11) | paper, IP3 5.2.3; Lean derives them from 3.11 |
| 3.1.6 | `M_zero, M_inv` | constraints and gauge propagate (H12) | paper, IP3 Lemma 2.1 |
| 3.1.7 | `Psi_M, Pr_Psi, Psi_quad, tangent` | constraint chart (H13) | paper, IP3 Lemma 4.2; Lean derives it (`Interior.chart`) from a C² constraint map with a right inverse |

Instance assumption: dim E < ∞ (H21). Paper, IP3 Theorem 2; derived in `Spectral`.

### 3.2 `Interior.DiffHyp`

| number | fields | content | status |
|---|---|---|---|
| 3.2.1 | `low2_le, Pr_low2, S_low2, P_low2` | level k−2 bounds (H14) | paper, IP3 5.2 |
| 3.2.2 | `contract2, expand2` | splitting at level k−2 (H15) | paper, IP3 5.2.2 |
| 3.2.3 | `diff_low2` | (5.8) (H16) | paper, IP3 5.5.1; derived from 3.11 |
| 3.2.4 | **`diff_low`** | (5.9) (H17) | paper, IP3 5.5.2; **microlocal** |
| 3.2.5 | `tangent2` | chart estimate at level k−2 (H18) | paper, IP3 Lemma 4.2 |

### 3.3 `Interior.ChartHyp`

`Pr_top, Psi_Pr` (H19, H20). Paper, IP3 4.2 and Lemma 4.2.

### 3.4 `Interior.Reduced` and `Interior.Reduced₂` (`Interior/Levels.lean`, `Levels2.lean`)

| number | fields | content | status |
|---|---|---|---|
| 3.4.1 | `ρ_pos, J_inj, J_norm, J₁_inj, J₁_norm, J_map, J₂_map` and `compact` | Sobolev inclusions, compatibility, Rellich | standard; paper, IP3 5.2 (H22) |
| 3.4.2 | `level*.idem, inv` | Π² = Π, TZ ⊂ Z | paper, IP3 4.1–4.3 |
| 3.4.3 | **`level*.two`** | linear two-level estimate (3.9) on k, k−1, k−2 | paper, IP3 Proposition 3.3 (a) and 3.6.1; **microlocal** |
| 3.4.4 | `level*.noMult` | no multiplier of modulus ρ | choice of ρ; removed in `Spectral` |
| 3.4.5 | `constr*, c_comp*, R_comp*` | 𝒞 is C² with a bounded right inverse | paper, IP3 Lemma 4.1 (elliptic) |
| 3.4.6 | **`top`, `diff1`** | (5.3), (5.9) | as 3.1.4, 3.2.4 |
| 3.4.7 | `quad, cont, diff2` | (5.4), (5.5), (5.8) | paper; derived from 3.11 |
| 3.4.8 | `inv` | constraints propagate | paper, IP3 Lemma 2.1 |

### 3.5 `Spectral.QCAt`

One power satisfies ‖Tʲu‖ ≤ a‖u‖ + p(u), a < ρʲ, p compact. For the linearized map it follows from 3.4.3 (`QCAt.of_rate`). Paper, IP3 Proposition 3.3.

### 3.6 `Spectral.Reduced₀` (`Spectral/Radii.lean`)

As 3.4 without `noMult`. Fields: `LevelEst` on levels k and k−1 (3.4.2, **3.4.3**), 3.4.1, 3.4.5, **`top`**, `quad`, `cont`, `inv`.

### 3.7 Level k−2 input

`Assemble.Second` (also the arguments `hl`, `h₂` of `Reduced₀.main`): `LevelEst` at level k−2, `J₂_map`, `constr₂`, `c_comp₂`, `R_comp₂`, `diff2`, **`diff1`**. Status as in 3.4.

### 3.8 `Interior.Family` and `Interior.ClosedHyp` (data for Theorem A)

| number | fields | content | status |
|---|---|---|---|
| 3.8.1 | `mem` | the data satisfy the constraints | paper, `feedback/NEXT_INTERIOR.md` 3.1; IP3 Lemma 4.2 |
| 3.8.2 | `line_low, line_un` | (3.1), (3.2): dependence on the data and parameters | paper, NEXT_INTERIOR.md Lemmas 1 and 2 |
| 3.8.3 | **`indep`** | the direction y is transversal to the parameter directions in E | **not proved**. It follows from assumption (Y) (a growing spherical mode that is not gauge). (Y) is numerical only |
| 3.8.4 | `U_cont, ball_closed` | continuity into X^(k−1), weak closedness of balls | paper (IP3 (5.5)); standard |

For r ≥ 1 the symmetry modes are not in E. So the symmetry parameters cannot be parameters here. `tube_theorem` handles them.

### 3.9 `Interior.ParamHyp` (Theorem 4)

`mem, size, cont, lin`, with Λ invertible. Paper, IP3 7.2, **conditional on (M′)**. (M′) says that the only exceptional modes are gauge, scaling, shift, and one growing mode. (M′) is **not proved** (numerical).

### 3.10 `Spectral.SymHyp`, `SliceSplit`, `FamilyMod`

| number | fields | content | status |
|---|---|---|---|
| 3.10.1 | `SymHyp` (`A_add, conj, A_M, proper, act, act1, act2, π_σ, π_low2, σ_le, π_Pr, Pr_σ`) | scaling and shift symmetry | argued briefly in `feedback/LEAN_SPECTRAL.md` 5.3.3. I found no full written proof |
| 3.10.2 | `SliceSplit` | splitting on the slice | derived in Lean (`Assemble.slice_split`) from level estimates |
| 3.10.3 | `FamilyMod.mem, size, line` | data family | as 3.8.1, 3.8.2 |
| 3.10.4 | **`FamilyMod.indep`** | transversality modulo symmetry | **not proved**, as 3.8.3 |

`ClosedHyp` as in 3.8.4.

### 3.11 `Spectral.EnergyHyp` and `FlowHyp`

| number | fields | content | status |
|---|---|---|---|
| 3.11.1 | `energy₁, energy₂, prod₁, prod₂` | energy inequalities and product estimates | paper, IP3 5.2.3, 5.5.1. `feedback/LEAN_SOBOLEV.md` reports Lean proofs for a class of systems on the torus. `Sobolev` is not imported here, and nothing shows that the reduced Einstein system is in that class |
| 3.11.2 | `nl_sol, nl_bound, li_sol` | local existence and the bound (2.5) at level k | paper, IP3 1.5, 2.3 |

### 3.12 `Assemble.AffineSym` and `Assemble.Data`

| number | fields | content | status |
|---|---|---|---|
| 3.12.1 | `AffineSym` (`affine, A_zero, A_add, smooth, lip, lip₁, lip₂, conj, A_c, proper, modes, proj₁₂`) | symmetry | as 3.10.1; `proj₁₂` is IP3 (H22) |
| 3.12.2 | `mem, size, line, U_cont, ball_closed` | data family | as 3.8 |
| 3.12.3 | **`indep`** | a component of the direction grows faster than ρ₁ᵐ modulo symmetry, ρ₁ > 1 | **not proved** (IP3 5.1.6 (b) says so). It follows from a growing mode that is not gauge (numerical) |

### 3.13 `Prevalence.CMPair` and `IsGaussian`

The noise is Gaussian and the direction y is in its Cameron–Martin space. This is a choice of noise. `cmPair_dual` gives examples. To apply it to the model, one must show that the growing direction is such a vector. NEXT_INTERIOR.md Theorem A (iii) states this on paper (smooth Y), given (Y).

### 3.14 Analyticity in the amplitude

`raymean_solutions` and `raymean_two_solutions` assume that s ↦ K(1,1) is analytic at 0. Paper, `feedback/ANALYTIC.md` Theorem 1.

### 3.15 `Countable1.Line`

| number | field | content | status |
|---|---|---|---|
| 3.15.1 | `s_pos, V_pos` | positivity | definitions |
| 3.15.2 | **`blowup`** (X) | blueshift is unbounded before the first singular ray | cited preprint arXiv:2610.20469; not proved in the project |
| 3.15.3 | **`order`** (E_c) | (1 − e^(−K))/s² is nondecreasing in s | **not proved anywhere**; numerical support only |

### 3.16 `Countable1.Echoing`

`cont, period, nonmono, asym` define the class of profiles in the theorem. That a given naked solution is in this class is **not proved**. For solution 1 non-monotonicity is numerical.

### 3.17 `Countable1.Piece` (entropy theorem)

| number | field | content | status |
|---|---|---|---|
| 3.17.1 | `K_nonneg` | K ≥ 0 | expected (λ ≤ 1); `feedback/LEAN_COUNTABLE.md` 3.1 did not check it |
| 3.17.2 | `hist_cont, translates` | compactness of the history, assumption (B) | **not proved** (`feedback/NOLIMIT.md` 3.6) |
| 3.17.3 | `cover` | entropy ≤ h gives the class count | paper, NOLIMIT.md Theorem 2 |
| 3.17.4 | `V_ge, V_le, s_le, start` | uniform constants of one piece | definition of the piece |
| 3.17.5 | Ω compact, invariant, with no monotone element | limit histories are never monotone | a condition that defines the class |

### 3.18 `Prevalence.SmoothNoise`

| number | field | content | status |
|---|---|---|---|
| 3.18.1 | `borel, mono, dil, D_meas, D_smul` | measurability and scaling of the set | paper, `feedback/SMOOTHNOISE.md` Lemma 2 |
| 3.18.2 | `amp` | almost every amplitude line meets the set in a null set | paper, SMOOTHNOISE.md Lemma 1, **under (X) and (E_c)** (3.15.2, 3.15.3). Lean has the three cases (`countable_of_echoing`, `fast_growth_null`, `entropy_bound`) but does not connect them to the set |
| 3.18.3 | `equiv` | laws of dilated and rescaled noise | paper, SMOOTHNOISE.md Step 4. `step4` reduces it to facts on the Brownian integral that Lean does not have |
| 3.18.4 | `IsGaussian (law of res)`, `CMPair` (`shifted`) | the noise is Gaussian on Cⁿ | paper, SMOOTHNOISE.md 4.1 |

### 3.19 `Nontrap.j_lower`

`hD`, `hμ`: the exact solution is within 4/2²⁵ and 86/2⁴⁰ of the data file. External theorem of Reiterer and Trubowitz (computer-assisted). Lean does not prove it, and the transcription of the bounds was not compared with the paper (`feedback/LEAN_NONTRAP.md` 2.3.1). Also outside Lean: j = (X/R)∂_X R, and "j > 0 implies no trapped null geodesics" (IP3 3.1; `feedback/INTERIOR.md` 3.1).

### 3.20 `KerrW1s.HolonomyDatum.Valid` and `GeomDatum.GeomValid`

Full field tables: `kerr_w1s/LEAN.md` 4.2 and 4.3. Source document: `kerr_w1s/VERIFY.md`.

| number | group | status |
|---|---|---|
| 3.20.1 | measurability, null set (`meas_*, null_Nul`) | paper, VERIFY.md Steps 2, 3 |
| 3.20.2 | hypotheses (H1)–(H3) of the lemma (`Γn_Ls, gram, U_unit, lorentz, bound_C0, bound_B`) | hypotheses of the lemma itself |
| 3.20.3 | `change_of_variables`, loop equations (`loop_ode, transport, M_*, y_cont`) | paper, VERIFY.md Steps 3, 5, 6 |
| 3.20.4 | `hol_smooth`, **`hol_deriv`** (one constant C3 for all r) | VERIFY.md Step 7; LEAN.md marks it "assumed, not proved" |
| 3.20.5 | the other 21 fields of `GeomValid` (definitions, Levi-Civita identities, smoothness) | standard geometry; not derived from (H1) |

`Params.Admissible` and `SlowGrowth Q` are conditions on the parameters.

### 3.21 `KSelfSimilar`

`a1`, `A1` are the printed formulas (5.44), (5.45) of Singh–Zheng, entered as definitions. Their correctness is checked on paper in `k_selfsimilar/REFEREE.md` 4.

### 3.22 `Reduction`: (L), (J), (E)

(L): superlevel sets of the lifetime are open. (J): the jump hypothesis. (E): the countable open cover. **None is proved anywhere** (`routes/REDUCTION_CHECK.md`). The Baire property of the data class is paper (same file). (J) is equivalent to the conclusion when (L) holds.

### 3.23 `SinghZheng.Printed`

These are printed statements of arXiv:2605.16095. They are assumed in order to show a contradiction with Lemma 5.36. They are not claims of this project.

## 4. Definitions that a human must compare with a source

4.1 `Certificates.BondiSolution` and `BondiSystem` (the equations; ANALYTIC.md (2.1)), and `K2data`. No printed source was checked (`feedback/LEAN_START.md` 0.1).

4.2 The functionals `K₂`, `W₄`, `E₁`, and the classes `Admissible`, `Data`, `LipProfile` (function class conditions, not physics inputs).

4.3 `Interior.Existence`, `Lipschitz`, `Graph`; `Assemble.BadSet`; `Spectral.TubeSet`; `Nontrap.j` and the data file; `Reduction.OpenSuperlevels`, `Jump`.

## 5. Additions (2026-12-31)

5.0 `Censorship` now also imports `Sobolev`, `Rigidity`, `Quasi`, `Certificates.CutOuter`, and `Certificates.CutCone`. Two statements above are out of date. "`Sobolev` is not imported here" (3.11.1) is no longer true. The name `Certificates.small_data_positivity` (2.4) is now `Certificates.positivity`.

### 5.1 Certificates: one cone (`CutOuter`, `CutCone`)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Certificates.outer_one` | `Certificates/CutOuter.lean` | Lower bound for the outer integral at D = 1: the three partial bounds together, a ≥ 0. | `Profile γ C`; a lower bound L0 as argument |
| `Certificates.inner_ge` | `Certificates/CutCone.lean` | Inner part: ∫₀^D rateC ≥ −VV(D), a ≥ 0, D > 0. | `Profile γ C` |
| `Certificates.outer_ge` | `Certificates/CutCone.lean` | Outer part: OO(D) ≥ VV(D), a ≥ 0, D > 0. | `Profile γ C` |
| `Certificates.PhiC_eq` | `Certificates/CutCone.lean` | Identity on one cone: Φ = ∫₀^D rateC + OO, a > 0, D > 0. | `LipProfile`; `kern` and `selfPart` integrable |
| `Certificates.PhiC_nonneg` | `Certificates/CutCone.lean` | Positivity on one cone: Φ ≥ 0, a > 0, D > 0. The sum over cones and the link to solutions are not proved. | `LipProfile`; `kern` and `selfPart` integrable |

### 5.2 Sobolev (torus 𝕋^d)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Sobolev.summable_w` | `Sobolev/Weight.lean` | Σ w(n)^(−2ρ) < ∞ for 2ρ > d. | none |
| `Sobolev.H.norm_mul_le` | `Sobolev/Product.lean` | ‖uv‖_{s₀} ≤ C‖u‖_{s₁}‖v‖_{s₂} under the exponent condition `PA`. | none |
| `Sobolev.H.PA.algebra` | `Sobolev/Product.lean` | The condition holds for H^s·H^s ⊂ H^s, s > d/2. | none |
| `Sobolev.H.PA.two_level` | `Sobolev/Product.lean` | It holds for H^j·H^s ⊂ H^j, 0 ≤ j ≤ s, s > d/2. | none |
| `Sobolev.H.PA.shifted` | `Sobolev/Product.lean` | It holds for H^j·H^{k−2} ⊂ H^{j−1}, 1 ≤ j ≤ k−1, k−1 > d/2. | none |
| `Sobolev.H.Lam_mul_D` | `Sobolev/Product.lean` | Λ^r(a ∂_i v) = a Λ^r ∂_i v + comm(a, v): the commutator identity. | `CA` and `PA` exponent conditions |
| `Sobolev.H.emb_compact` | `Sobolev/Product.lean` | H^s ⊂ H^t is compact for t < s (Rellich). | dim E < ∞ |
| `Sobolev.J_compact` | `Sobolev/State.lean` | The same for pairs of states. | dim E < ∞ |
| `Sobolev.levelHyp_compact` | `Sobolev/Audit.lean` | The torus inclusion fills the field `compact` of `Interior.LevelHyp`. | `idem`, `inv`, `noMult`, `two` as arguments; dim E < ∞ |
| `Sobolev.H.norm_ev_le` | `Sobolev/Realize.lean` | sup‖u‖ ≤ C‖u‖_s for s > d/2. | none |
| `Sobolev.H.ev_mul` | `Sobolev/Realize.lean` | The product in H^s is the pointwise product. | none |
| `Sobolev.H.hasDerivAt_ev` | `Sobolev/Realize.lean` | D i is the partial derivative. | none |
| `Sobolev.H.mFourierCoeff_ev` | `Sobolev/Realize.lean` | The sequence entries are the Fourier coefficients of the function. | none |
| `Sobolev.H.ev_ofCoef` | `Sobolev/Realize.lean` | Each continuous f with finite weighted coefficient sum is in the image. | none |
| `Sobolev.H.inner_eq_integral` | `Sobolev/Realize.lean` | The pairing of H⁰ is the L² integral. | none |
| `Sobolev.H.coercive_of_pointwise` | `Sobolev/Realize.lean` | Pointwise ellipticity implies coercivity on L². | none |
| `Sobolev.H.deriv_le2` | `Sobolev/EnergyCore.lean` | Bound on the time derivative of the energy at one time. | coefficient bounds and equation relations, as arguments |
| `Sobolev.H.energy_ineq` | `Sobolev/EnergyTime.lean` | Energy inequality on [0,T] with variable coefficients and shift. | coefficient bounds, coercivity, and the equation, as arguments; solution in H^{κ+2}×H^{κ+1} |
| `Sobolev.Coef.Hyp.energyHyp` | `Sobolev/QuasiLinear.lean` | `Spectral.EnergyHyp` holds for the quasilinear class on 𝕋^d. | `Coef.Hyp` |
| `Sobolev.Coef.Hyp.estimates` | `Sobolev/QuasiLinear.lean` | The quadratic and difference estimates (5.4), (5.5), (5.8) hold on 𝕋^d. | `Coef.Hyp`, `Spectral.FlowHyp` |
| `Sobolev.example_energyHyp` | `Sobolev/Example.lean` | `EnergyHyp` holds for (∂_t−ν∑∂_i)²u = (1+\|u\|²)Δu, every real ν. | none |
| `Sobolev.kg_flowHyp` | `Sobolev/KleinGordon.lean` | `FlowHyp` holds for ∂_t²u = Δu−u. | none |
| `Sobolev.kg_consistent` | `Sobolev/KleinGordon.lean` | All hypotheses of `estimates` hold for ∂_t²u = Δu−u. | none |

### 5.3 Rigidity

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Rigidity.lorentz_of_linear` | `Rigidity/Minkowski.lean` | A linear map that preserves the Lorentz length on a dense subset of a nonempty open set of timelike vectors preserves η. | none |
| `Rigidity.lorentz_of_linear_cone` | `Rigidity/Minkowski.lean` | The same for all future timelike vectors. | none |
| `Rigidity.lorentz_of_continuous_additive` | `Rigidity/Minkowski.lean` | The dense-subset form for continuous additive maps. | none |
| `Rigidity.lorentz_of_additive` | `Rigidity/Diamond.lean` | An additive map that preserves the length of every future timelike vector is a linear Lorentz map. Continuity is not assumed. | none |
| **`Rigidity.lorentz_of_dense`** | `Rigidity/Diamond.lean` | Let S be dense in the open diamond between 0 and e₀. **Any** map on S that preserves the length of each point and of each future timelike difference is the restriction of one linear Lorentz map. | none |
| `Rigidity.eq_of_eqOn_dense` | `Rigidity/Diamond.lean` | That Lorentz map is unique. | none |
| `Rigidity.LimitData.F_smul` | `Rigidity/Limit.lean` | F(ta) = tF(a) for rational 0 < t < 1. | 5.3.1 |
| `Rigidity.LimitData.F_diff` | `Rigidity/Limit.lean` | F preserves the squared length of ordered timelike differences. | 5.3.1 |
| `Rigidity.LimitData.exists_lorentz` | `Rigidity/Limit.lean` | F is a linear Lorentz map A on the rational points, and A e₀ = e₀. | 5.3.1 |
| **`Rigidity.LimitData.flat`** | `Rigidity/Limit.lean` | The limiting metric equals η on the open image of the diamond under A. | 5.3.1 |
| **`Rigidity.LimitData.derivatives_vanish`** | `Rigidity/Limit.lean` | If the limiting metric is C², it equals η, and its first and second derivatives vanish, at the center and at t e₀ for 0 < t < 1. | 5.3.1 and C² |
| `Rigidity.LimitData.riemann_zero` | `Rigidity/Segment.lean` | The full curvature tensor vanishes at t e₀, 0 < t < 1 (dimension 4). | 5.3.1 |
| `Rigidity.equality_flat` | `Rigidity/Example.lean` | Equality in the reverse triangle inequality of Minkowski space forces a common direction. | none |
| `Rigidity.flat_limitData` | `Rigidity/Example.lean` | Flat space satisfies every hypothesis of Section 3. So they are consistent. | none |
| `Rigidity.IsKasner.exactly_one_neg` | `Rigidity/KasnerAlgebra.lean` | Pairwise distinct exponents: exactly one is negative. (`IsKasner.ne_zero`: none is zero.) | none |
| `Rigidity.IsKasner.repeated` | `Rigidity/KasnerAlgebra.lean` | If p₀ = p₁, the triple is (2/3, 2/3, −1/3) or (0, 0, 1). `IsKasner.perm` gives the other orders. | none |
| `Rigidity.IsKasner.eig_ne` | `Rigidity/KasnerAlgebra.lean` | Distinct exponents give distinct electric eigenvalues pᵢ(1−pᵢ). | none |
| `Rigidity.christoffel_kasner`, `Rigidity.riemann_kasner` | `Rigidity/KasnerCurvature.lean` | All 64 Christoffel symbols and all 256 curvature components, computed from the definitions, for any real exponents. | none |
| `Rigidity.kasner_ricci` | `Rigidity/KasnerCurvature.lean` | The Ricci tensor is zero under the Kasner relations. | none |
| `Rigidity.curv_kasner` | `Rigidity/KasnerCurvature.lean` | T²R(L,E,L,E) in the orthonormal frame is the explicit form `tidal`. | none |
| `Rigidity.momentum_const` | `Rigidity/KasnerCurvature.lean` | T^(2pᵢ)·dxᵢ/ds is constant along each geodesic. | none |
| `Rigidity.tidalZero_at_most_once` | `Rigidity/KasnerAlgebra.lean` | For fixed momenta, not all zero, R(L,E,L,E) = 0 for all E ⊥ L cannot hold at two different times. | none |
| **`Rigidity.kasner_no_tidal_free_null_segment`** | `Rigidity/KasnerCurvature.lean` | Distinct exponents: on no segment of a null geodesic with nonzero tangent L does R(L,E,L,E) = 0 hold for all E ⊥ L. | none |
| `Rigidity.pointwise_fails` | `Rigidity/KasnerAlgebra.lean` | For (−2/7, 3/7, 6/7) and the null direction (√5, 2, 1, 0), the tidal form vanishes for all E ⊥ L at one point. | none |
| `Rigidity.IsBoost.isLorentz`, `Rigidity.exists_boost` | `Rigidity/Boost.lean` | A boost preserves η. Every future unit timelike U equals Be₀ with cosh χ = U⁰. | none |
| `Rigidity.IsBoost.esq_le` | `Rigidity/Boost.lean` | \|Bx\| ≤ e^χ\|x\|. | none |
| **`Rigidity.IsBoost.bivSq_le`** | `Rigidity/Boost.lean` | \|BFBᵀ\| ≤ e^χ\|F\| for every bivector F. The factor is e^χ, not e^(2χ). | none |
| `Rigidity.IsBoost.esq_le'`, `Rigidity.IsBoost.wsq_le` | `Rigidity/Boost.lean` | The same bounds with 2U⁰. | none |
| `Rigidity.gauss_projection` | `Rigidity/Boost.lean` | If N is bilinear, annihilates y, and \|N(W,W)\| ≤ K\|W\|², then \|y\|²\|N(W,W)\| ≤ K\|y∧W\|². | none |
| **`Rigidity.boosted_error`** | `Rigidity/Boost.lean` | An error at most C\|y\|\|y∧W\|² becomes at most 8Cδ³\|x\|\|x∧W\|² after y = lBx, lU⁰ = δ, and division by l². The bound does not depend on the boost. | (46.2) as an argument |
| `Rigidity.boosted_curvature` | `Rigidity/Boost.lean` | A form at most K\|y∧W\|² becomes at most 4Kδ²\|x∧W\|². | the bound as an argument |
| `Rigidity.tidal_scaling` | `Rigidity/Boost.lean` | R_G(e₀,E,e₀,E) = δ²R_h(e₀+bn,E,e₀+bn,E), b = tanh χ, E ⊥ n. | none |
| `Rigidity.second_chord` | `Rigidity/Volume.lean` | R(W,z,W,z) = r²R(e₀,n,e₀,n) along the second chord. | none |
| `Rigidity.flat_volume`, `Rigidity.mean_t_sq`, `Rigidity.mean_x_sq` | `Rigidity/Volume.lean` | V₀ = π/24, and the means 4/15 and 1/30, as integrals in t. | ball volume and ball mean r²/5 are in the integrand |
| `Rigidity.volume_coefficient` | `Rigidity/Volume.lean` | The coefficients add up to (6P₀₀−S)/180. | none |
| `Rigidity.excess` | `Rigidity/Volume.lean` | The ratio is at least 1 + cδ²/360 when δ ≤ c/(360C). | the expansion as an argument |
| `Rigidity.volume_contradiction` | `Rigidity/Volume.lean` | A fixed excess contradicts the upper bound (1+o(1))V₀d⁴ with (1−o(1))d ≤ L. | the two volume bounds as arguments |

#### 5.3.1 Hypotheses of `Rigidity.LimitData`

σ(p,q) is the squared length of the direct geodesic from p to q (negative if timelike). G is the limiting metric. Ω is an open set, and K ⊆ Ω is closed. In the source they are the balls of radius 6 and 3. The points are 0, e₀, and the rational points of the open diamond.

| number | field | content | source |
|---|---|---|---|
| 5.3.1.1 | `isOpen, isClosed, sub, symm, cont` | domains; G symmetric and continuous | 48.2 |
| 5.3.1.2 | `first` | σ(p+ta, p+tb)/t² → G_p(b−a, b−a) as t → 0+ | 48.2, 48.4: geodesic equation and local inverse |
| 5.3.1.3 | `radial` | σ(0,x) = η(x,x) | 48.4: the limiting chart is normal at 0 |
| 5.3.1.4 | `equality` | equality in the reverse triangle inequality from 0 gives x = s·y, s ≥ 0 | last paragraph of 48.2 |
| 5.3.1.5 | `F_zero, F_e0, F_mem` | F fixes 0 and e₀, and maps the points into K | 48.3 |
| 5.3.1.6 | **`length`** | equation (48.3) | 48.3 |

Status of 5.3.1: paper, one external review. Not proved in Lean for any curved metric. The two inextendibility theorems are not proved in Lean.

### 5.4 Quasi (reduced-system form)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Sobolev.Adm.unif_fin` | `Quasi/Basic.lean` | Finitely many maps that are C¹ near [0,T]×{0} are uniformly bounded, with derivative, on a small ball. | `Adm` for each map |
| `Sobolev.H.ev_inj` | `Quasi/Basic.lean` | An element of H^s, s > d/2, is determined by its values. | none |
| `Sobolev.Wave.Hyp.coefHyp` | `Quasi/Wave.lean` | A quasilinear wave system in wave-coordinate form satisfies `Coef.Hyp` on every small ball. T ≥ 0. | `Wave.Hyp` |
| `Sobolev.Wave.op_eq` | `Quasi/Wave.lean` | `z = Coef.op` if and only if the original equation holds pointwise. | G^{0i} = G^{i0}; G^{00}ν = −1 |
| `Sobolev.evM_minv` | `Quasi/Metric.lean` | m · minv m = 1 at each point of the torus. | `matOp m` invertible |
| `Sobolev.isUnit_matOp` | `Quasi/Metric.lean` | A pointwise inverse in H^{κ+1} makes `matOp m` invertible. | pointwise inverse m′ |
| `Sobolev.minv_symm` | `Quasi/Metric.lean` | The inverse of a symmetric matrix is symmetric. | `matOp m` invertible |
| `Sobolev.minv_real` | `Quasi/Metric.lean` | The inverse of a real symmetric matrix is real. | `matOp m` invertible |
| `Sobolev.minv_adm` | `Quasi/Metric.lean` | The entries of the inverse are C¹ near the background. | entries `Adm`; invertible at U = 0 |
| `Sobolev.ev_finv` | `Quasi/Metric.lean` | f · finv f = 1 at each point. | `matOp f` invertible |

No file instantiates `Wave` with the Einstein–scalar system. So `coefHyp` says nothing about that system in Lean.

### 5.5 Towers (abstract chain of weak censorship)

Added 2026-12-31. `Censorship` imports it. Sources: [TD3] = `feedback/TOP_DOWN_3.md`, [RT] = `feedback/REVIEW_TOWERS.md`, [Comb] = `feedback/COMBINE.md`, [Mar] = `feedback/MARGIN.md`, [Red] = `feedback/FULL_WCC_REDUCTION.md`. Details: `feedback/LEAN_TOWERS.md`.

| theorem | file | report statement | assumed |
|---|---|---|---|
| `Towers.exists_finite_code` | `Towers/Chain.lean` | [Comb] 3.2 steps 1, 3; facts on attractors in [RT] 2.5. Finitely many basins confine the limit set to a neighborhood of its chain component. | none (compact metric space, continuous map) |
| **`Towers.stable_limit_sets`** | `Towers/Stability.lean` | [Comb] Theorem 2 = [RT] Theorem 2′. | closed graph, compactness, continuity, as arguments |
| `Towers.frequently_hidden` | `Towers/Stability.lean` | [Mar] Theorem 2, abstract part: a limit point in an open set H gives infinitely many visits to H. | H open |
| `Towers.eventually_hidden` | `Towers/Stability.lean` | [Mar] Corollary 1, abstract part: all limit pieces hidden gives one margin and all late stages. | H m open, increasing |
| `Towers.TowerSetting.isClosed_F` | `Towers/Main.lean` | [RT] Lemma A (iii), last sentence: F is closed. | 5.5.1 |
| `Towers.TowerSetting.enclosed_of_hidden` | `Towers/Main.lean` | [RT] Theorem L, step 3. One hidden limit piece encloses the end at small scales. | 5.5.1 |
| `Towers.TowerSetting.badTower_meagre` | `Towers/Main.lean` | [RT] Theorem L, steps 2 to 4: M4 implies L_t. | 5.5.1, M4 |
| `Towers.TowerSetting.exists_M4_iff` | `Towers/Main.lean` | Not in the reports: "M4 at a residual set of data" ⇔ L_t. | 5.5.1 |
| **`Towers.TowerSetting.proposition4`** | `Towers/Main.lean` | [RT] Proposition 4: Theorem L ⇔ (C_σ) ∧ L_t. | the definitions only |
| **`Towers.TowerSetting.theoremL`** | `Towers/Main.lean` | [TD3] 2.2, [RT] 2.6, Theorem L. `generic_enclosed` is the positive form, with density. | 5.5.1, (C_σ), M4 |
| `Towers.TowerSetting.cSigma_iff_theoremL` | `Towers/Main.lean` | Given M4: (C_σ) ⇔ Theorem L. | 5.5.1, M4 |
| `Towers.Lifetimes.complete_residual_of_no_open` | `Towers/Main.lean` | [Red] Theorem A, (iii) ⇒ (i). | 5.5.2 |
| `Towers.Lifetimes.complete_residual_iff_dense` | `Towers/Main.lean` | [Red] Theorem A, (i) ⇔ (ii): generic = dense. It uses `Reduction.isGδ_infSet`. | 5.5.2, Baire |
| `Towers.Lifetimes.mem_complete_iff_tendsto` | `Towers/Main.lean` | "Λ_R = ∞ for all R" ⇔ "lim Λ_R = ∞". | Λ_R nonincreasing |
| `Towers.Lifetimes.m1'_iff` | `Towers/Main.lean` | [RT] row 25: given Theorem L, M1′ ⇔ generic censorship. | 5.5.2, Baire, Theorem L |
| **`Towers.Lifetimes.weak_censorship`** | `Towers/Main.lean` | [TD3] 2.5, Theorem T-W: the data with complete null infinity are residual. | 5.5.1, 5.5.2, M1′, (C_σ), M4 |
| **`Towers.Lifetimes.weak_censorship_dense`** | `Towers/Main.lean` | The same, as density. | the same, Baire |
| `Towers.Example.consistent` | `Towers/Example.lean` | A toy setting on ℝ satisfies all hypotheses and has a bad datum. | none |
| `Towers.Example.m4_needed` | `Towers/Example.lean` | In a second toy setting M1′ and (C_σ) hold, M4 fails, and no datum is complete. | none |

#### 5.5.1 Fields of `Towers.TowerSetting`

| number | field | content | source |
|---|---|---|---|
| 5.5.1.1 | `End, Pt, Encl, pts, fut, region, diam` | TIPs, points, and enclosures as bare types and sets | [TD3] 2.1; no causal structure is assumed |
| 5.5.1.2 | `tower_of_pre` | an end with (T1) to (T3) has a tower with start in the interior of a box | [RT] Lemma A (i), Lemma 2 |
| 5.5.1.3 | `pre_of_tower` | a tower satisfies (T1) to (T3) | definition |
| 5.5.1.4 | `closed_graph` | the graph of the towers is closed | [RT] Lemma A (iii) |
| 5.5.1.5 | `continuous_S, continuous_π` | shift and projection are continuous | [RT] Lemma A (iv) |
| 5.5.1.6 | `isOpen_Hid` | "contains an outer trapped ball around the base point" is open | [RT] Theorem L step 3; [Mar] Theorem 1 |
| 5.5.1.7 | `scale_tendsto, base_cofinal` | s_j → 0; for each q ∈ P, q_j ∈ P ∩ I⁺(q) for late j | [RT] 2.1, Lemma A (ii) |
| 5.5.1.8 | `enclosure` | a hidden stage j gives an enclosure Ω ∋ q_j with diameter ≤ C s_j | [RT] Theorem L step 3; [Mar] (E) |

Compactness of X̂ and 𝒫 (Lemma A (iii), (iv)) and countability of the boxes (Lemma 2) are instance arguments `CompactSpace`, `Countable`.

#### 5.5.2 `Towers.Lifetimes`

Superlevel sets of each Λ_R are open ([Red] Lemma 2.1). The Baire property of the data space is an instance argument.

#### 5.5.3 What `Towers` does not verify

All PDE and geometric content is hypothesis: local existence, Cauchy stability, Lemmas 1 to 3, Lemma A, openness of trapping, the lifetime bound. M1′, (C_σ), and M4 are open. The names `End`, `Encl`, and `fut` carry no geometry in Lean, so Lean does not check that the vacuum objects have these properties. The example is a toy and is not evidence for M4 or (C_σ). **Weak censorship is not proved.**

### 5.6 Towers.Exit (signed M4′; enclosures with a size and a quality number)
Added 2026-12-31. Module `Towers/Exit.lean`; `Censorship.Index` imports it, the root file `Towers.lean` does not (build: `lake build Towers.Exit`). Sources: [Rev] = `feedback/REVERSE_ORDER.md`, [RR] = `feedback/REVIEW_REVERSE.md`, [TD4] = `feedback/TOP_DOWN_4.md`, [RE] = `feedback/REVIEW_ENCLOSED.md`.

| theorem | report statement | assumed |
|---|---|---|
| **`Towers.stable_closed`** | [RR] 2.2, Theorem 2, abstract form: countably many closed conditions are stable at a residual set. | closed graph, compact P |
| **`Towers.stable_tails`** | [Rev] Theorem 2: the limit set ω(𝒯) is stable, with the same entry stage. | closed graph, compactness, continuity |
| `Towers.TowerSetting.M4.prime`, `M4Prime.exit` | [RR] 3.2, 3.3: M4 ⇒ M4′ ⇒ signed form, at the same data. | 5.5.1; for the second: transitivity of I⁺ |
| **`Towers.TowerSetting.badTower_meagre_of_exit`** | [RR] 3.3: the signed M4′ implies that E_t is meagre. | 5.5.1, `hU`, signed M4′ |
| `Towers.TowerSetting.exists_exit_iff`, `exit_univ_iff`, `badTower_meagre_iff_dense` | [RR] 3.3: the signed form ⇔ E_t is meagre ⇔ the complement is dense. | 5.5.1, `hU`; for the last two: Baire, transitivity of I⁺, q_l ∈ P |
| **`Towers.weak_censorship_exit`** | [RR] 3.1: M1′, (C_σ), and the signed M4′ imply that complete data are residual. | 5.5.1, 5.5.2, `hU`, M1′, (C_σ), signed M4′ |
| `Towers.TowerSetting.isClosed_unenc` | [RR] 3.3: `hU` follows from the closed graph and one openness statement (Cauchy stability). | that openness statement |
| **`Towers.TowerSetting.Grading.setting`** | [TD4] 1.5: the setting with index (i,κ) and "diameter" s if N < ν(s), else 1. | 5.6.1 |
| `Towers.TowerSetting.Grading.enclosed_iff` | `Enclosed` in this setting is [TD4] Definition 2. | 5.6.1 |
| `Towers.TowerSetting.Grading.mem_unenc_iff` | The closed condition has one number m; κ does not occur. | 5.6.1 |
| `Towers.TowerSetting.Grading.bad_anySize_subset`, `theoremL_anySize`, `m1'_of_anySize` | [RE] (f): E_A ⊂ E; Theorem L becomes stronger, M1′ weaker. | 5.6.1 |
| **`Towers.TowerSetting.Grading.anySize_of_graded`** | [RE] (f): M1′ and Theorem L with Definition 2 imply both for enclosures of any size. | 5.6.1, 5.5.2, Baire |
| **`Towers.weak_censorship_graded`** | Weak censorship from M1′, (C_σ), signed M4′ with Definition 2. | 5.5.1, 5.5.2, 5.6.1, `hU`, the three statements |

`hU`: for each i, l, m the graph of Γ_{l,m} is closed. All these theorems use only the axioms propext, Classical.choice, Quot.sound.

#### 5.6.1 Fields of `Towers.TowerSetting.Grading`
`size` (> 0), `quality`, `ν` with "ν(s) ≤ κ ⇒ s ≥ σ(κ) > 0" (that is ν → ∞); `HidQ i κ` open; `enclosureQ`: a stage j in `HidQ i κ` gives an enclosure of scale s_j with quality number < κ that contains q_j. Lean does not check Definition 1, Lemma C, or Cauchy stability.

### 5.7 Flrw (flat FLRW with a = t^p has no continuous extension: core of the proof)
Added 2026-12-31. Library `Flrw`, imported by `Censorship.Index`. Sources: [VB] = `feedback/VOLUME_BLIND.md`, [RV] = `feedback/REVIEW_VOLUME_BLIND.md`. Report: `feedback/LEAN_FLRW.md`. Notation: J = open unit diamond, d₀ = Minkowski separation, ω = −m₀(·,ξ), δ_ξ = separation of ω^{2m}m₀ on J, m = p/(1−p), ξ future causal with ξ⁰ = 1 (null ξ is b = 1).

| theorem | file | report statement | assumed |
|---|---|---|---|
| **`Flrw.limit_isometry`**, `limit_isometry_uniform` | `Flrw/Limit.lean` | [VB] Proposition 6, abstract form ([RV] 6.7). | none (all hypotheses in the statement) |
| `Flrw.lorentz_of_unit` | `Flrw/Rigid.lean` | [RV] R3, step 5 (6.8): a map of unit future vectors that preserves inner products is a Lorentz map. | none |
| `Flrw.minkowski_diamond_rigid` | `Flrw/Rigid.lean` | A map of J with d₀ = μ d₀(f,f) is a translation composed with a dilation and a Lorentz map. | none |
| `Flrw.delta_pos`, **`Flrw.tendsto_delta`** | `Flrw/Conformal.lean` | [VB] Lemma 5(b): positivity and joint continuity of δ_ξ on J̄, in ξ also. | none |
| `Flrw.delta_time`, `Flrw.delta_null` | `Flrw/Sharp.lean` | Explicit values of δ_ξ (comoving lines; all pairs for null ξ). Not in the reports. | none |
| **`Flrw.no_embedding`**, `Flrw.no_isometry` | `Flrw/NoIsometry.lean` | [VB] 2.8 and 2.9, [RV] R3: for n ≥ 2, m > 0, no map g of J has d₀(g,g) = μδ_ξ. Different proof. | none |
| `Flrw.isometry_dim_one` | `Flrw/Dimension.lean` | For n = 1 and ξ null there is such a bijection. | none |
| `Flrw.lemma7_algebra`, `Flrw.lemma3_growth` | `Flrw/Dimension.lean` | [VB] Lemma 7 (the tensor is not 0) and Lemma 3 (the lower bound is unbounded). | none |
| `Flrw.integral_horizon`, `Flrw.ofConf_good`, `Flrw.flrw_chron` | `Flrw/Model.lean` | Particle horizon, conformal form of −dt²+t^{2p}\|dx\|², and its relation ≪. | none |
| **`Flrw.flrw_sep`** | `Flrw/Model.lean` | [VB] formula (1) for the separation defined by curves, any n. | none |
| `Flrw.NearMinkowski.contConv`, `Flrw.NearMinkowski.limit_mem` | `Flrw/Chart.lean` | [VB] Lemma 5(a) with the localization of Lemma 1. | g continuous, g(0) = m₀, near m₀ on U |
| `Flrw.BoundaryChart.sep_eq` | `Flrw/Assembly.lean` | [VB] formula (2), [RV] R1. | 5.7.1 |
| `Flrw.limit_of_chart` | `Flrw/Assembly.lean` | [VB] Proposition 6 for FLRW, any n. | 5.7.1 |
| **`Flrw.no_boundary_chart`** | `Flrw/Assembly.lean` | ∂⁻M = ∅ for n ≥ 2, 0 < p < 1. | 5.7.1 |
| `Flrw.flrw_inextendible` | `Flrw/Assembly.lean` | [VB] Theorem A, conditional form. | 5.7.1, F1, F2, F3 |

All these theorems use only the axioms propext, Classical.choice, Quot.sound.

#### 5.7.1 Fields of `Flrw.BoundaryChart`

| field | content | source |
|---|---|---|
| `chart` | U is a neighborhood of 0 = q, g is continuous on U, g(0) = m₀, \|g − m₀\| ≤ ½ on U | [VB] Lemma 1 |
| `isom`, `isom_inv`, `W_sub` | FLRW coordinates ψ on W = M ∩ U: C¹ with C¹ inverse, isometric, time-orientation preserving | definition of an extension |
| `first_exit` | I⁺(q,U) ⊂ M; timelike curves in U that start in the diamond stay in M | [VB] Lemma 4(a) |
| `homotopy` | FLRW timelike curves between points of the diamond stay in the chart | [VB] Lemma 2, [RV] R1 |
| `vertex`, `diamond` | P_r is in the future of (0,x₀); the chart diamond is {η > \|x−x₀\|} ∩ I⁻(P_r) | [VB] Lemma 4(c), (d) |

F1: the timelike boundary of an extension is not empty. F2: ∂⁺M = ∅. F3: a past boundary point has a `BoundaryChart`.

#### 5.7.2 What `Flrw` does not verify

The manifold M̃, the definition of a continuous extension, F1, F2, F3, and each field of 5.7.1 are not proved. In `flrw_inextendible` the words Extension, Past, and Future are bare propositions. No instance of `BoundaryChart` is constructed, also not for n = 1, where one should exist. [VB] Theorems A′, B, and B′, volumes, and K = ±1 are not formalized. **Theorem A is not proved in Lean without hypotheses.**

#### 5.7.3 Update 2026-12-31 (second run): the geometric part is proved
This section replaces 5.7.2 and the "assumed" column of 5.7 for `no_boundary_chart` and `flrw_inextendible`. Report: `feedback/LEAN_FLRW_2.md`.
```lean
theorem Flrw.no_local_extension {n : ℕ} {p : ℝ} (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) :
    ¬ Nonempty (LocalExtension n p)
theorem Flrw.LocalExtension.boundaryChart {n : ℕ} {p : ℝ} (E : LocalExtension n p) (h0 : 0 < p)
    (h1 : p < 1) : Nonempty (BoundaryChart n p)
theorem Flrw.local_extension_dim_one {p : ℝ} (h0 : 0 < p) (h1 : p < 1) : Nonempty (LocalExtension 1 p)
theorem Flrw.boundary_chart_dim_one {p : ℝ} (h0 : 0 < p) (h1 : p < 1) : Nonempty (BoundaryChart 1 p)
```
`LocalExtension n p` (file `Flrw/Extension.lean`) is a chart domain U ⊆ ℝ^(1+n) with a continuous Lorentzian metric g, an open part W ⊆ U with a C¹ isometry ψ from W into (0,∞)×ℝⁿ with −dt²+t^(2p)|dx|², and a point q ∈ U in the closure of W but not in W. The field `closed` says that W is all of M ∩ U.

| theorem | file | report statement | assumed |
|---|---|---|---|
| `Flrw.ExtChart.exists_ochart`, `Flrw.LocalExtension.exists_ochart` | `Flrw/Boundary.lean` | [VB] Lemma 1, choice of the time orientation | none |
| `Flrw.OChart.homotopy` | `Flrw/Homotopy.lean` | [VB] Lemma 2 | none |
| `Flrw.OChart.no_future_exit` | `Flrw/Future.lean` | [VB] Lemma 3 (F2) | none |
| `Flrw.OChart.stay`, `Flrw.Corner.enter` | `Flrw/Future.lean`, `Flrw/NoExtension.lean` | [VB] Lemma 4(a) | none |
| `Flrw.Corner.vert_mem` | `Flrw/NoExtension.lean` | F1: each boundary point is a past boundary point | none |
| `Flrw.Corner.exists_apex` | `Flrw/NoExtension.lean` | [VB] Lemma 4(c) | none |
| `Flrw.Corner.capture` | `Flrw/NoExtension.lean` | [RV] R1, used for [VB] Lemma 4(d) | none |
| `Flrw.LocalExtension.boundaryChart` | `Flrw/NoExtension.lean` | F3: all fields of `BoundaryChart`, any n | none |
| **`Flrw.no_local_extension`** | `Flrw/NoExtension.lean` | [VB] Theorem A, local form | none |
| `Flrw.local_extension_dim_one`, `Flrw.boundary_chart_dim_one` | `Flrw/DimOne.lean` | [RV] 1.3: the extension for n = 1, each 0 < p < 1 | none |

**Not formalized: one step, from the manifold to the chart.** Let ι: M → M̃ be an isometric embedding onto a proper open subset of a connected Hausdorff manifold M̃ with a continuous Lorentzian metric. Then:
1. ι(M) is open, not empty, and not all of the connected space M̃, so it has a boundary point q.
2. A chart of M̃ at q gives U and g. W is the image of ι(M) in the chart, and ψ is ι⁻¹ in the chart.
3. `closed` holds because limits in the Hausdorff space M̃ are unique: ι(m_k) → z and m_k → P in M give z = ι(P).

This step is elementary point-set topology of manifolds. A human must check it, and must check that `LocalExtension` states what is intended. Also not formalized: [VB] Theorems A′, B, B′, volumes, K = ±1.

#### 5.7.4 Update 2026-12-31 (third run): general criterion and anisotropic metrics
Namespace `Flrw.Gen`. Report with the full Lean statements and definitions: `feedback/LEAN_FLRW_3.md`. M ⊆ ℝ^(1+n) is any set, 𝔥 a field of bilinear forms, coordinate 0 is the time.
```lean
theorem Flrw.Gen.no_local_extension (hC : Causal M 𝔥) (hb : ∀ σ, PastEnd M 𝔥 σ → Obstructed M 𝔥 σ) :
    ¬ Nonempty (LocalExtension M 𝔥)
theorem Flrw.Gen.no_local_extension_of_asymptotics (hn : 2 ≤ n) (hC : Causal M 𝔥)
    (h : ∀ σ, PastEnd M 𝔥 σ → AsymptoticallyKasner M 𝔥 σ) : ¬ Nonempty (LocalExtension M 𝔥)
theorem Flrw.Gen.no_local_extension_kas (hn : 2 ≤ n) (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1) :
    ¬ Nonempty (LocalExtension (pos n) (kas p))
theorem Flrw.Gen.no_local_extension_cmul_kas {p : Fin n → ℝ} (hn : 2 ≤ n) (hp0 : ∀ i, 0 < p i) (hp : ∀ i, p i < 1)
    {b : V n → ℝ} {c : ℝ} (hc : 0 < c) (hb : ∀ z ∈ pos n, c ≤ b z) (hbc : ContinuousOn b (pos n))
    (hlim : ∀ x₀ : Fin n → ℝ, ∃ b₀, Tendsto b (𝓝[pos n] apex x₀) (𝓝 b₀)) :
    ¬ Nonempty (LocalExtension (pos n) (cmul b (kas p)))
```
`kas p` = −dt² + Σ t^(2pᵢ)dxᵢ². `cmul b 𝔥` = b²𝔥. `LocalExtension M 𝔥` is the structure of 5.7.3 with (M,𝔥) in place of ((0,∞)×ℝⁿ, FLRW).

| hypothesis | content |
|---|---|
| `Causal M 𝔥` (structure) | `spacelike`: t is a time function. `homotopy`: timelike curves with common endpoints are homotopic through timelike curves, up to reparametrization. `complete`: a future directed timelike curve converges in M, or its separations are unbounded |
| `PastEnd M 𝔥 σ` (structure) | σ(s), s → 0, is a timelike curve without limit in M, with separation asymptotic to the parameter |
| `Obstructed M 𝔥 σ` (definition) | some points in the diamonds of σ have rescaled separations with a limit that has no image in Minkowski space up to a constant factor |
| `AsymptoticallyKasner M 𝔥 σ` (definition), `AlmostIsometric` (structure) | the diamonds of σ contain copies, with error o(r), of the diamonds of a model `kas p`, 0 < pᵢ < 1; p can depend on σ |

| theorem | file | statement | assumed |
|---|---|---|---|
| **`Gen.LocalExtension.exists_end`**, **`Gen.no_local_extension`** | `Flrw/Criterion.lean` | the criterion; [VB] Theorem B′ with a weaker hypothesis | `Causal`; `Obstructed` for each past end |
| `Gen.AlmostIsometric.obstructed`, **`Gen.no_local_extension_of_asymptotics`** | `Flrw/Asymptotic.lean` | asymptotic form | `Causal`; `AsymptoticallyKasner` for each past end |
| `Gen.causal_flrw`, `Gen.Causal.cmul`, `Gen.obstructed_cmul_flrw`, `Gen.no_local_extension_cmul` | `Flrw/ConformalClass.lean` | b²·FLRW has no continuous extension; [VB] Theorem A′ for K = 0, a = t^p | none |
| `Gen.no_local_extension_flrw` | `Flrw/ConformalClass.lean` | `Flrw.no_local_extension` from the criterion | none |
| `Gen.causal_kas` | `Flrw/KasnerCausal.lean` | `Causal` for `kas p` | none |
| `Gen.null_limit` | `Flrw/KasnerNull.lean` | limit of separations near a null direction | none |
| `Gen.plane_wave_not_flat` | `Flrw/PlaneWave.lean` | this limit is not flat | none |
| `Gen.exists_momentum` | `Flrw/KasnerPast.lean` | geodesic from the big bang to each point of its future | none |
| `Gen.null_config`, `Gen.obstructed_kas`, **`Gen.no_local_extension_kas`**, `Gen.kas_const` | `Flrw/KasnerEnd.lean` | anisotropic metrics; equal exponents are FLRW | none |
| `Gen.obstructed_cmul`, **`Gen.no_local_extension_cmul_kas`** | `Flrw/KasnerClass.lean` | b²·`kas p` | none |
| `Gen.asymptoticallyKasner_self`, `Gen.not_obstructed_dim_one` | `Flrw/Asymptotic.lean` | the models satisfy the asymptotic hypothesis; (H-b) is false for FLRW with n = 1 | none |

**Not verified.** (H-a) and (H-b) for any metric with perturbed light cones, except b²·`kas p`; in particular for no solution of a stability theorem. The step from the manifold to the chart (5.7.3). Vacuum is not covered: Σpᵢ = Σpᵢ² = 1 is impossible with all pᵢ in (0,1). (Vacuum: see 5.7.6.)

#### 5.7.5 Index files and memory
`Censorship/Index.lean` imports one file for each library. `headlines L A B …` prints statements and axioms, `audit L₁ …` follows all declarations to the axioms and prints the summary line (`Censorship/Audit.lean`). The walk through the proofs is done by the program `axscan` (`AxiomScan.lean`, `[[lean_exe]]` in `lakefile.toml`) in separate processes. To add a headline theorem, add its name to `Censorship/<library>.lean`. Largest resident size of a process in `lake build Censorship`: 3.74 GB (before: 6.74 GB).

#### 5.7.6 Update 2026-12-31 (fourth run): vacuum Kasner solutions
Namespace `Flrw.Gen`. Report: `feedback/LEAN_KASNER_VACUUM.md`. `LocalExtension` and `kas p` as in 5.7.4.
```lean
theorem Flrw.Gen.no_local_extension_kasner_vacuum (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1)
    (hflat : ∀ i, p ≠ Pi.single i 1) : ¬ Nonempty (LocalExtension (pos n) (kas p))
theorem Flrw.Gen.kasner_extension_iff (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) :
    Nonempty (LocalExtension (pos n) (kas p)) ↔ ∃ i, p = Pi.single i 1
theorem Flrw.Gen.no_local_extension_kas_neg (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1) (hneg : ∃ i, p i < 0) :
    ¬ Nonempty (LocalExtension (pos n) (kas p))
```
| theorem | file | statement | assumed |
|---|---|---|---|
| `Gen.causal_kas_gen` | `Flrw/VacuumCausal.lean` | `Causal` for −1 < pᵢ < 1. New proof of `complete` (contraction in space) | none |
| `Gen.Corner.vert_lim` | `Flrw/VacuumBoundary.lean` | above each boundary point t → 0 and x → x₀, x₀ finite | `Causal`, pᵢ < 1 |
| `Gen.Corner.end_unique` | `Flrw/VacuumBoundary.lean` | boundary points of the chart with the same (0,x₀) are equal | `Causal` |
| `Gen.Corner.capture_shift` | `Flrw/VacuumBoundary.lean` | the chart contains a neighborhood of (0,x₀) in t > 0 | `Causal`, pᵢ < 1 |
| `Gen.Corner.slice` | `Flrw/VacuumSlice.lean` | points of the chart with equal time t have \|Δxᵢ\| ≤ C t^(−pᵢ) | `Causal`, pᵢ < 1 |
| **`Gen.no_local_extension_kas_neg`** | `Flrw/VacuumSlice.lean` | exponents in (−1,1), one negative: no continuous extension | none |
| `Gen.kasner_exponents` | `Flrw/VacuumSlice.lean` | vacuum and not flat: exponents in (−1,1), one negative | none |
| **`Gen.no_local_extension_kasner_vacuum`** | `Flrw/VacuumSlice.lean` | vacuum Kasner, not flat: no continuous extension | none |
| `Gen.local_extension_kasner_flat`, **`Gen.kasner_extension_iff`** | `Flrw/VacuumFlat.lean` | the flat case has one; equivalence | none |
| `Gen.no_local_extension_kasner_schwarzschild` | `Flrw/VacuumFlat.lean` | the case (−1/3, 2/3, 2/3) | none |

**Method.** The criterion `Obstructed` is not used. For (−1/3, 2/3, 2/3) and momenta along the first axis its null limit is flat. The new argument compares lengths in the slices t = constant.
**Not verified.** The step from the manifold to the chart (5.7.3). Quotients such as T³. Perturbed Kasner metrics. Exponents ≥ 0 with some pᵢ = 0. That `kas p` solves the vacuum equations is proved only for n = 3 (`Rigidity.kasner_ricci`), and the two metric definitions are not linked in Lean.

#### 5.7.7 Update 2026-12-31 (fifth run): metrics with Kasner-like bounds, and quotients
Namespace `Flrw.Gen`. Report with the plain reading of each hypothesis: `feedback/LEAN_PERTURBED.md`. This section replaces "Quotients such as T³" and "Perturbed Kasner metrics" in the last line of 5.7.6, in the scope below.
```lean
theorem Flrw.Gen.no_past_point (hM0 : M ⊆ pos n) (h : KasnerNear M 𝔥 x₀) (E : ExtChart M 𝔥) (q : V n) : ¬ PastPoint E q x₀
theorem Flrw.Gen.no_big_bang_point_torus (hP : ∀ j, 0 < P j) (hper : ∀ k z, 𝔥 (z + lat P k) = 𝔥 z)
    (hs : ∀ z ∈ tslab n I, ∀ w : V n, w 0 = 0 → 0 ≤ 𝔥 z w w) (hI0 : I ⊆ Ioi 0) (hc : 0 < c) (hI : Ioc 0 c ⊆ I)
    (hK : ∀ x₀, KasnerNear (tslab n I) 𝔥 x₀) (E : TorusChart P I 𝔥) (hq : q ∈ E.U) (hqW : q ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε
```
| hypothesis | content |
|---|---|
| `KasnerOn S 𝔥` (structure) | `speed`: coordinate speed ≤ C t^(−aⱼ), aⱼ < 1. `cones`: over a horizon distance the light cones at equal time change by O(t^e). `expand`: 𝔥(w,w) ≥ c t^(−2κ)wᵢ² on the slices, κ > 0 |
| `KasnerNear M 𝔥 x₀` (definition) | `KasnerOn` for 0 < t ≤ T, \|xⱼ−x₀ⱼ\| < ρ, some T, ρ > 0 |
| `PastPoint E q x₀` (structure) | q is in the chart, not in M; t → 0 at q along M; (0,x₀) is an accumulation point of the coordinates at q |
| `PowerLaw` (structure) | f = A(t,x)t^(p(x)), A bounded above and below, A and p Lipschitz in x |
| `GowdyAsym` (structure) | P + v ln t and λ + v² ln t bounded and Lipschitz in θ, uniformly in t |
| `TorusChart P I 𝔥` (structure) | chart of an extension of I × Tⁿ, coordinates in ℝ × Π AddCircle (Pⱼ) |

| theorem | file | statement | assumed |
|---|---|---|---|
| `Gen.KasnerOn.follow` | `Flrw/PerturbedCurve.lean` | a timelike curve moved to a new start point and contracted in space is timelike | `KasnerOn` |
| `Gen.bridge`, `Gen.Apex.end_unique` | `Flrw/PerturbedUnique.lean`, `Flrw/PerturbedApex.lean` | boundary points of the chart with the same (0,x₀) are equal | `KasnerOn` |
| `Gen.Apex.capture`, `Gen.Apex.slice` | `Flrw/PerturbedApex.lean`, `Flrw/PerturbedSlice.lean` | coordinate segments of fixed length in the chart; \|Δxᵢ\| ≤ C t^κ at equal time | `KasnerOn` |
| **`Gen.no_past_point`**, `Gen.no_past_point_uniform` | `Flrw/Perturbed.lean` | no past boundary point over x₀; uniform form without x₀ | `KasnerNear`; `KasnerOn` for all x |
| `Gen.kasnerOn_kas`, `Gen.no_local_extension_kas_neg_of_perturbed` | `Flrw/Perturbed.lean` | the exact solutions are a special case | none |
| **`Gen.no_past_point_dmet`** | `Flrw/PerturbedDiag.lean` | −N²dt²+Σfⱼ²dxⱼ² with exponents p₀(x), pⱼ(x): pⱼ−p₀ < 1, some pᵢ < 0 at x₀ | `PowerLaw` |
| **`Gen.no_past_point_gowdy`** | `Flrw/PerturbedGowdy.lean` | polarized Gowdy, angles with v ≠ ±1 | `GowdyAsym` |
| `Gen.TimeRegion.contractible`, **`Gen.TorusChart.exists_lifted`** | `Flrw/PerturbedRegion.lean`, `Flrw/PerturbedTorus.lean` | a chart for the quotient lifts to a chart for the covering space | t is a time function |
| **`Gen.no_big_bang_point_torus`** | `Flrw/PerturbedTorus.lean` | quotient I × Tⁿ: no point outside is a limit of points with t → 0 | `KasnerNear` at each x₀, period |
| `Gen.no_big_bang_point_gowdy_torus`, `Gen.no_big_bang_point_kas_torus` | `Flrw/PerturbedGowdyTorus.lean` | polarized Gowdy on T³ with v ≠ ±1 everywhere; exact exponents pᵢ < 1, one negative | `GowdyAsym` at each angle; none |
| **`Gen.comparable_not_sufficient`**, `Gen.fex_not_kasnerNear` | `Flrw/PerturbedSharp.lean` | −dt²+f²dx² with (1/3)t⁻¹ ≤ f ≤ t⁻¹ can have a continuous extension; `cones` cannot be omitted | none |

**Not verified.** Each asymptotic bound for solutions of the field equations. The step from the manifold to the chart (5.7.3), also for `TorusChart`. Polarized Gowdy at angles with v = ±1, true spikes of Gowdy solutions, metrics without a negative exponent. Extensions in the direction t → ∞. Fournodavlos–Rodnianski–Speck-type bounds do not give `cones` and `expand` directly.

#### 5.7.8 Update 2026-12-31 (sixth run): generic polarized Gowdy data, velocities ±1 included
Namespace `Flrw.Gen`. Report with the quoted sources: `feedback/LEAN_GOWDY.md`. This section replaces "Polarized Gowdy at angles with v = ±1" and, for polarized Gowdy only, "Each asymptotic bound for solutions of the field equations" in the last paragraph of 5.7.7: the bounds follow in Lean from the published expansion, and the expansion is a hypothesis.
```lean
theorem Flrw.Gen.no_big_bang_point_generic_polarized_gowdy (X : PolExpansion P lam Pt Pθ v φ (Λ 0) τ₀ C)
    (hgen : ∀ θ, v θ ^ 2 = 1 → deriv v θ ≠ 0 ∨ deriv (deriv v) θ ≠ 0) (hΛ : ∀ j, 0 < Λ j)
    (E : TorusChart Λ (Ioi 0) (gowdy (fun t θ => P (-Real.log t) θ) fun t θ => lam (-Real.log t) θ))
    (hq : q ∈ E.U) (hqW : q ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε
```
| hypothesis | content |
|---|---|
| `PolExpansion` (structure) | Ringström, Living Rev. Relativity 13 (2010) 2, eqs. (30), (31), (35): P = vτ+φ+u, P_τ = v+w; u, u_θ, w = O(τe^(−2τ)); λ_τ = P_τ²+e^(−2τ)P_θ², λ_θ = 2P_θP_τ; period in θ |
| `ConeBd 𝔥 T C L r` (structure) | light cones depend on t, θ only; \|dθ/dt\| ≤ 1; other speeds ≤ C/t; relative change of the cones ≤ L t^(−1/2)\|Δθ\| |

| theorem | file | statement | assumed |
|---|---|---|---|
| `Gen.fam_tl`, `Gen.shift_cone` | `Flrw/PerturbedFamily.lean`, `Flrw/PerturbedShift.lean` | family of contracted timelike curves; it stays in the chart | `ConeBd` |
| `Gen.stay_of_cone`, `Gen.SCorner.limit_unique` | `Flrw/PerturbedCapture.lean` | points with the same time t → 0 and coordinates that differ by ≤ 2t have the same limit in the chart | `ConeBd` |
| `Gen.SCorner.capture_theta`, `Gen.SCorner.exists_angle` | `Flrw/PerturbedAngle.lean` | the chart contains θ-segments of length 4t; each dense set of angles contains the angle of a boundary point of the chart | `ConeBd` |
| `Gen.coneBd_gowdy` | `Flrw/PerturbedGowdyCone.lean` | polarized Gowdy has `ConeBd`, for each v | `GowdyAsym`, uniform |
| `Gen.no_big_bang_point_torus_dense` | `Flrw/PerturbedGowdyDense.lean` | an obstruction at a dense set of angles is sufficient | `ConeBd`, `KasnerNear` on a dense set |
| **`Gen.no_big_bang_point_gowdy_torus_dense`** | `Flrw/PerturbedGowdyDense.lean` | polarized Gowdy on T³, {v ≠ ±1} dense | `GowdyAsym`, uniform |
| `Gen.gowdyAsym_of_expansion`, `Gen.dense_of_generic` | `Flrw/GowdyExpansion.lean` | the published expansion gives `GowdyAsym`; the published generic condition gives density | `PolExpansion`; none |
| **`Gen.no_big_bang_point_generic_polarized_gowdy`** | `Flrw/GowdyExpansion.lean` | generic polarized Gowdy on T³ | `PolExpansion`, v² = 1 ⇒ v′ ≠ 0 or v″ ≠ 0 |

**Not verified.** The expansion itself, the map from data to (v,φ), the step from the manifold to `TorusChart`, the direction t → ∞ (on paper: Jurke 2003, Corollary 21, with Galloway–Ling–Sbierski, Theorem 3.6). Metrics with constants g^a ≠ 0 (tilted lattice), S³, S²×S¹, and Gowdy metrics with Q ≠ 0.

#### 5.7.9 Update 2026-12-31 (seventh run): generic Gowdy data with two polarizations, true spikes included
Namespace `Flrw.Gen`. Report with the quoted sources: `feedback/LEAN_GOWDY_NP.md`. This section replaces "true spikes of Gowdy solutions" in the last paragraph of 5.7.7 and "Gowdy metrics with Q ≠ 0" in the last paragraph of 5.7.8, for the generic set 𝒢_c of Ringström, Ann. Math. 170 (2009).
```lean
theorem Flrw.Gen.no_big_bang_point_generic_gowdy (X : GowdySol P Q lam Pt Pθ Qt Qθ (Λ 0)) {spikes : Finset ℝ}
    (Y : GowdyExpansionNP P Q Pt Pθ Qt Qθ (Λ 0) spikes) (hΛ : ∀ j, 0 < Λ j) (E : TorusChart Λ (Ioi 0) (gowdyτ P Q lam))
    (hq : q ∈ E.U) (hqW : q ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q, z ∈ E.W ∧ (E.φ z).1 < ε
```
| hypothesis | content |
|---|---|
| `GowdySol` (structure) | P, Q, λ differentiable and periodic in θ; equations (4), (5) for λ. The wave equations (2), (3) are not used |
| `LowExp` (structure) | Proposition 2, (9)–(12), in C⁰ and C¹, 0 < v < 1 |
| `RegularAt`, `FalseSpikeAt`, `TrueSpikeAt` | the solution, its inversion, or Inv ∘ GE of it (with q(θ₀) = 0) has these expansions near θ₀ |
| `GowdyExpansionNP` (structure) | `TrueSpikeAt` at the lifts of finitely many angles; `RegularAt` or `FalseSpikeAt` at all other angles |
| `LowBd`, `WedgeBd` | bounds of the energy densities near θ₀; the same for \|θ−θ₀\| < 4t only |

| theorem | file | statement | assumed |
|---|---|---|---|
| `Gen.gowdyNP_zero`, `Gen.futAt_gowdyNP` | `Flrw/GowdyNP.lean` | Q = 0 is `gowdy`; the light cones | none |
| `Gen.GowdySol.speedBd` | `Flrw/GowdyNPRegion.lean` | coordinate speeds ≤ C/t for each solution | `GowdySol` |
| `Gen.GowdySol.kasnerOn_strip`, `Gen.GowdySol.kasnerOn_wedge` | `Flrw/GowdyNPRegion.lean` | `KasnerOn` on a strip, on a wedge | `LowBd`, `WedgeBd` (written out) |
| `Gen.LowExp.bounds`, `Gen.lowBd_of_lowExp`, `Gen.lowBd_of_inv` | `Flrw/GowdyNPExpansion.lean`, `Flrw/GowdyNPSpike.lean` | regular angles and false spikes have `LowBd` | `LowExp` |
| **`Gen.wedgeBd_of_spike`** | `Flrw/GowdyNPSpike.lean` | true spikes have `WedgeBd` | `LowExp` of Inv ∘ GE, q(θ₀) = 0 |
| `Gen.Reg.bridge`, `Gen.Reg.end_unique`, `Gen.Reg.capture_wedge` | `Flrw/RegionBridge.lean`, `Flrw/RegionCapture.lean`, `Flrw/RegionWedge.lean` | uniqueness and capture with bounds in a wedge | `KasnerOn` on the wedge |
| **`Gen.no_big_bang_point_torus_wedge`** | `Flrw/RegionSpike.lean` | each angle has a strip, or a wedge and is isolated: no point with t → 0 | `SpeedBd`, `LowAt`, `WedgeAt` |
| `Gen.no_big_bang_point_gowdyNP` | `Flrw/GowdyNPGeneric.lean` | the same with energy densities | `GowdySol`, `LowBd`, `WedgeBd` |
| **`Gen.no_big_bang_point_generic_gowdy`** | `Flrw/GowdyNPGeneric.lean` | generic Gowdy on T³ | `GowdySol`, `GowdyExpansionNP` |
| `Gen.kasner_example`, `Gen.trueSpike_example` | `Flrw/GowdyNPExample.lean` | the hypotheses can be satisfied; the true spike example is local in θ | none |

**Not verified.** The expansions, genericity, the step from the manifold to `TorusChart`, the direction t → ∞. Lattices that are not rectangular (constants g^a ≠ 0), S³, S²×S¹. Solutions with infinitely many true spikes, or with velocity > 1 on an interval (Ringström's larger set 𝒢_{i,c}). The polarized theorem 5.7.8 is not a consequence: it permits |v| ≥ 1.

#### 5.7.10 Update 2026-12-31 (eighth run): polarized U(1)-symmetric vacuum solutions on T³ near Kasner solutions
Namespace `Flrw.Gen`. Report with the quoted sources: `feedback/LEAN_U1.md`. For polarized U(1) this section replaces the last sentence of 5.7.7. Source: Fournodavlos–Rodnianski–Speck, J. Amer. Math. Soc. 36 (2023), arXiv:2012.05888v2, Theorem 6.6.
```lean
theorem Flrw.Gen.no_big_bang_point_U1_neg (X : FRSBounds Λ p q σ A N e ω k) (hA1 : A < 1) (hA : A < -p 2) (hΛ : ∀ j, 0 < Λ j)
    (hI1 : I ⊆ Ioc 0 1) (hc : 0 < c) (hI : Ioc 0 c ⊆ I) (E : TorusChart Λ I (frsMet N ω)) (hq : q₀ ∈ E.U) (hqW : q₀ ∉ E.W) :
    ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε
```
| hypothesis | content |
|---|---|
| `FRSBounds` (structure) | (6.9), (6.10), (2.5), (6.3a) at order 0 for e, ω, k, n; (2.23b); polarized form and independence of x³ (Lemmas 2.3, 2.4); period. A = Cα̊. Index 2 is the symmetry direction |
| `KillingGrowth 𝔥 T i m Λ` (structure) | no dependence on xᵢ; speeds bounded on t ≥ τ > 0; 𝔥(w,w) ≥ m(t)²wᵢ² on the slices, m → ∞ |
| `KasnerUpToCoord 𝔥 x₀` (definition) | `KasnerNear` after a C¹ change of the space coordinates near x₀ |

| theorem | file | statement | assumed |
|---|---|---|---|
| `Gen.SCorner.slice'` | `Flrw/KillingSlice.lean` | \|Δxᵢ\| ≤ 3δ/m(t) at equal time in the chart | `KillingGrowth` |
| `Gen.SCorner.shift_improve`, `Gen.SCorner.capture_shift'` | `Flrw/KillingCapture.lean` | a symmetry shift by s ≤ s₁ keeps the points near a boundary point in a small box of the chart, s₁ uniform | translation symmetry |
| `Gen.SCorner.no_corner_of_killing` | `Flrw/KillingCapture.lean` | no boundary point | `KillingGrowth` |
| **`Gen.no_big_bang_point_torus_killing`** | `Flrw/KillingTorus.lean` | quotient I × Tⁿ, any n: no point outside is a limit of points with t → 0 | `KillingGrowth`, period, t is a time function |
| **`Gen.no_big_bang_point_torus_coord`** | `Flrw/KillingTorus.lean` | the same without symmetry | integrable speeds, `KasnerUpToCoord` at each x₀ |
| `Gen.FRSBounds.intSpeed`, `Gen.FRSBounds.coframe_growth`, `Gen.FRSBounds.killing` | `Flrw/U1Frame.lean` | speeds ≤ 3(1+A)²t^(−q); ω₃³ ≥ (1−A)t^(−κ); `KillingGrowth` | `FRSBounds`; A < min(1, \|q̃₃\|) for the last two |
| **`Gen.no_big_bang_point_U1_neg`** | `Flrw/U1Frame.lean` | polarized U(1), q̃₃ < 0 | `FRSBounds` |
| `Gen.no_big_bang_point_U1` | `Flrw/U1Frame.lean` | all backgrounds | `FRSBounds`; if q̃₃ ≥ 0 also `KasnerUpToCoord` |
| `Gen.frsBounds_kasner` | `Flrw/U1Frame.lean` | the exact Kasner solutions satisfy `FRSBounds`, A = 0 | none |

**Not verified.** The published theorem. That `frsMet` solves the vacuum equations. `KasnerUpToCoord` for q̃₃ > 0 (paper proof without a second reader: LEAN_U1.md, Lemma U). The step from the manifold to `TorusChart`. The direction t → ∞. The variation of the light cones is not needed for q̃₃ < 0, because the shifts in x³ are isometries.

**Update 2026-12-31 (ninth run): no condition on the sign of q̃₃.** Report with the quoted sources: `feedback/LEAN_U1_2.md`. This replaces the sentence on `KasnerUpToCoord` in "Not verified" above: Lemma U is in Lean.
```lean
theorem Flrw.Gen.no_big_bang_point_U1_all (X : FRSBounds₂ Λ p q σ A N e ω k) (hA : ∀ I, 3600 * A ≤ |p I| ∧ 3600 * A ≤ 1 - p I)
    (hΛ : ∀ j, 0 < Λ j) (hI1 : I ⊆ Ioc 0 1) (hc : 0 < c) (hI : Ioc 0 c ⊆ I) (E : TorusChart Λ I (frsMet N ω)) (hq : q₀ ∈ E.U)
    (hqW : q₀ ∉ E.W) : ¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ E.W ∧ (E.φ z).1 < ε
```
| hypothesis | content |
|---|---|
| `FRSBounds₂` (structure) | `FRSBounds`, and (6.3a) with N₀ = 2: the orders 1 and 2 for ω, k, n; ω(t,·), k(t,·), n(t,·) are C² |
| 3600 A ≤ min(\|q̃_I\|, 1 − q̃_I) | size of the perturbation, A = Cα̊. `no_big_bang_point_U1_all'`: such an A₀ > 0 exists for each nonflat vacuum Kasner solution, and it depends on q̃ only |

| theorem | file | statement | assumed |
|---|---|---|---|
| `Gen.ode_upper`, `Gen.ode_lower`, `Gen.Bd1.ode` | `Flrw/U1Symbol.lean`, `Flrw/U1Decay.lean` | power bounds for systems t∂ₜv = (diag(q) + E)v, with Lipschitz bounds in x for v and for its difference quotients | \|E\| small, E and its difference quotients Lipschitz |
| `Gen.system_decay` | `Flrw/U1Decay.lean` | m(x) = lim B₁/A₁ exists; B − mA = O(t^(q₂−24ε)) | two solutions A, B; q₁ + 30ε ≤ q₂ |
| `Gen.exists_deriv` | `Flrw/U1Flow.lean` | Lipschitz difference quotients give a derivative | none |
| `Gen.exists_flow` | `Flrw/U1Flow.lean` | scalar equation X' = −M(r,X): derivative in the initial value, with Lipschitz bounds | M and ∂_yM Lipschitz |
| `Gen.kasnerOn_of_columns` | `Flrw/U1Columns.lean` | `KasnerOn` from bounds on the columns of a coframe | lower bounds of the determinants |
| `Gen.KasnerUpToCoord.of_localDiffeo` | `Flrw/U1Coord.lean` | local diffeomorphism and `KasnerOn` for the pullback give `KasnerUpToCoord` | none |
| `Gen.coord_of_columns` | `Flrw/U1Adapted.lean` | steps 3 to 5 of Lemma U | bounds of `system_decay` |
| **`Gen.FRSBounds₂.kasnerUpToCoord`** | `Flrw/U1All.lean` | **Lemma U**: `KasnerUpToCoord` at each x₀ | `FRSBounds₂`, 0 ≤ q̃₃, size of A |
| **`Gen.no_big_bang_point_U1_all`**, `…_all'` | `Flrw/U1All.lean` | polarized U(1), each nonflat vacuum Kasner background | `FRSBounds₂`, size of A |
| `Gen.frsBounds₂_kasner` | `Flrw/U1All.lean` | the exact Kasner solutions satisfy `FRSBounds₂`, A = 0 | none |

**Not verified (this replaces the list above).** The published theorem. That `frsMet` solves the vacuum equations. The step from the manifold to `TorusChart`. The direction t → ∞. The comparison of the new fields with the source has no second reader.

#### 5.7.11 Update 2026-12-31 (tenth run): extensions as manifolds
Namespace `Flrw.Gen`. Report: `feedback/LEAN_MANIFOLD.md`. This section replaces each remark "the step from the manifold to the chart" (also "to `TorusChart`") in the lists "Not verified" of 5.7.3 to 5.7.10: this step is proved.
```lean
theorem no_manifoldExtension_flrw (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) : IsEmpty (ManifoldExtension (pos n) (flrw p) X)
theorem no_manifoldExtension_kasner_vacuum (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) (hflat : ∀ i, p ≠ Pi.single i 1) :
    IsEmpty (ManifoldExtension (pos n) (kas p) X)
theorem kasner_manifoldExtension_iff (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) :
    (∃ (X : Type) (_ : TopologicalSpace X) (_ : T2Space X) (_ : ConnectedSpace X) (_ : ChartedSpace (V n) X)
      (_ : IsManifold 𝓘(ℝ, V n) 1 X), Nonempty (ManifoldExtension (pos n) (kas p) X)) ↔ ∃ i, p = Pi.single i 1
```
Here X is any connected Hausdorff C¹ manifold modelled on ℝ^(1+n) (`[TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X]`), in any universe.

| definition | content |
|---|---|
| `LorentzMetric n X` | a form on each tangent space, a continuous section of the Mathlib bundle of bilinear forms, Minkowski in a suitable basis at each point |
| `ManifoldExtension M 𝔥 X` | a `LorentzMetric` on X and a map ι of class C¹ on M, injective, an immersion, isometric, ι(M) ≠ X |
| `TorusExtension P I 𝔥 X` | the same for the quotient I × Tⁿ; ι is defined on ℝ × Tⁿ, the conditions are on ι ∘ `cov P` |
| `NoBigBangPoint P I 𝔥` | the conclusion of the theorems on `TorusChart` (5.7.7 to 5.7.10) |
| `TorusExtension.NoPointAtInfinity` | **hypothesis, not proved**: no boundary point at which t → ∞ |

| theorem | file | statement | assumed |
|---|---|---|---|
| `LorentzMetric.continuousOn_inChart`, `LorentzMetric.lorentzAt_inChart` | `Flrw/Manifold.lean` | the components in a chart are continuous and Lorentzian | none |
| `exists_chart_inverse`, `isOpen_image_of_immersion` | `Flrw/Manifold.lean` | inverse function theorem in a chart; ι(M) is open | none |
| **`ManifoldExtension.exists_local`** | `Flrw/Manifold.lean` | an extension as a manifold gives a `LocalExtension` | M open and not empty |
| **`no_manifoldExtension_flrw`**, `no_manifoldExtension_cmul`, `no_manifoldExtension_kas`, **`no_manifoldExtension_kasner_vacuum`** | `Flrw/ManifoldModel.lean` | no continuous Lorentzian extension | none, apart from the ranges of the parameters |
| **`kasner_manifoldExtension_iff`** | `Flrw/ManifoldModel.lean` | vacuum Kasner: extension if and only if flat; Minkowski space is the extension | none |
| `TorusExtension.away_from_zero`, `TorusExtension.time_large` | `Flrw/ManifoldTorus.lean` | near a point outside I × Tⁿ: t ≥ ε; for I = (0,∞) t → ∞ | `NoBigBangPoint` |
| `TorusExtension.isEmpty_of_noPointAtInfinity` | `Flrw/ManifoldTorus.lean` | no extension of (0,∞) × Tⁿ | `NoBigBangPoint`, `NoPointAtInfinity` |
| `kas_torus_time_large`, `polarized_gowdy_time_large`, `gowdy_time_large`, `U1_away_from_zero`, `gowdy_inextendible_of` | `Flrw/ManifoldGowdy.lean` | the manifold form for the metrics on T³ (Kasner: Tⁿ) | the hypotheses of 5.7.7 to 5.7.10; the last one also `NoPointAtInfinity` |

**Not verified.** `NoPointAtInfinity` (on paper: future completeness and Galloway–Ling–Sbierski). The expansions and bounds of 5.7.8 to 5.7.10. No instance of `TorusExtension` is constructed. The converse direction, from a chart to a manifold, is proved only for charts with domain ℝ^(1+n) (`ExtChart.toManifold`).

# Lean: one entry point for all finished libraries (2026-12-30)

Code: `lean/Censorship/Index.lean`. Table: `lean/INDEX.md` (copied below as Section 5). The only change to an existing file is one `[[lean_lib]]` entry `Censorship` at the end of `lean/lakefile.toml`.

## 1. Result

1.1 `lake build Censorship` succeeds (18,700 jobs). The build ran while two other agents edited `Certificates/` and `Sobolev/`. So it is a snapshot from 13:52.

1.2 The index has `#check` and `#print axioms` for 71 headline theorems. Each prints exactly `[propext, Classical.choice, Quot.sound]`.

1.3 The index also walks every declaration of every imported project module. The output is below. The build fails if any other axiom appears, so `sorryAx` and the `native_decide` axioms are excluded.

```
4659 project declarations; axioms used: [propext, Classical.choice, Quot.sound]
```

A text search for `sorry`, `native_decide`, and `axiom` declarations in the imported folders finds only comments and reports.

1.4 **The main gap.** Lean checks implications. For gravity, the unproved inputs that matter most are these.
- 1.4.1 The microlocal estimates (3.9), (5.3), (5.9). Paper only.
- 1.4.2 The map Φ itself, local existence, and the constraint and energy estimates. Paper only.
- 1.4.3 Transversality (a growing mode that is not gauge), and (M′). Not proved; numerical.
- 1.4.4 (E_c). Not proved anywhere. (X) is from a preprint.
- 1.4.5 (L), (J), (E) of the lifetime reduction. Not proved anywhere.
- 1.4.6 The Reiterer–Trubowitz error bounds. External.

1.5 The fourth-order results have the smallest gap. Existence of solutions is now a Lean theorem. A person must only compare the definitions of the equations with a source.

## 2. Line counts

| library | files | lines | in the index |
|---|---|---|---|
| Interior | 17 | 3,960 | yes |
| Certificates | 27 | 11,474 | yes (without the two new files) |
| Countable | 3 (+ root) | 1,231 | yes |
| Nontrap | 4 (+ root) | 1,716 | yes |
| Prevalence | 5 (+ root) | 1,156 | yes |
| Spectral | 11 (+ root) | 2,545 | yes |
| Assemble | 5 (+ root) | 1,055 | yes |
| KerrW1s | 16 (+ root) | 3,756 | yes |
| KSelfSimilar | 1 (+ root) | 97 | yes |
| Reduction | 2 (+ root) | 282 | yes |
| SinghZheng | 5 (+ root) | 902 | yes |
| Sobolev | 12 (+ root) | 3,221 | **no** |
| Censorship | 1 | 218 | new |

The sum over the imported libraries is 28,174 lines. It includes generated data files.

## 3. Not imported, and notes

3.1 `Sobolev/` is not imported, as instructed. `feedback/LEAN_SOBOLEV.md` describes it. I did not build it. So the index confirms nothing about it.

3.2 `Certificates/CutCone.lean` and `CutOuter.lean` appeared during my work and had no build output at the snapshot. They are **not imported**. Their build output exists now (13:52), but I ran no more builds. All other `Certificates/` modules are imported, including `Main.lean` and `RayMean.lean`, which the other agent built during my work.

3.3 The other agent changed names during my work. `Certificates/Audit.lean` failed once (`Unknown constant BondiSolution.good`). `Certificates.positivity` became `Certificates.small_data_positivity`. Both are settled in the snapshot. Run the build again after the other agents finish.

3.4 Another agent added a new library `Quasi` to `lakefile.toml` at the end of my work. It is **not imported**.

3.5 `feedback/LEAN_START.md` and `lean/PLAN.md` say that existence of solutions is a hypothesis. That is out of date (`Certificates.small_data_positivity`).

## 4. Duplicates: candidates for a later merge (nothing merged)

A search over all imported theorems found no two substantial theorems with the identical type in different libraries. The exact matches are two trivial helper lemmas (4.9). The other items are the same mathematics in two forms.

4.1 Two definitions of "shy": `Interior.Shy` (`TheoremA.lean`, compactly supported probe, subset of a Borel set) and `Prevalence.IsShy` (`Probe.lean`, Borel set). `Interior.LineThin.shy` and `Prevalence.isShy_of_null_lines` prove the same step.

4.2 Line arguments: `Interior.LineThin.interior_empty` and `LineThin.random` against `Prevalence.interior_eq_empty_of_null_lines`, `closed_once`, and `null_of_condLaw`.

4.3 `Assemble.tube_closed` (`Tube.lean`) is a copy of the proof of `Spectral.tube_theorem` with a stronger conclusion. The original can follow from the copy.

4.4 Hypothesis lists: `Interior.Reduced` and `Spectral.Reduced₀` differ only in `noMult`. `Interior.LevelHyp` and `Spectral.LevelEst` differ only in `noMult`. `Interior.Reduced₂` and `Assemble.Second` carry the same fields.

4.5 Data families: `Interior.Family`, `Spectral.FamilyMod`, and `Assemble.Data` repeat `mem`, `line`, `indep`. `Assemble.Data` repeats both fields of `Interior.ClosedHyp`.

4.6 Symmetry: `Spectral.SymHyp` and `Assemble.AffineSym` repeat `A_zero`, `A_add`, `conj`, `proper`.

4.7 `Assemble.stable_set` is `Spectral.Reduced₀.main` with the arguments packed into `Second`.

4.8 `Certificates`: `BondiSolution` and `BondiSystem` state the same equations for one and for several fields. `Profile.by_parts` and `TwoField.by_parts₂` are the one-field and two-field forms. `reduction` and `reduction₂` likewise.

4.9 Trivial helpers: `nrm` in `Spectral/ParamExample.lean` and `Interior/Example.lean`; `ConeData.Λ0` and `ConeData.Λ_nonneg` inside `Certificates/ConeBounds.lean`. The example files `Spectral/TubeExample.lean`, `Interior/Example.lean`, and `Example2.lean` repeat small lemmas (`low_eq`, `S_eq`, `S_le`, `expa`, `F_diff`, `F_lip`).

## 5. Theorem table and unproved hypotheses

### 5.1 How to read the tables (inside this report, "3.x" means 5.3.x and "4.x" means 5.4.x)

1.1 The column "assumed" gives the numbers of the hypothesis groups in Section 3. "None" means that the statement has no hypothesis about the model. Ordinary parameter conditions (for example ρ < 1) stay in the statement column.

1.2 No project file declares an `axiom`. So every input is a theorem argument, a `structure` field, or a definition.

### 5.2 Headline theorems

#### 5.2.1 Interior (stability near the echoing solution, abstract form)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Interior.existence` | `Interior/Theorems.lean` | For each small admissible datum there is a correction b = O(‖f‖²) such that the orbit decays like rⁿ, r < 1. | 3.1 |
| `Interior.lipschitz` | `Interior/Theorems.lean` | b is unique and Lipschitz in f with constant O(ε). r < 1. | 3.1, 3.2 |
| `Interior.graph` | `Interior/Theorems.lean` | The decaying small data are exactly the graph of a function β. r < 1. | 3.1, 3.2, 3.3 |
| `Interior.reduced_main` | `Interior/Levels2.lean` | The three statements above, from a shorter list, for all large n. ρ < 1. | 3.4 |
| `Interior.theoremA` | `Interior/TheoremA.lean` | The data whose orbit obeys bounds b n ≤ B rⁿ form a closed set that meets each line in direction y at most once. It is nowhere dense and shy. | 3.1, 3.2, 3.8 |
| `Interior.theoremA_bounded` | `Interior/TheoremA.lean` | The same for r ≥ 1 and all data whose orbit stays in a small ball. No rate. | 3.1, 3.2, 3.8 |
| `Interior.theorem4` | `Interior/Theorem4.lean` | Parameters θ = O(‖f‖) can be tuned such that the orbit decays. r < 1. | 3.1, 3.9 |

#### 5.2.2 Spectral (discrete spectrum, symmetry slice, energy estimates)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Spectral.exists_spectral_projection` | `Spectral/Projection.lean` | A bounded operator with the two-norm estimate has a finite-rank spectral projection for \|z\| ≥ ρ. | 3.5 |
| `Spectral.QCAt.finite_spectrum` | `Spectral/Discrete.lean` | It has finitely many spectrum points with \|z\| ≥ ρ. | 3.5 |
| `Spectral.Reduced₀.existence` | `Spectral/Radii.lean` | In each interval (ρ₀,ρ₁), ρ₁ ≤ 1, there is a rate ρ with existence. | 3.6 |
| `Spectral.Reduced₀.main` | `Spectral/Radii.lean` | The same with existence, Lipschitz dependence, and graph. | 3.6, 3.7 |
| `Spectral.fields_of_energy` | `Spectral/Energy.lean` | An energy inequality and two product estimates imply the estimates (5.4), (5.5), (5.8). | 3.11 |
| `Spectral.tube_theorem` | `Spectral/Tube.lean` | Data that stay near the symmetry orbit of solution 1 meet each line in direction y at most once. The set is nowhere dense and shy. 2r₀ ≤ r. | 3.1, 3.2, 3.10 |

#### 5.2.3 Assemble (from the estimates to probability zero)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Assemble.stable_set` | `Assemble/Main.lean` | Existence, Lipschitz dependence, and graph at a rate ρ in (ρ₀,ρ₁), ρ₁ ≤ 1. | 3.6, 3.7 |
| `Assemble.thin` | `Assemble/Main.lean` | The bad set (orbit stays near the symmetry orbit for all time) lies in a closed set that meets each line in direction y at most once. ρ₁ > 1. | 3.6, 3.7, 3.12 |
| `Assemble.main` | `Assemble/Main.lean` | The bad set is nowhere dense, shy, and null for every translate of a Gaussian measure with y in its Cameron–Martin space. | 3.6, 3.7, 3.12, 3.13 |
| `Assemble.null_noise` | `Assemble/Main.lean` | A subset of a closed line-thin set has probability zero for noise z(w) + t·y with t independent and atomless. | none (the set condition is an argument) |
| `Assemble.null_gaussian` | `Assemble/Main.lean` | The same for Gaussian noise. | 3.13 |
| `Assemble.Example.thin_example` | `Assemble/Example.lean` | A linear example satisfies all hypotheses of `thin`. So they are consistent. | none |

#### 5.2.4 Certificates (fourth-order results, spherical model)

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

#### 5.2.5 Countable (echoing and entropy)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Countable1.countable_of_echoing` | `Countable/Echoing.lean` | Only countably many amplitudes on a line have a non-monotone echoing profile with given ρ, β. | 3.15, 3.16 |
| `Countable1.countable_of_countably_many_pairs` | `Countable/Echoing.lean` | The same for countably many pairs (ρ,β). | 3.15, 3.16 |
| `Countable1.entropy_bound` | `Countable/Dimension.lean` | Naked labels have dimension ≤ h, and amplitudes have dimension ≤ h/β under a growth bound. | 3.15, 3.17 |
| `Countable1.not_right_continuous` | `Countable/Examples.lean` | (X) and (E_c) do not imply right continuity of v_*. | none (counterexample) |
| `Countable1.sharp_line` | `Countable/Examples.lean` | An abstract example satisfies (X), (E_c) on an interval of amplitudes. | none |
| `Countable1.sharp_nonmonotone` | `Countable/Examples.lean` | Its blueshift is not monotone in every dyadic block. | none |

#### 5.2.6 Prevalence ("almost every perturbation")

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

#### 5.2.7 Nontrap (the inequality j > 0)

| theorem | file | plain statement | assumed |
|---|---|---|---|
| `Nontrap.jN_lower` | `Nontrap/Main.lean` | The truncated 100-term function satisfies j ≥ 0.094. | none |
| `Nontrap.abs_j_sub` | `Nontrap/Main.lean` | Truncation bound for j with summable coefficient differences and μ > 0. | none |
| `Nontrap.j_lower` | `Nontrap/Main.lean` | j ≥ 0.0939 for every function within the stated distance of the data file. | 3.19 |

#### 5.2.8 Older libraries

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

### 5.3 Hypotheses that Lean assumes and does not prove

This is the gap between what Lean checked and the informal theorems.

Labels for the status. "Paper" means a written proof in a project note, not checked by Lean and not read by a human specialist. "Not proved" means that no document proves it. "IP3" is `feedback/INTERIOR_PROOF_V3.md`. Its reviewer read version 2, not the repairs in version 3. I took each status from the named documents. I did not check the proofs.

**One gap applies to 3.1 to 3.12.** Lean has no definition of the Einstein–scalar half-period map Φ (or F). Its existence and the identification with the fields is IP3 Sections 1.3, 1.5, 2 (paper).

#### 5.3.1 `Interior.Hyp` (`Interior/Statement.lean`)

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

#### 5.3.2 `Interior.DiffHyp`

| number | fields | content | status |
|---|---|---|---|
| 3.2.1 | `low2_le, Pr_low2, S_low2, P_low2` | level k−2 bounds (H14) | paper, IP3 5.2 |
| 3.2.2 | `contract2, expand2` | splitting at level k−2 (H15) | paper, IP3 5.2.2 |
| 3.2.3 | `diff_low2` | (5.8) (H16) | paper, IP3 5.5.1; derived from 3.11 |
| 3.2.4 | **`diff_low`** | (5.9) (H17) | paper, IP3 5.5.2; **microlocal** |
| 3.2.5 | `tangent2` | chart estimate at level k−2 (H18) | paper, IP3 Lemma 4.2 |

#### 5.3.3 `Interior.ChartHyp`

`Pr_top, Psi_Pr` (H19, H20). Paper, IP3 4.2 and Lemma 4.2.

#### 5.3.4 `Interior.Reduced` and `Interior.Reduced₂` (`Interior/Levels.lean`, `Levels2.lean`)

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

#### 5.3.5 `Spectral.QCAt`

One power satisfies ‖Tʲu‖ ≤ a‖u‖ + p(u), a < ρʲ, p compact. For the linearized map it follows from 3.4.3 (`QCAt.of_rate`). Paper, IP3 Proposition 3.3.

#### 5.3.6 `Spectral.Reduced₀` (`Spectral/Radii.lean`)

As 3.4 without `noMult`. Fields: `LevelEst` on levels k and k−1 (3.4.2, **3.4.3**), 3.4.1, 3.4.5, **`top`**, `quad`, `cont`, `inv`.

#### 5.3.7 Level k−2 input

`Assemble.Second` (also the arguments `hl`, `h₂` of `Reduced₀.main`): `LevelEst` at level k−2, `J₂_map`, `constr₂`, `c_comp₂`, `R_comp₂`, `diff2`, **`diff1`**. Status as in 3.4.

#### 5.3.8 `Interior.Family` and `Interior.ClosedHyp` (data for Theorem A)

| number | fields | content | status |
|---|---|---|---|
| 3.8.1 | `mem` | the data satisfy the constraints | paper, `feedback/NEXT_INTERIOR.md` 3.1; IP3 Lemma 4.2 |
| 3.8.2 | `line_low, line_un` | (3.1), (3.2): dependence on the data and parameters | paper, NEXT_INTERIOR.md Lemmas 1 and 2 |
| 3.8.3 | **`indep`** | the direction y is transversal to the parameter directions in E | **not proved**. It follows from assumption (Y) (a growing spherical mode that is not gauge). (Y) is numerical only |
| 3.8.4 | `U_cont, ball_closed` | continuity into X^(k−1), weak closedness of balls | paper (IP3 (5.5)); standard |

For r ≥ 1 the symmetry modes are not in E. So the symmetry parameters cannot be parameters here. `tube_theorem` handles them.

#### 5.3.9 `Interior.ParamHyp` (Theorem 4)

`mem, size, cont, lin`, with Λ invertible. Paper, IP3 7.2, **conditional on (M′)**. (M′) says that the only exceptional modes are gauge, scaling, shift, and one growing mode. (M′) is **not proved** (numerical).

#### 5.3.10 `Spectral.SymHyp`, `SliceSplit`, `FamilyMod`

| number | fields | content | status |
|---|---|---|---|
| 3.10.1 | `SymHyp` (`A_add, conj, A_M, proper, act, act1, act2, π_σ, π_low2, σ_le, π_Pr, Pr_σ`) | scaling and shift symmetry | argued briefly in `feedback/LEAN_SPECTRAL.md` 5.3.3. I found no full written proof |
| 3.10.2 | `SliceSplit` | splitting on the slice | derived in Lean (`Assemble.slice_split`) from level estimates |
| 3.10.3 | `FamilyMod.mem, size, line` | data family | as 3.8.1, 3.8.2 |
| 3.10.4 | **`FamilyMod.indep`** | transversality modulo symmetry | **not proved**, as 3.8.3 |

`ClosedHyp` as in 3.8.4.

#### 5.3.11 `Spectral.EnergyHyp` and `FlowHyp`

| number | fields | content | status |
|---|---|---|---|
| 3.11.1 | `energy₁, energy₂, prod₁, prod₂` | energy inequalities and product estimates | paper, IP3 5.2.3, 5.5.1. `feedback/LEAN_SOBOLEV.md` reports Lean proofs for a class of systems on the torus. `Sobolev` is not imported here, and nothing shows that the reduced Einstein system is in that class |
| 3.11.2 | `nl_sol, nl_bound, li_sol` | local existence and the bound (2.5) at level k | paper, IP3 1.5, 2.3 |

#### 5.3.12 `Assemble.AffineSym` and `Assemble.Data`

| number | fields | content | status |
|---|---|---|---|
| 3.12.1 | `AffineSym` (`affine, A_zero, A_add, smooth, lip, lip₁, lip₂, conj, A_c, proper, modes, proj₁₂`) | symmetry | as 3.10.1; `proj₁₂` is IP3 (H22) |
| 3.12.2 | `mem, size, line, U_cont, ball_closed` | data family | as 3.8 |
| 3.12.3 | **`indep`** | a component of the direction grows faster than ρ₁ᵐ modulo symmetry, ρ₁ > 1 | **not proved** (IP3 5.1.6 (b) says so). It follows from a growing mode that is not gauge (numerical) |

#### 5.3.13 `Prevalence.CMPair` and `IsGaussian`

The noise is Gaussian and the direction y is in its Cameron–Martin space. This is a choice of noise. `cmPair_dual` gives examples. To apply it to the model, one must show that the growing direction is such a vector. NEXT_INTERIOR.md Theorem A (iii) states this on paper (smooth Y), given (Y).

#### 5.3.14 Analyticity in the amplitude

`raymean_solutions` and `raymean_two_solutions` assume that s ↦ K(1,1) is analytic at 0. Paper, `feedback/ANALYTIC.md` Theorem 1.

#### 5.3.15 `Countable1.Line`

| number | field | content | status |
|---|---|---|---|
| 3.15.1 | `s_pos, V_pos` | positivity | definitions |
| 3.15.2 | **`blowup`** (X) | blueshift is unbounded before the first singular ray | cited preprint arXiv:2610.20469; not proved in the project |
| 3.15.3 | **`order`** (E_c) | (1 − e^(−K))/s² is nondecreasing in s | **not proved anywhere**; numerical support only |

#### 5.3.16 `Countable1.Echoing`

`cont, period, nonmono, asym` define the class of profiles in the theorem. That a given naked solution is in this class is **not proved**. For solution 1 non-monotonicity is numerical.

#### 5.3.17 `Countable1.Piece` (entropy theorem)

| number | field | content | status |
|---|---|---|---|
| 3.17.1 | `K_nonneg` | K ≥ 0 | expected (λ ≤ 1); `feedback/LEAN_COUNTABLE.md` 3.1 did not check it |
| 3.17.2 | `hist_cont, translates` | compactness of the history, assumption (B) | **not proved** (`feedback/NOLIMIT.md` 3.6) |
| 3.17.3 | `cover` | entropy ≤ h gives the class count | paper, NOLIMIT.md Theorem 2 |
| 3.17.4 | `V_ge, V_le, s_le, start` | uniform constants of one piece | definition of the piece |
| 3.17.5 | Ω compact, invariant, with no monotone element | limit histories are never monotone | a condition that defines the class |

#### 5.3.18 `Prevalence.SmoothNoise`

| number | field | content | status |
|---|---|---|---|
| 3.18.1 | `borel, mono, dil, D_meas, D_smul` | measurability and scaling of the set | paper, `feedback/SMOOTHNOISE.md` Lemma 2 |
| 3.18.2 | `amp` | almost every amplitude line meets the set in a null set | paper, SMOOTHNOISE.md Lemma 1, **under (X) and (E_c)** (3.15.2, 3.15.3). Lean has the three cases (`countable_of_echoing`, `fast_growth_null`, `entropy_bound`) but does not connect them to the set |
| 3.18.3 | `equiv` | laws of dilated and rescaled noise | paper, SMOOTHNOISE.md Step 4. `step4` reduces it to facts on the Brownian integral that Lean does not have |
| 3.18.4 | `IsGaussian (law of res)`, `CMPair` (`shifted`) | the noise is Gaussian on Cⁿ | paper, SMOOTHNOISE.md 4.1 |

#### 5.3.19 `Nontrap.j_lower`

`hD`, `hμ`: the exact solution is within 4/2²⁵ and 86/2⁴⁰ of the data file. External theorem of Reiterer and Trubowitz (computer-assisted). Lean does not prove it, and the transcription of the bounds was not compared with the paper (`feedback/LEAN_NONTRAP.md` 2.3.1). Also outside Lean: j = (X/R)∂_X R, and "j > 0 implies no trapped null geodesics" (IP3 3.1; `feedback/INTERIOR.md` 3.1).

#### 5.3.20 `KerrW1s.HolonomyDatum.Valid` and `GeomDatum.GeomValid`

Full field tables: `kerr_w1s/LEAN.md` 4.2 and 4.3. Source document: `kerr_w1s/VERIFY.md`.

| number | group | status |
|---|---|---|
| 3.20.1 | measurability, null set (`meas_*, null_Nul`) | paper, VERIFY.md Steps 2, 3 |
| 3.20.2 | hypotheses (H1)–(H3) of the lemma (`Γn_Ls, gram, U_unit, lorentz, bound_C0, bound_B`) | hypotheses of the lemma itself |
| 3.20.3 | `change_of_variables`, loop equations (`loop_ode, transport, M_*, y_cont`) | paper, VERIFY.md Steps 3, 5, 6 |
| 3.20.4 | `hol_smooth`, **`hol_deriv`** (one constant C3 for all r) | VERIFY.md Step 7; LEAN.md marks it "assumed, not proved" |
| 3.20.5 | the other 21 fields of `GeomValid` (definitions, Levi-Civita identities, smoothness) | standard geometry; not derived from (H1) |

`Params.Admissible` and `SlowGrowth Q` are conditions on the parameters.

#### 5.3.21 `KSelfSimilar`

`a1`, `A1` are the printed formulas (5.44), (5.45) of Singh–Zheng, entered as definitions. Their correctness is checked on paper in `k_selfsimilar/REFEREE.md` 4.

#### 5.3.22 `Reduction`: (L), (J), (E)

(L): superlevel sets of the lifetime are open. (J): the jump hypothesis. (E): the countable open cover. **None is proved anywhere** (`routes/REDUCTION_CHECK.md`). The Baire property of the data class is paper (same file). (J) is equivalent to the conclusion when (L) holds.

#### 5.3.23 `SinghZheng.Printed`

These are printed statements of arXiv:2605.16095. They are assumed in order to show a contradiction with Lemma 5.36. They are not claims of this project.

### 5.4 Definitions that a human must compare with a source

4.1 `Certificates.BondiSolution` and `BondiSystem` (the equations; ANALYTIC.md (2.1)), and `K2data`. No printed source was checked (`feedback/LEAN_START.md` 0.1).

4.2 The functionals `K₂`, `W₄`, `E₁`, and the classes `Admissible`, `Data`, `LipProfile` (function class conditions, not physics inputs).

4.3 `Interior.Existence`, `Lipschitz`, `Graph`; `Assemble.BadSet`; `Spectral.TubeSet`; `Nontrap.j` and the data file; `Reduction.OpenSuperlevels`, `Jump`.

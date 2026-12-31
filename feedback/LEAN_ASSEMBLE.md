# Lean: slice splitting, affine symmetry, and one theorem from hypotheses to probability zero (2026-12-30)

Code: `lean/Assemble/`. Build output: `lean/Assemble/build.log`. No existing library file was changed. One `[[lean_lib]]` entry `Assemble` was added to `lakefile.toml`.

## 1. What builds

`lake build Assemble` succeeds (18,534 jobs). There is no `sorry`, no `native_decide`, and no new axiom.

```
'Assemble.stable_set' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.slice_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.act_affine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.thin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.main' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.null_noise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.null_gaussian' depends on axioms: [propext, Classical.choice, Quot.sound]
'Assemble.Example.thin_example' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (18534 jobs).
```

| file | lines | content |
|---|---|---|
| `Slice.lean` | 219 | two-level estimate on the slice; `slice_split` gives `SliceSplit` |
| `Affine.lean` | 59 | `act_affine`: the estimate `ActEst` for `A g v = L g v + s g` |
| `Tube.lean` | 170 | `tube_closed`: `tube_theorem` with a closed superset |
| `Main.lean` | 444 | hypothesis lists and final theorems |
| `Example.lean` | 161 | the hypotheses of `thin` are not contradictory |
| `Assemble.lean` | 2 | root |

## 2. Theorems (`Main.lean`)

- 2.1 `stable_set`: existence, Lipschitz dependence, and graph of the stable set. Inputs: `Reduced₀`, `Second`. A rate ρ exists in each interval (ρ₀,ρ₁), ρ₁ ≤ 1.
- 2.2 `thin`: the bad set lies in a closed set that meets each line in the direction `y` at most once. The bad set is: small `z` such that, for some small θ, the orbit of `U θ z` under the half-period map stays for all half periods near the symmetry orbit. There is no rate.
- 2.3 `main`: from the same hypotheses plus a Gaussian measure μ with `y` in its Cameron–Martin space, the bad set is nowhere dense, shy, and every translate of it has μ-measure zero.
- 2.4 `null_noise`: the same for noise `z(w) + t y` where `t` is independent of `w` and has no atoms. It applies to the closed set of 2.2.
- 2.5 *Plain meaning.* If the listed analytic estimates hold, then a randomly perturbed datum has probability zero of staying near solution 1 or its rescaled and shifted copies forever.

The Gaussian theorem of `lean/Prevalence/` connects without an obstacle. The only new condition is `CMPair μ y f`.

## 3. Trust base

Lean does not check that the Einstein–scalar system satisfies these. Numbers: INTERIOR_PROOF_V2.md, Section 5.2.

| class | hypothesis (Lean field) | row |
|---|---|---|
| microlocal | two-level linear estimate on levels k, k−1, k−2 (`level`, `level₁`, `level₂`) | (3.6); replaces (H7), (H15) |
| microlocal | `top` | (H9) = (5.3) |
| microlocal | `diff1` | (H17) = (5.9) |
| energy/product | `quad`, `cont`, `diff2` | (H10), (H11), (H16) |
| energy/product | `J_map`, `J₂_map`, `proj₁₂` (T and Π agree on the levels) | (H4), (H8), (H14) |
| energy/product | `conj` (the true solution map commutes with scaling and shift) | covariance |
| energy/product | `size`, `line`, `U_cont` (the data family) | NEXT (3.1) |
| constraint | Π² = Π and TZ ⊂ Z on three levels (inside `level*`) | (H3), (H4), (H14) |
| constraint | `constr`, `constr₁`, `constr₂`: 𝒞 is C² with a bounded right inverse | (H13), (H18) |
| constraint | `c_comp`, `R_comp`, `c_comp₂`, `R_comp₂`, `inv` | (H12), (H13), (H18) |
| constraint | `mem`, `A_c` | data and action keep 𝒞 = 0 |
| linear algebra/topology | `ρ_pos`, `J*_inj`, `J*_norm`, Rellich compactness, `ball_closed` | (H1), (H2), (H14) |
| linear algebra/topology | `affine`, `A_zero`, `A_add`, `smooth`, `lip`, `lip₁`, `lip₂`, `proper`, `modes`; Γ, Θ finite-dimensional | symmetry |
| linear algebra/topology, **needs mode data** | `indep` (transversality) | see 4.5 |
| noise | μ Gaussian, `CMPair μ y f` | — |

Local well-posedness is not a separate field. It is inside the statement that `Φ` is the solution map and satisfies these estimates.

Derived in Lean, so not inputs: (H5)–(H8) spectral splitting; (H13), (H18), (H20) chart and tangent estimates from the constraint maps; (H19), (H21); Πσ = σ; Tσ = σa for the linearized symmetry modes σ = Ds(0); the projection π onto the symmetry component; the slice and its splitting.

## 4. Findings

- 4.1 **`LevelEst.slice` did not fit at level k−2.** It needs π bounded by the next lower norm and a linear map on that lower space. At level k−2 this means data on X^{k−3} that no hypothesis list has. Fix: the correction σπTⁿ has finite rank, so it goes into the compact map (`levelEst_slice`). Then π must be bounded on the same level only.
- 4.2 **One new compatibility was needed:** J₁Π₁ = Π₂J₁ (`proj₁₂`). `Reduced₂` relates only levels k and k−2.
- 4.3 **`tube_theorem` drops the closed superset.** Its statement gives "nowhere dense" and "shy" for the set, but no measurable line-thin superset. The noise statements need one. `tube_closed` is a copy of the proof with the stronger conclusion. The original could be replaced by it.
- 4.4 **"Closed" holds for the superset only.** Closedness and measurability of the bad set itself are not proved. Probability zero means outer measure zero.
- 4.5 **Transversality is now stated without the projection P:** if `Tᵐ Π (h Y₀ + G₀ θ)` stays within B ρ₁ᵐ of the symmetry modes for all m, then h = 0 and θ = 0. Here ρ₁ > 1 is free. So the direction needs a component on modes with |z| > ρ₁, independent of the parameter directions modulo the symmetry. This is a fact about the concrete linearization. It does not follow from the other hypotheses.
- 4.6 **The radius is not free.** The slice splitting holds for all ρ ≥ ρ₀ outside a finite set. `thin` picks ρ in (max(ρ₀,1), ρ₁) and a smaller radius for the original map.
- 4.7 **`stable_set` does not use the symmetry.** Its unstable space contains the two symmetry modes (|z| = 1). So its codimension counts them. A graph statement on the slice is not written. The parts for it exist (`slice_hyp`, `slice_split`, `Interior.graph`), but the chart condition `ChartHyp` on the slice is not proved.
- 4.8 **The example is small.** `Y = ℂ`, linear map, no constraint. It shows that the hypothesis list of `thin` is consistent. It does not test the constraint terms or the nonlinear estimates.

## 5. Cost

- 5.2 Clock time: about 47 minutes, including builds.
- 5.3 Build rounds (`lake build Assemble`): 10 up to the first full success with the example, 8 with errors. One more run wrote `build.log`.
- 5.4 Size estimates of LEAN_SPECTRAL.md: slice splitting 150–300 (actual 219); affine instance 50–100 (actual 59, for the estimate only; the other fields of `SymHyp` are proved inside `thin`).

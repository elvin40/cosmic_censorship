# Lean: discrete spectrum, slice for the symmetry, and (5.4), (5.5), (5.8) from energy estimates (2026-12-30)

Source: INTERIOR_PROOF.md 1.4 (D), 3.6, 5.2, 5.5; LEAN_INTERIOR.md sections 8–14. Code: `lean/Spectral/`. The scope was changed during the work (overlap with `lean/Interior/`). The general discreteness theorem was kept, because the Interior files do not contain it.

## 1. Result

- 1.1 `lake build Spectral` succeeds: 11 files, 2,544 lines. There is no `sorry`, no `native_decide`, and no new axiom. `Audit.lean` prints 24 theorems; each uses only `propext`, `Classical.choice`, `Quot.sound`. Output: `lean/Spectral/build.log`.
- 1.2 **Discrete spectrum: proved.** The hypothesis "no multiplier of modulus ρ" of the reduced list is now a theorem for all ρ ≥ ρ₀ outside a finite set.
- 1.3 **Symmetry modes 𝖲, 𝖢: removed.** Theorem A holds for the set of data whose orbit stays near the symmetry orbit of solution 1, for all time, with no bound on the drift. The splitting on the slice is an input (5.1 below).
- 1.4 **Theorem 4: consistency example done.**
- 1.5 **(5.4), (5.5), (5.8): derived** from one energy inequality and two product estimates.
- 1.6 *What Lean does not check:* that the Einstein–scalar system satisfies the energy inequality, the product estimates, (3.6), (5.3), and (5.9).
- 1.7 *Plain meaning.* The list of unproved inputs is shorter. The microlocal estimates (3.6), (5.3), (5.9) are not touched.

## 2. Files

| file | lines | content |
|---|---|---|
| `Gauge.lean` | 172 | two-norm estimate, `QCAt T ρ`: one power satisfies ‖Tʲu‖ ≤ a‖u‖ + p(u), a < ρʲ, p compact |
| `Discrete.lean` | 288 | eigenvalues, finite multiplicity, finiteness, isolation |
| `Projection.lean` | 320 | projection, its range, invariant subspaces, two levels |
| `Radii.lean` | 192 | real Hilbert spaces; `noMult` removed from the reduced list |
| `Energy.lean` | 308 | (5.4), (5.5), (5.8), with example |
| `ParamExample.lean` | 64 | example for `ParamHyp`, and `theorem4` applied to it |
| `Slice.lean` | 514 | slice function; `Hyp` and `DiffHyp` on the slice |
| `Tube.lean` | 330 | orbit modulo symmetry; Theorem A modulo symmetry |
| `SliceLevel.lean` | 64 | the linear two-level estimate passes to the slice |
| `TubeExample.lean` | 249 | example for `tube_theorem` |
| `Audit.lean` | 43 | axiom check; compact operators satisfy `QCAt` for every ρ > 0 |

One entry `Spectral` was added to `lakefile.toml`. No file in `lean/Interior/` was changed. `Projection`, `Radii`, `Slice`, `Tube`, and the examples import `Interior` files. `Gauge`, `Discrete`, and `Energy` use only Mathlib.

## 3. Spectral part

### 3.1 Theorems
Let T be a bounded operator on a **complex Banach space** with `QCAt T ρ`.
- 3.1.1 `exists_eigenvector`: each z in the spectrum with |z| ≥ ρ is an eigenvalue.
- 3.1.2 `finite_genSpace`: the sum of all generalized eigenspaces with |z| ≥ ρ is finite-dimensional.
- 3.1.3 `finite_spectrum`, `isolated`: finitely many such z, each isolated in the spectrum.
- 3.1.4 `exists_spectral_projection`: a bounded projection P with PT = TP, range equal to the space in 3.1.2, ‖Tⁿ(1−P)‖ ≤ Cqⁿ with q < ρ, and PZ ⊂ Z for each closed invariant subspace Z. No condition on eigenvalues of modulus ρ is needed.
- 3.1.5 `genSpace_levels`: if J: X^k → X^{k−1} has dense range and JT = T′J, the generalized eigenvectors on X^{k−1} are exactly the images of those on X^k.
- 3.1.6 `QCAt.of_rate`: ‖Tⁿu‖ ≤ a_n‖u‖+C_n‖ιu‖, a_n ≤ C₀qⁿ, q < ρ, ι compact implies `QCAt T ρ`. This is the form in 3.6.

For real Hilbert spaces: `finite_bad_radii`, `LevelEst.finite_bad`, `Reduced₀.finite_bad`.
- 3.1.7 `Reduced₀` is `Interior.Reduced` without `noMult`. `Reduced₀.existence` and `Reduced₀.main`: in each interval (ρ₀,ρ₁), ρ₁ ≤ 1, there is a rate ρ for which Theorem 3 holds.

### 3.2 What Mathlib had and lacked
- Had: compact operators, the Fredholm alternative, finite-dimensional generalized eigenspaces, circle integrals, Riesz's lemma, Fredholm operators (not needed).
- Lacked: essential spectrum, Riesz projection, isolation and finite multiplicity (also for compact operators), quasi-compact operators.
- The circle integral comes from `Interior/Riesz.lean`. It was not repeated.

### 3.3 Proof idea
Riesz's lemma gives unit vectors f_n such that ‖Tʲf_n−Tʲf_m‖ ≥ ρʲ/2. The estimate allows at most 2a in the limit. A higher power gives 4a < ρʲ, a contradiction. One argument gives 3.1.1 and one gives 3.1.2. "Compact plus small" is not needed, and no inner product is needed.

### 3.4 Findings on the text
- 3.4.1 *(D), proof.* The basis argument is correct. It needs that X^k is separable, and the step from weak to norm convergence uses compactness of the embedding. It is not needed: the two-norm estimate is sufficient, also in Banach spaces.
- 3.4.2 *(D), real spaces.* X^k is real, and Nussbaum's theorem is for complex spaces. The text should say "complexify". P is then real, because it commutes with conjugation (`Interior/Hilbert.lean`).
- 3.4.3 ***Theorem 2, last statement, is not covered for k = 1.*** It uses (3.6) on X^{k−1}, and (3.6) is proved for k ≥ 1 only. So this statement needs k ≥ 2. Theorem 3 uses k ≥ 5, so it is not affected.
- 3.4.4 *"The connected set of common regular points" (3.6).* The whole common resolvent set need not be connected. The set with |z| > ρ₋ is connected, by discreteness, and this is sufficient. The Lean proof uses growth rates and needs no continuation.
- 3.4.5 *"X^k is dense" (3.6).* It is needed for equality of the ranges, not for agreement of the projections on X^k. Lean confirms both.
- 3.4.6 *Condition on ρ in 5.1.* For existence, "no multiplier of modulus ρ" can be dropped if E is defined with |z| ≥ ρ in place of |z| > ρ: use a slightly smaller ρ′ with the same E. The decay is then faster than required. I did not write this version of the statement in Lean; 3.1.7 is the version with a free choice of ρ.

## 4. (5.4), (5.5), (5.8) from energy estimates

### 4.1 Hypotheses (`EnergyHyp`, `FlowHyp`)
The nonlinear system is LU = B(U)U with L the linearized system and B(v)w = −(G(v)−G₁)∂²w+b(v)∂w+…, linear in w.

| hypothesis | content |
|---|---|
| `energy₁` | energy inequality at level k−1 for L−B(V), uniform for **solutions** V with ‖V‖_k ≤ ε |
| `energy₂` | energy inequality at level k−2 for L only |
| `prod₁` | ‖(B(v)−B(v′))w‖_{H^{k−2}} ≤ C‖v−v′‖_{k−1}‖w‖_k |
| `prod₂` | ‖B(v)w‖_{H^{k−3}} ≤ C‖v‖_k‖w‖_{k−1} |
| `nl_bound` | (2.5) **at level k only** |
| `nl_sol`, `li_sol` | solutions exist on the fixed time interval |

### 4.2 Conclusions
- 4.2.1 `lipschitz₁`: ‖U(t)−U′(t)‖_{k−1} ≤ 2C‖u−u′‖_{k−1} for all t. This is (5.5) in a stronger form.
- 4.2.2 `quadratic` = (5.4). `difference` = (5.8).
- 4.2.3 `fields_of_energy`: these are the fields `quad`, `cont` of `Reduced` and `diff2` of `Reduced₂` for one n. Use the time interval [0,2πn]. Then no composition of n steps is needed (item 14.2 of LEAN_INTERIOR.md).

### 4.3 Findings
- 4.3.1 **No step of these proofs fails.** Two product estimates are sufficient for all three.
- 4.3.2 *(5.5) cannot be proved as a perturbation of the linearized system.* The term (G(U)−G₁)∂²d loses one derivative. The energy inequality must be the one with coefficients G(U). The text says this in half a sentence ("linear system with coefficients bounded at level k"). It is the essential point.
- 4.3.3 *(5.8) uses (5.5).* The energy inequality gives sup_t‖d(t)‖_{k−1} on the right. The text writes ‖u−u′‖_{k−1}, which needs the Lipschitz bound for all times. The text omits this step.
- 4.3.4 *(2.5) at level k−1 follows* from level k and `energy₁`. It is not a separate input.
- 4.3.5 *The source contains ∂_τ²U*, which is not part of the state (U,∂_τU). One must first divide by the coefficient of ∂_τ². This is possible, because the slices are space-like. The text does not say it.
- 4.3.6 *Correction of my own first version.* `energy₁` for arbitrary functions V(t) is false for wave equations, because the coefficients need a time derivative. It is now stated for solutions V only.
- 4.3.7 *Difference to the text.* In place of Gronwall's lemma, Lean absorbs the error for small data. The radius then depends on T, as in the text. The source is bounded by its supremum in time.
- 4.3.8 One norm is used at the start and at the end. If the solution is extended from B to ℝ³ (2.3), the constant of the extension operator must be included.

## 5. Symmetry (finding 11.4 of LEAN_INTERIOR.md)

### 5.1 Setting
Scaling and shift act by A(g), g ∈ Γ = ℝ², with F∘A(g) = A(αg)∘F. π: Y → Γ measures the symmetry component. The slice is {π = 0}. For small v there is one small γ(v) with A(γ(v))v in the slice (`exists_slice`, contraction principle). The map on the slice is F′(u) = A(γ(F(u)))F(u). Its linear part is QS, Q = 1−σπ, where σ is the derivative of A(g)0.
- 5.1.1 `slice_hyp`: `Hyp` and `DiffHyp` hold for F′ at radius r. Inputs: `Hyp`, `DiffHyp` for F at some r₀ ≤ r/2, the action (`SymHyp`), and a splitting of QS on the slice (`SliceSplit`).
- 5.1.2 `LevelEst.slice`: the two-level estimate passes from S to QS with the same constant a. So by 3.1.7 a splitting radius for QS can be chosen freely outside a finite set.
- 5.1.3 `track`: the orbit on the slice is the projection of the original orbit.

### 5.2 `tube_theorem`
`TubeSet` is the set of small z such that, for some small θ and **for each n some g_n**, ‖A(g_n)Fⁿ(U(θ,z))‖ ≤ b_n ≤ ν. It meets each line in the direction y at most once, is nowhere dense, and is shy. For r ≥ 1 take b_n = ν. Transversality is needed only modulo the symmetry modes. `param_subset_tube`: the set in the text, with σ and c_φ as parameters, is contained in `TubeSet`.

### 5.3 Findings
- 5.3.1 *No derivative is lost.* Scaling and shift act on the fields and not on the coordinates. So the action is bounded on each level. The coordinate changes v do lose a derivative, and this method does not remove them.
- 5.3.2 *For ρ > 1 and a bounded drift, the slice is not necessary.* The modes 𝖲 and 𝖢 are then in the stable part. If A(αⁿg)Fⁿ(u) is small and g is small, then Fⁿ(u) is small. So `theoremA_bounded` applies directly, with a larger ν. The slice is needed for an unbounded drift and for ρ ≤ 1. (The direct argument is on paper only.)
- 5.3.3 *Hypotheses to check on paper.* (a) F commutes with A(g) also for large g, so F must be the true solution map on the tube. This follows from the covariance of (2.1), (2.2) under constant scaling and shift. (b) π∘Π = π and π is bounded on X^{k−2}. (c) A(g) preserves {𝒞 = 0}. (d) If u and A(g)u are small, then g is small.
- 5.3.4 Only "nowhere dense" is proved, not that `TubeSet` is closed. It lies in a closed set with the same properties.

## 6. Theorem 4 example
F(p,q) = (2p+q²,q/8), r = 1/2, u₀(θ;f) = (θ+θf+f/2, f), 𝖫 = 1. `ParamHyp` holds and `theorem4` applies. It is a consistency test only.

## 7. What remains

| item | size (lines, my judgment) |
|---|---|
| 7.1 `SliceSplit` as a consequence of the reduced list for QS. All parts exist (`LevelHyp.split`, `lower_52`, `LevelEst.slice`); they must be assembled as in `Levels.lean` | 150–300 |
| 7.2 an instance of `SymHyp` for affine actions A(g)v = L_gv+s_g, from smoothness in g | 50–100 |
| 7.3 `prod₁`, `prod₂` for Sobolev spaces in dimension 3 | several thousand; Sobolev multiplication on a domain must be built or imported |
| 7.4 `energy₁`, `energy₂` for quasilinear wave systems, and local existence | block (c) of LEAN_INTERIOR.md 6.2 |
| 7.5 (3.6), (5.3), (5.9) | block (e) there; unchanged, and the main risk |

I give no time for 7.3–7.5, because I have no measured rate for them.

## 8. Cost
- 8.2 Clock time: about 25 minutes, including builds.
- 8.3 Build rounds (`lake build Spectral`): 12. Builds with errors: 8.

| part | builds with errors | cause |
|---|---|---|
| Discrete | 3 | one coercion error that Lean reported as a universe error; names |
| Projection | 1 | 2 small errors |
| Energy | 3 | missing type annotations; syntax in the example |
| Slice | 1 (the third of the Energy builds) | 2 small errors |
| SliceLevel | 1 | one rewrite |
| Radii, Tube, ParamExample, TubeExample | 0 | – |

- 8.4 *Hard points.* None in the tactic proofs. The work was in the statements: a compactness hypothesis without a second space (`CompactGauge`); the estimate for A(g) that serves three norms at once (`ActEst`); the radius r₀ ≤ r/2, because the projection to the slice increases the constant r₀/4 in the top estimate; the energy inequality with solutions as coefficients.

## 9. How to check
1. Read `QCAt` and `CompactGauge` in `Gauge.lean`, then the statements in 3.1.
2. Read `EnergyHyp` and `FlowHyp` in `Energy.lean`. **Ask a specialist whether `energy₁` is true as stated.** It carries 4.2.
3. Read `SymHyp`, `SliceSplit`, `FamilyMod`, `TubeSet`.
4. Run `LEAN_NUM_THREADS=2 lake build Spectral`.

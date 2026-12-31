# Lean: continuous Lorentzian extensions as manifolds (2026-12-31)

One author (AI). No second reader.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic data cannot be extended in a weak class. The strongest usual form uses extensions with continuous metric. The Lean theorems of `lean/Flrw` were stated for one chart of such an extension. They are now stated for the extension as a manifold. For the exact models on (0,∞) × ℝⁿ (FLRW with a = t^p, vacuum Kasner) no step remains on paper. These are single solutions, not generic data. For Gowdy and polarized U(1) metrics on T³ the direction t → 0 is covered, with the published expansions as hypotheses. The direction t → ∞ is not in Lean. There is no statement on weak censorship.

## 1. Definitions (`lean/Flrw/Manifold.lean`)

X is a type with `[TopologicalSpace X] [T2Space X] [ConnectedSpace X] [ChartedSpace (V n) X] [IsManifold 𝓘(ℝ, V n) 1 X]`: a connected Hausdorff C¹ manifold, without boundary, modelled on ℝ^(1+n).

- `LorentzMetric n X`: a bilinear form G on each Mathlib tangent space; G is a continuous section of the bundle of bilinear forms; at each point there is a basis in which G is the Minkowski form.
- `ManifoldExtension M 𝔥 X`: a `LorentzMetric` on X and a map ι that is C¹ on M, injective on M, an immersion, and isometric (G(dι u, dι v) = 𝔥(u,v)), with ι(M) ≠ X.

**Regularity.** The transition maps must be C¹. For C⁰ manifolds there is no tangent bundle and no transformation law of the metric. C¹ is thus the minimum. The theorems apply to all C^k, k ≥ 1, and C^∞ manifolds.

**Compatibility under changes of charts.** It is not a field. The continuity is stated in the tangent bundle of Mathlib, whose topology is given by the derivatives of the transition maps.

**What is not assumed.** That ι(M) is open, and that ι⁻¹ is C¹: both follow from the inverse function theorem. Second countability, a time orientation, symmetry, and field equations are not assumed. The field `immersion` is part of the word "embedding"; it follows from the isometry if 𝔥 is not degenerate (`injective_of_isometry`).

## 2. The step (`ManifoldExtension.exists_local`)

```lean
theorem ManifoldExtension.exists_local (E : ManifoldExtension M 𝔥 X) (hM : IsOpen M) (hne : M.Nonempty) :
    Nonempty (LocalExtension M 𝔥)
```
1. ι(M) is open, not empty, and not X. X is connected, so there is a point q in the closure of ι(M) and not in ι(M).
2. U is the image of the chart at q, and W the image of ι(M) in this chart. ψ = ι⁻¹ in the chart.
3. `cont`: the components are values of G on continuous local sections of the tangent bundle. `lorentz`: the derivative of the chart is invertible.
4. `smooth`, `isometry`: inverse function theorem and chain rule.
5. `closed`: if x_k → z and ψ(x_k) → P ∈ M, then the points of X converge to z and to ι(P). X is Hausdorff, so z = ι(P).

## 3. Theorems on the exact models (`lean/Flrw/ManifoldModel.lean`)

```lean
theorem no_manifoldExtension_flrw {p : ℝ} (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) :
    IsEmpty (ManifoldExtension (pos n) (flrw p) X)
theorem no_manifoldExtension_kas {p : Fin n → ℝ} (hn : 2 ≤ n) (h0 : ∀ i, 0 < p i) (h1 : ∀ i, p i < 1) :
    IsEmpty (ManifoldExtension (pos n) (kas p) X)
theorem no_manifoldExtension_kasner_vacuum {p : Fin n → ℝ} (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1)
    (hflat : ∀ i, p ≠ Pi.single i 1) : IsEmpty (ManifoldExtension (pos n) (kas p) X)
theorem kasner_manifoldExtension_iff {p : Fin n → ℝ} (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) :
    (∃ (X : Type) (_ : TopologicalSpace X) (_ : T2Space X) (_ : ConnectedSpace X) (_ : ChartedSpace (V n) X)
      (_ : IsManifold 𝓘(ℝ, V n) 1 X), Nonempty (ManifoldExtension (pos n) (kas p) X)) ↔ ∃ i, p = Pi.single i 1
```
`no_manifoldExtension_cmul` is the form for b² · FLRW. In the flat case the extension is constructed: X = ℝ^(1+n) with the Minkowski metric (`Milne.manifoldExt`). So `ManifoldExtension` is not an empty definition.

## 4. Quotients (`lean/Flrw/ManifoldTorus.lean`, `lean/Flrw/ManifoldGowdy.lean`)

`TorusExtension P I 𝔥 X` is the same definition for I × Tⁿ. The map ι is defined on ℝ × Tⁿ. C¹, immersion, and isometry are stated for ι ∘ `cov P`, where `cov P` is the covering map. `toTorusChart` gives all fields of `TorusChart` at each point q of X, for I open.

- `away_from_zero`: each point of X outside I × Tⁿ has a neighborhood in which t ≥ ε > 0 on I × Tⁿ.
- `time_large` (I = (0,∞)): t → ∞ at each boundary point. Times in [ε,R] are excluded, because [ε,R] × Tⁿ is compact and X is Hausdorff.
- Instances: `kas_torus_time_large` (exponents < 1, one negative), `polarized_gowdy_time_large`, `gowdy_time_large`, and `U1_away_from_zero` on (0,1) × T³. The hypotheses on the metrics are unchanged.
- `isEmpty_of_noPointAtInfinity`, `gowdy_inextendible_of`: no extension at all, if no extension has a boundary point with t → ∞. This is the named hypothesis `NoPointAtInfinity`.

## 5. Check

- `lake build Flrw Censorship.Flrw`: success, 18664 jobs, peak resident memory 3.66 GB.
- `lake build Censorship.Index`: success, 18983 jobs, peak resident memory 3.74 GB. The audit follows 8464 project declarations (`Flrw`: 2390) down to `[propext, Classical.choice, Quot.sound]`.
- `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of: `ManifoldExtension.exists_local`, `no_manifoldExtension_flrw`, `no_manifoldExtension_cmul`, `no_manifoldExtension_kas`, `no_manifoldExtension_kasner_vacuum`, `kasner_manifoldExtension_iff`, `TorusExtension.away_from_zero`, `TorusExtension.time_large`, `TorusExtension.isEmpty_of_noPointAtInfinity`, `kas_torus_time_large`, `polarized_gowdy_time_large`, `gowdy_time_large`, `gowdy_inextendible_of`, `U1_away_from_zero`.
- No `sorry`, no new axiom, no `native_decide`. No existing theorem was changed. One comment in `lean/Flrw/Extension.lean` now names the file with the proof.

## 6. What remains on paper

| item | status |
|---|---|
| FLRW 0 < p < 1, n ≥ 2, and Kasner on (0,∞) × ℝⁿ: inextendibility | nothing |
| that `kas p` solves the vacuum equations | in Lean only for n = 3 (`Rigidity.kasner_ricci`); the two definitions of the metric are not linked in Lean |
| Gowdy and Kasner on (0,∞) × Tⁿ: t → ∞ | `NoPointAtInfinity`; on paper from future completeness and Galloway–Ling–Sbierski (REVIEW_LEAN_GOWDY.md, Section 5) |
| Gowdy and U(1): the expansions and bounds | published theorems, hypotheses in Lean |
| lattices that are not rectangular | not covered |
| an instance of `TorusExtension` | not constructed |

The steps 1 and 2 of REVIEW_LEAN_GOWDY.md, Section 5 (time orientation, a timelike curve to a boundary point) are not needed for the statements at t → 0. Step 4 is now in Lean. The compactness argument of step 3 is in `time_large`, for all boundary points.

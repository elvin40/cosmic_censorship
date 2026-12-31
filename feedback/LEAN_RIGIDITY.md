# Lean: the geometric core of the two continuous-inextendibility theorems (2026-12-31)

Sources: `astra/ROUND4_RIGIDITY.md` (48), `astra/ROUND4_TIDAL.md` (49), `astra/ROUND4_DIAMOND.md` (46). Reviews: `REVIEW_ASTRA_GOWDY.md`, `REVIEW_ASTRA_S3.md`. Code: `lean/Rigidity/`, root `lean/Rigidity.lean`, one new `[[lean_lib]]` entry in `lean/lakefile.toml`. No other library file was changed.

## 1. Result

1.1 `lake build Rigidity` succeeds. `Rigidity/Index.lean` prints the axioms of 41 theorems. Each uses only `propext`, `Classical.choice`, `Quot.sound`. No `sorry`, no `native_decide`, no new axiom.

1.2 **Section 48.4 is formalized from equation (48.3) to flatness.** The input is a list of facts on the limiting metric (Section 3). The conclusion: one linear Lorentz map, a flat limiting metric on the image of the diamond, and zero first and second derivatives at the center.

1.3 **The Kasner step of Section 49 is formalized completely.** Lean computes the curvature from the metric. No curvature formula is assumed.

1.4 **The boost estimate of 46.2 is formalized**, for general bivectors and a general direction. The volume argument is formalized only in part: its constants, one identity, and the final contradiction.

1.5 Implication: the new algebraic parts of the two theorems now rest on Lean. The two theorems themselves are **not** proved in Lean. Section 4 lists the steps that remain on paper. Verdict: good.

## 2. Theorems

All names are in the namespace `Rigidity`. `V n` is ℝ^(1+n) with form η of signature (−,+,…,+), and `len v` = √(−η(v,v)). "None" means no hypothesis beyond the statement.

### 2.1 Rigidity (Section 48)

| Lean name | file | statement in words | step | assumed |
|---|---|---|---|---|
| `lorentz_of_linear` | `Minkowski` | A linear map that preserves the Lorentz length on a dense subset of a nonempty open set of timelike vectors preserves η. | polarization, 48.4 | none |
| `lorentz_of_linear_cone` | `Minkowski` | The same for all future timelike vectors. | as above | none |
| `lorentz_of_continuous_additive` | `Minkowski` | The dense-subset form for continuous additive maps. | as above | none |
| `lorentz_of_additive` | `Diamond` | An additive map that preserves the length of every future timelike vector is a linear Lorentz map. Continuity is not assumed. | not in the source | none |
| **`lorentz_of_dense`** | `Diamond` | Let S be dense in the open diamond between 0 and e₀. **Any** map on S that preserves the length of each point and of each future timelike difference is the restriction of one linear Lorentz map. | 48.4, "Polarization … one Lorentz map A works throughout" | none |
| `eq_of_eqOn_dense` | `Diamond` | That Lorentz map is unique. | 48.4 | none |
| `LimitData.F_smul` | `Limit` | F(ta) = tF(a) for rational 0 < t < 1. | 48.4, first paragraph | 3 |
| `LimitData.F_diff` | `Limit` | F preserves the squared length of ordered timelike differences. | 48.4, limit t → 0 | 3 |
| `LimitData.exists_lorentz` | `Limit` | F is a linear Lorentz map A on the rational points, and A e₀ = e₀. | 48.4; first lines of 49.2 | 3 |
| **`LimitData.flat`** | `Limit` | The limiting metric equals η on the open image of the diamond under A. | 48.4, last paragraph | 3 |
| **`LimitData.derivatives_vanish`** | `Limit` | If the limiting metric is C², it equals η, and its first and second derivatives vanish, at the center and at t e₀ for 0 < t < 1. | 48.4, "R(0) = 0 by continuity" | 3 and C² |
| `LimitData.riemann_zero` | `Segment` | The full curvature tensor vanishes at t e₀, 0 < t < 1 (dimension 4). | 49.2, "flat on the open central segment" | 3 |
| `equality_flat` | `Example` | Equality in the reverse triangle inequality of Minkowski space forces a common direction. | flat model of 48.4 | none |
| `flat_limitData` | `Example` | Flat space satisfies every hypothesis of Section 3. So they are consistent. | check | none |

### 2.2 Kasner (Section 49)

Metric −dT² + ΣT^(2pᵢ)dxᵢ², T > 0. `IsKasner p` means Σpᵢ = Σpᵢ² = 1.

| Lean name | file | statement in words | step | assumed |
|---|---|---|---|---|
| `IsKasner.exactly_one_neg` | `KasnerAlgebra` | Pairwise distinct exponents: exactly one is negative. (`IsKasner.ne_zero`: none is zero.) | 49.2 | none |
| `IsKasner.repeated` | `KasnerAlgebra` | If p₀ = p₁, the triple is (2/3, 2/3, −1/3) or (0, 0, 1). `IsKasner.perm` gives the other orders. | 49.2; see 5.1 | none |
| `IsKasner.eig_ne` | `KasnerAlgebra` | Distinct exponents give distinct electric eigenvalues pᵢ(1−pᵢ). | 49.2 | none |
| `christoffel_kasner`, `riemann_kasner` | `KasnerCurvature` | All 64 Christoffel symbols and all 256 curvature components, computed from the definitions, for any real exponents. | 49.2 | none |
| `kasner_ricci` | `KasnerCurvature` | The Ricci tensor is zero under the Kasner relations. | 49.2; check of the definitions | none |
| `curv_kasner` | `KasnerCurvature` | T²R(L,E,L,E) in the orthonormal frame is the explicit form `tidal`. | 49.2 | none |
| `momentum_const` | `KasnerCurvature` | T^(2pᵢ)·dxᵢ/ds is constant along each geodesic. | 49.2 | none |
| `tidalZero_at_most_once` | `KasnerAlgebra` | For fixed momenta, not all zero, R(L,E,L,E) = 0 for all E ⊥ L cannot hold at two different times. | 49.2, algebraic form | none |
| **`kasner_no_tidal_free_null_segment`** | `KasnerCurvature` | Distinct exponents: on no segment of a null geodesic with nonzero tangent L does R(L,E,L,E) = 0 hold for all E ⊥ L. | 49.1, Kasner statement | none |
| `pointwise_fails` | `KasnerAlgebra` | For (−2/7, 3/7, 6/7) and the null direction (√5, 2, 1, 0), the tidal form vanishes for all E ⊥ L at one point. | see 5.2 | none |

### 2.3 Boosts and volume (Section 46)

`IsBoost c s n`: c = cosh χ, s = sinh χ ≥ 0, n a unit vector.

| Lean name | file | statement in words | step | assumed |
|---|---|---|---|---|
| `IsBoost.isLorentz`, `exists_boost` | `Boost` | A boost preserves η. Every future unit timelike U equals Be₀ with cosh χ = U⁰. | 46.2 | none |
| `IsBoost.esq_le` | `Boost` | \|Bx\| ≤ e^χ\|x\|. | 46.2 | none |
| **`IsBoost.bivSq_le`** | `Boost` | \|BFBᵀ\| ≤ e^χ\|F\| for every bivector F. The factor is e^χ, not e^(2χ). | 46.2, ‖∧²B‖ | none |
| `IsBoost.esq_le'`, `IsBoost.wsq_le` | `Boost` | The same bounds with 2U⁰. | 46.2 | none |
| `gauss_projection` | `Boost` | If N is bilinear, annihilates y, and \|N(W,W)\| ≤ K\|W\|², then \|y\|²\|N(W,W)\| ≤ K\|y∧W\|². | last step of (46.2) | none |
| **`boosted_error`** | `Boost` | An error at most C\|y\|\|y∧W\|² becomes at most 8Cδ³\|x\|\|x∧W\|² after y = lBx, lU⁰ = δ, and division by l². The bound does not depend on the boost. | (46.2) ⇒ (46.3) | (46.2) as an argument |
| `boosted_curvature` | `Boost` | A form at most K\|y∧W\|² becomes at most 4Kδ²\|x∧W\|². | 46.2; the factor 4δ² of (48.2) | the bound as an argument |
| `tidal_scaling` | `Boost` | R_G(e₀,E,e₀,E) = δ²R_h(e₀+bn,E,e₀+bn,E), b = tanh χ, E ⊥ n. | end of 48.4 | none |
| `second_chord` | `Volume` | R(W,z,W,z) = r²R(e₀,n,e₀,n) along the second chord. | 46.3 | none |
| `flat_volume`, `mean_t_sq`, `mean_x_sq` | `Volume` | V₀ = π/24, and the means 4/15 and 1/30, as integrals in t. | 46.3 | ball volume and ball mean r²/5 are in the integrand |
| `volume_coefficient` | `Volume` | The coefficients add up to (6P₀₀−S)/180. | 46.3 | none |
| `excess` | `Volume` | The ratio is at least 1 + cδ²/360 when δ ≤ c/(360C). | 46.3 | the expansion as an argument |
| `volume_contradiction` | `Volume` | A fixed excess contradicts the upper bound (1+o(1))V₀d⁴ with (1−o(1))d ≤ L. | 46.4 | the two volume bounds as arguments |

## 3. Hypotheses of `LimitData`

σ(p,q) is the squared length of the direct geodesic from p to q (negative if timelike). G is the limiting metric. Ω is an open set, and K ⊆ Ω is closed. In the source they are the balls of radius 6 and 3. The points are 0, e₀, and the rational points of the open diamond.

| number | field | content | source |
|---|---|---|---|
| 3.1 | `isOpen, isClosed, sub, symm, cont` | domains; G symmetric and continuous | 48.2 |
| 3.2 | `first` | σ(p+ta, p+tb)/t² → G_p(b−a, b−a) as t → 0+ | 48.2, 48.4: geodesic equation and local inverse |
| 3.3 | `radial` | σ(0,x) = η(x,x) | 48.4: the limiting chart is normal at 0 |
| 3.4 | `equality` | equality in the reverse triangle inequality from 0 gives x = s·y, s ≥ 0 | last paragraph of 48.2 |
| 3.5 | `F_zero, F_e0, F_mem` | F fixes 0 and e₀, and maps the points into K | 48.3 |
| 3.6 | **`length`** | equation (48.3) | 48.3 |

Status: paper, one external review. Not proved in Lean for any curved metric.

## 4. What is not formalized

### 4.1 Section 48
- 4.1.1 The exit convention, the choice of p and q on the curve, and arrival at normal time δ.
- 4.1.2 Estimate (48.2): the integral identity from the radial condition, three derivatives, and the compactness argument. Lean has only the factor 4δ².
- 4.1.3 The endpoint map of geodesics, its inverse, and the maximal length of the direct geodesic.
- 4.1.4 d/(sl) → 1, the lift of the diamond, the diagonal subsequence, and (48.3).
- 4.1.5 Items 3.2 to 3.4 for the limiting metric.
- 4.1.6 The step from zero first and second derivatives at the center to R(0) = 0 (standard formula). Lean proves R = 0 on the open segment.
- 4.1.7 Convergence of curvature, and the conclusion (48.1) for the original metrics.

### 4.2 Section 49
- 4.2.1 The case of bounded boosts (b < 1).
- 4.2.2 Convergence of parallel transport for b → 1, and so the derivation of (49.1).
- 4.2.3 Openness of the exclusion around a Kasner limit.

### 4.3 Section 46
- 4.3.1 The Jacobi field expansion (46.2).
- 4.3.2 The expansion of the volume density, the first-order change of the boundary, and the reduction of the 4-dimensional volume to the integrals in t.
- 4.3.3 Timelike character and orientation of the broken paths. Lean has only the identity on the second chord.
- 4.3.4 The radial homotopy, confinement to the chart, and the upper volume bound.
- 4.3.5 Condition (46.1) for the actual solutions (45.8).

### 4.4 The two theorems
- 4.4.1 Gowdy: Ringström's asymptotics and density theorem, the rescaled Kasner limits, and the theorem of Galloway–Ling–Sbierski.
- 4.4.2 S³: the stability theorem of Oude Groeniger–Petersen–Ringström, Cauchy stability, and the uniform charts.
- 4.4.3 The definitions of maximal development and of continuous extension.

## 5. Discrepancies

5.1 **Task text, not source.** The task says that (2/3, 2/3, −1/3) is the only triple with a repeated value. That is false: (0, 0, 1) also satisfies the relations. Section 49.2 names this triple. Lean proves the corrected statement.

5.2 **Task text, not source.** The task asks for a proof that the tidal form along a null direction is not identically zero. At one point that is false (`pointwise_fails`). A segment of a null geodesic is necessary. Section 49 uses a segment, and the review says the same. Lean proves the segment form.

5.3 **I found no error in the steps of 46, 48, and 49 that Lean covers.** Three differences:
- 5.3.1 Lean's Kasner result is stronger: the tidal condition holds at most at one time. The source shows only that it cannot hold on a segment.
- 5.3.2 The source extends A over the diamond by overlapping balls and connectedness. Lean uses a shorter argument: all local maps agree near e₀.
- 5.3.3 The source speaks of a direct geodesic only when it is future timelike. `first` and `equality` have no orientation condition. So they ask slightly more than the text states. In flat space both hold (`flat_limitData`). For a curved limit, someone must check them with this wording.

5.4 The repairs listed in the two reviews (Hausdorff property, time orientation, citations) concern steps that are not formalized here.

## 6. Line counts

| file | lines |
|---|---|
| `Minkowski.lean` | 155 |
| `Diamond.lean` | 247 |
| `Limit.lean` | 304 |
| `Example.lean` | 89 |
| `Segment.lean` | 45 |
| `KasnerAlgebra.lean` | 280 |
| `KasnerCurvature.lean` | 317 |
| `Boost.lean` | 356 |
| `Volume.lean` | 117 |
| `Index.lean` and root | 54 |


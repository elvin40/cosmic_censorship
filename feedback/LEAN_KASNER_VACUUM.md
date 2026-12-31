# Lean: vacuum Kasner solutions have no continuous extension (2026-12-31, fourth run)

One author (AI). No second reader. Earlier runs: LEAN_FLRW.md, LEAN_FLRW_2.md, LEAN_FLRW_3.md.
[SR] = STRONG_REDUCTION, [RS] = REVIEW_STRONG, [K] = KASNER_SCC, [RK] = REVIEW_KASNER_SCC.

**Link to WCC/SCC.** Strong cosmic censorship asserts that maximal developments of generic vacuum data cannot be extended in a weak class. The Kasner solutions are the model singularities of the vacuum results of this project. This run proves in Lean that each nonflat vacuum Kasner solution has no continuous extension (local chart form). **No case with generic data is proved.** The Kasner solutions are a finite-dimensional family.

## 0. Result
For real exponents p₁,…,pₙ let `kas p` = −dt² + Σ t^(2pᵢ)dxᵢ² on t > 0, x ∈ ℝⁿ.
1. **Vacuum:** if Σpᵢ = Σpᵢ² = 1, then a continuous extension exists exactly if p is one of the flat vectors (1,0,…,0), …, (0,…,0,1).
2. **General form:** if all pᵢ ∈ (−1,1) and at least one pᵢ < 0, there is no continuous extension. No relation between the exponents is assumed.
3. No named hypothesis remains.

**Implication:** the vacuum model case, including (−1/3, 2/3, 2/3), is now in the machine-checked family. **Verdict: good for the model case, neutral for the conjecture.**

**Prior work.** [K] 1.2 lists Miethke, arXiv:2408.05257, for "exact Kasner with a negative exponent". So the result on paper is not new. That paper was not opened in this run and no search was made. This report claims only the Lean proof.

## 1. Lean statements
```lean
variable {n : ℕ} {p : Fin n → ℝ}   -- namespace Flrw.Gen

theorem no_local_extension_kasner_vacuum (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1)
    (hflat : ∀ i, p ≠ Pi.single i 1) : ¬ Nonempty (LocalExtension (pos n) (kas p))

theorem local_extension_kasner_flat (i₀ : Fin n) : Nonempty (LocalExtension (pos n) (kas (Pi.single i₀ 1)))

theorem kasner_extension_iff (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) :
    Nonempty (LocalExtension (pos n) (kas p)) ↔ ∃ i, p = Pi.single i 1

theorem no_local_extension_kas_neg (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1) (hneg : ∃ i, p i < 0) :
    ¬ Nonempty (LocalExtension (pos n) (kas p))

theorem kasner_exponents (h1 : ∑ i, p i = 1) (h2 : ∑ i, p i ^ 2 = 1) (hflat : ∀ i, p ≠ Pi.single i 1) :
    (∀ i, -1 < p i) ∧ (∀ i, p i < 1) ∧ ∃ i, p i < 0

theorem causal_kas_gen (h0 : ∀ i, -1 < p i) (h1 : ∀ i, p i < 1) : Causal (pos n) (kas p)

theorem no_local_extension_kasner_schwarzschild :
    ¬ Nonempty (LocalExtension (pos 3) (kas ![-1 / 3, 2 / 3, 2 / 3]))
```
`Pi.single i 1` is the vector with 1 at place i and 0 elsewhere. The hypothesis n ≥ 2 is not needed: for n ≤ 2 the vacuum relations have only flat solutions, so the theorem is empty there. `LocalExtension` is the unchanged structure of LEAN_FLRW_3.md 1.1.

`#print axioms`, for each of these theorems: `[propext, Classical.choice, Quot.sound]`. There is no `sorry`, no new axiom, and no `native_decide`.

## 2. Diagnosis: where 0 < pᵢ was used

| place | use of 0 < pᵢ | for pᵢ ≤ 0 |
|---|---|---|
| `causal_kas`, fields `spacelike`, `homotopy` | none | the same proof |
| `causal_kas`, field `complete` (`shifted_length`) | a curve moved to earlier times stays timelike only if all scale factors increase | **new proof**, valid for pᵢ > −1 (3.1) |
| `kas_limit`, `kas_limit_past`, `kas_dx_le` | none; only pᵢ < 1 | unchanged. Light travels a finite distance in x from t = 0 also for pᵢ < 0 |
| `exists_momentum` | coercivity: s^(−2pᵢ) ≥ 1 for s ≤ 1 | not needed now |
| `obstructed_kas` | bounds of velocities and of 1/E | not needed now |
| `plane_wave_not_flat` | growth of the affine length as t → ∞ | **the conclusion is false** in the axis case |

**The diamond method fails for (−1/3, 2/3, 2/3).** Take the null direction along the first axis and y orthogonal to it. Put a = t₀^(2/3). Then the affine length is A = (3/2)(t^(2/3) − a), and the transverse integral is M = ∫ s^(−5/3)ds = A/(a·t^(2/3)). So A·q = |y|²A/M = |y|²(a² + 2aA/3) is affine in A. This is exactly the identity of flat space (`flat_identity`). In general the null limit along axis i is flat in direction j exactly if pⱼ ∈ {0, 1+pᵢ}. This paragraph is a calculation on paper, with a numerical check of the formula for A/M at three times. It is not in Lean. It agrees with [RK] 3.3: "for L along the axis R(L,E,L,E) = 0". `Obstructed` is only a sufficient condition, so this does not decide whether it holds in another configuration.

**Why the flat vector is different.** For pᵢ = 1 the integral ∫₀ ds/s diverges. There is no particle horizon in direction i, and a past end does not converge to a point (0,x₀). Also no exponent is negative. So both parts of the new proof fail, as they must.

**Exponents in (−1,1), complete list**

| exponents | result |
|---|---|
| at least one negative | no extension (`no_local_extension_kas_neg`), Lean |
| all positive, n ≥ 2 | no extension (`no_local_extension_kas`), Lean, third run |
| all zero | Minkowski half space, extendible (elementary, not in Lean) |
| one positive, the others zero | extendible: the extension for n = 1 (`Flrw.DimOne.ext`) times flat space. Paper argument, not in Lean |
| at least two positive, some zero, none negative | **not decided here** |

Nonflat vacuum is always in the first line: Σpᵢ(1−pᵢ) = 0 has no solution with all pᵢ ∈ [0,1) and Σpᵢ = 1. For pᵢ < −1 some geodesics reach t = ∞ in finite proper time, so `Causal` fails.

## 3. The proof
Let 0 be a boundary point in an oriented chart, W the part of the chart in the Kasner region, ψ the isometry, σ(s) = ψ(s e₀).

1. **Completeness** (`contracted`, `causal_kas_gen`). Contract a curve in space by the factor 1−ε. Its length becomes at least √ε·Δt. A small change at the start corrects the end point. One can take ε ~ T^(−(1−p_min)), so the length grows like T^((1+p_min)/2). This is unbounded for p_min > −1.
2. **Vertical lines** (`vert_lim`). On the vertical line above each boundary point, t → 0 and x converges to a finite x₀.
3. **Uniqueness** (`chr_of_same_end`, `end_unique`). If two boundary points have the same limit (0,x₀), then the early points of one vertical line are in all small diamonds of the other. By `endDia_sub` these diamonds are small in the chart. So the two points are equal.
4. **Neighborhood** (`edge`, `capture_shift`). For small w ∈ ℝⁿ the curve σ(s)+(0,w) stays in the chart near 0. If not, there are exit points on the edge of a fixed box for w → 0. Their limit is a boundary point with end (0,x₀), different from 0, against step 3; or it is on the axis, which is not on the edge.
5. **Slices** (`achronal`, `slice_point`, `slice`). Two chart points with the same time t are joined in {time = t} by a Lipschitz graph over a horizontal segment. Its g-length is at most C. In the Kasner metric the length is at least t^(pᵢ)|Δxᵢ|. So |Δxᵢ| ≤ C·t^(−pᵢ).
6. **Conclusion.** By step 4 there are points with Δxᵢ = η > 0 fixed and the same t, for all small t. If pᵢ < 0, step 5 gives η ≤ C·t^|pᵢ| → 0. Contradiction.

Rescaled limits, curvature, and Lorentz rigidity are not used.

## 4. Which boundary points are covered
**All points q in the closure of W and not in W, without restriction.** The theorem says that no such q exists. The cases:
- **t → 0:** steps 2 to 6.
- **t → ∞:** excluded by `Causal.complete` with `OChart.no_future_exit`. A timelike curve with t → ∞ has unbounded separations, and the separations in a bounded part of the chart are bounded. By `Corner.vert_mem` each boundary point is then a past boundary point after a choice of the time orientation of the chart.
- **t bounded away from 0, including spatial infinity:** excluded by `vert_lim`. The vertical timelike line above q has a limit L with finite x, because |Δxᵢ| ≤ ∫ s^(−pᵢ)ds. If t(L) > 0, L is a point of the Kasner region, and the field `closed` gives q ∈ W.

## 5. Changes against the written reports
1. **[SR] Proposition 2 is not needed for the exact solution (−1/3, 2/3, 2/3).** [K] Theorem 2(b) uses it, because Proposition A does not exclude the axis direction. Here the slice argument replaces it. For perturbed metrics nothing changes: Proposition 2 is not formalized and stays an input there.
2. **[K] Proposition A is not used.** Its conclusion is too weak in the axis case. Its geometric steps (boosted charts, limit of the maps F_j) are not formalized.
3. **The chart does not contain the whole past of a point.** My first plan used that. It fails if the boundary is null in some direction. Steps 3 and 4 use only a neighborhood of one end. A reader who uses a diameter argument for other metrics must prove this step.
4. **The slice volume criterion** (SCC_CASES Theorem 4) is not used.
5. **`causal_kas`** proves `complete` with 0 < pᵢ (third run). The new proof covers −1 < pᵢ < 1. `causal_kas` is unchanged.

## 6. Not verified
- The step from a manifold M̃ to the chart (INDEX 5.7.3). Three elementary points; a human must check them.
- Quotients of ℝⁿ, for example slices T³. The theorem concerns slices ℝⁿ.
- Any metric that is not exactly `kas p`. Step 4 uses translations, step 5 the lower bound g_ii ≥ c·t^(2pᵢ) with pᵢ < 0. A version for metrics with convergent coordinate coefficients seems possible. **This is not proved.**
- `kas p` is a vacuum solution for Σpᵢ = Σpᵢ² = 1. Lean has this for n = 3 with a separate definition of the metric (`Rigidity.kasner_ricci`). The two definitions are not linked in Lean, and n > 3 is the standard fact.

## 7. Build and memory
Measured with `/usr/bin/time -l`, `LEAN_NUM_THREADS=2`.

| file | content | lines | largest resident size |
|---|---|---|---|
| `Flrw/VacuumCausal.lean` | step 1 | 271 | 3.31 GB |
| `Flrw/VacuumBoundary.lean` | steps 2 to 4 | 383 | 3.32 GB |
| `Flrw/VacuumSlice.lean` | steps 5, 6, vacuum theorem | 286 | 3.33 GB |
| `Flrw/VacuumFlat.lean` | flat case, equivalence | 191 | 3.28 GB |
| `Censorship.Flrw` with axiom lines | | | 3.54 GB |
| `lake build Censorship` | "7313 project declarations; axioms used: [propext, Classical.choice, Quot.sound]", "Build completed successfully (18890 jobs)." | | 3.74 GB |

**The 4 GB limit was exceeded during development.** The first complete version of `VacuumCausal.lean` used 6.07 GB. Several short runs to find the cause also used about 6.0 GB. The cause was one line: a sum of two functions, `(fun i => v i.succ) + w`, inside a type ascription. After its removal every run was at most 3.74 GB.

Commands: `cd lean && LEAN_NUM_THREADS=2 lake build Flrw`, then `LEAN_NUM_THREADS=2 lake build Censorship`.

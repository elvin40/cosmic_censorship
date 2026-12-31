# Lean: flat FLRW, second run: from a continuous extension to the contradiction (2026-12-31)

One author (AI). [VB] = VOLUME_BLIND, [RV] = REVIEW_VOLUME_BLIND. First run: LEAN_FLRW.md.

**Link to WCC/SCC.** Strong cosmic censorship asserts inextendibility of maximal developments in a weak class; the weakest class in common use is that of continuous metrics. Flat FLRW with a = t^p, 0 < p < 1, is the isotropic model of a big bang with particle horizons. It is one exact metric, not a generic datum. This run verifies one inextendibility statement for continuous metrics. It proves no case of the conjecture for generic data.

## 0. Result
Lean proves, with no geometric hypothesis:
```lean
theorem Flrw.no_local_extension {n : ℕ} {p : ℝ} (hn : 2 ≤ n) (h0 : 0 < p) (h1 : p < 1) :
    ¬ Nonempty (LocalExtension n p)
theorem Flrw.LocalExtension.boundaryChart {n : ℕ} {p : ℝ} (E : LocalExtension n p) (h0 : 0 < p)
    (h1 : p < 1) : Nonempty (BoundaryChart n p)
theorem Flrw.local_extension_dim_one {p : ℝ} (h0 : 0 < p) (h1 : p < 1) : Nonempty (LocalExtension 1 p)
theorem Flrw.boundary_chart_dim_one {p : ℝ} (h0 : 0 < p) (h1 : p < 1) : Nonempty (BoundaryChart 1 p)
```
All of F1, F2, F3 and all fields of `BoundaryChart` are now proved from the definition of `LocalExtension`. **There are no remaining named hypotheses.**

**What remains on paper:** one step, from an extension as a manifold to `LocalExtension` (Section 3).

**Implication:** a human no longer has to read Lemmas 1 to 4, R1, or the definition of `BoundaryChart`. He must read the definition of `LocalExtension` with the definitions that it uses (Section 2) and the three lines of Section 3. **Verdict: good for the FLRW statement, neutral for strong cosmic censorship.** The run did not search the literature again, so it adds nothing on novelty.

## 1. Files (new, in `lean/Flrw/`)
| file | content | report section |
|---|---|---|
| `Paths.lean` | restriction and concatenation of timelike curves | tool |
| `Extension.lean` | `LorentzAt`, `ExtChart`, `LocalExtension`; inverse function theorem for ψ; oriented charts `OChart` | [VB] 2.0 |
| `Homotopy.lean` | `OChart.homotopy` | [VB] Lemma 2 |
| `Future.lean` | `OChart.no_future_exit`, `OChart.stay` | [VB] Lemma 3, Lemma 4(a) |
| `Boundary.lean` | `ExtChart.exists_ochart`, `LocalExtension.exists_ochart` | [VB] Lemma 1 |
| `NoExtension.lean` | `Corner.vert_mem` (F1), `Corner.enter` (4(a)), `Corner.exists_apex` (4(c)), `Corner.capture` (R1), `LocalExtension.boundaryChart` (4(d), F3), `no_local_extension` | [VB] 2.0 to 2.4, [RV] R1 |
| `DimOne.lean` | the extension for n = 1 | [RV] 1.3 |

Changed: `Flrw.lean` (imports, axiom checks), `Censorship/Index.lean` (appended), `INDEX.md` (5.7.3). `Assembly.lean` was not changed.

## 2. The definition
`V n` = ℝ^(1+n) = `Fin (n+1) → ℝ`. `η` is −x⁰y⁰ + Σ xⁱyⁱ. `pos n` = {z | 0 < z 0}. `Met n` = fields of continuous bilinear forms. `flrw p` = −dt² + t^(2p)|dx|² (`flrw_apply` states the formula).
```lean
/-- `g` is Lorentzian at `z`: in a suitable basis it is the Minkowski form. -/
def LorentzAt (g : Met n) (z : V n) : Prop :=
  ∃ A : V n ≃L[ℝ] V n, ∀ u v, g z (A u) (A v) = η u v

/-- A chart domain `U` with a continuous Lorentzian metric `g`, and the part `W` of `U` that belongs
to FLRW, with FLRW coordinates `ψ = (t,x)` on `W`. No condition on time orientation is made. -/
structure ExtChart (n : ℕ) (p : ℝ) where
  /-- Domain of the chart. -/
  U : Set (V n)
  isOpen_U : IsOpen U
  /-- The metric of the extension in the chart. -/
  g : Met n
  cont : ContinuousOn g U
  lorentz : ∀ z ∈ U, LorentzAt g z
  /-- The part of the chart that belongs to FLRW. -/
  W : Set (V n)
  isOpen_W : IsOpen W
  W_sub : W ⊆ U
  /-- The FLRW coordinates on `W`. -/
  ψ : V n → V n
  smooth : ∀ z ∈ W, ContDiffAt ℝ 1 ψ z
  maps : ∀ z ∈ W, ψ z ∈ pos n
  inj : InjOn ψ W
  /-- `ψ` is an isometry: `g = ψ^* (flrw p)` on `W`. -/
  isometry : ∀ z ∈ W, ∀ u v, flrw p (ψ z) (fderiv ℝ ψ z u) (fderiv ℝ ψ z v) = g z u v
  /-- `W` is all of `M ∩ U`: if points of `W` converge to a point `z` of the chart, and their FLRW
  coordinates converge to a point `P` of `M`, then `z` is in `W`. So a point of `U \ W` is not a
  point of `M`. -/
  closed : ∀ (x : ℕ → V n) (z P : V n), (∀ k, x k ∈ W) → Tendsto x atTop (𝓝 z) → z ∈ U →
    P ∈ pos n → Tendsto (fun k => ψ (x k)) atTop (𝓝 P) → z ∈ W

/-- **A continuous extension of flat FLRW `a(t) = t^p`, local form**: an `ExtChart` with a boundary
point `q` of `M` in the chart. -/
structure LocalExtension (n : ℕ) (p : ℝ) extends ExtChart n p where
  /-- The boundary point. -/
  q : V n
  q_mem : q ∈ U
  q_closure : q ∈ closure W
  q_not_mem : q ∉ W
```
- No time orientation, no causality condition, and no symmetry is assumed.
- ψ is only assumed C¹. An isometric embedding of smooth manifolds is C¹, so the theorem covers it. That ψ⁻¹ is C¹ and ψ(W) is open is proved, not assumed.
- The statement contains no curves, no length, and no separation. These occur in the proof only.

## 3. Not formalized
Let ι: M → M̃ be an isometric embedding onto a proper open subset of a connected Hausdorff manifold with a continuous Lorentzian metric.
1. ι(M) is open, not empty, and not all of the connected space M̃, so it has a boundary point q.
2. A chart of M̃ at q gives U and g; W is the image of ι(M) in the chart; ψ = ι⁻¹ in the chart.
3. `closed`: if ι(m_k) → z and m_k → P in M, then z = ι(P), because M̃ is Hausdorff.

Also not formalized: [VB] Theorems A′, B, B′, all volume statements, K = ±1.

## 4. Findings about the mathematics
1. **No statement of [VB] with the repairs of [RV] was found to be false.** Lemmas 1 to 4 and R1 hold as used.
2. **The condition on the boundary must hold at every point of U, not only at q.** The task proposed: no sequence in W converges to q with ψ-images that converge in M. The proof needs this for each point of U \ W: Lemma 2 (closedness of the homotopy parameter set) and Lemma 3 apply it at points other than q. For a manifold extension the stronger form holds (Section 3, item 3). I did not decide whether the theorem holds with the weaker form.
3. **F1 becomes stronger and shorter.** [RV] finds some boundary point near q that is a past or a future boundary point. In Lean: with the orientation chosen such that W accumulates at q, the segment s·e₀, 0 < s < R/2, is in W. Otherwise a segment from a point of W near q to s·e₀ would leave W to the future, against Lemma 3. So **every** boundary point is a past boundary point, with a vertical segment as curve. No change to a second boundary point is necessary.
4. **Orientation.** W ∩ U can have parts on which ∂_T is future directed and parts on which it is past directed in M. [VB] says "same component and orientation as γ". Lean keeps only the part with 0 < dt(∂_T). This part again satisfies `closed`, because dt(∂_T) is not zero where ∂_T is timelike.
5. **Lemma 3 needs less.** With Δ = u + v, u a fixed future timelike vector, −m₀(Δ,Δ) ≥ 2κΔη for some κ > 0. The conformal factor is bounded below by its value at the start of the segment. So the length is at least const·(Δη)^(1/2). The rate η^(m+1/2) and the lemma `lemma3_growth` are not used.
6. **R1 is needed also for Lemma 4(d).** For ⊇ in 4(d), the point in {η > |x−x₀|} ∩ I⁻(P) is not known to be in the chart. `Corner.capture` applies Lemma 2 to the whole curve from s·e₀ through this point to P. The same lemma gives the field `homotopy`.
7. **The step from the extension to `BoundaryChart` holds for every n.** Only `no_isometry` uses n ≥ 2.
8. **n = 1.** With S = 2t^(p+1)/(p+1) and v = x + t^(1−p)/(1−p), the metric is −dS dv + t^(2p)dv², t^(2p) = ((p+1)S₊/2)^(2p/(p+1)), on all of ℝ². This is the extension of [RV] 1.3 up to constant factors in the coordinates. Lean constructs it for each 0 < p < 1. So `LocalExtension` and `BoundaryChart` are not empty definitions, and n ≥ 2 cannot be weakened to n ≥ 1.

## 5. Build and axioms
- `lake build Flrw`: "Build completed successfully (18524 jobs)." Largest resident size of a process: 4,060,725,248 bytes (4.06 GB, 3.78 GiB). This is at the 4 GB limit.
- `lake build Censorship`: "6737 project declarations; axioms used: [propext, Classical.choice, Quot.sound]" and "Build completed successfully (18815 jobs)." **Largest resident size: 6,753,861,632 bytes (6.75 GB), above the 4 GB rule.** The only file compiled in this build was `Censorship/Index.lean`, which imports all libraries and scans every declaration. To reduce it, that file must be split; this was not done.
- No `sorry`, no `axiom`, no `native_decide` in `Flrw`.
```
'Flrw.OChart.homotopy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.OChart.no_future_exit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.OChart.stay' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.ExtChart.exists_ochart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.LocalExtension.exists_ochart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.Corner.vert_mem' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.Corner.enter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.Corner.exists_apex' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.Corner.capture' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.LocalExtension.boundaryChart' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.no_local_extension' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.local_extension_dim_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'Flrw.boundary_chart_dim_one' depends on axioms: [propext, Classical.choice, Quot.sound]
```

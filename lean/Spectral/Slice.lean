import Interior.TheoremA

/-! # Removal of a finite-parameter symmetry: the slice

Finding 11.4 of LEAN_INTERIOR.md. Constant scaling of the metric and constant shift of the scalar
field act on the data by an affine action `A g`, `g ∈ Γ = ℝ²`, and `F (A g u) = A (α g) (F u)`
(`α` is the sign change of the shift). The corresponding modes have multipliers of modulus 1.

* `π : Y → Γ` measures the symmetry component of a perturbation. The slice is `{π = 0}`.
* `exists_slice`: for small `v` there is exactly one small `γ v` with `A (γ v) v` in the slice.
* `sliceSystem`: the map `F' u = A (γ (F u)) (F u)` on the slice. Its linear part is `Q S`,
  `Q = 1 - σπ`.
* `slice_hyp`, `slice_diffHyp`: the hypotheses of the nonlinear theorems hold for `F'`. -/

namespace Spectral
open Set Filter Topology Metric Interior

variable {Y E E₀ Γ : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup E₀] [NormedSpace ℝ E₀]
  [NormedAddCommGroup Γ] [NormedSpace ℝ Γ]

/-- The estimate for the action, in one seminorm `p`: `A g v = v + σ g +` (quadratic error), in
two-point form. For an affine action `A g v = L_g v + s_g` it follows from the facts that `L_g` is
`C¹` in `g` as a bounded operator for `p`, and that `s_g` is `C²` in `g`. No derivative of `v` is
lost, because scaling and shift are not changes of coordinates. -/
def ActEst (A : Γ → Y → Y) (σ : Γ →ₗ[ℝ] Y) (C ε : ℝ) (p : Seminorm ℝ Y) : Prop :=
  ∀ g g' v v', ‖g‖ ≤ ε → ‖g'‖ ≤ ε → ‖v‖ ≤ ε → ‖v'‖ ≤ ε →
    p (A g v - A g' v' - (v - v') - σ (g - g'))
      ≤ C * (‖g‖ + ‖g'‖ + ‖v‖ + ‖v'‖) * (p (v - v') + ‖g - g'‖)

structure SymHyp (D : System Y E₀) (low2 : Seminorm ℝ Y) (A : Γ → Y → Y) (α : Γ →+ Γ)
    (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ) (C ε : ℝ) : Prop where
  C_nonneg : 0 ≤ C
  ε_pos : 0 < ε
  A_zero : ∀ u, A 0 u = u
  A_add : ∀ g g' u, A (g + g') u = A g (A g' u)
  /-- `F` commutes with the symmetry, also for large `g`. So `F` must be the true solution map on the
  tube `{A g u : ‖u‖ ≤ ε}`. -/
  conj : ∀ g u, ‖u‖ ≤ ε → D.F (A g u) = A (α g) (D.F u)
  A_M : ∀ g, ∀ u ∈ D.M, A g u ∈ D.M
  /-- The action is proper near 0: if `u` and `A g u` are small, then `g` is small. -/
  proper : ∀ η > 0, ∃ δ > 0, ∀ u g, ‖u‖ ≤ δ → ‖A g u‖ ≤ δ → ‖g‖ ≤ η
  act : ActEst A σ C ε (normSeminorm ℝ Y)
  act1 : ActEst A σ C ε D.low
  act2 : ActEst A σ C ε low2
  π_σ : ∀ g, π (σ g) = g
  π_low2 : ∀ u, ‖π u‖ ≤ C * low2 u
  σ_le : ∀ g, ‖σ g‖ ≤ C * ‖g‖
  π_Pr : ∀ u, π (D.Pr u) = π u
  Pr_σ : ∀ g, D.Pr (σ g) = σ g

/-- The spectral splitting **on the slice**, for `Q S` with `Q = 1 - σπ`. The symmetry modes are
absent, so `r` may be larger than, equal to, or smaller than 1. -/
structure SliceSplit (D : System Y E₀) (low2 : Seminorm ℝ Y) (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ)
    (e : E →ₗ[ℝ] Y) (P : Y →ₗ[ℝ] E) (r C : ℝ) : Prop where
  e_norm : ∀ p, D.low (e p) = ‖p‖
  e_Z : ∀ p, D.Pr (e p) = e p
  e_π : ∀ p, π (e p) = 0
  P_e : ∀ p, P (e p) = p
  P_low2 : ∀ z, D.Pr z = z → π z = 0 → ‖P z‖ ≤ C * low2 z
  P_S : ∀ z, D.Pr z = z → π z = 0 →
    e (P (D.S z - σ (π (D.S z)))) = D.S (e (P z)) - σ (π (D.S (e (P z))))
  contract : ∀ z, D.Pr z = z → π z = 0 → ∀ w, w = D.S (z - e (P z)) →
    D.low (w - σ (π w)) ≤ r / 4 * D.low z
  expand : ∀ p, ∀ w, w = D.S (e p) → 4 * r * D.low (e p) ≤ D.low (w - σ (π w))
  contract2 : ∀ z, D.Pr z = z → π z = 0 → ∀ w, w = D.S (z - e (P z)) →
    low2 (w - σ (π w)) ≤ r / 4 * low2 z
  expand2 : ∀ p, ∀ w, w = D.S (e p) → 4 * r * low2 (e p) ≤ low2 (w - σ (π w))

/-- The slice function `γ` and its properties. `K` bounds, `δ` radius. -/
structure SliceFun (A : Γ → Y → Y) (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ) (γ : Y → Γ)
    (K δ η : ℝ) (low low2 : Seminorm ℝ Y) : Prop where
  K_nonneg : 0 ≤ K
  δ_pos : 0 < δ
  η_pos : 0 < η
  mem : ∀ v, ‖v‖ ≤ δ → π (A (γ v) v) = 0
  uniq : ∀ v g, ‖v‖ ≤ δ → ‖g‖ ≤ η → π (A g v) = 0 → g = γ v
  small : ∀ v, ‖v‖ ≤ δ → ‖γ v‖ ≤ η
  bound : ∀ v, ‖v‖ ≤ δ → ‖γ v‖ ≤ K * ‖v‖
  zero : A (γ 0) 0 = 0
  est : ∀ p : Seminorm ℝ Y, p = normSeminorm ℝ Y ∨ p = low ∨ p = low2 → ∀ v v', ‖v‖ ≤ δ → ‖v'‖ ≤ δ →
    p (A (γ v) v - A (γ v') v' - ((v - v') - σ (π (v - v')))) ≤ K * (‖v‖ + ‖v'‖) * p (v - v')

section
variable {D : System Y E₀} {low2 : Seminorm ℝ Y} {A : Γ → Y → Y} {α : Γ →+ Γ} {σ : Γ →ₗ[ℝ] Y}
  {π : Y →ₗ[ℝ] Γ} {C ε r : ℝ}

/-- **The slice exists** (contraction principle). -/
theorem exists_slice [CompleteSpace Γ] (h : SymHyp D low2 A α σ π C ε)
    (h1 : ∀ u, D.low u ≤ ‖u‖) (h2 : ∀ u, low2 u ≤ D.low u) :
    ∃ γ K δ η, SliceFun A σ π γ K δ η D.low low2 := by
  have hC := h.C_nonneg
  have hε := h.ε_pos
  obtain ⟨e1, he1, H1⟩ := exists_small (4 * (C * C)) (by norm_num : (0 : ℝ) < 1 / 2)
  set η := min e1 ε with hη
  have hη0 : 0 < η := lt_min he1 hε
  have hηε : η ≤ ε := min_le_right _ _
  have H1' : 4 * (C * C) * η ≤ 1 / 2 := H1 η hη0.le (min_le_left _ _)
  set δ := η / (2 * C + 1) with hδ
  have hδ0 : 0 < δ := by positivity
  have hδη : δ ≤ η := div_le_self hη0.le (by linarith)
  have hCδ : C * δ ≤ η / 2 := by
    rw [hδ, mul_div_assoc', div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
  have low2n : ∀ u, low2 u ≤ ‖u‖ := fun u => (h2 u).trans (h1 u)
  -- the basic estimate for `π`
  have key : ∀ g g' v v', ‖g‖ ≤ η → ‖g'‖ ≤ η → ‖v‖ ≤ δ → ‖v'‖ ≤ δ →
      ‖π (A g v) - π (A g' v') - π (v - v') - (g - g')‖
        ≤ C * C * (‖g‖ + ‖g'‖ + ‖v‖ + ‖v'‖) * (low2 (v - v') + ‖g - g'‖) := by
    intro g g' v v' hg hg' hv hv'
    have e1 := h.act2 g g' v v' (hg.trans hηε) (hg'.trans hηε) (hv.trans (hδη.trans hηε))
      (hv'.trans (hδη.trans hηε))
    have e2 := (h.π_low2 _).trans (mul_le_mul_of_nonneg_left e1 hC)
    rw [map_sub, map_sub, map_sub, h.π_σ] at e2
    exact e2.trans (le_of_eq (by ring))
  have ex : ∀ v, ‖v‖ ≤ δ → ∃ g ∈ closedBall (0 : Γ) η, π (A g v) = 0 := by
    intro v hv
    set T : Γ → Γ := fun g => g - π (A g v) with hT
    have hL : ∀ g g', ‖g‖ ≤ η → ‖g'‖ ≤ η → ‖T g - T g'‖ ≤ 1 / 2 * ‖g - g'‖ := fun g g' hg hg' => by
      have e1 := key g g' v v hg hg' hv hv
      rw [sub_self, map_zero, map_zero, sub_zero, zero_add, ← norm_neg] at e1
      have e2 : T g - T g' = -(π (A g v) - π (A g' v) - (g - g')) := by simp only [hT]; abel
      rw [e2]
      refine e1.trans (mul_le_mul_of_nonneg_right ?_ (norm_nonneg _))
      calc C * C * (‖g‖ + ‖g'‖ + ‖v‖ + ‖v‖) ≤ C * C * (η + η + η + η) := by
            gcongr <;> exact hv.trans hδη
        _ ≤ 1 / 2 := by linarith
    have h0 : ‖T 0‖ ≤ η / 2 := by
      simp only [hT, h.A_zero, zero_sub, norm_neg]
      exact ((h.π_low2 v).trans (mul_le_mul_of_nonneg_left ((low2n v).trans hv) hC)).trans hCδ
    have hmaps : MapsTo T (closedBall 0 η) (closedBall 0 η) := fun g hg => by
      rw [mem_closedBall, dist_zero_right] at hg ⊢
      have e1 := hL g 0 hg (by simpa using hη0.le)
      rw [sub_zero] at e1
      have e2 := norm_add_le (T g - T 0) (T 0)
      rw [sub_add_cancel] at e2
      linarith
    have hcon : ContractingWith (1 / 2) (hmaps.restrict T _ _) := by
      refine ⟨by norm_num, LipschitzWith.of_dist_le_mul fun g g' => ?_⟩
      have := hL g g' (mem_closedBall_zero_iff.1 g.2) (mem_closedBall_zero_iff.1 g'.2)
      rw [Subtype.dist_eq, Subtype.dist_eq, dist_eq_norm, dist_eq_norm]
      simpa using this
    obtain ⟨g, hg, hfix, -⟩ := hcon.exists_fixedPoint' isClosed_closedBall.isComplete hmaps
      (x := 0) (by simpa using hη0.le) (edist_ne_top _ _)
    exact ⟨g, hg, sub_eq_self.1 hfix⟩
  have un : ∀ v g g', ‖v‖ ≤ δ → ‖g‖ ≤ η → ‖g'‖ ≤ η → π (A g v) = 0 → π (A g' v) = 0 → g = g' := by
    intro v g g' hv hg hg' e1 e2
    have e3 := key g g' v v hg hg' hv hv
    rw [e1, e2, sub_self, sub_self, map_zero, map_zero, sub_zero, zero_sub, norm_neg, zero_add] at e3
    have e4 : C * C * (‖g‖ + ‖g'‖ + ‖v‖ + ‖v‖) ≤ 1 / 2 := by
      calc C * C * (‖g‖ + ‖g'‖ + ‖v‖ + ‖v‖) ≤ C * C * (η + η + η + η) := by
            gcongr <;> exact hv.trans hδη
        _ ≤ 1 / 2 := by linarith
    have e5 := e3.trans (mul_le_mul_of_nonneg_right e4 (norm_nonneg _))
    exact sub_eq_zero.1 (norm_le_zero_iff.1 (by linarith [norm_nonneg (g - g')]))
  classical
  let γ : Y → Γ := fun v => if hv : ‖v‖ ≤ δ then (ex v hv).choose else 0
  have hγ : ∀ v, ‖v‖ ≤ δ → ‖γ v‖ ≤ η ∧ π (A (γ v) v) = 0 := fun v hv => by
    have := (ex v hv).choose_spec
    simp only [γ, dite_eq_left hv]
    exact ⟨by simpa using this.1, this.2⟩
  have hγ0 : γ 0 = 0 := un 0 _ _ (by simpa using hδ0.le) (hγ 0 (by simpa using hδ0.le)).1
    (by simpa using hη0.le) (hγ 0 (by simpa using hδ0.le)).2 (by rw [h.A_zero, map_zero])
  set L := 2 * (C + 1) with hL
  have hL0 : 0 ≤ L := by positivity
  -- Lipschitz bound and linearization of `γ`
  have hlin : ∀ v v', ‖v‖ ≤ δ → ‖v'‖ ≤ δ → ‖γ v - γ v' + π (v - v')‖
      ≤ C * C * (‖γ v‖ + ‖γ v'‖ + ‖v‖ + ‖v'‖) * (low2 (v - v') + ‖γ v - γ v'‖) := fun v v' hv hv' => by
    have e1 := key _ _ v v' (hγ v hv).1 (hγ v' hv').1 hv hv'
    rw [(hγ v hv).2, (hγ v' hv').2, sub_self, zero_sub, ← norm_neg] at e1
    refine le_trans (le_of_eq (congrArg norm ?_)) e1
    abel
  have hLip : ∀ v v', ‖v‖ ≤ δ → ‖v'‖ ≤ δ → ‖γ v - γ v'‖ ≤ L * low2 (v - v') := fun v v' hv hv' => by
    have e1 := hlin v v' hv hv'
    have e2 : C * C * (‖γ v‖ + ‖γ v'‖ + ‖v‖ + ‖v'‖) ≤ 1 / 2 := by
      calc _ ≤ C * C * (η + η + η + η) := by
            gcongr
            exacts [(hγ v hv).1, (hγ v' hv').1, hv.trans hδη, hv'.trans hδη]
        _ ≤ 1 / 2 := by linarith
    have e3 := e1.trans (mul_le_mul_of_nonneg_right e2 (by positivity))
    have e4 := norm_sub_le (γ v - γ v' + π (v - v')) (π (v - v'))
    rw [add_sub_cancel_right] at e4
    have e5 := h.π_low2 (v - v')
    have e6 : 0 ≤ low2 (v - v') := apply_nonneg _ _
    rw [hL]; linarith
  have hb : ∀ v, ‖v‖ ≤ δ → ‖γ v‖ ≤ L * ‖v‖ := fun v hv => by
    have := hLip v 0 hv (by simpa using hδ0.le)
    rw [hγ0, sub_zero, sub_zero] at this
    exact this.trans (mul_le_mul_of_nonneg_left (low2n v) hL0)
  set K := (C + C * (C * C)) * ((1 + L) * (1 + L)) + L with hK
  have hKL : L ≤ K := by rw [hK]; have : 0 ≤ (C + C * (C * C)) * ((1 + L) * (1 + L)) := by positivity
                         linarith
  refine ⟨γ, K, δ, η, by positivity, hδ0, hη0, fun v hv => (hγ v hv).2, fun v g hv hg he =>
    un v g _ hv hg (hγ v hv).1 he (hγ v hv).2, fun v hv => (hγ v hv).1, fun v hv => (hb v hv).trans
      (mul_le_mul_of_nonneg_right hKL (norm_nonneg v)), by rw [hγ0, h.A_zero], ?_⟩
  intro p hp v v' hv hv'
  have hpe : ActEst A σ C ε p ∧ (∀ u, low2 u ≤ p u) ∧ ∀ u, p u ≤ ‖u‖ := by
    rcases hp with rfl | rfl | rfl
    exacts [⟨h.act, low2n, fun _ => le_rfl⟩, ⟨h.act1, h2, h1⟩, ⟨h.act2, fun _ => le_rfl, low2n⟩]
  obtain ⟨hact, hp2, hpn⟩ := hpe
  set d := v - v' with hd
  set s := ‖γ v‖ + ‖γ v'‖ + ‖v‖ + ‖v'‖ with hs
  have hs0 : 0 ≤ s := by positivity
  have hs1 : s ≤ (1 + L) * (‖v‖ + ‖v'‖) := by rw [hs]; linarith [hb v hv, hb v' hv']
  have hpd : 0 ≤ p d := apply_nonneg _ _
  have e1 := hact (γ v) (γ v') v v' ((hγ v hv).1.trans hηε) ((hγ v' hv').1.trans hηε)
    (hv.trans (hδη.trans hηε)) (hv'.trans (hδη.trans hηε))
  have e2 : ‖γ v - γ v'‖ ≤ L * p d := (hLip v v' hv hv').trans (by gcongr; exact hp2 d)
  have e3 : low2 d + ‖γ v - γ v'‖ ≤ (1 + L) * p d := by linarith [hp2 d]
  have e4 := (hlin v v' hv hv').trans (mul_le_mul_of_nonneg_left e3 (by positivity))
  have e5 : A (γ v) v - A (γ v') v' - (d - σ (π d))
      = (A (γ v) v - A (γ v') v' - d - σ (γ v - γ v')) + σ (γ v - γ v' + π d) := by
    rw [map_add]; abel
  rw [e5]
  calc _ ≤ C * s * ((1 + L) * p d) + C * (C * C * s * ((1 + L) * p d)) := by
        refine (map_add_le_add p _ _).trans (add_le_add (e1.trans ?_) ?_)
        · gcongr; linarith
        · exact (hpn _).trans ((h.σ_le _).trans (mul_le_mul_of_nonneg_left e4 hC))
    _ = (C + C * (C * C)) * (s * (1 + L)) * p d := by ring
    _ ≤ (C + C * (C * C)) * ((1 + L) * (‖v‖ + ‖v'‖) * (1 + L)) * p d := by gcongr
    _ = (C + C * (C * C)) * ((1 + L) * (1 + L)) * (‖v‖ + ‖v'‖) * p d := by ring
    _ ≤ _ := by rw [hK]; gcongr; linarith

/-- The map on the slice. `e, P` is the splitting on the slice. -/
def sliceSystem (D : System Y E₀) (A : Γ → Y → Y) (γ : Y → Γ) (σ : Γ →ₗ[ℝ] Y) (π : Y →ₗ[ℝ] Γ)
    (e : E →ₗ[ℝ] Y) (P : Y →ₗ[ℝ] E) : System Y E where
  low := D.low
  F u := A (γ (D.F u)) (D.F u)
  S := D.S - σ ∘ₗ π ∘ₗ D.S
  M := D.M ∩ {u | π u = 0}
  Pr := D.Pr - σ ∘ₗ π ∘ₗ D.Pr
  Psi := D.Psi
  e := e
  P := P

/-- **`Hyp` and `DiffHyp` pass to the slice.** The input is any splitting of the original map at a
radius `r₀ ≤ r/2` (it may contain the symmetry modes), and the splitting on the slice at `r`. -/
theorem slice_hyp {γ : Y → Γ} {K δ η r₀ : ℝ} {e : E →ₗ[ℝ] Y} {P : Y →ₗ[ℝ] E}
    (h0 : Hyp D r₀ C ε) (hd : DiffHyp D low2 r₀ C ε) (h : SymHyp D low2 A α σ π C ε)
    (hs : SliceSplit D low2 σ π e P r C) (hg : SliceFun A σ π γ K δ η D.low low2) (hr : 2 * r₀ ≤ r) :
    ∃ C' ε', Hyp (sliceSystem D A γ σ π e P) r C' ε' ∧
      DiffHyp (sliceSystem D A γ σ π e P) low2 r C' ε' := by
  have hC := h.C_nonneg
  have hε := h.ε_pos
  have hK := hg.K_nonneg
  have hδ := hg.δ_pos
  have hr₀ := h0.r_pos
  have hl := h0.low_le
  have hl2 := hd.low2_le
  set c := C * C with hc
  have hc0 : 0 ≤ c := by positivity
  set K₁ := r₀ / 4 + C with hK₁
  have hK₁0 : 0 ≤ K₁ := by positivity
  -- bounds for `σπ` and `Q = 1 - σπ`
  have hσπ : ∀ w, ‖σ (π w)‖ ≤ c * low2 w := fun w =>
    (h.σ_le _).trans ((mul_le_mul_of_nonneg_left (h.π_low2 w) hC).trans (le_of_eq (by ring)))
  have hQ1 : ∀ w, D.low (w - σ (π w)) ≤ D.low w + c * low2 w := fun w =>
    (map_sub_le_add D.low _ _).trans (add_le_add le_rfl ((hl _).trans (hσπ w)))
  have hQ1' : ∀ w, D.low (w - σ (π w)) ≤ (1 + c) * D.low w := fun w => by
    have := mul_le_mul_of_nonneg_left (hl2 w) hc0; linarith [hQ1 w]
  have hQ2 : ∀ w, low2 (w - σ (π w)) ≤ (1 + c) * low2 w := fun w => by
    have e1 := map_sub_le_add low2 w (σ (π w))
    have e2 := (hl2 (σ (π w))).trans ((hl _).trans (hσπ w))
    linarith
  -- `F` on the ball
  have hF0 := h0.F_zero
  have hz : ‖(0 : Y)‖ ≤ ε := by simpa using hε.le
  have hFn : ∀ u, ‖u‖ ≤ ε → ‖D.F u‖ ≤ K₁ * ‖u‖ := fun u hu => by
    have := mul_le_mul_of_nonneg_left (hl u) hC; rw [hK₁]; linarith [h0.top u hu]
  have hFd : ∀ u u', ‖u‖ ≤ ε → ‖u'‖ ≤ ε → D.low (D.F u - D.F u') ≤ K₁ * D.low (u - u') :=
    fun u u' hu hu' => by
      have := mul_le_mul_of_nonneg_left (hl2 (u - u')) hC
      rw [hK₁]; linarith [hd.diff_low u u' hu hu']
  have hFl : ∀ u, ‖u‖ ≤ ε → D.low (D.F u) ≤ K₁ * D.low u := fun u hu => by
    simpa [hF0] using hFd u 0 hu hz
  -- the radius
  obtain ⟨e1, he1, H1⟩ := exists_small K₁ hδ
  obtain ⟨e2, he2, H2⟩ := exists_small (2 * K * K₁) (by norm_num : (0 : ℝ) < 1 / 2)
  obtain ⟨e3, he3, H3⟩ := exists_small (c * (2 * C)) (by positivity : 0 < r₀ / 8)
  set ε' := min (min ε e1) (min e2 e3) with hε'
  have hε'0 : 0 < ε' := by positivity
  have small : ∀ {u : Y}, ‖u‖ ≤ ε' → ‖u‖ ≤ ε ∧ ‖D.F u‖ ≤ δ := fun {u} hu => by
    have a1 : ‖u‖ ≤ ε := hu.trans ((min_le_left _ _).trans (min_le_left _ _))
    exact ⟨a1, (hFn u a1).trans (H1 _ (norm_nonneg u)
      (hu.trans ((min_le_left _ _).trans (min_le_right _ _))))⟩
  have H2' : 2 * K * K₁ * ε' ≤ 1 / 2 := H2 ε' hε'0.le ((min_le_right _ _).trans (min_le_left _ _))
  have H3' : c * (2 * C) * ε' ≤ r₀ / 8 := H3 ε' hε'0.le ((min_le_right _ _).trans (min_le_right _ _))
  have hKs : ∀ u u', ‖u‖ ≤ ε' → ‖u'‖ ≤ ε' → K * (‖D.F u‖ + ‖D.F u'‖) ≤ 1 / 2 := fun u u' hu hu' => by
    refine le_trans ?_ H2'
    calc K * (‖D.F u‖ + ‖D.F u'‖) ≤ K * (K₁ * ε' + K₁ * ε') := by
          have a1 := (hFn u (small hu).1).trans (mul_le_mul_of_nonneg_left hu hK₁0)
          have a2 := (hFn u' (small hu').1).trans (mul_le_mul_of_nonneg_left hu' hK₁0)
          gcongr
      _ = _ := by ring
  set R : Y → Y := fun v => A (γ v) v with hR
  have hR0 : R 0 = 0 := hg.zero
  have est := hg.est
  have estF : ∀ p : Seminorm ℝ Y, p = normSeminorm ℝ Y ∨ p = D.low ∨ p = low2 → ∀ u u', ‖u‖ ≤ ε' →
      ‖u'‖ ≤ ε' → p (R (D.F u) - R (D.F u') - ((D.F u - D.F u') - σ (π (D.F u - D.F u'))))
        ≤ K * (‖D.F u‖ + ‖D.F u'‖) * p (D.F u - D.F u') := fun p hp u u' hu hu' =>
    est p hp _ _ (small hu).2 (small hu').2
  -- fixed points of the new projection
  have hfix : ∀ z, D.Pr z - σ (π (D.Pr z)) = z ↔ D.Pr z = z ∧ π z = 0 := fun z => by
    constructor
    · intro hz
      have a1 : π z = 0 := by rw [← hz, map_sub, h.π_σ, sub_self]
      exact ⟨by rw [h.π_Pr, a1, map_zero, sub_zero] at hz; exact hz, a1⟩
    · rintro ⟨a1, a2⟩; rw [a1, a2, map_zero, sub_zero]
  have hPrS : ∀ z, D.Pr z = z → D.Pr (D.S z - σ (π (D.S z))) = D.S z - σ (π (D.S z)) := fun z hz => by
    rw [map_sub, h.Pr_σ, h0.S_Z z hz]
  set C' := (1 + c) * (C * (ε + 1)) + 2 * C + (1 + c) * C + K * K₁ * K₁ + C with hC'
  have t1 : 0 ≤ (1 + c) * (C * (ε + 1)) := by positivity
  have t2 : 0 ≤ (1 + c) * C := by positivity
  have t3 : 0 ≤ K * K₁ * K₁ := by positivity
  have hC'0 : 0 ≤ C' := by positivity
  have mono : ∀ {a x : ℝ}, 0 ≤ x → a ≤ C' → a * x ≤ C' * x := fun hx ha =>
    mul_le_mul_of_nonneg_right ha hx
  have nl : ∀ u, 0 ≤ D.low u := fun u => apply_nonneg _ _
  have nl2 : ∀ u, 0 ≤ low2 u := fun u => apply_nonneg _ _
  have hπ0 : ∀ u ∈ D.M ∩ {u | π u = 0}, π u = 0 := fun u hu => hu.2
  have tang : ∀ u u', π u = 0 → π u' = 0 →
      (u - u') - (D.Pr (u - u') - σ (π (D.Pr (u - u')))) = (u - u') - D.Pr (u - u') :=
    fun u u' hu hu' => by rw [h.π_Pr, map_sub π, hu, hu', sub_zero, map_zero, sub_zero]
  refine ⟨C', ε', ?_, ?_⟩
  · constructor
    · linarith
    · exact hC'0
    · exact hε'0
    · exact hl
    · intro u
      refine (hfix _).2 ⟨?_, ?_⟩
      · show D.Pr (D.Pr u - σ (π (D.Pr u))) = D.Pr u - σ (π (D.Pr u))
        rw [map_sub, h.Pr_σ, h0.Pr_idem]
      · show π (D.Pr u - σ (π (D.Pr u))) = 0
        rw [map_sub, h.π_σ, sub_self]
    · intro u
      refine (hQ1' (D.Pr u)).trans (le_trans ?_ (mono (nl u) (a := (1 + c) * C) (by linarith)))
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (h0.Pr_low u) (by positivity)
    · intro u
      refine (hQ1' (D.S u)).trans (le_trans ?_ (mono (nl u) (a := (1 + c) * C) (by linarith)))
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (h0.S_low u) (by positivity)
    · intro z hz
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact (hfix _).2 ⟨hPrS z a1, by
        show π (D.S z - σ (π (D.S z))) = 0
        rw [map_sub, h.π_σ, sub_self]⟩
    · exact hs.e_norm
    · intro p; exact (hfix _).2 ⟨hs.e_Z p, hs.e_π p⟩
    · exact hs.P_e
    · intro z hz
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact (hs.P_low2 z a1 a2).trans ((mul_le_mul_of_nonneg_left (hl2 z) hC).trans
        (mono (nl z) (by linarith)))
    · intro z hz
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact hs.P_S z a1 a2
    · intro z hz
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact hs.contract z a1 a2 _ rfl
    · intro p; exact hs.expand p _ rfl
    · -- the top estimate
      intro u hu
      show ‖R (D.F u)‖ ≤ r / 4 * ‖u‖ + C' * D.low u
      obtain ⟨b1, b2⟩ := small hu
      have a1 := estF _ (Or.inl rfl) u 0 hu (by simpa using hε'0.le)
      rw [hF0, hR0, sub_zero, sub_zero, norm_zero, add_zero] at a1
      have a1' : ‖R (D.F u) - (D.F u - σ (π (D.F u)))‖ ≤ K * ‖D.F u‖ * ‖D.F u‖ := a1
      have a2 : K * ‖D.F u‖ ≤ 1 / 2 := by
        have := hKs u 0 hu (by simpa using hε'0.le); rwa [hF0, norm_zero, add_zero] at this
      have a3 := mul_le_mul_of_nonneg_right a2 (norm_nonneg (D.F u))
      have a4 : ‖R (D.F u)‖ ≤ 3 / 2 * ‖D.F u‖ + c * low2 (D.F u) := by
        have k1 := norm_add_le (R (D.F u) - (D.F u - σ (π (D.F u)))) (D.F u - σ (π (D.F u)))
        rw [sub_add_cancel] at k1
        linarith [norm_sub_le (D.F u) (σ (π (D.F u))), hσπ (D.F u)]
      have a5 : D.low (D.F u) ≤ C * (ε + 1) * D.low u := by
        have k1 := map_add_le_add D.low (D.F u - D.S u) (D.S u)
        rw [sub_add_cancel] at k1
        have k2 : C * D.low u * ‖u‖ ≤ C * D.low u * ε :=
          mul_le_mul_of_nonneg_left b1 (mul_nonneg hC (nl u))
        linarith [h0.quad u b1, h0.S_low u]
      have a6 := mul_le_mul_of_nonneg_left ((hl2 (D.F u)).trans a5) hc0
      have a7 := h0.top u b1
      have a8 : (c * (C * (ε + 1)) + 3 / 2 * C) * D.low u ≤ C' * D.low u :=
        mono (nl u) (by have : 0 ≤ C * (ε + 1) := by positivity
                        linarith)
      have a9 := mul_nonneg hr₀.le (norm_nonneg u)
      have a10 := mul_le_mul_of_nonneg_right hr (norm_nonneg u)
      linarith
    · -- (5.4)
      intro u hu
      show D.low (R (D.F u) - (D.S u - σ (π (D.S u)))) ≤ C' * D.low u * ‖u‖
      obtain ⟨b1, b2⟩ := small hu
      have a1 := estF _ (Or.inr (Or.inl rfl)) u 0 hu (by simpa using hε'0.le)
      rw [hF0, hR0, sub_zero, sub_zero, norm_zero, add_zero] at a1
      have e : R (D.F u) - (D.S u - σ (π (D.S u))) = (R (D.F u) - (D.F u - σ (π (D.F u))))
          + ((D.F u - D.S u) - σ (π (D.F u - D.S u))) := by rw [map_sub, map_sub]; abel
      rw [e]
      have a2 := (hQ1' (D.F u - D.S u)).trans
        (mul_le_mul_of_nonneg_left (h0.quad u b1) (by positivity))
      have a3 : K * ‖D.F u‖ * D.low (D.F u) ≤ K * (K₁ * ‖u‖) * (K₁ * D.low u) := by
        gcongr
        exacts [hFn u b1, hFl u b1]
      refine (map_add_le_add D.low _ _).trans ((add_le_add (a1.trans a3) a2).trans ?_)
      calc _ = (K * K₁ * K₁ + (1 + c) * C) * (D.low u * ‖u‖) := by ring
        _ ≤ C' * (D.low u * ‖u‖) := mono (mul_nonneg (nl u) (norm_nonneg u)) (by linarith)
        _ = _ := by ring
    · -- (5.5)
      intro u hu η hη
      refine ⟨η / ((3 / 2 + c) * K₁ + 1), by positivity, fun u' hu' hlt => ?_⟩
      show D.low (R (D.F u') - R (D.F u)) < η
      have a1 := estF _ (Or.inr (Or.inl rfl)) u' u hu' hu
      have a2 := mul_le_mul_of_nonneg_right (hKs u' u hu' hu) (nl (D.F u' - D.F u))
      have a3 := map_add_le_add D.low (R (D.F u') - R (D.F u)
        - ((D.F u' - D.F u) - σ (π (D.F u' - D.F u)))) ((D.F u' - D.F u) - σ (π (D.F u' - D.F u)))
      rw [sub_add_cancel] at a3
      have a4 := hQ1' (D.F u' - D.F u)
      have a5 := mul_le_mul_of_nonneg_left (hFd u' u (small hu').1 (small hu).1)
        (by positivity : 0 ≤ 3 / 2 + c)
      have hlt : D.low (u' - u) < _ := hlt
      rw [lt_div_iff₀ (by positivity)] at hlt
      have := nl (u' - u)
      exact lt_of_le_of_lt (b := D.low (u' - u) * ((3 / 2 + c) * K₁ + 1)) (by linarith) hlt
    · exact ⟨h0.M_zero, map_zero π⟩
    · intro u hu hs'
      exact ⟨h.A_M _ _ (h0.M_inv u hu.1 (small hs').1), hg.mem _ (small hs').2⟩
    · intro z hz hs'
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      have b1 := (small hs').1
      exact ⟨h0.Psi_M z a1 b1, by
        show π (D.Psi z) = 0
        rw [← h.π_Pr, h0.Pr_Psi z a1 b1, a2]⟩
    · intro z hz hs'
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      show D.Pr (D.Psi z) - σ (π (D.Pr (D.Psi z))) = z
      rw [h0.Pr_Psi z a1 (small hs').1, a2, map_zero, sub_zero]
    · intro z hz hs'
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact (h0.Psi_quad z a1 (small hs').1).trans (mono (by positivity) (by linarith))
    · intro u hu u' hu' hs1 hs2
      show D.low ((u - u') - (D.Pr (u - u') - σ (π (D.Pr (u - u'))))) ≤ _
      rw [tang u u' hu.2 hu'.2]
      refine (h0.tangent u hu.1 u' hu'.1 (small hs1).1 (small hs2).1).trans ?_
      exact mul_le_mul_of_nonneg_right (mono (add_nonneg (nl u) (nl u')) (by linarith)) (nl _)
  · constructor
    · exact hl2
    · intro u
      refine (hQ2 (D.Pr u)).trans (le_trans ?_ (mono (nl2 u) (a := (1 + c) * C) (by linarith)))
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (hd.Pr_low2 u) (by positivity)
    · intro u
      refine (hQ2 (D.S u)).trans (le_trans ?_ (mono (nl2 u) (a := (1 + c) * C) (by linarith)))
      rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (hd.S_low2 u) (by positivity)
    · intro z hz
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact (hs.P_low2 z a1 a2).trans (mono (nl2 z) (by linarith))
    · intro z hz
      obtain ⟨a1, a2⟩ := (hfix z).1 hz
      exact hs.contract2 z a1 a2 _ rfl
    · intro p; exact hs.expand2 p _ rfl
    · -- (5.8)
      intro u u' hu hu'
      obtain ⟨b1, -⟩ := small hu
      obtain ⟨b1', -⟩ := small hu'
      show low2 (R (D.F u) - R (D.F u') - (D.S (u - u') - σ (π (D.S (u - u')))))
        ≤ C' * (‖u‖ + ‖u'‖) * D.low (u - u')
      have a1 := estF _ (Or.inr (Or.inr rfl)) u u' hu hu'
      have e : R (D.F u) - R (D.F u') - (D.S (u - u') - σ (π (D.S (u - u'))))
          = (R (D.F u) - R (D.F u') - ((D.F u - D.F u') - σ (π (D.F u - D.F u'))))
          + ((D.F u - D.F u' - D.S (u - u')) - σ (π (D.F u - D.F u' - D.S (u - u')))) := by
        rw [map_sub π (D.F u - D.F u') (D.S (u - u')), map_sub σ]; abel
      rw [e]
      have a2 := (hQ2 _).trans
        (mul_le_mul_of_nonneg_left (hd.diff_low2 u u' b1 b1') (by positivity : 0 ≤ 1 + c))
      have a3 : K * (‖D.F u‖ + ‖D.F u'‖) * low2 (D.F u - D.F u')
          ≤ K * (K₁ * ‖u‖ + K₁ * ‖u'‖) * (K₁ * D.low (u - u')) := by
        have k3 := (hl2 _).trans (hFd u u' b1 b1')
        have k1 := hFn u b1
        have k2 := hFn u' b1'
        gcongr
      refine (map_add_le_add low2 _ _).trans ((add_le_add (a1.trans a3) a2).trans ?_)
      have k0 : 0 ≤ (‖u‖ + ‖u'‖) * D.low (u - u') := mul_nonneg (by positivity) (nl _)
      calc _ = (K * K₁ * K₁ + (1 + c) * C) * ((‖u‖ + ‖u'‖) * D.low (u - u')) := by ring
        _ ≤ C' * ((‖u‖ + ‖u'‖) * D.low (u - u')) := mono k0 (by linarith)
        _ = _ := by ring
    · -- (5.9)
      intro u u' hu hu'
      obtain ⟨b1, -⟩ := small hu
      obtain ⟨b1', -⟩ := small hu'
      show D.low (R (D.F u) - R (D.F u')) ≤ r / 4 * D.low (u - u') + C' * low2 (u - u')
      have a1 := estF _ (Or.inr (Or.inl rfl)) u u' hu hu'
      have a2 := mul_le_mul_of_nonneg_right (hKs u u' hu hu') (nl (D.F u - D.F u'))
      have a3 := map_add_le_add D.low (R (D.F u) - R (D.F u')
        - ((D.F u - D.F u') - σ (π (D.F u - D.F u')))) ((D.F u - D.F u') - σ (π (D.F u - D.F u')))
      rw [sub_add_cancel] at a3
      have a4 := hQ1 (D.F u - D.F u')
      have a5 := hd.diff_low u u' b1 b1'
      have a6 : low2 (D.F u - D.F u') ≤ 2 * C * ε' * D.low (u - u') + C * low2 (u - u') := by
        have k1 := map_add_le_add low2 (D.F u - D.F u' - D.S (u - u')) (D.S (u - u'))
        rw [sub_add_cancel] at k1
        have k2 : C * (‖u‖ + ‖u'‖) * D.low (u - u') ≤ C * (ε' + ε') * D.low (u - u') := by
          have := nl (u - u'); gcongr
        linarith [hd.diff_low2 u u' b1 b1', hd.S_low2 (u - u')]
      have a7 := mul_le_mul_of_nonneg_left a6 hc0
      have a8 := mul_le_mul_of_nonneg_right H3' (nl (u - u'))
      have a9 : (3 / 2 * C + c * C) * low2 (u - u') ≤ C' * low2 (u - u') :=
        mono (nl2 _) (by linarith)
      have a10 := mul_le_mul_of_nonneg_right hr (nl (u - u'))
      linarith
    · intro u hu u' hu' hs1 hs2
      show low2 ((u - u') - (D.Pr (u - u') - σ (π (D.Pr (u - u'))))) ≤ _
      rw [tang u u' hu.2 hu'.2]
      refine (hd.tangent2 u hu.1 u' hu'.1 (small hs1).1 (small hs2).1).trans ?_
      exact mul_le_mul_of_nonneg_right (mono (add_nonneg (nl2 u) (nl2 u')) (by linarith)) (nl2 _)

end
end Spectral

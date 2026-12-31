import Spectral.Tube

/-! # The hypotheses of `tube_theorem` are consistent

`F(p,q) = (8p + p², -q)`. The symmetry is the shift `A g (p,q) = (p, q+g)`, with `F ∘ A g = A (-g) ∘ F`
(as for the shift of the scalar field). The symmetry mode has multiplier `-1`. The original map is split
at `r₀ = 1/4` (everything is unstable), the slice at `r = 1`. The data are `U z = (z, z)`: their orbits do
not converge to `0`, because of the second component. -/

namespace Spectral.TubeExample
open Interior Filter Topology Set

abbrev V := ℝ × ℝ

noncomputable def D : System V V where
  low := normSeminorm ℝ V
  F u := (8 * u.1 + u.1 ^ 2, -u.2)
  S := ((8 : ℝ) • LinearMap.fst ℝ ℝ ℝ).prod (-LinearMap.snd ℝ ℝ ℝ)
  M := univ
  Pr := LinearMap.id
  Psi := id
  e := LinearMap.id
  P := LinearMap.id

lemma nrm (u : V) : ‖u‖ = max |u.1| |u.2| := rfl
lemma low_eq (u : V) : D.low u = max |u.1| |u.2| := rfl
lemma S_eq (u : V) : D.S u = (8 * u.1, -u.2) := rfl

lemma S_le (u : V) : ‖D.S u‖ ≤ 10 * ‖u‖ := by
  have h1 := le_max_left |u.1| |u.2|
  have h2 := le_max_right |u.1| |u.2|
  have h3 := abs_nonneg u.1
  have h4 := abs_nonneg u.2
  rw [S_eq, nrm, nrm, abs_mul, abs_neg, abs_of_pos (by norm_num : (0 : ℝ) < 8)]
  exact max_le (by linarith) (by linarith)

lemma F_diff (u u' : V) : ‖D.F u - D.F u' - D.S (u - u')‖ ≤ (‖u‖ + ‖u'‖) * ‖u - u'‖ := by
  have e : D.F u - D.F u' - D.S (u - u') = ((u.1 + u'.1) * (u.1 - u'.1), 0) := by
    rw [S_eq]; ext
    · show 8 * u.1 + u.1 ^ 2 - (8 * u'.1 + u'.1 ^ 2) - 8 * (u.1 - u'.1) = _; ring
    · show -u.2 - -u'.2 - -(u.2 - u'.2) = 0; ring
  have h1 : |u.1| ≤ ‖u‖ := le_max_left _ _
  have h2 : |u'.1| ≤ ‖u'‖ := le_max_left _ _
  have h3 : |u.1 - u'.1| ≤ ‖u - u'‖ := le_max_left _ _
  rw [e, nrm]
  refine max_le ?_ (by simpa using by positivity)
  show |(u.1 + u'.1) * (u.1 - u'.1)| ≤ _
  rw [abs_mul]
  exact mul_le_mul ((abs_add_le _ _).trans (add_le_add h1 h2)) h3 (abs_nonneg _) (by positivity)

lemma F_lip (u u' : V) (h : ‖u‖ ≤ 1) (h' : ‖u'‖ ≤ 1) : ‖D.F u - D.F u'‖ ≤ 12 * ‖u - u'‖ := by
  have h1 := norm_add_le (D.F u - D.F u' - D.S (u - u')) (D.S (u - u'))
  rw [sub_add_cancel] at h1
  have h2 : (‖u‖ + ‖u'‖) * ‖u - u'‖ ≤ 2 * ‖u - u'‖ :=
    mul_le_mul_of_nonneg_right (by linarith) (norm_nonneg _)
  linarith [F_diff u u', S_le (u - u')]

lemma F0 : D.F 0 = 0 := by ext <;> simp [D]

lemma expa (p : V) : 4 * (1 / 4) * ‖p‖ ≤ ‖D.S p‖ := by
  rw [S_eq, nrm, nrm, abs_mul, abs_neg, abs_of_pos (by norm_num : (0 : ℝ) < 8)]
  have h3 := abs_nonneg p.1
  rw [show (4 : ℝ) * (1 / 4) = 1 by norm_num, one_mul]
  exact max_le_max (by linarith) le_rfl

theorem hyp : Hyp D (1 / 4) 12 1 where
  r_pos := by norm_num
  C_nonneg := by norm_num
  ε₁_pos := one_pos
  low_le _ := le_rfl
  Pr_idem _ := rfl
  Pr_low u := by show ‖u‖ ≤ 12 * ‖u‖; linarith [norm_nonneg u]
  S_low u := by show ‖D.S u‖ ≤ 12 * ‖u‖; linarith [norm_nonneg u, S_le u]
  S_Z _ _ := rfl
  e_norm _ := rfl
  e_Z _ := rfl
  P_e _ := rfl
  P_low u _ := by show ‖u‖ ≤ 12 * ‖u‖; linarith [norm_nonneg u]
  P_S _ _ := rfl
  contract z _ := by
    show ‖D.S (z - z)‖ ≤ 1 / 4 / 4 * ‖z‖
    rw [sub_self, map_zero, norm_zero]; positivity
  expand := expa
  top u hu := by
    have := F_lip u 0 hu (by simp)
    rw [F0, sub_zero, sub_zero] at this
    exact this.trans (le_add_of_nonneg_left (by positivity))
  quad u _ := by
    have := F_diff u 0
    rw [F0, sub_zero, sub_zero, norm_zero, add_zero] at this
    show ‖D.F u - D.S u‖ ≤ 12 * ‖u‖ * ‖u‖
    have h1 : 0 ≤ ‖u‖ * ‖u‖ := by positivity
    linarith
  cont u hu η hη := ⟨η / 12, by positivity, fun u' hu' h => by
    have h1 := F_lip u' u hu' hu
    have h2 : ‖u' - u‖ < η / 12 := h
    show ‖D.F u' - D.F u‖ < η
    linarith⟩
  M_zero := trivial
  M_inv _ _ _ := trivial
  Psi_M _ _ _ := trivial
  Pr_Psi _ _ _ := rfl
  Psi_quad z _ _ := by show ‖z - z‖ ≤ _; rw [sub_self, norm_zero]; positivity
  tangent u _ u' _ _ _ := by
    show ‖(u - u') - (u - u')‖ ≤ 12 * (‖u‖ + ‖u'‖) * ‖u - u'‖
    rw [sub_self, norm_zero]; positivity

theorem diffHyp : DiffHyp D D.low (1 / 4) 12 1 where
  low2_le _ := le_rfl
  Pr_low2 := hyp.Pr_low
  S_low2 := hyp.S_low
  P_low2 := hyp.P_low
  contract2 := hyp.contract
  expand2 := hyp.expand
  diff_low2 u u' _ _ := by
    refine (F_diff u u').trans ?_
    show _ ≤ 12 * (‖u‖ + ‖u'‖) * ‖u - u'‖
    have : 0 ≤ (‖u‖ + ‖u'‖) * ‖u - u'‖ := by positivity
    linarith
  diff_low u u' h h' := (F_lip u u' h h').trans (le_add_of_nonneg_left (by
    have : 0 ≤ ‖u - u'‖ := norm_nonneg _
    exact mul_nonneg (by norm_num) this))
  tangent2 := hyp.tangent

def A (g : ℝ) (u : V) : V := (u.1, u.2 + g)
noncomputable def σ : ℝ →ₗ[ℝ] V := LinearMap.inr ℝ ℝ ℝ
noncomputable def π : V →ₗ[ℝ] ℝ := LinearMap.snd ℝ ℝ ℝ

lemma act (p : Seminorm ℝ V) : ActEst A σ 12 1 p := fun g g' v v' _ _ _ _ => by
  have e : A g v - A g' v' - (v - v') - σ (g - g') = 0 := by
    ext
    · show v.1 - v'.1 - (v.1 - v'.1) - 0 = 0; ring
    · show v.2 + g - (v'.2 + g') - (v.2 - v'.2) - (g - g') = 0; ring
  rw [e, map_zero]
  have : 0 ≤ p (v - v') := apply_nonneg _ _
  positivity

theorem symHyp : SymHyp D D.low A (-AddMonoidHom.id ℝ) σ π 12 1 where
  C_nonneg := by norm_num
  ε_pos := one_pos
  A_zero u := by ext <;> simp [A]
  A_add g g' u := by ext <;> simp [A]; ring
  conj g u _ := by
    ext
    · rfl
    · show -(u.2 + g) = -u.2 + -g; ring
  A_M _ _ _ := trivial
  proper η hη := ⟨η / 2, by positivity, fun u g h1 h2 => by
    have a1 : |u.2| ≤ η / 2 := (le_max_right |u.1| |u.2|).trans h1
    have a2 : |u.2 + g| ≤ η / 2 := (le_max_right |u.1| |u.2 + g|).trans h2
    have a3 := abs_sub (u.2 + g) u.2
    rw [add_sub_cancel_left] at a3
    show |g| ≤ η; linarith⟩
  act := act _
  act1 := act _
  act2 := act _
  π_σ _ := rfl
  π_low2 u := by
    have a1 : |u.2| ≤ ‖u‖ := le_max_right _ _
    show |u.2| ≤ 12 * ‖u‖; linarith [norm_nonneg u]
  σ_le g := by
    show max |(0 : ℝ)| |g| ≤ 12 * |g|
    rw [abs_zero, max_eq_right (abs_nonneg g)]; linarith [abs_nonneg g]
  π_Pr _ := rfl
  Pr_σ _ := rfl

noncomputable def e : ℝ →ₗ[ℝ] V := LinearMap.inl ℝ ℝ ℝ
noncomputable def P : V →ₗ[ℝ] ℝ := LinearMap.fst ℝ ℝ ℝ

lemma Qe (p : ℝ) : ∀ w, w = D.S (e p) → 4 * 1 * ‖e p‖ ≤ ‖w - σ (π w)‖ := by
  rintro w rfl
  have e1 : D.S (e p) - σ (π (D.S (e p))) = (8 * p, 0) := by
    ext
    · show 8 * p - 0 = 8 * p; ring
    · show -0 - -0 = (0 : ℝ); ring
  rw [e1]
  show 4 * 1 * max |p| |(0 : ℝ)| ≤ max |8 * p| |(0 : ℝ)|
  rw [abs_zero, max_eq_left (abs_nonneg _), max_eq_left (abs_nonneg _), abs_mul,
    abs_of_pos (by norm_num : (0 : ℝ) < 8)]
  linarith [abs_nonneg p]

lemma Qc (z : V) (hz : π z = 0) : ∀ w, w = D.S (z - e (P z)) → ‖w - σ (π w)‖ ≤ 1 / 4 * ‖z‖ := by
  rintro w rfl
  have e1 : z - e (P z) = 0 := by
    ext
    · show z.1 - z.1 = 0; ring
    · show z.2 - 0 = 0; rw [sub_zero]; exact hz
  rw [e1, map_zero, map_zero, map_zero, sub_zero, norm_zero]; positivity

theorem sliceSplit : SliceSplit D D.low σ π e P 1 12 where
  e_norm p := by
    show max |p| |(0 : ℝ)| = |p|
    rw [abs_zero, max_eq_left (abs_nonneg p)]
  e_Z _ := rfl
  e_π _ := rfl
  P_e _ := rfl
  P_low2 z _ _ := by
    have a1 : |z.1| ≤ ‖z‖ := le_max_left _ _
    show |z.1| ≤ 12 * ‖z‖; linarith [norm_nonneg z]
  P_S z _ _ := by
    ext
    · show 8 * z.1 - 0 = 8 * z.1 - 0; rfl
    · show (0 : ℝ) = -0 - -0; ring
  contract z _ hz := Qc z hz
  expand := Qe
  contract2 z _ hz := Qc z hz
  expand2 := Qe

/-- No parameters. -/
def U (_ : Fin 0 → ℝ) (z : ℝ) : V := (z, z)

lemma U_norm (t : ℝ) : ‖((t, t) : V)‖ = |t| := max_self _

theorem family : FamilyMod D σ π P U 1 (1, 1) (0 : (Fin 0 → ℝ) →L[ℝ] V) 1 1 where
  C_nonneg := zero_le_one
  ε_pos := one_pos
  mem _ _ _ _ := trivial
  size θ z _ _ := by
    show ‖((z, z) : V)‖ ≤ 1 * (‖θ‖ + |z|)
    rw [U_norm]; linarith [norm_nonneg θ]
  indep := ⟨1, one_pos, fun h θ => by
    have : θ = 0 := Subsingleton.elim _ _
    subst this
    show 1 * (|h| + ‖(0 : Fin 0 → ℝ)‖) ≤ |h * 1 + 0 - 0|
    simp⟩
  line ν _ θ θ' z h hθ _ _ _ := by
    have h0 : 0 ≤ ν := (norm_nonneg θ).trans hθ
    have e1 : U θ (z + h • (1 : ℝ)) - U θ' z - (h • ((1, 1) : V) + 0) = 0 := by
      ext <;> simp [U]
    show D.low (U θ (z + h • (1 : ℝ)) - U θ' z - (h • ((1, 1) : V) + 0)) ≤ _
    rw [e1, map_zero]; positivity

theorem closedHyp : ClosedHyp D U 1 where
  U_cont θ z θ₀ z₀ _ _ _ hz := by
    have e1 : ∀ j, D.low (U (θ j) (z j) - U θ₀ z₀) = |z j - z₀| := fun j => U_norm (z j - z₀)
    simp only [e1]
    simpa using (hz.sub_const z₀).abs
  ball_closed u u₀ R hR h := by
    have h1 : Tendsto (fun j => ‖u j - u₀‖) atTop (𝓝 0) := h
    exact le_of_tendsto' (tendsto_iff_norm_sub_tendsto_zero.2 h1).norm hR

/-- `tube_theorem` applies, with `r = 1` and no rate. -/
theorem tube_example : ∃ ν₀ > 0, ∀ ν ≤ ν₀, 0 ≤ ν →
    LineThin (TubeSet D A U ν fun _ => ν) 1 ∧ IsNowhereDense (TubeSet D A U ν fun _ => ν) ∧
      Shy (TubeSet D A U ν fun _ => ν) := by
  obtain ⟨ν₀, h0, H⟩ := tube_theorem hyp diffHyp symHyp sliceSplit (by norm_num) family closedHyp
  exact ⟨ν₀, h0, fun ν hν _ => H ν hν _ (fun _ => le_rfl) ⟨ν, fun n => by simp⟩⟩

end Spectral.TubeExample

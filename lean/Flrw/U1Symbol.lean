import Flrw.U1Frame

/-! # Power bounds with a Lipschitz bound in space, and linear systems `t ∂ₜ v = 𝒜 v`

Tools for `Flrw/U1Decay.lean` (Lemma U of `feedback/LEAN_U1.md`).

* `Bd S b f`: a family `f h`, `h ∈ ℝ`, with `|f h| ≤ C t^b` and `|f h (t,x') - f h (t,x)| ≤ C t^b Σⱼ |x'ⱼ - xⱼ|` on `S`, `C` independent of `h`.
* `Bd1 a I b f`: `Bd` for `f` and for its difference quotients in the direction `a`, uniformly in the increment `h`. This replaces the
  derivative `∂ₐ f`, so derivatives in `t` and in `x` are not exchanged.
* `Bd1.ode`: solutions of `t ∂ₜ vᵢ = qᵢ vᵢ + Σⱼ Eᵢⱼ vⱼ` with small `E`. `ode_lower`: a lower bound for the first component. -/

open Set Filter Topology Rigidity

namespace Flrw.Gen

/-- `Σⱼ |x'ⱼ - xⱼ|`. -/
def dd (z z' : V 3) : ℝ := ∑ j : Fin 3, |z' j.succ - z j.succ|

theorem dd_nonneg (z z' : V 3) : 0 ≤ dd z z' := Finset.sum_nonneg fun _ _ => abs_nonneg _

/-- Bounds by `C t^b`, with a Lipschitz bound in space, for a family of functions. -/
def Bd (S : Set (V 3)) (b : ℝ) (f : ℝ → V 3 → ℝ) : Prop := ∃ C, 0 ≤ C ∧ ∀ h, ∀ z ∈ S, ∀ z' ∈ S, z' 0 = z 0 →
  |f h z| ≤ C * z 0 ^ b ∧ |f h z' - f h z| ≤ C * z 0 ^ b * dd z z'

namespace Bd

variable {S S' : Set (V 3)} {b b' : ℝ} {f g : ℝ → V 3 → ℝ}

theorem mono (h : Bd S b f) (hS : ∀ z ∈ S, 0 < z 0 ∧ z 0 ≤ 1) (hb : b' ≤ b) : Bd S b' f := by
  obtain ⟨C, hC, H⟩ := h
  refine ⟨C, hC, fun h z hz z' hz' e => ?_⟩
  have h1 := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_ge (hS z hz).1 (hS z hz).2 hb) hC
  exact ⟨(H h z hz z' hz' e).1.trans h1, (H h z hz z' hz' e).2.trans (mul_le_mul_of_nonneg_right h1 (dd_nonneg _ _))⟩

theorem subset (h : Bd S b f) (hS : S' ⊆ S) : Bd S' b f := by
  obtain ⟨C, hC, H⟩ := h
  exact ⟨C, hC, fun h z hz z' hz' e => H h z (hS hz) z' (hS hz') e⟩

theorem congr (h : Bd S b f) (e : ∀ h, ∀ z ∈ S, g h z = f h z) : Bd S b g := by
  obtain ⟨C, hC, H⟩ := h
  exact ⟨C, hC, fun h z hz z' hz' e' => by rw [e h z hz, e h z' hz']; exact H h z hz z' hz' e'⟩

theorem const (c : ℝ) : Bd S 0 fun _ _ => c :=
  ⟨|c|, abs_nonneg _, fun _ z _ z' _ _ => by simp [mul_nonneg (abs_nonneg c) (dd_nonneg z z')]⟩

theorem add (hf : Bd S b f) (hg : Bd S b g) : Bd S b fun h z => f h z + g h z := by
  obtain ⟨C, hC, H⟩ := hf
  obtain ⟨C', hC', H'⟩ := hg
  refine ⟨C + C', add_nonneg hC hC', fun h z hz z' hz' e => ?_⟩
  obtain ⟨h1, h2⟩ := H h z hz z' hz' e
  obtain ⟨h3, h4⟩ := H' h z hz z' hz' e
  constructor
  · rw [add_mul]; exact (abs_add_le _ _).trans (add_le_add h1 h3)
  · rw [add_mul, add_mul, show f h z' + g h z' - (f h z + g h z) = (f h z' - f h z) + (g h z' - g h z) by ring]
    exact (abs_add_le _ _).trans (add_le_add h2 h4)

theorem neg (hf : Bd S b f) : Bd S b fun h z => -f h z := by
  obtain ⟨C, hC, H⟩ := hf
  refine ⟨C, hC, fun h z hz z' hz' e => ?_⟩
  obtain ⟨h1, h2⟩ := H h z hz z' hz' e
  exact ⟨by rwa [abs_neg], by rwa [show -f h z' - -f h z = -(f h z' - f h z) by ring, abs_neg]⟩

theorem sub (hf : Bd S b f) (hg : Bd S b g) : Bd S b fun h z => f h z - g h z := by
  simpa only [sub_eq_add_neg] using hf.add hg.neg

theorem mul (hS : ∀ z ∈ S, 0 < z 0 ∧ z 0 ≤ 1) (hf : Bd S b f) (hg : Bd S b' g) : Bd S (b + b') fun h z => f h z * g h z := by
  obtain ⟨C, hC, H⟩ := hf
  obtain ⟨C', hC', H'⟩ := hg
  refine ⟨2 * (C * C'), by positivity, fun h z hz z' hz' e => ?_⟩
  obtain ⟨h1, h2⟩ := H h z hz z' hz' e
  obtain ⟨h3, h4⟩ := H' h z hz z' hz' e
  have h5 := (H' h z' hz' z hz e.symm).1
  rw [e] at h5
  have p1 := Real.rpow_nonneg (hS z hz).1.le b
  have p2 := Real.rpow_nonneg (hS z hz).1.le b'
  have hD := dd_nonneg z z'
  rw [Real.rpow_add (hS z hz).1]
  have k1 := mul_le_mul h1 h3 (abs_nonneg _) (by positivity)
  have k2 := mul_le_mul h2 h5 (abs_nonneg _) (by positivity)
  have k3 := mul_le_mul h1 h4 (abs_nonneg _) (by positivity)
  have k4 : 0 ≤ C * z 0 ^ b * (C' * z 0 ^ b') := by positivity
  rw [← abs_mul] at k1 k2 k3
  constructor
  · linarith
  · rw [show f h z' * g h z' - f h z * g h z = (f h z' - f h z) * g h z' + f h z * (g h z' - g h z) by ring]
    refine (abs_add_le _ _).trans ?_
    linarith

theorem inv (hS : ∀ z ∈ S, 0 < z 0 ∧ z 0 ≤ 1) (hf : Bd S b f) {c : ℝ} (hc : 0 < c) (hb : b ≤ b')
    (hl : ∀ h, ∀ z ∈ S, c * z 0 ^ b' ≤ |f h z|) : Bd S (b - 2 * b') fun h z => (f h z)⁻¹ := by
  obtain ⟨C, hC, H⟩ := hf
  refine ⟨c⁻¹ + C * (c⁻¹ * c⁻¹), by positivity, fun h z hz z' hz' e => ?_⟩
  obtain ⟨h1, h2⟩ := H h z hz z' hz' e
  have h0 := hS z hz
  have h00 := h0.1
  have p' := Real.rpow_pos_of_pos h0.1 b'
  have p2 := Real.rpow_pos_of_pos h0.1 (b - 2 * b')
  have hD := dd_nonneg z z'
  have k : ∀ y ∈ S, y 0 = z 0 → |(f h y)⁻¹| ≤ c⁻¹ * z 0 ^ (-b') := fun y hy hyz => by
    have := hl h y hy
    rw [hyz] at this
    rw [abs_inv, Real.rpow_neg h0.1.le, ← mul_inv]
    exact inv_anti₀ (by positivity) this
  have ne : ∀ y ∈ S, f h y ≠ 0 := fun y hy h3 => by
    have := hl h y hy
    rw [h3, abs_zero] at this
    exact absurd this (not_le.2 (mul_pos hc (Real.rpow_pos_of_pos (hS y hy).1 _)))
  constructor
  · refine (k z hz rfl).trans ((mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_ge h0.1 h0.2 (show b - 2 * b' ≤ -b' by linarith))
      (by positivity)).trans (mul_le_mul_of_nonneg_right (le_add_of_nonneg_right (by positivity)) p2.le))
  · have e1 : (f h z')⁻¹ - (f h z)⁻¹ = -(f h z' - f h z) * ((f h z')⁻¹ * (f h z)⁻¹) := by
      field_simp [ne z hz, ne z' hz']; ring
    have e2 : z 0 ^ (b - 2 * b') = z 0 ^ b * (z 0 ^ (-b') * z 0 ^ (-b')) := by
      rw [← Real.rpow_add h0.1, ← Real.rpow_add h0.1]; congr 1; ring
    rw [e1, abs_mul, abs_neg, abs_mul]
    have p := Real.rpow_nonneg h0.1.le b
    calc _ ≤ C * z 0 ^ b * dd z z' * (c⁻¹ * z 0 ^ (-b') * (c⁻¹ * z 0 ^ (-b'))) :=
          mul_le_mul h2 (mul_le_mul (k z' hz' e) (k z hz rfl) (abs_nonneg _) (by positivity)) (by positivity) (by positivity)
      _ = C * (c⁻¹ * c⁻¹) * z 0 ^ (b - 2 * b') * dd z z' := by rw [e2]; ring
      _ ≤ _ := by
        have : 0 ≤ c⁻¹ * z 0 ^ (b - 2 * b') * dd z z' := by positivity
        linarith

/-- Composition with a map that preserves `t` and is Lipschitz in space. -/
theorem comp (hf : Bd S b f) {Ψ : V 3 → V 3} {L : ℝ} (hL : 0 ≤ L) (h1 : ∀ z ∈ S', Ψ z ∈ S ∧ Ψ z 0 = z 0)
    (h2 : ∀ z ∈ S', ∀ z' ∈ S', dd (Ψ z) (Ψ z') ≤ L * dd z z') (hS : ∀ z ∈ S', 0 < z 0 ∧ z 0 ≤ 1) : Bd S' b fun h z => f h (Ψ z) := by
  obtain ⟨C, hC, H⟩ := hf
  refine ⟨C * (1 + L), by positivity, fun h z hz z' hz' e => ?_⟩
  obtain ⟨h3, h4⟩ := H h _ (h1 z hz).1 _ (h1 z' hz').1 (by rw [(h1 z hz).2, (h1 z' hz').2, e])
  rw [(h1 z hz).2] at h3 h4
  have p := Real.rpow_nonneg (hS z hz).1.le b
  have hD := dd_nonneg z z'
  constructor
  · refine h3.trans (mul_le_mul_of_nonneg_right (le_mul_of_one_le_right hC (by linarith)) p)
  · refine h4.trans ((mul_le_mul_of_nonneg_left (h2 z hz z' hz') (mul_nonneg hC p)).trans ?_)
    have : 0 ≤ C * z 0 ^ b * dd z z' := by positivity
    nlinarith

end Bd

/-! ## Difference quotients -/

/-- Shift by `h` in the direction `a`. -/
def shf (a : Fin 3) (h : ℝ) (z : V 3) : V 3 := z + Pi.single a.succ h

@[simp] theorem shf_zero (a : Fin 3) (h : ℝ) (z : V 3) : shf a h z 0 = z 0 := by simp [shf]

theorem dd_shf (a : Fin 3) (h : ℝ) (z z' : V 3) : dd (shf a h z) (shf a h z') = dd z z' := by
  simp only [dd, shf, Pi.add_apply]; exact Finset.sum_congr rfl fun j _ => by congr 1; ring

theorem shf_vc (a : Fin 3) (h t : ℝ) (x : Fin 3 → ℝ) : shf a h (vc t x) = vc t (x + Pi.single a h) := by
  ext i; refine Fin.cases ?_ (fun j => ?_) i
  · simp [shf]
  · simp [shf, Pi.single_apply, Fin.succ_inj]

/-- Difference quotient in the direction `a`. It is `0` for `h = 0`. -/
noncomputable def Dq (a : Fin 3) (f : V 3 → ℝ) (h : ℝ) (z : V 3) : ℝ := (f (shf a h z) - f z) / h

/-- `Bd` for `f` and its difference quotients in the direction `a`, on the times `I`. -/
def Bd1 (a : Fin 3) (I : Set ℝ) (b : ℝ) (f : V 3 → ℝ) : Prop := Bd (tslab 3 I) b (fun _ => f) ∧ Bd (tslab 3 I) b (Dq a f)

theorem tslab_unit {I : Set ℝ} (hI : I ⊆ Ioc 0 1) : ∀ z ∈ tslab 3 I, 0 < z 0 ∧ z 0 ≤ 1 := fun _ hz => hI hz

theorem Bd.shift {a : Fin 3} {I : Set ℝ} {b : ℝ} {f : V 3 → ℝ} (hf : Bd (tslab 3 I) b fun _ => f) :
    Bd (tslab 3 I) b fun h z => f (shf a h z) := by
  obtain ⟨C, hC, H⟩ := hf
  refine ⟨C, hC, fun h z hz z' hz' e => ?_⟩
  have h1 : ∀ y ∈ tslab 3 I, shf a h y ∈ tslab 3 I := fun y hy => by change shf a h y 0 ∈ I; rw [shf_zero]; exact hy
  have := H 0 _ (h1 z hz) _ (h1 z' hz') (by simpa using e)
  rwa [shf_zero, dd_shf] at this

namespace Bd1

variable {a : Fin 3} {I I' : Set ℝ} {b b' : ℝ} {f g : V 3 → ℝ}

theorem mono (h : Bd1 a I b f) (hI : I ⊆ Ioc 0 1) (hb : b' ≤ b) : Bd1 a I b' f := ⟨h.1.mono (tslab_unit hI) hb, h.2.mono (tslab_unit hI) hb⟩

theorem subset (h : Bd1 a I b f) (hI : I' ⊆ I) : Bd1 a I' b f := ⟨h.1.subset fun _ hz => hI hz, h.2.subset fun _ hz => hI hz⟩

theorem congr (h : Bd1 a I b f) (e : ∀ z ∈ tslab 3 I, g z = f z) : Bd1 a I b g := by
  refine ⟨h.1.congr fun _ => e, h.2.congr fun h z hz => ?_⟩
  rw [Dq, Dq, e z hz, e (shf a h z) (by change shf a h z 0 ∈ I; rw [shf_zero]; exact hz)]

theorem const (c : ℝ) : Bd1 a I 0 fun _ => c := ⟨Bd.const c, (Bd.const 0).congr fun _ _ _ => by simp [Dq]⟩

theorem add (hf : Bd1 a I b f) (hg : Bd1 a I b g) : Bd1 a I b fun z => f z + g z :=
  ⟨hf.1.add hg.1, (hf.2.add hg.2).congr fun h z _ => by simp only [Dq]; ring⟩

theorem neg (hf : Bd1 a I b f) : Bd1 a I b fun z => -f z :=
  ⟨hf.1.neg, hf.2.neg.congr fun h z _ => by simp only [Dq]; ring⟩

theorem sub (hf : Bd1 a I b f) (hg : Bd1 a I b g) : Bd1 a I b fun z => f z - g z := by
  simpa only [sub_eq_add_neg] using hf.add hg.neg

theorem Dq_mul (h : ℝ) (z : V 3) : Dq a (fun z => f z * g z) h z = Dq a f h z * g (shf a h z) + f z * Dq a g h z := by
  simp only [Dq]; ring

theorem mul (hI : I ⊆ Ioc 0 1) (hf : Bd1 a I b f) (hg : Bd1 a I b' g) : Bd1 a I (b + b') fun z => f z * g z := by
  have hS := tslab_unit hI
  exact ⟨hf.1.mul hS hg.1, ((hf.2.mul hS hg.1.shift).add (hf.1.mul hS hg.2)).congr fun h z _ => Dq_mul h z⟩

theorem inv (hI : I ⊆ Ioc 0 1) (hf : Bd1 a I b f) {c : ℝ} (hc : 0 < c) (hb : b ≤ b') (hl : ∀ z ∈ tslab 3 I, c * z 0 ^ b' ≤ |f z|) :
    Bd1 a I (3 * b - 4 * b') fun z => (f z)⁻¹ := by
  have hS := tslab_unit hI
  have h1 := hf.1.inv hS hc hb fun _ => hl
  have h2 := ((hf.2.mul hS h1).mul hS (Bd.shift (a := a) h1)).neg
  refine ⟨h1.mono hS (by linarith), (h2.mono hS (by linarith)).congr fun h z hz => ?_⟩
  have ne : ∀ y ∈ tslab 3 I, f y ≠ 0 := fun y hy h3 => by
    have := hl y hy
    rw [h3, abs_zero] at this
    exact absurd this (not_le.2 (mul_pos hc (Real.rpow_pos_of_pos (hS y hy).1 _)))
  have n1 := ne z hz
  have n2 := ne (shf a h z) (by change shf a h z 0 ∈ I; rw [shf_zero]; exact hz)
  simp only [Dq]
  have : (f (shf a h z))⁻¹ - (f z)⁻¹ = -((f (shf a h z) - f z) * (f z)⁻¹ * (f (shf a h z))⁻¹) := by field_simp; ring
  rw [this]; ring

end Bd1

/-! ## Ordinary differential equations -/

/-- A function with nonnegative derivative on `(0,1]`. -/
theorem mono_pow {F F' : ℝ → ℝ} (hF : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt F (F' t) (Ioc 0 1) t) (h : ∀ t ∈ Ioo (0 : ℝ) 1, 0 ≤ F' t) :
    MonotoneOn F (Ioc 0 1) := by
  refine monotoneOn_of_hasDerivWithinAt_nonneg (convex_Ioc 0 1) (f' := F') (fun t ht => (hF t ht).continuousWithinAt) (fun t ht => ?_) fun t ht => ?_
  · rw [interior_Ioc] at ht ⊢; exact (hF t (Ioo_subset_Ioc_self ht)).mono Ioo_subset_Ioc_self
  · rw [interior_Ioc] at ht; exact h t ht

/-- **Upper bound.** `t vᵢ' = gᵢ`, where `gᵢ` differs from `qᵢ vᵢ` by a small multiple of `v` and by a term `O(t^a)`. -/
theorem ode_upper {v₁ v₂ g₁ g₂ : ℝ → ℝ} {q₁ q₂ η B a b ε V : ℝ} (hε : 0 < ε) (hη : 0 ≤ η) (hB : 0 ≤ B) (hV : 0 ≤ V)
    (h₁ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt v₁ (g₁ t / t) (Ioc 0 1) t) (h₂ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt v₂ (g₂ t / t) (Ioc 0 1) t)
    (k₁ : ∀ t ∈ Ioc (0 : ℝ) 1, |g₁ t - q₁ * v₁ t| ≤ η * (|v₁ t| + |v₂ t|) + B * t ^ a)
    (k₂ : ∀ t ∈ Ioc (0 : ℝ) 1, |g₂ t - q₂ * v₂ t| ≤ η * (|v₁ t| + |v₂ t|) + B * t ^ a)
    (b₁ : b + 2 * η + ε ≤ q₁) (b₂ : b + 2 * η + ε ≤ q₂) (ba : b + ε ≤ a) (i₁ : |v₁ 1| ≤ V) (i₂ : |v₂ 1| ≤ V) {t : ℝ} (ht : t ∈ Ioc (0 : ℝ) 1) :
    |v₁ t| ≤ (2 + 1 / ε) * (V + B) * t ^ b ∧ |v₂ t| ≤ (2 + 1 / ε) * (V + B) * t ^ b := by
  let F : ℝ → ℝ := fun s => s ^ (-(2 * b)) * (v₁ s ^ 2 + v₂ s ^ 2) + B ^ 2 / ε ^ 2 * s ^ (2 * ε)
  let F' : ℝ → ℝ := fun s => (-(2 * b) * s ^ (-(2 * b) - 1) * (v₁ s ^ 2 + v₂ s ^ 2) +
    s ^ (-(2 * b)) * (2 * v₁ s ^ 1 * (g₁ s / s) + 2 * v₂ s ^ 1 * (g₂ s / s))) + B ^ 2 / ε ^ 2 * (2 * ε * s ^ (2 * ε - 1))
  have hF : ∀ s ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt F (F' s) (Ioc 0 1) s := fun s hs => by
    have p1 := (Real.hasDerivAt_rpow_const (p := -(2 * b)) (Or.inl hs.1.ne')).hasDerivWithinAt (s := Ioc (0 : ℝ) 1)
    have p2 := (Real.hasDerivAt_rpow_const (p := 2 * ε) (Or.inl hs.1.ne')).hasDerivWithinAt (s := Ioc (0 : ℝ) 1)
    have := (p1.mul (((h₁ s hs).pow 2).add ((h₂ s hs).pow 2))).add (p2.const_mul (B ^ 2 / ε ^ 2))
    exact this.congr_deriv (by simp only [F', Pi.add_apply, Pi.pow_apply]; norm_num)
  have hpos : ∀ s ∈ Ioo (0 : ℝ) 1, 0 ≤ F' s := fun s hs => by
    have hs' := Ioo_subset_Ioc_self hs
    have e1 : s ^ (-(2 * b) - 1) = s ^ (-(2 * b)) / s := Real.rpow_sub_one hs.1.ne' _
    have e2 : s ^ (2 * ε - 1) = s ^ (2 * ε) / s := Real.rpow_sub_one hs.1.ne' _
    have p := Real.rpow_pos_of_pos hs.1 (-(2 * b))
    have e3 : F' s = (s ^ (-(2 * b)) * (2 * v₁ s * g₁ s + 2 * v₂ s * g₂ s - 2 * b * (v₁ s ^ 2 + v₂ s ^ 2)) + 2 * B ^ 2 / ε * s ^ (2 * ε)) / s := by
      simp only [F', e1, e2]; field_simp; ring
    rw [e3]
    refine div_nonneg ?_ hs.1.le
    set A := B * s ^ a with hA
    have hA0 : 0 ≤ A := mul_nonneg hB (Real.rpow_nonneg hs.1.le _)
    have m1 : v₁ s * (g₁ s - q₁ * v₁ s) ≥ -(|v₁ s| * (η * (|v₁ s| + |v₂ s|) + A)) := by
      have := mul_le_mul_of_nonneg_left (k₁ s hs') (abs_nonneg (v₁ s))
      rw [← abs_mul] at this; exact neg_le.1 ((neg_le_abs _).trans this)
    have m2 : v₂ s * (g₂ s - q₂ * v₂ s) ≥ -(|v₂ s| * (η * (|v₁ s| + |v₂ s|) + A)) := by
      have := mul_le_mul_of_nonneg_left (k₂ s hs') (abs_nonneg (v₂ s))
      rw [← abs_mul] at this; exact neg_le.1 ((neg_le_abs _).trans this)
    set x := |v₁ s| with hx
    set y := |v₂ s| with hy
    have ex : v₁ s ^ 2 = x ^ 2 := (sq_abs _).symm
    have ey : v₂ s ^ 2 = y ^ 2 := (sq_abs _).symm
    have hxy : (x + y) ^ 2 ≤ 2 * (x ^ 2 + y ^ 2) := by nlinarith [sq_nonneg (x - y)]
    have m3 : 2 * (x + y) * A ≤ ε / 2 * (x + y) ^ 2 + 2 / ε * A ^ 2 := by
      have : 0 ≤ (ε / 2) * ((x + y) - 2 / ε * A) ^ 2 := by positivity
      have e4 : (ε / 2) * ((x + y) - 2 / ε * A) ^ 2 = ε / 2 * (x + y) ^ 2 - 2 * (x + y) * A + 2 / ε * A ^ 2 := by field_simp; ring
      linarith
    have m4 : (b + 2 * η + ε) * x ^ 2 ≤ q₁ * x ^ 2 := mul_le_mul_of_nonneg_right b₁ (sq_nonneg _)
    have m5 : (b + 2 * η + ε) * y ^ 2 ≤ q₂ * y ^ 2 := mul_le_mul_of_nonneg_right b₂ (sq_nonneg _)
    have m6 := mul_le_mul_of_nonneg_left hxy hη
    have m7 := mul_le_mul_of_nonneg_left hxy hε.le
    have m8 : -(2 / ε * A ^ 2) ≤ 2 * v₁ s * g₁ s + 2 * v₂ s * g₂ s - 2 * b * (v₁ s ^ 2 + v₂ s ^ 2) := by
      have e5 : 2 * v₁ s * g₁ s + 2 * v₂ s * g₂ s = 2 * (v₁ s * (g₁ s - q₁ * v₁ s)) + 2 * (v₂ s * (g₂ s - q₂ * v₂ s)) + 2 * (q₁ * x ^ 2) + 2 * (q₂ * y ^ 2) := by
        rw [← ex, ← ey]; ring
      rw [e5, ex, ey]
      have := mul_nonneg hε.le (add_nonneg (sq_nonneg x) (sq_nonneg y))
      linarith
    have m9 : s ^ (-(2 * b)) * A ^ 2 ≤ B ^ 2 * s ^ (2 * ε) := by
      have e6 : s ^ (-(2 * b)) * A ^ 2 = B ^ 2 * s ^ (2 * a - 2 * b) := by
        rw [hA, mul_pow, ← Real.rpow_natCast (s ^ a) 2, ← Real.rpow_mul hs.1.le, show 2 * a - 2 * b = -(2 * b) + a * (2 : ℕ) by push_cast; ring,
          Real.rpow_add hs.1]; ring
      rw [e6]
      exact mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_ge hs.1 hs.2.le (by linarith)) (sq_nonneg _)
    have m10 := mul_le_mul_of_nonneg_left m8 p.le
    have m11 := mul_le_mul_of_nonneg_left m9 (show 0 ≤ 2 / ε by positivity)
    have e7 : 2 * B ^ 2 / ε * s ^ (2 * ε) = 2 / ε * (B ^ 2 * s ^ (2 * ε)) := by ring
    rw [e7]
    linarith
  have h1 := mono_pow hF hpos ht (right_mem_Ioc.2 one_pos) ht.2
  simp only [F, Real.one_rpow, one_mul, mul_one] at h1
  have p := Real.rpow_pos_of_pos ht.1 (-(2 * b))
  have pb := Real.rpow_pos_of_pos ht.1 b
  have h2 : v₁ t ^ 2 + v₂ t ^ 2 ≤ ((2 + 1 / ε) * (V + B) * t ^ b) ^ 2 := by
    have e1 : t ^ (-(2 * b)) * (t ^ b) ^ 2 = 1 := by
      rw [← Real.rpow_natCast (t ^ b) 2, ← Real.rpow_mul ht.1.le, ← Real.rpow_add ht.1, show -(2 * b) + b * (2 : ℕ) = 0 by push_cast; ring, Real.rpow_zero]
    refine le_of_mul_le_mul_left ?_ p
    have e2 : t ^ (-(2 * b)) * ((2 + 1 / ε) * (V + B) * t ^ b) ^ 2 = ((2 + 1 / ε) * (V + B)) ^ 2 := by
      rw [mul_pow, mul_left_comm, e1, mul_one]
    rw [e2]
    have h3 : 0 ≤ B ^ 2 / ε ^ 2 * t ^ (2 * ε) := mul_nonneg (by positivity) (Real.rpow_nonneg ht.1.le _)
    have h4 : v₁ 1 ^ 2 ≤ V ^ 2 := sq_le_sq' (abs_le.1 i₁).1 (abs_le.1 i₁).2
    have h5 : v₂ 1 ^ 2 ≤ V ^ 2 := sq_le_sq' (abs_le.1 i₂).1 (abs_le.1 i₂).2
    have h6 : 2 * V ^ 2 + B ^ 2 / ε ^ 2 ≤ ((2 + 1 / ε) * (V + B)) ^ 2 := by
      have h7 : 0 ≤ 1 / ε := by positivity
      have e3 : B ^ 2 / ε ^ 2 = (1 / ε * B) ^ 2 := by ring
      have h8 : 2 * V + 1 / ε * B ≤ (2 + 1 / ε) * (V + B) := by nlinarith [mul_nonneg h7 hV]
      have h9 := pow_le_pow_left₀ (by positivity) h8 2
      rw [e3]
      nlinarith [mul_nonneg hV (mul_nonneg h7 hB), sq_nonneg V]
    linarith
  have h3 : 0 ≤ (2 + 1 / ε) * (V + B) * t ^ b := by positivity
  exact ⟨abs_le_of_sq_le_sq (by nlinarith [sq_nonneg (v₂ t)]) h3, abs_le_of_sq_le_sq (by nlinarith [sq_nonneg (v₁ t)]) h3⟩

/-- **Lower bound** for the component with the smaller exponent: `v₁² - v₂²` grows at least like `t^{2(q₁+δ)}`. -/
theorem ode_lower {v₁ v₂ g₁ g₂ : ℝ → ℝ} {q₁ q₂ η δ : ℝ} (hδ : 2 * η ≤ δ) (hη : 0 ≤ η) (hq : q₁ + δ + 2 * η ≤ q₂)
    (h₁ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt v₁ (g₁ t / t) (Ioc 0 1) t) (h₂ : ∀ t ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt v₂ (g₂ t / t) (Ioc 0 1) t)
    (k₁ : ∀ t ∈ Ioc (0 : ℝ) 1, |g₁ t - q₁ * v₁ t| ≤ η * (|v₁ t| + |v₂ t|)) (k₂ : ∀ t ∈ Ioc (0 : ℝ) 1, |g₂ t - q₂ * v₂ t| ≤ η * (|v₁ t| + |v₂ t|))
    {c : ℝ} (i : c ^ 2 ≤ v₁ 1 ^ 2 - v₂ 1 ^ 2) {t : ℝ} (ht : t ∈ Ioc (0 : ℝ) 1) : c * t ^ (q₁ + δ) ≤ |v₁ t| := by
  set b := q₁ + δ with hb
  let F : ℝ → ℝ := fun s => -(s ^ (-(2 * b)) * (v₁ s ^ 2 - v₂ s ^ 2))
  let F' : ℝ → ℝ := fun s => -(-(2 * b) * s ^ (-(2 * b) - 1) * (v₁ s ^ 2 - v₂ s ^ 2) +
    s ^ (-(2 * b)) * (2 * v₁ s ^ 1 * (g₁ s / s) - 2 * v₂ s ^ 1 * (g₂ s / s)))
  have hF : ∀ s ∈ Ioc (0 : ℝ) 1, HasDerivWithinAt F (F' s) (Ioc 0 1) s := fun s hs => by
    have p1 := (Real.hasDerivAt_rpow_const (p := -(2 * b)) (Or.inl hs.1.ne')).hasDerivWithinAt (s := Ioc (0 : ℝ) 1)
    have := (p1.mul (((h₁ s hs).pow 2).sub ((h₂ s hs).pow 2))).neg
    exact this.congr_deriv (by simp only [F', Pi.sub_apply, Pi.pow_apply]; norm_num)
  have hpos : ∀ s ∈ Ioo (0 : ℝ) 1, 0 ≤ F' s := fun s hs => by
    have hs' := Ioo_subset_Ioc_self hs
    have e1 : s ^ (-(2 * b) - 1) = s ^ (-(2 * b)) / s := Real.rpow_sub_one hs.1.ne' _
    have p := Real.rpow_pos_of_pos hs.1 (-(2 * b))
    have e3 : F' s = s ^ (-(2 * b)) * (2 * b * (v₁ s ^ 2 - v₂ s ^ 2) - 2 * v₁ s * g₁ s + 2 * v₂ s * g₂ s) / s := by
      simp only [F', e1]; field_simp; ring
    rw [e3]
    refine div_nonneg (mul_nonneg p.le ?_) hs.1.le
    have m1 : v₁ s * (g₁ s - q₁ * v₁ s) ≤ |v₁ s| * (η * (|v₁ s| + |v₂ s|)) := by
      have := mul_le_mul_of_nonneg_left (k₁ s hs') (abs_nonneg (v₁ s))
      rw [← abs_mul] at this; exact (le_abs_self _).trans this
    have m2 : v₂ s * (g₂ s - q₂ * v₂ s) ≥ -(|v₂ s| * (η * (|v₁ s| + |v₂ s|))) := by
      have := mul_le_mul_of_nonneg_left (k₂ s hs') (abs_nonneg (v₂ s))
      rw [← abs_mul] at this; exact neg_le.1 ((neg_le_abs _).trans this)
    set x := |v₁ s| with hx
    set y := |v₂ s| with hy
    have ex : v₁ s ^ 2 = x ^ 2 := (sq_abs _).symm
    have ey : v₂ s ^ 2 = y ^ 2 := (sq_abs _).symm
    have hxy : (x + y) ^ 2 ≤ 2 * (x ^ 2 + y ^ 2) := by nlinarith [sq_nonneg (x - y)]
    have m6 := mul_le_mul_of_nonneg_left hxy hη
    have m7 : (b + 2 * η) * y ^ 2 ≤ q₂ * y ^ 2 := mul_le_mul_of_nonneg_right hq (sq_nonneg _)
    have m8 : (2 * η) * x ^ 2 ≤ δ * x ^ 2 := mul_le_mul_of_nonneg_right hδ (sq_nonneg _)
    have e5 : 2 * b * (v₁ s ^ 2 - v₂ s ^ 2) - 2 * v₁ s * g₁ s + 2 * v₂ s * g₂ s =
        2 * (δ * x ^ 2) - 2 * b * y ^ 2 - 2 * (v₁ s * (g₁ s - q₁ * v₁ s)) + 2 * (v₂ s * (g₂ s - q₂ * v₂ s)) + 2 * (q₂ * y ^ 2) := by
      rw [← ex, ← ey, hb]; ring
    rw [e5]
    linarith
  have h1 := mono_pow hF hpos ht (right_mem_Ioc.2 one_pos) ht.2
  simp only [F, Real.one_rpow, one_mul] at h1
  have p := Real.rpow_pos_of_pos ht.1 (-(2 * b))
  have e1 : t ^ (-(2 * b)) * (t ^ b) ^ 2 = 1 := by
    rw [← Real.rpow_natCast (t ^ b) 2, ← Real.rpow_mul ht.1.le, ← Real.rpow_add ht.1, show -(2 * b) + b * (2 : ℕ) = 0 by push_cast; ring, Real.rpow_zero]
  have h2 : (c * t ^ b) ^ 2 ≤ v₁ t ^ 2 := by
    refine le_of_mul_le_mul_left ?_ p
    rw [mul_pow, mul_left_comm, e1, mul_one]
    nlinarith [mul_nonneg p.le (sq_nonneg (v₂ t))]
  exact (le_abs_self _).trans (sq_le_sq.1 h2)

end Flrw.Gen

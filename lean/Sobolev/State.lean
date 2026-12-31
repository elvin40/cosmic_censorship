import Sobolev.EnergyTime

/-! # States `(U, ∂_t U)`, and estimates for the quasilinear operator

`St d E a b = H^a × H^b` with the Hilbert norm. `J` is the inclusion between two levels.
`top g β w = ∑ g_ij ∂_i ∂_j w₁ + ∑ β_i ∂_i w₂`, `low a b e w = ∑ a_i ∂_i w₁ + b w₂ + e w₁`. -/

namespace Sobolev
open H Set

variable {d : Type*} [Fintype d] {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  {a b a' b' r κ : ℝ}

/-- `H^s` as a real Hilbert space, with the pairing `Re ⟪u, v⟫`. So `St d E a b` is one, too. -/
noncomputable instance {s : ℝ} : InnerProductSpace ℝ (H d E s) := InnerProductSpace.complexToReal

/-- `H^a × H^b`. -/
abbrev St (d E : Type*) [Fintype d] [NormedAddCommGroup E] [InnerProductSpace ℂ E] (a b : ℝ) : Type _ :=
  WithLp 2 (H d E a × H d E b)

/-- The inclusion `H^a × H^b ⊂ H^{a'} × H^{b'}`. -/
noncomputable def J (ha : a' ≤ a) (hb : b' ≤ b) : St d E a b →L[ℝ] St d E a' b' :=
  LinearMap.mkContinuous
    { toFun := fun x => WithLp.toLp 2 (emb ha x.fst, emb hb x.snd)
      map_add' := fun x y => by simp only [WithLp.add_fst, WithLp.add_snd, map_add]; rfl
      map_smul' := fun c x => by
        simp only [WithLp.smul_fst, WithLp.smul_snd, RingHom.id_apply]
        rw [← Complex.coe_smul c x.fst, ← Complex.coe_smul c x.snd, map_smul, map_smul]; rfl } 1 fun x => by
    rw [one_mul]
    refine (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).1 ?_
    rw [WithLp.prod_norm_sq_eq_of_L2, WithLp.prod_norm_sq_eq_of_L2]
    exact add_le_add (pow_le_pow_left₀ (norm_nonneg _) (norm_emb_le ha _) 2)
      (pow_le_pow_left₀ (norm_nonneg _) (norm_emb_le hb _) 2)

@[simp] lemma J_fst (ha : a' ≤ a) (hb : b' ≤ b) (x : St d E a b) : (J ha hb x).fst = emb ha x.fst := rfl
@[simp] lemma J_snd (ha : a' ≤ a) (hb : b' ≤ b) (x : St d E a b) : (J ha hb x).snd = emb hb x.snd := rfl

lemma norm_J_sq (ha : a' ≤ a) (hb : b' ≤ b) (x : St d E a b) :
    ‖J ha hb x‖ ^ 2 = ‖emb ha x.fst‖ ^ 2 + ‖emb hb x.snd‖ ^ 2 := WithLp.prod_norm_sq_eq_of_L2 _

lemma norm_J_le (ha : a' ≤ a) (hb : b' ≤ b) (x : St d E a b) : ‖J ha hb x‖ ≤ ‖x‖ := by
  refine (sq_le_sq₀ (norm_nonneg _) (norm_nonneg _)).1 ?_
  rw [norm_J_sq, WithLp.prod_norm_sq_eq_of_L2]
  exact add_le_add (pow_le_pow_left₀ (norm_nonneg _) (norm_emb_le ha _) 2)
    (pow_le_pow_left₀ (norm_nonneg _) (norm_emb_le hb _) 2)

/-- Rellich's theorem for states. -/
theorem J_compact [FiniteDimensional ℂ E] (ha : a' < a) (hb : b' < b) :
    IsCompactOperator (J ha.le hb.le : St d E a b →L[ℝ] St d E a' b') := by
  obtain ⟨K₁, hK₁, h1⟩ := emb_compact (E := E) (d := d) ha
  obtain ⟨K₂, hK₂, h2⟩ := emb_compact (E := E) (d := d) hb
  refine ⟨WithLp.toLp 2 '' (K₁ ×ˢ K₂), (hK₁.prod hK₂).image (WithLp.prod_continuous_toLp 2 _ _), ?_⟩
  have c1 : ContinuousAt (fun x : St d E a b => x.fst) 0 := (WithLp.continuous_fst 2 _ _).continuousAt
  have c2 : ContinuousAt (fun x : St d E a b => x.snd) 0 := (WithLp.continuous_snd 2 _ _).continuousAt
  filter_upwards [c1.preimage_mem_nhds h1, c2.preimage_mem_nhds h2] with x hx hy
  exact ⟨(emb ha.le x.fst, emb hb.le x.snd), ⟨hx, hy⟩, rfl⟩

lemma J_injective (ha : a' ≤ a) (hb : b' ≤ b) :
    Function.Injective (J ha hb : St d E a b → St d E a' b') := fun x y h => by
  have h1 := emb_injective ha (congrArg WithLp.fst h)
  have h2 := emb_injective hb (congrArg WithLp.snd h)
  exact WithLp.ofLp_injective 2 (Prod.ext h1 h2)

variable [CompleteSpace E]

/-- Matrix times vector. -/
noncomputable abbrev matM (E : Type*) [NormedAddCommGroup E] [NormedSpace ℂ E] :
    (E →L[ℂ] E) →L[ℂ] E →L[ℂ] E := ContinuousLinearMap.id ℂ _

/-- The conditions on the level: `κ = k - 2`, `κ ≥ 2`, `κ > d/2`. For `d = 3` this is `k ≥ 4`. -/
structure Lev (d : Type*) [Fintype d] (κ : ℝ) : Prop where
  two_le : 2 ≤ κ
  gt : (Fintype.card d : ℝ) < 2 * κ

variable (h : Lev d κ)
include h

lemma Lev.pa (hr : 0 ≤ r) (hrκ : r ≤ κ) : PA d κ r r := ⟨hr, hrκ, le_rfl, by linarith [h.gt]⟩
lemma Lev.pa1 (hr : 0 ≤ r) (hrκ : r ≤ κ + 1) : PA d (κ + 1) r r := ⟨hr, hrκ, le_rfl, by linarith [h.gt]⟩
lemma Lev.ca (hr : 1 ≤ r) (hrκ : r ≤ κ) : CA d (κ + 1) r := ⟨hr, by linarith, by linarith [h.gt]⟩

/-- The top-order part of the operator. -/
noncomputable def top (g : d → d → H d ℂ (κ + 1)) (β : d → H d ℂ (κ + 1))
    (x : St d E (κ + 2) (κ + 1)) : H d E κ :=
  ∑ i, ∑ j, sm (h.pa1 (by linarith [h.two_le]) (by linarith)) (g i j)
      (D i le_rfl (D j (by linarith) x.fst : H d E (κ + 1)))
    + ∑ i, sm (h.pa1 (by linarith [h.two_le]) (by linarith)) (β i) (D i le_rfl x.snd)

/-- The lower-order part of the operator. -/
noncomputable def low (a : d → H d (E →L[ℂ] E) κ) (b e : H d (E →L[ℂ] E) κ)
    (x : St d E (κ + 2) (κ + 1)) : H d E κ :=
  ∑ i, mul (matM E) (h.pa (by linarith [h.two_le]) le_rfl) (a i) (D i (by linarith) x.fst)
    + mul (matM E) (h.pa (by linarith [h.two_le]) le_rfl) b (emb (by linarith) x.snd)
    + mul (matM E) (h.pa (by linarith [h.two_le]) le_rfl) e (emb (by linarith) x.fst)

lemma top_add (g β) (x y : St d E (κ + 2) (κ + 1)) : top h g β (x + y) = top h g β x + top h g β y := by
  simp only [top, WithLp.add_fst, WithLp.add_snd, map_add, Finset.sum_add_distrib]; abel
lemma low_add (a b e) (x y : St d E (κ + 2) (κ + 1)) :
    low h a b e (x + y) = low h a b e x + low h a b e y := by
  simp only [low, WithLp.add_fst, WithLp.add_snd, map_add, Finset.sum_add_distrib]; abel
lemma top_sub (g g' β β') (x : St d E (κ + 2) (κ + 1)) :
    top h g β x - top h g' β' x = top h (fun i j => g i j - g' i j) (fun i => β i - β' i) x := by
  simp only [top, map_sub, _root_.sub_apply, Finset.sum_sub_distrib]; abel
lemma low_sub (a a' b b' e e') (x : St d E (κ + 2) (κ + 1)) :
    low h a b e x - low h a' b' e' x = low h (fun i => a i - a' i) (b - b') (e - e') x := by
  simp only [low, map_sub, _root_.sub_apply, Finset.sum_sub_distrib]; abel

/-- Constant for `top` and `low` at level `r`. -/
noncomputable def TC (d : Type*) [Fintype d] (κ r : ℝ) : ℝ :=
  (Fintype.card d + 1) ^ 2 * (2 * Real.pi) ^ 2 * (PC d (κ + 1) r r + PC d κ r r)

omit h in
lemma TC_nonneg : 0 ≤ TC d κ r := by
  have := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := r) (s₀ := r)
  have := PC_nonneg (d := d) (s₁ := κ) (s₂ := r) (s₀ := r)
  have := Real.pi_pos
  rw [TC]; positivity

/-- `‖top g β w‖_r ≤ C δ (‖w₁‖_{r+2} + ‖w₂‖_{r+1})` if the coefficients are at most `δ` in `H^{κ+1}`. -/
theorem top_le (hr : 0 ≤ r) (hrκ : r ≤ κ) {g : d → d → H d ℂ (κ + 1)} {β : d → H d ℂ (κ + 1)} {δ : ℝ}
    (hδ : 0 ≤ δ) (hg : ∀ i j, ‖g i j‖ ≤ δ) (hβ : ∀ i, ‖β i‖ ≤ δ) (x : St d E (κ + 2) (κ + 1)) :
    ‖(emb hrκ (top h g β x) : H d E r)‖ ≤ TC d κ r * δ *
      (‖(emb (by linarith) x.fst : H d E (r + 2))‖ + ‖(emb (by linarith) x.snd : H d E (r + 1))‖) := by
  have hP := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := r) (s₀ := r)
  have hP' := PC_nonneg (d := d) (s₁ := κ) (s₂ := r) (s₀ := r)
  have hpi := Real.pi_gt_three
  have h1 := h.pa1 (r := r) hr (by linarith)
  set A := ‖(emb (by linarith) x.fst : H d E (r + 2))‖ with hA
  set B := ‖(emb (by linarith) x.snd : H d E (r + 1))‖ with hB
  have hA0 : 0 ≤ A := norm_nonneg _
  have hB0 : 0 ≤ B := norm_nonneg _
  have e : (emb hrκ (top h g β x) : H d E r) = ∑ i, ∑ j, sm h1 (g i j)
      (D i le_rfl (D j (by linarith) (emb (by linarith) x.fst : H d E (r + 2)) : H d E (r + 1)))
      + ∑ i, sm h1 (β i) (D i le_rfl (emb (by linarith) x.snd : H d E (r + 1))) := by
    simp only [top, map_add, map_sum]
    congr 1
    · refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [emb_sm _ h1]; congr 1; ext n; simp
    · refine Finset.sum_congr rfl fun i _ => ?_
      rw [emb_sm _ h1]; congr 1; ext n; simp
  have b1 : ∀ i j, ‖sm h1 (g i j)
      (D i le_rfl (D j (by linarith) (emb (by linarith) x.fst : H d E (r + 2)) : H d E (r + 1)))‖
      ≤ PC d (κ + 1) r r * δ * ((2 * Real.pi) ^ 2 * A) := fun i j => by
    refine (norm_sm_le h1 _ _).trans ?_
    have h2 := norm_D_le i (t := r) le_rfl
      (D j (by linarith) (emb (by linarith) x.fst : H d E (r + 2)) : H d E (r + 1))
    have h3 := norm_D_le j (t := r + 1) (by linarith) (emb (by linarith) x.fst : H d E (r + 2))
    refine mul_le_mul (by gcongr; exact hg i j) (h2.trans ?_) (norm_nonneg _) (by positivity)
    rw [sq, mul_assoc (2 * Real.pi) (2 * Real.pi)]
    exact mul_le_mul_of_nonneg_left h3 (by positivity)
  have b2 : ∀ i, ‖sm h1 (β i) (D i le_rfl (emb (by linarith) x.snd : H d E (r + 1)))‖
      ≤ PC d (κ + 1) r r * δ * (2 * Real.pi * B) := fun i => by
    refine (norm_sm_le h1 _ _).trans ?_
    exact mul_le_mul (by gcongr; exact hβ i) (norm_D_le _ _ _) (norm_nonneg _) (by positivity)
  have b1' := norm_sum_le_of_le Finset.univ fun i _ => norm_sum_le_of_le Finset.univ fun j _ => b1 i j
  have b2' := norm_sum_le_of_le Finset.univ fun i _ => b2 i
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at b1' b2'
  rw [e]
  refine (norm_add_le _ _).trans ((add_le_add b1' b2').trans ?_)
  set N : ℝ := (Fintype.card d : ℝ)
  have hN0 : 0 ≤ N := by positivity
  set Q := PC d (κ + 1) r r * δ with hQ
  have hQ0 : 0 ≤ Q := by positivity
  have p1 : N * (N * (Q * ((2 * Real.pi) ^ 2 * A))) ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * Q * A := by
    have : N * N ≤ (N + 1) ^ 2 := by nlinarith
    calc _ = N * N * ((2 * Real.pi) ^ 2 * Q * A) := by ring
      _ ≤ (N + 1) ^ 2 * ((2 * Real.pi) ^ 2 * Q * A) := by gcongr
      _ = _ := by ring
  have p2 : N * (Q * (2 * Real.pi * B)) ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * Q * B := by
    have h4 : N ≤ (N + 1) ^ 2 := by nlinarith
    have h5 : 2 * Real.pi ≤ (2 * Real.pi) ^ 2 := by nlinarith
    calc _ = N * (2 * Real.pi) * (Q * B) := by ring
      _ ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * (Q * B) := by gcongr
      _ = _ := by ring
  have p3 : 0 ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * PC d κ r r * δ * (A + B) := by positivity
  have p4 : TC d κ r * δ * (A + B) = (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * Q * (A + B)
      + (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * PC d κ r r * δ * (A + B) := by rw [TC, hQ]; ring
  rw [p4]; linarith

/-- `‖low a b e w‖_r ≤ C δ (‖w₁‖_{r+1} + ‖w₂‖_r)` if the coefficients are at most `δ` in `H^κ`. -/
theorem low_le (hr : 0 ≤ r) (hrκ : r ≤ κ) {a : d → H d (E →L[ℂ] E) κ} {b e : H d (E →L[ℂ] E) κ} {δ : ℝ}
    (hδ : 0 ≤ δ) (ha : ∀ i, ‖a i‖ ≤ δ) (hb : ‖b‖ ≤ δ) (he : ‖e‖ ≤ δ) (x : St d E (κ + 2) (κ + 1)) :
    ‖(emb hrκ (low h a b e x) : H d E r)‖ ≤ TC d κ r * δ *
      (‖(emb (by linarith) x.fst : H d E (r + 1))‖ + ‖(emb (by linarith) x.snd : H d E r)‖) := by
  have hP := PC_nonneg (d := d) (s₁ := κ + 1) (s₂ := r) (s₀ := r)
  have hP' := PC_nonneg (d := d) (s₁ := κ) (s₂ := r) (s₀ := r)
  have hpi := Real.pi_gt_three
  have h1 := h.pa (r := r) hr hrκ
  set A := ‖(emb (by linarith) x.fst : H d E (r + 1))‖ with hA
  set B := ‖(emb (by linarith) x.snd : H d E r)‖ with hB
  have hA0 : 0 ≤ A := norm_nonneg _
  have hB0 : 0 ≤ B := norm_nonneg _
  have em : ∀ (c : H d (E →L[ℂ] E) κ) (y : H d E κ),
      emb hrκ (mul (matM E) (h.pa (by linarith [h.two_le]) le_rfl) c y) = mul (matM E) h1 c (emb hrκ y) :=
    fun c y => by ext n; simp only [coef_emb, coef_mul]
  have nm : ∀ (c : H d (E →L[ℂ] E) κ) (y : H d E r), ‖c‖ ≤ δ →
      ‖mul (matM E) h1 c y‖ ≤ PC d κ r r * δ * ‖y‖ := fun c y hc => by
    refine (norm_mul_le _ h1 c y).trans ?_
    have : ‖matM E‖ ≤ 1 := ContinuousLinearMap.norm_id_le
    gcongr
    exact mul_le_of_le_one_right hP' this
  have e' : (emb hrκ (low h a b e x) : H d E r)
      = ∑ i, mul (matM E) h1 (a i) (D i le_rfl (emb (by linarith) x.fst : H d E (r + 1)))
        + mul (matM E) h1 b (emb (by linarith) x.snd)
        + mul (matM E) h1 e (emb (by linarith) (emb (by linarith) x.fst : H d E (r + 1))) := by
    have e1 : ∀ i, (emb hrκ (D i (by linarith) x.fst : H d E κ) : H d E r)
        = D i le_rfl (emb (by linarith) x.fst : H d E (r + 1)) := fun i => by ext n; simp
    have e2 : (emb hrκ (emb (by linarith) x.snd : H d E κ) : H d E r) = emb (by linarith) x.snd := by
      ext n; simp
    have e3 : (emb hrκ (emb (by linarith) x.fst : H d E κ) : H d E r)
        = emb (by linarith) (emb (by linarith) x.fst : H d E (r + 1)) := by ext n; simp
    simp only [low, map_add, map_sum, em, e1, e2]
    rw [e3]
  have b1 : ∀ i, ‖mul (matM E) h1 (a i) (D i le_rfl (emb (by linarith) x.fst : H d E (r + 1)))‖
      ≤ PC d κ r r * δ * (2 * Real.pi * A) := fun i =>
    (nm _ _ (ha i)).trans (by gcongr; exact norm_D_le _ _ _)
  have b1' := norm_sum_le_of_le Finset.univ fun i _ => b1 i
  have b2 := nm b (emb (by linarith) x.snd) hb
  have b3 := (nm e (emb (by linarith) (emb (by linarith) x.fst : H d E (r + 1))) he).trans
    (mul_le_mul_of_nonneg_left (norm_emb_le _ _) (by positivity))
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at b1'
  rw [e']
  refine norm_add₃_le.trans ((add_le_add (add_le_add b1' b2) b3).trans ?_)
  set N : ℝ := (Fintype.card d : ℝ)
  have hN0 : 0 ≤ N := by positivity
  set Q := PC d κ r r * δ with hQ
  have hQ0 : 0 ≤ Q := by positivity
  have h6 : 1 ≤ 2 * Real.pi := by linarith
  have h7 : 2 * Real.pi ≤ (2 * Real.pi) ^ 2 := by nlinarith
  have p1 : N * (Q * (2 * Real.pi * A)) + Q * A ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * Q * A := by
    calc _ = (N * (2 * Real.pi) + 1) * (Q * A) := by ring
      _ ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * (Q * A) := by
        gcongr
        have : (N + 1) * (2 * Real.pi) ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 := by
          gcongr
          nlinarith
        nlinarith
      _ = _ := by ring
  have p2 : Q * B ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * Q * B := by
    have : 1 ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 := one_le_mul_of_one_le_of_one_le
      (one_le_pow₀ (by linarith)) (one_le_pow₀ h6)
    calc Q * B = 1 * (Q * B) := (one_mul _).symm
      _ ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * (Q * B) := by gcongr
      _ = _ := by ring
  have p3 : 0 ≤ (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * PC d (κ + 1) r r * δ * (A + B) := by positivity
  have p4 : TC d κ r * δ * (A + B) = (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * Q * (A + B)
      + (N + 1) ^ 2 * (2 * Real.pi) ^ 2 * PC d (κ + 1) r r * δ * (A + B) := by rw [TC, hQ]; ring
  rw [p4]; linarith

end Sobolev

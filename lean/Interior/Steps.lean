import Interior.Statement

/-! # One-step estimates and sequence lemmas -/

namespace Interior

/-- An orbit component that grows at least like `(3r)ⁿ` once it dominates `m`, but is `O(rⁿ)`,
never dominates `m` at time 0 unless it is zero. (Core of 5.5, step 3.) -/
lemma grow {a m : ℕ → ℝ} {r B : ℝ} (hr : 0 < r)
    (h : ∀ n, m n ≤ a n → 3 * r * a n ≤ a (n + 1) ∧ m (n + 1) ≤ a (n + 1))
    (hB : ∀ n, a n ≤ B * r ^ n) (h0 : m 0 ≤ a 0) : a 0 ≤ 0 := by
  have key : ∀ n, m n ≤ a n ∧ (3 * r) ^ n * a 0 ≤ a n := by
    intro n
    induction n with
    | zero => simpa using h0
    | succ n ih =>
      obtain ⟨h1, h2⟩ := h n ih.1
      refine ⟨h2, le_trans ?_ h1⟩
      calc (3 * r) ^ (n + 1) * a 0 = 3 * r * ((3 * r) ^ n * a 0) := by ring
        _ ≤ _ := by gcongr; exact ih.2
  have h3 : ∀ n : ℕ, (3 : ℝ) ^ n * a 0 ≤ B := fun n => by
    have h4 := (key n).2.trans (hB n)
    rw [mul_pow] at h4
    exact le_of_mul_le_mul_right (by linarith [h4]) (pow_pos hr n)
  by_contra hcon
  push Not at hcon
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt (B / a 0) (by norm_num : (1 : ℝ) < 3)
  rw [div_lt_iff₀ hcon] at hn
  linarith [h3 n]

/-- If `a (n+1) ≥ 4r a n - r κ rⁿ` and `a n = O(rⁿ)`, then `a 0 ≤ κ`. It replaces the series for `b`
in 5.4 and in the review, 5.4. -/
lemma tail_bound {a : ℕ → ℝ} {r B κ : ℝ} (hr : 0 < r) (hκ : 0 ≤ κ)
    (h : ∀ n, 4 * r * a n - r * (κ * r ^ n) ≤ a (n + 1)) (hB : ∀ n, a n ≤ B * r ^ n) :
    a 0 ≤ κ := by
  by_contra hcon
  push Not at hcon
  have := grow (m := fun n => κ * r ^ n) hr (fun n hn => by
    have h1 := h n
    have h2 : r * (κ * r ^ n) ≤ r * a n := by gcongr
    have h3 : 0 ≤ r * a n := le_trans (by positivity) h2
    refine ⟨by linarith, ?_⟩
    calc κ * r ^ (n + 1) = r * (κ * r ^ n) := by ring
      _ ≤ _ := by linarith) hB (by simpa using hcon.le)
  linarith

/-- The cone condition of 5.5, steps 2 and 3, as a statement on real sequences.
Neither `r < 1` nor a decay of the coefficient `σ` is needed; the bound `a n = O(rⁿ)` is. -/
lemma cone' {a c d : ℕ → ℝ} {r C σ η B : ℝ} (hr : 0 < r) (hη : 0 < η) (hσ : 0 ≤ σ)
    (hC : η * C ≤ r / 8) (hs : σ * (1 + η) ≤ η * r / 8)
    (ha0 : ∀ n, 0 ≤ a n) (hc0 : ∀ n, 0 ≤ c n) (hd0 : ∀ n, 0 ≤ d n)
    (ha : ∀ n, 4 * r * a n - σ * d n ≤ a (n + 1))
    (hc : ∀ n, c (n + 1) ≤ r / 4 * c n + σ * d n)
    (hd : ∀ n, d (n + 1) ≤ r / 4 * d n + C * (a n + c n) + σ * d n)
    (hB : ∀ n, a n ≤ B * r ^ n) :
    a 0 ≤ σ / (η * r) * (c 0 + η * d 0) := by
  set m : ℕ → ℝ := fun n => c n + η * d n with hm
  have hm0 : ∀ n, 0 ≤ m n := fun n => by have := hc0 n; have := hd0 n; positivity
  have hηd : ∀ n, η * d n ≤ m n := fun n => by have := hc0 n; simp only [hm]; linarith
  have hσd : ∀ n, σ * d n ≤ r / 8 * m n := fun n => by
    have h1 : σ ≤ η * r / 8 := by nlinarith
    have h2 := mul_le_mul_of_nonneg_right h1 (hd0 n)
    have h3 := mul_le_mul_of_nonneg_left (hηd n) (by positivity : (0 : ℝ) ≤ r / 8)
    linarith
  have hmstep : ∀ n, m (n + 1) ≤ 3 * r / 8 * m n + r / 8 * a n := fun n => by
    have h1 := hc n
    have h2 := mul_le_mul_of_nonneg_left (hd n) hη.le
    have h5 := mul_le_mul_of_nonneg_right hs (hd0 n)
    have h6 := mul_le_mul_of_nonneg_right hC (add_nonneg (ha0 n) (hc0 n))
    simp only [hm]
    linarith
  have hastep : ∀ n, 4 * r * a n - r / 8 * m n ≤ a (n + 1) := fun n => by
    linarith [ha n, hσd n]
  -- `a ≤ m` at each time
  have ham : ∀ n, a n ≤ m n := by
    intro n
    by_contra hcon
    push Not at hcon
    have := grow (a := fun j => a (n + j)) (m := fun j => m (n + j)) (B := B * r ^ n) hr
      (fun j hj => by
        have h1 := hastep (n + j)
        have h2 := hmstep (n + j)
        have h3 : r * m (n + j) ≤ r * a (n + j) := by gcongr
        have h4 : 0 ≤ r * a (n + j) := mul_nonneg hr.le (ha0 _)
        constructor
        · show 3 * r * a (n + j) ≤ a (n + j + 1)
          linarith
        · show m (n + j + 1) ≤ a (n + j + 1)
          linarith)
      (fun j => by
        have := hB (n + j)
        rwa [pow_add, ← mul_assoc] at this) (by simpa using hcon.le)
    simp only [add_zero] at this
    linarith [hm0 n]
  have hmdec : ∀ n, m n ≤ m 0 * r ^ n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      have h1 := hmstep n
      have h2 : r * a n ≤ r * m n := mul_le_mul_of_nonneg_left (ham n) hr.le
      have h3 : 0 ≤ r * m n := mul_nonneg hr.le (hm0 n)
      calc m (n + 1) ≤ r * m n := by linarith
        _ ≤ r * (m 0 * r ^ n) := by gcongr
        _ = _ := by ring
  refine tail_bound (B := B) hr (by have := hm0 0; positivity) (fun n => ?_) hB
  refine le_trans ?_ (ha n)
  have h1 : σ * d n ≤ σ / η * m n := by
    calc σ * d n = σ / η * (η * d n) := by field_simp
      _ ≤ _ := by gcongr; exact hηd n
  have h2 : σ / η * m n ≤ σ / η * (m 0 * r ^ n) := by gcongr; exact hmdec n
  have h3 : r * (σ / (η * r) * m 0 * r ^ n) = σ / η * (m 0 * r ^ n) := by field_simp
  have h4 : c 0 + η * d 0 = m 0 := rfl
  rw [h4, h3]
  linarith

/-- The cone condition of 5.5, steps 2 and 3, as a statement on real sequences. -/
lemma cone {a c d : ℕ → ℝ} {r C σ η B : ℝ} (hr : 0 < r) (hr1 : r < 1) (hη : 0 < η) (hσ : 0 ≤ σ)
    (hC : η * C ≤ r / 8) (hs : σ * (1 + η) ≤ η * r / 8)
    (ha0 : ∀ n, 0 ≤ a n) (hc0 : ∀ n, 0 ≤ c n) (hd0 : ∀ n, 0 ≤ d n)
    (ha : ∀ n, 4 * r * a n - σ * r ^ n * d n ≤ a (n + 1))
    (hc : ∀ n, c (n + 1) ≤ r / 4 * c n + σ * r ^ n * d n)
    (hd : ∀ n, d (n + 1) ≤ r / 4 * d n + C * (a n + c n) + σ * r ^ n * d n)
    (hB : ∀ n, a n ≤ B * r ^ n) :
    a 0 ≤ σ / (η * r) * (c 0 + η * d 0) := by
  have ht : ∀ n, σ * r ^ n * d n ≤ σ * d n := fun n => by
    have := mul_le_mul_of_nonneg_left (pow_le_one₀ hr.le hr1.le (n := n)) hσ
    exact mul_le_mul_of_nonneg_right (by linarith) (hd0 n)
  exact cone' hr hη hσ hC hs ha0 hc0 hd0 (fun n => by linarith [ha n, ht n])
    (fun n => by linarith [hc n, ht n]) (fun n => by linarith [hd n, ht n]) hB

/-- Smallness bookkeeping. -/
lemma exists_small (a : ℝ) {b : ℝ} (hb : 0 < b) :
    ∃ ε₀ > 0, ∀ ε, 0 ≤ ε → ε ≤ ε₀ → a * ε ≤ b := by
  refine ⟨b / (|a| + 1), by positivity, fun ε h0 h => ?_⟩
  rw [le_div_iff₀ (by positivity)] at h
  nlinarith [le_abs_self a]

variable {Y E : Type*} [NormedAddCommGroup Y] [NormedSpace ℝ Y]
  [NormedAddCommGroup E] [NormedSpace ℝ E]
variable {D : System Y E} {r C ε₁ : ℝ}

/-- `p = PΠu` -/
def System.un (D : System Y E) (u : Y) : E := D.P (D.Pr u)
/-- `q = (1-P)Πu` -/
def System.st (D : System Y E) (u : Y) : Y := D.Pr u - D.e (D.un u)
/-- `Σ` on `E` -/
def System.A (D : System Y E) : E →ₗ[ℝ] E := D.P ∘ₗ D.S ∘ₗ D.e

namespace Hyp
variable (h : Hyp D r C ε₁)
include h

lemma e_A (p : E) : D.e (D.A p) = D.S (D.e p) := by
  have := h.P_S (D.e p) (h.e_Z p)
  rwa [h.P_e] at this

lemma A_expand (p : E) : 4 * r * ‖p‖ ≤ ‖D.A p‖ := by
  rw [← h.e_norm p, ← h.e_norm (D.A p), h.e_A]; exact h.expand p

lemma st_Z (u : Y) : D.Pr (D.st u) = D.st u := by
  simp only [System.st, map_sub, h.Pr_idem, h.e_Z]

lemma P_st (u : Y) : D.P (D.st u) = 0 := by
  simp only [System.st, map_sub, h.P_e, System.un, sub_self]

/-- Linear part of the splitting: if `Πw = Σ(Πv) + g`, then the components follow. -/
lemma split {v w g : Y} (hw : D.Pr w = D.S (D.Pr v) + g) :
    D.un w = D.A (D.un v) + D.P g ∧
      D.st w = D.S (D.st v - D.e (D.P (D.st v))) + (g - D.e (D.P g)) := by
  have h1 : D.un w = D.A (D.un v) + D.P g := by
    have h2 : D.e (D.P (D.S (D.Pr v))) = D.e (D.A (D.un v)) := by
      rw [h.e_A, h.P_S _ (h.Pr_idem v)]; rfl
    have h3 := congrArg D.P h2
    rw [h.P_e, h.P_e] at h3
    rw [System.un, hw, map_add, h3]
  refine ⟨h1, ?_⟩
  rw [h.P_st, map_zero, sub_zero, System.st, h1, hw, System.st, map_add, map_sub, h.e_A]
  abel

/-- The remainder of `Π F(u)` lies in `Z`. -/
lemma rem_Z (v w : Y) :
    D.Pr (D.Pr w - D.S (D.Pr v)) = D.Pr w - D.S (D.Pr v) := by
  rw [map_sub, h.Pr_idem, h.S_Z _ (h.Pr_idem v)]

lemma rem_eq (v w : Y) :
    D.Pr w - D.S (D.Pr v) = D.Pr (D.S (v - D.Pr v)) + D.Pr (w - D.S v) := by
  rw [map_sub D.S, map_sub D.Pr, map_sub D.Pr, h.S_Z _ (h.Pr_idem v)]; abel

lemma tangent_zero {u : Y} (hu : u ∈ D.M) (hs : ‖u‖ ≤ ε₁) :
    D.low (u - D.Pr u) ≤ C * D.low u * D.low u := by
  have := h.tangent u hu 0 h.M_zero hs (by simpa using h.ε₁_pos.le)
  simpa using this

/-- (5.6) and the splitting of 5.3, with one explicit constant. -/
lemma step {u : Y} (hu : u ∈ D.M) (hs : ‖u‖ ≤ ε₁) :
    ‖D.un (D.F u) - D.A (D.un u)‖ ≤ (1 + C) * (C ^ 3 + C ^ 2) * (D.low u * ‖u‖) ∧
    D.low (D.st (D.F u)) ≤
      r / 4 * D.low (D.st u) + (1 + C) * (C ^ 3 + C ^ 2) * (D.low u * ‖u‖) := by
  have hC := h.C_nonneg
  set g := D.Pr (D.F u) - D.S (D.Pr u) with hgdef
  have hgZ : D.Pr g = g := h.rem_Z u (D.F u)
  obtain ⟨h1, h2⟩ := h.split (show D.Pr (D.F u) = D.S (D.Pr u) + g by rw [hgdef]; abel)
  have hl0 := apply_nonneg D.low u
  have hg : D.low g ≤ (C ^ 3 + C ^ 2) * (D.low u * ‖u‖) := by
    rw [hgdef, h.rem_eq]
    have a1 : D.low (D.Pr (D.S (u - D.Pr u))) ≤ C * (C * (C * (D.low u * ‖u‖))) := by
      refine (h.Pr_low _).trans ?_
      gcongr
      refine (h.S_low _).trans ?_
      gcongr
      refine (h.tangent_zero hu hs).trans ?_
      rw [mul_assoc]
      gcongr
      exact h.low_le u
    have a2 : D.low (D.Pr (D.F u - D.S u)) ≤ C * (C * (D.low u * ‖u‖)) := by
      refine (h.Pr_low _).trans ?_
      gcongr
      exact (h.quad u hs).trans (by rw [mul_assoc])
    calc _ ≤ _ := map_add_le_add D.low _ _
      _ ≤ _ := add_le_add a1 a2
      _ = _ := by ring
  have hPg : ‖D.P g‖ ≤ C * D.low g := h.P_low g hgZ
  have hg0 := apply_nonneg D.low g
  constructor
  · rw [h1, add_sub_cancel_left]
    refine hPg.trans ?_
    rw [mul_assoc]
    exact (mul_le_mul_of_nonneg_left hg hC).trans
      (mul_le_mul_of_nonneg_right (by linarith) (hg0.trans hg))
  · rw [h2]
    refine (map_add_le_add D.low _ _).trans (add_le_add (h.contract _ (h.st_Z u)) ?_)
    refine (map_sub_le_add D.low _ _).trans ?_
    rw [h.e_norm]
    calc D.low g + ‖D.P g‖ ≤ (1 + C) * D.low g := by linarith
      _ ≤ (1 + C) * ((C ^ 3 + C ^ 2) * (D.low u * ‖u‖)) := by gcongr
      _ = _ := by ring

/-- `‖u‖_{k-1} ≤ |p| + ‖q‖_{k-1} + C‖u‖²_{k-1}` on the constraint set. -/
lemma low_split {u : Y} (hu : u ∈ D.M) (hs : ‖u‖ ≤ ε₁) :
    D.low u ≤ ‖D.un u‖ + D.low (D.st u) + C * D.low u * D.low u := by
  have h1 : u = (D.e (D.un u) + D.st u) + (u - D.Pr u) := by simp only [System.st]; abel
  calc D.low u = D.low ((D.e (D.un u) + D.st u) + (u - D.Pr u)) := by rw [← h1]
    _ ≤ _ := map_add_le_add D.low _ _
    _ ≤ _ := add_le_add ((map_add_le_add D.low _ _).trans (by rw [h.e_norm]))
        (h.tangent_zero hu hs)

lemma F_zero : D.F 0 = 0 := by
  have := h.top 0 (by simpa using h.ε₁_pos.le)
  simpa using this

lemma Psi_zero : D.Psi 0 = 0 := by
  have := h.Psi_quad 0 (map_zero _) (by simpa using h.ε₁_pos.le)
  simpa using this

/-- The chart is Lipschitz in the norm of `X^{k-1}`. It follows from (4.1); no extra hypothesis. -/
lemma Psi_lip {z z' : Y} (hz : D.Pr z = z) (hz' : D.Pr z' = z') (h1 : ‖z‖ ≤ ε₁) (h1' : ‖z'‖ ≤ ε₁)
    (h2 : ‖D.Psi z‖ ≤ ε₁) (h2' : ‖D.Psi z'‖ ≤ ε₁)
    (h3 : C * (‖D.Psi z‖ + ‖D.Psi z'‖) ≤ 1 / 2) :
    D.low (D.Psi z - D.Psi z') ≤ 2 * D.low (z - z') := by
  have ht := h.tangent _ (h.Psi_M z hz h1) _ (h.Psi_M z' hz' h1') h2 h2'
  rw [map_sub D.Pr, h.Pr_Psi z hz h1, h.Pr_Psi z' hz' h1'] at ht
  set d := D.Psi z - D.Psi z' with hd
  have h4 : D.low d ≤ D.low (z - z') + D.low (d - (z - z')) := by
    calc D.low d = D.low ((z - z') + (d - (z - z'))) := by congr 1; abel
      _ ≤ _ := map_add_le_add D.low _ _
  have h5 : C * (D.low (D.Psi z) + D.low (D.Psi z')) ≤ 1 / 2 :=
    (mul_le_mul_of_nonneg_left (add_le_add (h.low_le _) (h.low_le _)) h.C_nonneg).trans h3
  have h6 := mul_le_mul_of_nonneg_right h5 (apply_nonneg D.low d)
  linarith

/-- One step for differences: 5.5, step 2. -/
lemma diff_step {low2 : Seminorm ℝ Y} (h' : DiffHyp D low2 r C ε₁) {u u' : Y} {s : ℝ}
    (hu : u ∈ D.M) (hu' : u' ∈ D.M) (hs : ‖u‖ ≤ s) (hs' : ‖u'‖ ≤ s) (hsε : s ≤ ε₁) :
    let K := (1 + C) * (2 * C ^ 3 + 2 * C ^ 2) + 2 * C ^ 2
    4 * r * low2 (D.e (D.un (u - u'))) - K * s * D.low (u - u') ≤
        low2 (D.e (D.un (D.F u - D.F u'))) ∧
    low2 (D.st (D.F u - D.F u')) ≤ r / 4 * low2 (D.st (u - u')) + K * s * D.low (u - u') ∧
    D.low (D.F u - D.F u') ≤ r / 4 * D.low (u - u') +
      C * (low2 (D.e (D.un (u - u'))) + low2 (D.st (u - u'))) + K * s * D.low (u - u') := by
  intro K
  have hC := h.C_nonneg
  have hs0 : 0 ≤ s := (norm_nonneg u).trans hs
  set d := u - u' with hd
  set w := D.F u - D.F u' with hwdef
  set δ := D.low d with hδ
  have hδ0 : 0 ≤ δ := apply_nonneg _ _
  have ht : low2 (d - D.Pr d) ≤ 2 * C * s * δ := by
    refine (h'.tangent2 u hu u' hu' (hs.trans hsε) (hs'.trans hsε)).trans ?_
    have a1 : low2 u ≤ s := (h'.low2_le u).trans ((h.low_le u).trans hs)
    have a2 : low2 u' ≤ s := (h'.low2_le u').trans ((h.low_le u').trans hs')
    calc C * (low2 u + low2 u') * low2 (u - u') ≤ C * (s + s) * δ := by
          gcongr
          exact h'.low2_le _
      _ = _ := by ring
  set g := D.Pr w - D.S (D.Pr d) with hgdef
  have hgZ : D.Pr g = g := h.rem_Z d w
  obtain ⟨h1, h2⟩ := h.split (show D.Pr w = D.S (D.Pr d) + g by rw [hgdef]; abel)
  have hg : low2 g ≤ (2 * C ^ 3 + 2 * C ^ 2) * (s * δ) := by
    rw [hgdef, h.rem_eq]
    have a1 : low2 (D.Pr (D.S (d - D.Pr d))) ≤ C * (C * (2 * C * s * δ)) := by
      refine (h'.Pr_low2 _).trans ?_
      gcongr
      refine (h'.S_low2 _).trans ?_
      gcongr
    have a2 : low2 (D.Pr (w - D.S d)) ≤ C * (C * (s + s) * δ) := by
      refine (h'.Pr_low2 _).trans ?_
      gcongr
      refine (h'.diff_low2 u u' (hs.trans hsε) (hs'.trans hsε)).trans ?_
      gcongr
    calc _ ≤ _ := map_add_le_add low2 _ _
      _ ≤ _ := add_le_add a1 a2
      _ = _ := by ring
  have hg0 := apply_nonneg low2 g
  have hPg : low2 (D.e (D.P g)) ≤ C * low2 g :=
    (h'.low2_le _).trans (by rw [h.e_norm]; exact h'.P_low2 g hgZ)
  have hsδ : 0 ≤ s * δ := by positivity
  have hK1 : (1 + C) * low2 g ≤ K * s * δ := by
    have a1 : (1 + C) * low2 g ≤ (1 + C) * ((2 * C ^ 3 + 2 * C ^ 2) * (s * δ)) := by gcongr
    have a2 : 0 ≤ 2 * C ^ 2 * (s * δ) := by positivity
    simp only [K]
    linarith
  refine ⟨?_, ?_, ?_⟩
  · have a1 : D.e (D.un w) = D.S (D.e (D.un d)) + D.e (D.P g) := by rw [h1, map_add, h.e_A]
    have a2 : low2 (D.S (D.e (D.un d))) ≤ low2 (D.e (D.un w)) + low2 (D.e (D.P g)) := by
      calc _ = low2 (D.e (D.un w) - D.e (D.P g)) := by rw [a1, add_sub_cancel_right]
        _ ≤ _ := map_sub_le_add low2 _ _
    have a3 := h'.expand2 (D.un d)
    linarith
  · rw [h2]
    refine (map_add_le_add low2 _ _).trans (add_le_add (h'.contract2 _ (h.st_Z d)) ?_)
    refine (map_sub_le_add low2 _ _).trans ?_
    linarith
  · refine (h'.diff_low u u' (hs.trans hsε) (hs'.trans hsε)).trans ?_
    have a1 : low2 d ≤ low2 (D.e (D.un d)) + low2 (D.st d) + 2 * C * s * δ := by
      calc low2 d = low2 ((D.e (D.un d) + D.st d) + (d - D.Pr d)) := by
            congr 1; simp only [System.st]; abel
        _ ≤ _ := map_add_le_add low2 _ _
        _ ≤ _ := add_le_add (map_add_le_add low2 _ _) ht
    have a2 := mul_le_mul_of_nonneg_left a1 hC
    have a3 : 2 * C ^ 2 * (s * δ) ≤ K * (s * δ) := by
      refine mul_le_mul_of_nonneg_right ?_ hsδ
      simp only [K]
      have : 0 ≤ (1 + C) * (2 * C ^ 3 + 2 * C ^ 2) := by positivity
      linarith
    linarith

end Hyp
end Interior

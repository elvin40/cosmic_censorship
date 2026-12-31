import Mathlib

/-! Polynomials over `ℚ` as coefficient lists, and a kernel checker for
`Q₀(x) + Σ_k (A_k(x) cos kτ - B_k(x) sin kτ) ≤ bound` on `lo ≤ x ≤ 1`, all `τ`. -/

namespace Nontrap

/-- coefficients, lowest degree first -/
abbrev Poly := List ℚ

def add : Poly → Poly → Poly
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: add p q

def smul (c : ℚ) (p : Poly) : Poly := p.map (c * ·)

def chebPair : ℕ → Poly × Poly
  | 0 => ([1], [0, 1])
  | n + 1 => ((chebPair n).2, add (smul 2 (0 :: (chebPair n).2)) (smul (-1) (chebPair n).1))

def cheb (n : ℕ) : Poly := (chebPair n).1

noncomputable def ev (p : Poly) (x : ℝ) : ℝ := p.foldr (fun a r => (a : ℝ) + x * r) 0

@[simp] lemma ev_nil (x : ℝ) : ev [] x = 0 := rfl
@[simp] lemma ev_cons (a : ℚ) (p : Poly) (x : ℝ) : ev (a :: p) x = a + x * ev p x := rfl

lemma ev_add (p q : Poly) (x : ℝ) : ev (add p q) x = ev p x + ev q x := by
  induction p, q using add.induct with
  | case1 q => simp [add]
  | case2 p h => simp [add]
  | case3 a p b q ih => simp [add, ih]; ring

lemma ev_smul (c : ℚ) (p : Poly) (x : ℝ) : ev (smul c p) x = c * ev p x := by
  induction p with
  | nil => simp [smul]
  | cons a p ih => simp only [smul, List.map_cons, ev_cons] at ih ⊢; rw [ih]; push_cast; ring

open Polynomial.Chebyshev in
lemma ev_chebPair (n : ℕ) (x : ℝ) :
    ev (chebPair n).1 x = (T ℝ n).eval x ∧ ev (chebPair n).2 x = (T ℝ (n + 1 : ℕ)).eval x := by
  induction n with
  | zero => simp [chebPair]
  | succ n ih =>
    refine ⟨ih.2, ?_⟩
    simp only [chebPair, ev_add, ev_smul, ev_cons, ih.1, ih.2]
    have : ((n + 1 + 1 : ℕ) : ℤ) = (n : ℤ) + 2 := by push_cast; ring
    rw [this, T_add_two]
    simp [Polynomial.eval_sub, Polynomial.eval_mul]; ring

lemma ev_cheb (n : ℕ) (x : ℝ) : ev (cheb n) x = (Polynomial.Chebyshev.T ℝ n).eval x :=
  (ev_chebPair n x).1

/-- `c + (x₀ + t) r`, as a polynomial in `t` -/
def mulLin (x0 : ℚ) : ℚ → Poly → Poly
  | c, [] => [c]
  | c, b :: r => (c + x0 * b) :: mulLin x0 b r

/-- coefficients of `t ↦ p (x₀ + t)` -/
def shift (p : Poly) (x0 : ℚ) : Poly := p.foldr (mulLin x0) []

lemma ev_mulLin (x0 c : ℚ) (r : Poly) (t : ℝ) : ev (mulLin x0 c r) t = c + (x0 + t) * ev r t := by
  induction r generalizing c with
  | nil => simp [mulLin]
  | cons b r ih => simp only [mulLin, ev_cons, ih]; push_cast; ring

lemma ev_shift (p : Poly) (x0 : ℚ) (t : ℝ) : ev (shift p x0) t = ev p (x0 + t) := by
  induction p with
  | nil => rfl
  | cons a p ih =>
    have : shift (a :: p) x0 = mulLin x0 a (shift p x0) := rfl
    rw [this, ev_mulLin, ih, ev_cons]

/-- `Σ |p_i| h^i` -/
def absEv (p : Poly) (h : ℚ) : ℚ := p.foldr (fun a r => |a| + h * r) 0

lemma abs_ev_le (p : Poly) (h : ℚ) (t : ℝ) (ht : |t| ≤ h) : |ev p t| ≤ absEv p h := by
  induction p with
  | nil => simp [absEv]
  | cons a p ih =>
    have e : absEv (a :: p) h = |a| + h * absEv p h := rfl
    rw [ev_cons, e]; push_cast
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul]
    have h0 : (0 : ℝ) ≤ h := (abs_nonneg t).trans ht
    gcongr

/-- upper bound of `p t` for `|t| ≤ h`; keeps the sign of the constant term -/
def upper (p : Poly) (h : ℚ) : ℚ := p.headD 0 - |p.headD 0| + absEv p h

lemma ev_le_upper (p : Poly) (h : ℚ) (t : ℝ) (ht : |t| ≤ h) : ev p t ≤ upper p h := by
  cases p with
  | nil => simp [upper, absEv]
  | cons a p =>
    have e : upper (a :: p) h = a + h * absEv p h := by
      show a - |a| + (|a| + h * absEv p h) = _; ring
    have h0 : (0 : ℝ) ≤ h := (abs_nonneg t).trans ht
    have : t * ev p t ≤ h * absEv p h := by
      refine (le_abs_self _).trans ?_
      rw [abs_mul]; exact mul_le_mul ht (abs_ev_le p h t ht) (abs_nonneg _) h0
    rw [e, ev_cons]; push_cast; linarith

lemma harmonic_le {a b α β r θ : ℝ} (ha : |a| ≤ α) (hb : |b| ≤ β) (hr : 0 ≤ r)
    (h : α ^ 2 + β ^ 2 ≤ r ^ 2) : a * Real.cos θ - b * Real.sin θ ≤ r := by
  have ha2 : a ^ 2 ≤ α ^ 2 := sq_le_sq' (abs_le.1 ha).1 (abs_le.1 ha).2
  have hb2 : b ^ 2 ≤ β ^ 2 := sq_le_sq' (abs_le.1 hb).1 (abs_le.1 hb).2
  have hs := Real.sin_sq_add_cos_sq θ
  have : (a * Real.cos θ - b * Real.sin θ) ^ 2 ≤ r ^ 2 := by
    nlinarith [sq_nonneg (a * Real.sin θ + b * Real.cos θ)]
  exact (le_abs_self _).trans (abs_le_of_sq_le_sq this hr)

/-- `Σ_k (A_k(x) cos kτ - B_k(x) sin kτ)`, `k` counted from `k0` -/
noncomputable def osc (τ x : ℝ) : ℕ → List (Poly × Poly) → ℝ
  | _, [] => 0
  | k, (a, b) :: l => ev a x * Real.cos (k * τ) - ev b x * Real.sin (k * τ) + osc τ x (k + 1) l

def harmOk (x0 h : ℚ) : List (Poly × Poly) → List ℚ → Bool
  | [], [] => true
  | (a, b) :: l, r :: R =>
      decide (0 ≤ r ∧ absEv (shift a x0) h ^ 2 + absEv (shift b x0) h ^ 2 ≤ r ^ 2) && harmOk x0 h l R
  | _, _ => false

lemma osc_le (x0 h : ℚ) (t τ : ℝ) (ht : |t| ≤ h) (Qs : List (Poly × Poly)) (R : List ℚ)
    (hok : harmOk x0 h Qs R = true) (k : ℕ) : osc τ (x0 + t) k Qs ≤ (R.sum : ℚ) := by
  induction Qs, R using harmOk.induct generalizing k with
  | case1 => simp [osc]
  | case2 a b l r R ih =>
    simp only [harmOk, Bool.and_eq_true, decide_eq_true_eq] at hok
    obtain ⟨⟨hr, hsq⟩, hrest⟩ := hok
    have ha := abs_ev_le (shift a x0) h t ht
    have hb := abs_ev_le (shift b x0) h t ht
    rw [ev_shift] at ha hb
    have := harmonic_le (θ := k * τ) ha hb (r := r) (by exact_mod_cast hr) (by exact_mod_cast hsq)
    have := ih hrest (k + 1)
    simp only [osc, List.sum_cons, Rat.cast_add]; linarith
  | case3 l R h1 h2 => simp [harmOk] at hok

/-- the inequality on one box `(x₀, h, R)` -/
def boxOk (Q0 : Poly) (Qs : List (Poly × Poly)) (bound : ℚ) (b : ℚ × ℚ × List ℚ) : Bool :=
  decide (upper (shift Q0 b.1) b.2.1 + b.2.2.sum ≤ bound) && harmOk b.1 b.2.1 Qs b.2.2

/-- the boxes cover `[lo, 1]` -/
def chain : ℚ → List (ℚ × ℚ × List ℚ) → Bool
  | _, [] => false
  | lo, (x0, h, _) :: bs => decide (x0 - h ≤ lo) && (decide (1 ≤ x0 + h) || chain (x0 + h) bs)

lemma cover_sound (Q0 : Poly) (Qs : List (Poly × Poly)) (bound lo : ℚ)
    (bs : List (ℚ × ℚ × List ℚ)) (hc : chain lo bs = true)
    (hb : ∀ b ∈ bs, boxOk Q0 Qs bound b = true)
    (τ x : ℝ) (hlo : (lo : ℝ) ≤ x) (h1 : x ≤ 1) : ev Q0 x + osc τ x 1 Qs ≤ bound := by
  induction bs generalizing lo with
  | nil => simp [chain] at hc
  | cons b bs ih =>
    have hbox := hb b (by simp)
    obtain ⟨x0, h, R⟩ := b
    simp only [chain, Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at hc
    simp only [boxOk, Bool.and_eq_true, decide_eq_true_eq] at hbox
    obtain ⟨hl, hrest⟩ := hc
    obtain ⟨hbd, hh⟩ := hbox
    by_cases hx : x ≤ ((x0 + h : ℚ) : ℝ)
    · have hl' : ((x0 - h : ℚ) : ℝ) ≤ lo := by exact_mod_cast hl
      have ht : |x - x0| ≤ (h : ℝ) := by
        push_cast at hx hl'; rw [abs_le]; constructor <;> linarith
      have hx' : (x0 : ℝ) + (x - x0) = x := by ring
      have e1 := ev_le_upper (shift Q0 x0) h _ ht
      rw [ev_shift, hx'] at e1
      have e2 := osc_le x0 h _ τ ht Qs R hh 1
      rw [hx'] at e2
      have : ((upper (shift Q0 x0) h + R.sum : ℚ) : ℝ) ≤ bound := by exact_mod_cast hbd
      push_cast at this e2; linarith
    · rcases hrest with h1' | hrest
      · have : (1 : ℝ) ≤ ((x0 + h : ℚ) : ℝ) := by exact_mod_cast h1'
        exact absurd (h1.trans this) hx
      · exact ih _ hrest (fun b hbm => hb b (List.mem_cons_of_mem _ hbm)) (le_of_lt (not_le.1 hx))

end Nontrap

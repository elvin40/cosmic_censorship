import Nontrap.Data
import Nontrap.Boxes

/-! `j = 1 - ξ (ω₂ - Pω₂ - ω₃ + Pω₃)/(2μ) ≥ 0.0939` on `0 ≤ ξ ≤ 1`, all `τ`, for every coefficient
array within the Reiterer–Trubowitz error of the data file RefA.dat.

The function is `j D μ τ ξ = 1 - ξ f/(2μ)`, `f = Σ_{m,n} Re (D_{mn} e^{imτ/2}) T_n(ξ)`, where
`D_{mn} = (w2_{mn} - w3_{mn}) (1 - (-1)^n) W_{mn}` and `W_{mn} = (2 if m ≠ 0) (2 if n ≠ 0)`. -/

namespace Nontrap
open Complex (I)

/-- one row of `Data.lean` -/
abbrev Entry := Nat × Nat × Int × Int × Int × Int

def key (e : Entry) : ℕ × ℕ := (e.1, e.2.1)
/-- exact data coefficient -/
noncomputable def valA (e : Entry) : ℂ := ⟨(e.2.2.1 : ℝ) / 2 ^ 70, (e.2.2.2.1 : ℝ) / 2 ^ 70⟩
/-- truncated and rounded coefficient -/
noncomputable def valN (e : Entry) : ℂ := ⟨(e.2.2.2.2.1 : ℝ) / 2 ^ 30, (e.2.2.2.2.2 : ℝ) / 2 ^ 30⟩

noncomputable def ofList (v : Entry → ℂ) (l : List Entry) (p : ℕ × ℕ) : ℂ :=
  (l.map fun e => if p = key e then v e else 0).sum

/-- the data file -/
noncomputable def DA : ℕ × ℕ → ℂ := ofList valA entries
/-- the truncation: 100 coefficients, multiples of `2^-30` -/
noncomputable def DN : ℕ × ℕ → ℂ := ofList valN entries

def muA : ℚ := 722873400 / 2 ^ 32

noncomputable def term (D : ℕ × ℕ → ℂ) (τ x : ℝ) (p : ℕ × ℕ) : ℝ :=
  (D p * Complex.exp (((p.1 : ℝ) * τ / 2 : ℝ) * I)).re * (Polynomial.Chebyshev.T ℝ p.2).eval x

noncomputable def fsum (D : ℕ × ℕ → ℂ) (τ x : ℝ) : ℝ := ∑' p, term D τ x p

noncomputable def j (D : ℕ × ℕ → ℂ) (μ τ x : ℝ) : ℝ := 1 - x * fsum D τ x / (2 * μ)

def cab (z : ℂ) : ℝ := |z.re| + |z.im|

/-! ## sums over the list -/

lemma term_add (D E : ℕ × ℕ → ℂ) (τ x : ℝ) (p) :
    term (fun q => D q + E q) τ x p = term D τ x p + term E τ x p := by
  simp only [term, add_mul, Complex.add_re]

lemma hasSum_ofList (v : Entry → ℂ) (l : List Entry) (τ x : ℝ) :
    HasSum (term (ofList v l) τ x) ((l.map fun e => term (fun _ => v e) τ x (key e)).sum) := by
  induction l with
  | nil =>
    have : term (ofList v []) τ x = fun _ => 0 := by funext p; simp [term, ofList]
    rw [this]; exact hasSum_zero
  | cons e l ih =>
    have h1 : HasSum (term (fun p => if p = key e then v e else 0) τ x)
        (term (fun _ => v e) τ x (key e)) := by
      have : term (fun p => if p = key e then v e else 0) τ x
          = fun p => if p = key e then term (fun _ => v e) τ x (key e) else 0 := by
        funext p; by_cases h : p = key e
        · subst h; simp [term]
        · simp [term, h]
      rw [this]; exact hasSum_ite_eq _ _
    have : term (ofList v (e :: l)) τ x
        = fun p => term (fun p => if p = key e then v e else 0) τ x p + term (ofList v l) τ x p := by
      funext p; rw [← term_add]; simp [term, ofList]
    rw [this, List.map_cons, List.sum_cons]; exact h1.add ih

/-! ## the finite statement -/

/-- nonzero truncated entries as `(k, n, re, im)` with `m = 2k` -/
def keptOf (l : List Entry) : List (ℕ × ℕ × ℚ × ℚ) :=
  (l.filter fun e => e.2.2.2.2.1 != 0 || e.2.2.2.2.2 != 0).map fun e =>
    (e.1 / 2, e.2.1, (e.2.2.2.2.1 : ℚ) / 2 ^ 30, (e.2.2.2.2.2 : ℚ) / 2 ^ 30)
def kept : List (ℕ × ℕ × ℚ × ℚ) := keptOf entries

def part (f : ℕ × ℕ × ℚ × ℚ → ℚ) (k : ℕ) (l : List (ℕ × ℕ × ℚ × ℚ)) : Poly :=
  l.foldr (fun e acc => if e.1 = k then add (smul (f e) (cheb e.2.1)) acc else acc) []

/-- `x` times the cosine and sine polynomials of harmonic `k` -/
def QA (k : ℕ) : Poly := 0 :: part (fun e => e.2.2.1) k kept
def QB (k : ℕ) : Poly := 0 :: part (fun e => e.2.2.2) k kept
def Qs : List (Poly × Poly) := [1, 2, 3, 4, 5, 6].map fun k => (QA k, QB k)

lemma ev_part (f) (k : ℕ) (l) (x : ℝ) : ev (part f k l) x =
    (l.map fun e => if e.1 = k then (f e : ℝ) * (Polynomial.Chebyshev.T ℝ e.2.1).eval x else 0).sum := by
  induction l with
  | nil => simp [part]
  | cons e l ih =>
    have : part f k (e :: l)
        = if e.1 = k then add (smul (f e) (cheb e.2.1)) (part f k l) else part f k l := rfl
    rw [this, List.map_cons, List.sum_cons]
    split <;> simp [ev_add, ev_smul, ev_cheb, ih]

lemma group (l : List (ℕ × ℕ × ℚ × ℚ)) (hl : ∀ e ∈ l, e.1 < 7) (τ x : ℝ) :
    (l.map fun e => ((e.2.2.1 : ℝ) * Real.cos (e.1 * τ) - e.2.2.2 * Real.sin (e.1 * τ))
      * (Polynomial.Chebyshev.T ℝ e.2.1).eval x).sum
    = ∑ k ∈ Finset.range 7, (ev (part (fun e => e.2.2.1) k l) x * Real.cos (k * τ)
        - ev (part (fun e => e.2.2.2) k l) x * Real.sin (k * τ)) := by
  induction l with
  | nil => simp [part]
  | cons e l ih =>
    have he : e.1 ∈ Finset.range 7 := Finset.mem_range.2 (hl e (by simp))
    rw [List.map_cons, List.sum_cons, ih fun a ha => hl a (List.mem_cons_of_mem _ ha)]
    simp only [ev_part, List.map_cons, List.sum_cons, add_mul, add_sub_add_comm,
      Finset.sum_add_distrib, ite_mul, zero_mul, Finset.sum_sub_distrib, Finset.sum_ite_eq, ite_eq_left he]
    ring

lemma kept_lt : ∀ e ∈ kept, e.1 < 7 := by
  have : (kept.all fun e => decide (e.1 < 7)) = true := by decide +kernel
  simpa using this

/-- every nonzero truncated entry has even `m` -/
lemma even_m : ∀ e ∈ entries, (e.2.2.2.2.1 != 0 || e.2.2.2.2.2 != 0) = true → e.1 = 2 * (e.1 / 2) := by
  have : (entries.all fun e => !(e.2.2.2.2.1 != 0 || e.2.2.2.2.2 != 0) || e.1 == 2 * (e.1 / 2)) = true := by
    decide +kernel
  intro e he h
  have := List.all_eq_true.1 this e he
  simpa [h] using this

lemma term_valN (e : Entry) (he : e.1 = 2 * (e.1 / 2)) (τ x : ℝ) :
    term (fun _ => valN e) τ x (key e)
      = ((e.2.2.2.2.1 : ℝ) / 2 ^ 30 * Real.cos ((e.1 / 2 : ℕ) * τ)
        - (e.2.2.2.2.2 : ℝ) / 2 ^ 30 * Real.sin ((e.1 / 2 : ℕ) * τ))
        * (Polynomial.Chebyshev.T ℝ e.2.1).eval x := by
  have : ((e.1 : ℝ) * τ / 2) = ((e.1 / 2 : ℕ) : ℝ) * τ := by
    conv_lhs => rw [he]
    push_cast; ring
  simp only [term, key, this, Complex.mul_re, Complex.exp_ofReal_mul_I_re,
    Complex.exp_ofReal_mul_I_im, valN]

lemma fsum_DN (τ x : ℝ) : fsum DN τ x
    = (kept.map fun e => ((e.2.2.1 : ℝ) * Real.cos (e.1 * τ) - e.2.2.2 * Real.sin (e.1 * τ))
      * (Polynomial.Chebyshev.T ℝ e.2.1).eval x).sum := by
  rw [fsum, DN, (hasSum_ofList valN entries τ x).tsum_eq]
  have key' : ∀ l : List Entry, (∀ e ∈ l, e ∈ entries) →
      (l.map fun e => term (fun _ => valN e) τ x (key e)).sum
      = ((keptOf l).map fun e => ((e.2.2.1 : ℝ) * Real.cos (e.1 * τ) - e.2.2.2 * Real.sin (e.1 * τ))
          * (Polynomial.Chebyshev.T ℝ e.2.1).eval x).sum := by
    intro l
    induction l with
    | nil => simp [keptOf]
    | cons e l ih =>
      intro h
      rw [List.map_cons, List.sum_cons, ih fun a ha => h a (List.mem_cons_of_mem _ ha),
        keptOf, keptOf, List.filter_cons]
      split
      · rename_i hn
        rw [term_valN e (even_m e (h e (by simp)) hn)]
        simp only [List.map_cons, List.sum_cons, Rat.cast_div, Rat.cast_intCast, Rat.cast_pow,
          Rat.cast_ofNat]
      · rename_i hn
        simp only [Bool.or_eq_true, bne_iff_ne, ne_eq, not_or, not_not] at hn
        have : valN e = 0 := by simp [valN, hn.1, hn.2, Complex.ext_iff]
        simp [term, this]
  exact key' entries fun _ h => h

/-- the literals of `Boxes.lean` are the polynomials of the data -/
lemma polys_ok : QA 0 = q0 ∧ Qs = qs := by decide +kernel

/-- **The finite statement.** `j_N ≥ 0.094`. -/
theorem jN_lower (τ x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) : (94 / 1000 : ℝ) ≤ j DN muA τ x := by
  have hchain : chain 0 boxes = true := by decide +kernel
  have h := cover_sound q0 qs bound 0 boxes hchain boxes_ok τ x (by simpa using h0) h1
  rw [← polys_ok.1, ← polys_ok.2] at h
  have hbound : (bound : ℝ) = (1 - 94 / 1000) * (2 * muA) := by norm_num [bound, muA]
  rw [hbound] at h
  have key : x * fsum DN τ x = ev (QA 0) x + osc τ x 1 Qs := by
    rw [fsum_DN, group kept kept_lt]
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, Qs, List.map_cons, List.map_nil, osc,
      QA, QB, ev_cons, Nat.cast_zero, zero_mul, Real.sin_zero, Real.cos_zero]
    push_cast; ring_nf
  have hmu : (0 : ℝ) < muA := by norm_num [muA]
  have : x * fsum DN τ x / (2 * muA) ≤ 1 - 94 / 1000 := by
    rw [div_le_iff₀ (by positivity), key]
    linarith
  unfold j; linarith

/-! ## the distance to the truncation -/

lemma abs_term_le (D : ℕ × ℕ → ℂ) (τ x : ℝ) (hx : |x| ≤ 1) (p) : |term D τ x p| ≤ cab (D p) := by
  rw [term, abs_mul]
  refine (mul_le_of_le_one_right (abs_nonneg _)
    (Polynomial.Chebyshev.abs_eval_T_real_le_one _ hx)).trans ?_
  refine (Complex.abs_re_le_norm _).trans ?_
  rw [norm_mul, Complex.norm_exp_ofReal_mul_I, mul_one]
  exact Complex.norm_le_abs_re_add_abs_im _

lemma hasSum_fsum_DN (τ x : ℝ) : HasSum (term DN τ x) (fsum DN τ x) :=
  (hasSum_ofList valN entries τ x).summable.hasSum

/-- **The truncation lemma.** The error of `f` is at most the `ℓ¹` norm of the difference of the
coefficients. -/
theorem abs_fsum_sub (D : ℕ × ℕ → ℂ) (hs : Summable fun p => cab (D p - DN p))
    (τ x : ℝ) (hx : |x| ≤ 1) :
    |fsum D τ x - fsum DN τ x| ≤ ∑' p, cab (D p - DN p) := by
  have hb : ∀ p, ‖term (fun q => D q - DN q) τ x p‖ ≤ cab (D p - DN p) :=
    fun p => abs_term_le _ τ x hx p
  have hd : Summable (term (fun q => D q - DN q) τ x) := .of_norm_bounded hs hb
  have hsplit : term D τ x = fun p => term DN τ x p + term (fun q => D q - DN q) τ x p := by
    funext p; rw [← term_add]; simp [term]
  have : fsum D τ x = fsum DN τ x + ∑' p, term (fun q => D q - DN q) τ x p := by
    rw [fsum, hsplit]; exact ((hasSum_fsum_DN τ x).add hd.hasSum).tsum_eq
  rw [this, add_sub_cancel_left]
  exact tsum_of_norm_bounded (f := term (fun q => D q - DN q) τ x) hs.hasSum hb

/-- the same for `j`, at equal `μ` -/
theorem abs_j_sub (D : ℕ × ℕ → ℂ) (hs : Summable fun p => cab (D p - DN p))
    (μ : ℝ) (hμ : 0 < μ) (τ x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    |j D μ τ x - j DN μ τ x| ≤ (∑' p, cab (D p - DN p)) / (2 * μ) := by
  have h := abs_fsum_sub D hs τ x (abs_le.2 ⟨by linarith, h1⟩)
  have e : j D μ τ x - j DN μ τ x = x * (fsum DN τ x - fsum D τ x) / (2 * μ) := by unfold j; ring
  rw [e, abs_div, abs_mul, abs_of_nonneg h0, abs_of_pos (by positivity : (0 : ℝ) < 2 * μ),
    abs_sub_comm]
  gcongr
  exact (mul_le_of_le_one_left (abs_nonneg _) h1).trans h

/-- sum over the data file of the dropped and rounded parts -/
noncomputable def tail : ℝ := (entries.map fun e => cab (valA e - valN e)).sum

/-- the same number in `ℚ`, for the kernel -/
def tailQ : ℚ := (entries.map fun e =>
  |(e.2.2.1 : ℚ) / 2 ^ 70 - (e.2.2.2.2.1 : ℚ) / 2 ^ 30|
    + |(e.2.2.2.1 : ℚ) / 2 ^ 70 - (e.2.2.2.2.2 : ℚ) / 2 ^ 30|).sum

lemma tail_eq : tail = tailQ := by
  unfold tail tailQ
  induction entries with
  | nil => simp
  | cons e l ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    simp [cab, valA, valN]

lemma tailQ_le : tailQ ≤ 12 / 10 ^ 6 := by decide +kernel

/-- `Σ cab` of the truncated coefficients -/
def sizeQ : ℚ := (entries.map fun e =>
  |(e.2.2.2.2.1 : ℚ) / 2 ^ 30| + |(e.2.2.2.2.2 : ℚ) / 2 ^ 30|).sum

lemma sizeQ_le : sizeQ ≤ 2 := by decide +kernel

lemma abs_fsum_DN (τ x : ℝ) (hx : |x| ≤ 1) : |fsum DN τ x| ≤ 2 := by
  have : ∀ l : List Entry, |(l.map fun e => term (fun _ => valN e) τ x (key e)).sum|
      ≤ ((l.map fun e => |(e.2.2.2.2.1 : ℚ) / 2 ^ 30| + |(e.2.2.2.2.2 : ℚ) / 2 ^ 30|).sum : ℚ) := by
    intro l
    induction l with
    | nil => simp
    | cons e l ih =>
      simp only [List.map_cons, List.sum_cons]
      rw [Rat.cast_add]
      refine (abs_add_le _ _).trans (add_le_add ((abs_term_le _ τ x hx _).trans_eq ?_) ih)
      simp [cab, valN]
  rw [fsum, DN, (hasSum_ofList valN entries τ x).tsum_eq]
  exact (this entries).trans (((Rat.cast_le (K := ℝ)).2 sizeQ_le).trans_eq (by norm_num))

/-- `Σ cab (DA - DN) ≤ tail`, and summability of the difference for any `D` close to the data -/
lemma dist_DN (D : ℕ × ℕ → ℂ) (hs : Summable fun p => cab (D p - DA p)) :
    (Summable fun p => cab (D p - DN p)) ∧
      ∑' p, cab (D p - DN p) ≤ (∑' p, cab (D p - DA p)) + tail := by
  have hl : ∀ l : List Entry, ∃ s, HasSum (fun p =>
      (l.map fun e => if p = key e then cab (valA e - valN e) else 0).sum) s
      ∧ s = (l.map fun e => cab (valA e - valN e)).sum := by
    intro l
    induction l with
    | nil => exact ⟨0, by simp, by simp⟩
    | cons e l ih =>
      obtain ⟨s, h, rfl⟩ := ih
      exact ⟨_, by simpa only [List.map_cons, List.sum_cons] using
        (hasSum_ite_eq (key e) (cab (valA e - valN e))).add h, by simp⟩
  obtain ⟨s, hsum, hs'⟩ := hl entries
  have cab_add : ∀ a b : ℂ, cab (a + b) ≤ cab a + cab b := fun a b => by
    simp only [cab, Complex.add_re, Complex.add_im]
    linarith [abs_add_le a.re b.re, abs_add_le a.im b.im]
  have hAN : ∀ p, cab (DA p - DN p)
      ≤ (entries.map fun e => if p = key e then cab (valA e - valN e) else 0).sum := by
    intro p
    unfold DA DN ofList
    induction entries with
    | nil => simp [cab]
    | cons e l ih =>
      simp only [List.map_cons, List.sum_cons]
      rw [add_sub_add_comm]
      refine (cab_add _ _).trans (add_le_add (le_of_eq ?_) ih)
      split <;> simp [cab]
  have hle : ∀ p, cab (D p - DN p) ≤ cab (D p - DA p)
      + (entries.map fun e => if p = key e then cab (valA e - valN e) else 0).sum := by
    intro p
    have := cab_add (D p - DA p) (DA p - DN p)
    rw [sub_add_sub_cancel] at this
    exact this.trans (by gcongr; exact hAN p)
  have hbig := hs.hasSum.add hsum
  have hsN : Summable fun p => cab (D p - DN p) :=
    .of_nonneg_of_le (fun p => by unfold cab; positivity) hle hbig.summable
  refine ⟨hsN, ?_⟩
  have := hasSum_le hle hsN.hasSum hbig
  rwa [hs'] at this

/-- **The theorem.** Hypotheses `hD`, `hμ` are the error bounds of Reiterer and Trubowitz
(arXiv:1203.3766) for solution 1; they are not proved here. -/
theorem j_lower (D : ℕ × ℕ → ℂ) (μ : ℝ)
    (hs : Summable fun p => cab (D p - DA p))
    (hD : ∑' p, cab (D p - DA p) ≤ 4 / 2 ^ 25)
    (hμ : |μ - muA| ≤ 86 / 2 ^ 40)
    (τ x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) : (939 / 10000 : ℝ) ≤ j D μ τ x := by
  have hx : |x| ≤ 1 := abs_le.2 ⟨by linarith, h1⟩
  obtain ⟨hsN, hdist⟩ := dist_DN D hs
  have hf := (abs_fsum_sub D hsN τ x hx).trans hdist
  have htail : tail ≤ 12 / 10 ^ 6 := by
    rw [tail_eq]
    have := (Rat.cast_le (K := ℝ)).2 tailQ_le
    simpa using this
  have hf' : |fsum D τ x - fsum DN τ x| ≤ 13 / 10 ^ 6 := by
    refine hf.trans ((add_le_add hD htail).trans (by norm_num))
  have hN := abs_fsum_DN τ x hx
  have hA : (muA : ℝ) = 722873400 / 2 ^ 32 := by norm_num [muA]
  have hμ' := abs_le.1 hμ
  have hμlo : (168 / 1000 : ℝ) ≤ μ := by
    have : (168 / 1000 : ℝ) + 86 / 2 ^ 40 ≤ muA := by rw [hA]; norm_num
    linarith
  have hμpos : 0 < μ := by linarith
  have hbase := jN_lower τ x h0 h1
  unfold j at hbase ⊢
  set f := fsum D τ x
  set g := fsum DN τ x
  have hg : x * g / (2 * muA) ≤ 1 - 94 / 1000 := by linarith
  have hApos : (0 : ℝ) < muA := by rw [hA]; norm_num
  rw [div_le_iff₀ (by positivity)] at hg
  suffices x * f / (2 * μ) ≤ 1 - 939 / 10000 by linarith
  rw [div_le_iff₀ (by positivity)]
  have h2 : x * f ≤ x * g + 13 / 10 ^ 6 := by
    have : x * (f - g) ≤ 1 * (13 / 10 ^ 6) :=
      (mul_le_mul_of_nonneg_left ((le_abs_self _).trans hf') h0).trans
        (mul_le_mul_of_nonneg_right h1 (by norm_num))
    linarith
  refine h2.trans ?_
  have : (1 - 94 / 1000 : ℝ) * (2 * muA) ≤ (1 - 94 / 1000) * (2 * μ) + 2 / 10 ^ 9 := by
    have : (86 : ℝ) / 2 ^ 40 ≤ 1 / 10 ^ 9 := by norm_num
    nlinarith [hμ'.1]
  nlinarith

end Nontrap

#print axioms Nontrap.jN_lower
#print axioms Nontrap.abs_fsum_sub
#print axioms Nontrap.abs_j_sub
#print axioms Nontrap.j_lower

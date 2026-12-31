# Referee report: LEAN_U1.md and `Flrw.Gen.no_big_bang_point_U1_neg` (2026-12-31)

One referee (AI), one session. No Lean run: the `.lean` files were read. [FRS] = Fournodavlos–Rodnianski–Speck, arXiv:2012.05888v2. I downloaded the TeX source and the PDF myself; the quotations are from the TeX source, the numbers from the PDF.

**Link to WCC/SCC.** Strong cosmic censorship asserts that the maximal development of generic vacuum data without symmetry has no extension in a weak class. The theorem reviewed here concerns 3+1 vacuum data with **one** symmetry, near Kasner solutions, for extensions with continuous metric, in the direction of the singularity only. It says nothing on data without symmetry, on the expanding direction, or on weak censorship.

## 1. The source

### 1.1 First question: is a negative exponent along the symmetry direction inside Theorem 6.6? **Yes.**
- Theorem 6.6, verbatim: "Let g̃ = −dt⊗dt + t^{2q̃₁}dx¹⊗dx¹ + t^{2q̃₂}dx²⊗dx² + t^{2q̃₃}dx³⊗dx³ be a 'background' Kasner solution on (0,∞)×T³ with Kasner exponents satisfying: Σ_{I=1}^3 q̃_I = Σ_{I=1}^3 q̃_I² = 1, max_{I=1,2,3} q̃_I < 1. (6.9)" There is **no condition on the sign of q̃₃**, and no order of the exponents is fixed.
- Section 1.5: "we consider polarized U(1)-symmetric solutions to the Einstein-vacuum equations in 1+3 dimensions and prove stable Big Bang formation for symmetric perturbations of *any* Kasner solution (with exponents verifying the constraints (…), B̃ = 0, and excluding the trivial case of a single non-zero Kasner exponent equal to unity)."
- The symmetry direction is x³ in all cases: "such that X̊ := ∂₃ is the hypersurface-orthogonal Killing vectorfield of the data".
- Section 1.7 treats the two positions one after the other, verbatim: "**If q₃ < 0, where q₃ is the Kasner-like exponent corresponding to the direction of symmetry**, then for a metric of the form (1.13), the validity of (1.20) (with θ³ in the role of θ⁻) follows easily, since, by the previous point, θ³ is a scalar function multiple of dx³." Then: "now assume that q₃ > 0 and (without loss of generality) q₁ < 0, where q₃ is still the Kasner-like exponent corresponding to the direction of symmetry."
- The mechanism, checked in the proof. The general condition q̃_I+q̃_J−q̃_B < 1 is needed only for the structure coefficients γ_IJB+γ_JBI that do not vanish. Lemma 5.11: they vanish for three distinct indices ("g([e_I,e_J],e_B) = 0 whenever I,J,B are distinct"). End of the proof of Proposition 5.26 (low-order estimates): for I = B or B = J "the factor (q̃_I+q̃_J−q̃_B)/t … reduces to q̃_J/t", or q̃_I/t. So the condition becomes max|q̃_I| < q < 1. The sign of q̃₃ does not enter. [FRS] Remark 5.12: "there is precisely one way in which our polarized U(1)-symmetry assumption is important for our analysis: it allows us to use the results of Lemma 5.11".
- A check by hand of the two dangerous terms: the coefficient for a negative exponent in direction B is ω^B∧dω^B. For B = 3, ω³ = √g₃₃ dx³, so ω³∧dω³ = 0. For B = 1 or 2, ω^B and its derivative are forms in dx¹, dx² only, so the 3-form is 0. Both positions of the negative exponent are therefore stable for the same reason.

**The class of `no_big_bang_point_U1_neg` is not empty with respect to the source.** In vacuum exactly one exponent is negative, so q̃₃ < 0 is one of the three open arcs of the Kasner circle between the flat points; −1/3 ≤ q̃₃ < 0. It contains (2/3, 2/3, −1/3).
- *Caution on a second source.* Dong, arXiv:2601.06957, gives a new proof of the polarized U(1) result, but fixes "The x³-direction corresponds to the positive Kasner exponent p₃" (after (1.9)). It is **not** a second source for the case q̃₃ < 0. For this case [FRS] is the only source that I found.

### 1.2 Verbatim texts used below
| item | text |
|---|---|
| polarized data, 1.5.2 | "There exists a non-degenerate, hypersurface-orthogonal, spacelike Killing vectorfield X̄ on Σ₁ ≃ T³ with T¹ orbits such that L_X̄ g̊ = L_X̄ k̊ = 0 … Moreover, the second fundamental form of Σ₁ satisfies k̊(X̄,Ȳ) = 0 for every Σ₁-tangent vectorfield Ȳ such that g̊(X̄,Ȳ) = 0. For such data, we can construct coordinates {x^i} on Σ₁ such that all coordinate components of g̊ and k̊ are independent of x³ and such that X̄ = ∂₃, i.e. g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ ≡ 0". Footnote: the coordinate functions "are only locally defined", the frame ∂_i is global |
| torus | "Σ₁ = T^D := [−π,π]^D (with the endpoints identified)" |
| (2.5) | ω_a^I e_J^a = δ_J^I, ω_j^A e_A^i = δ_j^i |
| (2.17) | tr k = k_AA = −1/t |
| (2.23a), (2.23b) | e₀e_I^i = k_IC e_C^i, e₀ω_i^I = −k_IC ω_i^C; e₀ = n^{−1}∂_t by (2.2) |
| (2.37) | **g** = −n²dt⊗dt + Σ_{c,d=1,2} g_cd dx^c⊗dx^d + g₃₃dx³⊗dx³ |
| background variables | ñ = 1, ẽ_I^i = t^{−q̃_I}δ_I^i, ω̃_i^I = t^{q̃_I}δ_i^I, k̃_IJ = −q̃_Iδ_IJ t^{−1} |
| (6.3a), t ∈ (0,1] | Σt^q‖e_I^i−ẽ_I^i‖_{W^{N₀,∞}(Σ_t)} + Σt^q‖ω_i^I−ω̃_i^I‖_{W^{N₀,∞}(Σ_t)} + Σt^q‖γ_IJB‖_{W^{N₀,∞}(Σ_t)} + Σt‖k_IJ−k̃_IJ‖_{W^{N₀+1,∞}(Σ_t)} + (two scalar field terms) + t^{−σ}‖n−1‖_{W^{N₀+1,∞}(Σ_t)} + Σt^{q−σ}‖e_In‖_{W^{N₀,∞}(Σ_t)} ≤ Cα̊, C = C_{N,N₀,A,D,q,σ} |
| (6.10) | 0 < 2σ < 2σ+max{|q̃₁|,|q̃₂|,|q̃₃|} < q < 1−2σ |
| Theorem 6.6, conclusion | "Then the conclusions stated in Theorem 6.1 hold for the solution to the reduced equations … Moreover, the solution is polarized U(1)-symmetric in the sense that relative to the transported spatial coordinates, ∂₃ is a hypersurface-orthogonal Killing vectorfield of the spacetime metric **g**, and **g** is of the form (2.37)." |
| frame | "e₃ = ∂₃/√g₃₃ and L_{∂₃}e_I = 0 for I = 1,2,3" |

The quotations in LEAN_U1 1.1 agree with the source. **Item 1: holds.**

## 2. The fields of `FRSBounds`

Indices 0, 1, 2 of Lean are 1, 2, 3. Lean coordinate `z 0` = t, `z 3` = x³ (`(2 : Fin 3).succ`). `e I i` = e_I^i, `ω I i` = ω_i^I, A = Cα̊.

| field | derivation | verdict |
|---|---|---|
| `sum_one`, `sum_sq`, `lt_one` | (6.9) | implied |
| `σ_pos`, `lt_q`, `q_lt` | (6.10) | implied |
| `dual` | second identity of (2.5): Σ_I ω_i^I e_I^j = δ | implied |
| `e_bd`, `ω_bd`, `k_bd`, `N_bd` | each term of (6.3a) is ≤ Cα̊, and W^{N₀,∞} contains the supremum norm. "Order zero" means this norm without derivatives. Components: e, ω mixed (frame index, coordinate index); k frame components. `k_bd` has −p_I/t, the source −q̃_I/t: same sign | implied |
| `ev` | (2.23b) with e₀ = n^{−1}∂_t: ∂_tω_i^I = −nΣ_J k_IJ ω_i^J. One-sided at t = 1 | implied |
| `pol_ω` | ω₁³ = ω₂³ = ω₃¹ = ω₃² = 0, verbatim in the proof of Lemma 5.11 | implied |
| `pol_k` | k₁₃ = k₂₃ = 0 in coordinates (Lemma 2.3), e₃ ∥ ∂₃, e₁, e₂ ∈ span(∂₁,∂₂) | implied |
| `symm_N`, `symm_ω` | Lemma 2.3; Lemma 2.4 (L_{∂₃}e_I = 0, so also for the dual frame) | implied |
| `per_N`, `per_ω` | functions on T³; Λ_j = 2π | implied |

- *Consistency of signs.* (2.23b) with k̃ gives t∂_tω̃^I = q̃_Iω̃^I, so ω̃ = t^{q̃_I}. This agrees with the background, and `frsBounds_kasner` proves it in Lean. So exponent sign and k sign are not in conflict.
- *Fields for all z.* `symm_*`, `per_*` are stated also for t ∉ (0,1]. Take the functions constant there. No other field restricts these values.
- *Smallness.* `A < 1`, `A < −p 2`. C does not depend on α̊, so both follow after a decrease of α̊. The parameters N, q, σ and the constant C are chosen first, from q̃.
- *No derivative bound is used.* The Lean proof uses no x-derivative of a component. `coframe_growth` uses order zero of k₃₃ and n, and the value of ω₃³ at t = 1.
- *The Lean derivation.* t∂_t ln ω₃³ = −tnk₃₃ ≤ −(1−A)(|q̃₃|−A) = −κ. So ω₃³ ≥ (1−A)t^{−κ}. Correct. ω₃³ > 0: no zero by `dual`, positive at t = 1.
- *Speeds.* |v^i| ≤ Σ_J|e_J^i||ω^J(v)| ≤ 3(1+A)²t^{−q}v⁰. Correct, q < 1.
- `frsMet` = −N²dt²+Σω^I⊗ω^I is **g** by (2.1) and g_ij = ω_i^Aω_j^A (Proposition 2.2, repeated in Theorem 6.1).

**Item 2: holds.** Each field is implied. No field is stronger than the source.

## 3. The symmetry argument

**Statement.** *Let 𝔥 be a metric on (0,c)×ℝⁿ with time function t, invariant under all translations T_s in x_i, with coordinate speeds bounded on t ≥ τ for each τ > 0, and |w_i| m(t) ≤ |w|_𝔥 on the slices, m → ∞ for t → 0. Then no chart of a continuous extension has a boundary point at which t → 0.*

| step | check |
|---|---|
| fixed points P₁ = ae₀, P₂ = 2ae₀; T_sP_i within a/1000 for |s| ≤ s₁ | holds: ψ is a local C¹ diffeomorphism at P_i. s₁ does not depend on the low point p = ve₀ |
| family 1: T_s of the vertical segment p→P₁ stays in the chart | holds: open and closed in s. The end points are bounded (Q in the box of size 3a, assumed up to s₀), so the curves stay in a compact ball; closedness uses the field `closed`. Result: with h the height of T_sP₁ above Q, |space part of T_sP₁−Q| ≤ (1.002)^{1/2}h, approximately |
| family 2: the segment Q→P₂ is timelike and stays in M (`Stay`); T_{−s} of it goes from p to a point near P₂ in the chart | holds. Length at least √(0.99a²+1.9ah) (exact Minkowski value (a+h)²−h² = a²+2ah), and at most (1+1/1000)^{1/2}(2.001a). So h < 2a |
| Q in the open box of size 3a | |Q|² ≤ 2.1h²+3(a/1000)², so |Q| < 2.9a+…, and the time of Q is > −1.01a. Holds |
| slice estimate | two points in the box with equal small t are joined by a curve in the slice of g̃-length bounded by a multiple of a; so |Δx_i| ≤ 9a/m(t). Holds |
| contradiction | t(T_{s₁}p) = t(p) → 0, |Δx_i| = s₁ fixed. Holds |

- **Must the Killing field be spacelike?** Yes, and `grow` gives it: |∂₃|_g ≥ m(t) > 0. It must also be tangent to the slices, with ∂₃n = 0, so that T_s preserves t. Both are in the source.
- **Closed orbits?** Not needed. The argument is on the cover (0,c)×ℝ³, where the flow is complete. `TorusChart.exists_corner` makes the lift. On the cover, |Δx³| = s₁ is not reduced modulo the period.
- **Must the chart respect the symmetry?** No. `TorusChart` contains no symmetry condition. T_s acts on M only and is transported by ψ on compact sets.
- **`TorusChart`.** Continuous Lorentz metric on an open U; W open; φ injective, with local C¹ isometric lifts; `closed` says that W is all of M∩U. For ι(M) open in a Hausdorff M̃ and a chart of M̃ all fields hold, with I = (0,1). With I = (0,1] the set W is not open at t = 1; use I = (0,1). `hI1`, `hI` allow this for every c < 1.
- **Quantifiers.** `¬ ∀ ε > 0, ∃ᶠ z in 𝓝 q₀, z ∈ W ∧ t(z) < ε` says: q₀ is not a limit of points of M with t → 0. The points need not be on a causal curve. Correct as reported.
- **Larger developments.** If a point of J⁻(Σ₁) in the maximal development were outside the slab (0,1]×T³, a past directed causal curve would leave the slab. The bounded speeds on t ≥ τ exclude an exit with t → τ > 0. So the exit is a limit of points with t → 0, and the theorem excludes it. So the slab is all of J⁻(Σ₁), and the appeal to a second report is not needed here.

**The word "new" fails.** Gunara, arXiv:2607.14741**v2** (29 Dec 2026), Section 3.7, Lemma 3.11 ("Confinement of a short orbit"), has the same mechanism in more generality: "Let F_s be a jointly continuous family of time-orientation-preserving C¹ conformal diffeomorphisms of the source, with F₀ = id and F_{−s} = F_s^{−1}. There are d, w > 0 and a compact set L inside the chart such that ΦF_sΦ^{−1}(u,0) ∈ L∩{(v,X): v < h(X)} (−d ≤ u < 0, 0 ≤ s ≤ w)." His proof also applies F_{−s} to a short vertical segment above the shifted point. He then compares two points of one orbit on one slice. His Theorem 1.1(i) is stated for multiply warped products −a(r)²dr²+b(r)²dt²+Σc_j(r)²γ_j only, up to a conformal factor. It does not contain the metrics (2.37), where g₃₃ and the 2×2 block depend on x¹, x². So the *application* is not in his text; the *argument* is. He reports a Lean verification of his paper. I did not open his Lean code.

**Item 3: the mathematics holds. The novelty claim for the argument fails (LEAN_U1 1.3 "A new argument", heading of Section 2).** Repair: cite Lemma 3.11.

## 4. Lemma U and `KasnerUpToCoord` (q̃₃ > 0)

I derived each step again. The four evolution identities and the two matrices of step 4 were also checked symbolically (all differences are 0).

| step | check |
|---|---|
| set-up | A_IJ = −tnk_IJ, I,J ∈ {1,2}; t∂_tω^I = A_ICω^C. By (6.3a) for k and n in W^{N₀+1,∞}, |A−diag(q̃₁,q̃₂)| ≤ η and |∂^βA| ≤ η. Holds |
| 1 | t∂_tp = A₂₁+(A₂₂−A₁₁)p−A₁₂p². For s = −ln t → ∞ the linear part is −G p, G = q̃₂−q̃₁ > 0, so p = O(η) and ∂^βp = O(η), |β| ≤ N₀, for η small against G. ω¹₁ has no zero, because t∂_t ln ω¹₁ = A₁₁+A₁₂p is bounded. Holds |
| 2 | t∂_td = (tr A)d; t∂_tm_t = A₁₂d/(ω¹₁)² = O(ηt^{G−Cη}), logarithms in the derivatives are absorbed in t^{−Cη}. m_t → m in C^{N₀}. Holds |
| 3 | dy¹ = f(dx¹+m dx²): y¹ ∈ C^{N₀}, f ∈ C^{N₀−1}, f > 0 near x₀. Holds. **N₀ ≥ 2 is needed**, for f ∈ C¹ in step 5. N₀ is free in Theorem 6.1. The bound for α̊ then depends on this choice |
| 4 | inverse matrix: e₁(y¹) = f/ω¹₁+pfr/D, e₂(y¹) = −fr/D, e₁(y²) = −p/D, e₂(y²) = 1/D. Sizes t^{−q̃₁−Cη} (because D ~ t^{q̃₂}, r = O(t^{G−Cη})) and t^{−q̃₂−Cη}. Holds. `expand`: κ = |q̃₁|−Cη. `speed`: a = (q̃₁, q̃₂, q̃₃)+Cη, all < 1 |
| 5 | the columns of ω in dy^j are O(t^{q̃_j−Cη}) with one y-derivative; the rows e(y^j) are O(t^{−q̃_j−Cη}). So |∂ω·e| ≤ Ct^{−Cη}. |∂n| ≤ Cηt^σ. `cones` needs a_j+e−1 ≤ −Cη for each j, so 0 < e ≤ 1−max q̃_j−2Cη. Holds, on a set that is convex in y. The factor 1−θ, θ ≥ Lδ, compensates the relative change δ for L large, as `cones` requires only θ < 1 |

*Repairs of the text.* (a) If the negative exponent is q̃₂, exchange the indices 1 and 2; the proof does not use the order in the Gram–Schmidt process. (b) State that η is small against G and 1−max q̃_j. (c) In step 3 fix y¹ by its values on {x² = x₀²}. (d) The bound of ∂^β ln ω¹₁ is up to order N₀.
Repeated positive exponents cause no difficulty: only G > 0 is used, and ω³ is separate.

**`KasnerUpToCoord`.** Φ(t,x) = (t,y¹(x¹,x²),x²,x³) is C², time preserving, a diffeomorphism onto its image near x₀, and continuous up to t = 0. Φ′ is its inverse. The image contains a cylinder around x₀′, and T can be decreased. So the definition holds at each x₀ ∈ ℝ³. q̃₃ = 0 occurs only for flat exponents, which (6.9) excludes.

**Item 4: holds after the repairs (a) to (d).** `KasnerUpToCoord` follows from the source, **with N₀ ≥ 2 and derivative bounds of k and n**. It does not follow from `FRSBounds`, which has order zero only. This is now one paper proof with one independent check. It is not in Lean.

## 5. The set of data

Let 𝒟 be the set of solutions (g̊,k̊) of the vacuum constraints on T³ = (ℝ/2πℤ)³ with tr k̊ = −1, components independent of x³, and g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ = 0.

- *What Theorem 6.6 gives.* For each nonflat vacuum exponent triple q̃ there are N = N(q̃) and ε = ε(q̃) > 0 such that the data in 𝒟 with Σ‖g̊_ij−δ_ij‖_{H^{N+1}}+Σ‖k̊_ij+q̃_iδ_ij‖_{H^N} < ε are covered. This set is relatively open in 𝒟 for H^{N+1}×H^N. It is nonempty, because it contains the Kasner data.
- *The union over q̃₃ < 0* is relatively open in 𝒟 for the C^∞ topology. N and ε are not uniform near the flat end points of the arc, so one fixed Sobolev order is not claimed.
- *Data that are not CMC.* By Remark 1.5 of [FRS] with uniqueness of the CMC slice, smooth data in the same coordinate form (without tr k̊ = −1) near Kasner data are covered also. The slice is a graph t = f(x¹,x²), so g₁₃ = g₂₃ = 0 on it, and k₁₃ = k₂₃ = 0 by the reflection x³ → −x³. This is a paper step, outside Lean.
- *Lattices.* Metrics h+g₃₃(dx³+a₁dx¹+a₂dx²)², a constant ≠ 0, have the coordinate form only on a sheared lattice. `TorusChart` and `FRSBounds` have rectangular periods. They are not covered literally.
- *In all vacuum data* on T³ the set is not open. Its complement contains data without symmetry arbitrarily near.

**"A nonempty open set of 3+1 vacuum data with one symmetry" is correct only with the class named.** Without the class it can be read as open in all vacuum data, or in all U(1)-symmetric data; both are false (polarization is a closed condition). Item 5: **holds after stated repair**. Signed wording: *a nonempty set of vacuum data on T³ that is relatively open in the class of data independent of x³ with g₁₃ = g₂₃ = k₁₃ = k₂₃ = 0*.

"The singularity half of strong censorship for an open set" also needs the words *continuous class, relative to this symmetry class, near Kasner data*. No genericity in the class is proved.

## 6. Statements that the project may make

### 6.1 q̃₃ < 0
> *Let q̃ be vacuum Kasner exponents, q̃₃ < 0. Let (g̊,k̊) be vacuum data on T³, tr k̊ = −1, independent of x³, with g̊₁₃ = g̊₂₃ = k̊₁₃ = k̊₂₃ = 0, sufficiently close in H^{N+1}×H^N (N large, depending on q̃) to the data of the Kasner solution. In each extension with continuous Lorentzian metric of the solution on (0,1]×T³, no point outside is a limit of points with t → 0.*

Inputs: [FRS] Theorem 6.6 with (2.5), (2.23b), (2.37), (6.3a) at order zero, Lemmas 2.3, 2.4 (published, a hypothesis in Lean); the correspondence of a chart of an extension with `TorusChart` (checked in 3); the rest is in Lean.
Permitted short form: **"machine-checked, conditional on the published stability theorem of Fournodavlos, Rodnianski, and Speck"**. "Unconditional" is not permitted.

### 6.2 q̃₃ > 0
The same statement, with the additional input Lemma U (paper, one proof, one check) and N₀ ≥ 2. Permitted: "proved on paper from [FRS]; the Lean theorem has `KasnerUpToCoord` as an additional hypothesis". Not permitted: "machine-checked from the estimates of [FRS]".

Together 6.1 and 6.2 cover all nonflat vacuum Kasner backgrounds, including the permutations of (−1/3,2/3,2/3). Neither uses Proposition 2 of STRONG_REDUCTION or a preprint. This is stronger support than KASNER_SCC Theorem 2(b).

### 6.3 Not permitted in either case
"inextendible" without "at t = 0" (t → ∞ is open); "strong censorship for one symmetry"; "open set of vacuum data" without the class; "new argument"; "first machine-checked".

### 6.4 Prior work
| work | relation |
|---|---|
| Li, hexagon:2612.05769v1, Theorem 10.3 (opened) | conclusion: no past inextendible *causal curve* has an accumulation point. Local hypotheses: integrable speed bound, smooth rescaled convergence "to a Kasner metric with distinct exponents". With [FRS] and N₀ large this gives the version of 6.1 and 6.2 for causal curves and **distinct** exponents, for both signs of q̃₃. So KASNER_SCC 2(a) is close to a corollary. The Lean theorem adds: arbitrary sequences; repeated exponents; order zero bounds only; the machine check. He does not state the application; he cites [FRS] for the stability |
| Gunara, arXiv:2607.14741v2, Lemma 3.11, Theorem 1.1 (opened) | the mechanism of 6.1, see 3. With a slice estimate and [FRS], 6.1 is a short consequence. Not stated there |
| Tanaka, hexagon:2612.08052v1, Theorem 1.6 (opened) | Kasner-like collars Στ^{α_i+α_j}A_ij dx^i dx^j with α₁ < 0, log-Lipschitz coefficients, A_ij convergent to a positive definite limit; repeated positive exponents permitted; reported as verified in Lean 4 (16,501 lines). So a machine-checked theorem on continuous extensions at inhomogeneous Kasner-like singularities exists already. Application to [FRS] would need the convergence of A_ij, which [FRS] does not state (Remark 6.2). It has no stability input and no open set of data. Lemma U steps 1 to 3 go in this direction; I did not check whether they suffice |
| Dong, arXiv:2601.06957, Theorem 5.2 | q̃₃ > 0 only; C² inextendibility |

Search: three web queries with the statement, and the texts above. No text found that states 6.1 or 6.2. MathSciNet, zbMATH, and GitHub code were not searched. This is a search result, not priority.

**Item 6: 6.1 and 6.2 hold with the inputs named. The novelty is the application and its machine check, not the method.**

## 7. Summary

| item | verdict |
|---|---|
| 1 source; q̃₃ < 0 inside Theorem 6.6 | **holds** |
| 2 fields of `FRSBounds` | **holds** |
| 3 symmetry argument | **holds**; the word "new" **fails** (Gunara v2, Lemma 3.11) |
| 4 Lemma U; `KasnerUpToCoord` from the source | **holds after stated repair** (N₀ ≥ 2, (a) to (d)) |
| 5 open set | **holds after stated repair** (name the class) |
| 6 statement, novelty | **holds** in the form 6.1, 6.2, 6.4 |

**May the project state the theorem?** Yes: for all backgrounds with q̃₃ < 0 as "machine-checked, conditional on Theorem 6.6 of arXiv:2012.05888", in the words of 6.1; for q̃₃ > 0 as a paper theorem with a conditional Lean theorem, in the words of 6.2.

**Lines to change.** LEAN_U1 1.3 and Section 2: cite Gunara Lemma 3.11, delete "new". LEAN_U1 1.4: repairs (a) to (d). LEAN_U1 "Implication": "relatively open in the class …". LEAN_U1 "Priority": add 6.4. ESTABLISHED_2 line 353: "sources compared by a second reader"; Lemma U has a second reader; add the class and the prior work. `U1Frame.lean` and `KillingCapture.lean`, comments: add the reference.

**Implication:** the comparison with the source has no error that makes the Lean theorem empty or false for the solutions of [FRS]. **Verdict: good for the class with one symmetry; neutral for the conjecture without symmetry.**

## 8. Not checked
The proof of [FRS] beyond the places named; a Lean build and `#print axioms` (I searched `lean/Flrw/*.lean` for `sorry`, `axiom`, `native_decide`: none); the proofs in the Lean files outside the four files of this run, in particular `exists_lifted` and `no_past_point` (statements read, or used as built); the proofs of Li, Gunara, Tanaka, and Dong; the Lean code of Gunara and Tanaka; the JAMS version of [FRS].

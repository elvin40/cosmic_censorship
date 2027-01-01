# T²-symmetric vacuum data with twist on T³: flat Kasner limits do not occur at regular angles (2027-01-01)

**Link to WCC/SCC:** strong cosmic censorship (SCC) in the restricted form (R) says: generic smooth vacuum data on a closed 3-manifold have no extension (continuous metric, locally integrable connection) through a boundary chart whose past has bounded Kretschmann scalar 𝒦. RESTRICTED_SCC_2.md reduces (R) to the density statement (D-Φ). The smallest class in which (D-Φ) was open is T² symmetry with nonzero twist. This report attacks that class. Weak censorship is not treated.

**Result:** does not close (D-Φ), and does not close (R), for this class. It closes one part (claimed, no review).
1. *The missing light-cone estimate is proved at almost every angle at which the twist is integrable in time.* Two new monotone integrals give it. "Twist integrable" means ∫w dτ < ∞, w the normalized twist density. This is the same as: the metric function α stays bounded at this angle.
2. *At almost every such angle the flat Kasner state is not a limit, and 𝒦 is unbounded in the past of the angle.* No perturbation and no genericity are needed. The reason is a conserved quantity I₀ = ζ²+w+b²/4 near the flat state. It is positive if the twist is not zero.
3. *Consequence for (R).* If a boundary chart at the contracting end has bounded 𝒦 in its past, then one of two things happens. Either ∫w dτ = ∞ at almost every angle of some open interval. Or the whole chart lies over one single angle, and this angle is in an exceptional set.
4. *Open:* these two cases. They are the exact distance to (R), and to (D-Φ), in the class.

**Implication:** the known mechanism for bad data in Gowdy symmetry (flat Kasner limit on an interval, which gives a smooth extension) does not exist when the twist is nonzero. What remains is the region of endless oscillation, and a set of angles of measure zero that can carry positive flux.

**Verdict: good** for the flat Kasner state and for the light-cone estimate; **neutral** for (D-Φ) and (R) in the class, which stay open.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = source opened and compared with the use; **[PROJECT]** = statement of a campaign file; **[NUM]** = numerical, no error bounds; **[INFERENCE]**; **[OPEN]**.
Scripts in `t2_twist/`: `identities.py` (symbolic, all checks pass), `center.py` (flat state), `evolve.py` (evolution). [RS2] = RESTRICTED_SCC_2.md.

---

## 1. Equations

### 1.1 Areal form
Source: Isenberg–Weaver gr-qc/0304019, Section 2 [CITED]. They quote Berger–Chruściel–Isenberg–Moncrief (BCIM). R is the area of the orbits, and the twist constant of ∂ₓ is 0 after a linear change of the Killing fields:

 g = e^{2(ν−U)}(−α dR²+dθ²) + e^{2U}[dx+A dy+(G+AH)dθ]² + e^{−2U}R²(dy+H dθ)², β = ν+½ln α, K > 0.

- Constraints: β_R = √α R h − e^{2β}K²/(4R³), β_θ = 2R(U_RU_θ+e^{4U}A_RA_θ/(4R²)), α_R = −αe^{2β}K²/R³.
- h = α^{−1/2}(U_R²+e^{4U}A_R²/(4R²)) + α^{1/2}(U_θ²+e^{4U}A_θ²/(4R²)). U and A satisfy wave equations ((evol2), (evol4) there).

| input | source | comparison with the use |
|---|---|---|
| areal coordinates cover the maximal development, R ∈ (R₀,∞) | BCIM, quoted as Proposition 1 in gr-qc/0304019 | hypotheses: smooth T²-symmetric vacuum data on T³, ∇R ≠ 0 somewhere. They hold, since nonzero twist excludes constant R |
| R₀ = 0 | gr-qc/0304019, Theorem 1 | nonzero twist, not flat Kasner. Flat Kasner data of their case ℰ = 0 (z ≡ 0, J ≡ 0 below) are excluded in this report also |
| open sets with convergence to Kasner states, polarized | Ames–Beyer–Isenberg–Oliynyk arXiv:2101.03167, Theorem `thm:mainresult` | data near a Kasner solution with \|K_A−1\| > 2, K_A their parameter. In the variables below this is \|z\| > 2 |
| no extension in W^{1,4}_loc for each twisted datum | Li, Zenodo 25267147, Theorem 1.1 | quoted from [RS2] 3.3 [PROJECT]. The download failed in this run |

### 1.2 Normalized variables
Let τ = −ln R. The singularity is at τ → ∞. Put

 z = (2RU_R, e^{2U}A_R), J = √α(2RU_θ, e^{2U}A_θ), w = K²e^{2β}/R², Y = R√α ∂_θ, e = |z|²+|J|².

Components are written z_P, z_Q, J_P, J_Q. Put x = (z_P−1, z_Q) and z_± = z ± J. Here z_P = ∂ln|∂ₓ|²/∂ln R. A dot is ∂_τ at fixed θ.

> **Lemma 1 [PROVED, checked symbolically].** *The vacuum equations give*
> (1.1) ẇ = w(2 − e/2 + w/2), Y ln w = z·J, (ln α)˙ = w;
> (1.2) ż_P = −YJ_P + (w/2)z_P − z_Q² + J_Q², J̇_P = (−1+w/2)J_P − Yz_P;
> (1.3) ż_Q = −YJ_Q + (w/2)z_Q + x_Pz_Q − J_PJ_Q, J̇_Q = (−1+w/2)J_Q − Yz_Q − x_PJ_Q + J_Pz_Q.

*Kasner states.* J = w = z_Q = 0, z_P = c. The contraction rates are (c(c−2)/4, c/2, 1−c/2) in the directions (θ, x, y). Their sum is κ = 1+c(c−2)/4 ≥ 3/4. They are flat exactly for **c = 2** (long axis ∂ₓ, the field without twist), **c = 0** (long axis ∂_y), and |c| → ∞ (long axis θ).
*Twist.* By (1.1) the twist grows at a Kasner state for |c| < 2 and decays for |c| > 2. At c = 2 the linear rate is 0. So the linear theory does not decide c = 2.
*Without θ-dependence* (w+z_P²+4)/z_P is conserved for z_Q = J = 0. So a twist passage maps c to 4/c, and α is multiplied by (4/c²)².

---

## 2. The flux integrand in these variables

### 2.1 Areal slices
In the time τ the tensor k = NK has the entries

 k_θθ = (|x|²+|J|²+w−1)/4, k_orbit = ½[1+x_P, x_Q; x_Q, 1−x_P], |k_θy| = ½√w, k_θx = 0.

So κ = (3+|x|²+|J|²+w)/4. The Hamiltonian constraint becomes κ²−|k|² = |J|²/2 [PROVED, checked]. So N² times the scalar curvature of the slice is −|J|²/2 ≤ 0. Identity (2.1) of FLUX_FLAT.md gives, with δ the difference of the two smaller eigenvalues,

> (2.1) **P = κ − λ_max ≥ (δ²+|J|²)/(4κ) ≥ 0 on every areal slice.** [PROVED]

So κ−k(v,v) ≥ 0 for every curve with |v| < 1. This holds for all T² data with twist.

### 2.2 The flux criterion for areal slices
ln R is not harmonic when w ≠ 0. The vector field with label measure dθdxdy along the normals is still divergence free. Let V be the density of the slice volume with respect to dθdxdy, N_a the proper lapse of R, and g_α = Y ln α. Then V/N_a = Rα^{−1/2}.

> **Proposition 1 [PROVED].** *Along a vertical curve of a boundary chart, with E and v as in the flux criterion,*
> (2.2) d ln(EV)/dτ = −[κ − k(v,v)] − ½v^θ g_α + (an error bounded by C|Γ| ds/dτ).
> *So if Γ ∈ L¹_loc, then for almost every vertical curve lim inf ∫(κ−k(v,v)+½v^θg_α)dτ < ∞.*

*Proof.* As in FLAT_KASNER.md Theorem 2. The acceleration term of E is −E v^θ e_θ(ln N_a). The term from V is +E v^θe_θ(ln V). The sum is E v^θe_θ ln(V/N_a) = −½E v^θ e_θ ln α. Use N_a dτ-normalization: R N_a e_θ = Y. The flux bound and Fatou's lemma are unchanged. ∎

In harmonic time t the term g_α is absent, and the tilt of ∇t against ∇R appears in its place. For a T²-invariant lapse, y_± = (∂_τ ± Y)t satisfies the linear equations of z_P±J_P without the quadratic terms. These preserve y_± > 0. So **∇t stays timelike in the whole contracting direction.** [PROVED]

### 2.3 Divergence in terms of asymptotic quantities
At an angle with limit state c the integrand tends, for the best curve, to κ − max(c(c−2)/4, c/2, 1−c/2). This is 0 only for c ∈ {0, 2}. So:

| limit at the angle | areal integral along curves to the angle |
|---|---|
| \|c\| > 2 (or 0 < \|c\| < 2 on infinitely many time intervals of fixed length) | +∞ |
| c = 2 | decided by ∫(ζ²+w+\|J\|²), ζ = z_P−2. Excluded for K ≠ 0 at regular angles by Theorem 1 |
| no limit, ∫w dτ = ∞ | not decided |

---

## 3. Two monotone integrals

> **Proposition 2 [PROVED, checked symbolically].** *Let ρ_H = (e+w+4)α^{−1/2} and ρ_K = (|x|²+|J|²+w+3)α^{−1/2}. Then*
> (3.1) ∂_τρ_H + ∂_θ(2R z·J) = −2(z_Q²+J_P²)α^{−1/2},
> (3.2) ∂_τρ_K + ∂_θ(2R x·J) = −2(J_P²+J_Q²)α^{−1/2}.
> *Both currents are causal. So ∫ρ_H dθ and ∫ρ_K dθ do not increase toward the singularity, and*
> (3.3) ∫_{τ₀}^∞∫(|J|²+z_Q²)α^{−1/2}dθdτ < ∞.

*Causal:* characteristics have dθ/dτ = ±R√α, and |2z·J| ≤ e. The flux of (3.1) through the curve dθ/dτ = +R√α is R(|z_−|²+w+4) ≥ 0, and through the other family it is R(|z_+|²+w+4). For (3.2) replace z by x and 4 by 3.

*Relation to known energies.* BCIM and Isenberg–Weaver use ∫h and ∫h+…, which **increase** toward R = 0 [CITED, gr-qc/0304019, Lemma 1 and Lemma 3]. The term 4α^{−1/2} changes the direction. I did not find (3.1) or (3.2) in the opened sources. This is not a claim of priority.

Similarly, for constant c the density ρ_c = (|z−c e_P|²+|J|²+w)α^{−1/2} satisfies
(3.4) ∂_τρ_c + ∂_θ(2R(z−ce_P)·J) = [−2(z_Q²+J_P²)+2c(z_Q²−J_Q²)−((c²−4)/2)w]α^{−1/2}. [PROVED, checked symbolically]

---

## 4. The light-cone estimate at almost every angle

Write dℓ = α^{−1/2}dθ. For an angle θ₀ let C(θ₀) be the union of the quotient pasts of the points (τ,θ₀), and I(τ) its slice at time τ. Put G = {θ : ∫w dτ < ∞} = {θ : α_∞(θ) < ∞}, where α_∞ = lim α. α does not decrease in τ.

> **Theorem 1 [PROVED].** *Let a smooth T²-symmetric vacuum solution on T³ have nonzero twist, and let it not be flat Kasner. For almost every θ₀ ∈ G there is M < ∞ such that, as τ → ∞:*
> *(a) I(τ) has θ-length between M^{−1}R and MR; α is bounded on C(θ₀); sup_{I(τ)}w → 0 and ∫sup_{I(τ)}w dτ < ∞;*
> *(b) sup_{I(τ)}(|z|+|J|) ≤ M;*
> *(c) with c(τ) = z_P(τ,θ₀): sup_{I(τ)}(|z−c(τ)e_P|+|J|) → 0, and sup_{I(τ)}|Y^k(z,J)| → 0 for each k ≥ 1;*
> *(d) c(τ) has a limit point c\* ∉ {0,2}. So c(τ) does not tend to a flat state;*
> *(e) 𝒦 is unbounded on C(θ₀).*

Call an angle **regular** if (a) to (e) hold.

### 4.1 Proof of (a) and (b)

*Step 1, width.* Let G_A = {α_∞ ≤ A}. Almost every θ₀ ∈ G_A is a density point. So there is s₀ with |G_A∩𝒥| ≥ ½|𝒥| for each interval 𝒥 with end point θ₀ and |𝒥| ≤ s₀. A characteristic has dℓ = R dτ = −dR. So a characteristic that goes from the end of I(τ) to θ₀ sweeps an interval 𝒥 with ∫_𝒥 α^{−1/2}dθ ≤ R(τ). Since α ≤ A on half of 𝒥, |𝒥| ≤ 2√A R for small R. Since α ≥ a₀ > 0, |𝒥| ≥ √a₀ R.

*Step 2, energy.* Fix a set E ⊂ G_A on which s₀ is uniform. The sets E exhaust G up to measure zero. Put H(τ,θ₀) = ∫_{I(τ)}ρ_H dθ. Let E_m be the set of θ₀ ∈ E with H(τ,θ₀) > mR for some τ. Choose such cells greedily with decreasing R, so that |θ_i−θ_j| ≥ 8√A max(R_i,R_j). Then intervals of length 16√A R_i cover E_m. The past of a later cell stays in its own cone. So at the earlier time it is disjoint from the earlier cell, and the cells form an achronal set. The divergence theorem for (3.1) on the union of their pasts gives Σ mR_i ≤ ∫ρ_H dθ(τ₀). So |E_m| ≤ C/m. Hence sup_τ H/R < ∞ at almost every θ₀.

*Step 3, dissipation.* Fubini's theorem and Step 1 give
 ∫_E dθ₀ ∫dτ R^{−1}∫_{I(τ)}(|J|²+z_Q²)dℓ ≤ C∫∫(|J|²+z_Q²)dℓdτ < ∞.
So at almost every θ₀
(4.1) ∫dτ R^{−1}∫_{I(τ)}(|J|²+z_Q²)dℓ < ∞.

*Step 4, twist.* By (1.1), |∂_θ ln w| ≤ e α^{−1/2}/(2R). So the oscillation of ln w on I(τ) is at most H/(2R) ≤ M/2. So sup_{I(τ)}w ≤ e^{M/2}w(τ,θ₀), which is integrable. The cones are nested, so (ln α)˙ = w bounds α on C(θ₀).

*Step 5, sup bound.* From (1.2), (1.3), along dθ/dτ = +R√α,
(4.2) |z_+|˙ ≤ (w−½)|z_+| + ½|z_−|,
and the same for z_− along the other family. By the flux of (3.1), ∫|z_−|²dτ over one unit of τ on such a curve in C(θ₀) is ≤ CM. So sup_{I(τ+1)}|z_±| ≤ e^{−1/2+∫sup w}sup_{I(τ)}|z_±| + C√M. Iteration gives (b). Then (ln w)˙ is bounded at θ₀ and w ∈ L¹, so w → 0. ∎

(4.2) is the Gowdy-type light-cone estimate that [RS2] 3.3 asked for. It uses sets of positive measure in an essential way.

### 4.2 Proof of (c)
*Mean-square convergence.* On slabs of fixed length, (4.1) gives J, z_Q → 0 in L² of the cell, and w → 0. Use null coordinates on a slab. They are comparable with (τ,θ/R). By (1.2), z_P+J_P changes along one characteristic family by small amounts in L¹. The same holds for z_P−J_P along the other family. The difference 2J_P is small. So z_P is close in L² to a constant c′ on the cell.

*Sup convergence.* By (3.4) with c = c′, the normalized integral of ρ_{c′} stays small for a fixed time T. Its flux bounds ∫|z_±−c′e_P|² on characteristics. The differences z_±−c′e_P satisfy transport equations with damping −½ and a source that is linear in the other difference, up to quadratic terms and w. So their sup at time τ+T is at most Ce^{−T/2}+o(1). T is arbitrary.

*Derivatives.* [∂_τ,Y] = (−1+w/2)Y. So Y^k(z,J) has additional damping −k. Let δ be the sup of |z−ce_P|+|J|+w, and M_k the sup of |Y^k(z,J)| on I(τ). The interval I(τ) has bounded length, above and below, in the variable of Y. Interpolation for the products gives Ṁ_k ≤ (−k+C\*+Cδ)M_k+Cδ with C\* = 2+sup|c|. So M_k → 0 for k > C\*, and by interpolation for all k ≥ 1. ∎

### 4.3 Proof of (d): the flat state
At θ₀, (1.1) gives (ln w)˙ = 2−c²/2+o(1), and w → 0. So lim sup|c| ≥ 2. The function c(τ) is continuous. If no limit point lies outside {0,2}, then c → 2. **Assume c(τ) → 2.** Put

 ζ = z_P−2, b = Yz_Q, all at θ₀.

*Decay rates.* By (c), all quantities ζ, z_Q, J, w, and Y^k(z,J) are small on I(τ). The linear rates at c = 2 are: Y^kz_P, k ≥ 1: −k. Y^kJ_P: −1−k. Y^kz_Q: 1−k. Y^kJ_Q: −2−k. Let q be the sup on I(τ) of |Y^k(z_Q,J_Q)|, k ≤ 1. Let q₂ be the same for 2 ≤ k ≤ 4, and p the sup of |Y^kz_P|, 1 ≤ k ≤ 4, and |Y^kJ_P|, 0 ≤ k ≤ 4. The transport equations close for each k without loss of derivatives. They give, for some κ₁ > 0,

 p(τ) ≤ Ce^{−κ₁τ}+C∫e^{−κ₁(τ−s)}q² ds, q₂(τ) ≤ Ce^{−κ₁τ}+C∫e^{−κ₁(τ−s)}(p+w q)q ds.

(The derivatives of w produce only terms with a factor w·(p+q²), by Y ln w = z·J.)

*Growing mode.* z_Q(θ₀) has linear rate +1, and it tends to 0. So it equals minus an integral over **future** times of e^{−(s−τ)}(−YJ_Q−J_PJ_Q). So |z_Q(θ₀)| is bounded by a weighted future sup of q₂+pq.

*Reduction to b.* Equation (1.3) gives ḃ = (ζ+w)b+O(q₂+pq), and J_Q = −b/2+j with j̇ = −2j+O((|ζ|+w)|b|+q₂+pq). Let b̄(τ) = sup_s e^{−κ₂|s−τ|}|b(s)|, κ₂ small. The estimates give q ≤ C b̄+Ce^{−κ₂τ}. Since ḃ = o(1)b̄+O(e^{−κ₂τ}), also b̄ ≤ (1+o(1))|b|+Ce^{−κ₂τ}. So

 q ≤ C|b|+Ce^{−κ₂τ}, and p, q₂, and z_Q(θ₀) are O(b²)+O(wb)+O(e^{−κ₂τ}), with z_Q(θ₀), q₂ = o(b).

*Quasi-static values.* From (1.2), Y²z_P = −b²+…, YJ_P = b²/2+…, and J_Q² = b²/4+…. So

> (4.3) **ζ̇ = w − b²/4 + ℰ₁, ẇ = −2ζw + ℰ₂, ḃ = ζb + ℰ₃,**
> with ℰ₁, bℰ₃ = O((w+b²)(|ζ|+w+|b|)) + O(e^{−κ₂τ}) and ℰ₂ = O(w(ζ²+w+b²)).

*Conserved quantity.* Let **I₀ = ζ²+w+b²/4.** The leading terms of (4.3) give İ₀ = 0 exactly (checked). Each error term in İ₀ contains a factor w or b², times a quantity of order I₀, or it is exponentially small:

 |İ₀| ≤ C(w+b²)I₀ + Ce^{−κ₂τ}.

(Examples: ζ·b²|ζ| ≤ b²I₀, |ζ||b|³ ≤ 2b²I₀, and wζ² ≤ wI₀.) Three facts finish the proof.
- ∫w dτ < ∞, since θ₀ ∈ G.
- ∫b²dτ < ∞, by (4.1), because J_Q² ≥ b²/8 − (small multiple of b²) − Ce^{−κ₂τ} on the cell.
- (ln w)˙ → 0 and **w > 0, because K ≠ 0**. So I₀ ≥ w ≥ ce^{−κ₂τ/2}, and the exponential error is integrable relative to I₀.

So |d ln I₀/dτ| is integrable, and I₀ has a positive lower bound. But c → 2, w → 0, and b → 0 give I₀ → 0. Contradiction. ∎

*Meaning.* For K = 0 the same argument gives no contradiction if b = 0: the flat plateau of polarized Gowdy has ζ = w = b = 0. With twist, w cannot vanish. The center dynamics is the motion of a particle that passes the flat state once: w is ~ I₀ sech²(√I₀ τ) for b = 0. The time of passage is I₀^{−1/2}.

### 4.4 Proof of (e)
Let c(τ_n) → c\* ∉ {0,2}. By (c) the state on I(τ_n) converges, with all Y-derivatives, to the Kasner state c\*. The curvature in units of N = RN_a is a fixed polynomial of z, J, √w, and their first Y- and τ-derivatives; τ-derivatives are given by Lemma 1. (The one component that needs a second derivative of ln α enters through g_α; it tends to 0 by Section 4.5.) So N⁴𝒦 → −16κk₁k₂k₃ = **c\*²(c\*−2)²κ > 0.** Also −(ln N)˙ = (3+|x|²+|J|²−w)/4 ≥ 3/4−w/4. So N ≤ Ce^{−3τ/4}, and 𝒦(τ_n,θ₀) → ∞. ∎

### 4.5 The flux integral at regular angles
> **Proposition 3 [PROVED].** *At almost every θ₀ ∈ G, each causal curve that ends at θ₀ satisfies ∫(κ−k(v,v))dτ = ∞ and ∫|g_α|dτ < ∞.*

*Proof.* (1.1) gives ġ_α = (−1+w/2)g_α+w z·J. Since ∫sup w < ∞ and z·J is bounded, sup_{I(τ)}|g_α| is integrable. By (2.1) the first integrand is ≥ 0. Near c\* ∉ {0,2} it is ≥ c₁ > 0. Since ċ → 0, this holds on infinitely many intervals of fixed length, uniformly on the cell. ∎

So at these angles the criterion of Proposition 1 applies also without a condition on 𝒦.

---

## 5. Consequences for (R) and (D-Φ)

> **Theorem 2 [PROVED].** *Let the solution be as in Theorem 1, and let W be a boundary chart at the contracting end with 𝒦 bounded on J⁻(W)∩J⁺(Σ). Then one of the following holds.*
> *(A) There is a nonempty open interval of angles on which ∫w dτ = ∞ almost everywhere.*
> *(B) All vertical curves of W end at one angle θ₀, and θ₀ is not regular.*

*Proof.* Suppose (A) is false. Then L(s) = ∫₀^s α_∞^{−1/2}dθ is strictly increasing. A causal curve after time τ that moves from θ₁ to θ₂ satisfies |L(θ₁)−L(θ₂)| ≤ R(τ). So each vertical curve has a limit angle θ_∞(z). The convergence is uniform, so θ_∞ is continuous on D. If θ_∞ is not constant, its image contains an interval. G has positive measure in it. So the image contains a regular angle θ₀ = θ_∞(z). The quotient past of the curve over z contains C(θ₀) up to its boundary, since the cone at (τ,θ₀) has positive width. From each point of the curve, causal curves orthogonal to the orbits reach a point over each point of this past. 𝒦 is constant on the orbits. So 𝒦 is bounded on C(θ₀). This contradicts Theorem 1 (e). ∎

> **Corollary 1 [PROVED, from [RS2] Theorem B (a)].** *If every angle is regular, then (d,N₀) ∈ 𝓡ˡᵒᶜ at the contracting end for **every** smooth lapse N₀, without a symmetry condition on N₀.* (Each future inextendible causal curve ends at some angle, and c ≥ |𝒦| is unbounded in its past.)

- *Where this applies.* The open sets of polarized data in arXiv:2101.03167 have |z| → a limit > 2 uniformly [CITED], so all angles are in G with uniform bounds. By [RS2] openness, each (d,N₀) then has, for each ε and Λ, a neighborhood in all vacuum data, without symmetry, that lies in 𝒪^Φ_{ε,Λ}.

> **Corollary 2 [PROVED]: no flat plateau.** *For K ≠ 0 there is no set of positive measure of angles at which the solution converges to the flat state c = 2 (or c = 0) with ∫w dτ < ∞.*

This is the exact analog of the exceptional case "v_∞ ≡ 1 on an interval" in Gowdy symmetry. There it is the only source of extensions (FLAT_KASNER Corollary 3). It agrees with Li's theorem in W^{1,4}_loc, whose proof also has no generic condition.

### 5.1 What this gives for (D-Φ), and the exact missing step
Let F_Λ(d) > 0. By Theorem 1 (e), c → ∞ along the cone of almost every angle of G. So data with F_Λ > 0 must carry flux at other angles. **No perturbation is needed at regular angles.** Two inputs are missing.

> **(M1) [OPEN].** *For a dense set of data: at almost every angle with ∫w dτ = ∞, 𝒦 is unbounded in C(θ₀), or the flux integral tends to infinity.*
>
> **(M2) [OPEN].** *For a dense set of data: the flux measure μ of the harmonic time has no positive part that concentrates on the null set of exceptional angles, and m ≥ −M on {c ≤ Λ}.*

(M1) and (M2) together give (D-Φ) in the class, by [RS2] Theorem B (b). A stronger single statement is: *for a dense set of data 𝒦 is unbounded in C(θ₀) for every θ₀*. It gives (D-loc) for all lapses.

*Why the proof stops at (M1).* On S¹∖G the function α tends to ∞. So the conformal length ∫α^{−1/2}dθ of a cell is no longer comparable with its label measure. The bound H/R ≤ M is then lost. The integrals (3.1) and (3.2) control only the energy per label. They permit normalized states with |z| unbounded, and this happens: a twist passage maps c to 4/c, and c near 0 gives a large value.
*Why it stops at (M2).* Theorem 1 uses densities of measures, so a null set is lost. μ can have a singular part there. In areal slices the lower bound of m fails only through ∫|g_α|, since P ≥ 0. So **(M2) for the areal integral follows from one estimate: sup ∫|g_α|dτ < ∞ over all causal curves with c ≤ Λ.**

*Remark [INFERENCE].* If the density limit of z_Pα^{−1/2} at θ₀ is not zero, then the Cauchy–Schwarz inequality with ρ_H bounds the normalized energy, and the argument of 4.1 indicates θ₀ ∈ G. So S¹∖G should be, up to a null set, the set where the asymptotic momentum of ln|∂ₓ|² vanishes. In the polarized class this is one condition on one function. I did not write the proof, because the cells can shrink irregularly.

---

## 6. Search for a counterexample

A counterexample is an open set of twisted data with an extension through a chart whose past has bounded 𝒦.

| candidate | decision |
|---|---|
| flat plateau c = 2 on an interval (smooth horizon of Gowdy type) | **excluded for every twisted datum** (Corollary 2) |
| horizon whose null direction is ∂_y, or another field with twist (c = 0) | excluded at regular angles: w grows at rate 2 there |
| null direction not constant in θ | excluded at regular angles: z_Q → 0, so the limit direction is ∂ₓ or ∂_y |
| R does not tend to 0 | excluded by Isenberg–Weaver, except flat Kasner |
| flat state at isolated angles | not excluded by Theorem 1 (null set). A chart must then lie over one angle, case (B) |
| interval with ∫w = ∞ | **not excluded**, case (A). Extension would need repeated returns to c near 2 or c near 0 whose total integral is finite. No example found |
| chart over one exceptional angle | not excluded for Γ ∈ L¹_loc. Excluded in W^{1,4}_loc by Li [PROJECT] |

*Polarized subclass (A ≡ 0).* Here z_Q = J_Q = 0 and Lemma 1 is scalar. The function ln|∂ₓ|² is harmonic: z_P±J_P satisfies the same equation as y_± in 2.2. So z_P±J_P > 0 on one slice implies z_P±J_P ≥ m₀ > 0 for all later times [PROVED, comparison]. (4.3) has b = 0, and the flat state is passed once. Kasner limits with |c| > 2 are stable. I found no polarized mechanism for (A) except a zero of the asymptotic momentum, which is expected at isolated angles for most data [INFERENCE]. Without polarization, z_Q and J_Q return the solution from |c| > 2 to |c| < 2, and endless oscillation is the expected behavior (Berger–Isenberg–Weaver gr-qc/0104048, abstract and Section on the bounces [CITED]: the twist term grows for −1 < v < 3, the same interval as |c| < 2).

---

## 7. Numerical tests

Method: fourth order in space, Runge–Kutta in τ, from R = 1 to R = e^{−7}. Memory is small, and each run is shorter than 10 minutes. [NUM]

**Flat state (`center.py`), full equations near one zero of z_Q.** I₀ stays constant to a few percent, while its three parts change by large factors:

| start (b, w, ζ) | τ | ζ | w | b | I₀ |
|---|---|---|---|---|---|
| (0.1, 0.02, 0) | 1 → 12 | 0.021 → 0.078 | 0.0197 → 0.0036 | 0.103 → 0.255 | 0.0229 → 0.0259 |
| (0.3, 10⁻⁴, 0) | 1 → 12 | 0.010 → −0.135 | 0.0001 → 0.0005 | 0.303 → 0.111 | 0.0231 → 0.0218 |
| (0.05, 0.0025, −0.1) | 1 → 12 | −0.097 → −0.015 | 0.0030 → 0.0132 | 0.045 → 0.024 | 0.0130 → 0.0136 |

Also J_Q ≈ −b/2, as used in 4.3.

**Evolutions (`evolve.py`) at τ = 7.**

| run | points | fraction with \|z_P\| < 1.9 | median z_P | median ln α | areal ∫P, min / median | max ∫\|g_α\| | defect of (3.1), part of initial value |
|---|---|---|---|---|---|---|---|
| polarized, K = 0.3, z_P > 0 at the start | 4096 | 0 | 4.42 | 2.81 | 0.76 / 4.87 | 6.0 | 10⁻⁵ |
| polarized, K = 1, z_P changes sign | 4096 | 0.023 | 4.11 | 3.80 | 2.24 / 6.09 | 57 | 4·10⁻⁴ |
| polarized, K = 0.1, z_P changes sign | 4096 | 0.10 | 2.40 | 3.69 | 0.03 / 2.23 | 44 | 2·10⁻² |
| two polarizations, K = 0.1 | 4096 | 0.78 | 0.48 | 7.19 | 2.26 / 3.04 | 16 | 2·10⁻² |
| two polarizations, near c = 2, K = 0.3 | 1024 | 0.21 | 1.85 | 7.31 | 0.17 / 1.22 | 0.33 | 3·10⁻³ |

- In the polarized runs most angles reach |z_P| > 2. The areal integral grows linearly at the median angle. In the first run it is equal for 1024 and 4096 points.
- ∫|g_α| is finite but large. Its large values are at spikes, where z_P changes sign.
- In the first run with two polarizations most angles are again in |z_P| < 2 at τ = 7, where w grows at the linear level. So a further twist passage is expected. This agrees with oscillation, and the runs are too short to show more.
- The spikes are not resolved in the last three runs (the constraint fails there, also for 4096 points). These runs are only qualitative. The run near c = 2 with 4096 points and a run with K = 1 (1024 points) are in the logs. The run with K = 1 and 4096 points was stopped.
- I measured the areal integral along normals. It is a substitute for Φ, not Φ itself.

---

## 8. Final statement

| statement | status |
|---|---|
| Lemma 1, Propositions 1 and 2 (equations, integrand, two monotone integrals) | claimed; identities checked symbolically |
| Theorem 1: light-cone estimate, no flat limit, unbounded 𝒦, at almost every angle with ∫w dτ < ∞ | claimed |
| Theorem 2: (R) for every twisted datum except cases (A) and (B) | claimed |
| Corollary 1: data with all angles regular are in 𝓡ˡᵒᶜ for all lapses | claimed |
| (D-Φ) in the twisted class | **open**; sufficient: (M1) and (M2) |
| (R) in the twisted class, Γ ∈ L¹_loc | **open** in cases (A) and (B) |
| (R) in the twisted class, W^{1,4}_loc | conditional on Li's preprint [PROJECT] |
| counterexample | none found |

**Next step.** Prove (M1) in the polarized class: show that ∫w dτ = ∞ holds only on a null set, for a dense set of data. Use the harmonic function ln|∂ₓ|² and its asymptotic momentum. A second reading of Sections 4.1 (covering argument) and 4.3 (reduction to (4.3)) should come first.

**Supported wording:** "For T²-symmetric vacuum solutions on T³ with nonzero twist, at almost every angle at which the twist density is integrable in logarithmic areal time, the solution does not converge to a flat Kasner state, and the Kretschmann scalar is unbounded in the past of the angle. (One report, no review.)"
**Not supported:** "(D-Φ) holds for T² data", "(R) holds for T² data", and "the Kretschmann scalar is unbounded at every angle".

## 9. Weak points and record
1. Section 4.3: the constants in the nonlocal bounds for q, q₂, and p are not written. The sup norms use all of I(τ), and the cone property must be used for backward transport. The structure "each error has a factor w or b²" is the decisive point. A reviewer should check it first.
2. Section 4.1, Step 2: the covering argument needs the lengths in Step 1 for all chosen cells. They hold for small R only. The initial time must be chosen after E.
3. Section 4.4 states the polynomial form of the curvature without the full list of components.
4. Theorem 2 concerns the contracting end only.
5. The twist constant of ∂ₓ vanishes only after a linear change of the Killing fields. If the new ∂ₓ is not periodic, the quotient changes, but all statements here are local in the orbits.
6. *Opened:* gr-qc/0304019 (Sections 2 and 3); 2101.03167 (main theorem); gr-qc/0104048 (parts); gr-qc/9702007 (source opened, text not fully legible; quoted through gr-qc/0304019); 0710.1351 (introduction, theorems; Λ > 0 with R₀ > 0 on the boundary, so not applicable here); LeFloch–Le Floch arXiv:2605.31585 (abstract, two theorems: existence up to R → 0 with square-integrable connection, no asymptotics). Dafermos–Rendall gr-qc/0610075 (downloaded, not read; it needs collisionless matter).
7. *Not opened:* Ringström, Commun. Math. Phys. 334 (2015) 1299 (title only, no arXiv version found); LeFloch–Smulevici 1012.5931 (theorem list only); Li's preprint (download failed).
8. *Search:* two web queries and five arXiv queries on T² symmetry with twist. No statement like Theorem 1 was returned. This is not a claim of priority. All downloads are deleted.

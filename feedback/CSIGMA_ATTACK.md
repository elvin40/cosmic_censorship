# An attack on (C_σ): exact logical form, the sharp linear threshold, and a wave equation in which the analog is false (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_CSIGMA_ATTACK.md`. Theorem 2 holds, for the linear equation on a fixed vertex only; it coincides with Theorem S2 of `REVIEW_VACUUM_BRIDGE.md`. The claim "no weaker statement can replace (C_sigma)" fails as worded: for WCC it suffices to require (C_sigma) on open sets where the lifetime of null infinity is bounded (Proposition R of the review, one reader). The remark "Exact consistency" is not a check of sigma_c. The nonlinear order 6 is an outline only.

**Link to WCC/SCC:** the chain for WCC (Christodoulou's 1999 definition) assumes three statements: M1′ (null infinity), (C_σ) (a critical estimate along nested slices, σ ≥ 1, restricted to "near" ends), and M4′ (stability statement). The SCC chain also uses (C_σ). This run attacks (C_σ): a proof removes one assumed statement from both chains.

**Result: does not close (C_σ).** No assumed statement is removed.
**Implication:** the linear form of (C_σ) now has an exact regularity threshold for gravity. The nonlinear statement stays open, and its analog is false for a published wave equation, so a proof must use a property of vacuum gravity that this equation does not have.
**Verdict: good for the linear theory, neutral for the conjectures, bad for a proof of (C_σ) by general methods.**

One author (AI), one session, no second reader. Script, log: `csigma_attack/checks.py`, `checks.log`.
Marks: **PROVED HERE** (argument below, not refereed) / **CITED** (text opened, identifier) / **PROJECT** (statement of a project file, with its ledger level) / **OUTLINE** / **HEURISTIC** / **OPEN** / **REFUTED**.
[T4] = TOP_DOWN_4, [RT] = REVIEW_TOWERS, [RR] = REVIEW_REVERSE, [Lin] = CSIGMA_LINEAR, [RC] = REVIEW_CLAIMED, [MC] = MINIMAL_CHAIN, [SI] = SHEAR_INEQUALITY, [L] = ESTABLISHED_2. Conventions of [Lin]: L_Kg = 2g, s = scale, τ = −log s, ω = frequency for a K-invariant observer, κ = mean blueshift rate (ω ~ s^{−κ}).

## 0. Results

| no. | statement | mark |
|---|---|---|
| 0.1 | **Logical form.** (C_σ) holds if and only if each nonempty open set of data with unenclosed near ends contains a nonempty open set on which *every* datum has a tower with the *same* parameters (Theorem 1) | PROVED HERE, from PROJECT inputs |
| 0.2 | **No weaker statement can replace (C_σ) if M4′ is kept.** Each statement that does so implies (C_σ) for 𝒪 = X (Theorem 1 (iii)) | PROVED HERE |
| 0.3 | **Sharp linear theorem.** On homothetic vacuum vertices with regular center, (H1), (H2), the linear (C_σ) holds modulo finitely many smooth modes for all data of class H^{2+σ} if σ ≥ 0 and σ > σ_c = κ̄/(1−κ̄)−½. It fails for σ < σ_c ([L] 5.9 (a)). The ledger had left the range σ_c to k\*−2 undecided. At Kasner (−1,2,2)/3 and g_ε this range was 1.5 to 5.5 (Theorem 2) | PROVED HERE |
| 0.4 | No single order σ propagates at all known vertices: σ_c is unbounded on the Kasner vertices and on F(ε,c) | PROJECT rates, consequence PROVED HERE |
| 0.5 | **The dichotomy "moderate flux at every scale forces trapping or decay" concerns M4′ and not (C_σ).** Along each tower decay is already excluded, and bounded flux is part of the definition. A proof of it would prove "no unenclosed end has a tower" (Proposition 3) | PROVED HERE |
| 0.6 | The dichotomy is false if it uses only data in the past of the tip or on the past cone: Kasner (−1,2,2)/3, a smooth vacuum vertex with regular center, has constant nonzero strength at every scale and a section of its past cone that is not trapped | REFUTED, from PROJECT facts |
| 0.7 | Closing the shear gap 1.185 to 2.121 (or 2.44) is neither necessary nor sufficient for (C_σ) (Section 3.3) | PROVED HERE |
| 0.8 | **The analog of (C_σ) is false for critical corotational wave maps into S²**: an open set of data has singular ends, and none of them has a tower (Proposition 5) | PROVED HERE, from CITED Raphaël–Rodnianski 0911.0692 |
| 0.9 | The mechanism of 0.8, concentration of a static solution, is impossible in vacuum if the concentrating pieces converge in C² to a geodesically complete chronological limit (Proposition 6) | PROVED HERE, from CITED Anderson gr-qc/0001091 |
| 0.10 | The missing inequality and its test on the catalogue (Section 5) | OPEN |

**Plain meaning.** We want to know if a collapse of pure gravity, seen at smaller and smaller scales, always stays equally smooth after zooming. Near the good known patterns we now know exactly how smooth the start must be. For a general collapse this is still unknown. In a simpler wave equation the answer is no, because a small lump shrinks faster than the picture zooms. Gravity has no lump at rest of this kind, but other fast concentration is not excluded.

---

## 1. The exact statement, and what the chain uses

### 1.1 Statement
X = X_R (data equal to a Kerr slice outside a ball, C^∞ topology) or 𝒟. E = data with a near unenclosed TIP. E_t = data with such a TIP that has a tower: slices of size s_j = θ^js₀ with rescaled data bounded by one number n in H^{2+σ}×H^{1+σ} on a ball of radius 2 (T1), nested with a collar in the domain of dependence (T2), and timelike progress 1/m (T3); definitions in [T4] 1.4, 1.6.
> **(C_σ).** *For every open 𝒪 ⊂ X: if E∩𝒪 is nonmeagre, then E_t∩𝒪 is nonmeagre.*

Quantifiers: for each such 𝒪 there are nonmeagre many x; for each of these there are **one** TIP and **one** set of parameters (n,m,θ,ρ), which may depend on x; then the bounds hold **for all** j.

*Use in Lean* (`lean/Towers/Main.lean`, read, not built). `CSigma` enters only `proposition4` (`TheoremL ↔ CSigma ∧ IsMeagre badTower`), and there only with 𝒪 = X. `tower_of_pre` uses (T1) to (T3). So the chain uses exactly
> **(C_σ)_X:** *E nonmeagre ⇒ E_t nonmeagre.*

### 1.2 Theorem 1
Inputs (PROJECT): X is a Baire space; E is a countable union of closed sets ([RR] 1.3, [L] 1.6); E_t is the countable union of the closed sets Z_c = {y : Γ_c(y) ≠ ∅}, c = (𝐩,β,l,m) ([RR] 3.3, Lean `badTower_eq`).

> **Theorem 1 [PROVED HERE].**
> *(i) (C_σ) ⇔ int E ⊂ closure of int E_t.*
> *(ii) (C_σ) ⇔ each nonempty open 𝒪 ⊂ E contains a nonempty open 𝒪′ and there is one c with 𝒪′ ⊂ Z_c.*
> *(iii) Let L = "E is meagre", L_t = "E_t is meagre" (equivalent to M4′ at a residual set). A statement S has the property "S and L_t imply L" if and only if S implies (C_σ)_X.*
> *(iv) (C_σ) fails ⇔ there are a nonempty open 𝒪 ⊂ E and a dense G_δ subset of 𝒪 whose data have unenclosed near ends, and none of these ends has a tower.*
> *(v) If (C_σ) holds for every integer σ ≥ 1, then a residual subset of int E consists of data that have, for every σ, an unenclosed near end with a tower of order σ.*

*Proof.*
1. Let F = ∪F_i, F_i closed. Then F∖int F ⊂ ∪∂F_i is meagre. So in a Baire space F∩𝒪 is nonmeagre if and only if int F∩𝒪 ≠ ∅, for open 𝒪. Apply this to E and E_t. This gives (i).
2. (ii): if int E_t∩𝒪 ≠ ∅, it is a countable union of the relatively closed sets Z_c. By Baire's theorem one of them has interior there. The converse is clear.
3. (iii): "S ∧ L_t ⇒ L" is "S ⇒ (L_t ⇒ L)", and L_t ⇒ L is the contrapositive of (C_σ)_X.
4. (iv): by 1 and the definition, (C_σ) fails if and only if E_t is meagre in some nonempty open 𝒪 ⊂ int E. Then 𝒪∖E_t is residual in 𝒪, and it contains a dense G_δ since E_t is a union of closed sets.
5. (v): by (i) int E_t^{(σ)}∩int E is open and dense in int E for each integer σ. A countable intersection is residual. ∎

- *Use of (ii).* The bound n(x) may be taken locally constant. It is sufficient to find, in each open 𝒪 ⊂ E, **one** datum near which towers persist.
- *Use of (iii).* The task asked for a weaker statement that keeps the Lean chain valid. With M4′ unchanged none exists. If the class of towers is enlarged (for example bounds n_j ≤ φ(j) with one fixed growing φ, or the class (C_w) of GAS_LIMIT 3.4), (C_σ) becomes weaker and M4′ stronger. This is an exchange of content and not a gain.
- *Limit of (v).* The end may depend on σ. This is weaker than (C_∞) of REVERSE_ORDER 4.1, which asks for one end.

---

## 2. Side (b): the sharp threshold in the linearized regime

### 2.1 Statement
Setting of [Lin] Sections 1 and 2, with the repairs of [RC] 2. g = nonflat homothetic vacuum metric with regular center, (H1) (compact section Σ, spacelike outgoing lateral boundary), (H2) (negative mean of r := d log(sω)/dτ for each invariant measure μ of the trapped null flow 𝒯). 1−κ_μ = −(mean of r) ≥ ϱ > 0, κ̄ = max κ_μ = 1−ϱ. S(T) = linear evolution in wave gauge over log time T, followed by rescaling. E_k = H^k×H^{k−1}(Σ), V_k = data that satisfy constraints and gauge condition, 𝒢_k ⊂ V_k = pure gauge, closed ([RC] 2.3).

[L] 5.9 (a) has boundedness, modulo finite dimension, for k = 2+σ > ½+sup(1+2|κ|)/(1−κ). The term 2|κ| comes from gauge components.

> **Theorem 2 [PROVED HERE].** *For k ≥ 2 the essential spectral radius on the quotient satisfies*
>  (2.1) r_ess(S(T); V_k/𝒢_k) ≤ e^{Tγ}, γ = sup_μ{1−(k−½)(1−κ_μ)}.
> *So let σ ≥ 0, σ > σ_c := κ̄/(1−κ̄)−½. There are δ > 0 and a finite-dimensional space 𝒰 of smooth modes modulo gauge such that each linearized solution with data in V_{2+σ} has the form h = m+L_{Y_j}g+h_j, m ∈ 𝒰, ‖h_j‖ ≤ Ce^{−δj} in the rescaled norm of H^{2+σ}×H^{1+σ} at stage j, and Y_{j+1}−Y_j → 0 in rescaled components. So h satisfies the linear (C_σ) if its component in 𝒰 is zero.*
> *For σ < σ_c this is false on each closed subspace of finite codimension* (PROJECT, [RC] Theorem B). *The case σ = σ_c is undecided.*

*Idea.* High-frequency curvature sees only the two physical polarizations. Their size in the invariant frame is not changed by the boost of the parallel frame. The gauge part is removed at the end of each long time step, with a constant that does not depend on the length of the step.

### 2.2 Algebra at one null covector
Let p ≠ 0 be null and u timelike.
> **Lemma 1 [PROVED HERE; dimensions also checked numerically].**
> *(a) For symmetric a put (𝒦_pa)_{abcd} = the curvature symbol (p_ap_da_bc antisymmetrized in ab and in cd). Its kernel is {p⊙Y}. For each a there is exactly one Y(a), linear in a and of degree −1 in p, with (a−p⊙Y)(u,·) = 0. Then a−p⊙Y = −(p·u)^{−2}(𝒦_pa)(u,·,u,·) up to the normalization of 𝒦.*
> *(b) The algebraic curvature tensors W with p_[eW_ab]cd = 0, p^aW_abcd = 0, g^{ac}W_abcd = 0 form a space 𝒫_p of dimension 2, W = 𝒦_pa with a transverse and trace-free. If p and e₁, e₂ ⊥ p are parallel along a ray, and a = Σa_ABe_Ae_B, then |W| in the frame of an observer with frequency ω is a fixed multiple of ω²|a_AB|.*

*Proof.* (a) The remainder a′ = a−p⊙Y(a) has a′(u,·) = 0. Contract 𝒦_pa = 𝒦_pa′ twice with u: three of the four terms vanish. So 𝒦_pa = 0 gives a′ = 0. The equation for Y is solvable since p·u ≠ 0: first Y(u), then the other components.
(b) The first relation gives W = 𝒦_pa, by the pair symmetry. The second gives p^ba_bc ∥ p_c, so a is tangential to p^⊥ modulo p⊙Y. The third removes the trace on p^⊥/p. A change e_A → e_A+c_Ap changes a by p⊙Y and not W. So e_A can be taken orthogonal to u, and |W| ∝ |p|²|a_AB| with |p|² = 2ω². ∎

### 2.3 Proof of Theorem 2
All functions are written in coordinates (τ,y) with the powers of e^τ of the homothety removed. All coefficients are then smooth and independent of τ. Domains and cutoffs are those of [RC] 1.2: {w < a+c′τ}, which move outward more slowly than the outflow. So estimates lose a small piece of the domain and regain it in the time step. C₀ denotes constants independent of T. ‖h‖_k = norm in E_k on a slightly larger domain.

1. *Curvature equation.* Let W = linearized Riemann tensor of h (all indices down), in rescaled components. In vacuum □Rm = Rm\*Rm. Linearization gives
  (2.2) □W = Rm\*W+(terms with at most two derivatives of h, smooth coefficients).
 W ∈ H^{k−2}, and the energy estimate at this order needs the source only in H^{k−3}. The right side is in H^{k−2}. So it is of lower order: its H^{k−3} norm is ≤ C‖h‖_{k−1}.
2. *Polarization.* The linearized Bianchi identity, its contraction, and δRic = 0 give
  (2.3) ∇_[eW_ab]cd, ∇^aW_abcd, g^{ac}W_abcd = (terms in h and ∇h).
 Write W by its half-wave components U_±, of order k−2, with characteristic roots λ₊ ≠ λ₋. Apply (2.3) and its τ-derivative. Since λ₊ ≠ λ₋, the two relations separate U₊ and U₋ modulo one order. So the symbol Z_± of Lemma 1 (b), at the covector p_± = (λ_±,η), satisfies ‖Op(Z_±)U_±‖ ≤ C‖h‖_{k−1}, in the norm one order below the first-order symbol (H^{k−3}; for the trace H^{k−2}). Let P_± be the projection on 𝒫_{p_±}, orthogonal in an invariant frame. Z_± is injective on the complement. So 1−P_± = M Z_± with M smooth in η ≠ 0, and
  (2.4) ‖(1−Op(P_±))U_±‖_{H^{k−2}} ≤ C‖h‖_{k−1}.
3. *Rate on physical polarizations.* For geometric optics |a|²ω·(proper volume) is constant along rays, a = transverse amplitude. So on L²(dy) the quantity (sω)^{2(k−2)}|s²W|² = C(sω)^{2k}|a|² changes by the factor s^{−2}(sω)^{2k−1}, as in [Lin] (2.2). By Lemma 1 (b) this is the same factor for both polarizations, pointwise along each ray. So the generator, restricted to 𝒫, is the scalar 1+(k−½)r, r = d log(sω)/dτ. No matrix cocycle and no term 2|κ| occurs. 𝒫 is invariant, because parallel transport preserves Lemma 1 (b).
4. *Weight.* Let γ′ > γ. The additive function 1+(k−½)r has mean ≤ γ for each μ. As in [RC] 1.1 (Lemma 1, steps 1 to 3) there is a smooth bounded function f of (y,η), homogeneous of degree 0, with 1+(k−½)r+Hf ≤ γ′ on the relevant set, after the usual change beyond the collar. Put q = χ·(sω)^{k−2}e^f and 𝒱 = Σ_±‖Op(q)Op(P_±)U_±‖². The coefficients are smooth, so the classical calculus suffices. The cutoff terms have the good sign. With (2.4) for the terms that couple P_± and 1−P_±,
  d𝒱/dτ ≤ 2γ′𝒱+C𝒱^{½}‖h‖_{k−1}+C‖h‖²_{k−½}.
 The usual energy estimate gives ‖h(τ)‖_{k−½} ≤ C(T)‖h(0)‖_{k−½}. So with (2.4)
  (2.5) ‖W(T)‖_{H^{k−2}×H^{k−3}} ≤ C₀e^{(γ′+δ)T}‖h(0)‖_k+C(T)‖h(0)‖_{k−½}.
5. *Gauge at the end of the step.* Let h_± be the half-wave components of ζh(T), ζ = 1 on Σ. Put Y_± = Op(Y(·))h_± with the symbol of Lemma 1 (a) at p_±, u the invariant observer. Let Y solve □Y = 0 with data Y = Y₊+Y₋, ∂_τY = ΣOp(iλ_±)Y_±. Then L_Yg is a pure gauge solution in wave gauge, so it is in 𝒢_k. By Lemma 1 (a) the principal part of h−L_Yg on Σ is an operator of order −2 applied to U_±. So
  (2.6) ‖h−L_Yg‖_{E_k(Σ)} ≤ C₀(‖W(T)‖_{H^{k−2}×H^{k−3}}+‖h(T)‖_{k−½}).
6. *Quotient.* (2.5) and (2.6) give ‖[S(T)h]‖_{V_k/𝒢_k} ≤ C₀e^{(γ′+δ)T}‖h‖_k+C(T)‖h‖_{k−½}. S(T) maps gauge to gauge. So on the left h may be replaced by any representative of its class, and one takes a representative with ‖h‖_k ≤ 2‖[h]‖. E_k ⊂ E_{k−½} is compact on bounded sets (domains as in [RC] 2.2). So the image of the unit ball of the quotient is covered by finitely many balls of radius C₀′e^{(γ′+δ)T}. C₀′ does not depend on T. Nussbaum's formula for S(nT) gives (2.1).
7. *Conclusion.* If 2+σ > ½+1/(1−κ̄), then γ < 0. There are finitely many eigenvalues with modulus ≥ e^{−δT}. V_{k′} is dense in V_k for k′ > k (the constraint operator has a bounded right inverse, [RC] 2.4). So the finite-dimensional range of the Riesz projection is the image of V_{k′}, and the modes have smooth representatives ([Lin] Proposition 3). On the complement the quotient norm decays. This gives Y_j and h_j.
8. *Steps of Y_j.* L_{Y_{j+1}−Y_j}g = h_j−h_{j+1} is ≤ Ce^{−δj} at stage j+1. Y ↦ L_Yg is of finite type with closed range ([RC] 2.3). So Y_{j+1}−Y_j is ≤ Ce^{−δj} modulo a Killing field, and a Killing field can be subtracted from Y_{j+1}. ∎

*Checks.* `checks.log`, part 1: kernel of dimension 4; dimensions 20, 6, 3, 2 for the successive relations of Lemma 1 (b); the formula in (a) to 10⁻¹⁵. Part 2: parallel transport on Kasner, u = 1, 1.618, 3, over 12 units of τ: |W|/ω² is constant, 5.656854 = √32 (my first expected value, 4, was an arithmetic error; four orthogonal terms with |p|² = 2ω², |a|² = 2 give √32), while the component along the transversal null covector grows at the rate 2κ. So the old loss 2|κ| is a gauge component.
*Exact consistency.* Polarized waves on Kasner that depend on (t,x₃) only have the metric e^{2A}(−dt²+dz²)+t(e^{2ψ}dx²+e^{−2ψ}dy²), and ψ solves the scalar equation ψ_tt+ψ_t/t = ψ_zz, whatever A is. The direction x₃ carries κ̄ = p₃. So at least this physical polarization has the scalar threshold.

### 2.4 Numbers and consequences

| vertex | κ̄ | σ_c | order k now sufficient (k >) | earlier (k >) |
|---|---|---|---|---|
| Kasner (−1,2,2)/3; every g_ε | 2/3 | 1.5 | 3.5 | 7.5 |
| Kasner u = 1.618 / 3 / 10 | 0.8090 / 0.9231 / 0.9910 | 3.74 / 11.5 / 109.5 | 5.74 / 13.5 / 111.5 | 14.2 / 37.5 / 331.5 |
| F(1, 0.3) | 0.6800 | 1.63 | 3.63 | 7.88 |
| F(1,c), c/c\* = 0.9 / 0.999 | 0.7824 / 0.9673 | 3.10 / 29.1 | 5.10 / 31.1 | 12.3 / 90.2 |

1. **At the simplest vertices a tower of order σ = 2 propagates by itself in the linear theory. Order σ = 1 does not.** Before, σ > 5.5 was needed.
2. **No fixed σ works for all vertices of the catalogue** [PROVED HERE, from the rates]: σ_c = u+u²−½ → ∞ on the Kasner vertices, and κ̄ → 1 for F(ε,c), c → c\*. So a proof of (C_σ) by propagation of one fixed norm, which applies to all compact limit sets, fails at these examples. They are hidden. So the proof must use the hypothesis "unenclosed", or an order that depends on the limit set.
3. *Linear equation along a compact invariant set Λ.* With (H1_Λ), (H2_Λ) the same proof gives the contraction (2.5), (2.6), with sup over the invariant measures on 𝒯_Λ. The splitting in modes needs more on Λ [OUTLINE].
4. *Nonlinear theorem [OUTLINE].* In CSIGMA_NEAR Theorem 1 the order is k₀ = smallest integer > max(k\*,5), so k₀ = 8 at Kasner (−1,2,2)/3. With (2.5), (2.6) in place of the metric estimate, k₀ = smallest integer > max(½+1/(1−κ̄),5), so k₀ = 6. Needed and not written: the paradifferential form of (2.2) (the coefficient errors are of size ε times the top norm, and ε is chosen after T), and a nonlinear gauge change with the constant C₀ of (2.6). The number 5 comes from the use of C³ coefficients and not from the blueshift.
5. *Smooth data.* For smooth data the linear (C_σ) was known for every σ, modulo finite dimension ([L] 5.9). Theorem 2 adds data of finite regularity, and so the information which norm can be used in an induction over scales. **It does not enlarge the set of known ends with (C_σ).**

---

## 3. Side (a): thresholds and the dichotomy across scales

### 3.1 The two thresholds
- *Lower.* Smallness that gives regularity is known at the level of curvature or of first derivatives in L^∞ (EPS_REGULARITY Theorems 1, 3, PROJECT). For the flux of the shear it is open for smooth data and false for Hölder data ([L] 5.3).
- *Upper* [CITED, An–Luk 1409.6270, main theorem, TeX read]: the incoming cone is a Minkowski cone; Σ_{i≤7}‖∇^iχ̂₀‖_{L^∞L²(S)} ≤ a^{1/2} on a pulse of width δ; b₀ ≤ b ≤ a, δa^{1/2}b < 1; and inf over angles of ∫₀^δ|χ̂₀|² ≥ 4bδa^{1/2}. Then S_{bδa^{1/2},δ} is trapped. *Comparison with the use:* in units of the final radius the flux is ≥ 4 **at every angle**, and seven angular derivatives are bounded. A tip with moderate flux satisfies neither the lower bound at every angle nor the flat cone. So the theorem gives an upper threshold for one class of data and does not meet the lower threshold.

### 3.2 The dichotomy lemma
The proposed lemma: *if the scale-invariant strength Φ of a near end satisfies c ≤ Φ ≤ C at infinitely many scales, then the end is trapped (accumulation) or Φ → 0 (decay).*

> **Proposition 3 [PROVED HERE, from Lemma A of [RT]].** *Let Φ: 𝒟_n → [0,∞) be continuous and zero only on flat data. For each tower there are c, C with 0 < c ≤ Φ ≤ C at every stage. So decay never occurs along a tower. If the dichotomy holds for all towers, then E_t = ∅.*

*Proof.* (T4) holds at every stage of a tower. 𝒟_n is compact, and {‖Rm‖_{L²} ≥ 1/m} is a closed subset without flat data. So Φ has a positive minimum and a finite maximum on it. If the dichotomy holds, each tower belongs to an enclosed end. ∎

- **Consequence.** The dichotomy, if true, implies M4′. It says nothing on (C_σ), because its hypothesis Φ ≤ C is the conclusion of (C_σ). With E_t = ∅, (C_σ) is the same as Theorem L. So the gap between the two thresholds belongs to M4′.
- *Exact examples.* At a homothetic vertex each scale-invariant functional is constant. At an echoing solution it is periodic.

| example | Φ over the scales | trapped? | effect on the dichotomy |
|---|---|---|---|
| Kasner (−1,2,2)/3, smooth vacuum, regular center | constant, for example t²\|E\| = 0.544 | not on N: one section has positive expansion ([L] 3.2 (a)); yes outside, radius > 6t | **false for data in P∪N**; not false for data on a large exterior ball |
| F(ε,c), c < c\*; g_j | constant | outside ([L] 3.7) | the same kind of example, as far as sections of N are untrapped |
| golden-ratio Bianchi II | returns to its first value | every stage (MARGIN Theorem 3) | no monotone functional gives the proof ([L] 4.1) |
| naked echoing scalar solutions (threshold solutions) | periodic | no | **false with a scalar field**. They have growing modes, so E_t is still meagre near them |
| stable sigma-model vertex | constant | no | false with matter, on an open set |
| k-family, Rodnianski–Shlapentokh-Rothman | constant or bounded flux | no | false for finite regularity at N |

- So "trapping or decay" cannot hold for all ends in a theory with threshold solutions. In vacuum no unenclosed example is known, and the dichotomy on exterior balls is **OPEN**. It is stronger than M4′, which permits unenclosed unstable ends. The correct trichotomy is: trapping, or decay (not along a tower), or an unenclosed bounded orbit, which must be unstable. The third case is M4′.

### 3.3 What closing the shear gap means
The number 1.185 is a lower bound for sup|χ̂| on N at nearly flat data, 2.121 bounds all methods that use N alone, and untrapped formal exteriors exist at 2.31 and 2.44 ([SI], [L] 3.9 (f)). Closing the gap would mean: *each homothetic vertex with regular center has shear in the range in which its exterior is trapped.* The values 2.31 and 2.44 show at the formal level that this cannot follow from N.
> **Proposition 4 [PROVED HERE].** *(i) Not sufficient: no bound on the flux of the shear, even by an arbitrarily small number, bounds the norm in (T1). (ii) Not necessary: (C_σ) is a statement on ends with any bounded value of the shear.*

*Proof.* (i) Vacuum plane waves −2du dv+L²(e^{2β}dx²+e^{−2β}dy²), L″ = −β′²L, β = ν^{−3/2}sin νu: the flux density β′² has mean ν^{−1}/2 → 0, and the curvature is ~β″ ~ ν^{1/2} → ∞ on a unit box. (ii) (T1) contains no threshold, and by Theorem 1 (C_σ) does not change if all ends with towers are trapped or none is. ∎
*Scope of (i):* it is a local family, and not one solution with a tip. It excludes an estimate of the norm at one stage by the fluxes near that stage.

---

## 4. Side (c): the conclusion assumed, and a wave equation in which (C_σ) is false

**What the conclusion asks.** By Theorem 1 (iv) a failure of (C_σ) is an open set of data in which typical ends have no tower. If (T2), (T3) and the width hold, this means that the normalized norm is unbounded: the solution concentrates at a scale λ(s) with λ/s → 0 along a sequence. This is the case A = ∞ of [MC] 4.

### 4.1 It occurs for critical wave maps
**CITED** (Raphaël–Rodnianski, 0911.0692, Theorem 1.1, TeX read). Corotational wave maps ℝ^{2+1} → S², homotopy index k ≥ 1: *"There exists a set 𝒪 of initial data which is open in ℋ²_a"* such that each solution blows up at a time T, *"u(t,λ(t)y) → Q in H¹_{r,loc} as t → T"*, with λ(t) = c_k(1+o(1))(T−t)/|log(T−t)|^{1/(2k−2)} for k ≥ 2, and λ(t) = (T−t)e^{−√|log(T−t)|+O(1)} for k = 1. Q is a static solution (harmonic map).

> **Proposition 5 [PROVED HERE, from this theorem].** *Let the analog of (T1) be: for s_j = θ^js₀ → 0 the gradients of v_j(y) = u(T−s_j,s_jy) on |y| ≤ 2 are bounded in H^σ, for one σ > 0. Then no solution with data in 𝒪 satisfies it. So the analog of (C_σ) is false in this class, for every σ > 0 and for smooth data.*

*Proof.* Let σ < 1. H^σ ⊂ L^q on the disc, q = 2/(1−σ) > 2. By Hölder's inequality the energy of v_j in |y| ≤ ρ is ≤ Cρ^{2σ}, uniformly in j. Take ρ_j = Rλ(T−s_j)/s_j → 0. Then the energy of u(T−s_j) in |x| ≤ Rλ tends to 0. But it tends to the energy of Q in |y| ≤ R, which is positive. Contradiction. 𝒪 is open in ℋ²_a and contains smooth data, so the smooth data in 𝒪 form a nonempty open set in each finer topology. ∎
*Scope.* The background is flat ℝ^{2+1}, the class is corotational, and there is no horizon, so each singular end is "unenclosed". It is no statement on gravity. For the version coupled to 2+1 gravity I found no stable blow-up theorem.

- **Consequence for methods.** A proof of (C_σ) from: hyperbolic equation, finite speed, smooth data, null structure, positive energy, and a category argument, would apply to wave maps and give a false statement. So it must use something else: absence of static concentrating solutions, or dimension (the energy is supercritical in 3+1 gravity), or "unenclosed".
- This control is not in Section 9 of the ledger. I propose to add it for (C_σ).

### 4.2 The same mechanism in vacuum
**CITED** (Anderson, gr-qc/0001091, Theorem 0.1, TeX read in part): a geodesically complete, chronological, stationary vacuum spacetime is flat (Minkowski space or a quotient). No asymptotic condition.
> **Proposition 6 [PROVED HERE, from this theorem].** *Let q_j be points of a vacuum spacetime with unit timelike vectors T_j, λ_j = |Rm|_{T_j}(q_j)^{−1/2} → 0. Suppose that (M,λ_j^{−2}g,q_j,T_j) converges in C² on compact sets to a spacetime that is geodesically complete and chronological. Then the limit has no complete timelike Killing field.*

*Proof.* |Rm| = 1 at the base point for each j, so also in the limit. The limit is vacuum. With a complete timelike Killing field it would be flat. Contradiction. ∎
- So the mechanism of 4.1 has no vacuum analog with C² compactness. This line uses the vacuum equations: in 4.1 the static solution Q is not constant.
- **What remains**, and why (C_σ) does not follow. (1) The limit can be a nonstationary complete solution, for example a Christodoulou–Klainerman solution ([MC] 6.1). (2) The convergence can fail in C²: all limits flat, curvature in waves of higher frequency ([MC] case (IIb)). (3) The limit can contain a trapped region. Then the end is enclosed if the region meets its past set, so this case is outside (C_σ), given the persistence theorems [L] 5.10. (4) Width and collar. Cases (1) and (2) are **OPEN**.

---

## 5. The missing inequality

For an end with slices that satisfy (T2), (T3) let 𝒩_k(j) be the smallest norm of the rescaled data at stage j in H^k×H^{k−1}, over the permitted slices and charts.
> **(M) [OPEN].** *If E∩𝒪 is nonmeagre, then nonmeagre many x ∈ 𝒪 have an unenclosed near end with slices that satisfy (T2), (T3), a number k ≥ 3, and J, C (dependent on x) such that* **𝒩_k(j+J) ≤ ½𝒩_k(j)+C** *for all large j.*

(M) is equivalent to (C_σ) with σ ≤ k−2: iterate in one direction; take C = sup𝒩_k in the other. So it is a restatement with one line that can be tested. Near a vertex with (H1), (H2) the linear form is Theorem 2, valid exactly for k > ½+1/(1−κ̄) up to the border.

**Test on the catalogue** ("valid" = for the solution itself; "stable form" = the linear inequality for data of class H^k, modulo modes and gauge):

| solution | valid? | stable form | remark |
|---|---|---|---|
| nonflat Kasner vertices | yes, all k | k > ½+1+u+u² (3.5 at u = 1) | hidden |
| g_ε | yes | k > 3.5 | hidden |
| F(ε,c), c < c\* | yes | k > ½+1/(1−κ̄), → ∞ at c\* | hidden |
| g_j, j ≥ 2 | yes for each vertex with a collar (constant norm) | rate not computed here | hidden |
| Kasner sequences with bounded u | yes, if the radius is large enough ([RT], outline) | order depends on max u | hidden |
| Bianchi IX ends with u unbounded | **no**, no tower ([RT] Proposition 6) | – | hidden, so outside (M) |
| echoing scalar solutions (test fields, if no ray is trapped inside) | yes | k > 2.13, 3.45, 4.81, 6.21, 7.59 | not vacuum |
| stable sigma-model vertex | yes | not computed | not vacuum; M4′ fails there |
| k-family, Rodnianski–Shlapentokh-Rothman (small parameter) | **no** for k ≥ 3, infinite norm | – | not smooth data |
| corotational wave maps, 0911.0692 | **no**, 𝒩 → ∞ | – | open set of data, not gravity |

So (M) holds on each smooth exact vacuum solution of the catalogue that has a tower, and the only smooth vacuum failures are enclosed. **No unenclosed smooth vacuum end is known, so this test gives no evidence for (M) where it is needed.**

**First failing line for a general end.** In step 4 of 2.3 the mean of r = d log(sω)/dτ over long rays must be negative with a uniform gap, and the coefficients must be bounded at each scale. For a general end both are parts of the conclusion. Theorem 2 removes one defect of this scheme (the loss 2|κ|). It does not remove this line.

**Attempts that failed.** (1) A weaker form of (C_σ) for the same M4′: excluded by Theorem 1 (iii). (2) The dichotomy across scales: it concerns M4′ (Proposition 3). (3) Exclusion of λ/s → 0 by limits: stops at cases (1), (2) of 4.2. (4) A uniform order: excluded as a method by 2.4, item 2, unless "unenclosed" is used.

**One line:** does not close. (C_σ) is not weakened. Its linear form is decided for every σ ≠ σ_c near vertices with (H1), (H2).

**Next step with a method:** write 2.4, item 4. Then decide if "unenclosed" bounds 1−κ̄ from below; on Kasner the radius of the trapped spheres, 2/(1−p₃), and the order σ_c+½ = p₃/(1−p₃) both grow like 1/(1−κ̄).

---

## 6. Weak points and search record

**Where an error is most likely.**
1. Theorem 2, step 2: separation of U₊ and U₋ from (2.3) and its τ-derivative, and the count of orders in (2.4). If (2.4) gave no gain, the coupling terms in step 4 would not be of lower order.
2. Theorem 2, step 5: the gauge vector is built microlocally from ζh. That C₀ does not depend on T is used. It holds because the construction takes place on one slice.
3. Theorem 2, step 4: the moving cutoffs are quoted from [RC] 1.2 and not written again. For k < 3 the curvature norms have order between −1 and 0; the calculus with smooth coefficients permits this.
4. Theorem 1 depends on the closedness of E and of the sets Z_c, which has level [B] in the ledger and which I did not check again.
5. Proposition 6: geodesic completeness of the limit is a hypothesis and is not derived.
6. The script checks algebra and transport. It does not check Theorem 2 as a whole. The values of κ̄ are taken from the project files.

**Read.** TOP_DOWN_4, REVIEW_TOWERS, LEAN_TOWERS, `lean/Towers/Main.lean`, CSIGMA_LINEAR, CSIGMA_NEAR, CORE, REVIEW_CORE, MARGIN, SHEAR_INEQUALITY, EPS_REGULARITY in full. ESTABLISHED_2, REVIEW_REVERSE, REVERSE_ORDER, REVIEW_CLAIMED, MINIMAL_CHAIN, GAS_LIMIT, UNCERTAINTY, TRANSPORT in part. LIT.md only through a keyword search.

**External texts opened (TeX):** 0911.0692 (introduction and main theorem), gr-qc/0001091 (statement of Theorem 0.1), 1409.6270 (main theorem). In 2402.00062 (Singh) only the appendix was seen; the scalar threshold 1/(1−k²) is quoted through CSIGMA_LINEAR 7. **Not opened:** Christodoulou 2008, Klainerman–Rodnianski, Klainerman–Rodnianski–Szeftel, Luk–Rodnianski, An 2012 to 2019; they are used only through project files and no step depends on them. Nussbaum's formula and the formula □Rm = Rm\*Rm are quoted from memory as standard.

**Search.** Three web searches: threshold regularity for linearized gravity on self-similar vacuum metrics; type II blow-up and the vacuum equations; blow-up for wave maps coupled to 2+1 gravity. For the first one only the scalar results (Singh 2402.00062; Singh–Zheng 2605.16095; Zheng 2605.16235) appeared. Citation lists, Zenodo, and code repositories were not searched. The method of 2.3 (curvature in place of the metric, then a gauge estimate) is standard. **No claim of novelty for any statement.**

**Files:** `csigma_attack/checks.py`, `checks.log`. Run in that folder with `../.venv/bin/python checks.py` (about 5 seconds).

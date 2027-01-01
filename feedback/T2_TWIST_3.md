# T²-symmetric vacuum data with twist on T³, part 3: classification of the limits, the growing mode, and genericity (2027-01-02)

**Link to WCC/SCC:** strong cosmic censorship (SCC) in the restricted form (R) says: generic smooth vacuum data on a closed 3-manifold have no extension (continuous metric, locally integrable connection) through a boundary chart whose past has bounded Kretschmann scalar 𝒦. T2_TWIST_2.md reduced (R), for T² symmetry with twist, to one inequality along causal curves for generic data. This report attacks that step. Weak censorship is not treated.

**Result:** does not close (R) for this class. It closes the part in which the plane wave is the limit, and it leaves one estimate, (E) in Section 6 (all claimed, no review).
1. *Classification.* All type N states of the reduced equations are found in closed form. A type N solution with bounded variables on a complete light cone (all τ ∈ ℝ) is the plane wave cone of T2_TWIST_2.md, Theorem 6. The proof uses one new function G that grows toward the past.
2. *Growing mode.* The linearized mode about the plane wave cone is explicit. In units of the lapse its growth rate is (1−q)/2 and its frequency is 2√w₀, q = √(1−2w₀). Nonlinear evolutions give the same numbers to about 0.5% or better.
3. *Genericity.* For a residual set of smooth twisted data, no angle has a light cone that converges to a plane wave cone or to a flat state, if the curvature is bounded there. Each datum has at most finitely many such angles of a given quality.
4. *Open:* estimate (E): bounded 𝒦 on a light cone of a generic datum implies bounded normalized variables, twist density below 2, and limits of type N.

**Implication:** the exact example that blocked the earlier proof is unstable, and generic data do not have it at any angle. A failure of (R) in this class now needs unbounded normalized variables, twist density that returns to values near 2 or larger, or a limit that is not of type N.

**Verdict: good** for the classification, the growing mode, and the genericity step; **neutral** for (R) in the class, which stays open.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = campaign statement or standard theorem, used as stated; **[NUM]** = numerical, no error bounds; **[INFERENCE]**; **[OPEN]**.
[T2] = T2_TWIST.md, [T2b] = T2_TWIST_2.md. Scripts and logs: `t2_twist_3/`.

---

## 1. Notation

Notation of [T2] and [T2b]: τ = −ln R, z, J, w, Y = R√α∂_θ, N, P, S_τ, L, ℓ_τ, C(θ₀), I(τ). Further:
- s = √w, D_± = ∂_τ ± Y, Z_± = (z_P±J_P)+i(z_Q±J_Q).
- Q = N²(E+iB), a symmetric complex 3×3 matrix without trace. E and B are the electric and magnetic parts of the Weyl tensor on the areal slice. So N⁴𝒦 = 8 Re tr Q².
- The curvature is of type III, N, or O exactly if tr Q² = tr Q³ = 0. It is of type N or O exactly if Q² = 0. [CITED, Petrov classification]
- A **complete bounded cone** is a solution on ∪_τ I(τ) for all τ ∈ ℝ, with z, J, w bounded.

By Proposition 3 of [T2b], limits of time translates at an angle with bounded variables and bounded 𝒦 are complete bounded cones with Re tr Q² ≡ 0.

---

## 2. Classification

### 2.1 The case 𝒦 ≡ 0 in a cone is nongeneric

> **Proposition 1 [PROVED].** *The twisted data for which 𝒦 ≡ 0 on the past light cone of at least one boundary point form a meager set. Data whose curvature is of type III, N, or O on a cone are described on that cone by finitely many constants, up to the choice of θ. So they have infinite codimension.*

*Proof.* A full past cone meets the initial slice in an interval of positive length. This interval contains one with rational end points. For a fixed interval 𝒥 the condition N⁴𝒦 ≡ 0 on 𝒥 is closed in C^∞. It has no interior: N⁴𝒦 is a quadratic polynomial in (Yz,YJ) with nonzero leading part ([T2b] Lemma 1). A small perturbation with support in 𝒥 changes Yz by a small constant near one point and z by much less. The constraint Y ln w = z·J is solved for w, and the periodicity condition is restored outside 𝒥 or by a second small bump. So the set is a countable union of closed sets without interior. For the second statement, tr Q² = tr Q³ = 0 fixes Yz and YJ, up to a choice of root, as functions of (z,J,s). So the state solves an ordinary differential equation along the slice, with 5 constants. ∎

This statement is easy, and it is not sufficient. A chart needs only bounded 𝒦, and then a plane wave can be the limit as τ → ∞ and not the solution itself. Sections 3 to 5 treat this case.

### 2.2 Type N states

> **Theorem 2 [PROVED, symbolic checks `typeN_flow.py`, `inv.py`].** *Let w > 0 and Q² = 0 ≠ Q. Then there is σ ∈ ℂ∖{0} with*
> (2.1) **Z₊ = 1 − s/σ − 1/σ², Z̄₋ = 1 + sσ − σ².**
> *The pair (σ,s) satisfies a closed system along D_±, which is integrable. With r = |σ|²:*
> (2.2) D₊ ln|σ| = −¼(r+1)(|σ−s|²−1), D₊ arg σ = −Im σ (Re σ−s), D₊ ln s = 1−¼|Z₋|²+¼w;
> *the equations along D₋ follow from σ → −1/σ. Put g = s Re σ − r + 1 and **G = g/(1+r)**. Then*
> (2.3) **D₊ ln|G| = −1+g, D₋ ln|G| = −1−g/r.**

*Proof.* For Q² = 0 ≠ Q the matrix is λm⊗m with m·m = 0. So the three entries with one index θ satisfy Q_θx²+Q_θy²+Q_θθ² = 0. By [T2b] Lemma 1 these entries contain no derivatives, and the condition is (Z₊Z̄₋−Z₊−Z̄₋)²+wZ₊Z̄₋ = 0. (2.1) is its general solution. The vacuum equations give
 D₊Z₊ = ½wZ₊−½(Z₊−Z₋)+i Im Z₋(Z₊−1), D₋Z₋ = ½wZ₋+½(Z₊−Z₋)+i Im Z₊(Z₋−1).
Insert (2.1) and solve for D_±σ. The commutator [∂_τ,Y] = (−1+w/2)Y is then satisfied identically, and (2.3) follows by computation. ∎

*Independent check.* `expansion.py` computes the repeated null direction of these states at random points. It is shear-free, as the Goldberg–Sachs theorem requires, and its expansion is zero. [NUM]

> **Theorem 3 [PROVED]: classification.** *Let a complete bounded cone have w > 0 and Q² ≡ 0. Then it is the cone of [T2b] Theorem 6, up to a reflection, with w₀ = 16ω²/c² ≤ ½.*

*Proof.*
1. *G ≡ 0.* Let 𝒪 be the set Q_θθ ≠ 0. If 𝒪 is empty, then Q_θx = Q_θy = 0, so z = J = 0 and ẇ = w(2+w/2). Then w is not bounded for all τ. So 𝒪 is not empty. On 𝒪 the variables σ and s are defined, and σ stays in a compact subset of ℂ∖{0}, since Z_± and s are bounded. Let G ≠ 0 at a point p ∈ 𝒪. If g > 0, go back from p along D₋. If g < 0, go back along D₊. This curve stays in the past cone. By (2.3) the sign of g is preserved, and |G| grows at least like e^{τ_p−τ}. The curve cannot reach the boundary of 𝒪, because there z = J = 0, σ²−sσ−1 = 0, and G = 0. So |G| → ∞ as τ → −∞. But |G| ≤ 1+s/2 is bounded. This is a contradiction.
2. *Identification.* On g = 0 put a = (1−r)/(1+r) ∈ (−1,1). For the states (4.2) of [T2b] with c = 1, computation gives g = 0, s Re σ = −2a/(1+a), and s Im σ = 4ω/(1+a), with a = 4ηω² (`pw_sigma.py`). So (a,ω) ∈ (−1,1)×(0,∞) parametrizes the set {g = 0, Im σ > 0} one to one. Im σ < 0 is the reflected case. Im σ = 0 and g = 0 give z = J = 0, so this does not occur on 𝒪. Since D_± ln|Im σ| is bounded, 𝒪 is the whole cone. By uniqueness the solution is a part of the metric (4.1) of [T2b].
3. *Position.* At a fixed angle η̇ = η(1−8ω²/(1−16ω⁴η²)). The variables are bounded only if 1−16ω⁴η² has a positive lower bound. If 32ω² > 1, or if η exceeds the larger zero 4/(1−q) of the null condition, one family of characteristics goes back to the line 16ω⁴η² = 1, where w = ∞. Each line with η ≠ 0 enters this region at a late time. So θ₀ is the line η = 0, and 32ω² ≤ 1. ∎

> **Lemma 4 [PROVED].** *A complete bounded cone with w ≡ 0 and tr Q² = tr Q³ = 0 is flat, with J = 0, z−e_P = (cos φ, sin φ), Yφ = 0, and φ̇ = sin φ.*

*Proof.* Now Q_θx = Q_θy = 0. The two conditions give Q_θθ = 0, so ab̄ = 1 with a = Z₊−1, b = Z₋−1. The equations of Theorem 2 give D₊|a|² = −(|a|²−1). Toward the past |a|² goes to ∞ or reaches 0, which ab̄ = 1 excludes, unless |a| = 1. So a = b, J = 0, and the equation for φ follows. These are flat Kasner states with a rotating axis. ∎

### 2.3 Type III and the real condition

- *Type III.* The same reduction gives two vector fields on the 5-dimensional state space. They commute in the required sense at all tested states (`typeIII.py`), and the repeated null direction is shear-free but has complex expansion ≠ 0 in general. So type III solutions exist for an open set of states. [NUM]
- *Complete bounded type III cones:* none found. In 60 of 60 random starts the variables become unbounded toward the past in a time shorter than 3 in the displayed cases. Toward the future, 28 of 60 stay bounded, and the displayed limits include the state η = 0 of the plane wave (`typeIII_flow.py`). [NUM] I have no analog of G. The expansion itself does not work as a replacement (`expansion_sample.py`). **[OPEN]**
- *Only Re tr Q² ≡ 0.* Bounded 𝒦 gives only this condition on the limits. A search with Taylor coefficients (`jets.py F`) was inconclusive, because the solver already failed at orders with fewer equations than unknowns. **[OPEN]**

If the four real scalars tr(C²), tr(C\*C), tr(C³), tr(C\*C²) of the Weyl tensor are bounded in the past of the chart, then the limits satisfy tr Q² = tr Q³ = 0. In that form of (R) only type III remains open in this step. [PROVED: N → 0]

---

## 3. The growing mode

Use the metric (4.1) of [T2b] with c = 1, ρ = R², and s₂ = ρ−(1−q)²y²/16. On the closed cone s₂ > 0.

> **Theorem 5 [PROVED for the scalar equation; the metric form is checked numerically at ω = 1/9 and ω = 1/7, `modes.py`].**
> *(a) Functions e^{iςz}f(y,ρ) satisfy the wave equation exactly if*
> (3.1) f_yy − 8ω²y f_yρ + (16ω⁴y²−ρ)f_ρρ − (1+4ω²−2iς)f_ρ = 0.
> *(b) For m = 0,1,2,… it has solutions that are smooth on the closed cone,*
> (3.2) f_m = s₂^{χ_m}(y^m + a₁s₂y^{m−2}+…), χ_m = −(1−q)(1+2m)/4 + 2iς, *homogeneous of degree* **d_m = qm − (1−q)/2 + 4iς.** (Checked for m ≤ 5.)
> *(c) With ς = 2ω and H = s₂^{χ₀}, the real part of*
> (3.3) h = H(dx²−dy²+2i dx dy) + 2c₁yH(dx+i dy)dz + (c₃s₂+c₄y²)H dz², c₁ = 2ω+i(1−q)/4,
> *solves the linearized vacuum equations. It is invariant under both Killing fields, and it is smooth on the cone for R > 0.*
> *(d) Its Kretschmann scalar is δ𝒦 = const·Re(κ₀∂_ρ²H) ≢ 0. So N⁴δ𝒦 at θ₀ is*
> (3.4) **A e^{(1−q)τ/2}cos(2√w₀ τ+φ₀), and δ𝒦 ~ e^{(4+(1−q)/2)τ}.**

*Proof.* (a), (b): insert the forms. (c): all coefficients are determined by the linear equations; 30 equations with 4 constants have residual 10⁻¹⁶. The opposite sign of ς has residual 0.06, so it is not a solution. (d): the background is of type N with null vector ∂_T, so only the components ∂_T²h_ij of the perturbed curvature contribute to the product. 8ω = 2√w₀, and N/R is constant at η = 0. ∎

*Meaning.* The perturbation is smooth for R > 0 and singular at the vertex y = R = 0. This explains the instability: smooth perturbations of the whole plane wave spacetime have bounded δ𝒦, but data on the past cone are free.

**Comparison with nonlinear evolution [NUM, `growth.py`].** Perturbations of size 10⁻⁴ in w, z_P, and J_P. The table gives the fitted exponent of F = N⁴𝒦 at θ₀.

| ω | q | predicted (1−q)/2 ± 8ωi | fitted, three perturbations |
|---|---|---|---|
| 0.05 | 0.9592 | 0.0204 ± 0.4000i | 0.0204 to 0.0205; 0.4000 to 0.4001 |
| 0.10 | 0.8246 | 0.0877 ± 0.8000i | 0.0876 to 0.0877; 0.7999 to 0.8000 |
| 0.14 | 0.6106 | 0.1947 ± 1.1200i | 0.1944 to 0.1946; 1.1198 to 1.1201 |
| 0.16 | 0.4252 | 0.2874 ± 1.2800i | 0.2863 to 0.2871; 1.2794 to 1.2807 |

- The slow oscillation and the missing decay in [T2b] 4.2 are this mode. The factor 10¹⁷ there is N^{−4} ~ e^{4τ} at τ = 10.
- Bounded 𝒦 needs F = O(e^{−4τ}). Each m with qm−(1−q)/2 < 4 gives one complex amplitude that must vanish. For q near 1 these are m = 0,…,4, so there are 10 real conditions at a fixed angle. The angle gives one free parameter. [INFERENCE: linear count; for m ≥ 1 I checked the scalar equation, not the metric]

---

## 4. Limits for a given datum

**Definition.** θ₀ is a **subcritical angle** if z and J are bounded on C(θ₀) and lim sup_τ sup_{I(τ)} w < 2.

At such an angle ℓ(I(τ))/R is bounded, since ℓ(I)˙ = −½∫w dℓ−2R. Derivatives Y^k have the additional damping −k(1−w/2), which has a negative upper bound. So for large k they are bounded, and by interpolation for all k ([T2] 4.2, the same argument). Also (ln N)˙ ≤ −¼(3−w) < −¼.

> **Proposition 6 [PROVED]: no flat limit, also for ∫w dτ = ∞.** *Let θ₀ be subcritical for a twisted datum, with 𝒦 bounded on C(θ₀). Then the state on I(τ) does not converge to the flat state z = 2e_P, J = w = 0, and not to z = J = w = 0.*

*Proof.* At z = J = 0, (ln w)˙ → 2 contradicts w → 0. Let the limit be 2e_P.
1. By [T2] 4.3 all small quantities are functions of (ζ,w,b), ζ = z_P−2, b = Yz_Q, up to errors O(e^{−κ₂τ}). This reduction does not use ∫w < ∞. The plane wave states at η = 0 form a curve of fixed points ζ = 0, w = w_Γ(b), with b = −2s(1−w/4), so w_Γ = b²/4+O(b⁴).
2. The right sides of (4.3) in [T2], in the form ζ̇, ḃ/b, and the function F = N⁴𝒦, vanish on this curve. Put ŵ = w−w_Γ(b) and δ² = ζ²+w+b²/4. Then F = 4ζ²+4ŵ+O(δ)(ζ²+|ŵ|)+O(δ²)|ζ|.
3. F = O(N⁴) decays exponentially. Derivatives of F are bounded, so Ḟ also decays exponentially. Thus ŵ = −ζ²+O(δ²|ζ|)+exp. Differentiation gives Ḟ = −4ζb²+O(δ³|ζ|)+exp. Since ŵ ≤ O(δ²|ζ|), b² ≥ cδ² for small δ. So |ζ|δ² ≤ Ce^{−c₁τ}.
4. (ln w)˙ → 0, so δ² ≥ w ≥ ce^{−c₁τ/4}. Hence ζ decays exponentially, and (ln b)˙ = O(|ζ|)+exp is integrable. So b has a limit b_∞ ≠ 0. This contradicts b → 0. ∎

This extends [T2] Theorem 1 (d) from almost every angle with ∫w < ∞ to each subcritical angle, if 𝒦 is bounded there.

> **Theorem 7 [PROVED].** *Let θ₀ be subcritical for a twisted datum, 𝒦 bounded on C(θ₀), and let all limits of time translates satisfy Q² = 0. Then the state on I(τ) converges to one plane wave cone with 0 < w₀ < ½.*

*Proof.* The set Ω of limits is compact, connected, and invariant. By Theorem 3 and Lemma 4 it consists of plane wave cones and of flat states with angle φ. The value w₀ = ½ is excluded, since there sup w = 2.
- *The state φ = π (z = 0) is not in Ω.* Near it (ln w)˙ ≥ 1, so the solution leaves each small ball B after each visit, and the visits become arbitrarily long. A limit at the exit times is an element of Ω on ∂B whose backward orbit stays in the closure of B. No element of the list has this property.
- So the states φ ≠ 0 mod 2π are not in Ω, because their forward limit is φ = π. Hence Ω lies on the curve Γ of fixed points: the plane waves and the state 2e_P.
- On parts of Γ with w₀ ≥ ε the only neutral direction is the one along Γ (Section 5), and convergence to one point follows. Near 2e_P use steps 2 to 4 of Proposition 6 on the whole late time interval: (ln w)˙ is small near 2e_P, and w is bounded below elsewhere. So b has a positive limit in absolute value. Proposition 6 excludes the end point. ∎

> **Proposition 8 [PROVED, from [T2b] Theorem 5]: one angle, no generic condition.** *Let all vertical curves of a boundary chart with bounded 𝒦 and Γ ∈ L¹ end at one angle θ₀. Then lim sup_τ sup_{I(τ)} w ≥ 2.*

*Proof.* Otherwise w ≤ 2a < 2 on late slices, so S_τ ≤ aτ+C, because P ≥ 0. The curves stay in C(θ₀), so ℓ_τ(A_τ) ≤ ℓ(I(τ)) ≤ CR. [T2b] Theorem 5 (c) gives c e^{−aτ} ≤ C₁Ce^{−τ}. This is false for large τ. ∎

So case (B) of [T2] Theorem 2 needs twist density that returns to values near 2 or larger. The hypothesis on the cell width in [T2b] Theorem 10 is not needed here.

---

## 5. Plane wave limits are nongeneric

Write the state on a neighborhood of I(τ) in the coordinate x = R^{−1}∫_{θ₀}^θ α^{−1/2}dθ. Then Y = ∂_x and
(5.1) (∂_τ+(x−½∫₀^x w)∂_x)u = −M∂_xu+f(u), u = (z,J,ln w).
For a plane wave cone u₀, both ends x = ±x\* are characteristic, and the characteristics leave each slightly larger interval [−X,X].

> **Lemma 9 [PROVED].** *Let 0 < w₀ < ½, and let ℒ be the linearization of (5.1) at u₀ on H^k(−X,X), k large. Then σ(ℒ)∩{Re ≥ 0} is a finite set of eigenvalues of finite multiplicity. It contains*
> *1−w₀/2 with eigenfunction ∂_xu₀ (change of θ₀), and μ_± = (1−q)/2 ± 2i√w₀ with the eigenfunctions v_± given by (3.3).*

*Proof.* The k-th derivative has damping at least k(1−½sup w) = 2kq/(1+q), less a constant. The ends are outflow. The nonlocal term (½∫₀^xδw)∂_xu₀ is compact. So ℒ generates a quasicompact semigroup for large k [CITED, standard]. The change of θ₀ by a length ε in ℓ is ε/R in x, and ℓ shrinks at the rate w₀/2 at θ₀. The perturbation (3.3) is homogeneous and smooth on the cone for R > 0. Its state perturbation is an eigenfunction. Its twist constants are zero in the normalization of [T2], since they are constant in τ and the degree of h is not. It is not zero, because δ𝒦 ≠ 0. ∎

Choose γ with 0 < γ < (1−q)/2 and no eigenvalue on Re = γ. Let 𝒰 be the finite-dimensional sum of the eigenspaces with Re > γ. It contains ∂_xu₀, Re v₊, and Im v₊.

**Definition.** θ₀ is (j,n)-trapped for a datum if ‖u(τ,·;θ₀)−u₀^{(w_j)}‖_{H^{k+1}(−X_j,X_j)} ≤ ε_j for all τ ≥ n. Here (w_j) is a sequence in (0,½), and the numbers ε_j are so small that the corresponding balls cover the family of plane waves and the gap at γ persists. X_j−x\*_j runs through a sequence that tends to 0, and it is part of the index j.

> **Lemma 10 [PROVED].** *Let u₁, u₂ be (j,n)-trapped, with difference D. Then |Π_𝒰D| ≤ ‖(1−Π_𝒰)D‖ for all τ ≥ n in an adapted norm of H^k.*

*Proof.* D satisfies Ḋ = ℒD+𝓑D, where 𝓑 = O(ε_j) is a sum of bounded terms and b(x,τ)∂_x. The term (½∫₀^xδw)∂_xu₂ loses no derivative of D, since u₂ is bounded in H^{k+1}. The dual functionals of 𝒰 are also bounded on H^{k−1}, so Π_𝒰b∂_xD = O(ε_j)‖D‖. In the complement an energy estimate handles b∂_x by integration by parts, with outflow at the ends. So
 (|Π_𝒰D|)˙ ≥ (γ+c−Cε_j)|Π_𝒰D|−Cε_j‖(1−Π_𝒰)D‖, (‖(1−Π_𝒰)D‖)˙ ≤ (γ−c+Cε_j)‖(1−Π_𝒰)D‖+Cε_j|Π_𝒰D|.
If |Π_𝒰D| > ‖(1−Π_𝒰)D‖ at one time, this persists, and D grows at least like e^{γτ}. But ‖D‖ ≤ 2ε_j. This is a contradiction. ∎

> **Theorem 11 [PROVED].** *(a) Each twisted datum has at most finitely many (j,n)-trapped angles, for each (j,n). (b) The set 𝒯_{j,n} of smooth twisted data with at least one (j,n)-trapped angle is closed and has no interior. So ∪𝒯_{j,n} is meager.*

*Proof.*
(a) Let θ₁ ≠ θ₂ be trapped and close. At time n the difference of the two states is ε∂_xu+O(ε²), ε ≠ 0. This is close to ε∂_xu₀ ∈ 𝒰. Lemma 10 is violated. So trapped angles are isolated, and the set of trapped angles is closed in S¹.
(b) *Closed:* Cauchy stability on [n,τ₁] for each τ₁, and compactness of S¹.
*No interior:* let d ∈ 𝒯_{j,n} have the trapped angles θ₁,…,θ_M. On the slice τ = n add a_ih_i, a_i ∈ ℝ. Near θ_i the function h_i is Re v₊ in the coordinate x centered at θ_i. Each h_i is extended smoothly with small support, and w is obtained from the constraint. For the periodicity condition use small bumps outside the intervals of the trapped angles; if n is too small for this, use a larger time n′. The backward evolution from n′ to the initial slice is continuous in C^∞. So these data are smooth, they solve the constraints, and they tend to d as a → 0.
Since 𝒯_{j,n} is defined by closed conditions, for small a each trapped angle lies in a small neighborhood V_i of some θ_i. Fix all a_k with k ≠ i. Suppose that (a_i,θ) and (a_i′,θ′), θ, θ′ ∈ V_i, are different trapped pairs. At time n′ the difference of the states is, to leading order, (a_i′−a_i)Re v₊+ε∂_xu₀ ∈ 𝒰, with relative error that is small for small V_i and a. The two functions are linearly independent, so Lemma 10 is violated. Thus for each choice of the other parameters at most one value a_i gives a trapped angle in V_i. By Fubini's theorem the parameters a with at least one trapped angle have measure zero. So there are data arbitrarily close to d outside 𝒯_{j,n}. ∎

*Comment.* The proof does not use the size of 𝒦. It uses only one growing direction in addition to the change of θ₀. The mode (3.3) has two real directions, so the set has codimension at least 2. The evolution in [T2b] 4.2 and the table in Section 3 show the same effect.

---

## 6. Conclusion for (R)

> **Theorem 12 [PROVED from Theorems 7 and 11].** *There is a residual set 𝓡 of smooth T²-symmetric vacuum data on T³ with nonzero twist with this property. Let a datum in 𝓡 have a boundary chart W at the contracting end with 𝒦 bounded in its past, and let θ₀ be a limit angle of a vertical curve of W. Then at least one of the following holds:*
> *(i) z or J is unbounded on C(θ₀), or lim sup sup_{I(τ)} w ≥ 2;*
> *(ii) some limit of time translates at θ₀ has Re tr Q² ≡ 0 and Q² ≢ 0.*

*Proof.* If θ_n → θ₀ along the curve at times τ_n → ∞, then each point (τ,θ₀) is in the past of a late point of the curve, because ℓ_τ([θ_n,θ₀]) → 0. So 𝒦 is bounded on C(θ₀). Assume that (i) and (ii) are false. By Theorem 7 the state converges to a plane wave cone, in all H^k on I(τ). The ends of the cone are outflow with damping for derivatives. So the convergence up to an error ε_j extends to a slightly larger interval, whose size depends on the datum. Hence θ₀ is (j,n)-trapped for some (j,n). Take 𝓡 as the complement of ∪𝒯_{j,n}. ∎

**The one remaining estimate.**

> **(E) [OPEN].** *For a residual set of twisted data: if 𝒦 is bounded on C(θ₀), then sup_{C(θ₀)}(|z|+|J|) < ∞, lim sup_τ sup_{I(τ)} w < 2, and the limits of time translates satisfy Q² = 0.*

- **(E) implies (R) in the class.** [PROVED, Theorem 12] It is needed only at angles in the exceptional level sets of [T2b] Theorem 5.
- The third part of (E) follows from two statements on complete bounded cones: Re tr Q² ≡ 0 implies tr Q² = tr Q³ = 0, and type III does not occur. The second statement has numerical support (Section 2.3). The first has none.
- The first two parts are an a priori estimate. The known tool is the dissipation (3.1) of [T2]. It controls the energy per label. It does not control the energy per length ℓ where α → ∞.

**What this gives for (D-Ψ).** The perturbation asked for in the task exists for each datum whose bad angles all satisfy the conclusion of (E): then Theorem 11 (b) removes all trapped angles by an arbitrarily small smooth perturbation. For other data (D-Ψ) stays open. I did not use the monotone integrals of [T2] for the nonlinear step. The comparison of two solutions in Lemma 10 replaces them.

---

## 7. Search for a counterexample

A counterexample is an open set of twisted data with a chart whose past has bounded 𝒦.

| candidate | decision |
|---|---|
| data close to a plane wave cone at one angle | **excluded**: closed set without interior (Theorem 11) |
| an interval of angles that all have plane wave limits with bounds that are uniform in (j,n) | **excluded for every datum** (Theorem 11 (a)) |
| limit at the flat state with ∫w dτ = ∞, subcritical angle | **excluded for every datum** (Proposition 6) |
| other type N limits | **excluded for every datum** with bounded variables (Theorem 3) |
| chart over one angle with w < 2 at late times | **excluded for every datum** (Proposition 8) |
| type III limits | none found in 60 random starts [NUM] |
| limits with tr Q² purely imaginary | not decided; the search was inconclusive |
| repeated twist passages with w ≥ 2 or with |z| unbounded | **not decided.** This is the first part of (E) |

Inside the type N and type III states the plane wave is an attractor toward the future (28 of 60 starts stay bounded; for type N the transverse rates at η = 0 are −1 and, for the change of θ₀, 1−w₀/2). This set has infinite codimension by Proposition 1. So it gives no open set.

---

## 8. Status

| statement | status | depends on |
|---|---|---|
| Proposition 1, Theorems 2 and 3, Lemma 4 | claimed; algebra checked symbolically | [T2] Lemma 1, [T2b] Lemma 1 and Theorem 6 |
| Theorem 5 (growing mode) | claimed; (c) checked numerically at two values of ω; rates agree with nonlinear runs | [T2b] Theorem 6 |
| Proposition 6, Theorem 7 | claimed | [T2] 4.3, [T2b] Proposition 3 |
| Proposition 8 | claimed | [T2b] Theorem 5 |
| Lemmas 9 and 10, Theorem 11 | claimed | Theorem 5, standard semigroup theory |
| Theorem 12 | claimed | all of the above |
| (E) | **open** | |
| (R) in the twisted class | **open**; follows from (E) | |

**Next step.** Prove the first part of (E): a bound for the energy per length ℓ on light cones with bounded 𝒦. In the polarized class the variables z_P±J_P satisfy scalar equations, so begin there. Second: find the analog of G for type III.

**Supported wording:** "For a residual set of T²-symmetric vacuum data on T³ with twist, no light cone of a boundary point with bounded Kretschmann scalar converges to a plane wave or to a flat state. The linear instability of the plane wave cone is explicit. (One report, no review.)"
**Not supported:** "(R) holds for T² data", "bounded 𝒦 implies type N limits", and "(D-Ψ) is proved".

## 9. Weak points and record
1. Proposition 6 uses the reduction to three variables in [T2] 4.3, in the form "the right sides and F vanish on the curve of plane waves". The error terms are given by order only. A reviewer should check step 3 first.
2. Theorem 5 (c) has no symbolic proof. c₃ and c₄ are known numerically only.
3. Lemma 10 is written for an adapted norm. The construction of this norm for the transport operator with a nonlocal term is standard but is not written here.
4. In Theorem 12 the extension from I(τ) to a slightly larger interval uses damping at the ends, and only an outline is given.
5. Theorem 11 (b) needs room for the correction of the periodicity condition. The lengths of the intervals at time n′ tend to 0, so this holds for large n′.
6. Type III and the purely imaginary case are not proved. The first evolutions for ω ≥ 0.1 failed, because the numerical boundary became an inflow boundary. The coordinate was corrected, and all values in Section 3 are from the corrected runs.
7. *Scripts:* `modes.py`, `growth.py`, `typeN_flow.py`, `inv.py`, `pw_sigma.py`, `typeN.py`, `typeIII.py`, `typeIII_flow.py`, `expansion.py`, `expansion_sample.py`, `jets.py`, each with a text log. `typeN.py` shows that the type N condition is integrable on its whole 3-dimensional set. No binary output. No external source was opened, and no search for earlier work was done. So no priority is claimed.

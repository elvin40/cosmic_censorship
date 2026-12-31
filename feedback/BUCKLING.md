# Buckling, swept-out growth, and Derrick-type arguments for vacuum vertices (2026-12-31)

One author (AI), one session, no second reader. Scripts, logs: `buckling/`.
Levels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL** (grids stated); **CITED**; **OPEN**; **REFUTED**.
[KM] = KASNER_MODE, [C] = CENTER, [SH] = STABLE_HIDDEN, [TM] = TWIST_MODE, [T3] = TOP_DOWN_3.
Conventions: s = remaining time, τ = −log s, L_Kg = 2g, rate λ = growth e^{λτ} relative to g. p_i = s·(eigenvalues of the contraction k), θ = Σp_i, σ = trace-free part of s·k. P = past of the vertex O, N = past cone, D = 4 unless stated.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Local shape-mode law.** Without gradients the scale-invariant structure coefficient C^k_ij has rate p_i+p_j−p_k−1. The largest is λ_loc = θ−1−2p_min | PROVED (2.1) |
| 0.2 | **The load of the balance law is the correct load, and its threshold is 3.** With b = θ+√6\|σ\| (the quantity in [C] Corollary 1): **λ_loc ≥ (b−3)/3**. So b > 3 gives local growth. The balance law gives only sup b ≥ 1 (lapse term included). If θ ≥ 0 and b ≤ 3/2, then λ_loc ≤ 0 | PROVED (2.2) |
| 0.3 | Every Kasner solution has b = 3 exactly and λ_loc = −2p_min. With the outflow from the center the rates 2/3, 1/3, 1/3 of (−1,2,2)/3 follow | PROVED, SYMBOLIC (2.3) |
| 0.4 | **The local criterion is not a criterion for vertices.** It depends on the observers. It gives rate +1 on flat space. It gives one half of the true rate, or no real value, on the exact solutions g_j, j ≥ 2 | REFUTED as a criterion (2.4) |
| 0.5 | **"A stagnation point with positive strain forces growth" is false.** On an exactly solvable wave equation, a shape mode of angular number l grows if and only if the load exceeds l(l+1), so 6 for l = 2 | PROVED (3.2) |
| 0.6 | High-frequency packets can stay at a fixed rescaled place only on null orbits of K, and never at the center | PROVED (3.3) |
| 0.7 | **Q4: no functional.** The linear equations at rate 0 on a homothetic background have a local symmetrizer if and only if the twist K♭∧dK♭ is 0. In D = 4 vacuum this means flat. In spherical symmetry (sigma model) the twist is always 0 | PROVED for operators □+potential (4.2) |
| 0.8 | For echoing backgrounds, treated over one period, no local symmetrizer exists in any model | PROVED (4.4) |
| 0.9 | Stretching the argument of the metric, isotropic or anisotropic, is a coordinate change. Its second variation is a boundary term | PROVED (4.1) |
| 0.10 | Controls: neither load nor local rate changes sign at the switch k₁ = 14.526 of the hedgehog family. In that family the target term *lowers* the second variation | NUMERICAL, two grids; PROVED at α = 0 (2.5, 4.3) |
| 0.11 | "Vacuum has one effect only" is false. Focusing (gain) and dispersion (loss) have equal scaling weight. Their balance has no growing mode for the D = 50 Kasner vertex | PROVED given [KM] (4.5) |

**Plain meaning.** A column buckles when the load is above a limit. We computed the load and the limit for a collapsing vacuum. The known law guarantees a load of 1. The limit is 3, and Kasner collapse is at 3. So the law does not force buckling. For a general collapse, the local calculation is also not reliable, because waves carry the disturbance to the edge, and the edge decides. The energy argument (Derrick) needs an energy whose stationary points are the self-similar collapses. In vacuum no such local energy exists, because the scaling motion twists.
**Implication:** neither idea gives a proof that every vacuum vertex is unstable. The buckling picture explains the Kasner mode completely and gives one exact gap (1 against 3). **Verdict: bad for both routes, good for the understanding, neutral for the conjecture.**

---

## 1. The ideas as exact statements

- **(Q1)** *Let g be a nonflat homothetic vacuum vertex, regular center, metric smooth across N, D = 4. Then the local rate λ_loc is positive somewhere, and this gives a smooth physical mode with λ > 0.*
- **(Q3)** *Growth at the center, where the scaling flow is at rest, is not swept out through N.* The mode count in question is N(modes) of [SH] 2.1: smooth at the center and across N, coordinate changes and shifts of O removed.
- **(Q4)** *There is a functional 𝓕 on scale-invariant fields whose critical points are the self-similar solutions, and a deformation along which its second variation is negative at each nonflat vacuum vertex and not negative at the stable sigma-model state.*

---

## 2. Q1: the local shape mode

**2.1 Derivation [PROVED].** Synchronous frame e^i = s^{p_i}ω^i, dω^k = −½C^k_ij ω^i∧ω^j. If the gradients of k are neglected, C^k_ij is constant in s. In the orthonormal frame it is s^{p_k−p_i−p_j}C^k_ij. Multiply by the length s: the rate is
 (2.1) λ^k_ij = p_i+p_j−p_k−1, λ_loc = max = θ−1−2p_min.
This is the linear part of the Bianchi I → II bounce. With gradients, linearly near the center,
 (2.2) ∂_τn+Σc_iy_i∂_in = λ_loc n+(derivatives of δk), c_i = 1−p_i, y = place in rescaled coordinates.
The left side is the outflow. The last term is wave propagation. **It has no small factor for a vertex:** all lengths are of order s.

**2.2 Load and threshold [PROVED; sampled check, 4·10⁵ points].** *λ_loc ≥ (b−3)/3, and λ_loc ≤ θ/3+(4/√6)|σ|−1.*
*Proof.* p_min = θ/3−a, where −a is the smallest eigenvalue of σ. For a trace-free 3×3 matrix |σ|/√6 ≤ a ≤ 2|σ|/√6. Insert in λ_loc = θ/3+2a−1. ∎
- Equality on the left holds for eigenvalues (−a,−a,2a), so for the flat Kasner solution (0,0,1).
- For θ ≥ 0 the upper bound is ≤ ⅔b−1. So λ_loc ≤ 0 for b ≤ 3/2.

| | value of b |
|---|---|
| balance law, any nonflat vacuum vertex | sup ≥ 1 (with 3\|∇log n\| added) |
| no local growth possible (θ ≥ 0) | ≤ 3/2 |
| shape of σ decides | 3/2 to 3 |
| local growth for each shape | > 3 |
| every Kasner solution | = 3 |

**So strain ≥ 1 does not exceed the threshold.** The missing factor is 3 for a statement that uses the size only. Kasner has gain 3 and loss 2 ([C] 3.2).

**2.3 Kasner [PROVED, SYMBOLIC].** θ = 1 and |σ|² = 2/3, so b = 3. λ_loc = −2p_min = 2u/(1+u+u²) > 0 for each nonflat member. *Here D = 4 enters:* with three directions θ = 1 gives p_i+p_j−p_k−1 = −2p_k.
- Homogeneous modes solve (2.2) with no wave term. A Taylor factor y^α lowers the rate by Σα_ic_i. For (−1,2,2)/3, c = (4/3,1/3,1/3):

| α | (0,0,0) | (0,1,0) | (0,0,1) | \|α\| = 2 in y, z |
|---|---|---|---|---|
| rate | **2/3** | **1/3** | **1/3** | 0 |

 These are exactly the growing modes of [KM] Theorem 1. The list as "all modes" rests on [KM]. The formula only reproduces it.
- *D = 50 control:* Σp = Σp² = 1 as in D = 4, so equal total size of k. The largest rate is 2/7+1/7−1 = −4/7. **The size of the strain is the same, and there is no growth.** In high dimension the direction p_k is only one of many.

**2.4 Why it is not a criterion for a general vertex.**
1. *It depends on the observers [PROVED].* Let the center be a geodesic orbit of K without rotation, with tidal eigenvalues e_i. Observers that respect the scaling satisfy p_i² −p_i+e_i = 0, so each p_i has two values. In vacuum Σe_i = 0, so Σp_i = Σp_i². The tidal tensor (−4/9,2/9,2/9) of Kasner admits:

| p | (−1,2,2)/3 | (−1,1,1)/3 | (4,1,1)/3 |
|---|---|---|---|
| λ_loc | 2/3 | 0 | 1/3 |

2. *It gives false growth on flat space [PROVED, SYMBOLIC].* Take e = 0, p = (0,1,1): Milne observers in three of the four dimensions. b = 4 and λ_loc = +1. The mode exists: h = 2dx·(T/w−1)dφ, w = √(T²−r²), r the distance in the (y,z) plane. It solves the linearized vacuum equations and has rate 1. It is smooth in P. **It is singular on N, on the circle x = 0.** So smoothness across N, and not the center, removes it.
3. *It gives wrong values on exact vacuum vertices [PROVED].* For g_j ([TM] 2.1) the axial Killing length has p_x = a/(2−a), a = −√(2−1/j), so e_x = p_x(1−p_x), e_⊥ = −e_x/2:

| j | p_x | e_⊥ | p_⊥ | local rate (real part) | true rate |
|---|---|---|---|---|---|
| 1 | −0.3333 | 0.2222 | 2/3 | 0.6667 | 0.6667 |
| 2 | −0.3798 | **0.2620** | complex | 0.3798 | 0.7596 |
| 3 | −0.3923 | 0.2731 | complex | 0.3923 | 0.7846 |

 For j ≥ 2 the value e_⊥ is above ¼. No real scaling-invariant observers exist at the center. *Addition to [C] 6.2:* the bound e ≤ ¼ holds for Kasner and fails for g_j, j ≥ 2.
4. The true rate in all these cases is −2p_x with p_x the exponent of a **Killing** length ([KM] Theorem 4). A general vertex has no such field. This is the known gap of [KM] 5.1.

**2.5 Hedgehog family [NUMERICAL, grids 8×10 and 10×14; b agrees to 0.2%, λ_loc to 0.002].** On t = const: p = (αΦ²,0,0), lapse term s·n|∇log n| = αΦ²z. Largest values inside C:

| α | type | b | b with lapse term | λ_loc | slowest smooth rate |
|---|---|---|---|---|---|
| 0.03 | naked | 0.104 | 0.209 | −0.965 | −0.5427 |
| 0.0655 | naked | 0.274 | 0.547 | −0.909 | −0.5426 |
| 0.0688 | switch | 0.293 | 0.586 | −0.902 | −0.5425 |
| 0.0725 | trapped | 0.315 | 0.629 | −0.895 | −0.5425 |
| 0.10 | trapped | 0.506 | 1.012 | −0.831 | −0.5421 |
| 0.18 | trapped | 1.508 | 3.016 | −0.497 | −0.5395 |
| 0.24 | trapped | 3.177 | 6.354 | +0.059 | −0.5393 |

- **No sign change at the switch.** λ_loc changes sign near α ≈ 0.235, and nothing happens to the spherical modes there.
- *One separation holds, from the balance law and not from buckling:* the naked stable states have load ≤ 0.586 in this foliation, below the vacuum bound 1. The matter term supplies the rest of the gain. This separates the models, but it says nothing on stability: N = 0 also at load 6.
- Only spherical modes were tested. Shape modes (l ≥ 2) with gravity are not known in this family. At α = 0 mode stability without symmetry is CITED (Weissenbacher–Koch–Donninger 2503.02632, search extract).

---

## 3. Q3: growth that is swept out and growth that stays

**3.1 Criterion for pure transport [PROVED].** ∂_τf+Σc_iy_i∂_if = a(y)f, all c_i > 0, a smooth. Smooth modes (nonzero to finite order at y = 0) have the rates a(0)−Σα_ic_i. *Proof:* insert the lowest Taylor term. ∎ So growth stays if and only if **a(0) > 0**. Growth at y ≠ 0 is swept out. For rough f = |y₁|^ν the rate is a(0)−νc₁, ν not an integer. This continuous family is the reason that only smooth modes count.
- In this class "stagnation point plus positive net local rate" does force growth that stays. The *net* rate counts, and strain 1 does not make it positive (2.2).

**3.2 With waves: an exactly solvable load [PROVED; four cases SYMBOLIC].** On the flat vertex take
 (3.1) u_tt−Δu = (M/t²)u, M > 0, regular at the center and smooth across N.
> **Proposition 1.** *The smooth modes of angular number l have the rates λ = √(¼+M)−½−l−2n and −√(¼+M)−½−l−2n, n = 0, 1, … (stated for noninteger λ). So a mode with angular number l grows if and only if M > l(l+1).*

*Proof.* Put u = t^{μ−l}r^lY φ(z), z = r²/t², λ = −μ. φ = ₂F₁(A,B;C;z), A = (l−μ+β)/2, B = (l−μ+1−β)/2, C = l+3/2, β(β−1) = M. C−A−B = 1+μ. The nonsmooth part at z = 1 is (1−z)^{1+μ} with coefficient Γ(C)Γ(A+B−C)/(Γ(A)Γ(B)). It vanishes if and only if A or B is in {0,−1,…}. ∎
- *Reading.* √(¼+M)−½ is the local growth at the center (T″ = MT/t²). Each angular step costs 1, the outflow rate. For l = 0 each M > 0 gives growth that stays. **A shape mode, l = 2, needs M > 6.** The center is a stagnation point with positive load for each M > 0, and for 0 < M < 6 no shape mode grows.
- In Kasner the outflow in y and z is only 1/3 per step, and the homogeneous mode costs nothing. This is the reason that its mode stays.

**3.3 High frequency [PROVED].** *A packet that stays at a fixed rescaled place follows a null geodesic that is an orbit of K.* So K is null there. At the center K is timelike, so **the center is no stagnation point for high-frequency waves**: they pass at the speed of light. Fixed places are the generators of N along which K is tangent (Kasner: poles and equator). There the rate falls by a fixed amount per derivative of smoothness if κ\* < 1 (CITED, RATE_ONE). So the Briggs–Bers criterion at high frequency sees only rough modes, for every background. It cannot separate vacuum from the sigma model.
- At frequency of order one the local theory has no small parameter. The number of growth lengths inside P is of order b. So the criterion becomes the mode problem on P∪N itself.

**3.4 Verdicts.**

| background | growth inside P | smooth growth that stays |
|---|---|---|
| Kasner (−1,2,2)/3 | net local rate 2/3 | **yes**, 2/3, 1/3, 1/3 |
| Kasner D = 50 | none, −4/7 | none |
| flat | false +1, singular on N | none |
| hedgehog n = 0 | potential (2−4sin²F)/r² < 0 for F > π/4, away from the center | **none** in the spherical class; swept out |
| echoing scalar solution 1, twist sector | – | none, −0.6732 ([TM]) |

- Every background has one growth that stays and is not physical: the shift of O, rate 1. A local criterion cannot tell it from a shape mode.

**Answer to Q3.** Strain ≥ 1 at a regular center does not force growth that stays. Three separate reasons: the threshold in 2.2 is 3; the balance law bounds a supremum over P, and not the value at the center; outflow and waves cost l(l+1) in 3.2. Whether all D = 4 vacuum vertices have a growing mode stays OPEN.
- *The balance law read as a stability statement:* gain − loss = 1 is the condition that the **background** repeats. So the strain 1+loss is used up. No excess is left over for a disturbance by this identity.

---

## 4. Q4: Derrick-type arguments

**4.1 The three deformations are coordinate changes [PROVED].** For a smooth vector field V, L_Vg solves the linearized equations, and the Einstein–Hilbert action changes by boundary terms only, at every order. This covers (a) isotropic dilation, (b) anisotropic dilation V = Σa_ix_i∂_i, and (c) a dilation of the interior relative to N. In field theories on a fixed background, F(x) → F(μx) is a physical change. **In gravity it is not, since the metric itself is the field.** So a Derrick family for the metric must change g without a pullback. For Kasner such changes are the exponents (rate 0) and the structure constant C^x_yz (rate 2/3). The second is not a dilation.

**4.2 No functional.** Let A = K♭/g(K,K), where g(K,K) ≠ 0.
> **Theorem 2 [PROVED].** *Let h ↦ □h+(zero order)h act on a tensor bundle E, on fields of rate λ on a homothetic background. If there is a smooth invertible pointwise multiplier 𝓜 for which the operator reduced along K is formally symmetric, then (1−λ)dA = 0. So for λ ≠ 1, K is orthogonal to hypersurfaces.*
> **Corollary.** *In D = 4 vacuum, a functional on scale-invariant metrics whose Euler–Lagrange equations are the reduced equations in harmonic gauge, up to an invertible pointwise factor, exists near a homothetic solution only if that solution is flat.*

*Proof.* 1. Scalars. In coordinates with K = ∂_τ, g = e^{2τ}ĝ(y), φ = e^{−λτ}φ(y), the reduced operator is divergence form plus (2−2λ)√ĝ ĝ^{τj}∂_jφ plus zero order. Symmetry with a multiplier 𝓜 needs d log 𝓜 = (2−2λ)(ĝ^{ij})⁻¹ĝ^{τj} = −(2−2λ)A_j. So (1−λ)dA = 0.
2. Tensors. The principal symbol is scalar. Write the operator with the derivative D along the directions orthogonal to K; no other first-order term remains except an exact one, since ∇_KK = 2K−½∇g(K,K). Symmetry gives D𝓜 = 0 for 𝓜 as a map from rate λ to rate 2−λ, up to that exact factor. Then the curvature of D gives [R_ij,𝓜]-type terms + 2(1−λ)(dA)_ij𝓜 = 0. Multiply by 𝓜⁻¹ and take the trace. The commutator has trace 0. So (1−λ)dA = 0.
3. L_Kg = 2g gives: dA = 0 ⇔ K♭∧dK♭ = 0. On an open set this makes g a cone, and in D = 4 vacuum flat (ledger 3.4). For the corollary, the second variation of 𝓕 supplies 𝓜 at λ = 0. ∎
- *Checks [SYMBOLIC]:* the identity in step 1; K♭∧dK♭ ≠ 0 on Kasner.
- *Meaning.* The operator at rate λ is adjoint to the one at 2−λ (ledger 2.2). The stationary problem is λ = 0, and its adjoint is λ = 2. The two agree up to a factor exactly when K has no twist. **The obstruction to a Derrick argument in vacuum is the twist that every nonflat D = 4 vertex must have.**
- *Not excluded:* nonlocal multipliers, and multipliers with derivatives. Canonical energy is a conserved form of another type, and it is indefinite (ledger 4.4).

**4.3 The sigma model has the functional [PROVED for α = 0].** K lies in the (t,r) plane, so K♭∧dK♭ = 0 in every spherical solution, for each α. At α = 0 self-similar maps are harmonic maps from ℍ³, with energy ∫(F_χ²+2sin²F/sinh²χ)sinh²χ dχ.
- Second variation: L = −Δ+2cos2F/sinh²χ. Modes satisfy Lv = λ(2−λ)v. The shift of O gives v₁ = ρF_ρ√(1−ρ²) > 0 with Lv₁ = v₁ [SYMBOLIC]. A positive solution implies **L ≥ 1** on fields of compact support. So the second variation is positive for n = 0.
- *Role of the target term:* 2cos2F = 2−4sin²F ≤ 2. The curvature of the target **lowers** the second variation against the free field of angular number 1. It makes the state exist ([SH] 4.7). So "the target resists concentration, and this gives stability" is REFUTED as a mechanism.
- Deformation (c), ρF_ρ, times its weight, is v₁: the shift of O. It carries no information.
- At the switch, 2.5 and [SH] 1.7 show no change of the modes. A Derrick quantity on the interior cannot see the switch, since the switch is an event in the exterior ([SH] 3.2).
- **The required failure "by exactly the target term" does not occur.** The models differ by the twist of K, before the target term enters. The scalar field has twist-free K and no target term.

**4.4 Echoing states.** Only the map Ψ, Ψ\*g = q²g, is available.
> **Proposition 3 [PROVED].** *On fields with φ∘Ψ = q^{−λ}φ, a local multiplier 𝓜 that makes □ symmetric over one period exists only for λ = 1, for every background and every matter model.*

*Proof.* Symmetry needs d𝓜 = 0. Invariance of 𝓜φ□ψ√g under Ψ needs 𝓜∘Ψ = q^{2λ−2}𝓜. ∎
- So period-averaged statements are identities, and not second variations. The averaged virial identity is the balance law: mean gain = 1+mean loss ([C] (3.1)). It holds with matter work added in the sigma and scalar models. It has no sign for a perturbation.

**4.5 What is the second effect in vacuum?** Dispersion: waves leave through N (loss). Focusing by strain is the gain. Both are scale-invariant, with the same weight per unit of τ. So a dilation cannot favor one of them, and Derrick's sign argument has no input. The premise "one effect only" is not correct.
- *Can the balance be stable?* **In vacuum, D = 50: yes at the level of modes.** That vertex is nonflat, gravity only, and has no growing mode (only neutral changes of exponents) ([KM] 4.2). It is hidden. So "gravity alone cannot balance itself stably" is REFUTED as a principle without the dimension.
- With gravity plus a wave field and no target term: the echoing scalar solutions known all have N ≥ 1, and the self-similar K = 1/3 has N = 0 and is hidden ([SH] 6).
- D = 4 vacuum: no stable example is known. OPEN.

---

## 5. What is left, and relation to M4′

**5.1** No quantity here separates vacuum from the sigma model *and* implies growth. Two quantities separate only: the load (≥ 1 against ≤ 0.586) and the twist of K (nonzero against zero). The second is exact.

**5.2 Statement that remains [OPEN; the growth half of Problem O₁ in [T3]].** *A nonflat homothetic D = 4 vacuum vertex with metric smooth across N has a smooth physical mode with λ > 0, or is hidden.* First missing step for Q1: *a local growing solution at the center that continues smoothly across N.* Example 2.4.2 shows that this step can fail. A twist-free K makes the reduced problem self-adjoint, so a proof for vacuum must treat a problem that is not self-adjoint.

**5.3 Relation to M4′ (signed form).** One exit suffices there. If a limit set contains a nonflat Kasner state, the Bianchi II mode gives an exit from a neighborhood of *that state*. But such a limit set is already hidden (MARGIN Theorem 2, 5). For limit sets without homogeneous states Q1 supplies no exit. **So nothing is gained for M4′.**

**5.4 Reasons that close the routes.**
- *Q1:* the balance law guarantees load 1, local growth independent of shape needs load above 3, and the local rate depends on the observers and is wrong on flat space and on g_j. For a vertex all lengths are equal, so gradients are never small, and smoothness on N decides.
- *Q4:* dilations of the metric are coordinate changes. A local functional would require a twist-free K, and in D = 4 vacuum this means flat space. In D = 50 vacuum balances without growing modes exist.
- *Not closed:* nonlocal functionals; a direct proof for the mode problem on P∪N.

**5.5 One line. Does not close M4′ or a censorship conjecture. Weakens no assumed statement.**

---

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 6.1 Load constants and the sign of λ_loc | a wrong factor would move the threshold 3 | inequality sampled at 4·10⁵ points; Kasner gives b = 3 and the known rates; the flat Kasner solution gives equality; flat false mode verified in the linearized equations with the predicted rate 1 |
| 6.2 Theorem 2, step 2 (tensors) | an overlooked first-order term along horizontal directions | scalar case in coordinates; the result is consistent with the pairing λ ↔ 2−λ (no obstruction at λ = 1), with twist-free cones, and with the known functional for harmonic maps from ℍ³. The tensor step was not checked by a program. The statement uses harmonic gauge |
| 6.3 g_j at the center: e_⊥ = −e_x/2 | nongeodesic axis curve or a magnetic part | the center is the common fixed set of the rotation and of x → −x, so it is a geodesic; the metric is twist-free; axisymmetry and trace 0 fix e_⊥; the Killing length is a Jacobi field; j = 1 gives Kasner |

Smaller risks: Proposition 1 at integer λ; the hedgehog lapse formula (two forms agree to 10⁻¹⁶).

## 7. Prior work (short search, three web queries)
- Known: BKL and the Bianchi II bounce; convective and absolute instability (Briggs, Bers; from memory); Derrick's theorem and a version in curved spacetime ([1906.00702](https://arxiv.org/abs/1906.00702), search extract); mode stability of the wave map without symmetry ([2503.02632](https://arxiv.org/abs/2503.02632), [2601.19515](https://arxiv.org/abs/2601.19515), extracts); stability criteria at sonic points for self-similar fluids ([gr-qc/0109042](https://arxiv.org/abs/gr-qc/0109042), extract).
- Not found: (0.2), Theorem 2, Proposition 1 in this use. The search is short. **No claim of novelty.**

## 8. Files (`buckling/`, run inside with `../.venv/bin/python`)
`checks.py` (2.2, 2.3, 2.4, 3.2, 4.2, 4.3; `checks.log`), `load.py` (2.5; `load.log`).

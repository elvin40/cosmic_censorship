# Does the twist of the homothety force a growing mode? (2026-12-31)

One author (AI), one session, no second reader. Scripts, logs: `twist_stability/`.
Levels: **PROVED** (argument here, not refereed); **EXACT** (rational arithmetic at stated points of exact metrics); **SYMBOLIC**; **NUMERICAL**; **CITED**; **OUTLINE**; **OPEN**; **REFUTED**.
[KM] = KASNER_MODE, [Bk] = BUCKLING, [Fam] = FAMILY, [Tw] = TWIST, [TM] = TWIST_MODE, [OE] = ONE_EXIT, [ST] = STRAIN_TRAP.
Conventions: L_Kg = 2g, D = 4 unless stated. H = dK♭, λ = |K|², a = i_KH, ω = i_K\*H = twist one-form of K. A mode of rate ν satisfies L_Kh = (2−ν)h up to gauge and grows if ν > 0 (the letter λ of the other files is ν here). s² = −λ at the center.
N = number of growing physical modes, m = number of Killing fields that move the vertex.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **System for norm and twist.** dλ = 2K♭−a; dω = 2\*dK♭; ∇·(λ⁻²ω) = 0; λ□λ = \|dλ\|²−\|ω\|²+4λ. The homothetic weight enters only through dω and the term 4λ | PROVED; EXACT on Kasner (−1,2,2)/3 and F(2,½) (1) |
| 0.2 | **The corrected potential exists and is empty.** With dW = −2\*H the form ω+W is closed, but its potential is an arbitrary function χ. The corrected formula is h = K♭⊙ω+χg modulo gauge | PROVED (2.1) |
| 0.3 | **This h solves the linearized equations for no function χ**, on Kasner, g₂ = F(2,0), or F(2,½). So the Ehlers mode of K has no replacement of this form | PROVED for these three metrics (EXACT rank test) (2.2) |
| 0.4 | Even a successful replacement would not grow. A tensor of weight 4 has rate −2. A derivative along a family of homothetic solutions ("duality rotation") has rate exactly 0 | PROVED (2.3) |
| 0.5 | In the reduced operator the twist is a first-order term with the factor (1−ν). For a real mode of a scalar field it contributes **only a boundary term** to the quadratic form. This is a gyroscopic term. It has no sign that favors growth | PROVED for scalar fields (3) |
| 0.6 | **No rate formula in the twist.** On g_ε the twist at the center is (2/3)ε, from 0 to ∞, and the known largest rate stays 2/3. On Kasner the rate *falls* from 0.667 to 0.462 while ∮\|ζ\|² *rises* from 0.443·4π to 0.534·4π (u = 1 to 3) | EXACT; rate on g_ε as in [Fam]; torsion NUMERICAL (4) |
| 0.7 | "Rate ≥ C·(twist)" and "rate ≥ C > 0" are both false on the exact vacuum examples | second: PROVED given (B) of [KM]; first: PROVED for the known 2/3 mode, for the largest rate as in [Fam] (4.3) |
| 0.8 | **"Twist of K ⇒ growing mode" is REFUTED outside D = 4 vacuum.** Vacuum Kasner in D = 50 has a twisting K and no growing mode. In D = 4 with a scalar field, Kasner (7,1,1)/9 has a twisting K and is stable | PROVED given [KM]; CITED (5) |
| 0.9 | **In D = 4 vacuum the hypothesis is empty.** "K twists" is equivalent to "not flat" (ledger 3.4). So the proposed theorem is the known open statement in other words | PROVED (6.1) |

**Plain meaning.** A twisted rod buckles earlier. We tested whether the twist of the scaling motion destabilizes a collapsing vacuum in the same way. It does not do so by itself. Two exact collapses have this twist and no growing disturbance. In the vacuum examples that do grow, the growth speed does not follow the amount of twist. The growth comes from a stretching symmetry direction.
**Implication:** twist separates vacuum from the stable sigma-model state, but it does not cause the instability. **Verdict: bad for this route, neutral for the conjecture.**

---

## 1. The system for K

**1.1 [PROVED].** ∇_aK_b = g_ab+½H_ab. In vacuum ∇_a∇_bK_c is given by the curvature as for a Killing field, so dH = 0 and d\*H = 0. Then:

| | Killing field X | homothety K |
|---|---|---|
| gradient of the norm | dλ = −a | dλ = 2K♭−a |
| curl of the twist | dω = 0 | **dω = 2\*dK♭** |
| divergence of the twist | ∇·(λ⁻²ω) = 0 | the same |
| norm | λ□λ = \|dλ\|²−\|ω\|² | λ□λ = \|dλ\|²−\|ω\|²**+4λ** |
| algebra | λ\*H = X♭∧ω+\*(X♭∧a) | the same |

*Proof.* dω = L_K\*H−i_Kd\*H = 2\*H, since \*H has weight 2. The algebraic line is the decomposition of a 2-form along K. The other two follow from div K = 4 and from |H|² in terms of a and ω, with |a|² = |dλ|²−4λ (use K·dλ = 2λ). ∎ Check: `ident.py`.
- *Complex form.* 𝓗 = H+i\*H and σ = i_K𝓗 = a+iω satisfy dσ = 2𝓗. For a Killing field dσ = 0, and σ is the gradient of the Ernst potential. For K, σ is a *potential of* 𝓗. The scalar becomes a one-form.
- *Consequence.* \*H = d(½ω) is exact. So the integral of \*dK♭ over every closed surface is 0: the homothety has no conserved charge.

**1.2 The twist of a perturbed solution [PROVED].** Let h be a mode of rate ν on g, K fixed, K′ = K♭+i_Kh.
 (1.1) ∇^b(dK′)_ba = −ν(∇^bh_ba−∂_a tr h) to first order.
*Proof.* For Ricci-flat g′ and S = L_Kg′: ∇^b(dK′)_ba = ∇^bS_ba−∂_a tr S. Here S = 2g′−νh. ∎ (`perturbed.py`: both sides equal 4/3 in the one nonzero component of a test case with ν = 2/3.)
- In a gauge with ∇^bh_ba = ∂_a tr h, δ = δ(\*dK′) is closed and has weight 2−ν. So d(i_Kδ) = (2−ν)δ. *A scalar twist potential of the perturbation exists only at ν = 2,* the dual value of rate 0. For every other rate the twist gives no conserved number. No growing rate is selected.

## 2. Replacement of the Ehlers mode

**2.1 The corrected potential [PROVED].** For a Killing field, h = −2ω̂g+X♭⊙W with dω̂ = ω, dW = −2\*dX♭ ([KM] (1.2); ⊙ = sum of both orders). For K put dω̂ = ω+W, which is closed because dω+dW = 0. The general solution is W = −ω+dχ, ω̂ = χ, **χ arbitrary**. So
 h = −K♭⊙ω+K♭⊙dχ−2χg.
Since L_{χK}g = 2χg+K♭⊙dχ, this is −K♭⊙ω−4χg modulo gauge. The potential carries no information on the twist. The only remaining freedom is one conformal factor.

**2.2 No solution [PROVED for three metrics].** Let M = linearized Ricci tensor of K♭⊙ω. The linearized Ricci tensor of χg is −∇²χ−½□χ g (checked). So χ must satisfy ∇²χ = M−(tr M/6)g =: 𝒩, up to a constant factor and sign. Then ∇_c𝒩_ab−∇_a𝒩_cb = (Riemann)·dχ is a linear system for the four numbers dχ.

| background | rank of the matrix | rank with the right side | |
|---|---|---|---|
| Kasner (−1,2,2)/3 | 4 | 5 | no χ |
| g₂ = F(2,0) | 4 | 5 | no χ |
| F(2,½) | 4 | 5 | no χ |

 One point of each metric is sufficient for "no". The arithmetic is exact (`conformal.py`).
- *Wider test [EXACT, `ident.py`].* Ten tensors built from g, K♭, a, ω, H, each multiplied by 1, |H|², H·\*H, and in a second run divided by λ (weights 4 and 2): 30 coefficients, 40 equations. On F(2,½) the null space contains only: −L_{λK}g (gauge), 2g (gauge), and the identity |a|²−|ω|² = ½λ|H|² (the zero tensor). On Kasner the additional null vectors only express H·\*H = 0. **Nothing that contains K♭⊙ω solves the equations.**

**2.3 The rate is fixed before the equation is solved [PROVED].**
- *Type 1, formula quadratic in K.* Weight 4, so rate −2, as the Ehlers mode of a Killing field that commutes with K. A nonlocal correction that commutes with the scaling does not change this. This extends [KM] 3.4.
- *Type 2, "duality rotation" of (norm, twist).* If it gives a family g(s) of homothetic solutions, ∂_sg has rate 0 ([KM] 3.2).
 *Example:* on g_ε the complex curvature invariant is (1+iε)²/(r+iS)⁶ ([Fam]). So ε turns the electric into the magnetic part at the center (table in 4.1). ∂_εg_ε is the neutral mode of [KM] 1.3, not a growing one.
- *Comparison with the known modes.* Kasner has growing rates 2/3, 1/3, 1/3. F(ε,c) has 2/3 and a pair (1−k)/3. **The candidate reproduces none of them.** At Kasner and F the rate 2/3 is 2c−2 with c = 4/3, the weight of the Killing field X, and not of K.

## 3. The rod analogy as an exact statement

**3.1 The rod.** Compression P and torque M act on a shaft of length π, EI = 1, simply supported. In complex notation −v″−iMv′−Pv = 0. The gauge factor e^{−iMz/2} gives instability at P = 1−M²/4 [SYMBOLIC]. The torque lowers the threshold because it is an *imaginary* first-order term that couples the two bending directions. The problem stays self-adjoint.

**3.2 The vertex [PROVED for scalar fields].** By [Bk] 4.2 the operator on fields of rate ν contains the twist only through (1−ν)A, A = K♭/λ, dA = 0 ⇔ no twist. Put μ = ν−1, ĝ = e^{−2τ}g, Kτ = 1, φ = e^{ντ}u(y). Then the first-order term is a multiple of μ(aⁱ∂_iu+∂_i(aⁱu)), aⁱ = √|ĝ| ĝ^{τi}, and
 (3.1) u·(aⁱ∂_iu+∂_i(aⁱu)) = ∂_i(aⁱu²).
- For real modes the twist drops out of the quadratic form in the interior. Only the flux at N remains. It acts like a Coriolis force and not like the torque of the rod.
- It has the factor 1−ν: it vanishes at ν = 1 and changes sign there. It has no special role at the stability border ν = 0.
- *Tensor fields.* ∇_Kh = −νh−½(H acting on both indices of h). So the twist also appears as an antisymmetric matrix. This is the true analog of the coupling of two bending directions. The invariant quadratic form on tensors is indefinite, so no sign follows. Not carried further.

**3.3 Rotation and negative energy [OUTLINE].** K is a Killing field of ĝ, so the reduced problem is a wave problem on a stationary, rotating background. If K is spacelike near N, the energy defined by K is not positive there, as in the ergoregion of a rotating black hole. For a conformally coupled test field this energy scales as e^{2(ν−1)τ}. So the mechanism concerns **rates above 1**. All known physical growing rates of exact vacuum vertices are below 1 (at most 0.829). So this mechanism does not produce them.

## 4. Rates against the amount of twist

**4.1 Measures.** The quantity |ω|/|K|² of the task is not scale invariant. The invariant one is **Ω = |ω|/|K|** at the center (rotation of the central observers against K). In addition **T = s²(|E|²+|B|²)^{1/2}**, the central tidal tensor. If Ω = 0 it gives the first terms of the twist near the center, since ∇_aH_bc = 2R_dabcK^d up to orientation. Third measure: Z = ∮|ζ|²/4π on the section t = const of N. It depends on the section.

| vertex | Ω | T | Z | largest growing rate |
|---|---|---|---|---|
| Kasner u = 1 | 0 | 0.544 | 0.4429 | 2/3 |
| u = 1.5 | 0 | 0.512 | 0.4645 | 0.632 |
| u = 2 | 0 | 0.458 | 0.4930 | 0.571 |
| u = 3 | 0 | 0.362 | 0.534 | 0.462 |
| u = 30 | 0 | 0.046 | not converged | 0.064 |
| g_ε, ε = 1, 2, 5 | 2/3, 4/3, 10/3 | 0.770, 1.217, 2.776 | – | 2/3 |
| F(2,c), c = 0.2, 0.5, 0.7 | 4/3 | 1.221, 1.242, 1.266 | – | 2/3; second pair 0.008, 0.054, 0.122 |
| F(5,c), c = 0.5, 0.8 | 10/3 | 2.833, 2.920 | – | 2/3; second pair 0.046, 0.140 |
| g_j, j = 1, 2, 3, ∞ | 0 | 0.544, 0.642, 0.669, 0.717 | – | 0.667, 0.760, 0.785, 0.828 (Ehlers mode of Y) |

- Ω, T are EXACT for F(ε,c), at the center σ = −r²/4. The relation 8(|E|²−|B|²) = s⁴·|Riem|² holds at all ten parameter pairs. For c = 0: s⁴|E|² = 8/27, s⁴|B|² = (8/27)ε².
- Z is NUMERICAL, grids 60 and 120. They agree to 5 digits for u ≤ 2 and to 3 digits at u = 3. The area 68.0134 and Z = 0.4429 at u = 1 agree with [ST].
- *Rates:* Kasner max(p_i+p_j−p_k)−1. "Largest" on g_ε and F(ε,c) is as in [Fam] (conditional there on completeness and on a bound for rates). The lower bound 2/3 is proved. For g_j only the Ehlers rate is listed.

**4.2 A closed formula on Kasner [PROVED, SYMBOLIC].** T² = 2|p₁p₂p₃|, and
 (4.2) **(rate/T)² = 2(1+u+u²)/(1+u)² ∈ [3/2, 2).**
So on this one family the rate is comparable to the central tidal field and tends to 0 with it.

**4.3 Answers.**
- *Monotone?* **No.** In Z: decreasing on Kasner, u = 1 to 3. In T: increasing on Kasner and g_j, constant on g_ε. In Ω: 0 with rates from 0.06 to 0.83, and all values with rate 2/3.
- *Rate → 0 as twist → 0?* On Kasner yes in T, for u → ∞. The members there are nonflat, with regular center and metric smooth across N, and the rate has no positive lower bound. In a class with bounded geometry, smooth across N, the limit "twist → 0" does not occur, since no vertex lies near flat space (ledger 3.3).
- *Lower bound?* (4.2) as an inequality, rate ≥ √(3/2)·T, fails for g_ε with ε > 0. Any "rate ≥ C·T" or "rate ≥ C·Ω" fails for ε → ∞, *if* 2/3 is the largest rate there. For the known 2/3 mode itself it fails without this condition. **REFUTED as a formula for the known mode.**
- "Rate ≥ ⅔·min(T,1)" agrees with every D = 4 vacuum row. This is no evidence for a general law: every row has a Killing field X with [K,X] = −cX, c > 1, and the bound fails in D = 50 (T = 0.990, rate −4/7).

## 5. Controls

For Kasner metrics K = t∂_t+Σc_ix_i∂_i, and K♭∧dK♭ has the coefficients 2(p_j−p_i)c_ic_jx_ix_jt^{2p_i+2p_j−1}. **So K twists if and only if two exponents differ.** Let w = max|(p_i−p_j)c_ic_j|.

| vertex | twist of K | N | what it shows |
|---|---|---|---|
| sigma model, stable state | 0, K lies in the (t,r) plane | 0 | consistent with the idea |
| **vacuum Kasner, D = 50** | **≠ 0**, w = 0.280, T = 0.990 | **0** ([KM] 4.2) | twist and vacuum do not suffice; D = 4 must be used |
| **scalar field, (7,1,1)/9, D = 4** | **≠ 0**, w = 32/243 = 0.132, Z = 0.070 | 0: twist modes decay (rate ≤ −2/9, [Tw] Theorem 3); nonlinear stability CITED there | twist and D = 4 do not suffice; vacuum must be used |
| vacuum Kasner u = 14.50, D = 4 | w = 32/243, **the same** | ≥ 4, largest rate +0.128 | equal twist coefficient, opposite result |

- The D = 50 vertex has *larger* T than vacuum Kasner in D = 4. So a threshold in T, as for the rod, does not help.
- What differs between the last two rows is Σp_i² = 1, which forces min p_i < 0. This is the vacuum constraint ([Tw] 3.2), not the twist.
- *Converse direction.* Twist is not needed for growth either: spherical echoing scalar solutions and spherical sigma-model states with n ≥ 1 have growing modes (ledger 3.6, STABLE_HIDDEN 4.6) without rotation.
- The past cone N of both twisting controls: metric smooth across N; N analytic for (7,1,1)/9, of finite smoothness for D = 50.

## 6. Conclusion

**6.1 Status of the idea.**
- *"Twist of K ⇒ smooth growing mode", as a mechanism:* **REFUTED** by two controls (5).
- *Restricted to D = 4 vacuum:* **OPEN, but not a new statement.** There "K twists" ⇔ "not flat" ⇔ "nonflat vertex". So the restricted form is exactly the open statement of [Bk] 5.2 and [KM] 5.1. The word "twist" adds no hypothesis that a proof can use.
- *First missing step:* one smooth nontrivial solution of rate ν > 0 of the linearized equations that is built from K. By 2.2 and 2.3 it is not of Ehlers type and not a derivative of a homothetic family. The known sources need a Killing field X with c > 1.

**6.2 What a proof must use.** Vacuum and D = 4 both, in a line that fails for (7,1,1)/9 and for D = 50. The equations 0.1 use only Ric(K,·) = 0 and D = 4. For the scalar field Ric(K,·) ≠ 0, so 0.1 has source terms there. For D = 50 the twist is a form of degree 47 and has no Ernst-type system. **So 0.1 itself passes both controls. It does not give growth.**

**6.3 Relation to N > m.** The exit theorem [OE] needs N > m.
- A theorem "twist ⇒ N ≥ 1" would suffice only for m = 0. Kasner (−1,2,2)/3 twists and has N = m = 3.
- Modes of Ehlers type come with the Killing field that absorbs them ([OE] 3.1). A mode built from K alone would not add to m. This is the reason that the idea was attractive. No such mode was found.

**6.4 One line. Does not close. The affected part of the hardest lemma M4′ is the existence half ("each unenclosed limit vertex has N > m"); it is not weakened.** Added to the refuted routes: twist of K as the cause of growth, Ehlers-type modes of K, and rate formulas in the twist.

## 7. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 7.1 Signs and factors in 0.1 and in the corrected formula | a wrong sign could hide a solution | the four equations hold exactly on two metrics, one with ω ≠ 0 at the center. Test 2.2 permits an arbitrary function χ, so the factor in front of χ does not matter. The conformal formula was checked with a test function. The null space finds the expected gauge solutions, so the program can detect solutions |
| 7.2 Twist measure at the center | in F(ε,c) K rotates at the center, so ∇ω is not 2B there. The first version used it and was wrong | found by the curvature identity 8(\|E\|²−\|B\|²) = s⁴\|Riem\|². After the correction it holds at ten parameter pairs |
| 7.3 Torsion integral for u ≠ 1 | the cone is not smooth at two circles of normals. The first grid gave values that *fall* with u (0.239 at u = 3) | graded grid; two resolutions agree for u ≤ 3; the value at u = 1 equals that of [ST]. Values for u ≥ 5 are not used. The conclusion "not monotone" needs only u = 1, 1.5, 2 |

*Weak points not removed:* "no growing mode" for D = 50 rests on [KM] Theorem 1 (given a bound on rates, outline for D > 4). For (7,1,1)/9 the modes outside the twist sector rest on a cited stability theorem. Section 3.2 is proved for scalar fields only. Section 3.3 is an outline.

## 8. Prior work (short search, two web queries; Zenodo not used)
- [2205.11715](https://arxiv.org/abs/2205.11715) (Shlapentokh-Rothman, "Twisted Self-Similarity and the Einstein Vacuum Equations"; search extract): self-similar vacuum solutions whose homothety can be spacelike on the past light cone. "Twisted" there means that K is not along the generators.
- [2103.15549](https://arxiv.org/abs/2103.15549) (homothetic fields in stationary axisymmetric vacuum), [gr-qc/0010026](https://arxiv.org/abs/gr-qc/0010026), [gr-qc/0108055](https://arxiv.org/abs/gr-qc/0108055) (twisting type N with a homothety): extracts only.
- Greenhill's formula: standard, from memory, checked in 3.1.
- Not found: the system 0.1 in this form, the test 2.2, formula (4.2), or a stability statement in terms of the twist of K. The search is short. **No claim of novelty.**

## 9. Files (`twist_stability/`, run inside with `../.venv/bin/python`)
`jets.py` (exact Taylor arithmetic, metrics), `ident.py` (1.1, wider test in 2.2), `perturbed.py` (1.2), `conformal.py` (2.2), `measure.py` (4, 5), `exact.py` (3.1, (3.1), 4.2, equal twist coefficient). Each has a log.

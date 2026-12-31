# Source of the Kasner growing mode, and whether it exists for every vacuum vertex (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `kasner_mode/`.
Levels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL**; **CITED**; **OUTLINE**; **CONJECTURE**; **REFUTED**.
[Tw] = TWIST.md, [Mod] = MODULI.md, [Dyn] = IDEA_DYNAMICS.md, [Cat] = EXACT_CATALOGUE.md, [Fam] = FAMILY.md, [Hid] = HIDDEN.md, [Inv] = INVERSION.md, [Rep] = github.com/SRestia/strong-cosmic-censorship.
Conventions: L_Kg = 2g, K points away from O. h has rate λ if L_Kh = (2−λ)h up to gauge. It grows if λ > 0. Kasner: g = −dt²+Σt^{2p_i}dx_i², c_i = 1−p_i > 0, K = t∂_t+Σc_ix_i∂_i, D = spacetime dimension.
**(B)** = "the rates of smooth physical modes are bounded above". It follows from [Mod] Theorem 2, whose hypothesis (T) holds at Kasner (stated for D = 4; for D > 4 the same argument, OUTLINE).

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Source of the mode.** It deforms the commuting translations of Kasner into a Heisenberg algebra, [∂_y,∂_z] = −n∂_x (Bianchi I → II). Its rate is c_x−c_y−c_z. For p = (−(D−3), 2, …, 2)/(D−1) this is 2/(D−1). It is not a change of exponents, of K, or of the scale of a Killing direction | PROVED, SYMBOLIC D = 4, 5, 6 |
| 0.2 | In D = 4 it is the infinitesimal Ehlers transformation of one Killing field X. Closed formula, any vacuum metric: h = −2ωg+X♭⊗W+W⊗X♭, dω = i_X\*dX♭, dW = −2\*dX♭. Rate 2c−2 if [K,X] = −cX | formula NUMERICAL (residual below 10⁻³⁸ on F(2,½) and Kerr); rate PROVED. The mode itself is known: [Rep], [Tw] |
| 0.3 | **Complete list at Kasner (−1,2,2)/3:** exactly three growing physical modes, rates 2/3, 1/3, 1/3 | PROVED given (B) |
| 0.4 | The partner of the 2/3 mode, supported in the closed past tube, is explicit after integration over x: k = t^{−2/3}ρ²(η²−ρ²)₊ dφ dx, η = 3t^{1/3}. It is Lipschitz | PROVED, SYMBOLIC |
| 0.5 | No local covariant polynomial formula in g and K gives a growing physical mode for all vertices | PROVED given (B) (3.5) |
| 0.6 | The formula 0.2 with K in place of X fails, by an exact identity: d(i_K\*dK♭) = 2\*dK♭ ≠ 0. If it did not fail, the rate would be −2 | PROVED; checked on F(2,½) |
| 0.7 | **"Vacuum, nonzero shear on N, regular center ⇒ growing mode" is false in high dimension:** p = (−1/7 (21 times), 1/7 (28 times)), D = 50, and p of type (3,7), D = 11. The metric is smooth across N. N itself has finite regularity | PROVED given (B); D = 11 agrees with cited stability theorems |
| 0.8 | Among all nonflat vacuum Kasner vertices in all D ≥ 4, only (−1,2,2)/3 has a C^∞ past cone | PROVED, using [Cat] Proposition 7 with one correction (4.3) |
| 0.9 | Uniform theorem for all vertices | **not obtained.** Conditional theorem only (5) |

**Plain meaning.** We asked why the simplest example of a collapsing vacuum is unstable. The reason is a symmetry of the example: one direction in space along which nothing changes, and which stretches during the collapse. Twisting space around this direction costs less and less. A general collapse has no such direction. We also found vacuum examples in higher dimensions that have distortion on the light cone and no growing disturbance at all.
**Implication:** the Kasner mode does not generalize by any formula, and distortion on the cone alone cannot force growth. A proof must use dimension four, or full smoothness of the cone. **Verdict: bad for this route to M4, neutral for M4 itself.**

---

## 1. The mode

### 1.1 Explicit form
 (1.1) h = 2n t^{2p_x} y dx dz, the first-order part of t^{2p_x}(dx+n y dz)².
- Linearized Ricci = 0 for (−1,2,2)/3; (−1,1,1,1)/2; (−3,2,2,2,2)/5; (−2,3,6)/7 [SYMBOLIC, `checks.py` item 1].
- *Not gauge, every D [PROVED].* On Kasner only the components R_abab are nonzero. In the frame (t,x,y,z), (L_VR)_{txyz} contains only R_{axyz}, R_{tayz}, R_{txaz}, R_{txya}. All of them are 0 for every a. So δR_{txyz} is gauge invariant. It is n·(nonzero constant)·t^{power}; for D = 4 it is n t^{−5/3}. This closes the item left open in DIMENSION_DIAL.md 3.4 for D = 5, 6.

### 1.2 The number, in two lines
1. The one-form dx has weight c_x under K, and y dz has weight c_y+c_z. So n has the rate **λ = c_x−c_y−c_z = p_y+p_z−p_x−1**.
2. With p_x = −(D−3)/(D−1), p_y = p_z = 2/(D−1): λ = 2(D−2)/(D−1)−2(D−3)/(D−1) = **2/(D−1)**. In D = 4, Σc_i = 2 (volume ∝ t), so λ = 2c_x−2 = −2p_x: 2/3.
- So the mode grows because x contracts, measured in comoving coordinates, faster than y and z together. In D = 4 this is the same as p_x < 0: |∂_x| increases toward O.

### 1.3 What it is, and what it is not

| proposal | rate | verdict |
|---|---|---|
| change of exponents (motion on the Kasner circle) | 0 | different mode, neutral |
| change of the twist parameter ε (∂_εg_ε) | 0 | different mode: potential y²+z² in place of 1 |
| change of K, or anisotropic rescaling of x_i | 0, gauge | no |
| shift of the singular time or place | 1, gauge | no |
| **structure constant C^x_yz of the translation algebra** | c_x−c_y−c_z | **yes** |
| Ehlers transformation of X = ∂_x (D = 4) | 2c_x−2 | the same mode |

### 1.4 All growing modes of Kasner
> **Theorem 1 [PROVED given (B)].** *Let p be a vacuum Kasner solution, all c_i > 0, number of space dimensions ≥ 3. Every smooth physical mode on a neighborhood of P∪N has real rate λ ≤ max(0, max(c_k−c_i−c_j)), where i, j, k are different.*

*Proof.* 1. Let h be a physical mode of rate λ. ∂_ih = L_{∂_i}h is a smooth mode of rate λ+c_i. By (B) there is a last derivative h̃ = ∂^αh that is not gauge, with ∂_ih̃ = L_{V_i}g for all i. Its rate is λ+Σα_ic_i ≥ λ.
2. Z_ij = ∂_iV_j−∂_jV_i is a Killing field, since ∂_i, ∂_j commute.
3. If all Z_ij = 0, solve [∂_i,Y] = V_i on a convex domain. Then h̃−L_Yg depends on t only. The linearized Bianchi I equations give δp (rate 0, with a logarithm; for equal exponents also its rotated forms) and gauge. So its rate is 0.
4. If Z_ij ≠ 0, h̃ determines a first-order change of the algebra, [X_i,X_j] = Z_ij. The homothety gives it the rate c(Z)−c_i−c_j, c(Z) = the weight of Z. For Z = ∂_k, k ≠ i, j, this is c_k−c_i−c_j. For Z = ∂_i it is −c_j < 0. For a rotation (equal exponents) c(Z) = 0 and it is negative. ∎
- **Corollary [PROVED given (B)].** *For (−1,2,2)/3 the growing physical modes are exactly h (rate 2/3) and its two antiderivatives in y and z (rate 1/3).* At rate 2/3 only C^x_yz is available. A mode of rate 1/3 is fixed by (∂_yh,∂_zh), so there are at most two; two physical ones exist ([Cat] 2.4). An antiderivative in x has rate −2/3.
- This removes the restriction "twist modes over translations" in [Tw] Theorem 3. It also agrees with the lower bounds in [Cat] and [Fam].

### 1.5 The same mode without coordinates (D = 4)
Let X be a Killing field of a vacuum metric, 𝓔 = |X|²+iω. The nilpotent element of the symmetry group SL(2,ℝ) of the reduced equations acts by δ𝓔 ∝ i𝓔², with the 3-metric |X|²·(orbit metric) fixed. Written on spacetime:
 (1.2) **h = −2ω g + X♭⊗W + W⊗X♭, dω = i_X\*dX♭, dW = −2\*dX♭.**
- Both potentials exist locally: d\*dX♭ = 0 since div dX♭ = −2Ric(X) = 0, and d(i_X\*dX♭) = L_X\*dX♭ = 0. W → W+dχ changes h by L_{χX}g.
- *Check* (`ehlers.py`, 60 digits): linearized Ricci below 10⁻³⁸ at two points of F(2,½) and at one point of Kerr (X = ∂_t). With the opposite relative sign of dW it is of order 1. A change of orientation changes both signs. For Kasner, ω = 0 and \*dX♭ = const·dy∧dz, which gives (1.1).
- *Rate.* [K,X] = −cX gives X♭ the weight 2−c, \*dX♭ and W the same weight 2−c, so h has weight 4−2c and **λ = 2c−2**. Values: Kasner and F(ε,c) have c = 4/3 (rate 2/3); g_j gives 2|a|/(2+|a|), as in [Cat]; a rotation has c = 0 (rate −2).
- D > 4: \*dX♭ is a (D−2)-form, so (1.2) has no direct analog. The algebra picture 1.2 remains.

---

## 2. The properties that M4 needs

| property | result | level |
|---|---|---|
| smooth at center and across N | yes, polynomial in x_i, analytic for t > 0 | PROVED |
| not gauge | yes | 1.1 |
| border 0 | 2/3 > 0: counts as growing | – |
| COMBINE.md Corollary 2.2 | any λ > 0 is sufficient, given the power law | CITED |
| LOCAL_DENSITY.md 3.5 | needs λ > ς/2: holds if ς < 4/3 (ς = 1 is the case without redshift). The needed sign is **not** supplied: ±n are isometric | CITED + PROVED |
| faster than the shift of O (rate 1) | no. Not needed (STABLE_HIDDEN.md 2.2) | – |
| supported in the closed past cone | h itself is **not** supported there. Its partner is, with rate 2−2/3 = 4/3 < 2 | 2.1 |

**2.1 The partner [PROVED, SYMBOLIC].** For fields independent of x, with η = 3t^{1/3}, ρ² = y²+z², the twist potential solves ω_ηη+(5/η)ω_η = Δω. Two solutions:
 ω₁ = η^{−4} (the mode h), ω₂ = η^{−4}(η²−ρ²)₊ (supported).
 ∫η⁵(ω₁∂_ηω₂−ω₂∂_ηω₁) = **2π ≠ 0**, for every η. The flux ∫η⁵∂_ηω₂ is 0, so the metric perturbation also has support in ρ ≤ η:
 (2.1) **k = t^{−2/3}ρ²(η²−ρ²)₊ dφ dx.**
- Linearized Ricci of k is 0 inside. The boundary ρ = η is null. The jump tensor γ of the first derivatives satisfies γ·n = 0 and tr γ = 0, so there is no source on the boundary: k is a weak vacuum solution.
- k has rate 0. It is ∫dx of a localized solution, so the localized rate is 0+c_x = 4/3, in agreement with [Dyn] Theorem 2.
- *Localized version.* h is not gauge, so some smooth linearized data with compact support inside P have nonzero pairing with h. The homogeneous supported solution of rate exactly 4/3 follows from [Dyn] Theorem 2 (iii), under its Fredholm hypothesis. I have no closed form in four variables.
- *Same exterior.* The perturbation of the data can have compact support inside the past of O, so the exterior data are unchanged. Such a perturbation contains h with a coefficient ≠ 0.
- **So the first half of the M4 test statement holds for Kasner** (given the Fredholm hypothesis for localization). For g_ε the smooth mode S → S+δ of rate 2/3 is physical ([Fam] 4.1), and the same duality gives the partner of rate 4/3.

---

## 3. Candidates for a universal mode

| candidate | rate | result | exact reason |
|---|---|---|---|
| (a) translations (shift of O in time and space) | 1 | **refuted** as instability | L_Vg with V smooth: gauge. It moves O. Its pairing with every supported solution is 0 ([Dyn] Theorem 2 (i)) |
| (a) boosts, rotations, scaling | 0 | refuted | gauge |
| (a) special conformal, h = L_Vg | −1 | refuted | gauge, and decays |
| (a) special conformal, h = L_Vg−2σg | – | refuted | 3.1 |
| (b) curve of admissible data, for example Y → cY | exactly 0 | refuted | 3.2 |
| (c) pairing | – | refuted | 3.3 |
| (d) mechanism of Section 1 with K or another field | −2 | refuted | 3.4 |
| (e) any local formula in g and K | even integers | refuted | 3.5 |
| (f) stretching direction at the center | – | refuted for high D | 4.2 |

**3.1 [PROVED].** L_Vg−2σg solves the linearized equations if and only if σg does, that is ∇²σ = 0 (from (D−2)∇²σ+□σ g = 0). So σ is constant (h is gauge, since 2g = L_Kg), or ∇σ is parallel, and then g is flat or a plane-fronted wave ([Inv] Theorem 1 (b)), which is no vertex of the present type.

**3.2 [PROVED].** Differentiate L_{K(s)}g(s) = 2g(s) along a family of homothetic solutions: L_Kh = 2h−L_{K′}g. So the rate is 0, whatever the family is. A neutral mode is at the border and gives no growth. In addition the curve usually does not exist: for given (γ,cY) the formal solution exists at N, but smoothness across N and a regular center select a set of finite dimension ([Mod] Theorem 2). At flat space no direction of Y is admissible ([Mod] Theorem 1).

**3.3 [PROVED].**
- *Gauge modes have no partner.* Shift, rotations, boosts, and scaling pair to zero with every supported solution. So neither "1 ↔ 1" nor "0 ↔ 2" occurs for symmetries.
- *Physical neutral modes* (∂_εg_ε, δp) have a supported partner at rate 2. This is the excluded edge of "slower than e^{2t}".
- *No mode in (0,2) is forced.* The rule λ ↔ 2−λ relates two spaces and gives no element of either. Flat space has none. For a nonflat vacuum background without one see 4.2 (there the rule is λ ↔ D−2−λ).

**3.4 Why the Killing field cannot be replaced by K [PROVED].** Every vertex has the homothety K. F = dK♭ also satisfies d\*F = 0, because ∇_a∇_bK_c is given by the curvature as for a Killing field. But L_K\*F = 2\*F, so
 (3.1) **d(i_K\*dK♭) = 2\*dK♭.**
The potential ω in (1.2) exists if and only if dK♭ = 0. Then K is orthogonal to hypersurfaces, g is a cone, and in D = 4 it is flat ([Inv] Theorem 2). **So (1.2) with X = K exists exactly in the flat case.** The rate would be 2·0−2 = −2, because [K,K] = 0. A second reason, independent of the first: only fields with c > 1 give growth.
- *Correction of an approximate symmetry.* Take any field X with [K,X] = −cX and L_Xg ≠ 0, and look for a correction h_X+q of the same rate 2c−2 that solves the equations. Under the Fredholm hypothesis the result is a physical mode only if 2c−2 is already in the spectrum. So this procedure creates no mode.

**3.5 No local formula.**
> **Proposition 2 [PROVED given (B)].** *Let D = 4, and let h[g,K] be a symmetric tensor built by a covariant polynomial formula from g, g⁻¹, the volume form, K, curvature, and covariant derivatives. If it solves the linearized equations on every homothetic vacuum vertex, it is not a growing physical mode on Kasner (−1,2,2)/3.*

*Proof.* Split h into parts that are homogeneous under g → μ²g, K fixed. Each part solves the equations. g, g⁻¹, and the volume form have weights 2, −2, 4, and K^a, ∇, and R^a_bcd have weight 0. So each part has L_Kh = wh with w an even integer, and its rate 2−w is even. By 1.4 the growing physical rates of Kasner are 2/3 and 1/3. ∎
- For formulas in g alone, Anderson and Torre ([gr-qc/9404030](https://arxiv.org/abs/gr-qc/9404030), abstract and search extract) prove more: all local generalized symmetries of the vacuum equations are diffeomorphisms and constant scaling. Both are gauge here.
- *Consequence.* A universal construction must be nonlocal: it must solve an equation on the vertex that uses center and N. No candidate is known.
- The rate 2/3 comes from the weight c = 4/3 of X. This number belongs to the solution and is not fixed by K. For the other D = 4 Kasner vertices 2|p₁| tends to 0. So no positive uniform rate can hold over that class.

---

## 4. Does shear on N supply a substitute for the Killing field?

**4.1 What the mode uses, exactly.** One Killing field X with [K,X] = −cX, c > 1 (|X| increases toward O). Two Killing fields are not needed: F(ε,c) has one. Shear on N gives dK♭ ≠ 0. This is the term that destroys the potential in (3.1). It gives no field X, and no number c.

**4.2 Counterexamples in vacuum [PROVED given (B)].** By Theorem 1 a Kasner vertex has no growing mode if c_k ≤ c_i+c_j for all different i, j, k. For k₁ exponents a and k₂ exponents b > a put R = (1−a)/(1−b). Vacuum means k₁k₂(R−1)² = k₁R²+k₂. The largest rate from the algebra is (1−b)(R−2) for k₂ ≥ 2.

| (k₁,k₂) | D | R | a, b | largest algebra rate | first nonsmooth term of N |
|---|---|---|---|---|---|
| (1,2) | 4 | 4 | −1/3, 2/3 | **+2/3** | none |
| (1,3) | 5 | 3 | −1/2, 1/2 | +1/2 | \|x\|³ |
| (2,8) | 11 | 2 | −1/2, 1/4 | 0 | x² log\|x\| |
| (3,7) | 11 | 1.9304 | −0.3583, 0.2964 | **−0.049** | \|x\|^{2.07} |
| (21,28) | 50 | 4/3 | −1/7, 1/7 | **−4/7** | x⁴ log\|x\| |

- The last two are nonflat, homothetic, and vacuum. They have a regular center, a compact P̄/K, a metric that is analytic near P∪N, and unequal exponents, so N has shear. They have **no growing physical mode**, only neutral ones (δp).
- They also have a stretching direction (a < 0). So "in vacuum one direction must stretch at the center" does not force growth either.
- *Consistent with* Demaret–Henneaux–Spindel (D ≥ 11) and Fournodavlos–Rodnianski–Speck [2012.05888](https://arxiv.org/abs/2012.05888) (nonlinear stability, 10 or more space dimensions; search extracts).
- *Older control:* [Tw] Corollary 4 (scalar field, (7,1,1)/9, analytic N, all twist modes decay). There the failure needs matter. Here it occurs in vacuum.
- Kasner vertices are hidden, so this does not refute M4 in high dimension. It refutes the implication "shear + center + vacuum ⇒ growth".

> **Consequence.** *The second half of the M4 target cannot be proved by an argument that is valid in all dimensions and uses only smoothness of the metric across N.* It must use D = 4 (in D = 4, Σc_i = 2 gives c_k−c_i−c_j = −2p_k, positive for the negative exponent), or C^∞ smoothness of the surface N.

**4.3 Smoothness of N.** *Correction to [Cat] Proposition 7:* for 1 < R < 2 an even value of R/(R−1) does not make N smooth. The support function then has a term |c|^{m}log|c|. For R = 4/3 it is ∫₀¹u²√(u²+B²)du, which contains −(B⁴/8)asinh(1/B) [SYMBOLIC]. So N can be smooth only if R > 2 and R is an even integer. The conclusion of [Cat] (only u = 1) does not change.
> **Theorem 3 [PROVED, with [Cat] Proposition 7].** *A nonflat vacuum Kasner solution, D ≥ 4, all p_i < 1, with C^∞ past cone N is (−1,2,2)/3, D = 4.*

*Proof.* Let c_max occur k₁ times, and let r_j = c_j/c_max < 1 for the other k₂ directions. In the plane of one direction of each type, smoothness on the axis of the first requires 1/r_j ∈ {4, 6, …}, so r_j ≤ ¼. Vacuum: Σc_i = Σc_i² = n−1 (n space dimensions), so (k₁+S₁)² = (k₁+k₂−1)(k₁+S₂), S₁ = Σr_j, S₂ = Σr_j². Use S₁² ≤ k₂S₂ and S₁ ≤ k₂/4.
- k₁ = 1: 1+2S₁ ≥ k₂, so k₂ ≤ 2. k₂ = 2 needs equality, so r = ¼, ¼. k₂ = 1 gives r = 0.
- k₁ ≥ 2, k₂ ≥ 2: left−right ≤ k₁(1−k₂/2)−(k₁−1)S₂ < 0. k₂ = 1: left−right = 2k₁r−(k₁−1)r² > 0. k₂ = 0: no solution. ∎ (Enumeration for k₁, k₂ ≤ 6, 1/r ≤ 16: the same single solution.)
- *Meaning.* In this class "C^∞ cone" implies "D = 4 and a growing mode". **This is consistent with a theorem that uses C^∞ smoothness of N, but the class has only one member**, so it is weak evidence. g_j and F(ε,c), c ≠ 0, also have cones of finite smoothness and still have growing modes.

---

## 5. Conclusion

> **Theorem 4 (conditional) [PROVED].** *Let g be a homothetic vacuum vertex in D = 4, smooth on a contractible neighborhood of P∪N, with a Killing field X, [K,X] = −cX, c > 1. Then (1.2) is a smooth linearized vacuum solution with growth rate 2c−2 > 0. If X spans the Killing fields, it is gauge only if the 3-metric γ of the reduction has a Killing field Y with Y𝓔 = i𝓔² (up to a real factor).*

*Proof.* The formula is 1.5 (the reduced equations are invariant under SL(2,ℝ); spacetime form checked numerically). ω and W exist and are smooth on a contractible set. ω can be taken homogeneous, since its weight 2−2c is not 0. W is homogeneous up to dχ, which is gauge. If h = L_Yg, then L_{[X,Y]}g = 0, so [X,Y] = aX. Y has weight ≠ 0 after subtraction of a Killing field, so a = 0. Y acts on the reduced data (γ,𝓔) and gives δγ = 0, δ𝓔 ∝ i𝓔²; an additive constant is excluded by the weights. ∎
- For F(ε,c), c ≠ 0 (one Killing field), and for g_ε, the mode is physical ([Fam] 4.1).

**5.1 Uniform theorem: not obtained. First failing line:**
> *"A nonflat smooth homothetic vertex has a field X with L_Xg = 0 and [K,X] = −cX, c > 1."*

This is the open statement of [Hid] Section 6, item 3. If it is true, Theorem 4 gives a growing solution for every homothetic vertex. No tool used here makes progress on it. K is the only field that every vertex has, and it fails by (3.1).

**5.2 Status of the routes.** (a), (b), (c), (d), (e): refuted as universal sources. The Kasner mode: special to a Killing field with c > 1. Shear on N as a substitute: refuted in vacuum for high D, open in D = 4.
**5.3 Plain statement for task 4.** The only modes that every vertex has are the four shifts of O with rate 1. They move the singular point and are not an instability.

**5.4 One line. Does not close M4. Removes no assumed lemma and weakens none.** It sharpens the target: the second half needs D = 4 or C^∞ smoothness of N as a hypothesis that the proof uses.

**5.5 Use for later runs.** (i) Test each proposed proof on the D = 50 example: the line that fails there must use D = 4 or smoothness of N. (ii) Do not search for formulas in g and K. (iii) A useful D = 4 question: does a mode exist with the twisting K coupled to the interior, by a nonlocal equation? No candidate equation is known.

---

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 6.1 Signs and factor in (1.2) | a wrong relative sign gives no solution | two backgrounds with twist, one not homothetic; the wrong sign fails with residual 16.3, 5.3, and 0.42 |
| 6.2 Theorem 1: (B) for D > 4, and step 2 to 4 (first-order change of the algebra) | a missed growing mode would invalidate 0.3, 0.5, and 0.7 | D = 4: the count agrees with [Cat] and with the list of [Tw] Theorem 3. D = 11: agrees with the cited nonlinear stability theorem. The D = 50 case rests on the proof only. (T) needs scale × frequency → 0 on N: t^{1−p_max} |
| 6.3 Smoothness exponents of N | [Cat] Proposition 7 was wrong at even values for R < 2 | closed form with the logarithm (`checks.py` 3c); Theorem 3 by hand and by enumeration |

Smaller risk: Theorem 1 uses "∂^αh gauge" with a smooth V on the same neighborhood; closure of gauge solutions as in [Hid] 2.3 (not written there either).

## 7. Prior work (short search)
- **Known before:** the Ehlers mode and its rate ([Rep] through [Tw]; homothetic case also with twist); Bianchi II instability of Kasner (Belinskii–Khalatnikov–Lifshitz); p_i+p_j−p_k < 1 as stability condition (Demaret–Henneaux–Spindel; [2012.05888](https://arxiv.org/abs/2012.05888)); spacetime form of the Ehlers group (Mars, [gr-qc/0101020](https://arxiv.org/abs/gr-qc/0101020), not opened; (1.2) is probably contained there); generalized symmetries ([gr-qc/9302033](https://arxiv.org/abs/gr-qc/9302033), [gr-qc/9404030](https://arxiv.org/abs/gr-qc/9404030)).
- *Searched:* three web searches; GitHub repositories, two queries, no results; Zenodo, one query answered (one related title, on rigidity of discretely self-similar solutions, not opened), one refused with code 429 also after 60 s. No instability remark of Rodnianski–Shlapentokh-Rothman was found; their papers were not opened. Not found: (2.1), Theorem 3, Proposition 2. The search is short. **No claim of novelty.**

## 8. Files (`kasner_mode/`, run inside with `../.venv/bin/python`)
`checks.py` (1.1, 2.1, 4.2, 4.3; `checks.log`), `ehlers.py` ((1.2), (3.1); `ehlers.log`).

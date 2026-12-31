# The family F(ε,c) with c not small: regularity, visibility, stability (2026-12-30)

One author (AI), no second reader. Scripts and logs: `family/`. [Cat] = EXACT_CATALOGUE.md, [Dir] = DIRECTION.md, [Red] = FULL_WCC_REDUCTION.md, [VV] = VACUUM_VERTEX.md.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC** (exact computation); **INTERVAL** (directed rounding); **BOUNDED** (grid values plus derivative bounds from Fourier coefficients, ordinary floating point); **NUMERICAL**; **CONDITIONAL**; **OPEN**.
WLOG ε ≥ 0, c ≥ 0. F = r+εS, D = r²+S², M = diag(ε+c, ε−c), S = xᵀMx, J = rotation by 90°, c′ = c√(1+ε²).

## 0. Table and verdict

Threshold: **c\*(ε) = ε/√(1+ε²) for ε ≥ ½, (ε²+¼)/√(1+ε²) for ε ≤ ½.** c\*(1) = 0.7071, c\*(2) = 0.8944, c\*(5) = 0.9806.

| (ε,c) | (2, 0.5) | (2, 1) | (5, 1) | (5, 3) |
|---|---|---|---|---|
| position | c < c\* | c > c\* | c > c\* | c > c\* |
| center curve | analytic (SYMBOLIC) | locally analytic, but on closed timelike curves | same | same |
| past cone N | exists; **not C^∞**: C^{3,0.44} at one pole, C^{3,1} at the other (exponent PROVED, coefficient NUMERICAL) | **none** (PROVED) | **none** | **none** |
| metric across N | analytic | – | – | – |
| vertex is an isolated point | no: one point of a spacelike line of vertices | no vertex | no vertex | no vertex |
| sections of N outer trapped | OPEN: none found, none excluded | – | – | – |
| closed trapped sphere enclosing O | **found** (BOUNDED; explicit sphere checked by a second code) | not meaningful | not meaningful | not meaningful |
| regular future cone H | none in the region before the Cauchy horizon (2.4) | none | none | none |
| closed timelike curve | only behind the Cauchy horizon (one: INTERVAL) | one INTERVAL-checked, hence **through every point** (PROVED) | same | same |
| largest smooth growth rate | **2/3** (lower bound PROVED; value: 4.3, 4.4) | not defined | not defined | not defined |
| mode physical | yes (PROVED) | – | – | – |
| **verdict** | **hidden, unstable, N not smooth** | **not a vertex** | **not a vertex** | **not a vertex** |

**Verdict for the family.** No member with c ≠ 0 is a counterexample to censorship, and none is a smooth naked vertex.
- 0 < c < c\*: a vertex exists, its past cone has finite regularity, tubes just outside are trapped (PROVED for all such c), closed trapped spheres were found at the values in 3.3, and a smooth mode grows.
- c > c\*: the "center" has no past cone. Where one closed timelike curve exists, every point lies on one.

**Plain meaning.** For small distortion the singular point is hidden, as before. Above an exact distortion threshold the solution contains time loops everywhere, so it describes no collapse from ordinary initial data.
**Implication:** the last undecided entry of [Cat] gives no visible example. **Verdict: good for censorship (one candidate class removed), neutral for a proof.**

---

## 1. The family, checked again [SYMBOLIC], `verify.py`
Exact polynomial arithmetic with ε, c symbolic, written without the older scripts.
1. All ten Ricci components are 0 identically in (r,x,y,ε,c). L_Kg = 2g. ∂_σ is a Killing field. |Riem|² = 192 Re[(1+iε)²/(r+iS)⁶] at four rational points, including (2,1) and (5,3).
2. *Singular set.* det g = −D²/4. For ε > c, D = 0 only on the line ℓ = {r = x = y = 0} × ℝ_σ. Elsewhere all coefficients are rational with denominator D, so the metric is **analytic to all orders**.
3. *Center: correction.* {x = y = 0} is totally geodesic, with metric dσdr+dσ²/r, the same for all ε, c. **The curve x = y = σ = 0 named in [Cat] 2.3 is null** (it is a pole generator of N). Timelike orbits of K are σ = −αr², 0 < α < ½. The symmetric one is σ = −r²/4. Poles of N: σ = 0 and σ = −r²/2.
4. *Point or line.* K contracts σ, so one vertex O = (0,0,0;σ₀) is selected. For c < c\* the points of ℓ have different past sets, translates in σ, and none contains another. So ℓ is a line of ideal points of spacelike type, as for Kasner. The statement "every point of this line has the same past cone" in [Cat] Section 1 is true only up to isometry.

## 2. Causal structure

### 2.1 Reduction
Outside F = 0: g = λ(dσ+A)²+λ⁻¹γ, λ = F/D, with
 (2.1) **γ = F|dx|² − ¼(dr+W)², W = J∇S·dx.**
Where F > 0, a curve lifts to a future timelike curve if and only if dr+W·dx < −2√F|dx|. The area of a tube (curve) × (unit of σ) is the γ-length of the curve.

### 2.2 Theorem 1 [PROVED; algebra SYMBOLIC, `cone_algebra.py`]
> *The hypersurface r = xᵀAx is null if and only if (A+JM)ᵀ(A+JM) = A+εM. The solutions are A = a·1+bσ₃+(d′−c)σ₁, a = (1+k)/2, b+id′ = c(ε−i)/(k−2iε), where*
>  (2.2) **(1−k²)(k²+4ε²) = 4c²(1+ε²).**
> *A real solution exists iff c ≤ c\*(ε). On the branch from k = 1 at c = 0: u₊ (k > 0) contains the generators of N with p_σ = 0, and u₋ (−k) is a second null hypersurface 𝓗.*

At c = 0: u₊ = |x|², u₋ = 0. For (2,0.5), k = 0.83702.

### 2.3 Theorem 2: no past cone for c > c\* [PROVED]
Along a curve parametrized with speed e > 0, the extremal causal motion is r′ = −W·x′−Fe−|x′|²/e. This gives a causal lift for either sign of F. For e = 1 and x = e^{−s/2}y,
 (2.3) r(T) = e^{−T}(r(0) − Q[y]), Q = ∫|y′+εJy|²+¼|y|²+c yᵀ(εσ₃−σ₁)y (y = 0 at both ends).
The Fourier symbol has lowest eigenvalue ω²+ε²+¼−√(4ε²ω²+c′²). It is positive for all ω iff c < c\*, and negative for some ω iff c > c\* (`lq_form.py`: for ε = 2 the sign changes between c = 0.89 and 0.90).
> *(i) If c > c\*, the generators with p_σ = 0 have conjugate points at all scales down to O. Each generator of a past cone, except the poles, approaches this set toward O. So O has no regular past cone.*
> *(ii) If c > c\*, a future causal path leads from (r₀,0) to (R,0) for arbitrarily large R (modulo σ), since Q takes arbitrarily negative values.*
> *(iii) If in addition one closed timelike curve exists, every point lies on one.*

*Proof of (iii).* By (ii) each point can be joined to the loop and back, modulo σ: go to x = 0, climb to large R, and descend at finite cost. Near a closed timelike curve there are timelike arcs with any small σ-shift of either sign. Repeat them to cancel the total shift. ∎
- So no ball of initial data has a development that reaches O. **The local model of a vertex fails completely.**

**Certificates [INTERVAL], `ctc_loop.py`.** x = cos θ, y = −q sin θ, r of order 2, σ of order 4 in θ, rational coefficients, g(T,T) < 0 and dr+W < 0 on the whole loop. Verified: (5,3), (5,1), (2,1), (3,2), (2,1.9), (1,0.8), and (2,0.5). Coefficients in `ctc_loop.json`. For (2,0.5) this does not contradict Section 3: the loop is behind 𝓗.
- Existence of a loop for *every* c > c\* was not proved. (i) and (ii) hold for all.

### 2.4 The surface 𝓗 for 0 < c < c\*
1. The hypersurfaces r = s+xᵀAx, with A between A₋ and A₊, are spacelike (the condition in Theorem 1 with < is convex). They foliate r > u₋. So r > u₋ has no closed causal curve. 𝓗 = {r = u₋} is its null boundary.
2. Generators of 𝓗 satisfy x′ = −(A₋+JM)x toward the future, with tr(A₋+JM) = 1−k > 0. **They run into O.** So 𝓗 is not a future cone of O. For c = 0 they are closed circles, as in [Cat].
3. No regular future cone H starts at O before 𝓗. The coefficient b of HORIZON_LOSS.md does not apply. That r > u₋ is globally hyperbolic was not proved.

## 3. Cone and trapping for 0 < c < c\*

### 3.1 Regularity of N
All generators traced at (2,0.5), 48 for each pole, reach the pole, and N is a single-valued graph there (NUMERICAL). A separate global test for crossings was not made. The metric is analytic at N. The surface N is not smooth at its poles.
> **Proposition 3 [exponent PROVED for ε > ½].** *At the pole σ = −r²/2 the linearized generators scale as r^ν with Re ν = −(1∓k)/2. The first term of N that is not a polynomial has size |X|^{4/(2−k)}, X = x/√r, unless its coefficient is zero.*

*Proof.* The linear system for (x, p/(p_σr)) has matrix ((JM, −½),(2M(M−ε), −1+MJ)), with these eigenvalues (checked numerically). The two rates of X are 1−k/2 and 1+k/2, and N is a union of K-orbits. ∎

| (ε,c) | (2,0) | (2,0.1) | (2,0.5) | (5,0.5) |
|---|---|---|---|---|
| 4/(2−k) | 4: analytic | 3.977 | 3.439 | 3.513 |

- *Coefficient [NUMERICAL, `npole.py`]:* the residual of polynomial fits of degree 4 to 10, divided by |X|⁴, falls to 10⁻¹² for c = 0. For (2,0.5) it grows like a negative power toward the pole. For (2,0.1) it stays near 10⁻². So the coefficient is not zero.
- At the pole σ = 0 (repeated principal null direction, zero mean shear) the exponent is 4, but the quartic term is not a polynomial for c ≠ 0 (residual 6·10⁻⁶|X|⁴ at (2,0.5)). N is C^{3,1} there.
- **So F(ε,c), 0 < c < c\*, does not satisfy "smooth past cone" if this means C^∞.** Only c = 0 does. For k < 2/3 N is only C^{2,·}.

### 3.2 Shear and expansion on N
Mean of ½|σ_P|² over log scales [PROVED from the exponents, ε > ½]: 0 at the pole σ = 0; **(1−k²)/4** at the pole σ = −r²/2; **(5+4k)/(6+4k)²** at the equator. At c = 0 this gives 0, 0, 9/100, as in [Cat]. All are ≤ ¼, as [Dir] requires.
*Outgoing expansion.* For (2,0) my code finds a section with θ_L ≥ 0.70 ([Cat]: 0.676). For (2,0.5) the best section found (12 parameters, one half of N) still has min θ_L ≈ −0.3. **Undecided:** no outer trapped section, and no section with θ_L > 0. No balance law was computed.

### 3.3 Trapped surfaces outside N
> **Proposition 4 [PROVED, all 0 < c < c\*].** *Every tube (closed curve) × ℝ_σ in 𝓗 has outgoing expansion −(1−k) < 0 at each point, in the parameter of 2.4. So tubes just outside N, close to 𝓗, are outer trapped.*

*Proof.* On 𝓗, γ restricts to the square of the one-form Cx×dx, C = A₋+JM, and L_{−Cx}(Cx×dx) = −(tr C)(Cx×dx). ∎

**Closing the tube.** In the slice r = 1+xᵀAx take surfaces cos α (σ−h(x)) + sin α (xᵀQx)² = const, α from 0 (upper disc) over π/2 (tube) to π (lower disc). If α changes slowly in log|x|, the additional terms tend to 0. So a closed trapped sphere exists if both null expansions are negative for all α in the scale-invariant region and on the two discs for all |x|. It encloses the bounded set (past of O) ∩ (slice).

| (ε,c) | result | level |
|---|---|---|
| (2, 0.5), (2, 0.6708), (5, 0.5393) | both expansions negative on the whole compact parameter set, with positive lower margins | **BOUNDED**, `certify_trap.py` |
| (2, 0.5), (2, 0.6708) | one explicit closed sphere: both expansions negative at all 60×240 + cap points, by finite differences of the embedding | NUMERICAL, second code `sphere.py` |
| ε = 5: c = 0.245, 0.392, 0.539, 0.686, 0.785, 0.883, 0.941 (= 0.96 c\*) | both negative on grids of 161×180 and 100×180 points; margins 0.80 down to 0.015 (relative) | NUMERICAL, `chain_A.log` |
| ε = 2: c = 0.501, 0.671, 0.760, 0.823 (= 0.92 c\*) | same; margins 0.39 down to 0.013 | NUMERICAL, `chain_B.log` |
| ε = 1: c = 0.396, 0.530 | same; margins 0.40, 0.12 | NUMERICAL |
| ε = 2, c = 0.868 (= 0.97 c\*) | search failed on the fine grid | – |

- *Error found and corrected:* the first version of `trap.py` used wrong null normals where dσ−dh is not spacelike. The comparison with `sphere.py` exposed it. All its results were deleted from use (`trap_scan_WRONG_NORMALS.json`). The two codes now agree at the compared points up to normalization.
- Very near c\* the search is less successful. Tubes stay outer trapped there. Failure of the search is not evidence of absence.
- **Hidden:** by [Red] Proposition 3.2 a trapped sphere hides O in any asymptotically flat completion. So the question of gluing a visible exterior does not arise.

## 4. Stability for c < c\*

### 4.1 The mode S → S+δ is physical for all ε ≠ c [PROVED + SYMBOLIC]
r+iS is a curvature scalar (from (r+iS)⁻⁶ on the background branch). D·g⁻¹(dS,dS) = |∇S|² =: P₁ and ½D·g⁻¹(dS,dP₁) =: P₂ are scalars. On F(ε,c)
 (4.1) P₂ − 4εP₁ + 8(ε²−c²)S = 0 identically,
and on the solution with S+δ the left side is 8(ε²−c²)δ. The first variation of a scalar that vanishes on the background is gauge invariant. It is not 0. So the mode with growth 2/3 is not gauge and not a symmetry, also for large c. **N ≥ 1.**

### 4.2 Reduced system
F(ε,c) is the inversion of a plane wave with amplitude c′, with the same γ. So perturbations that keep ∂_σ correspond to perturbations of the plane wave that keep its field X = boost + rotation. With the parallel null vector ℓ of the plane wave, Φ = δC(ℓ,m,ℓ,m) is gauge invariant and satisfies the scalar wave equation. Write Φ = e^{wζ}f, w = 2∓2iε, v = r−2cxy:
 (4.2) −4[(w+1)+v∂_v+εJx·∂_x]f_v − 4h f_vv + Δf = 0, h = c(ε(x²−y²)−2xy).
If f has degree n in x, the growth rate is **−(Re n+4)/3**.

### 4.3 Spectrum with Killing field
1. **New exact growing mode [SYMBOLIC at three exact pairs (ε,k)]:** f = (r−u₋)^{q}, Re q = (k−5)/2, solves (4.2) (`mode_exact.py`). It is smooth on r > u₋, so on P and across N. **Growth (1−k)/3**, positive for each 0 < c < c\*, zero at c = 0. For (2,0.5): 0.0543.
2. *Discretization [NUMERICAL, `spectrum.py`]*, polynomials of degree 18 and 24:

| (ε,c) | lowest Re n, degree 18 | degree 24 | k−5 | largest growth with Φ ≠ 0 |
|---|---|---|---|---|
| (2,0.5) | −4.1630, −3.3256 | −4.1630, −3.3259 | −4.16298 | 0.0543 |
| (2,0.7) | −4.3642, −3.7177 | −4.3653, −3.7280 | −4.36555 | 0.122 |
| (5,0.5) | −4.1386, −3.2771 | −4.1387, −3.2773 | −4.13866 | 0.046 |
| (5,0.8) | −4.4161, −3.8135 | −4.4191, −3.8317 | −4.41980 | 0.140 |
| (1,0.5) | −4.2503, −3.4973 | −4.2506, −3.5008 | −4.25063 | 0.084 |

 For ε > ½ the values fit Re n = k−5+jk. So growth is (1−k(1+j))/3 < 1/3, and more modes grow when k < ½.
3. *Φ = 0:* these come from a change of X or of the inversion, or from pp-wave perturbations. They are the modes S → S+(harmonic polynomial), growth (2−n)/3. Only n = 0 grows and is physical for ε ≠ c [PROVED, OUTLINE; completeness not written in full].
4. **So the largest rate in this class is 2/3.** For (2,0.5) at least three real physical modes grow: one with 2/3, and one complex pair with 0.0543.

### 4.4 Modes that break the Killing field [CONDITIONAL]
> *Assume that growth rates of smooth perturbations are bounded above. Then each mode that depends on σ, modulo gauge, has growth ≤ 2/3 − 4/3 = −2/3.*

*Proof.* [K,∂_σ] = −(4/3)∂_σ. So if h has growth g, ∂_σh is a mode of growth g+4/3. By the assumption ∂_σ^{j+1}h is pure gauge for some j. If ∂_σh = L_Yg, replace h by h−L_Zg with ∂_σZ = Y. So the last nontrivial ∂_σ^jh keeps the Killing field, and g+4j/3 ≤ 2/3. ∎
They were not computed numerically.

### 4.5 Decision
(2,0.5): **N ≥ 3, unstable.** (2,1), (5,1), (5,3): no past cone and no initial value problem, so the count is not defined.

## 5. Corrections to [Cat]
1. 2.3: the center is σ = −r²/4, not σ = 0 (Section 1).
2. 0.9, "open": answered as in Section 0. "None for ε = 5, c ≠ 0" was a failure of the search.
3. Table, row F(ε,c), smoothness of N: N has finite regularity for c ≠ 0, also for small c. The openness argument for θ_L > 0 needs only C², which holds.
4. 0.5: the mode 2/3 is now physical for all |ε| ≠ |c|, and it is not the only growing mode.

## 6. Prior work
Three web searches on 30 December 2026 (algebraically special homothetic vacuum; inversion of plane waves with boost-rotation; self-similar vacuum vertices). No source for F(ε,c), c ≠ 0, or for c\*. Related: [gr-qc/0010026](https://arxiv.org/abs/gr-qc/0010026) (twisting type N with one Killing and one homothetic field), [2205.11715](https://arxiv.org/abs/2205.11715), a [Massey thesis](https://mro.massey.ac.nz/bitstreams/366c9dff-f4cf-4bb5-bed0-72e4f811a670/download) on homotheties in algebraically special spaces; seen as search extracts, not opened. That plane waves have no spacelike Cauchy surface is classical. In github.com/SRestia/strong-cosmic-censorship only the file list was read; a code search failed. Hexagon, Physics Commons, Zenodo: only through one web query. **No claim of novelty.**

## 7. Not done, and points for a second reader
1. Theorem 2 (i): the statement that all non-polar generators approach p_σ = 0 toward O is a scaling argument.
2. BOUNDED is not INTERVAL. The trapping certificate has no directed rounding.
3. Outer trapped sections of N at c ≠ 0, the balance law, and a proof of closed trapped spheres for every c < c\*.
4. Reconstruction of the metric from Φ (standard Hertz potential, same form with exponent q+4) was not written out.
5. Members with ε < ½ and c near c\*: only the threshold, the exponent, and the runs named here.

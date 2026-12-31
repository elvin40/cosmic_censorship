# Twist (cross-polarized) perturbations at vacuum vertices: what drives them, and what does not (2026-12-30)

One author (AI), no second reader. Script and log: `twist/check.py`, `twist/check.log`.
Labels: **PROVED** (argument here, not refereed); **CITED** (statement read at the source, proof not checked); **CONDITIONAL**; **FORMAL**; **NUMERICAL** (published); **OPEN**.
[VV] = VACUUM_VERTEX.md, [Mod] = MODES.md, [LD] = LOCAL_DENSITY.md, [Bk] = SCC_BACKWARD.md.
[Rep] = github.com/SRestia/strong-cosmic-censorship, commit cde2be3, folder `Claude/work/OP56-025-跨模型接力-20261230/R2/`, files 辰4, 辰6, 辰7, 辰10, 辰12, 丑8, 申2.

## 0. Results

**Rate.** O is approached as the scale s → 0. A perturbation h has rate κ if its size relative to g is s^{−κ}. It grows if κ > 0. The time shift has rate 1.

| no. | statement | label |
|---|---|---|
| 0.1 | **The proposed mechanism is false.** Shear on the past cone does not force a growing twist mode. The Einstein–scalar Kasner solution (7,1,1)/9 has a real-analytic past cone. On its circle of invariant generators the shear has the same size, ½\|σ_P\|² = 9/100, as on that circle in vacuum Kasner (−1,2,2)/3. The linear twist equation has the same form. All its physical twist modes **decay** (rate ≤ −2/9). In vacuum the rate is +2/3 | PROVED (Section 3) |
| 0.2 | All smooth twist modes of all Kasner vertices are polynomials in the comoving coordinates. The largest physical rate is −2 min p_i. So growth holds exactly if some p_i < 0 | PROVED (3.2) |
| 0.3 | The linear twist equation is □W = \|∇log λ\|²W, λ = \|X\|². Amplification needs a region where ∇λ is timelike. This is a product of an ingoing and an outgoing rate, not the shear flux of the cone | PROVED (Section 1). Equations also in [Rep] 辰6 |
| 0.4 | **Target theorem in class (b).** A homothetic or discretely self-similar polarized vacuum solution with two commuting spacelike translation symmetries and smooth past cone is Kasner. If it is not flat, it has a smooth twist mode that is not a symmetry, with rate ≥ 2 × (mean of \|σ_P\|² on almost every generator) | PROVED (Section 4) |
| 0.5 | One hypersurface-orthogonal Killing field X with \|X\|² ~ s^w: the infinitesimal Ehlers transformation gives a smooth mode with rate exactly −w. For a rotation, w = 2, so this mode decays | PROVED (2.1). Homothetic case already in [Rep] 辰4 |
| 0.6 | Without symmetry, no equation on the cone determines the twist: it is free data on N. Every rate is possible on N. This is the first failing line for class (c) | PROVED (Section 5) |
| 0.7 | On a polarized background both signs of a twist perturbation give isometric solutions. So the linear change of the time of loss is zero, and (E) of [LD] reduces there to a rate > ς/2 and **one** sign | PROVED (6.1) |
| 0.8 | A growing twist mode does not remove the vertex in general: Kasner → Bianchi II → another Kasner vertex | PROVED (6.2) |
| 0.9 | "Every smooth nonflat self-similar vacuum vertex has a growing twist mode" | **OPEN.** True in all known vacuum examples, all of them hidden |

**Plain meaning.** We wanted to show that wave distortion on the light cone always feeds a perturbation of the second polarization. That is not so. With a scalar field present, the same distortion occurs and the perturbation dies out. In vacuum it grows in every known example, but the reason is a constraint of the vacuum equations in 3+1 dimensions (one direction must stretch), not the distortion on the cone.

**Implication:** the twist route cannot be closed with the shear flux and the blueshift. A proof must use the vacuum constraint, in dimension 3+1, together with visibility. **Verdict: bad for the proposed proof, neutral for the conjecture.** The target theorem is not refuted in vacuum.

---

## 1. The linear twist equation

Let X be a hypersurface-orthogonal Killing field, λ = |X|² > 0, g = λdx² + q. A cross-polarized perturbation is h = 2λ dx·A, with A a 1-form on the orbit space. Assume Ric(X,·) = 0. This holds in vacuum. It also holds for a scalar field with Xφ = 0, and then the scalar field does not couple to h at first order. (It fails for a sigma model if X acts on the target.) Put λ^{−2}*dω := dA, * in the metric λq. Then [PROVED; identities checked by the script; also [Rep] 辰6 (1.1)–(1.3) and 辰7 Proposition 1]:

 (1.1) □_g log λ = 0,
 (1.2) ∇·(λ^{−2}∇ω) = 0, the Ernst equation linearized at zero twist,
 (1.3) ω = λ²v: **∇·(λ²∇v) = 0**, with no zero-order term,
 (1.4) ω = λW: **□_g W = V W, V = |∇log λ|²**. W is the size of the twist in an orthonormal frame of the target.

- For a rotation X, v is a free wave on the smooth 8-dimensional metric q + λdΩ₅. Regularity on the axis means that v is smooth.
- *Rates.* If λ ~ s^w and ω ~ s^α, then κ = w − α. If v ~ s^{−d}, then κ = d − w. For a rotation w = 2, so **growth means that the free wave v has a smooth mode with d > 2**.

**1.1 What amplifies [PROVED].** With signature (−+++), V > 0 is a restoring term and V < 0 is an amplifying term. For X tangent to a sphere S, x̂ = X/|X|, g(L,L̲) = −2:
 (1.5) V = −4χ(x̂,x̂)χ̲(x̂,x̂) + |∇̸log λ|².
So V < 0 requires that the length of the orbits of X changes with the same sign in both null directions. The shear enters as a *product* of the two families and together with the expansions. The flux ∫|χ̂|² on the past cone does not appear in (1.4).
- *Kasner (−1,2,2)/3, rotation about x₁:* V = 4t^{−4/3}/ρ² − 16/(9t²). It is negative for ρ > (3/2)t^{1/3}. The cone is at ρ = 3t^{1/3} on the equator.
- *Spherical backgrounds:* V = 4(1−2m/r+cot²θ)/r² > 0 where no sphere is trapped. So a visible spherical vertex has no amplifying region at all.
- V < 0 somewhere is not sufficient for growth (Section 3).

**1.2 An energy argument does not decide [PROVED, short].** With a homothety K, the current T(K,·)+3v∇v of the 8-dimensional wave is conserved. Where K is spacelike its energy is not definite. This suggests an argument of the type used for ergoregions, which would give d ≥ 3, κ ≥ 1. It fails: in Kasner K is spacelike near the cone and the largest d is 8/3. The reason is that the flux through N is also not definite there.

## 2. The explicit mode

**Proposition 1 [PROVED].** *Let P be contractible and Φ a homothety, Φ\*g = μ²g, with Φ_\*X parallel to X and λ∘Φ = μ^wλ. Then v = 1, that is ω = λ², dA = 2\*d log λ, gives a smooth solution h of the linearized equations on P∪N with rate −w. It is pure gauge if and only if g has a Killing field Z such that X+εZ has twist potential ελ²+const+O(ε²).*

*Proof.* (1.3) holds for constants. dA is closed by (1.1), and P is contractible, so A exists and is smooth. In the metric λq the operator * from 1-forms to 2-forms has weight (2+w)/2. So Φ\*A = μ^{(2+w)/2}A+dχ, and the term 2λdx·dχ = L_{χX}g is gauge. A cutoff on a fundamental domain removes χ. X has weight (w−2)/2, so λdx·A has weight w+(2−w)/2+(2+w)/2 = 2+w. Gauge: if h = L_Yg, then L_{[X,Y]}g = L_Xh = 0, so Z = [Y,X] is Killing. X as a Killing field of g+εL_Yg corresponds to X+εZ in g (up to the sign of Z). Conversely, if such a Z exists, the twist potential of h is produced by a change of the Killing field, and equal ω, λ, and q determine h up to L_{χX}g. ∎

- *Check:* X = ∂₁ in Kasner has w = 2p₁. This is the mode of [VV] 3.4, rate −2p₁. **So the growing mode of [VV] is the infinitesimal Ehlers transformation.** [Rep] 辰4 found this first (homothetic case, also with twist).
- *Check:* X = ∂_φ in Schwarzschild. The linearized Ricci tensor is 0 (symbolic). The 2-form dA is finite on the axis.
- **A rotation always has w = 2, since its orbits are closed. So this mode has rate −2 and never helps.** Growth in the axisymmetric class needs a nonconstant v.
- *Translations:* growth exactly if |X|² increases toward O. [VV] did not determine this sign in general, and it is not determined here.

**More vacuum examples [CITED: [Rep] 辰7 Theorem 2, 丑8, 丑10].** With commuting ∂_z and ∂_φ and a regular axis there is a sequence of homothetic vacuum metrics, ψ = k log(T+√(T²−r²)), k² = (2n−1)/(4n), that extend smoothly through the equator of the past cone. n = 1, k = −½ is Kasner. For n ≥ 2 the cone has only finite regularity at the poles, by their own correction. For k < 0 the Ehlers mode of ∂_z has rate 2|k|/(1+|k|) ≥ 2/3. All are hidden. I did not verify this family.

## 3. The shear of the cone does not force growth

### 3.1 The test backgrounds
g = −dt²+Σt^{2p_i}dx_i², Σp_i = 1, φ = k' log t, Σp_i² ≤ 1, all p_i < 1. For Σp_i² < 1 this is an Einstein–scalar solution. It is homothetic, with φ shifted by a constant. The past cone of x = 0, t → 0 is as in [VV] 3.2.

**Proposition 2 [PROVED].** *For (7,1,1)/9 the past cone N is real-analytic with spherical sections.*
*Proof.* As in [VV] 3.2, N is the boundary of the convex body with support function E(c) = ∫₀^t s^{−7/9}(c₁²+s^{4/3}|c_⊥|²)^{1/2}ds. For c₁ ≠ 0 put s = σ⁹: the integrand is analytic, so E is analytic there, and it is strictly convex transversally. Near c₁ = 0 take |c_⊥| = 1, c₁ = b³. Then x₁ = b[C₀ − b²·analytic(b²,t^{−1/9})] and |x_⊥| is an analytic even function of b. So |x_⊥| is an analytic function of x₁² near the equator. ∎ (Numerically |x_⊥| = R₀ − 0.000995·x₁⁴ + … at t = 1.)

*Shear.* For p = (a,b,b), the generators with c₁ = 0 form a circle that is invariant under the homothety. On it the principal displacement rates per unit of τ are (1+b−a)/(1+b) and 1/(1+b). So

| p | 1−Σp_i² | m on the circle | ½\|σ_P\|² there | largest physical twist rate |
|---|---|---|---|---|
| (−1,2,2)/3 | 0 (vacuum) | 9/10 | **9/100** | **+2/3** |
| (7,1,1)/9 | 10/27 | 3/5 | **9/100** | **−2/9** |
| (0.3,0.35,0.35) | 0.665 | 0.759 | 0.00034 | −0.6 |

- In the second row the other generators move toward the two poles, where the shear tends to 0. In the third row almost all generators approach the circle, so the long-time mean of |σ_P|² is positive on almost every generator. That cone has finite regularity: the first nonsmooth term of the support function is |c_⊥|¹⁴log|c_⊥| [FORMAL: coefficient not computed].

### 3.2 All smooth twist modes of Kasner vertices
**Theorem 3 [PROVED].** *Let p be as in 3.1 with all p_i ≠ 0. Consider X = ∂₁ (other axes by relabeling), or X = rotation about x₁ if p₂ = p₃. Every twist solution that is smooth on P∪N and is multiplied by a factor under one homothety (complex factors allowed) has a potential that is a polynomial in the comoving coordinates, with coefficients that depend on t. The rates are real:*
- *X = ∂₁, β ∈ ℕ²: κ = −2p₁−Σβ_j(1−p_j), or κ = 2p₁−Σβ_j(1−p_j). In the second family β = 0 and |β| = 1 are gauge.*
- *Rotation: κ = −2p₁−i(1−p₁)−2j(1−p₂), or κ = −2−i(1−p₁)−2j(1−p₂).*

*So the largest physical rate over all these X is −2 min p_i.*

*Proof.* For X = ∂₁, (1.2) reads ω_tt+((1−4p₁)/t)ω_t = Σ_{j=2,3}t^{−2p_j}∂_j²ω. It commutes with ∂₂, ∂₃. Let Q_t be the section of the past in the (x₂,x₃) space. Its boundary is null for the quotient metric. Put E_u(t) = ∫_{Q_t}(u_t²+Σt^{−2p_j}u_j²). The flux through the boundary gives dE_u/dt ≥ −(M/t)E_u, so E_u(t) ≤ E_u(1)t^{−M} for t < 1, with M fixed. If ω has weight α (real part), u = ∂^βω has weight α−Σβ_j(1−p_j), and on the sequence t = μⁿ, E_u(t) = t^{2α−2Σβ_j(1−p_j)−2+(1−p₂)+(1−p₃)}E_u(1). For |β| large this exceeds the bound unless E_u(1) = 0. So all derivatives of high order are constant, and ω is a polynomial in x₂, x₃. The coefficient c(t) of a term of highest degree solves the equation without x, so c = 1 or t^{4p₁}, and weights are real. Then use κ = 2p₁−α. For |β| = 0, 1 in the second family, ω = const has h = gauge, and ω = x₂ is the twist of X+ε∂₃ (a linear change of coordinates). For |β| ≥ 2 the largest values are −2p₃, −2p₂ (β = (2,0), (0,2)) and p₁−1 < 0.
For the rotation use (1.3): v_tt+((1+4p₂)/t)v_t = t^{−2p₂}Δ₆v+t^{−2p₁}∂₁²v on ℝ⁷. It commutes with all seven translations. The same argument gives polynomials with highest coefficients 1 or t^{−4p₂}, and κ = d−2 with p₁+2p₂ = 1. ∎

**Corollary 4 [PROVED].** *The following is false for the system Einstein–scalar field: "a homothetic solution with analytic regular past cone, regular interior, and nonzero shear on N in every period has a growing twist mode". So no proof of twist growth can use only: the linear twist equation, □log λ = 0, the Raychaudhuri inequality, the shear on N, and regularity.* The bound "blueshift ≥ ½ shear flux" holds in both examples.

- *Full perturbations.* Beyer–Oliynyk–Zheng ([2502.09210](https://arxiv.org/abs/2502.09210), abstract) prove nonlinear stability, also localized in balls, of the entire subcritical family of Kasner–scalar solutions. All exponents above are subcritical (max(p_i+p_j−p_k) = 7/9 < 1). So the absence of growth is not limited to the twist sector [CITED; the passage from their class to all homogeneous modes on P was not checked].
- *Dimension.* Fournodavlos–Rodnianski–Speck ([2012.05888](https://arxiv.org/abs/2012.05888), abstract) prove the same for **vacuum** in 1+D dimensions, D ≥ 10. So "vacuum" alone is also not enough. **The dimension 3+1 must be used.**
- *What makes the difference.* Σp_i = Σp_i² = 1 in three space dimensions forces min p_i < 0 (nonflat). A scalar field adds to the constraint and removes this.
- *Limit of this control.* Both vertices are hidden. The control refutes the mechanism, not a theorem that uses visibility.

## 4. The target theorem for two translation symmetries (class (b))

**Theorem 5 [PROVED].** *Let g be vacuum on P∪N with commuting, orthogonal, hypersurface-orthogonal spacelike Killing fields X, Y without zeros, R² = |X|²|Y|². Assume that ∇R is timelike, that the orbit space of P is the triangle |θ| < R (θ conjugate to R), that a homothety Φ (discrete is sufficient) maps X and Y to multiples of themselves, and that g is C³ up to N. Then g is a Kasner metric. If it is not flat, it has a smooth twist mode of rate 2|p₁| > 0, not a symmetry, and in the same unit of time*
 (4.1) **rate ≥ 4·⟨½|σ_P|²⟩ = 2⟨|σ_P|²⟩**,
*where ⟨ ⟩ is the long-time mean toward O on almost every generator of the Kasner cone.*

*Proof.* Write |X|² = Re^S, |Y|² = Re^{−S}. The vacuum equations give S_RR+S_R/R = S_θθ. Φ acts as (R,θ) → (νR,νθ), and S∘Φ = S+const. So u = ∂_θS has weight −1. E(R) = ∫_{|θ|<R}(u_R²+u_θ²)dθ satisfies E(νⁿR) = ν^{−3n}E(R), but the energy inequality gives E(R) ≤ E(1)R^{−2}. So E = 0, u is constant, and its weight −1 gives u = 0. Hence S = k log R+const. The remaining metric function follows by integration, and g is Kasner. The mode is Proposition 1 with [VV] 3.4.
Flux: take p₁ < 0 < p₂ ≤ p₃ with parameter u ≥ 1. On generators with c₃ ≠ 0, −λ ~ t^{1+p₃} and the area density satisfies 𝒟² ~ t^{2+2p₃−p₁−p₂}. So 1−m → (1−p₃)/(2(1+p₃)) and ½|σ_P|² → m(1−m) ≤ 1−m. Per unit of −log t the flux is at most (1−p₃)/2 = 1/(2(1+u+u²)), and the rate is 2u/(1+u+u²). The quotient is at least 4u ≥ 4. ∎

- This is a short argument and can be known. I found no reference.
- The inequality (4.1) is a relation between two numbers for one family. By Section 3 it is not caused by the shear.
- *With a regular axis* (one Killing field a rotation) the examples of Section 2 replace Kasner.
- *Class (a), one Killing field:* proved only if it is a translation with w < 0. **For axisymmetric polarized backgrounds the target is OPEN.** The exact criterion is: the 8-dimensional free wave (1.3) has a smooth mode with d > 2.

## 5. No symmetry (class (c))

**5.1 Definition.** If σ ≠ 0 on N, let δσ^⊥ be the part of δσ orthogonal to σ, that is along *σ/|σ|. Because σ ≠ 0 it is not gauge invariant: a vector field Y tangent to N changes it by (L_Yσ)^⊥. It is invariant only if a reflection symmetry separates even and odd perturbations, as in Section 1. A rigid rotation of the frame gives 0.

**5.2 What the cone equations say [PROVED].**
- δ(½|σ|²) = σ·δσ. So **the orthogonal part does not enter the linearized Raychaudhuri equation.** At second order it enters as +½|δσ^⊥|² ≥ 0, that is as additional focusing. The second-order part of σ·δ²σ has no sign.
- ∇_Lδσ^⊥+tr χ δσ^⊥ = −δα^⊥+(terms from the change of the frame). δα^⊥ is not determined on N.
- The conformal class of the metric on N is free characteristic data, and the constraints along N are solved afterwards as transport equations. So *every* function δσ^⊥, in particular with every rate κ ∈ ℂ, is the trace on N of a formal solution of all constraints along N.

> **First failing line for (c).** *"The transport equation along N gives a rate for the twist."* There is no such equation. The evolution of δσ^⊥ away from N is ∇_{L̲}χ̂+½tr χ̲ χ̂ = −½tr χ χ̲̂+∇⊗̂η+η⊗̂η. It contains the outgoing shear, the torsion, and angular derivatives, so it does not close on N.

The rate is selected only by regularity at the center. In Minkowski space this is visible: data of each rate exist on the cone, but only rates ≤ −2 come from smooth solutions (homogeneous polynomials). This agrees with [Rep] 辰4 2.3: local data do not determine growth.

## 6. Controls and the reductions

**Control (i), Kasner (−1,2,2)/3.** Growth +2/3, hidden. Theorem 5 does not use visibility. Consistent.

**Control (ii), spherical matter backgrounds.**
- By symmetry σ = 0 on N for every spherical background, and V > 0 (1.1). So there is neither shear nor an amplifying region.
- [Mod] Theorem A (computer-assisted): the echoing scalar solution has no axial mode with |z| ≥ 1, l ≥ 2. The normalization agrees: the axial master field is Ψ ~ r³v ~ r·s^{−κ}, and |z| < 1 means κ < 0. **Consistent.**
- This cone has positive blueshift from the scalar flux. So **blueshift without shear does not give twist growth, and by Section 3 shear with blueshift does not give it either.**
- *Sigma model.* The gravitational twist sector has no shear there. So the mechanism makes no prediction of growth. At small coupling the gravitational block decays with rates near −2 ([Rep] 辰6 Proposition 2, CITED). At finite coupling the axial perturbation couples to the matter field, since the rotation acts on the target. I did not compute it. **The conclusion "the mechanism is general for gravity, independent of matter" is not supported.** Growth in the known examples comes from the vacuum constraint.

| background | shear on N | region V < 0 | visible | twist |
|---|---|---|---|---|
| vacuum Kasner | yes | yes | no | grows |
| scalar Kasner, all p_i > 0 | yes | yes (large ρ) | no | decays |
| echoing scalar solution | no | no | yes | decays |
| threshold solutions in twist-free vacuum | expected | unknown | approximately | grows (NUMERICAL, 7) |

**Threshold for the rate.** In spherical symmetry some arguments needed a rate above 1 because the mode competes with the time shift. Here it does not compete: the shift is even under the reflection of X, the twist is odd. So every κ > 0 is a separate instability of the shape. For the displacement of labeled cones the comparison with 1 remains, and Kasner does not reach it (2|p₁| ≤ 2/3). For (E) the requirement is κ > ς/2.

**6.1 Statement (E) [PROVED reduction].** Let x be polarized data and γ(ε) a curve of data with twist ε, chosen equivariant under the reflection of X. Then γ(−ε) is the mirror image of γ(ε), so Λ_R(γ(−ε)) = Λ_R(γ(ε)) for R invariant under the reflection. So τ₊ = τ₋ =: τ, no linear term exists, and (3.6) of [LD] holds, under the law of its Proposition 3.5, **if κ > ς/2 and τ < 0**. With ς = 1, Kasner satisfies κ > ½ exactly for u < (3+√5)/2.
*Still missing:* (1) κ > 0 for a naked vertex; (2) the sign of τ (5.2 gives additional focusing at second order, which points to "earlier", but this is not a proof); (3) the nonlinear stage after the size of the twist is of order 1; (4) ς; (5) **(E) is a statement on open sets of data, and polarized data are nowhere dense.** At a background with both polarizations the reflection, the scalar equation (1.2), and the decoupling are all lost.

**6.2 [Bk] 4.4 needs the vertex removed.** A growing mode is not sufficient. The exact nonlinear continuation of the Kasner mode is the Bianchi II vacuum solution. It passes from (p_i) to another Kasner state, and the singularity t = 0 with its vertices is still there. For a naked vertex, the end state after growth must be shown to be dispersal or a trapped enclosure.

**6.3 Vertices without exact self-similarity** (types (c), (d) of [VV] 7.1): no statement here. An approximate symmetry on long intervals of scales would preserve a growing mode of an exact model on these intervals. No exact visible model is known.

## 7. What the numerics claim
**Pretorius, [2612.21206](https://arxiv.org/abs/2612.21206), text read.**
- The abstract introduces the claims with "we speculate". Twist-free vacuum spacetimes "have critical solutions that are unstable to cross-polarized gravitational wave perturbations".
- Limitation in the text: "we are not claiming that a generic twist-free vacuum spacetime is in any way unstable".
- Method: the plus amplitude is fixed at 0.999 of its threshold value, and the cross amplitude is tuned to threshold. The growth is seen in the ratio of the imaginary and real parts of Ψ₀. **No growth rate and no mode is computed**, and two larger trial perturbations are described as "a bit on the large side".
- So it supports a growing direction at an approximately echoing, twist-free solution. It is not a test of (U) at an exact solution.

A complex scalar field with twist ([2511.04649](https://arxiv.org/abs/2511.04649), text searched): a fit of threshold data gives a decaying axial exponent. This agrees with the matter rows of Section 6.

## 8. Strongest theorem and first unproved line
**Strongest positive statement:** Theorem 5. **Strongest negative statement:** Theorem 3 with Corollary 4.

> **First unproved line (U_tw) [OPEN].** *Let g be a smooth, nonflat, polarized axisymmetric, homothetic or discretely self-similar vacuum solution with regular center and past cone. Then ∇·(λ²∇v) = 0 has a smooth solution with v ~ s^{−d}, Re d > 2.*

**What must be true for it.**
1. The proof must fail for (7,1,1)/9 with a scalar field, and for the echoing scalar solution. In the reduction, both have the same equations (1.1)–(1.4). They differ only in the Ricci tensor of the 3-metric λq: ½ dlogλ⊗dlogλ in vacuum, with 2dφ⊗dφ added otherwise ([Rep] 辰7 (1.5)). **So this rank-one condition must be used quantitatively.**
2. In the homogeneous case it reads Σp_i² = 1, and gives min p_i < 0. The missing statement is an inhomogeneous version: in a nonflat vacuum vertex, in the mean over scales, the 8-dimensional volume that moves with the solution shrinks faster than s³. In Kasner this is exactly p₁ < 0 (also [Rep] 辰6, Section 2).
3. V < 0 must occur on a large set. Visibility excludes trapped spheres. I know no proof that it excludes or forces contracting orbits of X.
4. Even if true, it says nothing for backgrounds with both polarizations. The numerics suggest that these are the generic threshold solutions. **So (U_tw) would remove only the polarized candidates, not (U) of [VV].**

**Smallest useful next problem:** compute the period multipliers of (1.3) on a numerical twist-free near-threshold background. Checks: the multiplier 1 (v = 1) must appear, and Kasner must give d = 8/3. Growth means a multiplier larger than (scale factor)². This decides whether (U_tw) is plausible for a visible vertex.

## 9. Prior work
- **Large overlap with [Rep]**, public, found during this work: the Ehlers mode and its rate for a Killing field with [K,X] = −qX; the free 8-dimensional wave; W equation; the scalar field as a control through the echoing solution; the two-Killing family with axis. I claim no priority for these.
- Not found there in a text search: Theorem 3, the scalar Kasner control with equal shear (their control has zero shear on the cone, so it does not test the shear mechanism), Theorem 5 without axis, 5.2 for the twist, and 6.1. **This is not a novelty claim.** The proofs are short.
- Searches: four web searches (twist and critical collapse; linearized Ernst and Ehlers; Gowdy; self-similar Gowdy and scalar Kasner), Zenodo (3 queries, nothing relevant), GitHub (3 queries; one repository with vacuum collapse data, not opened). The arXiv listing interface returned nothing, so it does not count. Hexagon and Physics Commons were not searched.

## 10. Points for a second reader
1. Theorem 3: the gauge statement for ω = x_j, and the claim that rates over other Killing fields of Kasner give nothing larger. Only translations along the axes and the rotation were treated.
2. Proposition 2: the expansion at the equator.
3. Theorem 5: the hypothesis that the orbit space is the triangle with vertex at R = 0.
4. Proposition 1: the gauge criterion, converse direction.
5. 6.1 assumes the power law of [LD] 3.6.

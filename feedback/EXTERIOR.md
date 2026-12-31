# The exterior problem for a self-similar vacuum vertex (2026-12-30)

One author (AI), no second reader. Scripts and logs: `exterior/`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL** (double precision, resolution given); **CITED** ([P] = project file, not checked again); **CONDITIONAL**; **FORMAL**; **CONJECTURE**; **OPEN**; **REFUTED**.
[EC] = EXACT_CATALOGUE, [ST] = STRAIN_TRAP, [C] = CENTER, [Mod] = MODULI, [Inv] = INVERSION, [HL] = HORIZON_LOSS, [M] = MECHANISMS, [2+2] = TWO_PLUS_TWO, [Con] = CONTINUATIONS, [BC] = BOTH_CONES, [MV] = MONOTONE_VACUUM, [GM] = GLOBAL_MONOTONE, [VS] = VERTEX_SEARCH, [VV] = VACUUM_VERTEX, [Dir] = DIRECTION, [Rep] = github.com/SRestia/strong-cosmic-censorship.
O vertex, P past of O, N past cone, H future cone, E = open region between N and H, L_K g = 2g, K points away from O.

## 0. Results

**The target "(V) is impossible for nonflat admissible data" is not proved.** It is proved in the classes of 3.3 only.

| no. | statement | level |
|---|---|---|
| 0.1 | The list (T), (R), (V) is not complete. A fourth outcome exists: the exterior ends before H and no enclosing trapped sphere is present. Christodoulou's singular null cones are of this type. I write it as "early end" | CITED example (1.4) |
| 0.2 | The exterior is **not** a function of the cone data (γ,Y) alone. Smooth exteriors with the same data on N can differ. The map must be defined on smooth interiors | PROVED at linear order, CITED (1.3) |
| 0.3 | **Theorem 1.** For *every* sphere S in E that is transversal to K, with the normalization g(K,L) = 2: ∮qθ = 8π − 2∮\|ζ\|² + ∮a(½θ²−\|χ̂\|²). It extends the identity of [ST] on N to all of E | PROVED; NUMERICAL to 9–10 digits, also on F(ε,c) with one Killing field |
| 0.4 | **Corollary.** Each marginal sphere in E satisfies **∮\|ζ\|² + ½∮a\|χ̂\|² = 4π** exactly | PROVED; on Kasner the shares are 18.24 % torsion, 81.76 % shear |
| 0.5 | **The proposed mechanism needs a correction.** In axisymmetric vacuum the outgoing expansion at the two axis generators never changes sign on an outgoing cone. So an outgoing cone that starts from an untrapped section of N never contains a trapped sphere. Trapping starts from sections of N that already converge at the poles; shear then closes the equator | PROVED (Theorem 2), NUMERICAL check |
| 0.6 | **If H is regular, no margin remains.** The shear flux on each outgoing cone uses up the initial expansion exactly, if the attracting generators of H carry shear | PROVED (Theorem 3) |
| 0.7 | Under the hypothesis "untrapped", exactly one more pointwise monotone quantity appears, the area. No scale-invariant one exists in the first-order dictionary, and none in the angular dictionary tested by sums of squares | PROVED (Theorem 4, 5); semidefinite programs agree |
| 0.8 | Visibility gives a priori bounds: ∫₀ˢ∮\|ζ\|² < 4πs + A₀ on outgoing cones, and an exact formula for the area | PROVED (2.6) |
| 0.9 | (T) is open among admissible vertices, with derivative control of finite order. So a neighborhood of Kasner has outcome (T) | PROVED, OUTLINE (Theorem 6) |
| 0.10 | **"Never (V)" is false with matter**, and formal exteriors without a center are of type (V) to second order. So a proof must use the vacuum equations and the center | CITED [P] (3.1) |
| 0.11 | For an axisymmetric vertex whose attracting generator is a pole, the threshold for loss of C² is a₊ < 1/5 and not a₊ < 1/3 | PROVED given (E) of [HL] (3.4) |
| 0.12 | (T) serves weak censorship. (R) serves strong censorship in C² only, if q < 1. (R) never serves the class with connection in L² | PROVED as implications (Section 5) |

**Plain meaning.** We moved the question to the region between the two light cones. There we found one exact balance: light can stop to expand only if twist and shear together reach the fixed amount 4π. In the simplest known collapse, four fifths come from shear. We also found that "the point is visible" gives only upper bounds. It does not give a contradiction.

**Implication:** the reformulation is correct and gives exact tools, but the visible smooth case is still open. **Verdict: good for the structure, neutral for the conjectures.**

---

## 1. The exterior problem

### 1.1 Unknowns and equations
Take a K-invariant family of spheres S_τ and vary it from N to H. At S let L (outgoing) and L̲ (ingoing) be the future null normals, g(L,L̲) = −2. Decompose
 (1.1) K = aL − L̲ + Y, Y tangent to S. This fixes the scale of L by **g(K,L) = 2**.
- a = 0 on N, a > 0 where the normal part of K is spacelike. At H one exchanges the roles (normalize the coefficient of L).
- **For a null geodesic with tangent k, g(k,K) is constant, since ∇_(aK_b) = g_ab. So this normalization is the affine one along each outgoing cone.** All equations below use an affine parameter s with L = ∂_s.
- Notation: θ, χ̂ (for L), θ̲, χ̲̂ (for L̲), ζ_A = ½g(∇_AL,L̲), F = ½dK♭, K_S = Gauss curvature.

Equations along the outgoing cone (vacuum):
 (1.2) θ′ = −½θ²−|χ̂|², χ̂′ = −θχ̂−α, a′ = 1−½F(L,L̲)+ζ(Y),
 (1.3) θ̲′ = −θθ̲−2K_S+2div ζ+2|ζ|².
Along K all quantities scale: θ has weight −2, a and s weight 2, θ̲ weight 0, areas weight 2. This gives the constraint equations on S, for example the area law
 (1.4) aθ − θ̲ + div Y = 2.
α, K_S, div ζ, and F(L,L̲) are the terms that need the full system: the 3-dimensional equation with massive one-form of [Inv] 4.1 and [Rep] R2/丑6. On flat space the quotient is de Sitter space dS₃, and N and H are its past and future infinity. So the exterior problem is a scattering problem from N to H.

### 1.2 Data and exponents
- *Data on N* ([ST] 5.1): a metric γ and a vector field Y on S². κ̲, ζ, θ, χ̂ follow from linear equations along Y.
- *Second branch.* On both cones the metric has a second term. It is a further datum for E.

| cone | second branch of the metric | value for no drift |
|---|---|---|
| N | \|w\|^{P_N}, P_N = (1−½j_N)/(1−κ_N) | 1, logarithm or free smooth term |
| H | \|w\|^{1+q}, q = (a₊+½\|j\|)/(1−a₊), coefficient b | q = 0 |

### 1.3 The map is not a function of (γ,Y)
- *No drift* (K null on N): for each trace-free symmetric tensor h on S² there is a smooth exterior with the same (γ,Y) (1705.09674, Theorem 1.3, CITED through [Mod] 1.3). At first order these are (1−x²)P_l′(x)Y_l.
- *With drift:* let two smooth exteriors have equal data. The first transversal difference ψ satisfies Yψ = cψ on S². At a fixed point p of Y it vanishes to all orders unless c(p) = Σk_iy_i for the rates y_i of Y at p and integers k_i ≥ 0. So a finite number of resonances remains [FORMAL for the tensor system; the scalar statement is elementary].
- **Definition.** *Admissible* = (γ,Y,all transversal derivatives on N) induced by a vertex that is C^∞ on P∪N with regular center. For analytic metrics the exterior is then unique. For C^∞ metrics uniqueness of the invariant exterior is used here as a hypothesis outside the resonances.
- *Known admissible data:* flat; Kasner (−1,2,2)/3; g_ε; F(ε,c) for small c, if N is smooth ([EC]). Finite-dimensional modulo gauge under (T) of [Mod]. *Not admissible:* pure rotation Y = f(θ)∂_φ, f not constant ([VS] Proposition 1); Y conformal, except flat ([VV]).

### 1.4 Outcomes
(T), (R), (V) as in the task, with "C²" as regularity in (R) and (V).
**The list must contain a fourth case:** E ends at a singular set before H is reached, without an enclosing trapped sphere. In the scalar model the two end points b_± of the interval of regular exteriors have a singular null cone and no regular H ([Con] Section 2, from Christodoulou 1994, Theorem 3.1).
> **Proposition 1 [CONDITIONAL].** *Assume that "H is reached with θ > 0 up to H" is open in the family considered. (True for C²-stable exteriors; [M] 1.4.) Then a connected family of vertices that contains (T) and a regular H also contains a vertex with neither.*

*Proof.* Both sets are open and disjoint. A connected set is not the union of two nonempty disjoint open sets. ∎ So a proof of "(T) or (R)" along a path of vertices must control the early end.

---

## 2. Monotone structure

### 2.1 The identity
> **Theorem 1 [PROVED].** *Let S be a spacelike sphere in E, homologous to a section of N, with K nowhere tangent to the null direction L (so (1.1) holds). Put q = 1+½F(L,L̲)−ζ(Y). Then*
>  (2.1) **∮qθ dA = 8π − 2∮|ζ|²dA + ∮a(½θ²−|χ̂|²)dA,**
>  (2.2) ∮F(L,L̲)dA = 0, so ∮(q+ζ(Y)−1)dA = 0,
>  (2.3) **a′ + q = 2** *along the outgoing cone.*

*Proof.* Let S_τ be the images of S under the flow of K. The field L on S_τ fixed by (1.1) is e^{−2τ} times the image of L. So ∮θdA is constant in τ. Its derivative along the normal part aL−L̲ is ∮[δθ+θ(aθ−θ̲)]. Here
δθ = −qθ−a(½θ²+|χ̂|²)+θθ̲+2K_S−2div ζ−2|ζ|², −q = −½g(∇_{K^⊥}L,L̲).
Integrate with the Gauss–Bonnet theorem: (2.1). For q: L_KL = −2L gives ∇_KL = ∇_LK−2L, so ½g(∇_KL,L̲) = 1+½F(L,L̲). Subtract the part along Y, which is ζ(Y). (2.2): \*F is closed in vacuum and has weight 2, so its integral over S_τ is constant and scales, hence is 0. (2.3): differentiate g(K,L̲) = −2a with ∇_LL̲ = −2ζ. ∎

- On N, a = 0 and q = −κ̲: this is [ST] Theorem 5.
- *Checks [NUMERICAL].* `identity.py`: four spheres in Kasner, both sides agree to 10 digits. `family.py` (independent code, no symmetry used): F(ε,c) at (0,0), (0.3,0), (0.3,0.03), (1,0.3), nonaxisymmetric ellipsoids, grids 16×32 and 24×48: agreement 2·10⁻¹⁰ to 2·10⁻⁶. This includes a metric with one Killing field.
- (2.2) is also Proposition 3 of [Rep] R2/丑6. Integral laws of this type are known for dynamical horizons (Hayward; Ashtekar–Krishnan, from memory).

### 2.2 Marginal spheres
> **Corollary 1 [PROVED].** *Let S ⊂ E be marginal, θ = 0. Then ∮|ζ|²+½∮a|χ̂|² = 4π. If a > 0 on S, S is marginally stable in the direction of K, and its images under K form a smooth spacelike marginal tube with area ~ (scale)².*

*Proof.* (2.1) with θ = 0. The images are marginal, so the normal part of K, which is spacelike and outward for a > 0, is a positive element of the kernel of the stability operator. ∎ (Compare Carrasco–Mars 0903.4153: stable marginal spheres and homotheties.)
- *Necessary condition for (T):* if ∮|ζ|²+½∮a|χ̂|² < 4π for all spheres of E, E contains no marginal sphere.
- *Kasner, slice t = 1 [NUMERICAL, 14, 20, 28 modes].* The marginal sphere has half-axes 8.4708 (axis of the negative exponent) and 3.52155 (N: 0.75 and 3). a ≥ 0.0945, θ̲ ≤ −0.7246. (1/4π)∮|ζ|² = 0.182427, (1/8π)∮a|χ̂|² = 0.817573, sum 1.000000.
- *Large trapped-side spheres* (axes 12 and 1.6 in the coordinates of [EC]) have shear part 8.35 (Kasner) and 5.38 (ε = 0.3, c = 0.03).

**Answer on the mechanism.** On N only torsion can lower θ. In E the term a|χ̂|² is added. It is zero at N and grows outward. In Kasner it is the dominant term at the first marginal sphere. The term a·½θ² acts in the opposite direction.

### 2.3 What shear cannot do
> **Theorem 2 [PROVED].** *Vacuum, axisymmetric. Let C be the outgoing cone of an axisymmetric sphere S. On the two axis generators χ̂ = 0, so 𝒟 (𝒟² = area density) is a linear function of s. If θ > 0 at one pole of S, no sphere in C is trapped. Every trapped axisymmetric sphere whose outgoing cone extends back regularly to N comes from a section of N with θ < 0 at both poles.*

*Proof.* A trace-free symmetric tensor that is invariant under rotation about the point is zero. 𝒟″ = −½|χ̂|²𝒟 = 0. The sign of θ depends on the null hypersurface and the point only, not on the section. ∎
*Check on Kasner* (`cone_out.py`, 161 and 321 labels; τ = log(t₀/t)):

| section of N | initial d log 𝒟²/dτ: pole, 45°, equator side | after τ = 1.02 | pole, d𝒟/ds |
|---|---|---|---|
| t = const | −1.3333, 0.858, 2.226 | all negative, largest −0.0353 | −4.206546, constant to 7 digits |
| t^{2/3}(1+r²/6+0.3x²) = const (untrapped, [VS] 4.1) | 0.3747, 0.117, 0.245 | pole +0.168, others down to −0.13 | +0.943577, constant to 6 digits up to τ = 1 |

(For the second section labels near the pole are not resolved for τ > 4.)
- **So "shear generated in E makes θ negative" is only half of the mechanism.** The other half is the choice of a section that converges at the poles. On N such a section exists although other sections have θ > 0 everywhere.
- *Consequence for a criterion.* A condition on one untrapped section of N cannot decide (T). All sections are needed.

### 2.4 Criteria
Put x = 1/θ(S) on each generator, and let s = 0 at S.
> **Proposition 2 [PROVED].** *(i) (No trapping on C.) If θ > 0 on S and (s+x)²|χ̂|² ≤ ½ on C, then θ ≥ 1/(s+x) > 0 on C.*
> *(ii) (Trapping.) Let S ⊂ N be a section and suppose that each generator of its outgoing cone has a point before the first conjugate point with ∫₀ˢ½|χ̂|²𝒟 ds > 𝒟′(0). If these points can be joined by a sphere in C with θ̲ < 0, outcome (T) holds.*
> *(iii) (Condition at N for one generator.) Let |α| ≤ Λ for s ≤ ℓ := |χ̂|(0)/4Λ, θ(0)ℓ ≤ 1, and θ(0) < 0.009|χ̂|³(0)/Λ. Then θ < 0, or a conjugate point, occurs before s = ℓ.*

*Proof.* (i) m = (s+x)𝒟′/𝒟 has m(0) = ½ and (s+x)m′ = m−m²−½(s+x)²|χ̂|² ≥ 0 at m = ½. (ii) 𝒟′ = 𝒟′(0)−∫½|χ̂|²𝒟. (iii) As long as θ ≥ 0: 𝒟² ≤ (3/2)²𝒟₀², so |χ̂| ≥ (4/9)(1−9/16)|χ̂|(0), and |χ̂|² ≥ 0.0378|χ̂|²(0). Integrate θ′. ∎
- (i) is an open condition with the sharp constant of [Dir], [ST] 3.2. It holds for small data.
- χ̂ on N follows from (γ,Y) by a linear transport equation. Λ does not. α in E is an output of the evolution. **This is why no criterion for (T) in terms of (γ,Y) alone was found.**

### 2.5 The regular horizon has no margin
> **Theorem 3 [PROVED].** *Let E∪H be C² with a K-invariant family of outgoing cones C_u without conjugate points, converging to H. Then on every generator*
>  (2.4) **∫₀^∞½|χ̂|²𝒟 ds ≤ 𝒟′(0).**
> *Equality holds if |χ̂_P|² has a positive mean at the attractor of the generators of H, that is a₊ > ½|j|. By time reflection the same holds for ingoing cones toward N, if N has shear at the attractor there.*

*Proof.* C_u is complete, since its images under K converge to H. 𝒟 > 0 is concave on [0,∞), so 𝒟′ ≥ 0. With m = s𝒟′/𝒟: d log 𝒟′/d log s = −½s²|χ̂|²/m. Along C_u the right side converges to its values along K-orbits in H, with m ≤ 1. A positive mean gives 𝒟′ → 0. ∎
- In (R) and (V) nonflat vertices with shear on H are exactly at this border. *This does not imply instability:* a decaying perturbation of the vertex has its own H and satisfies (2.4) again.
- On N, (2.1) and q > 0 give ∮|ζ|² < 4π for each section that is untrapped. The reflected form holds on H, with L̲. So a regular visible vertex satisfies this bound at both ends.

### 2.6 Quantities conditioned on visibility (requested subsection)
**Exact formulas.** On an outgoing cone from S₀ ⊂ N let A(s) = area, G = −∮θ̲, B = ∮aθ. From (1.3), (1.4), a = 0 on N:
 (2.5) B+G = 2A, **G(s) = 2A₀+8πs−2∫₀ˢ∮|ζ|²**, **½B(s) = A(s)−A₀−4πs+∫₀ˢ∮|ζ|²**.
So W_E = 2A₀+8πs−G is nondecreasing. It is the exterior analog of W in [MV]. Its monotonicity needs no hypothesis. The hypotheses give the bounds:
> **Proposition 3 [PROVED].** *While θ̲ < 0 in the mean: ∫₀ˢ∮|ζ|² < 4πs+A₀. While ∮aθ ≥ 0 (no trapping): A(s) ≥ A₀+4πs−∫₀ˢ∮|ζ|².* The first expression in its scale-invariant form (divided by s) has the limit bound 4π.

**Pointwise classification (exact form of the S-lemma).**
> **Theorem 4 [PROVED within the stated dictionary].** *Let Λ be a C¹ function of (θ,χ̂,a,θ̲,ζ,𝒟) that does not decrease along outgoing generators at all points with θ ≥ 0, where α, K_S, F(L,L̲), and the derivatives of ζ are treated as free. Then Λ = Φ(−𝒟′,𝒟), nondecreasing in both arguments. Without the condition θ ≥ 0 only Φ(−𝒟′) remains. No nonconstant Λ is scale-invariant.*

*Proof.* Each free term enters Λ′ linearly, and θ ≥ 0 does not restrict it. So its coefficient is zero: no dependence on χ̂, a, θ̲, ζ. For Λ = Φ(P,𝒟), P = ½θ𝒟: Λ′ = −½|χ̂|²𝒟Φ_P+½θ𝒟Φ_𝒟. So Φ_P ≤ 0, and Φ_𝒟 ≥ 0 if θ ≥ 0 is assumed. If θ < 0 is allowed, Φ_𝒟 = 0. The multiplier is ½𝒟Φ_𝒟 ≥ 0, as in the S-lemma. A scale-invariant function depends on P𝒟 only (weights −1 and 1), and then Φ_P ≤ 0 ≤ Φ_𝒟 gives a constant. ∎

**Angular integrals.** State g = G/A ∈ (0,2], T = ∮θ ≥ 0, r = 8πs/A. The derivative contains free moments Z = ∮|ζ|² ≥ 0, Σ = ∮|χ̂|² ≥ 0, M = A∮θ² ≥ T²:
 A g′ = 8π−2Z−gT, A T′ = ½M−Σ, A r′ = 8π−rT.
> **Theorem 5 [PROVED for this moment system].** *No nonconstant C¹ function of (g,T) is monotone under the hypotheses g ∈ [0,2], T ≥ 0. No nonconstant polynomial of (g,r) is monotone under g ∈ [0,2], T ≥ 0, r ≥ 0.*

*Proof.* (g,T): Σ → ∞ and M → ∞ give Λ_T = 0. Then Z = T = 0 gives Λ_g ≥ 0 and Z → ∞ gives Λ_g ≤ 0. (g,r): Z → ∞ gives Λ_g = −p ≤ 0. T = Z = 0 gives Λ_r ≥ p. T → ∞ gives gp ≥ rΛ_r ≥ rp. For r > g: p = 0 and Λ_r = 0. A polynomial constant on an open set is constant. ∎

*Semidefinite programs* (`sdp.py`, Clarabel; multipliers = sums of squares times each hypothesis and products of pairs; coefficients of Λ bounded by 1; objective = mean derivative):

| dictionary | degree of Λ / of the certificate | largest coefficient found | result |
|---|---|---|---|
| g, T | 1/2, 2/4, 4/6 | 2·10⁻¹⁰, 10⁻⁸, 3·10⁻⁹ | infeasible except constants |
| g, r | 1/2, 2/4, 4/6 | 10⁻¹⁰, 7·10⁻⁷, 7·10⁻⁴ (solver: inaccurate) | the same; Theorem 5 decides |
| g, r with the additional hypothesis G ≥ 8πs (control) | 2/4 | 1 | feasible: r−g+rg−½(r²+g²) |

- The control shows that the method finds a certificate when one exists. G ≥ 8πs means 2∫∮|ζ|² ≤ 2A₀. This is a limit on accumulated torsion. It does not follow from visibility.
- *Not in the dictionary:* α, β, Hawking mass (θθ̲ in the mean, whose derivative contains the free term K_Sθ), transversal shear (its source contains ∇ζ). They fail for the reason in Theorem 4. In the round case the Hawking mass is monotone; there K_S and θ are constant on spheres. Quantities that are nonlocal in the angles, or that use the whole cone, are not covered.
- *Not covered at all:* monotonicity in the **scale** for vertices that are not self-similar. Theorems 4, 5 concern the evolution from N toward H.

**Golden-ratio solution** (`golden.py`: exact form from a Kasner seed; Ricci < 10⁻⁴¹ at one point; end exponents confirmed). No nontrivial scale-invariant certificate exists to be tested. The *hypothesis* fails there: near both ends the spheres of radius > 10.4721 t are trapped. The bound ∮|ζ|² < 4π on N holds along the whole solution (values 0.27 to 0.81 of 4π, [MV] 5.2). So this bound does **not** detect that the vertex is hidden.

**Finsler's lemma and canonical energy.** `finsler.py`: at leading order for null covector k the algebraic form has signature (6,4) on all perturbations and (2,0) plus 4 null gauge directions on the constraint k^a(h_ab−½g_ab tr h) = 0. So the constraint removes the negative directions of the *form*. The multiplier exists on the quotient by gauge. **But the energy has the additional factor −k·K, and this factor has both signs where K is spacelike** (3 of 400 random directions at a point with g(K,K) = 0.028). [2+2] Theorem 7 gives compactly supported solutions of the constraints with either sign. Hence no μ exists [PROVED, given that theorem].
- *Subspace "untrapped to first order".* θ > 0 is an open condition. A small multiple of each perturbation above keeps the exterior untrapped. So this subspace has both signs too.
- *Flux through H.* K = fL+Y on H. If Y = 0 the flux is ∫f𝒟²|Dζ|² ≥ 0 ([2+2] Theorem 5). If Y ≠ 0 it has no sign, by the same packets.

**What this gives for (V).** (a) A scale-invariant functional is constant on a self-similar solution. So even a perfect conditioned functional cannot exclude (V). It can only reduce a visible limit set to self-similar or echoing ones. (b) The conditioned inequalities (2.4), Proposition 3, and ∮|ζ|² < 4π at both cones are necessary conditions for (V) *and* for (R). None separates the two. (c) A visible vertex has no nonflat Kasner state (p₃ < 1) in its limit set ([MV] 7.4).

---

## 3. Outcome (V) against regularity at H

### 3.1 Evidence

| example | vacuum? | smooth N, regular center | outcome |
|---|---|---|---|
| Kasner (−1,2,2)/3 | yes | yes | (T), PROVED [P] |
| g_ε, ε ≤ 5; F(ε,c), small c | yes | yes (N for c ≠ 0 not proved smooth) | (T), NUMERICAL; small c by openness |
| other Kasner | yes | N of finite regularity | (T), PROVED [P] |
| g_j | yes | N finite regularity for j ≥ 2 | (T), NUMERICAL [VS] 5.3 |
| rough vacuum solutions (1912.08478, 2204.09891) | yes | no | H reached, limited regularity: (R) in the C² sense |
| 6-dimensional cones, members 0, 1 | yes, D = 6 | yes | (T), NUMERICAL |
| 6-dimensional cones, members 2–5 | yes, D = 6 | yes | (R) with w² log w, NUMERICAL + criterion [Inv] 3.3 |
| self-similar scalar, 0 < k² < 1/3 | no | not smooth at N | (R), b < 0 always, PROVED [Con] |
| self-similar scalar, smooth at N, k ≠ 0 | no | yes | (T), PROVED (SS_EXTERIOR) |
| echoing scalar solution | no | yes | (R), curvature continuous, not C¹ [Con], [M] |
| **sigma model, α = 0.0418279 and 0.0603770** | **no** | **yes** | **(V)**, NUMERICAL [BC] 4 |
| Minkowski, plane waves | yes | O regular, or K has zeros on N | not a singular vertex |
| **formal exteriors with K null on N, h ≠ 0** | yes | **no center** | **(V) to second order**, PROVED formal [BC] Theorem 5 |

So the statement in the task, "never (V) in every known example", is **not correct as written**. The correct pattern is: *no vacuum example with regular center has outcome (V).*
> **Conjecture.** *A homothetic vacuum vertex in 3+1 dimensions, smooth on P∪N, with regular center and not flat, does not have outcome (V).*

The evidence in 3+1 dimensions consists of hidden solutions only. All known smooth ones have a Killing field with [K,X] ∝ X. **There is no known smooth vacuum vertex that reaches a regular H at all.** So the evidence supports "always (T)" as well as the conjecture.

### 3.2 (T) is open
> **Theorem 6 [PROVED, OUTLINE].** *Let Z₀ be homothetic, smooth on P∪N, κ_N < 1 (or the condition W > 0 of DIRECTION.md), with a strictly trapped sphere around O in its smooth exterior. For given bounds there are M and δ such that each vacuum solution, homothetic or not, that is δ-close to Z₀ in C^M on P∪N at one scale, has bounded C^{M+1} norm near N, and stays δ-close at the following n₀ scales, has a trapped sphere around O.*

*Proof.* At distance d outside N on the first slice the difference is ≤ C(δ+d^M), by Taylor's formula. The trapped sphere at the scale μⁿ has its past on the first slice within d ≤ Cμ^{n(1−κ)}. Energy estimates lose at most μ^{−An}. Choose M with M(1−κ) > A, then n with μ^{n(M(1−κ)−A)} small, then δ. θ < 0 and θ̲ < 0 are open conditions. ∎ (This is [C] Proposition 5 with general Z₀.)
- *Consequence.* Near Kasner every admissible vertex has outcome (T). The same for g_ε, given its trapped spheres.

### 3.3 Classes in which (V) is excluded

| class | result | source |
|---|---|---|
| K hypersurface orthogonal, or no drift on N, or N shear-free | flat | [VV], McIntosh |
| near flat data on P∪N | flat | [BC] Theorem 1 |
| Y a pure rotation field | flat | [VS] 6 |
| near a vertex with (T) | (T) | Theorem 6 |
| two commuting Killing fields, orthogonally transitive, regular axis | trapped or marginal cylinders just outside N | [EC] Proposition 6. Closed spheres: NUMERICAL |
| H shear-free, curvature purely electric or purely magnetic | flat | [BC] Theorem 3 |
| echoing or rotating linear exterior, frequency ≠ 0, smooth at N | (R) at first order | [BC] 3.4 |

"Small twist of K" in the sense of small scale-invariant size of F on P∪N gives flat [CONDITIONAL on compactness as in [ST] Corollary 2; without a constant]. *Axisymmetric, twist-free:* not proved. E·B = 0 holds there by reflection, so only one of the two balance identities remains.

### 3.4 Exponent at an axis
At a pole of an axisymmetric H, χ̂ = 0, so a₊ = ½|j| =: a if the pole attracts. A trace-free tensor vanishes there like ϑ². [HL] (1.3) assumes a nonzero value at the attractor. With α̲ ~ ϑ²|w|^{q′−1} and contraction rate a per direction:
 (3.1) **q′ = (a+½|j|+2a)/(1−a) = 4a/(1−a), so C² fails for b ≠ 0 only if a < 1/5.**
*Proof.* Insert Ψ = ϑ²f(w) in [HL] Theorem 1 (i): the factor is μ^{−1+3a+2a} for w → μ^{1−a}w. ∎ For an attracting circle (equator) the formula of [HL] stays valid.
**So the range in which (R) can hold by the leading branch is smaller than stated before.** For a ≥ 1/5 (axisymmetric, attracting pole) the background can have a C² horizon with b ≠ 0. Then (V) in the C² sense is not excluded by b at all.

### 3.5 What the identities give, and where they stop
1. *(2.1) at both ends.* ∮|ζ|² < 4π on N and on H if q > 0 there. An upper bound. Admissible nonflat data have ζ of any size below it.
2. *[BC] Theorem 2:* ∫_{P∪E}(|E|²−|B|²) and ∫E·B are boundary terms on H. The density has no sign. (2.5) and (2.4) do not bound it: they contain χ̂ and ζ, not β̲ and α̲, which occur in the boundary term.
3. *Pairing* b(λ)b(2−λ)−a(λ)a(2−λ) = 1 [2+2]: linear, without drift. A nonflat vacuum vertex has drift. At λ = 0 it permits b = 0 with a(0)a(2) = −1.
4. *Reflection* [Con]: b = 0 at H is the same as smoothness at N of the reflected exterior. For smooth N this is a restatement.
5. *Function count:* b = 0 is two conditions on a problem of index zero. The sigma model at two isolated couplings shows that such a count excludes nothing at an isolated point.
6. *Gain and loss* ([C] Theorem 2) is an identity on P. In E, K-invariant hypersurfaces between the cones are spacelike in flat space and the evolution is transversal to the scale. The Bel–Robinson current gives no energy that is compared with itself at another scale.

> **First failing line of the target [OPEN].** *Let Z be a nonflat homothetic vacuum vertex, smooth on P∪N, regular center, with (2.4) on each outgoing cone of an invariant family. Then b(Z) ≠ 0.* No available relation connects the center with b(Z).

---

## 4. Beyond exact self-similarity

| result | echoing | asymptotically self-similar, limit Z |
|---|---|---|
| definition of the problem | spheres S_τ with ΦS_τ = S_{τ+Δ}; the quotient of E is a 3-dimensional region × circle; data on N periodic | convergence of rescalings on compact parts of P∪N, in C^M |
| Theorem 1 | integrated over one period, with −q := ½g(∇_{∂_τ}L,L̲) per unit τ, a, c from ∂_τ, normalized c = 1, and 8πΔ. (2.2), (2.3), and g(k,K) = const fail | up to errors that tend to 0 |
| Corollary 1 | periodic average only, for a tube of marginal spheres | – |
| Theorem 2 | yes, no homothety is used | yes |
| Theorem 3 | yes, with the mean of the shear on H over the period | if E∪H converges |
| (2.5), Proposition 3 | G(s) = G(0)+8πs−2∫∮\|ζ\|² for every affine normalization. The part with B needs K | the same |
| Theorem 4 | yes | yes |
| Theorem 6, (T) open | yes | **yes: if Z has (T), the solution has (T)** |
| (R) | b is a periodic function; b ≢ 0 must be shown | needs b(Z) ≠ 0, q < 1, (E), and the nonlinear statement (NL) of [HL]. For general decaying rate ν the leading non-smooth part is the one of the background, since q(ν) > q(0) |
| (V) | stays open | **not stable:** a decaying mode with ν < 1−2a₊−½\|j\| and nonzero coefficient changes (V) into (R) |

The last entry matters: C² regularity of H for the limit Z says nothing on the solution itself.

---

## 5. Which outcome serves which conjecture

| outcome | weak censorship | strong, C² (C^{1,1}) | strong, Lipschitz | strong, connection in L² |
|---|---|---|---|---|
| (T) | **yes at this vertex:** O is not visible from a regular part of null infinity (FULL_WCC_REDUCTION, Proposition 3) | not decided by (T): the boundary inside the trapped region must be studied | not decided | not decided |
| (R), b ≠ 0, 0 ≤ q < 1 | **no:** O stays visible | yes on the generators with b ≠ 0: curvature ~\|w\|^{q−1} | **no** for q > 0 (metric C^{1,q}); q = 0 with a logarithm: yes | **no:** \|w\|^q is in L² for q > −½, and q ≥ 0 always |
| (R), q ≥ 1 | no | no | no | no |
| early end | no | not decided | not decided | not decided |
| (V) | no | no | no | no |

- **So (R) can never contribute to strong censorship in the class of L² connections, since q ≥ 0 for every self-similar background.** There one needs a perturbation of rate ν ≤ −(1+a₊+|j|)/2, that is a growing mode ([HL] 1.4).
- "(T) or (R)" would remove exactly self-similar vertices from the C² list only for q < 1. With (3.1) this is a real restriction.

**For L4 of TOP_DOWN.md** (no stable limit set without trapped sphere):
1. *Every admissible exterior has (T):* then no homothetic germ can occur in L4. For homothetic limits L4 is empty and true. The part with echoing and other limit sets remains.
2. *Every admissible exterior has (T) or (R):* L4 is **not** obtained. For each vertex of type (R), or with early end, one must show instability: smooth data perturbations after which no visible end point near O has a limit set near Z. A growing smooth mode is sufficient for a single hyperbolic Z.
3. *In the C² form of strong censorship* the weaker replacement (S_C²) of L4 follows for exactly self-similar limits with q < 1, given (E) and (NL).

**What remains for weak censorship in case (R):** the spectrum of smooth modes on P∪N. The exterior does not enter this question, because growing smooth modes are determined on P∪N. **So the exterior reformulation helps weak censorship only through (T).**

---

## 6. Verdict

**Strongest theorem.** Theorem 1 with Corollary 1: *for every sphere around a homothetic vacuum vertex the outgoing expansion satisfies (2.1), and each marginal sphere has torsion plus weighted shear exactly 4π.* With Theorem 3: *a regular future cone with shear uses the complete initial expansion of every outgoing cone.*

> **First unproved line [OPEN].** *A nonflat homothetic vacuum vertex, smooth on P∪N with regular center, contains in E a sphere with ∮|ζ|²+½∮a|χ̂|² ≥ 4π and θ ≤ 0.* (This is "always (T)". It would serve weak censorship. The target "(T) or b ≠ 0" serves only the C² form of strong censorship.)

What must be true for a proof: it uses the center (exteriors without center are (V) to second order), the vacuum equations (sigma model), all sections of N (Theorem 2), and a size of order one (Theorem 6 covers only neighborhoods of known solutions).

**Plain verdict.** The reformulation is right: all known smooth cases are decided outside N. It gives exact identities and removes two hoped-for shortcuts, a conditioned scale-invariant monotone quantity of first order and a mechanism by shear alone. It does not exclude a visible smooth vertex.

**Smallest useful next problems.** (a) A lower bound for ∮|ζ|²+½∮a|χ̂|² on a family of spheres in E from the balance law on P. (b) F(ε,c) for c ~ ε: solve the marginal sphere equation; Corollary 1 is a check of the result. (c) Uniqueness of the smooth exterior with drift (1.3). (d) (3.1) for the linear wave equation on a model with an attracting pole.

---

## 7. Prior work
Searched 30 December 2026: four web searches (one names Hexagon, Physics Commons, Zenodo; no hit from these sites, not searched directly), arXiv API (one query, no records), Zenodo (one query, 10 titles, one record read through its page), GitHub (two repository queries, no hits; two code searches in [Rep] without output), three files of [Rep] through automatic extraction. The search is short.

| source | relation |
|---|---|
| Rodnianski–Shlapentokh-Rothman [1912.08478](https://arxiv.org/abs/1912.08478), [1705.09674](https://arxiv.org/abs/1705.09674); Shlapentokh-Rothman [2204.09891](https://arxiv.org/abs/2204.09891) | exterior and interior for small twist, limited regularity |
| [Rep] R2/丑6 | exterior equations on the quotient; vanishing of all charges of nonzero weight (contains (2.2)); on an invariant maximal slice ∫(\|α\|²+¼F²+½\|k̂\|²)+Area = 4π. That identity uses 3-dimensional slices, (2.1) uses single spheres. The file states that reaching the future cone is open for small twist and withdraws its own claim that nonflat smooth vertices have singular exteriors |
| [Rep] R2/丑7, 丑8 | exact families; no outgoing cone in the class with two Killing fields |
| Christodoulou 1994 (through [Con]) | classification of self-similar scalar exteriors |
| An–Wu [2607.07134](https://arxiv.org/abs/2607.07134) | scalar field without symmetry: inextendibility at H in a Hölder class (abstract) |
| Zenodo [25795301](https://zenodo.org/records/25795301) | echoing scalar exteriors smooth up to N, spherical; no statement on H (page read by automatic extraction) |
| Carrasco–Mars [0903.4153](https://arxiv.org/abs/0903.4153) | stable marginal spheres and homotheties (search extract) |
| Booth and others [gr-qc/0506119](https://arxiv.org/abs/gr-qc/0506119); Ashtekar–Galloway [gr-qc/0503109](https://arxiv.org/abs/gr-qc/0503109) | marginal tubes, dynamical horizons (search extracts) |

Not found: (2.1) in E, Theorem 3 in this form, (3.1). **No claim of novelty.** The derivations use the standard cross-focusing equation.

## 8. Points for a second reader
1. Theorem 1: the sign of ζ and the extension of L along K. Two codes agree.
2. Theorem 3: existence of an invariant family without conjugate points up to H is a hypothesis. Wrinkled sections of N violate it even in flat space.
3. Theorem 4, 5: independence of the free terms is assumed. For exactly homothetic solutions it was not proved that all values occur. If not, more functions could be monotone.
4. (3.1): depends on (E) of [HL].
5. 1.3: resonance condition for the tensor system.
6. Theorem 6: energy estimates near fixed generators of N are not written. For g_ε and F(ε,c) the trapped spheres are numerical.
7. 2.6, Finsler: leading order in frequency only.
8. Christodoulou's singular null cones are quoted through [Con].

## 9. Files (`exterior/`, run with `../.venv/bin/python`)
`identity.py` (2.1 and marginal sphere, Kasner), `family.py` (2.1 on F(ε,c)), `cone_out.py` (Theorem 2), `sdp.py` (2.6), `golden.py`, `finsler.py`; logs have the same names.

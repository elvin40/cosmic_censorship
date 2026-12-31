# Exact homothetic vacuum solutions: catalogue and tests (2026-12-30)

One author (AI), no second reader. Scripts, logs, and metrics: `exact/` (verified metrics in `exact/metrics_verified.txt`).
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC** (exact computation); **NUMERICAL**; **CITED**; **FORMAL**; **OPEN**.
[C] = CENTER.md, [ST] = STRAIN_TRAP.md, [VV] = VACUUM_VERTEX.md, [Dir] = DIRECTION.md, [Mod] = MODULI.md, [Tw] = TWIST.md, [HL] = HORIZON_LOSS.md. [Rep] = github.com/SRestia/strong-cosmic-censorship (files R2/丑7, 丑8, 丑10, 癸3, 辰4 read on this date).
"Growing" = growth relative to g per unit of −log(scale). Time shift = rate 1.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **An untrapped smooth N with a regular center exists, and Kasner (−1,2,2)/3 is already an example.** N has an invariant section with θ_L > 0 everywhere. The same holds for the exact twisted family g_ε at all tested ε from 0 to 5. So [ST] 0.10 is answered: the window contains nonflat solutions | NUMERICAL, two codes and a finite-difference check (Section 4) |
| 0.2 | All of these solutions with two or more Killing fields are hidden: trapped spheres enclose O outside N. So they agree with the second alternative of the first unproved line, [ST] 7.2 | g_ε: NUMERICAL. g_j: only trapped cylinders are proved here; hidden CITED ([Tw]). General mechanism for the G₂ class: PROVED (3.3) |
| 0.3 | **Exact two-parameter family F(ε,c) with only one Killing field for c ≠ 0**, homothetic, regular center, singular only at the vertex line if \|ε\| > \|c\|. It contains Kasner (0,0) and g_ε (ε,0) | SYMBOLIC (Section 2) |
| 0.4 | It is a special case of a family with a free harmonic function: explicit exact nonlinear perturbations of Kasner | SYMBOLIC |
| 0.5 | **Every member of F(ε,c) has a smooth growing perturbation of rate 2/3** (first-order physical character proved for c = 0 and small c), and its exact nonlinear form is known. For \|ε\| > \|c\| one sign of the perturbation removes the singularity | PROVED from the exact family (2.4) |
| 0.6 | The three neutral twist modes of Kasner in [Mod] Proposition 3 (b) are not obstructed. They are tangent to F(ε,c) | PROVED |
| 0.7 | Among all nonflat Kasner vertices, N is smooth only for (−1,2,2)/3. The exponents in [VV] 3.2 need a correction | PROVED given standard expansions; coefficients checked (Section 5) |
| 0.8 | No solution in the catalogue is a naked vertex with smooth N. No solution contradicts "largest smooth rate > 0" | conclusion |
| 0.9 | Is O hidden for F(ε,c) when c is not small? | **OPEN** |

**Plain meaning.** We collected the known exact self-repeating collapses of pure gravity and found one new-looking family with less symmetry. In each case with extra symmetry the singular point is hidden behind trapped surfaces. In each case where the test applies, a small smooth disturbance grows. But the light cone that arrives at the singular point is *not* trapped, even in the simplest example.

**Implication:** a proof that starts with "smooth cone, regular center, so the cone is trapped" is impossible. The trapped surface must be found outside the cone. **Verdict: good for the picture (hidden and unstable in all known cases), bad for proofs that use N only, neutral for the conjecture.**

---

## 1. Catalogue

"Center" = regular timelike orbit of K that ends at O. Symmetry column: number of Killing fields.
Local visibility criterion: O is *hidden* if closed trapped spheres enclose the past of O on a slice (Penrose; [VV] 3.3). It is *locally visible* if a future null geodesic leaves O into a region without such a sphere.

| solution | Killing | (a) vertex O; N | (b) center | (c) sections of N; O | (d) gain, loss | (e) ½\|σ_P\|² | (f) H, b | (g) largest known smooth rate |
|---|---|---|---|---|---|---|---|---|
| **Kasner (−1,2,2)/3** = F(0,0) = g_{j=1} | 4 | yes; analytic | yes | **no section trapped**; hidden | 3, 2 | 0 at poles, max 9/100 | no H (t = 0 singular) | 2/3 (known; complete in the twist sector, [Tw] Theorem 3) |
| **Kasner, other nonflat triples** (u > 1) | 3 | yes; metric analytic near N, cone of finite regularity (Section 5) | yes | not computed; hidden ([VV] Prop. 3) | 3, 2 | ≤ 9/100 on the axis of p₃ | no H | 2\|p₁\| |
| Kasner (1,0,0) | flat | **no vertex:** 1−p₁ = 0, K does not contract x₁, past of the endpoint unbounded in x₁. t = 0 is a regular null surface | – | – | – | 0 | – | – |
| **g_ε = F(ε,0)**, 0 < ε < 3√3 | 2 | yes; past set analytic, no conjugate point (3.1) | yes | **no section trapped** (ε ≤ 5); hidden | ε = 0.3: 2.930, 1.931; 1: 2.574, 1.575; 2: 2.314, 1.315; 3: 2.230, 1.225; 5: 2.173, 1.167 | 9/100 at equator; pointwise max 0.09 (ε ≤ 1), 0.18 (2), 0.45 (3), 2.1 (5) | no cone H from O. {r = 0} is a Killing horizon with closed generators; b does not apply | 2/3 (lower bound) |
| **F(ε,c)**, 0 < \|c\| < \|ε\| | **1** | yes; metric analytic near P∪N for small c. Smoothness of N itself: not proved | yes | small c: no section trapped, if N is C²-close to that of g_ε; hidden for small c, see 3.4 | not computed for c ≠ 0 | not computed | not known | 2/3 (lower bound) |
| F(ε,c), \|c\| ≥ \|ε\| | 1 | as above; further singular rays r = 0, S = 0 reach O outside N | yes | as above | – | – | – | 2/3 (lower bound) |
| **g_j**, j ≥ 2, polarized ([Rep]) | 2 | yes; metric analytic near N, N only C^{3,α} at poles (CITED [Rep]) | yes | j = 2, 3, 4, 6: **no section trapped** (margins small, 7 parameters); trapped cylinders outside N (3.3) | not computed | not computed | j even: Killing horizon, closed generators; j odd: singular | 2a/(2+a), a = (2−1/j)^{1/2}: 0.760 for j = 2, limit 0.828 |
| Einstein–Rosen, general k (Harada–Nakao–Nolan) | 2 | yes; **N not smooth** except the values k² = (2j−1)/(4j) | yes | finite-regularity exterior continuations with visible O (CITED [Rep]) | hypotheses fail | – | cone H possible | – |
| One-soliton at the vertex, seeds d (Section 2.5) | 2 | light cone x² = t² singular in the metric function: no smooth N | no regular axis | – | – | – | – | – |
| Rotation inversion of Kasner | 2 | no regular N found: curvature singular axis | no | – | – | – | – | – |
| C-metric with triple roots (type D) | 2 | no: singular line through the only candidate center ([Rep] Theorem 1) | no | – | – | – | – | – |
| Plane waves, pp-waves with homothety | ≥ 1 | K has zeros on N, no contraction; O regular ([BOTH_CONES] Theorem 1) | regular point | untrapped | curvature invariants 0 | 0 or gauge | regular | – |
| Robinson–Trautman (no twist), smooth S² sections | any | only flat (2.6) | – | – | – | – | – | – |

- **"Center" with two commuting Killing fields.** For g_ε, g_j the center is the line ρ = z = 0. The rotation axis ρ = 0 is a 2-surface, and ∂_z is a symmetry that K does not preserve. The curvature singularity is the whole line {η = ρ = 0} × ℝ_z. So O is not an isolated singular point: every point of this line has the same past cone. K contracts z, so the past of O is still a ball on each slice, and [C], [ST] hypotheses (R) hold. **These solutions are valid local tests of statements about P∪N. They are not isolated vertices.** The same is true for F(ε,c), with the line O × ℝ_σ.
- The gains show that "gain 3, loss 2" is special to Kasner. In g_ε gain and loss were computed independently (volume, flux). Their difference is 1 within 6·10⁻³, consistent with [C] Theorem 2.

---

## 2. Generated solutions

### 2.1 When does an SL(2,ℝ) transformation keep the homothety?
Let X be a Killing field, [K,X] = −qX, λ = |X|², 𝓔 = λ+iω. Then λ has weight w = 2−2q.
> **Lemma 1 [PROVED].** *Suppose ω has weight w. (i) If w ≠ 0, a transformation of 𝓔 in SL(2,ℝ) gives a metric for which the flow of K is again homothetic if and only if it is a scaling or shift (trivial), or the inversion 𝓔 → 1/𝓔 up to these. The inversion needs w ≠ −1. (ii) If w = 0 every transformation is permitted.*

*Proof.* K acts on 𝓔 by 𝓔 → μ^w𝓔. After g ∈ SL(2,ℝ) it acts by g D g⁻¹. The new norm is homogeneous if and only if this map fixes ∞, so g⁻¹(∞) ∈ {0,∞}. The inverted metric λ′(dx+A′)²+ĝ₃/λ′ has weight 2+2w, since ĝ₃ has weight 2+w. ∎
- On Kasner with X = ∂_i the inversion is the known map of Kasner exponents: (−p₁, p₂+2p₁, p₃+2p₁)/(1+2p₁).
- For w ≠ 0 a *continuous* Ehlers transformation is not homothetic. It is the exact growing or decaying mode with rate −w. This is the source of 0.5.
- In flat space every X with w = 0 that I found (translations; null rotations with K = scaling + boost) gives only plane waves.

### 2.2 The family
> **Theorem 2 [SYMBOLIC].** *Let S(x,y) satisfy S_xx+S_yy = 4ε, ε constant. Put D = r²+S², W = −(S_y dx−S_x dy), dB = −4S dx∧dy. Then*
>  (2.1) **g = D(dx²+dy²) + (dσ+B)(dr+W) + ((r+εS)/D)(dσ+B)²**
> *is Ricci-flat. ∂_σ is a Killing field, with 𝓔 = (1+iε)/(r+iS), and |Riem|² = 192 Re[(1+iε)²/(r+iS)⁶].*
> *For S = ε(x²+y²)+c(x²−y²) it is homothetic with K = ⅓(2r∂_r+x∂_x+y∂_y+4σ∂_σ).*

*Check.* `special_proof.py`: all ten Ricci components vanish identically in the Taylor coefficients of S. The curvature formula was tested at one general rational point. `quad.py`: L_Kg = 2g with symbols ε, c.
- *Origin [PROVED].* F(ε,c) is the inversion, with respect to X = boost + (−ε)·rotation, of a homogeneous plane wave of amplitude c√(1+ε²). For c = 0 the seed is Minkowski space. So **Kasner (−1,2,2)/3 and g_ε are inversions of flat space with respect to a boost, or a boost plus a rotation** (`ehlers_check.py`).
- *Relation to known metrics.* (2.1) is an algebraically special twisting vacuum metric with a Killing field and flat base. This class is in the exact-solutions literature (Stephani et al., chapters on twisting algebraically special solutions; from memory, not opened). [Rep] has g_ε. I found no source that treats F(ε,c), c ≠ 0, as a self-similar vertex. **No claim of novelty.**
- *Number of Killing fields [SYMBOLIC].* r+iS is a curvature invariant. For c ≠ 0 the invariants r, S, |∇S|², |∇r|² have rank 3, so ∂_σ is the only one. For c = 0 the rank is 2.
- Rotation of (x,y) makes c real and nonnegative. So every quadratic S is covered.

### 2.3 Regularity
- (2.1) is analytic, with det g = −D²/4, for all real r where D ≠ 0. For \|ε\| > \|c\|, D = 0 only at r = x = y = 0. **So the metric is analytic on ℝ_σ × (ℝ³∖0).** It continues through r = 0.
- The center is x = y = σ = 0, r > 0.
- For \|c\| ≥ \|ε\| there are singular rays at r = 0 in the directions with S = 0. For ε = 0 they are outside N for small c.

### 2.4 Exact perturbations and rates
Theorem 2 permits S → S + δ·(harmonic polynomial of degree n). The homothety maps δ to δμ^{n−2} (`modes_exact.py`). So these are exact nonlinear solutions with linear rate **(2−n)/3**.

| n | rate | meaning |
|---|---|---|
| 0 | **+2/3** | physical |
| 1 | +1/3, two modes | at Kasner physical ([Tw] Theorem 3). If the quadratic form S is nondegenerate it is a translation plus the n = 0 mode |
| 2 | 0, three directions including the trace | ε and c. These are the modes of [Mod] Proposition 3 (b), now integrated |
| ≥ 3 | negative | decay |

> **Proposition 3 [PROVED].** *Let \|ε\| > \|c\| and let δ have the sign of ε. The perturbed metric S+δ is analytic for all (σ,r,x,y) ∈ ℝ⁴, with bounded Kretschmann scalar. On r ≥ r₀ > 0 and compact sets it differs from the vertex solution by O(δ) in every C^k.*

*Proof.* \|S+δ\| ≥ \|δ\|, so D ≥ δ² > 0. ∎
- So the finite perturbation is physical: it changes a singular solution into a regular one. At first order the mode is not gauge for c = 0, since the relation between the invariants S and |∇S|² changes; by continuity also for small c. For larger c the first-order statement was not checked separately. For the opposite sign the singular set becomes {r = 0} × {ellipse}.
- For ε = c = 0 the perturbed solution is of Bianchi type II, also regular at r = 0 (Taub–NUT type with planar orbits).
- **The singular vertex disappears although trapped spheres are present.** This does not contradict the singularity theorem: the solution then has a Cauchy horizon, or an incomplete generator elsewhere. Global structure for c ≠ 0 was not examined.

### 2.5 Solitons on Kasner seeds
Pole trajectory: μ²+2(x−w₀)μ+t² = 0.
> **Proposition 4.** *(i) K maps the trajectory with w₀ to one with scaled w₀. So a soliton solution is homothetic about (0,0) only if every pole has w₀ = 0 [PROVED for simple poles that are permuted by the scaling]. (ii) The one-soliton solution with w₀ = 0 is homothetic for every Kasner seed and every constant vector m, also nondiagonal.*
- (ii) SYMBOLIC for seeds d = 1, 2, 3, 5 with g₀ = diag(t^{1+d}, t^{1−d}), m = (1,2). With Y = −μ/t: f = t^{(d²−2)/2}Y²(1−Y²)⁻¹(m·g₀m).
- They are defined for |x| > t. The factor (1−Y²)⁻¹ is not smooth at the light cone. So these solutions give no smooth N. A generic pole w₀ ≠ 0 gives a new scale and no homothety.
- Distinct simple poles cannot all have w₀ = 0 except the pair μ, t²/μ. Higher coalescing poles were not treated. They satisfy the same ordinary differential equation as in [Rep] 丑8, which covers the orthogonally transitive class with axis.

### 2.6 Robinson–Trautman and algebraically special classes
> **Proposition 5 [PROVED].** *A homothetic Robinson–Trautman vacuum metric whose homothety preserves the family of null hypersurfaces, with smooth closed S² sections and mass parameter m ≠ 0, does not exist. For m = 0 it is flat.*

*Proof.* Normalize m = const. Then u has weight 4/3 and the metric P⁻²|dζ|² on S² has weight 2/3. So its area is not constant in u. But ΔK+12m ∂_u log P = 0 on a closed surface gives d(Area)/du = 0. For m = 0, ΔK = 0 gives K = K(u), a round metric for each u, and the solution is flat. ∎
- *Metrics of type (2.1) with a curved base* have curvature function of weight −1 on a 2-surface with a contracting homothety. If the base is smooth at the fixed point (needed for a regular center), the function must vanish. So the base is flat, and F(ε,c) is the complete homothetic list with a regular center in this class [PROVED for twist zero; with twist FORMAL].
- A Kerr–Schild homothetic solution is algebraically special. I did not make a separate list.

---

## 3. Cones and trapping

### 3.1 N in g_ε [PROVED]
With r = η², null geodesics with p_φ = 0 separate: η′² = κ²+η⁶, ρ′² = κ²−ε²ρ⁶ (also in [Rep]). All generators off the equator are homothetic images of one curve. Let I = ∫₀^∞dx/√(1+x⁶), J = ∫₀¹dx/√(1−x⁶). Then J/I = √3/2.
- ε < 3√3/8 = 0.6495: ρ is monotone on each generator.
- ε < 3√3 = 5.196: no generator returns to the axis, so N has no conjugate point at the axis. **For ε > 3√3 generators cross at the axis, and N is not a regular cone.** So the family leaves the class of regular vertices at a finite parameter.
- At the poles σ = 0, and the generators rotate at a constant rate proportional to ε. So a rotating fixed generator exists, but with δ = 0 in [Dir] 1.5.

### 3.2 Shear
The mean of ½\|σ_P\|² over log scales is 9/100 on generic generators, for every ε. The pointwise maximum exceeds 1/4 for ε ≥ 3 (0.45 at ε = 3; 2.1 at ε = 5). This is permitted: [Dir] Proposition 3 bounds the mean, and a pointwise bound only over an interval. *A pointwise reading of "½\|σ_P\|² ≤ 1/4" is false.*

### 3.3 Why every G₂ vertex with axis is hidden
> **Proposition 6 [PROVED for the area statement].** *Let g be an orthogonally transitive G₂ vacuum homothetic vertex with regular axis, C² across the null surface u = 0 through the equator of N, and not flat. Then the cylinders (orbits of the G₂) have zero outgoing expansion on u = 0, and just outside they are trapped or marginal.*

*Proof.* The orbit area W satisfies W_uv = 0, vanishes on the axis, and is homogeneous: W = v^m−u^m in null coordinates with u = v on the axis. If m = 1 the solution is flat ([Rep] 丑8 Theorem 2: finite homogeneous energy, no flux). For C² metrics m = 1 or m ≥ 2. In the second case W_u = 0 at u = 0. Raychaudhuri gives W_UU ≤ 0 in an affine coordinate U. ∎
- So here smoothness of N produces trapping *outside* N. The first derivative of the area vanishes on N by homogeneity, and focusing does the rest.
- The cylinders are not compact. For g_ε closed trapped spheres follow by adding two discs: discs {z = const} are minimal in the slice and contract, cylinders with ρ > η contract, and a slow bend keeps the sign. NUMERICAL check for ε = 0, 0.05, 0.1, 0.3, 0.6, 1, 2, 3, 5 (`trapped.py`). For g_j the closing step was not computed.
- **First step that needs two Killing fields:** the existence of W with W_uv = 0.

### 3.4 F(ε,c), c ≠ 0
Put c′ = c√(1+ε²). The natural slice w = r+2cxy = 1 is spacelike for ρ² < 1/c′ along the worst direction.
- Trapped spheres persist for small c, because the condition is open.
- A direct search (nine shape parameters) finds them for the values in the following list. Failure of the search is not evidence of absence.

| ε | largest c with a trapped sphere found (condition checked at 40×16×2 points) | c′ |
|---|---|---|
| 0 | 0.0357 | 0.036 |
| 0.1 | 0.0498 | 0.050 |
| 0.3 | 0.0479 | 0.050 |
| 0.6 | 0.0429 | 0.050 |
| 1 | 0.0177 | 0.025 |
| 2 | 0.0224 | 0.050 |
| 3 | 0.0079 | 0.025 |
| 5 | none for c ≠ 0 (search failed) | – |

- **Not decided: larger c.** No orbit area W exists, so 3.3 does not apply. Among the entries with an analytic metric near N, this is the only one where a visible vertex is not excluded. I have no indication that one occurs.

---

## 4. The untrapped window of [ST]

**4.1 Method.** N/K is a sphere. An invariant section is η = e^h·(value on the generator), h smooth on this sphere. I used h = Σa_kT_k(2Z−1), Z = 1−(ρ/η)², which is smooth at pole and equator, and maximized min θ_L (normalization g(L,L̲) = −2, L̲ log s = −1).

| ε | min θ_L on η = const | best min θ_L found |
|---|---|---|
| 0 (Kasner) | −12.0 | **+0.965** (range 0.965 to 0.987) |
| 0.3 | −12.0 | +0.955 |
| 1 | −12.3 | +0.866 |
| 2 | not listed | +0.676 |
| 3 | not listed | +0.507 |
| 5 | not listed | +0.307 |

**4.2 Checks.** (i) The section η = const gives −12 and +21, which is 9 times the values −4/3 and +7/3 of [C] 4.3; 9 is the ratio of normalizations. (ii) Finite differences of the area element along L agree within 1.2·10⁻⁴. (iii) A second code in null coordinates (`cone_gj.py`) finds θ_L > 0 for Kasner. There the section v = const has θ_L ≥ 0, with zero only at the equator, as 3.3 requires. (iv) Generators are met exactly once, and sections are spacelike.

**4.3 Consequences.**
1. By [ST] Proposition 6 (ii), **no section of N is outer trapped** in Kasner or in g_ε, ε ≤ 5 (tested values). The negative values on t = const depend on the section.
2. [ST] 0.10 and 5.4 ask if a nonflat member of the window can have a smooth N and a regular center. **Yes.** Kasner is one. θ_L > 0 is an open condition, so small c is included if N is C² there and depends continuously on c (not proved).
3. [ST] 7.2 remains consistent: these solutions have trapped spheres in the exterior. Its first alternative cannot be reached from data on N, the center, and θ_L > 0.
4. Any argument "untrapped N ⇒ flat" is refuted, with exact solutions.

---

## 5. The Kasner circle
Exponents p₁ < 0 < p₂ ≤ p₃ < 1, parameter u ≥ 1, (1−p₁):(1−p₂):(1−p₃) = (1+u)²:u²:1. N is the boundary of the convex body with support function ∫₀^t(Σc_i²s^{−2p_i})^{1/2}ds. N is smooth except possibly at the axes.
> **Proposition 7.** *Near the axis e_j, in the direction x_k with p_k > p_j, put R = (1−p_j)/(1−p_k). The first non-smooth term is |x_k|^{R} for R > 2, |x_k|^{R/(R−1)} for 1 < R < 2, and x_k² log|x_k| for R = 2, unless the exponent is an even integer.*

*Proof.* x_k = ∂E/∂c = ac+b|c|^{γ}sgn c+…, γ = (1−p_k)/(p_k−p_j) = 1/(R−1). dx_j/dx_k = −c. For γ < 1 the b-term dominates, for γ > 1 the linear term. b is a Beta function, finite and nonzero in these ranges. ∎ (`kasner_circle.py`: ratio of numerical to predicted coefficient 1.000 in all resolved cases; at u = 1.2 the smallest c is below quadrature accuracy.)

| u | (R for axis 2/x₃; axis 1/x₃; axis 1/x₂) | smallest non-smooth exponent |
|---|---|---|
| 1 | (1; 4; 4) | none: analytic ([VV] Theorem 2) |
| 1.2 | (1.44; 4.84; 3.36) | 3.27 |
| √2 | (2; 5.83; 2.91) | 2, logarithm |
| 3/2 | (2.25; 6.25; 2.78) | 2.25 |
| 2 | (4; 9; 2.25) | 2.25 |
| 1+√2 | (5.83; 11.7; 2) | 2, logarithm |
| 3 | (9; 16; 1.78) | 2.29 |

- **Only u = 1 gives a C^∞ cone.** For u > 1 all three exponents would have to be even integers. (1+u)² = 2k gives u = √(2k)−1, so u² is irrational or u is an odd integer ≥ 3. Then neither u² nor u²/(u²−1) is an even integer. [PROVED]
- **Correction to [VV] 3.2.** It gives |x₂|^{(1+u)²/u²}, with exponent → 1 as u → ∞, and concludes "only slightly better than C¹". For R < 2 the exponent is R/(R−1) = (1+u)²/(1+2u), which tends to ∞. N is C^{1,α} for every α < 1 for all u, and C² except at u = √2 and 1+√2.
- The metric is analytic near N in all cases. Finite regularity of N as a surface and finite regularity of the metric at N are different properties.
- Flat triples: (1,0,0) has no vertex. Every other triple on the circle is nonflat and has one.

---

## 6. Tests of open statements

| statement | result |
|---|---|
| "The window is empty for solutions with regular center and smooth N" ([ST] 5.4) | **refuted** (Section 4) |
| [ST] 7.2, trapped sphere in the exterior | holds for g_ε (tested ε) and small c; not decided for larger c |
| [C] Theorem 2, gain = 1+loss | confirmed on g_ε, both sides computed |
| "gain 3, loss 2" as a typical value | not general: gain decreases to 2.17 at ε = 5 |
| Conjecture 7 of IDEA_DYNAMICS.md (largest smooth rate > 0) | **holds in every case where the rate is known**: Kasner, F(ε,c), g_j. No counterexample |
| [Mod] Proposition 3 (b): are the neutral modes integrable? | yes, all three |
| "Kasner is isolated" ([VV] 7.2, item 2) | no (already in [Mod], [Rep]); two parameters after rotation |
| [Dir] Proposition 3 | consistent; only the mean is bounded by 1/4 |

**Why growth occurs in all examples.** Each has a Killing field X with \|X\|² ~ s^w, w < 0. Lemma 1 then gives a mode of rate −w ([Tw] 2.1, [Rep] 辰4). **This uses the Killing field.** So the catalogue supports the conjecture only within this mechanism, and it says little about solutions without such a field.

## 7. Verdict
1. **Existence.** No known exact homothetic vacuum solution is a naked vertex with smooth N. With two commuting Killing fields and an axis, trapping outside N follows from smoothness (3.3). A visible example must have at most one Killing field.
2. **Stability.** Every regular exact vertex found has a smooth physical growing mode, of rate at least 2/3 for F(ε,c). In F(ε,c), \|ε\| > \|c\|, an arbitrarily small smooth perturbation removes the singularity.
3. **First case not decided by the catalogue:** F(ε,c) with c of the order of ε, and all solutions without Killing field.

**Smallest useful next problems.** (a) Decide trapping and regularity of N for F(ε,c) at larger c. Null geodesics can be computed directly; the numerical vertex search can use F(ε,c) as a test without axis symmetry. (b) Decide if the condition W_u = 0 on N (3.3) has an analog with one Killing field. (c) Compute the full smooth spectrum on g_ε.

## 8. Prior work
Searched 30 December 2026: nine web searches (homothetic G₂ vacuum; solitons on Kasner; homothetic type D; cylindrical self-similar vacuum; self-similar Gowdy; Ernst equation with one Killing field; spike solutions; Ehlers transformation with Minkowski or pp-wave seed; holomorphic Ernst potentials) and three code searches in [Rep] for the Ehlers transformation (0 hits, although its files contain the word, so this is no evidence). arXiv listing, Zenodo, and INSPIRE were not queried.

| source | relation | read |
|---|---|---|
| [Rep], R2/丑7, 丑8, 丑10, 癸3, 辰4 | g_ε, g_j, reduction of the G₂ class with axis, exclusion of an outgoing cone there, type D list | read |
| Harada–Nakao–Nolan, [0812.3462](https://arxiv.org/abs/0812.3462) | self-similar Einstein–Rosen waves, two-parameter family with Kasner; g_j are special values | first part |
| Lim, [1507.02754](https://arxiv.org/abs/1507.02754) and earlier | spikes: Ehlers/Geroch transformations of Kasner seeds. By Lemma 1 a continuous transformation with w ≠ 0 is not homothetic | search extract |
| [1812.01590](https://arxiv.org/abs/1812.01590) | solitons on Kasner background | search extract |
| Hewitt–Wainwright; Hsu–Wainwright; Stephani et al. | self-similar G₂ cosmologies; algebraically special classes | not opened |
| Mars, [gr-qc/0101020](https://arxiv.org/abs/gr-qc/0101020) | spacetime form of the Ehlers group | search extract |

## 9. Not done, and points for a second reader
1. Full gravitational spectra: only lower bounds for the largest rate, except the twist sector of Kasner.
2. The balance law, shear, and N for c ≠ 0. Smoothness of N there: only the metric is known to be analytic near it for small c.
3. Section 4 is numerical. A proof for Kasner needs one explicit section; the coefficients are: h = 0.21056T₁+0.03667T₂+0.00954T₃+0.00292T₄+0.00097T₅+0.00033T₆+0.00011T₇+0.00003T₈+0.00001T₉.
4. Proposition 6 uses the energy argument of [Rep] for m = 1, which I read but did not rewrite.
5. General stationary or degenerate type D classes with null orbits were not listed one by one.

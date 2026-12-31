# Self-similar vacuum vertices that are regular on both light cones (2026-12-30)

One author (AI), no second reader. Scripts and logs: `both_cones/identity.py`, `sigma.py`, `sigma_roots.py`, `kasner_flux.py`.
Labels: **PROVED** (argument here, not refereed); **CONDITIONAL**; **SYMBOLIC** (exact computation); **NUMERICAL** (double precision); **CITED**; **FORMAL**; **REFUTED**; **OPEN**.
[Mod] = MODULI.md, [HL] = HORIZON_LOSS.md, [VV] = VACUUM_VERTEX.md, [Bk] = SCC_BACKWARD.md, [SN] = STABLE_NAKED.md, [Rep] = github.com/SRestia/strong-cosmic-censorship (read on 30 December 2026).
Notation of [HL]: O, N, H, a₊, j, q, w, α̲, b. P = past of O, E = open region between N and H, K = homothety field.

## 0. Results

**Answer to the question: OPEN.** No theorem "smooth on N and H ⇒ flat" is proved here, and no vacuum counterexample with a visible singular vertex is known.

| no. | statement | level |
|---|---|---|
| 0.1 | **The analogous statement with matter is false.** The Einstein–SU(2) sigma model has a self-similar solution with regular center, a visible vertex, and *smooth* N and H, at the isolated couplings α = 0.0418279 and α = 0.0603770. The second one is symmetric under time reflection. Matter satisfies the dominant energy condition | NUMERICAL (Section 4). At α = 0 it is the exact map 2arctan(r/(−t)) |
| 0.2 | So no proof can use only self-similarity, regular center, visibility, energy conditions, focusing, and smoothness of both cones | consequence of 0.1 |
| 0.3 | Read literally, the question has the answer "yes": vacuum plane waves have a homothety that fixes O, and all cones are smooth. There O is a regular point and K has zeros on N. If the homothety *contracts* N to O and O is a regular point, then the metric is flat | PROVED (Theorem 1) |
| 0.4 | No nonflat smooth vertex is near flat space. This uses N only. H gives no additional condition at this order | PROVED (2.3) |
| 0.5 | **New identity.** For a homothetic vacuum metric, i_K(\|Riem\|²vol) = ±4 dτ for an explicit 2-form τ, and the same for \*Riem·Riem. So the integral of the squared curvature over P∪E is a boundary term on H | PROVED, SYMBOLIC check on three metrics (Theorem 2) |
| 0.6 | If H is shear-free, this boundary term is zero: ∫(\|E\|²−\|B\|²) = ∫E·B = 0 over P∪E. In particular, if the Weyl tensor is purely electric or purely magnetic, the metric is flat | PROVED (Theorem 3) |
| 0.7 | If the metric is smooth on a full punctured neighborhood of O, both integrals are zero with *no* condition on H. This also holds in the echoing case | PROVED (Theorem 4) |
| 0.8 | Exterior alone: the infinite-dimensional family with K null on N stays smooth at H, with K null there, **to second order**. The reason is a parity. At third order the parity permits a logarithm; in the wave-map model it occurs | PROVED for formal expansions in vacuum (Theorem 5); third order: model only |
| 0.9 | Exterior alone, echoing or rotating with nonzero frequency: smooth at N excludes C² at H already at first order | PROVED, from [HL] Theorem 2 |
| 0.10 | Horizon rigidity theorems (Alexakis–Ionescu–Klainerman, Moncrief–Isenberg, Petersen–Rácz) do not apply to H. H always expands, and smooth local solutions near H have free data | PROVED (3.5) for the hypothesis; local data CITED |

**Plain meaning.** We asked if a visible self-repeating collapse of pure gravity can have two perfectly smooth light cones. A related theory with matter does have such solutions, so no simple general principle forbids them. For pure gravity we found one exact balance law. It forbids them if the outgoing cone carries no shear and tidal forces are of one type only. The general case is open.

**Implication:** self-similar vertices are not removed from the list of obstructions. The proposed shortcut (rigidity by counting or by general identities) does not work. **Verdict: bad for the shortcut, good for a restricted class.**

---

## 1. Setting and the Fefferman–Graham dictionary

1.1 **Hypotheses (Z).** g is vacuum on a neighborhood of P∪N∪E inside P∪N∪E∪H; L_Kg = 2g; K has no zero; the flow contracts P∪N∪E∪H to O; sections of N and H are spheres. N/K and H/K are compact. A cross-section Σ of the K-flow is then a closed 3-ball, with ∂Σ a section of H. Σ contains the center and crosses N.

1.2 **Dimension.** The spacetime dimension is n+2 with n = 2. So the boundary of the filling is S² (the generators of N), and *not* a 3-manifold. This corrects the task text.

| object | meaning |
|---|---|
| K♭ closed (K orthogonal to hypersurfaces) | g is the cone over a 3-dimensional Einstein metric. In dimension 3 this has constant curvature: hyperbolic space for P, de Sitter space for E. **So g is flat.** This is McIntosh's theorem (CITED, abstract) |
| nonflat g | F = ½dK♭ ≠ 0. F solves the Maxwell equations, and ∇_cF_ab = ±R_{abcd}K^d. So ∇F ≠ 0 |
| K null on N, center not used | (round metric, trace-free tensor h). For n = 2 the obstruction tensor does not exist. The term of order n in r is order one in ρ = r², so it is smooth. h is free (RSR, 1705.09674, Theorem 1.3, CITED through [Mod]) |
| K = fL+Y on N, Y ≠ 0 | not in the Fefferman–Graham class. This is the only case left with a regular center ([VV] Corollary 2) |

In higher dimensions n+2 ≥ 5 the cone over a nonstandard Einstein metric is not flat. So dimension 4 is used in this table.

1.3 **Quotient equations.** [Rep], file R2/丑6, writes the exterior equations as g = e^{2ψ}(θ²+q), dψ = θ+a, with a massive vector field a on a 3-dimensional Lorentzian space. There is no twist potential, since d(i_K\*F) = 2\*F ≠ 0. So the usual sigma-model reduction with conserved charges is not available. They also note that every charge of nonzero weight vanishes. I use these results; I did not find them independently.

## 2. Conditions at N and at H

2.1 **Exponents.** From [HL] and [Mod], with the numbers of each cone:

| cone | non-smooth term of the metric | coefficient | condition for C² |
|---|---|---|---|
| N | \|y\|^{P_N}, P_N = (1−½j_N)/(1−κ_N), a logarithm at integers | S: 2 functions on the generators | S = 0 if P_N < 2 |
| H | \|w\|^{1+q}, q = (a₊+½\|j\|)/(1−a₊), a logarithm at integers | b: 2 functions | b = 0 if q < 1 |

- *No drift:* the exponent is 1, with a logarithm. In the flat scalar model the coefficient is ½Δf, where f is the value on the cone. If it vanishes, all later orders are smooth.
- *All orders:* for noninteger exponents S = 0 (b = 0) at leading order is sufficient formally, since the other branch is a multiple of this coefficient.

2.2 **Formal count.** Free data on N: 2 functions. Conditions: center and S = 0 together leave index 0 ([Mod] 1.1). b = 0 is 2 more functions. So the formal index is −2 functions [FORMAL]. Section 4 shows that such a count does not exclude solutions.

2.3 **Near flat space.**
> **Theorem 1 [PROVED].** *(i) Let g be C² and vacuum near a point O, and Φ a map with Φ(O) = O, Φ\*g = μ²g, 0 < μ < 1, all of whose orbits near O converge to O with dΦ_O of spectral radius < 1. Then g is flat near O.*
> *(ii) Without contraction this is false: ds² = 2du dv+dx²+dy²+h(u)(x²−y²)du² with K = x∂_x+y∂_y+2v∂_v.*
> *(iii) So a vertex as in (Z), or its echoing version, whose data on a slice slightly larger than P are close to flat data, is flat.*

*Proof.* (i) dΦ_O = μΛ, Λ a Lorentz map with boost factor e^β. Spectral radius < 1 gives β < |log μ|. The Weyl tensor satisfies W = μ^{−2n}(Φⁿ)\*W. A component of W contains at most two net boost factors. So |W| ≤ C(n)·μ^{−2n}μ^{4n}e^{2βn} → 0, C(n) polynomial. (ii) Direct. K vanishes on the line x = y = v = 0, which contains a generator of N. (iii) By Cauchy stability O is a regular point; use (i). ∎
- (iii) is [Bk] 3.4 with the missing contraction condition added: "homothety about a regular point ⇒ flat" is false without it.
- Fixed points of homotheties and plane waves: known (Hall; Schmidt, gr-qc/9404037; Eardley–Isenberg–Marsden–Moncrief 1986; read in abstracts and summaries).
- **Consequence:** nonflat smooth vertices are far from flat space. At first order there is no such vertex even before H is considered.

## 3. What can be proved from both cones

### 3.1 The identity
Let F = ½dK♭, τ₁ = R_{cdab}F^{cd}, τ₂ = R_{cdab}\*F^{cd} (2-forms), I₁ = F_{ab}F^{ab}, I₂ = F_{ab}\*F^{ab}.
> **Theorem 2 [PROVED].** *For each homothetic vacuum metric, up to orientation signs,*
>  dτ₂ = ±¼ i_K(R_{abcd}R^{abcd} vol), dτ₁ = ±¼ i_K(R_{abcd}\*R^{abcd} vol), dI_k = 2 i_Kτ_k.
> *Hence, under (Z) with a C² metric up to H, with positive measure dm = i_Kvol on Σ,*
>  (3.1) **∫_Σ|Riem|²dm = ±4∮_{∂Σ}τ₂, ∫_ΣRiem·\*Riem dm = ±4∮_{∂Σ}τ₁.**

*Proof.* The homothety preserves the connection, and its moment is ∇K = id+F. So d_∇F = ±i_KΩ, Ω = curvature form. Then d tr(FΩ) = tr(d_∇F∧Ω) = ±tr(i_KΩ∧Ω) = ±½i_K tr(Ω∧Ω). In vacuum the left and right duals of Ω agree, so \*F and \*Ω satisfy the same relations. This gives both lines. For I_k use dI = 2tr(F d_∇F). (3.1) is Stokes on the closed ball Σ. The restriction of τ to N is continuous, so N gives no term. ∎

- This is equivariant Chern–Weil theory for the flow of K. The components of the identity were checked exactly on Kasner (−1,2,2)/3, Kasner (−2,3,6)/7, and the twisted family of [Mod] 4.2 at ε = ½. The third metric has both integrands nonzero.
- With E, B relative to any observer, |Riem|² = 8(|E|²−|B|²), Riem·\*Riem is a multiple of E·B.
- *It differs from the charges of [Rep]:* it is a bulk integral with a boundary term, not a conserved charge.
- *Limit:* |E|²−|B|² has no sign. The Bel–Robinson and Maxwell currents J with K also give exact forms, but K is spacelike in E, so their integrands have no sign either.

### 3.2 Shear-free H
> **Theorem 3 [PROVED].** *Assume (Z), g ∈ C² up to H, and shear χ̂ = 0 on H (for example K null on H). Then both integrals in (3.1) are zero. If in addition Re(e^{iϑ}(|E|²−|B|²+2iE·B)) ≥ 0 on Σ for one constant ϑ, this real part is zero everywhere. If W is purely electric, or purely magnetic, for some choice of observer at each point, then g is flat.*

*Proof.* 1. As in [VV], Theorem 1 and Corollary 1 (applied to H): H is a round cone with affine distance r, K acts as scaling plus a conformal field Y of the sphere, α = β = ρ = ρ\* = 0 on H. The argument there is local on the cone. 2. Take S = {r = 1}. Codazzi for χ gives ζ = 0. Gauss gives trχ̲ = const. Codazzi for χ̲ gives β̲ = ±div χ̲̂. 3. On S, τ_k contains R_{12cd}F^{cd}. All curvature factors vanish except β̲, which multiplies F(L,e_A) = ∓χ(Y,e_A) = ∓Y_A. So τ₁, τ₂ restricted to S are ±β̲(Y), ±β̲(\*Y) times constants. 4. Y and \*Y are both conformal fields of the round sphere. So ∮div χ̲̂·Y = −½∮χ̲̂·(∇⊗̂Y) = 0. 5. A purely electric or magnetic W with |E|²−|B|² = 0 is zero. ∎

- *Compare with N:* a shear-free N gives flatness with no further hypothesis ([VV] Theorem 1). For H, I have only the balance law. **A full proof cannot come from a coercive estimate with ordinary constants:** the echoing scalar solution has flux number a₊ = 1.47·10⁻⁶ on H ([HL] Section 4), and it is far from flat. So "zero shear on H" is almost satisfied by a strong field in that model.
- Positivity of quasi-local mass on sections of H gives nothing. For shear-free H the first variation of ∫(H₀−|H|) into E is +½∫φ|χ̲̂|² ≥ 0, which is the permitted sign [FORMAL].

### 3.3 Smooth on both sides of the vertex
> **Theorem 4 [PROVED].** *Let g be C² and vacuum on a punctured neighborhood of O that is diffeomorphic to ℝ⁴∖0, and homothetic or discretely self-similar, contracting to O. Then ∫(|E|²−|B|²) = ∫E·B = 0 over a fundamental domain. If W is purely electric or purely magnetic, g is flat.*

*Proof.* The quotient is S³×S¹, orientable. ∇ is invariant under homotheties and descends. Its curvature lies in so(1,3). ∇ minus a multiple of (d log s)·id is a metric connection for s^{−2}g with the same curvature. So the two integrals are multiples of the Euler number (Chern; the Lorentzian case by Avez) and the first Pontryagin number of S³×S¹, computed from TM. Both are zero. For a homothetic metric it also follows from Theorem 2, with ∂Σ empty. ∎

### 3.4 Exterior alone
Let 𝒯 be the total inversion (t,x) → (−t,−x) of Minkowski space. It commutes with scaling and exchanges N and H.
> **Theorem 5 [PROVED for formal power series].** *Let g_ε = η+εh₁+ε²h₂+… be vacuum in E, with K = scaling, smooth up to N, and K null on N. Then, modulo gauge, h₁ and h₂ are smooth up to H, and K is null on H up to order ε².*

*Proof.* 1. The master functions of the even and odd parts of a rate-0 perturbation are r·F(x)Y_L, x = t/r, L ≥ 2, with (1−x²)F″+L(L+1)F = 0. The parts L ≤ 1 are gauge at this rate. Smooth at N means F = c(1−x²)P_L′(x). This is a polynomial, zero at x = ±1. 2. (1−x²)P_L′(x)Y_L is **odd** under 𝒯, and the second solution is **even**. The master functions transform as scalars under 𝒯: for the odd part, the two signs from time reversal and from the antipodal map cancel. So, after a smooth gauge change, 𝒯\*h₁ = −h₁. 3. g_ε and 𝒯\*g_{−ε} are vacuum and agree to first order. So D = h₂−𝒯\*h₂ solves the linear equations. D is odd under 𝒯, so by 2 it contains only the smooth solutions. 4. 𝒯\*h₂ is smooth at H, since h₂ is smooth at N. So h₂ = 𝒯\*h₂+D is smooth at H modulo gauge. The value of D on H is zero, so K stays null there. ∎

- This answers the second-order case of the question in 1.3 of [Mod] (Question 1 of 2205.11715): there is no obstruction at second order. The first-order modes are also in [Rep], 丑6, Proposition 4.
- *Third order.* For a scalar model with source S₃ the condition is ∫₋₁¹S₃P_L′dx = 0. Odd sources do not satisfy it in general. Hedgehog wave maps, F(N) = 0, amplitude ε: predicted F(H) = (64/105)ε³ = 0.60952ε³. Numerical: 0.61063ε³ at ε = 0.05, and the difference decreases like ε². Then sin2F(H) ≠ 0, and F has a term w log|w| at H. For vacuum the third-order integral is not computed.
- *Echoing or rotating exteriors.* If a component has degree −2+iω with ω ≠ 0 (period 2π/ω in log-scale, or K = scaling+rotation and nonzero azimuthal number), [HL] Theorem 2 gives α̲ ~ |w|^{−1+iω} with nonzero coefficient. So near flat space such an exterior is never C² on both cones, at first order [PROVED].

### 3.5 Horizon rigidity does not apply
- *Hypothesis.* Those theorems need a null hypersurface with θ = σ = 0. On H, area(Φ(S)) = μ²area(S) for spherical sections. So θ > 0 somewhere, and H is not a Killing horizon and not a compact Cauchy horizon.
- *Conclusion is also false locally.* The solutions (round, h) of 1.2, built from H, are smooth across H with K tangent to it, for arbitrary h. In general they have no Killing field.
- H/K is a null surface in the 3-dimensional quotient, except at the fixed generators of the flow on S². These exist by the index theorem. Smoothness at H is transported along H/K from repelling to attracting generators. So the condition b = 0 is global, not local.

### 3.6 Analyticity
In the open set where K is timelike the metric is analytic (elliptic equations). Through N, analytic regularity of smooth solutions is expected from results for operators of Keldysh type [not checked, drift not covered]. It would show that E is determined by P. It would not decide b = 0. On an analytic family of vertices b vanishes identically or on a thin set ([Mod] Theorem 4).

## 4. The barrier: smooth on both cones with gravity
**Model.** Einstein–SU(2) sigma model, hedgehog ansatz, coupling α, equations of [SN] 3.2 with λ = 1. In the variable w = 1/z: N is w = 1, t = 0 is w = 0, H is w = −1:
 (4.1) (A q F_w)_w = sin2F/(q(w²−1)), q = 1+α(w²−1)q²F_w², A(2−q) = 1−2α sin²F.
At w = ±1 a solution is smooth if and only if sin2F = 0. Otherwise F contains a term δ·log δ, δ = |w∓1|.

*Exact case α = 0:* F = 2arctan(r/(−t)) gives F(N) = π/2, F(H) = 3π/2. It is smooth on ℝ⁴∖O, by the time reflection F(−w) = 2π−F(w).

*Continuation of this solution [NUMERICAL]:*

| α | F(H)/π | sin2F(H) | min(1−2m/r) in E | H |
|---|---|---|---|---|
| 0 | 1.500 | 0 | 1 | smooth |
| 0.01 | 1.570 | −0.427 | 0.959 | logarithm |
| 0.03 | 1.797 | −0.957 | 0.863 | logarithm |
| **0.0418279** | 2 | 0 | 0.794 | **smooth**, 2m/r = 0 on H |
| 0.05 | 2.163 | 0.855 | 0.736 | logarithm |
| **0.0603770** | 5/2 | 0 | 0.642 | **smooth**, F_w(H) = F_w(N) = −1.16413, so symmetric under time reflection |
| 0.065 | 3.015 | 0.097 | 0.585 | logarithm |

- The roots do not change to 7 digits when the start distance from N changes from 10⁻⁵ to 3·10⁻⁶. The slope of F_w against log(1+w) agrees with the prediction (−0.489 at α = 0.03, 0 at the roots). [SN] and Bizoń–Wasserman give visibility for α < 0.0688; the table agrees (2m/r < 1).
- **Meaning.** Generic coupling destroys smoothness of H, and isolated couplings restore it. Vacuum has no coupling constant. So the vacuum problem corresponds to one point of such a family, and "no" is plausible but not automatic.
- **Time reflection.** If E has an isometry that exchanges N and H and reverses K, smoothness at N implies smoothness at H, without further conditions [PROVED, trivial]. So a proof must also exclude time-symmetric vacuum vertices.

**Corrections to earlier reports.**
1. [HL] Section 5 gives a₊ = O(α) for this model. In fact a₊ = 0: F is constant on each generator of H, so there is no flux.
2. [HL] Section 5 and [M] 2.6 state that the metric of the stable solution can be C² at H. For generic α the background has F_w ~ c log|w|, so Ric(∂_w,∂_w) is a multiple of αF_w² ~ log²|w|. **It is unbounded, and C² fails, although only logarithmically.** At the two couplings above this term is absent.

## 5. Discretely self-similar vertices

| result | survives? |
|---|---|
| Theorem 1, no vertex near flat space | yes |
| Theorem 2 and (3.1) | not in this form. There is no K. For a fundamental domain a boundary term on H of Chern–Simons type remains; not computed |
| Theorem 3 | open |
| Theorem 4 | yes |
| Theorem 5 | the zero-frequency part only. Nonzero frequencies destroy C² at first order (3.4) |
| Section 4 | the same type of barrier is expected. The echoing scalar solution itself has b ≠ 0 (published coefficient, [HL]) |

## 6. Consequences

6.1 **For [HL] 3.1, item 1, (S_C²).** It stays OPEN. For exactly self-similar Z, C² extension across H with 2a₊+|j|/2 < 1 requires **all** of:
 1. S = 0 on N and b = 0 on H (2+2 functions), and Z far from flat space;
 2. nonzero shear on N; K not null on N;
 3. nonzero shear on H, or both balance integrals zero with a Weyl tensor that is neither purely electric nor purely magnetic;
 4. if the extension continues to a smooth metric on the whole punctured neighborhood: both balance integrals zero.
6.2 **For statement R in [Bk] 4.1.** Exactly self-similar vertices with shear-free H and purely electric or magnetic curvature are removed from type (V) for C² extensions. Nothing else is removed.
6.3 **Not covered.** Asymptotically self-similar vertices: b(Z) ≠ 0 for the limit would need (NL) of [HL]. Vertices without self-similar limit: nothing. Lipschitz and L²-connection formulations: b does not enter (q ≥ 0), so nothing changes, even if the answer to the question were "no".

## 7. Controls

| control | result |
|---|---|
| Minkowski | all identities are 0 = 0. K = scaling+rotation or small boost permitted |
| Kasner (−1,2,2)/3 | analytic at N, hidden. All of t = 0 is singular, so there is no H, and (Z) fails. On P: ∫\|Riem\|²dm = (64/27)·34.0 ≈ 80.6 ≠ 0, balanced by the flux of τ₂ through N. So Theorem 3 without H would be false. *It is purely electric.* If it had a shear-free H, or a smooth continuation through O's future, Theorems 3 and 4 would exclude it |
| exact twisted family of [Mod] 4.2, [Rep] R2/丑7 | smooth homothetic with an analytic horizon. This horizon is a Killing horizon with θ = 0. Its generators are closed, they do not start at O, and K dilates its *noncompact* sections. So (Z) fails (sections of H are not spheres that contract to O). It is no counterexample. The identity of Theorem 2 holds there |
| plane waves | \|Riem\|² = 0, K vanishes on a generator. Theorem 1 (ii) |
| scalar field, self-similar and echoing | not vacuum. F is not a source-free Maxwell field (d\*F ~ Ric(K)), so Theorem 2 has additional terms. No contradiction with gr-qc/0304070 or Christodoulou 1994 |
| sigma model | same reason. Theorem 2 does not apply, and Section 4 shows that the conclusion fails with matter |
| rough vacuum solutions (1912.08478, 2204.09891) | not C² at N, so not covered. (3.1) probably still holds since only the restriction of τ to N enters [FORMAL] |

## 8. Strongest theorem and first unproved line

**Strongest theorem.** Theorems 2, 3, 4 together: *under (Z), the integrals of |E|²−|B|² and E·B over P∪E are boundary terms on H. They vanish if H is shear-free, and also if the metric continues smoothly through a full punctured neighborhood. In both cases purely electric or purely magnetic curvature implies flatness.*

> **First unproved line [OPEN].** *Let g satisfy (Z), smooth up to H, with regular center, and H shear-free. Then g is flat.*

The general question (H with shear) is one step further. What must be true for a proof:
1. It uses the vacuum equations, and not only energy conditions (Section 4).
2. It is nonperturbative: first and second order give no condition at H (Theorem 5), and the exterior alone is not rigid.
3. It excludes time-symmetric vertices. There the slice between N and H is a scalar-flat 3-metric with a homothety and with zero second fundamental form.
4. It connects the center with H. The only identity of this kind that I have is (3.1), and it has no sign.

**Smallest useful next problems.** (a) The sign or size of |E|²−|B|² for time-symmetric axisymmetric vertices without twist. There E·B = 0, and B = 0 on the symmetric slice, so Theorem 4 needs a region with |B| > |E|. (b) The third-order integral in Theorem 5 for vacuum, L = 2. (c) Continue the sigma-model solutions of Section 4 in a second parameter that leads toward vacuum, if one exists.

## 9. Prior work
*Searched on 30 December 2026:* seven web searches (one aimed at Physics Commons and Hexagon, nothing there; not queried directly); two arXiv abstract queries (no hits returned; weak evidence); Zenodo (one query, unrelated records); GitHub repositories (one query); text search in all 1976 markdown files of [Rep] (terms: Pontryagin, Chern–Weil, Gauss–Bonnet, wave map, plane wave, both cones; Chinese equivalents), one file read.

| source | relation |
|---|---|
| McIntosh, Gen. Rel. Grav. 1976 ([link](https://link.springer.com/article/10.1007/BF00763435)); review [gr-qc/9806048](https://arxiv.org/abs/gr-qc/9806048) | nonflat vacuum: K is neither null nor hypersurface-orthogonal. This is row 1 of 1.2 |
| Eardley–Isenberg–Marsden–Moncrief 1986 ([doi](https://doi.org/10.1007/bf01210929)) | homothetic vacuum rigidity with compact CMC slices or asymptotic flatness. The hypotheses exclude a vertex |
| Schmidt, [gr-qc/9404037](https://arxiv.org/abs/gr-qc/9404037); Hall | homotheties with fixed points, plane waves |
| [Rep], R2/丑6 | quotient equations; no conserved charges; first-order exterior modes smooth on both cones; states that rigidity must come from the center; conjecture of a lower bound for h, later withdrawn there |
| [Rep], R1/丑 | uses the Bizoń–Wasserman solutions as an obstacle to general principles; does not treat smoothness at H |
| Bizoń–Wasserman [gr-qc/0006034](https://arxiv.org/abs/gr-qc/0006034), [gr-qc/0201046](https://arxiv.org/abs/gr-qc/0201046) | the solutions of Section 4, "regular future self-similarity horizon" for small coupling (abstract). The logarithm at generic α and the two special couplings: not found, papers not fully read |
| An–Wu [2607.07134](https://arxiv.org/abs/2607.07134) | scalar field without symmetry: inextendibility in a Hölder class at H, by the background ([HL] Section 7) |

Not found: Theorem 2 for homothetic metrics, Theorems 3 to 5. **No claim of novelty**; Theorem 2 is a direct use of standard equivariant characteristic forms.

## 10. Points for a second reader
1. Theorem 3, step 1: the transfer of [VV] Corollary 1 (ii) (boost case) from N to H.
2. Theorem 3, step 3: the full list of terms in τ|_S (dual terms, signs).
3. Theorem 4: the Lorentzian Gauss–Bonnet statement for a metric connection with torsion of the form (d log s)·id.
4. Theorem 5, step 2: 𝒯-behavior of the master functions, and summation over L up to the cones. Step 1: gauge changes that are smooth at the cones.
5. Section 4: one code. The coupling values are reproducible under the start distance only.

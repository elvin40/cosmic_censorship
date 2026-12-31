# The set of continuations beyond the future cone of a singular vertex (2026-12-30)

One author (AI), no second reader. Scripts and logs: `continuations/family.py`, `family.log`, `flat_jump.py`, `flat_jump.log`.
Labels: **PROVED** (argument here, not refereed); **CITED** (statement read; "secondary" = read in another source); **COMPUTATION** (double precision, no error bounds); **CONDITIONAL**; **FORMAL**; **HEURISTIC**; **REFUTED**; **OPEN**.
[HL] = HORIZON_LOSS.md, [BC] = BOTH_CONES.md, [M] = MECHANISMS.md. MG = Martín-García–Gundlach, gr-qc/0304070. C94 = Christodoulou 1994. C99 = Christodoulou, CQG 1999 ("The global initial value problem and the issue of singularities").
Notation: O = vertex, N = past cone, H = future cone, w = transversal null distance to H, a₊, q = a₊/(1−a₊), b as in [HL]. Convention Ric = 2dφ dφ. "Exterior" = the region between N and H. "Continuation" = a solution to the future of H that agrees with the given one on H.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | Self-similar scalar solutions, 0 < k² < 1/3: the self-similar continuations form **a line** (one real parameter b⁺). Exactly one has a regular center. All others end at a timelike central singularity with 2m/r → −∞. None contains a trapped sphere | PROVED (Theorem 1) |
| 0.2 | So the set is not an interval with two extreme elements. The regular continuation divides the line. It is the **only** member with nonnegative mass | PROVED |
| 0.3 | All first derivatives agree across H for every continuation that is scale-bounded at O. The set opens only at the fractional order 1+q | PROVED, scalar field (Theorem 2); vacuum at an attracting generator with a₊ > 0, for Lipschitz metrics (Theorem 5) |
| 0.4 | **b is not a jump.** A smoother continuation needs b⁻ = 0, a condition on the interior side alone. "Left value = right value" is never an obstruction, because the right value is free | PROVED (3.1) |
| 0.5 | **For every self-similar scalar solution with a regular H, b⁻ ≠ 0, with one sign (b⁻ < 0).** No genericity is needed | PROVED (Theorem 3), checked for seven values of k² |
| 0.6 | The sign in 0.5 does not extend to echoing solutions by this proof | 3.4 |
| 0.7 | In the class of limits of regular spacetimes (m ≥ 0) the set collapses to one element, in the self-similar class | PROVED (Corollary 1) |
| 0.8 | "Some continuation has an incomplete null infinity" is not a good definition of nakedness | Section 4 |
| 0.9 | New handle on the open vacuum case: **none that closes it.** Two partial gains: a sign argument by reflection (0.5), and a selection rule (0.7) | Section 6 |

**Plain meaning.** Beyond the light cone of a visible singularity the equations do not fix the future. We described all self-repeating futures for the best-known example. They form a line, not an interval. Only one of them has no negative mass, and it is the one that nearby normal spacetimes can select. The damage on the light cone comes from the past side only, so no choice of future can repair it.

**Implication:** the comparison with |x| is correct in one point (a set of continuations) and wrong in the point that would help (matching left and right slopes). **Verdict: good for the spherical example, neutral for the full conjecture.**

---

## 1. Spherical scalar field: what is free

### 1.1 Known statements
- MG, abstract [CITED]: the solution beyond the Cauchy horizon "is not unique, but depends on a free function (the null data coming out of the naked singularity)"; "There is a unique continuation with a regular center"; the other self-similar continuations "have a central timelike singularity with negative mass".
- *Correction to the task text:* MG find a free periodic **function** Û_ε, not one parameter. One real parameter is the continuous self-similar case.
- MG, Section VI [CITED]: the regular one is "(probably unique)"; the exclusion of positive mass combines a perturbation argument and "a large number of numerical evolutions". So the MG statement is not a theorem.
- C94, p. 648 [CITED]: "No uniqueness can be claimed for the extension of the solution to the interior of the causal future of O; the extension which we have constructed is the only one which preserves self-similarity but there may exist other, non-self-similar extensions." Theorem 1 shows that "the only one" needs the words "with a regular center".
- C99, p. A30–A31 [CITED]: for all regular asymptotically flat data there is a generalized solution for all u ≥ 0. It "allowed the presence of singular points", and "the crucial question of uniqueness was left open".

### 1.2 Free datum
Take p ∈ H and the ingoing cone C̲_p from p to the future, with r as parameter. H gives r, m, φ at p.
> **Proposition 1 [PROVED, standard].** *Continuations near H∖O correspond one to one to functions φ on C̲_p with φ(p) given. For φ ∈ H¹ in r (finite flux) the set is an affine space.*

*Proof.* On C̲_p the mass solves a linear equation, with ζ = rφ_r along C̲_p:
 (1.1) dm/dr = ½(1−2m/r)ζ², m(r) = e^{P(r)}[m(p) − ½∫_r^{r_p}ζ²e^{−P}dρ], P(r) = ∫_r^{r_p}ζ²dρ/ρ.
Then solve the characteristic problem with data on C̲_p and H. In 1+1 dimensions it is well posed on both sides of C̲_p, as long as r > 0. ∎

- The data are an affine space, but the solution map is not linear. So "convex" has a meaning for the data only.
- *Test field in Minkowski space (exact):* rφ = g(v)+f(u), g is given on H, f(0) = −g(0) is given, and f is free for u > 0. **If the energy is finite on the slices t > 0, then f = −g.** *Proof.* Near r = 0 the energy density r²φ_r² contains (f+g)²/r². It is integrable only if (f+g)(t) = 0. ∎ With f ≠ −g the field has a source on the line r = 0. So the freedom exists only if the wave equation is not required on the central line.

### 1.3 The self-similar class
C94, (0.27): θ = rφ_r along outgoing cones, α = 1/β, s = log(−r/u),
 (1.2) α_s = −(1−k²)α²+[(θ+k)²+1−k²]α, θ_s = kα(kθ−1)+[(θ+k)²−1−k²]θ, 1/(1−2m/r) = 1+k²+(θ+k)²/(α−1).
Interior: α < 0. Exterior: α > 0. The cone is β = 0, θ = 1/k. On H, θ = −k and ζ = 1/k: the values of N with the two null directions exchanged (C94, p. 644). So the region beyond H is a **time reflection** of a solution of (1.2) with α < 0, and θ in (1.2) is then the quantity ζ on C̲_p.
With κ = k²/(1−k²), κ < 1/2 for k² < 1/3, each solution near the cone is
 (1.3) θ = 1/k + b|β|^κ + O(β), |β| ≈ (1−k²)|log(r/r_cone)|,
one for each b ∈ ℝ on each side (stable node with exponents k², 1−k²; C94, p. 623). Here κ = q at H.

> **Theorem 1 [PROVED].** *Let 0 < k² < 1/3. The self-similar continuations (same k) of a solution with regular H correspond to b⁺ ∈ ℝ. There is b_reg(k) such that, toward r = 0:*
> *(i) b⁺ = b_reg: θ → 0, m/r → 0, regular center (the reflected interior of C94);*
> *(ii) b⁺ > b_reg: θ → −k+√(1+k²); b⁺ < b_reg: θ → −k−√(1+k²). With θ₀ this limit, 1−2m/r ~ r^{−(1+θ₀²)} → +∞, so m → −∞. The singularity is central and timelike;*
> *(iii) in all cases 2m/r ≤ k²/(1+k²). So there is no trapped sphere, no positive-mass singularity, and no second self-similar horizon.*

*Proof.* 1. Follow (1.2) with decreasing s in α < 0. There −α_s = (1−k²)α²−[…]α > 0, so α increases. Its limit is 0, since a limit α < 0 would need a zero of a positive expression. 2. θ stays bounded, since −θ_s = −θ³+(lower order) for bounded α. 3. On α = 0 the equation is θ_s = θ[(θ+k)²−1−k²], with zeros 0 and θ_± = −k±√(1+k²). For decreasing s, (0,θ_±) are attracting: the linear rates in s are 2 for α and θ_±²+1 for θ. (0,0) is a saddle point: rates 1 and −1. Every orbit is bounded, and its limit set is invariant, in α = 0, and connected. So it converges to one of the three points. 4. Exactly one orbit in α < 0 converges to the saddle point. For k² < 1 it comes from the cone (C94, Propositions 1.2, 1.3). It divides α < 0 into an upper and a lower part. Upper orbits can only converge to θ₊, lower ones only to θ₋. By (1.3) the order of the orbits is the order of b. 5. Mass: along an outgoing cone 2λ_s = θ²−(e^{2λ}−1), e^{−2λ} = 1−2m/r. At θ_± (1.2) gives e^{2λ} → 1+k²−(θ_±+k)² = 0, so e^{2λ} ~ r^{1+θ_±²}. 6. e^{2λ} = 1+k²−(θ+k)²/(1−α) ≤ 1+k² for α < 0. A second horizon would need α → −∞ again, but −α increases with s (step 1). 7. Timelike: an ingoing ray satisfies ds/dt = β, t = −log|u|. β → −∞ exponentially, so both families of rays reach r = 0 after a finite change of t. ∎

- *Structure in the language of the question.* The set is an affine line in b⁺. There is no smallest or largest element, and no "maximal emission".
- *Mass is not monotone in b⁺ [COMPUTATION, k² = 0.2].* 2m/r at r/r_H = 0.9, 0.5, 0.1:

| b⁺−b_reg | 0.9 | 0.5 | 0.1 | end value of θ |
|---|---|---|---|---|
| −1 | 0.167 | −0.418 | −250 | −1.542659 |
| −0.1 | 0.0430 | 0.0553 | 0.162, then −3.2 at 0.03 | −1.542659 |
| **0** | 0.0252 | 0.0044 | 0.00012 | 0 |
| 0.1 | 0.0080 | −0.0498 | −0.423 | 0.648232 |
| 1 | −0.126 | −0.577 | −6.12 | 0.648232 |

 Near H some singular continuations have *more* mass than the regular one. So the regular one is not an extreme element of the mass either. Predicted end values: 0.648232, −1.542659.

- *Outside the self-similar class* other behavior exists. "No emission" (ζ = 0 on C̲_p) gives m = m(p) on C̲_p by (1.1), so a trapped sphere at r = 2m(p). It maximizes m on that one cone. It cannot hold on all cones, since then φ would be constant along all ingoing rays.

> **Corollary 1 (selection) [PROVED].** *A self-similar continuation that is a locally uniform limit (of r and m, for r > 0) of spherical spacetimes with m ≥ 0 is the one with regular center.*

*Proof.* m ≥ 0 passes to the limit. By Theorem 1 only b_reg has m ≥ 0. ∎ Spacetimes from regular data have m ≥ 0. So every self-similar limit of developments of nearby regular data, dispersing or collapsing, is the regular continuation.

- *Echoing case.* The same follows from the MG statement (all others have negative mass), with the level of that statement.
- *The correct analog in convex analysis* is not the interval of all supporting slopes. It is the set of limits of derivatives from nearby regular points (limiting subdifferential). This set has at most one element here. **So |x| is the wrong model: nearby regular solutions do not give two different limits.**
- *Both sides of the threshold.* A black hole of mass δ → 0 in the weak field on H grows by dm/dv ~ c a₊m²/v², so m = O(δ) for small a₊, and the limit is again the regular continuation [HEURISTIC].

### 1.4 Regularity at H
> **Theorem 2 [PROVED].** *Let Ω = 1 on H, u regular at H, r → 0 and r r_u → 0 at O along H. Let φ_u have one-sided limits at H. Then r_u is continuous across H, and the jump J = [rφ_u] is constant on H. If on H μ/(1−μ) has the positive mean a₊ in log r and rφ_u/r_u is bounded near O from both sides, then J = 0.*

*Proof.* On H, ∂_v(r r_u) = −Ω²/4 with the same right side for both sides; the constant of integration is 0. ∂_v(rφ_u) = −r_uφ_v, so [rφ_u] is constant. Also ∂_v log|r_u| = (μ/(1−μ))r_v/r. So |r_u| = r^{a₊} up to bounded factors, and [rφ_u/r_u] = J/r_u is unbounded at O unless J = 0. ∎

- So the first derivatives agree for all scale-bounded continuations. MG state the same: U₀ "is the same function" on both sides.
- The set is visible in rφ_u/r_u = (regular)+b^±(…)|w|^q. For the scalar field this concerns the second derivative of φ and the first derivative of the curvature. The curvature itself is continuous (MG, 4.3).
- *Echoing case:* b^± are periodic functions of log|w|. b⁻ is fixed by the exterior, with size about 0.25 (value as read in [M]). For the regular continuation, the leading-order formula of MG gives size 1.38·10⁻³ [COMPUTATION from published V_f]. So the regular continuation has a jump in b, and the exterior side gives almost all of it.

## 2. The matching quantity for the self-similar family

> **Theorem 3 [PROVED].** *Let 0 < k² < 1/3. (i) An exterior with coefficient b at N has a regular H only if b < 0. (ii) Then its coefficient at H satisfies b⁻ < 0. So φ is not C^{1,γ} at H for any γ > κ, for every self-similar solution with a regular H, whatever its interior is.*

*Proof.* (i) On the line θ = 1/k, (1.2) gives θ_s = (1/k)[(1/k+k)²−1−k²] = (1+k²)/k³ > 0. So θ > 1/k is preserved, and H (θ = −k) is not reached. In (1.3) the term O(β) is (1+k²)β/(k³(1−2k²)) > 0 for b = 0 (C94, (2.13b)). So b ≥ 0 implies θ > 1/k at the start. (ii) Time reflection exchanges N and H and maps an exterior with regular H to another one, with the same k. It exchanges b and b⁻. Apply (i). ∎

- This gives also: every self-similar solution with regular H is not smooth at N from outside (known in the project: CHRISTODOULOU_1994.md, 4.5).
- *Interval.* The exteriors with regular H are an open **interval** (b₋,b₊) (C94, Theorem 3.1). The two end points are the exteriors with a singular null cone. Outside the closed interval, trapped spheres form. So the picture "interval with two extreme elements" is correct at **N**, not at H.
- *The map b ↦ b⁻* is an involution of (b₋,b₊) onto itself. [COMPUTATION: F(F(b)) = b to 10⁻⁴; the reflected orbit satisfies (1.2) to 10⁻⁵ or better.] Its fixed point is a time-symmetric exterior.

| k² | b₋ | b₊ | b_reg (value for the regular center) |
|---|---|---|---|
| 0.05 | −5.7832 | −3.9143 | −4.6927 |
| 0.10 | −4.5218 | −2.8674 | −3.4566 |
| 0.15 | −3.9209 | −2.5785 | −2.8901 |
| 0.20 | −3.5459 | −2.6111 | −2.4627 |
| 0.25 | −3.4058 | −2.9301 | −1.9536 |
| 0.30 | −3.7721 | −3.6775 | −1.0787 |
| 0.32 | −4.1967 | −4.1809 | −0.5044 |

- *Jump.* M = b⁻−b_reg vanishes for one exterior if k² < 0.1867, and for none if 0.1867 < k² < 1/3 [COMPUTATION]. Where M = 0, φ is still not C^{1,γ}, γ > κ: the term is b|w|^κ on both sides. **So M = 0 does not give a smoother continuation. The relevant number is b⁻.**

## 3. Use for strong censorship

### 3.1 One-sided quantities
Let the class be "φ (or the metric) has order higher than 1+q at H".
- A continuation in this class exists only if b⁻ = 0. If b⁻ = 0 (and the other fractional terms vanish), the right side can be chosen with b⁺ = 0, away from O, by Proposition 1 or its vacuum form. So existence is a condition on the left side only [PROVED for the scalar field away from O].
- *Analog on the line:* a convex function on [0,1] with left slope +∞ at the end point, such as −√(1−x). The set of slopes at 1 is empty, whatever happens on the right. So b⁻ says that the one-sided derivative of order 1+q does not match any smooth jet. It is **not** a jump b⁻−b⁺.
- A jump condition appears only if the continuation is prescribed, for example regular center: then M = b⁻−b_reg.

### 3.2 Energy or mass functionals
- (1.1): mass drop D(r) = m(p)−m(r) ≥ 0 on C̲_p while 1−2m/r > 0, with equality only for ζ = 0. So D has a sign.
- At H itself, D = 0 and ζ is continuous (Theorem 2). So D and its first derivative ½(1−2m/r)ζ² are the same for all continuations. The first difference has order 1+q. So Bondi or Hawking mass gives no matching condition of lower order than b.
- In vacuum the Bondi mass loss has the same sign, but Hawking mass is not monotone without conditions on the cone.

### 3.3 Where a real matching condition exists: at N
Christodoulou's instability proof contains one. C99, p. A34 [CITED]: in the remaining case the integral J along N (interior data, built from ζ) "is convergent and its value is equal to the value of θ" at the intersection of N with the initial cone. He calls it a "resonance condition". If it fails, trapped spheres form.
- So at N: left value = J(interior), right value = θ (exterior datum), and the difference is amplified by the blueshift. This is the form M(Z) = 0 of the question, with M linear in the exterior datum, and it gives codimension one. It is known.
- At H the same difference is J/r_u (Theorem 2): it is largest at O and is weakened along H. So H has no amplification.
- For *smooth* data the difference at N is zero at every integer order. So this condition gives nothing for smooth data, the open case.

### 3.4 Monotonicity in the amplitude s
- *Can the ordering give a sign of b⁻?* No, not directly. The vertex exists at one value of s only. For s ≠ 1 there is no H and no b⁻. The ordering "K nondecreasing in s" compares K at fixed labels.
- *What it gives.* If K(y,v;s) is nondecreasing in s on an interval at a label, then the two limits s → 1∓ exist there, with K(1−) ≤ K(1+) (values in [−∞,∞]). The interval [K(1−),K(1+)] is a subdifferential in the exact sense: of ∫K ds at s = 1. At labels before H both limits agree by Cauchy stability. Beyond H the length of the interval measures whether dispersing and collapsing approximations select different continuations [CONDITIONAL on the ordering, which is proved for weak data only]. Section 1.3 suggests length 0. This does not concern b⁻.
- *Sign in the echoing case.* The proof of Theorem 3 needs a fixed value θ = 1/k on the cone and an invariant region of a planar system. In the echoing case θ on the cone is a periodic function with zero mean, and b⁻ is a function with zero mean on the period of φ (φ changes sign after half a period). So no sign is possible for b⁻ itself. "b⁻ ≢ 0" by reflection would need: *an echoing exterior, with φ odd under half a period, that is smooth at both cones does not exist.* This is the question of [BC] for the scalar field.
 - *Test field [PROVED]:* for rφ = g(v)+f(u) with φ echoing of rate 0, smoothness at N and at H forces g and f to be linear, so φ = c₁+c₂t/r. If φ changes sign after half a period, as in the known echoing solution, then φ = 0. So the statement holds in the weak-field limit with this symmetry.
 - *The symmetry is needed:* the Roberts solution (k = 0) is a nonlinear form of t/r and is smooth at both cones. It has a₊ = 0.
 - Nonlinear: OPEN.

### 3.5 Genericity
In the self-similar scalar class b⁻ ≠ 0 always, so there is no exceptional set at all. In general the statement remains "b⁻(Z)+Σc_jb(h_j) ≠ 0 generically", as in [HL], Theorem 4. The interpretation as a jump is refuted (3.1), and no convexity of b⁻ in the data was found.

## 4. Weak censorship

1. *Definition.* Nakedness is a property of the maximal development: its null infinity is incomplete (C99). No continuation is needed. C99, first kind of example: "future null infinity is incomplete and the point O is a naked singularity".
2. *Regular-center continuation.* The generalized solutions exist for all u ≥ 0 with u normalized as proper time at infinity [CITED, C99]. So a continuation in that class has complete null infinity. That each naked example continues to exactly the regular one of Theorem 1 as a generalized solution is plausible, not checked: C99 says that uniqueness was open there.
3. *Test field.* f is free in u > 0. If f is smooth for all u, the field exists for all u. If f has infinite flux ∫f′²du at a finite u₁, the solution ends at u₁. So the set contains members of both kinds, for every g [PROVED for the test field; same construction expected with gravity through (1.1)].
4. *Singular self-similar continuations* have a negative-mass singularity that is visible for all u > 0. Completeness of their null infinity, after truncation, was not proved here.
5. **So "the set of continuations contains one with incomplete null infinity" is true for trivial reasons and does not define nakedness.** The version "all continuations have incomplete null infinity" is false. A useful third notion: *the set of limits of developments of nearby regular data.* If it has one element with complete null infinity, a far observer has a determined future although the maximal development ends. For the scalar field this is supported by Corollary 1. It would be a weaker form of predictability, and not weak censorship in the sense of C99.

## 5. Vacuum, no symmetry

### 5.1 Free data and constraints
Choose a section S_p of H and the ingoing null hypersurface C̲_p from it.
- *Free:* the conformal class of the induced metric on sections of C̲_p, that is the shear χ̲̂: two functions of (w,ϑ) for w > 0. *Given on S_p by H:* the metric, χ, the torsion η, trχ̲.
- With H as the second hypersurface, the solution exists near H∪C̲_p [CITED, Rendall, Luk; low regularity in w: Luk–Rodnianski 1209.1130]. Toward O the existence time shrinks with the distance from O.
- *Transport along H* (L affine, up to constants and signs): ∇_Ltrχ̲+trχ trχ̲ = −2K+2div η+2|η|²; ∇_Lχ̲̂+½trχχ̲̂ = ∇⊗̂η+η⊗̂η−½trχ̲χ̂; ∇_Lα̲+½trχα̲ = E.

| quantity | across H |
|---|---|
| induced metric, χ, β, ρ-type terms built from H | fixed by H, continuous |
| trχ̲ | jump × (area density) is constant on each generator |
| χ̲̂ | if [trχ̲] = 0: 𝒟[χ̲̂] is parallel, 𝒟 = (area density)^{1/2}. This is an impulsive wave |
| α̲ | if χ̲̂ is continuous: 𝒟[α̲] is parallel. Otherwise a point mass at w = 0 |

> **Theorem 5 [PROVED under the hypotheses].** *Let H be homothetic with an attracting generator with numbers a₊ > 0, j ≤ 0 ([HL] 1.2). Let a continuation be Lipschitz at H, with a one-sided limit of χ̲̂ that has scale-invariant size near O along that generator, and with [η] = [trχ̲] = 0. Then [χ̲̂] = 0 there.*

*Proof.* Scale invariance: under the homothety (w → μ²e⁻¹w, e = μ^{1+a₊}) the frame component of χ̲̂ scales by e/μ², and 𝒟 scales by μJ^{−1/2}. So 𝒟χ̲̂ has rate μ^{a₊−j/2}. Since a₊−j/2 > 0, 𝒟χ̲̂ → 0 at O on both sides. The jump is parallel, so it is zero. ∎
- [trχ̲] = 0 follows in the same way: 𝒟²trχ̲ has rate μ^{1+a₊−j} → 0. For [η] I assume the statement.
- *Meaning.* A self-similar vertex with a₊ > 0 cannot emit an impulsive gravitational wave along H. For a₊ = 0 = j scaling permits it.
- The first free term is again fractional: χ̲̂ = (determined)+b^±(ϑ,log|w|)|w|^q, α̲ ~ b^±|w|^{q−1}.

### 5.2 Structure statement
> **Conjecture.** *Let Z be a homothetic or echoing vacuum vertex with a₊ > 0 at the attracting generators. (i) The self-similar continuations up to the center are parametrized near H by b⁺, two functions on the orbit space of the homothety on pairs (ϑ,w). (ii) If the scale-invariant size of the data on H is small, exactly one continuation is regular away from O. (iii) Every limit of developments of nearby smooth data is this one.*

- (i) is a function count [FORMAL]. (ii) is a cone problem with data of critical regularity. For the count: center conditions = two functions, so index 0 [FORMAL]. (iii) replaces Corollary 1. **The proof of Corollary 1 has no vacuum form at present**, because no quasi-local mass is known to be nonnegative for regular data and negative for all other continuations.
- C² across H requires b⁻ = 0, as in 3.1.

## 6. Verdict

| part of the idea | result |
|---|---|
| there is a set of continuations | correct; described completely in the self-similar scalar class |
| it is an interval between two extreme elements | REFUTED at H (a line with a regular dividing element). Correct at N for exteriors |
| the interior fixes one end point, and matching decides regularity | REFUTED: b⁻ is a condition on one side |
| matching condition at N | correct and known (Christodoulou), not usable for smooth data |
| convexity gives a sign of M | in the self-similar scalar class a sign holds, by reflection and an invariant region, not by convexity |
| usable new handle on the open vacuum case | **no** |

**What is new for the project.**
1. *Reflection argument.* If "smooth from outside at N" excludes a regular H in some class, then b⁻ ≠ 0 in the time-reflected class. So a statement at H can be replaced by a statement at N, where more is known. For smooth vacuum vertices N is smooth, so the class needed is: exteriors that are smooth at both cones ([BC]). The reflection changes nothing for this class.
2. *Selection rule.* Physical continuations are limits of regular ones. For the scalar field, m ≥ 0 selects one.

> **First unproved line [OPEN].** *An echoing spherical scalar exterior, with φ odd under half a period, that is smooth at N and has a regular H is not smooth at H* (b⁻ ≢ 0). It holds for the published solution by its computed coefficient, for the test field by 3.4, and for continuous self-similarity by Theorem 3.

For vacuum the first unproved line is unchanged: [HL], Section 6.

**Smallest useful next problems.** (a) The line above for small amplitude of the cone data, by perturbation from the test field. (b) Part (ii) of the conjecture in 5.2 for the spherical scalar field: uniqueness of the regular continuation for data on H with small variation on each dyadic interval. Bounded-variation theory does not apply directly, since the total variation near O is infinite.

## 7. Prior work
*Searched on 30 December 2026:* five web searches; one arXiv abstract query (six records); Zenodo (one query completed, unrelated records; a second one failed); GitHub (the queries returned nothing usable). Hexagon and Physics Commons were not queried. Read: MG (source text, Sections III, V, VI, conclusions, appendix on the Roberts solution); C94 pp. 644–649 and the project notes on the whole paper; C99, passages.

| source | relation |
|---|---|
| MG, gr-qc/0304070 | the set in the echoing case; free function; negative mass of all others (partly numerical) |
| C94, C99 | regular continuation; non-uniqueness remark; exterior classification; condition at N |
| Christodoulou, Commun. Math. Phys. 106 (1986) 587, 109 (1987) 591 | generalized solutions; a uniqueness theorem "a generalized solution is an extension of a classical solution" (secondary: search summary) |
| Roberts solution (MG, appendix) | k = 0 in φ = χ−k log(−u). r² = ¼[(1−p²)v²−2uv+u²]. The mass changes sign with uv: beyond H it is negative, and u = (1−p)v is a timelike singularity for 0 < p < 1. This is the same type as (ii) of Theorem 1. On H, φ is constant and m = 0. So the self-similar continuations are again a line (p′ ∈ ℝ), and p′ = 0, Minkowski space, is the regular one. There ζ jumps at H. Theorem 2 permits this because a₊ = 0. The past of O has no regular center |
| Biernat–Bizoń 1101.0713; Germain–Ghoul–Miura | harmonic map heat flow: continuation after blow-up by expanding self-similar solutions, unique or not (secondary: search summaries) |
| An–Wu 2607.07134 | scalar field without symmetry, quantitative inextendibility at H (abstract) |
| Ori–Piran, Nolan (fluids, Vaidya, dust) | not opened for this report |

Not found: Theorem 1 as a theorem (the phase plane is Christodoulou's; Brady gr-qc/9409035 may contain parts, not opened), Theorem 3 (ii), Corollary 1. **No claim of novelty.**

## 8. Points for a second reader
1. Theorem 1, step 4: b_reg lies in the family (1.3) for all k² < 1/3, and the order of orbits near the node.
2. Theorem 3 (ii): the reflected orbit has the same k, and its coefficient b is b⁻ up to the positive normalization. Checked numerically only through the orbit equation.
3. Theorem 2 with φ echoing: "bounded" is used, not periodicity.
4. Theorem 5: the hypothesis [η] = 0.
5. Section 4, item 2: the normalization of u and the class of generalized solutions.
6. The window computation has one code. The equation residual and F(F(b)) = b are internal checks.

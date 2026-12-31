# One combined chain for weak and for strong cosmic censorship (2026-12-30)

One author (AI), no second reader. Script and log: `combine/reciprocity.py`, `combine/reciprocity.log`.
Levels: **PROVED** (argument here, not refereed); **GIVEN** (proved in the named project file, not checked again here); **CITED** (published, identifier given); **CONDITIONAL**; **COMPUTATION**; **OPEN**; **REFUTED**.
[Geo], [Dyn], [Top], [Prob] = IDEA_GEOMETRIC, IDEA_DYNAMICS, IDEA_TOPOLOGY, IDEA_PROBABILITY. [Red] = FULL_WCC_REDUCTION, [Rev] = REVIEW_WCC_REDUCTIONS, [Loc] = LOCAL_DENSITY, [Den] = SCC_DENSITY, [Bk] = SCC_BACKWARD, [Min] = MINIMAL_CHAIN, [HL] = HORIZON_LOSS, [M] = MECHANISMS, [VV] = VACUUM_VERTEX, [Eps] = EPS_REGULARITY.
[2+2] = TWO_PLUS_TWO, [HD] = HIGHER_DIM, [RevG] = REVIEW_IDEA_GEOMETRIC. These three were completed during this work and are used below. RELAX, LYAPUNOV, and VERTEX_SEARCH had only section titles.

## 0. Result in short

1. **Neither conjecture is proved.** Both chains stop at (C), then at (S).
2. **The combination gives something that no field gives alone.** The earlier plans need to know the *outcome* of an instability: hidden, dispersed, earlier, or later. This is not necessary.
   - *Category version* (Theorem 2): given compactness, for generic data in an open bad set the limit set is stable under all small data perturbations. One perturbation that changes the limit set by a fixed amount gives a contradiction, also if the new solution is naked again.
   - *Measure version* (Theorem 1): along a line of data, a power law with a non-polynomial leading term can hold only on a set of amplitudes of measure zero. This removes the sign condition and the rate condition λ > ς/2 of [Loc] 3.6. It needs no compactness.
3. **Pairing and horizon coefficient** (Theorem 3): b(ν)·b(−2−ν) = 1 + a(ν)·a(−2−ν). So |b| ≥ 1 on the line Re ν = −1. The identity does not show b ≠ 0 at a mode. [2+2] Theorem 4 has the same identity, found separately.
4. **The dual solution of the pairing cannot see the horizon.** It vanishes outside the past cone. This refutes one of the proposed combinations in its direct form.
5. **Verdict (Section 7).** Each open link is strictly weaker than the conjecture, in the sense of 1.1. All open links together imply it. For (C) in the unbounded branch and for (S), no method exists.

---

## 1. The two chains

### 1.1 What "strictly weaker" can mean
The open links of a valid chain together imply the conjecture. So only single links can be weaker. I call a link strictly weaker if there is a model, of the same general type, in which the link holds and censorship fails. The model is named in each case. This shows that the link alone does not give the conjecture. It does not show that the link is easy.

### 1.2 Weak censorship
Definition of completeness: Christodoulou 1999. "Bad" = Λ < ∞ ([Red] 1.2).

| no. | field | exact statement | status | weaker than the conjecture? |
|---|---|---|---|---|
| W1 | category | generic completeness ⇔ density ⇔ no open bad set | GIVEN ([Red] Theorem A, with the repairs in [Rev]) | – |
| W2 | geometry at infinity | for generic data of an open bad set, null infinity is lost only through a visible past set with compact trace | OPEN; reduced in S1_SCRI Theorem 2. False for general matter with the dominant energy condition | yes: in spherical symmetry with the sigma model an extension principle gives this link, and censorship fails there |
| W3 = **(C)** | geometric analysis | in each open bad set there is a **nonmeagre** set of data with a visible past set whose rescalings have finite scale-invariant norm Q and end in a compact state space 𝒦 (3.1) | OPEN. One number, Q < ∞ or Q = ∞. Uniform bounds are not needed (Proposition 5) | yes: it holds near the stable naked sigma-model solution |
| W4 | geometry | 𝒦 contains no flat germ and no trapped germ; each invariant measure has shear ≥ c > 0 and gain = 1 + loss | PROVED given (C) (Proposition 6), from [Geo] Theorem A, [Eps], [Red] 3.2 | – |
| W5 | topology of flows + category | for generic data in the bad set, the limit set is stable under all small data perturbations (Theorem 2) | PROVED given (C) | – |
| W6 = **(S)** | dynamics, vacuum equations | for each nonflat untrapped limit set in 𝒦 there are arbitrarily small smooth data perturbations after which no limit set near it exists | OPEN | yes, with two models, neither a theorem on vacuum in 3+1. (a) Vacuum in dimension ≥ 5: all computed smooth naked vertices with regular center are unstable, but simulations report visible singularities for open sets of data by pinch-off of horizons ([HD] 6; numerical, cited there). (b) The accelerating body of S1_SCRI Section 4: no vertex, and null infinity is lost |
| W7 | – | W5 and W6 contradict each other, so there is no open bad set | PROVED given W1 to W6 | – |

**First open link:** W2 in logical order. The first open link of the *local* problem is (C).

### 1.3 Strong censorship

| no. | field | exact statement | status | weaker than the conjecture? |
|---|---|---|---|---|
| T1 | category, measure | inextendibility follows from the density statement D on tidal integrals. If extendible data are not meagre, there is an open set U in which most seeds have J ≤ K | GIVEN ([Den] Theorems 1, 2; [Bk] Theorem 4) | – |
| T2 | geometric analysis | no spacelike contact of positive measure for generic data | C² class: GIVEN from the bounded L² curvature theorem (1204.1767; [HL] Theorem 5). C⁰∩W^{3,2}: GIVEN (FULL_SCC_REDUCTION, Corollary 5). Class "C⁰, Γ ∈ L²": OPEN | yes: it says nothing about null contact |
| T3 | – | dichotomy on one number: the diameter of the trace of the past of the contact point, finite or infinite | PROVED (definition) | – |
| T4 = **(C)** | geometric analysis | finite diameter: compactness as in W3, for past sets that end at a vertex of the horizon. Past-complete generators with compact trace are not covered (6.2) | OPEN | yes, as W3 |
| T5 | flows + category | as W5 | PROVED given T4 | – |
| T6 = **(S)** | dynamics | as W6, for limit sets with a regular future cone. In the C² class a weaker condition is sufficient: a mode with ν < 1−2a₊−\|j\|/2 and b ≠ 0 ([HL] 3.1) | OPEN | yes, as W6 |
| T7 | probability + dynamics | infinite diameter: a continuous functional F on the data, F ≠ 0 ⇒ inextendible; at each zero of F some perturbation from a countable list gives F ≠ 0 for all small amplitudes; extremal horizons form a null set (Proposition 8) | OPEN; the analog is a theorem in the charged spherical model ([Prob] 5.1 from 1702.05715, 1702.05716) | yes: in that model the link holds, and it says nothing about local naked singularities |

**First open link:** T2 in class "C⁰, Γ ∈ L²"; in the C² class T4.

### 1.4 Control examples

| link | stable naked sigma-model solution | Kasner (−1,2,2)/3 | K = 1/3 scalar solution | Minkowski | Kerr |
|---|---|---|---|---|---|
| W4 | the energy condition holds, but the vacuum identity gain = 1 + loss fails. Vacuum is used | excluded from 𝒦, since trapped | excluded, trapped outside N | excluded, flat | no vertex |
| W5 | holds: the limit set is that solution and it is stable. **No contradiction, as required** | not in 𝒦 | not in 𝒦 | not in 𝒦 | – |
| W6 | **false.** So W6 must use vacuum | has the growing mode 2/3, not needed | no growing mode, not needed | not needed | – |
| Theorem 1 | only the time shift, a linear law: polynomial, **no contradiction** | law of type (2.2) below | – | – | – |
| Theorem 3 | b = −50.406 reproduced at the slowest mode | no future cone | no future cone | product of the b = 1 | no vertex |
| T7 | – | – | – | – | Kerr is a zero of F, isolated on lines if (V2) of [Prob] holds |

---

## 2. Combination 1: measure on lines + growing mode + continuous functional

**What is combined.** [Prob]: a countable list of directions, null sets on lines. [Dyn]: a growing mode of rate λ gives departure at scale |ε|^{1/λ}. Owner's link (ii): replace "naked" by a real functional, for example arctan Λ_R, or ∫min(J,K) for strong censorship.

### 2.1 Theorem 1 [PROVED]
> *Let I be an interval, f: I → ℝ a Borel function, and E ⊂ I a measurable set. Suppose that for each s ∈ E, as t → 0,*
>  (2.1) f(s+t) = P_s(t) + φ_s(t) + o(|t|^p), φ_s(t) = |t|^p Ψ_s^±(log|t|), ± = sign of t,
> *with p = p(s) > 0, P_s a polynomial of degree < p, and Ψ_s^± smooth and periodic with period Δ(s) (or constant). Let the data in (2.1) depend measurably on s. If φ_s is not a polynomial for every s ∈ E, then |E| = 0.*

*Proof.* Suppose |E| > 0.
1. By the theorems of Lusin and Egorov there are a compact K ⊂ E, |K| > 0, on which p ≤ b, the degree of P_s is ≤ b, s ↦ (p,Δ,Ψ_s) is continuous (C^m topology, m > b+1), and the remainder is ≤ η(|t|)|t|^{p(s)} with one function η → 0. Let s be a density point of K, p = p(s).
2. For r → 0 choose s′ = s+rε_r ∈ K with ε_r ∈ [1,2] and ε_r → ε₀ along a subsequence. Expand f(s+r(ε_r+u)), |u| ≤ 4, at s and at s′. Divide by r^p. Put ρ_r = r^{p(s′)−p}. Then
  |ε_r+u|^pΨ_s(log r+log|ε_r+u|) = Q_r(u) + ρ_r|u|^{p(s′)}Ψ_{s′}(log r+log|u|) + o(1) + o(ρ_r), Q_r a polynomial of degree ≤ b.
3. On a further subsequence the two phases converge. Write φ^θ for φ_s with the phase shifted by θ; φ^θ(t) = e^{−pθ}φ_s(e^θt).
  *Case ρ_r → ρ₀ < ∞.* The polynomials Q_r are bounded, so they converge. Hence φ^θ(ε₀+u) = Q(u)+ρ₀φ^{θ′}(u). The right side is C^m at u = −ε₀ ≠ 0. So φ^θ is C^m at 0. By φ^θ(e^{Δ}t) = e^{pΔ}φ^θ(t) and Taylor's formula with m > p, φ^θ is a monomial of degree p, or 0. So φ_s is a polynomial, a contradiction.
  *Case ρ_r → ∞.* Divide by ρ_r. Then φ^{θ′} is a polynomial, the same contradiction. ∎

- p may take a continuum of values. No lower or upper bound on p is needed.
- *Excluded exceptions:* p an integer and φ_s = ct^p. The shift of the singular time gives p = 1 and φ = ct. **So the time shift is removed automatically.**
- Classical relatives: theorems on pointwise Taylor expansions (Calderón–Zygmund). I did not search for this exact form. No claim of novelty.

### 2.2 Corollary for data [PROVED]
> *Let X be a separable Fréchet space of free data, h_1, h_2, … a list in X, and B the bad set (Borel). Suppose that for each x ∈ B some h_n has one of these properties: (a) the good amplitudes s have positive upper density at s = 0; (b) one of countably many Borel functionals J on X has the form (2.1) along x+th_n, with φ not a polynomial, and with coefficients that are Borel functions of x. Then B is shy. If the good set is a G_δ, it is also residual.*

*Proof.* (a) is [Prob] Theorem 2.1. In case (b) the set meets each line parallel to h_n in a null set by Theorem 1. Fubini, as in [Prob] 2.1. A shy set has empty interior, so the good set is dense. ∎

**Law from a growing mode.** With rate λ and conversion exponent ς ([Loc] 3.6), J(x+εh) = (smooth part) + |ε|^{ς/λ}Ψ_±(log|ε|). This is (2.1) with p = ς/λ. The law itself is a hypothesis.

| | [Loc] 3.6, (E) | Corollary 2.2 |
|---|---|---|
| rate | λ > ς/2 | any λ > 0 |
| sign | loss earlier on average | none |
| slow modes, for example 2/3 | only if ς < 4/3 | included |
| conclusion | residual, Hilbert class | shy and residual, Fréchet space |
| necessary structure | an estimate (3.6) on an open set | the exact leading law at almost every bad amplitude |

So under a power law the first unproved line (E) of [Loc] is replaced by a weaker one. Without an exact law, (3.6) stays more general.

**Exact example of a law without outcome.** In Bianchi II vacuum the final Kasner parameter is u−1 for each twist amplitude ε ≠ 0 and u for ε = 0. The new state is again a Kasner state. A label with this behavior has isolated exceptional amplitudes, although "the outcome is again of the same type".

### 2.3 The direction can always be taken from a countable list [PROVED]
*Let ℓ_x ≠ 0 be a continuous linear functional on X for each bad x (for example ω(h\*,·), [Dyn] Theorem 2). Let {h_n} be dense in X. Then ℓ_x(h_n) ≠ 0 for some n.* (Otherwise ℓ_x = 0 by continuity.) So the uncountable family of dual functionals, which is the problem in [Prob] 2.5 and [Dyn] Section 4, item 3, is no obstacle **at the linear level**.

### 2.4 First failing line
"A growing mode of the limit gives the law (2.1) for a functional of the data." This needs a nonlinear theorem at the departure scale. It is false for chaotic limit sets: the dependence on ε can be of Weierstrass type, with no leading law. It is false for a stable limit, as it must be.

---

## 3. Combination 2: compactness + attractors + category

### 3.1 Setting
𝒪 = an open set of bad data. 𝒦 = a compact metric space of rescaled germs, with a continuous semiflow Φ_s (evolve and rescale). Γ(x) = the set of ideal end points p, in a fixed compact set, whose rescaled orbits are in 𝒦 for all depths ≥ s₀ and which are not regular points. Assume that Γ has a closed graph and that (x,p) ↦ germ is continuous on the graph ([Dyn] Proposition 1 gives this from Cauchy stability and an ε-regularity statement). C(x,p) = the chain component of Φ that contains the limit set ω(x,p).

### 3.2 Theorem 2 [PROVED, given 3.1]
> *There is a residual set G ⊂ 𝒪 with this property. Let x ∈ G, p ∈ Γ(x), V a neighborhood of C(x,p) in 𝒦, and B a neighborhood of p. Then for all data y near x there is q ∈ Γ(y)∩B with ω(y,q) ⊂ V.*

*Proof.*
1. A compact metric semiflow has countably many attractors A_1, A_2, … (Conley; semiflows: Hurley, doi 10.1007/BF02219371, abstract read). The basin W(A_k) is open, and its complement is closed and invariant. The chain recurrent set is the intersection of all A_k∪(𝒦∖W(A_k)). A chain component is determined by the set of k for which it lies in A_k.
2. Let B_j be a countable basis of balls for the points p. For a finite set F of indices, let Z_{F,j} be the set of x ∈ 𝒪 for which some p ∈ Γ(x)∩B̄_j has an orbit outside W(A_k) for all k ∈ F. Z_{F,j} is closed, as a projection along a compact factor. So ∂Z_{F,j} is nowhere dense. Let G be the complement of all these boundaries.
3. Let x ∈ G and p, V, B be given. By compactness finitely many indices suffice: there are finite sets F₊ (C(x,p) ⊂ A_k) and F₋ (C(x,p) ∩ W(A_k) = ∅) such that each chain recurrent point in ∩_{F₊}A_k and outside ∪_{F₋}W(A_k) is in V.
4. The orbit of (x,p) is in W(A_k) for k ∈ F₊. This is open. So for a small ball B_j ∋ p in B and y near x, each q ∈ Γ(y)∩B̄_j has the same property.
5. x ∈ Z_{F₋,j} and x ∉ ∂Z_{F₋,j}. So y ∈ Z_{F₋,j} for y near x. This gives q ∈ Γ(y)∩B̄_j outside W(A_k) for all k ∈ F₋. Its limit set is chain recurrent, so it is in V. ∎

**Corollary 3.3 [PROVED, given (C)].** *The vertex part of generic weak censorship holds if, for each x in 𝒪 and p ∈ Γ(x), there are V, B, and y_k → x such that no q ∈ Γ(y_k)∩B has ω(y_k,q) ⊂ V.*

### 3.4 What each field gives, and what the combination removes
- [Geo] alone: a growing functional, no statement on perturbations.
- [Top] alone: finite counting that assumes the pieces W_n are manifolds; second failing line "neither unstable branch enters the naked set".
- [Prob] alone: third failing line "the limit curve must contain a good state" ([Prob] 6.3).
- [Dyn] alone: density of good data.
- **Together: both failing lines on the outcome disappear.** A branch that ends in another naked solution is sufficient. No stable manifold theorem, spectral gap, hyperbolicity, monotone functional, or convergence to one limit is used.
- A gradient-like structure away from the recurrent set is automatic on a compact 𝒦 (Conley). So the geometric functional is **not** needed for it. Its function is different: it shows that the recurrent set is not flat (Proposition 6).

### 3.5 First failing lines
1. (C) itself.
2. *From a growing linear mode to the hypothesis of 3.3.* For a hyperbolic fixed point or periodic orbit this is the usual exit argument, CONDITIONAL on a nonlinear theorem near the limit. For a chaotic limit set it is false in general: a solenoid has an unstable direction and is stable as a set ([Dyn] 1.2). So (S) must say "not stable as a set", and not "has a growing mode".
3. The hypothesis excludes each stable limit set. It is false for the sigma model. So all vacuum information is in (S).

---

## 4. Combination 3: symplectic pairing + horizon coefficient

**Overlap.** Theorem 3 below is the same statement as [2+2] Theorem 4 (rate λ = −ν). I derived it before I read that file. The two proofs differ (flux of the current here, Wronskian of a Schrödinger equation there), and the two scripts are separate. So it now has two derivations. [2+2] 2.3 adds an explicit potential for which b(ν) = 0 at some ν ∈ (0,1). **So "b ≠ 0 always" cannot follow from the pairing.**

### 4.1 Theorem 3 (reciprocity) [PROVED; COMPUTATION agrees to more than 50 digits]
Exterior region between N (x = −1) and H (x = +1), x = t/r. Take φ = r^νF(x)Y_l with □φ = Uφ/r², U = U(x) real and smooth:
 (4.1) (1−x²)F″ + 2νxF′ + (U+l(l+1)−ν(ν+1))F = 0.
For noninteger ν let F_ν be the solution that is smooth at N with F_ν(−1) = 1. At H let F_ν = a(ν)(1+…) + b(ν)(1−x)^{1+ν}(1+…).
> (4.2) **b(ν)·b(−2−ν) = 1 + a(ν)·a(−2−ν).**
> *In particular |b(ν)|² = 1+|a(ν)|² ≥ 1 for ν = −1+iτ, τ ≠ 0.*

*Proof.* For φ₁, φ₂ of rates ν and −2−ν the current φ₁∇φ₂−φ₂∇φ₁ is conserved, and its flux through {x = const} per solid angle, (1−x²)(F₁F₂′−F₂F₁′) − 2(1+ν)xF₁F₂, does not depend on x. At N it is 2(1+ν). At H the smooth parts give −2(1+ν)aa′. The two nonsmooth parts have exponents 1+ν and −1−ν, so their product is of order zero, and they give +2(1+ν)bb′. The mixed terms have powers that are not zero, so they cancel or tend to 0. For ν = −1+iτ, −2−ν = ν̄. ∎

- This is the pairing λ ↔ 2−λ of [Dyn], λ = −ν, used in the exterior. It gives a quantitative form of [M] Theorem 2(i), which had only b ≠ 0.
- *Numerical checks:* U = 0 with l = 0, 2; one cubic polynomial U without symmetry; the wave map ℝ^{1+3} → S³. For the last one at ν = 0.54246635: b = −50.406, in agreement with the −50.4 in [M] 2.3, and a = −13.01.
- *At a zero of b:* a(ν)a(−2−ν) = −1. So a zero is a possible coincidence and not a contradiction.

### 4.2 The direct combination is refuted [PROVED]
*Proposed:* the dual of an interior mode gives a formula for b, so b ≠ 0. *Refuted:* the dual state h\* of rate 2−λ is supported in the closed past cone ([Dyn] Theorem 2(iii)). It vanishes between N and H. So its pairing with h has no flux through any section of the exterior, and b does not occur in it. The spectrum is determined inside N and b outside N. No pairing of the mode with its own dual connects them.

### 4.3 With drift
K = fL+Y on N. For ν = −1+iτ the flux at N is, up to a constant, ∫(2τ|φ|² − 2 Im φ̄Yφ)dA (sign of the second term depends on the convention). It has no sign if Y ≠ 0. A nonflat vacuum vertex has Y ≠ 0. **First failing line:** positivity of this form. ([2+2] Theorem 7 and Theorem 8(iv) prove the related statement for the canonical energy: it is indefinite for both helicities, and its flux through N has no sign.) The polarized identity remains true, but it becomes a relation between operators on functions on S², and "|b| ≥ 1" is lost.

### 4.4 What the pairing does give: a criterion without spectral theory [PROVED]
> **Proposition 4.** *Let x be any smooth vacuum datum with an ideal end point p, no self-similarity assumed. Let h\* be a distributional linearized solution supported in the closed past of p at all times. Let ‖·‖_t be a norm of rescaled smooth germs at depth t (metric perturbation in units of the background), and ‖·‖\*_t the dual norm of the rescaled h\*. If ω(h\*,h) = 1 for a smooth linearized solution h, then*
>  ‖h‖_t ≥ e^{2t}/‖h\*‖\*_t for every t.

*Proof.* ω(h\*,h) is constant in time, since h\* vanishes near and outside the boundary. Rescaling multiplies ω by e^{−2t}. ∎
So a supported solution with ‖h\*‖\*_t = o(e^{2t}) along one sequence of depths forces unbounded linear growth for each h outside a closed hyperplane. The number 2 is universal. Checks: partner rates 2+k (Minkowski; no growth), 4/3 (Kasner; growth 2/3), −0.674 (Choptuik; growth 2.674).
Remaining step: find such an h\* on each vacuum vertex. It must use that shear is nonzero (W4). None is known.

---

## 5. (C) and (S)

### 5.1 (C): what the combination changes
> **Proposition 5 (pointwise bounds are uniform on an open set) [PROVED].** *Let N_s(x,p) be a scale-invariant norm at scale s, continuous in (x,p) for each s > 0, with p in a compact set and a closed condition for "p is an end point". Let Q(x) = min_p sup_{s<s₀}N_s(x,p). If Q < ∞ on a nonmeagre subset of 𝒪, then Q ≤ n on a nonempty open subset, for some n.*

*Proof.* Q is lower semicontinuous, since the infimum over a compact set of a lower semicontinuous function is lower semicontinuous. So {Q ≤ n} is closed. One of these sets is nonmeagre, so it has interior. ∎
- Apply this to curvature, one derivative, noncollapse, and regularity of N on a neighborhood larger than P. So the uniform hypotheses (H1)–(H3) of [Geo] and (B) of [VV] can be replaced by *finite, for one end point of each datum, for nonmeagre many data*.
- **Dichotomy on one number:** either uniform bounds hold on an open part of 𝒪, or Q = ∞ for generic data in 𝒪. There is no intermediate case.

> **Proposition 6 [PROVED, given (C) in C³ up to N on a neighborhood of P∪N, with (H2), (H3)].** *Let 𝒦 consist of limits of germs of nonregular visible points. Then no element of an ω-limit set is flat, and there is c > 0 such that each Φ-invariant probability measure μ on the ω-limit sets satisfies*
>  ∫(shear flux through N)dμ ≥ c, ∫ s(gain)/𝓔 dμ = 1 + ∫ s(loss)/𝓔 dμ.

*Proof.* If a limit is flat, one rescaling is near flat, and the point is regular ([Eps] Theorem 1). So s𝓔 is bounded below, and log(s𝓔) is a bounded C¹ function along the flow. Its derivative has mean zero, which is the second formula, by (5.1) of [Min]. If the shear integral is zero, then the shear is zero on the support of μ. The support is invariant, so all scales are included. [Geo] Theorem A (repaired as in [RevG] 2.6) gives a flat element, a contradiction. The invariant measures form a compact set, which gives c. ∎
This holds for chaotic limit sets too. No self-similar limit is assumed. No trapped germ is in 𝒦, since trapping is open and [Red] 3.2 applies.

**First failing line of (C):** the unbounded case, Q = ∞ for generic data in 𝒪.
- Neither the balance law nor the monotone function gives an upper bound. Both are lower bounds on strain.
- A larger state space with weak limits is compact. But then the flat germ with a curvature defect is in 𝒦 ([Min] 4.3, Fact 1), and Proposition 6 fails at "a flat limit implies a regular point".
- *Needed:* an estimate at the critical level that excludes, for generic data, loss of curvature to infinite frequency: (T\*) of CRITICAL_REG or (Z) of [Min]. No one of the four fields supplies it.

### 5.2 (S): best combined attack
1. By Theorem 2 and Proposition 6: assume a limit set that is stable for all data near x, with mean shear ≥ c, gain = 1+loss, no trapped sphere.
2. For an exactly self-similar limit: the homothety is spacelike on part of N ([Dyn] Lemma 6). Negative-energy perturbations exist (proved there for the test scalar field only).
3. By Proposition 4 it is sufficient to find a supported solution slower than e^{2t}.
4. 2.3 gives a direction from a countable list. Corollary 3.3 or 2.2 gives the contradiction, for hyperbolic limits, with no knowledge of the outcome.

**First failing line:** step 3. Energy arguments do not see rates in (0,1], and the flux through N has no sign ([Dyn] 5.4). The shear bound c does not enter any known estimate of the spectrum.
**What it needs:** one inequality of the form "mean shear ≥ c, regular center, untrapped, vacuum ⇒ a supported solution with rate < 2". It must fail for the sigma model. So it must use div Q = 0 or the tensor character of the shear. The trace identity [Dyn] 5.6 is the only proposed tool that includes slow modes; it is open off Minkowski space.
**Also needed:** chaotic limit sets. No argument exists.

### 5.3 The four additional links
| link | decision | reason |
|---|---|---|
| (i) cascade | **not used as a link; one part is proved** | Below |
| (ii) relaxation | **used** in Theorem 1, T7, and Proposition 8 | it replaces the outcome by a leading law. It does not create an instability |
| (iii) 2+2 | **used for the function space** | Fubini needs lines in a linear space. Spacelike vacuum data are not one. Free shear data on a light cone have an explicit parametrization (Chruściel–Jezierski, 1010.2098; existence: 1209.1971; abstracts read). It is then natural to define shy sets there. The price: generic for cone data, not for Cauchy data. [2+2] Theorem 2 transfers a small change of the shear on the past cone of a *regular* point q to Cauchy data without a constraint obstruction (outline), with a constant C_k(q) that is not uniform as q → O. So only a component on a smooth mode survives. The rates do not change |
| (iv) handedness | **rejected as a link** | In Lorentzian signature the anti-self-dual part is the complex conjugate of the self-dual part. A condition on one part is a condition on both. INTERFERENCE 4.2 and 4.5 found no selection rule, and [2+2] Corollary 6 proves that the canonical energy through N does not depend on helicity or polarization angle. It stays useful as notation, E+iB |

**Cascade.**
> **Proposition 7 (tunings at different points are linearly independent) [PROVED, given the h\*_i].** *Let p_1,…,p_m be ideal end points of one development, p_i not in the closure of the past of p_j for i ≠ j. Let h\*_i ≠ 0 be a linearized solution supported in the closed past of p_i, nonzero modulo gauge arbitrarily near p_i. Then the functionals ω(h\*_i,·) on smooth data are linearly independent.*

*Proof.* If Σc_iω(h\*_i,·) = 0 then Σc_ih\*_i is gauge on the initial slice, and so everywhere. Near p_i the other terms vanish. So c_i = 0. ∎
- So 2ⁿ children, each with a growing mode, give 2ⁿ independent linear conditions. This is the correct part of the idea. It uses topology (count), the pairing, and causality.
- *Reasons for rejection.* (a) Codimension one is already sufficient, so 2ⁿ conditions add nothing to genericity. (b) The hypothesis "each child has a growing mode" is (S) again. (c) Forced splitting is not proved; the simulation evidence is called speculation by its author ([VV] 5). (d) Probabilistic independence fails: all children depend on the same finite set of coarse data, and randomness of smooth data at scale 2^{−n} is smaller than each power ([Prob] 4.3). (e) An infinite cascade belongs to the case Q = ∞, where the children have no rescaled limit.
- *Possible use:* if survival of generation n, given the past, had probability ≤ 1−c_n with Σc_n = ∞, the cascade would have probability zero. One tuning per generation would suffice. The bound c_n is not available, by (d).

---

## 6. Parts that are not the vertex case

| item | does an idea apply? | result |
|---|---|---|
| 6.1 loss of null infinity without a visible singularity (W2) | the abstract Theorem 2 applies with a different flow: boost combined with scaling at a point (u\*,ω₀) of null infinity | CONDITIONAL on compactness there, which is open (S1_SCRI 6.3). It would then be sufficient to show that a self-accelerating limit is not stable; its outcome is not needed. The dual criterion: not worked out |
| visible singularities with irregular past cone | Theorem 2 does not use a regular cone or a homothety, only compactness of the germs. Theorem 1 uses no limit at all | So they are not a separate item for W5. They are contained in (C). Proposition 6 does need a regular cone |
| 6.2 compact Cauchy horizons, past-complete generators | none of the four | known: nondegenerate case non-generic (1809.02580). Degenerate case OPEN ([Bk] 3.3) |
| 6.3 interior of rotating black holes | [Prob] 5.3 (scalar functional with nonzero response). Theorem 1 extends it: the response may be a non-polynomial power law with zeros that are not isolated | OPEN: existence and continuity of the tail functional on open sets of data, its response to distant pulses, and "F ≠ 0 ⇒ inextendible" ([Prob] 6.2) |
| 6.4 extremal horizons | **yes, Theorem 1** (Proposition 8) | CONDITIONAL |

> **Proposition 8 (extremal horizons) [CONDITIONAL].** *Let κ(x) be the final surface gravity of the black hole of the datum x, and κ(x) = 0 if there is no black hole. Suppose κ is Borel on a class of data, and that for each x with an extremal final state some h_n of a countable list gives κ(x+εh_n) = τ_±|ε|^{1/2}(1+o(1)), (τ₊,τ₋) ≠ (0,0). Then the data with an extremal final state are shy.*

*Proof.* Corollary 2.2(b) with J = κ, p = ½. Such a φ is never a polynomial. ∎
- *Reason for the exponent:* for Kerr, κ is a multiple of (1−a²/M²)^{1/2} near extremality. A transversal change of the final a/M gives τ₊ ≠ 0 on the subextremal side and τ₋ = 0 if the other side has no black hole. Extremal formation at such a threshold is a theorem for Einstein–Maxwell–Vlasov in spherical symmetry (Kehle–Unger, 2402.10190, abstract read).
- *Not proved in vacuum:* convergence to Kerr, and the law for the final parameters. The mechanism is codimension in the parameters and not blueshift. It removes item 6 of [HL] 3.1 from "no mechanism" to "conditional".

---

## 7. Verdict

**7.1 Is there a chain that is strictly weaker than the conjecture at each open link?** Yes, link by link, in the sense of 1.1, with this limit: for (S) the separating models are numerical (dimension ≥ 5) or kinematic. No link in the tables is a statement that the project refuted. The links W2, (C), and (S) together imply the vertex part and, with W2, weak censorship. Given W1–W5, (S) is equivalent to what remains. This cannot be avoided for an exact reduction ([Red] Section 5 has the same remark for S\*).

**7.2 What the combination removed from the list of necessary inputs.**
- the outcome of the instability (trapped, dispersed, earlier, later);
- the rate condition λ > ς/2 and the sign (under a power law);
- stable manifolds, spectral gap, convergence to one limit;
- uniform constants in the type I bounds;
- an adapted direction for each datum.

**7.3 What it did not change.** (C) for Q = ∞, and (S). Chains for all data without genericity remain excluded.

**7.4 Most valuable next theorem.**
> *For a smooth, visible, exactly self-similar vacuum vertex with nonzero shear on N, there is a nonzero physical linearized solution supported in the closed past cone that grows slower than e^{2t}.*

Reasons: it is one linear statement; it is false for the sigma model, so it must use vacuum; by 2.3 and 3.3 no further information on the outcome is necessary. By [2+2] Theorem 8 the canonical energy cannot prove it: a single real mode has energy and flux zero. First test: one twisted solution with regular center, if the current numerical search finds one. A dimension-independent version is useful only as a control: in 5+1 vacuum smooth naked vertices exist, and the computed ones have at least 3 growing modes ([HD] 1.5, 1.6). If such a vertex has only partners with rate ≥ 2 and is untrapped, (S) is refuted.
It does not address (C). A theorem on (C) would be of equal logical importance, but I see no first step beyond (T\*) and (Z).

**7.5 Type of new input that is missing.**
1. An *upper* bound: a critical-level estimate for vacuum that controls transfer to high frequency, at least for generic data. By [HD] 6.2 it must use dimension 3+1 or the absence of extended thin horizons. All four sessions have only lower bounds or assume the bound.
2. A vacuum-specific inequality from shear to a slow supported solution.

**Implication:** a proof no longer needs to show where an unstable naked solution goes, only that it does not persist. **Verdict: good for the structure of the proof, neutral for the conjectures.** The two hard statements remain open.

## 8. Points for a second reader
1. Theorem 1, step 2: uniform remainder on K, measurability (f Borel, so the supremum over t is measurable), and the case of a variable p.
2. Theorem 2, step 2: closedness of Z_{F,j} uses the closed graph of Γ and continuity of the germ map at a fixed depth s₀. In vacuum this includes the claim that "not regular" is closed on 𝒦, and a gauge in which Φ_s is continuous up to slightly outside N. **Not verified.**
3. Theorem 2, step 1: the attractor facts for semiflows were taken from memory; only Hurley's abstract was read.
4. Theorem 3: the constant of the nonsmooth–nonsmooth term. It was derived by hand and confirmed by the script.
5. Proposition 4: dual norms for distributions supported up to N; nonlinear use needs more.
6. Proposition 6 depends on [Geo] Theorem A. [RevG] confirms it after repairs: uniform embeddedness of the rescaled cones, and bounds in a collar outside N. Both must be part of the definition of 𝒦. [VV] Theorems 1 and 5 give the same conclusion. The rate a of [Geo] Theorem C is **not** used here, since [RevG] 3.3 shows that a > 0 occurs at a regular point of Minkowski space.
7. Proposition 7: "gauge on the initial slice" uses that the annihilator of the linearized constraint solutions is the gauge directions ([Dyn] Theorem 2(i)).
8. T2 in the C² class rests on [HL] Theorem 5, which cites 1204.1767 and 1807.08306.

**Plain meaning.** A visible singularity that exists for a whole open set of starting conditions must be stable. We showed that, if rescaled pictures of the singularity stay in a compact family, it is enough to find small disturbances that change the picture. It does not matter what the picture changes to. Two things are still unknown: whether the pictures stay in a compact family, and whether every such picture in pure gravity can be changed by a small smooth disturbance.

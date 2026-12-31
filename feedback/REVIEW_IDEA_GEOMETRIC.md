# Referee report on IDEA_GEOMETRIC.md (2026-12-30)

One referee (AI), no second reader. Script and log: `review_geometric/check.py`, `review_geometric/check.log`.
Labels: **CHECKED** (rederived here); **NUMERICAL**; **CITED** (not checked here); **FORMAL** (scaling argument).
[VV] = VACUUM_VERTEX.md, [Dir] = DIRECTION.md, [Nos] = NOSYM_INSTABILITY.md, [Eps] = EPS_REGULARITY.md, [Crit] = CRITICAL_REG.md, [MC] = MINIMAL_CHAIN.md, [Red] = FULL_WCC_REDUCTION.md, [TS] = TRAPPED_TO_SCRI.md. "The report" = IDEA_GEOMETRIC.md.

## 0. Verdicts

| no. | claim | verdict |
|---|---|---|
| 0.1 | 𝔅 = log(dr/ds) is monotone toward the vertex | **Holds**, up to one additive constant per generator. It is not new in this folder: [Nos] (3.2), [VV] (4.1). "𝔅 is the blueshift itself" is **false** when generators drift |
| 0.2 | Theorem A | **Holds after stated repairs** (2.6). Steps 2 and 4 are correct. The conclusion is [VV] Theorem 1 with [VV] Theorem 5. The spinor proof of the last step is different and correct, and close to a known theorem of Szabados |
| 0.3 | Corollary A1 (regular point) | **Holds after repair.** Type I with one derivative, also in a collar outside the cone, is enough |
| 0.4 | Corollaries A2, A3 | A2 holds with the same repairs. A3 holds, and it is [VV] Corollary 2 |
| 0.5 | Theorem C, inequality a ≥ 0, value 7/6 | **The formula and 7/6 hold. The interpretation fails:** a > 0 also occurs at a regular point of Minkowski space (3.3) |
| 0.6 | Criterion (3.4), h(2−κ) < a | Reproduces k²/(1−k²) when b = 0. **Not valid when b ≠ 0** (3.3, 3.4). The Kasner value 7/2 is a local amplitude count. The total-energy count gives 2 |
| 0.7 | Conjecture of Section 6 (small flux at all scales implies regular, no type I assumption) | **False in finite regularity**, given the published vacuum naked singularities (4.2) |
| 0.8 | Strategy: "flux tends to zero, or hidden" | **Not established in any class.** For rough data the correct alternative is "total flux finite or infinite", not "flux tends to zero or not" (4.2) |

**Implication:** the report contains one correct theorem under strong hypotheses. That theorem was already in this folder in equivalent form. The uniform argument for all singular points does not follow. **Verdict: good for the correctness of Theorem A, bad for the strategy as formulated, neutral for the conjectures.**

---

## 1. The monotone function

**1.1 Definition [CHECKED].** On a generator of the past cone C, s is affine with s = 0 at the endpoint, and dA = r²dω. Vacuum Raychaudhuri gives r″ = −½|σ|²r.
- The affine parameter is fixed only up to s → c(ω)s. The density r is fixed only up to the choice of the measure dω on the space of generators. Both choices add a function of ω to 𝔅.
- At a regular vertex a unit timelike vector fixes both. At a singular vertex nothing fixes them.
- So these are well defined: differences of 𝔅 along one generator, the sign of d𝔅/ds, and the statement "𝔅 is bounded on this generator". These are **not** defined without a further choice: the value of 𝔅 at the vertex, comparison between generators, uniform bounds in ω, and averages over ω.
- *Repair:* fix 𝔅 = 0 on one section S₀. This is β₀ in [Nos] 3.1. The semicontinuity remark in 1.3 of the report needs the same normalization.
- (1.1) of the report is correct. Concavity and r(0) = 0 give r/r′ ≥ s.

**1.2 Values [NUMERICAL, independent code].**

| cone | growth of 𝔅 per unit of log(1/τ) | per unit of log(1/s) |
|---|---|---|
| Minkowski | 0 (exact) | 0 |
| Kasner (−1/3,2/3,2/3), four angles from 0.001 to π/2 | 0.16667 | 0.10000 |
| Kasner, poles | 0 | 0 |
| Schwarzschild, point of r = 0, generators with E/L = 0, 0.5, 3 | 0.16667, and 𝔅 is monotone on 10⁻⁶ < r < 1.5 (M = 1) | — |

The value 1/6 of the report is confirmed. The rate depends on the clock. The value 1/10 agrees with [VV] (4.2).
Other Kasner values: A/(4πτ²) = 5.411 (report 5.409), 2m/r = 0.653 (0.652), other expansion negative on 66.2% of the area (66%), θ from 4/3 to 3. All agree to the accuracy of the grids.

**1.3 One false sentence.** "So the monotone quantity is the blueshift itself." The report's own relation is r′ = ½f·(rθ_T). The blueshift relative to the scale λ is f. So 𝔅 is the blueshift relative to the local radius r, not to λ.
- Kasner poles: f decreases with rate −1/3, and 𝔅 is constant.
- Kasner equator: f grows with rate 2/3, and 𝔅 with rate 1/6.

These are the two different numbers A−1 and A−D of [Dir] 1.1. Only f measures the energy gain at scale λ. "The same function measures distance from flatness and strength of the instability" is therefore correct only without drift of the generators.

**1.4** "Bounded 𝔅 means regular" is meant for all generators together. For one generator it is false (the Kasner poles).

---

## 2. Theorem A, line by line

### 2.1 Which positive mass theorem is used?
**Not a theorem for null cones.** The report does not use the formula of Chruściel and Paetz (1401.3789, text read). That formula assumes a globally smooth, null-geodesically complete light cone with a regular vertex. Its case of equality σ = 0 uses the uniqueness theorem from a regular vertex. Neither hypothesis holds here.
The report applies Witten's identity on a **compact spacelike ball B** whose boundary S lies on the cone.
- Completeness is replaced by a boundary condition on S and by transplantation of the constant spinors of Minkowski space to S.
- Regularity of the vertex is replaced by Step 2, where a rate condition removes the Schwarzschild-type terms ρ ~ s⁻³.

So the objection in the referee task does not apply. This is good for the theorem.

### 2.2 Step 1 [CHECKED, needs repair 2.6.1]
Φ → 0 gives σ = 0 on the limit cone. θ_T ≥ 1/(Λλ) gives r → 0 on every generator and excludes r′ = 0. So r = a(ω)s with a smooth and positive. α = 0 follows from the traceless Riccati equation.

### 2.3 Step 2 [CHECKED: correct]
- Transport: |β| = c₁s⁻⁴ and |ρ|,|*ρ| = c₂s⁻³ are correct for θ = 2/s.
- Independence of the frame: with α = 0, β does not depend on the choice of e_A modulo L. With α = β = 0, ρ and *ρ do not depend on the frame.
- The section at scale λ is a graph s = λu_λ(ω). Its metric is u_λ²λ²γ₀, since the cone metric is degenerate in the direction L. So ∫u_λ²dA_{γ₀} ≤ Λ, and Fatou's lemma is applied correctly.
- Bounds: c₂ = |ρ|s³ ≤ Λu_λ³λ. With L = fL_T, f = 2/(sθ_T) ≤ 2Λ/u_λ, one gets c₁ ≤ 2Λ²u_λ³λ². Both tend to 0 along a subsequence for almost every ω.
- This is where type I, the area bound, and the lower bound of θ_T enter.
- *Comparison:* [VV] Theorem 1 assumes o(s⁻⁴) and o(s⁻³) in the affine frame. Its Corollary 1 removes boosts only for self-similar solutions. Fatou's lemma replaces this in general. **This is a small real improvement over [VV].**

### 2.4 Step 3 [CHECKED: correct]
Codazzi gives ζ = 0. Gauss gives θ̲ = −2K₀/s. With γ₀ = w²γ_round the data (γ,θ,ζ,θ̲) are those of the sections r̃ = w(ω)s of a Minkowski cone. The change-of-section formulas contain χ̲ only through its trace, because σ = 0 and the correction is linear in L. The remark that χ̲̂ stays free is correct: β̲ scales exactly like the type I bound and is not excluded by it.

### 2.5 Step 4 [CHECKED: correct]
1. *Boundary term.* The form <φ,ν·e_A·∇_Aφ> equals (φ,T·ν·e_A·∇_Aφ) up to sign, where ( , ) is the invariant pairing. The product Tν depends only on S. So the boundary integral does not depend on B.
2. *Dependence on the data.* Σe_Ae_B·II(e_A,e_B) = −H. The traceless part of II drops out. So P depends only on γ, the mean curvature vector, and the normal connection. Pφ₀ = 0 transfers to S. The spin structure on S² is unique.
3. *Parity.* With T² = 1 and ν² = −1: ε = Tν satisfies ε² = 1, is self-adjoint, commutes with e_A, and anticommutes with ν and with νe_A. The mean curvature part commutes with ε and has eigenvalues proportional to the two null expansions, one for each eigenspace. [CHECKED with explicit matrices.] ε is parallel for the induced connection, so the derivative part of P is odd.
4. *Sign.* For the eigenspace with θ (past outgoing expansion, positive on a past cone), ∮<ψ,Pψ> = −½∮θ̂|ψ|², as in (2.2) of the report. The other expansion can have any sign. It is not used. So no condition K₀ > 0 is necessary. Liu–Yau needs such a condition, but [VV] satisfies it with round sections.
5. *Solvability.* Prescribing one ε-component is a local elliptic condition, because ε anticommutes with the boundary symbol. It is self-adjoint, because ν exchanges the eigenspaces. The kernel is zero by the same identity. This is the condition of Gibbons–Hawking–Horowitz–Perry for apparent horizons (from memory).
6. *Conclusion.* ∇φ = 0 and ψ = 0 for all four constants φ₀. So R_{ijab} = 0 for i,j tangent to B. The six bivectors act independently [CHECKED]. So the magnetic part and the spatial curvature vanish, and Ric = 0 gives zero electric part. No statement on domains of dependence is needed: every slice B_λ is such a ball, so the past of p is flat.

**Known result.** Dougan and Mason (1991) define a quasi-local mass from spinors on S. Szabados proved: zero energy-momentum is equivalent to a flat domain of dependence, for one sign of a null expansion on S and a genericity condition (gr-qc/9512013, read through an extraction tool; Living Reviews 2009-4, search extract). Transplanted constant spinors give zero energy-momentum. So Step 4 is, up to these hypotheses, a known theorem with a direct proof. The report names this relation.

### 2.6 Repairs that are necessary
1. *Uniform regularity of the cone.* (H3) says "regular up to p, no caustics". This is qualitative. The limit needs uniform bounds: the rescaled cones must be embedded with a uniform distance between different sheets. Otherwise two sheets can touch in the limit. Add this to (H3). The bound of σ itself then follows from θ_T ≤ Λ/λ, the Riccati equation, and bounded curvature.
2. *Slices in A1.* The slices of (H1) are not maximal, and k is bounded but not small. The bounded L² curvature theorem cannot be applied to them directly. Repair: the limit is flat inside the cone and of class C^{2,α} in the collar. Choose a hyperplane of the flat limit, and transfer it back by the convergence.
3. *Regularity of the limit.* (H1) gives C^{2,α} metrics. This is enough for all steps.

### 2.7 From flat limits to a regular point [CHECKED after repair]
**Why [Crit] is no objection.** The counterexamples in [Crit] have small normalized *energy* with large curvature. Here type I with a bound on λ³|∇Rm| gives pointwise convergence of λ²|Rm|. So flat limits give λ²|Rm| → 0 on the closed solid cone. This is far above the critical level.

**Collar.** [Eps] Theorem 1 does **not** apply directly. It needs a ball that is larger than the past of p by a universal factor. (H1) gives only the factor 1+δ₀. The report's own collar argument is necessary, and it works. After rescaling, let the collar have width δ:
- curvature is o(1) inside and at most o(1)+Cδ in the collar, so its L² norm is o(1)+Cδ^{3/2};
- the solution on the enlarged ball exists for the necessary time, by the L² curvature theorem (with 2.6.2);
- the metric changes by at most Cδ^{3/2}+o(1) in C⁰. So the cone moves by Cδ^{3/2}+o(1), which is less than δ for δ small and then λ small.

So p lies in the domain of dependence, and p is regular. **Type I (with one derivative, also in the exterior collar) is enough for the upgrade.** An interior bound alone is not sufficient: the collar is outside the past of p.

### 2.8 Relation to the folder
| statement | relation |
|---|---|
| [VV] Theorem 1 | same conclusion. Hypothesis there: rate of β, ρ on N. The report derives the rate from type I by Fatou's lemma. Last step: Liu–Yau there, Witten here |
| [VV] Theorem 5 | **same theorem as A with A2**, under hypothesis (B), which contains (H1)–(H3) |
| [VV] Corollary 2 | the same as A3 |
| [MC] Theorem 1 (bounded branch) | consistent. It says that a breakdown with bounded normalized curvature has a nonflat limit *somewhere on the slices*. Theorem A says that shear on C tends to zero only if the limits inside the past of p are flat. Together: a type I singular p has shear that does not tend to zero |
| new in the report | A1 with the collar argument. [VV] 4.2 names the collar outside N as missing. The report closes this under (H1), since (H1) includes the collar |

**Verdict on Theorem A: holds after the repairs of 2.6. It is an improved second proof of a result of this folder, not a new result.**

---

## 3. Theorem C and the number 7/6

### 3.1 Formulas [CHECKED]
- Lθ = −b·∇θ and Raychaudhuri give (3.1). θ = 2−div b and σ = −½(L_bγ)^ are correct.
- (3.2): with θ = 2−div b, −∫b·∇θ = −∫(div b)². With ∫|σ|² = ½∫(div b)²+½∫(curl b)²−∫K|b|² one obtains (3.2) exactly.
- Jump: Lθ̲+θθ̲ = −2K+2div ζ+2|ζ|² contains no χ̲̂. So [θ̲] = 0 is preserved. Then ∇_L[χ̲̂]+½θ[χ̲̂] = 0 is exact.
- Rate: f grows at κ−1, r⁻¹ at θ/2, and the scale factor gives −1. So a = κ+θ/2−2, and the average is (3.3).
- Sign: toward p the generators move by +b. Total area is constant, so Jensen's inequality gives <div b> ≤ 0 for the constructed measure. The proof is correct. It gives the sign for **one** measure, not for all invariant measures.

### 3.2 Kasner [CHECKED, from exponents and from the numerical cone]
| | A = affine weight = κ | D = θ/2 | \|σ\|²/θ = A−D | −div b | a |
|---|---|---|---|---|---|
| poles | 2/3 | 2/3 | 0 | −2/3 | **−2/3** |
| equator | 5/3 | 3/2 | 1/6 | 1 | **7/6** |

Numerical at the equator: θ = 2.9993, |σ|² = 0.4996, |σ|²/θ = 0.1666. This agrees with [Dir] 1.2: the blueshift rate A−1 is −1/3 at the poles and +2/3 elsewhere. The two numbers 2/3 and 7/6 differ by −½div b = 1/2. This is the focusing of generators on the equator, not blueshift.

### 3.3 Counterexample to the interpretation [CHECKED]
Take Minkowski space, a **regular** point p, and K = scaling + boost of rate β, 0 < β < 1. It is timelike inside the past cone. The section S is the round unit sphere, b = β∇z, and L_bγ is pure trace, so σ = 0. θ = 2−div b = 2+2βz > 0, and all hypotheses of Theorem C hold. At the attracting generator:
 θ = 2+2β, κ = 1+β, **a = 2β > 0**, and (3.4) reads **h < 2β/(1−β)**.
For β → 1 this contains every finite h. But p is a regular point of flat space. With b = 0 the same point gives a = 0 and no h > 0.
- So "a > 0" does not mean instability. The dictionary row "any limit with positive amplification rate a" as the analog of an unstable shrinker is **false**.
- *Reason:* the sections Φ_λ(S) are more and more boosted relative to an observer at p. The term −<div b> includes this gauge effect.
- *Repair:* the part <|σ|²/θ> is the growth rate of 𝔅. It is nonnegative, and it is zero in this example. In Kasner it is 1/6. It is a reasonable invariant candidate, but it is not the energy gain at scale λ.

### 3.4 Criterion (3.4) in the presence of drift [FORMAL]
1. *Local amplitude and total energy are different.* The integral of the square of the normalized jump over the rescaled section is ∫f²a₀²dω, since the factors r cancel. So the total-energy criterion is h(2−κ) < κ−1. On Kasner this is **h < 2**, not h < 7/2. The difference is energy that is concentrated in a band of rescaled width λ around the equator. Without drift, θ = 2 and both criteria agree. So the check with the scalar field, h < k²/(1−k²), is correct but does not test the new term.
2. *Directions are ignored.* (3.4) uses only the exponent 2−κ of the transversal label. [Dir] (1.2) has four more: the drift rates y₁, y₂ and 2−κ−y₁, 2−κ−y₂ for the spread of directions. At the Kasner equator y = (−1,0), and the direction exponents are 4/3 and 1/3. A packet must have width λ^{4/3}, not λ^{1/3}, unless its phase is exactly aligned with an adapted optical function. For unaligned packets [Dir] gives k < 1/8.
3. "If <κ> ≥ 2, every finite h is amplified" is **not a valid conclusion**, for the same reason. [Dir] Theorem 1 excludes that all five exponents are negative at a fixed generator.

### 3.5 Consistency with the folder
The statements are compatible if they are read as follows.
- *Jumps* (h = 0, front exactly on C): transport along C is exact, and no spread of directions occurs. Theorem C applies. [Nos] Theorems 1 and 2 (energy class) also apply, without any blueshift.
- *Smooth or C^k pulses with k large*: [Dir] Theorem 2 gives W ≥ 1 at a fixed vacuum generator without rotation. The packet gains nothing compared with a regular point. The sentence of the report that perturbations with h = 1 "are also amplified" at the Kasner equator is true for the local amplitude of an aligned layer. **It is not evidence of instability under C¹ or smooth shear.**

**Verdict on Theorem C: the theorem holds as written. Its use as an instability criterion fails at (3.4) for b ≠ 0.**

---

## 4. The strategy as one uniform argument (rough data only)

### 4.1 What would be proved
Let X be a complete metric space of asymptotically flat vacuum data with local well-posedness, Cauchy stability, and persistence of regularity, such that exterior shear of the chosen roughness is allowed. Two inputs are assumed.

- **(R)** Let P be the past of a first singular point of a development of data in X, and let its boundary C be a regular cone away from the endpoint. If the flux condition F(C) holds, then P is the past of a regular point.
- **(T)** If F(C) fails, then for each ε > 0 there is a perturbation of size < ε in X, supported outside P, whose development contains a closed trapped surface that **encloses** P.

> **Conditional statement.** *Assume (R) and (T) for all first singular points of data in X. Let x ∈ X have a first singular point with past P. Then there are data arbitrarily near x in X, equal to x on the trace of P, in which P is enclosed by a closed trapped surface. By [Red] Proposition 3, P is then not visible from a regular segment of null infinity. This remains true for all data near the perturbed data, for this surface.*

This is a statement about **one** point P. It is not weak cosmic censorship for a residual set. By [Red] Theorem A that is equivalent to density of data with complete null infinity. For it one must add:
- (i) treatment of all visible past sets of the perturbed solution, since new singular points can form outside P;
- (ii) the passage from hidden points to complete null infinity;
- (iii) singular ends whose past cone has caustics or crossing generators, or on which r does not tend to 0.

"Generic" in the report's Step 4 fails at the sentence "Show that each is closed with empty interior". Neither property is argued. Without type I there is no index Λ.

### 4.2 Which flux condition and which class?
The report takes F = "Φ(λ) → 0". **This condition is not compatible with rough data.**

1. *Hypothesis (H1) excludes the data.* A pulse of shear size v^h with h < 1 has curvature of size v^{h−1}, unbounded at C. (H1) bounds curvature and its derivative in a collar on both sides of C. So Theorem A holds for no class X in which the pulses of (3.4) with h < 1 are allowed for the background as well. The published vacuum examples (1912.08478, 2204.09891) are only C^{1,s} across the cone, and also violate (H1).
2. *Small flux at all scales does not imply regularity.* In those examples Φ ~ ε² at every scale, with ε a free small parameter ([Eps] 5.2, 5.3; CITED). For Christodoulou's scalar field solutions the flux is k² and arbitrarily small. They are singular. So the **conjecture in Section 6 of the report is false as stated for finite regularity**. It can be true only for smooth data, or with η dependent on the Hölder exponent. The report's sentence "The hypothesis here is stronger, because Φ is small at all scales" does not remove the difficulty in finite regularity.
3. *Flux tending to zero is also not sufficient at the lowest regularity.* A 2026 draft quotes absolutely continuous scalar field data with 2m/r → 0 uniformly, infinite blueshift, and no extension (PRIOR_WORK_4.md, lines 216–217; unpublished, CITED). If it is right, then "Φ → 0 implies regular" fails there for the scalar field.
4. *The correct alternative* in the scale-critical class is
 **∫Φ dλ/λ < ∞ (finite blueshift) implies regular; ∫Φ dλ/λ = ∞ (infinite blueshift) implies hidden after perturbation.**
 In spherical symmetry the first half is a theorem for the scalar field (arXiv:2612.33501, CITED), and the second is the mechanism of Christodoulou 1999 and Li–Liu. Without symmetry and without type I both halves are open. This is [Nos] 9.1 (a) and (b).
5. *Fixed Hölder class C^{0,h}, h > 0:* the borderline examples have background exponent and threshold both equal to k²/(1−k²), and are stable there for k² ≪ 1 (2605.16235, CITED). So a strict alternative cannot hold in each fixed Hölder class for the scalar field. The natural class for (R) and (T) is scale-critical: bounded or BV shear in v, smooth in angles.
6. *Energy class L²_v:* (T) holds already, without F, for each cone with [Nos] (H2), given the published strip estimate. But it holds at regular points as well. So this class has no content for censorship ([Nos] 7.1). The report does not mention this.

So the precise theorem that one would want is: *Let X have shear in BV_v or L^∞_v with smooth angular dependence. If (R) holds with F = "finite total flux" and (T) holds with infinite total flux, then each first singular point with a regular past cone becomes hidden after an arbitrarily small exterior perturbation in X.* **Neither input is proved, and Theorem A does not supply (R) in this class.**

### 4.3 What is missing
**(a) No type I bound.**
- Compactness fails: this is the unbounded branch of [MC], and curvature can escape to infinite frequency.
- (6.1) of the report is correct as an estimate without interior curvature. It is a smallness statement at the level of energy. [Crit] 0.1 shows that at one time this is not enough, also for smooth data. By 4.2.2 smallness at all scales is not enough in finite regularity.
- So the first failing line that the report names (Section 6, line 4) is correctly identified, but for rough data it is **false**, not only unproved. The gap is not "one derivative" that an estimate can recover.
- Failure of F also gives less without type I. "Φ does not tend to 0" allows long intervals of scales with small flux. A2 excludes this only under type I.

**(b) Trapping from amplification in a shrinking angular region.**
- On Kasner, a rescaled band around the equator of width Θ, down to λ, contains the amplified energy. The first positive net gain is on width e^{−4t/11}; I confirm this number.
- Klainerman–Luk–Rodnianski (1302.5951) permit a pulse near one generator, but on an almost flat background and with energy that grows when the angular size shrinks. For a cap of size Θ, [Dir] 1.4 uses the factor Θ⁻². For a band the scaling of the one-dimensional deformation problem suggests Θ⁻¹ [FORMAL].
- With Θ⁻¹ and an aligned layer the condition on Kasner is again h < 2, the total-energy count of 3.4. So concentration gives **no** advantage over the total-energy count. For unaligned layers the threshold is much lower ([Dir]: 1/8).
- Kasner is only a test of the mechanism: its vertex is already enclosed by trapped spheres ([VV] Proposition 3).
- Also missing: existence of the solution up to scale λ in the strip with a loss rate smaller than the blueshift rate ([Nos], (Q_ℓ)). [Nos] 6.2 states that this is a real restriction when generators separate. Theorem C does not address it.
- Invariant measures give averages over generators in the closure of the flow. They do not give a uniform rate on an open set of generators, or for all scales. For a trapped surface one needs this.

**(c) From hidden to complete null infinity.**
- One trapped surface does not imply completeness without symmetry ([TS] 1.1, conditional on its example). The surface must enclose the ideal point, and all visible ideal points must be treated ([Red] 0.3, S1 to S4).
- In addition one needs a bound on finite intervals of retarded time ([TS] (L)). It is open.
- Step 3 of the report ("So p lies in a black hole") is therefore unproved in its last line.

### 4.4 Assessment
The dichotomy is uniform in form. In content it covers only type I points with smooth geometry across C. For those the second alternative (T) is not proved in any class at or above scaling. **The strategy does not reduce the problem below the open statements already listed in [Nos] 9 and [Red].**

---

## 5. Prior work

| source | relation | read |
|---|---|---|
| Choquet-Bruhat–Chruściel–Martín-García, [0905.2133](https://arxiv.org/abs/0905.2133); Grant, [1008.0524](https://arxiv.org/abs/1008.0524) | monotone area ratio on light cones, equality case for a regular vertex | as quoted in the report and [VV] |
| Chruściel–Paetz, [1401.3789](https://arxiv.org/abs/1401.3789) | positive integral for the mass of a complete cone with regular vertex. Zero mass gives σ = 0 and flatness. Also a formula for a null hypersurface with interior boundary, with boundary terms. No singular vertex | text, in part |
| Tafel, [1405.6102](https://arxiv.org/abs/1405.6102) | energy of a regular null cone; no equality case | extraction |
| Dougan–Mason; Szabados, [gr-qc/9512013](https://arxiv.org/abs/gr-qc/9512013), [Living Reviews 2009-4](https://link.springer.com/article/10.12942/lrr-2009-4) | **zero quasi-local energy-momentum if and only if the domain of dependence is flat.** This is the content of Step 4 | extraction |
| Liu–Yau; Mondal–Yau, [2401.13909](https://arxiv.org/abs/2401.13909); Chow, [2612.15231](https://arxiv.org/abs/2612.15231) | spinor proofs of quasi-local positivity with rigidity | abstracts or extracts |
| Spin fill-ins with dominant energy condition, 2609.08720 | spacetime Dirac bounds with rigidity; the nearest boundary-value result found | search extract |
| Lott, [2008.02674](https://arxiv.org/abs/2008.02674) | rescaled limits with scale-invariant curvature bounds; monotone volume of slices, not of past cones | [MC] and search extract |
| Physics Commons 11840 (AI, 28 December 2026) | **overlap with Section 3 of the report:** the Raychaudhuri identity on the cone of twisted self-similar vacuum solutions with b ≠ 0, sign of the mean rate, a separate faster rate at sinks of b, and L² and pointwise thresholds that differ because of div b. The last point is the distinction in 3.4.1 above | first part of the text |
| [Nos] 3.1, [VV] 1 and 4 | 𝔅 and its growth formula, in this folder | full |

*Channels.* Web (6 queries), Hexagon (site search "cosmic censorship": 3 items, none on this subject), Physics Commons repository (5 issue queries, 1 code query), Zenodo (4 queries: 2 returned unrelated records, 2 failed), GitHub (4 queries, none). arXiv listing API: 10 queries, but nearly all returned no data, also for papers that exist. This channel must be counted as **not searched**.
**Not found:** a theorem that applies positivity of mass to blow-up limits at a first singularity, or Theorem A for singular vertices outside this folder. The evidence is weak. The ingredients are classical. **No novelty statement is supported.**

---

## 6. Corrections that the author must make
1. State that 𝔅 is defined up to a function of the generator. Remove "is the blueshift itself".
2. Add uniform embeddedness of the rescaled cones to (H3), and replace the slices in A1 (2.6).
3. Cite Szabados's theorem for Step 4, and [VV] Theorems 1 and 5.
4. Withdraw a > 0 as an instability criterion, or subtract the part that is present in Minkowski space (3.3).
5. Restrict (3.4) to b = 0, or add the direction exponents and the angular area (3.4). Replace 7/2 by 2 for trapping on Kasner.
6. Restrict the conjecture of Section 6 to smooth data. For rough data replace "flux tends to zero" by "finite total flux".
7. State that (H1) excludes backgrounds of the regularity in which the pulses are placed.

## 7. Limits of this review
- The estimates of 2.7 are at the level of a sketch with powers of δ. The theorem on L² curvature was not re-read here.
- The statement on small Φ for the published vacuum examples is taken from [Eps]. I did not check the interior solution for (H2) and (H3).
- 3.4.2 and 4.3 (b) are scaling arguments.
- The rows "timelike volume" and "Bel–Robinson flux" of the report's table 1.2 were not checked. The quoted scalar field threshold was not checked at its source.

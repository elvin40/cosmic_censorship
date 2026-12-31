# Referee report on Theorem A of TOPOLOGICAL_TOOLS.md and on the lemmas of GROWTH_B.md that it uses (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. Theorem A of TOPOLOGICAL_TOOLS.md is the first statement of the campaign that covers limit sets that do not repeat (they may be chaotic). This review decides whether later work may build on it.

**Overall result.** Theorem A holds, with corrections that change no step of the argument. I found no counterexample. GROWTH_B Lemmas 3, 4, and 5 hold with small corrections. Proposition 7 holds with one added line. Proposition 8 (the reduction to smooth weak censorship in the model) is a correct implication, but its hypothesis is logically equivalent to (R1). So it is a restatement and not a weaker target. One sentence after (F) is false: positivity at *one* maximum point is not sufficient; it is needed at *all* maximum points.
**Implication:** later work may use Theorem A as a sufficient criterion for a **given** limit set. It cannot count Proposition 8 as progress on (R1) unless (D1) and (F) are proved for a class of sets that is defined without the word "attractor".
**Verdict: good for the theorem, neutral for the conjectures** (no case of either conjecture follows).

One referee (AI), the same kind of author as the writers. A human specialist has not read this. Marks: [read] = checked line by line by reading; [derived] = my own argument; [num] = computed, double precision, no error bounds; [not checked].
[TT] TOPOLOGICAL_TOOLS, [GB] GROWTH_B, [EE] EXIT_ECHO, [RE] REVIEW_EXIT, [RS] ROUND_SMOOTH. Scripts and logs: `review_topological_tools/`.

---

## 1. Verdicts

| no. | item | verdict | section |
|---|---|---|---|
| 1 | [GB] 3.1, setting and end of the interval | **holds with correction**: β_C in place of a_C in the formula for w; the statement on static states is false but its use is correct | 2.1 |
| 2 | [GB] Lemma 3 | **holds** | 2.2 |
| 3 | [GB] Lemma 4 | **holds with correction**: v(z) ∈ X^{k−1} must be shown (one line) | 2.3 |
| 4 | [GB] Lemma 5 | **holds with correction**: the tube must be closed for the weaker norm | 2.4 |
| 5 | [GB] Theorem 1 | **holds**; not used by Theorem A. One clause of its step 5 needs a line at almost stationary states | 2.5 |
| 6 | Theorem A, steps 1 to 4 | **hold** | 3 |
| 7 | Theorem A, step 5 | **holds** | 3 |
| 8 | Theorem A, step 6 | **holds**, constants independent of the subdivision | 3 |
| 9 | Theorem A, step 7, and the Corollary | **hold** | 3, 6 |
| 10 | "at one maximum point is sufficient" ([TT] 4.1) | **fails**; correct with "all" | 4.2 |
| 11 | Proposition 7 | **holds with correction** (support of ℓ) | 4.1 |
| 12 | Proposition 8 | **holds as an implication; its hypothesis is equivalent to (R1)** | 6 |
| 13 | [TT] 4.5, "(F) is not weaker or stronger in general" than the entropy condition | **fails** for finite-dimensional systems: there the entropy condition implies a function F | 5.3 |
| 14 | Controls | **correct**; one important control is missing (attracting heteroclinic cycle) | 5.2, 7 |
| 15 | Prior work | **incomplete**: Smania, arXiv:1508.07388, is closer than each text cited | 8 |

---

## 2. The lemmas of GROWTH_B

### 2.1 Setting (3.1) [read]
- *Interval end.* With B(τ) = ∫₀^τ b, b = 1−β_C−c/2, and w = δ∫₀^∞e^{−B}, one gets w′ = bw−δ. Rays near C satisfy y′ = (1−β_C)y+O(y²). So the interval is an outflow domain for small δ. **Correction:** the rate per unit of T is β_C = a_C·dt/dT, and not a_C. The two have equal integrals up to a bounded term, so the gap is the same.
- *E_tr ≠ 0.* The reason given ("a static state with a regular center is flat") is false, as [RS] 3.1 says. The conclusion holds: if E_tr(z) = 0, h does not depend on u afterward, so H(T,·) tends to a constant. This is a flat state in the closed invariant set S, which is excluded.
- *(k−1)c > 1* gives negative essential rates 1−(j+1)c for j = k−2 and k−1. Correct.

### 2.2 Lemma 3 [read]: holds
In (D1), λ ≤ 1 gives μ < 1, so E_tr ∈ ℝv, against the hypothesis. So λ > 1, E_tr ∈ E^{cs}, and then μ ≥ 1.

### 2.3 Lemma 4 [read, derived]
- *Estimate (a).* D solves D_T = −(x−½ḡ)D_x+βD+(integral terms)+½(ḡ−ḡ′)H′_x. Replacing the coefficients by those of z costs O(ε+δ₀) in C^{k−2} times one derivative of D. Holds.
- *Estimate (b).* The highest derivative has the factor exp∫(1−k(1−a)). The term (ḡ−ḡ′)∂_x^kH′ needs H′ bounded in C^k only, and it is of lower order in D. [RE] 5.1 and 5.2 checked this for one periodic orbit. Compactness of S, (K3), and the uniform gap give uniform constants. Holds.
- *Aperture ρ.* Let P^{cs}D and η‖D‖_{k−1} together be at most ρα. After the time τ the sum is at most ρα[C₀e^{μτ}+C₁e^{−ντ}+C(τ)(ε+δ₀)(1+1/η)]+ηC(τ)α. The new α is at least c₀e^{λτ}α−C(τ)(ε+δ₀)α(1+1/η). Choose τ, then η (dependent on ρ and τ), then ε+δ₀. This is the order in [TT] step 2. All τ in [τ₀,2τ₀] are covered by one choice. On [0,τ₀] α decreases at most by a fixed factor.
- *Order of the constants in (F).* η depends on ρ. So (F) must hold for some ρ and for η = η(ρ), and ε, δ₀ may depend on η. For F of class C¹ in X^{k−2} and for Proposition 7 this is satisfied. **The statement should say this.**
- **Missing line.** The cone needs ‖v(z)‖_{k−1} ≤ C. (D1) gives v ∈ X^{k−2} only. *Proof [derived].* S_T = W_T+K_T, where K_T maps X^{k−2} into X^{k−1} (z ∈ C^{k+1}), and W_T decays on X^{k−2} and on X^{k−1}. Iterate v(z) = e^{−Λ}(W_T+K_T)v(Φ_{−T}z), Λ > 0. The terms with W only tend to 0 in X^{k−2}. The rest is a series that converges in X^{k−1}, uniformly in z. ∎
- *Continuity.* z ↦ S_T(z) is **not** norm continuous on X^{k−2}, because the rays depend on z. It is norm continuous from X^{k−2} to X^{k−3}, and strongly continuous on X^{k−2}. So continuity of the splitting is a real part of (D1) and does not follow from domination by the usual finite-dimensional proof. For one periodic orbit it holds [derived]: λ > 1 is above the essential rate on each X^j, j ≥ 0, so ℓ extends to X^{k−3}, and ℓ∘S_h → ℓ in the norm of (X^{k−2})*.

### 2.4 Lemma 5 [read]
The proof is correct if the limit states stay in the tube. A C^{k−1} limit of states in a C^k tube can have only a Lipschitz derivative of order k−1. **Correction:** define the tube by derivatives of order ≤ k in L^∞. It is then closed under such limits, and Lemma 4 needs no more. The quantitative form used in [TT] ("lifetimes differ by a small relative amount when ‖D‖ ≤ δ₀") follows by compactness, since states with bounded C^k norm are precompact in X^{k−1}.

### 2.5 Theorem 1 [read]
Holds. Entropy needs only G ≠ G′ for the two rescaled states. This follows because x∂_xG lies in E^{cs} and vanishes only for flat G. The clause "Γ is not contained in one orbit" uses in addition a lower bound of |sx∂_xG+s′∂_TG| by the coefficients. At stationary or almost stationary members this is not written. Theorem A does not use Theorem 1.

---

## 3. Theorem A, line by line

**Definitions that the statement must contain.**
- *Topology.* The data space Y of [RS] 2.1: smooth f on an outgoing cone, C^∞ convergence on compact sets together with the norm ‖f′‖₁+‖f/v‖₁+‖f‖₂. Y is a complete metrizable space, so Baire's theorem applies. Neither [TT] nor [GB] names it at the theorem.
- *Meagre.* Each A_{q,j,ε} is closed in the open set O_q of data that are regular up to q. If it has empty interior it is nowhere dense in Y, and so is its closure. The set in question is contained in the union over q ∈ ℚ, j ∈ ℕ for one fixed ε. So it is contained in a countable union of closed nowhere dense sets. **Shown.**
- *Limit set.* "Limit set in S" includes precompactness in X^{k+1}. Convergence in the weak sense of NOLIMIT is not sufficient. [GB] Proposition 1 is needed to pass from weak to smooth compactness.
- *Dominates.* (D1) is an **absolute** domination: one pair μ < λ for all of S, an invariant continuous splitting of index 1, and an oriented leading line. The linearized flow is a strongly continuous family of bounded operators on X^{k−2}, defined because S is compact in X^{k+1}. It is only a semiflow; invariance of E^{cs} and full orbits in S are used, and backward linear evolution is not.
- *Absence of compactness.* The flow is quasilinear and not compact. The two-norm estimate (b) with a negative essential rate (law L5) replaces compactness. This is its only role, and it is sufficient.

| step | content | verdict |
|---|---|---|
| 1 | countable cover by relatively closed sets; interior point h₀ for the final ε | holds [read] |
| 2 | positive cone, growth, lifetimes | holds with 2.3, 2.4 |
| 3 | line h₀+pW; all pairs are in the positive cone at time q, all scaled with the time u_\*(p) of the first one | holds. [EE] Lemma 6.1 (checked in [RE]) gives W; V̂ is close to v(z) in X^{k−1} by 2.3. u_\*(p) is close to u_\*(0) for small J |
| 4 | minimum p₀ of u_\* on J | holds. For the case p < p₀ use pairs q_i < q_{i+1} as before |
| 5 | shells | holds. See below |
| 6 | lower bound of F over one shell | holds. See below |
| 7 | sum of N shells against 2M | holds |

**Step 5 (timing).** For fixed p > p₀ the clock T of h_{p₀} tends to infinity as u → u_m. While ‖D_{p₀p}‖ ≤ δ₀, it grows at a uniform exponential rate. So the value δ₁ is reached at a time before u_m. Up to that time the supremum is continuous in u, since all h_p are regular before u_m. By continuous dependence on [q,u] the time u(r) tends to u_m as r → 0. The choice of r_{n+1} after u_n is possible. For small r₁ the time u₁ is later than q by more than τ₀, so the cone of full aperture is available.

**Step 6 (constants).**
- Each pair (q_i,q_{i+1}) has its own reference solution q_i, which stays in the ε-tube at its own scale until u_\*(q_i) ≥ u_m. The cone lemma applies to it with the same c₂, λ′, δ₀. The subdivision enters only through the condition ‖D‖ ≤ δ₀. So c₂ does not depend on it. The clocks of different q_i can differ without bound; only "larger at the later u" is used.
- *Triangle inequality.* It is applied at u_n in the scale of p₀. Because p₀ is a minimum of u_\*, the interval [0,X] in the scale of p₀ lies inside [0,X] in the scale of each q_i, up to the small change of X with the orbit. So no difference is needed outside its domain. For p₀ not a minimum this would need an extra argument.
- *Norms.* δ₁ is measured in X^{k−1}. In the cone ‖D‖_{k−1} ≤ (ρ/η)α, so all norms are comparable, with constants that depend on η only.
- *F at one cone u* compares states of different data at equal central proper time. F does not see the scale, because the ratio of the two scales is close to 1 (Lemma 5).

**A redundant hypothesis [derived].** (F) already excludes v ∥ E_tr. If E_tr = cv on S, then F(Φ_sz) differs from F(z) by the effect of the difference sE_tr+O(s²), because F ignores dilations. So F would increase along each orbit at a rate bounded below, and F is bounded. So "v is not the choice of the singular time" follows from (F).

---

## 4. Proposition 7 and condition (F)

### 4.1 Proposition 7 [read, derived]: holds with one added line
- ℓ annihilates ∂_TZ (rate 0) and E_tr (rate 1 < λ), so also x∂_xZ. The first variation of τ(G) and s(G) drops out, so DF(D) = ⟨ℓ,D⟩ on γ. Correct.
- *Independence of ∂_TZ and x∂_xZ.* If a combination vanishes at one phase, then E_tr = c∂_TZ there or ∂_TZ = 0. The first gives |E_tr| ≤ Ce^{−T} forward, which contradicts periodicity and E_tr ≠ 0. The second makes Z stationary. Correct.
- *Error near γ.* The terms ⟨ℓ,x∂_xG_s⟩ and ⟨ℓ′(τ),G_s−Z⟩ lose one derivative, which X^{k−1} supplies. The error is Cε‖D‖_{k−1} ≤ Cε(ρ/η)α, and ε is chosen last. Correct.
- **Missing line.** (F) asks that F depends on [0,X′] with X′ < X. This holds because ⟨ℓ,ψ⟩ = z^{−n}⟨ℓ,S^nψ⟩, and S^nψ depends only on ψ on an interval that shrinks to [0,x_C]. So ℓ has its support there.
- *Orientation.* Proposition 7 assumes (D1), so the leading multiplier over the full period must be positive. A negative one is covered by [EE] Theorem 5, but not by Theorem A as stated (4.3).

### 4.2 The false sentence
[TT] 4.1: "For F = a maximum over x, the inequality at one maximum point is sufficient." **Counterexample:** F = max(a,b), v = (1,−1), z = (0,0). At z the derivative of F along v is +1. At G = (−ε,0), as close to z as wanted, F decreases along v (`flows.py`: +4.0e−3 at z, −4.0e−3 at G). Positivity is needed at all maximum points of each z ∈ S.
*Effect on the table [num].* For solution 1 I evaluated the response at each local maximum within 0.1 (in log(1+a)) of the highest one: 6 cases, minimum 0.038. The smallest gap between the two highest local maxima at the 65 computed phases is 0.012. A nonlinear difference quotient of the maximum along v gives 0.028 to 0.643 over the half period and agrees with the pointwise formula to 3·10⁻⁵. The interior maximum exceeds a_C at each phase. **So the "yes" for solution 1 is supported**, on one grid here and with the stored background of the project.

### 4.3 Orientation excludes harmless sets
"S_Tv(z) is a positive multiple of v(Φ_Tz), with v continuous" excludes a twisted leading line, for example a periodic orbit with negative leading multiplier, and Smale's folded horseshoe. Theorem A stays true there if F is defined on the orientation double cover of the neighborhood of S. The two-parameter family (p,u) is simply connected, so it lifts [derived]. This case is missing in the list "Not covered".

### 4.4 What (F) means geometrically
> **Proposition R [derived; finite dimension; input: superposition principle for measures with div(vm) = 0 (Smirnov, Ambrosio), from memory].** *Let S ⊂ ℝⁿ be compact and v a continuous vector field on S without zeros. A C¹ function F with DF·v > 0 on S exists if and only if S contains no complete curve with tangent v.*
> *Proof.* If S contains such a curve, F increases along it at a rate bounded below, and F is bounded. Conversely, if no F exists, the linear space {DF·v} ⊂ C(S) does not meet the open cone of positive functions. By Hahn–Banach there is a probability measure m on S with ∫DF·v dm = 0 for all F. By the superposition principle m is carried by complete curves with tangent v in the support of m ⊂ S. ∎

- So (F) says: **S contains no complete curve along the leading direction**. This is the known necessary property of an attractor with a strong unstable direction, stated as an exclusion. In the finite-dimensional case where S is an attractor of an open set, the theorem is short: S contains the strong unstable leaves, and F is unbounded on them. The proof in [TT] is needed because the data can converge to S without S being an attractor in state space, and because the scale u_\* depends on the datum.
- In the model the curves live in the quotient by dilations. I expect that (F) can be replaced by "S contains no complete curve along v, modulo dilations" [OUTLINE, not proved].

---

## 5. Attempts to refute Theorem A

### 5.1 Test systems (`flows.py`)
c\* = maximum over trial functions F (coefficients at most 1) of the minimum of DF·v over samples of S. A zero value means that no F exists in the trial space.

| S | (D1) analog | (F) | stable set | consistent? |
|---|---|---|---|---|
| hyperbolic fixed point, also with slower growing directions | yes | linear function | submanifold of positive codimension | yes [derived] |
| periodic orbit, leading multiplier positive | yes | Proposition 7 | the same | yes [derived] |
| affine horseshoe, order preserving | yes | c\* = 1.02 | Cantor set times an interval; fraction near S after n steps = (2/3)ⁿ | yes [num] |
| folded horseshoe | fails only by orientation | on the double cover | nowhere dense | 4.3 |
| solenoid | yes | **c\* = 0** (three sample sizes) | contains an open set | yes: (F) excludes it |
| cat map, S = the whole torus | yes | **c\* = 0** | everything | yes: (F) excludes it |
| product of two cat maps with s ↦ 4s, S = {s = 0} | yes | F = s | {s = 0}, closed and nowhere dense | yes. Entropy 1.925 > rate 1.386, so [GB] Theorem 1 gives nothing here and **Theorem A does** |
| x′ = x², y′ = y, S = {0} (neutral direction) | yes, v = ∂_y | F = y | {y = 0, x ≤ 0}, nowhere dense | yes: a neutral direction in E^{cs} is harmless |
| planar example of [TT] 1.3 | **fails**, zero linear part | – | contains {x < 0} | yes: excluded because nothing grows |
| attracting heteroclinic cycle (May–Leonard) | **fails** | – | open | yes; see 5.2 |

- *Solenoid: reason, not accident [derived].* The image of the core circle after n steps is a closed curve within ε of S, with tangent in the cone. A function that increases along the cone cannot be defined on a closed curve. So no F exists, in any regularity.
- *S inside a larger attractor with the growing direction tangent to it.* If S is a proper subset, for example a fixed point in the solenoid, its own stable set is meagre and (F) can hold. If S is the whole attractor, it contains the leading leaves and (F) fails. For a set S that lies between these, step 6 of the proof decides, and I found no gap. **No counterexample.**

### 5.2 A control that the report does not have
In the May–Leonard system (growth 0.2, contraction 0.5 and 1 at each equilibrium) all 40 random starts converge to a cycle of three equilibria and three connecting orbits. **Each repeating orbit has a growing direction, the entropy is 0, and the set S is a circle. Still an open set converges to S.** (D1) fails [derived]: on a connecting orbit a vector that shrinks backward at the leading rate must be tangent to the orbit. At its end the orbit arrives along a contracting direction, and the leading direction there points out of the plane of the connection. So no continuous leading line exists.
**Implication:** growth at every repeating member of S does not give (D1), even without chaos. [GB] 3.6.3 ("cycles are covered, given (D)") is correct, but attracting cycles are exactly those where (D) fails.

### 5.3 Relation to the entropy condition
[TT] 4.5 says that (F) and "entropy below the rate" are not comparable. In finite dimension with one leading direction the entropy condition implies (F) for some F [derived]: a complete curve along v in S contains arcs whose length grows like e^{λT} inside S, so the entropy is at least λ. Without such a curve Proposition R gives F. The product example shows that the converse fails. **So Theorem A is more general than [GB] Theorem 1 for a one-dimensional leading direction, in this setting.** [GB] Theorem 1 still covers leading spaces of higher dimension.

---

## 6. The reduction, and uncountably many sets S

- *Uncountable unions.* The concern is justified in general: a union of uncountably many meagre sets can be everything. The report avoids it in two ways, and **both hold**.
 1. *Corollary.* For K = ω(h) there is ε(K) such that all pieces of the ε(K)-tube are nowhere dense. If K′ lies within ε(K)/2 of K, data that tend to K′ are in these pieces. No constants for K′ are needed. The compact subsets of X^{k+1} form a separable metric space, and each subspace of it has the Lindelöf property. So countably many tubes are sufficient, for each integer k. (D1) and (F) pass to compact invariant subsets, so "limit set in S" and "own limit set" are consistent.
 2. *Proposition 8* uses only one set. If int P_R ≠ ∅ for an integer R, [RS] Theorem 5 gives one open set 𝒪′ and **one** 𝒜 that attracts all of 𝒪′. Theorem A makes 𝒪′ meagre, against Baire's theorem. The union over R is countable. With k = m−2 the condition (m−3)c > 1 of [RS] is the condition (k−1)c > 1 here.
- **The hypothesis of Proposition 8 is (R1) itself.** Theorem A says that no set 𝒜 as in (R1) satisfies both (D1) and (F). So "each such 𝒜 satisfies (D1) and (F)" holds if and only if there is no such 𝒜. This is (R1). The proposition is true, and it names a possible proof by contradiction, but it is not a reduction to a weaker statement. A useful form needs a class 𝒦 that is defined by the solutions alone, for example all compact invariant sets of smooth eternal solutions with regular centers, uniform gap, no flat member, and untrapped exteriors. For this class (D1) and (F) are not equivalent to (R1), and they can be tested on examples.
- *Case (R2\*\*).* It enters as cited from R2 Theorem 7′ and R2_STAR 5. I read the statements and did not check their proofs [not checked]. [RS] Theorem 5 was read; I used it as an input and did not referee it.
- *Not covered:* the chains for vacuum. (R1) is a statement of the round model. In vacuum, TOP_DOWN_4 uses M4′ for the towers of a datum, and no version of (D1) or (F) exists there.

---

## 7. Controls

| control | my check | result |
|---|---|---|
| echoing solution 1 | rates at fixed label 2.674, 0.614 (shift, 1−κ), 0.323 [num, repeated from the stored background]. The full-period multiplier is positive. At fixed u_\* the shift becomes E_tr with rate 1 | (D1) holds with μ = 1, λ = 2.674; (F) by Proposition 7, and with F = max a (4.2). Conclusion agrees with [EE] Theorem 5 |
| K = 1/3 | rates 1, −4/3, −8/3, … ([GB] Proposition 3, stored log read) | (D1) fails: the only growing direction is E_tr. **(F) fails too** (Section 3). Open basin, no contradiction. The exclusion is for the stated reason |
| Christodoulou's rough examples | The k-family has a_C = k² and gap c = 1−k². Its regularity at C is limited by the exponent k²/(1−k²) (h Hölder at C). The theorem needs k′−1 > 1/(1−k²) derivatives, which is more | outside the class: essential rate, not (D1) or (F). Correct as stated. The data are also not in Y |
| K = 0.576 | rate 1.064 > 1 (from [GB] 3.7, [not checked]) | (D1) holds with a small margin 0.064; meagre although trapped. No contradiction |
| sigma model | N = 0, from the ledger [not checked] | (D1) fails |

---

## 8. Prior work

- **Niu–Wang, arXiv:2405.11434 [opened, Sections 1 to 3]. The identifier and the content are as cited.** "Generic behavior of differentially positive systems on a globally orderable Riemannian manifold", v1, 19 May 2024. Setting: a finite-dimensional manifold, (H1) globally orderable with a continuous solid cone field, (H2) quasi-closed order, (H3) Γ-invariant cone field and metric. Theorem 3.1 also assumes a smooth section and a compactness condition. Conclusion: the interior of the set of convergent points is dense. [TT] omits (H2). *Comparison:* their order is global and gives convergence to one equilibrium. (F) is local near S and gives only "meagre". Neither implies the other.
- **Smania, "Shy shadows of infinite-dimensional partially hyperbolic invariant sets", arXiv:1508.07388 [opened, Sections 1, 2; proofs not read]. Not cited in [TT], and the closest text that I found.** R is a strongly compact C² map of a Banach space whose derivative has dense image. Ω is a compact, partially hyperbolic invariant set with n-dimensional dominated direction. *If* the set W of points whose orbits stay δ-close to orbits of Ω has "transversal empty interior", that is, empty interior in each n-dimensional manifold transversal to the slower directions, then a generic finite-dimensional family meets ∪R^{−i}W in a set of parameters of measure zero.

| | Smania | Theorem A |
|---|---|---|
| flow | strongly compact, C² | quasilinear, not compact, loses a derivative; two-norm estimate |
| leading direction | any finite dimension, pointwise domination | dimension 1, absolute domination, oriented |
| hypothesis that excludes attractors | transversal empty interior, **assumed** | (F), from which empty interior on lines is **derived** |
| closeness | to individual orbits of Ω | to the set S |
| symmetry | none | dilations; the scale u_\* depends on the datum |
| conclusion | measure zero in generic families (stronger) | meagre |

 *So Theorem A is not a special case of it.* The dense image of the linear evolution has the same role as [EE] Lemma 6.1. His result suggests a measure version of Theorem A. His introduction names Bowen (stable set of a basic set of a C² diffeomorphism has measure zero if and only if its interior is empty) and Alves–Pinheiro (partially hyperbolic horseshoes).
- **Bonatti–Crovisier, arXiv:1401.2452 [opened, introduction].** A compact partially hyperbolic set K with TM|K = E^c⊕E^{uu} lies in a locally invariant center submanifold if and only if W^{uu}(x)∩K = {x} for all x ∈ K. This hypothesis is stronger than (F): the horseshoe satisfies (F) and not this. For such K, orbits that stay near K lie in a submanifold of positive codimension or leave. Finite dimension, diffeomorphisms.
- **Chen–Hale–Tan, J. Differential Equations 139 (1997) 283.** Original not opened. I read the restatement as Theorem 3.10 of arXiv:2401.01475: invariant foliations near **one fixed point** of a semiflow in a Banach space with a spectral gap α₀ > α₁. It covers a stationary S and not a general S.
- **Bates–Lu–Zeng, Mem. AMS 645 (1998), and Trans. AMS 352 (2000), no. 10.** *Not opened* (access refused). By search summaries and the bibliography of Zeng, EJDE 1999 no. 16: compact normally hyperbolic invariant **manifolds** of C¹ semiflows. A chaotic S that is not in such a manifold is outside this setting.
- **Hirsch–Pugh–Shub; Bowen; Bowen–Ruelle; Alves–Pinheiro:** *not opened*. Known to me through the texts above and search summaries. One of these (arXiv:0804.2562, summary only) states: a basic set is an attractor if and only if its stable set has positive volume.
- **Decision.** Theorem A is not a special case of a theorem that I found. In finite dimension its content is a short consequence of the known fact that an attractor contains its strong unstable leaves. The parts specific to the model are the loss of a derivative, the free scale, and the shells. The search was six web queries, one arXiv query, and five texts opened in part, so **no claim of novelty is supported**.

---

## 9. Decision

**May later work build on Theorem A? Yes**, under these corrections:
1. State the data space Y and its topology, and "precompact in X^{k+1}" in the theorem.
2. State the order of constants in (F): ρ, then η(ρ), then ε, δ₀.
3. Add v ∈ X^{k−1} (2.3), the closed tube (2.4), β_C in the interval end (2.1), and the support of ℓ (4.1).
4. Replace "one maximum point" by "all maximum points".
5. Say that (D1) is absolute domination with an orientation, and that norm continuity of the splitting is a hypothesis.
6. Restate Proposition 8 for a class of sets that does not mention an attracted open set, or call it a reformulation of (R1).
7. Cite Smania 1508.07388 and Bonatti–Crovisier 1401.2452. Correct [TT] 4.5 on the entropy condition.

**What Theorem A gives, in plain words.** Take a given family of collapse patterns, possibly chaotic. Suppose that one kind of small disturbance grows faster than all others at every moment, and that this disturbance always pushes one bounded measurable number upward. Then smooth starting data that end in this family are exceptional.

**What it does not give.**
- It does not say that such a disturbance exists for an unknown family.
- It does not say that nearby data disperse or become trapped. They only leave this family. They can end in another one.
- It does not cover two equal leading rates with rotation, a leading direction that changes along the history (5.2), or growth that is only an average.
- It says nothing on strong censorship, on vacuum, or on limits that are not smooth.

**Which hypothesis is harder?** For a proof, **(D1)**. It is open already for one unknown periodic orbit, where (F) is automatic. It fails for K = 1/3, so its proof must use "untrapped". The heteroclinic cycle shows that it does not follow from growth at every repeating member. But **(F) is not a small addition.** Once (D1) holds, a chaotic attractor is excluded by (F) alone: (F) states that S contains no complete curve in the leading direction, and in finite dimension each attractor with (D1) contains one (4.4; in the model this is expected, not proved). For an unknown set (F) has the advantage that it is a pointwise sign, so it can be refuted or supported on examples. The explicit candidate max a already fails for solutions 4, (5,1), and (6,1) ([TT] table, [not checked] by me except solution 1).

**Not checked:** [EE] Lemma 6.1 and continuous dependence beyond [RE]; [GB] Sections 2 and 4 to 7; [RS] Theorem 5 beyond reading; the proofs behind (R2\*\*); the tables for all solutions except solution 1; Sections 1 to 3 of [TT], except the planar example.

**Files.** `review_topological_tools/flows.py`, `flows.log` (test systems), `solution1.py`, `solution1.log` (response of max a for solution 1; `data/` is a cache). Run inside the folder with `../.venv/bin/python`.

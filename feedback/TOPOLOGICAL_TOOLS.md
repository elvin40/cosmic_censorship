# Conley index, monotone functions, and invariant cones for collapses that do not repeat (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. All current methods (a growing mode from an invariant cone) apply to exactly repeating (periodic, echoing) solutions only. A collapse need not repeat; its limit set can be a general compact invariant set. This run tests tools that could reach the general case.

**Result.**
1. *Wazewski's principle and the Conley index do not give the stability statement.* They prove that an orbit stays in a set, not that it is exceptional. "S lies in the common boundary of two open invariant sets" implies that S is not asymptotically stable. It does not imply that the data with limit set S have empty interior. An explicit planar flow is a counterexample (Section 1).
2. *Monotone functions.* No candidate is monotone and scale invariant. Quantities that are monotone up to scaling exist for every rescaled flow and restrict nothing. A distance that the flow does not increase cannot coexist with a growing direction (Section 2).
3. *Order.* Christodoulou, Liu-Li, and Li do not use an order on data that the nonlinear flow preserves. They use one scalar affine equation on the past cone and monotone functions along one solution (Section 3).
4. **A positive result for limit sets that need not repeat (Theorem A).** Suppose that the linearized flow over a smooth compact limit set S has one dominant growing direction v, which is not the choice of the singular time. Suppose that one bounded, dilation-invariant scalar F of the cone data increases in the direction v at every state of S. Then the smooth data with limit set in S are meagre. **The set S can be chaotic. The earlier condition "topological entropy below the growth rate" is not needed.**

**Implication:** the general instability statement can now be reduced to inequalities of the same type as for one echoing solution: a cone condition at all states of the limit set, and the sign of one scalar response. Neither is proved for an unknown limit set, so no case of either conjecture is proved.
**Verdict: bad for the Conley index and for Lyapunov functions, good for the cone method, neutral for the conjectures.**

One author (AI), no second reader. Marks: **PROVED HERE** (argument here, from the named inputs, not refereed), **CITED** (text opened, identifier given; otherwise the entry says "not opened"), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. "num" = double precision without error bounds. Scripts and logs: `topological_tools/`.
[GB] GROWTH_B, [EE] EXIT_ECHO, [Ly] LYAPUNOV, [GM] GLOBAL_MONOTONE, [MV] MONOTONE_VACUUM, [RS] ROUND_SMOOTH, [CT] CONE_THEOREM, [IT] IDEA_TOPOLOGY.

---

## 0. Setting, earlier results, and verdicts

**Flow.** Model: Ric = 2dφ⊗dφ, spherical symmetry, regular center. h = ∂_r(rφ) on the outgoing cone of a central point with proper time u. For a chosen time u_*: T = −log(u_*−u), x = r/(u_*−u), H(T,x) = h. H solves an autonomous equation ([EE] (2.2)). X^j = C^j([0,X])/constants, X slightly beyond the past cone C. *State* = H(T,·). **A change of u_* at a fixed cone is a dilation x → sx of the state.** Its linear effect along the flow is E_tr = ∂_TZ+x∂_xZ, with rate 1. This growing direction exists at every state, and it only moves the label of the singular point.

**P_R** = smooth data with first singular central point at label ≤ R and no trapped sphere before it. P_R is closed. The stability statement in this model is: int P_R = ∅ for each R ([RS] 2.6).

**Earlier work, not repeated here.**

| file | established | refuted |
|---|---|---|
| [Ly] | an explicit decreasing energy for the linearized flow at K = 1/3; a Lyapunov function on eternal smooth limits that detects K = 1/3 only | a strict Lyapunov function continuous in C^ρ, ρ < 1/2, on all smooth orbits (of each finite order: outline). Reason: orbits that leave K = 1/3 and return to it |
| [GM] | the inverse evolution preserves the sign of h for untrapped cones; the jumps of the first singular label are meagre without any order | orders by φ_v, θ², or m(r) on data; strong order preservation in C^ρ, ρ < 1/2; the covariance order for the evolution |
| [MV] | W = 8πs−∮θ_out dA is nondecreasing on one vacuum past cone | strict invariant functionals in vacuum (Bianchi II solution with golden-ratio exponents) |
| [GB] Theorem 1 | data with limit set S are meagre if a growing direction dominates **and** h_top(S) < growth rate | "blueshift alone gives growth" (K = 1/3) |
| [IT] | conditional counts of threshold solutions; homology cannot exclude a stable naked solution | – |

**Verdicts.**

| tool | verdict | failing or missing hypothesis |
|---|---|---|
| Wazewski's principle | **does not apply** to the stability statement | its conclusion is existence of an orbit that stays; the statement needs that such orbits are exceptional |
| Conley index | applies to S under compactness and isolation (1.4, OUTLINE); **does not give the statement** | "index not that of an attractor" does not exclude an open basin when neutral directions exist (1.3) |
| S in the boundary of trapped data | at the level of data it **is** the statement; at the level of states it is weaker | 1.2, 1.3 |
| strict Lyapunov function | **does not apply** | existence is equivalent to the absence of nonrepeating chain recurrence (2.3); refuted in C^ρ by [Ly] |
| nonexpansive distance, Hilbert metric for the nonlinear flow | **does not apply** | excluded by each growing direction (2.4); the flow is not homogeneous and preserves no known order |
| Hilbert metric for the linearized flow | **applies under a cone hypothesis**: gives the growing direction | the invariant cone at each state of S |
| Hirsch's generic convergence | **does not apply** | strong order preservation ([GM] 3.3); also its conclusion contradicts several known solutions (3.3) |
| cone field plus one increasing scalar (Theorem A) | **applies under two named hypotheses** (D1), (F) | both open for unknown S |

---

## 1. Wazewski's principle and the Conley index

### 1.1 Statements
- **Index [CITED: arXiv:2305.12877, Section 2, which refers to Rybakowski].** N is *admissible* if for t_n → ∞ and orbits in N up to t_n the end points have a convergent subsequence. For an isolated invariant set K with admissible isolating neighborhood there is a block B with exit set B⁻, and h(K) = [B/B⁻]. "If B⁻ = ∅ then we put h(Φ,K) := [(B ∪̇ {a},a)]". Property (H1): "if h(Φ,K) ≠ 0, then K ≠ ∅".
- **Infinite dimensions.** Rybakowski, *On the homotopy index for infinite-dimensional semiflows*, Trans. AMS 269 (1982) 351. The publisher page refused access; I have only a search summary of its abstract: semiflows whose solution operator is eventually a conditional α-contraction; it names Wazewski's principle as an application.
- **Wazewski's principle** in this language is (H1): if B⁻ is not a deformation retract of B in the sense that h ≠ 0, some orbit stays in B. The direction is existence.

> **Proposition 1 [PROVED HERE, elementary].** *Let B be a connected isolating block with admissible B, exit set B⁻. (i) If B⁻ ≠ ∅, the reduced H₀ of B/B⁻ is 0; if B⁻ = ∅ it is not 0. (ii) If B⁻ is the union of two nonempty sets that are open in B⁻ and disjoint, then H₁(B/B⁻) ≠ 0, so the invariant set in B is not empty.*
> *Proof.* (i) is the definition. (ii) The pair sequence H₁(B,B⁻) → H̃₀(B⁻) → H̃₀(B) = 0 is exact and H̃₀(B⁻) ≠ 0. ∎

So the index records for stability only "exit set empty or not". Two exits (trapping and dispersal) give a nontrivial index. This proves that a solution exists between the two outcomes. It is the usual argument for critical solutions. A connected curve of data gives the same without an index.

### 1.2 "S lies in the boundary of the trapped data"
Let 𝒢 = data with a trapped sphere before the first singular point, and ℛ = data without a singular point.
- 𝒢 is open: openness of trapping on a compact region. {V > v} is open for each label v. *Published pieces, in rough classes [CITED]:* Li, arXiv:2508.07655, last remark of the introduction, states "𝒢 is open in 𝒜" for absolutely continuous data, and writes the good data as ∩_N(ℛ_N∪𝒢) with ℛ_N open.

> **Proposition 2 [PROVED HERE].** *(i) x ∈ P_R is a limit of data outside P_R if and only if x ∈ ∂P_R. (ii) ∂P_R is nowhere dense. So threshold data are exceptional without any argument on modes. (iii) "Every x ∈ P_R lies in the boundary of the complement" is the stability statement itself.*
> *Proof.* P_R is closed; the boundary of a closed set is nowhere dense; (iii) says int P_R = ∅. ∎

**So the data-level formalization is correct and contains the whole difficulty.** Critical collapse data (between trapping and dispersal) are never the problem. The problem is a possible open set of data that is not near either outcome.

### 1.3 At the level of states the boundary condition is weaker
Let 𝒯 = set of states whose evolution, inside the domain of dependence of [0,X], has a trapped sphere or no singular point. Let S be compact and invariant.

> **Proposition 3 [PROVED HERE; input for (iii): [EE] Addendum 2.4, reviewed].** *(i) If a point of S lies in the closure of 𝒯 and S∩𝒯 = ∅, then S is not an attractor of a neighborhood of states W with W∩𝒯 = ∅. (ii) This does not imply that the set of data with limit set S has empty interior. (iii) If S is one echoing orbit without neutral physical mode and S meets the closure of 𝒯, then S has a physical growing mode. So the data with limit S are meagre ([EE] Theorem 5).*
> *Proof.* (i) is immediate. (ii) Take x′ = x²/(1+x²), y′ = xy−y³ in the plane, S = {0}. U₊ = {x > 0, y > 0} and U₋ = {x > 0, y < 0} are open, disjoint, forward invariant, and 0 is in the closure of both. If x(0) < 0, then x ↑ 0 and y → 0, so S attracts an open set. S is also an isolated invariant set: on a bounded full orbit near 0, x is monotone and must be 0, and then y′ = −y³ leaves backward. (`examples.py`: 200 of 200 starts with x < 0 converge.) (iii) If there is no growing mode, a neighborhood of S converges to S for a suitable u_*, so it does not meet 𝒯. ∎

- In the example the exit set is nonempty and lies on one side. **The index is not that of an attractor, and the basin has interior.** The failing hypothesis is the absence of neutral directions.
- For hyperbolic sets the gap closes in finite dimension: a basic set whose stable set has interior is an attractor (Bowen; search summary only, not opened). An attractor can still be chaotic. Then S∩cl 𝒯 = ∅ is consistent. So the index does not exclude it.

**In the raw flow the index gives a false signal.** At K = 1/3 the only growing direction is E_tr. So S = {K = 1/3} has a nonempty exit set on two sides (earlier and later singular point), and its index is that of one growing direction. But an open set of data converges to it. Each use of the index must first remove the choice of u_*, for example by a centering condition as in ONE_EXIT 2.3. Dispersal then does not appear as an exit through the boundary of a small neighborhood. It appears only after the orbit has left.

### 1.4 The substitute for compactness [OUTLINE]
*Let S be compact in X^{j+1} with regular centers, a uniform blueshift gap c, j > (1−c)/c, and interior rays that come from C ([GB] (K1) to (K3)). A small closed X^j neighborhood N of S is admissible.*
*Reason.* ∂_x^jH obeys a transport equation with factor e^{−νT}, ν > 0, plus terms that contain only averages or lower derivatives of H. On bounded sets of X^j these terms are equicontinuous. So the evolution over the time T is e^{−νT}·(bounded) plus compact on N, for each T. The measure of noncompactness of the end points is then 0. *Not written:* the terms at x = 0 and the bound for the perturbed rays. This is the nonlinear form of L5. It says that L5 is the correct substitute, near a limit set with a gap. Without the gap or the regular centers (alternative (β) in OPEN_PROBLEM 1.3) nothing replaces it.

### 1.5 What the literature proves for the scalar model

| statement | status |
|---|---|
| trapped surface from enough mass in a thin annulus: η₀ > c₁δ₀ log(1/δ₀), δ₀ ≤ c₀ | theorem of 1991. CITED through math/9901147, "Theorem\*" (opened); original not opened |
| small total variation implies a complete solution; singular point implies 2m/r does not tend to 0 | theorem of 1993. CITED through 1710.02922 and 2508.07655 (opened); original not opened |
| examples of naked singularities with rough data | theorem of 1994. CITED through 2508.07655; original not opened |
| each exceptional datum lies on a 2-plane of data that otherwise leave the exceptional set, class BV∩L¹ | math/9901147, Theorem 4.1 (opened) |
| exceptional data are in the boundary of *trapped* data | yes in BV and AC. *Not known in C^k, k large, or C^∞* |
| naked self-similar data are in the boundary of *dispersing* data | not known: "It is not known whether dispersive perturbations exist for continuously self-similar naked singularity solutions of scalar field even in numerical level" (2508.07655, introduction) |

**Verdict on tool 1: does not apply.** It can organize the search for critical solutions. It cannot replace the instability estimate.

---

## 2. Monotone functions and distances

### 2.1 Candidates

| quantity | monotone along the rescaled flow? | mark |
|---|---|---|
| Hawking mass m on C | decreases toward O; weight 1 under scaling. The rescaled value m/r_C = μ_C/2 is not monotone | PROVED HERE, see 2.2 |
| a_C = μ_C/(1−μ_C) | a_C′ = (1+a_C)(a_C−ζ²): no sign. It ranges over [0.270, 0.503] on echoing solution 1 | identity: [CT] Lemma 1; num |
| Bondi mass | nonincreasing in retarded time; it is not a function of the state inside C. It tends to a number ≥ 0 that later data can change | CITED [GM] 2.3 |
| ∫₀¹θ² dx/x | [1.02, 1.82] on solution 1, so not monotone | num, two grids |
| total variation of h on [0,1] | [3.02, 3.97] on solution 1; [3.60, 5.33], [4.11, 6.56], [4.56, 7.76] on solutions 2, 3, 4. Not monotone | num, two grids each |
| γ = ∫a_C dt | nondecreasing, unbounded; a function of the history | CITED math/9901147, Section 2 |
| Hilbert metric | 2.4 | |

A continuous function of the state that does not increase is constant on each echoing orbit. So one nonconstant value over a period refutes it.

### 2.2 Monotone up to scaling: always available, no content
> **Proposition 4 [PROVED HERE].** *(i) For each solution −log r_C is strictly monotone and changes by an additive constant under scaling. So every rescaled flow, chaotic or not, has a strictly monotone function of nonzero weight. Its existence restricts no limit set. (ii) Let V(t,z) ≥ 0 be a continuous additive cocycle over a compact invariant set. If V(t,x) is bounded along one orbit, then V ≡ 0 on the limit set of that orbit. If it is unbounded, nothing follows. (iii) On C, ∫a_C dt−∫ζ²dt = log(1+a_C) up to a constant. So ∫a_C dm = ∫ζ² dm for each invariant probability measure m on limits for which a_C is bounded and the identity passes to the limit.*
> *Proof.* (i) is clear. (ii) If V(s,z) = d > 0 at a limit point z, then V increases by at least d/2 on infinitely many disjoint intervals. (iii) (log(1+a))′ = a−ζ²; integrate over long times. ∎

*Use of (ii).* For V = γ: γ bounded gives a_C = 0 on all limits. This is Lemma 2 of math/9901147. At a singular point γ is unbounded, and LaSalle's principle has no more content. **This is the correct weaker statement: a function that is monotone modulo scaling gives rates and means, and no recurrence statement.**

### 2.3 What a strict function would mean
> **Proposition 5 [PROVED HERE, given Conley's theorem].** *Let 𝒜 be compact with a continuous flow, and Per the set of its fixed and periodic orbits (repeating solutions). (a) If L is continuous, nonincreasing, and strictly decreasing off Per, each limit set lies in Per. (b) If the chain recurrent set of 𝒜 is Per, such an L exists. (c) If L is as in (a) and L(Per) is totally disconnected, the chain recurrent set is contained in Per.*
> *Proof.* (a) LaSalle: L is constant on ω(x), so no orbit in ω(x) is outside Per. (b) Conley's complete Lyapunov function is strictly decreasing off the chain recurrent set. (c) For a value c ∉ L(Per) between two values, {L ≤ c} is mapped into its interior by each positive time, since the level {L = c} contains no point of Per. So chains cannot return across c. ∎

*Source for (b):* Theorem 2.8 of arXiv:1704.07264 (opened), stated for homeomorphisms of a compact metric space; apply it to the time-one map (its chain recurrent set is that of the flow; standard, not opened).
**So "find a Lyapunov function that is strict off echoing solutions" is equivalent, up to (c), to "no nonrepeating chain recurrence in 𝒜". It is a reformulation of the wanted theorem.** It does not follow from general principles: for rough interiors the flow contains a full shift, and every monotone continuous function is constant ([Ly] Theorem 3).

### 2.4 Distances that the flow does not increase
> **Proposition 6 [PROVED HERE; inputs [GB] Lemma 4, [EE] Lemma 6.1; for (ii) [Ly] Lemma 1].** *(i) Let S carry a dominated growing direction. No distance d that is continuous in X^{k−1} is nonincreasing along the flow for pairs near S. (ii) No distance that is continuous in C^ρ, ρ < 1/2, is nonincreasing on all smooth orbits, even near K = 1/3.*
> *Proof.* (i) Take pairs near S with initial difference in the cone and of size tending to 0. They reach a separation δ₀. The pairs at separation δ₀ are precompact, so d ≥ c > 0 there. The initial distances tend to 0. (ii) Let S_t be an orbit with S_t → B = K = 1/3 for t → ±∞ in C^ρ. Then d(S_t,B) ≤ d(S_{−s},B) → 0. So S_t = B. ∎

**Hilbert's projective metric.** *Birkhoff's theorem [CITED: Lemmens-Nussbaum, arXiv:1304.7921, Theorem 2.9]:* a linear map L with L(C) ⊂ K has contraction ratio tanh(Δ(L)/4), Δ = projective diameter.
- *Linearized flow:* linear, so the theorem applies as soon as a cone is invariant. It gives convergence of directions to one ray, that is, the leading growing direction. The hypothesis is the cone condition, which is (K1′) to (K3) of [CT] for one echoing solution. **Applies under the cone hypothesis.**
- *Nonlinear flow:* one needs a map that preserves the order of a cone and is homogeneous. φ → sφ is not a symmetry of the equations, and the known orders are not preserved ([GM] 4). **Does not apply.** Also a strictly contracting metric permits at most one repeating solution, against several known ones (num).

**Verdict on tool 2: does not apply** as a route to a theorem on limits. The failing hypothesis is strictness for (2.3), and nonexpansion for (2.4).

---

## 3. Order and comparison

### 3.1 What the three instability proofs use
Notation of the sources. All texts opened: math/9901147 (Sections 2, 4, theorem statements), 1710.02922 (introduction, equations, instability theorems), 2508.07655 (introduction, last section).

| source | monotone facts | how instability follows |
|---|---|---|
| Christodoulou 1999 | (a) γ(t) on the past cone C is nondecreasing. (b) On C: θ₀(t) = e^{γ(t)}(θ₀(0)−I(t)) (his (2.9a)), where γ and I depend only on the interior. (c) the mass is monotone along each cone where untrapped, and the 1991 criterion turns a mass excess in a thin annulus into a trapped sphere | a perturbation outside C does not change γ and I. A change λ₁ of θ₀(0+) gives λ₁e^{γ} → ∞. If θ₀(0) = lim I, a second function f₂ with averages of size g(s) = e^{−γ/4}, s = e^{−t−5γ}, is sufficient (Theorem 3.1) |
| Liu-Li | the lapse Ω₀ on C decreases to 0: ∂_u log Ω₀ = −ψ²/(2\|u\|). The mass increases outward | direct lower bound for rLφ on a thin slab (estimates in L^∞), then the criterion of 1991. No contradiction argument |
| Li | the same on a sequence of ingoing cones 𝒩_n that tend to C from inside, with Ω²_{0,n} decreasing to 0 along each cone | bumps at 𝒩_n. The past of 𝒩_n is not changed. For the self-similar family, C^{p/(1−p)}, p < k²; for general singular data, BV |

**None of them compares two solutions by an order that the full flow preserves.** The comparison is this: the difference of two solutions with the same interior satisfies, on C, the scalar linear equation δθ′ = a_Cδθ with a_C ≥ 0. This preserves the sign. It is an order on one number, on one cone.

### 3.2 What stops the argument for smooth perturbations
> **Lemma 1 [PROVED HERE, for γ = κt+O(1), 0 < κ < 1].** *Let the datum and the perturbation f be smooth at C, f = 0 inside C. Then f(0+) = 0, and the average in Theorem 3.1 of math/9901147 satisfies h(s) = O(s²), while g(s) is comparable to s^{κ/(4(1+5κ))}. So h/g → 0 and neither alternative applies.*
> *Proof.* s = e^{−t−5γ} gives e^{−γ/4} ~ s^{κ/(4(1+5κ))}, an exponent below 1/24. e^sθ(s)−θ(0) = O(s). ∎

A smooth f that vanishes inside C vanishes to infinite order at C, and its part near C decays in the rescaled picture ([GB] Section 5, OPEN_PROBLEM 3.14). For a smooth perturbation inside C the interior changes, γ and I change, and the scalar equation has a source without sign. Li's bumps avoid this by a start at 𝒩_n; their size in C^j tends to 0 only for j below the threshold.

### 3.3 Hirsch's theory
- *Theorem [CITED: math/0605202, as quoted in [GM] 3.1]:* for strongly order-preserving semiflows generic (prevalent) orbits converge to equilibria. *Theorem [CITED: 1906.07688, abstract]:* "monotone maps in strongly ordered spaces do not have chaotic attracting sets."
- *Check.* Closed order: refuted for φ_v, θ², m(r) ([GM] 4.3, 4.4). Strong order preservation: refuted in C^ρ, ρ < 1/2, for each closed order that compares K = 1/3 with one state of the returning family ([GM] 3.3). The untrapped wave system for given geometry is competitive ([GM] 4.2). **Does not apply.**
- *Order by a cone field that varies with the state.* Forni-Sepulchre (arXiv:1405.6298, opened) study flows whose linearization contracts a cone field K(x) ("differentially positive"). Their Theorem 4: under bounded orbits and a technical assumption, each limit set is either a curve along the leading direction (fixed point, closed orbit, fixed points with connecting arcs), or nowhere tangent to it. They say of the second case that such limit sets "cannot be attractors". They call the genericity argument rigorous for constant cones on vector spaces.
- *For a varying cone field that remark needs one more hypothesis [PROVED HERE by example].* The solenoid flow has the contracting cone |δw| ≤ δϑ around its expanding direction, and it is an attractor. Its closed conal curves (circles) are the reason. Niu-Wang (arXiv:2405.11434, opened) assume exactly this: "globally orderable", which excludes closed conal curves, together with invariance of the cone field and the metric under linear identifications of all tangent spaces. They then prove generic convergence to one equilibrium.
- *Check for the scalar model.* Finite dimension, or a cone field with the same shape at all points: fails. Convergence to an equilibrium: too strong, and not needed. **The idea transfers in a weaker form: a bounded scalar that increases along the cone replaces global orderability, and "the basin is meagre" replaces "convergence". This is Theorem A.**

---

## 4. Theorem A: limit sets that need not repeat

### 4.1 Hypotheses
S is a compact invariant set of states, compact in X^{k+1}, with full orbits, regular centers, no flat member, a uniform blueshift gap c, (k−1)c > 1, and interior rays that come from C ([GB] 3.1). These hold for the set 𝒜 in (R1) by its construction ([RS] Theorem 5).

> **(D1)** *There is a splitting X^{k−2} = ℝv(z)⊕E^{cs}(z) over S, invariant under the linearized flow S_T and continuous, with v(z) continuous, S_Tv(z) a positive multiple of v(Φ_Tz), |S_Tv| ≥ c₀e^{λT}|v|, ‖S_Tw‖ ≤ C₀e^{μT}‖w‖ on E^{cs}, μ < λ, λ > 0, and v not parallel to E_tr.*

By [GB] Lemma 3 this forces λ > 1 and E_tr ∈ E^{cs}. E^{cs} can contain growing, neutral, and tangent directions.

> **(F)** *There are a neighborhood of S and a function F on it, bounded by M, that depends on the state on [0,X′], X′ < X, and is unchanged by small dilations x → sx. There are c₁, ρ, ε, δ₀ > 0 with*
>  F(G+D)−F(G) ≥ c₁‖D‖ *for G within ε of z ∈ S, D = αv(z)+w, α > 0, ‖w‖_{k−2}+η‖D‖_{k−1} ≤ ρα, ‖D‖ ≤ δ₀.*

η is the constant of the cone lemma and can be small. If F is C¹ near S in X^{k−2}, (F) follows from DF(z)v(z) > 0 at each z ∈ S. For F = a maximum over x, the inequality at one maximum point is sufficient. *F is a function of the solution and the cone alone, because a change of u_\* is a dilation.*

### 4.2 Theorem
> **Theorem A [PROVED HERE; inputs [GB] Lemmas 3, 4, 5, [EE] Lemma 6.1, continuous dependence on regular triangles. [GB] has no full referee report].** *Let (D1) and (F) hold. Then the smooth data whose rescaled orbit is precompact in X^{k+1} with limit set in S are meagre. In particular S is not the attractor 𝒜 of (R1).*

*Proof.*
1. *Reduction.* As in [GB] 3.5 step 1 the set is covered by countably many sets A_{q,j,ε}: data, regular up to the central time q, for which a u_\* ∈ [q+1/j,j] exists such that the state is within ε of S in X^k on [q,u_\*). Each A is closed in an open set. Suppose that A has an interior point h₀, for the fixed ε chosen below.
2. *Cone for differences.* [GB] Lemma 4 holds with an aperture ρ in place of 1: the slower part is at most [C₀e^{μτ}+C₁e^{−ντ}+ηC(τ)+C(τ)(ε+δ₀)/η]α. Choose τ large, then η, then ε and δ₀, so that this is ≤ ρ·(new α). The sign of α is preserved, since v is oriented. With these estimates for all τ in [τ₀,2τ₀]: if a difference D of two states, *both scaled with the u_\* of the first one*, is in the positive cone and stays ≤ δ₀, it is in the positive cone at all later times ≥ τ₀, and ‖D(T)‖ ≥ c₂e^{λ′(T−T′)}‖D(T′)‖ for T ≥ T′, λ′ > 0. By [GB] Lemma 5 two such states have lifetimes that differ by a small relative amount when ‖D‖ ≤ δ₀, so the second state stays bounded in X^k.
3. *Line of data.* Let z ∈ S be near the state of h₀ at time q. By [EE] Lemma 6.1 there is a smooth W whose linear evolution at time q is close to v(z) in X^{k−1}. Put h_p = h₀+pW, p in a compact interval J around 0, all h_p ∈ A. For p < p′ let D_{pp′}(u) be the difference of the two states on the cone u, scaled with u_\*(p). At time q it is in the positive cone, with size comparable to p′−p. u_\*(p) is continuous ([GB] Lemma 5).
4. *First singular time.* Let p₀ be a minimum point of u_\* on J, u_m = u_\*(p₀). Assume that J contains points p > p₀; the other case is symmetric. All h_p, p ∈ J, are regular for u < u_m.
5. *Shells.* For r > 0 let u(r) be the first time at which sup{‖D_{p₀p}(u)‖ : p₀ ≤ p ≤ p₀+r} = δ₁, for a small δ₁ < δ₀. It exists and is < u_m by step 2, because T → ∞ for the solution p₀ as u → u_m. By continuous dependence u(r) → u_m as r → 0. Choose r₁ > r₂ > … , p_n ∈ (p₀,p₀+r_n] where the supremum is attained, and u_n = u(r_n), so that p_{n+1} < p_n, u_{n+1} > u_n, and ‖D_{p₀p}(u_n)‖ ≤ δ₁/4 for p ≤ p_{n+1}. Then at time u_n the states of p_{n+1} and p_n differ by at least δ₁/2 in the scale of p₀, and all scales u_\*(p)−u_n, p ∈ [p₀,p_n], are comparable.
6. *Each shell contributes a fixed amount to F.* Write F(p,u) for F on the cone u of h_p. Let u_n ≤ u < u_m. Divide [p_{n+1},p_n] into p_{n+1} = q₀ < … < q_N = p_n so finely that ‖D_{q_iq}(u′)‖ ≤ δ₀ for q ∈ [q_i,q_{i+1}] and all u′ ∈ [q,u]. This is possible, since [q,u] is compact and u < u_m. By (F), step 2, and the triangle inequality at time u_n,
 F(p_n,u)−F(p_{n+1},u) = Σ_i[F(q_{i+1},u)−F(q_i,u)] ≥ c₁Σ_i‖D_{q_iq_{i+1}}(u)‖ ≥ c₁c₂Σ_i‖D_{q_iq_{i+1}}(u_n)‖ ≥ c₃δ₁,
 with c₃ independent of n, u, and the division. (Here q in ‖D_{q_iq}‖ is a parameter; the lower end of the time interval is the time of step 3.)
7. *Contradiction.* For u ∈ [u_N,u_m) add n = 1, …, N: F(p₁,u)−F(p_{N+1},u) ≥ Nc₃δ₁. The left side is ≤ 2M. ∎

> **Corollary [PROVED HERE, same inputs].** *The data whose own limit set satisfies 4.1 with (D1) and (F) are meagre.* The constants are stable for limit sets close in the Hausdorff distance, so Lindelöf's theorem applies as in [GB] 3.6.1.

*Why entropy is not needed.* If the basin had interior, long arcs in the direction v would stay near S for all time. Their length grows without bound, and F grows by at least c₁ times the length. F is bounded.

### 4.3 When does (F) hold?
> **Proposition 7 [PROVED HERE].** *Near one echoing or self-similar orbit γ with (D1), (F) holds for some F.*
> *Proof.* Let ℓ(τ) be the periodic left eigenvector of the leading mode, ⟨ℓ,v⟩ = 1. It annihilates ∂_TZ and E_tr, so also x∂_xZ. Near γ choose the phase τ(G), if γ is not stationary, and the dilation s(G) by conditions with functionals dual to ∂_TZ and x∂_xZ. These two are independent at every phase of an echoing Z: if E_tr = c∂_TZ at one phase, the linearized flow gives e^TE_tr(Φ_TZ) = c∂_TZ(Φ_TZ) for all T. The right side is bounded and E_tr does not vanish ([GB] 3.1), a contradiction. The same argument excludes ∂_TZ = 0. Put F(G) = ⟨ℓ(τ),G_s−Z(τ)⟩. At γ, DF(D) = ⟨ℓ,D⟩. Near γ the error is ≤ Cε‖D‖_{k−1} ≤ Cε(ρ/η)α, small for ε small. ∎

So (F) is a condition only when S contains recurrence beyond one orbit. It excludes exactly the solenoid type: on a long unstable arc of the solenoid the net change of each continuous scalar stays bounded (`examples.py`: arc lengths 2 to 256, oscillation 2.23).

**Explicit candidate.** F = max over r of 2m/r on the cone, equivalently max a. It is dilation invariant, and DF(v) = δlog(1+a) at the maximum point, up to a positive factor. Test on leading modes, v normalized to supremum 1 (`modes.py`, `collar.py`, `scan.py`) [num]:

| solution | leading rate | minimum, maximum over the period of δlog(1+a) at the maximum of a on [0,1] | response at C, minimum and maximum | explicit F usable? |
|---|---|---|---|---|
| 1 (48, 64 nodes) | 2.674 | **0.028, 0.61** | 0.025, 0.39 | **yes:** the maximum is inside (0,1) at all phases |
| 2 (two grids) | 2.877 | 0.022, 0.41 | 0.022, 0.54 | not decided: at 22 of 401 phases a still increases at x = 1.08 |
| 3 (two grids; collar to 1.08) | 3.092 | 0.012, 0.25 (collar 0.009 to 0.011, 0.24) | 0.022, 0.45 | not decided, 29 of 401 phases |
| 4 (two grids) | 3.213 | **−0.009**, 0.16 | 0.017, 0.41 | **no** |
| (3,2), one grid | 2.557 | 0.013, 0.46 | 0.014, 0.51 | not decided |
| (5,1), (6,1), one grid | 2.32, 2.27 | **both signs** (0.024 against −0.58; 0.031 against −0.55) | one sign: 0.012 to 0.58; 0.016 to 0.56 in size | **no** |

- A second family, log(1+a) at the point where ∫₀^x a dx/x has a given value, works for solution 1 (minimum 0.067) and fails for the others.
- **The response at the past cone C has one sign for all seven solutions.** But log(1+a_C) is not a function of the cone data alone: C depends on the unknown singular time. To use it one needs a bound for the change of u_\* along the line of data, for example u_\* of bounded variation with a small constant. I did not find one [OPEN].
- One F must work on all of S. The table tests one orbit at a time.

### 4.4 Controls

| control | (D1) | (F) | conclusion of Theorem A | correct? |
|---|---|---|---|---|
| echoing solutions 1 to 4 | holds, num ([GB] 3.7) | Proposition 7 | data with this limit are meagre | yes, agrees with [EE] Theorem 5 |
| K = 1/3 (open basin) | **fails**: the only growing direction is E_tr | – | none | yes |
| K = 0.576 | holds, rate 1.064, num | Proposition 7 | meagre, although trapped | yes |
| Christodoulou's rough examples | outside the class: not smooth at C, so the gap condition on k fails | – | none | yes |
| stable naked sigma-model solution | fails, N = 0 | – | none | yes |
| solenoid (open basin) | analog holds | **fails** | none | yes, and it shows that (F) cannot be dropped |
| planar example of 1.3 | fails (neutral) | – | none | yes |
| stored finite-dimensional systems (`three_inputs/`) | fail: linear periodic systems of dimension 4 without physical growth | – | none | consistent; they do not test Theorem A, which concerns nonlinear limit sets |

### 4.5 Reduction of the general statement
> **Proposition 8 [PROVED HERE; inputs [RS] Theorems 5, 7, Theorem A].** *Suppose that each compact set 𝒜 as in (R1) satisfies (D1) and (F), and that (R2\*\*) holds. Then smooth data with complete null infinity are residual.*

*Named inequalities.*
- **(D1)** follows from an invariant cone field: a family of cones 𝒞(z), z ∈ 𝒜, not containing E_tr, that S_τ maps into the interior, with uniform projective diameter, and growth of a positive functional above e^{τ}. For one echoing orbit these are the conditions (J1) to (K5) of [CT]. For a general 𝒜 the periodic closing conditions (K2), (K3) are replaced by "the width at Φ_τz is below the width allowed there", for every z. [OUTLINE; the passage from cones to a splitting is standard in finite dimension, and I opened no source for Banach spaces.]
- **(F)** is one scalar inequality at each state.
- *First failing line:* (D1) for an unknown 𝒜. **It must fail for some hidden sets (K = 1/3). So a proof must use "untrapped" exactly there.** Theorem A does not use the exterior.
- Not covered: a leading complex pair (two-dimensional growing plane), neutral directions only, no growth, and physical rates between 0 and 1 alone. For the first case the scalar F must be replaced; I have no version.

*Compared with the earlier sufficient condition (S) of R1 4.3 (dominated growth and entropy below the rate):* (F) is not weaker or stronger in general. It is a pointwise inequality that can be tested on known solutions. Entropy cannot.

**Vacuum [HEURISTIC].** The scheme should transfer if N > m is replaced by domination over the directions that move the vertex, and F by an isometry-invariant scalar of the rescaled past set. In vacuum E_tr has more components (time and space shifts). No scalar with a sign is known (OPEN_PROBLEM Section 8, row L4).

---

## 5. Weak points, and search record

### 5.1 Check first
1. *Theorem A, step 2:* the version of [GB] Lemma 4 with aperture ρ and for all τ ∈ [τ₀,2τ₀]. [GB] was used in reviewed files, but I found no referee report on its Lemmas 4 and 5.
2. *Theorem A, step 5:* the time u(r) must be before u_m. This uses growth of D_{p₀p} on the full lifetime of p₀ and closeness of lifetimes for ‖D‖ ≤ δ₁.
3. *Theorem A, step 6:* the growth constant c₂ must not depend on the division. The scale of each difference is u_\*(q_i)−u; F does not see the scale. The solutions q_i can have clocks T that differ much at u near u_m; only monotonicity of growth in u is used.
4. *Proposition 7:* the conditions that define τ(G) and s(G) lose one derivative. The error is therefore measured in X^{k−1}.
5. *1.4* is an outline. *Proposition 5 (c)* uses compactness of 𝒜.
6. *Table 4.3:* linear modes in double precision. For solutions 2, 3, and (3,2) the maximum of a can lie outside the computed region. (3,2), (5,1), (6,1): one grid. The backgrounds of solution 1 and of the others come from two solvers of this project. (2,1), (3,1), (4,1), and solution 5 were not run here.
7. In the reports [Ly], [GM], [MV] that I use as inputs I checked no proof again.

### 5.2 Prior work
- *arXiv interface (12 queries):* "Conley index" in gr-qc: one paper, arXiv:2604.04994 (homogeneous scalar-field cosmology; text searched), with no collapse and no threshold. "Wazewski" in gr-qc or with "blow-up", "isolating block", "monotone dynamical systems", "chain recurrent" in gr-qc: 0 results. "Differentially positive": 52 results, 15 titles read; four texts opened (1405.6298, 1511.06996, 2405.11434, 2410.11895). A query for cone fields of semiflows in Banach spaces: 0.
- *Web (11 queries):* nothing on Conley index, Wazewski, or monotone flows in critical collapse; Feng and others, 2303.09691 and 1603.05129 (cones of rank k in Banach spaces; search summaries), treat constant cones.
- *Zenodo (7 queries):* two replies invalid, two searches not restrictive (first titles irrelevant), two with 0 results, one with four results irrelevant by title. *Hexagon archive:* only through one web search, no hit; not searched directly. INSPIRE, OpenAlex, and GitHub were not queried in this run.
- *Closest known results to Theorem A:* Niu-Wang (finite dimension, globally orderable, convergence to equilibria); [GB] Theorem 1 (entropy condition). I did not find the statement "domination plus a bounded scalar that increases along the leading direction implies a meagre basin". Its finite-dimensional form is short and may be known. **No claim of novelty.**
- *Not opened:* Christodoulou 1991, 1993, 1994 (used through later papers); Rybakowski 1982 (access refused); Conley's monograph; Bowen; Hirsch's papers except one abstract; the proof parts of math/9901147 between Theorems 2.1 and 3.1.

### 5.3 Files (`topological_tools/`, run with `../.venv/bin/python`)
`state.py` (copy from `cone_theorem/`), `modes.py`, `scan.py`, `collar.py`, `examples.py`, and logs of the same names. The folder `data/` is a cache that the scripts write again in about two minutes.

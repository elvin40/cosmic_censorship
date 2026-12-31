# Cosmic censorship with a probabilistic notion of genericity

Independent proposal from random dispersive PDE and prevalence theory. Date: 2026-12-30.

Evidence levels used below:
- **proved**: the full argument is in this file.
- **proved from cited theorems**: the argument is in this file and uses published theorems as input.
- **computation**: scaling computation, not a proof.
- **cited**: from the literature. "(memory)" means that I did not reopen the source for this report.
- **given**: from the task statement.
- **conjecture**.

## 1. Result in brief

1.1. **Strategy.** Show that at every bad datum, at least one direction from a fixed *countable* list of smooth perturbations makes the datum good for a positive proportion of small amplitudes. Lebesgue density and Fubini then make the bad set shy (Theorem 2.1). The direction may depend on the datum. No stable manifold, spectral gap, or monotonicity is needed.

1.2. **What it gives now.** For the spherically symmetric Einstein–Maxwell–real scalar field system, two-ended data, C² formulation of strong cosmic censorship, the Luk–Oh theorems imply a measure version. For *every* admissible datum, *almost every* smooth random perturbation of an explicit type gives a C²-future-inextendible development (Theorem 5.1; proved from cited theorems). Luk and Oh state "open and dense" and "codimension at least 1".

1.3. **What it does not give.** For weak cosmic censorship with smooth data, the framework restates the difficulty. Section 4 proves that no random smooth field can use the blueshift mechanism at infinitely many scales. Section 6 gives the first failing lines in vacuum.

1.4. **Correction to the premise in the task.** "No open bad set" is not equivalent to "bad set is shy". Shy implies empty interior. The converse is false (Section 3.4).

## 2. The criterion

Let X be a separable Fréchet space of (free) data, G ⊂ X the good set, and B = X \ G the bad set.

### 2.1. Theorem (positive density along countably many directions). Proved.

Assume G is open (or replace G by an open subset and enlarge B). Let h_1, h_2, … ∈ X. Assume that for every x ∈ B there is an n with

    limsup_{r→0} (1/2r) |{ s ∈ (−r,r) : x + s h_n ∈ G }| > 0.        (D)

Then B is shy. One probability measure serves for all x: the law of Σ_n c_n t_n h_n, with t_n independent and uniform on [−1,1] and c_n > 0 decreasing fast enough for convergence in X.

*Proof.* Let B_n be the set of x ∈ B that satisfy (D) with index n.
1. *Measurability.* The map x ↦ |{s ∈ (−r,r) : x + s h_n ∈ G}| is lower semicontinuous because G is open. The upper limit may be taken over rational r. So B_n is Borel.
2. *One line.* Fix a line parallel to h_n and let E be its intersection with B_n. By the Lebesgue density theorem, almost every point of E is a point of density 1 of E. The set E does not meet G, so G has density 0 at such a point. This contradicts (D). So |E| = 0.
3. *All translates.* Condition on all t_m with m ≠ n. The remaining variable moves along a line parallel to h_n and has a density. So P(x + Σ c_m t_m h_m ∈ B_n) = 0 for every x. Take the union over n. ∎

### 2.2. Variant without openness. Proved.

Assume B is Borel, and that every x ∈ B has an n such that x is isolated in B ∩ (x + ℝh_n). Let B_n be the set of such x. If B is closed, each B_n is Borel. (For rational δ, the set where some s with 0 < |s| < δ has x + s h_n ∈ B is a countable union of projections of closed sets along compact intervals.) A set of isolated points of a subset of ℝ is countable, so B_n meets each line parallel to h_n in a countable set. The conclusion of 2.1 follows.

### 2.3. Converse. Proved.

If B is null on every line parallel to one h, then (D) holds at every x with density 1. So for a one-dimensional probe, (D) is *equivalent* to the prevalence statement. A positive proportion at each bad point improves itself to full proportion.

### 2.4. The Lipschitz-graph criterion is a special case. Proved.

Suppose B is contained in a countable union of sets S_i, and each S_i is a Lipschitz graph over a closed hyperplane complementary to some h_i. Then each line parallel to h_i meets S_i once, so B is shy.

A dynamical source of this cover is the following pair of statements:
- every bad datum has a limit set in a countable family of invariant sets;
- each such set has a stable set that satisfies a cone condition around an unstable direction reached by the data. That is: if x and x + s h are both in the stable set, then s = 0.

Theorem 2.1 replaces both statements by (D). It allows infinitely many unstable directions, no spectral gap, no convergence to a limit, and a direction that depends on the datum.

### 2.5. Why "countable" is essential.

- Christodoulou's Theorem 4.1 (Ann. of Math. 1999, arXiv:math/9901147; read for this report) says: for each exceptional ϑ there is a plane Π_ϑ that meets the exceptional set only at ϑ, and planes of different points are disjoint. The plane depends on ϑ: f_1 jumps at the singular cone, and f_2 depends on the blueshift along that cone.
- One line per point with no other bad point does **not** imply measure zero. Nikodym constructed a planar set of full measure in the unit square with exactly this property (cited, memory). Disjointness of the leaves does not repair this for general foliations (Milnor, "Fubini foiled", after Katok; cited, memory).
- So the published "positive codimension" is not formally a prevalence statement. A countable list, or an independent argument such as 4.4, is needed.

### 2.6. A dynamical sufficient condition for (D). Proved, given its hypotheses.

Let S_k(s) be the rescaled state of the solution with datum x + s h at a depth t_k → ∞. Assume amplitudes r_k → 0 exist such that σ ↦ S_k(r_k σ) converges pointwise on (−1,1) to a continuous curve Γ in a state space. Assume also that good states contain an open set U of states. If Γ contains **one** state in U, then (D) holds at x.

*Proof.* Γ^{-1}(U) is open and non-empty, so it has positive length. The set U is open, so the indicator of U is lower semicontinuous. Fatou's lemma gives liminf_k |{σ : S_k(r_kσ) ∈ U}| ≥ |Γ^{-1}(U)| > 0. ∎

### 2.7. Two sign corollaries. Proved.

- If, for each bad x and almost every small s, at least one of x + sh and x − sh is good, then the good proportion is at least 1/2. So (D) holds.
- *Monotone outcomes.* If the set of dispersing parameters is a lower interval and the set of collapsing parameters is an upper interval, then the bad parameters form an interval, possibly of positive length. Monotonicity alone does not make the threshold a single point. The step from "monotone" to "single point" is again (D).
- *Monotonicity is false in general.* On the line {s h} through Minkowski data, the solution disperses near s = 0. If large |s| of both signs collapses, the order is not monotone. No comparison principle for the vacuum equations is known to me.

## 3. Smoothed analysis, zero-one laws, and open sets

### 3.1. Smoothed analysis against prevalence. Proved.

Consider (S): for every x and every ε > 0, P(x + εG ∈ B) = 0, with G Gaussian.
- (S) for one ε implies that B is shy, with the law of εG as the test measure.
- (S) for ε implies (S) for every ε' > ε, because ε'G is in law εG plus an independent field.
- The passage to smaller ε is not automatic. In infinite dimensions the laws of εG and ε'G are mutually singular (Feldman–Hájek; cited, memory).
- If (D) holds with directions h_n in the Cameron–Martin space of G, then (S) holds for **all** ε. Reason: G = ξ_n h_n + (independent remainder) after normalization, with ξ_n Gaussian. Condition on the remainder.

So the countable-direction form is the right target. It gives the strongest version directly.

A quantitative version: let B_T be the set of data that remain near the bad regime to depth T, with B ⊂ ∩_T B_T. Suppose x, x + sh ∈ B_T implies |s| ≤ C e^{−λT}. Then P(x + εG ∈ B_T) ≤ C' ε^{−1} e^{−λT}, because a Gaussian coordinate of variance ε² has density at most of order 1/ε.

### 3.2. "Naked" is not a tail event. Proved.

Write G = Σ ξ_n h_n with finite combinations of h_n dense in X. A tail event is unchanged when finitely many ξ_n change.
- Suppose {x + G ∈ B} is a tail event for some x. Its probability is 0 or 1 by Kolmogorov's law. The law of G has full support, and the good set contains a non-empty open set, for example small data. So the probability is less than 1, hence 0.
- But the tail hypothesis already says that finite changes of coordinates never leave B (up to null sets). A finite change can move any datum close to Minkowski data. So the hypothesis holds only if the event is null. The argument is circular.
- Refinement of scale does not help. The outcome is decided at small scales near the singular point, but the *existence and position* of that point depend on the coarse coordinates.

### 3.3. The correct replacement: Lévy's zero-one law. Proved.

Let F_n be generated by the coarse coordinates ξ_1, …, ξ_n. Then P(bad | F_n) → 1_{bad} almost surely. Therefore:

> If, almost surely on the bad event, limsup_n P(good | F_n) > 0, then P(bad) = 0.

This is (D) in infinite-dimensional form. It converts "every fine perturbation works" into "a fixed positive fraction of fine perturbations works at infinitely many scales". This is the actual gain of the probabilistic framework. The fraction may depend on the datum.

It is **not** enough that a positive-probability mechanism exists once. The probability must stay bounded below as the remaining randomness shrinks. For a Gaussian G, P(good) > 0 always holds because of the open good sets, and it proves nothing.

### 3.4. Open bad sets, and what lies between.

- **An open non-empty bad set is not shy** in a separable space (proved: countably many translates cover X, so each probability measure charges some translate). No choice of smooth randomness avoids this. A measure carried by rougher fields does not test the smooth class: it lies outside the space whose translations define the notion.
- So a prevalence theorem for smooth vacuum data requires "no naked singularity with an open basin in vacuum". This is necessary, not only a feature of the method. Confirmed.
- **The converse fails.** A closed nowhere dense set can have positive measure on lines: take a fat Cantor set times a hyperplane (proved). A dynamical example is the real quadratic family. Hyperbolic parameters are open and dense, and the complement has positive measure (Jakobson; Graczyk–Świątek; Lyubich; cited, memory).
- For censorship, this scenario is: a nowhere dense set of naked data that has positive probability. Open-and-dense theorems do not exclude it. Condition (D) excludes it.
- **The answer depends on the space.** Zheng (arXiv:2605.16235, abstract read) states nonlinear stability of a family of self-similar naked singularities for the spherical scalar field, in a localized Hölder topology at the regularity of the background. In such a space the bad set has interior and is not shy. In rougher spaces the same solutions are unstable. A measure-theoretic definition does not remove this dependence.

## 4. Can randomness in smooth data use the blueshift?

### 4.1. Trapping condition with general accumulated blueshift. Computation.

Let v ≥ 0 be the initial advanced parameter measured from the singular cone, t the depth, and B(t) the accumulated blueshift. Set L(t) = t − B(t).
- A region of local size e^{−t} at depth t corresponds to initial width w(t) = e^{−L(t)}. Reason: the outgoing derivative of the area radius on the cone is multiplied by e^{−B}.
- The given energy condition is E(w) ≥ c e^{−t−B}, where E(w) is the initial pulse energy in [0,w]. Equivalently

      log 1/E(e^{−L(t)}) ≤ 2t − L(t) + C.        (T)

- *Check.* For B = κt and a derivative of Hölder size v^a, E(w) ~ w^{2a+1}. Then (T) becomes a + 1 < 1/(1−κ), that is a < κ/(1−κ). This is the given exponent e.

### 4.2. Growth of B that defeats each random class. Computation from (T).

A perturbation outside the cone must vanish at v = 0 to the order that its class permits. A Gevrey-σ function that is flat at 0 satisfies |f| ≤ exp(−c v^{−1/(σ−1)}). This exponent, and not the size exp(−c|ξ|^{1/σ}) of a Fourier component, is the relevant one for a perturbation that leaves the interior unchanged.

| Class of the perturbation outside the cone | Size at width w | Blueshift needed at a sequence of depths |
|---|---|---|
| Hölder a (derivative) | w^a | B ≥ (a/(1+a)) t |
| C^∞, size exp(−(log 1/w)²) | super-polynomial | B ≥ t − (1+o(1)) √t |
| Gevrey σ > 1 | exp(−c w^{−1/(σ−1)}) | B ≥ t − (σ−1) log t − C |
| Analytic | no non-zero flat function | impossible unless the width stops shrinking (B ≥ t − C) |

So the relevant regime is not "B super-linear in t". It is **mean blueshift rate tending to 1**, with a deficit t − B that is sublinear for general smooth fields and logarithmic for Gevrey fields. If B ≥ t − C along a sequence, the width does not shrink and every non-zero exterior perturbation satisfies (T).

In the spherical scalar model, the local rate is μ/(1−μ) with μ = 2m/r. A mean rate of 1 requires μ near 1/2 on average or excursions close to 1. I know of no naked example with mean rate 1. I did not prove that it is impossible.

### 4.3. Theorem (no universal smooth random field). Proved for criterion (T).

Set Φ_f(ℓ) = log 1/E_f(e^{−ℓ}).

1. If t − B(t) ≥ ct for some c > 0 and all large t, then no smooth f that is flat at the cone satisfies (T) at arbitrarily large depth.
2. If liminf (t − B(t))/t = 0, then some smooth flat f satisfies (T) at infinitely many depths.
3. For **every** probability law on smooth flat functions, there is a profile B with (t − B(t))/t → 0 such that almost surely (T) holds only up to a finite random depth.

*Proof.*
1. Smooth and flat gives Φ_f(ℓ)/ℓ → ∞, and (T) requires Φ_f(L) ≤ (2/c) L + C.
2. Choose t_n with t_n/L_n → ∞ fast along a subsequence (L_n = L(t_n)). If L_n stays bounded the claim is immediate. Otherwise, let f be the sum of bumps of width e^{−L_n} and amplitude e^{−t_n/2}. Its C^k norms are controlled by e^{kL_n − t_n/2} → 0. Its energy is about e^{−t_n−L_n}, which exceeds e^{−2t_n+L_n} for large n.
3. Almost surely Φ_f(ℓ)/ℓ → ∞. The variables M_ℓ = inf_{m≥ℓ} Φ_f(m)/m increase to ∞. Choose ℓ_k with P(M_{ℓ_k} < k) ≤ 2^{−k}. Borel–Cantelli gives a deterministic ψ → ∞, non-decreasing, with Φ_f(ℓ) ≥ ψ(ℓ) ℓ for all large ℓ almost surely. Define L(t) as the inverse of ℓ ↦ ℓ √ψ(ℓ). Then L(t)/t → 0, and (T) would need ψ(L) L ≤ 2 L √ψ(L) + C. This fails for large t. ∎

**Consequence for heavy tails and lacunary series.** The proposal in the task fails for every law, not only for Gaussian laws. A smooth sample path has scale-j component at most C_N 2^{−jN} for every N. So the events E_j = {component j ≥ 2^{−je''}} occur only finitely often *for every smooth path*. For independent components, Borel–Cantelli gives the exact equivalence: "E_j infinitely often with positive probability" is the same as "not almost surely smooth". Heavy tails can raise P(E_j) at finitely many scales, but P(E_j) must remain summable.

### 4.4. The causal argument that succeeds in rough classes, and its smooth limit.

In spherical symmetry with outgoing characteristic data, order the data by advanced time v and let F_v be the information in [0,v].
- The first singular cone v_0 is a stopping time for (F_v), by domain of dependence.
- Suppose the random field is causal: conditionally on F_{v_0}, the data after v_0 equal a known function plus an independent Gaussian term of exact local regularity H (for example ∫_{v_0}^{v} (v−s)^{H−1/2} dW_s).
- The zero-one law for the germ of dW at v_0 and Anderson's inequality give oscillation larger than w^{H+δ} at arbitrarily small widths, almost surely, for every known part.
- If H is below the threshold exponent of the background, trapped surfaces form at arbitrarily large depth. So naked first singularities whose exponent exceeds H have probability zero *for every initial datum*. **Evidence:** derived here from the given trapping criterion. The step from oscillation to the exact hypothesis of Christodoulou's Theorem 3.1 is not written out.

This argument handles the uncountable family of possible singular positions in 2.5. The strong Markov property replaces the countable list.

For smooth fields, the independent future part survives exactly when the spectral density S satisfies the Szegő–Kolmogorov–Krein condition ∫ |log S(ξ)|/(1+ξ²) dξ < ∞ (classical prediction theory; cited).
- Gevrey σ > 1 spectra satisfy it, analytic spectra do not.
- When it holds, the independent future part is flat at v_0, and 4.3 applies. So the argument stops at the smooth class. The obstruction is a prediction-theory statement: the past of a smooth random field determines its future at v_0 up to a flat error, and a finite blueshift rate does not detect flat errors.

**Conclusion of Section 4.** For smooth data, the exterior amplification mechanism cannot give genericity through any probability law, unless the mean blueshift rate is 1. The only remaining source is an instability of the interior, that is, sensitivity of the threshold as in Section 2.

## 5. A case where the strategy works: strong cosmic censorship in the charged spherical model

System: spherically symmetric Einstein–Maxwell–real scalar field, two-ended asymptotically flat admissible data AID(ω_0), ω_0 ≥ 3. Luk–Oh I and II (arXiv:1702.05715, 1702.05716; statements and the perturbation construction read for this report) prove:
- (a) There are functionals 𝔏 and 𝔏', one per end, such that if both are non-zero the maximal development is C²-future-inextendible.
- (b) 𝔏 is continuous in the data (their Theorem 4.2 in part II).
- (c) If 𝔏(Θ) = 0, add ε times a smooth pulse at large radius. Then |𝔏(Θ_ε) − 𝔏(Θ)| ≥ c_0 ε ϖ_i, with ϖ_i > 0 the initial mass and c_0 universal. This holds for all sufficiently large pulse radii and all sufficiently small ε, depending on Θ (Proposition 9.6).

Two features of (c) matter here.
- The perturbation is **linear in free data**. The end is parametrized by reduced data (r_*, ψ_*, ϖ_*, e, ∂_U r, ∂_V r, ∂_U ψ, ∂_V ψ), and only ∂_U ψ changes, by −ε χ(ρ − ρ_pert), with χ a fixed function. The constraints are then solved as ordinary differential equations.
- The only dependence on Θ is the position ρ_pert, and every sufficiently large position is allowed. So integer positions suffice. The list χ_n = χ(· − n) is countable.

### 5.1. Theorem. Proved from the cited theorems.

Let χ ∈ C_c^∞ satisfy their (9.11). Let t_n, t'_n be independent and uniform on [−1,1] (any bounded laws without atoms suffice). For Θ ∈ AID(ω_0) and an integer m, let Θ^t be the datum obtained by adding

    − Σ_{n≥m} ε e^{−n²} t_n χ(ρ − n)

to ∂_U ψ at the right end, and the mirror image with t'_n at the left end. Then for every Θ there is m_0(Θ) such that for every m ≥ m_0 and every ε ∈ (0,1], the maximal globally hyperbolic future development of Θ^t is C²-future-inextendible with probability 1. If Θ is smooth in the weighted sense of Luk–Oh, so is every Θ^t.

*Proof.*
1. *Admissibility.* The functions r, ∂_U r, ∂_V r, and e do not change. ψ changes by Σ ε e^{−n²} t_n χ̃(ρ − n), with χ̃ the primitive of χ, compactly supported. This sum and all its derivatives decay faster than any power of ρ. The renormalized mass solves a linear ordinary differential equation with a small change of coefficients. So its change is bounded, and conditions (9.2) persist for m large. The future admissibility condition involves only ∂_U r and ∂_V r near the ends. The initial-data parts 𝔏_0 and 𝔏'_0 do not change.
2. *Continuity.* t ↦ Θ^t is continuous from the compact cube with product topology into the weighted topology of (b), because of the factor e^{−n²}. So F(t,t') = 𝔏(Θ^t) is continuous and Z = {F = 0} is closed.
3. *Isolation.* Let (t,t') ∈ Z. Apply (c) to the datum Θ^t itself. For all sufficiently large n, a change of the single coordinate t_n by a small non-zero amount gives F ≠ 0. This is the same as a perturbation of Θ^t by a multiple of χ_n, because the reduced data depend linearly on t. So (t,t') is isolated in Z along coordinate n.
4. *Fubini.* By 2.2, Z = ∪_n Z_n, with Z_n Borel and countable on each line parallel to coordinate n. So P(Z_n) = 0 for each n and P(Z) = 0.
5. The same argument with t'_n gives P(𝔏' = 0) = 0. Apply (a). ∎

### 5.2. Comments.

- The theorem has the form "for every datum, almost every perturbation". In the coordinates given by reduced data at the two ends, the exceptional set is shy for the smooth probe directions χ_n.
- The mechanism is not blueshift against smoothness. It is a scalar obstruction functional with a non-zero response to a distant pulse. The response constant is universal because the pulse is far away. This is why a countable list works for all data, large or small.
- *Novelty is not established.* Luk–Oh state open, dense, and codimension at least 1. One search with the terms prevalence, shy, and strong cosmic censorship found no measure statement. The deduction from their theorem is short, so it may be known to experts.
- An independent reader should check steps 1–3 against the full text of Luk–Oh II, Section 9. I read the construction and the final step, not all 129 pages.

### 5.3. General form.

> Let F_1, …, F_k be continuous functionals on a class 𝒦 of data such that non-vanishing of all F_i implies the desired conclusion. If a countable list h_n satisfies: for every x ∈ 𝒦 with F_i(x) = 0 there is an n with F_i(x + s h_n) ≠ 0 for all small s ≠ 0, then the exceptional set in 𝒦 is shy.

(Proved, by 2.2, for 𝒦 open in a linear space of free data.)

A tempting shorter route: if F were real analytic on a connected open class, *one* datum with F ≠ 0 would suffice. The zero set of a non-zero real analytic function satisfies 2.2 with any countable dense list (proved: if F vanished near x on every line of a dense set of directions, all derivatives at x would vanish by continuity). This fails for quasilinear hyperbolic equations with smooth data. Burgers' equation shows the reason: u = f(x − tu), and the dependence on s for data f + sh is only as regular as f and h. Complex perturbations of the metric also destroy hyperbolicity.

## 6. The most promising statement in vacuum, and the first failing line

### 6.1. Statement (conjecture).

Let 𝒦 be the set of smooth asymptotically flat vacuum data whose exterior settles to a subextremal rotating Kerr solution with quantitative rates.

> **(V)** There are a continuous functional F on 𝒦 (the leading late-time tail coefficient of the gravitational radiation on the event horizon, or one component of it), and a countable list of families of vacuum data perturbations supported near infinity, such that:
> - (V1) F ≠ 0 implies that the development has no future extension with locally square-integrable Christoffel symbols across its Cauchy horizon;
> - (V2) at each x with F(x) = 0, some member of the list, used at a sufficiently large radius, gives F ≠ 0 for all small non-zero amplitudes.

Then the exceptional set in 𝒦 is null along the list, and "for every datum in 𝒦, almost every perturbation" follows. This is weaker than constructing a perturbation adapted to each datum: only the radius depends on the datum. The C⁰ formulation is not the target, because the Kerr Cauchy horizon is C⁰-stable (Dafermos–Luk; cited).

### 6.2. Attempt, line by line.

1. *Is 𝒦 open, and is F defined on it?* **First failing line.**
   - Stability of the exterior is given near slowly rotating Kerr. Openness of the large-data class 𝒦 and the full subextremal range are not used as known here.
   - A leading-order tail with a coefficient that is a continuous functional of the data is known in the charged spherical model, and for classes of wave equations on dynamic backgrounds (Luk–Oh, arXiv:2404.02220; a 2025 preprint, arXiv:2511.23242, for exteriors settling to Schwarzschild; both seen through search summaries only).
   - Oh's 2026 survey (read for this report) names the extension to vacuum solutions that settle to subextremal Kerr as the next major goal, and calls strong censorship near Kerr wide open.
2. *(V2).* In the model, the distant pulse changes F by (initial mass) × (integral of the pulse radiation field), plus errors that tend to zero with the radius. The same mechanism is plausible in vacuum, but the leading tail on a dynamic background is also generated by quadratic radiation terms. So the linear response of F at a general x is not computed.
   - A linear response is not required. By 2.2, any response that is non-zero for small s ≠ 0 suffices, including a quadratic one.
3. *Constraints.* The model has free data at the end. In vacuum, use perturbations of free data near infinity in a parametrization of the constraint solutions in which each direction acts by translation. Then Fubini applies. If only curves through each datum are available, 2.5 shows that Fubini may fail. The curves must be orbits of countably many smooth flows on the data manifold. A distant, localized gluing construction with smooth dependence is a candidate. It is not constructed here.
4. *(V1).* Open in vacuum: it is Step 2 of the program described in Oh's survey.
5. *Outside 𝒦.* Nothing is obtained for data that do not settle to subextremal Kerr. Full strong censorship also needs the complement of 𝒦 to be handled.

### 6.3. The analogous attempt for weak censorship.

Target: condition (D) at each datum with a visible singularity, through 2.6.

1. *Rescaled solutions near the singular point have a convergent subsequence.* **First failing line.** No scale-invariant a priori bound in vacuum without symmetry is known to me.
2. *Assume line 1.* Some h from a countable list must grow along the rescaled flow. If every smooth direction stays bounded, the situation is that of a linearly stable naked solution, and an open basin is possible. Nothing in the probabilistic framework excludes this for vacuum. The neighboring matter model (given) shows that no argument that ignores the specific vacuum structure can exclude it.
3. *Assume line 2.* The limit curve Γ must contain one good state. Growth away from the naked regime does not give this, because Γ may end in another naked regime. If all unstable curves of a compact isolated set of naked states remain in that set, then in a locally compact state space the set is an attractor (Conley theory; cited, memory), and the basin is open. So line 3 also reduces to "no naked attractor", but only under strong compactness assumptions.
4. *Uniform proportion.* Even with a dense set of good perturbations, (D) needs a positive proportion of good amplitudes at infinitely many scales. This is a real additional requirement beyond topological genericity (3.4).

## 7. Does the probabilistic framework reduce the difficulty?

**Weak censorship, smooth data: it restates it.** The required inputs are "no naked attractor in vacuum" and compactness of rescaled solutions. Randomness supplies neither. The amplification mechanism is excluded for all smooth random fields when the blueshift rate is bounded below 1 (4.3). The measure version is, in one respect, *harder* than density: it needs a positive proportion of good amplitudes.

**Real reductions, all modest:**
1. A positive proportion at infinitely many scales suffices. It improves itself to probability 1.
2. Stable manifolds, spectral gaps, monotonicity, and convergence to a single limit are unnecessary. One good state on one limit curve is enough.
3. The direction may depend on the datum if the list is countable. "One perturbation per datum" without this restriction is not sufficient for a measure statement.

**Strong censorship: it gives something.** Where the exceptional set is the zero set of a scalar obstruction functional with a non-zero response to distant pulses, a codimension statement becomes "for every datum, almost every perturbation" at almost no cost. This is Theorem 5.1 in the charged spherical model. In vacuum, the remaining work is the tail functional and the interior instability, which are problems of analysis, not of probability.

**Recommended next step.** Have Theorem 5.1 checked independently. Then test whether distant pulses in vacuum can be organized as countably many flows on the set of vacuum data (6.2, line 3). That question is separate from the hard dynamical inputs.

## 8. Sources

Read for this report, in the relevant parts:
- J. Luk, S.-J. Oh, Strong cosmic censorship in spherical symmetry for two-ended asymptotically flat initial data I, II: arXiv:1702.05715, arXiv:1702.05716.
- D. Christodoulou, The instability of naked singularities in the gravitational collapse of a scalar field: arXiv:math/9901147, Section 4.
- S.-J. Oh, 2026 ICM survey: https://math.berkeley.edu/~sjoh/pdfs/icm2026.pdf, Section 3.4.

Abstract or search summary only:
- W. Zheng: arXiv:2605.16235.
- J. Luk, S.-J. Oh, late-time tails on dynamic backgrounds: arXiv:2404.02220. Late-time asymptotics on dynamical exteriors: arXiv:2511.23242.
- B. Hunt, T. Sauer, J. Yorke, Prevalence: arXiv:math/9210220, addendum arXiv:math/9304213.
- N. Bingham, Prediction theory in continuous time: arXiv:2111.08560.

Searches for random-data results on the Einstein equations, and for almost-sure censorship statements, returned no paper. The random-data statement for the spherical scalar model is used only as given in the task.

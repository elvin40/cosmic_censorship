# Minimal counterexamples for naked singularities in the spherically symmetric scalar field (2026-12-30)

> **Note (2026-12-30, NODUST.md, unrefereed).** NODUST.md claims that no null dust (ingoing or outgoing) appears in any rescaled limit on or inside the past cone of a first singular point, with strong L² convergence in every window and no blueshift hypothesis. If it stands: the minimizer in 4.1 solves the original system, the uniform blueshift-gap hypothesis is not needed to exclude dust, and the formal dust family in 4.1.4 is refuted.

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, smooth data. One author, no second reader. Script and log: `minimal/`. No other file was changed.
Labels: PROVED (all steps here, from the listed inputs), CITED, CONDITIONAL, FORMAL, NUMERICAL, OPEN, FAILS.
Notation as in NOLIMIT.md and SHARP2.md. (X) = extension theorem arXiv:2610.20469. (E_c) = amplitude order of the blueshift at arrival; **it is open at finite amplitude**. (B) = the bound on (V−y)∂_yK_c near a first singular ray, NOLIMIT.md 4.1; open.

## 1. Results

| step of the scheme | verdict |
|---|---|
| (a) A minimizer exists | **PROVED** for the mean blueshift, in two settings (Theorems 1 and 2). Null dust is no obstruction here. **FAILS** as a nontrivial statement: the infimum can be 0 with a flat or constant minimizer, and the minimizer is not known to come from data |
| (b) The minimizer is compact modulo scaling | **PROVED**, but for *every* first singular point (NOLIMIT.md 3.4). Minimality is not needed and adds nothing |
| (c) Compact modulo scaling implies self-similar or echoing | **FAILS** as an argument. Known abstract minimizers are not always periodic. With robustness added, periodic oscillation is excluded, and a new non-periodic case remains (Section 5) |
| (d) Exclusion of the minimizer gives a contradiction | **FAILS.** In an explicit abstract example the smallest rate occurs only on a set of measure zero. Its exclusion leaves almost all amplitudes of an interval naked (5.4, 5.5) |

1.1 **Theorem 2 (new, main result).** If the naked set is of second category, its blow-up at a typical point is a random family of blueshift histories that is invariant under the full affine group (scaling *and* translation of the singular ray). The mean rate β of this family controls all oscillation: the mean change of the blueshift over one factor 2 of scale is at most 2β log(1+M/β)+β. PROVED UNDER (X), (E_c), (B).

1.2 **Censorship is not obtained.** The decisive open step is a rigidity statement for the field equations (7.1). Minimality does not help with it.

1.3 **Plain meaning.** The method of Kenig and Merle works because a smallest bad solution has extra compactness, and because a conserved energy excludes it. Here every singular point already has the compactness, since otherwise a trapped sphere forms. No conserved scale-invariant energy exists. So the smallest bad solution is not better than any other one. The useful replacement is different: look at a whole interval of bad amplitudes under a microscope. The picture must look the same after a shift. This excludes regular oscillation, and it does not exclude an irregular steady rise.

## 2. Prior work

2.1 **The method.** Kenig–Merle, [math/0610801](https://arxiv.org/abs/math/0610801), text searched here: they construct a "critical element" for which scattering fails and "which enjoys a compactness property because of its criticality". Three inputs are used:
- (i) a conserved critical energy, and good behavior below a threshold (small data);
- (ii) orthogonality of profiles, so a sequence is good if all its profiles are good;
- (iii) rigidity. For finite-time blow-up they first prove self-similar behavior. Then they use self-similar variables, where the equation "has a monotonic energy".

2.2 **Related uses** (abstracts read, unless stated).

| work | relation |
|---|---|
| Krieger–Schlag, [0908.2474](https://arxiv.org/abs/0908.2474) | Wave maps from 2+1 dimensions to the hyperbolic plane, "by means of the concentrated compactness method of Bahouri-Gerard and Kenig-Merle" |
| Sterbenz–Tataru, [0907.3148](https://arxiv.org/abs/0907.3148) | Wave maps in 2+1 dimensions, "Sacks-Uhlenbeck/Struwe type global regularity result" |
| Duyckaerts–Kenig–Merle, [1311.0665](https://arxiv.org/abs/1311.0665), [1504.04692](https://arxiv.org/abs/1504.04692) | Solutions with the compactness property for the focusing wave equation |
| Krieger–Lührmann, [1503.09101](https://arxiv.org/abs/1503.09101) | Maxwell–Klein–Gordon, critical energy (search summary only) |
| Gudapati, [1311.4495](https://arxiv.org/abs/1311.4495); Andersson–Gudapati–Szeftel, [1501.00616](https://arxiv.org/abs/1501.00616) (authors from memory) | **Nearest use in general relativity:** 2+1 equivariant Einstein–wave maps. Energy does not concentrate, by a monotone energy in the past cone. That energy is critical in 2+1. It has no analog here |
| An–Chen–He, [2610.20469](https://arxiv.org/abs/2610.20469), [2612.33501](https://arxiv.org/abs/2612.33501) | **Nearest use in this model:** "two successive blow-up analyses, followed by a stationary comparison and a rigidity argument". It proves regularity at *finite* blueshift. It is not a minimal-element argument, and it does not treat naked points |
| Luk–Rodnianski, [2009.08968](https://arxiv.org/abs/2009.08968) | Null dust in weak limits of vacuum solutions |
| Contreras, [1307.0559](https://arxiv.org/abs/1307.0559); Jenkinson, [1712.02307](https://arxiv.org/abs/1712.02307) (Sections 3, 9 searched) | Minimizing measures of a time average. Used in 4.4 |

2.3 **Searches.** Web (6 queries), arXiv abstracts (5), GitHub (2), Zenodo (2). The arXiv query "cosmic censorship" with "concentration compactness", "critical element", or "profile decomposition" has 0 results. I found no use of a critical-element argument for cosmic censorship or critical collapse. The search is not complete. I claim no novelty.

## 3. Which functional and which notion of robustness

3.1 **Functionals.**

| candidate | verdict |
|---|---|
| Smallest amplitude in the naked set N on a line | A minimizer exists, since N is closed. It is the end of dispersal, for example the known threshold solution. It carries no robustness |
| Smallest amplitude in the *interior* of N | The interior is open. So the infimum is not in it. The end point is a boundary point and not robust. **FAILS at the first line** |
| Smallest scale-invariant data norm (total variation) | The infimum is positive (small-variation theorem). Minimizing data have no compactness: a limit of data need not be naked. FAILS |
| Rescaled mass μ_C on the past cone | Bounded, continuous under the compactness. Not monotone, and it oscillates on echoing solutions |
| **Mean blueshift**: J = lower limit of the time average of a_C = μ/(1−μ) on the past cone; or the growth rate β of K_c | Continuous under the compactness and invariant under scaling. **Best choice.** For periodic cones β = J/(1−J) |

3.2 **Robustness.** It is a property of a *set* of data. A limit of rescaled solutions at one datum forgets the set. So the compactness of NOLIMIT.md 3.4 alone cannot transfer robustness. This is the first difference from Kenig–Merle, where "does not scatter" is a property of one solution.
- 3.2.1 *Second category is well-posed* [PROVED]. N is closed. So N is of second category exactly if it contains an open set. Then lines through 0 contain intervals of naked amplitudes. Theorem 2 uses this.
- 3.2.2 *Positive measure on a line, or not shy.* The proof of Theorem 2 needs ω(τ)log(1/τ) → 0, where ω(τ) is the measure of the labels that leave the label set after a shift by τ. A general set of positive measure does not have this. FAILS at this line (4.3, Step 2).
- 3.2.3 *A class in which robust naked data are claimed.* For small k² the rough self-similar solutions are stable in a Hölder class (CITED through SMOOTHNOISE.md 4.5.2: arXiv:2605.16235, preprint). There β = k²/(1−k²) becomes arbitrarily small. So in rough classes the infimum is 0 and is not attained by a singular solution. **Each successful scheme must use smoothness in the step (a) or (d).** The compactness and (E_c) do not use it.

## 4. Steps (a) and (b)

4.1 **Interior setting.** Let 𝓛 be the set of all limits of rescaled interiors of first singular points O_j at times t_j, where the time since the initial cone tends to ∞. By NOLIMIT.md 3.3 the bounds are universal. So 𝓛 is compact and metrizable, in the topology of locally uniform convergence of (φ, a, log ν, log λ) on r > 0. The scaling flow S_τ (time translation in t = −log r_C) acts continuously on 𝓛. a_C(0) is a continuous function on 𝓛. Elements of 𝓛 can contain null dust.

**Theorem 1 [PROVED; input: trapping criterion of 1991, through NOLIMIT.md 3.4].** Let J_* be the infimum of J(O) over a class of first singular points. Then there is an ergodic S-invariant probability measure m on 𝓛 with ∫a_C dm ≤ J_*. Also, the minimum of ∫a_C dm over all invariant measures on 𝓛 is attained.
*Proof.* For each O the time averages along the orbit have a limit measure with ∫a_C dm_O = J(O) (Krylov–Bogoliubov; the convergence of rescaled interiors to 𝓛 is uniform in late time by compactness). Take J(O_j) → J_*, and a weak limit of m_{O_j}. The integral is continuous. One ergodic component has a value at most J_*. The last statement is compactness of the set of invariant measures. ∎

- 4.1.1 *Dust.* It is no obstruction to existence, because a_C is continuous under weak limits with dust. **It is an obstruction to the next step:** the minimizer solves Einstein–scalar field with dust, and not the original system.
- 4.1.2 *Ingoing dust, when it is absent* [PROVED UNDER (H3) with uniform constants from a time that is allowed to depend on O_j]. Choose t_j so late that the data term in LIMITS.md (3.3) is small. Then the collars converge smoothly. Each ingoing ray of the limit is in the collar at early times. F is constant on rays, so F = 0.
 - The mean condition J < 1 alone is not sufficient for this proof. It gives many times t with ∫_{t′}^t(1−a_C) ≥ c(t−t′) for all t′ < t (Pliss lemma, memory). But the collar constants at intermediate times then grow exponentially, and the rate of the collar theorem does not beat them. This is the first failing line.
- 4.1.3 *Outgoing dust* can come from concentration at the center. It is not excluded. OPEN.
- 4.1.4 *Dust that satisfies all universal bounds* [FORMAL]. An ingoing density F(v) = c·abs(v)^{2e} near a self-similar cone, e = K/(1−K), gives θ² ~ abs(σ)^{2e} at all times. This agrees with the bounds of NOLIMIT.md 3.3. It is the limit of finer and finer oscillations at fixed amplitude. By 4.1.2 it can come only from times that are not late, or from failure of (H3).

4.2 **First failing lines of (a).**
- 4.2.1 *Nontrivial minimizer.* If J_* = 0, then a_C = 0 m-almost everywhere, so the mass on the cone is zero, and the limit is flat. One needs a universal lower bound J(O) ≥ κ₀ > 0. This is the analog of small-data theory. It is OPEN. The obstacle is the gap of NOLIMIT.md 5.6: mass can concentrate at radii much smaller than r_C, and convergence holds only for r > 0. LIMITS.md Theorem 6 bounds sup abs((1−x)∂_xh) from below. This does not bound a_C from below.
- 4.2.2 *The minimizer is not known to be a counterexample.* An element of 𝓛 is an eternal interior. It has no exterior. No theorem produces smooth data that follow it at all late scales. So "minimal naked point" is not proved to exist. For Kenig–Merle this is automatic, because the limit is again a datum in the same space.

4.3 **Robust setting.** Put K(y;V) = K_c(y;s) with V = v_*(s), so K is a function of the cone label y and the singular label V > y.

**Theorem 2 [PROVED UNDER (X), (E_c), and (B) at each amplitude].** Let I be an interval of amplitudes that all have a first singular ray with label below R. (If N is of second category, such an I exists.) Then:
- (i) There are M and a subinterval I′ on which abs(∂_yK_c(y;s)) ≤ M/(v_*(s)−y) for all y < v_*(s), and v_* is a decreasing homeomorphism of I′ onto an interval 𝒥.
- (ii) Take V₀ uniform in 𝒥 and ℓ uniform in [0,L], and put e = e^{−ℓ}. The laws of the functions G(x,w) = K(V₀+ex; V₀+ew), x < w, modulo additive constants, are tight as L → ∞. Each limit law μ is invariant under all maps (x,w) ↦ (ax+b, aw+b), a > 0, b real.
- (iii) μ-almost surely, G is nonincreasing in w, and abs(∂_xG) ≤ M/(w−x).
- (iv) There is β in [0,M] such that, for x < x′ < w and x < w′ < w (for almost every w),
 (4.1) E[G(x′,w)−G(x,w)] = β log((w−x)/(w−x′)), E[G(x,w′)−G(x,w)] = β log((w−x)/(w′−x)).
 β is the limit of (1/L)·(mean over V of K(V−e^{−L};V)), along the chosen sequence L.
- (v) If x₁ < x₂ < w and x₂−x₁ ≤ w−x₂, then
 (4.2) E abs(G(x₂,w)−G(x₁,w)) ≤ 2β log(1+M/β) + β.
 If β = 0, G is constant.

*Proof.*
- **Step 1, (i).** Let I_n be the set of s in I with abs(∂_yK_c(y;s)) ≤ n/(v_*(s)−y) for all 0 ≤ y < v_*(s). By (B) and smoothness for y < v_*(s), the I_n cover I. I_n is closed: if s_j → s, the regular set is open, so liminf v_*(s_j) ≥ v_*(s), and ∂_yK_c is continuous at regular (y,s). By Baire's theorem some I_n contains an interval I′. Put M = n. v_* is strictly decreasing and right continuous (SHARP2.md Lemma 1). Suppose it jumps at s: v_*(s′) → V₋ > V = v_*(s) as s′ ↑ s. For y < V, integration of the bound from y = 0 at s′, and s′ ↑ s, give K_c(y;s) ≤ C + M log(V₋/(V₋−V)). So K_c(·;s) is bounded up to V. This contradicts (X).
 In the same way K(y;V) ≤ C + M log(C/(V−y)).
- **Step 2, mean estimate.** Let 0 < τ < η, and Δ(V) = K(V−η;V−τ) − K(V−η;V). By (E_c), Δ ≥ 0. Put V′ = V−τ in the first term. Then its distance to the cone is η−τ. So the mean of Δ over 𝒥 is k̄(η−τ) − k̄(η), up to an error 2τ·sup K/abs(𝒥) = O(τ log(1/(η−τ))), where k̄(η) is the mean of K(V−η;V). By (i), k̄(η−τ) − k̄(η) ≤ M log(η/(η−τ)).
 So the mean of abs(G(x,w′)−G(x,w)) is bounded, uniformly in e. (This step uses the interval 𝒥. For a set of labels of positive measure the error is ω(τ)log(1/τ).)
- **Step 3, tightness and invariance.** Changes in x are bounded by (i), and changes in w by Step 2 and Markov's inequality. G is monotone in w and Lipschitz in x. So Helly's theorem gives compact sets in L¹_loc({x < w}) modulo constants, and the laws are tight. Properties (iii) pass to limits. A translation by b changes V₀ by eb. This changes the uniform law on 𝒥 by at most 2e·abs(b)/abs(𝒥), which tends to 0. A scaling by a changes ℓ by a constant, and the uniform law on [0,L] by O(1/L). So μ is invariant under both.
- **Step 4, (iv).** Increments in x are bounded. By invariance their mean depends only on the ratio of distances, and it is additive and continuous. So it is β log(ratio). It is equal to the limit of the means of k̄(eη′)−k̄(eη), which gives the formula for β. For the second identity, average over w in [0,T], and shift as in Step 2. The expectations exist by Fatou's lemma, and the boundary terms are O(log T/T). The left side is ≥ 0, so β ≥ 0.
- **Step 5, (v).** For T > 0, abs(G(x₂,w+T)−G(x₁,w+T)) ≤ M(x₂−x₁)/T. The differences G(x_i,w)−G(x_i,w+T) are ≥ 0 with mean β log(1+T/(w−x_i)). Take T = M(w−x₂)/β. This gives (4.2). If β = 0, (4.1) shows that G does not depend on w. Then abs(∂_xG) ≤ M/(w−x) for all large w, so G is constant. ∎

- 4.3.1 *Existence of a minimizer* [PROVED UNDER the same]. Let 𝓜_M be the closure of the set of all such limits μ, for all smooth data and a fixed M. By (4.1) and Markov's inequality it is compact, and β is continuous on it. So β has a minimizer on 𝓜_M. It is invariant under scaling, so it is recurrent. The step (b) holds.
- 4.3.2 *It can be trivial.* If the infimum is 0, the minimizer is the constant history. (X) only gives K_c → ∞, and this can be slower than every multiple of log. A bound β ≥ β₀ > 0 for robust naked data is OPEN. It is the same type of gap as 4.2.1.
- 4.3.3 *Meaning of (4.2).* A robust naked set with slow blueshift has nearly no oscillation of the blueshift per scale. Slow growth and strong echoing do not occur together on an interval.
- 4.3.4 *Limits of (E_c).* For β < 1 only the order survives in the blow-up. The rate in (E_c) gives −∂_sF ≥ c for F = e^{−K}, while F varies by η^{β−1} ≫ 1 per unit of V. So the rate is lost.

4.4 **What minimality can give at most.** By Theorem 1 the problem is one of minimizing time averages over a compact flow. For expanding maps the optimal measure is a periodic orbit for a *generic* Lipschitz function (Contreras). It is not periodic for all functions: for x ↦ 2x mod 1 and the family cos 2π(x−θ), Sturmian measures are optimal, and each irrational rotation number occurs for exactly one θ (Bousch, as stated in Jenkinson, Section 3). So minimality alone does not imply periodicity, also for the simplest chaotic systems. The scaling flow of the field equations is not known to be of this type.

## 5. Steps (c) and (d)

5.1 **Compact modulo scaling does not give periodic** [FAILS]. First failing line: the monotone energy in self-similar variables, which Kenig–Merle use, has no analog. A strictly monotone scale-invariant quantity cannot exist, because echoing solutions exist (LIMITS.md 6.3; numerical existence for solutions 2 and 3). A minimal invariant set can be a torus or a more complicated set. For the field equations no example and no exclusion is known. Connecting orbits are not a problem here: an ergodic measure is carried by recurrent orbits.

5.2 **What robustness excludes** [PROVED UNDER (X), (E_c), (B)].
- 5.2.1 *Echoing histories.* Under μ, let (ρ,β) be in a fixed countable set. The probability is zero that G(·,w) is asymptotic to a non-monotone echoing profile for a set of w of positive measure. *Proof:* for one G, SHARP2.md Theorem 1, Step 2, uses only the order (iii), with w as the label. So these w are countable. ∎
- 5.2.2 *Low entropy.* If the limit histories on a set of amplitudes lie in a compact invariant set without nondecreasing elements and with entropy h < 1, their labels have dimension at most h (NOLIMIT.md Theorem 2 (i)). So they do not fill 𝒥.
- 5.2.3 *A deterministic limit is a power law.* If μ is carried by one G, then G(x,w) = β log(1/(w−x)) + const. *Proof:* invariance under translation gives a function of w−x, and scaling gives an additive function of its logarithm. ∎

5.3 **What remains: three types.**
- 5.3.1 *Power law.* For every β in (0,1] it occurs in an abstract example with an interval of naked amplitudes, e^{−K_c} = c(V(s)−y)^β. In rough classes this is the k-family. For smooth data, LIMITS.md Theorem 4 excludes it only if the *interior mass ratio* converges to a self-similar profile. The step from the central history to the interior is open (NOLIMIT.md 6.4.1).
- 5.3.2 *Non-monotone, entropy at least 1.* Example: NOLIMIT.md 4.6.
- 5.3.3 *Nondecreasing and random.* This case was only named before. An example follows.

5.4 **Example: an interval with a steady, irregular rise [PROVED for an abstract function; checked by `steady.py`].** Let A be a smooth nondecreasing function, 0 for p ≤ −1 and 1 for p ≥ −½. Let B be smooth and nonincreasing, 1 for q ≤ 0 and 0 for q ≥ 1. For δ, κ > 0 small put
 (5.1) K(y;V) = C + δ log(1/(V−y)) + κ Σ_{m≥0} Σ_{j∈ℤ} A(2^my−j)·B(2^mV−j), y < V.
- *Finite sum.* A term is nonzero only if 2^mV−1 < j < 2^my+1. So 2^m(V−y) < 2, and each m has at most two terms. So (B) holds.
- *Order.* K is increasing in y and decreasing in V, with −∂_VK ≥ δ/(V−y).
- *Rate.* For 2^m(V−y) ≪ 1 the m-th term is f(2^mV mod 1), f(u) = B(u)+A(u−1) in [1, 1.63]. If δ + κ·max f/log 2 ≤ 1, then e^{−K} ≥ c(V−y), so ∂_Ve^{−K} ≥ cδ.
- *(X) and (E_c).* Let V(s) be decreasing with s·abs(V′(s)) large, C large enough that K ≥ 0, and K_c(y;s) = K(y;V(s)). Then −s∂_se^{−K_c} ≥ 2(1−e^{−K_c}), which is (E_c). K_c → ∞ at V(s), which is (X). So an interval of amplitudes is singular. The function gives no trapped sphere.
- *Histories.* All histories are strictly increasing. The increments per factor 2 of scale are close to δ log 2 + κf(2^mV mod 1). For almost every V they run through all orbits of the doubling map. So they are neither periodic nor convergent.
- *Checks* (δ = 0.1, κ = 0.2, 200000 points, V−y from 2^{−22} to ½): (V−y)∂_yK in [0.10, 1.13]; −(V−y)∂_VK in [0.10, 0.83]; e^{−K}abs(∂_VK) ≥ 0.153 for C = 0; largest rate 0.569; mean rate 0.461. The second identity of (4.1) holds to 4 % at single scales. (This example has only discrete scale invariance. The exact identity needs the average over scales.) Increments for V = √2: between 0.125 and 0.499, without a pattern.

5.5 **Why step (d) fails, in this example.** The smallest rate is δ + κ/log 2, since f ≥ f(0) = 1. It is attained at every dyadic V. There the increments converge to one constant (0.2693 for V = 1.5 and 1.375). For almost every V the rate is the mean 0.461 and not the smallest one 0.389 (ergodic theorem for the doubling map). So:
- minimizers of the rate exist. The invariant measure with the smallest rate is a fixed point, that is, a self-similar central history;
- if a further theorem shows that self-similar points are not naked, this removes the dyadic V, a **countable** set;
- the infimum over the remaining amplitudes is the same, and almost every amplitude stays naked. A second minimization gives the same excluded object again.

 For Kenig–Merle the minimal element is excluded and the proof ends, because the threshold is an infimum over all counterexamples and *is attained by a counterexample of the same class*. Here the minimizer is in the closure of the class, and it is not robust. So the exclusion of the minimizer excludes only the minimizer.

## 6. The theorem obtained

6.1 **Theorem 3 [PROVED UNDER (X), (E_c), (B) for smooth data].** Suppose that naked data are of second category in the space of smooth data. (They then contain an open set, and an interval of a line with v_* < R, since at most one amplitude per line has v_* = R.) Then there is a law μ as in Theorem 2, for smooth data. If the following two statements hold, this is a contradiction, and N is nowhere dense:
- (S1) β > 0 for every such μ;
- (S2) every such μ with β > 0 gives zero probability to the set of G for which almost every history G(·,w) has a nondecreasing limit history or belongs to a system of entropy at least 1.

*Proof.* If N is of second category, Theorem 2 gives μ. By (S1), β > 0. By NOLIMIT.md Theorem 2 (i), histories in countably many compact invariant sets without nondecreasing elements and with entropy below 1 have labels of measure zero. The labels of G, for fixed G, satisfy the same order and the same bound (B). So almost every w has a history of the type in (S2). ∎
- This replaces the search over single naked points by a search over one kind of object with two symmetries. It is a reduction, and not a proof. (S2) contains the two open rows of NOLIMIT.md 6.1.
- "Belongs to a system of entropy at least 1" means: not covered by countably many sets as in the proof.

6.2 **Against NOLIMIT.md.** New: invariance under translation, the bound (4.2), the continuity of v_* on an interval under (B), the example 5.4, and the verdict on minimality. Not new: the entropy theorem and the countability.

## 7. The decisive open step

7.1 **Rigidity with two symmetries.** Let an eternal family of interiors of smooth solutions be given, with one interior for each singular label w, in the order of (iii), and with a law that is invariant under scaling and translation. Show that it is self-similar. Then LIMITS.md Theorems 3 and 4 give trapped spheres. (E_c) and (B) are also needed, and both are open.
- 7.1.1 This must use the field equations. By 5.4 and NOLIMIT.md 4.6 it is false for the abstract properties.
- 7.1.2 It must use smoothness only at the end: the k-family has all properties in 7.1, and it is self-similar.
- 7.1.3 A first sub-step is to extend Theorem 2 from K_c to the interiors: joint compactness of (interior, w), with control of the center.
- 7.1.4 *A test* that uses known tools: linearize at one echoing or self-similar solution, and ask if a translation-invariant family can stay near it. For echoing solutions 5.2.1 excludes this already.

7.2 **Second open step:** a lower bound for the mean blueshift (4.2.1, 4.3.2). A possible route [FORMAL]: if a_C is small for a long time, then the collar carries small smooth data inward. A core that stays at much smaller radii receives almost no radiation. Its mass is decreasing, so its limit does not radiate. A static limit with 0 ≤ μ ≤ 1−g_* should be flat. I did not control a core with structure on many scales.

## 8. Probabilities (my judgment)

| statement | probability |
|---|---|
| Theorem 1 survives a second reader | 92 % |
| Theorem 2 survives, possibly with small repairs | 85 % |
| Example 5.4 survives | 93 % |
| 7.2 (positive mean blueshift) true / proved in two years | 80 % / 15 % |
| 7.1 true / proved in two years | 55 % / 2 % |
| Censorship for smooth data in this model from a minimal-element argument | below 1 % |

8.1 **Recommendation.** Do not continue with minimality. Continue, if at all, with 7.2, or with 7.1.3.

## 9. Not checked

- 9.1 No second reader. Read first: 4.3, Steps 1 to 4.
- 9.2 (B) and (E_c) are hypotheses. Without (B) Step 1 and the tightness fail.
- 9.3 Theorem 2 concerns the central blueshift only. It gives no family of solutions.
- 9.4 Baire, Helly, Krylov–Bogoliubov, ergodic decomposition, and the Pliss lemma are standard [memory].
- 9.5 The dust family 4.1.4 was not constructed as an exact solution.
- 9.6 Papers in 2.2 were read as abstracts, except for text searches in Kenig–Merle and Jenkinson. Proofs were not read. The stability claim in 3.2.3 is taken from a project note.
- 9.7 `steady.py` uses double precision and random points. The properties in 5.4 are proved by hand.

## 10. Files (`minimal/`; run with `../pairing/.venv/bin/python`)

steady.py and steady.log (5.4, 5.5; a few seconds).

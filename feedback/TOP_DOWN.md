# Complete top-down proofs of weak and strong censorship from assumed lemmas (2026-12-30)

One author (AI), no second reader. Script and log: `top_down/check.py`, `top_down/check.log`.
Levels: **PUBLISHED** (identifier); **PROJECT** (file; proved there, not checked again here); **PROVED** (here, not refereed); **OUTLINE** (steps given, routine parts not written); **ASSUMED**; **REFUTED**; **OPEN**.
[Comb] = COMBINE, [Red] = FULL_WCC_REDUCTION, [Rev] = REVIEW_WCC_REDUCTIONS, [SRed] = FULL_SCC_REDUCTION, [Den] = SCC_DENSITY, [Min] = MINIMAL_CHAIN, [Eps] = EPS_REGULARITY, [Dyn] = IDEA_DYNAMICS, [HL] = HORIZON_LOSS, [Kerr] = KERR_INTERIOR, [Deg] = DEGENERATE, [Four] = WHY_FOUR, [HD] = HIGHER_DIM, [Log] = LOG_ENERGY. EXACT_CATALOGUE and VERTEX_SEARCH had no results when I wrote this.

## 0. Result in short

1. **Neither conjecture is proved.** Four complete implications are written: T-W1, T-W2 (weak), T-S1, T-S2 (strong). They use 12 assumed lemmas, L1 to L12.
2. **Smallest set for both conjectures:** L1, L2, L3, L4, L7, L8, L9, L10, with C² extensions for strong censorship. Class X (continuous metric, connection in L²) needs one more, L13.
3. **Highest leverage: compactness of rescaled solutions, statement (C) of [Comb].** It occurs in all four proofs. (C) asked for scale-invariant bounds on curvature and one derivative.
4. **New (Section 7).** Method: the spacetime integral of |curvature|², which is scale-invariant only in dimension four, with weak limits and compensated compactness.
   - *Theorem 7.3:* in weak limits with bounded curvature energy, |E|²−|B|² and E·B converge. Only |E|²+|B|² can lose mass.
   - *Theorem 7.4:* a bound for the normalized curvature energy **along one sequence of times**, with bounded strain and no concentration of curvature on sets of small volume, gives a nonflat limit in every log-time window of a fixed length near those times. No pointwise curvature bound is used.
   - So (C) is reduced to L2 (one number is finite) and L3 (one estimate below the critical level).
5. **First failing line:** L3. High-frequency k times high-frequency curvature is not controlled by Strichartz estimates at the level of L² curvature.
6. **Two smaller gains.** Proposition 3.1: hypothesis S4 of [Red] is not necessary. Lemma 4.1: in T-W2, growth of a perturbation contradicts an open bad set without any information on where the solution goes.

**Implication:** the architecture is complete on paper, and the compactness link now needs one number and one estimate. **Verdict: good for the structure, neutral for the conjectures.** L4 has no method.

---

## 1. The assumed lemmas

**Conventions.** X = data space of [Red] with the repairs of [Rev]; completeness of null infinity in the sense of Christodoulou 1999. "Bad" = null infinity incomplete. 𝒪 = a nonempty open set of bad data. P = terminal indecomposable past set (TIP), O its ideal end point. Near the end of P take a maximal foliation. s = remaining proper time, k = second fundamental form, n = lapse, e = |E|²+|B|². 𝓔_R(s) = ∫e over the ball of radius Rs around P in the slice. The **normalized energy** s𝓔_R is scale-invariant. "Noncollapsed" = volume ratio ≥ ½ at scales ≤ 4s, and P has width ≤ Cs.

| no. | statement (weakest form that I can use) |
|---|---|
| **L1** null infinity | For a nonmeagre set of x ∈ 𝒪, null infinity is lost through a visible TIP whose trace has compact closure |
| **L2** finite normalized energy | For a nonmeagre set of x ∈ 𝒪 there is one visible P as in L1 with a noncollapsed maximal foliation near its end, and liminf_{s→0} s𝓔_R(s) < ∞ for each R, with at most polynomial growth in R. On the windows of 7.4 the strain s·sup(\|k\|+\|∇log n\|) is finite. For the use in T-W1 (a semiflow) "liminf" must be "limsup" |
| **L3** energy continuity | Let vacuum slabs of unit size have energy ≤ K, be noncollapsed, and converge weakly. Then (weak limit, microlocal defect measure of the curvature) at the start determines the same pair at the end. If the limit is flat, the energy at the end minus the energy at the start, plus the flux out, tends to 0 |
| **L4** no stable limit set | Let Γ be a compact limit set of rescaled germs of a visible P, nonflat and without trapped sphere. For x ∈ 𝒪 with this limit set there are a neighborhood V of Γ, a neighborhood B of O, and smooth data y_k → x, such that no visible end point of y_k in B has its limit set in V |
| **L5** slow dual solution | Let x be **any** smooth vacuum development with a visible end O as in L2. There is a linearized vacuum solution h\*, supported in the closed past of O, not pure gauge, with ‖h\*‖\*_t = o(e^{2t}), t = log(1/s) (dual norm of rescaled germs) |
| **L6** bounded variation | For 𝒪 with uniform bounds there are a probability law on data charged on 𝒪, given by independent amplitudes along a countable dense list h_1, h_2, …, and a finite V, such that along almost every line parallel to h_n in 𝒪 the rescaled germ at depth t, modulo gauge, has variation ≤ V for all t |
| **L7** one settled datum | Each open set that violates the density statement D for seeds with noncompact past contains one bad datum d for which a positive-measure part of these seeds enters an end that settles to a Kerr black hole, 0 < \|a\| ≤ M, with a rate v^{−1−δ} |
| **L8** late window | Statement (P) of [Kerr] 4.1 holds at d if \|a\| < M: a small smooth perturbation changes the time integral of the tidal field by an amount b_n in one window v ∈ [v_n,v_n+1], with b_n² ≫ frequency shift ν_n |
| **L9** extremal limits are thin | [Deg] (A1), (A2): the data with subextremal final states are open, and each extremal datum is a limit of them |
| **L10** other null boundary | In each open set of data and for each K there is a datum with tidal quantity J > K on 1% of the seeds that end on: null pieces with noncompact past that are not covered by L7; noncompact pieces with imprisoned complete generators; pieces that come from singular sets which do not shrink to a point |
| **L11** obstruction functionals | There are countably many functionals Q_i, continuous on open sets 𝒰_i ⊂ X, such that **every** development with a C² extension has Q_i = 0 for one i with x ∈ 𝒰_i, or has a local Killing field |
| **L12** no flat zero | At no x is Q_i zero on a whole neighborhood of x |
| **L13** (class X only) | No generic datum has an extension in class X with spacelike contact of positive measure ([SRed] S1) |

---

## 2. T-W1: weak censorship by density

- **Step 1** (PROJECT, [Red] Theorem A with [Rev]). If complete data are not residual, there is 𝒪 on which Λ_R ≤ m.
- **Step 2** (**L1**). For nonmeagre x ∈ 𝒪 there is a visible P with compact trace. A minimal P exists ([Red] 4.1).
- **Step 3** (**L2** with "limsup"). Nonmeagre many x have finite normalized energy. By [Comb] Proposition 5 the bound is uniform on an open part of 𝒪. (For the weak topology used here, lower semicontinuity follows from Fatou's lemma.)
- **Step 4** (**L3**, Theorem 7.2). The pairs (germ, defect measure) lie in a compact metric space with a continuous semiflow.
- **Step 5** (Theorem 7.4 (c)). No window of length L₀ has only flat limits. So the limit sets are not flat.
- **Step 6** (PROJECT, [Red] 3.2). A trapped enclosure that meets P would hide P. So no trapped sphere is in the limit set.
- **Step 7** (PROJECT, [Comb] Theorem 2). For residual x ∈ 𝒪 the chain component of the limit set is stable under all small data perturbations.
- **Step 8** (**L4**). This is false for x. Contradiction.
> **Theorem T-W1 [PROVED, given L1, L2, L3, L4].** Complete future null infinity holds on a residual set of X.

*Graph:* L1 → 2; L2 → 3; {3, L3} → 4; {4, L3} → 5; 6 independent; {1, 4, 5} → 7; {7, L4} → theorem.

## 3. Remarks on T-W1

> **Proposition 3.1 (trapping needs no survival time) [PROVED].** *Let q_i(x) = γ_w(τ) for rational seeds w and rational τ, and let B_m be the ball of radius m. Let 𝒯_{i,m} be the set of x such that q_i(x) exists and an outer trapped enclosure lies in I⁺(q_i(x)) ∩ int D⁺(B_m). Suppose each bad x has a pair (i,m) with x ∉ 𝒯_{i,m} and x ∈ closure(𝒯_{i,m}). Then bad data are meagre.*

*Proof.* 𝒯_{i,m} is open: an enclosure is compact, θ < 0 is a strict inequality, and Cauchy stability holds. So x is in the boundary of an open set, which is closed and nowhere dense. There are countably many pairs. ∎
- *Use.* [Red] Theorem B needed S3 (trapping near O) and S4 (no second visible singularity for a time δ). **S4 is not necessary**, if the enclosures lie in I⁺(q_i) for a q_i ∈ P, and if x itself has no enclosure there. The second condition fails only if trapped enclosures of x accumulate at O from outside P.
- *Limit:* for dispersal instead of trapping the time gain is still necessary.

> **Proposition 3.2 (averaged form) [PROVED].** *Let F(x) ∈ [0,∞] be the integral of e over the visible region up to a fixed retarded time and fixed ball, and suppose F = ∞ for bad data. If ∫F dμ < ∞ for a probability measure μ, then μ-almost every datum is good.*

This is immediate. It names a second target for L2 to L4 together: an **averaged a priori bound**. In critical collapse F ~ log(1/|p−p\*|), which is integrable (from the scaling law, not a theorem). For a stable naked solution ∫F = ∞, as it must be. If only φ(F) with some φ → ∞ is integrated, the hypothesis is equivalent to the conclusion, so nothing is gained.

---

## 4. T-W2: weak censorship from a statement on every single development

**Idea.** No perturbed solution is followed. A structural theorem (L5) gives, on each visible singular development, a conserved linear functional. Fatou's lemma then excludes an open bad set.

> **Lemma 4.1 [PROVED].** *Let f_t: I → Y be C¹ maps of an interval into a normed space, with ∫_I‖f_t′(σ)‖dσ ≤ V for all t. Then liminf_{t→∞}‖f_t′(σ)‖ < ∞ for almost every σ.* (Fatou along integer t.)

- **Step 1.** As in T-W1, steps 1 to 3, with **L1** and **L2**. This gives 𝒪 with uniform bounds.
- **Step 2** (**L5**). For each x ∈ 𝒪: h\*_x with ‖h\*_x‖\*_t = o(e^{2t}).
- **Step 3** (PROJECT, [Comb] 2.3). ω(h\*_x,h_n) ≠ 0 for some n of the list. So 𝒪 = ∪A_n, and one A_n has positive measure for the law in L6. (Measurability of x ↦ h\*_x is part of L5.) By Fubini one line parallel to h_n meets A_n in positive measure.
- **Step 4** (PROJECT, [Comb] Proposition 4). At each of these points ‖h_n‖_t ≥ |ω(h\*_x,h_n)|·e^{2t}/‖h\*_x‖\*_t → ∞.
- **Step 5** (**L6**, Lemma 4.1). For almost every point of the line, liminf_t‖h_n‖_t < ∞. Contradiction.
> **Theorem T-W2 [PROVED, given L1, L2, L5, L6].** Complete future null infinity holds on a residual set of X.

*Graph:* {L1, L2} → 1; {1, L5} → 2 → 3 → 4; L6 → 5; {4, 5} → theorem. L3 and L4 are not used.

**Difference from T-W1.** T-W1 needs a nonlinear perturbation that leaves the limit set. T-W2 needs a linear statement on each solution, plus a bound on the number of oscillations. The model x ↦ 2^{−j}sin(e^{2^j}x) of [Den] 5.2 shows that L6 cannot be omitted.

**Architectures that I rejected.**
- *Global monotone quantity.* REFUTED at finite order in the round model (LYAPUNOV Theorem 1).
- *Analytic data only.* Density of a class of analytic data is sufficient by [Red]. But analytic families cross the collapse threshold, so "every analytic datum is good" is false if a threshold solution is naked. ANALYTIC 1.7 shows that analyticity alone gives nothing.
- *Mass, Bondi flux, Penrose-type inequality.* REFUTED as sole input by the photon rocket (S1_SCRI Theorem 3).
- *"No smooth development has a visible singularity."* Probably false (threshold solutions; numerical evidence only).
- *The bad set as a preimage under the map to radiation.* This becomes L11 and L12. For weak censorship I found no functional that is defined on an open set and vanishes at visible singularities.

I judge T-W1 with L4 replaced by L5 and L6 the most likely final form.

---

## 5. T-S1: strong censorship by density of large curvature

Extension class: C². J = max(lifetime, sup of curvature in a parallel frame) ([SRed] Theorem 3(1)).
- **Step 1** (PROJECT, [Den] Theorem 2 for this J). It suffices: in each open set U, for each seed ball O and K, one datum has J > K on 1% of O. If this fails, J ≤ K on 99% of O for all d ∈ U.
- **Step 2** (PROJECT, [HL] Theorem 5, from PUBLISHED 1204.1767, 1807.08306). Spacelike contacts do not occur in C².
- **Step 3.** The remaining contacts are null. Divide them:
  1. compact past, generators from a point O. Use T-W1, steps 3 to 8, for past sets that end at O, visible or not (**L2, L3, L4** for these sets; L1 is not needed). In place of step 6 use: trapped limits have J = ∞ or are of type 3.4.
  2. compact horizons. PROJECT, [Deg] Theorem B, with PUBLISHED 1809.02580: non-generic.
  3. ends that settle to Kerr: **L7** gives one datum; **L8** and [Kerr] Theorem 2 give J > K nearby if |a| < M; **L9** removes |a| = M. (Theorem 2 there is for class X. It applies to C², since a C² extension is in class X.)
  4. all other pieces: **L10**.
> **Theorem T-S1 [PROVED, given L2, L3, L4, L7, L8, L9, L10].** Data whose maximal development has a C² future extension are meagre.

*Graph:* {L2, L3, L4} → 3.1; {L7, L8, L9} → 3.3; L10 → 3.4; {1, 2, 3} → theorem. With **L13** and D for the tidal integral ([Den] Theorem 1) the same holds in class X.
*In C² a weaker form of L4 suffices:* the vertex may persist if its horizon loses C² regularity ([HL] (S_C²)). This needs a mode with ν < 1−2a₊−|j|/2 and nonzero horizon coefficient.

## 6. T-S2: strong censorship from the structure of every extendible development

- **Step 1** (as T-S1, step 2). A C² extension has null contact almost everywhere.
- **Step 2** (**L11**). For every extendible development, one Q_i vanishes, or there is a local Killing field. Intended Q_i:

| contact | Q_i |
|---|---|
| horizon of a vertex Z | coefficient of the leading non-smooth branch, L(d) = Σc_j(d)b(h_j) ([HL] Theorem 4) |
| inner horizon of a settled rotating hole | the response of the late radiation, for example the tail vector (Q_m) in the class of data that are exactly Kerr outside a ball |
| extremal hole | 1−a_f²/M_f² |
| compact horizon | none: Killing field ([Deg]) |

- **Step 3** (PROJECT, [SRed] Proposition 7.1). Generic data have no local Killing field.
- **Step 4** (**L12**; soft). {Q_i = 0} is closed in 𝒰_i and has no interior. A countable union is meagre.
> **Theorem T-S2 [PROVED, given L11, L12].** Data with a C² future extension are meagre.

*Graph:* 1 → L11 → 2; {2, 3, L12} → 4 → theorem. No perturbed datum is constructed. L12 is a statement on Q_i.
**Cost.** L11 contains L2, L3, L7, and L10 as a classification of horizons, for every datum and not only generic ones. So T-S2 is shorter, not easier.
- *Natural form of L12 that fails:* "dQ_i ≠ 0". At exact Kerr in the exactly Kerr class the expected leading coefficient is quadratic ([Kerr] 0.4). So L12 is stated without a derivative.

---

## 7. Attack on compactness: the critical spacetime integral of curvature

**Method not used before in the project.** I searched the files: the pointwise curvature scale ([Min]), first derivatives ([Eps]), and critical norms on a slice ([Log]) were used. The spacetime integral, partial regularity by covering, and compensated compactness were not. BOTH_CONES Theorem 2 has the exact boundary formula for ∫(|E|²−|B|²) of a homothetic solution. It is not used here.

**Reason for the choice.** Under g → λ²g the integral ∫|Rm|²dV has weight D−4. **It is scale-invariant only for D = 4.** In Riemannian geometry its bound (Gauss–Bonnet) gives compactness of Einstein 4-manifolds. In Lorentzian signature Gauss–Bonnet controls only |E|²−|B|². So the bound must be a hypothesis, but the weak continuity of |E|²−|B|² remains.

### 7.1 Each log scale costs a fixed amount
> **Theorem 7.1 [PROVED, given [Eps] Theorem 1].** *Let P be a TIP with a maximal foliation near its end, noncollapsed, n ≥ c₀, and B_s = balls of radius λ = Cs that contain the slices of P in the position required by [Eps] Theorem 1. There is ε = ε(c₀,C) > 0 with ∫∫(e+|k|⁴)dV ≥ ε over ∪_{s∈[σ/2,σ]}B_s, for every small σ. So the total integral up to scale s is ≥ c·log(1/s).*

*Proof.* If it is < ε, one slice has λ∫(e+|k|⁴) ≤ Cε. Then λ^{1/4}‖k‖_{L⁴} is small. div k = 0, curl k = B, and a cutoff give λ∫_{½B}|∇k|² ≤ C(ε+ε^{1/2}), since λ⁻¹∫|k|² ≤ C(λ∫|k|⁴)^{1/2}. [Eps] Theorem 1 makes O regular. ∎
This is an integrated form of [Eps] 7.1. **Consequence:** a finite integral excludes a singularity. *Check:* on Kasner s∫e is constant (8/27 for (−1,2,2)/3, in units of coordinate volume), so the integral is exactly logarithmic.

### 7.2 Few concentration points
> **Theorem 7.2.** *(i) [PROVED] If ∫∫(e+|k|⁴)dV ≤ K on a rescaled unit slab, then at every scale r at most CK/ε disjoint boxes of size r violate the hypothesis of 7.1 for regularity. The bound does not depend on r. So a sequence of slabs concentrates critical curvature at no more than CK/ε points of spacetime. (ii) [OUTLINE] If the energy is ≤ K on each slice, noncollapsed, there are no such points, and a subsequence converges weakly in H² (metric), strongly in H^{s′}, s′ < 2, to a vacuum metric with L² curvature on slices.*

*Proof.* (i) Each such box has integral ≥ ε. (ii) r∫_{B_r}e ≤ rK → 0 as r → 0, uniformly. The L² curvature theorem (1204.1767, 1807.08306) applies on balls of a fixed radius r(K). First derivatives of the metric converge strongly in L², so Ric = 0 passes to the limit. ∎

### 7.3 What cannot be lost
> **Theorem 7.3 (compensated compactness) [OUTLINE].** *In 7.2 (ii), for each smooth φ with compact support:*
>  *∫φ(|E_j|²−|B_j|²)dV → ∫φ(|E|²−|B|²)dV, ∫φE_j·B_j dV → ∫φE·B dV.*
> *So the defect of e consists of curvature with |E|² = |B|² and E·B = 0 in the mean, as for radiation.*

*Proof.* In vacuum the two densities are multiples of the Euler and Pontryagin forms of the so(1,3)-valued connection ω. Each is d(CS(ω)), CS quadratic in (ω,dω) plus cubic in ω. In Coulomb gauge on the slices (as in 1204.1767) ω is bounded in H¹ on slices, and its time derivative is bounded in L². So ω_j → ω strongly in L^p of spacetime, p < 4, and dω_j → dω weakly in L². Hence ∫dφ∧CS(ω_j) → ∫dφ∧CS(ω). ∎
- *Not in the proof:* smallness, symmetry, self-similarity.
- *Check (`check.py`, five random plane waves with two polarizations, frequency factor N):* the mean of e is 22.4 at N = 3, 10, 30, the means of |E|²−|B|² and E·B are ≤ 0.02 (Monte Carlo error ~0.01), against −2.5 and 4.4 at N = 0.3.
- **New test for a nonflat limit:** if |∫φ(|E|²−|B|²)| or |∫φE·B| stays ≥ c for the rescaled solutions, the limit is not flat. In branch (IIb) of [Min] with bounded energy, both invariants tend to 0 in the mean.
- *Prior work:* weak continuity of the Cartan structure equations on semi-Riemannian manifolds (1905.02661, search extract). The principle is not new. High-frequency limits below this regularity need not be vacuum (Huneau–Luk 1907.10743, 2404.07659, extracts). Here the uniform H² bound excludes this. **No claim of novelty.**

### 7.4 Nonflat limits in every window
Let 𝓔(s) be the energy of the whole slice of a maximal, asymptotically flat, noncollapsed foliation that breaks down at s = 0. Known: s𝓔 ≥ c₁ > 0 ([Eps], [Min] Proposition 3), and d log(s𝓔)/dt = s𝓖/𝓔 − 1, t = log(1/s), 𝓖 ≤ 3∫n(|k|+|∇log n|)e.
(U) strain bound: s·sup(|k|+|∇log n|) ≤ A₀. (I) equi-integrability: for each η there is θ with ∫_A e ≤ η𝓔 for every A in the slice with |A∩B_s(x)| ≤ θs³ for all x.

> **Theorem 7.4.** *Let s_j → 0 with s_j𝓔(s_j) ≤ K, and L₀ > log(K/c₁).*
> *(a) [PROVED] If a normalized bound of curvature in H^δ, δ > 0, holds at s_j, there are centers x_j at time s_j with a nonflat limit.*
> *(b) [PROVED, given 7.2 (ii)] If (U) and (I) hold on the windows W_j = [e^{−L₀}s_j, s_j], then for large j each W_j contains a time and a center at which rescaled limits are not flat.*
> *(c) [PROVED, given L3] If s𝓔 ≤ K on W_j, the same holds without (U) and (I).*

*Proof.* (a) H^δ bounds give strong L² convergence of curvature. If all centers have flat limits, the normalized energy on balls of radius Λs_j tends to 0 uniformly. k → 0 by step 1 of (b). Then [Eps] Theorem 1 extends the solution past s = 0.
(b) Suppose that along a subsequence all centers and all times in W_j have flat limits.
1. *Bounds.* By (U), s𝓔 ≤ C(K,A₀,L₀) on W_j. So 7.2 (ii) applies. Limits are complete.
2. *k.* A limit slice is a complete maximal slice of a flat spacetime. Its universal cover is a complete maximal hypersurface in Minkowski space, so a hyperplane (Cheng–Yau, from memory). So k = 0 in the limit. k_j is bounded in H¹ on the slice, so s‖k‖ → 0 in the mean square on unit balls, uniformly in the center and in time.
3. *Lapse.* Δlog n = |k|²−|∇log n|² is bounded, so log n converges in C¹. The limit n is positive and harmonic on a complete flat manifold, so constant. Hence s·sup|∇log n| → 0.
4. *Gain.* Let A = {s|k| > η′}. By 2, |A∩B_s(x)| ≤ θs³ for large j. By (I) and (U), s𝓖/𝓔 ≤ 3(η′+A₀η+o(1)). So the gain tends to 0 uniformly on W_j.
5. *Contradiction.* log(s𝓔) decreases by at least L₀−o(1) over W_j. So s𝓔 ≤ Ke^{−L₀+o(1)} < c₁ at the end.
(c) L3 gives directly that 𝓔 is constant up to o(𝓔) for flat limits. Then step 5. ∎

**Comparison with [Min] Theorem 1.** There s²|Rm| ≤ A is assumed, and a nonflat limit is found along one sequence that the proof selects. Here the energy bound is needed at the times s_j only, the curvature may be unbounded, and every window works. A pointwise curvature bound implies (U) and (I) locally. For the number K one needs the energy bound separately.

> **Corollary 7.5 (what a flat window must look like) [PROVED, given 7.2 (ii)].** *Let s_j𝓔(s_j) ≤ K and (U) hold, and let all limits in W_j be flat. Then there are times in W_j and sets A_j with |A_j∩B_s(x)|/s³ → 0 uniformly that carry at least the fraction c/A₀ of the energy, c = c(K,c₁,L₀) > 0. By 7.3 the lost curvature has |E|² = |B|² in the mean.*

*Proof.* By step 5, s𝓖/𝓔 ≥ 1−log(K/c₁)/L₀−o(1) at some time. Step 4 bounds the part outside A by 3η′+o(1). The part in A is ≤ 3A₀∫_Ae/𝓔. ∎
**Meaning.** The only way to lose the limit at bounded energy is concentration on sets of volume zero, exactly where the strain is not small.

**Local form [OUTLINE].** For one past set P use balls of radius Rs with past null boundary. The flux has the good sign. Interior estimates replace steps 2 and 3: s|k|, s|∇log n| ≤ C/R in the limit. The argument closes if log K_R ≪ R. So L2 asks for polynomial growth in R.

### 7.5 First failing line
> **L3 for flat limits [OPEN].** *Vacuum slabs of unit size, energy ≤ K, noncollapsed, (g_j,k_j) → flat in H¹×L² (and weakly in H²×H¹). Then sup_t|𝓔_j(t)+flux−𝓔_j(0)| → 0.*

- *Linear case: true.* The gain is a boundary term with a bounded multiplier ([Log] Theorem 1). Low frequencies of k tend to 0 uniformly. Frequencies ≥ M contribute ≤ CΣ_{ν≥M}ν^{−1/2}K^{1/2} → 0. So there is a gain ν^{−1/2}. **This is why L3 is below the critical level**, and (T\*) of CRITICAL_REG is not.
- *Where the nonlinear proof stops.* ∫∫k^{ab}Q_{ab00} with all three factors at high frequency. Strichartz needs ∂g ∈ L¹_tL^∞. At H² it fails by a logarithm and gives no small factor. The trilinear estimate of 1204.1767 has the null structure, but its bound is a constant times (energy)^{3/2}, and it does not use that k_j → 0 in L². One needs its refined form with a factor (‖k_j‖_{L²})^c.
- *Evidence:* SECOND_ORDER and THIRD_ORDER show the cancellation through second order for the frequency shift of rays.
- *Not addressed:* L2 itself. Nothing here bounds s𝓔. The balance d log(s𝓔)/dt = gain−1 allows growth.

### 7.6 Controls

| example | 7.1, 7.4 | comment |
|---|---|---|
| Minkowski | energy 0, no breakdown | consistent; s𝓔 ≥ c₁ is false because nothing breaks down |
| Kasner (−1,2,2)/3 | constant energy per scale in P, nonflat limit | hidden; the theorems do not claim visibility |
| oscillating plane wave ([Min] Fact 1) | flat limit, defect with \|E\|² = \|B\|² | agrees with 7.3; it has no breakdown |
| stable sigma-model solution | analog with matter: L2 holds, limit nonflat | no contradiction, as required. L4 is false there |
| D = 6 cones | the integral has weight 2 | the method is special to D = 4 |

---

## 8. Minimization of each lemma

"Strictly weaker" is meant as in [Comb] 1.1: a model of the same general type exists in which the lemma holds and censorship fails.

| | weakest form | strictly weaker than the conjecture? | natural form already refuted? | relations |
|---|---|---|---|---|
| L1 | Section 1: nonmeagre x ∈ 𝒪 | yes: sigma model in spherical symmetry | yes, for general matter with the dominant energy condition (S1_SCRI Theorem 3) | follows from a boosted form of (T\*); independent of L2 to L10 |
| L2 | liminf, one P, any finite K | yes: same model | "small energy at one time ⇒ regular" is REFUTED (CRITICAL_REG); a universal bound K is not claimed | (C) ⇒ L2 and makes L3 unnecessary |
| L3 | flat limits only, for step 5; full form for step 4 | yes: a local estimate, says nothing on stability | "critical estimate on a non-vacuum background" is REFUTED ([Log] Theorem 2) | (T\*) with ℓ¹ summation is expected to imply it (not proved) |
| L4 | not stable **as a set** | yes, by numerical or kinematic models only ([Comb] W6) | "naked ⇒ unstable" without vacuum is REFUTED (PARITY); "a growing mode suffices" is REFUTED for chaotic sets ([Dyn] 1.2) | split as in [Four] 6.1: regular center (no method) and horizon necks (partial proof in D = 4) |
| L5 | one h\* per datum, along one sequence of depths | yes: it does not give censorship without L6 | "pairing forces a growing mode" is REFUTED ([Dyn] 2.5) | for exactly self-similar O: ⇔ a growing mode ([Dyn] Corollary 3). L5 and L6 together replace L3 and L4 |
| L6 | variation along lines of one law | yes: it holds for a stable linear flow, so in the sigma model (expected) | "bounded maps have bounded derivatives" is REFUTED ([Den] 5.2) | holds if the response has one sign |
| L7 | one bad datum in each open set | yes: silent on compact pasts | no | implied by the final state conjecture |
| L8 | one window, frequency-dependent bound | yes: charged spherical model has it, and local singularities are not concerned | a tail with nonzero *linear* coefficient at Kerr: expected to fail ([Kerr] 0.4) | implied near two-ended Kerr by family 264 (claimed, not refereed) |
| L9 | (A1), (A2) | yes, as L8 | "κ continuous and open ⇒ zero set null" is REFUTED ([Deg] Lemma 2) | L9 removes the case where L8 fails |
| L10 | 1% of the seeds, J > K | yes, as L8 | "every nearby datum is inextendible" is REFUTED (ROUND6_VACUUM 60) | a remainder statement and the least precise item |
| L11 | for each extendible datum one Q_i | not known; it is close to a classification of horizons | uniform choice of one Q for all data: fails, since types differ | contains L2, L3, L7, L10 for every datum |
| L12 | no interior of the zero set | yes: meaningless without L11 | the form dQ_i ≠ 0 at Kerr | L8 ⇒ L12 for the Kerr type |

### 8.1 Control examples

| example | L1 | L2 | L3 | L4 | L5 | L6 | L7–L10 |
|---|---|---|---|---|---|---|---|
| stable naked sigma model | holds | holds | – | **false, so vacuum is necessary** | **false** | holds (expected) | – |
| Kasner (−1,2,2)/3 | – | holds in P | holds | excluded: trapped | true: partner rate 4/3 < 2 | – | – |
| K = 1/3 scalar solution | – | holds | – | excluded: trapped | not needed, no growing mode | – | – |
| D = 6 cones | – | scaling differs | – | holds in computed cases ([HD]) | holds, rate D−3 > 0 (INVERSION Theorem 3) | – | – |
| Minkowski | empty | empty | true | excluded: flat | false (rates ≥ 4), and O is regular, so not claimed | – | – |
| Kerr | – | – | – | – | – | – | bad datum; L8 must hold there |
| photon rocket | **false, so vacuum is necessary** | – | – | – | – | – | – |
| extremal holes | – | – | – | – | – | – | L8 fails, so L9 is necessary |

---

## 9. The smallest set, and ranking

**For both conjectures (C² class for strong): {L1, L2, L3, L4, L7, L8, L9, L10}.** L4 and L3 (in weak censorship) can be exchanged for {L5, L6}. I did not find a smaller set without joining lemmas into a restatement of the conjecture.

*Leverage* (proofs; links). For T-S2 I count what L11 contains.

| rank | lemma | T-W1 | T-W2 | T-S1 | T-S2 | links |
|---|---|---|---|---|---|---|
| 1 | L2 | × | × | × | in L11 | uniform bounds, state space, nonflat limits |
| 2 | L3 | × | – | × | in L11 | state space, nonflat limits |
| 3 | L4 | × | (L5) | × | – | the final contradiction |
| 4 | L1 | × | × | – | – | entry to the local problem |
| 5 | L7 | – | – | × | in L11 | entry to the inner horizon |
| 6 | L8 | – | – | × | gives L12 | inner horizon |
| 7 | L10 | – | – | × | in L11 | remainder |
| 8 | L9 | – | – | × | in L11 | extremal case |

*Distance from published mathematics, nearest first:*
1. L8 at Kerr: linear theory is published, and a nonlinear claim exists.
2. L3: the method of 1204.1767 applies, and one refined estimate is missing.
3. L9: a theorem in the neutral scalar model (2603.10378). In vacuum, decay on extremal Kerr is missing.
4. L7: a theorem or preprint near Kerr only.
5. L1: critical regularity in boosted regions.
6. L10: no theory for several of its cases.
7. L2: no a priori bound at this level is known.
8. L4: no method.

---

## 10. Plan for a strong group

**Order.** L3 first. It is the nearest missing estimate of high leverage. L2 and L4 are the main theorems.
**In parallel:** {L3}, {L8, L9}, {L4 linear part}, {L1}. L2 should wait for L3, since its proof needs the same trilinear estimate. L7 and L10 come last.

| lemma | first theorem to aim at (statement) |
|---|---|
| L3 | *There are ε, c > 0: for vacuum slabs of unit size, noncollapsed, with energy ≤ ε², \|𝓔(t)−𝓔(0)+flux\| ≤ Cε²·‖k‖^c, where ‖k‖ is the supremum over slices of the L² norm.* First on a fixed vacuum background, with a linearized curvature field |
| L2 | *Let a maximal foliation of smooth data break down at s = 0, noncollapsed, with s·sup(\|k\|+\|∇log n\|) ≤ A. Then liminf_{s→0}s𝓔 < ∞.* This excludes that waves gain energy faster than the scaling rate for all late times |
| L4 | *Every smooth homothetic vacuum vertex with regular center, nonzero shear on its past cone, and no trapped sphere has a supported linearized solution that grows slower than e^{2t}* ([Comb] 7.4). First on one explicit twisted solution |
| L5, L6 | *In the spherical scalar model, along a one-parameter line through a threshold datum, the rescaled germs have bounded variation at each depth, uniformly up to the exit time* |
| L1 | *No nonflat vacuum solution of finite energy is invariant under a boost combined with a scaling at a point of null infinity* (S1_SCRI 6.4) |
| L8 | *(P) holds at exact two-ended Kerr, 0 < \|a\| < M: the quadratic remainder of a pulse in the slab [v_n,v_n+1] has loss e^{o(v_n)}* |
| L9 | *(A1): the set of vacuum data that settle to subextremal Kerr is open*, from a hyperboloidal version of 2606.28253 |
| L7 | *Let a vacuum exterior stay bounded, with bounded and noncollapsed geometry, for infinite time. Then some sequence of late times converges locally to a stationary solution.* |
| L10 | *Noncompact null boundary pieces with imprisoned complete generators do not occur in smooth vacuum extensions of asymptotically flat data* ([Deg] 4.5) |

---

## 11. Points for a second reader
1. Theorem 7.4, step 2: regularity of a limit maximal slice of class H²×H¹ in flat spacetime, and the Cheng–Yau theorem for the universal cover.
2. Theorem 7.3: bounds of the time component of the connection in Coulomb gauge for K not small (use small balls, then a partition of unity).
3. c₁ in 7.4 uses the global form of [Eps] Theorem 1 with the volume hypothesis.
4. T-W1, step 4: the semiflow on pairs (germ, defect measure) and closedness of "not regular" are part of L3 in its full form. I did not verify them. Points of the state space with a nonzero defect are not regular points.
5. T-W1, step 7: [Comb] Theorem 2 was marked there as not verified for gauge continuity.
6. T-S1, step 3.1: the use of T-W1 for past sets that are not visible. Trapped limits without J = ∞ must be covered by L10.
7. T-W2: measurability of x ↦ h\*_x, and L6 for germs modulo gauge.
8. The visible P can lie outside the region reached by a global maximal foliation. Then only the local form of 7.4 applies, and it is an outline.

**Literature check:** two web searches on weak limits and L² curvature. Prior project searches cover the rest. Absence is weak evidence.

**Plain meaning.** We wrote complete proofs of both conjectures in which the unknown parts are twelve precise statements, and eight of them are enough. The part that all proofs share says that zoomed pictures of a singularity settle to a real strong-field picture. We showed that this follows if one number stays finite at some sequence of times and if gravitational-wave energy at very short wavelength is conserved in weak fields. The two hardest parts remain: the bound of that number, and the proof that a repeating collapse of pure gravity is always unstable.

# Cauchy horizons of rotating black holes: chain, tail functional, finite-time form, first failing line

30 December 2026. One author (AI), no second reader. Check script: `kerr_interior/check.py`, `kerr_interior/check.log`.

Evidence levels: **PROVED** (argument here, not refereed); **THEOREM** (refereed publication); **PREPRINT** (unrefereed, human author); **CLAIMED** (AI manuscript, unrefereed); **CONDITIONAL**; **HEURISTIC**; **OPEN**. [R] = I read the statement in the source text. [A] = abstract only.
[Red] = FULL_SCC_REDUCTION, [Den] = SCC_DENSITY, [Weak] = SCC_WEAKFORM, [Prob] = IDEA_PROBABILITY, [Comb] = COMBINE, [Rep] = github.com/SRestia/strong-cosmic-censorship.
**Class X** = continuous metric, connection in L²_loc. **D_R** = smooth vacuum data that are exactly Kerr outside a ball. **𝒟** = the weighted space of [Red] 1.1.
κ = κ₋ = (r₊−r₋)/(2(r₋²+a²)), v = advanced time, so Ω² ~ e^{−κv} at the Cauchy horizon.

## 0. Result in short

1. **Openness costs nothing (Proposition 1, PROVED).** For each seed ball O and each K, "the tidal integral exceeds K on more than a fixed fraction of O" is an open condition. It is certified at finite time by Cauchy stability. So no continuity of a tail coefficient is needed. The good set is a countable intersection of these open sets.
2. **Only density is needed, and a tail is only one way to get it.** At a bad datum d it is sufficient to find a perturbation that is visible in *one late window* v ∈ [v_n, v_n+1] (statement **(P)**, Section 4). Theorem 2 (PROVED): (P) implies that the bad data are meagre. Theorem 3 (PROVED): with independent random far pulses, it implies inextendibility for almost every perturbation.
3. **No openness of "settles to Kerr" is needed.** (P) is used only at a datum that itself settles to Kerr. The perturbed datum is followed only up to a finite time.
4. **The tail functional L is the harder route.** On 𝒟 it is not expected to be defined on any open set. On D_R near Kerr the expected leading coefficient is *quadratic* in the perturbation, and nobody has proved that it is not zero.
5. **First failing line, tail route:** the metric must converge on the horizon faster than v^{−3}. The best stated rate is v^{−2−ε} (preprint); v^{−3} is only sketched.
6. **First failing line, window route:** (P) itself, that is, a comparison of two nonlinear solutions in one late slab with loss e^{o(v)}. Family 264 claims a version for data near two-ended Kerr.
7. **The full conjecture stays open.** The global obstacles are the final state problem, extremal limits, and the part of the horizon far from timelike infinity.

---

## 1. Chain table

Target **T**: *for generic data whose development has a black hole that settles to a subextremal rotating Kerr exterior, there is no class-X extension across the Cauchy horizon.*

| no. | link | exact statement | field | status |
|---|---|---|---|---|
| K1 | settling | on the horizon and in a late slab, the metric converges to Kerr(M,a), 0<\|a\|<M, with a rate v^{−m}, m > 1, and with derivatives | exterior stability | near Kerr: PREPRINT, all \|a\|<M (Hintz, m = 2+ε; Szeftel). Small \|a\|: Klainerman–Szeftel and others. Far from Kerr: OPEN (final state problem) |
| K1′ | C⁰ interior | K1 ⇒ a Cauchy horizon with continuous metric exists near timelike infinity | interior stability | THEOREM (Dafermos–Luk, from a hypersurface inside the hole); step from the horizon: "[22]" in Luk–Sbierski, and Gurriaran for small \|a\| |
| K2 | lower bound on the horizon | the l=2, m≠0 part of the s=+2 curvature component is not smaller than v^{−p} on average, and the rest is smaller | late-time tails | linear: THEOREM (small \|a\|) and PREPRINT (all \|a\|<M). Nonlinear: **OPEN**, also the upper bound |
| K3 | transfer | K1 with enough rate + K2 ⇒ curvature blow-up at the horizon | interior instability | PREPRINT, conditional on K2 (Gurriaran; Luk–Sbierski) |
| K4 | exclusion of extensions | blow-up ⇒ no extension | low-regularity geometry | Lipschitz: accepted paper (Sbierski, 2409.18838). Class X: Proposition 4 below (PROVED given stated inputs); CLAIMED in Physics Commons 11842 |
| K5a | openness | the good set is a G_δ set | category | **PROVED** (Proposition 1). No tail is used |
| K5b | density | near each bad datum there is a datum with tidal integral > K | category, dynamics | from K2–K4 if L≠0 is dense; or from (P). **OPEN** in both forms; near two-ended Kerr CLAIMED (family 264) |
| K6 | global part | every other piece of the boundary of a generic development | all | **OPEN** (Section 6.3) |

**(P) replaces K2, K3, and K5b together.** Then the chain is K1 + (P) + K5a + [Den] Theorem 1.

### 1.1 Control examples

| link | exact Kerr | axisymmetric perturbation | extremal Kerr | charged spherical model (Luk–Oh) | Schwarzschild limit |
|---|---|---|---|---|---|
| K1 | holds | holds | rate and redshift fail | theorem for that model | a = 0 excluded: no Cauchy horizon |
| K2 | false, L = 0 | the m = 0 part is one power faster on the horizon (factor am in Ma–Zhang) and Gurriaran's condition fails | different tails | theorem: L ≠ 0 is open and dense | – |
| K4 | an extension exists, consistent | not decided by the cited theorems | – | C² class | spacelike singularity |
| K5a | Kerr is in a closed bad set, consistent | – | – | consistent | – |
| (P) | the bad datum d; (P) must hold there | perturbation must have a nonaxisymmetric part, or another nonzero component | **fails**: ν_n is only a power of v_n | plausible | – |

---

## 2. Literature, item by item

### 2.1 (a) Exterior stability
- **Small |a|:** Klainerman–Szeftel, arXiv:2104.11857 [A]: "the full, unconditional, nonlinear stability of the Kerr family Kerr(a,m) for small angular momentum, i.e. |a|/m ≪ 1". Completed by Giorgi–Klainerman–Szeftel, arXiv:2205.14808 [A], and Shen. Hintz describes the rate there as t^{−1−ε}.
- **Full range, I:** Hintz, arXiv:2606.28253v2, PREPRINT, 339 pp. Theorem 1.1 [R]: data equal to Kerr outside a compact set and small in H^d. Then |g − g_b| ≲ (1+t̃)^{−2−ε} in compact sets. The larger class has finite expansions r^{−z}(log r)^k, z > 1, plus a remainder r^{−3−ε}. Remark [R]: this decay "is strong enough for the main result of Dafermos–Luk".
- **t^{−3}:** Theorem 13.5 there, with the text "While we will not give complete arguments, we shall indicate how to prove" [R]. Remark 13.6 [R]: sharpness needs S₂, V₂ ≠ 0 generically; "we do not attempt in this paper to determine whether or not this is so".
- **Full range, II:** Szeftel, arXiv:2609.40068v2, PREPRINT, 166 pp. Theorem 1.2 [R]: g = g_Kerr + O(ε₀ r^{−3/2−δ}). The development "has a complete future null infinity" and converges in its causal past to a nearby Kerr. It uses companion papers of Ma–Szeftel.
- **Consequence for LIT.md 4.1:** the second full-range preprint (Szeftel) must be added there.
- **Quasilinear waves, full range:** Dafermos–Holzegel–Rodnianski–Taylor, arXiv:2410.03639 [A].

### 2.2 (b) Tails
**Linear, Teukolsky equation on Kerr.**
- Ma–Zhang, arXiv:2111.04489, Commun. Math. Phys. 401 (2023), Theorem 1.1 [R]. Smooth compactly supported data. Leading terms with explicit coefficients Q_{m,s}. On the horizon the s=+2 component of an azimuthal mode is D·Q_m Y_m τ^{−7} with error τ^{−7−ε}. "constant D₊ₛ,H₊ vanishes if and only if am = 0"; then the rate is τ^{−8}. Valid for small |a|, and for |a|<M under an energy–Morawetz assumption. Remark [R]: "the value of Q_{m,s} is nonzero for generic initial data".
- Millet, arXiv:2302.06946, PREPRINT, Theorem 1.2 [R]: leading term for compactly supported data, all |a|<M.
- Shlapentokh-Rothman–Teixeira da Costa, arXiv:2302.08916 [A]: boundedness and decay, all |a|<M.

So in linear theory the coefficient is a **continuous linear functional** of the data, and it is not zero. THEOREM for small |a|.

**Nonlinear vacuum: no theorem exists for the tail, neither upper nor lower bound at the expected rate.** The expected rate is not v^{−7}:
- Luk–Oh, arXiv:2404.02220 [R]: "one may expect that generic dynamical black holes settle down to Kerr with a slower — but more stable — rate of τ^{−6} instead of the rate τ^{−7} predicted by Price's law". What they prove concerns wave equations on dynamic backgrounds.
- Gajic–Kehrberger, arXiv:2511.23242 [R]: precise leading term for scalar waves on backgrounds that settle to Schwarzschild, one power slower than Price's law for nonspherical solutions. The Einstein equations are announced: "in future work".
- Gautam, arXiv:2412.17927 [A]: tails for the charged spherical model.
- Rostworowski, arXiv:2612.11693 and 2612.00198 [A]: around Minkowski space second-order gravitational tails cancel. "Second-order black hole tails are thus curvature effects."
- Physics Commons issue 7223 (listed as PC-90868) [R]: asks if the news of every slightly perturbed Kerr black hole decays faster than u^{−4}. It reports no theorem on either side, and disagreement between perturbative calculations.

### 2.3 (c) Interior
- **C⁰ stability.** Dafermos–Luk, Ann. of Math. 202 (2025), arXiv:1710.01722. Theorem 4.2 [R]: data on a hypersurface inside the hole, with τ^{1/2+δ}-weighted L² and L^∞ smallness of the difference from Kerr (5 derivatives of the metric in L²). Then a nontrivial Cauchy horizon with continuous metric. The theorems from the event horizon are announced there as "to appear".
- **Linear waves.** Luk–Sbierski, arXiv:1512.08259 [A]: infinite energy on hypersurfaces transversal to the Cauchy horizon, assuming upper and lower bounds on the event horizon. Dafermos–Shlapentokh-Rothman, arXiv:1512.08260 [A]: constructs solutions with infinite local energy near every point of the Cauchy horizon, from scattering data at past null infinity. The proof uses time translation and a nontrivial transmission map, and no tail.
- **Linear gravity.** Sbierski, arXiv:2201.12295, accepted in Ann. PDE [A]: integrated upper and lower bounds for the s=+2 Teukolsky field on the horizon imply that it is singular at the Cauchy horizon. The conditions hold for generic compactly supported data on slowly rotating Kerr, by Ma–Zhang. Strengthened in arXiv:2604.06283, Theorem 2.2 [R]. Pointwise asymptotics: Gurriaran, arXiv:2409.02670, 2503.24114 [title and citations].
- **Nonlinear vacuum, no symmetry.**
  - Gurriaran, arXiv:2603.17911v2, PREPRINT, Theorem 4.5.1 [R]. Data on a spacelike hypersurface slightly inside the hole, decay v^{−3−δ} to Kerr, and leading term v^{−6}ΣA_m(r)Q_mY_m. If (Q₋₂,Q₋₁,Q₁,Q₂) ≠ 0: no Lipschitz extension across the horizon for u < u_f ≪ −1. Remark 1.5.2 [R]: the rate is "faster than the one obtained in" the stability papers. It extends to metric rate m ∈ (1, 3+δ] and tail v^{−p} with 1 < p < 2m.
  - Luk–Sbierski, arXiv:2604.04877, PREPRINT, Theorem 1.2 [R]. Characteristic data on the event horizon. Weighted bounds with q ∈ ℤ, q ≥ 7: ∫v^q|l=2 part|² = ∞, while the l>2 part, the v-derivative, and the bounds with q₋ < q are finite. Conclusion: same Lipschitz statement. Theorem 4.38 [R]: averaged double primitive of the curvature has infinite L² norm, see (4.39). Remark 4.8 [R]: "Conjecturally, when q = 11, our assumptions correspond to the decay rate for generic solutions within the class which are conformally regular at future null infinity", and q = 7 to Gajic–Kehrberger type data.
- **Weak null singularities:** Luk (J. Amer. Math. Soc. 2018) constructs them. Sbierski, arXiv:2409.18838, accepted in Invent. Math. [A]: Lipschitz inextendibility from curvature blow-up.
- **No published human theorem has genericity for nonlinear vacuum.** Both 2026 preprints assume K2.

### 2.4 (d) One-ended interiors
Source: Van de Moortel, C. R. Mécanique 353 (2025), arXiv:2501.13180 [R in part].
- Spherical charged scalar collapse, arXiv:1912.10890, accepted in Duke Math. J. [A]: a weakly singular Cauchy horizon "cannot ever 'close off' the space-time". So another boundary piece exists: r = 0, or a horizon that starts at a locally naked singularity of the center.
- arXiv:2510.07431, PREPRINT [A]: one-ended examples with a null piece and a spacelike piece, by gluing. Near the transition the spacelike piece is Kasner-like with exponents that degenerate to (1,0,0).
- Vacuum: the survey says that the spacelike case "is more uncertain in that Kasner-type singularities are not expected to be stable" [R]. I found no vacuum theorem on the boundary near the center.
- Two ends, small perturbation of Kerr: the horizon closes off with no spacelike piece. This is Theorem 3 announced ("to appear") in Dafermos–Luk [R].

### 2.5 (e) Family 264, openai/math, 23 September 2026
- **Statement** (Theorem 1.2 of the square-integrable paper [R]): for M>0, 0<|a|<M there is ε such that the data in U_ε = {p₁₀ < ε} with a future extension in C⁰∩W^{1,2}_loc form a meagre set. Limits [R]: "No nonrotating or extremal case, estimate uniform as |a| tends to 0 or M, or genericity outside these neighborhoods is asserted. Nor is inextendibility asserted to be open."
- **Method** [R]: countable closed tests from a positive-measure family of geodesics; one exact vacuum Gaussian-beam packet with amplitude A_T = e^{−κT/4} and frequency e^{ζT}, entering at v ≥ (1−ν)T; curvature signal (Proposition 6.2) larger than 2A_T; averaged holonomy; Baire. Their text: "Every persistence assertion concerns a fixed finite observation; the argument does not require continuity of maximal geodesic lifetime."
- **Exterior** [R]: taken from the 151-page C² companion, for all data in U_ε, on finite slabs. That paper uses Häfner–Hintz–Vasy, arXiv:2506.21183 (PREPRINT). No tail bound is assumed.
- **Assessment:** I found no published expert verdict. S.-J. Oh wrote an essay and started a reading group (secondary source: postcutoff.com, last verified there on 25 December 2026). Physics Commons 11842 (all s > 1) has the status "AI-checked".

### 2.6 Search record
arXiv API (8 queries, about 300 titles), about 35 arXiv abstract pages, about 15 full texts searched by keyword (not read in full), web (5 queries), Zenodo (4 queries, 2 failed), GitHub repositories (2 queries), openai/math contents, Physics Commons issues (2 queries), [Rep] (4 files, partial). Hexagon: one web query, no direct query. Forward citations were followed by title and by the reference lists of the 2026 papers, not by a citation index. So this is no basis for a priority claim.

---

## 3. Finite-time certification (the coordinator's question)

### 3.1 Notation
From [Weak] 1.1: seeds z ∈ TΣ, geodesic ξ_z, lifetime T_d(z), P = ∫R(E_i,ξ̇,E_j,ξ̇)ds, ℐ = ∫|P|²ds, J = max(T,ℐ). J is the gauge-free version of "local energy at the Cauchy horizon".

### 3.2 Openness
> **Proposition 1 (PROVED).** *Fix η ∈ (0,1). For each seed ball O and K < ∞ the set*
>  𝒪(O,K) = {d ∈ 𝒟 : μ(O∩{J_d > K}) > ημ(O)}
> *is open in 𝒟. If d ∈ 𝒪(O,K), a finite part of the development certifies it.*

*Proof.* The complement is F(O,K) = {μ(O∩{J_d ≤ K}) ≥ (1−η)μ(O)}, closed by [Weak] 4.1. For the certificate: {J_d > K} is the increasing union over s₀ of the seeds for which the geodesic exists beyond K, or for which ∫₀^{s₀}|P|²ds > K with s₀ < T_d. By continuity of measure, one compact set of seeds and one bounded choice of s₀ already give more than ημ(O). This is a compact part of M_d, and [Weak] Theorem 1 gives stability of the strict inequality. ∎

> **The good set** 𝒢 = ∩_{O,K∈ℕ} 𝒪(O,K) (rational balls) *is a G_δ set. If 𝒢 is dense, it is residual, and generic data have no class-X extension* ([Weak] 4.2, 4.3).

So the scheme of FULL_WCC_REDUCTION, Theorem A, applies without change. The set 𝒢 itself is not claimed to be open. Family 264 makes the same reservation.

### 3.3 Decision on "L nonzero"
| question | answer |
|---|---|
| Is continuity of L needed for genericity? | **No.** Proposition 1 replaces it. |
| Can "L ≠ 0" be certified at finite time? | **Not from finite data alone.** Two data that agree in {r ≤ R} have the same development for v ≤ v₁(R), and a later pulse can change L (as in Luk–Oh II, Proposition 9.6, for the spherical model). A certificate needs a bound \|v^pα − L\| ≤ Cv^{−δ} with C uniform near d. That bound is an infinite-time theorem. |
| Can the consequence "J > K" be certified at finite time? | **Yes, always.** |
| What time is needed? | On a window where the normalized horizon field has size α₁, the tidal integral is about e^{κv₁}α₁². So v₁ ≈ κ^{−1}log(K/α₁²). With α₁ = v₁^{−p} this is (log K)/κ up to log log terms. |

**Which estimates give the certificate for one datum with K1 and K2.** In Gurriaran's and Luk–Sbierski's theorems, the solution in {v ≤ v₁} depends only on the part of the data with v ≤ v₁ (domain of dependence). So their lower bounds at v₁ use the tail only on [v₀, v₁], with constants that depend on the assumed bounds. Openness then follows by Proposition 1.

**Where infinite time still enters:**
1. K1 for the unperturbed datum d, to have late windows for all n.
2. A *sequence* v_n → ∞. The perturbation must tend to 0 in every C^k norm, so the blueshift e^{κv_n} must be unbounded.
3. In the class D_R only: a response of a compactly supported perturbation at the times v_n. This is a lower bound along a sequence of finite times. An asymptotic law is not needed. Section 4.4.

---

## 4. Density from one late window

### 4.1 The hypothesis
Let 𝒴 ⊂ 𝒟 be any set of data with K1 in one end. No topological property of 𝒴 is assumed. For d ∈ 𝒴 let S(d) be the set of seeds whose geodesic ends on the piece CH(d) = {v = ∞, u < u_f(d)} of the Cauchy horizon near timelike infinity.

> **(P) at d.** *For each measurable S ⊂ S(d) with compact closure there are v_n → ∞, numbers ν_n, b_n > 0, C ≥ 1, and exact smooth vacuum data d_n[t] ∈ 𝒟, t ∈ [−1,1], with d_n[0] = d, such that:*
> 1. *d_n[t] → d in 𝒟, uniformly in t;*
> 2. *for z ∈ S outside a set Z_n with μ(Z_n) → 0, the geodesic of d_n[t] crosses the window v ∈ [v_n,v_n+1] inside the development, with C^{−1}ν_n^{−1} ≤ ds/dv ≤ Cν_n^{−1};*
> 3. *for these z and all t, t′: ‖P^t(z,·) − P^{t′}(z,·)‖_{L²([v_n,v_n+1],dv)} ≥ |t−t′| b_n;*
> 4. *b_n²/ν_n → ∞.*

(The frames E_i are chosen on Σ, continuous in t.)

### 4.2 Consequences
> **Lemma (PROVED).** *Under (P), for z ∈ S∖Z_n the set {t : J_{d_n[t]}(z) ≤ K} has diameter ≤ 2(CKν_n)^{1/2}/b_n.*

*Proof.* If J ≤ K at t, item 2 gives ‖P^t‖_{L²(dv)} ≤ (CKν_n)^{1/2}. The same holds at t′. Use item 3 and the triangle inequality. ∎

> **Theorem 2 (PROVED).** *Suppose (P) holds at every d ∈ 𝒴. Then the set E of d ∈ 𝒴 that have a class-X extension, in which a set of seeds of positive measure ends on CH(d), is meagre in 𝒟.*

*Proof.* Take η = 1/4.
1. Let d ∈ E. By [Den] Section 2 (Proposition 8 of [Rep]), J_d < ∞ for almost every seed of a set S′ ⊂ S(d) of positive measure. By Lebesgue density there are a rational ball O and K ∈ ℕ with μ(O∩S′∩{J_d ≤ K}) ≥ (7/8)μ(O). Let E(O,K) be the set of these d. Then E = ∪E(O,K), a countable union, and E(O,K) ⊂ F(O,K).
2. Suppose E(O,K) is dense in a nonempty open U. F(O,K) is closed, so U ⊂ F(O,K). Take d ∈ U∩E(O,K) and S = O∩S′. By (P), d_n[t] ∈ U for all t and large n. By the lemma and Fubini's theorem, the average over t ∈ [−1,1] of μ(S∩{J_{d_n[t]} ≤ K}) tends to 0. So for one t, J > K on more than (3/4)μ(O). This contradicts d_n[t] ∈ F(O,K), which asks for J ≤ K on at least (3/4)μ(O).
3. So each E(O,K) is nowhere dense. ∎

*What is not used:* openness of 𝒴, settling of d_n[t], a tail of d, a holonomy estimate, or a second extendible datum. The unperturbed P is not estimated: d is bad, so P is small there.

> **Theorem 3 (almost every perturbation; PROVED).** *Let d ∈ 𝒴, let t = (t₁,t₂,…) have independent coordinates, uniform on [−1,1], and let x_t ∈ 𝒟 be a measurable family. Let S be a set of seeds with finite measure. Suppose that for infinitely many n, items 2 and 3 of (P) hold when only the coordinate t_n varies, with b_n²/ν_n → ∞ and exceptional sets Z_n(t) with E μ(Z_n(t)) → 0. Then with probability 1, J_{x_t} = ∞ for almost every z ∈ S. So x_t has no class-X extension that a positive-measure subset of S reaches.*

*Proof.* Fix z and all coordinates except t_n. By the lemma the set of t_n with J ≤ K and z ∉ Z_n has length ≤ 2(CKν_n)^{1/2}/b_n. So the product measure of {J ≤ K} is at most μ(S)(CKν_n)^{1/2}/b_n + Eμ(Z_n) → 0. This holds for each K. ∎

- Natural family: a sparse sum of far pulses, with amplitude t_na_n at radius ~ v_n. The coefficient a_n may decay faster than every power of v_n, for example e^{−(log v_n)²}. All weighted norms stay finite. The bad proportion of t_n is then still exponentially small (script: 10^{−28} at v = 200 for κ = 1, K = 10⁶).
- This answers the request for [Prob]. The criterion [Prob] 2.1 also holds, with limiting density 1, if one *fixed* direction works at infinitely many windows. Theorem 3 needs no fixed direction, no linear structure of the data set, and no scalar functional.
- Later pulses do not change window n, by the domain of dependence.
- "Shy" in the strict sense needs a linear space of data. Vacuum data are not one. Theorem 3 is a statement about one explicit probability law for each datum.

### 4.3 Why (P) is plausible, and which part is known
**The slab reduction (geometry PROVED, estimates HEURISTIC).** Take a pulse that starts at r ≈ v_n on Σ. The development of d_n[t] equals that of d for v < v_n − C. So only the slab N_n = {v_n−C ≤ v ≤ v_n+1} matters. For *every* d that finally settles to Kerr, also for d far from Kerr, this slab is close to a Kerr slab when n is large:
- far part, u → −∞: weak field, size 1/v_n;
- the outgoing radiation of d crosses the slab at r ≈ v_n with amplitude O(1/v_n);
- near and inside the hole: close to Kerr with the rate of K1.

So the hypothesis "d close to Kerr" of family 264 is natural only for the uniform control of the background. The mechanism uses only the late slab.

**Sizes.** ν_n ≈ e^{κv_n}. A pulse with horizon amplitude a_n and fixed wavelength gives b_n ≈ ν_na_n, and b_n²/ν_n ≈ e^{κv_n}a_n². It is sufficient that a_n ≥ e^{−(κ/2−δ)v_n}.

**Linear + quadratic criterion (PROVED, elementary).** Suppose P^t − P^{t′} = (t−t′)εΠ + r with ‖Π‖ ≥ ν_nm_n and ‖r‖ ≤ |t−t′|ε²ν_nΛ_n. Then items 3 and 4 hold if εΛ_n ≤ m_n/2 and ε²m_n²ν_n → ∞. So one needs
 **Λ_n ≤ m_n²e^{(κ/2−δ)v_n}** (choose ε = e^{−(κ/2−δ/2)v_n}/m_n). (4.1)
Subexponential loss Λ_n = e^{o(v_n)} with m_n = e^{−o(v_n)} is sufficient. Plain Cauchy stability gives only Λ_n ≤ e^{Cv_n} with an unknown C. That is not sufficient.

| input for (P) | exact Kerr | near two-ended Kerr | settles to Kerr, no smallness on Σ |
|---|---|---|---|
| exact vacuum data with a far pulse | [Weak] 3.5 (localized gluing) | CLAIMED, 264 Proposition 4.1 | expected, same method |
| response of the pulse on the horizon and at r₋ | fixed frequency: an ODE solution that is purely ingoing at the horizon cannot vanish there without being zero. So transmission is not zero | CLAIMED, (4.4) and Proposition 6.2 | same |
| difference of two nonlinear solutions in the slab, loss e^{o(v_n)} | OPEN as published; [Weak] (K-a) | CLAIMED, Theorem 5.1, for one amplitude | **OPEN** |
| geodesics, frames, ds/dv | from the continuous metric and ∫\|χ̂\| < ∞ | CLAIMED, Proposition 6.3 | near CH(d): from Dafermos–Luk type bounds |

**Relation to family 264.** Their experiment compares t = 1 with t = 0 only. This is enough for the category conclusion with t restricted to {0,1}: the lemma gives J > K at t = 1, because J ≤ K at t = 0. So [Den] Section 2 with their Propositions 4.1, 6.2, 6.3 and Theorem 5.1 gives a second proof of their Theorem 1.2, in which their Section 7 (averaged holonomy) is not used. CONDITIONAL on: these propositions, and on the passage from the coordinate block D(∂_v,·) to the parallel frame. I did not write out that passage. Size check: P ≈ ν·A_Tλ, so ℐ ≈ e^{κT}·e^{−κT/2}λ² → ∞.

### 4.4 If far pulses are not allowed: the class D_R
On D_R the data are exactly Kerr outside a fixed ball. Then a perturbation direction h is compactly supported, and one needs its response at late times v_n. This is where a tail enters. By (4.1) the requirement is only
 **limsup_n (1/v_n) log m_n ≥ 0 along one sequence**: the linearized response at d is *not exponentially small*.
- At d = Kerr: true. The response is ≈ v^{−7} for m ≠ 0 (Ma–Zhang for small |a|; Millet for |a|<M, exterior statement). Missing: the quadratic remainder bound (4.1) up to v_n.
- At other d ∈ 𝒴∩D_R: OPEN. It is much weaker than a Price law. A proof could show that exponential decay for *every* h is impossible.

---

## 5. The tail functional L

### 5.1 Definition
Expected form on the horizon, for a class of data with one rate p:
 ψ₀|_{H⁺} = v^{−p} Σ_{|m|≤2} L_m(d) Y_m^{+2} + O(v^{−p−δ}), **L = (L_m)_{m≠0} ∈ ℂ⁴.** (5.1)
The useful condition is L ≠ 0 for *one* m ≠ 0 (Gurriaran's condition). The m = 0 coefficient is not sufficient there. No quadratic form over modes is needed, because l > 2 modes decay faster.

### 5.2 Is L defined, continuous, and not zero?

| class | expected p | L at leading order near Kerr | defined on an open set? | continuous? | L ≢ 0? |
|---|---|---|---|---|---|
| linear theory, compact support | 7 | linear functional Q_m | yes, THEOREM | yes | yes |
| D_R, nonlinear | 6 (Luk–Oh and Gurriaran expectation) | **quadratic**: the linear tail v^{−7} contributes nothing at v^{−6} | OPEN | OPEN | OPEN. Not implied by linear theory |
| data with one fixed r^{−z} expansion of Gajic–Kehrberger type | 4 | linear in the expansion coefficient (HEURISTIC) | OPEN | OPEN | expected |
| 𝒟 (weights r^{−1}, no expansion) | none | – | **no** (HEURISTIC): an arbitrarily small tail r^{−1−ε} changes the rate. So the set where p = 6 holds has no interior | – | – |

- **The usual argument "linear theory gives L ≠ 0" fails on D_R.** If p = 6 is correct, then L(Kerr+εh) = ε²B(h,h)+o(ε²). One must show B ≠ 0. For second-order tails on black holes no theorem exists, and around Minkowski space the second-order terms cancel (Rostworowski).
- If B ≡ 0 and no other v^{−6} term exists, then p = 7 and L is linear again. Both cases would be good. What is missing is the decision and a uniform remainder.
- **Correction to [Comb] 6.3.** [Comb] Theorem 1 does not apply to a response cε², because ε² is a polynomial. The correct tool is [Prob] 2.2: at Kerr, B(h,h) ≠ 0 makes ε = 0 an isolated zero.

### 5.3 Conditional theorem, tail form
> **Theorem 5 (CONDITIONAL).** *Let 𝒦 ⊂ D_R be open. Assume:*
> *(T1) for each d ∈ 𝒦 the horizon geometry converges to Kerr(M,a), 0<|a|<M, at a rate v^{−m}, m > p/2, m > 1, with N₀ derivatives, and (5.1) holds just inside the horizon in Gurriaran's gauge;*
> *(T2) {d ∈ 𝒦 : L(d) ≠ 0} is dense in 𝒦;*
> *(T3) for L(d) ≠ 0 the conclusion of Proposition 4 below holds.*
> *Then the data in 𝒦 with a class-X extension across CH(d) that is reached by a positive-measure set of seeds form a meagre set.*
> *If moreover (T2′) there is a probability law of perturbations x_t of each d, with P(L(x_t) = 0) = 0, then the conclusion holds for almost every perturbation of each d ∈ 𝒦.*

*Proof.* Let E be the bad set, and E(O,K) as in Theorem 2, now with the extra condition that the good seeds are in S(d). If E(O,K) is dense in an open U ⊂ 𝒦, then U ⊂ F(O,K). For d ∈ U∩E(O,K) take d′ → d with L(d′) ≠ 0. J_{d′} = ∞ almost everywhere on S(d′). One needs μ(O∩S(d′)) > (1/4)μ(O). This holds for d′ near d if CH(d′) depends lower semicontinuously on d′ (uniform u_f). Include this in (T1). Then U ⊄ F(O,K), a contradiction. The second part: apply (T3) to x_t. ∎

- Continuity of L is **not** a hypothesis of the category part. For (T2′), a sufficient condition is: L∘x is continuous in t, and [Prob] 2.2 holds (each zero is isolated along one coordinate from a countable list).
- Note the difference: Theorem 5 needs the uniformity of u_f. Theorem 2 does not, because the perturbed solution is observed on the seeds of d.

### 5.4 Proposition 4: from the weighted lower bound to class X
The two 2026 preprints exclude Lipschitz extensions. The same bounds exclude more.

> **Proposition 4 (PROVED, given (i)–(iii)).** *Let geodesics ending on CH be labelled by their end point (u,ω) and finitely many momenta. Along each, let P′ = ν(v)a(v), where ν′/ν → κ > 0, ds/dv ≈ ν^{−1}, and a = normalized tidal component in a parallel frame (≈ Ω⁴α times a factor with a positive limit). Assume*
> *(i) a = Σ_{j≤N}A_j(v)f_j(ω) + e, with f_j real analytic and linearly independent on S²;*
> *(ii) for one q: ∫v^qΣ|A_j|²dv = ∞ and ∫∫v^q|e|²dv dω < ∞ for almost every value of the other labels;*
> *(iii) a and a′ are bounded in L² on unit intervals.*
> *Then ℐ = ∞ for almost every such geodesic. So no class-X extension is reached by a positive-measure set of them.*

*Proof.*
1. *Almost every ω.* Let V be the set of c ∈ ℂ^N with ∫v^q|Σc_jA_j|²dv < ∞. V is a linear space, and V ≠ ℂ^N by (ii). If (f_j(ω)) ∈ V on a set of positive measure, a nonzero linear relation Σλ_jf_j = 0 holds there, so everywhere by analyticity. This contradicts (i). By Fubini's theorem ∫v^q|e|²dv < ∞ for almost every ω. So ∫v^q|a|²dv = ∞ for almost every ω.
2. *No cancellation in v.* Suppose ℐ < ∞, that is ∫ν^{−1}|P|²dv < ∞. Put w = P/ν. Then ∫ν|w|²dv < ∞ and w′ = a − (ν′/ν)w. So ‖w‖_{L²(n,n+1)} ≤ Ce^{−κn/3} for large n. By (iii), w″ is bounded in L² on unit intervals (assume (ν′/ν)′ bounded). Interpolation gives ‖w′‖_{L²(n,n+1)} ≤ Ce^{−κn/6}. So a = w′+(ν′/ν)w is exponentially small, and ∫v^q|a|²dv < ∞. This contradicts step 1.
3. Apply [Den] Section 2. ∎

- For Luk–Sbierski: (i), (ii) are the l=2 / l>2 split with weight q, stated on their hypersurface Γ and propagated by their (1.12). (iii) is their Proposition 8.54(1). I did not check term by term that the split, in this form, reaches CH, or the parallel-frame factor. So "Luk–Sbierski's hypotheses imply class-X inextendibility near timelike infinity" is CONDITIONAL on this check.
- For Gurriaran's theorem the split fails as stated: his error near CH has a part of size |u_f|^{−1}v^{−6}, the same power of v as the main term ((9.2.19) there). It gives ℐ = ∞ only on a set of positive measure, unless this part is also shown to have the form (i).
- The rotation gives phases e^{imωv} in A_j. They are allowed.
- Prior claim: Physics Commons 11842, Corollary B1, states all W^{1,s}, s > 1, for Gurriaran's interiors (CLAIMED). I make no priority claim.

### 5.5 Rates: how far is the tail route from its inputs

| tail exponent p | q = 2p−1 | metric rate for Luk–Sbierski, m ≥ p−1 | metric rate for Gurriaran, m > p/2 | available rate |
|---|---|---|---|---|
| 7 (Price) | 13 | 6 | > 3.5 | 2+ε (PREPRINT), 3 (sketch) |
| 6 (expected on D_R) | 11 | 5 | > 3 | not reached, not even by the sketched 3 |
| 4 (Gajic–Kehrberger type) | 7 | 3 | > 2 | **reached by 2+ε** for Gurriaran, up to gauge and number of derivatives |

---

## 6. Answers to tasks 3 to 5

### 6.1 First failing line (task 3)
**Tail route.** In logical order:
> *(F1) For every d in some nonempty open subset of D_R, g − g_{Kerr} = O(v^{−3−δ}) on the horizon, with derivatives.*

This is an upper bound, and it is already OPEN. Next: (F2) the expansion (5.1) with uniform remainder; (F3) L ≢ 0, a quadratic question; (F4) density of L ≠ 0. [Prob] 6.2 named "a continuous late-time tail functional on an open class". This is corrected in two ways: continuity is not necessary, and an upper bound fails first.

**Window route.** K1 is available near Kerr. The first failing line is:
> *(F) For d with K1, two vacuum solutions in the slab N_n that differ by a far pulse of size ε satisfy P^t−P^{t′} = (t−t′)ε(Π+O(εe^{o(v_n)})) up to v = v_n+1 and r → r₋, uniformly in n.*

No part of (F) concerns infinite time for a fixed n.

### 6.2 The two named estimates of [Weak] 3.5 (task 4)
- **(K-a)**: in the translated slab the nonlinear solution exists down to r₋ and equals the linear one up to O(θ_n^{1+b}) in C², with polynomial loss in v_n.
- **(K-b)**: for a suitable pulse, the linearized curvature component quadratic in the ingoing direction is nonzero at r₋ for almost every angle and time.

**Decision.**
- The tail route **bypasses both**. It uses K1–K4 instead. But then it needs (F1)–(F4), which are farther from the literature.
- The window route **needs both**, in the more general form (P). It weakens (K-a): loss e^{o(v_n)} instead of polynomial, and a first-order expansion with quadratic remainder, by (4.1). It extends them from exact Kerr to every d with K1.
- (K-b) is the easier one. For scalar waves the corresponding input is the nontrivial transmission map of Dafermos–Shlapentokh-Rothman. For the Teukolsky equation at fixed real frequency the horizon coefficient is nonzero by uniqueness for the radial ODE. The step from r₊ to r₋ needs a nonzero scattering coefficient in the interior; analyticity in the frequency excludes all but isolated frequencies if it is not identically zero. HEURISTIC.

### 6.3 Beyond neighborhoods of Kerr (task 5)
**Which statement is local?**

| statement | type |
|---|---|
| family 264 Theorem 1.2 | near two-ended Kerr on Σ: a local step |
| Theorem 2 with (P) | for each datum that *finally* settles to Kerr, with no smallness on Σ and no assumption on the number of ends. A local statement near timelike infinity |
| K1 for generic data | **global obstacle**: final state problem |

**Can the argument be localized to late times?** Yes, in this sense (PROVED as logic, (P) assumed):
1. Only d must settle. The perturbed data need not settle.
2. Only the slabs N_n matter. They do not see the strong-field region of d.
3. Openness of "the exterior is finally close to Kerr" is not needed for Theorem 2. It is needed for Theorem 5.
4. For item 3 one can also prove openness in special cases: finite-time Cauchy stability to a late hyperboloidal slice, and then a stability theorem from that slice. Hintz's theorem applies from t̃ = T if the late data are in his class. The decay class at null infinity of a large-data solution must be checked. I did not do this.

**What remains global:**
- **G1.** Generic data with a black hole settle to finitely many *subextremal rotating* Kerr exteriors with a rate v^{−1−δ}. For the density form the following is sufficient: each open set of data that violates the conjecture contains one *bad* datum with K1. This is the weak form S3.1 of [Red] 4.1.
- **G2.** Extremal limits: ν_n is a power of v_n and (P) fails. [Comb] Proposition 8 gives a conditional codimension argument. Limits with a = 0: no Cauchy horizon near timelike infinity in the limit, and the C⁰ theorem does not apply.
- **G3.** The rest of the horizon, u ≥ u_f. The interior theorems stop at u_f ≪ −1. For small two-ended perturbations family 264 claims the whole boundary. For collapse nothing is known in vacuum: breakdown of the null piece, transition to a spacelike piece, and horizons from the center (S2 of [Red]).
- **G4.** Extensions that no positive-measure set of seeds in S(d) reaches belong to S1 or S2.

---

## 7. Deliverables (task 6)

1. **Chain table:** Section 1.
2. **Conditional theorems:** Theorem 2 (category) and Theorem 3 (almost every perturbation) from K1 and (P); Theorem 5 from the tail.
3. **First failing line:** (F) for the window route; (F1) for the tail route.
4. **Single most valuable next theorem:**

> **Late window theorem (target).** *Let d be smooth vacuum data whose development converges to a Kerr exterior, 0<|a|<M, at the rate v^{−1−δ} (Szeftel's or Hintz's conclusion), with no smallness on Σ. Then (P) holds at d.*

Reasons:
- With Proposition 1 and Theorem 2 it gives class-X censorship near timelike infinity for generic data among those that settle, with no tail and no functional.
- It concerns one slab of bounded width in v that converges to a Kerr slab. It is a finite-time problem for each n, with one demand on uniformity: loss e^{o(v_n)}.
- It would make the result independent of family 264's 151-page near-Kerr evolution.
- The simplest first case is d = exact Kerr with a pulse of fixed wavelength: (K-a) of [Weak] with loss e^{o(v_n)}. This is a small-data problem on a stationary region plus the Dafermos–Luk region.

*Second choice, for the tail route:* the expansion (5.1) with p = 4 for data of Gajic–Kehrberger type. The coefficient is then expected to be linear in the data, the available rate 2+ε is sufficient for Gurriaran's theorem, and the quadratic v^{−6} terms are lower order. It is easier than p = 6, but the class of data is special.

**Implication:** the interior item no longer needs a Price law for the nonlinear equations or a continuous tail coefficient. It needs one comparison estimate in a late slab. **Verdict: good for the structure of this item; neutral for the full conjecture**, because G1 to G4 stay open.

## 8. Points for a second reader
1. (P) item 3 asks for a bound for all pairs t, t′. For Theorem 2 the pairs (t,0) are sufficient, because J_d ≤ K at t = 0 on the chosen seeds. Theorem 3 uses all pairs.
2. Theorem 2, step 1: S(d) must be measurable; it is the set of seeds with u bounded by u_f and v → ∞ along ξ_z.
3. Proposition 4: the passage from the double null component to the parallel frame, and the dependence of the split on u.
4. Table 5.5: the relation m ≥ p−1 is read from the weights q₋−2 (metric) and q (curvature) in Luk–Sbierski (4.1)–(4.3), with p = (q+1)/2.
5. Section 4.3: crossing of the pulse with the outgoing radiation of a large datum. I give sizes only.
6. [Rep], file 归约正本, also compares two data that share the region {r ≤ R} and uses far windows and "fast" labels. I read it in part. Overlap with Section 4 is likely; the form (P), Theorem 3, and Proposition 4 were not found there in the parts that I read.

# Continuous relaxations of the censorship properties (2026-12-30)

One author (AI), one session, no second reader. Scripts, data, and logs: `relax/`.
Labels: **PROVED** (argument here, from named inputs, not refereed); **CONDITIONAL** (on a named statement); **NUMERICAL** (double precision, resolutions given); **CITED** (statement read, proof not checked; "(memory)" = not reopened); **CONJECTURE**; **OPEN**.
[Pr] = IDEA_PROBABILITY.md, [LD] = LOCAL_DENSITY.md, [Am] = AMPLITUDE.md, [S2] = SHARP2.md, [NL] = NOLIMIT.md, [GB] = GROWTH_B.md, [EE] = EXIT_ECHO.md, [An] = ANALYTIC.md, [W] = SCC_WEAKFORM.md, [H] = HORIZON_LOSS.md.
B = closed set of bad data, G = its complement, X = separable Fréchet space of data. |A| = Lebesgue measure. δ = (p−p\*)/p\*. γ = 1/λ = 0.37396, λ = 2.6741, echo period Δ = 3.4453.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Threshold coordinate.** With f = M^{1/γ} on the collapse side and f = −(R_max)^{−1/(2γ)} on the dispersal side: f is continuous, f = 0 only at p\*, and c\|p−p\*\| ≤ \|f\| ≤ C\|p−p\*\|. This is sufficient for "isolated on the line" and for P(\|f\|<ε) ≤ Cε. f is not differentiable at p\*, because the periodic part is not constant (numerical). | PROVED from the scaling law with bounded wiggle (3.2) |
| 1.2 | **Correction to the premise.** Bounded wiggle does not give "bi-Lipschitz". One also needs that the periodic part G satisfies 1+G′ ≥ c > 0, which is a statement on derivatives. Shyness and anti-concentration do not need it: only the lower bound c\|p−p\*\| ≤ \|f\| is used. | PROVED (3.2) |
| 1.3 | Four families, δ from 1e−2 to 1e−10: \|f\|/\|δ\| stays between two positive constants on both sides. The quotient of the two constants is 1.4 to 1.6 for the mass on ray V, 1.2 for the plateau mass, and 2.2 to 2.3 for the curvature side. log\|f\| increases with log\|δ\| with slope between 0.34 and 1.90, so f is also bi-Lipschitz within the resolution | NUMERICAL (4) |
| 1.4 | The minimum of 1−2m/r is **not** a relaxation. It jumps at the threshold, from about 0.47 to 0, and it is positive at the bad datum. | PROVED (3.4), values NUMERICAL |
| 1.5 | **Every closed bad set has a relaxation** (its distance function), so existence has no content. On a segment, a Lipschitz relaxation with P(\|f\|<ε) ≤ Cε exists if and only if the bad set in the segment is finite. | PROVED (6.1, 6.2) |
| 1.6 | **Theorem 3. The direction may depend on the datum, without a countable list,** if good data at distance t in this direction have a good neighborhood of radius ct. Then the bad set is shy. | PROVED (6.3); equivalent to a known theorem on directionally porous sets |
| 1.7 | **Theorem 4.** The condition of 1.6 follows if the *fastest* growing perturbation at the bad datum leads, for **one** sign, to states that are good with a fixed margin. The number of growing modes, a classification of the limits, and countability of the limits are not needed. | CONDITIONAL on (i) to (iii) of 6.4 |
| 1.8 | A neutral direction that is not a symmetry is not sufficient. In the generic (quadratic) case it produces an open bad set. | PROVED for one center direction (6.5) |
| 1.9 | "At each depth a fixed fraction θ of the surviving amplitudes fails later" implies measure zero. It needs no rate and no mode. It is also *equivalent* to measure zero. | PROVED (6.6) |
| 1.10 | An open bad set defeats every relaxation. | PROVED (6.7) |
| 1.11 | **Quantitative censorship by energy** is true in the spherical scalar model for *every* datum, also for a hypothetical stable naked solution: the past cone of a first singular point carries at most energy ρ/2 outward after its radius falls below ρ. | PROVED (7.2) |
| 1.12 | Strong censorship near Kerr: the functional needed is the vector (Q_m), m = ±1, ±2, of tail coefficients of the Teukolsky component, at rate u^{−6}. A 2026 preprint proves instability of the Cauchy horizon if this vector is nonzero. So one of the two open lines of [Pr] 6.1 now has a conditional theorem. | CITED; the use here is PROVED as an implication (5) |

1.13 **Plain meaning.** We replaced "naked or not" by a number that measures the distance to nakedness. In the known example the number is the size of the black hole, or the size of the smallest visible structure. The computer confirms that this number changes at a steady rate near the threshold. That makes nakedness an event of probability zero on such families. But the steady rate is a consequence of instability. The number does not create the instability. If a stable naked singularity exists, each such number is zero on a whole region.

 **Implication:** the relaxation is a good measuring device and gives two useful reductions (1.6, 1.7). It does not supply the missing instability. **Verdict: good as a tool, neutral for the conjecture.**

## 2. Prior work

2.1 *Channels:* web search (about 15 queries; one was aimed at Hexagon and Physics Commons, which were not queried directly), Zenodo (3 queries, 1 failed), GitHub repositories (3 queries, no hits), arXiv abstracts and one arXiv full text. The search is short.

| source | content used | relation |
|---|---|---|
| Hod–Piran [gr-qc/9606087](https://arxiv.org/abs/gr-qc/9606087); Gundlach [gr-qc/9604019](https://arxiv.org/abs/gr-qc/9604019) | periodic fine structure of the mass law | input of 3.2 |
| Garfinkle–Duncan [gr-qc/9802061](https://arxiv.org/abs/gr-qc/9802061) | R_max ~ \|δ\|^{−2γ} below threshold, wiggle of period Δ/(2γ) | input of 3.2 |
| Niemeyer–Jedamzik [astro-ph/9709072](https://arxiv.org/abs/astro-ph/9709072) | the mass law as a change of variables for a random amplitude (mass function of primordial black holes) | **same use as 1.1 (anti-concentration)**, older |
| Preiss–Zajíček; statement in [1211.2604](https://arxiv.org/abs/1211.2604), [1210.4715](https://arxiv.org/abs/1210.4715) (search summaries) | Borel σ-directionally porous sets in separable Banach spaces are Aronszajn null, so Haar null | **contains Theorem 3** (Banach case) |
| Gurriaran [2603.17911](https://arxiv.org/abs/2603.17911) (introduction read) | nonlinear instability of the Kerr Cauchy horizon near i⁺ under a tail assumption | Section 5 |
| Gajic–Kehrberger [2511.23242](https://arxiv.org/abs/2511.23242), Luk–Oh [2404.02220](https://arxiv.org/abs/2404.02220) (abstracts), Oh's 2026 survey (Section 3.4 read) | tails on dynamical backgrounds | Section 5 |
| Zheng [2605.16235](https://arxiv.org/abs/2605.16235), abstract | stable naked solutions in a Hölder class | the open-set case, 6.7 |
| Martín-García–Gundlach [gr-qc/0304070](https://arxiv.org/abs/gr-qc/0304070) (search summary) | continuation past the Cauchy horizon depends on a free function | 7.4 |

2.2 I found no "ε" or quantitative formulation of weak censorship, and no use of prevalence or porosity for naked singularities. [S2] 8.6 in this project asks whether N is porous. I claim no novelty.

## 3. Weak censorship: the candidates

### 3.1 Definitions
Double-null labels (y,v) as in [S2]. y = outgoing cone, v = ingoing ray, both equal to the initial radius up to scale.
- M_v = ½·r at the sphere where ray v first has 1−2m/r = 0.
- R_max = maximum over the center of the absolute Ricci scalar, 2(dφ/dτ)².
- V = first singular ray at p\*.

**Proposition 1 [PROVED; input An 2.3].** *For fixed v, M_v is a real-analytic function of the data, in the sense of [An] 2.2 and 2.3, on the open set where ray v meets a marginal sphere with r > 0. Each ray meets at most one marginal sphere. 1/R_max is locally Lipschitz on the open set of dispersing data (on [0,R]).*
*Proof.* r and φ at fixed labels are analytic in the data there. The wave equation for r gives ∂_u∂_vr = −Ω²/(4r) < 0 where ∂_vr = 0. So ∂_vr changes sign once and transversally. The analytic implicit function theorem gives the label u of the crossing, and r there. R_max is a maximum over a compact set of functions that are uniformly Lipschitz in the data, and the maximum is positive for φ ≠ 0. ∎
- So all loss of smoothness of f is at the bad set. On the dispersal side f has kinks, where the maximum changes from one echo to the next.
- The final mass is the limit of M_v for v → ∞. I use M_V (local) and the plateau value M_f (4.1). I do not prove continuity of the limit.
- *Several scales.* If trapped data d_k tend to a bad datum d, then M_v(d_k) → 0, **unless** the future cone of the singular point of d contains a marginal sphere on its closure. Reason: otherwise the limit has a marginal sphere on a regular cone y < V, and d is not in N. So f is continuous at d outside this exceptional case, in which the singular point is marginally hidden.

### 3.2 Candidate (a): the threshold coordinate
**(Sc)** *Near p\*: on one side M = |δ|^γ e^{Ψ₊(log|δ|)+o(1)}, on the other R_max^{−1/2} = |δ|^γ e^{Ψ₋(log|δ|)+o(1)}, Ψ_± bounded.*
Put G_± = Ψ_±/γ, f = M^{1/γ} for δ > 0, f = −R_max^{−1/(2γ)} for δ < 0, f(p\*) = 0. So |f| = |δ|e^{G_±(log|δ|)+o(1)}.

**Theorem 1 [PROVED given (Sc)].** *On a neighborhood I of p\*:*
1. *f is continuous, and c|δ| ≤ |f| ≤ C|δ|. So p\* is isolated in B∩I.*
2. *|{p ∈ I : |f| < ε}| ≤ (2p\*/c)ε. So P(|f| < ε) ≤ C′ε for each law of p with bounded density. The black-hole mass satisfies P(0 < M < m) ≤ C′m^{1/γ}.*
3. *f is differentiable at p\* if and only if G₊ and G₋ have limits at −∞ and these are equal. For periodic G this means: both are constant and equal.*
4. *Let G_± be C¹, and let the o(1) term have a derivative in log|δ| that tends to 0. If 1+G_±′ ≥ c > 0, then f is bi-Lipschitz on I. If 1+G_±′ < 0 somewhere, f is not monotone, and not bi-Lipschitz.*

*Proof.* 1, 2: from the formula. 3: f/δ = e^{G_±+o(1)} must have one limit. 4: df/d|δ| = e^{G+o(1)}(1+G′+o(1)). If 1+G′ < 0 on an interval of a period, f is strictly decreasing and strictly increasing at arbitrarily small δ, so it is not injective on that side. ∎

So the statement in the task, "the derivative oscillates between two positive bounds", needs 4. The scaling law alone does not give it. Parts 1 and 2 are sufficient for all probability statements.

### 3.3 When does (Sc) hold? A hypothesis weaker than a stable manifold
Let ℓ(t) = the length functional (M or R_max^{−1/2}) of x+th, for x bad.

**(Cone)** *There are η, c, C, λ > 0 and a size D_n(t) of the difference of the rescaled states of x+th and x at depth n (scale e^{−n}), with: (α) D_n(t) ≥ ce^{λn}|t| as long as D_0, …, D_n ≤ η; (β) if D_n(t) > η for the first time at n, then x+th is good and ℓ(t) ≥ ce^{−n}.*

**Theorem 2 [PROVED given (Cone)].** *ℓ(t)^λ ≥ c′|t| for small t. So f = ℓ^λ is nondegenerate at x along h, and 1, 2 of Theorem 1 hold with the lower bound.* *Proof.* n ≤ λ^{−1}log(η/(c|t|))+1 by (α). Insert this in (β). ∎
- (α) is a cone condition for one direction. It needs no C¹ manifold, no convergence of the orbit of x, no spectral gap, and no periodicity.
- (β) is not a property near the limit solution. It says that leaving the bad regime leads to a good state at a comparable scale.
- *The upper bound* |f| ≤ C|t| needs D_n ≤ Ce^{λn}|t|, the same rate from above.
- *(Sc) with periodic Ψ* follows if, in addition, the state at depth n of x+th converges to the point σ = te^{λn} of an unstable curve of a periodic solution, uniformly for σ in one fundamental interval, and ℓ is continuous and positive there: then ℓ(t) = e^{−n}(m(σ)+o(1)) with m(e^{λP}σ) = e^{P}m(σ). [PROVED given this convergence.]
- *Status:* (α) along the amplitude is numerical for solutions 1 to 3 ([Am] 5.1, 5.3). (β) is numerical.

### 3.4 Candidates (b), (c), (d)

| functional | continuity | at the bad set | one-sided bounds | verdict |
|---|---|---|---|---|
| **(b)** e = inf of 1−2m/r over the development | upper semicontinuous (infimum of continuous functions) [PROVED]; not continuous | **e > 0 at the bad datum:** 1−2m/r ≥ g_\* on and inside the past cone ([NL] 3.1), and positive outside, unless marginal. {e ≤ 0} is the trapped set | jumps from about 0.47 to 0 (4.2) | not a relaxation. It separates the two good outcomes and does not see B |
| **(c)** 1/u\*, u\* = loss time of null infinity | u\* is lower semicontinuous ([LD] 3) | 1/u\* = 0 exactly on the *good* set, positive on B. The zero sets are in the wrong order | at the threshold 1/u\* is positive at one point only | no information on the distance to B. Its use is the variational criterion of [LD] Theorem 3 |
| **(c′)** V−v_\*, v_\* = first singular ray | defined on the collapse side; monotone on amplitude lines under the ordering [S2] | 0 at the threshold | V−v_\* ~ δ^{(1−κ)γ} = δ^{0.23} ([NL] 2.4). So (V−v_\*)^{1/((1−κ)γ)} is comparable to δ | usable on one side. It is comparable to (a) and not better |
| **(d)** e^{−sup K_c}, K_c = central blueshift | on dispersing data: continuous | 0 at B (this is the extension theorem (X)) | K_c ~ κT and δe^{λT} ~ 1, so it is ~ δ^{κγ} = δ^{0.144} | relaxation on the dispersal side only. **On the collapse side it is 0 on an open set**, since K_c = ∞ inside black holes also |

- The proof that e > 0 at a naked datum: inside the past cone by [NL]; on the cones y < V outside it, by the definition of N. The infimum can be 0 only through the closure at the future cone.
- Common feature: (a), (c′), and (d) are powers of one quantity, the depth T at which the datum leaves the bad regime: e^{−λT}. This is the general form of a relaxation here.

## 4. Numerical test of (a)

### 4.1 Method
`relax/scan.py`, with the reference scheme `refcode/ref.py` (the outgoing constraint is not imposed after the first cone and is used as error monitor). Data on [0,8]. p\* is tuned to the last digit **on each grid**. 1601 rays, 61 values of δ on each side (1e−1 to 1e−11); 3201 rays, 21 values. The rays are clustered at V.
- *Dispersal side:* R_max with a parabola through the largest value.
- *Collapse side:* three successive grids with rays clustered at the event-horizon label, core width down to 1e−12, with a new p\* on each. Then the marginal spheres are found up to v ≈ 2.2 to 8. M_V = value on ray V. M_f = value at the last ray, where r_AH has reached a plateau.

| family | data h = ∂_r(rφ) |
|---|---|
| gauss | p(v/0.5)²exp(−((v−0.8)/0.25)²) |
| compact | p·∂_v(v³e^{−(v/0.6)²}), so rφ → 0 outside |
| many | p·Σ_{k=0}^{8} ±exp(−((v−c_k)/0.18c_k)²), c_k = 2^{1−k}: nine scales, factor 256 |
| mixed | 3.5·(compact profile, p = 1) + p·sin(4v)e^{−v²}: p is **not** an overall amplitude |

### 4.2 Results
Range 1e−10 ≤ |δ| ≤ 1e−2; for "many" 1e−10 to 1e−5 (mass) and 1e−10 to 1e−6 (curvature). "Ratio" = |f|/|δ|. "Half-width" = half of max−min of the fitted periodic part of log(|f|/|δ|) (three harmonics, fixed period Δ/(2γ) = 4.607 in log|δ|). "Local slope" = smallest and largest difference quotient d log|f|/d log|δ| between neighboring points.

| family, p\*, V | functional | ratio, 1601 rays | ratio, 3201 rays | mean slope | half-width | local slope |
|---|---|---|---|---|---|---|
| gauss, 0.493705, 2.154 | R_max | 0.0254 to 0.0595 | 0.0269 to 0.0595 | 0.9999 | 0.401 | 0.37 to 1.96 |
| | M_V | 0.0379 to 0.0557 | 0.0379 to 0.0557 | 1.0019 | 0.170 | 0.79 to 1.28 |
| | M_f | 0.0503 to 0.0608 | 0.0505 to 0.0609 | 1.0007 | 0.078 | 0.86 to 1.13 |
| compact, 4.612793, 2.352 | R_max | 0.0695 to 0.1506 | 0.0701 to 0.1496 | 1.0005 | 0.394 | 0.34 to 1.90 |
| | M_V | 0.1016 to 0.1480 | 0.1075 to 0.1433 | 0.9996 | 0.176 | 0.77 to 1.28 |
| | M_f | 0.1324 to 0.1623 | 0.1336 to 0.1630 | 0.9970 | 0.078 | 0.79 to 1.17 |
| many, 0.889690, 3.323 | R_max on cones y > 1 | 5.65 to 12.39 | 5.66 to 12.39 | 1.0009 | 0.395 | 0.37 to 1.81 |
| | M_V | 8.46 to 12.27 | 10.04 to 10.72 | 1.0025 | 0.178 | 0.78 to 1.28 |
| | M_f | 11.08 to 13.31 | 11.60 to 13.07 | 1.0010 | 0.080 | 0.82 to 1.13 |
| mixed, 0.393184, 2.332 | R_max | 0.0159 to 0.0349 | 0.0159 to 0.0349 | 1.0001 | 0.395 | 0.36 to 1.84 |
| | M_V | 0.0218 to 0.0343 | 0.0218 to 0.0337 | 1.0019 | 0.184 | 0.77 to 1.36 |
| | M_f | 0.0306 to 0.0375 | 0.0309 to 0.0367 | 0.9987 | 0.085 | 0.81 to 1.19 |

(3201 rays: fewer values of δ, so the range of the ratio can be narrower. For many and mixed the step is one decade, which is almost exactly half a period. So only two phases are sampled there.)
- **Agreement of the grids at equal δ,** as a difference of log|f|: R_max ≤ 0.0011 (many, y > 1: 0.005), M_V ≤ 0.0002 (many: 0.0007), M_f ≤ 0.08 (median 0.01 to 0.02). M_f is read at the last ray that the grid resolves, and this ray differs between grids. So the numbers for M_f have an error of a few percent.
- *Constraint error:* at most 7e−6 to 8e−6 on the dispersal side (many: 4e−3, from the smallest pulses).
- **The half-widths agree between the four families** (0.39 to 0.40, 0.17 to 0.18, 0.08). This is the expected universality of the periodic part.
- **Slope.** The derivative of f is (|f|/|δ|)·(local slope). So it has positive bounds at the resolution of 6 points per decade. The condition 1+G′ > 0 of Theorem 1.4 holds with the smallest margin on the curvature side, 0.34. There f has kinks.
- **The minimum of 1−2m/r on dispersing data** tends to 1−0.533 = 0.467 for δ → 0⁻ in all four families (0.5328 to 0.5329 for 2m/r on three families, 0.5321 for "many"). On the collapse side it is 0. This is the jump in 1.4.
- **The size of the good neighborhood is not uniform.** For "many", the early pulses give a central curvature 4.4e5 at y < 0.02, and the outer pulses give a black hole of mass about 0.1 for all δ between 2e−4 and 5e−3. The global R_max sees the threshold only for δ < 2e−9, R_max on y > 1 for δ < 1e−6, and M for δ < 1e−5. So the constants c, C in Theorem 1 hold only near p\*, and the neighborhood depends strongly on the family. A probability estimate that is uniform over data needs more than the local law.


## 5. Strong censorship

### 5.1 Functionals

| functional | continuous on an open set? | zero set and use |
|---|---|---|
| Luk–Oh 𝔏, one per end (charged spherical scalar model) | yes ([Pr] 5, from Luk–Oh II) | {𝔏 = 0} contains the bad set. Response of a distant pulse ≥ c₀ε. The upgrade applies: [Pr] Theorem 5.1 |
| horizon coefficient b ([H]) | b(ν) is meromorphic in the rate. L(d) = c_\*(d)b(h_\*) is a continuous **linear** functional on perturbations of one fixed background | nonzero for almost every perturbation if some mode has b ≠ 0 [PROVED, a proper closed subspace is shy]. There is no nonlinear functional on an open set, because the vertex itself is not stable under perturbation |
| tidal integral cut at proper time s₀, ℐ^{s₀} | yes ([W] Theorem 1) | ℐ^{s₀} is finite for all data, so it does not see the end |
| tidal integral ℐ with target K | lower semicontinuous only | {ℐ > K} is open. Its zeros after inversion, {1/ℐ = 0}, are *good* data. So 1/ℐ is a relaxation of the good property. The useful form is [W]: density of the open sets {ℐ > K}. It gives category, not measure |
| exponent of the blow-up, or of the tail | **no**: it has discrete values and jumps where the leading coefficient vanishes | use the coefficient, not the exponent |

### 5.2 The functional needed near Kerr
Let 𝒦 = vacuum data whose exterior settles to subextremal Kerr, u = retarded or advanced time along the horizon region, ψ = the Teukolsky component of spin +2 as in Gurriaran (his (1.3.3)).

> **(T1)** *𝒦 is open, and for d ∈ 𝒦, ψ = u^{−6}Σ_{|m|≤2}A_m(r)Q_m(d)Y_m e^{imφ₊}+O(u^{−6−δ₀}) near the horizon, with the derivatives and the decay rate u^{−3−δ₀} to Kerr that the interior theorem uses.*
> **(T2)** *The constant in O(·) is locally uniform in d.*
> **(T3)** *For each d with Q_{±1}(d) = Q_{±2}(d) = 0 there is a direction h_n from a countable list with (Q_{±1},Q_{±2})(d+sh_n) ≠ 0 for small s ≠ 0.*

**Lemma 5.1 [PROVED].** *(T1), (T2), and Cauchy stability up to each finite u imply that d ↦ |Q_m(d)| is continuous. With a continuous normalization of φ₊, Q_m is continuous.* *Proof.* u⁶ψ(u;d), projected on the harmonic m, is continuous in d for each u and converges locally uniformly as u → ∞. ∎

**Corollary 5.2 [CONDITIONAL on (T1) to (T3), on free data as in Pr 6.2 line 3, and on the interior theorem of 2603.17911].** *Almost every perturbation of each datum in 𝒦 has a Cauchy horizon near i⁺ across which no Lipschitz extension exists.* If (Q_m) is locally Lipschitz, Theorem 3 below replaces the countable list by one direction per datum with response ≥ c|s|.

### 5.3 What is published
- *Interior, given the tail.* Gurriaran (March 2026) assumes the expansion with exponent 6 on a spacelike surface slightly inside the horizon, and that Q_{±1}, Q_{±2} do not all vanish. He proves curvature blow-up and no C^{0,1}_loc extension near i⁺. General exponents 1 < p < 2q are allowed, where u^{−q} is the rate of approach to Kerr. **This changes [Pr] 6.2, line 4 (V1): it is no longer open near i⁺, in the Lipschitz class, given the tail.** The version with locally square-integrable connection is not covered.
- *Linear exterior.* The tail u^{−7} with coefficients Q_m that are explicit in the data: Ma–Zhang for spin ±2 (|a| ≪ M; for |a| < M with the energy estimate of Shlapentokh-Rothman–Teixeira da Costa), and Millet for the subextremal range (as cited in 2603.17911). Scalar waves: Hintz; Angelopoulos–Aretakis–Gajic. A linear functional that is continuous in a weighted norm is continuous in the data on the *fixed* background.
- *Dynamical exterior.* Luk–Oh and Gajic–Kehrberger prove leading tails for classes of wave equations on dynamical backgrounds, in the second paper settling to Schwarzschild. The rate is one power slower than in the stationary case. For the vacuum equations settling to Kerr, Oh's survey names the extension as "the major next goal".
- *Spherical model.* 𝔏 of Luk–Oh is the only case that I found where the functional is known to be continuous on an open set of large nonlinear data.

**First failing line, precisely:** (T1). The proved decay toward Kerr is slower than needed: with p = 6 the interior theorem needs q > 3. (T2) is a uniformity statement that such a proof would probably give. (T3) is the linear response to a distant pulse. It is not computed, because the rate 6 is produced by the dynamics of the background and not by the linear tail.

## 6. Does relaxation reduce the difficulty?

### 6.1 Existence has no content
d_B(x) = dist(x,B) is 1-Lipschitz with zero set B. In a separable Hilbert space, B is also the zero set of a nonnegative C^∞ function (cover G by countably many balls and add smooth bump functions with small weights). [PROVED] So all content is in the lower bound near B: "nondegenerate".

### 6.2 On a line
B∩line is closed. Let x = 0 ∈ B.

**Proposition 2 [PROVED].**
1. *A continuous f ≥ 0 with {f = 0} = B and f(t) ≥ |t|/2 on a set of positive upper density at 0 exists if and only if G has positive upper density at 0, which is condition (D) of [Pr].*
2. *A **Lipschitz** f with {f = 0} = B and f(t) ≥ c|t| at a sequence t_k → 0 exists if and only if B is porous at 0: G contains intervals of length ≥ c′|t_k| at distance |t_k|.* This implies (D). (D) does not imply it.
3. *Let I be a segment and p uniform on I. A Lipschitz f with {f = 0} = B and P(|f| < ε) ≤ Cε for all small ε exists if and only if B∩I is finite.*

*Proof.* 1. "Only if": f(t) > 0 means t ∈ G. "If": f(t) = |t|min(1, d_B(t)/ρ(|t|)) with ρ increasing, continuous, and so small that {d_B < ρ(|t|)}∩G has density 0 at 0. Such ρ exists, since |{t ∈ G : 2^{−k} ≤ |t| ≤ 2^{1−k}, d_B < s}| → 0 for s → 0 at each k. 2. A Lipschitz function with constant L that is ≥ c|t_k| at t_k is positive on an interval of radius c|t_k|/L. Conversely take f = d_B. For the last sentence, let G near 0 be a union of intervals that fill half of each dyadic block and have length 4^{−k} at distance 2^{−k}. 3. f ≤ Ld_B, so {|f| < ε} contains the ε/L-neighborhood of B. If B∩I has at least N points, this has measure ≥ Nε/L for small ε. So N ≤ C′. The converse is f = d_B. ∎

So "P(|f| < ε) ≤ Cε" is not weaker than the sharp statement "finitely many naked parameters". The weaker rate P ≤ Cε^α allows a Cantor set of dimension ≤ 1−α.

### 6.3 Theorem 3: one direction per datum is sufficient if the good data have a margin
> **Theorem 3 [PROVED; Banach case CITED, Preiss–Zajíček].** *Let X be a separable Fréchet space, B closed. For each x ∈ B let there be a continuous seminorm p, a direction h ∈ X, c > 0, and t_k → 0, all depending on x, with*
>  (6.1) {z : p(z−x−t_kh) < c|t_k|} ⊂ G.
> *Then B is shy.*

*Proof.* Fix one dense sequence h_j in X. Given x, choose j with p(h_j−h) < c/2. If |s−t_k| < c|t_k|/(2(1+p(h_j))), then p(x+sh_j−x−t_kh) < c|t_k|, so x+sh_j ∈ G. So G has positive upper density at x along h_j. This is (D) of [Pr] Theorem 2.1 with the countable list (h_j). ∎

**Corollary.** *Let f be continuous near x ∈ B, with {f = 0} ⊃ B, |f(x+t_kh)| ≥ c|t_k|, and |f(z)−f(z′)| ≤ Lp(z−z′) near x. Then (6.1) holds.*
- *This is the actual gain from relaxation.* [Pr] 2.5 shows that one good line per bad datum is not enough (Nikodym sets), and asks for a countable list. A **Lipschitz** relaxation removes this requirement. Continuity of f, or f known on the line only, does not.
- On amplitude lines s·h the direction is the datum itself. So "countable on each line through 0" says nothing about shyness ([S2] 8.2). "Countable, with margin c|t| in the data space" does.

### 6.4 Theorem 4: the fastest growing perturbation
Let x ∈ B, p a continuous seminorm, S_n = the map from data near x to rescaled states in a Banach space Y at depth n, T_n = its derivative at x, ω_n = sup{|T_nz| : p(z) ≤ 1}.

> **Theorem 4 [PROVED given (i) to (iii)].** *Let there be infinitely many n with ω_n → ∞, h ∈ X with p(h) = 1, κ > 0, and a small η > 0 with a number q > 0, such that for these n:*
> *(i) distortion: |S_n(x+z)−S_n(x)−T_nz| ≤ qη for p(z) ≤ 2η/ω_n;*
> *(ii) h grows at the maximal rate: |T_nh| ≥ κω_n;*
> *(iii) exit with a margin: every datum whose state at depth n is within 2qη of S_n(x)+ηT_nh/ω_n is good.*
> *Then (6.1) holds at x, with t_n = η/ω_n and c = min(q,1). If this is true at each x ∈ B, then B is shy.*

*Proof.* Let p(z′) < ct_n and z = t_nh+z′. Then p(z) ≤ 2η/ω_n, and S_n(x+z) differs from S_n(x)+t_nT_nh by at most qη+|T_nz′| ≤ qη+ω_nct_n ≤ 2qη. Use (iii). ∎

**What is not needed:** a rate for ω_n, convergence of the orbit of x, a finite or countable set of limit solutions, a bound on the number of growing modes, a stable manifold, and a good outcome for both signs. In [Pr] 2.4 a countable family of limits was needed.

**Why the fastest direction.** Other perturbations z′ of size ct_n must stay small when t_nh has reached size η. If they can grow at a rate Λ > λ, the good neighborhood has radius only |t|^{Λ/λ}, and (6.1) fails.

**(ii) is almost free.** *Let X be a Hilbert space, let T_n = T_{n,1}T_1 with T_1 compact, and let ‖T_{n,1}‖ ≤ Cω_n for infinitely many n. Then some h satisfies (ii) for infinitely many n.* [PROVED] *Proof.* Take z_n with p(z_n) = 1, |T_nz_n| ≥ ω_n/2, and a weak limit z along a subsequence. T_1z_n → T_1z strongly. So |T_nz| ≥ ω_n/2−Cω_no(1). Normalize z. ∎ By density h can be taken smooth.

**(i) from domination.** *If one step has the error C|D|², if ‖T_{n,j}‖ω_j ≤ Cω_n, and Σ_{j≤n}ω_j ≤ Cω_n, then (i) holds for small η.* [PROVED] *Proof.* As long as |D_j| ≤ 2ω_jp(z), the error at n is at most ΣC‖T_{n,j}‖ω_j²p(z)² ≤ C′ω_n²p(z)² ≤ C″η². It is ≤ qη for small η, if q does not depend on η or η ≪ q(η). ∎

**Echoing limits.** Let the interior of x converge to an echoing solution Z whose multiplier of largest modulus z₁ is real, simple, and strictly dominant, with z₁ > e^{P} (faster than the shift of u_\*). Let each state on the fast unstable curve of Z on **one** side be trapped. Then (ii) holds, and (iii) holds for each fixed small η by openness of trapping and compactness of one period. The margin q does not go to 0 with η: from size η to size 1 no perturbation grows faster than the dominant one, up to a constant. So the error C″η² in (i) is below qη for small η, and (6.1) follows if (i) holds.
- *Gap:* the flow loses one derivative in the rescaled variable ([EE] 2.4 (a)). So (i) in one fixed norm is not proved here. **CONDITIONAL.**
- *Known solutions [NUMERICAL]:* the largest rates are 2.674, 2.877, 3.093 for solutions 1, 2, 3. All exceed 1. The amplitude has a nonzero component in the fastest mode at every sampled phase, with one sign, and (1+ε)h traps ([Am] 1.7, 1.10). So all hypotheses except (i) have numerical support, also for solutions 2 and 3 with several growing modes.
- If the fastest physical mode has rate ≤ 1, the shift of u_\* is as fast. Then S_n must first be normalized by a choice of u_\* that depends on the datum in a C¹ way.
- *Relation to [GB]:* there, "entropy < growth rate" is sharp for meagerness. No contradiction: with large entropy, leaving one orbit can lead to another bad orbit, and then (iii) is false.

### 6.5 A neutral direction that is not a symmetry
Let the rescaled flow near a bad state have one center direction c, all other directions decaying, reduced flow c′ = g(c), g(0) = g′(0) = 0, and let the line x+th cross c = 0 transversally.

**Proposition 3 [PROVED; input: center manifold with stable foliation].**
1. *g(c) = ac^k+o(c^k), k odd, a > 0: both sides leave.* If leaving leads to good states, 0 is isolated in B on the line. The scale at exit is ℓ ≈ exp(−C|t|^{1−k}). So a relaxation with |f| ≥ c|t| is f = (log 1/ℓ)^{−1/(k−1)}. The black-hole mass would be exponentially small in |t|^{1−k}, not a power.
2. *k even, or k odd with a < 0: an **open** set of data converges to the bad state.*
3. *g ≡ 0: a curve of bad states attracts an open set.*

*Proof.* The scalar equation c′ = ac^k reaches size η after time ≈ |t|^{1−k}/(a(k−1)) on the repelling side, and tends to 0 on the attracting side. In case 2 the attracting side is an open condition on c, and the stable foliation turns it into an open set of data. ∎
- So a neutral direction helps in case 1 only. The generic nonlinear term is k = 2, and it is **harmful**. "No growing mode, one neutral mode" is not a safe case. It must be excluded or its nonlinear coefficient must be computed.
- If another perturbation grows, use that one.

### 6.6 "Exact tuning must fail at infinitely many scales"
On a segment let S_0 ⊃ S_1 ⊃ … be open sets, S_n = the parameters that remain in the bad regime to depth n, and B = ∩S_n.

**Theorem 5 [PROVED].**
1. *If there is θ > 0 such that each component J of each S_n satisfies |J∩B| ≤ (1−θ)|J|, then |B| = 0. (It is sufficient that each J loses the fraction θ at some later depth, which may depend on J.) Conversely, |B| = 0 implies this for every θ < 1.*
2. *If S_n is covered by Ce^{gn} intervals of length Ce^{−λn}, g < λ, then f = e^{−λT}, T = last depth in the bad regime, satisfies |{f < ε}| ≤ C′ε^{1−g/λ}, and B has box dimension ≤ g/λ.*

*Proof.* 1. |B| = Σ_J|J∩B| ≤ (1−θ)|S_n|, and |S_n| → |B|. So |B| ≤ (1−θ)|B|. (On a segment the measures are finite.) Converse: trivial. 2. {f < ε} = {T > λ^{−1}log(1/ε)}. ∎
- Part 1 is the weakest dynamical hypothesis that I found. It uses no rate, no mode, and no limit. But it is equivalent to the conclusion. **It restates the problem.**
- "To stay for n echoes, the datum must be tuned to e^{−λn}" is the hypothesis of part 2 with g = 0. The tuning statement *is* the instability. For an attractor the required tuning is e^{0}: no tuning.

### 6.7 Open bad sets
*If B has interior, every f with {f = 0} = B vanishes on an open set. Every law with full support has P(|f| < ε) ≥ P(B) > 0 for all ε.* [PROVED, trivial] **Confirmed: relaxation, like probability, cannot remove a stable naked solution.**

### 6.8 Order of the hypotheses

| hypothesis at each bad datum | conclusion | new information needed |
|---|---|---|
| dominant growing mode and good exit on one side (Theorem 4) | shy, with margin | instability, exit |
| (Cone) along one direction h, h from a countable list | isolated on lines, shy | instability, exit |
| (Cone) along a direction that depends on x, with a Lipschitz relaxation | shy (Theorem 3) | same, and the upper rate |
| neutral direction, first nonlinear term repelling on both sides | isolated on lines | sign of a nonlinear coefficient |
| fixed loss θ at each depth | null on lines | equivalent to the conclusion |
| none | false in a Hölder class (Zheng) | – |

Each row that is not equivalent to the conclusion contains an instability. The existence of a smooth growing mode can be weakened to "unbounded growth along a sequence of depths". It cannot be removed.

## 7. Relaxing the notion "naked": quantitative censorship

### 7.1 Three quantitative statements
Let O be the first singular point, u\* its retarded time, r_C(u) the area radius of its past cone.
- **(QE), energy.** *The energy that the region inside the past cone of O sends outward after r_C < ρ is at most ω(ρ), ω(ρ) → 0.*
- **(QP), probability.** *For a given nondegenerate law on data, P(curvature > ℓ^{−2} is visible from null infinity near a first concentration) ≤ Cℓ^α.*
- **(QD), determinism.** *In a class of solutions with scale-invariant size below a constant near O, the solution to the future of O is unique, or two continuations differ at null infinity by at most an amount that is small.*

### 7.2 (QE) in the spherical scalar model
**Theorem 6 [PROVED].** *Let O be a first singular point at the center, without trapped or marginal spheres in its past. The energy that crosses the past cone C outward from the time when r_C = ρ until O is at most ρ/2. The mass of the vertex is zero.*
*Proof.* On C, 0 ≤ 2m < r. In the untrapped region ∂_um ≤ 0. So the outward energy after u₁ is m(u₁,V)−lim_{u→u\*}m(u,V) = m(u₁,V) ≤ r_C(u₁)/2, and m ≤ r_C/2 → 0. ∎
- No genericity is used. **It holds for a stable naked solution too.** So (QE) is a notion under which the stable attractor is not fatal.
- *Limit.* Null infinity is still incomplete at O. Energy does not measure the loss of prediction. Field energy with v > V that arrives in the same time interval comes from the data and is not bounded by ρ.
- *Affine length:* the visible singular set of a first singular point is one vertex, with affine length 0, in the maximal development. So this measure is trivially zero, and it says nothing about continuations.
- *Curvature strength:* the visible curvature is unbounded at O for every bad datum. This measure is as strict as the binary notion.

### 7.3 (QP)
Under Theorem 1 on both sides, visible curvature > ℓ^{−2} needs |δ| ≤ Cℓ^{1/γ}. So **P ≤ Cℓ^{1/γ} = Cℓ^{2.67}** on each family of Section 4 near its threshold [CONDITIONAL on (Sc); constants NUMERICAL].
- ℓ → 0 gives P(B) = 0. So (QP) is *stronger* than the measure form of censorship, and an open bad set refutes it.
- (QP) for one fixed ℓ, "P(visible curvature > ℓ^{−2}) ≤ ε₀", is compatible with an attractor of small basin. It can be proved for laws concentrated near a set of good data, by Cauchy stability and stability of Minkowski space. In this form it is true and has little content.

### 7.4 (QD)
This is the relaxed notion with the most physical content. It asks if the vertex emits anything arbitrary. CITED: for the echoing solution the continuation past the Cauchy horizon depends on a free function. That function is data that come out of O. By Theorem 6 no energy is stored at O. I do not know if the condition m ≥ 0 with a regular center after O, or a small scale-invariant norm, selects one continuation. **OPEN.** *Conjecture:* if the scale-invariant data on the future cone of O are small (for solution 1 the mean of μ/(1−μ) there is 1.5e−6, [Am] 4.3.2), there is a unique continuation in a class with small critical norm. This would be a well-posedness theorem at critical regularity, and it does not need genericity.

### 7.5 In vacuum without symmetry
The steps of Theorem 6 fail in this order.
1. **"m ≤ r/2 on sections of the past cone":** no theorem bounds a quasi-local energy of a section of ∂P (P = visible terminal past set) by its area radius from the absence of trapped surfaces. In spherical symmetry this is an identity.
2. "Area radius → 0 at the end of P": not known without a bound on the rescaled geometry.
3. Monotonicity of a quasi-local energy on the past cone.

So quantitative censorship by energy is a meaningful, weaker conjecture:
> **(QE-vac) [CONJECTURE].** *For smooth asymptotically flat vacuum data and a visible terminal past set P there are sections S_j of ∂P that go to its end with area radius r_j → 0 and Hawking energy ≤ Cr_j.*

It is independent of generic instability. It is not proved, and it needs a scale-invariant bound that is also missing in [LD] 1.2 and [Pr] 6.3 line 1. It is a statement on *all* data, so perturbation arguments do not enter. It would not imply weak censorship.

## 8. Verdict

8.1 **Is the continuous relaxation a new route?** For the core question, no. It restates the difficulty in a precise form: the lower bound |f| ≥ c|t| at a bad datum is the instability of that datum (6.6, 6.8).

8.2 **What it adds:**
1. A proof that a bounded wiggle is sufficient for probability statements, and that differentiability is not needed (Theorem 1).
2. Removal of the countable list and of the countable family of limits (Theorems 3 and 4). The price is a margin in the data space: the direction must be the fastest one.
3. Exclusion of "neutral" as a safe case (Proposition 3).
4. A true quantitative statement, (QE), that a stable naked solution does not refute.
5. For strong censorship, the exact list (T1) to (T3).

8.3 **First unproved lines.**
- *Weak censorship:* "at every smooth bad datum some perturbation grows without bound along the rescaled flow, and the fastest one leaves, for one sign, to a trapped state." For a datum with a known echoing limit the first unproved line is the distortion bound (i) of Theorem 4 with the loss of one derivative.
- *Strong censorship near Kerr:* (T1).
- *Quantitative censorship in vacuum:* step 1 of 7.5.

8.4 **Next steps, best first.**
1. Prove (i) of Theorem 4 for echoing limits with the cone argument of [EE] 2.4 and [GB] 3. This would give "shy" where the project now has "meager", for each naked echoing solution with a dominant mode, without counting its modes.
2. (QD) for the exterior of solution 1: uniqueness of the continuation in a small critical norm.

## 9. Not checked
1. No second reader. Check first: Theorem 4 with a margin q(η) that depends on η, then the exceptional case in 3.1.
2. Preiss–Zajíček and the center manifold theorem for this quasilinear flow are cited, not verified. Proposition 3 is a statement on the reduced model.
3. The preprint 2603.17911 was read in its introduction only.
4. The numerical errors are estimated from two grids. There are no error bounds.
5. (Sc) is proved in no paper that I read. A computer-assisted claim for one Gaussian family is listed in [Am] 2.

## 10. Files (`relax/`)
`scan.py` (4.1; `run.sh` starts it, results `scan_<family>_<rays>.jsonl`, one line per point, finished points are skipped), `late.py` (family many, y > 1; `late_many_<rays>.jsonl`), `fit.py` (table 4.2; `fit.json`, `fit.log`), `run1.log`, `run2.log`.

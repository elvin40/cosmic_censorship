# Search for monotone quantities of the rescaled collapse: a no-go theorem, and what remains (2026-12-30)

One author (AI), one session, no second reader. Scripts, logs, and data: `lyapunov/`.
Levels: **PROVED** (argument here, from the named inputs; not refereed); **OUTLINE** (steps given, routine parts not written); **CONDITIONAL**; **EXACT** (computer algebra); **NUMERICAL** (double precision, no error bounds); **CONJECTURE**; **OPEN**.
[EE] = EXIT_ECHO.md, [GA] = GROWTH_A.md, [Dr] = DRIFT.md, [Lim] = LIMITS.md, [Cou] = COUNTING.md, [Uni] = UNIFORM.md, [Ctr] = CENTER.md.

Notation of [Dr]: Ric = 2dφdφ, O = first singular central point, C = its past cone, t = −log r_C, σ = log(r/r_C), x = r/r_C, θ = r∂_rφ, a = μ/(1−μ), ζ = −r∂_uφ/ν, γ = ∫a_Cdt, b = t−γ. *State* = the profile of h = ∂_r(rφ) on x ∈ [0,1], modulo constants and sign. It determines θ, μ, ζ, the lapse ratios, and the future. For a self-similar or echoing solution e = ⟨a_C⟩/(1−⟨a_C⟩). C^ρ = Hölder space of order ρ of the state on the closed interval [0,1].

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** Let ρ < 1/2. A functional of the state that is continuous in C^ρ and nondecreasing along all orbits of smooth data toward a first singular point is **constant** on an explicit family of solutions that are not self-similar and not echoing. So no strict Lyapunov function of this regularity exists. | PROVED, given [GA] Theorem 5 / [EE] Addendum |
| 0.2 | **Theorem 2.** The same for every finite order: for each m, no functional that is continuous in C^m is a strict Lyapunov function on all smooth orbits. | OUTLINE (inputs: [Cou] 4.1, [EE] Lemma 2.1, selection argument in several parameters) |
| 0.3 | **Theorem 3.** On weak rough interiors, a monotone functional that is continuous for local uniform convergence in the open cone is constant. | PROVED, given [Uni] 2.3 |
| 0.4 | The whole requested dictionary, and all entropy-type features of Section 4 except the Fisher information, are continuous in C⁰ at the cone. So Theorem 1 excludes each of them, and each nonlinear function of them, at once. | PROVED (from 0.1) |
| 0.5 | Independent linear-programming search: on 99 collapsing orbits alone, fitted candidates survive. Nine loops of Theorem 1 remove all of them, and a positive control stays. The loops are seen directly in the evolution code. | NUMERICAL |
| 0.6 | **A positive result near K = 1/3.** An explicit second-order functional 𝓛 is strictly monotone for the linearized flow: d𝓛/ds ≤ −𝓛. | PROVED, identity also EXACT (Section 5) |
| 0.7 | **A Lyapunov function that has no physical meaning exists on the set of eternal limits**, with K = 1/3 as its minimum. It comes from Conley's theorem and is not explicit. | PROVED under a compactness hypothesis (5.3) |
| 0.8 | **Setting B is completely classified.** For the null generator equations with a free Weyl source, the monotone C¹ functions of (blueshift, expansion, shear, torsion, conjugate expansion) are exactly Φ(𝔅,R), nondecreasing in each argument, with 𝔅 = log(dr/ds) and R = log(r/s). No third one exists. | PROVED (Section 6) |
| 0.9 | So no scale-invariant pointwise function on a generator is monotone. | PROVED (6.3) |

**Plain meaning.** We asked whether some formula, with or without a physical meaning, always increases while a wave collapses. For formulas that read the field and finitely many of its derivatives, the answer is no in the round model. The reason is a family of solutions that start almost at one steady collapse, leave it, and return to it. A quantity that always increases cannot return to its old value. A formula can only work if it reads the smoothness of the wave at the light cone to unlimited order, or if it looks only at the possible final states.

**Implication:** the missing step "limits are self-similar or echoing" cannot come from an entropy-type formula of finite order that is monotone for all data. **Verdict: bad for the direct search. Good because the negative result is a theorem and tells where to look.**

## 1. Prior work

Short search (4 web queries; search extracts only, papers not read here).
- Computer search for Lyapunov functionals: Goulart–Chernyshenko 2012 for fluids (cited in the next item); [2201.00362](https://arxiv.org/abs/2201.00362) (functional inequalities to polynomial inequalities and semidefinite programs); [1607.04210](https://arxiv.org/abs/1607.04210) (quadratic integral inequalities); [1403.6882](https://arxiv.org/abs/1403.6882), [1703.06371](https://arxiv.org/abs/1703.06371) (linear equations).
- A Lyapunov functional in similarity variables exists for the semilinear wave equation up to the conformal power (Antonini–Merle, used by Merle–Zaag; see [1002.2328](https://arxiv.org/abs/1002.2328)).
- Dynamical-systems picture of critical collapse: review [gr-qc/0210101](https://arxiv.org/abs/gr-qc/0210101); [gr-qc/0112008](https://arxiv.org/abs/gr-qc/0112008) reports behavior like a heteroclinic loop bifurcation in the sigma model when the coupling changes. This is a different loop from the one in Section 2.
- I found no Lyapunov functional for the rescaled Einstein–scalar flow and no statement like Theorem 1. The search is too short for a novelty claim, and I claim none.
- In this project: IDEA_TOPOLOGY.md Section 4 (no strict function on a class with an echoing solution, if equality means exactly self-similar); [Ctr] Proposition 4 (equality cases must contain Kasner). Theorem 1 is stronger in the round model: echoing solutions are allowed as equality cases, and the statement still fails.

## 2. The no-go theorems (setting A)

2.1 **Definition.** An *admissible orbit* is the state of a smooth solution about its first singular central point O, as a function of t. (No trapped sphere lies in v ≤ V; bounded rescaled orbit.) L is *monotone* if t ↦ L(state(t)) is nondecreasing on every admissible orbit. L is *strict* if in addition L is constant on an orbit only when the orbit is self-similar or echoing.

2.2 **Lemma 1 (every change is invisible in the past) [PROVED].** *Let B be a smooth self-similar interior, a_C = K, κ = K/(1−K), ρ < κ. Let S be a smooth state that is C^k-close to B (k ≥ 3), equal to B near the center in physical radius, and let S be admissible with singular point O′. Then S has a backward extension S_{−s}, s ≥ 0, that is admissible, and S_{−s} → B in C^ρ, at the rate e^{−δs} with*
 (2.1) δ = min(K−ρ(1−K), 1−K), up to an arbitrarily small loss.

*Proof.*
1. *Construction.* Let S = B for v ≤ v₁ on the cone u = 0. In the past u ≤ 0 put the solution equal to B for v ≤ v₁. For v ≥ v₁ solve backward from the ray v = v₁ and the cone u = 0. This is a characteristic problem that does not touch the center. The two parts match smoothly, because S = B in a neighborhood of v₁. On a bounded interval of u the solution exists by stability, since S is close to B.
2. *Collar.* Let V′ be the label of O′. The rays v₁ ≤ v ≤ V′ satisfy, by [Dr] (2.1) to (2.3), D log|σ| = 1−a+o(1). So at the time −s they lie in |σ| ≤ Ce^{−(1−K)s+o(s)}. Outside this collar the solution is B. The label V′ and the label V of B are both in this collar. So r_{C′}/r_C → 1 at the same rate, and the change of normalization tends to 0.
3. *Order 0.* ζ and a at C differ from their values on the ray v₁ by O(collar width), because ζ_σ = −aζ−θ and a_σ = (1+a)(θ²−a). Along a ray Dθ = W(aθ+ζ). Backward in time a difference in θ is multiplied by e^{−∫a} = e^{−Ks+o(s)}. The source is O(collar width).
4. *Order j.* By [Lim] (3.1), ∂_σ^jθ has the forward factor exp∫((j+1)a−j), so the backward factor exp(−(K−j(1−K))s), plus sources of lower order. So the difference in C^j decays for j < κ, and it grows at most at the rate j(1−K)−K for j > κ. Interpolation between the integers next to ρ gives (2.1).
5. *Admissible.* Backward from an untrapped cone ∂_vr stays positive ([Lim] 2.4). The center is regular up to O′. The first cone of the extension is a smooth datum; continue it outside V′ arbitrarily. ∎
- For echoing B, use ⟨a_C⟩ and e in place of K and κ, and compare with B at the matching phase.
- *Topology.* Away from C the convergence is trivial: at fixed x < 1 the state is that of B for large s, up to the normalization. So values and derivatives at the center are covered too.
- **Meaning.** Information about the late behavior sits at the cone, at relative distance e^{−(1−K)s}, with small size. A norm of order below κ does not see it.

2.3 **Theorem 1 [PROVED; input [GA] Theorem 5, that is [EE] Addendum and [GA] Proposition 1].** *Let B be the state K = 1/3 (κ = 1/2) and ρ < 1/2. Let S be a smooth state, sufficiently C^k-close to B, equal to B near the center. If L is monotone and continuous in C^ρ, then L = L(B) on the whole orbit through S, past and future.*

*Proof.* For small perturbations S has a singular point O′, and its orbit tends to B in C^k (Addendum: K = 1/3 has no growing mode except the shift of O). So L ≤ L(B) on the orbit. By Lemma 1 the past limit is also B. So L ≥ L(B). ∎

*Corollary [PROVED].* No L that is continuous in C^ρ, ρ < 1/2, is strict. *Proof.* Let S ≠ B. If the orbit were self-similar or echoing, then, since it tends to B, it would be equal to B. ∎

2.4 **Theorem 2 [OUTLINE].** *Let B be any smooth self-similar interior, ρ < κ(B). There are smooth orbits, different from B, with past limit B in C^ρ and future limit B in C^k, k > κ+2. So for every m there is no strict L that is continuous in C^m.*
1. *Finitely many conditions.* By [EE] Lemma 2.1 the growing modes span a finite-dimensional space E_u. The selection argument (INTERIOR_PROOF_V2.md 5.3, 5.4; Brouwer) gives an orbit that converges to B for each small decaying part, if E_u can be reached by changes that vanish near the center.
2. *They reach E_u.* Suppose a functional ℓ ≠ 0 in E_u\* vanishes on all changes ψ that vanish near the center. Let S_T be the linear flow and ℓ_T = ℓ∘S_T^{−1} on E_u\*. Then ℓ_T(S_Tψ) = 0. The states S_Tψ are *all* smooth states: prescribe the central field equal to 0 on [0,δ] and matching at T, and solve the linear equation away from the center. So ℓ_T = 0 and ℓ = 0.
3. *All orders.* A smooth self-similar interior with κ in (n,n+1) exists for every n ≥ 1 ([Cou] 4.1). Take n > m. ∎
- *Not written:* the abstract hypotheses of the selection argument for dim E_u > 1, and the linear central problem in step 2.
- *Echoing case, CONDITIONAL on existence with the computed spectrum:* the naked solutions 1, 2, 3 have e = 0.63, 1.95, 3.30. The same argument gives loops at solution 3 that are invisible in C^ρ, ρ < 3.30. Orbits that converge to a naked solution in C^k across C have locally the same exterior. **So restriction to naked data does not save functionals of order ≤ 3.** It could save functionals of higher order, if e is bounded on naked solutions. Open.

2.5 **Theorem 3 [PROVED, given [Uni] 2.3].** *Let 𝒴 be the set of weak interiors with central function εf, f bounded in C² by a fixed constant, with ∫f² ≥ c₀ on windows of length T₀. Let L be monotone on 𝒴 and continuous for local uniform convergence of bounded states on 0 ≤ x < 1. Then L is constant on 𝒴.*
*Proof.* The state at time t depends only on f on [t,∞), with exponentially small weight for the far future, and the evolution is the translation of f. Take f₁, f₂ in 𝒴. Let f be periodic, equal to f₁ on [0,T], then a short transition, then f₂ on an interval of length T. L is constant on the periodic orbit. Let T → ∞: L(f₁) = L(f₂). ∎
- These interiors are rough at C. The theorem says that the rescaled flow is a full shift there, so every state returns near every other state.

2.6 **Relation to Conley's theorem.** Conley's function is strict only off the chain-recurrent set. Theorem 1 says that in C^ρ, ρ < 1/2, this set contains open families of nonrepeating orbits through K = 1/3. Theorem 3 says that for weak rough interiors it is everything.

2.7 **What the theorems do not exclude.**

| class | why it is not excluded |
|---|---|
| history quantities such as γ = ∫a_Cdt, the lag D, 𝔅 | they are not functions of the state. A Lyapunov function plus κt+γ can only give bounds for averages |
| functionals of all orders at once, e.g. a radius of analyticity or a Gevrey norm at C | not continuous in any C^m |
| functionals that are not continuous (e.g. the first order j at which a jet at C is large) | – |
| functionals that use data outside C | Lemma 1 does not control them |
| functionals that are monotone only on *eternal* orbits with bounds in every C^m | the loops are not in this set: their jets of order > κ are unbounded in the past. See 5.3 |

2.8 **Consequence for an explicit m₀ in [GA] Theorem 2 [CONDITIONAL on smooth solutions that shadow a rough self-similar interior for arbitrarily long time; NUMERICAL in [Lim] 1.6].** Suppose dL/dt + a_C ≥ m on all smooth orbits, L continuous in C^ρ. Along a long shadow of the rough state with parameter K, κ(K) > ρ, L is nearly constant. So m ≤ K, and m ≤ ρ/(1+ρ). In particular functionals of the C⁰ dictionary give no positive m. A proof with m close to 1/3 needs order at least 1/2.

## 3. Computer search in setting A [NUMERICAL]

3.1 **Data** (`gen.py`, `data.py`, `run.py`). Evolution with `refcode/ref.py`, 2401 rays clustered at V and, for many-scale data, at the center. V is located to a relative width of 10⁻⁸ to 10⁻¹¹; orbits are cut when this error becomes visible. Checks: θ_C′ = a_Cθ_C+ζ_C holds to 10⁻³ per step or better; θ_C → √3 at K = 1/3.

| family | orbits | content |
|---|---|---|
| collapsing | 45 (41 used) | 1 to 6 random packets, 1.02 to 10 times threshold |
| near threshold | 28 (13 used, the others fail the constraint test) | relative distance 10⁻² to 10⁻⁹: approach to echoing solution 1, then departure |
| many scales | 45 | one to three subcritical cores at radii 10⁻⁵ to 10⁻¹ plus an outer collapsing pulse |
| loops | 9 | K = 1/3 plus a bump at relative distance d = 10⁻² to 10⁻⁵ from C of height ±0.8 or ±1.6 times d^{1/2} |
| periodic | 9 | echoing solutions 1, 2, 3, (2,1) to (6,1), (3,2), over one period |
| not used | – | K₁, K₂, K₃: the available solver converged to wrong states in this session. Data that disperse have no singular point |

3.2 **Dictionary** (382 features). ∫₀¹μ^iθ^jζ^k x^p(1−x)^q dx/x with j+k even, 0 < 2i+j+k ≤ 6, p in {0,1,2,4}, q in {0,1,2}; the values μ^iθ^jζ^k at C; log(1−μ_C); ∫a dx/x (log lapse ratio); (∂_xh)² and its square at the center; ∫θ²(1+a)dx/x. Odd degrees are not needed, because of the symmetry φ → −φ. The Hawking mass ratio at C is included. 𝔅, the integrated blueshift, and the balance terms of [Ctr] are history quantities; ∫a_Cdt is used as the positive control.

3.3 **Linear program** (`search2.py`). Increments ΔF over a time of about 0.6, features scaled by their 5–95 % range; 329 of 426 features (this dictionary plus Section 4) have a noise level below 2·10⁻³ and are used. Find c with Σ|c_i| = 1 and the largest γ such that c·ΔF ≥ γq − η on all increments, q = mean of |ΔF_i|, η = allowed error. A strict Lyapunov function in the span gives a γ > 0 that stays when η → 0.

| dictionary (features) | train half | all 99 collapsing orbits | + 9 loops, η = 10⁻³ | + loops, 10⁻⁴ | + loops, 10⁻⁵ |
|---|---|---|---|---|---|
| **positive control:** degree 2 plus ∫a_Cdt | – | – | **0.095** | **0.094** | **0.094** |
| degree ≤ 2 (30) | 0.002 | 0.0000 | 0.0012 | 0.0001 | 0.0000 |
| degree ≤ 4 (122) | 0.042 | **0.018** | 0.0053 | 0.0006 | 0.0001 |
| degree ≤ 6 (291) | 0.058 | **0.029** | 0.0062 | 0.0008 | 0.0001 |
| entropy features of Section 4 (38) | 0.002 | 0.0005 | 0.0009 | 0.0001 | 0.0000 |
| entropy plus degree 2 (68) | 0.088 | **0.018** | 0.0033 | 0.0004 | 0.0000 |

 (Columns 2 and 3: η = 10⁻⁵.)
- **On collapsing data alone, candidates exist**, also with cores at scale ratios down to 10⁻⁵ and with near-threshold data. They fit all 99 orbits with a clear margin. Trained on half of the data, they fail on few held-out orbits (3 to 5 of 48 for degree 4, 6, and entropy plus degree 2, η = 10⁻⁵ or 10⁻⁴), there with up to 27 % of the variation in the wrong direction.
- **The nine loops remove all of them.** γ then falls in proportion to η, so it is only the allowed error. On the loops the candidates move 47 % to 51 % of the variation in the wrong direction. The control keeps its γ.
- *Lesson.* Random and many-scale data were not sufficient as a test. The decisive test data are a small, narrow change next to the past cone of the *attracting* state.
- Constancy on the nine echoing solutions lowers γ further.
- *Correction made during the work:* a first version scaled the features by the standard deviation. Outliers dominated it, and the loops had almost no weight. Its results are discarded.

3.4 **The loops, seen directly** (`loop.py`). Distance = sup|θ−θ_B| on the cone.

| d (height factor) | start | largest | end | change of the features from start to end, relative to their excursion: median, 95 % |
|---|---|---|---|---|
| 10⁻² (0.8) | 0.063 | 0.188 | 0.0001 | 0.009, 0.022 |
| 10⁻³ (0.8) | 0.023 | 0.177 | 0.0001 | 0.013, 0.020 |
| 10⁻⁴ (0.8) | 0.0078 | 0.176 | 0.0001 | 0.013, 0.021 |
| 10⁻⁵ (0.8) | 0.0025 | 0.176 | 0.0002 | 0.010, 0.016 |
| 10⁻⁵ (1.6) | 0.0048 | 0.370 | 0.0006 | 0.003, 0.007 |

- The start distance falls like d^{1/2}, and the largest distance does not fall. This is Lemma 1 with K = 1/3, ρ = 0.
- On every loop each entropy-type feature of Section 4 returns to its start value within 0.2 % to 7 % of its excursion (`single.log`). For the Fisher information this holds only at the resolution of the grid in log x (0.017), which does not resolve the first, narrow bump.
- log(1−μ_C) goes −0.2877 → −0.318 → −0.249 → −0.2877.
- **This is an exact recipe for an adversarial datum:** given a proposed functional of order ρ < 1/2, use this family with d → 0. No optimization is necessary.

## 4. Entropy-type quantities (request of the project owner)

4.1 *What ENTROPY.md closed.* It refuted "second law implies censorship". Reasons: a classical wave has no matter entropy; the area law needs predictability; at the threshold the black hole entropy tends to 0; state functions that respect time reversal and never decrease are constant. Its survivor is a lower bound for the variance of ζ, a property and not a monotonicity. The test here is different: Shannon-type functionals of the *profile*, without a thermodynamic meaning.

4.2 **Features** (`ent.py`, 44 features). Densities in s = log x on the window 2⁻¹² ≤ x ≤ 1: p_m ~ dm/ds ~ (1−μ)θ²x, and p_θ ~ θ². For each: Shannon entropy; Rényi entropies of order 2 and 1/2; entropy of the shares in dyadic bands and the first eight shares; Fisher information; relative entropy to dx; relative entropy (both directions) and Jensen–Shannon distance to the state K = 1/3; relative entropy and Jensen–Shannon distance to echoing solution 1 at the best phase; both relative entropies and the Jensen–Shannon distance between the cones at t and t−1. *Relative entropy to the uniform law in log-scale* is log(window length) minus the Shannon entropy, so it is no separate feature.

4.3 **Theorem 1 applies to all of them [PROVED].** Except for the Fisher information they are continuous in C⁰ at B, on the fixed window (θ_B vanishes only at the center, and log(1/θ²) is integrable there). Continuity at B is all that the proof uses. The divergence between successive cones is also a function of the state at t−1, because the flow is deterministic and continuous. So no function of these quantities is strict. *Exception:* the Fisher information contains (∂_sθ)² in L², which is exactly the order 1/2 = κ. Theorem 1 does not decide it. Theorem 2 does (order 1), and as a single quantity it is refuted by the table below.

4.4 **Tests** (`single.py`; linear programs in 3.3). For each orbit: the smaller of the shares "up" and "down" of the total variation above the noise; 0 means monotone, 0.5 means no direction. Median, max over orbits.

| feature (p_θ; p_m is similar) | collapsing | near threshold | many scales | loops: min | net direction on 97 orbits |
|---|---|---|---|---|---|
| Shannon | 0.13, 0.49 | 0.08, 0.48 | 0.21, 0.45 | 0.50 | 18 up, 79 down |
| Rényi 2 | 0.13, 0.46 | 0.05, 0.34 | 0.09, 0.48 | 0.49 | 12, 85 |
| Rényi 1/2 | 0.15, 0.46 | 0.15, 0.40 | 0.26, 0.50 | 0.50 | 24, 73 |
| entropy of dyadic shares | 0.17, 0.50 | 0.11, 0.42 | 0.28, 0.49 | 0.50 | 24, 73 |
| Fisher information | 0.05, 0.49 | 0.27, 0.41 | 0.00, 0.45 | 0.49 | 88, 9 |
| KL(p, K = 1/3) | **0.00**, 0.41 | **0.00**, 0.31 | **0.00**, 0.37 | 0.50 | **0 up, 97 down** |
| Jensen–Shannon to K = 1/3 | 0.00, 0.40 | 0.00, 0.30 | 0.00, 0.37 | 0.50 | 0, 97 |
| KL to echoing solution 1, best phase | 0.12, 0.49 | 0.06, 0.26 | 0.17, 0.45 | 0.50 | 81, 16 |
| KL(p_t, p_{t−1}) | 0.00, 0.49 | 0.14, 0.46 | 0.00, 0.45 | 0.50 | 2, 95 |

- *On echoing solutions* none is constant, except the distances to solution 1 on solution 1 itself (0 by definition). Example: the Shannon entropy of p_θ varies by 0.55 of its 5–95 % range over one period of solution 1. The distance to solution 1 falls during the approach and rises during the departure, so it has no single direction.
- **Best feature: the relative entropy to K = 1/3.** It is monotone at this resolution on at least half of the orbits, and it fell in total on all of them. The second fact says only that all sampled data end at K = 1/3 (STABLE_NAKED.md 4.1). It is not monotone in general: up to 41 % wrong direction on collapsing data, and it rises on each loop.
- The shares of the bands 2 to 7 have a very small range on collapsing data, so their excursions on echoing solutions are large in these units.

4.5 **Setting B.** Density along a generator: d𝔅 = (q/y)dτ (Section 6), the squared shear per unit log-scale. The shear profile is free on a cone. In `bent.py` the entropy of this density on a sliding window rises by 1.71 and falls by 1.22 in one example, and rises by 1.28 and falls by 4.47 for the pulses in the other order. By the periodic-sequence argument of 2.5, a continuous window functional that is monotone for all shear profiles on the class with free profiles is constant [PROVED for profiles prescribed on the whole line]. Over directions: for cuts that the homothety maps to each other, the entropy of the angular distribution of the squared shear is constant on Kasner [PROVED, invariance]. It is therefore not strict ([Ctr] Proposition 4).

**Implication:** entropy and relative entropy do not give the missing monotone quantity. Relative entropy to the final state is a useful *measure of distance*, not a Lyapunov function. **Verdict: bad for the proof, neutral for numerics.**

## 5. What does exist

5.1 **An explicit local Lyapunov function at K = 1/3 [PROVED, linearized flow].** Use [GA] 6.2: 𝒰 = gauge-invariant curvature perturbation of the slices φ = const, τ = −η > 0, past cone R = τ, 𝒰_ττ+𝒰_τ/τ = Δ𝒰. Put s = −log τ and
 (5.1) 𝓛 = τ³∫_{R<τ}(𝒰_τ²+|∇𝒰|²)R²dR.
Then
 (5.2) **d𝓛/ds = −𝓛 − 2τ³∫𝒰_R²R²dR − τ⁴[(𝒰_τ+𝒰_R)²R²]_{R=τ} ≤ −𝓛.**
*Proof.* Multiply the equation by 𝒰_τ and integrate over R < τ. The boundary terms form the square of the outgoing derivative. The term 𝒰_τ/τ gives 2τ³∫𝒰_τ²R²dR. ∎ `lin13.py` confirms (5.2) as a polynomial identity on the span of the first four modes [EXACT]. Equality 𝓛 = 0 only for 𝒰 = 0, that is the background and the shift of O.
- 𝓛 contains third derivatives of the metric potential, so it has order above κ = 1/2. This agrees with Theorem 1: along the loops 𝓛 is unbounded in the past.
- It is the energy of the linear field, weighted by the scale. The weight τ³ makes the self-similar growth term smaller than the loss of volume.
5.2 *Nonlinear.* In the basin of K = 1/3 (open, [GA] Theorem 5), ∫_t^∞dist(state,B)²dt′ in C^k is strictly decreasing [PROVED, trivial]. It uses the future, so it gives no new information. An explicit nonlinear 𝓛 is OPEN.

5.3 **Proposition 4 (eternal limits) [PROVED under the compactness hypothesis].** *Let 𝒜 be a set of eternal states, invariant under the flow, compact in C^k modulo constants, k ≥ 3, with K = 1/3 =: B in 𝒜. Then (i) no other orbit in 𝒜 has B in its past limit set; (ii) there is a continuous function ℓ: 𝒜 → [0,1], zero exactly on {±B}, equal to 1 exactly on the set 𝒜\* of states whose orbit does not tend to ±B, and strictly decreasing on all other orbits.*
*Proof.* (i) If S_{−s_n} → B in C^k, then dist(S_0) ≤ Ce^{−νs_n}dist(S_{−s_n}) → 0 for large n, by stability in C^k ([EE] Addendum; on an eternal bounded orbit the shift mode is zero, because O is fixed). (ii) {±B} is an attractor in the compact set 𝒜. This is Conley's function for an attractor and its dual repeller. ∎
- *When is the hypothesis true?* [Lim] Theorem 1 gives universal bounds of every order in a collar if a_C has a uniform gap (H2, H3). Bounds at the center are an additional condition.
- **This is a monotone quantity without physical meaning.** It exists, it is not explicit, and it decides only "K = 1/3 or not".
- *CONJECTURE.* On 𝒜 the connecting orbits lower the number N of growing modes. The evidence is the single observed connection solution 1 (N = 1) → K = 1/3 (N = 0).

## 6. Setting B: complete classification on a null generator

6.1 **Equations [EXACT, `setB.py`].** s affine, s = 0 at the vertex, τ = −log s, r = area radius of the generator, y = sr′/r = sθ/2, Σ = sσ, q = ½|Σ|², A = s²α. Raychaudhuri r″ = −½|σ|²r and σ′ = −θσ−α give
 (6.1) y_τ = y²−y+q, Σ_τ = (2y−1)Σ+A, 𝔅_τ = q/y, R_τ = 1−y, 𝔅 = log r′, R = log(r/s).
Since r is concave and r(0) = 0, 0 < y ≤ 1 (while θ > 0). So both 𝔅 and R increase toward the vertex.
Torsion and conjugate expansion satisfy ∇_Lζ = −θζ−σ·ζ−β+…, ∇_Lθ̲ = −θθ̲+2ρ+2div ζ+… up to convention. Their right sides contain β, ρ, div ζ, which are free at a point.

6.2 **Theorem 5 [PROVED].** *Let F(𝔅,y,Σ,ζ,θ̲) be C¹ and nondecreasing toward the vertex on every vacuum null cone, at each point with 0 < y < 1. Then F = Φ(𝔅,R) with ∂Φ/∂𝔅 ≥ 0 and ∂Φ/∂R ≥ 0. Conversely each such Φ is monotone.*
*Proof.*
1. *Free sources.* On a cone the conformal class of the sections is free, so α is free at a point, with fixed σ and lower-order data. F_τ is affine in A with the coefficient ∂F/∂Σ. A sign for all trace-free A needs ∂F/∂Σ = 0. The same argument with β and with ρ+div ζ removes ζ and θ̲. (These depend on angular derivatives of the data at the point, which are free there.)
2. *Two variables remain.* F = F(𝔅,y), 𝔅−R = log y. With F = Φ(𝔅,R): F_τ = Φ_𝔅·q/y+Φ_R(1−y). Here q ≥ 0 is arbitrary. q = 0 gives Φ_R ≥ 0. q → ∞ gives Φ_𝔅 ≥ 0. The converse is clear. ∎
- **So the two known quantities are all.** 𝔅 is the functional of IDEA_GEOMETRIC.md and R is the area ratio (light-cone theorem). The Weyl tensor cannot be eliminated by a Bianchi identity along the cone: no Bianchi equation contains ∇_Lα.

6.3 **Corollaries [PROVED].**
- *No scale-invariant state function.* A change s → cs of the affine parameter shifts 𝔅 and leaves y, Σ fixed. A function of the state (y,Σ,sζ,sθ̲) alone is Φ = f(𝔅−R), which needs f′ ≥ 0 and −f′ ≥ 0. So f is constant.
- *Bounded source.* Let |A| ≤ A₀ with any A₀ > 0. Every polynomial (or real-analytic) monotone function of (y,Σ) is constant. *Proof.* Near y = 1 the points q = y(1−y), A = (1−2y)Σ are equilibria with |A| < A₀. There the linearized system is controllable by A, since Σ ≠ 0. So each point near them can be reached from each other one, and the function is constant on an open set. ∎ Linear program over all polynomials of degree ≤ 4 in (y,Σ₁,Σ₂): only 0 for A₀ = 0.05, 0.1, 0.2, 0.36, 0.6, 1, 3 [NUMERICAL]. A semidefinite program was not needed: this necessary condition is already infeasible.
- *No source* (A = 0). The eigenvalues μ_i of s·χ satisfy μ_{i,τ} = μ_i²−μ_i. So every function that is decreasing in each μ_i ∈ [0,1] is monotone, for example −y. This is the only case with state functions.
- *Input-to-state form, away from the vertex.* d(½|Σ|²)/dlog s = −(2y−1)|Σ|²−Σ·A ≤ −(2y−1−ε)|Σ|²+|A|²/(4ε). For y ≥ ½+δ the shear is bounded by the source.

6.4 **Tests on exact cones** (`setB.log`) [NUMERICAL].

| cone | 𝔅, R increase toward the vertex | y at the vertex | d𝔅/dτ, dR/dτ |
|---|---|---|---|
| Kasner (−1,2,2)/3, generic generator and equator | yes | 0.900 | 0.100, 0.100 (exact: r ~ s^{9/10}) |
| Kasner, generator near the axis | yes | not yet at its limit | 0.10, 0.13 |
| Schwarzschild, cones of four regular points | yes, up to 10⁻¹³ | 1 | 0, 0 |
| Minkowski | constant | 1 | 0, 0 |

6.5 *Not covered:* functionals that integrate over the directions, use the interior, or use data outside the cone. The Hawking mass is of the first type.

## 7. What a monotone quantity would give

7.1 *If a strict L existed in setting A* (continuous on a compact set of states): (a) by LaSalle's principle every limit set consists of states where L is constant along the flow, so of self-similar and echoing solutions; for strict L in the sense of 2.1 this is the round analog of Step 3 of MINIMAL_CHAIN.md. (b) The limit set would be one connected piece of this set, and Morse–Conley relations apply with circles for echoing solutions. (c) No instability and no trapping follows from L alone: naked echoing solutions satisfy all conclusions.
7.2 *What Theorem 1 does to 7.1.* No such L of order below 1/2 (Theorem 2: of any finite order) can be monotone on all smooth orbits. LaSalle's principle needs L only on the limit set 𝒜. So **the correct target is a function on eternal states with bounds of every order**, not a formula that is monotone for all data. This also explains why smoothness at C must enter ([GA] Section 6, INDEX_FORMULA.md Theorem 1).
7.3 *Best available in setting A:* 5.3. Consequence: a limit set in 𝒜 that contains K = 1/3 is exactly K = 1/3. (Direct proof: it is asymptotically stable.) By [Lim] Theorem 3 such points are trapped outside C. Then a naked smooth point has no scale at which it is C^k-close to K = 1/3 modulo the shift of O.
7.4 *Best available in setting B:* 𝔅 and R. They are unbounded history quantities. They give the blueshift rate and no convergence, no index relation, and no trapping. Theorem 5 says that nothing more can be obtained point by point on the cone.

## 8. Verdict

| setting | outcome |
|---|---|
| A, dictionary of 3.2 and entropy features of 4.2 | **none exists** (Theorem 1), and the search finds none that survives the loops |
| A, any functional of finite differential order | none exists (Theorem 2, OUTLINE) |
| A, linearized at K = 1/3 | **found and proved:** (5.1), (5.2) |
| A, eternal limits | exists by Conley's theorem, not explicit; hypothesis: compactness |
| B, pointwise on a generator | **complete list proved:** functions of 𝔅 and R |

**First failing line for the original aim:** "L(S_{−s}) stays away from L(B) when S ≠ B." Lemma 1 refutes it for every norm of order below κ(B).
**Next step.** Look for L on eternal smooth states only, in terms of the jets at C of order above e. The linear functional (5.1) is the first example of the right type.

## 9. Check first
1. Lemma 1, steps 2 to 4: the bootstrap for the collar with the normalization by r_{C′}.
2. Theorem 1 uses that small changes supported away from the center give a singular point with limit K = 1/3 ([GA] Theorem 5 (iii)); it is unrefereed.
3. Theorem 2 is an outline.
4. Theorem 5, step 1: freedom of β and ρ+div ζ at a point with the other quantities fixed.
5. The gauge-invariant equation behind (5.1) rests on a quoted action ([GA] 9.7).
6. The linear programs use an error allowance η and drop 97 noisy features (3.3). Half of the near-threshold orbits were discarded because of the constraint error.

## 10. Files (`lyapunov/`, about 32 MB, mostly `orb/`)
After `. ./env.sh` with `$PY`: `periodic.py` (first: writes the reference densities), `run.py FAMILY n0 n1` (orbits, resumes), `loop.py`. With `../.venv/bin/python`: `search2.py`, `single.py`, `setB.py`, `lin13.py`, `bent.py`. Logs have the names of the scripts. `refx.py` is `refcode/ref.py` with one stored array changed.

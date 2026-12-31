# (R1), echoing one-orbit case: certificate, a priori bounds, threshold argument (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `r1_cert/`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1.
Levels: **PROVED** (argument here, not refereed, from the named inputs); **NUMERICAL** (double precision, no enclosure); **OUTLINED**; **CONDITIONAL**; **REFUTED**; **OPEN**.
[GB] = GROWTH_B, [R1] = R1.md, [R2] = R2.md, [NL] = NOLIMIT, [ND] = NODUST, [EE] = EXIT_ECHO, [Lim] = LIMITS, [SN] = STABLE_NAKED.

**Link to WCC/SCC.** Weak censorship for generic smooth data needs that no naked collapse is stable under smooth perturbations. In the round scalar model this reduces to (R1) and (R2\*). This file concerns (R1) for one echoing orbit. It states which step a vacuum proof must supply (Section 5).

## 0. Results

**One line: the echoing case is OPEN. It is not proved, and it is not reduced to a feasible certified computation.** Each class with two bounded numbers (period, central gradient) is one compact class. No bound for these two numbers is known, and the known solutions suggest that none exists for the period.

| no. | statement | level |
|---|---|---|
| 0.1 | [GB] Lemma 4 holds. Three hypotheses must be written explicitly | refereed here, holds with small repairs (1.1) |
| 0.2 | **The class 𝓔(M) of [R1] 3.6 is wrongly defined.** It ties the number of derivatives to the size bound (m = 4M). The sentence "each smooth echoing solution is in 𝓔(M) for some M" is false for the Choptuik solution. A repaired class works, and [R1] Theorem 3 holds for it | error found; evidence NUMERICAL (1.2); repair PROVED |
| 0.3 | **Theorem 1.** For one period of an echoing solution: ⟨ζ_C²⟩ = κ, so (drift/P)² ≤ κ; an averaged monotone quantity J; an exact formula for the return map of rays | PROVED; checked numerically |
| 0.4 | **Theorem 2 (blueshift gap from the period).** For each η > 0 there is a universal c(η) > 0: if abs(drift) ≤ (1−η)P, then **1−κ ≥ c(η)/max(1,P)**. The order 1/P is the one seen in the known solutions | PROVED from [NL], [ND], [R2] |
| 0.5 | **Theorem 3.** Echoing solutions without drift have P ≥ P_\* > 0, universal | PROVED from the same and [EE] Theorem 2 |
| 0.6 | **Theorem 4 (confinement).** Without drift, two numbers control every derivative: P and Λ = sup abs(r_C ∂_r h) on the past cone's interior. P ≤ P₀ and Λ ≤ Λ₀ define one compact class | PROVED from the same and [Lim] |
| 0.7 | A bound P ≤ P₀ for all such solutions: contradicted by the known list if it continues (P = 3.45, 7.70, 11.32, 15.01). A bound for Λ at given P: not known | NUMERICAL; OPEN |
| 0.8 | **Central test done on four solutions** (N = 1, 3, 5, 5). In all of them each tested smooth perturbation gives a central response that grows at the largest known rate | NUMERICAL (3.1) |
| 0.9 | Certificate for a class: 10⁵ to 10¹⁴ boxes already for P near 3.4. With constants that are proved now it is not possible on any machine. Certificate for one known solution: feasible | estimate (3.3) |
| 0.10 | **The threshold argument fails without the amplitude order.** Monotone outcomes, also if proved, are not sufficient. The order of the central blueshift is sufficient, together with one more property | 4 |

**Plain meaning.** We asked if "every pulsating visible collapse is unstable" can be settled by a finite computer check. For this, all such collapses must fit in one bounded box. We proved that a pulsating collapse without net drift cannot pulsate too fast, and that its light amplification stays below the critical value by an amount controlled by the period. So only two numbers can become large: the period, and the sharpness of the structure at the center. Neither is bounded by a known argument.
**Implication:** the search space is now described by two numbers instead of infinitely many, but it is still unbounded. **Verdict: good for the structure, bad for the plan of a finite computation, neutral for the conjecture.**

---

## 1. Referee report

### 1.1 [GB] Lemma 4 (cones)
**Verdict: holds.** Steps checked:

| step | check |
|---|---|
| exponent in (b) | ∂_x^j of the transported field has the factor exp∫(β−j(1−β))dT along the ray, and β dT = a dt on C. For j = k−1 this is exp∫(1−k(1−a)), as stated. The clocks t and T differ by the bounded function log x_C |
| compactness of the integral terms | The mean f̄ gains no derivative at x = 0. But f̄ occurs only as x·f̄ = ∫f or under a factor O(x): β = O(x), θ = O(x), and δg = g∫2(θ/x)(ψ−ψ̄)dx′. So N maps C^j to C^{j+1}, center included |
| quasilinear term ½(ḡ−ḡ′)H′_x | needs H′ in C^k; ḡ−ḡ′ in C^{k−1} is bounded by ‖D‖_{k−2}. It goes into C(τ₀) |
| boundary | at x = 0 the rays leave the interval, at X the interval is an outflow interval. No boundary data are lost |
| cone step | the order of choice τ₀, η, ε₀+δ₀ is consistent. It uses μ < λ and λ > 0 |

**Repairs (small).**
1. "Gap" must mean ∫_s^t(1−a_C) ≥ c(t−s)−C₀ with one C₀ for all of 𝓚. For periodic orbits with P ≤ P₀ this follows from the mean, with C₀ = (1+A)P₀.
2. "All rays tend to C uniformly by (K3)" needs compactness of 𝓚. It then holds.
3. H and H′ must be bounded in X^k on one common interval [0,X] during the whole time τ₀. This holds if ε₀, δ₀ are chosen after τ₀.

### 1.2 [R1] 3.6: the class
**Error.** 𝓔(M) asks for ‖H‖_{C^{4M}} ≤ M. If M grows, more derivatives are asked for. For a function that is analytic with a finite radius of convergence, the C^{4M} norm grows factorially.
- *Choptuik solution* (`classm.py`) [NUMERICAL]: max abs(∂_xH) = 23.5, so M ≥ 23.5 is needed. But the derivative of order 44 is at least 10^{83}, and 4M ≥ 94. So it is in no 𝓔(M). *Method:* on an interval of length 1, max abs(f^{(m)}) ≥ abs(c_m)·2^{2m−1}m!, c_m = Chebyshev coefficient.
- So "each smooth echoing solution is in 𝓔(M)" and "the full case is the union over M" fail as written.

**Repaired class.** Parameters: gap c ∈ (0,1), size M; m = m(c) := ⌈2/c⌉+3.
> 𝓔(c,M): smooth echoing (P ≤ M) or self-similar, with ⟨1−a_C⟩ ≥ c, ‖H(T)‖_{C^{m(c)}} ≤ M modulo constants on [0,x_C+1/M], 1/M ≤ x_C ≤ M, sup a_C ≥ 1/M, and the ray condition of [R1].

m depends on c only. So every smooth echoing solution with κ < 1 is in some 𝓔(c,M). A countable union (c, M rational) is sufficient. The class is natural: bounded period, bounded gap, and a bounded C^m norm of the periodic profile.

### 1.3 [R1] Lemma 2 and Theorem 3, for the repaired class
**Verdict: both hold.** Notes:
- *Lemma 2.* The bound is C^m, and limits are only C^{m−1,1}. They are smooth: ∂_x^jH solves a linear transport equation along rays whose backward factor contracts for j > κ/(1−κ), with sources of lower order. The bounded periodic solution is unique, and the same contraction acts on one more derivative. So regularity increases step by step. The averaging step is right, also with drift: the mean of D_n over a period is a constant.
- *Theorem 3 (iii), missing step.* A box contains states that are not periodic. There S_z is a power of one operator, and not the flow along an orbit, so [GB] Lemma 4 (b) does not apply to S_z^n for all n. Repair: Keller–Liverani, Remark 1 a), *"If inequality (3) is satisfied for some n₀ … then it holds for all n"*. For one n₀ the inequality is an open condition in z.
- *E_tr.* On a box without exact solution E_tr is not an eigenvector. Use the count "at least two multipliers with abs(z) > 1+δ". It includes e^P, since P ≥ P_min.
- *Hypotheses of Keller–Liverani* (text read; Ann. Scuola Norm. Sup. Pisa 28 (1999) 141, [numdam](https://www.numdam.org/item/ASNSP_1999_4_28_1_141_0/)): uniform weak power bound (2), uniform two-norm inequality (3), no residual spectrum (4), small difference from the strong to the weak norm (5). (7), compactness of the strong unit ball in the weak norm, holds for C^j ⊂ C^{j−1} and gives (4). All are met with strong norm X^j, weak norm X^{j−1}.
- *The theorem is an existence statement.* It gives no number of boxes and no method to find M.

---

## 2. A priori bounds

Notation of [R2]. Z = echoing solution, regular center for u < u_\*, ∂_vr > 0 for v ≤ V, period P (full period, in t or T), φ(t+P,σ) = φ(t,σ)+c₀. c₀ = drift. ⟨·⟩ = mean over a period. S = 3(1−a)²/(1+a)+(1+a)(θ+2ζ/(1+a))² ≥ 0, F = 2θ²+4/(1+a). *Exterior: not used in this section.*

### 2.1 Exact identities
> **Theorem 1 [PROVED; input: the identity (2.1) of [R2]].**
> *(i) ⟨ζ_C²⟩ = κ and ⟨ζ_C⟩ = −c₀/P. So (c₀/P)² ≤ κ.*
> *(ii) J(σ) = ⟨(1−W)F+W(1−a)⟩ satisfies J_σ = ⟨WS⟩ ≥ 0 and J(0) = 1−κ.*
> *(iii) Let R(d) be the distance to C, after one period, of the ray that starts at distance d. Let E(d) = ∫_{−d}^0F dσ at the start, X(d) = ∬WS over the strip between this ray and C during the period. As long as the ray has r > 0,*
>  (2.1) dR/dd = exp((1−κ)P+E(R)−E(d)−X(d)), *so* ∫₀^{R(d)}e^{−E} = e^{(1−κ)P}∫₀^de^{−E−X}.

*Proof.* (i) On C, d log(1+a)/dt = a−ζ² and dφ/dt = −ζ. Take means, then Cauchy–Schwarz. (ii) [R2] gives Ḟ+(1−a)F = B+S and (W(1−a))_σ = −WB. In fixed σ, F_t+((1−W)F)_σ = W[Ḟ+(1−a)F]. So F_t+((1−W)F+W(1−a))_σ = WS. Take the mean. W = 1 at σ = 0. (iii) dR/dd = e^{b(P)}, and [R2] (2.1) gives b(P) = (1−κ)P+I(P)−I(0)−X. By periodicity I(P) = E(R(d)), with the same function E. ∎

*Checks* (`identity.py`) [NUMERICAL]:

| solution | P | κ | ⟨ζ_C²⟩ | P(1−κ) | error of J_σ = ⟨WS⟩, 0.4 < x < 1 | ∬WS over −1 < σ < 0 |
|---|---|---|---|---|---|---|
| 1 | 3.44551 | 0.38615 | 0.38615 | 2.115 | 2e−4 of 2.26 | 7.34 |
| 2 | 7.69631 | 0.66101 | 0.66101 | 2.609 | 1e−6 of 1.31 | 8.07 |
| 3 | 11.32497 | 0.76768 | 0.76768 | 2.631 | 6e−7 of 0.91 | 8.09 |

### 2.2 Gap
> **Theorem 2 [PROVED; inputs [NL] 3.1, 3.3, [ND] Theorem 2 (compactness for sequences of regular solutions), [R2] Corollary 4].** *Let 0 < η < 1. There is c(η) > 0, universal, such that each Z with abs(c₀) ≤ (1−η)P has*
>  (2.2) 1−κ ≥ c(η)/max(1,P).

*Proof.*
1. *Normalization.* If P < 2, replace P by a multiple in [2,4]. The drift ratio does not change. So let P ≥ 2, β := (1−κ)P. Suppose that solutions Z_n exist with β_n → 0.
2. *R(d) > d for d > 0* (as long as defined). Each ray inside C reaches the center before O ([R2] Corollary 4). R is increasing and continuous, so R(d) ≠ d. R(d) < d would keep all later iterates in a bounded distance.
3. *The strip has small X.* Let d₁ be the point with R(d₁) = 1, so d₁ ≤ 1. By [R2] (2.2), 0 ≤ E ≤ C on [0,1], C universal. (2.1) with R(d₁) ≥ d₁ gives ∫₀^{d₁}e^{−E}(1−e^{β−X})dd ≤ 0. X is nondecreasing in d. If m = X(d₁/2), then (d₁/2)e^{−C}(1−e^{β−m}) ≤ d₁(e^β−1). For small β this gives X(d₁/2) ≤ C′β.
4. *The strip is not thin.* (2.1) gives d₁ ≥ e^{−β}∫₀¹e^{−E} ≥ c, and then R(d₁/2) ≥ c′. The width w satisfies abs(d log w/dt) ≤ C for w ≤ 1. So w ≥ c₂ on the last two time units. The start time was arbitrary. So **for every t, ∬WS over [t,t+2]×[−c₂,0] is ≤ C′β.**
5. *Limit.* Take any windows [t_n,t_n+2]. By [ND] Theorem 2 a subsequence converges, with strong L² convergence of θ on cones and of ζ on C. The limit has S = 0 on the strip. So a = 1 and ζ = −θ. Then θ² = a+a_σ/(1+a) = 1, ζ_σ = −aζ−θ = 0, and Dθ = W(aθ+ζ) = 0. So θ is constant there, θ = ±1, and ζ_C = −θ.
6. *Conclusion.* So for large n and **every** t there is a sign s(t) with abs(∫_t^{t+ℓ}ζ_C−sℓ) ≤ (η/4)ℓ for 1 ≤ ℓ ≤ 2. Overlapping windows have the same sign. Divide the period into windows with 1 ≤ ℓ ≤ 2: abs(c₀) ≥ (1−η/4)P. Contradiction. ∎

- *Not used:* smoothness at C, the exterior, trapped spheres outside C.
- *Without the drift condition the statement is false:* the self-similar solutions K_n → 1 have κ → 1 for every "period", with abs(c₀)/P = k → 1.
- **Consistency with known solutions** (values from [SN], INDEX_FORMULA, LADDER). Theorem 2 says that P(1−κ) → 0 forces abs(c₀)/P → 1:

| solution | (1,1) | (2,2) | (3,3) | (4,4) | (3,2) | (2,1) | (3,1) | (4,1) | (5,1) | (6,1) |
|---|---|---|---|---|---|---|---|---|---|---|
| P(1−κ) | 2.115 | 2.609 | 2.631 | 2.634 | 2.49 | 1.77 | 1.46 | 1.25 | 1.10 | 0.99 |
| abs(c₀)/P | 0 | 0 | 0 | 0 | 0.52 | 0.51 | 0.70 | 0.78 | 0.83 | 0.87 |

- c(η) comes from a compactness argument. It is not explicit.

> **Proposition 5 (long periods) [CONDITIONAL on (L), same inputs].** *(L): b_C(t)−b_C(s) ≥ −C₁ for s ≤ t, with one C₁ for the sequence. Let P_n → ∞ with P_n(1−κ_n) ≤ β₀. Then for each ε the number of disjoint windows of length 2 on which Z_n is not ε-close, near C, to the state a = 1, θ = ±1, ζ = −θ is at most C(β₀,C₁,ε). So there are such plateaus of length → ∞.*

*Proof.* Let d° = sup{d ≤ d₁ : X(d) ≤ β+1}. As in step 3, d° ≥ ce^{−β}d₁. So one strip of initial width d° has X ≤ β₀+1 for the whole period. By (L) and [R2] (2.2) its width stays above a constant during the period (as long as it is ≤ 1). By step 5 and compactness each window that is not ε-close costs at least ε′(ε) > 0 of X. ∎
- (L) is not proved in general. For solutions 2, 3, 4 max a_C = 0.913, 0.992, 0.999 (`ladder/*.log`), so (L) holds there with C₁ = 0 [NUMERICAL].

### 2.3 Period from below
> **Theorem 3 [PROVED; inputs as in Theorem 2, and [EE] Theorem 2].** *There is a universal P_\* > 0 with P ≥ P_\* for each smooth, nonflat Z without drift.*

*Proof.* Let P_n → 0. A subsequence converges on r > 0. The limit is invariant under all t-translations, and φ is invariant too, since c₀ = 0. So φ_C is constant, ζ_C = 0, a_C is constant, and 0 = a_C′ = (1+a_C)(a_C−ζ_C²) gives a_C = 0. But [EE] Theorem 2 gives sup a_C ≥ a_\* > 0 for each Z_n (continue the cone data smoothly beyond C). a_C converges uniformly. Contradiction. ∎

### 2.4 Confinement
Λ(Z) := sup over t and r ≤ r_C of abs(r_C∂_rh), h = ∂_r(rφ).
> **Theorem 4 [PROVED; inputs Theorems 2, 3, [Lim] Theorems 1, 2, [R2] Corollary 4, compactness].** *For all P₀, Λ₀, m there are d_m > 0, M_m with this property. Each smooth Z without drift, P ≤ P₀, Λ ≤ Λ₀, satisfies ‖h‖_{C^m} ≤ M_m modulo constants, in x = r/r_C ∈ [0,1+d_m]. So the set 𝓔₀(P₀,Λ₀) of these solutions is compact in every C^m, and it is contained in one class 𝓔(c,M).*

*Proof.*
1. *Gap.* 1−κ ≥ c/max(1,P₀) by Theorem 2, so (H3) holds with C₀ ≤ (1+A)P₀. (H2) is universal.
2. *Collar.* [Lim] Theorems 1, 2 bound all derivatives on −d ≤ σ ≤ s₂. Constants depend on m, c, C₀. By periodicity "late times" are all times.
3. *Ray time.* The rays from σ ≤ −d reach the center within a time τ that depends on P₀, Λ₀, d only. If not, take solutions Z_n and rays that need the time n. Since abs(h_x) ≤ Λ₀, limits have a Lipschitz h, so a = O(x²) at the center. The limit is periodic, with period in [P_\*,P₀]. By [R2] Corollary 4 its rays reach the center. The ray from −d in the limit then passes the region where W ≥ 2 in a finite time. This is an open condition. Contradiction.
4. *Interior.* Each point with σ ≤ −d comes from the collar within the time τ. The derivatives of h of order ≥ 2 solve linear equations along rays, with coefficients bounded through Λ₀ and lower derivatives. ∎

- **So the whole class without drift is ∪𝓔₀(P₀,Λ₀): two numbers.** Conversely each smooth Z has finite P and Λ.
- With drift ratio ≤ 1−η the same holds, except that the lower bound for the period is then [R1] Lemma 2, not Theorem 3.

### 2.5 What is missing for one class
| missing bound | status |
|---|---|
| **(m1)** P ≤ P₀ | OPEN, and probably false. Known solutions without drift: P = 3.45, 7.70, 11.32 (naked), 15.01 and the candidate 18.73 (exterior not computed), steps near 3.65 [NUMERICAL]. If the sequence is infinite, no single bounded class contains all untrapped solutions |
| **(m2)** Λ ≤ Λ₀(P₀) | OPEN. Λ = 17.4, 51.6, 171, 574 for solutions 1 to 4 [NUMERICAL]. First failing case: within each period the solution comes close to an earlier, smaller collapse, and leaves it. The limit is then singular at the center before O. This is case (β) of [R2] 3.2, for periodic solutions |
| **(m3)** solutions with drift ratio → 1 | OPEN. (4,1) is trapped outside. For (5,1), (6,1) the exterior march ends as in the trapped cases; no trapped sphere was computed |

- *The hypothesis "untrapped up to the future cone" gives none of these.* Theorems 1 to 4 use only v ≤ V. J is also monotone outside C, but its limit at the future cone bounds nothing about P: J(0) = 1−κ and J → ⟨F⟩ if W → 0. Christodoulou's estimates enter only through a ≤ A, and this constant does not see P or Λ.
- *What would be sufficient instead of (m1):* a proof of N ≥ 1 for P ≥ P₀, for example from the plateau state ([R1] Theorem 2). The passage through the center is missing there.

---

## 3. Pilot computation

### 3.1 The central test [NUMERICAL] (`central.py`, `central_*.log`)
Linearized flow over one half period (one period with drift), Magnus steps of order 4. χ_j = δφ at the center at the zeros of φ_c′, with the sign change of φ removed. At these zeros the choice of the reference ray does not enter. Perturbations: the amplitude direction ψ = h−h(0), ψ = x², ψ = exp(−20(x−½)²).

| solution | N known | exterior | largest known rate | growth rate of χ_j | sign of χ_j, j ≥ 1 |
|---|---|---|---|---|---|
| 1 = (1,1), P = 3.4455 | 1 | naked | 2.6740 | 2.6740 (all three ψ) | constant |
| 2 = (2,2), P = 7.6963 | 3 | naked | 2.8774 | 2.8774 | constant |
| 3 = (3,3), P = 11.325 | 5 | naked | 3.0925 | 3.0924 | constant |
| (5,1), P = 5.645, drift | 5 | march ends as in the trapped cases | 2.316 | 2.3159 | constant |

- *Example, solution 1, amplitude direction:* χ_j = 0, −14.9, −1.41e3, −1.41e5, … (factor 100.2 per half period).
- So χ does not converge, and N ≥ 1 for each, as known. The test finds the largest rate and not N.
- *Controls.* The phase mode gives 0 until the error excites the growing mode. If the growing components are removed, χ_j stays bounded and settles (solution 1: ±0.0955 after 8 steps, the constant mode). The matrices reproduce all known growing rates (1, 3, 5, 5 of them) and the coordinate mode 1−κ.
- *Grids.* 200 and 400 steps agree to 3e−3 or better in the rates. Background residuals: 1.6e−5, 2e−6, 7e−5, 2.3e−2 (the last one only at the interpolated times of a coarse grid).
- **[R1] asked for the sign in the amplitude direction: it is constant in j for all four.** This has a simple reason: the leading mode is real and dominates. It is no evidence for a general inequality.

### 3.2 A rigorous certificate for one known solution
Needed: an enclosure of the background in C^m on [0,x_C+δ], a matrix of size about 64 with an error bound for the tail (Lemma 2.1 of [EE] with explicit constants), and one invariant cone. Dimension 64, double precision with outward rounding or 100-bit balls, below 1 GB. **Feasible on the 4 GB machine.** For solution 1 such proofs exist, unrefereed (INPUTS_YU; one reports 9 processor hours). A graphics card is not needed.

### 3.3 A certificate for a class (`size.py`) [NUMERICAL estimate]
| quantity | value at or near solution 1 |
|---|---|
| unknowns of the collocation problem | 1921; one inverse with error bounds: below 0.5 GB, seconds |
| Newton radius, max norm of h | about 8e−3 (300 random smooth directions) |
| harmonics 1, 3, 5, 7 of the central field | 2.0, 0.12, 0.014, 0.0023 |
| boxes, half-width = Newton radius, coefficients ≤ 1, 2, 4 × (values at solution 1) | 10^{10}, 10^{12}, 10^{14} in dimension 6, 8, 10 |
| the same with half-width 0.3 (optimistic, for boxes far from solutions) | 10², 10³, 10⁵ |

- These numbers leave out the period, the phase, and the tail bound. They hold for P near 3.4 only.
- At one second per box, 10⁵ boxes need about one day, and 10^{12} boxes need 3·10⁴ processor years. An adaptive search lies between. I cannot say where without a test of the exclusion step.
- For P near 7.7 and 11.3, Λ is 3 and 10 times larger. The number of relevant harmonics grows, and the count grows exponentially with it.
- **With proved constants: not possible.** The universal bound in [NL] 3.1 is g_\* ≈ 5·10^{−17}, so A ≈ 2·10^{16}. The constants of 2.2 contain e^{−A}, and the compactness steps give no number.

| target | 4 GB per process | a machine with a 16 GB graphics processor | verdict |
|---|---|---|---|
| one known solution, N ≥ 1 | yes | not needed | feasible |
| class P ≤ 4, Λ ≤ 35, coefficient decay as an added hypothesis | memory yes, time not known | memory yes, helps only if error bounds for its arithmetic are supplied | not shown to be feasible; needs a pilot of the exclusion step |
| class P ≤ 8 or larger | time: no | time: no | not feasible with this method |
| all untrapped echoing solutions | not a finite computation at present | the same | no, (m1) and (m2) |

I launched no class computation.

---

## 4. The threshold argument

**Proposed:** an untrapped echoing solution is a threshold. Nearby data on one side disperse, on the other side collapse. So it is not an attractor.

### 4.1 What is established
| statement | level |
|---|---|
| Dispersing data are open. Data with a trapped sphere are open | standard |
| So a connected path from dispersal to a trapped sphere contains a datum of neither type | PROVED (connectedness). It gives **one** such datum on the path. It says nothing on a **given** solution |
| A second independent field with the profile εh is the same as the amplitude √(1+ε²) (rotation of the fields) | PROVED, ORDER_PROOF Theorem 1 |
| Added independent content increases the blueshift K at fixed labels | first cone, null dust, slope ≤ 0.85: PROVED. Strong data: NUMERICAL only (INDEPENDENT) |
| If this holds, dispersing amplitudes form an interval from 0 | CONDITIONAL on it and on an extension preprint |
| "More content keeps a trapped sphere" | **not established**, also conditionally: the first singular ray can pass the label first ([NL] 2.3) |

- *Remark on the ledger, entry 4.3.* "Monotone in independent content added (not in amplitude)" is misleading. By the rotation, monotone in content **implies** monotone in amplitude. What fails is an order under other changes of the same field.

### 4.2 Why monotone outcomes are not sufficient
Let the outcomes be ordered: dispersal, then naked, then trapped. Monotone means only that the naked amplitudes form an interval. **It can have positive length.** The model λ = 1−s²y³/V′ of [NL] 2.4 has every order property in the list, and each large amplitude is singular and untrapped.
- *Continuity alone cannot work:* the sigma model has a stable naked solution (ledger 3.1). There the paths from dispersal to trapped data also exist.
- **First failing line:** "a datum near the solution, with slightly larger amplitude, has a trapped sphere".

### 4.3 What is sufficient
> **Proposition 6 [CONDITIONAL; [EE] Proposition 7 with SHARP2 Theorem 1, core checked in Lean].** *Let Z be a smooth echoing solution whose central blueshift K_c is not monotone. If the amplitude order (E_c) holds, then Z has N ≥ 1 or a neutral mode.*

- *Mechanism, linear form [OUTLINED].* If N = 0 without neutral modes, a change of the amplitude acts at late times as a shift δV of the singular ray. So δK_c = δV·∂_ηk(η)+smaller terms, η = V−y. If δV ≠ 0, this has size 1/η and changes sign in each period, because k is not monotone. (E_c) says δK_c ≥ 2(e^{K_c}−1)δs/s > 0 for late y. If δV = 0, the response stays much smaller than e^{K_c} → ∞. Both cases contradict (E_c). This form needs (E_c) for **one** datum and at first order only. *Not written:* the estimate of the smaller terms.
- *Control.* K = 1/3 has monotone K_c and N = 0. No contradiction.
- *The proposition does not use "untrapped".*

**Two inputs are missing.**
1. (E_c) for strong data, equivalently a lower bound for the response of K at arrival to an added independent field. No multipliers are known (INDEPENDENT 2.7).
2. "K_c is not monotone" for each untrapped echoing solution. It holds for solutions 1 to 3 [NUMERICAL]. For an unknown solution it is OPEN (SHARP2 4.5).

**Result:** the threshold argument does not prove the one-orbit case. With both inputs it would, up to neutral modes, without computation, and it needs no confinement. This is the shorter of the two routes.

---

## 5. Conclusion

| statement | status |
|---|---|
| (R1), echoing one-orbit case | **OPEN** |
| as one finite computation | **not reached.** First failing line: "P ≤ P₀ for all untrapped echoing solutions", then "Λ ≤ Λ₀(P₀)" |
| in a class 𝓔₀(P₀,Λ₀) | finite in principle (Theorem 4, [R1] Theorem 3 repaired); not shown to be feasible |
| without computation | first failing line: (E_c) for strong data, then non-monotone K_c |

**Which step the vacuum proof must supply (link to WCC/SCC).** Compactness, a gap, and regular centers do not give a growing mode. K = 1/3 has all three and N = 0. The missing step is a quantity with a fixed sign in one direction of the data, for strong fields. In the round model the candidate is the blueshift response to added independent content. In vacuum this order is false (ledger 4.3). So a vacuum proof needs another signed quantity, or a direct construction of the growing mode. *For strong censorship this file gives no new statement.*

**Next steps with a definite output:** (a) the interval test of the exclusion step on some hundred boxes near P = 3.4, which decides whether the class P ≤ 4 is feasible; (b) a proof or a counterexample for "no drift ⇒ K_c not monotone".

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| Theorem 2, step 3: (2.1) and R(d) > d | a wrong sign of X or a wrong use of periodicity would reverse the result | Theorem 1 (ii), the averaged form of the same identity, agrees on solutions 2, 3 to 1e−6 and on solution 1 to 2e−4. Self-similar solutions K → 1 have κ → 1, and the theorem excludes them only through the drift. The drift solutions follow the predicted trend (table in 2.2) |
| Theorem 2, step 5: strong limits for sequences of different solutions | [ND] is stated for one solution at late times. With weak limits only, null dust could satisfy S = 0 with θ = 0 and no drift | [ND] Theorem 2 is stated for general sequences of regular triangles, and each Z_n, translated in time, is such a sequence. This input is a project proof without a referee report that I read. **If it fails, Theorems 2 to 4 fail** |
| the error claimed in 1.2 | it could be a misreading of the definition | [R1] 3.6 says "M = 2, 3, …, m = 4M" and "‖H(T)‖_{C^m} ≤ M". For solution 1 the needed M is at least 23.5, and the derivative of order 44 is above 10^{83}. The repaired class keeps all proofs |

Other weak points: Proposition 5 is conditional, as stated there. Theorem 4 step 4 is short. The box counts are estimates from one solution.

## 7. Sources and files
- Keller–Liverani: text read in part, quoted in 1.3. Reiterer–Trubowitz, [1203.3766](https://arxiv.org/abs/1203.3766), abstract page: *"We prove rigorously the existence of a real analytic solution, that we interpret as the solution observed by Choptuik."* Perturbations are not studied there.
- One web search for period bounds or a classification of echoing solutions: nothing found. This is a weak search. **No claim of novelty.**
- Read in full: ESTABLISHED, R1, R2, STABLE_NAKED, INDEX_FORMULA, NAKED_MODE, GROWTH_B. In large part: ROUND_SMOOTH, EXIT_ECHO. In part: NOLIMIT, NODUST, LIMITS, INDEPENDENT, ORDER_PROOF, SHARP2, INPUTS_YU.
- Not checked again: [NL], [ND], [Lim], [EE] Theorem 2, the 1991 criterion.
- `r1_cert/` (run inside with `../.venv/bin/python`): `bg.py` (solution 1), `central.py NAME steps` (3.1), `identity.py` (2.1), `size.py` (3.3), `classm.py` (1.2). Each run took seconds and at most 0.55 GB. No existing file was changed. No git command was run.

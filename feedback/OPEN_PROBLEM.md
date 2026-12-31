# Growing modes of echoing collapse: statement of the open problem and of what is known (2026-12-31)

**Link to WCC/SCC.** The routes of this project to weak and to strong cosmic censorship, for generic smooth vacuum data, both use one statement for which no method is known: *a collapse whose tip is not enclosed by trapped surfaces has more smooth growing modes, modulo gauge, than symmetries that move the tip* (N > m). It is not the only open item of either route (Section 1.4). Its form in the spherically symmetric scalar-field model is open. A smooth-data weak censorship theorem in that model was not found in the literature, and two papers call the question open (REVIEW_CORE 6, ROUND_SMOOTH 1.2). Eleven runs (R1, R1_CERT, RETURN_MAP, REVIEW_RETURN_MAP, NO_MODE, RADIATED, BRIDGE, PUMP, AMPLITUDE_BRANCH, BACKREACTION_SIGN, PERIODIC_INDEX) produced equivalent or sufficient forms of the model statement and no proof. This document fixes the statement and its known context.

**Levels.** [A] two independent derivations; [B] one report and a check by a second reader; [C] one report. All readers are AI; no human expert has refereed any file. "num" = double precision without error bounds. File names are given without ".md"; "ledger" is ESTABLISHED_2. Where a level here differs from the ledger, Section 9 gives the reason.

**Standing input.** Statements about an unknown solution use κ < 1 and the fact that interior rays reach the center before the tip (R2 Corollary 4, [C]). The level column refers to the rest of the argument.

---

## 1. The problem

### 1.1 Setting
The equations are Ric = 2 dφ⊗dφ in 3+1 dimensions, spherically symmetric, with a regular center. O is the first singular point, C its past cone, r_C the area radius on C, t = −log r_C, and x = r/r_C ∈ [0,1]. Put h = ∂_r(rφ), a = μ/(1−μ) with μ = 2m/r, θ = r∂_rφ, and ζ = −r∂_uφ/(−∂_ur). The state is h(t,·) modulo constants. A bar denotes the mean over (0,x), and ⟨·⟩ the mean over a period.

A solution Z is **echoing** if h(t+P) = h(t) modulo constants and Z is not stationary. Its **drift** is c₀ = φ_C(t+P) − φ_C(t). Always: Z is nonflat, smooth on a neighborhood of 0 ≤ x ≤ 1, and has no sphere with ∂_vr ≤ 0 up to C. Put κ = ⟨a_C⟩. The **exterior** is the smooth extension beyond C. It is **untrapped** if it contains no trapped sphere before the retarded time of O.

**Perturbations.** S is the linearized evolution over one period at a fixed label of C. It acts on C^j([0,1])/constants with j > κ/(1−κ), or on L^p(0,1)/constants with 1 < p < ∞. An eigenvalue z of S has **rate** λ = log|z|/P, that is, per unit of −log r_C; the mean rate per unit of central proper time −log(u_*−u) is the same. A mode is **growing** if λ > 0.

**Coordinate modes.** At a fixed label they are the constant of φ (rate 0), the phase ∂_tZ (rate 0), and the change of the label of C, called the *shift* (rate 1−κ). At a fixed singular time u_*, the change of u_* (rate 1) takes the place of the shift. A mode that is not in their span is **physical**. N is the number of growing physical modes with algebraic multiplicity. It is the same in both frames (REVIEW_RETURN_MAP Lemma A, [C]). N₁ is the number of modes with rate above 1. These are all physical.

### 1.2 Statements
> **Problem, zero drift.** Let Z be a smooth echoing solution with c₀ = 0. Prove that N ≥ 1, or find a counterexample.

> **Problem, general.** Let Z be a smooth echoing solution, of any drift, with untrapped exterior. Prove that N ≥ 1, or find a counterexample.

The first statement has no hypothesis on the exterior. The second needs a hypothesis that separates Z from the self-similar solution K = 1/3, which has drift, N = 0, and a trapped exterior. A mode with |z| = 1 is not sufficient for either statement (REVIEW_RETURN_MAP 1.3).

The stronger statement **N₁ ≥ 1** holds for every echoing solution computed so far (num). Most equivalences in Section 2 concern N₁. They give no information on a solution whose growing modes all have rate at most 1.

### 1.3 Role in the model
> **(R1) [open].** No compact, finite-dimensional, invariant set of smooth solutions that exist for all earlier times, with regular centers, uniform gap 1−κ > 0, no flat member, and untrapped exteriors, attracts the rescaled interiors of an open set of smooth data uniformly.

> **(R2\*\*) [open].** On no open set of untrapped singular smooth data do generic data have (α′) rescalings that converge to the state a = 1, θ = ±1, ζ = ∓1, or (β) without (α′), a rescaled limit about C whose center is singular at some time.

(R1) and (R2\*\*) together imply that smooth data with complete null infinity are residual (ROUND_SMOOTH Theorem 7; R2 Theorem 7′; R2_STAR 5; [C]).

- *Contribution of the problem.* If N ≥ 1, the smooth data whose rescaled interior converges to Z are meagre (EXIT_ECHO Theorem 5, REVIEW_EXIT; [B]). This settles (R1) when the attractor is one echoing orbit. The self-similar case of one orbit is proved (R1 Section 2; [B]).
- *What remains of (R1).* Attractors that are not one orbit. N ≥ 1 on every periodic orbit does not exclude them (R1 4.1, [C]).
- *Necessity.* If N = 0 and no physical mode is neutral, an open set of smooth data converges to Z (EXIT_ECHO Addendum, [B]). If the exterior is also stable up to the future cone, smooth censorship fails in the category sense, up to data with complete null infinity (EXIT_ECHO 7.4, conditional, [C]).

### 1.4 Role in vacuum
Let g₀ be a homothetic or echoing vacuum vertex with regular center, metric smooth across its past cone N_O, and the hypotheses (H1), (H2) of ledger 5.9 (blueshift below 1; no trapped null rays). Growth is measured on X_k, the linearized data in H^k×H^{k−1} modulo gauge. N is the real dimension of the growing modes there, and m that of the Killing fields that move the vertex. With (H3′) of ledger 3.10, N > m implies that data whose end stays near g₀ are meagre ([B] for homothetic, [C] for echoing g₀). N > m is equivalent to the following: some (m+1)-dimensional subspace of some X_k has growth rates above max(0, ω(k)), ω(k) = sup_μ{1−(k−½)(1−κ_μ)} (REVIEW_VACUUM_BRIDGE 6, [B]).

N > m is sufficient and not necessary (ledger 3.10 (d)). Weak censorship also uses the statements M1′ and (C_σ) of ledger 1.6, and strong censorship further ones. Both need more than single orbits. In the round model m = 0 (ROUND_SMOOTH Lemma 2, [C]). No unenclosed smooth vacuum vertex is known in D = 4 (ledger 3.5).

---

## 2. Equivalent and sufficient forms

Notation: y = δφ_C; q = response of log(1+a_C) at fixed label and fixed r_C; f = θ²−ζ² on C; ρ_p = κ+(1−κ)/p; ρ > max(ρ_p, 1−κ).

| no. | statement | relation | hypotheses | source, level |
|---|---|---|---|---|
| 2.1 | some ψ ∈ L^p has q of growth rate ≥ ρ | ⇒ smooth physical mode of rate ≥ ρ | any drift | RADIATED Theorem 1, Corollary 1; BRIDGE 1; [B] |
| 2.2 | some ψ ∈ C_c^∞((0,1)) has \|q\|+\|y\| of growth rate ≥ ρ | ⇔ smooth physical mode of rate ≥ ρ, and ⇔ the same for some ψ ∈ L^p | any drift | BRIDGE Theorem C; [C] |
| 2.3 | some ψ ≠ 0 in L^p has y ≡ 0 at all late times ("never leaks") | ⇒ smooth physical mode of rate ≥ 1 | any drift | BACKREACTION_SIGN Theorem 1; derived again in PERIODIC_INDEX 4.1; [B] |
| 2.4 | dimension of the space of never-leaking ψ ∈ L^p | = N₁ | p near 1; no mode of rate exactly 1+κ with y ≡ 0 (otherwise ≥ N₁) | PERIODIC_INDEX Theorem 2; [C] |
| 2.5 | perturbations that vanish after a finite time are not dense in L^p | ⇐ mode of rate > ρ_p. Conversely ⇒ mode of rate ≥ ρ_p, or a named exceptional left eigenvector | any drift | RADIATED Theorem 2; BRIDGE 1.3; [B] |
| 2.6 | 1/ε is an eigenvalue of the compact operator 𝒦_σ(λ) = (∂_t+λ−L₀)^{−1}𝓑 | ⇔ real multiplier of sign σ and rate λ for L₀+ε𝓑 | λ above ρ₂ and above the rates of L₀ | PERIODIC_INDEX Proposition 2; [C] |
| 2.7 | *amplitude branch:* the multiplier of h, followed from fixed geometry (ε = 0) to the full equations (ε = 1), keeps rate > 0 and does not end at the shift | ⇒ N ≥ 1. The converse is false: K = 0.576 | end excluded from the shift by drift 0 and q without zeros, or by rate ≠ 1−κ | AMPLITUDE_BRANCH Proposition 1, Theorem 3; [C] |
| 2.8 | (a) liminf q > 0 | ⇒ growing **or neutral** physical mode | f < 0 somewhere (automatic for drift 0) | RETURN_MAP Theorem 2; REVIEW_RETURN_MAP Theorem 2′; [B] |
| 2.9 | (b) liminf e^{−εt}q > 0 for some ε > 0 | ⇒ N ≥ 1 | the same | REVIEW_RETURN_MAP Theorem 2′; [C] |
| 2.10 | (c) shift coefficient ≠ 0, and q bounded below along one phase with f > 0 and one with f < 0 | ⇒ physical mode of rate ≥ 1−κ | the same | the same; [C] |
| 2.11 | (d) q does not converge (grows exponentially) along the periods at a zero of f | ⇒ growing or neutral (growing) physical mode | f has a zero | the same; [C] |
| 2.12 | q has growth rate above 1−κ | ⇒ N ≥ 1 | ψ smooth; any drift | NO_MODE Theorem 1 (b); form in L^p in 2.1; [B] |
| 2.13 | q·exp(−∫(1+a)) does not tend to 0 | ⇒ mode of rate ≥ 1+κ | any drift | NO_MODE Theorem 1 (c); RADIATED Corollary 1; BRIDGE 1.3; [B] |
| 2.14 | a nontrivial invariant cone with q ≥ 0 and a response that does not decay exponentially | ⇔ hypothesis of NO_MODE Theorem 1 (a), a weaker form of 2.8 | f < 0 somewhere | NO_MODE Proposition 3; [C] |
| 2.15 | for a zero T₀ of ∂_Tφ at the center, δφ at the center does not converge along T₀+jP | ⇒ growing or neutral physical mode | T₀ exists | R1 Theorem 1; [C] |
| 2.16 | the central blueshift is strictly increasing in the amplitude, and is not monotone in time on Z | ⇒ N ≥ 1 or a neutral mode | both parts open for unknown Z | R1_CERT Proposition 6; [C], conditional |

Statements 2.2 to 2.4 and 2.6 are reformulations. Proving their left side is as hard as proving a mode. Statements 2.7 to 2.11 can fail for an unstable solution.

---

## 3. What is proved about the true system

Notation: G = g/ḡ(1) and B = ḡ/ḡ(1) with g = exp∫θ²dx/x, so G is a probability density on (0,1); τ = ψ−ψ̄; Γ[ψ] = ∫₀^x2θτ ds/s; ω(ψ₁,ψ₂) = ∫₀¹x²(ψ̄₁∂_xψ̄₂−ψ̄₂∂_xψ̄₁)dx. L_ε = L₀+ε𝓑, where L₀ is the wave operator on the fixed geometry and ε = 1 the full linearization.

| no. | statement | source, level |
|---|---|---|
| L1 | ω(L_εψ₁,ψ₂)+ω(ψ₁,L_εψ₂) = 2ω(ψ₁,ψ₂)−(y₁y₂′−y₂y₁′) for every ε. It pairs rates λ and 2−λ up to the flux through C | AMPLITUDE_BRANCH Theorem 1; BACKREACTION_SIGN 1.1; [B] |
| L2 | the back-reaction enters through b(ψ₁,ψ₂) = −Cov_G(Γ[ψ₁],Γ[ψ₂]), which is symmetric and ≤ 0 on the diagonal. It is the variance term in the second variation of −log(1−2m/r) | the same, 1.2; [B] |
| L3 | the shift has rate 1−κ and response const·e^{(1−κ)t+periodic}·f. For drift 0, f takes both signs in every period. For every echoing Z, f > 0 somewhere; if f ≥ 0 everywhere, θ has no zero on C and c₀ ≠ 0 | response, and signs if φ changes sign after P/2: RETURN_MAP Lemma 1, reviewed, [B]; the rest: REVIEW_RETURN_MAP Lemma 1′, [C] |
| L4 | q′ = (1+a)q−2ζδζ, with δζ = −y′ | RETURN_MAP 2.1; REVIEW_RETURN_MAP 1.1; [B] |
| L5 | the essential growth rate on L^p is ≤ ρ_p < 1; eigenvectors above it are smooth | RADIATED Theorem 1; BRIDGE 1.1; [B] |
| 3.6 | equality in L5 | BRIDGE 1.2; [C] |
| 3.7 | b(h,h′) = (q_h)′−2(log(1+a))′, with q_h = response to ψ = h on the same cone | PERIODIC_INDEX Proposition "Law 6"; [C] |
| 3.8 | 1−μ_C = ∫₀¹e^{−s²K(x)}dx at amplitude s, K = ∫_x^1θ²dy/y. So it is completely monotone in s², on one outgoing cone, for every profile | REVIEW_RETURN_MAP Proposition 2; formula used and its second variation derived in BACKREACTION_SIGN 1.2; [C] |
| 3.9 | λ = 1+κ−⟨δ(ζ²)/δlog(1+a)⟩ on C, for a real mode whose q has no zero | RETURN_MAP Proposition 1; review 1.1; [B] |
| 3.10 | λ⟨ℓ(h)⟩ = ⟨ℓ(D)⟩, ℓ = periodic left eigenvector, D = 𝓑h = convexity defect of the evolution in the amplitude | RETURN_MAP Proposition 2; review 1.1; [B] |
| 3.11 | two-ray identity: for ingoing rays with separation exponents b₁ (inner) and b₂ (outer), d/dt[∫F dσ−(b₁−b₂)] = ∫WS dσ ≥ 0 (notation of R2 Section 2) | R2 Theorem 1; checked symbolically and on solutions 1 to 3 (R1_CERT 2.1); [C] |
| 3.12 | κ < 1, and every ray inside C reaches the center before O | R2 Corollary 4; [C] |
| 3.13 | if \|c₀\| ≤ (1−η)P, then 1−κ ≥ c(η)/max(1,P); if c₀ = 0, then P ≥ P_\* > 0, universal | R1_CERT Theorems 2, 3; [C], depends on NODUST (no review) |
| 3.14 | a perturbation that vanishes inside C has growth rate ≤ ρ_p and excites no mode | BRIDGE Proposition A; [C] |
| 3.15 | coefficients independent of t, B > x: F_ε(ψ) = 2∫(B−x)τ²+2∫xψ̄²−ε Var_G(Γ) is negative somewhere ⇒ rate ≥ 1; rate > 1 ⇒ negative somewhere | AMPLITUDE_BRANCH Theorem 2; BACKREACTION_SIGN 1.3; [B] |
| 3.16 | the same operators: N₁ ≤ (negative index of F_ε) ≤ number of rates ≥ 1, and the index does not decrease in ε | BACKREACTION_SIGN Theorem 2; [C] |

---

## 4. What is known numerically

All entries are num. "(n,m)" is the position in the list of STABLE_NAKED 4.4; it has no definition from the solution itself (INDEX_FORMULA 4). Numbers of rates above 1 are read from the listed spectra. The branch is that of 2.7.

| solution | P | \|c₀\|/P | κ | N | leading rate | rates above 1 | end of the amplitude branch | exterior |
|---|---|---|---|---|---|---|---|---|
| 1 = (1,1) | 3.4455 | 0 | 0.386 | 1 | 2.674 | 1 | leading mode | untrapped |
| 2 = (2,2) | 7.6963 | 0 | 0.661 | 3 | 2.877 | 3 | leading mode | untrapped |
| 3 = (3,3) | 11.3250 | 0 | 0.768 | 5 | 3.092 | 4 | leading mode | untrapped |
| 4 = (4,4) | 15.0114 | 0 | 0.8245 | 7 | 3.213 | 5 | leading mode | not computed |
| 5, candidate | 18.73 | 0 | 0.859 | 8 or 9 | 3.15 | 6, provisional | not computed | not computed |
| (3,2) | 9.227 | 0.52 | 0.730 | 4 | 2.558 | 3 | mode of rate 0.554, not the leading one | trapped |
| (2,1) | 3.940 | 0.51 | 0.550 | 2 | 2.564 | 1 | not computed | trapped |
| (3,1) | 4.580 | 0.70 | 0.682 | 3 | 2.450 | 2 | not computed | trapped |
| (4,1) | 5.15 | 0.78 | 0.758 | 4 | 2.370 | 2 | not computed | trapped |
| (5,1) | 5.65 | 0.83 | 0.805 | 5 | 2.316 | 2 | undefined: meets another multiplier near ε = 0.022 | computation ends as in the trapped cases |
| (6,1) | 6.08 | 0.86 to 0.87 | 0.84 | 6 | 2.275 | 2 (next: 0.96 to 0.975) | mode of rate 0.473 | the same |
| *self-similar K = 1/3* | – | 0.577 | 1/3 | 0 | none (shift 2/3) | 0 | shift | trapped (closed form) |
| *self-similar K = 0.576* | – | 0.759 | 0.576 | 1 | 1.064 | 1 | shift | trapped |
| *rotating wave, complex field* | constant geometry | – | 0.397 | 3 | 2.583 | 1 | leading mode | not considered |

**Resolution and confirmation.**

| item | grids | second discretization |
|---|---|---|
| solution 1, background and spectrum | 40×48, 48×64 (2.6769, 2.6740); element grids | linearization by independent code (REVIEW_RETURN_MAP 1.1) and by discontinuous elements (BACKREACTION_SIGN 1.4). Both use the stored background |
| solution 2 | 192×96, 320×162 | the same discontinuous elements: 2.8774 |
| solution 3 | 320×127, 400×185 | leading rate: two grids. Period confirmed by an external repository (LADDER 6.1) |
| solution 4 | two grids; a third diverged (LADDER 6.1.1) | none |
| solution 5 | the residual of the background does not vanish (LADDER 6.1) | none |
| (2,1), (3,1), (4,1), (3,2) | polynomials with 72, 96, 128 nodes for the rates | backgrounds in two formulations (STABLE_NAKED 4.3) |
| (5,1); (6,1) | two or three grids | backgrounds: residual 1.7·10⁻² in the second formulation; (6,1) not confirmed (0.12) (INDEX_FORMULA 3.3) |
| amplitude branch | solutions 1 to 4: two grids or more, 161 to 401 values of ε | **solutions 1 and 2 only** (BACKREACTION_SIGN 1.4). (3,2), (5,1), (6,1): one grid |
| K = 1/3 | several | independent code, closed-form background (BRIDGE 1.4) |
| rotating wave | 32, 40, 56 nodes | none; agrees with the published exponent (PUMP 2.5) |

*Further observations.* In solutions 1 to 4 every multiplier of rate above 1 is real and has the sign of the multiplier of φ (PERIODIC_INDEX 3.5). In 4,598 random collapsing data the late blueshift agreed with K = 1/3, and no other attracting limit was seen (STABLE_NAKED 4.1). *Selection:* most echoing solutions were found at collapse thresholds or by iteration from such solutions (PUMP 4).

---

## 5. Refuted or blocked routes

| no. | route | refuting fact | source, level |
|---|---|---|---|
| 5.1 | N as an oscillation or winding count of the time-translation mode | the mode has 2 central zeros per period for seven solutions with N = 1 to 5 | R1 3.2; INDEX_FORMULA 4; [B], num |
| 5.2 | N as a function of κ | N is not monotone in κ | R1 3.3; [C], num |
| 5.3 | threshold argument: ordered outcomes make Z a threshold | order permits an interval of naked amplitudes of positive length | R1_CERT 4.2; [C] |
| 5.4 | certified computation over a class | *blocked, not refuted:* no bound on the period or central gradient is known; one bounded class needs an estimated 10⁵ to 10¹⁴ boxes | R1_CERT 2.5, 3.3; [C] |
| 5.5 | pointwise sign of the response to the convexity defect D | negative at some phase for solutions 3, 4, 5, (5,1), (6,1), and for optimized profiles | REVIEW_RETURN_MAP 2.3; [C], num |
| 5.6 | amplitude gain above 1 implies a mode | K = 1/3 has gain e^{2t/3} and N = 0 | RETURN_MAP 3.1; review 1.5; [B] |
| 5.7 | the retained mass fraction increases with the amplitude | it decreases on intervals of s for solution 1 | RETURN_MAP 3.3; review 1.5; [B], num |
| 5.8 | the linearized two-ray identity gives a sign | both sides change sign between solutions | RETURN_MAP 2.4; review 1.5; [B] |
| 5.9 | sign of q over finitely many periods | each response on a finite interval can be continued by zero | NO_MODE Proposition 1; [C] |
| 5.10 | laws on C alone | all of them are consistent with "no mode" | RADIATED Proposition 3; [C] |
| 5.11 | the cone "more mass at every radius" is invariant | q becomes negative within one basic period, solutions 1 to 3 and K = 1/3 | NO_MODE 4.2; [C], num |
| 5.12 | Christodoulou's rough perturbations excite the mode | they vanish inside C (3.14) | BRIDGE 2.1; [C] |
| 5.13 | the partner of the shift is a mode of rate 1+κ | not an eigenvalue for K = 1/3, solutions 1 and 2 | BRIDGE 2.2; [C], num |
| 5.14 | parametric pumping by the pulsating geometry | the averaged operator grows at 71 % to 81 % of the leading rate; the rotating wave has constant geometry | PUMP 2.3, 2.5; [C], num |
| 5.15 | the rate increases along the amplitude branch | slope at ε = 1: −0.56, −2.5, −5.7 for solutions 2, 3, 4 | AMPLITUDE_BRANCH 3.2; [C], num |
| 5.16 | Krein signature prevents a crossing of rate 0 or 1 | the pairing is symmetric about rate 1, and flux through C moves simple multipliers across it | AMPLITUDE_BRANCH 4.2; BACKREACTION_SIGN 2.5; [B] |
| 5.17 | each crossing of rate 1 is outward, or the count N₁ increases in ε | periodic systems with L1 to L4; one step in solution 4 | PERIODIC_INDEX 3.3; BACKREACTION_SIGN 2.4, 2.5; [B], num |
| 5.18 | a monotone Maslov-type index counts modes | it changes by 2 to 34 while N₁ = 0 | PERIODIC_INDEX 3.2; [C], num |
| 5.19 | parity of the count at rate 1 | N₁ = 4 for solution 3 | PERIODIC_INDEX 3.5; [C], num |
| 5.20 | "untrapped implies N odd" from interior and exterior data in general | in the SU(2) sigma model untrapped solutions have N = 0, 1, 2, and N is constant where the exterior changes | PARITY 5; [A], num |
| 5.21 | mode ⇔ spectral radius of 𝒦(λ) ≥ 1 | solutions 2 (λ = 3) and 4 (λ = 4): radius above 1, no mode | PERIODIC_INDEX 4.3; [C], num |
| 5.22 | limit sets are simple because the data are functions of one variable | for rough interiors every bounded central history occurs | ROUND_SMOOTH 4.2; [C] |
| 5.23 | N ≥ 1 on all periodic orbits excludes an attractor | solenoid | R1 4.1; [C] |
| 5.24 | infinitely many near-threshold stages have empty interior | generic orbits of x ↦ 2x mod 1 have this property | R2_STAR 4.2; [C] |
| 5.25 | an open basin contradicts density of good rough data | the two hold in topologies with no common open set | PARITY 4.1; EXIT_ECHO 7.1; [C] |
| 5.26 | continuation from the stable untrapped sigma-model solution | the family ends at positive coupling of the potential, before the scalar field | STABLE_NAKED Theorem 1; [B] |

---

## 6. Controls

| control | facts | consequence for a proof |
|---|---|---|
| **K = 1/3** (GROWTH_A Theorem 5, GROWTH_B 4; [A]) | N = 0, regular center, κ < 1, L1, L2, L4, L5, positive amplitude response; drift, f = 8/3, trapped exterior | A zero-drift proof must use c₀ = 0 or a consequence such as "f < 0 somewhere". A general proof must use the exterior, or the time dependence of Z |
| **Finite-dimensional periodic systems** (PERIODIC_INDEX 2; [C], num) | dimension 4; L1 to L4, 3.7, κ < 1, zero drift, energy of L₀ positive; no growing physical mode. Two stored examples are described there | L1 to L4 with 3.7 do not suffice. A proof must use a fact that these systems lack. That report names the transport equation inside C, the infinite dimension, and the origin of L₀ and b in one profile h. It does not prove that these suffice |
| **Rotating wave** (PUMP 2.5; [C], num) | complex field, constant geometry, N = 3; the amplitude branch is nearly that of solution 1 | An argument that needs time-dependent geometry in every frame does not explain this growth. The solution lies outside the real model, so it does not restrict a proof that uses a real field |
| **Self-similar K = 0.576** (PUMP 2.2; [C], num) | N = 1, but the amplitude branch ends at the shift | 2.7 is not necessary for instability |
| **SU(2) sigma model** (ledger 3.1; [A], num for the count) | stable, smooth, untrapped self-similar solution | A proof must contain a step that uses the scalar field equation. L1 and L2 have not been derived there, so it is unknown which of them fail |

---

## 7. Three questions on inputs that have not been used

"Not used" means: not a hypothesis or a step in any proof attempt of the eleven runs. Each input is mentioned in the file named.

**7.1 A bound on the variation of the wave energy.** Without constants the energy of L₀ is
P₀ = 2∫₀¹(B−x)τ²dx + Var_{2x dx}(ψ̄),
so transport gives ∂_tP₀ = 2∫₀¹B_tτ²dx. In the systems of Section 6 the only possible source of growth against damping is ∂_tP (PERIODIC_INDEX 1.2, 2.4).
> *Question.* Let H be the time after which φ changes sign. Is there c₁ > 0 such that every four-dimensional system of PERIODIC_INDEX 2.1 that satisfies 3.7 and |∂_tP₀| ≤ cP₀ with cH ≤ c₁ has physical rate ≥ 0? If so, is c₁ > 6.8, and does the statement hold for the true operators?

*Why it is not excluded.* Solution 1 satisfies the bound with cH = 6.8. Each of the 22 stored examples needs cH > 38. No search with the bound imposed was made. *Limits.* The bound fails for solutions 2 and 3, where B < x at some points. There |∂_tP₀| ≤ 0.93·2∫(1−x)τ²dx holds, and it is not known whether this weaker bound suffices. The full energy is P = P₀+b, and b also varies; the question asks if 3.7 and the other laws control that part. The control K = 1/3 is consistent, since the systems have zero drift.

**7.2 The exterior.** No step of the eleven runs uses it (REVIEW_RETURN_MAP 2.2; PERIODIC_INDEX 5.1). Criteria 2.8 to 2.10 need f < 0 somewhere. This is automatic only for zero drift.
> *Question.* Let Z be smooth, self-similar or echoing, with regular center and θ² ≥ ζ² on all of C. Must its smooth exterior contain a trapped sphere?

A positive answer would supply "f < 0 somewhere" for every solution in the general problem. A lower bound for q would still be missing.

*Why it is not excluded.* All smooth self-similar solutions satisfy θ² > ζ² and are trapped (R1 Theorem S, [B]). By L3 the hypothesis forces θ to have one sign. If θ ≥ 1, θ′ ≤ (1+a)θ(θ²−1), and κ < ½ on C, trapped spheres do form (SMOOTH_NAKED Theorem 2; REVIEW_SMOOTH_NAKED 2.4; first part [B], trapped spheres [C]). Entry 5.20 concerns parity in another model and not this implication. *The regular center is necessary.* Cone data ζ = −(m₀+√2A cos(2πt/P)), P = 3.4454, A = 0.1, m₀ = 0.005 give θ between 0.42 and 0.58 and f ≥ 0.17 (computed for this document, num). Here |⟨ζ⟩|/⟨ζ²⟩ = 0.5, and the exterior is untrapped below the critical ratio 1.0007 (SMOOTH_NAKED 3.4, num). So an argument on C and its exterior alone fails. For (2,1), (3,1), and (4,1) the sign of f was not computed. For (5,1) and (6,1) its minimum is −0.002 and −0.027, so the hypothesis fails there narrowly (REVIEW_RETURN_MAP 1.3).

**7.3 The long-period regime.** For zero drift the periods 3.45, 7.70, 11.32, and 15.01 suggest that no bound on P exists. Near the state a = 1, θ = 1, ζ = −1 the linearized flow is explicit: δθ(t) = e^{t}e^{3tJ}δθ(0) with J the average over the ball. It preserves the cone δθ ≥ 0, and elements grow at least like e^t (R1 Theorem 2, [C]).
> *Question.* Let Z_n be zero-drift echoing solutions with P_n → ∞ and P_n(1−κ_n) bounded. Does the linearized flow across one sign change of θ, including the reflection at the center, map the cone δθ ≥ 0 into δθ ≤ 0 on the next interval, up to a relative loss bounded independently of n?

A positive answer, with invariance on the intervals between sign changes, would give N₁ ≥ 1 for all large n. The remaining zero-drift solutions would have bounded period, and R1_CERT Theorem 4 would leave the central gradient as the only unbounded number.

*Why it is not excluded.* The invariant cone comes from the explicit background and not from L1 to L4. K = 1/3 has no interval near this state. The counts of Section 5 are not used. *Earlier contact.* R1 3.5 and R1_CERT 2.5 name the missing passage. MODECOUNT derives formally a condition J_ν(Z) = 0 with rates 1+ν log(2+√3)/H, whose values lie below the computed rates of solutions 2 to 4 by 0.14 to 0.34 on average ([C], formal). Neither was used in a proof. *Limit.* The existence of such a sequence is not proved.

---

## 8. Vacuum counterparts of Section 3

| item | vacuum counterpart | status |
|---|---|---|
| L1 | symplectic form with pairing λ ↔ 2−λ and shear flux through N_O | **exists** (ledger 2.2 (a), [B]) |
| L2 | on one generator, the Raychaudhuri part is minus a variance with weight 𝓚 | **missing** as a form of the linearized flow. 𝓚 changes sign on Kasner (−1,2,2)/3 for the sections t = const (BACKREACTION_SIGN 3, [C]) |
| L3 | coordinate modes; net shear flux on sections of N_O | modes: removed by the quotient X_k (**exists**, [B]); their rates in wave gauge can exceed 1 (5/3, 2). Sign change of the flux at an echoing vertex: **missing** |
| L4 | linear response of a quasilocal mass on N_O | **missing**; this mass is not gauge invariant (VACUUM_BRIDGE 2), and the sign with amplitude is open on one cone (REVIEW_RETURN_MAP 3.3) |
| L5, 3.6 | essential rate ω(k) = sup_μ{1−(k−½)(1−κ_μ)} on X_k for every real k; smooth eigenvectors above it | **exists** under (H1), (H2) (REVIEW_VACUUM_BRIDGE S1, [B]). At k = 1 it is (1+κ̄)/2, κ̄ = max κ_μ |
| 3.7 | needs an explicit density G | **missing** |
| 3.8 | on one generator the outgoing expansion at fixed area density decreases with the shear amplitude | **partial** (REVIEW_RETURN_MAP 3.3, [C]); for the mass: **missing** |
| 3.9 | needs L4 | **missing** |
| 3.10 | needs an amplitude scaling compatible with the constraints | **missing** |
| 3.11 | comparison of separation exponents on nested ingoing cones | **missing** (R2 6) |
| 3.12 | corrected rate ≤ 1 at attracting generators with nonzero exponents; equality not excluded | **partial** (ledger 5.7 (c), [C]). Absence of trapped rays does not follow from a regular center alone (ledger 5.9 (c)) |
| 3.13 | bound of the gap by the period | **missing** |
| 3.14 | perturbations that vanish in the past of the vertex excite no mode above ω(k) | **exists** for N_O of class C² (REVIEW_VACUUM_BRIDGE S3, [B]) |
| 3.15, 3.16 | energy count for homothetic vertices | **missing**; the flux through N_O has no fixed sign at nonflat homothetic vertices (BACKREACTION_SIGN 3.3, citing TWO_PLUS_TWO) |
| 2.3, 2.4 | perturbations without linearized shear on N_O | **missing**; outline only (PERIODIC_INDEX 5.2) |
| m = 0 | N > m | additional requirement in vacuum |

---

## 9. Corrections, and limits of this document

- **Ledger, last addition.** "Four echoing solutions … two discretizations" is accurate for two grids. A second discretization exists for solutions 1 and 2 only, and it shares the stored backgrounds.
- **Levels lowered to [C]** relative to the ledger's additions: 2.2, 3.6, 3.14, and 3.16. Each was stated first in a review or in a second report, and I found no later check.
- **PERIODIC_INDEX 5.2** calls the vacuum energy norm open. REVIEW_VACUUM_BRIDGE S1 covers it (k = 1).
- **NAKED_MODE and PUMP** give "7 or more" modes for solution 4. LADDER 1.5 gives 7 on two grids and does not resolve rates below 0.2.
- I read the listed reports in full, and EXIT_ECHO, INDEX_FORMULA, LADDER, MODECOUNT, SMOOTH_NAKED, and their reviews in part. I derived no theorem again. The only new computation is the cone example in 7.2. I made no literature search and claim no novelty. This document has no second reader.

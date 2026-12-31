# Referee report and completion: RETURN_MAP.md (2026-12-31)

One referee (AI), one session. The referee did not write RETURN_MAP.md. **The repairs and all statements marked "new here" have one reader.**
Scripts and logs: `review_return_map/`. Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1. Notation of RETURN_MAP 1.1.
Levels: **PROVED** (argument here, from named inputs, not refereed); **NUMERICAL** (double precision, no enclosure); **OUTLINE**; **CONDITIONAL**; **OPEN**; **REFUTED**.
[RM] = RETURN_MAP, [EE] = EXIT_ECHO, [REE] = REVIEW_EXIT, [R1], [R2], [IND] = INDEPENDENT.

**Link to WCC/SCC.** Weak censorship for generic smooth data needs a reason why a collapse with an unenclosed tip has a growing perturbation. [RM] proposes one in the round model: the sign of a mass response. This file checks that reason and tries to prove the missing sign. It gives nothing on strong censorship.

## 0. Verdict

**One line: the mechanism is sound after repair. The sign is proved on one cone only, for every profile. It is not proved along the evolution, for any class of echoing solutions. So the model stability statement for echoing solutions does not close.**

| no. | statement | level |
|---|---|---|
| 0.1 | Identities A and B, the mass fraction e^{−H}, and Lemma 1 (i) hold. An independent code agrees at two resolutions | PROVED, NUMERICAL (1.1) |
| 0.2 | Theorem 2 holds after repair. "Growing or neutral" is not sufficient for the exit theorem. With an exponential lower bound on the response, or with shift coefficient c ≠ 0, the conclusion is "growing" | PROVED (1.2, 1.3) |
| 0.3 | **Lemma 1 (ii) is extended (new here).** θ²−ζ² is positive somewhere on the past cone of *every* nonflat echoing solution. It is negative somewhere for *every* solution with zero drift; the symmetry φ → −φ is not needed | PROVED (1.3) |
| 0.4 | (M) asks for more than a growing mode. If (M) holds with a growing response, a **positive real** multiplier dominates the response. A condition without sign is sufficient (Theorem 2 (d)) | PROVED (1.4) |
| 0.5 | On one outgoing cone, 1−μ_C is completely monotone in the squared amplitude. So the mass increases and is concave in s², for every profile | PROVED (2.1) |
| 0.6 | The explanation "the sign fails at K = 1/3 because 1−2m/r changes sign" is **REFUTED**. 1−2m/r > 0 on the whole past set for K = 1/3 too, and the exterior does not enter. The sign holds at K = 1/3. What differs is θ²−ζ² | PROVED (2.2) |
| 0.7 | (M) is reduced to one inequality: the accumulated response to the defect D is not below an explicit positive number | PROVED reduction (2.3); inequality OPEN |
| 0.8 | The pointwise form of 0.7 fails: the immediate response to D is negative for some profiles, and at one of about 32 phases for solutions 3, 4, 5, (5,1), (6,1) | NUMERICAL (2.3) |
| 0.9 | (M) itself has no violation on eight echoing solutions, four of them not tested in [RM] | NUMERICAL (2.4) |
| 0.10 | Vacuum: on untrapped sections of the past cones of Kasner (−1,2,2)/3 and g_ε the net shear flux is positive, as at K = 1/3. The test is silent there | NUMERICAL (3.2) |

**Plain meaning.** The idea of [RM] is correct: a pulsating collapse cannot imitate "more mass at every moment" by a change of the light ray. It remains to show that a stronger wave gives more mass at every later moment. At the first moment this is a theorem. Later, the scattered waves can work against it, and we have no proof that they do not win.
**Implication:** one open inequality remains between the mechanism and the model statement for a single echoing solution. **Verdict: good for the mechanism, neutral for the conjecture.**

---

# PART 1. Referee

## 1.1 Identities

Derived again before the comparison.
- *Mass per cycle.* On C, W = 1 and (log(1+a))′ = a−ζ². With μ = a/(1+a): μ′ = μ−(1−μ)ζ². So E = ½e^{−t}μ has E′ = −½e^{−t}(1−μ)ζ². μ is H-periodic, so E(t+H) = e^{−H}E(t). **Holds.** It is the scaling law only, as [RM] says.
- *Identity A.* Linearize (log(1+a))′ = a−ζ² at fixed r on the fixed ray V. δa = (1+a)q gives q′ = (1+a)q−2ζδζ. **Holds** for real modes. (2.2) needs that Q has no zero, as stated.
- *Identity B.* ℓ′ = −ℓL and h′ = N(h) give (ℓ(h))′ = −ℓ(D), D = Lh−N(h). ℓ̂ = e^{λt}ℓ is periodic up to sign. **Holds**, also with drift, since ℓ vanishes on constants if the multiplier is not ±1.
- *Lemma 1 (i).* The ray at distance δσ reaches the radius e^{−t} at the time t+δσ. So q = δσ[(θ²−a)+(a−ζ²)] = δσ(θ²−ζ²). **Holds.** With θ²−a the misfit is 0.64, with θ²−ζ² it is 6e−5.

**Independent numerical check** (`ab.py`: own operators, own right side, complex-step linearization, RK4; only the stored background is shared). Solution 1:

| quantity | 40×48 | 48×64 | [RM] |
|---|---|---|---|
| λ (matrix) | 2.6769 | 2.6740 | 2.6769 / 2.6740 |
| λ from A | 2.6769 | 2.6740 | 2.6740 |
| marginal loss | −1.2910 | −1.2879 | −1.2879 |
| λ from B | 2.6769 | 2.6740 | 2.6740 |
| ℓ(h)/mean, range | 0.74 to 1.28 | 0.74 to 1.28 | 0.74 to 1.28 |
| ℓ(D)/mean ℓ(h), range | 1.33 to 3.87 | 1.32 to 3.87 | 1.32 to 3.87 |
| passed fraction by flux, e^{−H} | 0.17872, 0.17877 | 0.17853, 0.17857 | 0.17857 |
| misfit of Lemma 1 (i) | 4.0e−3 | 6.2e−5 | 2.9e−3 / 3.0e−5 |

- *A defect in the logs that [RM] does not mention.* For solution 1 the matrices show a nonreal pair at rate 0.3225 (grid a) and 0.3367 (grid b), with arguments 0.27π and 0.78π. A true pair would give N = 3. On element grids with 66, 105, and 153 nodes this pair is **absent**; the other growing rates are unchanged (`sweep.py s1el`). So it is an artifact of the global polynomial grid. N = 1 stands. [NUMERICAL]

## 1.2 Theorem 2: what is wrong and what is missing

| place in [RM] | verdict |
|---|---|
| Lemma 1 (ii), both signs | **holds.** Each step checked. Extended in 1.3 |
| "Label shift" | It is the change V → V+δV of the reference ray, at fixed solution. Its rate is 1−κ in this frame. In the frame of central time the shift of u_* (rate 1) takes its place. They are not the same mode; each is zero in the other frame |
| passage from (3.1) of [R1] to the ray V | **gap, repaired.** [R1] (3.1) is a statement on the center in the other frame. Lemma A below avoids the passage |
| "a neutral mode" in the conclusion | includes a Jordan block at the multiplier 1 (as in [R1]). Must be stated |
| last sentence of the theorem, "or a neutral mode with growth faster than bounded" | delete. [RM] says so in the first remark after the proof, and this is correct |
| 4.4: "(M) is true for each solution with N = 1 up to the sign of one number" | **fails as written.** It needs also that the mode response Q has no zero and that the amplitude direction has a component on the mode. Both hold for solution 1 [NUMERICAL] |
| 4.2: remark on drift | correct, now a theorem in 1.3 |

> **Lemma A (one frame is sufficient) [PROVED, new here; input [EE] Lemma 2.1, refereed].** *Let κ < 1 and let all rays inside C reach the center before O ([R2] Corollary 4 gives both). In the label frame the monodromy on C^j([0,1])/constants has essential spectral radius ≤ e^{P(κ−j(1−κ))}. Modulo the shift mode it has the same multipliers in |z| ≥ 1, with multiplicity, as the monodromy of [EE] modulo E_tr.*

*Proof.* The flow is h_t = (B−x)h_x+(G−B)θ/x. The point x = 1 is fixed. There ∂_x(x−B) = 1−a, and the zero-order coefficient is a. So the proof of [EE] Lemma 2.1 applies with the factor exp∫(a−j(1−a)); all other terms gain a derivative. A smooth mode on [0,1] extends uniquely beyond C, because backward rays converge to C and the transport of a high derivative contracts.
For the comparison let ψ be the perturbation at fixed u_*, and d the one at fixed V. Then d = ψ+ρ·(∂_t+x∂_x)Z, ρ = δlog r_C at fixed u. ρ solves ρ′ = (1−a_C)ρ+(bounded functional of ψ). Its homogeneous solution e^{b(t)} gives the shift mode. ψ = E_tr gives d = 0 modulo the shift. So the two quotients are isomorphic, and the evolution commutes with the isomorphism. ∎

## 1.3 The repaired theorem

> **Lemma 1′ [PROVED, new here].** *Let Z be nonflat, self-similar or echoing, with regular center, untrapped up to C, f := θ²−ζ² on C, c₀ = drift, P = period.*
> *(i) f > 0 somewhere. (ii) If f ≥ 0 everywhere, then θ has no zero on C, |ζ| ≤ |θ|, and |c₀|/P = ⟨a|θ|⟩ > 0. (iii) So if c₀ = 0, f takes both signs.*

*Proof.* On C: θ′ = aθ+ζ; ⟨ζ²⟩ = κ > 0; κ < 1 ([R2] Corollary 4); θ, ζ, a are P-periodic.
(i) Suppose |θ| ≤ |ζ| everywhere. If ζ has a zero, let J be a bounded component of {ζ ≠ 0}. At its ends ζ = 0, so θ = 0. But θexp(−∫a) is strictly monotone on J. Contradiction. So ζ has no zero, say ζ > 0. Then θexp(−∫a) increases strictly. By periodicity θ(t)(e^{−κP}−1) > 0, so θ < 0. For w = −θ ≤ ζ: w′ = aw−ζ ≤ (a−1)w. The mean of (log w)′ gives 0 ≤ κ−1. Contradiction.
(ii) Let |ζ| ≤ |θ|. Then |θ′| ≤ (1+a)|θ|. By Gronwall a zero of θ gives θ ≡ 0, ζ ≡ 0, κ = 0. So θ has one sign. The mean of θ′ = aθ+ζ gives ⟨aθ⟩ = −⟨ζ⟩ = c₀/P, since φ′ = −ζ on C. ⟨a|θ|⟩ > 0, since κ > 0.
(iii) If c₀ = 0, (ii) is impossible. ∎

- *K = 1/3:* θ = 1/k, ζ = −k, f = 1/K−K = 8/3. This is the case (ii), with |c₀|/P = K/k = k. **It escapes because it has drift.** The shift mode then gives marginal loss 2/3 in (2.2) of [RM], and λ = 2/3 (exact).
- *Solutions with drift* (`sweep.py`) [NUMERICAL]:

| solution | min f, two grids where available | θ on C | Theorem 2′ applies |
|---|---|---|---|
| (3,2), P = 9.227 | −0.73 (one grid) | has zeros | yes |
| (6,1) | −0.0267, −0.0274 | min abs 0.75 | yes, small margin |
| (5,1) | −0.0019, −0.0020 | min abs 0.72 | sign seen on both grids; the residual on C is ≤ 7e−6, but the background residual between grid times is 0.03 to 0.06. Not certified |
| (2,1), (3,1), (4,1) | not computed | – | open |

> **Theorem 2′ [PROVED; inputs Lemma A, Lemma 1′, [R2] Corollary 4].** *Let Z be smooth, nonflat, echoing, regular center, untrapped up to C, with f < 0 somewhere on C (automatic if the drift is 0). Let ψ be smooth on [0,1], q = q_ψ its response of log(1+a_C) at fixed V and fixed r_C, and c its shift coefficient.*
> *(a) If liminf q > 0, there is a growing physical mode, or a neutral one (Jordan block at 1 included).*
> *(b) If liminf e^{−εt}q > 0 for some ε > 0, there is a growing physical mode.*
> *(c) If c ≠ 0 and q is bounded below at the times t₊+jP, t₋+jP for one phase with f(t₊) > 0 and one with f(t₋) < 0, there is a physical mode with Re λ ≥ 1−κ.*
> *(d) Let f(t₀) = 0. If q(t₀+jP) does not converge for j → ∞, there is a growing or neutral physical mode. If it grows exponentially, there is a growing one.*

*Proof.* By Lemma A, q = c·e^{b}f+τ(a−ζ²)+(physical modes with |z| ≥ 1)+O(e^{−νt}). Constants give 0. b = (1−κ)t+periodic.
(a), (b): Without growing physical modes the third term is O(t^k), and it is absent if there are no neutral ones. If c ≠ 0, q → −∞ along a phase where cf < 0. If c = 0, then q = O(t^k), and without neutral modes q is asymptotic to τ(a−ζ²), which has mean 0. This contradicts (b), respectively (a).
(c): If all physical modes have Re λ < 1−κ and the multiplier e^{(1−κ)P} is simple, the first term dominates and has both signs at t₊, t₋. If that multiplier is not simple, the second generalized eigenvector is a physical mode.
(d): Without physical modes q(t₀+jP) → τ(a−ζ²)(t₀). ∎

- **Is "growing or neutral" enough for the exit?** No. [EE] Theorem 5 needs a physical multiplier with |z| > 1; [REE] 5.4: *"A neutral mode (abs(z) = 1) is not sufficient."* Neutral modes *in addition* to a growing one are permitted. In ONE_EXIT the condition is N > m; here m = 0 (ledger 8.4 (b)), so N ≥ 1. **So (b) or (c) must be used, not (a).** The known solutions satisfy (b) with ε = λ [NUMERICAL].
- **What follows for data.** Z with (b) or (c): the smooth data whose rescaled interior converges to Z are meagre ([EE] Theorem 5). This concerns one echoing limit. General attractors ([R1] 4.3) are not covered.

## 1.4 (M) asks for more than a growing mode
> **Proposition 1 [PROVED, new here].** *Let q_ψ(t+jP) ≥ 0 for all large j at each phase t, and let some physical growing mode contribute to q_ψ. For each phase t at which growing multipliers contribute, let R(t) be the maximum modulus of these. Then z = R(t) itself is a multiplier.*

*Proof.* Σ_j q(t+jP)w^j has, up to a polynomial, nonnegative coefficients. It is meromorphic in a disk of radius > 1. By Pringsheim's theorem 1/R(t) is a singularity, so a pole. ∎
- So (M) fails for a solution whose dominant growing multipliers are nonreal, although it is unstable. (M) for all solutions is a statement of Perron–Frobenius type. (d) of Theorem 2′ asks for less: **no sign, one zero of the net flux, no convergence.**
- "Positive mean against the left eigenvector of the growing mode" cannot replace (M). It presupposes the mode whose existence is to be proved.

## 1.5 The refutations and the other items

| item of [RM] | verdict | check |
|---|---|---|
| 0.4 one-dimensional reduction | holds as an observation | not computed again |
| 0.5 / 3.1 "gain > 1 implies a growing mode" is refuted | **holds** | the shift has rate 1−κ > 0 always |
| 0.6 / 3.2 no switch at K = 1/3 | **holds** | `family.py` run again, output identical; same code, so no independent check |
| 0.7 / 3.3 retained fraction not monotone | **holds** | own code, two grids: phase 0: 4.00e−4 at s = 0.96, 2.26e−4 (2.22e−4) at 0.98; phase ½: 1.40e−5 (1.42e−5) at 0.5, 3.4e−7 (3.8e−7) at 0.7 |
| 2.4 linear two-ray identity gives no sign | **holds** | follows from [R2] (2.1) in fixed σ |
| 2.5 consequences of γ = 1/λ | **hold** as algebra | γ < 1 ⇔ λ > 1 ⇔ concave in the deviation |
| 4.4 cumulative order | the implication holds **only with c > 0**, which [RM] states. c > 0 is not proved | the formula for the change of ∫a dt is correct |
| 5, vacuum form | holds as an aim. "All shifts change the mass with both signs" is not derived | Part 3 |

---

# PART 2. The unproved sign

**(M), exact.** For each smooth echoing Z with zero drift (regular center, untrapped up to C) there are a smooth ψ and ε > 0 with liminf_{t→∞} e^{−εt}q_ψ(t) > 0. Candidate: ψ = h (amplitude).

## 2.1 One outgoing cone: the sign is a theorem
Let K(x) = ∫_x^1θ²dy/y at amplitude 1. At amplitude s:
 (2.1) 1−μ_C = ∫₀¹e^{−s²K(x)}dx.
> **Proposition 2 [PROVED, new here].** *For each smooth nonconstant profile h:*
> *(i) as a function of ρ = s², 1−μ_C is completely monotone. So the mass m_C = ½r_Cμ_C is strictly increasing and strictly concave in ρ.*
> *(ii) q_d = 2∫₀¹Bθδθdx for each perturbation d (δθ = d−d̄), so q_h = 2∫₀¹Bθ²dx > 0.*
> *(iii) pointwise in x: ∂_sB ≤ 0 and ∂_sa ≥ 0.*

*Proof.* From G = g/ḡ(1) and g = exp∫θ²dy/y: 1/(1+a_C) = ḡ(1)/g(1), which is (2.1). Derivatives in ρ give (−1)ⁿ∫Kⁿe^{−ρK}. (ii) The derivative of −log(1−μ_C) is the mean of ∫_x^12θδθdy/y with weight G. Exchange the integrals and use ∫₀^yG = yB(y). (iii) ∂_s log B(x) = −2s(E_{[0,x]}K−E_{[0,1]}K), means with weight g. K decreases in x, so this is ≤ 0. The same with K relative to x gives ∂_sa ≥ 0. ∎ *Check* (`onecone.py`): (ii) to 5e−12; (iii) on 2000 random profiles, violations below 4e−7, the level of the quadrature error.

- **Neither the exterior nor the sign of 1−2m/r enters.** On an outgoing cone with regular center that reaches C, 1−2m/r = ḡ/g > 0 always.
- By compactness of one period, q_h ≥ δ₀ > 0 at all phases of Z.

## 2.2 Why K = 1/3 does not fail at this sign
- Proposition 2 holds for K = 1/3. Along the evolution its response is positive too (rate 2/3, [RM] 3.2). Identity B reads 2/3 = ⟨ℓ(D)⟩/⟨ℓ(h)⟩, so D has the same sign relation there.
- Trapped spheres of K = 1/3 lie at r/r_C ≥ 1.0887. The flow on [0,1] does not see them.
- So "untrapped up to the future cone" enters **nowhere** in (M) or in Theorem 2′. *If (M) is true for zero drift, each zero-drift echoing solution has a growing mode, naked or not.*
- **The control escapes only through Lemma 1′ (ii), that is, by its drift.**

## 2.3 Along the evolution: reduction and first failing line
Let d(t) be the linear evolution of h(t₀). Since h′ = N(h) = Lh−D,
 (2.2) d(t) = h(t)+∫_{t₀}^tS(t,s)D(s)ds, **q(t) = q_{h(t)}+∫_{t₀}^tq_t[S(t,s)D(s)]ds**, q_{h(t)} ≥ δ₀.
> **Corollary [PROVED].** *If the integral in (2.2) is ≥ −δ₀+δ₁ with δ₁ > 0 at all late t, then liminf q > 0, and Theorem 2′ (a) applies. If it is ≥ c₁e^{εt}, (b) applies.*

**First failing line: a lower bound for the integral in (2.2).** What I tried:
1. *Sign of D.* D = (∂_sB)h_x+θ∂_s(Ba)/x. ∂_sB ≤ 0, but h_x and θ oscillate. So D has no pointwise sign.
2. *Immediate response q[D] = 2∫Bθ(D−D̄)dx.* Positive in 20,000 random profiles (minimum 0.002 of q_h). **Adversarial minimization gives −0.37 q_h** at a_C = 0.39 (one grid, eight cosines). So no one-cone inequality q[D] ≥ 0 exists [NUMERICAL]. The random test alone would have given a false statement (ledger 7.1).
3. *Kernel along the solutions:* sign of q_t[S(t,s)D(s)], about 32 insertion phases, 3 basic times:

| solution | immediate response, range | phases with a negative response at some t ≥ s |
|---|---|---|
| 1, 2, (3,2) | 0.072 to 2.17; 0.012 to 3.57; 0.051 to 3.83 | 0 |
| 3 | −0.155 to 3.91 | 1, during about 1 % of the times |
| 4 (two grids) | −0.263 to 3.98 | 1 |
| 5 (two grids) | −0.185 to 3.99 | 1 |
| (5,1), (6,1) (two grids each) | −0.086 to 3.79; −0.094 (−0.099) to 3.78 | 1 |

 So a proof by a pointwise positive kernel is not possible for solution 3.
 *The accumulated integral in (2.2)* (`integral.py`, about 32 start phases, 2 basic times): nonnegative for 1, 2, (3,2). For the others it is negative for one or two start phases, during at most 1.8 % of the times. Its minimum is −0.010, −0.047, −0.061, −0.005, −0.006 for 3, 4, 5, (5,1), (6,1), against δ₀ = 0.37 to 0.43. So the inequality of the Corollary holds there with a margin, and the stronger form "integral ≥ 0" is false at early times.
4. *Differential form.* q′ = (1+a)q−2ζδζ. A sign of q follows if 2ζδζ ≤ (1+a)q. No bound of δζ is known. This is the same open line as in [RM] 2.1.
5. *A general order.* Not available: for general data the mass at fixed (r,V) falls with s (1.5), and [IND] 2.5 refutes the fixed-radius order for added content. **So a proof of (M) must use periodicity of Z.** I found no step that does.

## 2.4 Further tests of (M) [NUMERICAL] (`sweep.py`)
Amplitude direction, 8 or 9 start phases, 4 basic times. Solutions 1, 2, 3 (H = 1.72, 3.85, 5.66), and new: 4, 5 (H = 7.51, 9.37), (3,2), (6,1); again (5,1). Two grids for 4, 5, (5,1), (6,1).
- q > 0 at all times for all eight. The minimum is the start value, except for a change of 0.01 in one case. The start values are 0.35 to 1.14.
- The dominant multiplier is real and positive in each case, as Proposition 1 requires. Rates of 4, 5, (3,2), (6,1): 3.212, 3.15, 2.558, 2.275.
- *Limit:* each of these solutions has N ≥ 1. No test on a solution with N = 0 and zero drift is possible, since none is known. Background residuals between grid times reach 0.37 for one grid of solution 5.

## 2.5 The conditional theorem
> **Theorem 3 [CONDITIONAL on (M)].** *Assume (M). Let Z be a smooth echoing solution with regular center, untrapped up to C, drift 0. Then Z has a growing physical mode, and the smooth spherically symmetric data whose rescaled interior converges to some such Z are meagre in C^∞.*

*Proof.* κ < 1 and the ray condition: [R2] Corollary 4. Both signs of f: Lemma 1′ (iii). (M) with Theorem 2′ (b): a multiplier with |z| > 1 that is not the coordinate one, in the frame of [EE] by Lemma A. [EE] Theorem 5 with its repaired inequality ([REE] item 12). m = 0 in the model. Neutral modes may be present. ∎

| hypothesis or limit | status |
|---|---|
| (M) for unknown Z | **OPEN**, first failing line in 2.3 |
| drift 0 | needed for Lemma 1′ (iii). With drift, "f < 0 somewhere" is an added hypothesis |
| drift and f ≥ 0 | not covered. K = 1/3 is there, with N = 0. No statement without a further condition can hold for this class |
| untrapped exterior | not used |
| limit sets that are not one echoing orbit; (α′), (β) of ledger 8.7 | not covered |

**Drift (task iv).** Theorem 2 extends to each solution with f < 0 somewhere. By Lemma 1′ (i) the positive sign is automatic, so this is the only condition. For untrapped solutions with drift nothing is known that forces it.

---

# PART 3. Vacuum

## 3.1 Statement
N = past cone of an echoing vacuum vertex, S_t = sections of N adapted to the scaling, L outgoing and L̲ ingoing null normal.
 f_vac(t) = ½[⟨|χ̂|²⟩/⟨½trχ⟩²−⟨|χ̲̂|²⟩/⟨½trχ̲⟩²], ⟨⟩ = area mean. In the round model |χ̂|² is replaced by 2(Lφ)², and f_vac = θ²−ζ².
> **(V) [OPEN].** *Let g₀ be an echoing vacuum vertex, regular center, metric smooth across N, not enclosed, with (H1), (H2), (H3′) of ledger 3.10, 5.9. Let 𝔤 be the finite-dimensional space of coordinate modes (moves of the vertex and of N). Suppose (V1): each nonzero element of 𝔤 with positive rate changes the Hawking mass of the sections of N, at fixed area, with both signs in each period. Suppose (V2): one smooth solution of the linearized equations has a response ≥ ce^{εt}, c, ε > 0. Then a growing mode exists that is not in 𝔤.*

- The implication (V1) ∧ (V2) ⇒ growing mode is the argument of Theorem 2′ (b). It needs the spectral theorem (ledger 5.9 (a), in the echoing form) and sections for which the mass response is a bounded functional [OUTLINE].
- **It is not sufficient for the exit.** That needs N > m (ledger 3.10), and (V) gives N ≥ 1 modulo gauge. The elements that come from Killing fields of g₀ must be counted.

## 3.2 Test on exact vertices [NUMERICAL] (`vac.py`, 120 and 240 points)
Invariant sections of N for g_ε = F(ε,0); "optimized" = section with trχ > 0 everywhere (EXACT_CATALOGUE 4).

| ε | min trχ | normalized outgoing shear | normalized ingoing shear | f_vac |
|---|---|---|---|---|
| 0 (Kasner (−1,2,2)/3) | 0.890 | 16.20 | 0.067 | **+8.07** |
| 0.3 | 0.884 | 15.07 | 0.073 | +7.50 |
| 1 | 0.817 | 10.28 | 0.137 | +5.07 |
| 2 | 0.671 | 7.24 | 0.334 | +3.45 |
| 3 | 0.502 | 6.47 | 0.599 | +2.94 |
| 5 | 0.279 | 7.29 | 1.171 | +3.06 |

- The sign is positive, as at K = 1/3 (8/3), and all these vertices are hidden. **Consistent with the expectation.**
- *Part of this is automatic.* For each homothetic vertex f_vac on invariant sections is constant in scale. So (V1) fails for the scale-compatible shift, and the test is silent for every homothetic vertex. The computed content is the value of the sign only.
- For c ≠ 0 the sign is constant by the same argument. For small c it is positive by continuity. The value for larger c was **not computed**.
- *A difference from K = 1/3:* Kasner (−1,2,2)/3 has N = m = 3 growing modes, and K = 1/3 has N = 0. So the criterion is silent at an example that does have growing modes. It is sufficient and not necessary.
- No unenclosed vacuum vertex and no echoing one is known, so (V1) has no positive test.

## 3.3 Amplitude in vacuum
- *One generator, one cone [PROVED].* Let ϕ² = area density along a generator, Σ² = |χ̂|²/(½trχ)². Raychaudhuri's equation ϕ″ = −½|χ̂|²ϕ gives d log ϕ′/d log ϕ = −½Σ². Multiply Σ by s as a function of log ϕ. Then log ϕ′ changes by −½(s²−1)∫Σ²d log ϕ. **So the outgoing expansion at fixed area density decreases with the amplitude, without exception.** This is the analog of the factor g in (2.1).
- **First missing step.** The Hawking mass contains also trχ̲. Its equation along L has the source −2K_Gauss+2div η+2|η|² (signs depend on the convention). The torsion η is not free: it follows from angular derivatives of the shear and of trχ. So the mass is not an explicit functional as in (2.1). *Missing already on one cone: the sign of d/ds of the Hawking mass at fixed area, for strong shear.* At second order about flat space the mass is a positive quadratic form in the shear, so the sign holds there [standard, not rederived].
- *Second missing step:* the evolution, as in 2.3. *Third:* (V1) for all elements of 𝔤. Lemma 1′ uses one ordinary differential equation, θ′ = aθ+ζ, for one function on C. In vacuum the shear has two components and depends on the angles.
- Ledger 4.3 (c) excludes an order of the polarizations. It does not exclude the amplitude.

---

# 4. Conclusion

| question | answer |
|---|---|
| Is the mechanism sound? | **Yes, after repair:** Theorem 2′, one frame, exponential lower bound for "growing" |
| Is the sign proved, in which class? | On one outgoing cone: for all smooth profiles (Proposition 2). Along the evolution: **for no class of echoing solutions** |
| Does the model stability statement for echoing solutions close? | **No.** It closes for zero drift given (M). It stays open for drift with θ² ≥ ζ² on C also given (M) |
| Vacuum | stated with two hypotheses; the first missing step is on one cone (3.3) |

**Next step with a definite output:** use Theorem 2′ (d) in place of (M). One needs a smooth ψ whose response at one zero of the net flux does not converge. It needs no sign and no order.

## 5. Weak points of this file
| place | risk | check |
|---|---|---|
| Lemma A, isomorphism of the quotients | a resonance λ = 1−κ could change multiplicities | only quotients by the coordinate modes are compared, and the Jordan case is treated in Theorem 2′ (c). A second reader should write the equation for ρ in full |
| Lemma 1′ (i) | sign of θ relative to ζ | K = 1/3 (θζ = −1, f = 8/3) is consistent. All eight solutions have max f > 0 |
| 3.2 normalization | sections with mean trχ < 0 make the squares lose the sign | only sections with trχ > 0 are used in the table |

## 6. Files and limits
- `ab.py 40 48 nonlin`, `ab.py 48 64 nonlin`: `ab_40.log`, `ab_48.log`. `sweep.py`: `sweep_a.log`, `sweep_b.log`. `integral.py`, `integral.log`, `onecone.py`, `vac.py`, `family_rerun.log`. Maximum memory measured: 0.36 GB (`sweep.py` on solution 5). Not measured: `onecone.py`, `family.py`, and `integral.py` (the same matrices as `sweep.py`). At most two processes ran at a time, each for less than 10 minutes. No checkpoints were needed.
- *Errors of mine, corrected:* the first sweep did not rescale the growing vector, and the complex step left its linear range. The logs of that run were deleted, and no value from it is used. The first form of the pointwise check in `onecone.py` used unresolved profiles.
- `sweep.py` and `vac.py` reuse project solvers (`ladder/full.py`, `third/dss.py`, `exact/cone_eps.py`). They are not independent of them. `ab.py` is.
- *Read:* ESTABLISHED_2, RETURN_MAP, R1, R1_CERT, R2, EXIT_ECHO in full; NAKED_MODE, STABLE_NAKED, SHARP2, INDEPENDENT, REVIEW_ONE_EXIT, REVIEW_EXIT, FAMILY, EXACT_CATALOGUE in part. **R2_STAR and GROWTH_B were not opened; GROWTH_B and [ND] enter only through [R2].** No literature search was made. **No claim of novelty.**
- No existing file was changed. No git command was run.

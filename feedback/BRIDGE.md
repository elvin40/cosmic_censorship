# Bridge from rough to smooth instability: referee report on RADIATED.md and test of Christodoulou's mechanism (2026-12-31)

One referee and author (AI), one session. The new statements here have no second reader. Scripts and logs: `bridge/`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1. Notation of RADIATED.md 1.
Levels: **PROVED** (argument here or checked here, from named inputs), **CITED**, **NUMERICAL** (double precision, no enclosure), **OUTLINE**, **OPEN**, **REFUTED**.
[RAD] = RADIATED, [NM] = NO_MODE, [RRM] = REVIEW_RETURN_MAP, [EE] = EXIT_ECHO, [CL] = CSIGMA_LINEAR, [RC] = REVIEW_CLAIMED, [C99] = Christodoulou, Ann. of Math. 149 (1999).

**Link to WCC/SCC.** Weak censorship for generic smooth data needs that each collapse with an unenclosed tip is unstable under smooth perturbations. [C99] proves instability under rough perturbations in the round model. This file asks if the rough result gives the smooth one through the essential growth rate. It does not. The file proves why, for each background of the class. It gives nothing on strong censorship.

## 0. Results

**One line: Theorem 1 of [RAD] holds. The bridge does not carry Christodoulou's mechanism: his perturbations have rates ≤ ρ_p < 1 and never above, and the partner of the shift with rate 1+κ is not a mode.**

| no. | statement | level |
|---|---|---|
| 0.1 | [RAD] Theorem 1 holds. The bound is an equality: the essential growth rate on L^p is exactly ρ_p = κ+(1−κ)/p | PROVED (1.1, 1.2) |
| 0.2 | [RAD] Theorem 2 and Corollary 1 hold. The adjoint statement (4.1) holds as an identity. The reading "so the response has rate 1+κ" is wrong | PROVED (1.3, 2.2) |
| 0.3 | K = 1/3, independent code with a closed-form background: no response rate above 1; the rates agree with the local formula | NUMERICAL (1.4) |
| 0.4 | **Proposition A.** A perturbation that vanishes inside C has growth rate ≤ ρ_p on L^p for every p > 1. It excites no mode. [C99] uses only such perturbations | PROVED (2.1) |
| 0.5 | **Proposition B.** The left eigenvector of a mode with rate λ > 1 vanishes at C, to the order (λ−1)/(1−κ) in the averaged sense stated there. So perturbations near C are the ones that such a mode sees least | PROVED (2.3); NUMERICAL check |
| 0.6 | **Theorem C.** For rates above max(ρ_p, 1−κ): "one L^p perturbation grows at this rate", "one perturbation in C_c^∞((0,1)) does", and "a smooth physical mode exists" are equivalent. So roughness adds nothing above ρ_p | PROVED (2.4) |
| 0.7 | The rate 1+κ belongs to no coordinate mode. For K = 1/3 and for solutions 1 and 2 it is not an eigenvalue. If it is one, the mode is physical | PROVED; NUMERICAL (2.2) |
| 0.8 | "The adjoint identity, κ < 1, a regular center, and an untrapped interior give an L^p response above rate 1" | **REFUTED** by K = 1/3 (2.5) |
| 0.9 | Vacuum: for data in H^k, k > ½+sup 2\|κ_μ\|/(1−κ_μ), the essential rate below 1 is already in the ledger's reviewed estimate. For the energy norm it is open | from [CL], [RC] (3) |

**Plain meaning.** Christodoulou changes the wave outside the last light ray, with a jump at that ray. The jump grows, but slower than the collapse shrinks. This growth is the same for every collapse, also for stable ones. So it carries no information about a smooth growing disturbance. A smooth growing disturbance is decided by the region inside, away from the last ray.
**Implication:** one cannot obtain the smooth instability from the rough theorem by this route. **Verdict: good for Theorem 1, bad for the bridge, neutral for the conjecture.**

---

# PART 1. Referee

## 1.1 Theorem 1: statement and proof
**Operator.** ψ = δh, h = ∂_r(rφ), on 0 ≤ x = r/r_C ≤ 1, at fixed label V, modulo constants:
 ψ_t = (B−x)ψ_x+((G−B)/x)(ψ−ψ̄)+δB h_x+δ(G−B)θ/x.
No boundary condition is permitted or needed. At x = 0 the rays leave (B(t,0) > 0). x = 1 is characteristic. Growth rate of the essential spectrum = log(essential spectral radius of the period map)/P.

| step | verdict | check |
|---|---|---|
| terms other than (B−x)ψ_x+((G−B)/x)ψ are compact on L^p | holds | Hardy's inequality (p > 1). δlog g = ∫₀^x2(θ/x′)(ψ−ψ̄)dx′ is in W^{1,p}, and W^{1,p}(0,1) embeds compactly in C⁰. (G−B)/x = O(x), so ((G−B)/x)ψ̄ is a norm limit of compact operators |
| Duhamel | holds | the integrand is norm bounded with values in the compact operators |
| weight | holds | at x = 1: (G−B)/x = a_C; ray separation e^{∫(1−a)}. So ‖W_tψ‖_p^p has the factor e^{pκt}·e^{(1−κ)t} |
| all rays | holds | rays that start at distance ≥ d from C leave by the time τ(d) ([R2] Theorem 2). So a ray that is present at time t was within ε(d) of the coefficients at C, except for a time ≤ τ(d) |
| κ < 1 | input | [R2] Corollary 4. One report, no second reader |
| isolated eigenvalues | holds | CITED: r_e(Q) = lim inf{‖Qⁿ−V‖ : V compact}^{1/n} (Nussbaum, Duke Math. J. 37 (1970), quoted as Theorem II.1 in Hennion, arXiv:math/0606680, text read) |
| smooth eigenvectors | holds | {abs(z) > e^{ρ_pP}} is connected, and the resolvents on C^j and L^p agree there. A finite-rank projection maps the dense space C^j onto its range. This holds for every j. *At the center:* no parity condition is needed, since h is a function on a null cone. x ↦ ∫₀^xψ and the other integral terms gain one derivative up to x = 0. *At C:* the rate κ−j(1−κ) decreases with j |
| physical | holds for rates > 1−κ | 1.5 |
| (iii) q | holds | q = 2∫Bθ(ψ−ψ̄)dx is bounded on L^p, uniformly in the phase |

**Wording to add.** (a) S is the period map with the sign −1 if h changes its sign after the basic time. (b) Smoothness of Z on [0,1], C included, is used. So the theorem does not cover the examples of [C94], which have finite regularity at C.

## 1.2 The bound is an equality (new)
> **Theorem 1⁺ [PROVED].** *The essential spectral radius on L^p(0,1)/constants is e^{ρ_pP}.*

*Proof.* Let ψ_ε = ε^{−1/p}·(indicator of 1−2ε < x < 1−ε). ψ_ε → 0 weakly, so Vψ_ε → 0 in norm for each compact V. Sⁿ−Wⁿ is compact. For fixed n and ε → 0, ‖Wⁿψ_ε‖_p → e^{nρ_pP}. So ‖Sⁿ−V‖ ≥ e^{nρ_pP} for each compact V. (Constants change nothing, because the mean of ψ_ε tends to 0.) Use Nussbaum's formula. ∎
- ρ_p decreases from 1 (p → 1) to κ (p → ∞). **So each background, stable or not, has rough perturbations with every local rate below 1.** The unit pulse at C has rate exactly 1 for every Z ([RAD] 2.1; checked: q = 2θ_Ce^t solves (1.2)).
- So 1 is the supremum of what local behavior at C can give. It is not reached for p > 1.

## 1.3 Theorem 2 and the adjoint
- **Theorem 2 (i), (ii): hold.** Steps checked: SR = 1; S\*A ⊂ A; T = (S\*|_A)^{−1}. *One sentence is missing in step 3:* the essential radius of the restriction of R\* to the closed invariant subspace A is not larger than that of R\*. This follows from Nussbaum's formula with the ball measure of noncompactness, which changes by a factor ≤ 2 under restriction. Step 5 is correct, since only finitely many multipliers lie above ρ_{p₂}.
- **Corollary 1: holds.**
- **(4.1) and ω′ = 2ω−(y₁y₂′−y₂y₁′).** In the independent code of 1.4 the second identity holds to 3·10^{−15} to 2·10^{−14} on polynomials of degree ≤ 7 for K = 1/3 (in [RAD]: 1.1·10^{−4}). The corner term of the proof is still not written: OUTLINE with stronger numerical support.
- **What (4.1) does not say:** see 2.2.

## 1.4 Independent check for K = 1/3 [NUMERICAL] (`k13.py`, `k13.log`)
Background in closed form from the flat collapsing universe, with x = s√(2−s), C at s = 1: θ = √3s/(4−3s), B = (4−s)/(3√(2−s)), G = 4(2−s)^{3/2}/(3(4−3s)). Discontinuous Galerkin elements, innermost size 2^{−44}. No project code is used. The law (1.2) holds to 3·10^{−13}.

| perturbation | rate of q, t in 5–10 | 10–20 | 20–30 | 30–40 | expected limit max(2/3, 1/3+2s/3) |
|---|---|---|---|---|---|
| amplitude h | 0.6666 | 0.6667 | 0.6667 | 0.6667 | 2/3 |
| jump at x = 0.999 | 0.8264 | 0.6668 | 0.6667 | 0.6667 | 2/3 |
| (1−x)^{−0.3} | 0.7169 | 0.6829 | 0.6705 | 0.6677 | 2/3 |
| (1−x)^{−0.6} | 0.8023 | 0.7644 | 0.7461 | 0.7378 | 0.7333 |
| (1−x)^{−0.9} | 0.9407 | 0.9292 | 0.9206 | 0.9023 | 0.9333; the last two windows are below it because the grid resolves the pole only down to 2^{−44} |

Rates ≥ 0 of the interior matrix: 2/3 (shift), 0 (constants). There is no rate 4/3 = 1+κ. **The claim "all rates below 1" is confirmed.**

## 1.5 List of the non-physical modes in this frame
The coordinates x = r/r_C and t = −log r_C are fixed by the choice of the ray V. The remaining freedom is: the constant of φ, the choice of V, and the scale.

| mode | vector | rate |
|---|---|---|
| constant of φ | 1 | 0, divided out |
| scale (phase) | h_t | 0 |
| choice of V (shift) | e^{b}χ, χ = h_t+xh_x | 1−κ < 1 |
| choice of central time u_\* (only in the frame of [EE], in place of the shift) | h_T+xh_x | 1 |

No coordinate mode has a rate above 1 in either frame. So each mode with rate above 1 is physical.

---

# PART 2. The bridge

## 2.1 Christodoulou's perturbations in this setting
**His theorem, text read.** *Theorem 4.1:* "Consider the exceptional set E in the space of initial data BV∩L¹ on the real line. Then for each ϑ ∈ E there is a 2-dimensional linear subspace Π_ϑ such that (Π_ϑ∖{ϑ})∩E = ∅." γ = ∫(κ₀−1)dt in his notation is ∫a_C dt here, so γ = κt+O(1).
**His perturbations.** ϑ+λ₁f₁+λ₂f₂, with f₁ and f₂ zero for s < 0, f₁(0+) = 1, and f₂ continuous with f₂ ~ a small power of s for echoing backgrounds. The text says: "the restrictions of ϑ̃ and ϑ to the interval (−∞,0) coincide, the corresponding solutions coincide in the interior of C₀⁻".
**Mechanism.** (2.9a): θ₀(t) = e^{γ(t)}(θ₀(0)−I(t)). The jump of θ grows like e^{γ}. Then the annulus outside C satisfies his 1991 criterion, η > c₁δ log(1/δ).

1. *Inside C the perturbation is zero.* So its response q at C is 0. The operator of Theorem 1 does not see it.
2. *Outside C* the same formula holds: (x−1)₊^α has the local rate κ−α(1−κ). The jump has the rate κ. This is the known border α = κ/(1−κ) for rate 0 (ledger 2.1 (c)).

> **Proposition A [PROVED].** *Let Z be smooth on [0,X], X > 1 close to 1. On {ψ ∈ L^p(0,X) : ψ = 0 for x < 1}, 1 < p < ∞, the period map has spectral radius e^{ρ_pP}. So every response of such a perturbation has rate ≤ ρ_p < 1, and there is no mode.*

*Proof.* The set is invariant. X is an outflow boundary. The proof of Theorem 1 gives the essential radius. Let ψ be an eigenvector with rate λ > ρ_p. As in Theorem 1 it is smooth on [0,X]. It is 0 for x < 1, so it vanishes to infinite order at C. Lemma V below, step 2, applied from C outward gives ψ = 0. ∎

> **Lemma V (a mode is visible on C) [PROVED].** *Let ψ be an eigenvector with rate λ > κ, not constant, smooth on [0,1]. Then y = δφ_C and q are not both identically 0. If y′ ≡ 0, then λ = 1+κ exactly.*

*Proof.* 1. Let y ≡ 0, q ≡ 0. Then δζ = 0 and δa = 0 on C, so δθ_C′ = aδθ_C, which has rate κ ≠ λ. So δθ_C = 0 and ψ(t,1) = 0. Starting from C, the integral terms are Volterra terms: δG(1) = δB(1) = 0, xB_x = G−B, xG_x = θ²G. So ∂_x^jψ at x = 1 satisfies ψ_j′ = (a−j(1−a))ψ_j+(terms with lower derivatives). Its rate κ−j(1−κ) < λ, so ψ_j = 0 for all j.
2. Put ‖ψ‖_N = sup(1−x)^{−N}|ψ| on 1−δ ≤ x ≤ 1. Backward rays stay in this strip. Transport has the rate κ−N(1−κ)+O(δ). The Volterra terms add O(1/N). For N large the growth is below λ, so ψ = 0 in the strip. Each point x > 0 is joined to the strip by a backward ray, and the integral terms at x use only [x,1]. Gronwall's inequality gives ψ = 0.
3. If y′ ≡ 0, then y = 0 (a constant has rate 0) and q′ = (1+a)q. So q = c·exp∫(1+a), rate 1+κ, with c ≠ 0 by step 2. ∎

*Check [NUMERICAL]* (`k13.py 44 10 1.2`): exterior data act on the interior matrix with the entry 0. The largest rate of the exterior block is 0.33333 = κ. Collar rates for α = 0, ¼, ½, 1, t from 4 to 6: 0.357, 0.190, 0.024, −0.308; formula 0.333, 0.167, 0, −0.333. This is a finite-time value.

- **So trapping in [C99] is a nonlinear effect of a perturbation with linear rate at most κ in the sup norm.** Any positive rate is sufficient there. It gives no lower bound for the spectrum on [0,1].
- The mechanism works for every Z with γ unbounded. So it cannot distinguish N = 0 from N ≥ 1.

## 2.2 The rate 1+κ
From [RAD] (4.1) the variable part of q is −ω(·,χ). Let ℓ_χ(ψ) = ω(ψ,e^{b}χ). Along the true flow
 d/dt ℓ_χ = 2ℓ_χ−(yy_χ′−y_χy′), y_χ = δφ_C of the shift mode.
1. *With the flux term* ℓ_χ is not a left eigenvector of S. The flow on [0,1] loses symplectic form through C.
2. *With y ≡ 0*, that is for the flow R backward in time with no flux, ℓ_χ has the multiplier e^{−(1+κ)P}. So 1+κ is an eigenvalue rate of R\*, not of S\*.
3. e^{−(1+κ)P} lies *inside* the essential disk of R, whose radius is e^{−ρ_pP}. So no eigenvector of R follows from it.
4. **So "ψ pairs nontrivially with the partner, hence its response has rate 1+κ" is false.** Each ψ with q ≠ 0 pairs nontrivially at t = 0. The factor e^{∫(1+a)} is then compensated by the loss 2ζδζ. For K = 1/3 it is compensated for every ψ ∈ L^p.
5. By Lemma V a mode without flux through C has rate 1+κ. This is the only way in which the partner is realized in L^p. It would be physical (1.5) and smooth (Theorem 1).

| background | 1+κ | rates ≥ 0 found (`pair.log`) | mode at 1+κ |
|---|---|---|---|
| K = 1/3 | 1.333 | 0.6667 (shift), 0 | no |
| solution 1 | 1.386 | 2.674, 0.614 (shift), 0 | no |
| solution 2 | 1.661 | 2.877, 1.761, 1.113, 0.339 (shift), 0 | no |
| smooth self-similar K = 0.576 | 1.576 | 1.064, 0.424 (shift), 0 | no |

## 2.3 Where a mode with rate above 1 is sensitive
> **Proposition B [PROVED].** *Let ℓ be a left eigenvector with rate λ > 1. For each p > 1 and ε > 0 and each ψ ∈ L^p that vanishes for x < 1−d,*
>  (2.1) |ℓ(ψ)| ≤ C_ε d^{(λ−ρ_p)/(1−κ)−ε}‖ψ‖_p.
> *(λ−ρ_p)/(1−κ) = 1−1/p+(λ−1)/(1−κ). A bounded density would give d^{1−1/p}. So the density of ℓ vanishes at C to the order (λ−1)/(1−κ), in the mean and up to ε.*

*Proof.* Write S = W+(Duhamel terms) with integral part 𝒦. Let φ vanish for x < 1−d′, ‖φ‖_p = 1.
1. For x < 1−d′ the only effect of φ is the normalization at C: δB = −gB, δG = −gG, g = δlog ḡ(1) = O(d′^{2−1/p}). So 𝒦φ = −g(Bh_x+(G−B)θ/x) = −g(h_t+xh_x) = **−gχ** there. ℓ(χ) = 0, because χ belongs to the shift, λ ≠ 1−κ. So 𝒦φ+gχ is supported in the strip, with L^p norm O(d′), and ℓ(𝒦φ) = ℓ(𝒦φ+gχ).
2. Let m(d) = sup|ℓ(ψ)| over ψ in the strip with ‖ψ‖_p ≤ 1. The strip after time s has the width d_s = de^{(1−κ)s}, up to constants. ℓ is invariant up to e^{λt}, so for d_t ≤ δ₀
  m(d) ≤ C_ε[e^{(ρ_p−λ+ε)t}m(d_t)+∫₀^te^{(ρ_p−λ+ε)s}d_sm(d_s)ds].
3. Take d_t = δ₀. The first term is d^{(λ−ρ_p)/(1−κ)−ε′}. If m(d) ≤ Cd^β, the integral is at most d^{min(β+1,(λ−ρ_p)/(1−κ))−ε′}. Start with β = 0 and repeat a finite number of times. ∎

*Check [NUMERICAL]* (`pair.py`, `pair.log`; own linear operators, stored backgrounds): local exponent of the density of ℓ at C.

| background | λ | (λ−1)/(1−κ) | measured |
|---|---|---|---|
| K = 0.576 | 1.064 | 0.151 | 0.13 to 0.15 on the last seven octaves |
| K = 1/3 (the shift, for which step 1 is not valid; the homogeneous exponent is the same) | 0.667 | −0.500 | −0.50 |
| solution 1 | 2.674 | 2.73 | 2.0 to 3.9, oscillating, mean about 2.8 over six octaves; the density at 1−x ≈ 2^{−8} is 1.4·10^{−7} of its L¹ norm |
| solution 2 | 2.877 | 5.54 | 5.3, 4.5, then 1.0 |

- The exponent 1.0 near C for solution 2 is a discretization error: it is the term −gℓ(χ) of step 1, with ℓ(χ) ≠ 0 numerically. When ℓ(χ) falls from 3.8·10^{−6} to 1.4·10^{−7}, the linear part falls from 3.6·10^{−8} to 4.9·10^{−9} at the last octave.
- Pulses of unit L¹ size at distance d from C first grow at the rate 1, for a time log(1/d)/(1−κ), on every background. Later they follow λ. Example, solution 1, d = 2^{−8}: rates per basic time 1.02, 1.06, 1.17, 1.42.
- **So the candidate of the task (rough at C) is the unfavorable place.** The amplitude h reaches λ to 0.001 in two basic times.

## 2.4 Which L^p perturbations have a rate above 1: exact answer
> **Theorem C [PROVED; inputs: Theorem 1, Lemma V].** *Let 1 < p < ∞, ρ > max(ρ_p,1−κ). Growth of the response means growth of |q|+|y|. Equivalent:*
> *(a) a smooth physical mode with rate ≥ ρ exists;*
> *(b) some ψ ∈ L^p has a response with rate ≥ ρ;*
> *(c) some ψ ∈ C_c^∞((0,1)) has a response with rate ≥ ρ.*
> *If they hold, the ψ ∈ L^p with rate < ρ form a closed proper subspace of finite codimension: the common kernel of the left eigenvectors with rate ≥ ρ.*

*Proof.* (b)⇒(a): Theorem 1; y and q are bounded on L^p. (a)⇒(c): let Π be the projection to the multipliers with rate ≥ ρ. C_c^∞((0,1)) is dense in L^p, so its image under Π is the whole range. The elements of the range with zero response form an invariant subspace; if it were not 0, it would contain an eigenvector, against Lemma V. For an element ≠ 0 of the range, the response is a nonzero finite sum of terms zⁿn^k with |z| ≥ e^{ρP}, so it has rate ≥ ρ. (c)⇒(b) is trivial. The last statement is the same argument. ∎
- If the zeros of ζ on C are nowhere dense, |q| alone is sufficient: q ≡ 0 implies ζδζ = 0, so y′ ≡ 0, and then y ≡ 0.
- **Answer to "smooth perturbations may all have smaller rates":** above ρ_p this is impossible. Rough perturbations exceed smooth ones only at rates ≤ ρ_p.
- **Circularity.** The logic of [RAD] is not circular. But the "reduced open line" of [RAD] 8 is *equivalent* to the existence of a smooth physical mode with rate above 1. It is a reformulation that is easier to test, and not a weaker statement.

## 2.5 Exact failing line
The proposed chain, with the verdict on each line:

| line | verdict |
|---|---|
| 1. L^p response above rate 1 ⇒ smooth physical mode | holds (Theorem 1, 1.5) |
| 2. Christodoulou's perturbation is in L^p, p > 1 | holds locally, outside C |
| 3. its linear response has rate above 1 | **fails.** Rate κ for the jump; ≤ ρ_p always (Proposition A) |
| 4. the partner of the shift has rate 1+κ, so a ψ that pairs with it has this rate | **fails** (2.2, item 4) |
| 5. an interior ψ ∈ L^p with rate above 1 exists for every untrapped echoing Z | **OPEN**; equivalent to the conclusion (Theorem C) |

- **Control.** K = 1/3 satisfies all hypotheses that lines 1 to 4 use: smooth on [0,1], regular center, untrapped up to C, κ < 1, γ unbounded, (4.1). It has no response above rate 1. So a proof of line 5 must use a property that K = 1/3 does not have (zero drift, or an untrapped exterior). None enters in Theorem 1, in [C99], or in the adjoint identity.
- The other controls: Theorem 1 uses only transport with compact integral terms. For the stable naked sigma-model solution I expect the same result, all rates below the threshold [not checked].

> **What is obtained [PROVED, inputs [R2] Corollary 4 and [EE] Theorem 5].** *Let Z be a smooth echoing solution, regular center, untrapped up to C. If one ψ ∈ L^p, p > 1, equivalently one ψ ∈ C_c^∞((0,1)), has a response with rate above 1, then Z has a smooth physical growing mode, and the smooth data whose rescaled interior converges to such Z are meagre.*

## 2.6 Numerical result for the amplitude direction, all phases [NUMERICAL]
This completes the table [RAD] 3.3 and its proposed next step for solution 2. Lower bound of the relative L^p distance of h(t) to the perturbations that vanish after a finite time, range over 16 phases:

| p | solution 1 | solution 2 | K = 1/3 |
|---|---|---|---|
| 2 | 0.65 to 0.79 | 0.32 to 0.66 | 0.27 |
| 1.5 | 0.56 to 0.79 | 0.22 to 0.61 | 0.05 |
| 1.25 | 0.45 to 0.75 | 0.15 to 0.56 | 0.008, tends to 0 with the grid ([RAD] 3.3) |

The rates of q for ψ = h are 2.674, 2.877, and 0.667. Two grids each for solutions 1 and 2. The lower value for solution 2 does not suggest a uniform bound along the list. Only two solutions were computed.

---

# PART 3. Vacuum form

**Needed statement.**
> **(E_vac) [OPEN].** *Let g₀ be a homothetic or echoing vacuum vertex, regular center, metric smooth across N, with (H1), (H2). The linearized flow on finite-energy data (H¹×L² for the metric perturbation), modulo gauge, has essential growth rate < 1.*

1. *Reviewed input.* [CL] Proposition 2, [RC] 2.2: on H^k×H^{k−1} the essential rate is ≤ γ_k = sup_μ{1+2|κ_μ|−(k−½)(1−κ_μ)}. [RC] 2.3 closes the gauge quotient.
2. *Consequence [PROVED from item 1; homothetic case].* γ_k < 1 if and only if **k > ½+2|κ_μ|/(1−κ_μ) for all μ**. For such k, a linearized solution with data only in H^k that grows, modulo gauge, at a rate above max(0,γ_k) gives a smooth growing mode that is not gauge. For κ̄ = 2/3 (Kasner (−1,2,2)/3, g_ε) this is k ≥ 5. Echoing case: not written.
3. *Lower bound.* The packets of [CL] (2.2), [RC] 2.4 grow at the rate 1−(k−½)(1−κ̄). It is written there for k = 2+σ; the same computation at k = 1 gives (1+κ̄)/2 [OUTLINE]. This is ρ₂ of the model. It is below 1 if and only if κ̄ < 1. So (E_vac) is consistent. The threshold σ_c = κ̄/(1−κ̄)−½ is the order at which this rate is 0.
4. **First missing step for (E_vac):** remove the term 2|κ_μ| at k = 1. It comes from boost weights of components in wave gauge. At κ̄ = 2/3 the proved bound is γ₁ = 13/6, and the expected value is 5/6. One needs an energy that is invariant under the gauge and controls the transverse trace-free part only.
5. *The energy norm does not detect the known vacuum modes.* At Kasner (−1,2,2)/3 the physical rates are 2/3, 1/3, and 1/3, all below 5/6. So there these modes lie inside the essential disk of the energy norm. By item 3, rate 2/3 needs k > 3/2 and rate 1/3 needs k > 5/2, at least.
6. **Second missing step, and the main one:** a rough instability with a rate above the essential one. A vacuum analog of [C99] near N does not supply it. Perturbations outside N, or concentrated at N, have the packet rates of item 3, for every background. Proposition A shows this in the model; in vacuum it is OUTLINE.

**Implication for the ledger's border between rough and smooth:** the border is the essential rate. An instability proved with perturbations that are rough at the past cone is a statement on the essential part. It does not give a mode. **Verdict: bad for the proposed route in vacuum.**

---

# 4. Conclusion

| question | answer |
|---|---|
| Theorem 1 | holds; sharp |
| Does [C99] supply the perturbation? | no: rate κ, zero inside C |
| Does the partner of the shift supply it? | no: it is an eigenvector for the flow without flux only |
| Model stability statement | reduced to line 5 of 2.5, equivalent to a smooth physical mode with rate above 1; OPEN |
| Useful direction | perturbations in the interior, away from C (Proposition B), with a hypothesis that excludes K = 1/3 |

## 5. Weak points
| place | risk | check |
|---|---|---|
| Proposition B, step 2 | uniformity of the constants in the iteration | exponent confirmed for K = 0.576 and in sign for solutions 1, 2 |
| Lemma V, step 2 | Volterra form of δB from C | normalization B(1) = 1 at fixed V, and δG(1) = (1+a)q = 0 |
| Proposition A | smoothness of Z on a collar outside C | holds for the smooth solutions of the class; X close to 1 |
| [R2] Corollary 4 | one reader | κ < 1 on all computed solutions |

## 6. Files, limits, sources
- `k13.py`, `k13.log`: independent of project code. `pair.py`, `pair.log`: own operators and own time steps; the backgrounds are the stored ones, so they are not independent. Maximum memory 0.24 GB. Each run takes less than one minute.
- Not run: solutions 3 to 5 and the solutions with drift.
- *Read:* RADIATED, NO_MODE, REVIEW_RETURN_MAP, R2, ESTABLISHED_2 in full; CSIGMA_LINEAR, REVIEW_CLAIMED, EXIT_ECHO in part; [C99] pages 183–196 and 213–217; [C94] through the project notes papers/CHRISTODOULOU_1994.md.
- *External:* Hennion, arXiv:math/0606680 (Nussbaum's formula, text read). Shvydkoy, arXiv:math-ph/0412019 (essential radius of advective equations; search summary only, not used in a proof).
- No search for prior work on Propositions A, B, or Theorem C was made. **No claim of novelty.** No existing file was changed. No git command was run.

**Theorem 1 holds; the model stability statement for echoing solutions: reduced to [for each such solution one perturbation in C_c^∞((0,1)), equivalently in L^p(0,1), p > 1, has a linear response with growth rate above 1; this is equivalent to a smooth physical mode with rate above 1], which is OPEN.**

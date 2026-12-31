# Is the growing mode of an echoing solution a parametric resonance? (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `pump/`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1. Notation of REVIEW_RETURN_MAP and RADIATED 1.
Levels: **PROVED** (argument here, not refereed, from named inputs); **NUMERICAL** (double precision, no enclosure); **CITED**; **CONDITIONAL**; **CONJECTURE**; **OPEN**; **REFUTED**.
[RM] = RETURN_MAP, [RRM] = REVIEW_RETURN_MAP, [RAD] = RADIATED, [SN] = STABLE_NAKED.

**Link to WCC/SCC.** Weak censorship for generic smooth data needs that each collapse with an unenclosed tip has a smooth growing mode. Strong censorship at such tips needs the same input. This file tests one proposed reason for that mode: the periodic geometry pumps the wave. It gives no theorem for vacuum.

## 0. Results

**One line: parametric pumping is refuted as the cause of the growth. The multiplier −1 of the frozen problem is simple and comes from a symmetry. The growth stays when the time variation of the operator is removed. A weaker statement survives for the Choptuik solution: its growing mode is the continuation of the field φ itself when the back-reaction is turned on.**

| no. | statement | level |
|---|---|---|
| 0.1 | The full linear operator has period H, not 2H. The back-reaction is bilinear in the background field, so its sign change cancels | PROVED (1.1) |
| 0.2 | φ solves the frozen equation with multiplier −1 for every alternating solution. The reason is a symmetry: rotation between φ and a second, independent field | PROVED (1.2) |
| 0.3 | The multiplier −1 is **simple** in all 4 alternating solutions: no double multiplier, no Jordan block. The frozen flow has no (μ,1/μ) pairing. Its pairing is rate λ ↔ 2−λ, and the partner of φ has rate 2 and is not a smooth mode | simple: NUMERICAL (2.1); pairing PROVED (1.3) |
| 0.4 | First-order coefficient: dλ/dε = ⟨ℓ₀(D)⟩/⟨ℓ₀(h)⟩, D = convexity defect of [RM] 2.2. It is **positive in all 9 cases, the control K = 1/3 included** | formula PROVED (1.4); sign NUMERICAL (2.1) |
| 0.5 | So the positive sign does not give a growing physical mode. At K = 1/3 the branch of φ ends at the shift mode, rate 2/3, and N = 0 | NUMERICAL (2.2); endpoint known |
| 0.6 | Without any time variation (operator averaged over one period) the growth remains: 2.17 for solution 1 (full: 2.674), real part 2.06 for solution 2 (2.877), 2.36 for solution 3 (3.092). In nine coordinate frames for solution 1 it is 1.59 to 2.68 | NUMERICAL (2.3) |
| 0.7 | Solutions 2 to 4 and all solutions with drift have growing modes already in the frozen geometry. For solutions 2, 3, and (5,1) the origin of a mode is not defined: it depends on the path in ε. The others were not resolved | NUMERICAL (2.2) |
| 0.8 | **Solution 1:** the branch of φ stays real, and the leading one, and ends at 2.674. Its mass response has no zero for any ε | NUMERICAL (2.4) |
| 0.9 | **Proposition 4:** if such a branch exists, stays positive, and keeps a mass response without zeros, and the drift is 0, then its endpoint is a growing *physical* mode | PROVED implication (3); hypotheses checked for solution 1 only |
| 0.10 | **Rotating wave** (complex field, φ → e^{iωt}φ, constant geometry): no pump and no tongue. Its growing mode, rate 2.583, is again the continuation of φ | NUMERICAL, three grids (2.5) |
| 0.11 | "Echoing with a real oscillation implies N ≥ 1" has no counterexample in the project. "Not oscillating implies stable" is false | CONJECTURE (4) |

**Plain meaning.** The idea was: the geometry shakes twice as fast as the wave and so amplifies it. The calculation shows that the shaking is not needed. If one replaces the shaking geometry and its response by their time average, a disturbance still grows at a similar rate. The amplification comes from the average rule "a stronger wave holds back more energy". This rule also acts in the stable collapse K = 1/3, where the result is only the same collapse seen from a neighboring ray.
**Implication:** the mechanism gives no reason for instability that K = 1/3 does not share. **Verdict: bad for pumping as the mechanism; good for the open sign (M) of [RRM], which gets a new route for solution 1; neutral for the conjecture.**

---

## 1. Exact setting

ψ = δh, 0 ≤ x = r/r_C ≤ 1, t = −log r_C, h = ∂_r(rφ), θ = h−h̄. The background flow is h_t = N(h), with
 (1.1) L₀(h)ψ = (B−x)ψ_x+((G−B)/x)(ψ−ψ̄), 𝓑(h)ψ = δB[ψ]·h_x+δ(G−B)[ψ]·θ/x, L_ε = L₀+ε𝓑.
L₁ is the full linearization. L₀ is a test field on the fixed geometry. S_ε = flow of L_ε over H, "raw" multiplier = multiplier of S_ε, modulo constants. The return map of [RM] is −S₁ for alternating solutions.

1.1 **Period [PROVED].** B and G depend on θ² only. δB and δG are bilinear in (θ,ψ−ψ̄). So h → −h leaves L₀ and 𝓑 unchanged. For h(t+H) = −h(t) the complete operator L_ε has period H.
- *Correction to the task:* the back-reaction terms do not have period 2H. Only δ(geometry), for a given ψ of period H, changes its sign. So there is no additional pump at the frequency of the field.

1.2 **Proposition 1 [PROVED].** *N(h) = L₀(h)h. So h is a solution of the frozen equation. Its raw multiplier is −1 (alternating) or +1 modulo constants (drift, self-similar).*
- *Reason.* Add a second free field φ₂. The geometry changes at second order in φ₂, so φ₂ obeys the frozen equation. The rotation (φ,0) → (φcosα, φsinα) is a symmetry. Its derivative is φ₂ = φ.
- **So the position "exactly at the border" is the neutral mode of an internal symmetry.** It is true also without oscillation (K = 1/3). It is not a sign of a tongue boundary.

1.3 **Proposition 2 [PROVED].** *Frozen flow: ω(ψ₁,ψ₂) = ∫₀¹x²(ψ̄₁∂_xψ̄₂−ψ̄₂∂_xψ̄₁)dx satisfies ω′ = 2ω−(y₁y₂′−y₂y₁′), y = δφ_C.*
*Proof.* r²(φ₁dφ₂−φ₂dφ₁) is the conserved current of the wave equation on a fixed metric. ω is its integral over the cone in units of r_C². The last term is the flux through C. ∎
- In Hill's equation the Wronskian is constant, so a multiplier −1 is double. Here there is loss through C and the weight 2. A pairing with y ≡ 0 connects the rates λ and 2−λ (ledger 2.2). The partner of φ has rate 2. It is a functional concentrated at C, not a smooth mode ([RAD] 4, BRIDGE 2.2).
- **So the standard formula for the splitting of a double multiplier into (μ,1/μ) has no object here.** A simple real multiplier moves along the real axis at first order.

1.4 **Proposition 3 [PROVED].** *Let ℓ_ε be a left eigenvector of S_ε with real rate λ(ε), ℓ̂ = e^{λt}ℓ. Then* (1.2) λ(ε)⟨ℓ̂_ε(h)⟩ = ε⟨ℓ̂_ε(D)⟩, D = 𝓑h. *At ε = 0, for the branch of φ:* (1.3) dλ/dε = ⟨ℓ₀(D)⟩/⟨ℓ₀(h)⟩.
*Proof.* h′ = L₀h = L_εh−ε𝓑h, and L₁h−N(h) = 𝓑h = D. So (ℓ(h))′ = −εℓ(D). Take means as in [RM] 2.2. For (1.3) ℓ₀(h) is constant in t. ∎
- (1.2) at ε = 1 is identity B of [RM]. **The "splitting coefficient" is that identity with the frozen left eigenvector. It is not a new quantity.**

1.5 **Essential part.** 𝓑 is compact on L^p, p > 1 ([RAD] 2.1, step 1). So the essential rate is ρ_p = κ+(1−κ)/p for *every* ε [PROVED, input [RAD] Theorem 1]. On C^j it is κ−j(1−κ). The rate 0 of φ is below ρ_p, so it is isolated on C^j with j > κ/(1−κ) only. The polynomial grids see this smooth part.

---

## 2. Computations [NUMERICAL]

Script `track.py` (Magnus steps of order 4, elements or polynomials in x). Checks: L₀h = N(h) to 1e−11 or better (solutions 1, 2, K = 1/3); for the others the multiplier of φ is ±1 to 2e−7 (solution 4: 3e−4); at ε = 1 the rates 0 and 1−κ of the coordinate modes and the known growing rates appear (last column but one).

### 2.1 Frozen spectrum and first-order coefficient
Rates; sign or phase of the raw multiplier in parentheses. φ is the entry 0.

| solution (nodes; steps) | frozen rates, largest | slope (1.3) | difference quotient | range of ℓ₀(D)/ℓ₀(h) in a period | full rates at ε = 1 |
|---|---|---|---|---|---|
| **1, Choptuik** (66 / 105; 200) | **0(−)**, −0.365(−), −0.893(+) | 9.246 / 9.247 | 9.247 | 6.5 to 11.3 | 2.674, 0.614, 0, all (−) |
| **2** (96 / 162; 200) | 0.440(+), 0.339(+), **0(−)**, −0.400(−) | 4.695 / 4.695 | 4.695 | **−1.1** to 7.7 | 2.877, 1.762, 1.113, 0.339, 0, all (−) |
| **3** (127; 100 and 400) | 0.528(±0.96π), 0.156(+), 0.069(+), **0(−)**, −0.397(−) | 4.186 | 4.186 | **−7.5** to 8.9 | 3.092, 2.191, 1.679, 1.128, 0.713, 0.233, −0.001, all (−) |
| 4 (211; 250), one grid, step error visible | 0.595(±0.12π), 0.284(±0.88π), 0.079(±0.12π), 0.059(+), **0(−)** | 4.11 | 4.14 | −21 to 12 | 3.201, 2.474, … |
| (3,2), drift (121; 400) | 0.434(±0.12π), **0(+)**, −0.022(+) | 1.877 | 1.880 | −9.7 to 12.7 | 2.558, 1.475, 1.181, 0.554, 0.270 |
| (5,1), drift (161; 400), second background (163; 100) | 0.451, 0.363, 0.189, 0.077(±0.54π), **0(+)** | 8.565 / 8.595 | 8.573 / 8.603 | 2.4 to 11.7 | 2.316, 1.310, 0.870, 0.559, 0.347, 0.194, 0 |
| (6,1), drift (121 / 161; 400) | 0.499, 0.469, 0.340, 0.183, 0.113(±0.61π), **0(+)** | 10.35 / 10.84 | 10.36 / 10.86 | 3.2 to 13.5 | 2.272 / 2.275, … |
| K = 1/3 (99) | **0(+)**, −1.332(±0.01π) | **1.561** | 1.561 | constant | 0.6667 = shift |
| K = 0.576 (99) | 0.326(+), **0(+)**, −0.628(+) | 3.346 | 3.346 | constant | 1.064, 0.424 = shift |

- **Simple:** on the resolved spectrum exactly one multiplier is at −1. The next negative ones have rates −0.365, −0.400, −0.397 for solutions 1 to 3. The null space of S₀+1 has dimension 1 (second singular value larger than the first by a factor of 10² or more; 10⁶ or more for solutions 1 to 3).
- **Signature.** All growing modes of solutions 1 to 3 have a *negative* raw multiplier, the same parity as φ. So the return map −S₁ has only positive ones, and N₋ = 0 (PARITY). This parity is also that of the two coordinate modes. The parity agrees with a 2:1 resonance, but it does not prove one: see 2.3.
- The sign of ℓ₀(D) is not fixed at each phase (solutions 2, 3, 4, (3,2)). So no pointwise argument (mass convexity on one cone, [RRM] 2.1) forces the mean. D has no sign, as in [RRM] 2.3.

### 2.2 Homotopy in ε: where the modes come from
50 to 100 steps. Besides the real path I used two detours ε = s±0.6i·s(1−s). If the endpoints differ, multipliers collide near the real path and "origin" is undefined.

| solution | end of the branch of φ: real path; detours | verdict |
|---|---|---|
| 1, two grids | **2.674; 2.674, 2.674** | unique: the growing mode comes from φ |
| 2, two grids | 2.877; 1.113, 1.113 | not defined |
| 3, one x-grid | 3.092; 2.191, 2.191 | not defined |
| (3,2) | real path not resolved; 1.181, 1.181 | not established |
| (5,1) | 2.316; 0.347, 0.347 | not defined |
| 4, (6,1) | path too coarse (4 steps) | not tested |
| **K = 1/3** | **0.6667 = shift, on all paths** | the same branch gives a coordinate mode |
| K = 0.576 | 0.424 = shift, on all paths | the growing mode 1.064 comes from the frozen mode 0.326, *not* from φ |

- In solution 1 the second frozen mode, −0.365(−), becomes the shift, 0.614. It crosses 0 near ε = 0.58.
- **Counting relation [PROVED from 1.5 and continuity, if no multiplier stays on the circle].** N = n₀+s−1+X, n₀ = number of frozen growing modes, s = 1 if the slope (1.3) is positive, X = net number of multipliers that leave the unit disk for 0 < ε < 1 (the time-translation mode reaches the circle at ε = 1 from inside).
 - n₀ = 0, 2, 4 and X = 1 for solutions 1, 2, 3. n₀ = 2 and X = 2 for (3,2). n₀ = 5, 6, 0, 1 and X = 0 for (5,1), (6,1), K = 1/3, K = 0.576.
 - *Observation:* in the last four cases N equals the number of growing modes of an independent test field.

### 2.3 The test without a pump
Average the generator over one period, ⟨L⟩, and let L_δ = ⟨L⟩+δ(L−⟨L⟩). At δ = 0 nothing oscillates, so no parametric resonance is possible.

| solution | leading rates of ⟨L₁⟩ (full operator, averaged) | true rates |
|---|---|---|
| 1 (two grids) | **2.170**, 0.047±0.302i | 2.674, 0.614, 0 |
| 2 (two grids) | **2.063±0.936i**, 0.958, 0.524 | 2.877, 1.762, 1.113, 0.339 |
| 3 | **2.356±1.294i**, 1.501, 1.135, 0.656, 0.278 | 3.092, 2.191, 1.679, … |
| (3,2) | 1.815±0.685i, 0.956 | 2.558, 1.475, 1.181 |
| (5,1) | 1.860, 1.155, 0.819, 0.526, 0.282, 0.155 | 2.316, 1.310, 0.870, 0.559, 0.347, 0.194 |
| (6,1) | 1.843, 1.187, 0.907, … | 2.27, 1.37, … |

- **In each case the averaged operator has a mode that grows with 71 % to 81 % of the leading rate.** So the pump is not the cause. It changes the rate and locks the phase to that of φ.
- *Frame.* An average depends on the coordinates. `frame.py`: x = y/(1+c(t)(1−y)), c = 0.2 and 0.4 times a cosine with four phases. The leading rate of ⟨L₁⟩ for solution 1 is 1.59 to 2.68 in the nine frames, the same on two grids. It is never near 0.
- *Where a pump is visible.* Frozen geometry of solution 1 (`pump.py`): with the averaged geometry φ is replaced by a weakly damped oscillation, −0.056±1.993i (π/H = 1.824). When the oscillating part is turned on, the pair locks to two real negative multipliers (between 50 % and 75 % of the true strength) and splits to 0 and −0.365. **This is a first tongue.** So the pump compensates a small damping of the *background oscillation*. This is the proposed "forcing against damping", and it is correct for the wave itself. It gives rate 0 and not growth.
- For solution 2 it is not even this: the averaged geometry already has 0.484±1.405i.

### 2.4 The branch of φ in solution 1 (`branch.py`, 21 values of ε, two grids)
The rate increases from 0 to 2.674. The multiplier stays real and leading. The mass response q of its eigenvector, normalized to maximum 1, has minimum 0.560 (ε = 0), 0.695 (ε = 0.1), 0.481 (ε = 0.5), and 0.332 (ε = 1). It has **no zero** in the period. The second branch has 2 sign changes for each ε ≥ 0.05. At K = 1/3 the response of the branch of φ has no zero either.

### 2.5 Real versus fake oscillation

**Definition.** Let μ_C(t) = 2m/r on the past cone C at the sphere of radius r_C = e^{−t}. It is a scale-invariant scalar on a geometric set (area radius, Hawking mass, past cone of O). A new time coordinate does not change its maximum or minimum. **Pump amplitude:**
 𝒜 = (max μ_C−min μ_C)/(2⟨μ_C⟩), mean over one period in t. **The oscillation is called real if 𝒜 > 0.**
- 𝒜 > 0 is sufficient for a geometry that varies in every frame. If 𝒜 = 0, a further scale-invariant scalar must be tested (for example r²R at the center) before the oscillation is called fake.

| solution | 1 | 2 | 3 | 4 | (3,2) | (5,1) | (6,1) | K = 1/3, K_n | rotating wave |
|---|---|---|---|---|---|---|---|---|---|
| range of μ_C | 0.212 to 0.335 | 0.251 to 0.477 | 0.250 to 0.498 | 0.250 to 0.500 | 0.221 to 0.497 | 0.196 to 0.515 | 0.210 to 0.514 | constant | constant, 0.28422 |
| 𝒜 | 0.222 | 0.292 | 0.292 | 0.282 | 0.338 | 0.371 | 0.344 | 0 | 0 |

**Three kinds of fake oscillation.**
1. *Gauge.* 𝒜 does not see it. The nine frames of 2.3 are such changes.
2. *Rotating wave.* The solution is invariant under scaling combined with a continuous symmetry X. In the frame that moves with X all coefficients are constant. So the spectrum is that of a constant operator, and no parametric resonance can occur [PROVED: the flow over a time T is e^{TA}]. **The pumping mechanism needs coefficients that depend on time in every frame. So it does not apply to rotating waves, nor to homothetic vertices whose homothety twists.**
3. *Discretization.* See the end of this section.

**Test on a rotating wave** (`rot.py`, `rot.log`; own Newton solver, polynomials with 32, 40, 56 nodes) [NUMERICAL]. Complex massless field, flat target, h = e^{iωt}H(x): the solution of Hirschmann and Eardley. Found: ω = 1.9154443 (their value, from memory, 1.9154446); leading rate 2.5833, so 1/λ = 0.38710 (published about 0.3871). The components of φ oscillate, and the geometry is constant.

| operator, 56 nodes | leading rates |
|---|---|
| frozen, fixed field frame | 0±1.915i (each twice: φ and iφ, and their conjugates), 0 (constants), then −0.891 |
| full, co-rotating frame (constant coefficients) | **2.5833**, 0.6029 (shift; 1−a_C = 0.6029), 0.2587±3.502i, 0 (rotation of φ), ±1.915i (constants) |

- *No tongue.* The frozen pair ±iω stays on the imaginary axis for the exact geometry. It does not lock to a real multiplier, unlike the pair of solution 1 in 2.3.
- *The same branch.* In the co-rotating frame φ has rate 0 at ε = 0. Its rate is 0.307, 1.111, 1.769, 2.244, 2.583 at ε = 0.05, 0.25, 0.5, 0.75, 1. For solution 1 it is 0.364, 1.235, 1.905, 2.364, 2.674. **Two solutions, one with a real pump and one without, have nearly the same curve.** This is the clearest evidence here that back-reaction and not pumping causes the growth. N = 3 here (one real mode and one pair).
- *Limit of the averaging test.* In the fixed field frame the full operator has a term with e^{2iωt}, which is a fake pump. If one averages it away, the leading rate is 1.215±0.930i in place of 2.583. So an average can *lower* the rate although there is no pump. The numbers of 2.3 show that growth survives. The difference to the true rate must not be read as "the part that the pump supplies".

**Second discretizations of the multipliers used here** (`poly.py`, `poly.log`: one global polynomial, 48 to 128 nodes; `regrid.py`, `regrid.log`: other elements).
- *Confirmed.* Solution 1, frozen: 0, −0.365 (64 nodes); full: 2.674, 0.614, 0; averaged: 2.170, 0.047±0.303i. Solution 2: frozen 0.440, 0.339, 0, −0.401 on three element grids; averaged 2.063±0.936i on five grids. Solution 3: frozen 0.528 (pair), 0.156, 0.069, 0 on three element grids; averaged 2.356±1.294i on five grids. (3,2): frozen 0.434 (pair), 0, −0.022 on two. (5,1): 0.451, 0.36, 0.19 to 0.21, 0.078 (pair).
- *Artifacts found.* On the global polynomial solution 1 has the known pair (0.3338 at 48 nodes, 0.3225 at 64), also in the frozen problem (0.309, 0.306). Its phase moves with the grid. For solutions 2 and 3 such pairs have rates up to 0.85 and 0.99 and hide the small frozen rates. So the frozen rates of solutions 2 and 3 rest on element grids only. The pairs near −0.05 to −0.17 (solution 3), −0.19 to −0.24 ((3,2)), and −0.41 to −0.80 (solution 2) also move with the grid. They are not used.
- *Weak point.* For (5,1) on elements the multiplier of φ has the rate −0.054 in place of 0. For (6,1) on the same elements the large frozen rates agree (0.494, 0.455, 0.305, 0.192, 0.110), and the rate 0 of φ is not resolved. So small rates of the drift solutions are not reliable on these elements.

---

## 3. What can be proved with this

> **Proposition 4 [PROVED; inputs [RRM] Lemma A, Lemma 1 (i), Lemma 1′].** *Let Z be smooth, echoing, regular center, untrapped up to C, drift 0. Suppose that a continuous family of real multipliers e^{λ(ε)H} of −S_ε (or S_ε, if Z is not alternating) with eigenvectors ψ_ε, 0 ≤ ε ≤ 1, has ψ₀ = h, λ(ε) > 0 for ε > 0, and a mass response q[ψ_ε] without zeros in t. Then ψ₁ is a physical growing mode.*

*Proof.* The end has λ(1) > 0. The only coordinate mode with a positive rate is the shift ([RRM] Lemma A). The shift has the response c·e^b(θ²−ζ²), which has both signs for drift 0 (Lemma 1′ (iii)). So ψ₁ is not the shift. ∎
- *The start is a theorem:* at ε = 0, q[h] = 2∫₀¹Bθ²dx > 0 at each phase ([RRM] Proposition 2). So the hypothesis holds near ε = 0 if the slope (1.3) is positive and the multiplier is simple.
- *K = 1/3:* all hypotheses but one hold. The drift is not 0, θ²−ζ² = 8/3 has one sign, and the end is the shift. **The proposition fails exactly there, as it must.**
- *Relation to (M) of [RRM].* The conclusion needs the same sign as (M). The gain is a starting point where the sign is known.

**Statement aimed at [OPEN].** *An alternating echoing solution with regular center has a raw multiplier below −1 that is not the shift.*
- **First failing line:** "the slope (1.3) is positive for each unknown Z". No sign of D or of ℓ₀ is available.
- **Second:** "the branch stays real up to ε = 1". This is *false* as a general line: in solutions 2 and 3 the branch meets other multipliers near the real path. So Proposition 4 can cover solution 1, and not the list.
- **Third:** a zero of q must be excluded for 0 < ε < 1. The law (1.2) of [RAD] on C holds at ε = 1 only.

**General echoing case (drift).** φ has raw multiplier +1 modulo constants, and the geometry has the same period as θ. This is the second tongue of the analogy. The result is the same: simple multiplier, positive slope, growth of the averaged operator. Lemma 1′ (iii) is not available when θ² ≥ ζ² on C.

---

## 4. "Echoing implies N ≥ 1"

| class | N = 0 | N ≥ 1 |
|---|---|---|
| self-similar or homogeneous | K = 1/3 (hidden); sigma model n = 0, α < 0.068 (naked), larger α (hidden); Kasner (7,1,1)/9 with scalar field; vacuum Kasner D = 50 (hidden) | K_n, n ≥ 1; sigma model n ≥ 1; axion–dilaton and the complex field (rotating waves); vacuum Kasner D = 4; cones D = 6 |
| echoing | **none known** | ten scalar solutions, N = 1, 2, 3, 3, 4, 4, 5, 5, 6, and "7 or more" (project); 4+1 vacuum, N = 1 and 2; sigma model and Yang–Mills threshold solutions (published) |

> **Conjecture [evidence: the table].** *A smooth echoing solution with a **real** oscillation (𝒜 > 0 in 2.5) with regular center, untrapped up to C, has N ≥ 1.*
- *Rotating waves are not covered.* They belong to the first row of the table. Kasner (7,1,1)/9 with a scalar field has a twisting homothety and N = 0 (ledger 3.5 (c), 3.10 (f)). So without the word "real" a statement on "solutions that look periodic" would be at risk of being false. The rotating complex solution of 2.5 has N = 3.
- *Not true:* "every solution that does not oscillate is stable". Oscillation is not necessary for growth.
- *No echoing solution of the sigma or hedgehog family was computed in the project* ([SN] 3.8, item 7 of its Section 6). For that family the entry rests on publications only.
- **Bias.** Most echoing solutions were found at thresholds, or by Newton iteration near such solutions. A threshold solution has N ≥ 1 by selection. The unbiased test is the evolution census of [SN] 4.1: 4600 data, no echoing attractor.
- **A general obstruction to a proof.** If in a family of models a self-similar solution with N = 0 loses stability by a supercritical Hopf bifurcation, an echoing solution with N = 0 appears. So the conjecture cannot follow from properties that all such models share. It needs the scalar equation, or the vacuum equations (ledger 3.1). [standard bifurcation theory; no instance is known to me]

## 5. Vacuum form

- *Parity.* Let g(t+H) = I\*g(t) with an isometry-type involution I (reflection that changes the sign of the oscillating shear). The linearization satisfies L(t+H) = I\*L(t)I\*. So modulo I the operator has period H, as in 1.1. The quadratic quantities (expansion, mass aspect) have period H. [PROVED, by covariance]
- *What replaces the frozen problem?* In the model it is an added independent field, and φ is neutral because of the rotation symmetry. **First missing step: vacuum has no such split.** The second polarization is not an independent field (ledger 4.3 (c)). For solutions with one Killing field the pair is a map into a target of curvature −4. A rotation about a point of the target exists, but it is compatible with the scaling only if this point is invariant, and the potential of the Killing field has a weight. So a neutral solution "wave = its own perturbation" at ε = 0 is not available.
- Since the pump is not the cause in the model, I see no reason to pursue the split for its own sake. The part that could transfer is Proposition 4: a homotopy from an operator with a known neutral mode of positive mass response. It needs (V1) of [RRM] 3.1 in place of Lemma 1′.

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| left eigenvector ℓ₀ | its density is singular at C (rate 0 is below the essential rate on L^p) | **An error occurred.** With the inverse of the eigenvector matrix the slope for K = 1/3 was 3.14 and 1.17. The null vector from a singular value decomposition gives 1.561, equal to the difference quotient. Both agree in all 9 cases to 0.6 % |
| following branches | multipliers collide, and the match is arbitrary | detours in the complex ε-plane; "origin" claimed only when all paths agree and the steps are resolved (solution 1, K = 1/3, K = 0.576) |
| the average ⟨L⟩ as "no pump" | depends on the frame; a frame that oscillates moves part of the pump into the average | nine frames, and the rotating wave of 2.5, where an average is misleading in size. This supports the statement and does not make the average canonical |

## 7. Prior work
Three web searches (parametric resonance and critical collapse; Hill's equation and echoing; test fields and attractors of echoing type). Results used at the level of search summaries. No source that treats the growing mode of an echoing solution as a parametric resonance was **found**; the search is short. Known: Gundlach [gr-qc/9604019](https://arxiv.org/abs/gr-qc/9604019) (one growing mode); Hirschmann–Eardley [gr-qc/9506078](https://arxiv.org/abs/gr-qc/9506078) (self-similar complex solution with an additional oscillating growing pair). **No claim of novelty.**

## 8. Files and limits
- `pump.py` (ε in steps of 0.05, pump strength of the frozen geometry; `s1el_a.log`, `s1el_b.log`, `s2a_m200.log`, `K13_a.log`, `*.json`), `track.py` with `run.sh` (`tr_NAME_STEPS_EPSSTEPS[_ne_k].log`, `batch1.out`, `batch2.out`), `frame.py` (`frame_6.log`, `frame_9.log`), `branch.py` (`branch_*.log`), `rot.py`, `poly.py` (also `amp.log`: 𝒜), `regrid.py`. In `rot.py` the start H0 = 1.25 is needed. The start from memory (0.6217, another normalization) led to other end states, which differ between grids and are not used.
- **Values that must not be used:** slopes and identity B at small ε in `K13_a.log`, slopes in `tr_K13_50_20_12_8.log` and `tr_K0.5761341_8_50_12_8.log` (wrong left vector); all logs with 100 steps for solutions 3, 4, (3,2), (5,1), (6,1) as rates at ε = 1 (time steps too large); paths in logs with 4 ε-steps.
- Solution 4: one grid, 250 steps. Its value −1.0003 for the multiplier of φ shows the time error. Complex pairs at ε = 1 there are not verified. No conclusion rests on it.
- Backgrounds and the operator L₁ come from project code (`no_mode/lib.py`), so the runs are not independent of earlier files. L₀ is new and is checked by L₀h = N(h).
- Maximum memory 1.42 GB. Each job took less than 3 minutes, at most two at a time. No checkpoints were needed.
- *This file was written at the end of the run, not incrementally as the task asked.*
- *Read:* ESTABLISHED_2, REVIEW_RETURN_MAP, RETURN_MAP, RADIATED, PARITY, BRIDGE in full; STABLE_NAKED in large part; INDEX_FORMULA, INDEPENDENT, STABLE_HIDDEN, EXAMPLES in part. **NO_MODE only its first results; R1 and R2 only by search and through the other files.** No existing file was changed. No git command was run.

**Parametric pumping as the mechanism: refuted with numbers (multiplier −1 simple; growth 2.17 of 2.674 without any time variation; the same branch with rate 2.583 for a rotating wave, which has no pump; the same positive coefficient at the stable K = 1/3). Theorem status: "an alternating echoing solution has a growing mode" stays OPEN; Proposition 4 reduces it, for solutions like the Choptuik solution, to a homotopy condition that holds numerically for solution 1 and is not available for solutions 2 and 3.**

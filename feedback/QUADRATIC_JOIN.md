# The join between the plateau cone and the passage of the zero of θ (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_QUADRATIC_CHAIN.md`. The proofs hold, with added hypotheses in two theorems; the numbers are reproduced, also on the converged solution 6. The evidence for long periods is weaker than stated here: the passage is nearly of rank one; the closed cycle with the adjoint-solution axis is an overlap statement; the entry weight X^-10 is expected to fail for longer periods unless a small tail is added; a time-deformed background that does not solve the field equation also passes, so closing is not evidence for a mechanism of the field equation. No uniform statement follows.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, for long zero-drift periods the proof of a growing mode is reduced to three parts of one half period: the plateau (contraction proved for the limit operator), the passage of the zero of θ through the core (one operator whose margin levels off numerically), and the join between them through the front, which failed in the trend. This run attacks the join.

**Result. The failure of the join was an effect of the weight, and not a divergence of directions. With a steeper entry weight the join closes numerically for solutions 3 to 7, with a margin that does not decay. No uniform statement is proved.**
1. **Diagnosis: case (b).** Let v be the arriving direction and b the functional that the passage accepts. The largest cosine between them over all multiplication weights is C = |b(v)|/min_c∫|b||v−cV_x| (Proposition 2, PROVED HERE). At τ = −2 it is 0.98 for each of solutions 3 to 7. The smallest value over the half period is 0.94, 0.91, 0.88, 0.86, 0.84; it occurs at τ ≈ −0.6, inside the passage window. The product |bv| lies at X = x/ρ_c between 0.7 and 1.6. The old weight (~X^{−4}) also counts the part of v between core and front, which b does not see [NUMERICAL].
2. **An explicit entry cone that is good on both sides:** time τ_e = −2, weight X²(1+X²)^{−6}(1−x), axis = plateau Bessel solution times θ. Threshold of the passage: 0.25, 0.19, 0.16, 0.14, 0.12. Delivered by the rest: 0.965, 0.986, 0.991, 0.991, 0.991 (solutions 3 to 7). The difference grows from 0.72 to 0.87 [NUMERICAL]. Here the rest is one operator, so this is an overlap statement in the sense of Lemma A of the review.
3. **The identity of the plateau holds for the true operator,** for each pair of an exact direct solution without zeros and an exact adjoint solution (Proposition 1, PROVED HERE). The sign of its right side is not general. Outside 1.5ρ_c the wrong sign has a share of 7 to 14 % at τ = −3, and it dominates after τ ≈ −1.5. The direct solution used here changes sign at the front, so after the front has entered the identity does not give the cone; there the evidence is numerical only.
4. **A moving cone through the whole rest, in 32 to 41 steps.** Axis b, weight |b/(v−cV_x)| (regularized). It carries γ = 0.40 at the exit to 0.66, 0.69, 0.67, 0.66, 0.65 at τ_e, and the passage returns it to 0.85, 0.83, 0.76, 0.78, 0.75. This levels off. The front outside the core contracts and costs nothing. b and v are exact solutions of the linear flow over the half period, so this cone is not a formula.
5. **What still fails.** (i) A moving cone with an explicit weight and the axis b closes up to solution 7, but its smallest γ falls (0.43 to 0.26). (ii) Every moving cone whose axis is a formula at each time (h_x, Bessel solutions, top vector of the symmetric part) is lost for solutions 6 and 7. (iii) The exit cone around h_x fits the plateau cone less well as H grows.
6. **The exactly known solutions cannot serve as R or L** (Propositions 3 and 4, PROVED HERE).

**Implication:** the piecewise quadratic method is not refuted for long periods. The join is no longer the first failing line. The first open line is now an estimate: on the plateau the true direct and adjoint solutions must be replaced by formulas with an error bound that is uniform in the period. No case of WCC or SCC follows.
**Verdict: good for the join and for the method; neutral for WCC and SCC (no case is proved).**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `quadratic_join/`. [QP] QUADRATIC_PASSAGE, [QC] QUADRATIC_CONES, [RQ] REVIEW_QUADRATIC_CONES, [FS] FAMILY_STRUCTURE, [BS] BACKREACTION_SIGN, [PI] PERIODIC_INDEX. `SOLUTION_6.md` did not exist.

**Notation of [QP].** p = ∂_xδh, label of the center, modulo V_x. X = x/ρ_c. H = half period. τ = time after the zero of θ reaches ρ_c. Exit time τ_x = 0.75, exit weight w_x = X²(1+X²)^{−2}(1−x), u_x = h_x normalized, γ_x = 0.4. P = propagator from τ_e to τ_x. L_r = propagator of the rest, from τ_x−H to τ_e. T = PL_r.
- v = image of h_x under the rest. b = the functional p ↦ ⟨u_x,Pp⟩, carried back by the exact adjoint flow over the rest.
- *Threshold*: smallest γ_e for which the passage maps the entry cone into the exit cone. *Delivered*: largest γ_e that the rest delivers from the exit cone. Both use the full matrices on 50 splines.
- *States.* Solutions 3 to 5: s3B, s4C, s5B. Solution 6: s6B and s6C. Solution 7: y7 (approximate) and s7A (a later state of the running computation, H = 13.056). Propagators: fourth-order Magnus steps.

---

## 1. Why the two axes failed in opposite ways

> **Proposition 2 [PROVED HERE].** *Let b be a functional with density b(x), b(V_x) = 0, and v a direction. For a positive weight w let cos_w be the cosine of the angle between v and b in L²(w dx)/V_x. Then*
> (1.1) sup_w cos_w = **C := |b(v)| / min_c ∫|b||v−cV_x|dx.**
> *The supremum belongs to w = |b/(v−c_\*V_x)|, c_\* the minimizer. It is attained if this weight is admissible, and approached by bounded weights otherwise.*
> *Proof.* cos_w² = b(v)²/(∫b²/w · min_c∫w(v−cV_x)²). By Schwarz ∫b²/w·∫w(v−cV_x)² ≥ (∫|b||v−cV_x|)² for each c, so cos_w ≤ C. For w = |b/z|, z = v−c_\*V_x, both integrals are ∫|bz|. The condition for c_\* in L¹ is ∫|b|sgn(z)V_x = 0. It is the normal equation ∫wzV_x = 0, so c_\* also minimizes the weighted L² norm. ∎

So C separates the cases of the task. C → 0 means a divergence of directions. C bounded below means that only the weight is wrong.

**Values of C** (`coherence.py`, `coh_*.log`) [NUMERICAL]:

| solution | 2 | 3 | 4 | 5 | 6 (two states) | 7 (approx.) |
|---|---|---|---|---|---|---|
| plateau, until τ = −4 | > 0.997 | > 0.997 | > 0.996 | > 0.996 | > 0.99 | > 0.99 |
| τ ≈ −2.5 | 0.995 | 0.990 | 0.988 | 0.989 | 0.989 | 0.991 |
| τ ≈ −2 | 0.990 | 0.982 | 0.980 | 0.979 | 0.982 | 0.982 |
| τ ≈ −1 | 0.977 | 0.945 | 0.930 | 0.923 | – | 0.899 |
| smallest value (near τ = −0.6; solution 2: +0.35) | 0.948 | 0.937 | 0.905 | 0.881 | 0.862, 0.862 | 0.843 |
| cos² in the weight of [QP], τ_e = −1 | 0.66 | 0.43 | 0.30 | 0.21 | 0.15 | 0.12 |
| cos² in X²(1+X²)^{−6}(1−x), τ_e = −2 | 0.72 | 0.83 | 0.90 | 0.93 | 0.95 | 0.95 |

- **Decision: (b).** At the entry time −2, C does not change with the period. In the weight of [QP] the cosine falls. So "the two directions become more orthogonal" holds in one norm and not as a statement on directions.
- *The two scales.* The density of b is nearly one function of X for all solutions: at τ ≈ −2.2 it is 0.7 to 0.8 at X = 0.4, 1.3 at 0.8, 1 at 1, 0.45 to 0.49 at 1.3, 0.07 to 0.12 at 1.7, −0.003 at 3, −5·10^{−6} at 5.5. The profile of v is nearly flat from X = 1 to the front and grows slowly with the period (at X = 3: 0.45, 0.74, 1.0, 1.3, 1.4). It changes sign at the front.
- *So:* b lives on the core scale and v on the front scale. h_x follows b, and Rθ follows v.
- *Case (c) is present but harmless.* θ vanishes at C at τ = −1.73, −2.06, −2.36, −2.63, −2.91. So the front needs a time outside the core that grows by about 0.3 per solution. Section 3 shows no loss there.
- *Warning.* The value at τ ≈ −0.6 falls by about 0.02 per solution. It lies inside the passage window, so it does not enter the chain. A join placed there would have a worse margin.

**Why the steep weight** [HEURISTIC]. By [QP] Proposition 2 the best power on a plateau is X^{a₁}, a₁ = 3−2√(3/g), g = d log ρ_c/dt. On the plateau g ≈ 0.45 to 0.6, so a₁ ≈ −2. This is the exit weight. Before the passage ρ_c stops growing, g → 0, and a₁ → −∞. a₁ = −10 belongs to g = 0.07, which occurs near τ = −2.2. The weight of [QP] kept the plateau power at a time when g is already small or negative.

---

## 2. The entry cone

Weight w_A = X²(1+X²)^{−(A+2)/2}(1−x), so w ~ X^{−A} for large X. [QP] corresponds to A ≈ 4 at the entry. Axis Rθ, with the formula of [QP] 1.3: R = x^{−2}q^{−ν}J_ν(q), Z = 2.08H, log x replaced by log x−1, times X²/(1+X²).

**Threshold < delivered** (`join.py`, `join_2.log`, `join_2_grids.log`) [NUMERICAL]:

| solution | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| **A = 10, τ_e = −2, axis Rθ** | 0.315 < 0.797 | **0.247 < 0.965** | **0.187 < 0.986** | **0.159 < 0.991** | **0.138 < 0.991** | **0.124 < 0.991** |
| second grid or state | – | 0.247 < 0.965 | 0.187 < 0.986 | 0.159 < 0.991 (two) | 0.138 < 0.991 (two) | 0.124, 0.125 < 0.991 |
| γ after the passage (needed > 0.4) | 0.84 | 0.89 | 0.90 | 0.89 | 0.89 | 0.89 |
| A = 8, τ_e = −2, axis Rθ | 0.133 < 0.761 | 0.127 < 0.952 | 0.139 < 0.978 | 0.159 < 0.983 | 0.187 < 0.981 | 0.207 < 0.979 |
| A = 10, τ_e = −2, axis b/w | 0.150 < 0.537 | 0.090 < 0.767 | 0.056 < 0.877 | 0.040 < 0.920 | 0.028 < 0.943 | 0.019 < 0.951 |
| A = 10, τ_e = −2, axis h_x | 0.48 < 0.62 | 0.38 < 0.86 | 0.37 < 0.80 | 0.37 < 0.75 | 0.37 < 0.70 | 0.36 < 0.70 |
| A = 4, τ_e = −2, axis Rθ | 0.23 < 0.50 | 0.41 < 0.80 | 0.58 < 0.85 | 0.69 < 0.86 | 0.77 < 0.87 | 0.81 < 0.86 |

- **For A = 10 the threshold falls and the delivered value levels off.** This answers the missing object of [QP]. The axis and the weight depend on ρ_c, H, and θ at one time.
- The last row reproduces the old failure with the same axis. So the change is due to the weight.
- *Limits in A and τ_e.* A = 12 gives thresholds 0.53 to 0.27 at τ_e = −2 and also closes. At τ_e = −1.5, A = 10 has a rising threshold (0.43 and 0.70 for solutions 6, 7). At τ_e = −1, A = 8 and 10 fail for long periods (threshold 1.00), because data beyond X ≈ 5 are then transported into the core and the weight underrates them. At τ_e = −2.5, A = 8 and 10 close for solutions 3 to 7. So the join must lie before τ ≈ −1.5.
- *Held out: the drift solutions, same constants* (`join_2_drift.log`, finer grids). With the axis b/w, (2,1) to (6,1) and (3,2) pass (thresholds 0.003 to 0.054, delivered 0.55 to 0.80). With Rθ they pass or fail narrowly: 0.45 < 0.48, 0.44 < 0.50, 0.45 < 0.53, 0.48 < 0.56, 0.51 < 0.59, and 0.700 < 0.709. The formula uses the zero-drift value Z = 2.08H, so no good fit is expected.
- *Grid warning.* On the coarse drift grids of [QP] the thresholds come out at 0.5 to 0.9. Entry data at small X are not resolved there. The fine grids were introduced after this was seen.

---

## 3. The moving cone

### 3.1 The identity for the true operator
In the label of the center, p_t = (B−x)p_x+j₀p+∫₀^xK(x,y)p(y)dy ([QC] 2.2, 2.3).

> **Proposition 1 [PROVED HERE].** *Let R be a solution without zeros on [0,1], and Λ an exact adjoint solution: Λ_t = ((B−x)Λ)_x−j₀Λ−∫_x^1K(y,x)Λ(y)dy, Λ(t,0) = 0. For a solution p put ρ = p/R. Then ∫Λp dx is constant and*
> (3.1) d/dt∫ΛRρ²dx = **−∬_{y<x}Λ(x)K(x,y)R(y)(ρ(x)−ρ(y))²dy dx.**
> *So if ΛR ≥ 0 and ΛKR ≥ 0, each cone {∫(Λ/R)p² ≤ A(∫Λp)²/∫ΛR}, A > 1, is invariant.*
> *Proof.* ρ_t = (B−x)ρ_x+∫K(x,y)(R(y)/R(x))(ρ(y)−ρ(x))dy, and (ΛR)_t = ((B−x)ΛR)_x+Λ(x)∫K(x,y)R(y)dy−R(x)∫K(y,x)Λ(y)dy. The transport terms form a derivative. Its boundary values vanish since B = 1 at x = 1 and Λ = 0 at x = 0. In the last term exchange x and y. The integrand is Λ(x)K(x,y)R(y)[2ρ(x)(ρ(y)−ρ(x))+ρ(x)²−ρ(y)²]. ∎

- On the plateau K = 3y/x², and (3.1) is (2.1) of [QP]. For an R without zeros the front adds no error term to the identity. What can fail is the sign of ΛKR and of ΛR.
- **Limit:** the direct solution v that arrives at the core changes sign at the front, and it has a small part of the other sign near the center. There ρ = p/v is singular and (3.1) does not apply to the pair (v,b) as it stands. I use the weight |b/v|, smoothed near the zeros, and test the steps numerically. An estimate of the error of the smoothing is OPEN.
- *Check* (`check.py`, solutions 3, 5, 7, four times each): both sides agree to 4·10^{−5} to 2·10^{−3}.
- *Cited method:* relative entropy, see [QP] Section 2. No novelty is claimed.

**The signs** (`pairs.py`), Λ = b, R = v−cV_x, c chosen at each time [NUMERICAL]. Share of the negative part of ΛKR for x, y > 1.5ρ_c:

| time | 3 | 5 | 7 |
|---|---|---|---|
| middle of the plateau (−0.7H) | 0.05 | 0.01 | 0.01 |
| τ ≈ −3 | 0.13 | 0.11 | 0.07 |
| τ ≈ −2.5 | 0.28 | 0.20 | 0.12 |
| τ ≈ −2 | 0.53 | 0.39 | 0.29 |
| τ ≈ −1.5 | 0.87 | 0.68 | 0.64 |
| τ ≈ −1 | 0.88 | 0.96 | 0.97 |

- Over all x and y the share is at most 0.062 up to τ = −0.5, and 0.13 to 0.23 near τ = 0 to 0.5. The outer region carries 1 to 13 % of the total.
- So the positive structure is lost outside the core between τ ≈ −2.5 and −1.5, and later for longer periods. Here the passage operator must take over.

### 3.2 Which exact solutions can be used
> **Proposition 3 [PROVED HERE].** *Let the half-period map have a simple leading multiplier of rate λ₁ > 1, with left functional β(t) carried by the adjoint flow. Let W be an exact solution with β(W) = 0, in particular each combination of solutions of rates < λ₁. Then ∫β(t)W(t)dx = 0 at every time. So on {β ≠ 0} the product βW takes both signs or vanishes.*
> *Proof.* The pairing is constant in t. Over n half periods β has the factor e^{−λ₁nH}, and W is O(e^{rnH}), r < λ₁. So the constant is 0. ∎

The shift, the time translation, and E_tr have rates ≤ 1. **So no combination of them can be the solution R, at any instant.** For the same reason an exact adjoint solution with a multiplier other than that of β vanishes on the leading mode and cannot be L. No combination tends to the plateau R. Numerically W = (xh_x)_x has C ≤ 10^{−4} against b until τ = −2 and at most 0.09 later (`pairs_*.log`).

> **Proposition 4 [PROVED HERE, from (1.2) of [BS]].** *For exact solutions u, W with traces y = δφ_C,*
> (3.2) d/dt{e^{−2t}[ω(u,W)+y_uy_W]} = 2e^{−2t}y_W(y_u′−y_u).
> *So ω(·,W)+y_W y is an exact adjoint solution up to the factor e^{−2t} if y_W ≡ 0. For zero drift, no nonzero combination W of the constant, the shift, and the time translation has y_W ≡ 0.*
> *Proof.* (1.2) gives ω(u,W)′ = 2ω(u,W)−(y_uy_W′−y_Wy_u′). Add (y_uy_W)′ and subtract 2y_uy_W. For the second part y_W = c₀+c₁E(t)(θ−ζ)−c₂ζ on C ([PI] 2.1). Here E grows like e^{(1−κ)t}, κ < 1, and θ−ζ is periodic up to sign and not identically 0, so c₁ = 0. ζ alternates, c₀ does not, and ζ ≢ 0. So c₀ = c₂ = 0. ∎

The mass response at C is q = (θ+ζ)y−ω(ψ,χ) ([PI] L4), with q′ = (1+a)q−2ζδζ. So it has a source δζ and is not an exact adjoint solution. The proposed construction from known solutions is therefore **REFUTED** for R, and not available in the forms tried for L.

### 3.3 The moving cone step by step
Since no known exact solution works, I use the pair fixed by the background and h_x: b (from the passage) and v (from the last exit). No eigenvector is used; the linear flow is. *Steps:* H/48, each tested with the matrix inequality between consecutive cones. *Axis* b/w in all rows here.
- *Weight I (explicit):* w_A with A(t) = 2√(3/g)−3, limited to 2 ≤ A ≤ 8, running maximum. It uses ρ_c and its rate only.
- *Weight II (pair):* the local quadratic mean of b divided by that of v−cV_x, width 0.15 in asinh X; c from the projection in w₄; a floor 10^{−3}w₄; constant continuation for X < 0.1 and x > 0.97.

**Closed cycle from γ = 0.40 in the first cone at τ_x−H, and through the exit cone with γ_x = 0.8** (`moving.log`) [NUMERICAL]:

| solution | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| **Weight II:** γ at τ_e, start 0.40 | 0.660 | 0.688 | 0.674 | 0.664 | 0.652 |
| after the passage, back in the first cone (needed > 0.40) | **0.854** | **0.833** | **0.758** | **0.778** | **0.750** |
| second grid or state: at τ_e; after the passage | – | – | 0.670; 0.811 | 0.665; 0.793 | 0.627; 0.740 |
| exit cone 0.8 converted to the first cone | 0.64 | 0.59 | 0.56 | 0.48 | 0.41 |
| then at τ_e, against the threshold of the passage for 0.8 | 0.73 > 0.09 | 0.71 > 0.10 | 0.69 > 0.10 | 0.67 > 0.08 | 0.65 > 0.09 |
| **Weight I:** start 0.40, at τ_e; after the passage | 0.52; 0.93 | 0.62; 0.89 | 0.58; 0.82 | 0.50; 0.80 | 0.32; 0.75 |
| smallest γ on the way, from the exit cone 0.8 | 0.43 | 0.40 | 0.35 | 0.30 | 0.26 |

Logarithm of the contraction on ker b relative to the growth of v, weight II:

| solution | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|
| plateau, until \|θ_C\| = 0.9 | −0.77 | −1.64 | −1.95 | −1.73 | −1.77 |
| front outside the core, until τ_e | −0.68 | −0.66 | −0.67 | −0.68 | −0.61 |

- **The front outside the core contracts by a factor of about ½, independent of the period.** So case (c) needs no additional gain.
- With weight II the delivered γ and the threshold both level off. The smallest difference at τ_e is 0.54 (state s7A).
- With step H/96 (solution 5) the cycle gives 0.670; 0.758, as before.
- **The plateau contraction measured here levels off near −1.8. It does not show the growth 2.3H^{1/3} of Theorem 2 of [QP].** The sum of norms over steps is an upper bound, and the regularization costs part of the gain. With the Bessel weight x³L/R the same sum falls steadily (logs, kind LR), but the cone around b is then very wide (γ ≤ 0.05).
- **New weak place: the exit.** The conversion from the axis h_x to the axis b falls from 0.64 to 0.41 (0.37 for s7A). The first rows avoid it, because there the passage goes directly into the first cone.
- *Weight I.* The smallest γ falls by about 0.024 per unit of H. Extrapolated linearly it vanishes near H = 24 [HEURISTIC]. Reason: a power weight cannot follow v/b over a length that grows with H.

**Axes given by a formula at each time** (`moving_axes.log`; `moving.log` for h_x). Lost for all solutions in weights I and II: the Bessel functional L, Rθ, and the top eigenvector of the symmetric part. The Bessel functional has cos² ≤ 0.02 with b in weight II, because b decays faster at large X. Rθ is good at the entry (cos² with v 0.99) and bad early on the plateau (0.82 to 0.87). h_x with weight I survives for solutions 3 to 5 (γ at τ_e 0.50, 0.52, 0.34 from the exit cone 0.8) and is lost for 6 and 7.

*Axis v with weight II* (also a flow solution) closes the cycle too: 0.40 → 0.92 to 0.99 at τ_e → 0.90 to 0.88 after the passage. But the chain that starts from the exit cone 0.4 is lost for solution 7.

**Held out: drift solutions and solution 2, constants unchanged** (`moving_heldout.log`, fine grids). Cycle 0.40 → at τ_e → after the passage:

| | 2 | (2,1) | (3,1) | (4,1) | (5,1) | (6,1) | (3,2) |
|---|---|---|---|---|---|---|---|
| weight I | 0.36; 0.92 | 0.50; 0.77 | 0.58; 0.82 | 0.52; 0.84 | 0.46; 0.85 | 0.40; 0.86 | **0.002; fails** |
| weight II | 0.51; 0.87 | 0.60; 0.84 | 0.53; 0.87 | 0.45; 0.88 | 0.40; 0.88 | 0.31; 0.89 | 0.33; 0.74, smallest γ 0.05 on the way |

(3,2) has a second passage of a zero of θ inside its period. γ drops there. So one passage operator per period is not sufficient for it, and the explicit weight fails at this named step.

---

## 4. Controls

**Window scaled with the half period:** τ_e = −0.35H, τ_x = 0.13H, the same for all cases (`controls.py`, 40 splines). Entry weights A = 4 and 6. Entries for A = 6: threshold < delivered, needed in this order.

| case (H) | axis Rθ | axis b/w | axis h_x | result |
|---|---|---|---|---|
| **solution 1** (1.72) | 0.31 < 0.42 | 0.16 < 0.61 | 0.22 < 0.40 | **passes** |
| loop3 (1.72; rates 2.58, 1.26) | 1.00, 0 | 1.00, 0 | 1.00, 0 | fails |
| loopb (1.72) | 1.00, 0 | 0.00, 0 | 1.00, 0 | fails |
| 0.5·(solution 1), 0.8·(solution 1) (1.72) | 1.00, 0 | 0.48 and 0.00, 0 | 1.00, 0 | fail |
| K = 1/3 (window 2) | 0.97, 0 | 0.84, 0 | 0.96, 0 | fails |

- Now a solution and loops with *the same half period* are separated. Two other scaled windows (−0.28H, 0.12H) and (−0.20H, 0.15H) give the same result for the axis b/w; the axis Rθ fails there for solution 1.
- **The step at which the loops fail is the quotient by V_x.** For a solution V_x is an exact solution: its defect over the rest is 0.000. For the loops it is 0.58 to 1.00. So b does not vanish on V_x, the quotient is not defined, and the rest delivers nothing. This step uses the field equation.
- *Limit of this control.* Without the quotient the loops still fail, but solution 1 fails too (the shift with rate 1 is then not removed). So the control tests the field equation only through the exact shift solution.
- *K = 1/3:* the named step is the delivery by the rest, modulo V_x. Without the quotient the chain passes with A = 4. The cone is then built around the shift mode with rate 1, and the growth condition (iii) below excludes it.

---

## 5. The uniform theorem

> **Theorem 5 [PROVED HERE as an implication; uses [QC] Theorem 1 with the repair of [RQ] 1.3].** *Let Z_n be zero-drift solutions with H_n → ∞. For each n let Q_k(p) = ℓ_k(p)²−γ_k‖p‖²_{w_k}, k = 0…m_n, be forms at times from τ_x−H_n to τ_e = −2, on L²(w_k)/V_x. Assume constants γ_\* < γ^\* independent of n with:*
> *(i) rest: each step maps {Q_k ≥ 0} into {Q_{k+1} ≥ 0}, with γ₀ = γ_\*;*
> *(ii) passage: P maps {Q_{m_n} ≥ 0} into {ℓ₀² ≥ γ^\*‖·‖²_{w₀}};*
> *(iii) growth: |ℓ₀(T_np)| ≥ e^{(1+ε)H_n}|ℓ₀(p)| on {Q₀ ≥ 0}.*
> *Then each Z_n has a real simple growing mode modulo V of rate ≥ 1+ε, and the cone margin is the same for all n.*
> *Proof.* T_n maps {Q₀ ≥ 0} into the cone with the constant γ^\* > γ_\*, for the same functional and weight. This cone has finite projective diameter in the first one, with a bound that depends on γ_\*, γ^\* only. Birkhoff's theorem gives the ray of the eigenvector and the gap, as in [QC] Theorem 1. (iii) gives the rate. ∎

| hypothesis | status |
|---|---|
| passage between prescribed cones at τ_e = −2 (Section 2) | NUMERICAL: threshold 0.25 to 0.12, falling |
| rest as one operator delivers the explicit entry cone | NUMERICAL: 0.965 to 0.991, levels off. By Lemma A of [RQ] this is an overlap with the mode |
| (i) stepwise, weight II | NUMERICAL, γ at τ_e 0.66 to 0.63, levels off; b and v are flow solutions |
| (i) stepwise, weight I | NUMERICAL up to solution 7; **trend unfavorable** |
| (i) stepwise, weight and axis both formulas | **fails** for solutions 6 and 7 with all axes tested |
| (ii) with (i), weight II | NUMERICAL: 0.85 to 0.74 against 0.40 |
| (iii) growth | not computed here as a bound on the cone; the rates 3.09 to 3.37 are known from earlier reports [NUMERICAL] |
| identity (3.1) for direct solutions without zeros | PROVED HERE; not applicable to v after the front has entered |
| sign of ΛKR outside the core until τ ≈ −3 | NUMERICAL, violated by a share of 1 to 14 % |
| contraction on the plateau for the limit operator | proved in [QP] Theorem 2 |
| passage operator converges for τ_e = −2 | OPEN, not tested at this time |
| existence of the solutions for H → ∞ | OPEN |

**First open line:** (i) without the flow solutions b and v. One needs formulas R₀, L₀ for them on the plateau and in the front, with a relative error that is small in the weight II, uniformly in H. The Bessel formula for v is good near τ_e and not early on the plateau. The Bessel formula for b is not good at any time tested.

**Is the closing of the chain evidence for a mechanism?** *Partly.* For one orbit the cycle as a whole is equivalent to a dominant simple multiplier ([RQ] Lemma A), and adapted moving norms exist in general. What is not automatic: the norms are multiplication weights, each step of length H/48 is tested, and the constants do not depend on the period in the computed range.

**Next steps.** (1) Compute b on the plateau as the adjoint solution of the limit operator with the true core boundary in place of total reflection, and compare its decay in X. (2) Bound the negative part of ΛKR outside the core by the exact transition until τ = −3. (3) Repeat the convergence test of the passage operator of [QP] 1.1 at τ_e = −2.

---

## 6. What was chosen when
- *Fixed before this run:* exit weight, τ_x, γ_x = 0.4, the Bessel formula with its shift and Z = 2.08H, the rule a₁(g).
- *Chosen after scans on solutions 3 to 7:* τ_e = −2, A = 10. At τ_e = −1.5 the choice A = 10 from solutions 3 to 5 did not hold for solutions 6 and 7 (rising threshold). The time −2 was then chosen with all five solutions in view. So these five are no independent test.
- *Weight I:* the limits 2 and 8 were set after runs with (1,10), (2,6), and (2,10). The lower limit 1 loses the cone in the first steps.
- *Weight II:* four versions were run. The first ones gave cones that were lost on second grids. The causes were noise of the nodal density of b at element ends, division by small factors near x = 0 and x = 1, and a jump of the constant c. After the repairs both grids agree within 0.01 at τ_e. The widths 0.15 and 0.3 were compared; 0.3 gives a falling γ at τ_e.
- *Exit constant 0.8* was added after the conversion step was found to be missing in the first version of the chain.
- *Not used for any choice of a constant:* drift solutions, solution 2, states 5A, 6C, 7A. For the drift solutions and solution 2 the grids were refined after the first runs gave false large norms.

## 7. Weak points
1. No second reader. Check first: the boundary term at x = 0 in Proposition 1 (that Λ(t,0) = 0 holds for the b used), and the existence of bounded admissible weights in Proposition 2.
2. Weight II and the axis b use the linear flow over the whole half period. The chain is a statement on the computed flow.
3. "Levels off" rests on five solutions with H from 5.7 to 13, and solution 7 is approximate. Its two states differ by 0.025 in γ at τ_e.
4. The return values 0.76 and 0.81 of solution 5 on two grids differ by 0.05. The reason was not found.
5. The scalar solver `quad.nxt` returned values above 1 in some badly resolved cases. Such values are now treated as failures. The rows of the kind LR are badly conditioned and are not used as results.
6. All inequalities are tested on 50 or 70 smooth splines. Narrow data were not tested separately for the steep weight. For A = 10, data at large X have a small weight; this is the mechanism of the failure at τ_e = −1, and the margin at τ_e = −2 depends on the distance of the front (X = 11 to 20 there).
7. The norms L²(w) do not control the sup norm of (H1). The passage from one orbit to (H1) is that of [RQ] 4.2.
8. The loop control acts through V_x only (Section 4).
9. In `pairs.py` the constant c is chosen at each time, and not as one exact solution. The identity (3.1) needs one solution. Outside the core V_x is small, so the shares there should not depend on it; this was not checked.
10. No new search for prior work was made.

## 8. Files (`quadratic_join/`; run inside with `../.venv/bin/python`; `bash run.sh` repeats the tables of Sections 2 and 3)
`base.py` (half period with b and v; imports the modules of `quadratic_passage/` without a change), `coherence.py` (Section 1), `join.py` (Section 2, weights), `moving.py` (Section 3.3), `pairs.py` (signs, exact solutions), `check.py` (identity, formulas against b and v), `controls.py` (Section 4), `run.sh`, `logs/`. In the logs, "E" is weight I, "id" is weight II, "p10" is A = 10. Propagators are cached outside the repository (variable CACHE).

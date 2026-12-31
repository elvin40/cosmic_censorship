# Referee report on FEEDBACK.md Section 3 (c > 0 and Theorem K)

Date: 2026-12-28. One referee. Hand derivations below have no second reader and no machine check, except the identities named as such.
Notation as in FEEDBACK.md and THEOREM.md: K = k², q = 1 − K, κ = K/q, t = −z, x = 1 − t, θ = t d/dt, ′ = d/dℓ = −θ, ℓ = −log t, ρ = ρ_b, y₁ = θr, W₁ = θW, ω = W₁ − y₁/k, e₁ = −(σ+K)/q, e₂ = −σ/q = e₁ + κ.
Scratch code: review_k/ (barrier.py, modef.py, late.py, grid.py; outputs main.log, grid.log). The equations are typed again from THEOREM A.2. No function of kss.py is used.

## 1. Verdict

1.1 c > 0 for every 0 < K < 1/3: **CORRECT**. I found no gap in the argument.

1.2 Theorem K: the conclusion is **CORRECT after a change of the statement**. The two steps that the report calls weak are gaps in the text, not errors. Both are fixable, and Sections 4.2 and 4.6 supply the arguments.

1.3 Defects.

| Severity | Item | Section |
|---|---|---|
| major, in the statement; fixed here | "ρ_z, w_z continuous up to the cone" is not equivalent to "both ingoing amplitudes vanish" when −1 < σ < −q. With the C¹ wording the theorem is true for a trivial reason and has no content. | 4.1 |
| medium, fixed here | Continuity of F: the value of β at σ = −1 as a limit is not identified with the value from THEOREM 4.2. | 4.3 |
| medium, fixed here | Large σ: sketch only, no closed estimate. | 4.6 |
| medium, fixed here | F(σ*) = 0 implies a mode of the needed regularity: proved in THEOREM only for 0 < e₁ < e₂ < 1. | 4.7 |
| limit of the result | The proof does not place σ* in the strip (−q, −K), and gives no uniqueness. | 4.9 |
| small | ADVERSARY.md 3.4 says that the gauge solution at σ = −K is C¹ with regularity p_k. This is wrong: it contains t^κ. | 4.8 |

## 2. Claim 1: c > 0

2.1 **Planar system: CORRECT.** From A.2.1, with w = kH and p = −ρ: w′ = κ(1−w) + p w(w²/K + 2w − 1), p′ = −p − p²(1 + 2w + w²/K).

2.2 **Start at the center: CORRECT.** w = κx/2 + …, p = 1/x − (2−K)/(2q) + …. The order-0 term of I is zero. The order-1 term is −K(1−3K)/(3q²). It is negative exactly for K < 1/3. (First use of K < 1/3.)

2.3 **Derivative on I = 0: CORRECT.** Independent sympy computation from the (ρ, H) system: I′ = −κ(1−2κ)(1−w)(1+2w)/(1+w)² on I = 0. The factor 1 − 2κ = (1−3K)/q is positive exactly for K < 1/3. (Second use.)

2.4 **Invariance: CORRECT.**
- I ≤ 0 with w > 0, p > 0 gives κ(1−w) ≥ 2w(1+w)p > 0, so w < 1 also on the boundary I = 0. So I′ < 0 is strict there, and a first exit through I = 0 is impossible.
- w′ = κ > 0 on w = 0, and p = 0 is invariant. The orbit is bounded for ℓ > 0, so it exists for all ℓ.
- p′ ≤ −p gives p ≤ C t. Then (1−w)′ = −κ(1−w) + O(p) gives w → 1. So H < 1/k on the whole interval.

2.5 **Sign of c: CORRECT.** H = r̊θφ̊/θr̊ with B1 gives 1 − w = kc(1+κ)t^κ/λ₀ + O(t), λ₀ > 0. So w < 1 gives c ≥ 0.

2.6 **Exclusion of c = 0: CORRECT.** Put u = 1 − w. Then θu = κu + (1 + 1/K)p + O(p(p + u)).
- If c = lim u t^{−κ}·(constant) is 0, integration from t = 0 gives u = s₁p + o(p), s₁ = (1 + 1/K)/(1−κ) = (1+K)q/(K(1−2K)). This needs κ < 1 only.
- This argument does not need the analytic linearization of the node, so the resonances κ = 1/n do not matter. The report's text says "analytic curve of the node"; that is also correct, by Lemma L4 (i).
- I/p → 4 − κs₁ = 3(1−3K)/(1−2K) > 0 for K < 1/3. (Third use; K < 1/2 is also used.) This contradicts I < 0.

2.7 **K = 1/3: CORRECT.** There κ = 1/2, I′ = 0 on I = 0, and I/p → 0 on the curve c = 0.

2.8 **Numerical test.** 75 values of K: 1e−4, 3e−4, 1e−3, 3e−3, a uniform grid of 66 points from 0.005 to 0.33, and 0.331, 0.332, 0.333, 0.3333, 0.33333. In every case max I < 0, max w ≤ 1, and c > 0.

| K | kc(1+κ)/λ₀ |
|---|---|
| 1e−4 | 0.99994 |
| 0.1 | 1.0540 |
| 0.3 | 0.3871 |
| 0.33 | 0.04616 |
| 0.3333 | 4.71e−4 |
| 0.33333 | 4.71e−5 |

 Control outside the range: c < 0 at K = 0.3334, 0.34, 0.40. So the threshold 1/3 is sharp.

2.9 Consequence. SZ Proposition 2.1 (2) (φ̊″ ~ |z|^{−1+κ}) and fact B1 (c ≠ 0) are now proved for all 0 < K < 1/3, with the sign. B2 of THEOREM.md needs no certificate.

## 3. Theorem K: definitions and equations

3.1 **Functionals: CORRECT.** Ẽ₁ = (1+σ)y₁ − ρJ and Ẽ₂ = (q+σ)ω − ρK_c, with J = K(2+K+σ)r − 2(1+K)²m and K_c = −KW − J/k. Multiplication by (1+σ) and (q+σ) removes both poles of A.5.2.

3.2 **Special values of σ.**

| σ | what happens | effect on F |
|---|---|---|
| −1 | e₁ = 1; β̃ = 0 by the constraint | removable, 4.3 |
| −q | e₂ = 1; γ̃ = λ₀K_c(0), the coefficient of t log t up to a factor | F is finite and analytic. F(−q) = 0 means a true mode, 4.7 |
| −K | e₁ = 0; t^{e₁} becomes constant or log t | β̃ = (1+σ) lim y₁ is still defined; no singular factor |
| 0 | e₂ = 0 | same, γ̃ = q lim ω |
| +K | SZ and kss.py divide by σ − K when they eliminate m at the cone | F keeps m and has no such factor. No pole |
| e₁ or e₂ equal to a positive integer | on (−1, ∞) only e₂ = 1, at σ = −q | see above |
| σ in the range of V (SZ) | SZ eliminate m by the division by σ − V | F uses the 5-dimensional system. No pole |

 Negative values of e₁ and e₂ (σ > −K, σ > 0) give no resonance: the outgoing solutions start at t⁰, and the matrices a + bκ − A₀, a ≥ 1, are then invertible.

3.3 The order of the exponents does not change: e₂ − e₁ = κ for every σ. The report uses κ < 1/2; κ < 1 is sufficient.

## 4. Theorem K: steps

4.1 **Meaning of "admissible": ERROR in the statement, fixable.**
- For −1 < σ < −q we have 1 < e₂ < 1 + κ. So t^{e₂} is already C¹ at the cone. The C¹ condition gives only β = 0. This is one linear condition on a 2-dimensional space.
- So for **every** σ in (−1, −q) there is a nonzero center-regular solution that satisfies the constraint, has ρ_z and w_z continuous, and is not pure gauge (4.8). The C¹ statement needs no intermediate value theorem.
- These solutions contain γt^{e₂} with e₂ < 1 + κ = p_k. They are below the threshold regularity of SZ and Z, so they say nothing about the 2026 theorems.
- The remark "exactly when" in THEOREM 2.7 is correct, because it is restricted to −q < σ < −K.
- Correct condition for all σ > −1: both amplitudes vanish. Equivalently (4.7): ρ and w have the form a₀ + a₁t + t²F(t, t^κ), F analytic. For −1 < σ ≤ −q this is stronger than C¹. For σ > −q it is equivalent to C¹.
- The proof in the report uses the amplitudes, so the proof is not affected.

4.2 **Continuity on [−1, ∞): GAP, closed here.**
- Column data at the center are analytic in σ, because the center matrix has eigenvalues 0, −1, −2 for every σ.
- Let σ be in a compact set of a complex neighborhood of [−1, ∞). The system is θy = A(t, σ)y. At ρ = 0 the columns r, W, m of A are zero, and y₁, ω have rates e₁, e₂. The remainder is ρ·O(1). Integration as in A.5.3 gives y₁, ω = O(t^{m₁}) and r, W, m = O(t^{min(m₁, 0)}L), m₁ = min(Re e₁, 1) − ε, L a power of log, uniformly in σ. No sign of e₁ is needed: for Re e₁ < 0 the unknowns are divided by t^{e₁} first.
- The forcings contain ρy₁, ρω, ρθm, ρ²r, ρ²W, ρ²m and factors regular in σ. So F̃₁, F̃₂ = O(t^{1+m₁}).
- (t^{−e₁}Ẽ₁)′ is O(t^{1+m₁−e₁}) and (t^{−e₂}Ẽ₂)′ is O(t^{1+m₁−e₂}). For Re e₁ ≤ 1 the exponents are at least 1 − ε and 1 − κ − ε. For Re e₁ slightly above 1 they are at least 2 − Re e₁ − ε and 2 − Re e₂ − ε. All are positive. So the limits β̃, γ̃ are locally uniform limits of holomorphic functions, hence holomorphic. This confirms 3.3.1.

4.3 **β at σ = −1: GAP, closed here.** The report divides β̃ by (1+σ) and then uses the amplitudes of THEOREM 4.2. It does not show that lim β(σ) is that amplitude.
- Lemma U at t = 0: m₀(σ−K) = −K(2+K+σ)a₀/(2(1+K)) − k(1+σ)A₀/(1+K). Insert this in J: J(0) = −(1+σ)G(0), G = [K(2+K+σ)r + 2k(1+K)W]/(K−σ). So β̃(−1) = 0, and the quotient is explicit.
- At finite t the constraint gives J = −(1+σ)G + R, R = O(t^{m₁}). So for σ ≠ −1: β = lim t^{−e₁}(y₁ + ρG). The functional y₁ + ρG is regular at σ = −1. Its forcing is O(t^{1+m₁}) for σ on a circle around −1, and by the maximum principle also inside. So the limit is holomorphic at −1, and β(−1) = lim t^{−1}(y₁ + ρG).
- For T: y₁ = 0, G(0) = 2k, so β_T = −2kλ₀. For S: β_S = −λ₀(1+K). These are the values of THEOREM 4.2. ∎

4.4 **Sign at σ = −1: CORRECT, including the factor.**
- Columns: (S − φ̊(−1)T)/a and T/a, a = r̊′(−1) > 0. γ̃_T = 0. γ̃_S = (q−1)(1+κ)c = −K(1+κ)c, because ω_S = c(1+κ)t^{1+κ} + O(t²) and ρK_c has no t^{1+κ} term.
- F(−1) = β₁γ̃₂ − β₂γ̃₁ = −(−2kλ₀)(−K(1+κ)c)/a² = −2k³(1+κ)λ₀c/a² < 0. The factor (q+σ) = −K is included. So D(−1) > 0 and F(−1) < 0: D has a pole at σ = −q between them, and D alone cannot be used in the intermediate value theorem. The report handles this correctly.
- Numerical test with my code (cone cutoffs 1e−5, 1e−6, 1e−7):

| K | F(−1), three cutoffs | formula |
|---|---|---|
| 0.01 | −0.018989, −0.018967, −0.018964 | −0.018963 |
| 0.1 | −0.11285 (1e−6 only) | −0.11282 |
| 0.3 | −0.03618 (1e−6 only) | −0.03580 |
| 0.33 | −0.0062046, −0.0046090, −0.0041129 | −0.0038891 |
| 0.333 | −0.0028371, −0.0011641, −0.0006359 | −0.0003923 |

- The error falls as (cutoff)^{1−κ}. The ratio of the differences is 3.2 per decade at K = 0.33, and 10^{1−κ} is 3.2. So the "not converged" value of FEEDBACK 3.4.3 at K = 0.33 is explained. It is not a conflict.

4.5 **Continuity across the special points, numerical.** At K = 0.01, 0.03, 0.1, 0.2, 0.3, and 0.33, the second difference of F with step 1e−4, divided by F, is at most 1e−6 at σ = −q, −K, 0, +K.

4.6 **Large σ: GAP, closed here.** Claim: D(σ) = A∞ + O(log σ/σ), with constants that depend on k. Proof for σ ≥ 2.
- Notation: E = t^{−σ/q}, G₀ = t^{−κ}, e = EG₀, A solves A′ = g(1−qρ)A/q with A(center) = 1, ε = (log σ)/σ. A/G₀ lies between two positive constants, because g(1−qρ) = K + O(t). A∞ = lim t^κA is finite and positive.
- Background bounds: |ρ| ≤ t/x (from p′ ≤ −p − p²), 0 < H ≤ Cx, g ≤ Cx². So |ρ|g ≤ Ctx, |ρ|(1−qρ)g ≤ Ct, |ρ|(1−qρ) ≤ Ct/x².
- Let Y(t) = sup over [t, 1) of (|y₁| + |ω|)/e. Because ∫₀^ℓ e dℓ′ ≤ C min(x, 1/σ)e: |r| + |W| ≤ CY e min(x, 1/σ).
- Mass: m′ = −S_m + H²ρm with H²ρ < 0 (damping), and |S_m| ≤ CxYe. So |m| ≤ CxYe min(x, 1/σ).
- X = −g(1−qρ)y₁ + R₁, with R₁ = ρ(1−qρ)g(2+g)r − 2ρ(1−qρ)(1+g)²m + σgρr̂ and r̂ = r + (q/σ)y₁. This is an exact identity.
- |X| ≤ CYe and r̂′ = −X/σ, so |r̂| ≤ (q/σ)|y₁(center)| + CYe/σ².
- |R₁|/e ≤ CtY/σ + CtY min(1, 1/(σx)) + Ctx(|y₁(center)|/e + Y/σ). The integral in dℓ is ≤ Cε(1+Y). The logarithm comes only from the mass term.
- (y₁/(EA))′ = −R₁/(qEA). So |y₁/(EA) − y₁(center)| ≤ Cε(1+Y).
- (ω/E)′ = −[b y₁ + (Φ−1/k)R₁ + v(W−Φr)]/(qE), b = (1/k−Φ)g(1−qρ) − k = O(t), |v| ≤ Ct. Since κ < 1, |ω/E − ω(center)| ≤ C sup|y₁/e| + CεY.
- Hence Y ≤ C(1 + εY), and Y ≤ 2C for large σ. The bound is uniform in t.
- Limits t → 0: β₁ = −A∞ + O(ε), β₂ = O(ε), γ₂ = −1 + O(ε), γ₁ = O(1). The subtracted terms ρJ/(1+σ) and ρK_c/(q+σ) vanish in the limit, because e₁, e₂ < 0. So D = A∞ + O(ε) and F = (q+σ)D > 0. ∎
- The error orders in FEEDBACK 3.3.5 are correct.
- Numerical test, σ from 10 to 3000: D → A∞. (D − A∞)σ/log σ stays in [−0.082, −0.003]. β₂σ/log σ settles: −0.0978, −0.2335, −0.2419, −0.2168, −0.2069 at K = 0.01, 0.1, 0.2, 0.3, 0.33. So the logarithm is real. (In main.log, D for σ ≥ 1000 has a visible error from the start point x = 1e−5. late.py uses 1e−5/σ and removes it.)

| K | A∞ | D(100) | D(3000) |
|---|---|---|---|
| 0.01 | 0.969065 | 0.968887 | 0.969040 |
| 0.1 | 0.731581 | 0.730353 | 0.731524 |
| 0.2 | 0.536238 | 0.534417 | 0.536163 |
| 0.3 | 0.392608 | 0.390571 | 0.392528 |
| 0.33 | 0.357288 | 0.355236 | 0.357209 |

4.7 **F(σ*) = 0 gives a mode in the class of the 2026 papers: GAP, closed here.** THEOREM L4 is written for 0 < e₁ < e₂ < 1 only. For σ > −1 the proof extends.
- (i) Decay. If both amplitudes vanish, Ẽᵢ = t^{eᵢ}∫₀ᵗ s^{−eᵢ}F̃ᵢ/q ds/s = O(t^{1+m₁}). If e₁ ≤ 0, repeat this step; every step improves the exponent by almost 1. After finitely many steps y₁, ω = O(t), and r, W, m have limits.
- (ii) Series space. The matrices a + bκ − A₀ (a ≥ 1, b ≥ 0) are singular only if a + bκ = e₁ or e₂. For −1 < σ, σ ≠ −q, this does not occur: e₁ < 1, and e₂ < 1 + κ, e₂ ≠ 1. So the 3-dimensional space 𝒪 of L4 exists, with series in (t, t^κ).
- (iii) Subtract from the mode the element of 𝒪 with the same limits. The difference y is O(t), has zero amplitudes, and satisfies |y| ≤ Ct^δ sup|y| near t = 0. So it is zero, and the mode lies in 𝒪. This also replaces "the amplitude map is onto" in L4 (iii).
- (iv) The t¹ rows are constant: their equations have constant forcing, and the operators (1+bκ)(1+σ+Kb) and (1+bκ)(q+σ+Kb) are not zero for b ≥ 1.
- (v) At σ = −q: γ̃ = 0 means K_c(0) = 0. Then the resonant equation at (a, b) = (1, 0) is solvable with a free coefficient, and the solution keeps the same form.
- So for every σ* > −1: ρ, w = a₀ + a₁t + t²F(t, t^κ). The data lie in C_N^β × C_N^α for all α, β < 2 and all N.
- A zero with σ* ≥ −K is therefore also a mode in the same data class. It lies outside the box of SZ Section 5 (Re σ ≤ −η), but the SZ bounds fail for it as well: THEOREM 6.2–6.4 use only −σ* < 1 < α′q. One line there needs a change: "n = 0 because σ* − V ≠ 0" can fail for σ* ≥ 0. Use instead: r = W = 0 gives θm = −H²ρm, and center regularity gives m = 0.

4.8 **Not gauge: CORRECT.**
- G_σ is center-regular for every σ. Its y₁ amplitude is qλ₀e₁ up to sign, which is not 0 for σ > −1, σ ≠ −K.
- At σ = −K: y₁ = O(t), so β = 0. w contains r̊qφ̊′, so ω contains −qcκ(1+κ)t^κ and γ_G = −K(1+κ)c. It is not 0 by Claim 1.
- S and T have the rate σ = −1, so they are excluded for σ* > −1. The k-derivative of the background is not an exponential in s.
- If F(σ*) = 0, the space of modes at σ* has dimension 1. If it had dimension 2, it would contain G_σ*.
- Correction to ADVERSARY.md 3.4: at σ = −K the gauge solution has w ~ const + t^κ. It is C^{0,κ}, not C¹.

4.9 **Position of the zero: NOT PROVED to lie in (−q, −K).** The proof gives only σ* > −1. For the consequence this is sufficient, by 4.7.
- Exact identity from the gauge solution: F(−K) = −β₂(−K)(1−2K)(1+κ)c/a. Derivation: G = −Ka·(column 1) + g₂·(column 2), β_G = 0, γ̃_G = −(q−K)K(1+κ)c. My code confirms the identity to about 1e−4 or better at 23 values of K.
- So F(−K) has the sign of −β₂(−K), and it is not 0 unless β₂(−K) = 0. If β₂(−K) < 0 is proved for all K < 1/3, then a zero lies in (−1, −K).
- Numerically β₂(−K) is between −0.263 and −0.032 at all 23 values. I have no proof.
- Numerically F(−q) < 0 at the six values K = 0.01, 0.03, 0.1, 0.2, 0.3, 0.33. So the zero is right of −q there. No proof.

4.10 **Intermediate value theorem: CORRECT.** F is real and continuous on [−1, ∞), F(−1) < 0, and F > 0 for large σ. The number of zeros on (−1, ∞), counted with multiplicity, is odd. Uniqueness is not proved.

## 5. Comparison with scan.csv

5.1 Zeros of my F agree with sigma_star.

| K | my zero | scan.csv |
|---|---|---|
| 0.01 | −0.979813 | −0.979810 |
| 0.03 | −0.938481 | −0.938476 |
| 0.1 | −0.7896298 | −0.7896277 |
| 0.2 | −0.58345978 | −0.58345964 |
| 0.3 | −0.39330802 | −0.39330801 |
| 0.33 | −0.33926039 | −0.33926039 |

5.2 At 19 values of K from 0.001 to 0.333, F changes sign once on my samples (up to σ = 100; up to σ = 2000 at six values). The change is always at (σ+1)/K between 1.9 and 2.2.

5.3 The value σ = −K is not a zero of F for K < 1/3: F(−K) = 0.93, 0.47, 0.0276, 0.00236 at K = 0.01, 0.1, 0.3, 0.33. It is special only because β vanishes there on the gauge solution.

5.4 As K → 1/3, c → 0. Then F(−1) → 0 and F(−K) → 0, both in proportion to c. This is consistent with sigma_2 → −1 from below and σ* → −K from below in scan.csv. At K = 1/3 the background is smooth at the cone, and the mode becomes the gauge solution.

5.5 The column D_at_minus1 of scan.csv is the kss.py determinant with another normalization. It cannot be compared with F(−1) without its factors. I compared with the closed formula instead.

## 6. Corrected statement

6.1 **Theorem.** Let 0 < k² < 1/3. Then:
- (a) kH < 1 on 0 < t < 1, and φ̊ = −(λ₀/k)t + ct^{1+κ} + O(t²) with c > 0.
- (b) There are a real σ* > −1 and a nonzero solution e^{σ*s}(ρ, w, n)(z) of all four linearized equations that is analytic at the center, such that ρ and w are equal to a₀ + a₁t + t²F(t, t^κ) near the cone, with F analytic (both ingoing amplitudes vanish). It is not pure gauge, and it is not a combination of S and T.

6.2 Not part of the theorem: σ* < −k², the value −1 + 2k² + …, uniqueness, simplicity, bounds uniform in k, and any nonlinear statement.

6.3 Consequence. With 4.7, the argument of THEOREM 6.2–6.4 applies to every 0 < k² < 1/3. So the bounds of SZ Theorems 3.1 and 3.2 and of Z Theorem 2.17 fail for every such k, hence for all small k. This does not use SZ Proposition 5.26 or (5.110). It depends on Lemma U, on the exact mode system, and on the hand arguments here. The nonlinear theorem of Z still needs assumption D.

## 7. Status

| Part | Status |
|---|---|
| c > 0, H < 1/k | proved |
| F holomorphic near [−1, ∞) | proved with 4.2, 4.3 |
| F(−1) < 0 | proved |
| F > 0 for large σ | proved with 4.6 |
| zero of F gives a mode in the data class | proved with 4.7, for every σ* > −1 |
| not gauge | proved |
| σ* < −k² | open; reduces to β₂(−k²) < 0 |
| uniqueness, rate 2k² | numerical only |

## 8. Not checked

- 8.1 A second reader has not read 4.2, 4.3, 4.6, 4.7. Before use, a reader should check 4.6 and 4.7 first.
- 8.2 The exact identities of constraint_cert.py (Lemma U, equality with the SZ system) were not rerun. I used them.
- 8.3 Christodoulou 1994 was not read. The two Christodoulou 1999 papers in papers/ were not read for this review; I used no statement from them.
- 8.4 SZ: I read Proposition 2.1, the function spaces, and Theorems 3.1 and 3.2. I did not read the SZ proofs again, and I did not open Z. The Z statements are quoted from THEOREM.md.
- 8.5 All numerics are double precision, not certified. Complex zeros of F were not searched.
- 8.6 Sections 4 to 6 of FEEDBACK.md were not reviewed.

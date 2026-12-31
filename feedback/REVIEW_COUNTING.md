# Referee report on COUNTING.md

Date: 2026-12-28. One referee. My hand arguments have no second reader. Labels: [S] exact algebra by my own script, [P] hand proof here, [N] floating point, [Q] text that I read in the source.
Scripts and logs: `review_counting/`. I did not modify any existing file. Notation as in COUNTING.md: K = k², q = 1 − K, κ = K/q, ν = λ − 1, l = −log t, ξ = l/(2q).

## 1. Verdicts

| claim | verdict |
|---|---|
| 1. ∇ₐ(Z∇ᵃX) = 0 on every background | CORRECT AFTER REPAIR: the identity is exact. The statement needs its domain: dr∧dφ ≠ 0 and A ≠ 0. X diverges at A = 0 for smooth perturbations (2.3) |
| 2. Rates with Re λ > 1 are bound states; real, simple, below 2; counted by zeros at λ = 1 | CORRECT. Two small gaps in the text, both closed (3.3, 3.4) |
| 3. No physical mode with Re λ ≥ 1 for K ≤ 1/3 | CORRECT, in the class of perturbations that are bounded at the cone, and apart from time translation itself |
| 4. Smooth interior with κ in (n, n+1) for every n ≥ 1; K = 1/3 is the only one with K ≤ 1/2 | CORRECT |
| 5. The n-th smooth interior has n growing rates, n = 0 to 7 | CORRECT as a numerical statement. I confirm it by an independent winding-number count, and this settles the rate at n = 7 that the author had not converged |
| 6. Sign at λ = 1 equals the sign of ∫(G²)′g₀; negative needs K > 1/3; first at 0.5345 | CORRECT. The first two parts are proved. "First at 0.5345" is numerical. The sign gives only the parity of the count (6.3) |
| 7. F(0) ≠ 0; the sign of F(0) is the criterion | CORRECT, with "criterion" read as parity |
| 8. Z has poles inside the cone of the threshold solution, so the count does not apply | CORRECT AFTER REPAIR: double poles and double zeros. X is regular at the poles and singular at the zeros. So 8.3 of the file points to the wrong curve (7.4) |

I found no false step that changes a result.

## 2. Claim 1

2.1 **Derivation from the field equations** (`master.py`) [S].
- Metric ds² = −g²(1−μ)du² − 2g du dr + r²dΩ, with general g(u,r), m(u,r), φ(u,r). I computed the Ricci tensor. The uu, ur, rr, and θθ components of Ric = 2dφdφ follow from β_r = rφ_r², the two mass equations, and the wave equation, with β = log g.
- I linearized in this gauge, (δφ, δm, δβ), eliminated all mixed derivatives, and put X = δφ − δm/(r²A).
- The residual of ∇ₐ(Z∇ᵃX) is exactly 0 at three random rational jets, where one term has size 11 to 68. This is an exact evaluation at random points, not a symbolic expansion. The author's `sym_master.py` is the symbolic proof, in other variables.
- Controls: Z/r in place of Z gives −0.4, −3.1, −4.3. X = δφ gives 22, 4.5, −1.7e5.
- A² − NB = φ_u²/g², with φ_u at fixed r. So Z = r²(ḡφ_r/φ_u − 1)², as stated.

2.2 **Is the scalar equation the full system?** Yes, where A ≠ 0 and dr∧dφ ≠ 0 [P].
- X = 0 means that m is the same function of (r, φ). That function gives A, B, N, so it gives the metric. So X = 0 exactly for coordinate changes.
- Conversely, a solution of (2.1) of the file gives the mass equations and the wave equation. The file does not show that all Einstein equations then hold. Proof: the mass equations leave only an error E_ab = s rₐr_b. The Bianchi identity, contracted with the vector n orthogonal to dr, gives s n^b∂_bN = 0. Here n^b∂_bN is −2/r times m_φ n^b∂_bφ, which is not 0 when A ≠ 0 and dr∧dφ ≠ 0. So s = 0.
- Count: one second-order equation has two free functions of one variable on a Cauchy slice. This is the scalar field. A change of the central mass is also a solution, with X ~ r^{−3}. Regularity at the center removes it.
- Center: if φ_u ≠ 0 there, then A ~ r and Z ~ r⁴. The exponents of X are 0 and −3. A regular center corresponds exactly to bounded X.

2.3 **Where the variable or the equation degenerates.**

| place | Z | X for a smooth perturbation |
|---|---|---|
| center, φ_u ≠ 0 | zero of order 4 | smooth |
| ⟨∇r,∇φ⟩ = 0 (there dr∧dm = 0) | zero of order 2 | diverges as 1/distance |
| dr∧dφ = 0 (φ_u = 0 at fixed r; there also dr∧dm = 0) | pole of order 2 | smooth, with ⟨∇(φ_u),∇X⟩ = 0 on the curve |
| φ_v = 0 or φ_u = 0 in double-null coordinates | regular, Z = r² | smooth |
| μ = constant curves | no degeneration | smooth |

- "X = δφ at fixed (r, m)" is literally undefined on both kinds of curve, because dr∧dm = r²A dr∧dφ. The formula X = δφ − δm/(r²A) at fixed r extends it across dr∧dφ = 0, because dm = r²(A dφ − ½B dr) holds there too.
- The file says that the equation "is regular where Z has no zero or pole". This is true. It does not say that X itself fails at A = 0.
- Repair: W = r²A X = r²A δφ − δm is smooth on both kinds of curve, for every smooth perturbation. Its equation still has singular coefficients.
- Test (`across.py`) [N]: at φ_u = 0, X = −0.4465 and ⟨∇φ_u,∇X⟩ = 7e−9, while its three terms are −3.4, 1.6, 1.8. At distance 0.05R the sum is −0.23 and 0.87. At A = 0, X times the distance is −0.1216, −0.1235, −0.1237 at distances 1e−2, 1e−3, 1e−4.

2.4 **Nonlinear test** (`nonlin.py`) [N]. Backgrounds: a sum of two profiles, max μ = 0.27 and 0.05, neither self-similar nor near the threshold. X comes from differences of full evolutions with amplitude ±ε.
- In windows without a singular curve the relative residual is 4e−8 to 3e−5, for ε = 1e−3 and 1e−4.
- Controls with r¹ and r³ in Z give 0.025 to 0.19 in the same windows.
- Windows with a singular curve give a residual near 1, because the numerical method differentiates through the singularity. The author reports the same.

## 3. Claim 2

3.1 **Reduction: CORRECT.** I derived the mode equation again from ζ, θ, and t = (−v)(−u)^{−q}: Y″ + (2a + 2 − 2λ)Y′ − 2λaY = 0, with a = G′/G and Y = e^{νξ}g. This is (2.7) of the file. The potential V = (G″ + 2G′)/G is correct.

3.2 **Operator.** −d²/dξ² + V acts on L²(0,∞; dξ) for ψ = Gg. For g the weight is G²dξ.
- Center: V ~ 2/ξ², limit point. The regular solution ψ ~ ξ² is selected. No boundary condition is needed.
- Cone (ξ = ∞): V → 0 as e^{−2Kξ} or e^{−2qξ}, whichever is slower. It is limit point, with essential spectrum [0, ∞).
- A mode is X = e^{λs}e^{νξ}g. The two behaviors at the cone are X ~ constant and X ~ t^{−ν/q}. For Re ν > 0 the second is unbounded. Bounded X means g ~ e^{−νξ}, so ψ is in L². So −ν² is a real negative eigenvalue, and ν is real. This excludes complex rates with Re λ > 1.
- The gauge solution of the double-null form has the exponent t^{−(σ+K)/q}. It does not appear in X. So bounded X means that the mode is bounded after a gauge change. This is the correct physical condition.
- λ < 2: at ν = 1 the center-regular solution is ψ = e^ξG > 0. So there is no eigenvalue at or below −1. This uses G > 0, that is S > 0, and the identity for S′ in 2.6.3 is correct.

3.3 **Small gap, closed: μ/(1−μ) ≥ 0** (2.6.1 states it without proof).
- g = [K²p − 2KqpY − qY²]/(Kp(1+qp)) (`alg.py`). On g = 0, g′ has the sign of S. S > 0 is proved in 2.6.3 without use of g. So g stays ≥ 0, Y² ≤ K²p/q, and the orbit exists for all l.
- On the strong direction p = qY²/(K(1+K)), which gives g = −1, as the file states.

3.4 **Small error in the text of 3.2.** The file counts "one [zero] that has moved to infinity from sign(g₀) ≠ sign(g₀′)". If g₀ ~ a + bξ with ab < 0, the zero is at a finite ξ, beyond the computed interval. So the rule is the ordinary one: number of eigenvalues = number of zeros on (0, ∞). If b = 0 there is no eigenvalue from it. The count is not affected.

3.5 **Independent spectra** [N].
- `css.py`: matrix of the quadratic form ∫G²f′² + (G²)′f², own background code, 20 values of K from 0.02 to 0.94. The rates agree with the file to 1e−5. The zero count agrees at every K that both lists contain.
- At K = 0.54 the zero count is 1, but my matrix list is empty. The binding energy there is about 7e−5, below my cutoff of 2e−4. This is not a conflict.
- Bondi linearization (`bondi.log`; code of the previous review, N = 56 and 80): the largest rates are 1.06396, 1.24205, 1.33908. `spec.py` gives 1.063957, 1.242050, 1.339082.

## 4. Claim 3

4.1 **Algebra: CORRECT.** I checked the factor T of the resultant by hand from the logged polynomials: every coefficient in K is positive for 0 < w < 1, except 3w⁴(2w−1)², which is ≥ 0. n has negative leading and positive constant coefficient in s, so it has one positive root, which depends continuously on (K, w). So n′ has one sign there. On a 500 × 500 grid n′ > 0 at every point [N].

4.2 **Use of w < 1: CORRECT.** On 35 orbits with K ≤ 1/3, G′/(Gp) ≥ 2.67 and w − 1 ≤ 1.5e−14 [N].

4.3 **Consistency with the growing mode for K < 1/3.** There is no conflict.
- That mode has λ ≈ 2K < 1, so ν < 0. Both cone behaviors of X are then bounded, and boundedness selects nothing. The mode is selected by a finer condition: the coefficient of t^{|ν|/q} must vanish (REVIEW_K.md 4.1).
- Claim 3 holds in the largest natural class (bounded X), so also in every smaller class. For λ < 1 the count depends on the class.

4.4 **Regularity classes.**

| statement | class |
|---|---|
| claims 2 and 3 (Re λ ≥ 1) | X bounded at the cone. All smaller classes give the same modes, up to the regularity of the background |
| growing mode, K < 1/3 | both ingoing amplitudes vanish: a₀ + a₁t + t²F(t, t^κ) |
| claim 5, rates in (0, 1) | background and perturbation analytic at the cone |

4.5 Wording: "no physical mode has Re λ ≥ 1" must say "except time translation", which has X = 0.

## 5. Claims 4 and 5

5.1 **Claim 4: CORRECT.**
- The function that changes sign is C(K), the coefficient of p^κ. For a fixed regular orbit, the terms A_n pⁿ + C p^κ stay bounded as κ → n. So C = −R_n/(κ−n) + O(1). With y = (w − first terms)/pⁿ: p y_p = (κ−n)y − R_n + O(p), and y grows at most as a logarithm, so the remainder is uniform.
- R_n > 0, because every coefficient of the recursion is positive and κ − j > 0 for j < n. So C → −∞ at n⁺ and +∞ at (n+1)⁻. C is continuous between. The intermediate value theorem gives a zero.
- Resonant values κ = n: the term pⁿ log p has coefficient R_n ≠ 0. Not smooth. Values κ = 1/m give no resonance, because p′ is divisible by p.
- 1/3 < K < 1/2: I > 0 at the center. On I = 0, I′ > 0, because κ > 1/2 and w < 1 there. The curve C = 0 has I/p < 0. This excludes C = 0. K = 1/2 is κ = 1 with R₁ = 3.
- "Sequence" needs isolated zeros in each interval. This follows if C is real-analytic in K, which the file does not state.

5.2 **Values** (`spec.py`, `spec2.py`, double precision, two matching points) [N]: 1/3, 0.5761319757, 0.6968790018, 0.7655895725, 0.8093510178, 0.8395110413. They agree with the file to about 1e−9 (n = 4 and 5 to 4e−10 between matching points).
- My first scan showed extra zeros at κ = 0.904 and 1.044, at matching point p₀ = 0.03 only. They vanish at p₀ = 0.015. At p₀ = 0.01 and 0.003 the function has one sign there. The cause is the small radius of the series near κ = 1.
- I found one zero in each interval for n = 1 to 5. Uniqueness is not proved.

5.3 **Mode counts** [N]. Method: Wronskian of a power series in p at the cone and an ODE solution from the center, with complex λ. The simple poles at λ = 1 − qj are removed. I computed the winding number on the box −0.02 or −0.1 < Re λ < 2.5, abs(Im λ) < 3 and < 12. Controls: two matching points, two series lengths, two contour samplings. The largest phase step is 0.52.

| n | winding number, including the shift at 0 | rates above 0 |
|---|---|---|
| 0 | 1 | none |
| 1 | 2 | 1.063957 |
| 2 | 3 | 1.242050, 0.669398 |
| 3 | 4 | 1.339082, 0.813936, 0.495294 |
| 4 | 5 | 1.399453, 0.907242, 0.623997, 0.394629 |
| 5 | 6 | 1.440460, 0.972062, 0.714996, 0.510014, 0.328531 |
| 6 | 7 | 1.470071, 1.019600, 0.782394, 0.596368, 0.432722, 0.281639 |
| 7 | 8 | 1.492431, 1.055911, 0.834199, 0.663147, 0.513841, 0.376437, 0.246576 |

- So the count is n, and all rates are real, within the box. The entry 0.247 (*) of the file is 0.246576.
- Complex rates with abs(Im λ) > 12 and 0 < Re λ < 1 are not excluded.

## 6. Claims 6 and 7

6.1 **Formula: CORRECT.** Integral and boundary value agree to all 7 printed digits at 20 values of K. Examples:

| K | ∫(G²)′g₀dξ | rates above 1 |
|---|---|---|
| 0.1 | +11.12 | 0 |
| 0.3 | +0.8478 | 0 |
| 0.52 | +8.643e−3 | 0 |
| 0.55 | −7.005e−3 | 1 |
| 0.57613 | −1.464e−2 | 1 |
| 0.86 | +1.607e−4 | 2 |
| 0.94 | −3.221e−5 | 3 |

6.2 The integral changes sign at K = 0.5345186, 0.8524503, 0.9308563. The file has 0.53452, 0.85245, 0.93086.

6.3 **Limit of the statement.** The sign is the parity of the count. For 0.8525 < K < 0.9309 the sign is positive and two rates exceed 1. So a negative sign is sufficient for a rate above 1, not necessary. Table 7.1 of the file can be read otherwise.

6.4 The remark that the integral is the derivative of the Bondi mode function "up to a positive factor" is not proved in the file. I did not test the factor.

6.5 **Claim 7: CORRECT.**
- F(0) from the referee code of REVIEW_K.md: +0.5441, +0.2770, +0.1258, +0.0927 at K = 0.1, 0.2, 0.3, 1/3. It is not 0. F > 0 for large σ, so the parity is even, as it must be.
- `kss.py`, in its own sign normalization: qD(0) = −0.777, −0.411, −0.255, −0.036, +0.044, +0.136 at K = 0.1, 0.3, 0.4, 0.52, 0.55, 0.57613. The ratio to K g₀′(∞) is between −0.39 and −0.22 at these values. So D(0) changes sign with the integral.
- Reason: at σ = 0 time translation is the gauge solution G_σ. Its amplitude is proportional to e₁ = −K/q ≠ 0 (FEEDBACK.md 3.3.7). So it moves the cone and is not admissible in that gauge. The solutions that FEEDBACK.md 5.6 calls admissible, S and T, are at σ = −1, not at σ = 0. So SMOOTH_CASE.md 5.2.2 is wrong, and FEEDBACK.md 3.3 is not in conflict with the correction.
- The file's relation D = C(σ)(σ+K)γ(σ+1) holds for σ > 0, and C ~ σ as σ → 0. At σ = −K it does not give D = 0 for K < 1/3, because γ has a pole there. REVIEW_K.md 5.3 has F(−K) ≠ 0.

## 7. Claim 8

7.1 **Location** (`dss.py`; saved runs, two data families, own cone tracing, two half echoes, 59 and 57 snapshots) [N].
- φ_u = 0 at fixed r: one curve per half echo. It enters through the cone and reaches the center after about 1.1 of the 1.72 units of T. At a given time there are 0 or 1 poles. 73 and 75 percent of the snapshots have one. The snapshots are not uniform in T. In T the fraction is about 65 percent, and the file has 10 of 16.
- ⟨∇r,∇φ⟩ = 0: one or two zeros at every time. This agrees with the file.
- The pole curve is spacelike at all sampled points.

7.2 **Order.** The local power of Z is −1.99 at φ_u = 0 and 2.01 at A = 0. So the poles and zeros are double. This also follows from Z = r²(ζ+θ)²/(ζ−θ)².

7.3 **Weak sense.**
- At zeros of Z: X ~ a/s, with s the distance. The flux Z∇X extends smoothly across the curve. The equation for the flux holds there in the ordinary sense. The equation alone does not fix the regular part of X on the other side; smoothness of W does.
- At poles of Z: X is smooth, but Z∇X ~ 1/s is not locally integrable. The ordinary weak form is not defined. The equation multiplied by φ_u³ holds classically and gives ⟨∇φ_u,∇X⟩ = 0 on the curve. The local exponents are 0 and 3. In the finite-part sense the equation holds, and it forces the coefficient of s³ to be equal on both sides [formal, by the one-dimensional model].
- The energy form ∫Z(∇X)² is not defined. So the count of Section 3 does not apply. The conclusion of the claim is correct.

7.4 **Consequence for 8.3 of the file.** It proposes to find "a variable that is regular at φ_u = 0". X already is regular there. X fails at A = 0. W is regular at both. What is missing is a form of the equation with a definite sign, not a regular variable.

## 8. Literature

8.1 **Known: the first two rows of the table.** gr-qc/0207096 is by Brady, Choptuik, Gundlach, and Neilsen (2002), not by Harada and Maeda [Q]. It finds the analytic solutions at 4πκ² = 1/3 and ≃ 0.577. "There is one physical unstable mode with λ ≃ 1.065 when 4πκ² = 0.577." For 1/3 it "found only the two gauge modes as expected". It expects "analytic solutions for isolated values of κ". COUNTING.md must cite it for n = 0 and n = 1.

8.2 **The pattern is known in other models.**
- Harada and Maeda, gr-qc/0101064 [Q], for isothermal fluids with small pressure: "It is expected ... that the solution with n oscillations has n repulsive modes." They count 0, 1, and 2 modes for solutions with 0, 1, and 2 oscillations.
- Bizoń, math-ph/9910026 [search summary only]: a countable family of self-similar wave maps, where the number of unstable modes equals the index.

8.3 I found no source for the infinite family K_n of the massless scalar field, for its mode counts at n ≥ 2, or for the equation of claim 1 and the variable X. The search was short: 8 web queries and 4 arXiv queries. gr-qc/9704040, gr-qc/9811001, and gr-qc/0311014 were seen only as search summaries. Christodoulou's papers and the work of Gundlach and Martín-García were not opened for this question. This is not evidence of novelty.

## 9. Errors by severity

| severity | item | section |
|---|---|---|
| medium | X diverges at A = 0 for smooth perturbations; the file does not say it, and 8.3 names the wrong curve | 2.3, 7.4 |
| medium | n = 0 and n = 1 of the main table are published since 2002; no citation | 8.1 |
| small | the converse in 2.1 (all Einstein equations) is not shown; closed | 2.2 |
| small | μ ≥ 0 on the interior stated without proof; closed | 3.3 |
| small | "zero at infinity" is a zero at finite ξ | 3.4 |
| small | the sign at λ = 1 is a parity, not a criterion for existence | 6.3 |
| small | "except time translation" missing in 1.4 | 4.5 |

## 10. Not checked

- 10.1 The finite-part formula 3.9 and its parity argument.
- 10.2 The threshold multipliers of 6.1 and the formula 6.2.
- 10.3 The counts of sign changes of ∂_u h, and all rows with n ≥ 8 except the zeros of the integral in 6.2.
- 10.4 Rates with abs(Im λ) > 12 and Re λ < 1. No interval arithmetic: claims 5 and 6 stay numerical.
- 10.5 The exterior result used in 7.2 of the file.
- 10.6 Uniqueness of the smooth interior in each interval, and analyticity of C(K) in K.
- 10.7 An early version of `dss.py` used ∂_u h in place of φ_u and gave wrong pole positions. I found it by comparison with the author's list and corrected it. The log is from the corrected script.

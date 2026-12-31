# Second reading of the growing-mode theorem for all 0 < k² < 1/3

Date: 2026-12-29. One reader. Hand arguments below are not machine-checked, except the identities named as such.
Read: THEOREM.md, SMALL_K.md, FEEDBACK.md Section 3, REVIEW_K.md, SZ_CONFLICT.md, REVIEW_INEQUALITY.md, INEQUALITY.md Section 3, ADVERSARY.md Section 3, Coeff.lean, constraint_cert.py, fields.py. NOTES.md was not read (Section 8).
Scripts: second_read/ (algebra2.py, mode2.py, ends.py, and logs).

## 1. Verdict

1.1 The existence theorem is **proved for every 0 < k² < 1/3**, as a hand proof plus exact computer algebra. No step uses a sampled value of k, a floating-point number, or an interval certificate.

1.2 The four repairs of the first referee (REVIEW_K.md 4.2, 4.3, 4.6, 4.7) are correct. I found three omissions in 4.6 and 4.7. All are small, and Section 4 closes them.

1.3 The rate "about 2k² for small k" is **not** part of this proof. It comes from a different proof (INEQUALITY.md 3.11 with REVIEW_INEQUALITY.md 4.2 and 4.3), valid for k < k₀ with k₀ not explicit.

1.4 The proof gives σ* > −1. It does not give σ* < −k², uniqueness, or simplicity.

## 2. Exact statement

2.1 **Notation.** k > 0, K = k², q = 1 − K, κ = K/q. Coordinates: u < 0, v ≤ 0, s = −log(−u), z = v/(−u)^q, t = −z, θ = t d/dt. The center is t = 1. The past light cone of the singular point is t = 0. Units: Ric = 2 dφ dφ.
Background: r = e^{−s} r̊(z), φ = φ̊(z) + ks, m = e^{−s} m̊(z), regular at the center, r̊ = 1 and φ̊ = 0 at t = 0. This background is unique for each k up to scaling. λ₀ = −θr̊/t at t = 0, and λ₀ > 0. R′ = dr̊/dz at the center, and R′ > 0.

2.2 **Theorem.** Let 0 < K < 1/3.
- (a) φ̊ = −(λ₀/k) t + c t^{1+κ} + O(t²) with c > 0.
- (b) There are a real number σ* > −1 and a nonzero triple of real functions (ρ, w, n)(z) on −1 ≤ z ≤ 0 such that e^{σ*s}(ρ, w, n) solves all four linearized equations (r-wave, scalar wave, both mass equations) for the perturbations of r, of rφ̊ (that is, r̊δφ + φ̊δr), and of m.
- (c) The triple is analytic at z = −1 and ρ = w = n = 0 there.
- (d) Near z = 0, ρ and w have the form a₀ + a₁t + t² 𝓕(t, t^κ), with 𝓕 analytic in both arguments. So ρ, w ∈ 𝒞_N^{α,δ}([−1,0]) for all α < 2, all N, and 0 < δ ≤ min(2 − α, κ).
- (e) The solution is not a coordinate change of the background, not the field shift T = (0, r̊, 0), not the scaling solution S = (r̊, r̊φ̊, m̊), not a time translation, not a change of k, and not a linear combination of these.

2.3 **Meaning of "growing".** The perturbation e^{σ*s}ρ is compared with the background r = e^{−s} r̊. The ratio grows as e^{(σ*+1)s} = (−u)^{−(σ*+1)}, and σ* + 1 > 0. The absolute size of δr can still tend to 0.

2.4 **Points that a reader can misunderstand.**
- 2.4.1 "Regular at the cone" must mean (d), not "C¹". For −1 < σ < −q, C¹ is weaker than (d), and the C¹ version is true for a trivial reason (REVIEW_K.md 4.1). I agree with that correction.
- 2.4.2 δφ = (w − φ̊ρ)/r̊ contains −a₀c t^{1+κ}. So δφ itself has only the threshold regularity C^{1,κ} when a₀ ≠ 0. The class above the threshold holds for (δr, w). THEOREM.md 6.4 removes this term with a coordinate change.
- 2.4.3 The domain is the closed past of the singular point only. The theorem says nothing about the exterior. The interior part does not depend on the exterior extension.
- 2.4.4 The theorem is pointwise in K. σ* and all constants may depend on K without a uniform bound.
- 2.4.5 The theorem is linear. A nonlinear statement needs differentiability of the solution map (assumption D, THEOREM.md 6.5).

## 3. The proof, step by step

Symbols: p = −θ log r̊ > 0, H = r̊θφ̊/θr̊, W̄ = kH, ′ = −θ = d/dℓ, ℓ = −log t, x = 1 − t. g = μ/(1−μ), with μ the background mass ratio 2m/r. e₁ = −(σ+K)/q, e₂ = e₁ + κ = −σ/q. For a mode with components (r, W, m): y₁ = θr, ω = θW − y₁/k, J = K(2+K+σ)r − 2(1+K)²m, K_c = −KW − J/k. Φ = φ̊, with Φ = 0 at the cone.

| Step | Content | Verdict |
|---|---|---|
| 3.1 | Mode equations = linearization of the double-null system | CORRECT. Exact identity (constraint_cert.py check 1, rerun). My own derivation in other variables (mode2.py) gives the same rates to the accuracy of the runs. |
| 3.2 | Background exists on 0 < t ≤ 1, and all coefficients are regular there | CORRECT AFTER REPAIR (4.1) |
| 3.3 | c > 0 | CORRECT |
| 3.4 | Lemma U: center-regular solutions satisfy the fourth equation | CORRECT. Checks 2, 3, and 4 rerun. |
| 3.5 | Center-regular solutions form a 2-dimensional space, analytic in σ | CORRECT |
| 3.6 | F(σ) is continuous on [−1, ∞) (REVIEW_K 4.2) | CORRECT |
| 3.7 | Value of the first amplitude at σ = −1 (REVIEW_K 4.3) | CORRECT |
| 3.8 | F(−1) < 0 | CORRECT |
| 3.9 | F > 0 for large σ (REVIEW_K 4.6) | CORRECT AFTER REPAIR (4.1) |
| 3.10 | A zero of F gives a mode with property (d) (REVIEW_K 4.7) | CORRECT AFTER REPAIR (4.2, 4.3) |
| 3.11 | The mode is not a symmetry and not gauge (REVIEW_K 4.8) | CORRECT |
| 3.12 | Failure of the Singh–Zheng linear bounds for every K | CORRECT, given THEOREM.md 6 with the change in 3.12 |

3.3 **c > 0.** Let I = 2W̄(1+W̄)p − κ(1−W̄).
- On I = 0, I′ = −κ(1−2κ)(1−W̄)(1+2W̄)/(1+W̄)². At the center I = −K(1−3K)x/(3q²) + O(x²). Both are checked again by sympy (algebra2.py, 1 and 2).
- So I < 0 on 0 < t < 1, hence 0 < W̄ < 1. Then p′ ≤ −p gives p = O(t), and W̄ → 1. So c ≥ 0.
- If c = 0, integration of the equation for 1 − W̄ from t = 0 gives 1 − W̄ = (1+K)q p/(K(1−2K)) + o(p). Then I/p → 3(1−3K)/(1−2K) > 0, a contradiction. This uses κ < 1 only.
- 1 − 3K > 0 is used three times. The argument covers every K in (0, 1/3), with no lower limit.

3.6 **Continuity.** I checked the exponents.
- The forcing terms of (1+σ)y₁ − ρJ and (q+σ)ω − ρK_c have the size t^{1+m₁}, where m₁ = min(e₁, 1) − ε. (Here ρ = −p.) If e₁ < 0, the terms ρ²(r, W, m) have the size t^{2+m₁}, which is smaller.
- After division by t^{e₁} or t^{e₂} the exponents are at least 1 − ε and 1 − κ − ε. For e₁ slightly above 1 they are 2 − e₁ − ε and 2 − e₂ − ε. All are positive because κ < 1/2.
- So β̃ = lim t^{−e₁}[(1+σ)y₁ − ρJ] and γ̃ = lim t^{−e₂}[(q+σ)ω − ρK_c] are locally uniform limits of analytic functions of σ. The points σ = −q, −K, 0, and K cause no singularity.

3.7 **σ = −1.** The constraint gives J = −(1+σ)G + O(t^{m₁}), G = [K(2+K+σ)r + 2k(1+K)W]/(K−σ) (algebra2.py, 5).
- So β = β̃/(1+σ) = lim t^{−e₁}(y₁ + ρG) for σ ≠ −1. The right side is regular at −1. Convergence is uniform on a circle around −1, hence inside it by the maximum principle.

3.8 **Left end.** At σ = −1 the center-regular space is span{S, T}. Direct evaluation gives:
- β_T = −2kλ₀. γ̃_T = 0, because the terms −K·(−λ₀t) and −ρK_c = −Kλ₀t cancel at order t, and r̊ has no t^{1+κ} term.
- β_S = −λ₀(1+K). γ̃_S = −K(1+κ)c, because J = 0 and W = 0 at the cone for S.
- With columns (S − φ̊(−1)T)/R′ and T/R′: F(−1) = β₁γ̃₂ − β₂γ̃₁ = −2k³(1+κ)λ₀c/R′² < 0. The sign holds for every K in (0, 1/3), because it depends only on c > 0.

3.9 **Right end.** I repeated all estimates of REVIEW_K.md 4.6.
- The exact decompositions are checked by sympy (algebra2.py, 6).
- The bound p ≤ t/x: p′ ≤ −p − p² gives (1/p + 1)′ ≥ 1/p + 1, and 1/p → 0 at the center. So 1/p + 1 ≥ e^ℓ = 1/t.
- The only logarithm is ∫min(1, 1/(σx))dx = (1 + log σ)/σ, from the mass term.
- The final inequality Y ≤ C(1 + Y (log σ)/σ) is closed, because Y(t) is finite for each t > 0 and C does not depend on t.
- Result: (q+σ)^{−1}F → A∞ > 0. C depends on K. This is allowed, because the intermediate value theorem is applied at one fixed K.

3.10 **Intermediate value theorem.** F is real and continuous on [−1, ∞), F(−1) < 0, and F > 0 for large σ. So F(σ*) = 0 with σ* > −1.

3.11 **Not gauge.**
- A coordinate change that keeps the double-null form and the center is given by one function b(v). If it is an exponential in s, then b is a power of −v. This gives one solution G_σ for each σ.
- G_σ contains q t^{e₁} r̊_z. Its first amplitude is proportional to e₁qλ₀(1+σ), which is not 0 for σ > −1, σ ≠ −K.
- At σ = −K its first amplitude is 0, and its second amplitude is −(1−2K)K(1+κ)c ≠ 0.
- So G_σ does not have property (d) for any σ > −1. Time translation is G₀ (rate σ = 0, e₁ = −κ).
- T and S have the rate −1. The derivative in k has the time dependence e^{−s}(polynomial in s). A solution e^{σ*s}(…) with σ* > −1 is linearly independent of all of them. If a combination were equal to the mode, comparison of the time dependence would leave only G_σ*.

3.12 **Consequence for Singh–Zheng.** Their bounds require δr − c₀r = O((−u)^{α′q}) with α′q > 1. The mode has δr ~ (−u)^{−σ*} with −σ* < 1. So the bounds fail for every σ* > −1. This includes the case σ* ≥ −K. One line of THEOREM.md 6.2 changes: if ρ = w = 0, then θn = pH²n, and regularity at the center gives n = 0.

## 4. Repairs that I add

4.1 **Positivity of g (missing in 3.2 and 3.9).** REVIEW_K.md 4.6 divides by 1 + g and uses 0 ≤ g ≤ Cx². The formula for g is a difference, so the sign is not visible.
- Exact identity along the background: g′ = p(1+g)(H² − g) (algebra2.py, 4).
- At the center g = H²/3 + … > 0. On g = 0, g′ = pH² > 0. So g > 0 on 0 < t < 1.
- Also g′ < 0 when g > H², and 0 < H < 1/k. So 0 < g ≤ 1/K. Hence 1 + g > 0, μ < 1, and 1 + qp > 0, and all coefficients are regular on 0 < t < 1. g = O(x²) follows from analyticity at the center. ∎

4.2 **The second amplitude of the regular series vanishes (missing in REVIEW_K.md 4.7 (iii)).** For −1 < σ < −q we have 1 < e₂ < 1 + κ. The referee uses that every element of the 3-dimensional series space 𝒪 has zero amplitudes. The bound ω = O(t) does not show this, because t/t^{e₂} → ∞.
- Repair. Put E₂ = (q+σ)ω − ρK_c. It satisfies qθE₂ + σE₂ = F̃₂. On 𝒪, y₁ and ω are O(t), so F̃₂ is a series that starts at t².
- Compare the coefficients of t^{1+bκ}, b ≥ 0: (q(1+bκ) + σ) × (coefficient) = 0. The factor is q + σ + Kb. For b = 0 it is not 0 because σ ≠ −q. For b ≥ 1 it is at least 1 + σ > 0.
- So E₂ = O(t²) and t^{−e₂}E₂ → 0. The first amplitude is 0 because e₁ < 1. ∎
- Uniqueness step, written out. Let y be the difference of the mode and the element of 𝒪 with the same limits. Put N(t) = sup_{s≤t}|y(s)|/s, which is finite. Both forcings are O(s²N), and e₁ < 1, e₂ < 2. So the two functionals are O(t²N), then y₁, ω = O(t²N), and r, W, m = O(t²N). Hence N ≤ CtN, so N = 0 for small t, and y = 0 everywhere. ∎

4.3 **The case σ* = −q (incomplete in REVIEW_K.md 4.7 (v)).** Here q + σ = 0, so E₂ contains no ω and does not bound ω.
- γ̃ = 0 gives K_c = 0 at t = 0. First, e₁ = 1 − κ and β̃ = 0 give y₁ = O(t).
- Use the equation of ω itself: qθω − qω = ρK_c + O(t^{2−ε}) = O(t^{2−ε}). So ω = C₁t + O(t^{2−ε}).
- The series space now has the constraint K_c(0) = 0 and one extra free coefficient, of t in ω. Its dimension is again 3. Subtract the element with the same limits and the same C₁. Then ω/t → 0 for the difference, and the argument of 4.2 applies with ω = (t/q)∫₀ᵗ s^{−1}(forcing) ds/s. ∎

4.4 **Rows.** The t¹ rows are constant in t^κ because the operators have the factors 1 + σ + Kb and q + σ + Kb, which are not 0 for b ≥ 1, and the forcing at order t is constant. This confirms REVIEW_K.md 4.7 (iv).

## 5. The questions of the brief

5.1 **All k or sampled k?** All k. The two signs are F(−1) < 0 (from c > 0) and F > 0 for large σ. Both are proved for each K in (0, 1/3). Uniformity in K is not needed for existence.

5.2 **K → 0.** For every K > 0 the proof applies unchanged. As K → 0, F(−1) → 0, and the point of large σ is not controlled uniformly. So this proof gives no rate. The rate λ = σ* + 1 = 2K + O(K²) for k < k₀ is the result of INEQUALITY.md and REVIEW_INEQUALITY.md.
- I checked the leading identity there: ℓ(ẇ) = 2∫wẇ is multiplied by exp(2∫a dt). For the k-family, w ≈ k e^{−Kξ}, 2∫w² = 1, and a = K. This gives 2K. (Notation of INEQUALITY.md.)
- I checked the bounds 3.11.1–3.11.6, the cone argument 4.2, and the identification 4.3. They are correct. The false step 3.11.8 is correctly repaired: the gauge solution removes the first amplitude, and boundedness of ẇ removes the second one, because λ > K.
- I read the error terms of INEQUALITY.md 3.5 to 3.8, but did not derive them again.

5.3 **K → 1/3.** c → 0 and F(−1) → 0. For every K < 1/3 the sign is strict. At K = 1/3 the curve I = 0 is an exact orbit (algebra2.py, 7), so c = 0 and the proof stops. The endpoint is not included.

5.4 **Certificates.** The certificates at K = 1/10, 1/100, 1/1000, and 1/10000 are not used in the all-K proof. They are an independent confirmation, and they add the position of σ*.

5.5 **Lean.** Coeff.lean checks only the algebra of the printed relations (5.44)–(5.45) at σ = −1. It covers no step of the all-K theorem.

## 6. Numerics (floating point, not certified)

6.1 **Method.** mode2.py derives the equations by sympy from r_uv, φ_uv, and the mass equations, in the variables δr/r, δφ, δμ. It imports nothing from the other solvers. The amplitude formulas (functionals of 3.6 and 3.7) are the same as in the proof. Run A: DOP853, tolerance 1e−12, cone cutoff t = e^{−14}. Run B: LSODA, tolerance 1e−10, cutoff e^{−12}, other center start point.

6.2 **Growing rate λ = σ* + 1.** The shooting function is negative at λ = 1.5K and positive at λ = 2.6K in both runs, at all 13 values.

| K = k² | run A | run B | λ/K | scan.csv (kss.py) |
|---|---|---|---|---|
| 0.001 | 0.0020016718 | 0.0020002575 | 2.0017 | |
| 0.003 | 0.0060168190 | 0.0060127314 | 2.0056 | |
| 0.01 | 0.0201873405 | 0.0201754395 | 2.0187 | 0.0201898929 |
| 0.03 | 0.0615199964 | 0.0614966447 | 2.0507 | 0.0615244908 |
| 0.06 | 0.1250154661 | 0.1249928488 | 2.0836 | 0.1250191684 |
| 0.1 | 0.2103705981 | 0.2103578318 | 2.1037 | 0.2103722991 |
| 0.15 | 0.3152956517 | 0.3152911977 | 2.1020 | 0.3152961223 |
| 0.2 | 0.4165402450 | 0.4165389344 | 2.0827 | 0.4165403578 |
| 0.25 | 0.5136269558 | 0.5136266145 | 2.0545 | 0.5136269806 |
| 0.3 | 0.6066919838 | 0.6066918957 | 2.0223 | 0.6066919891 |
| 0.32 | 0.6428659347 | 0.6428658845 | 2.0090 | 0.6428659374 |
| 0.33 | 0.6607396105 | 0.6607395729 | 2.0022 | 0.6607396125 |
| 0.333 | 0.6660746466 | 0.6660746122 | 2.0002 | |

- The differences come from the cutoff and the start point. With cutoff e^{−20} and start 1e−5 the rates are 0.0020019884, 0.0201898816, 0.2103722967, 0.6066919891, and 0.6607396125 at K = 0.001, 0.01, 0.1, 0.3, and 0.33. They agree with scan.csv to 1.2e−8 or better where scan.csv has the value.
- (λ/2K − 1)/K = 0.990, 0.983, 0.949, 0.847 at K = 0.001, 0.003, 0.01, 0.03. So λ ≈ 2K + 2K² for small K.
- On samples of λ in [0, 30] there is one sign change at each of six values of K. This is not a proof of uniqueness.

6.3 **Test of F(−1).** The computed value agrees with −2k³(1+κ)λ₀c (columns scaled by R′) to 1e−3 or better for K ≤ 0.2. Near 1/3 it converges slowly, as t^{1−κ}: at K = 0.33 the values are −9.01e−3, −7.88e−3, and −7.73e−3 at cutoffs e^{−14}, e^{−18}, and e^{−22}, and the formula gives −7.71e−3.

6.4 **Behavior at K → 1/3.**

| K | λ | (λ − 2K)/(1/3 − K) | a₀/A₀ of the mode | a₀/A₀ of G_{−K} | gauge-invariant size I_max | I_max/(1/3 − K) |
|---|---|---|---|---|---|---|
| 0.1 | 0.21037228 | 0.045 | −0.46807 | −0.10773 | 1.260 | 5.40 |
| 0.2 | 0.41654036 | 0.124 | −0.53837 | −0.29900 | 0.984 | 7.38 |
| 0.3 | 0.60669199 | 0.201 | −0.56973 | −0.51060 | 0.292 | 8.76 |
| 0.32 | 0.64286594 | 0.215 | −0.57440 | −0.55108 | 0.120 | 9.01 |
| 0.33 | 0.66073961 | 0.222 | −0.57662 | −0.57084 | 0.0304 | 9.13 |
| 0.333 | 0.66607465 | 0.224 | −0.57728 | −0.57670 | 0.00306 | 9.17 |
| 0.3333 | 0.66660747 | 0.224 | −0.57734 | −0.57729 | 0.000306 | 9.17 |

 a₀ and A₀ are the values of ρ and w at the cone. I = δμ − (μ′/X′)δX with X = φ + k log r; it is 0 for every coordinate change. The mode has size 1 at the center.
- The limit is λ → 2/3, that is σ* → −1/3 = −K.
- The mode does **not** merge with time translation. Time translation has σ = 0, λ = 1.
- It merges with G_{−K}, the shift v → v + constant with the matching change of u. At K = 1/3, c = 0, and G_{−K} has both amplitudes 0 (3.11). So σ = −K is an exact zero of F at K = 1/3. PROVED at K = 1/3; that σ* converges to it is NUMERICAL ONLY.
- The gauge-invariant part tends to 0 in proportion to 1/3 − K. So the physical instability disappears in the limit. This is consistent with a homogeneous limit solution without this instability. I did not check the stability of the homogeneous solution itself.

6.5 A second formulation with evolution in Bondi gauge (SZ_CONFLICT.md Section 6) gives 0.0410, 0.1035, and 0.2103 at K = 0.02, 0.05, and 0.1. I read the result and did not rerun it.

## 7. Certificates rerun

7.1 I ran run_all.sh in a copy of proof/ with an empty certificate folder. All 20 runs finished. 20 of 20 are identical to the stored files in every field except the run time (second_read/certs.log).
- Signs −, −, +, + at K = 1/10, 1/100, 1/1000, and 1/10000, at the σ values of THEOREM.md 5.2 and 5.5. The four exact tests at σ = −1 pass.
- This repeats the same code. It is not an independent implementation.

7.2 constraint_cert.py: all six exact checks pass.

7.3 cert_iv_scaling.py: both exact checks pass. The interval pilot itself (cert_iv.py runs) was not rerun.

## 8. Status and open items

8.1 **Status.** Existence of an admissible, non-gauge growing mode: proved for all 0 < k² < 1/3. Rate 2k² + O(k⁴): proved for all k below a non-explicit k₀, with the limit of my check stated in 5.2. Position in (−1, −k²): certified at the four values of 5.4, proved for k < k₀, NUMERICAL ONLY elsewhere (apart from the unreviewed interval pilot of THEOREM.md 5.6).

8.2 **Weakest step.** The estimate for large σ (3.9). It has the most inequalities, its constants are not explicit, and no computer algebra checks them. Numerics support it (REVIEW_K.md 4.6, and D(λ = 20) > 0 in mode2.log). The second weakest is 3.10, with the repairs 4.2 and 4.3, which only I have read.

8.3 **The all-K claim has no gap that needs a computation.** An optional stronger result is σ* < −K for all K. It reduces to β₂(−K) < 0, where β₂ is the first amplitude of the center-regular solution with data (r, W) = (0, x) at σ = −K (REVIEW_K.md 4.9).
- My values of β₂(−K) at K = 0.001, 0.01, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, and 0.33 are −0.032, −0.098, −0.204, −0.265, −0.299, −0.319, −0.331, −0.338, and −0.340 (columns scaled by R′). β₂ does not vanish at K = 1/3, so an interval cover can include that end.
- Work: one sign on [K₀, 1/3] with the method of cert_iv.py. THEOREM.md 5.6 estimates 30 to 50 CPU-hours for two signs on [1/1000, 3/10], so about half of that. The cone lemma must be rewritten for e₁ = 0. For K → 0, β₂(−K) ≈ −k, so a rescaled argument is needed there, or an explicit k₀ in INEQUALITY.md.

8.4 **Best next check.** Formalize 3.3, 3.8, and 3.9 in a proof assistant, or give 3.9 and 4.2 to an expert in ordinary differential equations.

8.5 **Unchecked.**
- NOTES.md was not read. The arXiv papers were not opened; statements about them are quoted from SZ_CONFLICT.md and THEOREM.md. Christodoulou 1994 was not read, so the identification of the range 0 < k² < 1/3 with his family rests on the equations and the units.
- The error terms of INEQUALITY.md 3.5 to 3.8, line by line. k₀ is not explicit.
- cert_iv.py and IV_NOTES.md. The constants of Lemma K in cert.py.
- Complex zeros of F, uniqueness, and simplicity.
- Assumption D and every nonlinear statement.

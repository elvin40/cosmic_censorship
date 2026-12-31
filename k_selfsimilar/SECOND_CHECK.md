# Second check of two proofs in REFEREE.md

Date: 2026-12-27. Second reader. Objects: REFEREE.md section 3 (u-mass constraint) and section 5.3 (regularity lemma L4).
Sources: SZ arXiv:2605.16095v1 and Z arXiv:2605.16235v1, arXiv HTML, downloaded today into a new /tmp directory and deleted after reading. Quotes below are from that text.
Code: second_check/check1.py, check1b.py (sympy, exact), check2.py (python-flint, exact rationals). Run each with `second_check/.venv/bin/python <file>`. Run times: 23 s, about 1 min, 0.5 s.
I did not edit THEOREM.md, REFEREE.md, cert.py, or constraint_cert.py.

## 0 Result

0.1 Proof 1 (constraint propagation): CORRECT. I found no error and no gap that carries load. One point in the text needs a clearer sentence (1.5).

0.2 Proof 2 (lemma L4): CORRECT for the three linear theorems (SZ 3.1, SZ 3.2, Z 2.17). The resonance κ = 1/n does not produce a logarithm at any order. Two small gaps in the text (2.9, 2.10). The remark on Z Definition 2.11 is correct, and it has one consequence that REFEREE.md does not state (2.8).

0.3 Verdict table.

| Step | Verdict |
|---|---|
| 1.1 Printed system and its linearization | CORRECT |
| 1.2 Nonlinear identity ∂_v E3 = −(r (∂_vφ)²/∂_v r) E3 | CORRECT |
| 1.3 Mode form θC = −ρH² C | CORRECT |
| 1.4 Formula for C printed in REFEREE.md 3.2 | CORRECT |
| 1.5 Center: singular point, exponents, uniqueness | CORRECT; the ODE for C is regular at the center |
| 1.6 Whole interval up to the cone | CORRECT |
| 2.1 Class definitions | CORRECT (quoted) |
| 2.2 Background node, resonance, no logarithm | CORRECT |
| 2.3 Mode system, three structural facts | CORRECT |
| 2.4 Outgoing family, resonance, t¹ rows | CORRECT |
| 2.5 Majorant argument | CORRECT |
| 2.6 Dimension count | CORRECT |
| 2.7 Norms and the contradiction | CORRECT |
| 2.8 Z Definition 2.11, two readings | Referee's remark CORRECT; consequence for 5.7 under the literal reading is a GAP (conditional part only) |
| 2.9 Uniqueness of the linear solution | GAP (small) |
| 2.10 Last bullet of 5.3 | Not load-bearing; one imprecision |

## 1 Proof 1: constraint propagation (REFEREE.md section 3)

1.1 Printed system. CORRECT.
- I read SZ (2.15) and (2.17)–(2.21) in the paper. (2.15): ∂_u = e^s ∂_s + q_k z e^s ∂_z, ∂_v = e^{q_k s} ∂_z. (2.17): Ψ = rφ + k log(−u) r. (2.18): ∂_u∂_v r − (μ/(1−μ)) ∂_u r ∂_v r/r = 0. (2.19): ∂_u∂_vΨ + (k/(−u)) ∂_v r − (∂_u∂_v r/r) Ψ = 0. (2.20): ∂_u m + (r/∂_u r)(∂_uφ)² m = ½ (r²/∂_u r)(∂_uφ)². (2.21): the same with v.
- constraint_cert.py lines 20–27 code these equations correctly. The form "∂m − ½ r²(1−μ)(∂φ)²/∂r" equals the printed form.
- (2.19) equals r·(wave equation of φ) identically (check1.py, first assert).
- Printed linearized equations against the true linearization (check1b.py, generic functions of (u, v), modulo the background equations): (2.22), (2.24), (2.25) are exact. (2.23) differs by the sign of the term (k/(−u)) ∂_v r_p: true − printed = 2k ∂_v r_p/(−u). This confirms REFEREE.md 2.4. The certified system uses the true linearization.
- By hand only: printed (2.28) lacks the factor (∂_s + q z ∂_z)φ_k in the term (1−μ_k)(φ_k − ks) r_p, when I convert the exact (2.24) with (2.15). The constraint proved here is the true linearization of (2.20), which is printed (2.24).

1.2 Nonlinear identity. CORRECT.
- Own derivation, check1.py part A. r, φ, m are generic functions of (u, v). E3, E4 are the residuals of (2.20), (2.21). I replace ∂_u∂_v r by (2.18), ∂_u∂_vφ by the wave equation, ∂_v m by (2.21), and ∂_u∂_v m by the u-derivative of (2.21). Then ∂_v E3 + (r(∂_vφ)²/∂_v r) E3 = 0 identically.
- Linearization around a background with E1 = … = E4 = 0 gives ∂_v(δE3) = −(r_k(∂_vφ_k)²/∂_v r_k) δE3 when the three linearized equations (2.18), (2.19), (2.21) hold. No term with δ(coefficient) survives, because each such term has a factor E_i(background) = 0.

1.3 Mode form. CORRECT.
- Own derivation, check1.py part B. It does not import fields.py or constraint_cert.py. Ansatz r = e^{−s}R + ε e^{σs}a, Ψ = e^{−s}RΦ + ε e^{σs}b, m = e^{−s}M + ε e^{σs}c.
- Background: the two mass equations give M as an algebraic function of (z, R, R', Φ'). Its z-derivative equals M' from (2.21) on solutions of the two wave equations (assert B1). So the background is consistent.
- C := e^{−(σ+1)s} × (ε¹ term of (2.20)), with c' removed by the ε¹ term of (2.21). Result: dC/dz = −(R Φ'²/R') C exactly, on solutions of the ε¹ terms of (2.18), (2.19), (2.21) (assert B2). With ρ = zR'/R and H = RΦ'/R' this is θC = −ρH² C. Same as REFEREE.md.

1.4 Printed formula. CORRECT. The formula for C in REFEREE.md 3.2, typed from the text, equals my C as a rational function (assert B3). g of fields.py equals 2M/(R − 2M) (assert).

1.5 Center. CORRECT. The question "regular-singular point, exponents, C = c·x^p" has this answer.
- In x = 1 + z the ODE is dC/dx = −a(x) C with a = RΦ'²/R'. For a center-regular background R = x R̃ with R̃(0) = R'(0) ≠ 0, so a = x R̃ Φ'²/R' (check1.py output). a is analytic and a(0) = 0. The center is a regular point of the ODE for C, not a singular point. There is no exponent. Every solution is C(x) = C(0) exp(−∫₀ˣ a). A solution of the form c·x^p with p > 0 and c ≠ 0 does not exist.
- So the only question is the value C(0). I put R = x R̃, a = x ã, b = x b̃, c = x² c̃ (bounded r/x, W/x, m/x², θr, θW: these are the bounded center variables of Lemma C). Then C = x·N/D with D(0) = −2 q² R'(0)⁴ ≠ 0 and N polynomial. So C(0) = 0 for every center-regular solution, with no further condition. Also lim C/x = k(−Φ R' ã + Φ R̃ a' + R' b̃ − R̃ b')/R', which is 0 because R̃(0) = R'(0), ã(0) = a'(0), b̃(0) = b'(0). This agrees with REFEREE.md ("C = O(x²)").
- C(0) = 0 and the regular linear ODE give C ≡ 0 near the center. Correct.
- The singular point belongs to the 5-dimensional mode system, not to the ODE for C. If m(center) = c₀ ≠ 0 is allowed, I get C(0) = σ c₀. This agrees with REFEREE.md 3.3. The two certified columns have m = O(x²).
- Clarification for the text: REFEREE.md 3.2 says "ρH² is bounded near the center". The stronger and simpler statement is "the coefficient is analytic and zero at the center, so C(x) = C(0) exp(…)". I recommend this sentence, because a reader will ask the exponent question.

1.6 Whole interval. CORRECT.
- On 0 < t < 1 the coefficient ρH² is continuous if R' ≠ 0, 1 − qρ ≠ 0, and 1 + g ≠ 0 on the solution. ρ < 0 holds on (0, 1): ρ = −rt/x < 0 near the center, and ρ = 0 is invariant (θρ = ρ(1 − ρQ)). So 1 − qρ > 1. 1 + g ≠ 0 holds along the certified path, because cert.py divides by 1 + g on every box and a ball that contains 0 stops the run.
- At the cone ρH² → 0, so the integral of ρH² d log t converges and C ≡ 0 holds on (0, 1) and extends to t = 0.
- Not a defect: the identity is a rational identity; it holds where the denominators are not zero, which is the case above.

1.7 What Proof 1 gives. Every center-regular solution of the certified three-equation mode system satisfies the true linearization of (2.20). I agree with the verdict "gap closed".

## 2 Proof 2: regularity lemma L4 (REFEREE.md 5.3)

2.1 Classes, quoted.
- SZ Definition 2.2: "Let α∈(1,2), γ∈(−1/2,1/2), and I:=[−1,0]. … C_N^{α,δ}(I) := { f(z): I→R | f ∈ C_z^N(I∖{0}) ∩ C_z^1(I), |z|^{j−α} d^j f/dz^j ∈ C_z^{0,δ}, 2 ≤ j ≤ N }", norm (2.32) = Σ_{j=0}^{1} ‖d^j f/dz^j‖_{L^∞(I)} + Σ_{j=2}^{N} ‖ |z|^{j−α} d^j f/dz^j ‖_{C_z^{0,δ}(I)}. "When δ=0, C_z^{0,0} will be reduced to the standard continuous function space. We simplify the notation C_N^{α,0} to be C_N^α."
- Z Definition 2.7 is the same text with I = [−1, 0] (it adds "δ∈(0,1)" and then also uses δ = 0).
- Z Definition 2.11: "Let α∈(p_k, 3/2), and Ĩ=[−1,1]. … C̃_N^{α,δ} := { f(z): [−1,∞)→R | f ∈ C_z^N(Ĩ∖{0}) ∩ C_z^1(Ĩ), |z|^{j−α} d^j f/dz^j ∈ C_z^{0,δ}, 2 ≤ j ≤ N }", C̄ = C̃ ∩ AF, norm (2.28) with C^{0,δ}([−1,1]) for every j.
- The three linear theorems use only the interior class on I = [−1, 0]: SZ 3.1 "(r_p, φ_p)|_{Σ_{−1}^{(in)}} ∈ C_N^β × C_N^{p_k,δ}", SZ 3.2 "∈ C_N^β × C_N^α", Z 2.17 "(r_p, Ψ_p)|_{Σ_{−1}^{(in)}} = (r_p^0, Ψ_p^0) ∈ C_N^β × C_N^α for N≥5". The quotes in REFEREE.md 5.1 agree with the papers.
- One detail: SZ Theorem 3.1 writes "φ₁ ∈ C̄_N^{p_k+δ′}" with a bar. SZ does not define a barred class (one occurrence in the paper). I read it as C_N. Under Z's barred class the statement makes no sense for interior data.

2.2 Background node. CORRECT.
- Linear part at (ρ, H) = (0, 1/k): θρ = ρ + …, θh = κh + ((1+k²)/k³) ρ + …, h = H − 1/k. Eigenvalues 1 and κ. I confirm the matrix of REFEREE.md.
- Resonances in the Poincaré domain: 1 = nκ only. It occurs at κ = 1/99 and κ = 1/9. Correct.
- Referee's argument (invariant curve). I checked it: for ξ' = ξ + aηⁿ, η' = κη, an analytic invariant graph ξ = f(η) with f(0) = f'(0) = 0 needs (jκ − 1) f_j = a δ_{jn}, so a = 0. The line ρ = 0 is such a curve after the analytic normalizing map. Correct.
- Second argument, direct, and exact computation (check2.py). Seek ρ = Σ ρ_ab ξ^a η^b, h = Σ h_ab ξ^a η^b with D = ξ∂_ξ + κη∂_η. The equations are (a + bκ − 1) ρ_ab = −[ρ²Q]_ab and (a + bκ − κ) h_ab = [ρH(H² + 2kH − 1)]_ab. Both right sides have the factor ρ. Take ρ_0b = 0. Then the right sides have a ≥ 1 (for h) and a ≥ 2 (for ρ). The divisors are zero only at (unknown, a, b) = (ρ, 1, 0), (ρ, 0, n), (h, 0, 1). At these three places the right side is zero. So the formal linearizing series exists at every order with two free constants, and the coefficient a of the resonant normal form is 0. This is true for every κ, by structure; it does not need a computation.
- Computation, exact rationals: k² = 1/10 (field Q(√(1/10))) to a ≤ 3, b ≤ 12; k² = 1/100 to a ≤ 2, b ≤ 102. Output: zero divisors exactly at (ρ, 0, 9), (h, 0, 1), (ρ, 1, 0), resp. (ρ, 0, 99), (h, 0, 1), (ρ, 1, 0); right side zero at each; the series satisfies fields.bulk to the truncation order (assert on the residual). ρ_1b = 0 for b ≥ 1, h_0b = 0 for b ≥ 2, and the t¹ row of Φ has b = 0 and b = 1 only.
- Convergence: formal linearizability gives a = 0, and Poincaré–Dulac gives an analytic normalizing map. Φ = Σ [ρH]_ab/(a + bκ) ξ^a η^b converges (divisors ≥ 1).
- So ρ, H, Φ are analytic in (ξ, η) = (λ0 t, c₂ t^κ), without log t. The certificate agrees at leading order: Lemma K (c) proves that lim |ρ|/t exists; with a ≠ 0 the ratio would behave as log t.

2.3 Mode system. CORRECT. I checked the three structural claims by hand from fields.bulk and exactly in check2.py.
- A0 = A(0, 0) has eigenvalues 0, 0, 0, e1, e2, with ker A0 = span{e_r, e_W, e_m}. By hand: at ρ = 0, g = k², X = −k² θr, v = 0.
- A(0, η) annihilates e_r, e_W, e_m for every η. Exact: all coefficients with a = 0 in these three columns are zero for b ≤ 12, resp. b ≤ 102.
- A(0, η) − A0 is not zero. Its only nonzero entries are in the m row, columns θr and θW (through H). This is used in 2.4.

2.4 Outgoing family and the resonance. CORRECT.
- Equation on coefficients: (a + bκ − A0) Z_ab = [A(Y0 + Z)]_ab − A0 Z_ab, for a ≥ 1. The divisors are a + bκ, a + bκ − e1, a + bκ − e2. With a ≥ 1 and e1 < e2 < 1 all of them are ≥ 1 − e2 > 0. So the outgoing family has no resonance at all, for any κ. The background resonance κ = 1/n enters only through the coefficients A, and A has no logarithm (2.2). No logarithm appears at any order, in particular not up to order N.
- Exact computation: three formal solutions built to a ≤ 3 (k² = 1/10) and a ≤ 2 (k² = 1/100), b ≤ 12 resp. 102, at σ = both bracket ends. Residual D Y − A Y = 0 to the truncation order (assert). Smallest divisor: 0.122 (k² = 1/10), 0.0101 and 0.0111 (k² = 1/100). The values at σ* lie between the values at the bracket ends.
- t¹ rows: the coefficients of t S^b, b ≥ 1, are exactly zero in r, θr, W, θW for all three solutions and all b ≤ 12, resp. ≤ 102. In m the t¹ row has S and S² terms. The t² row of r and W has S and S² terms, so the first non-smooth term is t^{2+κ}. All as REFEREE.md states.
- Structural reason, which I checked by hand: the (r, θr, W, θW) block of A(0, η) does not depend on η (2.3), ρ_1b = 0 for b ≥ 1, and g = k² at ρ = 0 for every H. So the order-t forcing of the 4-block is free of S, and 1 + bκ − A0 is invertible.
- The t¹ coefficients equal the first-order outgoing relations of Lemma K (E1 = E2 = 0 at order t), exactly (assert).
- Remark: with κ = 1/n the monomials ξ and ηⁿ are both multiples of t. So "analytic in (t, S)" means "analytic in t^{1/n}", and the double series is not unique as a formal object. This does not change any statement: f = f0 + f1 t + t² F(t, t^κ) with F analytic.

2.5 Majorant argument. CORRECT.
- The space of series with a ≥ 1 is an ideal for multiplication by analytic B. T = (D − A0)⁻¹ is bounded on it, because the resolvent of the fixed matrix A0 is bounded on [1, ∞). The bound is a constant that depends on A0; "C/min(1, 1 − e2)" is a correct form with C the condition number of the eigenvector matrix.
- B = A − A0 has no constant term, so its weighted ℓ¹ norm tends to 0 with the radii. The Neumann series for Z = (1 − TB)⁻¹ T B Y0 converges. B Y0 = A Y0 has a ≥ 1 by 2.3.
- A is analytic near (0, 0): the denominators are q, 1 − qρ, 1 + g, and 1 + g = 1 + k² at the node.

2.6 Dimension count. CORRECT.
- 𝒪 ⊂ ker α: on 𝒪, θr and ω are O(t), E_i = O(t), and e_i < 1.
- α is onto R². I evaluated the Lemma K error formula of cert.py for the two unit data at t_e: (θr, θW) = (1, 1/k) and (0, 1), r = W = m = 0. Then pe = 1, ue = 0, P̂ = 1/d2, U = Cu P̂/d1. With the stored constants (k² = 1/100, σ = −98/100: eps = 6.65e−13, G1 = 3.5e4, G4 = 7.0e5, Cu = 353, d1, d2 > 0.999999) the errors are 2.4e−8 and 4.8e−7. For k² = 1/10 they are smaller. THEOREM.md gives G ≤ 2.7e6 on the σ-interval, so the error is below 2e−6 at σ*. The 2×2 amplitude matrix on these data is the identity up to 2e−6. So α is onto, ker α has dimension 3, and ker α = 𝒪. REFEREE.md says "1e−5"; the bound is correct.
- So the certified mode (α = 0) lies in 𝒪.

2.7 Norms and the contradiction. CORRECT.
- For f = f0 + f1 t + t² F(t, S): t^j ∂_t^j = θ(θ − 1)…(θ − j + 1), θ = t∂_t + κS∂_S on functions of (t, S), and θ keeps the ideal t²·(analytic). So |z|^{j−α} ∂_z^j f = t^{2−α} G_j(t, t^κ) for 2 ≤ j ≤ N, every N. For α < 2 this is continuous on [0, t0], zero at t = 0, and Hölder with exponent min(2 − α, κ). On [t0, 1] the mode is analytic, including the center.
- So ρ and w (with Φ(cone) = 0, the gauge φ̊(0) = 0 of SZ Proposition 2.1) are in C_N^{α,δ}([−1, 0]) for every α ∈ (1, 2), every N, and δ ≤ min(2 − α, κ). The norms (2.32) are finite. This is what Z 2.17 needs: ‖r_p^0‖_{C_N^β} + ‖Ψ_p^0‖_{C_N^α} < ∞ with α ∈ (p_k, 3/2), β ∈ (α + 1/4, 2), N ≥ 5.
- Contradiction: (2.45) with i = j = 0 reads |ρ(z)| (−u)^{−σ*} ≤ C (−u)^{α′q_k} with α′q_k > 1 > −σ*. This forces ρ ≡ 0. Then (2.44) forces w ≡ 0. Then the z-mass equation with n(−1) = 0 gives n ≡ 0. The mode is not zero. The theorems use only finiteness of the norms; L4 gives it.
- SZ 3.1: φ_p^0 = (w − φ̊ρ)/r̊ = const + t(a + bS) + t²F, because the t¹ row of φ̊ is linear in S (2.2). The term b t^{1+κ} gives a constant in |z|^{j−p_k} ∂_z^j, and the rest gives t^{1−κ}G. So φ_p^0 ∈ C_N^{p_k,δ} for δ ≤ κ. The theorem allows any δ ∈ (0, δ0], so a small δ is admissible. φ1 = φ_p^0 + ρ0 φ̊ has no t^{1+κ} term. Correct.
- SZ 3.2 (φ-form) with the gauge term G[b]: I checked only the regularity statement (coefficient of t^{1+κ} equals c(−ρ0 + β(1 + κ)) = 0, no t^{1+2κ} term). Correct. I did not recheck that G[b] is an exact solution.

2.8 Z Definition 2.11. The referee's remark is correct. Decision: the one-sided reading is the intended reading.
- Literal reading: |z|^{j−α} d^j f/dz^j ∈ C^{0,δ}([−1, 1]) across z = 0. Let f = c₋(−z)^α for z < 0 and c₊ z^α for z > 0, plus smoother terms. j = 2 gives the limits α(α−1)c₋ and α(α−1)c₊, so c₋ = c₊. j = 3 gives −α(α−1)(α−2)c₋ and +α(α−1)(α−2)c₊, so c₋ = −c₊. Hence c₋ = c₊ = 0 for N ≥ 3.
- So the literal class contains no function with a |z|^α term. It excludes |z|^α itself, which Z names as the model element, and it makes the constant c0 of Z Lemma 2.9 and Z Theorem 3.1 always zero. The theorem text (decomposition φ_p^0 = c0 φ̊ + φ1, bound (3.3) with (1 + c0) r_k) then has no content. The literal reading is not consistent with the paper. The intended reading is Hölder continuity on [−1, 0] and on [0, 1] separately, with f ∈ C¹ across 0.
- The three linear theorems do not use Definition 2.11. Their conclusion is the same under both readings.
- Z Theorem 3.1 (REFEREE.md 5.7), one-sided reading: the construction U = mode − ρ0 S + G[b] stays as REFEREE.md states it, still conditional on assumption D.
- Z Theorem 3.1, literal reading: GAP. The datum φ_p^0(U) has the t^{1+κ} coefficient c[κρ0 + (1 + κ)ρ1/λ0] (my computation from b = −(ρ − ρ0 r̊)/r̊_z and φ̊_z = λ0/k − c(1 + κ)t^κ + …; ρ1 is the t¹ coefficient of ρ). I did not evaluate it; nothing forces it to be 0. If it is not 0, U is not in the literal class. The claim then needs another datum in the class with a nonzero mode coefficient, for example a smooth datum with compact support in (−1, 0). That its mode coefficient is not zero is numerical only (ADVERSARY.md 8.5). REFEREE.md 5.7 does not state this consequence. Severity: low, because the literal reading is not tenable and the nonlinear claim is already labeled conditional.

2.9 Uniqueness. GAP (small). The contradiction needs that "the solution" of the theorems with the data of the mode is the mode. SZ states: "Using the local well-posedness result established in Christodoulou (1993), one can deduce that the linearized Einstein-scalar field equations are also well-posed." Neither paper proves uniqueness for the linear problem in a named class. The mode is C¹ on each region u ≤ u1 < 0 and satisfies the center conditions, so a standard uniqueness argument applies. REFEREE.md 5.4 uses this in one sentence. I recommend the sentence "uniqueness is taken from the well-posedness statement of SZ Section 2.4".

2.10 Last bullet of 5.3 ("e1/κ and e2/κ are not integers"). Not load-bearing: the proof uses ker α = 𝒪 from the dimension count, not this bullet. The intervals are correct for the open brackets: e1/κ = −σ/k² − 1 and e2/κ = −σ/k². At the bracket end σ = −98/100 (k² = 1/100) e1/κ = 97 exactly; σ* is inside the open bracket, so the statement holds at σ*.

## 3 Corrected or sharpened statements

3.1 For section 3: "In x = 1 + z the residual obeys dC/dx = −a(x) C with a analytic and a(0) = 0. The center is a regular point. C(x) = C(0) exp(−∫₀ˣ a). For a center-regular solution C(0) = 0 (C = x N/D, D(0) ≠ 0). Hence C ≡ 0 on −1 ≤ z ≤ 0."

3.2 For L4: "The outgoing family has no small divisor: all divisors are ≥ 1 − e2 > 0. The resonance 1 = nκ of the background node gives no logarithm, because the ρ-equation has the factor ρ; the three zero divisors (ρ; 1, 0), (ρ; 0, n), (h; 0, 1) have zero right side."

3.3 For 5.7: "Z Definition 2.11 is read with one-sided Hölder conditions at z = 0. Read literally it forces c0 = 0 and excludes |z|^α; under that reading the datum U is in the class only if κρ0 + (1 + κ)ρ1/λ0 = 0."

3.4 No statement of REFEREE.md section 3 or 5.3 is false.

## 4 Not checked

- cert.py, the certificates, and Lemma K itself. I used its error formula and stored constants in 2.6 without a new derivation.
- That G[b] and S are exact solutions (REFEREE.md 5.6, 5.7), and assumption D.
- SZ (5.42)–(5.45) against the true system. My check gives only the first-order relations of the certified system (2.4, last item).
- Printed (2.26)–(2.29) by machine. (2.28): by hand only.
- Convergence radius of the series: existence only, no explicit radius.
- Whether Christodoulou's background is the center-regular solution of fields.bulk (taken from REFEREE.md 2.3).
- The value of κρ0 + (1 + κ)ρ1/λ0 for the certified mode.
- Correctness of sympy 1.14 and python-flint 0.9.0. check2.py imports proof/fields.py (the certified vector field); check1.py does not.

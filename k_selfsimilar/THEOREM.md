# A growing mode of the k-self-similar naked singularity interior

Attribution note (2026-12-29, from `papers/CHRISTODOULOU_1994.md`): Christodoulou 1994 gives the exponent 1+κ at the cone (p. 623) and c = 0 at k² = 1/3 (p. 624), but does not prove c ≠ 0 for k² < 1/3. Credit c > 0 to `feedback/REVIEW_K.md` and `k_selfsimilar/SECOND_READ.md`, not to that paper. The same applies to `NOTES.md`.

Date: 2026-12-27. Draft for expert review. Nothing here is published or refereed.
Sources: Singh–Zheng arXiv:2605.16095v1 ("SZ"), Zheng arXiv:2605.16235v1 ("Z"), read from arXiv HTML.
Earlier work in this folder: NOTES.md (first solver, kss.py), ADVERSARY.md and verify/ (second solver).

## 1 Summary and status

1.1 Claim, in three sentences (form proposed by the referee, REFEREE.md 8).
- Without condition, at k² = 1/10, 1/100, 1/1000, and 1/10000: the system linearized around Christodoulou's k-self-similar interior, in the variables and gauge of SZ, has a nonzero mode e^{σ* s}(ρ, w, n)(z) with σ* in (−0.79, −0.789), (−0.98, −0.979), (−0.9981, −0.9979), and (−0.99981, −0.99979). The mode is analytic at the center, solves all four linearized equations, is C¹ up to the past light cone with no ingoing part, and is not pure gauge. Its data lie in the classes of SZ Theorems 3.1, 3.2 and Z Theorem 2.17, so the decay bounds of these theorems do not hold at these four k. A pilot with interval k² extends this to every k² in [0.09, 0.11] and [0.0095, 0.0105]; that code and its lemmas are new and not reviewed (5.6). (Computer-assisted: Arb ball arithmetic, exact computer algebra, lemmas proved by hand.)
- Independently of any computation: the step "(0, r̊) is a multiple of Ψ_out at σ = −1" in the proof of SZ Proposition 5.38 contradicts SZ's own relations (5.42)–(5.45). With SZ Proposition 5.26, estimate (5.110), and Proposition 2.1 (2), the single zero of W(·, −1) in the box is a real σ* ≠ −1 for every sufficiently small k. So the proofs of SZ Theorems 3.1–3.2 and of Z Theorems 3.1, 1.3 are not valid as written.
- Not proved without condition: that the theorems fail for all sufficiently small k. The papers say "k sufficiently small" and give no explicit k₀, so even k² = 1/10000 can lie outside their range. An unconditional proof for all small k is not complete; the missing lemma is stated in 4.7. The failure for all small k follows if the cited SZ estimates are correct. Float computations give σ* ≈ −1 + 2k² for k² from 0.0003 to 0.33. The consequence for Z's nonlinear theorem also needs assumption D (6.5).
The background decays as e^{−s}; the mode grows relative to it at rate σ* + 1 ≈ 2k².

1.2 Status table. "Proved" means a complete written argument. It does not mean machine-checked, except where the table says so.

| Statement | Status | Where |
|---|---|---|
| Printed (5.44)–(5.45) of SZ contradict the step "(0, r̊) is a multiple of Ψ_out" in SZ Proposition 5.38 | Proved; machine-checked in Lean 4 | 7 |
| σ = −1 is not a zero of the SZ resonance function W(σ, −1) (Proposition A) | Proved, on the local theory L1–L3 (SZ Section 5 provides L2–L3) and background fact B1 | 4 |
| Sign: W(−1, −1) has the sign of −c (Proposition A) | Proved on L1–L3, B1; formula confirmed by kss.py to 3 digits | 4 |
| Theorem 1B: a zero σ* in (−1, −η) for all small k | Conditional: uses SZ Proposition 5.26 and estimate (5.110), and c > 0 | 4 |
| σ* = −1 + 2k² (1 + o(1)) | Conditional on the same SZ estimates and on three background limits that are numerical only | 4.4 |
| σ* + 1 = 2k² + O(k⁴) | Numerical only (two solvers, k² from 0.0003 to 0.33) | 4.4 |
| Theorem 1A: σ* in a certified bracket at k² = 1/10, 1/100, 1/1000, 1/10000, for the three-equation mode system (r-wave, Ψ-wave, z-mass) | Computer-assisted with certificates (Arb ball arithmetic, 512 bits); lemmas proved by hand in Appendix A; reviewed by the referee at the first two k | 5 |
| Mode for every k² in [0.09, 0.11] and in [0.0095, 0.0105] (interval-in-k pilot) | Computer-assisted, new code and lemmas (proof/IV_NOTES.md), not reviewed, certificates carry no code hash | 5.6 |
| Mode for every k² in an explicit range such as [1/1000, 3/10] | Not done; cover estimated at 30 to 50 CPU-hours, not launched | 5.6 |
| Unconditional theorem for all sufficiently small k | Not proved; the missing Lemma K_u is stated in 4.7 | 4.7 |
| The certified solution also satisfies the u-mass equation (Lemma U) | Proved: exact computer algebra (proof/constraint_cert.py, six identities) plus a hand argument; written by the referee, one reader | 2.6, 5.4 |
| The certified system is the mode form of SZ (2.18)–(2.21) linearized | Proved by exact computer algebra (constraint_cert.py check 1); one reader | 5.4 |
| c > 0 at the four certified k | Computer-assisted (certified sign of H(t_e) − 1/k and Lemma K (b)) | 2.3 |
| At σ = −1 the center-regular space is span{T, S} | Proved by hand for all k (dimension 2; T and S are two independent members). The σ = −1 certificates are a test of the code, not a proof | 4.2, 5.3 |
| Theorem 2: the bounds of SZ Theorem 3.1, SZ Theorem 3.2, Z Theorem 2.17 fail at the four certified k | Proved from Theorem 1A, Lemma U, and Lemma L4 (L4 and U: one reader each) | 6 |
| The same for all sufficiently small k | Conditional on Theorem 1B, that is, on SZ Proposition 5.26 and (5.110) | 6 |
| The bounds of Z Theorem 3.1 and Z Theorem 1.3 (nonlinear) fail at the certified k | Conditional on assumption D and on the one-sided reading of Z Definition 2.11 | 6.5 |
| Mode is not pure gauge | Proved (6.6); numerical confirmation in ADVERSARY.md 3.7 | 6.6 |
| Exactly one zero of D in −1 < Re σ < 5, |Im σ| < 30 | Numerical only (scan.csv; see 9) | 9 |
| Nonlinear end state (collapse or dispersal) | Numerical only, weak (NOTES.md 5.3) | 8 |

1.3 Weakest points. (a) "k sufficiently small": the unconditional result holds at explicit k only; the statement for all small k is conditional on estimates of SZ Section 5.1–5.7, which I did not re-prove. (b) Lemma L4 and Lemma U were written by the referee and read by one person. (c) cert.py and fields.py have no second certified implementation; two float solvers agree, and the referee checked the formulas by exact computer algebra. (d) Assumption D for the nonlinear claim.

## 2 Setting

2.1 Coordinates (SZ 2.2–2.3). s = −log(−u), z = v/(−u)^{q}, q = q_k = 1 − k², p_k = 1/q, κ = k²/q. Center: z = −1. Past light cone of the singularity ("singular horizon"): z = 0. Interior: −1 ≤ z ≤ 0. I write t = −z and θ = t d/dt.

2.2 Background (SZ Proposition 2.1). r_k = e^{−s} r̊(z), φ_k = φ̊(z) + k s, m_k = e^{−s} m̊(z), Ψ_k = r_k φ̊. Normalization r̊(0) = 1, φ̊(0) = 0. λ0 = r̊'(0) > 0.

2.3 Background facts used.
- B1. Near the cone, r̊ = 1 − λ0 t + O(t²) and φ̊ = −(λ0/k) t + c t^{1+κ} + O(t²), with c ≠ 0 for 0 < k² < 1/3. SZ Proposition 2.1(2) states the sharpness (φ̊'' ~ |z|^{−1+κ}). The relation φ̊'(0) = λ0/k is derived in NOTES.md 4.1 and ADVERSARY.md 5.7.
- B2. c > 0. Certified at k² = 1/100 and 1/10: the certificates give H(t_e) − 1/k = −7.608 and −0.148, Lemma K (b) preserves the sign of lim (H − 1/k) t^{−κ}, and H − 1/k = −c(1+κ) t^κ/λ0 + … . Numerical elsewhere: scan.csv column c is positive for k² = 0.01, …, 0.33 (9.77 at 0.01, 0.027 at 0.33). For small k it follows from SZ Proposition 2.1(4): φ̊' falls from λ0/k at z = 0 to O(k²) on [−1, −1/2].
- B3. With ρ_b = θr̊/r̊ and H = r̊ θφ̊/θr̊, the background is a solution of a polynomial planar system in log t: θρ_b = ρ_b[(1 − P² − qH²ρ_b(1 − qρ_b))/q − ρ_b], θH = −ρ_b H − k/q + H[P² + qH²ρ_b(1 − qρ_b)]/q, P = k + qρ_b H. The cone is the fixed point (0, 1/k), a source node with eigenvalues 1 and κ. The resonance 1 = nκ occurs at both certified values (κ = 1/99 and 1/9); it does no harm, because the invariant line ρ_b = 0 forces the resonant coefficient to vanish (Lemma L4). The line ρ_b = 0 is invariant, and on it H − 1/k is exactly proportional to t^κ. Derived here; equal to fields.bulk, which the referee checked against SZ (2.18)–(2.21) by exact computer algebra.
- Consequence of B3 (double-series structure): r̊ and φ̊ are analytic functions of (t, S), S = t^κ, near t = 0. The t⁰ row is constant. The t¹ row of r̊ is constant and the t¹ row of φ̊ is linear in S.

2.4 Linearized system. SZ (2.26)–(2.29) for (r_p, Ψ_p, m_p), with Ψ_p = r_k φ_p + φ̊ r_p. A mode is a solution (r_p, Ψ_p, m_p) = e^{σ s}(ρ, w, n)(z). The profile equations are SZ (5.2)–(5.4) together with the z-mass equation (2.29). Two printed formulas contain typing errors (NOTES.md 4.2, ADVERSARY.md 5.11): in (5.3) the coefficient of ∂_z r̂ is −(… − k), and in (5.4) one factor (∂_s + q z ∂_z)φ_k is missing. These errors do not enter (5.9)–(5.11) or (5.44)–(5.45).

2.5 Exact solutions.
- T = (0, r̊, 0) at σ = −1 (translation of φ; SZ Lemma 5.37).
- S = (r̊, r̊ φ̊, m̊) at σ = −1 (scaling; SZ 3.4.1).
- G[b]: for a function b(v), the pure-gauge solution δ = a(u)∂_u + b(v)∂_v applied to the background, with a(u) = b(−(−u)^q)(−u)^{k²}/q. This choice makes the vector field tangent to the center. In fields: r_p = a ∂_u r_k + b ∂_v r_k, φ_p = a ∂_u φ_k + b ∂_v φ_k, m_p = a ∂_u m_k + b ∂_v m_k.

2.6 Local theory. Status: standard for analytic systems; L2–L3 are also stated in SZ Section 5.
- L1 (center). The solutions with ρ(−1) = w(−1) = 0 form a 2-dimensional space for each σ off the range of V (SZ Definition 5.27, Proposition 5.28). They are analytic at z = −1, with n = O((1+z)²). T and S belong to it at σ = −1.
- L2 (cone, exponents). For σ in the strip of SZ, every solution is a unique combination of two outgoing solutions and two ingoing solutions. Ingoing: r_in = t^{e1}[(1, 1/k) + O(t)], Ψ_in = t^{e2}[(0, 1) + O(t)], e1 = −(σ + k²)/q, e2 = −σ/q (SZ Definition 5.7).
- L3 (cone, outgoing). The outgoing solutions are C² at t = 0 and depend holomorphically on σ, also through σ = −1 (SZ Proposition 5.14, 5.26; proof of Lemma 5.36). Their coefficients of t¹ are given by SZ (5.44)–(5.45) in terms of the coefficients of t⁰. More precisely, they are analytic in (t, S) with a constant t⁰ row and a constant t¹ row. I derived the constant t¹ row from B3: the t¹ rows of all coefficients of the r-equation do not depend on S.
- Transfer of (5.44)–(5.45). SZ print these relations for the model operator 𝓛_p. They hold for the outgoing solutions of the true operator 𝓛, because N_i and h_i vanish at z = 0 (SZ (5.12)–(5.13)), the outgoing solutions are C² with bounds uniform in σ (SZ (5.89)–(5.90)), and they are holomorphic in σ. The referee also derived the relations from fields.bulk and the u-mass constraint at t = 0 (REFEREE.md 2.3).

**Lemma U (u-mass constraint; referee, one reader).** Every center-regular solution of the 5-dimensional mode system (r-wave, Ψ-wave, z-mass) satisfies the linearized u-mass equation SZ (2.20).
Proof. Let C be the linearized residual of (2.20) for a mode, with θn eliminated by the z-mass equation. In the variables of fields.bulk, with P = k + qρ_b H, w1 = 1 − qρ_b, ω = 1/(1+g):
 C = σ m + q θm + (r(1 − gω/2) − m) P²/w1 + ω P [(σ + 1 − qρ_b)(W − Φr) + q(θW − Φ θr − ρ_b H r)]/w1 + ω P² (σ r + q θr)/(2 w1²).
(i) C equals the order-ε term of (2.20) (exact identity, constraint_cert.py check 2). (ii) θC = −ρ_b H² C along every solution of the mode system (exact identity, check 3). (iii) In the center variables, C = x N/D with D(x = 0) = 2q² rt² ≠ 0 (check 4), so C → 0 at the center for a center-regular solution. (iv) ρ_b H² = −rt η² x is bounded near the center and continuous on (0, 1). So C(t) = C(t1) exp(−∫ ρ_b H² d log t); let t1 → 1 to get C ≡ 0. ∎
A solution of the three equations that is not center-regular can violate the constraint (the one with m ≠ 0 at the center). Rerun: `cd proof && ../verify/.venv/bin/python constraint_cert.py` (sympy, about 11 s).

**Lemma L4 (regularity of outgoing solutions; proof by the referee, one reader).** Let 0 < e1 < e2 < 1 and let (ρ, w, n) be a solution with zero ingoing amplitudes. Then ρ = ρ0 + ρ1 t + t² F(t, S), and the same for w, with F analytic in (t, S) near t = 0, S = t^κ. Hence ρ, w ∈ C_N^{α,δ}([−1, 0]) for every α < 2, every N, and δ ≤ min(2 − α, κ).
Proof.
(i) Background. (ρ_b, h = H − 1/k) is a node with linear part [[1, 0], [(1+k²)/k³, κ]], eigenvalues 1 and κ, in the Poincaré domain. The only possible resonance is 1 = nκ. The resonant normal form is ξ' = ξ + a ηⁿ, η' = κη; it has an analytic invariant curve tangent to the η-axis only if a = 0. The line ρ_b = 0 is such a curve. So a = 0, the node is analytically linearizable (Poincaré–Dulac), and ρ_b, H, Φ are analytic in (ξ, η) = (c1 t, c2 t^κ) near the cone.
(ii) Mode system. θy = A(ξ, η) y with A analytic and A0 = A(0, 0) diagonalizable with eigenvalues 0, 0, 0, e1, e2. The columns e_r, e_W, e_m span ker A0, and A(0, η) annihilates them for every η. Seek Y = Y0 + Z, Y0 = [e_r e_W e_m], Z = Σ_{a≥1, b≥0} Z_ab ξ^a η^b. Then (D − A0) Z = B Y0 + B Z with D = ξ∂_ξ + κη∂_η, B = A − A0, and B Y0 has a ≥ 1. On coefficients with a ≥ 1, (a + bκ − A0)⁻¹ is bounded by C/min(1, 1 − e2). In the weighted ℓ¹ norm Σ|Z_ab| r1^a r2^b (a Banach algebra) ‖B‖ → 0 as (r1, r2) → 0. So Z = (1 − TB)⁻¹ T B Y0 converges on a small polydisc.
(iii) The space 𝒪 = {Y c} has dimension 3, and θr, θW − θr/k = O(t) on it, so both amplitudes vanish on 𝒪. The amplitude map from the 5-dimensional solution space to R² is onto (Lemma K with data E = (1, 0) and (0, 1) at t_e). So its kernel has dimension 3 and equals 𝒪. A solution with zero amplitudes lies in 𝒪.
(iv) Rows. The t⁰ row is constant. The t¹ rows of ρ and w are constant: the forcing at order t¹ is −λ0 t J0 for θr and (k²λ0 W0 − k a1) t for θW, both free of S. The t¹ row of n depends on S; the theorems put no condition on m_p^0.
(v) Norms. For f = f0 + f1 t + t² F(t, S): t∂_t preserves analyticity in (t, S), so |z|^{j−α} ∂_z^j f = t^{2−α} G_j(t, t^κ) with G_j analytic, 2 ≤ j ≤ N. This is continuous on [0, t0], zero at t = 0, and Hölder with exponent min(2 − α, κ). Away from the cone and at the center the mode is analytic. ∎
Remark, not used in the proof: at k² = 1/10 and 1/100 the certified brackets show that e1/κ and e2/κ are not integers at σ*, so no ingoing solution is analytic in S. At k² = 1/1000 and 1/10000 the brackets are too wide to show this (the float roots give non-integers).

2.7 Admissible class. For −q < σ < −k² both ingoing exponents lie in (0, 1). I call a mode admissible if it is in the space of L1 and ρ_z, w_z stay bounded as z → 0. This holds exactly when both ingoing amplitudes vanish (Lemma K, A.5.5, without input from SZ). By L4 the data then lie in every class C_N^β × C_N^α with α, β < 2.

2.8 Mode function. W(σ, −1) = det[r_out, Ψ_out](z = −1) (SZ (5.107)), with the SZ normalization r_out(0) = (1, kq/σ), Ψ_out(0) = (0, 1 + σ/q). W(σ, −1) = 0 exactly when an admissible mode exists. The solvers use equivalent functions D(σ) (NOTES.md 4.4, ADVERSARY.md 6.2, Section 5).

## 3 Theorems

**Proposition A (σ = −1 is not a resonance).** Assume L1–L3 and B1. Let 0 < k² < 1/3. Then no nonzero combination of T and S is outgoing, and W(−1, −1) ≠ 0. For z near 0,

 det[S, T, r_out, Ψ_out; ∂_z of the same](σ = −1, z) = −2κ(1+κ) k λ0 c |z|^κ (1 + o(1)).

W(−1, −1) has the sign of −c.

**Theorem 1A (computer-assisted, explicit k).** For each k² in the table there is σ* in the bracket and a nonzero solution (ρ, w, n) of the mode equations (r-wave, Ψ-wave, z-mass) that is analytic at the center (ρ, w = O(1+z), n = O((1+z)³)) and has ρ_z, w_z continuous up to z = 0. In every case −q < σ* < −k², so the mode is admissible (2.7). By Lemma U it also solves the u-mass equation.

| k² | bracket for σ* | float root (second solver) |
|---|---|---|
| 1/10 | (−0.79, −0.789) | −0.789627701 |
| 1/100 | (−0.98, −0.979) | −0.979810107 |
| 1/1000 | (−0.9981, −0.9979) | −0.9979980100 |
| 1/10000 | (−0.99981, −0.99979) | −0.9997999800 |

**Theorem 1B (small k, conditional).** Assume SZ Proposition 5.26 and the estimate W(σ, −1) = (1 + σ/q) + O(k) on the box −1−η ≤ Re σ ≤ −η, |Im σ| ≤ 1 (SZ (5.110), used in SZ Lemma 5.35). Assume B1 and B2. Then there is k0 > 0 such that for all 0 < k < k0 the function W(·, −1) has exactly one zero σ* in the box, σ* is real, and −1 < σ* < −η. The mode is admissible. k0 is not explicit; it is the k0 of the SZ estimates.

**Theorem 2 (consequences).** Let k be such that an admissible mode with −q < σ* < −k² exists. This holds at k² = 1/100 and 1/10 by Theorem 1A, and for all sufficiently small k under the hypotheses of Theorem 1B. Then, for this k:
- 2.1 The bounds of SZ Theorem 3.1 fail for the mode itself, whose data lie in the class of that theorem.
- 2.2 The bounds of SZ Theorem 3.2 fail for the solution "mode + G[b]" with an explicit b, whose data lie in the class of that theorem.
- 2.3 The bounds of Z Theorem 2.17 (the Ψ-form of SZ Theorem 3.2) fail for the mode itself.
- 2.4 Under assumption D (6.5), the interior bounds (3.2)–(3.5) of Z Theorem 3.1 fail for data ε φ_p^0 with an explicit φ_p^0 in the class and ε → 0.
SZ and Z state their theorems for "k sufficiently small". Theorem 1A alone shows that the admitted range cannot contain k² = 1/100 or 1/10. A contradiction for all small k needs Theorem 1B, which is conditional on estimates from SZ itself. So the unconditional logical statement is: SZ Theorems 3.1 and 3.2 are inconsistent with SZ Proposition 5.26 and SZ estimate (5.110), on which their proofs depend.

## 4 Proof of Proposition A and Theorem 1B

4.1 Outgoing coefficients at σ = −1. Put σ = −1 in SZ (5.44)–(5.45). Then σ − k² = −(1+k²) and q + σ = −k², so
 a1 = k² λ0 a0 + 2k λ0 A0, A1 = λ0 (A0 + k a0).
(Lean: `a1_at_neg_one`, `A1_at_neg_one`.) Here (a0, A0) and (a1, A1) are the coefficients of t⁰ and t¹ of an outgoing solution (r-component, Ψ-component).

4.2 Ingoing amplitudes of T and S. At σ = −1, e1 = 1 and e2 = 1 + κ.
- T = (0, 1 − λ0 t + O(t²)). The outgoing solution with the same t⁰ coefficients (0, 1) has t¹ coefficients (2kλ0, λ0). The difference is −2kλ0 t (1, 1/k) + O(t²). By L2–L3, T = (outgoing) + β_T r_in + γ_T Ψ_in with β_T = −2kλ0 and γ_T = 0. (T, the outgoing solutions, and r_in have no t^{1+κ} term.)
- S = (1 − λ0 t, −(λ0/k) t + c t^{1+κ}) + O(t²) by B1. The outgoing solution with t⁰ coefficients (1, 0) has t¹ coefficients (k²λ0, kλ0). So β_S = −λ0(1+k²) and γ_S = c.
- The amplitude determinant is β_T γ_S − β_S γ_T = −2kλ0 c ≠ 0. So no nonzero combination aT + bS is outgoing. (Lean `first_order_outgoing_iff`: the t¹ relations alone leave the line 2ka = −(1+k²)b; the t^{1+κ} term then forces b = 0.)
- The solutions of the reduced system with (ρ, w)(−1) = 0 form a space of dimension 2 (SZ Definition 5.27), and T, S are two independent members. So this space is span{T, S} at σ = −1. This needs no certificate. W(−1, −1) = 0 would give an outgoing solution that vanishes at z = −1. So W(−1, −1) ≠ 0.

4.3 Sign. Let 𝒲(σ, z) be the 4×4 determinant of SZ (5.100). At σ = −1 the Dirichlet solutions are Ψ_dir = T/a and r_dir = (S − φ̊(−1) T)/a with a = r̊'(−1) > 0. So 𝒲(−1, z) = det[S, T, r_out, Ψ_out]/a². Write each solution as Y0 + Y1 t + Y2 t^{1+κ} + o(t^{1+κ}); its z-derivative is −Y1 − (1+κ) Y2 t^κ. Row operations with the outgoing relations remove everything except the ingoing amplitudes. The result is 𝒲(−1, z) = (1+κ) t^κ det(M)(1 + o(1)), where M has the rows (r(0), Ψ(0), β, γ) of the four solutions: (1, ·, β_S, γ_S), (0, 1, β_T, 0), (1, −kq, 0, 0), (0, −κ, 0, 0). Expansion along the last two rows gives det M = −κ(β_S γ_T − β_T γ_S) = −2κ k λ0 c. This gives the displayed formula. Check with kss.py (independent outgoing series, σ = −1 ± 10⁻⁵, t = 0.002): ratio computed/formula = 0.9998 (k² = 0.01), 1.0017 (0.1), 1.002 (0.3); the deviation scales with t.
By Abel's formula 𝒲(−1, ·) does not change sign on (−1, 0): the reduced system has real continuous coefficients there because σ = −1 is not in the range of V. W(−1, −1) is the limit of 𝒲(−1, z) at z = −1 (SZ (5.107)) and is not zero by 4.2. So W(−1, −1) has the sign of −c.

4.4 Proof of Theorem 1B. W(·, −1) is holomorphic in the box and real on the real axis. By SZ Lemma 5.35 (Rouché with (5.110)) it has exactly one zero σ* in the box; the zero is real because zeros come in conjugate pairs. W(−η, −1) = 1 − η/q + O(k) > 0. By Proposition A and B2, W(−1, −1) < 0. The intermediate value theorem gives −1 < σ* < −η. A zero of W gives an outgoing solution that vanishes at z = −1; by L1 it is regular at the center.
Size of σ* + 1 (conditional). Abel's formula gives W(−1, −1) = −2κ(1+κ) k λ0 c a^{−2} A_k, with A_k = exp(−∫_{−1}^{0} (N1 + N4)/(q z) dz). SZ (5.12) gives A_k = 1 + O(k). Cauchy's estimate on (5.110) gives ∂_σ W = 1/q + O(k/η). So σ* + 1 = 2κ k λ0 c a^{−2} (1 + O(k)). The limits λ0 → 1, kc → 1, a → 1 as k → 0 are numerical only (k² = 0.003: 0.9932, 0.9931, 1.0026). With them σ* + 1 = 2k²(1 + o(1)). Both solvers give (σ* + 1)/k² = 2.0006, 2.0020, 2.0059, 2.0190 at k² = 0.0003, 0.001, 0.003, 0.01, consistent with 2k² + 2k⁴.
Why the SZ argument gives σ = −1: the toy model in SZ 3.4.3 predicts a zero of 1 + σ/q, at σ = −q. The coupling term k ∂_z r̂ in (5.8) moves the zero by 2k² λ0 kc/a² ≈ 2k² to the right, not by k² to the left.

4.5 Why the translation solution keeps the rate e^{−s} although W(−1, −1) ≠ 0. For a forcing with F1(0) ≠ 0 the first-order relation gives a1 = (…)/(1 + σ). The resolvent has a pole at σ = −1 because the ingoing exponent e1 equals the integer 1 there; the residue is proportional to T. This pole does not come from a zero of W. (Derived by hand by the referee, REFEREE.md 4.3; not certified.) So the contour argument of SZ Proposition 6.4 has two poles in the strip: this one at −1, and the zero σ* of W.

4.6 Remark (referee). The sign c > 0 is needed only for σ* > −1. A zero σ* ≠ −1 with −1 − η ≤ σ* < −1 would also violate the rate (3.6) of SZ for α′q > −σ*. A regularity statement for such a mode (e1 > 1) is not written.

4.7 Status of the unconditional theorem for all small k: not proved. What exists, and the exact missing lemma.
- Sign at σ = −1. W(−1, −1) has the sign of −c (Proposition A). c > 0 is certified at four k. For all small k, c > 0 is not proved by a certificate; it follows from the same uniform estimate as below (H stays below 1/k toward the cone).
- Route chosen: fixed τ, with σ = −1 + τk². The scan and the certificates put the root at τ* in (2.0, 2.11) for k² ≤ 0.3. Signs at τ = 3/2 and τ = 13/5 bracket it. This route needs no input from SZ and avoids the points σ = −1 and σ = −q, where the functionals E1, E2 have poles.
- Regular limit. With h = H/k, Φ/k, W/k, m/k², the field of fields.bulk is a rational function of K = k² without a pole at K = 0 (exact check, proof/cert_iv_scaling.py). At K = 0: θρ_b = ρ_b − ρ_b², θh = −1 − ρ_b h, θ(θr) = −σθr, θ(θ(W/k)) = −σθ(W/k) − θr. In these variables the scaled amplitudes are regular: J/(1+σ) = (J/k²)/τ, and the term that the layer t ~ e^{−1/k²} produces for K > 0 is exactly the subtracted outgoing term.
- Evidence that the limit is not degenerate (certified at each point, the limit itself is measured): Dhat/scale at τ = 3/2 is −0.2102, −0.20, −0.20, −0.20 at k² = 10⁻¹, 10⁻², 10⁻³, 10⁻⁴; at τ = 13/5 it is +0.103 at k² = 10⁻³ and 10⁻⁴. At fixed σ = −1/2 it is 0.6035, 0.6193, 0.6208 at k² = 10⁻², 10⁻³, 10⁻⁴ (limit about 0.621).
- **Missing Lemma K_u (k-uniform cone lemma).** Fix τ in (1, 13/5] and t_e. In the rescaled variables there are constants C and p, independent of k in (0, k1], such that |α_i − E_i(t_e) t_e^{−e_i}| ≤ C t_e (1 + |log t_e|)^p × (size of the data at t_e), i = 1, 2. Lemma K of Appendix A gives this bound with constants that grow like powers of 1/k, because it uses the box |H − 1/k| ≤ B.
- Proof plan for K_u (not carried out): replace the box by 0 < H(t) ≤ min(1/k, H(t_e) + (k/q) log(t_e/t)(1 + o(1))), which follows from θH = κ(H − 1/k) + ρ_b H(H² + 2kH − 1) and |ρ_b| ≤ eps t/t_e; replace each supremum over the box by a weighted integral ∫ (t/t_e) P(h(t)) dt/t with a polynomial P; check that every factor 1/(1 − e1) = q/(τk²) and 1/(1 − e2) = q/((τ−1)k²) meets a factor k².
- With K_u, the rest is computation: one Taylor-model run in K on [0, K1] in the rescaled variables at τ = 3/2 and at τ = 13/5 (about 150 new lines; the Taylor-model machinery exists in proof/cert_iv.py). Then every k² in (0, K1] has σ* in (−1 + 1.5k², −1 + 2.6k²). A cover of [K1, 0.27] by the interval certificate of 5.6 completes an unconditional theorem on an explicit range of k.
- The earlier remark stands: the exact layer problem is k²(τ + S d/dS)(1 + κ S d/dS) a1 = (row-1 forcing), with ingoing solutions t S^{−τ} and t S^{1−τ}.

## 5 Proof of Theorem 1A (computer-assisted)

5.1 Mode function. Dhat(σ) is the 2×2 determinant of the two ingoing amplitudes (α1, α2) of the two center-regular solutions, scaled by positive factors. Dhat(σ) = 0 exactly when a nonzero center-regular solution has zero ingoing amplitudes.

5.2 Chain of the proof. Complete statements and proofs: Appendix A.
- Lemma C (center): a Taylor series of order 70 in x = 1 + z for the background and for the two center-regular solutions, with a remainder bound from a contraction argument. The code checks the hypotheses on complex boxes. Start error about 10⁻⁶⁵ at x = 1/32.
- Lemma P (integration): Taylor steps of order 64 in log t, with a remainder from a complex Picard bound and Cauchy's estimate, from x = 1/32 to log t = −28 (about 950 to 1350 steps).
- Lemma K (cone): rigorous bounds for the background on (0, t_e] (including λ0), the limits α_i = lim E_i t^{−e_i} of the functionals E1, E2 (first-order outgoing relation subtracted) with explicit error constants, "zero amplitudes imply θρ, θw = O(t) and ρ_z, w_z continuous at z = 0", and continuity of the determinant in σ with constants evaluated on the σ-interval.
- Certified signs (one JSON certificate each):

| k² | σ | Dhat / scale | sign |
|---|---|---|---|
| 1/10 | −17/20 | −0.2102484 ± 6.3e−8 | − |
| 1/10 | −79/100 | −0.00091448 ± 6.3e−9 | − |
| 1/10 | −789/1000 | 0.00153521 ± 8.0e−9 | + |
| 1/10 | −73/100 | 0.11909842 ± 6.5e−9 | + |
| 1/100 | −197/200 | −0.20 ± 3.4e−3 | − |
| 1/100 | −98/100 | −0.005 ± 6.1e−4 | − |
| 1/100 | −979/1000 | 0.019 ± 5.7e−4 | + |
| 1/100 | −97/100 | 0.1416 ± 7.5e−5 | + |

- Certified λ0 = 0.80054744255 ± 7.4e−12 (k² = 1/10) and 0.977426933 ± 1.1e−10 (k² = 1/100).
- The intermediate value theorem gives σ* in (−0.79, −0.789) and in (−0.98, −0.979). The float roots −0.789627701 and −0.979810107 lie in these brackets.

5.3 Exact-solution test at σ = −1. The two computed center-regular columns must equal S/a and T/a. Nine residual balls contain 0 with radii 3e−43 to 2e−38. A ball that contains 0 does not prove equality, so this is a test of the center lemma, the integrator, and the field formulas, not a proof. The statement itself (the center-regular space at σ = −1 is span{T, S}) is proved by hand in 4.2. The value −2kλ0c of Proposition A is not enclosed by a certificate.

5.4 Scope and gaps of the certified part.
- The u-mass equation: closed by Lemma U (2.6).
- Equality of the certified field formulas with the SZ system: exact symbolic identity (constraint_cert.py checks 1 and 5; REFEREE.md 2). The printed typing errors of SZ (2.23), (2.27), (5.3) are sign errors of the k ∂r_p term against (2.19), (2.31), (5.8); the certified system uses (2.19).
- Lemma C gives the solution on the open disc |x| < x0 and the code evaluates at x = x0. F is analytic on a neighborhood of the closed tube and the solution is bounded, so it continues through x = x0 and the bound holds there by continuity.
- Continuity in σ of the center-regular solution: for x v' = F(x, v, σ) with F analytic and n − J invertible for n ≥ 1 (J does not depend on σ; its eigenvalues are 0, −1, −2), the regular solution is analytic in (x, σ) (standard theorem for Briot–Bouquet systems).
- Asserts added after the referee report: see 5.5.
- Uniqueness and simplicity of the zero in each bracket are not certified.
- Correctness of python-flint 0.9.0 (Arb), sympy 1.14, and of cert.py is assumed. The referee derived every constant of Lemma K by hand and compared it with the code.
- Provenance: all ten certificates were rerun from scratch by the coordinator with the reviewed cert.py and agree with the stored files except for the field `seconds`.
- Note: kss.py with its default matching point (tm = 0.1) is not accurate at k² = 0.01 (λ0 off by 2e−5). scan.py uses tm = 0.012 there. The second solver agrees with the certificate.

5.5 Changes after the referee report, and new point certificates.
- cert.py now asserts H > 0 on the cone box, asserts the bootstrap denominators d1, d2 > 0 also with the σ-interval constants (d2 ≥ 0.999999 in all cases; cmp, d1, d2 are stored), and tests F(0, v0) = 0 (ball contains 0 with radius 2e−232; this is a test, the proof is the symbolic check 5 of constraint_cert.py). Each JSON stores the sha256 of cert.py and fields.py, the certified sign of H(t_e) − 1/k (c > 0), and midpoint and radius of Dhat/scale.
- All ten original certificates were rerun from an empty folder. Dhat, λ0, step counts, constants, and exact-test balls are identical to the earlier files. All 20 certificates carry the same code hashes.
- New certificates (512 bits, center order 70, Taylor order 64, log t_e = −45, 944 to 966 steps, 155 to 160 s each on 10 parallel processes). Lemma K is unchanged; only the cone point is deeper.

| k² | σ | Dhat / scale | sign |
|---|---|---|---|
| 1/1000 | −1997/2000 | −0.200272 ± 9.2e−7 | − |
| 1/1000 | −9981/10000 | −0.027525 ± 6.0e−7 | − |
| 1/1000 | −9979/10000 | +0.022771 ± 2.7e−7 | + |
| 1/1000 | −399/400 | +0.090536 ± 3.0e−7 | + |
| 1/10000 | −19997/20000 | −0.20 ± 5.5e−3 | − |
| 1/10000 | −99981/100000 | −0.03 ± 4.9e−3 | − |
| 1/10000 | −99979/100000 | +0.02 ± 4.6e−3 | + |
| 1/10000 | −3999/4000 | +0.09 ± 1.6e−3 | + |

- Certified λ0 = 0.99771342145307 ± 4.6e−15 (k² = 1/1000) and 0.99977104611629 ± 6.0e−15 (k² = 1/10000). The exact tests at σ = −1 pass at both k (radii at most 1.6e−34).
- These eight certificates were produced after the referee report. The referee did not review them; the code path is the reviewed one with a different L_END.
- Limit of this method toward smaller k: a pilot with log t_e = −60 gave balls that were too wide (each Taylor step leaves a floor near 1e−51, and the relative radius grows by about e^{1.95} per unit of |log t|). Deeper cone points need Taylor order 96 or more.

5.6 Interval-in-k certificate: design and pilot (new, not reviewed). Details and lemma proofs: proof/IV_NOTES.md.
- Design. Every quantity is a Taylor model in eps = k² − mid (degree d = 6, ball coefficients, remainder valid on the whole interval). Adapted variables (ρ_b e^{−l}, θr t^{−e1}, W − Φr, (θW − Φθr − θr/k) t^{−e2}) keep the growth of ball radii near 1e5 over a run, in place of 1e30. Lemmas T1–T5 (Taylor-model arithmetic), C′ and P′ (center and Picard step, uniform in eps), and Lemma K with interval constants are written with proofs in IV_NOTES.md. proof/cert_iv_scaling.py checks by exact computer algebra that the adapted field equals fields.bulk. In point mode the code reproduces cert.py at (1/10, −17/20).
- Mode function at σ = −1 + τk², τ = 3/2 and τ = 13/5.
- Pilot results (256 bits; each run 570 to 750 s with four runs in parallel, 501 s alone):

| k² interval | τ | Dhat / scale | sign |
|---|---|---|---|
| [0.09, 0.11] | 3/2 | [−0.254, −0.116] | − |
| [0.09, 0.11] | 13/5 | [0.014, 0.168] | + |
| [0.0095, 0.0105] | 3/2 | [−0.316, −0.080] | − |
| [0.0095, 0.0105] | 13/5 | [0.087, 0.109] | + |

 So for every k² in these two intervals there is σ* in (−1 + 1.5k², −1 + 2.6k²). The margin at [0.09, 0.11], τ = 13/5 is thin.
- Width. About ±10 % of k² at 0.1 and ±5 % at 0.01. ±20 % failed at degree 6 and 9. The truncation error scales as (w/k²)^{d+1}, because √(k²) and 1/k occur in the field; so the admissible width is proportional to k² and the number of intervals grows as log(b/a).
- Cover estimates (±5 %, d = 6, two τ per interval, about 0.42 s per step; measured, not launched):
 - k² in [1/100, 1/10]: 23 intervals, about 9 CPU-hours.
 - k² in [1/1000, 3/10]: 57 intervals, about 30 CPU-hours; about 50 CPU-hours if the width must halve below 0.01.
 - Above k² = 0.2778 the upper τ must drop to 11/5 so that e1 > 0. This is not piloted.
- Not rigorous or not done: no second check of cert_iv.py or of the lemmas in IV_NOTES.md; the pilot certificates store no code hash; the stored D strings are coarse and `sign` is the rigorous field; step counts grow toward small k in this code (5500 at 1/1000, 21000 at 1/10000) for a reason not diagnosed. The cover needs a go-ahead and a compute target; it was not launched.

## 6 Proof of Theorem 2

6.1 Data of the mode. Let (ρ, w, n) be the admissible mode, σ* ∈ (−1, −k²). By L4, near t = 0: ρ = ρ0 + ρ1 t + O(t²), w = w0 + w1 t + O(t²), where O(t²) stands for t² F(t, S). The scalar-field datum is φ_p^0 = (w − φ̊ ρ)/r̊. By L1 it is analytic at the center. By B1 its only term below t² that is not smooth is −c ρ0 t^{1+κ}. The mass datum n satisfies the z-mass equation with n(−1) = 0, as the theorems require.

6.2 SZ Theorem 3.1 (threshold). The data (ρ, φ_p^0) lie in C_N^β × C_N^{p_k,δ} for all β < 2 and all N. The decomposition of SZ Lemma 2.4 is φ_p^0 = c0 φ̊ + φ1 with c0 = −ρ0; φ1 has no t^{1+κ} term, so φ1 ∈ C_N^{α} for all α < 2. Bound (3.2) of SZ demands |r_p − c0 r_k| ≤ C(−u)^{α' q} with α' q > 1. For the mode, r_p − c0 r_k = (−u)^{−σ*} ρ(z) + ρ0 (−u) r̊(z). Divide by (−u)^{−σ*} and let u → 0 at fixed z: since −σ* < 1 < α' q, this gives ρ(z) = 0 for all z. Then (3.1) demands that φ_p − c∞ = (−u)^{−σ*−1} w(z)/r̊(z) − c∞ is bounded, so w = 0. Then n = 0 by (5.4), because σ* − V ≠ 0. This contradicts that the mode is not zero.

6.3 Z Theorem 2.17 (Ψ-form). The data (ρ, w) lie in C_N^β × C_N^α for all α, β < 2 by L4. Bound (2.45) gives ρ = 0 as in 6.2. Bound (2.44) then demands (−u)^{−σ*} w(z) − c∞ (−u) r̊(z) = O((−u)^{α' q}); the exponents −σ* < 1 < α' q are distinct, so w = 0. Contradiction.

6.4 SZ Theorem 3.2 as printed (φ-form). If ρ0 ≠ 0 the datum φ_p^0 of the mode has threshold regularity only. (Numerically ρ0 ≠ 0: ρ0/w0 = −0.19 at k² = 0.01.) Take b(v) = β v(1 + v) with β = ρ0/(1+κ), and U = mode + G[b].
- G[b] is an exact solution of the linearized system: it is the derivative of the background along a reparametrization u → u + εa(u), v → v + εb(v), and a is chosen so that the center stays at z = −1 (2.5). b(−1) = 0 gives a(−1) = 0.
- Data of U at u = −1: r_p^0 = ρ + b r̊_z and φ_p^0 = (w − φ̊ρ)/r̊ + b φ̊_z. With φ̊_z = λ0/k − c(1+κ) t^κ + O(t) and b = −βt + βt², the coefficient of t^{1+κ} in φ_p^0 is c(−ρ0 + β(1+κ)) = 0. All other non-smooth terms are t² F(t, S). So (r_p^0, φ_p^0) ∈ C_N^β × C_N^α for all α, β < 2 and all N.
- Evolution of G[b]: a(u) = −(β/q)(−u)(1 + O((−u)^q)), b(z(−u)^q) = βz(−u)^q + βz²(−u)^{2q}. So the r-component of G[b] is O(−u) and its φ-component is bounded, uniformly in z.
- So r_p(U) = (−u)^{−σ*} ρ(z) + O(−u). Bound (3.6) of SZ gives ρ = 0 as in 6.2; then β = 0, and (3.5) gives w = 0. Contradiction.

6.5 Z Theorem 3.1 and Z Theorem 1.3 (nonlinear). Z fixes r(−1, ·) = r_k(−1, ·). Take b = −(ρ − ρ0 r̊)/r̊_z on [−1, 0] and U = mode − ρ0 S + G[b]. Then r_p^0(U) = 0, b(−1) = b(0) = 0, b = O(t), and φ_p^0(U) = (w − φ̊ρ)/r̊ + b φ̊_z lies in C_N^{p_k,δ}([−1,0]); extend it to v > 0 inside the class of Z Definition 2.11. The interior solution depends only on the interior data. As in 6.4, r_p(U) = (−u)^{−σ*} ρ(z) + O(−u).
Assumption D (hypothesis of the nonlinear claim): for fixed (u, v) in the interior, the solution of Z Theorem 3.1 with data φ_k + ε φ_p^0 is differentiable in ε at ε = 0, and the derivative is the solution of the linearized system with data (0, φ_p^0). The statement of Z Theorem 3.1 does not imply D: it bounds the difference quotient but does not give its limit. D concerns compact regions {u ≤ u1 < 0} and belongs to local well-posedness, which Z Remark 2.12 claims for this class without proof; Z's own proof (Corollary 4.14) presupposes it. A route without D (weak-* limit of the difference quotients plus uniqueness in the Lipschitz class at a regular center) is not written.
Reading of Z Definition 2.11: as printed it demands |z|^{j−α} d^j f/dz^j ∈ C^{0,δ}([−1, 1]) across z = 0; read literally this excludes the background φ_k itself. I use the one-sided reading. Under it the extension to v > 0 exists (for example c0 φ̊ χ plus an affine extension of φ1 times a cutoff).
Under D, divide (3.3) of Z by ε and let ε → 0: |r_p − c0 r_k| ≲ (−u)^{α q} with α q > 1, for the linearized solution U. This fails as in 6.2. So, under D and the one-sided reading, the bounds of Z Theorem 3.1 fail at every k that has an admissible mode, and with them the statement of Z Theorem 1.3 that every solution in an open neighborhood converges to the background. ADVERSARY.md 8.5 gives independent numerical support: data with r_p^0 = 0 and a compactly supported smooth Ψ_p^0 produce a simple pole at σ* in the Laplace transform.

6.6 The mode is not pure gauge. A pure-gauge solution that keeps the double-null form and the center is G[b] for some b. If G[b] = e^{σ s} × profile, then a(u) and b(v) are powers of −u and −v (separate the variables in a ν̊(z) + b (−u)^{k²} r̊'(z) = (−u)^{−σ} ρ(z)), and G[b] is the family G_σ of ADVERSARY.md 3.3: ρ_G = ν̊ + q t^{e1} r̊'. Its r_in amplitude is qλ0 ≠ 0, so it is not admissible for e1 not an integer. The mode has e1 = −(σ* + k²)/q in (0, 1). So the mode is not G_σ*. Gauge-invariant check (numerical): ADVERSARY.md 3.7.

6.7 What remains true, and what is not claimed.
- SZ Theorem 4.1 (decay e^{(−q + k^{1/8}) s}) is not contradicted: σ* < −q + k^{1/8}.
- SZ Lemma 5.35 (exactly one zero in the box) is consistent with the mode; the zero is σ*, not −1.
- A codimension-one statement is plausible: data whose mode coefficient vanishes decay as SZ claim. Neither paper states it and I did not prove it. It needs the multiplicity of σ* (numerically simple) and the absence of other zeros with Re σ > −1 (numerical only, Section 9).
- I claim linear instability only. I do not claim that Z's nonlinear construction fails on a codimension-one set, and I do not determine the nonlinear end state.

## 7 Algebraic core, Lean

7.1 Statement. Series in powers of t = −z at the cone, σ = −1, q = 1 − k², k ≠ 0, λ0 ≠ 0. SZ (5.44)–(5.45) give for a solution without ingoing part: a1 = k²λ0 a0 + 2kλ0 A0, A1 = λ0(A0 + k a0). The solution Ψ_out has (a0, A0) = (0, A0) with A0 = 1 + σ/q ≠ 0, so its t¹ coefficient in the r-component is 2kλ0 A0 ≠ 0. The translation solution (0, r̊) has coefficients (0, 1) and (0, −λ0). So neither is a multiple of the other. This is the step used in the proof of SZ Proposition 5.38. Also SZ Lemma 5.36 fails at σ = −1: the ingoing exponent e1 equals 1 there, so r_in is C².

7.2 File: <repo>/lean/KSelfSimilar/Coeff.lean (root module KSelfSimilar.lean, `[[lean_lib]] name = "KSelfSimilar"` in lakefile.toml). Theorems: `a1_at_neg_one`, `A1_at_neg_one`, `translation_not_multiple_of_out`, `out_not_multiple_of_translation`, `first_order_outgoing_iff`. Build: `LEAN_NUM_THREADS=2 lake build KSelfSimilar` completed successfully on 2026-12-27 (Lean 4.38.0-rc2, Mathlib from cache). No `sorry`, no `axiom`, no `native_decide`. `#print axioms` gives propext, Classical.choice, Quot.sound for the three main theorems.

7.3 Scope of the Lean file. It checks the rational-function algebra from the printed formulas. It does not check that (5.44)–(5.45) are the correct coefficients of the true system (ADVERSARY.md 5.7 derived them by hand and tested them on two exact solutions), and it does not check the t^{1+κ} step of 4.2.

## 8 Meaning for weak cosmic censorship

A growing mode with smooth interior data means that the k-self-similar naked singularity, at the k where the mode exists, is linearly unstable inside the class in which SZ and Z claim stability, including the threshold Hölder class C^{1,κ}. This is proved at k² = 1/100 and 1/10, and it is conditional for all small k (1.1). If the nonlinear solution map is differentiable (assumption D), then at every k with such a mode generic small perturbations in that class leave every neighborhood in which the linear approximation holds, and the convergence to the background claimed for an open set of data around φ_k does not hold in the stated form. This is the direction that weak cosmic censorship predicts: Christodoulou proved that naked singularities are non-generic in the BV class, and the result removes a claimed exception in a smaller class. It does not prove censorship in the threshold class. Linear theory does not determine the end state. The perturbed solution can form a trapped surface, disperse, or approach another singular solution; the three nonlinear runs in NOTES.md 5.3 suggest collapse for one sign of the perturbation and dispersal for the other, but those runs are weak evidence. A set of data of codimension one can still lead to naked singularities.

## 9 Attempts to break Theorem 1, and the zero count in scan.csv

9.1 Higher-order weighted norms. L4 gives all orders N and the Hölder condition. The first non-analytic term of the mode is t^{2+κ}.
9.2 Compatibility at the center. The mode is analytic at z = −1 with ρ = w = n = 0 there; φ_p^0 = (w − φ̊ρ)/r̊ is analytic there. Numbers: ADVERSARY.md 2.3.
9.3 Constraints. Lemma U proves that the mode satisfies the u-mass equation. Float checks: kss.py 10⁻⁹ to 10⁻¹⁴; verify/ 10⁻¹⁰.
9.4 Gauge. The center condition r_p = 0 at z = −1 holds. The papers impose no condition on r_p at the cone in the linear theorems. For Z, where r is not perturbed on the initial cone, 6.5 constructs the gauge-equivalent solution with r_p^0 = 0.
9.5 Form of SZ Theorem 3.2. As printed it uses φ_p; the mode itself then has threshold regularity when ρ0 ≠ 0. This is the only condition I found that excludes the mode itself. 6.4 removes it with a pure-gauge correction.
9.6 Not excluded by anything I found: the mode stands.
9.7 scan.csv, column zeros_in_box: 1 for k² ≤ 0.27 and 5 for k² ≥ 0.28. The four extra zeros are a numerical artifact. Evidence (targeted diagnostics, the scan was not rerun):
- They are two conjugate pairs near σ ≈ 1.8 ± 29.7i (k² = 0.28), 1.9 ± 28.8i (0.30), 1.8 ± 27.6i (0.33). They enter the box through the edge |Im σ| = 30, not through Re σ = −1. With the edge at 60 the count is 5 also at k² = 0.27; with the edge at 10 or with Re σ < 1 it is 1 at every k².
- They move with the truncation of the center Taylor series. With 80 terms in place of 50, or with the matching point x = 0.25 in place of 0.4, the located root leaves the box (to Re σ ≈ −2.9) and the count is 1 at k² = 0.28 and 0.33. σ* does not change (14 digits).
- At these points the u-constraint residual is 0.005 to 0.015; at the true mode it is 10⁻¹³.
- The collocation matrix (n = 64) has no eigenvalue there.
- They are not gauge zeros: the gauge solution G_σ is not admissible at these σ.
Conclusion: for k² = 0.01 to 0.33 the numerical count of zeros in −1 < Re σ < 5, |Im σ| < 30 is 1. The 50-term center series is not converged at |σ| ≈ 30. The count is numerical, not a proof.

## 10 Certificates and how to rerun

- Lean: `cd <repo>/lean && LEAN_NUM_THREADS=2 lake build KSelfSimilar` (only when no other lake process runs).
- Certified enclosures: folder proof/ (cert.py, fields.py, test_fields.py, run_all.sh, certs/*.json, logs/). `cd proof && ./run_all.sh` reruns all ten certificates (about 4 minutes on 10 cores, skips finished ones, checkpoints every 50 steps; delete certs/ for a clean run). One point: `.venv/bin/python cert.py 1/10 -79/100`. Field check against kss.py: `../.venv/bin/python test_fields.py`. Environment: `uv venv .venv && uv pip install --python .venv/bin/python python-flint numpy`.
- Certificates: 20 files in proof/certs/, five per k² (four sign certificates and the σ = −1 test) for k² = 1/10, 1/100, 1/1000, 1/10000. `./run_all.sh` runs two batches of ten, about 4 minutes each. Parameters for the two small k: `L_END=-45`.
- Interval pilot: proof/cert_iv.py, proof/cert_iv_scaling.py, proof/IV_NOTES.md, proof/certs_iv/ (15 JSON), proof/logs_iv/. Fields: inputs, precision, steps, Lemma C and Lemma K constants, enclosures of λ0 and Dhat, sign.
- Constraint identities (Lemma U, system identity): `cd proof && ../verify/.venv/bin/python constraint_cert.py` (sympy, about 11 s, six checks).
- Float solvers: `.venv/bin/python scan.py check` (first solver); `verify/.venv/bin/python verify/modes.py 0.01 0.1` (second solver).

## 11 Deviations from the papers' notation

- t = −z, θ = t d/dt, κ = k²/q = p_k k², S = t^κ.
- (ρ, w, n) for the profiles of (r_p, Ψ_p, m_p); the papers write (r̂_p, Ψ̂_p, m̂_p).
- e1, e2 for the ingoing exponents; β, γ for ingoing amplitudes; c for the coefficient of t^{1+κ} in φ̊.
- ρ_b, H for the background variables of B3 (not in the papers).
- "Admissible" (2.7) replaces "Dirichlet and outgoing" of SZ; they agree by L1–L3.
- kss.py uses units Ric = 2 dφ dφ and W = Ψ.

## 12 Not checked

- SZ Sections 4, 5.2–5.6, 5.9, 6, 7 and the proofs in Z, line by line. Theorem 1B depends on SZ Proposition 5.26 and (5.110).
- Christodoulou 1994 (background existence and B1 in his coordinates) was not read.
- L1–L4 and Lemma U are not machine-checked in a proof assistant. L4 and Lemma U were written by the referee; a second reader has not checked them. L2–L3 at σ = −1 (continued outgoing family) are taken from SZ Proposition 5.14 and 5.26.
- The Lean build was not rerun after the first successful build.
- Assumption D.
- cert_iv.py, IV_NOTES.md (Taylor-model lemmas), and the pilot certificates: no review. Lemma K_u: not proved.
- The eight certificates at k² = 1/1000 and 1/10000 were not seen by the referee.
- The limits λ0 → 1, kc → 1, a → 1 as k → 0, and the O(k⁴) remainder.
- Simplicity of the zero σ* and the absence of other zeros with Re σ > −1 (numerical only).
- Citing papers and errata beyond arXiv v1 (ADVERSARY.md 7.6).
- No author was contacted and nothing was posted.

## Appendix A: certified computation, definitions and lemmas with proofs

Section numbers inside this appendix (for example 5.4) refer to the appendix sections A.1 to A.8. Plain ASCII notation: th = θ, kap = κ, rho = ρ_b of B3.

Date: 2026-12-27. Code: `fields.py`, `cert.py`, `test_fields.py`, `run_all.sh`. Certificates: `certs/*.json`.

### A.1 Result

1. Notation. t = -z in (0,1], th = t d/dt, l = log t, q = 1 - k^2, kap = k^2/q. Center t = 1 (x = 1 - t = 0). Cone t = 0.
2. Statement C (computer-assisted). Let k^2 = 1/100 with (sigma_-, sigma_+) = (-98/100, -979/1000), or k^2 = 1/10 with (sigma_-, sigma_+) = (-79/100, -789/1000). Then there is sigma* in (sigma_-, sigma_+) and a nonzero solution y = (r, th r, W, th W, m) of the mode system 2.2 on 0 < t < 1 such that:
   - y is analytic at the center in the sense of 3.1 (r = O(x), W = O(x), m = O(x^3));
   - th r = O(t) and th W = O(t) as t -> 0, r, W, m have limits at t = 0, and r_z, W_z extend continuously to z = 0.
3. Certified signs of Dhat (definition 5.4). Each row is one certificate.

| k^2 | sigma | sign | Dhat / scale (enclosure) | steps |
|---|---|---|---|---|
| 1/10 | -17/20 | - | [-0.2102484 +/- 6.25e-8] | 1356 |
| 1/10 | -79/100 | - | [-0.00091448 +/- 6.28e-9] | 1307 |
| 1/10 | -789/1000 | + | [0.00153521 +/- 8.03e-9] | 1306 |
| 1/10 | -73/100 | + | [0.11909842 +/- 6.46e-9] | 1276 |
| 1/100 | -197/200 | - | [-0.20 +/- 3.35e-3] | 956 |
| 1/100 | -98/100 | - | [-0.005 +/- 6.12e-4] | 955 |
| 1/100 | -979/1000 | + | [0.019 +/- 5.69e-4] | 955 |
| 1/100 | -97/100 | + | [0.1416 +/- 7.51e-5] | 953 |

4. Certified background constant lambda0 = -lim rho/t = dR/dz(0) (R(0) = 1): [0.80054744255 +/- 7.4e-12] at k^2 = 1/10 and [0.977426933 +/- 1.1e-10] at k^2 = 1/100.
5. Cross-check with the float solvers. The brackets contain the float roots -0.789627701 and -0.979810107 (kss.py, verify/modes.py). 2 k lambda0 = 0.506311 and 0.195485 agree with verify/diag.log. kss.py with default parameters gives lambda0 = 0.97745 at k^2 = 0.01; this differs from the certified value by 2e-5. The error is in the kss.py default fit at this k, not in the certificate (verify/ agrees with the certificate).
6. Exact-solution test at sigma = -1 (`certs/*_sig_-1_1.json`). The two computed center-regular columns must equal S/a and T/a (S = scaling solution, T = translation solution, a = R'(center)). Nine residual balls (for example "column b: r", "column a: m - g r/(2(1+g))") all contain 0, with radii from 3e-43 to 2e-38, after about 1000 to 1500 steps. A ball that contains 0 does not prove equality; this is a test, not a proof (the statement is proved by hand in 4.2 of the main text). It tests the center lemma, the integrator, and the field formulas against exact solutions. It does not enclose a determinant at sigma = -1, because the functional E1 of 5.2 has the factor 1/(1+sigma).

### A.2 Equations

1. Background (derived from kss.py `bg_rhs`; `test_fields.py` checks equality to 1e-14). rho = thR/R, H = R thPhi/thR:
   - th rho = rho - rho^2 (1 + 2kH + H^2),
   - th H = kap (H - 1/k) + rho H (H^2 + 2kH - 1),
   - th Phi = rho H,
   - g = mu/(1-mu) = (k + q rho H)^2/(1 - q rho) + q H^2 rho.
2. Mode system: th y = (A0 + sigma A1) y with y = (r, th r, W, th W, m). It is the system of kss.py `linmat` (linearized r-wave equation, Psi-wave equation, and v-mass equation; SZ (2.26), (2.27), (2.29) with e^{sigma s} dependence). The entries depend on (rho, H, Phi) only (`fields.bulk`). With X = rho[((1-q rho) g (2+g) + sigma g) r - 2(1-q rho)(1+g)^2 m] + g(2q rho - 1) th r and v = -g rho (1 - q rho):
   - q th(th r) = X - sigma th r,
   - q th(th W) = Phi X - k th r + v (W - Phi r) - sigma th W,
   - th m = [H(Phi rho r - Phi th r - rho W + th W) - H^2 th r/2]/(1+g) + H^2 rho (g r/(2(1+g)) - m).
3. Phi enters with a free additive constant. If y solves the system for Phi, then (r, th r, W + C r, th W + C th r, m) solves it for Phi + C. The code integrates with Phi(center) = 0 and changes to Phi(cone) = 0 at the end (5.1).
4. Center variables: x dv/dx = F(x, v) with v = (rt, eta, Phi, Y_a, Y_b), rt = -x rho, eta = H/x, Y = (r/x, th r, W/x, th W, m/x^2) (`fields.center`). `test_fields.py` checks F against `fields.bulk` by the chain rule.
5. The u-mass equation (SZ (2.28)) is not part of this system. See 7.

### A.3 Lemma C (center)

1. Setting. F is analytic near (0, v0), v0 = (1, k/(2q), 0, 1, -1, 0, 0, 0, 0, 0, 1, -1, 0), and F(0, v0) = 0. J = dF/dv(0, v0). The code computes J exactly in ball arithmetic as [F(x, v0 + e_j x)]_1 - [F(x, v0)]_1 and solves (n - J) v_n = [F(x, sum_{j<n} v_j x^j)]_n for n = 1..p (p = 70). The solve succeeds, so n - J is invertible. The balls v_n enclose the unique formal Taylor coefficients. A "center-regular solution" is a solution with v analytic at x = 0 and v(0) = v0 up to the choice of the kernel vector; the two columns have Y(0) = (1,-1,0,0,0) and (0,0,1,-1,0). Every solution with analytic Y and the given background is a combination of these two columns (formal uniqueness).
2. Lemma C. Let v_p*(x) be the exact truncated series. Assume:
   - (i) F is analytic on {|x| <= x1, v = v_p*(x)} and |x v_p*' - F(x, v_p*)| <= M componentwise there;
   - (ii) on the tube {|x| <= x0, |v_i - v_p*,i(x)| <= delta} F is analytic and max_i sum_j |dF_i/dv_j| <= L, where delta = M (x0/x1)^{p+1};
   - (iii) L < p.
   Then there is an analytic solution v on |x| < x0 with |v_i(x) - v_p*,i(x)| <= delta/(p+1-L) (|x|/x0)^{p+1}.
3. Proof. Res*(x) = x v_p*' - F(x, v_p*) is analytic on |x| <= x1 and its Taylor coefficients 0..p vanish by the recursion. The Schwarz lemma gives |Res*(x)| <= M (|x|/x1)^{p+1} = delta (|x|/x0)^{p+1} for |x| <= x0. Write v = v_p* + e. The equation is x e' = G_e(x), G_e = F(x, v_p*+e) - F(x, v_p*) - Res*. On the complete space of analytic e with norm ||e|| = sup_i sup_x |e_i(x)|/(delta (|x|/x0)^{p+1}) <= 1 define (Ke)(x) = integral_0^1 G_e(tau x) dtau/tau. Then x (Ke)' = G_e. By (ii) and the mean value theorem on the convex tube, |G_e(x)| <= delta (L ||e|| + 1)(|x|/x0)^{p+1}, so ||Ke|| <= (L||e|| + 1)/(p+1) <= 1 and K is a contraction with factor L/(p+1). The fixed point satisfies ||e|| <= 1/(p+1-L). QED.
4. What the code checks (`center_start`): x1 = 1/4, x0 = 1/32, p = 70. It evaluates (i) on a complex square that contains the disc |x| <= x1, (ii) with forward-mode derivatives over complex balls on a square that contains |x| <= x0, and asserts (iii). Certified values: L = 2.67 (k^2 = 1/10) and 2.26 (k^2 = 1/100); start error 2.1e-65 and 5.1e-66.
5. The solution is real for real x. The background part (rt, eta, Phi) of the solution is the center-regular background, normalized by scale invariance. The background has no free parameter after scaling.

### A.4 Lemma P (one integration step)

1. Lemma P. Let u' = F(u) with F analytic on the polydisc Pi = {|u_i - a_i| <= r_i} and |F_i| <= M_i on Pi. Let rc = min_i r_i/M_i. Then the solution with u(0) = a is analytic on |s| < rc and stays in Pi. Its Taylor coefficients satisfy |c_{i,n}| <= r_i/rc^n. For |h| = theta rc with theta < 1: |u_i(h) - sum_{n<=N} c_{i,n} h^n| <= r_i theta^{N+1}/(1-theta).
2. Proof. The Picard iterates map the set of analytic functions on |s| < rc with values in Pi into itself, and converge. Cauchy's estimate on u_i - a_i gives the coefficient bound. QED.
3. What the code checks (`step`): u = (rho, H, Phi, y_a, y_b) (13 components), independent variable l. The code evaluates F on complex squares that contain the polydisc around every point of the current ball, takes M_i from the ball result, uses a strict lower bound of rc, theta <= 1/8, N = 64, and computes the Taylor coefficients by the exact recursion on balls. The radii r_i are heuristic floats; the lemma holds for every positive choice. Precision is 512 bits. The integration runs from x = 1/32 to log t_e = -28.0.

### A.5 Lemma K (cone)

Throughout, 0 < t <= t_e, eps = |rho(t_e)|, sigma real with 0 < e1 < e2 < 1, where e1 = -(sigma+k^2)/q and e2 = -sigma/q = e1 + kap, and 1 + sigma != 0, q + sigma != 0.

1. Background on (0, t_e]. Assume rho(t_e) < 0. Then:
   - (a) rho < 0 and |rho(t)|/t is nondecreasing in t, so |rho(t)| <= eps t/t_e. Proof: th log|rho| = 1 + |rho| Q with Q = (H+k)^2 + 1 - k^2 > 0.
   - (b) Let B > 0 and hbar = sup{|H(H^2+2kH-1)| : |H - 1/k| <= B}. If |H(t_e) - 1/k| + hbar eps/(1-kap) < B, then |H(t) - 1/k| < B on (0, t_e]. Proof: th[(H - 1/k) t^{-kap}] = t^{-kap} rho H(H^2+2kH-1). Integrate from t to t_e and use (a); a continuity argument closes the bound.
   - (c) With Hbar = 1/k + B and Qbar = sup Q on the box: lambda0 = lim |rho|/t exists and lies in (|rho(t_e)|/t_e) [exp(-Qbar eps), 1].
   - (d) Phi has a limit Phi(0) in Phi(t_e) + [0, Hbar eps]. With Phi~ = Phi - Phi(0): |Phi~(t)| <= Hbar |rho(t)|.
   The system is used below with Phi~ in place of Phi and W~ = W - Phi(0) r (2.3). The tilde is dropped.
2. Functionals. Let c_r = k^2(2+k^2+sigma), c_m = 2(1+k^2)^2, J = c_r r - c_m m, K = -k^2 W - J/k, omega = th W - (th r)/k,
   - E1 = th r - rho J/(1+sigma),
   - E2 = omega - rho K/(q+sigma).
   The subtracted terms are the first-order outgoing relations (SZ (5.42), (5.43); m is not eliminated). Direct computation with 2.1 and 2.2 gives
   - q th E1 + (sigma+k^2) E1 = F1, F1 = (f_r - rho J) + q rho^2 Q J/(1+sigma) - q rho (c_r th r - c_m th m)/(1+sigma),
   - q th E2 + sigma E2 = F2, F2 = (f_W + k^2 rho W) - (f_r - rho J)/k + q rho^2 Q K/(q+sigma) - q rho th K/(q+sigma),
   with f_r = X + k^2 th r and f_W = Phi X + v (W - Phi r). With gam = (g - k^2)/rho = (2kqH + q^2 rho H^2 + k^2 q)/(1 - q rho) + q H^2:
   - f_r = rho[(2qg - gam) th r + ((1-q rho) g (2+g) + sigma g) r - 2(1-q rho)(1+g)^2 m],
   - f_r - rho J = rho (2qg - gam) th r + rho^2 (beta_r r - beta_m m), beta_r = gam(2+sigma) + gam(g+k^2) - q g(2+g), beta_m = 2 gam (2+g+k^2) - 2q(1+g)^2,
   - f_W + k^2 rho W = -rho^2 (gam - q g) W - v Phi r + Phi X.
3. A priori bound. Let u = max(|r|,|W|,|m|), P(t) = sup_{[t,t_e]} s^{-e1} max(|th r|, |omega|), U(t) = sup_{[t,t_e]} u, Phat = P t_e^{e1}. The constants a1, b1, a2, b2, c_m1, c_m2, c_m', m11, m12, C_u are suprema over the box rho in [-eps, 0], |H - 1/k| <= B of the explicit expressions in `cert.cone` (for example a1 = sup|2qg - gam|, b1 = sup|(1-q rho)g(2+g) + sigma g| + 2 sup|(1-q rho)(1+g)^2|). They give
   - |f_r| <= |rho|(a1 |th r| + b1 u), |f_W - f_r/k| <= |rho|(a2 |th r| + b2 u), |th m| <= c_m1 |th r| + c_m2 |th W| + |rho| c_m' u.
   The integrated forms of q th(th r) + (sigma+k^2) th r = f_r, q th omega + sigma omega = f_W - f_r/k, th r, th W = omega + (th r)/k, th m, with (a), give
   - Phat <= phat_e + (eps/q)(m11 Phat + m12 U), U <= u_e + C_u Phat + eps c_m' U,
   where phat_e and u_e are the values at t_e. Since P(t) and U(t) are finite for each t > 0 and the coefficients are small, this gives bounds Phat <= Phat_max and U <= U_max, uniform in t. The code asserts positivity of the two denominators.
4. Lemma K. The limits alpha_i = lim_{t->0} E_i(t) t^{-e_i} exist, and
   - |alpha_1 t_e^{e1} - E1(t_e)| <= (eps/q)[G1 Phat_max + eps G2 U_max/(2-e1)],
   - |alpha_2 t_e^{e2} - E2(t_e)| <= (eps/q)[G4 Phat_max/(1-kap) + eps G5 U_max/(2-e2)],
   with the constants G1..G5 of `cert.cone`. Define Dhat = det[alpha_i(column j) t_e^{e_i}]. Its sign is the sign of D = det[alpha_i(column j)].
   Proof. th(E1 t^{-e1}) = t^{-e1} F1/q. From 5.2, 5.3, and (a): |F1(s)| <= eps (s/t_e)[G1 P s^{e1} + eps (s/t_e) G2 U]. The integral of s^{-e1}|F1|/q ds/s over (0, t_e] is at most the stated bound. The same holds for E2 with s^{-e2} s^{e1} = s^{-kap}. QED.
5. Zero amplitudes imply the outgoing condition. If alpha_1 = alpha_2 = 0 for a solution, then E_i(t) t^{-e_i} = (1/q) integral_0^t s^{-e_i} F_i ds/s, so |E1(t)| + |E2(t)| <= C t^{1+e1}. Hence th r = rho J/(1+sigma) + O(t^{1+e1}) = O(t) and th W = O(t). Then r, W, m have limits (their th-derivatives are O(t^{e1}) at worst, here O(t)), and r_z = -(th r)/t -> lambda0 J(0)/(1+sigma), W_z has a limit as well. QED.
6. Continuity of D in sigma. On a compact sigma-interval inside the hypotheses, G1..G5, m11, m12, C_u are bounded (the code evaluates them with sigma as an interval; entry `uniform_constants_sigma_interval` in the sigma_- certificates of the outer brackets). The solution at fixed t depends continuously on sigma (Lemma C constants and the ODE are continuous in sigma). The proof of 5.4 gives, for t <= t_e, |alpha_1 - E1(t) t^{-e1}| <= (eps/q) t_e^{-e1}[G1 Phat_max t/t_e + eps G2 U_max (t/t_e)^{2-e1}/(2-e1)], and the same for alpha_2. So alpha_i is a uniform limit of continuous functions of sigma, and D is continuous. With opposite certified signs at sigma_- and sigma_+, D has a zero sigma* in between. A kernel vector of the 2x2 amplitude matrix gives a nonzero center-regular solution with alpha = 0; 5.5 applies. This proves Statement C. The outer brackets (-17/20, -73/100) and (-197/200, -97/100) carry the uniform constants; the inner brackets lie inside them.
7. What the code checks (`cone`): rho(t_e) < 0, hypothesis (b), all suprema by ball evaluation on the box, the two denominators, the error radii, and the certain sign of Dhat. At log t_e = -28: eps = 5.4e-13 (k^2 = 1/10) and 6.6e-13 (k^2 = 1/100). G1..G5 are at most 4.3e3 (k^2 = 1/10) and 2.7e6 (k^2 = 1/100). The relative error of the amplitudes is below 3e-8 and 2e-3.

### A.6 Rigor table

| Step | Status |
|---|---|
| Formulas 2.1, 2.2 are the mode form of SZ (2.18), (2.19), (2.21) linearized | Exact symbolic identity (constraint_cert.py check 1, by the referee). Float check against kss.py to 1e-14 (`test_fields.py`). |
| Center start (Lemma C) | Rigorous: proof 3.3, hypotheses checked in ball arithmetic. |
| Integration from x = 1/32 to log t = -28 (Lemma P) | Rigorous: proof 4.2, hypotheses checked in ball arithmetic. |
| Background at the cone, lambda0 (5.1) | Rigorous. |
| Amplitudes and sign of Dhat (Lemma K) | Rigorous: proofs 5.1 to 5.4, constants by ball evaluation. |
| Zero amplitudes imply th r, th W = O(t), r_z and W_z continuous at the cone (5.5) | Rigorous (proof by hand; uses the same bounds). |
| Continuity of D in sigma (5.6) | Rigorous (proof by hand; uniform constants checked by the code). |
| Existence of sigma* in the brackets (Statement C) | Computer-assisted proof, given the rows above. |
| Correctness of python-flint 0.9.0 / Arb, and of the 250 lines of `cert.py` | Assumed. No independent implementation of the certified path. The float solvers agree (1.5). |
| The solution satisfies the u-mass equation | Proved: Lemma U of the main text (exact identities in constraint_cert.py). A.7 is superseded. |
| Regularity at the cone beyond continuous first derivatives (C^2, weighted norms to order N) | Lemma L4 of the main text (hand proof, one reader). |
| The solution is not pure gauge | Not certified here (ADVERSARY.md 3.7 is float). |
| Uniqueness of the zero in the bracket, simplicity | Not certified. |
| Interval of k^2 | Not done. One (k^2, sigma) point takes 150 to 210 s. Ball radii grow by about 1e30 over the integration, so a k-interval of useful width does not survive without a variational (Lohner-type) integrator. Not minute-scale. |

### A.7 The u-mass equation (superseded by Lemma U, main text 2.6)

1. The certified solution solves the three equations of 2.2. The full linearized system also contains the u-mass equation, which the mode system treats as a constraint.
2. Argument (not certified). For the nonlinear system the u-mass residual obeys a homogeneous linear transport equation in v when the other equations hold. Its linearization gives th C = c(t) C for the linear residual C of a mode solution. The constraint-violating solution of the 5D system is the one with m of order 1 at the center (eigenvalue -2 of the center matrix for m/x^2). It is not center-regular. So C = 0 for center-regular solutions.
3. Evidence. NOTES.md section 5: kss.py finds the constraint residual at 1e-9 to 1e-14 on the center-regular solutions. At sigma = -1 the certified columns equal S/a and T/a (1.6), which satisfy the full system.
4. Weakest step of this part: item 2 is an argument, not a certificate.

### A.8 Files and rerun

1. `fields.py`: vector fields, generic in the number type. `test_fields.py`: float checks against kss.py (run with `../.venv/bin/python test_fields.py`).
2. `cert.py K2 SIGMA [SIGMA_LO SIGMA_HI | exact]`: one certificate; writes `certs/k2_<K2>_sig_<SIGMA>.json`; skips a finished certificate; checkpoints every 50 steps to `certs/*.ckpt` and resumes.
3. `./run_all.sh`: all ten certificates in parallel, about 4 minutes on 10 cores. Delete `certs/` first for a clean rerun. Environment: `uv venv .venv && uv pip install --python .venv/bin/python python-flint numpy`.
4. Certificate fields: inputs, precision, step count, log t_e, Lemma C constants (`center`), Lemma K constants and per-column values E_i, error radii, Phat_max, U_max (`cone`), enclosure of lambda0, of Dhat, and its sign.

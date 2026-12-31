# Referee report on THEOREM.md (growing mode of the k-self-similar interior)

Date: 2026-12-27. Referee stance: adversarial. I assumed an error exists and searched for it.
Objects: THEOREM.md, proof/cert.py, proof/fields.py, proof/run_all.sh, proof/certs/*.json, lean/KSelfSimilar/Coeff.lean.
Sources: Singh–Zheng arXiv:2605.16095v1 ("SZ") and Zheng arXiv:2605.16235v1 ("Z"), arXiv HTML, downloaded today and read by me. Quotes are from that text; formulas are in plain notation.
I did not edit THEOREM.md or cert.py. I added one file: proof/constraint_cert.py.

## 0 Result

0.1 I found no error that removes the mode. I found one wrong inference, several overstatements, and four gaps. I closed two gaps here (the u-mass equation, section 3; the regularity lemma L4, section 5.3). Both closures need an independent check.

0.2 Verdicts.

| Task | Verdict |
|---|---|
| 1 Certificate is a proof | RIGOROUS for the stated Theorem 1A, with small fixable GAPs (1.7). Provenance GAP: cert.py is newer than the JSON files; I reproduced 4 of 10. |
| 2 Certified system is the right system | RIGOROUS (exact symbolic identity, section 2). This upgrades the "float check" row of THEOREM.md A.6. |
| 3 u-mass constraint | GAP in THEOREM.md, now closed: proof in section 3, exact check in proof/constraint_cert.py. |
| 4 Proposition A and Lean | Hand argument RIGOROUS, conditional on SZ Proposition 5.26. Lean file matches the printed (5.44)–(5.45). Lean build NOT rerun. |
| 5 Theorem 2 membership | Ψ-form (Z 2.17), SZ 3.1, SZ 3.2: correct for the two certified k, after L4 is written (GAP, fixable; proof supplied in 5.3). Z 3.1 and Z 1.3: conditional (assumption D, and one ambiguity in Z Definition 2.11). |
| 6 Logical form | OVERSTATED in THEOREM.md 1.1, the status table, and Theorem 2. "The theorems fail" holds without condition only at k² = 1/100 and 1/10. The papers give no explicit k₀. |
| 7 Alternative explanations | None found. Both papers are still v1 only. No erratum, no comment, no duplicate work found. |

0.3 Severity list.
- Wrong inference (minor): THEOREM.md 5.3 and A.1.6 say that nine zero-containing balls "certify" that the center-regular space at σ = −1 is span{T, S}. A ball that contains 0 does not prove equality. The statement is true by a two-line hand argument (4.3).
- Overstatement (major for the message to the authors): section 6.
- Gap (major, closed here): u-mass equation.
- Gap (major, proof supplied here): L4, weighted Hölder regularity of the mode to order N.
- Gap (medium): assumption D; extension of the data to v > 0 in Z Definition 2.11.
- Gap (medium, procedural): certificate provenance.
- Gaps (small): 1.7.

## 1 Task 1: is the certificate a proof?

1.1 Center series (`center_start`, Lemma C). RIGOROUS, with two small gaps.
- Recursion. x v' = F(x, v), v = Σ v_n xⁿ. Coefficient n gives (n − J) v_n = [F(x, Σ_{j<n} v_j xʲ)]_n, J = ∂F/∂v(0, v0). The code computes J exactly as a first-order difference, which is exact because order 1 is linear in the order-1 coefficient. `arb_mat.solve` fails if it cannot certify invertibility. I computed J symbolically: its eigenvalues are 0 (three times), −1 (three times), −2 (twice) per column block, and J does not depend on σ. So n − J is invertible for every n ≥ 1.
- The code does not check F(0, v0) = 0 (order 0 of the recursion). I checked it symbolically for both columns (constraint_cert.py, check 5). Small gap in the code, closed.
- Contraction. I rederived it. Res* has a zero of order p + 1, the Schwarz lemma gives |Res*| ≤ δ (|x|/x0)^{p+1}, K e = ∫₀¹ G_e(τx) dτ/τ, ‖K e‖ ≤ (L‖e‖ + 1)/(p + 1), contraction factor L/(p + 1), fixed point ‖e‖ ≤ 1/(p + 1 − L). Correct. The mean value step is valid because each fiber of the tube is a polydisc.
- Constants. M is a ball bound on one complex square that contains |x| ≤ 1/4. L is the maximal row sum of |∂F/∂v| from forward-mode derivatives over complex balls on a square that contains the tube. I checked the `Dual` class rule by rule (add, mul, neg, sub, rsub, inv, div, rdiv). L = 2.26 and 2.67 agree with the row sums of J at the center (2 + k/q plus box inflation).
- Small gap: the lemma gives the solution on the open disc |x| < x0, and the code evaluates at x = x0. Fix: F is analytic on a neighborhood of the closed tube (the ball evaluation is finite on the closed square), the solution is bounded, so it continues through x = x0 and the bound holds there by continuity. One sentence.

1.2 Taylor steps (`step`, Lemma P). RIGOROUS. The a-priori enclosure is verified, not assumed.
- The code evaluates the vector field on complex boxes [U ball + square of radius r_i]. Each box contains the polydisc of radius r_i around every point of the current ball. M_i is the ball bound of |F_i| on the box. rc is a float lower bound of min r_i/M_i, reduced by 1e−9. The system is autonomous. So every solution that starts in the ball stays in its polydisc for |s| < rc (Picard), and Cauchy's estimate gives |c_{i,n}| ≤ r_i/rcⁿ. The tail is r_i θ^{N+1}/(1 − θ) with θ = |h|/rc ≈ 0.1249 as an exact ball.
- The polynomial has degree 64 (65 coefficients). The tail exponent is 65. Consistent.
- Floats enter only in the heuristic radii, in rc (lower bound, safe), and in h (converted exactly). The step sum uses exact rationals.
- If a denominator ball contains 0, the bound becomes infinite, rc becomes 0, and the run stalls. It cannot pass.

1.3 Cone (`cone`, Lemma K). RIGOROUS. I derived every constant by hand from fields.bulk and compared it with the code line.
- (a) θ log|ρ| = 1 + |ρ|Q, Q = (H + k)² + 1 − k² > 0. So |ρ|/t is nondecreasing and |ρ(t)| ≤ eps·t/t_e. Correct.
- (b) θ[(H − 1/k) t^{−κ}] = t^{−κ} ρ H(H² + 2kH − 1). Integration gives |H − 1/k| ≤ De + hbar·eps/(1 − κ) < B. Correct, with the continuity argument.
- (c) λ0 ∈ (|ρ(t_e)|/t_e)·[exp(−Qbar·eps), 1]. Correct.
- (d) Φ(0) ∈ Φ(t_e) + [0, Hbar·eps] needs H > 0 on the box. The code does not assert it. It holds: H box = [10 ± 7.62] and [3.16 ± 0.311]. Small gap.
- a1, b1, a2, b2, cm1, cm2, cmp_, m11, m12, Cu: each equals my bound of the corresponding term. The bootstrap is a pair of linear inequalities with finite P(t), U(t); no continuity argument is needed. The code asserts d1 > 0 and d2 > 0.
- G1 … G5 and the error radii err1, err2: equal to my derivation. The integrals are ∫(s/t_e) ds/s ≤ 1, ∫(s/t_e)² s^{−e1} ds/s ≤ t_e^{−e1}/(2 − e1), ∫(s/t_e) s^{−κ} ds/s ≤ t_e^{−κ}/(1 − κ), ∫(s/t_e)² s^{−e2} ds/s ≤ t_e^{−e2}/(2 − e2).
- The identities behind the constants (g − k² = ρ·gam; evolution of θr and ω; evolution of E1 and E2; β_r, β_m; the form of f_W + k²ρW) are exact symbolic identities. I checked all of them (constraint_cert.py, check 6).
- "Zero amplitudes imply θr, θW = O(t) and continuous ρ_z, w_z" (A.5.5): correct. The converse is trivial. So for 0 < e1 < e2 < 1 the condition α1 = α2 = 0 is equivalent to "C¹ up to the cone", without any input from SZ.

1.4 Continuity in σ (A.5.6). RIGOROUS with two small gaps.
- The uniform bound needs d1, d2 > 0 with the σ-interval constants. The code returns before this assert when `sig_iv` is given, and `cmp_` is not in the JSON. I recomputed: d2 ≥ 0.999999 in both cases.
- Continuity of the center-regular solution in σ uses "Lemma C constants are continuous in σ". Lemma C was checked at points only. Use the standard theorem instead: for x v' = F(x, v, σ) with F analytic and n − J invertible for n ≥ 1 (J does not depend on σ here), the solution is analytic in (x, σ). Cite it.
- I recomputed the uniform constants for (−197/200, −97/100) and (−17/20, −73/100) from the background of my own reruns. They are finite and agree with the stored values to the printed digits. The asserts e1 > 0 and e2 < 1 pass on the intervals.

1.5 Floats, midpoints, vacuous asserts. No `mid()` or `float()` enters a bound. All asserts compare Arb balls; Arb comparisons return True only when certain. The only assert that can pass without content is `all(v.contains(0))` in the exact test, see 0.3. `lv` in `run` is dead code (flag only). The checkpoint stores balls as decimal strings; Arb prints and parses with outward rounding, so a resume stays rigorous.

1.6 Certificates versus code. GAP (procedural).
- cert.py has modification time 21:50:28. All ten JSON files are from 21:44 to 21:45. The logs in proof/logs are from 21:51 and contain only "done …" lines: that run skipped every certificate. No rerun process was active during my review. So no file shows that the present cert.py produced the stored certificates.
- I reran four certificates from scratch with the present cert.py in a temporary folder: (1/100, −98/100), (1/100, −979/1000), (1/10, −79/100), (1/10, −789/1000). Each output is identical to the stored JSON in every field except `seconds`. These four are the two sign changes of Theorem 1A.
- Not reproduced by me: the four outer-bracket certificates and the two exact tests.
- All eight stored sign certificates have a determinant ball that excludes 0, and the stored `sign` agrees with the ball. The thinnest margin is (1/100, −98/100): Dhat/scale = −0.005 ± 6.1e−4.

1.7 Small gaps of Task 1, in one list: F(0, v0) = 0 not asserted (closed); endpoint x = x0; H > 0 on the box not asserted; d1, d2 on the σ-interval not asserted; analytic dependence on σ needs a citation; correctness of python-flint 0.9.0 is assumed; no second certified implementation.

1.8 Extra result from the stored data. H(t_e) − 1/k = −7.608 (k² = 1/100) and −0.148 (k² = 1/10), and Lemma K (b) preserves the sign of lim (H − 1/k) t^{−κ}. Since H − 1/k = −c(1 + κ) t^κ/λ0 + …, this certifies c > 0 (background fact B2) at both k. THEOREM.md lists B2 as numerical.

## 2 Task 2: is the certified system the right system?

2.1 Derivation. I started from the printed nonlinear system SZ (2.18)–(2.21) with Ψ = rφ + k log(−u) r, and SZ (2.15) for ∂_u, ∂_v. I inserted r = e^{−s} R(z) + ε e^{σs} ρ(z), Ψ = e^{−s} RΦ + ε e^{σs} w, m = e^{−s} M + ε e^{σs} n, and took orders ε⁰ and ε¹ with sympy.

2.2 Result (exact, symbolic; constraint_cert.py, check 1).
- Order ε⁰: the two mass equations give M algebraically, and 2M/(R − 2M) equals `g_of`. The r-wave and Ψ-wave equations give R'' and Φ''. With ρ_b = zR'/R and H = RΦ'/R', the derivatives θρ_b, θH, θΦ equal the first three components of `fields.bulk`.
- Order ε¹: the linearized r-wave, Ψ-wave, and z-mass equations equal the five mode components of `fields.bulk`. The differences cancel to 0 as rational functions. A first test on six random rational points also gave exact zeros.
- `fields.center` equals `fields.bulk` under `to_bulk`: x dU/dx = −(x/(1 − x)) bulk(U), exact (check 5).

2.3 Background. The center series has no free parameter after scaling and the choice Φ(center) = 0. Lemma K shows that the certified background reaches ρ → 0⁻ with H → 1/k. I derived SZ (5.42)–(5.43) from fields.bulk and from the u-mass constraint at t = 0: m0 = −[k² a0 (2 + k² + σ) + 2k(σ + 1) A0]/(2(1 + k²)(σ − k²)), then (1 + σ) a1 = −λ0 (σ + 1)/(σ − k²)·[k²(2 + k² + σ) a0 + 2k(1 + k²) A0] and (q + σ) A1 + k a1 = k² λ0 A0. These are the printed d1, d2, d3 of SZ (5.9)–(5.11). So the certified system and SZ Section 5 describe the same operator at the cone, with the same sign of k.

2.4 Printed typing errors. SZ (2.23), (2.27), and (5.3) print the k ∂r_p term with the opposite sign to (2.19), (2.31), and (5.8). I use (2.19). I did not recheck the claimed error in printed (5.4).

Verdict: RIGOROUS, given sympy.

## 3 Task 3: the u-mass constraint

3.1 Claim. Every center-regular solution of the certified 5-dimensional mode system satisfies the linearized u-mass equation SZ (2.20). So the certified mode is a solution of the full linearized system.

3.2 Proof.
- Nonlinear identity. Write E3 = ∂_u m − A3, E4 = ∂_v m − A4 with A3 = ½ r(r − 2m)(∂_uφ)²/∂_u r and A4 = ½ r(r − 2m)(∂_vφ)²/∂_v r. If the two wave equations and E4 = 0 hold, then ∂_v E3 = −(r (∂_vφ)²/∂_v r)·E3.
- Linearized form for a mode. Let C be the linearized E3 with θn eliminated by the z-mass equation. In the variables of fields.bulk, with P = k + qρH, w1 = 1 − qρ, ω = 1/(1 + g):
 C = σ m + q θm + (r(1 − gω/2) − m) P²/w1 + ω P [(σ + 1 − qρ)(W − Φr) + q(θW − Φ θr − ρH r)]/w1 + ω P² (σ r + q θr)/(2 w1²).
 C equals the ε¹ term of (2.20) exactly (check 2).
- Propagation. θC = −ρH²·C along every solution of fields.bulk. Exact symbolic identity (check 3). No assumption on the background beyond the bulk equations.
- Initial condition at the center. In the center variables (x, rt, η, Φ, Y) of fields.center, C = x·N/D with D(x = 0) = 2q² rt² (check 4). For a center-regular solution, Lemma C gives bounded analytic (rt, η, Φ, Y) on |x| ≤ 1/32 with rt(0) = 1. So C(x) → 0 as x → 0. In fact lim C/x = −k(Φ(Y0 rt + Y1) − Y2 rt − Y3)/rt, which is 0 for both columns, so C = O(x²).
- Conclusion. ρH² = −rt η² x is bounded near the center and continuous on (0, 1). So C(t) = C(t1) exp(−∫ ρH² d log t) for all t, t1 in (0, 1). Let t1 → 1: C ≡ 0.

3.3 Can a solution of the three certified equations violate the constraint? Yes, but only a solution that is not center-regular. The 5-dimensional space contains one solution with m(center) ≠ 0 (eigenvalue −2 of J for m/x²); there C → σ m(center) ≠ 0. The two certified columns exclude it.

3.4 File. proof/constraint_cert.py, run with `../verify/.venv/bin/python constraint_cert.py` (sympy, about 11 s, six checks, all pass). It uses exact computer algebra, not balls, because the statement is an identity.

Verdict: GAP in THEOREM.md 5.4 and A.7; closed here. A second person should rerun the file.

## 4 Task 4: Proposition A and the Lean file

4.1 Lean inputs. Printed SZ (5.44): a1 = −(k²σ + k²(2 + k²)) λ0/(σ − k²)·a0 − 2kλ0(1 + k²)/(σ − k²)·A0. Printed (5.45): A1 = λ0(k²A0 + k³a0)/((σ − k²)(q_k + σ))·(σ + (2 + k²)). The definitions `a1` and `A1` in Coeff.lean are these formulas with q_k = 1 − k². Match.

4.2 Lean statements. `a1_at_neg_one`, `A1_at_neg_one`, `translation_not_multiple_of_out`, `out_not_multiple_of_translation`, `first_order_outgoing_iff` state what THEOREM.md 7 says. Hypotheses are k ≠ 0 and λ0 ≠ 0 (and A0 ≠ 0 where needed); none is vacuous. The file has no `sorry`, `axiom`, or `native_decide`. The .olean is newer than the source. I did not rerun `lake build`.

4.3 Hand argument. I checked each step.
- Transfer from the model operator to the true operator. (5.44)–(5.45) are printed for 𝓛_p. They hold for the outgoing solutions of the true 𝓛 because N_i and h_i vanish at z = 0 (SZ (5.12)–(5.13)), the outgoing solutions are C² with bounds uniform in σ (SZ (5.89)–(5.90)), and they are holomorphic in σ. THEOREM.md should say this in one sentence. My derivation 2.3 confirms the relations from the equations.
- At σ = −1 the relation (1 + σ) a1 = … reads 0 = 0. The continued outgoing plane has a1 = k²λ0 a0 + 2kλ0 A0. T = (0, r̊) has (a0, A0, a1, A1) = (0, 1, 0, −λ0). So T is not in the outgoing plane. Correct.
- S has a term c t^{1+κ} in the Ψ-component with c ≠ 0 (SZ Proposition 2.1 (2)). Outgoing solutions and T are C². So aT + bS outgoing forces b = 0, then a = 0. Correct.
- The Dirichlet space at σ = −1 is span{T, S}: the space of solutions of the reduced system with (f, g)(−1) = 0 has dimension 2 (SZ Definition 5.27), and T, S are two independent members. This needs no certificate.
- Sign formula. I recomputed the 4×4 determinant. The t⁰ part vanishes identically (I verified the cancellation: λ0²κ[(k² + 1) − (k² + 1)] = 0). The t^κ part comes from one entry and equals −2κ(1 + κ) k λ0 c t^κ. Agrees with THEOREM.md. Abel's formula keeps the sign on (−1, 0); Tr L is integrable at z = −1.
- Why T still has rate e^{−s} although W(−1, −1) ≠ 0. For a forcing with F1(0) ≠ 0 the first-order relation gives a1 = (…)/(1 + σ): the resolvent has a pole at σ = −1 because the ingoing exponent e1 equals 1 there, with residue proportional to T. This pole does not come from W. THEOREM.md should state this, because it is the first objection an expert will raise. I derived it by hand only.

Verdict: RIGOROUS as a conditional statement (on SZ Proposition 5.26 and Proposition 2.1 (2)). The first row of the status table is fair if the transfer sentence is added.

## 5 Task 5: Theorem 2, membership in the classes

5.1 Hypotheses, quoted.
- SZ Theorem 3.2: "For k≠0 sufficiently small, any α∈(p_k, 3/2), and β∈(α+1/4, 2), let (r_p, φ_p, m_p) be the solution to the spherically symmetric Einstein-scalar field equations linearized around the k-self-similar naked singularity interior with the initial data (r_p, φ_p)|_{Σ_{−1}^{(in)}} = (r_p^0, φ_p^0) ∈ C_N^β × C_N^α for N≥5. Then there exist constants c_∞ … such that for any α′∈(p_k, α) … Σ_{0≤i+j≤1} |∂_u^i ∂_v^j r_p| ≤ C(…)(−u)^{α′q_k − i − q_k j}" (3.6), and the same with φ_p − c_∞ and exponent α′q_k − 1 − i − q_k j (3.5).
- Z Theorem 2.17: the same with "(r_p, Ψ_p)|_{Σ_{−1}^{(in)}} = (r_p^0, Ψ_p^0) ∈ C_N^β × C_N^α" and bounds (2.44) for Ψ_p − c_∞ r_k and (2.45) for r_p, both with (−u)^{α′q_k − i − q_k j}.
- SZ Theorem 3.1: "Fix k² to be a sufficiently small non-zero number. Let δ0∈(0,1) be any value such that φ_k|_{Σ} ∈ C_N^{p_k,δ0}. Then for any δ∈(0, δ0], β∈(p_k+1/4, 2), and N≥5 … initial data … ∈ C_N^β × C_N^{p_k,δ}. According to Lemma 2.4, we further assume that φ_p^0 = c0 φ̊ + φ1, with φ1 ∈ C̄_N^{p_k+δ′} for any δ′∈(0, min{β−1/4−p_k, δ})." Bounds (3.1)–(3.3) with r_p − c0 r_k and exponent α′q_k.
- Class (SZ Definition 2.2): "C_N^{α,δ}(I) := { f : I → R | f ∈ C_z^N(I∖{0}) ∩ C_z^1(I), |z|^{j−α} d^j f/dz^j ∈ C_z^{0,δ}, 2 ≤ j ≤ N }", I = [−1, 0], α ∈ (1, 2); C_N^α means δ = 0.
- Boundary conditions (SZ (6.2), Z Definition 2.5 (5)): r_p = Ψ_p = m_p = 0 on the center.
- No support condition, no smallness (linear theorems), no condition on r_p^0 at the cone, no further gauge normalization.
- Z Theorem 3.1: "For k≠0 sufficiently small, let (r, φ, m) be the solution … with the initial data (r, φ)|_{Σ_{−1}} = (r_k, φ_k + φ_p^0), where φ_p^0 ∈ C̄_N^{p_k,δ} for N≥6 and 0<δ≤δ0. … there exists ε0 sufficiently small depending on k, such that for any ‖φ_p^0‖ ≤ ε0 … |∂_u^i ∂_v^j (r − (1+c0) r_k)| ≲_k ‖φ_p^0‖ (−u)^{α q_k − i − q_k j}" (3.3), α ∈ (p_k, min{p_k+δ, 3/2}). Gauge: "Γ = {(−v) = (−u)^{q_k}}" and "r(−1, ·) = r_k(−1, ·)".

5.2 Note on the two forms. SZ Theorem 3.2 is printed with φ_p^0 ∈ C_N^α. The proof in SZ Section 7 uses "(r_p, Ψ_p)|_Σ = (r_p^0, Ψ_p^0) ∈ C_N^{β̃} × C_N^β". These classes differ: φ_p^0 = (Ψ_p^0 − φ̊ r_p^0)/r̊ has a term −c r_p^0(0) t^{1+κ}. Z Theorem 2.17 states the Ψ-form. THEOREM.md handles both forms; this is correct and needed.

5.3 Regularity lemma L4. GAP in THEOREM.md (it says the double series is "taken from the analytic theory of a node"). Proof supplied here.
- Background. (ρ, h = H − 1/k) is a node with linear part [[1, 0], [(1 + k²)/k³, κ]], eigenvalues 1 and κ, in the Poincaré domain. The only possible resonance is 1 = nκ. It occurs at both certified values: κ = 1/99 and κ = 1/9. The resonant normal form is ξ' = ξ + a ηⁿ, η' = κη, and it has an analytic invariant curve tangent to the η-axis only if a = 0. The line ρ = 0 is such a curve. So a = 0 and the node is analytically linearizable (Poincaré–Dulac). Hence ρ, H, Φ are analytic in (ξ, η) = (c1 t, c2 t^κ) near the cone. THEOREM.md should mention the resonance; it does no harm.
- Mode system. θy = A(ξ, η) y, A analytic, A0 = A(0, 0) diagonalizable with eigenvalues 0, 0, 0, e1, e2. The three columns e_r, e_W, e_m span ker A0, and A(0, η) annihilates them for every η (at ρ = 0 the columns of r, W, m in fields.bulk vanish). Seek Y = Y0 + Z, Y0 = [e_r e_W e_m], Z = Σ_{a≥1, b≥0} Z_ab ξ^a η^b. Then (D − A0) Z = B Y0 + B Z with D = ξ∂_ξ + κη∂_η and B = A − A0. B Y0 = (A(ξ, η) − A(0, η)) Y0 has a ≥ 1. On coefficients with a ≥ 1, (a + bκ − A0)⁻¹ is bounded by C/min(1, 1 − e2), because a + bκ ≥ 1 > e2. In the weighted ℓ¹ norm Σ|Z_ab| r1^a r2^b (a Banach algebra), ‖B‖ → 0 as (r1, r2) → 0. So Z = (1 − TB)⁻¹ T B Y0 converges on a small polydisc. This is the written majorant argument.
- Outgoing space = kernel of the amplitudes. The space 𝒪 = {Y c} has dimension 3 and θr, ω = O(t) on it, so α1 = α2 = 0 on 𝒪. The amplitude map from the 5-dimensional solution space to R² is onto: Lemma K gives |α_i t_e^{e_i} − E_i(t_e)| ≤ 1e−5·(size of the data at t_e), and data with E = (1, 0) and (0, 1) exist. So the kernel has dimension 3 and equals 𝒪. The certified mode has α = 0, so it lies in 𝒪.
- Rows. The t⁰ row is constant (Z has a ≥ 1). The t¹ rows of ρ and w are constant: the forcing at order t¹ is −λ0 t·J0 for θr and (k²λ0 W0 − k a1) t for θW, both free of S. The t¹ row of n depends on S (n has threshold regularity; the theorems put no condition on m_p^0).
- Norms. For f = f0 + f1 t + t² F(t, S), F analytic: t∂_t preserves analyticity in (t, S), so |z|^{j−α} ∂_z^j f = t^{2−α} G_j(t, t^κ) with G_j analytic, for 2 ≤ j ≤ N. This is continuous on [0, t0], zero at t = 0, and Hölder with exponent min(2 − α, κ). Away from the cone and at the center the mode is analytic. So ρ, w ∈ C_N^{α,δ}([−1, 0]) for every α < 2, every N, and small δ.
- At σ* the exponents e1/κ and e2/κ are not integers (they lie in (96.9, 97), (97.9, 98) and (6.89, 6.9), (7.89, 7.9)), so no ingoing solution is analytic in S.

5.4 Z Theorem 2.17 (Ψ-form), mode itself. Data (ρ, w) ∈ C_N^β × C_N^α by 5.3. Center conditions hold: ρ, w = O(1 + z), n = O((1 + z)³). The mode solves all four equations (section 3). It is C¹ on the closed interior, so it is the solution of the characteristic problem. Then r_p = (−u)^{−σ*} ρ(z) with −σ* < 1 < α′q_k violates (2.45) unless ρ ≡ 0, and then (2.44) forces w ≡ 0. Correct for the two certified k.

5.5 SZ Theorem 3.1, mode itself. φ_p^0 = (w − φ̊ρ)/r̊ = const + t(a + bS) + t² F: threshold class with c0 = −ρ0, same Hölder structure as φ̊. φ1 has no t^{1+κ} term. The argument of THEOREM.md 6.2 is correct.

5.6 SZ Theorem 3.2 (φ-form), mode + G[b], b = βv(1 + v), β = ρ0/(1 + κ). I rechecked each claim.
- G[b] is an exact solution: (2.18)–(2.21) written for (r, φ, m) are covariant under u → f(u), v → g(v), and δΨ = r_k δφ + φ̊ δr. Only a, a', b, b' enter. The field a(u) = b(−(−u)^q)(−u)^{k²}/q makes the vector field tangent to the center, so r_p = 0 on the center. b(−1) = 0.
- The gauge part is admissible: b r̊_z = t·const + t² F, and b φ̊_z = t(a' + b'S) + t² F. The coefficient of t^{1+κ} in φ_p^0 is c(−ρ0 + β(1 + κ)) = 0. There is no t^{1+2κ} term because the t¹ row of φ̊ is linear in S. So the data are in C_N^β × C_N^α for all α, β < 2.
- Evolution: a(u) = −(β/q)(−u)(1 − (−u)^q), b(v)(−u)^{k²} = βz(−u)(1 + z(−u)^q). So r_p = (−u)^{−σ*} ρ(z) + O(−u). Bound (3.6) with α′q_k > 1 forces ρ ≡ 0, then β = 0, then (3.5) forces w ≡ 0.
- Correct.

5.7 Z Theorem 3.1 and Z Theorem 1.3. Conditional. Three points.
- Construction U = mode − ρ0 S + G[b], b = −(ρ − ρ0 r̊)/r̊_z: r_p^0(U) = 0, b(−1) = b(0) = 0, b = t·const + t² F, φ_p^0(U) = t⁰ + t(a + bS) + t² F ∈ C_N^{p_k,δ}([−1, 0]). S has φ_p = 0; it is the coordinate scaling (r, m) → (ar, am). Both gauge conditions of Z hold for U. Correct.
- Extension to v > 0. Z Definition 2.11 as printed demands |z|^{j−α} d^j f/dz^j ∈ C^{0,δ}([−1, 1]) across z = 0. For f = c|z|^α on both sides, j = 2 needs equal coefficients and j = 3 needs opposite ones. Read literally, the class then excludes the background φ_k. The intended reading must be one-sided. Under that reading the extension exists (for example c0 φ̊ χ plus an affine extension of φ1 times a cutoff). THEOREM.md 6.5 says only "extend it inside the class". State the reading.
- Assumption D. It says: at each fixed interior point, the nonlinear solution with data φ_k + ε φ_p^0 is differentiable in ε at 0, with derivative the linearized solution. Z Theorem 3.1 as stated does not imply D. It gives |r_ε − (1 + εc0) r_k| ≤ C ε (−u)^{αq}, which bounds the difference quotient but does not give its limit. D is a statement about compact regions {u ≤ u1 < 0}, so it belongs to local well-posedness; Z Remark 2.12 claims that theory for this class "We omit the proof". Z's own proof (Corollary 4.14: solution = linear solution + quadratic remainder) presupposes D. A route without D: the difference quotients are bounded in C¹ by (3.2)–(3.4); take a weak-* limit; it solves the linearized system in integral form; uniqueness gives the linearized solution. This needs uniqueness in the Lipschitz class at a regular center. Not written.

Verdict: 5.4–5.6 correct for the certified k once 5.3 is in the text. 5.7 is a conditional statement and must stay labeled as such.

## 6 Task 6: the logical form

6.1 Proved without condition (given section 3, 5.3, and the certificates): at k² = 1/100 and k² = 1/10 a mode exists with data in the classes, and the bounds of SZ 3.1, SZ 3.2, and Z 2.17 fail at these two k.

6.2 This does not contradict the theorems as stated. They say "k sufficiently small". Neither paper gives an explicit k₀. I searched SZ for a numeric threshold and found none; the only explicit number is η ≤ 1/10 in Lemma 5.35, and the proof needs O(k) ≤ η/2 with an unspecified constant. So k = 0.1 may lie outside the admitted range. The certified result shows only k₀ < 0.1.

6.3 Proved conditionally, for every sufficiently small k: assume SZ Proposition 5.26 and estimate (5.110), and c ≠ 0 (SZ Proposition 2.1 (2)). Then Lemma 5.35 gives exactly one zero of W(·, −1) in the box, Proposition A gives W(−1, −1) ≠ 0, so the zero is a real σ* ≠ −1 with −1 − η ≤ σ* ≤ −η. The step of Proposition 5.38 is false, the factorization (5.119) is false, and the contour argument of Proposition 6.4 misses a pole.
- Sharpening that THEOREM.md does not use: the sign is not needed to contradict the stated rates. A resonance with −σ* ≤ 1 + η already violates (3.6) for α′q_k > 1 + η (α′ up to 3/2). The sign c > 0 is needed only for growth relative to the background (σ* > −1). This removes B2 and the sign computation from the "theorem as stated fails" claim; it still needs a regularity statement for the mode at σ* < −1 (e1 > 1), which I did not write.
- So the correct conditional sentence is: SZ Theorems 3.1 and 3.2 are inconsistent with SZ's own Proposition 5.26, (5.110), and Proposition 2.1 (2). Either an estimate of SZ Section 5 is false, or the theorems are false for all small k. In both cases the proof is not valid.

6.4 Numerical only: σ* + 1 ≈ 2k² for k² from 0.0003 to 0.33.

6.5 Places in THEOREM.md that overstate.
- 1.1 "The linearization … has a real mode" has no restriction on k.
- Status table, row "Theorem 2 … Proved from Theorem 1 plus the regularity lemma L4": at the time of writing, the u-mass equation and L4 were not proved.
- Section 8, "the claimed open set … does not exist in the stated form": holds under D and only for k with a mode.
- ADVERSARY.md 0.1 "(d) the theorems fail as stated": too strong for the same reason.
- Fair summary for the authors: "the proof has an error at Proposition 5.38; the conclusion fails at k² = 1/100 and 1/10; it fails for all small k if your estimates (5.88) and (5.110) are correct."

## 7 Task 7: alternative explanations

7.1 Different class reading. I tested: weights for all 2 ≤ j ≤ N (5.3); Hölder exponent δ (the mode has the same structure as φ̊, and δ may be chosen small); center compatibility (analytic, ρ = w = n = 0); φ-form versus Ψ-form (5.2, 5.6); threshold decomposition (5.5); condition on r_p^0 (none in the linear theorems; r_p^0 = 0 in Z, handled by 5.7). None excludes the mode.

7.2 Meaning of σ and of the rate. SZ (2.14): s = −log(−u). SZ Section 6.3: r̂_p(σ, z) = ∫ e^{−σs} r_p ds. A mode is (−u)^{−σ} ρ(z). The background is (−u)¹. The theorems demand (−u)^{α′q_k} with α′q_k > 1. The mode has exponent 0.98, resp. 0.79. SZ Theorem 4.1 (rate q_k − k^{1/8}) is not contradicted. No mismatch.

7.3 Gauge. The coordinate freedom that keeps the center is one function b(v). Its mode members are G_σ with ρ_G = ν̊ + q t^{e1} r̊', which has a nonzero r_in amplitude. At σ* the exponent e1 is in (0, 1), so G_σ* is not C¹. The translation T and the coordinate scaling S are at σ = −1. The k-derivative of the family has a log(−z)(−z)^{p_k} term and is outside the class. The mode is none of these.

7.4 Frobenius resonance at σ = −1. See 4.3: it explains the translation pole without a zero of W. It does not affect σ*.

7.5 Erratum, v2, duplicate work. arXiv abstract pages on 2026-12-27: both papers show v1 only (submitted 15 May 2026); requests for v2 return 404. One web search and two arXiv API listings: no erratum, no comment, no paper that reports this mode or disputes SZ. Related later papers treat other regimes: Li arXiv:2508.07655 (interior instability strictly below the threshold), Li–Li arXiv:2609.15107 (non-spherical interior perturbations, large at the threshold), An–Wu arXiv:2609.04723 (non-spherical instability). The search was short; it is not a full literature review.

7.6 Remaining ways the result can still be wrong: a defect in python-flint or sympy; an error that my review shares with the author (I rederived the system, the constraint, the cone constants, and the determinant independently, but I read the same papers); an error in my L4 proof; a hypothesis of the theorems that both the author and I misread.

## 8 Minimal defensible statement

For Christodoulou's k-self-similar interior at k² = 1/100 and k² = 1/10, the spherically symmetric Einstein–scalar field system, linearized in the variables and gauge of Singh–Zheng arXiv:2605.16095v1, has a nonzero mode e^{σ* s}(ρ, w, n)(z) with σ* in (−0.98, −0.979), resp. (−0.79, −0.789), that is analytic at the center, solves all four linearized equations, and is C¹ up to the past light cone with no ingoing part (computer-assisted: Arb ball arithmetic, exact computer algebra, and lemmas proved by hand); by a hand-proved regularity lemma its data lie in the classes C_N^β × C_N^α of Z Theorem 2.17, so the decay bounds of SZ Theorems 3.1, 3.2 and Z Theorem 2.17 do not hold at these two values of k.
Independently of any computation, the step "(0, r̊) is a multiple of Ψ_out at σ = −1" in the proof of SZ Proposition 5.38 contradicts SZ's own first-order relations (5.42)–(5.45), and together with SZ Proposition 5.26, estimate (5.110), and Proposition 2.1 (2) it follows that for every sufficiently small k the single zero of W(·, −1) in the box is a real σ* ≠ −1, so the proofs of SZ Theorems 3.1–3.2 and of Z Theorems 3.1 and 1.3 are not valid as written.
Whether the theorems themselves fail for all sufficiently small k is not proved without condition: it follows if those estimates of SZ are correct, float computations for k² from 0.0003 to 0.33 give σ* ≈ −1 + 2k², and the consequence for Z's nonlinear theorem also needs differentiable dependence of the solution on the data.

## 9 What to fix before the result goes to the authors

9.1 Run all ten certificates again from an empty certs/ folder with the final cert.py, keep the logs, and write a hash of cert.py and fields.py into each JSON.
9.2 Move section 3 (u-mass proof) and constraint_cert.py into THEOREM.md; change 5.4, A.6, A.7, and the status table.
9.3 Write L4 as a lemma with the proof of 5.3 (node linearization with the resonance κ = 1/n, majorant argument, kernel-dimension argument). Have a second person check it.
9.4 Rewrite 1.1, the status table, Theorem 2, and section 8 in the form of section 8 above: two k values without condition; all small k conditional; no explicit k₀ in the papers.
9.5 Replace "certifies L1 at σ = −1" (5.3, A.1.6) by the hand argument of 4.3; keep the exact test as a test.
9.6 Add the transfer sentence for (5.44)–(5.45) from 𝓛_p to 𝓛, and the explanation of the pole at σ = −1 (4.3).
9.7 State assumption D as a named hypothesis of the nonlinear claim, say that Z's statement does not imply it, and state the one-sided reading of Z Definition 2.11.
9.8 Close the small gaps of 1.7 in the text or in the code: assert F(0, v0) = 0, assert H > 0, assert d1, d2 > 0 on the σ-interval, treat x = x0, cite analytic dependence on σ.
9.9 Add the certified sign c > 0 at the two k (1.8).
9.10 Optional but valuable: a certificate at a smaller k (for example k² = 1/1000), because the authors will ask whether k = 0.1 is "small".

## 10 Not checked

- The six certificates that I did not rerun (four outer brackets, two exact tests), beyond reading the JSON and recomputing the uniform constants.
- `lake build` of Coeff.lean (not rerun; build products are newer than the source).
- SZ Sections 4, 5.4–5.7 (construction of ingoing and outgoing solutions, estimates (5.88), (5.110)), 5.9, and the proofs in Z Sections 4–5, line by line. Theorem 1B and 6.3 depend on them.
- The claimed typing error in printed SZ (5.4).
- The limits λ0 → 1, kc → 1, a → 1 and the law σ* + 1 = 2k² + O(k⁴).
- Uniqueness and simplicity of the zero in each bracket; absence of other zeros with Re σ > −1.
- NOTES.md, kss.py, scan.py, verify/*.py, and the nonlinear runs: not reviewed in this pass.
- Christodoulou 1993, 1994, 1999 and Singh 2024: not read.
- The weak-* route that would replace assumption D.
- The regularity statement for a resonance with σ* < −1 used in the sharpening of 6.3.
- Correctness of python-flint 0.9.0 (Arb) and sympy 1.14.

# Interval-in-k certificate: design, lemmas, pilot

Date: 2026-12-27. Code: `cert_iv.py` (new; cert.py and fields.py are not changed), `cert_iv_scaling.py` (exact checks, sympy). Outputs: `certs_iv/*.json`, logs in `logs_iv/`.
Labels: [R] rigorous (hand proof below, hypotheses checked by the code in ball arithmetic), [M] measured, [E] estimate.
Status: pilot. No second person has checked the lemmas or the code. The numbers of section 7 are filled from the pilot runs.

## 1 Goal

1. For one k²-interval I = [mid − w, mid + w] and one rational τ, enclose D(σ; k²) for all k² in I, with σ = −1 + τ k².
2. D is the determinant of the ingoing amplitudes of the two center-regular solutions, as in THEOREM.md Appendix A (A.5.4). Here the amplitudes are α_i = lim E_i t^{−e_i} (not multiplied by t_e^{e_i}); the sign is the same.
3. Cover argument. Let τ_lo = 3/2 and τ_hi = 13/5. scan.csv has (σ* + 1)/k² in [2.002, 2.106] for k² = 0.01 … 0.33 [M], so −1 + τ_lo k² < σ* < −1 + τ_hi k². If D < 0 at τ_lo and D > 0 at τ_hi for all k² in I, and D(·; k²) is continuous on [−1 + τ_lo k², −1 + τ_hi k²] for each k² in I (section 5.4), then every k² in I has a zero σ* in that bracket, and A.5.5 gives the mode. A finite set of intervals I that covers [a, b] proves the mode for every k² in [a, b].
4. Limits of τ. Lemma K needs 0 < e1 and e2 < 1 on the bracket: τ_lo > 1, and τ_hi k² < 1 − k², which is k² < 5/18 = 0.2778 for τ_hi = 13/5. For 0.2778 ≤ k² < 0.3125 use τ_hi = 11/5 (the measured ratio is below 2.11). Not piloted.

## 2 Variables

1. Adapted state (exact change of variables; `cert_iv_scaling.py` checks `fcone` = `fields.bulk` as an identity of rational functions [R, given sympy]):
   - rhoh = rho e^{−l}, H; per column r, p1 = (th r) e^{−e1 l}, psi = W − Phi r, p2 = (th W − Phi th r − (th r)/k) e^{−e2 l}, m.
   - Phi does not occur in the equations for (r, th r, psi, th W − Phi th r, m). So the code does not integrate Phi.
   - The field contains the explicit factors T = e^{l}, S1 = e^{e1 l}, S2 = e^{e2 l}, A1 = e^{(1−e1) l}, A2 = e^{(1−e2) l}, B12 = e^{(1−κ) l}.
2. Why. In these variables the linear part at the cone is zero. The ball radii then grow by a factor of about 10⁵ over the whole run [M] (start 5e−38, end 1.5e−9, dominated by the additive step tails), in place of about 10³⁰ in the variables of cert.py. This is what makes a wide parameter set possible.
3. Point mode (w = 0, degree 0) is an independent implementation of the point certificate. It reproduces cert.py: k² = 1/10, σ = −17/20: D_normalized = −0.210 ± 3.5e−4 (cert.py: −0.2102484) [R for the enclosure; same lemmas].

## 3 Taylor models in eps = k² − mid

1. Definition. A Taylor model of degree d and width w is a list (c_0, …, c_d) of balls. It encloses a function f on [−w, w] if for every real eps in [−w, w] there are numbers c_j(eps) in the balls with f(eps) = Σ_j c_j(eps) eps^j. The same definition holds when the c_j are power series in a step variable s with ball coefficients (coefficient by coefficient). Class `E`; `E.WB[n]` is the ball [−wⁿ, wⁿ].
2. Lemma T1 (sum, product) [R]. If A encloses f and B encloses g, then the list with entries Σ_{i+j=n} a_i b_j for n ≤ d, and with Σ_{i+j>d} a_i b_j·[−w^{i+j}, w^{i+j}] added to entry 0, encloses f g. Proof: for fixed eps, f g = Σ_{i+j≤d} a_i(eps) b_j(eps) eps^{i+j} + Σ_{i+j>d} a_i(eps) b_j(eps) eps^{i+j}. Ball arithmetic encloses each product, and |eps^{i+j}| ≤ w^{i+j}. The sum is entrywise. QED.
3. Lemma T2 (inverse) [R]. Let B enclose g and 0 ∉ b_0. Define r_0 = 1/b_0, r_j = −(Σ_{m=1..j} b_m r_{j−m})/b_0 for j ≤ d, and δ = Σ_{i+j>d} b_i r_j·[−w^{i+j}, w^{i+j}]. If 0 ∉ 1 + δ, the list (r_j/(1 + δ)) encloses 1/g. Proof: for fixed eps let r_j(eps) be the exact recursion for the numbers b_j(eps). Then (Σ b_j eps^j)(Σ r_j eps^j) = 1 + δ(eps) with δ(eps) in δ. So 1/g(eps) = Σ r_j(eps) eps^j/(1 + δ(eps)). QED. For series entries, 1/(1 + δ) is the series inverse; flint raises an error if its constant term contains 0.
4. Lemma T3 (exponential, arb entries) [R]. Let B enclose g, c = B − b_0, C = Σ_{j≥1} |b_j| w^j < 1. Then e^{b_0}·(Σ_{n≤K} cⁿ/n! + [−ρ, ρ]), ρ = C^{K+1} e^{C}/(K+1)!, computed with T1, encloses e^{g}. Proof: |c(eps)| ≤ C and the Taylor remainder of exp. QED.
5. Lemma T4 (k = sqrt(k²)) [R]. k = sqrt(mid) Σ_j binom(1/2, j)(eps/mid)^j, |binom(1/2, j)| ≤ 1. The entries j ≤ d are exact; the tail is at most sqrt(mid) x^{d+1}/(1 − x), x = w/mid < 1, and is added to entry 0. 1/k comes from T2.
6. Lemma T5 (exp(a s) for a Taylor model a and the step variable s) [R]. exp(a s) = Σ_n aⁿ sⁿ/n!. Modulo s^{N+1} the sum is finite, and the powers aⁿ come from T1. No tail.
7. Consequence [R]. Every quantity that the code computes from the parameters and the state with +, ×, /, exp is enclosed for every eps in [−w, w]. Evaluation on the interval: Σ_j c_j·[−w^j, w^j] (`E.iv`).

## 4 Center and steps, uniform in eps

1. Lemma C′ (center) [R]. The recursion (n − J) v_n = [F]_n is run in Taylor-model arithmetic (Gaussian elimination without pivoting, T1 and T2). So co[i][n] encloses the exact coefficient v_{i,n}(eps) for every eps. Lemma C of THEOREM.md A.3 is then checked once with the interval values of k, q, σ and of the coefficients: the residual bound and the Lipschitz bound hold for every eps, so the remainder bound `start_error` holds for every eps. The low orders of the residual do not cancel in the interval evaluation; this only makes M larger, and M is multiplied by (x0/x1)^{p+1} = 8^{−41}. The code asserts F(0, v0) ∋ 0; the exact identity F(0, v0) = 0 is in constraint_cert.py (REFEREE.md 1.1). Order p = 40.
2. Lemma P′ (step) [R]. Fix eps. The field is F(u, l; eps), analytic. Let X be the interval value of the state on [−w, w], Π = X ⊕ polydisc(r), Δ = {|s| ≤ s_max} with s_max ≤ 0.4|l| (so the s-disc stays away from the center l = 0). If |F_i| ≤ M_i on Π × (l + Δ) for all parameter values of the interval, and rc = min(s_max, min r_i/M_i), then for every eps the solution through u(l; eps) is analytic for |s| < rc, stays in Π, and |Σ_{n>N} c_{i,n} hⁿ| ≤ r_i θ^{N+1}/(1 − θ), θ = |h|/rc. Proof: Picard iteration on the disc, as in Lemma P; the explicit l-dependence is analytic on l + Δ. QED. The Taylor coefficients c_{i,n}(eps), n ≤ N, are rational expressions in u(l; eps), the parameters, and the exact series of the exponentials (T5), so the Taylor-model recursion encloses them (3.7). The tail is added to entry 0. N = 26, θ ≤ 1/4.
3. The exponentials at the start of each step, exp(a(eps) l), are computed fresh from T3. They do not accumulate error.

## 5 Cone

1. Lemma K with interval constants [R]. The constants of THEOREM.md A.5 (a1 … G5, m11, m12, C_u, the H box, d1, d2) are evaluated with the interval values of k, q, σ, rho(t_e), H(t_e). The proofs of A.5.1–A.5.5 hold for each k² separately, and the interval constants dominate the constants of each k². The code asserts H > 0 on the box and d1, d2 > 0 (the two small gaps of REFEREE.md 1.7).
2. Amplitudes. With Phi(t_e) := 0 (allowed by A.2.3) and Pt = Phi(t_e) − Phi(0) in [−Hbar eps, 0]:
   - α1 ≈ p1 − rhoh A1 J/(1 + σ), α2 ≈ p2 + Pt p1 S1/S2 − rhoh A2 K/(q + σ), J = c_r r − c_m m, K = −k²(psi + Pt r) − J/k.
   - These are E1 t_e^{−e1} and E2 t_e^{−e2} of A.5.2. They are computed as Taylor models. The errors are err_i·t_e^{−e_i} with err_i from A.5.4, as interval constants.
3. Determinant. D_main = α1(a) α2(b) − α1(b) α2(a) as a Taylor model, evaluated on [−w, w]. |D − D_main| ≤ ea(|α2(b)| + eb′) + |α1(a)| eb′ + ea′(|α2(a)| + eb) + |α1(b)| eb. The sign is certified when the ball D_main ± error excludes 0.
4. Continuity in σ for each k² in I. The certificate stores the Lemma K constants on the hull of σ in [−1 + τ_lo k², −1 + τ_hi k²], k² in I (`uniform_sigma_hull`, flag `ok`). With these, A.5.6 gives continuity of D(·; k²) on the bracket.

## 6 What is not rigorous or not done

1. No cover was run. Only single intervals (section 7).
2. python-flint and cert_iv.py are assumed correct. The point mode agrees with cert.py at one point (2.3).
3. The certificates do not store a hash of the code.
4. τ_hi for k² ≥ 0.2778 (1.4) is not piloted.
5. Lemma T2 needs 0 ∉ 1 + δ; the code relies on flint's error or on the later asserts, not on an explicit assert.

## 7 Pilot results

1. Runs [R for each sign; times M]. d = 6, 256 bits, Taylor order 26 in l, θ = 1/4. Times are wall seconds of one process while 8 to 10 processes ran on 10 cores; one process alone needs 501 s for the first row. "D/scale" is the certified range of D divided by a positive scale, recomputed from the stored Taylor models with a fine range evaluation (`E.iv_fine`, added to the code after these runs; the JSON field `sign` is from the run itself and is the rigorous item).

| k² interval | τ | log t_e | sign | D/scale range | steps | seconds |
|---|---|---|---|---|---|---|
| 0.1 ± 0.0005 (0.5 %) | 3/2 | −20 | − | [−0.210, −0.209] | 1197 | 501 |
| 0.1 ± 0.01 (10 %) | 3/2 | −20 | − | [−0.254, −0.116] | 1451 | 680 |
| 0.1 ± 0.01 (10 %) | 13/5 | −20 | + | [0.014, 0.168] | 1221 | 571 |
| 0.01 ± 0.0005 (5 %) | 3/2 | −24 | − | [−0.316, −0.080] | 1571 | 665 |
| 0.01 ± 0.0005 (5 %) | 13/5 | −24 | + | [0.087, 0.109] | 1790 | 753 |
| 0.01 ± 0.001 (10 %) | 13/5 | −24 | + | [0.062, 0.122] | 1870 | 861 |
| 0.01 ± 0.001 (10 %) | 3/2 | −24 | not certified | [−0.495, 0.105] | 1630 | 762 |

   So the mode exists for every k² in [0.09, 0.11] and for every k² in [0.0095, 0.0105] (given section 6). `uniform_sigma_hull.ok` is true in all rows.
2. Failures [M]. 20 % width with d = 6: the truncation radius reaches order 1; stopped. 20 % with d = 9: radius 3e−2 (k² = 0.1) and 3e−3 (k² = 0.01) late in the run; one run stopped at an assert, the others were stopped by me before the end. 33 % (k² = 0.1): Lemma C′ fails.
3. Error sources [M]. At k² = 0.1 and 10 % the error is the accumulated truncation (0.07 of the scale); the margin is thin. At k² = 0.01 the error is the Lemma K term (0.28 at 10 %, 0.12 at 5 %); it falls by e per unit of log t_e, so log t_e = −28 should certify 10 % there [E, not run]. The truncation part at k² = 0.01 is 0.02 at 10 % and below 0.001 at 5 %.
4. Scaling law [M at two k, two widths]. The truncation radius scales as (w/k²)^{d+1}: ratio 115 to 128 between 10 % and 20 % at d = 6 (2⁷ = 128). The coefficients of the Taylor models grow by about 1/k² per degree, because k = sqrt(k²) and 1/k occur in the field. So the admissible w is proportional to k²: a constant relative width, and the number of intervals grows as log(b/a). Recommended setting: relative half-width 5 % with d = 6 (or 10 % with d = 8 to 9, same cost).
5. Step counts grow toward small k [M, point mode]: 1185 (k² = 0.1, to log t_e = −20), about 1600 (0.01, to −24), 5451 (0.001, to −36), 20946 (0.0001, to −46). The cause is not diagnosed. A likely cause is the variable p2, which is a difference of two terms of order 1/k; the rescaled variables of section 8 should remove it [E].
6. Cover estimates [E], relative half-width 5 %, d = 6, two τ per interval, 0.42 s per step:
   - [1/100, 1/10]: 23 intervals, 46 runs, about 700 s each: about 9 CPU-hours (about 1 hour on 10 cores).
   - [1/1000, 3/10]: 57 intervals (11 above 0.1, 23 in [0.01, 0.1], 23 in [0.001, 0.01]). The lowest decade needs about 3500 steps per run and log t_e down to −36. Total about 30 CPU-hours; about 50 if the relative width must be halved in the lowest decade. Above k² = 0.2778 the upper τ must change (1.4).
   - A compiled implementation of the Taylor-model product would cut these numbers by a large factor; the Python overhead dominates.
7. Point-mode by-product [R, same lemmas at w = 0; new code, see 6.2]. Certified signs at small k:
   - k² = 1/1000, log t_e = −36: D/scale = −0.20 ± 4.4e−3 at τ = 3/2 and +0.103 ± 7.5e−4 at τ = 13/5. So σ* is in (−0.9985, −0.9974). 5451 and 5520 steps, 70 s each.
   - k² = 1/10000, log t_e = −46: −0.20 ± 1.9e−3 and +0.103 ± 7.1e−4. So σ* is in (−0.99985, −0.99974). 20946 and 20980 steps, 250 s each.
   - Files: certs_iv/k2_1_1000_w_0_tau_{3_2,13_5}_d0.json, certs_iv/k2_1_10000_w_0_tau_{3_2,13_5}_d0.json. Rerun: `.venv/bin/python cert_iv.py 1/1000 0 3/2 0 -36`.
8. Rerun of an interval: `.venv/bin/python cert_iv.py 1/100 1/2000 3/2 6 -24` (arguments: mid, half-width, τ, degree, log t_e). Skip-if-done; checkpoint every 25 steps. Checks: `.venv/bin/python cert_iv.py test`, `.venv/bin/python cert_iv_scaling.py`.

## 8 Goal B: one certificate for all small k (feasibility)

1. Scaling [R, given sympy]. With h = H/k, Phih = Phi/k, wh = W/k, mh = m/k², the field `fields.bulk` is a rational function of K = k² without a pole at K = 0 (`cert_iv_scaling.py`). At K = 0: th rho = rho − rho², th h = −1 − rho h, th(th r) = −σ th r, th(th wh) = −σ th wh − th r.
2. Fixed σ, k → 0 [R at each point; the limit is M]. Point certificates at σ = −1/2: D_normalized = 0.60352869 ± 6e−9 (k² = 10⁻²), 0.619264 ± 4e−7 (10⁻³), 0.62080 ± 5e−6 (10⁻⁴). The differences scale with k². Extrapolated limit 0.6210, not zero. The cross term is of order 1 as expected: α1(b) α2(a) = −0.0411 × 31.57 = −1.30 at k² = 10⁻³ and −0.01305 × 99.98 = −1.30 at 10⁻⁴; α1(a) α2(b) = −0.305. (Column a is the r-type column, column b the Ψ-type column with W of order 1.) The run at k² = 10⁻⁵ stops at the assert H > 0 on the box (the box 1/k ± B is too wide at log t_e = −30).
3. Fixed τ, k → 0 [R at each point; the limit is M]. D_normalized at τ = 3/2: −0.2102 (k² = 10⁻¹), −0.20 ± 4e−3 (10⁻³); at τ = 13/5: +0.103 ± 7e−4 (10⁻³). See section 7 for 10⁻⁴. The scaled problem has a finite nonzero limit at both τ.
4. Why the rescaled problem at fixed τ is regular at K = 0. J = k² Jh and m = k² mh, so J/(1 + σ) = Jh/τ. K/(q + σ) = (−k³ wh − k Jh)/((τ − 1)k²) has the same order 1/k as ω, so kα2 is regular. The slow factors A1 = t^{τκ} and A2 = t^{(τ−1)κ} are analytic in K at fixed t. At K = 0 the amplitude is p1 − rhoh Jh/τ: the term that the layer t ~ e^{−1/k²} produces for K > 0 is exactly the subtracted outgoing term. So the limit K → 0 of the true amplitudes is the K = 0 value of the functional, if the error bound of Lemma K is uniform in k.
5. The missing lemma (precise statement). Lemma K_u: fix τ in (1, 13/5] and t_e. In the rescaled variables there are constants C, p, independent of k in (0, k1], such that |α_i − E_i(t_e) t_e^{−e_i}| ≤ C t_e (1 + |log t_e|)^p × (size of the data at t_e). Proof plan: replace the box bound |H − 1/k| ≤ B by 0 < H(t) ≤ min(1/k, H(t_e) + (k/q) log(t_e/t)(1 + o(1))), which follows from th H = κ(H − 1/k) + rho H(H² + 2kH − 1) and |rho| ≤ eps t/t_e; replace every supremum over the box by the weighted integral ∫ (t/t_e) P(h(t)) dt/t with a polynomial P, which is finite and independent of k; check that every factor 1/(1 − e1) = q/(τk²) and 1/(1 − e2) meets a factor k² (b1 contains m = k² mh). I did not prove it.
6. With Lemma K_u, the remaining work is computational: (a) port `fcone` to the rescaled variables (the exact check exists), (b) Taylor models with base K = 0 on [0, K1] (k does not occur, so T4 is not needed and the radius of convergence is not limited by K = 0), (c) one run at τ = 3/2 and one at τ = 13/5. Then every k² in (0, K1] has σ* in (−1 + 1.5k², −1 + 2.6k²), without any input from Singh–Zheng. Together with a cover of [K1, 0.27] this is the unconditional theorem. I did not build (a)–(c). Estimate: (a), (b) are about 150 lines; the hand lemma is the main risk.
7. A second route (fixed σ_+ with the sign at σ = −1) is weaker: D has poles at σ = −q and σ = −1 (the factors 1/(q + σ), 1/(1 + σ) in E2, E1), and Lemma K needs e2 < 1, so a continuous mode function on [−1, σ_+] needs a separate treatment of [−1, −q]. The fixed-τ route avoids this.

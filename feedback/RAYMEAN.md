# The inequality (G) between the amplitude derivative of the blueshift and the exponential mean on the ray (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts and logs: `raymean/`.
Labels: PROVED (all steps are here or in a cited section), EXACT (rational arithmetic by computer), NUMERICAL (double precision, not certified), REFUTED (numerically, two grids), OPEN.

Notation as in ORDER2.md. V is the label of the ray, y the label of the cone, K = K(V,V) at arrival, κ = s∂_sK for the data s·h, a = (2m/r)/(1−2m/r), λ = e^{−K(y,V)}, ζ = −rφ_y/ν on the ray, A(r) = ∫₀^rζ²dr′/r′ on the ray. K₂(h) is the s² coefficient of K. P₀(u) = ∫_u^V(h − mean of h on [u,V])²dv and S(h) = (2V)^{-1}∫₀^VP₀²(V−u)^{−2}du.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **(G) for all data is neither proved nor refuted.** (G) is κ ≥ 2∫₀^VAe^Adr / ∫₀^Ve^Adr. No violation was found. | OPEN |
| 1.2 | **Exact form of (G).** The right side equals 2K + 2T, with T = V^{−1}∫₀^Vλ[(1+a)log(1+a) − a]dr ≥ 0 on the ray. So (G) is ½κ ≥ K + T (Section 2). | PROVED, checked with two codes |
| 1.3 | **Theorem 1 (fourth order, all data).** The s⁴ coefficient of ½κ − K − T is at least **(13/20)·K₂(h)²**. A hand proof gives 61/120 (Section 3). | PROVED; 13/20 uses the EXACT certificate of W4_PROOF.md Theorem B |
| 1.4 | Its sharp constant is about 0.899. The infimum is approached by data concentrated at the last ray. The value 0.96 of ORDER2.md 7.4 was not the infimum. | NUMERICAL |
| 1.5 | **Theorem 2 (small slope, all orders).** There is a universal q₁ > 0 such that V·sup abs(h′) ≤ q₁ implies ½κ ≥ e^K − 1 + T. This contains (G) with the gain ½K². It also contains the inequality κ ≥ 2(e^K−1) (Section 4). | PROVED, if ALLORDER.md Section 5 is correct (no second reader). q₁ is not computed |
| 1.6 | Adversarial search: 161 completed searches for (G), 7 families of data, 0.3 to 0.999 of threshold. Smallest value of (½κ−K−T)/(K(K+T)): **0.9297**, at 0.3 of threshold, K = 0.0055. It is a weak-field value. On rays with K > 0.3·max K the smallest values increase with the amplitude: 0.975, 1.07, 1.20, 1.24. | NUMERICAL |
| 1.7 | Rays outside a core at 1−s/s* down to 10⁻⁷: κ > 0, and it grows. No sign change. | NUMERICAL |
| 1.8 | Three stronger statements that would give (G) by comparison along the ray are false (Section 6). | REFUTED |
| 1.9 | **Exact two-part identity** for ½κ − K − T (Section 5). It isolates the missing estimate. | PROVED, checked |
| 1.10 | Candidate that is stronger than (G): ½κ ≥ e^K − 1 + T for all data. Smallest stable margin 0.428, against 0.399 in the weak-field limit. | NUMERICAL, OPEN |

1.11 **Plain meaning.** When all waves are made stronger by the same factor, the blueshift of a ray should grow at least as fast as if the energy that crosses the ray only grew by that factor. This is now a theorem at the first nonlinear order for every wave, and for slowly varying waves at all orders. For strong waves it is still open. The three theorems that depend on monotonicity for all data remain conditional.

## 2. Exact form of (G)

2.1 **Lemma 1 [PROVED].** Let k(r) = K(V,V) − K(y,V) on the ray, where r = r(y,V). Then
 (2.1) A = k + log(1+a), and
 (2.2) ∫₀^VAe^Adr / ∫₀^Ve^Adr = K + T, T = V^{−1}∫₀^Vλψ(a)dr, ψ(a) = (1+a)log(1+a) − a.

*Proof.* On the ray, k = ∫₀^ra dr′/r′, because K_y = aν/r. Put N = 1−2m/r = 1/(1+a) and M = 2m = (1−N)r. The constraint M_r = Nζ² gives 1−N−rN_r = Nζ², so ζ²/r = a/r − (log N)_r. Integrate from the center, where a = 0. This is (2.1).
- So e^A = (1+a)e^k = (re^k)_r, and ∫₀^Ve^A = Ve^K.
- ∫Ae^A = ∫k(re^k)_r + ∫(1+a)log(1+a)e^k = VKe^K − ∫ae^k + ∫(1+a)log(1+a)e^k. Divide by Ve^K, and use e^{k−K} = λ. ∎

2.2 T is the relative entropy of the probability density e^A/∫e^A with respect to dr/V. By 2.1, 0 ≤ T ≤ sup log(1+a). So **(G): κ ≥ 2K + 2T.** It is a stronger statement than κ ≥ 2K, and the surplus 2T is explicit.

2.3 **Check** (`chk1.py`) [NUMERICAL]. Four data, 0.3 to 0.99 of threshold, 401 and 801 rays. The left side of (2.2) from the reference code (`refcode/ref.py`, ray integral as in `order2/ray2.py`) and K + T from the new code (`core.py`) agree, and the difference decreases under refinement. Example ("two-scale core", 0.9, 801 rays): 0.63395 and 0.63359.

2.4 `core.py` computes K, κ (tangent linear equations), and T for all rays in one run. This is the tool for the search.

## 3. Fourth order: Theorem 1

3.1 **Statement [PROVED].** Let V = 1 and h ∈ C¹([0,1]). Let 𝒜₄ be the s⁴ coefficient of ½κ − K − T. Then

 (3.1) 𝒜₄ = W₄ + ½K₂² − S(h) = ½K₂² + ∫₁^∞Φ(a)da,

with W₄ and Φ of W4_PROOF.md, and

 (3.2) **𝒜₄ ≥ (13/20)K₂² + (157/519)∫₁^∞E(a)²da**, E(a) = P₀(1−1/a).

So 𝒜₄ > 0 if h is not constant. (𝒜₄ is the number ⟨A₄⟩ of ORDER2.md 7.4.)

3.2 *Proof.* Write K = s²K₂ + s⁴K₄. Then ½κ − K = s⁴K₄ + O(s⁶).
- At lowest order a = s²P₀(y)/(1−y), λ = 1, dr = dy, and ψ(a) = ½a² + O(a³). So T = s⁴S(h) + O(s⁶). (P₀ vanishes to third order at the last ray, so all integrals converge.)
- So 𝒜₄ = K₄ − S(h). By definition W₄ = K₄ − ½K₂². This is the first part of (3.1).
- W4_PROOF.md (3.4) says W₄ = ½∫₁^∞E² + ∫Φ, and ½∫₁^∞E²da = S(h). This is the second part.
- *Hand proof, constant 61/120.* W4_PROOF.md Theorem A is W₄ ≥ K₂²/120 + S(h). Insert this in (3.1).
- *Constant 13/20.* The proof of W4_PROOF.md Theorem B moves the weight μ = 362/519 between the cones. It gives W₄ ≥ (3/2−μ)∫E² + (3/20)K₂². So 𝒜₄ ≥ (1−μ)∫E² + (13/20)K₂², and 1−μ = 157/519 > 0. ∎

3.3 **Why this is short.** The term that W4_PROOF.md had to move from one cone to another is exactly the fourth-order part of T. So Theorem A of that file is the statement 𝒜₄ ≥ ½K₂² + K₂²/120. ORDER2.md 7.4 did not see this because it did not have (2.2).

3.4 **Exact checks** (`quartic_exact.py`, log with the reruns of `certificate.py` and `verify_exact.py`) [EXACT]. The left side of (3.1) was computed from the third-order ray profile, without W₄.

| h | 𝒜₄ | K₂ | 2S = variance of A₂ | 𝒜₄/K₂² |
|---|---|---|---|---|
| v | 1/432 | 1/24 | 1/720 | 1.3333 |
| v² | 2017/283500 | 7/90 | 382/127575 | 1.1761 |

3.5 **Sharp constant** (`quartic.py`) [NUMERICAL]. Minimum of 𝒜₄/K₂² for piecewise constant profiles. On [1,X) in the variable 1/(1−v): 0.9190 (24 cells, X = 100), 0.9093 (36, X = 300), 0.9026 (44, X = 3000). For data concentrated at the last ray S/K₂² → 0, and 𝒜₄/K₂² → ½ + W₄/K₂². There the minima are 0.9123, 0.9034, 0.9008 for cell ratios 2, 1.5, 1.3. W4_PROOF.md 6.1 gives the limit ½ + 0.399.

3.6 **Corollary [PROVED].** For each nonconstant h ∈ C¹ there is s₀(h) > 0 such that (G) holds strictly for 0 < s < s₀(h).

3.7 **Two fields [PROVED, EXACT].** For the data (αf, βh) of two independent fields, the α²β² coefficient of ½κ − K − T is at least (31/30)K₂(f)K₂(h). *Proof.* It equals E₁(f,h) + K₂(f)K₂(h) − ∫E_fE_h. The proof of W4_PROOF.md Theorem C gives E₁ ≥ (3−2μ)∫E_fE_h + (1/30)K₂(f)K₂(h) with μ = 4231/4658 < 1. ∎

## 4. Small slope, all orders: Theorem 2

4.1 **Statement.** There is a universal q₁ > 0 such that for h ∈ C¹([0,V]) with V·sup abs(h′) ≤ q₁

 (4.1) ½κ ≥ e^K − 1 + T ≥ K + T + ½K².

So κ ≥ 2K + 2T + K², which is (G) with a gain. PROVED, with ALLORDER.md Section 5 as input.

4.2 *Proof.* Use the flow time s = log(V/r) on the ray and the notation of ALLORDER.md: E, κ_A := K₂ on the cone, Y = ∫P²d^{−2}, Π = κ_AE + E² + Y, c₀ = 1/400. In this section k(s) = a on the ray, and q = V·sup abs(h′). C is universal.
- *Input 1.* The last display of ALLORDER.md 5.7, before Π is dropped: ½κ − (e^K−1) ≥ S(h) + ∫₀^∞{c₀Π − (δ+C_δq²)CΠ}ds. Choose δ, and then q, so that the integrand is at least ½c₀Π.
- *Input 2.* ALLORDER.md Lemma 3 with E₂ = 2S: S_s = S − ½E² + ρ, abs(ρ) ≤ Cq²Π.
- *Step 1.* ψ(k) ≤ ½k², λ ≤ 1, and dr = Ve^{−s}ds. So T ≤ T₀ := ½∫₀^∞e^{−s}k(s)²ds.
- *Step 2.* Integrate (e^{−s}S)_s = e^{−s}(ρ − ½E²). Since S is bounded along the flow, S(h) = ∫₀^∞e^{−s}(½E² − ρ)ds.
- *Step 3.* k ≤ (1+Cq²)E. So T₀ − S(h) = ∫e^{−s}[½(k²−E²) + ρ]ds ≤ Cq²∫₀^∞Πds.
- *Step 4.* ½κ − (e^K−1) − T ≥ ∫(½c₀ − Cq²)Πds ≥ 0 for small q. The second part of (4.1) is e^K − 1 ≥ K + ½K².
- The inputs are for smooth h. Both sides are continuous in C¹, so C¹ data follow by approximation. ∎

4.3 The condition is on the ray V only. So for every h ∈ C¹, (G) holds on all rays with V ≤ q₁/sup abs(h′).

4.4 The range is small. The constant c₀ is 1/400 and the constants C are not computed. The theorem does not reach the range q ≤ 0.85 of Theorem A of ORDER2.md.

## 5. Exact identity at any amplitude

5.1 On the outgoing cone y put A_o = ∫₀^rθ²dr′/r′. Let H_out(y) be the relative entropy of the density e^{A_o}/∫e^{A_o}dr with respect to dr/r_V on the cone. Let H_in(y) be the same number for e^A on the part of the ray between the center and the cone y. So H_in(0) = T. Let h(s;t) be the solution in the variables x = r/r_V and s = log(V/r_V) for the data t^{1/2}h, ḣ = 2t∂_th at t = 1, and η = ḣ − h. η is the change of the cone data beyond scaling, and η = 0 at s = 0.

5.2 **Proposition [PROVED]** for regular solutions with h ∈ C¹:

 (5.1) **½κ − K − T = ∫₀^∞(1+a)(H_in − H_out)ds + ½∫₀^∞Da(h)[η]ds.**

*Proof.* K = ∫₀^∞a ds, so ½κ = ½∫Da(h)[h+η]ds.
- On a cone 1+a = e^{A_o(r_V)}/mean(e^{A_o}). A_o is quadratic in h. So ½Da(h)[h] = (1+a)[A_o(r_V) − ∫A_oe^{A_o}/∫e^{A_o}] = (1+a)log(1+a) − (1+a)H_out.
- H_in(s) = ∫_s^∞e^{s−s′}e^{K(s′)−K(s)}ψ(a)ds′, by Lemma 1 on the restarted cone. Hence (H_in)_s = (1+a)H_in − ψ(a), and T = ∫[ψ(a) − (1+a)H_in]ds.
- Subtract: ½κ − K − T = ∫{(1+a)log(1+a) − (1+a)H_out − a − ψ(a) + (1+a)H_in}ds + ½∫Da[η]ds. ∎

5.3 **Check** (`parts2.py`, `mono.py`) [NUMERICAL]. 15 data, 0.1 to 0.99 of threshold, 401 and 801 rays: the two sides agree to the four digits printed.

5.4 **What the identity says.** For amplitude 0.9 (801 rays):

| data | ½κ−K−T | entropy part | part with η |
|---|---|---|---|
| one pulse, V = 3 | 0.417 | −0.019 | 0.436 |
| wave packet, V = 3 | 0.183 | −0.010 | 0.193 |
| core and far shell, V = 3 | 0.0345 | −0.0050 | 0.0394 |
| h = v | 1.234 | 0.027 | 1.207 |

The entropy part has no sign. The part with η is positive in all 15 data and larger than the absolute value of the entropy part. NUMERICAL, not adversarial. This part contains the nonlinear response, and no lower bound for it is known at large slope.

## 6. Attempts at the full proof, with the first failing line

| no. | attempt | first failing line |
|---|---|---|
| 6.1 | Weight and integration by parts of X = ∫w·2ζδ_rζ dr, with ζ = rφ_r on the ray up to sign: X = boundary term − 2∫δ_rφ·(wr²φ_r)_r dr | (wr²φ_r)_r has no sign, and no equation on the ray relates it to δ_rφ. The wave equation contains the derivative transverse to the ray. |
| 6.2 | Pointwise comparison: D(r) := ½δ_rA − A ≥ 0 at each point of the ray. This implies (G). | **REFUTED.** Datum "core", amplitude 0.99: D = −9.0e−3 at y = 1.09 (−8.8e−3 on the coarser grid). It is negative already at amplitude 0.1 at the initial cone. |
| 6.3 | Grönwall comparison in the ingoing direction: 𝓜(r) := ∫₀^rDe^A/∫₀^re^A ≥ 0 for all r. (G) is 𝓜(V) ≥ 0. | **REFUTED.** Datum "one pulse", V = 3, amplitude 0.99: 𝓜 = −2.98e−3 and −3.00e−3 at y = 2.65 (401 and 801 rays). So the sign is not carried from cone to cone. |
| 6.4 | Induction in the ray label: Ve^K(½κ−K−T) = ∫₀^VDe^Adr nondecreasing in V | **REFUTED.** Datum "one pulse", amplitude 0.9: derivative −3.50 at V = 2.29, two grids (`monoV.py`). |
| 6.5 | Monotone data first (`mono.py`) | 6.2 and 6.3 fail also for h = tanh((v−0.2)/0.05), amplitude 0.99: 𝓜 = −5.9e−3. Monotonicity is not preserved: at a point where h_x has the minimum 0, (h_x)_s = θ(x^{−2}θ²e^{A_o}/mean(e^{A_o}) − 3B_x/x), and this can be negative for θ > 0. For h = v and v⁴ no negative value of D was found. |
| 6.6 | Single shell | A thin shell of width δ with energy that is not small compared with δ is close to the ingoing dust shell and traps. A regular thin shell is a weak field. There only Theorem 1 applies, with s₀ dependent on the shell. No uniform estimate was obtained. |
| 6.7 | Identity (5.1) and the wave equation of η | The estimate abs(½∫Da[η]ds) ≤ C(∫E)^{1/2}(∫E_η)^{1/2} is an upper bound. By ALLORDER.md Lemma 5 it closes only with ∫E_η ≤ Cq²∫E². For q of order 1 a **lower** bound of ½∫Da[η]ds is necessary. This is the missing estimate. |

6.8 **Consequence of 6.2 to 6.4.** (G) is a statement on the whole ray up to the center. A proof must use an integral over all cones. This is also the structure of the fourth-order proof: single cones do not have a sign before the exchange of cones.

## 7. Adversarial search

7.1 **Set-up** (`adv.py`, `adv2.py`). V = 1. Seven families with 10 coefficients: cosines, high frequencies (3 to 20 half periods), narrow shells (width 0.035), logarithmic scales at the last ray, logarithmic scales at the center, steps, and a mixture. Covariance matrix adaptation evolution strategy, 12 candidates per generation, 60 to 90 generations. The threshold is found again for each candidate. Objective: the smallest value over all rays of (½κ−K−T)/(K(K+T)). In the weak-field limit this is 𝒜₄/K₂². A negative value is a violation of (G).
- Search 1: all rays with K > 1e−6, amplitudes 0.3, 0.6, 0.9, 0.99, 0.999, three starts (105 runs).
- Search 2: only rays with K > 0.3·max K, amplitudes 0.6 to 0.999, two starts (56 runs).

7.2 **Convergence table of the smallest margins** (`final2.py`). Each entry: code `core.py` / K and κ from the fourth-order reference code with T from `core.py`, same datum, same ray, same amplitude.

| search | s/s* | family | K on the ray | 321 rays | 641 | 1281 |
|---|---|---|---|---|---|---|
| 1 | 0.3 | log, last ray | 0.0055 | 0.9293 / 0.9287 | 0.9297 / 0.9298 | **0.9297 / 0.9297** |
| 1 | 0.6 | log, last ray | 0.0040 | 0.9407 / 0.9410 | 0.9408 / 0.9409 | 0.9408 / 0.9408 |
| 1 | 0.9 | log, last ray | 0.0131 | 0.9339 / 0.9343 | 0.9342 / 0.9343 | 0.9342 / 0.9342 |
| 1 | 0.99 | log, last ray | 0.0052 | 0.9382 / 0.9387 | 0.9384 / 0.9385 | 0.9385 / 0.9385 |
| 1 | 0.999 | shells | 0.0008 | 0.9733 / 0.9710 | 0.9714 / 0.9708 | 0.9709 / 0.9708 |
| 2 | 0.6 | log, last ray | 0.067 | 0.9750 / 0.9751 | 0.9750 / 0.9750 | 0.9750 / 0.9749 |
| 2 | 0.9 | shells | 0.136 | 1.0724 / 1.0722 | 1.0720 / 1.0719 | 1.0719 / 1.0719 |
| 2 | 0.99 | shells | 0.318 | 1.2028 / 1.2017 | 1.2016 / 1.2013 | 1.2013 / 1.2012 |
| 2 | 0.999 | shells | 0.407 | 1.2418 / 1.2414 | 1.2414 / 1.2413 | 1.2413 / 1.2413 |

- The minima of search 1 are at rays with small K. There (G) is the fourth-order theorem. In search 2 the smallest margin increases with the amplitude. **In these searches, strong fields increase the margin.**
- The values lie slightly above the sharp constant 0.899 because the families contain only 10 functions.

7.3 **Excluded records.** 18 records at 0.99 and 0.999 were not used. Reason: a grid with 161 rays accepted a singular run as regular (K from 12 to 10²² on the last ray), or the value on 161 rays differed from the fine grid by more than 0.08. I corrected the acceptance rule (K < 12), used 241 rays, and ran these searches again. I also evaluated the 18 excluded data again with the corrected rule on uniform and clustered grids (`excl.py`): no violation, smallest margin 1.033.
- For amplitudes 0.6 and 0.9, and for the 0.99 and 0.999 runs that passed the test, the first acceptance rule was used. The final values in 7.2 use the corrected code.

7.4 **Rays outside a nearly critical core** (`outer.py`). K on a ray outside the core has a limit as s → s*, but its derivative can diverge. A scaling argument suggests a term (s*−s)^{2γ}, 2γ ≈ 0.75, with a periodic factor. So a negative κ was possible. Test: five data, two clustered grids (1201 and 2401 rays, 70 runs), 1−s/s* from 10⁻¹ to 10⁻⁷. On rays outside the core ½κ/K ≥ 1.8 always, and ½κ grows. Example: K = 0.1786, ½κ = 80.5 and 80.6 at 10⁻⁷. On all rays with label > 0.3 of the core label, ½κ/K ≥ 1.0039. The margin of (G) with T was computed only for 1−s/s* ≥ 10⁻³, at the outer rays. It is at least 4.9.

7.5 **The stronger candidate ½κ ≥ e^K − 1 + T** (`adv3.py`, `lastray.py`). Normalization K(e^K−1), weak-field limit 𝒜₄/K₂² − ½, so about 0.399.
- On all 161 stored minimizers: at least 0.4277. In its own search (24 runs, six families, 0.6 to 0.999): 0.4447, 0.4473, 0.4573, 0.4640 on 1281 rays.
- **Warning.** One datum (log scales at the last ray, 0.999) has small or negative values on coarse grids at the last ray: −0.094, 0.023, 0.931 at 321, 641, 1281 uniform rays, and 0.13, 1.44, 4.00 at 321, 641, 1281 clustered rays. The threshold and K on that ray are not converged on these grids. The trend is upward. I treat the small values as a grid effect (confirmed later, Section 13). The margin of (G) on the same ray is between 6.5 and 53 on all grids.

## 8. Proposed next steps

- 8.1 A second reader for ALLORDER.md Section 5. Theorem 2 depends on it.
- 8.2 A lower bound of ½∫Da(h)[η]ds in (5.1). A semidefinite program for the pair (h,η) on one cone, with the entropy difference as given term, would show whether a storage function exists.
- 8.3 Explicit constants in ALLORDER.md Lemmas 2 to 5. They give an explicit q₁.
- 8.4 An independent attack on ½κ ≥ e^K − 1 + T with grids clustered at the last ray. If it holds, it replaces both separate inequalities.

## 9. Not checked

- 9.1 No second reader. Read first: 2.1, 3.2, 4.2.
- 9.2 W4_PROOF.md (Sections 3 to 5) and ALLORDER.md (5.7, Lemma 3) are used as stated. I ran both exact certificate scripts again, and they pass.
- 9.3 The searches are local, with 10 parameters. No search gives a certified lower bound.
- 9.4 The part with η in (5.1) was not attacked with an optimizer.
- 9.5 Interior labels y < V are not treated.
- 9.6 No literature search was made. No novelty is claimed.

## 10. Files (`raymean/`, run inside after `. ./env.sh` with `$PY`)

core.py (K, κ, T), chk1.py (2.3), quartic_exact.py (3.4, needs sympy), quartic.py (3.5), parts2.py, mono.py (Section 5, 6.2, 6.3, 6.5), monoV.py (6.4), adv.py, adv2.py, adv3.py, final2.py, excl.py, adv3m.py, lastray.py (Section 7), outer.py (7.4), data in *.jsonl (excluded.jsonl: 7.3), logs with the names of the scripts, requirements.txt. The virtual environment was deleted. To restore: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`.

---

# Continuation, 2026-12-30: strong-field end, splitting of the feedback term, and the unstable datum

This part answers three questions. The labels and the notation are those above. The **gap** is ½κ − K − T.

| no. | statement | label |
|---|---|---|
| 11.a | K = max A − log(1+a₀) exactly, and 0 ≤ T ≤ log(1+a₀). a₀ is the value of a at the start of the ray and depends on the initial data only. | PROVED |
| 11.b | gap = [½s∂_sA(V) − A(V)] + H_out(0) − T. The first bracket is a statement on the total weighted energy that crosses the ray. The rest is bounded by log(1+a₀). | PROVED |
| 11.c | The weight e^A does **not** concentrate in a thin layer as K → ∞. | PROVED |
| 11.d | **Theorem 3.** If K(V;s) is unbounded as s ↑ s*, then ½κ ≥ K + T holds at amplitudes arbitrarily close to s*, with an arbitrarily large factor. It is not proved for **every** s near s*. | PROVED |
| 11.e | **Theorem 4.** ½κ ≥ e^K − 1 + T holds at amplitudes arbitrarily close to s*, if K + log(1−s/s*) → −∞ along some sequence. Numerically K grows like ½·log(1/(1−s/s*)), so the condition holds. | implication PROVED; condition NUMERICAL |
| 11.f | The radius effect has a definite positive sign | **REFUTED**, exact rational example |
| 11.g | The field effect can be bounded by the radius effect | **REFUTED**, exact rational examples |
| 11.h | **Theorem 5.** The fourth-order part of ½∫Da(h)[η]ds is at least (2/5)K₂² for all data. | PROVED (EXACT certificate for 13/20) |
| 11.i | Optimizer aimed at ½∫Da(h)[η]ds: it stays positive. Smallest value 0.8275·K(K+T). A violation needs a ratio (η part)/(−entropy part) below 1. The smallest ratio is 3.13. | NUMERICAL |
| 11.j | The values −0.094, 0.023, 0.931 are a grid effect. On resolved grids ½κ − (e^K−1) − T = 201.6 on that ray. | NUMERICAL, settled |

## 11. Strong-field end

11.1 **Lemma 2 [PROVED].** A is nondecreasing in r, since A_r = ζ²/r. So max A = A(V). By (2.1) at r = V

 (11.1) K = A(V) − log(1+a₀), 1 + a₀ = e^{A_o(V)}/mean(e^{A_o}) on the initial cone, A_o = ∫₀^rθ²dr′/r′.

Hence mean(e^{A−max A}) = 1/(1+a₀), and the probability density e^{A−K} is at most 1+a₀. T is its relative entropy, so 0 ≤ T ≤ log(1+a₀). ∎
- So "K = max A + correction" is exact, and the correction is a known number of the initial data. It stays bounded as s → s*.

11.2 **No concentration [PROVED].** Let m_c be the fraction of the ray where A ≥ max A − c. Then 1/(1+a₀) ≤ m_c + e^{−c}. So m_c ≥ 1/(1+a₀) − e^{−c}, which does not tend to 0 as K → ∞.
- The assumption of a thin layer near the maximum is therefore wrong. The reason: A grows by the crossings near the center, on many scales of log r. On most of the ray A is close to its maximum.
- Example h = v, 1−s/s* = 10⁻⁴ (`layer.py`): K = 4.13. A > max A − 1 on r > 0.36V, which is 64 % of the ray. A reaches half its maximum at r = 0.015V. T = 0.1303 and log(1+a₀) = 0.678.

11.3 **The limiting statement [PROVED].** Differentiate (11.1). A_o is quadratic in the data, so ½s∂_slog(1+a₀) = log(1+a₀) − H_out(0). Therefore

 (11.2) **½κ − K − T = [½s∂_sA(V) − A(V)] + H_out(0) − T.**

- T ≤ log(1+a₀) and H_out(0) ≥ 0. So near s* the inequality says: **½s∂_sA(V) ≥ A(V) + O(1)**, where A(V) is the total crossed energy with weight 1/r, and the O(1) term is at most log(1+a₀).
- A sufficient condition for (G) is ½s∂_sA(V) ≥ A(V) + log(1+a₀).
- Check: for "core" at 0.1 of threshold, (11.2) gives the bracket −9.65e−7. The direct value of D(V) in 6.2 (`parts2.log`) is −9.65e−7. For "step" at the same amplitude both are −7.17e−6.

11.4 **Theorem 3 [PROVED].** Let [0,s*) be a range of amplitudes with regular arrival, and let K(V;s) be unbounded as s ↑ s*. Let F > 0 be continuous and nondecreasing with ∫^∞dx/F(x) = ∞. Then ½κ > F(K) at amplitudes arbitrarily close to s*. In particular ½κ > M(K+T) for every M, arbitrarily close to s*.
- *Proof.* Suppose ½κ ≤ F(K) on [s₁,s*). Then dK/dlog s ≤ 2F(K). So ∫dx/F between K(s₁) and K(s) is at most 2log(s*/s₁), and K stays bounded. Contradiction. For the last claim take F(x) = M(x+L), L = sup log(1+a₀(s)) < ∞, and use T ≤ L. ∎
- *Quantitative form.* On the set B of amplitudes in [s₁,s*) where ½κ < K + T, log(K+L) increases by at most 2log(s*/s₁) in total. All further growth of K happens where (G) holds.

11.5 **Theorem 4 [PROVED].** In the setting of 11.4, suppose ½κ < e^K − 1 + T on all of [s₁,s*). Then e^{−K(s)} ≤ 2(1+L)(s*−s)/s₁.
- *Proof.* d(e^{−K})/ds = −e^{−K}κ/s ≥ −(2/s)(1+L). Integrate from s to s_n, where s_n ↑ s* and e^{−K(s_n)} → 0. ∎
- So if K(s) + log(1−s/s*) → −∞ along a sequence, then ½κ ≥ e^K − 1 + T at amplitudes arbitrarily close to s*.
- *Numerical growth* (`layer.py`, `lastgeo.py`). For h = v and h = v², κ(1−s/s*) = 0.491, 0.499, 0.498 and 0.492, 0.499, 0.497 at 1−s/s* = 10⁻², 10⁻³, 10⁻⁴. So K ≈ ½log(1/(1−s/s*)) + const, and e^{−K} vanishes like the square root of the distance. For the datum of Section 13 the values lie between 0.44 and 0.50. Then ½κ is of order (1−s/s*)^{−1} and e^K only of order (1−s/s*)^{−1/2}.

11.6 **First failing line for every s near s*.** A lower bound of κ is needed at each s. Unboundedness of K gives it only at a sequence. κ could be small on short intervals between the points of the sequence. Two extra inputs would close this end, and neither is proved: (i) K is convex in log s near s*; (ii) the square-root law of 11.5, with its derivative.

11.7 **Interpolation: not closed.** Theorem 2 covers V·sup abs(sh′) ≤ q₁, with q₁ small and not computed. Theorem 3 covers a sequence near s*. In the range between them neither argument controls the sign of ½s∂_sA(V) − A(V) + H_out(0) − T. This bracket alone is negative for some weak data ("core", "step" above), and only H_out(0) − T makes the sum positive there. So a proof with the crossed energy alone cannot cover the whole range.

## 12. Radius effect and field effect

12.1 **Exact splitting.** On each cone K_y is a functional of the field h(y,·) and of λ(y,·), as functions of the label. So

 (12.1) ½κ = P₀ + R_a + R_b,

P₀: the field is scaled, radii fixed. R_a: radii change (δλ = −λδK), field fixed. R_b: the field changes beyond scaling (δh − h, driven by h_y = K_yθ), radii fixed.
- Relation to identity (5.1): **½∫Da(h)[η]ds = M + R_a + R_b**, where M = ½∫(a/r)D_hν[h]dy. M is the effect of the scaled field on the rate ν at which the ray moves. The entropy part is P₀ − M − K − T. So the η term is not the sum of the radius effect and the field effect alone.
- `split.py`: (12.1) holds with a relative error of at most 1e−4 of the gap in most runs. It is worse (up to 3 %) at 0.999 for data that are singular at the last ray.

12.2 **Are the crossings moved inward?** Yes in all tests.
- At lowest order PROVED: δK(y,w) = 2s²∫₀^yq(u,w)du ≥ 0 for all labels, so δr ≤ 0.
- At finite amplitude NUMERICAL: δr ≤ 0 and δK ≥ 0 on the whole triangle, for nine data and five amplitudes, 0.1 to 0.999. A proof for all interior labels would itself contain T1.

12.3 **Does the inward shift have a definite effect on κ? No.**
- *Reason [PROVED].* A = ∫ζ²dr/r and K do not change under r → cr. A uniform contraction gives no gain: the factor 1/r is cancelled by dr. Only the **relative** contraction of different parts of the cone counts. This is the first failing line of claim (a).
- *Exact counterexample [EXACT]* (`split_exact.py`, V = 1, fourth order). For h = 1−(1−v)⁶, R_a = −1252584079/875398574450400 < 0. So R_a < 0 for this smooth nondecreasing datum at all small amplitudes.
- At finite amplitude R_a < 0 also for "packet" and "core" at all amplitudes tested. Example "core", 0.99: R_a = −0.107, R_b = +0.304 (801 rays).

12.4 **Can the field effect be bounded by the radius effect? No.** Values relative to K₂², fourth order, from exact rational numbers:

| h | R_a | R_b | R_a+R_b | η part | entropy part | gap |
|---|---|---|---|---|---|---|
| v | 0.167 | 0.667 | 0.833 | 1.333 | 0 | 1.333 |
| 1−(1−v)³ | 0.350 | **−0.012** | 0.338 | 4.105 | −0.730 | 3.375 |
| 1−(1−v)⁴ | 0.305 | −0.474 | **−0.169** | 6.384 | −1.384 | 5.001 |
| 1−(1−v)⁶ | **−0.065** | −1.704 | −1.769 | 12.674 | −3.263 | 9.411 |
| 1−(1−v)¹² | −3.402 | −7.956 | −11.358 | 45.285 | −13.472 | 31.814 |

- R_b also has no sign: R_b = −47/21288960 for 1−(1−v)³.
- For 1−(1−v)⁴ the sum is negative, and for 1−(1−v)⁶ both terms are negative. So no inequality of the form R_b ≥ −θR_a with θ ≤ 1 holds, and for negative R_a no such bound has a meaning.
- In most tests near the threshold the roles are opposite to the proposal: R_b is large and positive, and R_a is small and has either sign.
- For these data the field varies near the center and is constant far out. The positive sign of the gap comes from M and from the metric factor in P₀.

12.5 **Theorem 5 [PROVED].** Let 𝓔₄ be the s⁴ coefficient of ½∫₀^∞Da(h)[η]ds. For all h ∈ C¹, 𝓔₄ ≥ (13/20 − 1/4)K₂² = **(2/5)K₂²**.
- *Proof.* At fourth order the entropy part is ∫₀^∞(½a₂² − ½Var_cone(A_o))ds − S(h), with a₂ = P₀/(1−y). This follows from 5.2, where the entropy part is ∫[ψ(a) − (1+a)H_out]ds − T.
- In the variable a = 1/(1−y) of W4_PROOF.md, a₂ = aE(a) and ds = da/a. So the entropy part is at most ½∫₁^∞(a−1)E(a)²da.
- E is nonincreasing and K₂ = ∫₁^∞E. So K₂² = 2∫₁^∞E(a)∫₁^aE(t)dt da ≥ 2∫₁^∞(a−1)E(a)²da. The entropy part is at most ¼K₂².
- 𝓔₄ = 𝒜₄ − (entropy part), and 𝒜₄ ≥ (13/20)K₂² by Theorem 1. ∎
- With 61/120 instead of 13/20 the hand proof gives 31/120.

12.6 **What a violation needs.** By (5.1), ½κ < K + T exactly if

 (12.2) ½∫Da(h)[η]ds < ∫(1+a)(H_out − H_in)ds.

In words: on the outgoing cones log-energy A_o is distributed much less uniformly than A on the ray (the field varies near the center, and little happens far out), and at the same time the nonlinear change of the field reduces a on the cones. In terms of 12.1: M + R_a + R_b must be smaller than the entropy deficit. For the data 1−(1−v)ⁿ, R_a and R_b have the required sign, but M is larger. At fourth order Theorem 1 excludes (12.2) for all data.

12.7 **Optimizer on this pattern** (`adveta.py`, `core2.py`). Two objectives. (i) The η part divided by K(K+T). (ii) The ratio (η part)/(−entropy part). (G) fails exactly where the entropy part is negative and this ratio is below 1. Six families, including two new ones for the pattern: 1−(1−v)ⁿ with n = 1 to 40, and bumps only near the center and near the last ray. 36 runs, 161 rays, 55 generations, final values on 321 and 641 rays, rays with K > 1e−4.

| s/s* | smallest (η part)/(K(K+T)), 321 / 641 rays | family | smallest ratio (ii), 321 / 641 rays | family |
|---|---|---|---|---|
| 0.3 | 0.8278 / 0.8275 | log, last ray | 3.122 / 3.131 | center and far out |
| 0.9 | 0.8429 / 0.8423 | center and far out | 3.163 / 3.172 | center and far out |
| 0.99 | 0.8481 / 0.8470 | center and far out | 3.324 / 3.362 | log, center |

- No sign change of the η part. The ratio stays above 3 at all three amplitudes. **The pattern of 12.6 makes the entropy part strongly negative, but the η part grows with it.**
- Validation: at 0.05 of threshold the code gives η part 1.334, 6.386, 21.260 and entropy part 0.000, −1.383, −5.899 for n = 1, 4, 8 (641 rays). The exact fourth-order values are 1.333, 6.384, 21.256 and 0, −1.384, −5.904 (`chketa.py`).
- A first version of this search returned large negative values (to −10⁶) at K ≈ 1e−6. They were caused by a cancellation error in my formula and disappeared under refinement. I changed the formula so that the linear part cancels exactly on the grid, discarded that search, and ran it again.
- The fourth-order minimization on piecewise constant profiles (`split4.py`, up to 26 cells) agrees: the smallest η part is 0.79K₂². These discrete forms have errors of 2 to 21 % in the separate parts at 20 cells for h = v. So use the exact table in 12.4, not this file, for the signs.

12.8 **First failing line at finite amplitude.** Theorem 5 uses the bound of the fourth-order entropy part by ¼K₂² and then Theorem 1. At finite amplitude the second step is (G) itself. What is missing is a direct lower bound of M + R_a + R_b. M is explicit. R_a and R_b contain the change of K and h at interior labels, and both can be negative together.

12.9 **New target.** ½∫Da(h)[η]ds ≥ θ∫(1+a)(H_out − H_in)ds with θ > 1 would imply (G). The searches permit θ up to about 3. NUMERICAL, OPEN.

## 13. The unstable datum

13.1 **Question.** One datum (logarithmic scales at the last ray, 0.999 of threshold) gave −0.094, 0.023, 0.931 on 321, 641, 1281 uniform rays, for [½κ − (e^K−1) − T]/(K(e^K−1)) on the last ray.

13.2 **Method** (`lastgeo.py`). The solution focuses at the arrival of the last ray. I used 1−v = e^{−τ} with uniform τ, so each cone has the same relative resolution. The two parameters are the number n of rays per factor e, and the cut δ, which is the width of the last cell.

13.3 **Result [NUMERICAL], 1−s/s* = 10⁻³.**

| n | δ | rays | s* | K | ½κ | e^K−1 | ½κ−(e^K−1)−T | ½κ−K−T |
|---|---|---|---|---|---|---|---|---|
| 80 | 1e−3 | 555 | 2.62472 | 3.394 | 526.6 | 28.79 | 497.8 | 523.2 |
| 40 | 1e−5 | 463 | 2.68788 | 3.0400 | 221.53 | 19.904 | 201.6 | 218.5 |
| 80 | 1e−5 | 923 | 2.68792 | 3.0397 | 221.47 | 19.899 | 201.6 | 218.4 |
| 120 | 1e−5 | 1384 | 2.68792 | 3.0396 | 221.46 | 19.898 | **201.6** | **218.4** |
| 80 | 1e−7 | 1291 | 2.68856 | 3.1219 | 249.08 | 21.689 | 227.4 | 246.0 |

- **It is a grid effect.** For a fixed cut the numbers converge to four digits. The uniform grid with 1281 rays had s* = 2.646, 1.6 % too low, and K = 5.39 in place of 3.0 to 3.1. A run with 2561 uniform rays is not necessary: its last cell is 4e−4, and the cut δ = 1e−3 already shows the same error.
- The normalized margin on this ray is 3.3 (δ = 1e−5) and 3.4 (δ = 1e−7). The change between the two cuts comes from the shift of s*, since the amplitude is given relative to s*.

13.4 **Mechanism.** When the last cell is wider than the scale (1−s/s*)·V, the last cell and not the solution decides the focusing. Then K grows too fast. With δ = 1e−3 and 1−s/s* = 10⁻⁵ the grid shows ½κ − (e^K−1) − T = −2.8e4, a false violation. With δ = 1e−7 the value is **+2.2e4**.
- *Rule for all codes of this project:* for statements on the last ray at relative distance ε from the threshold, the last cell must be smaller than about ε/10. This also applies to tests of κ ≥ 2(e^K−1). A false violation of that inequality appears on uniform grids.

13.5 The strong form ½κ ≥ e^K − 1 + T has therefore no known unstable datum. It remains NUMERICAL and OPEN.

## 14. Status and next steps

- 14.1 Closed: the exact strong-field form (11.1), (11.2); (G) at amplitudes arbitrarily close to s* if K is unbounded; the fourth-order sign of the η term; the unstable datum.
- 14.2 Open: (G) at every amplitude near s*; the range between weak field and threshold.
- 14.3 Best next step: prove the law e^{−2K} ≈ c(s*−s) near s*, with its derivative. If 1/L² (L = e^K) is a C¹ function of s up to s* with a simple zero, then ½κ is asymptotic to s*/(4(s*−s)), and both inequalities hold for every s near s* (PROVED, one line: κ = −½·s∂_s(e^{−2K})/e^{−2K}, and T is bounded).
- 14.4 Second step: 12.9, starting with the fourth order, where the constant θ can be certified exactly.

## 15. Not checked in this part

- 15.1 No second reader. Read first: 11.1, 11.4, 12.5.
- 15.2 That K(V;s) is unbounded as s ↑ s* is a hypothesis in 11.4 and 11.5. I did not derive it from the continuation theorems of the project.
- 15.3 In `layer.py` A is computed from (2.1), so the residual of (11.1) printed there is not an independent test. The independent tests are 2.3 and 11.3.
- 15.4 The value ½ in the growth law is a fit at three amplitudes for each datum.
- 15.5 The searches are local. The data at 0.999 of threshold were not included in `adveta.py`, because uniform grids do not resolve the last ray there (13.4).

## 16. Files of this part

split.py, split_exact.py (needs sympy), split4.py, split4chk.py, core2.py, adveta.py, chketa.py, layer.py, lastgeo.py, with logs of the same names and adveta.jsonl, m4_*.npz (minimizers of split4.py). The virtual environment and the numba cache were deleted.

---

# Second continuation, 2026-12-30: the data class of LOCALV.md, general lines, and the simple zero of e^{−2K}

Same labels and notation. gap = ½κ − K − T. The **strong form** is ½κ ≥ e^K − 1 + T. γ = 0.374 is the critical exponent, so perturbations of the critical solution grow like e^{τ/γ}, τ = log(1/radius).

| no. | statement | label |
|---|---|---|
| 17.a | On the data P and Q of LOCALV.md 2.4 both forms hold, at arrival and at all labels, on the line through the data and on the line through the direction, up to 0.999 of threshold. | NUMERICAL, no violation |
| 17.b | Optimizer inside that class: no violation. Arrival: gap/(K(K+T)) ≥ 0.997, strong form ≥ 0.496. All labels: 0.600 and 0.100. | NUMERICAL |
| 17.c | **Theorem 6.** On every cone, at any field strength, the scaling part satisfies P₀ ≥ K + T, with an explicit surplus. So gap ≥ R_a + R_b. | PROVED |
| 17.d | **Corollary.** On the first cone (limit y → 0) both forms hold for all data and any L₀, on lines through zero. | PROVED |
| 17.e | The natural version on general lines is K″ ≥ D²𝒢(Φ)[Φ′,Φ′]. It is **false** on P and Q. | REFUTED, NUMERICAL, two grids |
| 17.f | The version for an added independent field holds on P and Q. | NUMERICAL |
| 17.g | For rays V **before** the focusing ray v_c, e^{−2K(V;s)} has a simple zero at s*(V). 11 data families. No periodic term. | NUMERICAL |
| 17.h | For the focusing ray V = v_c it does **not**: K = 0.145·log(1/(1−s/s*)) + a very small periodic term. For V > v_c, K stays bounded. | NUMERICAL |
| 17.i | Replacement for the simple zero, valid in all cases with unbounded K: κ(1−s/s*) ≥ c > 0 and K ≤ p·log(1/(1−s/s*)) + C with p < 1 imply both forms for every s near s*. | implication PROVED; hypotheses NUMERICAL |

## 17. The inequality at interior labels

17.1 **Definition.** For a label (y,v) put T(y,v) = v^{−1}∫_{r(y,v)}^vλψ(a)dr on the part of the ray v already traversed. The proof of Lemma 1 gives: K(y,v) + T(y,v) is the mean of 𝔸 with the probability weight e^𝔸, where 𝔸 = 0 for r < r(y,v) and 𝔸 = ∫_{r(y,v)}^ra dr′/r′ + log(1+a) for larger r. PROVED (same integration by parts; the boundary term is the weight of the flat ball). At arrival this is the old T.

17.2 **Theorem 6 [PROVED].** Let P₀(y,v) be the part of ½κ from scaling the field at fixed radii (12.1). At every label P₀(y,v) ≥ K(y,v) + T(y,v). More precisely, with g = exp∫θ²dr/r on the cone, g_v its value at the ray v, ⟨·⟩ the mean in r on the cone, C = e^{−K(y,y)}, and ϑ = λr/v ∈ [0,1],

 (17.1) ∂_y(P₀ − K − T) = (C/r){ g_v log⟨g⟩ − ⟨g log g⟩ + (1−ϑ)⟨g⟩ψ(a) } ≥ 0.

*Proof.*
- K_y = (C/r)(g_v − ⟨g⟩) and 1+a = g_v/⟨g⟩. The exponent of g is quadratic in the field, so ∂_yP₀ = (C/r)(g_v log g_v − ⟨g log g⟩).
- T_y = λψ(a)ν/v = ϑ(C/r)⟨g⟩ψ(a), and ⟨g⟩ψ(a) = g_v(log g_v − log⟨g⟩) − g_v + ⟨g⟩. Subtract. This is the identity in (17.1).
- ψ ≥ 0. On the cone 1 ≤ g ≤ g_v. The function x log x is convex, so ⟨g log g⟩ ≤ g_v log g_v·(⟨g⟩−1)/(g_v−1). The logarithm is concave, so log⟨g⟩ ≥ log g_v·(⟨g⟩−1)/(g_v−1). Together ⟨g log g⟩ ≤ g_v log⟨g⟩. ∎

17.3 **Consequences.**
- gap = ∫(17.1)dy + R_a + R_b, and the first term is ≥ 0 for all data. **So (G) can fail only through R_a + R_b**, that is, through the change of radii and the nonlinear change of the field. This replaces the splitting with entropies of no sign (5.4). At arrival (G) follows from R_a + R_b ≥ −∫(17.1)dy.
- *First cone.* For y → 0 the radii and the field have not changed, so R_a and R_b are of higher order in y, and e^K − 1 − K = O(y²). So both forms hold at leading order in y, for all L₀. The proof does not use L₀ ≤ 13.8. The mechanism of LOCALV.md 2.1 therefore does not apply to lines through zero.
- *Equality* in the leading term needs g with only the two values 1 and g_v on the cone (a thin pulse), or no field.
- Checks: 2·10⁵ random step functions with log g up to 40 (`cone1.py`), minimum 0 up to rounding. In `split.log` P₀ − K − T is positive in all 90 runs.
- *First failing line for (G):* R_a + R_b < 0 is possible (12.4: −0.169K₂² for 1−(1−v)⁴). The surplus must be compared with R_a + R_b over the whole triangle. The surplus on one cone is not sufficient, since R_a and R_b at y contain all earlier cones.

## 18. Tests on the data of LOCALV.md

18.1 **Data P and Q** (`cexdata.py`, `lab.py`; 801 and 1601 rays; last cell 10⁻⁵). Lines s·h for h = the data, and for h = the direction (slow part and pulse of opposite sign). "Actual" is the amplitude of LOCALV.md, 0.90 of threshold. The table gives the smallest values on 1601 rays over the listed amplitudes.

| data | line through | amplitudes (fraction of threshold) | L₀ at 0.999 | arrival: gap/(K(K+T)) | arrival: strong | all labels: gap | all labels: strong |
|---|---|---|---|---|---|---|---|
| P | data | actual, 0.3, 0.99, 0.999 | 48.6 | 1.033 | 0.531 | 0.691 | 0.191 |
| P | direction | 0.3, 0.99, 0.999 | 0.43 | 1.033 | 0.531 | 0.680 | 0.180 |
| Q | data | actual, 0.3, 0.99, 0.999 | 123 | 1.036 | 0.534 | 0.699 | 0.199 |
| Q | direction | 0.3, 0.99, 0.999 | 0.41 | 1.037 | 0.534 | 0.692 | 0.193 |

- The strong form is measured by [½κ − (e^K−1) − T]/(K(e^K−1)). Only labels with K > 10⁻⁶ count.
- At the actual amplitude: P 1.051 and 0.542, Q 1.058 and 0.548 at arrival. **No violation.**
- The values on 801 rays are higher by 0.02 to 0.08. The grids are coarse for data over 60 to 130 factors of e. The trend under refinement is downward and small.

18.2 **Optimizer in the class** (`advslow.py`, `advslow2.py`). Slow part over 10 to 120 factors of e, two later pulses with free position, width, and sign. Lines through zero. Three starts for each amplitude. The objective is the strong form.

| s/s* | arrival: gap, 801 / 1601 / 3201 rays | arrival: strong, 801 / 1601 / 3201 | all labels: gap, 801 / 1601 | all labels: strong, 801 / 1601 |
|---|---|---|---|---|
| 0.3 | 1.006 / 1.003 / **0.997** | 0.505 / 0.500 / 0.496 | 0.630 / 0.600 | 0.130 / **0.100** |
| 0.9 | 1.029 / 1.026 / 1.020 | 0.520 / 0.518 / 0.517 | 0.626 / 0.602 | 0.126 / 0.102 |
| 0.99 | 1.018 / 1.014 / 1.013 | 0.515 / 0.511 / 0.510 | 0.654 / 0.623 | 0.154 / 0.124 |
| 0.999 | 1.007 / 1.002 / 1.001 | 0.501 / 0.497 / **0.496** | 0.635 / 0.622 | 0.135 / 0.122 |

- L₀ at the minimizers is between 0.06 and 73. Large L₀ gives no smaller margin.
- At arrival this class is less dangerous than the data at the last ray in 7.2 (0.93) and 7.5 (0.43).

18.3 **Interior labels: the strong form has almost no margin** (`weaklab.py`, `weaklab2.py`). The minima in the last two columns are weak-field values: they do not change when the amplitude is reduced to 0.05 of threshold (`slowref.log`). I minimized the weak-field limit [W₄(y,v)−T₄(y,v)]/K₂² directly, with y free.

| family | smallest value, finest grid |
|---|---|
| cosines | 0.120 |
| bumps | 0.087 |
| logarithmic scales at the last ray, 12 functions, down to 3·10⁻³ | 0.0352 |
| same, 16 functions, down to 10⁻⁴ | **0.0136** (281, 561, 1121 rays: 0.0141, 0.0136, 0.0136) |

- The value is positive but decreases when more scales are permitted. The infimum may be 0. A negative value is not excluded. So the strong form at **interior** labels should not be used as a conjecture without a fourth-order proof.
- The gap (weak form) at the same labels is larger by ½, so it is above 0.51.
- At **arrival** the strong form has the fourth-order margin 0.399, and at least 3/20 is proved (Section 3).

## 19. General lines

19.1 **The natural version.** On a line h_s = h + sχ let Φ_s(r) be the field on the ray V as a function of the area radius, and 𝒢(Φ) = log mean e^A, A = ∫rΦ_r²dr, so that K = 𝒢(Φ_s). (G) compares the true curve Φ_s with the straight segment from the zero field. For a base point b on the line the same statement is

 (19.1) (s−b)K′(s) ≥ D𝒢(Φ_s)[Φ_s − Φ_b].

For b = 0 on a line through zero this is (G). For b → s its leading term is ½(s−b)²D𝒢(Φ_s)[Φ″_s]. So (19.1) for all pairs requires

 (19.2) D𝒢(Φ)[Φ″] ≥ 0, equivalent to K″ ≥ D²𝒢(Φ)[Φ′,Φ′].

PROVED (Taylor expansion).

19.2 **(19.2) is REFUTED on P and Q** (`genline.py`; arrival, 24 rays, 801 and 1601 rays, two steps in s).

| data | ray v | K″ | D𝒢[Φ″], 801 rays | 1601 rays | 1601 rays, double step |
|---|---|---|---|---|---|
| P | 7.5e−3 | 8.8e3 | +2.5e3 | +2.5e3 | +2.4e3 |
| P | 0.014 | 4.3e3 | **−6.1e3** | **−6.2e3** | −6.4e3 |
| P | 0.03 | 340 | −1.96e3 | −1.98e3 | −2.02e3 |
| Q | 0.02 | 7.2e3 | **−2.55e4** | **−2.59e4** | −2.65e4 |
| Q | 0.052 | 507 | −4.0e3 | −4.1e3 | −4.2e3 |

- The violation is at the rays just after the late pulse, which is where the direction is opposite to the slow part. It is not small. (19.1) then fails for base points b near s.
- With the distant base point that removes the pulse (b = 1/abs(d), in the units of LOCALV.md), (19.1) holds on all rays where it was computed. The values on 801 rays that are slightly negative (relative size 1 % or less) become positive on 1601 rays. So the distance of the base point matters.
- K″ itself is positive at all these rays. So this does not refute convexity of K on these lines.
- *Limit.* On 1601 rays the values for Q at v ≥ 0.45 were not computed, because neighboring radii coincide in double precision.
- For interior labels I found no canonical general version: log(1+a) is not the square of a linear expression in the field.

19.3 **Added independent field.** For the response to a second field with data χ on the background h, the analog is that the cross term of (7.3) is ≥ 0: response ≥ ∫(∫₀^rζ_χ²dr′/r′)e^Adr/∫e^Adr. On P and Q it holds at all computed rays. The remainder is 40 to 65 % of the response in most cases, and 1 % at the smallest (Q, v = 4.6e−3). NUMERICAL. This version is the one that a proof of monotonicity under added fields would use.

19.4 **Conclusion.** (G) is a statement about lines through zero. It must not be used for convexity on general lines.

## 20. Is e^{−2K} a C¹ function of s with a simple zero at the threshold?

20.1 **The answer depends on the ray.** Let v_c be the ray that arrives at the singular point of the critical solution, at the threshold s_c of the complete datum. s*(V) is the threshold for the data on [0,V].

| ray | K(V;s) near s*(V) | e^{−2K} |
|---|---|---|
| V < v_c | ½·log(1/(1−s/s*)) + const + o(1) | **simple zero, no periodic term** |
| V = v_c | 0.145·log(1/(1−s/s*)) + bounded periodic term | goes to 0 like (1−s/s*)^{0.29}: not C¹, no simple zero |
| V > v_c | bounded | no zero |

20.2 **V < v_c** (`zero.py`). Eleven families, geometric grids with last cell 10⁻⁹, 1−s/s* from 10⁻¹ to 10⁻⁷. Test quantity: G = −d(e^{−2K})/dlog s = 2κe^{−2K}. A constant positive limit is the same as a simple zero, and G does not depend on the error of s*.

| family | κ(1−s/s*) at 10⁻⁴, 10⁻⁵, 10⁻⁶ | G at 10⁻³, 10⁻⁴, 10⁻⁵, 10⁻⁶ |
|---|---|---|
| v | 0.500, 0.500, 0.500 | 2.5955, 2.6012, 2.6016, 2.6016 |
| v² | 0.500, 0.500, 0.500 | 2.3064, 2.3108, 2.3110, 2.3108 |
| v⁶ | 0.500, 0.500, 0.499 | 2.0860, 2.0896, 2.0898, 2.0896 |
| cos 4πv | 0.501, 0.500, 0.500 | 3.5535, 3.5092, 3.5017, 3.5007 |
| sin 12v | 0.500, 0.500, 0.500 | 5.2988, 5.3170, 5.3150, 5.3142 |
| pulse at 0.7 | 0.501, 0.500, 0.500 | 2.9821, 2.9132, 2.9027, 2.9013 |
| pulse at 0.95 | 0.500, 0.500, 0.500 | 2.0143, 2.0103, 2.0096, 2.0094 |
| step at 0.5 | 0.509, 0.502, 0.500 | 11.341, 11.548, 11.126, 11.050 |
| two pulses | 0.500, 0.500, 0.500 | 3.1246, 3.1181, 3.1169, 3.1166 |
| log scales, last ray | 0.500, 0.500, 0.498 | 2.1575, 2.1620, 2.1623, 2.1622 |
| log scales, center | 0.500, 0.500, 0.500 | 5.2995, 5.2957, 5.2943, 5.2937 |

- From 10⁻⁴ to 10⁻⁶, G is constant to 3 to 5 digits, except for the step (4 % in total, 0.7 % in the last decade). A periodic term would be visible: one period is 2 decades. There is none.
- Three families were run on two grids (40 and 80 rays per factor e). G differs by at most 0.3 %.

20.3 **Why ½ (explanation, FORMAL).**
- On the last ray a tends to **1/3** for r → 0. At 1−s/s* = 10⁻⁶, r/V = 3·10⁻⁴: 0.333, 0.333, 0.338, 0.336, 0.336, 0.330 for six families (`a13.py`). This is the value of the homogeneous collapse (k² = 1/3), the only smooth self-similar interior with k² ≤ 1/2 (COUNTING.md 4.1.4).
- For a constant value a = k², K grows by k²τ. The label distance to the singular ray grows relative to the radius like e^{(1−k²)τ}. So K = k²/(1−k²)·log(1/distance). For k² = 1/3 this is ½. The distance from V to the first singular ray is proportional to s*(V) − s if that ray moves with nonzero speed in s.
- In homogeneous collapse λ² at the center is the square of the scale factor, which is a linear function of conformal time. So e^{−2K} has an exact simple zero there.

20.4 **V = v_c** (`vcref.py`, reference code, 1601 and 2401 rays). v_c was computed from the labels of the extrema of the central field, which form a geometric sequence. The ratios are 0.351 and 0.350, expected 0.347. The label of the largest K is not v_c: it differs by about 2 % at 10⁻⁸, and with it the fits are wrong (0.19 to 0.28).

| data | v_c | fit range of 1−s/s* | p | amplitude of the periodic term (period 4.61 in the logarithm) | minimum of the fitted κ(1−s/s*) |
|---|---|---|---|---|---|
| pulse | 3.0786 | 7e−3 to 4e−8 | 0.1452 | 0.0011 | 0.1436 |
| pair of pulses | 4.2192 | 7e−3 to 4e−8 | 0.1449 | 0.0009 | 0.1436 |

- Expected: p = (mean of a on the past cone of the critical solution)·γ = 0.386·0.374 = 0.144.
- The periodic term exists but is very small. κ(1−s/s*) lies between 0.144 and 0.155 for all amplitudes from 10⁻² to 10⁻¹¹ (pulse), so κ > 0.
- For the pulse, e^{−2K}/(1−s/s*) grows like (1−s/s*)^{−0.71}. **So the route "simple zero" cannot work at V = v_c**, independent of the periodic term.
- Close to v_c there is a transition (`vc.log`): for V = 0.99v_c, κ(1−s/s*) passes from 0.16 to 0.20 at first to 0.50 at the end. s*(V)/s_c − 1 is then below 10⁻³. The labels in `vc.log` that are named v_c use the inaccurate value. Use only its rows with V < v_c and V = 1.3v_c.

20.5 **Reformulation. Lemma 3 [PROVED].** Let δ = 1−s/s*. Suppose that near s* (i) κδ ≥ c > 0 and (ii) K ≤ p·log(1/δ) + C with p < 1. Then ½κ ≥ e^K − 1 + T ≥ K + T for every s near s*.
- *Proof.* ½κ ≥ c/(2δ). exp(K) ≤ exp(C)·δ^{−p}, and T ≤ log(1+a₀) ≤ L. Since p < 1, c/(2δ) is larger for small δ. ∎
- For V < v_c: c and p equal ½ numerically. For V = v_c: c ≥ 0.143, p = 0.145. For V > v_c the hypothesis fails, since K is bounded. But there κ → +∞ in all tests (7.4), which is sufficient.
- (ii) follows from an upper bound κδ ≤ p′ < 1 near s*. So one two-sided bound c ≤ κ(1−s/s*) ≤ p′ < 1 is enough. This is the statement to prove. A small periodic term does no harm.

20.6 **Attempt at a proof, V < v_c.** Steps: (1) the solution at s = s*(V) converges on the past of its singular point to homogeneous collapse at a rate e^{−ωτ}; (2) the only growing direction there is the shift of the singular point, with rate 2/3; (3) the data curve crosses the threshold with nonzero speed; (4) smooth dependence gives K = ½log(1/δ) + C¹ function, and then (i) and (ii).
- *Known:* no physical mode of this interior has a rate ≥ 1 (COUNTING.md 1.4). The numerical rate 0.66 to 0.67 at k² ≈ 1/3 (COUNTING.md 5.3) agrees with the shift.
- ***First failing line:*** step (1). Nonlinear convergence for general data on [0,V] is not proved, also not for data near homogeneous collapse. Linear stability does not give it for large data.
- *Second open point:* step (3). ds*(V)/dV ≠ 0 is a transversality statement of the same type as κ > 0. For V near v_c the speed tends to 0 (s*(V) − s_c goes like (v_c−V)^{4.36}), so the constants are not uniform in V.
- For V = v_c the same scheme needs the nonlinear stability of the critical solution with one growing mode. That is a known open problem of this project.
- *A proof for data near homogeneous collapse* (steps 1 to 4 local) is a realistic next target. It would give the first proof of both inequalities up to the threshold for an open set of data.

20.7 **Correction to 14.3.** The step "e^{−2K} is C¹ with a simple zero" is supported for V < v_c and refuted numerically for V = v_c. Lemma 3 replaces it. In 11.5 the value ½ is for V < v_c only.

## 21. Not checked in this part

- 21.1 No second reader. Read first: 17.2 (short), 19.1, 20.5.
- 21.2 The searches are local, with 8 to 16 parameters. LOCALV.md is an example where such searches missed a violation.
- 21.3 `cexdata.py` and `advslow.py` use the second-order code. The margins still change by 1 to 3 % at interior labels between the last two grids.
- 21.4 20.3 is an explanation, not a proof. The identification of the limit with homogeneous collapse rests on a → 1/3 only. The profile on the cone was not compared.
- 21.5 The convergence of the forms at V > v_c was tested only on two data and in 7.4.

## 22. Files of this part

lab.py (all labels), cexdata.py, cexpar.py (18.1), advslow.py, advslow2.py, slowref.py (18.2), weaklab.py, weaklab2.py (18.3), cone1.py (17.3), genline.py (19; run with argument Q for the second log), zero.py, a13.py, vc.py, vcref.py, vcf.py (20), with logs and jsonl files of the same names.

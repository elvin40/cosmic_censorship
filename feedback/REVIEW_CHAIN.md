# Referee report on PATH.md, PATHCERT.md, BARRIER.md, and SIGN_D.md (2026-12-29)

One referee. My repairs have no second reader. Scripts and logs: `review_chain/`. Notation is that of each document. [P] = hand proof, [C] = ball arithmetic, [N] = floating point.
"Rate" = growth rate per unit t = −log r_C. H = half period. C = past cone. ⟨a⟩ = mean of μ/(1−μ) on C.

## 1. Verdicts

1.1 **WRONG as written (three items, none changes a main theorem).**
- 1.1.1 SIGN_D 1.8 and 4.1: "for real z more half periods never repair the sign of D". The proof gives this for odd n only. For even n the sign is that of D(z)D(−z). A negative multiplier below −e^{cH} would change it. D(−z) > 0 is a numerical observation (5.3).
- 1.1.2 `pathcert/errprop.py`, damping factor: for the last U-cell the code takes the **maximum** of two lower bounds of K. A lower bound over two cells needs the **minimum**. The step is not justified by Lemma 1. Its effect on the bounds is about 1e−6 in relative size, and the certificate passes with the correct rule (3.4).
- 1.1.3 PATHCERT 5.1: "the error must stay below about 0.05". On the last sub-interval the certificate fails at 0.037 and passes at 0.024 (3.5). The margin is a factor of 4 to 6 in the residuals, not 8.

| Claim | Verdict |
|---|---|
| **1. PATH** 1.1 maximum principle | CORRECT |
| 1.2 a ≤ sup θ² ≤ 4s²M², bound of μ | CORRECT |
| 1.3 O, period, exact periodicity | CORRECT |
| 1.4 existence for sM < 1, convergence to C | CORRECT; contraction in 3.3 and derivative bounds in 4.2.1: CORRECT AFTER REPAIR, written out in 2.4 and 2.6 |
| 1.5 continuity in s, half-period map | CORRECT AFTER REPAIR (center step). Consistent with REVIEW_THREE.md 2.4 |
| 1.6 μ is not monotone in s | CORRECT [N], reproduced |
| **2. PATHCERT** 2.1 tail lemma (3.2) | CORRECT |
| 2.2 error lemma (3.1) | CORRECT |
| 2.3 code | CORRECT AFTER REPAIR (1.1.2, and the two points in 3.3) |
| 2.4 coverage | CORRECT |
| 2.5 change of the barrier, controls | CORRECT. The change is legitimate |
| 2.6 junction at s = 0.4375 | CORRECT |
| **Theorem (i)** | **CORRECT. I certified all 11 boxes again, with ball arithmetic in every cell value, in the recursion, and in the tail** |
| **3. BARRIER** 3.1 energy identity, C_E | CORRECT |
| 3.2 at most one rate above G | CORRECT |
| 3.3 compactness | CORRECT AFTER REPAIR. The space is not Y; the link is in 4.4 |
| 3.4 criterion | CORRECT AFTER REPAIR (multiplicities of zeros, 4.5) |
| 3.5 sum rule | CORRECT |
| 3.6 two table rows | CORRECT [N], also with a second discretization |
| **4. SIGN_D** 4.1 criterion without G | CORRECT |
| 4.2 finite test | CORRECT; numbers reproduced |
| 4.3 product formula | CORRECT AFTER REPAIR; the conclusion for even n is WRONG as written |
| 4.3 G_n ≥ (1+⟨a⟩)/2 | CORRECT |
| 4.4 V h = S/c, formula for ⟨h,S⟩ | CORRECT |
| 4.5 self-similar statement 1.3 of the task (1.6 in the file) | CORRECT, given REVIEW_AMPLITUDE.md and 4.4 below |
| 4.6 no cone: pointwise cones; two rough seeds | CORRECT (the first [P] under its condition, the second [N], same code) |

## 2. PATH.md

2.1 **Maximum principle.** I derived (2.1) and (2.2) from the Einstein equations with Ric = 2dφdφ. Both are correct.
- φ = r⁻¹∫hλdv′ has weights λ/r ≥ 0. Here λ = ½exp∫k ≥ ½.
- On a ray, h_t = a(h − φ), and t increases toward the center. So h = e^{−A}φ_c(v) + ∫aφe^{−A′}dt′. The weights are ≥ 0 because a ≥ 0. a ≥ 0 because g is nondecreasing, so g ≥ its mean ḡ.
- β_σ = a(φ − β) with β = φ_c(u) at the center gives the same for β.
- m′ ≤ e^{−A}m + (1−e^{−A})m′ and A < ∞ give m′ ≤ m. No smallness and no amplitude enter.
- Use of μ < 1: "regular on a closed triangle" means that a is finite there. This is an assumption on the triangle, not on the data. The bound a ≤ 4M² then does not depend on the triangle, so the continuation argument closes. There is no circular step.

2.2 **Mass bound.** r∂_rμ = −μ + (1−μ)θ² gives a_σ = μ_σ/(1−μ)² = (1+a)(θ² − a). a = 0 at the center. At a first point with a > sup θ² the derivative would be negative. So a ≤ sup θ². h and φ lie in one interval of length 2sM, so θ² ≤ 4s²M². μ = a/(1+a) is increasing in a.

2.3 **Labels and period.** The labels are central proper times. The domain u ≤ v < 0 does not contain s. Uniqueness plus the scaling u → e^{−P}u gives exact periodicity for every periodic φ_c.

2.4 **Contraction in 3.3, with constants [P].** Let l = v − u ≤ ε and Φ = sup abs(φ_c′(v)) on the strip. Take the set abs(h − φ_c(v)) ≤ Φl, ½ ≤ λ ≤ 1. Then r ≥ l/2.
- Bounds: abs(θ) ≤ 2Φl, log g ≤ 4Φ²l², k ≤ 5Φ²l, abs(h − φ_c(v)) ≤ (10/3)Φ³l³. For Φε ≤ 1/18 the set is mapped into itself.
- Differences of two elements, δ₁ = sup abs(Δh)/l, δ₂ = sup abs(Δλ): the weights λ/r change by at most 6δ₂/l. So abs(Δθ) ≤ 2δ₁l + 12Φlδ₂, abs(Δlog g) ≤ l²(8Φδ₁ + 60Φ²δ₂), abs(Δk) ≤ l(17.6Φδ₁ + 172Φ²δ₂).
- With δ = max(δ₁/Φ, δ₂): the new δ is at most 150Φ²ε²δ < δ/2. So the map is a contraction.
- Φ = D/abs(v). So c = 1/(18D+1) works for the strip v − u ≤ c·abs(u). ∎

2.5 **Theorem 1.** I checked each step.
- Both identities in 3.4.1 are exact. Near the center the oscillation of φ_c on [u,v] is at most 2.8DR, which is below 4DR.
- 3.4.4: R_U = R − ν on a ray. For R > R*, ν ≤ ½e^{D²/2+M²}(4R)^{M²} < R. So R would increase until the ray label is reached, but R = 0 there. Contradiction. R* ≥ ¼, so the use of (4R) is allowed.
- 3.4.5: ∫a dt = ∫ζ²dt + Δlog κ. Over many periods on C this gives ⟨a⟩ ≤ M². 3.4.6 gives (3.4).

2.6 **Derivative bounds in 4.2.1 [P].** w_t = (1−ρ)w_ξ + (2p−ρ)w + (p/x)_ξ·xθ.
- Go along a ray from the center to larger ξ. The factor is exp(−∫(2p−ρ)), and 2p − ρ = a + O((1+ξ)e^{−ξ}) with a ≥ 0. ξ increases linearly in the mean, because ⟨a⟩ < 1. So all integrals of e^{−ξ} along rays are bounded, and w is bounded.
- ρ_ξ = ρ − p = O(e^{−ξ}). So w_ξ solves the same type of equation. Its source contains (p/x)_ξξ·xθ, which has w but not w_ξ. w_ξξ is treated in the same way.
- Center: p/x and θ/x are averages of the form ∫₀¹sⁿF(sx)ds. x times the third derivative of such an average is bounded by its second derivative and that of F. The factor xθ = O(x²) supplies this x. So φ_c in C³ is sufficient.
- The constants depend on M, D, the C³ norm, sup R_C, and the bound for ∫a on rays. So they are uniform on compact sets of s.

2.7 **Theorem 2.** On the cone U, log ν and a are Lipschitz in σ, and the piece between l = ℓ and C is short. So ν_s − ν_C = (aν/R)𝒟 + O(η)abs(𝒟) + o(1), which is (4.1). dt = (ν/R)dU on C, and U and t have the same period, so the mean of b is ⟨a⟩. The contraction makes the o(1) source harmless for all l. CORRECT.

2.8 **Continuity of the half-period map.** Both repairs prove that 𝓝_s𝒯_s is norm continuous by moving the ray map to an L¹ kernel. Then both use the Volterra (Dyson) series for 𝓝_s𝒫_s. They are the same argument. PATH.md does not treat the center: the kernels x⁻²∫₀^ξ x′(·) are not compact in L¹ as x → 0. REVIEW_THREE.md 2.2.2 supplies the missing line: these terms carry a factor O(x). With it, 4.3.2 is complete. 4.3.3 is correct and does not conflict with REVIEW_THREE.md.

2.9 **Theorem 4.** At s* continuous dependence excludes r → ∞ at finite l. CORRECT.

2.10 **Non-monotonicity [N].** Minimum of μ(s=1) − μ(s=0.9) at fixed (U,V): −0.01782 at 480 and at 960 nodes (l = 22.6, U = 0.81; μ = 0.3057 against 0.2879 at 960). dμ/ds on C at s = 0.8: −0.057 to +0.144 at both resolutions. This uses the author's march code.

2.11 UNCHECKED: 3.2 second item (cited preprint), 5.4.1, 5.4.2, 7.3.

## 3. PATHCERT.md

3.1 **Tail lemma 3.2: CORRECT.** Line by line:
- 3.2.1: φ_σ = h − φ gives abs(φ) ≤ abs(φ₀) + sM₀q for 0 ≤ σ ≤ q. So θ² ≤ T. a_σ ≤ (1+a)T. Then ν ≤ ν₀exp∫₀^q((1+a₀)e^{Tσ}−1)dσ = ν₀e^J, because the integrand is ≥ 0.
- 3.2.2: at fixed V, ∂_l − ∂_U gives ν − R on R. So R₀′ = R₀ − ν₀ + Q₀.
- 3.2.3: at a last crossing R = B on a ray, the one-sided derivative of R − B is ≤ 0. The cone of that point has σ = q(U₂) there, and σ ≤ q before it. So (R−ν)/B ≥ 1 − βe^{J−q}. By (3.1) this exceeds B′/B. Contradiction. At a node of the piecewise linear q both slopes are tested by the code. The argument stays inside the region of existence, because l decreases along the ray.
- The lemma does not use sM < 1. It uses sM only through abs(h) ≤ sM₀. This is why it covers sM ≥ 1.
- 3.2.5: on C the mean of ν/R over a period is 1, so the t-mean of a is the U-mean of aν/R. CORRECT.
- The statement "the check succeeds at some finite l₀ if ⟨a⟩ < 1" is correct: for small q the condition is q′ < β(1−a₀)q − S, and the mean of β(1−a₀) tends to 1 − ⟨a⟩.

3.2 **Error lemma 3.1: CORRECT.** I derived 3.1.1 to 3.1.5 again. All residual signs, the factor e^{2q̄}, and the bound δ₂ are correct. 3.1.6 is correct because h and φ lie between values of sφ_c on [U,V]. The bootstrap closes because each U-cell uses its own cone, and the ray enters only from the next U-cell.

3.3 **Code, read line by line.** `Pl` (integer products, packing, truncation, both error bounds), `dl`, `dU`, `integrate`, `setstart`, the cell bounds, and `tail` are correct. Two more points need one line each:
- 3.3.1 *Real part.* `integrate` uses floor division. So R̃ and Q̃ have a nonzero imaginary part, at most 4.1e−17. The lemmas need real functions. Repair [P]: take real parts. The residuals change only by products of two imaginary parts, below 1e−28. The factor 1 + 1e−10 on residual bounds near 1e−12 covers this.
- 3.3.2 *The constant 1e−12.* A proof: the matrix products add sums of at most 41, 17, and 57 terms. Their relative error is below 1e−13 by the standard bound. The largest phase is kωU < 200, with error below 1e−13. cos(m arccos x), m ≤ 20, has error below 2e−14. The total is below 1e−12. I did not need this argument, because I replaced the evaluation (3.4).

3.4 **Recomputation in ball arithmetic [C]** (`rigor.py`, `cover.sh`, table by `cmp.py`). I did it for all 11 boxes, not for two.
- Every value of a polynomial on a cell is computed from the integer coefficients with python-flint at 128 bits. The author's float value differs by at most 1.9e−15 times the coefficient norm (assumed: 1e−12).
- The recursion of Lemma 1 is written again from the text of 3.1, with arb numbers and outward rounding, and with the correct minimum in the last cell.
- The author's `tail` (already in ball arithmetic) gets my error bounds.
- sup abs(φ_c) and sup abs(φ_c′) in ball arithmetic: 2.18255 and 3.35666. Both are below the values used.

| s | bound for log(Q/Q̃), mine | author, stored | R_C ≤ | ⟨a⟩ ≤ |
|---|---|---|---|---|
| 0.4375–0.5 | 1.366e−8 | 1.366e−8 | 0.6120 | 0.3275 |
| 0.5–0.5625 | 5.691e−8 | 5.691e−8 | 0.6571 | 0.4158 |
| 0.5625–0.625 | 2.741e−7 | 2.741e−7 | 0.7173 | 0.5270 |
| 0.625–0.6875 | 3.776e−6 | 3.776e−6 | 0.7918 | 0.5451 |
| 0.6875–0.75 | 2.224e−5 | 2.224e−5 | 0.8927 | 0.6562 |
| 0.75–0.8125 | 2.012e−4 | 2.012e−4 | 1.0158 | 0.6827 |
| 0.8125–0.875 | 2.876e−4 | 2.876e−4 | 1.1765 | 0.8281 |
| 0.875–0.90625 | 6.457e−4 | 6.457e−4 | 1.2512 | 0.6259 |
| 0.90625–0.9375 | 1.290e−3 | 1.290e−3 | 1.3493 | 0.6579 |
| 0.9375–0.96875 | 2.749e−3 | 2.749e−3 | 1.4575 | 0.6957 |
| 0.96875–1 | 5.900e−3 | 5.900e−3 | 1.5769 | 0.7464 |

- All bounds agree within a relative difference of 5e−6. Mine are larger. The cause is 1.1.2: with the rule of `errprop.py` put into my code, the two recursions agree within 4e−8, and the author's bounds are then the larger ones (`lastcell.py`).
- What remains in double precision: sums of nonnegative numbers with at most about 4·10⁴ terms, multiplied by 1 + 1e−10, and the conversion of 80-bit integers. The relative error is below 1e−11 by the standard bound. This is a proof, given IEEE arithmetic.

3.5 **Is the double-precision propagation acceptable?** For a claimed computer-assisted theorem: not as submitted. The assumption on numpy exp and expm1 is not documented by numpy, the constant 1e−12 was an estimate, and 1.1.2 was an error of logic that rounding factors do not cover. As evidence it was sound: the result does not change.
- Margin on [0.9921875, 1] (`margin.py`): the factor per step can rise from 1 + 1e−10 to 1 + 1e−3, and the certificate still passes (⟨a⟩ ≤ 0.790). So a rounding failure would need errors about 10⁹ times larger than those of double precision.
- All residuals can be multiplied by 4 (log error 0.024, ⟨a⟩ ≤ 0.834). At 6 (0.037) the tail refuses.
- Without any damping it passes (0.0083, ⟨a⟩ ≤ 0.757).
- **With `rigor.py` the claim no longer depends on this question.** A published version should use the recursion of `rigor.py` and state 3.3.1.

3.6 **Coverage.** The endpoints are dyadic, and I compared them as exact rationals: 44 sub-intervals, each starts where the last one ends, from 7/16 to 1. s is a polynomial variable with exact linear initial data. Terms above degree 8 in s go into the residual bound, which is a supremum over the whole box. Inside each sub-interval the cell values add sup abs(∂_s) times the half width. CORRECT.

3.7 **Refused box and the change of the barrier.** Lemma 2 allows every positive periodic piecewise C¹ function q. The code tests exactly (3.1) and (3.2) for the q that it is given. The change only offers six functions q instead of one. (3.1) is unchanged. So the change is legitimate.
- I also built q in another way (periodic solution of a different equation, two reserves) and tested it with my own code for (3.1) and (3.2). It passes on 9 of 11 boxes, with ⟨a⟩ ≤ 0.332 to 0.805. On [0.75, 0.875] some sub-intervals are refused with my two reserves. The author's q passes there. This shows a small reserve in l₀ on these boxes and not an error.
- The stored reserve on [0.5, 0.5625] is 2·10⁻⁴ of S. It is a ball-arithmetic inequality, so it is sufficient.

3.8 **Negative controls.** I ran all eight cases again. Cases 1, 2, 3, 4, 5, and 7 are refused at the same step as in `neg.log`. Cases 0 and 6 pass.

3.9 **Junction.** 0.4375·2.183166 = 0.95514 < 1, and φ_c alternates, so M = sup abs(φ_c). PATH.md 3.4 gives ⟨a⟩ ≤ 0.9123 at s = 0.4375. There is no gap.

## 4. BARRIER.md

4.1 **Energy identity: CORRECT.** I derived (2.1) and (2.2) again. (γ² − γx)_x = 2γp − γ − γm, so the transport part gives −γp + ½γ(1+m), and the source gives γp. The boundary term at C contains (γ−x)Θ², which is 0 for smooth Θ. The identity extends to E by density. γ returns after H, so ‖𝒫₀‖ ≤ e^{C_E H}.
- At x = 1 the bracket is 1 + a. So **C_E ≥ (1+⟨a⟩)/2 always.** This is used below.

4.2 **Counting by G: CORRECT.** Weyl's inequality holds for the discrete eigenvalues of a bounded operator. The essential radius is at most lim s_n ≤ s₂.

4.3 **Compactness: CORRECT AFTER REPAIR.**
- Class (B) must include ⟨a⟩ < 1. Then along rays abs(w) ≤ Ce^{−bξ} with b = min(⟨a⟩/(1−⟨a⟩), 1−).
- For ‖Θ‖ ≤ 1, θ/y is bounded, so Ġ₁ and ṁ are O(x^{1/2}) and equicontinuous. γ̇ = O(1−x). γ̇θ_x is O((1−x)^b). So the image is bounded. Evaluation at a point is then a bounded functional, uniformly in x. (The image is S, and the norm uses S minus its mean over [0,x], which is also bounded.) This gives a kernel with sup_x∫k²dy < ∞, and so the Hilbert–Schmidt property.
- "A strong integral of compact operators is compact" is true but not elementary. Here it is not necessary: the Hilbert–Schmidt norm of the integral is at most the integral of the norms.

4.4 **The two spaces.** E (norm ∫γΘ²dx) is not Y. The document does not connect them. **Lemma [P].** Let 0 < δ < ½. For abs(z) > e^{C_E H}, z is a multiplier in E exactly when it is one in Y, with the same generalized eigenspace.
- *Y in E.* abs(W) ≤ Ke^{δξ} gives abs(Θ) ≤ CKe^{δξ}, and ∫e^{2δξ−ξ}dξ < ∞.
- *E in Y, step 1.* Let Y₂ be the space with norm² = ∫e^{−2δξ}W²dξ. Y₂ lies in E. For Θ in E the image S = 𝓜f has S_ξ in Y₂: the terms with ṁ_x contain (1−x)Θ times a bounded factor, and ∫(1−x)²Θ²dξ = ∫(1−x)Θ²dx. The terms ṁ/x and Ġ₁/x are in L² near the center by Hardy's inequality. The terms with h_xx are bounded, because w and w_ξ are bounded and γ̇ = O(1−x).
- *Step 2.* On Y₂ the local rate at large ξ is ⟨a⟩ + δ(1−⟨a⟩), which is below (1+⟨a⟩)/2 ≤ C_E. The nonlocal part of 𝒫₀ is compact there. An eigenfunction of 𝒫₀ in Y₂ is in E, so its rate is at most C_E. So z − 𝒫₀ is invertible on Y₂.
- *Step 3.* f = (z−𝒫₀)⁻¹(𝒫−𝒫₀)f. The right side is in Y₂, and the solution in E is unique. So f is in Y₂. Then Θ is continuous with abs(Θ) ≤ Ce^{δξ}. The same three steps with sup norms give f in Y. Generalized eigenfunctions follow by induction. ∎
- **Consequences.** Above C_E the results in E and Y count the same multipliers. The continuity in s that BARRIER 1.7 assumes is then given by REVIEW_THREE.md 2.4.
- *Translation.* For a rough interior its Θ is of size (1−x)^{ε₁−1}, ε₁ = ⟨a⟩/(1−⟨a⟩). It is in E only if ⟨a⟩ > 1/3. Then its rate 1−⟨a⟩ is below (1+⟨a⟩)/2 ≤ C_E. For a smooth interior it is in E always.
- So the condition c > 1−⟨a⟩ is needed only for smooth interiors with ⟨a⟩ < 1/3. For ⟨a⟩ ≥ 1/3 it follows from c > C_E. At the control k² = 1/3 the two numbers are equal (2/3).

4.5 **Criterion: CORRECT AFTER REPAIR.**
- V_z is Hilbert–Schmidt, because ‖V_z‖² = ∫∫‖M(t)𝒢(t,s)‖²dtds with 𝒢 = the bounded solution operator. As abs(z) → ∞ it converges in this norm to a Volterra operator, which has no nonzero eigenvalue. So D(∞) = det₂(1 − Volterra) = 1. The text of 3.2 ("not zero") is weaker than 3.5 ("= 1"); the second is right.
- *Missing: the order of a zero of D equals the algebraic multiplicity.* Repair [P]. First let M have finite rank. Let 𝒫_ε be the map with coupling ε. The ε-derivatives of log det(1−εV_z) and of log det[(z−𝒫_ε)(z−𝒫₀)⁻¹] are both −∫tr(M(s)·U_ε(s,0)(z−𝒫_ε)⁻¹U_ε(H,s))ds, up to the reflection. (On the diagonal of the kernel of V_z the limit from below is taken; another convention changes only the analytic factor.) So D = det[(z−𝒫)(z−𝒫₀)⁻¹]·exp(analytic function that is real for real z), and the orders are right. For general M take finite-rank M_n → M in Hilbert–Schmidt norm. D_n → D locally uniformly, and 𝒫_n → 𝒫 in norm. Hurwitz's theorem and the continuity of spectral projections give the orders. ∎
- Parity: nonreal κ come in pairs with a positive factor abs(1−κ)²e^{2Re κ}. So sign D(R) = (−1)ⁿ, n = number of real κ > 1. D < 0 at R and D → 1 give a real zero above R. By 4.2 it is the only multiplier outside. So "exactly one, real, positive, simple" follows.
- Growth from smooth data: smooth Θ with compact support in (0,1) are dense in L². For them δh and δφ are both constant near C. So the perturbation is supported inside C up to the constant shift. CORRECT. This is simpler than in Y.

4.6 **Sum rule: CORRECT.** Jensen's formula in 1/z with D(∞) = 1. abs((1−κ)e^κ) ≤ e^{abs(κ)²/2} and Σabs(κ_j)² ≤ ‖V‖².

4.7 **2.3 (variation bound): CORRECT**, including ρ_ξ = ρ − p and x∂_x log(p/x) = θ²/μ − 3.

4.8 **Two table rows [N].** Column "second" is my own discretization (`lin.py`): polynomials in x, generator by complex step of the nonlinear equation. Only the background h(t,x) comes from the author's march.

| background | code, step or degree | r₁ | G | C_E | D at 1.01G |
|---|---|---|---|---|---|
| threshold | author, 0.05 / 0.03 | 2.643 / 2.659 | 2.241 / 2.271 | 1.07 | −0.875 / −0.835 |
| threshold | second, 24 / 32 | 2.679 / 2.673 | 2.278 / 2.282 | 1.069 | −0.874 / −0.836 |
| k² = 1/3 | author, 0.05 / 0.03 | 0.667 | 0.741 / 0.745 | 0.67 | +0.150 / +0.155 |
| k² = 1/3 | second, 24 / 32 | 0.6667 | 0.722 / 0.726 | 0.667 | +0.117 / +0.123 |

- G from any finite basis is a lower bound. A proof of uniqueness needs an upper bound of s₁s₂.

4.9 UNCHECKED: 4.2, 4.3 except the second rate at s = 1, 4.4, and the statistics on rough interiors.

## 5. SIGN_D.md

5.1 **Criterion without G: CORRECT.** For abs(z) > e^{cH} ≥ e^{C_E H}, D is analytic. D(e^{cH}) < 0 and D(∞) = 1 give a real zero z* **strictly** above e^{cH}. So its rate is strictly above c ≥ 1−⟨a⟩, and the equality case is harmless. There can be 1, 3, … multipliers on the positive axis above c, and others elsewhere. Each has a rate above both symmetry rates, so none is a symmetry. The converse is correct: near a simple zero D is negative on one side.
- For rough interiors the condition c ≥ 1−⟨a⟩ is not needed (4.4). The table in 2.2 uses this for s = 0.5 without a statement: there c₀ = 0.69 < 1−⟨a⟩ = 0.736.
- Second discretization, D as matrix quotient at c₀ (steps as in 4.8): threshold −8.7 / −7.6, k² = 0.57613 −0.433 / −0.431, k² = 0.69688 −0.393 / −0.388, control +0.027 / +0.027. The signs agree with the file. The values differ from −118 because det₂ has an extra positive factor.
- n = 5 at c = 0.94: real κ = 3.324 and 1.104 at two steps. At c = 1.2 only 1.808 is above 1. So 1.5 is correctly refuted [N, author's code].

5.2 **Finite test: CORRECT.** Without zeros outside, g(ζ) = log D(R/ζ) is analytic, g(0) = 0, Re g ≤ L. Carathéodory's inequality gives abs(g_k) ≤ 2L. "2L·R^k" is right.
- Numbers, author's code, step 0.05: coefficients divided by R^k are −12.7, −106, −1028 against 2L = 185. The control has at most 0.17 against 2L = 2.2.
- Second code (matrix quotient, not det₂): −1224 / −1189 at k = 3. The main term is −(z₁/R)³/3 = −1194.
- L is computed on 21 points of the circle and on spline data. So it is not an upper bound. A proof needs a true upper bound of ‖V_z‖.
- The test needs the flow over three half periods. It is a rigorous way to detect a multiplier. It is not a lower bound from the background.

5.3 **Product formula: CORRECT AFTER REPAIR.** The proof uses D = det(z−𝒫)/det(z−𝒫₀). The file defines D by det₂. For det₂ the formula is also exact [P]: on [0,nH] the operator commutes with the shift by one half period (with reflection). The n-th power of this shift is zⁿ times the identity. So the space splits into n parts with factors ωz, V is the direct sum of the V_{ωz}, and det₂ is multiplicative.
- Correct conclusion: for real z > 0, sign D_n(zⁿ) = sign D(z) for odd n, and sign D(z)·sign D(−z) for even n. "Never repair the sign" is proved for odd n. For even n it needs an even number of multipliers below −z.

5.4 **G_n bound: CORRECT.** For a bump at 1−x ~ δ, Θ grows by e^{⟨a⟩nH}, and the width by e^{(1−⟨a⟩)nH}. The norm² in E_β scales like width^{1−β}. The bumps tend weakly to 0, and 𝒫ⁿ − 𝒫₀ⁿ is compact also in E_β for β < 1. So the essential norm is at least this value, and s₁ ≥ s₂ ≥ essential norm. For β = 0 this is (1+⟨a⟩)/2.

5.5 **Identities: CORRECT.** h solves the test-field equation, so (∂_t + c − 𝒯)h = ch and V h = S/c. For ⟨h,S⟩ I derived both terms again. The first is ½∫γ²ṁθ²dx/x. The second is ½∬K′K′Λ(min)dxdy = ½∫(ṁ/x)[K(1)² − (K(1)−K(x))²]dx. ṁ ≥ 0 for f = h, because Ġ₁ = 2∫θ²dy/y increases.

5.6 **Self-similar statement: CORRECT, and consistent with REVIEW_AMPLITUDE.md.** γ_t = 0 and m ≤ k² give C_E = (1+k²)/2 < 1. For c ≥ 1 a multiplier in E is in Y (4.4), so it is bounded at C and belongs to the scalar equation. That equation is self-adjoint, so these rates are real and simple. The refereed theorem gives 1 < λ₁ < 2 for each smooth interior with 0 < k² < 1, k² ≠ 1/3. A number c in [1, λ₁) above all other rates exists. Then D(e^c) < 0. This is a restatement of the known theorem and not a new proof of growth.

5.7 **No-cone statements.** 6.1: CORRECT. (p/x)_ξ = e^{−ξ}(θ₀²(1+a) − 3a)(1+o(1)) is right, and the response −σ(ξ₁)e^{A−ξ}J has the right factor. Bumps of both signs exist at arbitrarily large ξ₁, so one far ξ gets both signs. The condition J ≠ 0 is needed.
- 6.2.2: the Krein–Rutman argument is correct. Dominant eigenvalues, two steps: seed 16 at c = 1.0: 0.378 ± 0.210i / 0.381 ± 0.206i; seed 8 at c = 0.95: 0.690 ± 0.277i / 0.693 ± 0.274i. The next one has modulus 0.20 and 0.47. [N, author's code; no second code, because my polynomials do not resolve rough interiors.]

5.8 **5.1 of the file (weak limit).** V_z is defined there on E, where c ≥ C_E ≥ ½ is required, but the statement uses c < 2⟨a⟩. In Y there is no det₂. The parity statement can be read with the Leray–Schauder index of 1 − V_z. The file does not say this. UNCHECKED in detail.

5.9 UNCHECKED: 3.4, 4.3 (table), 6.2.1, 6.2.3, Sections 7 and 8.

## 6. What the chain proves

6.1 **Combined theorem.** Let φ_c be the 5-harmonic central field of PATHCERT.md 1.2, with half period H = π·65536/119513.
- (a) For every s in (0,1] the central field sφ_c has a unique interior up to C. It is alternating periodic with half period H. It has no trapped sphere: μ ≤ 4s²M₀²/(1+4s²M₀²) < 0.951. R_C ≤ 1.577 for s ≥ 0.4375 and is bounded for s below. ⟨a_s⟩ ≤ 0.829 for s ≥ 0.4375 and ⟨a_s⟩ ≤ s²M₀² ≤ 0.913 below. **[Proved: hand proofs plus ball arithmetic.]**
- (b) On every [s₀,1], s₀ > 0, the path satisfies (A1) and (A1′) of REVIEW_THREE.md 2.1. For small s₀ it satisfies (A2). **[Proved.]**
- (c) For small s the interior has a growing smooth perturbation that is not a symmetry, with rate 2⟨a⟩(1+O(s²)). **[Proved; no explicit bound on s.]**
- (d) *Conditional.* Let c(s) be continuous, c(s) > ⟨a_s⟩, c(s₀) < 2⟨a_{s₀}⟩(1−C₀′s₀²), and let no multiplier in Y have modulus e^{c(s)H}. Then for every s in [s₀,1], 𝒫_s has exactly one multiplier above e^{c(s)H}. It is real, positive, and simple.
- (e) *Conditional, one s at a time.* If D(e^{cH}) < 0 for one c ≥ C_E(s) (and c ≥ 1−⟨a_s⟩ if the interior is smooth at C), the interior sφ_c has a growing smooth perturbation supported inside C that is not a symmetry.

6.2 **Hypotheses of the continuation theorem for this field.**

| hypothesis | status |
|---|---|
| (A1) regularity, 1−μ bounded below, continuity in s | established |
| (A1′) ⟨a_s⟩ < 1 | established |
| (A2) weak end | established for small s₀, not explicit |
| (A3) a barrier without crossing | **open**. Samples only |
| (A4) smooth at C at s = 1 | **not established, and I expect it to be false.** The field is 0.0043 away from the tuned threshold field. (A4) is not needed for (d); it is needed for the conclusion about a smooth interior |

6.3 **Samples for this field [N]** (`field.py`, author's map code, steps 0.05 / 0.035).

| s | ⟨a⟩ | r₁ | C_E | D at 1.02C_E |
|---|---|---|---|---|
| 0.45 | 0.225 | 0.585 / 0.585 | 0.644 | +0.161 / +0.161 |
| 0.5 | 0.264 | 0.729 / 0.729 | 0.677 | −0.093 / −0.094 |
| 0.7 | 0.375 | 1.424 / 1.426 | 0.831 | −2.06 / −2.07 |
| 0.9 | 0.394 | 2.221 / 2.237 | 0.994 | −6.6 / −6.8 |
| 1 | 0.386 | 2.643 / 2.650 | 1.07 | −8.0 / −8.1 |

- So (e) can apply for s ≥ 0.5. Below that the criterion in E gives nothing, although r₁ > 0.

6.4 **Status of the open lemma.** The lemma (every smooth alternating echoing interior has a growing smooth perturbation that is not a symmetry) stays open: no lower bound for the growth rate is proved for any strong alternating interior, neither for the explicit field nor for the threshold solution. The chain removes the existence question for one explicit path and reduces the growth question for a single interior to the sign of one real number.

## 7. Weakest points

- 7.1 In the whole chain: nothing bounds a growth rate from below at strong field. All signs of D are floating-point results.
- 7.2 In PATHCERT.md: the hand part (Lemmas 1 and 2, and PATH.md 3.1 to 3.3). The arithmetic is now the stronger part. My recomputation uses the author's integer polynomials, their exact residuals, the cell bounds for derivatives, and the arb function `tail`. I read this code. I did not write it again. The author's test with mpmath at 4 points supports the residuals.
- 7.3 In BARRIER.md: compactness and class (B) for interiors that are rough at C, and my lemma 4.4, which has no second reader.

## 8. Not checked

- 8.1 The items marked UNCHECKED in 2.11, 4.9, 5.8, and 5.9.
- 8.2 The literature. Weyl's inequality, Carathéodory's inequality, Hurwitz's theorem, Jensen's formula, and the Krein–Rutman theorem are used from memory.
- 8.3 The residuals were not recomputed with a second implementation. The `iv`, `bound`, and `march` controls were read in the logs and not run again.
- 8.4 An independent code for rough interiors (5.7, 6.3). There the map code is the author's.
- 8.5 Theorem B and Lemma B of FEEDBACK.md, used in PATH.md 5.2. They are not needed for 6.1.

## 9. Scripts (`review_chain/`)

rigor.py and cover.sh (3.4; run with `../pathcert/.venv/bin/python`), cmp.py (table 3.4 and coverage), margin.py (3.5), lastcell.py (1.1.2), lin.py (4.8, 5.1, 5.2), rep.py (author's code on selected rows), field.py (6.3). Logs and json files are in `review_chain/out/`. out/coarse/ has my first run of one box, with a needlessly weaker bound in one term; it also passed. The run of 2.10 was a short inline script that imports `path/s1.py`; the script is not stored.

# The inequality on one cone: attack, proof for A ≤ 0.0165, and why K₂ alone is not enough (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts: `onecone/`.
Labels: PROVED (all steps are here or in a cited section), EXACT (rational arithmetic by computer), NUMERICAL (double precision, not certified), REFUTED, OPEN.

## 1. Results

(I) is Conjecture (I) of ALLORDER.md 6.1: **k(1−G) + DG[X] > 0 for every nonconstant h ∈ C¹([0,1]) with G = K₂ + S ≤ 1.**

| no. | statement | label |
|---|---|---|
| 1.1 | (I) for all fields with G ≤ 1. | **OPEN.** Not proved, not refuted |
| 1.2 | **Theorem 1.** (I) holds on every cone with A(1) = ∫θ²dr/r ≤ 0.0165. No condition on G is needed. The old range was 1.79·10⁻⁴. | PROVED, with one EXACT certificate |
| 1.3 | **Corollary.** If V·sup abs(h′) ≤ 0.36, then W ≥ K₂ + S at arrival. The old constant was 0.037. | PROVED |
| 1.4 | No violation of (I) was found, also not in the data class that refuted another inequality today (3.4). Smallest value of (left side)/(kG): **0.259**. | NUMERICAL |
| 1.5 | The margin does **not** grow with A. At A = 13.8 and at A = 100 the minimum is 0.261. This corrects ALLORDER.md 6.3. | NUMERICAL, two codes |
| 1.6 | **Lemma 1.** Φ ≥ (3/20)κE + (1/5)E² for the quartic part Φ. Before: κE/60 + E²/400. | PROVED, EXACT |
| 1.7 | **Exact form** I₀ = ∫𝗀P′𝒦 ds, where 𝒦(s) is a quadratic form in h without the metric factor (2.3). | PROVED, checked |
| 1.8 | The version with K₂ alone fails at every size: for each κ₀ > 0 there is a profile with K₂ ≤ κ₀ and k + DK₂[X] < 0. | REFUTED (Section 5) |
| 1.9 | (M) at n = 2: the coefficient of a₁a₂ in W is ≥ (1/30)K₂(f₁)K₂(f₂). | PROVED earlier (W4_PROOF.md, Theorem C). I ran the exact check again, and it passes |

1.10 Consequence of 1.8: the term S in G is essential. A proof of (I) for strong fields must use the bound on S.

## 2. Explicit form of (I)

2.1 **Variables** (ALLORDER.md 2.2). d = v/(1−v) ∈ [0,∞), γ(d) = (1−v)(h(v) − mean of h on [v,1]).
 J = ∫₀^dγ, U = J/d, 𝖡 = ∫₀^dJ, N = ∫₀^dJ², S₁ = ∫₀^dτγ², S₂ = ∫₀^dτ²γ², P′ = (γ−U)², P(0) = 0, e = ∫_d^∞γ².
 E = e(0), κ = K₂ = ∫₀^∞τγ², E₂ = ∫₀^∞e² = 2S, 𝗀 = exp∫₀^dP′(1+1/τ)dτ, Q = ∫₀^d𝗀P′, ε = 𝗀_∞ − 1, A = log 𝗀_∞.

2.2 **(I) is this inequality for one function γ** (ALLORDER.md 3.2, 3.3, multiplied by ḡ₁ > 0). If κ + ½E₂ ≤ 1, then
 (2.1) I = I₀ − κQ_∞ − ½E²(𝗀_∞−Q_∞) + ½E₂(𝗀_∞−2Q_∞) + ∫₀^∞Qd^{−2}𝒬_e dd > 0,
 𝒬_e(d) = ∫₀^de(τ)[(1+d)²P′(d) + (1+τ)²γ(τ)² − (U(d)+J(τ))²]dτ.

2.3 **New form of I₀ [PROVED].**
 (2.2) **I₀ = ∫₀^∞𝗀P′𝒦 ds**,
 𝒦(s) = 5e + 2n + 2R + 3J²/s + sb² − 3∫_s^∞b² + (2S₁+S₂)/s + J² − N/s,
 with n = ∫_s^∞τγ², R = ∫_s^∞P′/τ, b = 𝖡/d².
- *Proof.* In ALLORDER.md (3.2) write Q(d) = ∫₀^d𝗀P′ and exchange the integrals. Then I₀ = ∫𝗀P′{ℒ + J² − N/s + 2F}, ℒ = e + J²/s, and F(s) = ∫_s^∞[P′(1+1/d) + d^{−2}(S₁−U𝖡) + ½(dγ²+S₂d^{−2})]dd.
- ∫_s^∞P′ = ℒ. ∫_s^∞S₁d^{−2} = S₁/s + e. ∫_s^∞S₂d^{−2} = S₂/s + n. Since U𝖡/d² = ½(𝖡²d^{−3})′ + (3/2)b², ∫_s^∞U𝖡d^{−2} = −½sb² + (3/2)∫_s^∞b². ∎
- So I₀ is linear in the measure 𝗀P′ds. All of I has this form: I = ½(E₂−E²) + ∫𝗀P′M ds, M = 𝒦 − κ + ½E₂(1/s−1) + ∫_s^∞d^{−2}(𝒬_e−½E²)dd.

2.4 **Checks [NUMERICAL]** (`core.py`, `cmp.py`). (2.2) and ALLORDER.md (3.2) agree to about 1e−5 for four profiles. (2.1) agrees with `allorder/zform.py` and `allorder/onecone.py`. It also agrees with a separate quadrature in h (`simple.py`) up to A = 2.9·10⁵. Example: for h = 4exp(−25x²) all three codes give 6.5206 for (left side)/(kG).

## 3. Search for a counterexample [NUMERICAL]

3.1 **Method** (`attack.py`). About 50 to 100 free values of dγ on a logarithmic grid (8 per decade), gradient by automatic differentiation, L-BFGS, 14 to 24 starts of six types per case (concentrated, oscillating, power laws, steps, noise, several pulses). The amplitude is set exactly by G. A lower bound on A is imposed by a penalty. The integral over s is taken against d𝗀, so it stays accurate when 𝗀 grows by e^{1000} in one cell. Each reported minimum is evaluated again on a finer grid.

3.2 **Smallest value of (left side of (I))/(kG)**, G = 1, general class:

| scales d of the free part | lower bound on A | minimum |
|---|---|---|
| 10⁻² to 10⁵ | none | 0.266 |
| 10⁻⁴ to 10³ | none | 0.337 |
| 10⁻⁴ to 10³ | 1; 10; 10³; 10⁵ | 0.492; 0.468; 0.499; 0.823 |
| 10⁻⁶ to 10 | 10³ | 0.373 (at A = 1.5·10⁶) |
| 10⁻⁹ to 10 | 10³; 10⁷ | 0.670; 0.666 (at A = 6·10¹¹; 10¹³) |

These local searches do not find the true minimum for large A, see 3.4.

3.3 **False violations.** My first runs gave values of −6·10⁷. The cause was the first grid cell: the formula took e as constant there, and nearly all energy of those profiles was in that cell. Other negative values came from the cancellation of ½E² on deep grids. After both corrections no violation remains.

### 3.4 The data class of LOCALV.md: slow profile over many scales, and one later pulse of opposite sign

3.4.1 **Data** (`slowpulse.py`, `slowpulse2.py`). θ is constant in log r down to r = ε, with ε between 1e−9 and 1e−120. Later parts are free. I use θ as the unknown, since γ = β − ∫_d^∞β/τ, β = θ/(1+d), is stable. The threshold values of A in LOCALV.md are 13.8 and 30.5.

3.4.2 **The explicit data satisfy (I) with a large margin.** Cases: data P and Q of LOCALV.md 2.4 (B = 1, −1, −3), their directions (B = −35, −87), narrow pulses as in LOCALV.md 2.2, and the four profiles of `localv/prof.json` with their directions and seven combinations each.
- With the original amplitude and G ≤ 1, (left side)/(kG) ≥ 13.9 in all cases. With the amplitude scaled to G = 1 it is ≥ 8.8. (A narrow pulse with G = 1.73, outside the hypothesis, gives 7.8.)
- The reason: this energy is near the center, and there k is much larger than kG.
- For `prof.json` at G = 1 the second code overflows if A > 700. Those entries were not evaluated.

3.4.3 **Optimizer inside the class.** 14 starts per case, then 140 s of random perturbation and new minimization from the best profiles. Knots: 6 to 16 per decade.

| ε | free scales d | G | A | minimum, first code | second code |
|---|---|---|---|---|---|
| 6e−27 | 10⁻⁶ to 10⁴ | 1 | 13.8 | **0.2610** | 0.2610 |
| 4e−59 | 10⁻⁶ to 10⁴ | 1 | 100 | **0.2612** | 0.2613 |
| 4e−59 | 10⁻³ to 10⁵ | 1 | 30.5 | 0.2855 | 0.2856 |
| 4e−59 | 10⁻⁹ to 10³ | 0.3 | 33 | 0.2700 | 0.2701 |
| 1e−120 | 10⁻⁵ to 10³ | 1 | 300 | 0.2688 | 0.2689 |
| 4e−59 | 10⁻⁵ to 10³ | 1 | 1000 | 0.2701 | overflow |
| 1e−9 | 10⁻³ to 10⁸ | 1 | 8e−6 | **0.2591** | not run |
| 1e−9 | 10⁻³ to 10¹² | 1; 0.3; 0.01 | < 1e−4 | 0.2592; 0.2593; 0.2593 | not run |

First code: `core.py`, variable γ. Second code: `allorder/onecone.py`, variable h on [0,1], 32000 points (`slowpulse3.py`).

3.4.4 **Result. (I) is not violated in this class.** But the class changes the picture:
- The earlier statement "strong fields have a larger margin" (ALLORDER.md 6.3) is wrong if A measures the strength.
- *Structure of the minimizers* (`inspect_min.py`). A slow inner part makes A large. The outer part is the weak-field minimizer: it lies near the last ray (d ≈ 10³), and its own A is 0.002. The two parts almost do not interact. If the inner part below d = 10⁻² is removed, the ratio changes only from 0.2610 to 0.2608.
- So the minimum over all strengths that I found is the weak-field value, about 0.259. It does not decrease between 11 and 15 decades. There Lemma 1 gives the sign.
- A pulse of opposite sign next to the slow part does not lower the value.

3.4.5 **Evolved data.** No evolved data were used, so the grid rule of RAYMEAN.md 13.4 (last cell below one tenth of the relative distance to the threshold) does not enter. It is necessary if (I) is tested along solutions near the threshold.

## 4. Theorem 1

4.1 **Statement.** Let h ∈ C¹([0,1]) be nonconstant with A(1) ≤ A₀ = 0.0165. Then k(1−G) + DG[X] > 0, G = K₂ + S.

4.2 **Lemma 1 [PROVED, EXACT].** Let Φ = I₀(𝗀=1) − κE − ½E² + ½E₂ (ALLORDER.md 3.4). Then Φ ≥ (3/20)κE + (1/5)E².
- *Proof.* The storage function method of W4_PROOF.md 4.2 to 4.4 with μ = 1 and another function V. The coefficient of ES₁ gives 3/20. The limits of the monomials P² and e² give 1/5. V and all Gram matrices are in `qcert_1_3o20_1o5.json`. `verify_onecone.py` checks the polynomial identity and all pivots in rational arithmetic, without the code that found them. ∎

4.3 **Lemma 2 [PROVED].** 5e + 2n + 2R + 3J²/s + sb² − 3∫_s^∞b² + 2S₁/s ≥ 0. So 𝒦 ≥ J² − N/s + S₂/s.
- *Proof.* (db²)′ = 2Ub − 3b² gives 3∫_s^∞b² = sb² + 2∫_s^∞Ub. By Cauchy–Schwarz (∫₀^sτγ)² ≤ ½s²S₁, so S₁ ≥ 2(J−𝖡/s)².
- Put r = 1/s, g = sγ, y = 𝖡/s, V = (5/2)J² + (2/5)y², V̇ = s·dV/ds = 5Jg + (4/5)y(J−y). Then rV(s) = −∫_s^∞(rV)′.
- Write 5e + 2n + 2R − 2∫Ub = −rV + ∫_s^∞(integrand). The integrand is r times
 2g² + 5rg² + 2r²(g−J)² − 2rJy − r(V̇−V).
 Since 2g² + 2r²(g−J)² ≥ −2rg(g−J), this is at least r times the form 5g² − 2g(g−J) − 2Jy − V̇ + V. The form is positive definite, with matrix [[3,−3/2,0],[−3/2,5/2,−7/5],[0,−7/5,6/5]].
- What remains is r[3J² + 4(J−y)² − V]. It is positive definite, with matrix [[9/2,−4],[−4,18/5]]. ∎

4.4 **Lemma 3 [PROVED].** ∫P′(κ−𝒦)₊ds ≤ 7κE.
- *Proof.* Let j(τ) = ∫_τ^sγ and q = S₂/s ≤ S₁. Then N/s − J² = s^{−1}∫₀^sj² − 2J s^{−1}∫₀^sj. Here j² ≤ S₁(s)log(s/τ), so s^{−1}∫₀^sj² ≤ S₁. Also abs(∫₀^sj) = abs(∫₀^sτγ) ≤ s·q^{1/2}.
- So N/s − J² − q ≤ S₁ − q + 2abs(J)q^{1/2} ≤ S₁ + J²/3 + 2q ≤ 3κ + J²/3. With Lemma 2, (κ−𝒦)₊ ≤ 4κ + J²/3.
- ∫P′J² = ∫J²γ² + ½∫J⁴s^{−2}, because ∫2J³γ/s = ½∫J⁴s^{−2}. By ALLORDER.md 2.4, ∫J²γ² ≤ κE and ∫J⁴s^{−2} ≤ 16κE. So ∫P′J² ≤ 9κE. The sum is 4 + 3 = 7. ∎

4.5 **Lemma 4 [PROVED].** For each δ > 0, ∫Qd^{−2}𝒬_e ≥ −(1+ε)A[4(½+δ)E² + (1+1/δ)κE].
- *Proof.* 0 ≤ Q ≤ (1+ε)P. Drop (1+d)²P′ and use (1+τ)² ≥ 1. ∫₀^deγ² = ½(E²−e²) ≥ ½E(E−e) ≥ ½EJ²/d, since E − e = P + J²/d.
- (U+J)² ≤ (1+δ)U² + (1+1/δ)J², and ∫₀^de ≤ dE. So 𝒬_e ≥ −(½+δ)EJ²/d − (1+1/δ)∫₀^deJ².
- First part: P/d ≤ A and ∫U² ≤ 4E. Second part: ∫_τ^∞Pd^{−2} ≤ E/τ, J² ≤ τE, ∫e = κ, and E ≤ A. ∎

4.6 **Proof of Theorem 1.** From (2.1), (2.2), and 0 ≤ 𝗀−1 ≤ ε:
 I = Φ + ∫(𝗀−1)P′(𝒦−κ) − ½E²(ε−Q_∞) + ½E₂(ε−2Q_∞) + ∫Qd^{−2}𝒬_e.
- Second term ≥ −7εκE. Third term ≥ −½εE².
- Q_∞ ≤ (1+ε)E ≤ (1+ε)A, ε ≥ A, and E₂ ≤ κE. So the fourth term is ≥ −½(1+2ε)AκE.
- With δ = 9/4 the coefficient of κE is at least 3/20 − 7ε − ½(1+2ε)A − (13/9)(1+ε)A, and that of E² is at least 1/5 − ½ε − 11(1+ε)A.
- Both decrease in A. At A = 33/2000 they are ≥ 0.00078 and ≥ 0.0071 (rational arithmetic, `verify_onecone.py`). ∎

4.7 **Corollary [PROVED].** Let q = V·sup abs(h′) ≤ 0.36. The solution is regular up to arrival, and (slope)·(length) stays ≤ q on all cones (ORDER2.md 5.2, valid for q ≤ 0.85). So A ≤ q²/8 ≤ 0.0162 on every cone. By Theorem 1, λ(1−G) does not increase along the flow. Hence W ≥ K₂ + S (ALLORDER.md 4.2). ∎

4.8 **Check of the hand estimates [NUMERICAL]** (`hand_check.py`, 400 random profiles). All inequalities hold. The largest value of the left side of Lemma 3 is 0.22κE, against the bound 7κE. So the main loss is in Lemma 3.

## 5. K₂ alone is not enough at any size

5.1 **Proposition [PROVED at leading order in J₁, checked].** For each κ₀ > 0 there is a profile with K₂ ≤ κ₀ and k + DK₂[X] < 0.
- *Construction.* γ = α/τ on [δ,1], with γ constant on [0,δ]. γ = 0 on [1,J₁²]. γ = −c/τ on [J₁²,2J₁²], c² = κ₀/(2 log 2). γ = 0 after that. J₁ = J(1). Choose α such that the inner part has κ = ½κ₀. The outer part also has ½κ₀.
- As δ → 0, J₁² ≈ ½κ₀log(1/δ) → ∞, with κ₀ fixed.
- For s = J₁²x, 𝗀/𝗀_∞ → e^{−1/x}. In 𝒦 the term J² − N/s = (2/s)∫₀^sτJγ is linear in J₁. All other terms stay bounded where the measure 𝗀P′ds is concentrated. So
 I₀/Q_∞ = −2cJ₁·∫e^{−1/x}x^{−2}w(x)dx + O(1) ≈ −0.263·J₁κ₀^{1/2} + O(1), w = x^{−1}∫₀^x1_{[1,2]}.
- The profile has jumps. Smooth approximations give the same sign. ∎
- *Check* (`k2only.py`, exact inner state, quadrature outside):

| κ₀ | J₁ | I₀/Q_∞ | −0.263·J₁κ₀^{1/2} |
|---|---|---|---|
| 1 | 10; 30; 100 | −0.91; −6.23; −24.6 | −2.63; −7.89; −26.3 |
| 0.1 | 31.6; 94.9; 316 | −1.56; −6.82; −25.2 | the same three values |
| 0.01 | 100; 300; 1000 | −1.62; −6.88; −25.3 | the same three values |

5.2 These profiles have energy on exp(C/κ₀²) scales at the center, and S is enormous. So they do not violate (I). They are not data of a known regular solution.

5.3 *Why S should repair this (not a proof).* E₂ = ∫e² ≤ 2 bounds the part of J that comes from small scales, because abs(∫_τ^{2τ}γ)² ≤ τe(τ). Then J cannot be large at s ≈ J².

## 6. Other routes and the first line that fails

| route | result | first failing line |
|---|---|---|
| (a) Method of W4_PROOF.md with 𝗀 | works for A ≤ 0.0165 | for larger A the negative terms 7ε, ½(1+2ε)A, and (13/9)(1+ε)A of 4.6 exceed 3/20 |
| (b) I is linear in 𝗀: I = I(𝗀=1) + ∫(𝗀−1)P′M | not sufficient | the first part is negative for strong fields (−7·10³·κE at A = 546, G = 0.01). The second part can be slightly negative (−0.05·εκE). NUMERICAL (`linear_test.py`) |
| (b′) M(s) ≥ 0 at each s | false | outside a pulse of finite extent, 𝒦(s) → 0 as s → ∞, and the term −κ remains |
| (c) Semidefinite program, no bound on A (`store.py`, `poly2.py`, `rat.py`) | quartic part feasible: I₀ ≥ 0.70·κE at 𝗀 = 1 (NUMERICAL). With 𝗀: least slack 0.004 to 0.026 for K₂ ≤ 0.02, 0.1, 0.3, 1, so infeasible | the sextic term (1+1/s)𝗀P′Y needs Y ≥ −κ·(quadratic form). By 5.1 no certificate can exist with a bound on K₂ alone. A bound on S has degree 4, and I did not include it |
| (d) Weaker constant: k + DG[X] ≥ ρGk for one ρ > 0 and all G | false for large G: the minimum is 0.24 at G = 20 and −0.004 at G = 100 (NUMERICAL) | no uniform ρ |
| (d′) The same only for G ≤ 1/ρ | supported: minima 1.28, 0.71, 0.24 at G = 2, 5, 20, against the required 0.5, 0.2, 0.05. Local searches, class 3.4 not included | no proof. The obstacle of (c) is the same |

6.1 (d′) would be enough to exclude dispersal for G ≥ 1/ρ.

## 7. Conjecture (M)

(M): for n independent fields f_i with weights a_i, the coefficient of a₁⋯a_n in W is ≥ c_nΠK₂(f_i). For n = 2 this coefficient is E₁(f₁,f₂) of W4_PROOF.md 5.4, so c₂ = 1/30 is proved there. `w4_proof/verify_exact.py` passes again (`logs/m2_verify.log`). I did not improve c₂, and I did not treat n ≥ 3.

## 8. What is open, and next steps

- 8.1 (I) for A ≥ 0.0165 and G ≤ 1.
- 8.2 A sharper Lemma 3. The numerical constant is about 0.2, not 7. With 0.2 the same proof would reach A of about 0.05 to 0.07 (estimate). A storage function for ∫_s^∞P′(𝒦−κ) is the natural tool.
- 8.3 By 3.4 the condition A ≤ A₀ is not natural: a slow inner part makes A large and changes almost nothing. A better hypothesis bounds θ on each scale. A proof should first show that the inner part decouples.
- 8.4 For strong fields: a semidefinite program that contains the bound ∫e² ≤ 2, for example with the state variables ∫₀^se² and ∫_s^∞e².
- 8.5 The hypothesis sup_{v≤1}G(h on [0,v]) ≤ 1, a condition on all inner rays, would also give the implication of ALLORDER.md 6.2, by the argument at the last time at which the supremum is 1. It would exclude the profiles of Section 5. Not tested.

## 9. Not checked

- 9.1 No second reader. Read first: 2.3, then Lemma 3, then 4.6.
- 9.2 Used as stated: ALLORDER.md (3.2), (3.3), and 2.4; ORDER2.md 5.2.
- 9.3 The search is not a proof. Minima with A > 700 were not confirmed by a second code, except for Gaussian pulses. The searches of 3.2 missed the minima of 3.4, so other classes can be missing too.
- 9.4 In 5.1 the bounded remainder is described, not estimated with constants.
- 9.5 No literature search was made. No novelty is claimed.

## 10. Plain meaning

The single inequality that would exclude dispersal for strong waves survived a harder attack, also with the type of data that refuted another inequality today. It is now proved for waves about ten times steeper than before (slope 0.36 instead of 0.037), but still only for weak waves. The simple quadratic quantity K₂ alone cannot work, even when it is very small. The correction term S is necessary.

## 11. Files (`onecone/`)

core.py (functionals), cmp.py, simple.py, second.py (checks), attack.py, attack_*.jsonl, deep_*.jsonl (3.2), slowpulse.py, slowpulse2.py, slowpulse3.py, inspect_min.py, slowpulse.jsonl (3.4), qcert.py (finds certificates), qcert_*.json, **verify_onecone.py** (exact check of Theorem 1), hand_check.py (4.8), k2only.py (Section 5), linear_test.py (route b), store.py, store_check.py, lev*.py, poly.py, poly2.py, r2.py, rat.py, run_store.py (route c), mild.py, cont.py (searches with a size penalty, no result), logs/, requirements.txt. The folder `void_firstcell_error/` holds the false results of 3.3. Do not use them. The virtual environment was deleted. To restore: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`. `second.py` and `slowpulse3.py` use `pairing/.venv`.

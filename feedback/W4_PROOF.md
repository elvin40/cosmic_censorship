# Fourth-order positivity: proof of W_4 ≥ 0 for all data (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field. One author, no second reader. Scripts and logs: `w4_proof/`.
Labels: PROVED (all steps are written here), SYMBOLICALLY VERIFIED (exact rational arithmetic by computer), NUMERICAL (double precision), OPEN.

## 1. Results

Scale V = 1. W = 1 − e^{−K} at arrival, W = s²W₂ + s⁴W₄ + O(s⁶) for the data s·h. K₂(h) = W₂(h). P₀(u) = ∫_u^1 (h − mean of h on [u,1])² dv, so that K₂ = ∫₀¹ P₀(u)(1−u)^{−2} du.

| no. | statement | label |
|---|---|---|
| 1.1 | **Theorem A.** For all h ∈ C¹([0,1]): W₄(h) ≥ (1/120) K₂(h)² + ½∫₀¹ P₀(u)²(1−u)^{−2} du. So W₄ > 0 for every nonconstant h. It holds for all h ∈ L² with K₂(h) < ∞ (4.4). | PROVED (Sections 2 to 5) |
| 1.2 | The two algebraic steps of Theorem A (three polynomial identities, and the positivity of explicit forms). | PROVED by hand, SYMBOLICALLY VERIFIED (`certificate.py`) |
| 1.3 | **Theorem B.** W₄(h) ≥ (3/20) K₂(h)². Same proof, with a longer certificate found by computer. | PROVED with exact computer verification (`verify_exact.py`) |
| 1.4 | **Theorem C (two fields).** E₁(f,h) ≥ (1/30) K₂(f)K₂(h). This is inequality (F) of ORDER_PROOF.md at fourth order, at arrival. | PROVED with exact computer verification (`verify_exact.py`) |
| 1.5 | (E) holds strictly for 0 < s < s₀(h), for each nonconstant h ∈ C¹. | PROVED (corollary, 5.6) |
| 1.6 | The best constant in W₄ ≥ cK₂² is about 0.399. Infimum approached for data concentrated at the last ray. | NUMERICAL |
| 1.7 | The formula of AUDIT_ASTRA.md 5.1 and formula (2.7) of IDEAS_ASTRA.md are correct. | (2.7) PROVED here; the first SYMBOLICALLY VERIFIED on polynomials |
| 1.8 | (E) and (F) at finite amplitude. | OPEN |

1.9 **Plain meaning.** For weak data, the first nonlinear correction always increases the blueshift of a ray beyond the quadratic law. No smooth profile is an exception. The same is true when a second field is added. The proof does not control strong data.

1.10 **The mechanism.** The one-cone inequality is false (ORDER_PROOF.md 6.4). It becomes true after two exact operations:
- integration by parts along each cone, which cancels the term −K₂² completely (Section 3);
- one exchange of the order of integration, (3.5), which moves part of a positive term from one family of cones to another.
After this, each cone gives a nonnegative number.

## 2. The formula for W₄

2.1 **Equations.** Labels (y,v), λ = ∂_v r = e^{−K}, C(y) = e^{−K(y,y)}, h = ∂_r(rφ), θ = h − φ, g = exp∫θ²dr/r. The Bondi equations give r_y = −Cḡ, K_y = (C/r²)∫₀^r θ²g dρ, h_y = K_yθ. The solution is analytic in s for C¹ data (ANALYTIC.md Theorem 1), so the expansion in s is legitimate.

2.2 **Expansion.** Let m(u,w) be the mean of h on [u,w] and q(u,w) = (w−u)^{−2}∫_u^w (h − m(u,w))². Then K = s²k + O(s⁴) with k(y,w) = ∫₀^y q(u,w)du. The third-order part of h is h₃(y,w) = ∫₀^y q(u,w)[h(w) − m(u,w)]du. Put R = 1−y, m₁(y) = m(y,1), P₀(y) = ∫_y^1(h−m₁)². For every function on a cone, ∫θ²dr = ∫(h − φ(r_end))²dr. Its first variation has no term from the mean. Hence the s⁴ coefficient of K(1,1) is

 (2.1) K₄ = ∫₀¹ R^{−2} { −k(y,y)P₀ + (2P₀/R)∫_y^1 k(y,z)dz + ∫_y^1[2(h−m₁)h₃ − (h−m₁)²k]dz + ∫_y^1 θ₀²G₁dz } dy,

with θ₀ = h − m(y,z), G₁(z) = ∫_y^z θ₀²dz′/(z′−y). Then W₄ = K₄ − ½K₂².

2.3 **Collection by source pairs.** Insert k and h₃ as integrals over u. Use 2(h−m₁)(h−m) − (h−m₁)² = (h−m)² − (m−m₁)². Use P₀′ = −(h(y)−m₁(y))², which gives ∫_u^w 2P₀R^{−3}dy = P₀(w)/R_w² − P₀(u)/R_u² + ∫_u^w (h−m₁)²R^{−2}dy. The term −k(y,y)P₀ cancels P₀(w)/R_w². The result is

 (2.2) K₄ = ∬_{u<w} q(u,w){ −P₀(u)/R_u² + ∫_u^w [(h(y)−m₁(y))² + (h(w)−m(u,w))² − (m(u,w)−m₁(y))²]R_y^{−2}dy } + X,

 X = ∫₀¹R_u^{−2}∫_u^1θ₀²G₁.

Also ∫_u^1 q dw = −P₀(u)/R_u + G₁(u,1). With P(u,z) = ∫_u^zθ₀², ∫θ₀²G₁ = P₀G₁(1) − ∫Pθ₀²/(z−u). Therefore

 (2.3) −∬q P₀(u)/R_u² + X = ½∫₀¹R_u^{−2}[P₀(u)²/R_u − ∫_u^1 P(u,w)²(w−u)^{−2}dw]du.

2.4 **Variables of IDEAS_ASTRA.md 2.3.** Let x = 1/(1−v), a = 1/(1−u), b = 1/(1−w), d = b−a, and

 (2.4) g(x) = (h(v) − m₁(v))/x, J(x) = ∫_a^x g, U = J(b)/d, β = g(b) − U, P(a,b) = ∫_a^b g² − J(b)²/d.

(From here g is this function, not the metric coefficient.) Then:
- m₁′(x) = −g, and P(a,b) = ∫_u^w(h−m(u,w))². Proof: both sides vanish at b = a and have the b-derivative β².
- q du dw = P d^{−2} da db. dy/R_y² = dx. h(y)−m₁(y) = xg(x). h(w)−m(u,w) = bβ. m(u,w)−m₁(y) = aU + J(x).
- E(a) := ∫_a^∞g² = P₀(u), and K₂ = ∫₁^∞E da = ∫₁^∞(x−1)g²dx.

Insert these in (2.2) and (2.3). The bracket of (2.2) integrates to 𝒬 + a²P − abdβ², where

 (2.5) 𝒬 = ∫_a^b(x²−a²)g²dx − ∫_a^bJ²dx − 2aU∫_a^bJdx + b(b²−a²)β².

The extra terms cancel (2.3): ∫(a²P² − abdPβ²)d^{−2}db = ½a²∫P²d^{−2}db − ½aE², since Pβ² = ∂_b(P²)/2, and (2.3) equals ½∫(aE² − a²∫P²d^{−2}db)da. Hence

 (2.6) **W₄ = ∬_{1<a<b} P d^{−2}𝒬 da db − ½K₂².** PROVED.

For C¹ data g = O(x^{−2}) and P = O(d³) at d = 0. So all integrals converge and all boundary terms above vanish.

2.5 **Checks.**
- `symb.py` evaluates the ingoing-ray formula of AUDIT_ASTRA.md 5.1 and formula (2.1) exactly. They agree. SYMBOLICALLY VERIFIED.

| h | W₂ | W₄ |
|---|---|---|
| v | 1/24 | 37/17280 |
| v² | 7/90 | 4073/729000 |
| v³ | 113/1120 | 15222853/1883481600 |
| α+βv+γv² | (15β²+40βγ+28γ²)/360 | (174825β⁴+850500β³γ+1602648β²γ²+1378944βγ³+456176γ⁴)/81648000 |

- Full evolution (`check.py`, code `review_scan/dn.py`, 3201 rays, s = 0.8 and 0.4, extrapolated to s = 0): 0.002141 for h = v (exact 0.002141), and 0.005582 for h = v² (exact 0.005587). NUMERICAL.
- `gform.py` integrates (2.6) for piecewise constant g with Gauss rules on each pair of cells. It replaces the first-order grid code.

## 3. Two exact transformations

3.1 **Notation.** Fix a. Let γ(t) = g(a+t), and let d be the running outer distance. Put
 J = ∫₀^dγ, B = ∫₀^dJ, N = ∫₀^dJ², S₀ = ∫₀^dt²γ², S₁ = ∫₀^dtγ², e = ∫_d^∞γ²,
 P = ∫₀^dγ² − J²/d, E = E(a) = P + J²/d + e, 𝒦(a) = ∫₀^∞tγ² = ∫_a^∞E.

3.2 **Integration by parts.** Write L = E − P = e + J²/d and M = N/d². Then for each a

 (3.1) ∫₀^∞ P d^{−2}[S₀ + 2aS₁ − N − 2aJB/d + (d³ + 3ad² + 2a²d)β²] dd
 = E𝒦 + (3/2)aE² + ∫₀^∞ { P(S₀+2aS₁)/d² + LM − ½L² − 2aPJB/d³ + a²P²/d² } dd.

- *Proof.* β² = P′. So ∫3aPP′ = (3/2)aE² and ∫2a²PP′/d = a²∫P²/d².
- On [0,D]: ∫dPP′ = ½DP(D)² − ½∫P² = ∫½(E²−P²) − ½D(E²−P(D)²). For large D, the last term tends to −EJ(∞)².
- ½(E²−P²) = EL − ½L², and −∫PM = −∫EM + ∫LM.
- J²/d − M = (dM)′, because (dM)′ = (N/d)′ = J²/d − N/d². So ∫E(J²/d − M) = EJ(∞)². This cancels the boundary term.
- What remains is E∫e dd = E𝒦. ∎

3.3 **The square K₂² disappears.** ∫₁^∞E𝒦 da = ½𝒦(1)² = ½K₂², because 𝒦′ = −E. With (2.6) and (3.1):

 (3.2) **W₄ = ∫₁^∞ { (3/2)aE² + ∫₀^∞[ P(S₀+2aS₁)/d² + LM − ½L² − 2aPJB/d³ + a²P²/d² ]dd } da.**

3.4 **Exchange of cones.** e(a,d) = E(a+d). So by Fubini

 (3.3) ∫₁^∞∫₀^∞ e² dd da = ∫₁^∞ (a−1)E(a)² da.

Add ½e² inside the inner integral of (3.2), and subtract ½(a−1)E² outside:

 (3.4) W₄ = ½∫₁^∞E²da + ∫₁^∞Φ(a)da,

 (3.5) Φ(a) = aE² + ∫₀^∞[ P(S₀+2aS₁)/d² + LM − ½L² + ½e² − 2aPJB/d³ + a²P²/d² ]dd.

Note ½∫₁^∞E²da = ½∫₀¹P₀(u)²(1−u)^{−2}du.

3.5 **Why the exchange is necessary.** ORDER_PROOF.md 6.4 shows that a slowly varying g gives cones with a negative rate when no exchange is made. The number that is moved, ∬E(b)², is a square of the energy beyond the ray b. It is counted at the cone a < b in one form and at the cone b in the other form. The general weight is: add (3/2−μ)e² inside, keep μaE² outside, 0 ≤ μ ≤ 3/2. NUMERICAL (`cone2.py`): the one-cone minimum is positive for μ from 0.25 to 1.25 and negative for μ = 1.75. Section 4 uses μ = 1.

## 4. The one-cone inequality

4.1 **Proposition.** For every a > 0 and every γ as above, Φ(a) ≥ (1/60)E(a)𝒦(a).

4.2 **Proof, step 1: a storage function.** Define V(d) = V₀ + aV₁ + a²V₂ with

- V₀ = −(S₀−N)²/(2d³) + PS₀/d + eN/d + J²S₀/(3d²) + 2J²N/(3d²) − 4J⁴/(27d) − ES₁/60 + dPe/30 + J²e/60,
- V₁ = 2PS₁/d + P² + Pe + P(29J²/(50d) − 5B²/(8d³)) + e(3J²/(10d) − 5B²/(8d³)) + 3J⁴/(20d²) − 47B⁴/(100d⁶),
- V₂ = P²/d.

Limits: V(0+) = 0 and V(∞) = −E𝒦/60 + aE². (At infinity P → E, S₁ → 𝒦, d·e → 0, J⁴/d → 0, S₀²/d³ → 0, S₀/d → 0. At zero γ is bounded, P = O(d³), e → E.)

4.3 **Step 2: the derivative.** Use scaled variables at the distance d:
 U = J/d, b = B/d², γ = γ(d), β = γ−U, p = P/d, ε = e/d, m = N/d³, σ₀ = S₀/d³, σ₁ = S₁/d², ρ = a/d.
They satisfy d·∂_d of (U, b, p, ε, m, σ₀, σ₁) = (β, U−2b, β²−p, −γ²−ε, U²−3m, γ²−3σ₀, γ²−2σ₁). Let D be the integrand of (3.5). Then **D + V′ = d²(T₀ + ρT₁ + ρ²T₂)** with

 (4.1) T₀ = (19/20)pγ² + pε/30 + (ε/60)[(γ−U)² + U²] + (3/2)(σ₀ − m − (4/9)Uβ)² + U²γ²/270 + U⁴/54,

 (4.2) T₁ = p[(11/4)γβ + q_P] + ε q_e + 2σ₁β² + q₄, T₂ = 2pβ²,

 q_P = γ²/4 − (9/100)Uγ + (71/50)U² + (15/8)b² − (13/4)Ub,
 q_e = γ² − (7/5)Uγ + (7/10)U² + (15/8)b² − (5/4)Ub,
 q₄ = (7/25)(Uγ − U² + (125/56)b²)² + b²(7000U² − 21056Ub + 15959b²)/11200.

These are identities between polynomials. `certificate.py` checks them exactly. By hand, two cancellations carry (4.1):
- The coefficient of m in T₀, after σ₀ = m + Δ, is β² − γ² + U² + 2Uβ = 0.
- The terms ±pσ₀, ±εU², ±εm, and ±2ρpσ₁ cancel between D and V′. This is the reason for the coefficients 1, 1, 2 in PS₀/d, eN/d, 2PS₁/d.

4.4 **Step 3: positivity.** p, ε, σ₀, σ₁, ρ ≥ 0 (p ≥ 0 by Cauchy–Schwarz).
- The terms with p: p[(19/20)γ² + (11/4)ργβ + 2ρ²β²] ≥ 0, since (11/4)² = 7.5625 ≤ 4·(19/20)·2 = 7.6.
- q_P > 0: the minimum over b is γ²/4 − (9/100)Uγ + (71/50 − 169/120)U². Here 71/50 − 169/120 = 7/600, and (9/100)² = 0.0081 < 4·(1/4)·(7/600) = 0.01166….
- q_e > 0: the minimum over b is γ² − (7/5)Uγ + (7/10 − 5/24)U², and 1.96 < 4·(59/120) = 1.966….
- q₄ ≥ 0: 21056² = 443 355 136 < 4·7000·15959 = 446 852 000.
- All other terms are squares with positive factors.
So D + V′ ≥ 0. Integrate over (0,∞): Φ(a) = aE² + ∫D = aE² − V(∞) + V(0+) + ∫(D+V′) = E𝒦/60 + ∫d²(T₀+ρT₁+ρ²T₂)dd ≥ E𝒦/60. ∎

**General h.** Let h ∈ L²(0,1) and K₂(h) < ∞, and define W₄ by (3.2). The proof holds with these changes.
- E(1) = P₀(0) < ∞ and ∫tγ² < ∞. Each term of (3.2) other than a²P²/d² is absolutely integrable. (Hardy inequalities: ∫U² ≤ 4E, ∫(B/d²)² ≤ (16/9)E, ∫J⁴/d² ≤ 16∫J²γ² ≤ 16E𝒦, ∫M² ≤ 4∫J⁴/d², ∫eM ≤ E𝒦. Also P ≤ E, ∫P(S₀+2aS₁)/d² ≤ E(𝒦+2aE), and aE ≤ 2K₂ for a ≥ 2.) The term a²P²/d² is ≥ 0, so W₄ ∈ (−∞,+∞]. If ∫a²P²/d² = ∞, nothing is to be proved.
- V is absolutely continuous on compact subsets of (0,∞). For almost every a (Lebesgue points of g and g²), P/d → 0, and U, b, m, σ₀, σ₁ stay bounded as d → 0. So V(0+) = 0. At infinity, d·e ≤ ∫_{t>d}tγ² → 0, J² = O(log d), and S₀/d → 0 by dominated convergence. So V(∞) is as before.

4.5 **The formula for the reader who checks one thing.** Check (4.1) and (4.2) by differentiation, then 4.4. Everything else is Section 3.

## 5. Theorems

5.1 **Theorem A [PROVED].** (3.4) and 4.1 give W₄ ≥ ½∫E² + (1/60)∫E𝒦 = ½∫₁^∞E²da + K₂²/120. If h is not constant, E is not zero near a = 1, so W₄ > 0. For a general V, scale: W₄ and W₂² are invariant under h(v) → h(cv). ∎

5.2 **Test of the complete chain [NUMERICAL]** (`check.py`). The right side ½∫E² + K₂²/120 + ∬d²(T₀+ρT₁+ρ²T₂) against the exact W₄:

| h | exact W₄ | right side | W₄/K₂² |
|---|---|---|---|
| v | 0.0021412037 | 0.0021412027 | 1.2333 |
| v² | 0.0055871056 | 0.0055870991 | 0.9236 |
| v−v² | 0.0000515016 | 0.0000515014 | 0.7416 |

5.3 **Theorem B [exact computer verification].** W₄ ≥ (3/20)K₂². The proof is the same with 0.6975 (= 362/519) for μ in 3.5 and with 1/60 replaced by 3/10. V has more monomials. All coefficients are rational, and D + V′ is an exact sum of products of nonnegative quantities and positive definite forms. The file `cert_one_field.json` contains V and all matrices. `verify_exact.py` rebuilds the identity with sympy, without the code that found it. It checks that all pivots of all matrices are positive in rational arithmetic.

5.4 **Theorem C [exact computer verification].** Let f and h be the data of two independent fields. Let E₁(f,h) be the coefficient of α²β² in W₄ for the data (αf, βh). Then **E₁(f,h) ≥ (1/30)K₂(f)K₂(h)**, and E₁ > 0 if f and h are both nonconstant.
- *Derivation.* All steps of Sections 2 and 3 hold for vector-valued h with inner products in place of products. The geometry contains θ² = Σθ_i² only. The part of bidegree (2,2) of (3.2) is E₁. Each product XY of quadratic quantities becomes X_fY_h + X_hY_f. K₂²/2 becomes K₂(f)K₂(h).
- *Certificate.* The storage function has bidegree (2,2), with μ = 4231/4658. The positivity uses, in addition to p, ε, σ₀, σ₁ ≥ 0, the Gram matrices in L²(0,1) of the functions tγ(t), J(t), and constants for each field, and their tensor product. Inner products used: ∫tγ = U−b, ∫J = b, ∫J·tγ = (U²−m)/2, ∫J² = m, ∫t²γ² = σ₀ (scaled to d = 1). File `cert_two_fields.json`, checked by `verify_exact.py`.
- *Strictness.* The part (3/2−μ)∫₁^∞2E_fE_h da is positive.
- *Meaning.* e^{−K(h)}𝓓_h(f) = K₂(f) + E₁(f,h) + (sixth order). So (F) of ORDER_PROOF.md holds at the first order where it says something, at arrival. This is step 10.1 of that report. Interior labels are not treated here.

5.5 **Limits of the boundary terms for B and C.** The monomials that were allowed in V are those with the limits of 4.2. The conditions are: no p² term in V₀, no term pU², pUb, pb², pm in V₀, V₂ = P²/d exactly, and μ + c(e²) − c(P²) ≥ 0 for the coefficients of e² and P² in V₁. `verify_exact.py` checks all of them.

5.6 **Corollary [PROVED].** For nonconstant h ∈ C¹, sW_s − 2W = 2s⁴W₄ + O(s⁶) > 0 for 0 < s < s₀(h). So (E) holds strictly for small s. The value s₀ depends on h. No uniform s₀ is claimed.

## 6. The best constant and the sum-of-squares structure [NUMERICAL]

6.1 **Infimum.** Data concentrated near the last ray give the limit problem with 1 < a replaced by 0 < a and K₂ = ∫xg²dx. It is invariant under scaling of x. Minimum of W₄/K₂² for piecewise constant g on geometric cells (`inf.py`):

| cell ratio | 2 | 1.5 | 1.3 | 1.2 |
|---|---|---|---|---|
| minimum | 0.41233 | 0.40340 | 0.40083 | 0.39992 |

The error is second order in the logarithm of the ratio. Extrapolation gives c ≈ 0.399. I have no closed form. On [1,∞) the minima decrease to this value when the profile moves to the last ray (0.4071 with 48 cells up to x = 1000). So for V = 1 the infimum is probably not attained.

6.2 **Minimizer of the limit problem.** One scale only. g is nearly constant from x = 0, changes sign once, and decays like −x^{−2}. x·g has its maximum 0.84 and its minimum −0.13, at positions with ratio about 6. It is not a step, not a ramp, and not concentrated at the center.

6.3 **Earlier values.** The value 0.33 of the quick runs is an error of the first-order grid. This agrees with the note in the task that the minima rise under refinement.

6.4 **Full sum-of-squares test** (`sosn.py`). On n cells, n = 3, 4, 5, 6, 8, the largest c with a sum-of-squares certificate equals the minimum of the ratio to 5 digits (limit problem: 0.41605, 0.41463, 0.41292, 0.41237, 0.41221). The Gram matrix has one null vector (the minimizer) for n ≤ 6 and one or two at the tolerance used for n = 8.

6.5 **Best constant of the one-cone method** (`sdp1.py`). With all monomials of degree 4 in V, the semidefinite program gives 0.607/2 = 0.303 with μ = 0.373. So the one-cone method gives at most about three quarters of the sharp constant with this class of V.

6.6 **Two fields** (`e1min.py`, `mixed.py`). Minimum of E₁/(K₂(f)K₂(h)): 0.632 in the limit problem. ORDER_PROOF.md 6.5 found 0.646. The semidefinite program gives 0.285. The exact proved value is 1/30.

## 7. What this suggests for all orders

7.1 **Cumulants [PROVED, algebra].** e^K = ⟨e^A⟩ on the ingoing ray, so W = 1 − 1/⟨e^A⟩. With a₁ = ⟨A₂⟩, a₂ = ⟨A₄⟩ + ½⟨A₂²⟩, a₃ = ⟨A₆⟩ + ⟨A₂A₄⟩ + ⟨A₂³⟩/6: W₂ = a₁, W₄ = a₂ − a₁², W₆ = a₃ − 2a₁a₂ + a₁³. The variance term comes from this. But the variance term is not the mechanism. The proof does not use A₄ or the ray mean.

7.2 **The mechanism in Section 3.** The negative term −½K₂² equals −∫E𝒦, a product on each cone. Integration by parts along the cone produces exactly +E𝒦. The remaining negative term is −½L², L = E − P. This is the energy that is not yet variance at the distance d. One part of it, e², is a function of the ray label b only. So it can be moved to the cone with vertex b.

7.3 **A candidate for finite amplitude [OPEN].** Two objects have direct analogs.
- The exchange: the integral over all earlier cones a of the squared energy beyond the ray b, against the weight a·(energy)² of the cone with vertex b. In ORDER_PROOF.md 6.1 this means: add to Δ(y) a term that depends on the later cones. The induction hypothesis then contains more than (F), as 6.6 of that report requires.
- The storage function: V is a function on each cone of the interval quantities J, B, N, S₀, S₁, P, e. A nonlinear version would be a density on the triangle with a total derivative in both directions.
I did not derive either one. No all-order generating identity was found.

7.4 **Next steps.**
- 7.4.1 A second reader: Section 3, 4.3, 4.4, and the vector statement in 5.4.
- 7.4.2 The same method at sixth order for (E), or for the coefficient with two powers of f and all powers of h. The first test is whether W₆ − (positive multiple of W₂W₄) has a one-cone certificate after exchanges.
- 7.4.3 Interior labels (y < V) for Theorem C.

## 8. Not checked

- 8.1 No second reader. Theorems B and C depend on the correctness of exact rational arithmetic in sympy and of the script `verify_exact.py` (about 90 lines).
- 8.2 The equations of 2.1 and Theorem 1 of ANALYTIC.md are used as stated.
- 8.3 The extension to h ∈ L² with K₂ < ∞ is a statement on the functional (3.2). I did not study solutions with such data.
- 8.4 No literature search was made. No novelty is claimed.

## 9. Files (`w4_proof/`, under 1 MB)

`certificate.py` (exact check of Section 4), `cert_one_field.json`, `cert_two_fields.json`, `verify_exact.py` (Theorems B and C), `symb.py` (2.5), `check.py` (2.5, 5.2), `gform.py`, `parts.py`, `dens.py`, `inf.py`, `sosn.py`, `e1min.py` (Section 6), `cone1.py`, `cone2.py` (3.5), `sdp1.py`, `mixed.py` (searches), `exact.py`, `strong1.py`, `strong2.py`, `strong2b.py`, `export.py` (production of the exact certificates), `requirements.txt`, `logs/`. The virtual environment was deleted to save space. To restore it: `uv venv .venv && uv pip install --python .venv/bin/python -r requirements.txt`.

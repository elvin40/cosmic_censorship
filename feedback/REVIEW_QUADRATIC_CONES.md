# Referee report on QUADRATIC_CONES.md (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model everything is reduced to (H1), a strictly invariant cone field for the linearized flow through the passage of the zero of θ. QUADRATIC_CONES.md claims that a quadratic cone with an axis given by the background passes the half-period test on all computed solutions, and reduces instantaneous invariance to one background inequality. This review decides whether later work may build on it.

**Overall result.**
1. The theorems hold. Theorems 1 and 2, the lemma of 3.1, and Propositions 4 and 5 are correct. Theorem 3 is correct after one missing estimate is added (Section 1.3).
2. The half-period numbers are reproduced with an independent code for solutions 1, 3, 5, and (3,2).
3. **The half-period test contains only an overlap statement.** For a simple dominant real multiplier, a cone with axis u and constant c² can be invariant only if 1−cos²∠(u,β) < c² < cos²∠(u,v), where v is the leading mode and β the leading left vector. The computed interval of c² agrees with this necessary interval up to 0.03 at the lower end and 0.09 at the upper end, at every phase of the eight solutions checked. So the test says: the multiplier is real, simple, and dominant, and ∠(h_x,v)+∠(h_x,β) < 90°. It is not evidence for a mechanism, and it does not treat the passage.
4. h_x is not a known exact mode, also not modulo the shift. This objection is removed (Section 2.3).
5. **The instant inequality (3.3) closes for solutions 1, 2, and (2,1). It is not confirmed for solution 3.** The published value +0.04 comes from a first-order time step and a closing test that is too weak. With a second-order step the same weight gives −0.01. The best of about 45 nearby weights gives −0.002.
6. The correction of POSITIVE_SPLIT Proposition 1 is right: k̃ = 3 on an exact plateau.

**Implication:** later work may use the theorems and the reduction to (3.3). It may not use the half-period table as support for (H1) on long periods or for a family. (3.3) has no confirmed periodic family for any zero-drift solution beyond solution 2.
**Verdict: good for the theorems and the correction; neutral for the half-period result; bad for the instant inequality as a method for long periods; neutral for WCC and SCC (no case is proved).**

One referee (AI). Marks: [read] = checked by hand, [derived] = proof here, [num] = own computation in double precision without error bounds, [not checked]. Scripts and logs: `review_quadratic_cones/`.

---

## 1. Proofs, line by line

| item | verdict |
|---|---|
| Theorem 1, existence of the eigenvalue | **holds** [read] |
| Theorem 1, bound on the complement N | **holds** [read] |
| Theorem 1, interval (μ₋,μ₊) | **holds** [read] |
| (2.1), (2.2) | **hold**, given the reviewed law of BACKREACTION_SIGN [read]. The text has a slip: the term 2y[u]y[Lu] comes from d(y²)/dt, so it is not there "before" this term is added |
| Proposition 4 and its use, claim (5) | **holds**; the use needs one more line, given in 1.4 |
| (2.3), (2.4), (3.1) | **hold** [derived again] |
| Theorem 3, quotient | **holds** [read] |
| Theorem 3, equivalence with (3.3) | **holds** [read, num] |
| Theorem 3, "(1.1) holds for the half-period map" | **holds with correction** (1.3) |
| Lemma of 3.1 | **holds** [read] |
| Proposition 5, claim (4) | **holds**, but it is no property of quadratic cones (1.5) |
| Proposition 6 | **holds** [read] |
| Theorem 2 (i), (ii), (iii) | **hold** [read]; (i) and (iii) have little content (1.6) |

### 1.1 Theorem 1
- *Cone.* Q ≥ 0 and p ≠ 0 give ℓ(p)² ≥ γ‖p‖² > 0. The halves are connected, and Sp ≠ 0 on the cone, because Q(Sp) ≥ m‖p‖² > 0. So one sign σ holds. The image lies in a cone with a larger constant γ+m‖S‖^{−2}. The cone is closed, normal, and has interior, so Birkhoff's theorem applies in W.
- *N ∩ C = {0}.* For p on the boundary of C, σSp is in the interior, so |z₁|β(p) = β(σSp) > 0. This is the line that the proof should contain.
- *Bound on N.* For u ∈ N, u ≠ 0: Q(u) < 0, and −Q(Su) ≤ μ(−Q(u))−m‖u‖². If Q(u_n) → 0 with ‖u_n‖ = 1, then Q(Su_n) ≥ m/2 for large n, but Su_n ∈ N gives Q(Su_n) ≤ 0. So −Q ≥ m′‖·‖² on N. Since −Q ≤ γ‖·‖², −Q(Su) ≤ (μ−m/γ)(−Q(u)). The spectral radius on N is at most (μ−m/γ)^{1/2} < √μ. **The point that the author asked to check is correct.**
- *Interval.* The set of μ is convex and open. z₂² < μ < z₁² for each μ in it. Correct.

### 1.2 The quotient in Theorem 3
Let b₂(f,g) be the polar form of N. Along any two functions, d/dt b₂(f,g) = 2b₂(f,Ag)+b₂(f_t−Lf,g)+b₂(f,g_t−Lg). V_x satisfies (∂_t−L)V_x = κ₀(t)V_x. Put Ẑ = Z−cV_x and p̂ = p−c₂V_x. Then (∂_t−L)Ẑ = −S+(multiple of V_x), and (∂_t−L)p̂ is a multiple of V_x. Both multiples are orthogonal to p̂ and Ẑ. So d/dt⟨Ẑ,p̂⟩ = 2⟨AẐ,p̂⟩−⟨Ŝ,p̂⟩ with compressed A. The cross terms vanish exactly. **Correct.**
- V_x ≢ 0 at each time is needed and not stated. It holds: if V_x = 0 at one time, the exact solution is a constant from then on, hence at all times by periodicity, and the background would be stationary modulo constants [derived].
- The entries of dQ/dt−2sQ are as printed. I verified the identity ½(log N)′ = A_uu−⟨S,u⟩/N^{1/2} along solutions 1, 2, 3 with my code, to 3·10⁻⁴ to 4·10⁻³.

### 1.3 The missing estimate in Theorem 3
"The other statements follow by integration" is not complete. Integration gives Q(Sp)−μQ(p) ≥ δ∫e^{…}‖p(t)‖²dt. To get m‖p(0)‖² one needs ∫‖p(t)‖²dt ≥ c‖p(0)‖². **This is false:** data concentrated at distance ε from the center leave through the center in a time O(ε), so the integral is O(ε)‖p(0)‖². The multiplication operator j is unbounded below at the center (j ~ −(a₀/2)B/x).
> **Repair [derived].** *Let F be the form dQ/dt−2sQ, with F ≥ δ‖p‖². Put j₋ = max(−j,0). F contains 2γ⟨p,j₋p⟩, and its other terms are bounded by C‖p‖². So F = εF+(1−ε)F ≥ ½δ‖p‖²+2εγ⟨p,j₋p⟩ for ε small. Put E(t) = ⟨p,(1+j₋)p⟩. So F ≥ c₀E. Also |d‖p‖²/dt| ≤ C₁E, and d‖p‖²/dt ≤ C₁‖p‖². If ‖p(T)‖² ≤ ½‖p(0)‖², then ∫E ≥ ‖p(0)‖²/(2C₁). If not, ‖p(t)‖² ≥ ½e^{−C₁T}‖p(0)‖² for all t ≤ T, and ∫E ≥ cT‖p(0)‖². So (1.1) holds with m > 0.* ∎
>
> The bound on the other terms uses that K is bounded on W uniformly in t, and that the vector R is bounded. Both follow from Section 4.1 below.

Theorem 2 (ii) does not need this estimate.

### 1.4 Claim (5), the symplectic form
Proposition 4 is correct: on the eigenvectors with rate > s the form is positive, on the complement it is negative, and the signature gives the count. Two remarks.
1. On the full space the strict inequality with s = 1 is impossible in all cases, because E_tr has rate exactly 1. The statement must be read modulo the shift.
2. The law (2.2) is not strict: its right side contains −2(y[Lu]−y[u])², which vanishes on a hyperplane. So Proposition 4 as stated does not apply to it. *Addition [derived]:* if only dQ/dt ≥ 2Q holds, then e^{−2t}Q(U(t)u) is nondecreasing and tends to 0 for t → −∞ on the space of the rates > 1. So Q ≥ 0 on a space of dimension N₁. A nondegenerate Lorentz form has no nonnegative subspace of dimension 2. So N₁ ≤ 1 also without strictness.

So the exclusion holds for solutions 2 to 5, given the computed counts 3, 4, 5, 6 [counts not checked]. It excludes *invariance at rate 1*. It does not say that the form is never Lorentzian at one phase; the report itself finds that minus the second variation of the mass often is.

### 1.5 Claim (4), the margin per unit of time
Correct and elementary. The bound λ₁−λ₂ holds for every cone of every kind, since it is the spectral gap. It is not an obstruction for one orbit. It only excludes a constant rate margin that is uniform over an infinite family with λ₁−λ₂ → 0, and this limit is heuristic. "New obstruction" is too strong.

### 1.6 Claim (2), Theorem 2
Correct. For (ii), orientation: {Q ≥ 0, ⟨h_x,p⟩ > 0} is a continuous function of the state and odd in h. So it is a proper cone field on the orbit. But (i) and (iii) are true for each operator with a real, simple, dominant multiplier, by the existence of Lorentz cones in general. They show that the two earlier exclusions do not cover quadratic cones. They do not show that quadratic cones pass.

---

## 2. What the half-period test shows

### 2.1 Exact statement
> **Lemma A [derived].** *Let S have a simple dominant real eigenvalue with eigenvector v, left functional β (as a vector of W), and complement N = ker β. Let |u| = 1, Q = ⟨u,p⟩²−c²‖p‖², and let angles be taken in [0°,90°].*
> *(i) If (1.1) holds for some μ > 0, m > 0, then **1−cos²∠(u,β) < c² < cos²∠(u,v)**. In particular ∠(u,v)+∠(u,β) < 90°.*
> *(ii) If these inequalities hold, then Sⁿ maps {Q ≥ 0} strictly into itself for all large n.*
> *(iii) In every norm such u exist whenever S has such an eigenvalue.*
> *Proof.* (i) By Theorem 1 v is in the interior of the cone, and −Q is equivalent to ‖·‖² on N. So Q(v) > 0, and sup_N⟨u,p⟩²/‖p‖² = ‖P_Nu‖² = 1−cos²∠(u,β) < c². (ii) The first inequality gives |β(p)| ≥ ε‖p‖ on the cone. So Sⁿp/z₁ⁿ → β(p)v/β(v) uniformly on the unit sphere of the cone, and v is interior. (iii) ⟨v,β⟩ ≠ 0, so ∠(v,β) < 90°. Take u on the shorter arc between v and ±β. ∎

So as the gap grows, the test becomes *equivalent* to the two overlaps. The report says that for long periods "the content is only that h_x overlaps with the leading left vector". This is incomplete: **the overlap with the mode itself is the binding condition during the passage.**

### 2.2 The angles [num] (`angles.py`, own flow, stated weight, 23 phases)
Angle of h_x to the mode / to the left vector, in degrees, modulo V_x:

| solution | τ = 0.25 | 0.50 | 0.75 | largest sum over all phases (at τ) |
|---|---|---|---|---|
| 1 | 27 / 8 | 34 / 7 | 36 / 15 | 62 (−0.22) |
| 2 | 14 / 14 | 25 / 12 | 28 / 9 | 64 (−0.24) |
| 3 | 16 / 13 | 26 / 11 | 26 / 10 | 74 (−1.06) |
| 4 | 17 / 13 | 26 / 11 | 27 / 11 | 80 (−1.41) |
| 5 | 18 / 14 | 27 / 11 | 27 / 12 | 83 (−1.17) |
| 7 (approximate) | 19 / 16 | 28 / 13 | 28 / 14 | **87 (−1.63)** |
| (3,2) | 13 / 14 | 24 / 12 | 25 / 9 | 66 (−4.04) |
| (5,1) | 14 / 16 | 17 / 13 | 27 / 7 | 72 (−2.12) |

Necessary interval of Lemma A against the interval found by the invariance test (c² on a grid with ratio 1.10):

| solution, τ | necessary | found |
|---|---|---|
| 1, 0.50 | (0.014, 0.694) | [0.016, 0.613] |
| 3, 0.50 | (0.038, 0.810) | [0.040, 0.740] |
| 5, 0.50 | (0.035, 0.800) | [0.037, 0.740] |
| 5, −1.17 (zero of θ at 3.5ρ_c) | (0.077, 0.154) | [0.078, 0.150] |
| 7, −1.63 (zero at 6.4ρ_c) | (0.076, 0.108) | [0.078, 0.103] |

**Decision: the half-period result is equivalent to large overlap, on all solutions and phases checked, already for solution 1.** Consequences:
1. The table "W grows with the period" records the gap (λ₁−λ₂)H. It is not a property of h_x.
2. The stated window τ = 0.25 to 0.75 lies **after** the passage: the zero of θ is then inside 0.2ρ_c or absent, except for solution 1. There the weighted functions live at X ~ 0.5, and every one-signed profile concentrated in the core has a large overlap. (1+X)^{−2} has the sum 21° to 30° for solutions 3 and 5, less than h_x (29° to 39°).
3. During the passage the sum grows with the period: 62, 64, 74, 80, 83, and 87 for solutions 1, 2, 3, 4, 5, 7. At 90° no constant passes. **The sentence "invariant at every phase" is expected to fail for the next solutions.** I did not compute them. The report's warning on this point should be in the headline.
4. What is specific to h_x: during the passage (1+X)^{−2} fails (angle sums up to 160° to 177°, the two vectors are then nearly orthogonal to it), and h_x does not. So h_x follows the change of sign of the mode. This is a numerical fact of some interest, and it was known for solution 1 (STRUCTURAL_CONE, AMPLITUDE_CONE).
5. "Invariant at every phase" for the half-period map is not an invariant cone field. The cone at phase t need not be mapped into the cone at a later phase t′ < t+H. The chain test of the report (4.2) fails at 2 and 4 steps for solution 2, and at 8 and 16 steps for solutions 3 to 5. The report says this, but not in the result.

### 2.3 Is h_x a known mode?
**No.** The exact solutions in p are V_x (rate 1, zero in the quotient) and E₂ = ∂_x(x h_x) modulo V_x (rate 0). h_x is the change of amplitude. It satisfies LZ−Z_t = S with the source (3.1), and S does not vanish.
- cos²∠(h_x,E₂) modulo V_x is at most 0.27 over all phases and solutions, and at most 0.06 for τ = 0.25 to 0.75 [num]. By Lemma A, E₂ ∈ N must satisfy cos² < c² for each passing cone, and it does at each phase.
- V_x is 0 in W. A cone in the quotient says nothing on V. Its lift is discussed in Section 4.
- So no cone here is built around a mode of rate ≤ 1. There is no contradiction with growth above rate 1.

### 2.4 Is the overlap structural?
I see no structural reason for closeness to v or β. In units of ‖h_x‖ the source has a mean component 3.1, 3.4, 3.5 along h_x and 2.6, 2.2, 2.0 orthogonal to it, for solutions 1, 3, 5 (`plateau.py`). So h_x is amplified, but it is also turned at a comparable rate. h_x is not near an eigenvector at the level of the generator.
*What a proof of the overlap bound needs.* v and β are defined by the flow over a whole period. A bound of ∠(h_x,v) from the background at one time does not exist by any argument in these files. One would need (a) a bound of the rotation of the axis, that is of R in (3.2), against the gap between A_uu and A_⊥⊥ at each time, which is (3.3); or (b) enclosures of S and S\* on h_x together with a bound on the complement, which is a computation for one solution at a time. In both cases the overlap is the conclusion and not an easier input.

---

## 3. Independent numerical test

### 3.1 Method (`flow.py`)
Only the stored values h(t,x) are shared. Own derivation of the linearized equation, own moving grid (resolves the core *and* 1−x down to 10⁻⁵), finite differences biased to the side of the incoming ray, RK4, direct eigenvalues of Q(S·)−μQ. Grids: 300 (solution 1), 340 and 480 (3, (3,2)), 440 and 600 (5).
*Checks.* Residual of the field equation 10⁻⁷ to 2·10⁻⁵ on the finer grids. Rates 2.674, 2.877, 3.092, 3.289, 3.371, 2.558 for solutions 1, 2, 3, 5, 7, (3,2). The second rate of solution 1 in the quotient is 0.000, the exact value. V_x stays proportional to V_x over single time segments to 10⁻³ to 7·10⁻³, and its total rate is 0.9995 to 0.9998 (exact: 1). So the quotient is correct.

### 3.2 Half-period invariance, W at c² = 0.25 (`attack.py`)

| solution | τ = 0.25 | 0.50 | 0.75 | smallest over c² = 0.1 to 0.5 at these times | report at c² = 0.25 |
|---|---|---|---|---|---|
| 1 | 2.48 | 2.51 | 2.41 | 2.08 | 2.00 (μ restricted from below) |
| 3 | 4.74 | 4.73 | 4.81 | 4.51 | 4.67, 4.71, 4.75 |
| 5 | 5.74 | 5.89 | 5.97 | 5.39 | 5.68, 5.87, 5.93 |
| (3,2) | 9.22 | 9.12 | 9.21 | 8.91 | 9.14, 9.06, 9.14 |

**Confirmed.** Smooth splines and all grid functions give the same value to 0.01. For solution 1 the report's value is smaller because it admits only μ above the ray bound; its own `ph_1f.log` has 2.50.
*Outside the window, c² = 0.25 fails:* solution 1 at τ = −0.22; solution 3 at −1.42; solution 5 at −1.17 and −1.75. **No constant c² works at all phases for solutions 3, 4, 5, and 7** (`window.py`; solution 5 needs c² < 0.153 at τ = −1.75 and c² > 0.241 at τ = 0). For solutions 1, 2, (3,2), and (5,1) the necessary intervals have a common part.

### 3.3 Attack
Data on the boundary of the cone at c² = 0.25, with the orthogonal part narrow in log x (width 0.06, 60 positions), in the core, near x = 1 (1−x from 3·10⁻⁴ to 0.37), near E₂, and simple profiles. The smallest cos² of the image with the axis, at τ = 0.25 to 0.75, is 0.62 (solution 1), 0.81 (3), 0.79 (5), 0.82 (3,2), against the needed 0.25. No datum leaves the cone.
*Narrow data, own integration along rays:* growth rate of the norm at most 1.06 to 1.21 (solution 1), 1.57 to 1.65 (3), 1.78 to 1.83 (5), 1.14 to 1.22 (3,2), against lower rate bounds 2.65, 3.06, 3.27, 2.54. On x = 1 the rate is κ = 0.386, 0.768, 0.859, 0.730. So narrow data cause no failure.

### 3.4 The instant inequality (3.3) (`instant.py`, `instant2.py`, `instant3.py`)
I use another form of the condition: γ′ ≤ max_s λ_min(F₀(γ,s)), F₀ = the form dQ/dt−2sQ without its γ′ term. A dense eigenvalue code and a fast code agree to 10⁻¹⁰. The equation of log γ is solved with a second-order step and iterated until the change per half period is below 5·10⁻⁴. Largest δ:

| solution | weight | report | here | c² over the period, mean of s |
|---|---|---|---|---|
| 1 | as published | +0.30 | **+0.22** | 0.16 to 0.53; 2.07 |
| 2 | as published | +0.13 | **+0.11** | 0.13 to 0.54; 2.45 |
| (2,1) | as published | closes at 0 | **+0.06** | 0.15 to 0.51; 2.05 |
| 3 | (2.006, −1.513, 0.765, 3.217), the best of `fine3.txt` | +0.04 | **−0.013, −0.011, −0.009** (140, 200, 260 points) | – |
| 3 | (1.95, −1.4, 0.7408, 3.15), that of `idw_3*.log` | closes at 0 on three grids | **−0.017, −0.014, −0.014** | – |

- **Cause of the difference.** (a) `cone.py` and `search.py` use a first-order step in t with 140 to 480 steps. My first-order code also closes for solution 3 (first weight) at 240 and 480 steps, and fails at 960. (b) The function `closes` in `search.py` returns "closed" if log γ has not fallen below −6 after four half periods, without periodicity. `solve` in `cone.py` accepts a change of 0.05 in log γ over the last half period. Near the limit the solution drifts down slowly, and both tests then accept it.
- *Search for solution 3.* I tried about 45 weights near the published one with the second-order step (`inst3_scan.log`, `inst3_b*.log`, `nm3*.log`). None closes at δ = 0. The best is (1.97, −1.5, 0.79, 4.2) with δ = −0.0026 (260 points) and −0.0023 (360 points). So the maximum is very close to 0, and a slightly better weight could reach a small positive value. That would still be no usable margin.
- So for solution 3 the sign of the best δ is **not decided**; the published +0.04 and "closes on three grids" are not confirmed. The status is the same as for solutions 4 and 5: OPEN.
- I did not repeat the searches for 4 and 5. Since the corrections to δ are negative, "does not close in the family searched" is not weakened.
- `check4.log` (the half-period map satisfies (1.1) with μ = e^{2∫s}) for solution 3 is a statement on the map. It does not show that the instant solution is periodic.

---

## 4. Compatibility with the reviewed criterion

### 4.1 The space W, L5, and the weight at x = 0 and x = 1 [derived]
- *At x = 1.* With w ~ (1−x), j(t,1) = (3/2)a_C−½+½(1−a_C) = a_C. So narrow data near C have the norm rate κ, and **the essential rate on W is κ**, the same as in the sup norm of δh. (The factor 1−x is the reason for this agreement; see "other exponents".)
- *At x = 0.* With w ~ x², rays leave through the center and j → −∞. There is no contribution to the essential rate.
- *Compactness.* Near the center the kernel of K is O(y/x) for y < x, also the part with V_x up to log(x/y). So w(x)K²/w(y) is bounded up to log², and K is Hilbert–Schmidt there. Near x = 1, (1−x)/(1−y) ≤ 1 for y < x. So K is compact on W, uniformly in t. With CONE_THEOREM Proposition 1 (rays) the proof of its Proposition 2 applies on W: outside |z| = e^{κH} the spectrum consists of isolated eigenvalues, and the eigenvectors are those of the smooth spaces, because smooth functions are dense. **So the sentence in the report is correct. The reason "Schwarz's inequality" alone gives boundedness and not this.** 
- *Other exponents.* For (1−x)^β the essential rate is κ+½(β−1)(1−κ). It is above κ for β > 1, and **above 1 for β > 3**. The published weights for solutions 3 and 4 have β = 3.15 to 3.22. This does not break the conclusion, because z₁ is above this rate (about 1.03 for solution 3, against ⟨s⟩ = 2.7). But the sentence "the essential rate on W is κ < 1" is false for these weights.

### 4.2 From W to (H1)
| requirement of REVIEW_DOMINATION | status |
|---|---|
| uniform relative margin | yes in W: the term m‖p‖² |
| the space X⁰ (sup norm of δh modulo constants) | **not directly.** Neither space contains the other. Elements of W can have δh unbounded at x = 0 (p ~ x^{−1.4}) and at x = 1 (p ~ 1/((1−x)log)). In X⁰ narrow data have N(p) = ∞. So {Q ≥ 0} ∩ X⁰ has empty interior in X⁰, and **{Q ≥ 0} itself never satisfies (H1) as written** |
| passage by the spectrum | correct for **one periodic orbit**: real simple z₁ of modulus above e^{H}, the rest of the spectrum modulo V smaller, essential rate κ < 1, the same eigenvalues on both spaces. REVIEW_DOMINATION 2.3 then gives a narrow cone in X⁰ |
| exclusion of ±E_tr | in the quotient E_tr = 0. The lift by DOMINATION Lemma 4 with the correction of REVIEW_DOMINATION 4.2 needs growth above rate 1 in the quotient, that is μ₊ > e^{2H}. This holds numerically in all cases |
| continuity along the orbit | yes: Q_t depends continuously on the state, for the instant form. For the map form the cone is given at one phase only; the cones at the other phases are the images, widened by the margin. This is equivalent to the spectral statement |
| zero drift | the full orbit has the period 2H; the orientation is odd in h, so the field is well defined on it |
| general limit set | **not available.** The report says so. The comparison of norms uses one period map |
| state frame [0,X] with X beyond C | taken from the reviewed frame change of DOMINATION [not checked again] |

**Important consequence.** For one periodic orbit, (1.1) at one phase and the statement "real, simple, dominant multiplier above e^H" imply each other, up to the choice of the norm. So the half-period cone transfers nothing to (H1) that the multiplier does not already give.

---

## 5. POSITIVE_SPLIT Proposition 1

**QUADRATIC_CONES is right. Proposition 1 of POSITIVE_SPLIT is false.** [derived, symbolic, num] (`plateau.py`)
- θ = h−h̄ gives xθ_x = xh_x−(h−h̄) = σ−θ. So θ constant forces σ = θ. Example: h = t+log x, a = 1, B = x has θ = σ = 1 and solves h_t = (B−x)h_x+(aB/x)θ exactly.
- Then c₂ = 2(2σ−3θ+θ³) = 0, V = 2θ is constant, and k̃ = 6−3 = 3. The value 8w/x−5 results only from the inconsistent choice σ = 0.
- *Solution 5, own kernel, τ = 0.75:* plateau of logarithmic length 3.5, σ/θ between 0.99 and 1.04, k̃ between 1.99 and 2.99 at its outer end. The formula 8w/x−5 would give −4.8 at the inner end.
- *Limit of the positive statement.* At τ = 2.5 the same quantity falls to −2.9 for w near the core, although θ² differs from 1 by less than 2 %. So positivity holds on an exact plateau and for most of the stored plateau soon after the passage, not at all phases.
- *Effects.* Consequences (i) and (ii) in POSITIVE_SPLIT lose their proof. Result 1 there ("negative even on the exact plateau") must be withdrawn. In COMPLEX_CONES 3.3 the sentence "On an exact plateau k̃ = 8w/x−5 takes both signs … so no path changes this for p" must be withdrawn; the computed shares in the same bullet do not use it. Proposition 4 and the budgets of POSITIVE_SPLIT are not affected.

*Lemma of 3.1.* On p = x^{z−1} the operator gives 1+3/(z+1). The critical line is Re z = (1−a₁)/2, and the largest real part is 1+6/(3−a₁). **Correct.** The explanation of the failure of a₁ = 1 is sound: 4 > λ₁.

---

## 6. Other remarks
1. *"Of the axes tested only h_x passes at all 8 phases"*: follows from Lemma A together with 2.2, item 4. It does not show that h_x is distinguished among axes that follow the rotation. The leading left vector does so by definition.
2. *Control loop3* "informative: a gap is not sufficient". By Lemma A(iii) some axis passes for some power of the map whenever the leading multiplier is real and simple. The failure shows that the overlap is small for that loop. I did not compute its angles.
3. *Controls with a leading complex pair* fail for every cone by Theorem 1. They test the code and not the formula.
4. *"Held out" solutions.* The weight was tested on new solutions after selection. But by 2.2 the quantity is almost the same function of X for all of them after the passage, so these are not independent tests.
5. *REVIEW_CONE 6.2* (resolvent bound) remains the better tool for one solution. Nothing here changes that.

## 7. Decision
**May later work build on it?**
- *Yes:* Theorem 1; Theorem 2; Theorem 3 with the estimate of 1.3; the plateau lemma; the exclusion of ω(u,Lu) at rate 1 in the form of 1.4; the correction of POSITIVE_SPLIT; (3.3) as a numerically closed inequality for solutions 1, 2, and (2,1).
- *No:* "the cone passes on all solutions" as evidence for (H1) on long periods or for a mechanism; the value +0.04 for solution 3; "invariant at every phase" as a cone field through the passage.

**What is established.** (a) Conditional theorem: the background inequality (3.3) with mean of s above 1 implies a real simple growing mode modulo V, and (H1) for that orbit. (b) Numerically, without error bounds: (3.3) has a solution for solutions 1, 2, and (2,1), with margins 0.22, 0.11, and 0.06. (c) Numerically: h_x makes angles with sum below 90° to the leading mode and its left vector at all sampled phases of eight solutions. The largest sum grows with the period, to 87° for solution 7.

**The headline may say:** "A quadratic form with axis h_x gives an explicit sufficient background inequality for a growing mode. It closes numerically for solutions 1, 2, and (2,1). Over a half period, h_x has enough overlap with the leading mode and its left vector on all computed solutions."
**It may not say:** that (H1) holds or is reduced to a verified inequality for solutions 3 to 7; that the margin growing with the period is favorable evidence; that the cone field passes through the passage of the zero of θ for solutions 3 to 7; that the absence of the old obstructions is support for this particular cone.

**Required corrections in the report:** 1.3; the row for solution 3 in the table of 3.2 and item 4 of its result; the values for 1 and 2; Lemma A with the overlap with v in "Limits of item 1"; the position of the window τ after the passage.

## 8. Not checked
Cited papers; the number of rates above 1; the searches for solutions 4 and 5; solution 6 and the drift solutions (3,1), (4,1), (6,1); the control runs; invariance without the quotient; the chain of shorter steps (4.2), which I quote from the report; the heuristic law H^{−2/3}; existence of the backgrounds. All numbers are in double precision without enclosure. The approximate solution 7 is only as good as its stored file.

## 9. Files (`review_quadratic_cones/`, run inside with `../.venv/bin/python`)
`flow.py` (own flow; writes segment maps to `data/`, which was removed; create it before a new run), `angles.py`, `window.py` (Section 2), `attack.py`, `conv.py` (3.2, 3.3), `instant.py` (first-order step), `instant2.py` (second order, dense), `instant3.py` with `instant_pieces.py` and `low.c` (second order, fast; compile as stated in `instant3.py`), `nm3.py` (local search for solution 3, stopped early), `plateau.py` (Sections 2.4 and 5), `run_*.sh`, `logs/`.

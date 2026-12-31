# Monotone quantities and order-preserving structure over the whole weak-censorship problem (2026-12-30)

One author (AI), one session, no second reader. Scripts and logs: `global_monotone/`.
Levels: **PROVED** (argument here, not refereed); **EXACT** (computer algebra); **NUMERICAL** (double precision, no error bounds); **CITED** (source and depth of reading in Section 1); **GIVEN** (project file named, not checked again); **CONDITIONAL**; **CONJECTURE**; **OPEN**; **REFUTED**.

Notation. Round model: Ric = 2dφdφ, regular center, labels y (outgoing cone) and v (ingoing ray), both equal to the initial radius. λ = ∂_v r = e^{−K}, ν = −∂_y r, W = 1−λ, h = ∂_r(rφ), θ = rφ_v/λ, m = Hawking mass, μ = 2m/r, a = μ/(1−μ), K_y = aν/r. K₂(y,v;f) = weak-field form of K. V(x) = label of the first singular central point of the datum x, V = ∞ if there is none.
(E): s∂_sK ≥ 2(e^K−1). (F): adding an independent massless field with data f raises W by at least K₂(f) (ORDER_PROOF.md 3.1).

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | No known global monotone or conserved quantity excludes a visible singularity. Each of them holds on the published visible singularities, so none can be violated there. The mass of a naked vertex is 0, as for a regular point | PROVED given the cited examples (2.2, 2.3) |
| 0.2 | One exact identity connects the vertex region with null infinity: T(y) = y + ∫_y^∞ W(y,v)dv, T = time at infinity. It has no sign in y, but under (F) it is monotone when matter is added | identity GIVEN; consequence PROVED given (F) (2.4) |
| 0.3 | **The round evolution is competitive, not cooperative, in the untrapped region.** Its inverse is order preserving. The sign changes exactly at trapped spheres | PROVED (4.1, 4.2) |
| 0.4 | **Pointwise orders fail.** There are data 1 ≥ data 2 in φ_v, in θ², and in m(r), for which data 2 collapse and data 1 disperse | PROVED for the blueshift at small amplitude (EXACT numbers); NUMERICAL for the outcome, two grids (4.3, 4.4) |
| 0.5 | No order given by signs of φ_v on intervals can work: three pulses always contain a pair that lowers K | PROVED at second order (4.3) |
| 0.6 | **The rescaled flow is not strongly order preserving** in C^ρ, ρ < 1/2, for any closed order that compares K = 1/3 with one state of the homoclinic family. So Hirsch's theorem does not apply there | PROVED given LYAPUNOV.md Lemma 1 (3.3) |
| 0.7 | **What survives: the positive semidefinite order on the covariance** Σ(w,w′) = Σ_j h_j(w)h_j(w′). The output K is monotone for it in all tests. The evolution does not preserve this order | output: NUMERICAL, 60 random pairs; failure for the evolution: PROVED (4.5, 4.6) |
| 0.8 | An independent field lowered the collapse threshold in 180 of 180 runs. The same profile in the same field raised it in 69 (sign +) and 71 (sign −) of 180 runs | NUMERICAL (4.5) |
| 0.9 | **The meagre part of a Hirsch-type theorem is free.** The data at which V is discontinuous are meagre, without any order. The order adds only a statement on measure | PROVED (5.1, 5.2) |
| 0.10 | The remaining data have V continuous. There the order excludes a stable visible singularity only together with compactness and one more inequality | CONDITIONAL (5.3) |
| 0.11 | **Vacuum: the matrix comparison theorem is empty.** Two vacuum cones with ordered curvature matrices have equal curvature matrices | PROVED (6.1) |
| 0.12 | Vacuum, one cone: adding twist to polarized axisymmetric data lowers the expansion on every generator. The reason is the negative curvature of the space of conformal classes. For a sphere as target the sign is the opposite | PROVED (6.3) |

**Plain meaning.** We asked if some quantity, or some rule "more in, more out", controls the whole collapse. Mass and area do not: visible singularities respect all their laws. The rule "a larger wave gives more collapse" is false for a wave in one field, because an inner wave can weaken an outer one. The rule "one more independent wave gives more collapse" passed every test. It is a rule for the result only, not for each moment of the evolution. So the strong theorems on ordered systems do not apply.

**Implication:** a global monotone quantity alone cannot prove weak censorship, and Hirsch's theorem cannot be used directly. The covariance order remains as one useful input for the round model. **Verdict: bad for the direct route, good for the choice of the remaining input.**

---

## 1. Prior work

Channels: web search (12 queries), Zenodo records, arXiv listing, GitHub repositories and issues including the Physics Commons issues (4 queries each; one Zenodo query failed). Hexagon and alphaXiv: only through web search. This is a short search. **No claim of novelty.**

| source | content | read |
|---|---|---|
| Enciso–Hirsch–Smith, [math/0605202](https://arxiv.org/abs/math/0605202) | strongly order preserving semiflows, prevalence | theorem statements |
| Feng–Wang–Wu, [1905.06787](https://arxiv.org/abs/1905.06787) | flows monotone for cones of rank k, in ℝⁿ | Theorems A, B |
| Feng and others, [2303.09691](https://arxiv.org/abs/2303.09691), [2412.17071](https://arxiv.org/abs/2412.17071), [1603.05129](https://arxiv.org/abs/1603.05129) | the same in Banach spaces | search extracts |
| Mawhin–Ortega–Robles-Pérez, [C. R. Acad. Sci. 2002](https://numdam.org/articles/10.1016/S1631-073X(02)02406-8/) | bounded solutions of the damped wave equation: a maximum principle holds only with damping c > 0 and 0 < potential ≤ c²/4 (three dimensions) | search extracts |
| Eschenburg–Heintze, [Manuscripta Math. 68 (1990)](https://link.springer.com/article/10.1007/BF02568760) | matrix Riccati comparison with singular initial values | abstract |
| Chruściel–Delay–Galloway–Howard, [gr-qc/0001003](https://arxiv.org/abs/gr-qc/0001003) | area theorem | abstract |
| Alexakis, [1506.06400](https://arxiv.org/abs/1506.06400) (uses Sauter's thesis, which I did not find); Mars–Soria, [1506.01545](https://arxiv.org/abs/1506.01545) | Hawking mass on null hypersurfaces | extracts; abstract |
| Klainerman–Luk–Rodnianski, [1302.5951](https://arxiv.org/abs/1302.5951) | trapped surface from a condition near one generator | abstract |
| Huneau–Luk, [2404.07659 and works cited there](https://arxiv.org/abs/2404.07659); [2506.21779](https://arxiv.org/abs/2506.21779) | high-frequency limits of vacuum: Einstein–massless Vlasov | search extracts |
| An–Tan, [2402.16250](https://arxiv.org/abs/2402.16250) | charged scalar field: several monotone properties of the real scalar field are lost | search extracts |

I found no use of monotone dynamical systems for gravitational collapse, and no statement of the covariance order.

---

## 2. Global quantities

2.1 **Table.** "Assumes" = does the proof assume censorship or predictability.

| quantity | statement and hypotheses | assumes | where it lives | effect on a visible singularity |
|---|---|---|---|---|
| ADM mass | ≥ 0 for complete asymptotically flat data with the dominant energy condition; conserved | no | spatial infinity | none: it is fixed before the collapse |
| Bondi mass and news | dM/du = −(1/4π)∫\|N\|² ≤ 0 (unit depends on normalization). M ≥ 0 needs a regular hypersurface that ends at the cut | regular null infinity up to u | null infinity | bounds the radiated energy up to the loss time u\*. It does not extend u\* (S1_SCRI.md Theorem 3: finite mass, infinity lost, no singularity) |
| Horizon area | nondecreasing under the null energy condition, if the horizon is future complete, or in two globally hyperbolic settings with a completion | **yes**, in one of these forms | event horizon | none: it needs a horizon |
| Hawking mass, inverse mean curvature flow | nondecreasing for connected surfaces, scalar curvature ≥ 0 (Huisken–Ilmanen) | no | one time-symmetric slice | gives a lower bound of the mass if a minimal surface exists. No minimal surface, no statement |
| Hawking mass, outgoing null cone | round: m_v ≥ 0 and m_u ≤ 0 where untrapped. Without symmetry: for special foliations, proved near shear-free cones. The limit is the Bondi energy only if the cuts become round | completeness of the cone | one cone, vertex to infinity | 2.3 |
| Bartnik mass | infimum of the ADM mass over admissible extensions; monotone under inclusion | no; the admissible class excludes horizons outside | bounded regions of a slice | tends to 0 on small regular balls. No lower bound at a vertex is known |
| Penrose inequalities | area ≤ 16πM². Time-symmetric case proved (Huisken–Ilmanen, Bray). General data: PENROSE.md 2; the public proof claims are not refereed | no as a theorem on data; its *motivation* assumes censorship | one slice | necessary condition for censorship. At the threshold the area can tend to 0, so it gives no gap |
| Bel–Robinson fluxes | flux ≥ 0 for Killing-type multipliers; exact conservation in flat space. Curved space: errors from the deformation tensors | no | slabs and cones | the scale is mass^{−1}: the energy may become infinite at the vertex. No contradiction |
| Christodoulou's round quantities | m monotone; K_y ≥ 0; K = ∫a dr/r on the past cone is infinite at a singular vertex; trapping criterion: enough mass in a thin annulus | no | past cone and its exterior neighborhood | the only ones that see the vertex. They give instability, not exclusion |
| 𝔅 and R on a vacuum generator | increase toward the vertex; no third pointwise quantity exists (LYAPUNOV.md Theorem 5) | no | one generator | blueshift rate only |

(The rows without a source in Section 1 state textbook facts that I did not open again.)

2.2 **Proposition 1 [PROVED].** *Let 𝒬 be an equality, inequality, or monotonicity that is a theorem for all solutions of a class, up to the first loss of null infinity. If the class contains one visible singularity, 𝒬 alone does not imply that generic data have none, and no visible singularity violates 𝒬.*
*Proof.* 𝒬 holds on that solution. ∎ The statement is trivial, but it decides the question for the table:
- Round scalar field, data of bounded variation: Christodoulou's visible singularities. Vacuum of limited regularity: Rodnianski–Shlapentokh-Rothman 1912.08478, Shlapentokh-Rothman 2204.09891 (GIVEN, as quoted in FULL_WCC_REDUCTION.md 6.2).
- So a proof must use smoothness or genericity. A global quantity can help only through its *equality case*, or through its *dependence on the data*. Sections 3 to 5 treat the second.
- *Scaling.* If x is a naked datum of size 1, the datum rescaled by ε has mass εM, area ε²A, and so on. So no relation that is homogeneous in the units, and no lower bound of a dimensional quantity, separates naked data.

2.3 **From the vertex to infinity along outgoing cones [PROVED, round case].** Let O be a visible vertex at retarded time u₀, with μ < 1 near it.
 - m = μr/2 → 0 at O. So m(O) = 0, equal to the value at a regular center.
 - On the future cone of O: M_B(u₀) = ∫ m_v dv ≥ 0, the energy that crosses this cone. There is no loss of mass at O, since m → 0 there. The Bondi mass has no forced jump.
 - M_B(u₀) can be changed by later ingoing data without change of the past of O. So it is a free number ≥ 0. **No inequality for the masses is violated or saturated by a naked vertex.**
 - The quantity that sees O is dimensionless: μ on the past cone, or K. μ is not monotone along cones (LYAPUNOV.md 3.4).
 - *Without symmetry.* The same comparison is weaker: the monotone foliation from the vertex to infinity is known only near shear-free cones, and the Hawking mass can have the wrong limit.

2.4 **The one identity that connects both ends.** T(y) = y + ∫_y^∞W(y,v)dv (GIVEN, SHELL_LIMIT.md 2.1). T(y) is the time at infinity at which the cone y arrives. A naked vertex V has T(V) < ∞. An event horizon at y_H has T(y) → ∞ for y → y_H.
 - T′ = c(y), the ratio of the clocks at infinity and at the center. c has no monotonicity in y (LOGCONVEX.md (3.1) has a negative term).
 - **Proposition 2 [PROVED given (F) in the finite form 4.5].** Adding an independent field f gives T(y;h,f) ≥ T(y;h) + ∫_y^∞K₂(y,v;f)dv as long as both cones exist. *Proof.* Insert (F). ∎
 - So the correct global statement is not "a quantity increases in time". It is "the delay at infinity increases when an independent field is added".

---

## 3. Theorems on ordered systems, and a test on the rescaled flow

3.1 **Statements** (CITED, 1). X = subset of an ordered separable Banach space, Φ a semiflow.
- *Order preserving:* x ≤ y ⇒ Φ_t x ≤ Φ_t y. *Strongly order preserving (SOP):* in addition, for x < y there are open U ∋ x, U′ ∋ y, and t₀ with Φ_{t₀}U ≤ Φ_{t₀}U′.
- *Convergence criterion:* SOP and Φ_T x > x for one T > 0 ⇒ Φ_t x tends to an equilibrium. *Limit sets:* no two points of a limit set are ordered. *Dichotomy:* x < y ⇒ ω(x) < ω(y), or ω(x) = ω(y) ⊂ equilibria.
- *Theorem 4 of Enciso–Hirsch–Smith:* strongly monotone system (cone with nonempty interior, orbits with compact closure). The data whose limit set consists of equilibria are prevalent. With the improved dichotomy, the convergent data are prevalent.
- *Theorem 7:* X = the whole space, eventually strongly monotone, each equilibrium irreducible (some derivative Φ′_τ is strongly positive). Then the data that converge to an equilibrium that is not linearly unstable are prevalent.
- *Topological version (Theorem 8):* open and dense, with an additional condition on infima or suprema of limit sets.
- *Mechanism.* On a line parallel to a positive vector the bad limit sets are strictly ordered. A separable space permits only countably many. So the bad set is shy.
- *Rank k (Feng–Wang–Wu, ℝⁿ):* strongly monotone for a cone of rank k ⇒ on an open dense set, the orbit is pseudo-ordered or converges to one equilibrium. For k = 2, a generic limit set without equilibria is one closed orbit.

3.2 **Lemma [PROVED].** *Let Φ be SOP for a closed order, e an equilibrium, and x_t (t ∈ ℝ) an orbit with x_t → e for t → −∞ and for t → +∞. Then no x_t ≠ e satisfies x_t > e or x_t < e.*
*Proof.* Let x₀ > e. SOP for the pair e < x₀ gives s₀, t₀ with Φ_t(x_{−s}) ≤ Φ_t(x₀) for s ≥ s₀, t ≥ t₀. So x_{t−s} ≤ x_t. Fix c, put t = s+c, and let s → ∞: x_c ≤ x_{s+c} → e. For c = 0 this gives x₀ ≤ e, a contradiction. The other case is the same. ∎

3.3 **Theorem 1 [PROVED given LYAPUNOV.md Lemma 1 and Theorem 1].** *Consider the rescaled flow of the round model on states with the C^ρ topology, ρ < 1/2. Let ≤ be a closed partial order for which one state S of the family in LYAPUNOV.md 2.3 (equal to K = 1/3 near the center, small smooth change near the past cone) is comparable with K = 1/3. Then the flow is not SOP for ≤.*
*Proof.* The orbit of S tends to K = 1/3 for t → −∞ in C^ρ and for t → +∞ in C^k. Use 3.2. ∎
- The hypothesis holds for the orders by φ_v, θ², m, or h at each radius, and for every closed cone that contains one nonzero smooth function that vanishes near the center.
- It can fail for a cone that contains no such function, for example {f : f(0) ≥ ½‖f‖}. In C^k with k large the past limit is not K = 1/3, so the theorem says nothing there. **So orders that read smoothness at the cone to high order are not excluded.** This is the same exception as in LYAPUNOV.md 2.7.
- Without the word "strongly" there is no contradiction: homoclinic orbits can exist in a weakly ordered system. But then the theorems of 3.1 do not apply.

3.4 **Other tests of a possible order.**

| fact | result |
|---|---|
| Threshold solution: one growing mode, multiplier 99.8, real and positive (FLOQUET_COUNT.md 7.3) | consistent with a strongly positive linear map |
| Hirschmann–Eardley solution with two fields: rates 2.58 and 0.26 ± 3.50i (EXAMPLES.md) | consistent: the leading rate is real |
| Rank k | the numbers of growing modes N = 0, 1, 2, 3, … on the known solutions do not give a common k. They do not exclude one. For k = 2 the conclusion "limits are closed orbits" would be the missing step "limits are echoing", for generic data. No cone is known |
| Three natural cones for the half-echo map | not preserved (GIVEN, FLOQUET_COUNT.md 4.4) |

---

## 4. The round Einstein–scalar system

4.1 **Signs [PROVED].** With θ = rφ_v and ζ = rφ_u in general double null coordinates, □φ = 0 gives
 (4.1) θ_u = −(r_v/r)ζ, ζ_v = −(r_u/r)θ.
A linear characteristic system of two equations preserves an order given by signs of (θ,ζ) if and only if the product of the two couplings is ≥ 0. Here the product is r_u r_v/r².
- Untrapped (r_u < 0 < r_v): negative. No choice of signs is preserved.
- Trapped (r_u < 0, r_v < 0): positive. The quadrant {θ ≥ 0, ζ ≥ 0} is preserved.
- **So the field equation becomes order preserving exactly at trapped spheres, after the outcome is decided.**
- Second-order form: (rφ)_uv = (r_uv/r)·rφ, and r_uv = r_u r_v·2m/(r²(1−μ)) < 0 in the untrapped region. The Riemann function of ψ_uv = −Pψ, P > 0, is of Bessel type J₀ and changes sign. For +P it is I₀ and positive.

4.2 **Theorem 2 (the inverse evolution preserves order) [PROVED].** In labels, h_y = K_y(h − ⟨h⟩), ⟨h⟩(y,v) = r^{−1}∫_y^vhλdw = φ, and K_y ≥ 0 in the untrapped region.
 *If h ≥ 0 on the cone y₁ (rays v ≥ y₁) and h(y,y) ≥ 0 at the center for y₀ ≤ y ≤ y₁, then h ≥ 0 on [y₀,y₁].*
*Proof.* Backward in y, h_{−y} = −K_yh + K_y⟨h⟩. So h(y,v) is a positive factor times the value at the later end of the segment (at y₁ or at the center), plus ∫(positive)·⟨h⟩. For given geometry the kernel is ≥ 0 and the problem is of Volterra type. Its iteration has nonnegative terms. ∎
- Forward, the coupling −K_y⟨h⟩ is negative. If h = 0 on a segment of rays and φ > 0 there, then h becomes negative at once. So {h ≥ 0} is not preserved. In flat space K = 0, and h is constant on rays.
- **The gravitational coupling K_y ≥ 0 is the term that breaks the order.** Its sign is the same sign that gives the blueshift.
- In Hirsch's terms the system for given geometry is *competitive*. Generic convergence is a theorem for cooperative systems. Competitive systems can contain, on invariant sets of codimension one, arbitrary dynamics of one dimension less (Smale's construction, not opened again).

4.3 **Weak field: same-sign pulses act against each other [PROVED; formula checked EXACT on five polynomials, `weak.py`].** With p = φ_v on the first cone and P(w) = ∫_w^Vp, at arrival of the ray V:
 (4.2) K₂(V) = ½V²p(V)² + ∫₀^V[p²w³/(V(V−w)) − pP w²/(V−w)²]dw.
*Proof.* A unit pulse at a gives θ_t(w) = aδ_a(w) − t/(w−t) for w > a, t < a, and 0 for t > a. For a < b the product integral on the cone t is −t − t²/(V−t) = −tV/(V−t). Then ∫₀^a tV(V−t)^{−3}dt = a²/(2(V−a)²). The diagonal part is ∫p²w²∫₀^w(V−t)^{−2}dt. The cut at t → V leaves ½V²p(V)². ∎
- **The mixed term of two disjoint pulses at a < b is −p_ap_b·a²/(V−a)².** It is negative for equal signs, for every pair.
- *Corollary (three pulses).* For signs ε₁, ε₂, ε₃ not all products ε_iε_j can be −1. So for every sign pattern on three intervals, some ordered change lowers K₂. **No order "ε(v)φ_v ≥ 0" is respected by K.**
- *Corollary (reversal).* Unit C¹ pulses I on [0.1,0.3], J on [0.4,0.6], V = 1. K₂(J) = 1.398042 and K₂(J+0.2·I) = 1.386659. J+0.2·I ≥ J in φ_v. Then θ² = v²φ_v² is ordered. Also m is ordered: 2m/r = mean over ρ ≤ r of (1−exp(−∫_ρ^rθ²/r)). For small amplitude K = s²K₂+O(s⁴) has the reversed order. PROVED.

4.4 **Strong field: the outcome is reversed [NUMERICAL]** (`nf.py`, `reverse.py`; own code for several fields, equal to `refcode/ref.py` within 1.3·10⁻¹¹; an exact rotation of the fields is respected to 3·10⁻¹⁶). Data s·J + e·I. Threshold s, 801 rays (401 rays differ by less than 4·10⁻⁵):

| e | same field, + | same field, − | independent field |
|---|---|---|---|
| 0 | 0.23000 | | |
| 0.05 | 0.23081 | 0.22885 | 0.22984 |
| 0.1 | **0.23130** | 0.22736 | 0.22935 |
| 0.2 | 0.23118 | 0.22325 | 0.22728 |
| 0.3 | 0.22925 | 0.21718 | 0.22338 |

- *Counterexample.* Data 2 = 0.2305·J has a trapped sphere. Data 1 = 0.2311·J + 0.1·I disperses. Data 1 ≥ data 2 in φ_v, θ², and m(r) on the first cone. Confirmed on 401, 801, and 1601 rays (`ctr.py`): largest K of data 1 is 2.506, constraint error 1.6·10⁻⁶ on the finest grid.
- "same, +" and "same, −" have equal θ² and equal geometry on the first cone, but different thresholds. So **no order that reads only the geometry or the energy density of the first cone can predict the outcome.**
- The effect is small here (0.6 %).

4.5 **The covariance order.** K depends on the data h = (h₁,…,h_N) only through Σ = Σ_jh_j⊗h_j (GIVEN, ORDER_PROOF.md 2.1). The states Σ form the closed convex cone of nonnegative kernels. Order: Σ ≤ Σ′ if Σ′−Σ is nonnegative. Adding an independent field f means Σ′ = Σ+f⊗f.
- **(F) for all backgrounds is the same as:** W is nondecreasing in this order, with W(Σ+f⊗f) ≥ W(Σ)+K₂(f). (Integrate along τf⊗f.) The amplitude ordering is the case f ∥ h.
- *Random test* (`indep.py`, 401 rays, 60 pairs (P,Q) of sums of 2 to 5 pulses with random signs). s_end = end of the regular interval for s·P with q·Q added. P and Q are scaled to threshold 1.

| added part | q = 0.1 | q = 0.3 | q = 0.6 | runs with a higher threshold |
|---|---|---|---|---|
| independent field: s_end | 0.9951 to 0.9999 | 0.955 to 0.9994 | 0.80 to 0.991 | **0 of 180** |
| same field, +Q | 0.91 to 1.09 | 0.73 to 1.26 | 0.43 to 1.47 | 69 of 180 |
| same field, −Q | 0.91 to 1.09 | 0.72 to 1.25 | 0.42 to 1.48 | 71 of 180 |

- For the independent field s_end also decreased from each q to the next. The smallest value of W(h₁,h₂)−W(h₁)−K₂(h₂) over all rays was −1.9·10⁻¹¹, that is rounding. The search is random, not adversarial, on one grid.
- Level of (F): PROVED on the first cone, for dust, and with a smaller constant for small slope (ORDER_PROOF.md 4, ORDER2.md Theorem A). OPEN for strong data.

4.6 **Theorem 3 (the evolution does not preserve the covariance order) [PROVED].** *There are Σ ≤ Σ′ whose evolved states on a later cone are not ordered.*
*Proof.* Let Σ = h⊗h, Σ′ = h⊗h+ε²f⊗f with h = s·v, f = v². On the cone y the field with data h changes by ε²δh, because the geometry changes. So Σ′_y−Σ_y = ε²(δh⊗h_y+h_y⊗δh+f_y⊗f_y)+O(ε⁴). At first order in y, δh = y·s·k_f θ_v + O(y²), up to O(s³). Here k_f = v^{−2}∫₀^vθ_f² = 4v³/45 and θ_v = v/2, so δh = (2ys/45)v⁴. This is not in the span of h_y and f_y for small s and y, since these are close to multiples of v and v² (also modulo constants). Choose a functional ℓ₁ with ℓ₁(h_y) = ℓ₁(f_y) = 0 and ℓ₁(δh) = 1, and ℓ₂ with ℓ₂(h_y) ≠ 0. On span(ℓ₁,ℓ₂) the form has the entries O(ε⁴), ε²ℓ₂(h_y)+O(ε⁴), O(ε²). Its determinant is −ε⁴ℓ₂(h_y)²+O(ε⁶) < 0. ∎
- So "order preserving semiflow on covariances" is false. Only the output W can be monotone.
- The reason is precise: the order in 4.5 compares with the *old* field, but the new geometry has changed the old field. The same term prevents a cone-by-cone proof of (F) (ORDER_PROOF.md 6.4, 6.6).

4.7 **Part of the system that is order preserving.** With the scalar feedback removed, all couplings in the response (I) of ORDER2.md (3.1) are ≥ 0 (GIVEN, ORDER2.md 2 and 6.3). So geometry plus prescribed θ² is cooperative. The scalar feedback b is the only term without sign.

---

## 5. Weaker structures and the Hirsch-type statement

5.1 **Proposition 3 [PROVED; hypothesis: Baire data space and Cauchy stability on compact regions].** *The set of data at which V is discontinuous is meagre. In particular the singular data that are limits of data without a singularity are meagre.*
*Proof.* {V > v} is open, since it says that a compact triangle is regular. So V is lower semicontinuous, and arctan V is continuous on a residual set. In the second statement V jumps from a finite value to ∞. ∎
- So the *category* conclusion of Hirsch's theorem, for thresholds, needs no order.

5.2 **Proposition 4 [CONDITIONAL on K nondecreasing in the amplitude].** *On each line s·h, V is nonincreasing, so it has at most countably many jumps. So for each h and almost every amplitude, s·h is not a jump point. The jump set is a null set for each law "fixed h, amplitude with a density".*
*Proof.* A ray v < V(s′) that arrives regularly for s′ has K(v,v;s) ≤ K(v,v;s′) < ∞ for s < s′. With the extension theorem used in REDSHIFT.md 3.1, V(s) ≥ V(s′). A monotone function has countably many jumps. ∎
- This is the exact analog of the counting step in 3.1. It is what the order adds: a lower semicontinuous function alone can be discontinuous on a set of positive measure.
- It is not the statement "shy". For this one needs monotonicity along *parallel* lines h+τf in the same field. 4.4 and 4.5 refute that.
- For additional independent fields (F) gives more: V(h,f) < V(h) for every singular h and every f that is not constant on [0,V(h)]. *Proof.* Let v_n ↑ V with K(v_n,v_n;h) → ∞. If all these rays arrived for (h,f), then 1 > W(h,f) ≥ W(h)+K₂(f) → 1+K₂(V,V;f). Contradiction. ∎

5.3 **What remains: V continuous.** The order says that a stronger datum is singular *earlier*. It does not say that it is *trapped*. An interval of visible singularities with V(s) decreasing continuously is compatible with the order. This is the difference from Hirsch's setting, where the limit is an equilibrium of known type.
- *One mechanism is known.* If the stronger datum had the same singularity, only shifted, then K(y+δ,v+δ) ≥ K(y,v) would hold at all labels, also outside the past cone. For a visible echoing solution whose future cone has mean a₊ < κ this is false (GIVEN, AMPLITUDE.md Theorems 1, 2). So the order gives N ≥ 1 for such a solution.
- **Statement (H) [CONDITIONAL; round model, smooth data].** *Assume*
 1. (E_lin) of AMPLITUDE.md, that is, the order at each limit solution, with a definite rate;
 2. compactness: the rescaled solution of a generic naked datum has a compact limit set, and this set is one echoing or self-similar solution Z, regular on both cones, with a₊ < κ;
 3. the data with limit Z lie in the stable set of Z, of codimension ≥ 1 when N ≥ 1, and only countably many such stable sets, or one meagre union, occur.
 *Then the naked data at which the first singular point is visible are meagre.*
 *Proof.* Proposition 3 removes the jumps. For the rest, 1 and 2 give N ≥ 1, and 3 gives a meagre set. ∎
- **First unproved line: (E_lin), or (F) for strong data.** Second: assumption 2. LYAPUNOV.md Theorem 2 shows that assumption 2 cannot come from a monotone functional of finite order. So the order does not remove the compactness problem.
- (H) treats the *first* singular point only.

5.4 **Test of other weaker structures.**

| structure | needed | result |
|---|---|---|
| Rank-k cones | a cone invariant for all states, compactness, exponential separation | no candidate; the conclusion does not decide visibility |
| Monotone output for a narrow cone of directions near h | s∂_sK ≥ c > 0 uniformly up to the singular label | holds near each fixed regular label by continuity, if (E) holds. Uniformity at the singular label is OPEN. The width of the cone must shrink in some cases: e/s ≈ 0.4 in 4.4 already reverses the outcome |
| Strong order near the past cone, where the blueshift is large | θ_t = aθ+ζ: the diagonal term dominates | the sign of θ at the cone is preserved while aθ dominates ζ. Lemma 1 of LYAPUNOV.md uses exactly this region for the homoclinic orbits. So this order is not strong in C^ρ |

5.5 **Controls.**
- *Sigma model with the stable visible solution.* The angular variable F of a sphere has a point of largest circle. A rotation argument as in 4.5 needs a linear target. By 6.3 the first-cone order has the wrong sign for a sphere. So the structure is absent where censorship fails. **Good.**
- *Homoclinic orbits.* They contradict a strong order of the state (3.3). They do not contradict a monotone output: V and K at fixed labels are not functions of the rescaled state.
- *Canonical energy indefinite in vacuum.* It excludes "each perturbation has the same sign of the response". The covariance order does not claim this for the same field: 4.5 shows both signs there.
- *Same sign of successive passes* (INTERFERENCE.md 0.3): that kernel concerns one linear pass after another. It gives no order of data, since (4.2) has negative mixed terms.

---

## 6. Vacuum without symmetry

6.1 **Matrix comparison on a cone.** In a parallel frame on a null generator, S = χ (second fundamental form as a symmetric 2×2 matrix) satisfies S′ = −S²−R, R_ij = Riem(e_i,L,e_j,L).
- *Theorem (Eschenburg–Heintze type; CITED, abstract).* If S₁−S₂ is initially ≥ 0 (or S_i ~ 1/s at the vertex) and R₁ ≤ R₂ for all s, then S₁ ≥ S₂ as long as both exist. *Proof for regular initial values.* D = S₁−S₂ satisfies D′ = −(XD+DX)+(R₂−R₁), X = ½(S₁+S₂). So D is a congruence of its initial value plus an integral of nonnegative matrices. ∎
- **Theorem 4 [PROVED].** *If both cones are vacuum and R₁ ≤ R₂ at a point, then R₁ = R₂ there.* *Proof.* tr R = Ric(L,L) = 0 for both. So R₂−R₁ ≥ 0 has trace 0. ∎
- **So the order of the curvature matrices contains no pair of different vacuum cones.** Comparison with flat space: R ≥ 0 and vacuum imply R = 0. The theorem is useful only for a comparison of traces, or if matter is added: Ric(L,L) enters as a nonnegative multiple of the identity.

6.2 **What is true for vacuum on one cone [PROVED].** Let 𝒟² be the area density and X the conformal class of the section metric, a point of the hyperbolic plane. In affine length 𝒟″ = −¼|X′|²𝒟. *If |X̃′| ≥ |X′| at each s, with equal initial 𝒟 and 𝒟′, then 𝒟̃ ≤ 𝒟, and the expansion is θ̃ ≤ θ, as long as 𝒟̃ > 0.*
*Proof.* (𝒟̃′𝒟−𝒟̃𝒟′)′ = −¼(|X̃′|²−|X′|²)𝒟𝒟̃ ≤ 0. ∎
- X is free data on a cone. So this is a monotone map from the squared shear, for each generator, to the expansion on the *same* cone. It says nothing on the next cone. There the shear has evolved by an equation of the type (4.1), with the same product of signs.

6.3 **Theorem 5 (an analog of an independent field in vacuum) [PROVED, one cone].** *Let the data on the cone be axisymmetric. The polarized classes X form a geodesic of the hyperbolic plane. Let x(s) be the position on it and n(s) the distance from it, so |X′|² = c(n′²+cosh²n·x′²), c > 0. If the twist part n is added to polarized data with the same x(s) in affine length and the same initial 𝒟, 𝒟′, then 𝒟 and the expansion decrease on every generator. They decrease strictly after the first point where n ≢ 0.*
*Proof.* n′²+cosh²n·x′² ≥ x′². Strict where n′ ≠ 0. Use 6.2. ∎
- The reflection φ → −φ changes the sign of n. So the first-order response of all even quantities to n is zero, and the response is quadratic, as for an independent scalar field in 4.5.
- For a scalar map into a surface with metric dn²+f(n)²dx² the same proof needs f ≥ 1: true for curvature ≤ 0, **false for the sphere (f = cos n)**. This agrees with the sigma model.
- **CONJECTURE (vacuum form of (F)).** On a polarized axisymmetric vacuum background, the second-order response of the blueshift at an interior vertex to a twist perturbation is ≥ 0. No test was made. Reason for doubt: the canonical energy is indefinite for each helicity at a homothetic vertex (TWO_PLUS_TWO.md Theorem 7). That theorem does not decide the sign, since the blueshift response is another quadratic form.
- For general vacuum backgrounds there is no reflection. The first-order response is then not zero, and it has both signs. So there is no order of this type.

6.4 **High-frequency waves.** Weak limits of vacuum solutions carry an effective massless Vlasov matter, a nonnegative measure (CITED, 1). Nonnegative measures form a convex cone. "Adding high-frequency waves" is so the general vacuum candidate for "adding an independent field". It is an order for limits in a weak topology. There Cauchy stability in the sense of FULL_WCC_REDUCTION.md (X2) is not available, so it gives no density of good smooth data. HEURISTIC.

6.5 **Trapped surface criteria.** Christodoulou 0805.3880 and Klainerman–Rodnianski need a lower bound of ∫|χ̂|²du in *every* direction. Klainerman–Luk–Rodnianski need it near *one* generator. At leading order in the pulse length the outgoing expansion is 2/r − r^{−2}·∫r²|χ̂|², so it is monotone in the incoming energy per direction. The corrections are small only because the pulse is short. So these theorems are a monotone map on a class with two separated scales, and not an order on all data. At a naked vertex the pulse must be short at infinitely many scales, which smooth exterior data do not permit (FULL_WCC_REDUCTION.md 6.4).

---

## 7. Verdict

| route | verdict |
|---|---|
| A global quantity (mass, area, flux), alone or combined | **excluded** as a proof: Proposition 1, and 2.3 for the masses |
| Hirsch's theorem for the rescaled flow | **excluded** for the pointwise orders and for low-order topologies (Theorem 1). Open only for orders that read high-order smoothness at the cone |
| Pointwise order of data ⇒ order of outcome | **refuted** (4.3, 4.4) |
| Covariance order for the output, round model | **real and useful, not sufficient.** It gives: a measure version for thresholds, earlier singularities, and N ≥ 1 for visible echoing solutions with a₊ < κ. It does not give trapping or compactness |
| Vacuum | the matrix order is empty. One-cone results are true. The twist response at an interior vertex is a new, testable statement |

**A global monotone structure is not a route to weak censorship by itself.** The covariance order can replace one of the two open inputs in the round model, the instability, for echoing limits. The other input, compactness, stays open.

**Next steps, in this order.**
1. Prove (F) for the covariance, not only (E). Every step can use an arbitrary background and a *linear* added field. Attack it with an optimizer first: the test in 4.5 is random only.
2. Compute the twist response of 6.3 on the Kasner vertex. A negative value ends the vacuum analogy at small cost.
3. Do not search for further pointwise orders in one field.

## 8. Check first
1. 3.3 uses LYAPUNOV.md Lemma 1 (backward limit in C^ρ), which is unrefereed.
2. 4.2: the sign of K_y and the treatment of the center.
3. 4.6: the order of the limits ε → 0, then small y and s.
4. 5.3 (H): assumption 3 hides the construction of stable sets in the smooth class.
5. 4.5: one grid (401 rays), tolerance 10⁻⁵ in s_end, random data only.
6. 6.3 compares data at equal affine length. Another choice of parameter gives another statement.
7. Table 2.1: the rows without a source in Section 1 are from memory.

## 9. Files (`global_monotone/`; first `. ./env.sh`, then `../.venv/bin/python`)
weak.py (4.3), nf.py (code for several fields, with check against ref.py), reverse.py and reverse.log (4.4), indep.py, indep.jsonl, indep_sum.py, indep.log (4.5), ctr.py, ctr.log (4.4, the explicit pair).

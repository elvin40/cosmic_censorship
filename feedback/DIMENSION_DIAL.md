# Dimension as a continuous parameter for vacuum cone vertices, and the second-order term at D = 4 (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `dimension_dial/`.
Levels: **PROVED** (argument here, not refereed); **SYMBOLIC** (exact algebra); **NUMERICAL** (double precision, precision stated, no error bounds); **CITED** (file or paper named); **CONJECTURE**; **REFUTED**.
[HD] = HIGHER_DIM.md, [Inv] = INVERSION.md, [SH] = STABLE_HIDDEN.md, [Cat] = EXACT_CATALOGUE.md. M4 = assumed lemma of TOP_DOWN_2.md, Section 3.
D = spacetime dimension, n = D−2, ε = D−4, N = past cone of the vertex O, "rate" = growth per unit of −log(scale). A cone is g = −dτ²+τ²h with Ric(h) = −n h.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | The statement "rate D−3" is in [Inv] Theorem 3, not in [HD] or WHY_FOUR.md. It holds for nonflat cones, D ≥ 5, smooth at N, **whose conformal class at N contains an Einstein metric**. It is one growing mode among several, in D-dimensional proper time. [HD] has the numerical value 3/2 for D = 6, in units that are half as large | CITED, checked (Section 1) |
| 0.2 | **The premise "the mode is neutral at D = 4" is false.** At D = 4 the formula gives rate 1. The border of stability is rate 0, which the formula reaches only at D = 3. At D = 4 the mode coincides with a symmetry mode that itself grows with rate 1 | PROVED (1.2) |
| 0.3 | The continuation to real D is **not unique**. "Analytic at N" and "Einstein class at N" agree at D = 6 and at D = 4, and differ between | NUMERICAL (2.2) |
| 0.4 | With the Einstein class kept, the physical mode has rate exactly 1+ε, and its profile converges to the time shift as ε → 0. The second solution (difference divided by ε) has a logarithm at N, so it is not smooth. **At D = 4 one mode is lost, and no neutral or additional smooth mode remains** | PROVED for the profile and SYMBOLIC for the logarithm on the simplest member; simplicity of the rate 1 NUMERICAL (2.3) |
| 0.5 | With analyticity at N kept, the same D = 6 mode goes from 3 to **5.7382** at D = 4, not to 1. So "rate D−3 → 1" depends on the continuation | NUMERICAL, 56 and 40 nodes agree to 5 digits (2.4) |
| 0.6 | The limit object is **flat Minkowski space** plus a field without weight in the Einstein equations (the logarithm of the radius of a "0-dimensional sphere"), which solves u_tt = Δu+e^{2u}. For the other limit, S^p×S^q with p, q → 1, it is a flat quotient of Minkowski space with toroidal sections of N. No nonflat D = 4 vacuum vertex appears | PROVED for the equations; NUMERICAL for the convergence |
| 0.7 | **The coefficient c of a² has no invariant meaning at rate λ ≠ 0:** a → a−(c/λ)a² removes it. In D = 6 its value for the 3/2 mode is +1.094 at the center and −0.603 at N | PROVED; values NUMERICAL (3.1, 3.2) |
| 0.8 | At D = 4 the merged mode is a symmetry, with a′ = a exactly, so c = 0 in the adapted amplitude. The part of the second-order term with the Raychaudhuri sign is positive, but it has the factor ε/(ε+2) → 0 | PROVED; integral NUMERICAL (3.3) |
| 0.9 | A second test on a **nonflat** D = 4 vertex: Kasner continues to all D with a twist mode of rate 2/(D−1). At D = 4 this is 2/3 and not neutral. Its quadratic coefficient is 0 by reflection symmetry | SYMBOLIC, D = 4, 5, 6 (3.4) |
| 0.10 | Nothing here excludes, supports, or produces a stable naked vacuum limit set in D = 4 | conclusion (Section 4) |

**The dichotomy on one number.** The number that decides is λ(D = 4), not c. If λ(4) were 0, the sign of c would decide between trapping and dispersal. Since λ(4) = 1 ≠ 0, c decides nothing. The proposed selection principle is REFUTED for this family.

**Plain meaning.** We treated the dimension of space as a dial and turned it from six toward four. The hope was that the disturbance that destroys the six-dimensional examples becomes exactly balanced in dimension four, so that a finer calculation would decide. It does not become balanced. It still grows, and it turns into the trivial change "the same event, a little later". The example itself becomes empty flat space at the same time.

**Implication:** dimension four is special here because the examples disappear, not because their instability is balanced. The dial gives no information on four-dimensional collapse. **Verdict: bad for the idea (it is refuted), neutral for M4 and for both conjectures.**

## 1. The statement "rate D−3", and the conventions

1.1 **Source.** [Inv] Theorem 3: with Δ_hf = (n+1)f, f > 0, and k = ∇²f−f h, the tensor τk is the gauge solution from the field ∇(τf) (shift of O, rate 1). For transverse trace-free k the exponent equation is s(s+n) = const, and s = −1 is a solution. So s = −(n−1) is one too, which gives rate n−1 = D−3.
- Check for **real** p, q (`exact.py`, SYMBOLIC; the eigenvalue at one rational point p = 7/3, q = 5/4): on dr²+a²S^p+b²E^q the tensor k is trace-free and divergence-free on the constraint, and the eigenvalue is 1−n exactly.
- At n = 2 the two exponents coincide at −1. This is a double root of the exponent equation at rate 1, and not a zero rate.

1.2 **Conventions.**

| quantity | D-dimensional proper time (this file, [Inv]) | [HD] time u (4-dimensional metric) | at D = 4 |
|---|---|---|---|
| conversion, internal dimension q = D−4 | R | λ_HD = 2R/(q+2) | equal |
| shift of O by a field ∇(τf) | 1 | not visible (coordinate condition used up) | 1 |
| shift of u | (q+2)/2 | 1 | 1 |
| [Inv] Theorem 3 | D−3 = 1+q | 2(1+q)/(q+2); 3/2 at D = 6 | **1** |
| border of stability in [SH] 2.2 | **0** | **0** | **0** |
| Kasner mode 2/3 (counted as growing) | 2/3 | – | 2/3 |

- "Rate 1 = time shift" and "border at rate 0" use the **same** normalization and do not conflict. Shift modes are removed from the count because they are symmetries, and not because rate 1 is the border.
- A mode of rate between 0 and 1 counts as growing. The Kasner mode is the example. So "rate D−3 minus 1 = ε" is not a growth rate. It only compares a perturbation with the shift.
- Every growth rate has a scale-invariant sign only relative to 0. The formula has rate 0 at D = 3, where vacuum is locally flat and the proof does not apply.

1.3 **Corrections of the earlier wording.**
- "Smooth cone solutions have a growing mode of rate D−3" needs the Einstein condition (0.1).
- D−3 is not the largest rate. In D = 6, members 1 to 3 have larger ones ([HD] 3.3).
- For D = 5 the theorem has no known example of the form S²×S¹, because S²×S¹ has no Einstein metric in its class. [HD] has no vertex value for D = 5. Its D = 5 entries are lifted lines and the cones of Cicortas. So there is no D = 5 number to reproduce in this ansatz.

## 2. Part (A): D = 4+ε

2.1 **Ansatz.** h = dr²+a²dΩ_p+b²E_q, with a(0) = 0, a′(0) = 1, b(0) = b₀, p+q = n, and Ric(E) = λ_E (E = unit sphere if λ_E = q−1). The equations contain p, q, λ_E as real parameters:
 a″/a+(p−1)(a′²−1)/a²+q a′b′/(ab) = n, b″/b+(q−1)b′²/b²−λ_E/b²+p a′b′/(ab) = n.

| path to D = 4 | why it is natural | limit object |
|---|---|---|
| **p = 2, q = ε**, λ_E = 1 | keeps the round S² of an ordinary 3+1 vertex. It is the An–Zhang system with κ² = q/(q+2) | flat space plus a test field (2.3) |
| p = q = 1+ε/2, unit spheres | both factors equal, Einstein class = equal radii | 2.5 |

 For λ_E = 1 and q < 1 the internal "Einstein space of positive Ricci curvature" exists only as a parameter of the equations.

2.2 **Two continuations.** Near N, with x² ~ distance to N, h has an even expansion plus a free term g_n xⁿ.

| | condition | regularity for non-even n | rate D−3 |
|---|---|---|---|
| Branch S | no xⁿ term: analytic at N | analytic | not a rate |
| Branch E | Einstein class at N: radius ratio S²/R² = λ_E/(p−1) | finite: a term (distance)^{n/2} | exact |

 At n = 4 and n = 2 the conditions agree. The reason is that at even n smoothness forces the obstruction to vanish: at n = 4 the Bach tensor, and at n = 2 the difference of the radii, which appears with the factor 1/q. This explains the values 1.44 and 1.57 of [HD] at n = 2.1 and 1.9 (reproduced: 1.4364 and 1.5668).

2.3 **Branch E** (`einstein.py`, NUMERICAL, 6 digits). b₀ of the first members with p = 2:

| D | 8 | 7 | 6 | 5 | 4.5 | 4.1 | 4.02 | 4.001 | limit |
|---|---|---|---|---|---|---|---|---|---|
| first | 0.25963 | 0.34546 | 0.46566 | 0.65310 | 0.79546 | 0.95214 | 0.99009 | 0.99950 | **1** |
| second | 0.04073 | 0.05928 | 0.08020 | 0.10426 | 0.11773 | 0.12928 | 0.13168 | 0.13225 | 0.1323 |
| rate of k-mode | 5 | 4 | 3 | 2 | 1.5 | 1.1 | 1.02 | 1.001 | 1 |

 In each case tested (first member; for D ≤ 4.1 the second) k·e^{(n−1)r} tends to a nonzero constant. This is the regularity that the theorem needs.
- **The limit [PROVED].** At q = 0 the equation for a gives a = sinh r, so the base is Minkowski space. With ψ = log(τb) the other equation is □ψ = e^{−2ψ}, that is u_tt = Δu+e^{2u} for u = −ψ. The factor of the stress of ψ in the 4-dimensional Einstein equations is q/(q+2) → 0.
- *First member:* b = cosh r, so u = −log(t_*−t): homogeneous blow-up of the test field.
- **Limit of the mode [PROVED].** At q = 0, f = cosh r and ∇²f = f h on hyperbolic space. So k has only the internal component (b′/b)sinh r−cosh r. This is minus the derivative of ψ under the time translation ∂_t = cosh r ∂_τ−τ^{−1}sinh r ∂_r. **The growing mode converges to the time shift**, for every member.
- *The lost partner [SYMBOLIC, first member].* The shift is 1/T, T = t_*−t. The rate-1 solution log(T²−x²)/T also solves the linearized equation. It is singular at N, where T = x. So the double root gives a logarithm in space, and no smooth mode of the type s·e^{s}. In the computed spectra at q = 0 the rate 1 is simple.

2.4 **Branch S** (`smooth.py`, `smooth_down.py`; analytic basis, Newton continuation; units of [HD]).

| D | first D = 6 member: rates | second D = 6 member: rates |
|---|---|---|
| 6 | 1.50000, 1, −0.14688 | 4.74829, 1.50000, 1, −0.18655 |
| 5 | 2.45478, 1, −0.29516 | 11.15983, 2.47642, 1, −0.2943 |
| 4.1 | 5.08248, 1, −0.43834 | 46.4646, 5.66058, 1, −0.5012 |
| **4** | **5.73818**, 1, −0.46022 | 59.673, 6.5477, 1, −0.5381 |

- The number of growing modes (1 and 2, shift not counted) is constant from D = 6 to D = 4. No rate crosses or approaches 0.
- The first D = 6 member arrives at the **excited** test-field solution with b₀ = 0.13226, while on branch E it arrives at b₀ = 1. So even the limit of the background depends on the continuation.
- The homogeneous solution at D = 4, continued on branch S, gives only the Ricci-flat product ℝ³×(cone over E_q). This is identified from the exact solution −dT²+T²(1−q)^{−1}E_q+dx² [PROVED that it is Ricci-flat; identification NUMERICAL], with rates 1 and 2(q−1)/(q+2). It is not connected to the D = 6 members in this way.

2.5 **S^p×S^q, p = q = 1+ε/2** (`einstein.log`). First member: b₀ = 0.8324, 0.9090, 0.9524, 0.9804, 0.9901 at D = 4.4, 4.2, 4.1, 4.04, 4.02, close to 1/p. The limit is h = dr²+sinh²r dθ²+cosh²r dz², which is hyperbolic. So g is flat: Minkowski space with a boost identification. N has toroidal sections, so this is not a vertex with spherical past cone. k ≠ 0 there (constant −1.276), but it is locally a gauge solution.
- The other members have b₀ → 0, about 0.4(p−1) for the second. They have no limit [NUMERICAL].

2.6 **Answer to (A).** The ansatz has a homothety orthogonal to hypersurfaces for every ε. In D = 4 this implies flatness (ledger 3.4). So a nonflat D = 4 vertex, which needs twist, cannot be a limit of this family.

2.7 **Controls.**

| control | expected | found |
|---|---|---|
| D = 6, members 0 and 1 | 3/2; 4.7483 and 3/2; −0.147, −0.187 ([HD]) | 1.50000; 4.74829 and 1.50000; −0.14688, −0.18655 |
| b₀ at D = 6 ([Inv]) | 0.465664, 0.0802024 | 0.465664, 0.080202 |
| **D = 8, S²×S⁴ (new)**, two members | D−3 = 5, that is 5/3 | 1.66667 and 1.66666; S²/R² gives y\* = 1.80000 |
| Kasner, D = 4 | 2/3 | 2/3 |
| D = 5 | no value exists in this ansatz (1.3) | – |

 At D = 8 there is one more growing mode in the same symmetry class, rate 0.794 and 0.822 in [HD] units. So the first member has two there [NUMERICAL, 48 and 64 nodes].

## 3. Part (B): the second-order term

3.1 **c is removable [PROVED].** Let a′ = λa+ca²+O(a³) with λ ≠ 0. Put b = a−(c/λ)a². Then b′ = λb+O(a³). So the sign of c is a property of the chosen amplitude. It has a meaning only for λ = 0, where the change of variable does not exist. By 1.2 no mode of the family has λ = 0 at D = 4.

3.2 **Values** (`second.py`, NUMERICAL, 48 and 64 nodes agree in all digits shown). Amplitude X = −(change of the logarithm of the internal radius) at the point x₀; X′ = λX+cX²; branch S, first member.

| D | λ | c at the center | c at x = ½x_N | c at N | focusing part Φ |
|---|---|---|---|---|---|
| 6 | 1.5 | **+1.0938** | +1.1159 | **−0.6032** | 1.14419 |
| 5 | 2.45478 | 1.8693 | 1.9985 | 2.5550 | 0.27224 |
| 4.1 | 5.08248 | 3.4829 | 3.9245 | 5.2658 | 0.02845 |
| 4.01 | 5.66542 | 3.8086 | 4.3356 | 5.8989 | 0.00321 |
| 4 | 5.73818 | 3.8488 | 4.3874 | 5.9807 | **0** |
| 4, shift, homogeneous solution | 1 | 0.5 | 0.5 | 0.5 | 0 |

- For the shift the exact amplitude is X = −log(1−a), a′ = a. So c = ½ for X, and c = 0 for a. Same mode, two values.
- In D = 6 even the sign changes between two points of the same solution.

3.3 **The Raychaudhuri sign.** In the reduced system the focusing term is (ln g)_x = κ²xχ_x², κ² = ε/(ε+2). It is the squared shear of the radial null rays, caused by the different rates of the two radii. Its second-order part from the first-order mode is
 Φ = κ²∫₀^{x_N}x(∂_xv₁)²dx ≥ 0, with v₁(center) = 1.
- It has one sign for every ε > 0, toward focusing. For the shift of the homogeneous solution the integral is 5/6 at ε = 0, so Φ = (5/12)ε+O(ε²). The computed value at ε = 0.01 is 0.00426.
- **c does not inherit this sign.** The complete second-order term also contains the cross term between background and second-order mode, and the nonlinearity e^{2χ}. At ε = 0 only the nonlinearity remains. For the shift, all second-order terms together are a displacement of the exact solution, whatever Φ is.
- At D = 4 the base stays exactly flat to all orders within this ansatz, so no trapped sphere forms for either sign of the amplitude. **Neither "hidden" nor "dispersal" is selected.** (On the path p, q → 1 the limit class is polarized Einstein–Rosen waves. There the field equation is exactly linear, so c = 0 also; SECOND_ORDER.md (2.1).)

3.4 **A nonflat D = 4 vertex: Kasner** (`kasner.py`). The exponents p₁ = −(D−3)/(D−1) and 2/(D−1) (D−2 times) satisfy both Kasner conditions for all D. The perturbation 2n t^{2p₁}y dx dz solves the linearized equations for D = 4, 5, 6 [SYMBOLIC]. Its rate is **2/(D−1)**: 2/3, 1/2, 2/5. For D = 4 it is not gauge ([Cat], VACUUM_VERTEX.md); this was not checked for D > 4.
- This is a vertex with twist modes that has a regular limit at D = 4: rate 2/3−(2/9)ε+…. It approaches 0 only for D → ∞. Nothing special happens to the rate at D = 4.
- *Second order.* z → −z changes the sign of n. So the amplitude equation is odd in an amplitude that is odd under this reflection, and c = 0 for every D. Both signs of the mode give isometric solutions. A quadratic selection rule is impossible here [PROVED].
- *Side result.* By [Cat] Proposition 7, N has near the axis x₁ a term |x_⊥|^R with R = (1−p₁)/(1−p₂) = 2+2/(D−3). For D ≥ 4 this is an even integer only at D = 4. So this Kasner cone is smooth only in D = 4 [the use of Proposition 7 for D > 4 is an OUTLINE].

## 4. Consequence for M4

1. **Scope of the ε-expansion.** It is a perturbative statement near one limit object, with symmetry SO(3)×(internal symmetry) and with a homothety orthogonal to hypersurfaces. That object is flat space at D = 4.
2. **Smooth naked D = 4 vacuum vertices near the limit:** none exist. Exactly homothetic solutions in the ansatz are flat, and near flat space no self-similar or echoing solution is regular at the center and at N (ledger 3.3, 3.4). This was known and does not use the ε-expansion.
3. **Vertices far from flat space** must have a homothety with twist, or no exact homothety. They are not limits of the family. The computation says nothing on them.
4. The spectra at D = 4 in 2.4 belong to a test field on flat space. They are not spectra of a vacuum solution. The homogeneous test-field solution has no growing mode except the shift among the modes computed. **It must not be read as a stable naked vacuum vertex:** the geometry around it is flat.
5. By ledger 1.3, one family is not an argument on all limit sets. M4 stays an assumption, with no change in strength.
6. *Use for later runs:* do not repeat an expansion in D−4 around cones. A border case would need a family whose physical rate reaches 0 at D = 4. None is known.

## 5. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 5.1 Units of the rates | [HD] and [Inv] differ by the factor (q+2)/2, and the shift has two different rates in D-dimensional units (table 1.2) | D = 6 and D = 8 agree with D−3 after conversion, to 5 digits. All conventions agree at D = 4 |
| 5.2 The claim that the two continuations differ | a numerical branch change could look like this | independent codes: b₀ from branch E at D → 4 (0.13225 at D = 4.001) and from branch S (e^{2χ₀} = 1/((q+2)b₀²), χ₀ = 1.67633, so b₀ = 0.13226) meet at the same D = 4 solution, but with different D = 6 partners. Step 0.05 with 40 nodes and step 0.1 with 56 nodes give the same path |
| 5.3 Loss of the partner mode at D = 4 | a smooth generalized mode s·e^{s} would be a true secular instability | the exact partner log(T²−x²)/T is singular at N; for the first member the local exponents give one simple zero at rate 1 (2F1 with parameters (λ−1)/2, (λ+2)/2; 3/2); the spectra show one eigenvalue 1. For the other members this is NUMERICAL only |

## 6. Not checked
- Perturbations that break the symmetry, for real q.
- Existence of the members (NUMERICAL only), and their number as q → 0.
- Branch S above D = 6.6: the continuation from D = 6 fails there. The D = 8 solutions were computed directly.

## 7. Prior work (short search)
- [Ecker, Ecker, Grumiller, Jechtl 2602.10185](https://arxiv.org/abs/2602.10185) (search extract): critical scalar collapse for real D > 3, with expansions in D−3 and 1/D. The idea of a continuous dimension in collapse belongs to such work.
- [Sorkin–Oren hep-th/0502034](https://arxiv.org/abs/hep-th/0502034) and [Bland et al. gr-qc/0507088](https://arxiv.org/abs/gr-qc/0507088) (search extracts): critical exponents as functions of D; the second reports 3.5 ≤ D ≤ 14.
- [Emparan–Suzuki–Tanabe 1302.6382](https://arxiv.org/abs/1302.6382), [2611.07007](https://arxiv.org/abs/2611.07007) (search extracts): large D. Bizoń–Chmaj–Schmidt (vacuum, 4+1): cited through [HD]; the search did not return it.
- [Hall–Haslhofer–Siepmann 1111.4981](https://arxiv.org/abs/1111.4981), [Kröncke 1507.01782](https://arxiv.org/abs/1507.01782) (search extracts): stability of Riemannian Ricci-flat cones; products are unstable in low dimension.
- [Bizoń et al. 0905.3834](https://arxiv.org/abs/0905.3834) (search extract): countable family for the cubic wave equation in three dimensions, the analog of 2.4 at D = 4. I found no source for e^{2u}.
- Channels: six web searches; arXiv API (four queries with results or empty lists); GitHub (three queries, titles only); Zenodo (six requests; only two returned code 200, with no relevant title, and four were refused with code 429, so Zenodo is effectively not searched). No expansion around D = 4 for vacuum vertices was found. **The search is short, and I claim no novelty.**

## 8. One line
**Does not close M4, and removes no assumed lemma. The mode is not neutral at D = 4 (rate 1, border 0), it becomes the time shift of a flat limit, and the quadratic coefficient decides nothing.**

## 9. Files (`dimension_dial/`, run inside with `../.venv/bin/python`)
`exact.py` (1.1, 2.3), `smooth.py` (branch S from D = 4; `smooth_flat.log`), `smooth_down.py` (from D = 6; `smooth_down.log`, `smooth_up.log`), `einstein.py` (branch E), `second.py` (3.2, D = 8), `kasner.py` (3.4). Logs have the same names. `smooth.py` and `second.py` import `../higher_dim/modes.py`.

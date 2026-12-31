# Growing twist modes at twist-free vacuum vertices (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `twist_mode/`.
Levels: **PROVED** (argument here, not refereed); **PROVED [file]** (in the named project file); **OUTLINE**; **NUMERICAL** (double precision, grids stated, no error bounds); **CITED**; **REFUTED**; **OPEN**.
[Tw] = TWIST.md, [RP] = RELATIVE_PHASE.md, [Hid] = HIDDEN.md, [KM] = KASNER_MODE.md.
X = axial Killing field, λ = |X|², τ = −log(scale), rate κ = growth e^{κτ} of the perturbation relative to g. (∂f)² = g^{ab}∂_af∂_bf, signature (−+++).

**(T)** = "every nonflat, twist-free, axisymmetric, self-similar or echoing vacuum vertex with regular center and smooth past cone has a twist mode with κ > 0".

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **(T) in general: OPEN.** Not proved, not refuted | – |
| 0.2 | **(T) holds, with κ ≥ 2/3, if the vertex has a second Killing field that is spacelike and commutes with X. Echoing vertices are included.** In this class every echoing vertex is exactly self-similar, and it is flat or a member of the known sequence g_j. The mode has a closed form (2.2) | self-similar case PROVED [Hid], [Tw]; echoing case PROVED here (2) |
| 0.3 | **"Strain ≥ 1 ⇒ growing twist mode" is REFUTED as a consequence of the linear equation.** Echoing scalar solution 1 is twist-free for a rotation. Its twist sector (l = 2) decays at −0.6732 | NUMERICAL, three grids; also [Tw] |
| 0.4 | **The growth found in [RP] does not transfer to a rotation.** On the *same* background with the *same* k = −4: the normal mode of the scalar field grows at +2.0968, and the twist mode of the rotation decays at −0.6732 | NUMERICAL (3.3) |
| 0.5 | Reason: the mechanism of [RP] needs both exact solutions e^{+jΦ} and e^{−jΦ} to be regular. For a rotation Φ = log\|X\|, and one of the two is singular on the axis | PROVED (3.1), (3.3) |
| 0.6 | **Mechanism in [RP], identified.** For k = −j² → −∞ the largest rate on an echoing spherical solution is j·TV/P − (7/3P) log j + O(1), TV = total variation of Φ at the center per period P. So every such solution has a growing normal mode for k sufficiently negative | OUTLINE; NUMERICAL check: coefficient 1.161 against 7/6 (3.2) |
| 0.7 | Pretorius arXiv:2612.21206 **exists** (13 December 2026). He declines to compute the exponent but gives a rough indication that corresponds to **κ ≈ ½**. This corrects [RP] 2.4 and [Tw] 7 | CITED (4) |
| 0.8 | M4 is not closed. No second "normal" sector exists for a vertex without a reflection symmetry | 5 |

**Plain meaning.** A gravitational collapse with only one wave polarization can be disturbed by adding the other one. We asked whether this disturbance must always grow. It grows in every exact vacuum example, and we proved it for all examples with one more symmetry, also for repeating ones. But strong distortion alone does not cause it: a collapse with matter and equal geometry of the equation shows decay. The growth found earlier in a similar model has a different cause, which is absent here.
**Implication:** the hoped-for short proof (distortion ≥ 1, so growth) does not exist. A proof must use the vacuum equation of the background. **Verdict: bad for the short route, good for the two-symmetry class, neutral for the conjecture.**

---

## 1. The linear twist equation

1.1 **Reduction** (equations also in [Tw] Section 1). g = λ(dφ+A)²+q, twist-free: A = 0. The perturbation is h = 2λ dφ·A, with dA = λ^{−2}\*dω, \* in the 3-metric λq. It does not change λ or q at first order. The conditions are

| variable | equation | on a rotation axis |
|---|---|---|
| ω (twist potential) | ∇·(λ^{−2}∇ω) = 0 | ω = O(ρ⁴) after a constant is subtracted |
| χ = ω/λ (size) | **□χ = (∂log λ)²χ = 4(∂Φ)²χ**, Φ = ½log λ = log\|X\| | χ = O(ρ²); the potential tends to +∞ |
| v = ω/λ² | **∇·(λ²∇v) = 0**, no potential | v smooth, no further condition |

 (∂log λ)² < 0 holds exactly where ∇|X| is timelike.

1.2 **Why the Ehlers mode has rate −2.** v = 1 is always a solution. Then χ = λ. A rotation has closed orbits, so λ scales as length²: λ ~ e^{−2τ}. If v ~ e^{dτ}, then **κ = d − 2**. So v = 1 gives κ = −2, and growth means **d > 2**. In [RP] the Killing direction is a torus direction, |X| has no zero, and the same solution has κ = 0. For a translation with [K,X] = −cX the value is 2c−2 ([KM]).

1.3 **Conserved structure [PROVED].**
- J = λ²(v₁∇v₂−v₂∇v₁) is conserved. Its flux through a slice scales as length⁶. So rates pair as d ↔ 6−d, that is **κ ↔ 2−κ**, between smooth modes and solutions supported in the closed past cone.
- With v₁ = 1: Q = ∫λ²∂_nv dΣ is conserved up to the flux through the cone. It is the pairing with the Ehlers mode.
- *Check:* the Kasner mode d = 8/3 has the partner d = 10/3, κ = 4/3. This is the value of [KM] 2.1.

1.4 **Gauge [PROVED].** *If dω ≠ 0, the mode is not a coordinate change.* If h = L_Yg, average Y over the rotation (h is invariant). Then [X,Y] = 0, so X stays the same Killing field after the change of coordinates, and its twist stays 0. ∎

1.5 **Realization in the past cone [PROVED, first order].** ω and ∂_nω are free functions on a slice (with ω = O(ρ⁴)), since λ and q do not change and dω determines dA. If their support is compact in the slice, A can be chosen with compact support, because the second cohomology with compact support of a closed half-plane is zero. So a twist mode is excited by compactly supported data inside the past cone if its pairing with such data is nonzero, and this holds for some data for each mode ≠ 0. *Not shown:* solution of the nonlinear constraints with compact support.

1.6 **Thresholds.** κ > 0 is the stability border. The twist does not compete with the shift of O (rate 1), because it is odd under φ → −φ ([Tw] 6). LOCAL_DENSITY needs κ > ς/2, so ½ for ς = 1. Route (G) of M4 needs a supported solution slower than e^{2τ}, which is κ > 0 by 1.3. Growth is not sufficient for removal of the vertex ([Tw] 6.2).

## 2. (T) with a second Killing field, echoing case included

> **Theorem 1 [PROVED].** *Let g be a vacuum vertex, smooth on a neighborhood of P∪N, P̄ compact modulo the scaling map Ψ (Ψ\*g = q²g, q < 1; discrete is sufficient), with a rotation X that is hypersurface-orthogonal and has an axis, and a Killing field Y that commutes with X, is not a multiple of X, and is spacelike on P∪N. Let Ψ preserve span{X,Y}. Then g is flat or*
> (2.1) g_j = S^{2a}dx²+S^{−2a}[W²dφ²−j²2^{2/j}S^{2a²}du dv], S = u^j+v^j, W = v^{2j}−u^{2j}, a = −√(2−1/j), j = 1, 2, …
> *If g is not flat, the twist sector of the rotation X contains the smooth growing mode*
> (2.2) **h = S^{2a}(v^j−u^j)² dφ dx, κ = 2|a|/(2+|a|) ∈ [2/3, 0.829).**

*The self-similar case is [Hid] Theorem 1, and the rate is in EXACT_CATALOGUE. New here: a discrete scaling map is sufficient, and the mode (2.2) in the twist sector of the rotation.*

*Proof.*
1. *Form.* The orbits of (X,Y) have orthogonal 2-surfaces, because the axis removes the twist constants. X is hypersurface-orthogonal, so g(X,Y)/|X|² is constant. It is 0 on subtraction of a multiple of X from Y (the axis requires it). So g = e^{2ψ}dx²+e^{−2ψ}(−e^{2γ}dU dV+R²dφ²), R = |X||Y|. R is harmonic on the quotient and vanishes on the axis, so R = (V−U)/2 with U = F(a), V = F(b), a and b smooth null coordinates, equal on the axis.
2. *F′ > 0.* The vacuum equations give (F′(a)/Ω²)_a ≥ 0 along b = const and (F′(b)/Ω²)_b ≤ 0 along a = const, where Ω² is the metric coefficient of da db. If F′(a₀) ≤ 0 at one point, the first inequality gives F′ ≤ 0 on a < a₀ and the second F′ ≤ 0 on b > a₀. Then R ≤ 0 off the axis: contradiction.
3. *Scaling.* R∘Ψ = μR, so Ψ acts by U → μU, V → μV after a shift of T = −(U+V)/2, and μ < 1 (μ = 1 gives Ψ = identity on a). O is U = V = 0. The slice x = 0 of N is U = 0. As in [Hid] 3.2, U = 0 is reached inside P∪N for each V in a period, and the metric is smooth there.
4. *Equations.* ψ solves ψ_TT = ψ_RR+ψ_R/R, ψ(μT,μR) = ψ+const, and γ_U = −2Rψ_U².
5. *F has a zero of finite order m at U = 0.* √R ψ_U has a limit as V → ∞ at fixed U: its V-derivative is ψ_V/(4√R) = O(V^{−3/2}), since Vψ_V is bounded by scaling and smoothness at U = 0. So U^{1/2}V^{1/2}ψ_U → p(log U) with p periodic, and 2γ_U = −2p²/U+integrable terms. A regular metric has da = C(b)·e^{2γ}·dU·(positive smooth function). N lies at a finite value of a. So the mean of 2p² is less than 1, and a is comparable to a positive power of U. So F is smooth with a zero of finite order m ≥ 1 at a = 0. Replace a by U^{1/m}, which is a smooth coordinate.
6. *No echo.* Decompose ψ−(log term) in Fourier modes of log scale. Each projection is an integral over the maps a → e^{s/m}a, b → e^{s/m}b, so it is smooth at a = 0. A mode of frequency w ≠ 0, regular on the axis, is (−T)^{iw}F(−iw/2, ½−iw/2; 1; z), z = R²/T². At z = 1 it contains (1−z)^{1/2+iw} with coefficient Γ(−½−iw)/(Γ(−iw/2)Γ(½−iw/2)) ≠ 0. Since 1−z ~ U = a^m, this term is a^{m/2+imw}. It is not smooth. So all modes with w ≠ 0 vanish.
7. *What remains:* ψ = 2A log(√U+√V)+const. If A ≠ 0, smoothness needs m even, m = 2j. By 4, e^{2γ} ~ U^{−2A²}, and regularity gives 2A² = 1−1/m. With a = 2A (exponent) this is a² = 2−1/j and (2.1). A = 0 gives m = 1 and flat space.
8. *Sign of a.* The weight of Y is c = (2−2a)/(2−a). For a = +1 (j = 1), g is flat (Milne form). For a > 1, c < 0, and P̄ is not compact modulo Ψ. So a < 0 if g is not flat.
9. *Mode.* (2.2) is the Ehlers mode 2Y♭⊙W of Y with W ∝ (v^j−u^j)²dφ. It has the form 2λdφ·A, so it is in the twist sector of X. It is smooth and vanishes as ρ² on the axis. It has weight 4−2c, so κ = 2c−2 = 2|a|/(2+|a|). Here A is proportional to S^{4a−2}dx. This is not closed, so dω ≠ 0, and by 1.4 the mode is not gauge. ∎

- *Check* (`gj.py`): Ricci and linearized Ricci of (2.1), (2.2) vanish to 10⁻¹⁷⁰ at a rational point for j = 1, 2, 3. A changed mode gives 10⁻³ to 10⁻¹.
- For j = 1 this is Kasner (−1,2,2)/3 with h = ρ²t^{−2/3}dφ dx, v = t^{−8/3}, κ = 2/3.
- **Limit.** All members are hidden, by an explicit trapped sphere ([Hid] Theorem 2). So Theorem 1 removes nothing from M4 that was not already removed. New for M4: the hypothesis "echoing" is now covered in this class.

## 3. The mechanism, and why strain is not sufficient

3.1 **Exact solutions [PROVED].** For □Φ = 0 and □χ = j²(∂Φ)²χ (k = −j²), both e^{jΦ} and e^{−jΦ} are solutions. For Φ = log|X| and j = 2 these are v = 1 and ω = 1.

3.2 **Origin of the growth in [RP] [OUTLINE].** *Setting:* spherical echoing solution, Φ regular at the center, j → ∞.
1. At the center (∂Φ)² = −Φ_t² ≤ 0 (t = proper time). A solution concentrated there in a width j^{−1/2} grows as exp(j∫|Φ_t|dt).
2. Near a turning point, Φ = const+½α(t²+r²/3). The equation separates. The radial level n gives χ″ = [j²α²t²−jα(1+4n/3)]χ. This is a parabolic cylinder equation of index ν = 2n/3.
3. n = 0 gives exactly the branch e^{−jΦ}. It grows before the turning point and decays after it. The net growth is zero. This is the symmetry mode.
4. For n = 1, 2 the growing branch continues into the growing branch, with coefficient √(2π)/Γ(−2n/3) ≠ 0 and a factor j^{−(ν+1/2)}. So
 (3.1) **rate_n = j·TV/P − (2/P)(2n/3+½) log j + O(1)**, sign of the half-period multiplier = sign of Γ(−2n/3).
- *Check* (`spher.py a`, `large.py`; solution 1; TV/P = 2.538755):

| j = √−k | 1 | 2 | 2.83 | 4 | 5.66 | 8 | 11.31 | 16 |
|---|---|---|---|---|---|---|---|---|
| largest rate / j | 0.562 | 1.048 | 1.288 | 1.527 | 1.745 | 1.929 | 2.077 | 2.193 |

 The coefficient of log j (n = 1), extrapolated from j ≤ 16, is 1.161 on two grids. The prediction is 7/6 = 1.1667. The multiplier of the first mode is negative and that of the second is positive, as predicted.
- *Not checked:* the gap between n = 1 and n = 2 is not yet asymptotic at j = 16. Runs with j ≥ 32 do not converge.
- *Missing for a proof:* control of a non-self-adjoint one-period map (an approximate eigenvector is not enough).
- **At k = −4 the formula is not a proof.** At j = 2 the leading term is 5.08, the logarithm −0.47, and the remaining part −2.51. The expansion has no error bound there. The rate at k = −4 is positive in the three solutions of [RP] by computation only.

3.3 **It does not transfer to a rotation [PROVED: the missing branch; NUMERICAL: the rates].** For Φ = log|X| the solution ω = 1 is singular on the axis. Only v = 1 is regular. There is also no turning point: log|X| = −τ+(bounded echoing function) at points that move with the scaling. On a spherical background (∂log|X|)² = (1−2m/r+cot²θ)/r² > 0 before a trapped sphere occurs, so there is no amplifying region ([Tw] 1.1).

| background: echoing scalar solution 1 | k | mode | rate |
|---|---|---|---|
| Φ = scalar field | −4 | normal, l = 0 | **+2.0968** |
| Φ = log\|rotation\| | −4 | twist, l = 2 | **−0.6732** (± 1.6725i) |

 The second value agrees with HORIZON_LOSS.md and INTERIOR.md (0.67318, 1.67255), from other codes. For the exponents j = ½, 1, 2, 3 in place of 2: −0.277, −0.404, −0.673, −0.948. More negative curvature gives faster decay here. (`spher.py b`)

3.4 **Consequence for strain.** The twist equation contains only λ and q. It does not see a scalar field. Solution 1 is echoing, not near flat, with a smooth cone and a strong strain, and it has no growing twist mode. So:
- *REFUTED:* "regular vertex + □log λ = 0 + strain bounded below ⇒ d > 2", and every Rayleigh-quotient or virial bound that uses only these inputs.
- The scaling identity "gain = 1+loss" (CENTER.md) concerns an average over all components, weighted by the curvature stress. It does not contain the hoop component alone. With matter the identity has one more term. So these controls do not violate the vacuum identity; they show that strain, once present, does not cause growth.
- *Energy method.* The energy norm admits rough data, which grow with a positive rate also on flat space (ledger 2.1). So a lower bound for growth in that norm says nothing on smooth modes. For smooth modes the form is not definite ([Tw] 1.2).

3.5 **What vacuum adds.** For p = (p₁,p₂,p₂), p₁+2p₂ = 1, v = t^{−4p₂} is a solution, and κ = 4p₂−2 = −2p₁. Vacuum (Σp² = 1) forces p₁ = −1/3, κ = +2/3. With a scalar field, (7,1,1)/9 gives −14/9. *So growth needs −d log|X|/dτ > ½ at comoving points, and only the constraint Ric = 0 supplies it.*

> **First unproved line [OPEN].** *A nonflat twist-free vacuum vertex satisfies Re d > 2 for one smooth solution of ∇·(λ²∇v) = 0.* The input that must be used is that the Ricci tensor of the 3-metric λq has rank one, ½ dlogλ⊗dlogλ. I have no inhomogeneous form of 3.5.

3.6 **Controls.** Flat space: v is a homogeneous polynomial, d = 0, −1, …, κ ≤ −2, no growth. Kasner: +2/3 from (2.2) and from 3.5. [RP] at k = −1, −4, −8: +0.5617; +2.0968, +0.1213; +3.6436, +1.4039, reproduced with that code on other grids. The isometry modes have rate 0. The equation of 3.3 comes from a separate derivation.

## 4. Published simulations

- **Pretorius, [2612.21206](https://arxiv.org/abs/2612.21206).** The page opens: "Notes on Vacuum Critical Collapse", 13 December 2026. It is a preprint with one code. The abstract introduces the claims with "we speculate".
 - He writes "we will not attempt a calculation of the instability exponent". Then: "for a rough indication of its magnitude, the slope of ∼3 shown in Fig.4 for the X-perturbed ratio is roughly 1/2 that of log10|K|max/4". |K|^{1/4} scales as 1/length, so this is **κ ≈ ½**. His uncertainty for the slope 3.0 is ±1.0.
 - *Comparison:* positive, as (T) requires. Near 2/3 (Kasner) and equal, within the error, to the value ½ of 1.6. The background is only approximately echoing, so this is no test of (T) for an exact vertex. **Consistent.**
- **Twist-free codes.** Baumgarte and others ([2303.05530](https://arxiv.org/abs/2303.05530), [2606.27431](https://arxiv.org/abs/2606.27431)), the three-code comparison ([2305.17171](https://arxiv.org/abs/2305.17171)), Ledvinka–Khirnov ([2102.09579](https://arxiv.org/abs/2102.09579), abstract only). The first three are twist-free, by keyword search of the text. They cannot excite this mode, so they do not test (T). They report irregular or approximate echoes and family dependence. Whether an exact twist-free echoing vertex exists is open.

## 5. Consequence for M4

5.1 **If (T) were proved:** M4 restricted to limit sets that are one hyperbolic twist-free orbit would follow by route (G). *Remaining:* (i) twisting axisymmetric vertices; (ii) vertices without a Killing field; (iii) limit sets with more than one orbit, or with neutral modes; (iv) ends without bounded rescaled geometry (M2). Twist-free data are nowhere dense, and Pretorius reports that generic threshold solutions have both polarizations. So (T) removes a thin class of candidates.

5.2 **Is there such a sector for a general vertex?**
- *The splitting needs a reflection.* The normal sector exists because φ → −φ is a symmetry of the background. At a twisting vertex the tangential and normal parts couple to each other and to the 3-metric. Without a Killing field there is no target ℍ² at all. **No such sector exists in general.**
- *Reduction along the homothety K.* The potential ω of i_K\*dK♭ exists only in the flat case, since d(i_K\*dK♭) = 2\*dK♭ ([KM] 3.4). No replacement was found.
- *Closed 2-forms.* F = dK♭ is closed and co-closed on every homothetic vacuum vertex. It is a test Maxwell field, not a metric perturbation. Its potential K♭ has weight 2, so it decays at rate −1 in an orthonormal frame. **No growth.**

5.3 **One line. Does not close M4 or a censorship conjecture. Removes no assumed lemma and weakens none.**

5.4 **Corrections to earlier files.**
- [RP] 4.5: the sentence "A proof for axisymmetric vacuum would give 'each twist-free echoing vertex is unstable'" needs a restriction. The conjecture there (regular Φ, image in a geodesic) and (T) (Φ = log|X|, singular on the axis) are different statements. The numbers 2.10, 2.53, 2.81 are no evidence for (T).
- [RP] 2.4 and [Tw] 7 state that Pretorius computes no rate. He gives the rough indication quoted in Section 4.

## 6. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| 6.1 Border: κ = d−2, not d | with the wrong border solution 1 would count as unstable (d = 1.327) | v = 1 is the Ehlers mode with κ = −2; Kasner gives 8/3−2 = 2/3; pairing gives 4/3 as in [KM]; the axial rate −0.6732 agrees with two other files |
| 6.2 Theorem 1, steps 3, 5, 6 | U = 0 not reached, or an echo hidden in a function F that is flat at a = 0 | step 5 excludes infinite order; the connection coefficient is nonzero, also numerically (0.27, 0.20, 0.13 for w = 0.5, 1.82, 5); the result agrees with [Hid], which uses another method. Step 3 uses the compactness argument of [Hid] 3.2 and should be read by a second person |
| 6.3 Grid pairs taken for modes; the outline (3.1) | false growth or a false law | only multipliers that agree on two grids to 10⁻³ are kept; the coefficient was predicted before the fit; signs agree. An extrapolation from five points is not a proof |

*Not checked:* twist modes of solution 1 with l ≥ 3 in this run (INTERIOR.md: −0.956, −1.246 for l = 3, 4); echoing vacuum vertices with only one Killing field (none is known); the case where Y is timelike or null somewhere on P∪N in the echoing class; prior work on (2.2) and (3.1). **No claim of novelty.**

## 7. Next problem
Compute the period multipliers of ∇·(λ²∇v) = 0 on a numerical twist-free near-threshold vacuum background. The comparison value is now κ ≈ ½. This needs an axisymmetric vacuum code. It was not done here.

## 8. Files (`twist_mode/`, run inside with `../.venv/bin/python`)
`spher.py a|b` (3.2, 3.3; `a.log`, `b.log`), `large.py` (coefficient of log j; `large.log`), `gj.py` (2.1, 2.2, 3.5, step 6; `gj.log`).

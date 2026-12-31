# Are smooth self-similar axisymmetric vacuum vertices hidden? (2026-12-30)

One author (AI), no second reader. Scripts and logs: `hidden/`.
Labels: **PROVED** (argument here, not refereed); **OUTLINE** (steps named, estimates not written); **SYMBOLIC**; **INTERVAL**; **NUMERICAL**; **CITED**; **OPEN**.
[VS] = VERTEX_SEARCH.md, [EC] = EXACT_CATALOGUE.md, [C] = CENTER.md, [Mod] = MODULI.md, [Red] = FULL_WCC_REDUCTION.md, [Rep] = github.com/SRestia/strong-cosmic-censorship (read over the web).
O vertex, P past of O, N past cone, L_K g = 2g, K points away from O, Φ = ∂_φ the axial Killing field. The future is the direction toward O.

## 0. Results

**The target case does not close.** The part with a second Killing field closes. The symmetry statement of step 1 is proved only at first order around Kasner (outline).

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1 (classification).** A smooth homothetic vacuum vertex with axis, regular center, smooth metric on P∪N, and a second Killing field is flat, g_ε (ε = 0 is Kasner (−1,2,2)/3), or g_j (j ≥ 2). In [Rep] and [VS] the twisting part was a numerical scan | PROVED under (H1) to (H4) |
| 0.2 | **Connection formula** used for 0.1: sinh(π\|a\| sinh δ_∞) = \|b sin πa\| | PROVED; NUMERICAL agreement to 7 digits in 27 cases |
| 0.3 | **Theorem 2 (closed trapped spheres).** Explicit closed spheres in the slice η = 1, trapped in both directions, enclose P, for every ε and every j | PROVED; checked by INTERVAL and by an independent 4-dimensional computation |
| 0.4 | So a vertex of 0.1 is flat or not visible from a regular part of null infinity | PROVED, with [Red] Proposition 3.2 |
| 0.5 | **Theorem 3.** Around Kasner, each smooth axisymmetric homothetic first-order perturbation is tangent to the family g_ε, up to gauge. No assumption on the dependence on z | OUTLINE (one input is [Mod] Theorem 2) |
| 0.6 | "Regular center + smooth N + axis ⇒ flat or a second Killing field", nonlinear and without closeness to a known solution | **OPEN** |
| 0.7 | The elliptic approach proposed for 0.6 fails at a definite line: K is spacelike in a part of P next to N, and where K is timelike the reduced equation has no sign. g_ε is a counterexample to each maximum principle of that type | PROVED (2.2) |

**Plain meaning.** If the collapse has one extra symmetry besides the axis, we now know every possible solution. In each nonflat one we wrote down a closed surface around the singular point from which light cannot escape. We still cannot prove that the extra symmetry must be present. All computer searches so far found it.

**Implication:** one item is closed (axis plus second Killing field). The full axis case now depends on one statement, 0.6. **Verdict: good for the two-Killing case, neutral for the full axis case.**

---

## 1. Definitions: in which sense is O a vertex?

1.1 *Kasner* −dt²+t^{−2/3}dx²+t^{4/3}(dy²+dz²). The singular set is the whole hypersurface t = 0. It is spacelike in the causal sense: ∫₀ dt/t^{p_i} is finite for each i, so each (x₀,y₀,z₀) at t = 0 has its own past set P(x₀,y₀,z₀), and different points have different past sets. O is the terminal past set P of the point (0,0,0). K fixes this one point.
1.2 *g_ε, ε ≠ 0, and g_j with j even.* The curvature singularity is the line η = ρ = 0, z ∈ ℝ. Each z₀ has its own past set. **Correction to [EC] Section 1:** "every point of this line has the same past cone" is wrong. The cones are isometric, not equal.
1.3 So O is not an isolated singular point. This does no harm: visibility is a property of the past set P. "S encloses O" means: S = ∂Ω, Ω a compact ball in a spacelike slice Σ, and P∩Σ lies in the interior of Ω.

1.4 **Hypotheses.**
- (H1) g is vacuum and C^∞ on a neighborhood of P∪N, L_Kg = 2g. There is a K-homogeneous time function whose slices of P∪N are compact balls, with N/K a sphere.
- (H2) Φ is an axial Killing field with [K,Φ] = 0. Its axis meets each slice in an arc between the two poles of N. The center is a timelike K-orbit on the axis, ending at O.
- (H3) The generators of N reach O at finite affine length.
- (H4) (two-Killing case) There is a Killing field that is not a multiple of Φ.
- [K,Φ] = 0 is automatic if Φ spans the Killing algebra: the flow of K preserves the period 2π.
- Smoothness of N *as a surface* is not used. For g_j, j ≥ 2, N is only C^{3,α} at the poles, although the metric is smooth there.

---

## 2. Step 1: is a second Killing field forced?

### 2.1 The reduced system [standard reduction]
Let λ = |Φ|², ω = twist potential of Φ, q₃ = metric orthogonal to Φ, γ = λq₃ (signature −++). Vacuum is equivalent to
 (2.1) Ric(γ) = ½λ^{−2}(dλ⊗dλ+dω⊗dω), λ□_γ𝓔 = ⟨∇𝓔,∇𝓔⟩_γ, 𝓔 = λ+iω,
with Kλ = 2λ, Kω = 2ω (up to a constant), L_Kγ = 4γ. Twist-free: ω = 0 and □_γ log λ = 0.
On the quotient by K this is a system in two variables (similarity variable, polar angle). γ carries a homothety, not a Killing field. So this is **not** the Ernst reduction with two Killing fields, and no Lax pair is known to me.

### 2.2 Where the elliptic approach fails
1. *Type.* The quotient is Riemannian only where K is timelike. On N, K = fL+Y with |Y|² > 0 except at fixed generators. So in each nonflat case (Y ≠ 0) K is spacelike in a part of P next to N. **The system changes type inside P, not on N.** Data on the type-change surface are not prescribed by smoothness at N.
2. *Sign.* Where K is timelike, the time part of the wave map equation enters with the opposite sign. In the two-Killing case it reads D_yY = +D_T T + …, where T is the isometry field of the target: an oscillation equation, although the target has negative curvature. The distance to a totally geodesic subset is therefore not a subsolution.
3. *Counterexample to such a principle.* In g_ε the twist vanishes on the axis and on u = 0 and is not zero between them. ε is arbitrary. So "zero at both ends implies zero" is false.
4. *Analyticity.* Solutions are analytic where K is timelike. The expansion at the center has free constants at each order ([C] 2.2). At N (regular branch), at the poles, and at the equator the local expansion also contains a free function. So **no local expansion can give the symmetry**. This is a parameter count; I did not prove convergence of all these series.
5. *Pohozaev and flux identities.* Known ones ([C] 3.1, EXTERIOR 2.1, □log λ = 0 integrated over P) are one number per solution. They do not fix functions.

### 2.3 What can be proved: first order at Kasner
Put X = ∂_z (the direction of exponent −1/3). [K,X] = −cX, c = 4/3.

> **Theorem 3 [OUTLINE].** *Let h be a smooth axisymmetric solution of the linearized vacuum equations on a neighborhood of P∪N in Kasner (−1,2,2)/3, L_Kh = 2h. Then h = const·∂_εg_ε+L_Vg, V smooth.*

*Proof.*
1. *Finitely many X-derivatives.* h_n = L_X^n h is smooth on the same neighborhood, vacuum, axisymmetric, and L_Kh_n = (2−nc)h_n. So it grows relative to g toward O at rate nc. If no h_n is a gauge solution, the evolution operator 𝒮 of [Mod] Theorem 2 (bounded on H^k modulo the closure of gauge; Kasner satisfies its hypothesis (T)) has the eigenvalue e^{ncT} for every n. A bounded operator does not permit this. (Closure of gauge solutions = gauge solutions here, by the local compatibility conditions; not written.) So there is a first n with L_Xh_n = L_Vg.
2. *Make h_n invariant.* V satisfies [K,V]+(n+1)cV = Z, Z in the span of X and Φ. For n ≥ 1 subtract a Killing field from V to get Z = 0. Let Y solve L_XY = V, Y = 0 at z = 0. Then h′ = h_n−L_Yg is X-invariant and homogeneous. For n = 0 the component Z = ζX can remain; it is a change of c. By Theorem 1, c takes discrete values: at first order the metric coefficient gets a term log p at u = 0, so ζ = 0.
3. *X-invariant modes of rate nc, n ≥ 1, do not exist.* The axis removes the twist constants, so h′ is a perturbation in the class of Section 3. Coordinates: p = u, q = v, T = p+q, R = q−p; relative degree in (p,q) is −4n.
 - Orbit area: δW = α(v^{2−4n}−u^{2−4n}) is singular at u = 0, so α = 0.
 - Untwisted part: ∂_T(TRψ_T) = ∂_R(TRψ_R), regular at R = 0: ψ = T^{−4n}F(2n,2n;1;R²/T²).
 - Twist potential on the background λ = T^{−2}: ∂_T(T⁵Rω_T) = ∂_R(T⁵Rω_R): ω = T^{−2−4n}F(2n+1,2n−1;1;R²/T²).
 - Both have third parameter minus sum = 1−4n < 0 and positive upper parameters. So both behave like p^{1−4n} at p = 0, with nonzero coefficient Γ(4n−1)/(Γ(α)Γ(β)). They are singular at u = 0, so they are absent. The conformal factor is then fixed by the constraints and is gauge.
4. So n = 0 in step 1: h is X-invariant up to gauge. The degree-zero solutions are ψ = const (gauge) and ω = T^{−2}F(1,−1;1;R²/T²), which is ∂_ε. ∎

- *Check:* the known growing twist mode of rate 2/3 has degree −4: F(2,0;1;·) = 1, smooth. The rates nc = 4n/3 skip it.
- [Rep] (file R2/丑10, Lemma 1 and Proposition 2) has steps 2 and 3 for perturbations that are *polynomial* in z. Step 1 removes this restriction. [VS] Section 3 and [Rep] have the same kernel numerically.
- *Not written:* the nonlinear consequence, that each smooth axisymmetric vertex close enough to Kasner is a g_ε. It needs an estimate without loss of derivatives for the quasilinear system.
- *Why this does not globalize:* the proof differentiates along X. An unknown solution has no X.

### 2.4 First failing line, and what a counterexample must look like
> **(S) [OPEN].** *A smooth solution of (2.1) under (H1), (H2), (H3) is flat or has a Killing field X with [K,X] = −cX.*

A counterexample is a solution such that
- it is not close to flat space ([C] 2.4), and, if the nonlinear consequence of Theorem 3 holds, not close to Kasner;
- it depends on both variables of the quotient, and is probably isolated, since smoothness conditions and free functions have equal number;
- at a pole with constant κ (∇_KK = κK): near the pole the generators of N have separation A·σ+B in affine length σ, with scale weights 1−κ and 1. A nonzero term B ~ A^{1/(1−κ)} is smooth only for 1/(1−κ) = 3, 5, 7, …. Kasner and g_ε have 3. **So κ = 4/5, 6/7, … (value 5, 7, …) are the natural targets with the same mechanism, together with solutions without this term** [FORMAL];
- it is not in the range of the searches: an equator region that is not close to an ellipsoid (as for g₃), κ > 1 at a pole, or angular structure beyond degree 8.

---

## 3. Step 2(a): classification with a second Killing field

> **Theorem 1 [PROVED].** *Under (H1) to (H4), g is flat, or it is one of*
>  g_ε = 𝒢(−dη²+dρ²)+(ℋ/𝒢)(dz+A dφ)²+(ρ²η²𝒢/ℋ)dφ², 𝒢 = η⁴+ε²ρ⁴, ℋ = η²+ε²ρ², A = ερ²η²(ρ²−η²)/ℋ,
>  g_j = S^{2a}dz²+S^{−2a}[W²dφ²−j²2^{2/j}S^{2a²}du dv], S = u^j+v^j, W = v^{2j}−u^{2j}, a = −√(2−1/j), j = 2, 3, …,
> *with u = η−ρ, v = η+ρ.* (g_{j=1} = g_{ε=0} = Kasner. Each nonflat member satisfies (H1) at least for the metric; for g_ε, N has no conjugate point on the axis only for |ε| < 3√3, [EC] 3.1.)

### 3.1 Reduction to one commuting field X, spacelike on the axis
1. *Algebra.* If the Killing algebra has dimension 2, it is abelian, since Φ has closed orbits. If the dimension is ≥ 3 and no other field commutes with Φ, then Φ is an isotropy rotation in so(3), so(2,1), or e(2) acting on 2-dimensional orbits. By the generalized Birkhoff theorem a homothety leaves flat space or Kasner (−1,2,2)/3, and there ∂_z commutes with Φ. So take X with [X,Φ] = 0. The Killing algebra span{X,Φ} is preserved by K: [K,X] = −cX+dΦ. For c ≠ 0 replace X by X−(d/c)Φ, so d = 0.
2. *Axis.* The axis is a totally geodesic 2-surface with fields K, X. K and X are independent on it. (If K = fX, then X and K are null there; K is timelike at the center.) So its metric is e^{2s}·(constant quadratic form in ds, e^{−cs}dz). If X is spacelike there, it is −dt²+t^{2−2c}dz² after a shift of z, K = t∂_t+cz∂_z.
3. *X timelike on the axis.* The metric is dt²−t^{2−2c}dz². For c ≠ 0, 1 its curvature is ~t^{−2} and singular at t = 0. For c > 0 the past of O on the axis lies between two null lines from O and contains t = 0. For c < 0 it has no boundary. Both contradict (H1). For c = 0 one null weight of K is ≤ 0 (both X and K timelike), and P has at most one boundary line on the axis. For c = 1 the axis is flat and X is a parallel time translation of it. A twist term ib log t in the potential of X would be singular at t = 0, which lies in P. So dX = 0 on the axis: use item 5.
4. *X null on the axis.* The axis metric is flat, 2dt′dz′, X = ∂_{z′}, t′ of weight 2−c. The boost part of ∇X is zero, and its rotation part is μt′^{−c/(2−c)}. P is the quadrant t′, z′ on one side of 0, so both weights are positive, 0 < c < 2. The rotation part is singular on the boundary line t′ = 0, which is a generator of N, unless μ = 0. So dX = 0 on the axis: use item 5.
5. *dX = 0 on the axis implies flat.* The self-dual part of dX is an axisymmetric Maxwell field. Its smooth expansion at the axis is determined by its axial component on the axis. So it vanishes to infinite order, hence identically where K is timelike (analyticity) and on P∪N by the Cauchy problem. So X is parallel. If X is not null, g is flat. If X is null, g is a plane-fronted wave with an axisymmetric harmonic profile, regular on the axis, so flat.
6. *Range of c (X spacelike).* The null lines from O on the axis are z = ±t^c/c, c > 0. For c < 0 the past of O contains all of t > 0 with every value y = z/t^c. By (H1), P̄/K is compact, so these K-orbits accumulate at a point of P∪N. The axis curvature is ~c(1−c)/t², so t stays comparable with the scale; then |X|² = t^{2−2c} is bounded, and g(K,X) = cy·t^{2−c} is unbounded. Contradiction. For c ≥ 2 the affine length along the poles, ∫t^{1−c}dt, diverges at O. This contradicts (H3). So 0 ≤ c < 2. The case c = 0 is kept until 3.4.

### 3.2 Canonical coordinates and the first integral
The axis kills the twist constants, so the orbits of (X,Φ) have orthogonal 2-surfaces. Let W² = Gram determinant. W is harmonic on the 2-dimensional quotient, W = 0 on the axis, and W has weight w = 2−c > 0. So W = q²−p² with null coordinates p², q² equal on the axis, each of weight w; p, q have weight w/2.
Let λ = |X|², ω = twist potential of X, E = (λ,ω) ∈ ℍ² with metric (dλ²+dω²)/λ². Then
 (3.1) g = λ(dz+A dφ)²+λ^{−1}[W²dφ²−4pq e^{2γ}dp dq],
 (3.2) E: wave map with weight W: 2∇_pE_q+(W_p/W)E_q+(W_q/W)E_p = 0,
 (3.3) 2∂_pγ = −(W/4p)|E_p|², 2∂_qγ = (W/4q)|E_q|².
*Homogeneity* (c ≠ 1): E(τp,τq) = τ^{2a}E(p,q) (a dilation of ℍ²), 2a = (2−2c)·2/w, so **a = 2(1−c)/(2−c)**. For c = 1: E(τ·) = E+ib log τ.
*First integral.* γ = const on the axis, so γ has degree 0: p∂_pγ+q∂_qγ = 0. Hence
 (3.4) **|E_p| = |E_q|** everywhere.
*The axis-regular solution is unique* for given axis values E = (1+ib)τ^{2a}: the reduced ordinary differential equation has a regular singular point there with exponents 0, 0. It exists for all 0 < p ≤ q: with p = τe^{−y}, q = τe^{y}, T = τ∂_τE, Y = ∂_yE, (3.2) and (3.4) give ½(|Y|²+|T|²)′ = −2coth(2y)|Y|²+tanh(2y)(|T|²+|Y|²) ≤ 2(|T|²+|Y|²). No blow-up.
*u = 0 lies in P∪N.* Follow a future null curve orthogonal to the orbits, v = q² fixed, from the axis at z = 0 toward p = 0. It lies in P. W → q² > 0 and W ≤ C·(scale)^w, so it does not go to O. By compactness of P̄/K it has a limit point in P∪N. There g is smooth, and W > 0 gives spacelike orbits.

### 3.3 Conditions from smoothness at p = 0
Let U be a smooth null coordinate at p = 0, n = lim q|E_p| = lim q|E_q|. (The limit exists since E is smooth in U and homogeneous.)
1. By (3.3), e^{2γ} ~ p^{−n²/4}. (3.1) is regular, so dU ~ p^{1−n²/4}dp. U is finite, so n² < 8 and U ~ p^{2−n²/4} =: p^{1/j}, j real.
2. If n = 0 then E is constant on p = 0, so a = 0, b = 0, T = 0. Then (3.4) gives Y = 0, E is constant, dX = 0, and g is flat.
3. Let n ≠ 0. Then |E_U| = jU^{j−1}|E_p| ~ U^{j−1}. E is C^∞ in U, so j−1 is a nonnegative integer, and E_p = U^{1−j}E_U/j is continuous at U = 0 with nonzero limit. So
  (3.5) n² = 4(2−1/j), j ∈ {1, 2, 3, …}.
4. *Transport.* On p = 0, (3.2) is ∇_qE_p = −E_p/q. So qE_p is parallel along the curve q ↦ E(0,q). By homogeneity it is also invariant under the one-parameter group of isometries that generates this curve. An invariant nonzero vector field is parallel along an orbit only if the orbit is a geodesic. (In dimension 2 the invariant frame rotates at the rate speed × geodesic curvature.)
 - c = 1, b ≠ 0: the orbit is a horocycle, not a geodesic. Excluded. So c = 1 gives flat space only.
 - c ≠ 1: the orbit has distance δ_∞ from the axis of the dilation, speed 2|a|cosh δ_∞, and rotation rate 2|a|sinh δ_∞. So **δ_∞ = 0**, that is ω = 0 on u = 0. Then n = 2|a|, and with (3.5)
  (3.6) **a² = 2−1/j**.

### 3.4 The connection formula
> **Proposition 1 [PROVED].** *Let E be the axis-regular homogeneous solution with axis values (1+ib)τ^{2a}, a ≠ 0. Then E and E_q extend continuously to p = 0, |E_p| is bounded, and the distance δ_∞ satisfies*
>  (3.7) **sinh(π|a| sinh δ_∞) = |b sin πa|.**

(Boundedness: used only for solutions that are smooth in U, where it is 3.3.)

*Proof.* Let V: (p,q) → SL(2,ℝ) be the triangular frame with VᵀV = E, V(τ·) = V(·)τ^D, D = diag(a,−a). Write dV V^{−1} = Q+P (antisymmetric and symmetric part). Then p(Q+P)_p+q(Q+P)_q = VDV^{−1}.
1. *Lax pair* (standard for (3.2)). For k ∈ ℂ, Λ² = (k−q²)/(k−p²): Ψ_pΨ^{−1} = Q_p+ΛP_p, Ψ_qΨ^{−1} = Q_q+Λ^{−1}P_q. Take Λ → 1 at k = ∞, cut [p²,q²]. On the axis the cut is a point and Λ = 1, so V solves the system there. Fix Ψ = V on the axis. Each point k outside [p²,q²] can be kept outside while the interval grows from an interior point. So Ψ(p,q,·) is analytic on ℂ∖[p²,q²], in particular at k = 0. By uniqueness Ψ(τp,τq,τ²k) = Ψ(p,q,k)τ^D. Differentiate:
  (3.8) 2k∂_kΨ = ΨD−𝒜Ψ, 𝒜 = pQ_p+qQ_q+ΛpP_p+Λ^{−1}qP_q.
2. *Jump.* Across the cut Λ changes sign, and Ψ ↦ Ψ^{−T} exchanges Λ and −Λ. So 𝒥(k) = Ψ_−ᵀΨ_+ does not depend on (p,q). Shrink the cut to the point k: 𝒥(k) = E(axis, τ² = k) = k^{D/2}𝒥₁k^{D/2}, 𝒥₁ symmetric, det 𝒥₁ = 1, off-diagonal entry ±b, diagonal product 1+b².
3. *Φ = Ψk^{−D/2}*, 0 < arg k < 2π, solves 2k∂_kΦ = −𝒜Φ, and on the cut Φ_−ᵀΦ_+ = e^{−iπD}𝒥₁ =: M.
4. *Limit p → 0, q = 1.* pP_p, pQ_p → 0, and Λ is integrable in p. So (3.8) holds with cut [0,1] and Λ^{−1} = √(k/(k−1)), an odd analytic function of x = √k at 0. So x∂_xΦ = −(Q₀+O(x))Φ, Q₀ = the antisymmetric part of VDV^{−1} at (0,1), with eigenvalues ±iν, ν = |a| sinh δ_∞. Their difference is not a nonzero integer. So Φ = H(x)x^{−Q₀}C, H analytic, H(0) = 1, and by symmetry H(−x) = H(x)^{−T}. The point k below the cut is −x. With Q₀ᵀ = −Q₀: M = Cᵀe^{iπQ₀}C.
5. *Invariant.* M^{−T}M = C^{−1}e^{2iπQ₀}C has trace 2cosh 2πν. From 3, M^{−T}M = e^{iπD}𝒥₁^{−1}e^{−iπD}𝒥₁ has trace 2(1+b²)−2b²cos 2πa = 2+4b² sin²πa. So sinh²πν = b² sin²πa. ∎

*Check* (`shoot.py`): direct integration for nine values of a and b = 0.1, 1, 5. Both sides agree in all printed digits (10⁻⁷). The first integral (3.4) holds to 2·10⁻⁷ or better.

### 3.5 End of the proof
δ_∞ = 0 and (3.7) give b = 0 or a ∈ ℤ. With (3.6), a ∈ ℤ only for j = 1, a = ±1.
- *a > 0:* a = 2(1−c)/(2−c) with 0 ≤ c < 2 gives a ≤ 1. So a = 1, j = 1, c = 0. The solution with axis values (1+ib)τ² is flat space with X = boost+b·rotation. By uniqueness g is flat.
- *c = 0 and d ≠ 0* ([K,X] = dΦ, not covered by the homogeneity above): use the Gram matrix of (X,Φ), divided by W, as wave map M into ℍ². K acts on it by a parabolic isometry. The same constraint gives (q²−p²)(|M_q|²−|M_p|²) = 4(4/w−3) = −4. So q|M_p| ≥ 2 at p = 0, not zero, and the curve M(0,q) is a horocycle. The transport argument 3.3.4 excludes it. So d = 0.
- *a < 0:* a = −√(2−1/j). For j ≥ 2, b = 0: ω = 0, and λ = S^{2a} is the unique axis-regular solution, with (3.3) giving g_j. For j = 1, a = −1, b is free. g_ε has a = −1 and axis values with b = ±ε (`fields.py`: Ricci = 0 at a rational point for three ε, ω/λ = ε on the axis, ω = 0 on u = 0). By uniqueness g = g_ε. ∎

---

## 4. Step 2(b): the closed trapped spheres

### 4.1 Expansion of a surface of revolution
Let g = 𝒢(−dη²+dρ²)+(orbit metric with determinant W²), slice η = const, future = decreasing η. Let ẑ be the unit vector in the orbit orthogonal to ∂_φ. For a function α(ρ) let S be the surface of revolution with normal sin α e_ρ+cos α ẑ, q = sin α. Then
 (4.1) √𝒢·θ_± = ±(qW_ρ/W+q′) − [q²W_η/W+(1−q²)𝒟], 𝒟 = ½∂_η log(g_φφ𝒢).
*Proof.* The normal, extended independently of z and φ, has divergence (Wq)′/(W√𝒢). The second fundamental form has no (ρ,ẑ) component. Its trace on S is the sum over φ̂ and over the meridian direction cos α e_ρ−sin α ẑ, and the (φ̂φ̂) and (ẑẑ) components sum to W_η/(W√𝒢). ∎ This holds with twist.

### 4.2 The spheres
> **Theorem 2 [PROVED].** *In the slice η = 1 let S_R be the surface with sin α = ρ/R, 0 ≤ ρ ≤ R, reflected at its equator. It is a smooth embedded sphere.*
> *(i) In g_ε, every real ε: √𝒢·θ_+ ≤ 2/R−1. So S_R is trapped (θ_+ < 0, θ_− < 0) for each R > 2.*
> *(ii) In g_j, every j ≥ 1: √𝒢·θ_+ ≤ 2j/R−1. So S_R is trapped for each R > 2j.*
> *(iii) S_R encloses P for R large. For g_ε, R² > 1+(1+ε²)/16 is sufficient. So **R = 3 works for every |ε| < 3√3**.*

*Proof.* The profile has |dz/dρ| = tan α·√(𝒢g_φφ)/W. In the parameter α it is smooth, also through α = π/2.
(i) W = ρη, so W_ρ/W = 1/ρ and W_η/W = 1. g_φφ𝒢 = η²ρ²(η⁶+ε²ρ⁶), so
 (4.2) **𝒟 = 1+3/(1+ε²ρ⁶) ≥ 1** at η = 1 [SYMBOLIC].
The bracket in (4.1) is ≥ 1, and qW_ρ/W+q′ = 2/R.
(ii) At η = 1, W = (1+ρ)^{2j}−(1−ρ)^{2j} is a polynomial in ρ with only odd powers up to 2j−1 and positive coefficients. So 1 ≤ ρW_ρ/W ≤ 2j−1. Homogeneity gives W_η/W = 2j−ρW_ρ/W ≥ 1. Also 𝒟 = W_η/W+(a²−2a)S_η/S ≥ W_η/W, since a < 0, S > 0, and S_η = j(u^{j−1}+v^{j−1}) ≥ 0 for |u| ≤ v. So the bracket is ≥ 1 and qW_ρ/W+q′ ≤ 2j/R.
In both cases θ_− < 0, because the first term of (4.1) is ≥ 0.
(iii) √(𝒢g_φφ)/W ≥ 1 on the slice: it is √(1+ε²ρ⁶) for g_ε, and j2^{1/j}S^{a²−2a} with S ≥ 2 for g_j. So the region Ω_R contains {ρ²+z² ≤ R²}. A causal curve in P satisfies ρ ≤ η and |dz| ≤ (√(𝒢g_φφ)/W)|dη|. For g_ε this is ≤ √(1+ε²)η³|dη|, so |z| ≤ √(1+ε²)/4 at η = 1. For g_j the bound is a constant times a positive power of η, so |z| ≤ Z_j < ∞. ∎

- For Kasner this is the known fact that large spheres in t = const are trapped, in other coordinates.
- The flow of K gives such a sphere at every scale.
- *Exact and interval checks.* `disc.py`: (4.2). `ivcheck.py`: on 6000 intervals covering [0,R], the upper bound of √𝒢θ_+ is −0.333 for g_ε, R = 3, ε = 0, 0.3, 1, 5, 50, and at most −0.263 for g_j, j ≤ 8, R = 2j+1. The intervals are not needed for the proof. `sphere.py`: θ_± from ∇_aL_b of the full 4-metric, without (4.1): the same signs, consistent with the bounds, for five ε and five j.
- *Trapped cylinders* ([VS] 5.2): re-derived. Set q = 1: √𝒢θ_+ = W_ρ/W−W_η/W < 0 for ρ > η.

### 4.3 Consequence
> **Corollary 1 [PROVED].** *Let M be the maximal development of asymptotically flat vacuum data (hypotheses (X), (R1) to (R4) of [Red]). Suppose a Cauchy hypersurface of M contains a region isometric, with its second fundamental form, to a neighborhood of Ω_R in the slice η = 1 of a nonflat metric of Theorem 1, with S_R as in Theorem 2. Then the terminal past set P of O is not visible from a regular part of null infinity.*

*Proof.* S_R is an outer trapped enclosure and P∩Ω_R ≠ ∅. Use [Red] Proposition 3.2 and Corollary 3.3. ∎
*Scope:* the solution must agree with the exact one out to ρ = R, beyond N (ρ = 1). Agreement on P∪N only is a weaker hypothesis: for Kasner see [C] Proposition 5 (outline).

---

## 5. Step 3: stability of the conclusion

> **Corollary 2 [PROVED].** *Let g₀ be a nonflat metric of Theorem 1 and Ω_R, S_R as in Theorem 2. There is δ > 0 such that each metric g with |g−g₀|_{C¹} < δ on a neighborhood of Ω_R has θ_± < 0 on S_R. If a vacuum spacetime has a terminal past set P and scales s_k → 0 such that the rescaled metrics s_k^{−2}g converge in C¹ to g₀ on a neighborhood of Ω_R, with P∩Ω_R ≠ ∅ in the limit identification, and the slices lie in Cauchy hypersurfaces, then P is not visible.*

*Proof.* θ_± depends continuously on g and ∂g. S_R is compact, and √𝒢θ_+ ≤ −(1−2j/R) < 0. ∎
- A single good scale s_k is enough. Convergence only on P∪N is not enough: S_R lies outside N (ESTABLISHED 3.2).
- C¹ convergence is needed, not convergence of curvature.
- "Converges to one of these solutions" is a hypothesis. For an unknown vertex, that is statement (S) again, together with compactness of rescalings.

---

## 6. Step 4: without an axis

1. *What remains valid.* Corollary 2; step 1 of Theorem 3 (finitely many derivatives along a Killing field X with [K,X] = −cX, c > 0). At Kasner it applies to all three translations, since all have c > 0. So all smooth zero modes at Kasner are polynomial in the coordinates, up to gauge. This agrees with the quadratic modes of [Mod] Proposition 3.
2. *First failing line.* The classification needs Φ in 3.2: the axis makes the orbits orthogonally transitive and gives W = q²−p². Without a second Killing field there is no W. The statement (S) itself is false without an axis in the form "two Killing fields": F(ε,c), c ≠ 0, has one Killing field ∂_σ, with weight 4/3, and is smooth near P∪N for small c ([EC]).
3. *Form that is still consistent with all known solutions:* "a nonflat smooth homothetic vertex has a Killing field X with [K,X] = −cX, c > 1." In all examples |X|² then has negative weight. [OPEN]
4. *For F(ε,c)* the spheres S_R stay trapped for small c by Corollary 2. For larger c this file adds nothing.

---

## 7. Step 5: final statement

> **Theorem (proved part).** *Let g satisfy (H1), (H2), (H3): smooth homothetic vacuum on a neighborhood of P∪N, compact slices, an axis, a regular center, generators of N of finite affine length. Suppose in addition that g has a Killing field that is not a multiple of the axial one (H4). Then g is flat, g_ε, or g_j. In each nonflat case the exact self-similar exterior contains explicit closed trapped spheres that enclose O at every scale, and O is not visible in the sense of Corollary 1.*

**"Exactly self-similar smooth vacuum vertex with an axis": does not close.** What remains is exactly (S) in 2.4: the second Killing field must be derived from smoothness.

*Alternative to (S):* prove the trapped sphere without classification. The two inputs of Theorem 2 are 𝒟 > 0 and W_η/W ≥ 1/η. Both have no known replacement without X.

## 8. Prior work
Two web searches (self-similar vacuum with two Killing fields and connection formulas; homothetic axisymmetric rigidity), the file list of [Rep] (first part), and three files of [Rep] through automated summaries. This is a brief search, and **not a basis for a novelty claim**.

| source | relation |
|---|---|
| [Rep] R2/丑8 | same reduction, same list, m odd excluded; twisting case by a numerical scan in a and four values of the twist, stated there as not proved. No connection formula and no closed sphere seen in the summary |
| [Rep] R2/丑10 | linear statement for perturbations polynomial in z; exponent at the poles of g_j |
| Harada–Nakao–Nolan [0812.3462](https://arxiv.org/abs/0812.3462) | untwisted self-similar cylindrical vacuum, two-parameter family |
| Fackerell–Hartley [gr-qc/9809082](https://arxiv.org/abs/gr-qc/9809082) | Waylen's regular axisymmetric similarity solutions have one more, possibly homothetic, Killing field (abstract). Closest published statement to (S); a special class |
| [math-ph/0002037](https://arxiv.org/abs/math-ph/0002037) | Bianchi models and Painlevé III by the same linear system (search extract) |

The equation of Section 3 is of Painlevé type with a linear system with four singular points. A formula equivalent to (3.7) may be in that literature. I did not search for it further.

## 9. Points for a second reader
1. 3.1 items 3 to 6: the exclusion of X timelike or null on the axis and of c < 0. These arguments are short.
2. 3.4 step 1: single-valuedness of Ψ and its bounded behavior at the ends of the cut.
3. 3.2: that the null curve reaches u = 0 inside P∪N.
4. 2.3 step 1: the bounded evolution operator modulo gauge is taken from [Mod] Theorem 2, which has not been refereed; the closure of gauge solutions.
5. (H3) is used only to exclude c ≥ 2.

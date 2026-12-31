# The neck case in 3+1 dimensions: no inequality on data closes it; one integral condition along the evolution remains (2026-12-31)

One author (AI), one session, no second reader. Script and log: `neck/check.py`, `neck/check.log`. Sources: `neck/lit/`.
Levels: **PROVED** (argument here, from named theorems, not refereed); **OUTLINED**; **PUBLISHED** (identifier; "read" = I read the statement in the source); **NUMERICAL**; **CONJECTURE**; **OPEN**; **REFUTED**.
Theorems A and B and Conjecture N are those of WHY_FOUR.md. "Horizon" = marginally outer trapped surface with outgoing expansion θ₊ = 0. m = ADM mass.

## 1. Result

1.1 **Conjecture N is false, also in vacuum** (Theorem 1). It follows at once from a published theorem of Miao and Xie. There are vacuum, time-symmetric, asymptotically flat data with an outermost horizon of area 4π, mass at most 0.51, and diameter as large as we want.

1.2 **The first failing line of WHY_FOUR.md is also false.** A long thin horizon does not carry mass proportional to its length.

1.3 **No inequality on initial data can close the neck case.** The same data have waists of length tending to 0 between two parts of area 2π each, at fixed mass and fixed area (Corollary 1).

1.4 **A dynamical inequality exists** (Theorem 3, PROVED here). Let λ be the first eigenvalue of the Laplacian on the horizon. Stability in four dimensions gives ½∫|χ₊|²|∇u|² ≤ λ². This controls the outgoing shear. So λ^(-1/2), a length comparable to the size of the horizon, grows at a bounded rate, except for one term: (outward speed of the horizon relative to light) × (extrinsic curvature of the slice).

1.5 **The neck case is reduced to one statement** (5.1): that term, and the horizon speed, are integrable in time up to the singular time.

1.6 **Verdict on the item: does not close.**

**Plain meaning.** We hoped that a black hole of given mass cannot be very long. That is wrong: at one instant it can be as long and as thin as we want. So the exclusion must come from the motion. We proved that a horizon can become thin only if it moves outward faster than light at a rate that becomes infinite in a precise sense, or if the slice itself becomes singular fast enough.

**Implication:** the search for a mass, area, or hoop inequality for this item can stop. The remaining work is one estimate on the evolution. **Verdict: bad for Conjecture N, good for the dynamical route.**

## 2. Conjecture N, version by version

Let Σ be an outermost horizon of spherical topology, D its intrinsic diameter, A its area.

| version | statement | status |
|---|---|---|
| (a) | D ≤ C·m, vacuum | **REFUTED** (Theorem 1), already for time-symmetric data |
| (a′) | the same, data with nonnegative scalar curvature | **REFUTED** by Mantoulidis–Schoen, 1412.0382, Theorem 2.1 (read) |
| (b) | A ≤ 16πm² | PUBLISHED for time-symmetric data with nonnegative scalar curvature: Huisken–Ilmanen (one component of the horizon), Bray (total area). For general data the statement with the area of the outermost horizon is false (Ben-Dov, gr-qc/0408066, abstract). The form with the minimal enclosing area has only unrefereed proof claims (PENROSE.md, Section 2) |
| (c1) | shortest closed geodesic ≤ 4πm; Birkhoff invariant ≤ 4πm (Gibbons, 0903.1580) | **REFUTED** for nonnegative scalar curvature: 1412.0382, Theorem 4.2 (read). In vacuum also: apply Miao–Xie to the same surface of positive curvature (PROVED here, one line) |
| (c2) | shortest closed geodesic ≤ 16√(2π)·m ≈ 40.1 m, time-symmetric | PROVED here from two published theorems: length ≤ 4√2·√A for each metric on S² (Rotman, Proc. AMS 134 (2006), statement seen in search results only) and (b) |
| (c3) | greatest axisymmetric circle ≤ 8πm, axisymmetric maximal data, J ≠ 0, outermost minimal surface | PUBLISHED: Reiris–Gabach Clément, 1306.1019, Proposition 1 (read) |
| (d) | D² ≤ C·A for stable surfaces in vacuum | **REFUTED** (Theorem 1). The reverse is also not general: A ≤ 4Dℓ is all that Theorem A gives |

2.1 **What is true about diameter.**
- *Scalar curvature ≥ Λ > 0 in the ambient space:* D < (2√6π/3)/√Λ for stable minimal surfaces, and this is sharp (Hu–Xu–Zhang, 2411.18928, Theorem 1.1, read; the method is that of Schoen–Yau 1983). For horizons with matter density at least c: Galloway, 2308.03728. In vacuum both give nothing.
- *Axisymmetric with J ≠ 0:* the meridian length L satisfies L² ≤ A/𝒟(δ), with 𝒟 > 0 a function of A/|J| that the authors do not give explicitly (1306.1019, equation (19), read).

2.2 **Strongest theorem available for "diameter ≤ C·mass"** (assembled from published results). *Let the data be maximal, axisymmetric, asymptotically flat, with the energy condition of 1306.1019. Let S be a connected, stable, axisymmetric, outermost minimal surface with J ≠ 0. Then L ≤ 4√π·m·𝒟(δ)^(-1/2), where δ depends only on A/|J|.* The constant cannot be uniform as J/A → 0, because of Theorem 1 with axisymmetric γ and J = 0.

## 3. Refutation on initial data

**Published input (Miao–Xie, 1907.02039, Theorem 1.3, read).** *Let γ be a metric with positive Gauss curvature on S². For each ε > 0 there is an asymptotically flat (M,g) ≅ S²×[1,∞) with zero scalar curvature, whose boundary is isometric to γ and has zero mean curvature, whose interior is foliated by closed surfaces with positive mean curvature, and with m ≤ √(|S²|_γ/16π) + ε.*

> **Theorem 1 [PROVED from the input].** *For every D₀ and ε > 0 there are asymptotically flat, time-symmetric, vacuum data with a connected horizon Σ that is the outermost one, with A = 4π, m ≤ ½ + ε, and intrinsic diameter ≥ D₀.*

*Proof.* Let γ_k be the prolate ellipsoid with axes (1,1,k), scaled to area 4π. It has positive curvature. Its diameter tends to infinity with k (order √k). Apply the input. With zero second fundamental form of the slice, horizons are minimal surfaces, and the constraints reduce to zero scalar curvature. A closed minimal surface in M that is not the boundary would touch a leaf of the foliation from inside at its outermost point. The leaf has positive mean curvature, so this contradicts the maximum principle. So Σ = ∂M is the only one, and it is outermost. ∎

> **Corollary 1 [PROVED].** *In the same data the equator γ₀ of Σ separates Σ into two parts of area 2π, and its length tends to 0 as D₀ → ∞.* 

*Proof.* The equator of the unscaled ellipsoid has length 2π and its area is of order k. After scaling the length is of order k^(-1/2). ∎ Theorem A is respected: the surface is thin everywhere.

3.1 **Consequence for inequalities.** Let F(m, A, A₁) be a positive function. The statement "each closed curve on an outermost vacuum horizon that separates parts of area ≥ A₁ has length ≥ F" is false. The Hawking mass of Σ is √(A/16π), so it adds no information. The angular momentum is 0 here. Adding J ≠ 0 repairs the statement only in axisymmetry (2.1); without axisymmetry the case J ≠ 0 is OPEN.

3.2 **Boundary.** The data above have Σ as inner boundary. For nonnegative scalar curvature 1412.0382 states that the interior can be filled. In vacuum, the doubling across Σ should be smooth: in the variable s with Σ = {s = 0}, the lapse of the foliation has an even expansion in s (OUTLINED; I did not write the estimates). The refutation of (a) does not need this, since the exterior of a horizon is an admissible data set for N.

3.3 **Why "mass proportional to length" fails.**
- For a surface of positive curvature with zero mean curvature, the Liu–Yau (and Brown–York) mass is (1/8π)∫H₀, with H₀ the mean curvature of the isometric convex surface in Euclidean space. For a convex body ∫H₀ = 4π × (mean width), and mean width ≥ half of the extrinsic diameter. So
 (3.1) m_LY(Σ) ≥ D/(2π) [PROVED for positive curvature; it uses intrinsic diameter ≤ (π/2) × extrinsic diameter for convex surfaces].
- So the *quasi-local* mass of a long horizon is proportional to its length. This is the correct form of the heuristic in WHY_FOUR 4.4 ("¼ per length").
- But the inequality m_ADM ≥ m_LY(Σ) is false: Theorem 1 violates it by any factor. In the Shi–Tam monotonicity the quantity (1/8π)∫(H₀−H) *decreases* outward to m_ADM. The difference is negative binding energy. Hence route (i) of the task fails for each surface close to Σ, and positivity of the Liu–Yau or Wang–Yau mass gives only a lower bound 0.
- Route (ii): A ≤ 16πm² and A₁ ≤ 4Dℓ are compatible with ℓ → 0, D → ∞. Corollary 1 shows that both can hold at the same time.

3.4 **Numerical evidence that agreed with N, and why.** Brill–Lindquist and spindle data have conformally flat metrics, so the shape of the horizon is not free. Yoshino (0712.3907, abstract) finds highly distorted horizons in colliding waves, "although it cannot be arbitrarily long". These are special families. In the merger literature (Pook-Kolb–Hennigar–Booth, 2104.10265, abstract; 0811.4721, abstract; 2609.11819, abstract) the outermost horizon jumps to a common surface that forms with vanishing principal eigenvalue. By Theorem A that surface has no thin waist between fat parts. A closing neck is not reported there.

3.5 **Decision for task 2(iii).** The neck case is **not** excluded kinematically. It can only be excluded dynamically.

## 4. The dynamical inequality

### 4.1 Setting
Slices with unit normal n, lapse N > 0, second fundamental form k (χ_n = k). Σ_t = smooth family of horizons (S²) in the slices, t ∈ [t₀,t_c). ν = outward normal in the slice, l = n + ν, χ = χ₊ = null second fundamental form along l (trace-free, since θ₊ = 0), second fundamental form in the slice = χ − k_Σ. The normal velocity of the family is V = Nn + σν. Put
 f = σ − N (f = 0: the tube is null; f > 0: spacelike).
Vacuum, or matter with the dominant energy condition. u, λ = first nonconstant eigenfunction and eigenvalue of −Δ on Σ_t.

**Equation for f.** V = N l + fν, and θ₊ = 0 is preserved. So (Andersson–Mars–Simon, 0704.2889)
 (4.1) Lf = N(|χ|² + Ric(l,l)) ≥ 0, L = stability operator in the direction ν.
If the horizons are stable and f ≥ 0, then f > 0 everywhere, or f ≡ 0 and χ = 0 (strong maximum principle).

### 4.2 Two eigenvalue estimates
> **Theorem 2 [PROVED].** *Let Σ be a stable horizon, S², in 3+1 data with the dominant energy condition.*
> *(i) ½∫|χ|²|∇u|² ≤ λ² (with ∫u² = 1).*
> *(ii) The principal eigenvalue μ of the stability operator satisfies μ ≤ λ.*
> *(iii) If a closed curve of length ℓ separates parts of area ≥ A₁, then λ ≤ 32ℓ²/A₁².*
> *(iv) If Σ belongs to a tube with f > 0, then ∫ ½·(σ+N)/(σ−N)·|χ|²|∇u|² ≤ λ².*

*Proof.*
1. *Bochner.* Integrate ½Δ|∇u|² = |∇²u|² − λ|∇u|² + K|∇u|². With ∫|∇u|² = λ this gives ∫|∇²u|² + K|∇u|² = λ². Put w = |∇u|, a Lipschitz function. Then |∇w| ≤ |∇²u|, so
 (4.2) ∫|∇w|² + Kw² ≤ λ².
2. *(i)* Stability gives ∫|∇ψ|² + Kψ² ≥ ½∫|χ|²ψ² for Lipschitz ψ (Galloway–Schoen; WHY_FOUR (4.2)). Take ψ = w.
3. *(ii)* With the principal eigenfunction the same argument gives ∫|∇ψ|² + (K − ½|χ|²)ψ² ≥ μ∫ψ². Take ψ = w and use ∫w² = λ. So μλ ≤ λ².
4. *(iii)* By Theorem A each part has depth ≥ A₁/(4ℓ), and the area within distance a of the curve is ≤ 4aℓ. Take a = A₁/(8ℓ). Let F = ±1 at distance ≥ a on the two sides, linear between. Its energy is ≤ 4aℓ/a² = 32ℓ²/A₁. On each side F = ±1 on area ≥ A₁/2, so ∫(F−c)² ≥ (A₁/2)[(1−c)²+(1+c)²] ≥ A₁ for each constant c.
5. *(iv)* Let X be the rotation one-form and Y = X − ∇log f. Then Lf/f = div Y − |Y|² + K − ½|χ|² − (matter term ≥ 0). Multiply by ψ², use (4.1), integrate: ∫(½ + N/f)|χ|²ψ² ≤ ∫|∇ψ|² + Kψ². Take ψ = w, and note ½ + N/f = (σ+N)/(2(σ−N)). ∎

**Use of dimension four.** In step 1 the Ricci curvature of Σ appears, and in step 2 half of its scalar curvature. They are equal only for surfaces. For three-dimensional sections (4+1) the two steps do not combine. This is the test required in WHY_FOUR 6.4, item 2.

**Answer on the principal eigenvalue (task 3).** *A waist ℓ → 0 between parts of area ≥ A₁ forces μ ≤ 32ℓ²/A₁² → 0.* So the horizon loses strict stability at the pinch. The stability inequality gives no such statement in 4+1: in the example of WHY_FOUR 4.2 the operator −Δ + ½·(scalar curvature) stays ≥ 3c.

### 4.3 Growth of the horizon
> **Theorem 3 [PROVED].** *Let Σ_t be a smooth family of stable horizons with f ≥ 0. Put ρ(t) = λ(t)^(-1/2) and*
>  c² = (1/λ)∫ σ²·(σ−N)/(σ+N)·|∇u|², q = sup_Σ f|k̂_Σ|/√2 + ½ sup_Σ f(tr_Σ k)⁻ ≤ √2 sup_Σ f|k_Σ|,
> *with k̂_Σ the trace-free part of k restricted to Σ. Then ρ is locally Lipschitz and for almost every t*
>  **(4.3) ρ′ ≤ c + qρ.**
> *So ρ(t) ≤ e^{∫q}(ρ(t₀) + ∫c), and each closed curve that separates parts of area ≥ A₁ on Σ_t has length*
>  **(4.4) ℓ ≥ A₁ / (√32·ρ(t)) ≥ (A₁/√32)·e^{−∫q}/(ρ(t₀) + ∫c).**

*Proof.*
1. *Metric.* ∂_t g_Σ = 2N k_Σ + 2σ(χ − k_Σ) = 2σχ − 2f k_Σ.
2. *Eigenvalue.* λ is the minimum of energy/variance. At a time of differentiability its derivative is that of the quotient for a fixed eigenfunction u. The energy in dimension 2 depends only on the conformal class. So
 λ′ = −∫(2σχ − 2f k̂_Σ)(∇u,∇u) + λ∫ f(tr_Σ k)u².
3. *Outgoing shear.* For a trace-free symmetric h on a surface, |h(e,e)| ≤ |h||e|²/√2. So the first term is ≥ −√2∫σ|χ||∇u|². By Cauchy–Schwarz with the weight of Theorem 2 (iv),
 ∫σ|χ||∇u|² ≤ (∫½·(σ+N)/(σ−N)·|χ|²|∇u|²)^{1/2}·(∫2σ²·(σ−N)/(σ+N)·|∇u|²)^{1/2} ≤ λ·(2c²λ)^{1/2}.
 So this term is ≥ −2cλ^{3/2}. (If f ≡ 0, then χ = 0 and it vanishes.)
4. *Slice terms.* They are ≥ −√2 sup(f|k̂_Σ|)λ − sup(f(tr_Σ k)⁻)λ.
5. ρ′ = −½λ^{-3/2}λ′ gives (4.3). Gronwall and Theorem 2 (iii) give (4.4). ∎

*Check* (`neck/check.log`, NUMERICAL): (4.2), μ ≤ λ for the symmetrized operator, (iii) for ellipsoids with axis ratio 1 to 100 and four dumbbells, and the derivative formula of step 2 against finite differences. All pass. Theorem 3 itself was not tested on a spacetime.

### 4.4 Consequences
4.4.1 **Without control of the ambient curvature.** The second fundamental form of Σ in the slice and the ingoing shear do not occur in (4.3). Stability absorbs the outgoing shear completely.

4.4.2 **Null limit.** For f → 0 both c and q tend to 0. So a nearly null horizon tube cannot pinch in finite time. This replaces the remark on shrinking after Theorem B, which needed a smooth blow-up limit.

4.4.3 **Exclusion of the linear law (PROVED).** *Suppose c is integrable on [t₀,t_c) and q ≤ κ/(t_c−t) with κ < 1. Then ℓ ≥ const·(t_c−t)^κ, so ℓ ≤ a(t_c−t) is impossible for parts of fixed area.* For example this holds if c is integrable, |k_Σ| ≤ C₁/(t_c−t), and f ≤ ε with √2·εC₁ < 1. In 4+1 the pinch is reported with exactly this law and with a nearly null tube (WHY_FOUR 3.1, 4.3). So a pinch of the reported type has no analog here, if f and k obey these bounds. That they do is the content of (5.1).

4.4.4 **Formation of a common horizon is allowed.** Near formation the outer branch moves like (t−t\*)^{1/2} (2609.11819, abstract). So σ ~ (t−t\*)^{-1/2}, which is integrable. If the slice geometry is bounded there, then ∫c and ∫q are finite. The bound survives such an event on the new branch, starting from its own value of ρ.

4.4.5 **Area law.** The area of a dynamical horizon grows if the ingoing expansion is negative (Ashtekar–Krishnan). This gives A(t) ≥ A(t₀). It gives no lower bound for ℓ, by Corollary 1. So area monotonicity cannot replace (4.3).

4.4.6 **Compatibility with Theorem B.** A flat cylinder with χ = 0 and f = 0 satisfies (4.1) for each radius. So the blow-up limit alone gives no contradiction. If f does not vanish in the limit, then (4.1) with χ = 0 gives Lf = 0, so f is a constant multiple of the positive function φ of Theorem B (its proof gives Y = 0). By step 1 the circumference then changes only through −2f k_Σ. **The exact condition for a shrinking limit is f·k(φ̂,φ̂) > 0 on the neck.** This is the term q.

4.4.7 **Axisymmetry with J ≠ 0.** J of a component is conserved in vacuum. With a bound on the area the pinch is excluded without (5.1) (1306.1019; WHY_FOUR 6.2).

## 5. The remaining statement

> **(5.1) [OPEN].** *Let Σ_t, t < t_c, be the outermost horizons of a vacuum development of generic asymptotically flat data, in a foliation that reaches the singular time t_c. Then ∫^{t_c}(c + q)dt < ∞; it is sufficient that ∫ sup_Σ[ f|k_Σ| + σ√(f/(σ+N)) ] dt < ∞.*

5.2 **Theorem 4 [PROVED].** *If (5.1) holds, and the outermost horizons form a smooth family of stable surfaces with f ≥ 0 on an interval [t₁,t_c), then no waist on Σ_t that separates two parts of area ≥ A₁ > 0 tends to length 0 as t → t_c.* (This is (4.4).)

5.3 **What (5.1) is and is not.**
- It is not a hypothesis of regularity: q may diverge, for example like (t_c−t)^{-1+δ}, and k may diverge faster where f is small.
- It is scale-critical. In a self-similar pinch k ~ 1/(t_c−t) and f ~ const, so ∫q diverges logarithmically. The first failing line is a smallness estimate for f on the neck. Equation (4.1) gives ∫N|χ|²/f ≤ 4π, which bounds f from *below* by the shear, and not from above.
- An upper bound for f requires a lower bound on μ. But μ → 0 at a pinch (Theorem 2). This is the precise difficulty.
- The slicing can be chosen. A slicing with k_Σ = 0 on the horizon removes q. Then only ∫c remains. I did not prove that such a slicing exists up to t_c.

5.4 **Not covered by Theorem 4.**
1. Infinitely many jumps of the outermost horizon that accumulate at t_c. (Under a genericity assumption the tube is smooth up to finitely many jump times: 0811.4721, abstract. I did not check whether this holds up to a singular time.)
2. A pinch that cuts off a part whose area tends to 0.
3. Horizon tubes with f < 0 somewhere. They are excluded for strictly stable horizons by (4.1).

## 6. The event horizon

6.1 **Known.**
- Area theorem; and "black holes cannot bifurcate" (Hawking–Ellis, Proposition 9.2.5, cited through 2210.13501). Both assume that the region outside is predictable. This is a part of the conclusion.
- No closed curve carried by the generators of an event horizon shrinks to length 0 in finite affine length (Horowitz–Maeda, hep-th/0105111).
- Necks on event horizons do occur in 3+1, at a merger, with arbitrarily small waist. They open. So a kinematic exclusion for event horizons is false for this reason also.
- Theorems A, 2, and 3 use stability. Event-horizon sections do not have it.

6.2 **Can the trapped region replace the event horizon in the weak-censorship chain? Yes, for the exclusion step.**

> **Proposition 5 [PROVED from FULL_WCC_REDUCTION, Proposition 3.2 and Corollary 3.3].** *Let P be a past set that ends at a singularity and is visible from null infinity. Let Σ_t = ∂Ω_t be a strictly stable outermost horizon in a slice of the development. Then P ∩ int Ω_t = ∅. No predictability is assumed.*

*Proof.* Let φ > 0 be the principal eigenfunction. The surfaces at signed distance −εφ satisfy θ₊ = −εμφ + O(ε²) < 0. So they bound outer trapped enclosures Ω_{t,ε}. By Corollary 3.3, P ∩ Ω_{t,ε} = ∅. Every point of int Ω_t lies in Ω_{t,ε} for small ε. ∎

6.3 **What this gives.**
- A signal from inside the neck is hidden. Only past sets that reach the pinch *from outside* the horizon can be visible. The proposition does not hide them, because their past does not meet the trapped region.
- So Proposition 5 replaces the event horizon, but it does not exclude a pinch. For the pinch one needs (5.1).

6.4 **Dichotomy for a neck of the event horizon** that closes at a visible singular point.
 (i) The neck contains a tube of the outermost apparent horizon that joins two parts of area ≥ A₁. Then the waist of that tube also closes, and Theorem 4 excludes this if (5.1) holds.
 (ii) No such tube is in the neck. Then no trapped enclosure passes through the neck. For the chain this is a visible singular point in an untrapped region. It belongs to statements (C) and (S) of COMBINE.md, and the word "neck" gives no additional information.
 So the event horizon is not a separate item. Case (ii) is the main open problem and not a part of the neck case.

## 7. Verdict

| question | answer |
|---|---|
| Does an inequality on data close the neck case? | **No.** Refuted for all bounds by mass, area, and Hawking mass, in vacuum (Theorem 1, Corollary 1) |
| Does an inequality along the evolution close it? | It reduces it to (5.1) (Theorems 3, 4) |
| Visible singularities formed by a horizon neck in 3+1 vacuum, two parts of fixed area | **Does not close.** One named statement remains: (5.1) |

7.1 **Corrections to earlier files** (not edited here).
- WHY_FOUR.md 6.2: Conjecture N is false, so Proposition 1 there has a false hypothesis. The "first failing line" is false. Theorems A and B are not affected.
- WHY_FOUR.md 4.4 and 5.3: "a neck of length L has M ≈ L/4", "they need mass ~ length": true for the Liu–Yau mass (3.1), false for the ADM mass.
- WHY_FOUR.md 2, item 5 and 6.4: replace "one inequality between length and mass" by (5.1).
- WHY_FOUR.md 7: "not found: a counterexample to Conjecture N". It follows from 1412.0382 and 1907.02039.

## 8. Prior work and search record
- *Read (statements):* 1907.02039; 1412.0382 (introduction, theorems); 2411.18928 (Theorem 1.1); 1306.1019 (Theorems 1–5, Proposition 1); 1002.3274 and 2308.03728 through WHY_FOUR.md.
- *Abstract only:* 0710.1005 (Smith: horizons of prescribed geometry), 0712.3907, 0811.4721, 0704.2889, 2009.07933, 2104.10265, 2609.11819, 2610.37938, 2605.30458.
- *Not opened, cited from memory or from our files:* Huisken–Ilmanen, Bray, Ashtekar–Krishnan, Schoen–Yau 1983, Hawking–Ellis, Liu–Yau, Wang–Yau. Of the hoop literature named in the brief (Malec; Bizoń–Malec–Ó Murchadha; Khuri 0912.3533; Hod) I saw titles only. It concerns the *formation* of horizons, mainly in spherical symmetry.
- *Channels:* arXiv API (22 queries; several returned nothing), web (6 searches), GitHub (2 queries, no match), Zenodo (2 queries, no usable result). Hexagon and Physics Commons: one combined web search, no result.
- *Not found:* Theorem 2 (i), (ii), (iv) and Theorem 3, or the use of Miao–Xie against a diameter bound. The ingredients are standard (Bochner, Galloway–Schoen, Hersch-type test functions). The search is short. **No claim of novelty.**

## 9. Points for a second reader
1. (4.1): sign conventions, and that varying N along l adds no derivative term because θ₊ = 0.
2. Theorem 2 (iv): the identity for Lf/f.
3. Theorem 3, step 2: sign of the trace term, and λ of multiplicity greater than one.
4. The use of f ≥ 0 for stable horizons that are not strictly stable.

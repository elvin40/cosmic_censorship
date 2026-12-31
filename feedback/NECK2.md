# The neck case in 3+1 vacuum, second part: (5.1) does not follow from the horizon tube alone (2026-12-31)

One author (AI), one session, no second reader. Script and log: `neck2/check.py`, `neck2/check.log`. Sources: `neck2/lit/`.
Levels: **PROVED** (argument here, not refereed); **OUTLINED**; **PUBLISHED** ("read" = I read the statement); **SYMBOLIC** (checked by computer algebra at random jets); **NUMERICAL**; **HEURISTIC**; **OPEN**; **REFUTED**.
Theorems A, B: WHY_FOUR.md. (5.1): NECK.md. "Horizon section" = marginally outer trapped sphere, θ₊ = 0.

## 1. Result

1.1 **Verdict: does not close**, for "pinch of a stable marginally outer trapped tube between parts of fixed area in 3+1 vacuum".

1.2 **The slicing is not needed.** In NECK.md the terms c and q depend on the slice. They can be written with the tube alone (Theorem 1). c is one half of the root mean square of the proper speed of the tube. q contains only the trace-free ingoing second fundamental form. The ingoing expansion drops out, if it is not positive. So item 3 of the task (choice of a slicing) is empty for a given tube.

1.3 **The area bound and the shear flux do not give (5.1).** The area bound gives an integral of (speed)² × |θ₋|. We need an integral of (speed). The two differ by one factor: the total redshift-normalized length of the tube.

1.4 **A conditional closure is PROVED** (Theorem 2). If this length is finite, if θ₋ and κ stay bounded as stated, and if the energy of the eigenfunction does not concentrate, then (5.1) holds and no pinch occurs.

1.5 **The exact failing scenario** (Theorem 3, Proposition 4). A horizon can become thin slowly, in infinitely many e-foldings of the surface gravity. Its speed tends to 0, the total shear flux is finite, the area is bounded, and the waist tends to 0. The null data for this are PROVED to exist, as explicit smooth vacuum data on a complete null hypersurface. The tube next to it is OUTLINED.

1.6 **What is missing is a global statement on the exterior.** The shear flux is an L² norm in time. A pinch is prevented by an L¹ norm in the same time. Only the region outside the horizon can supply that decay.

**Plain meaning.** We tried to prove that a four-dimensional black hole cannot pinch by looking only at its surface. This is not enough. The surface can be stretched very slowly for a very long time, with little total energy. To exclude this, one must prove that the outside of a black hole does not keep pulling on it.

**Implication:** the search for an identity or an area law along the horizon that closes the item can stop. **Verdict: bad for closing the neck case by a local argument, good for the location of the gap.**

## 2. The tube equations, without a slicing

### 2.1 Setting
H = ∪S_t, spheres with θ₊ = 0, vacuum. l, l₋ = future null normals, outgoing and ingoing, ⟨l,l₋⟩ = −2. V = normal velocity of S_t:
 (2.1) V = αl − (f/2)l₋, |V|² = 2αf.
f > 0, α > 0: H is spacelike. f = 0: H is null. χ₊, χ₋ = second fundamental forms of S along l, l₋. η = −θ₋. X_A = −½⟨D_A l,l₋⟩, κ = −½⟨D_V l,l₋⟩ (surface gravity of the tube). g = metric of S_t, K = its Gauss curvature.
In the notation of NECK.md: f = σ−N, α = (σ+N)/2, 2k_Σ = χ₊+χ₋. Under l → e^w l, l₋ → e^{−w}l₋ the products αf, αχ₊, fχ₋, (α/f)|χ₊|² do not change. One can always choose α = 1.

### 2.2 Equations (α = 1)
 (2.2) ∂_t g = 2χ₊ − fχ₋, ∂_t dμ = ½fη dμ
 (2.3) L₋f := −Δf + 2X·∇f + (K − |X|² + div X)f = |χ₊|²
 (2.4) ∂_tη = −κη − ½f(|χ̂₋|² + ½η²) + 2(K − |X|² − div X)
 (2.5) ∂_tX = dκ − div χ₊ + (terms with a factor f).
*Level: SYMBOLIC.* In the polarized axisymmetric class with general X, the Hamiltonian constraint of H is (2.3)/f + ½(2.4), and the radial momentum constraint is (½(2.3)/f − ¼(2.4)), with residual ~10⁻¹⁵. The tangential one is (2.5) with the terms −½fηX − ½div(fχ̂₋) + ¼(f dη − η df) (check.log, first three lines). Without symmetry they are the known equations (Hayward; Ashtekar–Krishnan gr-qc/0308033; Booth–Fairhurst gr-qc/0610032); I did not check signs there separately.

2.3 **Flux identity** (PROVED). Divide (2.3) by f and integrate: ∫(α/f)|χ₊|² + |X − ∇log f|² = 4π on each section. With the boost for which f = dr/dt, r = area radius, this is the area balance law of Ashtekar–Krishnan: total flux = 4πΔr. It is an identity and gives no bound for |V|.

2.4 **Area identity.** 2ΔA = ∫∫ fη dμdt.

## 3. The dynamical inequality, re-derived

> **Theorem 1 [PROVED].** *Let H be smooth, foliated by stable sections, f > 0, θ₋ ≤ 0, vacuum. Let dm be a fixed measure on S² (transported along V) with p = dm/dμ_t ≤ 1, for example dm = dμ at the initial time. Let λ be the first eigenvalue of ∫|∇u|²dμ / ∫u²dm (u with m-mean 0, ∫u²dm = 1), ρ = λ^(-1/2), and ⟨·⟩ the mean with the probability measure |∇u|²dμ/λ. Then for almost every t*
>  **(3.1) ρ′ ≤ ½⟨|V|²⟩^{1/2} + (1/(2√2))⟨f|χ̂₋|⟩ρ.**
> *Each closed curve of length ℓ that separates two parts of m-measure ≥ m₁ satisfies ℓ ≥ m₁/(√32·ρ).*

*Proof.*
1. −Δu = λpu. Bochner: ∫|∇²u|² + K|∇u|² = λ²∫p²u²dμ ≤ λ². With w = |∇u|: ∫|∇w|² + Kw² ≤ λ².
2. By the computation of 2.3 with a test function ψ: ∫(α/f)|χ₊|²ψ² ≤ ∫|∇ψ|² + Kψ². Take ψ = w. So ∫(α/f)|χ₊|²|∇u|² ≤ λ².
3. The Dirichlet energy depends only on the conformal class, and dm does not depend on t. So λ′ = −∫(2αχ₊ − fχ̂₋)(∇u,∇u). There is no trace term.
4. For trace-free h: |h(e,e)| ≤ |h||e|²/√2. Cauchy–Schwarz: √2∫α|χ₊||∇u|² ≤ √2·λ·(∫αf|∇u|²)^{1/2}, and αf = ½|V|². Then ρ′ = −½λ^{-3/2}λ′ gives (3.1).
5. Waist: Theorem 2 (iii) of NECK.md. Strips of width a have m-measure ≤ area ≤ 4aℓ. Use a = m₁/(8ℓ). The two parts may have different size. ∎

So **c = ½⟨|V|²⟩^{1/2}** and **q = ⟨f|χ̂₋|⟩/(2√2)**. Both c dt and q dt do not depend on the parameter t, on the boost, or on a slicing.
Without the measure m (NECK.md version) q has the additional term ½⟨f η⟩-type trace part: exactly ¼∫fηu² ≤ ¼sup(fη).

3.1 **Comparison with NECK.md.** Theorem 3 there is confirmed, with other constants. Three corrections:
1. *NECK 5.3, last item, is wrong.* "A slicing with k_Σ = 0 on the horizon removes q." The trace of k_Σ is θ₋/2 (up to a boost factor). So k_Σ = 0 is impossible where θ₋ ≠ 0.
2. The trace part of q can be removed when θ₋ ≤ 0 (step 3).
3. With α = 1, f measures speed relative to light: c = (½⟨f⟩)^{1/2}. So c is of order √f and not of order f. A nearly null tube makes c small only as the square root.

3.2 **Tests.**
- *Vaidya (not vacuum; spherical; read off by hand).* Tube r = 2m(v): f = 2m′, η = 4/r, |V|² = 4m′. The trace term gives ρ′/ρ = ¼fη = 2m′/r = r′/r. This is an equality. With the measure m, both sides give ρ′ = 0 ≤ c.
- *The term c is almost sharp* (NUMERICAL, check.log). For the family of 5.1 with small speed, f from (2.3), q = O(speed²): ρ′/c = 0.76, 0.88, 0.93, 0.956, 0.963, 0.965, 0.965 for a = 0, 1, 3, 10, 30, 100, 300. So c cannot be replaced by a smaller quantity of the same type.

## 4. Attack on (5.1)

### 4.1 What the known bounds control
| quantity | controlled? |
|---|---|
| flux ∫∫(α/f)\|χ₊\|² (boost f = dr/dt) | finite, by identity 2.3. Contains no upper bound of f |
| ∫∫ fη dμdt = 2ΔA | finite, if the area is bounded |
| c ~ ⟨f⟩^{1/2} | needs a square root in time: ∫√f dt ≤ (∫f)^{1/2}·(length of the t-interval)^{1/2}, in the normalization α = 1 |
| f from (2.3) | f ≤ sup\|χ₊\|²/min(K − …); the operator L₋ has principal eigenvalue ≤ λ → 0 at a pinch. So f ~ \|χ₊\|²/λ and c ~ \|χ₊\|ρ |

The last line shows why elliptic regularity does not help. With c ~ |χ₊|ρ, (3.1) becomes ρ′ ≲ |χ₊|ρ. This is only the trivial bound for the rate of change of a metric. **The content of (5.1) is that ∫ sup|χ₊| dt < ∞ (α = 1).** The flux gives information on the square of |χ₊|.

### 4.2 Conditional closure
> **Theorem 2 [PROVED].** *Let H be as in Theorem 1, t ∈ [0,S), with α = 1. Assume:*
> *(a) S < ∞; (b) 0 < η₀ ≤ −θ₋ ≤ η₁; (c) κ ≥ −κ₁; (d) the area is ≤ A\*; (e) |∇u|² ≤ Gλ.*
> *Then, with E = η₁A\* + S(8π + κ₁η₁A\*) + ½η₁ΔA,*
>  ∫c dt ≤ (G·S·ΔA/η₀)^{1/2}, ∫q dt ≤ G·(ΔA·E/(2η₀))^{1/2}.
> *So ρ stays bounded and each waist between parts of m-measure ≥ m₁ has length bounded below.*

*Proof.* (b) and 2.4 give ∫∫f dμdt ≤ 2ΔA/η₀. By (e), ∫c dt = ∫(½⟨f⟩)^{1/2}dt ≤ (½SG∫∫f)^{1/2}. Integrate (2.4) over the section, with ∂_t dμ = ½fη dμ and ∫(K − |X|² − div X) ≤ 4π:
 d/dt∫η ≤ κ₁η₁A\* − ½∫f|χ̂₋|² + ¼∫fη² + 8π.
So ½∫∫f|χ̂₋|² ≤ E. Cauchy–Schwarz: ∫q ≤ (G/(2√2))(∫∫f)^{1/2}(∫∫f|χ̂₋|²)^{1/2}. Then apply Gronwall to (3.1). ∎

> **Corollary [PROVED].** *If the spacetime is axisymmetric, the sections are axisymmetric with K ≥ 0, and the waist is a circle of symmetry, then (e) is not needed: G ≤ 64A\*/m₁².*

*Proof.* Use axisymmetric functions only. Let r(s) be the radius of the circles; it is concave. The flux of ∇u gives |u′|² ≤ λ²A_s/(4π²r²), with A_s the area of the cap. Let r_w be the smallest radius among circles that separate parts ≥ m₁. So λ ≤ 32(2πr_w)²/m₁². If r ≥ r_w, then |u′|²/λ ≤ 32A\*/m₁². If r < r_w, the point is in a cap that ends at s₁ with r(s₁) ≥ r_w. By concavity r increases on the cap up to that point, A_s ≤ 2πsr, s/r ≤ s₁/r(s₁), and πs₁r(s₁) ≤ A\*. This gives 64A\*/m₁². ∎

**Meaning of (a).** S is the length of the tube in the parameter in which its outgoing part is the null normal l with −θ₋ between η₀ and η₁. On a stationary horizon this is the number of e-foldings 1/κ. So: **a pinch at bounded area needs infinite redshift-normalized time, or θ₋ → 0 or −∞ in each such normalization, or κ → −∞, or concentration of |∇u|² (not in the case of the corollary).**
Compare: in 4+1 the reported pinch has R = a(t_c−t) and surface gravity 1/(2R). Then ∫κdt = (1/2a)·log(1/(t_c−t)) → ∞. The pinch happens in finite outside time but in infinite redshift-normalized time. (HEURISTIC, from the published fits quoted in WHY_FOUR 3.1.) So the class left open by Theorem 2 is the class in which the known pinches are.

### 4.3 The proposed contradiction argument does not work
The proposal was: a pinch needs infinite ∫(c+q); this is controlled by the shear flux near the neck; that flux tends to 0 by Theorem B.
- Theorem B gives |χ₊| → 0 on the neck at the scale of the neck, for each sequence of times. This is a pointwise statement in time. It gives no rate.
- In the example of Section 5, |χ₊| → 0, f → 0, c → 0, and the flux is finite. But ∫c dt = ∞.
- So "null-like at the neck" is true and is not sufficient. **REFUTED as a method** (at the level of Section 5).

## 5. The failing scenario

### 5.1 An explicit thinning family
In coordinates x ∈ [−1,1], φ ∈ S¹ let
 (5.1a) g_a = dx²/F_a + F_a dφ², F_a = y/(1+ay), y = 1−x², a ≥ 0.
The area form is dx dφ for each a. So the area is 4π and ∂_a g_a is trace-free. F_a(±1) = 0, F_a′(±1) = ∓2: g_a is smooth at the poles. F_a is concave, so K = −½F_a″ > 0. The equator bisects the area and has length 2π/√(1+a) → 0. The diameter tends to infinity. K = 1+4a at the poles.
For a motion a(t): |½∂_t g_a|² = ½(ȧ y/(1+ay))² ≤ ½(ȧ/a)².

### 5.2 Smooth null data
> **Theorem 3 [PROVED].** *For each ε > 0 there are smooth, axisymmetric characteristic data for the vacuum equations on 𝒩 = S²×[0,∞), generated by l with D_l l = κl, such that: |κ−1| ≤ ε; 0 ≤ θ₊ ≤ ε, θ₊ → 0; the area of the sections S_v increases from 4π to at most 4π+ε; ∫∫|χ̂₊|²dμdv ≤ ε; K > 0 and θ₋ < 0 on each S_v; and for v → ∞ there are curves on S_v that bisect the area up to ε and have length → 0, while the diameter → ∞.*
> *For each such data ∫sup|χ̂₊|dv = ∞.*

*Proof.*
1. On 𝒩 the conformal class ĝ_v and κ are free. With a fixed reference area form, g = e^{2ω}ĝ_v, the remaining constraint is the equation of Raychaudhuri: ω′ = θ₊/2, θ₊′ = κθ₊ − ½θ₊² − |χ̂₊|². Here |χ̂₊|² = ¼|∂_vĝ|²_ĝ does not depend on ω. So this is one ordinary differential equation on each generator.
2. If |χ̂₊| is small there is a bounded solution, obtained from θ₊(T) = 0, T → ∞. It satisfies 0 ≤ θ₊ ≤ 4sup|χ̂₊|². Differentiation along x gives linear equations with the same damping (backward in v). So all derivatives are bounded by those of |χ̂₊|² and κ.
3. *Path, in steps.* θ₊ depends on the future of 𝒩, so the order of the choices is important. In step j (length ~1/h_j) the metric moves from near c_j g_j to near c_j g_{j+1}, with a time function that is constant near the ends. At the start v_j of step j, only steps < j are known. Compute approximate ω̃, X̃ from them with the truncated condition θ₊(v_j) = 0. By the damping, the true ω, X at v_j differ from ω̃, X̃ by O(h_j²C_j) in C^k, where C_j depends only on steps < j and on the family g_a, a ≤ j+1. Use the area coordinate of the metric e^{2ω̃}ĝ at v_j, and in it interpolate the functions F linearly from their value at v_j to F_{j+1}. The metrics stay smooth at the poles. In step j itself ω changes by O(h_jC_j), since ∫|χ̂₊|²dv = O(h_jC_j). The next step removes this error, up to O(h_{j+1}²C_{j+1}). So errors do not add up. Now choose h_j small after C_j is known. All metrics of step j are then as close as we want to c_j g_a, j ≤ a ≤ j+1. So K > 0, the waist → 0, and the sums of area increase and flux are ≤ ε.
4. *κ.* In step j put κ = 1+P, dP = ½div ∂_vg, computed with the known ω̃ at v_j in place of ω (exact, since it has the form b(x)dx). Add in a time interval of length 1 before the motion an exact term whose integral is −X̃(v_j). By (2.5), with the terms in θ₊ for a null tube, X is then O(h_jC_j) during step j: the remaining source is O(h_j²C_j) on a length ~1/h_j. Choose h_j so that |X|² + |div X| < ½min K in step j.
5. (2.4) with f = 0, and a term −θ₊η, has positive source 2(K−|X|²−div X). So η > 0 if η(0) > 0.
6. Last statement: |∂_vĝ| = 2|χ̂₊|, so lengths change at most by the factor exp(√2∫sup|χ̂₊|). ∎

*Remark.* The transversal data on an ingoing cone through S₀ are free, so the data can be completed. By Rendall and Luk (1107.0898, abstract) a smooth vacuum development exists near each finite part of 𝒩.

### 5.3 The tube
> **Proposition 4 [OUTLINED].** *The speeds h_j can be chosen so that the development of the data of Theorem 3, on the inner side of 𝒩, contains a smooth marginally outer trapped tube H = ∪S′_v, v ≥ 0. It is spacelike where χ₊ ≢ 0, its sections are strictly stable with θ₋ < 0, their area is ≤ 4π+2ε, the shear flux is finite, and the waist between two halves tends to 0. So ∫(c+q)dt = ∞ on H.*

*Outline.*
1. *Each g_a is the horizon of a static vacuum solution near the horizon.* F_a = (1−x²)e^{−2u}, u = ½log(1+a(1−x²)), with u = 0 at both poles. This is the form of the horizon metric of a distorted Schwarzschild black hole (Geroch–Hartle; 0705.1570, formulas read). u is real-analytic on [−1,1], so it is the axis value of a harmonic function near the horizon rod. This gives a static vacuum solution on both sides of a regular horizon with constant κ. Its size depends only on a.
2. The data of step j are O(h_j)-close to those of a slowly changing member of this family.
3. *Uniform size of the existence region.* Consider the region between 𝒩 and a spacelike surface at a fixed small depth δ_j inside. There the redshift is favorable: transversal derivatives satisfy damped equations, as in the redshift region of Dafermos–Luk (1710.01722). So for each step the development should contain a layer of depth δ_j that does not depend on the length ~1/h_j of the step.
4. In the layer solve θ₊ = 0 near S_v. The displacement solves L₋ψ = θ₊ to first order. In the polarized class X is exact, X = dP′, and L₋(e^{P′}φ) = e^{P′}(−Δφ+Kφ) (direct computation). So L₋ is invertible with principal eigenvalue ≥ min K > 0. The displacement is O(h_j²C_j) ≪ δ_j. The implicit function theorem gives H, and (2.3) gives f > 0.
5. ∫(c+q) = ∞ then follows from Theorem 1. ∎(outline)

**Missing for a proof:** step 3, a uniform nonlinear estimate in the one-sided layer around a slowly changing distorted static solution. I did not write it.

### 5.4 What the scenario shows and does not show
- It shows (at the level of 5.3) that these facts together do **not** imply (5.1): vacuum, smoothness, strict stability, θ₋ < 0, bounded area, finite shear flux, speed tending to 0. So the balance laws, the equation for the speed, and Theorem B cannot close the item.
- It is **not** a counterexample to (5.1) as stated, since (5.1) concerns developments of asymptotically flat data. The static members need a tidal field from outside (they are not asymptotically flat in vacuum). An isolated black hole would radiate this deformation away. No extension of 𝒩 or H to an asymptotically flat exterior is known. **OPEN.**
- It is not shown to be visible, and not shown to occur in finite outside time. With surface gravity ~1/ℓ, infinite redshift-normalized time in finite outside time t needs ∫dt/ℓ = ∞, for example ℓ ≤ C(t_c−t) (HEURISTIC).
- The curvature is unbounded: sup K ≥ 1+4a. So the end of the tube is singular and not only thin.

### 5.5 The slicing, and the time of the pinch
A given spacetime can have many tubes, one for each slicing. Hypothesis needed: a foliation whose outermost horizons form H, and data smooth on [0,t_c). PUBLISHED (Andersson–Mars–Metzger–Simon, 0811.4721, Theorem 5.4, read): if the data are smooth on the *closed* slab up to T and the area is bounded, the stable sections converge smoothly to a stable section at T. **So a pinch cannot occur at a regular time, for each slicing.** A pinch time is a singular time or a time that the slicing does not reach. Maximal slicing gives no further control of c and q.

## 6. The cases not covered

### 6.1 A part whose area tends to 0
1. *Lower bound relative to curvature* [PROVED, one line]. On a horizon sphere 4π = ∫K, and K ≤ C(|Rm| + |χ₊||χ₋|). So area ≥ 4π/(C·sup(|Rm| + |χ₊||χ₋|)). There is no absolute bound: small components exist, for example round horizons of small mass. Stability has no scale.
2. *A smooth family of spheres cannot shed a part.* The topology is constant. By 5.5 a separation needs a singular time. (The outermost horizon can *jump*, see 6.2.)
3. *Theorem 1 also covers unequal parts:* ℓ ≥ m₁/(√32ρ), with m₁ ≤ the area of the smaller part. If ρ is bounded and the part has area r², then ℓ ≥ const·r². This permits ℓ/r → 0. So bounded ρ is not sufficient for small parts.
4. *Two cases after rescaling to r = 1.*
 (i) ℓ/r → 0: this is again a thin waist between parts of area ≥ 1, and one needs a bound for ρ/r. It is the scale-invariant form of the same estimate.
 (ii) ℓ/r ≥ const: at the scale of the part there is no neck. The singularity is a scale-invariant concentration.
5. *Does (ii) reduce to the vertex case?* **Not to the vertex case with regular center.** The limit set contains a horizon at each scale, so the past cone of the singular point need not have a regular center. It belongs to the statement (S₂) of WHY_FOUR 6.1. If the visible past set does not meet a neighborhood of the horizon, it is in statements (C) and (S). Both are OPEN.

### 6.2 Accumulating jumps
- PUBLISHED (0811.4721, Theorem 6.5, read). Let the data be smooth on the closed slab [0,T], and let each component of the sections and of their one-sided limits be strictly stable or satisfy |χ₊|² + Ric(l,l) ≢ 0. Then there are finitely many jump times, and the tube is smooth between them. Without this assumption: at most countably many (Remark 6.2 there). Jumps go outward.
- So jumps can accumulate **only at the singular time t_c**. This answers the question left open in NECK 5.4, item 1.
- Needed at t_c: a bound for the number of jumps, or a version of (3.1) across a jump. At a jump the new section encloses the old one, but ρ of the new section has no bound by ρ of the old one. By Theorem A the new section has no thin waist *between fat parts unless it is long*. A bound of its diameter is false in general (NECK.md, Theorem 1). OPEN.
- One bound holds: if the area increases by at least δ at each jump, the number of jumps is ≤ A\*/δ. A lower bound δ is not known. The published bound for the enclosed volume depends on curvature.

## 7. Numerical mergers
Pook-Kolb, Hennigar, Booth, 2104.10265 (PRL; read in part), and part II with full detail, 2104.11344 (sections on the tubes, read in part). Head-on collision of two nonspinning holes, Brill–Lindquist data.
- The outer common horizon and the two original horizons S₁, S₂ are strictly stable. "All other MOTSs located have at least one negative eigenvalue."
- S₁ and S₂ do not pinch. After they penetrate each other they are "individually annihilated by unstable MOTSs". The principal eigenvalue vanishes there. (For S₁ the end of the annihilation was not fully resolved, as the authors say.)
- The inner common horizon forms a cusp when S₁ and S₂ touch, then has self-intersections. At the cusp the two portions "are individually each a smooth MOTS". This is a pinch of a tube at a regular time, but of an **unstable** tube.

**Comparison.** Theorem 1 and 0811.4721, Theorem 5.4 use stability. So there is no contradiction. The cusp shows that stability is necessary: an unstable tube between two parts of fixed area pinches in finite time in vacuum with smooth data (NUMERICAL evidence). An annihilation is a section with principal eigenvalue 0 and bounded geometry; there f → ∞ like an integrable square root (2609.11819, abstract), and ρ stays bounded.
I did not evaluate (3.1) on merger data.

## 8. The remaining statement, in its exact form

> **(8.1) [OPEN].** *Let Σ_t, t < t_c, be the outermost horizons in a vacuum development of generic asymptotically flat data, and t_c the first singular time. On the last smooth tube, normalized by α = 1: ∫ sup|χ₊| dt < ∞ and ∫ sup(f|χ̂₋|) dt < ∞.*

(8.1) implies that ρ is bounded directly: |λ′| ≤ √2·sup|χ₊|·λ + sup(f|χ̂₋|)·λ/√2. It is invariant under change of slicing for a fixed tube. The known laws give the L² analog of the first integral. Theorem 2 shows that the L² bound is sufficient when the normalized time is finite. So the open class is: **infinite normalized time, with shear in L² and not in L¹.** This is a decay statement for the exterior. It is of the same type as the settling statement (final state) in ESTABLISHED 6.3, but near a singular time.

**Theorem (deliverable) [PROVED].** *Hypotheses:* (H1) 3+1 vacuum; (H2) H = ∪S_t, t ∈ [t₀,t_c), a smooth tube of stable marginally outer trapped spheres, spacelike, θ₋ ≤ 0; (H3) either (8.1), or (a)–(e) of Theorem 2, or in axisymmetry (a)–(d) with K ≥ 0. *Conclusion:* no closed curve on S_t (a circle of symmetry in the third case) that separates two parts, each of which carries initial area ≥ A₁ > 0, has length tending to 0.
Axisymmetry with J ≠ 0 and bounded area needs no (H3) (NECK 4.4.7).

| item | answer |
|---|---|
| pinch of a stable tube between parts of fixed area, 3+1 vacuum | **does not close** |
| the same, finite normalized time, bounds (b)–(e) | **closes** (Theorem 2) |
| the same, axisymmetric, J ≠ 0, bounded area | closes (published input) |

**What remains for "visible singularities formed by a horizon neck":**
1. (8.1) in the class of infinite normalized time.
2. Parts whose area tends to 0 (6.1): the scale-invariant form of item 1, and case (ii), which is part of (S₂), (C), (S).
3. Jumps that accumulate at the singular time (6.2).
4. Existence of a slicing by smooth data up to the singular time whose outermost horizons follow the neck; bounded area of the outermost horizon (NECK 2 (b): not a theorem for general data).
5. Necks of the event horizon without a tube in them (NECK 6.4 (ii)).
6. To make the negative result a theorem: step 3 of Proposition 4. To make it a statement on censorship: an asymptotically flat exterior for the scenario, or a proof that there is none.

**First step to try.** Item 6, second part. Linearize at Schwarzschild: horizon shear of a solution with finite energy decays fast enough to be L¹ in v. The question is whether an estimate of this type holds near a long thin horizon with a constant independent of its length. A dependence like ρ would already permit the scenario.

## 9. Prior work and search record
- *Read (statements):* 0811.4721 (Theorems 5.4, 6.3–6.5, Remark 6.2), 0708.4252 (Theorems 1.1–1.3, 6.3, 6.5, Corollary 6.6), 2104.10265 and 2104.11344 (parts), 0705.1570 (parts).
- *Abstract only:* 0704.2889, 1903.05626, 1907.00683, gr-qc/0308033, gr-qc/0503109, gr-qc/0610032 (slowly evolving horizons: the regime of Section 5), gr-qc/0512091 (construction of spherically symmetric dynamical horizons from the constraints), 1107.0898, 1710.01722, 2609.11819.
- *Not opened:* Hayward; Geroch–Hartle; Rendall.
- *Channels:* web (5 searches); arXiv API (5 text queries and identifiers); GitHub (2 queries: one unrelated repository). Zenodo: one query with 0 records; the other queries were refused by the site (error 403), and I did not repeat them. Hexagon and Physics Commons: inside one web search only, no result; the direct Hexagon query returned nothing usable.
- *Not found:* a theorem on pinch-off of stable horizons in 3+1, (3.1), or the scenario of Section 5. The search is short. **No claim of novelty.**

## 10. Points for a second reader
1. Theorem 1, step 1: the weighted eigenfunction and p ≤ 1 (needs θ₋ ≤ 0).
2. (2.4) without symmetry: sign of div X.
3. Theorem 3, step 3 (order of choices; truncated θ₊ used to define the next step) and step 4 (X small relative to min K, which tends to 0).
4. Proposition 4, step 3. This is the only step that decides whether the scenario is a theorem.
5. The use of S in Theorem 2: (a) and (b) must hold in the same normalization.

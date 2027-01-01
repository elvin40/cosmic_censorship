# Complex cones and a path in complex time around the zero of theta (2027-01-01)

> **Correction (2027-01-01).** The plateau sentence in 3.3 is withdrawn; it rested on a withdrawn proposition of `POSITIVE_SPLIT.md`. See `REVIEW_QUADRATIC_CONES.md`, Section 5.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, everything is reduced to one step: an invariant cone for the linearized half-period map through the passage of the zero of θ (the front). Real positivity fails there for structural reasons. This run tests complex cones and a path in complex time that goes around the zero.

**Result: the method fails, at a named step, for structural reasons.** No growing mode is proved.
1. **A complexified real cone gives nothing beyond the real cone** (Theorem 1, PROVED HERE). The half-period map T is real. It preserves the canonical complexification of a real cone K if and only if T or −T preserves K. By Cauchy's theorem a complex path gives the same T. So no path helps for a cone K that fails on the real path. The sign of the leading multiplier is absorbed, but the real criteria already contain this sign (σ_b).
2. **The value 34° in FAMILY_STRUCTURE 6.5 is REFUTED.** It is an error of the grid search: one grid step jumps over a pole at z = −√3. Between the grid points the angle reaches 180°.
3. **The obstruction is topological** (Theorem 3, PROVED HERE). For zero drift, let a path run over one half period inside the domain where the background is holomorphic. Then the diagonal of the kernel for p = ∂_xδh, times the direction of the path, does not stay in a sector of half-angle below 180°. The reason is the argument principle. The change of the argument is −2π on solutions 2 to 5, at each tested height up to 0.5 [NUMERICAL].
4. **A sector is not sufficient anyway** (Lemma 2, PROVED HERE). For an evolution, the complexified positive cone is preserved at each time only if the kernel times the direction of the path is real and nonnegative. The statement "a kernel in a sector of half-angle below 90° preserves the complexified positive cone" is false.
5. **The strip is narrow.** Its half-width in t is 0.21 for solution 1 and 0.12, 0.10, 0.095, 0.09 for solutions 2 to 5 at the worst tested x. At C it is 0.45, 0.55, 0.565, 0.57, 0.575. The last numbers approach (√3−1)π/4 = 0.57495, the exact value for the exact transition (Proposition 4).
6. **Inside the strip the full kernel gets worse with the height.** For the variables p and N the largest angle is 180° at every tested height. The budget of the non-positive part increases, for example from 113 to 376 for solution 5.
7. *Usable parts.* (a) Well-posedness along a complex path can be repaired by moving the x contour (Theorem 6). (b) The path independence of T holds numerically to 3·10⁻⁷. (c) One family of cones is not excluded: functions whose real part is ≥ 0 on a complex neighborhood of [0,1] (Section 2.4). A necessary condition for it holds for solutions 3 to 5, and its margin increases with the period. The full test is OPEN. This is a real cone, and the complex path is not needed for it.

**Implication:** the zero of θ cannot be avoided by complex time. The change of sign of the kernel is a winding number, and a deformation inside the domain of analyticity does not remove it. The missing step (G1) of FAMILY_STRUCTURE stays as it was.
**Verdict: bad for this route; neutral for WCC and SCC; good for the exact reasons, which close the route, and for one correction of an earlier number.**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `complex_cones/`. [FS] FAMILY_STRUCTURE, [SR] SPECTRAL_ROUTE, [PS] POSITIVE_SPLIT, [CE] CONE_FROM_EQUATION, [CT] CONE_THEOREM, [CC] CENTER_TOOLS, [MC] MODECOUNT, [D] DOMINATION.

**Notation** of [CT] and [CE]. T = half-period map modulo constants (and modulo the shift V where stated). H = half period. X = x/ρ_c, ρ_c = |u|/r_C. N = ∂_x(xm) = 2θτ−am, m = δlog(1+a). d_p = (1+a)θ²−a; three times this number is the diagonal of the kernel for p.

---

## 1. The cited theorems and their hypotheses

**Rugh**, arXiv:math/0610354v1 (opened; Sections 1 to 7 read; the published version was not opened). [CITED]
- *Definition 2.1:* a closed complex cone 𝒞 is closed, ℂ-invariant, and not {0}. It is proper if it contains no complex plane. *Definition 2.2:* the gauge d(x,y) is the hyperbolic distance of −1 and 1 in the component of the interior of {λ : (1+λ)x+(1−λ)y ∈ 𝒞} that contains both; otherwise ∞.
- *Theorem 3.7:* let 𝒞 be a proper closed complex cone of K-bounded sectional aperture, T^{n₀}-inner regular. If T maps 𝒞* = 𝒞∖{0} into 𝒞* with finite diameter, then T has a spectral gap: a simple eigenvalue of largest modulus, and the rest of the spectrum in a smaller disk. The eigenvalue is a nonzero complex number.
- *Remark 3.9:* T has a spectral gap **if and only if** it is a strict contraction of some regular complex cone.
- *Definition 5.1, Proposition 5.2:* K_ℂ = {u : Re⟨m,u⟩conj⟨l,u⟩ ≥ 0 for all m, l ∈ K′} = {λ(x+iy) : x±y ∈ K}. *Theorem 5.5:* K → K_ℂ is isometric. *Proposition 5.9:* for real cones K₁ ⊂ K the real diameter is finite if and only if the complex one is.
- *Theorem 6.3:* M is dominated by a real contraction P of K with constants γ < α ≤ β; if γ cosh(Δ_P/2) < α, then M contracts K_ℂ. *Theorem 7.1:* |Im A_{ij}Ā_{mn}| < c ≤ Re A_{ij}Ā_{mn} for all indices gives a spectral gap. *Theorem 7.2:* for a kernel e^{g} it needs θ = osc Im g < π/4 **and** tan θ < e^{−2Λ}, Λ = osc Re g.

**Dubois**, arXiv:0811.2930 (opened; Sections 1 to 4 read). [CITED]
- *Theorem 2.3:* δ(x,y) = log(sup|E|/inf|E|), E = {z : zx−y ∉ 𝒞}. If T maps 𝒞₁* into 𝒞₂* with δ-diameter Δ < ∞, then T contracts δ by tanh(Δ/4).
- *Proposition 3.3:* a complex matrix maps ℂⁿ₊∖{0} into the interior of ℂⁿ₊ if and only if Re(a_{kp}ā_{lq}+a_{kq}ā_{lp}) > |a_{kp}a_{lq}−a_{kq}a_{lp}| for all indices. *Theorem 3.6:* with the factor 1/θ on the right and |a_{kp}a_{lq}| ≤ σ²|a_{kq}a_{lp}|, Δ ≤ 8log[(1+θ)/(1−θ)]+2log σ.

| hypothesis | here |
|---|---|
| complex Banach space, bounded T | L² or sup\|τ\|, modulo constants and V: holds ([CT], [CC]) |
| closed, proper cone | holds for the complexifications of the cones of [CC] and for all cones below |
| bounded sectional aperture | from normality of the real cone (Rugh, Proposition 5.4, Remark 4.4): holds for the two-sided cones |
| inner regular | holds for the two-sided cones in the norm sup\|τ\|. Fails for {p ≥ 0} in L^p |
| T𝒞* ⊂ 𝒞*, finite diameter | **the open statement** |
| kernel bounded below and above, small oscillation of the argument | **fails**: angle 180°, and the kernel is zero for w > x (label of the center) |

**A sector alone is not enough [PROVED HERE].** Take A with a₁₁ = 1, a₂₂ = e^{iα}, a₁₂ = a₂₁ = ε. All entries lie in a sector. The condition of Dubois for k = p = 1, l = q = 2 reads cos α+ε² > |e^{iα}−ε²|. It fails for each α ∈ (0,π/2) if ε is small. The angle must be small *relative to the ratio of the moduli*. This is the second condition in Rugh's Theorem 7.2.

---

## 2. Task 1: the real path

### 2.1 Reduction to real cones
> **Theorem 1 [PROVED HERE].** *Let K be a closed convex cone in a real Banach space, K ∩ (−K) = {0}, K_ℂ its canonical complexification, and T a real bounded operator.*
> *(i) T maps K_ℂ* into K_ℂ* if and only if T or −T maps K* into K*.*
> *(ii) Then the two diameters are finite together, and the leading eigenvalue is real with the sign of (i).*
> *(iii) If T strictly contracts any regular complex cone 𝒞, then its leading eigenvalue is real and simple, and some real cone with interior is mapped into itself by T or −T with finite diameter.*
> *Proof.* (i) If σTK* ⊂ K*, use λ(x+iy), x±y ∈ K. An element x+iy with x = ±y is a complex multiple of x, so the image is not 0. Conversely let x ∈ K*. Tx is real and in K_ℂ*. So ⟨m,Tx⟩⟨l,Tx⟩ ≥ 0 for all m, l ∈ K′, and all ⟨m,Tx⟩ have one sign. So Tx ∈ K* or Tx ∈ −K*. These two sets are disjoint and relatively closed in the space without 0. K* is connected and T is continuous and does not vanish on K*. So one sign holds on all of K*. (ii) Rugh, Proposition 5.9, applied to σTK ⊂ K, and Birkhoff's theorem. (iii) By Theorem 3.7 the leading eigenvalue is simple and larger in modulus than the other spectrum. The spectrum of a real operator is symmetric under conjugation, so it is real, with a real eigenvector h and real functional β. With the adapted norm of Rugh, Remark 3.9, the real cone {‖u−β(u)h‖_θ ≤ sβ(u)} is mapped into itself by sign(λ)T. ∎

**Consequences.**
- **A complex path cannot help for a complexified cone.** If the evolution along a path equals T (Cauchy) and maps K_ℂ into itself, then ±T maps K into itself. This is a statement about the real path.
- For zero drift the negative multiplier is absorbed by K_ℂ. The criteria of [CT] and [CC] already use σ_bT. So nothing is gained.
- The one-sided cones {N̂ ≥ 0} and {p ≥ 0} are excluded for all solutions with negative multiplier ([CC] Proposition 3, [D] Proposition 1, [PS] Proposition 4). By (i) the same holds for their complexifications.

### 2.2 One-sided cones, modulo constants and V [NUMERICAL]
`realcone.py`. *Margin of the mode:* the largest min_x(e−cV)/w over c, relative to the size modulo V; w = 1 for p and X²/(1+X²) for N and m. A negative number at a phase excludes the cone at this phase. *Bumps:* 42 nonnegative data per phase, 8 phases; for N only the phases without a zero of θ in (0,1), so none for solution 1.

| solution | variable | margin of the mode at 8 phases | images: in the cone; in its negative; in neither |
|---|---|---|---|
| 1 | p | −0.95 to −0.40 | 0; 3; 333 |
| 1 | N | −0.27 to −0.06 | – |
| 1 | m | 0.00 to 0.17 | 159; 68; 109 |
| 2 | p | −0.68 to −0.20 | 0; 0; 336 |
| 2 | N | −0.46 to −0.06 | 0; 0; 126 |
| 2 | m | 0.07 to 0.45 | 228; 91; 17 |
| 3 | p | −0.84 to −0.06 | 1; 0; 335 |
| 3 | N | −0.68 to 0.17 | 39; 0; 129 |
| 3 | m | 0.08 to 0.74 | 226; 84; 26 |

- **None of the three one-sided cones is invariant.** For m the mode is in the cone at every phase, but the images of positive data have both signs. That is a direct violation of (i) for both signs.
- For solutions 4 and 5 I computed only the margins of the mode at shifts 0.5 to 1.1: up to 0.49 for N, 0.00 to 0.88 for m (`window2_*.log`). Here the exclusion is the cited proof.

### 2.3 Two-sided cones
By Theorem 1 the complexifications of the cones of [CC] are invariant exactly when the real cones are. I did not repeat those computations. For a real operator, the entries of the condition of Dubois are cross ratios in [e^{−Δ},e^{Δ}]. So for a cone with finitely many constraints Theorem 3.6 gives **Δ ≤ Δ_ℂ ≤ 9Δ** [PROVED HERE; θ = tanh(Δ/2), 2log σ = Δ, limit θ′ → θ].

| solution | cone (source) | invariant | real diameter Δ | complex diameter, range | contraction tanh(Δ/4) |
|---|---|---|---|---|---|
| 1 | K_ϖ, ϖ = 0.1 ([CC] 6) | yes, margin 4 % on grid B | not computed | – | – |
| 2 | K_ϖ, ϖ = 0.1 | yes | not computed | – | – |
| 3 | K̂ ([CC] 5) | yes | 0.149 | 0.149 to 1.34 | 0.037 |
| 4 | K̂ | yes | 0.088 | 0.088 to 0.79 | 0.022 |
| 5 | K̂ | yes | 0.073 | 0.073 to 0.66 | 0.018 |

Trend: decreasing with the period. The better contraction is the real one; the complex cone gives no new information.

### 2.4 Cones of holomorphic functions
Theorem 2 of [SR] permits other cones. Let w = arsinh X. Let Ω be the lens |arg((w+α)/(w(1)+α−w))| < δ around [0,1]. Put
> K_Ω = {u holomorphic on Ω, real on the real axis, Re u ≥ 0 on Ω}+ℝV, u = N(1+X²)/X² or m(1+X²)/X².

- *Properties.* K_Ω is a real convex cone. It contains no narrow perturbation in the interior: by Harnack's inequality sup u ≤ C inf u on compact subsets of Ω. So Proposition 3 of [CC] does not apply for α > 0. Its extreme rays, with ζ = log((w+α)/(w(1)+α−w)), are 1/cosh(π(ζ−s)/2δ), s real [standard Herglotz representation]. So one real parameter s is enough for a complete test.
- *Two necessary conditions.* (a) Images of the extreme rays are ≥ 0 on the real interval modulo V. This gives a smallest angle δ_need. (b) Ω contains no singularity of the background. This gives a largest angle δ_adm.

[NUMERICAL] (`window.py`, 24 values of s, α = 0.1):

| solution | phase (time after the minimum of ρ_c) | u from N: δ_need; margin; δ_adm | u from m: δ_need; margin; δ_adm |
|---|---|---|---|
| 1 | 8 phases | θ has a zero in (0,1): not defined | none up to 1.25; –; 0.35 to 0.83 |
| 2 | 0.7 | mode not in the cone | 0.85; 0.10; 0.76 (passes for α = 0.4: 0.60, 0.63) |
| 3 | 0.7; 0.9; 1.1 or 1.2 | 0.60, 0.60, 0.60; 0.11, 0.09, 0.11; 0.72, 0.68, 0.63 | 0.75, 0.75, 0.80; –; 0.72, 0.68, 0.63 |
| 4 | 0.7; 0.9; 1.1 | 0.45, 0.45, 0.45; 0.30, 0.40, 0.33; 0.70, 0.65, 0.62 | 0.70, 0.65, 0.70; –; 0.70, 0.65, 0.62 |
| 5 | 0.7; 0.9; 1.1 | 0.45, 0.40, 0.40; 0.44, 0.48, 0.39; 0.64, 0.61, 0.59 | 0.65, 0.65, 0.65; –; 0.64, 0.61, 0.59 |

- **Solution 1 is excluded in the range tested. For N and solutions 3 to 5 the window δ_need < δ_adm is open, and it becomes wider with the period.** The second grids of 3 and 4 give the same δ_need and margins to 0.05 and 0.01 in nearly all entries.
- **This is not invariance.** Invariance needs Re u ≥ 0 on the complex boundary of Ω. I tried to continue the images from the real interval (`lens.py`). The relative control error of the continuation is 3 to several hundred, so the test is without value. **OPEN.** A correct test must evolve on a complex contour (Theorem 6).
- *What a positive outcome would give:* one more real cone, given by a rule with two numbers (α,δ) and without a computed mode, tested on the whole flow of single solutions. Not a proof for a family.
- *A warning.* On the front alone the cone fails (Proposition 5). Invariance could come only from the whole half period.

---

## 3. Task 2: complex time

### 3.1 The domain of analyticity (2a) [NUMERICAL]
`strip.py`: decay of the Fourier coefficients of h(t,x)−h(t,0) in t, and poles of rational approximations. The two methods agree to about 15 % at most entries for x ≥ 0.25 min ρ_c.

| solution | x = ¼ρ | x = ρ | x = 4ρ | x = 0.1 | x = 0.3 | x = 0.6 | x = 1 |
|---|---|---|---|---|---|---|---|
| 1 | 0.235 | 0.236 | – | 0.210 | 0.215 | 0.449 | 0.448 |
| 2 | 0.243 | 0.124 | 0.492 | 0.121 | 0.347 | 0.545 | 0.547 |
| 3 | 0.233 | 0.103 | 0.222 | 0.181 | 0.325 | 0.565 | 0.565 |
| 4 | 0.224 | 0.095 | 0.162 | 0.191 | 0.332 | 0.567 | 0.568 |
| 5 | 0.222 | 0.093 | 0.131 | 0.196 | 0.331 | 0.577 | 0.575 |

(ρ = min ρ_c. Unit: t; H = 1.72, 3.85, 5.66, 7.51, 9.34. At x = 0, for ρ_ch_x: 0.40, 0.48, 0.48 for solutions 1 to 3; not resolved for 4 and 5.)
- *Nearest singularities.* Solution 1, x = 0.1: t = 1.352+0.206i (two grids: 1.352+0.205i, 1.351+0.206i); min ρ_c is at 1.415. Solutions 2 to 5, x = min ρ_c: 1.83+0.10i, 2.244+0.099i, 4.402+0.093i, 6.233+0.092i. They occur 0.44 to 0.46 before the time of min ρ_c, when the front enters the core.
- *In x at real time* (`xsing.py`): the nearest singularity moves continuously with t. The largest lens (α = 0.1) without singularity has the angle 0.34, 0.26, 0.24, 0.21, 0.20 at the worst phase for solutions 1 to 5. Solutions 1 and 2 agree on two grids. The coarse grids of 3 and 4 show additional isolated poles at single phases.
- *Reiterer and Trubowitz* (1203.3766, opened) prove for solution 1 analyticity for |Im τ| < 2log κ₁, κ₁ = 65/64, half echo = 2π in τ, times an ellipse with radii ½(5/4 ± 4/5) in ξ. That is |Im| < 0.0085 in units of −log(length), 25 times smaller than the numerical width. They write that singularities of the complex extension must be avoided. For solutions 2 to 5 no theorem exists.

> **Proposition 4 [PROVED HERE, for the exact transition of LADDER 4].** *On C, with y = 2q/√3 and z = tanh y, t = q−½log cosh y. The nearest singularity of t ↦ (a,θ) is the point z = √3, where 2m/r = 1 and dt/dq = 0. Its height is Im t = (√3−1)π/4 = 0.574951.*
> *Proof.* dt/dq = 1−z/√3. In 0 ≤ Im y < π/2, z is not real for Im y > 0, so dt/dq ≠ 0. On Im y = π/2, z = √3 at y = artanh(1/√3)+iπ/2. There cosh y = i·sinh(Re y), and Im t = √3π/4−π/4. The other points of this line with y > 0 have the same Im t, those with y < 0 have √3π/4+π/4, and between the real axis and this height the map q ↦ t is one to one. a = (1+z²)/(3−z²) is infinite at z = √3. ∎

So on C the limit of the strip is not a singular point of the spacetime. It is a sphere with 2m/r = 1 in the complex domain. The curvature singularity r = 0 is at Im q = √3π/4 = 1.36. Going past z = √3 inside the regular spacetime needs another time coordinate, and there the variables at fixed r have a pole.

### 3.2 The sector on the diagonal (2b)
**Correction to [FS] 6.5** (`exact.py`). d_p = (z⁴+2√3z³−8z²−6√3z−1)/((z+√3)³(z−√3)). *REFUTED:* "a path exists on which |arg d| ≤ 0.19π". I refined the same path between its grid points. The largest |arg d_p| is 0.9995π (grid 300) and 1.0000π (grid 1000), at z = −1.732+0.001i. The total change of the argument is −2.000π. A search that tests each step gives the value π for d_p and for d_N.

> **Theorem 3 [PROVED HERE].** *Let the background have zero drift, h_x(t₀,0) ≠ 0. Let G be a simply connected domain that contains a real half period [t₀,t₀+H], on which a_C and θ_C are holomorphic, and let γ be a simple C¹ path in G ∩ {Im t ≥ 0} from t₀ to t₀+H that starts and ends in the real direction and avoids the zeros of d_p(·,1). Then the numbers d_p(t,x)·t′ on γ, x ∈ (0,1], do not all lie in one sector |arg| ≤ α with α < π.*
> *Proof.* Near x = 0, θ = O(x) and a = θ²/3+…, so d_p = (2/3)θ²+… > 0 for small x at t₀. So the values at t₀ and x = 1 must be positive too, otherwise the angle is π at the start. Assume d_p(t₀,1) > 0. ⟨aθ⟩ = 0 at C and a ≢ 0, so θ_C has a zero, where d_p = −a_C < 0. So d_p(·,1) has real zeros with total multiplicity n ≥ 2 between t₀ and t₀+H. Let γ₀ be the real path with small upper half circles around these zeros. Along γ₀ the argument of d_p changes by −πn. By the argument principle it changes along γ by −πn−2πZ, Z ≥ 0 the number of zeros between γ₀ and γ; there are no poles in G. The argument of t′ changes by 0 for a simple path that is homotopic to γ₀ and has the same directions at the ends. So the continuous argument of d_pt′ starts at 0 and ends at ≤ −2π. It passes −π. ∎

- *a_C ≡ 0 is excluded:* then h is constant. For the lower half-plane take complex conjugates.
- *A change of phase does not help.* The substitution p → e^{iφ(t,x)}p multiplies k(x,w) by e^{i(φ(x)−φ(w))}. On the diagonal this factor is 1.
- *What would be needed:* poles of d_p between the path and the real axis, that is, a path outside the domain of analyticity in t.
- *Exact transition.* Any path in the strip 0 < Im y < π/2 has the change −2π. A path that encloses z = √3 only (change 0) must cross the segment (√3, 2.246) of the real z axis, where d_p < 0. A path that encloses poles on both sides of y = iπ/2 encloses r = 0, a branch point.
- *Other variables.* For N the diagonal at C is d_N = (1+a)(2θ²+κ²)−2a−1. It has two real sign changes for solutions 2 to 5 and the same winding. For u = p+λx^{−2}∫wp the diagonal can be made nonnegative on the real path ([PS] (4.1)). So Theorem 3 depends on the variable, and Theorem 1 does not.

**Check on the backgrounds [NUMERICAL]** (`winding.py`, two truncations; second grid for solution 2). Change of arg d_p; arg d_N over a half period, in units of π, at height Im t:

| solution | d_p at C, real time | 0.02 to 0.2 | 0.3 | 0.4 | 0.5 |
|---|---|---|---|---|---|
| 1 | in [−0.41,−0.06], no sign change | 0; 0 | −2; 0 | −2; 0 | −2; −2 |
| 2 | in [−0.53,0.74], 2 sign changes | −2; −2 | −2; −2 | −2; −2 | −2; −4 |
| 3 | in [−0.53,0.96], 2 | −2; −2 | −2; −2 | −2; −2 | −2; −4 |
| 4 | in [−0.53,0.995], 2 | −2; −2 | −2; −2 | −2; −2 | −2; −4 |
| 5 | in [−0.53,0.999], 2 | −2; −2 | −2; −2 | −2; −2 | −2; −4 |

For solution 1 the first case of the proof applies: d_p < 0 at C at every real time, and d_p > 0 near the center.

### 3.3 The full kernel (2b) [NUMERICAL]
`kernel.py`. For p (label of the center) the kernel is that of [CE] (1.1). For N (label of C) I derived, from (1.5) of [CT] and 𝒦θ = aθ−κ, 𝒦a = (1+a)(a−κ²),
> (3.1) 𝒦N = (2a−κ/θ)N+[(1+a)(2θ²−2a+κ²)+a(2a−κ/θ)]m+(2aκ−2θ)κ̂+(aP₂−2θTθ)k, with m = x^{−1}∫₀^xN dw, τ = (N+am)/(2θ).

*Checks:* on the plateau (3.1) has the diagonal 3 and a nonnegative kernel in the label of C. Against the full Jacobian the median relative difference is 4·10⁻³, 1.5·10⁻⁴, 4·10⁻⁶ (solutions 1 to 3); near zeros of θ up to 0.5.

b = ∫sup_x∫(|K|−Re K)dw dt over a half period at constant height η, x and w real:

| | η = 0 | 0.03 | 0.06 | 0.09 | 0.12 |
|---|---|---|---|---|---|
| p: solution 1 | 37.9 | 40.4 | 49.6 | 74.7 | 166 |
| loop ½·(solution 1) | 11.9 | 12.7 | 15.3 | 21.7 | 38.6 |
| loop, both labels below 1 ([CE]) | 192 | 206 | 253 | 342 | 520 |

| | η = 0 | 0.02 | 0.04 | 0.06 |
|---|---|---|---|---|
| p: solution 2 | 64.8 | 68.5 | 81.6 | 116 |
| 3 | 84.5 | 91.3 | 119 | 211 |
| 4 | 98.9 | 108 | 148 | 302 |
| 5 | 113 | 124 | 173 | 376 |
| N, weight X²/(1+X²): solution 5 | 1788 | 1760 | 1934 | 2968 |

- At η = 0, b/2 is the budget of [PS] (18.9, 32.5, 42.3, 49.5, 56.4). This agrees.
- **The share of phases at which the largest angle of the full kernel is below 90° is 0 for p and for N, at every tested height.** On an exact plateau k̃ = 8w/x−5 takes both signs, and the background does not depend on time. So no path changes this for p.
- For N a small height removes the pole at θ = 0 (solution 2: from 529 to 426). Further height does not help. The values at η = 0 are not converged.
- *Not done:* a minimization of b over paths of variable height. By Theorem 3 its angle on the diagonal is 180° in each case.

> **Lemma 2 [PROVED HERE].** *Let u_s = A(s)u with a continuous n×n matrix A, n ≥ 3. If the evolution over each short interval maps ℂⁿ₊ into itself, then all off-diagonal entries of A are real and ≥ 0. If in addition a_{jk}a_{kj} = 0 for a pair j ≠ k, then Im a_{jj} = Im a_{kk}.*
> *Proof.* Let u₃ = 1, u₁ = ±iδ, u₂ = 0, others 0. For s → 0, u₂(s) = s(a₂₃ ± iδa₂₁)+O(s²), u₁ → ±iδ, u₃ → 1. Membership gives |arg(a₂₃ ± iδa₂₁)| ≤ π/2 and an angle ≤ π/2 to ±i. Let δ → 0: arg a₂₃ ∈ [0,π] ∩ [−π,0] ∩ [−π/2,π/2], or a₂₃ = 0. For the second part take u_j = 1, u_k = ±i, others 0, and a_{kj} = 0, say. To first order in s the angle between the components is π/2 ± s(Im a_{kk}−Im a_{jj})+(term from a_{jk} ≥ 0, which is removed by replacing u_k by εu_k, ε → 0). Both signs give equality. ∎

*Check:* with entries in a sector of half-angle 10°, 34°, 60°, 19 %, 37 %, 43 % of the extreme data leave the cone after one step of 0.02 (`pathop.log`).
*Consequence for the integral operator [HEURISTIC transfer: replace unit vectors by narrow bumps].* On a complex piece of the path the zeroth-order factor (2aB/x−1)t′ has an imaginary part that depends on x. So the complexified positive cone is not preserved there for **any** background with a ≢ 0, K = 1/3 included. An evolution must therefore be treated as a whole, and there Theorem 1 applies.

> **Proposition 5 [PROVED HERE from MODECOUNT 7.1 and CONE_UNIFORM 2.3].** *Consider the exact transition between two plateaus, long before and after it. Elementary mass waves e^{pV+qU}, pq = ¾, V = 2log x, have N > 0 for p > 0. The transmitted mass wave is multiplied by −(2m₀−3)/(2m₀+3). It is positive for p ∈ (0.866, 3.232) and negative for other p > 0. So a cone of N-profiles that contains two such waves, one inside and one outside this interval, is not mapped into itself or its negative by the transition. Along a complex path the operator is the same.*
> *Proof.* In x = q+ξ, w = q−ξ the exponents are (2m₀/√3 ± (k−1))/2 with m₀² = ¾((k−1)²+2). m₀ < 3/2 means |k−1| < 1. At |k−1| = 1 the exponents are (√3±1)/2, and V = (1−1/√3)w before the transition. This gives p = (√3±1)/(2(1−1/√3)) = 3.232, 0.866. ∎

*For K_Ω:* e^{pV} is in the cone of positive real part of the strip |Im V| < s if ps ≤ π/2. So if the strip admits the exponent of the mode, it admits all smaller p > 0, also those below 0.866. The front alone violates every cone of this type.

### 3.4 Transport along a complex path (2c)
> **Theorem 6 [PROVED HERE, short proof].** *(i) With x real, the transport p_s = t′(s)(B−x)p_x with Im t′ ≠ 0 is not well posed on C[0,1] or C^k.*
> *(ii) On functions holomorphic in a neighborhood Ω of [0,1] it is bounded from Ω to a smaller domain. The loss is of the size |Im t|·sup|B−x|.*
> *(iii) Let u(s) be the path of the central time, starting and ending on the real axis. Label the ingoing rays by the time v at which they reach the center. Let Γ_s be the contour that follows the path from u(s) to its end and then the real axis up to C. Let the background be holomorphic near all points (u(s),v), v ∈ Γ_s, with B ≠ 0 and x ≠ 0 except at v = u(s). Then the linearized evolution on Γ_s has real characteristics and is well posed on continuous functions on Γ_s. At the end of the path it gives the same values as the real evolution, for data that are holomorphic between Γ_{s₀} and the real interval.*
> *Proof.* (i) With frozen coefficients e^{iηB∂_x} multiplies e^{ikx} by e^{−ηBk}, which is unbounded for k → ±∞ of one sign. (ii) Cauchy–Kovalevskaya in a scale of domains; the memory terms are integrals from 0 inside Ω. (iii) On a ray, dX/ds = −t′(B−X), so along fixed v the equation is an ordinary differential equation in s with a memory term ∫ along Γ_s from the point X = 0. The memory operators are bounded on continuous functions, and Picard's iteration converges. A ray leaves Γ_s when u(s) reaches its label. For holomorphic data the solution is holomorphic in (u,v) near the union of the contours; integrals along Γ_s and along deformed contours agree by Cauchy's theorem, and the solutions agree by uniqueness for analytic continuation in s. ∎

- *Function space:* C(Γ_s) in (iii); bounded holomorphic functions on Ω(t) of [SR] Theorem 2 in (ii). For the *next* period the contour must contain the copies of the path scaled toward C.
- *The condition is strong.* Near the center the contour has the direction of t′B(t,0). It must avoid the singularities in x of Section 3.1. I did not compute the largest admissible height for (iii).
- **Check of the path independence** (`pathop.py`, solution 1, one polynomial of degree 39 in x, t = s+iη sin²(πs/H)) [NUMERICAL]: for η = 0.02, 0.05, 0.08, 0.12 the leading multipliers are −100.1506, −2.8804, −0.9724, as on the real path. Images of polynomials agree to 5·10⁻⁸ to 3·10⁻⁷. The growth of high frequencies in (i) is not visible at this degree.

### 3.5 A conditional theorem (2d)
> **Theorem 7 [PROVED HERE as an implication; its hypotheses are not satisfied].** *Let the evolution along contours as in Theorem 6 (iii) have the kernel K(s;σ,σ′) with respect to a real parameter σ. Let e(s,σ) ≠ 0 be a solution, κ(s;σ,σ′) = K e(σ′)/e(σ), and b = ∫sup_σ∫(|κ|−Re κ)dσ′ds.*
> *(i) If |p−ce| ≤ ρ|ce| at the start, c ∈ ℂ, then |p−ce| ≤ ρe^{b}|ce| at the end.*
> *(ii) Let e be the leading mode, and let the remaining part of the period contract the oscillation of p/e by η in the sense of [PS] Theorem 3. If e^{b}[η+(1−η)ρ] < 1 for some ρ < 1, then T maps the complex cone 𝒞_ρ = {|p−ce| ≤ ρ|ce| for some c} strictly into itself. 𝒞_ρ is of the type of Rugh, Example 3.8, and Theorem 3.7 applies.*
> *Proof.* (i) q = p/e−c satisfies Dq = ∫κ(q(σ′)−q(σ))dσ′ along real characteristics. At a point where |q| is maximal, D|q| ≤ ∫(|κ|−Re κ)dσ′·sup|q|. Gronwall. (ii) is the computation in [PS] Theorem 3 (d), with a complex center and |·|. ∎

- On the real path b is twice the budget of [PS], and (i) is its Theorem 2 (ii).
- In a sector of half-angle α, |κ|−Re κ ≤ (1/cos α−1)Re κ. So an angle enters quadratically. This is the correct form of the gain that was hoped for. It needs κ in a sector, which Theorem 3 excludes on the diagonal: there κ = K for each e.
- *Hypotheses on the stored solutions:* width of the strip 0.09 to 0.21; sector angle 180° in place of < 90°; b ≥ 38 with e = 1 against an admissible size of about log coth(Δ/4) = 3.3 to 4.2 for Δ = 0.149 to 0.059. **They fail by a factor of about 9 or more.** The value of b with e = the mode on complex contours was not computed.

---

## 4. Controls

| control | outcome |
|---|---|
| **K = 1/3** | k ≥ 0 on the real path ([CE]). So {p ≥ 0} and its complexification are invariant, with b = 0. The leading direction is E_tr with rate 1. The cone works, and **the growth above rate 1 fails**, since E_tr is in the cone. The complex path is not needed, and on a complex path Lemma 2 fails already |
| **loop ½·(solution 1)** | d_p < 0 at C at all times, no winding up to height 0.12. The sector fails at the start of the path. The leading multiplier is real and simple with rate −0.62 ([D] 2.4). So by Rugh's Remark 3.9 a narrow complex cone exists, and the growth is below 1 |
| **loop3 of [D] (label of C), loop of [CE] with both labels below 1** | the leading multipliers are a complex pair (0.739 in [D]; both labels in [CE]). A real operator with such a pair has no spectral gap. **So no regular complex cone is strictly contracted, by Theorem 1 (iii)** [PROVED from the numerical spectrum]. *Named step:* existence of the cone |
| **28 finite-dimensional systems** | no radial variable, so the kernel, the strip, and Theorem 3 are not defined. Theorem 1 applies to their real maps. All rates are ≤ 0.037 ([CC] 7), so growth fails for each cone |

**What distinguishes the true solutions?** Not the kernel in complex time: its angle is 180° in all cases with a passage, true or not. The difference is a real, simple leading multiplier with rate above 1. The complex method takes this from the spectrum and does not explain it.
[FS] Theorem B needs growth only up to e^{o(H)}, but only after a cone is invariant. This run supplies no cone.

---

## 5. Task 4: compatibility with the criteria

> **Conditional theorem [PROVED HERE from Theorem 1 and cited criteria; hypotheses OPEN].** *Let Z be an echoing solution with (B1) of [CT], and let T, modulo constants and V, map a regular complex cone 𝒞 strictly into itself with finite diameter Δ.*
> *(i) The leading multiplier z₁ is real and simple modulo V. All other spectrum lies in |z| ≤ η|z₁|, η < 1 depending on Δ (η = tanh(Δ/4) in the metric of Dubois).*
> *(ii) On the periodic orbit this is (H1) of [D] with uniform margin, for narrow real cones around the mode, in a norm on which T is bounded and the mode is defined.*
> *(iii) The rate is above 1 if and only if E_tr is not in the leading line. It is enough that E_tr(z) ∉ 𝒞 at one phase, with V **not** removed from the space (label of the center).*
> *Proof.* (i) Theorem 1 (iii), Rugh Theorem 3.7, Dubois Theorem 2.3. (ii) Transport the adapted cone along one period; the orbit is compact. (iii) E_tr has the multiplier s·e^H. If |z₁| = e^H, simplicity gives that E_tr spans the leading line, which lies in 𝒞. If E_tr is not in this line, then e^H ≤ η|z₁|. ∎

- *Real leading direction:* yes, automatically. The sign is not decided by the cone.
- *Quotient by V.* In the quotient V, and with it E_tr, is 0. So exclusion of E_tr must be tested before the quotient, or growth must be known separately, as in [CC].
- *Long periods.* Replace (G1) of [FS] Theorem B by "T_n contracts a regular complex cone 𝒞_n". By Theorem 1 this is (G1) for a real cone. The growth of one element, (G2), (G3), must still be shown. So for complexified cones the hypothesis is **not weaker**.

---

## 6. Conclusion

**Fails at a named step.** First failing line, in the order of the task:
1. *Real path:* "T maps the complexified positive cone into itself". Fails for p, N, m. By Theorem 1 this is the known failure of the real cones.
2. *Complex path:* "the diagonal of the kernel stays in a sector of half-angle below 90°". Excluded for every zero-drift background inside its domain of analyticity (Theorem 3).
3. *Implication:* "a sector gives invariance". False (Lemma 2, and the 2×2 example).

| item | status |
|---|---|
| complexified real cones on any path | **REFUTED** as an improvement (Theorem 1) |
| angle 34° on the exact transition | **REFUTED** (grid artifact) |
| sector for the kernel of p inside the strip | **REFUTED** for zero drift (Theorem 3) |
| sector for N | NUMERICAL, solutions 2 to 5: the same winding |
| other complex cones that are not complexifications | reduce to real cones by Theorem 1 (iii). Only the way of proof could differ |
| holomorphic cones K_Ω in N | OPEN; a necessary condition holds for solutions 3 to 5 |

**Next step, if this line is continued:** evolve the linearized equation on the contours of Theorem 6 (iii) and test K_Ω with α = 0.1, δ = 0.60 (one choice for solutions 3 to 5; δ_adm = 0.68, 0.65, 0.61 at shift 0.9). If it fails there, no cone of this run is left.

---

## 7. Weak points and search record

1. No second reader. Check first: Theorem 3 (the turning of t′, and the multiplicities), Theorem 6 (iii), and the diameter bound 9Δ, which I state for finitely many constraints only.
2. Theorem 3 concerns the variable p and the domain where a_C and θ_C are holomorphic. A path past the point 2m/r = 1 in another time coordinate is excluded only for the exact transition and only for d_p.
3. The continuation in t uses Fourier coefficients down to about 10⁻¹⁰. Heights close to the width of the strip are affected by noise. The values of b at the largest heights are uncertain; the coarse state s3A overflows at η = 0.04. The kernels were computed at 160 times on one grid (two for solution 1).
4. The widths of the strip come from fits of the decay. Rational approximations also produce spurious poles; I list only poles that agree with the decay.
5. Section 2.2 uses 42 bumps per phase, and Section 2.4 uses 24 values of s. The necessary condition can fail for a value of s between them. δ_need has the step 0.05. On the second grids of solutions 3 and 4 δ_adm is smaller at some phases, because of isolated poles that the finer grids do not show.
6. The family K_Ω with (α,δ) was chosen in this run after a look at the same solutions.
7. Drift solutions were not run. Theorem 1 holds for them. For Theorem 3 a sign change of d_p at C is needed as a hypothesis.
8. The complex diameters in 2.3 are bounds, not computed values. For solutions 1 and 2 the real diameters are not in [CC], and I did not compute them.
9. During the run a first version of `realcone.py` used 2ρ_c in place of ρ_c. All tables use the corrected version.

**Prior work** (2027-01-01).

| source | opened | comparison |
|---|---|---|
| Rugh, math/0610354 | yes, arXiv version | Section 1. Remark 5.10 there says that the complex cone contains the real contraction as a special case. The converse for real operators (Theorem 1 (i)) I did not find stated |
| Dubois, 0811.2930 | yes | Section 1 |
| Dubois and Rugh, 1011.5171 | first part and statements of theorems | complexified real cones, operators on Banach spaces, variational formula for the leading eigenvalue. Not needed here |
| Reiterer and Trubowitz, 1203.3766 | abstract, introduction, Sections 3, 5 in part | Section 3.1. Existence and analyticity of solution 1 near the past cone; "We do not study perturbations" |
| Jézéquel and Wang, 2503.22274 | abstract and contents | complex deformation of the interval for the Rayleigh equation, analytic shear profile. This is the closest text to Theorem 6: there the space variable is deformed for a stationary problem, here the path in time forces the deformation |

- *Searches:* three web searches (complex cones with periodic evolution or self-similar solutions; analyticity of the critical solution in complex time; complex deformation for transport with a nonlocal term). arXiv interface: "complex cones" with "gauge" (only the two papers above are relevant), Choptuik with "analytic" (8 titles; gr-qc/9601009 and 2601.14358 not opened), "complex time" with "self-similar" (1 unrelated hit); two further queries returned nothing. INSPIRE, one query (3 hits, all on a complex scalar field). Zenodo, one (no relevant hit seen). GitHub, one (none).
- I found no use of complex cones or of paths in complex time for the stability of self-similar or periodic solutions, and no numerical width of the strip for solutions of this type. The search is short. **No novelty is claimed.** The argument principle and the reduction of real operators are elementary.
- *Not opened:* the published version of Rugh's paper; Birkhoff 1957; Bandtlow and Jenkinson (quoted in [SR]).
- No copy of a paper is stored.

## 8. Files (`complex_cones/`; run inside with `../.venv/bin/python`)
`bg.py` (backgrounds with complex time, read-only), `strip.py`, `xsing.py` (singularities), `exact.py` (exact transition, correction of [FS] 6.5), `winding.py`, `kernel.py` (Sections 3.2, 3.3), `pathop.py` (path independence, Lemma 2; needs `PYTHONPATH=../domination`), `realcone.py` (2.2), `halfplane.py`, `window.py` (2.4), `lens.py` (failed continuation test; its values must not be used). `state.py` is a copy from `positive_split/`. `logs/`: same names. The scripts write a cache to `data/`, which was removed; create this folder before a new run.

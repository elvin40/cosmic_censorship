# Target curvature as the homotopy between the sigma model, the scalar field, and vacuum (2026-12-30)

One author (AI), one session, no second reader. Scripts, logs, data: `target/`.
Labels: **PROVED** (argument here, not refereed); **OUTLINED**; **SYMBOLIC** (exact computation); **NUMERICAL** (double precision, no error bounds); **CITED** (statement read, not checked); **CONJECTURE**; **OPEN**; **REFUTED**.
[SN] = STABLE_NAKED.md, [BC] = BOTH_CONES.md, [VV] = VACUUM_VERTEX.md, [P] = PARITY.md.
C = past cone, N = number of growing modes without the time shift. Rates are per unit of −log(−t), so the time shift has rate 1.
**Normalization.** Ric(g) = 2 G(dΦ,dΦ), G = target metric, **k = curvature of G**. With this normalization k is a number without units, and it is the only parameter.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **Vacuum is a point on the curvature axis.** Vacuum in 4+n dimensions on a flat torus Tⁿ, with block-diagonal metric and torus determinant 1, is *exactly* 3+1 gravity with a wave map into SL(n,ℝ)/SO(n). All sectional curvatures of G lie in [−4, 0]. For 5+1 on T²: hyperbolic plane, k = −4 | SYMBOLIC (n = 2); standard reduction in general |
| 1.2 | λ < 0 in [SN] (3.1) is **not** negative curvature. It makes the target indefinite. The correct continuation is sin F → F → sinh F | PROVED (3.1) |
| 1.3 | **Theorem A.** For k ≤ 0 the hedgehog family has no nontrivial self-similar solution with regular center that is regular at C, for any coupling. For 0 < k ≤ 2 there is also none. The published solutions exist exactly for k > 2 | PROVED (3.2); existence CITED |
| 1.4 | **Theorem B.** No symmetry of the map assumed. If the target has nonpositive curvature and is simply connected and complete, the homothety K is null on C and timelike inside, and the map is **invariant** under K, then the map is constant and spacetime is flat inside C | PROVED (4.2) |
| 1.5 | **"Nonpositive curvature ⇒ no smooth naked self-similar solution" is false** if the map may be invariant up to an isometry of the target. The axion–dilaton critical solution (Eardley–Hirschmann–Horne 1995) has k = −4, a smooth past cone, and a regular future cone | REFUTED (CITED, numerical; reproduced here) |
| 1.6 | **The same solution lifts to 5+1 vacuum.** So 5+1 vacuum on T² has a smooth, exactly self-similar, visible singularity | SYMBOLIC lift of a NUMERICAL solution |
| 1.7 | That solution has **N = 1**. Along its curvature family, N = 1 for −46 ≤ k ≤ −0.6, N = 3 near k = 0, and N = 5, then 7, for k between 1.6 and 3.6. N = 0 does not occur | NUMERICAL, two grids each; agrees with Hirschmann–Eardley |
| 1.8 | **Conjecture T.** Nonpositive target curvature in 3+1 ⇒ each smooth naked self-similar or echoing solution has N ≥ 1 | CONJECTURE; includes the open scalar case k = 0 |
| 1.9 | Conjecture T needs a dimension hypothesis or a symmetric target: in 1+9 flat dimensions a negatively curved target has a **stable** self-similar blowup (Donninger–Glogić) | CITED |

1.10 **Plain meaning.** There is a path between the models: the curvature of the space in which the field takes values. Positive curvature gives the model with the stable visible singularity. Zero gives the scalar field. Negative curvature gives pure gravity with extra flat dimensions. The stable visible singularity disappears before the curvature reaches zero, and we proved that it has no counterpart at zero or negative curvature. But negative curvature does not remove all visible singularities: a rotating type survives. It needs fine tuning at each curvature that we tested.

 **Implication:** the known stable counterexample cannot be carried to these forms of vacuum. The hoped-for rule "negative curvature, so no visible singularity" is wrong; only the version with "stable" can be correct. **Verdict: good for generic censorship, bad for a proof that ignores stability.**

## 2. Dictionary

2.1 **Torus reductions** (`lift.py`, `lift.log`). ĝ = g₄ + M_ab(x)dyᵃdyᵇ, det M = 1. Then R̂ic = 0 is equivalent to
 Ric(g₄) = ¼ tr(M⁻¹dM M⁻¹dM) = 2G, ∇·(M⁻¹∇M) = 0.
- A block-diagonal metric is consistent, because the Maxwell fields have no source if they are zero. det M = 1 is consistent, because log det M then solves a free wave equation. Without these two restrictions there are n Maxwell fields and one free scalar field.
- *Curvature.* On symmetric trace-free matrices Y, G = ½tr Y² and the sectional curvature is −½·tr([Y₁,Y₂]ᵀ[Y₁,Y₂]) for orthonormal Y₁, Y₂. The inequality ‖[A,B]‖² ≤ 2‖A‖²‖B‖² gives [−4, 0].

| vacuum dimension | extra symmetry | 3+1 system | k | level |
|---|---|---|---|---|
| 4+1 | one Killing field, orthogonal to hypersurfaces | massless scalar field | 0 | SYMBOLIC |
| 4+1 | one Killing field with twist | Maxwell–dilaton. **Not** a wave map in 3+1 | – | standard |
| **5+1** | T², block-diagonal, det M = 1 | **wave map into H²** (= axion–dilaton) | **−4** | SYMBOLIC |
| 6+1 | T³, M = e^{−ψ}1 + (e^{2ψ}−e^{−ψ})n⊗n, n = x/r | hedgehog map with G = dF² + sinh²(√3F)dΩ², angular number ℓ = 2 | in [−4,0] | SYMBOLIC |
| 7+1 | T⁴, M = real form of a Hermitian 2×2 matrix | hedgehog map into H³, G = ½(dF² + sinh²F dΩ²), ℓ = 1 | −2 | SYMBOLIC |
| 3+n, n ≥ 3 | irreducible SL(2) in SL(n) | wave map into H² | −8/T, T = n(n²−1)/3: −1, −2/5, −1/5 for n = 3, 4, 5 | SYMBOLIC |
| 3+1 | one spacelike Killing field | *2+1* gravity with a map into H² | negative | CITED (standard) |
| – | Einstein–SU(2) sigma model, coupling α | G = α(dF² + sin²F dΩ²) | **+1/α** | definition |

(The spacetime dimension in the row "3+n" is 4+n in total, that is, 3+n space dimensions and one time.)

2.2 **The scalar field as 4+1 vacuum [SYMBOLIC, for arbitrary spherically symmetric g₄].**
 ĝ = e^{2φ/√3}g₄ + e^{−4φ/√3}dy², R̂ic_μν = Ric_μν − 2∂_μφ∂_νφ − g_μν□φ/√3, R̂ic_yy = (2/√3)e^{−6φ/√3}□φ.
So Ric = 2dφdφ gives a vacuum metric.

2.3 **The lifted Choptuik solution.** φ is periodic in log-scale, so it is bounded, and the lift is as smooth as φ. It is an exact echoing solution under (t,r,y) → e^{−P}(t,r,y).
- *Singular set:* the line {O} × ℝ_y (a circle after identification), at the single time t = 0, with S² sections around it. The past of the *line* has the smooth boundary C × ℝ. Its sections are S² × ℝ and not spheres. Each point of the line has its own discrete homothety and is a vertex, but it is not an isolated one.
- *Status.* It is a visible singularity of 4+1 vacuum, given the published 3+1 exterior. **It is a control, not a counterexample.** It shows that no theorem "smooth self-similar or echoing vacuum has no visible singularity" can hold in all dimensions. A proof in 3+1 must use dimension 4, a spherical cone, or stability. [VV] and [BC] assume 3+1 and spherical sections, so there is no contradiction.
- *More unstable in 4+1 [OUTLINED].* If E grows at rate ν in 3+1, there are linear solutions yʲE + (lower powers of y), with rate ν−j. The time shift times y has rate 0 and is a tilt of the line. For Choptuik ν ≈ 2.67, so j = 0, 1, 2 give at least 3 growing modes. For 1.6, ν = 3.786 and two coordinates y give at least 1+2+3+4 = 10.
- An isolated vertex exists in the simulations of Bizoń–Chmaj–Schmidt (4+1 vacuum, SU(2) symmetry), not by this lift.
- *Christodoulou's solutions, φ ~ kτ.* An–Zhang show that their 4+1 lifts have infinite curvature on C for 0 < k² < 1/3. The reason is limited regularity at C. This agrees with the project result that the smooth members are not naked.

2.4 **Known vacuum examples of another type.** An–Zhang (1509.07956) construct 5+1 vacuum naked singularities by a reduction on S². The curvature of S² gives a potential −e^{cφ}, so this is not a wave-map system and Section 4 says nothing about it. I found no stability analysis. **This is an untested place for a stable vacuum example.**

## 3. The hedgehog family

3.1 **Family.** G = α(dF² + w(F)²dΩ²), w odd, w > 0 and w′ > 0 for F > 0. Curvature: w = sinh F, F, sin F for −1/α, 0, 1/α. Equation: □F = 2ww′/r².
- For all three signs w²~F² at 0. So the angular term with ℓ = 1 stays at k = 0. **The limit k = 0 is three free scalar fields with angular number 1, not the spherical scalar field.**
- [SN] uses w² = λ sin²F. For λ < 0 the target metric is dF² − |λ|sin²F dΩ², which is indefinite. The center exponent ℓ(ℓ+1) = 2λ < 0 gives no solution that tends to 0 there. So this side is empty, for a trivial reason.
- *The path 0 < λ → 0 of [SN] changes the angular number, and the path k → 0 changes the curvature.* They are different paths, and both end before the zero value.
- *Spherical family.* A map that depends on (t,r) only and stays in one geodesic is a scalar field for every k. So Christodoulou's solutions and Choptuik's solution exist for **every** k, and they do not see k. Their stability can see it (4.5).

3.2 **Theorem A [PROVED].** *Let 0 < A up to C and let Φ = F_x be bounded up to C, with F(0) = 0, F_x → 0, A(0) = 1.*
*(i) If ww′ has the sign of F (all k ≤ 0; also the target of the 6+1 reduction), then F ≡ 0, for each α > 0.*
*(ii) If w = sin and k = 1/α ≤ 2, then F ≡ 0.*
*Proof.* In the variables of [SN] 3.2, with z as coordinate and q = 1+α(1−z²)Φ² ≥ 1,
 (3.1) (A q z² F_z)_z = 2ww′(F)/(q(1−z²)).
(i) Bounded Φ at z = 1 requires ww′(F_C) = 0, since otherwise F_z has a logarithm. So F_C = 0. Multiply (3.1) by F and integrate over (0,1). At z = 0, Aqz²F_zF → 0. At z = 1, zF_z = Φ/q is bounded and F = 0. So
 (3.2) ∫Aqz²F_z²dz + ∫2F ww′/(q(1−z²))dz = 0.
Both terms are nonnegative. (ii) If F is not trivial, F_C = π/2 mod π, and 1−2m/r = 1−2α on C ([SN] 3.3). It is positive only if k > 2. ∎
- **The sign of the curvature enters through one integral.** For the sphere, F_C = π/2 is allowed, and the second integral changes sign.
- Bizoń–Wasserman (gr-qc/0201046, Theorem 1) prove existence for each n and 0 ≤ α < ½. So in this family the exact range is k > 2.

3.3 **Computation** (`hedge.py`; shooting, tolerances 1e−9 and 1e−12) [NUMERICAL]. b = slope of F at C.

| k | α | n = 0: b, exterior | n = 1 | n = 2 |
|---|---|---|---|---|
| ∞ | 0 | 1.0000, naked | 0.3057, naked | 0.0932, naked |
| 33.3 | 0.03 | 1.0763, naked | 0.3401, naked | 0.1080, naked |
| 14.7 | 0.068 | 1.1881, naked | 0.3915, naked | 0.1309, naked |
| 10 | 0.1 | 1.2986, trapped | 0.4431, naked | 0.1548, naked |
| 5 | 0.2 | 1.795, trapped | 0.682, trapped | 0.275, naked |
| 3.33 | 0.3 | 2.787, trapped | 1.176, trapped | 0.550, trapped |
| 2.22 | 0.45 | 11.70, trapped | 5.730, trapped | 3.374, trapped |
| 2.04 | 0.49 | 59.30, trapped | 30.12, trapped | 18.83, trapped |

- The two tolerances agree in b to 3·10⁻⁷ or better. All three branches end together at k = 2: b·(½−α) stays near 0.59, 0.30, 0.19, and 2m/r on C tends to 1. **So the stable solution is already trapped at k = 14.5 (α = 0.0688, published), and it ceases to exist at k = 2.** I did not compute N on this path again. [P] 5.3 gives N = 0, 1, 2 for α up to 0.15.
- *k ≤ 0* (three targets: sinh F, F, sinh √3F; α = 0.03, 0.5, 1, 4; 13 central amplitudes from 0.01 to 10; two tolerances): 117 of 156 integrations reach 1−z = 10⁻⁶. In each of them F at the end is positive and not zero, as Theorem A requires. The others stop earlier because of steep gradients or A → 0. For small amplitude a, F_C = 1.500a (ℓ = 1). N is not defined, because there are no solutions.

## 4. General principle

4.1 **Flat space.**
- *d = 2:* a self-similar profile is a harmonic map from the hyperbolic disk. Lemaire's theorem, or a Bochner formula for negative curvature, excludes it (Tao, 0806.3592, as summarized by a search engine; read the source before use).
- *d = 3:* excluded for nonpositive curvature by Theorem B with g = Minkowski (an elementary argument; probably known). Positive curvature permits it (Shatah; Turok–Spergel; Bizoń).
- *d ≥ 6:* **negative curvature does not exclude it.** d = 6: Wei 2611.35933 (preprint, November 2026). d = 7: Cazenave–Shatah–Tahvildar-Zadeh. d ≥ 8: Donninger–Glogić 1705.06352, with proof of stability for d = 9.
- *Why d = 3 is special.* On the cone the radial derivative has the coefficient d−3. For d = 3 it vanishes, and the restriction of the map to the sphere must itself be harmonic.

4.2 **Theorem B [PROVED].** *Let (g,Φ) solve the Einstein–wave map system on the closed past P∪C of O. The target is complete, simply connected, with nonpositive curvature. Assume g and Φ are C² up to C, the center is regular, L_Kg = −2g, K contracts to O, K is timelike in P and null on C, sections of C are spheres, and Φ is constant along K. Then Φ is constant and g is flat.*
*Proof.*
1. *Cone.* K = fL on C gives χ(K) = −g, so the shear is zero. L Φ = 0 on C, so Ric(L,L) = 0. Raychaudhuri gives area radius r affine on each generator, trχ = −2/r, and K = rL for a suitable affine L.
2. *Map on C.* Let L̲ be the other null normal of the sections r = const, g(L,L̲) = −2. From L_Kg = −2g and [K,L] = L we get [K,L̲] = L̲ + X, X tangent to the sections. Since KΦ = 0, L(L̲Φ) = (L̲Φ + XΦ)/r. In □Φ the transversal terms are −∇_L(L̲Φ) − ½trχ L̲Φ = −XΦ/r. **The transversal derivative cancels.** What remains is an equation on a sphere S: tension of Φ|_S + Y·∇Φ = 0, Y a vector field.
3. For a point p of the target, h = d²(Φ,p) is smooth and has Hessian ≥ 2G. So Δh + Yh ≥ 2|∇̸Φ|² on S. S is closed, so h is constant by the maximum principle, and Φ|_S is constant. Since KΦ = 0, Φ = p on C for one point p.
4. *Interior.* With this p, □h = trace of Hess d² ≥ 2|dΦ|² ≥ 0, because dΦ vanishes on K and the complement of K is spacelike. On K-invariant functions, □ is an elliptic operator on the ball P/K without a term of order zero. h = 0 on the boundary, so h ≤ 0 inside, and Φ ≡ p.
5. Now g is vacuum with K null on C. [VV] Corollary 2 gives flatness. ∎
- In spherical symmetry of g, K is automatically null on C. So Theorem B covers all invariant maps there, with or without the hedgehog ansatz.

4.3 **First failing line without exact invariance.** Self-similarity of g only requires Φ∘(flow of K) = ψ_s∘Φ, with ψ_s isometries of the target. If ψ_s is not trivial, step 4 fails: KΦ ≠ 0, K is timelike, and the trace of the Hessian contains −|KΦ|²/|K|², **with the wrong sign**. The motion along the target acts as a source. Step 3 fails also (Φ|_S satisfies an equation with KΦ-terms). Examples show that no repair exists:

| isometries ψ_s | example at k ≤ 0 | exterior | N (spherical modes) |
|---|---|---|---|
| translation along a geodesic, KΦ constant | homogeneous collapse k² = 1/3 (every target) | trapped | 0 if curvature > −16/3 (4.5) |
| rotation about a point | **complex-field solution, k = −4** | **naked** | 1 |
| rotation, k = 0 | complex scalar field, same family | naked | 3 |
| discrete, ψ = identity | Choptuik (every target) | naked | 1 at k = 0 |

- *Christodoulou's naked solutions* (0 < k² < 1/3) are regular at the center and only Hölder regular at C. They satisfy neither "smooth" nor the invariance in Theorem B. So there is no conflict with 4.2 or with "no smooth member of that family is naked".
- *In vacuum terms:* invariance means that the homothety of the 4+n metric is K + Σyᵃ∂_{yᵃ}, equal scaling of all torus coordinates. The rotating solution has the homothety K + Σyᵃ∂_{yᵃ} + (rotation of the y-plane).
- *Rotation of the target is a symmetry that raises the energy at fixed shape.* It replaces the angular potential of the sigma model as the mechanism against dispersion, but it does not give N = 0 in any computed case.

4.4 **Conjecture T, precise form.** *Let (g,Φ) be 3+1 gravity with a wave map into a symmetric space of nonpositive curvature. Let the solution be self-similar or echoing up to target isometries, smooth at the center and at C, with a regular future cone. Then N ≥ 1, modulo target isometries.*
- *Tests:* Choptuik solutions 1, 2, 3 (N = 1, 3, 5): consistent. The rotating family for k from −46 to 0 (N = 1 or 3): consistent. Homogeneous collapse has N = 0 and is trapped: consistent. The sigma model at k = +33 has N = 0 and is naked: the hypothesis on k is necessary.
- *What is new compared with the scalar case?* Nothing in difficulty: k = 0 is included and open. **A proof for k < 0 only would not be easier for any reason that I found.** The Bochner sign is lost exactly when ψ_s is not trivial or time dependence is present.
- *Flat analog in 1+9 dimensions is false* (1.9). So a proof must use d = 3, the symmetric target, or gravity.

4.5 **The hidden stable state survives [PROVED, direct calculation].** On homogeneous collapse (scale factor t^{1/3}, φ = log t/√3) a field η normal to the geodesic satisfies η″+η′/t = (−k/(3t²))η for functions of t only. So η = t^{−s}, s = √(−k/3). This growth is an isometry of the target (deviation of geodesics). The next spherical mode x²t^{−s}+c·t^{4/3−s} has rate s − 4/3. **It decays for k > −16/3, which contains vacuum k = −4 (rate −0.179).** Modes linear in x have rate s−2/3 = +0.488 at k = −4. They are not spherical. This is an analog of the instability of Kasner exponents, and it is not related to visibility.

## 5. Rotating self-similar solutions along the curvature axis
`css.py`: F = e^{iωτ}f(z), target |dF|²/(1−κ|F|²)², **k = −4κ**; model and first computation by Hirschmann–Eardley (gr-qc/9511052). Collocation on [0, z_C], continuation in κ, rates from the full linearization. A rate counts only if two grids (n and n+12 nodes) agree to 2e−3. Runs with n = 48, 64, 84. Exterior by integration to the future cone. [NUMERICAL]

| k | κ | ω | 2m/r on C | 2m/r on the future cone | growing rates besides 1 | N |
|---|---|---|---|---|---|---|
| −46 | 11.52 | 0.214 | 0.035 | 1.7e−3 | 6.929 | 1 |
| −18.8 | 4.70 | 0.508 | 0.076 | 1.7e−3 | 5.957 | 1 |
| **−4 (5+1 vacuum)** | 1 | 1.17695 | 0.196 | 8.0e−5 | **3.7863** | **1** |
| −1.50 | 0.376 | 1.597 | 0.248 | 6.1e−6 | 3.026 | 1 |
| −0.60 | 0.151 | 1.793 | 0.269 | 1.8e−6 | 2.752 | 1 |
| −0.13 | 0.033 | 1.890 | 0.281 | 1.0e−6 | 2.619, 0.153 ± 3.585i | 3 |
| +0.52 | −0.129 | 2.001 | 0.299 | 5e−7 | 2.449, 0.562 ± 3.181i | 3 |
| +1.58 | −0.394 | 2.109 | 0.334 | 3e−7 | 2.188, 0.840 ± 2.599i, 0.119 ± 3.225i | 5 |
| +2.49 | −0.623 | 2.158 | 0.367 | 2e−7 | 1.980, 0.918 ± 2.199i, 0.474 ± 2.624i | 5 |
| +3.13 | −0.783 | 2.188 | 0.389 | 1.5e−7 | 1.854, 0.942 ± 1.961i, 0.599 ± 2.290i, 0.09 ± 2.64i | 7 |
| +3.64 | −0.910 | 2.214 | 0.405 | not resolved | 1.766, 0.951 ± 1.786i, 0.658 ± 2.056i, 0.24 ± 2.33i | 7 |

- *Controls at κ = 1:* ω agrees with the published 1.1769527220 to 1e−7. Published |F| = 0.0076031 and u = 8.009e−5 on the future cone are reproduced to 4 digits. 1/3.7863 = 0.2641, the published critical exponent. At κ = 9.82, 1/6.791 = 0.1473 (published 0.1469 at κ = 10). The change N = 1 → 3 lies between κ = 0.151 and 0.033 (published 0.0754). Time shift 1.0000, target isometries 0 and ±iω found in each run. The unused constraint holds to 1e−7 or better.
- *Naked* = 2m/r stays below 0.41 up to the future cone. The future cone itself is only C¹ at κ = 1 (published).
- *Beyond the published range:* Hirschmann–Eardley stop at κ ≈ −0.60 and suspect their code. The solution continues at least to κ = −0.92. There the linear solve reaches round-off (n = 84 stops at −0.783 for the same reason). The end of the branch is not determined. Pairs with large frequency (15 to 21) at one κ depend on the grid and are not counted.
- **Direction of the effect:** more negative curvature reduces the number of growing modes to 1 but raises the largest rate. More positive curvature adds growing modes *on this family*. So "positive curvature stabilizes" is a property of the hedgehog solution, not of the sign of k alone.
- *Not covered:* nonspherical modes, solutions with other isometry classes (hyperbolic and parabolic; Antonelli–Hatefi 1912.00078 report such solutions), and echoing solutions with k ≠ 0.

## 6. Consequence for vacuum

6.1 **Higher-dimensional vacuum with torus symmetry (class 2.1).**
- *Theorem in a class [PROVED]:* spherically symmetric g₄, homothety K + Σyᵃ∂_{yᵃ}, smooth center and C: the metric is flat inside C. (M is then constant. It covers the hedgehog lifts in 6+1 and 7+1 dimensions.)
- *Refuted:* "no smooth visible self-similar singularity at all" (1.6).
- *Conjecture:* "no stable one" = Conjecture T, for perturbations inside the class. For all perturbations of the vacuum metric the lifted singular lines have more growing modes (2.3).

6.2 **3+1 vacuum with one spacelike Killing field X (2+1 gravity, target H²).**
- *Translation symmetry:* Andersson–Gudapati–Szeftel (1501.00616): global regularity for equivariant maps, if the target satisfies the Grillakis condition. The abstract names vacuum with target H² as the motivation. So there is no singularity in that class. *Without equivariance, large data: OPEN.* **Correction to the task:** Huneau–Luk (1706.09499, 1706.09501) is not a global regularity result. It treats local existence in an elliptic gauge and high-frequency limits, for polarized U(1) symmetry. Then the target is a geodesic.
- *The gain there comes from dimension 2+1 (critical energy) together with the target, not from the curvature sign alone.* Theorem B does not apply in 2+1: the coefficient d−3 is −1.
- *Axial symmetry about a vertex:* X = ∂_φ has |X|² ~ ρ². A homothety with a vertex on the axis scales |X|² by e^{−2s}. In H² this is a translation along a geodesic. **So a self-similar 3+1 vacuum vertex with an axis is never in the invariant class; it is always of the type 4.3.** In addition the map leaves every compact set of H² at the axis. So Theorem B gives nothing for 3+1 vertices, and the sign argument in [VV] 6.3 cannot become a proof in this way.

6.3 **Status of "vacuum = negative curvature = no stable naked vertex".**

| reading | status |
|---|---|
| the stable sigma-model solution continues to vacuum along the curvature path | **refuted** (Theorem A; it ends at k = 2) |
| no naked self-similar solution, invariant map, 3+1 after reduction | **theorem** (A, B) |
| no naked self-similar solution at all | **refuted** in 5+1 vacuum (1.6) |
| no *stable* naked solution in the torus class | conjecture, consistent with every known case |
| the same for 3+1 vacuum with an axis | conjecture by analogy only; the reduction degenerates on the axis |
| the same for all vacuum reductions | no support: reductions on S² have a potential (2.4) |

6.4 **Without a Killing field.** In the Hamiltonian form, vacuum is motion in the space of 3-metrics with the DeWitt metric. At each point this is ℝ × SL(3,ℝ)/SO(3) with signature (−,+,+,+,+,+). The conformal factor is the negative direction, and the rest has nonpositive curvature. But the points are coupled only through the potential −√g·R⁽³⁾, which contains the spatial derivatives and has no sign. So full vacuum is a "motion in a potential" and not a wave map. **I know no formulation in which the curvature sign controls it.** The part without potential gives Kasner solutions, and the potential produces the oscillation of Belinskii–Khalatnikov–Lifshitz. No parameter "k" is free there, so there is no homotopy of this type for full 3+1 vacuum.

6.5 **Answer to "is there no homotopy between the two models?"** There is one for vacuum in dimension 5+1 and higher with torus symmetry. It connects k = +1/α to k = −4 through exact theories; only the values −8/T and similar ones are vacuum. The stable solution does not survive it. For 3+1 vacuum without symmetry I found none.

## 7. Prior work
*Searched on 30 December 2026:* 8 web searches; arXiv listing (5 queries); Zenodo (2, unrelated records); GitHub repositories (3, no results). Hexagon and Physics Commons were not queried.

| source | content | read |
|---|---|---|
| Hirschmann–Eardley [gr-qc/9511052](https://arxiv.org/abs/gr-qc/9511052) | the rotating family for constant curvature; stability change at κ = 0.0754 | text |
| Eardley–Hirschmann–Horne [gr-qc/9505041](https://arxiv.org/abs/gr-qc/9505041); Hamadé–Horne–Stewart [gr-qc/9511024](https://arxiv.org/abs/gr-qc/9511024) | κ = 1: solution with Cauchy horizon; attracts at threshold, exponent 0.264 | text; passages |
| Liebling [gr-qc/9805043](https://arxiv.org/abs/gr-qc/9805043) | evolutions for several κ | passages |
| An–Zhang [1509.07956](https://arxiv.org/abs/1509.07956) | 5+1 vacuum naked singularities by reduction on S²; failure of the 4+1 lift of Christodoulou's solutions | passages |
| Donninger–Glogić [1705.06352](https://arxiv.org/abs/1705.06352); Wei [2611.35933](https://arxiv.org/abs/2611.35933) | negatively curved targets with self-similar blowup | introductions |
| Bizoń–Wasserman [gr-qc/0201046](https://arxiv.org/abs/gr-qc/0201046) | existence for α < ½ | theorem |
| Andersson–Gudapati–Szeftel [1501.00616](https://arxiv.org/abs/1501.00616); Huneau–Luk [1706.09499](https://arxiv.org/abs/1706.09499), [1706.09501](https://arxiv.org/abs/1706.09501) | 2+1 systems | abstracts, through search summaries |
| Bizoń–Chmaj–Schmidt [gr-qc/0608102](https://arxiv.org/abs/gr-qc/0608102) | 4+1 vacuum echoing | through [P] |

Not found: Theorems A (i) and B with gravity; the statement that the axion–dilaton solution is a 5+1 *vacuum* solution; the lifted Choptuik solution as an example of a naked singularity in 4+1 vacuum (Kol, hep-th/0502033, relates Choptuik scaling to black strings). **No claim of novelty:** the reductions are standard, and the proofs are short.

## 8. Strongest theorem, first unproved line, not checked
8.1 **Strongest:** Theorem B (no symmetry assumed for Φ) and Theorem A with the exact range k > 2.
8.2 **First unproved line:** "Let Φ be self-similar up to rotations ψ_s of H², smooth, and naked. Then N ≥ 1." One solution per k is known. The needed tool is a sign for the linearized operator when KΦ ≠ 0.
8.3 **Smallest useful next problems:** (a) stability of the An–Zhang 5+1 solutions; (b) N for the hyperbolic and parabolic classes at k = −4 and their exterior; (c) a third-order test of whether positive N is forced by ω ≠ 0 near the flat end k → −∞, where 2m/r on C becomes small.
8.4 **Check first:** Theorem B, step 2 (C² regularity of g and L̲ at C, the vector X); 2.3, solvability of the constraints for the modes yʲE; 4.5, only spherical polynomial modes were considered.
8.5 "Naked" = regular future cone of the exact solution, not asymptotically flat, as in [SN] and [P]. The past cone of a single point of the lifted singular line was not computed.
8.6 N in Section 5 excludes real rates above 60 and pairs that two grids do not confirm.

## 9. Files (`target/`; run inside with `../.venv/bin/python`)
`lift.py` (`lift.log`), `hedge.py` (Section 3.3; with an argument: k ≤ 0 only; `hedge.jsonl`, `hedge2.log`), `css.py n κ_max κ_min` (Section 5; `css_48`, `css_64`, `css_84` as `.jsonl` and `.log`).

# Why censorship can hold in dimension four: contrast with the higher-dimensional violations (2026-12-30)

One author (AI), one session, no second reader. Script and log: `why_four/neck_check.py`, `why_four/neck_check.log`.
Levels: **PROVED** (argument here, from named theorems, not refereed); **CITED THEOREM**; **NUMERICAL (CITED)**; **CONDITIONAL**; **HEURISTIC**; **CONJECTURE**; **OPEN**.
D = spacetime dimension. Data for D = 4 are vacuum unless I say otherwise. MOTS = closed surface with outgoing null expansion θ₊ = 0. *Stable* MOTS: the first eigenvalue of its stability operator is ≥ 0. An outermost MOTS is stable.
[C] = COMBINE.md, [HD] = HIGHER_DIM.md, [S1] = S1_SCRI.md, [Bk] = SCC_BACKWARD.md. (C), (S), W1–W7 as in [C].

## 1. Table

| mechanism | D | data class | singularity | evidence | what blocks it in D = 4 |
|---|---|---|---|---|---|
| Black string, Gregory–Laflamme pinch | 5, compact extra direction | open set near a uniform string, which is a black hole with infinite or compact extended horizon. Not asymptotically flat in 4+1 | cascade of bulges and necks; minimal radius ≈ a(t_c−t), a ≈ 0.005 | NUMERICAL (CITED): 1006.5960, 1106.5184, 2210.13501 | no vacuum string exists: static vacuum in 2+1 is flat (PROVED, classical). For dynamical necks: Theorems A, B below (PROVED); pinch with diameter → ∞ OPEN |
| Thin black ring pinch | 5 | asymptotically flat; perturbed unstable ring; no tuning | same, only two generations seen | NUMERICAL (CITED), weaker: 1512.04532 | a stationary or outermost horizon is a sphere (CITED THEOREM, Hawking) |
| Axisymmetric instability of ultraspinning Myers–Perry | 6 | asymptotically flat; symmetry imposed | concentric rings joined by membranes; thickness ≈ 0.0099(t_c−t) | NUMERICAL (CITED): 1702.01755 | Kerr bound a ≤ M; A ≥ 8π\|J\| for stable axisymmetric MOTS (CITED THEOREMS) |
| Nonaxisymmetric instability (m = 4) | 6, 7 | asymptotically flat; high spin | arms with local pinches | NUMERICAL (CITED): 1906.10696 | same |
| Collision of two stable black holes | 6, 7 (D → ∞: effective theory) | asymptotically flat, **open set of initial parameters**, initial holes stable. Constraints solved only approximately | long horizon, then local pinch | NUMERICAL (CITED): 2011.03049; 1812.05017, 1908.03424 | Theorem A blocks a thin neck between two bulges of an outermost MOTS (PROVED). No violation is reported in D = 4 collisions |
| Spindle collapse of particles | 5 | matter, no initial black hole | curvature growth, no apparent horizon found | NUMERICAL (CITED), inconclusive: gr-qc/0503008, 1102.2090 | hoop conjecture (CONJECTURE). D = 4 simulations now find horizons (1901.04498, 2305.04360) |
| Critical collapse | 4 and higher | one tuned parameter | echoing vertex | NUMERICAL (CITED) | not generic in any D |
| AdS boundary with differential rotation | 4, Λ < 0, vacuum | the boundary is driven | growth of curvature, no finite time | NUMERICAL (CITED), and its authors name an energy problem: 1805.06469 | asymptotic flatness. It is not a pinch |

**For Λ = 0, no source reports a generic violation in vacuum that starts from regular data without a black hole.** This is a gap in the literature and not a theorem.

## 2. Result in short

1. **The answer to the question is yes, for one link.** Each higher-dimensional violation uses a horizon with a neck much thinner than its bulges. In D = 4 stable horizons cannot have such a neck. The proof uses the Gauss–Bonnet theorem on the two-dimensional section. This is the exact use of dimension four.
2. **Theorem A (PROVED; a direct consequence of an inequality of Reiris).** For a closed curve of length ℓ on a stable MOTS in D = 4: the area within distance a on both sides is ≤ 4aℓ.
 So a neck that separates two parts of area ≥ A₁ has both parts longer than A₁/(4ℓ). A pinch ℓ → 0 forces the intrinsic diameter to infinity.
3. **Theorem B (PROVED).** A smooth blow-up limit at a neck in D = 4 is a flat cylinder, with zero outgoing shear, zero rotation, and ρ = σ = β = 0 on it. The limit at a neck in D = 5 is a curved string. So the reported singularity type has no D = 4 version.
4. **The chain.** The analog of (C) can hold at a pinch in D ≥ 5. The failure is in (S). So **(S) must use dimension four, for limit sets that contain a horizon**. For limit sets with regular center there is no such evidence.
5. **What stays open.** The bound "diameter of an outermost MOTS ≤ C·mass" (Conjecture N). With it, Theorem A excludes the pinch of apparent horizons in D = 4. The event horizon needs a separate argument.
6. **No part of (S) for a regular center is proved here.** A naked vertex without a horizon is not touched by this note.

## 3. The mechanisms in D ≥ 5: what the sources establish

### 3.1 Black string
- *Lehner–Pretorius (1006.5960, read).* SO(3) symmetry, circle length 20M, string of radius 2M. Four generations. String radii in units of M: 2.00, 0.148, 0.05 (±20%), ≈ 0.02. Generation times 118, 203, 223, ≈ 227. Each generation takes ≈ 1/4 of the time of the preceding one. Extrapolated end: t ≈ 231M. The slope d ln R/d ln(t_c−t) is 1 to within 10–20%. Their conclusion: "a generic violation of cosmic censorship".
- *Figueras, França, Gu, Andrade (2210.13501, read).* They confirm the pinch, with up to five generations and four lengths. They find **no** common time ratio from the third generation on. The bulges move, and the process "becomes rather chaotic". They fit R_min = a(t_c−t), a = 0.0045 to 0.0058, and suggest a universal local solution. They state as open: the nature of the singularity, completeness of null infinity, the position of the event horizon, and whether the number of generations is infinite.
- *Horowitz–Maeda (hep-th/0105111, read).* CITED THEOREM, any D, null energy condition: no closed curve carried by the generators of an event horizon shrinks to length 0 in finite affine parameter. There is no contradiction with a finite asymptotic time. With surface gravity κ = 1/(2R) and R = a(t_c−t), the affine parameter grows like (t_c−t)^{1−1/(2a)}. The exponent is about −85 to −110 (HEURISTIC, quasi-static).

### 3.2 Asymptotically flat cases
- *Ring (1512.04532, read).* For thickness ν ≤ 0.15 the pinch dominates. One run shows a second generation of bulges. For ν ≥ 0.2 the ring collapses to a spherical hole. The dimensionless spin is only about 1.12.
- *Ultraspinning (1702.01755, read).* Five generations. The evolution is not self-similar. But the minimal thickness follows a linear law, with the same constant for all their runs. Genericity is only expected, since a symmetry is imposed.
- *Nonaxisymmetric (1906.10696, read).* D = 5: all singly spinning holes are stable. D = 6, 7: at moderate spin the hole radiates and settles down. At high spin local pinches start. The authors list as open: completeness of null infinity, and the construction of open sets of data near the unstable holes. They see no obstruction to the second.
- *Collisions (2011.03049, read).* Three production runs. Two generations and the start of a third. The horizon is tracked by a level set of the conformal factor, not by a horizon finder. No full convergence study was possible. Radiated energy: 0.01% up to the second peak from the waves; a crude balance gives 8 ± 10% in total. The phrase "genuinely generic evidence" refers to stable initial holes.
- *Open set.* It is an open set in the few parameters of the runs. Openness in a function space is an inference from the absence of tuning.

### 3.3 Visibility and size
- Visible means here: curvature ~ R⁻² on the apparent horizon grows without bound in finite asymptotic time. No source shows that null infinity is incomplete.
- The mass of a neck of radius R and length L is ~R^{D−4}L → 0. So the visible energy tends to 0 (HEURISTIC; 1906.10696 states the same).
- So all rows of the table for D ≥ 5 are extrapolations. **No theorem states that a pinch occurs.**

## 4. What is missing in D = 4

### 4.1 Theorem A: no thin necks on stable horizons
> **Theorem A [PROVED].** *Let Σ be a stable MOTS, topologically S², in 3+1 data with the dominant energy condition. Let γ be a smooth simple closed curve of length ℓ. It bounds two discs; let a± be the largest distance from γ in each disc. Then*
>  (4.1) |Σ₊|/a₊² + |Σ₋|/a₋² + ½∫|χ₊|²ψ² ≤ 2ℓ(1/a₊+1/a₋), ψ = 1 − dist(·,γ)/a±.
> *For each a ≤ min(a₊,a₋): Area{dist(·,γ) < a} ≤ 4aℓ.*
> *If both discs have area ≥ A₁, then a± ≥ A₁/(4ℓ), so diam Σ ≥ A₁/(4ℓ).*

*Proof.*
1. *Stability.* By Galloway–Schoen (gr-qc/0509107; form used in 2308.03728, Prop. 2.2), for each Lipschitz ψ
  (4.2) ∫|∇ψ|² + Kψ² ≥ ∫(μ+J(ν)+½|χ₊|²)ψ² ≥ ½∫|χ₊|²ψ².
 K is the Gauss curvature. **In higher dimension K is replaced by half of the scalar curvature of Σ.**
2. *Gauss–Bonnet.* On one side let L(s) be the length of {dist = s}, G(s) the integral of K over {0 < dist < s}, and k the total geodesic curvature of γ toward that side, so L′(0) = k. For s < a± this strip has Euler number ≤ 0. So L′(s) ≤ k − G(s), and L jumps only downward (Shiohama–Tanaka).
3. *Integration.* With ψ = 1−s/a: ∫Kψ² = −∫(ψ²)′G ≤ ∫(ψ²)′L′ + k ≤ 2ℓ/a − 2·Area/a² + k. The gradient adds Area/a². The sum for one side is 2ℓ/a − Area/a² + k.
4. The two sides have opposite k. Add them and use (4.2). This is (4.1). With the same a on both sides one gets 4aℓ.
5. Let a₋ ≤ a₊. Take a = a₋. Then |Σ₋| ≤ 4a₋ℓ. ∎

*Prior work.* The one-sided formula is Theorem 1 of Reiris (1002.3274, read), after Castillon and Pogorelov. He has it for stable minimal surfaces, and derives non-collapse at finite distance from it. Theorem A is his method with (4.2). **No claim of novelty.** I did not find it applied to horizon pinch-off.
*Check* (`neck_check.log`). For a sphere, long cylinders with caps, and dumbbells the formula holds to 10⁻⁴. A dumbbell with neck radius 0.5 or less, relative to bulge radius ~1, is unstable.

**Plain meaning.** On a stable four-dimensional horizon, a thin waist between two fat parts is impossible. The horizon can be thin only if it is thin and long everywhere.

### 4.2 The contrast in D ≥ 5 [PROVED]
In D = 5 the section is three-dimensional, and a neck S²(R)×ℝ has scalar curvature 2/R² > 0. So stability gives no lower bound on R.
- *Example.* The metrics ds²+f²dΩ₂² with f′² = 1−cf²−ε/f on S¹×S² have constant scalar curvature 6c, and their necks tend to radius 0 as ε → 0. The operator −Δ+½·(scalar curvature) is ≥ 3c. So inequality (4.2) permits arbitrarily thin necks between bulges of fixed size.
- *Exact horizons.* Thin black rings and ultraspinning holes are stationary horizons with unbounded length at fixed mass.
- *Reason.* The circle S¹ has no intrinsic curvature and S^k, k ≥ 2, has. This is the same dichotomy as in the topology theorems: "positive Yamabe type" means S² in D = 4, and permits S¹×S² in D = 5.

### 4.3 Theorem B: blow-up limits at a neck
> **Theorem B [PROVED].** *Let (M_i,g_i,k_i,p_i) be vacuum data with a stable MOTS Σ_i ∋ p_i, each rescaled by the neck radius at p_i. Suppose that data and MOTS converge in C² (k_i in C¹) on compact sets, and that Σ_i → Σ is complete, noncompact, and not simply connected. Then Σ is a flat cylinder, χ₊ = 0, the rotation one-form of Σ is exact, and ρ = σ = β = 0 on Σ.*

*Proof.*
1. (4.2) passes to the limit. So −Δ+K−½|χ₊|² ≥ 0 on Σ. By Bérard–Castillon (1111.5928, Theorems 1.2, 1.3, read) Σ is a cylinder, χ₊ = 0, and K = 0. (For minimal surfaces: Reiris; question of Fischer-Colbrie and Schoen.)
2. Let φ_i > 0 be the principal eigenfunctions of the stability operators. Their eigenvalues are between 0 and the first eigenvalue of (4.2), which tends to 0. By Harnack φ_i → φ > 0 after normalization. With X the rotation one-form and Y = X−∇log φ, the computation of Galloway–Schoen gives ∫|∇ψ+ψY|² ≤ ∫|∇ψ|²+(K−½|χ₊|²)ψ² = ∫|∇ψ|². On a flat cylinder take ψ = 1−|s|/L, L → ∞. Then Y = 0.
3. Codazzi with χ₊ = 0 gives β = 0. Gauss with K = 0, χ₊ = 0 gives ρ = 0. curl X = 0 with χ₊ = 0 gives σ = 0. ∎

*Consequences.*
- In D = 5 the string has R⁴·|Rm|² = const ≠ 0 on the horizon. In D = 4 the invariants of ρ+iσ at a neck are o(R⁻²).
- *Shrinking (PROVED in the limit class).* If the horizon tube is null in the limit, then dℓ/dt equals the integral of χ₊ along the curve, so it tends to 0. **The linear law R = a(t_c−t) with a ≠ 0 is then impossible.** In D ≥ 5 the tube is reported to be nearly null, and a ≠ 0. For a spacelike tube the ingoing shear also contributes, and I get no sign.
- *Λ < 0.* At scale R → 0 the cosmological constant disappears, and the limit is the same. Exact black strings in AdS₄ (BTZ × line) are locally AdS, so a thin one has no large curvature. They are reported as stable against gravity perturbations in hep-th/0202147, but 0803.0455 reports unstable cases (abstracts).

### 4.4 Entropy: a corrected version
- **Superadditivity is not special to D = 4.** For round holes A ~ M^{(D−2)/(D−3)}. The exponent is > 1 for every D ≥ 4. One round hole always has more area than two with the same total mass.
- *What changes is the comparison with a long object.* For D ≥ 5 a string has mass M ~ R^{D−4}L and area ~R^{D−3}L. One round hole of mass M has area larger by the factor ~(L/R)^{1/(D−3)}, and its radius (R^{D−4}L)^{1/(D−3)} is ≪ L. So fragments are favored, and they fit beside each other.
- *In D = 4 the mass per length has no scale.* The space around a flat neck has the deficit angle 2π. For a smooth static line source this is the mass ¼ per length, for **every** R (HEURISTIC use). So a neck of length L has M ≈ L/4, and 2M ≈ L/2. A round horizon of this mass covers the whole neck. The neck does not become light when it becomes thin. Emparan–Reall (0801.3471) state the scale argument for rings: absence of strings in four dimensions is attributed "to the lack of such a scale".
- *The area theorem is not an obstruction to splitting, not even in D = 4.* Fragments x·M and (1−x)·M without spin have enough area if x²+(1−x)² ≥ M_irr²/M². For each a ≠ 0 this is true for x near 1. For a = M it is true, with equality, at x = ½.

### 4.5 "Black holes cannot bifurcate"
Hawking–Ellis, Proposition 9.2.5 (as cited in 2210.13501; book not opened). The reason is causal and valid in every D: if B is a connected part of the black hole region on one Cauchy surface, then J⁺(B) meets each later one in a connected set, inside the black hole region. So B cannot split.
- *What is assumed:* later Cauchy surfaces exist and the region outside is predictable. This is part of the conclusion of censorship.
- So the theorem does **not** prevent a pinch. It says: *a split requires a singularity on the horizon.* In D ≥ 5 this makes the pinch a violation. In D = 4 it gives the same implication and no protection.

### 4.6 The candidates of the question, one by one

| candidate | result |
|---|---|
| (a) topology and uniqueness | CITED THEOREMS. They concern stationary horizons and outermost MOTS. They exclude strings and rings but say nothing on a long sphere. Theorem A does |
| (b) Kerr bound | a ≤ M for the stationary solution. Dynamical form: for stable axisymmetric MOTS, A ≥ 8π\|J\|, and the shape is bounded by A and J ≠ 0: neither very prolate nor very oblate (Reiris–Gabach Clément, 1306.1019, Theorems 1–4, read). They call this "unique to 3+1 dimensions" |
| (c) entropy | only in the form of 4.4 |
| (d) hoop conjecture | it is the missing statement, in the form of Conjecture N |

### 4.7 Spindles in D = 4
- Shapiro–Teukolsky 1991: large curvature and no apparent horizon in prolate dust collapse. Yoo–Harada–Okawa (1611.07906, abstract and introduction): a peak of curvature that grows with resolution, but the code continues and the peak then decreases. East (1901.04498): the final state in all cases is a black hole plus radiation. Ames–Andréasson–Rinne (2305.04360): an apparent horizon in all cases, polar circumference < 12% above 4πM.
- A dust line is a matter singularity, possible also without gravity. In vacuum no prolate collapse of this type is known.
- **Decision.** It is not a supported candidate for a generic violation in D = 4. The singular case is the limit of infinite length or zero velocity dispersion. No theorem excludes it.
- "Horizon only if the hoops are ≤ 4πM" holds within 14% for initial data with rotating dust (2611.13266). A universal constant for "if" is not found there.

## 5. The pinch in our language

### 5.1 Type of limit set
- *Type I bound.* R = a(t_c−t) and curvature ~R⁻² give (t_c−t)²|Rm| ~ a⁻² ≈ 3·10⁴ to 5·10⁴. This is large but finite. So a scale-invariant norm Q stays bounded, as far as the fit is right (NUMERICAL, HEURISTIC step). **The analog of (C) is then true and does not exclude the pinch.**
- *Not a vertex in the sense of [C].* At the scale τ = t_c−t the horizon is a tube of radius aτ that passes through the ball of radius τ. The boundary of the visible past set is the light cone of the point outside the tube, joined to the horizon along the tube. Its sections are S²×S¹ in D = 5, and not S³. So the past cone has no regular center. In D = 4 the same picture gives a torus (derived here from the reported geometry, HEURISTIC).
- *Not an echoing solution.* The ratios of radii are 13.5, 3, 2.5, and later ratios depend on details. Recurrent quantities: the uniform string between generations, the round hole at bulges, the linear law. So the limit set, if it is compact, is a non-periodic invariant set ([C] 3.5.2) and not a fixed point or a periodic orbit.
- *Static cones are something else.* The double cone over S²×S^{D−3} (Kol, hep-th/0502033) is the local model for the end of the family of *static* nonuniform strings. It needs one tuned parameter. It is also the static limit of the vertices of [HD] 3.3. The dynamical pinch can be "quite different" (2411.14998). No local dynamical solution is known.

### 5.2 Why it is stable
1. The uniform string has growing modes. In the variable −log(t_c−t) their rate is ~0.1/a ≈ 20 (growth rate of the 5D string from memory, HEURISTIC).
2. The nonlinear result of this growth is again a string, thinner, between new holes. So growth does not leave the limit set. It moves along it. This is the case "unstable direction, but stable as a set", which [C] 3.5.2 names as a gap for linear arguments. **The pinch is a (numerical) realization of this gap.**
3. Three properties are necessary:
 - (i) a horizon neck R×S^{D−3} that is a vacuum solution for each radius, with curvature R⁻²;
 - (ii) a mass per length R^{D−4} that tends to 0, so a thinner neck is always available and bulges can take the mass;
 - (iii) an instability length ~R, much shorter than the neck, so the process repeats.
4. In D = 4 all three are absent for smooth limits: (i) by Theorem B the limit neck is flat on the horizon; (ii) the mass per length does not depend on R; (iii) no scale-R instability of a flat neck is known, since the exact flat model has no curvature.
5. *This agrees with Theorem 2 of [C].* That theorem says that an open bad set must have limit sets that are stable as sets. The pinch is of this kind.

### 5.3 Is there a D = 4 analog?
- *Opening necks exist.* At a merger in D = 4 the **event** horizon has an arbitrarily thin neck at the first contact, and the neck then grows. The outermost MOTS jumps to an enclosing surface that is already plump, in agreement with Theorem A. So a D = 4 statement must concern MOTS, or closing necks only.
- *Uniformly thin horizons* ("long cylinder with caps") satisfy (4.2) at every length. They are the only shape for a D = 4 pinch of a stable MOTS. By 4.4 they need mass ~ length.
- *Blow-up without bounded geometry:* Theorem B says nothing if the curvature near the neck is ≫ R⁻².

## 6. Conclusion for the four-dimensional proof

### 6.1 Which link must use dimension four

| link | must it use D = 4? | reason |
|---|---|---|
| W1, W5 | no | they use Baire category, causality, and semiflows, in every D |
| W2 (null infinity is lost only through a visible singularity) | no evidence | the pinch is a visible singularity with compact trace. It respects W2 |
| (C) | not shown | the reported pinch obeys a type I bound. [C] 7.5 item 1 says that the upper bound "must use dimension 3+1 or the absence of extended thin horizons". **By 5.1 this does not follow from the pinch** |
| W4 | the regular cone is assumed | the pinch is outside the hypothesis (H2) |
| **(S), limit sets that contain a horizon** | **yes** | the same statement is false in D ≥ 5 if the simulations are right |
| (S), regular center | no evidence | all computed smooth naked vertices in D = 5, 6 are unstable ([HD]) |

So (S) must be split:
- **(S₁)** no stable limit set with regular center and spherical sections of the past cone;
- **(S₂)** no visible limit set of generic data contains a horizon neck.

(S₂) is where dimension four enters, and Theorems A and B are partial proofs of it. They hold for all data and not only for generic data. (S₁) remains without a method. Definition 𝒦 in [C] contains only regular cones, so (S₂) is at present hidden in (C) ([C] Section 6, second row).

### 6.2 The statement that replaces "no Gregory–Laflamme"
> **Conjecture N (dimension four).** *There is a constant C such that in each asymptotically flat vacuum data set of mass m, the outermost MOTS has intrinsic diameter ≤ C·m.*

**Proposition 1 [PROVED from Conjecture N].** *Let γ be a closed curve on a component of an outermost MOTS that separates two parts of area ≥ A₁. Then its length is ≥ A₁/(4Cm).* So no connected apparent horizon in a D = 4 vacuum development pinches into parts of positive area, also not at late time, since m is constant. (Theorem A.) The corresponding statement in D ≥ 5 is false: the length of rings and ultraspinning holes at fixed mass is unbounded.

*Known cases.*
- Axisymmetric, J ≠ 0: diameter bounded by A and J without N (CITED THEOREM, 1306.1019). In vacuum J of a component is conserved. **So, while the area is bounded, axisymmetric horizons with J ≠ 0 cannot pinch in D = 4 (CONDITIONAL only on an area bound, for example the Penrose inequality).**
- Axisymmetric, one connected minimal boundary, nonnegative scalar curvature: the horizon rod in Weyl coordinates has length 2m₁ ≤ (8/π)m (CITED THEOREM, Chruściel–Nguyen 1102.1175). This is a bound of a coordinate length by the mass. It is not yet a bound of the proper length.
- With matter density ≥ c > 0 on Σ: diam ≤ (2/√3)π/√c (CITED THEOREM, Galloway 2308.03728). It gives nothing in vacuum.

**First failing line.** *"A long thin stable MOTS carries mass proportional to its length."* Inequality (4.2) cannot prove it: a cylinder with caps satisfies (4.2) for every length. One must use the region outside, with the outermost property. A possible first case: time-symmetric axisymmetric data, where the task is to compare proper length and rod length.

**Further gaps after N.**
1. A MOTS is not the event horizon. A closing neck on the event horizon that is not followed by the outermost MOTS is not excluded.
2. A slicing by data sets up to the singular time, with outermost MOTS on each slice, is assumed.
3. Pinch into a part of area → 0 is not excluded: small bulges at a neck of the same size are allowed. In D ≥ 5 the bulges near the pinch point are also of this kind. Theorem B covers this case if the limit is smooth and the neck is long on its own scale.

### 6.3 Strong censorship
- In D ≥ 5 no source computes a Cauchy horizon after the pinch, or an extension. The authors expect a small loss of predictability. So a counterexample to strong censorship is **not** reported, only a possible boundary that starts at the pinch point.
- In D = 4 the consequence is limited. T4 and T6 of [C] concern contact points of type (V). Theorem B removes one subtype: a type (V) contact at the end of a horizon neck with bounded rescaled geometry and nonflat limit. The interior of black holes (T7) is not affected.
- [Bk] 4.3 says that energy conditions and focusing cannot prove the residual statement R. The pinch supports this: it is vacuum, so "vacuum" without the dimension is also not sufficient for limit sets with horizons (NUMERICAL evidence).

### 6.4 Answer to the question
Studying the failure in higher dimension helps in three ways.
1. It locates the use of dimension four: sections of dimension two, through Gauss–Bonnet.
2. It gives a test. An argument for (S₂) that would also work with scalar curvature in place of K is wrong.
3. It shows that (S) must exclude limit sets that are stable although they have growing linear modes.
It does not help with (S₁).

**Implication:** the horizon route to a visible singularity, the only generic one that simulations report in vacuum with Λ = 0, is closed in dimension four for stable apparent horizons of bounded diameter, if both parts keep a fixed area. The remaining statement is one inequality between length and mass. **Verdict: good for (S₂), neutral for (S₁) and for the conjectures.**

**Plain meaning.** In higher dimensions a thin black tube can break and show its singular end. In four dimensions a black hole surface is two-dimensional, and a thin waist on it cannot persist: a larger horizon already surrounds it. What is still missing is a proof that a black hole of given mass cannot be extremely long. And a singularity without any black hole is a different problem, which this comparison does not solve.

## 7. Search record
- *Read in full or in the main parts:* 1006.5960, 1512.04532, 1702.01755, 2011.03049, 2210.13501 (results and discussion), hep-th/0105111, 1306.1019 (introduction and theorems), 1002.3274 (Sections 1–3), 2308.03728, 1111.5928 (theorems), gr-qc/0509107, 1102.1175 (introduction), hep-th/0502033 (introduction), 0801.3471 (search and introduction).
- *Abstract or introduction only:* 1106.5184, 1812.05017, 1908.03424, 1906.10696, 2005.14498, 2411.14998, 1805.06469, 2112.07967, 1901.04498, 1611.07906, 2305.04360, 2611.13266, gr-qc/0503008, 1102.2090, 0903.1580, hep-th/0202147, 0803.0455, 2606.05319 (black strings with a Gauss–Bonnet term: for one sign of the coupling the curvature growth is limited).
- *Not opened:* Hawking–Ellis; Hawking 1972; Shapiro–Teukolsky 1991; Dain–Reiris.
- *Channels:* arXiv API (17 queries); INSPIRE forward citations of 2011.03049 (38), 2210.13501 (40), 1306.1019 (17), by title; that of 1002.3274 failed; web (7 searches); GitHub (3 queries, 4 repositories on the linear instability); Zenodo (3 queries, one failed). Hexagon and Physics Commons: one web search only, no result.
- *Not found:* a D = 4 theorem against horizon pinch-off, a counterexample to Conjecture N, or a generic D ≥ 5 violation from data without a black hole.

## 8. Points for a second reader
1. Theorem A, step 2: the inequality L′ ≤ k − G beyond the cut locus of γ. It is Theorem 1 of Reiris with one boundary curve.
2. Theorem B, step 2: the convergence of φ_i, and the inequality for Y. Step 3: sign conventions of Gauss and Codazzi. The hypothesis "Σ not simply connected" is the definition of a neck here.
3. 5.1: the topology of the sections, and the claim of a type I bound. Both use fits that stop at R ~ 10⁻² of the initial radius.
4. 4.4: the mass ¼ per length is an analogy and is not used in a proof.
5. Proposition 1 needs only "stable MOTS + diameter bound". The outermost property is used only in Conjecture N.

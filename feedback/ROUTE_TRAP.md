# Trapped surfaces near a singular point as a route to censorship without symmetry (2026-12-30)

One author, no second reader. Script and log: `route_trap/`. Existing files were not changed.
Labels: PROVED (argument given here), CITED (statement read at the source, proof not checked), CLAIMED (as CITED, but the text is produced mainly by AI systems and is not refereed), NUMERICAL, FORMAL, CONJECTURE, UNVERIFIED (not opened).
Notation: O = singular point, N = its past light cone, t = −log r on N, μ = 2m/r, a = μ/(1−μ) on N, ⟨a⟩ = mean over t, e = ⟨a⟩/(1−⟨a⟩). In spherical symmetry the blueshift is γ(t) = ∫a dt. "Exterior perturbation" = the data change only to the future of N. "Echoing solutions 1, 2, 3, …" = the sequence of THIRD.md; their existence is numerical, or claimed for the first one.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | Trapped surfaces near O from small non-spherical data are already a theorem for **every** spherical singular cone N with μ not tending to 0. No self-similarity is needed. This includes all echoing solutions, if they exist. The data are rough: the shear is only continuous (2.3). | CITED (Li–Liu) |
| 1.2 | **New here.** In spherical symmetry, exterior perturbations ε(v−V)₊^α of r∂_vφ give trapped spheres that accumulate at O, for every α < e and every ε ≠ 0 (Theorem A, 4.2). | PROVED, input: the 1991 criterion |
| 1.3 | For echoing solution 2, e = 1.95. So the perturbation of φ can be of class C^{2,0.9}. For solution 3, e = 3.30, and it can be of class C^{4,0.3}. For solution 1, e = 0.63: only C^{1,0.6}. | PROVED from 1.2, given the solutions; values NUMERICAL |
| 1.4 | So for n ≥ 2 the data are limits, in a classical well-posedness class, of **open sets of data without symmetry** that form trapped surfaces near O (4.4). | PROVED, given the solutions and standard Cauchy stability |
| 1.5 | An exterior C^∞ perturbation vanishes to infinite order at N. The blueshift does not amplify it. So a statement for smooth perturbations must use the interior, that is, a growing mode. | PROVED at the linear level on N; FORMAL otherwise |
| 1.6 | The vacuum solutions of Rodnianski and Shlapentokh-Rothman: no refereed instability theorem. One 471-page AI preprint claims it for a subclass (2.6). | CLAIMED |
| 1.7 | Trapped surface formation is not weak censorship. Without symmetry the step to complete null infinity is not known. | CITED |

1.8 **Plain meaning.** The route works as a local theorem when the cone N is known and regular in scale-invariant norms. The size of the blueshift fixes how smooth the destroying perturbation can be. The route does not work as a general theorem, because nothing is known about the geometry near an arbitrary first singularity, and because smooth perturbations see only the interior modes.

1.9 Corrections to the task text. The second author of the vacuum papers is Shlapentokh-Rothman. An's paper is arXiv:2401.02003, Ann. of Math. 201 (2025), 775–908.

## 2. Primary sources

### 2.1 Christodoulou 1999 (math/9901147; read: Theorems 2.1, 3.1, 4.1, Section 4)
- *Background.* Any spherical solution with a first singular point at the center and γ unbounded on N. No self-similarity.
- *Theorem 2.1.* If γ is unbounded, and θ₀(0) ≠ lim I(t) or I has no limit, then an apparent horizon starts at O. Here θ = r∂_rφ, and I(t) is the integral of the ingoing radiation with weight e^{−γ}.
- *Why two parameters.* On N, θ₀ = e^γ(θ₀(0) − I). A change λ₁f₁ with a **jump** of θ at N makes θ₀(0) ≠ lim I. This leaves the exceptional value λ₁ = 0. There λ₂f₂ is used, with f₂ = 0 at N and an L² mean of size g(s), which violates the necessary condition (4.4).
- *Thinness.* Theorem 4.1: through each exceptional datum there is a 2-dimensional affine space that meets the exceptional set only there. Two such spaces are disjoint. Data: bounded variation. f₂ is absolutely continuous.
- *Gap.* "γ unbounded" for every naked singularity had no published proof (Cicortas 2605.19143, Section 1.4.1). It is now claimed: An–Chen–He 2612.33501, Theorem 1.1, for absolutely continuous data with γ finite on the last cone. The paper says that one of its steps was inspired by an AI system. A second, independent proof is announced there.
- An–Tan 2402.16250v2, Theorem 1.1: complex codimension at least one for the charged field, absolutely continuous class.

### 2.2 An–Luk 1409.6270, Theorem 1.3
- *Background.* N is a Minkowski cone. Vacuum, no symmetry.
- *Statement.* If the shear is at most a^{1/2} (seven angular derivatives), b₀ ≤ b ≤ a, δa^{1/2}b < 1, the solution exists for u ≥ δa^{1/2}b. If also inf_ω∫₀^δ abs(χ̂₀)² ≥ 4bδa^{1/2}, the sphere at u = bδa^{1/2} is trapped.
- *Meaning.* The size is large only in a scale-critical norm. a is a large constant. So this is not a small perturbation. A singular cone N removes this need, since Ω² → 0 on N.

### 2.3 Perturbations of scalar-field singularities without symmetry

| source | cone N | perturbation | regularity at N | thinness proved |
|---|---|---|---|---|
| **Li–Liu 1710.02422**, Theorems 1.4, 1.5 (7.3, 7.4) | **any** spherical N with μ < 1 and μ not → 0 | shear on one outgoing cone, no symmetry; scalar field fixed | shear continuous in v and zero at N (metric C¹) | no sequence of trapped surfaces → O: first category. At least one trapped surface before a fixed cone: contains an open dense set |
| **An 2401.02003**, Theorems 1.1 to 1.3 | self-similar, 0 < k² < 1/3 | shear or ∂_vφ in a small angular disk | jump (1.1); size (log log 1/v)^{−1/2} for the energy f (1.2) | at least 2k independent directions, for each k (1.3); apparent horizon from O |
| Li 2508.07655, Theorems 1.1, 1.2 | self-similar, spherical perturbations | interior or exterior | Hölder p/(1−p), all p < k² | density only; complete null infinity |
| **Li–Li 2609.15107**, Theorems 1.2, 1.3, 8.1 | self-similar, k² < 1/3 | interior or exterior shear, also with angular support shrinking to a point | all exponents below k²/(1−k²); bounded at the threshold (1.2) | one-parameter families |
| **An–Wu 2609.04723**, Theorems 1.4, 1.5 | **non-spherical**, close to round in scale-invariant norms, Ω² ≲ (−u)^κ | shear or ∂_vφ in an angular disk | size v^λ, λ < κ(2N−3)/(2(2N+3κ)), so λ → κ/2 | trapped surface and marginal surface on each cone |
| Li–Zhu 2505.20766, Theorems 1.1, 1.2 | spherical fluid cone, bounds only | external scalar field | C^{1,α}, small α | open set with the zero datum as limit |
| Li–Li–Zhu 2609.23357, Theorem 1.2, Remark 1.6 | spherical fluid cone, bounds only | shear | C^α, small α | same |

- 2.3.1 *Stated open.* Li–Li–Zhu Remark 1.4: C² or smooth perturbations are "still open" also for the scalar field. Li–Li: stability at and above the Sobolev threshold without symmetry. Li–Liu Remark 1.12: positive codimension for a general spherical cone needs an anisotropic criterion.
- 2.3.2 Li–Li state that exterior perturbations of this type are in general below C². That is correct for ⟨a⟩ < 1/2. Section 4 shows that it fails for ⟨a⟩ > 1/2.
- 2.3.3 Shen–Wan 2611.34283 [abstract]: near Minkowski space, below half a derivative, arbitrarily small smooth spherical data form trapped spheres. This is another reason why the topology must be fixed first.

### 2.4 A complete smooth-type theorem in another dimension
Cicortas 2605.19143, Theorem 1.1: 2+1 dimensions, Λ < 0, circular symmetry. For every k ≥ 2 the good C^k data are open and dense. Reason: a mass gap forces γ-type blueshift at least 2 log(u₀/u), (1.15). Cicortas–Rodnianski 2612.15843 [abstract]: naked singularities at the threshold there. Theorem A below is the 3+1 analog of this mechanism: large blueshift permits C^k perturbations.

### 2.5 Vacuum background: Rodnianski–Shlapentokh-Rothman
- *1912.08478, Theorem 1.* Exterior solution. On N: Ω̂ = (−u)^κ Ω̃(θ), metric u²g̃(θ), shift u b̃(θ), κ ~ ε². The incoming shear satisfies abs(χ̲̂) ~ ε/(−u), except near a set of directions of small area. The metric is C^{1,cε²} across N and C^N elsewhere. Null infinity is incomplete.
- *2204.09891, Theorems 1.1, 1.3.* Interior, and gluing along N. Metric C^{1,s} across N.
- *Stability remark.* Remark 1.5 of 1912.08478: the picture is stable under outgoing perturbations that vanish fast enough at N. A generic perturbation without this condition is **expected** to give a trapped surface. No proof.
- *Later.* 2205.11715 classifies twisted self-similar expansions; no instability result. The survey C. R. Mécanique 353 (2025), 379–410, Section 4.5, lists as open: stability and instability of these solutions, and naked singularities from C² or smooth vacuum data. I found no later paper of Shlapentokh-Rothman on instability in vacuum.

### 2.6 AI-produced texts on the vacuum solutions (all CLAIMED)
- 2.6.1 *Zhou*, Zenodo 24355964 (2026-11-18), GitHub OctopusTide/vacuum-naked-singularities, 471 pages [read: introduction, Section 21, Appendix A]. Seeds for which the shift flow on N has a source inside the band. Theorem 1.1: exterior shear perturbations, small in L^∞ ∩ Ḣ^{1/2} at the level of the shear, zero at N, give a trapped surface as close to O as prescribed. Theorem 1.4: a dense G_δ set, with the data on N fixed. It uses An–Wu's iteration and An's angular argument. It lists 12 corrections to formulas of 1912.08478. It makes no claim on null infinity, and none on other seeds.
- 2.6.2 *GitHub arhamzahid235711/vacuum-naked-singularities* (last commits 2026-12-27) [read: README, STATUS, theorem page]. **Not in our earlier files.** It claims that a restricted family of these solutions is a limit of smooth characteristic data with complete null infinity and complete null geodesics. The convergence is in C^{1,β} of the rescaled cone metric. The repository description says "formally verified", but the README says that no machine check covers the Einstein evolution.
- 2.6.3 *If both were correct*, vacuum naked solutions of these types would lie between regular complete data and trapped data, like threshold solutions. The seeds and the topologies differ, so this does not follow for one solution. FORMAL.

### 2.7 Extremal black holes at the threshold
Kehle–Unger 2402.10190, Theorem 1: smooth one-parameter families (charged Vlasov matter) with dispersal for λ < λ*, an extremal black hole at λ*, and no naked singularity. 2211.15742 [abstract]: the third law is false. Consequences for this route: (i) data beyond the boundary of dispersal can be trapped while the boundary itself is not singular; (ii) a trapped surface cannot be present at the boundary, by Cauchy stability; so "trapped near the boundary" must be proved by growth and not by continuity; (iii) an extremal horizon has no trapped surface, so absence of trapped surfaces is not nakedness.

### 2.8 Search record
arXiv (13 queries), INSPIRE cited-by lists of 8 papers (1912.08478, 2204.09891, 1710.02422, 2401.02003, 2505.20766, 2609.04723, 2609.15107, 2609.23357), Zenodo (8 queries; one failed, several returned only irrelevant records), GitHub repositories and issues, web searches with the word alphaXiv (nothing found there). Newest related items: 2612.00742 (extension principle for Yang–Mills, Hölder data), 2609.33168 (charged naked singularities). I found no statement of Theorem A for ⟨a⟩ > 1/3. The idea is close to Li 2508.07655 and to Cicortas, so I claim only a small addition.

## 3. The general theorem and its ingredients

3.1 **Target.** Let 𝒞 be a class of naked singularities. For each member there is a finite-dimensional space of smooth perturbations such that every nonzero member gives a trapped surface in the past of the future light cone of O.
- **As stated, with smooth perturbations, for a general class, no method is known.** Larson–Penston collapse is a warning: the numerical counts find no growing spherical mode for smooth fluid data (PROPERTIES.md 3.2.4). Trapping is proved there only with an added field or shear of class C^α.

3.2 **Realistic version (Statement G).** Assume:
- (G1) O has a past cone N that is regular before O, with spherical sections, and all scale-invariant quantities on N and in a collar outside N are bounded, with enough angular derivatives.
- (G2) The blueshift B(t) = ∫ r[abs(χ̲̂)² + Ric(L̲,L̲)] satisfies B ≥ ct − C along the generators, for some c > 0.
Then for some α > 0 there are exterior perturbations of the shear, of size (v−V)₊^α, that give trapped surfaces accumulating at O.
- Status. N spherical: CITED for the C⁰ class (Li–Liu, without (G1) and (G2)); for exponents near the threshold and k² < 1/3 (Li–Li). N nearly round, scalar field: CITED (An–Wu). Vacuum, special seeds: CLAIMED (Zhou). General: CONJECTURE.

3.3 **Ingredient (a): geometry near a first singularity.** Without symmetry I know no theorem that gives (G1) for an arbitrary singularity. It is not even known that the boundary contains a point with a regular past cone. The Belinskii–Khalatnikov–Lifshitz picture is heuristic. It describes spacelike singularities and not a first point at zero radius. Stability results near Kerr describe the interior of black holes, which form after a trapped surface. STEP4.md 5.2 and 5.3 reach the same conclusion. **This is the first missing step.**

3.4 **Ingredient (b): blueshift as a dichotomy.**
- 3.4.1 In spherical symmetry: O is singular if and only if μ does not tend to 0 on N, and then γ = ∞. This is the dichotomy (CITED, 2.1).
- 3.4.2 Without symmetry, one half exists. In the gauge trχ̲ = −2/r the incoming Raychaudhuri equation gives ∂_t log Ω² = −(source of B). So B = ∞ gives Ω → 0 on N, and the outgoing focusing is multiplied by Ω^{−2}. An's Remark 7 notes that his two inputs (Ω → 0 and a positive rate) also hold for the vacuum solutions.
- 3.4.3 The other half, "B < ∞ implies that O is regular", is open. In vacuum it would be a regularity theorem at critical scaling. CONJECTURE.
- 3.4.4 B depends on the generator. The dichotomy can fail in the sense that B is infinite for some directions only. For the vacuum solutions the shear is small on a set of directions of small area, and the generators wind around N.

3.5 **Ingredient (c): the criterion at a sequence of scales.** This part works. Li–Liu apply their criterion at u₀,ₙ → 0. The angular step (deform the sphere, solve an elliptic inequality) is local in ω and is available: Klainerman–Luk–Rodnianski 1302.5951, An, An–Wu.

3.6 **Ingredient (d): regularity.**
- 3.6.1 A jump is not essential. Size v^α with α < e is sufficient in the settings of Section 4.
- 3.6.2 The reason is one line. On N, r∂_vφ or rΩχ̂ is carried unchanged, ∂_v r ~ e^{−γ}, and one self-similar unit of v is e^{γ−t}. So a perturbation v^α has the relative size exp(γ − α(t−γ)) at that scale. It grows exactly for α < e.
- 3.6.3 Exterior smooth perturbations have α = ∞ and are not amplified. This agrees with Remark 1.5 of 1912.08478.
- 3.6.4 **What replaces the jump for smooth data** is an interior growing mode. Such a mode is smooth across N. Its Taylor coefficients at N are tied to the interior.
- 3.6.5 A side remark on spaces. In C^j for r∂_vφ, the rough part of the linear flow has the rate ⟨a⟩ − j(1−⟨a⟩). So a stable manifold of finite codimension around solution n can exist only in spaces with j ≥ e: j ≥ 1, 2, 4 for n = 1, 2, 3. FORMAL.

## 4. What our results add

### 4.1 Setting
Double null coordinates, v = 0 on N, r = e^{−t} on N, λ = ∂_v r, λ = 1 on the initial cone t = t₀. Put w = r∂_vφ, θ = w/λ, ν = −∂_t r at fixed v, ζ = −r∂_tφ/ν, σ = log(r e^t). The equations are
 (4.1) ∂_t log λ = −aν/r, ∂_v log ν = aλ/r, ∂_t w = λζν/r,
 (4.2) ∂_v ζ = −(λ/r)(θ + aζ), ∂_v a = (λ/r)(1+a)(θ² − a), 2∂_v m = (1−μ)θ²λ.
The first cone gives a(t), θ₀(t), ζ₀(t) on N.

### 4.2 Theorem A [PROVED; input: the criterion of 1991 as quoted in Christodoulou 1999, Theorem*]
Assume for a spherical solution (the background):
- (A1) a, θ₀, ζ₀ are bounded on N for t ≥ t₀, and γ(t) = ∫a.
- (A2) (t−γ(t)) − (t′−γ(t′)) ≥ c(t−t′) − C for t ≥ t′ ≥ t₀, with c > 0.
- (A3) The background exists for 0 ≤ σ ≤ σ₀, t ≥ t₀, and θ is bounded there.
Let α > 0 with sup_t [γ − α(t−γ)] = ∞. Let f(v) = 0 for v ≤ 0, and c₁v^α ≤ abs(f) ≤ C₁v^α with a fixed sign for small v > 0. Add f to w on the initial cone. Then the new solution has trapped spheres on rays v_n → 0, and they accumulate at O.

*Proof.* Suppose there are no trapped or marginal spheres for 0 ≤ v ≤ v̄. Index 1 is the new solution, 2 the background, Δ the difference.
1. *Bound from no trapping.* The criterion fails for each pair of spheres on N and on a ray v. So 2(m₁−m)/r ≤ Cσ log(1/σ) for small σ. By (A1), 1−μ₁ is bounded below for small σ. So ∫₀^σθ₁² ≤ Cσ log(1/σ), a₁ − a = O(σ log(1/σ)), ν/r = 1 + O(σ), and ζ₁ is bounded.
2. *Scales.* So λ_i = e^{−γ}(1+o(1)) and σ ≈ v e^{t−γ}. By (A2), σ grows exponentially in t at fixed v, up to constants. Put L = v^α e^γ = Aσ^α, A = exp(γ − α(t−γ)).
3. *Bootstrap.* Assume abs(Δw) ≤ 2C₁v^α and ℓ = abs(Δlog λ) ≤ 1. Then abs(Δθ) ≤ C(L+ℓ) and abs(θ₁) ≤ C(1+L+ℓ). Integrate (4.2) in σ: abs(Δa) + abs(Δζ) + abs(Δlog ν) ≤ Cσ(L+L²) + Cσ log(1/σ) sup ℓ. Integrate the first equation of (4.1) in t. By step 2 the integrals are bounded by their value at the last t: ℓ ≤ Cσ(L+L²).
4. *Transport.* ∂_tΔw = Δ(λζν/r) = O(e^{−γ}σ(L+L²)). Since e^{−γ}L = v^α is constant in t, abs(Δw − f) ≤ Cv^ασ(1+L). So the bootstrap closes where σL² and σ log(1/σ) are small.
5. *Contradiction.* Choose t_n with A_n = A(t_n) → ∞, and σ_n = A_n^{−s} with 2/(2α+1) < s < 1/α. Then σ_nL_n² → 0 and L_n = A_n^{1−αs}, so L_n² is much larger than log(1/σ_n). By step 4, abs(θ₁) ≥ cL_n for σ_n/2 ≤ σ ≤ σ_n. So ∫θ₁² ≥ cσ_nL_n². This contradicts step 1. So a trapped or marginal sphere exists on some ray v ≤ v_n, where v_n is the ray through σ_n, and v_n → 0. Just after a marginal sphere the sphere is trapped, since ∂_u(r∂_v r) < 0. For fixed t, small v is untrapped. So these spheres tend to O. ∎

- 4.2.1 *Echoing or self-similar cones.* a is periodic with 0 < ⟨a⟩ < 1. Then (A1) and (A2) hold, and the condition on α is α < e. If the background is smooth across N, (A3) holds by periodicity.
- 4.2.2 *Check against known results.* For the self-similar family, e = k²/(1−k²). This is Li's exterior theorem (2508.07655, Theorem 1.2).
- 4.2.3 *Codimension.* Take 0 < α₁ < … < α_M < e and the span of the functions v₊^{α_j}, cut off for large v. Each nonzero element satisfies the hypothesis with its smallest exponent. So each such background has an M-dimensional space of perturbations whose nonzero members all trap, for every M. If two backgrounds d ≠ d′ both satisfy (A1) to (A3) and have no trapped spheres near O, then d + span and d′ + span are disjoint: otherwise d′ − d is a nonzero element of the span. PROVED.
- 4.2.4 *Null infinity.* For asymptotically flat spherical data the result is a black hole with complete null infinity (CITED: Christodoulou 1991 and 1999; Dafermos gr-qc/0403032).
- 4.2.5 *Numerical test* (`route_trap/cone_growth.py`; cone with constant a = 0.65, e = 1.857; region σ ≤ 0.05; the background alone has max a = 0.68 there).

| α | rate expected | rate measured | result, both signs |
|---|---|---|---|
| 0.5 | 0.475 | not measured | trapped at t = 6.9, 5.1 |
| 1.1 | 0.265 | 0.26503 | trapped at t = 19.5, 16.2 |
| 1.5 | 0.125 | 0.12503 | trapped at t = 51.2, 44.6 |
| 2.2 | −0.120 | −0.109 | no trapped sphere up to t = 70 |
| 3.0 | −0.400 | too small to measure | no trapped sphere up to t = 70 |

 "Trapped" means that a exceeds 200. One grid (2400 points). The background with a = 0.65 has its own horizon farther out, at σ about 0.13. So this tests the mechanism near N and not a naked background. The echoing cones were not run.

### 4.3 Values for the echoing solutions

| n | ⟨a⟩ | e | class of φ after the perturbation | Sobolev class of the change on a slice |
|---|---|---|---|---|
| 1 | 0.386145 | 0.629 | C^{1,β}, β < 0.629 | H^s, s < 2.13 |
| 2 | 0.661013 | 1.950 | **C^{2,β}, β < 0.950** | s < 3.45 |
| 3 | 0.767682 | 3.304 | **C^{4,β}, β < 0.304** | s < 4.80 |
| 4 (candidate) | 0.8242 | 4.69 | C^{5,β}, β < 0.69 | s < 6.19 |

- 4.3.1 If ⟨a⟩ → 1 along the sequence, as THIRD.md 1.6 suggests, then for every j some echoing solution has C^j exterior instability. CONJECTURE.
- 4.3.2 This answers the question of Li–Li–Zhu Remark 1.4 at the C² level for a scalar perturbation, on condition that solution 2 exists. For solution 1 (the known threshold solution) the C² question stays open for exterior perturbations. There the growing mode gives smooth perturbations.

### 4.4 Corollary B: open sets without symmetry [PROVED, given the solution and Cauchy stability]
Let d* be asymptotically flat data of echoing solution n ≥ 2 on a slice before O, and 5/2 < s < 3/2 + e. For each ρ > 0, let T_ρ be the set of H^s data (no symmetry) whose development has a closed trapped surface within the region that corresponds to distance ρ from O. Then d* is in the closure of the interior of T_ρ. The interior contains C^∞ data.
- *Proof.* Theorem A gives spherical data d_j → d* in H^s with a strictly trapped sphere S_j. The past of S_j down to the slice is compact and does not contain O. Local well-posedness for s > 5/2 gives a neighborhood of d_j in which the solution exists up to there and S_j stays trapped. Smooth data are dense. ∎
- For n = 1 the threshold 3/2 + 0.63 = 2.13 is below 5/2, so this argument does not apply. There the same corollary follows in smooth norms from a spherical growing mode with trapping on one side (claimed by Kuang and others, ANALYTIC.md 6.4).
- *Limit.* This does not show that naked data near d* are nowhere dense. The radii tend to zero.

### 4.5 Which mechanism applies to which background

| background | Li–Liu (shear, C⁰) | Theorem A (spherical) | An or Li–Li as printed | spherical growing mode gives a trapped surface? |
|---|---|---|---|---|
| self-similar family, k² < 1/3 | yes | yes, α < k²/(1−k²) | yes | growing mode is not smooth at N (step4/STEP4.md 2.4) |
| echoing 1 | yes | yes, α < 0.63 | **no**: ⟨a⟩ > 1/3 | yes on one side; claimed by others |
| echoing n ≥ 2 | yes | yes, α < e | no | unknown: with 2n−1 modes the end states are not classified |
| weak echoing interiors | yes, if μ not → 0 | yes, e ≈ ⟨a⟩ small, given (A3) | not checked | growing direction explicit; the end state is not proved |

- 4.5.1 *The number 1/3 in Li–Li.* Their Theorem 8.1 needs c₁(a/ε)^{(1+p)/(1−p)} ≤ a² for a large constant a, their (8.5). This needs p ≤ 1/3. In their proof the existence region is limited by δ abs(u₁)^{p−1}a ≤ ε, that is σA ≤ ε. Theorem A needs only that σL and σL² are bounded suitably, with L = Aσ^α. For p > 1/3 the two conditions differ. So the restriction appears to come from the form of the estimate and not from the mechanism. FORMAL.
- 4.5.2 Their hypothesis (3.2) is a pointwise lower bound of ζ₀². For an echoing solution ζ₀ has zeros. Only the integrated bound (3.3) holds, with a constant. I do not know if (3.2) is used elsewhere in their proof.
- 4.5.3 *Does non-spherical freedom only help?* For exterior perturbations: yes at leading order, because the shear enters the Raychaudhuri equation as −abs(χ̂)² and has the same exponent. For interior perturbations: no. Extra growing modes with ℓ ≥ 2 can exist (STEP4.md 2.3), and a mode with ℓ ≥ 2 has no sign that favors trapping.

### 4.6 Conditional Theorem C (the target of the next step)
Let N be the past cone of a spherical echoing solution that is smooth across N, with 0 < ⟨a⟩ < 1. Let ψ_AB(ω) be a smooth trace-free tensor, not identically zero, and 0 < α < e. Add the shear χ̂ = ε v₊^α ψ on one outgoing cone. Then for each ε ≠ 0 there are closed trapped surfaces that accumulate at O.
- For n ≥ 2 the metric perturbation is C^{2,β}. This would be the first C² instability by gravitational waves. CONJECTURE at present.
- *What is needed.* (i) Existence up to σL² ~ large constant, with σL small, for p = ⟨a⟩ up to 1; (ii) periodic coefficients in place of constant ones; (iii) the angular step for ψ with zeros (every smooth trace-free ψ on S² has zeros), as in An or Li–Li Theorem 1.3.
- *Remark.* After (i), the trapped sphere needs σL² ~ C. This is the scale-critical size of An–Luk.

## 5. Obstacles

5.1 **Vacuum solutions of Rodnianski–Shlapentokh-Rothman.**
- Blueshift: Ω̂² ~ (−u)^{2κ}, so B = 2κt + O(1), infinite but slow, κ ~ ε². With 3.6.2 the expected threshold exponent is 2κ/(1−2κ), very small. FORMAL. So a perturbation of the shear can be only C^{small}, the same class as the background.
- Not covered by any refereed instability theorem. An's Remark 7 says only that his method may extend.
- Two extra difficulties: the generators rotate over the sphere, so an angular pulse does not stay at one angle; and near directions with small incoming shear the rate is small. Zhou treats the first by a source of the shift flow, and excludes other seeds.
- Smooth or C² naked singularities in vacuum are not known to exist. So a smooth theorem has no vacuum example at present.

5.2 **No self-similar limit.** Li–Liu needs no limit when N is spherical. Without spherical symmetry of N every published proof needs scale-invariant bounds on N. I know no theorem that gives them. If B grows slower than every multiple of t, then e = 0 and no Hölder perturbation is amplified enough. Only C⁰ or bounded variation statements remain.

5.3 **The steering mechanism of STAR4.md.**
- Exterior perturbations near O: it does not act. All added waves move along one family of generators next to N. Deflection is an error term of relative size σL, which is small in the region used. This is the situation of STAR4.md 5.2.11.
- Interior perturbations: near O the deviation is small until it leaves the neighborhood of the background. The direction of exit is fixed by the coefficients of the growing modes. Steering can act only after the exit, or between distant parts of the data.
- So it is a global obstacle. It refutes amplitude ordering, and this route does not use amplitude ordering. FORMAL.
- The rotation of generators in the vacuum solutions is a local relative of it. It moves the pulse but does not cancel it.

5.4 **From trapped surface to censorship.** Outside symmetry it is not known that a trapped surface gives complete null infinity (Li–Li–Zhu, Introduction; Li–Liu, footnote to Remark 1.1). Another naked singularity can form elsewhere. The route addresses Christodoulou's local trapped surface conjecture (quoted in Li–Liu, Section 1.1), not weak censorship.

5.5 **Fixed data on N.** All exterior theorems keep the interior. So their thinness is relative to one N, in the space of exterior data. For genericity in the full space one needs the estimate for all nearby cones N. Li's interior method (vary the cone N₁ → N) is the only published step in this direction.

## 6. Verdict

6.1 **What the route can give next.**

| statement | my probability of a proof |
|---|---|
| Theorem A survives a second reader | 88 % |
| Theorem C, α < e, for a spherical echoing cone (existence of the background as hypothesis) | 65 % |
| Theorem C for cones N close to spherical, with An–Wu's iteration | 40 % |
| Statement G for all N with (G1) and (G2), some α > 0, scalar field or vacuum | 15 % |
| Smooth non-spherical perturbations of the threshold solution: open cone of trapped data at d* | 40 %, as a computer-assisted project; competitors work on it |

6.2 **What it cannot give.**

| statement | my probability from this route |
|---|---|
| Smooth instability by exterior perturbations | 0 (3.6.3) |
| (G1) for an arbitrary first singularity | below 1 % |
| "B < ∞ implies regular" in vacuum without symmetry | 2 % |
| Every smooth naked singularity without symmetry is destroyed by smooth perturbations | below 1 % |
| Full weak censorship | below 0.5 % |

6.3 **Best first problem.** Prove Theorem C for ⟨a⟩ > 1/3, for shear perturbations of a spherical cone with constant or periodic a.
- *Step 1.* Rewrite the existence theorem of Li–Li with the smallness condition σL ≤ ε in place of σA ≤ ε, and L ≤ C/ε. Test it first on the transport equation for Ωχ̂ and on the Raychaudhuri equation, as in Section 4.2.
- *Step 2.* Replace the pointwise bound (3.2) there by the integrated bound.
- *Why this one.* It has a sharp exponent, a spherical proof of the mechanism, a published framework that is close, and a new conclusion: C² gravitational perturbations.
- *Weak point.* Its interest depends on solution 2, which is anticipated by others (SECOND.md) and has no existence proof. The theorem should be stated for a class of cones. A concrete example with a proof is then still missing for ⟨a⟩ > 1/2 and a naked exterior.

6.4 **Cheap check before that.** Run `cone_growth.py` with the periodic cone data of echoing solution 2 and α = 1.5 and 2.5. Expected: trapping for the first and none for the second. This needs the periodic exterior in place of the constant one.

## 7. Not checked
- 7.1 Section 4.2 has no second reader. Read first: step 3 (the integral of θ₁² with L², and the Gronwall step for ℓ), and step 1 for a cone with μ < 1 but not small.
- 7.2 The criterion of 1991 is used as quoted in the 1999 paper. The original was not opened. In step 1 it is applied on each outgoing cone, not only on the initial one, as in Christodoulou 1999, (2.12).
- 7.3 Proofs of all cited theorems. Abstract only: 2211.15742, 2612.15843, 2611.34283, 2612.00742, 2609.33168. UNVERIFIED for their proofs: all AI-produced texts. Singh 2402.00062: only through the survey.
- 7.4 An–Wu's exponent κ/2 and the threshold κ/(1−κ) (for Ω² ~ (−u)^κ) differ because their existence region stops at v about (−u)^{1+small}. This is my reading. The same loss may be present in Li–Liu.
- 7.5 In 4.4 the characteristic data are transferred to a spacelike slice. The regularity count is for a term v₊^{1+α} in φ and for metric changes that are not worse.
- 7.6 The downloads were deleted.

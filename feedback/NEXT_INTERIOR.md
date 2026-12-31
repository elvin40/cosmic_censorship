# Next steps after the nonlinear stability theorem for solution 1 (2026-12-30)

> **Referee note (2026-12-30, REVIEW_NEXT_INTERIOR.md; given INTERIOR_PROOF.md).** Theorem A survives as a LOCAL statement conditional on one physical spherical growing mode: split the modes at |z| > 1 (no decay rate in the definition of the set; the example ρ = 0.6 misses slowly converging solutions), data need k+2 derivatives, "at most once per line" holds only in the small ball and for small symmetry parameters, the short form "noise with a component along Y" is wrong for general measures (correct: Y-component with atomless conditional law, or Gaussian noise). Theorem B correct given its hypotheses. Theorem C: trapped side and threshold correct with repair; regular side has a GAP (Section 4.5 step 2: the domain of dependence leaves the controlled ball; regularity holds only on a ball whose margin shrinks like |p − p*|^0.23). The linear-program claim is wrong as stated: rate 0.636 between grid points, not 0.789; a finer rerun gives about 0.756. Lines 0.3, 1.2, 5.5 must be weakened. Tunguz (Zenodo 25686155) is missing from the sources; Hernanz leaves the two-sided picture open (INPUTS_YU.md).

**Everything in this file is conditional on the theorem of INTERIOR_PROOF.md (Theorems 1 to 5 there).** I took that text as given and did not referee it. One author, one session, no second reader. Scripts: `next_interior/`.

**Labels.** PROVED: the argument is written here, given INTERIOR_PROOF.md. CONDITIONAL: also needs the named hypothesis. FORMAL: steps are missing. NUMERICAL: no error bounds. Section numbers with "IP" refer to INTERIOR_PROOF.md.

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | **Theorem A.** Data without symmetry near solution 1, k ≥ 6. The data whose solution converges to solution 1 form a closed set. Each line parallel to the spherical growing mode Y meets it at most once. So almost every small perturbation avoids it, also for C^∞ noise. No mode count is needed | PROVED, given (Y): one physical growing mode exists |
| 0.2 | **Theorem B.** Near solution 1, every datum off the threshold set leaves along one of two spherically symmetric solutions, at the rate of Y | CONDITIONAL on (M′), (G) |
| 0.3 | **Theorem C.** A full neighborhood of solution 1 in the local data is the union of three sets: data with a trapped surface, data with a regular domain of dependence, and one Lipschitz hypersurface. The trapped surface has area radius comparable to abs(p−p\*)^{0.374} | CONDITIONAL on (M′), (G), (U) |
| 0.4 | The equation for angular number l has an exact form on a flat half plane with a repulsive potential. A single vector field gives a quantity that decreases along all null geodesics in the past cone | equation PROVED; vector field NUMERICAL |
| 0.5 | No explicit l₀ was obtained. The first failing line is 6.4 | – |

- 0.6 (U) concerns spherically symmetric solutions only. Kuang and Matuzas claim it (computer-assisted, not refereed).
- 0.7 **Plain meaning.** Theorem A says that the naked singularity of Choptuik type is an exception also without symmetry: a small random disturbance removes it with probability one. Theorem C describes what happens instead: a trapped surface on one side, no singularity in the local region on the other side. Both are local. Neither is weak cosmic censorship.

---

## 1. The candidate directions

### 1.1 Direction 1: codimension exactly one (prove (M′))
- **Statement.** (M′) of IP 7.1.
- **What must be true?** (a) An explicit l₀. (b) No multiplier modulo gauge with abs(z) ≥ e^{−Kc₀} for each l ≤ l₀, l ≥ 1, both parities. (c) A sharp count for l = 0. (d) A statement that smooth eigenfunctions belong to the class of functions used by the computer.
- **What would it imply?** Theorem 4, and Theorems B and C below without this hypothesis. It is the only non-spherical hypothesis in Theorem C.
- **First obstacle.** The explicit high-frequency constant (6.4). After it, polar l = 2, with abs(z) = 0.970.
- **Prior work.** Martín-García–Gundlach gr-qc/9809059 (numerical, all l "strongly" indicated). Gonçalves, Zenodo 24845615 (polar l = 2, abs(z) ≥ 1, under stated assumptions). Weissenbacher–Koch–Donninger 2503.02632 is the model proof for wave maps.
- **Difficulty** high. **Probability in one focused effort:** test field, all l ≥ 1: 30 %. Full (M′): 12 %.
- *Remark.* For Theorems 4, B, C the size of c₀ does not matter. So exclusion of abs(z) ≥ 1 is sufficient for each l ≤ l₀, provided IP Theorem 2 supplies discreteness. This is easier than the table of IP 7.3 suggests.

### 1.2 Direction 2: the two sides of the stable set
- **Statement.** Theorems B and C.
- **What must be true?** (M′), (G), and the fate (U) of one compact family of spherically symmetric solutions.
- **What would it imply?** A complete local description of an open set of data without symmetry. The exceptional set has codimension one. This is local weak censorship near solution 1, except for the last step from "trapped surface" to "complete null infinity".
- **First obstacle.** (M′). The argument itself is written in Section 4.
- **Prior work.** Spherical: Kuang (physics-commons issue 8444), Matuzas (Zenodo 25566023), Hernanz (GitHub). Without symmetry: Gundlach gr-qc/9710066 gives a linear argument for a fluid with p = ρ/3. I found no nonlinear theorem. Close analogs from this week: Zenodo 25756690 (Larson–Penston without symmetry, codimension 5, direction of the first exit) and Zenodo 25756595 (wave maps, two sides, corotational).
- **Difficulty** medium. **Probability** that the conditional theorem survives a referee: 80 %.

### 1.3 Direction 3: exterior noise, existence statement (E)
- **Statement.** (E) of CONE_GENERAL.md 4.1 for the cones of IP Theorem 5.
- **What must be true?** Bounds for n angular derivatives, a restart on later cones, and coefficients that are periodic in t instead of constant.
- **What would it imply?** For every datum on the threshold set, rough exterior shear noise (exponent below 0.629) gives trapped surfaces that accumulate at the singular point.
- **First obstacle.** The bootstrap of An–Wu 2609.04723 bounds five derivatives of the remainder only. LILIU_HIGHER.md does the same work for round cones.
- **An advantage of Theorem 5.** The cone converges to a round cone at rate e^{−ct}. So all differences from the round case are integrable in t. One can write the non-round terms as sources with a factor εe^{−ct} in the LILIU_HIGHER.md scheme, and does not need the general class of An–Wu. FORMAL.
- **Value.** Smaller than I expected. Theorem A already removes the threshold set for almost every perturbation, with smooth noise and without (E). (E) adds two facts: the interior can stay fixed, and the outcome is a trapped surface.
- **Difficulty** medium, long. **Probability:** 40 %.

### 1.4 Direction 4: random data on a full slice
- **Statement.** For almost every small perturbation of threshold data, there is no naked singularity of the type of solution 1.
- **What must be true?** Only (Y). The stopping time of WCC.md Section 3.8 is not needed, because the growing mode acts inside the cone.
- **What would it imply?** Non-genericity of this type of naked singularity without symmetry, in C^∞ as well as in H^k. WCC.md 3.7.1 says that smooth *exterior* noise excludes no known singularity. Interior noise does.
- **What is missing for "no naked singularity at all" near solution 1?** Exactly Theorem C, that is, (M′) and (U).
- **State:** Theorem A, Section 3. **Probability** that it survives: 85 %, given IP.

### 1.5 Direction 5: asymptotically flat data and global statements
- **Statement.** An open set of asymptotically flat data near a spherical threshold datum has the structure of Theorem C, and the regular side is complete.
- **What must be true?** (a) An asymptotically flat spherical extension of the slice of solution 1. (b) Fast decay of the spherical solutions on the regular side, then Luk–Oh 2108.13379. (c) On the trapped side: stability of the collapse exterior for the Einstein–scalar system.
- **What would it imply?** With (a), (b): for each regular spherical datum near the threshold, a neighborhood without symmetry with complete null infinity. With (c): weak censorship on an open set except a hypersurface.
- **First obstacle.** (c). Outside symmetry, "trapped surface implies complete null infinity" is unknown (Li–Li–Zhu 2609.23357). The Kerr theorems are for vacuum. An–He 2505.11399 is a vacuum model of the needed argument.
- Also, (b) gives a neighborhood whose size can tend to zero at the threshold. A uniform version needs estimates over many scales.
- **Probability:** (a) 90 %; (b), not uniform, 65 %; (b), uniform, 15 %; (c) 4 %.

### 1.6 Direction 6: other backgrounds
- *Solutions 2 and 3.* **What must be true?** Existence (open; RIGOR.md), and a nontrapping statement. The function j of IP 3.1 is negative at some points: minimum −0.142 and −0.233 (INTERIOR.md, NUMERICAL). So the convexity proof of IP Theorem 1 fails. ROUTE_NEAR.md 4.5 finds no trapped geodesic. A proof must integrate the geodesic flow over a compact phase space with ball arithmetic, or find an escape function as in 6.3. **What would it imply?** Finite codimension for k > 3/2+3κ/(1−κ) = 7.35 and 11.4 (κ = 0.661, 0.768). The codimension for solution 2 is at least 157 (NUMERICAL). Theorem A needs only one growing mode, so it extends at once. **Probability:** 30 % for solution 2.
- *Christodoulou's solutions and vacuum.* The regularity of the background at the cone and the threshold are linked. For scalar rate κ, the past cone carries the term abs(v)^{1+κ/(1−κ)} in the metric or in rφ. This is in H^s exactly for s < 3/2+κ/(1−κ). This number is the scalar threshold s_k = 0 of IP 3.3. [PROVED as arithmetic.] The reason is that a self-similar background is itself a conormal function with rate 0. The bound γ ≤ 2κ′/(1−2κ′) in Rodnianski–Shlapentokh-Rothman, Remark 3.2, is the same number with κ = 2κ′.
 - So for these backgrounds, perturbations in the regularity class of the background are at the borderline and are not covered. Smoother perturbations are above the scalar threshold, but the coefficients are not smooth there. The proof of IP 3.4 needs coefficients in C^k. The analog must use conormal spaces: tangential derivatives plus a finite number of transversal derivatives of the difference. FORMAL.
 - The system threshold contains 3κ and not κ. This comes from the components (𝓛,𝓛) in the wave gauge. I expect that these are gauge effects, but this is not proved.
 - **Probability:** 15 % (Christodoulou, small k), 7 % (vacuum).

### 1.7 Direction 7: explicit ε₀ and D
- **What must be true?** Propositions 3.3 and (5.9) of IP with constants. **What would it imply?** A statement on given data, and a check that numerical threshold data enter the neighborhood. **First obstacle:** the same as 6.4. **Probability:** 8 %. Low value until (M′) is proved.

### 1.8 Added directions
- **1.8.1 Verify (U) and (Y) independently.** (Y) is a statement on one eigenvalue. (U) needs one spherical solution on each side over a fundamental domain of the half-period map. The unrefereed programs exist. **What would it imply?** Theorem A without any unrefereed input except IP. Existence of Y with abs(z) > 1 is much less than a mode count. **Probability:** 65 %. Low cost.
- **1.8.2 Large deformation.** Compute the cubic coefficients of the polar l = 2 mode (ROUTE_NEAR.md 6.2.2). They estimate the size of ε₀. A new threshold solution without symmetry could exist outside the neighborhood. NUMERICAL project. **Probability** of a clear answer: 50 %. No proof value.
- **1.8.3 Dependence on the coordinates in Theorem A.** Replace the finite family of coordinates by all wave coordinates (3.4.3). **Probability:** 55 %.

### 1.9 Search for prior work, today
About 42 searches: arXiv 16 keyword queries; Zenodo 6 queries and 4 records; GitHub 8 (repositories, issues, code); Physics Commons 5 and one issue read; Hexagon 1; web 2. Result: no nonlinear theorem on the interior of solution 1 without symmetry, no two-sided threshold theorem without symmetry for Einstein–scalar, and no measure or shy statement for this case. The closest items are in 1.2. One session is not enough for a claim of novelty, and I make none.

---

## 2. Ranking

Value: my judgment of the use for weak cosmic censorship, 0 to 10. Probability: one focused effort, given IP.

| rank | step | value | probability | product | state |
|---|---|---|---|---|---|
| 1 | Theorem A: almost every perturbation, no mode count (1.4) | 6 | 0.85 | 5.1 | **written, Section 3** |
| 2 | Theorems B, C: three-set description, conditional (1.2) | 6 | 0.80 | 4.8 | **written, Section 4** |
| 3 | Independent check of (Y) and (U) (1.8.1) | 5 | 0.65 | 3.3 | next |
| 4 | Asymptotically flat extension, regular side by Luk–Oh, not uniform (1.5 a, b) | 4 | 0.60 | 2.4 | Section 5, partly |
| 5 | Test field, all l: explicit l₀ and a computation (1.1) | 5 | 0.30 | 1.5 | Section 6, first part |
| 6 | (E) for the cones of Theorem 5 (1.3) | 3.5 | 0.40 | 1.4 | open |
| 7 | (M′) complete (1.1) | 9 | 0.12 | 1.1 | open; the largest gain |
| 8 | Finite codimension for solution 2 (1.6) | 3 | 0.30 | 0.9 | open |
| 9 | Self-similar and vacuum backgrounds (1.6) | 6 | 0.10 | 0.6 | open |
| 10 | Trapped side: complete null infinity with scalar field (1.5 c) | 10 | 0.04 | 0.4 | open |
| 11 | Explicit constants (1.7) | 2 | 0.08 | 0.2 | open |

### 2.1 Recommended sequence
From the local theorem to an open set of data around the spherical threshold:
1. Referee IP, then Theorem A. Check (Y).
2. Referee Theorems B and C. Check (U). Now one non-spherical hypothesis is left: (M′).
3. Explicit l₀ for the test field. Then the axial sector (same scalar equation with another potential). Then the polar sector.
4. Computer-assisted exclusion for l ≤ l₀. Now Theorem C has no unproved non-spherical input: **an open set of local data, a hypersurface, trapped on one side, regular on the other.**
5. Asymptotically flat data (Section 5) and Luk–Oh on the regular side. Now the statement is about an open set of asymptotically flat data near the spherical threshold.
6. The trapped side needs a new theorem on the collapse exterior with a scalar field. I do not expect this from the present method.

---

## 3. Theorem A: almost every perturbation

### 3.1 Setting
k ≥ 6. ρ, E, P, D, Z^k, Ψ, Π, Φ, F = Φ^{n₀}, Σ = S^{n₀}, r = ρ^{n₀} as in IP Section 5, with ρ > e^{Ks_{k−2}} (for example ρ = 0.6 for k = 6). B′ is a ball slightly larger than B.

- **(Y)** *In spherical symmetry the linearized flow has a mode, smooth up to ξ₁′, with half-period multiplier z_Y, abs(z_Y) > 1, that is not a sum of a residual gauge mode and multiples of 𝖲, 𝖢.*
 Known numerically (abs(z_Y) = 100.15, rate λ_Y = 2.67408). Claimed by Gonçalves (Zenodo 25547669), Hernanz, Matuzas, and Kuang (computer-assisted, not refereed).
- *Position in Z.* The gauge elements form a closed S-invariant subspace 𝒢 of Z. If the mode is given in another gauge, bring it to the gauge V = 0. It is then an eigenvector of S on Z/𝒢. Let P_Y be the spectral projection at z_Y. It commutes with Z → Z/𝒢. So P_Y of the mode is an element of E outside 𝒢+span(𝖲,𝖢). Call it Y. It is smooth (IP Theorem 2). Average over rotations: Y is spherically symmetric.
- *Basis.* G₁,…,G_m: a basis of span(𝖲, 𝖢, residual gauge modes in E). Parameters θ = (v,σ,c_φ) ∈ ℝ^m as in IP 7.2. Y, G₁,…,G_m are linearly independent in E. Other physical modes in E are permitted.
- *Coordinates.* For a datum x near 0 in X^{k+2}(B′) with 𝒞(x) = 0, let u₀(θ;x) ∈ X^k be the data after the change of coordinates F_v, the scaling e^{−2σ}, and the shift c_φ (IP 7.2, steps 2 and 3).
- *The set.* Fix C′. 𝒮(ε) = the set of x with ‖x‖_{X^{k+2}} ≤ ε, for which there is θ, abs(θ) ≤ C′ε, with ‖Φⁿ(u₀(θ;x))‖_{X^k} ≤ C′ερⁿ for all n ≥ 0. These are the data that converge to (λ²g₁, φ₁+c) near O, with the singular point permitted to move. It contains the solutions of IP Theorem 4.

### 3.2 Lemma 1 (dependence on the parameters) [PROVED]
*Let x, x′ have norm ≤ ε in X^{k+2}(B′), abs(θ), abs(θ′) ≤ Cε. Put d₀ = u₀(θ;x)−u₀(θ′;x′). Then in X^{k−1}(B)*
 (3.1) d₀ = (x−x′)|_B + Σ(θ−θ′)_iG_i + e, ‖e‖_{X^{k−1}} ≤ Cε(abs(θ−θ′)+‖x−x′‖_{X^{k+1}(B′)}).

*(G_i with the sign and factor of IP 7.2 step 3.)*
*Proof.* Let g be the solution of x. It is O(ε)-close to g₁ in H^{k+2} of space-time, and F_v is O(ε)-close to the identity in H^{k+2}.
1. *Derivative in v.* ∂_{v_i}[(F_v)_*g] = −𝓛_{Ẇ}((F_v)_*g), Ẇ = (∂_{v_i}F_v)∘F_v^{−1}. ∂_{v_i}F_v solves the linearized wave map equation, whose coefficients are O(ε)-close to those at (g₁,id) in H^{k+1}. So Ẇ = −W_i+O(ε) in H^{k+1}. Also (F_v)_*g = g₁+O(ε) in H^{k+1}. So the derivative is 𝓛_{W_i}g₁+O(ε) in H^k of space-time. Its trace is in H^{k−1/2}×H^{k−3/2} ⊂ X^{k−1}. The same holds for φ. The derivatives in σ and c_φ are explicit.
2. *Dependence on x.* For fixed θ, the difference of two solutions solves a linear system with coefficients bounded in H^{k+2}. So it is bounded in H^{k+1} by ‖x−x′‖_{X^{k+1}}, and it differs from the solution of the system linearized at 0 by O(ε) times this. The difference of the maps F_v for g and g′ is O(ε)‖x−x′‖, because for θ = 0 both are the identity and abs(θ) ≤ Cε. Composition costs one derivative. ∎

### 3.3 Lemma 2 (two converging solutions) [PROVED in IP 5.5]
*There are ν₀ > 0 and, for each ν ≤ ν₀, an ε₁(ν) such that: if u, u′ satisfy the constraints and ‖Φⁿu‖_k, ‖Φⁿu′‖_k ≤ C′ερⁿ for all n, ε ≤ ε₁(ν), then d₀ = u−u′ satisfies*
 (3.2) ‖PΠd₀‖_{X^{k−2}} ≤ ‖(1−P)Πd₀‖_{X^{k−2}}+ν‖d₀‖_{X^{k−1}}.
This is the conclusion "abs(a₀) ≤ M₀" of IP 5.5, step 3, with η = ν.

### 3.4 Theorem A
**Theorem A [PROVED, given (Y)].** *There are ε₀ > 0 and C with this property. For z ∈ Z^{k+2}(B′), let x = Ψ(z), in a ball of radius ε ≤ ε₀.*
- *(i) For each z the set {p ∈ ℝ: Ψ(z+pY) ∈ 𝒮(ε)} has at most one element.*
- *(ii) 𝒮(ε) is closed. In the linear space Z^{k+2} it is contained in a closed set that each line in the direction Y meets at most once. So it is nowhere dense and shy, with a one-dimensional probe.*
- *(iii) Let z be random, such that for a decomposition z = z′+pY the conditional law of p given z′ has no atoms. Then almost surely Ψ(z) ∉ 𝒮(ε). The noise can be C^∞.*

*Proof.* (i) Let x = Ψ(z+pY), x′ = Ψ(z+p′Y) be in 𝒮(ε), with parameters θ, θ′. Put h = p−p′ and M = abs(h)+abs(θ−θ′). By IP (4.1), x−x′ = hY+O(ε)abs(h) in X^{k+1}. By (3.1), d₀ = hY+Σ(θ−θ′)_iG_i+O(εM) in X^{k−1}. Y and the G_i are independent elements of E ⊂ Z. So ‖PΠd₀‖_{k−2} ≥ c₁M−CεM, ‖(1−P)Πd₀‖_{k−2} ≤ CεM, ‖d₀‖_{k−1} ≤ C₂M. Insert in (3.2): c₁M ≤ (Cε+νC₂)M. Fix ν with νC₂ ≤ c₁/4, then ε₀ with Cε₀ ≤ c₁/4. So M = 0.
(ii) Let x_j ∈ 𝒮(ε), x_j → x. A subsequence of θ_j converges to θ. Φⁿ∘u₀ is continuous in X^{k−1} by IP (5.5), and balls of X^k are closed in X^{k−1}. So x ∈ 𝒮(ε). A set that meets each line parallel to Y in at most one point has measure zero for Lebesgue measure on each such line. This is the definition of shy with a one-dimensional probe.
(iii) Fubini. Y is smooth, so C^∞ noise with a component along Y is permitted. ∎

- 3.4.1 **What is not used:** (M′), a bound on l, simplicity of z_Y, absence of non-spherical growing modes, (E), or noise outside the cone. If there are more growing modes, the set is only thinner.
- 3.4.2 **What is not claimed.** The theorem excludes convergence to solution 1. It does not say what happens instead. A solution could in principle leave and then form a naked singularity of another type.
- 3.4.3 *Class of coordinates.* 𝒮(ε) uses the finite family F_v, as IP Theorem 4 does. If one admits all wave coordinates close to the identity, d₀ contains a gauge element of any size, and the last inequality of (i) fails. **First failing line for the general class:** ‖d₀‖_{k−1} ≤ C₂M. A repair should apply the stable-manifold argument to the wave map equation for the coordinates, to reduce to the finite family. FORMAL.
- 3.4.4 *Meaning for WCC.md.* In WCC.md 3.8 the interior is fixed and the noise is outside. Here the noise acts inside. The two results are complementary. Together they cover the same set of singular solutions in two ways.

**Plain meaning.** If you change the data by a random amount in the unstable direction, you hit the exact threshold with probability zero. The point of the theorem is that this remains true when all non-spherical disturbances are present.

---

## 4. Theorems B and C: the two sides

### 4.1 Hypotheses
- **(M′)** of IP 7.1, with one spherical growing mode Y, z_Y real and simple. λ_Y = log abs(z_Y)/K.
- **(G)** *No residual gauge multiplier has modulus exactly abs(z_Y).* (Known gauge rates are 1 and 0.5; λ_Y = 2.67. The complete list for the wave gauge has not been computed.)
- **(U)** *For small δ₀, let û(α), 0 < abs(α) ≤ 2δ₀, be the spherical solutions of Lemma 3 (with the sign of Y chosen suitably). If α > 0, the maximal development of the data û(α) on int B contains a sphere with both null expansions negative. If α < 0, there is ξ₀ ∈ (1,ξ₁) such that the future domain of dependence of {ξ ≤ ξ₀} is a compact subset of the maximal development on int B.*
 It is sufficient to know (U) for one fundamental domain δ₀/Z ≤ abs(α) ≤ δ₀ (Z in 4.2), because earlier slices belong to the same solutions. Claimed, as I read their abstracts: Kuang (issue 8444) and Matuzas (Zenodo 25566023), for spherical data given on a light cone.

### 4.2 Notation
n₀ even and large, F = Φ^{n₀}, Σ = S^{n₀}, Z = abs(z_Y)^{n₀} (a number; the space is written Z^k). So ΣY = ZY. E = ℝY⊕G^<⊕G^>: the modes 𝖲, 𝖢, gauge with modulus below, above abs(z_Y). By (G), n₀ and the norms can be chosen with
- (4.1) abs(Σg) ≤ (Z/16)abs(g) on G^<, abs(Σg) ≥ 16Z·abs(g) on G^>, Z ≥ 16.

R of IP 4.2 can be averaged over rotations and reflections. So Π, P, and F commute with O(3), and the norms are O(3)-invariant.
For two orbits u_n, u′_n with constraints: d_n = u′_n−u_n, y_n = Πd_n = a_nY+g^<_n+g^>_n+c_n, D_n = ‖d_n‖_{k−1}, η_n = ‖u_n‖_k+‖u′_n‖_k. By IP (5.8), (5.9), (4.1), as long as η_n is small,
- (4.2) a_{n+1} = Za_n+O(η_nD_n), g^≷_{n+1} = Σg^≷_n+O(η_nD_n), c_{n+1} = Σc_n+O(η_nD_n), with ‖Σc‖ ≤ (r/4)‖c‖,
- (4.3) D_{n+1} ≤ (r/4+Cη_n)D_n+C₁(abs(a_n)+abs(g^<_n)+abs(g^>_n)+abs(c_n)).

### 4.3 Lemma 3 (the unstable curve) [CONDITIONAL on (M′), (G)]
*For small δ₀ and abs(α) ≤ 2δ₀ there is at most one sequence (û_n)_{n≤0} with F(û_n) = û_{n+1}, 𝒞(û_n) = 0, ‖û_n‖_{X^k} ≤ C₃δ₀Zⁿ, with Y-component α and G^>-component 0 of Πû₀. It is spherically symmetric.*
*Proof.* Take two such sequences and Q = sup_{n≤0}Z^{−n}D_n < ∞. In (4.2) the errors are ≤ Cδ₀QZ^{2n}.
- a₀ = 0 gives abs(a_n) ≤ Σ_{n≤j<0}Z^{n−j−1}Cδ₀QZ^{2j} ≤ Cδ₀QZⁿ. The same for g^>, whose expansion is faster.
- g^< and c: sum from −∞. The initial term is at most (Z/16)^{n−m}CQZ^m → 0 for m → −∞. So abs(g^<_n)+abs(c_n) ≤ Cδ₀QZⁿ.
- (4.3), summed from −∞, gives D_n ≤ Cδ₀QZⁿ. So Q ≤ Cδ₀Q and Q = 0.

An element of O(3) maps a sequence to a sequence with the same α and with zero G^>-component. By uniqueness the sequence is invariant. ∎
Write û(α) = û₀. Existence for the needed α follows from Theorem B. By uniqueness and compactness, α ↦ û(α) is continuous into X^{k−1}. So 𝒦_± = {û(α): δ₀/(4Z) ≤ ±α ≤ 2δ₀} is compact there (on the closed set of α for which û(α) exists).

### 4.4 Theorem B
Let f ∈ Z^{k+2}(B′), with no Y-component, ‖f‖ ≤ ε ≤ ε₀, and x_p = Ψ(f+pY). Let p\* = p\*(f), θ\* be given by IP Theorem 4: abs(p\*)+abs(θ\*) ≤ Cε, and u\*_n = Fⁿ(u₀(θ\*;x_{p\*})) satisfies ‖u\*_n‖_k ≤ Cεrⁿ. Put h = p−p\*.

**Theorem B [CONDITIONAL on (M′), (G)].** *Let δ₀ be small, then ε₀ small. For each f as above and each p ≠ p\* with abs(p) ≤ ε₀ there are a number N = N(h) with abs(h)Z^N ∈ [δ₀/Z,δ₀], and θ with abs(θ−θ\*) ≤ C abs(h), such that u′_n = Fⁿ(u₀(θ;x_p)) is defined for n ≤ N, and*
 (4.4) ‖u′_n‖_{X^k} ≤ C(εrⁿ+abs(h)Zⁿ), dist_{X^{k−1}}(u′_N, 𝒦_{sign h}) ≤ ω(ε₀),
*where ω(ε₀) → 0 as ε₀ → 0, for fixed δ₀, uniformly in f and p. For fixed ε₀ the distance also tends to 0 as h → 0.*

*Proof.*
1. *Start.* θ = θ\*+w, w = (w^<,w^>), w^< = 0, abs(w^>) ≤ C₂abs(h). By (3.1), d₀ = hY+Σw_iG_i+O(ε₀(abs(h)+abs(w))) in X^{k−1}. So a₀ = h(1+O(ε₀)), g^>₀ = w^>+O(ε₀h), and all parts and D₀ are ≤ C abs(h). Fix C₂ = 4.
2. *Estimates while abs(g^>_j) ≤ abs(a_j) for j ≤ n < N.* Put V_n = abs(g^<_n)+abs(c_n)+νD_n, with νC₁ ≤ 1/16. By (4.2), (4.3),
 V_{n+1} ≤ (Z/16+r/2+1/16+Cη_n/ν)V_n+2νC₁abs(a_n), abs(a_{n+1}) = Z abs(a_n)+O(η_nV_n/ν).
 If η_n/ν² is small, then V_n ≤ C₄abs(a_n) for all these n, by induction. So D_n ≤ (C₄/ν)abs(a_n) and
 (4.5) a_{n+1} = Za_n(1+O(η_n)).
 From IP (5.3), ‖u′_{n+1}‖_k ≤ (r/4)‖u′_n‖_k+C₁(‖u\*_n‖_{k−1}+D_n). So ‖u′_n‖_k ≤ C(εrⁿ+abs(a_n)) and η_n ≤ C(εrⁿ+abs(a_n)). abs(a_n) grows at least by the factor Z/2, so Σ_{j≤N}η_j ≤ C(ε₀+δ₀). By (4.5), a_n = hZⁿ(1+O(ε₀+δ₀)). So abs(a_n) ≤ 2δ₀ for n ≤ N, η_n stays small, and the induction closes. This is the first bound in (4.4).
3. *Choice of w^>.* If G^> = 0 there is nothing to do. Otherwise put π_n(w^>) = g^>_n/abs(a_n), 𝒰_n = {abs(w^>) < C₂abs(h), abs(π_j) < 1 for j ≤ n}. If abs(π_n) ≥ 1/2, then abs(g^>_{n+1}) ≥ 8Z abs(a_n)−Cη_nabs(a_n) > 2abs(a_{n+1}). So on ∂𝒰_n we have abs(π_n) = 1 (at n = 0 because C₂ = 4), and the degree argument of IP 5.4 applies: deg(π_n,𝒰_n,0) = ±1 for all n ≤ N. The positive factors abs(a_n) do not change it. So there is w^> with **g^>_N = 0**.
4. *Limit.* Suppose that the second statement in (4.4) fails. Then there are sequences f_j, h_j with N_j → ∞ and dist ≥ c > 0. (N_j → ∞ holds if h_j → 0, and also if ε₀ → 0 with fixed δ₀, since abs(h) ≤ Cε₀.) For fixed n ≤ 0, u^{(j)}_n := u′_{N_j+n} is bounded in X^k by C(ε₀r^{N_j+n}+δ₀Zⁿ). X^k ⊂ X^{k−1} is compact. A diagonal subsequence converges in X^{k−1} for every n ≤ 0 to û_n, with ‖û_n‖_k ≤ Cδ₀Zⁿ. F and 𝒞 are continuous in X^{k−1} on such sets. u\*_{N_j} → 0. So (û_n) is a sequence as in Lemma 3, with α = lim a_{N_j}, δ₀/(2Z) ≤ abs(α) ≤ 2δ₀, sign α = sign h, and g^> = 0. So û₀ ∈ 𝒦_±, a contradiction. ∎

### 4.5 Theorem C
**Theorem C [CONDITIONAL on (M′), (G), (U)].** *For small ε₀ let 𝒰 = {Ψ(f+pY): ‖f‖_{X^{k+2}(B′)} ≤ cε₀, abs(p) ≤ ε₀}, a neighborhood of solution 1 in the data that satisfy the constraints. Then 𝒰 is the disjoint union of*
- *𝒯 = {p > p\*(f)}: the maximal development of the data on B contains a closed trapped surface;*
- *ℛ = {p < p\*(f)}: the closed future domain of dependence of a ball {ξ ≤ ξ₀′}, ξ₀′ > 1, is regular (in coordinates O(ε₀)-close to (τ,x));*
- *𝒮 = {p = p\*(f)}: the solution converges to a scaled and shifted copy of solution 1, and Theorem 5 of IP applies to its past cone.*

*𝒯 and ℛ are open. p\* is unique and Lipschitz in the norm of X^{k+1}(B′). In 𝒯 there is a trapped surface with area radius r_T, and in ℛ the supremum M_R of the scalar curvature over the domain satisfies, with constants c, C > 0 that do not depend on f and p,*
 (4.6) c·abs(p−p\*)^{1/λ_Y} ≤ r_T ≤ C·abs(p−p\*)^{1/λ_Y}, c·abs(p−p\*)^{−2/λ_Y} ≤ M_R ≤ C·abs(p−p\*)^{−2/λ_Y}, 1/λ_Y = 0.37396.

*Proof.*
1. *Trapped side.* 𝒦₊ is compact, and by (U) each element has a strictly trapped sphere. By Cauchy stability in X^{k−1} ⊂ C²×C¹, data in an X^{k−1}-neighborhood of 𝒦₊ have a closed trapped surface nearby, with area radius between two positive constants (in the rescaled metric). Take ω(ε₀) smaller than the size of this neighborhood. Theorem B applies. The physical metric on the slice n is e^{−2Kn₀n}(ĝ₁+h) up to bounded factors. e^{−Kn₀N} = Z^{−N/λ_Y}, which is comparable to (abs(h)/δ₀)^{1/λ_Y}. This gives r_T.
2. *Regular side.* The same with 𝒦₋, which is compact. The region before slice N is covered by the bound (4.4), with curvature ≤ Ce^{2Kn₀n}. After slice N the domain of dependence is a compact set of a development close to that of an element of 𝒦₋. The lower bound for M_R: at slices n ≤ N with abs(h)Zⁿ small but fixed, R = e^{2Kn₀n}(R̂₁+small), and R̂₁ is not identically zero (IP 6.2 step 6).
3. *Uniqueness of p\*.* For p ≠ p\* the development is not singular at the vertex of the type 𝒮: this follows from Theorem A (i), or from steps 1 and 2.
4. *Lipschitz.* Let f, f′ with parameters (p\*,θ\*), (p\*′,θ\*′), Δ = abs(p\*−p\*′)+abs(θ\*−θ\*′). By (3.1) and (M′), ‖PΠd₀‖ ≥ cΔ−C‖f−f′‖, ‖(1−P)Πd₀‖ ≤ C‖f−f′‖+Cε₀Δ, ‖d₀‖_{k−1} ≤ C(Δ+‖f−f′‖). (3.2) gives Δ ≤ C‖f−f′‖_{X^{k+1}}. So p\* is continuous, and 𝒯, ℛ are open. ∎

- 4.5.1 *Not claimed.* The radius in (4.6) belongs to one trapped surface, and not to the event horizon. No statement on accretion, on null infinity, or on the exterior. No size of ε₀.
- 4.5.2 *The fine structure.* α runs over a fundamental domain when h changes by the factor Z. So log r_T is (log h)/λ_Y plus a function that is periodic in the limit h → 0. The limit function is the spherical one, because 𝒦_± is spherical. So **non-spherical disturbances do not change the exponent or the periodic function; they change p\* and one scale.** FORMAL for the choice of trapped surface that makes this precise.
- 4.5.3 *Why does (U) stay spherical?* All non-spherical physical modes decay by (M′). So the state at exit is spherical up to ω(ε₀). For solutions 2 and 3 this fails.
- 4.5.4 *Without (M′).* If finitely many non-spherical growing modes exist, step 2 gives the same picture only if Y dominates them, and then only for data off a larger exceptional set.

**Plain meaning.** Near solution 1, almost all data have a simple fate. The solution approaches solution 1 for some time, then leaves as a round solution. On one side it makes a trapped surface, on the other side the region stays regular. The boundary between the two sides is one thin hypersurface. Two unproved inputs remain: the decay of all non-spherical modes, and the known round picture.

### 4.6 What a referee should check first
1. Lemma 1, step 1: the loss of one derivative and the factor ε in e.
2. The use of IP (5.9) with an orbit u′ of size δ₀ and not ε. IP proves it for ‖u‖_k, ‖u′‖_k ≤ ε₂, with ε₂ independent of n. So δ₀ ≤ cε₂.
3. The order of constants: n₀, ν, δ₀, ε₀.
4. IP (5.5) and its continuity in X^{k−1} in step 4.
5. (U) for the ball B with ξ₁ only slightly above 1. The trapped surface must form inside the domain of dependence. For a perturbation of size δ₀ the solution leaves at a scale of order δ₀^{1/λ_Y} near O. So it is inside if δ₀^{1/λ_Y} is small against ξ₁−1. FORMAL.

---

## 5. Asymptotically flat data

- 5.1 **Extension.** Spherical characteristic data on an outgoing cone from a regular center are one free function ∂_r(rφ). Take the function of solution 1 up to a sphere with ξ slightly above 1, and cut it off to a constant field over a short interval. This gives a spherical, asymptotically flat datum x_\* whose development contains solution 1 up to its past cone. Claimed in detail: Neko2333OWO (Zenodo 24226610, Theorem B), Kuang (Theorem 6 (c), Corollary 8). PROOF OUTLINED here: passage to a space-like slice that contains B′.
- 5.2 **Corollary of Theorem A [PROVED, given (Y) and x_\*].** *Let a slice of x_\* contain B′. Let Ỹ be a smooth asymptotically flat solution of the linearized constraints with Ỹ|_{B′} = Y. For each curve of data x_p near x_\*, with x_p = x₀+pỸ+O(ε)abs(p) (in the sense of differences), the restriction to B′ is in 𝒮(ε) for at most one p.* *Proof.* The proof of Theorem A (i) uses only x_p−x_{p′} = (p−p′)Y+O(ε)abs(p−p′) on B′. Ỹ exists: Y is spherical. Extend the scalar data with compact support and solve the linearized spherical constraint outward from ∂B′. It is an ordinary differential equation for the mass perturbation. ∎ No gluing theorem is needed.
- 5.3 **Regular side.** Let x be a spherical datum with p < p\* whose development is complete and approaches Minkowski space fast enough for Luk–Oh 2108.13379 (Kuang, Theorem 6 (a), claims dispersal; the rate must be checked). Then a neighborhood of x without symmetry has complete developments with complete null infinity. CONDITIONAL. The neighborhood depends on x.
- 5.4 **Trapped side.** Theorem C gives a trapped surface for an open set of asymptotically flat data that accumulates on the threshold. By Penrose's theorem these developments are incomplete. Completeness of null infinity: open.
- 5.5 **The strongest global sentence that this route can reach without a new exterior theorem:** *near a spherical threshold datum, data without symmetry outside a closed set of codimension one do not have a singular point of the type of solution 1; they have a trapped surface, or the region around the former singular point is regular.*

---

## 6. Toward an explicit bound on the angular number

### 6.1 An exact form of the test field [PROVED]
In the coordinates T, X of IP 3.1 the metric is (r/R)²(−dT²+dX²+R²dσ²). Let ψ = r^{−1}F(T,X)Y_{lm}, □₁ψ = 0. Then
 (6.1) **F_TT−F_XX+((l(l+1)+m̂)/R²)·F = 0, m̂ = 2m/r**, on 0 < X, including a neighborhood of X = −T.
*Proof.* The potential is l(l+1)/R²+(r_XX−r_TT)/r. The Einstein equations give ∂_u∂_vr = −(r/R)²·2m/(4r²) for u = T−X, v = T+X. So r_XX−r_TT = (r²/R²)·2m/r² = (2m/r)·r/R². ∎ (Check with the tortoise coordinate of Schwarzschild: the known potential f·2M/r³.)
- 6.1.1 A mode of rate λ (ψ ~ r_C^{−λ}) is F = abs(T)^p·(periodic), with **λ = 1−(1−κ)p**. So λ < 0 means p > 1/(1−κ) = 1.629. In Minkowski space p = l+1.
- 6.1.2 In s = −log(−uv)/2, y = log(u/v)/2, equation (6.1) is F_ss−F_yy+W(s,y)F = 0 on y > 0, with W periodic in s, positive, and O(l²e^{−2y}). Smoothness at the cone says that F has no incoming part at y → ∞. So the modes are **scattering resonances of a time-periodic repulsive potential on a half line**, and (M′) for large l is a resonance-free strip of width 1.629. This connects the problem with a well-developed theory.

### 6.2 What is needed
For p > 1.629, estimates with k = 3 derivatives in v are sufficient (rate κ−(k−3/2)(1−κ) = −0.535 at best).

### 6.3 A vector field that decreases along all null geodesics
For 𝒵 = A∂_u+B∂_v the symbol is ℓ = Ap_u+Bp_v. If ℓ > 0 and dℓ/ds ≤ −gℓ (s = −log abs(T)) along every null geodesic in the past cone, and A, B are homogeneous of degree n, then the classical bound for order k is p ≥ (k−½)(1−n+g). On C one has g ≤ n.
- *Computation (NUMERICAL, `escape.py`, `escape_check.py`).* Take n = 1 and A, B = abs(T)·(trigonometric polynomials of degree 4 in τ, polynomials of degree ≤ 9 in ξ), regular at the center. A linear program, with violated points added until none is left on a grid of 57072 points (τ, ξ, direction), gives **g = 0.789, with ℓ > 0**. The loss n−g = 0.21 does not depend on n. In Minkowski space the program gives loss 0.00.
- *Independent test.* 25 geodesics, integrated with finite-difference forces: ℓ decreases at least at the rate g on each of 726 steps.
- *Consequence for the symbol.* p ≥ 0.789(k−½). For k = 3: p ≥ 1.97, that is **λ ≤ −0.21**. For k = 2: λ ≤ 0.27, not sufficient. So **one vector field and two commutations are sufficient at the level of principal symbols** for decay of the test field at large l, with a margin of 0.21 in the rate. This is not a statement on any l, because lower-order terms are not bounded.
- Two earlier runs without added points violated the inequality between grid points (rates down to −0.03). A proof needs ball arithmetic for A, B from the program. The analytic data of RT permit this.

### 6.4 The first failing line
The commutator on solutions of (6.1) is
 (6.2) [∂_u∂_v+V/4, 𝒵]F = A_vF_uu+B_uF_vv+A_uvF_u+B_uvF_v−¼((AV)_u+(BV)_v)F, V = (l(l+1)+m̂)/R².
Its principal symbol is a multiple of dℓ/ds, so it has a sign on the null cone. But it is not a multiple of 𝒵. So the estimate
 ⟨[·,𝒵]w, 𝒵w⟩ ≤ −g·(energy of 𝒵w)+(C/l)·(energy of 𝒵w)
needs a sharp Gårding inequality on the half line, with the singular potential at X = 0 and a boundary at the cone. **The constant C in this inequality is the first missing number.** With it, l₀ = C/(margin).
- 6.4.1 Choice that avoids operator theory: write −dℓ/ds−gℓ as a sum of squares of first-order symbols with explicit coefficients. Then the inequality is an integration by parts and C is a maximum of derivatives of A, B, R. For quadratic forms in (p_u,p_v) with p_up_v = V/4 this is always possible: it is a 2×2 positive semidefinite condition in (e^{w},e^{−w}). FORMAL.
- 6.4.2 For the axial sector the potential has another lower-order term, and the same A, B can be used. For the polar sector the transport matrix of IP 3.3 enters, and k must be ≥ 4 in the wave gauge.
- 6.4.3 I do not state a value of l₀. My guess is between 10 and 300.

---

## 7. Confidence

| statement | probability that it survives a careful referee, given IP |
|---|---|
| Theorem A, given (Y) | 85 % |
| Theorem B, given (M′), (G) | 82 % |
| Theorem C, given (M′), (G), (U) | 78 % |
| (6.1) and 6.1.2 | 97 % |
| (Y) is true | 99 % |
| (U) is true | 97 % |
| (G) is true | 90 % |

The product with the confidence in IP Theorem 3 (82 to 87 % by its author, 75 % by the outside reviewer) applies to all of them.

## 8. Not checked
1. I did not referee IP. Theorem A uses IP 5.5 (the Lipschitz part), which is its less certain part.
2. I read the claims of Kuang in the issue text only, and of Matuzas in the record text only.
3. The passage between characteristic data (their setting) and the slice B in (U).
4. The decay rate that Luk–Oh need, for the spherical regular side.
5. Hexagon returned no work for "choptuik"; I made only one query there.

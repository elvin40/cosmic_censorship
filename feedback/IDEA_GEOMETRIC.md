# A generic-regularity strategy for cosmic censorship, based on one monotone function on past light cones

Evidence labels: **[proved]** = proof given here, not independently checked. **[computation]** = numerical or explicit calculation done for this report. **[cited]** = from the literature. **[given]** = supplied with the task. **[conjecture]**, **[heuristic]** = as named.

## 0. Summary

1. **Functional.** On the past light cone of a first singularity, let r be the generator-wise area radius and s the affine parameter measured from the vertex. Raychaudhuri gives r'' = -½|σ|² r ≤ 0 in vacuum. So 𝔅 = log(dr/ds) increases toward the vertex along every generator. Its increase over a range of scales is scale invariant.
2. **Difference from mean curvature flow.** Huisken's density is bounded, so blow-up limits are self-similar. Here 𝔅 is monotone but can diverge. This suggests a dichotomy in place of a classification: bounded 𝔅 means regular; unbounded 𝔅 means infinite blueshift, which drives an instability.
3. **Main result (Theorem A).** Under scale-invariant (type I) bounds, if the scale-invariant shear flux through the cone tends to zero, then every blow-up limit is flat and the point is regular. The proof uses the spinor proof of the positive mass theorem on the past light cone. It assumes no self-similarity and no small curvature in the interior. This is an analog of Allard's theorem.
4. **Self-similar limits (Theorem C).** For every exactly self-similar vacuum solution with a regular expanding cone, a shear jump placed just outside the cone is amplified at an average exponential rate a = -<div b> + <|σ|²/θ> ≥ 0. The same count applied to Christodoulou's scalar-field solutions gives the known regularity threshold k²/(1-k²).
5. **First failing line.** Without type I bounds, the spinor argument controls the curvature only in a scale-invariant H^{-1} norm. The regularity theorem needs L². This one-derivative gap is the supercriticality of the problem.

Neither conjecture is proved. Theorems A and C are conditional on the stated hypotheses.

## 1. Setup and the candidate functionals

### 1.1 Notation

Let p be a first singularity, treated as an ideal point (a terminal indecomposable past set). Let C be the boundary of its past, and let ω label the null generators of C. The affine parameter s increases to the past and s = 0 at p. L = ∂_s. The section metric is γ, with null second fundamental form χ = ½𝓛_Lγ, trace θ, and traceless part σ (the shear). Define r(s,ω) by dA = r² dω, so θ = 2r'/r. L̲ is the other null normal, g(L,L̲) = -2, with quantities θ̲, χ̲̂. The torsion is ζ. In Minkowski space θ = 2/s and θ̲ = -2/s. The curvature components are α, β, ρ, *ρ, β̲, α̲. "Scale" λ means the size of a section, for example the time to p.

### 1.2 Comparison

| Candidate | Monotone? | Minkowski | Kasner (-1/3,2/3,2/3), cone of the singular point | Schwarzschild r = 0 |
|---|---|---|---|---|
| Null area ratio r/s, or A/(4πs²) | Yes, if Ric(L,L) ≥ 0: nonincreasing away from the vertex. [cited: light-cone theorem, Grant] | 1 | r/s ~ τ^{-1/6} → ∞ on every generator off the axis | Same local model, same exponent |
| **𝔅 = log r'** | Yes, same hypothesis, plus r' > 0 | 0 | Grows as (1/6) log(1/τ) off the axis; constant on the axis | Same |
| Density built from the null fundamental solution | The transport amplitude solves LA + ½θA = 0, so A = c/r. It is the same quantity as r/s | 1 | Same as r/s | Same |
| Renormalized cone volume ∫r² ds dω / (4πs³/3) | Yes, by integrating the area ratio | 1 | Diverges with r/s | Same |
| Timelike volume of {q : d(q,p) < τ}/τ⁴ | Bishop–Gromov direction, but the unit hyperboloid of directions is not compact | Infinite without truncation | Constant in τ by homothety, but infinite without truncation | Not useful |
| Hawking mass of cone sections / size | No sign for d(m/r) in general | 0 | 2m/r = 0.652 on {τ = const} sections, constant in scale | Constant in the limit |
| Bartnik mass / size | Monotone for set inclusion before dividing by size; not after | 0 | Not computed | Not computed |
| Bel–Robinson flux / scale | No sign for a general multiplier. For a homothetic field K, Q(K,K,K,·) is exactly conserved | 0 | Constant after scaling | Constant in the limit |
| Perelman or Huisken heat-kernel type | I found no candidate: a wave kernel has no positive Gaussian, and the Hessian terms have no sign | – | – | – |

Notes.

- **Schwarzschild.** Near r = 0 the metric is asymptotic to Kasner (-1/3,2/3,2/3) with τ ~ r^{3/2}/√M. Rescaling at a point of r = 0 sends M/λ → ∞, so the blow-up limit is the Kasner example. [computation; standard asymptotics]
- **Kasner exponents.** A null geodesic with nonzero transverse momentum has s ~ τ^{5/3}. The section elements scale as τ² and τ, so r ~ τ^{3/2} ~ s^{9/10}. On the axis s ~ τ^{2/3} and r ~ τ^{2/3}. [computation]
- **Kasner sections, numerically (τ = 1).** A/(4πτ²) = 5.409. The past expansion θ ranges from 4/3 (poles) to 3 (equator). The other future expansion is -4/3 at the poles and +7/3 at the equator, and it is negative on 66% of the area. So the cone sections themselves are not trapped. Trapped spheres must be found elsewhere, in agreement with the given fact. Raychaudhuri, Gauss–Bonnet, and the identities of section 3 were checked to a relative error below 10⁻³. [computation]

### 1.3 Choice

I choose 𝔅. Along a generator with r → 0 at s = 0 and r' > 0,

  d𝔅/ds = -½|σ|² r/r',  and concavity gives r/r' ≥ s.  (1.1)

So the increase of 𝔅 between two scales is at least ½∫ s|σ|² ds, the scale-invariant shear content. [proved] The associated flux on a dyadic shell is

  Φ(λ) = λ^{-1} ∫_{C, λ≤τ≤2λ} |σ_T|² dA dτ,

with σ_T measured with the generator normalized by a unit time vector T.

**Semicontinuity.** 𝔅(vertex) is a supremum of functions that are continuous in the data, so it is **lower** semicontinuous. Huisken's density is upper semicontinuous. Hence limits of singular points need not be detected by 𝔅 alone. The quantitative version (Corollary A2) replaces upper semicontinuity. [proved, given continuous dependence of the cone]

**Physical meaning.** Fix L at one section and transport it affinely. Its size relative to T is a blueshift factor f, and r' ~ f · (r θ_T). In spherical symmetry r' ~ f exactly. So the monotone quantity is the blueshift itself. The same function measures distance from flatness and strength of the instability.

## 2. Blow-up limits, and the regularity theorem

### 2.1 Hypotheses

Let λ be a time function near p on the past of p and a slightly larger neighborhood, with unit normal T.

- **(H1) Type I:** |Rm| + λ|∇Rm| ≤ Λλ^{-2}, and |∇T| ≤ Λλ^{-1} with matching derivative bounds, on slices of radius (1+δ₀) times the cone section.
- **(H2) Non-collapse:** the rescaled slices are uniformly non-collapsed balls; each cone section bounds a compact spacelike ball; Λ^{-1}λ² ≤ area ≤ Λλ².
- **(H3) Transversality:** Λ^{-1}λ^{-1} ≤ θ_T ≤ Λλ^{-1}, and C is regular up to p, excluding p, with no caustics.

These hypotheses replace the uniform local bounds that Huisken's monotonicity formula gives for free. They are assumptions, not consequences. I do not know whether a generic first singularity satisfies them.

**Existence of limits.** Under (H1)–(H3), rescalings λ_n^{-2}g subconverge on scales (0,∞) to a vacuum limit g_∞ with cone C_∞. [standard compactness] **Self-similarity of limits** does not follow, because 𝔅 can grow at a non-constant rate and the rate itself is not monotone. The strategy does not need self-similarity.

### 2.2 Theorem A (vanishing shear implies flat blow-up limits)

**Theorem A.** Assume (H1)–(H3) and Φ(λ) → 0 as λ → 0. Then every blow-up limit at p is flat. **[proved under the hypotheses]**

*Proof.*

**Step 1. The limit cone is shear free.** Φ_∞ = 0 at all scales, so σ = 0 on C_∞. Hence r'' = 0. The areas tend to 0, so r = a(ω)s with a > 0. Rescale s on each generator so that γ = s²γ₀(ω). Then θ = 2/s. Also α = 0, because α is a transport derivative of σ.

**Step 2. β = 0, ρ = 0, *ρ = 0.** With α = 0 and σ = 0, the Bianchi equations on the cone are

  ∇_Lβ + 2θβ = 0,  and then, once β = 0,  Lρ + (3/2)θρ = 0, L*ρ + (3/2)θ*ρ = 0.

So |β| = c₁(ω)s^{-4} and |ρ| = c₂(ω)s^{-3}. Let u_λ(ω) be s/λ on the section at scale λ. That section has metric u_λ²λ²γ₀, so ∫u_λ² dA_{γ₀} ≤ Λ. By Fatou's lemma, liminf_{λ→0} u_λ(ω) < ∞ for almost every ω. This step is needed because the frames could drift by boosts, which form a noncompact group. The type I bound gives c₂ ≤ Λ s³λ^{-2} = Λu_λ³λ. For β, the frame factor between L and L_T is 2/(sθ_T), so (H3) gives c₁ ≤ Cu_λ³λ². Along a subsequence both bounds tend to 0. So c₁ = c₂ = 0 almost everywhere, hence everywhere by continuity. The same argument applies to *ρ.

**Step 3. The rest of the cone data.** The Codazzi equation with σ = 0, ∇θ = 0, and β = 0 gives ζ = 0. The Gauss equation K = -ρ - ¼θθ̲ gives θ̲ = -2K₀/s, where K₀ is the curvature of γ₀. By uniformization γ₀ = w²γ_round. So (C_∞, γ, θ, ζ, θ̲) equals the data of the standard Minkowski light cone in the affine parametrization ws. This identification holds for every section, not only s = const, because the change-of-section formulas for ζ and θ̲ involve only γ, χ, ζ, and θ̲. The remaining free datum χ̲̂ = s h(ω) is **not** determined by the cone equations. A direct uniqueness argument would fail here, because Gronwall's inequality loses a power of scale fixed by Λ. Step 4 avoids this.

**Step 4. Positive mass argument.** Let B be a compact spacelike ball in g_∞ with ∂B = S a section of C_∞. Let S' be the matching section in Minkowski space. The normal and tangent bundles of S and S' are identified, with equal metrics, mean curvature vectors, and normal connections. For a spinor φ on B with Dirac–Witten equation Dφ = 0, Witten's identity in vacuum reads

  ∫_B |∇φ|² = ∮_S <φ, ν·e_A·∇_Aφ>.  (2.1)

The boundary operator P = ν·e_A·∇_A contains the second fundamental form of S only through e_A·e_B·II(e_A,e_B). By symmetry this is the mean curvature vector. So P does not depend on χ̲̂. Let φ₀ be the restriction to S' of a constant Minkowski spinor. Then Pφ₀ = 0 on S'. By the identification, Pφ₀ = 0 on S.

Let ε be the boost chirality operator T·ν· on S. The intrinsic Dirac part of P is odd under ε, and the mean curvature part is even. Solve Dφ = 0 with one ε-component of φ prescribed equal to that of φ₀, so that ψ = φ - φ₀ lies in the other ε-eigenspace on S. P is formally self-adjoint on S, so the cross terms vanish. Choosing the eigenspace that sees θ,

  ∮<φ,Pφ> = <ψ,Pψ> = -½∮ θ̂|ψ|²,  θ̂ > 0 a positive multiple of θ.  (2.2)

So ∫_B|∇φ|² + ½∮θ̂|ψ|² = 0. Hence ∇φ = 0 and φ = φ₀ on S. Solvability: the condition is a local elliptic boundary condition; it is self-adjoint because Clifford multiplication by ν anticommutes with ε; and the kernel is trivial by (2.1) and (2.2). So the Fredholm alternative gives a solution for every φ₀.

This holds for every constant φ₀. So B carries a full basis of spinors that are parallel for the spacetime connection. The spacetime curvature operators R(X,Y), with X and Y tangent to B, vanish. In vacuum this gives zero electric and magnetic Weyl tensor on B. The domain of dependence of B is therefore flat. Such balls fill the past of p. ∎

**Remarks.**

- All φ₀ are used, not one. This excludes pp-waves, which are the known non-flat equality case when only a single null energy component vanishes. [cited: Chow 2026 for pp-wave equality cases]
- The classical light-cone theorem has the same rigidity conclusion for a cone with a **regular** vertex. [cited] Here the vertex is singular. This is why Steps 2 and 4 are needed.
- I did not find this statement in a short search. That is not evidence of novelty. Closely related facts are the rigidity of the Dougan–Mason and Wang–Yau quasi-local masses.

### 2.3 Consequences

**Corollary A1 (regularity).** Under the hypotheses of Theorem A, p is a regular point. [proved, given the bounded L² curvature theorem] *Proof.* At small scales the curvature is o(1)λ^{-2} inside the cone. By the gradient bound it is at most (o(1)+Cδ)λ^{-2} in an outer collar of width δλ. The scale-invariant collar L² norm is then O(δ^{3/2}) + o(1). The cone displacement caused by the collar is smaller than δλ for small δ. So the domain of dependence of the enlarged ball contains p, and local regularity applies. ∎

**Corollary A2 (quantitative gap).** There are η > 0 and N, depending only on Λ, with this property: if Φ < η on N consecutive dyadic scales, then g is close to flat on the middle scale and p is regular. Equivalently, at a singular type I point, every window of N dyadic scales contains one scale with Φ ≥ η. [proved: contradiction and compactness, with Theorem A applied to the limit]

This is the analog of the Allard–White gap for density near 1. Its form is new to the setting: the functional does not jump at a singularity. The total flux ΣΦ over dyadic scales grows at least linearly in log(1/λ). **Caution:** Φ is averaged over area at each scale, and generators move between regions of the section. So A2 does not yet give linear growth of 𝔅 along one fixed generator, or along a positive measure of them. Passing from ΣΦ to 𝔅 is an open step; Kasner shows the expected behavior (rate 1/6 off the axis, rate 0 on it). Where the rest of this report says that 𝔅 grows linearly at a singular point, it means this expected statement.

**Corollary A3.** If a self-similar vacuum solution has homothetic field K equal to the null generator of its cone, and satisfies (H1)–(H3), then it is flat. [proved] *Proof.* 𝓛_Kγ = 2γ forces σ = 0. So a nontrivial self-similar vacuum solution must be **twisted**: K = L + b with b tangent to the sections and not conformal Killing. A second proof, valid when K is timelike inside the cone: the current Q(K,K,K,·) is conserved, because Q is trace free and ∇K is pure trace. Its flux through the cone is |α|² = 0, and its energy on slices tends to 0 at p. So the Weyl tensor vanishes.

## 3. Self-similar limits and the analog of entropy instability

### 3.1 Structure equations on a self-similar cone

Let K = L + b, with ∇_LL = κL and 𝓛_Kγ = 2γ. On the section S:

- θ = 2 - div b, and σ = -½(traceless part of 𝓛_bγ).
- κ = θ/2 + |σ|²/θ - b·∇log θ, wherever θ > 0.  (3.1)
- ∫_S κθ = 2A + ½∫(curl b)² - ∫K_S|b|², from the Bochner formula.  (3.2)

[proved; (3.2) checked on the Kasner cone, 134.95 against 134.90 on the grid used]

In time t = log(1/λ) toward p, a generator moves over S by the flow of b.

### 3.2 Theorem C (nonnegative amplification of exterior shear jumps)

Consider data that agree with the background inside and on C, with a jump [χ̲̂] of the outgoing shear across C. In affine normalization, [θ̲] = 0 is preserved, and the exact nonlinear jump equation is ∇_L[χ̲̂] + ½θ[χ̲̂] = 0. So |[χ̲̂]| = a₀(ω)/r. Its size relative to the background at scale λ is λf|[χ̲̂]|, where f is the blueshift factor. The factor f grows at rate κ - 1, and 1/r grows at rate θ/2.

**Theorem C.** Let a vacuum solution be exactly self-similar with a smooth cone section S and θ > 0. Then there is an invariant probability measure μ of the flow of b on S along which the mean amplification rate of a shear jump is

  a = <κ> + ½<θ> - 2 = -<div b> + <|σ|²/θ> ≥ 0.  (3.3)

It is strictly positive unless σ = 0 μ-almost everywhere and <div b> = 0. **[proved]**

*Proof.* The size of the jump at time t is exp∫(κ + θ/2 - 2)dt times a bounded factor. Average (3.1) over an invariant measure; the term b·∇log θ averages to zero. This gives (3.3). For the sign, take μ as a limit of time averages of the push-forward of normalized area. The total area of S is constant, so Jensen's inequality gives ∫ log Jac_t ≤ 0. Hence <div b> ≤ 0. ∎

At an attracting fixed point of b, div b < 0, so a > 0 strictly.

**Kasner check.** The poles are sources: κ = 2/3, θ = 4/3, σ = 0, and the rate is -2/3. The equator is attracting: κ = 5/3, θ = 3, |σ|² = 1/2, div b = -1, and a = 1 + 1/6 = 7/6. [computation]

### 3.3 Which perturbations are amplified enough

Let the exterior perturbation have shear size v^h in the optical distance v from C (Hölder exponent h). Compare ∫|χ̲̂|²dv with the outgoing expansion that must be reversed, using the thickest layer that fits at scale λ. The perturbation reaches order one when

  h(2 - <κ>) < a.  (3.4) [heuristic]

- **Check against a theorem.** For Christodoulou's scalar-field solutions, b = 0, θ = 2, and κ = 1 + k². The matter term replaces |σ|². Then (3.4) reads h < k²/(1-k²). This is the threshold in the literature: perturbations below it are unstable, and perturbations at or above it are stable in the regime k² ≪ 1. [cited: Christodoulou; Zheng 2026, arXiv 2605.16235]
- **What is special in vacuum.** In the scalar-field and wave-map cases the cone can be round with b = 0, and κ - 1 can be as small as the coupling. In vacuum, Corollary A3 forces b ≠ 0, so div b and σ enter. The term -<div b> is of first order in b and has no counterpart in spherical symmetry. In Kasner the equatorial threshold is h < 7/2, so perturbations with h = 1 are also amplified there. If <κ> ≥ 2, every finite h is amplified.
- **What this does not show.** It does not show that every vacuum self-similar solution is unstable under smooth perturbations. For that one needs h ≥ 1 to satisfy (3.4), that is, a > 2 - <κ>.

### 3.4 Dictionary with generic mean curvature flow

| Mean curvature flow | Here |
|---|---|
| Gaussian density Θ ≥ 1, equality iff regular | Growth of 𝔅 over scales; bounded iff regular (type I) |
| Tangent flows are self-shrinkers | Not available; replaced by the lower growth bound A2 |
| Entropy-unstable shrinkers | Any limit with positive amplification rate a |
| First eigenfunction of the stability operator has a sign | Raychaudhuri sign: a pulse of **any** profile lowers the outgoing expansion |
| One-sided perturbation has smaller entropy and avoids the singularity | Exterior perturbation leaves the past of p unchanged, so 𝔅(p) is unchanged, but it makes trapped surfaces that contain p |
| Generic singularities: spheres and cylinders | Generic singularities: inside trapped regions |

**Correction to the task's template.** No perturbation supported outside the cone decreases 𝔅 at p, because 𝔅 depends only on C. An interior perturbation can decrease it, but then p itself moves, and I have no sign for the change. The functional that the exterior pulse strictly decreases is the outgoing expansion of spheres just outside C. Generic censorship should thus be proved by **hiding** the point, not by removing it.

## 4. The proposed uniform strategy

**Step 1.** For each first singularity p, consider 𝔅 on the cone C. Either Φ → 0 and p is regular (Theorem A), or 𝔅 grows at least linearly in log(1/λ) (A2).

**Step 2.** Find a set of generators, with a definite rate, on which exterior shear is amplified (Theorem C for self-similar limits). For general type I limits, use an invariant measure on the compact space of all blow-up limits with a marked generator.

**Step 3.** Place an arbitrarily small exterior pulse near those generators. Use a trapped-surface theorem in which the pulse is needed only near a single generator. Klainerman–Luk–Rodnianski prove such a theorem for flat incoming data. [cited] So p lies in a black hole.

**Step 4.** Trapped surfaces persist under small perturbation, so the good set is open at each scale. Take exceptional sets indexed by rational bounds for Λ, scale, and location. Show that each is closed with empty interior. The exceptional set is then meagre. I would first use data with limited transverse regularity (Hölder exponent h across one sphere, smooth in angles), and state the smooth case separately. The bounded L² curvature theory needs h > 1/2 for the pulse. With b = 0, (3.4) then needs κ - 1 > 1/3.

**Step 5 (strong censorship).** Use the same functional at singular boundary points where r → r₀ > 0. If r' → ∞ as s → 0 while r stays bounded and positive, then θ → ∞. Since θ' = -(½θ² + |σ|²), it follows that ∫(½θ²+|σ|²)ds = ∞. So the null second fundamental form is not square integrable along that generator. [proved] If this holds for a family of cones that fills an open part of the boundary, it obstructs extensions with locally square-integrable connection coefficients in that foliation. The statement for all foliations is open. If 𝔅 stays bounded, one expects a regular extension.

**Expected description of generic singularities.** [conjecture]

- 𝔅 bounded: regular boundary point.
- 𝔅 = ∞ and r → 0: central singularity. Generically it is inside a trapped region, with Schwarzschild r = 0 (local model Kasner) as an example.
- 𝔅 = ∞ and r → r₀ > 0: weak null singularity, as expected at perturbed Kerr Cauchy horizons. It is harmless because it is inextendible in the class above.

For strong censorship, the generic claim is that infinite blueshift occurs at almost every terminal boundary point.

## 5. Where the analogy breaks, and what replaces it

| Failure | Effect | Replacement |
|---|---|---|
| No bounded monotone quantity | No compactness and no self-similar tangent flows without type I | A monotone quantity whose divergence carries information (dichotomy) |
| Lorentzian signature | The boost group is noncompact, so frames can drift | Fatou argument in Step 2 of Theorem A; the boost-invariant component ρ |
| No maximum principle | No avoidance principle, no one-sided comparison of solutions | Causality: exterior changes do not reach the past of p; Raychaudhuri fixes the sign of focusing |
| Supercriticality | Small normalized mass does not give small critical curvature norm | Partial only: see section 6 |
| Cone data do not control the interior directly | χ̲̂ is free on a shear-free singular cone | Positive mass theorem, which does not see χ̲̂ |
| Instability only for rough perturbations in matter models | Stable smooth naked singularities exist with matter | Vacuum twisting forces b ≠ 0; whether this suffices for smooth data is open |
| 𝔅 is per generator, not averaged | Poles can be redshifted while other generators are blueshifted | Invariant measures and a trapped-surface theorem localized in angle |

**Area monotonicity and Penrose inequalities.** These become useful after Step 3: once p is inside a trapped region, they bound the size of the hidden region. They do not help to find the instability.

## 6. The key lemma, the attempt, and the first failing line

**Conjecture (regularity from shear only).** There is η > 0 such that, for a vacuum first singularity p with (H2), (H3), and scale-invariant bounds **on the cone C only**, if Φ(λ) < η for all small λ, then p is regular.

This removes the type I assumption from the interior. With it, every vacuum first singularity with a controlled cone would have growing blueshift.

**Attempt.**

1. Small Φ on long windows and cone bounds imply that (γ, θ, ζ, θ̲) on C is close to Minkowski cone data. The argument is Steps 1–3 of Theorem A, by compactness on the cone alone. [plausible; the needed cone norms were not worked out]
2. Repeat Step 4 with approximate data. The boundary term for φ₀ is now the difference between the two boundary operators. For slices B_λ this gives

  λ^{-1} ∫_{B_λ} |∇φ|² ≤ C·δ(η),  δ(η) → 0.  (6.1)

 No interior curvature bound enters (6.1). [proved, given line 1 and a pointwise bound for φ₀ on S]

3. Since Rm·φ = [∇,∇]φ, (6.1) makes the curvature small in the scale-invariant H^{-1} norm, provided φ stays near a full basis. That proviso needs a Poincaré inequality on B_λ.
4. **First failing line:** "λ∫_{B_λ}|Rm|² is small." The bounded L² curvature theorem needs this. Line 3 gives one derivative less. Short-pulse data show that the implication from small normalized energy to regularity is false in general. The hypothesis here is stronger, because Φ is small at **all** scales and mass does not have this monotone structure. I have no argument that uses this extra information.

**Possible ways through line 4.** (a) Use (6.1) at every nearby interior point q and every scale: this gives Morrey-type smallness of ∇φ, and the question becomes regularity for small Morrey-norm vacuum solutions. This needs Φ small for the cones of nearby points, which lower semicontinuity does not give. (b) Prove propagation of L² curvature smallness from one good scale, with a loss that the scale-by-scale smallness in (6.1) absorbs. I verified neither.

**Second failing line (instability, Step 3).** In twisted solutions the amplified region shrinks. In Kasner, generators leave the poles, where the rate is -2/3, and are amplified only near the equator, at rate 7/6. The net gain at time t is positive only in a band of width about e^{-4t/11}, because the contraction rate at the equator is 1. The trapped-surface theorem localized in angle needs a larger pulse for a narrower region, and its proof assumes a background close to flat. One must show that the power gain exceeds the power loss, on a background that is far from flat. This is not done. It is the most concrete next calculation, and it can be done numerically on the Kasner cone.

## 7. Assessment

- **Real content:** Theorem A with A1–A3, the rate formula (3.3), and agreement of (3.4) with the known scalar-field threshold.
- **Main gaps, in order:** removal of type I (section 6, line 4); trapped-surface formation from angularly concentrated amplification; smooth instead of limited-regularity data; closedness of the exceptional sets in Step 4.
- **What would refute the strategy:** a vacuum naked singularity with θ > 0 and a small enough amplification rate that it is stable in the chosen regularity class. Theorem C and A2 restrict such an example but do not exclude it for smooth data.
- **Checks still needed:** an independent reading of Step 2 and of the boundary-value problem in Step 4 of Theorem A, and a careful prior-work search on zero quasi-local mass rigidity for shear-free cones.

## Sources

- Choquet-Bruhat, Chruściel, Martín-García, "The light-cone theorem", [arXiv 0905.2133](https://arxiv.org/abs/0905.2133) (abstract-level reading).
- Grant, "Areas and volumes for null cones", [arXiv 1008.0524](https://arxiv.org/pdf/1008.0524) (abstract-level reading).
- Klainerman, Luk, Rodnianski, "A fully anisotropic mechanism for formation of trapped surfaces in vacuum", [arXiv 1302.5951](https://arxiv.org/pdf/1302.5951) (introduction read).
- Zheng, "Nonlinear stability of continuously self-similar naked singularities for the Einstein-scalar field equations I", [arXiv 2605.16235](https://arxiv.org/pdf/2605.16235) (parts of the introduction read, for the threshold only).
- Chow, "Quasilocal mass and rigidity for spin initial data sets", [arXiv 2612.15231](https://arxiv.org/abs/2612.15231) (abstract only).
- From memory, not re-read: Witten's spinor proof, Dougan–Mason and Wang–Yau quasi-local mass, Allard and White regularity theorems, the null structure and Bianchi equations.

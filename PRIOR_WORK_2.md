# Prior-work search for the seven items in `feedback/` (2026-12-28)

## 0. How to read this file

- [R] = I opened the paper and read the cited passage. [T] = I searched the full text for terms and read the hits. [A] = abstract or title only. [C] = the claim comes from another paper that I read. [I] = my own inference; no second reader checked it.
- KNOWN = the statement is published. PARTLY KNOWN = a part is published. NOT FOUND = this search found no source. NOT FOUND does not mean new.
- No verdict says that a proof is correct, in our files or in the cited papers.
- **Largest gap: I did not read Christodoulou 1994 (Ann. Math. 140, 607), 1991, or 1993.** They are behind a paywall. Statements about 1994 come from later papers. This gap affects items 2, 3, and 5.

## 1. Summary

| Item | Verdict | Closest source |
|---|---|---|
| 1. Growth rate 2⟨a⟩, k-family mode 2k² + O(k⁴) | NOT FOUND. Published theorems state the opposite. | Singh–Zheng 2605.16095, Theorem 3.1 |
| 2. Homogeneous collapse is stable | PARTLY KNOWN. "No growing perturbations", "global attractor", and "final attractor inside the black hole" are published. The rate −4/3 and the counterexample use were not found. | gr-qc/0207096, Section III A |
| 3. Condition on cone data | PARTLY KNOWN. The k-family case is known. The periodic theorem was not found. | Cicortas–Kehle 2412.09540, Section 1.4; Christodoulou 1994 [C] |
| 4. Scalar master equation | PARTLY KNOWN. The same gauge and the reduction to one variable were published in October 2026. The explicit form without a potential was not found. | Kiselev–Volkova 2610.28592, Section III C |
| 5. Mode count and infinite sequence | PARTLY KNOWN. n = 0 and 1 are known. The full pattern is known in other models. n ≥ 2 for the scalar field was not found. | gr-qc/0207096; Bizoń math-ph/9910026 |
| 6. Positivity for the threshold solution | NOT FOUND. The half-period map with φ → −φ is known. | Zenodo 23645466 (uses the map as an operator); Zenodo 25547669 (uses the half echo only to split the problem into two sectors). Corrected 2026-12-29, see 7.2 |
| 7. Two side facts | (i) KNOWN for the most part. (ii) PARTLY KNOWN; it is a short corollary. | Li 2508.07655, Theorems 1.2 and 3.2 |

### 1.1 Papers that contradict an item

1. Singh–Zheng 2605.16095 and Zheng 2605.16235 contradict item 1 for small k. Section 2.
2. The remark "ε < 0" in gr-qc/0304070, Section III D, contradicts the exponent at the past cone in item 7. REVIEW_A.md Section 4 explains why the remark is wrong. The formula in the same paper agrees with item 7.
3. Clark–Pimentel 2612.11898, Appendix D, reports that the fluid solution with two velocity zeros ends near w = 0.107. This does not contradict item 5 at w = 1. It means that the solutions with n ≥ 2 at w = 1 cannot simply be called continuations of the known fluid branches [I].

### 1.2 Ranking by my confidence that the item is new

1. Item 1. The citing papers are few. I opened six of seven, and most accept the opposite result.
2. Item 3, for periodic data that are not constant.
3. Item 6. The search terms are specific, but the statement is partly a method and not a theorem.
4. Item 5, for n ≥ 2 and for the theorem that the modes are real and simple with rate below 2. The method is standard.
5. Item 4. The explicit coefficient Z may be new. The reduction is not.
6. Item 2. Only the rate, the proof, and the use as a counterexample can be new.
7. Item 7. Little can be new.

## 2. Item 1: growth rate 2⟨a⟩ of weak singular points

Correction (2026-12-29, from `feedback/SZ_CONFLICT.md`): 2.2 item 3 and 2.3 below are wrong. There is one zero of W (our σ*), not two, and (5.110) is consistent with it. Singh–Zheng use Ric = 2∂φ∂φ, so no factor 2 differs. The wrong step is their Lemma 5.36 at σ = −1, used in Proposition 5.38.

Update (2026-12-29, `k_selfsimilar/SECOND_READ.md` 1.1 and 1.3): a second reader confirms the growing mode, with σ* > −1, for every 0 < k² < 1/3. The rate 2k² for small k comes from a different proof, valid only below a k₀ that is not explicit.

Update (2026-12-29, `lean/SinghZheng/REPORT.md` 1.1 to 1.5): Lean checks that a set of statements printed in Singh–Zheng, including Lemma 5.36 at σ = −1, is contradictory. Lean does not decide which statement is wrong. It does not prove that their Theorem 3.1 is false or that a growing mode exists.

### 2.1 Verdict: NOT FOUND

I found no linear growing mode for the k-self-similar family in any paper. I found no rate formula with the cone average of μ/(1−μ).

### 2.2 The contradiction

1. Singh–Zheng, Theorem 3.1 [R]: "Fix k² to be a sufficiently small non-zero number." For data in the localized class C^{p_k,δ}, the derivatives of φ_p − c∞, r_p − c₀r_k, and m_p − c₀m_k are bounded by powers (−u)^{α′q_k − …} with α′ > p_k. These powers are smaller than the background powers. So no admissible mode with a positive relative rate exists.
2. The same paper, Section 3.4 [R]: "we conclude the presence of exactly one scattering resonance σ = −1 for the linearized Einstein-scalar field equations". Our k-family mode is at σ* = −1 + 2k² + O(k⁴). It is close to their resonance for small k.
3. The place of the conflict is their count of zeros of the Wronskian W(σ, −1): Lemma 5.35 and Proposition 5.38 [R: statements; proofs not checked]. Proposition 5.38: for small k, "W(σ, −1) has only one zero" in their strip, at σ = −1. The count uses Rouché's theorem and their estimate (5.110), W(σ, −1) = 1 + σ/q_k + O(k). Our two zeros, σ = −1 and σ* = −1 + 2k² + O(k⁴), need a double zero in the limit k → 0. So (5.110) is the estimate to test. The product of the two factors in their decoupled model, equation (3.19) and after, has this double zero [I].
4. The authors name the risk. Section 3.4.3 [R]: their decoupled model has two zeros, and it "suggests a possible additional instability mechanism arising from the interaction between the geometry and the scalar field". Section 3.4.4 says that a cancellation, Proposition 5.14, removes the second zero. So a check should start at Proposition 5.14 and Lemma 5.35.
5. Zheng, Theorem 1.3 [R]: nonlinear stability for 0 < k² ≪ 1.
6. A growing mode in the threshold class refutes Theorem 3.1. The remaining question is whether our mode has that regularity. REVIEW_K.md Section 4.7 treats it. I did not check it.

### 2.3 Side observation on normalization [I]

Singh–Zheng write Ric = ∂φ∂φ, and their equation (2.3) agrees with that. The range k² < 1/3 and the estimate Ω² ≈ (−u)^{k²} belong to Ric = 2∂φ∂φ. With their (2.3), the cone gives Ω² ~ (−u)^{k²/2}. This is a factor 2 in the definition of k² and probably a typing convention. Check it before any comparison of formulas.

### 2.4 Correction, comment, or erratum

1. arXiv shows only version 1 of 2605.16095, 2605.16235, and 2508.07655 on 2026-12-28. No withdrawal note and no journal note is shown [R: abstract pages].
2. INSPIRE lists 6 citing papers for 2605.16095 and 7 for 2605.16235. I opened six of the seven: 2605.19143, 2607.07134, 2609.04723, 2609.15107, 2609.33168, and 2612.15843 [T]. Li–Wang 2612.00742 [A] is on Yang–Mills.
3. Four of these repeat the stability result as true: Cicortas 2605.19143 (footnote 5), Li–Li 2609.15107 ("proved stability"), Zheng 2609.33168 ("have been shown to be stable"), and Cicortas–Rodnianski 2612.15843 ("high regularity perturbations of [Chr94] still lead to naked singularities"). An–Wu 2607.07134 cites it as an extension of earlier work. None reports a doubt.

### 2.5 Closest related results

| Source | Content | Difference from item 1 |
|---|---|---|
| Li 2508.07655, Theorem 1.1 [R] | Interior perturbations in C^{p/(1−p)}, p < k², give black holes, for 0 < k² < 1/3 | Rough bumps that move to the cone. No mode and no rate |
| Li 2508.07655, Theorem 1.3 [R] | Interior BV instability of general naked singularities | BV class only |
| Li 2508.07655, Introduction [R] | "It is not known whether dispersive perturbations exist for continuously self-similar naked singularity solutions of scalar field even in numerical level." | A growing linear mode is relevant to this question. It does not prove dispersal |
| Singh 2402.00062 [T] | Other mode instabilities "could arise for small, but finite, values of k" (quoted in PRIOR_WORK.md 3.2) | A remark on a possibility |
| Liu–Li 1710.02922 [R: introduction] | Exterior BV instability with a direct proof | No interior mode |
| An–Tan 2402.16250 [A] | Weak censorship with charge, AC class | No rate |
| Cicortas 2605.19143 [T] | 2+1 dimensions, blueshift in C^k | Different dimension; exterior mechanism |
| Li–Li 2609.15107 [T]; An–Wu 2609.04723 [T]; An–Zhang (see 3.4) | Perturbations without symmetry, or other questions | No spherical mode |

Li–Li 2609.15107 [R] states that the theorem of Zheng "implies that perturbations above the threshold cannot result in dispersion". Item 1 would remove this conclusion for the modes that disperse.

## 3. Item 2: homogeneous collapse

### 3.1 Verdict: PARTLY KNOWN

### 3.2 Known parts

1. Brady–Choptuik–Gundlach–Neilsen, gr-qc/0207096 [R]:
   - Section II D: "we also searched for unstable modes of the CSS solution with 4πκ² = 1/3, but found only the two gauge modes as expected." The two modes have rates 1 and 0.
   - Section III A: "It has no growing perturbations and is therefore a global attractor. The singularity in this cosmological solution is velocity dominated. Thus, as one approaches the spacelike singularity, the evolution of each point in space decouples from that of neighboring points and evolves approximately as a Friedmann solution."
   - Same place: "In general, we expect this solution to be the final attractor inside the black hole as the central singularity is approached."
   - So the numerical result of SMOOTH_CASE.md 1.6 confirms a published expectation. It is not a new claim.
2. Christodoulou 1994 contains the solution itself in closed form [C: gr-qc/0207096].
3. Harada–Maeda gr-qc/0311014 [T]: the collapsing flat Friedmann solution is stable against the kink mode. Maeda–Harada gr-qc/0412040 [A] treats the same question.
4. Beyer–Oliynyk 2112.07730 [R: abstract and introduction]: localized nonlinear stability of the scalar-field Friedmann solution on truncated cone domains. The perturbed solutions are "asymptotically pointwise Kasner". Beyer–Oliynyk–Zheng 2502.09210 [A] extends the localized result to the subcritical Kasner range.
5. Rodnianski–Speck 1407.6293 and 1407.6298 [A]: linear and nonlinear stability near this solution on the torus.
6. Clark–Pimentel 2612.11898, Table 1 [R], and Harada–Maeda gr-qc/0101064 (via PRIOR_WORK.md 4.3): the Friedmann solution also has no growing mode for isothermal fluids.

### 3.3 Parts that I did not find

1. The decay rate −4/3 and the bound (1+T)e^{−4T/3}. The background theory is standard. For an equation of state p = ρ the curvature perturbation satisfies a Bessel equation of order 0, and spatial gradients give the factor. An expert would call the rate a short computation [I].
2. A proof that every smooth growing mode is a symmetry, on the past cone of one point.
3. The use of this solution against arguments that use only the interior. The published sentence "no growing perturbations" implies the counterexample at once. State it as an observation that uses gr-qc/0207096.
4. A theorem that the center of generic spherical collapse approaches this solution.

### 3.4 Structure of the singularity

1. W. Li 2304.04802 [R: introduction, Section 7.2 in part]: Kasner exponents at each point of a spacelike singularity in this model. The paper excludes the center point: "Our analysis is valid for the whole spacelike singularity S, excluding the first singularity at the center." So the center statement is open in that paper.
2. An–Zhang 2003.13330 [A]: polynomial upper bounds for blow-up in spherical symmetry.
3. Burko gr-qc/9803059 [R: abstract; T]: homogeneous model and numerical agreement at points of the singularity. Guo 2011.14853 [T]: the spacetime near the center is conformally flat just before and at the start of the singularity. This is numerical evidence for the same picture.
4. Christodoulou 1991 and 1993: not opened.

## 4. Item 3: condition on the cone data

### 4.1 Verdict: PARTLY KNOWN

The case of constant cone data is known. I did not find the theorem for periodic data, the condition θ₀ ≥ 1, or the relation between ⟨ζ⟩ and ⟨ζ²⟩.

### 4.2 Known parts

1. Cicortas–Kehle 2412.09540, Section 1.4 [R]: "for the k-self-similar and twisted self-similar examples of naked singularities, the construction of the exterior region already restricts the regularity of the spacetime to C_v^{1,γ} for some γ > 0 at C₀⁻". So the statement "the smooth exterior of the k-family is not naked" is in the literature for the known naked range. It is stated as a remark, without a proof or a citation.
2. Christodoulou 1994 [C]:
   - Singh 2210.11325, Appendix A.3 [R]: for each k a one-parameter family of exterior extensions exists, and Christodoulou "studies the whole set of possible extensions".
   - Bedjaoui–LeFloch–Martín-García–Novak 1008.4238, Introduction [R]: naked for 0 < k² < 1/3 and a range of the second parameter. "For 1/3 ≤ k² < 1 the future light-cone of O collapses to a line, which provides an example of a null singularity not preceded by an event horizon."
   - Zhang–An 1509.07954, Section IV B [R]: "This numerical result agrees with Christodoulou's rigorous argument that, in massless scalar fields, naked singularities only exist when κ² < 1/3." At κ² = 1/3: "No naked singularity arises in this critical case."
   - So REVIEW_SMOOTH_CASE.md 8.2 and 8.3 (exteriors for k² ≥ 1/3, and the exceptional orbit) should be treated as known until someone reads the 1994 paper. SMOOTH_NAKED.md 1.3 can also be there.
3. Brady gr-qc/9409035 [R: Sections II and III]: the phase plane for all κ. At 4πκ² = 0.49 all continuations except one reach an apparent horizon. This part is numerical ("I have no analytic proof").
4. gr-qc/0207096 [R]: the smooth continuation at 0.577 has an apparent horizon at x ≃ 1.2.

### 4.3 What Cicortas–Kehle do and do not state [R: Sections 1.1 to 1.6; the rest through papers/gemini/CICORTAS_KEHLE.md]

1. They give a sufficient condition: small data that are periodic in φ. Periodic φ means ⟨ζ₀⟩ = 0.
2. They contrast θ of size 1/k in the k-family with small θ in their solutions.
3. They do not state a necessary condition on the cone data for the absence of trapped surfaces. A text search for "necessary" gives no such statement.
4. The word "alternating" and the comparison of ⟨ζ₀⟩ with ⟨ζ₀²⟩ do not occur.

### 4.4 Other sources

1. Martín-García–Gundlach gr-qc/0304070 [R: Sections III B to III D; T for the rest]: expansion with a free periodic function Û_ε and the exponent ε = 2⟨V₀²⟩/(1 − 2⟨V₀²⟩). So SMOOTH_NAKED.md 2.1 (the non-smooth term has a free periodic coefficient function) is KNOWN in this form. It was written for the Cauchy horizon, and the authors say that "A similar analysis" applies to the past cone. They do not treat trapping as a function of cone data. The zero average of U and V follows there from the half-period symmetry.
2. Reiterer–Trubowitz 1203.3766: not opened. Zenodo 24226610 [R: record text; T] claims that the exterior of their solution has no trapped spheres. This is one example, not a condition on data.
3. Cicortas–Rodnianski 2612.15843 [T]: 2+1 dimensions, different scaling.
4. Li 2508.07655, Theorem 3.2 [R]: trapping from rough outgoing data. It is not a condition for smooth exteriors.

## 5. Item 4: scalar master equation

### 5.1 Verdict: PARTLY KNOWN

### 5.2 Closest source: Kiselev–Volkova, arXiv:2610.28592 (20 October 2026) [R: Sections I to III E and IV A]

1. Title: "Monopole stability of time-dependent, spherically symmetric backgrounds in Horndeski theory". The class contains the massless scalar field with Einstein gravity.
2. They perturb "an arbitrary time-dependent, spherically symmetric background". They impose K = χ = 0, that is δr = 0 and δφ = 0. This is our gauge "fixed (r, φ)".
3. Their condition (17) is J′π̇ − J̇π′ ≠ 0. This is dr∧dφ ≠ 0, our condition for the gauge.
4. They obtain equation (28), a quadratic action for one variable Q: K_tt Q̇² + K_tr Q̇Q′ − K_rr Q′² − V₀Q².
5. They do not write V₀: it is "omitted". They study only high-energy modes.
6. So the following is known: the gauge, the single degree of freedom, and a second-order variational equation for it on every such background. INSPIRE lists no citing paper yet.
7. Not in that paper: the form div(Z∇X) = 0 without a potential, the explicit Z, the relation to δm and to δφ at fixed (r, m), and the order of the zeros and poles.
8. I did not derive the relation between Q and V. They describe the same degree of freedom in the same gauge, so a relation must exist, but it can contain derivatives.

### 5.3 Cosmological analog [I: short hand computation]

1. On a flat Friedmann background with a massless field, Z = H²R⁴ with R = a x. So Z = x⁴H²a⁴.
2. The comoving curvature perturbation 𝓡 has the weight z² = a²φ̇²/H². The Bardeen potential Φ gives Y = aΦ/H, with the weight 1/z². This is the second standard variable of Mukhanov (u, with θ = 1/z).
3. With V = δm at fixed (r, φ) = a x²∂_xΦ, one gets X ∝ (1/x)∂_xY, because a³φ̇ is constant. The weight of (1/x)∂_xY is x⁴/z² ∝ x⁴H²a⁴. This equals Z.
4. So item 4 is a spherical analog of the equation for the **Bardeen potential** (weight 1/z²). It is not directly the analog of the Mukhanov–Sasaki equation for 𝓡 (weight z²). The two are related by a first-order duality. A numerical test at K = 1/3 with one Fourier mode agrees: the residual is 6e−17 with weight x⁴/abs(η), and 0.5 with weight x⁴abs(η). Do not write "exactly the Mukhanov–Sasaki form" without this correction.
5. The variable V = δm at fixed (r, φ) is then the mass of the comoving density perturbation, through the Poisson equation.
6. I found no paper that states this analogy for a general spherical scalar-field background, or for Lemaître–Tolman–Bondi with a scalar field.

### 5.4 Other sources

| Source | Content | Relation |
|---|---|---|
| Gundlach–Martín-García gr-qc/9906068, Section III E [R] | l = 0 perturbations: "no remnants of gauge-invariance". They fix k = 0 (δr = 0) and keep a system of matter equations: "much messier than the l ≥ 2 perturbations" | No single equation. It shows that the simple form was not known to them in 1999 |
| Brizuela 1505.05278 [R: abstract, introduction; T] | Hamiltonian master variables on a dynamical background with a massless scalar field | Polar modes with general l. It does not isolate l = 0. No Z form seen |
| Cremona–Pizzocchero–Sarbach 1911.13103 [R: abstract] | Gauge-invariant spherical perturbations with a scalar field reduced to one wave equation | Static backgrounds, phantom field |
| Tugay–Zhdanov–Taistra 2610.04360 [R] | One radial master equation in divergence form with a potential | Static backgrounds, δr = 0 |
| Chaverra–Ortiz–Sarbach 1209.3731 [R: introduction] | Covariant formalism for general spherical backgrounds | l ≥ 2 for the metric part |
| Frolov gr-qc/9704040 [T] | Exact spherical perturbations of the Roberts solution | One background (κ = 0), no general equation |
| Gerlach–Sengupta | Seen only through the papers above | l ≥ 2 invariants |
| Hayward; Harada–Maeda; Garriga–Montes–Sasaki–Tanaka | Searched by query, not opened | Unknown |

### 5.5 Advice

Cite 2610.28592 as the first general reduction. Claim only the explicit equation, its weight, and its use.

## 6. Item 5: mode count and infinite sequence

### 6.1 Verdict: PARTLY KNOWN

Update (2026-12-29, our own results after this search):
1. `feedback/AMPLITUDE_CONE.md` 1.6 with `feedback/REVIEW_AMPLITUDE.md` 1.1: every smooth self-similar interior with 0 < k² < 1 and k² ≠ 1/3 has a growing smooth spherical perturbation with real rate 1 < λ < 2. The proof is computer-assisted. One referee of this project checked and repaired it.
2. `feedback/SS_EXTERIOR.md` 1.6: no smooth self-similar interior with k ≠ 0 has a smooth exterior in which the singular point is naked. This proof has no second reader.
3. Read Christodoulou 1994 before any novelty claim on either result.

### 6.2 Known for this model

1. n = 0 (K = 1/3): no physical growing mode. n = 1 (K ≃ 0.577): one, λ = 1.0654 ± 0.0005. gr-qc/0207096, Table I [R].
2. The same paper "expects to find analytic solutions for isolated values of κ". It reports only these two. I found no later value. Harada–Maeda gr-qc/0311014 [T] and Clark–Pimentel 2612.11898 [T] also name only these two for the scalar field or w = 1.
3. Brady gr-qc/9409035 [R] classifies the phase plane for 4πκ² < 1 and > 1. He does not ask which interiors are analytic at the past cone. He finds a transition at 4πκ² = 1 with "decaying oscillations" about the fixed point for larger κ. This fits a sequence with K → 1 [I].

### 6.3 Known in related models

| Model | Infinite family | n-th member has n growing modes | Source |
|---|---|---|---|
| Wave maps from 3+1 Minkowski space to S³ | proved | proved, by a self-adjoint operator and Sturm–Liouville theory | Bizoń math-ph/9910026, abstract and Section 4 [R] |
| SU(2) sigma model with gravity | proved, analytic inside the past cone, for coupling below 1/2 | numerical | Bizoń–Wasserman gr-qc/0201046, Theorem 1 [R]; review 0711.4620, Section 4.1.2 [R] |
| 2+1 gravity with a scalar field | explicit family, integer n | n − 1 growing modes, explicit | Garfinkle–Gundlach gr-qc/0205107 [R: relevant section] |
| Newtonian isothermal gas (Hunter solutions) | proved for a subset (Sandine 2310.18870) [A] | numerical for A, B, C, D: 1, 2, 3, 4 | Maeda–Harada gr-qc/0109095, Table II [R] |
| Relativistic fluid, small w | numerical | numerical for 0, 1, 2 | gr-qc/0101064; 2612.11898, Table 1 [R] |
| Relativistic fluid, w = 1/3 | "there exists a sequence of self-similar solutions"; found with 3, 5, and 7 zeros | not counted | Koike–Hara–Adachi gr-qc/9607010, Section IV F [R] |

Clark–Pimentel 2612.11898, Section 2.3 [R]: "It is consequently conjectured that the higher relativistic Hunter solutions also possess progressively more growing modes ... However, this correspondence has not been established beyond GRHB."

So the pattern "n-th solution has n growing modes" is a known conjecture for fluids. For our model it is the case w = 1, up to the sign of the density. The Sturm method is Bizoń's method. The symmetry λ → 2 − λ also has a counterpart there: his eigenvalue problem has the symmetry λ → −λ.

### 6.4 Not found

1. Analytic scalar-field or stiff-fluid interiors with n ≥ 2 (K = 0.6969, 0.7656, 0.8094, and so on).
2. A proof of an infinite sequence for this model.
3. A proof that modes with rate above 1 are real and simple with rate below 2, with gravity. In Bizoń's model gravity is absent. In the gravitational models the counts are numerical, except in 2+1 dimensions, where the solution is explicit.
4. The proof that no such mode exists for K ≤ 1/3.

### 6.5 Point to check [I]

Clark–Pimentel label solutions by zeros of the fluid velocity relative to constant r. In our notation such a zero is ⟨∇r, ∇φ⟩ = 0. COUNTING.md 2.6.3 proves that A has no zero in the interior. In the fluid papers the count uses the whole constant-time slice, beyond the sonic point, so there is no direct conflict. It means that the fluid label (number of velocity zeros) and our n are different labels at w = 1.

### 6.6 Not opened

Foglizzo–Henriksen 1993, Ori–Piran 1990, Carr–Coley–Goliath–Nilsson–Uggla, Maison, Neilsen–Choptuik. I know them only from the reviews above. Foglizzo–Henriksen reach w = 9/16 with several profiles [C]. A stiff-fluid table in one of them is possible but not reported by the reviews.

## 7. Item 6: positivity for the threshold solution

### 7.1 Verdict: NOT FOUND

1. No hit for "Krein–Rutman" in gr-qc on arXiv, and no relevant hit on Zenodo.
2. No paper states that δm at fixed (r, φ) of the growing mode has one sign.

### 7.2 Known part: the half-period map with φ → −φ

1. Sun, Zenodo 23645466 (2026-10-25) [R: record text; T]: finds "the state that a standard null-coordinate evolution code returns to minus itself after half a period", and computes the spectrum of the linearized map. One growing mode; the slowest decaying mode has λ = −0.895 ± 0.010.
2. Gonçalves, Zenodo 25547669 (2026-12-22, version 3) [R: record text; T]: claims a computer-assisted proof of exactly one growing mode, real and algebraically simple, with rate in [2.674040, 2.674115]. It splits the problem into two sectors by the half period. It uses Perron vectors only for matrix norm bounds.
   - Correction (2026-12-29, `papers/ZENODO_THRESHOLD.md` 3.2): of these two records, only Sun uses the half-echo map as an operator. The operator of Gonçalves is the linearized evolution system in periodic coordinates.
3. So the conclusion that Krein–Rutman would give (real, simple, dominant) is already claimed by another method.
4. Added 2026-12-29, from `papers/ZENODO_THRESHOLD.md` Sections 4, 6, and 7. Three more groups of December 2026 claim computer-assisted proofs. All use the half-echo map as an operator. AI systems produced most of each work. None is refereed, and we did not audit them.
   - Hernanz, GitHub marcoshernanz/critical-collapse (2026-12-21): exactly 3 multipliers with modulus above 3/5.
   - Matuzas, Zenodo 25566023 (2026-12-23): exactly 4 multipliers with modulus at least 0.7, all simple; the growing one is m = 100.15346.... Zenodo 25605047 (2026-12-24) uses this paper for explicit pulses.
   - Kuang, GitHub physics-commons issue 8444 (2026-12-26): exactly 4 multipliers with modulus above 1/2, on C^k functions with k ≥ 2.
   - Each group encloses the background and the linear evolution over a half echo, bounds all other multipliers, and claims that the nonlinear threshold set is a hypersurface.
   - Consequence: our planned computer-assisted proof for the threshold solution is dropped. It would prove a weaker statement.

### 7.3 Related positivity arguments

1. Bizoń math-ph/9910026 [R]: the first member of the family has one growing mode. By Sturm theory the lowest eigenfunction has no zero. This is a positivity argument in a self-similar problem without gravity.
2. Koike–Hara–Adachi gr-qc/9607010 [T]: uniqueness of the growing mode by a numerical Lyapunov analysis, not by positivity.
3. Maeda–Harada gr-qc/0109095, Section III [R]: the density mode of Hunter (A) has a node and the velocity mode has none. They link the sign of the perturbation to collapse or dispersal. This is an observation of the same type for a Newtonian gas.

### 7.4 Limit of this item

FLOQUET_COUNT.md 7.4 says that a map with a simple dominant eigenvalue always has some invariant cone. So the formulation has content only with an explicit cone. The one-sign observation is numerical.

## 8. Item 7: two side facts

### 8.1 (i) Exponent ⟨a⟩/(1−⟨a⟩): KNOWN for the most part

1. Li 2508.07655, Theorem 1.2 [R]: "For any p ∈ (0, k²), the k-self-similar solutions of naked singularities are unstable under C^{p/(1−p)} exterior perturbations". For the k-family this is the exact exponent.
2. Li, Theorems 2.1 and 3.2 [R: statements and use; proofs not checked]: these results do not assume self-similarity. They need Ω₀² ≤ |u|^{p_e} on the cone, bounds on the data, and p < p_e. The range is p < 1/3 in the text. A footnote says that p < 1/2 also works. REVIEW_A.md 5.1 has the comparison: p_e is ⟨a⟩.
3. Remark 3.2 of Li [R]: every t ≠ 0 gives trapped spheres arbitrarily close to O. So both signs are covered.
4. gr-qc/0304070, equation (42) [R]: ε = 2⟨V₀²⟩/(1 − 2⟨V₀²⟩) is the first non-integer power at a light cone of an echoing solution. It is the same exponent, in another role.
5. Zheng 2605.16235 [R: introduction] calls the exponent of the k-family the threshold and states stability at and above it for small k. Li–Li 2609.15107 [R] says that these results "justify that the regularity C^{k²/(1−k²)} is a genuine threshold regularity".
6. Christodoulou 1999: BV perturbations, no Hölder threshold (FEEDBACK.md Section 2.1).
7. New at most: the statement in terms of ⟨a⟩ for a non-self-similar or echoing cone, the range 1/2 ≤ ⟨a⟩ < 1, and the proof without a bound abs(ζ) ≤ 1.

### 8.2 (ii) Smooth naked data as limits of smooth black-hole data: PARTLY KNOWN

1. Li, Theorem 1.1 [R], gives black-hole data that converge to the naked data in C^{p/(1−p)}, for the k-family. Remark 1.4 [R] makes the perturbed data C¹ by a cutoff.
2. Li, Remark 3.1 [R]: "To construct C¹ (or even smooth) perturbations (but close to the original data only in C^{p/(1−p)}), we can choose a larger |t| and then make a cut off". This is the mechanism of item 7 (ii).
3. After Theorem 1.3, Li [R] shows that data that disperse or form a black hole are dense in the AC class, in the BV norm. He does not show that black-hole data alone are dense: the approximating C¹ data "could" all disperse.
4. Liu–Li 1710.02922 [R: introduction]: exterior BV instability, with a sequence of cones that satisfy the trapping condition. No Hölder statement.
5. I did not find the sentence for a **smooth** naked singularity. No such 3+1 scalar-field solution was available to Li in 2025; he calls the rigorous construction "still open". With an echoing solution as background, the sentence is a corollary of Li's Theorem 3.2 and Remark 3.1, within his range of p [I].
6. An's lecture notes: I found none by two web queries. This part is unresolved.

## 9. Search log

| Channel | Queries |
|---|---|
| INSPIRE, cited-by lists | 2605.16095 (6), 2605.16235 (7), 2508.07655 (11), 2412.09540 (11), gr-qc/0207096 (38), 2112.07730 (23), gr-qc/0304070 (49), 1505.05278 (9), 1911.13103 (15), 2610.28592 (0): titles read. gr-qc/9906068 (87): the newest 40 titles. Lists for 2612.33501, 2605.19143, gr-qc/9409035, 1710.02922, 1710.02422, gr-qc/0101064 were fetched but I did not read them completely |
| INSPIRE, title queries | Christodoulou 1994; Brady and scalar field collapse; perturbations of scalar field collapse; self-similar scalar field critical; Roberts solution perturbations |
| arXiv API | about 70 abstract or author queries. Subjects: naked singularity with scalar field and instability; self-similar; Choptuik (newest 30 of 115); critical collapse with unstable mode; discretely self-similar; Krein–Rutman in gr-qc; growing modes; past light cone with trapped surface; Lemaître–Tolman–Bondi with master or linear perturbations; Mukhanov–Sasaki with spherical symmetry; comoving curvature perturbation; radial, monopole, and spherical perturbations; Horndeski with time-dependent spherical background; reduced phase space; stiff fluid with self-similar; Hunter; Larson–Penston; Sturm; Kasner; velocity dominated; Friedmann attractor; kink instability; Hölder. Authors: Bizoń, Glogić, Cicortas, Junbin Li, Xinliang An, Christodoulou |
| arXiv, recent windows | gr-qc self-similar since 2026-11-01 (11); math.AP naked singularities since 2026-10-01 (1); math.AP scalar field collapse since 2026-09-01 (2); all math.AP Choptuik (3) |
| Zenodo API | 13 queries, newest and best match, 15 records each. Hits: 25547669, 24845615, 24843859, 23222363, 23645466, 24226610, 25582424. The other queries gave zero or irrelevant records |
| OpenAlex | 2 full-text queries: scalar field, self-similar, naked singularity, instability, mode since 2026 (30 hits, 25 titles read); Mukhanov–Sasaki with spherical collapse (25 hits) |
| Web search | 14 queries: at least one for each item |

Exact arXiv query strings that gave zero hits, for items 4 and 6: "gauge-invariant" + "spherically symmetric" + "master equation" + "scalar field" + collapse; "Krein-Rutman" in gr-qc; "Mukhanov-Sasaki" + "spherically symmetric"; "comoving curvature perturbation" + "spherically symmetric" + collapse; "scalar field" + "inhomogeneous background" + "curvature perturbation"; "self-similar" + Einstein + Sturm; "trapped surfaces" + "discretely self-similar"; exterior + "naked singularity" + "necessary condition".

### 9.1 How much of each main paper I read

- Read in the relevant sections: gr-qc/0207096, gr-qc/9409035, 2412.09540, 2508.07655, 2605.16095, 2605.16235, 2610.28592, 2610.04360, gr-qc/0304070, 2612.11898, 1008.4238, 1509.07954, math-ph/9910026, gr-qc/0205107, gr-qc/0109095, gr-qc/9607010, 0711.4620, gr-qc/0302004.
- Read in abstract and introduction only: 1710.02922, 2112.07730, 2304.04802, 1505.05278, 1209.3731, 1911.13103, gr-qc/0201046.
- Text search only: 2609.04723, 2607.07134, 2609.33168, 2609.15107, 2605.19143, 2612.15843, 2402.00062, gr-qc/0311014, and the three Zenodo papers.

## 10. Limits

1. Christodoulou 1991, 1993, and 1994 were not read. Read the 1994 paper before any novelty claim on items 2, 3, and 5. It contains the full phase-plane analysis.
2. Not opened: Reiterer–Trubowitz 1203.3766, 1510.05310, An–Tan, Foglizzo–Henriksen, Ori–Piran, Maison, Gerlach–Sengupta, Hayward.
3. arXiv queries search abstracts, not full texts. A lemma inside a long paper can be missed. This matters most for items 4 and 5.
4. I did not use Google Scholar, MathSciNet, zbMATH, or GitHub in this search. PRIOR_WORK.md Section 6 lists channels that failed earlier.
5. Zenodo search is weak. Some two-word queries returned zero records although related records exist.
6. AI-assisted groups post often. Repeat the searches for items 1, 4, and 6 before any announcement.

## 11. What to do with this

Update (2026-12-29): item 1 below is done. The wrong step is found on the Singh–Zheng side (Lemma 5.36 at σ = −1, used in Proposition 5.38); see `feedback/SZ_CONFLICT.md`, `lean/SinghZheng/REPORT.md`, and `k_selfsimilar/SECOND_READ.md`. A blind second reader is still owed.

1. Item 1: ask a second reader to compare our mode with the function class in Singh–Zheng Theorem 3.1, and to test their Proposition 5.14 and Lemma 5.35, where the second zero is excluded. Until the wrong step is found on one side, this is a conflict between two results.
2. Item 2: cite gr-qc/0207096 in SMOOTH_CASE.md and remove any claim that stability is new.
3. Item 3: read the 1994 paper; present the periodic theorem as the new part.
4. Item 4: cite 2610.28592 and correct the Mukhanov–Sasaki comparison (5.3).
5. Item 5: cite Bizoń for the method, and Koike–Hara–Adachi and Clark–Pimentel for the conjectured pattern.
6. Item 7: cite Li for both facts.

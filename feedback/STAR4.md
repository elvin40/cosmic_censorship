# Amplitude ordering without symmetry (2026-12-30)

One author, no second reader. Scripts and logs: `star4/`. Earlier notes: SHARP.md (Part 2, Section 15), step4/STEP4.md.
Labels: PROVED (argument given here), PROVED FROM CITED ESTIMATES (argument given here, input is a published estimate that I read but did not check), FORMAL, NUMERICAL, HEURISTIC, CITED, CONJECTURE, REFUTED. UNVERIFIED = from memory.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | If one foliation by outgoing null hypersurfaces has trχ > 0 at every point of a region, the region contains no closed trapped surface of any shape (3.2). | PROVED |
| 1.2 | **Short pulses have a sharp threshold at leading order.** Let M₀(ω) = ∫abs(χ̂₀)² and let R₀ > 0 solve R − ΔR + abs(∇R)²/R = M₀/2 on S². With cutoff radius b, the threshold is s_b² = b / min R₀. For each η > 0 and small δ: no closed trapped surface for s² < s_b² − η, and a trapped surface for s² > s_b² + η (3.4). | PROVED FROM CITED ESTIMATES |
| 1.3 | So amplitude ordering holds for short pulses, except possibly in a window around s_b that shrinks to a point as δ → 0. | PROVED FROM CITED ESTIMATES |
| 1.4 | Inside the window, a trapped section of the last incoming cone with bounded C² norm persists when s increases, if the solution is differentiable in s with the same bounds (3.6). | PROVED UNDER THAT ASSUMPTION |
| 1.5 | At leading order trχ is linear and decreasing in s². On the first cone it is exactly concave in s and in s². | PROVED on the first cone; leading order CITED |
| 1.6 | **The conjecture for general data is probably false.** A three-beam arrangement collapses in a short interval of amplitudes and not above it (5.2). | HEURISTIC counterexample; arithmetic checked |
| 1.7 | On spacelike data the statement fails if s is the amplitude of the seed in some standard constructions. On one branch of data, larger seed amplitude leads from collapse to dispersal (5.7). | REFUTED, NUMERICAL, CITED |

1.8 **Consequence.** Ordering is a property of one focusing pass. It is not a property of the vacuum equations for general data. This agrees with all exact tests, since each of them has only one focusing pass.

## 2. Precise statement and gauge dependence

### 2.1 Setting

- 2.1.1 *Two null hypersurfaces.* H₀ is outgoing, H̲₀ is incoming. They meet in the unit round sphere S. H̲₀ is a Minkowski light cone with r = 1 − u. On H₀ let v be the affine parameter with v = 0 and trχ = 2 on S. Let ξ(v,ω) be the shear in a frame that is parallel along each generator.
- 2.1.2 *Vertex version.* H₀ is the future cone of a point o. The affine parameter is normalized by a unit timelike vector T at o, and q = ½trχ ~ 1/v.
- 2.1.3 *Scaled:* ξ → sξ. *Held fixed:* the function ξ, the affine normalization, the data on H̲₀, and the end section v = v₁(ω). For Einstein–scalar data, scale (ξ, ∂_vφ) → (sξ, s∂_vφ).
- 2.1.4 The equation on H₀ is q′ = −q² − s²e, e = ½abs(ξ)² + 4πT_vv. Require s < s_foc, the first s with a focal point on H₀ up to v₁.
- 2.1.5 *Domain.* D_s(u₁) is the part of the maximal development with 0 ≤ v ≤ v₁ and 0 ≤ u ≤ u₁. Here u labels the outgoing cones by their section of H̲₀. So the domain has a geometric definition: H̲₀ is the same for all s.

**Conjecture (A) (amplitude ordering).** If s₁ < s₂ < s_foc and D_{s₁}(u₁) contains a closed trapped surface, then D_{s₂}(u₁) contains one.

### 2.2 Gauge choices

| choice | effect on the family s ↦ data | is (A) invariant? |
|---|---|---|
| affine change v → a(ω)v + b(ω), independent of s (another vector T, another section) | ξdv is invariant, so scaling commutes with the change | yes, but the end section and the cutoff change. (A) must be asked for every section |
| non-affine parameter f(v,ω), independent of s, with its inaffinity held fixed | same family | yes |
| parameter that depends on the solution (area radius, or fixed Ω on H₀) | another curve in the data space | no |
| foliation of H₀ by sections | the shear at a point of a null hypersurface does not depend on the section, for a fixed generator vector | yes |
| parallel frame against the seed exp(sH) for the conformal metric | different curves if the polarization rotates along a generator. The seed also needs a reference metric | no |
| scaling the news at past null infinity, Minkowski before the pulse | linear, and the news does not change under a supertranslation. The shear tensor does | yes for the news |
| foliation of the interior | trapped surfaces are geometric | yes, except for the cutoff u₁ |
| spacelike data | constraints are nonlinear, and s·d depends on the parametrization | no; it can be two-valued (5.7) |

- 2.2.1 All choices agree on one point: e(v,ω;s) is nondecreasing in s (SHARP.md 15.2.2). On H₀ in the area-radius gauge, ∂_v r = C exp(−∫r s²e_r dr) also decreases in s, but it never reaches 0. So the first cone never contains a trapped section in that gauge. PROVED.
- 2.2.2 **A stronger gauge-free form is false.** It would say: if e₂ ≥ e₁ pointwise on H₀, a trapped surface for data 1 implies one for data 2. In spherical symmetry two data with the same e have thresholds 1.0975 and 0.9636 (SHARP.md 15.4.2). Take the first datum with s = 1 and the second with s = 0.97. The first has larger e and is untrapped. The second is trapped. REFUTED (NUMERICAL).
- 2.2.3 So no proof of (A) can use only the monotonicity of e on the first cone. It must follow the shear on later cones.

## 3. Short pulses

### 3.1 Sources, read at the point of use

Notation: I(ω) = ∫₀^δ abs(χ̂₀)² du̲. "Upper bound" is the hypothesis that gives existence.

| source | sufficient condition | upper bound | monotone in s? |
|---|---|---|---|
| Christodoulou 0805.3880, Theorem 17.1 | abs(u₀)²∫e du̲ ≥ k for every ω, e = ½abs(χ̂)², 1 < k ≤ 2. Trapped sphere near r = 1 | δ^{1/2}F(M₈) < k − 1, F nondecreasing, M₈ a norm of the seed | lower bound: yes. Smallness: only for δ < δ(S), uniform for s ≤ S |
| Klainerman–Rodnianski 0912.5097, Theorem 2.7 | their (13): I > 2(r₀−u)/r₀² | (25), and angular derivatives ≤ ε in (31) | lower bound: yes. The ε hypothesis scales like s, so it can fail for larger s |
| Klainerman–Luk–Rodnianski 1302.5951, Theorems 3 to 5 | sup I > 0; or I ≥ M_* on a ball of radius ε, with cutoff r_* = c₀M_*ε⁵; or inequality (20) for a section R | short-pulse bound with constant B | yes: M_* scales as s². δ must be small for the largest s |
| An–Luk 1409.6270, Theorem 1.3 | inf I ≥ 4bδa^{1/2}. The sphere u = bδa^{1/2} is trapped | norm of χ̂₀ ≤ a^{1/2}, b₀ ≤ b ≤ a, δa^{1/2}b < 1 | yes, see 3.1.1 |
| An 1903.02967, Theorems 1.3 and 1.4 | abs(u_∞)²I ≥ δa. The sphere u = −δa/4 is trapped | a^{−1/2}-norm ≤ I⁽⁰⁾, a ≥ a₀(I⁽⁰⁾) | yes, with the same I⁽⁰⁾ |
| An–Han 2010.12524, Theorem 1.5 | profile f ≥ m on a ball, 0 ≤ f ≤ 1. Unique marginal surface on each incoming cone | scale-critical, with a, b | yes in m; the bound f ≤ 1 can be any fixed constant (their footnote) |
| Shen–Wan 2506.16117; Li 2610.26320 | several separate short pulses; collision of two beams | δ small | not a one-parameter statement |

- 3.1.1 *An–Luk* [PROVED]. Replace a by s²a. The norm bound scales as s. The left side of the lower bound scales as s² and the right side as s. So the condition stays true for larger s, as long as δ s a^{1/2} b < 1. The new trapped sphere has larger u in their convention (larger radius). So it lies inside the old domain.
- 3.1.2 So **each condition is monotone, but each theorem covers only a bounded range of s for fixed δ**.
- 3.1.3 The task named arXiv:1207.3164 as An's paper. That number is Li–Yu, on Cauchy data. An's papers are 1207.5271 (uniform criterion), 1903.02967, and 2010.12524 with Han.

### 3.2 The converse direction

- 3.2.1 **Lemma [PROVED].** Let u be smooth with null gradient, increasing to the future, and let trχ > 0 for its outgoing level sets at every point of a region U. Then U contains no closed trapped surface.
 Proof. Let Σ ⊂ U be closed, and let p be a minimum of u on Σ. Then ∇u is normal to Σ at p. Put K = −∇u. It is future null and T_pΣ is tangent to the level set. The trace of ∇K over T_pΣ is the expansion of the level set, and so
 (3.1) θ_K(Σ)(p) = trχ(p) + Δ_Σu(p) ≥ trχ(p) > 0.
 A trapped surface has θ < 0 for both future null normals. ∎
- 3.2.2 This is a standard type of argument. I claim no novelty.
- 3.2.3 *Published results for small data.* Christodoulou–Klainerman: small data give complete solutions, so no trapped surface (as quoted in An–Luk, Section 1). Lindblad–Rodnianski: same in wave coordinates [title and citation only]. Luk–Moschidis 2204.09855, Theorem 1.1: data close to Minkowski in B^{3/2}_{2,1} contain no trapped surface; "does not directly address the evolution problem".
- 3.2.4 *Sharp in the lower bound?* In Klainerman–Luk–Rodnianski, Corollary 1, condition (26) is necessary and sufficient for the spheres S_{u,δ} up to O(δ₀). Nothing there excludes other surfaces. Section 3.4 does this.

### 3.3 Leading order in s and δ

Hierarchy for a pulse δ^{−1/2}f(u̲/δ,ω), u of size 1. First entry: order in δ. Second: lowest powers of s.

| quantity | size | power of s | enters trχ through |
|---|---|---|---|
| χ̂ | δ^{−1/2} | s | main source |
| trχ − 2/r | 1 | s² | — |
| η, η̲, χ̲̂ | δ^{1/2} | s | transport of χ̂ |
| trχ̲ + 2/r, ω̲, log Ω | at most δ^{1/2} | s, s² | transport of χ̂ |
| α, β | δ^{−3/2}, δ^{−1/2} | s | — |

The sizes are CITED (their conditions MA1 to MA4; α and β from 2610.26320, Section 3). The powers of s are FORMAL: count the lowest order term in each structure equation.
- 3.3.1 Along the outgoing direction: ∂_{u̲}(Ω^{−1}trχ) = −½(trχ)² − abs(χ̂)². This is exact, up to the normalization of Ω.
- 3.3.2 Along the incoming direction: ∇₃χ̂ + ½trχ̲ χ̂ = ∇⊗̂η + 2ω̲χ̂ − ½trχ χ̲̂ + η⊗̂η. The right side is an error. So r²abs(χ̂)² is constant along incoming generators to leading order.
- 3.3.3 Hence, with error O(δ₀), δ₀ = δ^{1/2} (Proposition 1 there):
 (3.2) trχ(u,δ,ω) = 2/r − s²M₀(ω)/r², r = 1 − u.
- 3.3.4 For a section R(ω) of the cone u̲ = δ, with P(R) = R − ΔR + abs(∇R)²/R:
 (3.3) ½R² trχ′ = P(R) − ½s²M₀ + O(δ₀). The constant depends on the C² norm of R.
- 3.3.5 *Concavity.* In (3.2) trχ is **linear** in s² along each generator, so it is concave in s. On the first cone q is concave in s, and also in σ = s². For σ: the source is linear in σ, −q² is concave, and comparison gives the claim (as SHARP.md 7.2). PROVED.
- 3.3.6 *First correction.* The change of ∫r²abs(χ̂)² along incoming generators starts with the cross term ∫χ̂·∇⊗̂η, which is s² times a quadratic form in f **without a sign**. In linear theory the total ∫abs(χ̂_lin)² is still ≥ 0 and scales as s². The first terms that can break the order in s are cubic and quartic.
- 3.3.7 The term −½(trχ)² cannot break the order. If abs(χ̂)² on a later cone is nondecreasing in s, comparison gives that trχ is nonincreasing. PROVED. **So on later cones the only open quantity is the dependence of abs(χ̂)² on s.**

### 3.4 A sharp threshold for all closed surfaces

- 3.4.1 **The threshold function.** For smooth M ≥ 0, not identically 0, the equation P(R) = M/2 has a unique positive solution R₀[M]. With φ = −log R it reads Δφ + 1 = (M/2)e^φ. Existence, by a different route, and uniqueness: An–Han, Theorems 1.5 and 6.1 [CITED]. P(λR) = λP(R) for constants λ, so
 (3.4) R₀[s²M] = s²R₀[M].
- 3.4.2 **Strict barriers [PROVED].** Let m > 0 and let χ̃ ≥ 0 be smooth, with mean 1 and support in {M ≥ m}. Let Δψ = 1 − χ̃, ψ ≥ 0. Then P(Re^{εψ}) = e^{εψ}(P(R) − εRΔψ). So for R = R₀ and small ε: P(R₀e^{εψ}) < (1+Kε)M/2 and P(R₀e^{−εψ}) > (1−Kε)M/2, both strictly at every ω, also where M = 0. (Checked numerically, `shell_threshold.py`.)
- 3.4.3 **Theorem.** Fix the pulse profile, b in (0,1), and S with S² max M₀ < 2. Put s_b² = b / min R₀[M₀]. Assume the short-pulse hypotheses for all s ≤ S, with angular derivatives as needed. For each η > 0 there is δ(η) such that for δ < δ(η) and s ≤ S:
 (i) if s² > s_b² + η, the region u ≤ 1 − b, u̲ ≤ δ contains a trapped surface;
 (ii) if s² < s_b² − η, it contains no closed trapped surface.
 Label: PROVED FROM CITED ESTIMATES (existence and MA1 to MA4 of 1302.5951, uniform in s ≤ S).
- 3.4.4 *Proof of (i).* Take R = t²R₀e^{εψ} with t² slightly below s² and ε small. Then R ≥ b. Also R < 1, since R₀ ≤ max M₀/2 at its maximum. By 3.4.2, P(R) − ½s²M₀ ≤ −κ < 0. For small δ the error in (3.3) is smaller than κ. ∎
- 3.4.5 *Proof of (ii).* For a smooth ρ(ω) > 0 let N_λ be the outgoing null hypersurface that starts at the section r = λρ(ω) of H̲₀. Over the short range u̲ ≤ δ the function R on N_λ solves a Hamilton–Jacobi equation with coefficients bounded in C³. So R stays C²-close to λρ, and the N_λ are the level sets of a smooth optical function near the region. Apply (3.3) on each cone u̲ = const ≤ δ, with the partial integral M(u̲,ω) ≤ M₀. The expansion of N_λ is positive where λP(ρ) > ½s²M₀ + Cδ₀. The minimum point in 3.2.1 is the point of Σ with the largest λ.
 *Case A.* There is a ball B around a minimum point ω₀ of R₀ with s²R₀ < b(1−η′) on B. Suppose that Σ has a point over B. Use ρ = s²R₀e^{−εψ}. At that point λ ≥ (1+η′/2), if ε and δ are small. So the largest λ on Σ is at least 1+η′/2, and there λP(ρ) > ½s²M₀ + κ by 3.4.2. This contradicts 3.2.1.
 *Case B.* Σ has no point over B. Choose ρ with −Δlog ρ = A outside B, A large. Then λP(ρ) = R(1+A) ≥ b(1+A) > ½s²M₀ + κ outside B. This contradicts 3.2.1 again. ∎
- 3.4.6 The ball B and ρ depend on η and M₀ only. So δ(η) does not depend on Σ. For sections of the cones u̲ = const only Case A is needed. With C² norm bounded by Λ the window has width C(Λ)δ^{1/2}.
- 3.4.7 *Relation to SHARP.md 15.4.1.* The functional N_b there equals min R₀[M]/b. Bounds: min M/2 ≤ min R₀ ≤ mean M/2. The second follows from ∫M/(2R₀) = 4π. min R₀ is concave in M (200 random axisymmetric profiles agree; smallest ratio 1.0001). For the hemisphere, the threshold constant is 1.3675, equal to the value in SHARP.md.
- 3.4.8 *Side result.* 3.4.3 (ii) supplies the missing step of SHARP.md 8.4: single caps have no trapped surface of any shape, and their mean has one. So convexity of the untrapped set is refuted in vacuum at the same level of rigor.

### 3.5 The gap between the two sufficient conditions

| regime | untrapped side known for | trapped side known for | relative gap in s |
|---|---|---|---|
| fixed cutoff b, δ → 0 | s < s_b − η | s > s_b + η | tends to 0 (3.4.3) |
| spheres of the foliation only | s² max M₀ < 2b − Cδ₀ | s² min M₀ > 2b + Cδ₀ | (max M₀/min M₀)^{1/2} |
| An–Luk, spheres | FORMAL: I below 2u(1 − C/b) for all ω, from their estimate (9.9) to (9.11) | I ≥ 4bδa^{1/2} | their constant 4 against 2: factor 2^{1/2} |
| scale-critical, no cutoff | s ≤ ε₀ (small data) | s² ≥ a₀ (large universal constant) | a₀^{1/2}/ε₀, not computed |

- 3.5.1 Without a cutoff the leading-order model has no transition: R₀ > 0 for every s > 0. The transition is then at news of size 1 in units of the pulse width. There every error term has size 1. **This is the real collapse threshold, and no theorem covers it.**

### 3.6 Inside the window

- 3.6.1 *Assumption (D).* On trapped sections with C² norm ≤ Λ, the error in (3.3) is δ^{1/2}E(s,R) with ∂_sE and D_RE bounded. This needs the short-pulse estimates for the linearized equations. The loss of derivatives is harmless for smooth profiles. I did not write the proof.
- 3.6.2 **Statement [PROVED UNDER (D)].** Let R be a trapped section at s₁ ≥ s_min > 0. Put R_s = R exp(Kδ^{1/2}(s−s₁)ψ). For large K and small δ, R_s is trapped for s₁ ≤ s ≤ S, as long as R_s < 1.
- 3.6.3 Proof. Let F = P(R_s) − ½s²M₀ + δ^{1/2}E < 0 at s₁. While F < 0,
 dF/ds ≤ −sM₀ + Cδ^{1/2} + Kδ^{1/2}(ψP(R_s) − R_sΔψ) + O(Kδ).
 Here P(R_s) ≤ ½s²M₀ + Cδ^{1/2}. Where χ̃ = 0, the last bracket is at most ½ψs²M₀ + O(δ^{1/2}) − b. So the sum is negative if K > 2C/b. Where χ̃ > 0, M₀ ≥ m and the first term dominates. ∎
- 3.6.4 ψ ≥ 0, so R_s ≥ R and the surface stays before the cutoff.
- 3.6.5 *Limit of the method.* The argument needs that the terms with dependence on s other than −½s²M₀ are small. A continuity argument on the Raychaudhuri equation alone does not give this for large errors, because of 3.3.7.

## 4. Exact and reducible models

"Ordering" means (A) in the form that fits the model.

| model | verdict | reason |
|---|---|---|
| first cone, null dust shells, colliding polarized plane waves | PROVED | SHARP.md 15.2.3, 15.2.4, 15.2.6 |
| shells: explicit threshold | PROVED | b / min R₀, 3.4.1 (R₀ from the cited existence theorem) |
| spherical Vaidya with M(v) scaled | PROVED | r < 2sM(v) is monotone in s |
| Vaidya with angular **and** time dependence | not applicable | I know no exact general solution. Thin shell: PROVED. Short pulse of null dust: as 3.4 |
| two commuting spacelike symmetries without twist (Gowdy type), characteristic data, unpolarized allowed | PROVED | the area A of the orbits satisfies A_{uv} = 0, so A = a(u) + b(v) − 1. Each of a, b is ψ², where ψ″ = −s²eψ along its own initial null hypersurface. Sturm comparison: focusing comes earlier for larger s, for both functions. So orbits with A_u < 0 and A_v < 0, and the singularity A = 0, come earlier. Planes, not asymptotically flat |
| Einstein–Rosen waves | true but empty for cylinders | γ is s² times a positive form. No cylinder is trapped. Closed trapped surfaces of other shapes: not examined |
| polarized U(1) symmetry | open | equivalent to 2+1 gravity with a scalar field. No large-data theorem that I know. The 2+1 theorem with Λ < 0 in PRIOR_WORK_3.md 2.2 has one crossing for small parameter |
| Robinson–Trautman | not applicable | the solutions have mass m > 0 as a parameter, and expanding rays from a past singularity. No untrapped regime near Minkowski space. UNVERIFIED |
| Bondi–Sachs, second order | PROVED at second order (FORMAL expansion) | on a later vertex cone q = 1/v − s²v^{−2}∫w²e₂dw + O(s³), e₂ ≥ 0 |
| same, third order | no sign | the term −2ξ₁·ξ₂ in e is odd in the data and has no sign. It is smaller by a factor s |
| nonlinear memory | gives no test | the memory is s² times a fixed functional at leading order. It measures total outgoing flux, not focusing at a point |

- 4.1 None of these models has two successive interactions in different directions. So none of them tests the mechanism in 5.2.

## 5. Mechanisms

### 5.1 Angular momentum: preserves ordering at the crude level

- 5.1.1 For wave data the mass and J are both quadratic, so J/M² ~ s^{−2}. For a short pulse J is also smaller by a factor δ: the flux of J has one angular derivative instead of one ∂_{u̲}. FORMAL.
- 5.1.2 In axisymmetric vacuum, J = 0 for regular data on a slice, so black holes from such data do not rotate (2511.04649, Appendix A) [read]. A test of rotation in vacuum needs data without axisymmetry.
- 5.1.3 *Rotating radiation fluid* (1603.04373) [read]. Threshold η_* = 1.0184 + 0.36Ω². The momentum density is proportional to ηΩ/(1+...). So a change of overall amplitude at fixed shape changes η at fixed Ω. Their Figure 1: collapse for η > η_* at constant Ω. **No return to dispersal is reported.** Collapse is lost when Ω increases at fixed η. That is a change of shape.

### 5.2 Deflection of one wave packet by another: breaks ordering

- 5.2.1 *Principle.* A focusing arrangement can be aimed so that it works at one amplitude s₁. The deflection of the waves by their own gravity scales as s². At a larger amplitude the aim is wrong, and the waves miss.
- 5.2.2 *Arrangement.* Beams 1, 2, 3 are narrow wave packets with energies s²E. Beam 2 moves in direction +z. Beams 1 and 3 move in direction −z. Beam 2 passes beam 1 at distance d ≫ E. It then travels a distance L and meets beam 3.
- 5.2.3 *Deflection.* For a null particle of energy E and an opposite light ray, tan(α/2) = 4E/d. I checked it by integration in the smoothed shock metric (`beams.py`). The transverse displacement is D(s) ≈ 8s²EL/d.
- 5.2.4 *Aim.* Place beam 3 on the displaced path of beam 2 for s = 1. The offset at amplitude s is D(s) − D(1).
- 5.2.5 *Outcome.* A collision of two null particles with energy s²E each forms a trapped surface if the impact parameter is below b_c s²E, for some constant b_c. For small impact parameter: Eardley–Giddings gr-qc/0201034 [abstract]. Numerical limit about 2.5 times the total mass, so b_c ≈ 5: 0810.4735 [abstract]. For localized vacuum beams, head-on: Li 2610.26320, Theorem 3.1 [read; it gives an outer trapped surface].
- 5.2.6 *Numbers.* E = 1, d = 100, L = 1000: D(1) = 80.

| b_c | collision traps for s² in | beams 1 and 2 stay farther apart than b_c s²E up to |
|---|---|---|
| 3.2 | [0.962, 1.041] | s² = 12 |
| 5 | [0.941, 1.066] | s² = 12 |
| 8 | [0.909, 1.110] | s² = 12 |

- 5.2.7 So trapped at s² = 1, and at s² = 1.2 the beams 2 and 3 miss by 16 with critical value 6. All other distances are of order 100. I expect dispersal there. **(A) then fails, and so does star-shapedness of the dispersing set.** HEURISTIC.
- 5.2.8 *Data on one cone.* Every null line in Minkowski space, except lines in the boundary, enters the future of a point o and so crosses its cone once. For o far in the past the three beams can be encoded in the shear on that cone. High frequency phases fix the directions. Transverse width 0.3 and wavelength 10^{−5} give no relevant diffraction over L. Tidal distortion of beam 2 changes its width by a factor below 2.
- 5.2.9 *Weak points.* (a) The field of beam 1 outside the beam is of order s², while the scaled free data are of order s. So the scaled data are not exactly three clean beams. The difference is a weak wave that spreads out. (b) Small self-interactions change the paths. Both change D(s) smoothly. The argument needs only that D changes by more than 2b_cE while s² changes by a small factor, and that beam 3 can be placed freely. (c) No theorem proves the absence of trapped surfaces at s² = 1.2.
- 5.2.10 The same arrangement works with a scalar field instead of gravitational waves. It needs no rotation. The spherically symmetric conjecture is not affected, because there is only one direction.
- 5.2.11 The mechanism is absent for one radial short pulse. There all waves move along one family of generators, and deflection is an error term. This explains why 3.4 holds.
- 5.2.12 I found no source with this example. Two searches. No novelty is claimed.

### 5.3 Shear and outgoing radiation

Backscattered energy scales at least as s², times δ for a short pulse. At leading order it removes a fraction that is small and grows with s. I found no example where it alone reverses the order. For spherical symmetry the numerical evidence supports ordering (SHARP.md). Verdict: probably preserves ordering in one focusing pass. HEURISTIC.

### 5.4 Caustics

After a focal point, trχ → −∞ along a generator without strong fields. So trχ < 0 at some points is not collapse. The threshold for caustics on the first cone is ordered in s (PROVED, first cone). The statement 3.2.1 is lost after caustics, because the cones no longer form a smooth foliation. Caustics do not break (A) directly. They remove the tool for a proof.

### 5.5 Gauge

The cutoff u₁ and the parameter matter (2.2). A family can satisfy the ordering in one parametrization and fail in another. I have no characteristic example of this.

### 5.6 Numerical collapse without spherical symmetry

| source | family | non-monotone in the amplitude? |
|---|---|---|
| 2205.04379, 2305.17171, 2303.05530 [read in part] | Brill and Teukolsky-type vacuum waves | not reported. One bisection per family; A > 0 and A < 0 are two families |
| **2102.09579 and 2607.10843** [read in part] | time-asymmetric vacuum data | **yes, on the upper branch of the constraint solutions** (5.7) |
| 1909.00850, 2308.03943 | electromagnetic waves | not reported [first read in part; second search summary] |
| 2404.15839 [searched] | axisymmetric scalar field | not reported |
| gr-qc/0405101, 2511.04649 [read in part] | complex scalar field with angular momentum | not reported. Rotation decays at the threshold |
| 1603.04373, 1608.00491 [read in part] | rotating fluid | not reported in η; collapse is lost for larger Ω |
| 2410.03452 [search summary] | ellipsoidal perturbations in cosmology | no return reported. Asphericity raises the threshold |
| 1910.01950 [read in part] | two boosted oscillatons, massive field | return to no collapse in the **velocity**, at fixed compactness. At fixed velocity each boundary in their Figure 1 is given as a curve in the compactness; no return in the compactness is reported |
| 2108.06355 (through SHARP.md 15.5) | massless plus massive field, spherical | dispersal with both amplitudes above their separate thresholds. Not on one ray through 0 |

- 5.6.1 A bisection finds one threshold and does not exclude others. The review 2507.07636 says that typical families "cross the threshold only once". This is empirical.

### 5.7 Spacelike data: a reported failure for the seed amplitude

- 5.7.1 Pfeiffer–York, gr-qc/0504142 [read in part]: the extended conformal system has two solutions for the same seed. On the upper branch the energy grows as the seed amplitude falls. Apparent horizons are present for seed amplitude below about 0.025, and not above it on that branch.
- 5.7.2 Ledvinka–Khirnov, 2102.09579 [read]: two solutions for 0 < A < 1.36247 and none above. On the upper branch the ADM mass grows as A falls. 2607.10843: on this branch A = 1.300807615 collapses and A = 1.3008077675 disperses. So there **increasing the seed amplitude leads from collapse to dispersal.**
- 5.7.3 The authors join both branches into one family with increasing mass. In the mass parameter the order is normal. So this is a defect of the parametrization and not of the evolution. It shows that (A) must be stated on characteristic data.

## 6. The transition, and what a trapped surface implies

- 6.1 *At fixed cutoff (short pulse).* At s_b the first trapped section appears. It touches the cutoff cone at the minimum points of R₀. This is an artifact of the cutoff. Without it the marginal surface exists for every s in the leading-order model.
- 6.2 *At the true threshold.* In spherical symmetry the expected transition is dispersal, then one critical value, then trapped surfaces. Without symmetry the analog would be: the boundary of the dispersing set is a hypersurface that each ray crosses once and transversally. 5.2 indicates that single crossing fails globally. A local form can hold: near a threshold solution with one growing mode, each transversal curve crosses once. CONJECTURE.
- 6.3 The threshold may contain self-similar solutions, solutions with two centers of collapse, and extremal black holes (LIT.md 3.4.5). In vacuum the numerical evidence is against one universal threshold solution (2507.07636, Section V.4) [read].
- 6.4 *A trapped surface implies geodesic incompleteness* (Penrose). It does not imply a complete future null infinity without further assumptions.
- 6.5 *Spherical symmetry:* one trapped or marginally trapped surface implies complete null infinity, under structural assumptions (Dafermos, gr-qc/0403032) [read in part]. The main one excludes first singularities that arise from the untrapped region away from the center.
- 6.6 *Without symmetry:* "it is not known" (2609.23357, quoted in LIT.md 3.3.4). I found no vacuum counterexample. Perturbations of Kerr are the exception, since black hole stability gives a complete null infinity there.
- 6.7 *Counterexample type:* dust collapse in spherical symmetry can have a naked central singularity, and trapped surfaces at a later stage. Dust violates the assumption in 6.5. UNVERIFIED in this form.
- 6.8 A several-body configuration shows the logical gap: a trapped surface in one place gives no control over a possible naked singularity in another place. PROVED only as a remark on logic; no example is known to me.

## 7. Probabilities (my judgment)

| statement | before | now |
|---|---|---|
| (A) for general characteristic vacuum data, some fixed gauge | 30 % | **3 %** |
| star-shaped dispersing set, general vacuum data | 25 % | 3 % |
| (A) for a radial short pulse, outside a shrinking window | 75 % (with the window) | 95 % (3.4; needs a second reader) |
| (A) for a radial short pulse, all s ≤ S, δ small | 75 % | 85 % |
| (A) for one focusing pass at the scale-critical size, smooth ω-dependence | — | 35 % |
| some version true **and** useful for weak censorship | 4 % | 1 % |

- 7.1 Reason for the last value: the version that holds (3.4) concerns data far above the true threshold. At the true threshold the ordering has no proof, and in general it is probably false. Also 6.6 remains open.
- 7.2 Weak censorship does not need (A). It needs only that naked data are exceptional. A return to dispersal at larger s does not contradict this.

## 8. The most informative next computation

- 8.1 **Simulate 5.2 with a scalar field in 3+1 dimensions, at three amplitudes.** Three localized packets in one plane, with reflection symmetry in that plane. Expected: dispersal at s² = 0.8, an apparent horizon at 1.0, dispersal at 1.2.
- 8.2 Cheaper parameters: d = 30E, L = 200E, D(1) ≈ 55E. This needs mesh refinement and scale separation of about 10³ between L and the packet width. I estimate a cluster computation, not a desktop computation. No run was made.
- 8.3 *Cheap version first.* Two packets, and a third body replaced by a fixed weak lens. Compute only the offset D(s) by ray tracing in the second-order metric with the scaled data of 5.2.9 (a). This tests the only weak point that can be checked on a desktop computer.
- 8.4 Decision: if D(s) changes by less than 2b_cE over the range, 5.2 fails and the 30 % returns. Otherwise stop the general conjecture.

## 9. Not checked

- 9.1 No second reader. Read first: 3.2.1, 3.4.2, 3.4.5 (both cases), and 5.2.9.
- 9.2 In 3.4.5: the C³ bounds of the metric coefficients, uniform in s ≤ S, are taken from the short-pulse class with enough angular derivatives. I did not check the number of derivatives. MA1 to MA4 are used as stated in 1302.5951.
- 9.3 I did not read the proofs of the cited existence theorems. In 0805.3880 I read the prologue in part and Theorem 17.1 with the text after it.
- 9.4 The definition of M₈ in 3.1, and whether it is monotone in s. Only boundedness for s ≤ S is used.
- 9.5 Assumption (D). The powers of s in 3.3.
- 9.6 The numerical checks are double precision and axisymmetric.

## 10. Files (`star4/`, run inside with `../pairing/.venv/bin/python`)

shell_threshold.py, shell_threshold.log (3.4); beams.py, beams.log (5.2). Downloads were deleted.

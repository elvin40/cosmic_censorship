# Which properties of the scalar field do the two proof routes use, and why do they fail for a fluid? (2026-12-29)

One author, no second reader. Scripts: `properties/`.
Labels: PROVED (short argument here), CITED (read at the source, proof not checked), NUMERICAL ONLY (floating point), FORMAL, CONJECTURE, WRONG, UNVERIFIED (from memory).

## 1. Results

1.1 **The two routes.**
- Route 1: every smooth naked singularity has a linear growing direction.
- Route 2: on each line of data s·h₀ there is one threshold between dispersal and collapse. The tool is monotonicity of the blueshift integral K in s, with the extension theorem of An–Chen–He.

1.2 **The three claims.**

| claim | label | short reason |
|---|---|---|
| (a1) Route 2 cannot be applied to a fluid as it is written | PROVED | T_uv ≠ 0 changes the formula for ∂_v r. The integrand is negative near every regular center if k < 1/3 (4.2) |
| (a2) Light-speed propagation is essential for route 2 | SUPPORTED BY CITED SOURCE | The proof of the extension theorem follows the field along light rays. Fluids also break down by shocks (4.3) |
| (a3) Linearity is essential for route 2 | WRONG for the comparison of two amplitudes; correct only for the weak-field start | 4.4 |
| (a4) No modified form of route 2 can work for a fluid | CONJECTURE | No argument found |
| (b) Conserved particle number restricts the perturbations and helps to remove the growing mode | WRONG | For p = kρ it is the energy equation again. Two other fluid solutions with the same law have one and two growing modes (5.1) |
| (c) Absence of a static state gives exactly two outcomes per line | WRONG | Naked singularities are a third outcome. The fluid p = kρ also has no static state of finite mass (5.2). A weaker statement is supported (5.2.4) |

1.3 **Main finding on the fluid.** The past light cone of the Larson–Penston solution does have a blueshift, with a positive exponent (3.3). The instability is absent in spherical symmetry because no spherical fluid perturbation travels along this cone. A massless scalar field on the same spacetime does, and it makes trapped surfaces [CITED: Li–Zhu, arXiv:2505.20766]. So **an infinite blueshift integral alone does not give an instability of the matter that made the singularity.**

1.4 **The sound cone is unstable to rough perturbations too.** Linear density perturbations of Hölder exponent r at the sonic point grow if r < r_c = (1−ν)/ν, with ν the slope defined in 3.4. r_c is 0.75 to 0.82 for 0.001 ≤ k ≤ 0.0105. At k = 1 the formula becomes the known scalar threshold a/(1−a). So the difference between the two models is not "rough perturbations grow or do not grow". The first difference is what the growth does to the geometry (3.5). For smooth data, it is an interior mode that exists in one model and not in the other.

1.5 **Consequence for route 2.** "One end point of dispersal on each line" is not known to fail for the fluid. It is compatible with an interval of naked data above the end point. So route 2 needs a separate statement just above the end point (REDSHIFT.md 3.4.3). The fluid shows that this statement cannot come from shared properties.

1.6 **Plain meaning.** The scalar field is special because its signal moves at the speed of light. The blueshift therefore acts on the field itself, and the field's energy flux directly makes mass on light cones. Linearity, number conservation, and absence of stars are not the main difference.

## 2. What Christodoulou's blueshift argument uses

Source: Christodoulou, Ann. of Math. 149 (1999), arXiv:math/9901147 [Sections 1 to 4 read in the text of the copy in `papers/`]. Notation: κ = 1/(1−μ), μ = 2m/r. C₀⁻ is the past cone of the singular point O, u = −2r on it, t = −log r. θ = r∂_rφ on outgoing cones, ζ is the ingoing analog (1.4). a = κ₀ − 1 = μ/(1−μ) on C₀⁻.

### 2.1 The steps

- 2.1.1 *Equations.* First-order system for κ, β, θ, ζ, (1.18a–e). It rests on T(n,l) = 0, stated before (1.7).
- 2.1.2 *Restriction to the cone.* (1.20b): dθ₀/dt = aθ₀ + ζ₀. Solution (2.9a): θ₀ = e^{γ}(θ₀(0) − I), γ = ∫a dt (2.1).
- 2.1.3 *Control of the cone.* Lemma 1 bounds κ₀ by e^γ. Lemma 2: γ bounded gives μ₀ → 0. Both use only that m does not increase along ingoing rays (1.8a) and μ < 1.
- 2.1.4 *Unbounded blueshift.* The paper assumes that γ is unbounded, "in view of" Lemma 2 and the extension criterion (after Lemma 2). The proof of this step is now claimed in arXiv:2612.33501, Theorem 1.1, for absolutely continuous data [CITED].
- 2.1.5 *No trapping gives an upper bound.* Theorem* (his 1991 criterion): if no trapped sphere forms, the mass between the cone and a nearby ray satisfies η ≤ c₁ s log(1/s), (2.12).
- 2.1.6 *Propagation off the cone.* ψ = e^{−γ}(θe^s − θ₀) solves the transport equation (2.13b) along ingoing rays. The errors ω and ξ are small, by (2.24) and (2.30b).
- 2.1.7 *Growth gives a lower bound.* (2.55a): |θe^s| ≥ (h/4)e^{γ} on a small interval. (2.26b): mass is the integral of θ². So η ≥ c e^{γ}s, (2.56b). This contradicts 2.1.5. The result is Theorem 2.1.
- 2.1.8 *Exceptional value of θ₀(0).* Theorem 3.1 treats θ₀(0) = lim I with an L² argument. It uses the spreading of rays, (3.12c).
- 2.1.9 *Positive codimension.* Theorem 4.1: the plane ϑ + λ₁f₁ + λ₂f₂ meets the exceptional set in one point. f₁ jumps at the cone (4.5). f₂ is only as regular as g(s) permits (4.6). Both vanish inside the cone, so γ and I do not change.

### 2.2 The properties

| property | where it enters | does the step survive without it? |
|---|---|---|
| Characteristics of the matter are light cones | (1.18d), (2.13b): θ is carried along ingoing light rays. 2.1.9: exterior data do not change C₀⁻ | **No.** A slower field crosses the cone in finite log time (3.4.5) |
| Linearity on a fixed geometry | (2.9a): exact solution on C₀⁻ | Partly. Only a linear transport law on the cone is needed. Off the cone the argument is already nonlinear, with κ and β treated as unknowns |
| T_uv = 0 | (1.7), (1.9), (1.18b,c), (2.16), so the amplification rate is exactly a | **Not in this form.** With T_uv ≠ 0 the rate changes, and a is no longer the rate (3.3). For a light-speed test field on a self-similar cone the replacement rate is still positive (3.3.2) |
| T_uu ≥ 0, T_vv ≥ 0 and mass monotonicity | (1.8a), (1.8b), Lemmas 1 and 2, (2.26b), Theorem* | **No.** But a fluid has the same signs |
| Mass density on an outgoing cone equals θ² | (2.26b), step 2.1.7 | **No.** This turns growth of the field into mass, for either sign of the field |
| Absence of a static state | not used in the 1999 paper | It enters later, in the proof that γ is unbounded (4.5) |
| φ → −φ | not used | Yes |
| φ → φ + c | the system uses only θ and ζ | Yes. It simplifies the unknowns |
| Data of bounded variation | f₁ has a jump, (4.5); size of f₂, (4.6) | **No**, for this theorem. If ⟨a⟩ < 1/2, continuously differentiable exterior perturbations do not grow at the cone (3.4.4; FEEDBACK.md 1.4) |
| The data form a linear space | Theorem 4.1 | Convenient. A manifold of data is sufficient |

## 3. The fluid p = kρ

### 3.1 Sources read
- Harada–Maeda, gr-qc/0101064 (HM), and Harada, gr-qc/0109042 (H): PDF text, main sections.
- Guo–Hadžić–Jang, arXiv:2112.10826 (GHJ): statements, Sections 1, 2.1, 2.6, 2.7, and Lemma 8.5.
- Li–Zhu, arXiv:2505.20766: Section 1. Li–Li–Zhu, arXiv:2609.23357: Section 1. Proofs not checked.
- **Ori–Piran (1987, 1990) not read.** The publisher page of the 1990 paper opens, but I did not get the full text, and I did not log in. An arXiv author search returned nothing. Their results are quoted from HM and GHJ.

### 3.2 Facts about the solution
- 3.2.1 *Existence.* For small k there are smooth self-similar solutions with a singular point visible along outgoing light rays, and asymptotically flat versions: GHJ Theorems 1.1 and 1.2 [CITED].
- 3.2.2 *Causal order.* The sonic point is where the lines z = const move at the speed of sound relative to the fluid: HM (2.45), GHJ Definition 2.1. The sonic line is inside the past light cone: GHJ Lemma 8.5 and Section 2.6 [CITED].
- 3.2.3 *Range.* Larson–Penston exists for k ≲ 0.036 and is naked for k ≲ 0.0105: HM Section I, quoting Ori–Piran [numerical].
- 3.2.4 *Modes.* HM Section IV and Table IV: no growing mode for Larson–Penston, one for the first Hunter-type solution, two for the second. They search real rates at four values of k. Our count includes complex rates in a bounded region (`larson_penston/NOTES.md` 1.1) and agrees. NUMERICAL ONLY.
- 3.2.5 *Newtonian case.* Nonlinear radial stability is claimed as a theorem: arXiv:2509.12435 [abstract]. For the relativistic case, Li–Li–Zhu Section 1.1 say that the spherical question is open.
- 3.2.6 *Generic collapse.* HM Section III A: most simulated data converge to Larson–Penston near the center. HM Section V: the singular point is then locally naked. An apparent horizon can still form farther out.

### 3.3 The light cone of this solution has a blueshift
- 3.3.1 **Formula [PROVED].** Let the metric be −Ω²du dv + r²dσ². GHJ (2.83) with (2.89) reads r r_uv = −r_u r_v − Ω²/4 + 4πr²T_uv, with T_uv = Ω²(ρ−p)/4. Use 1−μ = −4r_u r_v/Ω². Then
 (3.1) ∂_u log ∂_v r = (∂_u r/r)·a_e, a_e = [μ − 4πr²(ρ−p)]/(1−μ).
 For the scalar field T_uv = 0 and a_e = μ/(1−μ). Let y = (mean density inside r)/(3ρ), as in HM (2.21). Then the bracket is 4πr²ρ(2y − 1 + k).
- 3.3.2 **On a self-similar cone [PROVED].** With u = −r on the cone, 1−μ is constant, so ∂_v r ∝ Ω². The Raychaudhuri equation gives a_e = 4πr²T_uu/(∂_u r)². This is positive for every matter model with T_uu > 0. So every self-similar singular point with matter flux through its past cone has an infinite blueshift integral.
- 3.3.3 **Values** (`cones.py`; both formulas for a_e agree, relative difference below 1e−6). NUMERICAL ONLY. Radii are in units √k(−t).

| k | sonic radius | light cone radius | μ on light cone | a_e at sonic point | a_e on light cone |
|---|---|---|---|---|---|
| 0.001 | 2.342 | 34.8 | 0.016 | −0.0007 | +0.0074 |
| 0.005 | 2.347 | 17.2 | 0.074 | −0.0036 | +0.0317 |
| 0.01 | 2.354 | 13.0 | 0.141 | −0.0075 | +0.0582 |
| 0.0105 | 2.355 | 12.7 | 0.148 | −0.0080 | +0.0607 |
| 0.03 | 2.387 | 8.8 | 0.391 | −0.0260 | +0.1508 |

- 3.3.4 So the geometric factor amplifies a light-speed field at the light cone. At the sound cone its sign is opposite.

### 3.4 What replaces the light cone
- 3.4.1 **Definition.** V = speed of the lines z = const relative to the fluid, z = (comoving radius)/(−t). A prime is d/d log z. ν = V′/V at the sonic point.
- 3.4.2 **Characteristics [PROVED].** The ingoing sound characteristic satisfies d log z/dτ = 1 − √k/|V|, τ = −log(−t). It is at rest at the sonic point, and nearby ones move away from it at the rate ν. So the sound cone has the role that C₀⁻ has for the scalar field.
- 3.4.3 **Jump in the density gradient.** It grows at the rate α = 1 − 2ν: H (4.17) to (4.20) [CITED]. Larson–Penston has α < 0 for k ≲ 0.036, H Section V E. The nonlinear term in (4.17) can still give a shock if the jump is large and has the unfavorable sign.
- 3.4.4 **Lower regularity [PROVED at the level of formal modes].** The local solutions at the sonic point are |x − x_s|^r with rate λ = 1 − (1+r)ν (`larson_penston/NOTES.md` 3.4, where ν is called a; `cones.py` confirms ν = a to 1e−5). r = 1 gives H (4.20). So
 (3.2) a linear density jump (r = 0) has the rate 1 − ν, and growth occurs exactly for r < r_c = (1−ν)/ν.

| k | ν | rate of a density jump, 1−ν | rate of a gradient jump, 1−2ν | r_c |
|---|---|---|---|---|
| 0.001 | 0.5706 | +0.429 | −0.141 | 0.753 |
| 0.0105 | 0.5497 | +0.450 | −0.099 | 0.819 |
| 0.03 | 0.5114 | +0.489 | −0.023 | 0.956 |

 - *Comparison with the scalar field [PROVED].* From (1.18c,d): a jump in θ has the rate a, a jump in ∂_sθ has the rate a − (1−a) = 2a − 1, and the threshold exponent is a/(1−a). At k = 1 the sonic conditions H (2.31) and (3.2) give y = a and ν = 1 − a. So H (4.20) becomes 2a − 1 exactly (`check_stiff.py`).
 - This is a linear statement. A real density jump becomes a shock or a rarefaction at once.
- 3.4.5 **At the light cone [PROVED].** |V| = 1 there. Both sound characteristics have d log z/dτ = 1 ∓ √k > 0. So a fluid perturbation placed on the light cone leaves it, outward in z, after a log time of order one. The factor e^{γ} never accumulates.

### 3.5 Why the blueshift instability does not act
- 3.5.1 Step 2.1.2 fails at the light cone, by 3.4.5. Li–Zhu, end of Section 1.3, give the same reason for exterior perturbations: past sound cones of points near O do not reach the outgoing cone that carries the data [CITED]. Li–Li–Zhu, Remark 1.3, state that small fluid perturbations cannot create a trapped surface in this way [CITED].
- 3.5.2 At the sound cone a rough linear growth exists (3.2), but step 2.1.7 fails. Its lower bound needs mass that collects next to a light cone, and Theorem* compares two light rays. For the fluid I know no link from growth at the sound cone to mass between two light rays. I did not find a source that follows this growth in the nonlinear regime. Outcome UNKNOWN.
- 3.5.3 For smooth perturbations neither cone gives growth: 1−2ν < 0 for the fluid, and 2⟨a⟩−1 < 0 for the threshold scalar solution (⟨a⟩ = 0.386). The scalar solution has an interior mode, and Larson–Penston has none in the numerical counts.
- 3.5.4 *Control.* Add a light-speed field and keep the background. Then trapped surfaces form: for a scalar field in spherical symmetry (Li–Zhu) and for gravitational waves (Li–Li–Zhu, Theorem 1.2), both with C^{1,α} perturbations [CITED]. This isolates the propagation speed as the property that matters.

### 3.6 The other fluid properties
- 3.6.1 *Pressure.* It makes T_uv ≠ 0 and the sound cone. Gravity and pressure stay comparable when μ → 0, so small μ does not mean weak interaction (ECHOING2.md Section 7).
- 3.6.2 *Shocks.* A solution can lose C¹ regularity away from the center. For plane symmetry see Rendall–Ståhl, arXiv:0806.1597 [abstract]. For the scalar field the first singular point is at the center (2.1.4 and arXiv:2610.20469, Section 1).
- 3.6.3 *Static stars.* For p = kρ there are none of finite mass (5.2.3). Real stars need another equation of state.
- 3.6.4 *Amplitude scaling.* **The task statement "absence of an amplitude scaling" is not correct for p = kρ.** T_ab is linear in ρ, so ρ → sρ at fixed velocity maps data to data. What is absent is a linear weak-field limit: on a fixed metric the scaled flow is the same nonlinear flow for every s. If it forms a shock at s = 1, it does so for every s. So dispersal for small s can fail [FORMAL with gravity].

## 4. Where route 2 fails for the fluid

4.1 **Structure of route 2** (REDSHIFT.md 2.2, 3.1, 3.2). (i) ∂_v r = e^{−K} with K ≥ 0 increasing along the ray. (ii) If sup K is finite, the solution extends (arXiv:2610.20469, Theorem B). (iii) K increases with s. (iv) Small s disperses. (v) The dispersing set is open.

4.2 **Step (i) [PROVED].** At a regular center y = 1/3: HM (2.22). By (3.1) the bracket is 4πr²ρ(k − 1/3) < 0 for k < 1/3. So near the center ∂_v r increases along ingoing rays. For Larson–Penston the integrand is negative up to radius 3.8 at k = 0.01, beyond the sonic point (2.35), and then positive. The supremum of K is not its value at arrival, and K ≥ 0 can fail.

4.3 **Step (ii).** The proof integrates (2.15) of arXiv:2610.20469 along ingoing light rays, with source K_u(α − φ). A sound wave has no such equation. Finite K also cannot exclude a shock away from the center (3.6.2). So the same statement for C¹ fluid solutions is expected to be false. SUPPORTED, not proved: I did not construct a solution with bounded K and a shock.

4.4 **Linearity.** Theorem A of REDSHIFT.md compares two solutions through K and uses no superposition. The first variation (4.2) to (4.5) there is a linearization, and every model has one. Linearity enters at two places: step (iv), since for small s the field is a free wave plus O(s²), and the expansion K = s²K₂ + …, which makes s² the natural variable. Step (iv) is necessary. A nonlinear field with a linear weak-field limit would also pass it.

4.5 **Absence of a static state enters in step (ii).** Section 7 of arXiv:2610.20469: a hypothetical bad solution gives an eternal solution with bounded nonzero mass. It must be stationary (Lemma 7.4), and regularity at the center then makes the mass zero (Proposition 7.1) [CITED].

4.6 **The conclusion of route 2 can be true for the fluid.** HM report a first Hunter-type solution at the threshold and convergence to Larson–Penston for generic collapse (Sections IV B, V). This picture has one end point of dispersal and an open set of locally naked data. So "one end point" alone is not censorship.

## 5. Claims (b) and (c)

5.1 **Claim (b): WRONG as stated.**
- 5.1.1 [PROVED] The component of ∇_aT^{ab} = 0 along the velocity w is w·∇ρ + (1+k)ρ∇·w = 0. This is ∇_a(ρ^{1/(1+k)}w^a) = 0. So number conservation with n = ρ^{1/(1+k)} is one of the Euler equations. It adds no condition on (δρ, δw), and it does not fix the total number.
- 5.1.2 The two Hunter-type solutions obey the same law at the same k and have one and two growing modes (HM Table IV). So the law cannot be the reason.
- 5.1.3 [PROVED] The scalar field also has a conserved current: r²∂^aφ is divergence-free, (1.1b) of the 1999 paper. Where ∇φ is timelike, this is the particle current of the fluid k = 1. The difference is the sign: n > 0 for a fluid, and the scalar current has no sign.
- 5.1.4 What is true: conservation at the center fixes the central velocity gradient of a self-similar fluid solution (ECHOING2.md Section 7). So there are no weak self-similar fluid interiors, and our proofs for weak interiors have no fluid version. This also holds for the Hunter-type solutions.
- 5.1.5 In the other direction, An–Yu use particle-number conservation to help prove trapped surface formation by a fluid (arXiv:2610.21124 [abstract]).
- 5.1.6 *Nonlinearity.* It matters in the sound speed and in shocks. It does not enter a linear mode count, except through the background.

5.2 **Claim (c): WRONG as stated.**
- 5.2.1 The complement of dispersal and trapping contains the naked data (SCAN.md Section 5). Christodoulou's examples of 1994 are such data, with limited regularity. So there are at least three outcomes.
- 5.2.2 As logic, two open outcome sets can alternate along a line: D, T, D, T (SCAN.md 5.4.2). Absence of a static state does not exclude this.
- 5.2.3 [PROVED] **The fluid p = kρ, k > 0, has no regular static solution of finite mass.** Hydrostatic balance: (log ρ)′ = −((1+k)/k)(m + 4πkρr³)/(r(r−2m)). Let m ≤ M and R ≥ 4M. For r ≥ R, r − 2m ≥ r/2, so the total decrease of log ρ beyond R is at most ((1+k)/k)·2(1+k)M/R. Up to R it is finite. So ρ stays above a positive constant, and the mass is infinite. ∎ So this property is shared with the fluid that has the smooth naked singularity.
- 5.2.4 *Weaker statement, SUPPORTED BY CITED SOURCE.* Nonzero final Bondi mass implies a black hole of that mass surrounded by vacuum (1999 paper, Section 1, quoting his 1987 paper, which I did not open). So no star remains.
- 5.2.5 *Models with bound states.* A massive scalar field has soliton stars on the threshold, with black holes of finite minimum mass (Brady–Chambers–Gonçalves, gr-qc/9709014 [abstract]). So bound states change the type of threshold. They do not show how many thresholds a line has.

## 6. Verdict table

6.1 USED-ESSENTIAL: the present argument has a step that fails without the property, and I know no replacement. It does not mean that every proof needs it. "Fluid" says whether p = kρ has the property.

| property | route 1 | route 2 | fluid | justification and pointer |
|---|---|---|---|---|
| Matter moves on light cones | USED-ESSENTIAL | USED-ESSENTIAL | no | R1: critical rates are set on C₀⁻ (3.4, 3.5). R2: extension theorem (4.3) |
| T_uv = 0 | USED-ESSENTIAL | USED-ESSENTIAL | no | R1: mass on the cone equals the growth rate (1.20b), used in ECHOING.md 2.5. R2: K ≥ 0 and monotone in u (4.2) |
| Linear dispersing weak-field limit | USED-CONVENIENT | USED-ESSENTIAL | no | R1: start of the path s·φ_c (ECHOING2.md 2.2). R2: step (iv), 4.4 |
| Superposition at finite amplitude on a changing metric | NOT USED | NOT USED | no | The coupled system is nonlinear in both models |
| Linear wave equation on a fixed metric | USED-CONVENIENT | USED-CONVENIENT | no | R1: h itself solves the test-field equation (BARRIER.md 2.1). R2: only through K = s²K₂ + … |
| Mass density equals the square of the field | USED-ESSENTIAL | USED-CONVENIENT | no | R1: mass response with one sign (AMPLITUDE_CONE.md 1.2). R2: formula (4.1) of REDSHIFT.md |
| T_uu, T_vv ≥ 0; mass monotonicity | USED-ESSENTIAL | USED-ESSENTIAL | **yes** | Lemmas 1 and 2 of the 1999 paper; Proposition 2.2 of arXiv:2610.20469 |
| Breakdown only at the center, no shocks | USED-CONVENIENT | USED-ESSENTIAL | no | R1: backgrounds are regular before O. R2: step (ii), 4.3 |
| No static state of finite mass | NOT USED | USED-ESSENTIAL | **yes** | R2: only inside Theorem B (4.5). Fluid: 5.2.3 |
| Amplitude scaling of data | USED-CONVENIENT | USED-ESSENTIAL | **yes** | R2: definition of the line. Fluid: 3.6.4 |
| Scale invariance | USED-CONVENIENT | USED-ESSENTIAL | **yes** | R1: rates per log time. R2: blow-up limits in Theorem B |
| φ → −φ | USED-CONVENIENT | USED-CONVENIENT | no | R1: half-period map. R2: K is even in s, so s² is the natural variable |
| φ → φ + c | USED-CONVENIENT | USED-CONVENIENT | no | Removes one neutral direction. Equations use θ only |
| Conserved current | NOT USED | NOT USED | **yes** | 5.1.3 |
| Regions with ∇φ spacelike; oscillation | UNKNOWN | UNKNOWN | no | Only this separates the scalar field from the fluid k = 1 locally. R1: alternation is used in BARRIER.md 1.2 |
| Data of bounded variation | NOT USED | NOT USED | — | Essential in 1999 (2.2). R1 asks for smooth data. R2 uses C¹ data |
| Nakedness | USED-ESSENTIAL | NOT USED | **yes** | R1: k² = 1/3 is a smooth interior with no growing mode (AMPLITUDE_CONE.md 1.6, 1.7), and it is not naked |
| Four spacetime dimensions | USED-CONVENIENT | USED-CONVENIENT | **yes** | Section 8 |

6.2 Entries for route 1 refer to the arguments tried so far, since the route has no complete proof. The entry "linear dispersing weak-field limit" for R1 is essential for the continuation argument and not for the route.

## 7. Consequences

7.1 **Arguments excluded in advance.** Each uses only shared properties. The exclusion depends on the numerical result that Larson–Penston has no growing mode (3.2.4), except where marked. For small k existence is a theorem.
- 7.1.1 Scale invariance, smoothness, nakedness, and the dominant energy condition imply a growing mode.
- 7.1.2 Infinite blueshift integral on the past cone implies an instability of the matter itself. By 3.3.2 it holds for every self-similar solution with T_uu > 0.
- 7.1.3 The amplitude direction has positive mass, so it grows.
- 7.1.4 Trapped-surface criteria, mass monotonicity, and openness of the trapped set imply that naked data are exceptional.
- 7.1.5 Absence of static states, or a conserved current, implies censorship.
- 7.1.6 A threshold solution with exactly one growing mode exists, so all naked data are exceptional. The fluid has such a solution and also Larson–Penston.
- 7.1.7 One end point of dispersal on each line implies censorship. This is excluded as logic already (REDSHIFT.md 3.4.3).
- 7.1.8 Growth of rough perturbations implies growth of smooth ones. Both models have the first (3.2).
- 7.1.9 *Excluded by the scalar field itself:* any route 1 proof that uses only the interior and does not exclude k² = 1/3. This does not depend on the fluid.

7.2 **Test for a new lemma.** Insert the term 4πr²T_uv in (3.1) and a sound speed below 1. If the proof does not change, it is wrong or it does not give censorship.

7.3 **Three proof ingredients that the table suggests.** A text search of `feedback/`, `routes/`, and the prior-work files found the first named as a target and not treated, and the other two not present.
- 7.3.1 **Two null dusts as the short-wavelength limit.** Formally, a rapidly oscillating scalar field becomes an ingoing and an outgoing null dust that interact only through the metric. T_uv = 0 stays exact. The phase and the term 𝒟 of REDSHIFT.md 4.2 drop out. Then (M3) is a statement about two metric functions and one nonnegative profile G₀(v), with s² as a linear parameter. This model keeps every scalar property marked essential for route 2, except regularity at the center. First step: write the boundary condition at the center (ingoing flux = outgoing flux) and test κ ≥ 0. Risk: averaging fails within one wavelength of the center, where the dust model has μ ≠ 0.
- 7.3.2 **Compactness at fixed K for (E).** Fix K₀ > 0. Minimize κ/(2(e^K − 1)) at the last ray, over data with K = K₀ there and with K ≤ K₁ on all earlier rays, K₁ ≥ K₀ fixed. The bound on earlier rays is an extra condition, because K at arrival need not increase with the ray. Then the estimates of arXiv:2610.20469, Section 2.2, bound 1−μ and ∂_v r. The rigidity of its Section 7 can exclude limits in which mass escapes to small scales. If a minimizer exists, it satisfies an Euler–Lagrange equation, and (E) must be checked only there. Risk: the constants there also depend on the initial data. For K₀ → 0 the infimum 1 is approached (REVIEW_SCAN.md 1.4), so that limit needs Theorem C with explicit constants.
- 7.3.3 **Deformation in T_uv alone.** Use a massive scalar field: light cones and linearity stay, and only T_uv becomes nonzero, with one parameter. Compute at which mass (M3) first fails, and which term of (4.5) in REDSHIFT.md causes it. This separates T_uv = 0 from the other two properties, which the fluid cannot do. It identifies the sign that a proof must use. It is a diagnostic and not a proof step.

## 8. What is special in 3+1 dimensions

8.1 **Spherical symmetry with n-dimensional spheres, D = n + 2** (`check_dim.py`).
- 8.1.1 ∂_u log ∂_v r = (n−1)(∂_u r/r)·μ/(1−μ) if T_uv = 0. Derived from the field equation for general n and checked on the vacuum black hole. For n = 1 and Λ = 0 there is no blueshift. For n ≥ 2 the sign is the same.
- 8.1.2 ψ = r^{n/2}φ satisfies ψ_uv = [(n/2) r_uv/r + (n/2)(n/2−1) r_u r_v/r²]ψ [PROVED]. The second term vanishes only for n = 2 (and n = 0). So the transport of h = ∂_r(rφ) without a flat-space potential is special to 3+1. Our formulas (4.1) to (4.5) of REDSHIFT.md need new terms for n ≠ 2.
- 8.1.3 So in spherical symmetry the dimension gives a convenient formulation. I found no source with evidence that spherical censorship for this field fails for D > 4. I did not search systematically.

8.2 **Evidence in higher dimensions.**
- 8.2.1 Lehner–Pretorius, arXiv:1006.5960: a five-dimensional black string breaks into a self-similar sequence of black holes and thinner strings, and reaches zero radius in finite asymptotic time. They describe a generic violation, without fine-tuning. NUMERICAL. The string is not asymptotically flat in all directions.
- 8.2.2 Figueras–Kunesch–Tunyasuvunakool, arXiv:1512.04532 [abstract]: similar behavior for thin black rings in asymptotically flat five-dimensional space.
- 8.2.3 The mechanism starts from an existing horizon with two very different length scales, and from the long-wavelength instability of such a horizon.

8.3 **The dimension-dependent fact that a proof without symmetry needs.** In 3+1 dimensions, asymptotically flat vacuum black holes have no horizon that is long in one direction and thin in another, and the stationary ones are stable. Lehner–Pretorius make the contrast in their first paragraph. The topological part (spherical horizon sections in 3+1, black rings in 4+1) is UNVERIFIED here. Topology alone is not sufficient: a dynamical horizon can be a long sphere. A quantitative bound against thin horizons is necessary, and I know no such theorem.
- 8.3.1 Neither route uses this fact, and neither can see the string instability, since both assume spherical symmetry.
- 8.3.2 Four dimensions are not sufficient alone. With Λ < 0 a four-dimensional counterexample is claimed: Crisford–Santos, arXiv:1702.05490 [abstract].

## 9. Not checked

- 9.1 Proofs of GHJ, of arXiv:2610.20469 and 2612.33501, of the Newtonian stability theorem, and of the two trapped-surface papers. Theorem* of 1991 is used as quoted in 1999.
- 9.2 Ori–Piran and Christodoulou 1987, 1991, 1993 were not opened.
- 9.3 Statement (3.2) is linear and formal. No function space, no nonlinear evolution, and no literature search for it was made. It may be known.
- 9.4 The numerical Larson–Penston profile is not proved to be the solution of GHJ Theorem 1.1. All values in Section 3 are double precision.
- 9.5 4.6 is a reading of HM. They do not scan amplitude lines.
- 9.6 The three ingredients in 7.3 are proposals. None was tested.

## 10. Files

`properties/cones.py` with `cones.log` (3.3, 3.4), `check_stiff.py` (k = 1), `check_dim.py` (8.1). Run inside the folder with `../.venv/bin/python`. `cones.py` imports `../../larson_penston/rlp.py` and does not change it.

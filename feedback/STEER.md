# Steering by a third beam, and reduced models (2026-12-30)

One author, no second reader. Scripts and logs: `steer/`. Input: STAR4.md, Sections 3.2, 3.4, 5.2.
Labels: PROVED (short argument here), EXACT COMPUTATION (closed formula or converged quadrature inside the stated model), CITED [read] or [abstract], HEURISTIC, UNVERIFIED (from memory).
Units G = c = 1. σ = s². Every beam energy is σE_i. The word "trapped" means that a closed trapped or marginally trapped surface exists.

## 0. Results

- 0.1 **Outcome of Part 1: CONFIRMED AT THIS LEVEL.** In the shock-wave model there are explicit data that trap at σ = 1 and have no apparent horizon of the studied type at σ = 1.2. The growth of the horizon size with σ is included. This is not a proof of dispersal in the full equations.
- 0.2 The horizon size does not catch the deflected beam if 8E₁L/d > b_c√(E₂E₃). The deflection offset and the critical impact parameter are then both linear in σ, but the offset has the larger slope (1.3.2).
- 0.3 At much larger σ trapping returns. In STAR4's example beams 1 and 2 trap each other from σ ≈ 20 to 31. So the pattern is: no trapping, trapping, no trapping, trapping.
- 0.4 **STAR4.md 5.2.8 is wrong for narrow beams.** Three narrow beams cannot be put on one future light cone of a point without focal points behind the beams (1.6). So STAR4's example is not an example for conjecture (A) as stated there, which requires s < s_foc.
- 0.5 **A repaired example exists, and it is axisymmetric** (1.5, 1.6). Beam 2 becomes a hollow shell. A wide beam 1 on the axis focuses the shell onto beam 3. All data fit on one cone without focal points up to σ = 1.2.
- 0.6 Consequence: the ordering can fail already in twist-free axisymmetry. A two-dimensional code can test it.
- 0.7 Part 2: every published one-parameter family that I found reports one threshold. No search for a return to dispersal was reported. Best next model: axisymmetric massless field. A null-cone code alone is not suited to the steering test (2.3).

## 1. The steering mechanism

### 1.1 Sources, read at the point of use

| source | content used |
|---|---|
| Eardley–Giddings gr-qc/0201034 [read, Sections II, III; the source has no printed numbers, so I name the equations by label] | shock metric (AiSe) with Φ = −8μ ln ρ (phifour); Poisson equation (Poiss); surface condition ∇Ψ₁·∇Ψ₂ = 4 on the curve C; b(a) = 4μ(1−a²)/a · ln[(1+a²)/(1−a²)] (bofa); b_max ≈ 3.219μ at a ≈ 0.6153. μ = energy of each particle in the center-of-mass frame |
| Yoshino–Rychkov hep-th/0503171 [read, Section II, Table II] | later slice: b_max = 0.841 r₀, r₀ = 4μ, so 3.364μ. "Previous" value 5 % smaller |
| Shibata–Okawa–Yamamoto 0810.4735 [read] | simulations, black holes at 0.6 to 0.9 c, extrapolated: collapse for b < (2.50 ± 0.05)M₀, so 5.0μ. Above this value each hole escapes |
| Sperhake et al. 0907.1252 [read in part] | 2.3 to 2.4 M in their fastest sequence. So 5.0μ is not too small as an upper value |
| Giddings–Rychkov hep-th/0409131 [abstract, part of text] | trapped surfaces also form for continuous matter distributions of finite width |
| Li 2610.26320, Theorems 1 and 2 of the source [read: statements] | smooth, asymptotically flat characteristic vacuum data for two localized beams; a closed outer trapped surface forms in the collision |
| Pretorius–East 1807.11562 [read: introduction, part of II] | head-on collision of axisymmetric bunches of null particles, without point singularities: black hole with 85 % of the energy |
| Gruzinov–Veneziano 1409.4555 [abstract] | deflection angle 8E/b at leading order; radiated fraction about θ² ln(θ⁻²)/(2π) |

- 1.1.1 I recomputed b_max = 3.2190 at a = 0.6153 and checked the boundary condition on C. EXACT COMPUTATION.
- 1.1.2 Unequal energies: a boost along the axis makes them equal, with μ = √(E₂E₃). So b_crit = b_c σ√(E₂E₃), b_c = 3.22 (trapped surface proved in the model) to 5.0 (simulations). PROVED for the model.

### 1.2 Check of each step in STAR4.md 5.2

| step | verdict |
|---|---|
| tan(α/2) = 4E/d | correct. Finite beams give the same: ratio 1.00004 for width 3E, 1.0004 for width 50E, at d = 100E. EXACT COMPUTATION |
| Relative corrections | of order (E/d)², about 10⁻³. Radiated fraction about 0.6 % at α = 0.08. HEURISTIC from the cited formula |
| offset ∝ σ | correct: D(σ) = L tan(2 arctan(4E₁σ/d)). D(1) = 80.1E |
| critical impact parameter ∝ σ | correct, and STAR4 did include it |
| window [0.94, 1.07] | confirmed: [0.9414, 1.0663] for b_c = 5; [0.9615, 1.0417] for b_c = 3.22 |
| miss by 16E against 6E at σ = 1.2 | confirmed: 16.1E. Critical value 3.9E (b_c = 3.22), 4.0E (3.364), 6.0E (5) |
| beams 1 and 2 separate up to σ = 12 | 12 was the end of the scan. Correct values: 31.1, 29.7, 20.0 for b_c = 3.22, 3.364, 5 |
| "tidal distortion changes the width by a factor below 2" | **wrong**. The factors at beam 3 are 1 + 0.8σ (radial) and 1 − 0.8σ (tangential). At σ = 1.25 beam 2 is focused to a line. It does not trap there (1.4.4). With d = 1000E, L = 10⁴E the number 0.8 becomes 0.08 |
| the field of the beam is of order s², not s (5.2.9 a) | harmless in linearized theory, see 1.2.1 |
| three beams on one cone (5.2.8) | **wrong for narrow beams**, see 1.6 |

- 1.2.1 *A beam that is created at a finite time.* Take a mass 2E at rest that decays at t = 0 into two opposite null beams. In linearized theory (Lorenz gauge, conserved source) an opposite ray at transverse distance ρ gets the total transverse kick 8E/ρ **exactly**, for every crossing angle. The mass before the decay and the wave front contribute opposite terms. EXACT COMPUTATION (checked to 12 digits at four angles).
- 1.2.2 So the missing long-range field in the scaled data changes only the path before the field is built. Every such term is a fixed functional times σ at leading order. It changes the number D(1), not the law D ∝ σ. Beam 3 is then placed at the true D(1). HEURISTIC for the cone data, since 1.2.1 uses one special source.

### 1.3 The window with all scalings

- 1.3.1 Beams 1 and 3 move in the same direction and do not interact at leading order. Beam 2 meets each of them once. Trapping by beams 2 and 3 needs
 |D(σ) − D(1)| < b_c σ√(E₂E₃).
- 1.3.2 For small angles D = κσ with κ = 8E₁L/d. The window is
 σ ∈ [1/(1+r), 1/(1−r)], r = b_c√(E₂E₃) d/(8E₁L).
 It closes if and only if r < 1. For r ≥ 1 the growing horizon always catches the beam at small angles. PROVED (algebra).
- 1.3.3 The exact D is convex in σ. So there is only one window for this pair. PROVED.
- 1.3.4 Beams 1 and 2 trap each other for σ ≥ σ₁₂ = d/(b_c√(E₁E₂)). So at sufficiently large σ trapping always returns in this model.
- 1.3.5 Examples with E_i = E, b_c = 5:

| d/E | L/E | window | σ₁₂ |
|---|---|---|---|
| 100 | 1000 | [0.941, 1.066] | 20 |
| 100 | 100 | [0.616, 2.60] | 20 |
| 100 | 60 | [0.491, 9.08] | 20 |
| 100 | 30 | [0.325, 18.2] | 20 |
| 30 | 200 | [0.918, 1.097] | 6 |
| 1000 | 10000 | [0.941, 1.067] | 200 |

 With b_c = 8 and L ≤ 60E, d = 100E, the window does not close before σ₁₂.
- 1.3.6 Scan of 3932 random geometries (energy ratios 1/30 to 30, L/d from 0.03 to 100): 3011 have an upper edge below σ₁₂. So the effect is not a fine-tuned exception. The closing rule 1.3.2 agrees with the exact formula in every tested case.

### 1.4 Is there another reason for trapping at the larger amplitude?

- 1.4.1 *Which hoop test.* The test "energy E inside radius 2E" is wrong for one beam. A narrow beam of any width satisfies it, but a pp-wave has no trapped surface: its null planes have expansion 0, and STAR4 3.2.1 with trχ = 0 gives θ ≥ 0 at the minimum point. PROVED. The test must use the invariant mass M and the radius R in the center-of-mass frame of the subset.
- 1.4.2 Smallest R/(2M) over time, for d = 100E, L = 1000E. Below 1 means that trapping is expected. HEURISTIC criterion, computed numbers:

| σ | beams 1,2 | beams 2,3 | all three |
|---|---|---|---|
| 0.8 | 15.6 | 2.5 | 312 |
| 1.0 | 12.5 | 0.02 | 250 |
| 1.2 | 10.4 | **1.66** | 208 |
| 1.5 | 8.3 | 3.3 | 166 |
| 5 | 2.3 | 8.3 | 49 |
| 20 | 0.14 | 12.5 | 9.9 |

- 1.4.3 All three beams are never close together. Beams 1 and 3 are 2L apart along the axis. So the total energy gives no reason for trapping.
- 1.4.4 *Focusing of one beam by another.* A beam lensed at distance b gets an invariant mass from its spread of directions. The ratio of focal size to 2 × invariant mass is √2·b²/(8σ²E²) for a uniform disc, independent of the width. It is 32 at σ = 1.2, b = 16.1E. It becomes 1 near b ≈ 2.4σE, which is below the collision threshold. HEURISTIC criterion.
- 1.4.5 Conclusion: at σ = 1.2 no pair and no triple is near a trapping criterion. The smallest margin is a factor 2.7 in the impact parameter (against b_c = 5) and 1.66 in the hoop test. At σ = 1.5 these are 5.4 and 3.3.

### 1.5 An axisymmetric version

- 1.5.1 *Arrangement.* Beam 1 moves in direction −z on the axis. Beam 2 is a hollow cylindrical shell of radius d that moves in direction +z. Beam 1 gives every ray of the shell the slope −2·4E₁σ/d. The shell reaches the axis after the distance L = d²/(8E₁σ). Beam 3 moves in direction −z on the axis and meets the shell at L = d²/(8E₁), so on the axis for σ = 1.
- 1.5.2 *Exact criterion for axisymmetric colliding shocks.* Let m₂(R), m₃(R) be the energies inside radius R. A marginally trapped surface made of two discs exists if and only if 16 m₂(R)m₃(R) = R² for some R, and a trapped one if 16 m₂m₃ > R² for some R. PROVED: Ψ′ = Φ′ = −8m/R on a circle, and the Eardley–Giddings condition is Ψ₂′Ψ₃′ = 4. The profile inside R does not matter.
- 1.5.3 The shell reaches beam 3 as a ring of radius d·abs(1 − σ). So it traps for σ in [1/(1+r), 1/(1−r)], r = 4√(E₂E₃)/d (thin shell).
- 1.5.4 Results with shell width w and smooth profile. EXACT COMPUTATION in the model (ray tracing plus 1.5.2):

| | d/E | w/E | L/E | window | 16m₂m₃/R² at σ = 0.8 | at σ = 1.2 | shell and beam 1 trap from σ = |
|---|---|---|---|---|---|---|---|
| A | 100 | 1 | 1248 | [0.969, 1.034] | 0.024 | 0.052 | 25 |
| **B** | 1000 | 2 | 124998 | [0.9971, 1.0029] | 0.0003 | 0.0006 | 250 |
| C | 20 | 1 | 48 | [0.868, 1.175] | below 1 | below 1 | 5 |

- 1.5.5 *Extra danger here.* For σ > 1 the shell passes a focus on the axis before it meets beam 3, and a second one after beam 3 deflects it. The shell can trap itself there. Ratio of size to 2 × invariant mass, for a shell of zero length (worst case):

| | first focus, σ = 1.2 | second focus, σ = 1.2 |
|---|---|---|
| A | 2.1 | 1.5 |
| **B** | 43 | 27 |
| C | 0.5 | about 1 |

- 1.5.6 So arrangement B has large margins. A is marginal. C is not safe, unless the shell is long in its direction of motion.
- 1.5.7 Limit of 1.5.2: at the collision the shell converges with the angle 8E₁/d (0.008 for B, 0.08 for A, 0.4 for C). The criterion neglects this angle.

### 1.6 Data on one light cone without focal points

- 1.6.1 *Lemma.* Let a thin disc beam (energy E, radius w, uniform) cross the future light cone of a point o. Let U be the null coordinate of the beam plane, with U = 0 at o. The generators through the beam have no focal point behind it if and only if w² > 4EU. For a shell of radius d and width w: dw > 2EU.
 Proof. At distance r and angle ψ between generator and beam, the beam plane gives r(1−cosψ) = U. The jump of trχ is −8E(1−cosψ)/w². Before the beam trχ = 2/r. In vacuum without shear trχ stays positive if and only if 2/r > 8E(1−cosψ)/w². ∎ For the shell the jump is −4E(1−cosψ)/(dw).
- 1.6.2 Beams 1 and 2 must both cross the cone before their encounter. With h₁, h₂ their distances from o in the transverse plane, this needs U₂V₁ > max(h₁², h₂²) ≥ d²/4. With 1.6.1: w₁w₂ > 2d√(E₁E₂). For d = 100E and w < 3E this fails by a factor of about 500 in U₂V₁. The focal points then lie a few E behind the beams, long before V₃. **So three narrow beams are excluded.** PROVED (for leading-order beams with zero shear between them).
- 1.6.3 *Beam 3* lies at V₃ = V₁ + 2L and also violates the lemma. This is harmless. Choose the end section of the cone directly behind beam 3. The trapped surface at σ = 1 lies in the planes V ≤ V₃ and needs no data behind beam 3. The first focal point lies a distance w₃²/(4E₃σ) in V behind it. The beam must be shorter than this.
- 1.6.4 *Arrangement B fits.* E_i = E, d = 1000E, w = 2E, L = 1.25·10⁵E. Beam 1 is a disc of radius w₁ = 400E. Put o on the axis with V₁ = 2·10⁴E and U₂ = 300E. Conditions at σ = 1.2: V₁ < w₁²/(4Eσ) = 3.3·10⁴E; U₂ < 833E (417E for the smooth profile, whose peak density is twice the mean); U₂V₁/d² = 6 > 1. All hold. The generators through beam 1 and through the shell are different ones.
- 1.6.5 A disc of radius 400E has the same field at 1000E as a narrow beam. So 1.5 is unchanged.
- 1.6.6 The data are smooth after smoothing, have zero shear, and are scaled by s as in (A). They use a scalar field with high frequency, or null dust. A wave needs wavelength λ ≪ w²/L ≈ 3·10⁻⁵E against diffraction. For vacuum, high-frequency shear replaces the scalar field; this step is HEURISTIC.
- 1.6.7 At σ = 1.2 only the domain of these data must be free of trapped surfaces. This is weaker than dispersal.

### 1.7 Outcome and limits

- 1.7.1 **CONFIRMED AT THIS LEVEL.** Explicit configuration for (A): arrangement B with 1.6.4. Trapped for σ in [0.9971, 1.0029]; at σ = 1.2 the ring has radius 198E against a critical radius 4.8E (factor 41). Explicit configuration for general asymptotically flat data: STAR4's three beams with d = 1000E, L = 10⁴E, window [0.941, 1.067], offset at σ = 1.2 of 160E against 6E.
- 1.7.2 A trapped surface at σ = 1 is well supported: existence in the shock model is exact, and Li's theorem covers vacuum beams. For the smooth ring–beam collision after a deflection, no theorem is cited.
- 1.7.3 *Not proved:* absence of trapped surfaces at σ = 1.2. The absence of an apparent horizon in one slice does not exclude trapped surfaces elsewhere. The support is the simulation threshold (5.0μ), the hoop test, and 1.4.4.
- 1.7.4 *Idealizations.* Interactions are computed one after another. Self-interaction of a beam, the finite angle in 1.5.7, radiation, and time delay (a shift of the meeting point by about 4E ln of a ratio) are neglected. All change D(1) smoothly. They cannot restore ordering unless they remove the σ-dependence of D.
- 1.7.5 *Cutoff at infinity.* A pp-wave with Φ ~ ln ρ is not asymptotically flat. Use beams of finite length that start on a light cone, as in 1.6. In 1.2.1 the field then vanishes outside the light sphere of the source and the kick is unchanged.
- 1.7.6 *What a simulation must settle.* The deflection stage is weak field. Only the collision needs full equations. Start with a converging ring and an axial bunch. Compare ring radius 0 at σ = 1 with ring radius 20E at σ = 1.2. Use axisymmetric null particles as in 1807.11562. This also avoids diffraction.
- 1.7.7 *Size (HEURISTIC, no run made).* Domain 60E × 120E, cell 0.05E, 3·10⁶ cells, 5·10³ steps, about 1.5·10¹⁰ cell updates without mesh refinement. This is hours to a day on a laptop for a finished code. The code is the main work. A complete run of arrangement B (L ≈ 10⁵E, cell 0.1E) is not realistic. A complete run of A needs mesh refinement and a cluster.
- 1.7.8 My probability that (A) fails for general smooth characteristic data: 95 % (STAR4: 97 %). I am lower because the original data did not fit on a cone and because the repair has no second reader.

## 2. Models with partial symmetry

### 2.1 Status of the threshold

Main source: review 2507.07636, Section "Beyond spherical symmetry" [read: parts on scalar field, vacuum, two-body collisions]. The review says: "Typical 1-parameter families cross the threshold only once." This is an empirical statement.

| model | source | threshold solution | one threshold per family? |
|---|---|---|---|
| scalar field, axisymmetric, small deformation | gr-qc/0305003, 1807.10342 [through the review]; 2404.15839 [read in part] | the spherical one; deformation decays | yes, as reported |
| same, large deformation | same, and 2402.06724 [abstract] | two centers on the axis; exponents drift | yes, as reported |
| complex scalar field with angular mode m | 2511.04649 [read in part] | m = 1: echo period 0.42, exponent 0.11. m = 2: 0.09, 0.035 | yes. J/M² → 0 at the threshold |
| vacuum, twist-free, Brill waves (six families) | 2205.04379 [abstract] | approximate power laws, different exponents | yes, as reported |
| vacuum, quadrupole and hexadecapole waves | 2303.05530 [abstract] | two distinct threshold solutions | yes, as reported |
| vacuum, three codes compared | 2305.17171 [abstract], 2607.10843 [read in part] | no universality at the present tuning (at best about seven digits) | yes on each branch. On the upper branch of time-asymmetric data the order in the seed amplitude is reversed (STAR4 5.7) |
| vacuum **with twist** | 2612.21206 [read in part; stated as speculation] | equal parts of both polarizations; twist-free threshold solutions unstable; repeated splitting | three families, one threshold each |
| electromagnetic waves | 1909.00850, 2104.03980 [title], 2308.03943 [abstract] | depends on the family | yes, as reported |
| strong light pulses, single and head-on | 2607.15761 [read] | compact states without horizon; two holes close to the threshold | single pulse: collapse at all six listed amplitudes from 0.528 to 1.0. Head-on: at all seven from 0.384 to 0.9 |
| rotating fluid | 1603.04373 (through STAR4 5.1.3) | — | yes in the density parameter |
| 4+1 vacuum with angular momentum | 2610.22475 [read in part] | the known one, not rotating | yes |

- 2.1.1 **I found no published re-entrant family in the amplitude**, except the parametrization effect of STAR4 5.7. The boosted oscillatons (1910.01950) re-enter in the velocity.
- 2.1.2 This is weak evidence for ordering. A bisection finds one crossing. Only 2607.15761 lists a coarse series of amplitudes above the threshold. All families are one focusing pass centered near one point. None has the lens arrangement of 1.5.
- 2.1.3 In 2607.10843 the authors cannot classify some data close to the threshold, and the first horizon mass is not monotone in the amplitude [read]. This does not show several thresholds.
- 2.1.4 In axisymmetric vacuum the angular momentum of regular data on a slice is zero. A test of rotation needs matter or no symmetry.

### 2.2 Candidates

| candidate | sideways degree of freedom | known threshold | verdict |
|---|---|---|---|
| axisymmetric scalar field, null cones from a regular center | yes: polar angle; rays bend toward the axis | yes, spherical solution for moderate deformation | **best for the ordering of one focusing pass** |
| same field or null particles, spacelike slices | yes | yes | **best for the steering test** |
| Einstein–Rosen waves with scalar field | no: only radius and time | none; no cylinder is trapped (STAR4 Section 4) | reject |
| 2+1, Λ < 0, circular symmetry (gr-qc/0007008; 2612.15843) | no: only radius and time | proved sharp for special families [abstract] | good for proofs, useless for steering |
| 4+1 vacuum, two shape functions (gr-qc/0506074, gr-qc/0608102) | no spatial one: internal shape functions of (t, r) | yes; also a threshold with two growing modes | cheap test of ordering with two competing fields; no steering |

### 2.3 Recommendation

- 2.3.1 **Use the axisymmetric massless scalar field on null cones**, in the form of Gundlach–Baumgarte–Hilditch 2404.15105 [read: metric, hierarchy, limits]. It is an extension of the Bondi–Sachs scheme of Gómez, Papadopoulos, and Winicour (vacuum version gr-qc/0006081 [abstract]). It keeps the setting of our spherical statements: data on one cone, amplitude s, Raychaudhuri equation along each generator.
- 2.3.2 *Metric.* y = −cosθ, S = 1 − y²:
 ds² = −2G du dx − H du² + R²[e^{2Sf}S⁻¹(dy + S b du)² + e^{−2Sf}S dφ²].
 Free data on a cone: f (gravitational wave) and ψ (scalar field).
- 2.3.3 *Equations, integrated outward in x in this order,* with Ξ = ∂_u − (H/2G)∂_x − bS∂_y:
 - (ln(G/R_x))_x = (R/R_x)(S²f_x² + 4πψ_x²)
 - (R⁴e^{2Sf}b_x/G)_x = S_b
 - (RΞR)_x = S_R
 - (RΞf)_x = S_f − (ΞR)f_x
 - (RΞψ)_x = S_ψ − (ΞR)ψ_x
 The sources S_b, S_R, S_f, S_ψ are printed in full in 2404.15105, Section "The equation hierarchy". Then a gauge choice gives H, and f, ψ step in u.
- 2.3.4 *Method.* Legendre polynomials in y, finite differences in x. Remove angular modes above the radial grid index near the center. Then the step is Δu ~ Δx.
- 2.3.5 **Limit 1.** The Bondi-type coordinates fail when the expansion of a cone becomes negative in some direction. The authors report that this stops their strongly nonspherical runs before classification. By 1.6.1 a beam with w² < 4EU causes exactly this. So this code cannot do the steering test with narrow beams. An affine radial coordinate passes trχ = 0, but not a caustic.
- 2.3.6 **Limit 2.** No marginally trapped surface lies on a regular cone in general, and in vacuum the expansion on the axis never vanishes. The authors use the Hawking compactness of spheres as the collapse test.
- 2.3.7 *First experiments.* (a) Fix a deformed pulse. Scan 20 amplitudes from the threshold to 5 times the threshold, not only a bisection. (b) Check if ∫abs(shear)² and ∫ψ_x² on later cones increase with s for every angle. STAR4 3.3.7 names this as the only open quantity. (c) Use two pulses on the axis at different radii, as a mild form of steering.
- 2.3.8 *Effort (HEURISTIC).* About 1000 lines. A run with 400 radial points, 9 to 17 angular points, and 10⁴ steps needs about 10⁸ point updates, so minutes on a laptop. Most of the work is stability at the center and convergence tests against the exact linear solutions in 2404.15105. The scan (a) then takes hours.
- 2.3.9 *Second step.* For steering use axisymmetric spacelike slices with null particles (1.7.6). This needs constraint-solved data, mesh refinement, and a horizon finder. It is a larger project than 2.3.1.

## 3. Not checked

- 3.1 No second reader. Read first: 1.4.1, 1.5.2, 1.6.1 to 1.6.4.
- 3.2 The extrapolation 5.0μ comes from black holes at most at 0.9 c, not from null beams.
- 3.3 Coefficients of the corrections in (E/d)² and of the time delay.
- 3.4 That high-frequency scalar or vacuum data follow the null-dust paths over L with full nonlinear control. UNVERIFIED.
- 3.5 Entries marked [abstract] or [title] in 2.1. My search covered arXiv abstracts with "critical collapse" and similar phrases since 2015, plus the review. "As reported" means that the source reports one critical amplitude, not that it excluded others.

## 4. Files

`steer/steer.py`, `steer.log` (1.1 to 1.6); `steer/extra.py`, `extra.log` (1.4.4, 1.5.5, 1.6.1). Run time below one minute each. Interpreter: `pairing/.venv/bin/python`. Downloads were deleted.

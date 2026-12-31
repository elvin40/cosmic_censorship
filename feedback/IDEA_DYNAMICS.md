# Cosmic censorship as a no-attractor statement for the scaling flow

Evidence labels: **[P]** proved here (short proof given). **[C]** computation (symbolic or numerical, done for this report). **[L]** cited from the literature. **[G]** given in the task statement. **[S]** argument sketch, not a proof. **[J]** conjecture.

## 0. Result in brief

1. The pairing rule exists and is exact. For the vacuum scaling flow the symplectic form grows as e^{2s}, so rates pair as **λ ↔ 2 − λ** (center c = 1).
2. The pairing does **not** force a smooth growing mode. It sends smooth modes on the past light cone to distributions supported inside the closed past light cone. Minkowski space already refutes the strong form: all its smooth modes decay, and all their partners live on the light cone and grow.
3. The pairing explains both given facts. Rough perturbations grow because the partner spectrum lives in low regularity. Smooth ones need not grow.
4. In finite dimension the same structure excludes every attractor, including chaotic ones, by a volume argument. That argument fails for the Einstein equations for one identifiable reason: the map from data to the germ inside the cone is not injective, and symplectic volume leaves through the cone.
5. A vacuum-specific fact replaces the pairing. If the past light cone of an exactly self-similar vacuum solution has nonzero shear, the homothetic field is **spacelike** somewhere on that cone. The interior then contains a region of negative energy, as in rotating black holes. The stable spherically symmetric sigma-model solutions do not have this. This separates vacuum from the counterexample.
6. The resulting proof attempt fails at one line: the energy flux through the cone has no sign.
7. An explicit test (Kasner) has a smooth physical growing mode at rate 2/3. This supports the target conjecture, but the rate is below 1, so energy methods centered at c = 1 cannot detect it.

## 1. Formulation

### 1.1 The flow

Let p be a candidate first singular point. Let s = −log(proper scale to p). Zooming in uses g ↦ e^{2s} δ_{e^{−s}}^* g. Let Φ_s be "evolve to scale e^{−s}, then zoom". It acts on germs: vacuum data on the closed ball bounded by the past light cone of p, modulo diffeomorphism.

For constants n, let K_n be a closed set of germs with scale-invariant bounds ≤ n and no trapped surface. For compact P_n ⊂ R^4 define

  B_n = { data : there is p ∈ P_n whose zoomed orbit lies in K_n for all s ≥ 0, with p not a regular point }.

Genericity notion used first: **meagre** (Baire). Section 4 uses Haar-null.

### 1.2 Correction to the suggested genericity theorem

The statement "the stable set of a hyperbolic set with nontrivial unstable bundle is meagre" is **false** in general. The Smale–Williams solenoid is hyperbolic with a nontrivial unstable bundle, and it attracts an open set. For C² systems, a basic piece has a stable set of positive measure exactly when it is an attractor [L, survey arXiv:0804.3192]. The statement is true for a hyperbolic fixed point or periodic orbit.

Consequence: a growing mode at every bad solution is not enough. The growing direction must also *leave* the set of bad data. This matters here because vacuum threshold behavior is reported to be non-universal [G], so a complicated invariant set is possible.

### 1.3 Baire reduction

**Proposition 1 [P, given (a) and (b)].** Assume (a) Φ_s is jointly continuous in (data, p) for finite s wherever the orbit stays in K_n, and (b) "p is not a regular point" is a closed condition on orbits in K_n (an ε-regularity statement). Then B_n is closed. Hence ∪B_n is meagre if and only if every B_n has empty interior.

Proof. The set of pairs (data, p) with orbit in K_n for all s is an intersection of closed sets. Projection along the compact factor P_n preserves closedness. If ∪B_n is meagre and some B_n had interior, an open set would be meagre, which contradicts Baire. ∎

So, for bounded orbits, the conjecture is equivalent to: *no open set of data is bad.* Hyperbolicity, spectral gaps, and invariant manifolds are not needed for the Baire version. Only this is needed: **each bad datum has arbitrarily small smooth perturbations that are not bad at any nearby point p′.** The words "at any nearby p′" are essential. Translation of p is a growing mode of rate 1 that does not cure anything.

What this omits: unbounded orbits (scale-invariant norms diverge) and singularities without a self-similar bound. They need separate exclusion.

## 2. The symplectic pairing

### 2.1 The weight

The ADM symplectic form is ω = (1/16π) ∫ δπ^{ij} ∧ δγ_{ij} d³x. Under g_μ(x) = g(μx) in coordinate components, γ ↦ γ(μx) and π ↦ μ π(μx). So ω ↦ μ^{1−3} ω. With μ = e^{−s}, and since time evolution preserves ω on constrained data modulo gauge up to boundary terms:

  **Φ_s^* ω = e^{2s} ω.**  [P for complete slices with no boundary flux]

In n space dimensions the exponent is n − 1. The action has the same weight, length², for every matter model with dimensionless fields. This covers the massless scalar field and the sigma model coupled to gravity. Hence c = 1 for all of them. **Matter does not change c.**

If ω were nondegenerate on the space where the mode problem is posed, rates would pair as λ + λ′ = 2. In finite dimension this is the known symmetry of conformally symplectic systems, also for Lyapunov exponents (Dettmann–Morriss; Wojtkowski–Liverani, Comm. Math. Phys. 194 (1998) 47) [L]. The Lyapunov version is the right one for non-periodic orbits.

### 2.2 The correct infinite-dimensional statement

Let X be the space of smooth linearized vacuum data on the closed ball B_1, modulo diffeomorphism. The interior form ω_B is not multiplied by e^{2s}, because there is flux through the cone. Let Y be the space of distributional linearized data *supported* in B_1, solving the linearized constraints across the boundary, modulo gauge fields supported in B_1.

**Theorem 2 (duality).** Let L be the generator of the linearized scaling flow at a self-similar vacuum background.

(i) ω gives a well-defined pairing X × Y → R. **[P]**
For smooth X^a, ω(L_X g, h*) = ∫ X·DC(h*), with no boundary term because h* vanishes outside B_1. This is zero for every smooth X^a exactly when h* solves the constraints. All diffeomorphisms, including time translation (rate 1) and boosts (rate 0), therefore pair to zero with Y. The gauge modes drop out automatically.

(ii) Under this pairing the transpose of Φ_s on X is e^{2s} Φ_{−s} on Y. **[P]**
Data supported in the ball of radius e^{−s} evolve *backward* into B_1 by domain of dependence, so the transpose preserves Y.

(iii) If λ is an isolated smooth physical eigenvalue of finite multiplicity, then there is a solution supported in the closed past cone with rate exactly **2 − λ**, with the same multiplicity. **[P, given the Fredholm theory for smooth modes at the cone and closed range of the constraint map]**

This is the relation between resonant and dual resonant states, which is standard for de Sitter-type horizons; the dual states there are supported and distributional (Hintz–Xie, arXiv:2104.11810) [L].

The unstable coefficient of a perturbation h along the mode is ω(h*, h). So h* gives the codimension-one condition explicitly. Every nonzero h* in Y has a smooth compactly supported direction with ω(h*, h) ≠ 0.

### 2.3 Regularity on each side

Let y be the distance to the cone in units of the current scale. Let κ be the rate at which the flow pushes points off the cone, y′ = κy. A test field transported along an untwisted cone behaves as y^α e^{λs} with

  **λ = 1 − κα.**  [P for spherical symmetry: rφ is transported; r ~ e^{−s}]

Consequences:

1. λ ↔ 2 − λ is the same as **α ↔ −α**.
2. H^k near the cone admits y^α only for α > k − 1/2. The essential growth bound in H^k is therefore 1 − κ(k − 1/2).
3. The pairing maps H^k to supported H^{1−k}. The only self-paired space is H^{1/2} × H^{−1/2}. There the essential spectrum sits on Re λ = 1, so everything grows.
4. Rough modes grow whenever α < 1/κ. Smooth fields have no essential growth, because the bound tends to −∞ as k → ∞.

This reproduces both given facts from one identity: finite regularity is unstable, and smooth regularity is not forced to be.

### 2.4 Checks

| Background | Smooth rates | Partner rates (2 − λ) | Evidence |
|---|---|---|---|
| Minkowski, scalar test field | −k, multiplicity (k+1)² | 2 + k: derivatives of δ(t²−r²) on the past cone, multiplicity (k+1)² | [P] |
| Minkowski, vacuum gravity | −k, k ≥ 2 | 2 + k ≥ 4 | [P] for smooth rates; partners by Theorem 2 |
| Wave map R^{3+1} → S³, 2 arctan ρ, corotational | 1 (translation), −0.54247, −2.000, … | 1, 2.542, 4.000, … with cone exponent α′ = 1 − λ′ | [C] |
| Cubic wave equation, radial, √2/(T−t) (weight 0, so λ ↔ −λ) | 1, −1, −3, … | mode 1 has partner (1 − ρ²)₊ at rate −1 | [C], symbolic |
| Kasner (−1/3, 2/3, 2/3) | 2/3 physical growing mode (Section 5.5) | 4/3 | [C] symbolic for 2/3 |
| Choptuik solution | 2.674 (= 1/0.374, Gundlach gr-qc/9604019 [L]); 1 (gauge) | **−0.674** | [L] + Theorem 2 |

Notes.

- For every equation (1−ρ²)f″ + (2/ρ − 2(a+1)ρ)f′ − a(a+1)f + V(ρ)f = 0, the substitution f = (1−ρ²)^{1−a} z gives the same equation with a → 2 − a. I checked this numerically for two potentials and two values of a, with residual ~10^{−15} [C]. This is the pairing, in closed form. It visibly multiplies a smooth function by a power of the distance to the cone.
- The Choptuik partner *decays*. Its cone exponent is positive on average, so it is a moderately regular function vanishing at the cone, not a singular one.
- A multiplier of about 100 is correct per **half** period (φ → −φ symmetry): e^{2.674·3.445/2} ≈ 100. Per full period 3.445 the multiplier is about 10⁴ [C].
- **Stable sigma-model solution.** c = 1 there too. The pairing does not forbid stability, because all partners of decaying modes are supported distributions. The flat wave map in the table shows this explicitly: after removing translation, every computed smooth rate is negative and the pairing holds.

### 2.5 Verdict on the pairing

- "Pairing forces a smooth growing mode": **refuted**, by Minkowski, by the wave map, and by the given stable coupled model.
- "Pairing explains the difference between rough and smooth": **survives**.
- "Pairing gives an exact criterion": **survives**, as follows.

**Corollary 3.** A self-similar vacuum solution has a smooth physical growing mode if and only if there is a nonzero physical solution supported in the closed past cone that grows strictly slower than e^{2s}. **[P under the hypotheses of Theorem 2(iii)]**

There is no universal slow supported solution. In Minkowski space all partners grow at rate ≥ 4. Any proof must therefore use the lower bound on strain.

### 2.6 Why finite-dimensional intuition fails

**Proposition 4 [P].** Let Φ_s be injective on a 2n-dimensional manifold with Φ_s^*ω = e^{2s}ω. Let K have finite symplectic volume. Then the set of points whose orbit stays in K for all s ≥ 0 has measure zero. In particular no attractor of any kind exists.

Proof. If B is this set, then Φ_s(B) ⊂ B, so vol(B) ≥ e^{2ns} vol(B) for all s. ∎

This has exactly the shape of cosmic censorship, and it would hold for every finite-dimensional conformally symplectic truncation. It fails for the real flow because Φ_s on germs inside the cone is not injective: data near the edge of the ball leave through the cone. Minkowski space is a true attractor of the germ flow. So **radiation through the past cone is the only mechanism that permits an attractor.** The remaining question is whether a nonflat vacuum solution can radiate all its perturbations.

## 3. Transversality

The parametric transversality theorem needs a smooth map F: data × R^4 → N, a submanifold Z ⊂ N, and surjectivity of DF modulo TZ with split kernel. For Fredholm maps, smoothness must also exceed the index.

1. **At regular points it works.** Evaluation of finite jets of vacuum solutions at a regular spacetime point is a submersion onto jets satisfying the constraints **[S: local solvability plus gluing]**. So any condition of codimension > 4 on finite jets is avoided generically, and conditions on all jets have infinite codimension.
2. **At the first singularity it fails, for four reasons.**
   - "Naked" is not a condition on the jet at a regular point. It is a condition on the limit s → ∞. At each finite s, being near a self-similar solution is an *open* condition.
   - The singular point does not depend continuously on the data in general, so the evaluation map is not defined as a smooth map.
   - The kernel is infinite-dimensional (perturbations outside the cone). The derivative of Φ_s on smooth germs is smoothing in the sense of Section 2.3, so its range is dense but not closed. The map is neither Fredholm nor a submersion, and no index exists.
   - Vacuum has no free parameters. Kupka–Smale perturbs the vector field; here the equation is fixed. So one cannot assume that self-similar solutions are generically hyperbolic.
3. **An argument without dynamics is impossible.** Items 1–2 hold equally for the sigma model coupled to gravity, where naked singularities occur for open sets of data [G]. A jet-transversality argument that ignored the dynamics would prove a false statement there.

What survives: the codimension of the naked set equals the number of partners h* with rate less than 2. If a solution had infinitely many growing modes the codimension would be infinite, but smooth spectra bounded below by Section 2.3 have finitely many modes in Re λ > 0. **Infinite codimension by a single self-similar solution should not be expected.** Codimension ≥ 1 is the realistic target.

## 4. Prevalence

Use Haar-null sets for a parametrization of constrained data (locally a Hilbert manifold away from data with Killing symmetries).

1. **The scaling, boost, and translation family is a useless probe. [P]** These perturbations are diffeomorphisms on the germ, and Theorem 2(i) gives ω(h*, L_X g) = 0. They move the singular point and do nothing else.
2. **Mass, linear momentum, and angular momentum added outside the cone are useless too. [P]** By domain of dependence they do not change the germ. Added *inside* the cone they are ordinary perturbations, and their charges play no special role, because h* has no charge at the boundary.
3. **No fixed finite-dimensional probe is known to suffice. [S]** For a bad datum b, the unstable functional ℓ_b, pulled back to the initial slice, is a distribution supported in a small region near the base of the past cone. A probe P works at b only if ℓ_b does not vanish on P. The functionals ℓ_b range over an infinite-dimensional family.
4. **An infinite-dimensional probe works.** Use a nondegenerate Gaussian measure on smooth perturbations with support in all of the initial slice.

**Proposition 5 [P].** In a separable Banach space, a countable union of C¹ hypersurfaces (codimension ≥ 1) is null for every nondegenerate Gaussian measure, so it is Haar-null.
Reason: locally each hypersurface meets every line in a fixed transverse direction at most once. Fubini along that direction and countability finish the proof.

What prevalence needs beyond the Baire version: bad data must lie in *countably many* C¹ hypersurfaces. This requires a stable manifold theorem in a quasilinear gauge-fixed setting and a countable description of limiting solutions. A closed set with empty interior can have positive Gaussian measure. The Baire version is strictly easier and is the right first target.

## 5. The most promising statement, and an attempt

### 5.1 Vacuum-specific geometry of the cone

Let K be the homothetic field, L_K g = 2g, tangent to the smooth past light cone N of the singular point. Write K = n + Ω on N, with n null along the generators and Ω tangent to the spherical sections.

**Lemma 6 [P].** The shear of n equals −½ (L_Ω q)^{tracefree}. If the shear is nonzero somewhere, then K is spacelike on a nonempty open part of N, and hence in an open part of the interior next to it. If K is null on all of N, then N is shear-free and κ = 1 for vacuum, exactly as in Minkowski space.

Proof. The induced metric satisfies L_K q = 2q, so L_n q = 2q − L_Ω q; take the tracefree part. If the shear is nonzero, Ω ≠ 0 on an open set, and |K|² = |Ω|² > 0 there. If Ω = 0, the expansion is 2 and Raychaudhuri gives 0 = 2κ − 2 − |σ|² with σ = 0. ∎

Check on Kasner [C]. With singularity at t = 0, K = t∂_t + (4/3)x∂_x + (1/3)(y∂_y + z∂_z). On the light cone |K|²/t² is 0 along the y axis and equals 0.115 and 0.268 at two intermediate directions. K is spacelike off the axes.

This agrees with the literature: the vacuum constructions of Rodnianski and Shlapentokh-Rothman use a homothetic field that is spacelike on the cone (reported in the review arXiv:2507.07636; I did not check the primary text) [L].

In spherical symmetry Ω = 0. The stable sigma-model solutions are therefore in the other class. **This is a real structural difference between nonflat vacuum solutions with sheared cones and the known stable counterexample.**

### 5.2 Conserved energy centered at c = 1

The rescaled flow e^{−s}Φ_s preserves ω, so it has a quadratic Hamiltonian

  **Q[h] = ω_B(h, (L − 1)h).**

This is the homothetic version of the Hollands–Wald canonical energy (arXiv:1201.0463). Q is conserved up to flux through the cone. For a test scalar field, φ̂ = wφ with L_K w = w, on the metric w^{−2}g for which K is Killing, the energy is ∫T(K, N) and the flux is computable [P]:

  **flux through the cone = ∫ (Kφ̂)(Kφ̂ − Ωφ̂).**

If Ω = 0 the flux is ∫(Kφ̂)² ≥ 0. Then Q < 0 for one perturbation implies that e^{−s}h cannot decay, so h does not grow slower than e^{s}. For untwisted backgrounds this gives a variational instability criterion that one can test with trial functions.

### 5.3 Target

**Conjecture 7 [J].** Every nonflat vacuum solution that is self-similar or discretely self-similar, with regular interior and regular past light cone, has a smooth physical mode with Re λ > 0, equivalently a supported physical solution growing slower than e^{2s}.

**What it would give [S].** With (a) a stable manifold theorem, (b) convergence of each bounded untrapped orbit to such a solution, and (c) the escape property of Section 1.2, Proposition 1 gives: data whose first singularity is approached through bounded untrapped germs are meagre. Without (b), the conjecture must be restated for all invariant sets, with Lyapunov exponents in place of rates.

### 5.4 Attempt for exactly self-similar solutions with sheared cone

1. By Lemma 6, K is spacelike in an open region inside the cone. **Proved.**
2. High-frequency wave packets there have negative energy: choose the wave vector so that T(K, N) < 0. **Proved for the test scalar field.** For gravity, Green–Hollands–Ishibashi–Wald (arXiv:1512.02644) construct constrained data of this type for black holes with an ergoregion [L]; the transfer is not checked.
3. The interior ball has only one exit. A rotating black hole in flat space loses the amplified wave to infinity. Here the regular center returns waves to the cone, as a reflecting wall does. Rotating black holes with reflecting boundary can be unstable (Cardoso et al., hep-th/0404096; Green et al. for all anti-de Sitter black holes with an ergoregion) [L].
4. Suppose e^{−s}h → 0 for every smooth h. Then Q[h] equals the total flux through the cone. **Holds for the test field.**
5. Total flux ≥ 0, which contradicts step 2. **THIS LINE FAILS.** With Ω ≠ 0 the integrand (Kφ̂)(Kφ̂ − Ωφ̂) has no sign. Negative energy can leave through the cone.

**The failure is not technical.**

- *Counterexample to the bare argument [P].* In Minkowski space, take the homothety plus a rotation, K = S + aR. It is spacelike on the cone, negative-energy data exist, and all modes still decay with rates −k + iam. Here Ω is a Killing rotation and the shear is zero. A correct proof must use shear, not only the spacelike region.
- *The known repair is unavailable [P].* The anti-de Sitter proof uses a Killing field that is null on the horizon, which restores the sign of the flux. Here one would need Ω to extend to a symmetry of the background. Then L_Ω q = 0 and the shear vanishes. So **the repair works only when the cone has no shear, which is the case where it is not needed.**
- *Strength matters.* For the reflecting-wall problem, instability needs the wall beyond a critical distance (Cardoso et al.) [L]. By analogy, a lower bound on strain, such as the given bound of 1, must be compared with the lowest oscillation frequency of the ball. This is a quantitative question, and no abstract argument settles it.

### 5.5 Test of the conjecture on Kasner

On Kasner (−1/3, 2/3, 2/3), the perturbation h = 2n y t^{−2/3} dx dz solves the linearized vacuum equations exactly [C, symbolic: all ten linearized Ricci components vanish]. It is smooth. Its magnetic Weyl curvature times t² is proportional to t^{−2/3}. The background has no magnetic part, so the mode is physical. Its rate is **λ = +2/3**. It is the linear part of the Bianchi II instability in Belinskii–Khalatnikov–Lifshitz dynamics.

- Conjecture 7 holds in this example.
- The rate lies in (0, 1). It is slower than time translation. Q controls only growth at rate ≥ 1, so **even a complete repair of step 5 would not find this mode by its growth rate.**
- Growing modes thus split into two types. Fast modes (Re λ > 1, as for Choptuik) have a partner that is more regular at the cone, and symplectic and variational methods can apply. Slow modes (0 < Re λ ≤ 1) behave like resonances, and energy methods centered at c = 1 do not control them.

### 5.6 A trace identity as a possible replacement

Smooth rates also enter a trace of Φ_s. For the scalar field on Minkowski space, with q = e^{−s}, the integral of the evolution kernel over the diagonal is

  (1 + q)∫_{|x| ≤ 1} ∂_t E(1 − q, (1 − q)x) dx = (1 + q)/(1 − q)³ = Σ_k (k + 1)² q^k,

which is exactly Σ e^{λs} over smooth modes. **[P**, by E(t,z) = δ(|z|−t)/4πt; series checked**]** The whole contribution comes from the light cone |x| = 1. On a curved background, backscattering adds an interior integral. If the identity extends **[J]**, then the largest growth rate, slow modes included, is the exponential growth rate of this trace, barring cancellation. This avoids energy signs and the threshold at rate 1. For gravity, gauge modes must be subtracted by an alternating sum. I have no lower bound for the interior term.

## 6. Where the analogy with dynamics breaks

| Feature | Effect |
|---|---|
| Infinite dimension | Symplectic volume leaves through the cone; Proposition 4 fails; attractors become possible (Minkowski is one). |
| Function spaces | The pairing exchanges H^k with supported H^{1−k}; it never acts within smooth modes. |
| Gauge | Harmless for the pairing (Theorem 2(i)). Harmful for nonlinear steps: position of p, choice of slicing. |
| Constraints | Harmless at linear level if h* solves them. The nonlocal correction limits perturbation size, which matters for the escape property, not for finding modes. |
| Loss of derivatives | A stable manifold theorem for a quasilinear system near a twisted, sheared cone is not available from general theory. |
| No parameters | No Kupka–Smale perturbation of the equation; hyperbolicity must be proved for each solution or uniformly from strain. |
| Compactness | No conserved coercive scale-invariant quantity, so bounded orbits need not converge to self-similar solutions, and unbounded orbits are not covered. |
| Unstable but recurrent sets | Growth without escape is compatible with an open basin (Section 1.2). |

## 7. Recommended next step

The deciding calculation is the largest smooth physical growth rate on one twisted self-similar vacuum solution with regular center and nonzero cone shear, or first for a test scalar field on it.

- A positive physical gravitational rate supports Conjecture 7. The size (above or below 1) selects the method: energy form or trace identity.
- All physical rates negative on a solution that is smooth at the cone and has no trapped surface refutes Conjecture 7, and would indicate a vacuum attractor. If the solution is regular only to finite order, the test must state which perturbation class it uses.

## 8. Not checked

- The Fredholm theory for smooth modes when K is spacelike on the cone. The bound of Section 2.3 is derived only for an untwisted cone.
- The extension of the trace identity beyond Minkowski space.
- Linear stability of the *coupled* sigma-model solutions: taken from the task statement. The Bizoń–Wasserman paper (gr-qc/0006034) says that it does not study it and only calls it plausible at small coupling.
- Novelty. As instructed, I did not search for existing approaches to cosmic censorship.

## Sources consulted

- Wojtkowski–Liverani, Conformally symplectic dynamics and symmetry of the Lyapunov spectrum: https://link.springer.com/article/10.1007/s002200050347 (search summary only)
- Hollands–Wald, Stability of black holes and black branes: https://arxiv.org/abs/1201.0463 (search summary only)
- Green–Hollands–Ishibashi–Wald, Superradiant instabilities of asymptotically anti-de Sitter black holes: https://arxiv.org/abs/1512.02644 (search summary only)
- Cardoso–Dias–Lemos–Yoshida, The black hole bomb and superradiant instabilities: https://arxiv.org/abs/hep-th/0404096 (search summary only)
- Hintz–Xie, Quasinormal modes and dual resonant states on de Sitter space: https://arxiv.org/abs/2104.11810 (search summary only)
- Gundlach, Understanding critical collapse of a scalar field: https://arxiv.org/abs/gr-qc/9604019 (relevant lines read)
- Bizoń–Wasserman, self-similar solutions of the coupled SU(2) sigma model: https://arxiv.org/abs/gr-qc/0006034 (relevant lines read)
- Critical phenomena in gravitational collapse (review): https://arxiv.org/abs/2507.07636 (search summary only)
- Survey, Hyperbolic dynamical systems: https://arxiv.org/abs/0804.3192 (search summary only)

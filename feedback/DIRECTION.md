# Direction dependence, shape, memory, and counting at a vertex (2026-12-30)

One author (AI), no second reader. Script and log: `direction/check.py`, `direction/check.log`.
Labels: **PROVED** (argument here, not refereed); **COMPUTATION**; **CITED**; **FORMAL** (scaling argument); **REFUTED**; **OPEN**.
[Bk] = SCC_BACKWARD.md, [Nos] = NOSYM_INSTABILITY.md, [VV] = VACUUM_VERTEX.md, [Mod] = MODULI.md, [HL] = HORIZON_LOSS.md, [CG] = CONE_GENERAL.md, [M] = MECHANISMS.md, [Near] = ROUTE_NEAR.md.

## 0. Results

| idea | verdict | level |
|---|---|---|
| A. Direction dependence | **Partly survives.** The blueshift does depend on the direction, also in an exact example. It changes the threshold for rough perturbations. **It gives no instability for smooth perturbations:** the condition that a smooth pulse needs is, up to equality cases, the condition that contradicts "N is the past cone of O" (Theorem 1) | exclusion PROVED at each fixed generator; link to trapping FORMAL |
| B. Shape | Naive claim (persistent shear forces a caustic before O) **refuted** below a sharp constant, true above it: the log-mean of \|σ_P\|² is ≤ 1/2 on each generator. No contradiction with a nonflat vertex | PROVED |
| C. Memory | **Refuted** as an obstruction. Total memory converges and the mass aspect has a limit. The echo condition is always solvable | PROVED for the model at null infinity, given the scaling law |
| D. Sharper count | **Refuted.** No count of cone conditions gives the codimension. The codimension is the number of growing modes | reasoning PROVED; the examples are NUMERICAL and CITED |

**Strongest new statements.**
- **Theorem 1 [PROVED].** The null generators of N never form an attractor of the rescaled null geodesic flow. No symmetry, any matter, echoing case included.
- **Theorem 2 [PROVED].** In vacuum, at a generator that is fixed by the homothety without rotation, a wave packet that enters the region of size s around O must have wavelength ≤ Cs at distance 1. This is no better than at a regular point. For the round scalar cone the bound is s^{1−κ}, which is weaker.

**Plain meaning.** A singular point does look different from different directions, and light gains energy at different rates. We asked if one could aim a smooth pulse along the worst direction. The answer is no for smooth pulses: where the energy gain is large, the light cone also distorts the pulse, and the two effects compensate. If they did not, the cone would not be the past light cone of the point.

**Implication:** instability under smooth perturbations cannot come from blueshift in a special direction. It must come from a growing mode. **Verdict: bad for the hoped-for shortcut, good as a restriction:** one more class of mechanisms is excluded.

---

## 1. Direction dependence (A)

### 1.1 Rates at a generator
Φ or K = homothety. s = scale (K = s∂_s, s → 0 at O). On N choose the tangent field L = K−Y, Y tangent to the sections, γ = s²γ₀. For a generator η fixed by the homothety (or an ergodic average over generators) let
- A = weight of the affine parameter: λ ~ s^A. κ_N = A−1 is the blueshift rate relative to the scale;
- y₁ ≥ y₂ = growth rates of the separation of generators on the rescaled sphere, toward O. ȳ = ½(y₁+y₂), D = 1−ȳ, so 𝒟 ~ s^D;
- δ = half the difference of the eigenvalues of sym∇Y, and ω₀ = the rotation part of ∇Y. Then y_{1,2} = ȳ ± r, r = Re(δ²−ω₀²)^{1/2}.

Vacuum Raychaudhuri at η gives, with n = 1−m of [VV] (1.1),
 (1.1) **A = D + δ²/D, n = δ²/(D²+δ²).** [PROVED, symbolic check]
The exponent B of [Nos] grows like (A−D)·|log s|. So "relative to area" the rate is A−D ≥ 0, and "relative to scale" it is A−1.

### 1.2 Is the rate necessarily non-constant?
1. *At one scale: yes [PROVED].* On each section the shear is a trace-free symmetric tensor on S², so it has a zero. If N is not shear-free, |σ_P|² is not constant. (Codazzi is not needed.)
2. *Axisymmetric vacuum: the two axis generators have zero shear, so B = 0 exactly [PROVED].* If the shear does not vanish identically, B > 0 on others.
3. *Averaged over all scales, without symmetry: no [PROVED for cone data only].* Every pair (γ₀,Y) with div Y < 2 gives smooth self-similar cone data, since Raychaudhuri only fixes the acceleration of L. Choose Y of gradient type with two sinks, two sources, and two saddles, and δ/D = c at all six. Then n = c²/(1+c²) at all fixed generators, although the shear has zeros elsewhere (generators pass these zeros once). Existence of an interior is not claimed.
4. *Exact example of direction dependence.* On the cone of Kasner (−1,2,2)/3, λ ~ s^{2/3} at the two poles and s^{5/3} elsewhere: κ_N = −1/3 and +2/3. **So "κ is one number" ([CG] Proposition 1) does not apply to this vacuum vertex.** The proposition is correct. Its hypothesis, bounded torsion, fails for a lapse that is smooth on one section.

### 1.3 The past-cone condition
Null geodesics near η, modulo the homothety, have five exponents per unit of −log s:
 (1.2) **2−A (transversal label), y₁, y₂ (generator label), 2−A−y₁, 2−A−y₂ (direction).**
*Proof.* A fixed label w has rescaled size w·s^{A−2}. The space of null geodesics has a contact form, which has weight 2−A. Its differential pairs directions with labels, and the generators of N form a Lagrangian subspace. So conjugate exponents add to 2−A. ∎
*Check:* Kasner, axis of p₃: A = 1+p₃, y_j = p_j−p₃, offsets decay like s^{1−p_i}. All agree; for (−1,2,2)/3 also numerically: −1, 4/3, 1/3 [COMPUTATION].

> **Theorem 1 [PROVED].** *Let P = I⁻(γ), γ timelike and invariant under the homothety, P globally hyperbolic, N = ∂P a C² null hypersurface ruled by generators that end at O, metric C³ up to N, rescaled geometry compact. Let Λ ≠ ∅ be a compact invariant set of generators. Then Λ is not asymptotically stable for the rescaled null geodesic flow. In particular the five numbers (1.2) are not all negative at a fixed generator.*

*Proof.* Let η ∈ Λ and let p_j ∈ P converge to a point of η. P is the increasing union of I⁻(γ(σ)), σ → end. J⁻(γ(σ)) is closed in P and does not contain points of N. So p_j ∈ ∂I⁻(γ(σ_j)) for some σ_j → end. There is a null geodesic ζ_j from p_j to γ(σ_j) in this boundary. A limit of ζ_j is a causal curve from a point of N that stays in P̄. It cannot enter P, since its starting point would then be in P. So it is in N, and it is η, because N is C². Hence ζ_j starts arbitrarily close to η in phase space. If Λ is asymptotically stable, ζ_j stays close to Λ for all later scales. But ζ_j ends on γ, which has a positive rescaled distance from N. Contradiction. ∎

- *Round case:* all generators together form Λ. So **A ≤ 2, that is κ_N ≤ 1**. Consistent with all known round examples: smooth self-similar scalar interiors have κ_N = k² < 1 and k² → 1 along the known sequence (COUNTING.md). The echoing solutions have 0.386, 0.661, 0.768, 0.824 (THIRD.md). So the bound cannot be improved in general.
- An ergodic measure with only negative exponents sits on an attracting periodic orbit (standard for C^{1+α} maps, CITED from memory). So for echoing vertices the exclusion holds for all ergodic measures with five nonzero exponents.

### 1.4 A pulse aimed at one direction
A packet of width w in the transversal label, angular size θ_i, spread of directions p_i, satisfies θ_ip_i ≥ w (uncertainty). To be inside the rescaled unit region around η at scale s, each spread must be ≤ 1 there. By (1.2) the least restrictive width is w = s^W with
 (1.3) **W = max_i[ y_i⁺ + (2−A−y_i)⁺ ] ≥ 2−A**, θ_i = s^{y_i⁺}.
*Cost of localization in C^k.* The amplitude of a C^k-small pulse is at most δw^k. Since θ_i ≥ w, **localization in angle costs nothing more in C^k**. It costs energy, through the factor θ₁θ₂.

*Trapping.* A pulse in a cap of rescaled size Θ needs energy per solid angle larger by Θ⁻² (a boosted sphere: smallest radius/largest radius ~ Θ²; mechanism of Klainerman–Luk–Rodnianski, 1302.5951). By [Nos] (3.3) the full-sphere threshold is h ~ s^{A+2D−2}. Both factors combine to: total energy × blueshift s^{1−A} ≥ s, that is
 (1.4) δ²w^{2k+1}θ₁θ₂ ≥ c·s^A.
So a necessary condition for C^k-small pulses at arbitrarily small s is
 (1.5) **k < k_c := (A − y₁⁺ − y₂⁺ − W)/(2W) if W > 0. Every k is possible only if W = 0.** [FORMAL]

- *Round:* W = 1−κ, A = 1+κ, so k_c = κ/(1−κ), the known border.
- *Anisotropy moves the border at finite k.* The numbers A, y_i, W depend on the direction.
- *(1.5) is an upper bound, not sharp.* For Minkowski space with K = scaling + boost of rate a it gives a/2; the true value is 0, because the trapped surface also passes through directions where the strip is too thin. The conclusions below are negative, so an upper bound is sufficient.

**Exact condition for smooth pulses.** W = 0 if and only if
 (1.6) **y₁, y₂ ≤ 0 and κ_max = A−1 ≥ 1+|y₂|.**
In words: the blueshift rate must exceed the round threshold 1 by the contraction rate of the generators. Equivalently, all five numbers (1.2) are ≤ 0. **Theorem 1 excludes this with strict inequalities.** For zero exponents Theorem 1 still applies if the corresponding set of generators is stable (round case, limit cycles). *Not excluded:* degenerate equality cases.

### 1.5 Vacuum
> **Theorem 2 [PROVED].** *Homothetic vacuum, hypotheses of Theorem 1, η a fixed generator with ω₀ = 0 (for example each fixed generator of a cone with polarized symmetry). Then W ≥ 1.*

*Proof.* By (1.1) 2−A−y₂ = 1 + δ(1−y₁)/(1−ȳ). If y₁ ≤ 1 this is ≥ 1. If y₁ > 1, then W ≥ y₁ > 1. ∎ (This uses (1.1) only, not the conclusion of Theorem 1. Also 2·10⁵ random samples. For Kasner W = 1−p₁ exactly.)

- So w ≤ Cs, as at a regular point of flat space. In vacuum the shear that makes the blueshift also stretches or squeezes the pulse by at least the same amount. For the scalar field the flux is isotropic, and there is no such cost.
- (1.5) becomes k < (A−1)/2 at most. For Kasner (−1,2,2)/3 off the poles: W = 4/3, A = 5/3, k_c = 1/8, against the value 2 of the round formula with κ = 2/3.
- *With rotation:* W ≥ 1−δ²/D+r, r = 0 if ω₀ ≥ δ. A rotating shear axis averages the distortion, and vacuum then behaves like the scalar field. So **twist is the only way in vacuum to have an effective blueshift** at a fixed generator. In an echoing vertex a shear axis that changes from echo to echo can do the same. At an attracting spiral generator Theorem 1 gives the new restriction δ² ≤ D, so
 (1.7) **n ≤ 1/(1+D) < 1/2.** [PROVED]

### 1.6 Agreement with [Bk] Theorem 3
There is no contradiction. [Bk] concerns H, along which waves move *away* from O and the area grows: 𝒟 is concave and starts at 0, so the frequency can rise only by a bounded factor on almost all generators. Here the cone is N, and waves move *toward* O. On N, B → ∞ is allowed on almost every generator (Kasner: all but two). What counts at H is energy at a fixed distance. What counts here is energy at the scale s. Directions with y₁ > 0 are repelling and form a set of measure zero; the factor θ₁θ₂ in (1.4) is their price.

---

## 2. Shape (B)

**Definition.** Shape of a section S: 𝒮(S) = mean of |σ_P|² over S, σ_P = shear along the canonical vector P_L = (−λ)∂_λ ([VV] Section 1). It does not depend on the scaling of λ.

**2.1 What a regular past cone forces.** 𝒟″ = −q𝒟/λ², q = ½|σ_P|² ([VV] (1.1)).
> **Proposition 3 [PROVED].** *(i) On each generator that reaches O without a conjugate point, every limit of the mean of ½|σ_P|² over τ = −log(−λ) is ≤ 1/4. (ii) If ½|σ_P|² ≥ ¼+ε on a τ-interval of length ≥ π/√ε, there is a conjugate point before O. (iii) The constant 1/4 is sharp for 𝒟.*

*Proof.* (i) dn/dτ = n−n²−q, 0 ≤ n < 1. So the mean of q equals the mean of n−n² ≤ 1/4. (ii) Sturm comparison with constant q: 𝒟 = e^{−τ/2}cos(√ε τ+c). (iii) q = 1/4 gives 𝒟 = (−λ)^{1/2} > 0. ∎

- So the naive claim is **false below 1/4 and true above it**. Kasner (−1,2,2)/3 has q = 9/100 off the poles. Every Kasner triple has q ≤ 9/100 on the axis of p₃.
- The remaining restriction is therefore size of shear, plus Theorem 1. It is far from "shear tends to zero".

**2.2 Limit, oscillation, or decay?** Exactly self-similar: 𝒮 is constant. Echoing: periodic. If not flat, it is not zero in any period ([VV] Corollary 1). In general, "first singular point with regular past cone" implies only Proposition 3. If 𝒮 decays so fast that the flux is finite, the rescaled interior becomes flat under the bound (B) of [VV] Theorem 5. I have no statement for slow decay such as 𝒮 ~ 1/τ.

**2.3 Nonexistence?** No. Persistent shear means that generators reach O with different affine rates (2/3 and 5/3 in Kasner), not that they cross. **Verdict: nonexistence argument refuted by an exact solution; a sharp bound remains.**

---

## 3. Memory (C)

Notation: u = retarded time, u\* = that of H, C_AB = asymptotic shear, N = ∂_uC = news, m = mass aspect. ∂_um = −⅛|N|²+¼D^AD^BN_AB.

**3.1 Scaling law [from HL, given (E) there].** Radiation from scale s reaches null infinity with amplitude ~s and width ~s^{1−a₊}. So on generators in the basin of an attracting generator without drift correction
 (3.1) C(u) = C\* + |u−u\*|^P F(log|u−u\*|), P = 1/(1−a₊) ≥ 1, F periodic (echoing) or constant.

**3.2 Total memory converges [PROVED from (3.1)].** Linear memory per echo ~ s, energy and nonlinear memory per echo ~ |u−u\*|^{2P−1}. Both are geometric. For a scale factor e^{−3.4} per echo the sum is 1.035 times the first term. So C and m have limits at u\*.

**3.3 Is there a condition on the angular pattern?** The same pattern in each echo gives no condition. For the energy part write m−m\* = |u−u\*|^{2P−1}M(z), z = −log|u−u\*|. Then M′−(2P−1)M = −⅛|·|², periodic. The operator has eigenvalues −(2P−1)+ik ≠ 0. **So there is exactly one periodic M for every news pattern, with no solvability condition** [PROVED; residual 10⁻¹⁴]. The term with ¼DDC is explicit. For l = 0, 1 the same holds: mass and momentum emitted in late echoes tend to zero with s. The limit m\*(ϑ) is not forced to be isotropic. It contains the mass that is outside the vertex.

**3.4 Regularity of null infinity at u\*.**

| quantity | a₊ = 0 | a₊ > 0 |
|---|---|---|
| C, m | continuous, Lipschitz | C^P for C, C^{min(P,2P−1)} for m |
| news | bounded, oscillates, **no limit** if F is not constant | → 0 like \|u−u\*\|^{a₊/(1−a₊)} |
| news in L² | yes | yes |
| ∂_uN (curvature) | ~\|u−u\*\|⁻¹ | ~\|u−u\*\|^{P−2} |

The last row is the background row of [HL] 1.4. So memory is the same information as the coefficient b of [HL], integrated twice, and gives nothing new.
- *With drift [FORMAL]:* near a repelling generator the pattern has angular width s^{y}, y > 0. So sufficiently high angular derivatives of the news are unbounded as u → u\*. This agrees with TRAPPED_TO_SCRI.md 1.6: energy bounds the news in L² and cannot bound its angular derivatives.

**3.5 Weak censorship.** Null infinity ends at u\* because the exterior beyond H is not determined, not because C, m, or the energy diverge. All these quantities have finite limits. **So no balance law at null infinity can exclude the vertex. Verdict: refuted as an obstruction.**

---

## 4. Counting (D)

**4.1 What replaces the vertex conditions.** For a regular vertex, cone data must satisfy infinitely many compatibility conditions at the tip (Choquet-Bruhat–Chruściel–Martín-García, CITED from memory). For a self-similar singular tip they are replaced by S = 0 ([Mod] 1.1): two functions on the generators, the coefficient of the non-smooth branch. Free data: two functions. Formal index 0 in both cases.

**4.2 Conditions on cone data are not conditions on Cauchy data [PROVED].** Every development from smooth Cauchy data satisfies all of these conditions on the past cone of each of its regular points. So infinitely many conditions on the cone have codimension 0 in the Cauchy data. The same holds at a singular tip: smoothness of N∖O is automatic from the data.

**4.3 Is there a count independent of modes?** **No**, if "count" means a number that depends only on the equations, the number of free functions, and the regularity and vertex conditions.
*Proof.* Such a number is the same for all solutions of one system in one class. But in the Einstein–scalar system solution 1 has 1 growing direction and solution 2 has at least 157 ([Near] 4.4, NUMERICAL). For wave maps ℝ^{1+3} → S³ the ground state has codimension 0 (1707.09812, CITED) and the excited self-similar solutions have positive codimension (known numerically and from the literature, not re-read). ∎

**4.4 Correct form [CONJECTURE].** Let Z be a smooth visible vertex, and suppose that no exponent W of 1.4 vanishes and there is no neutral mode. Assume also a nonlinear stable-manifold theorem. Then the data with a vertex asymptotic to Z form locally a submanifold of codimension = number of growing modes, with multiplicity, without translations and symmetries. The count is finite by [Mod] Theorem 2 under its hypothesis (T). It is 0 for a stable vertex. So "infinite codimension" and "finite positive codimension from counting" are both unavailable. **The count reduces to: is there at least one growing mode? Verdict: refuted as an independent argument.**

---

## 5. Pushing the best survivor, and what remains

**5.1 Combined statement.** At each fixed generator of a homothetic or echoing vertex, with nonzero exponents, W > 0 [PROVED: if some y_i > 0 then W > 0, and if both are < 0 use Theorem 1]. In vacuum without rotation W ≥ 1. So at ray level each packet of fixed smoothness C^k with k > k_c enters the region of scale s with energy/s → 0. Hence:
> *Smooth perturbations have no high-frequency instability along N in any direction. An instability of a vertex for smooth data must be a mode at the scale of the vertex, or come from null geodesics trapped inside P* [FORMAL: ray level to waves].

**5.2 Use for [Mod] Theorem 2.** Its hypothesis (T) asks A < 2 on N. With drift, A ≥ 2 is compatible with W > 0, if a direction exponent 2−A−y_i is positive. By (1.1) this is formally possible at an attracting generator with large contraction (A = 1+a(1+a)/(2+a) for y = (0,−a), so A ≥ 2 for a ≥ √2). **So W > 0 is the natural replacement of (T) on N**, and at fixed generators with nonzero exponents it is now a theorem. The estimate for waves with W in place of (T) is not written. This is the first unproved line of this part.

**5.3 What this does not do.** It proves no instability and no case of censorship. It removes direction-dependent blueshift from the list of candidates for the open line (S_C²)/(U). The open question is still the existence of one smooth growing or slowly decaying mode.

**5.4 Useful next problems.** (1) Finite spectrum with W > 0 for scalar waves on Kasner. (2) Can a vacuum vertex have a rotating generator with δ² close to D? This decides if vacuum can imitate the scalar blueshift. (3) Theorem 1 on H, with the time direction reversed.

## 6. Prior work (brief)
Four web searches on 30 December 2026 (directional blueshift and null geodesic flow at self-similar vertices; memory and news in critical collapse; localized pulses; the constant 1/4 in Raychaudhuri's equation). Only result pages were read. arXiv, Zenodo, and GitHub were not searched directly.
- *Related:* localized trapping, [1302.5951](https://arxiv.org/abs/1302.5951); Bondi mass and news of near-critical scalar collapse show discrete self-similarity, [gr-qc/0411078](https://arxiv.org/abs/gr-qc/0411078) (search extract); perturbations of self-similar Vaidya at H, [gr-qc/0505036](https://arxiv.org/abs/gr-qc/0505036) (search extract).
- *Classical:* the constant 1/4 is Kneser's; 1.3 uses standard contact geometry of null geodesics.
- *Not found:* Theorems 1 and 2. The search is too short to support a novelty statement. **No claim of novelty.**

## 7. Points for a second reader
1. Theorem 1: an invariant timelike γ with P = I⁻(γ) is a hypothesis. The limit argument needs N to be C².
2. (1.2) with rotation: exponents are real parts.
3. (1.4), (1.5): scaling only, with the trapping criterion for caps on a curved cone taken from the Minkowski cone.
4. Equality cases of (1.6), and invariant sets with zero exponents that are not stable, are not covered.
5. Theorem 2 needs a generator fixed by the homothety. Periodic or recurrent generators in echoing vertices are not covered.

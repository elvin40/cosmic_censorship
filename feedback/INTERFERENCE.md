# Successive passes of a gravitational wave through the center: interference and selection rules for an echoing vacuum vertex (2026-12-30)

One author (AI), no second reader. Scripts and logs in `interference/`: `passage.py`, `green.py`, `helicity.py`, `cs_identity.py`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL**; **CITED** (statement read, proof not checked); **CONJECTURE**; **OPEN**.
[VV] = VACUUM_VERTEX.md, [BC] = BOTH_CONES.md, [Mod] = MODULI.md, [T3] = THIRD_ORDER.md, [T2] = SECOND_ORDER.md.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | At first order around flat space the set of echoing waves that are regular at the center and on the past cone is **empty**, for every period, angular number, and helicity. The same holds at every order | PROVED (2.1, 2.2) |
| 0.2 | The amplitude therefore has a positive lower bound in each class with uniform bounds. No explicit constant can be extracted from the earlier results. There is an explicit **upper** bound: the mean of ½\|σ_P\|² on the past cone is ≤ 1/4 | PROVED (2.3) |
| 0.3 | **Successive passes, linear propagation.** An earlier pass, larger by the factor λ, contributes to the present one with the weight λ⁻². The propagation kernel is positive, and the sum over all passes converges. Its norm is exactly 1/6 | PROVED on Minkowski space (Section 3) |
| 0.4 | A free wave that passes a regular center gets the factor **−1** along each ray (phase π, not π/2). This holds for every l ≥ 2 and both polarizations. Its helicity does not change | PROVED, checked numerically (4.1) |
| 0.5 | **Correction of the task text.** Three waves of the same *physical* helicity do have a nonzero resonant cubic term. The rule of [T3] concerns helicity *labels* in which a conjugate wave counts with the opposite sign | NUMERICAL, and by definition of the labels (4.2) |
| 0.6 | Vacuum has no analog of φ → −φ. A half-period symmetry must be an isometry combined with the scaling. With axisymmetry and no twist, prolate and oblate half cycles cannot be copies of each other | PROVED (4.3) |
| 0.7 | With twist, a pattern is permitted in which the cross polarization changes sign after each half period and the plus polarization does not. Then the mean of E·B is zero | PROVED that it is consistent; existence OPEN (4.3) |
| 0.8 | Angular momentum gives no condition on the helicity content | PROVED (4.4) |
| 0.9 | **The curvature identity of [BC] for the echoing case.** Per period, ∫(\|E\|²−\|B\|²+2iE·B) equals an explicit integral over the past cone, (4.4) | PROVED; checked numerically on two Kasner metrics and three frames |
| 0.10 | None of the rules excludes an echoing vacuum vertex. They do not force one pattern either | conclusion, Section 5 |

**Plain meaning.** The question was whether repeated passes of a gravitational wave can add up, or whether a rule forbids it. Passes can add up. But old passes lose weight quickly, so there is no build-up from many small passes. Each pass must be created again by strong self-interaction. No symmetry rule that we found forbids this.

**Implication.** The interference idea does not give a proof that vacuum vertices do not exist. It gives a sharper description of what a vacuum vertex must look like. **Verdict: neutral.** The result supports neither "smooth vacuum vertices do not exist" nor "they exist only in a rigid pattern".

---

## 1. Prior work

*Searched on 30 December 2026:* five web searches (Gouy phase and helicity at a focus; antipodal matching in linearized gravity; vacuum critical collapse with polarization; helicity in graviton scattering; quadratic mode coupling and parity). Read in part, full text: 2612.21206, 2606.27431, 2102.09579, 2303.05530. I did not query Zenodo, GitHub, INSPIRE, or the arXiv listing in this session.

| source | relation | read |
|---|---|---|
| General optics (Gouy phase); [1206.1109](https://arxiv.org/abs/1206.1109) (caustic echoes in Schwarzschild) | total phase π through a point focus in three dimensions; −π/2 for each caustic. A point focus counts twice, so this agrees with 0.4 | search extracts |
| Antipodal matching at null infinity, for example [1901.05942](https://arxiv.org/abs/1901.05942), [2605.24512](https://arxiv.org/abs/2605.24512) | 0.4 is a form of this known statement | search extracts |
| [1306.4035](https://arxiv.org/abs/1306.4035), [hep-th/0502160](https://arxiv.org/abs/hep-th/0502160) | tree amplitudes: ++→++, +−→+−, −−→−−. All others with four waves vanish | search extracts |
| [2405.10270](https://arxiv.org/abs/2405.10270), [2410.14529](https://arxiv.org/abs/2410.14529) | parity and angular rules for quadratic modes of black holes. The same rules are used in 4.3 | search extracts |
| [2612.21206](https://arxiv.org/abs/2612.21206), Section I | states already that squares of even modes are even, while odd modes also create even ones | passages |

I found no discussion of helicity at a gravitational focus for echoing solutions. **No claim of novelty.** 0.1, 0.4, and the bound in 0.3 are elementary.

---

## 2. The echoing ansatz near flat space

### 2.1 First order
P = past of O = {r < T}, T = −t > 0, N = {r = T}. Discrete self-similarity with period Δ: Φ\*g = μ²g, μ = e^{−Δ}. For h(t,r,ϑ) = H(τ,r/T,ϑ), τ = −log T, the Cartesian components of the linearized Weyl tensor W solve □W = 0. They are sums of terms homogeneous of degree
 (2.1) σ = −2+iω, ω ∈ (2π/Δ)ℤ.
(If Φ contains a rotation by the angle α about an axis, ω is shifted by mα/Δ.)

> **Proposition 1 [PROVED].** *A solution of □u = 0 in P, homogeneous of degree σ ∉ {0,1,2,…}, with angular number l and regular at the center, is a multiple of*
>  (2.2) u = Y_{lm}(ϑ)∫_{−1}^{1}(T−rs)^σP_l(s)ds.
> *Near N it is δ^{σ+1}/(−(σ+1)r)·(1+O(δ)) plus a smooth function, δ = T−r, with log δ if σ is a negative integer. The coefficient is never zero. So for σ = −2+iω we have |u| ~ c/δ, and u is not in L² up to N.*

*Proof.* (2.2) is a superposition of plane waves (T−x·n′)^σ, so it solves the equation. The regular solution of the radial equation is unique. The integral is singular at N only from s = 1. One integration by parts gives the first term, with P_l(1) = 1. ∎

**So the set of regular first-order echoing waves is empty [PROVED].** [Mod] Theorem 1 is the case ω = 0. The only homogeneous solutions that are regular at N are polynomials (σ = 0, 1, 2, …). For W these have rate ν = 2+σ ≥ 2. They describe regular points, not echoes.

*Meaning.* A free wave can echo at the center only if infinitely many wave packets come in, and they accumulate at N. This accumulation is the singularity 1/δ. Smoothness at N says that no such supply comes from outside. In a smooth echoing solution **all** incoming radiation at small scales must be produced inside by the nonlinear interaction.

### 2.2 All orders and the exact statement
- *Formal series.* Let g_ε = η+εh₁+ε²h₂+… be echoing, with a period that can depend on ε, and with Φ₀ = scaling times rotation. h₁ is gauge by 2.1. After the gauge change h₂ solves the same linear equation, and so on. So the series is trivial at each order [PROVED for formal series, with curvature regular up to N].
- *Exact.* [BC] Theorem 1 (iii): an echoing vacuum vertex whose data, on a slice slightly larger than P, are close to flat data is flat. So the smooth vacuum vertex is a strong-field object. **Perturbation theory about flat space cannot construct it.** This confirms the statement in the task.

### 2.3 Bounds on the amplitude
Notation of [VV]: σ_P is the shear along P_L = (−λ)∂_λ, and m = −P_L log 𝒟 ∈ (0,1].

> **Proposition 2 [PROVED].** *Let N be the past cone of an echoing vacuum vertex as in [VV] Corollary 1, and let dν be a P_L-invariant probability measure on N/Φ. Then*
>  (2.3) **∫½|σ_P|²dν = ∫m(1−m)dν ≤ 1/4.**
> *Per unit of −log 𝒟 the mean flux is ≤ 1−∫m dν < 1.*

*Proof.* Integrate P_Lm = m²−m+½|σ_P|². For the second statement divide by ∫m dν and use ∫m² ≥ (∫m)². ∎ (Kasner (−1,2,2)/3 on the equator: m = 9/10 and ½|σ_P|² = 9/100.)

> **Proposition 3 [PROVED].** *Fix Δ₀, Δ₁, Λ. Consider nonflat echoing vacuum vertices with Δ₀ ≤ Δ ≤ Δ₁ that satisfy (B) of [VV] 4.2 with constant Λ on a fixed scale-invariant neighborhood of P∪N. There is c(Δ₀,Δ₁,Λ) > 0 with sup_N|σ_P| ≥ c and ∫_{N/Φ}|σ_P|² ≥ c.*

*Proof.* Otherwise a sequence converges in C³ to an echoing vertex with σ = 0 on N. By [VV] Corollary 1 it is flat. Then a member of the sequence is close to flat on a slice larger than P, and it is flat by [BC] Theorem 1. This is a contradiction. The integral bound follows from the sup bound by the derivative bounds. ∎

- **c is not explicit.** It comes from compactness and from the small-data theorem. It can tend to 0 as Λ → ∞ or Δ₀ → 0.
- *An attempt that fails.* Neglect the metric coupling and use □Q = 6(Q²−⅓tr Q²) for Q = E+iB (coefficient from memory). With the norm 1/6 of Section 3 this gives T²|Q| ≥ 3/2. Kasner (−1,2,2)/3 has T²|Q| = 4/9 and violates it. So the metric coupling has the same importance as the curvature term, and such an estimate is not a valid bound.

---

## 3. Do successive passes add up?

Consider □u = F in P, with F homogeneous of degree −4+iω or, more generally, echoing. This is the form of the exact equation □Rm = Rm∗Rm for Cartesian components with the wave operator replaced by the flat one. Let ‖u‖ = sup T²|u| and ‖F‖ = sup T⁴|F|.

> **Theorem 4 [PROVED].** *(i) For each bounded echoing F there is exactly one echoing u that is regular at the center and bounded up to N. It is the retarded solution, u = 𝒢F. Its kernel has one sign, and ‖𝒢‖ = 1/6 for the sup norm.*
> *(ii) At the center, sources at scales larger than λT contribute at most the fraction*
>  (3.1) **3λ⁻² − 2λ⁻³**
> *of the bound ‖F‖/6. For smooth F the contribution of a pass that is older by k periods is asymptotically a constant times e^{−2kΔ}.*
> *(iii) There is no resonance. The operator F ↦ u of degree σ has a kernel only for σ = 0, 1, 2, …, at distance 2 from the echoing line Re σ = −2.*

*Proof.* P contains the past of each of its points. So the retarded integral uses F only inside P. Its kernel is positive up to the overall sign. For F = T⁻⁴ it converges, and it is T⁻²/6, since □(T⁻²) = −6T⁻⁴. By positivity |𝒢F| ≤ ‖F‖T⁻²/6, for each norm on tensor components. This proves existence and the norm. Uniqueness is Proposition 1. At the center with F = T⁻⁴ the integral is ∫₀^∞ρ(T+ρ)⁻⁴dρ. The part ρ > (λ−1)T is T⁻²(1/(2λ²)−1/(3λ³)). A smooth source that is supported at one scale gives a field that is smooth at O. So near O it is a constant plus O(T), and T²u ~ T². This gives the ratio e^{−2Δ}. (iii) is Proposition 1 together with the polynomial solutions. ∎

`green.py` [NUMERICAL]: for each l ≤ 12 and 0 ≤ ω ≤ 40 the norm for one angular number is ≤ 0.1667. It is largest at l = 0, ω = 0, and it decreases with l. The first exponents with a kernel are σ = l.

| period Δ | 0.1 | 0.5 | 1 | 2 | 3.44 (scalar field) |
|---|---|---|---|---|---|
| (3.1) at λ = e^Δ: at most this fraction comes from earlier periods | 0.97 | 0.66 | 0.31 | 0.05 | 0.003 |

**Answer to the interference question, at this level.**
- Passes with identical shape add with the *same* sign and weights e^{−2kΔ}. The sum is 1/(1−e^{−2Δ}). With alternating sign after half a period H = Δ/2 it is 1/(1+e^{−2H}).
- So addition is constructive for the repeated pattern, but it is always finite. A small wave cannot grow by many passes.
- For short periods (Δ ≈ 0.5 or less, as in the numerics) several earlier passes contribute. For long periods only the current pass does.
- *Limit.* On the strong background the ratio e^{−2Δ} is replaced by the rate of the slowest smooth mode. That rate is not known, and [Mod] Theorem 2 gives only finite dimension.

---

## 4. Selection rules

### 4.1 Passage through the center
> **Proposition 5 [PROVED].** *Let h_ij = ∫_{S²}g(n′·x−t)A_ij(n′)dn′, where A(n′) is symmetric, trace-free, and transverse to n′, and ∫g = 0, G′ = g. These are the free waves with a regular center. On the ray with direction n and retarded time u, as r → ∞,*
>  (4.1) at −rn, before the passage: −(2π/r)G(−u)A(n); at +rn, after it: +(2π/r)G(−u)A(n).

*Proof.* Stationary points of n′·x are n′ = ±x/r. Integrate in the polar angle about each. ∎

Consequences:
1. **The factor along each ray is −1, for each l and each polarization.** This is the phase π of a point focus in three dimensions, two conjugate points with π/2 each. The profile is not changed (no Hilbert transform). It does not depend on l, so the angular number places no condition on repetition.
2. **Helicity is preserved** relative to the direction of propagation, since A(n) is the same tensor. Independent reason: the linear equations commute with E+iB → e^{iϑ}(E+iB).
3. *At a fixed angle* incoming and outgoing waves come from antipodal points. The factor is −(parity): (−1)^{l+1} for electric type and (−1)^l for magnetic type. So a quadrupole of electric type returns with −1 and one of magnetic type with +1.

`passage.py` [NUMERICAL], l = 2, 3, both types: the factor tends to −1 for both helicity components, with an error that decreases like 1/r (0.0137 and 0.0336 at r = 240).

*Does this fix the period (Δ or 2Δ)?* **No.** The wave leaves. The next pass is a new wave created by the interaction, and its sign is not inherited. Sign matters only through the parity of the nonlinearity (4.3).

### 4.2 Helicity and the resonance rules
**What the rules of [T2] and [T3] say in physical terms.** A label in [T3] belongs to a complex plane wave. The conjugate wave has the opposite label and the opposite frequency sign. So physical helicity = label × sign of the frequency. Resonance along the ray (Σd_j = 0) needs both signs of frequency.

| waves | labels | resonant coefficient (`helicity.py`, 60 samples per row; total for the three rows of mixed helicity) |
|---|---|---|
| two, equal physical helicity | different | not zero, median 0.50 |
| two, opposite | equal | 0 (≤ 10⁻¹⁴) |
| **three, equal physical helicity** | **always mixed** | **not zero, median 4.3** |
| three, two equal and one different | mixed | not zero, median 0.1 to 0.3 |
| the same, and all labels equal | equal | 0 (≤ 10⁻¹³) |

So the reading "the cubic term vanishes for three equal helicities" is wrong for physical helicities. Waves of one helicity interact at second and third order. The rule that remains: *at second order, opposite helicities do not shift each other's frequency secularly.*

**Generation of waves.**
- These rules concern the frequency of a light ray, not the creation of new waves. For creation, three-wave resonance requires parallel waves, where the coupling is zero. The first real process has four waves.
- The four-wave amplitudes that are not zero preserve the number of waves of each helicity [CITED]. So at this order, a wave of one helicity continues to produce its own helicity. With five waves this conservation fails.
- **Consequence [heuristic].** One helicity alone, both helicities with equal strength, and each mixture are all compatible with the resonance rules. At strong field these perturbative rules have no force of proof.

### 4.3 Signs, parity, and half periods
> **Proposition 6 [PROVED].** *Let g be an echoing vacuum metric with homothety Φ.*
> *(i) A map Ψ of the spacetime with Ψ² = Φ∘(isometry) that preserves g up to a constant is itself a homothety with factor μ^{1/2}. So "repetition after half a period with a changed sign" exists in vacuum only if the change of sign is produced by a rotation or a reflection.*
> *(ii) Let the isometry group preserve exactly one axis (axisymmetry), and let the metric be twist-free. Then Ψ maps the axis to the axis. Each scalar curvature invariant on the axis is repeated after half a period with the same value, up to exchange of the two halves of the axis. So a prolate half cycle cannot be followed by an oblate copy.*
> *(iii) Let the metric be axisymmetric with twist, and let M be the reflection at a meridian plane. The pattern Ψ = (scaling)∘M is compatible with the equations. In it the twist changes sign after each half period and the twist-free part does not. Then ∫E·B over a full period is zero.*

*Proof.* (i) Ψ\*g = cg gives c² = μ². (ii) Ψ normalizes the isometry group, so it preserves its fixed set. (iii) M is an isometry of flat space that preserves axisymmetry, so the set of metrics with Ψ\*g = μg is preserved by the evolution. E·B is odd under maps that reverse orientation. ∎

- *Signs without axisymmetry.* A wave with azimuthal number m = ±2 changes sign under rotation by π/2. A wave with odd l and electric type changes sign under the antipodal map. So there the scalar pattern has true analogs, as rotated or reflected copies.
- *Reason for the difference from the scalar field.* There φ → −φ is a symmetry since only φ² enters the metric. In vacuum the quadratic term creates the same sign for +h and −h. The coupling of two electric quadrupoles to an electric quadrupole is permitted by angular momentum and parity (even l₁+l₂+l₃). So a sign alternation is broken at second order unless an isometry protects it.
- *Grading in axisymmetry.* even × even → even, odd × odd → even, even × odd → odd. This is also in 2612.21206. A twist-free solution stays twist-free. A purely odd solution does not exist beyond first order.
- *Helicity.* M exchanges the two helicities. So a twist-free solution has exactly equal content of both. In pattern (iii) the helicity contents are exchanged after each half period.

### 4.4 Angular momentum
> **Proposition 7 [PROVED].** *Let J be a functional of the sections S of N, with values in vectors, that is natural and has the dimension of length squared. Then J(ΦS) = μ²R J(S), R the rotation part of Φ. The flux through N between S and ΦS is (1−μ²R)J(S), and the sum over all later periods is J(S). So J → 0 at O automatically, and each value of J(S) is compatible with echoing.*

The number of waves of each helicity (energy divided by frequency) has the same dimension. It also decreases by μ² per period, for each helicity separately. **So the limit condition gives no information on the helicity content.** A condition arises only for a charge that is exactly conserved. In axisymmetry the Komar angular momentum is such a charge. It is zero on each section, since the center is regular. Each axisymmetric mode has m = 0 for both helicities, so this gives no helicity condition either.

### 4.5 The curvature identity per period
[BC] Section 5 left the echoing version open. Let 𝒜^i = ½ε_{ijk}ω_{jk}+iω^i₀ be the complex connection in a Φ-invariant frame that is orthonormal up to scale, F^i = d𝒜^i+½ε_{ijk}𝒜^j∧𝒜^k. In vacuum F^i = Q_{ij}Σ^j with self-dual Σ^j and Q = E+iB. So F^i∧F^i is, up to orientation, 2i tr Q² vol, with
 (4.2) tr Q² = |E|²−|B|²+2iE·B.
On N use a frame adapted to the generator L. Put a = 𝒜³ (rotation of the sections + i·boost) and φ^A = 𝒜^{1,2} (the parts that contain the shear and expansion of both null directions, and the torsion). Let a₁ be the same component for the trivial connection of a global invariant frame. Then da₁ is ± the area form of the sphere of directions.

> **Theorem 8 [PROVED].** *For an echoing vacuum vertex that is C² up to N, and D = one period of P,*
>  (4.3) F^i∧F^i = (da)²+d(φ^A∧D_aφ^A), D_aφ¹ = dφ¹−a∧φ², D_aφ² = dφ²+a∧φ¹,
>  (4.4) **∫_D F^i∧F^i = ∮_{N/Φ}[φ^A∧D_aφ^A+(a−a₁)∧(da+da₁)].**
> *The adapted frame must be homotopic to the radial one.*

*Proof.* (4.3) is direct algebra. The form a alone does not extend to the interior, because the directions of L cover the sphere once. The trivial connection has the same bundle and F = 0. Subtract (4.3) for it. a−a₁ is a global form on N/Φ, and (da)²−(da₁)² = d[(a−a₁)∧(da+da₁)]. The frames are Φ-invariant, so the two ends of D cancel. ∎

*Check (`cs_identity.py`) [NUMERICAL].* Kasner (−1,2,2)/3 and (−2,3,6)/7, boundary |y| = 7/5 in place of N, one e-fold, three different fields of null directions: boundary −6.811283i and −4.825486i, equal to the bulk values to 10⁻⁵ or better.

**What it forces.**
1. *Twist-free:* E·B = 0 at each point. One real equation remains.
2. *Pattern (iii) of 4.3:* the mean of E·B is zero by symmetry, and the real part of (4.4) is satisfied automatically.
3. *Metric smooth on a full punctured neighborhood of O* ([BC] Theorem 4): both means over a complete period, interior plus exterior, are zero. Then ∫|E|² = ∫|B|², so tidal forces of electric and magnetic type are in balance. In particular the magnetic part cannot vanish, also in a twist-free solution.
4. *Fourier modes in log-time.* With Q = ΣQ_n(y)e^{2πinτ/Δ} in an invariant frame, the mean of tr Q² is Σ_n tr(Q_nQ_{−n}). **Only the correlation between opposite frequencies contributes.** If Q has only modes n > 0 (this corresponds to one helicity), the mean is zero with no condition. So the balance law does not exclude one helicity, and it does not exclude equal helicities.
5. *Blueshift.* The mean along generators of the boost part of a is −(1−m̄), that is minus the blueshift rate of [VV] 4.1. In (4.4) it multiplies the area form. So blueshift enters the balance law for |E|²−|B|². The other terms have no sign, so no inequality follows.

---

## 5. Decision

### 5.1 Is there an obstruction?
**No obstruction of the requested form is proved, and the rules do not conflict with each other.**

| rule | forces | conflict |
|---|---|---|
| regular past cone, 2.1 | strong field; all inflow is created inside | none |
| passage through the center, 4.1 | sign −1, helicity kept | none |
| resonance rules, 4.2 | equal physical helicities interact, opposite ones not at second order | none: each helicity can act on itself |
| parity, 4.3 | no sign alternation without an isometry; purely odd solutions excluded | none |
| angular momentum, 4.4 | nothing | none |
| curvature balance, 4.5 | one complex equation per period; E and B balanced if O is the only singular point nearby | none known; not tested on a candidate |

### 5.2 The consistent description
An echoing smooth vacuum vertex must have all of these properties [PROVED unless marked]:
1. field of order one at each scale, nonzero shear on N in each period, mean ½|σ_P|² ≤ 1/4;
2. each pass created by nonlinear interaction inside P. On a flat background, passes older by k periods have weight e^{−2kΔ};
3. if axisymmetric and twist-free: equal helicities, E·B = 0, and two half cycles that are *not* copies of each other;
4. if axisymmetric with twist: either no half-period symmetry, or possibly the pattern Ψ = (scaling)∘M;
5. complete balance ∫|E|² = ∫|B|² if the metric is smooth on both sides of O.

### 5.3 Comparison with numerics
| source | quotation or statement | relation |
|---|---|---|
| 2606.27431 (Baumgarte, Gundlach, Hilditch) | "maxima on the axis … are followed by maxima in the equatorial plane … and vice versa"; the maxima on the axis "generally are larger" | consistent with item 3: two half cycles of different shape |
| the same, abstract | "while we find threshold solutions that are approximately discretely self-similar, the self-similarity is not exact" | no exact echoing solution to test |
| 2303.05530 | quadrupole Δ ≃ 0.5 (other estimates in the paper from 0.21 to 1.06); hexadecapole Δ ≃ 0.1 | by (3.1), up to 66% and 97% of the bound can come from earlier periods. Overlap of passes is important there, unlike Δ = 3.44 |
| 2102.09579 (Ledvinka, Khirnov) | curvature "concentrated into irregularly appearing spikes", with values about 200 times larger than for the scalar field in the same dimensionless quantity | consistent with item 1 |
| 2612.21206 (Pretorius) | "approximate equipartition of plus and cross polarized gravitational wave energy"; twist-free threshold solutions "are unstable to cross-polarized gravitational wave perturbations"; "the self-similar scaling is asymmetric, leading to an ever more prolate core that eventually bifurcates" | equipartition is compatible with one helicity, and also with equal helicities. Asymmetric scaling is not exact echoing, so our rules do not apply after that |

**A test that can use existing simulation data.** In a solution with both polarizations, measure the relative phase of Re Ψ₀ and Im Ψ₀. A stable phase of ±90° means one helicity. A change of sign of Im Ψ₀ between successive half cycles with the same Re Ψ₀ means pattern (iii). The published ratio of maxima does not decide this. The author calls the statements of the paper speculation.

### 5.4 Strongest statement
> *A nonflat echoing vacuum vertex with regular center and regular past cone is never perturbative. The linear propagator on scale-invariant fields is bounded (norm 1/6), has no resonance, and weights earlier passes by e^{−2kΔ}. The mean shear flux on the past cone lies in (0,1/4] for the measures that see shear, and per period the complex balance law (4.4) holds.* [PROVED: Propositions 1 to 3, Theorems 4 and 8]

### 5.5 First unproved line
> **[OPEN]** *In the twist-free axisymmetric class, a nonflat vacuum metric with exact Φ\*g = μ²g, regular center, and regular past cone exists (or does not exist) such that no trapped sphere encloses O.*

This is a fixed-point equation h = 𝒢N(h) at amplitude of order one. Section 3 shows that the linear part is harmless. So existence is decided by the size and shape of the nonlinear part N, and not by interference or symmetry. Two missing inputs:
1. a sign for the boundary form in (4.4) for vertices without trapped spheres. This would turn the balance law into an obstruction;
2. a numerical solution of the periodic boundary value problem in this class, in which existence can be tested directly instead of by fine-tuning.

**Which position does this support? Neither.** The non-existence of smooth vacuum vertices is not supported by a selection rule. A rigid pattern is not forced either. What is supported is a statement on the method: a proof must be nonperturbative and must use absence of trapping, as [VV] found from the Kasner example (homothetic, regular on P∪N, but hidden).

## 6. Points for a second reader
1. Theorem 4 treats Cartesian components with the flat wave operator. The true equation has metric coupling of the same size (2.3), so the numbers in the table of Section 3 are a guide only.
2. Proposition 3 needs uniform bounds on a neighborhood that extends beyond N.
3. Theorem 8: the homotopy condition. Other homotopy classes change the formula by integers times a constant. The check uses a timelike boundary, not a null cone. The formula does not use the causal type.
4. 4.5, item 4: "modes n > 0 correspond to one helicity" is exact only for high frequencies in log-time, since helicity needs a global separation of frequencies.
5. 4.5, item 5: derived by hand from P = (−λ)∂_λ, ∇_PP = −P. Not checked numerically.
6. The four-wave statement in 4.2 is from search extracts and general knowledge.

# New candidate mechanisms for the instability of visible vertices (2026-12-30)

One author (AI), no second reader. Script and log: `mechanisms/check.py`, `mechanisms/check.log`.
Labels: **PROVED** (argument here, not refereed); **CONDITIONAL** (on a named statement); **COMPUTATION**; **FORMAL**; **CITED**; **OPEN**.
[Bk] = SCC_BACKWARD.md, [LD] = LOCAL_DENSITY.md, [VV] = VACUUM_VERTEX.md, [Tw] = TWIST.md, [TO] = THIRD_ORDER.md, [Mod] = MODES.md, [Stab] = STABLE_NAKED.md, [R8] = `../astra/REPORT_8.md`.

**Notation.** O = visible vertex, N = its past cone, H = its future cone (the Cauchy horizon). K = homothety field, future directed away from O on H. A perturbation has weight ν if its size relative to the background is s^ν at distance s from O. So ν > 0 decays toward O, and a growth rate κ is ν = −κ. w = distance to H along a transversal null direction, with w normalized by g(∂_w,∂_λ) = −1, λ = affine parameter of H.

## 0. Results

| no. | candidate | outcome | level |
|---|---|---|---|
| 1 | mass and energy on N and H | refuted. The mass of H is ≥ 0, with no further condition | PROVED (spherical case), exact example |
| 2 | angular momentum charges | refuted. The charge is always 0 or tends to 0 | PROVED (axisymmetric vacuum) |
| 3 | "a vertex needs infinitely many conditions" | refuted as a general principle | CITED example, FORMAL count |
| 4 | visibility gives a condition at each order | refuted: visibility is an open condition. Smoothness of H is not: see 11 | PROVED for homothetic limits |
| 5 | shear-flux identity on cones of nearby points | true identity, no obstruction | PROVED |
| 6 | area of H; time reversal | refuted | PROVED, short |
| 7 | small far-away mass that hides O | refuted | scaling count |
| 8 | ergoregion of K | refuted by Kasner | PROVED |
| 9 | a canonical growing or neutral perturbation built from K | the natural neutral candidate is not a solution | COMPUTATION, exact |
| 10 | "stronger wave, more blueshift" in vacuum | false for the natural amplitude of Kasner solutions | PROVED |
| 11 | **decaying perturbations make H singular** | **survives.** Partial theorems below. It concerns strong censorship with C² (or smooth) extensions only | PROVED for linear waves; CONDITIONAL in vacuum |

**Main point.** The earlier reductions ask for a *growing* mode, because the vertex must disappear. For strong censorship in the C² formulation this is not necessary. The vertex may stay. It is sufficient that H loses C² regularity, and a perturbation that *decays* toward O, slowly enough, can do this. The exact threshold is (2.4).

**What this does not do.** It gives nothing for weak censorship. It gives nothing for strong censorship with Lipschitz extensions ([R8], S2) or with square-integrable connection: there the threshold is still a growth rate. It proves no case of the conjecture in vacuum.

---

## 1. Ten candidates that fail

**1.1 Mass and energy.**
*Idea.* A visible vertex radiates. The mass of sections of N tends to 0, so the energy on H could be forced to be negative or infinite.
*Statement tested.* "The mass of H at infinity is < 0 or = ∞ unless a special relation holds."
*Test.* In spherical symmetry with the null energy condition, m → 0 at O (m ≤ Cs) and m does not decrease along H where r increases. So m_H ≥ 0. A self-similar profile radiates only O(s) between the scale s and O, so the total is finite. In the exact Roberts exterior, 4r² = (1−p²)v²−2uv+u², the log gives m = −p²uv/(8r). So m > 0 before H and m = 0 on H: all the energy is radiated, with no contradiction. For smooth vertices without symmetry, m_H ≥ 0 is the formula of Chruściel–Paetz ([TO] 5.3).
*Verdict: refuted.* m_H ≥ 0 is an inequality without a second side. The stable sigma-model solution satisfies it too.

**1.2 Angular momentum.**
*Idea.* Limit charge ≠ 0 could prevent a regular vertex.
*Test.* In axisymmetric vacuum the Komar integral is closed, and each section S of N bounds a regular ball. So J(S) = 0 for every section and every perturbation [PROVED]. The growing twist mode at Kasner (−1,2,2)/3 can be taken axisymmetric ([VV] 5), and also has J = 0. So the charge does not see the known growth. Without symmetry, every quasi-local charge ∮ζ(Y)dA with |ζ| ≤ C/s, |Y| ≤ Cs is ≤ Cs² → 0. For the ten charges of the linearized constraints on a cone the reason is the same: data that fill a ball satisfy the conditions automatically.
*Verdict: refuted.* A nonzero limit charge is impossible, so its absence costs nothing.

**1.3 Counting.**
*Idea.* Without symmetry, a vertex with a regular past cone needs infinitely many conditions.
*Test.* (i) Count: the profile problem has two functions on S² as cone data and two conditions on S² at the center ([VV] 6.3). The formal index is 0, not −∞. (ii) If a smooth extended interior is an outflow region for K, then derivatives of order k of a perturbation gain the factor e^{−kcT}. So the flow in C^k has only finitely many modes with ν < ν₀, up to an essential part that decays fast [FORMAL in vacuum; the gauge-fixed statement is not written]. A smooth vertex has finite codimension or is stable. (iii) For co-rotational wave maps into S³ the codimension is 0: Biernat–Donninger–Schörkhuber, [1707.09812](https://arxiv.org/abs/1707.09812) (abstract). I found no published stability theorem without symmetry in this search.
*On the numerics.* The splitting in two centers for complex fields is an unstable mode of finite number. It gives no infinite codimension.
*Verdict: refuted as a principle.*

**1.4 Conditions from visibility.**
*Test.* Let Z be homothetic or discretely self-similar with outgoing cones of expansion ≥ c/s between N and H. The region between N and H, modulo the homothety, is compact, H included. So the strict inequality persists for all solutions whose rescalings are C²-near Z there [PROVED]. The sigma-model family confirms it: solutions stay naked for an interval of couplings, 0 < α < 0.0688 ([Stab]).
*Verdict: refuted.* Visibility is open and imposes no equation. **But regularity of H is a separate property, and it does impose equations.** This leads to candidate 11.

**1.5 The identity of [TO] Theorem B on cones of points A_j → O.** Normalize the past cone of A_j at A_j: |𝒟′| = 1 at the vertex, and |𝒟′|(B) = 1−½∫𝒟|σ|².
**Proposition 1 [PROVED].** *Let A_j → O, and let generators γ_j of the past cones converge in C² on compact parts away from O to a generator γ of N with infinite blueshift. Then the flux ½∫𝒟|σ|² on γ_j, from A_j to a fixed section, tends to 1.*
*Proof.* |𝒟′_j| decreases from 1 along γ_j toward the past. If |𝒟′_j|(B) ≥ c for infinitely many j, then for each B′ between A_j and B the quotient |𝒟′_j|(B′)/|𝒟′_j|(B) is ≤ 1/c. In the limit the quotient on γ is ≤ 1/c for all B′ near O. This contradicts infinite blueshift. ∎
So there is an exact limiting value, 1, at each vertex with infinite blueshift.
*Is it violated by a perturbation?* No. If the perturbed solution has a vertex, it has the value 1 again. If it has none, all fluxes are < 1, and this is an open condition. The first-order change of the flux only measures the displacement of O. The hidden vertices (Kasner, K = 1/3 with matter flux) also satisfy the identity. The stable sigma-model solution has zero blueshift on N and does not have the value 1.
*Verdict: a correct necessary condition, no obstruction.*

**1.6 Area and time reversal.** On H, 𝒟 is concave and starts from 0. So the area increases and 𝒟/λ decreases. Both hold for Minkowski light cones and for the stable control, so they exclude nothing. *Time reversal:* the vacuum equations and the topology on data are symmetric. So "generic" for the future implies "generic" for the past. A reversed vertex needs data that are singular on the slice after O, or a chosen extension after O. If the extension is smooth away from O and regular at late times, the reversed data are smooth and form a vertex, which is the original question for another solution. *Verdict: refuted.* Reversal gives no new equation.

**1.7 Far-away mass.**
*Idea.* In the weighted topology with 1/2 < q < 1 of [R8], a shell of fixed mass M at radius R → ∞ is an arbitrarily small smooth perturbation. Could it hide O?
*Test.* The shell meets H at radius about R/2. There 2M/r ~ 4M/R → 0. Dyadic shells of amplitude R_j^{−q} have finite total mass if q > ½, so M/R → 0 always. H passes with a redshift 1+O(M/R).
*Verdict: refuted.* The change is late and does not reach O.

**1.8 Ergoregion of K.**
*Idea.* For a nonflat vacuum vertex, K is spacelike on a part of N ([VV] Corollary 2). A region of this type without absorption causes growth for rotating stars.
*Test.* Take the scalar wave equation on Kasner (−1,2,2)/3, where K is spacelike near N. By the argument of [Tw] Theorem 3, smooth modes on P∪N are polynomials in x with coefficients in t. The weights of the leading coefficients are 0 (constant, log t) and Σβ_j(1−p_j) > 0. Nothing grows [PROVED, same proof].
*Verdict: refuted.* The region alone causes no growth.

**1.9 A canonical perturbation.**
*Idea.* Each homothetic vacuum solution has the tensors g, K, Riem. A tensor built from them that solves the linear equations would be a universal mode. By weights, products of K_a and g with contracted K decay or are gauge. Rm(K,·,K,·) has ν = 0, and Riem·Riem contracted to |Rm|²g has rate 2.
*Test.* h = Rm(K,·,K,·) on Kasner (−1,2,2)/3: trace 0, but the linearized Ricci tensor is not 0 (tt component 8(128x²+2t²(y²+z²)−27t^{8/3})/(729t^{14/3})). Control: h = g gives 0. In four dimensions Riem·Riem ∝ |Rm|²g is a conformal change, with linearized Ricci ≠ 0 since |Rm|² is not constant.
*Verdict: these two are refuted.* I did not search all combinations.

**1.10 Amplitude ordering in vacuum.**
*Idea.* For the scalar field, "visible + larger amplitude gives more blueshift" implies a growing mode (AMPLITUDE.md). A vacuum analog needs a parameter that raises the blueshift everywhere.
*Test.* Polarized solutions with S = k log R are Kasner for all k. S satisfies a linear equation, so S → (1+ε)S is the exact change of amplitude. On almost all generators of N, 1−m = (1−p₃)/(2(1+p₃)). Values: k = 0: 0.100; 0.5: 0.020; 1: 0; 2: 0.0385; 3: 0.100; 5: 0.0385. At k = ½ and at k = 5 a larger amplitude gives *less* blueshift.
*Verdict: refuted for this amplitude.* The reason is that shear is a tensor: contributions with different axes cancel. The scalar case has no such cancellation. A different vacuum family is not excluded, but none is known.

---

## 2. Candidate 11: a decaying perturbation makes H singular

### 2.1 Idea
O sends every perturbation of size s^ν to H. On H at distance 1, the part that comes from scale s has width w ~ s^{1−a₊} and is not smoothed, because blueshift and spreading compensate each other ([Bk] Theorem 3). So the perturbation is smooth before O and has a fractional power of w on H. The fractional power is fixed by ν and by the redshift number a₊ of H.

### 2.2 The exponent
Let the homothety scale the affine parameter λ of H with weight A, and put **a₊ = A−1**. Then w has weight 2−A = 1−a₊. In spherical symmetry 𝒟 ~ λ^{1/A}, and concavity gives a₊ ≥ 0, with a₊ = 0 only without flux on H.

For a wave φ of weight ν, the transversal derivative of rφ is constant along H at leading order. Its weight is 1+ν−(1−a₊) = ν+a₊. So its nonsmooth part is a multiple of |w|^q,
 (2.1) **q = (ν+a₊)/(1−a₊), φ = (smooth) + b·|w|^{1+q}(1+…), 1+q = (1+ν)/(1−a₊).**

*Checks.*
- Self-similar Vaidya, m = μv, H at v/r = x₋, a₊ = μx₋². The indicial exponent of the wave equation equals (1+ν)/(1−a₊): 2.15737865167 for μ = 1/20, ν = 1/3, and 3.4 for μ = 1/18, ν = 7/10 [COMPUTATION, 12 digits].
- Background itself, ν = 0: q = a₊/(1−a₊). This is ε in (35), (42) of Martín-García–Gundlach, [gr-qc/0304070](https://arxiv.org/abs/gr-qc/0304070) (passages read). They find ε = 1.4710·10⁻⁶ at H of the echoing scalar solution, with a coefficient Û_ε of size about 0.25, so **b ≠ 0 there**.
- *With drift* (K = fL+Y on H): on a generator that is fixed by K, q has the additional term −½div Y in the numerator, and a rotation of the frame for tensors. Almost every generator moves with increasing s to an attracting one, with div Y ≤ 0. So the drift makes H smoother there [FORMAL].

### 2.3 Is b ≠ 0?
**Theorem 1 (flat exterior) [PROVED].** *Let φ be a solution of □φ = 0 in {|t| < r}, homogeneous of real degree ν > −1, ν not an integer, with one angular number l, and smooth across N = {t = −r}, r > 0. If φ ≠ 0, then b ≠ 0: φ has the term |r−t|^{1+ν} on H, so it is C² there only if ν > 1.*
*Proof.* The two-dimensional solution space is r^l(r^{−1}∂_r)^l[(c₁(r−t)^{ν+1+l}+c₂(t+r)^{ν+1+l})/r]. The leading singular terms are c₁(r−t)^{ν+1}/r and c₂(t+r)^{ν+1}/r, with nonzero numerical factors. Smooth at N means c₂ = 0. Then c₁ ≠ 0. ∎
For integer ν both terms are polynomials. So the smooth extension of integer-weight waves across H ([Bk] 3.4, item 3) is special to integers.

**Theorem 2 (spherical self-similar exterior) [PROVED].** *Let the exterior region between N and H be spherically symmetric, exactly homothetic, with K spacelike inside, smooth at N, C² at H, and a₊ < 1 on H, with the analogous number κ_N < 1 on N. Consider □φ = Uφ, U real and homogeneous of degree −2, one l. Let φ_ν = r^νF_ν(x) be the solution that is smooth at N.*
*(i) For Re ν = −1, Im ν ≠ 0: φ_ν is not C¹ at H, so b(ν) ≠ 0.*
*(ii) So b is a meromorphic function of ν that is not identically zero, and in Re ν > −1 its zeros form a discrete set.*
*Proof.* (i) J_a = Im(φ̄∇_aφ) is conserved, since U is real. For ν = −1+iτ, J is invariant under the homothety in the sense that the 2-form i_K*J is closed. So its integral over the spheres x = const does not depend on x. N and H are generated by K, but K points to the past on N and to the future on H. For a solution that is C¹ at N this gives the value −cτ∫|φ|²dA at N, and for one that is C¹ at H the value +c′τ∫|φ|²dA at H, with c, c′ > 0. If φ_ν is C¹ at both, then φ_ν = 0 on N. The smooth solution at N with value 0 is 0, because the second exponent is not an integer. Contradiction. In flat space this is the identity d/dx[(1−x²)Im F̄F′ + τx|F|²] = 0, x = t/r. (ii) F_ν depends analytically on ν, except where the second exponent at N or H is an integer. ∎
- U real covers the wave-map perturbation equation and the axial gravitational master equation on a self-similar scalar background.
- (ii) says: b = 0 for a mode is a coincidence of two discrete sets, the spectrum (determined inside N) and the zeros of b (determined between N and H).
- (i) needs no spherical symmetry, but it needs K parallel to the generators. With drift, the term Im φ̄Yφ has no sign. **This is the first place where the proof fails for nonflat vacuum vertices**, since they have drift on N ([VV] Corollary 1).

**Test on a stable visible singularity [COMPUTATION].** Wave maps ℝ^{1+3} → S³, f₀ = 2arctan(r/(−t)), without gravity. Slowest mode: ν = 0.54246635 (published 0.5425). With F = 1 on N: **b = −50.4.** Also b ≠ 0 at 13 sample values of ν in (0.02, 0.98). So at the linear level a generic smooth co-rotational perturbation of this *stable* solution gives a field that is only C^{1, 0.54} at H, with second derivative |w|^{−0.46}, although f₀ itself is analytic across H.

### 2.4 Which class of extension is destroyed
From (2.1), without drift, for a metric perturbation with b ≠ 0:

| extension class | fails if | in terms of ν | growth needed? |
|---|---|---|---|
| C^∞ | 1+q not an integer | any such ν | **no** |
| C² metric (curvature ~ \|w\|^{q−1}) | q < 1 | (2.4) **ν < 1−2a₊** | **no**, if a₊ < ½ |
| Lipschitz metric | q < 0 | ν < −a₊ | yes, rate > a₊ |
| connection in L² | q ≤ −½ | ν ≤ −(1+a₊)/2 | yes, rate ≥ (1+a₊)/2 |

- Agreement with [Bk] Theorem 3: a packet of relative size θ = s^ν at scale s has on H (a₊ = 0) first derivative ~θ and second derivative ~θ/s. The integral ℐ is ~θ²s → 0, but the curvature θ/s → ∞ if ν < 1. [Bk] uses ℐ, so it does not see this.
- Rows 3 and 4 explain why the other reductions need growth, and give the rate. These rows are linear statements: with a growing mode the vertex itself changes.
- *No extension at a point of H:* if the curvature component along a timelike geodesic across H, in a parallel frame, is unbounded, no C² extension contains the end of the geodesic. If b ≠ 0 on a dense set of generators, no point of H has a C² extension, because a neighborhood would contain such an end [PROVED, standard].

### 2.5 From one mode to generic data
**Theorem 3 [CONDITIONAL on (X)].** *Let 𝒪 be an open set of smooth data, or a relatively open set in a Baire submanifold, whose developments have a vertex with cone H.*
**(X)** *There is a transversal curvature component α on a family of generators, labeled in a continuous way, such that α|w|^{1−q} → L(d) as w → 0, with one q ∈ (0,1), and L is continuous on 𝒪 and vanishes on no nonempty open subset.*
*Then data with a C² extension at that generator are nowhere dense in 𝒪. The vertex need not disappear.*
*Proof.* Such an extension forces L(d) = 0. {L = 0} is closed, and it has empty interior. ∎
How (X) arises: if the solution near O is Z+c₁(d)h₁+(faster decay), where h₁ has weight ν < 1−2a₊ and b(h₁) ≠ 0, then L = const·c₁(d)b(h₁). c₁ is the coordinate on the slowest mode, and it is continuous and open for the flow near a hyperbolic profile. If the profile Z itself has b(Z) ≠ 0, then L ≠ 0 on all of 𝒪.

### 2.6 Controls
| control | behavior of the mechanism | consistent? |
|---|---|---|
| Kasner, K = 1/3 (hidden) | no H exists, because trapped spheres occur first. Not applicable | yes: visibility is used |
| Einstein–sigma model, stable naked solution | The *field* is not C² on H, by 2.3 at zero coupling. The *metric* sees the field through squares of first derivatives, which stay continuous. Gravitational perturbations have ν near 2 at small coupling ([Tw] 6), so ν > 1−2a₊. So the metric can stay C² | yes: the mechanism does not give C² censorship for the metric there. It uses that in vacuum the metric is the field |
| regular point of any solution | ν is an integer ≥ 2 for the curvature part. Exponents are integers, H is smooth | yes |
| Vaidya with flat center | ν ≥ 2, so q ≥ 2. Nolan, [gr-qc/0608040](https://arxiv.org/abs/gr-qc/0608040) (abstract): odd perturbations and all perturbed Weyl scalars stay finite at H | yes |
| rough self-similar solutions | not smooth data | not used |

**A gravitational example with visible O.** The echoing scalar solution on the threshold has axial gravitational modes with rate −0.6732 for l = 2 ([Mod], numerical), so ν = 0.673. a₊ is about 10⁻⁶. So q = 0.673 < 1. By (2.1), data on the threshold surface with a generic axial perturbation should have Weyl curvature ~|w|^{−0.33} on H, although the background has continuous curvature [HEURISTIC: b was not computed for this mode; the exterior is flat to order 10⁻⁶ only at H, and echoing instead of homothetic]. The slowest polar mode has a rate near −0.017, which gives nearly |w|^{−1}.

---

## 3. What this means for the reductions

1. **SCC, C² formulation, vertex type (V) of [Bk] 3.3.** [Bk] 4.3 and 4.4 say that small perturbations must remove the vertex. This is right for the classes used there. For C² extensions it is not necessary. The needed statement is weaker:
> **(S_C²) First unproved line [OPEN].** *Let Z be a smooth visible homothetic or discretely self-similar vacuum vertex with a₊ < ½ on H. Then b(Z) ≠ 0, or there is a smooth perturbation of weight ν < 1−2a₊ with b ≠ 0.*

 It also needs the expansion in (X) for vacuum, and vertices without a self-similar limit are not covered.
2. *What must be true.* A hypothetical stable counterexample must have a C² horizon for *every* datum in an open set. So Z has b(Z) = 0 on all generators, and every mode with ν < 1−2a₊ has b = 0. b is a tensor function on S², while the profile problem has formal index 0. So b(Z) = 0 is formally infinitely many conditions on a profile without free functions [FORMAL]. *Caution:* counts of this type fail in flat space, where all integer weights have b = 0. So this is evidence, not a proof.
3. *If a₊ ≥ ½ on H*, or strong drift on H, H can be C² with no condition. For smoother classes C^k the bound becomes q < k−1, that is ν < (k−1)−k·a₊.
4. **C^∞ formulation.** One mode with noninteger 1+q and b ≠ 0 is sufficient.
5. **Lipschitz (S2 of [R8]), L² connection, and weak censorship:** unchanged. b does not enter. Growth above the rates in 2.4 is still needed for the first two, and the vertex must be moved or hidden for the last one.

**Is the C² formulation the conjecture?** It is one of the standard formulations, and it is weaker than the one with L² connection that Christodoulou proposed. A C² result would leave open extensions as weak solutions across H. So this is a partial goal, not the full conjecture.

**Smallest useful next problems.**
- 3.1 Compute b for the axial l = 2 mode of the echoing scalar solution, on the published exterior. This would be the first *gravitational* case: visible vertex, vacuum-type perturbation, no growth.
- 3.2 Extend Theorem 2 (i) to exteriors with drift, or find a vacuum example with b = 0.
- 3.3 Prove (X) for co-rotational wave maps. Published stability reaches "almost up to the Cauchy horizon" (1707.09812). The missing part is the expansion at H.

## 4. Prior work (short search)
- Four web searches, Zenodo (2), three code searches in the repository [Rep] of [Bk] (no hit; weak evidence), abstracts of gr-qc/0608040 and 1707.09812, passages of gr-qc/0304070. Hexagon and Physics Commons were not searched.
- **Known:** the power |w|^ε at H of the echoing solution (gr-qc/0304070). They also state that the curvature there is "finite and continuous but not differentiable". A Zenodo record of 14 November 2026 (24226610, description read) proves that the exterior of this solution reaches H without trapped spheres, and claims no regularity at H.
- A review, [2501.13180](https://arxiv.org/abs/2501.13180), treats a C² version of strong censorship for rough spherical data, according to a search summary; not opened. Duffy–Nolan, [1108.1103](https://arxiv.org/abs/1108.1103), report a divergent average of perturbations at H for dust, according to a search summary; not opened.
- **Not found:** the general exponent (1+ν)/(1−a₊) for perturbations, Theorem 2, and the use of decaying modes for C² censorship. **No claim of novelty.**

## 5. Points for a second reader
1. Theorem 2 (i): the signs at N and H, and the case where U is not smooth at H.
2. (2.1) for the metric in vacuum is taken from the wave equation. The Bianchi equation for the transversal component, ∇_Lα̲+½trχ α̲ = (lower terms), has the same leading part, but I did not write the tensor version with drift.
3. 1.3 (ii) and item 2 of Section 3 are formal.
4. The value b = −50.4 is for the normalization F = 1 on N. Only b ≠ 0 matters.
5. The sigma-model row uses gravitational rates near −2, which are cited and valid at small coupling only.

**Plain meaning.** We tested eleven new ideas. Ten fail, each by an exact example or a short argument. One survives. A visible singularity sends out a light cone. We asked whether spacetime can be continued smoothly across it. Even if the singularity is stable, small disturbances that die out near it still leave a sharp trace on this cone. The trace makes the curvature infinite there if the disturbance dies out slowly enough. So the smooth continuation fails, although the singularity remains.

**Implication:** for strong censorship in the C² sense, a growing mode is not necessary at a vertex. A slowly decaying mode is enough. For weak censorship and for rougher extensions the missing statement is the same as before. **Verdict: good, but limited:** a weaker target for one formulation; neutral for the full conjectures.

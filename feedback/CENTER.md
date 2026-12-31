# Vacuum self-similar solutions with a regular central worldline (2026-12-30)

One author (AI), no second reader. Scripts and logs: `center/balance.py`, `center/count.py`, `center/kasner_mass.py`.
Labels: **PROVED** (argument here, not refereed); **PROVED, OUTLINE** (standard steps not written); **SYMBOLIC**; **NUMERICAL**; **CITED**; **CONJECTURE**; **OPEN**; **REFUTED**.
[VV] = VACUUM_VERTEX.md, [BC] = BOTH_CONES.md, [Mod] = MODULI.md, [SN] = STABLE_NAKED.md, [A44] = `../astra/ROUND4_VACUUM.md`, [Red] = FULL_WCC_REDUCTION.md.
Notation: O = singular vertex, P = past of O, N = past cone, Φ\*g = μ²g (0 < μ < 1) the homothety toward O (echoing case) or its one-parameter group with generator K. Time t < 0 on P unless stated, t = 0 at O.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **The strong claim is false.** "Regular central worldline and exact self-similarity imply flat" fails for Kasner (−1,2,2)/3. The worldline x = 0 is a timelike geodesic orbit of the homothety, and the metric is analytic near it. So Kasner has a regular center in every sense that vacuum without symmetry permits | REFUTED (Section 1) |
| 0.2 | A regular central worldline is almost no hypothesis in vacuum. In the echoing case P always contains an invariant one, if some point p of P has Φⁿ(p) in its future | PROVED (1.2) |
| 0.3 | At the center alone there is no obstruction: two free constants for each spherical harmonic (L,m), L ≥ 2 | linear: SYMBOLIC to order 3; nonlinear formal series: PROVED, OUTLINE (Section 2) |
| 0.4 | **The physical picture is a theorem for the linear equations.** A linear gravitational wave with finite curvature energy up to N cannot repeat itself at smaller scales, with any period and any rotation, and with any growth rate Re ν < ½ | PROVED (Theorem 1) |
| 0.5 | **Nonlinear balance: gain = 1 + loss.** For a nonflat self-similar or echoing solution, the contraction of space must supply curvature energy at a rate of exactly 1 plus the loss through N, per unit of log scale | PROVED (Theorem 2) |
| 0.6 | So the scale-invariant strain must be at least 1 somewhere in every period, in every invariant foliation. This is the vacuum form of a positive threshold | PROVED (Corollary 1). [A44] has a version for interior slabs |
| 0.7 | No quantity defined on P∪N alone, monotone along the evolution, can be strictly monotone on all nonflat solutions with regular center and past cone | PROVED (Proposition 4) |
| 0.8 | The Hawking mass gives no contradiction. On N in Kasner, 2m/R = 0.653502 on the cut t = const | NUMERICAL; Section 4 |
| 0.9 | **Every smooth vacuum extension of the Kasner interior is hidden**, for arbitrary smooth data outside N | PROVED, OUTLINE (Proposition 5) |
| 0.10 | The weak claim, with a *visible* vertex | **OPEN**, no obstruction found. First unproved line in Section 7 |

**Plain meaning.** The picture "waves pass through the center and leave" is correct for weak waves, and we proved it. For strong gravity it is not sufficient. The loss is real, but the collapse of space amplifies the waves, and this can pay for the loss. Kasner shows an exact case: amplification 3, loss 2, net 1. That collapse is hidden, and it stays hidden for every smooth change outside its past cone.

**Implication:** a proof cannot use the center and the past cone only. It must use visibility. **Verdict: bad for the strong claim, good for the understanding of the weak claim, neutral for the conjecture.**

---

## 1. Does Kasner have a regular center?

**1.1 Yes [PROVED].** Here t > 0 and collapse is t → 0. g = −dt²+Σt^{2p_i}dx_i², K = t∂_t+Σ(1−p_i)x_i∂_i.
- On x = 0: K = t∂_t. So this line is a timelike geodesic, an orbit of K, and it ends at O.
- F = ½dK♭ vanishes on it: the orbit has no acceleration and no rotation relative to K.
- The tidal matrix on it is E_ij = diag p_i(1−p_i)/t², the magnetic part is 0.
- The metric is analytic near it, and the past cones of its points are regular light cones.
- In spherical symmetry "regular center" means that the fixed line of the rotations is a smooth curve. Without symmetry a center is only a timelike curve in a region where the metric is smooth. Kasner satisfies this. The homogeneity of the slices is not an exclusion.

**1.2 Lemma [PROVED].** *(i) Echoing case: if p ≪ Φⁿ(p) for some p in P and n ≥ 1, there is a smooth Φⁿ-invariant timelike curve in P that ends at O. (ii) Homothetic case: let Y = 0 at a point of N/K, where K = fL+Y. Such a point exists. If a < 2 there, where ∇_KK = aK on this generator, then K is timelike at the points of P near it.*
*Proof.* (i) Join p to Φⁿ(p) by a smooth timelike curve whose end directions match under Φⁿ. This is possible because the timelike cone is convex: change the curve near its ends. Then iterate. (ii) N/K is a sphere, so the field Y has a zero. With K pointing away from O, ∇_aK_b+∇_bK_a = 2g_ab gives ½∇_a(K²) = 2K_a−(∇_KK)_a = (2−a)K_a. K is null and past directed. So K² < 0 on the side of P. ∎
- In Kasner a = 1+p: 2/3 at the poles of (−1,2,2)/3 and 5/3 on the equator.
- So the words "with a regular center" exclude only solutions with a singularity inside P.

---

## 2. Expansion at the center

**2.1 Setting.** Let the center be an orbit of K on which F = 0. Bondi coordinates (u = proper time, r, ϑ) at this worldline give the metric from the tidal data: E_ij(u), B_ij(u), and their higher multipoles, by the standard expansion. Homothety fixes each one: the L-pole moment has the form const·(−u)^{−L}. So a homothetic solution is given by constants. I use Cartesian coordinates with K = x^a∂_a. Then the metric coefficients are functions of y = x/t alone.

**2.2 Linear count [SYMBOLIC].** Curvature fields (E,B) of degree −2, regular at y = 0, as polynomials in y up to degree n, with div E = div B = 0, ∂_tE = curl B, ∂_tB = −curl E. The script computes the exact rank:

| n | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| dimension | 10 | 24 | 42 | 64 |
| Σ_{L=2}^{n+2} 2(2L+1) | 10 | 24 | 42 | 64 |

So there are one electric and one magnetic constant for each (L,m).

**2.3 Nonlinear series [PROVED, OUTLINE].** *Every choice of these constants extends to a formal homothetic vacuum solution.* In harmonic gauge the equation of order n+2 is Δ_y g^{(n+2)} = (lower orders). It is always solvable, with harmonic polynomials as free data. There are 10 components, minus 4 gauge conditions, minus 4 residual gauge fields: 2 for each (L,m). K is timelike at the center, so the system is elliptic there. For small constants the series should converge on |y| ≤ ρ < 1, by the usual analytic elliptic theory (not written). *Not checked:* the solvability of the gauge conditions at each nonlinear order, by a program.

**2.4 At the past cone.** For each L the regular solution at first order is F_L = (1−x²)Q_L′(x), x = t/r. At N it contains the term ½L(L+1)·y log y times its value on N ([Mod] 1.2, checked there for L ≤ 5). This coefficient is not 0 for any L ≥ 1. So:
- A formal power series in an amplitude ε, regular at the center and smooth at N, is zero at first order, and then at every order, modulo gauge. This agrees with [BC] 2.3: no nonflat solution near flat space.
- *Nonperturbatively:* the condition at N is "two functions of angles = 0" for "two functions of angles". The index is 0. Solutions far from flat space exist: Kasner.

**Decision for task 1:** nonflat homothetic solutions regular at the center and at N exist. They are not near flat space.

---

## 3. Balance identities

### 3.1 Linear waves
> **Theorem 1 [PROVED].** *Let W be a solution of the linearized vacuum equations for the Weyl tensor on P in Minkowski space, with finite energy E(t) = ∫_{B_{|t|}}(|E|²+|B|²)dx for t < 0. Suppose Φ\*W = μ^{2+ν}W (up to a rotation), where Φ is the scaling by μ, for one μ < 1 and real ν < ½. Then W = 0.*

*Proof.* ν = 0 is the rate of an exactly repeating metric. The components in a fixed orthonormal frame scale by μ^{ν−2}, and the volume by μ³. So E(μt) = μ^{2ν−1}E(t). The current Q(·,∂_t,∂_t,∂_t) is conserved and its flux out through N is ≥ 0. So E does not increase toward O. Since μ^{2ν−1} > 1, E = 0. ∎
- Complex rates Re ν < ½ and all periods are included. This gives [Mod] Theorem 1 (ii) again, by a shorter argument.
- *Scope:* finite energy up to N. The solutions of 2.4 have infinite energy because of the logarithm.
- **This is the owner's picture as a theorem:** the energy of a repeating wave would have to grow by the factor 1/μ in each pass, and in each pass some of it leaves.

### 3.2 The exact nonlinear identity
**Hypotheses (R).** g is vacuum and C³ on P∪N, homothetic or echoing toward O. t is a smooth time function on P∪N with t∘Φ = μt. The slices Ω_t are compact spacelike balls with boundary on N. n = lapse, T = future unit normal, k = −∇T (positive for contraction), a = ∇_h log n, e = |E|²+|B|², Q = Bel–Robinson tensor in the frame of T, components as in [A44] 44.2.

> **Theorem 2 [PROVED].** *Put 𝓔(t) = ∫_{Ω_t}e, 𝓖(t) = 3∫_{Ω_t}n(k_ijQ_ij00+a_iQ_i000), and let 𝓛(t) ≥ 0 be the outward flux of J = −Q(·,T,T,T) through N per unit of t. If g is not flat then, over each period,*
>  (3.1) **∫(𝓖/𝓔)dt = log(1/μ) + ∫(𝓛/𝓔)dt.**
> *In the homothetic case |t|𝓖/𝓔 = 1+|t|𝓛/𝓔 for each t.*

*Proof.* The divergence theorem on P∪N between two slices gives d𝓔/dt = 𝓖−𝓛. The center gives no term. J is future causal and the conormal of N is null, so 𝓛 ≥ 0. e scales like (length)⁻⁴ and the volume like (length)³, so 𝓔(μt) = 𝓔(t)/μ. If 𝓔 vanishes at one t, then Ω_t is flat initial data, P is flat there and, by Φ, everywhere. So 𝓔 > 0. Divide by 𝓔 and integrate. ∎

> **Corollary 1 [PROVED].** *Let b = sup_{Ω_t}n(tr k+√6|k_tf|+3|a|). If g is not flat then ∫b dt ≥ log(1/μ) over each period. In the homothetic case |t|b ≥ 1.*

*Proof.* 𝓖 ≤ b𝓔 is the algebraic estimate of [A44] 44.2. ∎
- For maximal slices (tr k = 0) the shear and the lapse gradient alone must reach the value 1.
- *Check [SYMBOLIC]:* for every Kasner metric |t|𝓖/𝓔 = 3, |t|𝓛/𝓔 = 2, and |t|b = 3 for (−1,2,2)/3 and for all other triples: tr k = 1/t and √6|k_tf| = 2/t. So the algebraic estimate is sharp there.

### 3.3 What [A44] 44.4 proves, and what is missing
- *It proves:* a compact vacuum slab between two spacelike cuts related by the flow of a homothety X is flat, if X is timelike inside and tangent to the null generators of the side. It does not use a center separately; a regular interior is part of "compact slab". So it does cover the full interior with a regular center, in this case.
- *Missing:* the case where K is spacelike near N. Then J_K = −Q(·,K,K,K) is still divergence-free, but the identity is
 (3.2) 2∫_{Σ∩P}i_{J_K}vol = ±∮_{N section}i_K i_{J_K}vol.
 The right side is the flux of Q(L,K,K,K), K = fL+Y:
 f³Q(L,L,L,L)+3f²Q(L,L,L,Y)+3fQ(L,L,Y,Y)+Q(L,Y,Y,Y).
 The first term is ≥ 0. The other terms contain the drift Y and have no sign as a sum. The left integrand has no sign where K is spacelike. **The drift Y is the exact boundary term that prevents the conclusion.** In Kasner Y ≠ 0.
- Y = 0 on N implies flat ([VV] Corollary 2). With 3.2 the statement is: either no drift and flat, or drift, shear on N, and strain at least 1.
- *Virial (Derrick) identities at the level of the metric:* on an invariant maximal slice the Hamiltonian constraint and the momentum constraint give, up to the sign convention of k, ∫αR_ijk_ij = ½∫|k|²+boundary term [FORMAL], where K = αT+β. No sign follows for the left side. I found no metric-level identity that is better than (3.1).

---

## 4. Hawking mass on the past cone

**4.1 Scaling.** m(R) = R⁵·Q(T,T,T,T)/90 for small cuts of light cones in vacuum (Horowitz–Schmidt 1982; statement and factor 1/90 seen in a search extract of gr-qc/0003035, not in the original). Near a homothetic center Q ~ |t|⁻⁴. So m/R ~ (R/|t|)⁴ for R ≪ |t|, and m = cR on cuts of N. *There is no contradiction with R⁵: the two regimes R ≪ |t| and R ~ |t| are different.*

**4.2 What is rigorous.**
1. Let q be a point of the center and N_q its past cone, a regular cone. The Hawking mass does not decrease outward along a uniformly expanding family of cuts with spacelike mean curvature vector (Christodoulou–Klainerman, Bray–Jauregui–Mars, Sauter; CITED from memory, conditions on the foliation not checked). It starts at 0. **So m ≥ 0 on these cuts, as long as the family exists.** If m = 0 at one cut, the shear vanishes inside, and the region is flat by the light-cone theorem.
2. For q → O the limit is c ≥ 0. The sign agrees with nonflat solutions. If c is the limit on monotone families, the mass flux per unit of log R has mean c. This is an identity between c and the shear flux, not a contradiction.
3. *Limit of the tool:* cuts that are invariant under K are in general not uniformly expanding, because the drift changes the ratio of areas. So "m = cR, monotone" holds for two different families of cuts.

**4.3 Kasner (−1,2,2)/3 [NUMERICAL, double precision; converged to 8 digits on three grids].**

| cut | 2m/R |
|---|---|
| N, t = const | 0.653502 (area radius 2.326442·t) |
| past cone of q = (1,0), cuts t = 1.5; 3; 10; 10²; 10³; 10⁴; 10⁶ | 0.00015; 0.0062; 0.064; 0.282; 0.459; 0.558; 0.632, toward 0.6535 |
| affine cuts R = 0.05; 0.1; 0.2 | 90m/(R⁵Q) = 0.82; 0.69; 0.49, consistent with the limit 1 |

- The mass is positive and 2m/R < 1. The cuts t = const of N are not trapped: the outgoing expansion is −4/3 at the poles and +2.33 on the equator. So N does not show that the vertex is hidden.

---

## 5. Echoing case

**5.1 What survives averaging.**

| tool | echoing case |
|---|---|
| (3.1) and Corollary 1 | yes, integrated over one period |
| Theorem 1 | yes |
| (3.2), K-flux | no, there is no K |
| shear-free N implies flat | yes ([VV] Corollary 1) |
| m = cR | m/R is periodic on invariant families of cuts |

**5.2 Is there a quantity that must decrease in each pass?**
> **Proposition 4 [PROVED].** *Let 𝓜 be a functional of the metric on P∪N, or on any invariant part of it, that is invariant under isometries and constant rescaling of the metric. Let it be monotone toward O on all smooth vacuum solutions with regular central worldline and regular past cone. Then "𝓜 constant in the evolution implies flat" is false.*

*Proof.* On Kasner the rescaled metric at each scale is isometric to the first one. So 𝓜 is constant, and Kasner is not flat. ∎
- This excludes, in this class: the scale-normalized Bel–Robinson energy, mass aspects at the center, the Hawking ratio 2m/R on N, and entropies of the rescaled metric. Each can be monotone only with Kasner among its equality cases.
- A useful functional must take data outside N, or it must be restricted by the absence of trapped surfaces.

**5.3 Comparison with the Choptuik solution.** The control demands one step that uses vacuum.
- *Theorem 1 does not separate the models.* A test scalar field consists of waves only, and it also leaves the center. For φ of rate 0 the energy ∫|∂²φ|² has the same weight −1. So smooth linear repeating scalar waves do not exist either. The statement "matter has something that can sit at the center" is not correct for the scalar field. The Choptuik solution is nonlinear: gravity supplies the gain.
- *(3.1) changes with matter.* ∇^aW_abcd is then a matter current. The balance is
 strain gain + work of the matter current = 1 + loss.
 **The step that uses vacuum is div Q = 0.** Without it Corollary 1 fails, because the matter term can pay the cost.
- *Conclusion.* In vacuum all gain must come from strain. The strain is part of the same gravitational field, and the identity does not bound it. So vacuum has a stricter balance, but not a contradiction.

---

## 6. The sigma-model lesson

**6.1 The vacuum form of the threshold.** In [SN] no nontrivial solution exists for self-interaction λ ≤ 1/(8+2α). The vacuum equations have no such parameter: g ↦ c²g changes nothing. The available size is the scale-invariant strain. Corollary 1 is the analog, with explicit constant 1: *below strain 1 in one invariant foliation, only the flat solution exists.*

**6.2 The Hardy constant ¼.** The proof in [SN] compares the potential with ¼/s². In vacuum the same constant appears in the geodesic deviation at the center. Assume that the center is a geodesic orbit of K with F = 0. Then t²E_ij is constant with eigenvalues E⁰ in a parallel frame, and J″ = −(E⁰/t²)J. The solutions oscillate, with conjugate points accumulating at O, if and only if E⁰ > ¼.
- *Candidate principle:* "nonflat needs an eigenvalue above ¼." **REFUTED.** For every Kasner metric E⁰ = p(1−p), and ¼−p(1−p) = (½−p)² ≥ 0. For (−1,2,2)/3 the largest value is 2/9.
- So self-similar concentration in vacuum does not need oscillation at the center. It is a contraction with real exponents.

**6.3 Why the method of [SN] fails.** That proof needs (a) a fixed value of the field on N, (b) an interaction with a sign, and (c) zero blueshift on N. In vacuum (a) the value on N is a free function, (b) |E|²−|B|² has no sign ([BC] 3.1), and (c) blueshift is positive when shear is present ([VV] 4.1). The statement "regular at center and past cone implies flat" is false, so no version of the method can prove it.

---

## 7. Visibility

> **Proposition 5 [PROVED, OUTLINE].** *Let g be a smooth vacuum metric on a neighborhood of the closed past set P∪N of a point O, near O, and let g on P∪N be Kasner (−1,2,2)/3. The metric outside N is an arbitrary smooth extension. Then trapped spheres enclose O at arbitrarily small scales. If in addition the development is asymptotically flat, O is not visible from a regular part of null infinity.*

*Proof.* Use t > 0, collapse at t → 0.
1. On the slice t = 1 the data agree with Kasner on the closed ball Ω₁ = P∩{t = 1}. By smoothness the difference at distance d outside is O(d^M) for every M, with all derivatives.
2. Let U(s) = {|x|_{g_s} ≤ 7s} at time s. By [VV] 3.2 its past at t = 1 is contained in the set of points at distance ≤ Cs^{1/3} from Ω₁. So the data in this past differ from Kasner by O(s^{M/3}).
3. On Kasner between t = 1 and t = s, energy estimates in harmonic gauge lose at most a factor s^{−A}, with A fixed. For M large the bootstrap closes on this domain of dependence. So the rescaled metric on U(s) tends to Kasner in C². (Standard; not written in detail.)
4. The sphere |x|_{g_s} = R is trapped for R > 6s ([VV] Proposition 3). So it lies in U(s). [Red] Proposition 3.2 gives the last statement. ∎

- *Meaning.* For smooth solutions the inside of the past cone decides what happens just outside. [VV] 3.3 assumed convergence outside N. Here it is derived.
- *This uses smoothness.* For data with limited regularity across N the exponent M is bounded and step 3 can fail. The rough naked solutions of Rodnianski and Shlapentokh-Rothman are not contradicted.
- The same argument applies to any self-similar smooth interior for which small perturbations outside N shrink in rescaled coordinates (κ_N < 1): the exterior converges to the smooth self-similar exterior on compact sets.

**First unproved line [OPEN].**
> *Let g satisfy (R), smooth, nonflat, with a regular central worldline. Then the self-similar extension across N contains a trapped sphere that encloses O.*

What a proof needs:
1. a use of the region outside N (Proposition 4);
2. a link between strain and trapping. Corollary 1 gives strain at least 1 in the mean over the curvature energy. A trapped sphere of radius R needs tr k−k(ν,ν) > 2/R on the whole sphere. Shear or lapse gradient can give the first without the second. **This is the exact gap;**
3. the vacuum equations: with matter the statement is false ([BC] Section 4, sigma model).

## 8. Outcome

| class | regular center and past cone | also visible |
|---|---|---|
| linear waves, finite energy | impossible (Theorem 1) | impossible |
| near flat space | impossible ([BC] 2.3) | impossible |
| no shear on N, or K without drift on N | flat ([VV]) | flat |
| strain below 1 in one invariant foliation | flat (Corollary 1) | flat |
| exactly self-similar | **exists** (Kasner) | no example, not excluded |
| echoing | **exists** (Kasner, every μ) | no example, not excluded |
| general | exists (Kasner; also points of the Schwarzschild singularity, where the rescaled limit is Kasner, [VV] 4.3) | not excluded |

**Supported outcome:** no obstruction from the center. The claim "no smooth vacuum vertex with regular center exists" is false. The claim with visibility is open.

**Strongest theorem:** Theorem 2 with Corollary 1. *A nonflat self-similar or echoing vacuum solution with regular center and regular past cone satisfies gain = 1 + loss exactly, so its scale-invariant strain is at least 1 in the mean over each period, in every invariant foliation.*

**Smallest useful next problem.** Decide the first unproved line for axisymmetric solutions with K-invariant maximal slices: does ∫n(√6|k|+3|a|) at least 1 force an apparent horizon outside N?

## 9. Prior work
Searched 30 December 2026: six web queries (one aimed at Hexagon and Physics Commons, nothing found; these were not searched directly), three arXiv API queries (no hits, weak evidence), Zenodo (2, unrelated), GitHub repositories (2, none), and one code search in github.com/SRestia/strong-cosmic-censorship for "Bel-Robinson" (0 hits; the index can be incomplete). Not read again in full.

| source | relation |
|---|---|
| Horowitz–Schmidt 1982 ([ADS](https://ui.adsabs.harvard.edu/abs/1982RSPSA.381..215H/abstract)); [gr-qc/0003035](https://arxiv.org/abs/gr-qc/0003035) | small cuts: Bel–Robinson, R⁵/90 (seen in abstract and search extract) |
| Eardley–Isenberg–Marsden–Moncrief 1986 ([doi](https://doi.org/10.1007/bf01210929)) | nonexistence with homothety under compactness or asymptotic conditions; no vertex |
| McIntosh 1976 ([link](https://link.springer.com/article/10.1007/BF00763435)) | K is not null and not hypersurface orthogonal unless flat |
| [1003.3306](https://arxiv.org/abs/1003.3306) | 4+1 vacuum, Bianchi IX symmetry: no continuously self-similar solutions (abstract) |
| [A44] | energy method and the constants of Corollary 1. The additions here are the exact loss term, the use of all of P∪N, and the check on Kasner |

Not found: (3.1), Theorem 1 in this form, Proposition 5. All use standard tools. **No claim of novelty.**

## 10. Points for a second reader
1. Theorem 2: existence of an invariant time function with compact slices up to N is a hypothesis.
2. Proposition 5, step 3: the bootstrap on a domain that shrinks with s, near the poles, where the cut of N has zero curvature.
3. 2.3: gauge conditions at nonlinear orders.
4. 4.2: exact hypotheses of the monotonicity theorems for cuts of null cones.
5. 3.3, last item: signs and the boundary term.

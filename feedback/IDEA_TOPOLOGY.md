# A topological strategy for cosmic censorship: count threshold solutions by codimension

Evidence labels: **[proved]** = proof given here, under the hypotheses stated; **[computation]** = numerical, done for this report; **[cited]** = literature, read in abstract or excerpt unless noted; **[given]** = supplied with the task; **[conjecture]**. "Generic" means: the exceptional set is meagre. Prior-work status: I did not search for novelty of the statements below, only for facts.

## 0. Summary

1. Homology cannot forbid a stable naked solution. A pair (one stable solution, one solution with one growing mode) can always be added without changing any Morse or Conley relation. **[proved, Section 2.4]**
2. The two-basin structure still gives strong information. It forces *other* threshold solutions:
   - If all threshold solutions are echoing, and the basins and the data space have trivial homology, then an echoing solution with N growing modes must exist for **every odd N = 1, 3, 5, ...**. No even N is forced. This is the observed scalar-field pattern. **[proved under hypotheses, Theorem 2]**
   - If there is only one connected codimension-one piece of the threshold set, there is no third open basin, so there is no stable naked solution. **[proved under hypotheses, Theorem 1]**
   - In vacuum, rotation symmetry alone forbids a universal threshold solution that attracts every threshold datum. **[proved under hypotheses, Theorem 4]** This agrees with the numerics.
3. The hypothesis "the wave-map model has a stable naked solution because the target sphere has nontrivial topology" is **refuted**. The correct cause is local: the target has an equator (it is not geodesically convex). The same solution exists for a target diffeomorphic to R^3. **[proved, Section 3]**
4. The scaling flow is not gradient in the strict sense, because echoing solutions are periodic orbits. Vacuum does have monotone scale-invariant volumes without symmetry, but they are infinite on the relevant slices, and the flux through the past cone has no useful sign. **[proved / cited, Section 4]**
5. Most promising statement: censorship follows if every codimension-one piece of the threshold set has both sides in D ∪ B (Theorem 1). The attempt fails at the line "every bad datum on the boundary of the bad open set has a scale-invariant limit". Section 7.

Limit of the method: the index does not detect whether a singularity is visible. In the gravitating sigma model the n = 0 solution changes from naked to covered by a horizon at coupling α₀ ≈ 0.0688, and its number of growing modes stays 0 (Bizoń–Wasserman, gr-qc/0006034 **[cited, text read]**). Any proof needs a separate geometric input on the two sides of each threshold.

## 1. Setting

X is the space of data modulo gauge: a connected Banach manifold (remove data with Killing fields, or use a slice). D and B are the given disjoint open sets. K = X \ (D ∪ B) is closed. Because D ∪ B is open, "D ∪ B is dense" is equivalent to "K is closed with empty interior". That implies weak censorship for generic data. It is stronger than needed, because K can also contain good data (for example, data at the threshold between merger and escape of two black holes).

For a scale-invariant solution p, N(p) is the number of growing modes after removal of the modes from translations of the singular point in time (exponent 1) and space (exponent 1, three of them), boosts, and rotations (exponent 0). An exactly self-similar solution is a fixed point of the scaling flow. An echoing solution is a periodic orbit. This difference is decisive below: a circle has Euler characteristic 0 and a point has Euler characteristic 1.

**Stratification hypothesis (S).** K = W_1 ⊔ W_2 ⊔ ... ⊔ R. Here X_n = D ∪ B ∪ W_1 ∪ ... ∪ W_n is open, and W_n is a closed connected C¹ submanifold of X_n of finite codimension N_n ≥ 1. The remainder R is closed, and removing it does not change the homology of X (infinite codimension). In applications W_n is the stable set of a critical solution with N_n growing modes.

(S) is a statement about sets. It needs no gradient structure and no Conley index. If a third open basin exists, add it to the list of open sets.

The Conley index could supply (S) if the flow were asymptotically compact. Rybakowski's extension covers semiflows that are eventually conditional α-contractions (Trans. AMS 269, 1982 **[cited]**). In the past cone and at high Sobolev regularity, top-order derivatives decay by scaling, so this property is plausible for bounded orbits **[conjecture]**. It gives nothing for unbounded orbits.

## 2. What the two-basin structure forces

### 2.1 Theorem 1 (codimension-one pieces decide censorship) [proved]

Let X be connected and let (S) hold for the list of all open basins O_1 = D, O_2 = B, O_3, ..., O_b.

(a) The number of codimension-one pieces is at least b − 1. If H_1(X; F₂) = 0 and no piece has codimension two, it is exactly b − 1.
(b) If every codimension-one piece has both sides in D ∪ B, then b = 2 and D ∪ B is dense.
(c) In particular, if there is exactly one codimension-one piece, and it separates D from B, there is no stable naked solution with an open basin.

*Proof.* Removal of pieces of codimension ≥ 2 and of R leaves a connected set X'. (A generic path misses a countable union of submanifolds of codimension ≥ 2.) X' is the union of the open basins and the codimension-one pieces. Each piece is connected and has locally two sides, so it touches at most two basins. Form the graph with basins as vertices and codimension-one pieces as edges. X' is connected, so the graph is connected. A connected graph with b vertices has at least b − 1 edges. If H_1(X') = 0, the graph is a tree, because X' maps onto the graph with surjection on H_1. For (b), an edge must leave {D, B} if b ≥ 3; the hypothesis excludes that. ∎

A purely local form needs less. Suppose int K is not empty, and suppose the points of ∂(int K) are of two types: points on a C¹ hypersurface whose two sides lie in D ∪ B, and points in a set that generic paths miss. Then a generic path from int K to D has a first exit point on such a hypersurface. Points of the path just before that exit lie in int K and also in D ∪ B. This is a contradiction.

**Implication.** It is not necessary to study a hypothetical stable naked solution directly. Its basin must have a boundary, and that boundary contains a solution with one growing mode with one side in the naked basin. It is sufficient to study all solutions with exactly one growing mode and to show where their two branches go. This is a reduction, not a proof.

### 2.2 Theorem 2 (odd numbers are forced) [proved]

Assume (S). Assume that X, D, and B each have the F₂-homology of a point. Assume that each W_n has the homology of a circle (the stable set of an echoing solution retracts to the periodic orbit), and that each codimension occurs finitely often. Let c_k be the number of pieces of codimension k. Then

  c_k ≥ 1 for every odd k.

There is no constraint for even k. With b acyclic basins instead of two, c_k ≥ b − 1 for every odd k.

*Proof.* By excision and the Thom isomorphism mod 2, the relative homology of (X_n, X_{n−1}) has Poincaré series t^{N_n}(1 + t). Sum the long exact sequences. Homology commutes with the increasing union of open sets, so

  2 + (1 + t) Σ c_k t^k = 1 + (1 + t) Q(t), with all coefficients of Q ≥ 0.

Divide by 1 + t: Σ c_k t^k = Q(t) − 1 + t − t² + t³ − .... The coefficient of t^k for odd k is Q_k + 1 ≥ 1. For b basins replace −1 by 1 − b. ∎

*Geometric meaning.* The set K separates two contractible regions of a contractible infinite-dimensional space. So K has the homology of a point, like an infinite-dimensional sphere. A single circle cannot be the only limit set in it. The minimal solution is the decomposition of S^∞ as an infinite join of circles, S¹ * S¹ * .... Its pieces have codimension 0, 2, 4, ... inside K. Add the one transverse direction and obtain N = 1, 3, 5, ....

**Test 1, scalar field.** Known echoing solutions have N = 1, 3, 5, and the known even-N solutions are trapped, so they lie in B and not in K **[given]**. This agrees with Theorem 2. The theorem also predicts that the list does not stop at 5.

**Relation to the parity formula.** For a periodic orbit with return map P, the fixed-point index is sign det(I − DP) = (−1)^σ, where σ counts real multipliers > 1. This equals (−1)^N unless an odd number of real multipliers are < −1. If a homotopy keeps solutions in a compact set, the sum of these signs is constant. The parity formula is local. Theorem 2 is global and says which N *must* occur. Neither statement implies the other. Theorem 2 does not forbid an even-N solution in K.

**Test 2, complex scalar field.** All critical sets now carry the phase circle U(1). The echoing solution (N = 1) gives a torus, with series t(1 + t)². An exactly self-similar solution up to phase gives a circle, with series t^N(1 + t). After division by 1 + t the echoing torus supplies t + t². The next forced degree is k = 3. The Hirschmann–Eardley self-similar solution has three growing modes at κ = 0, one real and one complex pair, and supplies exactly t³ (gr-qc/9506078, gr-qc/9511052, and the Gundlach review gr-qc/9712084 **[cited]**). They describe the change at κ ≈ 0.0754 as a "Hopf-type bifurcation". The index balance across it is t(1+t)² + t³(1+t) = t(1+t) + (1+t)·t²(1+t), which is consistent.

### 2.3 Theorem 3 (a testable statement in the scalar-field model) [proved]

Theorem 2 needs trivial homology of D and B, which is not known. The symmetry φ → −φ removes that hypothesis.

Let E be a linear space of spherically symmetric scalar-field data with dim E = 3, and suppose E ∩ D is bounded (large amplitudes do not disperse). Let W ⊂ ∂D be the data whose evolution approaches the Choptuik echoing solution with a phase that depends continuously on the datum. Then E ∩ ∂D contains data that are **not** in W.

*Proof.* The component U of E ∩ D that contains 0 is a bounded, open, symmetric neighborhood of 0. By Borsuk–Ulam, ∂U has Krasnoselskii genus 3, so there is no odd continuous map from ∂U to S¹. The Choptuik solution satisfies φ(τ + Δ/2) = −φ(τ), so the asymptotic phase would be such a map on W. ∎

More generally, in a linear family of dimension 2j + 1, at least j + 1 symmetric echoing classes are needed. Finite lists of echoing threshold solutions are therefore impossible if D is bounded on every finite-dimensional linear family. A three-parameter numerical search can test this: follow the echo phase around a closed curve in the threshold surface, and find the N = 3 solution inside the curve.

### 2.4 Homology cannot forbid a stable naked solution [proved]

Take any flow and a small flow box. A standard local modification inside the box creates two fixed points, one with index m and one with index m + 1. With m = 0 this adds one attractor with an open basin and one solution with one growing mode. The added term in the Morse relation is 1 + t = (1 + t)·1, which every such relation permits. So no relation derived only from the homology of (X, D ∪ B) excludes index 0. The equations must supply the exclusion. In a gradient-like setting the converse also fails: Morse inequalities are lower bounds for the number of critical sets, never upper bounds.

The cost is exact: each additional basin needs at least one more solution with N = 1 and, in the all-echoing case, at least one more with N = 3, 5, ....

### 2.5 Theorem 4 (vacuum: no universal threshold solution) [proved]

SO(3) acts on X. By Birkhoff's theorem no nontrivial vacuum scale-invariant threshold solution is spherically symmetric. This is a structural difference from all spherical matter models.

*Family.* Let V be the space of traceless symmetric 3×3 matrices q (quadrupoles). Let F: V ⊃ ball → X be a continuous rotation-equivariant family of vacuum data with F(0) flat. The conformal method gives such families with time symmetry: the solution of the Lichnerowicz equation is unique, so it is equivariant, as long as the Yamabe condition holds. Assume F⁻¹(D) stays away from the boundary of the ball. (Strong support: trapped surfaces form as Brill-type data approach the critical amplitude, Beig and Ó Murchadha 1991 **[cited from memory, not re-read]**. Trapped surfaces exclude D.)

*Statement.* Suppose that each datum of F⁻¹(∂D) concentrates at one point and approaches one scale-invariant solution. Call two data equivalent if their limits lie in the same connected family of limits. Suppose the equivalence classes are relatively open in ∂D (each limit is stable within ∂D), and the limit, including its orientation, depends continuously on the datum in each class. Then we have a contradiction. So ∂D contains data that concentrate at several points, or have no scale-invariant limit, or approach a limit with **at least two** growing modes.

*Proof.* Let V₀ ≅ R² be the diagonal matrices in V, the fixed set of the group D₂ of rotations by π about the coordinate axes. Let U be the component of V₀ ∩ F⁻¹(D) that contains 0. The outer boundary C of U is connected (planar topology) and separates 0 from infinity. C is in F⁻¹(∂D), and C is invariant under permutation of the axes. Data on C are D₂-symmetric, so the concentration point is the origin and the limit has no boost. If the classes are relatively open, the connected set C lies in one class. C meets the ray of matrices with axis e₁ and the ray with axis e₂. The limits at those two points are invariant under the axial groups about e₁ and e₂. Up to phase, D₂-symmetric rotated copies of a given limit form a discrete set, so the axis of the limit is constant along C. So one solution is symmetric about both axes. The two axial groups generate SO(3). Then the limit is spherically symmetric, which contradicts Birkhoff. ∎

(The step "discrete set" uses that a continuous family of limits has constant symmetry type. If the family of limits has additional continuous parameters along which an axisymmetric solution deforms through triaxial solutions to one with another axis, the conclusion changes to: the family of limits is not one rotated solution. In both cases universality fails.)

**Test 1.** Numerics in 3+1 vacuum: a universal exactly echoing solution is not supported; different families give different threshold solutions (Baumgarte et al., PRL 131, 181401, arXiv:2305.17171, and arXiv:2303.05530 **[cited]**). Theorem 4 gives a symmetry reason for part of this, but it applies to the space without symmetry. It does not explain nonuniversality *inside* axisymmetry with a fixed axis.

**Test 2.** 4+1 vacuum, triaxial Bianchi IX (Bizoń, Chmaj, and Schmidt, gr-qc/0608102 **[cited, excerpts read]**). There are three rotated copies of the echoing solution with one growing mode. The authors used connectedness of the critical surface to predict solutions with two growing modes, and found them numerically (growth rates ≈ 6.67 and 6.03), in three copies. This is the same mechanism, found there first. Theorem 1 gives a count: three edges between two vertices have two independent cycles, so at least two codimension-two pieces are necessary. Permutation symmetry raises this to three. Agreement.

**Prediction [conjecture].** 3+1 vacuum has a triaxial threshold solution with symmetry D₂ and exactly two growing modes, on the boundary between threshold data that select different axes. It is accessible only without axisymmetry.

**Warning.** In the same 4+1 model, basin boundaries inside the threshold appear fractal (Szybka and Chmaj, arXiv:0711.4612 **[cited]**). Then (S) with finitely many pieces per codimension is false there. The connectedness arguments survive; the counting does not.

### 2.6 Rotation orbits in the index relation

For vacuum, W_n retracts to a set built from the circle (echo) and the orbit SO(3)/H. The orbit is RP² for an axisymmetric solution with reflection symmetry, S² without reflection symmetry, and SO(3) for no symmetry. The Euler characteristics are 1, 2, and 0. If D, B, and X are acyclic and all critical solutions are exactly self-similar, then Σ (−1)^N χ(orbit) = −1 for a finite list. One solution with orbit RP² and N = 1 satisfies this. One solution with orbit S² or SO(3) cannot be the only one. If all are echoing, every term is 0, so no finite list is possible. **[proved under the same hypotheses]**

## 3. The wave-map model: is target topology the cause?

Equivariant maps into a target with metric df² + g(f)² dω² have self-similar profiles f(ρ), ρ = r/(T − t), that solve

  ρ²(1 − ρ²) f'' + 2ρ(1 − ρ²) f' = 2 g(f) g'(f).

These are harmonic maps from hyperbolic space H³.

**Local topological condition [proved].** Smoothness at the past cone ρ = 1 forces g(f(1)) g'(f(1)) = 0. So f(1) is a critical point of g². For the unit sphere the stable solution is f₀ = 2 arctan ρ, with f₀(1) = π/2: the cone is mapped to the equator.

**If g' > 0 for f > 0** (geodesically convex targets, including zero and negative curvature), then f > 0 near the center implies f increasing and f(1) > 0, so g g' ≠ 0 at the cone. Only f ≡ 0 remains. No smooth equivariant self-similar solution exists. **[proved]**

**Homotopy class.**
- On the full slice, f₀ runs from 0 to π. It is a hedgehog of degree one. So the first part of the hypothesis is true.
- Inside the past cone the image is only a hemisphere, and no degree is defined. By finite propagation speed the exterior can be changed so that the total degree is 0. Numerical blow-up along f₀ from topologically trivial data is reported by Bizoń, Chmaj, and Tabor (math-ph/9912009 **[cited]**).
- **Counterexample [proved].** Let g = sin f for f ≤ 3π/4, and extend g to be positive for all larger f. The target is then diffeomorphic to R³, which is contractible. Inside the past cone f₀ takes values in [0, π/2], so f₀ and all small perturbations of it are unchanged. The stable self-similar singularity remains.

So the target's homotopy type is irrelevant. The input is the existence of an equator. Contractible configuration space does not exclude stable singular solutions. (The focusing cubic wave equation is another example: linear target, stable self-similar blow-up **[cited from memory]**.) For vacuum, contractibility of the space of metrics therefore proves nothing about censorship. The claim with gravity is weaker: the change of target preserves the singularity at the tip of the past cone, but visibility after the singularity needs a separate check.

**Index relation in this model.** Computation for this report: shooting for f_n, then Sturm counting for the linearized equation.

| n | f_n'(0) | growing modes with λ > 1 | λ |
|---|---|---|---|
| 0 | 2.0000 | 0 | none |
| 1 | 21.757 | 1 | 6.3336 |
| 2 | 234.47 | 2 | 59.07, 6.3041 |
| 3 | 2485.3 | 3 | 624.9, 58.64, 6.2973 |

**[computation; agrees with Bizoń, math-ph/9910026, which states N = n]** The critical set is {0, ±f₀, ±f₁, ±f₂, ...}. The series is 3 + 2t + 2t² + ... = 1 + 2(1 + t)(1 + t² + t⁴ + ...). It satisfies the relation for a contractible space, with a stable singular solution present. There are three basins (0, f₀, −f₀) and at least two solutions with one growing mode (f₁, −f₁), as Theorem 1 requires. Theorem 1(b) correctly does *not* apply, because f₁ separates D from the basin of f₀.

**Vacuum analog [conjecture].** Vacuum with a spacelike Killing field reduces to a wave map into the hyperbolic plane coupled to 2+1 gravity **[standard]**. That target has no equator. So the specific mechanism of f₀ is absent there. This is a reason for the absence of one mechanism, not a proof of censorship.

## 4. Is the scaling flow gradient-like?

**No strict Lyapunov function [proved].** Let L be a finite, scale-invariant, gauge-invariant functional that strictly decreases except on exactly self-similar solutions. On an echoing solution L returns to its value after one period. This is a contradiction. So no such L exists on any class that contains the Choptuik solution. Only a decomposition in Conley's sense is possible: gradient-like between critical sets, with periodic orbits as critical sets.

**Candidates.**
1. *Rescaled Bondi mass or Hawking mass.* With u → 0 and τ = −log(−u), set μ = m(u)/(−u). Then dμ/dτ = μ − (rescaled flux). The sign is not fixed. On an echoing solution the average flux equals the average of μ. **[proved]** Not monotone.
2. *Bel–Robinson flux.* It has dimension 1/length. Its rescaled derivative contains the same scaling term, and also a deformation-tensor term without sign. Not monotone.
3. *Energy on hyperboloids (wave maps).* Inside the past cone use T² = (t_* − t)² − r² and T = e^{−τ}. The equation is U_ττ − 2U_τ = Δ_{H³}U + (target terms). So dE/dτ = 2∫|U_τ|² + (flux at infinity). **[proved]** −E is a strict Lyapunov function if the flux vanishes, and critical points are harmonic maps H³ → target. The modes satisfy λ² − 2λ + μ = 0, with μ an eigenvalue of the second variation of E. Smoothness at the cone selects λ = 1 + √(1 − μ) for eigenvalues μ < 1. So N is a true Morse index, of the shifted quadratic form E'' − 1. The nontrivial f_n have infinite E, since sin² f → 1 at infinity.
4. *Vacuum, no symmetry: rescaled volume.* On constant-mean-curvature slices with mean curvature H, use ∂_t H = −ΔN + N(|k̂|² + H²/3). This gives
  d/dt (H³ Vol) = 3H² (∫ N|k̂|² − ∮ ∂_ν N) + (volume flux through the boundary).
 On closed slices this is the Fischer–Moncrief reduced Hamiltonian, constant only for flat cones **[cited; the formula is derived here]**. The volume of level sets of proper time s to the singular point, divided by s³, is also monotone by Raychaudhuri's equation, and it needs no mean-curvature gauge (compare M. Anderson, gr-qc/0309132 and references there).

**Consequence [proved for closed slices].** A vacuum spacetime with closed constant-mean-curvature slices that is self-similar or echoing is a flat cone: one period gives ∫∫ N H²|k̂|² = 0. Here vacuum differs from wave maps. The vacuum functional has only flat critical points, while E has all the f_n.

**Why this does not exclude naked singularities.** The hyperboloids in a past cone have infinite volume, and the boundary terms do not vanish. The massless scalar field satisfies the strong energy condition, so the same monotonicity holds there. The Choptuik solution exists there. So the boundary flux must balance the interior term for it. Any argument that claims to discard the flux is false, because the same argument would exclude the Choptuik solution. This is a useful test for any proposed monotone quantity.

## 5. Bifurcation constraints along a path of equations

Let N change along a path of equations with one parameter, for a branch of hyperbolic critical solutions.

| Event | Change |
|---|---|
| Fold | Two branches, N and N + 1, meet and vanish. N = 0 can vanish only with an N = 1 partner. |
| Pitchfork (Z₂ symmetry) | N → N + 1. Two solutions with N exist after the crossing, or two solutions with N + 1 exist before it. |
| Hopf | N → N + 2. One echoing solution with N exists after the crossing, or one with N + 1 exists before it. |
| Period doubling of an echo | N → N ± 1 with *no* change of sign det(I − DP). |
| Loss of compactness | Period → ∞ (heteroclinic loop), amplitude → ∞, or loss of regularity at a horizon. No constraint on N. |

If the bifurcation is a generic local one, an N = 0 solution must acquire a mode by a real crossing (fold or pitchfork), or two modes by a Hopf crossing. From N = 0 to N = 1, parity changes, so a real eigenvalue must cross.

**What occurs in the known path [cited, texts read].** All important events in the gravitating sigma model are of the last type:
- The n = 0 solution never gains a mode. It becomes covered by a horizon at α₀ ≈ 0.0688. The self-similar family ends at α = 1/2, and nth solutions keep N = n.
- The threshold changes from self-similar to echoing at η ≈ 0.17 through a heteroclinic loop. The echo period diverges logarithmically. The self-similar solution keeps N = 1 up to η = 0.5 (Lechner, Thornburg, Husa, and Aichelburg, gr-qc/0112008).

**Curvature path without gravity [proved].** For targets of curvature κ > 0, the solutions are f_n/√κ, and N = n for all κ > 0. As κ → 0⁺ the amplitude diverges. For κ ≤ 0 no solution exists. So the stable solution disappears at infinity. It never becomes unstable. With gravity, the target scale can be absorbed in the coupling, so κ → 0⁺ equals coupling → ∞, and the branch ends earlier, at α = 1/2.

**Conclusion.** Spectral flow along this path gives no information on vacuum, because the necessary a priori bounds fail. Degree theory requires these bounds first. The path predicts "the stable naked solution disappears before zero target curvature", but the sigma-model endpoint is a scalar field and not vacuum.

## 6. Genericity by transversality

**Theorem 5 [proved from Sard–Smale].** Let X be a separable Banach manifold. Let P_j (j = 1, 2, ...) be countably many separable C¹ manifolds of finite dimension d_j that parametrize scale-invariant solutions p modulo symmetry. Let Z_j = {(x, p): x ∈ W^s(p)}. Assume:

1. *Capture:* every datum with a visible singularity lies in some W^s(p), p ∈ P_j.
2. *Regular stable sets:* Z_j is a separable C¹ Banach manifold, and the projection π_j: Z_j → X is Fredholm. W^s(p) has codimension N(p) + d_j, where d_j counts the neutral directions along P_j.
3. *Growth:* N(p) ≥ 1 for all p ∈ P_j.

Then visible-singularity data are meagre.

*Proof.* The index of π_j is −(N + d_j) + d_j = −N ≤ −1. By Sard–Smale the regular values of π_j are residual. At a regular value with a preimage, dπ_j is surjective and its index is ≥ 0. This is impossible, so regular values have no preimage. Take the countable intersection. ∎

Notes:
- Continuous families of threshold solutions do no harm: d_j cancels. Nonuniversality in vacuum is therefore not an obstacle, if each family is normally hyperbolic and each member has one growing mode.
- The conclusion is stronger than meagre. Along generic finite-dimensional families of dimension < N the set is empty, so the exceptional set has codimension ≥ N in this sense.
- Transversality does not show N ≥ 1. It converts N ≥ 1 into genericity.
- Hypothesis 1 is the hard one. Theorem 1 weakens it: only the boundary of int K must be captured, not all of K.
- Infinite-dimensional P, chaotic sets in the scaling flow, or solutions with neutral modes that are not tangent to P violate the hypotheses. The fractal threshold in 4+1 dimensions shows that chaotic sets are a real concern. A countable union over hyperbolic invariant sets, with local product structure, can replace P_j.

For strong censorship, replace "visible singularity" by "extendible across the Cauchy horizon". Theorem 5 then needs extendible data to be the image of Fredholm maps of negative index. I found no argument that extendibility is a codimension condition of this type. The strategy addresses weak censorship only.

## 7. Most promising statement, and the attempt

**Statement.** *(Vacuum, maximal asymptotically flat data on R³.) Suppose int K is nonempty. Then ∂(int K) contains a datum that approaches a scale-invariant vacuum solution with exactly one growing mode, one of whose two unstable branches consists of data in int K. For vacuum no such solution exists.*

If both sentences are true, D ∪ B is dense, and weak censorship holds for generic data.

**Attempt.**

1. *X is connected.* Marques proved path-connectedness of asymptotically flat metrics with R ≥ 0 on R³ and applied it to trace-free vacuum data (arXiv:0907.2444 **[cited]**). For the space with a horizon boundary, contractibility is known (Carlotto and Li, arXiv:2107.11161 **[cited; authors from memory]**). Holds for maximal data.
2. *D and B are open and nonempty.* **[given]** One caution: B must contain only data for which openness is known.
3. *If int K ≠ ∅, a path from int K to D meets ∂(int K).* **[proved]** From connectedness.
4. ***Every datum in ∂(int K), outside a set that generic paths miss, approaches a scale-invariant solution.*** **First failing line.** No argument is available. Rescaled orbits need not stay in a compact set, because vacuum has no coercive scale-invariant quantity. A bounded orbit can have a chaotic limit set. A datum of ∂(int K) need not have a singularity of self-similar rate. The monotone volumes of Section 4 are the only no-symmetry candidates, and they are infinite.
5. *Given line 4 and hyperbolicity, the limit has one growing mode for generic crossing points.* **[proved]** From Theorem 1. The limit cannot have N = 0 relative to K, because the datum is on the boundary of int K. Codimension ≥ 2 is missed by generic paths.
6. *Given line 5, neither unstable branch enters int K.* **Second failing line.** Nothing in the topology decides this. It is false for the sigma model at small coupling, where one branch of f₁ goes to the stable naked f₀. The vacuum equations must enter here. The needed fact is: one branch forms a trapped surface and the other disperses, or both do the same.

**What was gained.**
- Line 6 is a question about finitely many unstable directions for each solution, not about a full nonlinear basin. It can be tested numerically for each vacuum threshold solution: follow both signs of the growing mode.
- Stable naked solutions need not be found or excluded one at a time. They appear as a wrong endpoint of a branch.
- Vacuum threshold solutions with different limits require codimension-two solutions between them (Theorems 1 and 4). A classification that stops at one growing mode is incomplete.

**Verdict.** This is a consistent organization of the known facts with several checked predictions. It is not a route to a proof without a compactness theorem for rescaled vacuum solutions.

## 8. Where the analogy fails

1. *Infinite dimension.* Spheres S^∞ are contractible, so K has trivial homology, and all forced information comes from circles, rotation orbits, and discrete symmetries. Contractibility of X alone forces only one N = 1 solution.
2. *Noncompactness.* This is the principal failure. It appears in line 4, in the divergence of the echo period, and in the infinite volumes.
3. *Gauge.* The scaling flow needs a choice of singular point and of gauge. Translation modes grow with exponent 1 and must be removed. With several simultaneous singular points no single scaling flow exists.
4. *Gradient structure.* Absent in the strict sense (periodic orbits), and possibly absent in the weaker sense (fractal basin boundaries).
5. *Visibility.* The index does not detect it (Section 0).
6. *Data on other manifolds.* If the slice is not simply connected, Gannon's theorem gives geodesic incompleteness **[cited from memory]**. Then D is empty, and the two-basin argument does not start. Nontrivial spatial topology removes a basin; it does not create a stable naked solution.
7. *Topology of B.* Theorems 2 and 2.6 assume that D and B are acyclic. This is unknown. Data with two separating black holes have the direction of separation as an invariant in S², and form a separate open set with nontrivial homology. They add terms to the relation that concern the merger threshold, not singularities. Theorems 1, 3, and 4 do not use acyclic basins.

## 9. Checks that would refute or support this proposal

1. Scalar field: find or exclude an echoing solution with N = 7. Exclusion, together with a complete list of threshold solutions, would contradict at least one hypothesis of Theorem 2.
2. Scalar field: in a three-parameter linear family, follow the echo phase around a closed curve on the threshold, and look for the N = 3 solution inside (Theorem 3).
3. Vacuum 3+1 without axisymmetry: in the family of diagonal quadrupole data, bisect to the threshold at each angle of the (q₁, q₂) plane. Theorem 4 predicts that the selected axis must change at some angle, and that a second tuning at that angle gives a different threshold solution or several concentration points.
4. Vacuum: follow both signs of the growing mode for each known threshold solution. Any branch that ends in neither D nor B would be evidence against weak censorship.

## Sources

- Bizoń, Equivariant self-similar wave maps: https://arxiv.org/abs/math-ph/9910026
- Bizoń, Chmaj, and Tabor, Dispersion and collapse of wave maps: https://arxiv.org/abs/math-ph/9912009
- Bizoń and Wasserman, self-similar solutions with gravity: https://arxiv.org/abs/gr-qc/0006034
- Lechner, Thornburg, Husa, and Aichelburg: https://arxiv.org/abs/gr-qc/0112008
- Hirschmann and Eardley: https://arxiv.org/abs/gr-qc/9506078 and https://arxiv.org/abs/gr-qc/9511052
- Gundlach, review: https://arxiv.org/abs/gr-qc/9712084
- Bizoń, Chmaj, and Schmidt, codimension two: https://arxiv.org/abs/gr-qc/0608102
- Szybka and Chmaj, fractal threshold: https://arxiv.org/abs/0711.4612
- Baumgarte et al.: https://arxiv.org/abs/2305.17171 and https://arxiv.org/abs/2303.05530
- Marques: https://arxiv.org/abs/0907.2444; constrained deformations II: https://arxiv.org/abs/2107.11161
- Anderson, future-complete cosmological spacetimes: https://arxiv.org/abs/gr-qc/0309132
- Rybakowski, homotopy index: https://www.ams.org/tran/1982-269-02/S0002-9947-1982-0637695-7/

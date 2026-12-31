# The moduli argument at a self-similar vertex: refuted for smooth data; what survives (2026-12-30)

One author (AI), no second reader. Script and log: `moduli/check.py`, `moduli/check.log`.
Labels: **PROVED** (argument here, not refereed); **CONDITIONAL** (on a named statement); **COMPUTATION**; **CITED** (statement read, proof not checked); **FORMAL**; **REFUTED**; **OPEN**.
[HL] = HORIZON_LOSS.md, [M] = MECHANISMS.md, [Bk] = SCC_BACKWARD.md, [VV] = VACUUM_VERTEX.md, [Vac] = VACUUM.md.
[Rep] = github.com/SRestia/strong-cosmic-censorship, read on 30 December 2026. RSR18 = arXiv:1705.09674, TW = arXiv:2205.11715.
Notation of [HL]: O, N, H, ν, a₊, j, q, w, b, P = past of O. Φ = the homothety. κ_N < 1: the transversal null coordinate of N has weight 1−κ_N.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **The central step of the idea is false.** Free scale-invariant data on N do give a self-similar solution inside P. In general this solution is *not smooth across N*. So the infinite-dimensional family is not a family of smooth perturbations | REFUTED for Minkowski, PROVED (Theorem 1). In general: Theorem 2 |
| 0.2 | At Minkowski space there is **no** nonzero ν = 0 perturbation with curvature in L² up to N | PROVED (Theorem 1) |
| 0.3 | If null geodesics that stay near P̄ for all time lose frequency relative to the scale, the smooth perturbations of rate ν = 0 modulo gauge have **finite** dimension. The same holds for all rates ν < M | PROVED for linearized vacuum, under hypothesis (T) (Theorem 2). A version for scalar waves is in [Rep] |
| 0.4 | The dimension need not be zero. At Kasner (−1,2,2)/3, which is hidden, it is finite and at least 5 | PROVED, with a symbolic check (Proposition 3) |
| 0.5 | "b is not constant on the moduli" can also fail: a known exact smooth one-parameter family has an analytic Killing horizon for every parameter value | PROVED, exact check (Section 4.2). This horizon is not the cone of O |
| 0.6 | The surviving density statement: it holds on each connected analytic family of *smooth* vertices on which b is not identically zero | CONDITIONAL (Theorem 4) |
| 0.7 | Corrected criterion at ν = 0: C² fails if and only if q < 1 (or q = 1 with a logarithm) and the coefficient is not 0. The bound is not q < 2 | Section 3 |
| 0.8 | The contrast "sigma model isolated, vacuum infinite-dimensional" is false. The count is the same in both | Section 6 |
| 0.9 | (S_C²) stays open and unchanged. The spectrum of smooth modes is still needed | OPEN |

**Plain meaning.** The hope was: a self-repeating collapse can always be deformed in infinitely many ways, and some deformation damages the outgoing light cone. The deformations exist, but almost all of them are rough on the *incoming* light cone. Smooth initial data cannot produce them. Only finitely many smooth deformations can exist, and possibly none.

**Implication:** this route does not close the case of a smooth naked singularity with a vertex. It needs the same information about decay rates as before. **Verdict: bad for the route.** One gain: we now know exactly which hypothesis failed, and that finitely many modes decide the question.

---

## 1. Where the argument fails

### 1.1 The cone problem
Let data on N be scale invariant. N is the future null boundary of P. The characteristic problem from N into P is well posed (a time reversal of the cone problem), at least for linear waves with finite energy flux. So each datum gives one solution in P. By uniqueness this solution is self-similar. This part of the idea is correct.

Smoothness across N is a separate question. The datum is singular at the vertex O. The singularity at O moves along the generators of N. Thus the solution contains a second branch at N,
 (1.1) φ = (smooth) + S·|w_N|^{P_N}, P_N = (1+ν−½j_N)/(1−κ_N) (times log|w_N| at integers),
with j_N the area number of the drift, as in [HL] 1.2. S is a tensor function on the space of generators. It is a nonlocal functional of the datum, because the center enters. **Smooth vertices are the zeros of S.** S has as many components as the free datum, so the formal index is 0 ([VV] 6.3; [Vac] Section 7; [Rep], file G3, 2.3, states the same count and expects isolated solutions).

### 1.2 Theorem 1 (Minkowski space)
> **Theorem 1 [PROVED].** *(i) Scalar waves. For each f ∈ C^∞(S²) there is exactly one solution of □φ = 0 in P that is homogeneous of degree 0, bounded, and equal to f on N. It has the expansion*
>  (1.2) φ = f + ½(Δ_{S²}f)·y log(1/y) + O(y), y = |t|/r − 1.
> *So φ is C¹ up to N if and only if f is constant.*
> *(ii) Linearized gravity. A linearized Weyl field of rate ν = 0 in P, smooth in the open cone and in L² up to N (away from O), is zero. So a metric perturbation of rate 0 with this regularity is pure gauge.*

*Proof.* (i) P is ℝ×ℍ³ with metric −dτ²+τ²h. A function of degree 0 is a function on ℍ³, and □φ = 0 is Δ_{ℍ³}φ = 0. Bounded harmonic functions with smooth boundary values are the Poisson integrals. For one spherical harmonic, with x = t/r: (1−x²)F″+l(l+1)F = 0. The solution that is regular at the center is F = (1−x²)Q_l′(x). Its value on N is ±1, not 0. Put F = a+c·y log y+…, y = −1−x. The equation gives 2c = l(l+1)a, which is (1.2). For l = 0, φ is constant. (ii) Cartesian components satisfy □W = 0 and have degree −2. By [Vac] Proposition 3, a nonzero spherical component that is regular at the center has size at least c|t+r|^{−1} at N. This is not in L². ∎

- The script checks (1.2) and the values on N for l = 1, …, 5.
- The operator f ↦ ½Δf is the linearization of S at Minkowski space. It is elliptic of order 2, and its kernel is the constants. This is the residue at n = 2 of the scattering operator of hyperbolic space (known theory).
- *Nonlinear form, already known:* no nonflat smooth self-similar vertex is near Minkowski space ([Bk] 3.4; also [Rep]). So the moduli of smooth solutions near flat space is one point modulo gauge, while the moduli of cone data is infinite dimensional.
- *The solutions of Rodnianski and Shlapentokh-Rothman* are in the rough family: C^{1,s} across N. TW, 1.2 to 1.4, states that twisted solutions have in general limited regularity at N.

### 1.3 The exterior alone
In the exterior there are infinitely many smooth deformations. RSR18, Theorem 1.3 [CITED]: self-similar solutions with K null on N are in one-to-one correspondence with pairs (g̸₀, h), h a trace-free symmetric tensor on S² (here n = 2). h is the coefficient of the second branch, which is smooth at integer exponent. In the flat scalar model these are the solutions (1−x²)P_l′(x). They are singular at the center. **So the center removes them, and it is the interior that isolates smooth vertices.** They also vanish on N *and* on H, and are polynomials. Hence b = 0 at first order for all of them: the integer case that the task asked to check.
At second order the question is whether H again has K null. This is Question 1 of TW, open there. I did not solve it.

---

## 2. Finitely many smooth deformations

**(T)** *Z is a smooth homothetic or discretely self-similar vacuum metric on a neighborhood of P∪N, with P̄/Φ compact. There are arbitrarily small Φ-invariant neighborhoods D of P̄∖O whose lateral boundary is spacelike, with outflow for the rescaled evolution toward O. Along each null geodesic that stays in P̄ for all time toward O, (scale)×(frequency) → 0 at a uniform exponential rate.*

On N this rate is 1−κ_N > 0, and D exists if κ_N < 1 (level sets of the rescaled transversal coordinate). (T) also excludes null geodesics that are trapped in the rescaled interior.

> **Theorem 2 [PROVED under (T)].** *For every M there is k such that the following space has finite dimension: smooth solutions h of the linearized vacuum equations on D that satisfy L_Kh = (2+ν)h+L_Xg with Re ν ≤ M (or the generalized or discrete versions of this), modulo the H^k closure of the pure gauge solutions.*

*Proof.* 1. Each h is equivalent to a solution in harmonic gauge: solve a wave equation for X with any smooth Cauchy data. No homogeneity is needed. The equation is □h+2Rm·h = 0. 2. Let 𝒮 be the evolution over the time T, followed by rescaling, on H^k Cauchy data on a section of D. It is bounded, since the lateral boundary is outflow. Modulo compact operators its norm is bounded by the principal symbol: a factor e^{CT} from amplitudes, times the k-th power of the change of rescaled frequency. The points that matter are the bicharacteristics that stay in D for the time T. If D is close to P̄ and T is large, (T) and compactness give the factor e^{−ckT}, c > 0. So the essential spectral radius of 𝒮 is ≤ e^{(C−ck)T}. Choose k with C−ck < −M−1. (Sign: size s^ν means the eigenvalue e^{−νT}.) 3. The pure gauge solutions in harmonic gauge form an invariant subspace. Outside the disc of the essential radius, the spectrum of 𝒮 is discrete with finite multiplicity. The resolvent there is the analytic continuation from infinity, so it preserves the closure 𝒢 of this subspace, and the Riesz projection Π for |λ| ≥ e^{−(M+½)T} preserves it also. If (𝒮−λ)h ∈ 𝒢, then (1−Π)h ∈ 𝒢, because 𝒮−λ is invertible on the range of 1−Π and on its intersection with 𝒢. So h ≡ Πh modulo 𝒢, and Π has finite rank. ∎

- [Rep], file N, Proposition 7, states the result for scalar waves, with a sketch. The tensor and gauge step is the addition here. The method is standard in the study of self-similar blow-up.
- k must exceed the regularity P_N in (1.1). In a class of lower regularity the kernel is infinite dimensional.
- *Nonlinear moduli.* Theorem 2 bounds the formal tangent space. That the set of smooth self-similar metrics near Z is a finite-dimensional analytic set is FORMAL: the equation is quasilinear, and the reduction loses one derivative.

**Can rough deformations be used by approximation? No [FORMAL].** Smooth a rough ν = 0 perturbation of size ε at width δ across N. In rescaled coordinates the width grows like δs^{−(1−κ_N)}. So from the scale s_* = δ^{1/(1−κ_N)} on, the perturbation is smooth and follows the finite list of modes. Without a slow mode, the curvature on H stays below ε·δ^{−(1−2a₊)/(1−κ_N)} (j = 0). Smallness in C^k requires ε ≪ δ^{k−C}. So the bound tends to 0 for large k.
*A theorem in low regularity is possible:* in a data class C^{1,α} with 1+α < P_N, neutral perturbations are infinite dimensional. But such data have no C² metric at the start, so the C² formulation has no meaning there. If P_N > 2 ([Vac]: κ ≥ 1/4 in the RSR normalization) the class C² is included. No solution of this type is known.

---

## 3. Exponents at ν = 0

At the attracting generator, with a₊ ≥ |j|/2 ([HL] 1.2): **q_Z = (a₊+|j|/2)/(1−a₊)**, α̲ ~ b|w|^{q−1}, metric ~ b|w|^{q+1}.

| case | term in α̲ | C² | Lipschitz |
|---|---|---|---|
| a₊ = 0 (then j = 0, q = 0) | c·w^{−1}; metric w log\|w\|. This is a resonance: c is forced by the angular equation, as in (1.2) | fails if c ≠ 0 | fails if c ≠ 0 |
| 0 < q < 1, that is 0 < 2a₊+\|j\|/2 < 1 | b\|w\|^{q−1}, unbounded | fails if b ≠ 0 | holds |
| q = 1, 2a₊+\|j\|/2 = 1 | possible log\|w\| | fails if the log coefficient ≠ 0 | holds |
| q > 1, not an integer | bounded | holds for this term. C^m fails for m > q+1 | holds |
| q ≥ 2 integer | smooth, or a logarithm | holds | holds |

- **Correction.** The condition is q < 1, not q < 2. Two transversal derivatives of the metric give |w|^{q−1}.
- For 0 < q < 1 the rate ν = 0 is not exceptional. So the main threat named in the task (an integer rate at ν = 0) is real only for a₊ = 0 or q = 1. *The argument fails at N, and not at H.*
- [HL] 1.4 says that a background never destroys a Lipschitz extension. The first row is an exception if a₊ = 0 and c ≠ 0.
- Known nonzero background coefficient: the echoing scalar solution, coefficient about 0.25 with ε = 1.471·10⁻⁶ (gr-qc/0304070, passages read in [M]).

---

## 4. Smooth deformations that do exist

### 4.1 Kasner
> **Proposition 3 [PROVED; formulas checked symbolically].** *Kasner (−1,2,2)/3 satisfies (T). Its space of smooth non-gauge modes of rate 0 (including L_Kh = 2h+L_Yg) has finite dimension ≥ 5:*
> *(a) two modes h = t^{4/3} log t·M_{ab}dx^adx^b, M trace-free on the plane of the two equal exponents;*
> *(b) three modes h = 2t^{−2/3}dx(∂_zψ dy−∂_yψ dz), where ψ = Q−(9/8)t^{2/3}ΔQ+(81/64)t^{4/3}Δ²Q, and ΔQ = n(y,z) is any quadratic form.*

*Proof.* (T): a null geodesic is x = x₀+∇E_t(c). If it stays in P̄ then x₀ = 0, since bounded rescaled coordinates require x_i = O(t^{1−p_i}). So it lies on N. Its frequency is (Σc_i²t^{−2p_i})^{1/2}, and t times this is O(t^{1/3}). (a) δp = (0,δ,−δ) satisfies both linearized Kasner relations. Non-gauge: the background is of type D with principal null directions ∂_t ± (unit x), so δΨ₀ is invariant, and δ(E₂₂−E₃₃) = 2(1−2p)δ/t² = −(2/3)δ/t² ≠ 0. (b) The script gives linearized Ricci = 0 and L_Kh = 2h. The variation of \*R·R, invariant because \*R·R = 0 on the background, is (32/3)t^{−14/3}(2n−(3/2)t^{2/3}Δn): for y² it is (32/3)(2y²−3t^{2/3})t^{−14/3}. It is nonzero for each n ≠ 0. The modes (a) have variation 0 by reflection symmetry in x, so the sum is direct. ∎

- *Consequence for [VV] 7.2, item 2:* Kasner is **not** isolated among smooth homothetic vacuum metrics. This was already found in [Rep] (next item).
- Kasner is hidden. So this says nothing about visible vertices. It shows only that "dimension 0" is not a general theorem.

### 4.2 An exact family on which the horizon coefficient is identically zero
[Rep], files R2/丑7 and R2/癸3, integrates the axisymmetric mode n ∝ y²+z² to an exact family (their result; I re-derived the statements below symbolically):
 g_ε = G(−dη²+dρ²)+(H̃/G)(dz+A dφ)²+(ρ²η²G/H̃)dφ², G = η⁴+ε²ρ⁴, H̃ = η²+ε²ρ², A = ερ²η²(ρ²−η²)/H̃.
With r = ρ, q̂ = η², φ = s+ε log η the coefficients are rational, det g = −r²(q̂²+ε²r⁴)²/4, L_Kg = 2g, and Ric = 0 at exact rational test points on both sides of q̂ = 0. For ε > 0 the hypersurface {q̂ = 0, r > 0} is a null Killing horizon, and the metric is analytic across it.
- So on this analytic family of smooth self-similar metrics, the non-smooth coefficient at the horizon is zero **for every ε > 0**. "b is nonconstant on the moduli" cannot be assumed.
- *Limits.* The generators of this horizon are closed orbits and do not start at O. So it is not the cone H, and (S_C²) is not contradicted. [Rep] gives the reason why it is expected to be unstable: φ = log η solves the scalar wave equation, is smooth for η > 0, has rate 0 up to a constant, and is singular on the horizon. This is a neutral smooth mode with nonzero coefficient, of the type the idea needs, but one mode found by calculation and not by a general principle.

---

## 5. What survives

**Definition of b on a family.** Let Z_p be a connected real-analytic finite-parameter family of smooth visible self-similar vertices, with an attracting generator ϑ₊(p) and 0 < q(p) < 1. Put b(p) = lim_{λ→∞}𝒟α̲(λ,ϑ₊,w)·|w|^{1−q(p)} at a fixed w < 0, modulo rotation ([HL], Theorem 1). It exists under (E) of [HL]. In this range of q the smooth part of α̲ gives no contribution.

> **Theorem 4 [CONDITIONAL].** *Assume (E) uniformly on the family for complex p near real values. Then p ↦ b(p) is real analytic. If b is not identically zero, its zeros are nowhere dense. Then for each p₀ and each smooth datum d that contains Z_{p₀} near P∪N and near a first part of H, there are data d_p → d in C^∞, equal to d outside a compact set, whose developments have no C² extension at a first part of H, on the generators in the basin of ϑ₊. The last step needs: (G) no local Killing initial data on the gluing annulus.*

*Proof.* The solution depends analytically on p on compact parts of the exterior. (E) gives convergence of the limit that is locally uniform in complex p. So b is analytic, and the zero set is nowhere dense by the identity theorem. *Cutoff:* on a slice Σ, change d to the datum of Z_p on a ball that contains the past of O and of the first part of H. Interpolate in an annulus outside. The error in the constraints is O(|p−p₀|) in every C^m, **because the metrics are smooth across N**. By (G) it can be corrected inside the annulus (Corvino; Chruściel–Delay, CITED from memory). By finite speed the development contains Z_p up to the first part of H. ∎

- For the rough family of Section 1 the cutoff proof fails exactly at the bold words.
- *Part (i) of the idea survives:* if b(Z) ≠ 0 and 2a₊+|j|/2 < 1, then Z has no C² extension at H. It is no obstruction in the C² formulation. With (NL) this holds also for nearby data that keep the vertex and relax to Z.
- *Part (ii) survives for smooth neutral modes only.* There are finitely many, possibly none.
- *Part (iii) fails:* the moduli can be a point, or b can vanish on all of it.

**General vertices.**
1. *Exactly self-similar vertices in a family as in Theorem 4:* density of C²-inextendible data near them.
2. *Asymptotically self-similar vertices.* If the limits lie in a smooth family, the solution is Z_{p(τ)}+(decaying part), τ = −log s, with ṗ → 0. The leading coefficient at |w| = s^{1−a₊} is then b(p(τ)). A stated sufficient condition is: p(τ) → p_∞ with integrable rate, and the map from data to p_∞ is open. Neither is proved. If Z is isolated there is no modulation parameter, and [HL], Theorem 4, applies.
3. *No self-similar limit:* nothing is gained.
4. The statement needed for the reduction is that extendible data are nowhere dense, or meagre. Density at exact self-similar data only is weaker, because a small perturbation of the general datum has a different vertex.

---

## 6. Controls

| control | result |
|---|---|
| Minkowski | no smooth neutral mode (Theorem 1). Consistent with a smooth cone of every point. **If the idea were correct as stated, it would give a non-smooth cone at regular points of flat space after small smooth perturbations, which contradicts Cauchy stability.** This control alone refutes the general claim |
| sigma model | The same cone problem exists: scale-invariant data without symmetry on N give infinitely many rough self-similar solutions, and smooth ones are isolated or finite dimensional [FORMAL, same count and same linear argument as in Sections 1 and 2]. **So the proposed contrast with vacuum is refuted.** The real difference is the one in [HL] Section 5: in vacuum α̲ is a second derivative of the field itself |
| Kasner vertices | neutral smooth modes exist, there is no H. Not applicable |
| echoing scalar solution | b(Z) ≠ 0 by the published coefficient. It is an isolated solution, so the moduli argument is neither needed nor available |

---

## 7. Status of the list in [HL] 3.1

| item | change |
|---|---|
| 1 (S_C²) | **unchanged, OPEN.** Equivalent form under (T) and (E): the finite list of smooth modes with ν < 1−2a₊−\|j\|/2, together with Z itself, contains one member with b ≠ 0 |
| 2 (large 2a₊+\|j\|/2), 3 (no self-similar limit) | unchanged |
| 4 (E), (NL) | unchanged. (E) is needed also for Theorem 4 |
| 5 to 8 (type P) | not affected |

> **First unproved line [OPEN].** *A smooth visible self-similar vacuum vertex Z with b(Z) = 0 and 2a₊+|j|/2 < 1 has a smooth mode of rate ν < 1−2a₊−|j|/2 with b ≠ 0.*

This is the line of [HL]. The moduli argument supplies a mode only if a smooth neutral deformation exists. *What must be true:* a lower bound (at least one) for the number of slow smooth modes. The index is 0 and gives no such bound. Minkowski space has none, so the proof must use nonzero curvature.

**Smallest useful next problems.** (a) Decide b(Z) ≠ 0 directly for smooth Z: under which condition can Z itself be C² at both N and H? This needs no spectrum. (b) TW Question 1 at second order: does an exterior with K null on N and h ≠ 0 have a horizon with K null? (c) (T) for visible vertices: exclude trapped null geodesics with small spreading in the rescaled interior.

## 8. Prior work
*Searched on 30 December 2026:* four web searches; Zenodo (one query, unrelated records); arXiv listing (two queries completed with no hits, others returned nothing usable; weak evidence); the text of 1960 files of [Rep] (keyword search, about ten files read in part); passages of 1705.09674 and 2205.11715. Relevant sources:

| source | relation |
|---|---|
| [Rep], file G3, 2.3 to 2.6 | **already states** that smoothness at N requires the vanishing of function-type coefficients, index 0, expected isolation, and that a continuous family gives a mode of rate 0 that belongs to the smooth spectrum only if it is smooth across N. This is the central objection of Section 1 |
| [Rep], file N, Proposition 7 | finite-dimensional spectrum for scalar waves |
| [Rep], R2/丑7 and R2/癸3 | the exact family of 4.2; the neutral Kasner mode in the axisymmetric class; random numerical search with no other smooth solution that converged |
| RSR18 Theorem 1.3; TW Theorem 6.1, Question 1 | parametrization by cone data; limited regularity at N |
| Fefferman–Graham, 0710.0919 | formal expansions (through RSR18; not opened) |

Not found: the tensor form of Theorem 2, the count ≥ 5 in Proposition 3. **No claim of novelty.**

## 9. Points for a second reader
1. Theorem 2, step 2: uniformity of the symbol bound near bicharacteristics that stay in D for a finite time, and extension operators at the outflow boundary.
2. Theorem 2 counts modulo the H^k closure of gauge solutions.
3. Proposition 3 (a): the sense in which h with L_Kh = 2h+L_Yg is a deformation (K changes with the parameter).
4. Section 2, approximation of rough perturbations: scaling only.
5. Theorem 4: the exponent q(p) must stay in (0,1), and the attractor must depend analytically on p.

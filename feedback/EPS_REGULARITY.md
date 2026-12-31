# Epsilon-regularity at a first singularity, without symmetry (2026-12-30)

One author, no second reader. Script and log: `epsreg/check_bel_robinson.py`, `epsreg/check_bel_robinson.log`.
Labels: **PROVED** (argument written here from the cited theorems named in it); **CONDITIONAL** (on a named statement); **CONJECTURE**; **CITED** (statement read at the source, proof not checked); **HEURISTIC**.
Source marks: [R] statement read in the paper; [A] abstract only; [L] taken from another file of this folder.

## 0. Results

System: Ric = 0 unless stated. s = t* − t is the time to the candidate singularity. Curvature energy density: e = |E|² + |H|², with E, H the electric and magnetic parts of the curvature relative to the unit normal T.

| no. | statement | label |
|---|---|---|
| 0.1 | **Theorem 1 (one scale).** There are universal ε₀, Λ. If the past of p meets a maximal slice inside a ball of radius λ/Λ, and on the ball B of radius λ: λ^{1/2}‖R‖_{L²(B)} + λ^{1/2}‖∇k‖_{L²(B)} + λ^{1/4}‖k‖_{L⁴(B)} ≤ ε₀ and the volume ratio is ≥ 1/2, then p is a regular point | PROVED from the bounded L² curvature theorem. It is a rescaling of that theorem and not a new estimate |
| 0.2 | **Theorem 2 (logarithmic rate).** Let a(t) = sup over Σ_t of n(√(2/3)·|k| + |∇ log n|). If a maximal foliation breaks down at t* and is not volume-collapsed at scale s, then liminf (1/log(1/s))·∫₀^{t*−s} a dt ≥ **1/3** | PROVED from the same theorem and the Bel–Robinson identity |
| 0.3 | **Theorem 3 (pointwise scale-invariant criterion, no volume hypothesis).** There is a universal ε₁ > 0: if (t*−t)·sup_{Σ_t}(|k| + |∇ log n|) ≤ ε₁ for t near t*, then the smooth vacuum solution extends past t* | PROVED; the volume bound is Proposition 4 |
| 0.4 | A local form of Theorem 2, in the past of p | PROVED (Section 3.4) |
| 0.5 | Einstein–massless scalar field: the same as 0.3 with |Dφ| added | CONDITIONAL on two named statements (Section 4) |
| 0.6 | With Q = 2m/r, Hawking mass ratio, or first-derivative energy: smallness at **one** scale is not enough, also for smooth data. Smallness at **all** scales is not enough in Hölder classes. For smooth data and all scales the question is open | counterexamples CITED; open part CONJECTURE (Section 5) |
| 0.7 | First failing line for the general critical statement, and the one estimate that would close it | Section 6 |

**How this relates to Christodoulou 1993.** Theorem 3 has the same mechanism as his C¹ extension theorem. Small scale-invariant size allows the higher norm to grow at most like s^{−Cε}. Smoothness of the data gives a gain of a fixed power of s. The gain wins if Cε is smaller than that power. Theorem 3 differs in one point: his smallness is in the mass (energy level), ours is pointwise in first derivatives of the metric. In spherical symmetry the first controls the second. Without symmetry it does not.

**What is not achieved.** The theorem with an energy-level quantity (the true analog of 2m/r) or with cone flux only.

---

## 1. What is proved in the literature

### 1.1 Scaling
g ↦ λ⁻²g. Then k and Dφ scale like λ, and curvature like λ². In H^σ norms of (g, k) ∈ H^σ × H^{σ−1} on 3-dimensional slices, the critical exponent is 3/2. Bounded L² curvature is σ = 2, so it is subcritical by 1/2 derivative.

- ‖R‖_{L²(Σ)} has dimension length^{−1/2}. So "‖R‖_{L²} ≤ M" gives existence for time about M^{−2}, and says nothing about time beyond that.
- s^{1/2}‖R‖_{L²(B_s)} is scale-invariant **as a number at scale s**. Its boundedness for all s allows ‖R‖_{L²(B_s)} ~ s^{−1/2}, which diverges. That is the exact gap: the theorem of Klainerman–Rodnianski–Szeftel needs the norm at a fixed scale, and a singularity can have it grow at the self-similar rate s^{−1/2}.
- So s^{1/2}‖R‖_{L²} is a scale-normalized *subcritical* norm. The scale-normalized energy s^{−1}∫_{B_s}(|k|²+|∂g|²), and 2m/r, are scale-normalized *supercritical* norms (σ = 1). The Ḣ^{3/2} norm is critical at all scales together.

### 1.2 Theorems

| source | statement (short) | level of the norm |
|---|---|---|
| Klainerman–Rodnianski, arXiv:0801.1709 (JAMS 2010) [R] | constant mean curvature foliation, vacuum: extension if ‖k‖_∞ + ‖∇ log n‖_∞ stays bounded; any data size | first derivatives, L^∞; one full power of s stronger than scale-invariant |
| Parlongue, 1004.4309 [R, as quoted in 1107.0473] | maximal, asymptotically flat: L²_t L^∞ suffices | half a power stronger |
| Wang, 1004.2938, Theorem 1.1 [R] | L¹_t L^∞ of (k, ∇ log n) suffices | **scale-invariant norm, finite but not small** |
| Parlongue, 1107.0473, Theorem 3.5.1 [R] | local version in time-harmonic gauge, L¹_t L^∞ and a non-crushing condition | the same |
| Shao, 1008.1605 [R] | Einstein–scalar and Einstein–Maxwell: add ‖Dφ‖_∞ (or ‖F‖_∞) bounded | as the first row |
| Vazquez–Mondal, 2209.00090 [A] | space-time L^∞ bound of the deformation tensor gives H² curvature control | as the first row |
| Klainerman–Rodnianski–Szeftel, 1204.1767, Theorems 2.2, 2.6, 2.10 [R] | maximal slice: existence time and higher regularity depend only on ‖Ric‖_{L²}, ‖∇k‖_{L²}, and the volume radius. Ball version: unit ball, norms ≤ ε, volume ratio ≥ 1/2, control for unit time in the domain of dependence | subcritical by 1/2 derivative |
| Czimek, 1807.08306, Theorem 1.4 and Prop. 3.1; extension of data: 1609.08814 [R] | local version on compact slices with boundary; small H²×H¹ data on a ball extend to small data on R³ | the same |
| Czimek–Graf, 1909.07355, 1909.07345 [A] | ball together with an outgoing null cone, L² flux | the same |
| Christodoulou 1993; quoted as Theorem 1.1 and Section 1.2 of 2610.20468 [R there] | spherical scalar field, C¹ solutions: limsup of 2m/r over the past regions below a universal constant gives extension | supercritical quantity, one-dimensional problem |
| An–Chen–Singh, 2610.20468 [R] | the same with 2m/r < 3/8, if the blueshift exponent is bounded. They also state that the k² = 1/3 interior of Christodoulou is smooth, has 2m/r ≤ 1/4, and is not extendible | the same |
| An–Chen–He 2610.20469, 2612.33501; Cicortas–Kehle–Shlapentokh-Rothman–Van de Moortel (draft) [L] | finite blueshift on the terminal cone gives extension. An absolutely continuous example has 2m/r → 0 uniformly in the past and is singular | the same |

Klainerman–Rodnianski–Szeftel state in their Section 1.2 [R] that a well-posedness result at the critical exponent 3/2 "would be thus comparable with the so called ε-regularity results", and that for quasilinear hyperbolic problems such results exist only in 1+1 dimensions or in spherical symmetry.

### 1.3 Search for the target statement
I found no scale-invariant smallness criterion for vacuum without symmetry, and no logarithmic lower bound like 0.2. Searched: arXiv (18 queries); INSPIRE forward citations of 0801.1709, 1204.1767, 1807.08306, 1004.2938, 1008.1605, 1909.07355, 2209.00090; OpenAlex forward citations (titles, newest 100 per paper) of the breakdown paper, the L² curvature paper, Wang's paper, and Christodoulou 1993; Zenodo (6); GitHub (3); Physics Commons repository (6); web (6). Several arXiv, Zenodo, and GitHub queries returned nothing or only unrelated items, so absence there is weak evidence. INSPIRE has no usable record for the two Parlongue papers. **I did not search "Hexagon" beyond one web query.** Theorem 3 is a short consequence of published theorems, so an expert can regard it as known. It should be presented as an observation with an explicit constant.

---

## 2. One scale: Theorem 1

**Setting.** M* is the maximal globally hyperbolic development of smooth vacuum data. A candidate first singularity p is a terminal indecomposable past set P = I⁻(γ), where γ is a future-inextendible timelike curve in M*. "p is regular" means that γ has an endpoint in M*. So "p is regular" contradicts the choice of γ.

**Theorem 1.** There are universal ε₀ > 0, Λ > 1 with the following property. Let B = B(x, λ) be a geodesic ball with compact closure in a maximal spacelike hypersurface Σ ⊂ M*, with P ∩ Σ ⊂ B(x, λ/Λ), and with γ meeting Σ. Suppose |B(y, r)| ≥ ½·(4π/3)r³ for balls B(y, r) ⊂ B with r ≤ λ/2, and
 (2.1) λ^{1/2}‖R‖_{L²(B)} + λ^{1/2}‖∇k‖_{L²(B)} + λ^{1/4}‖k‖_{L⁴(B)} ≤ ε₀.
Then γ is not inextendible. So no first singularity satisfies (2.1), at any scale λ, on any maximal slice.

*Proof.* Scale λ = 1.
1. Fix a small c₃. The harmonic radius theorem (Theorem 2.5 of 1204.1767; interior version) gives a universal r₀ and harmonic coordinates on B(x, r₀) with |g − δ| ≤ c₃ and r₀∫|∂²g|² ≤ c₃. By (2.1), rescaled data on this ball are small in H² × H¹.
2. Proposition 3.1 of Czimek gives the smooth solution in the domain of dependence of B(x, r₀) for time r₀/2, with metric Cc₃^{1/2}-close to Minkowski in C⁰. By uniqueness it is part of M*.
3. Take Λ = 16/r₀. Each q ∈ P after Σ has J⁻(q) ∩ Σ ⊂ B(x, r₀/16). Near-Minkowski light cones then give q at coordinate time ≤ r₀/8 and |x(q)| ≤ r₀/4.
4. So γ stays in a compact subset of M*. A causal curve is Lipschitz over t there, so it has an endpoint in M*. ∎

**Global form.** Let Σ_t, 0 ≤ t < t*, be a maximal asymptotically flat foliation with lapse → 1 at infinity. If at one time t the volume ratio is ≥ 1/2 at scales ≤ 4s and s^{1/2}‖R‖_{L²(Σ_t)} ≤ ε₀, then the foliation and the solution extend smoothly past t*. Here ∇k is controlled by R ((2.9) of 1204.1767: ∫|∇k|² + ¼|k|⁴ ≤ C∫|R|²). Apply Theorem 2.6 of 1204.1767 on balls of radius 4s for time 2s, and then local existence. ∎

**Implication.** At a first singularity of smooth data, **every** maximal slice and **every** admissible scale carries a definite amount of normalized L² curvature. This is stronger in quantifiers than "on a sequence of scales". It is weaker in content than a lower bound on 2m/r, because high-frequency waves of small energy also satisfy it.

**Consistency.** Christodoulou's examples, 0 < k² < 1/3, have φ ∈ C^{1, k²/(1−k²)} across the past cone N of the singularity [R, in 1912.08478, Theorem 1.1]. If the leading coefficient is nonzero, second derivatives are in L² across N only if k²/(1−k²) > 1/2, that is k² > 1/3. So the whole family has infinite Q there. For vacuum examples with self-similarity parameter κ, the outgoing shear has the exponent 2κ/(1−2κ) [L, VACUUM.md, Prop. 1, G ≠ 0]. Curvature is in L² across the cone only if κ > 1/6. So the known small-κ examples do not contradict Theorem 1 or 3.

---

## 3. Rate theorem and pointwise criterion

### 3.1 Energy identity with explicit constants
Let Q be the Bel–Robinson tensor. Q(T,T,T,T) = e. In vacuum Q is divergence-free and symmetric, so with E(t) = ∫_{Σ_t} e,
 dE/dt = −3∫_{Σ_t} n Q(D T; T, T) , D_aT_b = −k_ab, D_TT_a = ∇_a log n.

**Lemma [PROVED; numerical check on 4000 random (E,H), all bounds hold].** If tr k = 0:
 |Q_{ab00}k^{ab}| ≤ √(2/3)·|k|·e, |Q_{a000}| ≤ e.
*Proof.* Q_{ab00} = −2(E² + H²)_{ab} + g_{ab}e. Only the trace-free part meets k. For trace-free E, tr E⁴ = ½(tr E²)², so the trace-free part of E² has norm |E|²(½ − ⅓)^{1/2} = |E|²/√6. Also |Q_{a000}| = 2|E×H| ≤ 2|E||H| ≤ e. ∎ The first bound is attained at E = diag(2,−1,−1), H = 0.

Hence (3.1) E(t) ≤ E(0)·exp(3∫₀^t a), a = sup_{Σ_t} n(√(2/3)|k| + |∇ log n|).

### 3.2 Theorem 2
**Theorem 2.** Smooth asymptotically flat vacuum solution with maximal foliation on [0, t*), lapse → 1. Suppose for some t_j → t*, with s_j = t* − t_j:
(i) ∫₀^{t_j} a dt ≤ θ log(1/s_j) + C with θ < 1/3; (ii) volume ratio ≥ 1/2 at scales ≤ 4s_j on Σ_{t_j}.
Then the solution extends past t*.

*Proof.* By (3.1), s_jE(t_j) ≤ E(0)e^{3C}s_j^{1−3θ} → 0. In vacuum |R|² ≤ C e, so s_j^{1/2}‖R‖_{L²} → 0. The global form of Theorem 1 applies at t_j for large j. ∎

**Corollary.** At a non-collapsed first breakdown, liminf_{s→0} (1/log(1/s))∫₀^{t*−s} a dt ≥ 1/3. So limsup (t*−t)a(t) ≥ 1/3. If also (t*−t)a(t) ≤ M, then the set of times with (t*−t)a ≥ 1/6 has lower logarithmic density at least 1/(6M − 1) (for M > 1/3).
*Proof of the last part.* Let d be that density. Then 1/3 ≤ Md + (1/6)(1−d). ∎

**Implication.** Wang's theorem says that the integral of a diverges at a breakdown. The corollary says that it diverges at least like (1/3)log(1/s). So concentration occupies a positive fraction of all logarithmic scales, and not only a sparse sequence.

### 3.3 Theorem 3: removal of the volume hypothesis
**Proposition 4 (no collapse) [PROVED].** There is a universal ε₂. If s·sup_{Σ_t}(|k| + |∇ log n|) ≤ ε₂ for t near t*, then for s small all balls of Σ_t of radius ≤ 4s have volume ratio ≥ 1/2.

*Proof.* Write ε for the bound. Constants C depend on the data at an initial time t₀ close to t*; C′ is universal. Since Δn = |k|²n and n → 1, 0 < n ≤ 1.
1. *Weak control.* ∂_t g = −2nk. So the flow map of T between Σ_{t₀} and Σ_t is bi-Lipschitz with constant Cs^{−ε}. By (3.1) and (2.9) of 1204.1767, ‖Ric‖_{L²(Σ_t)} ≤ Cs^{−C′ε}.
2. *Choice of a point.* Let r_h be the H² harmonic radius with a small fixed tolerance. If r_h ≥ Ks for a large universal K, the claim holds. Suppose r_h(x₀) < Ks. Let N = s^{−10C′ε}. The usual selection gives x with r = r_h(x) < Ks and r_h ≥ r/2 on B(x, Nr). (Otherwise halve repeatedly; the total distance is ≤ 2NKs, and r_h has a positive lower bound on Σ_t.)
3. *Short loop.* Rescale by 1/r. On B(x, N): r_h ≥ 1/2, r_h(x) = 1, ‖Ric‖_{L²} ≤ η := Cs^{1/2 − C′ε}. As s → 0 these balls converge in H² to a complete flat manifold which is not R³. So for small s there is a loop σ at x, of rescaled length ≤ C′, whose holonomy in the approximate flat development is C′-bounded and moves the base point by at least c > 0.
4. *Contraction.* On Σ_{t₀}, σ has length ≤ Crs^{−ε}, less than the injectivity radius. Contract it along geodesics to x. Transport the disc to Σ_t. In the rescaled metric the disc is the image of a map with Lipschitz constant L ≤ Cs^{−2ε}. It stays in B(x, N/2).
5. *Holonomy of the disc.* Divide the disc into ≤ CL² triangles of image size ≤ 1/100. On each ball of radius 1/8, a connection with ‖Rm‖_{L²} ≤ C′η has a gauge with ‖A‖_{H¹} ≤ C′η (Uhlenbeck; L² is above the critical L^{3/2} in dimension 3). Integration of the coframe gives a map to R³ that is C′η-close to an isometry in C⁰ of the metric. Transitions are C′η-close to rigid motions, with cocycle error C′η. So the holonomy around the boundary differs from the identity by at most CL^{6}η ≤ Cs^{1/2 − C′ε}.
6. For ε small and universal this tends to 0. That contradicts step 3. ∎

**Theorem 3.** There is a universal ε₁ > 0. Let a smooth asymptotically flat vacuum solution have a maximal foliation on [0, t*), lapse → 1. If limsup_{t→t*}(t*−t)·sup_{Σ_t}(|k| + |∇ log n|) < ε₁, then it extends smoothly past t*.
*Proof.* Proposition 4 gives (ii). For (i): 3a ≤ 6ε₁/s near t*, so θ ≤ 2ε₁ < 1/3. Apply Theorem 2. ∎

**Comparison.** Klainerman–Rodnianski, Parlongue, and Wang require ∫‖(k, ∇ log n)‖_∞ dt < ∞, any size. Theorem 3 allows ∫ ~ ε₁ log(1/s) = ∞. No hypothesis implies the other. The input is different: the bounded L² curvature theorem replaces the Kirchhoff–Sobolev parametrix.

### 3.4 Local form
Take P as in Section 2 and a local maximal foliation Σ_t of a neighborhood of the closure of P (without p), parametrized so that n = 1 on a central curve and s is the remaining proper time along it. Suppose for t_j → t* there are x_j with P ∩ Σ_{t_j} ⊂ B(x_j, 2s_j), and B_j = B(x_j, 4Λs_j) has compact closure, volume ratio ≥ 1/2, and s_j|k| ≤ ε on B_j. Let a_j(t) be the supremum of n(√(2/3)|k| + |∇ log n|) over J⁻(B_j) ∩ Σ_t. If ∫₀^{t_j}a_j ≤ θ log(1/s_j) + C with θ < 1/3 and ε ≤ ε(Λ), then p is regular.
*Proof [PROVED].* On J⁻(B_j) the boundary flux of Q through the past null boundary has a sign, so (3.1) holds on the region. (The boundary is an achronal Lipschitz hypersurface; use an exhaustion.) So s_j∫_{B_j}e → 0. The system div k = 0, curl k = H, with a cutoff, gives s_j∫_{½B_j}|∇k|² ≤ C(s_jE + ε²). So (2.1) holds on ½B_j with λ = 2Λs_j. Theorem 1 applies. ∎
This is a criterion in a neighborhood of the past of p, of width comparable to s. It is not a criterion on the past cone alone.

---

## 4. Einstein–massless scalar field

**Statement 5 [CONDITIONAL].** Theorem 3 holds for Ric = 2dφ⊗dφ, □φ = 0, with sup(|k| + |∇ log n| + |Dφ|) in the hypothesis, given
- (S1) a quantitative one-step form of Shao's theorem: on [t, t + s/2], scale-invariant bounds on (k, ∇ log n, Dφ) in L^∞, on (R, D²φ) in L², and on the volume ratio give ‖(DR, D³φ)(t + s/2)‖ ≤ C·‖(DR, D³φ)(t)‖ in L² at scale s, with universal C;
- (S2) the volume of the relevant ball of radius s is ≤ Cs³, and Proposition 4 with Ric ≠ 0.

*Argument.*
1. Bianchi has the source Dφ·D²φ, and □(D_aφ) = R_a^bD_bφ ~ |Dφ|³. With |Dφ| ≤ ε/s and (S2), ‖|Dφ|³‖_{L²} ≤ Cε³s^{−3/2}. Integration gives s^{1/2}‖(R, D²φ)‖_{L²} ≤ Cε³ + Cs^{1/2 − Cε}. This is small, not zero in the limit. Smallness is enough.
2. Iterating (S1) over dyadic times: normalized third-order norms are ≤ s^{−N}, N universal.
3. To use the local theorem of Smith–Tataru (H^σ, σ > 2, wave coordinates), one needs a small normalized H^{2+δ} norm. Interpolation between ε³ and s^{−N} **fails**, because ε³ does not decay.

So step 3 needs either decay in step 1 or an L² curvature theorem for the scalar field:
- (S3) the bounded L² curvature theorem for Einstein–scalar field with φ ∈ H². With (S3), steps 1 and Theorem 1 close, and (S1) is not needed.

**So the scalar case is conditional on (S2) and (S3).** I did not find (S3) in the literature. The structure (null forms, R replaced by the Weyl part plus Dφ·Dφ) suggests that it holds; this is a CONJECTURE here.
If in addition ∫(s‖Dφ‖_∞)³ ds/s converges, step 1 gives a decaying dyadic sequence, but still without a rate. A rate |Dφ| ≤ s^{−1+δ} makes steps 1 to 3 close with (S1), (S2).

---

## 5. The candidates for Q

| Q(p, s) | target theorem | verdict |
|---|---|---|
| (a) s^{1/2}‖R‖_{L²(B_s)}, maximal slice, plus volume | one scale suffices | **true**, Theorem 1 |
| (b) s·sup(|k| + |∇ log n|) on slices | all small scales | **true** for smooth data, Theorem 3. One scale is not enough to conclude from this proof |
| (c) critical norm, Ḣ^{3/2}×Ḣ^{1/2} on B_s | all scales, or one scale | CONJECTURE. One scale would be critical well-posedness, unknown for any quasilinear hyperbolic system outside 1+1 or spherical symmetry [R, 1204.1767] |
| (d) normalized curvature flux s·F, F = flux of Q(·,T,T,T) through the past cone between s and 0 | all scales | open. Missing: exclusion of energy at the vertex (Section 6.3) |
| (e) normalized shear and scalar flux on the cone, the integral of r(|χ̲̂|² + |∂φ|²) along the generators over a dyadic piece | all scales | false in Hölder classes; open for smooth data |
| (f) Hawking mass ratio 2m/r of sections; s^{−1}∫_{B_s}(|k|²+|Dφ|²) | all scales | **one scale: false**, also for smooth data. **All scales, Hölder data: false.** All scales, smooth data: open |

**5.1 One scale fails for (e), (f), smooth data [PROVED].** Take Schwarzschild collapse data of mass m ≪ 1 (for vacuum, collapse data of size m with a Schwarzschild or Kerr exterior of mass m). For p on the singular boundary and scale s ≫ m: 2m/r ~ m/s is arbitrarily small. But p is singular. For (a) the same example gives s^{1/2}‖R‖_{L²} ≥ c(s/m)^{1/2}, which is large. The quantity (f) does not see a short scale, and (a) does.

**5.2 All scales fail for (f) in Hölder classes.** Spherical scalar field: 2m/r = k²/(1+k²) on N [R, (1.11) in 1912.08478], and k can be arbitrarily small. The solutions are C^{1,k²/(1−k²)}. For the whole past region the smallness is a statement of an unpublished draft [L, PRIOR_WORK_5.md: 2m/r → 0 uniformly with absolutely continuous data]. At first order in k it also follows from the linear self-similar solution φ = k[u log|u| − v log|v|]/(v−u), whose normalized energy is O(k²) [HEURISTIC for the nonlinear solution]. Vacuum: the solutions of Rodnianski–Shlapentokh-Rothman have a free small parameter ε and regularity C^{1,cε²} [R].
**So no universal ε exists for (e), (f) without a regularity class.** The admissible ε must depend on the Hölder exponent of the data. In both families the growth exponent of the high norm and the Hölder exponent are of the same order (k², respectively κ ~ ε²).

**5.3 Does the vacuum naked singularity have small or large Q?** Small for (e), (f): order ε² per dyadic scale on the past cone. The sum over scales diverges like ε² log(1/s); this is the blueshift. Infinite for (a) if κ < 1/6 and the shear coefficient G ≠ 0 (Section 2). For (b): expected O(ε), not checked pointwise by me.

**5.4 Why the Hawking mass is not enough.** (i) 2m/r of a section depends on the section and is not monotone toward p. (ii) A wave packet of size 1/ν and scale-invariant amplitude A contributes A²/(νs) to (f) and a multiple of A(νs)^{1/2} to (a). So (f) tends to 0 and (a) tends to infinity as ν → ∞. In spherical symmetry this is harmless: incoming packets focus only at the center, and the problem is one-dimensional. Without symmetry packets can focus at points q_n → p, off the center. (iii) For smooth data such a sequence of packets must be created by the nonlinear evolution. I have no example and no exclusion.

### 5.5 One Killing field
- *Away from the axis* (Killing field X with |X| ≥ c near p, axisymmetric or translational). The equations reduce to 2+1 gravity coupled to a wave map into the hyperbolic plane. A ball B_s meets an orbit in length ~ s. So s^{−1}∫_{B_s}|∂u|² ~ ∫_{disc of radius s}|∂u|², the **critical** energy in 2+1 dimensions. So here quantity (f) is critical, and its ε-regularity is exactly small-energy regularity for the 2+1 Einstein–wave-map system.
- Andersson–Gudapati–Szeftel, 1501.00616 [A]: global regularity in the equivariant case under the Grillakis condition on the target. This gives the result only for equivariant maps. For general maps on a fixed Minkowski background small-energy regularity is known (Tao; Krieger; Tataru). For the coupled system without equivariance I found no theorem. So the reduced class is **not** already covered. The missing statement is precise: small-energy regularity for the 2+1 Einstein–wave-map system without equivariance.
- *On the axis.* |X| → 0. The reduced metric is not asymptotically flat and the wave-map energy diverges (Gudapati, 1702.07950 [A]). A collapse of an axisymmetric star has its natural first singularities there. The reduction gives nothing at such points. Polarization (no twist) makes one equation linear but does not remove this problem.
- Theorems 1 to 3 hold in all these classes without change.

---

## 6. The general case: first failing line and the estimate that closes it

**6.1 Where the proof stops.** Replace the pointwise smallness (b) by a critical L² type smallness (c): ‖(g−δ, k)‖_{Ḣ^{3/2}×Ḣ^{1/2}} ≤ ε at all scales near p. Every step of Theorem 3 stays the same except one. The first failing line is (3.1), in the form
 |∫_t^{t+s/2}∫ n(k^{ab}Q_{ab00} + …)| ≤ (∫‖k‖_{L^∞}dt)·sup E.
For the part of k of frequency ν ≥ 1/s, Strichartz (with a logarithm at the endpoint) and the critical norm give ∫‖k_ν‖_{L^∞}dt ≤ s^{1/2}‖k_ν‖_{L²_tL^∞} ≲ (νs)^{1/2}ε. This diverges with ν.

**6.2 The single estimate.** *(T)* For vacuum on a slab of length s/2 with critical norm ≤ ε:
 |∫∫ n(k^{ab}Q_{ab00} − ∇^a log n·Q_{a000})| ≤ Cε^{c}·sup_t E(t), C, c > 0 universal.
CONJECTURE. Reasons for it: Klainerman–Rodnianski–Szeftel prove trilinear estimates of this kind for k·R·R [R: "bilinear and trilinear estimates on rough backgrounds"], where the interaction of parallel waves is suppressed. They use R ∈ L² with a constant, on a background controlled by R ∈ L². (T) asks for the scale-invariant constant, on a background controlled only at the critical level. The light cones of such a background are not known to be controlled, because the radius of injectivity estimates need L² curvature flux. In (T) one may use the qualitative finiteness and polynomial growth of sE, which the full critical theorem does not have.
**If (T) holds, with the volume bound, then (c) small at all scales gives extension** [CONDITIONAL; proof: (3.1) is replaced by E(t+s/2) ≤ (1+Cε^c)E(t), so sE → 0; then Theorem 1].

**6.3 Cone flux only.** For P = the past of p, the energy identity reads
 E_P(t) = Flux(cone from t to t*) + lim_{t→t*}E_P + ∫∫(bulk).
Small normalized flux does not bound the vertex term s·lim E_P. First failing line: "the vertex term is zero". This is the usual question of concentration inside the light cone (self-similar or time-like). For critical wave maps it is excluded by a Morawetz identity with the scaling field. Here that identity has error terms of the size of the deformation tensor of the scaling field, which is what must be shown to be small. An–Chen–Singh use such identities in spherical symmetry and need 2m/r < 3/8.

**6.4 From mass to pointwise.** For (f) one needs in addition: smallness of the normalized energy at all scales near p, with smooth data, excludes high-frequency concentration. No monotone quantity is known for this. This is the real gap between Theorem 3 and a theorem with 2m/r.

---

## 7. Consequences for weak censorship

1. **Statement for every first singularity of smooth vacuum data [PROVED].** For every admissible maximal ball (Theorem 1), s^{1/2}‖R‖_{L²} + s^{1/2}‖∇k‖_{L²} + s^{1/4}‖k‖_{L⁴} ≥ ε₀, at every scale. For maximal foliations, the average over logarithmic time of s·a is at least 1/3 if there is no volume collapse, and limsup s·sup(|k| + |∇ log n|) ≥ ε₁ in all cases.
2. **Self-similar limits.** A smooth non-collapsed singularity that is (discretely) self-similar in a maximal foliation has mean of s·a over a period ≥ 1/3. So singularities from smooth vacuum data are at a definite distance from Minkowski in this norm. The known vacuum examples are perturbative and have limited regularity; this theorem explains why a perturbative construction cannot give smooth ones in such a gauge.
3. **Comparison with trapped-surface criteria.** In An–Luk (1409.6270) and Christodoulou, a trapped surface needs ∫₀^δ|χ̂|²du̲ ≥ C r for **every** angle, with bounded normalized angular derivatives. In normalized form: (1/r)∫r²|χ̂|² ≥ C, an energy-level quantity like (f), with an infimum over angles. Theorem 1 gives a lower bound at curvature level, with no angular information and no sign.
 - Trapped-surface largeness implies Q ≥ c for (b) (some point has r|χ̂| ≥ c).
 - The converse fails: by 5.4 (ii) the curvature quantity can be large while the energy is small.
 - So the two are **not comparable**. The instability argument needs lower bounds of type (f), integrated over log-scales (blueshift). NOSYM_INSTABILITY.md, 0.2 and 0.3 [L], needs only that A grows more slowly than e^{t+B}. Theorem 3 does not supply this.
4. **What is still missing for the conjecture from this side:** (T) or a substitute; the passage from curvature level to energy level, uniformly in angle; then the instability in a norm that separates singular from regular points.

**Next step with the best ratio of effect to difficulty.** Prove (S3) or small-energy regularity for 2+1 Einstein–wave maps off the axis. For the general case, test (T) first on a fixed background g with ‖g−δ‖_{critical} small and R a linear Weyl field: the high–high–low interaction with a low-frequency k is the decisive part.

## 8. Points for a second reader
- Theorem 1, step 1: interior version of the harmonic radius theorem on balls with boundary (cited for complete manifolds).
- Proposition 4, step 3 (non-trivial holonomy bounded below) and step 5 (polynomial error count).
- Section 3.4: energy inequality on J⁻(B_j) with Lipschitz null boundary; elliptic estimate with s|k| ≤ ε.
- Asymptotic flatness: finiteness of E and vanishing of boundary terms at infinity are assumed as in 1204.1767.

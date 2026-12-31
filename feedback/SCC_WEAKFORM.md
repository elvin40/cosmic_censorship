# The weak density form for strong cosmic censorship: attack by explicit perturbations

30 December 2026. One author (AI), no second reader.

Evidence levels: **PROVED** (argument here, given the cited theorems named in it); **CONDITIONAL** (on a named statement); **HEURISTIC**; **CONJECTURE / OPEN**.
[Den] = `SCC_DENSITY.md`, [Red] = `FULL_SCC_REDUCTION.md`, [Eps] = `EPS_REGULARITY.md`, [Rep] = github.com/SRestia/strong-cosmic-censorship, [AM] = Andersson–Moncrief, *Einstein spaces as attractors for the Einstein flow*, arXiv:0908.0784, J. Differential Geom. 89 (2011).

## 0. Result in short

1. **The weak form suffices.** I derived the step "positive fraction ⇒ almost every ⇒ residual ⇒ censorship" again and found no gap (Section 4). A variant with 1% of the *incomplete* geodesics is also equivalent.
2. **A high-frequency perturbation in the regular region does not prove the weak form (Theorem 1, PROVED).** The tidal integral over a fixed compact part of the development is continuous in the data. All of the jump must come from the last part of the geodesics. So the weak form is not trivially true.
3. **The exact cost (Section 2.2).** For a packet with C^k-size δ, wavelength λ, and frequency shift ν along the geodesic, ℐ ≈ δ²νλ^{2k−1}. High frequency is a disadvantage. The good case is a *fixed* wavelength and unbounded ν. Then the metric amplitude needed is (Kλ/ν)^{1/2} → 0.
4. **The geometric size of the perturbation can tend to zero (Theorem 3, PROVED).** The integral ℐ has the dimension 1/length. A perturbation of relative size θ at length scale r, seen with boost ν, gives ℐ ≈ θ²ν/r. So the perturbation does not need a fixed geometric size. It needs θ²ν/r → ∞.
5. **The weak form holds at the flat quotient (Theorem 4, PROVED given [AM]).** Every neighborhood of the data of the compact flat quotient (the example of [Den], Theorem 3) contains, for every K and every seed ball, a smooth vacuum datum with ℐ > K on 99% of the seeds. The method: put the perturbation near the end and evolve it *back* to the initial slice, where the evolution is contracting.
6. **Exact two-ended subextremal Kerr:** the same construction applies, CONDITIONAL on two uniform estimates (Section 3.5).
7. **D remains open.** Theorem 4 is a statement at one datum, and not on an open set. First unproved line: Section 5.2.
8. **Finite regularity is enough (Theorem 5, PROVED).** D for smooth data is equivalent to D for data of class C^k for infinitely many k.

---

## 1. Exact statement

### 1.1 Definitions
𝒟: smooth vacuum data on Σ with the topology of [Red] 1.1, given by countably many seminorms ‖·‖_k (k derivatives of h, k−1 of K). 𝒟 is a Baire space. Seeds z ∈ TΣ, with μ a smooth positive measure of dimension 6. T_d(z) is the future lifetime. E_i is a parallel orthonormal frame orthogonal to ξ̇.

 P_ij(s) = ∫₀^s R(E_i, ξ̇, E_j, ξ̇) dt, ℐ_d(z) = ∫₀^{T}|P|² ds, J = max(T, ℐ).

**Weak form (W).** *For every nonempty open U ⊂ 𝒟, every seed ball O, and every K < ∞, there is one d ∈ U with μ(O∩{J_d > K}) > η μ(O).* Here η ∈ (0,1) is fixed, for example 0.01.

Order of quantifiers: U first (so k and δ are fixed), then O and K, then d. The perturbation can depend on all of them.

### 1.2 What is measured, and where
- The integral runs up to the end of the geodesic. For T = ∞ no condition is needed.
- ℐ is lower semicontinuous. It can jump up under a small perturbation. It cannot jump down in the limit.
- ℐ ~ length⁻¹ under scaling: for λ²g, ℐ becomes λ⁻¹ℐ. This is important in Section 3.

### 1.3 Why (W) is weaker than blow-up, and what it still asks
Weaker: K is finite; 1% of seeds suffice; one datum per open set; closeness in one C^k norm.
Still strong: U is arbitrary. (W) at one datum d₀ is

 (W at d₀): for each neighborhood U of d₀, each O, and each K there is d ∈ U as above.

D holds if (W at d₀) holds for a dense set of d₀. The set of d₀ where it holds is closed under limits. So the task is a set of d₀ that is dense in 𝒟.

---

## 2. High-frequency perturbation in the regular region

### 2.1 Theorem 1: no jump from a compact region
For s₀ > 0 put ℐ^{s₀}(z) = ∫₀^{s₀}|P|² ds.

**Theorem 1 (PROVED).** *Let d ∈ 𝒟, let Z be a compact set of seeds, and let s₀ < T_d on Z. For each ε > 0 there is δ > 0 such that ‖d′−d‖_{C⁴×C³} < δ on a compact part of Σ implies T_{d′} > s₀ and |ℐ^{s₀}_{d′} − ℐ^{s₀}_d| < ε on Z.*

*Proof.* The geodesics up to s₀ fill a compact set A ⊂ M_d. The set J⁻(A)∩J⁺(Σ) is compact. Cauchy stability in H⁴×H³ gives g′ → g in C⁰_tH⁴ ∩ C¹_tH³ in a wave gauge, so g′ → g in C² there (H² ⊂ L^∞ in dimension 3). Curvature, geodesics, and parallel frames converge uniformly. ∎

**Corollary (PROVED).** *Suppose J_d ≤ K₀ on O₁ ⊂ O, d_n → d in 𝒟, and J_{d_n} > K on O_n ⊂ O₁, where K > K₀+1. Then for each ε > 0 there is a function s₀ < T_d such that, for large n and all z ∈ O_n outside a set of measure ε, either T_{d_n}(z) > K, or ∫_{s₀(z)}^{T_{d_n}}|P_{d_n}|² ds ≥ K−K₀−1.* The function s₀ can be taken as close to T_d as one wants.

So the answer to the question "is (W) trivially true?" is **no**. For small a perturbation in the regular region gives a small ℐ there. The whole jump is produced after s₀.

### 2.2 The packet, computed
Take an exact linear plane packet on Minkowski space: h_AB(u) trace-free, u̇ = p along the geodesic. Then R_AB = −½ p² h″_AB(u), so P_AB = −½ p h′_AB(u), and

 **ℐ_lin = (p/4) ∫ |h′(u)|² du.** (2.1)

So the tidal integral is the boost times the shear flux. For h = aψ(u/ℓ)cos(u/λ): ℐ ≈ c·a²pℓ/λ². The geodesic cannot move along with the packet, because it is timelike. If it moves almost in the direction of the packet, p is small. Then the crossing is long, but ℐ is smaller. So moving with the packet is a disadvantage, and a head-on crossing is an advantage.

In a general background, h = aA cos(φ/λ) with g(dφ,dφ) = 0 has R = (a/2λ²)·(terms quadratic in dφ) + O(a/λ), and p is replaced by ν = |ξ̇(φ)|. On a compact region the amplitude A, ν, and the error constants are bounded. (Norms: A needs two derivatives of the transport coefficients, so four derivatives of g.)

Put the C^k-size a = δλ^k and one oscillation ℓ = λ:

 **ℐ ≈ c·δ²·A²·ν·λ^{2k−1}.** (2.2) With a long wave train, ℓ ~ 1: c·δ²A²νλ^{2k−2}.

| regime (ℓ ~ 1) | ℐ on a compact region | consequence |
|---|---|---|
| k < 1 (only C⁰-type closeness) | δ²λ^{2k−2} → ∞ | the analog of (W) in such weak topologies is trivial at the linear level |
| k = 1 | ~ δ² | small with δ |
| k ≥ 2 | ≤ δ²λ^{2k−2} → 0 | no effect |

The Fréchet topology includes all k. So the threshold k = 1 is always exceeded. No repetition of packets helps: a sum of packets with ‖·‖_{C¹} ≤ δ has ℐ ≤ Cδ² on a compact region by (2.1). (The linear statement for k = 1 is computed. The nonlinear statement is Theorem 1, for k = 4.)

### 2.3 What size of blueshift is required
From (2.2) the condition ℐ ≥ K is **A²ν ≥ cKδ⁻²λ^{1−2k}**. For it to hold for every k:

- If λ → 0, ν must exceed every power of 1/λ. This is the cost estimate of [Den] 5.2.
- If λ stays bounded below, **ν → ∞ is enough**. The packet is then smooth with all norms ~ a, and a = (cKλ/ν)^{1/2} → 0.
- General condition: log(1/λ_n) = o(log ν_n).

At the end this packet has proper duration ℓ_e = λ/ν ≈ a² and shear a/ℓ_e ≈ ℓ_e^{−1/2}. So its shear flux is ~ K. This is the size of a short pulse or of an impulsive wave with shear in L². For locally regular backgrounds such waves are controlled (Luk–Rodnianski). So the open problem is not the local nonlinear interaction. It is the background between Σ and the end.

---

## 3. Amplification near the end

### 3.1 No amplification is guaranteed along one geodesic
**Proposition 2 (PROVED).** *If T ≤ K and ℐ ≤ K, then every Jacobi field orthogonal to ξ̇ satisfies |Y(s)| + |Y′(s) + P(s)Y(s)| ≤ e^{C(1+K)}(|Y(0)| + |Y′(0)|) for all s < T.*

*Proof.* Y″ = −P′Y (sign convention R = P′). Put Z = Y′+PY. Then Y′ = Z−PY and Z′ = PY′ = PZ−P²Y. The coefficients are bounded by C(1+|P|+|P|²), and ∫₀^T(1+|P|+|P|²) ≤ C(T + (Tℐ)^{1/2} + ℐ). Use Gronwall's inequality. ∎

So if (W) fails, there is an open set U with uniformly bounded Jacobi propagators on 99% of a seed ball. Focusing gives no contradiction.

### 3.2 The curvature concentration of [Eps] does not transfer to geodesics
[Eps], Theorem 1 gives a lower bound for s^{1/2}‖R‖_{L²} on balls of maximal slices with bounded volume ratio. This is a statement about the breakdown of a foliation. It gives no lower bound along geodesics:
- *Flat quotient:* incomplete, with curvature zero. The balls of radius s on the slices are collapsed, so the hypothesis of the theorem fails.
- *Kerr:* geodesics that reach the Cauchy horizon see bounded curvature.

So incompleteness alone guarantees neither curvature nor amplification. **PROVED by these two examples.**

A positive statement does hold. If ℐ(z) < ∞, then for each fixed c > 0 the rescaled primitive satisfies
 r∫_{T−r}^{T−cr}|P|² ds = o(r).
So, along the geodesic, the background is flat at scale r with relative size o(r^{1/2}). *Only geodesics that see an almost flat background need a perturbation.*

### 3.3 Perturbation at the end, evolved backward
Because of uniqueness, a perturbation can be prescribed on *any* Cauchy surface Σ_n of the development, also close to the end. Then one checks that its backward evolution to Σ lies in U. Blueshift to the future is redshift to the past.

**Theorem 3 (criterion; PROVED).** *Let d₀ ∈ 𝒟, let O be a seed ball, and let d_n → d₀. Suppose that there are r_n > 0, ν_n ≥ 1, θ_n > 0, constants c, C, a > 0, and sets O_n ⊂ O with μ(O_n) > ημ(O), such that for z ∈ O_n there is a segment of ξ_z of proper length a r_n/ν_n, with rescaled parameter y = ν_n s/r_n ∈ [0,a], on which*
 *R_ij = θ_nν_n²r_n⁻²(q_ij(y) + e_ij(y)), |q(0)| ≥ c, |q(y)−q(0)| ≤ c/4, |e| ≤ c/4 for the components i, j in one fixed parallel 2-plane.*
*If θ_n²ν_n/r_n → ∞, then (W at d₀) holds for O and every K.*

*Proof.* Let q̂ = q(0)/|q(0)|. The component of dP/dy along q̂ is ≥ θ_nν_nr_n⁻¹·c/2. A function with slope ≥ m on [0,a] has ∫₀^a|f|²dy ≥ m²a³/12, whatever its initial value. So ℐ ≥ (r_n/ν_n)(θ_nν_n/r_n)²c²a³/48 = c′θ_n²ν_n/r_n. ∎

Here θ is the relative size of the perturbation at scale r in the local regular frame. It may tend to 0. So the nonlinear problem is a *small-data* problem in the local frame. This does not contradict the limit of soft arguments in [Den] 5.2: one still needs a real construction with uniform estimates between Σ and the end. But the requirement "control until a fixed size" concerns ℐ, and not the geometry.

### 3.4 Theorem 4: the flat quotient
Let (N, γ) be a closed hyperbolic 3-manifold and M₀ = (0,∞)×N, g₀ = −dt²+t²γ. Choose the time orientation toward t = 0. Let d₀ be the data on t = 1. Every geodesic with nonzero momentum on N is future incomplete with ℐ = 0, and M₀ has no extension in class X ([Den], Theorem 3).

**Theorem 4 (PROVED given [AM], Theorem 8.1 and estimate (7.6)).** *For every neighborhood U of d₀ in the C^∞ topology, every seed ball O, every K, and every η < 1, there is a smooth vacuum datum d ∈ U with T_d < ∞ or ℐ_d > K, and in fact ℐ_d > K, on a subset of O of measure > ημ(O).*

*Input.* For n = 3 the deformation space of γ is trivial (Mostow). On trace-free divergence-free tensors the curl operator gives curl² = −∇²−3 ≥ 0. So the operator L = −∇²−2R̊ is −∇²−2 ≥ 1. The stability hypothesis of [AM] holds for every N, also when trace-free Codazzi tensors exist. In rescaled constant mean curvature variables (g, Σ), T = log t, [AM] (7.6) gives, for s > 5/2 and initial size ε ≤ ε₀(s) at time T_*,
 ‖g−γ‖_{H^s} + ‖Σ‖_{H^{s−1}} ≤ C_sε e^{−α(T−T_*)}, T ≥ T_*, α = α(N) > 0. (3.1)
The equations are autonomous in T, so the constants do not depend on T_*. This is the direction of increasing t, that is, the *past* in our orientation.

*Proof.*
1. **Perturbation at t_*.** U contains a ball in C^k for some k. Fix s ≥ k+5. Choose a nonzero trace-free divergence-free eigentensor σ of −∇² on (N, γ). It is real analytic. By the conformal method there are exact vacuum data with constant mean curvature at rescaled time T_* = log t_*, with g = γ + O(ε²) and trace-free part of K equal to εσ + O(ε²). The Lichnerowicz equation is solvable near γ, because its linearization is −8Δ + const with a positive constant. A further O(ε²) diffeomorphism gives the gauge of [AM].
2. **Evolve to t = 1.** By (3.1) the solution exists on [t_*, 1], and its data at t = 1 have distance ≤ Cε t_*^α from d₀ in H^s ⊂ C^k. For *fixed* ε this tends to 0 as t_* → 0. So d ∈ U for small t_*.
3. **Momenta are almost conserved.** Let g₄ = e^{2T}(−n²dT² + g_ij(dx^i+X^idT)(dx^j+X^jdT)). Unit timelike geodesics follow the Hamiltonian H = n(t²+g^{ij}p_ip_j)^{1/2} − X^ip_i in the time T. For g₀, |p|_γ is constant. By (3.1), |d|p|_γ/dT| ≤ Cεe^{−α(T−T_*)}(|p|_γ+1). The integral over T is ≤ Cε/α, also for T_* → −∞. So seeds in O arrive at t_* with |p|_γ ≤ B, B independent of t_*.
4. **Measure of the good seeds.** The map from phase points at t = 1 to phase points at t_* preserves dx dp exactly (Liouville). μ and dx dp are comparable on O. Let W¹ be the linearized Weyl tensor (rescaled) of the perturbation at t_*. Its electric part is E¹ = κσ with κ = ±1 (Gauss equation: 3κσ−2κσ), and its magnetic part is ±curl σ. For a unit vector ω put ℓ = n+ω and Q(x,ω) = (W¹(e_A, ℓ, e_B, ℓ))_{A,B ⊥ ω}. The part of Q from E¹ is even in ω, up to a common rotation convention, and the part from H¹ is odd. The even part is twice the trace-free part of σ on ω^⊥. If this vanished for all ω at x, σ(x) would be a multiple of γ, so σ(x) = 0. So Q ≢ 0. Q is real analytic on the unit sphere bundle, which is connected. So Q ≠ 0 almost everywhere. The bad set
 {|p|_γ ≤ B, and (|p|_γ ≤ c or |Q(x,p/|p|)| ≤ c)}
 has measure tending to 0 as c → 0. Choose c, *before* t_*, so that it is smaller than the amount allowed by η.
5. **Lower bound for ℐ.** For a good seed the boost at t_* is ν = |p|_γ/t_* + O(1) → ∞. In the metric t_*⁻²g₄ the geodesic, parametrized by y = νs/t_*, converges uniformly to a null geodesic with direction ℓ on a fixed interval [0,a]. The vectors E_A, which start as unit vectors orthogonal to n and ω, stay bounded and converge to parallel vectors along it. So
 R(E_A, ξ̇, E_B, ξ̇) = ν²t_*⁻²·ε·(Q_AB(y) + O(ε) + o(1)),
 and |Q(y)−Q(0)| ≤ c/8 for small a = a(c). Fix ε small relative to c. Now Theorem 3 applies with r = t_*, θ = ε:
 **ℐ ≥ c′ε²|p|_γ/t_*² → ∞ as t_* → 0.** ∎

The constants are chosen in the order k, s, c, a, ε, t_*.

**Remarks.**
- *Agreement with the linear theory.* A tensor mode has relative size χ(T) with χ″+2χ′+(β²+1)χ = 0, so χ ~ t^{−1±iβ} (t⁻¹log t is also present for β = 0). It grows toward t = 0. At size θ(t) it adds θ²|p|/t² to ℐ per unit of log t. So even a perturbation that *decays* like t^b, b ≤ 1, has ℐ_lin = ∞. **Stability of a background does not refute D.**
- *Uniqueness.* If the rescaled constant mean curvature data of d stay ε₀-close to (γ,0) for all t ∈ (0,1], then d = d₀ up to isometry. Proof: apply (3.1) from every t_*. The bound Cε₀t_*^α → 0. (PROVED given [AM].) So every other datum near d₀ leaves the neighborhood of the flat model toward the singularity.
- *What it says about [Den], Theorem 3.* That datum showed that ℐ < ∞ is possible without an extension. Theorem 4 shows that the property "ℐ ≤ K on most of a fixed seed ball" is not stable there. So this example does not separate D from censorship near d₀.
- *What it does not say.* An open set U close to d₀, with d₀ ∉ U, is not covered for all K. For fixed O and K, (W) holds only for open sets that contain d₀.

### 3.5 Exact Kerr
Let d₀ be two-ended subextremal Kerr data, a ≠ 0, and let O be a ball of seeds whose geodesics leave through the piece v = ∞ of the Cauchy horizon. (The other piece is treated from the other end.) Let κ > 0 be the surface gravity of the inner horizon.

**Proposition 6 (CONDITIONAL on (K-a) and (K-b)).** *(W at d₀) holds for O.*

*Construction.*
1. Take a pulse of fixed wavelength, supported on Σ near r ≈ v_n at the end, so that it occupies v_n ≤ v ≤ v_n+1. Its amplitude is θ_n = v_n^{−m}, with m large enough for the weighted C^k norms. Exact vacuum data with this pulse, unchanged for smaller r and equal to a nearby Kerr solution for larger r, come from localized deformation (Corvino–Schoen, Chruściel–Delay).
2. For v < v_n the solution is exactly Kerr, by the domain of dependence. So only the slab v_n ≤ v ≤ v_n+1 matters. After translation by v_n the slab is a *stationary regular* region, in ingoing coordinates, that contains r₋ in its closure. Nothing depends on n except the length of the asymptotic part.
3. A geodesic from O enters the slab with boost ν_n ≥ c e^{κv_n}. Theorem 3 with r = 1 gives ℐ ≥ c v_n^{−2m}e^{κv_n} → ∞.

*Named statements.*
- **(K-a)** In the translated slab the nonlinear solution exists down to the region r ≥ r₋ reached by O. It equals the linear solution up to O(θ_n^{1+b}), b > 0, in C², with polynomial losses in v_n at most. (Expected from Cauchy stability in the stationary part and weighted small-data estimates in the asymptotic part.)
- **(K-b)** For a suitable pulse the component of the linearized curvature that is quadratic in the ingoing direction is nonzero at r₋ for almost every angle and time in question. (Expected from geometric optics along ingoing principal null rays, with a small but fixed wavelength.)

I did not prove (K-a) and (K-b). The near-Kerr manuscripts cited in [Red] CLAIM a stronger result.

*Checks.* (i) The blueshift is exponential in v_n and the cost is polynomial. (ii) For extremal Kerr, ν_n is only a power of v_n. The construction then fails for large k with fixed wavelength. With wavelength ~ v_n the weighted norms cost only a ≤ δv_n^{−σ}, and (2.2) gives ℐ ~ v_n^{−2σ}·v_n²/v_n = v_n^{1−2σ} → 0 for σ > 1/2 (HEURISTIC). So degenerate horizons remain a separate problem, as in [Den], Section 6.

### 3.6 Compact causal past without recurrence
In the flat quotient, a wave of wavelength ~1 is blueshifted without bound because it stays in the shrinking space. Near a local naked singularity a packet that passes the vertex at distance ρ has width and wavelength λ ≲ ρ on Σ. If the background is scale invariant, A²ν ~ ρ^{−β} with a finite β. By (2.3) this beats only k < (1+β)/2 derivatives (HEURISTIC). So smooth packets do not work there. What can work is a growing mode of low order that is compatible with smooth data. For seeds that end at a regular horizon point with bounded blueshift, the criterion of Theorem 3 gives nothing.

---

## 4. From a positive fraction to almost every geodesic

I derived this step without use of the text in [Den].

**4.1 Closedness.** Let F(O,K) = {d : μ(O∩{J_d ≤ K}) ≥ (1−η)μ(O)}. If d_n ∈ F(O,K) and d_n → d, then by the reverse Fatou lemma μ(lim sup{J_{d_n} ≤ K}∩O) ≥ (1−η)μ(O). At such z, J_{d_n}(z) ≤ K for infinitely many n. Lower semicontinuity gives J_d(z) ≤ K. So F(O,K) is closed.
Lower semicontinuity of J: if T_d(z) > s₀, Theorem 1 gives ℐ^{s₀}_{d_n}(z) → ℐ^{s₀}_d(z) and lim inf T_{d_n} ≥ s₀. Let s₀ → T_d.

**4.2 Reduction.** (W) says that no F(O,K) contains a nonempty open set. For rational O and integer K these are countably many closed sets, so 𝒰 = ∪F(O,K) is meagre. If J_d < ∞ on a set of positive measure, then J_d ≤ K₁ on a set G of positive measure. A small rational ball O near a density point of G has μ(O∩G) ≥ (1−η)μ(O). So d ∈ 𝒰. Hence for all d outside a meagre set, J_d = ∞ almost everywhere.

**4.3 Censorship.** By Proposition 8 of [Rep] (checked in [Den], Section 2), an extension in class X gives a set of seeds of positive measure with J < ∞. So data with an extension are in a meagre set. For both time directions, take the union of two meagre sets.

**4.4 Verdict: no gap.** Points that need care:
- (W) must hold for *all* balls of a basis and all K. A statement for one ball is not enough.
- The fraction η can be fixed and arbitrarily small. The Lebesgue density step gives fractions near 1, so the threshold 1−η is always reached.
- *Fraction of incomplete geodesics.* Replace the condition by μ(O∩{T<∞, ℐ>K}) ≥ ημ(O∩{T<∞}). This is also sufficient. Proof: let F′ be defined with 1−η/2 in place of 1−η. If F′(O,K) contains an open set U, then for d ∈ U at least (1−η/2)μ(O) seeds are incomplete. So at least η(1−η/2)μ(O) > (η/2)μ(O) (η < 1) seeds have ℐ > K, which contradicts d ∈ F′. It is necessary as well, because D implies it.
- (W) is implied by a statement at a dense set of data. It is not implied by a statement at special data.

### 4.5 Theorem 5: data of finite regularity
Let 𝒟_k be the closure of the smooth data in the C^k topology (with the weighted seminorms ‖·‖_j, j ≤ k), inside the set of data with positive definite and complete metric. For k ≥ 4 the development, T, and ℐ are defined. Let D_k be the statement D for 𝒟_k.

**Theorem 5 (PROVED).** *D_{k+1} fails if D_k fails. D holds for smooth data if and only if D_k holds for all k ≥ 4, and this holds if and only if D_k holds for infinitely many k.*

*Proof.* 𝒟_k is an open subset of a closed subset of a Banach space, or a countable intersection of such sets, so Section 4.1 and 4.2 apply to it, with Theorem 1 for C⁴×C³. If D_k fails, F(O,K) contains a nonempty open set of 𝒟_k. Its intersection with 𝒟_{k+1} or with 𝒟 is open and nonempty, because smooth data are dense in 𝒟_k. So D_{k+1} and D fail. If D fails, F(O,K) contains a set {d′ ∈ 𝒟 : ‖d′−d‖_k < δ} for some k ≥ 4. F(O,K) is closed in 𝒟_k, so it contains the open δ-ball of 𝒟_k. So D_k fails. ∎

(For complete metrics on noncompact Σ, uniform closeness to a complete metric keeps completeness.)

*Use.* A perturbation may have finite regularity k, for example a conormal singularity on a hypersurface. But k must be arbitrarily large. ([Rep], file 丑, Theorem C, contains the direction "failure passes to finitely regular data", as quoted in [Den] 5.3. I did not check that text.)

---

## 5. Strongest theorem, first unproved line, consequences

### 5.1 What is proved
**Theorem 7 (PROVED; collects the above).**
(a) (W) implies strong cosmic censorship in class X.
(b) A perturbation that proves (W) near d produces its effect only in the last part of the geodesics (Theorem 1).
(c) (W at d₀) holds whenever d₀ admits perturbations with size θ_n at local scale r_n and boost ν_n, θ_n²ν_n/r_n → ∞, whose backward evolutions converge to d₀ (Theorem 3).
(d) The hypothesis of (c) holds at the compact flat quotient (Theorem 4, given [AM]).

### 5.2 First unproved line
> **(Transfer)** *For a dense set of d₀ ∈ 𝒟, every seed ball O with incomplete geodesics on which J_{d₀} is finite, and every k: there are a fixed positive fraction of O, regular regions at the end with θ_n²ν_n/r_n → ∞, and vacuum perturbations of relative size θ_n there, whose backward evolution to Σ exists and tends to 0 in C^k.*

By Theorem 3, (Transfer) implies D. It has two independent parts:
1. *Unbounded blueshift at bounded wavelength* on a positive fraction of O. Incompleteness does not give this (3.1, 3.2). It is false at one datum with bounded blueshift. So for such data another mechanism, or the density of other data, is needed.
2. *Uniform backward estimates* from the end to Σ. In Theorem 4 they come from [AM]. In Kerr they come from translation invariance. For a general background nothing is known.

### 5.3 What must be true
- Far case: along generators that see infinity, blueshift must beat every power of v on a positive fraction of the seeds, or horizons with slower blueshift must be non-generic.
- Near case: no open set of data has a singularity or horizon with bounded blueshift and finite ℐ. A stable extendible smooth self-similar vacuum solution refutes D and the conjecture. Theorem 4 does not reduce this risk, because its mechanism uses waves that remain in the collapsing space.
- Closed Σ with total collapse: Theorem 4 suggests that finite ℐ is unstable near flat quotients. The natural next statement is (W) for *all* U near d₀. This needs information on the solutions after they leave the neighborhood of the flat model.

### 5.4 What follows if (Transfer) is proved
D, and then strong cosmic censorship in class X for smooth vacuum data without symmetry.

### 5.5 Checks

| step | flat quotient | Kerr |
|---|---|---|
| Theorem 1 | ℐ^{s₀} is small near d₀ for fixed s₀. In Theorem 4 the effect is at t_* → 0. Consistent | the effect is at v_n → ∞. Consistent |
| Proposition 2 | Jacobi fields bounded, curvature 0 | bounded at d₀ |
| "incomplete ⇒ curvature large" | false | false |
| Theorem 3 | θ = ε, ν = \|p\|/t_*, r = t_* | θ = v_n^{−m}, ν = e^{κv_n}, r = 1 |
| "density of the property in every open set" | not proved | not proved here |

### 5.6 Points for a second reader
- Theorem 4, step 1: passage from the conformal data to the gauge of [AM]. Step 5: uniform convergence of the parallel frame for ν → ∞.
- I read the statements and the final energy argument in [AM]. I did not check the proofs there.
- (K-a) and (K-b).

---

## 6. Prior work

Brief search on 30 December 2026: three web queries, one arXiv query (22 records on Milne stability, titles only), and a text search for "Milne" and "Löbell" in the [Rep] snapshot.

| source | relation |
|---|---|
| [AM]; earlier Andersson–Moncrief result for 3+1 dimensions under a rigidity condition | the stability in the expanding direction, used here backward |
| [Rep], 庚.md, N.md (8b), 轮1-戊.md | linear modes t^{−1±i√(ν−1)} on the compact flat quotient and thresholds for contracting hyperbolic data; gluing of black holes into this model (N3.md). In the lines found by the search I saw no nonlinear statement like Theorem 4. The surrounding files were not read in full |
| arXiv:2301.00572 | conditional statement in the opposite direction: censorship ⇒ blow-up of a parallel curvature component (search summary) |
| Choquet-Bruhat; Huneau–Luk; Touati; Luk–Rodnianski | high-frequency and impulsive solutions; cited from general knowledge, no inextendibility result among them that I know |

I found no source that uses high-frequency perturbations to obtain inextendibility for general data. The search is too short for a novelty claim. An expert can regard Theorem 4 as a short consequence of [AM].

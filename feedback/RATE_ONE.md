# The number 1: blueshift rate on the past cone, smooth instability, and finite curvature energy (2026-12-30)

One author (AI), no second reader. Scripts and logs: `rate_one/round.py`, `cocycle.py`, `family.py`.
Labels: **PROVED** (argument here, from the named inputs, not refereed); **OUTLINE**; **CONDITIONAL**; **NUMERICAL** (double precision); **FORMAL** (rays and scaling); **CITED**; **OPEN**; **REFUTED**.
[E] = ESTABLISHED.md, [LL] = L2_L3.md, [TD] = TOP_DOWN.md, [Dir] = DIRECTION.md, [Tr] = TRANSFER_2P1.md, [Syn] = SYNTHESIS.md, [Lim] = LIMITS.md, [Dr] = DRIFT.md, [VV] = VACUUM_VERTEX.md, [Nos] = NOSYM_INSTABILITY.md, [Cat] = EXACT_CATALOGUE.md, [Int] = INTERIOR.md.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | The two thresholds were stated with **different numbers**: L2 with the rate κ_N of one ray, instability with κ_N minus the contraction rate of generators. The correct number for both is **κ\* = A(1−m₁)**, (1.3). In the round model κ\* = κ. After this correction the thresholds agree on N at packet level | PROVED for the exponents; packets to waves FORMAL (Section 1) |
| 0.2 | **Round model, rate > 1 is impossible.** At every first singular point ∫^∞e^{b}(1+b⁻)dt = ∞, b = t−γ. So liminf γ/t ≤ 1. No self-similarity, no visibility | PROVED (Theorem 1) |
| 0.3 | **Round model, dichotomy.** Let M = running maximum of b. (I) If liminf M/t = 0, one C^∞ change outside C, flat to infinite order at C and arbitrarily small, gives trapped spheres accumulating at O. (II) If M ≥ ct, all derivatives are bounded in a collar of C on a set of times of positive density | PROVED (Theorems 2, 3) from [Tr] and [Dr] |
| 0.4 | On an open set of bad smooth data only (II) occurs, with a locally uniform c | PROVED, from [Syn] Theorem C |
| 0.5 | **Without symmetry:** at an attracting generator with nonzero exponents, the past cone of a homothetic or echoing vertex is the *principal* solution of the Jacobi equation. So κ\* < 1 or κ\* = 1, never κ\* > 1; and the rate relative to the area is < 1 | PROVED, one step in OUTLINE (Theorem 4) |
| 0.6 | In vacuum, for a generator fixed by the homothety without rotation, the bound is much better: rate relative to area ≤ 3−2√2 = 0.172, and \|σ_P\|² ≤ ¼ (not ½). The constant is attained on a Kasner cone | PROVED given 0.5; attained: exact |
| 0.7 | **Why 1 is special.** On a homothetic solution p·K is conserved along null geodesics. So a ray that stays in a compact part of {K timelike} has rate **exactly 1**. The generators of N have p·K = 0, and only they can have another rate | PROVED (Proposition 5) |
| 0.8 | So branch "κ ≥ 1" is empty except for equality. **κ < 1 is not proved in general: κ = 1 stays open** | Section 4 |
| 0.9 | **L2 does not follow from κ < 1.** The low-frequency part is closed. First failing line: transport of high-frequency curvature along rays if only first derivatives of the metric are bounded | Section 3 |
| 0.10 | The dichotomy removes no assumed lemma completely. It removes radiation along N from L2 | Section 5 |

**Plain meaning.** Light that falls toward the singular point along its light cone gains frequency. If it gained frequency faster than the collapse shrinks lengths, smooth pulses would be amplified. We proved, in the round model, that it cannot gain faster in the long run: otherwise nearby rays would never leave the cone, and it would not be the light cone of that point. The case of exactly equal speed is not excluded, but then a smooth small pulse destroys the singularity. The other half of the hope, that a slow gain bounds the total curvature energy, is only partly true.

**Implication:** the instability half gives nothing new for typical vertices, and the energy half needs one more estimate. **Verdict: good for the structure (one number, one border), neutral for the conjecture.**

---

## 1. Definition of the rate

### 1.1 Without symmetry
η = generator of N, λ → 0⁻ affine at O (𝒟 → 0), 𝒟² = area element, τ = −log(−λ). For matter with the null energy condition, [VV] (1.1) reads
 (1.1) dn/dτ = n−n²−q, m = 1−n = −d log𝒟/dτ, q = ½|σ_P|² + matter flux ≥ 0, 0 ≤ n < 1.
Let s be the scale (proper distance to the end of P).

| rate | definition | meaning |
|---|---|---|
| κ_a(η), upper and lower | limsup, liminf of B/(−log𝒟), B of [Nos] | relative to the local area radius. κ_a = ⟨n⟩/(1−⟨n⟩) if B grows linearly and m stays away from 0 |
| κ_N(η) = A−1 | λ ~ s^A | relative to the scale. A = (1+κ_a)·D, D = d log𝒟/d log s |
| κ\*(η) | (1.3) | corrected for distortion |

- The *angular mean* is a mean over an invariant measure on N/Φ. The *maximum* is a supremum over such measures. In [Nos] (3.3) the trapping energy needs all angles, so the minimum of B enters for full spheres. For pulses in caps one generator is sufficient ([Dir] 1.4).
- Round model: κ_a = κ_N = κ\* = ⟨a_C⟩, a = μ/(1−μ). The order border is κ/(1−κ).

### 1.2 The corrected rate
Let Jacobi fields of N at η behave like |λ|^{m₁}, |λ|^{m₂}, m₁ ≥ m₂, m₁+m₂ = 2m. In the notation of [Dir] 1.1, 1−y_i = A·m_i. The largest direction exponent is 2−A−y₂ = 1−A(1−m₁). Define
 (1.3) **κ\* := A(1−m₁) = κ_N − (contraction rate of the fastest contracted direction of generators).**
For an attracting generator (y_i ≤ 0) the width exponent of [Dir] (1.3) is exactly **W = (1−κ\*)⁺**. Always W ≥ 1−κ\*.

### 1.3 Which rate enters where
- *(i) Smooth exterior pulses.* [Dir] (1.6): κ_N ≥ 1+|y₂|, that is **κ\* ≥ 1** (and y_i ≤ 0).
- *(ii) Failure of L2 by packets.* [LL] Proposition 3.5 has κ_N ≥ 1. This is a statement on one ray. The gap between (i) and (ii) is the interval 1 ≤ κ_N < 1+|y₂|, of length |y₂|.
> **Proposition 1 (the gap is closed on N) [exponents PROVED; packets FORMAL].** *Let η be attracting with κ\* < 1. A packet near η with normalized frequency N₀ at scale 1 leaves each fixed rescaled neighborhood of η after log time at most log N₀/(1−κ\*)+C. Until then its normalized frequency grows at most by N₀^{(κ_N−1)⁺/(1−κ\*)}. So for smooth data the packets near η carry normalized energy that tends to 0 at scale s → 0.*

*Proof.* The direction spread in the contracted direction is at least 1/N₀ (uncertainty, widths ≤ 1), and it grows like s^{−(1−κ\*)}. The second claim is s^{1−κ_N} at the exit. A packet present at scale s has N₀ ≥ c·s^{−(1−κ\*)}. Its energy gain is a fixed power of N₀, and smooth data give O(N₀^{−j}) for every j. ∎
- **So the number in both thresholds is κ\*.** In [LL] 3.6 the words "β ≥ 1 in the mean" are correct as a necessary condition, but not sharp on N.
- *Kasner (−1,2,2)/3, equator:* A = 5/3, m₁ = 6/5, κ_N = 2/3, κ_a = 1/9, **κ\* = −1/3**. In vacuum m₁ ≥ 1 at every nonrotating fixed generator, since m₁(1−m₁)+m₂(1−m₂) = 0. So κ\* ≤ 0. This is [Dir] Theorem 2 in one line.
- *Not on N:* rays that stay inside P. See 3.3.

---

## 2. Round model

Notation of [Tr]: C, t = −log r_C, γ = ∫a_C, b = t−γ, M(t) = max_{t′≤t}b, normalized b(0) = 0, b⁻ = max(−b,0). a_C ≤ A₀ always (NOLIMIT.md 3.1).

### 2.1 Rate above 1 is impossible
> **Theorem 1 [PROVED; inputs: NOLIMIT.md 3.1, [Lim] Lemma 1].** *At every first singular point O at the center*
>  (2.1) **∫^∞ e^{b(t)}(1+b⁻(t))dt = ∞.**
> *So limsup_t(b(t)+(1+ε)log t) = ∞ for each ε > 0, and liminf γ/t ≤ 1. Nakedness is not assumed.*

*Proof.* Suppose the integral is finite. b is Lipschitz, so b is bounded above. Take an ingoing ray v = V−δ, σ = log(r/r_C) < 0. [Lim] Lemma 1 (iii) with d = |σ| gives, along the ray and for |σ| ≤ d₀,
 D log|σ| = 1−a_C+e, |e| ≤ C|σ|log(1/|σ|).
Let σ₀ be the value at the start time t₀. As long as ∫|e| ≤ 1, e^{−1}|σ₀|e^{b(t)−b(t₀)} ≤ |σ| ≤ e|σ₀|e^{b(t)−b(t₀)}. Hence
 ∫|e|dt ≤ C|σ₀|(1+log(1/|σ₀|))∫e^{b}(1+b⁻)dt,
with C dependent on t₀. For small δ this is < 1. So the bound holds for all t, and σ stays bounded while r_C → 0. But the ray v < V arrives at the regular center before O, that is at a finite t, where σ = −∞. Contradiction. If b ≤ −(1+ε)log t for all late t, the integrand is ≤ Ct^{−1−ε}log t and the integral is finite. ∎

- **Geometric form.** On C, dλ/r_C² = const·e^{b}dt. So up to the factor 1+b⁻, (2.1) is ∫dλ/𝒟² = ∞. This is the definition of the **principal solution** of 𝒟″+Q𝒟 = 0 at O (Hartman). *The past cone of a point is the limit of cones that focus just before the point. Such limits are principal solutions.* Constant q shows it: 𝒟 = |λ|^m with m(1−m) = q has two solutions, with rates κ and 1/κ. The past cone is the one with κ ≤ 1, and **1 is the double root q = ¼**, the Kneser constant of [Dir] Proposition 3.
- *Limit:* limsup γ/t > 1 is not excluded. Theorem 1 concerns long-time means only.

### 2.2 Branch (I): smooth instability
> **Theorem 2 [PROVED; input [Tr] Theorem A, proof].** *Let f ∈ P be smooth and liminf M(t)/t = 0. (a) For every n > 0 and λ ≠ 0, f+λ(v−V)₊ⁿχ has trapped spheres accumulating at O. (b) There is g ∈ C^∞, g = 0 for v ≤ V, such that for every λ ≠ 0 the datum f+λg has trapped spheres accumulating at O.*
> *Conversely, if M ≥ ct at late times, criterion (4.1) of [Tr] fails for n > A₀/c. Under a uniform gap b(t)−b(t′) ≥ c(t−t′)−C₁, no small smooth exterior change makes a trapped sphere in a fixed collar.*

*Proof.* (a) γ ≥ t−M gives γ−nM−(4n+½)log(2+t) ≥ t−(n+1)M−C log t, unbounded along a sequence. Use [Tr] Theorem A.
(b) Let T_j → ∞ with M(T_j) = ε_jT_j, ε_j → 0, v_j = c₀e^{−M(T_j)}T_j^{−4}, η a bump on [½,1], and g = Σ_jT_je^{−γ(T_j)}η((v−V)/v_j). The C^m norm of term j is ≤ C_mT_j^{1+4m}e^{−T_j+(m+1)ε_jT_j} → 0. Pass to a sparse subsequence with disjoint supports. Then g ∈ C^∞. The mean square of λg on [0,v_j] is ≥ c|λ|T_je^{−γ(T_j)}. The proof of [Tr] Theorem A shows that without a trapped sphere it is ≤ CT_j^{1/2}e^{−γ(T_j)}, (4.2) there. Contradiction for large j. Converse: γ ≤ A₀t, and [Tr] Theorem B with n large. ∎

- **"Smooth" is C^∞ here.** The amplification is not at a fixed order: a pulse of width v_j has amplitude v_j^{N_j} with N_j → ∞, and it is still amplified to size one. For κ slightly below 1 the statement is C^k with k < κ/(1−κ), and it is sharp in the collar.
- One g depends on the datum f. (a) uses a direction that depends on V only, for each finite order.
- (b) improves [Lim] Theorem 7: its hypotheses (A1), (A3), (A4) are not needed.

### 2.3 Branch (II)
> **Theorem 3 [PROVED; inputs [Dr] Theorems 1, 2, [Syn] Theorem C].** *(a) If M ≥ ct−o(t), c > 0, there are arbitrarily late times t with D_{c/2}(t) = 0. At these times all derivatives ∂_σ^jθ, j ≤ m, are bounded by constants that depend on (c,m) only, on a collar of fixed width on both sides of C. (b) Let 𝒪 be an open set of untrapped singular data in the C^∞ topology. Then each f ∈ 𝒪 satisfies M(t) ≥ t/(k+1)−C log t, with k = order of a C^k ball around f in 𝒪. So 𝒪 contains no datum of branch (I), and c is locally uniform.*

*Proof.* (a) limsup(b−ct/2) = ∞ gives records of b−ct/2, where D_{c/2} = 0. (b) is [Syn] Theorem C (i). ∎
**This is the exact form of the owner's dichotomy in the round model: for an open bad set, only the branch with bounded curvature near C is possible.**
- *What it does not give:* bounds away from C. Rays inside P that never came from the collar, and limits with a singular center, are not controlled ((K2), (K3) of GROWTH_B.md 2.2). For these, only first derivatives are known to be compact (NODUST.md). In spherical symmetry the curvature contains only first derivatives of φ, so this is a bound of L² type, and the curvature energy is of L⁴ type.

### 2.4 Is κ < 1 automatic in the round model?

| class | result | level |
|---|---|---|
| self-similar, smooth, regular center | κ = K < 1 | known (COUNTING.md) |
| echoing | κ ≤ 1 | PROVED (Theorem 1; [Dir] Theorem 1) |
| echoing, κ = 1 | not excluded. It is removed by Theorem 2 for generic data. See 2.4.1 | – |
| any first singular point | liminf γ/t ≤ 1 | PROVED |
| any, κ < 1 strictly | **OPEN** | – |

2.4.1 *An echoing cone with κ = 1* [PROVED for echoing solutions that are C³ across C]. On ingoing rays near C, σ = e^{b}z gives z′ = −½e^{b}[(1−a_C)²+(1+a_C)(θ_C²−a_C)]z²+O(z³), b periodic. Let G be the integral over a period of the positive factor times the bracket. Inner rays must leave, so G ≥ 0. If G > 0, exterior rays satisfy σ ~ 1/t → 0. So r → 0 at the *same* retarded time on a whole interval v ∈ [V,V+δ). Then O is not an isolated point of the boundary r = 0, and it has no regular future cone. So **a visible echoing vertex with a regular future cone has κ < 1, or κ = 1 and G = 0.**
2.4.2 *The scenario for κ = 1 without symmetry in time:* cone data that drift to the static state μ = ½ (a = 1), or visit echoing solutions of higher and higher number. [Dr] 3.4.2 and GROWTH_B.md 2.5 leave it open. Every smooth datum of this type is in branch (I) or has M linear along all late times.
2.4.3 *Steady data.* By [Lim] Theorem 3 constant cone data with 0 < K < 1 always trap. This does not cover K = 1.
2.4.4 *Numerical fact:* on the echoing solutions 2 to 5, **a_C < 1 at every time**, not only in the mean (Section 6). So b is increasing. I know no proof. CONJECTURE: μ_C < ½ at all late times for echoing solutions with a regular center.

---

## 3. From rate < 1 to L2 without symmetry

### 3.1 What is closed: low frequency
> **Proposition 2 [PROVED].** *Let windows have strain ≤ A at scale σ, maximal slices, volume ≤ Vσ⁴, and spatial charts of size σ with |g−δ| ≤ ½, σ|∂g| ≤ Λ. Let P_{≤M} be mollification at length σ/M in these charts. Then ∫∫|P_{≤M}B|² ≤ C(Λ)M²A²V. So L2 (in the form (L2′) of [LL]) is equivalent to: for one M, liminf over windows of ∫∫|P_{>M}B|² is finite.*

*Proof.* B = curl k. Move the derivative to the mollifier: |P_{≤M}B| ≤ C(M+Λ)A/σ². The equivalence follows from [LL] Theorem 3.1. ∎
So a failure of L2 at bounded strain is a flow of magnetic curvature to normalized frequency → ∞. Low-frequency radiation is harmless.

### 3.2 Radiation along N
At packet level it is closed by Proposition 1 and Theorem 4, apart from κ\* = 1.

### 3.3 Radiation that stays inside P
> **Proposition 5 [PROVED].** *Let L_Kg = 2g on P. Along each null geodesic p·K is constant. If a future null geodesic stays in a compact subset 𝒬 of the rescaled region {K timelike} up to O, then C⁻¹ ≤ sω/|p·K| ≤ C. So its rate is exactly 1.*

*Proof.* p^a∇_a(p·K) = ½(L_Kg)(p,p) = g(p,p) = 0. On 𝒬, K/s is timelike with bounded components in the frame of T, so −p·K is comparable to sω. ∎
- So on such rays the normalized frequency is bounded above and below. **They do not send curvature to normalized frequency → ∞, so on an exactly homothetic background they do not violate L2.** They are exactly on the border.
- For linear waves the same holds beyond packets [OUTLINE]: K is a conformal Killing field, a homothetic vacuum background has R = 0, and Kψ solves □(Kψ) = 0 if □ψ = 0. The K-energies of ψ and Kψ are conserved up to flux through N, which has a good sign. So the mean of (p·K)² does not grow. The estimate degenerates at N, where K is null or spacelike.
- A trapped ray would give an *instability*: photon number conservation gives relative wave amplitude ~ s^{−1}, reduced by half the sum of the positive exponents of the trapped set [FORMAL]. These are perturbations of bounded normalized frequency, so smooth. So also inside P the border value goes with smooth growth.
- *Do trapped rays exist?* No in: echoing solution 1 ([Int] Theorem 1, computer-assisted); solutions 2, 3 (ROUTE_NEAR.md 1.5, NUMERICAL); ten self-similar round interiors, K from 0.1 to 0.995 (Section 6, NUMERICAL); Kasner [PROVED: the momentum c is constant and x(t) has a limit x₀. The sections of P shrink to x = 0, so x₀ = 0 and the ray is on N]. In general OPEN.
- In the echoing case p·K does not exist, and the rate of a trapped ray can be different from 1.

### 3.4 What "wave-packet level" leaves out

| omitted part | status |
|---|---|
| low normalized frequency | closed (Proposition 2) |
| rays near N, κ\* < 1 | closed for packets on a fixed homothetic or echoing background |
| rays trapped in P, homothetic background | border rate 1, frequency bounded (Proposition 5) |
| interior sources | none in vacuum: div Q = 0. What acts as a source is the interaction, next line |
| **transport of high-frequency curvature on the actual metric** | **first failing line** |

> **First failing line of L2 [OPEN].** *Let strain ≤ A/s. Then P_{>M}B at scale s is controlled by its value at earlier scales transported along null geodesics, with an error that is summable over log scales.*

If only first derivatives are bounded, null geodesics need not be unique, the commutator of P_{>M} with the wave operator has size (strain)·|R|, with no small factor, and Theorem 4 needs a C² cone and C¹ curvature bounds along it. This is the same estimate as L3 for general limits ([LL] 4.6). **So the statement "κ < 1 on almost every generator implies L2" is not proved.** It is also not sufficient as stated, since it says nothing on rays inside P.

3.5 **No uniform constant.** Along echoing solutions 2 to 5 the energy per log scale grows with κ (Section 6: 12, 33, 86, 150 at κ = 0.661, 0.768, 0.825, 0.859). So a bound K in L2 must depend on 1−κ and seems to diverge as κ → 1.

---

## 4. Is κ < 1 automatic without symmetry?

> **Theorem 4 (N is principal) [PROVED; step 3 in OUTLINE].** *Let O be a homothetic or echoing vertex as in [Dir] Theorem 1 (P = I⁻(γ), N = ∂P of class C², metric C³ up to N, compact rescaled geometry), with the null energy condition. Let η be a generator fixed or periodic modulo Φ, attracting (y₁ < 0), and let the Jacobi equation along η have no zero exponent, in the variable j = |λ|^{−1/2}J. Then N is at η the principal solution: both Jacobi exponents satisfy m_i > ½. So*
>  (4.1) y_i < (2−A)/2, **⟨n⟩ < ½, κ_a < 1, and κ\* ≤ 1.**

*Proof.*
1. η lies on the achronal set N, so it has no conjugate points. In τ, j″ = (¼−S)j with S periodic and symmetric. The system is symplectic, so its exponents are ±ν₁, ±ν₂, ν_i > 0. The limit U₊ of solutions that vanish at λ₀ → 0⁻ exists and spans the plane of solutions with exponents −ν_i (Green 1958; Eberlein 1973; Freire–Mañé 1982; from memory). For it m_i = ½+ν_i. The limit U₋ from the other end has m_i = ½−ν_i. Regularity of N gives U₋ ≤ U_N ≤ U₊.
2. As in [Dir] Theorem 1, points p_j ∈ P near η are joined to γ by null geodesics ζ_j in ∂I⁻(γ(σ_j)). They stay near η up to an exit scale s_j → 0. Rescale by Φ so that the exit is at scale 1. Limits ζ_∞ start on γ and stay near η for all larger scales, without a point conjugate to the vertex. So the second fundamental form of the cone along ζ_∞ is strictly larger than the solution U₋ along ζ_∞. By compactness the tangent planes of the cones at the exit are uniformly transversal to the unstable plane U₋.
3. Transport back to scale 1 near η. Planes transversal to U₋ converge to U₊. The generator labels expand in this direction, since the principal exponents y_i^{(+)} ≤ y_i < 0. So pieces of the cones of uniform size converge in C¹ in phase space to the local invariant manifold of η with tangent U₊ (inclination lemma; not written in detail). All sheets have the same limit, so crossings of sheets do no harm. The cones converge to N, so U_N = U₊.
4. m_i = ½+ν_i gives ⟨n⟩ = ½−½(ν₁+ν₂) < ½. If κ\* > 1, all five exponents of [Dir] (1.2) are negative: y_i < 0; the largest direction exponent is 2−A−y₂ = 1−κ\* < 0; and 2−A = (1−κ\*)+y₂ < 0. [Dir] Theorem 1 excludes this. ∎

- *Repelling generators* (y₁ > 0): pieces of cones shrink, and step 3 fails. They have measure zero in the homothetic case with finitely many fixed generators, and they do not matter for smooth pulses, since W ≥ y₁ > 0.
- *Why principality is natural:* U₊ is the solution that spreads generators least toward the past. This is the no-symmetry form of (2.1).

> **Corollary (vacuum, nonrotating fixed generator) [PROVED, given principality].** *m_i = ½+ν_i with ν₁²+ν₂² = ½. So*
>  (4.2) **n ≤ (2−√2)/4 = 0.1464, κ_a ≤ 3−2√2 = 0.1716, ½|σ_P|² = n−n² ≤ 1/8.**

*Proof.* The tidal matrix is trace-free, so Σm_i(1−m_i) = 0. With ν_i ≥ 0, ν₁+ν₂ ≥ (ν₁²+ν₂²)^{1/2} = 1/√2. ∎
- *Attained:* Kasner with u = √2, axis of p₂ (one ν_i = 0, limit case). This is also the parameter at which the cone has a logarithm ([Cat] Proposition 7).
- *Check on all Kasner cones:* cones from vertices that tend to O have m_i = max(p_i, 1+p_k−p_i)/(1+p_k) on the axis of p_k, the principal value, in each case (Section 6). The two regimes R > 2 and R < 2 of [Cat] Proposition 7 are exactly the two cases of this maximum.
- **(4.2) is false for echoing generators and for rotating ones.** Matrix samples with a time-dependent trace-free tidal field reach ⟨n⟩ = 0.49. So in the general vacuum case the bound is κ_a < 1 only, and the constant cannot be improved by linear algebra on one generator.

**Answers for task 4.**
1. *κ > 1:* impossible (Theorem 1 round; Theorem 4 at attracting hyperbolic generators). Visibility is not used.
2. *κ < 1:* PROVED for κ_a under the hypotheses of Theorem 4, and with a large margin for (4.2). For κ\*: PROVED at nonrotating fixed vacuum generators (κ\* ≤ 0). In general the equality κ\* = 1 (a zero exponent) is not excluded.
3. *Consequence if equality is excluded:* no smooth pulse aimed along N is amplified, so branch (i) is empty for exact vertices. L2 is then **not** a consequence for general vertices. For exact homothetic or echoing vertices with compact smooth P∪N (modulo Φ), L2 is trivial: the energy per log scale is one finite number.
4. *Visibility* enters only in 2.4.1, to exclude κ = 1 with G > 0.

---

## 5. Effect on the chain of proof

**5.1 Vertices with bounded rescaled geometry** ((B) of [VV] 4.2, exact ones included). L2 and L3 hold trivially, and limits exist. The dichotomy is not needed. The chain is: limits → not flat → no trapped sphere → **L4**. If κ\* = 1 could occur, exterior smooth pulses would give the instability directly. So the dichotomy proves L4 in the class where κ\* = 1 [FORMAL without symmetry; PROVED in the round model by Theorem 2]. That class is probably empty.

**5.2 General vertices.** Replace L2 in [TD] T-W1 by the weaker lemma:
> **(L2⁎)** *For a nonmeagre set of bad data there are M, K and windows σ_j → 0 on one visible P, noncollapsed with bounded strain, with ∫∫|P_{>M}B|² ≤ K_R over [σ_j/2,σ_j]×B_{Rσ_j}.*

Then: (L2⁎) ⇒ (Proposition 2, [LL] 3.1) L2 ⇒ with **L3** a compact state space and nonflat limits ⇒ with L1 and **L4** a contradiction. T-W1 needs the limsup form, and I have no weaker substitute.

**5.3 Is a lemma removed?** No. L1, L3, and L4 are unchanged. From L2, two cases are removed: low frequency (proved) and radiation along N (packets, exact backgrounds). In the round model the whole dichotomy is a theorem near C, and the remaining open statement there is the exit lemma (L4), as before.

**5.4 "We can use the number 1"**: yes in one direction. For open bad sets branch (I) is impossible, so a uniform gap is free information. This is Theorem 3 (b). It has no proved analog without symmetry, since Theorem 2 has none: the missing input is existence of the solution in the collar with loss rate below κ\* ((Q_ℓ) of [Nos], now with threshold κ\*).

---

## 6. Numerical checks

**6.1 Echoing solutions** (`round.log`; solutions from `ladder/`; double precision; number 5 has no independent confirmation). Energies are per unit of log scale, on outgoing cones up to C: E₁ = ⟨∫₀¹μ²x⁻²dx⟩ (mass part), E₂ = ⟨∫₀¹θ⁴x⁻²dx⟩ (outgoing field part).

| no. | period | κ = ⟨a_C⟩ | max a_C | min a_C | κ/(1−κ) | E₁ | E₂ |
|---|---|---|---|---|---|---|---|
| 2 | 7.6963 | 0.6610 | 0.9132 | 0.334 | 1.95 | 1.62 | 12.2 |
| 3 | 11.3250 | 0.7677 | 0.9915 | 0.334 | 3.30 | 4.44 | 32.7 |
| 4 | 15.0115 | 0.8245 | 0.9987 | 0.333 | 4.70 | 11.9 | 86.4 |
| 5 | 18.7316 | 0.8594 | 0.9999 | 0.333 | 6.11 | 20.8 | 150 |

b increases on every period. Solution 1 (κ = 0.386) is taken from earlier files. The maximum tends to 1: the approach to the static state.

**6.2 Trapped rays in self-similar round interiors.** With Ψ = −K·K/r², a trapped nonradial ray needs a critical point of Ψ in {K timelike}. For K = 0.1, 1/3, 0.576, 0.697, 0.8, 0.9, 0.95, 0.98, 0.99, 0.995 the maximum of d log Ψ/d log x on the sampled interior is −2.002 (at the center end). So Ψ is strictly monotone and no ray is trapped.

**6.3 Jacobi systems with trace-free tidal field** (`cocycle.log`; many frequencies, amplitudes over a factor 40; 108 disconjugate hyperbolic samples of 1500, then random ascent). Largest ⟨n⟩: 0.160 random, **0.494** after ascent, 0.487 with a fixed shear axis. No value ≥ ½. This follows [E] 7.1: the random search alone suggests a false margin.

**6.4 Family F(ε,c)** (`family.log`). Cones with vertex on the center, followed to e^{11} times the scale of the vertex. Rays close to the attracting circle, window log s ∈ [9,11], found by bisection:

| ε | c | κ_N (two azimuths) | n (two azimuths) |
|---|---|---|---|
| 0 | 0 | 0.634, 0.634 | 0.0956, 0.0956 |
| 0.3 | 0 | 0.639, 0.639 | 0.0964, 0.0963 |
| 1 | 0 | 0.666, 0.666 | 0.1002, 0.1002 |
| 2 | 0 | 0.689, 0.689 | 0.1027, 0.1027 |
| 1 | 0.02 | 0.666, 0.673 | 0.099, 0.102 |
| 0.3 | 0.05 | 0.633, 0.637 | 0.101, 0.094 |
| 1 | 0.1 | 0.666, 0.701 | 0.094, 0.107 |
| 1 | 0.3 | 0.663, 0.774 | 0.081, 0.123 |

The exact values for (0,0) are 2/3 and 1/10. The window has not converged: the correction decays like s^{−1/3} at (0,0), so the error is about 5%. For c ≠ 0 the values are means over one short window, not limits. No ray has a conjugate point. **All values are below 1 and below the bound 0.146 for n.** For ε = 3 the ray clock fails (log s is not monotone), and no value was obtained.

For exact homothetic members the energy per log scale is constant by scaling, and finite where the metric is analytic on P∪N. No computation is needed for that.

---

## 7. Strongest theorem, first unproved line

**Strongest statement.** Round model, Theorems 1 to 3: *at every first singular point the mean blueshift rate has lower limit at most 1. Either the running maximum of t−γ is sublinear along a sequence, and then one arbitrarily small C^∞ exterior change produces trapped spheres at O; or it is linear, and then all derivatives are bounded near the past cone on a set of times of positive density. An open set of bad data contains only the second type.* Without symmetry: Theorem 4 and (4.2).

**First unproved lines.**
1. *For L2:* the transport statement in 3.4. *What must be true for it:* a parametrix for the curvature equation on metrics with bounded first derivatives and L² curvature, with an error that is small at high normalized frequency. *What follows:* (L2⁎) for P in which all rays leave high normalized frequency, so L2 up to the border case.
2. *For κ < 1:* exclusion of zero exponents. Round: no first singular point has cone data that approach the static state a = 1 in the mean. *What must be true:* a use of the regular center, since the static state satisfies all bounds on C. *What follows:* a uniform gap for each datum, and compactness near C without genericity.
3. *For the instability half without symmetry:* (Q_ℓ) in the collar at κ\* = 1.

**Proposed changes to other files (not edited by me).**
- [E] 5.7: the border number is κ\* = κ_N − (contraction rate); rate > 1 is excluded; equality is open.
- [LL] 3.6: on N replace β ≥ 1 by κ\* ≥ 1; inside P, homothetic, the rate of trapped rays is exactly 1.
- [Dir] 1.3, check: "y_j = p_j−p_k" is correct on the axis of p_k only if 2p_j ≤ 1+p_k. Otherwise y_j = 1−p_j. For the poles of (−1,2,2)/3 this gives y = 1/3 and not 1. The set of the five exponents does not change.
- [Dir] Proposition 3 is sharp for general generators. For nonrotating fixed vacuum generators the constant is 1/8 for ½|σ_P|².

## 8. Prior work
Searched 30 December 2026: five web queries (blueshift bounds on past cones; Green bundles for null geodesics; one query naming Zenodo, GitHub, Hexagon, and Physics Commons; one aimed at Zenodo; Green bundles for convex Hamiltonians), one GitHub repository query (0 hits). The Zenodo interface refused access. The arXiv query returned nothing. Hexagon and Physics Commons were not searched directly. This is a weak search.
- *Related, search extracts only:* Singh [2402.00062](https://arxiv.org/abs/2402.00062) and [2210.11325](https://arxiv.org/abs/2210.11325) (blueshift against regularity on self-similar interiors); Zheng [2605.16235](https://arxiv.org/abs/2605.16235); Cicortas–Kehle [2412.09540](https://arxiv.org/abs/2412.09540); [2606.18434](https://arxiv.org/abs/2606.18434) (Green bundles for magnetic flows).
- *Classical:* principal solutions (Hartman; Reid), Green bundles, conservation of p·K. In 2+1 dimensions the lower bound of the rate is 2 (2605.19143, as read in [Tr]), so (2.1) is false there. The proof stops at the bound of e [FORMAL]: in 2+1 dimensions the rate depends on (1−m)/r², which can change by order one at a small relative distance |σ|. In 3+1 it depends on 2m/r, which changes by O(|σ|log(1/|σ|)). So Theorem 1 is a property of 3+1 dimensions.
- *Not found:* Theorem 1, Theorem 4, (4.2). **No claim of novelty.**

## 9. Points for a second reader
1. Theorem 1: [Lim] Lemma 1 (iii) with d = |σ(t)| along the ray, and constants that depend on A₀ only.
2. Theorem 2 (b): the constant in [Tr] (4.2) for the perturbed datum. It depends on f+λg, not on j.
3. Theorem 4, step 3: the inclination lemma for a contact flow with possibly nonzero transversal exponent, and C² convergence of the cones. Step 1 is cited from memory.
4. Proposition 1 and all uses of packets.
5. 2.4.1: the expansion to second order in σ, and the sign of the exterior motion.

# Reduction of the full strong cosmic censorship conjecture (vacuum, no symmetry)

30 December 2026. One author (AI), no second reader.

Labels:
- PROVED: the full argument is here, given the cited inputs.
- CITED [R]: I read the statement in the source. CITED [A]: abstract, record page, or secondary source only.
- CLAIMED: a public manuscript that is not refereed. I did not check its proof.
- CONJECTURE, OPEN, HEURISTIC: as usual.

## 0. Result in short

1. **Exact reduction (Theorem 1, PROVED).** In Christodoulou's class, future strong censorship is *equivalent* to three statements. Each one says that a certain type of boundary contact is non-generic:
   - **S1**: contact along a spacelike tangent plane;
   - **S2**: contact along a null tangent plane, with a causal past that is relatively compact on the initial slice;
   - **S3**: contact along a null tangent plane, with an unbounded causal past.

   No classification of singularities is needed. A singularity that admits no extension needs no statement.
2. **Restriction to incomplete data (Theorem 2, PROVED).** It suffices to test S1 to S3 on the interior of the set of geodesically incomplete data.
3. **Dense implies residual (Theorem 3).** PROVED in the C² class. In Christodoulou's class it depends on one CLAIMED estimate.
4. **Attack on S1 (Theorem 4 and Corollary 5, PROVED).** S1 is true, for *every* datum, in the smaller extension class C⁰ ∩ W^{3,2}_loc. In Christodoulou's class, a spacelike contact forces an unbounded transfer to high frequency at almost every contact point. The first failing line is small-data regularity at the level g ∈ H¹ (Section 6.5).
5. **Attack on S2 (Theorem 6).** Smooth horizon pieces with closed generators, including the example of ROUND6_VACUUM.md 60, are non-generic. PROVED given two cited theorems.
6. **S1, S2, and S3 are all open.** S2 can be false: a stable smooth vacuum naked singularity would refute the conjecture.

**Prior work warning.** A public repository, github.com/SRestia/strong-cosmic-censorship (30 December 2026, AI-generated notes in Chinese, not refereed), contains much of this program. It has the Baire reduction with closed tests, the split "compact past / visible from an end", and a version of Theorem 4 that is stronger than mine (Section 7). I found it after I had derived Theorem 4. I make no priority claim for items 3 and 4. I did not find Theorem 1 as an equivalence with three types, Theorem 2, or Theorem 6 in the same form. The search has limits (Section 7.3).

---

## 1. Formulation

### 1.1 Data
Σ is a smooth connected 3-manifold. It is either closed, or it has finitely many asymptotically flat ends. 𝒟(Σ) is the set of smooth vacuum data d = (h, K), Λ = 0, with h complete.
- Closed Σ: the C^∞ topology.
- Asymptotically flat Σ: a weighted C^∞ topology, for example seminorms sup ρ^{1+j}|∇^j(h−h₀)| and sup ρ^{2+j}|∇^j(K−K₀)|, as in the near-Kerr manuscript [K1].

𝒟(Σ) is a G_δ subset of a Fréchet space, so it is a Baire space. (M_d, g_d) is the smooth maximal globally hyperbolic development.

### 1.2 Genericity
"Generic" = the exceptional set is meagre in 𝒟(Σ). The topology matters:
- Zenodo 25630230 (CLAIMED [A]) states that data with smooth extensions through a Taub-type horizon are *dense* near data without Killing initial data for smooth convergence on compact sets (noncompact Σ), and in W^{2,q}×W^{1,q}, q < 3/2. They are meagre for smooth convergence in all cases.
- So "open and dense" is false in weak topologies. In the smooth topology, ROUND6_VACUUM.md 60 shows that "every datum in a neighborhood" is false near the Kasner solution (2,−1,2)/3.

### 1.3 Extension class
**Class X (Christodoulou).** A future extension of M_d is a smooth isometric embedding onto a proper open subset of a connected smooth Hausdorff 4-manifold M̃, with a time-orientation and a continuous Lorentzian metric g̃ whose Christoffel symbols are in L²_loc. A future timelike C¹ curve c:[0,1]→M̃ has c([0,1)) ⊂ M and c(1) ∈ ∂M. No equation is imposed outside M. (Definition 1.1 of [K1], [R].)

- The class C⁰ is too large: Dafermos–Luk (arXiv:1710.01722) prove C⁰ stability of the Kerr Cauchy horizon, given interior data that approach Kerr. With exterior stability the C⁰ form is false near Kerr.
- Let **E** ⊂ 𝒟(Σ) be the set of data with an extension in class X. **SCC_X: E is meagre.**
- The past direction follows by the homeomorphism (h, K) → (h, −K).

---

## 2. Facts about every extension

### 2.1 Exit chart
**Lemma 2.1 (CITED [R], [K1] Lemmas 3.1, 3.2; related: Sbierski arXiv:2208.07752 Prop. 2.3).** For an extension in class X (continuity of g̃ suffices) there is a chart (s, z) ∈ ℝ×ℝ³, a ball D, and a Lipschitz function f: D → ℝ such that {−d₀ ≤ s < f(z)} ⊂ M, (f(z), z) ∈ ∂M, the bottom lies in I⁺(Σ), and vectors (1, η) with |η| < c are timelike.

The proof uses one principle, which I call (H) here: *a homotopy of causal curves with fixed endpoints in M that starts in M stays in M*. This holds because causal diamonds of M are compact.

**Lemma 2.2 (PROVED).** Let f be differentiable at z₀, and let q = (f(z₀), z₀). The tangent plane of the graph at q is spacelike or null for g̃(q).

*Proof.* Choose linear coordinates that keep the lines z = const and give g̃(q) = η, q = 0. Suppose the plane is timelike. Then |∇f(0)| > 1 for the Euclidean norm of the z-space. So there are z₂ → 0 with f(z₂) ≥ (1+2ε)|z₂|. Put q₂ = ((1+ε)|z₂|, z₂) ∈ M. Consider the path from (−d₀, z₂) through 0 to q₂. Its first leg has slope |z₂|/d₀, which is small. Its second leg has slope 1/(1+ε). It is timelike for small |z₂|, because g̃ is close to η near 0. Interpolate linearly, in z at fixed s, between this path and the vertical segment from (−d₀, z₂) to q₂. The slopes only decrease, so all paths are timelike. The vertical segment is in M. By (H), 0 ∈ M. This is a contradiction. ∎

(The constant d₀ is taken small enough that the cone at every point of the chart is close to the cone at 0.)

### 2.2 The three types
By Rademacher's theorem f is differentiable almost everywhere. For z ∈ D put
 Π(z) = ∪_{s<f(z)} J⁻_M((s, z)) ∩ Σ.

Define, up to a null set of D:
- **D₁**: the tangent plane is spacelike.
- **D₂**: the tangent plane is null, and Π(z) is relatively compact in Σ.
- **D₃**: the tangent plane is null, and Π(z) is not relatively compact in Σ.

**Lemma 2.3 (PROVED).** D₁, D₂, D₃ are measurable, and |D ∖ (D₁∪D₂∪D₃)| = 0.

*Proof.* The gradient is measurable, so D₁ is measurable. Let K_n be a compact exhaustion of Σ. The set F_n = {z : Π(z) ⊂ K_n} is relatively closed. Indeed, let z_j → z and s < s′ < f(z). For large j, s′ < f(z_j) and (s, z) ≪ (s′, z_j). So J⁻((s, z))∩Σ ⊂ Π(z_j) ⊂ K_n. The set of z with Π(z) relatively compact is ∪F_n. The rest is Lemma 2.2 and Rademacher's theorem. ∎

If Σ is closed then D₃ = ∅.

### 2.3 Where the known boundary types go

| boundary type | place |
|---|---|
| spacelike singularity: Schwarzschild, Kasner limits, BKL | in no D_i when no extension exists; it needs no statement |
| Kerr-type Cauchy horizon from timelike infinity | D₃ |
| weak null singularity | D₂ or D₃, only if the connection is in L² up to it |
| Cauchy horizon of a (locally) naked singularity | D₂, when it comes from a compact part of the data |
| compact Cauchy horizon, closed generators, Taub–NUT type | D₂ |
| spacelike loss of regularity with g continuous and Γ ∈ L² | D₁ |

---

## 3. The reduction theorems

### 3.1 Theorem 1: exact reduction

For i = 1, 2, 3 let E_i be the set of data that have an extension in class X and an exit chart with |D_i| > 0.

> **S_i: E_i is meagre in 𝒟(Σ).**

**Theorem 1 (PROVED).** SCC_X holds if and only if S1, S2, and S3 hold. For closed Σ, SCC_X holds if and only if S1 and S2 hold.

*Proof.* If d ∈ E, take any extension and any exit chart (Lemma 2.1). |D| > 0, so by Lemma 2.3 one |D_i| > 0. Hence E = E₁∪E₂∪E₃. A finite union is meagre if and only if each part is meagre. ∎

Remarks.
1. The proof is short because the regularity of the *hypothetical extension* does the classification. This replaces the open classification of singular boundaries.
2. Each S_i is necessary. So a counterexample to one S_i refutes the conjecture.
3. The theorem reorganizes the difficulty. It does not remove any analytic difficulty.

### 3.2 Weaker sufficient form: one fixed test, one open set
Identify unit future timelike vectors on Σ with TΣ (the "seeds"). L_d(w) ∈ (0, ∞] is the future lifetime of the geodesic γ_w in M_d. Let μ be a smooth positive measure on TΣ.

**Lemma 3.1 (CITED [R], [K1] Prop. 3.4).** An extension in class X gives a set of seeds of positive measure with finite lifetime. The endpoints lie on ∂M in one compact part of a chart. Finitely many charts cover these geodesics. In them g̃, g̃⁻¹, the velocity, ‖Γ‖_{L²}, and the inverse of the margin are bounded by one constant.

The exit box in that proof can be placed at almost every point of D. So for d ∈ E_i the endpoints can be taken near a Lebesgue density point of D_i.

For a rational ball O ⊂ TΣ and B ∈ ℕ, let E_i(O, B) be the set of d ∈ E_i with such a family of measure > 0.99 μ(O) in O, lifetimes ≤ B, and all bounds ≤ B. By Lebesgue density E_i = ∪_{O,B} E_i(O, B).

> **S_i′: for all (O, B), E_i(O, B) is not dense in any nonempty open subset of 𝒟(Σ).**

S_i′ implies S_i. The near-Kerr manuscript [K1] proves statements of this form locally: assume that E(O, B) is dense in an open set, perturb one extendible datum by a wave packet, and compare the two extendible data.

### 3.3 Theorem 2: only incomplete data matter
**Lemma 3.2 (PROVED).** (d, w) → L_d(w) is lower semicontinuous on 𝒟(Σ)×TΣ.

*Proof.* If T < L_d(w), then γ_w([0, T]) is compact in M_d. By Cauchy stability a neighborhood of it embeds in M_{d′} for d′ near d, with metrics that are close in C^k. Geodesics depend continuously on the metric and on the initial vector. ∎

**Theorem 2 (PROVED).** Let I = {d : μ{L_d < ∞} > 0}.
1. There is a residual set 𝓡 ⊂ 𝒟(Σ) such that for d ∈ 𝓡, d_n → d, every compact seed set O, and every rational T: min(L_{d_n}, T) → min(L_d, T) in L¹(O, μ).
2. I ∖ int I is meagre.
3. E ∖ int I is meagre. So SCC_X holds if and only if E ∩ int I is meagre.

*Proof.* F_{O,T}(d) = ∫_O min(L_d, T) dμ is lower semicontinuous, by Lemma 3.2 and Fatou's lemma. A real lower semicontinuous function on a Baire space is continuous at every point of a residual set. Intersect over a countable exhaustion by O and over rational T. At a continuity point d, put a_n = min(L_{d_n}, T) and a = min(L_d, T). Then lim inf a_n ≥ a pointwise, so ∫(a−a_n)⁺ → 0 by dominated convergence. Also ∫(a_n − a) → 0. This gives item 1.
For item 2 let d ∈ I∩𝓡. For some O and T, ∫_O min(L_d, T) < T μ(O). By continuity the same inequality holds for all d′ near d. So d′ ∈ I, and d ∈ int I. Item 3 follows, because E ⊂ I by Lemma 3.1. ∎

Implication: for generic data the end of the development is stable in measure. If the conjecture is false, it is false in an open set of data that are *all* incomplete on a common ball of seeds.

### 3.4 Theorem 3: dense implies residual
**Lemma 3.3 (PROVED).** Let J_d(w) ∈ [0, ∞] be lower semicontinuous in (d, w). Let 𝒫 = {d : J_d = ∞ for almost every w}. Then 𝒫 is a G_δ set. So 𝒫 is residual if and only if it is dense.

*Proof.* The complement of 𝒫 is the union over rational balls O and K ∈ ℕ of the sets {d : μ(O∩{J_d ≤ K}) ≥ μ(O)/2}, by Lebesgue density. Each such set is closed. If d_n → d with d_n in it, the set lim sup{J_{d_n} ≤ K}∩O has measure ≥ μ(O)/2, and J_d ≤ K there. ∎

**Theorem 3.**
1. *(C² class, PROVED.)* Let J_d(w) = max(L_d(w), sup of the curvature components in a parallel orthonormal frame along γ_w). If data with J_d = ∞ almost everywhere are dense, then C² future extensions exist only for a meagre set of data.
2. *(Class X, conditional.)* Let R_ij be the matrix R(E_i, γ̇, E_j, γ̇) in a parallel frame and let
 **ℐ_d(w) = ∫₀^{L}| ∫₀^s R_ij dt |² ds**, J = max(L, ℐ).
 Assume the estimate **(P8)**: a class-X extension in vacuum gives ℐ < ∞ on a set of seeds of positive measure with finite lifetime. Then SCC_X follows if J_d = ∞ almost everywhere for a dense set of data.

*Proof.* J is lower semicontinuous in both cases, by the proof of Lemma 3.2 and Fatou's lemma. In case 1, Lemma 3.1 bounds the metric and the velocity in the chart. So parallel orthonormal frames have bounded components, and the curvature of a C² metric is bounded on compact sets. Apply Lemma 3.3. ∎

Status of (P8): CLAIMED in the SRestia repository, file A0.md, Proposition 8, and already used there for this conclusion. I read the argument and did not verify it. Plausibility check in linear theory: a vacuum plane wave with connection amplitude a and wave vector k has R ~ a|k|. A timelike observer with bounded velocity sees a phase frequency ≥ c|k|. So the time integral of R is O(a). For a non-vacuum field this fails.

### 3.5 A test for oscillating (BKL) singularities
**Lemma 3.4 (PROVED).** Let L_d(w) < ∞. Assume that there are τ_n → L, λ_n → 0, and c > 0 such that λ_n² R_ij(τ_n + λ_nσ) converges uniformly on σ ∈ [0, c] to a matrix function that is not identically zero. Then ℐ_d(w) = ∞.

*Proof.* Let P be the time integral of R. On [τ_n, τ_n+cλ_n], P(τ_n+λ_nσ) = p_n + λ_n⁻¹(Q(σ)+o(1)) with Q not constant. The distance of Q from the constants in L²(0, c) is some δ > 0. So the integral of |P|² over this interval is at least λ_n·λ_n⁻²(δ²−o(1)), which tends to infinity. ∎

- One sequence of times suffices. No convergence, no monotonicity, and no complete description of the oscillation is needed.
- In a non-flat vacuum Kasner limit seen with bounded relative velocity, the electric part is not zero. (The invariant |E|²−|B|² is positive there and does not depend on the observer.) So the lemma applies.
- With (P8) this makes the BKL case a closed test. Without (P8), use the direct exclusion for continuous extensions: ROUND4_RIGIDITY.md 48, ROUND4_TIDAL.md 49, and hexagon:2612.05769v1, Theorem 10.3.

---

## 4. The same statements in the language of the five boundary types

### 4.1 (a) Kerr-type Cauchy horizons (part of S3)
**Published or claimed.**

| setting | result | level |
|---|---|---|
| Linear waves, Kerr interior | Luk–Sbierski (arXiv:1512.08259): infinite energy at the Cauchy horizon, given lower bounds on the event horizon. Dafermos–Shlapentokh-Rothman (arXiv:1512.08260): generic blow-up for scattering data | CITED [A] |
| Linear gravity (Teukolsky) | Sbierski, arXiv:2201.12295 | CITED [A] |
| Nonlinear vacuum, near timelike infinity | Gurriaran (arXiv:2603.17911) and Luk–Sbierski (arXiv:2604.04877): Lipschitz inextendibility, conditional on horizon asymptotics or bounds | CITED [A] |
| Nonlinear vacuum, two-ended, near a fixed rotating subextremal Kerr | [K1] Theorem 1.2: E is meagre in a small ball | CLAIMED, statement [R] |
| Same, all W^{1,s}, s > 1 | Physics Commons 11842, conditional on the same companions | CLAIMED, statement [R] |

**Weakest missing statement (S3′).** For every nonempty open U ⊂ int I and all (O, B): E₃(O, B) is not dense in U.

**A sufficient pair:**
- **S3.1** (dynamics): in every open U on which E₃(O, B) is dense there is one extendible datum for which a positive-measure part of the family enters a region with the double-null bounds of [K1], Section 2;
- **S3.2** (instability): the packet construction of [K1], Sections 4 to 7, works in such a region.

S3.1 is much weaker than the Kerr final-state conjecture. It asks for one datum per open set and for no statement about the exterior. It is open. It must also handle limits that are extremal (surface gravity zero, no exponential blueshift) or that have infinitely many black holes.

*Counterexample to a naive form:* Kerr itself has a smooth extension. *If S3 holds:* determinism holds at the level of weak solutions inside all generic black holes that form from isolated systems, as far as the horizon sees infinity.

### 4.2 (b) Spacelike and BKL boundaries
No statement is needed where no extension exists. What is needed is S1, or, through Theorem 3, a dense set of data with J = ∞.
- Published stable singularities in vacuum exist only in subcritical regimes: high dimension or symmetry (Fournodavlos–Rodnianski–Speck, arXiv:2012.05888 [A]). Without symmetry in 3+1 vacuum, oscillation is expected.
- hexagon:2612.05769 (CLAIMED, [R] in part) constructs vacuum solutions without local symmetries that have prescribed BKL sequences. It excludes continuous extensions along the relevant curves. The solutions form a family. They are not shown to be generic.
- **Generic input that would suffice:** for a dense set of data, almost every incomplete geodesic that approaches this boundary satisfies Lemma 3.4. This asks for *one* sequence of non-flat rescaled limits per geodesic. OPEN.

*Counterexample to a naive form:* flat Kasner (1,0,0) and Taub-type regimes have ℐ < ∞. An oscillating solution can come close to flat Kasner in each era, so uniform lower bounds at *all* times are false.

### 4.3 (c) Null singular boundaries
- Luk (J. Amer. Math. Soc. 31, 2018) constructs vacuum weak null singularities without symmetry, with Γ not in L² in his coordinates [A].
- Sbierski (arXiv:2409.18838) excludes Lipschitz extensions [A]. Zenodo 25110872 excludes C⁰∩W^{1,p}, 1 < p ≤ 2, under L^p divergence of the shear (CLAIMED [A]).
- **Missing:** the divergence for generic data. This is contained in S2 and S3.

### 4.4 (d) Loss of global hyperbolicity without a singularity (part of S2)
- *Known non-genericity:* a compact Cauchy horizon with constant nonzero surface gravity forces a Killing field (Petersen–Rácz, arXiv:1809.02580 [A]). Zenodo 24025010 and 25528540 (CLAIMED [A]) remove the surface gravity assumption and state non-genericity on closed 3-manifolds.
- *Counterexample to a naive form:* ROUND6_VACUUM.md 60. The horizon piece there is an open annulus, so the compact theorems do not apply.
- Theorem 6 below shows that this mechanism is non-generic.

### 4.5 (e) Naked singularities (part of S2)
- A Cauchy horizon from a central singularity with compact causal past is of type D₂, if the metric extends in class X across a piece of it. It can lie inside a black hole. So weak censorship does not imply S2.
- *Examples:* the vacuum examples of Rodnianski–Shlapentokh-Rothman (arXiv:1912.08478, 2204.09891) have data of finite regularity. They are not in 𝒟(Σ).
- **S2 is the statement most likely to be false.** Suppose that a smooth vacuum self-similar naked singularity exists and that it is stable, for a nonempty open set of smooth data, with an extension in class X. Then E₂ is not meagre and the conjecture is false. The SRestia repository makes the same observation. I know no argument against existence. The instability results in spherical symmetry (Christodoulou) and the exterior instability claims in vacuum (Zenodo 24355964, CLAIMED) support S2.

---

## 5. Short list

| no. | statement | status | what follows from it |
|---|---|---|---|
| S1 | extensions with spacelike contact of positive measure are non-generic | OPEN in class X. PROVED for all data in C⁰∩W^{3,2}_loc (Corollary 5) | every generic extension has a null boundary almost everywhere |
| S2 | extensions with null contact and compact causal past are non-generic | OPEN. PROVED for smooth pieces with closed generators (Theorem 6). CLAIMED for compact horizons | with S1: the full conjecture on closed Σ |
| S3 | extensions with null contact and unbounded causal past are non-generic | OPEN. CLAIMED in a small ball around each two-ended rotating subextremal Kerr solution | with S1 and S2: the full conjecture for asymptotically flat Σ |

What must be true for each to hold:
- S1: energy-level bounds must exclude simultaneous breakdown on a spacelike set, or genericity must exclude it.
- S2: no stable smooth vacuum naked singularity of any kind, also not inside a black hole.
- S3: enough blueshift on almost every null boundary that sees infinity. In particular, generic data must not have limits with zero surface gravity on a set of positive measure, or a mechanism other than exponential blueshift must exist.

---

## 6. Attack on S1

### 6.1 Set-up
Let q = (f(z₀), z₀) be a point with spacelike tangent plane. Use linear coordinates with q = 0, g̃(q) = η, vertical lines preserved. The slope a = |∇f(0)| is < 1. Put R = min(2, (1+1/a)/2) > 1, and fix κ > 0 with 1+κ < R. For small λ let

 C_λ = {−(1+κ)λ < s < −λ, |z| < Rλ}, E_m(λ) = Σ_{1≤|α|≤m} λ^{2|α|−4} ∫_{C_λ} |∂^α g|² ds dz.

E_m is scale invariant: it is the square of a Sobolev norm of G_λ(x) = g(λx) on a fixed cylinder. Since aR < 1, f(z) > −λ for |z| < Rλ and small λ. So C_λ ⊂ M.

### 6.2 Theorem 4
**Theorem 4 (PROVED; no genericity and no L² condition on Γ are needed for item 1).**
1. There is ε₀(a) > 0 such that E₃(λ) ≥ ε₀ for all sufficiently small λ, at *every* contact point with a spacelike tangent plane of slope a. Only continuity of g̃ is used.
2. If Γ ∈ L²_loc, then E₁(λ) = o(λ) at almost every contact point.
3. So at almost every point of D₁, for every m ≥ 4: λ^{(m−3)/2} E_m(λ) → ∞.

*Proof of item 1.* Suppose E₃(λ_n) → 0 for some λ_n → 0. The rescaled metrics G_n = G_{λ_n} converge to η uniformly on compact sets, because g̃ is continuous.

(i) *Data.* By Fubini's theorem there is a slice s = −t_n, t_n ∈ [1, 1+κ], on which all derivatives of G_n of order 1 to 3 have L²(|z| < R) norm tending to 0. So the induced metric and second fundamental form tend to (δ, 0) in H³×H² on the ball B = {|z| < R}. Extend them to all of ℝ³ with small norm, choose lapse 1 and shift 0, and choose the time derivatives of the lapse and shift that satisfy the wave gauge condition. The classical local theory for the reduced Einstein equations (g in H^s, s = 3 > 5/2) gives a solution near η for a fixed time, say 10. In the domain of dependence of B it is a smooth vacuum development 𝒬 of the data on B. The coordinates (y⁰, y) of 𝒬 agree with z on B. The metric of 𝒬 is C¹-close to η.

(ii) *The slice ball is acausal in M.* Near 0 every future causal curve has slope |dz/ds| ≤ 1+o(1). The graph of f has slope a+o(1) < 1 at scale λ_n. So a future causal curve of M that starts on B reaches the height of the graph inside a ball of radius C(a) in rescaled units. It cannot cross the graph, because the graph is in ∂M. So it stays in this small chart region, where s is a time function. It cannot return to B.

(iii) *Embedding.* A slightly smaller closed ball B′ ⊂ B is a compact, acausal, spacelike submanifold with boundary. By Bernal–Sánchez it lies in a smooth spacelike Cauchy surface Σ′ of M. M is the maximal development of the data on Σ′. So the part 𝒬′ of 𝒬 over B′ embeds isometrically in M, and the embedding is the identity on B′.

(iv) *The vertical curve converges in 𝒬′.* Let x_σ = (−σ, 0), 0 < σ < t_n, in rescaled coordinates. Every past causal curve from x_σ in M stays below the graph and has slope ≤ 1+o(1). So it meets B in the ball |z| ≤ t_n(1+o(1)), which is compact in B′ when 1+κ < R and B′ is close to B. By uniqueness of developments, x_σ corresponds to a point y_σ ∈ 𝒬′, as long as y_σ has not left 𝒬′. The past cone of y_σ in 𝒬′ meets B in a set that contains the ball with center near y_σ and radius (1−o(1))(y_σ⁰+t_n). So |y_σ| + (1−o(1))(y_σ⁰+t_n) ≤ t_n(1+o(1)). This is a fixed compact subset of the interior of 𝒬′. So y_σ never leaves it. y⁰ is monotone along the curve, and the curve is timelike, so y_σ converges to a point y₀ ∈ 𝒬′ as σ → 0.

(v) *Contradiction.* The image of y₀ in M is the limit of x_σ in M. In M̃ the limit of x_σ is q ∈ ∂M. M̃ is Hausdorff. So q ∈ M, a contradiction. ∎

*Proof of item 2.* The graph G has four-dimensional measure zero, and |∂g|² ∈ L¹_loc. For t > 0 let G_t be the set of q ∈ G with lim sup r⁻³∫_{B_r(q)}|∂g|² > t. By the Vitali covering lemma its three-dimensional measure is at most (C/t)∫_{N}|∂g|² for every neighborhood N of a compact piece of G. This tends to 0 as N shrinks to G. So r⁻³∫_{B_r(q)}|∂g|² → 0 at almost every q. E₁(λ) = λ^{−2}∫_{C_λ}|∂g|² ≤ λ·λ⁻³∫_{B_{Cλ}(q)}|∂g|² = o(λ). ∎

*Proof of item 3.* Put u = ∂G_λ and k = m−1 ≥ 3 on the fixed cylinder. The Gagliardo–Nirenberg inequality gives ‖u‖_{H²} ≤ C‖u‖_{L²}^{1−2/k}‖u‖_{H^k}^{2/k}. In terms of E, E₃ ≤ C E₁^{1−2/k} E_m^{2/k}. With E₃ ≥ ε₀ and E₁ = o(λ): E_m ≥ c E₁^{−(k−2)/2}, and λ^{(k−2)/2}E_m → ∞. Here k−2 = m−3. ∎

### 6.3 Consequences
**Corollary 5 (PROVED).** Let the extension have g̃ ∈ C⁰∩W^{3,2}_loc. Then the contact set has a null tangent plane at almost every point. So S1 holds in this class for every datum. In this class the conjecture is equivalent to S2 and S3 (with the classes changed accordingly).

*Proof.* The argument for item 2, applied to |∂^k g̃|², k ≤ 3, gives ∫_{C_λ}|∂^k g|² = o(λ³) at almost every contact point. So E₃(λ) = Σ_k λ^{2k−4}·o(λ³) → 0. This contradicts item 1 when the tangent plane is spacelike. ∎

**Corollary (PROVED).** At a spacelike contact point of a continuous extension, not all bounds |∂^k g| ≤ C dist^{−k+δ}, k = 1, 2, 3, δ > 0, can hold. At almost every spacelike contact point of a class-X extension, the self-similar bounds |∂^k g| ≤ C_k dist^{−k} cannot hold for all k ≤ 4: E₄ would be bounded, while item 3 gives E₄ ≥ λ^{−1/2}/o(1).

Implication: self-similar and slowly modulated breakdown is excluded almost everywhere on a spacelike contact set. What remains is a transfer to frequencies far above 1/λ, with an amplitude that tends to zero, at almost every point of a set of positive measure.

### 6.4 A stronger claimed version
SRestia A0.md, Sections 34 to 38 (CLAIMED; partly read, not verified; marked there as "to be re-checked"), uses the localized bounded L² curvature theorem (Czimek, arXiv:1807.08306; Klainerman–Rodnianski–Szeftel). It states: at almost every spacelike contact point and for every p > 2, lim inf h^{2−4/p}‖Rm‖_{L^p} > 0 on boxes of size h. It also excludes ‖Rm‖_{L⁴(D_r)} ≲ r^{−1−δ}, δ < 1/4. This is stronger than item 1, because it needs only curvature. Theorem 4 is weaker but has a short proof with classical inputs.

### 6.5 First failing line
S1 in class X would follow from this statement:

> **(ε-regularity)** There is ε > 0 such that a smooth vacuum metric G on {s < 0} near the past cone of 0 with ‖G−η‖_{C⁰} + ‖∂G‖_{L²} < ε has a smooth extension to 0.

- At almost every contact point the hypothesis holds, with the rate o(λ^{1/2}) in L². So this is exactly the missing step.
- It is not available. The metric is controlled in H¹. The scaling-critical level is H^{3/2}, and the known local theory needs curvature in L² (level H²). H¹ is *supercritical*. Weak limits of vacuum metrics with small amplitude and high frequency need not be vacuum (Burnett's conjecture and related work). So the L² smallness does not control the solution by itself.
- The extra rate λ^{1/2} does not close the gap. At frequency N/λ, a rescaled L² bound λ^{1/2} on ∂G allows an H²-size λ^{1/2}N, which is not small when N ≥ λ^{−1/2}.
- **What could still work.** (i) Use the positive measure of the contact set. The breakdown must happen at almost every point of a three-dimensional set at the same time, while linear theory has no such focusing: by propagation of singularities, a linear wave that is smooth for s < 0 with an H¹ trace at s = 0 is smooth at s = 0. (ii) Use genericity through Theorem 2: the lifetime function is continuous in measure at generic data, so the breakdown surface moves continuously under every smooth perturbation. I found no way to turn (ii) into a contradiction, because there is no blueshift at a spacelike contact.

### 6.6 First failing line for S2 and S3
The natural argument is: if E(O, B) is dense in an open set U, then J ≤ B on most seeds for *all* d ∈ U (Lemma 3.3). Linearize in d. The linearized observation at proper time s is unbounded as s → L, by blueshift. This does not give a contradiction by itself. A bounded family of smooth functions can have unbounded derivatives: x → sin(x/(L−s)) is bounded for all s. So one needs a *finite* perturbation whose nonlinear effect is controlled up to the observation. [K1] claims this near Kerr, where the blueshift is exponential and the packet costs only a small power of it. In general the blueshift rate, the focusing of the rays, and the size of the usable region are unknown.

---

## 7. Attack on the horizon part of S2, and prior work

### 7.1 Generic data have no local symmetry anywhere in the development
Let 𝒟₀ ⊂ 𝒟(Σ) be the set of data without global Killing initial data (KIDs). It is open. It is dense for asymptotically flat Σ, Λ = 0, and for closed Σ in the constant mean curvature class (Beig–Chruściel–Schoen, gr-qc/0403042, Theorem 1.3 [R]). They state that density is open for closed Σ without the mean curvature condition. I found no later result.

**Proposition 7.1 (PROVED given gr-qc/0403042, Theorem 1.2(2) [R]).** For a residual set of d ∈ 𝒟₀, no nonempty open subset of M_d carries a nonzero Killing field.

*Proof.* Take dense sequences of seeds w_i and rational times τ_j. Let N_{ijk}(d) be the open set of points γ_w(τ) with |w−w_i| < 1/k and |τ−τ_j| < 1/k, defined when its closure is compact in M_d. These sets, together with their past versions, form a basis fine enough that each open set of M_d contains one of them. Let A_{ijk} be the set of d for which N_{ijk}(d) carries a nonzero Killing field.
- *A_{ijk} is relatively closed in its open domain of definition.* Normalize the value and first derivative of the field at the center point. Limits exist by the Killing transport equation and Cauchy stability, and they are nonzero.
- *A_{ijk} has empty interior in 𝒟₀.* Suppose it contains a neighborhood of d. Let Σ′ be a Cauchy surface of M_d through the center of N_{ijk}(d) that agrees with Σ outside a compact set. M_d has no global Killing field, so the data on Σ′ have no global KIDs. By Theorem 1.2(2) there are data arbitrarily close to them on Σ′ without KIDs on any open subset of Σ′. Solve back to Σ. By Cauchy stability the result d″ is close to d. So M_{d″} has a Killing field on N_{ijk}(d″), which meets the image of Σ′ in a nonempty open set. This gives a KID on an open subset of Σ′, a contradiction.

A countable union of closed sets without interior is meagre. ∎

(The cited theorem is stated in C^{k,α} topologies. Its proof glues in compact sets. I use its smooth version, which the paper indicates by its remark on Fréchet spaces.)

### 7.2 Theorem 6
**Theorem 6 (PROVED given Proposition 7.1 and Friedrich–Rácz–Wald, gr-qc/9811021, Theorem 3.1, Prop. 4.1, and Theorem 4.1 [R]).** For a residual set of d ∈ 𝒟₀ there is no smooth extension of M_d whose future boundary contains a smooth null hypersurface H ≅ (disc)×S¹ with these properties: the circles are null generators, a one-sided neighborhood of H lies in M_d, and the generators are future incomplete.

*Proof.*
1. *H has zero expansion and shear.* On each closed generator choose a tangent field k with ∇_k k = κ_g k, κ_g constant on the generator. Then θ′ = κ_gθ − θ²/2 − |σ|² (vacuum holds on H by continuity). The flow of k returns every nearby generator to itself. So the induced map on the space of generators is the identity, and the integral of θ around the circle, which is the logarithm of its Jacobian, is 0. Integrate the equation around the circle: ∫(θ²/2+|σ|²) = 0.
2. *Local Killing field.* Friedrich–Rácz–Wald work on the universal cover of a tubular neighborhood of a family of closed generators. After a normalization they have coordinates in which the metric is periodic in u, and its u-dependent part vanishes to infinite order at H. For incomplete generators they extend the cover to a neighborhood of a bifurcate horizon and solve a characteristic problem. This gives a Killing field on the one-sided neighborhood. Compactness of the horizon is used only to cover it by finitely many tubes and to obtain zero expansion and shear. Step 1 replaces the second use. Vacuum is used only on H and on the side in M_d. After time reversal the side J⁺[N] with past-incomplete generators becomes the side in M_d with future-incomplete generators.
3. The Killing field on a nonempty open subset of M_d contradicts Proposition 7.1. ∎

- The horizon in ROUND6_VACUUM.md 60 is of this kind (a disc bundle piece after shrinking). So that example is non-generic, in agreement with its own Section 60.5.
- *Limits:* smooth extensions only; closed generators only; degenerate generators (complete in both directions) are not covered. Zenodo 25630230 (CLAIMED) shows meagreness for the special Taub class. Zenodo 24025010 and arXiv:1809.02580 treat compact horizons.
- *First failing line for a general null contact:* for generators that are not closed there is no return map. So step 1 fails, and no approximate symmetry is available.

### 7.3 Prior work and search record

| source | overlap |
|---|---|
| **github.com/SRestia/strong-cosmic-censorship** (A0.md, "归约正本.md", 30 December 2026) | large: closed tests and Baire reduction (Prop. 8, (45)–(48)); split into compact past "(C\*)" and visible points; four open inputs (compact past, slow blueshift, coverage for fast blueshift, transfer from scalar waves to vacuum tensors); spacelike contact points (Sections 34–38); statement that a stable self-similar solution would refute the conjecture |
| OpenAI near-Kerr manuscripts, 23 September 2026 [K1] | method of countable existential tests; Lemmas 2.1 and 3.1 here |
| Physics Commons 11842 | local W^{1,s} version near Kerr |
| Van de Moortel, C. R. Mécanique, crmeca.271 (survey) | formulation; isolates Kerr stability, naked singularities, and the final boundary as subproblems; no reduction theorem |
| Zenodo 21706736, 21706748 | claim full proofs of strong censorship in a few pages. The abstract uses weak censorship and spherically symmetric mass inflation for non-symmetric data. That result (Annals 158, 2003) is spherically symmetric. So the claim is not supported as stated |
| hexagon:2612.08568 | claims failure for Einstein–Maxwell with Λ > 0; no effect here (Λ = 0, vacuum) |

Channels: arXiv listing (3 full-text queries, 110 records by title), web (8 queries), Zenodo (1 query, 25 records), Hexagon (1), GitHub repositories (1), Physics Commons (1), and the campaign files LIT.md, PRIOR_WORK_4.md, SCC.md. The SRestia repository has over 60 MB of notes. I read its README, part of the reduction file, and A0 Sections 29–38. Theorems 1, 2, and 6 can be present in parts that I did not read.

### 7.4 Next step
1. Verify (P8) independently. If it is correct, the full conjecture becomes a density statement about one lower semicontinuous scalar: *for a dense set of data, almost every incomplete timelike geodesic has ℐ = ∞.*
2. For S1, test ε-regularity in a model with the same scaling gap and a null structure, for example wave maps under the assumption of small energy in a supercritical dimension.
3. For S2, the decisive question is existence and stability of smooth vacuum self-similar solutions with a regular past cone. A positive answer with stability refutes the conjecture.

[K1] = "Generic Future Inextendibility with Square-Integrable Connection Near a Fixed Kerr Spacetime", github.com/openai/math, 23 September 2026, not refereed.

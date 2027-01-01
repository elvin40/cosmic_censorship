# Short waves and the restricted form (R) of strong censorship for data without symmetry (2027-01-02)

**Link to WCC/SCC:** (R) is the campaign's candidate for the true form of strong cosmic censorship (SCC) on closed 3-manifolds. It says: generic vacuum data have no extension (continuous metric, locally integrable connection) through a boundary chart whose past has bounded Kretschmann scalar 𝒦. T2_TWIST_4.md proved (R) for C²-generic data in the T²-symmetric class with twist. This report asks whether the short-wave mechanism extends to data without symmetry. Weak censorship is not treated.

**Result:** closes (R) as stated for C^{2,α}-generic data, ½ < α < 1, and for H³-generic data, without symmetry. But the reason has no content about horizons. Does not close (R) in any topology in which the curvature stays bounded at finite times. (All claimed, no review.)
1. *Theorem A.* For a residual set of data in H³×H² without Killing initial data, 𝒦 is essentially unbounded in the past of **every** point of the development. The same holds in H^s×H^{s−1} for 5/2 < s < 7/2, at the level of the local solution. So (R) holds for these data.
2. *Theorem B.* The same holds for a residual set in C^{2,α}×C^{1,α}, ½ < α < 1. For smooth data, "|𝒦| > Λ in the past of every late point" is dense in C²×C¹. The cause is focusing of short waves in three space dimensions. It acts at an arbitrarily short time after Σ.
3. *The reason for amplification in the T² class.* The factor of T2_TWIST_4 (1.6) is exactly (ξ₊·ξ₋)²/R, up to a constant. R is the area of the symmetry orbits, which is also the cross-section area of the wave fronts.
4. *Without symmetry* amplification is not automatic. At a horizon point of a C² extension, all null directions except those of horizon generators have bounded frequency ratio (Proposition C). So the net blueshift along the generators decides.
5. *Theorem D (conditional).* Replace 𝒦 by the curvature energy of a freely falling observer, and measure data in H²×H¹. If the net blueshift at a chart is unbounded, then an arbitrarily small smooth perturbation in H²×H¹ makes this energy larger than any given bound. The estimate for focused wave packets in the proof is only sketched.

**Implication:** "C²-generic" is not a useful notion of genericity for (R) without symmetry. Such data have unbounded curvature immediately after the initial surface, also when the development is complete. The T² theorem has content only because one space dimension has no focusing. The useful extension is the energy form in H²×H¹, and its open point is one named hypothesis on blueshift.

**Verdict: good** for (R) as literally stated, and for the corrected target; **bad** for the plan to obtain physical content from C² genericity without symmetry; **neutral** for (R) with s > 7/2 or C^∞, which stays open.

One author (AI), one session, no second reader. Marks: **[PROVED]** = proved here, not reviewed, so "claimed"; **[CITED]** = source opened and compared with the use; **[PROJECT]** = campaign statement, used as given; **[STANDARD]** = textbook fact, no source opened; **[SKETCH]** = proof outlined, estimates not written in full; **[NUM]**; **[INFERENCE]**; **[OPEN]**.
[T2d] = T2_TWIST_4.md, [RS] = RESTRICTED_SCC.md, [RS2] = RESTRICTED_SCC_2.md, [H] = CLOSED_SCC_HORIZONS.md. Script and log: `short_wave_scc/check.py`, `check.log`.

---

## 1. The target and its place in the scale of norms

Σ is a closed 3-manifold, Λ_cosm = 0. Data are pairs (h,k) with constraint map Φ(h,k) = 0. *KID-free* means: no nontrivial Killing initial data on Σ. Equivalently, DΦ is surjective. 𝒱^∞ is the set of smooth KID-free vacuum data. 𝒱_s and 𝒱_{2,α} are its closures in H^s×H^{s−1} and in C^{2,α}×C^{1,α}. These are complete metric spaces, so Baire's theorem applies.

> **Target (R; X).** *For a residual set of data in the space X, every boundary chart of every extension (continuous metric, Γ ∈ L¹_loc) has ess sup |𝒦| = ∞ in its past.*

Insertion of curvature of order 1 at scale λ costs λ^{7/2−s} in H^s. This gives the scale:

| order s | meaning |
|---|---|
| 3/2 | scale-critical |
| 2 | bounded L² curvature theorem; the L² norm of the curvature propagates |
| > 5/2 | classical local theory |
| **7/2** | **the curvature is bounded and continuous exactly above this order** |
| about 1.25(½+1/κ), very large | order J of the external open set ([H] 4.2) |

- C²×C¹ bounds the curvature on Σ, but this bound does not propagate in three dimensions (Section 3).
- *Consistency with the external set.* It is open only at high order J > 7/2. Theorems A and B say that it contains no set that is open in H^s, s < 7/2, or in C^{2,α}. Also, curvature peaks lie in the past of its horizon points ([RS] Lemma 1), so it does not violate (R) for any topology.

---

## 2. Theorem A: orders 5/2 < s < 7/2

> **Lemma 1 (insertion) [PROVED].** *Let d = (h,k) ∈ 𝒱^∞, x₀ ∈ Σ, Λ > 0, and 5/2 < s < 7/2. There are smooth KID-free vacuum data d_λ → d in H^s×H^{s−1}, λ → 0, with |𝒦| > Λ on a set of positive measure in the ball B(x₀,λ).*

*Proof.*
1. *Profile.* Let ψ be a smooth compactly supported tensor on ℝ³ that is trace-free and divergence-free, ψ ≢ 0. It exists: apply the operator with symbol |ξ|⁴ times the projector on such tensors to a test function (checked, script (5)). In normal coordinates at x₀ put h_λ = Aλ²ψ(x/λ). Then ‖h_λ‖_{H^s} ≤ CAλ^{7/2−s}, and ‖h_λ‖_{W^{2,q}} ≤ CAλ^{3/q}. Use q = 4.
2. *Constraint error.* The flat linearized scalar curvature of h_λ is 0. So f_λ = Φ(h+h_λ,k) is O(λ) on B(x₀,Cλ), and 0 outside. Each derivative costs λ^{−1}. So ‖f_λ‖_{L^q} ≤ Cλ^{1+3/q}.
3. *Right inverse.* Take corrections (uh, 𝓛_X h) with 𝓛 the conformal Killing operator. The linearized constraints in (u,X) have the principal part (−2Δu, div 𝓛X). This is elliptic, and lower-order terms couple the two equations. So it is a Fredholm map W^{2,q} → L^q. Its range has finite codimension. Since d is KID-free, finitely many fixed smooth pairs (h_a,k_a) fill the complement: an element of the dual that annihilates DΦ(C^∞) is a weak Killing datum, so it is smooth, and so it is 0. This gives a bounded right inverse T: L^q → W^{2,q}×W^{1,q}.
4. *Contraction.* W^{2,q} ⊂ C¹ for q > 3, so Φ is smooth from W^{2,q}×W^{1,q} to L^q, and d+(h_λ,0) is close to d there. So there is a solution p_λ = T(·) of Φ(d+(h_λ,0)+p_λ) = 0 with ‖p_λ‖ ≤ Cλ^{1+3/q}. It is smooth, by elliptic regularity. Differentiation of the equation gives ‖p_λ‖_{W^{2+j,q}×W^{1+j,q}} ≤ Cλ^{1+3/q−j}. So p_λ → 0 in H^s×H^{s−1} for s < 3+3/q = 15/4.
5. *Curvature.* In vacuum 𝒦 = 8(|E|²−|B|²), with E = Ric+(tr k)k−k² and B = curl k. The part h_λ changes E by −½AΔψ(x/λ)+O(λ), and B by O(λ). The part p_λ changes the curvature by O(λ^{1+3/q}) in L^q. So this change is larger than 1 only on a set of measure O(λ^{q+3}), which is small against λ³. Choose A large. Then |𝒦| > Λ on a set of measure ≥ cλ³.
6. Surjectivity of DΦ is stable under small changes in H^s, s > 5/2. So d_λ is KID-free. ∎

Finitely many points x₀ can be treated at once.

> **Theorem A [PROVED, from Lemma 1 and local theory].** *(a) Let 5/2 < s < 7/2. For a residual set of d ∈ 𝒱_s, 𝒦 on Σ has infinite essential supremum in every nonempty open subset of Σ.*
> *(b) For these data, 𝒦 is essentially unbounded on I⁻(p)∩J⁺(Σ) for every p ∈ I⁺(Σ). So (R; 𝒱_s) holds, for both time directions.*

*Proof.* (a) Let B_i be a countable basis of balls. The map d ↦ 𝒦|_Σ is continuous from H^s×H^{s−1} to L¹, since the curvature is in H^{s−2} ⊂ L². If 𝒦_j → 𝒦 in L¹ and |𝒦_j| ≤ Λ on B_i, then |𝒦| ≤ Λ on B_i almost everywhere. So {ess sup_{B_i}|𝒦| > Λ} is open. It is dense by Lemma 1. Intersect over i and Λ ∈ ℕ.
(b) The solution is continuous in t with values in H^s, and its curvature is continuous in t with values in H^{s−2}. So 𝒦(t,·) is continuous in t with values in L¹. The metric is C¹, so I⁻(p)∩Σ contains a ball B with [0,t₀]×B ⊂ I⁻(p). If |𝒦| ≤ Λ almost everywhere on I⁻(p)∩J⁺(Σ), then t → 0 gives |𝒦| ≤ Λ on B. This contradicts (a). Each boundary chart contains points p ∈ I⁺(Σ). ∎

*Sources.*
- Local theory for s > 5/2: the classical theorem quoted in Klainerman–Rodnianski–Szeftel arXiv:1204.1767, Theorem `thm:Bruhat` [CITED]. Continuous dependence on data: [STANDARD].
- Maximal development in the class H^s: Chruściel arXiv:1112.5779, Theorem `T11XI11.1` [CITED]: **integer** s > n/2+1. For n = 3 this covers s = 3, which lies in our range. For noninteger s the paper expects the result. Then read (b) for any development that contains the local solution.

> **Corollary 1 (smooth data) [PROVED].** *Let d ∈ 𝒱^∞, let S ⊂ I⁺(Σ) be a compact Cauchy surface of its development, and let Λ > 0. Every H^s×H^{s−1} neighborhood of d, s < 7/2, contains a set of smooth data, open in C^∞, for which |𝒦| > Λ somewhere in the past of each point of S.*

*Proof.* By compactness there are finitely many balls in Σ such that each point of S has one of them in its past. Use Lemma 1 in each ball. ∎
So (R) cannot fail with a fixed bound Λ on a set that is open in H^s, s < 7/2.

**What Theorem A does not say.** The proof uses no property of the boundary. It applies to data whose future development is complete. The unbounded curvature is already on Σ. So Theorem A is true and has no information on horizons.

---

## 3. Theorem B: the C² topology

Here the curvature of the perturbation is small on Σ. Focusing makes it large after an arbitrarily short time.

*Model [PROVED].* On ℝ³ let u = (F(t+r)−F(t−r))/r with F(s) = λ³χ(s/λ), χ odd. At t = −1: sup|∂^j u| ≤ Cλ^{3−j}, so the C^{2,α} norm is O(λ^{1−α}). At the focus: ∂_t²u(0,0) = 2χ‴(0), which does not depend on λ. [NUM, script (2)]: for λ = 0.1, 0.01, 0.003 the second derivative at t = −1 is 0.215, 0.021, 0.0064. At the focus it is −14 each time.

> **Theorem B [PROVED, with the standard parametrix and energy estimates].** *(a) Let d ∈ 𝒱^∞, and let S_ρ be a Cauchy surface at small time distance ρ > 0 from Σ. For each Λ, each finite set of points of S_ρ, and each α < 1 there are smooth KID-free vacuum data d_λ → d in C^{2,α}×C^{1,α} whose developments have |𝒦| > Λ near each of these points.*
> *(b) Let ½ < α < 1. For a residual set of d ∈ 𝒱_{2,α}, 𝒦 is essentially unbounded on I⁻(p)∩J⁺(Σ) for every p ∈ I⁺(Σ). So (R; 𝒱_{2,α}) holds.*
> *(c) For smooth data and the C²×C¹ topology, the conclusion of Corollary 1 holds (a dense set for each S and Λ).*

*Proof of (a).* Apply Lemma 1 on S_ρ and solve back to Σ in wave gauge relative to the metric g₀ of d. Write g = g₀+v+w+r.
1. *v is the linear solution with data (h_λ,0).* For small ρ, Σ lies in a normal neighborhood. By the Hadamard parametrix [STANDARD], v is the time derivative of an average over a light cone, plus a smooth-kernel term. The cone meets the support in area λ². So |∂^j v| ≤ Cλ^{3−j}/(λ+|t−ρ|). On Σ the C^{2,α} norm is O(λ^{1−α}).
2. *w is the linear solution with the remaining data* (the correction p_λ and the gauge terms). In L²-based norms f_λ has size λ^{5/2−j} in H^j. So p_λ has size λ^{9/2−σ} in H^σ×H^{σ−1}. This norm propagates. For 7/2+α < σ < 9/2 it controls C^{2,α} and tends to 0.
3. *r is the nonlinear part.* Its source is v∂²v+∂v∂v and similar terms. By 1, its j-th derivatives in L² have size λ^{9/2−j}/(λ+|t−ρ|). Time integration gives ‖r‖_{H^σ} ≤ Cλ^{11/2−σ}ln(1/λ), smaller than w. The energy estimate for the quasilinear equation closes by continuity, since ∂v and ∂w tend to 0 uniformly.

*Proof of (b).* Choose 5/2 < s < 2+α. Then C^{2,α} ⊂ H^s, and the solution depends continuously on d in H^s. Let B_i be a basis of balls, and Z_{i,n} = (0,1/n)×B_i in wave coordinates with respect to a fixed smooth metric. The set of d for which ess sup |𝒦| > Λ on Z_{i,n} (for n large enough that the solution exists) is open, as in Theorem A, and dense by (a). Intersect over i, n, and Λ. Each I⁻(p) contains some Z_{i,n}. (c) is (a) with the compactness argument of Corollary 1. ∎

- *Exact C².* Residuality in C²×C¹ itself is not claimed. The data are then only in H^s for s = 2 in general, below the classical theory.
- *Above this range.* In C^{3,α} the argument fails: focusing in three dimensions gains one power of the frequency, and no more.

### 3.1 The dimension of the orbit space

Let n be the number of space dimensions in which the data vary. Focusing gains k^{(n−1)/2}. Insertion costs λ^{2+n/2−s} in H^s.

| class | n | C^{2,α} genericity has content for | H^s genericity has content for |
|---|---|---|---|
| T² symmetry | 1 | every α ≥ 0 | s > 5/2 |
| U(1) symmetry | 2 | α > ½ | s > 3 |
| no symmetry | 3 | C^{3} and above | s > 7/2 |

The row n = 3 is proved above, apart from the border cases. The other rows are [INFERENCE]: the same count, with the constraint solved inside the class.

**So T2_TWIST_4 Theorem 4 is not a special case of a trivial fact.** For n = 1 the C² norm propagates, and growth toward the singularity is needed. But its extension to n ≥ 2 in the C² topology is trivial. (R) for C²-generic U(1)-symmetric data is thus no evidence for the physical statement.

---

## 4. The reason for amplification

### 4.1 Transport

Let γ be a null geodesic with tangent ξ = the wave covector, and A the cross-section area of the wave front along γ. For a wave a e_{ab}cos(φ/λ), e:e = 2, the leading equations are ∇_ξ e = 0 and a ∝ A^{−1/2}. This is the transport equation (iii) in Touati arXiv:2206.12318, Theorem `theo main` [CITED].

> **Lemma 2 [PROVED, algebra; script (1)].** *(a) The curvature of one short wave is a tensor of type N that is parallel along γ, times A^{−1/2}. Its own contribution to 𝒦 is 0.*
> *(b) For an observer u its size is ω²A^{−1/2}, ω = −ξ·u.*
> *(c) Two crossing waves contribute to 𝒦 the term 2λ^{−4}a₁a₂(ξ₁·ξ₂)²(e₁:e₂) times the phase factors, with e₁ and e₂ chosen orthogonal to both ξ₁ and ξ₂.*

So the growth of 𝒦 from two waves is measured by **𝒜 = (ξ₁·ξ₂)²(A₁A₂)^{−1/2}**. There is no exponential factor along one geodesic in a parallel frame. Growth has only two sources: focusing (A → 0), and a growing relative boost of the two wave vectors.

> **Proposition 1 [PROVED from [T2d] (1.1), (1.2), (1.6), and its item 5.4].** *In the T² class, for two T²-symmetric wave fronts,* **Γ₊Γ₋/N⁴ = C(f₊,f₋)·(ξ₊·ξ₋)²/R**.

*Proof.* The wave number p_± in units of Y satisfies D_±ln p_± = ½w−1. The factor Γ_± has the rate w−3/2 = 2(½w−1)+½, and e^{τ/2} = R^{−1/2}. So Γ_± = R^{−1/2}p_±²/p_±²(f_±). In the quotient metric N²(−dτ²+dY²) the two wave vectors satisfy |ξ₊·ξ₋| = 2p₊p₋/N². Multiply. ∎ (Script (4) checks the exponents.)

*Meaning.* Each wave front of this class has the area R of the orbits, so 𝒜 = (ξ₊·ξ₋)²/R. By [T2d] Lemma 2 the twist makes this unbounded at every angle. The invariant reason is the collapse of the orbit area, which every symmetric wave front must follow. Without symmetry a wave front does not have to follow any collapsing area.

### 4.2 Which boundary points have amplification

Let M be extended with a C² metric, z ∈ ∂M a future boundary point, u a continuous unit timelike field near z, and n the unit normal of Σ. For w ∈ M near z and a past null direction ℓ at w, let Ω(w,ℓ) = ω(w)/ω(Σ) be the ratio of the frequencies measured by u at w and by n at Σ. Let 𝓛(z) be the set of past null directions at z whose geodesic does not reach Σ.

> **Proposition C [PROVED].** *(a) Each ℓ ∈ 𝓛(z) is the direction of a null geodesic that stays in ∂M as long as it is in the extension. So 𝓛(z) consists of generator directions.*
> *(b) For each neighborhood V of 𝓛(z) in the sphere of null directions there are C and a neighborhood O of z such that 1/C ≤ Ω(w,ℓ) ≤ C for w ∈ O∩M and ℓ ∉ V. All finite-order derivatives of the geodesic flow from these (w,ℓ) to Σ are bounded, as far as the metric has them.*

*Proof.* (a) If the past geodesic from z enters M at a point m, then it continues to the past as a past inextendible causal curve of M. M is globally hyperbolic and m ∈ J⁺(Σ), so it reaches Σ at a finite parameter. Otherwise it stays in the closure of M and never enters M, so it stays in ∂M. (b) "The geodesic reaches Σ" is an open condition, since Σ is spacelike. So 𝓛(z) is closed, and the complement of V is compact. Continuous dependence for the geodesic equation gives the bounds. ∎

**Decision of the key step.**

| chart | frequency ratio toward the generators | short waves |
|---|---|---|
| C² extension, directions away from generators | bounded | **no amplification**, except for finite focusing |
| C² extension, generators with sup Ω = ∞ | net blueshift | amplified without bound |
| C² extension, generators with sup Ω < ∞ | no net blueshift | not amplified |
| metric only continuous | geodesics need not be unique or stable | **not decided** |

Bounded 𝒦 in the past does not decide between rows 2 and 3 by any argument I found. So the blueshift must be a hypothesis, or it must be derived from genericity. **[OPEN]**

**Examples.**
1. *Misner type horizon,* g = 2dt dx − t dx²+dy²+dz², x periodic. For geodesics with p_y = p_z = 0 that spiral toward {t = 0}, p_x is conserved and dx/ds = −2p_x/t. So Ω ~ 1/t → ∞. [PROVED; script (3): t·Ω = 0.70, 0.67, 0.67 at t = 10⁻¹, 10⁻², 10⁻³]
2. *Taub–NUT.* Take geodesics with angular momentum along the symmetry axis of the squashed sphere. The momentum p₃ is conserved, and the same two-dimensional computation gives Ω ~ 1/V(t) → ∞. [PROVED in outline]
3. *Closed generator, nondegenerate.* The ratio grows by a fixed factor e^{|κ|ℓ} in each turn, and the mean expansion is ≤ 0 ([RS2] Proposition 4 [PROJECT]). So A does not grow on average along the generator.
4. *External horizon.* A signal shrinks with the tip to the scale e^{−T} and then expands again. By [H] (4.1) and (4.2), its frequency changes by e^{(1−κ₋)T}e^{(−1+ν̄₊)T} = e^{(ν̄₊−κ₋)T}. The condition ν̄₊ < κ₋ of [H] Proposition 3 is exactly **net redshift**, Ω → 0. So short waves from Σ give no instability there. [INFERENCE from the cited rates; equal durations of the two stages are assumed.]
5. *Inner horizon of Kerr,* Λ_cosm = 0: Ω → ∞. This agrees with Sbierski arXiv:1311.2477, the theorem on the blueshift near the Cauchy horizon of subextremal Kerr [CITED: title and statement of the energy theorem only].

---

## 5. Theorem D: the energy form with H² genericity

The sup norm of the curvature is not a good partner for data norms in three dimensions. The L² norm is: it propagates at s = 2.

### 5.1 Energy gain of a wave packet

Wave action ∫a²ω dσ is conserved along a packet [CITED in the scalar case: Sbierski, Theorem `symbiosis`: the energy is −g(N,γ̇) along γ]. The curvature energy is ∫ω⁴a²dσ. So

> (5.1) **(curvature energy at p)/(curvature energy at Σ) = Ω³.** [PROVED at leading order]

The area A cancels. So focusing gives nothing, and only net blueshift counts. At Sobolev order j the gain is Ω^{2(j−1/2)}. This is the factor (j−½) of [H] (4.3).

### 5.2 Statement

For (x,v), x ∈ Σ and v a unit timelike vector at x, let σ be the maximal geodesic of M with this start. For a radius r let D_r(s) be the geodesic disc of radius r orthogonal to σ at σ(s). Put
 e_ρ(x,v) = sup{∫_{D_r(s)}|Rm|² : s, r ≤ ρ, D_r(s) compact in M}, |·| the norm of the disc normal.
For an open set O of pairs (x,v), and L, Λ, ρ > 0, let **𝓑(O,L,Λ,ρ)** be the set of data for which each σ from the closure of O has length ≤ L and e_ρ ≤ Λ.

- *If a C² extension of M has a boundary chart, then d ∈ 𝓑(O,L,Λ,ρ) for some O from a countable basis and some L, Λ, 1/ρ ∈ ℕ.* A timelike geodesic from Σ that crosses the chart has neighbors that cross it too, and the curvature is bounded near their compact paths. [PROVED]
- *𝓑 is closed in the C^∞ topology.* The length of σ and e_ρ are lower semicontinuous in d, by Cauchy stability on compact sets. [PROVED]

> **(NB), net blueshift for (d,O).** *For some (x,v) ∈ O and each N, some disc D_r(s), r ≤ ρ, has an interior point p and a null geodesic from Σ to p whose frequency ratio, measured with the disc normal at p and with n at Σ, is larger than N.*

> **Theorem D [PROVED up to estimate (5.2), which is a SKETCH].** *Let d ∈ 𝒱^∞ ∩ 𝓑(O,L,Λ,ρ) satisfy (NB). Then there are smooth vacuum data outside 𝓑(O,L,Λ,ρ) that are arbitrarily close to d in H²×H¹.*

*Proof.* Fix N, p, γ, and a Cauchy surface S that contains the disc near p. All constants below depend on them. The frequency k tends to ∞ last.
1. *Packet.* On S take a linearized vacuum wave with real phase, wave vector tangent to γ at p, frequency k, width k^{−θ} across γ, 1/3 < θ < 1/2, and fixed small length along γ. Its curvature energy in the disc is 2Λ+1. So its metric amplitude is k^{−2+θ}. Expansion in powers of 1/k solves the linearized constraints and the gauge condition to any order.
2. *Linear evolution back to Σ.* Let v be the linear solution in wave gauge. Its L² norms satisfy ‖∂^i v‖ ≤ Ck^{i−2}. Away from focal points its amplitude is k^{−2+θ}|det D|^{−1/2}, D the Jacobi matrix. Focal points on γ are isolated, with order ≤ 2. Near them the amplitude grows by at most a factor of order k^{1−2θ}, for a time of order k^{−θ}, up to small powers of k. So
  (5.2) ∫sup|v|dt ≤ Ck^{−2+θ+0}, sup|∂v| ≤ Ck^{−θ+0}. [SKETCH: stationary phase]
3. *Constraints and nonlinear remainder.* The quadratic error in the constraints is O(k^{−2+θ}) in L². As in Lemma 1, with H²×H¹ → L² in place of W^{2,q}, the correction is O(k^{−2+θ}) in H²×H¹, and each derivative costs k. The nonlinear source has the size sup|v|·‖∂²v‖+sup|∂v|·‖∂v‖. By (5.2) the remainder r has energy norm ‖∂r‖ ≤ Ck^{−2+θ+0}, plus Ck^{−1−θ+0} at focal times, with duration k^{−θ}. So sup|∂r| ≤ Ck^{−1/2+θ+0} → 0 by Sobolev embedding, and ‖∂²r‖ → 0. The quasilinear energy estimate closes on the fixed compact slab.
4. *Size on Σ.* By (5.1) the curvature energy of the packet on Σ is ≤ CΛN^{−3}+o(1). C depends on d only. After a diffeomorphism of Σ close to the identity, which removes the part of the parallel polarization along ξ, the distance to d in H²×H¹ is ≤ C(ΛN^{−3})^{1/2}+o(1).
5. *Conclusion.* The new metric converges to the old one in C¹ on the slab, so the geodesic σ and the disc converge. The packet tends weakly to 0, so energies add in the limit. So e_ρ ≥ 2Λ for the new datum, which is then not in 𝓑. Take N large. ∎

> **Corollary 2 [PROVED from Theorem D].** *Let 𝒰 be a set of smooth KID-free data that is open in the H²×H¹ topology, and suppose that (NB) holds for each d ∈ 𝒰 and each 𝓑 that contains d. Then the smooth data in 𝒰 without a boundary chart in a C² extension contain a countable intersection of sets, each open in C^∞ and dense in 𝒰 in the H²×H¹ topology.*

- *Meaning.* This is the form of [T2d] Theorem 4, item "smooth data". Smooth data with the H² topology are not a Baire space. So density of the full intersection is not claimed.
- *Why this is not trivial.* Energies at fixed time change little under H²-small perturbations of a smooth datum, by (5.1). The bounded L² curvature theorem, Klainerman–Rodnianski–Szeftel Theorem `th:main` [CITED: asymptotically flat data, maximal foliation, short time], states the nonlinear version of this bound. Theorem D does not use it.
- *What it covers.* (NB) holds at Misner type and Taub–NUT horizons. These are rotationally or translationally symmetric, so they have Killing data. Lemma 1 then needs nearby KID-free data, which exist in the setting of [RS] Corollary 1 [PROJECT].
- *What it does not cover.* (NB) fails at the external horizon (4.2, example 4). So Theorem D does not contradict the external open set, and it does not remove it.

### 5.3 Comparison with the high-frequency theorems

| source | hypotheses | use here |
|---|---|---|
| Touati 2206.12318, `theo main` [CITED] | g_λ = g₀+λg⁽¹⁾(u₀/λ)+…; g₀ near Minkowski, solves the null dust system; time [0,1]; one phase, no caustic | transport law only. Amplitude λ is too large: derivatives of order 1, not small in H^s for s ≥ 1 |
| Huneau–Luk 1706.09501, `main.thm.2` [CITED] | polarized U(1) symmetry, small data in H^{10}, several angularly separated phases, time [0,1] | not used. Same scale λ¹ |
| Sections 2 and 3 here | amplitude ≤ Cλ², any smooth background, fixed slab | the interaction of waves is of lower order, so no smallness of the background is needed |

Backreaction (the Burnett limit) belongs to amplitude λ. At amplitude λ² the limit is the vacuum background. So these theorems give no amplification, and the obstruction in [RS2] 3.6 for order λ does not apply to H² or C² topologies.

Dafermos–Shlapentokh-Rothman arXiv:1805.08764, Theorem `maintheoremINTRO` [CITED], is the closest earlier result. For the **linear** wave equation on Kerr–Newman–de Sitter space, generic data of finite energy have infinite energy at the Cauchy horizon. There the data norm and the norm that blows up have the same order, and the data norm propagates. Theorem D has the same structure, at one order higher, for the vacuum equations, without genericity in a complete space.

---

## 6. Above order 7/2, and the exact remaining steps

> **Proposition E [PROVED].** *Let s > 7/2. On each compact slab of the development of a smooth datum, an H^s×H^{s−1}-small perturbation changes the curvature by a small amount in the sup norm.*

*Proof.* Continuous dependence in H^s, and H^{s−2} ⊂ C⁰. ∎ So the order "time fixed first, then k → ∞" gives nothing for s > 7/2. Frequency, amplitude, and time must be coupled. This is the same wall as in [T2d] Section 6.

*Linear count.* If Ω → ∞ at a chart, then one fixed smooth perturbation has curvature ~ Ω²A^{−1/2} there. So the linear instability is present at every order of differentiability. What is missing is the nonlinear control near the boundary. [INFERENCE]

> **Corrected target (R₂) [OPEN].** *For a residual set of vacuum data in H²×H¹ on a closed Σ, no extension has a boundary chart in which the curvature energy of a transversal observer is bounded.*

The steps that remain, in order:
1. **(NB) for generic data [OPEN].** Show that a boundary chart with bounded curvature in its past has sup Ω = ∞, or that the data for which this fails have no interior. The past ends of the generators decide. A net redshift needs a contraction of scale along the past end. In the external example this contraction produces the curvature peaks. If "no net blueshift implies unbounded curvature in the past" holds, then (R₂) with "bounded in the past" follows for C² extensions, in the sense of Corollary 2. This implication is the exact missing lemma.
2. **Estimate (5.2)** with full proof.
3. **Extensions with continuous metric only.** Proposition C and the definition of 𝓑 use C². For Γ ∈ L¹_loc neither geodesics nor frequencies are controlled.
4. **Residuality in H²×H¹.** It needs continuous dependence at the level of the bounded L² curvature theorem on closed Σ.
5. **s > 7/2 and C^∞.** It needs item 1 and a nonlinear instability theorem up to the boundary.

---

## 7. Search for a counterexample

| candidate | topology | decision |
|---|---|---|
| any set of KID-free data with a bounded-𝒦 chart, open in H^s, 5/2 < s < 7/2, or in C^{2,α}, ½ < α < 1 | low | **excluded** (Theorems A and B) |
| Taub–NUT, Misner type | H²×H¹ | not stable: (NB) holds, Ω ~ 1/V and 1/t |
| compact horizons in general | C^∞ | nowhere dense for smooth extensions ([H] Theorem A [PROJECT]) |
| noncompact horizon with a closed nondegenerate generator | H²×H¹ | blueshift along the generator. (NB) also needs control of the last part of the geodesic down to Σ: not proved |
| external horizon | high order | open set exists; 𝒦 unbounded in the past. No counterexample to (R) |
| noncompact horizon, net redshift, bounded 𝒦 in the past | s > 7/2 | **not excluded, no example found.** It is the only type that escapes the short-wave mechanism. A contraction of scale with 𝒦 ≡ 0 near the tip would be one ([RS] Lemma 2) |
| inner horizons, Λ_cosm > 0 | sup of curvature | at the linear level bounded curvature needs (decay rate) ≥ 2κ_−, by Lemma 2 (b). This agrees with [RS] Section 5 |

No counterexample was found.

---

## 8. Status and weak points

| statement | status |
|---|---|
| Lemma 1, Theorem A, Corollary 1 | claimed; inputs: local theory, elliptic theory |
| Theorem B | claimed; parametrix and energy estimates used as standard |
| table 3.1, rows n = 1 and n = 2 | inference |
| Lemma 2, Proposition 1, Proposition C, Proposition E | claimed |
| net redshift at the external horizon | inference from the cited rates |
| Theorem D, Corollary 2 | conditional on (NB); estimate (5.2) is a sketch |
| (R) for s > 7/2 and C^∞; (R₂) | open |

1. The theorems use the closure of KID-free data. Data with Killing fields that are not limits of such data are not treated.
2. In Theorem B (b) the balls and times are measured in wave coordinates. The countable family must be chosen with respect to one fixed smooth metric.
3. Theorem D, step 2, needs a written stationary phase argument at focal points. An error there changes the admissible θ, and possibly the theorem.
4. The case s = 7/2 is not treated. A sum over dyadic scales suggests the same result as below 7/2. [INFERENCE]
5. Script: floating point and symbolic checks only. It does not test any nonlinear statement.
6. *Opened:* arXiv 2206.12318, 1706.09501, 1112.5779, 1204.1767, 1311.2477, 1805.08764 (statements only). *Not opened:* Isaacson, Choquet-Bruhat 1969, Hughes–Kato–Marsden, and Fischer–Marsden. All downloads are deleted.
7. *Search:* two web queries on rough data and generic censorship. Neither returned a form of Theorem A or B. This is not a claim of novelty.

**Supported wording:** "(R) holds for generic data in H³×H² and in C^{2,α}×C^{1,α}, ½ < α < 1, because such data have unbounded curvature at once. This gives no information on Cauchy horizons. In H²×H¹ the energy form of (R) reduces, for C² extensions, to a net blueshift hypothesis, up to one sketched estimate. (One report, no review.)"
**Not supported:** "strong censorship holds for C²-generic data" without this explanation, and "(R) is proved for smooth generic data".

**Next step.** Prove or refute the missing lemma of Section 6, item 1: a C² horizon without net blueshift has unbounded curvature in the past of its points.

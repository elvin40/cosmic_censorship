# The threshold between dispersal and visible singularity in vacuum (2027-01-01)

**Link to WCC/SCC:** the external papers describe the transition from a visible to a hidden singularity. This report treats the other side: the transition from dispersal (future complete) to their visible singularity. Both sides together give the phase diagram of weak censorship in vacuum. There is no direct consequence for SCC.

**Result:** closes the existence and the basic structure of the dispersal threshold (proved here, given the external papers; not reviewed). Does not close the nature of the threshold solution.
1. *Connection.* Some small dispersing data and the central data of the external papers with a visible singularity lie in one path component of the smooth vacuum constraint set on ℝ³ (Theorem 1).
2. *Threshold.* So every path between them contains a threshold datum. The threshold set is closed, has empty interior, and is not contained in a countable union of C¹ submanifolds of codimension ≥ 2 (Theorem 2).
3. *Structure.* The development of a threshold datum contains no closed strictly trapped surface. It has no smooth conformal future with a regular i⁺ (for data with an exact Schwarzschild end). Either it is future complete without stable decay, or a geodesic ends in finite affine time (Theorem 3).
4. *Size.* Visible singularities occur for data that are arbitrarily small in H^s×H^{s−1}, s < 3/2, and in W^{1,q}×L^q, 3 < q < ∞, with weights. Threshold data occur for arbitrarily small data in the second norm. So no small-data theorem for dispersal can use these norms (Theorem 4).

**Implication:** dispersal, visible singularity, and hidden singularity are open phases, and a codimension-one type boundary encloses dispersal. Critical solutions with two or more growing modes cannot form the whole boundary. It stays open whether dispersal and visible singularity have a common boundary point, or whether a third phase always lies between them.

**Verdict: good** for the extension of the external papers: the missing side of the diagram now has theorems. **Neutral** for WCC itself: no corrected form of WCC is proved.

One author (AI), one session, no second reader, no Lean.

Marks:
- **[P]** proved here. Every [P] that uses an [S] input is conditional on the external papers.
- **[C]** cited, with the source. "Statement read" or "not opened" is stated in Section 9.
- **[S]** read in the external papers (commit a2bbc6fd79, `build/main.tex`). [I], [II], [V], [VI] = Papers I, II, V, VI. "Lean" is written only where a Lean statement is known.
- **[Inf]** inference, not proved.

---

## 1. What the external papers give, and where they stop

| item | statement | mark |
|---|---|---|
| visible phase | For each sufficiently high J there is a nonempty set of data, open in the full Wide constraint space of level J. Every event is visible, null infinity ends at finite Bondi time, and every timelike geodesic is future incomplete | [S: VI, Theorem 10.1]; Lean form `fullyVisibleBranching` |
| center of that set | It contains smooth data with an exact Schwarzschild end, m > 0, and a smooth regular past leg | [S: I, Theorem `thm:launch` (2) and its proof; VI, Proposition `prop:smooth-leg`] |
| incoming radiation | An open set of Schwartz news leads to the visible singularity. Compact pulses are dense in it, and their early past is exactly flat | [S: I, Theorem B; II, Theorem 16.2] |
| other phases | Each of the strict phases b < B, B < b < C, and b > C is open | [S: VI, Corollary 19.2]; formal version `twoThresholds` for news |
| stability of completeness | If data on ℝ³ admit a regular past leg of order 5000, all data in a Wide neighborhood of level 1000 have a past complete development | [S: II, Theorem 15.1] |
| threshold to dispersal | "Our basins do not identify the threshold solutions of these experiments." No theorem | [S: V, Section `sec:history`] |

**Where they stop.**
- Their news theorem is local. It gives solutions for news near one reference, which has positive mass. It gives nothing along the line λ𝒩, 0 < λ < 1 (Section 7).
- All five alternatives of Paper VI contain the same two singular ends. None of them disperses.

**A point that the papers do not use.** The vacuum equations are invariant under time reversal, (h,k) ↦ (h,−k). So II, Theorem 15.1 is also a theorem on *future* completeness: large dispersing data with a regular future vertex are stable. [P, one line from S]

---

## 2. Definitions

- **Wide topology.** f ∈ H^j_{−b} means Σ_R R^{2b}‖f(R·)‖²_{H^j(1/2<|x|<2)} < ∞ over dyadic R, plus the norm on a ball. X_J is the set of vacuum data on ℝ³ with (h−δ,k) ∈ H^J_{−1/2}×H^{J−1}_{−3/2} and h complete. J is fixed and so large that VI, Theorem 10.1 holds. X ⊂ X_J is the subset of smooth data that lie in every level, with the topology of all levels.
- **Regular past leg, regular future leg.** The first is II, Definition 10.1: exact Schwarzschild end of mass m > 0, smooth conformal past boundary, and a regular vertex i⁻. Data (h,k) have a *regular future leg* if (h,−k) has a regular past leg. So i⁺ is a regular point.
- **𝓕** = data in X_J whose maximal development is future timelike and null geodesically complete. **𝓓 = int 𝓕** in X_J. This is the dispersal phase: completeness that is stable under small changes.
- **𝓥** = the open set of VI, Theorem 10.1. **𝓣r** = data whose development contains a closed strictly future-trapped surface.
- **Dilation.** D_σ(h,k)(x) = (h(σx), σk(σx)) for σ > 0. It multiplies lengths by 1/σ. It preserves X_J, 𝓕, 𝓓, and 𝓣r.
- **The norm Y.** Fix q > 3 and 1/2 < a < 1. ‖(h,k)‖_Y = ‖h−δ‖_{W^{1,q}_{−a}}+‖k‖_{L^q_{−a−1}}, with dyadic weights as above and ℓ^q summation.

**Two facts.**
1. 𝓓 ≠ ∅. Each datum with a regular future leg of order 5000 lies in 𝓓. [P from S: II, Theorem 15.1, reversed] Corvino's small time-symmetric data h_ε = δ+εp+o(ε) have a regular past leg [S: II, Section `sec:example`]. They have k = 0, so the same leg, reversed, is a future leg.
2. 𝓥∩𝓓 = ∅, since timelike geodesics in 𝓥 are future incomplete. [P from S]

**Why int 𝓕 and not 𝓕.** A complete development with an unstable long-time behavior would be in 𝓕 and not in 𝓓. Such a datum is a threshold datum. Openness of 𝓓 then holds by definition. The content is fact 1.

---

## 3. Data that are small below the scale-critical order

> **Lemma 3.1 [P from S: II, Proposition 15.2].** *Let d₁ ∈ X have a smooth regular past leg. For every ε > 0 its development contains a smooth spacelike Cauchy hypersurface S₋ that agrees with the initial surface S₀ outside a compact set, and a σ > 0, such that in suitable global coordinates the data d₋ of S₋ satisfy ‖D_σd₋‖_Y < ε. Also, for each s ∈ [1,3/2), the H^s×H^{s−1} norm of D_σd₋ on each fixed ball is < ε for suitable S₋ and σ. At s = 3/2 it stays bounded on each fixed ball.*

*Input.* Time t ≥ 0 points to the past. II, Proposition 15.2 gives coordinates (t,x) on all of [0,∞)×ℝ³, t temporal, S₀ = {t = 0}. With u = t−r, S = t+r, and H = g−(Minkowski), for large S:
- |u| ≤ δS: H = O(S^{−1}), also after ⟨u⟩∂_u, r∂_r, and angular derivatives;
- |u| ≥ ηS: |∂^kH| ≤ C S^{−1−k}log S;
- for very negative u the metric is exactly Schwarzschild, and t is the static time where r is a fixed multiple of t or larger.

*Proof.*
1. Let T be large and A ≥ 3. Let S₋ be the graph t = F(x). F = T for r ≤ AT, F = Tχ(r/(AT)) in the static region AT ≤ r ≤ 2AT, and F = 0 for r ≥ 2AT. There |F′| ≤ C/A and |F″| ≤ C/(A²T). So S₋ is spacelike for large A and T. A small compact change makes it smooth. At r ~ AT change from x to isotropic coordinates. This costs O(log T/T) in scaled units.
2. S₋ is a Cauchy hypersurface. An inextendible causal curve meets S₀ once. If it did not meet S₋, its past part would stay in the compact set {0 ≤ t ≤ F, r ≤ 2AT}. This is impossible. It meets S₋ only once, because S₋ separates the region and all crossings have the same time direction.
3. Put x = Ty, so σ = T. For |y| ≤ A: h−δ = O(log T/T). The scaled first derivatives and the scaled k are O((1+T|1−|y||)^{−1}+log T/T). Their L^q norm is O(T^{−1/q}+log T/T) for q > 1.
4. For |y| ~ A the scaled h−δ, its first derivative, and k are O(A^{−2}+log T/T). With the weights this is O(A^{a−1}) plus terms that vanish as T → ∞. For |y| > 2A the data are Schwarzschild with scaled mass O(1/T), and a < 1 gives a small weighted norm.
5. Choose first A, then T. This is the Y bound.
6. H^s on a fixed ball: the scaled field has L² size O(log T/T), H¹ size O(T^{−1/2}), and H² size O(T^{1/2}) near the cone |y| = 1. Interpolation gives O(T^{s−3/2}) for 1 ≤ s ≤ 2. The same holds for k with one derivative less. The bend contributes O(A^{−2}). ∎

**Meaning.** In the far past the incoming wave is a shell of scaled thickness 1/T and amplitude 1/T. Its amplitude is small, and only its critical norm is not small.

> **Lemma 3.2 (small Y data form a path-connected set) [P].** *There is ε₀ > 0 such that any two data d₀, d₋ ∈ X with exact Schwarzschild ends, or with (h−δ, rk) = O(r^{−1}log r) and all scaled derivatives, and with Y norm < ε < ε₀, are joined by a continuous path in X. Each datum on the path has Y norm ≤ Cε.*

*Proof.* Use the conformal method with a prescribed mean curvature that need not be constant.
1. *Seeds.* For λ ∈ [0,1] put h_λ = (1−λ)h₀+λh₋ and K_λ = (1−λ)k₀+λk₋. Let τ_λ = tr K_λ and let A_λ be the trace-free part, both with respect to h_λ.
2. *Equations.* Look for φ = 1+w and a vector field W with
 8Δφ = Rφ−|A_λ+LW|²φ^{−7}+⅔τ_λ²φ⁵, div(LW) = −div A_λ+⅔φ⁶dτ_λ.
 All operators and R belong to h_λ, and L is the conformal Killing operator. Then h = φ⁴h_λ and k = φ^{−2}(A_λ+LW)+⅓τ_λφ⁴h_λ solve the vacuum constraints.
3. *Spaces.* Let z = (w,W) ∈ Z = W^{1,q}_{−a}. The flat operators Δ and div L are isomorphisms Z → W^{−1,q}_{−a−2} for 0 < a < 1 [C: weighted elliptic theory; McOwen, Lockhart–McOwen, Bartnik 1986]. For q > 3, W^{1,q} ⊂ L^∞. Multiplication by W^{1,q} acts on W^{−1,q}. Also L^{q/2}_{−2a−2} ⊂ W^{−1,q}_{−a−2}.
4. *Sources.* R is a divergence of h^{−1}∂h plus terms quadratic in ∂h. So R and dτ_λ are O(ε) in W^{−1,q}_{−a−2}. The quadratic terms are O(ε²) in L^{q/2}_{−2a−2}. Write φ⁶dτ = d(φ⁶τ)−6φ⁵τdφ.
5. *Contraction.* The problem is z = 𝒩_λ(z) with 𝒩_λ(0) = O(ε) and Lipschitz constant O(ε) on a ball of radius Cε. So there is exactly one solution z_λ in this ball. It depends continuously on λ.
6. *End points.* At λ = 0 and λ = 1 the seeds already solve the constraints. So z = 0 is a solution, and by uniqueness it is z_λ. The path ends at d₀ and d₋ exactly.
7. *Regularity.* Elliptic regularity gives smoothness. Scaled interior estimates on dyadic annuli give (w,W) = O(r^{−a}) with all scaled derivatives, and the same for differences. Since a > ½, the path is continuous in every level of the Wide topology. ∎

> **Lemma 3.3 [P].** *Let S₀, S₋ be smooth spacelike Cauchy hypersurfaces of one development that agree outside a compact set. Then their data are joined by a continuous path in X. Every datum on it has the same development.*

*Proof.* By Bernal–Sánchez (Lett. Math. Phys. 77, 2006) there are Cauchy temporal functions τ₁, τ₂ with S₀ = {τ₁ = 0} and S₋ = {τ₂ = 0} [C]. Put f_s = (1−s)τ₁+sτ₂. Its differential is timelike for every s, since both differentials lie in the same open cone. Along an inextendible causal curve f_s increases strictly. It is finally positive to the future and finally negative to the past, since this is true for τ₁ and τ₂. So {f_s = 0} is a Cauchy hypersurface. Where S₀ and S₋ agree, f_s = 0 for all s. So the hypersurfaces are fixed outside a compact set, and they vary smoothly by the implicit function theorem. Two markings of the last surface differ by a compactly supported diffeomorphism of ℝ³. This group is path connected (Cerf) [C]. ∎

---

## 4. Theorem 1: one connected family from dispersal to the visible singularity

> **Theorem 1 [P, from S].** *Let d₁ ∈ X have a smooth regular past leg, for example the smooth center of 𝓥. Let ε > 0. There are d₀ ∈ 𝓓 with ‖d₀‖_Y < ε and a continuous path λ ↦ d_λ, 0 ≤ λ ≤ 1, in X from d₀ to d₁. For some λ₁ ∈ (0,1):*
> - *for λ ≥ λ₁ the development of d_λ is homothetic to that of d₁;*
> - *for λ ≤ λ₁ the data are the explicit family of Lemma 3.2, with Y norm ≤ Cε.*

*Proof.* Take d₋ and σ from Lemma 3.1. Take d₀ = h_ε′ with k = 0 and ε′ small. It is in 𝓓 by fact 1 and small in Y. Join d₀ to D_σd₋ by Lemma 3.2. Join D_σd₋ to d₋ by the dilations D_{σ′}, 1 ≤ σ′ ≤ σ. Join d₋ to d₁ by Lemma 3.3. ∎

**Remarks.**
- *Natural one-parameter family.* For λ ≤ λ₁ the family is "fixed wave profile, variable strength", with the conformal correction. It is the analog of the families used in numerical critical collapse.
- *Start at Minkowski data.* Lemma 3.2 also allows d₀ = (δ,0). Then the first stability step needs a theorem for all small Wide data. Bieri's theorem covers maximal data [C]. The seeds here are not maximal in general. So the small Corvino data are the safer start.
- *Known result.* Marques proved that the trace-free asymptotically flat vacuum data on ℝ³ are path connected (arXiv:0907.2444, abstract and Section 1) [C]. It is not used, because the data of 𝓥 are not known to be maximal.
- *Other phases.* The theorem holds for every d₁ with a regular past leg, whatever its future is. For the pulse solutions of VI, Theorem 16.1 (hidden singularity), the end is not stationary. VI, Section `s:KA1b` states half-space coordinates with the same late-time estimates. So I expect the same conclusion for b > C. [Inf; not checked line by line]

---

## 5. Theorem 2: the threshold set

Put **∂𝓓** = boundary of 𝓓 in X_J. Call its elements *threshold data*.

For a path with d₀ ∈ 𝓓 and d₁ ∉ 𝓓 define λ\* = sup{λ : d_μ ∈ 𝓓 for all μ ≤ λ}.

> **Theorem 2 [P, from S].**
> - *(a) ∂𝓓 is closed, nonempty, and has empty interior. It is invariant under dilations. It is disjoint from 𝓓, from 𝓥, and from every open set that does not meet 𝓓.*
> - *(b) On every path in X_J from 𝓓 to 𝓥: 0 < λ\* < 1 and d_{λ\*} ∈ ∂𝓓. On the path of Theorem 1, λ\* ≤ λ₁. So threshold data exist with Y norm ≤ Cε for every ε > 0.*
> - *(c) Let S₁, S₂, … be C¹ submanifolds of X_J of codimension ≥ 2. Then ∂𝓓 is not contained in ∪S_n. Between d₀ and d₁ of Theorem 1 there is a path that avoids all S_n, and it contains a threshold datum.*
> - *(d) Let E be a topologically embedded n-dimensional connected manifold in X_J that meets both 𝓓 and the complement of 𝓓‾. Then ∂𝓓∩E has topological dimension ≥ n−1. So its Hausdorff dimension in every compatible metric is ≥ n−1.*

*Proof of (a), (b).* 𝓓 is open, so ∂𝓓 = 𝓓‾∖𝓓 is closed and has empty interior. λ\* > 0 since d₀ ∈ 𝓓 and 𝓓 is open. d_{λ\*} is a limit of points of 𝓓. It is not in 𝓓, since otherwise 𝓓 would contain d_μ for μ slightly above λ\*. 𝓥 is open and disjoint from 𝓓, so d_{λ\*} ∉ 𝓥 and λ\* < 1. On the path of Theorem 1 the data with λ ≥ λ₁ are incomplete to the future, so λ\* ≤ λ₁. Data with λ ≤ λ₁ have Y norm ≤ Cε. ∎

*Remark.* I do not claim λ\* < λ₁. It would follow if the visible phase is open at D_σd₋ also, with a loss of derivatives.

*Manifold structure for (c).* X_J is a Hilbert submanifold.
- At level H²×H¹ this is Bartnik, gr-qc/0402070, Theorem 3.12. The cokernel vanishes by his Theorem 3.6: a Killing initial data set with decay o(r^{−1/2}) is zero [C, statements read].
- At level J the same proof works. The conformal variations of Lemma 3.2 give an elliptic, hence Fredholm, operator. So the range of the linearized constraint map is closed with finite codimension. An element of the annihilator satisfies the overdetermined equation DΦ\*ξ = 0. So it is regular, it decays, and it vanishes. [P, outline]

*Proof of (c).*
1. *One chart.* Work in a convex open set U of the model Hilbert space. X_J is separable, so ∪S_n is a countable union of closed sets 𝒞 of this type: 𝒞 ⊂ {𝓖 = 0} for a C¹ map 𝓖 to ℝ², and there are fixed e₁, e₂ such that D𝓖(x)[e₁,e₂] is invertible for all x ∈ 𝒞.
2. Let G be the set of pairs (p,p′) ∈ U×U whose segment (1−t)p+tp′ meets 𝒞 at some t ∈ [0,½]. G is closed. Fix (p,p′) and put g(t,s) = 𝓖((1−t)(p+s₁e₁+s₂e₂)+tp′). At points of 𝒞, ∂_sg = (1−t)D𝓖[e₁,e₂] is invertible. So the relevant zeros lie on countably many C¹ curves s = s(t) in ℝ². They form a set of measure zero in ℝ². So G has empty interior.
3. For t ∈ [½,1] move p′ instead. So the pairs whose segment meets 𝒞 form a closed set without interior.
4. *Chain.* Cover the path of Theorem 1 by finitely many convex charts U₁,…,U_N, with points p_i ∈ U_i∩U_{i+1}, p₀ ∈ 𝓓, and p_N ∈ 𝓥. By Baire's theorem, for a residual set of nearby tuples (p₀,…,p_N) every segment avoids every 𝒞. Keep p₀ in 𝓓 and p_N in 𝓥, which are open.
5. This path avoids ∪S_n. By (b) it contains a point of ∂𝓓. ∎

*Proof of (d).* ∂𝓓∩E separates E. A subset of dimension ≤ n−2 does not separate a connected n-manifold (Hurewicz–Wallman, Chapter IV) [C]. ∎

> **Corollary 5.1 [P; the last step uses the positive mass theorem with rigidity, C].** *There are threshold data that are not flat. For each m > 0 there is a threshold datum with rest mass m.*

*Proof.* Let Z be the set of data with flat development. Near z ∈ Z take two Gauss–Codazzi curvature components at one point as a map 𝓖 to ℝ². 𝓖 = 0 on Z. D𝓖 is onto at z, because linear vacuum waves with compactly supported data have arbitrary electric Weyl tensor at a point. So Z is covered by countably many submanifolds of codimension 2. Use (c). A datum that is not flat has rest mass > 0. ∂𝓓 is invariant under dilations, and these take every positive value of the mass. ∎

---

## 6. Theorem 3: what a threshold development looks like

> **Theorem 3 [P, from S: II, Theorem 15.1].** *Let d\* ∈ ∂𝓓 with maximal development M\*.*
> - *(a) M\* contains no closed strictly future-trapped surface. More generally, 𝓓‾∩𝓣r = ∅. Also, no Cauchy hypersurface of M\* contains a compact domain Ω with smooth, strictly outer trapped boundary.*
> - *(b) d\* has no regular future leg. So if d\* has an exact Schwarzschild end, M\* has no smooth conformal future with a regular vertex i⁺.*
> - *(c) Exactly one of these holds:*
> 1. *(infinite time) M\* is future timelike and null complete, and arbitrarily small changes of d\* give incomplete developments;*
> 2. *(finite time) M\* has a future incomplete timelike or null geodesic.*
> - *(d) Let d_n ∈ 𝓓, d_n → d\*. In case 2, suppose that the curvature in a parallel frame is unbounded along an incomplete geodesic of affine length ℓ. Then there are geodesics γ_n in the complete developments of d_n, with initial data that converge, such that the supremum of this curvature on γ_n∩[0,ℓ] tends to ∞.*

*Proof of (a).*
1. Let S ⊂ M\* be closed and strictly trapped. S and a causal diamond region between it and the initial surface are compact. By Cauchy stability nearby data have a development with a strictly trapped surface near S. So 𝓣r is open.
2. Points of 𝓓 near d\* would be in 𝓣r. By Penrose's theorem (noncompact Cauchy surface, vacuum) their developments have a future incomplete null geodesic. This contradicts 𝓓 ⊂ 𝓕.
3. For Ω: strict outer trapping is also open. Suppose that a development is future null complete and contains such an Ω. The outer generators from ∂Ω have initial expansion ≤ −c < 0, so they leave ∂J⁺(Ω) before the affine time 2/c. So ∂J⁺(Ω) is compact. It is a closed achronal topological hypersurface. Projection along a timelike field embeds it in the connected noncompact Cauchy surface as an open and compact set. This is impossible. ∎

*Proof of (b).* II, Theorem 15.1, reversed in time, would put d\* in 𝓓.
*Proof of (c).* In the complete case d\* ∈ 𝓕∖int 𝓕.
*Proof of (d).* For each N choose s_N < ℓ with curvature > N at γ(s_N). The segment up to s_N is compact. Apply Cauchy stability to it. ∎

**Consequences.**
- *Named estimate that fails.* In case 1, M\* must violate the hypotheses of II, Theorem 15.1. So either the end is not in the class treated there, or the conformal vertex i⁺ is not regular. A threshold solution cannot be "complete, with regular i⁺, and only slowly small".
- *Loss of uniformity.* Let ρ(d) be the radius of the largest ball about d in 𝓕. Then ρ(d_μ) ≤ dist(d_μ,d_{λ\*}) → 0 as μ → λ\*. So every constant of stability diverges along the path. [P, one line]
- *Loss of compactness.* Suppose d_μ has regular future legs for μ near λ\*. Then their conformal compactifications have no subsequence that converges to a regular leg with data d\*. [P, from (b)]
- *Peaks of curvature.* (d) is the rigorous part of the observation of Garfinkle and Duncan that the maximal curvature on the dispersing side diverges at the threshold. It gives no exponent.
- *Finite time or infinite time?* Both remain possible. The numerical critical solutions (collapse to a point in finite proper time) belong to case 2. Extremal Kerr (Kehle–Unger, Conjecture 5) is compatible with (a), since it has no strictly trapped surface, but its relation to ∂𝓓 is open. [Inf]
- *Hidden phase.* Each development with b > C contains strictly trapped spheres [S: VI, Theorem A (3)]. So these data have a positive distance from 𝓓, and no threshold datum looks like them. [P]

---

## 7. Incoming radiation: what is missing

The natural line is 𝒩_λ = λ𝒩₁, with 𝒩₁ a compact pulse in the open set of I, Theorem B. News fields form a linear space, so no connectivity problem exists.

- *Energy.* The incoming energy is exactly λ²∫⅛|𝒩₁|², averaged over the sphere [S for the flux formula: I, Theorem B]. So it increases strictly in λ.
- *Scaling.* 𝒩(v) ↦ 𝒩(σv) changes lengths by 1/σ and preserves dispersal. So each bound for λ\* must use a scale-invariant quantity of 𝒩₁, or an infimum over σ.
- *Missing statement (E).* Every compact pulse has a universal retarded solution that is the development of smooth Wide data. II, Theorem 16.2 gives this only near a reference with m > 0. So it also does not cover λ → 0.
- *Possible route to (E) [Inf].* (1) The flat region before the pulse. (2) A characteristic problem in a narrow strip along past null infinity (II, Theorem 13.1, or the results cited there). (3) The region near spatial infinity, with data on an ingoing cone and on past null infinity (Kadar–Kehrberger, arXiv:2501.09814, abstract). The match of the hypotheses was not checked.

> **Proposition 7.1 [P, conditional on (E), on continuity of the data in 𝒩, and on λ𝒩₁ ∈ 𝓓 for small λ].** *Theorem 2 (a), (b), (d) and Theorem 3 hold on the line λ𝒩₁, with 0 < λ\* < 1.*

*Proof.* The line maps to a path in X_J from 𝓓 to 𝓥. ∎

**Lower bound for λ\* on data.** Let N be a norm whose ε_N-ball about flat data lies in 𝓓. Then inf_σ N(D_σd\*) ≥ ε_N for each threshold datum. [P: 𝓓 is invariant under dilations] Theorem 4 says which N cannot have this property.

---

## 8. Theorem 4: no small-data theorem below the critical order

> **Theorem 4 [P, from S].** *For every ε > 0, 3 < q < ∞, ½ < a < 1, and 1 ≤ s < 3/2 there is a smooth vacuum datum on ℝ³ with an exact Schwarzschild end whose norm in W^{1,q}_{−a}×L^q_{−a−1} and whose norm in H^s_{−a}×H^{s−1}_{−a−1} are < ε, and whose development is homothetic to one of 𝓥: every event is visible, and null infinity is incomplete. There is also a threshold datum of Y norm < ε. So no neighborhood of flat data in these norms is contained in 𝓓 or in 𝓕.*

*Proof.* Lemma 3.1 for d₁ ∈ 𝓥. The weighted H^s bound follows as in steps 4 and 6 there. Theorem 2 (b) gives the threshold datum. ∎

- **Sharpness.** h−δ ∈ H^{3/2}, k ∈ H^{1/2} is the scale-invariant order. There the norm of the constructed data stays bounded and is not small. So the theorem does not decide the critical order.
- **No conflict with known results.** Christodoulou–Klainerman, Lindblad–Rodnianski, and Bieri use more derivatives with weights. The data of Lemma 3.1 are not small in those norms: their H² norm grows like T^{1/2}.
- **Relation to short pulses.** That large short-pulse data can be small in low norms is known from Christodoulou's work on trapped surfaces [C, not opened]. New here is the same fact for visible singularities and for threshold data.
- **Use for low-order censorship.** The statement "complete null infinity is dense at low order" (`LOW_REGULARITY_WCC.md`) is not contradicted. Theorem 4 only says that visible singularities also accumulate at flat data at order s < 3/2.

---

## 9. Critical collapse and the conjectured phase diagram

### 9.1 Sources

| source | content | opened |
|---|---|---|
| Pretorius, arXiv:2612.21206 | axisymmetric numerics. The generic threshold solution has twist. Twist-free critical solutions are unstable to cross-polarized waves. Bifurcation occurs. Self-similarity is approximate | abstract |
| Baumgarte–Gundlach–Hilditch, arXiv:2606.27431 | approximately discretely self-similar threshold solutions, no evidence for a unique one | abstract |
| Bartnik, gr-qc/0402070 | Hilbert manifold of constraint solutions | statements 3.6, 3.12 |
| Marques, arXiv:0907.2444 | path connectedness of trace-free data | Theorems 1.2, 1.3, abstract |
| Bieri (through Shen, arXiv:2310.07483, Theorem 1.6) | global stability of Minkowski space for maximal data of weak decay | statement in Shen |
| Luk–Oh, arXiv:2108.13379, Theorem 1.3 | stability of large dispersive solutions. Not used, because its topology is stronger than Wide | statement |
| Corvino, Bernal–Sánchez, Cerf, Hurewicz–Wallman, Penrose 1965, McOwen, Lockhart–McOwen, positive mass theorem | as used above | not opened |

### 9.2 Number of growing modes

Let a critical solution have N growing modes modulo gauge and shift of the singular point. If a stable manifold theorem holds, the data that converge to it form a C¹ submanifold of codimension N.

> **Corollary 9.1 [P, from Theorem 2 (c)].** *Suppose that the data attracted to each member of a countable family of critical solutions form a C¹ submanifold of codimension ≥ 2. Then this family does not account for all threshold data. A generic path from 𝓓 to 𝓥 avoids all of them and still has a threshold datum.*

- So thresholds need at least one of these: solutions with exactly one growing mode, an uncountable family, or behavior without a limit solution.
- This agrees with Pretorius: a twist-free critical solution has a second growing mode in the full class. So it should not be seen in generic families. [Inf]
- The repository's criteria give instability (N ≥ 1, or more modes than Killing directions). A visible singularity with N = 1 is a candidate for ∂𝓓. One with N ≥ 2 is excluded as the generic threshold. [Inf; the vacuum stable manifold theorem is open]
- The solutions in 𝓥 have no growing mode [S: V, Theorem `thm:regenerate`, in its class]. So they are never threshold data. This is consistent with 𝓥∩∂𝓓 = ∅.

### 9.3 Conjecture

Let 𝓗 be the interior of the set of data with complete null infinity and a nonempty black region.

> **Conjecture (phase diagram).**
> 1. *𝓓, 𝓥_vis (finite last Bondi time in some direction), and 𝓗 are open, and the union of their closures is X_J.*
> 2. *On a generic path each crossing between two phases is isolated.*
> 3. *Dispersal | hidden: the threshold solution shrinks to a point in finite proper time, or it is a stationary extremal limit. It has one growing mode.*
> 4. *Dispersal | visible: ∂𝓓∩∂𝓥_vis ≠ ∅. Its generic points have a visible singular end with one growing mode. One sign of the mode leads to dispersal, and the other to the stable visible collapse.*
> 5. *Visible | hidden: the contact phase b = C of Paper VI.*

| part | status |
|---|---|
| 𝓓 contains an open set around each datum with a regular future leg | theorem of theirs, read in reversed time [S] |
| visible and hidden phases have nonempty interior | theirs [S] |
| visible and hidden thresholds on their chart, B < C | theirs [S]; formal statement for news |
| small data in 𝓓 and the center of 𝓥 lie in one component; ∂𝓓 meets every path between them | **proved here** |
| ∂𝓓 has size of codimension one; higher codimension is not sufficient | **proved here** |
| threshold developments have no strictly trapped surface and no regular i⁺ | **proved here** |
| the same for paths from 𝓓 to the hidden phase | proved here for d₁ with a regular past leg; for their pulse data [Inf] |
| items 1 to 4: density, isolated crossings, number of modes, common boundary | open |

**About item 4.** On each path let λ\* be the first exit from 𝓓 and λ\*\* the last entrance into 𝓥. Then λ\* ≤ λ\*\*. Theorem 2 does not give equality. A black hole phase could lie between them on every path. This is the main open question after this report.

---

## 10. Search for counterexamples

| statement | attack | outcome |
|---|---|---|
| fact 1 | the reversed theorem needs a regular *past* leg of (h,−k) | Corvino data have k = 0. No problem |
| Lemma 3.1 | the wave is large inside the cone at time T | excluded: the bound for u ≥ ηS is O(S^{−2−k}), so the early region is almost flat |
| Lemma 3.1 | q = ∞ or s = 3/2 | the claim fails there: k does not tend to 0. So q < ∞ and s < 3/2 are necessary for this method |
| Lemma 3.1 | the surface S₋ meets the singular region | no: it lies to the past of S₀ |
| Lemma 3.2 | q ≤ 3 | W^{1,q} ⊄ L^∞, and the contraction fails. Only q > 3 is claimed |
| Lemma 3.2 | nonconstant mean curvature destroys uniqueness | possible for large data. Here uniqueness is claimed only in a small ball |
| Lemma 3.2 | the path leaves the Wide class at infinity | excluded by a > ½ |
| Lemma 3.3 | convex combinations of time functions give surfaces that are not Cauchy | excluded: both functions change sign on every inextendible causal curve |
| Theorem 1 | the visible phase and the dispersing data lie in different components of the constraint set | excluded for data with a regular past leg. Open for other data |
| Theorem 2 (b) | λ\* is the unique transition | false in general, and not claimed. The path can return to 𝓓 |
| Theorem 2 (b) | strict inequality λ\* < λ₁ | not proved. Only λ\* ≤ λ₁ is claimed |
| Theorem 2 | ∂𝓓 consists of complete solutions only, and is an effect of the definition by interior | possible in principle (case 1 of Theorem 3). Not excluded |
| Theorem 2 (c) | codimension 1 submanifolds | the claim is false for them, as expected |
| Theorem 2 (c) | the limit at t = 1 in the coefficient (1−t) | avoided by splitting the segment at t = ½ |
| Theorem 3 (a) | marginally trapped surfaces at the threshold | not excluded. Only strict trapping is open |
| Theorem 3 (a) | trapped surfaces form after infinite time for d_n | irrelevant: developments in 𝓕 contain none at all |
| Theorem 3 (d) | incomplete geodesic with bounded curvature (a Cauchy horizon) | not excluded. It is an additional hypothesis in (d) |
| Theorem 4 | conflict with small-data theorems | none: those norms have more derivatives |
| Corollary 5.1 | all threshold data are flat | excluded by (c) |

**No counterexample found** to the statements in their final form. One first version was too strong (λ\* < λ₁), and it was weakened.

---

## 11. Weak points for a referee

1. **Dependence on II, Theorem 15.1 and Proposition 15.2.** Only the statements and part of the proof of 15.2 were read. Theorem 15.1 is used in reversed time.
2. **The hypothesis "level J Wide" in VI, Theorem 10.1.** I use it for all data in X_J, and not only for smooth data, in Theorem 2 (c). The statement says "all level-j Wide data". If it covers only smooth data, (c) needs a version in the Fréchet space.
3. **Hilbert manifold at level J.** Only an outline is given. Bartnik's theorem is for H²×H¹.
4. **Weighted elliptic theory in W^{1,q}** is cited and was not opened.
5. **Novelty.** Prior work on a vacuum dispersal threshold theorem was searched in `PRIOR_WORK_AFTER_COUNTEREXAMPLE.md` and was not found. For Theorem 4 only two short arXiv queries were made here. They returned no match. This is not sufficient for a claim of novelty.

**Next steps, in order of value.**
1. Common boundary point of 𝓓 and 𝓥 (item 4 of the conjecture).
2. Statement (E), which would give the clean one-parameter family λ𝒩₁.
3. Exclude case 1 of Theorem 3, or give an example.
4. The critical order s = 3/2 in Theorem 4.

Downloads were kept outside the repository, were not executed, and are deleted.

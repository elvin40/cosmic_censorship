# Review of FLAT_KASNER.md: the flux criterion in harmonic time and the Gowdy corollary (2027-01-01)

**Link to WCC/SCC:** strong cosmic censorship in Christodoulou's formulation asks that the maximal development has no extension with continuous metric and locally square-integrable connection. FLAT_KASNER.md claims a criterion that uses no preprint: in harmonic time, a vacuum development with compact slices has no extension with continuous metric and locally integrable connection through its singular end if, in each boundary chart, the integral along vertical curves of (mean contraction rate minus contraction in the direction of motion) diverges on a set of curves of positive measure. It also claims a corollary for every smooth T³ Gowdy solution.

**Overall result:** Theorem 1 holds. Theorem 2 holds, and one of its two hypotheses (the common limit of t) is not needed. Corollary 3 holds, and the preprint can be removed from its proof. Example 5 holds with one change of wording. The logic of Proposition 6 is consistent with the quoted statements; the preprint's proofs are not checked. One control in the report is false as written (Section 2.4). The C² version of Corollary 3 is already in arXiv:2308.00080v4, Theorem 2.1, which the report lists as "title only".
**Implication:** Theorem 2 and Corollary 3 may be recorded at level [B], with the corrections in Section 7. The criterion is for spacelike, big-bang-type ends. It cannot decide the Cauchy horizons inside black holes, because there the connection can be locally integrable without being square integrable.
**Verdict: good** for the two statements; **neutral** for the conjecture without symmetry (the divergence hypothesis, statement (W), is open there).

One reviewer (AI), one session. Marks: **[D]** derived again here; **[C]** checked by computation (`review_flat_kasner/check.py`, `check.log`); **[R]** read in the source; **[N]** not checked.
Sources opened: [Ann] Ringström, Ann. Math. 170 (2009) 1181 (journal PDF); [P] hexagon:2612.10818v2 (Sections 6, 75, 81 and 20 to 23 in part); [CU] arXiv:2308.00080v4; [CL] Chruściel–Lake gr-qc/0307088; [CC] Chae–Chruściel gr-qc/0305029 (Section 10 in part); arXiv:2609.05167 (introduction); arXiv:2507.23097, 1801.06037, hexagon:2612.02729v1 (statements). All copies were deleted.

## 1. Theorem 1 (spacelike tangent planes)

| step | verdict |
|---|---|
| Lemma 1.1, future part | **holds** [D]. A curve from p cannot reach the other side of the graph without meeting a graph point, and graph points are not in M. With \|a\| < 1, σ ≤ C′h, so the curve stays in a small box |
| Lemma 1.1, past part | **holds** [D]. The set {x⁰ = −h′, \|x\| ≤ (1+ε)h′ + Ch} is below the graph, since f ≥ −\|a\|(1+ε)h′ − o(h′) > −h′. It is compact in M; d(Σ₀,·) is finite and continuous because Σ₀ is a Cauchy surface |
| choice of S′ and K₀ | **holds** [D]. The constants depend on z₀. S is a countable union of sets with uniform constants, and Σ₀ is a countable union of compact sets. So a set S′ of positive (outer) measure has one constant and one K₀. This is countable additivity; Egorov's theorem is not needed |
| concavity of J^{1/3}, limit of J at s\* | **holds** [D] before the cut parameter, for Ric(V,V) ≥ 0 |
| Vol(A_r) ≥ c\|S′\|r, and the volume in normal coordinates | **holds** [D]; the cut locus has measure zero |
| τ(ν_x(s)) ≥ s\*(x) − s, so 1_{A_r} ≠ 0 only for s ≥ s\* − r | **holds** [D] |
| the cases s\* = ∞ and ν_x(s\*) ∈ M give 0 | **holds** [D] |
| bound of the average, limit r → 0 | **holds** [D]. J ≤ (1+m sup\|θ\|/3)³ on s ≤ m and K₀ has finite area. Use the reverse Fatou lemma |
| "J → 0 if \|σ\| ≥ c/(s\*−s) on a set of infinite logarithmic measure" | **holds** [D]. For y = J^{1/3}, y″ ≤ −c₁\|σ\|²y, and a finite limit y > 0 forces ∫(s\*−s)\|σ\|²ds < ∞ |

**Theorem 1 holds.** The constant 1/3 is for three space dimensions.

## 2. Theorem 2 (flux criterion)

### 2.1 Setting and regularity
W = {−d₀ < s < f(z), z ∈ D} ⊂ M, graph f ⊂ ∂M, f Lipschitz, ∂_s uniformly timelike for g̃, g̃ continuous on the closure. In W the metric is the smooth metric g, in a smooth chart of M̃. So:
- **No chain rule for W^{1,1} functions is needed.** All derivatives along the vertical curves are taken inside W, where everything is smooth. The low regularity enters in one place: ∫_W |Γ| < ∞. By Fubini, c(z) = ∫|Γ|ds < ∞ for almost every z. [D]
- The distributional connection of g̃, restricted to the open set W, is the classical one. So Γ ∈ L¹_loc(M̃) gives ∫_W|Γ| < ∞ after D and d₀ are made smaller. Smooth changes of chart preserve the condition. [D]
- **Harmonic time is used only in the development**, on J⁻(W)∩J⁺(Σ₀). Nothing is assumed about t in the extension. [D]

### 2.2 Line by line

| step | verdict |
|---|---|
| dE/ds = −g(∇_s∂_s,n) − E a(u) + K(u,u) | **holds** [D] |
| n(ln N) = −θ from □t = 0 | **holds** [D]: n/N is divergence free, and div n = −θ |
| (2.1): the acceleration cancels; dt = (E/N)ds | **holds** [D][C]. −a(u) from ln E and +a(u) from ln N. The cancellation is special to harmonic time |
| \|g(∇_s∂_s,n)\|/E ≤ C\|Γ\| | **holds** [D]. ∂_s is uniformly timelike, so the chart components of the unit vector n are ≤ CE, for each boost |
| EN ≤ C(z)e^{−I} | **holds** [D]; EN is bounded on the compact bottom of W |
| level sets are graphs over D, dσ = √\|det g̃\|dz/E | **holds** [D], for the levels t₁ that all curves reach |
| μ(level ∩ W) ≤ μ₀ | **holds with a definition to add** [D]. If Σ₀ is not a level of t, μ on Σ₀ must be the flux of ∇t. The integral curves of ∇t from W to the past reach Σ₀, and each meets a level once |
| Fatou's lemma, conclusion (2.2) | **holds** [D] |

**Theorem 2 holds. It uses no field equation and no dimension.** Only the remark κ − λ_max ≥ −(2/3)N²R₊/κ uses the vacuum constraint. That remark holds; 1/2 in place of 2/3 is also correct [D][C].

### 2.3 The hypothesis "t has one common limit" is not needed
If the levels of t are compact Cauchy surfaces that exhaust the end, the hypothesis holds automatically. Otherwise it excludes, for example, a time function that stays finite at part of a null boundary. It can be removed:

> **Proposition [D; one reader].** *In Theorem 2 omit the common limit. Then for almost every z, lim inf of I along the line over z, as s → f(z), is finite.*

*Proof.* Let T be a smooth time function of M whose levels are spacelike Cauchy surfaces. Each line is future inextendible, so T → ∞ along it. For large j the level {T = j} is a graph s = h_j(z) over D, and h_j → f. The flux of X = −∇t = n/N through this graph is ∫√|g| ξ(X) dz with ξ = ds − dh_j, and it is at most μ₀, since each integral curve of X meets a Cauchy surface once. The graph is spacelike, so ξ is a timelike covector: ξ = −a n♭ + b with b(n) = 0, |b| < a. From 1 = ξ(∂_s) = aE + b(u) ≤ 2aE it follows that ξ(X) = a/N ≥ 1/(2EN). So ∫_D dz/(EN)(h_j(z),z) ≤ Cμ₀. Use EN ≤ C(z)e^{−I} and Fatou's lemma. ∎

What remains as hypotheses: □t = 0 with timelike gradient on J⁻(W)∩J⁺(Σ₀), and μ₀ < ∞. **The second is essential** (Section 2.4). M can be replaced by a globally hyperbolic open subregion that contains W and the past of W up to a Cauchy surface of the subregion.

### 2.4 Exact solutions

| solution | known | criterion |
|---|---|---|
| Kasner, not flat | no continuous extension | N = T, κ = 1, t = −ln T. The integrand is 1 − Σpᵢvᵢ² ≥ 1 − p_max = 1/(1+u+u²) > 0 for **every** curve, in every chart and for each boost. So I → ∞. **Agrees** [D][C] |
| flat Kasner (0,0,1) | extendible | In the chart w dy²+dw dy: EN = 1/2 on each vertical curve, and the integral is ≤ 2cw₀. In the Minkowski chart the integrand is T²/T₀², with finite integral for x₀ ≠ 0. For the single line x₀ = 0, I = t → ∞. So "almost every" cannot be replaced by "every". **Agrees** [D][C] |
| Schwarzschild, r → 0 | no continuous extension (Sbierski) | On the interior t = (2M)^{−1}ln((2M−r)/r), k = (−M, 2M−r, 2M−r), rates → (−1/3, 2/3, 2/3). The past of a chart meets a bounded part of r = r₁, so μ₀ < ∞. I → ∞. **Agrees** [D][C] |
| Schwarzschild, toward the horizon; Taub–NUT; exact Reissner–Nordström Cauchy horizon | extendible | At a simple zero of F the rates tend to the flat state, 1−v² = O(F), dt = O(dr/F). I is finite. **Agrees** [D] |
| polarized Gowdy, v = 1 on an interval | extendible | the metric over the interval is flat Kasner. **Agrees** [D] |
| contracting Milne, n = 3, hyperbolic slices ℍ³ | extendible (Minkowski) | EN = \|T₀\|T² → 0 and I → ∞. No contradiction: the past of a chart has infinite volume in ℍ³, so μ₀ = ∞ [D] |
| de Sitter, flat slicing ℝ³, toward infinite contraction | extendible | I → ∞, μ₀ = ∞. The same [D] |

**Correction to the control in Section 2 of the report.** "Flat FLRW, n ≥ 2: … excluded" is false without μ₀ < ∞; de Sitter space in the flat slicing is a counterexample. It is correct for torus slices, and for ℝⁿ slices if the past of the chart is bounded in the slice (particle horizon).

### 2.5 L¹ and L² connections
- L²_loc ⊂ L¹_loc on compact sets. So "no extension with Γ ∈ L¹_loc" implies "no extension with Γ ∈ L²_loc". **The report uses the correct direction.**
- The criterion is stronger than Christodoulou's class requires, and so it is not applicable in some cases where the conjecture is expected to hold. For weak null singularities of charged spherically symmetric black holes, Dafermos found coordinates in which the metric is continuous and the Christoffel symbols are in L¹_loc but not in L^s_loc for s > 1 (quoted in arXiv:2609.05167, introduction [R]). Such an extension is in the class of Theorem 2. So the integral (2.2) cannot diverge there under the hypotheses of the theorem. **The criterion does not apply to inextendibility through Cauchy horizons of Kerr or Reissner–Nordström type that holds only in L².**

### 2.6 Relation to astra 45.1
`astra/ROUND4_VOLUME.md` 45.1: for compact slices of any foliation, liminf V(t)exp∫B = 0 with B = max N(‖S‖+|a|) excludes extensions with integrable connection. The comparison of volume and tilt is the same. Theorem 2 removes the acceleration and the supremum, but only in harmonic time. 45.1 has no gauge condition. So "sharper in harmonic time" is correct, and neither statement contains the other.

## 3. Corollary 3 (all smooth T³ Gowdy solutions)

| step | verdict |
|---|---|
| τ harmonic, dμ = dθdσdδ, rates (1±\|U\|)/2 and κ−1, κ = (3+\|U\|²+\|J\|²)/4 | **holds** [C], with [Ann] (1), (4) |
| κ − k(v,v) ≥ min{((\|U\|−1)²+\|J\|²)/4, 3/4} | **holds** [D][C] |
| θ_∞ exists, is continuous, \|θ−θ_∞\| ≤ e^{−τ} | **holds** [D] |
| \|U\| → v_∞(θ_∞), \|J\| → 0 uniformly in the cone | **holds.** [Ann] Proposition 1 opened: it is stated for each solution and each angle, uniformly on [θ₀−e^{−τ}, θ₀+e^{−τ}]. The project's quotation is correct [R] |
| v_∞(θ_∞(z)) = 1 for almost every z | **holds** [D] |
| case (i), θ_∞ constant | **holds** [D]; it uses I ≥ 0 |
| {v_∞ = 1} is dense in 𝒥, v_∞ ≥ 1 on 𝒥 | **holds.** Upper semicontinuity is [Ann] Theorem 1 [R]. A direct proof: sup\|U+J\|²+sup\|U−J\|² over the cone is nonincreasing [D][C] |
| last step, [P] Theorem 6.1 | **quoted correctly** [R], **and not needed** |

**Removal of the preprint [D].** Let θ₁ ∈ 𝒥 with v_∞(θ₁) = 1. By upper semicontinuity v_∞ < 2 on an open interval 𝒥′ ∋ θ₁, 𝒥′ ⊂ 𝒥. [Ann], text after Theorem 1 (from Ringström's 2006 paper): "if 1 < v_∞(θ₀) < 2, then (1−v_∞)² is smooth in a neighborhood of θ₀". So {1 < v_∞ < 2} ∩ 𝒥′ is open. It cannot contain an open set, since {v_∞ = 1} is dense. So it is empty and v_∞ ≡ 1 on 𝒥′. ∎ As a second route, [Ann] Theorem 5 with k = 1 gives the same conclusion, and also that Q (after an inversion if necessary) has a constant limit on 𝒥′.

**Consistency.**
- Extendible examples: v_∞ = 1 on an interval (Chruściel–Isenberg–Moncrief; [CL]). Consistent.
- False spikes: v_∞ is invariant under inversion and is in (0,1) there. The integral diverges. No exception.
- True spikes: v_∞ > 1 at isolated angles, v_∞ < 1 nearby. The integral diverges. No exception.
- Generic set 𝒢_c: v_∞ = 1 on no open interval. So no extension in this class. The Lean theorems give more there (all continuous extensions).
- **Converse [R].** [CL], Section 2, states that the solutions it constructs with v = ±1 on intervals "have a smooth Cauchy horizon across any interval on which v = ±1", and that all solutions with zero velocity on an interval arise from its construction. With [CC] Theorem 10.2 this indicates an equivalence: an extension through t = 0 in the class of Corollary 3 exists if and only if v_∞ ≡ 1 on some open interval, and then a smooth one exists. I did not check that the cited hypotheses cover every smooth solution. Record the converse as cited, not as part of [B].

**General Gowdy metrics on T³.** The report uses the form [Ann] (1). [Ann] and [CL] state that general twist-free T³ data reduce to this form by a coordinate change that is local in space. The integrand is local, so I expect the same result; I did not write the global step. The statement should name the form (1).

**Is it new?**
- **The C² version is published as a preprint:** [CU], arXiv:2308.00080v4, Theorem 2.1: if {v_∞ ≠ 1} is dense, the development is C²-inextendible; "equivalently, any C²-extension forces Z to contain a nonempty open interval". It also proves that the map of vertical curves to angles is not constant, by a volume estimate. So the structure of steps (i) and (ii) is known. The report must cite this.
- What I did not find elsewhere: the class "continuous metric, Γ ∈ L¹_loc" for every smooth solution. Away from v = ±1 and true spikes, other results give continuous inextendibility (hexagon:2612.08052). truth-mines pull request 1727 treats C⁰∩W^{1,1} for collars with particle horizons and integrable spatial derivatives; I did not test its hypotheses on Gowdy solutions.
- hexagon:2612.02729v1 treats T² symmetry with **nonzero** twist in W^{1,4}, and leaves the square-integrable case open. It does not contain the Gowdy case. Sbierski arXiv:2007.12049 is C^{0,1}_loc; arXiv:2609.05167 is spherically symmetric, L^s, s > 1. Miethke arXiv:2408.05257 treats exact Kasner. arXiv:1801.06037 (Theorem 1.2) gives null boundaries at differentiability points for expanding singularities.

*Search (2027-01-01):* arXiv interface, 8 abstract queries (inextendib\* with Gowdy, integrable, spacelike, harmonic, Christoffel, bang; cosmic censorship with Gowdy); 4 web searches; 3 queries on the Hexagon search page (no record, so not informative); truth-mines pull request 1727 (start of the description). I found no statement of Theorem 1 or Theorem 2. This is a search result, not a claim of priority.

## 4. Example 5

- λ is periodic for φ = 0: ∫P_θP_τdθ → ∫(v′v τ)dθ = 0 [D].
- Smooth (v,φ) give a smooth polarized solution, and the dependence is local: P = −(1/π)∫₀^π v(θ+t cos α) ln(4t sin²α) dα solves the equation, has the asymptotics −v ln t, and equals −ln t when v = 1 on [θ−t, θ+t] [D][C]. So the citation to Isenberg is not needed.
- λ = τ + const there, the metric is −dt²+dθ²+dσ²+t²dδ², and with w = t², y = δ − ln t it is w dy²+dw dy+dθ²+dσ², smooth across w = 0 [D][C]. The glued manifold is Hausdorff if the chart is {|θ−θ_c| + √max(w,0) < ℓ, w > −c} [D].
- Nonflat limits for 0 < v < 1: **holds** [D].

**Example 5 holds.** *Wording:* "volume fraction < ε" is exact for the label measure μ = dθdσdδ, at every stage. The slice volume has density e^{−(3+v²)τ/4}, up to bounded factors for fixed data. For it the fraction tends to 0 as τ → ∞, and it is not bounded by ε at each early stage without a further choice. Say "fraction of the harmonic label measure".

## 5. Proposition 6 (logic only; conditional on [P])

| point | verdict |
|---|---|
| quotations of [P] 20.1, 22.1, 23.1, 75.1, (81.4) | **correct** [R] |
| (a) entry conditions (20.1) | **consistent** [D]. The stop condition in [P] is V(v) > r(Q₊)^ω with V(v) = 2+v+1/(v−1)+1/\|v−2\|. For large v this is v up to a bounded amount; say so. Chart variations are ≤ e^{−cΞ} with Ξ ≥ cQ^{1−ρ₀}, smaller than each power of h ≥ cQ^{−10ζ}. The required order P\*(J₊+V(v)) ≤ a needs ζ small after the degree of P\*, as [P] chooses it. c ≍ 1/(v(1+v)) and d is exponentially small, so c−\|d\| ≥ c₁h² |
| (b) use of 23.1 | **consistent, one step to write out.** Section 23 of [P] requires "regular centred segments" with G, g±b ≍ 1 and a section s₀ at which the segments are inside the strip. [P] verifies the last condition (Section 22.5) for its two examples. The same calculation applies for g ≍ 1, b/g → 0, but it must be written for these charts |
| (b) choice of s′, length ≥ (ϵ/2)h⁻², M ≤ M₀ | **holds** [D] |
| (c) energy, product of weak limits | **holds** [D], from the monotone average in [P] Section 6.1. The conclusion is in mean square on one unit interval, as stated |

The proofs of [P] are **[N]**. So Proposition 6 stays conditional, and below [B] as a statement about vacuum solutions.

Not reviewed: Theorem 4, Proposition 7, Sections 4.3 and 4.4, and the corrections to OPEN_SET_GLUING.

## 6. Lean formalization of Theorem 2
**Suitable, in chart form.** The low-regularity step is only Fubini's theorem on W. Definitions needed:
1. the region W under a Lipschitz (or continuous) graph, a smooth Lorentzian metric on W with bounded components, bounded inverse, and ∂_s uniformly timelike; Christoffel symbols of g on W; ∫_W|Γ| < ∞;
2. comoving coordinates (t,x), g = −N²dt²+h_t, with √det h_t/N = ρ(x) independent of t. This is the harmonic condition. It replaces □ and the divergence theorem;
3. an injective C¹ transition map, a finite measure ρdx of the labels that W reaches;
4. E, v, K, and I along the vertical curves.

Steps: identity (2.1) (algebra and the chain rule); integration along a curve; the change of variables z ↦ x on a level (available in Mathlib for injective differentiable maps); Fatou's lemma (available). The derivation of item 2 from □t = 0, and the passage from a manifold extension to the chart, can stay on paper, as in the existing Gowdy files. Start with the version with one common limit. Corollary 3 then needs [Ann] Proposition 1, Theorem 1, and the smoothness of (1−v_∞)² as hypotheses.

## 7. Verdict for the ledger and the README

**Ledger:** Theorem 2 **[B]**; Corollary 3 **[B]**, with the preprint removed (Section 3) and [Ann] as the cited input; Theorem 1 **[B]**; Example 5 **[B]** with the wording of Section 4. The Proposition of Section 2.3 has one reader (this review) and is below [B]. Proposition 6: conditional on [P], not [B].

**Required corrections:**
1. State μ₀ < ∞ in Theorem 2, and define μ on Σ₀ as the flux of ∇t. Correct the FLRW control (Section 2.4).
2. Corollary 3: replace [P] Theorem 6.1 by [Ann]; cite arXiv:2308.00080v4, Theorem 2.1, for the C² version, and [CL] for the extendible cases; name the metric form (1).
3. State that the class L¹_loc contains known extensions through weak null singularities (Section 2.5).
4. Example 5: label measure, not slice volume.
5. "Mean contraction minus contraction in the direction of motion" is not exact. The integrand is N(tr K − K(v,v)), with v the velocity relative to the slices, |v| < 1, not a unit vector.
6. Minor: the labels "(3.1)" and "Example 7" in `flat_kasner/check.py` refer to (2.1) and Example 5.

**README wording, Theorem 2:**
> Let a globally hyperbolic spacetime have a harmonic time function t whose level sets are compact spacelike Cauchy surfaces, with lapse N and second fundamental form K (contraction positive). Suppose that in each boundary chart at the end of t there is a set of vertical curves of positive measure along which ∫ N(tr K − K(v,v)) dt = +∞, where v is the velocity of the curve relative to the level sets. Then there is no extension through this end with continuous metric and locally integrable connection; in particular none with locally square-integrable connection. No field equation is used. The divergence is a hypothesis; it is not proved for generic vacuum data without symmetry. The criterion does not apply to weak null singularities, where extensions with locally integrable connection can exist. (One report, one review.)

**README wording, Corollary 3:**
> For every smooth vacuum T³ Gowdy solution in the standard areal form, without a genericity condition: if there is an extension through t = 0 with continuous metric and locally integrable connection, then the asymptotic velocity is identically 1 on a nonempty open interval of angles. Solutions with this property and a smooth extension exist. The input is Ringström (Ann. Math. 2009). The corresponding statement for C² extensions is arXiv:2308.00080v4, Theorem 2.1. (One report, one review.)

**Not supported:** "a general tool for strong cosmic censorship" without the restriction to ends with a suitable harmonic time; any statement on generic data without symmetry; any statement on black hole Cauchy horizons.

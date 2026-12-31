# Referee report: LEAN_GOWDY_NP.md and `Flrw.Gen.no_big_bang_point_generic_gowdy` (2026-12-31)

One referee (AI), one session. The .lean files were read; no Lean build was run. Script: `review_lean_gowdy_np/check.py`, output `check.log`.
**CITED** = text opened and quoted. **PROVED** = argument written here, one reader. **SEARCH** = search result, not priority.

**Link to WCC/SCC.** Strong cosmic censorship asserts that the maximal development of generic vacuum data is inextendible. T³ Gowdy is a symmetry class in which the C² form is a published theorem for generic data (Ringström 2009). This report checks whether one Lean theorem, with published theorems and one paper step, gives the singularity half of strong censorship for *continuous* extensions and Ringström's generic set. Weak censorship and data without symmetry are not touched.

**Sources opened.**
- [Ann] Ringström, Ann. Math. 170 (2009) 1181 (journal PDF; pages 1184, 1187, 1188, 1190 also read as images, because the text layer drops minus signs and prints ∞ as 1).
- [R] Ringström, Living Rev. Relativity 13 (2010) 2 (XML).
- **[Vel] the 2006 paper, in the author's preprint form.** LEAN_GOWDY_NP says "not opened … no open copy". A preprint is on the author's page: people.kth.se/~hansr/cnew.pdf, 59 pages, title "On the concept of an asymptotic velocity in T³-Gowdy spacetimes", abstract "This is the first of two papers which together prove strong cosmic censorship in T³-Gowdy spacetimes". I read it by OCR, and pages 36 and 37 as images. Its numbers differ from the journal: Proposition 3 there is [Ann] Proposition 2. I did not compare it with the journal version.
- [GLS] arXiv:1704.00353. [CK] arXiv:1801.06037. [CU3] arXiv:2308.00080v4. [HexK] hexagon:2612.08052v1. [HexL] hexagon:2612.05769v1.

## 0. Result

| item | verdict |
|---|---|
| 1. Metric, sign of λ, equations | **holds** |
| 1. Wave equations (2), (3) not assumed in Lean | **holds**: a weaker hypothesis, not an inconsistency |
| 2. Regular angles, all fields of `LowExp` | **holds** |
| 2. False spikes, `FalseSpikeAt` | **holds** |
| 2. True spikes, `TrueSpikeAt`; bounds for \|θ−θ₀\| < 4t | **holds**. The source gives a full neighborhood, uniformly |
| 3. Each element of 𝒢_c satisfies `GowdyExpansionNP` | **holds**, with `spikes` = the l true spikes |
| 3. The larger set 𝒢_{i,c} | **not covered** by the Lean theorem, as its report says |
| 4. Conclusion, `TorusChart`, manifold-to-chart step | **holds** for the form (1) with rectangular periods |
| 5. Statement of LEAN_GOWDY_NP Section 5 | **holds after stated repair**: add "of the form (1)", the topology, and prior work (5.1, 5.4) |

**May the project state the theorem? Yes, in the words of 5.1, conditional on [Ann] Propositions 1 to 3, Theorem 2, and the text before Definitions 2 and 3; the conclusion for the whole development also needs the Remark after [Ann] Corollary 1 and [GLS] Lemma 3.2, Theorem 3.6.**

I found no error of convention or sign, no field without a source, and no uniformity that fails.
**Implication:** the hypotheses of the Lean theorem are consequences of the published theorems for each solution in 𝒢_c. **Verdict: good for this class, neutral for the conjecture without symmetry.**

---

## 1. Metric and equations — holds

### 1.1 Quotation, [Ann] p. 1184
(1) g = e^{(τ−λ)/2}(−e^{−2τ}dτ²+dθ²) + e^{−τ}[e^P dσ² + 2e^P Q dσdδ + (e^P Q²+e^{−P})dδ²]. "Here, τ ∈ ℝ and (θ,σ,δ) are coordinates on T³."
(2) P_ττ − e^{−2τ}P_θθ − e^{2P}(Q_τ² − e^{−2τ}Q_θ²) = 0. (3) Q_ττ − e^{−2τ}Q_θθ + 2(P_τQ_τ − e^{−2τ}P_θQ_θ) = 0.
(4) λ_τ = P_τ² + e^{−2τ}P_θ² + e^{2P}(Q_τ² + e^{−2τ}Q_θ²). (5) λ_θ = 2(P_θP_τ + e^{2P}Q_θQ_τ).

### 1.2 Lean
`gowdyNP` is −N²dt² + N²dθ² + t e^P(dx+Q dy)² + t e^{−P}dy² with N = t^{−1/4}e^{−λ/4}. `gowdyτ` inserts τ = −ln t. Since e^{−2τ}dτ² = dt² and e^{τ/2} = t^{−1/2}, this is (1) with (σ,δ) = (x,y). The fields `lam_τ`, `lam_θ` are (4), (5), character by character. The singularity is at t → 0, that is, τ → ∞.

### 1.3 Symbolic computation (own script)
| metric factor | Ricci tensor after (2) to (5) |
|---|---|
| e^{−λ/2} (Lean) | all ten components 0 |
| e^{+λ/2} | R_tt = −(P_t²+e^{2P}Q_t²), R_tθ = −(P_tP_θ+e^{2P}Q_tQ_θ), R_θθ = −(P_θ²+e^{2P}Q_θ²) |

So (4), (5) require the sign in the Lean file. [R] (2) uses the other sign of λ together with its (13), (14), as REVIEW_LEAN_GOWDY 1.3 states. [CU3] also writes "our λ is the negative of Ringström's λ".

### 1.4 The omission of (2), (3)
**A legitimate weaker hypothesis.** The integrability condition of (4), (5) is ∂_θλ_t − ∂_tλ_θ = (2/t)(P_θ·E₂ + e^{2P}Q_θ·E₃), where E₂, E₃ are the left sides of (2), (3) (checked). So `GowdySol` with C² functions implies one linear combination of (2) and (3), and not both. The Lean theorem is thus proved for a class that contains all smooth solutions. Consistency:
- `kasner_example` satisfies all hypotheses, without spikes.
- **A periodic solution with true spikes exists** (PROVED from cited existence; LEAN_GOWDY_NP Section 2 lists this control as missing). [Vel], Remark after Lemma 14: "we are free to specify v_∞[x₂], φ₂, r₂ and q₂, as long as 0 < v_∞[x₂] < 1 and the functions are smooth." Take v = ½, φ = r = 0, q = sin θ. Put (Q,P) = GE∘Inv of this solution. By [Vel] Lemma 11, Q is periodic if ∫(2vq − r q²)dθ = 0, which holds. The constraint integral of (Q₂,P₂) tends to ∫(vφ′ + r q′)dθ = 0, and it is conserved. Inv does not change it, and GE changes it by ∫∂_θP₁ dθ = 0. So λ is periodic. By [Vel] Lemma 14, v_∞ = 3/2 at θ = 0, π and v_∞ = ½ elsewhere, with P_τ → +v_∞ at each angle. So (Q,P) ∈ 𝒢_{2,0,c}. The hypotheses are satisfiable with `spikes` not empty. This is not in Lean.

---

## 2. Expansions — holds

### 2.1 The published statements
**(a) All solutions.** [Ann] 1.3: "Given a solution to (2), (3), the limit lim_{τ→∞}𝒦(τ,θ) exists for every θ. We define the asymptotic velocity to be the nonnegative square root of this limit". [Ann] Proposition 1, with D_{θ₀,τ} = [θ₀−e^{−τ}, θ₀+e^{−τ}]: ‖|P_τ|−v_∞(θ₀)‖, ‖e^PQ_τ‖, ‖𝒫‖ → 0 in C⁰(D_{θ₀,τ}). "In particular, P_τ(τ,θ₀) converges to v_∞(θ₀) or to −v_∞(θ₀). If P_τ(τ,θ₀) → −v_∞(θ₀), then (Q₁,P₁) = Inv(Q,P) has the property that P₁_τ(τ,θ₀) → v_∞(θ₀). Furthermore, if v_∞(θ₀) > 0, then Q₁(τ,θ₀) converges to 0."

**(b) 0 < v_∞(θ₀) < 1.** [Ann] Proposition 2 (= [R] (45) to (48) = [Vel] Proposition 3): "If P_τ(τ,θ₀) converges to v_∞(θ₀), then there is an open interval I containing θ₀, v_a, φ, q, r ∈ C^∞(I,ℝ), 0 < v_a < 1, polynomials Ξ_k and a T such that for all τ ≥ T"
- (9) ‖P_τ(τ,·)−v_a‖_{C^k(I)} ≤ Ξ_k e^{−ατ}; (10) ‖P(τ,·)−p(τ,·)‖_{C^k(I)} ≤ Ξ_k e^{−ατ};
- (11) ‖e^{2p}Q_τ−r‖_{C^k(I)} ≤ Ξ_k e^{−ατ}; (12) ‖e^{2p}[Q−q]+r/(2v_a)‖_{C^k(I)} ≤ Ξ_k e^{−ατ},

"where p(τ,·) = v_a·τ+φ and α > 0. If P_τ(τ,θ₀) converges to −v_∞(θ₀), then Inv(Q,P) has expansions of the above form in a neighborhood of θ₀."
**Uniformity:** sup norms over one fixed open interval I, with one T. [Vel], Remark: "we only make assumptions concerning the spatial point θ₀, but we get conclusions in a neighbourhood." The form in the task, Q = q+e^{−2vτ}(ψ+o(1)), is [Ann] (14); it is weaker and it contains no τ-derivative. The Lean file correctly uses (9) to (12).

**(c) True spikes.** [Ann], before Definition 3: "(Q₂,P₂) = Inv(Q₁,P₁) has the property that P₂_τ(τ,θ₀) → v_∞(θ₀)−1 and Q₂(τ,θ₀) → 0. By Proposition 2, we get the conclusion that (Q₂,P₂) have smooth expansions in a neighborhood I of θ₀ … By the above, q₂(θ₀) = 0." After Definition 4: "Inv∘GE_{q₀,τ₀,θ₀}x has smooth expansions of the form (9)–(12) in a neighborhood of the nondegenerate true spikes."
[Vel] Lemma 14 gives the solution itself near θ₀: P_τ → 1−v_∞[x₂](θ) if q₂(θ) ≠ 0, and 1+v_∞[x₂](θ) if q₂(θ) = 0; and (81): (P_τ−1)²+e^{2P−2τ}Q_θ² → v_∞²[x₂] and e^{−2τ}P_θ²+e^{2P}Q_τ² → 0, both exponentially in C^k(I).
**(c′) False spikes.** [Ann] Definition 2: 0 < v_∞(θ₀) < 1, P_τ → −v_∞(θ₀), Q₁ = Inv-component → q₁ smooth, q₁(θ₀) = 0, ∂_θq₁(θ₀) ≠ 0.

### 2.2 `LowExp`, field by field
| field | implied by | derivation |
|---|---|---|
| `ρ_pos` | I open | choose [θ₀−ρ,θ₀+ρ] ⊂ I |
| `va_mem` | "0 < v_a < 1" on I | direct |
| `d_va`, `d_φ`, `d_q`, `d_r`, `c_*` | C^∞(I) | the closed interval is in the open set I, so two-sided derivatives exist also at its end points; the values outside I do not matter |
| `E_lim`, one E and one T for all six estimates | Ξ₀, Ξ₁, α | E = (\|Ξ₀\|+\|Ξ₁\|)e^{−ατ} → 0 |
| `e9`, `e11`, `e12` | (9), (11), (12), k = 0 | direct |
| `e10`, `e10'` | (10), k ≤ 1 | direct |
| `e12'` | (12), k = 1 | ∂_θ of e^{2p}(B−q)+r/(2v_a) equals the Lean expression (checked by sympy) |

The Lean letters are (A,B) = (P,Q); r is the limit of e^{2p}Q_τ, as in the source. **All fields are implied. No rate is assumed in Lean; the rates for the light cones come from e^{±v_aτ}.**

### 2.3 The transformations
- `IsInv P Q A B`: A = P+ln(Q²+e^{−2P}), B = Q/(Q²+e^{−2P}). This is [Ann] (7), Inv(Q,P) = (Q/(Q²+e^{−2P}), P+ln(Q²+e^{−2P})), with the order of the pair exchanged consistently.
- `IsGE`: P₁ = τ−P, Q₁_τ = −e^{2(P−τ)}Q_θ, Q₁_θ = −e^{2P}Q_τ. This is [Ann] (15), read from the page image. The system is integrable exactly by (3) (checked), and ℝ² is simply connected, so (P₁,Q₁) exists on ℝ×ℝ, as Lean requires. Q₁ is not periodic in general; Lean does not require it. The constant is free; [Vel] Lemma 13 shows that q₂(θ₀) = 0 holds for each choice.
- `Derivs` holds for all τ, θ, since Inv and GE map smooth solutions to smooth solutions.

### 2.4 The alternatives
- `RegularAt`: Proposition 2, first case. In 𝒢 it applies at each θ₀ that is not a spike, because Definition 4 requires P_τ → +v_∞ there. **Implied.**
- `FalseSpikeAt`: Proposition 2, last sentence. The conditions q₁(θ₀) = 0 and q₁′(θ₀) ≠ 0 are not in the Lean definition. Weaker hypothesis. **Implied.**
- `TrueSpikeAt` with `q θ₀ = 0`: text before Definition 3. The case P_τ → −v_∞ at an angle with v_∞ > 1 does not occur in 𝒢: Definition 4 allows a negative limit only at false spikes, where v_∞ < 1. Lean requires the property at each lift s+kΛ₀; it follows from the periodicity of (P,Q). **Implied.**

### 2.5 The region |θ−θ₀| < 4t
**The concern:** Proposition 1 is uniform only for |θ−θ₀| ≤ t, and without a rate. It would not be sufficient. **The Lean proof does not use it.** It uses the expansions of (Q₂,P₂), which hold on a fixed interval. This contains the wedge when 4e^{−τ} ≤ ρ. I derived the bounds again on paper (PROVED). Let U = e^AB, 0 < a₀ ≤ A_τ ≤ a₁ < 1.
1. q(θ₀) = 0 gives |q| ≤ C·4t. So |U| ≤ e^A|q|+e^A|B−q| ≤ C′(t^{1−a₁}+t^{a₀}) → 0.
2. With β_d = e^A∂_dB: ∂_dP₁ = −∂_dA+2U(U∂_dA+β_d)/(1+U²), e^{P₁}∂_dQ₁ = (2U∂_dA+(1−U²)β_d)/(1+U²).
3. P_τ = 1−∂_τP₁ = 1+A_τ+O(U) ≥ 1+a₀/2. So √𝒦 ≥ 1+δ.
4. e^PQ_τ = −e^{−τ}e^{P₁}∂_θQ₁ = O(t^{1−a₁}), and P_θ = O(e^{a₁τ}).
5. e^{−τ}e^PQ_θ = −e^{P₁}∂_τQ₁ = O(U)+O(t^{a₀}).

So 𝒫 = O(t^{2e}), e = min(1−a₁,a₀) > 0. These are the bounds of `WedgeBd`. `wedgeBd_of_spike` follows the same steps, with the signs of (15). The number 4 has no special role: each fixed multiple of t is possible. **Uniformity in the shrinking neighborhood is provided by the source.**

### 2.6 The statement that 𝒫 does not decay outside the wedge
**Correct, and published.** [Vel] Corollary 11: for (Q,P) ∈ 𝒢_{l,m} with true spikes θ₁, …, θ_l, "lim sup_{τ→∞}‖𝒫(τ,·)‖_{C⁰(S¹)} = max{[1−v_∞(θ₁)]², …, [1−v_∞(θ_l)]²}". For the project's example v_∞ = 3/2, so the value is ¼, as the report finds. Own numerical check with the explicit (P,Q) (it solves (2), (3) with residual 10⁻⁶⁰):

| τ | √𝒦, 𝒫 at θ = t | √𝒦, 𝒫 at θ = 4t | √𝒦, 𝒫 at θ = t^{1/2} | √𝒦, 𝒫 at θ = 0.05 |
|---|---|---|---|---|
| 10 | 1.50002, 4.5e−5 | 1.49933, 7.3e−4 | 1.00002, 0.2501 | 0.5178, 1.8e−2 |
| 20 | 1.5000, 2.1e−9 | 1.5000, 3.3e−8 | 1.0000, 0.2500 | 0.5000, 8.2e−7 |
| 40 | 1.5000, 4.2e−18 | 1.5000, 6.8e−17 | 1.0000, 0.2500 | 0.5000, 1.7e−15 |

At θ = 4t, 𝒫/t → 16.0, the predicted U². At θ = t^{1/2} also √𝒦 = 1. So both parts of `WedgeBd` fail outside the wedge, and the restriction to the wedge is necessary for this method.

---

## 3. Genericity — holds for 𝒢_c

### 3.1 The set, [Ann] Definition 4
"Let 𝒢_{l,m} be the set of (Q,P) ∈ 𝒮_p with l nondegenerate true spikes θ₁, …, θ_l and m nonegenerate [sic] false spikes θ′₁, …, θ′_m such that lim_{τ→∞}P_τ(τ,θ) = v_∞(θ) for all θ ∉ {θ′₁, …, θ′_m} and 0 < v_∞(θ) < 1 for all θ ∉ {θ₁, …, θ_l}." 𝒢_{l,m,c} = 𝒢_{l,m} ∩ 𝒮_{p,c}; 𝒢_c is the union over l, m ≥ 0. 𝒮_p = "the set of smooth solutions to (2), (3) on ℝ×S¹". 𝒮_{p,c} = those with (16), ∫(P_τP_θ+e^{2P}Q_τQ_θ)dθ = 0.
([R] Definition 7 has two misprints here: "{θ₁, …, θ_m}" for the true spikes, and v_∞(θ₀) in place of v_∞(θ). [Ann] is correct.)

### 3.2 Open and dense
[Ann] Proposition 3: "𝒢_{l,m} is open in the C²×C¹-topology on initial data and 𝒢_{l,m,c}, considered as a subset of 𝒮_{p,c}, is open with respect to the C²×C¹-topology on initial data." Theorem 2: "𝒢 and 𝒢_c are dense in 𝒮_p and 𝒮_{p,c} respectively with respect to the C^∞-topology on initial data." (The text layer prints "C¹" for C^∞. The page image and the author's PDF show C^∞.)

### 3.3 Each solution in 𝒢_c satisfies the Lean hypotheses
Λ₀ = 2π. Integrate (4), (5); λ is periodic by (16), and its constant is free. `spikes` = representatives in ℝ of θ₁, …, θ_l. Each θ outside the lifts is regular or a lift of a false spike, so `other` holds by 2.4. `spike` holds by 2.4. The functions are defined for all τ ∈ ℝ. **So the implication holds for each element of 𝒢_c, for a finite set.** The converse is false: `GowdyExpansionNP` allows degenerate spikes and infinitely many false spikes. No harm.

### 3.4 The set 𝒢_{i,c} of [Ann] Corollary 1
It is the union of the neighborhoods O of [Ann] Proposition 4 ("v_∞[x̂](θ) ∈ (0,1)∪(1,2) for all θ ∈ S¹") intersected with the constraint set. It contains 𝒢_c and is open in C¹×C⁰. Near an angle with v_∞ > 1 the angles of this type are the zeros of q₂ ([Vel] Lemma 14). These zeros need not be isolated ([Vel], same Remark: "a solution with an infinite number of non-degenerate true spikes"). **The Lean hypothesis can fail there. LEAN_GOWDY_NP Section 6 item 4 says this correctly.** `WedgeBd` still holds at each such angle; only the isolation is missing.

---

## 4. The conclusion and `TorusChart` — holds

1. **Meaning.** For each point q of the chart that is not in M there are ε > 0 and a neighborhood of q in which all points of M have t ≥ ε. No causal curve, no symmetry, and no field equation of the extension is assumed. The same formula as in the polarized theorem.
2. **`TorusChart`** does not depend on the metric except through the parameter 𝔥 in `lift`. REVIEW_LEAN_GOWDY 4.4 applies without change.
3. **Manifold-to-chart step.** I went through REVIEW_LEAN_GOWDY Section 5 for the metric (1). It uses: (i) translations by the lattice are isometries of 𝔥: yes, P, Q, λ depend on (t,θ) only and are Λ₀-periodic; (ii) t is a time function with compact slabs [a,b]×T³: yes, the orbit metric is positive definite for each Q; (iii) global hyperbolicity: |dθ/dt| ≤ 1, and the orbit speeds are bounded on [a,b]×T³ by compactness, so the slices are Cauchy; (iv) future completeness: [Ann], Remark after Corollary 1: "All T³-Gowdy spacetimes have the property that every causal geodesic is complete to the future and incomplete to the past; cf. [18]", so the Remark is not restricted to polarized solutions; (v) [GLS] Lemma 3.2 "∂⁺M ∪ ∂⁻M ≠ ∅" and Theorem 3.6 "If (M,g) is future timelike geodesically complete, then ∂⁺M = ∅". The product dσdδ enters nowhere else. **The step holds for two polarizations.** This closes the remark "not checked by a second reader" in LEAN_GOWDY_NP Section 5.
4. **Restriction.** The torus is rectangular in (θ,x,y), and g^a = 0, as in (1). [R] (1) has constants g^a; the substitution x^a → x^a+g^aθ gives a lattice that is not rectangular in general. [Ann] on this: "we have set some constants to zero. However, the discrepancy can be eliminated by a coordinate transformation which is local in space … we hope will convince the reader that nothing essential is lost". This is an informal argument in the source. The theorem must name the form (1).

---

## 5. What the project may state

### 5.1 Exact words
> **Theorem.** *Consider smooth 2π-periodic data (P, Q, P_τ, Q_τ) for (2), (3) that satisfy (16), a real constant for λ, and the corresponding vacuum metric of the form [Ann] (1) on M = (0,∞)×T³, with t = e^{−τ} and θ, σ, δ periodic coordinates. If (Q,P) belongs to Ringström's set 𝒢_c (Ann. Math. 170 (2009), Definition 4), then (M,g) has no extension to a connected Hausdorff Lorentzian manifold with continuous metric; in particular, in no such manifold is a point outside M a limit of points of M with t → 0. The extension need not be symmetric or satisfy field equations. The set 𝒢_c is open in the C²×C¹ topology and dense in the C^∞ topology within the data that satisfy (16) (Ringström, Proposition 3 and Theorem 2).*
> *The step "no point outside M is a limit of points with t → 0" is checked in Lean 4 in chart form, with Ringström's asymptotic expansions as hypotheses. The expansions, genericity, and future completeness are published theorems. The passage from a manifold extension to the chart form is written on paper.*

"Extension" = a C¹ isometric embedding onto a proper open subset, same dimension.

### 5.2 Inputs
| input | source | level |
|---|---|---|
| no limit point with t → 0, given `GowdySol`, `GowdyExpansionNP` | Lean | machine-checked; statement and definitions read here |
| expansions at regular angles and false spikes | [Ann] Proposition 2 (from the 2004 and 2006 papers) | published |
| structure at true spikes, q₂(θ₀) = 0 | [Ann] Proposition 1 and text before Definition 3; [Vel] Lemma 14 | published |
| 𝒢_c open; dense | [Ann] Proposition 3; Theorem 2 | published |
| solutions exist for all t ∈ (0,∞) | Moncrief 1981, through [Ann] | published |
| future completeness | [Ann], Remark after Corollary 1 (Ringström, CPAM 57 (2004) 657) | published |
| ∂⁺M ∪ ∂⁻M ≠ ∅; ∂⁺M = ∅ | [GLS] Lemma 3.2, Theorem 3.6 | published |
| manifold to chart | REVIEW_LEAN_GOWDY Section 5, item 4.3 here | paper, one reader for this metric |

Not to be used: "proved in Lean" for the whole theorem; "generic vacuum data" without "T³ Gowdy, of the form (1)"; "generic" without 𝒢_c.

### 5.3 Comparison with astra/ROUND5_GOWDY.md, Theorem 54
| | Lean and paper | Theorem 54 |
|---|---|---|
| data | 𝒢_c × constants, form (1) | the same |
| conclusion for M | no continuous extension | the same |
| conclusion at t → 0 | no limit point of any sequence | no exit along a timelike arc |
| input from (9) to (12) | C¹ in θ | C^k for all k, and (2), (3) |
| spikes | true spikes isolated | not needed; REVIEW_ASTRA_GOWDY 2.1 remarks that the argument covers 𝒢_{i,c} |

*On 𝒢_c the two final theorems are the same statement.* Lean ⇒ Theorem 54: item 4.3. Theorem 54 ⇒ the inextendibility part of 5.1: directly, for smooth embeddings. The statement on limit points then also follows, because it is about a point outside M in an extension, and no extension exists. For the local chart form, which does not assume a global extension, I did not derive the Lean theorem from the astra argument. For 𝒢_{i,c} the astra method gives more. The two proofs use different mechanisms (light-cone bounds and an expanding direction; rescaled Kasner limits and tidal forces), but **the same published inputs**. An error in Ringström's expansions would affect both.

### 5.4 Novelty (SEARCH, 31 December 2026)
- **C² form: known.** [Ann] Corollary 1. [CU3], abstract: "C²-inextendible if its asymptotic velocity differs from one on a dense subset of the singular circle", a larger class of data. arXiv:2612.31023 (S³ Gowdy), abstract: "We prove the residual C² strong cosmic censorship".
- **[CK] (2018), Section 6.2, is the earlier C⁰ result for T³ Gowdy.** Theorem 1.2: "in every continuous past extension of M the boundary of ∂M is null at all its differentiability points." Also: "We suspect that null extensions cannot occur either … but we have not been able to establish this in general." Remark: [CK] quotes the generic asymptotics as "0 < v_a(θ) < 1 and the lower order terms converge uniformly". This omits the true spikes of 𝒢_c, so their application is justified as written only for data without true spikes.
- **[HexK] Theorem 1.6(1) covers each angle that is not a true spike** (PROVED here from its Definition 1.3, one reader). At such an angle use x′ = x+q(θ)y, after Inv (exchange of x and y) at a false spike. The exponents are (v²−1)/4 for t and θ, (1−v)/2, (1+v)/2. The rescaled mixed coefficients are O(t^v) for (x′,y), O(t^{(1−v)/2+(1−v²)/4}) for (θ,x′), and O(t^{(1+v)/2+(1−v²)/4}) for (θ,y), up to factors of |ln t|. All tend to 0. The conditions α_θ < 0 and α_i−q < 1 hold for 0 < v < 1. So **for the open set of data in 𝒢_c without true spikes the C⁰ statement is a corollary of [HexK], [Ann], and [GLS].** That paper treats only a polarized Gowdy example, and it does not state this. True spikes are outside its class, because the exponents are discontinuous there.
- [HexL] Theorem 10.3 (vacuum solutions with prescribed oscillations; local hypotheses: an integrable speed bound h in all directions, and a sequence of Kasner limits with distinct exponents). It does not state a Gowdy result. Whether its region |X−Y| ≤ 2l(s) fits a true spike was not checked.
- [CU3] and [R] Section 14.2 ask or answer only the C² question.
- **Listings searched:** arXiv "Gowdy" 2020 to 2026 (39 records), "inextendibility/inextendible" in abstracts (93 records, newest 60 titles read), Sbierski, Miethke (2408.05257, exact Kasner), "Gowdy" with "inextendible" (3), "Gowdy" with "continuous extension" (0); Hexagon search "gowdy" (1 work, [HexK]); two web queries. arXiv:2605.31585 and 2612.34109: abstracts read, no inextendibility statement. MathSciNet, zbMATH: not searched. Zenodo: not used.

**Status in one sentence:** "We found no source that states C⁰-inextendibility for generic two-polarization T³ Gowdy data; the C² form is known, and the C⁰ form at angles that are not true spikes follows from hexagon:2612.08052." Not priority.

---

## 6. Corrections to make
1. LEAN_GOWDY_NP Section 1: replace "[21] … not opened … no open copy" by the preprint [Vel]. Cite its Lemma 14 for the true spike and its Corollary 11 for Section 3 item 3.
2. LEAN_GOWDY_NP Section 5: use 5.1 above; add "of the form (1)" to "in this class".
3. LEAN_GOWDY_NP Section 2, last paragraph: add the periodic solution with two true spikes of 1.4, as a paper control.
4. LEAN_GOWDY_NP Section 6 item 6, and the ledger entry: add [CK], [HexK].
5. The ledger entry can lose the words "sources not yet compared by a second reader". The comparison is made here by one AI reader; no human has checked it.

## 7. Not checked
- The Lean proofs below the statements. I read in full: the metric, `GowdySol`, `LowExp`, `IsInv`, `IsGE`, `LowBd`, `WedgeBd`, `wedgeBd_of_spike`, the definitions in `GowdyNPGeneric.lean`, `TorusChart`, `LorentzAt`, `KasnerOn`. I found no `sorry`, `axiom`, or `native_decide` in `lean/Flrw/*.lean` by text search. The build and the axiom list are taken from LEAN_GOWDY_NP and the ledger.
- The proofs in [Ann], [Vel], [GLS], and Moncrief 1981. The proof of [Ann] Proposition 2 goes back to the 2004 paper ([17] in [Ann]), which I did not open.
- The journal version of the 2006 paper.
- The lattices with g^a ≠ 0, and the set 𝒢_{i,c} in Lean.

# The null-infinity statement M1′: soft theorem, mechanisms, and a claimed refutation of the chain's conclusion (2027-01-01)

**Link to WCC/SCC:** the chain for WCC (Christodoulou's 1999 definition of complete future null infinity, free domain B, genericity = density) assumes three statements: M1′ (a null-infinity statement), (C_σ), and M4′. This run attacks M1′: a proof removes one assumed statement from the WCC chain.

**Result: does not close M1′.** M1′ is neither proved nor refuted here. But a set of preprints of 30 December 2026 claims the opposite of the *conclusion* of the chain, on an open set of smooth vacuum data and in the definition that the chain uses (Section 1). If they are correct, WCC and SCC in our formulations are false, and (C_σ) ∧ M4′ is false. M1′ itself is consistent with them.

**Implication:** the next step for the campaign is a check of these preprints, not more work on M1′, (C_σ), or M4′.
**Verdict: bad** for the chain and for both conjectures, if the preprints hold. **Good** for the understanding of M1′: three exact mechanisms, with a complete proof (Theorem 1).

One author (AI), no second reader. Script: `m1_attack/check.py` (seconds, needs numpy).
Marks: **PROVED HERE**; **CITED** (text opened, identifier; statement read, proof not checked unless stated); **OUTLINE**; **HEURISTIC**; **OPEN**; **REFUTED**.
[T4] TOP_DOWN_4, [W] FULL_WCC_REDUCTION, [SW] S1_WEAK, [MC] M1_CONE, [RE] REVIEW_ENCLOSED, [TS] TRAPPED_TO_SCRI.
[OA-I], [OA-II], [OA-V], [OA-VI] = "Vacuum gravitational collapse" I, II, V, VI, repository `openai/math`, commit `a2bbc6fd79`, 31 December 2026. TIP = terminal indecomposable past set.

---

## 1. Claimed refutation of weak and strong censorship in vacuum

### 1.1 What was opened

| source | what I read | level |
|---|---|---|
| [OA-I], introduction, Theorems A, B, Corollary 3.3 | statements; the proof of 3.3 in part | CITED |
| [OA-II], introduction, Theorem 2.5 | statement and proof | CITED |
| [OA-V], introduction, Theorems A, B | statements | CITED |
| [OA-VI], introduction, Theorems 10.1, 11.3, 21.1, 21.8, Section 10.5 | statements; the proof of Corollary 10.8 (3) in full, of (1) in part | CITED |
| `lean/ComparatorChallenges/CosmicCensorship.lean` | the whole file (definitions and the theorem `cosmicCensorship`) | statement read |
| `lean/OAI/…/CosmicCensorship/CosmicCensorship.lean` | the final file of the proof. It contains no `sorry`. I did not open the modules below it | read |
| repository `DigitalMeatbag/cosmic-censorship-validation` | README. It reports that Lean's kernel and the second kernel Nanoda accept the theorem (1 January 2027) | report of a third party, **not repeated by me** |

I ran no Lean build. Papers I, II, and VI together have about 98,000 lines of extracted text. I did not check the construction. No human referee report was found.

### 1.2 The statements

**Lean, `cosmicCensorship` (verbatim docstring):** "Joint failure of weak and strong cosmic censorship on a nonempty open set of smooth asymptotically flat vacuum data. Every event can signal a future-complete null ray, including events arbitrarily near the singularities. The same maximal globally hyperbolic development admits a smooth extension."
The formal statement: for all large j there is a nonempty set u of smooth vacuum data on ℝ³, open in a weighted H^j×H^{j−1} topology (h−δ square summable with weight r^{1/2}, k with weight r^{3/2}), such that for every d ∈ u the maximal development is past complete, every event is seen from a future complete null ray, `FiniteArrival` holds, there are null and timelike incomplete geodesics with unbounded Kretschmann scalar, and a smooth vacuum extension through a Cauchy horizon exists.
`FiniteArrival`: along **every** future complete null ray, transverse null rays with parallel initial velocity finally have bounded affine lifetime, with a finite limit. This is not empty, since every event is seen from a complete null ray.

**[OA-VI] Theorem 10.1 (extracts).** The set is given by smallness of ‖h−h_A‖+‖k−k_A‖ in H^{1000}_{−1/2}×H^{999}_{−3/2} plus an interior H^j ball. "Every event is visible, and there is no closed immersed weakly future-trapped surface." "The test defines a relatively open set in the full level-j Wide constraint space. **It contains smooth strongly asymptotically flat data with an exact Schwarzschild end.**" Each generator of null infinity ends at finite Bondi time.

**[OA-VI] Corollary 10.8 (verbatim, item 1).** "In the developments of Theorem 10.1 the following hold. 1. With relatively compact enclosures D, the length condition fails for every B, even if completeness of the outgoing front is dropped." The "length condition" is Christodoulou's test of 1999, page A26: for each A there is a D with affine length ≥ A on every incoming generator after the outgoing front. **This is the definition W of the chain.** [OA-I] says explicitly that its own limit "does not settle this criterion"; [OA-VI] settles it.

**[OA-V] Theorem A (extract).** On an open set of data "the metric after rescaling and alignment converges exponentially in logarithmic scale to the same geometry up to constant scale", a discretely self-similar vacuum geometry, in spacetime H^J on unit windows. Every event is visible (Theorem B).

**[OA-VI] Theorems 21.1, 21.8.** There are smooth vacuum data with strictly future-trapped spheres on the slice and a finite last cut in every direction. Both properties persist on a neighborhood of the data.

### 1.3 The argument for the failure of definition W, checked

I isolate what the proof uses. This is a check of logic. The hypotheses are claims of [OA-VI] 10.1, 10.5.2.

> **Proposition 1 [PROVED HERE, given the hypotheses (a) to (d)].** *Let y > 0 and u be continuous functions on J⁺(Σ) with:*
> *(a) y is nonincreasing and u is nondecreasing along future causal curves; y decreases strictly on timelike curves where y ≤ y₀; y → 0 at spatial infinity;*
> *(b) for a ≤ a₀ the level {y = a}∩J⁺(Σ) is a smooth null hypersurface from the sphere {y = a}∩Σ, with affine generators N, 0 < c ≤ Nu;*
> *(c) −g(N,ν) ≤ C at Σ, ν = unit normal; (d) u < −1 in M.*
> *Then there are R and m with Λ_R ≤ m, where the early cone is ∂J⁺(B₀) for a fixed B₀.*

*Proof.* Let R be so large that y ≤ min(y₀,a₀) outside B_R. Let B ⊃ B_R, E = Σ∖B. By (a) y|_E has a maximum a at some p ∈ E, and p ∈ ∂E, since the levels are regular. Follow the generator of {y = a} from p. If one of its points q is in I⁺(E), then y(q) < a by (a). But y(q) = a. So the generator stays on ∂J⁺(E), which is the future boundary of D⁺(B). It is a generator of it, with the normal T−N there. After the point where it meets ∂J⁺(B₀) one has u ≥ min_{B₀}u by (a). By (b) and (d) the remaining parameter of N is ≤ (−1−min_{B₀}u)/c. Normalization by (c) gives a bound m that does not depend on B. ∎

**So the failure of W does not depend on a delicate point, if the exterior description in [OA-VI] is right.** The freedom of B does not help: the point of E that is "closest in y" always gives a short generator. This is the same argument as [SW] Lemma 3.3.

### 1.4 Consequences for the chain

> **Proposition 2 [PROVED HERE, conditional on [OA-VI] Theorem 10.1 and Corollary 10.8].** *For suitable R there is a nonempty open 𝒪 ⊂ X_R such that Λ(x) < ∞ for every x ∈ 𝒪. So the conclusion of Theorem T-W of [T4] is false. Moreover E_A ⊃ 𝒪, so (C_σ) ∧ M4′ is false. M1′ is not contradicted: its conclusion holds on 𝒪.*

*Proof.*
1. *𝒪 is nonempty and open.* The set of 10.1 contains a smooth datum with exact Schwarzschild end, that is, a point of X_R (Kerr slice with a = 0). The topology of X_R (parameters of the slice and C^∞ on B̄_R) is finer than the weighted norm: two Kerr slices with parameters at distance δ differ by O(δ/r) in h and O(δ/r²) in k with derivatives, and Σ_{dyadic ρ}ρ·(δ/ρ)² ≤ Cδ².
2. *Λ < ∞.* Corollary 10.8 (1) or Proposition 1.
3. *A visible TIP with compact trace.* Take P = past of the timelike emitter. Near its end the function y of 1.3 is equal to its constant cap. Since y does not increase to the future, the trace of P lies in the compact set {y = cap}∩Σ.
4. *P is near.* Each q ∈ P is seen in every direction before the finite last time. [MC] Theorem 2 with A = S² bounds the time separation.
5. *P is unenclosed.* Visible implies unenclosed, [W] Proposition 3.2. So x ∈ E_A. 𝒪 is not meagre (Baire). By [T4] 4.3, (C_σ) ∧ M4′ is equivalent to "E is meagre", in version A and, since E_A ⊂ E_ν, also with Definition 2. ∎
*One point to check in 5:* [W] 3.2 uses a segment with the bound (R3). For an exact Schwarzschild end the conformal metric is C^{1,1/2} by 10.1. I did not rewrite (R3) for this class.

**Which of the two fails?** [OUTLINE] In [OA-V] the rescaled metrics converge in H^J to one periodic geometry, on an open set of data, and the end is visible. Slices of such an end are bounded in H^{2+σ}×H^{1+σ}. This is a stable limit set of a tower of an unenclosed end, which **M4′ says does not exist**. The conditions (T2), (T3) were not checked. In [OA-I] the wavelength in units of the remaining scale tends to 0. There one expects no tower, so (C_σ) is the statement in danger [HEURISTIC].

**Strong censorship.** The Lean statement gives a smooth vacuum extension for every datum in an open set of the weighted space. The topology of 𝒟 is finer, and [OA-I] Theorem B states that the set contains data with ADM expansion of order r^{−1}. So the conclusion of Theorem T-S of [T4] is false as well, under the same condition.

**What is not affected.** The statements near Kerr and near Minkowski; Proposition 3.2 of [W]; all conditional theorems as implications. The ledger entry 6.1 (a), "No example with smooth vacuum data is known", must be changed: [OA-VI] 21.1, 21.8 claim such examples.

### 1.5 Reasons for caution
- Preprints, two days old, one organization, without human referee. The Lean theorem covers the headline of [OA-I]. I found no formal statement of Corollary 10.8, and I did not search the modules completely.
- A Lean proof shows the formal statement. The formal definitions (`Mfd`, `Lor`, `MG`, `WideOpen`) need a semantic check. In my reading of the file I found no defect. One reading is not a referee report.
- The result contradicts the working assumption of this campaign. That is not an argument against it. Entry 1.4 (a) of ESTABLISHED_2 and [T4] Section 7 say that an open set with stable unenclosed ends refutes M4′ and weak censorship.

---

## 2. M1′, exactly

> **M1′ [OPEN].** *If 𝒪 ⊂ X_R is nonempty and open and Λ_R ≤ m on 𝒪 for some R, m, then E_A∩𝒪 is nonmeagre.*

X_R: smooth vacuum data on ℝ³, equal to a Kerr slice outside B_R. Λ_R(x) = sup over domains B ⊃ B_R of the least affine length, after C₀⁺, of a generator of ∂D⁺(B) before it leaves ∂D⁺(B) or ends. E_A: data with a TIP that has compact trace and bounded time separation ("near") and that no outer trapped region meets finally.

**Weakest form that the chain needs.** Only the contrapositive at one datum:
> **M1′_min [OPEN], equivalent to M1′ (PROVED HERE, logic).** *Let 𝒪 be nonempty and open, and let all near TIPs of generic x ∈ 𝒪 be enclosed (version A). Then for all R, m some x ∈ 𝒪 has Λ_R(x) > m.*

*Proof.* If M1′ fails on 𝒪, then E_A∩𝒪 is meagre and Λ_R ≤ m on 𝒪, against M1′_min. Conversely, if M1′_min fails for 𝒪, R, m, then Λ_R ≤ m on 𝒪 and E_A∩𝒪 is meagre, against M1′. ∎

**Reversed order.** If (C_σ) and M4′ are granted, E_A is meagre, and M1′ becomes weak censorship itself ([T4] 4.3). So granting them removes no difficulty from M1′. What it gives is the hypothesis "all near TIPs are enclosed", for generic data. Section 4 uses exactly this. By Section 1 the two granted statements are now in doubt.

---

## 3. Scenarios: what is a theorem by citation

| scenario | text opened | hypothesis, compared with X_R | conclusion, compared with definition W | status |
|---|---|---|---|---|
| small data, dispersal | Lindblad–Rodnianski math/0411109, Theorem 1.1: E_N(0)+M ≤ ε, N ≥ 6, h¹ and k in L² with weight (1+r)^{1/2+γ+\|I\|} | holds for Kerr ends at rest. **Fails for ends with momentum P ≠ 0:** k ~ r^{−2} gives ∫r^{2γ−1}dr = ∞ | "future causally geodesically complete", and decay. This gives Λ° = ∞ at once. Λ = ∞ needs absence of focal and crossing points: OUTLINE | Λ°: theorem for P = 0 |
| the same | Hintz–Vasy 1711.00195, Theorem 1.1: smallness of γ−(Schwarzschild) in weights −½+b₀, k in ½+b₀, N = 26, all orders finite | the same comparison, the same restriction | the same | the same |
| near Schwarzschild | Dafermos–Holzegel–Rodnianski–Taylor 2104.08222 | characteristic data on a submanifold of codimension 3; passage from Cauchy data by Cauchy stability is stated there | "null infinity is complete in the sense of" Christodoulou 1999 | theorem, on a set that is not open |
| near slowly rotating Kerr | Klainerman–Szeftel 2104.11857, Giorgi–Klainerman–Szeftel 2205.14808 | closeness to Kerr(a₀,m₀), \|a₀\| ≪ m₀, admissible layer. The exterior of x must have the parameters (a₀,m₀) of the layer, and no momentum | the proof shows that u is an affine parameter of null infinity. This is not literally definition W: the limit r → ∞ is taken first | theorem for null infinity; W: short argument, OUTLINE |
| near Kerr, \|a\| < m | Szeftel 2609.40068 (r^{−3/2−δ}); Hintz 2606.28253 Theorem 13.1 | preprints. For the second, CHECK_KERR_PREPRINTS 1.4 found a step in version 2 that uses a companion paper outside its hypotheses | as above | conditional on preprints |
| spherical symmetry, one trapped sphere | Dafermos gr-qc/0403032, Theorem 1 | needs the extension principle **ΣT′**: a first singularity comes only from the center. "**ΣT′** is violated for a self-gravitating dust" | completeness in the sense of Christodoulou | theorem. In vacuum it has no content (Birkhoff) |
| extremal boundary cases | Kehle–Unger 2211.15742, 2304.08455 | the first: charged scalar field, C^k. The second: vacuum, gluing only to order C² | examples of formation; no statement on null infinity near them | not in X_R; no use for M1′ |
| collapse of large data with an enclosed tip | – | – | – | **OPEN** |

*Not opened as full text:* Christodoulou–Klainerman, Klainerman–Nicolò, and Christodoulou 1999 (used through [W], [TS], which record a reading). Bieri 0904.0620: downloaded, statement not extracted. For ends with P ≠ 0 the theorems of Bieri and Shen have the right decay class (CHECK_2611 5, DISPERSAL 1.3). I did not open them here.

> **Consequence [PROVED HERE, given the cited theorems].** M1′ has content only on open sets 𝒪 that do not meet the closure of the interior of {Λ = ∞}. The stability theorems above put neighborhoods of the small data with P = 0 in {Λ° = ∞}. They say nothing on other data.

**Withdrawn statement.** I do not use arXiv:2611.36865. M1PRIME Theorem 3 stays withdrawn.

---

## 4. The soft theorem: three mechanisms

### 4.1 Setting
(M,g) is a smooth globally hyperbolic spacetime, Σ a Cauchy hypersurface with one asymptotically flat end, r a proper function on Σ, B_c = {r < c} with smooth boundary for large c. Ric(k,k) ≥ 0 for null k. No field equation and no regularity of null infinity is assumed. B₀ and C₀⁺ = ∂J⁺(B₀) as in the definition; for c ≥ c₀ each generator of C_c := the future boundary of D⁺(B_c) meets C₀⁺. (For X_R this is clear, since the exterior is Kerr.) All statements are for the future.

**Advanced time without null infinity.** For p ∈ J⁺(Σ) put ρ(p) := max{r(z) : z ∈ J⁻(p)∩Σ}.

> **Lemma 1 [PROVED HERE].** *(i) ρ is nondecreasing along future causal curves and locally bounded. (ii) ρ = c on C_c. (iii) A future inextendible causal curve has compact trace closure if and only if ρ is bounded on it.*

*Proof.* (i) J⁻(p)∩Σ grows with p; it is compact, and contained in one compact set for p in a compact set. (ii) C_c ⊂ ∂J⁺(Σ∖B_c), and J⁺(Σ∖B_c) is closed, since J⁻(K)∩Σ is compact for compact K. So ρ ≥ c on C_c. If ρ(p) > c, there is z ∈ J⁻(p) in the interior of Σ∖B_c. Move z inside Σ: then p ∈ I⁺(Σ∖B_c), which is open. So p is not a boundary point. (iii) Definition. ∎

**Holes.** Ω = Ω₁∪…∪Ω_N, each Ω_i a compact region with smooth boundary in a Cauchy hypersurface Σ_i ⊂ J⁺(Σ), with outgoing expansion θ⁺ ≤ −θ₀ < 0 on ∂Ω_i. N is arbitrary but finite. Dimension four, affine normalization T+(outward normal) on ∂Ω_i.

### 4.2 The theorem

> **Theorem 1 [PROVED HERE].** *Let c_n → ∞ and A < ∞, and suppose that each C_{c_n} has a generator γ_n that leaves C_{c_n} or ends at affine length ≤ A after C₀⁺. Let Ω be as above. Then at least one of these holds.*
> - *(1) **Uncovered end.** There is a future inextendible null geodesic of finite affine length with compact trace closure whose past does not meet Ω. It is one of the γ_n or a generator of ∂J⁺(Ω).*
> - *(2) **Escaping horizon generator.** There is a future inextendible generator λ of ∂J⁺(Ω) from ∂Ω with affine length ≤ 2/θ₀ and ρ → ∞ along λ. It is a limit of generators λ_n of ∂J⁺(Ω) that end at points q_n ∈ γ_n, before affine length A after C₀⁺, with ρ(q_n) = c_n.*
> - *(3) **Focusing.** For infinitely many n, γ_n reaches a focal point of ∂B_{c_n} or a crossing point of C_{c_n} in M, at affine length ≤ A after C₀⁺.*

*Proof.* Suppose that (3) does not hold. Then for large n γ_n leaves C_{c_n} only by ending, so γ_n is future inextendible in M and has finite affine length. ρ = c_n on γ_n, so its trace closure is compact.
1. Suppose also that (1) does not hold. Then I⁻(γ_n) meets Ω, so γ_n enters I⁺(Ω). For c_n > max_Ωρ the start γ_n(0) ∈ Σ is not in J⁺(Ω): otherwise it is in Ω∩Σ, where ρ = r < c_n. J⁺(Ω) is closed. Let q_n be the first point of γ_n in J⁺(Ω). Then q_n ∈ ∂J⁺(Ω), and q_n ∉ Ω since ρ(q_n) = c_n.
2. q_n ∈ ∂J⁺(Ω_i) for some i, which is constant on a subsequence. So q_n lies on a null geodesic λ_n ⊂ ∂J⁺(Ω) from Ω_i. It starts on ∂Ω_i, orthogonally. Its direction is the outward one: for the inward one, a shift of the starting point into Ω_i gives a timelike connection. It has no focal point before q_n. By Raychaudhuri's equation (θ′ ≤ −θ²/2) its affine length up to q_n is s_n ≤ 2/θ₀.
3. The initial vectors lie in a compact set. Let λ: [0,b) → M be the maximal geodesic of a limit. If liminf s_n = s_\* < b, then q_n → λ(s_\*) on a subsequence, and ρ(q_n) is bounded by Lemma 1 (i). This contradicts ρ(q_n) = c_n. So b ≤ liminf s_n ≤ 2/θ₀, and λ is future inextendible with finite affine length. For s < b, λ_n(s) ∈ ∂J⁺(Ω) for large n, so λ ⊂ ∂J⁺(Ω).
4. I⁻(λ)∩Ω = ∅, since otherwise λ enters the open set I⁺(Ω). If ρ is bounded on λ, λ is as in (1). This was excluded. So ρ → ∞ on λ, which is (2). ∎

**Remarks.**
- The sequence c_n is free. So failure of completeness (Λ_R ≤ m for some R) gives this alternative for **every** sequence c_n → ∞ and **every** finite Ω. Also balls can be replaced by any exhaustion by smooth relatively compact domains B_n, with the same proof (ρ = a function with level sets ∂B_n).
- Completeness follows if one sequence and one Ω exclude (1), (2), (3).
- No predictability, no final state, no regular segment of null infinity, and no decay is assumed.

> **Theorem 1° [PROVED HERE] (whole affine lifetime, functional Λ°).** *Let γ_n be future null geodesics from ∂B_{c_n} with tangent T−N and affine lifetime ≤ A after C₀⁺. Then (1) holds, or (2) holds with ρ(q_n) ≥ c_n, or (2°) for infinitely many n ρ → ∞ along γ_n.* **Focusing does not occur in the list.**

*Proof.* γ_n is inextendible and has finite length. If ρ is bounded on γ_n, steps 1 to 4 apply, with ρ(q_n) ≥ c_n by monotonicity. Otherwise (2°). ∎

### 4.3 Minimal a priori control

**Excluding (2) and (2°).** Call a nondecreasing function w > 0 an *Osgood function* if ∫^∞dρ/w(ρ) = ∞, for example w = 1+ρ.
> **Corollary 1 [PROVED HERE].** *Suppose there are V, a continuous future timelike field T₀ near {ρ = V}, and an Osgood function w such that each null geodesic piece in {ρ ≥ V}∩∂J⁺(Ω)∩J⁻(∪γ_n[0,A]) with affine tangent k satisfies*
> (O) ρ(s₂)−ρ(s₁) ≤ E_V∫_{s₁}^{s₂}w(ρ)ds, *E_V = −g(T₀,k) at ρ = V.*
> *Then (2) does not occur.*

*Proof.* The λ_n converge to λ on the compact part before ρ exceeds V. So E_V is bounded for the λ_n. (O) gives s_n ≥ E_V^{−1}∫_V^{c_n}dρ/w → ∞, against s_n ≤ 2/θ₀. ∎

- *Sufficient in terms of a time field.* Let T be a unit timelike field in the far region, E = −g(T,k), dℓ = E ds the length measured by T, and dρ(k) ≤ C·E. The condition
 **(O_ℓ)** E ≤ C·E_V(1+ℓ) along the λ_n in ρ ≥ V
 excludes (2): ℓ at q_n is ≥ (c_n−V)/C, so s_n ≥ ∫dℓ/E ≥ (C·E_V)^{−1}log(1+(c_n−V)/C) → ∞. It follows from the one-sided bound d log E/dℓ ≤ 1/(1+ℓ)+q(ℓ), q ∈ L¹. **The border of the constant is 1.** With E = (1+ℓ)^{1+ε} the affine length is finite (`check.py` 2). In a regular segment E is bounded ([W] Lemma 3.1), so the condition is weak.
- *Meaning.* (2) is an infinite blueshift of outgoing rays at the horizon. It occurs only if the horizon reaches infinity in bounded retarded time.
- In settled Kerr ∂J⁺(Ω) also contains incomplete rays with ρ → ∞ (they end at the inner horizon). They do not violate the condition, because (O) is asked only in the past of the early strip ∪γ_n[0,A].

**Mass loss, flux, and the Penrose-type bound.** They do not give (O): the photon rocket has finite flux and unbounded blueshift in one direction ([SW] 3.6). But monotonicity of area gives a statement in measure.

> **Theorem 2 [PROVED HERE].** *Let c > max_Ωρ. Let G ⊂ ∂B_c be a set of points whose generators of C_c end at affine length ≤ A after C₀⁺ without leaving C_c before, have pasts that meet Ω, and have area element ≥ j₀ times the initial one up to the first point in J⁺(Ω). Then* **Area(G) ≤ Area(∂Ω)/j₀.**

*Proof.* As in Theorem 1, z ∈ G has a first point q(z) ∈ ∂J⁺(Ω) on γ_z, and a generator λ from y(z) ∈ ∂Ω through q(z), with no focal point before q(z).
1. *Transversality.* If λ and γ_z are tangent at q(z), they coincide near q(z), and γ_z is in J⁺(Ω) before q(z). Contradiction.
2. *Injectivity of z ↦ y(z).* Suppose λ meets γ_z at q and γ_{z′} at a later q′ ≠ q. Then q′ is reached from Σ∖B_c through q by a broken causal curve, so q′ ∈ I⁺(Σ∖B_c), and q′ ∉ C_c. Contradiction. And γ_z ≠ γ_{z′} do not meet before their ends.
3. *Jacobian.* At a nonfocal pair the two null hypersurfaces meet transversally in a spacelike surface. Its area element is j⁺(y)·dA(y) and also j⁻(z)·dA(z), because the area of a section of a null hypersurface does not depend on the section. j⁺ ≤ 1, since θ⁺ < 0 on ∂Ω and θ decreases. So dA(z) ≤ j₀^{−1}dA(y).
4. Points q(z) that are focal for λ have j⁺ = 0. By the same identity of the metric on sections their z have measure zero. ∎

In a nearly flat strip j₀ → ¼ (`check.py` 3). So the solid angle of directions in which a ray from radius c enters the holes within bounded affine length is ≤ 4·Area(∂Ω)(1+o(1))/c². No blueshift condition and no Penrose inequality is used.

> **Corollary 2 (completeness in measure) [PROVED HERE].** *Suppose that for c_n → ∞ the fraction of generators of C_{c_n} with a focal or crossing point, or with area ratio < j₀, before length A tends to 0, and that (1) does not occur for the γ of C_{c_n}. Then the fraction of ∂B_{c_n} whose generators are shorter than A tends to 0.*

> **Corollary 3 [PROVED HERE].** *If in addition the metric is spherically symmetric, all generators of C_{c_n} have the same length, and Λ = ∞ follows without (O).* This is the structure of Dafermos's theorem: his **ΣT′** excludes (1).

### 4.4 From "every near end is enclosed" to a finite number of holes

> **Proposition 3 [PROVED HERE].** *Suppose that every TIP with trace in B̄_c meets an outer trapped region. Then finitely many outer trapped regions Ω₁,…,Ω_N suffice for all TIPs with trace in B̄_c.*

*Proof.* Let 𝒯_c be the set of future inextendible causal curves that start in B̄_c ⊂ Σ with trace closure in B̄_c, parametrized by length of a complete Riemannian metric. It is compact for uniform convergence on compact intervals: limits of inextendible curves are inextendible, and the trace condition is closed. (Let p be on the limit curve and z ∈ J⁻(p)∩Σ with r(z) > c. Since J⁻(p)∩Σ is the closure of I⁻(p)∩Σ for p ∉ Σ, there is z′ ∈ I⁻(p) with r(z′) > c. Then z′ is in the past of the approximating curves, a contradiction.) For a region Ω the set {η : I⁻(η)∩Ω ≠ ∅} is open, since a ≪ η(t) is an open condition. By hypothesis these sets cover 𝒯_c. ∎

So with all compact-trace TIPs enclosed, mechanism (1) does not occur for the C_c with a finite Ω^{(c)} that depends on c. **What can fail is uniformity in c: infinitely many holes that leave every compact set.** This is the known case "infinitely many small black holes" (M1_SCENARIOS, item 1). It now has an exact form: no finite Ω works for all c.

### 4.5 Answers to the questions of the task
- *Can completeness fail only through a naked singularity and infinite blueshift?* **No.** The complete list for definition W is (1), (2), (3). (1) contains ends that are hidden by infinitely many holes going to infinity, not only visible singularities. (3) is absent for Λ°.
- *Do generic data avoid the blueshift (2) by an argument independent of the interior?* **OPEN.** I found no argument. In vacuum (2) needs a horizon that reaches infinity in bounded retarded time. For one hole, nondecreasing horizon mass and energy ≤ M bound the Lorentz factor and exclude it [HEURISTIC, [SW] 5.3]. In [OA-VI], for pulse strengths between the two thresholds, a black region exists and null infinity ends at finite time. The singular end is then visible, so (1) occurs for every Ω.
- *"One trapped surface implies complete null infinity" in smooth vacuum:* **claimed REFUTED** by [OA-VI] Theorem 21.8, on an open set. The trapped spheres there lie beside a visible end. So the enclosure hypothesis "(1) does not occur" in Theorem 1 cannot be replaced by the existence of a trapped surface.

---

## 5. The freedom of B: gain with few lost directions

[SW] Theorem 1 treats lost directions in a hemisphere. Oblique incidence helps also outside this case. u\*(ω) = directional loss time, 𝒞 = smooth strictly convex body with 0 inside, h = its support function in the variables of [SW] 3.2, α(ω) = angle between the ray and the radial direction where the generator meets C₀⁺ in direction ω.

> **Proposition 4 [PROVED HERE, from [SW] 3.1 and 3.3, which have no referee].** Λ(x) ≥ sup_𝒞 inf_ω u\*(ω)/cos²α(ω).

*Proof.* Use B_c = pedal domain of c𝒞, c → ∞. Along a generator du/ds → cos²α uniformly on bounded affine intervals, as long as the ray is in a directional segment: k and ω change by O(1/c) there ([SW] 3.3, step 3). Let κ < inf_ωu\*/cos²α. The function u\* is lower semicontinuous, so finitely many segments cover S² such that each ray has affine length ≥ κ in its segment. The generators stay on ∂D⁺(B_c) by step 4 there. ∎

> **Example.** *If the lost directions are exactly the four vertices ω_i of a regular tetrahedron, then Λ ≥ 9·min_iu\*(ω_i).* Take a smoothing of the cone function max_jv_j·ω with v_j near −ω_j, in general position. At ω_i the active vertex has cos²α near 1/9. The directions with small α lie near the kinks, and these are moved away from the ω_i, where nothing is lost (`check.py` 1: 8.92 at shift 10⁻³). In the flat model 9 is the largest possible factor, since min_θmax_iω_i·θ = ⅓ and [SW] Lemma 3.3.

So few lost directions need an early loss: Λ ≤ m forces a loss time ≤ m/9 in this example. If *all* directions are lost in bounded time, as in [OA-VI], the gain is bounded and Λ < ∞ (Proposition 1).

---

## 6. What remains of M1′

> **(R\*) [OPEN].** *Let 𝒪 ⊂ X_R be nonempty and open with Λ_R ≤ m on 𝒪, and let all near TIPs of generic x ∈ 𝒪 be enclosed (version A). Then for nonmeagre many x ∈ 𝒪 there are c_n → ∞ and a finite union Ω of outer trapped regions such that, with A = m+1:*
> - *(F) each future inextendible null geodesic of finite affine length with compact trace closure that is a generator of some C_{c_n} or of ∂J⁺(Ω) has a past that meets Ω;*
> - *(O_ℓ) generators of ∂J⁺(Ω) in the past of the strips ∪γ_n[0,A] have energy ≤ C(1+ℓ);*
> - *(N) no generator of C_{c_n} has a focal or crossing point before affine length A after C₀⁺.*

> **Theorem 3 [PROVED HERE].** *(R\*) implies M1′. The same holds if the conclusion of (R\*) is weakened to "x satisfies (F), (O_ℓ), (N), or x satisfies the clauses (V), (R) of M1″ in REVIEW_M1 5". For Λ° the clause (N) is replaced by: the rays γ_n with unbounded ρ satisfy (O_ℓ).*

*Proof.* If M1′ fails on 𝒪, then Λ_R ≤ m on 𝒪 and generic x has all near TIPs enclosed. Take x in this residual set with the conclusion of (R\*). For large n each C_{c_n} has a generator of length ≤ m+½ after C₀⁺. Theorem 1 gives (1), (2), or (3). (F) excludes (1), Corollary 1 in the form (O_ℓ) excludes (2), (N) excludes (3). The second form uses REVIEW_M1 5, Theorem 1° replaces Theorem 1 for Λ°. ∎

- (R\*) is **logically equivalent** to M1′ (if M1′ holds, no such 𝒪 exists). No assumed statement is removed. The count stays 3.
- *Gain:* the route through Theorem 1 does not use Li–Zhu 1406.0048, the unchecked elliptic step (2.3) of M1_SCENARIOS, or any preprint. A counterexample to M1′ must now defeat both lists at the same time.
- *By scenario.*

| scenario | reduced to | status |
|---|---|---|
| dispersal (M null geodesically complete) | Λ°: nothing, it is complete by definition. Λ: (N) | Λ°: PROVED HERE (one line). Λ: OPEN without decay |
| collapse, finitely many enclosed holes | (O_ℓ) for finitely many horizons, and (N) | OPEN; complete in measure by Corollary 2 if (N) holds for most directions |
| infinitely many holes | (F) | OPEN, no method |
| compact-trace end with unbounded time separation | (F) | OPEN, no example |

- **Smallest open statement that I can name:** *a vacuum development of x ∈ X_R with finitely many enclosed holes has no horizon generator with superlinear blueshift in the past of the early strips (that is, (O_ℓ)).* It concerns one horizon, in bounded retarded time. Energy arguments suggest it. A proof needs a mass–area inequality for one component.

---

## 7. Recommended order of work
1. Referee for [OA-VI] 10.1, 10.5, and for the semantics of the Lean statement `cosmicCensorship`. One question decides most: *is the set of 10.1 a nonempty open subset of smooth vacuum data with a Schwarzschild end, and is the last Bondi time finite there?*
2. Stop runs that assume (C_σ), M4′, or "generic weak censorship" until point 1 is answered.
3. If the preprints hold: the statements to prove change. Candidates: censorship near the known stable exteriors; description of the boundary of the set {Λ = ∞}; Theorem 1 as a criterion on its complement.

---

## 8. Weak points and search record

**Places where an error is most likely.**
1. *Section 1, input.* I read statements and a few proofs of preprints with well over a thousand pages in total. Proposition 1 uses (a) to (d) as given. Proposition 2, step 3, reads the cap of y at the emitter from 10.5.2 ("extend continuously by constants to the whole future"). The step "M4′ is the one that fails" is an outline.
2. *Theorem 1, step 2.* Ω_i lie in different Cauchy hypersurfaces. ∂J⁺(∪Ω_i) ⊂ ∪∂J⁺(Ω_i) is used, and λ_n can pass through another Ω_j only if q_n ∈ I⁺(Ω_j) or along ∂J⁺(Ω_j); both are consistent with the proof. The end of γ_n in case (3) includes crossing points of two generators without focal point.
3. *Theorem 2, step 4,* and measurability of z ↦ y(z): written briefly. The area formula is used on countably many charts.
4. *Proposition 3.* The closedness of the trace condition is written briefly.
5. *Proposition 4* depends on [SW] Theorem 1, whose proof was not refereed (ESTABLISHED_2, 1.5 (b), level [C]).
6. *Corollary 1.* (O) and (O_ℓ) are two separate sufficient conditions. Theorem 3 uses (O_ℓ).

**Search record (1 January 2027).** arXiv listing, 6 abstract queries ("trapped surface" with "complete" and "null infinity", "weak cosmic censorship" with "vacuum" or "symmetry", "completeness of future null infinity", "outer trapped" with "null infinity"): only Dafermos gr-qc/0403032 treats the step from a trapped surface to completeness. Web, 5 queries: no theorem without symmetry; one source (1710.02422) says that beyond symmetry nothing is known on this relation. Zenodo, 1 query: nothing relevant by title. GitHub, repositories, code, and issues: the repository `openai/math` and the validation repository of Section 1. Junbin Li 2610.26320 (opened): outer trapped surface from two colliding beams in smooth vacuum; conclusion is null geodesic incompleteness, nothing on null infinity. Physics Commons and Hexagon were not opened. INSPIRE: one query, not evaluated. Lemma 1 to Theorem 2 use classical causal arguments (Hawking–Ellis 9.2; Claudel gr-qc/0005031), and I did not find the trichotomy stated. **No novelty claim.**

**Files.** No existing report or script was changed. Downloaded texts were deleted.

**Plain meaning.** We asked why distant observers could lose their future although every singularity is covered. There are exactly three ways: some singular end is not covered by a fixed finite collection of black holes, a horizon runs out to infinity in finite time, or far light cones are focused. That is proved. But on 30 December 2026 a group of papers appeared that says: in pure gravity there is an open set of initial conditions where the singularity stays visible to everybody and the future of distant observers ends. A computer check of their main statement is reported. If this is right, the conjectures that this campaign wants to prove are false in the form that we use.
**Implication:** check those papers first. **Verdict: bad for the conjectures if the papers hold; good for the exact description of how null infinity can end.**

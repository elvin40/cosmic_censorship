# Referee report on GAUGE_IVP.md (2026-12-30)

One referee, one session. The reviewed file was not changed. "The report" = GAUGE_IVP.md, "V2" = BH_SCALAR_FLAT_V2.md, H1 = arXiv:2606.28253v2, H2 = arXiv:2606.28008v1, DR = gr-qc/0309115. Agreement between two automated readers is weaker evidence than a reading by a human specialist.

**Accepted as given, by instruction:** H1 and H2 with the operator repair of V2, 1.3, and DR. I did not re-check their proofs.

**Read today in TeX.** H1: Sections 3.3, 3.4, 4 (definitions), 5.2 to 5.8 (statements, part of the proofs), 11.1 to 11.3 (part), 11.7, 12.2 (Ψ), 12.3 (statement), 13.1 with proof. H2: Definition 5.18, Section 13.1 (statements), 13.2 (low energy), the proof of Theorem 13.21 (low-energy part), the remark on linear scalar waves. DR: Theorem 1.1, assumptions, coordinates, all decay theorems. Kommemi 1107.0949: extension principle and the section on Christodoulou's model.

**Reruns.** `gauge_ivp/check.py` passes, and the output equals `check.log`. My own checks: `review_gauge_ivp/ref_check.py` and `.log` (seconds, all pass).

## 0. Verdicts

| item | verdict |
|---|---|
| (G) gauge, Lemmas 3.2, 3.3 | **Holds as written** |
| (F) bounded retarded time, Theorem 4.1 | **Holds after a stated repair** (Section 2.4). No failing estimate was found. Step 6 is a proof by reference |
| (D) late slab, Lemma 5.1 and (5.6) | **Holds after a stated repair** (Section 3.3): one sentence in the proof of (ii) is false between the event horizon and the apparent horizon |
| (N) uniformity, Lemmas 6.1, 6.2 | **Holds after a stated repair** (Section 4.2): the proof of Lemma 6.1.4 fails for the stated range of parameters |
| Theorem C′ | **Holds after a stated repair** (Section 5), given H1, H2, DR. No refutation was found |
| Last sentence of Theorem C′ (no trapped surface at the start) | Argument is correct in structure. The curvature and area bounds of Andersson–Metzger: **not checked** |

**First failing line in reading order:** Theorem C′, "x₀ has a neighborhood 𝒰 in the data space 𝒳". The hypotheses do not imply x₀ ∈ 𝒳 (Section 5.1). This is a defect of the statement, not of the method.

**First failing step in a proof:** Lemma 5.1, proof of (ii): "to the past along outgoing curves r increases inside the black hole". Next: Lemma 6.1, proof of item 4: "it follows from γ ≥ γ₋ > β and small ε, η₀, ε_𝓚". Both have short repairs, given below.

---

## 1. (G): the gauge source

**1.1 The nonlinear operator.** With g = g^e_s for 𝔱\* ≤ 7/4 one gets P^♯ = Ric(g^e_s) − δ\*Υ + δ\*(χ₋Υ) − 2dφ^e⊗dφ^e = 0, for all s. This is exact. It needs no equation in H1's gauge for g^e_s, only the Einstein equations. Correct.

**1.2 How H1 uses the early family.** I searched all occurrences. H1 uses the equation of h_{−s} (`EqD6AbsExt`) only for these facts: P vanishes for 𝔱\* ≤ 7/4 when h = 0, and forward solutions keep the support in 𝔱\* ≥ 1 (text after `EqD2PFwd`; Definition `DefD6Aug5`; Lemma `LemmaEfPPsi`; Theorem `ThmSt`, Step 3). In addition H1 needs the class (⟨𝓔^C⟩,3+ε_𝓘) of h_{−s}, smallness, and smoothness in s. The report supplies all of them. H1 says that its arguments for the linear operator are not affected by the change from P to P′, because the difference has support in 𝔱\* ≤ 2.

**1.3 Decay toward time-like infinity.** ϑ^e has compact support in time. So it has every order at ι⁺ and 𝓚⁺. It does not depend on h. So D_hP^♯ = D_hP, and admissibility, constraint damping, and the spectral theory do not change.

**1.4 Decay at null infinity.** The term δ\*ϑ must be in the source class with exponents 𝓔^C+1, and F₁₁ ∋ (2,0) for the (11) component. The dangerous terms are ∂₁ϑ₀ and ∂₁ϑ_a, since ∂₁ gains no power. The condition (3.3) is the right one. An arbitrary metric of class ⟨𝓔^C⟩ violates it, as the report says.

**1.5 Lemma 3.3 for s ≠ 0** (point 2 of the author's list). Correct. I checked these points.
- Formula (3.5) follows from `Eq1Ups0`, because g_{λκ}g^{μν}(Γ(g)−Γ(g₁)) − g_{λκ}g^{μν}(Γ(g)−Γ(g₂)) contains only Γ(g₂)−Γ(g₁). No derivative of k occurs.
- For an exact boost, du′ has in the frame (du, dr, r dω) the orders 0, 2, 1 (`ref_check.py` 1). So the pullback of ρ(du)³ is order 1 in (111) only, and the pullback of O(ρ²)du+O(ρ³)dr is O(ρ²)dx¹+O(ρ³). H1, proof of Lemma `LemmaKBo`, gives the same: φ\*dt\* = a dt\* + O(ρ).
- The products k·C: C is O(ρ) only in (111). It meets g¹¹, which is O(ρ²)+4k₀₀, and k₀₀ has exponents in 𝓔^C. Exponents 𝓔^C+1. Correct.
- The zeroth order part: the leading term of g₂−g₁ is a multiple of ρ(dx¹)². Contraction with 𝔠^Υ gives ρ²dx¹. Allowed in ϑ₁.

**1.6 Compatibility and constraints.** η = Υ−ϑ_tot−κ−ϑ^e vanishes near 𝔱\* = 1 identically, not only on the surface. So η and its normal derivative vanish there. η solves a linear homogeneous wave equation. So η = 0, and Ric(g) = 2dφ⊗dφ. No constraint on the slab is needed. Correct.

**1.7 The cut-off.** 𝔱\* = t\*(1−(t\*/r)^{1/2}) near 𝓘⁺ (H1, after `EqDftstar`). The choice 2.5, a function of τ alone near 𝓘⁺, is possible and creates no half-integer exponents.

**Verdict: holds as written.** The idea is correct and makes the hyperboloidal initial value problem unnecessary. The price is Theorem 4.1, which must produce a solution in the gauge relative to the dynamical round metric.

---

## 2. (F): bounded retarded time around a large round solution

**2.1 Does H1's exterior theory apply?** Not its theorems. `ThmEx0`, `ThmExPhg`, and `ThmExBoStab` need h small and a background with Ric(g⁰) = 0. The dynamical round metric is neither. But two other parts apply to large h:
- Proposition `PropExOpLin` (structure of the linearized operator) requires only that g is Lorentzian and that g−g_b is in the class. No smallness. The class permits a large (11) term 2(m−M)/r. Correct.
- The identity `EqExFwNLin` is used after subtraction of the exact background equation. So Ric(g⁰) ≠ 0 is harmless: the source is only the O(ε) mass transition.

So the report is right that a new estimate is needed, and Step 4 gives it.

**2.2 The estimate of Step 4.** I verified (4.4) as a divergence identity for one angular mode (`ref_check.py` 3). The absorption order is consistent:
1. ϑ (fiber inner product): −Cϑ(a/r)|∂₁w|² against 2η(a/r)|∂₁w|². This works for each bound of A. It uses that A is lower triangular with nonnegative diagonal.
2. ν, then N: the term (c) needs Cη^{−1}ν² ≤ 4Nν; the terms (a), (d) need N large.
3. R₁, after N: the errors have a factor r^{−1/2}.

The function estimate (a) integrates ∂₁ from t\* = u₀−1, where w vanishes, and the end term has the good sign. The commutator with r∂₀ gives r^{−1/2} times terms of top order. Commutation with ∂_{t\*} and rotations gives terms of lower order with large coefficients; induction on the order handles them.

R₁ depends on T, on the size of x₀, and on N. This is allowed: J⁺(Σ₀)∩J⁻(S_T)∩{r ≤ R₁+2} is compact in the development of x₀ for each R₁.

**2.3 Non-compactness, point 5 of the task.** The region reaches 𝓘⁺ and space-like infinity. It is covered by three parts: near space-like infinity (V2, Theorem 3.2, background exactly Schwarzschild), the compact part (Cauchy stability), and Step 4 (up to 𝓘⁺ for bounded t\*). So the perturbed solution is controlled up to 𝓘⁺, in the restricted data space, with a constant C_T.

**2.4 Repairs to write into the text.**
1. *Overlap of Steps 3 and 4.* V2, Theorem 3.2 holds on H1's domain Ω_{ext,r₀}, that is, for t\* ≤ −r₀+const with r₀ large. So Step 3 reaches t\* ≤ u₀ only if u₀ is chosen sufficiently negative. This is possible, since every smaller u₀ is also allowed (φ̄ = 0 there). Or start Step 4 earlier.
2. *Future boundary.* {t\* = const} is not space-like in general for the perturbed metric. Use {t\*+C r^{1−ℓ} = const}, as H1 does. The region T+τ₁+2 leaves room.
3. *"Step 0"* is cited in Step 3 and does not exist. It is the paragraph on the background with the correct mass.
4. *Number of derivatives.* The topology of 𝒳 has a fixed number d. Theorem 4.1 needs d′. One must say that d′ does not depend on x₀ and T. This is true: the losses come from a fixed number of steps, and Schwarzschild metrics of all masses are equivalent by scaling. Otherwise use the C^∞ topology for 𝒳.
5. *Step 6.* "The iteration of V2 applies" is acceptable, but it is a proof by reference to a proof by reference. The needed facts are: solvability of the linear problem at each small (k,f) in the class, tame bounds, smoothing operators, and a small source. The first two are Steps 4 and 5. A final text must state the linear theorem with its tame estimate as a separate proposition.

**2.5 Boosted family.** The field near infinity is a boost about the event τ = 0, so a boost about t = 0 plus T times a translation. Both are tangent to Y⁺ and are isometries of Minkowski space. H1, Lemma `LemmaKBo`, then holds with the same proof; the translation adds only O(ρ) and O(v) terms. In coordinates pulled back by Θ_s the problem is one fixed background with lower-order gauge terms that depend on s. So s₁ does not depend on T. Correct.

**Verdict: holds after the stated repair.**

---

## 3. (D): the late slab

**3.1 The DR rates.** They are quoted correctly, and they are the proved ones.

| statement of the report | source in DR |
|---|---|
| (5.1): v^{−3+ε}r^{−1}+v^{−3} for φ, θ, ∂_v(rφ), r ≤ δv | Theorem `final1`, ω = 3 |
| (5.2): v^{−1}u^{−2+ε}, u^{−3+ε}, u^{−2} | Theorem `final2`, ω = 3 |
| (5.3): r^{−3}; mass difference v^{−5} | (`deutkalu`); Theorem `5/2` |

DR's Theorem 1.1, case 1, has exactly the hypotheses "compact support" and "trapped surface". No sharp lower bound and no conjectured rate is used. "Trapped surface" means a round one there.

DR has only φ and first derivatives. All higher derivatives are the report's own work, items (i) to (vi).

**3.2 Higher derivatives.** I checked each item by hand.
- (i): ∂_vF_n = −(n+1)cF_n+G_n with c = 2κϖ/r² ≥ c₀ in r ≤ R. Correct (red-shift).
- (iii), (iv): the integrals close at the claimed rates.
- (v): the equation (5.5) has the source 2νϖρ(1−μ)^{−1}ψ, with the factor ρ. This factor is essential: it gives y₁ = O(u^{−1}). Then y₂ = O(1), y_k = O(u^{k−2}). The model tail t/(t²−r²)² has the coefficients T^{−2}/4, 0, −1/16, T/16, −3T²/64 of ρ,…,ρ⁵ (`ref_check.py` 4), consistent with this.
- (5.6): correct at each γ, also for the coefficients with index above r ~ T.
- The table 5.3 is correct. The only failing entry is φ at remainder order 3+ε_𝓘, by T^{ε_𝓘+ε′}. The metric needs no such exception: its worst coefficient is T^{−3+ε_𝓘+ε′}.

**Independent support.** Gautam 2412.17927 proves decay of all scaling derivatives for large data (rate v^{−1+ε}, and with Luk–Oh the sharp rate v^{−3} on the horizon). The first rate alone would not be enough here; the second is.

**3.3 Inside the horizon.**
- *Extension principle.* The citation from memory is correct. Kommemi, Theorem on the generalized extension principle: a first singularity in a region of finite volume with 0 < r₀ ≤ r ≤ R does not occur; and a proposition gives finite volume for each past set J⁻(p) that does not reach v = ∞. For the uncharged massless field the same paper states, from Christodoulou, that no Cauchy horizon emanates from i⁺ and that the singular boundary is space-like with r = 0. DR quotes the same result. So each ingoing ray in the black hole with large v reaches r = 0, and the development contains M_f ≤ r there.
- *Defect.* The text says that r increases to the past along outgoing curves inside the black hole, and that 1−μ ≤ 0 there. Both are false in the layer between the event horizon and the apparent horizon. There 1−μ > 0.
- *Repair.* For v ≥ v_I with v_I large, the layer lies in {2M_f−δ ≤ r ≤ 2M_f+δ}, since r on the horizon is monotone with limit 2M_f. Follow an outgoing curve from (u,v) to the past. In the trapped part r increases. In the non-trapped part r ≥ 2ϖ ≥ 2M_f−δ, because ϖ decreases inward there only by ≤ Cδ sup|F₀|². So the curve stays in {r ≥ min(r(u,v),2M_f−δ)} until v = v_I. The layer adds to the Gronwall inequality a term Cδ sup|F₀|, which is absorbed. The rest of the argument, with the continuity in r̲, is correct.

**3.4 Is it a full hypersurface?** Yes: S_T is a slab {0 ≤ τ ≤ τ₁+1, r ≥ M_f}. It contains the interior part, the surface r = M_f is space-like there, and the outer end is 𝓘⁺. It does not reach space-like infinity, and it must not, since the mass there is larger than M_f by a fixed amount. H1's Step 3 needs only the slab.

**Verdict: holds after the stated repair.** The smallness is quantified and depends only on x₀.

---

## 4. (N): translation in time and the weighted norm

**4.1 Translation.** g_{b₀} is stationary. H1's cut-offs are applied in τ. So the constants of H1 depend on b₀ = (M_f,0) only. T enters only through the size of the slab data and, after T is fixed, through C_T. The neighborhood is chosen last. There is no circle. This replaces uniformity in T completely, if the statement (6.1)–6.2 on the scalar field holds.

**4.2 Lemma 6.1.4: the stated proof fails.** H2 requires (`EqDFTFourierScriDecay`)
- (R1) (order at 𝓘⁺) ≥ (order at ι⁺) − min(order at 𝓚⁺, 1−ε).

In V2, Proposition 4.3, the first application has β′ = min(β,5/4) and order at 𝓚⁺ equal to ½+½ε_𝓚. With order γ+1 at 𝓘⁺, (R1) reads γ+1 ≥ 5/4+2−½−½ε_𝓚, that is, **γ ≥ 7/4−½ε_𝓚**. The lemma allows each γ₋ ∈ (β,z\*) with β > 3/2. For example β = 1.52, γ₋ = 1.6 violates (R1) (`ref_check.py` 2). If z\* ≤ 7/4 there is no admissible choice at all. V2 did not see this, because it used the order 4+ε_𝓘 at 𝓘⁺.

*Repair.* Use β′ := β−½ in the first application. Then:
- (R1): γ₋+1 ≥ β+1−½ε_𝓚. True.
- Lemma 4.1 of V2 needs β′ ∈ (½+½ε_𝓚, 3/2+½ε_𝓚) and β′ < z\*. True for 3/2 < β < 2.
- The second application needs β′+3− ≥ β+2, that is, β′ > β−1. True.

The second and third application satisfy (R1) as the text says. I tested all three on random parameters (`ref_check.py` 2). So Lemma 6.1.4 holds.

**4.3 "Only products of φ enter"** (point 3 of the task). I went through all occurrences of φ.
- *Metric equation:* dφ⊗dφ only. The condition for a product is a(γ)+a(γ′) ≥ 0 for γ+γ′ ≤ 4+ε_𝓘+s. This holds if and only if γ₋ ≥ 1+s; the pairs with one index at γ₋ are trivial. The expansion argument (coefficients first, then remainders) is correct, because the largest order that is needed is 4+ε_𝓘 in the (11) component and one less in the others.
- *Scalar equation:* φ enters linearly, with metric coefficients of order ≥ 1 that are small without weights. The source order γ+1 needs φ only at order ≤ γ, and a is non-increasing. Correct.
- *Admissibility in H2, Definition `DefSDWAdm`:* the entries 2∂₁(rφ), 2∂₁²(rφ), 4∂₁(rφ) at 𝓘⁺ and a remainder of order ρ^{1/2} relative to them. So only N_{γ₋}(φ) ≤ T^{−1/2}‖φ‖ is needed. Correct.
- *High norms in the tame estimates:* they contain the same weights as constants. Correct.
- *Slab size:* exponents γ₋−5/2+ε′ < −½+ε′ and ε_𝓘−½+ε′. Correct.

**4.4 Smoothing operators.** The smoothing must be one operator that is bounded in each norm of the finite set Γ. Convolution along commuting b-fields that contain ρ∂_ρ has this property. Two lines are missing: the operator must act on the coefficients c_z and on the remainder in a consistent way after the cut-off to a neighborhood of 𝓘⁺, and the support may grow only by small amounts. H1 smooths each expansion term separately, which for different γ gives different operators; so the change made by the report is necessary, and it is correct in principle.

**Verdict: holds after the stated repair.**

---

## 5. Theorem C′

**5.1 The statement.** 𝒳 contains only data that are, near infinity, boosted Kerr data on Boyer–Lindquist slices plus a finite expansion with Re z > 3/2 plus a remainder. A smooth spherical datum with compactly supported φ is Schwarzschild near infinity by Birkhoff's theorem, but on an arbitrary asymptotically flat slice. So x₀ ∈ 𝒳 does not follow. Item 7.1 of the report notices this but does not change the theorem. *Repair:* add the hypothesis "x₀ is a static slice near infinity" (V2, Section 8, had it), or state the result for the modified slice.

**5.2 Open, and not only round data** (point 7). 𝒰 is an ε-ball around x₀ in 𝒳, so it is open in the stated topology, after 2.4.4. It contains data without any symmetry: V2, Lemma 7.3 (given Chruściel–Delay) applies near each smooth spherical datum that is static near infinity, not only near the Kehle–Unger datum. The report does not say this, and it should. 𝒰 is not open in the usual spaces of asymptotically flat data, as Limit (i) says.

**5.3 Same development.** H1's region {𝔱\* ≥ 1, r ≥ M_f} lies in the domain of dependence of the slab: r = M_f is space-like and is crossed only toward smaller r. So the solution belongs to the maximal development of x. Correct.

**5.4 Complete null infinity.** The late part follows from V2, Theorem A.4. The part with bounded retarded time only adds affine length. Correct.

**5.5 Consistency of quantifiers.** x₀ → M_f → thresholds of H1 and of Lemma 6.2 → T → ε_T. Correct.

**5.6 Consequences in Section 8.** Item 1 is correct with 5.1. Item 2 is marked by the author as not matched in the function spaces; I agree, and it should not be quoted as a theorem.

---

## 6. The author's own list (Section 10 of the report)

| no. | question | answer |
|---|---|---|
| 1 | Does H1 use the early equation only through the vanishing for 𝔱\* ≤ 7/4? | Yes (1.2). Also class, smallness, and smoothness in s |
| 2 | Lemma 3.3, items 3–5, s ≠ 0 | Correct (1.5) |
| 3 | Theorem 4.1, 4(e), order of N and R₁ | Correct (2.2) |
| 4 | H2's condition with the lower order γ₋+1 | **Fails in the first of three applications.** Repair: β′ = β−½ (4.2) |
| 5 | Block (00)…(trace-free) without φ at leading order | Correct: the coupling −4dφ⊗_s dψ is of leading order only in (11) |
| 6 | Bounds inside the horizon | Correct after 3.3 |
| 7 | Class of data of DR | Correct. Compact support gives ω = 3 |

---

## 7. Prior work

Commands and output: `review_gauge_ivp/prior.sh`, `prior.log`.

| channel | object | result |
|---|---|---|
| INSPIRE, forward citations | H1 (20 papers), Hintz 2606.27658 (3), Dafermos–Holzegel–Rodnianski–Taylor 2104.08222, Klainerman–Szeftel 2104.11857, DR, Luk–Oh 1402.2984 and 2404.02220, 2302.08916, 2212.14093, Kehle–Unger 2211.15742 (the last eight filtered by title words, after 2020) | no paper with this statement |
| INSPIRE, citations of H2 | 0 records | INSPIRE does not resolve this paper. **No coverage** |
| INSPIRE full text and recent papers of 8 authors | 11 queries | none |
| arXiv | 11 abstract queries | none |
| Web search, Zenodo, GitHub | 4, 3, and 3 queries | none |
| Hintz's page | five addresses, all 404 | **not covered** |
| Semantic Scholar | request limit reached | **not covered** |

**Nearest results.**
1. Luk–Oh 2108.13379: the same type of statement for *dispersing* spherical solutions of the same system (large data, perturbations without symmetry, an open set). It should be cited in the introduction as the direct counterpart.
2. An 2505.11399: formation of Kerr black holes in vacuum, by combining short-pulse data with Klainerman–Szeftel.
3. Kehle–Unger 2603.10378: complete description near Reissner–Nordström, within spherical symmetry.
4. Lin, GitHub `LeoLam233/kerr-newman-stability`, Paper III: Einstein–Maxwell by an extension of the method of H1, unrefereed, written with AI tools. Another matter field, near stationary data, no collapse. I read only the summary. It is relevant prior work on the coupling of matter to H1.
5. Tresoldi 2611.03708 (Dirac, spherical symmetry) and 2612.34877 (Kerr–Newman, asymptotic region).

I found no earlier proof of Theorem C′. The coverage of H2's citations is empty, so this is weak evidence of novelty.

---

## 8. The strongest statement that I would sign

*Assume the statements of H1 and H2 listed in V2, Section 10, for the operator P^♯, and DR. Let x₀ be a smooth spherical one-ended Einstein–scalar datum with compactly supported scalar field that is a static Schwarzschild slice near infinity and whose development contains a round trapped surface. Then x₀ has a neighborhood in 𝒳, containing data without symmetry, whose developments have complete future null infinity, contain trapped surfaces, and converge in the exterior to subextremal Kerr metrics, with φ → 0.*

**Conditions of this signature.**
1. The repairs 2.4, 3.3, 4.2, 5.1 are written into the text.
2. The linear theorem behind Steps 4 to 6 of Theorem 4.1 is stated separately, with its tame estimate.
3. H1 and H2 are correct. They are unrefereed. H1 needs the operator repair, and this repair was checked by automated readers only.

**Order of concern, largest first:** H1 and H2 themselves; the nonlinear step of Theorem 4.1, which is written by reference; the smoothing operators in the weighted norm; the rest.

**What it is not:** a proof of weak cosmic censorship. The size of the neighborhood is not controlled near the threshold of black hole formation, and 𝒳 has empty interior in the usual spaces of asymptotically flat data.

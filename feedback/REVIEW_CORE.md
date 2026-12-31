# Referee report on CORE.md (2026-12-31)

One referee (AI), one session. Conventions of CORE.md: k > 0 for contraction, θ⁺ = H − tr_S k, λ = k₁+k₂ (two smallest eigenvalues).
[E] = Eardley, *Gravitational collapse of vacuum gravitational field configurations*, J. Math. Phys. 36 (1995) 3004, gr-qc/9411024. [B] = Burnett, *Collapsing regions and black hole formation*, J. Math. Phys. 37 (1996) 1434, gr-qc/9508008. [AEM] = Andersson–Eichmair–Metzger, 1006.4601. TeX of all three read.

## 1. The volume criterion

### 1.1 Status relative to prior work: KNOWN
**The criterion, the functional, the constant 1, and the Kasner radius were published in 1995.** CORE 2.2 ("one web search found nothing") and CORE 7 are wrong on this point. [AEM], which CORE cites for its "Section on condensation of matter", states Eardley's theorem in that same section.

| source | exact statement |
|---|---|
| [E] Theorem 1 | "Let (N,g_ij,K_ij) be an initial data set for general relativity. If K_min > area(∂V)/volume(V) for some bounded region V as above, then an apparent horizon exists within N." K_min = Min_V(k₁+k₂). Assumes the dominant energy condition and a surrounding surface with H > \|Tr K\|. Proof: integrate Jang's equation over V |
| [AEM], theorem quoted from [E] | "If there is Ω ⊂ M such that k_min(Ω) Vol(Ω) > Area(∂Ω), then there is an apparent horizon in M" |
| [B] Section III | S(C) = A(C) − ∫_C κ, κ = k₁+k₂. **Theorem 3:** "If S(Ω) ≤ 0 for some Ω ∈ C²(Σ), then there exists a future trapped region in Ω, provided conjecture 2 … holds". No energy condition and no asymptotic condition. Proof: minimize S inside Ω; H ≤ κ ≤ tr_S K on the boundary |
| [B] Conjecture 2 | existence of a minimizer of S inside Ω with C^{1,1} boundary, C² off a closed null set. "can probably be proven using the ideas and techniques of geometric measure theory" |

Also already in these papers: the criterion is empty on maximal slices ([E] IV.E, [B] after Theorem 3); the Kasner radius R > 3t/(p₁+p₂), which is CORE Corollary 3 for D = 4 ([E] IV.A); the integral form (instead of the minimum of λ); the form S(C) = ∮(1−ζ·n) with div ζ = κ, which is CORE's duality remark in 4 (item 3).

**What CORE adds to [B].** (i) A penalty in a collar of ∂U replaces the obstacle ∂Ω. The minimizer then has no contact set, so the standard interior regularity theorem applies and no conjecture is needed. The price: strict inequality, and a trapped region in a neighborhood of Ω instead of inside Ω. (ii) The remark that the constant is sharp (hyperboloid). (iii) The C⁰ × L¹ stability. I did not find (i)–(iii) in print. (i) is a routine completion of [B] and must be described in this way. **No novelty claim for the criterion is possible.**

*Search.* arXiv listing queries, five web searches on the inequality and its wording, INSPIRE and Semantic Scholar citation lists of [E] (17 citations) and [B] (one), DataCite, GitHub code search. No later proof of Burnett's Conjecture 2 and no later version of his Theorem 3 was found. The one citing work of [B] (Iarochkin et al. 2026, doi 10.5281/zenodo.25535917, preprint without peer review, abstract read only) proves the related bound ∫_V m/ℓ ≥ ∫_V p for closed Cauchy surfaces (p = sum of the smallest principal curvatures, ℓ = affine length) and says that it has a local form. Its text was not obtained (Zenodo returned code 429). It must be read before any claim about (i).

*Relation to Schoen–Yau 1983 and Yau 2001.* Not a corollary of either. Those use μ−|J| and the scalar curvature of the Jang graph; they are empty in vacuum without a boundary term. The criterion uses only the divergence form of Jang's equation, or no Jang equation at all.
*2-convexity.* λ > 0 is the "strictly 2-convex" condition of Galloway–Ling (1705.06705; also 2508.00524, 2607.29447).

### 1.2 The proof, line by line

| step | verdict | reason |
|---|---|---|
| tr_Π k ≥ λ | holds | minimum of the trace over planes is k₁+k₂ |
| 1, choice of λ′ | holds | λ is locally Lipschitz; dist(Ω,∂U) > 0; take λ′ = λ−ε−Mη with a cutoff η |
| 2, existence | holds | λ′ bounded, U relatively compact, perimeter lower semicontinuous |
| 3, distance from ∂U | holds | for a.e. s, ∫_{E∩{d<s}}Δd = ∫_{∂*E∩{d<s}}⟨∇d,ν⟩ + Area(E∩{d=s}); the sign is as claimed. Boundary parts on ∂U count in Per with the good sign |
| 4, regularity and signs | holds | E is a free minimizer near its boundary, H = λ′ for the outward normal, θ⁺ = λ′−tr_S k ≤ −ε |
| 5 | holds | F(E) ≤ F(Ω) < 0 |
| "nonempty region with θ⁺ ≤ −ε on ∂E" | **repair** | ∂E can be empty. Σ closed, Ω = U = Σ, λ > 0 (a Kasner torus): the hypothesis reads ∫λ > 0 and E = Σ. **Add: every component of U has nonempty boundary** |

*Which type of argument.* It is a direct construction of a strictly outer trapped surface. The barrier is made by the penalty. **No existence theorem of Andersson–Metzger or Eichmair is used, so their boundary hypotheses are not needed.** They are needed only for the further statement "there is a MOTS outside E", which requires an outer untrapped surface that encloses E. Then the outermost MOTS exists by those theorems.
*What "outer" means.* θ⁺ is taken along the normal out of E on **every** component of ∂E. E can have holes, and it can be disconnected. This is the notion used in the ledger (an outer trapped region hides what it contains, given the null energy condition and an outside). "No symmetry, no field equation" is correct for the existence of E. **The statement that E is hidden needs the null energy condition.**
*What "near Ω" means.* E lies in a given neighborhood U. E need not contain Ω, need not lie in Ω, and need not meet Ω for a given U. It meets Ω if U is small enough: each component of a minimizer has F ≤ 0, so its volume is ≥ c(sup λ)^{−3} by the local isoperimetric inequality, and Vol(U∖Ω) → 0. ([E] IV.D notes that Ω itself need not contain a trapped surface that avoids a given thin finger; this is consistent.)

*Sharpness: holds.* On t = −√(1+r²) in flat space h is hyperbolic and k = h. Area−2Vol = 4πχ−2π+2πe^{−2χ} > 0 and 2Vol/Area → 1. For c < 1 the hypothesis ∫λ > c·Area is met by large balls. No compact E there has θ⁺ < 0: at a first contact with a shrinking horosphere H ≥ 2 = tr_S k. CORE uses this last fact without a proof; this line supplies it.

### 1.3 Exact final statement
> **Theorem (Eardley 1995; Burnett 1996; regularity step completed in CORE).** *Let (Σ,h) be a smooth Riemannian 3-manifold, k a smooth symmetric 2-tensor (positive for contraction), λ = k₁+k₂. Let Ω ⊂ Σ be compact with finite perimeter, and U ⊃ Ω open, relatively compact, with smooth boundary that meets the closure of every component of U. If ∫_Ω λ dV > Area(∂Ω), there are ε > 0 and a nonempty compact E ⊂ U with ∂E ≠ ∅ of class C^{2,α}, H_{∂E} − tr_{∂E}k ≤ −ε on all of ∂E for the normal out of E, and Area(∂E) < ∫_E λ. If U is close enough to Ω, E meets Ω. The constant 1 cannot be lowered. In a spacetime with the null energy condition E is an outer trapped region.*

**Item 1: the theorem holds after the stated repair. It is known, up to the regularity step. Verdict: good as a tool, bad for the originality statement in CORE 2.2.**

---

## 2. The consequence and persistence (CORE 2.3)

| statement | verdict |
|---|---|
| Corollary 1: a slice U ⊂ P∩I⁺(q), P unenclosed in version A, gives ∫_Ω λ ≤ Area(∂Ω) for all compact Ω ⊂ U | **holds.** E is a compact part of an acausal slice, extends to a Cauchy hypersurface, and lies in P∩I⁺(q). "Every Ω" means every Ω **with a neighborhood in the slice inside P∩I⁺(q)** |
| the same for visible P, slices in the past of null infinity | holds with the null energy condition; vacuum has it |
| slices that leave P | **holds only as stated there** (extra condition: no violation on regions of U that miss P). By item 1.2, "E meets Ω" also gives it if Ω ⊂ P is compact: E can be taken in a small neighborhood of Ω. So for Ω ⊂ P the remark is not needed |
| Corollary 2: h_j → h in C⁰, k_j → k in L¹ | **holds.** \|λ_{h_j}(k_j)−λ_h(k)\| ≤ C\|k_j−k\|+C\|h_j−h\|\|k\|. Area(∂Ω) converges for a fixed Ω of finite perimeter. The limit needs no regularity. The theorem is applied to each smooth (h_j,k_j), so no bound is needed |
| "with weak convergence of k the statement fails in general" | holds: λ is concave, so ∫λ is only weakly upper semicontinuous, which is the wrong direction |
| Corollary 3 (Kasner) | holds, and gives nothing new: the balls in question are already trapped by the direct bound R > (D−2)t/(1−p_max). D = 4 is in [E] |
| Corollary 4 | holds. The addition "a slice of a visible end … must have exponential volume growth" holds only for **complete slices of infinite volume**. Slices inside a singular end are usually incomplete, and then it says nothing |

**Compatibility with the repaired definition (REVIEW_ENCLOSED).**
- *Version A (weak censorship): compatible.* Every outer trapped region counts.
- *Definition 2 (admissible enclosures): not automatic.* The criterion gives no bound on the quality number N, since N contains sup norms of h and L⁶ norms of ∂h and k, and the criterion contains none of these. CORE says this for Corollary 2, and it is correct.
- *What can be added [argument here].* Let a slice have a chart B̄₂ of scale s inside I⁺(Σ), acausal, with rescaled data that satisfy (e1) with number n₀. Let Ω ⊂ B_{2−2/n₀} and ∫_Ω λ − Area(∂Ω) ≥ δ (rescaled). Take ε = δ/(2Vol Ω) and U = B_{2−1/n₀}. Then E is an enclosure with N ≤ max(n₀, 2Vol(Ω)/δ, n₀)+1 after a small smoothing of ∂E. **So a violation with margin on slices of uniformly bounded quality gives admissible enclosures.** The margin δ and the bound n₀ must be uniform along the scales. The bound comes from the slice and not from the criterion.
- *Consequence.* For Definition 2 the inequality ∫_Ω λ ≤ Area(∂Ω) may be used only on slices with bounded quality, up to an error that tends to 0 with the scale. "Late slices … for every Ω" is correct for version A only.

**Item 2: holds (version A); for Definition 2 it holds after adding bounded quality and a margin.**

---

## 3. "No accumulation" (CORE 2.1)

| statement | verdict |
|---|---|
| (2.1) dA/dt = (1+a)A − 𝒦 | **holds.** From [Nos] (3.3), (3.4): d(e^{−t−B}A)/dt = −e^{−t−B}𝒦. In the round case it is (1.20a) of Christodoulou 1999 with A = 1/κ₀, a = ζ₀² |
| Proposition 2 | **holds**, vacuum, pointwise on one generator |
| "divides A by about 1+κ" | holds if 𝒦 is about 1. 𝒦 contains the curvature of the sections, and that curvature changes with the shear on the other generators. So the sentence is not a bound without a hypothesis on 𝒦 |
| Proposition 3, (2.3), (2.4) | **holds, and no homothety is used.** Re-derived: with V = aL−L̲, the variation along aL has no derivative of a, since L stays the generator of the same null cone. The area terms give ½aθ_L². The curvature terms give 2K_S, hence 8π per unit of τ by Gauss–Bonnet. Conditions to state: S_τ is a sphere, V is normal to it, and its L̲ coefficient is nonzero |
| "each scale brings its own budget of 8π" | **holds as an identity.** The right side also contains ½aθ_L²−qθ_L, which has no sign. So 8π alone is not the bound |
| "the deficit is not carried to the next scale" | holds for ∮θ_L if it stays bounded, by (2.4) |
| "accumulation over scales is refuted as a source of trapping", "PROVED in three forms" | **fails as worded (row 0.5; Section 5, feature 1).** See below |

**The repair of row 0.5.** An identity on one tube does not exclude trapped spheres elsewhere. The refutation comes from the example, not from the identities: Christodoulou's solutions with 0 < k² < 1/3 have 2m/r = k²/(1+k²) on N at all scales and need not have a trapped sphere.
The converse sentence "the gain must come from one scale, not from a sum over scales" is **false in the solved model.** The hypothesis of Christodoulou's Theorem 2.1 is γ = ∫(κ₀−1)dt = ∞, and this is a sum over scales of 2m/(r−2m) on N. It amplifies exterior differences by e^{γ}. CORE says the same two lines later ("the difference of A … grows like e^{t+B}"). Correct wording:
> *Moderate strain on infinitely many scales does not force a trapped surface in the solution itself. Its sum over scales does amplify perturbations of the solution, and this is the instability mechanism. For smooth exterior perturbations the amplification is too weak at the known rates.*

**Item 2: the identities hold; the claim "refuted" must be replaced by the sentence above.**

---

## 4. The many-scale criterion through Jang's equation (CORE 2.4)

**What is proved.** If U has no closed embedded surface with H = ±tr k and has the strict boundary barrier, then the Jang solution f with f = 0 on ∂U exists, and *for this f* a band S²×(0,T) satisfies c ≤ 8π/α+3/4+3π²/T², where c is a lower bound of ρ²[2(μ−|J|)+|A−k|²].

| step | verdict |
|---|---|
| (J) existence | cited correctly: 2301.08270 Section 6, "Then there exists a regular solution to the Dirichlet problem for the Jang equation", under the untrapped condition. That text is itself an outline that refers to Yau 2001 and Eichmair |
| (2.7) | holds (complete the square with X; \|v\| < 1). The hypothesis μ ≥ \|J\| is not needed for the proof, only c > 8π/α |
| 1, eigenfunction | holds |
| 2, 3, choice of H₀ | holds; H₀ → +∞ at the inner end and −∞ at the outer end, which are the correct barrier signs |
| 4, minimizer | holds by the cited theory; a component that separates the ends exists by homology of S²×I |
| 5, second variation | **re-derived, holds.** The terms in ∇_S u give −¾∫\|∇_S u\|²/u² ≤ 0. The square gives ⅔H₀² (minimum at w = H₀/3) |
| 6 | holds; h̄ ≥ h gives areas and \|∇̄ρ\| in the right direction |
| numbers 11/4, cones reach 2 | hold. The sharp number is not known |

- **With matter it is explicit.** Dropping |A−k|² gives a criterion in the data only: 2ρ²(μ−|J|) ≥ c₀ > 8π/α+3/4+3π²/T² on the band forces an apparent horizon, future **or past** type. This is a scale-invariant relative of Schoen–Yau 1983 and 2301.08270. I did not search prior work for this form.
- **In vacuum it is not a criterion on the data.** It says: no horizon implies that |A−k|²ρ² of the unknown f is not above 11/4 on all scales. No lower bound of |A−k| in terms of (h,k) is proved; the compactness remark is an outline and stays below 11/4. So rows 0.4 and "sufficient for an apparent horizon" in 4 (item 4) must say "for the Jang solution, which exists only if there is no horizon".
- "The same operator as for one ray" is a correct observation about the form. No theorem connects the two.

**Item 4: holds, given (J). It is an a priori inequality for f in vacuum, and a criterion only with matter.**

---

## 5. Christodoulou's mechanism (CORE 1), against the papers

| claim | verdict and text |
|---|---|
| the logarithm belongs to one thin annulus | **holds.** 1999, p. 192 (Theorem\*): "consider the annular region in C₀⁺ bounded by two spheres … there are positive constants c₀ ≤ 1/e and c₁ ≥ 1 such that if δ₀ ≤ c₀ and η₀ > c₁δ₀ log(1/δ₀) then S₂ intersects an apparent horizon before S₁ reduces to a point on Γ". The phrase "price for the missing upper bound" is an interpretation; the paper does not say it |
| "not a sum over scales" | holds for the logarithm. **Does not hold for the mechanism:** (2.1) γ(t) = ∫₀ᵗ(κ₀−1)dt′, "we shall assume in the following that the function γ is unbounded" (p. 190–191) |
| Theorem 2.1 | quoted correctly: "Let γ be unbounded. Suppose that either I does not tend to a finite limit as t → ∞ or, otherwise, θ₀(0) ≠ lim I(t). Then A is nonempty, v₀ = v\* = 0" |
| Theorem 3.1 | correct; g(s) = e^{−γ/4} at s = e^{−t−5γ}. **Small repair in 1.3:** h is a mean *square*. For γ = κt the bound on the *amplitude* of the perturbation at N is s^{κ/(8(1+5κ))}, half the exponent printed |
| Theorem 4.1 | correct. f₁ has limit 1 at 0⁺ and vanishes for s < 0; f₂ is absolutely continuous and vanishes for s ≤ 0; "Π_ϑ intersects E at only one point"; "E has positive codimension in the space of initial data" (BV ∩ L¹) |
| 2m/r constant on N, all scales | **holds.** 1994, p. 644: at s = s\*, "e^{2λ} = 1+k²", and λ depends on the similarity variable only. So 2m/r = k²/(1+k²) |
| "0 < k² < 1/3 … and no trapped sphere" | **repair.** 1994, Theorem 3.1 and pp. 643–644: for each k there is a one-parameter family of exteriors, and an open part of it has an apparent horizon. Write "for the exteriors that end at the critical point P₀" |
| limit condition automatic for continuous data (Proposition 1) | **holds, conditional.** e^{−γ(t_j)}θ₀(t_j) → 0 needs θ₀ bounded along a sequence. This is not known for a general singular point. The result is a dichotomy: θ₀ grows like e^{γ} along N (then Theorem 2.1 gives a horizon), or the condition is automatic. "In particular every one-parameter family …" needs both hypotheses for every parameter |
| "no codimension from the equation for continuous data" | holds under the same hypothesis, and agrees with An–Tan, who get their one direction in the AC class from the second condition only |
| Proposition 4 (vacuum shear) | algebra holds; the same condition (σ bounded along a sequence) applies. The source term is as stated for affine λ; I checked its structure, not each coefficient |
| notation | "a" means μ/(1−μ) in 1.1 and accumulated shear rate ζ₀² in 2.1. They agree only for self-similar solutions |

**Item 5: holds after the stated repairs.**

---

## 6. Literature: smooth spherical data, Einstein–scalar field, 3+1

**The claim "no genericity theorem in a C^k or C^∞ topology in 3+1" stands as "not found".** Two sources state it as open, or give the reason:
- Cicortas–Kehle, 2412.09540: "In the smooth class, both the question of the formation of naked singularities and the question of their genericity remain open." *(December 2024)*
- Cicortas, 2605.19143 on 3+1: "the space of initial data … has a low-regularity topology, namely AC, which is necessary in order to activate the blueshift instability."

| identifier | what is proved | class |
|---|---|---|
| Christodoulou, math/9901147, Theorem 4.1 | see Section 5; E is defined with γ unbounded | BV ∩ L¹; one of the two directions is AC |
| An–Tan, 2402.16250 **v2 (December 2026)**, Theorem 1.1 and exceptional-set theorem; preprint | charged system: "absolutely continuous characteristic data with complete future null infinity are dense in X_adm^AC, and the exceptional set E has complex codimension at least one" | AC. It covers all data in the class: the case of finite blueshift is removed by An–Chen–He |
| An–Chen–He, 2612.33501, main theorem; preprint | extension if sup γ_Q(u,v_\*) < ∞ on the terminal cone. Notes a different proof by Cicortas and collaborators for the uncharged case | AC. The TeX abstract and theorem were read here, not only a summary |
| An–Chen–He, 2610.20469; related 2610.20468 (μ < 3/8); preprints | C¹ extension with bounded Doppler exponent | C¹ data; **not** a genericity statement |
| Li, 2508.07655, Theorems 1.1–1.3; preprint | "For any p ∈ (0,k²), the k-self-similar solutions of naked singularities are unstable under C^{p/(1−p)} exterior perturbations"; interior version; interior BV version for general singular data | below the threshold k²/(1−k²) |
| Zheng, 2605.16235, with Singh–Zheng 2605.16095; preprints | k-family, 0 < k² ≪ 1, "nonlinearly stable … in the topology of C^{1,k²/(1−k²)}_loc"; "particularly implies that [they] are stable under small smooth perturbations". The background is **not** smooth, so this is no counterexample for smooth data | threshold class |
| Zheng, same paper, appendix | "there exists a smooth … f ∈ C^∞ supported on the exterior … such that the MGHD of φ_k+f contains a trapped surface"; large in the threshold norm | one perturbation |
| Cicortas, 2605.19143, main theorem; preprint | "For any k ≥ 2, the maximal development of generic C^k asymptotically AdS characteristic data does not contain naked singularities": open and dense | **2+1**, Λ < 0; blueshift ≥ 2 log(u₀/u) |
| 2612.15843; preprint (**missing in CORE**) | locally naked singularities at the collapse threshold, "the first examples … with regular initial data in the Einstein-scalar field model" | 2+1 |
| Reiterer–Trubowitz, 1203.3766 (**missing in CORE**) | a real analytic solution near Choptuik's; "covers an open neighborhood of the past light cone of the singularity"; "We do not study perturbations" | 3+1, local |

**Two corrections to CORE 1.4.**
1. *"The rigorous existence of a smooth naked example is open."* Correct only for a global example with a visible future. A smooth (analytic) local singular solution is proved in 1203.3766.
2. *"For smooth spherical data the genericity statement is open."* **This depends on the topology.** For smooth data with the AC topology a density statement follows from the AC theorems [argument here, not refereed]: let ϑ be smooth and exceptional. An arbitrarily small AC perturbation gives a trapped sphere at some u < 0. Its causal past lies in the regular region u ≤ u₁ < 0. C^∞ is dense in AC (mollify), and trapped spheres persist under small AC changes of the data there. So **smooth data that form a black hole lie arbitrarily AC-close to ϑ**, and one trapped sphere gives complete null infinity in this model (Dafermos). Zheng's appendix is this argument for the k-family. What is open is density or codimension in C^k or C^∞. Write it so.

*Search channels.* arXiv listing queries (naked singularity, blueshift, cosmic censorship with generic or codimension, critical collapse; authors An, Cicortas, Singh), web searches, GitHub repository search (nothing relevant). Citation lists of the 2026 preprints were not obtained (rate limit). No Google Scholar.

**Item 6: holds as "not found", after both corrections.**

---

## 7. Other parts of CORE

- *Theorem 3 (conditional):* the use of Corollaries 1 and 2 is correct. The covering argument and [Exit] Theorem 1 were **not checked**. It inherits version A.
- *Section 4, item 2 ("(A) is false at (−1,2,2)/3"):* depends on [Exit]; **not checked**.
- *Section 5 table:* consistent with the items above, except feature 1 (Section 3).
- `core/checks.py` was rerun; the output equals `checks.log`.

## 8. Lines of CORE.md to change

| place | change |
|---|---|
| 0.1, 2.2, 2.6, 7, and "simple new test" in "Plain meaning" | attribute to Eardley 1995 and Burnett 1996; "regularity step completed here" |
| Theorem 1 | add: every component of U has nonempty boundary; E hides its content only with the null energy condition |
| Corollary 3 | cite [E] IV.A for D = 4 |
| Corollary 4 | "complete slice of infinite volume" |
| 0.2 | "version A"; for Definition 2 add bounded quality and a margin |
| 0.4, 4 (item 4) | "for the Jang solution"; explicit only with matter |
| 0.5, 5 (feature 1) | wording of Section 3 |
| 0.7, 1.3 | "if θ₀ is bounded along a sequence on N"; exponent for the mean square |
| 1.2 | "exteriors that end at P₀" |
| 1.4 | table and two corrections of Section 6 |

## 9. Ledger

**Yes: the volume criterion (statement 1.3) and its consequence for version A may enter the ledger, as a known theorem of Eardley (1995) and Burnett (1996) with the regularity step completed in CORE, and not as a new result; for Definition 2 only with bounded quality and a margin.**

**Plain meaning.** The new test for trapped regions is correct, but physicists published it in 1995 and 1996. Our text closes one technical gap that the second paper left open. The statement that repeated medium waves "cannot" matter is too strong: they do not trap light themselves, but they make the solution sensitive.
**Implication:** the test can be used in the program, with credit. **Verdict: good as a tool, neutral for the conjectures, bad for originality.**

## 10. Where an error in this report is most likely
1. Section 2, admissible enclosures: the smoothing of ∂E and the bound on N are sketched in two lines.
2. Section 6, correction 2: uses continuous dependence in the AC class up to the trapped sphere (BV theory of 1993), cited from memory and not read.
3. "Not found" for a proof of Burnett's Conjecture 2: the citation lists for 1996 papers are incomplete.

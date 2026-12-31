# Weak censorship for generic smooth spherically symmetric scalar field data: the tower chain in the round model (2026-12-31)

One author (AI), one session, no second reader. Script, log: `round_smooth/star.py`, `star.log`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, Λ = 0, one asymptotically flat end, regular center, dimension 3+1.
Levels: **THEOREM [id]** (published); **PREPRINT [id]**; **PROVED** (argument here, not refereed, from the named inputs); **[REV f; r]** (project proof f, read by one AI referee r); **[PROJ f]** (project proof, one author); **CONDITIONAL**; **NUMERICAL**; **OPEN**; **REFUTED**.
[T4] TOP_DOWN_4, [EE] EXIT_ECHO, [RE] REVIEW_EXIT, [Syn] SYNTHESIS, [GA] GROWTH_A, [RGA] REVIEW_GROWTH_A, [GB] GROWTH_B, [NL] NOLIMIT, [ND] NODUST, [Lim] LIMITS, [Dr] DRIFT, [R1] RATE_ONE, [RR] REVIEW_REVERSE, [OE] ONE_EXIT, [ROE] REVIEW_ONE_EXIT, [RC] REVIEW_CORE.

**Purpose.** This is the proving ground for the vacuum chain of [T4]. It is not the goal of the project.

## 0. Results

**One line: the round smooth conjecture does not close.** The chain is complete except for one step, the analog of M4′. That step is reduced to two exact statements, (R1) and (R2).

| no. | statement | level |
|---|---|---|
| 0.1 | **Literature.** Genericity (density or codimension) in C^k or C^∞ for this model in 3+1 was not found. Two papers call it open (quoted in 1). It is a theorem in the absolutely continuous class (preprints), and in C^k in dimension 2+1 (preprint) | search, Section 1 |
| 0.2 | **Theorem 1 (analog of M1′).** If null infinity is incomplete, the datum is untrapped before its first singular label and this label is finite. The proof uses a published theorem of Dafermos. It replaces the input that [RGA] 5.6 marks "not checked" | PROVED |
| 0.3 | **Theorem 2 (stability of limit sets, no compactness hypothesis).** For generic smooth data in an open set of untrapped singular data, the set of rescaled limits is stable: nearby data have limit sets in each given neighborhood, from one common time on. So the smooth estimate (C_σ) is **not needed** for the category step of the chain | PROVED, inputs [NL] 3.1 to 3.4, [ND] |
| 0.4 | **Theorem 3 (hidden limits).** At times with bounded lag, a limit whose exterior contains a trapped sphere hides the end. So each such limit of untrapped data has an untrapped exterior | PROVED, inputs [Lim], [Dr], [ND] |
| 0.5 | **Theorem 4 (exit at one periodic limit).** m = 0 for every self-similar or echoing solution with regular center. So the condition N > m of [OE] is N ≥ 1, and the exit theorem is [EE] Theorem 5 | m = 0 PROVED here; exit [REV EE; RE] |
| 0.6 | **Theorem 5 (dichotomy).** If smooth censorship fails in the form "some P_R has interior", then either **(I)** a finite-dimensional compact set of smooth untrapped eternal solutions attracts an open set of smooth data, or **(II)** on an open set, generic data lose smooth compactness | PROVED, inputs in 4.3 |
| 0.7 | **Theorem 6.** In case (II) one of two things occurs: a light ray in the closed past set has mean blueshift rate ≥ 1 in its own logarithmic clock, or a limit has no regular center | PROVED (4.4) |
| 0.8 | **Conditional theorem.** (R1) "case (I) does not occur" and (R2) "case (II) does not occur" imply: smooth data with complete future null infinity are residual | CONDITIONAL (Section 5) |
| 0.9 | A regular static solution with φ = ct shows that the state with mean rate exactly 1 is a weak limit of solutions with regular center. So (R2) does not follow from the universal bounds. It also corrects one sentence of [GB] 3.1 | PROVED, SYMBOLIC check |

**Plain meaning.** In round symmetry, two of the three gaps of the vacuum plan can be closed or avoided. What remains is this: nobody can show that a smooth, visible, repeating or irregular collapse cannot attract all nearby starting data. We now know that such an attractor would have a finite number of degrees of freedom, or the collapse would lose smoothness in one of two described ways.
**Implication:** in vacuum the instability statement is the center, as expected. The smooth estimate can be moved to the place where it is used. **Verdict: good for the method, neutral for the conjecture.**

---

## 1. Literature state

### 1.1 What is proved for generic data

| source (opened) | exact content | class |
|---|---|---|
| Christodoulou, Ann. of Math. 149 (1999), math/9901147, Theorem 4.1 | exceptional data have two-parameter families of good perturbations; "E has positive codimension". He assumes γ = ∫μ/(1−μ)dt unbounded on the singular cone | BV |
| An–Tan, 2402.16250 v2 (December 2026), preprint, Theorem 1.1 | "absolutely continuous characteristic data with complete future null infinity are dense in X_adm^AC, and the exceptional set E has complex codimension at least one" | AC |
| An–Chen–He, 2612.33501, preprint; also 2610.20469, 2610.20468 | extension if the blueshift exponent is finite on the terminal cone (AC); C¹ versions, one with sup 2m/r < 3/8 and bounded blueshift. These are not genericity statements | AC; C¹ |
| Li, 2508.07655, preprint, Theorems 1.1 to 1.3, Remark | k-family unstable in regularities below k²/(1−k²); interior BV instability; Baire genericity in AC from density and Cauchy stability | below threshold; AC |
| Zheng 2605.16235, Singh–Zheng 2605.16095, preprints | k-family stable in a localized C^{1,k²/(1−k²)} class. "The validity of the Weak Cosmic Censorship conjecture … for initial data with derivatives in C^{0,k²/(1−k²)}∩BV remains open at this time" | threshold class; disputed linear step, SZ_CONFLICT |
| Cicortas, 2605.19143, preprint, main theorem | "For any k ≥ 2, the maximal development of generic C^k asymptotically AdS characteristic data does not contain naked singularities" (open and dense) | **2+1**, Λ < 0 |
| Cicortas–Rodnianski, 2612.15843, preprint | locally naked singularities at the threshold of collapse, with C³ data. Instability to non-collapse uses a mass gap. "The conjecture leaves open the possibility for the existence of non-threshold naked singularity spacetimes" | **2+1**, Λ < 0 |
| Reiterer–Trubowitz, 1203.3766 (abstract) | a real analytic solution near Choptuik's, on "an open neighborhood of the past light cone of the singularity". "We do not study perturbations" | 3+1, local |

### 1.2 What is said to be open
- Cicortas–Kehle, 2412.09540: "In the smooth class, both the question of the formation of naked singularities and the question of their genericity remain open."
- Cicortas, 2605.19143, on 3+1: "the instability mechanism in [Christodoulou] required working in a topology defined by a low-regularity class of solutions. Thus, the question of weak cosmic censorship in a smoother topology remains open even in this setting."

So the theorem of the task, if proved, would be of independent weight. This is "not found", and not a proof that it does not exist.

### 1.3 The topology must be named
[RC] item 6 argues that smooth black-hole data lie AC-close to each smooth exceptional datum. I checked the argument. It holds, and the project gives a finer form.
> **Proposition 1 [PROVED; inputs [GA] Theorem 4 with the range of [RGA] 4.1, openness of trapping in AC].** *Let f = rφ_v be smooth untrapped singular data, and β < m₀/(4(1+5m₀)), m₀ > 0 the universal constant of [GA] Theorem 2. In each C^{0,β}∩AC neighborhood of f (φ in C^{1,β}) there are smooth data with a trapped sphere, so with complete null infinity.*

*Proof.* Take β < p < m₀/(4(1+5m₀)). f+λ(v−V)₊^pχ has a trapped sphere for each λ ≠ 0, and it is small for small λ. Mollify it. The mollified data converge in C^{0,β} and in AC, and the trapped sphere persists. ∎
- **This is density in a coarse topology and not genericity in C^∞.** Openness in AC gives an AC-open, AC-dense good set. Its complement can still contain a C^k ball, since such a ball has empty interior in AC. The open question is density in C^k or C^∞.

### 1.4 Search
arXiv interface (5 queries); INSPIRE citation lists of six papers (264, 7, 6, 11, 5, 12 items; recent titles read; the record that was returned for 1902.08759 is a different subject, so that list has no use); four web searches; Zenodo (8 queries, one repeated after code 429); GitHub (2). TeX sources read in part: 2412.09540, 2605.19143, 2605.16235, 2508.07655, 2402.16250, 2612.33501, 2610.20469, 2612.15843, 1107.0949, gr-qc/0403032. Zenodo 24226610 and 25795301 concern exteriors of echoing solutions and not genericity. An announced joint paper of Cicortas and others on continuation (named in 2610.20469) was not found. Hexagon and Physics Commons were not queried directly. **No claim of novelty.**

---

## 2. The chain in the round model

### 2.1 Definitions
- **Data.** Y = smooth f = rφ_v on an outgoing cone, r = v/2, with C^∞ convergence on compact sets and the norm ‖f′‖₁+‖f/v‖₁+‖f‖₂. Y is a complete metrizable space, so Baire's theorem applies. Labels: u = v at the center.
- **V(f)** = first singular label (supremum of L with a regular closed triangle 0 ≤ u ≤ v ≤ L). O = (V,V), C = {v = V} its past cone, r_C its radius, t = −log r_C, σ = log(r/r_C), a = μ/(1−μ), μ = 2m/r, γ = ∫a_C dt, b = t−γ, D_c = lag function of [Dr] 3.1, θ = r∂_rφ, ζ = −r∂_uφ/ν, h = ∂_r(rφ).
- **P_R** = {V(f) ≤ R, and ∂_vr > 0 on all cones u < V(f)}. This is "unenclosed end in the box R". P = ∪P_R.
- **Enclosed** = there are spheres with ∂_vr ≤ 0 on cones u < V. In this model an outer trapped region is bounded by such a sphere. Scale, quality number, and version A against Definition 2 of [T4] play no part: one sphere with ∂_vr ≤ 0 before O completes null infinity (2.2).
- **Tower of f** = the rescaled orbit X_f(t), t ≥ t₀: the fields (φ−φ_C(t), a, log ν, log λ) at time t+s, radius rescaled by r_C(t), as functions of (s,σ), σ ≤ 0. **State** H_f(T) = h as a function of x = r/(u_*−u) on [0,X], X slightly beyond the past cone, modulo constants, T = −log(u_*−u).
- **Complete null infinity:** Definition W of [T4]. In spherical symmetry all directions are equal, so W, W′, and W″ do not differ by directions. W′ and W″ differ by lim and limsup; Theorem 1 gives lim = ∞.

### 2.2 M1′_sph is a theorem
> **Theorem 1 [PROVED; input THEOREM gr-qc/0403032].** *If f ∈ Y is not in P, future null infinity is complete.*

*Input.* Dafermos: "If 𝒜 is non-empty, then 𝓘⁺ is future complete", and "If 𝒬∖closure(J⁻(𝓘⁺)) ≠ ∅, then 𝓘⁺ is complete", under his assumptions A′ to ΣT′. They include the extension principle away from the center, which holds for the scalar field.
*Proof.*
1. *V < ∞ and f ∉ P.* There is a sphere with ∂_vr ≤ 0. Use the first statement (his proof needs only 𝒜∪𝒯 ≠ ∅).
2. *V = ∞ and some cone has bounded radius.* Later cones too, so 𝒬∖closure(J⁻(𝓘⁺)) is not empty. Use the second statement.
3. *V = ∞ and r → ∞ on every cone.* Let E = ν/(1−μ) ≥ ν. E increases in v; put E_∞(u) = lim E(u,v). E_∞(0) < ∞ by the norm of Y. Each ray v reaches the center at u = v, so ∫₀^vν du = v/2, and ∫₀^vE_∞du ≥ v/2. So ∫₀^∞E_∞du = ∞. The affine length of the ray v between u = 0 and u = U₀, normalized at u = 0, is ∫₀^{U₀}[λE](u,v)/[λE](0,v)du. For v → ∞, λ(u,v)/λ(0,v) → 1, because ∫aν/r du ≤ CM/r(U₀,v) → 0. So the length tends to ∫₀^{U₀}E_∞du/E_∞(0). Let U₀ → ∞. ∎
- This gives {incomplete} ⊂ P. The converse is not claimed. For a datum in P the boundary can be a light cone singularity with complete null infinity (Kommemi 1107.0949 names this possibility).
- It replaces Theorem 18 of the other body in [Syn] Lemma 1, so the last sentence of [GA] Theorem 3 ("null infinity is complete for a residual set") no longer depends on it.
- *Small point.* The published theorem is for a spacelike curve S. For cone data take S in the regular region near the first cone. This is routine and not written.

### 2.3 (C_σ)_sph: the weak form is a theorem, the smooth form is open
**Universal bounds.** On v ≤ V before O, for every datum, without genericity: 1−μ ≥ g_\*; ∫_Iθ²dσ and ∫_Iζ² ≤ Cℓ log(1/ℓ) for log intervals of length ℓ; moduli of continuity for φ and a [NL 3.1 to 3.3; [NL] 3.1 is also Proposition 3.3 of 2612.33501]. Limits exist, solve the equations exactly, and converge strongly in L²_loc of the first derivatives, on r > 0 [ND].
- **So the space 𝒳 of rescaled orbits and their limits is compact and metrizable (local uniform convergence), and the shift is continuous.** This is the analog of Lemma A of [T4], with no assumed estimate.
- *What BV theory gives.* The theorem of 1993 (small variation implies regularity) gives a lower bound: scale-invariant variation ≥ ε₀ at every time before O. An upper bound sup_t TV(t) < ∞ is not known ([Lim] 6.1.2). The bounds above do not control a derivative of θ, and they say nothing at r/r_C → 0. **So the expectation "(C_σ) follows from BV theory" is not confirmed.**
- *Smooth form* ((C_σ) with derivatives and center): OPEN. It is excluded from the category step by Theorem 2 and returns in (R2).

### 2.4 The limit set is stable, without (C_σ)
> **Lemma 1 [PROVED; [RGA] 5.2, [Syn] Lemma 2].** *P_R is closed in Y. V is lower semicontinuous. So on 𝒪 = int P_R the set C_V of continuity points of V is residual.*

> **Theorem 2 [PROVED; inputs 2.3, Cauchy stability].** *Let 𝒪 = int P_R ≠ ∅. There is a residual set G ⊂ C_V with this property. For f ∈ G let ω(f) ⊂ 𝒳 be its limit set. For each open W ⊃ ω(f) there are t₁ and a neighborhood U of f with X_g(t) ∈ W for all t ≥ t₁ and all g ∈ U∩C_V. Moreover ω: G → {compact sets} is continuous for the Hausdorff distance on a smaller residual set.*

*Proof.*
1. *Continuity at fixed t.* Let g_j → g in C_V. Then V(g_j) → V(g). For cones u ≤ u₁ < V(g) the solution of g is regular on a compact region that contains v ≤ V(g)+η, since ∂_vr > 0 there. Cauchy stability gives X_{g_j}(t) → X_g(t) in 𝒳 for each t.
2. Let W₁, W₂, … be the finite unions of a countable basis of 𝒳. Z_{i,n} = {g ∈ C_V : X_g(t) ∈ closure W_i for t ≥ n} is closed in C_V by 1. C_V is a Baire space. Let G be the complement of all boundaries ∂Z_{i,n}.
3. Let f ∈ G. Choose i with ω(f) ⊂ W_i ⊂ closure W_i ⊂ W. By compactness of 𝒳, f ∈ Z_{i,n} for some n. f is not on the boundary, so it is interior.
4. So ω is upper semicontinuous on G. A map of this type into the compact subsets of a compact metric space is continuous at the points of a residual set (Kuratowski, Fort). ∎

- **This is step L6 of [T4] with towers that exist for every datum.** In the vacuum chain the same step needs (C_σ).
- *Control.* The proof uses no special property of the scalar field beyond the universal bounds. Where a stable naked solution exists (sigma model), the conclusion is true and gives no contradiction.

### 2.5 Hidden limits hide the end (MARGIN in the round model)
> **Theorem 3 [PROVED; inputs [Dr] Theorems 1, 2, [Lim] 4.3 Step 6, [ND] 3.5].** *Let f be smooth, t_n → ∞, D_c(t_n) ≤ C₀. A subsequence of X_f(t_n) converges to a limit that is C^j across C for each fixed j < m, with a collar [−d,s₂] on both sides. Solve the characteristic problem outward from the limit data on C (times ≥ 0) and on the collar. If this exterior has a sphere with ∂_vr < 0, trapped spheres of f accumulate at O. So for f ∈ P it has none.*

*Proof.* At t_n the collar of f has uniform smooth bounds on both sides. ζ_C(t_n+·) converges strongly in L²_loc, so φ converges in H¹ on C. The characteristic problem on r > 0 depends continuously on these data, and ∂_vr < 0 is an open condition. ∎
- For f ∈ int P_R such times have positive lower density, for some c > 0 ([Syn] Theorem C), and nonflat limits occur ([Syn] 5.7, [EE] Theorem 2). *Implication:* the limit set of each such datum contains a smooth-collared, nonflat limit with untrapped exterior.
- *Smooth self-similar limits:* all have trapped exteriors ([PROJ SS_EXTERIOR]; the self-similar part is Christodoulou 1994). So they do not occur at such times. This includes K = 1/3, the one member with N = 0. **The step "limit contains a trapped piece ⇒ end enclosed" applies.**

### 2.6 Table of the chain

| step of [T4] | round form | mark |
|---|---|---|
| M1′ | Theorem 1 | **theorem** (published input, short argument here) |
| L1: E is a countable union of closed sets | P = ∪P_R, P_R closed | [REV Syn; RGA] |
| (C_σ), as used in L2 to L6 | not needed: Theorem 2 | PROVED here |
| (C_σ), smooth form | needed only for exit | **OPEN** = (R2) |
| L7, hidden germ | Theorem 3 | PROVED here |
| M4′ | "for f ∈ G∩int P_R there are W ⊃ ω(f), t₁, and g_k → f in C_V such that X_{g_k} leaves W after t₁" | **OPEN**; reduced in 4, 5 |
| category step | [T4] 2.1, abstract form Lean-checked in `lean/Towers` (I did not make the round instance in Lean) | – |

As in [RR] 3.3 the statement M4′_sph for all such f is equivalent to int P_R = ∅ for each R. So it contains the whole remaining content.

---

## 3. Limit sets that are one orbit

### 3.1 Which symmetries move the vertex: none
> **Lemma 2 [PROVED].** *Let a nonflat self-similar or echoing solution have a regular center. Then no spherically symmetric Killing field that commutes with SO(3) exists. So m = 0 in the round class.*

*Proof.* Let Z be one. Then Zr = 0, so Zμ = 0. At a center point Z is tangent to the center line. If Z vanishes there, its flow fixes the point and the direction of the line, so dZ = 0 and Z ≡ 0. So Z ≠ 0 along the center, and Z is tangent to r = const. So μ is a function of r. The homothety gives μ(e^{−Δ}r) = μ(r), or μ constant. μ(0) = 0, so μ ≡ 0. ∎
- *Outside the round class* m can be positive: K = 1/3 is the flat homogeneous universe, and its space translations move O. The round class does not see them. This is a second reason why the round model is simpler than vacuum.
- **Without scaling the lemma is false.** φ = ct with a static metric and a regular center is an exact nonflat solution: in Bondi form θ = cr/ḡ, g′ = gθ²/r, (rḡ)′ = g. The remaining equation holds identically (`star.py`, residual 0). For large r it tends to the state a = 1, ḡ = cr, g = 2cr, 2m/r = ½.
- *Correction to [GB] 3.1:* "a static state with a regular center is flat" is false. The conclusion there (the vector E_tr does not vanish on 𝓚) is still correct: on this solution the rescaled states tend to the flat state, and 𝓚 contains none.

### 3.2 The hypotheses (H1) to (H3)

| hypothesis of [OE] | round form | status |
|---|---|---|
| (H1) mean blueshift rate < 1 on N | κ = ⟨a_C⟩ < 1 | automatic for limits of f ∈ int P_R: κ = 1 for one periodic limit gives max b = o(t), against [Syn] Theorem C (i). κ ≤ 1 always, [R1] Theorem 1 |
| (H2) no trapped rays | each ingoing ray inside C reaches the center before O, (B2) of [EE] | not trivial, although only radial rays occur. If it fails, 4.4 gives an interior ray with mean rate ≥ 1 |
| (H3) isometries | field shift and sign only | PROVED (Lemma 2) |
| N > m | N ≥ 1 | m = 0 |

> **Theorem 4 [REV EE Theorem 5; RE 5.4].** *The smooth data whose rescaled interior converges to some smooth echoing solution with (B1), (B2) and N ≥ 1 form a meagre set.*

- The proof perturbs the data and uses surjectivity of the linear evolution onto a dense set. The gap "(R)" of [OE] 5.3 does not occur: compactly supported changes near v ≤ V stay in Y.
- Known limits: ten echoing solutions, all with N ≥ 1 (NUMERICAL). Existence and one growing mode of the first solution: 1203.3766 and unrefereed computer proofs.

### 3.3 Echoing solutions with N = 0
None is known. By [EE] Addendum and Theorem 3, such a solution with untrapped exterior attracts an open set of smooth data. The first unproved line of NAKED_MODE stays: *"a smooth echoing solution with N = 0 has a trapped exterior."* I did not improve it. The parity theorem of the self-similar class uses one real function of the rate and one smoothness coefficient. For echoing solutions both are infinite-dimensional, and N has no known formula in the background ([PROJ INDEX_FORMULA]).

---

## 4. Attack on the remaining statement

### 4.1 Sum over scales: γ
[RC] corrects CORE: Christodoulou's γ = ∫(κ₀−1)dt = ∫a_C dt is a sum over scales, and it drives his instability. In the round model this can be made exact.

| question | answer | level |
|---|---|---|
| Does the sum grow? | γ ≥ (m₀−o(1))t at every first singular point of smooth data, and liminf γ/t ≤ 1 | [REV GA; RGA], [PROJ R1] |
| What does it amplify? | differences of θ at C by e^{γ}; the collar width grows like e^{b}, b = t−γ | [Chr], [Lim] |
| A change that vanishes to order n at C | relative size e^{γ−nb} | – |
| Rough changes, n < m₀/(1−m₀) | always amplified. This gives Proposition 1 and [GA] Theorem 3 | PROVED there |
| Smooth changes, all n | amplified if and only if max_{s≤t}b(s) = o(t) along a sequence (for the "only if" part: in the collar) | [PROJ R1] Theorem 2 |
| Data in int P_R | t ≤ (k+1)max b + C log t. So the sum is exactly not sufficient for exterior changes of order k | [Syn] Theorem C |

**So accumulation over scales does not trap by itself, but it is an instability mechanism, and the open case is the part that it does not reach.** For int P_R the growth must come from inside the cone.

### 4.2 Monotone quantities and a Poincaré–Bendixson restriction
- *Hawking mass, trapping criterion with the logarithm:* they give the compactness of 2.3. They give no sign for a mode, since K = 1/3 satisfies all of them with N = 0.
- *Functionals:* no strict one of finite order exists for all orbits (LYAPUNOV Theorems 1, 2; ledger 4.1). Not excluded: one on eternal smooth orbits.
- *"Functions of one variable, so limit sets are simple":* **REFUTED in this form.** For weak rough interiors the evolution is a full shift: each bounded history of the central field occurs (LYAPUNOV Theorem 3, UNIFORM 2.3). So a restriction must use smoothness at C. What smoothness gives is finite dimension, next.

### 4.3 The dichotomy
**Uniform data.** For rational c ∈ (0,1), M, n and an integer m with (m−3)c > 1 let B(c,m,M,n) be the set of f ∈ C_V∩𝒪 such that for all T ≥ n: D_c ≤ n; H_f(T) is bounded by M in C^m on an interval of relative length 1/M beyond the past cone, center included; and each interior ray at distance ≥ 1/M from C was in the collar |σ| ≤ 1/M at some time in the last n units. These are closed conditions, so B(c,m,M,n) is closed in C_V. Data with (K1) gap, (K2) regular center of all limits, (K3) rays of limits come from C, are in the union of these countably many sets ([GB] Proposition 1).

> **Theorem 5 [PROVED; inputs Theorem 2 (step 1), [GB] Proposition 1 and Lemma 4, the 1993 theorem].** *Let 𝒪 = int P_R ≠ ∅. Then (I) or (II) holds.*
> *(I) There are a nonempty open 𝒪′ ⊂ 𝒪, contained in C_V, and a compact set 𝒜 ⊂ C^{m−1} of states, invariant under the rescaled flow, such that the states H_g(T), g ∈ 𝒪′, tend to 𝒜 uniformly for T → ∞. 𝒜 has finite box dimension and finite topological entropy. It has a uniform blueshift gap, contains no flat state, and all its members have untrapped exteriors in the sense of Theorem 3.*
> *(II) For generic f ∈ 𝒪 at least one of (K1), (K2), (K3) fails.*

*Proof.*
1. If all B(c,m,M,n) are nowhere dense in C_V, their union is meagre, and (II) holds. Suppose that one of them, B, contains C_V∩𝒪₁, 𝒪₁ open.
2. *V is continuous near each g₀ ∈ C_V∩𝒪₁.* Let g be close to g₀ and g_j ∈ C_V, g_j → g, V(g_j) → V′ ≥ V(g). V(g) and V′ are both close to V(g₀). So if V(g) < V′, the label V(g) lies in the range T ≥ n for the vertex V′. There the states of g_j are bounded in C^m with the center. The bounds pass to g, so g is regular at the label V(g). Contradiction. So 𝒪′ ⊂ C_V for a small ball 𝒪′ around g₀, and all g ∈ 𝒪′ satisfy the bounds of B.
3. 𝒩 = {H_g(T) : g ∈ 𝒪′, T ≥ n} is forward invariant and precompact in C^{m−1}. 𝒜 = ∩_τ closure{H_g(T) : g ∈ 𝒪′, T ≥ τ} is compact, invariant, and attracts uniformly.
4. *No flat state.* Near a flat state the variation is small on an interval beyond the cone, and the 1993 theorem gives regularity at O.
5. *Dimension.* Let k = m−1. By [GB] Lemma 4 (b), for large τ and z, z′ ∈ 𝒜, ‖Φ_τz−Φ_τz′‖_{k−1} ≤ ⅛‖z−z′‖_{k−1}+C‖z−z′‖_{k−2}. (For pairs at a distance ≥ δ₀ interpolation with the C^m bound gives the same with a larger C.) The unit ball of C^{k−1} is covered by N₀ sets of diameter ≤ 1/(8C) in C^{k−2}. So a subset of 𝒜 of diameter r is mapped into N₀ sets of diameter ≤ r/4. Since Φ_τ𝒜 = 𝒜, the number of sets of diameter r/4 needed is ≤ N₀ times the number for r. So the box dimension is ≤ log N₀/log 4. Φ_τ is Lipschitz on 𝒜, so the entropy is finite.
6. *Exterior.* D_c is bounded uniformly, so Theorem 3 applies to sequences (g_j,T_j). ∎

**What is known about 𝒜 in case (I).**

| property | source |
|---|---|
| no splitting with a growing direction (other than the choice of the singular time) that dominates and is faster than the entropy of 𝒜 | [PROJ GB] Theorem 1 with 𝓚 = 𝒜, since 𝒪′ is not meagre |
| if 𝒜 is one periodic orbit, it is a smooth visible echoing solution with N = 0 | Theorem 4 |
| 𝒜 contains no self-similar state | 2.5 |
| on each window of a fixed length S the cone data deviate from each constant state by η > 0 (where a_C ∈ [ε,1−ε]) | [PROJ Dr] Theorem 5 |
| a_C returns to values ≥ a_\* | [REV EE; RE] |
| *control:* the hidden state K = 1/3 is an attractor of dimension 0 for an open set of smooth data | [REV GA Theorem 5; RGA] |

The control shows that each argument against (I) must use "untrapped". The sigma model shows that it must use the scalar field equation also.

### 4.4 What loss of compactness means
> **Theorem 6 [PROVED].** *Let f be smooth, (K1) and (K2) hold, and (K3) fail. Then there is an invariant probability measure on pairs (limit, ingoing ray inside C, r > 0) for which the mean of W(1−a) at the ray is ≤ 0. In the clock −log r of the ray the mean of a is ≥ 1.*

*Proof.* On rays σ′ = 1−W, W = exp∫_σ^0(1−a)dσ̃. The derivative of 1−W in σ is W(1−a). So the rate at which nearby rays separate is the mean of W(1−a). The clock of the ray is dt_own = W dt.
1. *Compact set of rays.* By (K2) and compactness there is L such that W > 1 for σ ≤ −L (near a regular center a → 0). So rays move outward backward in time there. By (K3) failing, some limit has a ray that for all earlier times is not in |σ| ≤ d. So it stays in [−L,−d]. Its backward limits form a nonempty compact invariant set 𝓡 of pairs with full orbits in [−L,−d].
2. Suppose that the mean is > 0 for each invariant measure on the set 𝓡_{L} of all pairs with full orbits in [−L,−d₁], d₁ small. By compactness, near 𝓡_L and near C (by (K1)) rays separate at a uniform exponential rate. So there is η₁ ≤ d₁ such that a pair of rays, one of them in 𝓡_L or equal to C, and the other between them, is finally at distance ≥ η₁.
3. Take a ray of 𝓡 over an orbit z, and a second ray strictly between it and C. Its forward limits, together with those of z and the first ray, give a limit orbit with two rays of 𝓡_L at distances ≥ η₁ from each other and from C. Repeat between the outer one and C. The distances ≥ η₁ survive limits. After more than L/η₁ steps this is impossible in [−L,0].
4. So some invariant measure has mean ≤ 0. Dividing by the mean of W > 0 gives ⟨1−a⟩ ≤ 0 in the clock of the ray. ∎

> **Corollary [PROVED, with [GB] Proposition 2].** *In case (II) generic f has one of these: (II.1) an ingoing ray of a limit, in the closed past set (C included), with mean blueshift rate ≥ 1 in its own clock, for some invariant measure; (II.2) a limit without regular center: concentration at radii o(r_C), at a limit time.*

- (II.1) and (II.2) are the round forms of (R2) and (R1) of [T4] 3.2 (frequency loss; compactness).
- **(II.1) does not contradict the universal bounds.** The static solutions of 3.1 have regular centers. Rescaled with core radius → 0, they converge on r > 0 to the state a ≡ 1, for which the mean is exactly 1 on every ray. On a past cone from a central point the mean of a over 5, 10, 20 units of log r outside the core is 0.96, 0.98, 0.99, with values up to 1.19 (`star.log`, NUMERICAL, two tolerances). So these states can occur as long plateaus. In the known list, the echoing solutions of high number have such plateaus (LADDER).
- For data in int P_R the plateaus cannot fill the whole time: max b ≥ t/(k+1)−C log t. So the orbit must leave them and return.

### 4.5 First failing lines
1. *(I), one orbit:* "N = 0 implies a trapped exterior." No relation between the interior spectrum and the exterior is known, and the count N depends only on the interior.
2. *(I), general:* "an attractor of smooth untrapped solutions has a dominated growing direction." Finite dimension does not give it. A solenoid has finite dimension, growth, and an open basin ([GB] 3.8).
3. *(II.1):* a perturbation that grows during one plateau of length S gains e^{cS} at most, but its cost in the data norm depends on t and not on S. If S is small against t, no contradiction follows. Theorem 2 does not help, since the perturbed orbit can return to the same limit set.
4. *(II.2):* no bound of the variation at the center at each time. [EE] Theorem 1 excludes a persistent core only if the solution is small at scales comparable to r_C.

---

## 5. The conditional theorem

> **(R1) [OPEN].** *There is no compact set 𝒜 as in (I): a finite-dimensional invariant set of smooth eternal solutions with regular center, uniform blueshift gap, no flat member, and untrapped exteriors, that attracts the rescaled interiors of an open set of smooth data uniformly.*
> **(R2) [OPEN].** *There is no nonempty open set of smooth data in P_R in which generic data have a limit with (II.1) or (II.2).*

> **Theorem 7 [CONDITIONAL on (R1), (R2)].** *The smooth spherically symmetric scalar field data with complete future null infinity form a residual set in Y. The same holds in every C^k, k ≥ 1, in W^{1,q}, 1 ≤ q < ∞, and in the closure of smooth functions in C^{0,β} (local topologies for f, with the norm of Y).*

*Proof.* If int P_R ≠ ∅ for some R, Theorem 5 and the Corollary of 4.4 contradict (R1) or (R2). So each P_R is closed and nowhere dense. By Theorem 1 the incomplete data are in ∪P_R. For the other classes use [Syn] Theorem B. ∎

- **Weakest form.** (R1) and (R2) are together equivalent to "int P_R = ∅ for each R" (if P_R has no interior, both are empty). So nothing superfluous is assumed for this route. For the conjecture itself one could permit open sets in P with complete null infinity; no such set is known or excluded.
- **Weakest form at one datum.** It is sufficient that each open set in P_R contains one f ∈ G for which some g_k → f in C_V leave one neighborhood of ω(f) after the time t₁. The later fate of g_k is not needed.
- *Compared with [GB] Theorem 3.* There the three alternatives concern the limit set of one datum. New: uniformity on an open set, so an attractor; its finite dimension; the description of (K3); a published input for null infinity; no use of the terminal-cone extension preprint in Theorems 1, 2, 5. It is still used through [Syn] Theorem C (records of b, the row (H1) in 3.2, positive density in 2.5).
- *Smallest useful next statement:* **no smooth echoing solution with untrapped exterior has N = 0.** It is necessary for smooth censorship if exteriors are stable up to the future cone ([EE] 7.4). It is one case of (R1).

---

## 6. What the round run teaches for vacuum

| step | round reason | vacuum |
|---|---|---|
| null infinity (Theorem 1) | monotone r and m, extension principle away from the center; all directions equal | **no analog.** M1′ stays assumed |
| universal compactness (2.3) | "no trapped sphere before O" and a regular center give 1−μ ≥ g_\* and a flux bound on *each* log interval, by the 1991 criterion | **no analog. This is the step that is missing.** In vacuum, "untrapped" gives no upper bound for the shear flux on an annulus. The known criteria need upper bounds in advance |
| limits are exact solutions ([ND]) | center and bounded mass ratio exclude null dust | open in vacuum; weak limits can contain a high-frequency gas (GAS_LIMIT) |
| category step (Theorem 2) | needs only weak compactness and continuity at fixed stage | **transfers.** (C_σ) can be split: a weak compactness statement for the category step, and smooth bounds near the limit set for the exit step |
| hidden limits (Theorem 3) | smooth collar at record times, r > 0 stability | MARGIN and GAS_LIMIT, given control of the exterior |
| exit (Theorem 4) | m = 0 | N > m; positions along Killing directions |
| dichotomy (Theorem 5) | gap and outflow give finite dimension | expected near compact sets with (H1), (H2), by CSIGMA_NEAR [not written] |
| loss of compactness (Theorem 6) | rays with rate ≥ 1, or concentration at the center | the same two items: (R2) and (R1) of [T4] 3.2 |
| instability | open | open. **It is open even here, with compactness almost complete, one free function, and no Killing directions** |

**Consequences for [T4].**
1. A proof of M4′ must not expect help from symmetry reduction. The simplest open case is one periodic solution in 1+1 dimensions.
2. State (C_σ) in two parts, by use. A weaker (C_w) for the category step was outlined in GAS_LIMIT; the round model is a case where this division is complete.
3. The Baire argument that passes from "bounds for each datum" to "one attractor on an open set" uses only closed conditions. It should hold for towers. It would replace "limit set of x" by "attractor of an open set" in M4′.

---

## 7. Where an error is most likely

| place | risk | check |
|---|---|---|
| Theorem 2, step 1, and Theorem 5, step 2 | V can jump up under perturbation; then X_{g_j}(t) refers to another vertex, and the sets are not closed | All sets are defined on C_V only. V(g_j) → V(g) is used there and nowhere else. In Theorem 5 the first version applied the bounds at labels before T = n, where they do not hold. The final version takes g near one point of C_V, so V(g) is in the range T ≥ n |
| Theorem 6, step 3 | the limit of a ray strictly between two rays could merge with one of them; a proof by the outermost ray fails, because the outermost ray is only upper semicontinuous | replaced by the counting argument: the distance ≥ η₁ is a closed condition, so it survives each limit. Test: the state a ≡ 1 has W ≡ 1, all rays fixed, mean 0. It violates the assumption of step 2, as it must |
| Lemma 2 and "static implies flat" | a regular static solution with time-dependent field exists, and an earlier file excludes it | exact identity (`star.py`: residual 0 for both cone equations at a = 1 and for the evolution equation); Lemma 2 uses the scaling, and this solution has none |

**Weak points besides these.** (1) Theorem 5 uses [GB] Proposition 1 and Lemma 4; these have no referee report that I found. (2) Positive density of good times rests on [Syn] Theorem C, so on Theorem 12 of the other body ([RGA] 5.4 gives a second derivation of the inequality) and the preprint 2612.33501. (3) The 1991 and 1993 theorems of Christodoulou are used as quoted in the 1999 paper and in 1402.2984. (4) Closedness of the ray condition in B(c,m,M,n) uses closed collars; I did not write the constants. (5) Dafermos's theorem for cone data (2.2).

## 8. Files read, and scope
**Read in full:** ESTABLISHED, TOP_DOWN_4, ONE_EXIT, REVIEW_ONE_EXIT, REVIEW_REVERSE, CORE, REVIEW_CORE, GROWTH_A, REVIEW_GROWTH_A, GROWTH_B, NAKED_MODE, INDEX_FORMULA, CENTRAL_K, STABLE_HIDDEN, RELAX, LOCAL_DENSITY, COMBINE, EXIT_ECHO, REVIEW_EXIT, SYNTHESIS, LIMITS, NOLIMIT, NODUST, DRIFT, LYAPUNOV, RATE_ONE. **In part:** REVIEW_TOWERS (long lines cut, last part missing), REVIEW_ENCLOSED (Sections 0 to 3), MARGIN, SS_EXTERIOR, PRIOR_WORK_5, PRIOR_WORK_6. "Read" does not mean that I checked each proof.
No existing file was changed. No git command was run. Script: `../.venv/bin/python star.py` inside `round_smooth/`, a few seconds.

**One line: does not close. Null infinity, weak compactness, the category step, and hidden limits are done in the round model; the remaining content is (R1), no finite-dimensional attractor of smooth visible solutions, and (R2), no generic loss of smooth compactness. The step without a vacuum analog is the universal flux bound that follows from "no trapped sphere".**

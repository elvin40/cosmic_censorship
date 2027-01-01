# Trapped surfaces are invisible, and complete null infinity hides curvature up to each finite time: two corrected forms of weak censorship (2027-01-01)

**Link to WCC/SCC:** these are the two corrected forms of WCC that survive the claimed counterexample of openai/math (commit a2bbc6fd79, family 390) in the standard smooth topology: (1) a trapped surface is never visible from future null infinity; (2) for generic data, if future null infinity is complete, then the curvature visible from it to the future of the data is bounded. There is no direct consequence for SCC.

**Result:** closes (1) for null infinities that reach back to spatial infinity; does not close (2). One author (AI), no second reader, so every "proved here" means claimed and unreviewed.
- **(1):** proved here without completeness, predictability, genericity, or global hyperbolicity of the completed spacetime (Theorem 2.3). It covers weakly trapped surfaces. Most of it was known: Chruściel–Galloway–Solis, Theorem 6.1, already assumes no completeness. The new part is that the causal hypothesis on the completion is automatic (Lemma 2.1).
- **(2), a part for all data:** if null infinity is complete, the curvature that is visible before any fixed finite Bondi time is bounded (Theorem 3.1). A singular end with compact trace is never seen at a finite Bondi time (Theorem 3.2). So (2) can fail only through signals that arrive at arbitrarily late time.
- **(2), the generic statement:** open. It is equivalent to a statement on an open dense set with local bounds (Theorem 3.4). The known violating phase b = C is exceptional of codimension one in the family of the papers.

**Implication:** (1) can be used as a theorem, also when null infinity ends at finite time. The open content of (2) is a curvature bound near future timelike infinity for generic data. The restriction "to the future of the data" in (2) is necessary.

**Verdict: good** for (1). **Neutral** for (2): the remaining statement is exact and smaller, but it has no proof method.

Marks: **[P]** proved here (claimed, not reviewed). **[C]** cited, statement opened and compared. **[S]** read in the external papers (statement, construction not verified). **[I]** inference.
[VI], [II] = external Papers VI and II, `build/main.tex`; theorem numbers computed from the source counters. [CS] = CORRECTED_WCC_STATEMENTS.md, [TC] = TRAPPED_COMPLETENESS.md, [M1] = M1_ATTACK.md, [W] = FULL_WCC_REDUCTION.md.

---

## 1. Definitions and statements

### 1.1 Data and development
- Σ is a complete 3-manifold with one asymptotically flat end, for example ℝ³. The data are smooth and solve the vacuum constraints.
- (M,g) is the maximal globally hyperbolic development. B_r ⊂ Σ is the closed coordinate ball (for large r).
- **Smooth AF class** [S: VI, Section 3.2]: h−(1+2m/r)δ ∈ H^j_{−3/2} and k ∈ H^{j−1}_{−5/2} for all high j.
- **X_R**: smooth vacuum data that equal a slice of some Kerr metric outside B_R, with the C^∞ topology.

### 1.2 Future null infinity in the external papers
[S: VI, Section 3.4 and Section 19.10.8; II, Section 2]
- M̄ = M ∪ 𝓘⁺ is Hausdorff with a C³ collar. The metric ḡ = Ω²g is C¹ and Lorentzian up to the boundary. Ω is C², positive on M, zero on 𝓘⁺. Its gradient on 𝓘⁺ is future null.
- Normalization □_ḡΩ = 0 on 𝓘⁺. Then the affine parameter along the gradient is Bondi time. Each generator ω has times in (−∞, u_last(ω)). The last cut is not part of 𝓘⁺.
- 𝓘⁺ *represents the end* if each compact subset of M fails to reach some point of 𝓘⁺ causally. 𝓘⁺ is *complete* if u_last = +∞ on every generator.
- Visible region: 𝒱 = I⁻(𝓘⁺) ∩ M. Black region: M∖𝒱.
- For the Wide class the papers use a weaker attachment, with ḡ only C^{0,1/2} ([S: VI, Theorem 10.1 (2)]).
- In Lean, `EndAtInfinity` has the field `closed`: the closed causal relation is a conclusion there, and it restricts the comparison class for b ≥ C. [S]

### 1.3 Future null infinity in Christodoulou 1999
[C: through earlier readings in this repository, TRAPPED_TO_SCRI.md 2.1 and REVIEW_WCC_REDUCTIONS.md; the paper was not reopened in this run] There is no boundary. B₀ ⊂ Σ has compact closure, and C₀⁺ = ∂J⁺(B₀) has complete generators. Null infinity is complete if for each A > 0 there is B ⊃ B₀ such that each generator of C⁻ = ∂D⁺(B) has affine length ≥ A, measured from C⁻ ∩ C₀⁺.
- This definition gives a completeness test. It does not define "visible". For (1) and (2) one needs a visible region, so I use 1.2. Section 2.6 states what holds without a boundary.

### 1.4 The anchoring condition used here
> **(A)** *For each r and each generator ω of 𝓘⁺ there is a point e_r(ω) such that each point of ω that is not later than e_r(ω) has an open neighborhood U in M̄ with U∩M ⊂ D⁺(Σ∖B_r).*

In words: each generator, followed to the past, goes to spatial infinity and not to some other end.
- **X_R.** (A) holds for each attachment whose generators extend back into the exact Kerr region. There D⁺(Σ∖B_r) contains all points with retarded time below some u(r). [P, clear]
- **The open sets of the papers.** (A) holds: each generator has Bondi time from −∞, and the strip near spatial infinity is controlled by the data near the end. [I, from II, Theorem 14.1 (3) and VI, Section 19.10.3 "The early end"]
- **General Smooth AF data.** One needs the stability of the far exterior for large r (Klainerman–Nicolò; not opened here). [I]
- No assumption is made on how long 𝓘⁺ lasts. It is part of the definition of null infinity of an end, and not a form of censorship.

### 1.5 The two statements
> **Statement 1 (T).** *Let 𝓘⁺ satisfy 1.2 and (A). No closed weakly future-trapped surface of M meets I⁻(𝓘⁺). If Ω is a compact spacelike solid with weakly outer trapped boundary, then J⁺(Ω) ∩ I⁻(𝓘⁺) = ∅.*

> **Statement 2 (DC).** *The set N of data with complete 𝓘⁺ and sup{|𝒦(p)| : p ∈ 𝒱 ∩ J⁺(Σ)} = ∞ is meagre. Here 𝒦 is the Kretschmann scalar.*

Statement 1 is a theorem for all data. Statement 2 is a conjecture for generic data.

### 1.6 The classical hypotheses, compared
| source | opened? | hypotheses | gap for our use |
|---|---|---|---|
| Hawking–Ellis, Proposition 9.2.1 | **the book was not accessible**; read through Claudel and Chruściel–Delay–Galloway–Howard | (M,g) is future asymptotically predictable from a partial Cauchy surface 𝒮, that is 𝓘⁺ ⊂ closure of D⁺(𝒮) in the completion; Ric(k,k) ≥ 0 for null k; the surface lies in D⁺(𝒮) | both papers say that the printed proof is wrong: it does not show that each generator of 𝓘⁺ leaves J⁺ of a compact set |
| Wald, Proposition 12.2.2 | **the book was not accessible**; read as restated in arXiv:2303.06788 | strongly asymptotically predictable; Ric(k,k) ≥ 0 for null k | the exact wording was not checked. Strong predictability asks for an open globally hyperbolic region that contains the closure of M∩J⁻(𝓘⁺) in the completion |
| Claudel, gr-qc/0005031, main theorem | yes | a stricter definition of weakly asymptotically simple; future asymptotic predictability; "asymptotically chronologically consistent"; null convergence | the model is an asymptotically simple spacetime, so 𝓘⁺ cannot end early |
| Chruściel–Galloway–Solis, arXiv:0808.3233, Theorem 6.1 | yes | regular completion; 𝓘⁺ connected and null; 𝒟∪𝓘⁺ globally hyperbolic with 𝒟 = I⁻(𝓘⁺); J⁺(K) does not contain all of 𝓘⁺ for compact K ⊂ 𝒟; null energy condition | **no completeness of 𝓘⁺ is assumed.** Weakly trapped surfaces are covered |
| Chruściel–Galloway, arXiv:1803.02339, Theorem 2.1 | yes | global hyperbolicity is replaced by: J⁺(K, M̄) is closed for each compact K ⊂ M; J⁺(A) does not contain all of 𝓘⁺ | the closedness is a hypothesis |

**Correction to the task description.** The classical theorem is usually stated with predictability. But the 2008 version does not use it in a form that the counterexample violates. In the counterexample 𝓘⁺ ends early, and M̄ still has compact causal diamonds and a closed causal relation ([S: VI, Proposition 19.26]).
- *Meaning of predictability here.* If 𝓘⁺ means only the part attached to M, each of its points is in the closure of D⁺(Σ). What fails is the completeness of 𝓘⁺, which is part of "asymptotically flat" in the older definitions. [I]

---

## 2. Statement 1

### 2.1 In the external examples it is true
| example | where the trapped surfaces are | source |
|---|---|---|
| VI, Theorem 10.1; 19.1 for b ≤ B and just above B | none exist | [S] |
| VI, 19.1, B < b ≤ C in general | existence not decided; if they exist, they are black | [S: VI, Lemma 19.27] |
| VI, 19.1, b > C | late spheres r = 1.8, inside the auxiliary horizon, black | [S: VI, Section 19.10.4] |
| VI, 21.8 | inserted in balls D ⊂ int R; R "remains strictly black" | [S: VI, Theorem 21.3 (2)] |

- Lemma 19.27 of [VI] is verbatim "Every trap lies in the black region." Its proof uses a smooth cut that touches the arrival set from below, positive expansion near infinity, and the index form. I read the proof and found no gap, given causal closedness and the regularity of 𝓘⁺.
- In 21.8 the last cut is finite in all directions. So the examples show that (T) and "a trapped surface implies complete 𝓘⁺" are independent: the first holds, and the second fails.
- `twoThresholds` in Lean states nothing on trapped surfaces. [S]

### 2.2 The closed causal relation is automatic
Conventions. J⁺ is taken in M̄. Extend ḡ as a C¹ metric and Ω as a C² function a little beyond 𝓘⁺. Near 𝓘⁺ a future causal curve, parametrized by a local time function, satisfies dΩ/dt ≤ C|Ω|, because ∇Ω is future null on {Ω = 0} and C¹. Consequences:
- (i) A causal curve that starts at Ω ≤ 0 stays there. So J⁺(𝓘⁺) ⊂ 𝓘⁺.
- (ii) A curve with Ω < 0 does not return to Ω = 0. So a causal curve of the extension from M to a point of 𝓘⁺ stays in M̄.
- (iii) A causal curve inside 𝓘⁺ runs along one generator.

> **Lemma 2.1 (closedness) [P].** *Let M be globally hyperbolic, and let (A) hold. Let K ⊂ M be compact, x_n ∈ K, q_n ∈ J⁺(x_n), and q_n → q ∈ M̄. Then a subsequence of x_n converges to some x with q ∈ J⁺(x). In particular J⁺(K) is closed in M̄.*

*Proof.*
1. *Early points are not reached.* For compact K and r large, no point of 𝓘⁺ up to e_r(ω) is in the closure of J⁺(K). To see this, take a compact neighborhood K′ of K. All past-inextendible causal curves from points of K′ above Σ meet Σ in a compact set; J⁺(K′)∩Σ is also compact. Choose B_r that contains both sets. If x ∈ J⁺(K′)∩D⁺(Σ∖B_r), a past causal curve from x through K′ or through J⁺(K′)∩Σ meets Σ only in B_r. This contradicts x ∈ D⁺(Σ∖B_r). Now let e be as in (A), with neighborhood U. If a point e′ ∈ U is in J⁺(K), then e′ ∈ I⁺(K′), which is open in M̄. So U∩M meets J⁺(K′), a contradiction. So U∩J⁺(K) = ∅.
2. If q ∈ M, use global hyperbolicity: by (i) the curves stay in M. Let q ∈ 𝓘⁺. Parametrize the curves backward from q_n by length of a complete Riemannian metric on M̄. Let μ be a limit curve from q (limit curve theorem for continuous metrics).
3. *The lengths stay bounded.* Then x_n converges to a point x of K on μ, and q ∈ J⁺(x).
4. *The lengths tend to infinity, and μ enters M* at a point z = μ(s). Then z_n = μ_n(s) → z, and z_n ∈ J⁺(x_n) inside M. By global hyperbolicity of M, x_n → x with z ∈ J⁺(x). So q ∈ J⁺(x).
5. *The lengths tend to infinity, and μ stays in 𝓘⁺.* By (iii) μ follows one generator. It is inextendible to the past, so it passes the early part of (A). Then μ_n(s) ∈ U for some s and large n. But μ_n(s) ∈ J⁺(K), against step 1. If q itself is not later than e_r, step 1 gives the contradiction at once. ∎

**(A) cannot be dropped.** Chruściel–Galloway give a three-dimensional flat example with null 𝓘⁺ in which M is future causally simple and the completion is not ([C: 1803.02339, example with label `Ex5II17.2`]). There each generator of 𝓘⁺ starts at a finite point, so (A) fails. So the needed causal condition is exactly control of the past ends of the generators. Nothing on their future ends is needed.

### 2.3 First arrivals
> **Lemma 2.2 [P].** *Let K ⊂ M be compact and ω a generator that meets I⁺(K). Then ω has a first point q in J⁺(K). Each causal curve from K to q is, up to parametrization, a null geodesic c of g in M that ends at q. No point of c in M lies in I⁺(K), and c is future complete in g.*

*Proof.* J⁺(K)∩ω is closed by Lemma 2.1, and early points are not in it. So q exists. Let c be a causal curve from K to q. By (iii), if it met 𝓘⁺ before q, it would meet ω earlier. So c ⊂ M∪{q}. If a point of c were in I⁺(K), or c were not a null geodesic, then q ∈ I⁺(K) by push-up (valid for C¹ metrics) and (ii). I⁺(K) is open, so an earlier point of ω would be reached.
*Completeness.* In the C¹ metric ḡ the conformal affine tangent satisfies a linear equation with bounded coefficients along c, which has finite coordinate length. So the ḡ-affine parameter s̄ has a finite end s̄₀. Ω is Lipschitz with Ω(q) = 0. So Ω ≤ C(s̄₀−s̄), and the g-affine length ∫Ω^{−2}ds̄ is infinite. ∎

No expansion of Bondi type is needed. The Lipschitz bound for Ω and bounded Christoffel symbols of ḡ are sufficient.

### 2.4 The theorem
> **Theorem 2.3 [P].** *Let (M,g) be smooth and globally hyperbolic with Ric(k,k) ≥ 0 for null k (true in vacuum). Let M̄ be as in 1.2 with (A). Then Statement 1 holds, for closed C³ immersed surfaces S and for solids Ω with C³ boundary. 𝓘⁺ may end at finite time in some or all directions.*

*Proof.* Put K = S or K = Ω. Suppose that J⁺(K) meets I⁻(𝓘⁺). Then I⁺(K) meets 𝓘⁺. The set of generators that meet I⁺(K) is open and nonempty, hence infinite.

*Step 1.* For each such ω take q = q(ω) and c from Lemma 2.2. Since no point of c is in I⁺(K), c starts normally to S, or on ∂Ω in the outward normal direction. It has no focal point. It is complete.

*Step 2, strict case.* If the expansions are ≤ −θ₀ < 0, Raychaudhuri's equation gives a focal point within affine length 2/θ₀. This is a contradiction, and the proof ends here.

*Step 3, weak case.* Let S₁ be the connected component of S (or ∂Ω) from which c starts, at y. Let 𝒩 be the null hypersurface of normal geodesics that start near y in the direction of c. It is regular near c(s) for small s > 0, and its expansion is ≤ 0. Let H = ∂I⁻(q)∩M.
- Each x ∈ H is in J⁻(q), by Lemma 2.1 for a sequence x_n → x in I⁻(q). The causal curve from x to q is a null geodesic in H that is complete in g, as in Lemma 2.2: it is achronal, and an arrival at an earlier point of ω would give a broken curve. So H is an achronal C⁰ future null hypersurface with future complete generators. By [C: Galloway, math/9909158, Lemma 4.2] its expansion is ≥ 0 in the support sense, with the local bounds that are required below.
- 𝒩 ⊂ J⁺(K) does not meet I⁻(q), since q ∉ I⁺(K). So 𝒩 lies on the future side of H and touches it at c(s).
- By the maximum principle [C: Galloway, math/9909158, Theorem 3.4] 𝒩 = H near c(s).

*Step 4.* So the points of S₁ near y are also in J⁻(q). The set S₁∩J⁻(q) (at an immersion: its preimage) is therefore open. By Lemma 2.1 it is closed. So it is all of S₁. **Each point of S₁ sends a null normal geodesic that ends at q.**

*Step 5.* Fix one point y_i on each of the finitely many components. There are at most two null normal geodesics from each y_i, and each has at most one endpoint on 𝓘⁺. By step 4 each of the infinitely many generators ω has its point q(ω) among these endpoints. Different generators have different points. This is a contradiction. ∎

**Consequences.**
- *A trapped surface gives a nonempty black region, for each anchored 𝓘⁺.* This removes the condition "let trapped surfaces be invisible" in [TC] Corollary 3.2, in the setting 1.2 and (A).
- *For X_R the theorem is unconditional.* It applies to the union of all anchored attachments with the regularity of 1.2. Near spatial infinity this set is nonempty and smooth, since the metric is Kerr there.
- It extends [W] Proposition 3.2 (strict, bounding surfaces, up to u₁ < u_last) to weakly trapped and nonbounding surfaces.

### 2.5 Comparison, and what is new

**Correction note (2027-01-01, from `NOVELTY_HORIZON.md`).** Statement 1 is known: Landsman, arXiv:2205.01680, Theorem 8, states it with a sketched proof, and for strictly trapped surfaces Chruściel–Delay–Galloway–Howard, gr-qc/0001003, Proposition 4.10 and Remark 4.5, give it without Lemma 2.1. The text below overstates what is added. The part of Statement 2 on singular ends follows from Galloway–Woolgar, gr-qc/9609007, Lemmas 4 and 5.
Theorem 2.3 follows from Chruściel–Galloway Theorem 2.1 and Lemma 2.1 when ḡ and 𝓘⁺ are smooth. What is added: (a) Lemma 2.1; (b) low regularity of ḡ, which [VI] needs, since its conformal metrics are C^{1,1/2}; (c) steps 4 and 5, which do not use a smooth cut of 𝓘⁺. I found no earlier statement of Lemma 2.1 for null 𝓘⁺ in two web searches and one arXiv query. This is weak coverage. **No novelty claim.**

### 2.6 What is not covered
1. *Wide data*, where ḡ is only C^{0,1/2}. The facts that the proof uses (finite conformal affine length, push-up at 𝓘⁺) are [S: II, Theorem 2.1 and Lemma 2.3]. So the theorem should extend. [I]
2. *No conformal boundary.* Use the incoming fronts C_{c_n} of [M1], generators γ_n, and a strictly trapped S. Suppose that J⁺(S) meets γ_n before affine length A after C₀⁺, for c_n → ∞. Then ∂J⁺(S) contains a null geodesic of affine length ≤ 2/θ₀ that is a limit of geodesics to these meeting points ([M1] Theorem 1, steps 2 and 3, and the referee report in [TC] 2). It has compact trace, or it reaches ρ = ∞ in finite affine length.
 - *Exact need:* exclude both. A bound on the energy of outgoing rays in the far region, as in (R3) of [W] 1.4, suffices. In an anchored conformal completion both are excluded by Lemma 2.1 and Lemma 2.2.
 - *Is it automatic for maximal developments?* Yes near spatial infinity. Later it is not known. At those times there may be no regular 𝓘⁺. Then "visible from 𝓘⁺" has no meaning there, and Theorem 2.3 remains true for the part of 𝓘⁺ that exists.
3. *Visible from a complete null ray inside M.* This is a different notion. I do not claim the theorem for it.

### 2.7 Search for a counterexample
| attempt | outcome |
|---|---|
| 𝓘⁺ ends at finite time in all directions (21.8) | (T) holds; the trapped balls are black |
| a limit of signals runs into a singular end, so that J⁺(S)∩𝓘⁺ is not closed | excluded by Lemma 2.1, step 4: below 𝓘⁺ the limit is at a point of M |
| a limit of signals runs along 𝓘⁺ to the past | excluded by (A) |
| all of 𝓘⁺ lies in I⁺(S), so no first arrival exists | needs generators without early part. This is Claudel's Figure 4. Excluded by (A). No example with null energy condition is known to me, and it would not be null infinity of the given end |
| expansion exactly zero (minimal spheres, horizon sections) | excluded by steps 3 to 5 |
| matter that violates the null energy condition | a true obstruction; not vacuum |
| an attachment that is an open part of an anchored one (early part removed) | (T) holds, since I⁻ becomes smaller |
| a horizon generator that reaches infinity in bounded affine time | the end is then not at a regular point of 𝓘⁺; see 2.6.2 |

**No counterexample found.**

---

## 3. Statement 2

### 3.1 The part that holds for all data
Extra hypothesis on curvature, needed only far out:
> **(B)** *𝒦 is bounded near each point of 𝓘⁺, and on D⁺(Σ∖B_r) for some r.*

For X_R with a C² conformal metric (B) is clear: 𝒦 = Ω⁴·(bounded) near 𝓘⁺, and the metric is Kerr on D⁺(Σ∖B_r).

> **Theorem 3.1 [P].** *Let (A) and (B) hold, and let C ⊂ 𝓘⁺ be compact. Then 𝒦 is bounded on J⁻(C)∩J⁺(Σ).*

*Proof.* Let p_n ∈ J⁺(Σ)∩J⁻(q_n), q_n ∈ C, q_n → q. Take limit curves μ backward from q as in Lemma 2.1.
- μ enters M at z before the curves end: then p_n lies in J⁻(z′)∩J⁺(Σ) for a point z′ ∈ I⁺(z). This set is compact.
- The lengths are bounded: p_n converges to a point of M or of 𝓘⁺.
- μ stays in 𝓘⁺: then the curves pass a neighborhood U of (A). A past curve from p_n extends a past curve from a point of D⁺(Σ∖B_r). So p_n ∈ D⁺(Σ∖B_{r′}) for r′ < r (to avoid endpoints on 𝓘⁺, replace p_n by a slightly earlier point first).

In each case 𝒦(p_n) is bounded, by continuity or by (B). ∎

> **Theorem 3.2 (arrival of singular light) [P].** *Let (A) hold. Let γ be a future inextendible causal curve in M whose past has compact trace on Σ. Then for each compact C ⊂ 𝓘⁺ the points γ(s) are finally outside J⁻(C). So on each generator ω that receives a signal from every γ(s), the first arrival times converge to u_last(ω).*

*Proof.* Otherwise γ(s_n) ∈ J⁻(q_n) with q_n → q ∈ 𝓘⁺ and s_n → the end. Use the three cases above.
- Compact set in M: impossible, since γ leaves every compact set.
- γ(s_n) in D⁺(Σ∖B_r) for large r: impossible, since each past of γ(s_n) meets Σ in the compact trace, which lies in B_r.
- γ(s_n) → q′ ∈ 𝓘⁺. Take a point e on the generator of q′ that is not later than q′ and not later than e_r, with its neighborhood U from (A). I⁻(q′) contains a point x ∈ U∩M, because e is in the closure of I⁻(q′). Then γ(s_n) ∈ I⁺(x) for large n, and J⁻(x) meets Σ∖B_r. So the trace is not in B_r, a contradiction.

The last claim: first arrivals increase with s and are finally later than each fixed time < u_last(ω). ∎

**Meaning.**
- *If 𝓘⁺ is complete, no observer on 𝓘⁺ sees a singular end with compact trace at a finite Bondi time.* This holds for all data, generic or not.
- The papers prove convergence of the first arrivals to the last cut for their emitters ([S: II, Theorem 2.8; VI, Proposition 19.28]). Theorem 3.2 shows that this is a general causal fact.

> **Corollary 3.3 (exact form of failure) [P].** *Let (A) and (B) hold, let the generators form a sphere, and let 𝓘⁺ be complete. If 𝒦 is unbounded on 𝒱∩J⁺(Σ), then for p_n ∈ 𝒱∩J⁺(Σ) with |𝒦(p_n)| → ∞ the first arrival times tend to +∞, uniformly over the sphere. If also the hypotheses of [TC] Theorem 3.4 hold for a sequence c → ∞, with F the black region, then the advanced time ρ(p_n) tends to ∞ too.*

*Proof.* The first part is Theorem 3.1 with C = {u = T}. A point whose first arrival on some generator is at u ≤ T lies in J⁻(C). The second part: by [TC] 3.4 (b) the set {ρ ≤ c}∖int F is compact. ∎

So if the event horizon is regular in the sense of [TC], a violation of (2) needs unbounded curvature that approaches future timelike infinity from outside the black hole.

### 3.2 The generic statement in exact form
Let X be a Baire space of data, for example X_R. Put
T(d) = inf_ω u_last(ω) ∈ (−∞,∞], and Q(d) = sup{|𝒦(p)| : p ∈ 𝒱∩J⁺(Σ)}.
Then N = {T = ∞, Q = ∞}. Hypothesis:
> **(L)** *T and Q are lower semicontinuous on X.*

For X_R this is Cauchy stability up to 𝓘⁺ for bounded Bondi time. The set that is used is compact in M̄ away from spatial infinity, by the cases of Theorem 3.1, and the metric is Kerr near spatial infinity. So it should follow from Friedrich's conformal equations. [I; not written out, source not opened] For data near their reference, [S: II, Theorem 14.1] claims stability up to a prescribed cut.

> **Theorem 3.4 [P, given (L)].** *N is a G_δ set. The following are equivalent.*
> - *(a) Statement 2: N is meagre.*
> - *(b) N is nowhere dense.*
> - *(c) On an open dense set of data, either 𝓘⁺ is incomplete or Q < ∞.*
> - *(d) There is an open dense set in which each datum has a neighborhood and a number n with T ≤ n on the whole neighborhood, or Q ≤ n on the whole neighborhood.*
>
> *If Statement 2 is false, there is a nonempty open set of data in which a residual subset has complete 𝓘⁺ and unbounded visible curvature.*

*Proof.* N = ∩_n{T > n} ∩ ∩_n{Q > n}, and these sets are open by (L). A G_δ set that is dense in an open set 𝒪 is residual in 𝒪, hence not meagre. So (a) ⇒ (b), and the last claim follows. (b) ⇒ (c): take the complement of the closure of N. (c) ⇒ (d): on that open set the closed sets {T ≤ n} and {Q ≤ n} cover everything. By Baire the union of their interiors is dense. (d) ⇒ (a): N lies in a closed nowhere dense set. ∎

- A dense set of good data is **not** sufficient here, since N is a G_δ set. This differs from [W] Theorem A, where completeness itself is the G_δ condition.
- To refute Statement 2 one needs an open region in which completeness and visible blowup are both generic. An isolated threshold never refutes it.

### 3.3 The threshold b = C is exceptional
| fact | status |
|---|---|
| At b = C: 𝓘⁺ complete, all emitter events visible in all directions, 𝒦 unbounded, arrivals → ∞ | [S: VI, Theorem 19.1; Lean `twoThresholds`] |
| In the news chart (b,y,s) the phase is the graph b = C(y,s), with C continuous and C¹ in y | [S: VI, Theorem 19.1] |
| So it is a closed, nowhere dense hypersurface of codimension one in the chart | [I] |
| The gap δ has a simple zero: δ′(b) < 0 at δ(C) = 0 | [S: VI, Proposition 19.23] |
| For Cauchy data near the supplied data the phase is the zero set of a continuous real test, with the adjacent phases on the two sides | [S: VI, Corollary 19.2] |
| Nowhere dense also among Cauchy data | [I]: nearby data have nearby families with δ′ < 0, by the family version in [S: VI, Lemma 19.3]. I did not check that each nearby datum admits such a family |
| From Lean only: each line n+b·v meets the phase in one point. So on the lines covered by the theorem it has measure zero | [I, from the formal statement] |

**Conclusion.** The threshold is not generic in their family. Statement 2 holds near their data in the news chart, in all five phases: 𝓘⁺ is incomplete for b < C, and the visible curvature is bounded for b > C. The bound is not uniform: for b = C+e^{−d} the visible log|𝒦| grows like r_\*·d ([S: VI, Theorem B]). This agrees with Theorem 3.4 (d): Q is not locally bounded at a point of N.

### 3.4 "To the future of the data" is necessary
Reverse time in the collapse from incoming radiation of [VI], Section 11. The original development has a complete past, and its past null infinity has all advanced times. After reversal 𝓘⁺ is complete, and the singular emitters lie in the past. In the original retarded solution "every past-inextendible causal curve ends on the marked boundary" ([S: VI, proof of Theorem 11.2]). So the reversed emitter events are visible, with unbounded 𝒦. This occurs for an open set of news. [I, from S: VI, Theorems 11.2 and 11.3]
So "complete 𝓘⁺ implies bounded 𝒦 on all of 𝒱" is false on an open set, if the papers are right. Only the part in J⁺(Σ) can be bounded.

### 3.5 Search for a counterexample to Statement 2
| attempt | outcome |
|---|---|
| visible singular end with arrivals → ∞, stable under perturbation | in the papers it is one real equation (contact of the edge with the horizon). No mechanism found that satisfies it on an open set |
| infinitely many small black holes at distances → ∞ in the data. Curvature near a horizon is of order m_n^{−4}, and it is visible | impossible in X_R (Kerr outside a ball). In the Smooth AF class a pulse at radius R with mass and width m_n needs derivatives of order R^{−1}m_n^{1−j}, against the decay R^{−1−j}. This excludes m_n → 0 in this simple form. [I, scaling only]. **In data classes that control few derivatives this is a real danger** |
| infinitely many small collapses at late times in one development | not excluded for generic data. It is the main open scenario |
| instability of an extremal horizon | extremal final states are expected to be exceptional. Not proved without symmetry. Whether 𝒦 itself is unbounded there was not checked |
| curvature at the Cauchy horizon inside a black hole | not visible |

**No open counterexample found.**

### 3.6 The strongest defensible form
> *For all data: if 𝓘⁺ is complete, the curvature visible before any finite Bondi time, to the future of the data, is bounded (Theorem 3.1). For generic data: the bound is uniform in Bondi time (open).*

- **Known cases.** Near Minkowski data, and near Kerr as far as the cited stability theorems go (list with limits in [M1] Section 3; not reopened here). For b > C: [S: VI, Theorem 19.1 and Corollary 19.36].
- **Conditional [P, one line].** If outside int F the set 𝒱∩J⁺(Σ) is a relatively compact set together with a region where 𝒦 is bounded, then Q < ∞. Convergence to finitely many separating subextremal Kerr black holes, uniformly up to their horizons, gives this. This is a form of the final state conjecture, and it is open.
- So Statement 2 follows from "generic data with complete 𝓘⁺ settle, uniformly up to the horizon". It is weaker than that conjecture, because it asks only for a bound.

---

## 4. Referee report on TRAPPED_COMPLETENESS, Theorems 3.1 and 3.4

### 4.1 Theorem 3.1: the proof holds; the words need one correction
| step | attack | outcome |
|---|---|---|
| 1 | can y tend to 0 along a curve of T_ε in finite time? | no. u increases at rate ≥ c, it is bounded below at the entry and above by U. So the parameter time and the change of log y are bounded, uniformly on compact sets of starting points |
| 2, open | needs later points of τ_x | the curve is inextendible, and I⁺(F) ⊂ F is open. Holds |
| 2, closed | the first point p_n could lie on Σ | then p_n ∈ F∩Σ. Since F ⊂ J⁺(Σ), such points are in ∂F = H. So H contains F∩Σ, and (H1) must be read with this part. Holds |
| 2, closed | the limit curve could meet Σ elsewhere | the curve crosses Σ transversally and once. Continuity of the flow gives x. Holds |
| 3 | the limit field N is null, so flow lines could behave differently | the parameter intervals are bounded, as in step 1. Inextendible null curves also cross the spacelike Σ transversally. Continuous dependence gives p on the N-curve of x. Holds |
| 4 | H∩{y = a} may be irregular | the projection Π does not increase two-dimensional measure by more than the factor a²/c₀. No regularity is used. Holds |

**Judgment: Theorem 3.1 holds as stated** ("u is not bounded above on {y < y₀}"). Restricting to {y < y₁} gives the same for every small y₁.

**Correction of the interpretation.** The theorem concerns u on the far region of M, not the times on 𝓘⁺.
- To conclude "the last cut is not bounded", one needs in addition: *if u_last ≤ U on all generators, then u ≤ U′ on {y < y₁} for some y₁ > 0.* This holds in the setting of the papers, where the far region ends at the cut ([S: VI, Section 10.5]). In general it is a separate hypothesis.
- The conclusion permits that u_last is finite in each direction but unbounded over the sphere. It does not say that one generator is complete. The text of [TC] says "bounded retarded time in all directions", which is correct. It must not be shortened to "null infinity is complete".

### 4.2 Theorem 3.4, step 4: holds
Step 4 claims that the set G of generators that reach F while on C_c is open.
1. Let q′ be the last point of the first segment of γ_z in H∩{ρ = c} after the entrance. It exists: the set is compact, and γ_z is inextendible.
2. q′ ∈ C_c, because ρ(q′) = c means q′ ∉ I⁺(Σ∖B_c), and q′ ∈ J⁺(∂B_c).
3. By hypothesis q′ is neither focal nor a crossing point. A last point of a generator on C_c is one of these two, since ∂B_c is compact. So γ_z stays on C_c for a short time after q′.
4. There ρ = c, and the points are in F. For arbitrarily small times they are not in H∩{ρ = c}. So they are in int F.
5. Take such a point γ_z(s), before the last point of γ_z on C_c. The time at which generators leave C_c is lower semicontinuous. So for z″ near z, γ_{z″}(s) is still on C_c, and it is in int F. So z″ ∈ G. ∎

**This version does not use the sentence on topological hypersurfaces in [TC].** That sentence can be deleted. I also checked steps 1, 2, 3, and 5, and found no gap. Step 6 I read once; it uses that H is a hypersurface without edge, which holds since F is a future set of M.

**Limits.**
- The hypothesis "no focal or crossing point of C_c on H" is strong. For two black holes crossing points can lie on H ([TC] 4.2).
- At b = C condition (H1) fails, and 𝓘⁺ is complete. So (H1) is not necessary, as [TC] says.

### 4.3 Consistency, and the repair of [CS] 6.4
- [TC] Proposition 2.1 is right: in Schwarzschild a late infalling geodesic reaches r = 0 outside J⁺(Ω) for each compact Ω. So the hypothesis of EX in [CS] 6.4 is not satisfied in the basic example. **EX must be stated with the whole black region F:**
> **EX′ [open].** *Let F ≠ ∅ be the black region. Suppose that each future inextendible causal curve with compact trace enters F. Then 𝓘⁺ is complete.*
- EX′ is related to [TC] Theorems 3.1 and 3.4, which use (H1) on the horizon in place of curves. By Proposition 3.3 there, a failure of (H1) gives a curve λ with I⁻(λ) ⊂ 𝒱. λ could still lie in ∂F, so EX′ does not give (H1) at once.
- EX as written in [CS] is not refuted. It is empty in the cases of interest.
- (T) and [TC] fit together: (T) gives F ≠ ∅ from a trapped surface, with no condition on the last time. Completeness needs the separate horizon conditions.
- Theorem 3.2 above and [TC] 3.3 agree at b = C: the end touches the horizon at finite advanced time, and its light arrives at infinite Bondi time.

---

## 5. Status table and next steps

| item | status |
|---|---|
| (T), strict and weak, 𝓘⁺ as in 1.2 with (A) | **proved here** (claimed); inputs: Raychaudhuri, limit curves, Galloway Lemma 4.2 and Theorem 3.4 |
| (T) for X_R | proved here, no further condition |
| (T) for Smooth AF data | conditional on the stability of the far exterior, for (A) |
| (T) for Wide data | conditional on II, Theorem 2.1 and Lemma 2.3 |
| (T) without conformal boundary | conditional on an energy bound for outgoing rays (2.6) |
| (2) up to each finite Bondi time, all data with (A), (B) | **proved here** (claimed) |
| (2) reduced to an open dense statement | proved here, conditional on (L) |
| (2) near the data of [VI] | claimed in the papers; nowhere density for Cauchy data is an inference |
| (2) for generic data | **open**; follows from a uniform final state statement |
| (2) without "to the future of the data" | false on an open set of news, if the papers hold [I] |

**Next step for (1).** A review of Lemma 2.1 (steps 1 and 5) and Theorem 2.3 (steps 3 to 5). Then a Lean proof of the abstract form of Lemma 2.1, which uses only limit curves and global hyperbolicity.

**Next step for (2).** Prove (L) for X_R: write the region J⁻({u = T})∩J⁺(Σ) as a compact domain for the conformal field equations plus an exact Kerr piece. Then study the one open scenario: infinitely many late concentrations outside the horizon. The first test is a bound for generic data with one horizon that satisfies (H1).

## 6. Weak points and search record
1. *Lemma 2.1* uses limit curves in a manifold with boundary and a C¹ metric. I used the standard theorems for continuous and Lipschitz metrics from memory. No source was opened.
2. *Theorem 2.3, step 3,* uses Galloway's results in M, where the metric is smooth. S must be C³, so that 𝒩 is C². For C² surfaces, as in [VI], the weak case needs an approximation or the index form of [VI] Lemma 19.27. The strict case needs only C².
3. *Hypothesis (L)* is the weakest input of Section 3.2.
4. *Books.* Hawking–Ellis and Wald were not accessible. Their hypotheses are quoted through papers that discuss them.
5. *Section 3.4* is an inference from statements, not a construction.
6. I did not verify the construction in the external papers. I read [VI]: 1.1, 1.3, 3.2 to 3.4, Theorem 10.1, 19.1, 19.2, parts of 19.2 and 19.9, 19.10, 19.13, 21.1, 21.2, part of 21.3, and 21.4; [II]: part of 1, Section 2 in part, and the statements 14.1 and 15.1; Lean: `BlackHoleFormation.lean` from line 1060 to the end.

**Search (2027-01-01).** Web, four queries: the two book propositions; invisibility without predictability; complete null infinity and bounded visible curvature. arXiv, one abstract query ("trapped surfaces" and "null infinity"). Relevant results: gr-qc/0005031, gr-qc/0001003, 0808.3233, 1803.02339, 1206.0045 (abstract only). No statement like Statement 2 or Theorem 3.2 was found. Coverage is weak.

**Files.** This report is the only file written. Downloaded files were deleted.

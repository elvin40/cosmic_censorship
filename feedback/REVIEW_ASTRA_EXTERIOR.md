# Referee report: complete null infinity at every end for non-symmetric vacuum data

30 December 2026. Source: `REPORT_6.md` sections 1.0 and 4.0; `ROUND6_EXTERIOR.md` (62), `ROUND6_LENS.md` (64), `ROUND6_TOPOLOGY.md` (65), `ROUND6_NUM.md`. The source folder was only read.

# 1. Verdict

1. **I found no failing line.** The theorem holds as a conditional statement. It depends on the Klainerman–Szeftel (KS) theorem as a black box, and on standard gluing. Three statements need small repairs (section 8).
2. **The mathematical novelty is small.** The evolution part is KS for data that are close to Schwarzschild from slightly inside the bridge out to infinity. Finite speed of propagation then makes the rest of the data irrelevant. The report does not say this clearly.
3. **The report missed the closest theorem.** Hintz, *Nonlinear stability of subextremal Kerr black holes*, arXiv:2606.28253 (June 2026), Theorem 1.1, is stated for exactly the class in question: spacelike data with an inner edge inside the black hole, exactly Kerr outside a compact set, small in a finite Sobolev norm. With it, the exterior part of 62.2 becomes one paragraph and needs no initial data layer.
4. **The positive scalar curvature restriction is not needed.** It comes from the choice of time-symmetric data. Section 6.3 gives a short argument, from a 2004 gluing theorem, that removes it for many cases.
5. **This is not progress on weak cosmic censorship in the usual sense.** It exhibits an open set, inside a restricted class, of data that already contain a black hole close to Schwarzschild. Nothing about the uncontrolled part of the data is learned (section 7).

Implication: the result can be used as a correct corollary with attribution. It should not be headlined as a censorship theorem.

# 2. Point (a): does the KS Main Theorem accept this initial data layer?

## 2.1 The statements, verbatim (arXiv:2104.11857)

Notation: the text extraction drops the epsilon symbols; I restore them.

> **Definition 3.4.2.** We say that an initial data layer L0 = L0(a0, m0), defined as in section 3.1, is admissible if it lies in the future of an asymptotically flat initial data set, supported on a spacelike hypersurface Σ0, of ADM mass m0 and angular momentum a0. For a representation see the lower part of the Figure 3.3. In addition, we say that L0 is (ε0, k)-admissible if it verifies the bounds Ik ≤ ε0², with Ik defined as in section 3.3.6.

> **Definition 3.4.4.** We say that a spacetime is a future development of an admissible initial data layer L0 if it is in fact a future development of the initial data set supported on Σ0.

> **Definition 3.4.5** (first items). We say that an asymptotically flat Einstein vacuum spacetime M, as in Figure 3.3, is admissible future null complete, if it verifies the following properties. It is a future development of an admissible initial data layer set L0(a0, m0), in the sense of Definition 3.4.4. The future null infinity I+ of M is complete. The other future boundary of M is given by the spacelike hypersurface A and belongs to the complement of J−(I+). [...]

> **Main Theorem (version 2).** Let L = L(a0, m0) be an (ε0, klarge + 10)-admissible initial data layer as in Definition 3.4.2, with |a0|/m0 sufficiently small, klarge sufficiently large, and ε0 > 0 sufficiently small. In particular, we assume I_{klarge+10} ≤ ε0² (3.4.7). Then L = L(a0, m0) possesses an admissible future complete development M∞ as in Definition 3.4.5.

The norm (section 3.3.6) is a supremum norm of derivatives. It is I_k = (ext)I_k + (int)I_k + I′_k, with

- (ext)I_0 = sup over (ext)L0 of { r²|Γg| + r|Γb| + r^{7/2+δB}(|A| + |B|) };
- (int)I_0 = sup over (int)L0 of { |Γg| + |Γb| }, without weights;
- I′_0 = sup over the overlap of { |f| + |f̲| + |log(λ0^{-1}λ)| }, λ0 = 1 − 2m0/r at a0 = 0.

Completeness (KS section 3.8.1): the leaves of the u-foliation exist for all u ≥ 1, and u is an affine parameter of I+ in the normalization ξ̲, ω̲ → 0. So completeness is affine completeness toward the future.

## 2.2 Comparison with the construction

| Requirement in KS | Construction in 62.2 | Finding |
|---|---|---|
| Layer 0 ≤ u ≤ 3, (ext) part unbounded, inner edge r = r0 − 1 | Outgoing geodesics from r = r0, launch times 10 ≤ t ≤ 13, prolonged to r0 − 1 | Holds as written |
| (int) part from r0 + 1 to A0 = {r = 2m0(1 − 2δH)} at a0 = 0, A0 spacelike | r = 4(1 − 2δH), mass 2 | Holds as written |
| Matching at r = r0 (KS 3.1.4): e4′ = λ0 e4, e3′ = λ0^{-1} e3, λ0 = 1 − 2m0/r0 | Boost 1 − 4/r | Holds; checked directly |
| e3(u) = 2, e4(u̲) = 2 in the reference | u = t − r* + const, u̲ = t + r* + const | Holds; checked directly |
| Weighted smallness of the (ext) part | The (ext) part is exactly Schwarzschild, of mass equal to the ADM mass after scaling, so (ext)I_k = 0 | Holds as written |
| Smallness of the (int) part | Compact set, unweighted norm, finite number of derivatives | Holds: C^k closeness on a compact set controls this norm exactly |
| Ik ≤ ε0², not only ≤ ε0 | Closeness is chosen after ε0 | Holds |
| ADM mass m0, angular momentum a0 = 0 | Exact end, rescaled to mass 2 | Holds |

The concern about "closeness in their norms rather than compact-open topology" is therefore answered. The weights matter only as r → ∞, and there the deviation is zero. The order of constants is correct: r0, δH, klarge are fixed first, then ε0, then the size of the collar perturbation.

I checked the numerical margins (mass 2, r*(R = 40) = 51.03). The exterior layer lies in the domain of dependence of the exact end only if t − r* < −51.03 there.

| r0 | largest value of (t − r*) + 51.03 on the layer, with the overlap | Contained? |
|---|---|---|
| 50 | +6.4 | no |
| 55 | +1.0 | no |
| 60 | −4.4 | yes |
| 100 | −46.6 | yes |

So "r0 sufficiently large" means r0 at least about 60, that is about 30 m0. KS require r0 ≫ m0 fixed and sufficiently large, so this is allowed. The text should say that r0 may be enlarged in KS. **Holds after this stated repair.**

## 2.3 Is an initial surface with an inner edge allowed?

KS do not define "initial data set supported on Σ0" beyond Definition 3.4.2. They do not require Σ0 to be complete. Figure 3.3 draws Σ0 as a surface that continues left of the horizon and ends there. The text says that the development is constructed "starting from the initial layer L0" (Remark 1.2.2). So E = {R > 0.65} is consistent with their definitions. The report labels this as an interpretation, which is fair.

Two independent confirmations are available and are not cited:

- Fang–Szeftel–Touati, arXiv:2405.02071 (Szeftel is an author of KS): "initial data suitable for the Kerr stability conjecture, that is, solutions to the constraint equations on a spacelike hypersurface **with boundary entering the black hole horizon**". Their surface is {τ = 0} × [r+(1 − δ*), ∞). They state that the regions between Σ and the layer (their regions I and II) are local existence and the external stability theorems [CN10, She24].
- An–He, arXiv:2505.11399, Theorem 7.5, Step 1, apply KS to spacelike data in this same way, with non-exact tails.

Status of (a): **holds as written**, up to the size of r0. KS itself is a very long external proof; I did not check it.

# 3. Point (b): from the exterior development to the maximal development

1. **Identification of D(E) with the maximal development of E (62.1).** Holds. This is standard. The argument (shadow J^-(p) ∩ Σ in E is an open condition; Hausdorff gluing; maximality) is correct in outline; I followed it and found no gap.
2. **M∞ lies in the development of E.** Holds. The past boundary of M∞ lies in the layer. The other boundaries A and the limit Σ* are future spacelike boundaries, so a past-directed causal curve leaves M∞ only through the layer. The layer lies in D+(E).
3. **Can the core influence the exterior region?** No, with a large margin. In Kruskal coordinates with UV = (1 − r/4)e^{r/4}, the bridge t = 0 is U = −V, and R = 0.65 has U = 0.3664 (r = 4.1885). On the ingoing layer V ≥ exp((10 + r*(r0))/8), so positive U is at most e/V, about 1.2·10^{-4} at r0 = 60. U and V do not decrease along future causal curves. So the past of the layer meets the bridge only where U ≤ 1.2·10^{-4}, that is, essentially at R ≥ 1. The backward region stays away from the singularity, since UV there is at most the value at the layer point, about 2δH e. **Holds as written.**
4. **Consequence that the report should state.** Take a future causal curve from a point p of Σ that reaches I+ at end i. Backward, it leaves M∞ through the layer, so it stays in D+(E_i), so p is in E_i. Hence **no point of the uncontrolled core is in the past of null infinity at any end**. The core is inside the black hole from the initial time. This is why no control is needed, and it is also why the theorem says nothing about the core.
5. **Several ends.** Holds. The sets E_i are disjoint, so the sets D+(E_i) are disjoint, and each end is a separate application.
6. **Early part of null infinity.** It is exactly Schwarzschild, and the exact region overlaps the layer. So each I+ is also complete to the past in the usual sense. Holds.
7. **No additional null infinity.** The Cauchy surface is a compact set plus the listed ends. "Null infinity" means the one attached to these ends. This is a definition and should be stated.

# 4. Point (c): meaning of "relatively open"

1. **Topology.** Smooth (or C^k, k finite and large) convergence on compact sets, inside the set of vacuum data that are exactly time-symmetric Schwarzschild, centered, for R ≥ 32 in fixed charts, with free mass. On this set compact convergence is uniform convergence, because the ends are determined by the masses. Openness then follows from 62.2. **Holds as written.** Completeness of the nearby metrics also holds.
2. **The class is infinite-dimensional and contains data with K ≠ 0.** The report claims this but does not prove that such data exist. **Holds after a stated repair:** on the annulus 6 < R < 12 of 65.3, or in the core of 62.3, there are no local Killing initial data (section 5.5). The Corvino–Schoen and Chruściel–Delay deformation theorems then give infinitely many compactly supported vacuum perturbations with K ≠ 0. The report should cite this.
3. **How restrictive are exact tails?** Very restrictive in the full space of asymptotically flat data. The condition fixes the end completely up to its mass: linear momentum, angular momentum, and center of mass vanish, and all radiation content near spatial infinity vanishes. The set is closed with empty interior in every weighted space of asymptotically flat vacuum data. It is therefore not an open set of asymptotically flat data in the sense used for the censorship conjecture.
4. **Comparison.** Corvino–Schoen density concerns ends that are exactly Kerr with general mass, momentum, angular momentum, and center. Exactly Schwarzschild, centered ends are not dense, since the conserved quantities would have to vanish.
5. **The restriction is unnecessary.** KS Remark 3.4.3 states that known external results "identify large classes of initial data sets on Σ0 which generate (ε0, k)-admissible initial data layers". An–He Theorem 7.5 uses tails |(r∂)^{≤N}(g − g_{a,m})| ≤ ε(1 + r)^{-5/2-δ}, |(r∂)^{≤N-1}(k − k_{a,m})| ≤ ε(1 + r)^{-7/2-δ}, with Caciotta–Nicolò and Shen (arXiv:2303.12758) for the external region. Hintz Theorem 13.1 allows O(r^{-1-ε}) partially polyhomogeneous perturbations of Kerr. Replacing the exact end by either class gives a weighted open set with slowly rotating Kerr reference ends and the same proof. The report leaves this open and lists it as future work with a 35% estimate; it is available from the literature.

# 5. Point (d): the three constructions

## 5.1 Poles on the three-sphere (62.3)
- Conformal factor formula, inversion, factor (S/2)²: **holds**; recomputed.
- S/N → ∞, max|b_j| = cot(π/N)/S → 0: **holds**. The rate is about 1/(2 log N). My value for N = 32 is 0.13878, equal to the saved table.
- Disjoint charts R > 1/2: **holds** for large N (2 arctan(2/S) < π/N).
- Exact far ends by Anderson–Corvino–Pasqualotto Theorem 1.1: **holds**. Its hypothesis is C^{N0+3} closeness to a centered Schwarzschild metric on 1 < |x| < 2, and its output is an exact centered Schwarzschild metric on 1 < |x| < 9/8. The obstruction space is one-dimensional (mass only) for m > 0, so no center or momentum adjustment appears. The rescaling gives mass 64 as stated.
- Smoothness of the glued metric: the theorem states C^{N0}; their Proposition 2.1 gives a smooth correction tensor that extends smoothly by zero. **Holds** with the citation given in 62.1.
- The change of label Z′ = c²Z with cutoff: **holds**.

## 5.2 Lens spaces (64)
- Free action, one orbit of punctures, equivariant gluing, descent: **holds**.
- No Killing field for q ≢ ±1 mod N: the five characters 1, ζ^{±j}, ζ^{±qj} are distinct, so the orbit is in no affine hyperplane. **Holds.**
- The group order must be large, with no explicit bound. Stated correctly.

## 5.3 First zero of the conformal Laplacian (65.1–65.2)
- Flat balls with coercivity preserved: **holds** (the scalar curvature is bounded on balls of radius 2d, and their L² contribution tends to zero).
- Metric with negative first eigenvalue: scalar curvature −2(a′)² and unit volume density recomputed. **Holds.**
- First zero reached from the positive side; positive simple kernel: **holds**.
- Green function with weights a_i = 1/ψ(P_i): the constant 32π and the formula ∫fψ = 32π Σ a_iψ(P_i) > 0 are correct. Divergence of w_j and convergence of w_j/‖w_j‖ to ψ: **holds**, smoothly near the poles, because the functions are harmonic on fixed flat balls.
- **Simultaneous normalization:** with x_i = a_i²Y/b_j the metric is (|Y|^{-1} + a_i w_j/b_j)^4 dY² and a_iψ(P_i) = 1. So one global scale gives mass 2 at every end. I recomputed this. **Holds.** This is the most careful part of the construction.
- One puncture on S³ gives R³. **Holds.**

The idea of approaching the zero of the conformal Laplacian to produce trapped surfaces is known (Beig–Ó Murchadha 1991). The report disclaims priority.

## 5.4 Inserted annulus (65.3)
Radii are consistent: core end exact from 2.2; inserted metric exact inside 3α, α in (0.99, 1.01); join at 2.5; far tail exact from about 26.7 < 32. **Holds.** Collar closeness on 0.6 ≤ R ≤ 50 is achieved, since each of the finitely many operations is small in a prescribed C^k norm after sufficient input closeness.

## 5.5 No symmetry
- No spatial Killing field: the conformal Killing argument with four affinely independent poles is correct at each step (σ constant, then zero, then X = 0 at every pole). **Holds.**
- The Ricci eigenvalues −4/(R³u⁶), 2/(R³u⁶) and the splitting Σ 3w_j b_j²(36 + b_j²)^{-5/2} were recomputed. **Hold.**
- **Gap in the phrase "without symmetry".** The report proves absence of Killing fields of the slice, not of the spacetime. The spacetime statement needs the absence of static potentials also. It is true, with a short proof. For K = 0 the Killing initial data equations decouple into a static potential N and a Killing field X. On a conformally flat region the Cotton tensor vanishes, and for a static vacuum metric this forces two equal Ricci eigenvalues where dN ≠ 0. The region has simple eigenvalues, so N = 0. **Holds after this repair.**
- The openness statement does not say that nearby data have no symmetry. It should say that examples exist without symmetry. (Generic nearby data have none.)

## 5.6 Numerics
The tabulated values are formula checks only. They do not show that any N in the table satisfies the KS smallness condition. The report says so.

# 6. Point (e) and point (f)

## 6.1 Trapped surface and incompleteness
- Trapped spheres in the layer at r = 4(1 − δH): both expansions are strictly negative. **Holds.**
- Outer trapped sphere R = 3/4 on the slice: d/dR[R(1 + 1/R)²] = 1 − 1/R² < 0, K = 0. **Holds.**
- Incompleteness: the cited statement (Theorem 3 of arXiv:1907.00295, attributed there to Chruściel–Galloway) needs a non-compact Cauchy surface, the null energy condition, and a connected separating outer trapped surface with non-compact outer side. All are satisfied. **Holds.**
- These claims are independent of KS. The surfaces are present in, or immediately after, the initial data. There is no formation of a black hole. The report says so at the end of 64 and 65; its headline does not.

## 6.2 What is already implicit in the literature
The core of the theorem is this statement: *if vacuum data contain an open set isometric to a small perturbation of the Schwarzschild slice from slightly behind the bridge to infinity, then null infinity at that end is complete.* This is a restatement of Kerr stability plus finite speed of propagation.

Hintz, arXiv:2606.28253, Theorem 1.1:

> Suppose that the initial data γ, k ∈ C∞(Σ; S²T*Σ) satisfy the constraint equations (1.3). Suppose moreover that (γ, k) = (γ_{b0}, k_{b0}) outside of a compact set, and that γ − γ_{b0} and k − k_{b0} are small in the Sobolev space H^d(Σ) for some large d. Then there exist subextremal parameters b = (m, a) close to b0 such that the MGHD of (Σ, γ, k) contains a region isometric to (Ω, g) [...]

Here Ω = {r ≥ m0, t̃ ≥ 0}, so Σ has an inner edge at r = m0, inside the horizon, and b0 = (m0, 0) is allowed. To use it here, evolve the collar by finite-time stability to the slice t̃ = T with T large. The past of this slice meets the bridge inside E by the Kruskal estimate in section 3, and the far part is exactly Schwarzschild. This replaces the whole layer construction. It also removes the restriction to small angular momentum. (I did not check Hintz's proof. It is a 2026 preprint. It gives a second, independent external input.)

## 6.3 The topological restriction is not essential
Chruściel–Isenberg–Pollack, *Initial data engineering*, gr-qc/0403066, Theorem 1.1: vacuum data can be joined by a neck at two points p_a ∈ Ω_a that have no local Killing initial data, and the new data "**coincides with (γ̃, K̃) away from Ω1 ∪ Ω2**". The manifold may have two components.

- Take the lens-space data of 64 (one end) or the N-pole data of 62. The core is analytic and conformally flat, with simple Ricci spectrum on a dense open set and no Killing field. So by 5.5 there are no local Killing initial data on any small open set of the core.
- Take any closed three-manifold Y with vacuum data without local Killing initial data near a point. Such data exist by the constant mean curvature construction and the Beig–Chruściel–Schoen genericity theorem, as noted in gr-qc/0403066.
- Join them inside the core. The end collars are unchanged. The criterion of 62.2 applies without change.

This gives the same conclusion on Y with N punctures for all large N, and on (Y # L(N,q)) minus a point, for **every** closed Y, with no scalar curvature condition. I expect that one puncture on Y itself also follows after a generic perturbation of the core; I did not check that case. The background fact that any closed manifold minus a point carries asymptotically flat vacuum data is Isenberg–Mazzeo–Pollack, gr-qc/0206034, Theorem 1.

Implication: section 65, the main item of the report, gives a restricted case of what general gluing gives. Its real merit is that it is explicit, time-symmetric, elementary, and works for every number of punctures.

## 6.4 What is new
- I found no paper that writes down the statement "complete null infinity at every end, for vacuum data on punctured closed manifolds without symmetry".
- The simultaneous normalization of all ends at one scale by Green weights 1/ψ(P_i) is a neat explicit device. I found no earlier use for this purpose.
- The written check of the dependence margins is useful, but routine for specialists.
- Not new: exterior stability, its use for spacelike data with an edge inside the horizon, exact Schwarzschild ends, scalar-flat metrics on R³ with a horizon and Schwarzschild end, and arbitrary topology behind a horizon.

**Assessment: a correct corollary. It is suitable as a remark or short note, not as a standalone theorem about censorship.**

# 7. What kind of weak cosmic censorship statement this is

**It is:** for a set of vacuum data that is open relative to fixed exact Schwarzschild tails, the maximal development has complete future null infinity at each end and is null incomplete. So these examples satisfy the conclusion of the conjecture, with real gravitational degrees of freedom and with arbitrary data behind the horizon.

**It is not:**
1. a statement about generic asymptotically flat data, since the tails are fixed and the exterior is close to Schwarzschild;
2. a large-data result for the exterior; "no smallness in the core" means only that the core is causally disconnected from null infinity;
3. a statement that singularities formed in evolution are hidden; the trapped region is present initially;
4. a statement about collapse from data without trapped surfaces, for which An–He (arXiv:2505.11399, Theorem 1.1) already combine trapped surface formation with KS, without symmetry, for open conditions on characteristic data;
5. a statement about the singularity, or about whether the core contains locally naked singularities. Such singularities would be compatible with the theorem;
6. evidence for or against the conjecture beyond what Kerr stability already gives.

A correct short description: *Kerr stability implies complete null infinity for a class of multi-ended vacuum black hole data with arbitrary topology and geometry behind the horizon.*

# 8. Required corrections

1. 62.2: state that r0 must exceed about 60 for mass 2 (30 m0), and that KS permit this.
2. 5.5 above: prove absence of spacetime Killing fields, or write "no spatial Killing field" in the headline.
3. 4.2 above: justify by citation that data with K ≠ 0 exist in the class.
4. State that the core is disjoint from J^-(I+).
5. Cite Hintz 2606.28253, Fang–Szeftel–Touati 2405.02071, An–He 2505.11399, Shen 2303.12758, Chruściel–Mazzeo gr-qc/0210103, Chruściel–Isenberg–Pollack gr-qc/0403066, Isenberg–Mazzeo–Pollack gr-qc/0206034, Miao 2004, Corvino 2005, Beig–Ó Murchadha 1991.
6. Remove the claim that the scalar curvature condition describes the natural scope.
7. Consider replacing exact tails by a weighted class, by the results in 4.5.

# 9. Prior work

## 9.1 Closest items (opened, unless marked)
| Work | Relation |
|---|---|
| Hintz, arXiv:2606.28253 (2026) | Covers the exterior step almost verbatim, full subextremal range. Remark 1.3 cites Chruściel–Delay for data exactly Kerr outside a compact set. |
| Klainerman–Szeftel, arXiv:2104.11857 | The input used. |
| An–He, arXiv:2505.11399 (2025) | Applies KS to black hole formation without symmetry, and to spacelike data near slowly rotating Kerr (Theorem 7.5): "M possesses a complete future null infinity". One end; no topology. |
| Fang–Szeftel–Touati, arXiv:2405.02071 | Spacelike data with an inner boundary inside the horizon, for KS. |
| Chruściel–Mazzeo, gr-qc/0210103 (2002) | Many Schwarzschild ends or holes; the horizon section is disconnected. They state that knowledge at that time was "insufficient to guarantee any future completeness properties of the resulting I+". Each hole lies in the **same** asymptotic end, a harder question that the present result does not address. |
| Chruściel–Delay, gr-qc/0301073 | Many-black-hole data exactly Kerr or Schwarzschild near infinity and near each hole. |
| Miao, Proc. AMS 132 (2004); Corvino, Proc. AMS 133 (2005) (abstracts and later descriptions only) | Scalar-flat metrics on R³ with a stable minimal sphere; arXiv:math/0511398 states that Miao's metric is Schwarzschild at infinity. |
| Shen–Wan, arXiv:2506.16117 and 2601.01517 | Several trapped surfaces from regular data. The step to black holes assumes weak cosmic censorship, or is stated as expected. |
| Hintz, arXiv:2210.13960 and 2408.06715 | Small black holes glued into given data; with the Kerr theorem this gives merger spacetimes (item 3 after Remark 1.3 in 2606.28253). |

## 9.2 Channels
- arXiv API, title and abstract queries on complete null infinity, Kerr stability, multiple black holes, trapped surfaces with gluing, censorship in vacuum, and asymptotically flat ends.
- INSPIRE forward citations, all titles filtered by keyword: KS (109), Dafermos–Holzegel–Rodnianski–Taylor (146), Giorgi–Klainerman–Szeftel (85), Chruściel–Mazzeo (22), Chruściel–Isenberg–Pollack (62), Isenberg–Mazzeo–Pollack (21), Anderson–Corvino–Pasqualotto (4), Fang–Szeftel–Touati (3), IMP incompleteness (10).
- Hexagon site search (null infinity, cosmic censorship, Einstein vacuum, trapped surface, Kerr, black hole): no match to the claim.
- Physics Commons: gravitation list and problem PC-000007 (weak cosmic censorship, vacuum). It has one accepted community result, on self-similar cones. No match.
- Zenodo and GitHub: no match.
- General web search: no match for multi-ended or topologically nontrivial vacuum data with complete null infinity.

Limits: arXiv has no full-text search in the interface used; full text was covered only by general web search. Semantic Scholar returned no data. INSPIRE lists were filtered by title, so a remark inside a paper with an unrelated title could be missed. Specialists may regard the statement as known; absence of a written statement is weak evidence of novelty.

# 10. Not checked
- The proofs of KS, Hintz, and Giorgi–Klainerman–Szeftel–Shen.
- The proof of Proposition 2.1 of Anderson–Corvino–Pasqualotto (only its statement and use).
- Ringström and Sbierski theorem numbers.
- The primary texts of Miao 2004, Corvino 2005, and Beig–Ó Murchadha 1991.
- The one-puncture case in 6.3 for general Y.

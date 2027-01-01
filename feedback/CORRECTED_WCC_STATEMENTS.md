# Which forms of weak censorship survive the claimed counterexample (2027-01-01)

**Link to WCC/SCC:** this file states the exact boundary of the claimed counterexample of openai/math (commit a2bbc6fd79, family 390). Every corrected statement of WCC must lie outside that boundary.

**Result:** under the working assumption that the papers are correct, WCC fails for every high-order genericity notion: dense, residual, or full measure. It fails in the weak, the strong, and the fine asymptotically flat topologies.
- Theorem 21.8 of Paper VI also refutes "a trapped surface implies complete null infinity". Strictly trapped spheres in the data and a finite last cut occur together on an open set.
- Corollary 10.8 (Christodoulou's 1999 test) holds, given the exterior and interior estimates that it cites. One case stays open: a small source with unbounded enclosures.
- Six kinds of corrected statement survive. The most useful two are (1) "generically, complete null infinity implies bounded visible curvature", and (2) "data with complete null infinity are dense in a topology of low differentiability".

**Implication:** a true corrected WCC must change the topology, add a hypothesis on the data, or weaken the conclusion to "hidden if null infinity is complete". A trapped surface alone is not a sufficient hypothesis.

**Verdict: bad** for WCC as an unconditional generic statement about smooth data. **Good** for the new goal: the boundary is sharp enough to state exact conjectures. Two of them (Sections 6.3 and 6.4) look accessible to proof.

## 0. Scope and marks

One reader (AI), one session, no second reader. No Lean build and no code from the download was run.

**Paper VI was not read in full.** It has 1024 pages and 75,299 source lines. What was read:

| source | read | not read |
|---|---|---|
| Paper VI | Sections 1 to 3; 9.1 and part of 9.2; 10.1, 10.2, 10.5; statements 11.1 to 11.3; 16.1; statements of 16.2; 19.1; most of 19.10.3 and 19.10.4; statements of 19.11 and 19.12; 19.13; 21 to 21.2.4, part of 21.3, and 21.4 | the constructions: Sections 4 to 8, 12 to 15, 17, 18, 20, 22 to the end, and most of 19 |
| Paper I | Sections 1.2, 1.3, 6.1, 6.2, statement of 3.1, the trapped-surface part of its proof, statement of 3.3, proof in Section 8 | the rest |
| Paper V | Theorems A, B, C; Sections 1 (part), 3.2 (part); Proposition 87.1 and Corollary 87.2 | the rest |
| Paper II | statements of Theorems 2.1, 2.5, 14.1 | the proofs |
| Lean | `BlackHoleFormation.lean` from line 520 to the end, plus the list of its earlier definitions; `CauchyHorizonBranching.lean` from line 1380 to the end | the earlier basic definitions line by line (they were read for `CosmicCensorship.lean` in `CHECK_OPENAI_LEAN.md`) |

Marks: **[S]** = read in source, with file and section. **[I]** = my inference. File names: [I-P], [II-P], [V-P], [VI-P] = `build/main.tex` of Papers I, II, V, VI. [BH], [CHB] = `BlackHoleFormation.lean`, `CauchyHorizonBranching.lean` in `lean/ComparatorChallenges`. Theorem numbers were computed from the source counters, not read from the PDF.

"Claimed" applies to every [S] statement. The construction itself was not verified here.

Notation: 𝓘⁺ = future null infinity; MG = maximal globally hyperbolic development; 𝒱 = I⁻(𝓘⁺) ∩ MG; 𝒦 = Kretschmann scalar; 𝓑 = MG∖𝒱, the black region.

## 1. The theorems

### 1.1 Theorem 10.1 (stability in the Wide topology)

[S: VI-P, Section 10.1, lines 6608 to 6659]
- **Hypothesis.** For each sufficiently high j, fix a reference (h_A, k_A) and an interior ball D_d. There is ε > 0 such that the theorem holds for all level-j Wide vacuum data on ℝ³ with
  ‖h−h_A‖_{H^{1000}_{−1/2}} + ‖k−k_A‖_{H^{999}_{−3/2}} + ‖h−h_A‖_{H^j(D_d)} + ‖k−k_A‖_{H^{j−1}(D_d)} < ε.
- **Conclusion 1.** "Every causal geodesic is past complete. Every event is visible, and there is no closed immersed weakly future-trapped surface." The affine-length test fails "along every future complete null geodesic".
- **Conclusion 2.** "With time zero on the last cut, each generator has Bondi time range (−∞,0)."
- **Conclusion 3.** Every timelike geodesic is future incomplete. Two singular emitters send light to the entire sky.
- **Openness.** "The test defines a relatively open set in the full level-j Wide constraint space. It contains smooth strongly asymptotically flat data with an exact Schwarzschild end."

### 1.2 Corollary 10.8 (Christodoulou's test)

[S: VI-P, Section 10.5.1, lines 7440 to 7474] The source B is open, nonempty, and relatively compact in Σ. The enclosure D ⊃ B is open and proper, and E = Σ∖D. The fronts are ∂J⁺(B̄) and ∂J⁺(E). Generators have frequency one at launch. The length condition for B: for every A > 0 there is a D such that every incoming generator meets the outgoing front with affine length at least A left on the incoming front. For the developments of Theorem 10.1:
1. "With relatively compact enclosures D, the length condition fails for every B, even if completeness of the outgoing front is dropped."
2. There are arbitrarily large B with complete outgoing front, and an exhaustion by D for which all meetings occur.
3. "For B containing a sufficiently large fixed compact set, the length condition fails even with arbitrary proper open enclosures."

"The combination of a small source and unbounded enclosures is left open for our developments." [S: line 7477]

**Check of the proof, step by step** [I, unless marked]

| step | what it uses | judgment |
|---|---|---|
| (a) Capped functions y, u: y does not increase and u does not decrease along future causal curves. Both are strict on timelike curves in the uncapped range | Section 10.5.2; II-P Theorem 14.1 | cited estimate, not verified |
| (b) Incoming characteristics of small y levels run from Σ to u = −1. N is affine, c ≤ Nu ≤ C, and −g(N,ν) → 1/2 | the same | cited estimate. The algebra (N affine for g because Ny = 0) is right |
| (c) Uniform bound: at a meeting u ≥ min of capped u on B̄. So the length left is at most C(−1 − min_B u), for every D | (a), (b) | holds |
| (d) Part 3. y has a positive maximum a on the closed set E, at a point p of ∂E. A point q of the characteristic from p has y(q) = a. If q ∈ I⁺(E), then y(q) < a | (a) | holds. So the characteristic stays on the front, and (c) applies |
| (e) Part 1, every point of ∂E starts a generator | openness of I⁺(E), compactness, lengths ≥ A | holds |
| (f) Part 1, enclosures that reach large radii. At a minimum point of y on D̄ the generator must be the incoming characteristic, since E contains the closed outer side of the level | (a), (e) | holds, and (c) applies |
| (g) Part 1, uniformly bounded enclosures. Long generators without conjugate points converge to a ray that reaches 𝓘⁺ (Lemma 10.10). But the generators avoid small y | classification of the ends of null geodesics (Section 10.2.2) | holds, given Lemma 10.10 |
| (h) Lemma 10.10: ∫\|H\|² ds ≤ 2/s₀ + 2/(l−s₂) from the Riccati equation in vacuum | I recomputed it | right |
| (i) Lemma 10.10: after rescaling by mᵢ → 0 the tidal form vanishes on a limit ray. This contradicts Lemma 9.3 (2) | Lemma 9.3, which uses the interior model | logic right; Lemma 9.3 is not verified |
| (j) Part 2: levels {u > b}, {y > a} with a small | (a), (b), and u = −Y_g/a < b at the gate | holds |

**Judgment: the corollary holds as an implication.** I found no gap between the cited inputs and the conclusion. The inputs are the exterior estimates (II-P Theorem 14.1) and two facts on the interior (Lemma 9.3, and the list of possible ends). Whether the inputs hold cannot be judged here. Part 3 does not use the interior facts of (g) to (i).

**Limits.**
- The corollary covers only the developments of Theorem 10.1. It is not stated for Paper I, Theorem A, or for the black hole phase B < b < C. [S for the statement]
- The test needs a fixed B. If the source grows as B_R = {u > −R}, the best length A_R satisfies A_R/R → 1/2. [S: Proposition 10.9]
- The campaign's Definition W lets D contain B_R for large R. So Part 3 covers it. [I; same conclusion as `M1_ATTACK.md`, Proposition 1]
- I found no Lean statement of this corollary in the three statement files. [S]

### 1.3 Theorem 21.8 (a common visible future)

[S: VI-P, Section 21.4, lines 32940 to 32985]
- **Comparison datum.** For A > 0 and E > 0 there are Fine AF vacuum data on ℝ³ with ADM energy E, past complete, with "neither a closed immersed weakly future-trapped surface nor a compact immersed spacelike solid with nonempty weakly outer-trapped boundary".
- **Family.** "For any positive integers n₊, n₋, q₊, q₋, d" there is a smooth family of Fine AF vacuum data over an open d-ball. All agree with the comparison datum outside one compact ball.
- **(1)** "In the closed future of Σ, the visible region and event horizon agree isometrically with those of the fixed development, with the same marked 𝓘⁺." All have the visible emitters of Theorem 21.1.
- **(2)** "Each member of the family has q₊ strictly future-trapped spheres and q₋ strictly past-trapped spheres, all bounding disjoint balls on Σ." "In particular, each development has past-incomplete timelike geodesics."
- **(3)** The developments are pairwise C²-conformally inequivalent.
- **Persistence.** "The conclusions about the spheres and crossings for each member persist on a Smooth AF neighborhood."

Theorem 21.1 (1) gives the null infinity of these data: "The first arrivals approach a finite last cut uniformly in angle." [S: lines 31525 to 31546] Every sufficiently close Smooth AF datum agrees off the ball with a datum of 𝒰_A [S: Proposition 21.5]. Theorem 21.3 (1) then gives "the same last cut" [S]. So the finite last cut also persists on that neighborhood. [I, by combining the three statements]

### 1.4 The threshold statement in the paper

[S: VI-P, Theorem A, lines 213 to 272; Theorem 19.1; Corollary 19.2] For each large j there is a nonempty open set of Schwartz news with coordinates (b,y,s) ↦ 𝔫(b,y)+s. Here 𝔫 is affine in b, and each 𝔫(b,y) has compact support in time. On each segment there are interior thresholds B < C, continuous in (y,s).

| | b < B | b = B | B < b < C | b = C | b > C |
|---|---|---|---|---|---|
| black region | empty | empty | interior nonempty | interior nonempty | interior nonempty |
| last Bondi time | finite, every direction | finite | finite, every direction | +∞ | +∞ |
| emitters | visible | visible | visible | visible | hidden |
| visible \|𝒦\| | unbounded | unbounded | unbounded | unbounded | bounded |
| horizon sections | none | none | area tends to ∞ | final Kerr area | final Kerr area |
| cut | regular | C^{1,1/3} | Lipschitz, with a crease | none | none |

- For b ≥ C the exterior settles to rotating subextremal Kerr. For b > C "strictly future-trapped spheres form". [S: Theorem A]
- For b ≤ B and on an interval just above B there is no closed weakly future-trapped surface in the development. [S: Theorem A; Theorem 19.37]
- "In the Refined topology at the data supplied, and in the Fine AF topology when applicable, each of the three phases off the thresholds persists on an open neighborhood." [S: Corollary 19.2]
- At a threshold a continuous real test on a neighborhood has the threshold phase as its zero set. [S: Corollary 19.2] So b = C is exceptional. [I]

## 2. Topology of the open set

### 2.1 Definitions

[S: VI-P, Section 3.2] The norm of H^s_d sums R^{−2d}‖f(R·)‖²_{H^s} over dyadic annuli, plus the norm on a ball. h_m = (1+2m/r)δ near infinity.

| class | metric | second fundamental form | open bad set claimed |
|---|---|---|---|
| Wide | h−δ ∈ H^j_{−1/2} | k ∈ H^{j−1}_{−3/2} | Theorem 10.1; I-P Theorem 6.2; Lean |
| Smooth AF | h−h_m ∈ H^j_{−3/2} | k ∈ H^{j−1}_{−5/2} | V-P Theorems A, B; VI-P Theorems 8.14, 21.1 |
| Fine AF | h−h_m = O_sym(r^{−1.6}) | k = O_sym(r^{−2.6}) | Corollary 19.2; Theorem 21.8 |

"Openness is relative to the full constraint space. In particular there is no restriction to symmetric perturbations." [S: VI-P, Section 3.2]

### 2.2 Answers

- **Decay r^{−1}, r^{−2} for (h−δ, k), with derivatives.** These data lie in the Wide class, because Σ_R R·R^{−2} < ∞. Their natural topology is finer. So the bad set is open there, and it is nonempty by the Schwarzschild example. [I] Paper VI uses this class, called 𝒟, in Section 16.1. Theorem 16.1 (4) gives an open set of *black hole* data with hidden emitters in it. [S]
- **Smooth, compactly supported perturbations of a datum.** Let d be a smooth bad datum from Theorem 10.1. Every smooth vacuum perturbation of d that is supported in a fixed ball and small in C^{1000} and H^j is bad. [I, directly from the test in 1.1] The same is true in C^∞.
- **Schwarzschild outside a ball.** Yes. "These sets contain a common smooth datum with an exact positive-mass Schwarzschild end." [S: I-P, Theorem 6.2 (2)] Also: "They have the same exact Schwarzschild end outside a fixed ball." [S: VI-P, Proposition 11.1]
- **Every mass.** The Smooth AF set contains data of every positive ADM mass, dense in each fixed-mass slice of the set. [S: VI-P, Theorem 8.14]
- **Incoming radiation.** The set of news is open in a finite-order norm on Schwartz news. Compact pulses are dense in it and give an exactly flat early past. [S: VI-P, Theorem 11.2]
- **Symmetry.** For Paper I: "There is no nonzero Killing field on M." [S: I-P, Theorem 3.1 (1)] The data of VI-P Theorem 8.14 retain a test that excludes Killing fields. [S: VI-P, Section 8.7.4] So these open sets contain no axisymmetric datum. [I]

### 2.3 Consequences for "generic"

A nonempty open set in a Baire space is not meagre, and its complement is not dense. It has positive measure for every measure of full support. So no high-order notion of genericity excludes the bad set. [I] The papers state the Baire property in Section 3.2 of VI-P. [S]

### 2.4 What is not claimed

**Openness is claimed only at high order.**
- Theorem 10.1 uses 1000 derivatives at the end and "sufficiently high j" in the ball. [S]
- For the model of Paper V the linear threshold is j_c = ½ + 1/κ_min, and decay holds exactly for j > j_c. [S: V-P, Proposition 87.1]
- The model conditions are 0 < κ < 10^{−3} and mean rates within 5% of κ. [S: V-P, Section 3.2] So j_c > 950. [I]
- "Below it every smooth perturbation still decays, though rough data can grow." "We infer no instability among vacuum constraint data." [S: V-P, Section 1]

## 3. Trapped surfaces, black regions, and completeness

### 3.1 Table

"Weak trap" = a closed weakly future-trapped surface. "No" and "yes" are claims of the papers.

| example | trapped surface in the data | trapped surface in the development | black region | 𝓘⁺ | source |
|---|---|---|---|---|---|
| I-P Theorem A | no | no weak trap | empty | incomplete, every direction | [S] |
| V-P Theorems A, B | no | no weak trap | empty | incomplete, every direction | [S] |
| VI-P 10.1, 11.3, and 19.1 with b ≤ B | no | no weak trap | empty | incomplete, every direction | [S] |
| 19.1, just above B | no | no weak trap, and no weakly outer-trapped solid | nonempty interior | incomplete, every direction | [S: 19.37] |
| 19.1, B < b < C, not near B | not on the early visible slice | **not decided** | nonempty interior | incomplete, every direction | [S; the absence of a statement is my reading] |
| 19.1, b = C | not on the early visible slice | **not decided** | nonempty interior | complete | [S; same remark] |
| 19.1, b > C | not on the early visible slice | strictly trapped spheres form | nonempty | complete | [S] |
| 16.1, delayed pulse | not on the initial surface | a strictly trapped sphere forms later | nonempty | complete | [S] |
| **21.8, family** | **q₊ ≥ 1 strictly trapped spheres** | yes | nonempty | **incomplete, every direction** | [S] |

### 3.2 The direct question

**Does a claimed example have a trapped surface together with incomplete null infinity? Yes: Theorem 21.8.** The trapped spheres lie on the data slice. The last cut is finite in every direction.
- The examples persist on a Smooth AF neighborhood (1.3).
- The trapped spheres bound small balls inside the black region. The visible singular end lies outside them. [S: proof of 21.8; Theorem 21.3 (2)]
- All members as stated have past-incomplete geodesics, since n₋, q₋ ≥ 1. [S] The paper says: "We have not shown that these hidden smooth crossings can be prepared by an open set of incoming radiation while retaining a complete past." [S: end of Section 21.4]
- This example is not in the Lean statements that I read.

**What trapped surfaces still do.** "Every trap lies in the black region." [S: VI-P, Lemma 19.27, for the class of Section 19.10] The proof uses a first arrival at 𝓘⁺ and the index form. It works "even when the last cut is finite". So a trapped surface still gives a black hole. It does not give complete null infinity.

**Marginal surfaces.** "Weakly trapped" includes expansion zero. So the exclusions above also exclude marginally trapped surfaces. Theorem 19.37 also excludes a marginally outer trapped boundary of a compact solid. [S for the definition; I for the remark]

## 4. The Lean statements

### 4.1 `twoThresholds`

[S: BH, lines 1203 to 1244]
- **Family.** There are l < 1 and news u, v such that u + b·v is Schwartz with compact time support for each b ∈ (l,1).
- **Perturbation.** For all sufficiently small Schwartz h there are B, C, a smooth source region X, and p: ℝ → ℝ⁴ with l < B < C < 1. `Phase` holds for the news u + b·v + h, for every b ∈ (l,1).
- **Threshold values.** No numbers are given. B and C depend on h.
- **Monotone quantities.** For a < b the rest mass is strictly larger at b. The incoming energy is strictly larger in every direction. The integrated news is equal.

`Phase` asserts for each b (M, R, a = spacetime, development, attached null infinity):

| range | formal content |
|---|---|
| all b | the universal retarded solution; past complete; maximal development of data on ℝ³ with h−δ = O(r^{−1}), k = O(r^{−2}) and all derivatives; 𝓘⁺ round and maximal; a common region X with one null and one timelike incomplete geodesic; 𝒦 unbounded above and below on each |
| b ≤ B | every event visible |
| b > B | the black region has nonempty interior |
| b < C | the last Bondi time is a finite continuous function of direction |
| b ≥ C | the last Bondi time is +∞ in every direction |
| b ≤ C | `FirstLight`: each emission reaches every direction; first arrivals leave every compact set of Bondi times before the cut |
| b > C | \|𝒦\| is bounded on the visible region; both emitters finally lie in the black region |

**Between the thresholds** the theorem is complete for these properties. For B < b < C it proves a black region with interior, a finite cut, and visible emitters. It does **not** state:
- trapped surfaces, for any b;
- horizon area, crease, or regularity of the cut;
- convergence to Kerr for b ≥ C;
- extensions beyond a Cauchy horizon;
- an open set of Cauchy data (openness is for the news family);
- failure of the 1999 test;
- anything for b outside (l,1).

So the phase b = C is a formal example: complete 𝓘⁺ and unbounded visible curvature. [I, directly from the table]

### 4.2 `fullyVisibleBranching`

[S: CHB, lines 1661 to 1729] For every r ≥ 100 and all large j there is a nonempty Wide-open set u of data and a choice of maximal developments. For every d ∈ u, `VisibleBranching` holds:
- past complete, and no weak trap (`NoWeakTrap`: no nonempty compact C² spacelike immersed surface with nonpositive trace for every future null normal; CHB, lines 848 to 860);
- `LastCut`: a conformal boundary with a finite, continuous last time in every direction. Every future complete null ray ends on it, possibly on the cut;
- `AffineLimit`: the remaining affine length of transverse rays tends to (time left)/(scale), a finite number;
- every event is visible;
- two emitters that reach every direction, and a continuum of maximal smooth vacuum extensions.

`Incoming` adds an open set of news and a family of pulses whose data have h−(1+2m/r)δ = O(r^{−1.6}), k = O(r^{−2.6}). [S: CHB, lines 1692 to 1717] So the set u contains data with the standard decay rates. An exact Schwarzschild end is not in the formal statement. [S, by reading these lines]

Both comparator theorems end with `sorry` by design. The reported kernel run covers only `cosmicCensorship` (`CHECK_OPENAI_LEAN.md`, Section 4).

## 5. Statements that the papers refute

All rows are conditional on the papers.

| statement | refuted by |
|---|---|
| Generic smooth vacuum data have complete 𝓘⁺ (dense, residual, or full measure; Wide, Smooth AF, Fine AF, or C^∞ with fixed end) | VI-P 10.1, 21.1, 19.2; V-P Theorem B |
| The same for incoming radiation from a flat past | VI-P 11.2; I-P Theorem B |
| The same for small ADM mass | no gain: scaling gives every mass (8.14) |
| Generic singular collapse forms a trapped surface | I-P Theorem A |
| Generically, a black region implies complete 𝓘⁺ | 19.1 and 19.2, phase B < b < C |
| Generically, a trapped surface implies complete 𝓘⁺ | 21.8 with 21.1, 21.3, 21.5 (Smooth AF) |
| For *all* data, complete 𝓘⁺ implies bounded visible curvature | 19.1, b = C |
| For all data, the horizon area is bounded by a multiple of the squared mass | 19.38, phase B < b < C |
| The 1999 test holds generically with relatively compact enclosures | 10.8 (1) |

## 6. Candidate corrected statements

All statements in this section are my formulations [I]. X denotes smooth vacuum data on ℝ³ in the Smooth AF class, with its Fréchet topology, unless stated. "Complete" means infinite Bondi time on every generator.

### 6.1 Low differentiability: LR(s)

> **LR(s).** *For every d ∈ X and ε > 0 there is d′ ∈ X with complete 𝓘⁺ and ‖h−h′‖_{H^s_{−1/2}} + ‖k−k′‖_{H^{s−1}_{−3/2}} < ε.*

- LR(s) becomes stronger as s grows. LR(j) is false for all large j (Theorem 10.1). So there is a critical value s* ∈ [−∞,∞) with LR(s) true below and false above.
- **Why it survives.** The papers claim openness only at high order (2.4). A good datum can be close to a bad one in H^s and far from it in H^j.
- **Case s < 3/2.** A perturbation of scale-invariant size 1 at length λ has H^s norm of order λ^{3/2−s}, which tends to 0. So one can try to enclose the tip by a trapped surface at arbitrarily small cost. This is a heuristic. The stability of the new exterior is not addressed.
- **Case 3/2 ≤ s < j_c.** In the model of Paper V the linear growth rate 1 − (s−½)κ_min is positive below j_c, and j_c depends on the basin. So high-frequency perturbations that are small in H^s can leave the basin. Nothing shows where they go, and the constraints could prevent the growth. The paper claims no instability here.
- **Relation to known results.** It is the analog of Christodoulou's theorem for the scalar field, where instability holds for rough perturbations.
- **Weakness.** It is a density statement. In a topology this weak, the good set need not be open or residual.

### 6.2 Complete null infinity implies hidden singularities: DC

> **DC.** *The set of d ∈ X for which 𝓘⁺ is complete and sup{|𝒦(p)| : p ∈ 𝒱 ∩ J⁺(Σ)} = ∞ is meagre.*

- In words: for generic data, either null infinity ends at finite time, or no unbounded curvature is visible. A stronger version would use a norm of the full curvature instead of 𝒦.
- **Why it survives.** The only claimed violation is the phase b = C. That phase is the zero set of a continuous test, and the phases on both sides satisfy DC (Corollary 19.2).
- "On J⁺(Σ)" is needed. For Cauchy perturbations with b > C the paper bounds |𝒦| only to the future of the data surface. [S: Corollary 19.2]
- **Content.** It keeps the part of WCC that matters to an observer with infinite lifetime. It says nothing about how often null infinity is incomplete.
- **Mechanism to prove.** If one point of 𝓘⁺ sees the whole singular end, null infinity should end there. So with complete 𝓘⁺ the first arrivals must tend to infinite time. One must show that this is an exceptional, threshold-type event.

### 6.3 Trapped surfaces hide themselves: TB

> **TB.** *For every smooth asymptotically flat vacuum datum and every regular attachment of 𝓘⁺ with closed causal relation, no closed weakly future-trapped surface of MG meets I⁻(𝓘⁺). If a compact Ω ⊂ Σ has strictly outer trapped boundary, then J⁺(Ω) ∩ I⁻(𝓘⁺) = ∅.*

- No genericity and no completeness is assumed.
- **Why it survives.** Lemma 19.27 proves it in the class of Section 19.10, also with finite last cut. The repository has a form for outer trapped surfaces (`ESTABLISHED_2.md`, entry 6.1 (b), level [B]).
- **Consequence.** "A trapped surface implies a black hole" survives. "A black hole implies complete null infinity" does not.

### 6.4 Exterior censorship: EX

> **EX.** *Let d ∈ X, and let Ω ⊂ Σ be compact with smooth, strictly outer trapped boundary. Suppose that every future-incomplete causal geodesic from Σ meets J⁺(Ω). Then 𝓘⁺ is complete.*

- **Why it survives.** In Theorem 21.8 the trapped balls are black, so J⁺(Ω) is black. The visible emitters are incomplete and never meet it. So the hypothesis fails there.
- **Reason to believe it.** If the last cut is finite, incoming rays launched near it should leave MG through a Cauchy horizon while still visible. By TB a visible point is not in J⁺(Ω). This contradicts the hypothesis. This is a sketch for cuts like those in the papers, not a proof.
- **Weakness.** The hypothesis is about the development, not only about the data. It already assumes that nothing is singular outside the trapped region.
- **Version on data only.** Replace the hypothesis by "the data outside Ω are ε-close to Kerr data outside a sphere behind the horizon". This is the stability of the exterior of Kerr. The papers do not contradict it. Theorem 16.1 uses such a statement near Schwarzschild.

### 6.5 Symmetry classes: SY

> **SY.** *Let X_sym be the closed subset of X of axisymmetric data. The data in X_sym with complete 𝓘⁺ are dense in X_sym.*

- **Why it survives.** The set of Paper I and the set of VI-P Theorem 8.14 contain no datum with a Killing field (2.2). An open set in X need not meet X_sym. The constructions steer waves in several directions, and I found no symmetric version in the files that I searched.
- **Weakness.** X_sym is nowhere dense in X. So SY says nothing about generic data without symmetry. No argument shows that a symmetric version of the construction is impossible.

### 6.6 Data near a stable solution: SM

> **SM.** *There is ε > 0 such that data within ε of Minkowski data, in the norm of Christodoulou and Klainerman, have complete 𝓘⁺.*

- This is a theorem for Minkowski data. The papers cite it and do not contradict it. [S: I-P, Section 1.3]
- **Stronger open version.** Replace the norm by a scale-invariant one (order 3/2 for h and 1/2 for k). Nothing in the parts that I read excludes it.

### 6.7 Statements that survive but should not be used

- **RT.** "If the solution comes from Schwartz radiation with a complete past, and it contains a strictly trapped sphere, then generically 𝓘⁺ is complete." Theorem 21.8 does not refute it, because its members are past incomplete. I expect it to be false. Radiation could form a distant black hole and, separately, a visible collapse. The visible collapse is stable under small changes. This is a heuristic.
- **CT.** "For generic data there is a source B such that the 1999 test passes with proper open, possibly unbounded, enclosures." Corollary 10.8 leaves the case of a small source open. But the flat example in Section 10.5.1 passes this test and has a finite last Bondi time in every direction. So a pass does not mean that null infinity is complete.

### 6.8 Rankings (relative only)

Different statements are often not logically comparable. The first ranking is a judgment of content for generic smooth data.

**(a) Strength, from strong to weak**
1. LR(s) for s ≥ 3/2 (stronger for larger s)
2. LR(s) for s < 3/2
3. DC
4. EX
5. TB
6. SY (a statement about a nowhere dense class)
7. SM

**(b) Likely true given the papers, from most to least likely**
1. SM (a theorem near Minkowski data)
2. TB (proved in the papers for one class; short argument)
3. EX
4. DC
5. LR(s) for s < 3/2
6. SY
7. LR(s) for 3/2 ≤ s < j_c (less likely for larger s)
8. RT (I expect it to be false)

### 6.9 Recommended main statement

**DC together with TB** is the best replacement that uses smooth data and the standard topology:

> *For generic smooth asymptotically flat vacuum data: trapped surfaces are never visible, and if future null infinity is complete, then the visible curvature to the future of the data is bounded.*

**LR(s)** is the best replacement that keeps the original conclusion (complete null infinity). Its first open question is the value s*, in particular whether LR(s) holds for some s ≥ 3/2.

## 7. Open points for a next reader

1. A proof of EX for finite cuts that are continuous. It needs only TB and the local geometry at the last cut.
2. Trapped surfaces for B < b < C away from B, and at b = C. The papers do not decide this.
3. Corollary 10.8 for the black hole phase and for Paper I. The argument of Part 3 should extend. It was not written here.
4. An independent reading of II-P Theorem 14.1 and VI-P Lemma 9.3. Corollary 10.8 depends on them.
5. A kernel check of `twoThresholds` and `fullyVisibleBranching`. None is known to this repository.

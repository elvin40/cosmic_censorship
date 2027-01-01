# Check of the preprints "Vacuum gravitational collapse I–VI": what they claim and whether it contradicts WCC and SCC (2027-01-01)

**Link to WCC/SCC:** a campaign run (feedback/M1_ATTACK.md, Section 1) reports that six preprints "Vacuum gravitational collapse I–VI", in the public GitHub repository openai/math (commit a2bbc6fd79, merged 2026-12-31), claim that weak and strong cosmic censorship are FALSE for smooth vacuum data: a nonempty open set of smooth vacuum data on ℝ³ for which every event is visible, null infinity ends at finite Bondi time in every direction, and the development extends smoothly; with a Lean proof of a headline statement. If correct and if it applies to the standard conjecture, the campaign's goal changes.

**Result:** the claim is real, and it is aimed at the standard conjectures. **If the papers are correct, WCC and SCC are false in the campaign's formulations.** I found no restriction in the statements that removes the contradiction, and no gap in the parts that I checked. I checked the logic at the two ends of the argument. I did not verify the long wave construction in the middle, so this report does not confirm the claim.

**Implication:** the campaign cannot treat WCC and SCC as probably true targets until the construction is refuted or confirmed. The next work is verification, not M1′, (C_σ), or M4′.

**Verdict: bad** for the goal "prove WCC and SCC for generic vacuum data". **Neutral** for the conditional theorems of the campaign: they stay valid as implications.

One reader (AI), one session, no second reader. No Lean build. Marks: **READ IN SOURCE** (location), **INFERRED** (my argument), **NOT CHECKED**.
[I] to [VI] = the six papers. Line numbers refer to `build/main.tex` of each paper at commit a2bbc6fd79. [M1] = M1_ATTACK. [T4] = TOP_DOWN_4. [E2] = ESTABLISHED_2.

---

## 0. Answers to the four priority points

**0.1 Decay class: it is weaker than standard, and this makes the claim stronger.**
- The condition is (h−δ, k) ∈ H^j_{1/2} × H^{j−1}_{3/2}. It is a sum over dyadic annuli with the factor R^{1/2} for h−δ and R^{3/2} for k. So h−δ = o(r^{−1/2}) and k = o(r^{−3/2}). [READ IN SOURCE: I, lines 2877–2897]
- Standard data, h−δ = O(r^{−1}), k = O(r^{−2}) with derivatives, belong to this class: Σ_R R·R^{−2} < ∞. [INFERRED, one line]
- The ADM four-momentum exists and is continuous here. The constraints bound the flux differences by sums of products that are in L¹. [READ IN SOURCE: VI, lines 6672–6690, which refers to II, Section 14.3] The argument is the usual one at the borderline exponent, and I agree with it. On the open set the four-momentum is future timelike. [READ IN SOURCE: I, Theorem 6.2 (1); VI, Theorem 10.1]
- The open set contains standard data: "These sets contain a common smooth datum with an exact positive-mass Schwarzschild end." [READ IN SOURCE: I, Theorem 6.2 (2)]
- A set that is open in a weak topology is open in every finer topology. So its intersection with the standard class is nonempty and open there. This holds for the campaign's 𝒟 (rates r^{−1}, r^{−2}, all derivatives) and for X_R with R large (exact Kerr outside a ball, C^∞ topology). [INFERRED]
- **The concern "open only in a weak topology" is therefore unfounded. The direction is the favorable one for the papers.**

**0.2 Christodoulou's criterion with a free domain: [I] leaves it open, [VI] Corollary 10.8 settles it for its own open set.**
- [I], lines 477–490: "Our limit for each fixed parallel field does not settle this criterion."
- [VI], Corollary 10.8 (1): "With relatively compact enclosures D, the length condition fails for every B, even if completeness of the outgoing front is dropped." Part (3): for B that contains a large fixed compact set it fails for all proper open enclosures. [READ IN SOURCE: VI, lines 7417–7811; I read the statement and the proof in full]
- I followed the proof step by step. I found no gap, given the exterior estimates that it cites (Section 3.2 below).
- Part left open by [VI]: a small source B together with an *unbounded* enclosure. In the campaign's functional Λ_R the enclosure contains B_R with R → ∞, so this case does not occur. The argument of Part (3) bounds Λ_R for large R, for every fixed early cone. [INFERRED] So **the campaign's Definition W fails** on the open set of [VI] Theorem 10.1.
- The corollary is stated for the developments of [VI] Theorem 10.1, not for the open set of [I] Theorem A. The exterior of [I] comes from the same theorem ([II] Theorem 14.1), so the same argument should apply. [INFERRED; not stated in the papers]
- No Lean file that I opened contains this corollary. The Lean statement uses the per-direction test (Section 2.3).

**0.3 What is conditional in the remark on Shlapentokh-Rothman's Conjecture 5.** [READ IN SOURCE: I, lines 451–475]
- "Subject to the estimates of Section [10]" is not an additional hypothesis. Section 10 lists the results of [II], [III], [IV] and the local estimates of [I], Sections 11–20. The papers claim proofs of all of them. The phrase says: the conclusion depends on the technical part. All of Theorem A has the same dependence.
- The second condition is a matter of definition. Conjecture 5 uses a class with o₄(|x|^{−3/2}) and o₃(|x|^{−5/2}) conditions. The bad set is open in a smaller weighted Sobolev space at rest, with a topology of high order. So genericity in that topology is refuted. For a topology on the full little-o class that controls few derivatives, openness is not claimed.
- This does not help the campaign. The topologies of X_R and 𝒟 control all derivatives.

**0.4 "\outlineentry" and "\TechChapter" do not mark unproved outlines.**
- `\outlineentry` prints one line of a local table of contents (definition at lines 95–99). `\TechChapter` is a heading (lines 58–62). Both are only formatting. [READ IN SOURCE]
- The chapters that I read have arguments in full text, with lemmas, estimates, and order of constants. They are not sketches. They are compressed: many steps are references of the form "by Cv4, Cx1.2" or "[IV, Theorem 53.1]".
- Searches for "sketch", "we omit", "left to the reader" in all six sources gave no omitted proof. (The two hits for "we omit" concern notation.) A word search does not prove completeness.
- In [I], Sections 11–20, I read three chapters completely (Gd2, Vu, An) and parts of five others. For the rest: NOT CHECKED.

| main statement | rests on | independent of companions? |
|---|---|---|
| [I] Theorem A, parts 1 to 3 | [I] Sections 2–6, 8, 11–20; [II]; [III]; [IV] | no |
| [I] Theorem A, part 4 (many futures) | [I] Theorem 7.2 "Smooth futures", given one smooth crossing patch | the multiplicity: yes. The existence of the patch: no |
| [I] Theorem B (incoming radiation) | Theorem A; [II] Theorems 16.2, 19.2 | no |
| [V] Theorems A, B | [V] Parts II–VI; [II]; [III]; [IV] | no |
| [VI] Theorem 10.1, Corollary 10.8 | [II] Theorems 2.1, 2.5, 14.1, 15.1; [III]; [IV]; [V] Section 4; [VI] Sections 4–9 and the "Core" sections | no |

The citations are not circular in the places that I checked: [II], [III], [IV] cite [I] only in introductions. [I] cites [V], [VI] only for context.

---

## 1. What I read

Six papers: 732 + 146 + 287 + 544 + 788 + 1024 = 3521 pages. I read a few percent.

| paper | read in the source | not read |
|---|---|---|
| repository | README; history.md and CONTENTS.md entries of December 31; lean/docs/390.md; `CosmicCensorship.lean` lines 560–740 (comparator statement) | reasoning_traces (no entry for family 390); the Lean proof modules |
| [I] | Section 1; Section 3 (causal reduction) without the end of parts 2 and 3; parts of Sections 2, 5, 9, 10; Section 6; Section 8; chapters Gd2, Vu, An; parts of Za, Ai, Al1, Al2, Am1, Am2 | R, X, A, C, most of V, L, I; the rest of G |
| [II] | statements of the main theorems; part of the proof of Theorem 2.5 | the proof of Theorem 14.1 (exterior stability) |
| [III] | introduction in part: Theorems "Focusing by vacuum waves" and "A visible ray" | all proofs |
| [IV] | introduction in part; Theorem 6.2 (statement); Proposition on rates; Theorem 61.2 (statement, first lemmas); Hypothesis "Periodic propagation" | everything else (almost the whole paper) |
| [V] | introduction; Theorem 3.1; interior criterion (10.1); interior reduction (15.1, statement); regeneration (79.1, statement); the start of the spectral exclusion; sharp threshold (statement) | proofs of 15.1, 79.1 |
| [VI] | introduction in part; Theorem 10.1 with Section 10.4 in full; Section 10.5 in full; statements of Section 21 | everything else |

---

## 2. The claim

### 2.1 Data (question 1)
- **Manifold:** Σ = ℝ³, one end, complete metric, smooth data, vacuum constraints for both parts (h,k), Λ = 0. No symmetry. [READ IN SOURCE: I, lines 219–245 and 2877–2885]
- **Mass:** future timelike ADM four-momentum. [V]: the basins meet every positive mass.
- **Topology:** open relative to the full smooth constraint set, in H^j_{1/2} × H^{j−1}_{3/2} with one finite, large j. [V] uses the stronger class of Christodoulou and Klainerman (weights 3/2, 5/2 after the mass is subtracted).
- The data are large. At small scales they contain gravitational waves of very short wavelength, prepared with very high accuracy. The open set is small in norm, but it is open.

### 2.2 Development (question 2)
[I], Theorem A (extracts) [READ IN SOURCE: lines 262–333]:
1. "\(M\) is past timelike and null geodesically complete. Every event in \(M\) lies in the chronological past of future null infinity." No closed weakly future-trapped surface. Null infinity is −∞ < u < U(θ), with U finite and continuous.
2. One null and one timelike geodesic end at finite parameter. The Kretschmann scalar is unbounded in both signs along each.
3. "One strongly causal smooth vacuum extension crosses \(H\setminus\gamma_*\), where \(\gamma_*\) is one generator."
4. 2^{ℵ₀} maximal smooth vacuum extensions, pairwise not conformally equivalent.

**So both things happen in one spacetime:**
- There is a singular end (the "tip") with curvature blowup, visible from infinity. The metric cannot be extended to the tip even continuously (chapter Gd2).
- From the tip a future Cauchy horizon H goes out to null infinity. H is a null cylinder ℝ × S². The metric is smooth at each point of H except possibly on one generator. H is not a horizon from a regular point, and it does not start at infinity. It is the boundary of the future of the tip.

**Which conjectures are contradicted:**
| formulation | contradicted, if correct? | place |
|---|---|---|
| WCC, Definition W (Christodoulou 1999, free domain) | yes | [VI] Corollary 10.8 |
| WCC, Definitions W′, W″ (per direction) | yes, in every direction, along every complete null ray | [I] Corollary 3.3; [II] Theorem 2.5; [VI] 10.1 |
| WCC as Bondi time | yes | [I], [V], [VI] |
| SCC, smooth, C², Lipschitz, and class X (continuous metric, L²_loc connection) | yes: a smooth extension belongs to each class | [I] Theorem A (3) |
| C⁰ formulation | yes, for the same reason | as above |
| "unbounded curvature is not visible" | yes | [I] Theorem A (1), (2) |

### 2.3 Lean statement
[READ IN SOURCE: `lean/ComparatorChallenges/CosmicCensorship.lean`, lines 690–740] For all large j there is a nonempty open set u of data such that the development is past complete, every event is seen from a complete null ray, `FiniteArrival`, `Singular` (t²·|Kretschmann| unbounded, null and timelike), and `SmoothExtension` hold.
- `FiniteArrival` is the per-direction test W′, not Definition W.
- It is not empty, since each event is seen from a complete null ray.
- The comparator file ends with `sorry`. This is its design: it is the challenge statement, and the proof is in other modules. I did not check those modules. See the separate run on the Lean part.
- **If the kernel check and the formal definitions are confirmed, the gaps that I could not exclude in the papers do not matter for W′ and for smooth SCC.** That check has more value than reading the papers.

### 2.4 Genericity (question 3)
- The bad set is open and nonempty in the topology of the campaign (0.1). A nonempty open set is not meagre in a Baire space, and its complement is not dense. So density and residual formulations both fail. This is [E2] 1.4 (a).
- No symmetry class, no characteristic data, no restricted perturbations. [V]: "no incoming waveform is held fixed during the fall."
- Paper [IV] is different. Its stability statement holds only "at fixed incoming profile and frame rates". **A reader who sees only [IV] would conclude that the result is restricted.** [I] and [V] claim to remove this restriction: the solution itself produces the incoming waves.

### 2.5 Check of Proposition 2 of M1_ATTACK
Steps 1 and 2 are right: 𝒪 ⊂ X_R is nonempty and open for suitable R, and Λ < ∞ on it. [INFERRED, same argument as 0.1 and 0.2] I did not check step 5 (the use of bound (R3) for the exact Schwarzschild end). It is needed only for the statement on (C_σ) ∧ M4′, not for the failure of WCC.

---

## 3. The decisive steps (question 5)

### 3.1 Three statements carry the result
| no. | statement | place | status here |
|---|---|---|---|
| S1 | **A stable collapsing interior that makes its own waves.** There is a discretely self-similar vacuum interior, and the free nonlinear evolution of every datum in a small open ball follows it (or follows a slowly changing sequence of such interiors) to infinite depth | [I] Proposition 5.1 and chapters C, V; [V] Theorems 10.1, 15.1, 79.1; both use [III], [IV] | partly read; **not verified** |
| S2 | **The outgoing horizon is regular and reaches null infinity.** Vacuum continuation through the entire horizon, smooth off one generator, and a stable exterior with a finite last cut | [I] Proposition 2.1, Lemma 20.7, chapters Ai–Am; [II] Theorem 14.1 | partly read; **not verified** |
| S3 | **The region before H is the maximal development, all of it is visible, and Definition W fails** | [I] Theorem 3.1, chapters Gd2, An; [VI] Corollary 10.8 | read; no gap found |

### 3.2 S3: checked
- *Maximality.* A larger Cauchy development has a timelike geodesic with a first exit point q. The tip is excluded, and infinity is excluded (infinite proper time). If the geodesic tends to a point of H, all late curvature peaks lie in one compact causal diamond of the larger development. This contradicts unbounded curvature. The argument is short, and I agree with it. It explains why a smooth point of H is still not in the development.
- *Exclusion of the tip.* The proof compares the volume of a causal diamond with the flat value. A trace-free tidal field gives a strict excess, by convexity of the positive part. I followed the computation and found no error. It is not needed for WCC.
- *Corollary 10.8.* Let y be the incoming optical function, y → 0 at spatial infinity, and let u = −1 on H. If D contains a large ball, take the point of Σ∖D where y is largest. The incoming generator from this point stays on the front, because y decreases strictly along timelike curves. Its length after the outgoing front is at most C(−1 − min_B u), and this bound does not depend on D. For bounded D a second argument (absence of conjugate points, square-integral bound of the optical matrix) is used. I followed both.
- The flat example in [VI] Section 10.5 is right: I recomputed the meeting time t = (d²−1+|w|²)/(2(d+1)). It shows that finite Bondi time alone does not imply failure of Definition W. So the papers treat this point with care.

**S3 is correct if S1 and S2 are correct.** [INFERRED]

### 3.3 S1: the mechanism, and where an error would be
The steps, as the papers state them:
1. *Effective matter.* High-frequency vacuum waves act on average as a gas of massless particles ([III]). So one first designs a self-similar solution with such a gas and then replaces the gas by waves.
2. *High frequencies.* On the critical null ray of the past cone a wave loses spatial frequency at a small rate κ > 0. At Sobolev order j the transport factor per unit log scale is exp(1 − (j−½)κ). So all orders j > ½ + 1/κ decay. The essential spectral radius is below 1 for data that are smooth enough.
3. *Low frequencies.* Finitely many growing or neutral modes can remain. They are removed by feedback: a change of the metric changes the phases of waves that meet at a focus, and this changes the outgoing power with a chosen sign ([IV], Theorem 61.2).
4. *Self-production.* At infinite depth the incoming waves cannot be prescribed in smooth data. So interactions of other waves in the same solution must produce them, with errors that contract ([I] chapters C, V; [V] Part V).
5. *Nonlinear closure.* The linear bound loses a fixed power of the wavelength. The exponent of this loss does not depend on the length of the time block, so a longer block absorbs it. Then a bootstrap closes.

I read step 5 in full ([I] chapter Vu). The order of the constants is consistent: the loss exponent D₂ is fixed before the block length H, and the power Q is fixed after D₁. I found no error. It uses as inputs the response estimate (Vc3), the high-frequency contraction (Cv4), and the nonlinear calculus (Cx1). These were not read.

**Steps 3 and 4 are the decisive ones, and I did not verify them.** A hidden growing mode, or a sign error in the feedback, would be there. Exact places for a next reader:
- [V] Theorem 79.1 (2): no Floquet mode with |ζ| ≥ 1. Its proof restricts modes to carrier phases ([V] Theorem 65.2) and then shows contraction.
- [IV] Theorem 61.2 (controller) and Theorem 67.3 (sign and size of the localized gain).
- [I] chapter Vc3: uniform exponent in the response estimate.

[V] and [I] give two different constructions of S1. Both use [III] and [IV], so they are not independent.

### 3.4 S2
I read the repair across the horizon in part ([I] Al). The idea: the auxiliary stress is supported strictly behind H, so the region before H is vacuum by domain of dependence. This is right as an argument. Infinitely many corrections are then needed behind H, with widths that decrease geometrically. I did not check their sum. [II] Theorem 14.1 is an exterior stability theorem at weak decay. Statement read, proof NOT CHECKED. It is close to known theorems (stability of a region up to one outgoing cone). Of the three statements it has the nearest published analogs.

**An error in S2 that concerns only the region behind H affects SCC, not WCC.** [INFERRED] For WCC one needs the region before H and the finite last cut.

### 3.5 Hidden restrictions
None found in the statements. Limits that the papers state themselves:
- smoothness at one generator γ_* is open;
- the open set may depend on the finite order r;
- the reference geometries have high finite regularity; the data and their developments are smooth;
- [V], [VI] Theorem 10.1: extension of finite regularity only. The smooth extension is in [I] and, hidden in a black hole, in [VI] Section 21.

### 3.6 Production and review
- README [READ IN SOURCE]: the repository contains manuscripts "produced by an unnamed internal OpenAI model". "Some of the unformalized results could have issues." The manuscripts are "a form of raw research data, rather than polished academic papers".
- The papers name OpenAI as the author. I found no statement in the papers on human review.
- history.md: on October 7 three manuscripts of the collection were withdrawn because of a sign error, and 14 were revised. So errors in this collection occur, and they are of the type that could occur in step 3 above. No correction is listed for family 390.

---

## 4. Consistency with known results (question 4)

| known result | reconciled? | how |
|---|---|---|
| Christodoulou, spherical scalar field: naked singularities are unstable | yes | His perturbations have bounded variation, that is, low regularity. [V]: below the threshold order, "rough data can grow". Above it they decay. The papers cite this explicitly and also cite stability in Hölder spaces inside spherical symmetry |
| blueshift | yes | It is present. At high Sobolev order the decay from derivatives is larger than the growth: 1 − (j−½)κ < 0 for large j |
| stability of Minkowski space | yes | the data are far from flat data |
| stability of Kerr | yes | the data are not near Kerr. In [VI], for strong pulses (b > C), the exterior settles to Kerr and null infinity is complete |
| family 264, local SCC near two-ended Kerr | yes | a different open set. The papers do not discuss it (word search) |
| LIT.md 7.4 | **no conflict, and the premise needs a correction** | 7.4 is the campaign's own candidate statement. It is not a claim of the earlier preprints. It says that *some* open set is good. The new claim says that *some other* open set is bad. Both can be true. [VI] with b > C claims the first half of 7.4 (black hole, complete null infinity, settling to Kerr) |
| the general expectation | contradicted | that is the claim |

**Comparison with the campaign's linear framework.**
- [E2] line 343: the essential growth rate at order k is ω(k) = 1 − (k−½)(1−κ̄), with mean blueshift κ̄. The rate of the papers is 1 − (j−½)κ. So **the formulas are the same, with κ = 1 − κ̄.** [INFERRED] The two derivations did not use each other.
- The threshold of the papers, j_c = ½ + 1/κ = (ν−1)/(ν−2), equals 3/2 + κ̄/(1−κ̄). The campaign's border for exterior changes is the order κ̄/(1−κ̄) of the first derivative ([E2] 2.1 (c)). The shift 3/2 is one derivative plus the Sobolev loss ½. I checked the algebra for three values.
- In the papers κ is very small (below 10^{−4} in [IV]), so κ̄ is just below 1. The campaign has studied homothetic vertices with rates up to 0.828. The new geometries lie far outside that range. They are discretely self-similar, they have finite regularity at the past cone, and they are filled with short waves. So EXACT_CATALOGUE.md and [E2] 3.5 (a) do not cover them, and there is no contradiction.
- [E2] 2.1 (c) says that smooth exterior changes above the border do not trap near the cone. [E2] 6.10 (c) says the same for the known rates. **So the campaign's reviewed results already show that blueshift alone does not exclude this scenario for smooth data.** The exclusion had to come from a growing smooth mode. The papers claim to remove all such modes. [E2] 3.1 says that this occurs for another matter model.
- [E2] 3.10: the exit theorem needs N > m growing modes. The claimed solutions have none, so it does not apply.
- [T4]: M4′ says that no stable limit set of unenclosed towers exists. [V] Theorem A claims exactly such a limit set, at high regularity. So the claim, if right, refutes M4′ directly, as M1_ATTACK says. [INFERRED; conditions (T2), (T3) not checked]

---

## 5. Verdict (question 6)

**(a) What is claimed.** An open set of smooth, asymptotically flat vacuum data on ℝ³, without symmetry, forms a stable singularity that is visible from all of infinity. Null infinity is incomplete in every direction. The maximal development has many smooth vacuum extensions through a Cauchy horizon.

**(b) Does it contradict WCC and SCC in the campaign's formulation?** **Yes, both, if correct.**
- WCC, Definition W: by [VI] Corollary 10.8, on the open set of [VI] Theorem 10.1.
- WCC, Definitions W′ and W″: by [I], [V], [VI].
- SCC, class X: by [I] Theorem A.
- It does not depend on the choice of topology (0.1).

**(c) Confidence, in relative order.** From the most to the least supported:
1. The statements are what M1_ATTACK reported. (Read directly.)
2. S3: the conclusion follows from the construction. (Proofs read, no gap found.)
3. The mechanism is consistent with the theorems of Section 4 and with the campaign's own threshold formula. (Checked.)
4. S2, the part for WCC. (Statement read. It has analogs in the literature.)
5. S2, the part for SCC. (Proof read in part.)
6. S1, above all the absence of growing modes and the self-production of the waves. (Mostly not read.)

I judge "correct in the main statement" to be more plausible than "wrong for a simple reason". Reasons for:
- no simple error found;
- the known obstructions are treated explicitly and correctly;
- the threshold agrees with an independent computation;
- a formal statement of the headline exists that is not empty.

Reasons against:
- 3521 pages, two days old, no human review found;
- the decisive part needs hundreds of ordered constants;
- the same collection has withdrawn papers because of a sign error.

**The papers alone do not establish the claim at the level [A] or [B] of [E2].** The main additional evidence would be the Lean proof.

**(d) Next steps.**

| case | action |
|---|---|
| now | Stop work that assumes WCC or SCC. Mark [E2] 6.1 (a) as "claimed counterexamples exist, [VI] Section 21". Mark M4′ and (C_σ) as "contradicted by a preprint claim". Correct the description of LIT.md 7.4 as in Section 4. I did not edit these files |
| first check | The Lean part: kernel result, axioms, and the meaning of the definitions (open set, maximal development, vacuum, `FiniteArrival`, `SmoothExtension`) |
| Lean confirmed, definitions right | The conjectures in the form W′ and smooth SCC are false. Change the goal. Possible statements: WCC and SCC near Kerr and near Minkowski (not affected); the good open set of LIT.md 7.4; a formal proof of Corollary 10.8, which is short and seems to have no Lean version; a description of the boundary between good and bad data |
| Lean not confirmed, or definitions wrong | Read S1 at the three places of Section 3.3. Start with the sign of the feedback gain in [IV] and [V] Theorem 79.1 (2) |
| error found in S1 | The open set is lost, since stability is lost. Visible vacuum singularities of finite codimension could remain. The campaign's chain is then active again. M4′ must still be proved against this mechanism, so the mechanism stays the main test case |
| error found only in S2 behind H | WCC still fails. SCC is open again for these data |

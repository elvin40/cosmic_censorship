# Referee report on CSIGMA_ATTACK.md (2027-01-01)

**Link to WCC/SCC:** the chains for WCC and SCC assume (C_σ), a critical estimate along nested slices near a collapse tip. CSIGMA_ATTACK claims a sharp linear version in vacuum: at homothetic vacuum vertices with regular center, the linear (C_σ) holds for data of class H^{2+σ}, modulo finitely many smooth modes, if σ ≥ 0 and σ > σ_c = κ̄/(1−κ̄)−½. A reviewed result gives failure below σ_c.

**Overall result: Theorem 2 holds. The ledger may record it at level [B], for the linear equation on a fixed vertex.** It is not new in this project: REVIEW_VACUUM_BRIDGE signed the same statement as Theorem S2. Entry 5.9 (a) was not updated. Two other claims fail as worded: "no weaker statement can replace (C_σ)", and "the dichotomy says nothing on (C_σ)".
**Implication:** the regularity threshold of the linear estimate is known for every σ except σ = σ_c. For WCC, a restricted form of (C_σ) that is formally weaker is sufficient (Section 3.2). (C_σ) itself stays open and no assumed statement is removed.
**Verdict: good for the linear theory, neutral for the conjectures.**

One referee (AI), one session. The referee did not write CSIGMA_ATTACK. Repairs and new statements here have one reader.
Scripts and logs: `review_csigma_attack/` (`modes.py`, `gauge.py`, `algebra.py`). The author's `checks.py` was rerun; its output is identical to `checks.log`.
Marks: **[read]** checked by reading or by derivation on paper; **[comp]** checked by computation; **[not checked]**.
[CA] = CSIGMA_ATTACK, [VB] = VACUUM_BRIDGE, [RVB] = REVIEW_VACUUM_BRIDGE, [RC] = REVIEW_CLAIMED, [Lin] = CSIGMA_LINEAR.

## 0. Verdicts

| no. in [CA] | item | verdict | how |
|---|---|---|---|
| 0.1 | Theorem 1 (i), (ii), (iv), (v): logical form | **holds**, given that E and the sets Z_c are of the stated closed type | read |
| 0.2 | Theorem 1 (iii) | **holds** for the target "E is meagre" (Theorem L) | read |
| 0.2 | "No weaker statement can replace (C_σ) if M4′ is kept" | **fails as worded**, for two reasons (3.2) | read |
| 0.3 | Theorem 2, sharp linear threshold | **holds** | read, comp |
| 0.3 | "The ledger had left the range undecided" | true for entry 5.9 (a), but the range was decided in [VB] 1.4 and [RVB] S2 | read |
| 2.3 | "Exact consistency" (waves that depend on (t,x₃) only) | **fails as a check of σ_c** (1.6) | read, comp |
| 0.4 | No single order propagates at all known vertices | holds, for a fixed norm in the linear theory | read, comp |
| 0.5 | Proposition 3; "the dichotomy implies M4′" | holds | read |
| 0.5 | "It says nothing on (C_σ)" | **fails as worded** when the strength is a flux (3.3) | read |
| 0.6 | Kasner (−1,2,2)/3 has constant strength, t²\|E\| = 0.544 | number holds (√24/9); the statement on sections of N is quoted from the ledger | comp / not checked |
| 0.7 | Proposition 4 | holds | read |
| 0.8 | Proposition 5, wave maps | **holds** for the slices t = const; for free slices one step must be added (3.4) | text opened |
| 0.9 | Proposition 6 | **holds** | text opened |
| 0.10 | (M) | open, as stated; its equivalence is with σ = 1 and not with "σ ≤ k−2" (3.6) | read |
| 2.4 items 3, 4 | compact invariant sets; nonlinear order k₀ = 6 | outlines, **not signed** | not checked |

---

## 1. Theorem 2, line by line

### 1.1 Setting
Coordinates (τ,y), ∂_τ = −K, powers of e^τ removed, coefficients independent of τ. The slices are spacelike; ∂_τ is spacelike outside P and null on N. Hypotheses: metric smooth on a neighborhood of P̄∖O (so across N), (H1), (H2). k = 2+σ ≥ 2.

### 1.2 The system for the curvature [read]
Let W_abcd = δ(Rm_abcd), indices down. In vacuum, with δRic = 0:
- (1) ∇_[eW_ab]cd = δΓ\*Rm = (∇h)\*Rm.
- (2) ∇^aW_abcd = h\*∇Rm+(∇h)\*Rm.
- (3) g^{ac}W_abcd = h^{ac}Rm_abcd.
- (4) □W = Rm\*W+h\*∇²Rm+∇h\*∇Rm+∇²h\*Rm.

**Count of orders.** h ∈ E_k gives W ∈ H^{k−2}×H^{k−3}.

| relation | order as an operator on W | right side | needed | margin |
|---|---|---|---|---|
| (4), source | – | norm in H^{k−3} ≤ C‖h‖_{k−1} | H^{k−3} | one order |
| (1), (2) | 1 | norm in H^{k−3} ≤ C‖h‖_{k−2} | H^{k−3} | two orders |
| (3) | 0 | norm in H^{k−2} ≤ C‖h‖_{k−2} | H^{k−2} | two orders |
| separation errors, from the half-wave calculus | – | ≤ C‖W‖ one order lower ≤ C‖h‖_{k−1} | | one order |

So the gain in (2.4) is exactly one order, and it comes from the calculus errors and not from the right sides. **The count in step 2 is correct.**

### 1.3 Separation of the two half-waves [read, comp]
Let B(λ,η) be the symbol of (1) or (2). Up to lower order, B(λ₊,η)U₊+B(λ₋,η)U₋ = F, and ∂_τ gives λ₊B(λ₊,η)U₊+λ₋B(λ₋,η)U₋ = F₁. So
 B(λ_±,η)U_± = ±(F₁−λ_∓F)/(λ₊−λ₋).
F₁ has one more derivative than F, and the division by λ₊−λ₋ (degree 1) removes it. The trace (3) is treated in the same way. Three facts are needed:
1. λ₊−λ₋ ≥ c|η| on the compact section. This holds since dτ is timelike. It does not use that ∂_τ is timelike. At the conormal of N one root is 0. This is harmless, because no step divides by λ_±.
2. The symbol has constant rank at both roots. Lemma 1 (b), rederived: p∧W = 0 and the pair symmetry give W = 𝒦_pa (dimension 6); p^aW = 0 gives a(p,·) ∥ p (3); the trace gives tr a = 0 (2). `algebra.log` item 1: rank 18 on the 20-dimensional space for both roots, on random metrics with ∂_τ timelike or spacelike, and with ∂_τ null.
3. So 1−P_± = MZ_± with M smooth and homogeneous, degree −1 for (1), (2) and 0 for (3).

**Step 2 holds.** This was the first place that the author flagged.

### 1.4 Transport, weights, and energy [read, comp]
- The leading amplitude of W is 𝒦_pa with a parallel, up to the scalar factor of geometric optics. A change e_A → e_A+c_Ap does not change W. So |W| in the invariant frame is (const)·ω²|a|, and the flow acts on 𝒫 as (scalar)×(isometry). **The two polarizations have the same factor, and no boost occurs.**
- (sω)^{2(k−2)}|s²W|² = (sω)^{2k}|a|², and |a|²ω·vol = const with dy = s^{−3}vol. The factor is s^{−2}(sω)^{2k−1}. The rate is 1+(k−½)r. Rederived.
- Only an additive cocycle occurs, so the averaged weight of [RC] 1.1 exists for each γ′ > γ. The coupling of 1−P_± into P_± is of order zero and is multiplied by (2.4). The energy inequality holds. The constant C₀ does not depend on T, because f, χ, and P_± are fixed before T.
- For 2 ≤ k < 3 the source space H^{k−3} has negative order ≥ −1. With smooth coefficients this is permitted.

**Steps 3 and 4 hold.**

### 1.5 The gauge step [read, comp]
This was the second place that the author flagged.
1. *Algebra.* For null p and timelike u, h ↦ Y(h) with (h−p⊙Y)(u,·) = 0 is a smooth symbol of degree −1, since p·u ≠ 0. Contract W = 𝒦_ph twice with u: three terms vanish for h−p⊙Y, and h−p⊙Y = −(p·u)^{−2}W(u,·,u,·).
2. *Order.* h_± ∈ H^k gives Y_± ∈ H^{k+1}, and L_Yg ∈ E_k. Since □Y = 0 and Ric = 0, L_Yg is in wave gauge, so it is in 𝒢_k.
3. *Constant.* The construction uses h(T) on one slice and symbols on the compact cosphere bundle of Σ. T does not occur. The lower-order term C₀‖h(T)‖_{k−½} is bounded by C(T)‖h(0)‖_{k−½}, and this term is compact. So "a constant that does not depend on the time step" is correct **for the principal part**. The compact part has a constant C(T), and this is sufficient for the essential radius.
4. *Why the loss 2|κ| disappears.* In the metric estimate the component p⊙ξ is carried through the whole time step and is amplified by the boost. Here it is never estimated along the flow. It is recomputed from h(T) at the end and removed.
5. *Test* (`gauge.log`): exact solutions of the linearized Einstein equations on three Kasner vertices, both polarizations, two directions, log time 4. The distance of the data (h,k) to the pure gauge data, divided by the curvature norm, is 2.2360 to 2.2361 at every stage (√5, the value for a plane wave). Without removal of gauge the same ratio grows up to 20.6.

Steps 6 to 8 hold. Remarks:
- *Step 7.* Smooth representatives of the modes follow if k′ is so large that the older wave gauge bound is negative ([RVB] 1.5). [CA] refers to [Lin] Proposition 3, which has this hypothesis.
- *Step 8.* h_j must be evolved to stage j+1 before the subtraction. S(T) is bounded on E_k, so the bound holds.
- 𝒰 contains also neutral modes and slowly decaying modes. So "component in 𝒰 zero" is sufficient for the linear (C_σ), and not necessary. [CA] says "if", which is correct.

### 1.6 Consistency with ω(k) [read, comp]
ω(2+σ) = 1−(σ+3/2)(1−κ̄) is strictly decreasing in σ and is 0 exactly at σ = κ̄/(1−κ̄)−½ = σ_c. The chain needs bounded norms, that is the value 0.

| vertex | κ̄ | σ_c | ω at σ_c−½, σ_c, σ_c+½ |
|---|---|---|---|
| Kasner (−1,2,2)/3 | 2/3 | **3/2** | **+1/6 (σ = 1), 0, −1/6 (σ = 2)** |
| Kasner u = 2 | 6/7 | 11/2 | +1/14, 0, −1/14 |
| Kasner u = 3 | 12/13 | 23/2 | +1/26, 0, −1/26 |
| F(1, 0.3) | 0.68005 | 1.625 | roots of CSIGMA_NEAR (3.1) recomputed |
| F(1,c), c/c\* = 0.9 | 0.78236 | 3.095 (3.10 in [CA] is a rounding error) | the same |

So σ = 2 propagates at Kasner (−1,2,2)/3, and σ = 1 does not. **The algebra holds.**

**Error in "Exact consistency".** The polarized metric with ψ(t,x₃) is exact, and the equation for ψ is the scalar equation. But solutions that do not depend on x₁, x₂ have |ψ| ~ T^{−1/2}, T = conformal time, and their normalized norm has the rate −(k−1)(1−κ̄), not 1−(k−½)(1−κ̄). At κ̄ = 2/3 it is −2/3 at k = 3, where the general rate is +1/6 (`algebra.log` item 3). These waves are bounded for all k > 1. They do not see σ_c, because the growth needs concentration in x₁, x₂ too. **Delete this remark as a check.** The theorem does not use it.

### 1.7 Comparison with the earlier proof
[VB] Theorem 1 estimates the metric with the projection to trace-free tensors on p^⊥/p. [CA] estimates the curvature and then the gauge. The two arguments share the weight lemma, the cutoffs, the closed gauge range, and the right inverse of [RC], and the whole lower bound ([RC] 2.4). [CA] does not list [VB] among its sources, but it read ESTABLISHED_2 in part, and that file contains ω(k). **So I do not propose level [A].** [VB] gives more: every real k, equality of the essential rate, and echoing vertices.

---

## 2. Tests on explicit solutions

### 2.1 Method
`modes.py` integrates the complete linearized vacuum equations for one Fourier mode on a diagonal background (synchronous gauge, initial constraints solved, N = 1000). It does not use geometric optics. It then computes the norm of the electric curvature, normalized as in H^{k−2}. For waves that depend on all variables the solution is not elementary, so this replaces a closed form. On flat space the modes are plane waves.

### 2.2 Results [comp]

| background, direction | polarizations | k = 3 (σ = 1) | k = 3.4 (σ = 1.4) | k = 3.6 (σ = 1.6) | k = 4 (σ = 2) |
|---|---|---|---|---|---|
| Kasner (−1,2,2)/3, toward the equator of N, two directions | both | +0.1667 | +0.0333 to +0.0334 | −0.0333 | −0.1666 to −0.1667 |
| formula | | +0.1667 | +0.0333 | −0.0333 | −0.1667 |
| the same, pole direction (κ = −1/3) | both | −2.3315 (formula −2.3333) | | | −3.6649 (−3.6667) |

- Kasner golden ratio and u = 3: agreement within 10⁻⁴, with the mean κ of the time window.
- *Flat space* (κ = 0, scale s = remaining time): rate 3/2−k. Measured +0.1000 at k = 1.4 and −0.1000 at k = 1.6. The formula gives the threshold k = 3/2, σ_c = −½. Flat space is not a vertex of the theorem; it is a check of the formula.
- Constraint violation is ≤ 2·10⁻⁹ in relative size.

### 2.3 Uniform bound or not
One smooth packet always decays at last: when the rescaled region becomes narrower than the packet, growth stops. The estimate fails through the supremum over packets. Packets of unit norm in H^k at t = 1, frequency N, width N^{−1/2}, centered on a ray of N, norm restricted to a box that contains P̄:

| σ | growth of the supremum over all stages, as a power of N, N = 10⁴ to 10²⁴ |
|---|---|
| 1 | N^{0.0625} |
| 1.4 | N^{0.0125} |
| 1.6 | no growth |
| 2 | no growth |

The exponent is (3/8)·max(ω,0). This part uses the amplitude law that 2.2 verified and a Gaussian formula for the width. It is not a direct integration. For σ = 1 and 1.4 no uniform bound exists, so by Banach–Steinhaus some data of class H^{2+σ} have unbounded norms. This agrees with the claim on both sides of 3/2.

---

## 3. Logical statements

### 3.1 The equivalence, Theorem 1 (i), (ii)
**Holds.** E is a countable union of closed sets, so E∩𝒪 is nonmeagre exactly if int E∩𝒪 ≠ ∅. The same holds for E_t = ∪Z_c (Lean: `badTower_eq`, `isClosed_project`, read). Wording to use: *(C_σ) holds if and only if each nonempty open set 𝒪, **all of whose data have an unenclosed near end**, contains a nonempty open 𝒪′ and there is one c = (𝐩,β,l,m) such that every datum of 𝒪′ has an unenclosed tower with the parameters c.* "The same parameters" includes the start box and the two numbers of unenclosedness. If int E = ∅, both sides are true. The inputs (Baire space, E closed type, compactness of the tower space) are quoted from the project and were not checked again.

### 3.2 "No weaker statement can replace (C_σ)"
Lean text read: `CSigma`, `proposition4`, `theoremL`, `m1'_iff`, `weak_censorship`, `M4Exit`, `exit_univ_iff`. No build.
1. Theorem 1 (iii) is correct propositional logic: S ∧ L_t ⇒ L is the same as S ⇒ (L_t ⇒ L), and L_t ⇒ L is (C_σ)_X.
2. **First defect.** (C_σ)_X is itself formally weaker than (C_σ), and it is sufficient. [CA] 1.1 says this. So the sentence must name (C_σ)_X.
3. **Second defect.** The target in (iii) is Theorem L ("E is meagre"). The WCC chain has another target: complete null infinity for generic data. For this target a weaker statement is sufficient:

> **Proposition R [new, one reader].** *Let (C_σ)_Λ be: for each nonempty open 𝒪 ⊂ X_R on which Λ_R ≤ m for some R, m: if E∩𝒪 is nonmeagre, then E_t∩𝒪 is nonmeagre. Then M1′, (C_σ)_Λ, M4′ imply that data with complete null infinity are residual. Moreover M1′ ∧ (C_σ)_Λ ∧ L_t ⇔ (WCC for generic data) ∧ L_t.*

*Proof.* Let 𝒪 be nonempty and open with Λ_R ≤ m. M1′ gives E∩𝒪 nonmeagre. (C_σ)_Λ gives E_t∩𝒪 nonmeagre. M4′ gives L_t, a contradiction. So no such 𝒪 exists, and `complete_residual_of_no_open` applies. Conversely, if complete data are residual in the Baire space X_R, no such 𝒪 exists, and M1′ and (C_σ)_Λ are true without content. ∎
*Strictly weaker in the abstract setting:* let Λ ≡ ∞, let every datum have one unenclosed end, and let there be no tower. Then (C_σ)_Λ holds and (C_σ)_X fails.
- *What this gives.* The excess noted in ledger 1.6 (b), that the three statements together imply more than WCC, is smaller: only L_t remains beyond WCC. The analytic problem for an end is unchanged.
- *Not done:* the Lean form, and the same question for the SCC chain.

### 3.3 The dichotomy and M4′
- Proposition 3 holds: 𝒟_n is compact, {‖Rm‖_{L²} ≥ 1/m} is closed and has no flat element, and decay is excluded along a tower. So the dichotomy for all towers gives E_t = ∅, and then M4′ holds. "Trapped" must mean "enclosed" in the sense of TOP_DOWN_4 Definition 2, with scales tending to 0.
- **The sentence "It says nothing on (C_σ), because its hypothesis Φ ≤ C is the conclusion of (C_σ)" fails for a flux.** By Proposition 4 (i) of the same file, a bounded flux does not bound the norm in (T1). So the class {c ≤ Φ ≤ C at infinitely many scales} can contain ends without a tower. A dichotomy for this class would exclude unenclosed ends in it too. It would reduce (C_σ) to unenclosed ends for which at late scales Φ is not in any interval [c,C].
- *Correct wording:* "Restricted to towers, the dichotomy implies M4′ and gives nothing on (C_σ). For all near ends with moderate flux it is a stronger statement. It implies M4′ and also excludes the ends with moderate flux that have no tower."

### 3.4 Wave maps: Raphaël–Rodnianski, 0911.0692 (TeX opened)
- *Theorem used.* "Stable blow up dynamics of co-rotational Wave Maps and Yang-Mills", k ≥ 1: *"There exists a set 𝒪 of initial data which is open in ℋ_a² … For all (u₀,v₀) ∈ 𝒪, the corresponding solution … blows up in finite time"*, *"u(t,λ(t)y) → Q in H¹_{r,loc} as t → T"*, rates as quoted in [CA], and λ(t)/(T−t) → 0. **The quotations are correct.** The rate is faster than self-similar.
- *Smooth data.* The comment after the theorem says: *"The open set 𝒪 … contains an open subset of C^∞ data coinciding with Q for all sufficiently large values of r ≥ R."* This supports the last step of Proposition 5. The proof in [CA] does not quote it and should.
- *Proof of Proposition 5.* H^σ ⊂ L^q, q = 2/(1−σ), on the disc, and Hölder's inequality give energy ≤ Cρ^{2σ} in |y| ≤ ρ. Correct. The energy of Q in |y| ≤ R is positive. Contradiction.
- *Is it a counterexample to the analog of (C_σ) as defined?* Yes for the norm: critical order plus σ. Two points must be stated.
 1. (C_σ) permits **every** choice of nested slices. Proposition 5 treats t = T−s_j only. *Repair (outline):* (T2), (T3) force c s_j ≤ T−t_j ≤ Cs_j at the axis, so λ/s_j → 0 on any permitted slices. A slice with bounded C¹ geometry at scale s_j is close to a uniformly spacelike plane at scale λ. Since λ_t → 0 and the convergence to Q holds in energy (formula for the excess in part (ii) of the theorem), the energy of the solution on this plane in a ball of radius Rλ tends to the energy of Q there, which is positive.
 2. The open set is open **in the corotational class only**. The paper says "stable (in a fixed co-rotational class)". [CA] has this in its scope line. The ledger must have it too.
- **It may enter Section 9 of the ledger as a control for (C_σ)**, with these two points.

### 3.5 Anderson, gr-qc/0001091 (TeX opened)
- Theorem 0.1: *"Let (M,g) be a geodesically complete, chronological, stationary vacuum space-time. Then (M,g) is the flat (i.e. empty) Minkowski space (ℝ⁴,η), or a quotient of Minkowski space by a discrete group Γ of isometries of ℝ³, commuting with G."* No asymptotic condition. "Stationary" means a one-parameter group G ≈ ℝ of isometries with timelike orbits. **[CA] quotes it correctly**, and its hypotheses are those of Proposition 6: a complete timelike Killing field on a chronological spacetime has no closed orbit, so it generates such a group.
- |Rm| = 1 at the base point passes to a C² limit. The limit is a C² vacuum metric; with a timelike Killing field it is analytic in suitable coordinates, so the smoothness assumed by Anderson is no restriction. **Proposition 6 holds.** It excludes only complete limits that are stationary everywhere, with C² convergence.

### 3.6 Statement (M)
(M) permits a k that depends on x, with k ≥ 3. So (M) implies (C_σ) for σ = 1, and (C_1) implies (M) with k = 3. "Equivalent to (C_σ) with σ ≤ k−2" must read "equivalent to (C_1); the form with one fixed k is equivalent to (C_{k−2})".

---

## 4. Ledger

**May Theorem 2 be recorded at level [B]? Yes.** Two written proofs of the upper bound exist, each with a check ([VB] with [RVB]; [CA] with this report). The lower bound is [RC] 2.4, rechecked in [RVB].

**Exact wording for 5.9 (a):**
> **Linear critical estimate.** *Let g be a nonflat homothetic vacuum vertex with regular center, smooth on a neighborhood of P̄∖O (so across the past cone), with (H1) and (H2); κ̄ = 1−ϱ < 1, where −ϱ is the maximal mean of d log(sω)/dτ. For the linearized vacuum equations on this fixed background: each solution with data in H^{2+σ}×H^{1+σ}, σ ≥ 0, σ > σ_c = κ̄/(1−κ̄)−½, is the sum of a gauge part, a finite sum of smooth modes, and a part that decays like s^δ in the rescaled norm of H^{2+σ}×H^{1+σ}. For σ < σ_c the bound fails, modulo gauge, on every closed subspace of finite codimension. The case σ = σ_c is undecided. σ_c = 3/2 at Kasner (−1,2,2)/3 and every g_ε; σ_c = u+u²−½ at the Kasner vertex with parameter u. So at Kasner (−1,2,2)/3 the order σ = 2 propagates and σ = 1 does not. If a growing mode modulo gauge exists (Kasner (−1,2,2)/3 has three), the bound is false for an open dense set of linear data. The statement does not prove (C_σ) for any new end.*
> Level [B]. Sources: VACUUM_BRIDGE 1, REVIEW_VACUUM_BRIDGE (S2); CSIGMA_ATTACK Theorem 2, REVIEW_CSIGMA_ATTACK; REVIEW_CLAIMED 2.4 for the failure.

Delete the sentence "Orders between σ_c and the order k\*−2 of the proof are undecided".

**Other entries.**

| statement | level |
|---|---|
| Theorem 1 (i), (ii), (iv), (v), wording of 3.1 | [B], given the closedness inputs 1.6 |
| (iii): "(C_σ)_X is the weakest statement that gives Theorem L together with M4′" | [B] |
| Proposition R (3.2) | [C], new here |
| Propositions 3, 4, 6, with 3.3 | [B] |
| Proposition 5, slices t = const, corotational class | [B]; free slices: outline |
| "No fixed order propagates at all known vertices" (linear theory) | [B] |

**Must not enter:** "no weaker statement can replace (C_σ)"; "the dichotomy says nothing on (C_σ)"; "Exact consistency" as a check of σ_c; the nonlinear order k₀ = 6 (outline; the ledger keeps k₀ = 8); any sentence that calls Theorem 2 a case of the nonlinear (C_σ).

**Corrections required in [CA]:** 0.2, 0.3 (credit to [VB], [RVB]), 0.5, 2.3 "Exact consistency", 2.4 (3.10 → 3.09), 4.1 (quotation on smooth data, free slices), 5 (equivalence of (M)).

---

## 5. Limits of this report
- **Checked by derivation:** Lemma 1, relations (1) to (4), all steps of 2.3, Theorem 1, Propositions 3 to 6.
- **Checked by computation:** rates on three Kasner vertices and on flat space, the gauge estimate, the rank of the Bianchi symbol, thresholds at five vertices.
- **Not checked:** the texts of [RC] 1.1 to 1.3 and 2.2 to 2.4 beyond the lines used; closedness of E and Z_c; (H1), (H2) for F(ε,c); the catalogue tables in [CA] 3.2 and 5 except the numbers named above; An–Luk 1409.6270; Nussbaum's formula (quoted with text in [RVB]); the proof of the theorem of Raphaël–Rodnianski and of Anderson's theorem.
- **Where this report is most likely wrong:** (a) 1.3, the calculus near the moving cutoff, where I rely on [RC] 1.2; (b) the outline for free slices in 3.4; (c) the numerical tests are on Kasner only, so they do not test a vertex without the three translations.
- No search for prior work was made. **No claim of novelty.** Each script ran in less than a minute. No existing file was changed. No git command and no Lean build was run.

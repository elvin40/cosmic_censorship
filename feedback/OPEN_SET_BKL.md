# Open sets of oscillating vacuum data without symmetry: what follows for continuous extensions, and what does not (2026-12-31)

One author (AI), one session, no second reader. [P] = hexagon:2612.10818v2, "Stability of BKL oscillations in vacuum without symmetry" (1798 pages, declared as primarily AI-generated, not refereed). The text was fetched and opened in this run. I read the statements named below, Sections 74, 81, 82, 84 closely, and Sections 24, 31, 61, 75, 83, 91, 118, 130, 289, 404, 408 in part. I did not check its long estimates.

> **Correction (2027-01-01).** Proposition 6 is not correct as stated: an admissible block over O does not give a good label in O. See `OPEN_SET_GLUING.md`, result 4, for the counterexample and the extra condition. The heuristic count in Section 5 (factor e^{a/12}) is also replaced there. Theorems 1 and 2 are not affected.
Levels: **PROVED HERE** (argument here, not refereed; where marked, conditional on [P]); **CITED**; **OUTLINE**; **HEURISTIC**; **OPEN**.
Time orientation as in [P]: the singularity is in the future.

**Link to WCC/SCC.** Strong cosmic censorship for generic vacuum data without symmetry, 3+1 dimensions, extensions with continuous metric, toward a spacelike singularity. The target was "no continuous extension through the singularity, for every datum of an open set". **It is not obtained.** Nothing here concerns weak censorship or the other time direction.

## 0. Result

1. **Theorem 1 [PROVED HERE, conditional on [P], Sections 75 to 84 and 95].** For every datum of the open set of [P], Theorem D: no future inextendible causal curve that arrives at a selected label has an end point in a continuous extension. So of all timelike geodesics with momentum in a prescribed annulus, a fraction greater than 1 − ε of the initial phase volume has no end point in any continuous extension. [P] states this for a continuum of geodesics of another open set (its Theorem B (5)), and not for the set of Theorem D. The hypotheses (AS), (S), (Hom) of BKL_CONDITIONAL are not needed for this.
2. **Theorem 2 [PROVED HERE, conditional on [P]].** The selected set 𝒢 of Theorem D is **nowhere dense**, for every datum. So the density route fails for this construction. Its complement contains an open neighborhood of each surface on which the incident angle Y is rational.
3. **Proposition 3 [PROVED HERE].** The union over ε → 0 does not help: no datum lies in the open sets U_ε for all ε.
4. **Outside 𝒢 [P] gives no control up to the singularity:** no bound, no compactness, no horizon statement. So route (ii) has no starting point there.
5. **Reduction (Section 5).** What is missing is one local statement, (L): each open tube of timelike curves that end at the singular end contains one curve that arrives at a good label. For generic data, given local silence, it is sufficient that arbitrarily small changes of the data create one admissible block over each given ball of labels. This needs no volume, no uniformity, and no infinite time. It is OPEN.

**Implication:** the preprint gives "most observers", for an open set of data, and it cannot give "all observers" by its own selection. **Verdict: good for the partial statement (new open-set statement, conditional), bad for the density route, neutral for the conjecture.**

## 1. What [P] gives, by region

### 1.1 The open set of Theorem D (quantifiers)
Theorem D: "Fix ε > 0 and 0 < r₋ < r₊ < ∞. For all sufficiently large finite integers q there is a nonempty open set U ⊂ C^q" such that "for every datum in U there is a compact set 𝒢 of limiting spatial labels of volume greater than 1 − ε". So: ε first, then q, then U, then the datum, then 𝒢. U is a small neighborhood of one explicit nearly homogeneous datum on a large torus ((74.1), (74.2)), with parameters
 a₀ = 20Q₀^{1−ζ}, R = λe^{a₀+3d\*}, λ = e^{−ι\*a₀}, σ = e^{−Q₀^{2ζ}} ((74.6)),
and the excluded volume is Ce^{−cQ₀^{2ζ}} ((84.9)).

### 1.2 Gauge and control

| region | control in [P] |
|---|---|
| initial slice, finite time | harmonic time t with unit normal derivative; labels transported along the normals |
| a **block** at stage n: optical ball of radius about e^{aₙ}, scale Qₙ | Proposition 75.1: the solution exists through the step, with strict causal margin. Its rescaled state is within e^{−η/3} of an exact Kasner solution (wait) or Bianchi II solution (transition). (75.4) gives the derivatives |
| a **record** at label ξ: infinite chain of nested blocks | Q_{n+1} = Qₙ + MΞₙ → ∞, harmonic time → ∞, \|I\| → ∞. A causal curve traced back from a late block moves at most C′Qₙ in the optical metric of stage n (Section 82.5). This is particle-horizon control **along records only** |
| a **stop** | (81.3): the ratio u is within e^{−Q^{5ζ}} of a rational with denominator ≤ Q^{5ζ}. (81.4): V > r(Q)^ω, that is, u is too near 1 or ∞ for the present scale. The construction ends at a finite time |
| removed pieces: seams of the grids, small cubes with undecided twist, exceptional centers (Section 81.2, Proposition 75.1), the set where \|cos ξ₁\| or \|cos ξ₃\| < 2σ (Section 74.3) | nothing after the finite time of removal |

**At all labels** [P] gives only the smooth development up to a time that depends on the label. It does not say that the normals through a bad label reach a singularity, that they have a limit label, or that light speeds are integrable there. So (AS), (S), (Hom) of BKL_CONDITIONAL are **not** available at bad labels.

### 1.3 The other open sets

| statement | data | labels or curves covered | rest |
|---|---|---|---|
| A, B, 61.1 | open in H^q × H^{q−1} | a continuum of geodesics through "shear reversals" near the flat Kasner state; none has a limit point in a continuous extension | nothing |
| 288.1 | relatively open Besov ball | the set 𝒢 of Theorem D minus a null set ("Our argument gives zero volume of the terminal subset of 𝒢") | as for D |
| 289.1 | relatively open W^{s,∞} ball | a compact set, volume > 1 − ε, on it a dense G_δ of oscillating labels. "Dense" is relative to the compact set | as for D |
| 118.1, 130.2, 143.1 | open set; second seed on the same torus | every label with incident angle in the Cantor set E_A (digits ≤ A) in certain boxes: E_A × disk. There "the normal solution continues to infinite harmonic time", with infinitely many excursions or a nonflat final Kasner state | other angles: nothing |
| H, 139.1, 224.1 | special analytic data, incident angle constant = U | **every** causal curve | not an open set; see 3.3 |

## 2. Theorem 1: no end point at the selected labels

**Definition.** A future inextendible causal curve γ *arrives at* ξ ∈ 𝒢 if it meets infinitely many blocks of the record of ξ at optical distance at most Q^{10} from ξ. The geodesics that [P] associates with ξ do ((82.6)).

> **Theorem 1 [PROVED HERE, conditional on Proposition 75.1, (80.11), Section 82, Proposition 82.2, Theorems 84.1 and 95.1 of [P]].** *Let d be in the open set of Theorem D, ξ ∈ 𝒢, and let γ arrive at ξ. Then γ has no end point in any extension of the maximal development with continuous metric.*

> **Corollary.** *Let d be as above. The unit-mass timelike geodesics with launch momentum in r₋ < |π| < r₊ that have an end point on the singular side of some continuous extension of the development, or of several such extensions, are contained in a set of relative phase volume less than ε.* The set does not depend on the extension. The same holds for light. (By Theorem D (4) the associated geodesics have fraction greater than 1 − ε.)

*Proof of Theorem 1.*
**Step 1 (confinement).** Let p be an event in block n′ at optical distance ≤ (Q_{n′})^{10} from ξ. Each past directed causal curve from p reaches the initial slice Σ inside the blocks, and at stage n < n′ it is within CQₙ of ξ: it moves at most CHₘ ≤ C′Qₘ in block m, and the displacement is multiplied by the factors ≤ e^{−0.4Ξ} of (80.11) on the way back. [P] states this for geodesics and adds: "The same comparison applies to any causal path through these regions with this limit and the indicated margins." Only the speed bound is used.
So γ is within CQₙ of ξ at every stage n.
**Step 2 (same for the axis).** Suppose that γ ends at q in an extension; q ∉ M. Take a chart box B about q that does not meet Σ, g̃(q) = Minkowski, and W = the component of M∩B with the end of γ. A past directed timelike curve in B from a point of W stays in M: otherwise it is past inextendible in M and must meet Σ. For a point p on the vertical axis below q, q ∈ I⁺(p,B), so γ(s) ∈ I⁺(p,B) for s late, by a straight timelike segment. This segment is in M. So the axis σ̂ is in M, and each of its points is in the past of a late event of γ. By Step 1 each point of σ̂ is within CQₙ of ξ at each stage n below it. σ̂ is future inextendible in M, since its limit q is not in M. The events within CQₙ of ξ up to a fixed stage are in a compact set, and M is globally hyperbolic, so σ̂ passes through all stages.
**Step 3 (centers).** *Infinitely many eras.* The exact iterates of Y(ξ) are a − k + x, with a the digits and x ∈ (0,1). If infinitely many digits are ≥ 2, take the transitions with u ∈ (2,3). Otherwise the digits are finally 1, and the iterates tend to the golden ratio. So there are infinitely many transitions with uₙ → u ∈ [2,3] or u = golden ratio. Let bₙ be the event of σ̂ at the middle time v = 0 of the transition. Proposition 82.2 holds with center bₙ, since Lemma 82.1 and (75.4) are uniform for centers at polynomial distance in Q. So in units N/κ the metric about bₙ converges, in C^j on compact boxes, to the Bianchi II metric (82.7) with parameter u.
*Finitely many transitions.* The record ends with waits, the ratio tends to a limit in (1,∞), and Proposition 75.1 gives boxes about events of σ̂ whose metrics converge to a Kasner metric with three distinct exponents.
**Step 4 (diamonds).** Let aₙ be the event of σ̂ at v = −ℓ. A causal curve of M from aₙ to bₙ, followed back from bₙ, is in the controlled block by the causal margin of Proposition 75.1. Harmonic time is monotone on it. So it has v ∈ [−ℓ,0] and |z| ≤ Cℓ. This replaces condition (i) of (H) and the closed level sets of BKL_CONDITIONAL.
**Step 5.** The limits are suitable: the incoming Kasner state has three distinct exponents, so the Bianchi II solution is not locally rotationally symmetric (BKL_CONDITIONAL, Section 3). Steps 3 to 5 of the proof of Theorem 1 there, with time reversed, use only Steps 2 to 4 above. They give the contradiction. ∎

*What is new against BKL_CONDITIONAL 5.1:* there the statement was an outline with one open proviso (all timelike curves, not only geodesics). Steps 1 and 2 remove it. No boost bound is used. *Method:* the four-point argument is Li's (hexagon:2612.05769v1, Theorem 10.3). The control of the axis is the analog of Section 61.2 of [P].

**Also covered [OUTLINE]:** the labels E_A × disk of Theorem 118.1, for every datum of its open set. All angles there are in a compact set of irrationals, the waits have length → ∞, and Proposition 112.1 compares each long wait with a Kasner state of three distinct exponents. Not checked: Step 1 through the spatially structured exits.

## 3. Route (i): density

### 3.1 The selected set is nowhere dense
> **Theorem 2 [PROVED HERE from (74.6), (74.7), (84.1), (84.4), (84.8) of [P]].** *For every datum of the open set of Theorem D, 𝒢 is nowhere dense in the torus. The same holds for the subsets used in Theorems 95.1, 288.1, and for the supports in 289.1.*

*Proof.* On the union B of the initial balls, Y = φ + λF + O(λ²) in C¹ and |∂₁(λF)| ≥ cλσ. Since λ/σ = exp(−20ι\*Q₀^{1−ζ} + Q₀^{2ζ}) → 0, ∂₁Y ≠ 0 on B for Q₀ large. So Y is a submersion there, and preimages of nowhere dense sets are nowhere dense. By (84.8), Y(𝒢) ⊂ A, and by (84.4) each number in A has digits aₙ ≤ e^{Q₀^{5ζ}}(1+n)². Each open interval J contains a continued fraction cylinder of some rank n. Inside it the numbers with next digit greater than this bound contain an open interval, which does not meet A. So A is nowhere dense. The other sets are contained in 𝒢, or in the closure of a set with Y in a compact subset of A. ∎

- The volume statement and this statement do not contradict each other: 𝒢 is a Cantor set of large volume.
- **Which part is removed for technical reasons?** Stops of type (81.3) at moderate u serve the reconstruction of the angle. Stops of type (81.4) are different. Near a surface {Y = rational}, reached at a finite stage with scale Q, u is unbounded while Q is fixed. The local estimate needs V(u)^k ≤ Q/(B\*a) ((81.2)). Better constants make the removed neighborhood thinner. At a finite stage they do not make it empty.
- Whether the bad labels near a rational surface *are* bad is not known. Theorem 2 concerns the selected set, and not the set of all labels with (H).

### 3.2 The limit ε → 0
> **Proposition 3 [PROVED HERE].** *With the construction of Section 74, no datum is in U_ε for a sequence ε → 0.*

*Proof.* Each U_ε is a small neighborhood of a datum of mean curvature −1 and volume about (2πR)³. A fixed datum fixes R up to a constant factor. By (74.6), log R = a₀(1+3δg₀−ι\*), with ι\* < δg₀, so a₀ ≤ log R, and Q₀ is bounded. So the loss in (84.9) does not tend to 0. ∎

One can restart the selection of [P] at a later stage inside a good block with larger Q (it does this in Section 106). The proportion lost *inside this block* then tends to 0. The regions that were removed at earlier stages are not entered again. So this shows that 𝒢 can be enlarged near its own points only.

### 3.3 "All labels good" is not an open condition for ordinary records
> **Proposition 4 [PROVED HERE].** *Let O be a connected open set of labels with a continuous incident angle Y. If each label of O has an infinite ordinary record with irrational Y, then Y is constant on O.* (A connected set of irrational numbers is one point.)

So Theorem H (constant U) has no open version of the same type: a change of the data that makes Y nonconstant creates rational labels on surfaces. For an open set of data, "good at all labels" needs a second mechanism at the rational surfaces. Density of good labels is not excluded by this.

## 4. Route (ii): weaker behavior at the remaining labels

1. **Precompactness.** Not available. After a stop there is no estimate in [P] on H²-scaled curvature, on the shape of the cones, or on existence for all harmonic time. BKL_CONDITIONAL 1.1 (nonflat limit, bounded boost) cannot be used, since no limit is known to exist.
2. **Continuity at the boundary of a bad open set.** Let O be a bad open set and ξ ∈ ∂O a good label. The rescaled states at labels near ξ are close to those at ξ up to a time T(distance), and T → ∞ only as the label tends to ξ. A flat limit at each label of O is compatible with this. So continuity gives no contradiction. The same structure occurs inside 𝒢: arbitrarily near a label with bounded digits there are labels that stay near a flat state for arbitrarily long times. [PROVED HERE as a statement on the method: it uses only finite-time continuous dependence.]
3. **Constancy of the angle.** If all labels of O converged to a flat state *through ordinary transitions with the angle map of Proposition 83.2 valid to the end*, Y would be rational on O, hence constant, against ∂₁Y ≠ 0 on B. So ordinary dynamics excludes flat ends on open subsets of B. [PROVED HERE under this hypothesis.] The hypothesis fails exactly after the stop (81.4). There the third optical direction is long, light samples both signs of the shear, and the limit velocity is not a function of the local angle. This is the regime of Sections 6 to 30 of [P].
4. **Analyticity.** Analytic data give infinitely many exits at almost every position of each disk with angle in E_A (Theorem 143.1). This improves the position and not the angle; E_A × disk stays nowhere dense. For open sets of flat ends analyticity is no obstruction by itself: Taub–NUT is analytic.

## 5. Route (iii) and the reduced statement

**Labels cannot be avoided by the chart.** The chart of a boundary point q contains an open family of vertical timelike curves that end at boundary points near q. Theorem 1 excludes q if one of them arrives at a good label. To translate this into "good labels are dense" one needs a continuous, locally injective label map, that is, (AS), (S), (Hom) near q. These are unknown at bad labels (1.2). The following form needs none of them.

> **(L) [OPEN].** *For the given datum: let V×(0,1) → M be an open embedding, V ⊂ ℝ³ open, such that each {y}×(0,1) is a future inextendible timelike curve. Then some {y}×(0,1) arrives at a good label (record as in Theorem 1, or a chain of shear reversals as in Theorem 61.1 of [P]).*

> **Proposition 5 [PROVED HERE, conditional on [P]].** *(L) implies that the development has no boundary point on the singular side in any continuous extension.* 

*Proof.* Let q be such a point. The vertical lines over a small ball V in the chart of q, cut below the boundary graph, are such a family: each ends at a boundary point outside M, so it is inextendible and leaves each compact set of M. The boundary is a Lipschitz graph (Galloway–Ling–Sbierski arXiv:1704.00353, Corollary 3.7, quoted through BKL_CONDITIONAL). One line arrives at a good label. This contradicts Theorem 1 or Theorem 61.1 of [P]. ∎ (L) asks for all such tubes, so it is stronger than needed: tubes whose curves end in one chart are sufficient.

**A version for generic data.** For a ball O of labels let 𝒲_O be the set of data in U for which, at some finite time, a block with the entry conditions (75.2), (81.2) and Q ≥ Q₀, or a shear reversal with (24.1) to (24.3), (24.6), lies over O.
> **Proposition 6 [OUTLINE].** *𝒲_O is open. Each datum in 𝒲_O has a good label in O. So, if 𝒲_O is dense in U for each O of a countable base, a residual set of data in U has a dense set of good labels.*

*Outline.* Openness: finite time, strict inequalities, Cauchy stability. A good label in a block: restart the selection of Section 81 in this block (mass ≥ 1 − Ce^{−cΛ₃(Q)}), then use the argument of Section 84 for the digits after the rank of the block. The constant C₀ in (84.4) must be replaced by one that depends on the earlier digits; I did not write this. For a reversal: Theorem 24.1 with the selection in Section 36 of [P]. Then intersect countably many open dense sets. Under local silence near q this gives (L); without it the label map can fail to exist there.

So the missing input is a **finite-time, one-perturbation statement**:

> **(P) [OPEN].** *For each datum d in U, each ball O of labels, and each neighborhood of d, there is d′ in this neighborhood with an admissible block or an admissible shear reversal over O.*

- (P) is needed only for O inside a region that was removed. There are three types: neighborhoods of rational surfaces (u large or near 1); neighborhoods of zeros of the twist (undecided cubes, spikes); the initial set where |cos ξ₁| or |cos ξ₃| < 2σ, together with seams. The last type and the seams depend on choices in the selection. The first two are properties of the solution.
- (P) is weaker than each statement in the list of open problems of [P] (Section 408.4 asks for one ordinary tail for *every* datum of a Sobolev open set).
- **Why the first type could be accessible [HEURISTIC].** At a rational surface u passes through ∞, so the shear changes sign across the surface. This is a shear reversal in the sense of Theorem A. Compare with (24.1): there the shear is hx and the third optical row is h²∂ₓ, so its optical gradient is h³. In a block the gradient is about e^{−a}. So h = e^{−a/3}, the box has optical length e^{2a/3} < e^{a}, and the quadratic term has the permitted size. The other two conditions are twist ≈ h^{3/2} = e^{−a/2} and transverse rows ≤ h⁴ = e^{−4a/3}. If the transverse rows start at e^{−a} and contract at rate 1 while the twist grows from e^{−a} at rate 2, the twist arrives at a/4, where the rows have size e^{−5a/4}. This misses the condition by the factor e^{a/12}. It would hold if the transverse rows are ≤ e^{−13a/12} at entry. So (24.1) does not follow for a general block, and the entry conditions of Theorem A or the past of the block must be used. I did not examine whether the error exponents of [P] can be relaxed.

## 6. Conclusion

| question | answer |
|---|---|
| "No continuous extension through the singularity" for an open set of data without symmetry, from [P] | **not obtainable** from its statements: 𝒢 is nowhere dense, and there is no control elsewhere |
| Partial statement for the open set | **Theorem 1 and Corollary**: no end point at the selected labels; phase volume fraction > 1 − ε. Conditional on Theorem D with Sections 75 to 84 and 95 |
| (AS), (S), (Hom) in the setting of [P] | along records: confinement (Step 1) replaces them. At other labels: unknown |
| Same result from Theorem 288.1 | yes, for its ball; there all selected labels, up to a null set, oscillate |
| Theorem H | every curve, but not an open set (Proposition 4 gives the reason for ordinary records) |
| What would close the gap | (L) for every datum; or (P) with local silence at the bad labels for generic data |

**Permitted wording:** "Conditional on hexagon:2612.10818v2: there are open sets of vacuum data on T³, without symmetry, such that in every continuous extension of the development the timelike geodesics (momentum in a fixed annulus) that reach the boundary on the singular side have phase volume fraction less than ε." **Not permitted:** "strong censorship for an open set of data without symmetry".

## 7. Weak points and search record
1. The corollary depends on Theorem 95.1 of [P] (volume-preserving map from launches to labels), which I read as a statement only.
2. Step 3 uses Proposition 82.2 at centers on the axis and not on a geodesic. The text says that Lemma 82.1 is uniform for centers within L/10 of the block. I did not recompute the C^j error.
3. Step 3, final waits: Proposition 75.1 bounds a fixed number of derivatives of the state in the optical frame. The passage to C¹ convergence with curvature is the one of Lemma 5 of BKL_CONDITIONAL (outline there).
4. Theorem 2 concerns the sets that [P] selects. A different selection could give a larger set.
5. The time direction away from the singularity is not treated. A continuous extension there is not excluded.

*Search:* [P] was searched for "dense", "extension", "inextendib", "every compact", and "chronological past". No statement on continuous extensions at the labels of Theorem D, 288.1, or 289.1 was found, and no statement that the selected labels are or are not dense in the torus. No other literature search was made in this run; the search record of BKL_CONDITIONAL Section 8 applies.
